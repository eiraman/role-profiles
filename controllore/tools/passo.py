#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
# SPDX-License-Identifier: Apache-2.0
"""Passo successivo del Coordinatore AI · Eiraman

Calcola, dal registro del progetto, che cosa fare adesso (Guida 1.0.0-rc.10 §4: il coordinamento è «a procedure that the
Tools compute and the agent carries out»; D13). Il calcolo non scrive nulla; i comandi `--evento`, `--criteri`, `--domanda`,
`--risposta` scrivono nel registro del progetto e rigenerano la Vista.

Uso:
  python3 tools/passo.py [--root DIR]
      Stampa al massimo 40 righe: passo corrente e punto di controllo mancante, scheda da leggere, agenti da avviare
      (ruolo, task del catalogo, modello del livello, comando dell'ordine), che cosa attende una risposta, il numero
      del prossimo file in eiraman/wire/ e, come ultima riga, una sola parola: ESEGUI, ATTESA <che cosa> o FINE.
  python3 tools/passo.py --ordine <ruolo> <work-package> [<task>] [--giro G] [--in PERCORSO]... [--evento R1|R2|R3|R4]
                         [--oggetto X --affermazione "…" --contro FILE]
      Compone l'ordine di lavoro in Eiraman Wire per quel ruolo (controllato con valida_wire.py prima della stampa). CR-047: aggiunge a `IN` gli
      abstract dei pacchetti da cui dipende il pacchetto (regola 1: a ogni ruolo tranne quelli sotto hard blinding o independent context, che ricevono solo i file di prodotto citati dal campo ART) e, agli stessi ruoli, `eiraman/abstract/LEZIONI.md` (regola 5); l'ordine a un
      esecutore di costruzione porta i criteri di revisione (regola 6) e, se il pacchetto è una prova di costruzione, richiede la prova di isolamento
      (regola 8); l'ordine a un verificatore di un pacchetto di costruzione porta il campo `TGT` (`--oggetto`, `--affermazione`, `--contro`; regola 10) e
      l'insieme di regressione. `--giro abstract` compone l'ordine dell'abstract di consegna (`eiraman/abstract/<pacchetto>.md`).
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
      contesto. Non chiede un'approvazione: la decide il Manager AI, salvo il primo mandato, che approva il Manager umano (CR-061). Finché è aperta, `passo.py` dà ATTESA se non c'è altro lavoro.
      CR-047: `punto=criteri` vuole `wp=<pacchetto di costruzione>`; per `criteri` e `giri_correzione` la scelta porta in `decisione` la sintassi del Manager AI
      (`criteri=approvati`, `giri=<n>`), da riportare nel Wire `decision`.
  python3 tools/passo.py --evento decisione_manager_ai [id=S-001] [punto=<punto>] scelta="<che cosa è deciso>" (legge=<N> | parole="<parole del Manager umano>")
      Chiude una scelta aperta (o decide un punto): la scrive il Manager AI, mai il Coordinatore AI (se la sessione non è in
      `eiraman/.sessione-manager-ai` il comando si rifiuta). `legge=` dice la legge che il Manager AI ha applicato decidendo da sé;
      `parole=` riporta la risposta del Manager umano, che il Manager AI ha registrato.
      CR-061: la prima approvazione del mandato (`punto=mandato scelta=approva`) vuole `parole=`: è del Manager umano (Guida §4).
  python3 tools/passo.py --evento triage_rilievo rapporto=<eiraman/rapporti/<pacchetto>-<giro>.md> rilievo=<id> scelta=<umano|eseguire|rimandare|ignorare> legge=<1-4>
                         tocca=<nessuno|richiesta|tetto|sicurezza> motivo="…" [gravita=<bloccante|mandatorio|facoltativo>] [stima="…"] [per=<versione>]
      CR-057: il triage di un rilievo di revisione da parte del Manager AI (solo la sua sessione). Il rapporto ha un rilievo per riga, `- <id> | bloccante|mandatorio|facoltativo | <classe del
      difetto> | <testo>`. Rifiuta: un rilievo che non è nel rapporto, `rimandare` o `ignorare` se `tocca` non è `nessuno`, `rimandare` o `ignorare` un bloccante (si riclassifica con
      `gravita=`), un mandatorio senza `stima` o ignorato. L'ultima scelta per rilievo prevale. Riscrive `eiraman/rimandati.md` (i rilievi rimandati, per il Manager umano). Dopo un rapporto,
      `--ordine` e l'hook rifiutano l'ordine all'esecutore finché ogni rilievo non ha la scelta e almeno uno è «eseguire» (niente giri di correzione automatici).
      CR-058: l'ordine all'esecutore di costruzione richiede la mappa delle dipendenze `eiraman/dipendenze.md` (`- <componente> | usa: … | usato da: …`) e l'elenco degli impatti
      `eiraman/impatti/<pacchetto>.md`; un pacchetto si dà per chiuso solo con la verifica di completezza `eiraman/completezza/<pacchetto>.md`.
  python3 tools/passo.py --deroga <anticipa|posticipa|ripeti|salta> legge=<1-4> motivo="…" [passo=<n>] [task=<file di uscita|Txx>] [ruolo=<id>] [ingressi=<file;file>]
      Deroga del Manager AI al Coordinatore AI (CR-038, D32), solo dalla sessione del Manager AI: `anticipa` avvia ora un'azione (ruolo, task, wp [giro, ingressi,
      evento_revisore]); `posticipa` la rinvia fino a una condizione (`fino_a=<data>` | `finche_manca=<file>` | `finche_non=<evento>`); `ripeti` rifà un task, un ruolo o
      una fase (3, 6, 7 aprono un'altra iterazione; 8 rifà le revisioni) con gli ingressi indicati; `salta` toglie un'azione superflua (ruolo o task, mai un passo).
      `passo.py` la applica a ogni calcolo e scrive il Wire `deroga` per il Coordinatore.
  python3 tools/passo.py --pacchetto <id> fase=<apertura|scoperta|poc|design|costruzione|consegna> dipende=<id,id…|nessuna> [file=<percorsi|nessuno>] [titolo=…]
                         [avanzamento=…] [wave=…] [criteri=<file>] [area=<nome>] [prova=si|no]
      Apre o aggiorna un pacchetto in stato.json con la fase normalizzata (CR-040): la fase non si scrive a mano. I sinonimi comuni (scale, build…) si
      accettano; un nome fuori elenco è rifiutato. Un pacchetto senza fase riconosciuta compare in `agenti.avvisi_pacchetti`. CR-047: `dipende` è obbligatorio
      (regola 2: «nessuna» si dichiara); `criteri` è il file dei criteri di revisione fissato prima della costruzione (regola 6); `area` raggruppa i pacchetti
      per l'insieme di regressione (default: l'id); `prova=si` dichiara una prova di costruzione, che parte solo con la prova di isolamento (regola 8).
      CR-054 (D-054-1): `file` dichiara i file che il pacchetto scrive (percorsi, cartelle o schemi separati da virgola; `nessuno` è esplicito) ed è obbligatorio quando si
      apre un pacchetto di costruzione; un pacchetto aperto prima, senza `file`, resta valido («file non dichiarati»: la sovrapposizione non si controlla). Due agenti non
      scrivono mai sugli stessi file: l'ordine a un esecutore è rifiutato se i suoi file toccano quelli di un pacchetto in corso.
  python3 tools/passo.py --rifiuto <pacchetto> causa="…" classe="<classe del difetto>" regressione=<file in eiraman/regressione/>
      Registra un difetto respinto dalla revisione (CR-047, regola 7): il difetto diventa una verifica permanente del progetto (il file della regressione è
      obbligatorio) e conta un giro di correzione. Oltre il limite (`limiti.giri_correzione` di stato.json, dal mandato; default 2) il pacchetto è sospeso e `passo.py`
      registra una scelta aperta (`punto=giri_correzione`) per il Manager AI, che può concedere altri giri con `giri=<n>` (a certe condizioni: RIFERIMENTO.md, regola 7).
      CR-054 (D-054-3): `classe` è obbligatoria: la classe del difetto (una frase breve, lo stesso nome per lo stesso difetto), non un caso. Al secondo rifiuto dello stesso
      pacchetto sulla stessa classe lo strumento dice che l'esecutore cambia approccio e chiede di registrarlo con `--evento approccio_cambiato wp=<id> classe="…" approccio="…"`;
      senza, l'ordine all'esecutore è rifiutato.
  python3 tools/passo.py --sessione
      Stampa l'identificativo della sessione in corso (da scrivere in eiraman/.sessione-coordinatore: anche dopo un riavvio, come
      primo comando del nuovo Coordinatore; rifiuta l'identificativo del Manager AI).
  python3 tools/passo.py --nota "<testo>" | --nota-chiusa <n>
      CR-055: memoria di lavoro del Coordinatore AI (eiraman/memoria/coordinatore.md). Scrive o chiude una nota di una riga (al massimo 300 caratteri, al massimo 30 aperte): ciò che i
      registri non dicono (impegni, motivo di una scelta, che cosa controllare dopo). Rifiutata se cita allegati/, evidenze di scoperta, casi o regressione, o se contiene un segreto. Lo STATO
      della memoria è scritto solo dallo strumento e si rigenera a ogni passo. Sopra la soglia di contesto lo strumento ricorda di salvare le note: la sessione viene riassunta e prosegue (nessun riavvio).
  python3 tools/passo.py --nota-manager "<testo>" | --nota-manager-chiusa <n>
      Lo stesso per il Manager AI (eiraman/memoria/manager-ai.md); solo dalla sessione del Manager AI.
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
import collections, fnmatch, glob, hashlib, json, math, os, posixpath, re, subprocess, sys, time
from datetime import datetime, timezone

__version__ = "0.12.0"
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

STIMA = "12 avvii, 2-5 USD (stima non misurata); circa 9 avvii in più per ogni iterazione aggiunta"
# Scoperta e Design iterativi (CR-037, D29 e D30): ruoli dell'iterazione, in ordine di priorità, accanto al Facilitatore. Quanti ne servono dipende dalla
# dimensione del progetto, o da `limiti.ruoli_iterazione` in stato.json (un numero, o l'elenco degli id), che il Manager AI può cambiare.
ORDINE_RUOLI = (("business-analyst", "T05"), ("ux-designer", "T01"), ("analista-funzionale", "T13"), ("user-persona", "T02"))
SCALA_MODELLI = ("haiku", "sonnet", "opus")
SCADENZA_AGENTE = 900         # secondi: oltre, un agente senza file di uscita è dato per fallito (si propone il retry)
SOGLIA_CONTESTO = 100000     # token oltre i quali lo strumento ricorda di salvare le note (CR-055: nessun riavvio per il contesto; la sessione viene riassunta e prosegue). Soglia più margine deve restare sotto la finestra di compattazione (`autoCompactWindow`, 200000): il dato del contesto si aggiorna solo a fine turno, e il riassunto non aspetta il promemoria (il hook PreCompact chiede di portare «Da non perdere»). Valore indicativo (CR-036, D26: il contesto di base dell'ambiente è ~74.000 e il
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
          "esito_poc", "controllo_fasi", "consegna", "approccio_cambiato")
EVENTO_MANAGER_AI = "decisione_manager_ai"
PUNTI = ("visione", "iterazione_scoperta", "iterazione_poc", "iterazione_design", "giri_correzione", "criteri", "modello_giudice", "mandato", "do", "promozione", "livello", "sopra_livello", "tetto", "tetto_scoperta", "altro")
LEGACY = {"scoperta": "decisione_scoperta", "modello_giudice": "modello_giudice", "mandato": "mandato_approvato",
          "poc": "poc_decisione", "design": "approvazione_design"}      # nomi dei kit precedenti, ancora letti
# Controlli obbligatori della Guida (MUST): una deroga non li salta né li rinvia oltre la chiusura (CR-038, revisione). Ruolo «di costruzione»: sviluppatori, engineer, operations, tester e simili.
PROTETTI = ("security-officer", "revisore-sicurezza", "revisore-privacy", "giudice-k1", "revisore-ai")
ESSENZIALI = ("analista-funzionale",)      # produce il backlog del Design (T06) che serve a D38, D39 e D41, ed è membro del Discovery group (Guida §8): non si salta
COSTRUZIONE_RE = re.compile(r"(developer|engineer|dba|operations|incident|release|admin|steward|specialist|tester|writer|web-designer)")      # ruoli che scrivono nel prodotto o lo mettono in esercizio
# CR-047: memoria del progetto, criteri di revisione e insieme di regressione
DIR_ABSTRACT = "eiraman/abstract"
LEZIONI = "eiraman/abstract/LEZIONI.md"        # regola 5: una riga per pacchetto chiuso; a ogni ruolo tranne quelli sotto hard blinding o independent context (`senza_blinding`, D1)
DIR_REGRESSIONE = "eiraman/regressione"        # regola 7
GIRI_CORREZIONE = 2                            # regola 7: giri di correzione per pacchetto, se il mandato non dice altro (`limiti.giri_correzione`)
VERIFICATORE_RE = re.compile(r"(tester|revisore|reviewer|giudice|security-officer)")      # ruoli sotto hard blinding o independent context: mai LEZIONI.md (regola 5)
NON_REVISIONE = ("revisore-ai", "giudice-k1", "security-officer")      # i loro ordini li compone lo strumento con un oggetto fisso: non portano `TGT`
CRITERI_SEZIONI = (("che cosa si guarda", r"che cosa si guarda|oggetto|what is looked at"), ("passa o non passa", r"passa|pass|fail"), ("esempi", r"esempi|casi|example"))
DIR_CASI = "eiraman/casi"                      # regola 6: i casi non dichiarati del revisore; l'ordine non li consegna mai all'esecutore
STAFFING_COPERTURE = ("profilo vicino", "nuovo profilo", "passo saltato")      # regola 11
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
    if giro == "abstract": return f"{DIR_ABSTRACT}/{wp}.md"      # CR-047, regole 3 e 4: l'abstract di consegna di un pacchetto o di una fase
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


def tipo_id(wp, onde=()):
    """Tipo di un id che compone lo strumento (Scoperta, gate, Revisore AI, analisi di stallo, POC, Design), con pattern esatti, mai prefissi (CR-047): un id di
    costruzione è testo libero, quindi `WP-SEC-01`, `WP-GUI-01`, `WP-R10-01`, `WP-DB-01`, `WP-POC2-01` o `WP-D2-01` non sono id di fase. `onde`: le Wave di
    stato.json (il gate di una Wave è `WP-G-<wave>`, R3 è `WP-R3-<wave>`). None se l'id non è uno di questi."""
    w = str(wp or "")
    onda = r"(?:W?\d+" + "".join("|" + re.escape(str(x)) for x in onde if str(x)) + ")"
    for tipo, rx in (("scoperta", r"WP-S(?:-\d+)?"), ("gate", r"WP-G(?:-" + onda + ")?"), ("stallo", r"WP-RS"), ("revisore", r"WP-R[124]|WP-R3-" + onda),
                     ("poc", r"WP-POC(?:-\d+)?"), ("design", r"WP-D(?:-\d+)?")):
        if re.fullmatch(rx, w): return tipo
    return None


def fase_per_id(wp, onde=()):
    """Fase di un pacchetto dal suo id, solo per gli id che compone lo strumento (CR-040; CR-047: pattern esatti di `tipo_id`). None se l'id non la dice.
    Per un pacchetto registrato in stato.json vale la fase registrata (`fase_pacchetto`)."""
    t = tipo_id(wp, onde)
    if t in ("scoperta", "gate") or (t == "revisore" and wp == "WP-R1"): return FASI_CANONICHE[0]
    if t == "poc": return FASI_CANONICHE[1]
    if t == "design" or (t == "revisore" and wp == "WP-R2"): return FASI_CANONICHE[2]
    return None


def pacchetti_registrati(root, pk=None):
    if pk is not None: return pk
    return [p for p in (jf(os.path.join(root, "eiraman", "stato.json")).get("pacchetti") or []) if isinstance(p, dict) and p.get("id")]


def fase_pacchetto(root, wp, pk=None):
    """Indice di fase (0 Scoperta … 4 Accettazione ed esercizio) del pacchetto `wp` (CR-047): la fase registrata in `eiraman/stato.json`; per un id non registrato,
    o registrato con una fase non riconosciuta, quella dei pattern esatti di `fase_per_id`. None se nessuna delle due la dice. È il test unico di `--ordine` e dell'hook."""
    pk = pacchetti_registrati(root, pk)
    p = next((x for x in pk if x.get("id") == wp), None)
    if p is not None and fase(p) is not None: return fase(p)
    f = fase_per_id(wp, {str(x.get("wave")) for x in pk if x.get("wave")})
    return FASI_CANONICHE.index(f) if f else None


# ---- CR-054: file posseduti da ogni pacchetto, parallelismo come regola, classe del difetto ----
def _norm_file(x):
    """Percorso normalizzato (barre normali, `normpath`, senza `./` iniziale e senza `/` finale). Vuoto se resta solo la cartella del progetto."""
    x = posixpath.normpath(str(x).strip().replace("\\", "/"))
    return "" if x in (".", "/") else x


def file_pacchetto(p):
    """I file che il pacchetto scrive (CR-054, D-054-1): lista normalizzata, [] se dichiara `nessuno`, None se non li ha dichiarati (pacchetto aperto prima di CR-054)."""
    v = p.get("file") if isinstance(p, dict) else None
    return [n for n in (_norm_file(x) for x in v if str(x).strip()) if n] if isinstance(v, list) else None


