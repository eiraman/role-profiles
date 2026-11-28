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
  python3 tools/passo.py --deroga <anticipa|posticipa|ripeti|salta> legge=<1-4> motivo="…" [passo=<n>] [task=<file di uscita|Txx>] [ruolo=<id>] [ingressi=<file;file>]
      Deroga del Manager AI al Coordinatore AI (CR-038, D32), solo dalla sessione del Manager AI: `anticipa` avvia ora un'azione (ruolo, task, wp [giro, ingressi,
      evento_revisore]); `posticipa` la rinvia fino a una condizione (`fino_a=<data>` | `finche_manca=<file>` | `finche_non=<evento>`); `ripeti` rifà un task, un ruolo o
      una fase (3, 6, 7 aprono un'altra iterazione; 8 rifà le revisioni) con gli ingressi indicati; `salta` toglie un'azione superflua (ruolo o task, mai un passo).
      `passo.py` la applica a ogni calcolo e scrive il Wire `deroga` per il Coordinatore.
  python3 tools/passo.py --pacchetto <id> fase=<apertura|scoperta|poc|design|costruzione|consegna> [titolo=…] [avanzamento=…] [wave=…]
      Apre o aggiorna un pacchetto in stato.json con la fase normalizzata (CR-040): la fase non si scrive a mano. I sinonimi comuni (scale, build…) si
      accettano; un nome fuori elenco è rifiutato. Un pacchetto senza fase riconosciuta compare in `agenti.avvisi_pacchetti`.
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
Scoperta, POC e Design sono iterativi (CR-037): un giro, una sintesi, un controllo, la decisione del Manager AI (`integra` | `chiudi`,
`decisione_manager_ai punto=iterazione_<fase>`); gli ingressi di ogni ordine li compila `--ordine`. Punti di controllo: avvio_progetto; modalita_classificazione e tetto_scoperta (li scrive il Coordinatore, con la stima: nessuna
approvazione); gate_applicabilita; criteri_convergenza; esito_giudice (uno per giudizio); esito_poc; controllo_fasi;
consegna. Le scelte riservate (CR-036, D26) non le chiude il Coordinatore: le chiude il Manager AI con `decisione_manager_ai`
(`punto` = scoperta, modello_giudice, mandato, poc, design, tetto…). Si leggono ancora, per i progetti già aperti, i nomi
precedenti: decisione_scoperta, modello_giudice, mandato_approvato, poc_decisione, approvazione_design. I rapporti del Revisore AI stanno in eiraman/revisore/.
Il piano della Scoperta è una convenzione del kit, da qualificare."""
import collections, glob, hashlib, json, math, os, re, subprocess, sys, time
from datetime import datetime, timezone

__version__ = "0.8.4"
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

STIMA = "12 avvii, 2-5 USD (stima non misurata); circa 9 avvii in più per ogni iterazione aggiunta"
# Scoperta e Design iterativi (CR-037, D29 e D30): ruoli dell'iterazione, in ordine di priorità, accanto al Facilitatore. Quanti ne servono dipende dalla
# dimensione del progetto, o da `limiti.ruoli_iterazione` in stato.json (un numero, o l'elenco degli id), che il Manager AI può cambiare.
ORDINE_RUOLI = (("business-analyst", "T05"), ("ux-designer", "T01"), ("analista-funzionale", "T13"), ("user-persona", "T02"))
SCALA_MODELLI = ("haiku", "sonnet", "opus")
SCADENZA_AGENTE = 900         # secondi: oltre, un agente senza file di uscita è dato per fallito (si propone il retry)
SOGLIA_CONTESTO = 150000     # token oltre i quali il Coordinatore chiede il riavvio: valore indicativo (CR-036, D26: il contesto di base dell'ambiente è ~74.000 e il
                             # costo oltre i 100.000 di Haiku è di centesimi); il Manager AI lo cambia nel progetto con `limiti.soglia_contesto` in stato.json
LIMITE_DOMANDE = 5           # domande per messaggio al Manager umano, se `stato.json` non dice altro (`limiti.domande_per_messaggio`)
FAC, SIC, PRI, JUD = "facilitatore-design-thinking", "revisore-sicurezza", "revisore-privacy", "giudice-k1"
# (gruppo, [(ruolo, task, giro, descrizione in inglese)]): i gruppi si fanno in ordine; dentro un gruppo gli avvii sono
# indipendenti. Ogni voce ha un file di uscita proprio: eiraman/evidenze/<wp>-<ruolo>-<task>-<giro>.md
REPORT_FINALE = (FAC, "T11", "report", "final report and engagement sheet")
EVENTO_REVISORE = {"R1": ("T11", "end of Discovery"), "R2": ("T02", "before the first construction package"),
                   "R3": ("T05", "Wave closed"), "R4": ("T10", "cycle review"),
                   "RS": ("T12", "stall analysis")}
# Punti di controllo che il Coordinatore AI può scrivere (comando `--evento`); nessun altro nome è accettato.
# Nessun nome di approvazione: le scelte riservate le chiude il Manager AI con `decisione_manager_ai` (CR-036, D26).
EVENTI = ("avvio_progetto", "modalita_classificazione", "tetto_scoperta", "gate_applicabilita", "gate_scopo_invariato", "esito_giudice",
          "esito_poc", "controllo_fasi", "consegna")
EVENTO_MANAGER_AI = "decisione_manager_ai"
PUNTI = ("visione", "iterazione_scoperta", "iterazione_poc", "iterazione_design", "modello_giudice", "mandato", "do", "promozione", "livello", "sopra_livello", "tetto", "tetto_scoperta", "altro")
LEGACY = {"scoperta": "decisione_scoperta", "modello_giudice": "modello_giudice", "mandato": "mandato_approvato",
          "poc": "poc_decisione", "design": "approvazione_design"}      # nomi dei kit precedenti, ancora letti
# Controlli obbligatori della Guida (MUST): una deroga non li salta né li rinvia oltre la chiusura (CR-038, revisione). Ruolo «di costruzione»: sviluppatori, engineer, operations, tester e simili.
PROTETTI = ("security-officer", "revisore-sicurezza", "revisore-privacy", "giudice-k1", "revisore-ai")
ESSENZIALI = ("analista-funzionale",)      # produce il backlog del Design (T06) che serve a D38, D39 e D41, ed è membro del Discovery group (Guida §8): non si salta
COSTRUZIONE_RE = re.compile(r"(developer|engineer|dba|operations|incident|release|admin|steward|specialist|tester|writer|web-designer)")      # ruoli che scrivono nel prodotto o lo mettono in esercizio
SCELTE_ITERAZIONE = ("integra", "chiudi")      # fine di ogni iterazione: la decide il Manager AI
SCELTE_REVISIONE = ("approva", "rivedi")      # mandato e Design e planning: «rivedi» riporta il passo alla scheda, con il testo della decisione
# Il giudice risponde a una domanda: «Sappiamo abbastanza per costruire ciò che la persona ha chiesto?» (CR-039, D35). Porta, costo di annullamento, consenso e
# posizioni dei membri sono note, non motivi di esito negativo. Le Decisioni del gruppo sono Decisioni **proposte** e confermate dal Manager umano o dal Manager AI.
CRITERI_FISSI = ["Ogni bisogno della richiesta e delle risposte del Manager ha una fonte di decisione: parole del Manager, decisione del Manager AI, Decisione proposta dal gruppo e confermata, oppure punto aperto dichiarato.",
                 "Non ci sono contraddizioni fra le fonti.",
                 "Ogni materia riservata ha un valore proposto o un punto aperto.",
                 "I rischi per le persone e per i dati sono indicati."]
ESITI_GIUDICE = ("convergente", "convergente_con_riserve", "non_convergente")
CHIUSI = ("risposta", "risposta_ricevuta", "chiusa", "chiuso", "answered", "closed", "rinviata", "riproposta")   # rinviata: non è aperta, `passo.py` la ripropone
FASE = {"scoperta": 0, "discovery": 0, "apertura": 0, "opening": 0, "poc": 1, "proof of concept": 1, "prova di fattibilità": 1, "fattibilità": 1,
        "design": 2, "design e planning": 2, "design and planning": 2, "design & planning": 2, "design e pianificazione": 2, "progettazione": 2,
        "scale": 3, "costruzione": 3, "build": 3, "building": 3, "construction": 3, "sviluppo": 3, "implementazione": 3, "implementation": 3, "realizzazione": 3,
        "consegna": 4, "delivery": 4, "accettazione": 4, "esercizio": 4, "accettazione ed esercizio": 4, "acceptance and operation": 4, "acceptance and operations": 4}
FASI_CANONICHE = ("Scoperta", "POC", "Design e planning", "Scale", "Accettazione ed esercizio")      # i nomi che scrive lo strumento
FASI_AMMESSE = ("apertura", "scoperta", "poc", "design", "costruzione", "consegna")                    # elenco chiuso del comando `--pacchetto`; i sinonimi di FASE si normalizzano

Avvio = collections.namedtuple("Avvio", "ruolo task desc wp evento giro out ins modello")


def ora():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def calc_out(ruolo, wp, task, giro=None, evento=None):
    """File di uscita dell'ordine: lo stesso che compare in `OUT` e che dice se il lavoro è fatto."""
    ev = (evento or "").split(":")
    if ev[0] in EVENTO_REVISORE:
        return f"eiraman/revisore/{ev[0]}-{ev[1] if len(ev) > 1 and ev[1] else '01'}.md"
    if ruolo == "security-officer": return f"eiraman/evidenze/{wp}-security-officer-{task}-{giro}.md" if giro else "eiraman/security-report.md"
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


def fase_per_id(wp):
    """Fase di un pacchetto dal suo id, quando l'id la dice (CR-040): la scrive lo strumento, non il Coordinatore a mano. None se l'id non la dice."""
    w = str(wp or "")
    if w.startswith(("WP-S", "WP-G", "WP-R1")): return FASI_CANONICHE[0]
    if w.startswith("WP-POC"): return FASI_CANONICHE[1]
    if w.startswith(("WP-D", "WP-R2")): return FASI_CANONICHE[2]
    return None


def cmd_pacchetto(root, pid, campi):
    """Apre o aggiorna un pacchetto in `eiraman/stato.json` con una fase di un elenco chiuso (CR-040). I sinonimi più comuni si normalizzano."""
    richiedi_eiraman(root)
    f = " ".join(str(campi.get("fase") or "").lower().split())
    if FASE.get(f) is None:
        sys.exit(f"fase «{campi.get('fase')}» non ammessa. Ammesse: {', '.join(FASI_AMMESSE)} (e i sinonimi più comuni: scale, build, discovery, design e planning, accettazione ed esercizio…)")
    sp = os.path.join(root, "eiraman", "stato.json")
    s = jf(sp)
    if not s: sys.exit("manca eiraman/stato.json")
    pk = s.setdefault("pacchetti", [])
    p = next((x for x in pk if isinstance(x, dict) and x.get("id") == pid), None)
    if p is None:
        p = {"id": pid, "avanzamento": "da fare"}; pk.append(p)
    p["fase"] = FASI_CANONICHE[FASE[f]]
    for k in ("titolo", "avanzamento", "wave", "descrizione", "tecnico"):
        if campi.get(k): p[k] = campi[k]
    with open(sp + ".tmp", "w", encoding="utf-8") as fo: json.dump(s, fo, ensure_ascii=False, indent=2)
    os.replace(sp + ".tmp", sp)
    print(f"pacchetto {pid}: fase «{p['fase']}»")
    return 0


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


_ST = None      # lo Stato in uso: le deroghe `ripeti` rendono «vecchi» i file scritti prima della deroga (CR-038)


def file_con_prefisso(root, cartella, prefisso):
    fs = glob.glob(os.path.join(root, "eiraman", cartella, prefisso + "*"))
    if _ST is not None: fs = [f for f in fs if not _ST.vecchio(os.path.relpath(f, root).replace(os.sep, "/"))]
    return bool(fs)


def campione(pacchetti):
    """Campione dei pacchetti di una Wave per il Revisore AI: tutti quelli della classe di rischio e il 10% degli altri
    (almeno uno), scelti per impronta dell'id: lo estrae lo strumento, non il Coordinatore AI."""
    rischio = [p["id"] for p in pacchetti if p.get("classe_rischio")]
    altri = sorted((p["id"] for p in pacchetti if not p.get("classe_rischio")), key=lambda i: hashlib.sha1(i.encode()).hexdigest())
    return rischio + altri[:max(1, math.ceil(len(altri) * 0.1)) if altri else 0]


def famiglia(m):
    m = str(m or "").lower()
    return next((x for x in SCALA_MODELLI if x in m), None)


def ruoli_iterazione(st, k=1):
    """I ruoli (id, task) dell'iterazione, oltre al Facilitatore: `limiti.ruoli_iterazione` (numero o elenco di id) o, per default, secondo la classe:
    progetto piccolo (classe 0 o 1, o non assegnata) 2 ruoli, classe 2 tre, altrimenti quattro."""
    lim = (st.s.get("limiti") or {}).get("ruoli_iterazione")
    if isinstance(lim, list):
        sc = [x for x in ORDINE_RUOLI if x[0] in lim and not st.saltato_ruolo(x[0])]
        if sc: return tuple(sc)
    try: n = int(lim)
    except (TypeError, ValueError):
        # Finché il Manager umano non decide la Scoperta minima, la prima iterazione ha i membri che chiede la Guida §8 (analista funzionale, Business Analyst,
        # UX designer, User Persona); le successive si proporzionano alla dimensione del progetto.
        n = len(ORDINE_RUOLI) if k <= 1 else {"0": 2, "1": 2, "2": 3, "": 2, "none": 2}.get(str(st.s.get("classe") if st.s.get("classe") is not None else "").lower().strip(), 4)
    return tuple(x for x in ORDINE_RUOLI[:max(1, min(len(ORDINE_RUOLI), n))] if not st.saltato_ruolo(x[0])) or ORDINE_RUOLI[:1]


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


def protetto(root, ruolo=None, task=None):
    """Vero se la deroga non può saltare né rinviare oltre la chiusura quel ruolo o quel file di uscita: Security Officer, revisori di sicurezza e di privacy,
    giudice K1, Revisore AI e i task della classe di rischio (D22)."""
    if ruolo in PROTETTI or ruolo in ESSENZIALI: return True
    t = str(task or "")
    if "eiraman/revisore/" in t or t.endswith("security-report.md"): return True
    if "WP-POC" in t: return True      # la POC non si salta: Guida §8, «All five phases MUST be executed» (CR-040)
    m = re.search(r"-([a-z][a-z0-9-]*)-(T\d\d)(?:-|\.md|$)", os.path.basename(t)) or re.match(r"^([a-z][a-z0-9-]*):(T\d\d)$", t)
    ru, tid = (m.group(1), m.group(2)) if m else (ruolo, t if re.match(r"^T\d\d$", t) else None)
    if ru in PROTETTI or ru in ESSENZIALI: return True
    if ru and tid:
        prof, _ = trova_profilo(root, ru)
        return any(c.get("id") == tid and c.get("classe_rischio") for c in (prof or {}).get("catalogo", []))
    return False


def ruolo_costruzione(root, ruolo):
    return bool(COSTRUZIONE_RE.search(str(ruolo or "")))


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
        self.auto = []          # azioni di registrazione che `passo.py` esegue da solo (CR-038): scelte aperte, criteri
        global _ST
        _ST = self
        self.der = [e for e in self.reg if e.get("evento") == "deroga"]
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

    # ---- Deroghe del Manager AI (CR-038, D32) ----
    def _t(self, d):
        if d.get("ts"):
            try: return float(d["ts"])
            except (TypeError, ValueError): pass
        try: return datetime.strptime(d.get("data", ""), "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc).timestamp()
        except Exception: return 0

    def _coincide(self, d, rel):
        """La deroga `d` riguarda il file di uscita `rel` (per percorso, per ruolo o per fase)."""
        t, ru, pn = d.get("task"), d.get("ruolo"), d.get("passo")
        if t and (t == rel or rel.endswith("/" + t)): return True
        if ru and f"-{ru}-" in os.path.basename(rel): return True
        if ru == "security-officer" and rel == "eiraman/security-report.md": return True
        if pn: return {"3": "WP-S-" in rel, "6": "WP-POC" in rel, "7": "WP-D-" in rel, "8": "revisore/R" in rel}.get(str(pn), False)
        return False

    def vecchio(self, rel):
        """Una deroga `ripeti` la riguarda e il file è stato scritto prima di lei: va rifatto."""
        try: m = os.path.getmtime(os.path.join(self.root, rel))
        except OSError: return False
        return any(d.get("tipo") == "ripeti" and self._coincide(d, rel) and m < self._t(d) for d in self.der)

    def saltato(self, rel):
        if protetto(self.root, task=rel): return False      # un controllo obbligatorio non si salta, nemmeno con una deroga scritta a mano
        return any(d.get("tipo") == "salta" and (d.get("task") or d.get("ruolo")) and self._coincide(d, rel) for d in self.der)

    def saltato_ruolo(self, ruolo):
        return ruolo not in PROTETTI and any(d.get("tipo") == "salta" and d.get("ruolo") == ruolo for d in self.der)

    def _attiva(self, d):
        """Una deroga `posticipa` è in vigore finché non vale la sua condizione di ripresa (data raggiunta, file presente, evento registrato)."""
        if d.get("fino_a"):
            try:
                if datetime.now(timezone.utc) >= datetime.fromisoformat(str(d["fino_a"]).replace("Z", "+00:00")).replace(tzinfo=timezone.utc if "+" not in str(d["fino_a"]) and "Z" not in str(d["fino_a"]) else None): return False
            except Exception: pass
        if d.get("finche_manca") and os.path.exists(os.path.join(self.root, d["finche_manca"])): return False
        if d.get("finche_non") and any((e.get("evento") or e.get("tipo")) == d["finche_non"] and self._t(e) >= self._t(d) for e in self.reg): return False
        return True

    def posticipate(self):
        return [d for d in self.der if d.get("tipo") == "posticipa" and self._attiva(d)]

    def anticipate(self):
        return [d for d in self.der if d.get("tipo") == "anticipa"]

    def ingressi_deroga(self, fase):
        """File indicati come ingressi dalle deroghe `ripeti` che riguardano la fase (scoperta 3, poc 6, design 7): vanno in IN degli ordini."""
        pn = {"scoperta": "3", "poc": "6", "design": "7"}[fase]
        out = []
        for d in self.der:
            if d.get("tipo") == "ripeti" and str(d.get("passo")) == pn:
                out += [x for x in ([d.get("file")] + str(d.get("ingressi") or "").split(";")) if x and os.path.exists(os.path.join(self.root, x))]
        return list(dict.fromkeys(out))

    def iterazione(self, fase):
        """(k, chiusa, file) della fase. Si apre un'altra iterazione con `decisione_manager_ai … scelta=integra` o con `--deroga ripeti passo=<fase>`;
        `chiudi` chiude (Design e POC). Nella Scoperta l'iterazione si chiude da sola (CR-038): conta solo k."""
        pn = {"scoperta": "3", "poc": "6", "design": "7"}[fase]
        ev = [e for e in self.reg if (e.get("evento") == EVENTO_MANAGER_AI and (e.get("punto") == "iterazione_" + fase or (fase == "scoperta" and e.get("punto") == "visione"))) or
              (e.get("evento") == "deroga" and e.get("tipo") == "ripeti" and str(e.get("passo")) == pn)]
        riap = [e for e in ev if e.get("scelta") not in ("chiudi", "approva")]       # `rilancia` (Visione) riapre come `integra`
        chiusa = bool(ev) and ev[-1].get("scelta") in ("chiudi", "approva")
        return len(riap) + 1, chiusa, [e.get("file") for e in ev if e.get("file")]

    def risposte_manager(self):
        """Le risposte del Manager umano, come le ha salvate `consegna.py` (`manager/risposta-NN.md`): ingresso di ogni ordine."""
        return sorted(os.path.relpath(f, self.root) for f in glob.glob(os.path.join(self.root, "manager", "risposta-*.md")))

    def rivedi(self, punto):
        """Decisioni «rivedi» dell'AI Manager su un punto, se l'ultima decisione è «rivedi»; altrimenti []."""
        d = self.deciso(punto)
        return [e for e in d if e.get("evento") == EVENTO_MANAGER_AI and e.get("scelta") == "rivedi"] if d and self.approvato(punto) is False else []

    def tetto_deciso(self):
        """Il tetto della Scoperta è deciso dal Manager AI (o, nei kit precedenti, scritto con le parole del Manager)."""
        return any(e.get("parole") for e in self.deciso("tetto_scoperta")) or any(e.get("fonte") != "coordinatore" or e.get("parole") for e in self.ev("tetto_scoperta"))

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
        if self.saltato(rel): return True
        p = os.path.join(self.root, rel)
        return os.path.isfile(p) and os.path.getsize(p) > 0 and not self.vecchio(rel)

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
    if not st.ha("modalita_classificazione"):
        return 1, "Primo messaggio", scheda(r, "primo-messaggio.md"), "modalita_classificazione", [], \
            ["Stima Scoperta: " + STIMA, "Registri la modalità con `--evento modalita_classificazione modalita=<…> motivo=<…>` (regola «senza scelta», se la richiesta non la dice) "
             "e mandi il primo messaggio al Manager AI. Nient'altro: tetto e gate non aspettano nessun evento."]
    so = any(e.get("profilo") == "security-officer" for e in st.runs)
    gate = [e for e in st.ev("gate_applicabilita") if str(e.get("stato", "")).lower().startswith("eseguito")]
    rep_ok = st.fatto("eiraman/security-report.md") if os.path.isfile(os.path.join(r, "eiraman", "security-report.md")) else bool(gate)
    if not (so and rep_ok):     # il gate è chiuso dal file di uscita del Security Officer (se `ripeti` lo rende vecchio, si riapre): nessun evento da scrivere
        sch = scheda(r, "gate.md") + ", poi " + ("informativa.md" if st.modalita() == "informativa" else "bloccante.md")
        g = next((p["id"] for p in st.pk if "gate" in str(p.get("titolo", "")).lower()), "WP-G-01")
        av = [A("security-officer", "T02", "applicability gate", g)] if not st.fatto("eiraman/security-report.md") else []
        return 2, "Controllo di sicurezza all'apertura", sch, "esecuzione del Security Officer", av, []
    if not st.tetto_deciso():       # il tetto di spesa è una scelta riservata alla persona: vale solo se il Manager AI lo registra con le sue parole (CR-036, punto 2)
        if not any(x.get("punto") == "tetto_scoperta" for x in st.scelte_aperte()):
            st.auto.append(dict(punto="tetto_scoperta", testo="Tetto di spesa della Scoperta (scelta riservata alla persona)", allegato="", esiti="",
                                alternative="un tetto non inferiore alla stima | un tetto più alto", stima=STIMA))
        return 3, "Scoperta", scheda(r, "scoperta.md"), "tetto di spesa: lo decide la persona; il Manager AI lo registra con le sue parole (`decisione_manager_ai punto=tetto_scoperta tetto=… parole=…`)", [], \
            ["Stima: " + STIMA + ". Scrivi il Wire `decision` al Manager AI con la scelta che `passo.py` ha registrato."]
    wp, ids, nuovo = scoperta_wp(st)
    sc = scheda(r, "scoperta.md")
    crit = f"eiraman/evidenze/{wp}-criteri.md"
    motori = f"eiraman/evidenze/{wp}-motori.md"
    nuovo_extra = ["Il Work Package della Scoperta non è ancora in stato.json: lo apre l'hook all'avvio del primo agente (titolo «Scoperta», fase «Scoperta»)."] if nuovo else []
    out = lambda ruolo, task, giro: calc_out(ruolo, wp, task, giro)
    # Scoperta a iterazioni (CR-037, D29/D30), senza fermate (CR-038, D33): la iterazione si chiude da sola; il Manager AI, a consuntivo, la riapre
    # con `--deroga ripeti passo=3` o con `decisione_manager_ai punto=iterazione_scoperta scelta=integra`.
    k, _, dfiles = st.iterazione("scoperta")
    ris = st.risposte_manager() + st.ingressi_deroga("scoperta")
    mem = ruoli_iterazione(st, k)
    scoperta_k = k
    piano = out(FAC, "T01", "piano")
    if k == 1 and not st.fatto(piano):
        return 3, "Scoperta", sc, "piano della Scoperta (iterazione 1)", [A(FAC, "T01", "divergence plan and convergence criteria", wp, giro="piano")], nuovo_extra
    if not st.ev_s("criteri_convergenza"):
        st.auto.append(dict(criteri=piano))
        return 3, "Scoperta", sc, "criteri di convergenza (li fissa `passo.py` dal piano)", [], \
            [f"Il piano {piano} deve avere la sezione «Criteri di convergenza»: se manca, chiedi di rifarlo con una deroga del Manager AI (`ripeti`)."] + nuovo_extra
    prev = [out(FAC, "T04", "sintesi%d" % (k - 1))] if k > 1 else []
    base = [crit] + ([piano] if k == 1 else []) + prev + dfiles + ris
    nome_it = f"iterazione {k}"
    giro = [A(ru, ta, f"iteration {k}: one round, questions with supposed answers", wp, giro="giro%d" % k, ins=base) for ru, ta in mem if not st.fatto(out(ru, ta, "giro%d" % k))]
    if giro: return 3, "Scoperta", sc, f"{nome_it}: giro dei membri", giro, nuovo_extra
    contributi = [out(ru, ta, "giro%d" % k) for ru, ta in mem]
    sint = out(FAC, "T04", "sintesi%d" % k)
    if not st.fatto(sint):
        return 3, "Scoperta", sc, f"{nome_it}: sintesi del Facilitatore", \
            [A(FAC, "T04", f"iteration {k}: synthesis, group questions with supposed answers, decisions tied to the Manager words", wp, giro="sintesi%d" % k, ins=base + contributi)], nuovo_extra
    revs = [A(SIC, "T02", f"iteration {k}: security review of the synthesis", wp, giro="revisione%d" % k, ins=[sint, crit]),
            A(PRI, "T02", f"iteration {k}: privacy review of the synthesis", wp, giro="revisione%d" % k, ins=[sint, crit])]
    revs = [a for a in revs if not st.fatto(a.out)]
    if revs: return 3, "Scoperta", sc, f"{nome_it}: revisioni di sicurezza e di privacy (una volta)", revs, nuovo_extra
    m_giud, _ = modelli_giudice(st, ids)
    if not st.fatto(out(JUD, "T01", "giudizio%d" % k)):
        if m_giud is None:
            return 3, "Scoperta", scheda(r, "do.md"), "decisione del Manager AI: nessun modello libero per il giudice K1", [], \
                ["Tutti i modelli della scala (haiku, sonnet, opus) sono già usati dai membri: la scelta del modello del giudice è del Manager AI (do.md)."
                 " Registra la scelta aperta (`--scelta … punto=modello_giudice`); il Manager AI la chiude con "
                 "`--evento decisione_manager_ai punto=modello_giudice modello=<modello> …`"] + nuovo_extra
        ins_j = [sint, crit, motori, f"eiraman/evidenze/{wp}-decisioni-manager-ai.md", out(SIC, "T02", "revisione%d" % k), out(PRI, "T02", "revisione%d" % k)] + dfiles + ris      # il giudice dopo i revisori (Guida §8), con le risposte e le decisioni (D36)
        return 3, "Scoperta", sc, f"{nome_it}: giudizio sul contenuto", \
            [A(JUD, "T01", f"iteration {k}: judge the content of the synthesis on the criteria, with the reviewers outcomes", wp, giro="giudizio%d" % k, ins=ins_j, modello=m_giud)], nuovo_extra
    # esito del giudice (D37): «convergente» prosegue da solo; «con riserve» e «non convergente» portano alla scelta di fine iterazione del Manager AI,
    # con le riserve allegate (di norma chiude, e le riserve passano nel mandato come punti aperti)
    out_j = out(JUD, "T01", "giudizio%d" % k)
    ej = esito_giudizio(st, out_j, k)
    if ej is None:
        return 3, "Scoperta", sc, "esito del giudice", [], [f"Nel file {out_j} manca la riga «ESITO: convergente|convergente_con_riserve|non_convergente»: registra l'esito con `--evento esito_giudice esito=<…> riferimento={out_j}`."] + nuovo_extra
    if ej != "convergente":      # Guida §8: con una Scoperta non convergente (e, per la stessa regola, con riserve) la Visione la approva il Manager umano o rilancia l'esplorazione
        vis = [e for e in st.reg if e.get("evento") == EVENTO_MANAGER_AI and e.get("punto") == "visione" and e.get("parole")]
        try: mj = os.path.getmtime(os.path.join(r, out_j))
        except OSError: mj = 0
        if not (vis and vis[-1].get("scelta") == "approva" and st._t(vis[-1]) >= mj - 1):
            if not any(x.get("punto") == "visione" for x in st.scelte_aperte()):
                st.auto.append(dict(punto="visione", testo=f"Visione dopo l'iterazione {k} della Scoperta: il giudice dice «{ej}». La approva la persona o rilancia l'esplorazione", allegato=sint,
                                    esiti=";".join([out_j, out(SIC, "T02", "revisione%d" % k), out(PRI, "T02", "revisione%d" % k)]),
                                    alternative="approva: la Visione procede e le riserve passano nel mandato come punti aperti | rilancia: un'altra esplorazione", stima="una iterazione, circa 9 avvii"))
            return 3, "Scoperta", sc, f"Visione da approvare dal Manager umano (giudice: {ej}; Guida §8)", [], \
                ["La Visione non la chiude il Manager AI da sé: la porta alla persona con l'esito del giudice e la sua raccomandazione, e registra "
                 "`decisione_manager_ai punto=visione scelta=<approva|rilancia> parole=<le parole della persona>`."] + nuovo_extra
    # iterazione completa: il report finale con la scheda d'ingaggio, poi R1. Giudice ed esiti sono informazione per il Manager AI (stato per gli agenti).
    rg = REPORT_FINALE
    g_rep = "%s%d" % (rg[2], k)
    if not st.fatto(out(rg[0], rg[1], g_rep)):
        return 3, "Scoperta", sc, "giro «report finale»", [A(rg[0], rg[1], rg[3], wp, giro=g_rep, ins=[crit, sint, out(JUD, "T01", "giudizio%d" % k)] + dfiles + ris)], []
    tag = "01"      # R1 a fine Scoperta, prima del mandato: un solo rapporto (Guida §4: il Revisore AI «before the phase it watches»)
    r1_file = file_con_prefisso(r, "revisore", "R1-" + tag)
    if not (r1_file and sum(1 for e in st.runs if e.get("profilo") == "revisore-ai" and e.get("task") == "T11") > 0):
        av = [] if r1_file else [A("revisore-ai", "T11", "R1: end of Discovery", "WP-R1", evento="R1:" + tag)]
        return 4, "Verifica del Revisore AI sulla Scoperta", scheda(r, "revisore-ai.md"), "rapporto eiraman/revisore/R1-%s.md" % tag, av, []
    ok5 = st.approvato("mandato")
    if ok5 is None or (ok5 is False):
        riv = st.rivedi("mandato")
        return 5, "Scheda di ingaggio e mandato", scheda(r, "mandato.md"), \
            "decisione del Manager AI sul mandato (decisione_manager_ai punto=mandato scelta=<approva|rivedi>)", [], \
            ([f"Decisione «rivedi» del Manager AI: leggi {riv[-1].get('file')}, rivedi la scheda e il mandato e registra una nuova scelta aperta (`--scelta … punto=mandato`)"] if riv else []) + \
            ([f"Riserve del giudice ({rg_[1]}): {rg_[0]}. Elencale come punti aperti nella scheda e nel mandato; la scelta del mandato le riporta da sola (`riserve`, `punti_aperti`)."]
             if (rg_ := riserve_giudice(st)) else [])
    poc = st.wp_fase(1)
    wpp = poc[0]["id"] if poc else "WP-POC-01"
    kp, chiusa_p, dfp = st.iterazione("poc")
    out_p = calc_out("analista-funzionale", wpp, "T05", "giro%d" % kp)
    ep = esito_poc(st, out_p, kp)      # la POC non si salta (Guida §8); a rischio tecnico nullo resta minima: poche righe eseguite o la verifica dell'ambiente
    if not chiusa_p and ep != "positivo":
        base_p = ["eiraman/mandato.md"] + dfp + st.risposte_manager() + st.ingressi_deroga("poc")
        if not st.fatto(out_p):
            return 6, "Prova di fattibilità", scheda(r, "poc.md"), f"iterazione {kp}: giro dell'analista", \
                [A("analista-funzionale", "T05", f"iteration {kp}: real proof of concept: write and RUN a minimal script on the main technical risk, include the command and its output; first line of the output: ESITO: positivo or negativo", wpp, giro="giro%d" % kp, ins=[x for x in base_p if st.fatto(x)])], []
        if ep is None:
            return 6, "Prova di fattibilità", scheda(r, "poc.md"), "esito_poc", [], [f"Nel file {out_p} manca la riga «ESITO: positivo|negativo»: registra l'esito con `--evento esito_poc esito=<positivo|negativo>`."]
        regp = sum(1 for e in st.reg if e.get("evento") == "scelta_aperta" and e.get("punto") == "iterazione_poc")
        if regp < kp:
            st.auto.append(dict(punto="iterazione_poc", testo="POC negativa: integrare o chiudere", allegato=out_p, esiti=out_p, alternative="integra: un'altra iterazione | chiudi: si accetta l'esito", stima="un giro dell'analista"))
        return 6, "Prova di fattibilità", scheda(r, "poc.md"), f"decisione del Manager AI sulla POC negativa (iterazione {kp}: integra | chiudi)", [], []
    des = st.wp_fase(2)
    wpd = des[0]["id"] if des else "WP-D-01"
    kd, chiusa_d, dfd = st.iterazione("design")
    if not chiusa_d and not st.ha("approvazione_design"):
        base_d = ["eiraman/mandato.md", out(FAC, "T11", "report%d" % scoperta_k)] + dfd + st.risposte_manager() + st.ingressi_deroga("design")
        squad = (("analista-funzionale", "T06", "backlog and workstreams"), ("ux-designer", "T02", "information architecture"))
        av = [A(ru, ta, f"iteration {kd}: {d}", wpd, giro="giro%d" % kd, ins=[x for x in base_d if st.fatto(x)] + ([calc_out(ru2, wpd, ta2, "giro%d" % (kd - 1)) for ru2, ta2, _ in squad] if kd > 1 else []))
              for ru, ta, d in squad if not st.fatto(calc_out(ru, wpd, ta, "giro%d" % kd))]
        if av: return 7, "Design e planning", scheda(r, "design.md"), f"iterazione {kd}: giro della Squad", av, []
        regd = sum(1 for e in st.reg if e.get("evento") == "scelta_aperta" and e.get("punto") == "iterazione_design")
        outs_d = [calc_out(ru, wpd, ta, "giro%d" % kd) for ru, ta, _ in squad]
        # revisione del backlog (D39): sicurezza e privacy una volta, a fine Design, prima di R2; nella stessa iterazione non lavorano due volte (il giro porta kd)
        bl = outs_d[0]
        rev_d = [A(SIC, "T02", f"iteration {kd}: security review of the backlog (administration and data functions, acceptance criteria)", wpd, giro="backlog%d" % kd, ins=["eiraman/mandato.md", bl, outs_d[1]]),
                 A(PRI, "T02", f"iteration {kd}: privacy review of the backlog (administration and data functions, retention, deletion, acceptance criteria)", wpd, giro="backlog%d" % kd, ins=["eiraman/mandato.md", bl, outs_d[1]])]
        rev_d = [a for a in rev_d if not st.fatto(a.out)]
        if rev_d: return 7, "Design e planning", scheda(r, "design.md"), f"iterazione {kd}: revisione del backlog (sicurezza e privacy, una volta)", rev_d, []
        outs_d = outs_d + [calc_out(SIC, wpd, "T02", "backlog%d" % kd), calc_out(PRI, wpd, "T02", "backlog%d" % kd)]
        if regd < kd:
            st.auto.append(dict(punto="iterazione_design", testo=f"Fine iterazione {kd} del Design: Principi, Decisioni con impatto, budget", allegato=outs_d[0], esiti=";".join(outs_d),
                                alternative="integra: un'altra iterazione | chiudi: Design chiuso", stima="un giro della Squad"))
        return 7, "Design e planning", scheda(r, "design.md"), f"decisione del Manager AI a fine iterazione {kd} del Design (integra | chiudi)", [], []
    cos = st.wp_fase(3)
    if not file_con_prefisso(r, "revisore", "R2"):      # il controllo delle fasi 2-7 lo fa il passo stesso: se siamo qui sono chiuse
        return 8, "Costruzione", scheda(r, "costruzione.md"), "rapporto eiraman/revisore/R2-…", [A("revisore-ai", "T02", "R2: before the first construction package", "WP-R2", evento="R2")], []
    gw = [A("security-officer", "T02", f"applicability gate for the Wave {w} (Guide §14: at every Wave; informative mode: by reference)", "WP-G-" + w, giro="wave-" + str(w))
          for w in sorted({str(p.get("wave") or "W1") for p in cos if not chiuso(p)}) if not st.fatto(calc_out("security-officer", "WP-G-" + w, "T02", "wave-" + str(w)))]
    if gw:      # il controllo di sicurezza si ripete a ogni Wave (Guida §14): in informativa basta la registrazione per rimando (`gate_scopo_invariato`)
        return 8, "Controllo di sicurezza della Wave", scheda(r, "gate.md") + ", poi " + ("informativa.md" if st.modalita() == "informativa" else "bloccante.md"), "gate della Wave", gw, []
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
        if not cos: ex.append("Nessun pacchetto di costruzione in stato.json: aprilo con `python3 tools/passo.py --pacchetto <id> fase=costruzione titolo=\"…\"` (poi `wave=W1` se serve).")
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


def voci_non_coperte(root, backlog, precedente):
    """Voci del backlog (righe puntate) senza una prova o un file corrispondente (CR-040, D41 esteso): per ogni voce si cercano le sue parole (più di tre lettere)
    nell'uscita precedente dello stesso ordine e nei file di `consegna/`; coperta se ne compare almeno la metà. Ritorna (voci non coperte, voci totali) o None
    se non riesce a ricavarle (nessuna voce puntata)."""
    try: t = open(os.path.join(root, backlog), encoding="utf-8").read()
    except OSError: return None
    voci = [re.sub(r"[*_`]", "", m.group(1)).strip() for m in re.finditer(r"^\s*(?:[-*]|\d+[.)])\s+(.+)$", t, re.M)]
    voci = [v for v in voci if len(v) > 3][:40]
    if not voci: return None
    pool = ""
    for f in ([precedente] if precedente else []):
        try: pool += open(os.path.join(root, f), encoding="utf-8", errors="replace").read()
        except OSError: pass
    for f in glob.glob(os.path.join(root, "consegna", "**", "*"), recursive=True)[:200]:
        if os.path.isfile(f):
            pool += " " + os.path.relpath(f, root)
            try: pool += " " + open(f, encoding="utf-8", errors="replace").read(20000)
            except OSError: pass
    pool = pool.lower()
    nc = []
    for v in voci:
        parole = [w for w in re.findall(r"[a-zàèéìòù0-9]{4,}", v.lower())]
        if not parole or sum(1 for w in parole if w in pool) * 2 < len(parole): nc.append(v)
    return nc, len(voci)


def controlla_backlog(st):
    """Avvisi sul backlog del Design (CR-040, D38): la sezione «Amministrazione e dati» e i criteri di accettazione «da utente». Non ferma nulla: va nello stato per gli agenti."""
    des = st.wp_fase(2)
    wpd = des[0]["id"] if des else "WP-D-01"
    kd = st.iterazione("design")[0]
    f = calc_out("analista-funzionale", wpd, "T06", "giro%d" % kd)
    try: t = open(os.path.join(st.root, f), encoding="utf-8").read()
    except OSError: return []
    av = []
    if re.search(r"nessun dato di persone", t, re.I): return []
    if not re.search(r"^#{1,6}\s*.*amministrazione e dati", t, re.I | re.M): av.append(f"{f}: manca la sezione «Amministrazione e dati» (importazione o sostituzione dei dati veri, correzione, cancellazione, sblocco, conservazione)")
    if not re.search(r"criteri?\s+di\s+accettazione", t, re.I): av.append(f"{f}: mancano i criteri di accettazione verificabili da utente («Marta apre X, fa Y, vede Z»)")
    return av


MARCA = "<!-- design:"


def aggiorna_documenti_base(root, st):
    """A fine Design (CR-040, D42) lo strumento aggiorna `architettura.md`, `piano.md` e `decisioni.md` con un estratto dal Design, in un blocco marcato che
    sostituisce il precedente. Ritorna True se ha scritto."""
    kd, chiusa, _ = st.iterazione("design")
    if not (chiusa or st.ha("approvazione_design")): return False
    des = st.wp_fase(2); wpd = des[0]["id"] if des else "WP-D-01"
    ux = calc_out("ux-designer", wpd, "T02", "giro%d" % kd); bl = calc_out("analista-funzionale", wpd, "T06", "giro%d" % kd)
    def estratto(rel, n=1800):
        try: return open(os.path.join(root, rel), encoding="utf-8").read()[:n].strip()
        except OSError: return "(file non trovato)"
    data = ora()[:10]
    blocchi = {"architettura.md": f"## Dal Design (aggiornato {data})\n\nArchitettura dell'informazione, estratto di `{ux}`:\n\n{estratto(ux)}\n",
               "piano.md": f"## Dal Design (aggiornato {data})\n\nProduct Backlog, estratto di `{bl}`:\n\n{estratto(bl)}\n",
               "decisioni.md": f"## Dal Design (aggiornato {data})\n\n" + open(os.path.join(root, scrivi_decisioni(root, st, scoperta_wp(st)[0])), encoding="utf-8").read().split("\n", 4)[-1] + "\n"}
    fatto = False
    for nome, testo in blocchi.items():
        p = os.path.join(root, "eiraman", nome)
        if not os.path.isfile(p): continue
        cur = open(p, encoding="utf-8").read()
        marca = f"{MARCA}iterazione {kd} -->"
        if marca in cur: continue
        cur = re.sub(r"\n?" + re.escape(MARCA) + r"inizio.*?" + re.escape(MARCA) + r"fine -->\n?", "\n", cur, flags=re.S)
        with open(p, "w", encoding="utf-8") as f: f.write(cur.rstrip("\n") + f"\n\n{MARCA}inizio -->\n{marca}\n{testo}{MARCA}fine -->\n")
        fatto = True
    return fatto


def riserve_giudice(st):
    """(file del giudice, esito, punti aperti) se l'ultima iterazione della Scoperta non è `convergente`; altrimenti None (CR-039, D37)."""
    wp = scoperta_wp(st)[0]
    k = st.iterazione("scoperta")[0]
    f = calc_out(JUD, wp, "T01", "giudizio%d" % k)
    ej = esito_giudizio(st, f, k)
    if ej in (None, "convergente"): return None
    try: t = open(os.path.join(st.root, f), encoding="utf-8").read()
    except OSError: t = ""
    m = re.search(r"^\W*ESITO:[^\n]*\n(.*)", t, re.M | re.S)
    return f, ej, re.sub(r"\s+", " ", (m.group(1) if m else t))[:600].strip()


def anticipo_ammesso(st, ruolo, wp=None):
    """Perimetro di `anticipa` (CR-038, revisione): nessun anticipo prima del gate di sicurezza (salvo il gate stesso) e del mandato; nessun ruolo di
    costruzione prima di R2. Ritorna (ammesso, motivo)."""
    r = st.root
    if ruolo == "security-officer": return True, ""
    gate_ok = os.path.isfile(os.path.join(r, "eiraman", "security-report.md")) and st.fatto("eiraman/security-report.md")
    if not gate_ok: return False, "nessun anticipo prima del gate di sicurezza (Guida §14)"
    if not st.approvato("mandato"): return False, "nessun anticipo prima del mandato approvato (Guida §5)"
    if ruolo_costruzione(r, ruolo) and not file_con_prefisso(r, "revisore", "R2"): return False, "nessun ruolo di costruzione prima di R2 (Guida §4)"
    return True, ""


def analizza(root):
    st = Stato(root)
    n, nome, sch, manca, avvii, extra = passo(st)
    extra = list(extra)
    rs = False   # l'analisi di uno stallo (RS) non è più un passo obbligato del Coordinatore: la fa il Manager AI, che può chiederla al Revisore AI (CR-035, sezione 7)
    # Deroghe del Manager AI (CR-038, D32): `posticipa` toglie gli avvii finché vale la condizione; `anticipa` ne aggiunge; `ripeti` e `salta` agiscono sui file (`Stato.fatto`)
    pos = st.posticipate()
    def differita(av): return any(d.get("ruolo") == av.ruolo or (d.get("task") and d["task"] in (av.out, av.task) and (not d.get("ruolo") or d["ruolo"] == av.ruolo))
                                  or (d.get("passo") and str(d["passo"]) == str(n)) for d in pos)
    diff = [a for a in avvii if differita(a)]
    avvii = [a for a in avvii if not differita(a)]
    for d in st.anticipate():
        try:
            if not anticipo_ammesso(st, d["ruolo"], d.get("wp"))[0]: continue       # fuori dal perimetro: l'anticipo non si applica
            av = A(d["ruolo"], d["task"], "anticipated by waiver " + str(d.get("id")), d["wp"], evento=d.get("evento_revisore"), giro=d.get("giro"),
                   ins=[x for x in str(d.get("ingressi") or "").split(";") if x])
            if not st.fatto(av.out) and av.out not in {x.out for x in avvii}: avvii.append(av)
        except KeyError:
            pass
    for d in st.der:
        if d.get("tipo") in ("ripeti", "salta", "posticipa", "anticipa") and (d.get("tipo") != "posticipa" or d in pos):
            extra.append(f"Deroga del Manager AI {d.get('id')} ({d.get('tipo')}, legge {d.get('legge')}): {str(d.get('motivo'))[:90]}")
    in_corso_out = {o for e in st.in_corso for o in st._outs(e)}
    avvii = [a for a in avvii if a.out not in in_corso_out]            # già partiti: non si avviano due volte
    tetto, speso, frac = st.budget()
    stop = frac is not None and frac >= 1
    if stop: avvii = []                                                  # tetto raggiunto: nessun avvio (Guida §8, «Wave»)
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
    elif diff or any(str(d.get("passo")) == str(n) for d in pos): esito = "ATTESA ripresa di un'azione posticipata dal Manager AI: " + "; ".join(str(d.get("id")) for d in pos[:3])
    else: esito = "ESEGUI"
    return dict(n=n, nome=nome, scheda=sch, manca=manca, avvii=avvii, extra=extra, esito=esito, st=st, rs=rs and bool(avvii), rinviate=st.rinviate(),
                tetto=tetto, speso=speso, frac=frac)


def comando_ordine(a):
    return f"python3 tools/passo.py --ordine {a.ruolo} {a.wp} {a.task}" + (f" --giro {a.giro}" if a.giro else "") + (f" --evento {a.evento}" if a.evento else "")


def stampa(root):
    auto = esegui_auto(root) if os.path.isdir(os.path.join(root, "eiraman")) else []
    a = analizza(root); st = a["st"]; o = list(auto)
    for x in st.scelte_aperte():      # il Wire `decision` si ripete finché il file del messaggio manca (altrimenti la scelta non dà ATTESA e il turno stalla)
        m = x.get("messaggio")
        if m and not os.path.isfile(os.path.join(root, m)):
            o.append(f"Scelta {x.get('id')} ({x.get('punto')}): scrivi il Wire `decision` al Manager AI in {m} (REF: la sintesi e gli esiti).")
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


def scrivi_decisioni(root, st, wp):
    """Un file per il giudice (CR-039, D36): le decisioni del Manager AI e le deroghe, dal registro. Il giudice non le vede altrimenti."""
    rel = f"eiraman/evidenze/{wp}-decisioni-manager-ai.md"
    righe = ["# Decisioni e deroghe del Manager AI", "", "Dal registro del progetto (`eiraman/registro.jsonl`). Sono fonti di decisione per i criteri.", ""]
    n = 0
    for e in st.reg:
        if e.get("evento") == EVENTO_MANAGER_AI:
            n += 1; righe.append(f"- {e.get('data')} · {e.get('punto')}: {e.get('scelta')}" + (f" · motivo: {e.get('motivo')}" if e.get("motivo") else "") +
                                 (f" · risposte: {e.get('risposte')}" if e.get("risposte") else "") + (f" · parole del Manager: «{e.get('parole')}»" if e.get("parole") else f" · legge {e.get('legge')}"))
        elif e.get("evento") == "deroga":
            n += 1; righe.append(f"- {e.get('data')} · deroga {e.get('tipo')} ({e.get('id')}), legge {e.get('legge')}: {e.get('motivo')}")
    if not n: righe.append("Nessuna decisione del Manager AI finora.")
    os.makedirs(os.path.join(root, "eiraman", "evidenze"), exist_ok=True)
    with open(os.path.join(root, rel), "w", encoding="utf-8") as f: f.write("\n".join(righe) + "\n")
    return rel


def esito_giudizio(st, out_j, k):
    """Esito del giudice nell'iterazione k (D37): dalla riga «ESITO:» del suo file, o dall'evento `esito_giudice`; None se manca. Ritorna (esito, file)."""
    try: m = re.search(r"^\W*ESITO:\s*(convergente_con_riserve|convergente|non_convergente)", open(os.path.join(st.root, out_j), encoding="utf-8").read(4000), re.M | re.I)
    except OSError: m = None
    if m: return m.group(1).lower()
    ev = st.ev_s("esito_giudice")
    v = {"superato": "convergente", "non_superato": "non_convergente"}.get(ev[k - 1].get("esito"), ev[k - 1].get("esito")) if len(ev) >= k else None     # valori dei progetti già aperti
    return v if v in ESITI_GIUDICE else None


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
            scrivi_decisioni(root, st, wp)
            mancano = [p for p in pronto.ins if not st.fatto(p) and not os.path.exists(os.path.join(root, p))]
            if mancano: sys.exit("mancano i file per il giudice: " + ", ".join(mancano))
        ins += [p for p in pronto.ins if os.path.exists(os.path.join(root, p))]      # un ingresso saltato con una deroga non c'è: non si elenca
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
    if ruolo == JUD: must = ("answer the question: do we know enough to build what the person asked for ; judge the content on the criteria only ; first line of the output: ESITO: convergente or "
                             "convergente_con_riserve or non_convergente ; with riserve list the open points ; traceability among members, door and undo cost are notes ; answer in Wire with VRD ISS")
    md = {"informativa": "informative", "bloccante": "blocking"}.get(str(st.modalita() or "").lower())
    if md: must += f" ; classification mode: {md}"
    outs = [out] + [p for p in (prof or {}).get("scritture_consentite", []) if isinstance(p, str)]
    if re.search(r"developer", ruolo):      # lo sviluppatore riceve il backlog e ciò che manca (D41 esteso): il secondo giro non rifà ciò che c'è
        des = st.wp_fase(2); wpd = des[0]["id"] if des else "WP-D-01"
        bl = calc_out("analista-funzionale", wpd, "T06", "giro%d" % st.iterazione("design")[0])
        prec = out if os.path.isfile(os.path.join(root, out)) else None
        if os.path.isfile(os.path.join(root, bl)): ins.append(bl)
        if prec: ins.append(prec)
        r_ = voci_non_coperte(root, bl, prec)
        if r_ and r_[0]:
            lista = " , ".join(re.sub(r"[;!~^✓✗∅]", ",", v)[:90] for v in r_[0])
            if len(lista) > 480:      # troppo lunga per il campo MUST (800 caratteri): un file `<wp>-da-fare.md`, citato in MUST e messo in IN
                dafare = f"eiraman/evidenze/{wp}-da-fare.md"
                os.makedirs(os.path.join(root, "eiraman", "evidenze"), exist_ok=True)
                with open(os.path.join(root, dafare), "w", encoding="utf-8") as f_:
                    f_.write("# Voci del backlog non ancora coperte\n\n" + "\n".join(f"- {v}" for v in r_[0]) + "\n")
                ins.append(dafare)
                must += f" ; build only the backlog items not yet covered ({len(r_[0])} of {r_[1]}), listed in {dafare} ; do not redo what exists"
            else:
                must += f" ; build only the backlog items not yet covered ({len(r_[0])} of {r_[1]}): {lista} ; do not redo what exists"
        elif r_: must += " ; every backlog item looks covered: verify against the acceptance criteria and report"
        else: must += " ; build the whole backlog: complete the items not yet built"
    if ruolo == "tester-funzionale":      # i criteri di accettazione del backlog sono i test del tester (CR-040, D41)
        des = st.wp_fase(2); wpd = des[0]["id"] if des else "WP-D-01"
        bl = calc_out("analista-funzionale", wpd, "T06", "giro%d" % st.iterazione("design")[0])
        if os.path.isfile(os.path.join(root, bl)): ins.append(bl)
    ins += list(extra_in)
    ins = list(dict.fromkeys(ins))
    if len("IN: " + " ; ".join(ins)) > 2300:      # oltre il tetto del campo IN: un file indice con tutti gli ingressi (CR-038)
        fisse = [i for i in ins if i.startswith("role-profiles/") or i == "richiesta.md"]
        idx = f"eiraman/evidenze/{wp}-ingressi-{ruolo}-{giro or task}.md"
        os.makedirs(os.path.join(root, "eiraman", "evidenze"), exist_ok=True)
        with open(os.path.join(root, idx), "w", encoding="utf-8") as f:
            f.write("# Ingressi dell'ordine (leggili tutti)\n\n" + "\n".join(f"- {i}" for i in ins if i not in fisse) + "\n")
        ins = fisse + [idx]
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
    if a[0] == "esito_giudice" and campi.get("esito") not in ESITI_GIUDICE + ("superato", "non_superato"): sys.exit("esito_giudice: serve esito=<" + "|".join(ESITI_GIUDICE) + ">")
    scrivi_evento(root, a[0], campi, fonte)
    print(f"evento {a[0]} scritto in eiraman/registro.jsonl")
    if a[0] == EVENTO_MANAGER_AI: wire_decisione(root, campi)
    return 0


def decisione_manager_ai(root, campi):
    """Controlli di `decisione_manager_ai` (solo il Manager AI): completa `campi`; ritorna la `fonte`."""
    try: campi["verificata"] = verifica_manager(root)
    except SystemExit as ex: sys.exit("decisione_manager_ai: " + str(ex) + ". Una scelta aperta non la chiudi tu: aspetti la decisione (CR-036, D26)")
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
    if campi["punto"] == "visione" and (campi["scelta"] not in ("approva", "rilancia") or not campi.get("parole")):
        sys.exit("punto=visione: scelta=<approva|rilancia> e parole=\"…\" (le parole del Manager umano: la Visione di una Scoperta non convergente o con riserve non la chiudi da te, Guida §8)")
    if campi["punto"] == "mandato" and campi["scelta"] not in SCELTE_REVISIONE:
        sys.exit("punto=mandato: scelta=<approva|rivedi> (altri valori non chiudono il passo); con «rivedi» scrivi motivo=\"…\"")
    if campi["punto"].startswith("iterazione_") and campi["scelta"] not in SCELTE_ITERAZIONE:
        sys.exit(f"punto={campi['punto']}: scelta=<integra|chiudi>; scrivi motivo=\"…\" (con «integra»: i punti su cui fare un'altra iterazione) e, se ci sono domande del gruppo, risposte=\"…\"")
    if campi["punto"] == "tetto_scoperta" and not (campi.get("tetto") and campi.get("parole")):
        sys.exit("punto=tetto_scoperta: serve tetto=<euro e giorni> e parole=\"…\" (le parole del Manager umano: il budget è contesto della legge 1, non lo decidi da te)")
    if campi.get("scelta") == "rivedi" or campi["punto"].startswith("iterazione_"):
        if not campi.get("motivo"): sys.exit("serve motivo=\"…\" (che cosa rivedere o integrare, o perché si chiude): va in IN dell'iterazione successiva")
        n = len(st.deciso(campi["punto"])) + 1
        rel = f"eiraman/evidenze/decisione-{campi['punto']}-{n}.md"
        os.makedirs(os.path.join(root, "eiraman", "evidenze"), exist_ok=True)
        with open(os.path.join(root, rel), "w", encoding="utf-8") as f:
            f.write(f"# Decisione del Manager AI: {campi['punto']} ({campi['scelta']})\n\nMotivo: {campi['motivo']}\n\n" +
                    (f"Risposte alle domande del gruppo:\n{campi['risposte']}\n\n" if campi.get("risposte") else "") +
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


def esito_poc(st, out_p, k):
    """Esito della iterazione k della POC: dall'evento `esito_poc`, o dalla riga «ESITO: positivo|negativo» del file dell'analista; None se manca."""
    pe = st.ev("esito_poc")
    if len(pe) >= k: return "negativo" if negativo(pe[k - 1]) else "positivo"
    try: m = re.search(r"^ESITO:\s*(positivo|negativo)", open(os.path.join(st.root, out_p), encoding="utf-8").read(3000), re.M | re.I)
    except OSError: return None
    return m.group(1).lower() if m else None


def verifica_manager(root):
    """Solo la sessione del Manager AI scrive `decisione_manager_ai` e `--deroga`: ritorna «sì», o «no (sessione non leggibile)» se l'ambiente non dà l'identificativo."""
    import fine_turno
    mio = [os.environ[k] for k in ("CLAUDE_CODE_SESSION_ID", "CLAUDE_SESSION_ID", "CLAUDE_CODE_HOST_SESSION_ID") if os.environ.get(k)]
    if mio and not (set(mio) & set(fine_turno.sessione_manager_ai(root))):
        sys.exit("la scrive solo il Manager AI; la tua sessione non è in eiraman/.sessione-manager-ai")
    return "sì" if mio else "no (sessione non leggibile)"


TIPI_DEROGA = ("anticipa", "posticipa", "ripeti", "salta")


def cmd_deroga(root, tipo, campi):
    """Deroga del Manager AI (CR-038, D32). Il Coordinatore AI non la scrive, non la discute e non la porta alla persona: `passo.py` la applica."""
    richiedi_eiraman(root)
    if tipo not in TIPI_DEROGA: sys.exit("tipo di deroga: " + "|".join(TIPI_DEROGA))
    try: v = verifica_manager(root)
    except SystemExit as ex: sys.exit("--deroga: " + str(ex))
    if campi.get("legge") not in ("1", "2", "3", "4"): sys.exit("serve legge=<1-4>: la legge del tuo profilo che applichi")
    if not campi.get("motivo"): sys.exit("serve motivo=\"…\"")
    bersaglio = [k for k in ("passo", "task", "ruolo") if campi.get(k)]
    if tipo == "anticipa" and not all(campi.get(k) for k in ("ruolo", "task", "wp")): sys.exit("anticipa: servono ruolo=<id> task=<Txx> wp=<pacchetto> [giro=…] [ingressi=a;b] [evento_revisore=R2…]")
    if tipo == "posticipa" and not (bersaglio and any(campi.get(k) for k in ("fino_a", "finche_manca", "finche_non"))):
        sys.exit("posticipa: serve passo=|task=|ruolo= e una condizione di ripresa: fino_a=<data> | finche_manca=<file> | finche_non=<evento>")
    if tipo == "ripeti" and not bersaglio: sys.exit("ripeti: serve passo=<3|6|7|8> | task=<file di uscita> | ruolo=<id>, con ingressi=<file;file> se servono")
    if tipo == "ripeti" and campi.get("passo") and campi["passo"] not in ("3", "6", "7", "8"): sys.exit("ripeti passo=<3|6|7|8>")
    if tipo == "salta" and (campi.get("passo") or not bersaglio): sys.exit("salta: ruolo=<id> o task=<file di uscita>; un passo non si salta (l'ordine della Guida non cambia)")
    st = Stato(root)
    if tipo in ("salta", "posticipa") and (protetto(root, campi.get("ruolo"), campi.get("task")) or (tipo == "posticipa" and campi.get("passo") == "2")):
        if not (tipo == "posticipa" and campi.get("fino_a") and not campi.get("passo")):
            sys.exit(f"{tipo}: Security Officer, revisori di sicurezza e di privacy, giudice K1, Revisore AI, task della classe di rischio e POC sono obbligatori (Guida §5, §6, §8, §14; D22; la POC è una delle cinque fasi: «All five phases MUST be executed»): "
                     + ("L'analista funzionale produce il backlog del Design (T06) su cui si fondano D38, D39 e D41 e fa parte del Discovery group (Guida §8). " if (campi.get("ruolo") in ESSENZIALI or "analista-funzionale" in str(campi.get("task"))) else "")
                     + ("non si saltano." if tipo == "salta" else "si rinviano solo con una data (`fino_a=`), mai oltre la chiusura: una condizione aperta potrebbe non arrivare. ") + "Usa `ripeti` se un esito è sbagliato.")
    if tipo == "anticipa":
        ok, perche = anticipo_ammesso(st, campi["ruolo"], campi.get("wp"))
        if not ok: sys.exit("anticipa: " + perche)
    nums = [int(m.group(1)) for e in st.reg for m in [re.match(r"G-(\d+)", str(e.get("id", "")))] if m]
    campi = dict(campi); campi.update(id="G-%03d" % (max(nums, default=0) + 1), tipo=tipo, verificata=v, ts=round(time.time(), 3))
    if tipo == "ripeti" and campi.get("passo"):      # il motivo e gli ingressi sono un file: entra in IN degli ordini della fase
        rel = f"eiraman/evidenze/deroga-{campi['id']}.md"
        os.makedirs(os.path.join(root, "eiraman", "evidenze"), exist_ok=True)
        with open(os.path.join(root, rel), "w", encoding="utf-8") as f: f.write(f"# Deroga {campi['id']} del Manager AI: ripeti passo {campi['passo']}\n\nLegge {campi['legge']}. Motivo: {campi['motivo']}\n")
        campi["file"] = rel
    scrivi_evento(root, "deroga", campi, "manager-ai")
    print(f"deroga {campi['id']} ({tipo}) registrata in eiraman/registro.jsonl: `passo.py` la applica")
    import valida_wire as VW
    wp = campi.get("wp") or "deroga"
    dove = " ".join(f"{k}={campi[k]}" for k in ("passo", "task", "ruolo", "fino_a", "finche_manca", "finche_non") if campi.get(k))[:200]
    msg = (f"@coordinator manager-ai #{wp} T:deroga W0.2\nRES: waiver {campi['id']} {tipo} {dove} ; law {campi['legge']} ; {campi['motivo'][:300].replace('!', '.')}\n"
           "NEXT: record as waiver of the AI Manager\nREF: eiraman/registro.jsonl\n")
    W = jf(os.path.join(root, "role-profiles", "_dialetto", "wire.json")) or VW.carica()
    err = VW.check(msg, W)
    if err: print("Wire della deroga non valido, non scritto (" + "; ".join(err) + "): scrivilo a mano"); return 0
    w = os.path.join(root, "eiraman", "wire"); os.makedirs(w, exist_ok=True)
    n = max([int(m.group(1)) for f in glob.glob(os.path.join(w, "*")) for m in [re.match(r"(\d+)", os.path.basename(f))] if m] or [0]) + 1
    rel = f"eiraman/wire/{n:04d}-manager-ai-to-coordinator.md"
    with open(os.path.join(root, rel), "w", encoding="utf-8") as f: f.write(msg)
    print(f"{rel} scritto: manda ora il suo testo al Coordinatore AI (messaggio `deroga`)")
    return 0


def _scrivi_scelta(root, st, testo, messaggio, campi, n=None):
    nums = [int(m.group(1)) for e in st.reg for m in [re.match(r"S-(\d+)", str(e.get("id", "")))] if m]
    tetto, speso, frac = st.budget()
    d = {"id": "S-%03d" % (max(nums, default=0) + 1), "testo": testo, "passo": n if n is not None else passo(Stato(root))[0], "messaggio": messaggio,
         "spesa": {"speso": speso, "tetto": tetto} if speso is not None else "sconosciuta", **campi}
    scrivi_evento(root, "scelta_aperta", d)
    if campi["punto"] == "tetto":      # tetto di spesa raggiunto: l'ambiente avvisa il Manager AI, come per lo stallo
        import fine_turno
        fine_turno.scrivi_wire_ambiente(st.eir, d["passo"], f"spend cap reached ; open choice {d['id']} ; see eiraman/registro.jsonl", task="cap")
    return d


def cmd_scelta(root, testo, messaggio, campi):
    """Scelta riservata per il Manager AI (CR-036, D26): il Coordinatore AI non chiede un'approvazione, registra e prosegue."""
    richiedi_eiraman(root)
    st = Stato(root)
    if not os.path.isfile(os.path.join(root, messaggio)): sys.exit(f"il file del messaggio non esiste: {messaggio}")
    if campi.get("punto") not in PUNTI: sys.exit("serve punto=<" + "|".join(PUNTI) + ">")
    if campi["punto"].startswith("iterazione_") and not os.path.isfile(os.path.join(root, campi.get("allegato") or "")):
        sys.exit(f"punto={campi['punto']}: serve allegato=<la sintesi dell'iterazione> (file esistente) e, se ci sono, esiti=<file del giudice e dei revisori separati da ;>")
    for k in ("alternative", "stima"):
        if not campi.get(k): sys.exit(f"serve {k}=…: le alternative con il loro effetto e la stima (se non misurata: «sconosciuta»)")
    if campi["punto"] == "mandato" and riserve_giudice(st):      # le riserve del giudice entrano nella scelta del mandato come punti aperti
        rg_ = riserve_giudice(st); campi.setdefault("riserve", rg_[0]); campi.setdefault("punti_aperti", rg_[2])
    d = _scrivi_scelta(root, st, testo, messaggio, campi)
    print(f"scelta {d['id']} registrata al passo {d['passo']} per il Manager AI: non è una richiesta di approvazione; prosegui con il lavoro che non ne dipende")
    return 0


def esegui_auto(root):
    """Registrazioni che il passo fa da solo (CR-038, D33): criteri di convergenza dal piano, scelta aperta a fine Design o POC negativa.
    Ritorna le righe da mostrare al Coordinatore AI."""
    st = Stato(root)
    n = passo(st)[0]
    righe = []
    if aggiorna_documenti_base(root, st): righe.append("Documenti di base (architettura.md, piano.md, decisioni.md) aggiornati dal Design (automatico).")
    for a in list(st.auto):
        if a.get("criteri"):
            try:
                cmd_criteri(root, a["criteri"]); righe.append("Criteri di convergenza fissati dal piano (automatico).")
            except SystemExit as ex:
                righe.append(f"Criteri non fissati: {ex}")
        else:
            m = prossimo_wire(root)
            d = _scrivi_scelta(root, st, a["testo"], m, {k: a[k] for k in ("punto", "allegato", "esiti", "alternative", "stima")}, n)
            righe.append(f"Scelta {d['id']} ({a['punto']}) registrata da `passo.py`: scrivi il Wire `decision` al Manager AI in {m} (sintesi e esiti in REF).")
    return righe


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
            "deroghe": [dict({k: d.get(k) for k in ("id", "tipo", "legge", "motivo", "passo", "task", "ruolo", "fino_a", "data")},
                             in_vigore=(d in st.posticipate()) if d.get("tipo") == "posticipa" else True,
                             ripresa=("da fare: la data è passata, riprendi l'azione (Wire al Coordinatore)" if d.get("tipo") == "posticipa" and d.get("fino_a") and d not in st.posticipate() else None))
                        for d in st.der],
            "stime": stime, "avvisi_backlog": controlla_backlog(st),
            "avvisi_pacchetti": [f"{p['id']}: fase «{p.get('fase')}» non riconosciuta: aggiornala con `passo.py --pacchetto {p['id']} fase=<{'|'.join(FASI_AMMESSE)}>`" for p in st.pk if fase(p) is None],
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
    if a and a[0] == "--pacchetto" and len(a) >= 2:
        campi = {}
        for x in a[2:]:
            if "=" not in x: sys.exit(f"«{x}»: scrivi chiave=valore")
            k, v = x.split("=", 1); campi[k] = v
        return cmd_pacchetto(root, a[1], campi)
    if a and a[0] == "--deroga" and len(a) >= 2:
        campi = {}
        for x in a[2:]:
            if "=" not in x: sys.exit(f"«{x}»: scrivi chiave=valore")
            k, v = x.split("=", 1); campi[k] = v
        return cmd_deroga(root, a[1], campi)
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
