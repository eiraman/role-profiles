#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
# SPDX-License-Identifier: Apache-2.0
"""Controllo dell'ambiente prima e dopo l'avvio di un agente · Eiraman

Hook PreToolUse di Claude Code per gli strumenti Agent e Task (configurato in `.claude/settings.json` del kit).

Prima che un agente parta (PreToolUse):
  1. l'ordine di lavoro è un messaggio Eiraman Wire valido (Guida 1.0.0-rc.10, §12, «Messages between agents»): stesso
     controllo di `valida_wire.py`, stessa `role-profiles/_dialetto/wire.json` (intestazione, un solo campo per tipo,
     ordine dei campi, nessuna prosa, tetti, nessun `!` fuori da codice e parole citate);
  2. il destinatario è l'id di un Role Profile del registro (o `giudice-k1`, che non ha ancora un profilo), il mittente
     è `coordinator`, l'ordine consegna il profilo del ruolo in `IN` (o l'agente è avviato con `subagent_type`);
  3. il modello è quello del livello del ruolo nella mappa `_seniority/seniority.json`; un altro modello solo con
     `REF: promotion <causa> <evidenza>`; Security Officer e Revisore AI mai sul motore del Coordinatore AI;
  4. nei passi 2, 3 e 4 (controllo di sicurezza, Scoperta, Revisore AI) l'avvio deve essere fra quelli pronti che calcola
     `passo.py` (ruolo, task, pacchetto e file di uscita): un avvio fuori sequenza è respinto, salvo `REF: retry <id>`; il
     giudice K1 non può usare un modello già usato da un membro del gruppo;
  4 bis. (CR-047) su un pacchetto di costruzione: l'ordine a un esecutore porta i criteri di revisione fissati (regola 6; l'hook registra l'impronta anche per un ordine
     scritto a mano), il pacchetto dichiara `dipende` (regola 2), non ha giri di correzione esauriti (regola 7) e, se è una prova di costruzione, ha la prova di isolamento
     registrata e superata in `eiraman/evidenze/` (regola 8: senza, l'avvio è negato); l'ordine a un verificatore ha il campo `TGT` con un file `against` esistente (regola 10);
     `eiraman/abstract/LEZIONI.md` (anche da cartella o da file indice, percorsi risolti) non si consegna a un ruolo sotto hard blinding o independent context (regola 5). I
     controlli 2, 6, 7, 8 e 10 non si saltano se un ordine scrive altro oltre all'abstract del pacchetto;
  5. se è tutto in regola registra l'esecuzione in `eiraman/ambiente.jsonl` (file che scrive solo l'ambiente, con il campo
     `out`: finché il file di uscita manca l'agente è «in corso»), aggiorna `eiraman/stato.json` (pacchetto con `fase` e
     `avanzamento`, un ruolo una voce di squad, `profili_attivi`) con un blocco esclusivo. Non genera più la Vista (CR-035).
Un avvio respinto si registra in `eiraman/ambiente.jsonl` (evento `avvio_respinto`, con il motivo): è nello stato per gli agenti.
La fine di un agente (CR-054, D-054-6) la registra l'hook SubagentStop (stesso script, `claude-settings.json`): scrive in `eiraman/ambiente.jsonl`, accanto all'avvio,
un evento `fine_agente` con lo stesso `id` dell'esecuzione (`run`), profilo, pacchetto e task, la data e la durata in secondi, così lavoro e attesa si misurano. Non si
registra al ritorno dello strumento Agent: ritorna subito («Async agent launched»). L'abbinamento alla `run` usa l'intestazione dell'ordine letta dalla trascrizione
dell'agente (`agent_transcript_path`), altrimenti `agent_type`, e prende la `run` più vecchia senza fine; il campo `abbinamento` dice come è avvenuto. Limiti: dipende dai
campi che Claude Code passa a SubagentStop (se mancano, l'evento resta senza `id`, con `abbinamento: nessuno`); due run uguali (stesso ruolo, pacchetto e task) insieme si
abbinano per ordine di avvio; un agente fermato senza che l'hook parta non ha fine registrata. Per ogni evento che si dichiara SubagentStop l'hook non respinge mai e esce con 0; un evento illeggibile che non lo nomina è trattato come un avvio e respinto.
Costi e durata li misura anche `tools/consumi.py` dalle trascrizioni (B3, review del pilota 4).

Se la cartella `eiraman/` non esiste (progetto non ancora aperto) il controllo non interviene.
Codici di uscita: 0 consente, 2 respinge (il messaggio su stderr torna all'agente che avvia). Un controllo che si rompe
respinge: non lascia partire un agente senza registrazione.
Limiti: non controlla il lavoro che il Coordinatore AI fa da sé né altri modi di avviare agenti (li segnala la Vista,
dopo); lo strumento Agent non espone lo sforzo di ragionamento: per distinguerlo, il kit genera `.claude/agents/<id>.md`.
"""
import collections, glob, json, os, re, subprocess, sys, uuid
from datetime import datetime, timezone