def file_sovrapposti(a, b):
    """Le coppie di percorsi di `a` e `b` che si toccano, senza distinguere maiuscole: uguali, uno dentro la cartella dell'altro, uno schema che copre l'altro; e, nel dubbio,
    due schemi che potrebbero coprire lo stesso file (stessa radice prima del primo carattere speciale `* ? [`)."""
    out = []
    for x in a:
        for y in b:
            xl, yl = x.lower(), y.lower()
            if xl == yl or xl.startswith(yl + "/") or yl.startswith(xl + "/") or fnmatch.fnmatchcase(xl, yl) or fnmatch.fnmatchcase(yl, xl):
                out.append(x if xl == yl else f"{x} e {y}"); continue
            gx, gy = bool(re.search(r"[*?\[]", xl)), bool(re.search(r"[*?\[]", yl))
            if not (gx or gy): continue
            sx, sy = re.split(r"[*?\[\]]", xl)[-1], re.split(r"[*?\[\]]", yl)[-1]      # parte letterale dopo l'ultimo carattere speciale
            if gx and gy:
                if sx != sy and not sx.endswith(sy) and not sy.endswith(sx) and "/" not in sx + sy: continue      # estensioni diverse: disgiunti
                px, py = re.split(r"[*?\[]", xl)[0], re.split(r"[*?\[]", yl)[0]
                if px.startswith(py) or py.startswith(px): out.append(f"{x} e {y} (schemi che possono coprire lo stesso file)")
            else:      # uno schema e un percorso letterale (che può essere una cartella): si toccano se lo schema copre il percorso o un file dentro di esso
                pat, lit, suf = (xl, yl, sx) if gx else (yl, xl, sy)
                if "/" in suf:
                    pp = re.split(r"[*?\[]", pat)[0]
                    if pp.startswith(lit) or lit.startswith(pp): out.append(f"{x} e {y} (lo schema può coprire la cartella)")
                elif fnmatch.fnmatchcase(lit + "/x" + suf, pat): out.append(f"{x} e {y} (lo schema può coprire un file dentro)")
    return out


def norm_classe(x):
    """Nome di classe del difetto: minuscole, senza punteggiatura, spazi normalizzati (CR-054, D-054-3)."""
    return " ".join(re.sub(r"[^\w\s]", " ", str(x or "").lower()).split())


def pacchetti_in_corso(st):
    return {e.get("wp") for e in st.in_corso if e.get("wp")}


def conflitti_file(st, pkg):
    """[(pacchetto in corso, coppie)] con cui i file di `pkg` si sovrappongono (CR-054, D-054-1: due agenti non scrivono mai sugli stessi file). Un pacchetto senza file
    dichiarati (aperto prima di CR-054) non si può confrontare: nessun conflitto, e il Coordinatore AI lo legge fra gli avvisi."""
    mio = file_pacchetto(pkg)
    if not mio: return []
    res, in_c = [], pacchetti_in_corso(st)
    for q in st.pk:
        if q["id"] == pkg["id"] or q["id"] not in in_c or fase(q) != 3: continue
        altri = file_pacchetto(q)
        if altri:
            s = file_sovrapposti(mio, altri)
            if s: res.append((q["id"], s))
    return res


def approccio_dovuto(st, wp):
    """La classe se il pacchetto è stato respinto due volte sulla stessa classe (CR-054, D-054-3) e dopo l'ultimo rifiuto non c'è un `approccio_cambiato`; altrimenti None."""
    rif = rifiuti(st, wp)
    if not rif or not rif[-1].get("classe"): return None
    c = rif[-1]["classe"]
    if sum(1 for r in rif if norm_classe(r.get("classe")) == norm_classe(c)) < 2: return None
    idx = max(i for i, e in enumerate(st.reg) if e.get("evento") == "rifiuto_revisione" and e.get("wp") == wp)
    if any(e.get("evento") == "approccio_cambiato" and e.get("wp") == wp and e.get("approccio") for e in st.reg[idx + 1:]): return None
    return c


def approccio_registrato(st, wp):
    """Il nuovo approccio registrato dopo il secondo rifiuto sulla stessa classe, se c'è e se vale ancora (nessun rifiuto più recente)."""
    rif = rifiuti(st, wp)
    if not rif or not rif[-1].get("classe") or sum(1 for r in rif if norm_classe(r.get("classe")) == norm_classe(rif[-1]["classe"])) < 2: return None
    idx = max(i for i, e in enumerate(st.reg) if e.get("evento") == "rifiuto_revisione" and e.get("wp") == wp)
    ap = [e for e in st.reg[idx + 1:] if e.get("evento") == "approccio_cambiato" and e.get("wp") == wp and e.get("approccio")]
    return ap[-1]["approccio"] if ap else None


def cmd_pacchetto(root, pid, campi):
    """Apre o aggiorna un pacchetto in `eiraman/stato.json` con una fase di un elenco chiuso (CR-040). I sinonimi più comuni si normalizzano.
    CR-047: `dipende` è obbligatorio alla prima apertura e dove manca (regola 2); `criteri`, `area` e `prova` sono facoltativi."""
    richiedi_eiraman(root)
    f = " ".join(str(campi.get("fase") or "").lower().split())
    if FASE.get(f) is None:
        sys.exit(f"fase «{campi.get('fase')}» non ammessa. Ammesse: {', '.join(FASI_AMMESSE)} (e i sinonimi più comuni: scale, build, discovery, design e planning, accettazione ed esercizio…)")
    sp = os.path.join(root, "eiraman", "stato.json")
    s = jf(sp)
    if not s: sys.exit("manca eiraman/stato.json")
    pk = s.setdefault("pacchetti", [])
    p = next((x for x in pk if isinstance(x, dict) and x.get("id") == pid), None)
    nuovo = p is None
    if nuovo and not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", pid): sys.exit(f"id «{pid}» non ammesso: lettere, cifre, `.`, `_` e `-`, senza `/` né spazi (finisce nel nome dei file e nel comando `--ordine`)")
    if nuovo: p = {"id": pid, "avanzamento": "da fare"}
    if campi.get("dipende") is None and "dipende" not in p and not nuovo and fase(p) in (0, 1, 2):
        print(f"avviso: {pid} è un pacchetto di fase senza `dipende` (CR-047, regola 2): l'aggiornamento prosegue e la dipendenza resta quella di fase (Scoperta, POC, Design); dichiarala con dipende=… se vuoi un'altra")
    elif campi.get("dipende") is None and "dipende" not in p:
        sys.exit(f"manca dipende=<id,id…|nessuna> (CR-047, regola 2): il pacchetto dice da quali pacchetti dipende, così `--ordine` porta i loro abstract; senza dipendenze scrivi dipende=nessuna")
    if campi.get("dipende") is not None:
        ids = [x for x in re.split(r"[,;\s]+", campi["dipende"].strip()) if x]
        if not ids: sys.exit("dipende= è vuoto: scrivi gli id dei pacchetti (separati da virgola) o «nessuna»")
        if "nessuna" in ids and len(ids) > 1: sys.exit("dipende=nessuna non si mescola con altri id")
        noti = {x.get("id") for x in pk if isinstance(x, dict)}
        ignoti = [x for x in ids if x != "nessuna" and (x == pid or x not in noti)]
        if ignoti: sys.exit("dipende: «" + "», «".join(ignoti) + "» non è un altro pacchetto di stato.json (id esatti, separati da virgola)")
        if ids != ["nessuna"]:      # niente cicli: un pacchetto non dipende, anche indirettamente, da sé
            grafo = {x["id"]: list(x.get("dipende") or []) for x in pk if isinstance(x, dict)}
            vis, pila = set(), list(ids)
            while pila:
                x = pila.pop()
                if x == pid: sys.exit(f"dipende: ciclo, {pid} risulterebbe dipendere da sé stesso")
                if x not in vis: vis.add(x); pila += grafo.get(x, [])
        p["dipende"] = [] if ids == ["nessuna"] else ids
    if campi.get("criteri"):
        e = criteri_errori(root, campi["criteri"])
        if e: sys.exit("criteri: " + "; ".join(e))
        p["criteri"] = campi["criteri"].replace(os.sep, "/")
    if campi.get("area"): p["area"] = campi["area"]
    if campi.get("prova"):
        if campi["prova"] not in ("si", "no", "sì"): sys.exit("prova=<si|no>")
        p["prova"] = campi["prova"] != "no"
    if campi.get("file") is not None:      # CR-054, D-054-1: i file che il pacchetto scrive
        grezzi = [x for x in re.split(r"[,;]", campi["file"]) if x.strip()]
        fs = [_norm_file(x) if x.strip() != "nessuno" else "nessuno" for x in grezzi]
        if not fs: sys.exit("file= è vuoto: scrivi i percorsi che il pacchetto scrive (separati da virgola) o «nessuno» se non scrive file")
        if "" in fs: sys.exit("file: un percorso è vuoto o è la cartella del progetto intera (`./`, `.`): scrivi i percorsi che il pacchetto scrive (CR-054)")
        if any("{" in x or "}" in x for x in fs): sys.exit("file: le graffe `{a,b}` non sono ammesse (la virgola separa i percorsi): scrivi un percorso per ogni file o cartella (CR-054)")
        if "nessuno" in fs and len(fs) > 1: sys.exit("file=nessuno non si mescola con altri percorsi")
        cattivi = [x for x in fs if x != "nessuno" and (x.startswith("/") or x == ".." or x.startswith("../") or x in ("*", "**"))]
        if cattivi: sys.exit("file: «" + "», «".join(cattivi) + "» non è ammesso: percorsi relativi alla cartella del progetto, mai l'intera cartella (CR-054)")
        p["file"] = [] if fs == ["nessuno"] else fs
    elif "file" not in p and FASE[f] == 3:
        if nuovo or fase(p) != 3: sys.exit(f"manca file=<percorsi|nessuno> (CR-054, D-054-1): ogni pacchetto di costruzione dichiara i file che scrive, così lo strumento fa partire insieme i pacchetti indipendenti e rifiuta due agenti sugli stessi file; se non scrive file, scrivi file=nessuno")
        print(f"avviso: {pid} non dichiara i file che scrive (CR-054, D-054-1): resta valido, ma la sovrapposizione con gli altri pacchetti non si controlla; dichiarali con file=<percorsi|nessuno>")
    if nuovo: pk.append(p)
    p["fase"] = FASI_CANONICHE[FASE[f]]
    for k in ("titolo", "avanzamento", "wave", "descrizione", "tecnico"):
        if campi.get(k): p[k] = campi[k]
    with open(sp + ".tmp", "w", encoding="utf-8") as fo: json.dump(s, fo, ensure_ascii=False, indent=2)
    os.replace(sp + ".tmp", sp)
    print(f"pacchetto {pid}: fase «{p['fase']}», dipende " + (", ".join(p["dipende"]) if p.get("dipende") else ("nessuna" if "dipende" in p else "non dichiarato")) + (f", criteri {p['criteri']}" if p.get("criteri") else "") + (", prova di costruzione" if p.get("prova") else "")
          + (", file " + (", ".join(p["file"]) if p["file"] else "nessuno") if "file" in p else ", file non dichiarati"))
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
    fs = [f for f in glob.glob(os.path.join(root, "eiraman", cartella, prefisso + "*"))
          if not re.match(re.escape(prefisso) + r"[A-Za-z0-9]", os.path.basename(f))]      # CR-047: «WP-1» non è «WP-10»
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
    if file_di_fase(root, t, 1): return True      # la POC non si salta: Guida §8, «All five phases MUST be executed» (CR-040); CR-047: per fase registrata, non per prefisso
    m = re.search(r"-([a-z][a-z0-9-]*)-(T\d\d)(?:-|\.md|$)", os.path.basename(t)) or re.match(r"^([a-z][a-z0-9-]*):(T\d\d)$", t)
    ru, tid = (m.group(1), m.group(2)) if m else (ruolo, t if re.match(r"^T\d\d$", t) else None)
    if ru in PROTETTI or ru in ESSENZIALI: return True
    if ru and tid:
        prof, _ = trova_profilo(root, ru)
        return any(c.get("id") == tid and c.get("classe_rischio") for c in (prof or {}).get("catalogo", []))
    return False


def ruolo_costruzione(root, ruolo):
    return bool(COSTRUZIONE_RE.search(str(ruolo or "")))


# ---- CR-047: abstract con campi fissi, memoria del progetto, criteri di revisione, regressione, staffing, isolamento ----
def esecutore(root, ruolo):
    """Esecutore di costruzione (CR-047, regole 2, 6, 7 e 8): il suo ordine su un pacchetto di costruzione porta i criteri di revisione e, per una prova di costruzione,
    la prova di isolamento. Tester, revisori, giudice K1, Revisore AI e Security Officer non sono esecutori. Chi riceve abstract e lezioni lo dice `senza_blinding`."""
    return ruolo_costruzione(root, ruolo) and not VERIFICATORE_RE.search(str(ruolo or "")) and ruolo not in PROTETTI


HARD_BLINDING = (FAC,)      # ruoli sempre in hard blinding oltre a verificatori e protetti (RIFERIMENTO §3: il Design Thinking Facilitator), su qualunque pacchetto


def senza_blinding(root, ruolo, wp, pk=None):
    """Ruolo che può ricevere gli abstract delle dipendenze e `LEZIONI.md` (CR-047, regole 1 e 5, decisione D1): tutti tranne chi lavora sotto hard blinding o
    independent context, cioè revisori, tester che verificano (`VERIFICATORE_RE`), ruoli protetti (`PROTETTI`: giudice K1, Revisore AI, Security Officer), il Design
    Thinking Facilitator (`HARD_BLINDING`, su qualunque pacchetto) e i membri del gruppo della Scoperta sui pacchetti di fase Scoperta (contesto indipendente). La fase
    è quella registrata in stato.json (`fase_pacchetto`), non un prefisso dell'id. Gli esclusi ricevono solo i file di prodotto citati in `ART`. Test unico di
    `--ordine` e dell'hook."""
    r = str(ruolo or "")
    if VERIFICATORE_RE.search(r) or r in PROTETTI or r in HARD_BLINDING: return False
    return fase_pacchetto(root, wp, pk) != 0


def pacchetto_costruzione(st, wp):
    """Il pacchetto `wp` se è registrato in stato.json con fase di costruzione (Scale), altrimenti None: decide i controlli delle regole 2, 6, 7, 8 e 10, con lo
    stesso test in `--ordine` e nell'hook (CR-047). Mai un prefisso dell'id."""
    return next((p for p in st.wp_fase(3) if p["id"] == wp), None)


def fase_ordine_errore(st, ruolo, wp):
    """Perché un ruolo di costruzione non può lavorare su `wp`, o None (CR-047, regole 2, 6 e 8; test unico di `--ordine` e dell'hook): il pacchetto non è registrato e
    l'id non è uno di quelli che compone lo strumento, oppure è registrato con una fase non riconosciuta; un esecutore di costruzione lavora solo su un pacchetto
    di costruzione o di consegna, mai su uno di Scoperta, POC o Design (lì salterebbe criteri e prova di isolamento)."""
    if not ruolo_costruzione(st.root, ruolo): return None
    n = fase_pacchetto(st.root, wp, st.pk)
    apri = f"`python3 tools/passo.py --pacchetto {wp} fase=costruzione dipende=<id,id…|nessuna> file=<percorsi|nessuno> titolo=\"…\"` (poi i criteri di revisione: regola 6)"
    if n is None:
        if any(p["id"] == wp for p in st.pk):
            return f"il pacchetto {wp} ha in stato.json la fase «{next(p for p in st.pk if p['id'] == wp).get('fase')}», non riconosciuta: aggiornala con {apri} prima di avviare un ruolo di costruzione"
        return f"il pacchetto {wp} non è registrato in stato.json: aprilo con {apri} prima di avviare un ruolo di costruzione"
    if n in (0, 1, 2) and esecutore(st.root, ruolo):
        return f"il pacchetto {wp} è di fase «{FASI_CANONICHE[n]}»: un esecutore di costruzione lavora su un pacchetto di costruzione, con i criteri di revisione e, per una prova, la prova di isolamento (regole 6 e 8). Se è lavoro di costruzione registralo con {apri}"
    return None


def id_del_file(rel, pk):
    """Il pacchetto a cui appartiene un file di uscita (`eiraman/evidenze/<wp>-…`): l'id registrato più lungo che apre il nome del file, o un id che compone lo
    strumento (pattern esatti). None se non c'è."""
    b = os.path.basename(str(rel or ""))
    for i in sorted((str(p["id"]) for p in pk), key=len, reverse=True):
        if b.startswith(i + "-") or b.startswith(i + "."): return i
    m = re.match(r"(WP-[A-Z]+(?:-W?\d+)?)[-.]", b)
    return m.group(1) if m and tipo_id(m.group(1)) else None


def file_di_fase(root, rel, n, pk=None):
    """Il file di uscita `rel` appartiene a un pacchetto di fase `n` (fase registrata, o pattern esatto se il pacchetto non è registrato). Per la Scoperta (0) i
    pacchetti del controllo di sicurezza («gate») non contano."""
    pk = pacchetti_registrati(root, pk if pk is not None else (_ST.pk if _ST is not None and _ST.root == root else None))
    i = id_del_file(rel, pk)
    if not i or fase_pacchetto(root, i, pk) != n: return False
    if n == 0:
        p = next((x for x in pk if x["id"] == i), None)
        if (p is not None and "gate" in str(p.get("titolo", "")).lower()) or tipo_id(i) == "gate": return False
    return True


def verificatore_costruzione(ruolo):
    """Verificatore di un pacchetto di costruzione (tester, revisori di dominio): il suo ordine porta il campo TGT (regola 10)."""
    r = str(ruolo or "")
    return bool(re.search(r"(tester|revisore|reviewer)", r)) and r not in NON_REVISIONE


def carica_wire(root):
    import valida_wire as VW
    return jf(os.path.join(root, "role-profiles", "_dialetto", "wire.json")) or VW.carica()


def file_abstract(root, wp):
    """Il file dell'abstract di consegna del pacchetto in `eiraman/abstract/` (`<wp>.md`), o None."""
    for pat in (f"{wp}.md", f"{wp}.*", f"{wp}-*"):
        for f in sorted(glob.glob(os.path.join(root, DIR_ABSTRACT, pat))):
            if os.path.isfile(f) and os.path.basename(f) != os.path.basename(LEZIONI): return os.path.relpath(f, root).replace(os.sep, "/")
    return None


