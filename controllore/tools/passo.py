#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
# SPDX-License-Identifier: Apache-2.0
"""Passo successivo del Coordinatore AI · Eiraman

Calcola, dal registro del progetto, che cosa fare adesso (Guida 1.0.0-rc.7 §4: il coordinamento è «a procedure that the
Tools compute and the agent carries out»; D13). Non scrive nulla.

Uso:
  python3 tools/passo.py [--root DIR]
      Stampa al massimo 40 righe: passo corrente e punto di controllo mancante, scheda da leggere, agenti da avviare
      (ruolo, task del catalogo, modello del livello, comando dell'ordine), che cosa attende una risposta, il numero
      del prossimo file in eiraman/wire/ e, come ultima riga, una sola parola: ESEGUI, ATTESA <che cosa> o FINE.
  python3 tools/passo.py --ordine <ruolo> <work-package> [<task>] [--in PERCORSO]... [--evento R1|R2|R3|R4]
      Compone l'ordine di lavoro in Eiraman Wire per quel ruolo (controllato con valida_wire.py prima della stampa).
      L'ordine va su stdout; modello e modo di avvio su stderr.

Legge: eiraman/registro.jsonl, eiraman/stato.json, eiraman/domande.jsonl (una riga JSON per domanda; aperta se manca
`risposta`, o se `stato` non è «risposta»), la mappa role-profiles/_seniority/seniority.json e i profili del registro.
Conta come lavoro fatto solo le esecuzioni registrate dall'ambiente (`tipo: run`, `fonte: ambiente`), non quelle scritte a mano.
Punti di controllo (eventi di registro.jsonl, campo `evento`): avvio_progetto; modalita_classificazione e tetto_scoperta;
gate_applicabilita; gate_domande ed esito_giudice (Scoperta); mandato_approvato (con le parole del Manager); esito_poc;
approvazione_design; controllo_fasi; consegna. I rapporti del Revisore AI stanno in eiraman/revisore/ (R1-…, R2-…, R3-…, R4-…).
Il piano della Scoperta (22 avvii) è una convenzione del kit, da qualificare."""
import glob, hashlib, json, math, os, re, sys
from datetime import datetime, timezone

__version__ = "0.1.0"
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

STIMA = "22 avvii, 3-8 USD (stima non misurata)"
# (gruppo, giro, [(ruolo, task, descrizione in inglese)]) : i gruppi si fanno in ordine; dentro un gruppo gli avvii sono indipendenti
SCOPERTA = [
    ("piano", [("facilitatore-design-thinking", "T01", "divergence plan and convergence criteria"),
               ("facilitatore-design-thinking", "T02", "instructions for the explorers")]),
    ("giro di domande", [("analista-funzionale", "T13", "question round"), ("business-analyst", "T05", "question round"),
                         ("user-persona", "T08", "question round"), ("ux-designer", "T01", "question round")]),
    ("domande del gruppo", [("facilitatore-design-thinking", "T08", "reconcile answers, questions for the Human Manager")]),
    ("divergenza", [("analista-funzionale", "T13", "divergence round"), ("business-analyst", "T05", "divergence round"),
                    ("user-persona", "T02", "divergence round"), ("ux-designer", "T01", "divergence round")]),
    ("raccolta", [("facilitatore-design-thinking", "T04", "collect contributions, check guardrails")]),
    ("riformulazione", [("analista-funzionale", "T13", "reformulation round"), ("business-analyst", "T05", "reformulation round"),
                        ("user-persona", "T02", "reformulation round"), ("ux-designer", "T01", "reformulation round")]),
    ("pacchetto revisori", [("facilitatore-design-thinking", "T10", "package for the Discovery reviewers")]),
    ("revisori", [("revisore-sicurezza", "T02", "security review"), ("revisore-privacy", "T02", "privacy review")]),
    ("pacchetto giudice", [("facilitatore-design-thinking", "T13", "package for the K1 judge")]),
    ("giudice K1", [("giudice-k1", "T01", "judge the result on the convergence criteria")]),
    ("report finale", [("facilitatore-design-thinking", "T11", "final report and engagement sheet")]),
]
EVENTO_REVISORE = {"R1": ("T11", "end of Discovery"), "R2": ("T02", "before the first construction package"),
                   "R3": ("T05", "Wave closed"), "R4": ("T10", "cycle review")}