__version__ = "0.6.0"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # con python3 -I la cartella dello script non è nel percorso
RUOLI_MODELLO_DIVERSO = ("security-officer", "revisore-ai")      # mai sul motore del Coordinatore AI
RUOLI_SENZA_PROFILO = {"giudice-k1": None}                       # modello: il primo della scala che nessun membro ha usato (passo.py)


def root():
    return os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()


def ora():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def registra_respinto(motivi, ruolo, wp, task):
    """L'avvio respinto, con il motivo, in ambiente.jsonl: lo legge lo stato per gli agenti. Se non si può scrivere, non cambia l'esito."""
    try:
        eir = os.path.join(root(), "eiraman")
        if os.path.isdir(eir):
            with open(os.path.join(eir, "ambiente.jsonl"), "a", encoding="utf-8") as f:
                f.write(json.dumps({"evento": "avvio_respinto", "fonte": "ambiente", "data": ora(), "profilo": ruolo, "wp": wp, "task": task,
                                    "motivo": "; ".join(str(m) for m in motivi)[:600]}, ensure_ascii=False) + "\n")
    except Exception:
        pass


def comando_ordine(prompt, ruolo, wp, task):
    """Il comando esatto che produce un ordine valido (CR-054, D-054-4). Ruolo, pacchetto e task si leggono dall'ordine respinto, anche se l'intestazione è sbagliata."""
    p = str(prompt or "")
    if ruolo == "<role-id>":
        m = re.search(r"@([a-z0-9-]+)", p)
        ruolo = m.group(1) if m else ruolo
    if wp == "<work-package>":
        m = re.search(r"#(WP-[A-Za-z0-9-]+)", p) or re.search(r"#([A-Za-z0-9][A-Za-z0-9._-]*)", p) or re.search(r"\b(WP-[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*)", p)
        wp = m.group(1) if m else wp
    if task == "<task>":
        m = re.search(r"\bT:(\S+)", p) or re.search(r"\b(T\d{2})\b", p)
        task = m.group(1).rstrip(".,;") if m else task
    extra = ""
    if re.search(r"(tester|revisore|reviewer)", ruolo) and ruolo not in ("revisore-ai",):
        extra = " --oggetto <che cosa si rivede> --affermazione \"<che cosa si verifica>\" --contro <file di riferimento>"      # solo per i verificatori di un pacchetto di costruzione (regola 10)
    return f"python3 tools/passo.py --ordine {ruolo} {wp}" + (f" {task}" if task != "<task>" else "") + extra