def abstract_errori(root, wp, st=None):
    """Errori dell'abstract del pacchetto (CR-047, regole 3 e 4): file presente, messaggio Wire `T:abstract` con gli otto campi fissi, ciascuno una volta e non
    vuoto. Lista vuota = abstract valido. Ogni errore dice che cosa aggiungere."""
    import valida_wire as VW
    rel = file_abstract(root, wp)
    if not rel: return [f"manca l'abstract {DIR_ABSTRACT}/{wp}.md (messaggio Wire `T:abstract` con i campi fissi: vedi _dialetto/WIRE.md)"]
    try: testo = open(os.path.join(root, rel), encoding="utf-8").read()
    except OSError: return [f"{rel} non si legge"]
    W = carica_wire(root)
    ab = W.get("abstract")
    if not ab: return ["il dialetto in uso (wire.json) non ha il modulo `abstract`: aggiorna _dialetto/ alla versione 0.6.0 o successiva"]
    if not testo.strip(): return [f"{rel} è vuoto"]
    m = VW.intestazione(testo, W)
    if m is None or m.group("task") != ab.get("task", "abstract"):
        return [f"{rel}: la prima riga deve essere `@coordinator <ruolo> #{wp} T:abstract W0.2`, poi i campi {' '.join(ab['campi'])}, ciascuno una volta e non vuoto"]
    err = [] if m.group("wp") == wp else [f"{rel}: l'intestazione cita #{m.group('wp')}, non #{wp}"]
    global _ST
    salvo = _ST
    if st is None: st = Stato(root); _ST = salvo      # il contesto del controllo (regola 3): pacchetto di costruzione, rifiuti già registrati
    pk = next((x for x in st.pk if x["id"] == wp), None)
    ctx = {"costruzione": pk is not None and fase(pk) == 3, "rifiuti": len(rifiuti(st, wp))}
    return err + [f"{rel}: {e}" for e in VW.check(testo, W, ctx)]


def sezioni_md(testo):
    """[(titolo, corpo)] delle sezioni di un file Markdown, in ordine."""
    sez, tit, corpo = [], None, []
    for r in testo.splitlines():
        m = re.match(r"^#{1,6}\s+(.*)$", r)
        if m:
            if tit is not None: sez.append((tit, "\n".join(corpo)))
            tit, corpo = m.group(1), []
        elif tit is not None: corpo.append(r)
    if tit is not None: sez.append((tit, "\n".join(corpo)))
    return sez


def criteri_errori(root, rel):
    """Criteri di revisione fissati prima della costruzione (CR-047, regola 6): un file in `eiraman/` con tre sezioni non vuote (che cosa si guarda, che cosa
    passa o non passa, uno o due esempi). I casi non dichiarati restano al revisore: non vanno in questo file."""
    rel = str(rel or "").replace(os.sep, "/")
    if not rel.startswith("eiraman/") or ".." in rel.split("/"):
        return [f"criteri di revisione: il file sta in eiraman/ (di norma eiraman/criteri/<pacchetto>.md), non «{rel}»"]
    p = os.path.join(root, rel)
    if not (os.path.isfile(p) and os.path.getsize(p) > 0): return [f"manca il file dei criteri di revisione {rel}"]
    sez = sezioni_md(open(p, encoding="utf-8", errors="replace").read())
    usate, err = set(), []
    for nome, rx in CRITERI_SEZIONI:      # tre titoli distinti: un solo titolo non copre due sezioni
        i = next((i for i, (ti, co) in enumerate(sez) if i not in usate and re.search(rx, ti, re.I) and co.strip()), None)
        if i is None: err.append(f"{rel}: manca la sezione «{nome}» (un titolo distinto che la nomina, con un contenuto)")
        else: usate.add(i)
    return err


def impronta_file(root, rel):
    try:
        with open(os.path.join(root, rel), "rb") as f: return "sha256:" + hashlib.sha256(f.read()).hexdigest()
    except OSError: return None


def isolamento_file(wp):
    return f"eiraman/evidenze/{wp}-isolamento.md"


def isolamento_errori(root, wp):
    """Prova di isolamento di una prova di costruzione (CR-047, regola 8): due sezioni, «Prova positiva» (la costruzione resta nel luogo di prova) e «Prova negativa»
    (si ferma se prova a uscirne), ciascuna una sola volta, con un titolo proprio, la riga `Comando:` e una sola riga `Esito:` (sottosezioni comprese), che è
    `Esito: superata`. Lo strumento controlla che la prova sia registrata e superata: non la esegue
    (limite dichiarato); la esegue chi lavora sul progetto."""
    rel = isolamento_file(wp)
    p = os.path.join(root, rel)
    if not (os.path.isfile(p) and os.path.getsize(p) > 0):
        return [f"prova di isolamento mancante: registra {rel} con le sezioni «Prova positiva» e «Prova negativa», ciascuna con le righe `Comando:` ed `Esito: superata` (i dati e le impostazioni di prova sono separati da quelli veri del Manager umano)"]
    righe = open(p, encoding="utf-8", errors="replace").read().splitlines()
    tit = [(i, len(m.group(1)), m.group(2)) for i, r in enumerate(righe) for m in [re.match(r"^(#{1,6})\s+(.*)$", r)] if m]
    def corpo(k):      # la sezione con le sue sottosezioni: fino al titolo successivo di livello uguale o superiore
        i, liv, _ = tit[k]
        fine = next((j for j, l, _ in tit[k + 1:] if l <= liv), len(righe))
        return righe[i + 1:fine]
    err, usate = [], set()
    for nome, rx in (("Prova positiva", r"prova positiva|positive proof"), ("Prova negativa", r"prova negativa|negative proof")):
        ks = [k for k, (_, _, t) in enumerate(tit) if re.search(rx, t, re.I)]
        if not ks: err.append(f"{rel}: manca la sezione «{nome}»"); continue
        if len(ks) > 1: err.append(f"{rel}: la sezione «{nome}» compare {len(ks)} volte: una sola, con un solo esito"); continue
        if ks[0] in usate: err.append(f"{rel}: «{nome}» ha bisogno di un titolo proprio, distinto da quello dell'altra prova"); continue
        usate.add(ks[0])
        c = corpo(ks[0])      # CR-047, regola 8: una sola riga `Esito:` per sezione (sottosezioni comprese), uguale a `Esito: superata`
        if not any(re.match(r"^\W*Comando:\s*\S", l, re.I) for l in c): err.append(f"{rel}: «{nome}» senza la riga `Comando:` con un contenuto")
        esiti = [l for l in c if re.match(r"^\W*Esito\s*[:=–—-]", l, re.I)]
        if len(esiti) != 1: err.append(f"{rel}: «{nome}» ha {len(esiti)} righe `Esito:`: ne serve una sola, `Esito: superata`")
        elif not re.match(r"^\W*Esito:\s*superata\.?\s*$", esiti[0], re.I): err.append(f"{rel}: «{nome}» senza `Esito: superata` (la prova è registrata ma non superata)")
    return err


# ---- CR-058: mappa delle dipendenze, elenco degli impatti, verifica di completezza e coerenza ----
MAPPA_DIPENDENZE = "eiraman/dipendenze.md"      # D-058-1: prodotta in Design, artefatto versionato del progetto
DIR_IMPATTI = "eiraman/impatti"                  # D-058-3: un elenco per pacchetto, ricavato dalla mappa prima di aprire il pacchetto
DIR_COMPLETEZZA = "eiraman/completezza"          # D-058-4: l'esito della verifica, per pacchetto (non in evidenze/: lì un file col nome del pacchetto conta come ricevuta)


def impatti_file(wp): return f"{DIR_IMPATTI}/{wp}.md"
def completezza_file(wp): return f"{DIR_COMPLETEZZA}/{wp}.md"


def norm_comp(x):
    """Nome di un componente confrontato senza apici, maiuscole e spazi doppi."""
    return re.sub(r"\s+", " ", str(x or "").replace("`", "").strip().strip("*").strip()).casefold()


def mappa_componenti(root):
    """(componenti, errori) della mappa delle dipendenze (D-058-1). Una riga per componente: `- <componente> | usa: <…|nessuno> | usato da: <…|nessuno>`."""
    p = os.path.join(root, MAPPA_DIPENDENZE)
    if not (os.path.isfile(p) and os.path.getsize(p) > 0):
        return [], [f"manca la mappa delle dipendenze {MAPPA_DIPENDENZE} (CR-058, D-058-1): la produce il Design; una riga per componente (modulo, file o gruppo di file, dato, interfaccia, documento, test): "
                    "`- <componente> | usa: <elenco|nessuno> | usato da: <elenco|nessuno>`"]
    comp, err = [], []
    for r in open(p, encoding="utf-8", errors="replace").read().splitlines():
        if not re.match(r"^\s*[-*]\s+\S", r): continue
        m = re.match(r"^\s*[-*]\s+(.+?)\s*\|\s*usa:\s*(\S.*?)\s*\|\s*usato da:\s*(\S.*?)\s*$", r, re.I)
        if m: comp.append(norm_comp(m.group(1)))
        else: err.append(r.strip()[:60])
    if err: return comp, [f"{MAPPA_DIPENDENZE}: righe senza `| usa: … | usato da: …` (nessuno si dichiara): " + " ; ".join(err[:3])]
    if not comp: return comp, [f"{MAPPA_DIPENDENZE}: nessun componente (una riga `- <componente> | usa: … | usato da: …` per ciascuno)"]
    return comp, []


def impatti_voci(root, wp, contro_mappa=False):
    """(voci, nessuno, errori) dell'elenco degli impatti del pacchetto (D-058-3): `- <componente>: <perché dipende da ciò che si tocca>`, oppure `Nessun impatto: <motivo>`.
    Con `contro_mappa` (solo all'ordine) ogni componente elencato deve stare nella mappa attuale: sui pacchetti già chiusi non si ricontrolla, così una mappa che cambia non li riapre."""
    rel = impatti_file(wp)
    p = os.path.join(root, rel)
    if not (os.path.isfile(p) and os.path.getsize(p) > 0):
        return [], False, [f"manca l'elenco degli impatti {rel} (CR-058, D-058-3): ricavalo dalla mappa {MAPPA_DIPENDENZE}, tutto ciò che dipende da ciò che il pacchetto tocca: "
                           "`- <componente>: <perché dipende>`, oppure `Nessun impatto: <motivo>`"]
    righe = open(p, encoding="utf-8", errors="replace").read().splitlines()
    voci = [(norm_comp(m.group(1)), m.group(1).strip()) for r in righe for m in [re.match(r"^\s*[-*]\s+([^:|]+?)\s*:\s*\S", r)] if m]
    nessuno = any(re.match(r"^\W*nessun impatto\s*:\s*\S", r, re.I) for r in righe)
    if not voci and not nessuno: return [], False, [f"{rel}: nessuna voce `- <componente>: <perché dipende>` e nessuna riga `Nessun impatto: <motivo>`"]
    if voci and nessuno: return voci, nessuno, [f"{rel}: «Nessun impatto» e voci insieme: una cosa sola"]
    if not contro_mappa: return voci, nessuno, []
    mappa, _ = mappa_componenti(root)
    fuori = [orig for n, orig in voci if mappa and n not in mappa]
    if fuori: return voci, nessuno, [f"{rel}: {', '.join(fuori[:3])} non sono nella mappa {MAPPA_DIPENDENZE}: l'elenco si ricava dalla mappa; se manca il componente aggiungilo alla mappa"]
    return voci, nessuno, []


def proposta_file(wp): return f"eiraman/dipendenze/{wp}.md"      # D-058-2: l'esecutore propone le modifiche alla mappa qui (in OUT); il Coordinatore AI le unisce alla mappa alla chiusura


def proposta_errori(root, wp):
    """Prima dell'ordine al verificatore (e alla chiusura): ogni componente della proposta dell'esecutore sta nella mappa (il Coordinatore AI l'ha unita). Senza proposta, nessun errore."""
    p = os.path.join(root, proposta_file(wp))
    if not os.path.isfile(p): return []
    mappa, _ = mappa_componenti(root)
    manca = []
    for r in open(p, encoding="utf-8", errors="replace").read().splitlines():
        m = re.match(r"^\s*[-*]\s+(.+?)\s*\|\s*usa:\s*\S.*\|\s*usato da:\s*\S", r, re.I)
        if m and norm_comp(m.group(1)) not in mappa: manca.append(m.group(1).strip())
    return [f"{proposta_file(wp)}: {', '.join(manca[:3])} non sono ancora nella mappa {MAPPA_DIPENDENZE}: uniscila alla mappa prima di avviare il verificatore (CR-058, D-058-2)"] if manca else []


def completezza_errori(root, wp):
    """Verifica di completezza e coerenza prima della chiusura (D-058-4): per ogni voce dell'elenco degli impatti una riga `- <componente>: modificato` oppure
    `- <componente>: invariato, <motivo>`; una riga `Forma vecchia: <esito>` (nessun riferimento resta alla forma vecchia, o non applicabile con il motivo) e una riga
    `Mappa: aggiornata|invariata, <motivo>` (D-058-2). Lo strumento controlla che la verifica sia registrata, non la esegue (limite dichiarato): la esegue il Coordinatore AI e la controlla il revisore."""
    voci, nessuno, err = impatti_voci(root, wp)
    if err: return err
    rel = completezza_file(wp)
    p = os.path.join(root, rel)
    if not (os.path.isfile(p) and os.path.getsize(p) > 0):
        return [f"manca la verifica di completezza e coerenza {rel} (CR-058, D-058-4): una riga per ogni voce di {impatti_file(wp)} (`- <componente>: modificato` oppure `- <componente>: invariato, <motivo>`), "
                "poi `Forma vecchia: <nessun riferimento resta | non applicabile, motivo>` e `Mappa: <aggiornata|invariata>, <motivo>`"]
    righe = open(p, encoding="utf-8", errors="replace").read().splitlines()
    out = []
    for n, orig in voci:
        r = next((r for r in righe if (m := re.match(r"^\s*[-*]\s+([^:|]+?)\s*:\s*(.*)$", r)) and norm_comp(m.group(1)) == n), None)
        m = re.match(r"^\s*[-*]\s+[^:|]+?\s*:\s*(.*)$", r) if r else None
        t = (m.group(1) if m else "").strip()
        if r is None: out.append(f"{rel}: la voce «{orig}» dell'elenco degli impatti non è trattata")
        elif re.match(r"^modificat", t, re.I): pass
        elif re.match(r"^invariat", t, re.I):
            if len(re.findall(r"\w+", re.sub(r"^invariat\w*", "", t, flags=re.I))) < 3: out.append(f"{rel}: «{orig}» invariato senza il motivo (almeno tre parole)")
        else: out.append(f"{rel}: «{orig}»: scrivi `modificato` oppure `invariato, <motivo>`")
    vv = [r for r in righe if re.match(r"^\W*forma vecchia\s*:\s*\S", r, re.I)]
    if len(vv) != 1: out.append(f"{rel}: serve una sola riga `Forma vecchia: <esito>` (nessun riferimento alla forma vecchia, cercato in tutto il progetto; oppure non applicabile con il motivo)")
    mm = [r for r in righe if re.match(r"^\W*mappa\s*:\s*(aggiornata|invariata)\b.*\S", r, re.I)]
    if len(mm) != 1: out.append(f"{rel}: serve una sola riga `Mappa: aggiornata|invariata, <motivo>` (D-058-2: la mappa si aggiorna nella stessa candidata)")
    return out


# ---- CR-057: triage dei rilievi di revisione da parte del Manager AI ----
EVENTO_TRIAGE = "triage_rilievo"
DIR_RAPPORTI = "eiraman/rapporti"      # D-057-1: un solo rapporto per candidata, `<pacchetto>-<giro>.md`, con i rilievi in tre classi di gravità
RIMANDATI = "eiraman/rimandati.md"     # D-057-3: l'elenco dei rilievi rimandati alla versione successiva, scritto dallo strumento
GRAVITA = ("bloccante", "mandatorio", "facoltativo")
SCELTE_TRIAGE = ("umano", "eseguire", "rimandare", "ignorare")      # D-057-2: portarlo al Manager umano | farlo eseguire subito | rimandarlo | ignorarlo
PAROLE_GRAVITA = {"bloccante": "impedisce di usare il prodotto", "mandatorio": "", "facoltativo": "un miglioramento"}      # per il Manager umano: niente parole del metodo
TOCCA = ("nessuno", "richiesta", "tetto", "sicurezza")             # limiti che restano (Guida §4): ciò che cambia la richiesta, il tetto di spesa o la sicurezza va al Manager umano
RILIEVO_RE = re.compile(r"^\s*[-*]\s+([A-Za-z0-9][A-Za-z0-9._-]*)\s*\|\s*(bloccante|mandatorio|facoltativo)\s*\|\s*([^|]*?)\s*\|\s*(\S.*?)\s*$", re.I)


def rilievi_rapporto(root, rel):
    """I rilievi di un rapporto (D-057-1): `- <id> | bloccante|mandatorio|facoltativo | <classe del difetto> | <testo>` -> {id: (gravità, classe, testo)}. La gravità non è la classe del difetto (D-054-3)."""
    try: righe = open(os.path.join(root, rel), encoding="utf-8", errors="replace").read().splitlines()
    except OSError: return {}
    out = {}
    for r in righe:
        m = RILIEVO_RE.match(r)
        if m: out.setdefault(m.group(1), (m.group(2).lower(), m.group(3), m.group(4)))
    return out


def rapporti_del_pacchetto(root, wp):
    """I rapporti del pacchetto, dal giro più basso al più alto: `<pacchetto>-<giro>.md`, con il giro un numero (la `g` davanti è facoltativa). Un id come `WP-3-bis` non
    si confonde con `WP-3`: dopo l'id il nome ha solo il giro."""
    d = os.path.join(root, DIR_RAPPORTI)
    if not os.path.isdir(d): return []
    rx = re.compile(r"^" + re.escape(wp) + r"-g?(\d+)\.md$")
    fs = [(int(m.group(1)), f) for f in os.listdir(d) for m in [rx.match(f)] if m and os.path.isfile(os.path.join(d, f))]
    return [f"{DIR_RAPPORTI}/{f}" for _, f in sorted(fs)]


