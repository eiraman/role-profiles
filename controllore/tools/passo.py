#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
# SPDX-License-Identifier: Apache-2.0
"""Passo successivo del Coordinatore AI · Eiraman

Calcola, dal registro del progetto, che cosa fare adesso (Guida 1.0.0-rc.7 §4: il coordinamento è «a procedure that the
Tools compute and the agent carries out»; D13). Il calcolo non scrive nulla; i comandi `--evento`, `--criteri`, `--domanda`,
`--risposta` scrivono nel registro del progetto e rigenerano la Vista.

Uso:
  python3 tools/passo.py [--root DIR]
      Stampa al massimo 40 righe: passo corrente e punto di controllo mancante, scheda da leggere, agenti da avviare
      (ruolo, task del catalogo, modello del livello, comando dell'ordine), che cosa attende una risposta, il numero
      del prossimo file in eiraman/wire/ e, come ultima riga, una sola parola: ESEGUI, ATTESA <che cosa> o FINE.
  python3 tools/passo.py --ordine <ruolo> <work-package> [<task>] [--giro G] [--in PERCORSO]... [--evento R1|R2|R3|R4]
      Compone l'ordine di lavoro in Eiraman Wire per quel ruolo (controllato con valida_wire.py prima della stampa).
      L'ordine va su stdout; modello e modo di avvio su stderr. Per il giudice K1 compila da solo `IN` (pacchetto, esiti
      dei revisori, criteri, motori dei membri) e sceglie il modello; se manca un file esce con errore.
  python3 tools/passo.py --evento <nome> [chiave=valore]...
      Scrive un punto di controllo in eiraman/registro.jsonl (`fonte: coordinatore`, data da `date -u`). Accetta solo i nomi
      dei punti di controllo (elenco `EVENTI`); le esecuzioni le scrive solo l'hook, in eiraman/ambiente.jsonl.
  python3 tools/passo.py --criteri <piano del Facilitatore>
      Fissa i criteri di convergenza: copia la sezione del piano in eiraman/evidenze/<wp>-criteri.md, vi aggiunge i tre
      criteri fissi del kit, scrive `criteri_convergenza` con l'impronta. Una seconda conferma è rifiutata.
  python3 tools/passo.py --domanda "<testo>" <file del messaggio al Manager>
      Registra in domande.jsonl una domanda mandata al Manager (passo corrente e file del messaggio). Una domanda ferma il
      turno solo se è registrata così.
  python3 tools/passo.py --domanda "<testo>" <file del messaggio> [--riproposta <id>]
      (vedi sopra) Con `--riproposta D-006` la domanda rinviata D-006 passa a «riproposta»: è nel messaggio.
  python3 tools/passo.py --risposta <id domanda> <file della risposta>
  python3 tools/passo.py --risposta <id domanda> esito=rinviata [<file della risposta>]
      Il Manager umano ha respinto o rinviato la domanda («rifatemele dopo»): non dà ATTESA; `passo.py` la ripropone
      come cosa da mettere nel messaggio successivo (CR-035, pilota 5, punto 1).
  python3 tools/passo.py --scelta "<testo>" <file del messaggio al Manager AI> punto=<punto> alternative="A: effetto | B: effetto" stima="<stima>" [wp=<pacchetto>]
      Registra nel registro (`scelta_aperta`) una scelta riservata che non decidi tu (CR-036, D26): il testo, le alternative con il loro
      effetto, la stima, il pacchetto che ne dipende (`wp`, sospeso finché non è decisa) e, misurate dall'ambiente, la spesa e il
      contesto. Non chiede un'approvazione: la decide il Manager AI. Finché è aperta, `passo.py` dà ATTESA se non c'è altro lavoro.
  python3 tools/passo.py --evento decisione_manager_ai [id=S-001] [punto=<punto>] scelta="<che cosa è deciso>" (legge=<N> | parole="<parole del Manager umano>")
      Chiude una scelta aperta (o decide un punto): la scrive il Manager AI, mai il Coordinatore AI (se la sessione non è in
      `eiraman/.sessione-manager-ai` il comando si rifiuta). `legge=` dice la legge che il Manager AI ha applicato decidendo da sé;
      `parole=` riporta la risposta del Manager umano, che il Manager AI ha registrato.
  python3 tools/passo.py --sessione
      Stampa l'identificativo della sessione in corso (da scrivere in eiraman/.sessione-coordinatore: anche dopo un riavvio, come
      primo comando del nuovo Coordinatore; rifiuta l'identificativo del Manager AI).
  python3 tools/passo.py --sessione-manager [<identificativo>...]
      Scrive in eiraman/.sessione-manager-ai gli identificativi della sessione del Manager AI, uno per riga: sempre l'UUID
      (CLAUDE_CODE_SESSION_ID) e l'id `local_…` dell'app (CLAUDE_CODE_HOST_SESSION_ID), più quelli dati come argomento: con quel file `tools/permessi.py`
      lo lascia scrivere nel kit e `controlla_messaggio.py` sa a chi vanno i messaggi del Coordinatore.

Non genera più la Vista del Manager: la scrive il Manager AI (CR-035, sezione 5).

Legge: eiraman/registro.jsonl (punti di controllo), eiraman/ambiente.jsonl (esecuzioni, stalli, consumi: li scrive solo
l'ambiente), eiraman/stato.json, eiraman/domande.jsonl, la mappa role-profiles/_seniority/seniority.json e i profili.
Lavoro fatto = il file di uscita della voce del piano esiste e non è vuoto (una voce, un file). Un agente è in corso finché
il file di uscita del suo ordine manca. Le righe scritte a mano nel registro con `fonte: ambiente` non contano.
Punti di controllo: avvio_progetto; modalita_classificazione e tetto_scoperta (li scrive il Coordinatore, con la stima: nessuna
approvazione); gate_applicabilita; gate_domande; criteri_convergenza; esito_giudice (uno per giudizio); esito_poc; controllo_fasi;
consegna. Le scelte riservate (CR-036, D26) non le chiude il Coordinatore: le chiude il Manager AI con `decisione_manager_ai`
(`punto` = scoperta, modello_giudice, mandato, poc, design, tetto…). Si leggono ancora, per i progetti già aperti, i nomi
precedenti: decisione_scoperta, modello_giudice, mandato_approvato, poc_decisione, approvazione_design. I rapporti del Revisore AI stanno in eiraman/revisore/.
Il piano della Scoperta è una convenzione del kit, da qualificare."""
import collections, glob, hashlib, json, math, os, re, subprocess, sys
from datetime import datetime, timezone

__version__ = "0.4.4"
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

STIMA = "22 avvii, 3-8 USD (stima non misurata); fino a 10 avvii in più per ogni giro di correzione"
GIRI_CORREZIONE = 2          # giri di correzione dopo un esito negativo del giudice K1 (decisione del Manager, 27/11/2026)
SCALA_MODELLI = ("haiku", "sonnet", "opus")
SCADENZA_AGENTE = 900         # secondi: oltre, un agente senza file di uscita è dato per fallito (si propone il retry)
SOGLIA_CONTESTO = 150000     # token oltre i quali il Coordinatore chiede il riavvio: valore indicativo (CR-036, D26: il contesto di base dell'ambiente è ~74.000 e il
                             # costo oltre i 100.000 di Haiku è di centesimi); il Manager AI lo cambia nel progetto con `limiti.soglia_contesto` in stato.json
LIMITE_DOMANDE = 5           # domande per messaggio al Manager umano, se `stato.json` non dice altro (`limiti.domande_per_messaggio`)
FAC, SIC, PRI, JUD = "facilitatore-design-thinking", "revisore-sicurezza", "revisore-privacy", "giudice-k1"
# (gruppo, [(ruolo, task, giro, descrizione in inglese)]): i gruppi si fanno in ordine; dentro un gruppo gli avvii sono
# indipendenti. Ogni voce ha un file di uscita proprio: eiraman/evidenze/<wp>-<ruolo>-<task>-<giro>.md
SCOPERTA = [
    ("piano", [(FAC, "T01", "piano", "divergence plan and convergence criteria"),
               (FAC, "T02", "piano", "instructions for the explorers")]),
    ("giro di domande", [("analista-funzionale", "T13", "domande", "question round"), ("business-analyst", "T05", "domande", "question round"),
                         ("user-persona", "T08", "domande", "question round"), ("ux-designer", "T01", "domande", "question round")]),
    ("domande del gruppo", [(FAC, "T08", "domande-gruppo", "reconcile answers, questions for the Human Manager")]),
    ("divergenza", [("analista-funzionale", "T13", "divergenza", "divergence round"), ("business-analyst", "T05", "divergenza", "divergence round"),
                    ("user-persona", "T02", "divergenza", "divergence round"), ("ux-designer", "T01", "divergenza", "divergence round")]),
    ("raccolta", [(FAC, "T04", "raccolta", "collect contributions, check guardrails")]),
    ("riformulazione", [("analista-funzionale", "T13", "riformulazione", "reformulation round"), ("business-analyst", "T05", "riformulazione", "reformulation round"),
                        ("user-persona", "T02", "riformulazione", "reformulation round"), ("ux-designer", "T01", "riformulazione", "reformulation round")]),
    ("pacchetto revisori", [(FAC, "T10", "pacchetto-revisori", "package for the Discovery reviewers")]),
    ("revisori", [(SIC, "T02", "revisione", "security review"), (PRI, "T02", "revisione", "privacy review")]),
    ("pacchetto giudice", [(FAC, "T13", "pacchetto-giudice", "package for the K1 judge")]),
    ("giudice K1", [(JUD, "T01", "giudizio1", "judge the result on the convergence criteria")]),
]
REPORT_FINALE = (FAC, "T11", "report", "final report and engagement sheet")
EVENTO_REVISORE = {"R1": ("T11", "end of Discovery"), "R2": ("T02", "before the first construction package"),
                   "R3": ("T05", "Wave closed"), "R4": ("T10", "cycle review"),
                   "RS": ("T12", "stall analysis")}