def respingi(motivi, W=None, ruolo="<role-id>", wp="<work-package>", task="<task>", prompt=""):
    registra_respinto(motivi, ruolo, wp, task)
    cmd = comando_ordine(prompt, ruolo, wp, task)
    schema = (W or {}).get("schema") or ["@<role-id> coordinator #<work-package> T:<catalog-task-id> W0.2", "OBJ: <goal>", "IN: <role-profile path> ; <other paths>", "OUT: <output paths>", "CRIT: <criteria>", "MUST: <obligation> ; <obligation>", "NEVER: <prohibition> ; <prohibition>"]
    schema = [x.replace("<role-id>", ruolo).replace("<work-package>", wp).replace("<catalog-task-id>", task) for x in schema]
    sys.stderr.write(
        "Avvio dell'agente respinto dal controllo dell'ambiente (Guida §12, «Messages between agents»):\n- "
        + "\n- ".join(motivi) + "\n"
        "Riscrivi l'ordine in Eiraman Wire (role-profiles/_dialetto/WIRE.md): una riga per campo, ogni campo una volta,\n"
        "in quest'ordine, istruzioni in inglese telegrafico. Schema:\n"
        + "\n".join(schema) + "\n"
        "L'ordine non si scrive a mano (CR-054, D-054-4): lo compone lo strumento, già valido. Esegui questo comando e passa al prompt di Agent il suo output, copiato così com'è,\n"
        "come prima riga l'intestazione e senza testo prima né dopo:\n    " + cmd + "\n"
        "(se il pacchetto non è registrato, o la fase non è quella giusta, il comando ti dice che cosa aprire prima.)\n")
    sys.exit(2)