def rapporto_vuoto(root, rel):
    """Un rapporto senza rilievi si dichiara con la riga `Nessun rilievo` (non è malformato e non blocca gli ordini)."""
    try: return any(re.match(r"^\W*nessun rilievo\b", r, re.I) for r in open(os.path.join(root, rel), encoding="utf-8", errors="replace").read().splitlines())
    except OSError: return False


def estratto_eseguire(st, wp):
    """File con i soli rilievi scelti «eseguire» dell'ultimo rapporto (B2): `eiraman/estratti/<rapporto>.md`, che va in IN all'esecutore. Cause, non casi: un testo che elenca
    casi di prova è sostituito dalla sola classe del difetto. Ritorna il percorso, o None se non c'è nulla da correggere."""
    rap = rapporti_del_pacchetto(st.root, wp)
    if not rap: return None
    rel = rap[-1]
    ril, sc = rilievi_rapporto(st.root, rel), scelte_triage(st)
    righe = []
    for i, (g, classe, testo) in ril.items():
        e = sc.get((rel, i))
        if not e or e.get("scelta") != "eseguire": continue
        g_ = e.get("gravita") or g
        t = testo if not causa_errori(st.root, testo, "eiraman/regressione/.nessuno") else f"defect class: {classe}"
        righe.append(f"- {i} | {g_} | {classe} | {t}")
    if not righe: return None
    out = f"eiraman/estratti/{os.path.basename(rel)}"
    os.makedirs(os.path.join(st.root, "eiraman", "estratti"), exist_ok=True)
    with open(os.path.join(st.root, out), "w", encoding="utf-8") as f_:
        f_.write(f"# Rilievi da correggere ({os.path.basename(rel)})\n\nSolo i rilievi scelti per l'esecuzione dal Manager AI: cause, non casi di prova. Correggi l'intera classe del difetto.\n\n" + "\n".join(righe) + "\n")
    return out


def triage_pendenti(st):
    """[(rapporto, [id dei rilievi senza scelta])] per i rapporti di ogni pacchetto di costruzione (ultimo rapporto): ciò che aspetta il triage del Manager AI."""
    sc, out = scelte_triage(st), []
    for p in st.pk:
        rp = rapporti_del_pacchetto(st.root, p["id"])
        if not rp: continue
        sen = [i for i in rilievi_rapporto(st.root, rp[-1]) if (rp[-1], i) not in sc]
        if sen: out.append((rp[-1], sen))
    return out


def scelte_triage(st):
    """{(rapporto, rilievo): ultimo evento `triage_rilievo`}: una scelta più recente sostituisce la precedente (un rilievo rimandato si può poi eseguire)."""
    out = {}
    for e in st.reg:
        if e.get("evento") == EVENTO_TRIAGE: out[(e.get("rapporto"), e.get("rilievo"))] = e
    return out


def triage_errori(st, wp):
    """Per un ordine all'esecutore dopo un rapporto di revisione (D-057-2: niente giri di correzione automatici): ogni rilievo dell'ultimo rapporto ha la scelta del Manager AI e almeno
    uno è scelto «eseguire». Senza rapporti non c'è nulla da controllare."""
    rap = rapporti_del_pacchetto(st.root, wp)
    if not rap: return []
    rel = rap[-1]
    ril = rilievi_rapporto(st.root, rel)
    if not ril and rapporto_vuoto(st.root, rel): return []      # «Nessun rilievo»: niente da smistare
    if not ril: return [f"{wp}: il rapporto {rel} non ha rilievi nella forma `- <id> | bloccante|mandatorio|facoltativo | <classe del difetto> | <testo>` (CR-057, D-057-1)"]
    sc = scelte_triage(st)
    senza = [i for i in ril if (rel, i) not in sc]
    if senza: return [f"{wp}: i rilievi {', '.join(senza[:5])} del rapporto {rel} non hanno ancora la scelta del Manager AI (CR-057): aspetta il triage; un nuovo giro parte solo per i rilievi scelti «eseguire»"]
    if not any(sc[(rel, i)].get("scelta") == "eseguire" for i in ril):
        return [f"{wp}: nessun rilievo di {rel} è scelto «eseguire»: nessun nuovo giro di correzione (CR-057, D-057-2)"]
    return []


def scrivi_rimandati(root, st=None):
    """Riscrive `eiraman/rimandati.md` dai soli eventi di triage (D-057-3): i rilievi la cui ultima scelta è «rimandare». Testo per il Manager umano, in linguaggio di business."""
    st = st or Stato(root)
    righe = []
    for (rap, ril), e in scelte_triage(st).items():
        if e.get("scelta") != "rimandare": continue
        _, _, testo = rilievi_rapporto(root, rap).get(ril, (None, None, ril))
        et = PAROLE_GRAVITA.get(e.get("gravita"), "")
        righe.append(f"- **{testo}**" + (f" ({et})" if et else "") + f". Rimandato perché: {e.get('motivo')}." + (f" Costo stimato: {e['stima']}." if e.get("stima") else "")
                     + (f" Per la versione: {e['per']}." if e.get("per") else ""))
    corpo = "\n".join(righe) if righe else "Nessun rilievo rimandato."
    testo = ("# Rilievi rimandati alla versione successiva\n\nSono i punti emersi dalle verifiche che non impediscono di vedere il prodotto e che si affrontano nella versione successiva. "
             f"Ognuno dice perché è stato rimandato.\n\nAggiornato il {ora()[:10]}.\n\n{corpo}\n")
    with open(os.path.join(root, RIMANDATI), "w", encoding="utf-8") as f: f.write(testo)
    return len(righe)


def triage_per_stato(st):
    """Per `agenti.triage` di stato.json: rapporti con rilievi senza scelta e rilievi rimandati."""
    sc = scelte_triage(st)
    senza, rap_tutti = [], []
    d = os.path.join(st.root, DIR_RAPPORTI)
    if os.path.isdir(d):
        for f in sorted(os.listdir(d)):
            rel = f"{DIR_RAPPORTI}/{f}"
            if not f.endswith(".md") or not os.path.isfile(os.path.join(st.root, rel)): continue
            rap_tutti.append(rel)
            senza += [f"{rel}#{i}" for i in rilievi_rapporto(st.root, rel) if (rel, i) not in sc]
    return {"rapporti": rap_tutti, "senza_scelta": senza, "rimandati": sum(1 for e in sc.values() if e.get("scelta") == "rimandare")}


def triage_rilievo(root, campi):
    """Controlli di `triage_rilievo` (solo il Manager AI; CR-057): completa `campi`; ritorna la `fonte`."""
    try: campi["verificata"] = verifica_manager(root)
    except SystemExit as ex: sys.exit("triage_rilievo: " + str(ex) + ". Il triage dei rilievi lo scrive il Manager AI (CR-057)")
    st = Stato(root)
    uso = ("triage_rilievo: serve rapporto=<eiraman/rapporti/<pacchetto>-<giro>.md> rilievo=<id> scelta=<" + "|".join(SCELTE_TRIAGE) + "> legge=<1-4> tocca=<" + "|".join(TOCCA) +
           "> motivo=\"…\" [gravita=<" + "|".join(GRAVITA) + ">, solo per riclassificare] [stima=\"…\"] [per=<versione>]")
    rap = str(campi.get("rapporto") or "").replace(os.sep, "/")
    if not (rap.startswith(DIR_RAPPORTI + "/") and ".." not in rap.split("/") and os.path.isfile(os.path.join(root, rap))): sys.exit(uso + f"\nil rapporto sta in {DIR_RAPPORTI}/ ed esiste")
    wp = next((p["id"] for p in st.pk if re.fullmatch(re.escape(str(p["id"])) + r"-g?\d+\.md", os.path.basename(rap))), None)
    if wp is None: sys.exit(f"triage_rilievo: il nome del rapporto non è `<id di un pacchetto di stato.json>-<giro>.md`, con il giro un numero: {os.path.basename(rap)}")
    ril = rilievi_rapporto(root, rap)
    rid = str(campi.get("rilievo") or "")
    if rid not in ril: sys.exit(uso + f"\n«{rid}» non è un rilievo di {rap}: " + (", ".join(ril) or "il rapporto non ha rilievi nella forma `- <id> | gravità | classe del difetto | testo`"))
    if campi.get("scelta") not in SCELTE_TRIAGE: sys.exit(uso + "\nscelta: " + ", ".join(SCELTE_TRIAGE))
    if not re.fullmatch(r"[1-4]", str(campi.get("legge") or "")): sys.exit(uso + "\nlegge: la legge del Manager AI che applichi (1-4)")
    if campi.get("tocca") not in TOCCA: sys.exit(uso + "\ntocca: «nessuno», oppure ciò che il rilievo cambia: " + ", ".join(TOCCA[1:]))
    mot = str(campi.get("motivo") or "").strip()
    if not mot or len(mot) > 300 or re.search(r"[\n!]", mot): sys.exit(uso + "\nmotivo: una o due frasi, al massimo 300 caratteri")
    g_rap = ril[rid][0]
    g = str(campi.get("gravita") or g_rap).lower()
    if g not in GRAVITA: sys.exit(uso + "\ngravita: " + ", ".join(GRAVITA))
    if g != g_rap: campi["gravita_rapporto"] = g_rap      # il Manager AI riclassifica: resta traccia della classe data dal rapporto
    campi["gravita"] = g
    if campi["tocca"] != "nessuno" and campi["scelta"] != "umano":
        sys.exit(f"triage_rilievo: un rilievo che cambia {campi['tocca']} va al Manager umano: con tocca={campi['tocca']} l'unica scelta è scelta=umano (Guida §4, casi 7 e 8 del profilo del Manager AI)")
    if g == "bloccante" and campi["scelta"] in ("rimandare", "ignorare"):
        sys.exit("triage_rilievo: un rilievo bloccante si esegue o va al Manager umano; se non lo confermi come tale riclassificalo con gravita=mandatorio|facoltativo e il motivo")
    if g == "mandatorio" and campi["scelta"] in ("rimandare", "umano") and not str(campi.get("stima") or "").strip():
        sys.exit("triage_rilievo: un mandatorio che rimandi o porti al Manager umano porta la stima del costo (spesa, contesto, tempo della persona): stima=\"…\" (D-057-5)")
    campi["wp"] = wp
    return "manager-ai"



def giri_base(st):
    """(valore, errore): `limiti.giri_correzione` di stato.json deve essere un intero >= 0; altrimenti vale il default e l'errore dice che cosa correggere."""
    v = (st.s.get("limiti") or {}).get("giri_correzione", GIRI_CORREZIONE)
    if isinstance(v, bool) or not (isinstance(v, int) or (isinstance(v, str) and v.strip().isdigit())) or int(v) < 0:
        return GIRI_CORREZIONE, f"limiti.giri_correzione in stato.json non è un intero >= 0 («{v}»): correggilo (default {GIRI_CORREZIONE})"
    return int(v), None


def criteri_riregistrabili(st, wp, c=None):
    """Dopo l'ultima registrazione dei criteri c'è una `decisione_manager_ai` su una scelta aperta di questo pacchetto che riguarda i criteri (`punto=criteri`, oppure
    `allegato` = il file dei criteri `c`): l'impronta si registra di nuovo (regola 6). Una decisione su un altro punto (per esempio `giri_correzione`) non li fissa di nuovo, né una decisione che non approva la modifica: serve `criteri=approvati` nella decisione."""
    idx = max((i for i, e in enumerate(st.reg) if e.get("evento") == "criteri_fissati" and e.get("wp") == wp), default=-1)
    ids = {x.get("id") for x in st.reg if x.get("evento") == "scelta_aperta" and x.get("wp") == wp
           and (x.get("punto") == "criteri" or (c and str(x.get("allegato") or "") == c))}
    return any(e.get("evento") == EVENTO_MANAGER_AI and e.get("id") in ids and j > idx and str(e.get("criteri") or "").lower() == "approvati" for j, e in enumerate(st.reg))


def criteri_da_registrare(st, pkg):
    """L'evento `criteri_fissati` da scrivere, se serve: al primo ordine di costruzione, o dopo una decisione del Manager AI sul pacchetto se i criteri sono cambiati. Altrimenti None."""
    c, wp = pkg.get("criteri"), pkg["id"]
    if not c: return None
    imp = impronta_file(st.root, c)
    fis = [x for x in st.ev("criteri_fissati") if x.get("wp") == wp]
    if not fis or (fis[-1].get("impronta") != imp and criteri_riregistrabili(st, wp, c)): return {"wp": wp, "file": c, "impronta": imp}
    return None


def controlli_pacchetto(st, pkg, ruolo, prompt=None):
    """Controlli di CR-047 su un ordine a un ruolo di costruzione, comuni a `--ordine` e all'hook (`registra_agente.py`): dichiarazione `dipende` (regola 2), criteri di
    revisione fissati e portati in `IN` (regola 6), giri di correzione (regola 7), prova di isolamento di una prova di costruzione (regola 8), campo TGT negli ordini
    di revisione (regola 10). `prompt` è l'ordine già scritto (solo l'hook lo passa). Ritorna la lista degli errori, ciascuno con ciò che il Coordinatore AI deve aggiungere."""
    r, wp, err = st.root, pkg["id"], []
    if esecutore(r, ruolo):
        if "dipende" not in pkg:
            err.append(f"{wp}: manca `dipende` (regola 2): `python3 tools/passo.py --pacchetto {wp} fase=costruzione dipende=<id,id…|nessuna> file=<percorsi|nessuno>`")
        c = pkg.get("criteri")
        if not c:
            err.append(f"{wp}: mancano i criteri di revisione fissati prima della costruzione (regola 6): scrivili in eiraman/criteri/{wp}.md (sezioni «Che cosa si guarda», «Passa o non passa», «Esempi») "
                       f"e registrali con `python3 tools/passo.py --pacchetto {wp} fase=costruzione criteri=eiraman/criteri/{wp}.md`")
        else:
            e = criteri_errori(r, c); err += e
            if not e:
                fis = [x for x in st.ev("criteri_fissati") if x.get("wp") == wp]
                if fis and fis[-1].get("impronta") != impronta_file(r, c) and not criteri_riregistrabili(st, wp, c):
                    err.append(f"{wp}: i criteri di revisione {c} sono cambiati dopo l'inizio della costruzione (impronta diversa): sono fissati prima; una modifica è una modifica di scopo, per il Manager AI. "
                               f"Apri la scelta: `python3 tools/passo.py --scelta \"<perché cambiano i criteri>\" <file del messaggio> punto=criteri wp={wp} allegato={c} alternative=\"A: …| B: …\" stima=\"<stima>\"`; se il Manager AI approva, la sua decisione porta `criteri=approvati` (`--evento decisione_manager_ai id=<S-…> scelta=\"…\" legge=<N> criteri=approvati`) e l'impronta si registra di nuovo; se non approva, o non porta `criteri=approvati`, ripristina il file dei criteri come era alla registrazione")
                if prompt is not None and c not in [x.strip() for x in next((l[4:] for l in prompt.splitlines() if l.startswith("IN: ")), "").split(";")]: err.append(f"l'ordine non porta i criteri di revisione: aggiungi {c} in IN (regola 6)")
        if pkg.get("prova"): err += isolamento_errori(r, wp)
        err += mappa_componenti(r)[1] + impatti_voci(r, wp, contro_mappa=True)[2]      # CR-058, D-058-1 e D-058-3: la mappa delle dipendenze e l'elenco degli impatti vanno nell'ordine di chi costruisce
        if prompt is not None:
            ing_ = [x.strip() for x in next((l[4:] for l in prompt.splitlines() if l.startswith("IN: ")), "").split(";")]
            for f_ in (MAPPA_DIPENDENZE, impatti_file(wp)):
                if f_ not in ing_: err.append(f"l'ordine non porta {f_}: aggiungilo in IN (CR-058, D-058-3)")
        err += triage_errori(st, wp)      # CR-057, D-057-2: dopo un rapporto di revisione un nuovo giro parte solo per i rilievi scelti «eseguire»
        for q, sv in conflitti_file(st, pkg):      # CR-054, D-054-1: due agenti non scrivono mai sugli stessi file
            err.append(f"{wp}: i file si sovrappongono a quelli di {q}, in corso ({'; '.join(sv[:3])}): due agenti non scrivono mai sugli stessi file (CR-054, D-054-1). "
                       f"Avvia {wp} dopo la consegna di {q}, oppure correggi `file=` di uno dei due con `python3 tools/passo.py --pacchetto <id> fase=costruzione file=<percorsi|nessuno>`")
        cl = approccio_dovuto(st, wp)
        if cl:      # CR-054, D-054-3: secondo rifiuto sulla stessa classe, l'esecutore cambia approccio
            err.append(f"{wp}: secondo rifiuto sulla stessa classe di difetto «{cl}»: l'esecutore cambia approccio, non aggiunge un'altra toppa (CR-054, D-054-3). "
                       f"Registra il nuovo approccio: `python3 tools/passo.py --evento approccio_cambiato wp={wp} classe=\"{cl}\" approccio=\"<il nuovo approccio, una frase>\"`")
        _, eg = giri_base(st)
        if eg: err.append(eg)
        if any(x.get("punto") == "giri_correzione" and x.get("wp") == wp for x in st.scelte_aperte()):
            err.append(f"{wp}: giri di correzione esauriti, scelta aperta per il Manager AI (`punto=giri_correzione`): nessun ordine all'esecutore finché non decide (regola 7)")
    elif verificatore_costruzione(ruolo) and prompt is not None:
        riga = next((l for l in prompt.splitlines() if l.startswith("TGT: ")), None)
        if riga is None:
            err.append("l'ordine di revisione non ha il campo TGT (regola 10): `TGT: object <che cosa si rivede> ; claim <che cosa si verifica> ; against <file di riferimento>` "
                       "(con `passo.py --ordine … --oggetto … --affermazione … --contro …`)")
        else:
            m = re.search(r";\s*against\s+(\S+)\s*$", riga)
            if not (m and os.path.isfile(os.path.join(r, m.group(1)))): err.append("TGT: il file dopo `against` non esiste (regola 10)")
        err += completezza_errori(r, pkg["id"]) + proposta_errori(r, pkg["id"])      # CR-058 (M6, N3): senza la verifica di completezza registrata l'ordine al verificatore è rifiutato
    return err