CHIUSI = ("risposta", "risposta_ricevuta", "chiusa", "chiuso", "answered", "closed")
FASE = {"scoperta": 0, "discovery": 0, "poc": 1, "proof of concept": 1, "prova di fattibilità": 1,
        "design e planning": 2, "design and planning": 2, "design & planning": 2, "design e pianificazione": 2,
        "scale": 3, "accettazione ed esercizio": 4, "acceptance and operation": 4, "acceptance and operations": 4}


def jl(p):
    out = []
    try:
        with open(p, encoding="utf-8", errors="replace") as f:
            for r in f:
                try:
                    d = json.loads(r)
                    if isinstance(d, dict): out.append(d)
                except Exception:
                    pass
    except OSError:
        pass
    return out


def jf(p):
    try:
        with open(p, encoding="utf-8") as f:
            d = json.load(f)
        return d if isinstance(d, dict) else {}
    except Exception:
        return {}


def fase(p):
    return FASE.get(" ".join(str(p.get("fase") or "").lower().split()))


def chiuso(p):
    return str(p.get("avanzamento") or "").strip().lower() in ("completato", "completata", "done", "chiuso") or \
        " ".join(str(p.get("tecnico") or "").lower().split()) == "chiuso su prova"


def trova_profilo(root, ruolo):
    for p in glob.glob(os.path.join(root, "role-profiles", "*", ruolo, "profilo.json")):
        d = jf(p)
        if d: return d, os.path.relpath(os.path.dirname(p), root).replace(os.sep, "/")
    return None, None


def modello_del_ruolo(root, prof):
    mappa = jf(os.path.join(root, "role-profiles", "_seniority", "seniority.json"))
    liv = (prof.get("seniority") or {}).get("ruolo")
    for l in mappa.get("livelli", []):
        if l.get("id") == liv: return liv, l.get("claude", {}).get("model"), l.get("claude", {}).get("effort")
    return liv, None, None


def scheda(root, nome):
    for c in (("schede",), ("controllore", "schede"), ("role-profiles", "controllore", "schede")):
        if os.path.isfile(os.path.join(root, *c, nome)): return "/".join(c + (nome,))
    return "schede/" + nome


def prossimo_wire(root):
    n = 0
    for f in glob.glob(os.path.join(root, "eiraman", "wire", "*")):
        m = re.match(r"(\d+)", os.path.basename(f))
        if m: n = max(n, int(m.group(1)))
    return f"eiraman/wire/{n + 1:04d}-coordinator-to-interprete.md"


def file_con_prefisso(root, cartella, prefisso):
    return bool(glob.glob(os.path.join(root, "eiraman", cartella, prefisso + "*")))


def campione(pacchetti):
    """Campione dei pacchetti di una Wave per il Revisore AI: tutti quelli della classe di rischio e il 10% degli altri
    (almeno uno), scelti per impronta dell'id: lo estrae lo strumento, non il Coordinatore AI."""
    rischio = [p["id"] for p in pacchetti if p.get("classe_rischio")]
    altri = sorted((p["id"] for p in pacchetti if not p.get("classe_rischio")), key=lambda i: hashlib.sha1(i.encode()).hexdigest())
    return rischio + altri[:max(1, math.ceil(len(altri) * 0.1)) if altri else 0]