def carica_json(p):
    try:
        with open(p, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


def profilo_del_ruolo(base, ruolo):
    for p in glob.glob(os.path.join(base, "role-profiles", "*", ruolo, "profilo.json")):
        d = carica_json(p)
        if isinstance(d, dict):
            return d, os.path.relpath(os.path.dirname(p), os.path.join(base)).replace(os.sep, "/")
    return None, None


def modello_del_file_agente(base, ruolo):
    p = os.path.join(base, ".claude", "agents", ruolo + ".md")
    try:
        with open(p, encoding="utf-8") as f:
            testa = f.read(2000)
    except Exception:
        return False, None
    m = re.search(r"^model:\s*(\S+)", testa, re.M)
    return True, (m.group(1) if m else None)


def blocca(path):
    """Blocco esclusivo fra hook paralleli; su sistemi senza fcntl prosegue senza blocco."""
    f = open(path + ".lock", "w")
    try:
        import fcntl
        fcntl.flock(f, fcntl.LOCK_EX)
    except Exception:
        pass
    return f


def pre(ev, base, eir):
    import valida_wire as VW
    ti = ev.get("tool_input") or {}
    prompt = str(ti.get("prompt") or "")
    W = carica_json(os.path.join(base, "role-profiles", "_dialetto", "wire.json"))
    if not W:
        respingi(["manca role-profiles/_dialetto/wire.json: il controllo non è eseguibile e l'avvio non è consentito"])
    m = VW.intestazione(prompt, W)
    err = VW.check(prompt, W)
    if m is None:
        prima = prompt.strip("\n").split("\n")[0][:120] if prompt.strip() else "(vuota)"
        respingi([f"intestazione non valida: la prima riga dell'ordine è «{prima}»; deve essere `@<ruolo> coordinator #<work-package> T:<task> W0.2`, sola sulla riga, senza testo prima"] + [e for e in err if e != "intestazione non valida"], W, prompt=prompt)
    ruolo, wp, task = m.group("a"), m.group("wp"), m.group("task")
    prof, cartella = profilo_del_ruolo(base, ruolo)
    modello = ti.get("model") or ""
    via_file, modello_file = (modello_del_file_agente(base, ruolo) if ti.get("subagent_type") == ruolo else (False, None))
    if via_file and not modello:
        modello = modello_file or ""
    fuori_catalogo, promozione = None, False
    if prof is None and ruolo not in RUOLI_SENZA_PROFILO:
        err.append(f"«{ruolo}» non è l'id di un Role Profile del registro (cartella role-profiles/<famiglia>/{ruolo}/)")
    elif prof is not None:
        if not via_file and f"{cartella}/PROFILO.md" not in prompt:
            err.append(f"l'ordine non consegna il profilo: aggiungi {cartella}/PROFILO.md in IN")
        livello = (prof.get("seniority") or {}).get("ruolo")
        mappa = carica_json(os.path.join(base, "role-profiles", "_seniority", "seniority.json")) or {}
        atteso = next((l.get("claude", {}).get("model") for l in mappa.get("livelli", []) if l.get("id") == livello), None)
        promozione = bool(re.search(W.get("promozione", r"^promotion"), next((r[5:] for r in prompt.splitlines() if r.startswith("REF: ")), "")))
        if not modello:
            err.append(f"manca il modello: passa model=\"{atteso}\" (livello {livello} del ruolo)" if atteso else "manca il modello")
        elif atteso and modello != atteso and not promozione:
            err.append(f"modello «{modello}» diverso dal livello del ruolo ({livello}: «{atteso}»). "
                       "Per una promozione scrivi in REF «promotion <causa I, A, R, P o C> <evidenza>»")
        fuori_catalogo = task not in [t.get("id") for t in prof.get("catalogo", [])]
    elif not modello:
        err.append(f"manca il modello di {ruolo}: è quello che il Manager AI decide con il Do (diverso da quello di tutti i membri)")
    if ruolo in RUOLI_MODELLO_DIVERSO and modello in ("", "haiku", "inherit"):
        err.append(f"{ruolo} lavora su un modello diverso da quello del Coordinatore AI (SD3: sonnet)")
    ref = next((r[5:] for r in prompt.splitlines() if r.startswith("REF: ")), "")
    out = next((r[5:].strip() for r in prompt.splitlines() if r.startswith("OUT: ")), "")
    outs = [o.strip() for o in out.split(";") if o.strip()]
    if not err:
        import passo
        a = passo.analizza(base)
        rs = ruolo == "revisore-ai" and task == "T12" and wp == "WP-RS"
        if passo.ruolo_costruzione(base, ruolo) and not passo.file_con_prefisso(base, "revisore", "R2"):      # perimetro delle deroghe `anticipa` (CR-038)
            err.append("nessun ruolo di costruzione prima di R2 (Guida §4): nemmeno con una deroga `anticipa`")
        pk = passo.pacchetto_costruzione(a["st"], wp)      # CR-047: test unico con `--ordine` (fase registrata). Il gate della Wave (Guida §14) precede il lavoro di costruzione della Wave
        if pk and passo.ruolo_costruzione(base, ruolo):
            w = str(pk.get("wave") or "W1")
            if not a["st"].fatto(passo.calc_out("security-officer", "WP-G-" + w, "T02", "wave-" + w)):
                err.append(f"gate di sicurezza della Wave {w} non chiuso: nessun ruolo di costruzione sui pacchetti della Wave prima del gate (Guida §14)")
        x = passo.fase_ordine_errore(a["st"], ruolo, wp)      # CR-047: stesso test di `--ordine`, sulla fase registrata (mai un prefisso dell'id): niente pacchetto di costruzione con fase None
        if x: err.append(x)
        solo_abstract = bool(outs) and all(o == f"{passo.DIR_ABSTRACT}/{wp}.md" for o in outs)      # l'ordine dell'abstract scrive solo l'abstract del pacchetto
        if pk and not solo_abstract:      # CR-047, regole 2, 6, 7, 8 e 10 (stessi controlli di `passo.py --ordine`)
            err += passo.controlli_pacchetto(a["st"], pk, ruolo, prompt)
        if not passo.senza_blinding(base, ruolo, wp, a["st"].pk):      # regola 5: percorsi risolti; una cartella che contiene il registro o un file indice che lo elenca contano
            ing = next((l[4:] for l in prompt.splitlines() if l.startswith("IN: ")), "")
            x = passo.cita_lezioni(base, [v for v in ing.split(";")])
            if x: err.append(f"«{x}» porta a {passo.LEZIONI}, che {ruolo} non riceve: hard blinding e independent context (CR-047, regola 5; Context Consistency and Independence). Il blinding è dell'ordine: nessun hook limita le letture")
            elif passo.LEZIONI.casefold() in prompt.casefold():      # anche una menzione nel testo dell'ordine (MUST, CRIT…) porta al registro
                err.append(f"l'ordine nomina {passo.LEZIONI}, che {ruolo} non riceve: hard blinding e independent context (CR-047, regola 5). Togli la menzione")
            x = passo.cita_abstract(base, [v for v in ing.split(";")])
            if x: err.append(f"«{x}» è un abstract di lavoro, che {ruolo} non riceve (CR-047, D1, regola 1): un ruolo sotto hard blinding o independent context riceve solo i file di prodotto citati nel campo ART della dipendenza")
        for d in a["st"].anticipate():
            if d.get("ruolo") == ruolo and d.get("task") == task and d.get("wp") == wp and not passo.anticipo_ammesso(a["st"], ruolo, wp)[0]:
                err.append("deroga `anticipa` fuori dal perimetro: " + passo.anticipo_ammesso(a["st"], ruolo, wp)[1])
        if a.get("frac") is not None and a["frac"] >= 1 and not rs:      # tetto raggiunto: nessun avvio in nessun passo (CR-036)
            err.append(f"tetto di spesa raggiunto ({a['speso']:.2f} su {a['tetto']:.2f}): nessun avvio, in nessun passo. Registra `python3 tools/passo.py --scelta … punto=tetto` per il Manager AI")
        libero = ref.startswith("retry ") or (ruolo == "revisore-ai" and task == "T12" and wp == "WP-RS")   # retry e analisi di stallo (RS): fuori sequenza ammessi
        if a["n"] in (2, 3, 4) and not libero:
            if not any(x.ruolo == ruolo and x.task == task and x.wp == wp and x.out in outs for x in a["avvii"]):
                pronti = "; ".join(f"{x.ruolo} {x.task} #{x.wp} ({x.out})" for x in a["avvii"][:6]) or "nessuno"
                err.append(f"Fuori sequenza: il passo corrente è «{a['nome']}»; avvii pronti: {pronti}. "
                           "Per ripetere un'esecuzione fallita scrivi in REF «retry <id dell'esecuzione>»")
        if ruolo == "giudice-k1" and not err:      # il retry non salta il controllo del modello
            scelto, ammessi = passo.modelli_giudice(a["st"], passo.scoperta_wp(a["st"])[1])
            if passo.famiglia(modello) not in ammessi:
                err.append(f"modello «{modello}» già usato da un membro del gruppo: il giudice usa «{scelto}»" if scelto else
                           "nessun modello libero per il giudice: la scelta è un Do del Manager AI (scheda do.md)")
    if err:
        respingi(err, W, ruolo, wp, task, prompt)
    import passo
    pk2 = passo.pacchetto_costruzione(passo.Stato(base), wp)
    if pk2 and passo.esecutore(base, ruolo):      # regola 6: anche l'ordine scritto a mano fissa l'impronta dei criteri
        cr = passo.criteri_da_registrare(passo.Stato(base), pk2)
        if cr: passo.scrivi_evento(base, "criteri_fissati", cr, "ambiente")
    t = ora()
    with open(os.path.join(eir, "ambiente.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps({"tipo": "run", "evento": "run", "fonte": "ambiente", "id": ev.get("tool_use_id") or f"{t}-{uuid.uuid4().hex[:8]}",      # senza tool_use_id l'id è unico: due avvii nello stesso secondo non si confondono (CR-054, D-054-6)
                            "data": t, "profilo": ruolo, "versione": (prof or {}).get("versione"), "wp": wp, "task": task,
                            "fuori_catalogo": fuori_catalogo, "modello": modello, "promozione": promozione,
                            "descrizione": ti.get("description") or "", "out": out, "esito": "avviato"}, ensure_ascii=False) + "\n")
    sp = os.path.join(eir, "stato.json")
    lock = blocca(sp)
    try:
        s = carica_json(sp)
        if isinstance(s, dict):
            pk = s.get("pacchetti") if isinstance(s.get("pacchetti"), list) else []
            p = next((x for x in pk if isinstance(x, dict) and x.get("id") == wp), None)
            if p is None:   # campi del formato di STATO.md, perché la Vista lo veda come lavoro avviato
                titolo, fs = ti.get("description") or wp, s.get("fase")
                import passo
                tipo = passo.tipo_id(wp, {str(x.get("wave")) for x in pk if isinstance(x, dict) and x.get("wave")})      # CR-047: pattern esatti, mai prefissi
                if tipo == "scoperta": titolo, fs = "Scoperta", "Scoperta"                     # C5: la Scoperta non è il gate
                elif tipo == "gate": titolo, fs = "Controllo di sicurezza (gate)", "Scoperta"
                elif tipo == "stallo": titolo = "Analisi di uno stallo (Revisore AI)"
                elif tipo == "revisore":                                                       # verifiche del Revisore AI: fase di ciascun evento
                    titolo = "Verifica del Revisore AI (%s)" % wp[3:]
                    fs = {"WP-R1": "Scoperta", "WP-R2": "Design e planning"}.get(wp, "Scale")
                fs = passo.fase_per_id(wp, {str(x.get("wave")) for x in pk if isinstance(x, dict) and x.get("wave")}) or fs                                               # CR-040: la fase la dice l'id (WP-POC, WP-D…), non la fase del progetto scritta a mano
                p = {"id": wp, "titolo": titolo, "fase": fs, "avanzamento": "in corso",
                     "tecnico": "aperto", "squad": [], "creato_da": "ambiente"}
                pk.append(p)
            sq = p.setdefault("squad", [])
            if not any(isinstance(x, dict) and x.get("profilo") == ruolo for x in sq):      # un ruolo, una voce
                sq.append({"ruolo": (prof or {}).get("nome") or ruolo, "profilo": ruolo, "modello": modello})
            pa = s.get("profili_attivi") if isinstance(s.get("profili_attivi"), list) else []
            r = next((x for x in pa if isinstance(x, dict) and x.get("profilo") == ruolo), None)
            if r is None:
                r = {"ruolo": (prof or {}).get("nome") or ruolo, "profilo": ruolo, "modello": modello,
                     "qualificazione": (prof or {}).get("stato"), "work_package": [], "esecuzioni": 0}
                pa.append(r)
            if wp not in r.setdefault("work_package", []):
                r["work_package"].append(wp)
            r["esecuzioni"] = int(r.get("esecuzioni") or 0) + 1
            s["pacchetti"], s["profili_attivi"], s["aggiornato"] = pk, pa, t
            with open(sp + ".tmp", "w", encoding="utf-8") as f:
                json.dump(s, f, ensure_ascii=False, indent=2)
            os.replace(sp + ".tmp", sp)
    finally:
        lock.close()
    return 0