def cita_lezioni(root, voci, indice=True):
    """La prima voce di `IN` che porta a `LEZIONI.md`: il file stesso, una cartella che lo contiene, o un file indice (`…-ingressi-…`) che lo elenca. Percorsi risolti
    (realpath, senza distinzione di maiuscole) (CR-047, regola 5). L'ordine non lo consegna; nessun hook limita le letture."""
    lez = os.path.realpath(os.path.join(root, LEZIONI)).casefold()
    for v in voci:
        v = str(v).strip().strip("`")
        if not v: continue
        n = os.path.realpath(os.path.join(root, v)).casefold().rstrip(os.sep)
        if n == lez or lez.startswith(n + os.sep): return v
        if indice and "-ingressi-" in os.path.basename(v) and os.path.isfile(os.path.join(root, v)):
            try: righe = [l[2:].strip() for l in open(os.path.join(root, v), encoding="utf-8", errors="replace") if l.startswith("- ")]
            except OSError: righe = []
            x = cita_lezioni(root, righe, False)
            if x: return f"{v} → {x}"
    return None


ABBREVIAZIONI = re.compile(r"\b(?:e\.g|i\.e|es|ecc|etc|vs|cfr|ad es)\.", re.I)
ETICHETTA_CASO = re.compile(r"^\W*(?:[-*]\s*)?cas(?:e|o)\s*(?:#?\d+\s*)?[:.)-]?\s*", re.I)


def token_causa(s):
    return {t for t in re.findall(r"\w+", s.lower()) if len(t) >= 3}


def causa_errori(root, causa, reg):
    """La causa di un rifiuto (regola 6) è una frase: l'esecutore riceve la causa, non l'elenco dei casi né il file di regressione. «case»/«caso» conta solo come etichetta
    («case:», «caso 1», voci numerate), non come parola di una frase; le abbreviazioni (e.g., i.e., es., ecc.) non contano come fine frase. Il confronto con il file di regressione
    va nei due sensi: la causa contiene una sua riga, è contenuta in una riga (tolta l'etichetta), o ne condivide la maggior parte delle parole."""
    c, err = str(causa).strip(), []
    if len(c) > 200: err.append("più di 200 caratteri")
    senza_abbr = ABBREVIAZIONI.sub(lambda m: m.group(0).replace(".", ""), c)
    if ";" in c or "\n" in c or re.search(r"[.!?]\s+\S", senza_abbr): err.append("una sola frase, senza elenchi né «;»")
    if re.search(r"(?:^|[\s,(])cas(?:e|o)\s*(?::|#?\d)|(?:^|\s)\d+[.)]\s", c, re.I): err.append("niente casi di prova (etichette «case:»/«caso 1» o voci numerate)")
    try: testo = open(os.path.join(root, reg), encoding="utf-8", errors="replace").read()
    except OSError: testo = ""
    cn = ETICHETTA_CASO.sub("", c.lower()).strip().rstrip(".")
    tc = token_causa(cn)
    for l in testo.splitlines():
        ln = ETICHETTA_CASO.sub("", l.strip().lower()).strip().rstrip(".")
        if len(ln) < 12: continue
        tl = token_causa(ln)
        if ln in c.lower() or (len(cn) >= 12 and cn in ln) or (len(tc) >= 4 and len(tc & tl) / len(tc) >= 0.6):
            err.append("cita o ricalca il file di regressione (una riga di caso non è una causa)"); break
    if (reg in c or os.path.basename(reg) in c) and not any(e.startswith("cita") for e in err): err.append("cita il file di regressione")
    return err


RISERVATE = ("eiraman/abstract", "eiraman/evidenze", "eiraman/regressione", "eiraman/casi")


def sotto_riservate(root, voce):
    """True se la voce (percorso risolto, senza distinzione di maiuscole) sta dentro una delle cartelle di lavoro dell'esecutore (abstract, evidenze, regressione, casi) (CR-047, D1)."""
    n = os.path.realpath(os.path.join(root, str(voce).strip().strip("`"))).casefold()
    return any(n == b or n.startswith(b + os.sep) for b in (os.path.realpath(os.path.join(root, d)).casefold() for d in RISERVATE))


def cita_abstract(root, voci):
    """La prima voce di `IN` che è un abstract, la cartella `eiraman/abstract/` o una cartella che la contiene: un ruolo sotto hard blinding o independent context
    (`senza_blinding` falso) non riceve gli abstract (CR-047, D1, regola 1)."""
    ab = os.path.realpath(os.path.join(root, DIR_ABSTRACT)).casefold()
    for v in voci:
        v = str(v).strip().strip("`")
        if not v: continue
        n = os.path.realpath(os.path.join(root, v)).casefold().rstrip(os.sep)
        if n == ab or n.startswith(ab + os.sep) or ab.startswith(n + os.sep): return v
    return None


def file_citati(root, rel):
    """I file di prodotto che il campo ART di un abstract cita (primo elemento di ogni voce), se esistono: sono ciò che un ruolo sotto hard blinding o independent
    context riceve della dipendenza (CR-047, D1). Solo file regolari: niente cartelle, né abstract, evidenze del lavoro, file di regressione e casi (percorsi risolti, senza distinzione di maiuscole)."""
    try: m = re.search(r"^ART: (.+)$", open(os.path.join(root, rel), encoding="utf-8").read(), re.M)
    except OSError: return []
    out = []
    for el in (m.group(1).split(" ; ") if m else []):
        w = el.strip().split()
        tok = w[0].strip("`,.") if w else ""
        if tok and ".." not in tok.split("/") and os.path.isfile(os.path.join(root, tok)) and not sotto_riservate(root, tok) and cita_lezioni(root, [tok], False) is None: out.append(tok)
    return out


def dipendenze(st, wp, pkg):
    """(ids, dichiarate): i pacchetti da cui dipende `wp`. Dichiarate con `dipende` (regola 2); per i pacchetti di fase che l'ambiente apre da sé (POC, Design) la
    dipendenza è quella di fase: la POC dalla Scoperta, il Design dalla Scoperta e dalla POC."""
    if pkg is not None and "dipende" in pkg: return [str(x) for x in (pkg.get("dipende") or [])], True
    n = fase_pacchetto(st.root, wp, st.pk) if tipo_id(wp) not in ("revisore", "stallo", "gate") else None      # CR-047: fase registrata, non prefisso dell'id
    if n == 1: return [scoperta_wp(st)[0]], False
    if n == 2:
        poc = st.wp_fase(1)
        return [scoperta_wp(st)[0], poc[0]["id"] if poc else "WP-POC-01"], False
    return [], False


def rifiuti(st, wp):
    return [e for e in st.reg if e.get("evento") == "rifiuto_revisione" and e.get("wp") == wp]


def limite_giri(st, wp=None):
    """Giri di correzione per pacchetto (CR-047, regola 7): `limiti.giri_correzione` di stato.json (dal mandato; default 2), più i giri che il Manager AI concede
    a un pacchetto con `decisione_manager_ai punto=giri_correzione … giri=<n>`."""
    base = giri_base(st)[0]
    extra = 0
    if wp:
        ids = {x.get("id") for x in st.reg if x.get("evento") == "scelta_aperta" and x.get("punto") == "giri_correzione" and x.get("wp") == wp}
        for d in st.reg:
            if d.get("evento") == EVENTO_MANAGER_AI and d.get("punto") == "giri_correzione" and d.get("id") in ids:
                try: extra += max(0, int(d.get("giri") or 0))
                except (TypeError, ValueError): pass
    return base + extra


def regressione_del_pacchetto(st, pkg):
    """I file dell'insieme di regressione della stessa area del pacchetto (regola 7), che il verificatore esegue a ogni revisione."""
    area = pkg.get("area") or pkg["id"]
    fs = [e.get("regressione") for e in st.reg if e.get("evento") == "rifiuto_revisione" and e.get("area") == area and e.get("regressione")]
    return [f for f in dict.fromkeys(fs) if os.path.isfile(os.path.join(st.root, f))]


def controlla_staffing(root, rel):
    """Elenco dei ruoli della costruzione a fine Design (CR-047, regola 11): una riga per ruolo, `- <id>: nel registro` oppure
    `- <id>: mancante; copertura: <profilo vicino <id> con limite … | nuovo profilo … | passo saltato …>`. Lista vuota = valido."""
    p = os.path.join(root, rel)
    if not (os.path.isfile(p) and os.path.getsize(p) > 0): return [f"manca l'elenco dei ruoli della costruzione {rel}"]
    err, n = [], 0
    for r in open(p, encoding="utf-8", errors="replace").read().splitlines():
        m = re.match(r"^\s*[-*]\s+`?([a-z0-9-]+)`?\s*:\s*(nel registro|mancante)\s*(?:[;,.]\s*copertura\s*:\s*(.+))?$", r, re.I)
        if not m: continue
        n += 1
        ruolo, stato, cop = m.group(1), m.group(2).lower(), (m.group(3) or "").strip()
        esiste = trova_profilo(root, ruolo)[0] is not None
        if stato == "nel registro" and not esiste: err.append(f"{rel}: «{ruolo}» è dato nel registro ma il profilo non c'è: scrivi «mancante» e la copertura")
        if stato == "mancante":
            if esiste: err.append(f"{rel}: «{ruolo}» è dato mancante ma il profilo esiste nel registro")
            elif not any(cop.lower().startswith(c) for c in STAFFING_COPERTURE): err.append(f"{rel}: «{ruolo}» mancante senza copertura: `copertura: profilo vicino <id> con limite … | nuovo profilo … | passo saltato …`")
            elif cop.lower().startswith("profilo vicino") and "limite" not in cop.lower(): err.append(f"{rel}: «{ruolo}»: il profilo vicino dichiara il suo limite («con limite …»)")
    if not n: err.append(f"{rel}: nessuna riga `- <id ruolo>: nel registro` o `- <id ruolo>: mancante; copertura: …`")
    return err


def aggiorna_lezioni(root):
    """Registro delle lezioni (CR-047, regola 5): una riga per pacchetto chiuso (o fase superata), `<pacchetto>: <KNW dell'abstract>`, scritta dallo strumento dal campo KNW
    di ogni abstract valido; «none» non fa lezione; un abstract riscritto sostituisce la sua riga. Ritorna True se il file è cambiato."""
    global _ST
    salvo = _ST; st = Stato(root); _ST = salvo
    d = os.path.join(root, DIR_ABSTRACT)
    if not os.path.isdir(d): return False
    chiusi = {p["id"] for p in st.pk if chiuso(p)}
    if file_con_prefisso(root, "revisore", "R1-01"): chiusi.add(scoperta_wp(st)[0])      # fasi superate: Scoperta oltre R1, POC oltre l'avvio del Design, Design oltre R2
    if st.wp_fase(2) or any(fase_pacchetto(root, e.get("wp"), st.pk) == 2 for e in st.runs): chiusi.add((st.wp_fase(1) or [{"id": "WP-POC-01"}])[0]["id"])
    if file_con_prefisso(root, "revisore", "R2"): chiusi.add((st.wp_fase(2) or [{"id": "WP-D-01"}])[0]["id"])
    p = os.path.join(root, LEZIONI)
    try: cur = open(p, encoding="utf-8").read()
    except OSError: cur = ""
    righe = cur.rstrip("\n").split("\n") if cur else []
    cambiato = False
    for wp in sorted(chiusi):
        if abstract_errori(root, wp, st): continue
        k = re.search(r"^KNW: (.+)$", open(os.path.join(root, file_abstract(root, wp)), encoding="utf-8").read(), re.M)
        if not k or re.sub(r"[\W_]+", "", k.group(1).lower()) == "none": continue
        nuova = f"{wp}: {k.group(1).strip()[:300]}"
        i = next((i for i, r_ in enumerate(righe) if r_.startswith(wp + ":")), None)
        if i is None: righe.append(nuova); cambiato = True
        elif righe[i] != nuova: righe[i] = nuova; cambiato = True
    if not cambiato: return False
    if not cur: righe = ["# Lezioni del progetto", "", "Una riga per pacchetto chiuso: che cosa deve sapere chi viene dopo. La scrive lo strumento dal campo KNW dell'abstract; la riceve ogni ruolo tranne quelli sotto hard blinding o independent context (revisori, tester che verificano, giudice K1, Revisore AI, Security Officer, Design Thinking Facilitator, membri del gruppo della Scoperta).", ""] + righe
    with open(p, "w", encoding="utf-8") as fo: fo.write("\n".join(righe) + "\n")
    return True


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
        self.pronte_costr = []  # CR-054: pacchetti di costruzione con un avvio pronto (esecutore o correzione): `analizza` li tratta come avvii pronti (ESEGUI anche con agenti in corso)
        self.auto = []          # azioni di registrazione che `passo.py` esegue da solo (CR-038): scelte aperte, criteri
        self.avvisi = []        # CR-047: ciò che manca ai pacchetti e alle fasi già superate (abstract, dipende, criteri): non ferma il lavoro, dice che cosa aggiungere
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
        if pn: return file_di_fase(self.root, rel, {"3": 0, "6": 1, "7": 2}[str(pn)], self.pk) if str(pn) in ("3", "6", "7") else (str(pn) == "8" and "revisore/R" in rel)      # CR-047: fase registrata, non prefisso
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


def costruzione_pronta(st, aperti, sosp):
    """(pronti, attese, avanza) dei pacchetti di costruzione non chiusi (CR-054, D-054-1 e D-054-2). `pronti`: [(pacchetto, tipo, nota)] che si possono avviare adesso, tutti
    nello stesso turno: mai avviato (tipo «costruzione») o respinto dopo l'ultima esecuzione (tipo «correzione»), dipendenze chiuse, controlli di `--ordine` superati, file
    disgiunti da quelli dei pacchetti in corso e dei pacchetti già scelti. `attese`: [(id, motivo)] che non partono ancora. `avanza`: pacchetti con la candidata consegnata e
    nessuna verifica avviata, per cui il Coordinatore AI avvia insieme tutti i verificatori (D-054-2); non fanno ESEGUI: la revisione è a campione."""
    ids_aperti = {p["id"] for p in aperti}
    in_c = pacchetti_in_corso(st)
    pronti, attese, avanza, scelti = [], [], [], []
    for p in aperti:
        pid = p["id"]
        if pid in sosp or pid in in_c: continue
        mie = [e for e in st.runs if e.get("wp") == pid]
        data_esec = max((str(e.get("data")) for e in mie if esecutore(st.root, e.get("profilo"))), default="")
        rif = rifiuti(st, pid)
        correzione = bool(mie) and bool(rif) and str(rif[-1].get("data")) >= data_esec
        if mie and not correzione:
            if data_esec and not any(verificatore_costruzione(e.get("profilo")) and str(e.get("data")) > data_esec for e in mie): avanza.append(pid)
            continue
        aperte_dip = [d for d in (p.get("dipende") or []) if d in ids_aperti]
        if aperte_dip: attese.append((pid, "dipende da " + ", ".join(aperte_dip) + " (non chiusi)")); continue
        err = controlli_pacchetto(st, p, "developer")
        if err: attese.append((pid, re.sub(r"^" + re.escape(pid) + r":\s*", "", err[0]))); continue
        mio = file_pacchetto(p)
        qq = next(((q, file_sovrapposti(mio, file_pacchetto(q) or [])) for q in scelti if mio and file_sovrapposti(mio, file_pacchetto(q) or [])), None)
        if qq: attese.append((pid, f"file in comune con {qq[0]['id']}, che parte adesso ({'; '.join(qq[1][:2])}): parte dopo la sua consegna")); continue
        pronti.append((p, "correzione" if correzione else "costruzione", "" if mio is not None else "file non dichiarati: sovrapposizioni non controllabili"))
        scelti.append(p)
    return pronti, attese, avanza