# Punti di controllo che il Coordinatore AI può scrivere (comando `--evento`); nessun altro nome è accettato.
# Nessun nome di approvazione: le scelte riservate le chiude il Manager AI con `decisione_manager_ai` (CR-036, D26).
EVENTI = ("avvio_progetto", "modalita_classificazione", "tetto_scoperta", "gate_applicabilita", "gate_domande", "esito_giudice",
          "esito_poc", "controllo_fasi", "consegna")
EVENTO_MANAGER_AI = "decisione_manager_ai"
PUNTI = ("domande_gruppo", "scoperta", "modello_giudice", "mandato", "poc", "design", "do", "promozione", "livello", "sopra_livello", "tetto", "tetto_scoperta", "altro")
LEGACY = {"scoperta": "decisione_scoperta", "modello_giudice": "modello_giudice", "mandato": "mandato_approvato",
          "poc": "poc_decisione", "design": "approvazione_design"}      # nomi dei kit precedenti, ancora letti
SCELTE_SCOPERTA = ("approva", "rilancia")
SCELTE_REVISIONE = ("approva", "rivedi")      # mandato e Design e planning: «rivedi» riporta il passo alla scheda, con il testo della decisione
CRITERI_FISSI = ["Una porta dichiarata (a una o a due vie) per ogni Decisione proposta.",
                 "Un valore proposto, o «non applicabile», per ogni materia riservata.",
                 "Al massimo cinque scelte non reversibili."]
CHIUSI = ("risposta", "risposta_ricevuta", "chiusa", "chiuso", "answered", "closed", "rinviata", "riproposta")   # rinviata: non è aperta, `passo.py` la ripropone
FASE = {"scoperta": 0, "discovery": 0, "poc": 1, "proof of concept": 1, "prova di fattibilità": 1,
        "design e planning": 2, "design and planning": 2, "design & planning": 2, "design e pianificazione": 2,
        "scale": 3, "accettazione ed esercizio": 4, "acceptance and operation": 4, "acceptance and operations": 4}

Avvio = collections.namedtuple("Avvio", "ruolo task desc wp evento giro out ins modello")


def ora():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def calc_out(ruolo, wp, task, giro=None, evento=None):
    """File di uscita dell'ordine: lo stesso che compare in `OUT` e che dice se il lavoro è fatto."""
    ev = (evento or "").split(":")
    if ev[0] in EVENTO_REVISORE:
        return f"eiraman/revisore/{ev[0]}-{ev[1] if len(ev) > 1 and ev[1] else '01'}.md"
    if ruolo == "security-officer": return "eiraman/security-report.md"
    if giro: return f"eiraman/evidenze/{wp}-{ruolo}-{task}-{giro}.md"
    return f"eiraman/evidenze/{wp}-{ruolo}-{task}.md"


def A(ruolo, task, desc, wp, evento=None, giro=None, ins=(), modello=None):
    return Avvio(ruolo, task, desc, wp, evento, giro, calc_out(ruolo, wp, task, giro, evento), tuple(ins), modello)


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
    return f"eiraman/wire/{n + 1:04d}-coordinator-to-manager-ai.md"


def file_con_prefisso(root, cartella, prefisso):
    return bool(glob.glob(os.path.join(root, "eiraman", cartella, prefisso + "*")))


def campione(pacchetti):
    """Campione dei pacchetti di una Wave per il Revisore AI: tutti quelli della classe di rischio e il 10% degli altri
    (almeno uno), scelti per impronta dell'id: lo estrae lo strumento, non il Coordinatore AI."""
    rischio = [p["id"] for p in pacchetti if p.get("classe_rischio")]
    altri = sorted((p["id"] for p in pacchetti if not p.get("classe_rischio")), key=lambda i: hashlib.sha1(i.encode()).hexdigest())
    return rischio + altri[:max(1, math.ceil(len(altri) * 0.1)) if altri else 0]


def famiglia(m):
    m = str(m or "").lower()
    return next((x for x in SCALA_MODELLI if x in m), None)


def scoperta_wp(st):
    """(work package della Scoperta, insieme dei suoi id, nuovo): i pacchetti del controllo di sicurezza («gate») non contano."""
    r = st.rilanci()
    if r:      # rilancio dell'esplorazione: nuovo pacchetto, nuovo piano del Facilitatore
        wp = "WP-S-%02d" % (r + 1)
        return wp, {wp}, not any(p.get("id") == wp for p in st.pk)
    disc = [p for p in st.wp_fase(0) if "gate" not in str(p.get("titolo", "")).lower()]
    wp = next((p["id"] for p in disc if re.search("scoperta|discovery|design thinking", str(p.get("titolo", "")).lower())), None) \
        or (disc[0]["id"] if disc else "WP-S-01")
    return wp, {p["id"] for p in disc} | {wp}, not disc


def modelli_giudice(st, ids):
    """(modello scelto, modelli ammessi): il primo della scala Claude che nessun membro del gruppo ha usato sul pacchetto
    della Scoperta. Se non ce n'è nessuno, il modello deciso dal Manager AI (`decisione_manager_ai punto=modello_giudice`), altrimenti (None, [])."""
    usati = {famiglia(e.get("modello")) for e in st.runs if e.get("wp") in ids and e.get("profilo") != JUD}
    liberi = [m for m in SCALA_MODELLI if m not in usati]
    if liberi: return liberi[0], liberi
    ov = st.deciso("modello_giudice")
    if ov and ov[-1].get("modello"): return str(ov[-1]["modello"]), [str(ov[-1]["modello"])]
    return None, []


def negativo(e):
    return str(e.get("esito", "")).strip().lower().startswith(("non", "neg", "fail"))