def intestazione_della_trascrizione(path):
    """(ruolo, pacchetto, task) dalla prima riga dell'ordine, primo messaggio utente della trascrizione dell'agente; None se non si legge."""
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                try:
                    m = (json.loads(line).get("message") or {})
                except Exception:
                    continue
                if m.get("role") != "user":
                    continue
                c = m.get("content")
                t = c if isinstance(c, str) else " ".join(x.get("text", "") for x in c if isinstance(x, dict))
                h = re.search(r"^@([a-z0-9-]+) [a-z0-9-]+ #(\S+) T:(\S+) W0\.2\s*$", t, re.M)
                if h:
                    return h.group(1), h.group(2), h.group(3)
                if t.strip():
                    return None
    except Exception:
        return None
    return None


def fine(ev, base, eir):
    """SubagentStop (CR-054, D-054-6): scrive `fine_agente` accanto alla `run` dell'avvio. Non respinge mai."""
    ap = os.path.join(eir, "ambiente.jsonl")
    righe = []
    try:
        with open(ap, encoding="utf-8") as f:
            for l in f:
                try:
                    righe.append(json.loads(l))
                except Exception:
                    pass
    except OSError:
        return 0
    finite = collections.Counter(e.get("id") for e in righe if e.get("evento") == "fine_agente" and e.get("id"))
    visti, aperte = collections.Counter(), []
    for e in righe:      # una fine chiude una sola run, anche se due run hanno lo stesso id (registrazioni di versioni precedenti)
        if e.get("tipo") != "run": continue
        visti[e.get("id")] += 1
        if visti[e.get("id")] > finite[e.get("id")]: aperte.append(e)
    h = intestazione_della_trascrizione(ev.get("agent_transcript_path") or "")
    tipo = str(ev.get("agent_type") or "")
    run, come = None, "nessuno"
    if h:
        c = [e for e in aperte if (e.get("profilo"), e.get("wp"), e.get("task")) == h]
        if c:
            run, come = c[0], "intestazione"
    if run is None and tipo:
        c = [e for e in aperte if e.get("profilo") == tipo]
        if c:
            run, come = c[0], "tipo_agente"
    t = ora()
    d = {"evento": "fine_agente", "fonte": "ambiente", "data": t, "id": (run or {}).get("id"), "profilo": (run or {}).get("profilo") or (h[0] if h else tipo or None),
         "wp": (run or {}).get("wp") or (h[1] if h else None), "task": (run or {}).get("task") or (h[2] if h else None), "agent_id": ev.get("agent_id"), "abbinamento": come}
    if run:
        try:
            d["durata_s"] = int((datetime.strptime(t, "%Y-%m-%dT%H:%M:%SZ") - datetime.strptime(run.get("data"), "%Y-%m-%dT%H:%M:%SZ")).total_seconds())
        except Exception:
            pass
    with open(ap, "a", encoding="utf-8") as f:
        f.write(json.dumps(d, ensure_ascii=False) + "\n")
    return 0