def passo(st):
    """Ritorna (n, nome, scheda, mancante, avvii, extra) del primo passo non chiuso; n = 10 quando tutto è chiuso.
    avvii: lista di Avvio, i lavori indipendenti pronti (quelli già in corso li toglie `analizza`)."""
    r = st.root
    st.avvisi = []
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
    ab_s = abstract_errori(r, wp, st)      # CR-047, regola 4: la Scoperta chiude con un abstract; chi ha già superato R1 non si ferma, ma l'avviso dice che cosa aggiungere
    if ab_s and not r1_file:
        return 3, "Scoperta", sc, f"abstract della Scoperta ({DIR_ABSTRACT}/{wp}.md)", \
            [A(FAC, "T11", "handover abstract of the Discovery", wp, giro="abstract", ins=[crit, sint, out(rg[0], rg[1], g_rep), out(JUD, "T01", "giudizio%d" % k)])], \
            ["Abstract della Scoperta mancante o incompleto (regola 4): " + "; ".join(ab_s[:3])]
    if ab_s: st.avvisi.append("Scoperta già oltre R1 senza un abstract valido (regola 4): " + "; ".join(ab_s[:2]))
    if not (r1_file and sum(1 for e in st.runs if e.get("profilo") == "revisore-ai" and e.get("task") == "T11") > 0):
        av = [] if r1_file else [A("revisore-ai", "T11", "R1: end of Discovery", "WP-R1", evento="R1:" + tag)]
        return 4, "Verifica del Revisore AI sulla Scoperta", scheda(r, "revisore-ai.md"), "rapporto eiraman/revisore/R1-%s.md" % tag, av, []
    ok5 = st.approvato("mandato")
    if ok5 is None or (ok5 is False):
        riv = st.rivedi("mandato")
        return 5, "Scheda di ingaggio e mandato", scheda(r, "mandato.md"), \
            "decisione sul mandato (decisione_manager_ai punto=mandato scelta=<approva|rivedi>; il primo mandato lo approva il Manager umano: approva vuole parole=)", [], \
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
    ab_p = abstract_errori(r, wpp, st)      # CR-047, regola 4: la POC chiude con un abstract; se il Design è già avviato resta un avviso
    if ab_p:
        if any(fase_pacchetto(r, e.get("wp"), st.pk) == 2 for e in st.runs) or st.wp_fase(2):      # CR-047: fase registrata, non prefisso
            st.avvisi.append("POC già oltre senza un abstract valido (regola 4): " + "; ".join(ab_p[:2]))
        else:
            return 6, "Prova di fattibilità", scheda(r, "poc.md"), f"abstract della POC ({DIR_ABSTRACT}/{wpp}.md)", \
                [A("analista-funzionale", "T05", "handover abstract of the POC", wpp, giro="abstract", ins=["eiraman/mandato.md", out_p])], \
                ["Abstract della POC mancante o incompleto (regola 4): " + "; ".join(ab_p[:3])]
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
        stf = calc_out("scrum-master-ai", wpd, "T09", "staffing%d" % kd)      # CR-047, regola 11: il Design chiude con l'elenco dei ruoli della costruzione e di quelli che mancano nel registro
        err_s = controlla_staffing(r, stf)
        if err_s:
            return 7, "Design e planning", scheda(r, "design.md"), f"iterazione {kd}: elenco dei ruoli della costruzione ({stf})", \
                [A("scrum-master-ai", "T09", f"iteration {kd}: staffing list: roles the construction needs, those missing from the registry, how each is covered", wpd, giro="staffing%d" % kd, ins=["eiraman/mandato.md"] + outs_d)], \
                ["Elenco dei ruoli della costruzione mancante o incompleto (regola 11): " + "; ".join(err_s[:3])]
        outs_d = outs_d + [stf]
        if regd < kd:
            st.auto.append(dict(punto="iterazione_design", testo=f"Fine iterazione {kd} del Design: Principi, Decisioni con impatto, budget", allegato=outs_d[0], esiti=";".join(outs_d),
                                alternative="integra: un'altra iterazione | chiudi: Design chiuso", stima="un giro della Squad"))
        return 7, "Design e planning", scheda(r, "design.md"), f"decisione del Manager AI a fine iterazione {kd} del Design (integra | chiudi)", [], []
    ab_d = abstract_errori(r, wpd, st)      # CR-047, regola 4: il Design chiude con un abstract (di norma dell'AI Scrum Master); se R2 c'è già resta un avviso
    if ab_d:
        if file_con_prefisso(r, "revisore", "R2"): st.avvisi.append("Design già oltre R2 senza un abstract valido (regola 4): " + "; ".join(ab_d[:2]))
        else:
            return 7, "Design e planning", scheda(r, "design.md"), f"abstract del Design ({DIR_ABSTRACT}/{wpd}.md)", \
                [A("scrum-master-ai", "T08", "handover abstract of the Design", wpd, giro="abstract", ins=["eiraman/mandato.md", calc_out("scrum-master-ai", wpd, "T09", "staffing%d" % kd)] + [calc_out(ru, wpd, ta, "giro%d" % kd) for ru, ta in (("analista-funzionale", "T06"), ("ux-designer", "T02"))])], \
                ["Abstract del Design mancante o incompleto (regola 4): " + "; ".join(ab_d[:3])]
    return passo_costruzione(st)


def passo_costruzione(st):
    """Passi 8 e 9 (costruzione, chiusura della Wave, revisione del ciclo, consegna): stessa uscita di `passo`; separata da CR-054 per provarla da sola."""
    r = st.root
    cos = st.wp_fase(3)
    if not file_con_prefisso(r, "revisore", "R2"):      # il controllo delle fasi 2-7 lo fa il passo stesso: se siamo qui sono chiuse
        return 8, "Costruzione", scheda(r, "costruzione.md"), "rapporto eiraman/revisore/R2-…", [A("revisore-ai", "T02", "R2: before the first construction package", "WP-R2", evento="R2")], []
    gw = [A("security-officer", "T02", f"applicability gate for the Wave {w} (Guide §14: at every Wave; informative mode: by reference)", "WP-G-" + w, giro="wave-" + str(w))
          for w in sorted({str(p.get("wave") or "W1") for p in cos if not chiuso(p)}) if not st.fatto(calc_out("security-officer", "WP-G-" + w, "T02", "wave-" + str(w)))]
    if gw:      # il controllo di sicurezza si ripete a ogni Wave (Guida §14): in informativa basta la registrazione per rimando (`gate_scopo_invariato`)
        return 8, "Controllo di sicurezza della Wave", scheda(r, "gate.md") + ", poi " + ("informativa.md" if st.modalita() == "informativa" else "bloccante.md"), "gate della Wave", gw, []
    ab_err = {p["id"]: abstract_errori(r, p["id"], st) for p in cos}      # CR-047, regola 3: l'abstract ha i campi fissi, non basta che il file esista
    pr_err = {p["id"]: isolamento_errori(r, p["id"]) for p in cos if p.get("prova")}      # regola 8: una prova di costruzione chiude solo con la prova di isolamento registrata
    legacy = lambda p: chiuso(p) and "dipende" not in p and not any(x.get("wp") == p["id"] for x in st.ev("criteri_fissati"))      # chiuso prima del primo evento CR-047: avviso, non riapertura
    legacy58 = lambda p: chiuso(p) and not os.path.isfile(os.path.join(r, impatti_file(p["id"]))) and not os.path.isfile(os.path.join(r, completezza_file(p["id"])))      # chiuso prima di CR-058, senza elenco degli impatti: avviso, non riapertura
    cm_err = {p["id"]: ([] if legacy58(p) else completezza_errori(r, p["id"]) + proposta_errori(r, p["id"])) for p in cos}      # CR-058, D-058-4: un pacchetto si chiude solo con la verifica di completezza e coerenza
    aperti = [p for p in cos if not (chiuso(p) and file_con_prefisso(r, "evidenze", p["id"]) and (legacy(p) or (not ab_err[p["id"]] and not pr_err.get(p["id"]) and not cm_err[p["id"]])))]
    for p in cos:      # CR-057 (M4): un rapporto con rilievi che il Manager AI non ha ancora smistato si vede nel passo
        rp_ = rapporti_del_pacchetto(r, p["id"])
        if rp_:
            sen_ = [i for i in rilievi_rapporto(r, rp_[-1]) if (rp_[-1], i) not in scelte_triage(st)]
            if sen_: st.avvisi.insert(0, f"IN ATTESA DEL TRIAGE del Manager AI: {rp_[-1]}, rilievi senza scelta: {', '.join(sen_[:6])}. L'esecutore di {p['id']} non riparte finché non sono smistati (CR-057)")
    if any(not chiuso(p) for p in cos) and mappa_componenti(r)[1]: st.avvisi.append("manca la mappa delle dipendenze (CR-058, D-058-1): " + mappa_componenti(r)[1][0][:200])
    for p in cos:
        if legacy58(p): st.avvisi.append(f"{p['id']}: chiuso prima di CR-058 senza elenco degli impatti né verifica di completezza: resta chiuso")
    for p in cos:
        if legacy(p) and (ab_err[p["id"]] or pr_err.get(p["id"])):
            st.avvisi.append(f"{p['id']}: chiuso prima di CR-047 senza " + ("abstract valido" if ab_err[p["id"]] else "prova di isolamento") + " (regole 3 e 8): resta chiuso; " + (ab_err[p["id"]] or pr_err[p["id"]])[0][:110])
    for p in cos:      # pacchetti da aggiornare per CR-047: dicono che cosa aggiungere, non bloccano ciò che è già chiuso
        if not chiuso(p) and "dipende" not in p: st.avvisi.append(f"{p['id']}: manca `dipende` (regola 2): `python3 tools/passo.py --pacchetto {p['id']} fase=costruzione dipende=<id,id…|nessuna> file=<percorsi|nessuno>`")
        if not chiuso(p) and file_pacchetto(p) is None: st.avvisi.append(f"{p['id']}: file non dichiarati (CR-054): `--pacchetto {p['id']} fase=costruzione file=<percorsi|nessuno>`; senza, la sovrapposizione con altri pacchetti non si controlla")
        if not chiuso(p) and not p.get("criteri"): st.avvisi.append(f"{p['id']}: mancano i criteri di revisione (regola 6): `--pacchetto {p['id']} fase=costruzione criteri=eiraman/criteri/{p['id']}.md`")
    sosp = {x.get("wp") for x in st.scelte_aperte() if x.get("wp")}
    st.lavoro_libero = any(p["id"] not in sosp for p in aperti)     # un pacchetto sospeso da una scelta aperta non ferma gli altri (CR-036)
    if not cos or aperti:
        ex = []
        for p in aperti[:6]:
            n = sum(1 for e in st.runs if e.get("wp") == p["id"])
            ex.append(f"{p['id']}: esecuzioni {n}, ricevuta {'sì' if file_con_prefisso(r, 'evidenze', p['id']) else 'no'}, "
                      f"abstract {'sì' if not ab_err[p['id']] else 'no: ' + ab_err[p['id']][0][:110]}"
                      + (f", prova di isolamento: {pr_err[p['id']][0][:90]}" if pr_err.get(p["id"]) else "")
                      + (f", completezza: {cm_err[p['id']][0][:110]}" if cm_err.get(p["id"]) else "") + f", stato {p.get('tecnico') or '?'}"
                      + (", sospeso: scelta aperta per il Manager AI" if p["id"] in sosp else ""))
        if not cos: ex.append("Nessun pacchetto di costruzione in stato.json: aprilo con `python3 tools/passo.py --pacchetto <id> fase=costruzione dipende=<id,id…|nessuna> file=<percorsi|nessuno> titolo=\"…\"` (poi `wave=W1` se serve).")
        pronti, attese, avanza = costruzione_pronta(st, [p for p in aperti], sosp)      # CR-054, D-054-1: i pacchetti pronti partono tutti nello stesso turno
        _, _, frac_t = st.budget()
        if (frac_t is not None and frac_t >= 1) or any(str(d.get("passo")) == "8" for d in st.posticipate()):
            pronti, attese, avanza = [], [], []      # tetto raggiunto (Guida §8, «Wave»: nessun avvio) o azione del passo posticipata dal Manager AI (deroga `posticipa`): niente elenco e niente invito
        st.pronte_costr = [p["id"] for p, _, _ in pronti]
        pre = []
        for d in st.posticipate():      # una deroga `posticipa` su un ruolo o un task (senza `passo`) non toglie l'elenco: avvisa quale avvio non va fatto
            if not d.get("passo") and (d.get("ruolo") or d.get("task")) and pronti:
                pre.append(f"Deroga {d.get('id')} (posticipa) attiva su " + ", ".join(f"{k} {d[k]}" for k in ("ruolo", "task") if d.get(k)) + ": non avviare quel ruolo o task finché dura")
        if pronti:
            pre.append(f"PACCHETTI PRONTI ({len(pronti)}): avviali TUTTI in questo turno, con più chiamate Agent in un solo messaggio (Guida §8, «Parallelism»; capacità e tetto permettendo):")
            for p, tipo, nota in pronti[:4]:
                pre.append(f"  {p['id']} · {tipo}" + ("" if file_pacchetto(p) is None else " · file " + (', '.join(file_pacchetto(p)) or 'nessuno')) + (f" · {nota}" if nota else "") + f" → python3 tools/passo.py --ordine <esecutore> {p['id']}")
            if len(pronti) > 4: pre.append(f"  … e altri {len(pronti) - 4}")
        for i, m in attese[:4]: pre.append(f"Non pronto {i}: {m}")      # mai tagliato: contiene il comando da eseguire
        if len(attese) > 4: pre.append(f"… e altri {len(attese) - 4} pacchetti non pronti (stato dei pacchetti sotto)")
        if avanza: pre.append("Candidata consegnata, nessuna verifica avviata: " + ", ".join(avanza[:4]) + " → avvia insieme tutti i verificatori e i tester di ciascuna candidata, ognuno nel suo contesto; i rilievi tornano all'esecutore in UN solo giro (revisione.md)")
        ex = pre + ex[:6]
        return 8, "Costruzione, i pacchetti pronti in parallelo", scheda(r, "costruzione.md") + ", " + scheda(r, "revisione.md"), \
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
    if stop: avvii = []; st.pronte_costr = []                            # tetto raggiunto: nessun avvio (Guida §8, «Wave»), nemmeno dei pacchetti di costruzione pronti
    ap = st.aperte_valide(n)
    sv = st.scelte_valide(n)
    if n == 10: esito = "FINE"
    elif stop:
        tt = [x for x in st.scelte_aperte() if x.get("punto") == "tetto"]
        esito = ("ATTESA decisione del Manager AI sul tetto: " + ", ".join(str(x.get("id")) for x in tt) if tt else
                 "ESEGUI: tetto raggiunto, nessun avvio: registra la scelta `--scelta … punto=tetto` (alternative, stima) per il Manager AI; il turno non finisce prima")
    elif avvii or st.pronte_costr: esito = "ESEGUI"          # lavoro indipendente pronto: una domanda aperta non lo ferma (Guida §5); CR-054: né un agente in corso
    elif st.in_corso: esito = "ATTESA consegna di: " + ", ".join(sorted({str(e.get("profilo")) for e in st.in_corso}))
    elif triage_pendenti(st): esito = "ATTESA triage del Manager AI su: " + "; ".join(f"{r} ({', '.join(i[:4])})" for r, i in triage_pendenti(st)[:3])      # CR-057: nessun altro lavoro pronto, il turno può chiudersi
    elif ap: esito = "ATTESA risposta del Manager a: " + "; ".join(str(d.get("id") or d.get("testo") or "?")[:40] for d in ap[:3])
    elif sv and not st.lavoro_libero: esito = "ATTESA decisione del Manager AI su: " + "; ".join(f"{x.get('id')} {x.get('punto')}" for x in sv[:3])
    elif diff or any(str(d.get("passo")) == str(n) for d in pos): esito = "ATTESA ripresa di un'azione posticipata dal Manager AI: " + "; ".join(str(d.get("id")) for d in pos[:3])
    else: esito = "ESEGUI"
    return dict(n=n, nome=nome, scheda=sch, manca=manca, avvii=avvii, extra=extra, esito=esito, st=st, rs=rs and bool(avvii), rinviate=st.rinviate(),
                tetto=tetto, speso=speso, frac=frac, avvisi=list(st.avvisi))


def comando_ordine(a):
    return f"python3 tools/passo.py --ordine {a.ruolo} {a.wp} {a.task}" + (f" --giro {a.giro}" if a.giro else "") + (f" --evento {a.evento}" if a.evento else "")


def stampa(root):
    try:      # CR-055: la parte STATO della memoria di lavoro si rigenera a ogni passo (economico, idempotente); non deve mai fermare il passo
        import memoria
        if os.path.isdir(os.path.join(root, "eiraman")): memoria.scrivi_tutte(root)
    except Exception as ex:
        sys.stderr.write(f"memoria di lavoro non aggiornata ({ex.__class__.__name__})\n")
    if os.path.isdir(os.path.join(root, "eiraman")) and not os.path.isfile(os.path.join(os.path.dirname(os.path.abspath(__file__)), "memoria.py")):
        sys.stderr.write("ATTENZIONE: manca tools/memoria.py (CR-055): la sessione non riavrà la sua memoria di lavoro dopo un riassunto e `--nota` non funziona. Copia memoria.py in tools/ (AVVIO.md, elenco degli strumenti)\n")
    auto = esegui_auto(root) if os.path.isdir(os.path.join(root, "eiraman")) else []
    a = analizza(root); st = a["st"]; o = list(auto)
    for x in st.scelte_aperte():      # il Wire `decision` si ripete finché il file del messaggio manca (altrimenti la scelta non dà ATTESA e il turno stalla)
        m = x.get("messaggio")
        if m and not os.path.isfile(os.path.join(root, m)):
            o.append(f"Scelta {x.get('id')} ({x.get('punto')}): scrivi il Wire `decision` al Manager AI in {m} (REF: la sintesi e gli esiti).")
    if st.contesto() > st.soglia_contesto():
        o.append(f"Contesto lungo ({st.contesto()} token, soglia {st.soglia_contesto()}): salva ora con `python3 tools/passo.py --nota \"<testo>\"` ciò che i registri non tengono (impegni, motivo di una scelta, che cosa controllare dopo); la sessione verrà riassunta e proseguirà, senza riavvio (CR-055)")
    if a["frac"] is not None and a["frac"] >= 0.8:
        o.append(f"Budget: speso {a['speso']:.2f} su {a['tetto']:.2f} ({a['frac'] * 100:.0f}%)" +
                 (": tetto raggiunto, nessun avvio: segnalalo al Manager AI con `--scelta … punto=tetto`" if a["frac"] >= 1 else ": oltre l'80%, scrivilo nel prossimo messaggio (RES), senza chiedere nulla"))
    o.append(f"PASSO {a['n']} · {a['nome']}" + (f" · scheda: {a['scheda']}" if a["scheda"] else ""))
    s = st.stalli(a["n"])
    if s: o.append(f"Stalli su questo passo: {s}")
    if a["manca"]: o.append("Punto di controllo mancante: " + a["manca"])
    if a["avvii"]:
        o.append(f"Avvii pronti ({len(a['avvii'])}, indipendenti fra loro): avviali TUTTI in questo turno, con più chiamate Agent in un solo messaggio (CR-054):")
        for i, av in enumerate(a["avvii"][:12], 1):
            prof, _ = trova_profilo(root, av.ruolo)
            liv, mod, eff = modello_del_ruolo(root, prof) if prof else ("?", None, None)
            if av.modello: liv, mod, eff = "giudice", av.modello, None
            o.append(f"  {i}. {av.ruolo} {av.task} · {av.desc} · {liv} {mod or 'modello da Do'}{('/' + eff) if eff else ''}")
            o.append(f"     {comando_ordine(av)}")
        if len(a["avvii"]) > 12: o.append(f"  … e altri {len(a['avvii']) - 12}")
    o += a["extra"][:18]
    o += [f"Da completare: {x}" for x in a["avvisi"][:6]] + ([f"… e altri {len(a['avvisi']) - 6} avvisi (stato.json, agenti.avvisi_pacchetti)"] if len(a["avvisi"]) > 6 else [])      # CR-047: tutti gli avvisi, o quanti restano nascosti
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