class Stato:
    def __init__(self, root):
        self.root = root
        self.eir = os.path.join(root, "eiraman")
        self.reg = jl(os.path.join(self.eir, "registro.jsonl"))
        self.s = jf(os.path.join(self.eir, "stato.json"))
        self.dom = jl(os.path.join(self.eir, "domande.jsonl"))
        self.pk = [p for p in (self.s.get("pacchetti") or []) if isinstance(p, dict)]
        self.runs = [e for e in self.reg if e.get("tipo") == "run" and e.get("fonte") == "ambiente"]
        fine = {e.get("id") for e in self.reg if e.get("tipo") == "run_fine"}
        self.in_corso = [e for e in self.runs if e.get("id") not in fine and self._recente(e)]

    @staticmethod
    def _recente(e):
        try:
            t = datetime.strptime(e.get("data", ""), "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
            return (datetime.now(timezone.utc) - t).total_seconds() < 3600   # oltre un'ora senza chiusura: non si aspetta più
        except Exception:
            return False

    def ev(self, nome):
        return [e for e in self.reg if (e.get("evento") or e.get("tipo")) == nome]

    def ha(self, nome):
        return bool(self.ev(nome))

    def aperte(self):
        return [d for d in self.dom if not d.get("risposta") and str(d.get("stato") or "").lower() not in CHIUSI]

    def wp_fase(self, n):
        return [p for p in self.pk if fase(p) == n]

    def conta(self, profilo, wps):
        return sum(1 for e in self.runs if e.get("profilo") == profilo and e.get("wp") in wps)

    def modalita(self):
        m = self.ev("modalita_classificazione")
        return (m[-1].get("modalita") if m else None) or self.s.get("modalita")


def passo(st):
    """Ritorna (n, nome, scheda, mancante, avvii, extra) del primo passo non chiuso; n = 10 quando tutto è chiuso.
    avvii: lista di (ruolo, task, descrizione, wp, evento)."""
    r = st.root
    if not (os.path.isdir(st.eir) and st.ha("avvio_progetto") and st.s):
        return 0, "Apertura", scheda(r, "apertura.md"), "avvio_progetto, eiraman/stato.json, Vista", [], []
    if not (st.ha("modalita_classificazione") and st.ha("tetto_scoperta")):
        mm = [x for x in ("modalita_classificazione", "tetto_scoperta") if not st.ha(x)]
        return 1, "Primo messaggio", scheda(r, "primo-messaggio.md"), ", ".join(mm), [], ["Stima Scoperta: " + STIMA]
    gate = [e for e in st.ev("gate_applicabilita") if str(e.get("stato", "")).lower().startswith("eseguito")]
    if not (gate and any(e.get("profilo") == "security-officer" for e in st.runs)):
        sch = scheda(r, "gate.md") + ", poi " + ("informativa.md" if st.modalita() == "informativa" else "bloccante.md")
        g = next((p["id"] for p in st.pk if "gate" in str(p.get("titolo", "")).lower()), "WP-G-01")
        av = [] if any(e.get("profilo") == "security-officer" for e in st.runs) else [("security-officer", "T02", "applicability gate", g, None)]
        return 2, "Controllo di sicurezza all'apertura", sch, "esecuzione del Security Officer, gate_applicabilita (eseguito)", av, []
    disc = st.wp_fase(0)
    ids = {p["id"] for p in disc}
    wp = next((p["id"] for p in disc if re.search("scoperta|discovery|design thinking", str(p.get("titolo", "")).lower())), None) or (disc[0]["id"] if disc else "WP-S1-01")
    nuovo = sum(1 for _ in disc) == 0
    usati, pendenti, mancano = {}, [], []
    for gi, (nome, voci) in enumerate(SCOPERTA):
        in_gruppo = []
        for (ruolo, task, d) in voci:
            usati[ruolo] = usati.get(ruolo, 0) + 1
            if st.conta(ruolo, ids) < usati[ruolo]: in_gruppo.append((ruolo, task, d, wp, None))
        if in_gruppo:
            pendenti, mancano = in_gruppo, [f"giro «{nome}»"]
            break
        if nome == "domande del gruppo" and not st.ha("gate_domande"):
            return 3, "Scoperta", scheda(r, "scoperta.md"), "gate_domande: porta le domande del gruppo al Manager (una volta), poi registrale in domande.jsonl", [], []
    if pendenti or not st.ha("esito_giudice"):
        presenti = {e.get("profilo") for e in st.runs if e.get("wp") in ids}
        obbl = [x for x in ("facilitatore-design-thinking", "analista-funzionale", "business-analyst", "ux-designer", "user-persona",
                            "revisore-sicurezza", "revisore-privacy", "giudice-k1") if x not in presenti]
        extra = ["Ruoli obbligatori non ancora avviati: " + (", ".join(obbl) or "nessuno")]
        if nuovo: extra.insert(0, "Manca il Work Package della Scoperta in stato.json: aprilo (fase «Scoperta») prima dell'avvio.")
        if any(a[0] == "giudice-k1" for a in pendenti):
            extra.append("giudice-k1: nessun profilo; modello diverso da tutti i membri, se non c'è è un Do (scheda do.md)")
        return 3, "Scoperta", scheda(r, "scoperta.md"), (mancano[0] if mancano else "esito_giudice"), pendenti, extra
    if not (file_con_prefisso(r, "revisore", "R1") and any(e.get("profilo") == "revisore-ai" for e in st.runs)):
        av = [] if file_con_prefisso(r, "revisore", "R1") else [("revisore-ai", "T11", "R1: end of Discovery", "WP-R1", "R1")]
        return 4, "Verifica del Revisore AI sulla Scoperta", scheda(r, "revisore-ai.md"), "rapporto eiraman/revisore/R1-…", av, []
    if not any(e.get("mandato_approvato") or e.get("parole") or e.get("scelta_manager") or e.get("citazione") for e in st.ev("mandato_approvato")):
        return 5, "Scheda di ingaggio e mandato", scheda(r, "mandato.md"), "mandato_approvato con le parole del Manager", [], []
    poc = st.wp_fase(1)
    pe = st.ev("esito_poc")
    if not pe or (str(pe[-1].get("esito", "")).lower().startswith(("neg", "fall", "fail")) and not st.ha("poc_decisione")):
        wpp = poc[0]["id"] if poc else "WP-POC-01"
        av = [] if pe or st.conta("analista-funzionale", {p["id"] for p in poc}) else [("analista-funzionale", "T05", "proof of concept feasibility", wpp, None)]
        return 6, "Prova di fattibilità", scheda(r, "poc.md"), "esito_poc" if not pe else "poc_decisione (esito negativo: scrivi al Manager)", av, []
    des = st.wp_fase(2)
    did = {p["id"] for p in des}
    av = [(ru, ta, d, des[0]["id"] if des else "WP-D-01", None) for ru, ta, d in
          (("analista-funzionale", "T06", "backlog and workstreams"), ("ux-designer", "T02", "information architecture"))
          if not st.conta(ru, did)]
    if av or not st.ha("approvazione_design"):
        return 7, "Design e planning", scheda(r, "design.md"), "esecuzioni, approvazione_design", av, []
    cos = st.wp_fase(3)
    if not st.ha("controllo_fasi") or not file_con_prefisso(r, "revisore", "R2"):
        mm = "controllo_fasi" if not st.ha("controllo_fasi") else "rapporto eiraman/revisore/R2-…"
        av = [] if file_con_prefisso(r, "revisore", "R2") or not st.ha("controllo_fasi") else [("revisore-ai", "T02", "R2: before the first construction package", "WP-R2", "R2")]
        return 8, "Costruzione", scheda(r, "costruzione.md"), mm, av, []
    aperti = [p for p in cos if not (chiuso(p) and file_con_prefisso(r, "evidenze", p["id"]) and file_con_prefisso(r, "abstract", p["id"]))]
    if not cos or aperti:
        ex = []
        for p in aperti[:6]:
            n = sum(1 for e in st.runs if e.get("wp") == p["id"])
            ex.append(f"{p['id']}: esecuzioni {n}, ricevuta {'sì' if file_con_prefisso(r, 'evidenze', p['id']) else 'no'}, "
                      f"abstract {'sì' if file_con_prefisso(r, 'abstract', p['id']) else 'no'}, stato {p.get('tecnico') or '?'}")
        if not cos: ex.append("Nessun pacchetto di costruzione in stato.json: aprili dal piano.")
        return 8, "Costruzione, un pacchetto alla volta", scheda(r, "costruzione.md") + ", " + scheda(r, "revisione.md"), \
            f"{len(aperti)} pacchetti non chiusi su prova" if cos else "pacchetti di costruzione", [], ex
    av, ex = [], []
    for w in sorted({str(p.get("wave")) for p in cos}):
        if not file_con_prefisso(r, "revisore", "R3-" + w):
            camp = campione([p for p in cos if str(p.get("wave")) == w])
            av.append(("revisore-ai", "T05", f"R3: Wave {w} closed", "WP-R3-" + w, "R3:" + w + ":" + ",".join(camp)))
    if av:
        return 8, "Chiusura della Wave", scheda(r, "revisore-ai.md"), "rapporto eiraman/revisore/R3-<Wave>", av, []
    if not file_con_prefisso(r, "revisore", "R4"):
        return 9, "Revisione del ciclo", scheda(r, "consegna.md"), "rapporto eiraman/revisore/R4-…", [("revisore-ai", "T10", "R4: cycle review", "WP-R4", "R4")], []
    if not (st.ha("consegna") and glob.glob(os.path.join(st.eir, "ciclo", "*"))):
        return 9, "Consegna e revisione del ciclo", scheda(r, "consegna.md"), "consegna, revisione in eiraman/ciclo/", [], []
    return 10, "Fine", "", "", [], []


def analizza(root):
    st = Stato(root)
    n, nome, sch, manca, avvii, extra = passo(st)
    ap = st.aperte()
    if n == 10: esito = "FINE"
    elif ap: esito = "ATTESA risposta del Manager a: " + "; ".join(str(d.get("id") or d.get("testo") or "?")[:40] for d in ap[:3])
    elif st.in_corso: esito = "ATTESA consegna di: " + ", ".join(sorted({str(e.get("profilo")) for e in st.in_corso}))
    else: esito = "ESEGUI"
    return dict(n=n, nome=nome, scheda=sch, manca=manca, avvii=avvii, extra=extra, esito=esito, st=st)


def comando_ordine(a):
    ruolo, task, d, wp, evento = a
    return f"python3 tools/passo.py --ordine {ruolo} {wp} {task}" + (f" --evento {evento}" if evento else "")


def stampa(root):
    a = analizza(root); st = a["st"]; o = []
    o.append(f"PASSO {a['n']} · {a['nome']}" + (f" · scheda: {a['scheda']}" if a["scheda"] else ""))
    if a["manca"]: o.append("Punto di controllo mancante: " + a["manca"])
    if a["avvii"]:
        o.append("Avvii pronti (indipendenti fra loro: puoi avviarli insieme):")
        for i, av in enumerate(a["avvii"][:12], 1):
            prof, _ = trova_profilo(root, av[0])
            liv, mod, eff = modello_del_ruolo(root, prof) if prof else ("?", None, None)
            o.append(f"  {i}. {av[0]} {av[1]} · {av[2]} · {liv} {mod or 'modello da Do'}{('/' + eff) if eff else ''}")
            o.append(f"     {comando_ordine(av)}")
        if len(a["avvii"]) > 12: o.append(f"  … e altri {len(a['avvii']) - 12}")
    o += a["extra"][:8]
    ap = st.aperte()
    o.append("Domande aperte al Manager: " + (str(len(ap)) if ap else "nessuna"))
    if st.in_corso: o.append("Agenti in corso: " + ", ".join(sorted({str(e.get("profilo")) for e in st.in_corso})))
    o.append("Prossimo file Wire: " + prossimo_wire(root))
    o.append(a["esito"])
    print("\n".join(o[:40]))
    return 0


def ordine(root, ruolo, wp, task=None, extra_in=(), evento=None):
    import valida_wire as VW
    prof, cart = trova_profilo(root, ruolo)
    if prof is None and ruolo != "giudice-k1":
        sys.exit(f"«{ruolo}» non è l'id di un Role Profile del registro")
    if prof and not task: task = ((prof.get("catalogo") or [{}])[0]).get("id") or "T01"
    task = task or "T01"
    ins = []
    if prof:
        ins.append(f"{cart}/PROFILO.md")
        if os.path.isfile(os.path.join(root, cart, "..", "FAMIGLIA.md")): ins.append(os.path.dirname(cart) + "/FAMIGLIA.md")
        if os.path.isfile(os.path.join(root, cart, "ALLEGATO.md")): ins.append(f"{cart}/ALLEGATO.md")
    if os.path.isfile(os.path.join(root, "richiesta.md")): ins.append("richiesta.md")
    ev = (evento or "").split(":")
    camp = ev[2].split(",") if len(ev) > 2 and ev[2] else []
    if ev and ev[0] in EVENTO_REVISORE:
        ins += ["eiraman/registro.jsonl", "eiraman/stato.json", "eiraman/domande.jsonl", "eiraman/wire/", "eiraman/security-report.md",
                "eiraman/interprete/registro.jsonl", "manager/"] + [f"eiraman/evidenze/{c}" for c in camp]
        out = f"eiraman/revisore/{ev[0]}-{ev[1] if len(ev) > 1 and ev[1] else '01'}.md"
        obj = f"execute catalog task {task}, event {ev[0]} ({EVENTO_REVISORE[ev[0]][1]})"
        must = "read PROFILO.md first ; count with tools, examine only the exceptions ; answer in Wire with RES EV VRD ISS"
        never = "do not read allegati/ or real data ; do not start agents ; do not soften findings ; do not write outside OUT"
    else:
        out = "eiraman/security-report.md" if ruolo == "security-officer" else f"eiraman/evidenze/{wp}-{ruolo}-{task}.md"
        obj = f"execute catalog task {task}"
        must = "read PROFILO.md first ; report only what changed ; answer in Wire with RES EV VRD"
        never = "do not read allegati/ or real data ; do not start agents ; do not write outside OUT"
    if ruolo == "giudice-k1": must = "judge the result on the convergence criteria only ; answer in Wire with VRD ISS"
    ins += list(extra_in)
    if ruolo == "giudice-k1" and not extra_in: ins += ["<result path>", "<criteria path>"]
    msg = "\n".join([f"@{ruolo} coordinator #{wp} T:{task} W0.2", f"OBJ: {obj}", "IN: " + " ; ".join(dict.fromkeys(ins)),
                     f"OUT: {out}", f"CRIT: deliverable of task {task} complete, evidence in OUT", f"MUST: {must}", f"NEVER: {never}"]) + "\n"
    W = jf(os.path.join(root, "role-profiles", "_dialetto", "wire.json")) or VW.carica()
    err = VW.check(msg, W)
    if err: sys.exit("ordine non valido: " + "; ".join(err))
    if prof:
        liv, mod, eff = modello_del_ruolo(root, prof)
        ag = os.path.isfile(os.path.join(root, ".claude", "agents", ruolo + ".md"))
        sys.stderr.write(f"Livello {liv}. Avvio: " + (f'Agent(subagent_type="{ruolo}")' if ag else f'Agent(model="{mod}")  # sforzo {eff}: lo strumento Agent non lo espone') + "\n")
    else:
        sys.stderr.write("giudice-k1: nessun profilo. Modello diverso da quello di tutti i membri del gruppo; se non c'è, è un Do. Compila IN con --in.\n")
    sys.stdout.write(msg)
    return 0


def main(a):
    if a == ["--version"]:
        print(f"passo.py {__version__}"); return 0
    root = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
    if "--root" in a:
        i = a.index("--root"); root = a[i + 1]; a = a[:i] + a[i + 2:]
    root = os.path.abspath(root)
    if a and a[0] == "--ordine":
        rest, extra, evento, pos, i = a[1:], [], None, [], 0
        while i < len(rest):
            if rest[i] == "--in": extra.append(rest[i + 1]); i += 2
            elif rest[i] == "--evento": evento = rest[i + 1]; i += 2
            else: pos.append(rest[i]); i += 1
        if len(pos) < 2: sys.exit("uso: passo.py --ordine <ruolo> <work-package> [<task>] [--in PERCORSO]... [--evento R1]")
        if evento and evento.split(":")[0] in EVENTO_REVISORE and len(pos) == 2: pos.append(EVENTO_REVISORE[evento.split(":")[0]][0])
        return ordine(root, pos[0], pos[1], pos[2] if len(pos) > 2 else None, extra, evento)
    return stampa(root)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