def main():
    if sys.argv[1:] == ["--version"]:
        print(f"registra_agente.py {__version__}")
        return 0
    grezzo = sys.stdin.read()
    try:
        ev = json.loads(grezzo)
    except Exception:
        if "SubagentStop" in grezzo:      # un evento illeggibile che si dichiara SubagentStop non respinge: il codice 2 impedirebbe all'agente di fermarsi
            sys.stderr.write("fine dell'agente non registrata: evento non leggibile\n")
            return 0
        sys.stderr.write("Controllo dell'ambiente: evento non leggibile; avvio non consentito.\n")
        return 2
    if not isinstance(ev, dict):
        sys.stderr.write("Controllo dell'ambiente: evento non leggibile; avvio non consentito.\n")
        return 2
    if ev.get("hook_event_name") == "SubagentStop":      # CR-054, D-054-6: la fine non respinge mai (il codice 2 impedirebbe all'agente di fermarsi)
        try:
            base = root()
            eir = os.path.join(base, "eiraman")
            return fine(ev, base, eir) if os.path.isdir(eir) else 0
        except Exception as ex:
            sys.stderr.write(f"fine dell'agente non registrata ({ex.__class__.__name__}: {ex})\n")
            return 0
    if ev.get("tool_name") not in ("Agent", "Task"):
        return 0
    base = root()
    eir = os.path.join(base, "eiraman")
    if not os.path.isdir(eir):
        return 0
    return pre(ev, base, eir)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except SystemExit:
        raise
    except Exception as ex:            # un controllo che si rompe non lascia passare l'avvio
        sys.stderr.write(f"Controllo dell'ambiente non eseguito ({ex.__class__.__name__}: {ex}); avvio non consentito.\n")
        sys.exit(2)