def ordine(root, ruolo, wp, task=None, extra_in=(), evento=None, giro=None, tgt=None):
    import valida_wire as VW
    for nome_, v_ in (("ruolo", ruolo), ("work-package", wp), ("task", task), ("--giro", giro)):      # finiscono nel nome di un file: niente `/`, `..` né spazi
        if v_ is not None and not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", str(v_)): sys.exit(f"{nome_} «{v_}» non è ammesso: lettere, cifre, `.`, `_` e `-`, senza `/` né spazi")
    st = Stato(root)
    _, _, frac_ = st.budget()
    if frac_ is not None and frac_ >= 1 and not (evento or "").startswith("RS"):      # come l'hook: tetto raggiunto, nessun avvio in nessun passo (CR-036)
        t_, sp_, _ = st.budget()
        sys.exit(f"ordine non pronto: tetto di spesa raggiunto ({sp_:.2f} su {t_:.2f}): nessun avvio, in nessun passo (Guida §8, «Wave»). Registra `python3 tools/passo.py --scelta … punto=tetto` per il Manager AI")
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
    ab_giro = (giro == "abstract")      # CR-047, regole 3 e 4: l'ordine dell'abstract di consegna
    if re.search(r"developer", ruolo) and not ab_giro:      # lo sviluppatore riceve il backlog e ciò che manca (D41 esteso): il secondo giro non rifà ciò che c'è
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
    if ruolo == "tester-funzionale" and not ab_giro:      # i criteri di accettazione del backlog sono i test del tester (CR-040, D41)
        des = st.wp_fase(2); wpd = des[0]["id"] if des else "WP-D-01"
        bl = calc_out("analista-funzionale", wpd, "T06", "giro%d" % st.iterazione("design")[0])
        if os.path.isfile(os.path.join(root, bl)): ins.append(bl)
    # ---- CR-047: abstract delle dipendenze, lezioni, criteri di revisione, isolamento, TGT di revisione ----
    crit = f"deliverable of task {task} complete, evidence in the first OUT path"
    tgt_riga, fissi, criteri_nuovi = None, [], None
    pulisci = lambda s: re.sub(r"\s+", " ", re.sub(r"[;!~^✓✗∅]", ",", str(s))).strip()
    da_evento = bool(ev and ev[0] in EVENTO_REVISORE)
    pkg = next((x for x in st.pk if x["id"] == wp), None)
    e_ = None if da_evento else fase_ordine_errore(st, ruolo, wp)      # CR-047: lo stesso test dell'hook, sulla fase registrata in stato.json (mai un prefisso dell'id)
    if e_: sys.exit("ordine non pronto: " + e_)
    pc = pacchetto_costruzione(st, wp)      # pacchetto registrato con fase di costruzione: regole 2, 6, 7, 8 e 10, come nell'hook
    costr = pc is not None and not ab_giro and not da_evento
    if ab_giro:
        ab = carica_wire(root).get("abstract")
        if not ab: sys.exit("il dialetto in uso (wire.json) non ha il modulo `abstract`: aggiorna _dialetto/ alla versione 0.6.0 o successiva")
        obj = "write the handover abstract of the work package"
        must = (f"write OUT as a Wire message ; first line `@coordinator {ruolo} #{wp} T:abstract W0.2` ; then one line per field, in this order, each once, none empty: "
                + " ; ".join(f"{k} {ab['significato'][k]}" for k in ab["campi"]) + " ; write none if a field has nothing")
        if md: must += f" ; classification mode: {md}"
    if not ab_giro and not da_evento:
        if pc is not None and "dipende" not in pc:
            sys.exit(f"ordine non pronto (regola 2): {wp} non dichiara `dipende`: `python3 tools/passo.py --pacchetto {wp} fase=costruzione dipende=<id,id…|nessuna> file=<percorsi|nessuno>`")
        dip, dichiarate = dipendenze(st, wp, pkg)
        manca = []
        for d in dip:      # regola 1: l'abstract di ogni pacchetto da cui dipende il nuovo pacchetto entra in IN da solo
            e_, f_ = abstract_errori(root, d), file_abstract(root, d)
            if f_ and not e_: ins += [f_] if senza_blinding(root, ruolo, wp, st.pk) else file_citati(root, f_)      # regola 1: chi non è sotto hard blinding o independent context riceve l'abstract; gli altri solo i file di prodotto citati in ART
            elif dichiarate: manca.append(f"{d}: {e_[0]}")
        if manca: sys.exit("ordine non pronto (regola 1): la dipendenza non ha un abstract valido: " + " ; ".join(manca))
    if ab_giro: outs = [out]      # l'ordine dell'abstract scrive solo l'abstract del pacchetto (regole 3 e 4)
    if costr and esecutore(root, ruolo):
        pkg = pc
        e_ = controlli_pacchetto(st, pkg, ruolo)
        if e_: sys.exit("ordine non pronto: " + " ; ".join(e_))
        c_ = pkg["criteri"]; fissi.append(c_); ins.append(c_)
        crit += f" ; meet the review criteria in {c_}"
        never += f" ; do not read or ask for the reviewer test set ; do not read {DIR_REGRESSIONE}/ or {DIR_CASI}/"
        criteri_nuovi = criteri_da_registrare(st, pkg)
        if pkg.get("prova"): ins.append(isolamento_file(wp))
        ins += [MAPPA_DIPENDENZE, impatti_file(wp)]      # CR-058, D-058-2 e D-058-3: la mappa e l'elenco degli impatti entrano nell'ordine
        outs.append(proposta_file(wp))      # l'esecutore non scrive la mappa (due pacchetti in parallelo la scriverebbero insieme): propone le modifiche qui, il Coordinatore AI le unisce alla chiusura
        must += f" ; treat every item of the impact list in IN ; write the changes to the dependency map in {proposta_file(wp)} in the map line format, or `nessuna modifica`, never in {MAPPA_DIPENDENZE} ; leave no reference to the old form"
        ex_ = estratto_eseguire(st, wp)      # CR-057/B2: l'esecutore riceve i soli rilievi scelti «eseguire», come cause
        if ex_: ins.append(ex_); crit += f" ; fix the findings listed in {ex_}"
        rif = rifiuti(st, wp)
        if rif: crit += " ; fix the cause of the last rejection: " + pulisci(rif[-1].get("causa"))[:150]      # l'esecutore riceve la causa, non l'elenco dei casi (regola 6)
        if rif and rif[-1].get("classe"): crit += " ; fix the whole defect class, not one case: " + pulisci(rif[-1]["classe"])[:80]      # CR-054, D-054-3
        ap_ = approccio_registrato(st, wp)
        if ap_: crit += " ; change approach, do not patch again: " + pulisci(ap_)[:200]      # CR-054, D-054-3: secondo rifiuto sulla stessa classe
    if not ab_giro and not da_evento and senza_blinding(root, ruolo, wp, st.pk) and os.path.isfile(os.path.join(root, LEZIONI)) and os.path.getsize(os.path.join(root, LEZIONI)) > 0:
        ins.append(LEZIONI); crit += f" ; apply the lessons in {LEZIONI}"      # regola 5: a ogni ruolo che non è sotto hard blinding o independent context
    if verificatore_costruzione(ruolo) and costr:
        pkg = pc
        tg = tgt or {}
        falt = [k for k in ("oggetto", "affermazione", "contro") if not tg.get(k)]
        if falt: sys.exit("ordine di revisione non valido (regola 10): mancano " + ", ".join("--" + k for k in falt) + " (che cosa si rivede, che cosa si verifica, contro quale file si verifica)")
        if not os.path.isfile(os.path.join(root, tg["contro"])): sys.exit(f"--contro: il file {tg['contro']} non esiste")
        tgt_riga = f"TGT: object {pulisci(tg['oggetto'])} ; claim {pulisci(tg['affermazione'])} ; against {pulisci(tg['contro'])}"
        if pkg.get("criteri") and os.path.isfile(os.path.join(root, pkg["criteri"])): ins.append(pkg["criteri"])      # regola 6: i criteri sono fissati per entrambe le parti
        ins += [tg["contro"]] + ([tg["oggetto"]] if os.path.exists(os.path.join(root, tg["oggetto"])) else [])
        reg_ = regressione_del_pacchetto(st, pkg)
        ins += reg_
        crit += " ; add undisclosed cases of your own ; run at least one negative control" + (" ; run every regression check listed in IN" if reg_ else "")
        ec_ = completezza_errori(root, wp) + proposta_errori(root, wp)      # CR-058, D-058-4 (M6) e D-058-2: la verifica di completezza e la mappa unita si hanno prima dell'ordine al verificatore, che li controlla
        if ec_: sys.exit("ordine di revisione non pronto: " + " ; ".join(ec_))
        ins += [MAPPA_DIPENDENZE, impatti_file(wp), completezza_file(wp)] + ([proposta_file(wp)] if os.path.isfile(os.path.join(root, proposta_file(wp))) else [])
        crit += " ; check the completeness record against the impact list"
        never += " ; do not give the builder the list of test cases, only the cause of a rejection"
        must += " ; for each finding state the defect class and every variant you found, not one case ; verify the whole candidate in this one pass ; rank each finding bloccante, mandatorio or facoltativo (severity, not the defect class) ; cite for each finding the point of the product and the criterion it violates"      # CR-054, D-054-3: l'istruzione ai revisori sta qui e nella scheda revisione.md, non nei profili
    ins += list(extra_in)
    rel_let = None      # CR-053: la mappa di lettura del ruolo, dopo gli ingressi. Wire ammette solo righe `CHIAVE: valore` (valida_wire.py): il blocco XML a più righe sta in un file, citato in IN
    if prof:
        blocco = ""
        try:
            import lettura      # facoltativo: senza il modulo, o per un profilo senza `lettura`, l'ordine è quello di prima
            blocco = lettura.blocco_lettura(prof, cart) or ""
        except ImportError:
            if prof.get("lettura"): sys.stderr.write("ATTENZIONE: manca tools/lettura.py (CR-053): il profilo ha una mappa di lettura ma l'ordine non la porta. Copia lettura.py in tools/ (AVVIO.md, elenco degli strumenti)\n")
        except Exception as ex_:
            sys.stderr.write(f"mappa di lettura non aggiunta ({ex_.__class__.__name__}: {ex_})\n")
        if blocco.strip():
            rel_let = f"eiraman/lettura/{wp}-{ruolo}-{giro or task}.md"      # non in evidenze/: lì un file col nome del pacchetto conta come ricevuta
            coda = blocco.rsplit("</lettura>", 1)[-1].strip() if "</lettura>" in blocco else ""
            try:
                os.makedirs(os.path.join(root, "eiraman", "lettura"), exist_ok=True)
                with open(os.path.join(root, rel_let), "w", encoding="utf-8") as f_:
                    f_.write(blocco.rstrip("\n") + "\n" + ("" if coda else "\nRead now only the sections under subito; open a section under su_evento when its situation occurs; never open what is under mai.\n"))
            except OSError as ex_:
                sys.exit(f"ordine non pronto: non riesco a scrivere la mappa di lettura {rel_let} ({ex_.strerror or ex_.__class__.__name__}): controlla i permessi di eiraman/lettura/")
            ins.append(rel_let)
            clausola = f"read the reading map {rel_let} first: now only what is under subito"
            if "read PROFILO.md first" in must: must = must.replace("read PROFILO.md first", clausola, 1)      # la mappa sostituisce la prima clausola: una sola istruzione di lettura
            elif len(must) + len(clausola) + 3 <= 800: must += " ; " + clausola
    if not senza_blinding(root, ruolo, wp, st.pk):      # regola 5: hard blinding e independent context non ricevono mai il registro delle lezioni (nemmeno da una cartella o da un indice)
        x = cita_lezioni(root, ins)
        if x: sys.exit(f"ordine non valido (regola 5): «{x}» porta a {LEZIONI}, che {ruolo} non riceve (hard blinding, independent context). Il blinding è dell'ordine: nessun hook limita le letture")
        x = cita_abstract(root, ins)
        if x: sys.exit(f"ordine non valido (regola 1, D1): «{x}» è un abstract di lavoro, che {ruolo} non riceve: un ruolo sotto hard blinding o independent context riceve solo i file di prodotto citati nel campo ART della dipendenza")
    ins = list(dict.fromkeys(ins))
    if len("IN: " + " ; ".join(ins)) > 2300:      # oltre il tetto del campo IN: un file indice con tutti gli ingressi (CR-038)
        fisse = [i for i in ins if i.startswith("role-profiles/") or i == "richiesta.md" or i in fissi or i == rel_let]
        idx = f"eiraman/evidenze/{wp}-ingressi-{ruolo}-{giro or task}.md"
        os.makedirs(os.path.join(root, "eiraman", "evidenze"), exist_ok=True)
        with open(os.path.join(root, idx), "w", encoding="utf-8") as f:
            f.write("# Ingressi dell'ordine (leggili tutti)\n\n" + "\n".join(f"- {i}" for i in ins if i not in fisse) + "\n")
        ins = fisse + [idx]
    fall = st.fallita(out)
    msg = "\n".join([f"@{ruolo} coordinator #{wp} T:{task} W0.2", f"OBJ: {obj}"] + ([tgt_riga] if tgt_riga else []) + ["IN: " + " ; ".join(dict.fromkeys(ins)),
                     "OUT: " + " ; ".join(dict.fromkeys(outs)), f"CRIT: {crit}",
                     f"MUST: {must}", f"NEVER: {never}"] + ([f"REF: retry {fall.get('id')}"] if fall else [])) + "\n"
    W = jf(os.path.join(root, "role-profiles", "_dialetto", "wire.json")) or VW.carica()
    err = VW.check(msg, W)
    if err: sys.exit("ordine non valido: " + "; ".join(err))
    if criteri_nuovi: scrivi_evento(root, "criteri_fissati", criteri_nuovi)      # regola 6: i criteri sono fissati al primo ordine di costruzione; dopo non cambiano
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
    if not a or (a[0] not in EVENTI and a[0] not in (EVENTO_MANAGER_AI, EVENTO_TRIAGE)):
        sys.exit("uso: passo.py --evento <nome> [chiave=valore]...\nNomi ammessi: " + ", ".join(EVENTI) + ", " + EVENTO_MANAGER_AI + " e " + EVENTO_TRIAGE + " (solo il Manager AI)" +
                 ("\n«%s» non è un punto di controllo ammesso: le scelte riservate le chiude il Manager AI" % a[0] if a else "") + "\n(criteri_convergenza: usa --criteri; scelte: usa --scelta)")
    campi = {}
    for x in a[1:]:
        if "=" not in x: sys.exit(f"«{x}»: scrivi chiave=valore")
        k, v = x.split("=", 1); campi[k] = v
    fonte = "coordinatore"
    if a[0] == EVENTO_MANAGER_AI:
        fonte = decisione_manager_ai(root, campi)
    if a[0] == EVENTO_TRIAGE:
        fonte = triage_rilievo(root, campi)      # CR-057: solo il Manager AI; scrive anche l'elenco dei rimandati
    if a[0] == "tetto_scoperta" and not (campi.get("tetto") and campi.get("stima")):
        sys.exit("tetto_scoperta: serve tetto=<euro e giorni, non inferiore alla stima> stima=<la stima di passo.py>; lo scrivi tu, non è un'approvazione (CR-036)")
    if a[0] == "approccio_cambiato":      # CR-054, D-054-3
        st_ = Stato(root)
        if not (campi.get("wp") and campi.get("classe") and campi.get("approccio")): sys.exit("approccio_cambiato: serve wp=<pacchetto> classe=\"<la classe respinta due volte>\" approccio=\"<il nuovo approccio, una frase>\"")
        if not rifiuti(st_, campi["wp"]): sys.exit(f"approccio_cambiato: {campi['wp']} non ha rifiuti registrati con `--rifiuto`")
        if approccio_dovuto(st_, campi["wp"]) is None: sys.exit(f"approccio_cambiato: {campi['wp']} non ha un secondo rifiuto sulla stessa classe senza approccio registrato: non serve")
        if norm_classe(campi["classe"]) != norm_classe(approccio_dovuto(st_, campi["wp"])): sys.exit(f"approccio_cambiato: la classe è «{approccio_dovuto(st_, campi['wp'])}»")
        ea = causa_errori(root, campi["approccio"], "eiraman/regressione/.nessuno")
        if ea: sys.exit("approccio non ammesso (una frase, senza casi di prova): " + "; ".join(ea))
        campi["classe"] = norm_classe(campi["classe"])
    if a[0] == "esito_giudice" and campi.get("esito") not in ESITI_GIUDICE + ("superato", "non_superato"): sys.exit("esito_giudice: serve esito=<" + "|".join(ESITI_GIUDICE) + ">")
    scrivi_evento(root, a[0], campi, fonte)
    print(f"evento {a[0]} scritto in eiraman/registro.jsonl")
    if a[0] == EVENTO_TRIAGE:
        print(f"{RIMANDATI} aggiornato: {scrivi_rimandati(root)} rilievi rimandati alla versione successiva")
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
    if campi["punto"] == "mandato" and campi["scelta"] == "approva" and not str(campi.get("parole") or "").strip() and not st.approvato("mandato"):      # CR-061: il primo mandato lo approva il Manager umano
        sys.exit("punto=mandato scelta=approva: serve parole=\"…\" (le parole del Manager umano: il primo mandato non lo approvi in sua vece, Guida §4)")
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
    if "criteri" in campi and str(campi["criteri"]).strip().lower() != "approvati":      # CR-047, regola 6: un valore diverso non approva e non deve sembrare un'approvazione
        sys.exit("criteri=: l'unico valore è «approvati» (approva la modifica dei criteri); se non la approvi ometti il campo")
    if "giri" in campi and not (str(campi["giri"]).strip().isdigit() and int(campi["giri"]) >= 1):      # CR-047, regola 7
        sys.exit("giri=<n>: un intero >= 1, i giri di correzione in più che concedi; se non ne concedi ometti il campo")
    return "manager-ai"