class Stato:
    def __init__(self, root):
        self.root = root
        self.eir = os.path.join(root, "eiraman")
        self.reg = jl(os.path.join(self.eir, "registro.jsonl"))        # punti di controllo (scrive il Coordinatore AI con --evento)
        self.amb = jl(os.path.join(self.eir, "ambiente.jsonl"))        # esecuzioni, stalli, consumi (scrive solo l'ambiente)
        self.s = jf(os.path.join(self.eir, "stato.json"))
        self.dom = jl(os.path.join(self.eir, "domande.jsonl"))
        self.pk = [p for p in (self.s.get("pacchetti") or []) if isinstance(p, dict) and p.get("id")]
        self.lavoro_libero = False
        self.runs = [e for e in self.amb if e.get("tipo") == "run"]
        if not self.runs:       # ripiego: i kit precedenti scrivevano le esecuzioni in registro.jsonl (`tipo: run`, `fonte: ambiente`)
            self.runs = [e for e in self.reg if e.get("tipo") == "run" and e.get("fonte") == "ambiente"]
        try:
            self.vuoto = open(os.path.join(self.eir, ".background_vuoto"), encoding="utf-8").read().strip()   # ultimo Stop senza task in background
        except OSError:
            self.vuoto = ""
        # in corso: ordine con file di uscita (`out`) non ancora consegnato e agente ancora vivo; fallite: consegna senza file, o troppo tempo
        self.in_corso, self.fallite = [], []
        for e in self.runs:
            if not e.get("out") or any(self.fatto_dopo(o, e.get("data")) for o in self._outs(e)): continue
            (self.in_corso if self._recente(e) and str(e.get("data", "")) > self.vuoto else self.fallite).append(e)

    def fatto_dopo(self, rel, data):
        """Il file di uscita esiste, non è vuoto ed è stato scritto dopo l'avvio dell'esecuzione (un file già presente non vale)."""
        p = os.path.join(self.root, rel)
        try:
            t = datetime.strptime(data or "", "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc).timestamp()
        except Exception:
            t = 0
        return os.path.isfile(p) and os.path.getsize(p) > 0 and os.path.getmtime(p) >= t - 2

    def fallita(self, out):
        f = [e for e in self.fallite if out in self._outs(e)]
        return f[-1] if f else None

    def deciso(self, punto):
        """Decisioni su un punto, in ordine: `decisione_manager_ai` con quel punto, o il nome precedente dei kit già aperti."""
        leg = LEGACY.get(punto)
        return [e for e in self.reg if (e.get("evento") == EVENTO_MANAGER_AI and e.get("punto") == punto) or (leg and e.get("evento") == leg)]

    def approvato(self, punto):
        """Mandato e Design: l'ultima decisione è «approva» (un nome precedente dei kit già aperti vale come approvazione); None se non c'è."""
        d = self.deciso(punto)
        if not d: return None
        return d[-1].get("evento") != EVENTO_MANAGER_AI or d[-1].get("scelta") == "approva"

    def rivedi(self, punto):
        """Decisioni «rivedi» dell'AI Manager su un punto, se l'ultima decisione è «rivedi»; altrimenti []."""
        d = self.deciso(punto)
        return [e for e in d if e.get("evento") == EVENTO_MANAGER_AI and e.get("scelta") == "rivedi"] if d and self.approvato(punto) is False else []

    def tetto_deciso(self):
        """Il tetto della Scoperta è deciso dal Manager AI (o, nei kit precedenti, scritto con le parole del Manager)."""
        return bool(self.deciso("tetto_scoperta")) or any(e.get("fonte") != "coordinatore" or e.get("parole") for e in self.ev("tetto_scoperta"))

    def _rilancio(self, e):
        return (e.get("evento") == "decisione_scoperta" or (e.get("evento") == EVENTO_MANAGER_AI and e.get("punto") == "scoperta")) \
            and "rilanc" in str(e.get("scelta", "")).lower()

    def rilanci(self):
        return sum(1 for e in self.reg if self._rilancio(e))

    def scelte_aperte(self):
        """Scelte riservate registrate dal Coordinatore e non ancora decise dal Manager AI (CR-036, D26)."""
        out = []
        for i, s in enumerate(self.reg):
            if s.get("evento") != "scelta_aperta": continue
            # una decisione con `id` chiude quella scelta; senza `id` chiude solo le scelte dello stesso punto registrate prima di lei
            if not any(d.get("evento") == EVENTO_MANAGER_AI and ((d.get("id") and d.get("id") == s.get("id")) or
                       (not d.get("id") and d.get("punto") == s.get("punto") and j > i)) for j, d in enumerate(self.reg)):
                out.append(s)
        return out

    def scelte_valide(self, n):
        """Scelte aperte al passo corrente con il file del messaggio presente."""
        return [s for s in self.scelte_aperte() if (s.get("passo") == n or s.get("punto") in ("tetto", "tetto_scoperta")) and s.get("messaggio") and os.path.isfile(os.path.join(self.root, str(s["messaggio"])))]

    def ev_s(self, nome):
        """Eventi della Scoperta in corso: dopo l'ultimo rilancio dell'esplorazione."""
        idx = max((i for i, e in enumerate(self.reg) if self._rilancio(e)), default=-1)
        return [e for i, e in enumerate(self.reg) if i > idx and (e.get("evento") or e.get("tipo")) == nome]

    @staticmethod
    def _outs(e):
        return [o.strip() for o in str(e.get("out")).split(";") if o.strip()][:1]    # la prima è l'uscita; le altre sono i percorsi consentiti

    def fatto(self, rel):
        p = os.path.join(self.root, rel)
        return os.path.isfile(p) and os.path.getsize(p) > 0

    @staticmethod
    def _recente(e):
        try:
            t = datetime.strptime(e.get("data", ""), "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
            return (datetime.now(timezone.utc) - t).total_seconds() < SCADENZA_AGENTE   # oltre: non si aspetta più, si propone il retry
        except Exception:
            return False

    def ev(self, nome):
        return [e for e in self.reg if (e.get("evento") or e.get("tipo")) == nome]

    def ha(self, nome):
        return bool(self.ev(nome))

    def aperte(self):
        return [d for d in self.dom if not d.get("risposta") and str(d.get("stato") or "").lower() not in CHIUSI]

    def rinviate(self):
        """Domande che il Manager umano ha respinto o rinviato e che il Coordinatore non ha ancora rimesso in un messaggio."""
        return [d for d in self.dom if str(d.get("stato") or "").lower() == "rinviata"]

    def aperte_valide(self, n):
        """Domande che fermano il turno: registrate con `--domanda` al passo corrente, con il file del messaggio presente."""
        return [d for d in self.aperte() if d.get("passo") == n and d.get("messaggio") and os.path.isfile(os.path.join(self.root, str(d["messaggio"])))]

    def stalli(self, n):
        return sum(1 for e in self.amb if e.get("evento") == "stallo" and e.get("passo") == n)

    def budget(self):
        """(tetto, speso, frazione) come numeri, None se non misurati."""
        b = self.s.get("budget") if isinstance(self.s.get("budget"), dict) else {}
        try:
            t, sp = float(b.get("tetto")), float(b.get("speso"))
            return t, sp, (sp / t if t > 0 else None)
        except Exception:
            return None, None, None

    def soglia_contesto(self):
        try: return int((self.s.get("limiti") or {}).get("soglia_contesto") or SOGLIA_CONTESTO)
        except (TypeError, ValueError): return SOGLIA_CONTESTO

    def contesto(self):
        try:
            return int(open(os.path.join(self.eir, ".contesto"), encoding="utf-8").read().strip())
        except Exception:
            return 0

    def wp_fase(self, n):
        return [p for p in self.pk if fase(p) == n]

    def conta(self, profilo, wps):
        return sum(1 for e in self.runs if e.get("profilo") == profilo and e.get("wp") in wps)

    def modalita(self):
        m = self.ev("modalita_classificazione")
        return (m[-1].get("modalita") if m else None) or self.s.get("modalita")


def passo(st):
    """Ritorna (n, nome, scheda, mancante, avvii, extra) del primo passo non chiuso; n = 10 quando tutto è chiuso.
    avvii: lista di Avvio, i lavori indipendenti pronti (quelli già in corso li toglie `analizza`)."""
    r = st.root
    if not (os.path.isdir(st.eir) and st.ha("avvio_progetto") and st.s):
        return 0, "Apertura", scheda(r, "apertura.md"), "avvio_progetto, eiraman/stato.json, Vista", [], []
    if not (st.ha("modalita_classificazione") and st.ha("tetto_scoperta")):
        mm = [x for x in ("modalita_classificazione", "tetto_scoperta") if not st.ha(x)]
        return 1, "Primo messaggio", scheda(r, "primo-messaggio.md"), ", ".join(mm), [], \
            ["Stima Scoperta: " + STIMA, "Registri la modalità e la proposta di tetto (non inferiore alla stima) con `--evento tetto_scoperta tetto=<…> stima=<…>`, poi la scelta aperta `--scelta … punto=tetto_scoperta` col primo messaggio: la decide il Manager AI, che di norma la porta alla persona. Il gate non ne dipende."]
    gate = [e for e in st.ev("gate_applicabilita") if str(e.get("stato", "")).lower().startswith("eseguito")]
    if not (gate and any(e.get("profilo") == "security-officer" for e in st.runs)):
        sch = scheda(r, "gate.md") + ", poi " + ("informativa.md" if st.modalita() == "informativa" else "bloccante.md")
        g = next((p["id"] for p in st.pk if "gate" in str(p.get("titolo", "")).lower()), "WP-G-01")
        av = [] if any(e.get("profilo") == "security-officer" for e in st.runs) else [A("security-officer", "T02", "applicability gate", g)]
        return 2, "Controllo di sicurezza all'apertura", sch, "esecuzione del Security Officer, gate_applicabilita (eseguito)", av, []
    if not st.tetto_deciso():
        return 3, "Scoperta", scheda(r, "scoperta.md"), "decisione del Manager AI sul tetto della Scoperta (decisione_manager_ai punto=tetto_scoperta tetto=…)", [], \
            ["La Scoperta non parte senza un tetto deciso: se non l'hai fatto registra la scelta aperta `--scelta … punto=tetto_scoperta` con la stima."]
    wp, ids, nuovo = scoperta_wp(st)
    sc = scheda(r, "scoperta.md")
    crit = f"eiraman/evidenze/{wp}-criteri.md"
    motori = f"eiraman/evidenze/{wp}-motori.md"
    nuovo_extra = ["Il Work Package della Scoperta non è ancora in stato.json: lo apre l'hook all'avvio del primo agente (titolo «Scoperta», fase «Scoperta»)."] if nuovo else []

    def out(ruolo, task, giro): return calc_out(ruolo, wp, task, giro)

    def voce(ruolo, task, giro, d):
        return A(ruolo, task, d, wp, giro=giro, ins=[crit] if st.ev_s("criteri_convergenza") and giro != "piano" else [])

    def giudice(k):
        """Giudice del giudizio k+1: IN compilato dallo strumento (pacchetto, esiti dei revisori, criteri, motori); modello calcolato."""
        giro = "corr%d" % k if k else None
        ins = [out(FAC, "T13", giro or "pacchetto-giudice"), out(SIC, "T02", giro or "revisione"), out(PRI, "T02", giro or "revisione"), crit, motori]
        m, _ = modelli_giudice(st, ids)
        return A(JUD, "T01", "judge the result on the convergence criteria", wp, giro="giudizio%d" % (k + 1), ins=ins, modello=m)

    for nome, voci in SCOPERTA:
        if nome == "giudice K1":
            if not st.fatto(out(JUD, "T01", "giudizio1")):
                j = giudice(0)
                if j.modello is None:
                    return 3, "Scoperta", scheda(r, "do.md"), "decisione del Manager AI: nessun modello libero per il giudice K1", [], \
                        ["Tutti i modelli della scala (haiku, sonnet, opus) sono già usati dai membri: la scelta del modello del giudice è del Manager AI (do.md)."
                         " Registra la scelta aperta (`--scelta … punto=modello_giudice`) con le alternative e il loro costo; il Manager AI la chiude con "
                         "`--evento decisione_manager_ai punto=modello_giudice modello=<modello> …`"] + nuovo_extra
                return 3, "Scoperta", sc, "giro «giudice K1»", [j], nuovo_extra
            continue
        pend = [voce(ru, ta, gi, d) for ru, ta, gi, d in voci if not st.fatto(out(ru, ta, gi))]
        if pend: return 3, "Scoperta", sc, f"giro «{nome}»", pend, nuovo_extra
        if nome == "piano" and not st.ev_s("criteri_convergenza"):
            return 3, "Scoperta", sc, "criteri_convergenza: fissali prima del giro di domande", [], \
                [f"Comando: python3 tools/passo.py --criteri {out(FAC, 'T01', 'piano')}"] + nuovo_extra
        if nome == "domande del gruppo" and not st.ev_s("gate_domande"):
            voci = out(FAC, "T08", "domande-gruppo")
            lim = limite_domande(r)
            if not st.deciso("domande_gruppo"):
                return 3, "Scoperta", sc, "gate_domande: scelta aperta sulle domande del gruppo (decisione del Manager AI)", [], \
                    [f"Non scegli tu le domande (al massimo {lim}) fra le voci riconciliate: registra la scelta aperta e manda il Wire `decision` al Manager AI, "
                     f"che sceglie e le porta alla persona.",
                     f"Comando: python3 tools/passo.py --scelta \"Quali domande al Manager\" <file del messaggio> punto=domande_gruppo allegato={voci} alternative=\"A: le {lim} voci a confidenza più bassa | B: altre\" stima=\"<costo>\"",
                     "Poi il Manager AI chiude con `decisione_manager_ai punto=domande_gruppo scelta=<domande scelte> (parole=<risposte> | legge=<N>)`."] + nuovo_extra
            return 3, "Scoperta", sc, "gate_domande: copia in scope.md le risposte decise dal Manager AI, passale al Facilitatore e scrivi l'evento gate_domande", [], \
                ["Comando: python3 tools/passo.py --evento gate_domande"] + nuovo_extra
    # giudizi e giri di correzione: un esito_giudice per ogni giudizio
    eg, k, esaurito, ev_g = st.ev_s("esito_giudice"), 0, False, None
    while True:
        giud = out(JUD, "T01", "giudizio%d" % (k + 1))
        ev_g = str(eg[k].get("riferimento")) if len(eg) > k and eg[k].get("riferimento") else giud
        if len(eg) <= k:
            return 3, "Scoperta", sc, "esito_giudice: registra l'esito del giudice", [], \
                [f"Comando: python3 tools/passo.py --evento esito_giudice esito=<superato|non_superato> riferimento={giud}"] + nuovo_extra
        if not negativo(eg[k]): break
        if k >= GIRI_CORREZIONE:
            esaurito = True; break
        g = "corr%d" % (k + 1)
        prec = lambda ru, ta, gi0: out(ru, ta, gi0 if k == 0 else "corr%d" % k)
        piano = [[A(FAC, "T10", "fix the package on the judge findings", wp, giro=g, ins=[ev_g, crit, prec(FAC, "T10", "pacchetto-revisori")])],
                 [A(SIC, "T02", "security review of the fixed package", wp, giro=g, ins=[ev_g, crit, out(FAC, "T10", g)]),
                  A(PRI, "T02", "privacy review of the fixed package", wp, giro=g, ins=[ev_g, crit, out(FAC, "T10", g)])],
                 [A(FAC, "T13", "package for the K1 judge with the reviewers outcomes", wp, giro=g, ins=[ev_g, crit, out(SIC, "T02", g), out(PRI, "T02", g), out(FAC, "T10", g)])]]
        for grp in piano:
            pend = [a for a in grp if not st.fatto(a.out)]
            if pend:
                return 3, f"Correzione dopo il giudice K1 (giro {k + 1} di {GIRI_CORREZIONE})", sc, "correzione sui rilievi del giudice", pend, \
                    ["Rilievi del giudice: " + ev_g] + nuovo_extra
        if not st.fatto(out(JUD, "T01", "giudizio%d" % (k + 2))):
            j = giudice(k + 1)
            if j.modello is None:
                return 3, "Scoperta", scheda(r, "do.md"), "decisione del Manager AI: nessun modello libero per il giudice K1", [], ["Vedi la scheda do.md."]
            return 3, f"Giudizio dopo il giro di correzione {k + 1}", sc, "esito_giudice (giudizio %d)" % (k + 2), [j], ["Rilievi del giudice: " + ev_g]
        k += 1
    rg = REPORT_FINALE

    def report(nome):
        return 3, nome, sc, "giro «report finale»", [A(rg[0], rg[1], rg[3], wp, giro=rg[2], ins=[crit, ev_g])], []
    if not esaurito and not st.fatto(out(rg[0], rg[1], rg[2])):
        return report("Scoperta")
    tag = "%02d" % (st.rilanci() + 1)
    r1_file = file_con_prefisso(r, "revisore", "R1-" + tag)
    if not (r1_file and sum(1 for e in st.runs if e.get("profilo") == "revisore-ai" and e.get("task") == "T11") > st.rilanci()):
        av = [] if r1_file else [A("revisore-ai", "T11", "R1: end of Discovery", "WP-R1", evento="R1:" + tag)]
        nome = "Verifica del Revisore AI sulla Scoperta" + (" (prima del messaggio al Manager)" if esaurito else "")
        return 4, nome, scheda(r, "revisore-ai.md"), "rapporto eiraman/revisore/R1-%s.md" % tag, av, \
            ([f"Il giudice ha dato esito negativo dopo {GIRI_CORREZIONE} giri di correzione: il rapporto R1 accompagna l'esito. Esito: " + ev_g] if esaurito else [])
    if esaurito:
        dec = st.deciso("scoperta")[st.rilanci():]
        if not dec:
            return 4, "Scoperta non convergente: l'esito va al Manager AI", scheda(r, "do.md"), \
                "decisione del Manager AI sulla Scoperta: mandi l'esito del giudice così com'è, con il rapporto R1; il Manager AI approva la Visione o rilancia", [], \
                ["Esito del giudice: " + ev_g, "Registra la scelta aperta (`--scelta … punto=scoperta`); il Manager AI la chiude con: python3 tools/passo.py --evento decisione_manager_ai punto=scoperta scelta=<approva|rilancia> …"]
        if not st.fatto(out(rg[0], rg[1], rg[2])):     # approvata: report finale e scheda d'ingaggio non si saltano
            return report("Scoperta approvata dal Manager: report finale")
    ok5 = st.approvato("mandato")
    if ok5 is None or (ok5 is False):
        riv = st.rivedi("mandato")
        return 5, "Scheda di ingaggio e mandato", scheda(r, "mandato.md"), \
            "decisione del Manager AI sul mandato (decisione_manager_ai punto=mandato scelta=<approva|rivedi>)", [], \
            ([f"Decisione «rivedi» del Manager AI: leggi {riv[-1].get('file')}, rivedi la scheda e il mandato e registra una nuova scelta aperta (`--scelta … punto=mandato`)"] if riv else [])
    poc = st.wp_fase(1)
    pe = st.ev("esito_poc")
    if not pe or (negativo(pe[-1]) and not st.deciso("poc")):
        wpp = poc[0]["id"] if poc else "WP-POC-01"
        av = [] if pe or st.conta("analista-funzionale", {p["id"] for p in poc}) else [A("analista-funzionale", "T05", "proof of concept feasibility", wpp)]
        return 6, "Prova di fattibilità", scheda(r, "poc.md"), "esito_poc" if not pe else "decisione del Manager AI sulla POC (esito negativo: scelta aperta, punto=poc)", av, []
    des = st.wp_fase(2)
    did = {p["id"] for p in des}
    wpd = des[0]["id"] if des else "WP-D-01"
    riv7 = st.rivedi("design")
    if riv7:      # «rivedi»: la Squad rifà il lavoro, con il testo della decisione in IN
        g = "rivedi%d" % len(riv7)
        av = [A(ru, ta, d + ", revision", wpd, giro=g, ins=[riv7[-1].get("file")]) for ru, ta, d in
              (("analista-funzionale", "T06", "backlog and workstreams"), ("ux-designer", "T02", "information architecture"))
              if not st.fatto(calc_out(ru, wpd, ta, g))]
    else:
        av = [A(ru, ta, d, wpd) for ru, ta, d in
              (("analista-funzionale", "T06", "backlog and workstreams"), ("ux-designer", "T02", "information architecture"))
              if not st.conta(ru, did)]
    if av or not st.approvato("design"):
        return 7, "Design e planning", scheda(r, "design.md"), "esecuzioni, decisione del Manager AI su Design e planning (decisione_manager_ai punto=design scelta=<approva|rivedi>)", av, \
            ([f"Decisione «rivedi» del Manager AI: {riv7[-1].get('file')}; la Squad rifà il lavoro e poi registri una nuova scelta aperta (`--scelta … punto=design`)"] if riv7 else [])
    cos = st.wp_fase(3)
    if not st.ha("controllo_fasi") or not file_con_prefisso(r, "revisore", "R2"):
        mm = "controllo_fasi" if not st.ha("controllo_fasi") else "rapporto eiraman/revisore/R2-…"
        av = [] if file_con_prefisso(r, "revisore", "R2") or not st.ha("controllo_fasi") else [A("revisore-ai", "T02", "R2: before the first construction package", "WP-R2", evento="R2")]
        return 8, "Costruzione", scheda(r, "costruzione.md"), mm, av, []
    aperti = [p for p in cos if not (chiuso(p) and file_con_prefisso(r, "evidenze", p["id"]) and file_con_prefisso(r, "abstract", p["id"]))]
    sosp = {x.get("wp") for x in st.scelte_aperte() if x.get("wp")}
    st.lavoro_libero = any(p["id"] not in sosp for p in aperti)     # un pacchetto sospeso da una scelta aperta non ferma gli altri (CR-036)
    if not cos or aperti:
        ex = []
        for p in aperti[:6]:
            n = sum(1 for e in st.runs if e.get("wp") == p["id"])
            ex.append(f"{p['id']}: esecuzioni {n}, ricevuta {'sì' if file_con_prefisso(r, 'evidenze', p['id']) else 'no'}, "
                      f"abstract {'sì' if file_con_prefisso(r, 'abstract', p['id']) else 'no'}, stato {p.get('tecnico') or '?'}"
                      + (", sospeso: scelta aperta per il Manager AI" if p["id"] in sosp else ""))
        if not cos: ex.append("Nessun pacchetto di costruzione in stato.json: aprili dal piano.")
        return 8, "Costruzione, un pacchetto alla volta", scheda(r, "costruzione.md") + ", " + scheda(r, "revisione.md"), \
            f"{len(aperti)} pacchetti non chiusi su prova" if cos else "pacchetti di costruzione", [], ex
    av = []
    for w in sorted({str(p.get("wave")) for p in cos}):
        if not file_con_prefisso(r, "revisore", "R3-" + w):
            camp = campione([p for p in cos if str(p.get("wave")) == w])
            av.append(A("revisore-ai", "T05", f"R3: Wave {w} closed", "WP-R3-" + w, evento="R3:" + w + ":" + ",".join(camp)))
    if av:
        return 8, "Chiusura della Wave", scheda(r, "revisore-ai.md"), "rapporto eiraman/revisore/R3-<Wave>", av, []
    if not file_con_prefisso(r, "revisore", "R4"):
        return 9, "Revisione del ciclo", scheda(r, "consegna.md"), "rapporto eiraman/revisore/R4-…", [A("revisore-ai", "T10", "R4: cycle review", "WP-R4", evento="R4")], []
    if not (st.ha("consegna") and glob.glob(os.path.join(st.eir, "ciclo", "*"))):
        return 9, "Consegna e revisione del ciclo", scheda(r, "consegna.md"), "consegna, revisione in eiraman/ciclo/", [], []
    return 10, "Fine", "", "", [], []


def analizza(root):
    st = Stato(root)
    n, nome, sch, manca, avvii, extra = passo(st)
    extra = list(extra)
    rs = False   # l'analisi di uno stallo (RS) non è più un passo obbligato del Coordinatore: la fa il Manager AI, che può chiederla al Revisore AI (CR-035, sezione 7)
    in_corso_out = {o for e in st.in_corso for o in st._outs(e)}
    avvii = [a for a in avvii if a.out not in in_corso_out]            # già partiti: non si avviano due volte
    tetto, speso, frac = st.budget()
    stop = frac is not None and frac >= 1
    if stop: avvii = []                                                  # tetto raggiunto: nessun avvio (Guida §8, «Wave»)
    if n == 3 and not avvii and not st.in_corso:
        ids = scoperta_wp(st)[1]
        presenti = {e.get("profilo") for e in st.runs if e.get("wp") in ids}
        obbl = [x for x in ("facilitatore-design-thinking", "analista-funzionale", "business-analyst", "ux-designer", "user-persona",
                            "revisore-sicurezza", "revisore-privacy", "giudice-k1") if x not in presenti]
        if obbl: extra.append("Ruoli obbligatori non ancora avviati: " + ", ".join(obbl))
    ap = st.aperte_valide(n)
    sv = st.scelte_valide(n)
    if n == 10: esito = "FINE"
    elif stop:
        tt = [x for x in st.scelte_aperte() if x.get("punto") == "tetto"]
        esito = ("ATTESA decisione del Manager AI sul tetto: " + ", ".join(str(x.get("id")) for x in tt) if tt else
                 "ESEGUI: tetto raggiunto, nessun avvio: registra la scelta `--scelta … punto=tetto` (alternative, stima) per il Manager AI; il turno non finisce prima")
    elif avvii: esito = "ESEGUI"          # lavoro indipendente pronto: una domanda aperta non lo ferma (Guida §5)
    elif st.in_corso: esito = "ATTESA consegna di: " + ", ".join(sorted({str(e.get("profilo")) for e in st.in_corso}))
    elif ap: esito = "ATTESA risposta del Manager a: " + "; ".join(str(d.get("id") or d.get("testo") or "?")[:40] for d in ap[:3])
    elif sv and not st.lavoro_libero: esito = "ATTESA decisione del Manager AI su: " + "; ".join(f"{x.get('id')} {x.get('punto')}" for x in sv[:3])
    else: esito = "ESEGUI"
    return dict(n=n, nome=nome, scheda=sch, manca=manca, avvii=avvii, extra=extra, esito=esito, st=st, rs=rs and bool(avvii), rinviate=st.rinviate(),
                tetto=tetto, speso=speso, frac=frac)


def comando_ordine(a):
    return f"python3 tools/passo.py --ordine {a.ruolo} {a.wp} {a.task}" + (f" --giro {a.giro}" if a.giro else "") + (f" --evento {a.evento}" if a.evento else "")


def stampa(root):
    a = analizza(root); st = a["st"]; o = []
    if st.contesto() > st.soglia_contesto():
        o.append(f"Contesto lungo ({st.contesto()} token, soglia {st.soglia_contesto()}): chiedi al Manager AI di riavviarti (messaggio Wire, task restart); la soglia la decide lui")
    if a["frac"] is not None and a["frac"] >= 0.8:
        o.append(f"Budget: speso {a['speso']:.2f} su {a['tetto']:.2f} ({a['frac'] * 100:.0f}%)" +
                 (": tetto raggiunto, nessun avvio: segnalalo al Manager AI con `--scelta … punto=tetto`" if a["frac"] >= 1 else ": oltre l'80%, scrivilo nel prossimo messaggio (RES), senza chiedere nulla"))
    o.append(f"PASSO {a['n']} · {a['nome']}" + (f" · scheda: {a['scheda']}" if a["scheda"] else ""))
    s = st.stalli(a["n"])
    if s: o.append(f"Stalli su questo passo: {s}")
    if a["manca"]: o.append("Punto di controllo mancante: " + a["manca"])
    if a["avvii"]:
        o.append("Avvii pronti (indipendenti fra loro: puoi avviarli insieme):")
        for i, av in enumerate(a["avvii"][:12], 1):
            prof, _ = trova_profilo(root, av.ruolo)
            liv, mod, eff = modello_del_ruolo(root, prof) if prof else ("?", None, None)
            if av.modello: liv, mod, eff = "giudice", av.modello, None
            o.append(f"  {i}. {av.ruolo} {av.task} · {av.desc} · {liv} {mod or 'modello da Do'}{('/' + eff) if eff else ''}")
            o.append(f"     {comando_ordine(av)}")
        if len(a["avvii"]) > 12: o.append(f"  … e altri {len(a['avvii']) - 12}")
    o += a["extra"][:8]
    ap = st.aperte_valide(a["n"])
    o.append("Domande aperte al Manager: " + (str(len(ap)) if ap else "nessuna"))
    for d in a["rinviate"][:5]:
        o.append(f"Da riproporre nel messaggio successivo al Manager (rinviata, non dà ATTESA): {d.get('id')} «{str(d.get('testo'))[:70]}» " +
                 f"(poi: passo.py --domanda \"<testo>\" <file> --riproposta {d.get('id')})")
    sc = st.scelte_aperte()
    o.append("Scelte aperte per il Manager AI: " + (", ".join(f"{x.get('id')} {x.get('punto')}" + (f" (sospende {x['wp']})" if x.get("wp") else "") for x in sc[:5]) if sc else "nessuna"))
    nr = len(st.aperte()) - len(ap)
    if nr: o.append(f"Domande aperte non registrate con --domanda al passo corrente: {nr} (non fermano il turno)")
    fl = [e for e in st.fallite if any(x.out in st._outs(e) for x in a["avvii"])]
    if fl: o.append("Consegna senza file di uscita o scaduta: " + ", ".join(sorted({str(e.get("profilo")) for e in fl})) + " (ripetizione con REF: retry nell'ordine)")
    if st.in_corso: o.append("Agenti in corso: " + ", ".join(sorted({str(e.get("profilo")) for e in st.in_corso})))
    o.append("Prossimo file Wire: " + prossimo_wire(root))
    o.append(a["esito"])
    print("\n".join(o[:40]))
    return 0


def scrivi_motori(root, st, wp, ids):
    """Un file per il giudice: modello e numero di esecuzioni di ogni ruolo sul pacchetto della Scoperta, dal registro dell'ambiente."""
    per = {}
    for e in st.runs:
        if e.get("wp") in ids and e.get("profilo") != JUD:
            d = per.setdefault(str(e.get("profilo")), {})
            m = str(e.get("modello") or "sconosciuto"); d[m] = d.get(m, 0) + 1
    rel = f"eiraman/evidenze/{wp}-motori.md"
    righe = ["# Motori dei membri del gruppo", "", "Dal registro dell'ambiente (`eiraman/ambiente.jsonl`). Una riga per ruolo.", "",
             "| Ruolo | Modello (esecuzioni) |", "|---|---|"]
    righe += [f"| {ru} | " + ", ".join(f"{m} ({n})" for m, n in sorted(d.items())) + " |" for ru, d in sorted(per.items())]
    os.makedirs(os.path.join(root, "eiraman", "evidenze"), exist_ok=True)
    with open(os.path.join(root, rel), "w", encoding="utf-8") as f: f.write("\n".join(righe) + "\n")
    return rel


def ordine(root, ruolo, wp, task=None, extra_in=(), evento=None, giro=None):
    import valida_wire as VW
    st = Stato(root)
    prof, cart = trova_profilo(root, ruolo)
    if prof is None and ruolo != JUD:
        sys.exit(f"«{ruolo}» non è l'id di un Role Profile del registro")
    if prof and not task: task = ((prof.get("catalogo") or [{}])[0]).get("id") or "T01"
    task = task or "T01"
    pronto = next((x for x in analizza(root)["avvii"] if x.ruolo == ruolo and x.wp == wp and x.task == task and (not giro or x.giro == giro)), None)
    if ruolo == JUD and not pronto:
        sys.exit("giudice-k1 non è fra gli avvii pronti del passo corrente: esegui `python3 tools/passo.py`")
    giro = giro or (pronto.giro if pronto else None)
    ins = []
    if prof:
        ins.append(f"{cart}/PROFILO.md")
        if os.path.isfile(os.path.join(root, cart, "..", "FAMIGLIA.md")): ins.append(os.path.dirname(cart) + "/FAMIGLIA.md")
        if os.path.isfile(os.path.join(root, cart, "ALLEGATO.md")): ins.append(f"{cart}/ALLEGATO.md")
    if os.path.isfile(os.path.join(root, "richiesta.md")): ins.append("richiesta.md")
    ev = (evento or "").split(":")
    camp = ev[2].split(",") if len(ev) > 2 and ev[2] else []
    mod_rich = []
    if pronto and pronto.ins:
        if ruolo == JUD:
            scoperta_wp_ = scoperta_wp(st)
            motori = scrivi_motori(root, st, wp, scoperta_wp_[1])
            mancano = [p for p in pronto.ins if not st.fatto(p)]
            if mancano: sys.exit("mancano i file per il giudice: " + ", ".join(mancano))
        ins += list(pronto.ins)
    out = calc_out(ruolo, wp, task, giro, evento)
    if ev and ev[0] in EVENTO_REVISORE:
        ins += ["eiraman/registro.jsonl", "eiraman/ambiente.jsonl", "eiraman/stato.json", "eiraman/domande.jsonl", "eiraman/wire/", "eiraman/security-report.md",
                "eiraman/interprete/registro.jsonl", "eiraman/vista/manager.md", "manager/"] + [f"eiraman/evidenze/{c}" for c in camp]
        if ev[0] == "RS":
            ins += sorted(os.path.relpath(f, root) for f in glob.glob(os.path.join(root, "eiraman", "revisore", "STALLO-%s-*" % (ev[1] if len(ev) > 1 else "")))) + \
                   ["CONTROLLORE.md", "schede/", "RIFERIMENTO.md", "tools/", "guide/"]
        obj = f"execute catalog task {task}, event {ev[0]} ({EVENTO_REVISORE[ev[0]][1]})"
        must = "read PROFILO.md first ; count with tools, examine only the exceptions ; answer in Wire with RES EV VRD ISS"
        never = "do not read allegati/ or real data ; do not start agents ; do not soften findings ; do not write outside OUT"
    else:
        obj = f"execute catalog task {task}" + (f", round {giro}" if giro else "")
        must = "read PROFILO.md first ; report only what changed ; answer in Wire with RES EV VRD"
        never = "do not read allegati/ or real data ; do not start agents ; do not write outside OUT"
    if ruolo == JUD: must = "judge the result on the convergence criteria only ; answer in Wire with VRD ISS"
    md = {"informativa": "informative", "bloccante": "blocking"}.get(str(st.modalita() or "").lower())
    if md: must += f" ; classification mode: {md}"
    outs = [out] + [p for p in (prof or {}).get("scritture_consentite", []) if isinstance(p, str)]
    ins += list(extra_in)
    fall = st.fallita(out)
    msg = "\n".join([f"@{ruolo} coordinator #{wp} T:{task} W0.2", f"OBJ: {obj}", "IN: " + " ; ".join(dict.fromkeys(ins)),
                     "OUT: " + " ; ".join(dict.fromkeys(outs)), f"CRIT: deliverable of task {task} complete, evidence in the first OUT path",
                     f"MUST: {must}", f"NEVER: {never}"] + ([f"REF: retry {fall.get('id')}"] if fall else [])) + "\n"
    W = jf(os.path.join(root, "role-profiles", "_dialetto", "wire.json")) or VW.carica()
    err = VW.check(msg, W)
    if err: sys.exit("ordine non valido: " + "; ".join(err))
    if prof:
        liv, mod, eff = modello_del_ruolo(root, prof)
        ag = os.path.isfile(os.path.join(root, ".claude", "agents", ruolo + ".md"))
        sys.stderr.write(f"Livello {liv}. Avvio: " + (f'Agent(subagent_type="{ruolo}")' if ag else f'Agent(model="{mod}")  # sforzo {eff}: lo strumento Agent non lo espone') + "\n")
    else:
        m = pronto.modello if pronto else None
        sys.stderr.write(f'giudice-k1: nessun profilo. Avvio: Agent(model="{m}")  # primo modello della scala che nessun membro ha usato\n')
    sys.stdout.write(msg)
    return 0


def scrivi_evento(root, nome, campi, fonte="coordinatore"):
    d = {"evento": nome, "fonte": fonte, "data": ora()}
    d.update(campi)
    with open(os.path.join(root, "eiraman", "registro.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps(d, ensure_ascii=False) + "\n")
    return d


def richiedi_eiraman(root):
    if not os.path.isdir(os.path.join(root, "eiraman")):
        sys.exit(f"manca la cartella eiraman/ in {root}: il progetto non è aperto (scheda apertura.md) oppure sei nella cartella sbagliata (usa --root)")


def cmd_evento(root, a):
    richiedi_eiraman(root)
    if not a or (a[0] not in EVENTI and a[0] != EVENTO_MANAGER_AI):
        sys.exit("uso: passo.py --evento <nome> [chiave=valore]...\nNomi ammessi: " + ", ".join(EVENTI) + ", " + EVENTO_MANAGER_AI + " (solo il Manager AI)" +
                 ("\n«%s» non è un punto di controllo ammesso: le scelte riservate le chiude il Manager AI" % a[0] if a else "") + "\n(criteri_convergenza: usa --criteri; scelte: usa --scelta)")
    campi = {}
    for x in a[1:]:
        if "=" not in x: sys.exit(f"«{x}»: scrivi chiave=valore")
        k, v = x.split("=", 1); campi[k] = v
    fonte = "coordinatore"
    if a[0] == EVENTO_MANAGER_AI:
        fonte = decisione_manager_ai(root, campi)
    if a[0] == "tetto_scoperta" and not (campi.get("tetto") and campi.get("stima")):
        sys.exit("tetto_scoperta: serve tetto=<euro e giorni, non inferiore alla stima> stima=<la stima di passo.py>; lo scrivi tu, non è un'approvazione (CR-036)")
    if a[0] == "esito_giudice" and "esito" not in campi: sys.exit("esito_giudice: serve esito=<superato|non_superato>")
    scrivi_evento(root, a[0], campi, fonte)
    print(f"evento {a[0]} scritto in eiraman/registro.jsonl")
    if a[0] == EVENTO_MANAGER_AI: wire_decisione(root, campi)
    return 0


def decisione_manager_ai(root, campi):
    """Controlli di `decisione_manager_ai` (solo il Manager AI): completa `campi`; ritorna la `fonte`."""
    import fine_turno
    mio = [os.environ[k] for k in ("CLAUDE_CODE_SESSION_ID", "CLAUDE_SESSION_ID", "CLAUDE_CODE_HOST_SESSION_ID") if os.environ.get(k)]
    mgr = fine_turno.sessione_manager_ai(root)
    if mio and not (set(mio) & set(mgr)):
        sys.exit("decisione_manager_ai: la scrive solo il Manager AI; la tua sessione non è in eiraman/.sessione-manager-ai. "
                 "Una scelta aperta non la chiudi tu: aspetti la decisione (CR-036, D26)")
    campi["verificata"] = "sì" if mio else "no (sessione non leggibile)"
    st = Stato(root)
    sid = campi.get("id")
    if sid:
        s = next((x for x in st.scelte_aperte() if x.get("id") == sid), None)
        if not s: sys.exit(f"{sid} non è una scelta aperta")
        campi.setdefault("punto", s.get("punto"))
    if campi.get("punto") not in PUNTI: sys.exit("serve punto=<" + "|".join(PUNTI) + "> (o id=<scelta aperta>)")
    if not sid:      # una sola scelta aperta per quel punto: ne scrive anche l'id
        una = [x for x in st.scelte_aperte() if x.get("punto") == campi["punto"]]
        if len(una) == 1: campi["id"] = una[0].get("id")
    if not campi.get("scelta"): sys.exit("serve scelta=\"<che cosa è deciso>\"")
    if not (campi.get("legge") or campi.get("parole")):
        sys.exit("serve legge=<N> (decisa da te, la legge applicata) oppure parole=\"…\" (la risposta del Manager umano, alla lettera)")
    if campi["punto"] == "scoperta" and campi["scelta"] not in SCELTE_SCOPERTA: sys.exit("punto=scoperta: scelta=<approva|rilancia>")
    if campi["punto"] in ("mandato", "design") and campi["scelta"] not in SCELTE_REVISIONE:
        sys.exit(f"punto={campi['punto']}: scelta=<approva|rivedi> (altri valori non chiudono il passo); con «rivedi» scrivi motivo=\"…\"")
    if campi["punto"] == "tetto_scoperta" and not campi.get("tetto"): sys.exit("punto=tetto_scoperta: serve tetto=<euro e giorni>")
    if campi.get("scelta") == "rivedi":
        if not campi.get("motivo"): sys.exit("scelta=rivedi: serve motivo=\"…\" (che cosa rivedere): va in IN della revisione")
        n = len([e for e in st.deciso(campi["punto"]) if e.get("scelta") == "rivedi"]) + 1
        rel = f"eiraman/evidenze/decisione-{campi['punto']}-rivedi-{n}.md"
        os.makedirs(os.path.join(root, "eiraman", "evidenze"), exist_ok=True)
        with open(os.path.join(root, rel), "w", encoding="utf-8") as f:
            f.write(f"# Decisione del Manager AI: rivedere {campi['punto']}\n\n{campi['scelta']}: {campi['motivo']}\n\n" +
                    (f"Legge applicata: {campi['legge']}\n" if campi.get("legge") else f"Parole del Manager umano: {campi.get('parole')}\n"))
        campi["file"] = rel
    if campi["punto"] == "modello_giudice" and not campi.get("modello"): sys.exit("punto=modello_giudice: serve modello=<modello>")
    return "manager-ai"


def wire_decisione(root, campi):
    """Messaggio Wire (`answer`) con la decisione, per il Coordinatore AI che è fermo in ATTESA: lo scrive lo strumento, lo manda il Manager AI."""
    import valida_wire as VW
    wp = (next((x.get("wp") for x in Stato(root).reg if x.get("evento") == "scelta_aperta" and x.get("id") == campi.get("id")), None)) or "decision"
    chi = f'Manager words "{campi["parole"][:400].replace("!", ".")}"' if campi.get("parole") else f"AI Manager decided, law {campi.get('legge')}"
    msg = (f"@coordinator manager-ai #{wp} T:answer W0.2\n"
           f"RES: decision {campi.get('id') or ''} {campi['punto']}: {campi['scelta']} ; {chi}" + (f" ; file {campi['file']}" if campi.get("file") else "") + "\n"
           "NEXT: record as decision of the AI Manager\nREF: eiraman/registro.jsonl\n")
    W = jf(os.path.join(root, "role-profiles", "_dialetto", "wire.json")) or VW.carica()
    err = VW.check(msg, W)
    if err:
        print("Wire della decisione non valido, non scritto (" + "; ".join(err) + "): scrivilo a mano per il Coordinatore AI"); return
    w = os.path.join(root, "eiraman", "wire"); os.makedirs(w, exist_ok=True)
    n = max([int(m.group(1)) for f in glob.glob(os.path.join(w, "*")) for m in [re.match(r"(\d+)", os.path.basename(f))] if m] or [0]) + 1
    rel = f"eiraman/wire/{n:04d}-manager-ai-to-coordinator.md"
    with open(os.path.join(root, rel), "w", encoding="utf-8") as f: f.write(msg)
    print(f"{rel} scritto: manda ora il suo testo al Coordinatore AI (messaggio `answer`), che è in ATTESA")


def cmd_scelta(root, testo, messaggio, campi):
    """Scelta riservata per il Manager AI (CR-036, D26): il Coordinatore AI non chiede un'approvazione, registra e prosegue."""
    richiedi_eiraman(root)
    st = Stato(root)
    if not os.path.isfile(os.path.join(root, messaggio)): sys.exit(f"il file del messaggio non esiste: {messaggio}")
    if campi.get("punto") not in PUNTI: sys.exit("serve punto=<" + "|".join(PUNTI) + ">")
    if campi["punto"] == "domande_gruppo" and not os.path.isfile(os.path.join(root, campi.get("allegato") or "")):
        sys.exit("punto=domande_gruppo: serve allegato=<file delle voci riconciliate del Facilitatore> (esistente)")
    for k in ("alternative", "stima"):
        if not campi.get(k): sys.exit(f"serve {k}=…: le alternative con il loro effetto e la stima (se non misurata: «sconosciuta»)")
    nums = [int(m.group(1)) for e in st.reg for m in [re.match(r"S-(\d+)", str(e.get("id", "")))] if m]
    tetto, speso, frac = st.budget()
    d = {"id": "S-%03d" % (max(nums, default=0) + 1), "testo": testo, "passo": passo(st)[0], "messaggio": messaggio,
         "spesa": {"speso": speso, "tetto": tetto} if speso is not None else "sconosciuta", **campi}
    scrivi_evento(root, "scelta_aperta", d)
    if campi["punto"] == "tetto":      # tetto di spesa raggiunto: l'ambiente avvisa il Manager AI, come per lo stallo
        import fine_turno
        fine_turno.scrivi_wire_ambiente(st.eir, d["passo"], f"spend cap reached ; open choice {d['id']} ; see eiraman/registro.jsonl", task="cap")
    print(f"scelta {d['id']} registrata al passo {d['passo']} per il Manager AI: non è una richiesta di approvazione; prosegui con il lavoro che non ne dipende")
    return 0


def sezione_criteri(testo):
    righe = testo.splitlines()
    for i, r in enumerate(righe):
        m = re.match(r"^(#{1,6})\s+(.*)$", r)
        if m and re.search(r"criteri di convergenza|convergence criteria", m.group(2), re.I):
            liv, fine = len(m.group(1)), len(righe)
            for j in range(i + 1, len(righe)):
                m2 = re.match(r"^(#{1,6})\s", righe[j])
                if m2 and len(m2.group(1)) <= liv: fine = j; break
            return "\n".join(righe[i + 1:fine]).strip()
    return None


def cmd_criteri(root, piano):
    richiedi_eiraman(root)
    st = Stato(root)
    if st.ev_s("criteri_convergenza"):
        sys.exit("i criteri di convergenza sono già fissati: dopo la prima conferma non cambiano")
    p = os.path.join(root, piano)
    if not os.path.isfile(p): sys.exit(f"manca il piano del Facilitatore: {piano}")
    sez = sezione_criteri(open(p, encoding="utf-8").read())
    if not sez: sys.exit("nel piano non trovo la sezione «Criteri di convergenza» (un titolo che li nomina)")
    wp = scoperta_wp(st)[0]
    rel = f"eiraman/evidenze/{wp}-criteri.md"
    testo = "# Criteri di convergenza\n\nFissati prima del giro di domande; dopo non cambiano.\n\n## Proposti dal Facilitatore\n\n" + sez + \
            "\n\n## Fissi del kit\n\n" + "\n".join(f"- {c}" for c in CRITERI_FISSI) + "\n"
    os.makedirs(os.path.join(root, "eiraman", "evidenze"), exist_ok=True)
    with open(os.path.join(root, rel), "w", encoding="utf-8") as f: f.write(testo)
    scrivi_evento(root, "criteri_convergenza", {"file": rel, "piano": piano, "impronta": "sha256:" + hashlib.sha256(testo.encode("utf-8")).hexdigest()})
    print(f"criteri fissati in {rel}")
    return 0


def riscrivi_domande(path, cambia):
    """Riscrive domande.jsonl applicando `cambia(d)` a ogni domanda; ritorna le domande cambiate."""
    righe, cambiate = [], []
    for r in open(path, encoding="utf-8"):
        if not r.strip(): continue
        try: d = json.loads(r)
        except Exception: righe.append(r.rstrip("\n")); continue
        if isinstance(d, dict) and cambia(d): cambiate.append(d)
        righe.append(json.dumps(d, ensure_ascii=False))
    with open(path, "w", encoding="utf-8") as f: f.write("\n".join(righe) + "\n")
    return cambiate


def cmd_domanda(root, testo, messaggio, riproposta=None):
    richiedi_eiraman(root)
    st = Stato(root)
    if not os.path.isfile(os.path.join(root, messaggio)): sys.exit(f"il file del messaggio non esiste: {messaggio}")
    n = passo(st)[0]
    nums = [int(m.group(1)) for d in st.dom for m in [re.match(r"D-(\d+)", str(d.get("id", "")))] if m]
    d = {"id": "D-%03d" % (max(nums, default=0) + 1), "data": ora()[:10], "testo": testo, "stato": "aperta", "passo": n,
         "messaggio": messaggio, "addressee": "Manager (via Manager AI)"}
    if riproposta and not any(x.get("id") == riproposta and str(x.get("stato") or "").lower() == "rinviata" for x in st.dom):
        sys.exit(f"{riproposta} non è una domanda rinviata")
    norm = lambda t: " ".join(str(t).lower().split())
    with open(os.path.join(st.eir, "domande.jsonl"), "a", encoding="utf-8") as f: f.write(json.dumps(d, ensure_ascii=False) + "\n")
    # una domanda rinviata rimessa nel messaggio (id dato, o stesso testo) non resta da riproporre
    chiuse = riscrivi_domande(os.path.join(st.eir, "domande.jsonl"), lambda x: (
        str(x.get("stato") or "").lower() == "rinviata" and (x.get("id") == riproposta or norm(x.get("testo")) == norm(testo))
        and x.update(stato="riproposta", riproposta_da=d["id"], data_riproposta=ora()) is None))
    print(f"domanda {d['id']} registrata al passo {n}" + (f"; riproposta: {', '.join(x['id'] for x in chiuse)}" if chiuse else ""))
    return 0


def cmd_risposta(root, did, resto):
    richiedi_eiraman(root)
    esito = next((x.split("=", 1)[1] for x in resto if x.startswith("esito=")), None)
    files = [x for x in resto if not x.startswith("esito=")]
    if esito not in (None, "rinviata"): sys.exit("esito ammesso: `esito=rinviata` (domanda respinta o rinviata dal Manager)")
    if esito is None and len(files) != 1: sys.exit("uso: passo.py --risposta <id domanda> <file della risposta> | esito=rinviata [<file>]")
    if len(files) > 1: sys.exit("un solo file della risposta")
    rif = files[0] if files else None
    p = os.path.join(root, "eiraman", "domande.jsonl")
    def cambia(d):
        if d.get("id") != did: return False
        if esito == "rinviata":
            d["stato"], d["data_rinvio"] = "rinviata", ora()
            if rif: d["rinviata_con"] = rif
        else:
            d["stato"], d["risposta"], d["data_risposta"] = "risposta", rif, ora()
        return True
    if not riscrivi_domande(p, cambia): sys.exit(f"domanda {did} non trovata")
    print(f"domanda {did} " + ("rinviata: passo.py la ripropone nel messaggio successivo" if esito else "chiusa"))
    return 0


def agenti_per_stato(root):
    """Stato per gli agenti (CR-035, proposta sezione 5.1): ciò che serve a un agente e non a una persona, ricavato dai registri."""
    a = analizza(root); st = a["st"]
    pacchetti = []
    for p in st.pk:
        outs = []
        for e in st.runs:
            if e.get("wp") == p["id"]:
                o = st._outs(e)
                if o: outs.append({"profilo": e.get("profilo"), "out": o[0], "esiste": st.fatto(o[0])})
        pacchetti.append({"id": p["id"], "uscite": outs})
    storia = jl(os.path.join(st.eir, ".passo_storia.jsonl"))[-1:]
    respinti = [{"data": e.get("data"), "motivo": e.get("motivo")} for e in st.amb if e.get("evento") == "avvio_respinto"][-5:]
    tetto, speso, frac = st.budget()
    cons = [e for e in st.amb if e.get("evento") == "consumi"][-1:]
    stime = [{"voce": e.get("evento"), "id": e.get("id") or e.get("punto"), "stima": e.get("stima"), "data": e.get("data")} for e in st.reg if e.get("stima")]
    dec = [e for e in st.reg if e.get("evento") == EVENTO_MANAGER_AI][-5:]
    return {"aggiornato": ora(), "passo": {"n": a["n"], "nome": a["nome"], "esito": a["esito"], "manca": a["manca"]},
            "ultimo_passo": storia[0] if storia else None, "stalli": st.stalli(a["n"]),
            "pacchetti": pacchetti,
            "domande_aperte": [{"id": d.get("id"), "testo": d.get("testo"), "messaggio": d.get("messaggio")} for d in st.aperte()],
            "domande_rinviate": [{"id": d.get("id"), "testo": d.get("testo")} for d in st.rinviate()],
            "avvii_respinti": respinti, "in_corso": sorted({str(e.get("profilo")) for e in st.in_corso}),
            "spesa": {"tetto": tetto, "speso": speso, "frazione": frac, "per_agente": cons[0].get("per_agente") if cons else None,
                      "contesto": st.contesto() or None, "soglia_contesto": st.soglia_contesto()},
            "contesto": [{k: x.get(k) for k in ("agente", "file", "modello", "turni", "contesto")} for x in (cons[0].get("per_sessione") or [])] if cons else None,
            "stime": stime,
            "scelte_aperte": [{k: x.get(k) for k in ("id", "punto", "testo", "alternative", "stima", "wp", "messaggio", "spesa", "data")} for x in st.scelte_aperte()],
            "scelte_decise": [{k: d.get(k) for k in ("id", "punto", "scelta", "legge", "parole", "data")} for d in dec]}


def aggiorna_stato_agenti(root):
    """Scrive in `eiraman/stato.json`, chiave `agenti`, i dati misurati dagli strumenti; il resto del file è del Coordinatore."""
    sp = os.path.join(root, "eiraman", "stato.json")
    s = jf(sp)
    if not s: return False
    s["agenti"] = agenti_per_stato(root)
    with open(sp + ".tmp", "w", encoding="utf-8") as f: json.dump(s, f, ensure_ascii=False, indent=2)
    os.replace(sp + ".tmp", sp)
    return True


def limite_domande(root):
    try: return int(((jf(os.path.join(root, "eiraman", "stato.json")).get("limiti") or {}).get("domande_per_messaggio")) or LIMITE_DOMANDE)
    except (TypeError, ValueError): return LIMITE_DOMANDE


def id_sessione(root):
    for k in ("CLAUDE_SESSION_ID", "CLAUDE_CODE_SESSION_ID"):
        if os.environ.get(k): return os.environ[k]
    base = os.path.join(os.environ.get("CLAUDE_CONFIG_DIR") or os.path.expanduser("~/.claude"), "projects", re.sub(r"[^A-Za-z0-9]", "-", root))
    fs = sorted(glob.glob(os.path.join(base, "*.jsonl")), key=os.path.getmtime)
    return os.path.splitext(os.path.basename(fs[-1]))[0] if fs else None


def main(a):
    if a == ["--version"]:
        print(f"passo.py {__version__}"); return 0
    root = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
    if "--root" in a:
        i = a.index("--root"); root = a[i + 1]; a = a[:i] + a[i + 2:]
    root = os.path.abspath(root)
    if a and a[0] == "--sessione":
        s = id_sessione(root)
        if not s: sys.exit("identificativo di sessione non trovato (né in CLAUDE_SESSION_ID né fra le trascrizioni del progetto)")
        import fine_turno
        if s in fine_turno.sessione_manager_ai(root): sys.exit("questa è la sessione del Manager AI, non quella del Coordinatore AI: non scrivo il suo identificativo")
        print(s); return 0
    if a and a[0] == "--scelta" and len(a) >= 3:
        campi = {}
        for x in a[3:]:
            if "=" not in x: sys.exit(f"«{x}»: scrivi chiave=valore")
            k, v = x.split("=", 1); campi[k] = v
        return cmd_scelta(root, a[1], a[2], campi)
    if a and a[0] == "--evento": return cmd_evento(root, a[1:])
    if a and a[0] == "--criteri" and len(a) == 2: return cmd_criteri(root, a[1])
    if a and a[0] == "--sessione-manager":
        # sempre entrambi gli id della sessione: l'UUID che vede l'hook (`session_id`, per permessi.py) e l'id `local_…` dell'app
        # (il campo `to` di SendMessage, per controlla_messaggio.py), più gli argomenti
        ids = []
        for k in ("CLAUDE_CODE_SESSION_ID", "CLAUDE_SESSION_ID", "CLAUDE_CODE_HOST_SESSION_ID"):
            if os.environ.get(k): ids.append(os.environ[k])
        ids += a[1:]
        if not ids and id_sessione(root): ids.append(id_sessione(root))
        ids = list(dict.fromkeys(ids))
        if not ids: sys.exit("identificativo di sessione non trovato: passalo come argomento (l'UUID e l'id `local_…` di questa sessione)")
        os.makedirs(os.path.join(root, "eiraman"), exist_ok=True)      # il Manager AI la scrive per primo, prima che il Coordinatore apra il progetto
        with open(os.path.join(root, "eiraman", ".sessione-manager-ai"), "w", encoding="utf-8") as f: f.write("\n".join(ids) + "\n")
        print("eiraman/.sessione-manager-ai scritto: " + ", ".join(ids)); return 0
    if a and a[0] == "--domanda" and len(a) in (3, 5) and (len(a) == 3 or a[3] == "--riproposta"):
        return cmd_domanda(root, a[1], a[2], a[4] if len(a) == 5 else None)
    if a and a[0] == "--risposta" and len(a) in (3, 4): return cmd_risposta(root, a[1], a[2:])
    if a and a[0] == "--ordine":
        rest, extra, evento, giro, pos, i = a[1:], [], None, None, [], 0
        while i < len(rest):
            if rest[i] == "--in": extra.append(rest[i + 1]); i += 2
            elif rest[i] == "--evento": evento = rest[i + 1]; i += 2
            elif rest[i] == "--giro": giro = rest[i + 1]; i += 2
            else: pos.append(rest[i]); i += 1
        if len(pos) < 2: sys.exit("uso: passo.py --ordine <ruolo> <work-package> [<task>] [--giro G] [--in PERCORSO]... [--evento R1]")
        if evento and evento.split(":")[0] in EVENTO_REVISORE and len(pos) == 2: pos.append(EVENTO_REVISORE[evento.split(":")[0]][0])
        return ordine(root, pos[0], pos[1], pos[2] if len(pos) > 2 else None, extra, evento, giro)
    if a and a[0].startswith("--"): sys.exit("opzione sconosciuta: " + a[0] + " (vedi la guida in testa a passo.py)")
    return stampa(root)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