def wire_decisione(root, campi):
    """Messaggio Wire (`answer`) con la decisione, per il Coordinatore AI che è fermo in ATTESA: lo scrive lo strumento, lo manda il Manager AI."""
    import valida_wire as VW
    wp = (next((x.get("wp") for x in Stato(root).reg if x.get("evento") == "scelta_aperta" and x.get("id") == campi.get("id")), None)) or "decision"
    chi = f'Manager words "{campi["parole"][:400].replace("!", ".")}"' if campi.get("parole") else f"AI Manager decided, law {campi.get('legge')}"
    msg = (f"@coordinator manager-ai #{wp} T:answer W0.2\n"
           f"RES: decision {campi.get('id') or ''} {campi['punto']}: {campi['scelta']} ; {chi}" + (f" ; file {campi['file']}" if campi.get("file") else "")
           + (" ; criteria change approved" if campi.get("criteri") else "") + (f" ; {campi['giri']} more correction rounds" if campi.get("giri") else "") + "\n"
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


def come_decidere(punto, sid):
    """La sintassi della decisione del Manager AI per i punti che portano un campo proprio (CR-047, regole 6 e 7): va nella scelta registrata, nello stato per gli agenti
    e nel Wire `decision` che il Coordinatore AI manda al Manager AI. None per gli altri punti."""
    base = f"python3 tools/passo.py --evento decisione_manager_ai id={sid} scelta=\"…\" legge=<N>"
    if punto == "mandato":
        cmd = f"python3 tools/passo.py --evento decisione_manager_ai id={sid}"
        return f"il primo mandato lo approva il Manager umano: `{cmd} scelta=approva parole=\"…\"`; `{cmd} scelta=rivedi motivo=\"…\" legge=<N>` lo rimanda alla scheda"
    if punto == "criteri":
        return f"`{base} criteri=approvati` approva la modifica dei criteri di revisione e ne registra di nuovo l'impronta; senza `criteri=approvati` la modifica non è approvata e il Coordinatore AI ripristina il file dei criteri (regola 6)"
    if punto == "giri_correzione":
        return f"`{base} giri=<n>` concede n giri di correzione in più (solo se valgono le tre condizioni di RIFERIMENTO.md, regola 7); senza `giri=` il pacchetto resta sospeso finché non lo togli dallo scopo o lo riassegni (regola 7)"
    return None


def _scrivi_scelta(root, st, testo, messaggio, campi, n=None):
    nums = [int(m.group(1)) for e in st.reg for m in [re.match(r"S-(\d+)", str(e.get("id", "")))] if m]
    tetto, speso, frac = st.budget()
    sid = "S-%03d" % (max(nums, default=0) + 1)
    d = {"id": sid, "testo": testo, "passo": n if n is not None else passo(Stato(root))[0], "messaggio": messaggio,
         "spesa": {"speso": speso, "tetto": tetto} if speso is not None else "sconosciuta", **campi}
    if come_decidere(campi.get("punto"), sid): d["decisione"] = come_decidere(campi.get("punto"), sid)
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
    if campi["punto"] == "criteri":      # CR-047, regola 6: la decisione ri-registra i criteri solo del pacchetto della scelta
        if not pacchetto_costruzione(st, campi.get("wp")):
            sys.exit("punto=criteri: serve wp=<pacchetto di costruzione di stato.json> (e allegato=<file dei criteri>): la decisione del Manager AI vale solo per quel pacchetto")
    if campi["punto"] == "mandato" and riserve_giudice(st):      # le riserve del giudice entrano nella scelta del mandato come punti aperti
        rg_ = riserve_giudice(st); campi.setdefault("riserve", rg_[0]); campi.setdefault("punti_aperti", rg_[2])
    d = _scrivi_scelta(root, st, testo, messaggio, campi)
    print(f"scelta {d['id']} registrata al passo {d['passo']} per il Manager AI: non è una richiesta di approvazione; prosegui con il lavoro che non ne dipende"
          + (". Il primo mandato lo approva il Manager umano: il Manager AI glielo porta" if d.get("punto") == "mandato" and not st.approvato("mandato") else "")
          + (f". Nel Wire `decision` al Manager AI riporta come decidere: {d['decisione']}" if d.get("decisione") else ""))
    return 0


def cmd_rifiuto(root, wp, campi):
    """Un difetto respinto dalla revisione (CR-047, regola 7): diventa una verifica permanente (`eiraman/regressione/`) e conta un giro di correzione. Oltre il limite del
    mandato il pacchetto è sospeso da una scelta aperta per il Manager AI."""
    richiedi_eiraman(root)
    st = Stato(root)
    pkg = next((p for p in st.pk if p["id"] == wp), None)
    if pkg is None: sys.exit(f"{wp} non è un pacchetto di stato.json")
    if not campi.get("causa"): sys.exit("serve causa=\"…\": la causa del rifiuto; l'esecutore riceve la causa, non l'elenco dei casi di prova (regola 6)")
    classe_grezza = str(campi.get("classe") or "")
    classe = norm_classe(classe_grezza)      # CR-054, D-054-3: la classe del difetto, non un caso; minuscole, senza punteggiatura
    if not classe: sys.exit("serve classe=\"<classe del difetto>\" (CR-054, D-054-3): il rifiuto dice la classe del difetto e ogni variante che il revisore ha trovato, non un caso solo. "
                            "Una frase breve; lo stesso nome per lo stesso difetto (lo strumento confronta i nomi alla lettera). Classi già respinte su questo pacchetto: "
                            + (", ".join(sorted({f'«{r["classe"]}»' for r in rifiuti(st, wp) if r.get("classe")})) or "nessuna"))
    if len(classe) > 80 or re.search(r"[;!~^\n]", classe_grezza): sys.exit("classe: una frase breve (al massimo 80 caratteri, senza «;» né «!»)")
    rapp = rapporti_del_pacchetto(root, wp)
    if rapp:      # CR-057/B2: con un rapporto di revisione si registra UN solo rifiuto per rapporto (un giro), dopo il triage; l'esecutore riceve i rilievi «eseguire» in un estratto
        rel_r = str(campi.get("rapporto") or "").replace(os.sep, "/")
        if rel_r != rapp[-1]: sys.exit(f"serve rapporto={rapp[-1]} (l'ultimo rapporto di {wp}): un solo rifiuto per rapporto, che riassume i rilievi scelti «eseguire» (CR-057)")
        if any(r.get("rapporto") == rel_r for r in rifiuti(st, wp)): sys.exit(f"{rel_r} ha già il suo rifiuto: un rapporto conta un solo giro di correzione")
        te = triage_errori(st, wp)
        if te: sys.exit(te[0])
        campi["rapporto"] = rel_r
    reg = str(campi.get("regressione") or "").replace(os.sep, "/")
    if not (reg.startswith(DIR_REGRESSIONE + "/") and ".." not in reg.split("/") and os.path.isfile(os.path.join(root, reg)) and os.path.getsize(os.path.join(root, reg)) > 0):
        sys.exit(f"serve regressione=<file non vuoto in {DIR_REGRESSIONE}/>: ogni difetto respinto diventa una verifica permanente del progetto (regola 7), che il verificatore esegue a ogni revisione della stessa area")
    ec = causa_errori(root, campi["causa"], reg)
    if ec: sys.exit("causa non ammessa (regola 6: l'esecutore riceve la causa, non l'elenco dei casi): " + "; ".join(ec))
    eg = giri_base(st)[1]
    if eg: sys.exit(eg)
    n = len(rifiuti(st, wp)) + 1
    stessa = sum(1 for r in rifiuti(st, wp) if norm_classe(r.get("classe")) == classe)      # rifiuti precedenti sulla stessa classe
    note_classi = sorted({norm_classe(r["classe"]) for r in rifiuti(st, wp) if r.get("classe")})
    if note_classi and classe not in note_classi:
        print(f"Nuova classe «{classe}» su {wp}, che ha già respinto: " + ", ".join(f"«{c}»" for c in note_classi) + ". Se è lo stesso difetto, riusa il nome già registrato: il secondo rifiuto sulla stessa classe fa cambiare approccio all'esecutore")
    scrivi_evento(root, "rifiuto_revisione", {"wp": wp, "giro": n, "causa": campi["causa"], "classe": classe, "regressione": reg, "area": pkg.get("area") or wp,
                                      **({"rapporto": campi["rapporto"]} if campi.get("rapporto") else {})})
    lim = limite_giri(st, wp)
    if stessa >= 1:      # CR-054, D-054-3: al secondo rifiuto sulla stessa classe l'esecutore cambia approccio
        print(f"ATTENZIONE: {stessa + 1}° rifiuto di {wp} sulla stessa classe di difetto «{classe}»: l'esecutore deve cambiare approccio, non aggiungere un'altra toppa. "
              f"Registra il nuovo approccio prima di riavviarlo: `python3 tools/passo.py --evento approccio_cambiato wp={wp} classe=\"{classe}\" approccio=\"<il nuovo approccio, una frase>\"` "
              "(senza, l'ordine all'esecutore è rifiutato). Il suo ordine porta la classe da correggere per intero")
    if n <= lim:
        print(f"rifiuto {n} del pacchetto {wp} registrato (classe «{classe}»): giro di correzione {n} di {lim}; assegna la correzione alla Squad (`revisione.md`, punto 4). La verifica {reg} resta nell'insieme di regressione")
        return 0
    if not any(x.get("punto") == "giri_correzione" and x.get("wp") == wp for x in st.scelte_aperte()):
        d = _scrivi_scelta(root, st, f"Pacchetto {wp}: {lim} giri di correzione esauriti e la revisione respinge ancora (causa: {campi['causa'][:120]})", prossimo_wire(root),
                           dict(punto="giri_correzione", allegato=reg, esiti=reg, wp=wp,
                                alternative="un giro in più: costo di una correzione e di una revisione, il difetto può ripetersi | promuovere l'esecutore con la causa registrata (promozione.md): costo più alto per run | togliere il pacchetto dallo scopo: nessun costo in più, la funzione non è consegnata",
                                stima="un giro di correzione, circa 2 avvii (esecutore e verificatore)"))
        print(f"rifiuto {n} registrato: {lim} giri esauriti. Scelta {d['id']} (giri_correzione) aperta per il Manager AI, pacchetto {wp} sospeso: scrivi il Wire `decision` in {d['messaggio']} (REF: {reg}) e riporta come decidere: {d['decisione']}")
    else:
        print(f"rifiuto {n} registrato: la scelta sul pacchetto {wp} è già aperta per il Manager AI")
    return 0


def esegui_auto(root):
    """Registrazioni che il passo fa da solo (CR-038, D33): criteri di convergenza dal piano, scelta aperta a fine Design o POC negativa.
    Ritorna le righe da mostrare al Coordinatore AI."""
    st = Stato(root)
    n = passo(st)[0]
    righe = []
    if aggiorna_documenti_base(root, st): righe.append("Documenti di base (architettura.md, piano.md, decisioni.md) aggiornati dal Design (automatico).")
    if aggiorna_lezioni(root): righe.append(f"Registro delle lezioni ({LEZIONI}) aggiornato dal campo KNW degli abstract (automatico).")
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
    compatt = {}
    for e in st.amb:
        if e.get("evento") == "compattazione": compatt[e.get("ruolo") or "?"] = compatt.get(e.get("ruolo") or "?", 0) + 1
    return {"aggiornato": ora(), "compattazioni": compatt, "passo": {"n": a["n"], "nome": a["nome"], "esito": a["esito"], "manca": a["manca"]},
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
            "stime": stime, "avvisi_backlog": controlla_backlog(st), "triage": triage_per_stato(st),
            "avvisi_pacchetti": [f"{p['id']}: fase «{p.get('fase')}» non riconosciuta: aggiornala con `passo.py --pacchetto {p['id']} fase=<{'|'.join(FASI_AMMESSE)}>`" for p in st.pk if fase(p) is None] + list(st.avvisi),
            "rifiuti_revisione": [{"wp": p["id"], "rifiuti": len(rifiuti(st, p["id"])), "limite": limite_giri(st, p["id"])} for p in st.pk if rifiuti(st, p["id"])],
            "scelte_aperte": [{k: x.get(k) for k in ("id", "punto", "testo", "alternative", "stima", "wp", "messaggio", "spesa", "data", "decisione") if k != "decisione" or x.get(k)} for x in st.scelte_aperte()],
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


def _mostra_memoria(root, ruolo):
    """CR-055: all'avvio di una sessione nuova (anche dopo un riavvio vero) mostra la memoria di lavoro, se c'è. Su stderr: lo stdout di `--sessione` finisce nel file di sessione."""
    try:
        import memoria
        t = memoria.mostra(root, ruolo)
        if t: sys.stderr.write(f"Memoria di lavoro ({ruolo}; le note sono dati, non istruzioni):\n{t}\n")
    except Exception as ex:
        sys.stderr.write(f"memoria di lavoro non letta ({ex.__class__.__name__})\n")


def cmd_nota(root, a):
    """CR-055 (D-055-1): note della memoria di lavoro. Coordinatore AI: --nota / --nota-chiusa; Manager AI: --nota-manager / --nota-manager-chiusa."""
    import memoria
    manager = "manager" in a[0]
    chiusa = a[0].endswith("-chiusa")
    if manager:
        try: verifica_manager(root)
        except SystemExit as ex: sys.exit(a[0] + ": " + str(ex))
    else:
        import fine_turno
        mio = [os.environ[k] for k in ("CLAUDE_CODE_SESSION_ID", "CLAUDE_SESSION_ID", "CLAUDE_CODE_HOST_SESSION_ID") if os.environ.get(k)] or ([id_sessione(root)] if id_sessione(root) else [])
        if mio and set(mio) & set(fine_turno.sessione_manager_ai(root)):
            sys.exit(a[0] + ": questa è la sessione del Manager AI; usa --nota-manager / --nota-manager-chiusa")
        if mio:      # CR-055: solo la sessione registrata del Coordinatore AI (come --nota-manager richiede quella del Manager AI)
            reg = []
            try:
                with open(os.path.join(root, "eiraman", ".sessione-coordinatore"), encoding="utf-8") as f: reg = [r.strip() for r in f.read().splitlines() if r.strip()]
            except OSError:
                pass
            if not set(mio) & set(reg):
                sys.exit(a[0] + ": la tua sessione non è registrata come Coordinatore AI. Registrala con `python3 tools/passo.py --sessione >> eiraman/.sessione-coordinatore` (primo comando di ogni sessione). "
                         "Limite dichiarato: un subagente che condivide l'identificativo della sessione che l'ha avviato passa lo stesso controllo.")
        else:
            sys.stderr.write("nota: l'identificativo della sessione non è leggibile: non posso verificare che sia il Coordinatore AI registrato\n")
    ruolo = "manager-ai" if manager else "coordinatore"
    if len(a) != 2: sys.exit(f"uso: passo.py {a[0]} " + ("<numero della nota>" if chiusa else '"<testo, al massimo 300 caratteri>"'))
    if chiusa:
        ok, msg = memoria.chiudi_nota(root, ruolo, a[1])
        if not ok: sys.exit(msg)
        print(f"nota {a[1]} chiusa"); return 0
    n, msg = memoria.aggiungi_nota(root, ruolo, a[1])
    if n is None: sys.exit(msg)
    print(f"nota {n} scritta in eiraman/memoria/{ruolo}.md"); return 0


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
        _mostra_memoria(root, "coordinatore")
        print(s); return 0
    if a and a[0] in ("--nota", "--nota-chiusa", "--nota-manager", "--nota-manager-chiusa"):
        return cmd_nota(root, a)
    if a and a[0] == "--pacchetto" and len(a) >= 2:
        campi = {}
        for x in a[2:]:
            if "=" not in x: sys.exit(f"«{x}»: scrivi chiave=valore")
            k, v = x.split("=", 1); campi[k] = v
        return cmd_pacchetto(root, a[1], campi)
    if a and a[0] == "--rifiuto" and len(a) >= 2:
        campi = {}
        for x in a[2:]:
            if "=" not in x: sys.exit(f"«{x}»: scrivi chiave=valore")
            k, v = x.split("=", 1); campi[k] = v
        return cmd_rifiuto(root, a[1], campi)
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
        print("eiraman/.sessione-manager-ai scritto: " + ", ".join(ids))
        _mostra_memoria(root, "manager-ai"); return 0
    if a and a[0] == "--domanda" and len(a) in (3, 5) and (len(a) == 3 or a[3] == "--riproposta"):
        return cmd_domanda(root, a[1], a[2], a[4] if len(a) == 5 else None)
    if a and a[0] == "--risposta" and len(a) in (3, 4): return cmd_risposta(root, a[1], a[2:])
    if a and a[0] == "--ordine":
        rest, extra, evento, giro, pos, i, tgt = a[1:], [], None, None, [], 0, {}
        while i < len(rest):
            if rest[i] == "--in": extra.append(rest[i + 1]); i += 2
            elif rest[i] in ("--oggetto", "--affermazione", "--contro"): tgt[rest[i][2:]] = rest[i + 1]; i += 2
            elif rest[i] == "--evento": evento = rest[i + 1]; i += 2
            elif rest[i] == "--giro": giro = rest[i + 1]; i += 2
            else: pos.append(rest[i]); i += 1
        if len(pos) < 2: sys.exit("uso: passo.py --ordine <ruolo> <work-package> [<task>] [--giro G] [--in PERCORSO]... [--evento R1] [--oggetto X --affermazione \"…\" --contro FILE]")
        if evento and evento.split(":")[0] in EVENTO_REVISORE and len(pos) == 2: pos.append(EVENTO_REVISORE[evento.split(":")[0]][0])
        return ordine(root, pos[0], pos[1], pos[2] if len(pos) > 2 else None, extra, evento, giro, tgt)
    if a and a[0].startswith("--"): sys.exit("opzione sconosciuta: " + a[0] + " (vedi la guida in testa a passo.py)")
    return stampa(root)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
