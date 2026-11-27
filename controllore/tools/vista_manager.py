#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
# SPDX-License-Identifier: Apache-2.0
# Earlier copies distributed up to version 0.3.x under the MIT licence remain available under that licence.
"""Vista del Manager · Eiraman

Legge eiraman/stato.json (e, se presenti, eiraman/registro.jsonl, eiraman/ambiente.jsonl e il passo corrente che calcola
`passo.py`) e genera eiraman/vista/index.html: una pagina autonoma, senza rete né dipendenze,
che il Coordinatore AI fa aprire al Manager umano nel pannello del browser
di Claude Code o di Codex. La pagina mostra fasi e consegne, non i Work Package.
La rigenerano l'hook di avvio, `fine_turno.py` a ogni fine turno, `consegna.py` e ogni comando di `passo.py` che scrive.

Uso:  python3 tools/vista_manager.py [cartella_progetto]
Stampa il percorso assoluto della pagina generata.
"""
import html, json, os, sys

__version__ = "0.3.1"
from datetime import date, datetime, timezone
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)   # con python3 -I la cartella dello script non è nel percorso

L = {
 "it": dict(title="Vista del Manager", proj="Progetto", phase="Fase", cls="Classe", lvl="Livello", cycle="Ciclo",
   review="revisione", updated="Aggiornato", bad="Prima le cattive notizie", none_bad="Nessuna cattiva notizia registrata.",
   dos="Decisioni per te", none_do="Nessuna decisione in attesa.", deadline="Scadenza", rec="Raccomandazione",
   ifnot="Se non rispondi", options="Opzioni", decided="Decise", budget="Budget", spent="speso", cap="tetto",
   unknown="esecuzioni senza importo misurato", alert80="Avviso: superato l'80% del tetto.", block100="Tetto raggiunto: nessun nuovo lavoro.",
   pk="Pacchetti di lavoro", tech="Stato tecnico", acc="Accettazione", pub="Pubblicazione", ev="Evidenza",
   deliv="Consegnato in questo ciclo", next="Proposta per il ciclo successivo", risks="Rischi", vision="Visione",
   missing="mancante", nav_view="Vista", nav_docs="Documenti di progetto", docs_title="Documenti di progetto", docs_hint="Documenti strategici e manageriali del progetto. I documenti tecnici restano agli agenti.", strategic="Strategici", managerial="Manageriali", absent="non ancora prodotto", refused="non mostrato: percorso non ammesso", back="Torna ai documenti", d_mandato="Mandato", d_decisioni="Registro delle decisioni", d_piano="High Level Plan", d_arch="High Level Architectural View", d_rischi="Risk Log", d_exec="Executive Description", d_perf="Performance Analysis", d_ciclo="Revisione del ciclo", tree="Albero del progetto", tree_hint="Clicca un Work Package per vederne deliverable e squad. Sui rami: stima di costo per eseguirlo.", done_s="completato", prog_s="in corso", todo_s="da fare", est="Stima", actual="Costo effettivo", deliverable="Deliverable", squad="AI Squad", role="Ruolo", profile="Role Profile", model="Modello", reasoning="Ragionamento", desc="Descrizione", progress="Avanzamento", legend_done="Completati", legend_prog="In corso, con i controlli obbligatori superati sul totale", checks="controlli obbligatori superati", gov_share="Quota di governo", off_cat="Task fuori catalogo", of="su", unk="sconosciuta", no_den="avanzamento non dichiarato: mancano i controlli superati e il totale", auto_phase="Lavoro di costruzione avviato con una fase non chiusa", ph_disc="Scoperta", ph_design="Design e planning", auto_nophase="Pacchetti in corso o completati senza la fase dichiarata: non si può verificare che Scoperta e Design e planning siano chiusi.", legend_todo="Da fare", unknown_spend="Spesa non misurata: il tetto non è verificabile.", auto_late="Decisione scaduta senza risposta", auto_80="La spesa ha superato l'80% del tetto.", auto_100="La spesa ha raggiunto il tetto: nessun nuovo lavoro.", auto_missing="Decisione incompleta (mancano scadenza o effetto della mancata risposta)",
   foot="Pagina generata dal Coordinatore AI dal registro del progetto. Per rispondere a una decisione scrivi nella chat della sessione.",
   rp_title="Role Profile attivati dal Coordinatore", rp_hint="I ruoli AI che il Coordinatore ha attivato per eseguire il progetto, con il motore usato e il lavoro svolto.", rp_qual="Qualificazione", rp_tasks="Compiti", rp_wp="Work Package", rp_runs="Esecuzioni", rp_none="Nessun Role Profile registrato.",
   expired="scaduta", today="oggi", days="giorni", do_count="Do in questo ciclo", ref="riferimento", runs="Esecuzioni registrate", no_reg="Registro delle esecuzioni non presente.",
   mode="Controlli di sicurezza", mode_block="bloccante: fermano il lavoro quando trovano un rischio", mode_info="informativa: annotano i rischi nel Security Report, di cui rispondi tu", mode_none="modalità non registrata",
   d_sr="Security Report", sr_link="Leggi il Security Report", sr_date="aggiornato al", cls_sr="nel Security Report",
   auto_nomode="La modalità dei controlli di sicurezza non è registrata: il mandato deve riportarla.", auto_nosr="Modalità informativa: il Security Report corrente non è disponibile nella cartella del progetto.", auto_noreg="Manca il registro delle esecuzioni: non si sa chi ha lavorato, con quale modello e a che costo.", auto_nowp="Pacchetti avviati o completati senza nessun agente avviato dall'ambiente (lavoro fatto dal Coordinatore AI o non registrato)", auto_disc="Scoperta dichiarata chiusa, o lavoro successivo avviato, senza questi ruoli obbligatori", auto_ridotta="Il registro riporta una Scoperta «ridotta»: il metodo non la prevede.", auto_norai="Costruzione avviata senza nessuna esecuzione del Revisore AI.", auto_manual="Le esecuzioni sono registrate a mano, senza il controllo dell'ambiente: la Vista non può verificare chi ha lavorato.", auto_stallo="Il Coordinatore AI si è fermato senza motivo al passo", ),
 "en": dict(title="Manager view", proj="Project", phase="Phase", cls="Class", lvl="Level", cycle="Cycle",
   review="review", updated="Updated", bad="Bad news first", none_bad="No bad news recorded.",
   dos="Decisions for you", none_do="No decision pending.", deadline="Deadline", rec="Recommendation",
   ifnot="If you do not answer", options="Options", decided="Decided", budget="Budget", spent="spent", cap="cap",
   unknown="runs with no measured amount", alert80="Warning: over 80% of the cap.", block100="Cap reached: no new work.",
   pk="Work packages", tech="Technical state", acc="Acceptance", pub="Publication", ev="Evidence",
   deliv="Delivered this cycle", next="Proposal for the next cycle", risks="Risks", vision="Vision",
   missing="missing", nav_view="View", nav_docs="Project documents", docs_title="Project documents", docs_hint="Strategic and managerial documents of the project. Technical documents stay with the agents.", strategic="Strategic", managerial="Managerial", absent="not produced yet", refused="not shown: path not allowed", back="Back to documents", d_mandato="Mandate", d_decisioni="Decision log", d_piano="High Level Plan", d_arch="High Level Architectural View", d_rischi="Risk Log", d_exec="Executive Description", d_perf="Performance Analysis", d_ciclo="Cycle review", tree="Project tree", tree_hint="Click a Work Package to see its deliverables and squad. On the branches: estimated cost to run it.", done_s="completed", prog_s="in progress", todo_s="to do", est="Estimate", actual="Actual cost", deliverable="Deliverables", squad="AI Squad", role="Role", profile="Role Profile", model="Model", reasoning="Reasoning", desc="Description", progress="Progress", legend_done="Completed", legend_prog="In progress, with mandatory checks passed over the total", checks="mandatory checks passed", gov_share="Governance share", off_cat="Tasks outside the catalogue", of="of", unk="unknown", no_den="progress not declared: checks passed and total are missing", auto_phase="Build work started with a phase not closed", ph_disc="Discovery", ph_design="Design and planning", auto_nophase="Packages in progress or completed without a declared phase: it cannot be checked that Discovery and Design and planning are closed.", legend_todo="To do", unknown_spend="Spend not measured: the cap cannot be checked.", auto_late="Decision overdue without an answer", auto_80="Spend is over 80% of the cap.", auto_100="Spend has reached the cap: no new work.", auto_missing="Incomplete decision (deadline or effect of no answer missing)",
   foot="Page generated by the AI Coordinator from the project registry. To answer a decision, write in the session chat.",
   rp_title="Role Profiles activated by the Coordinator", rp_hint="The AI roles the Coordinator activated to run the project, with the engine used and the work done.", rp_qual="Qualification", rp_tasks="Tasks", rp_wp="Work Packages", rp_runs="Runs", rp_none="No Role Profile recorded.",
   expired="overdue", today="today", days="days", do_count="Do this cycle", ref="reference", runs="Recorded runs", no_reg="No run log available.",
   mode="Security checks", mode_block="blocking: they stop the work when they find a risk", mode_info="informative: they record the risks in the Security Report, for which you answer", mode_none="mode not recorded",
   d_sr="Security Report", sr_link="Read the Security Report", sr_date="updated on", cls_sr="in the Security Report",
   auto_nomode="The mode of the security checks is not recorded: the mandate must state it.", auto_nosr="Informative mode: the current Security Report is not available in the project folder.", auto_noreg="The run log is missing: it is not known who worked, on which model and at what cost.", auto_nowp="Packages started or completed with no agent started by the environment (work done by the AI Coordinator or not recorded)", auto_disc="Discovery declared closed, or later work started, without these mandatory roles", auto_ridotta="The log records a «reduced» Discovery: the method does not provide for it.", auto_norai="Construction started with no run of the AI Reviewer.", auto_manual="Runs are recorded by hand, without the environment check: the View cannot verify who worked.", auto_stallo="The AI Coordinator stopped for no reason at step", ),
}

L["it"].update(
    phases="Fasi del progetto", phases_hint="Dove sta il lavoro, fase per fase. Le consegne e il loro stato, non i singoli pacchetti.",
    ph_done="completata", ph_prog="in corso", ph_todo="da fare", not_decided="non ancora deciso", deliv_phase="Consegne",
    closed_of="chiuse su prova", where="Dove siamo", step="Passo", working="Il Coordinatore AI sta lavorando.", waiting_for="In attesa di",
    unmeasured="non ancora misurata", measured="Misurata il", by_role="Spesa per ruolo", cls_nd="non ancora decisa", lvl_nd="non ancora deciso",
    cycle_from="iniziato il", review_at="revisione prevista", tech_s="Stato tecnico", acc_s="Accettazione", pub_s="Pubblicazione",
    auto_giudice="Giudice indipendente (K1): esito negativo", auto_norai_sc="Scoperta chiusa o portata al Manager senza la verifica del Revisore AI",
    auto_nowp_n="pacchetti avviati o completati senza nessun agente registrato dall'ambiente", auto_phase_n="Lavoro di costruzione avviato con una fase non chiusa",
    ph_names=["Scoperta", "Prova di fattibilità", "Design e planning", "Costruzione", "Consegna e accettazione"], role_k1="Giudice indipendente (K1)", not_declared="non dichiarato", role_coord="Coordinatore AI", role_interp="Interprete", checks_sum="Controlli obbligatori superati")
L["en"].update(
    phases="Project phases", phases_hint="Where the work is, phase by phase. Deliverables and their state, not individual packages.",
    ph_done="completed", ph_prog="in progress", ph_todo="to do", not_decided="not decided yet", deliv_phase="Deliverables",
    closed_of="closed on evidence", where="Where we are", step="Step", working="The AI Coordinator is working.", waiting_for="Waiting for",
    unmeasured="not measured yet", measured="Measured on", by_role="Spend by role", cls_nd="not decided yet", lvl_nd="not decided yet",
    cycle_from="started on", review_at="review planned", tech_s="Technical state", acc_s="Acceptance", pub_s="Publication",
    auto_giudice="Independent judge (K1): negative outcome", auto_norai_sc="Discovery closed or brought to the Manager without the AI Reviewer's check",
    auto_nowp_n="packages started or completed with no agent recorded by the environment", auto_phase_n="Build work started with a phase not closed",
    ph_names=["Discovery", "Proof of concept", "Design and planning", "Construction", "Delivery and acceptance"], role_k1="Independent judge (K1)", not_declared="not declared", role_coord="AI Coordinator", role_interp="Interpreter", checks_sum="Mandatory checks passed")

import re as _re
_CTRL = _re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")
def e(x):
    if x is None: return ""
    if isinstance(x, (dict, list)): x = json.dumps(x, ensure_ascii=False)
    return html.escape(_CTRL.sub("", str(x)))

def as_list(x):
    if x is None: return []
    if isinstance(x, list): return x
    return [x]

def as_dict(x, key="titolo"):
    if isinstance(x, dict): return x
    return {key: x}

def days_left(s):
    try:
        d = datetime.fromisoformat(str(s)[:10]).date()
        return (d - date.today()).days
    except Exception:
        return None

def money(v, cur):
    if v is None or v == "":
        return "?"
    try:
        return f"{float(v):,.2f} {cur}".replace(",", " ")
    except Exception:
        return str(v)

def mode_of(s):
    """Modalità della classificazione: «bloccante», «informativa» oppure None se non registrata o non riconosciuta."""
    m = " ".join(str(s.get("modalita") or s.get("mode") or "").lower().split())
    if m in ("bloccante", "blocking"): return "bloccante"
    if m in ("informativa", "informative"): return "informativa"
    return None

def sr_info(s):
    """(percorso relativo a eiraman/, data) della copia corrente del Security Report."""
    sr = s.get("security_report")
    if isinstance(sr, dict): return (str(sr.get("percorso") or "security-report.md"), sr.get("aggiornato"))
    if isinstance(sr, str) and sr.strip(): return (sr.strip(), None)
    return ("security-report.md", None)


def _slug(x):
    return "wp-" + (_re.sub(r"[^A-Za-z0-9_-]+", "-", str(x)).strip("-") or "x")

def _short(x, n):
    x = str(x or "")
    return x if len(x) <= n else x[:n - 1] + "…"

def _checks(p):
    """Controlli obbligatori superati e totale di un pacchetto in corso, oppure None se non dichiarati."""
    c = p.get("controlli")
    try:
        sup, tot = int(c["superati"]), int(c["totale"])
        return (max(0, min(sup, tot)), tot) if tot > 0 else None
    except Exception:
        return None

def _prog_label(p, pc):
    """Avanzamento con il denominatore: «4/10»; «?» se i controlli non sono dichiarati."""
    c = _checks(p)
    return f"{c[0]}/{c[1]}" if c else "?"

def _share(d, num, den, t, cur=None):
    """«X su Y (Z%)» da un dizionario {num, den}; «sconosciuta» se manca o non è misurata."""
    try:
        a, b = float(d[num]), float(d[den])
        if b <= 0: return t["unk"]
        fa, fb = (money(a, cur), money(b, cur)) if cur else (f"{a:g}", f"{b:g}")
        return f"{fa} {t['of']} {fb} ({100.0 * a / b:.0f}%)"
    except Exception:
        return t["unk"]

def _status(p):
    a = str(p.get("avanzamento") or "").strip().lower()
    if a in ("completato", "completata", "completed", "done", "chiuso", "chiuso su prova"): return "done", 100
    if a in ("da fare", "to do", "todo"): return "todo", 0
    if a:  # ogni altro valore dichiarato (in corso, da rivedere, sospeso, consegnato, …) è lavoro avviato e non chiuso
        c = _checks(p)  # il vecchio campo `percentuale` non dichiara il denominatore: non si mostra
        return "prog", (int(round(100.0 * c[0] / c[1])) if c else None)
    tec = " ".join(str(p.get("tecnico") or "").lower().split())
    if tec in ("chiuso su prova", "closed on evidence"): return "done", 100
    return "todo", 0

_PHASES = {"scoperta": 0, "discovery": 0, "poc": 1, "proof of concept": 1, "prova di fattibilità": 1,
           "design e planning": 2, "design and planning": 2, "design & planning": 2, "design e pianificazione": 2,
           "scale": 3, "accettazione ed esercizio": 4, "acceptance and operation": 4, "acceptance and operations": 4}

def phase_alerts(s, t):
    """Cattive notizie automatiche: pacchetti di costruzione avviati con Scoperta o Design e planning non chiusi."""
    pk = [as_dict(x) for x in as_list(s.get("pacchetti"))]
    active = [p for p in pk if _status(p)[0] in ("prog", "done")]
    if not active: return []
    def ph(p): return _PHASES.get(" ".join(str(p.get("fase") or "").lower().split()))
    out = [t["auto_nophase"]] if any(ph(p) is None for p in active) else []
    for need, later in ((0, 1), (2, 3)):
        of_phase = [p for p in pk if ph(p) == need]
        closed = bool(of_phase) and all(_status(p)[0] == "done" for p in of_phase)
        started = [p for p in active if ph(p) is not None and ph(p) >= later]
        if started and not closed:
            name = t["ph_disc"] if need == 0 else t["ph_design"]
            out.append(f"{t['auto_phase']}: {name}.")
    return out

RUOLI_SCOPERTA = [("facilitatore-design-thinking", "Facilitatore"), ("analista-funzionale", "analista funzionale"),
                  ("business-analyst", "Business Analyst"), ("ux-designer", "UX-UI designer"), ("user-persona", "User Persona"),
                  ("revisore-sicurezza", "revisore di sicurezza"), ("revisore-privacy", "revisore di privacy"), ("giudice-k1", "giudice K1")]

def leggi_jsonl(p):
    out = []
    try:
        with open(p, encoding="utf-8", errors="replace") as f:
            for line in f:
                try: d = json.loads(line)
                except Exception: continue
                if isinstance(d, dict): out.append(d)
    except OSError:
        pass
    return out

def leggi_eventi(reg):
    """(registro.jsonl: punti di controllo; ambiente.jsonl: esecuzioni, stalli, consumi). Le esecuzioni che contano sono quelle di
    ambiente.jsonl, che scrive solo l'hook; le righe `run` di registro.jsonl (kit precedenti) valgono solo se manca ambiente.jsonl."""
    r = leggi_jsonl(os.path.join(reg, "registro.jsonl"))
    a = leggi_jsonl(os.path.join(reg, "ambiente.jsonl"))
    if not any(_e_run(e) for e in a):       # ripiego: kit precedenti, righe `run` con `fonte: ambiente` in registro.jsonl
        vecchie = [e for e in r if _e_run(e) and e.get("fonte") == "ambiente"]
        a = a + vecchie
        r = [e for e in r if e not in vecchie]
    return r, a

def _e_run(e): return e.get("tipo") == "run" or e.get("evento") == "run"

def agent_alerts(s, reg, t, eventi=None):
    """Cattive notizie automatiche, calcolate dal registro: esito negativo del giudice K1, stallo del Coordinatore AI, Revisore AI
    mancante, lavoro non registrato dall'ambiente. Le esecuzioni sono quelle che registra l'ambiente (`ambiente.jsonl`): una voce
    di `squad` scritta a mano non conta."""
    pk = [as_dict(x) for x in as_list(s.get("pacchetti"))]
    avviati = [p for p in pk if _status(p)[0] in ("prog", "done")]
    def ph(p): return _PHASES.get(" ".join(str(p.get("fase") or "").lower().split()))
    per_wp, ruoli, nomi, manuali, out = {}, set(), [], False, []
    r, a = eventi if eventi else leggi_eventi(reg)
    have = bool(r or a) or os.path.exists(os.path.join(reg, "registro.jsonl"))
    tutti = r + a
    for ev in tutti:
        nomi.append(str(ev.get("evento") or ""))
        if _e_run(ev):
            if ev.get("fonte") == "ambiente":
                per_wp.setdefault(str(ev.get("wp")), set()).add(str(ev.get("profilo"))); ruoli.add(str(ev.get("profilo")))
            elif ev.get("fonte") == "manuale": manuali = True
    # stallo: vale finché un evento successivo (un'esecuzione o un punto di controllo) non lo chiude
    stalli = [e for e in a if e.get("evento") == "stallo"]
    if stalli:
        ult = stalli[-1]
        dopo = [e for e in tutti if str(e.get("data") or "") > str(ult.get("data") or "") and e.get("evento") not in ("stallo", "consumi")]
        if not dopo:
            out.append(f'{t["auto_stallo"]} {ult.get("passo", "?")}' + (f' ({ult.get("nome")})' if ult.get("nome") else "") + (f': {ult.get("mancante")}' if ult.get("mancante") else "") + (f' · {ult.get("data")}' if ult.get("data") else ""))
    giudizi = [e for e in r if e.get("evento") == "esito_giudice"]
    if giudizi:
        u = giudizi[-1]
        if str(u.get("esito", "")).strip().lower().startswith(("non", "neg", "fail")):
            out.append(f'{t["auto_giudice"]}: {u.get("esito")}' + (f' · {u.get("data")}' if u.get("data") else "") + f' ({len(giudizi)})')
    if "giudice-k1" in ruoli and "revisore-ai" not in ruoli and ("decisione_scoperta" in nomi or "mandato_approvato" in nomi):
        out.append(t["auto_norai_sc"])
    if not avviati: return out
    if not have: return [t["auto_noreg"]] + out
    if manuali and not ruoli:    # ambiente senza hook (Codex): è un limite, non lavoro mancante
        return [t["auto_manual"]] + out
    senza = [str(p.get("id")) for p in avviati if not per_wp.get(str(p.get("id"))) and p.get("tipo") != "coordinamento"]
    if senza: out.append(f'{t["auto_nowp_n"]}: {len(senza)}.')
    disc = [p for p in pk if ph(p) == 0]
    if any(_status(p)[0] == "done" for p in disc) or any(ph(p) is not None and ph(p) >= 1 for p in avviati):
        visti = set(ruoli)
        manca = [nome for rid, nome in RUOLI_SCOPERTA if not any(v == rid or v.startswith(rid + "-") for v in visti)]
        if manca: out.append(t["auto_disc"] + ": " + ", ".join(manca) + ".")
    if any("ridott" in x.lower() for x in nomi) or any("ridott" in str(p.get("titolo") or "").lower() for p in disc):
        out.append(t["auto_ridotta"])
    if any(ph(p) is not None and ph(p) >= 3 for p in avviati) and "revisore-ai" not in ruoli:
        out.append(t["auto_norai"])
    return out

def notizie_manuali(s, eventi):
    """Cattive notizie scritte a mano in stato.json: stringhe, oppure oggetti {testo, data, chiusa_da: [nomi di eventi]}. Un oggetto vale
    finché non c'è un evento di quei nomi più recente della sua data (senza data, finché non c'è un evento di quel nome)."""
    out = []
    for x in as_list(s.get("cattive_notizie")):
        if x in (None, ""): continue
        if isinstance(x, dict):
            testo, data, chiusa = x.get("testo") or x.get("titolo"), str(x.get("data") or ""), set(as_list(x.get("chiusa_da")))
            if not testo or x.get("chiusa") is True: continue
            if any(e.get("evento") in chiusa and str(e.get("data") or "") > data for e in eventi): continue
            out.append(testo)
        else:
            # stringa scritta a mano, senza data: si chiude con l'evento che la risolve (`LEGACY_CHIUSURE`)
            if any(rx.search(str(x)) and any(e.get("evento") in nomi for e in eventi) for rx, nomi in LEGACY_CHIUSURE): continue
            out.append(x)
    return out

EVENTI_DECISIONE = {"modalita_classificazione": "Modalità dei controlli di sicurezza", "mandato_approvato": "Mandato",
                    "approvazione_design": "Design e planning", "modello_giudice": "Modello del giudice indipendente (K1)",
                    "decisione_scoperta": "Esito della Scoperta non convergente"}
LEGACY_CHIUSURE = ((_re.compile(r"Do in attesa|in attesa di una decisione", _re.I), ("approvazione_do", "risposta_manager")),
                   (_re.compile(r"in correzione|correzione in corso", _re.I), ("esito_giudice",)))

def decisioni_registro(evs):
    """Decisioni del Manager che il registro riporta: `approvazione_do` e `risposta_manager` con una decisione o una domanda;
    una correzione sostituisce le parole dell'evento che corregge."""
    voci, per_msg = [], {}
    for ev in evs:
        nome = ev.get("evento")
        if nome == "risposta_manager" and ev.get("correzione_di"):
            v = per_msg.get(str(ev.get("messaggio")))
            if v is not None and (ev.get("parole_del_manager_complete") or ev.get("parole_del_manager")):
                v["esito"] = ev.get("parole_del_manager_complete") or ev.get("parole_del_manager")
            continue
        if nome in EVENTI_DECISIONE:
            titolo, esito = EVENTI_DECISIONE[nome], next((ev.get(k) for k in ("parole_del_manager", "parole", "citazione", "scelta_manager", "modello", "scelta", "modalita", "esito") if ev.get(k)), None)
            if not esito: continue
        elif nome == "approvazione_do":
            titolo, esito = ev.get("do") or ev.get("titolo"), ev.get("parole_del_manager")
        elif nome == "risposta_manager" and (ev.get("decisione") or ev.get("domanda")) and not ev.get("non_approvato"):
            titolo, esito = ev.get("domanda") or ev.get("decisione"), ev.get("decisione") or ev.get("parole_del_manager_complete") or ev.get("parole_del_manager")
        else:
            continue
        m = _re.search(r"risposta-(\d+)", str(ev.get("riferimento") or ""))
        v = {"id": f"R-{m.group(1)}" if m else "", "titolo": titolo, "esito": esito}
        voci.append(v)
        if ev.get("messaggio") is not None: per_msg[str(ev.get("messaggio"))] = v
    return voci

_ROOT = None  # cartella del progetto, impostata da main()

def _passo(root):
    """Passo corrente come lo calcola `passo.py` (sola lettura); None se non calcolabile o se il progetto non è aperto."""
    try:
        import passo
        a = passo.analizza(root)
        return a if a.get("n", 0) >= 1 else None
    except Exception:
        return None

def _profilo(root, pid):
    try:
        import passo
        prof, _ = passo.trova_profilo(root, pid)
        return prof, (passo.modello_del_ruolo(root, prof) if prof else (None, None, None))
    except Exception:
        return None, (None, None, None)

def nome_ruolo(root, pid, t):
    if pid == "giudice-k1": return t["role_k1"]
    if pid in ("coordinator", "Coordinatore AI"): return t["role_coord"]
    if pid in ("sessione", "Interprete"): return t["role_interp"]
    prof, _ = _profilo(root, pid)
    return (prof or {}).get("nome") or pid

def build_profili(s, t, runs=None):
    """Una sola tabella dei ruoli. Con le esecuzioni dell'ambiente: nome leggibile, modello, ragionamento (dalla mappa del livello del
    ruolo), compiti ed esecuzioni. Senza (progetti senza il controllo dell'ambiente): stato.profili_attivi o le squad dei pacchetti."""
    ps = {}
    for r_ in (runs or []):
        d = ps.setdefault(str(r_.get("profilo")), {"modelli": [], "compiti": [], "n": 0})
        d["n"] += 1
        if r_.get("modello") and r_["modello"] not in d["modelli"]: d["modelli"].append(r_["modello"])
        if r_.get("task") and r_["task"] not in d["compiti"]: d["compiti"].append(r_["task"])
    att = {str(m.get("profilo")): m for m in (as_dict(x, "ruolo") for x in as_list(s.get("profili_attivi")))}
    rows = []
    if ps:
        for pid, d in ps.items():
            prof, (liv, mod, eff) = _profilo(_ROOT, pid)
            cat = {c.get("id"): c.get("task") for c in (prof or {}).get("catalogo", []) if isinstance(c, dict)}
            comp = "".join(f'<span title="{e(cat.get(c, ""))}">{e(c)}</span> ' for c in sorted(d["compiti"])) or "—"
            rows.append(f'<tr><td><b>{e(nome_ruolo(_ROOT, pid, t))}</b></td><td>{e(pid)}</td>'
                        f'<td>{e((att.get(pid) or {}).get("qualificazione") or (prof or {}).get("stato") or "—")}</td>'
                        f'<td>{e(", ".join(d["modelli"]) or "—")}</td><td>{e(eff or t["not_declared"])}</td><td>{comp}</td><td>{d["n"]}</td></tr>')
    else:
        rp = list(att.values())
        if not rp:
            acc = {}
            for p in (as_dict(x) for x in as_list(s.get("pacchetti"))):
                for m in (as_dict(x, "ruolo") for x in as_list(p.get("squad"))):
                    k = (str(m.get("ruolo")), str(m.get("profilo")), str(m.get("modello")))
                    acc.setdefault(k, {"ruolo": m.get("ruolo"), "profilo": m.get("profilo"), "modello": m.get("modello"), "ragionamento": m.get("ragionamento")})
            rp = list(acc.values())
        for m in rp:
            rows.append(f'<tr><td><b>{e(m.get("ruolo"))}</b></td><td>{e(m.get("profilo"))}</td><td>{e(m.get("qualificazione") or "—")}</td>'
                        f'<td>{e(m.get("modello"))}</td><td>{e(m.get("ragionamento") or t["not_declared"])}</td>'
                        f'<td>{e(", ".join(map(str, as_list(m.get("compiti")))) or "—")}</td>'
                        f'<td>{e(m.get("esecuzioni") if m.get("esecuzioni") not in (None, "") else "—")}</td></tr>')
    if not rows:
        return f'<section class="card"><h2>{e(t["rp_title"])}</h2><p class="muted">{e(t["rp_none"])}</p></section>'
    return (f'<section class="card"><h2>{e(t["rp_title"])}</h2><p class="muted">{e(t["rp_hint"])}</p><div class="tbl"><table><thead><tr>'
            f'<th>{e(t["role"])}</th><th>{e(t["profile"])}</th><th>{e(t["rp_qual"])}</th><th>{e(t["model"])}</th><th>{e(t["reasoning"])}</th>'
            f'<th>{e(t["rp_tasks"])}</th><th>{e(t["rp_runs"])}</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div></section>')

_STEP_FASE = {0: 0, 1: 0, 2: 0, 3: 0, 4: 0, 5: 0, 6: 1, 7: 2, 8: 3, 9: 4}

def _agg(pks, campo, t):
    v = []
    for p in pks:
        x = str(p.get(campo) or "").strip()
        if x and x not in v: v.append(x)
    return ", ".join(v) or t["not_decided"]

def build_fasi(s, t, a):
    """Fasi con consegne e avanzamento. Lo stato di ogni fase viene dal passo corrente (`passo.py`) se il progetto è aperto con il kit,
    altrimenti dai pacchetti di stato.json; i pacchetti non compaiono per nome."""
    pk = [as_dict(x) for x in as_list(s.get("pacchetti"))]
    cur = None
    if a:
        cur = 5 if a["n"] == 10 else _STEP_FASE.get(a["n"])
    out = []
    for i, nome in enumerate(t["ph_names"]):
        pks = [p for p in pk if _PHASES.get(" ".join(str(p.get("fase") or "").lower().split())) == i]
        if cur is not None: st = "done" if i < cur else ("prog" if i == cur else "todo")
        elif pks: st = "done" if all(_status(p)[0] == "done" for p in pks) else ("prog" if any(_status(p)[0] in ("prog", "done") for p in pks) else "todo")
        else: st = "todo"
        lab = {"done": t["ph_done"], "prog": t["ph_prog"], "todo": t["ph_todo"]}[st]
        det = ""
        if pks:
            ch = sum(1 for p in pks if _status(p)[0] == "done")
            det += f'<p class="meta"><span class="lbl">{e(t["deliv_phase"])}:</span> {ch} / {len(pks)} {e(t["closed_of"])}</p>'
            cs = [_checks(p) for p in pks if _checks(p)]
            if cs: det += f'<p class="meta"><span class="lbl">{e(t["checks_sum"])}:</span> {sum(c[0] for c in cs)} / {sum(c[1] for c in cs)}</p>'
            dl = "".join(f'<li><span class="dot {_status(p)[0]}"></span>{e(d)}</li>' for p in pks for d in as_list(p.get("deliverable")))
            if dl: det += f"<ul>{dl}</ul>"
            det += (f'<p class="meta muted">{e(t["tech_s"])}: {e(_agg(pks, "tecnico", t))} · {e(t["acc_s"])}: {e(_agg(pks, "accettazione", t))}'
                    f' · {e(t["pub_s"])}: {e(_agg(pks, "pubblicazione", t))}</p>')
        out.append(f'<div class="fase {st}"><p><span class="dot {st}"></span><b>{e(nome)}</b> <span class="muted">· {e(lab)}</span></p>{det}</div>')
    return (f'<section class="card"><h2>{e(t["phases"])}</h2><p class="muted">{e(t["phases_hint"])}</p><div class="fasi">{"".join(out)}</div></section>')

DEFAULT_DOCS = [("mandato.md", "d_mandato", "strategico"), ("architettura.md", "d_arch", "manageriale"),
                ("piano.md", "d_piano", "manageriale"), ("decisioni.md", "d_decisioni", "manageriale"),
                ("rischi.md", "d_rischi", "manageriale"), ("executive.md", "d_exec", "manageriale"),
                ("performance.md", "d_perf", "manageriale")]
_BLOCKED = ("registro.jsonl", "stato.json")

def _safe_rel(reg, rel):
    """Percorso relativo dentro eiraman/, mai fuori, mai file operativi."""
    rel = str(rel or "").replace("\\", "/").strip()
    if not rel or rel.startswith("/") or _re.match(r"^[A-Za-z]:", rel) or "://" in rel: return None
    full = os.path.realpath(os.path.join(reg, rel))
    base = os.path.realpath(reg)
    if not full.startswith(base + os.sep): return None
    r = os.path.relpath(full, base).replace(os.sep, "/")
    rl = r.lower()
    if rl in _BLOCKED or rl.startswith(("evidenze/", "vista/")) or rl in ("evidenze", "vista"): return None
    return r

_REG = None  # cartella eiraman/ del progetto, impostata da main()

def _local(href):
    """Destinazione locale ammessa (relativa a eiraman/) oppure None."""
    from urllib.parse import unquote
    dec = html.unescape(href)
    for _ in range(10):
        nxt = unquote(dec)
        if nxt == dec: break
        dec = nxt
    else:
        return None
    if "\x00" in dec: return None
    dec = dec.split("#", 1)[0].split("?", 1)[0]
    if not dec or _re.match(r"^[a-z][a-z0-9+.-]*:", dec, _re.I) or dec.startswith(("/", "\\")): return None
    return _safe_rel(_REG, dec) if _REG else None

def _q(r):
    from urllib.parse import quote
    return quote(r, safe="/")

def _inline(x):
    x = e(x)
    tok = []
    def keep(s):
        tok.append(s); return f"\x00{len(tok) - 1}\x00"
    def img(m):
        alt, src = m.group(1), m.group(2)
        r = _local(src)
        return keep(f'<img alt="{alt}" src="../../{_q(r)}">') if r else alt
    x = _re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", img, x)
    def lnk(m):
        txt, href = m.group(1), m.group(2)
        if "\x00" in href: return txt
        if _re.match(r"^https?://", html.unescape(href), _re.I): return keep(f'<a href="{href}" rel="noopener">') + txt + keep("</a>")
        r = _local(href)
        if not r: return txt
        dest = _DOCMAP.get(r) if r.lower().endswith(".md") else None
        if r.lower().endswith(".md") and not dest: return txt
        return keep(f'<a href="{e(dest) if dest else "../../" + _q(r)}">') + txt + keep("</a>")
    x = _re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lnk, x)
    x = _re.sub(r"`([^`]+)`", r"<code>\1</code>", x)
    x = _re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", x)
    x = _re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<i>\1</i>", x)
    return _re.sub(r"\x00(\d+)\x00", lambda m: tok[int(m.group(1))], x)

_DOCMAP = {}  # percorso relativo .md -> nome della pagina generata

def _doc_page(rel):
    return _re.sub(r"[^A-Za-z0-9_-]+", "-", rel[:-3] if rel.endswith(".md") else rel).strip("-") + ".html"

def md_to_html(src):
    out, para, lst, tbl, code = [], [], None, [], None
    def flush():
        nonlocal para, lst, tbl
        if para: out.append("<p>" + _inline(" ".join(para)) + "</p>"); para = []
        if lst: out.append(f"<{lst[0]}>" + "".join(f'<li class="i{d}">{_inline(i)}</li>' for d, i in lst[1]) + f"</{lst[0]}>"); lst = None
        if tbl:
            rows = [[c.strip() for c in r.strip().strip("|").split("|")] for r in tbl if not _re.match(r"^\s*\|?[\s:|-]+\|?\s*$", r)]
            if rows:
                h = "".join(f"<th>{_inline(c)}</th>" for c in rows[0])
                b = "".join("<tr>" + "".join(f"<td>{_inline(c)}</td>" for c in r) + "</tr>" for r in rows[1:])
                out.append(f'<div class="tbl"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>')
            tbl = []
    for line in src.splitlines():
        if code is not None:
            if line.strip().startswith("```"): out.append("<pre>" + e("\n".join(code)) + "</pre>"); code = None
            else: code.append(line)
            continue
        if line.strip().startswith("```"): flush(); code = []; continue
        m = _re.match(r"^(#{1,4})\s+(.*)$", line)
        if m: flush(); n = min(4, len(m.group(1)) + 1); out.append(f"<h{n}>{_inline(m.group(2))}</h{n}>"); continue
        if line.strip().startswith("|"): 
            if para or lst: flush()
            tbl.append(line); continue
        elif tbl: flush()
        m = _re.match(r"^(\s*)([-*]|\d+[.)])\s+(.*)$", line)
        if m:
            kind = "ol" if m.group(2)[0].isdigit() else "ul"
            if para: flush()
            if lst is None: lst = (kind, [])
            lst[1].append((min(3, len(m.group(1)) // 2), m.group(3))); continue
        if not line.strip(): flush(); continue
        if lst and line.startswith("  "): d, i = lst[1][-1]; lst[1][-1] = (d, i + " " + line.strip()); continue
        if lst: flush()
        para.append(line.strip())
    if code is not None: out.append("<pre>" + e("\n".join(code)) + "</pre>")
    flush()
    return "".join(out)

def collect_docs(s, reg, t):
    items = []
    declared = as_list(s.get("documenti"))
    if declared:
        for d in declared:
            d = as_dict(d, "percorso")
            items.append((d.get("percorso"), str(d.get("titolo") or d.get("percorso") or ""), str(d.get("livello") or "manageriale").lower(), d.get("nota")))
    else:
        for rel, key, lvl in DEFAULT_DOCS: items.append((rel, t[key], lvl, None))
        cdir = os.path.join(reg, "ciclo")
        if os.path.isdir(cdir):
            for f in sorted(os.listdir(cdir), reverse=True):
                if f.endswith(".md"): items.append((f"ciclo/{f}", f'{t["d_ciclo"]} · {f[:-3]}', "manageriale", None))
    if mode_of(s) == "informativa":
        srel = sr_info(s)[0]
        known = {_safe_rel(reg, x[0]) for x in items}
        if _safe_rel(reg, srel) is None or _safe_rel(reg, srel) not in known:
            items.insert(1, (srel, t["d_sr"], "manageriale", None))
    res = []
    for rel, title, lvl, nota in items:
        r = _safe_rel(reg, rel)
        ok = bool(r) and os.path.isfile(os.path.join(reg, r))
        res.append(dict(refused=not r, rel=r or str(rel or ""), title=title, lvl="strategico" if lvl.startswith(("strateg",)) else "manageriale",
                        nota=nota, ok=ok, date=(date.fromtimestamp(os.path.getmtime(os.path.join(reg, r))).isoformat() if ok else None)))
    return res

def main():
    if sys.argv[1:] == ["--version"]:
        print(f"vista_manager.py {__version__}"); return
    root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
    reg = os.path.join(root, "eiraman")
    global _REG, _ROOT
    _REG, _ROOT = reg, root
    src = os.path.join(reg, "stato.json")
    if not os.path.exists(src):
        sys.exit(f"Manca {src}: il Coordinatore AI deve crearlo (vedi STATO.md).")
    try:
        s = json.load(open(src, encoding="utf-8"))
    except Exception as ex:
        sys.exit(f"{src} non è un JSON valido ({ex.__class__.__name__}): correggilo secondo STATO.md.")
    if not isinstance(s, dict):
        sys.exit(f"{src} deve contenere un oggetto JSON (vedi STATO.md).")
    lang = s.get("lingua") if isinstance(s.get("lingua"), str) and s.get("lingua") in L else "it"
    t = L[lang]

    eventi = leggi_eventi(reg)
    ev_reg, ev_amb = eventi
    run_list = [x for x in ev_amb if _e_run(x)]
    runs = len(run_list) if (os.path.exists(os.path.join(reg, "registro.jsonl")) or os.path.exists(os.path.join(reg, "ambiente.jsonl"))) else None
    a_passo = _passo(root)
    if not mode_of(s):         # la modalità decisa dal Manager sta nel registro (`modalita_classificazione`)
        mm = [x for x in ev_reg if x.get("evento") == "modalita_classificazione" and x.get("modalita")]
        if mm: s["modalita"] = mm[-1]["modalita"]
    if not s.get("progetto"): s["progetto"] = os.path.basename(root)
    if not s.get("fase"):
        s["fase"] = t["ph_names"][_STEP_FASE.get(a_passo["n"], 4)] if a_passo else t["not_decided"]
    adesso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    b = s.get("budget") if isinstance(s.get("budget"), dict) else {}
    cur = b.get("valuta", "EUR")
    cap = b.get("tetto"); spent = b.get("speso")
    pct = None; bar_state = "unknown"
    try:
        fs = float(spent); fc = float(cap)
        if fc <= 0:
            pct, bar_state = (1.0, "stop") if fs > 0 else (0.0, "ok")
        else:
            pct = max(0.0, min(1.2, fs / fc))
            bar_state = "ok" if pct < 0.8 else ("warn" if pct < 1 else "stop")
    except Exception:
        pass

    bad = notizie_manuali(s, ev_reg + ev_amb)
    consumi = [x for x in ev_amb if x.get("evento") == "consumi"]

    md = mode_of(s)
    map_docs(collect_docs(s, reg, t))
    sr_rel_raw, sr_date = sr_info(s)
    sr_rel = _safe_rel(reg, sr_rel_raw)
    sr_page = _DOCMAP.get(sr_rel) if (md == "informativa" and sr_rel) else None
    sr_html = ""
    if sr_page:
        sr_html = (f'<a href="doc/{e(sr_page)}">{e(t["sr_link"])}</a>'
                   + (f' <span class="muted">· {e(t["sr_date"])} {e(sr_date)}</span>' if sr_date else ""))
    mode_txt = {"bloccante": t["mode_block"], "informativa": t["mode_info"]}.get(md, t["mode_none"])
    gate_cls = next((str(x.get("classe")) for x in reversed(ev_reg) if x.get("evento") == "gate_applicabilita" and x.get("classe")), None)
    if s.get("classe") not in (None, ""):
        cls_html = e(s.get("classe"))
    elif md == "informativa":
        base_cls = gate_cls or t["cls_nd"]
        cls_html = e(base_cls) + (f' (<a href="doc/{e(sr_page)}">{e(t["cls_sr"])}</a>)' if sr_page else "")
    else:
        cls_html = e(gate_cls or t["cls_nd"])
    lvl_txt = s.get("livello") if s.get("livello") not in (None, "") else t["lvl_nd"]

    dos_open, dos_done = [], []
    auto = phase_alerts(s, t)
    if md is None: auto.insert(0, t["auto_nomode"])
    elif md == "informativa" and not sr_page: auto.insert(0, t["auto_nosr"])
    auto.extend(agent_alerts(s, reg, t))
    dos_done.extend(decisioni_registro(ev_reg))
    for d in as_list(s.get("decisioni")):
        d = as_dict(d)
        st = str(d.get("stato") or "aperto").strip().lower()
        if st in ("deciso", "decided", "chiuso", "closed"):
            dos_done.append(d); continue
        dos_open.append(d)
        dl = days_left(d.get("scadenza"))
        if dl is not None and dl < 0 or st in ("scaduto", "overdue"):
            auto.append(f'{t["auto_late"]}: {d.get("id","")} {d.get("titolo","")}')
        if not d.get("scadenza") or not d.get("se_non_rispondi"):
            auto.append(f'{t["auto_missing"]}: {d.get("id","")} {d.get("titolo","")}')
    if bar_state == "warn": auto.append(t["auto_80"])
    if bar_state == "stop": auto.append(t["auto_100"])
    items = [f"<li>{e(x)}</li>" for x in bad] + [f'<li class="auto">{e(x)}</li>' for x in auto]
    bad_html = "".join(items) or f'<li class="muted">{e(t["none_bad"])}</li>'
    def do_card(d):
        dl = days_left(d.get("scadenza"))
        when = e(d.get("scadenza", "")) or f'<span class="late">{e(t["missing"])}</span>'
        if dl is not None:
            when += f' · <span class="{"late" if dl < 0 else ("soon" if dl <= 1 else "")}">' + (
                e(t["expired"]) if dl < 0 else (e(t["today"]) if dl == 0 else f"{dl} {e(t['days'])}")) + "</span>"
        opts = "".join(f'<li><b>{e(o.get("nome"))}</b> — {e(o.get("effetto"))}</li>' for o in (as_dict(x, "nome") for x in as_list(d.get("opzioni"))))
        return (f'<article class="do"><header><span class="id">{e(d.get("id"))}</span><h3>{e(d.get("titolo"))}</h3></header>'
                f'<p class="q">{e(d.get("domanda"))}</p>'
                + (f'<p class="lbl">{e(t["options"])}</p><ul class="opts">{opts}</ul>' if opts else "")
                + (f'<p><span class="lbl">{e(t["rec"])}:</span> {e(d.get("raccomandazione"))}</p>' if d.get("raccomandazione") else "")
                + f'<p class="meta"><span class="lbl">{e(t["deadline"])}:</span> {when}</p>'
                + f'<p class="meta"><span class="lbl">{e(t["ifnot"])}:</span> ' + (e(d.get("se_non_rispondi")) or f'<span class="late">{e(t["missing"])}</span>') + '</p>'
                + "</article>")
    dos_html = "".join(do_card(d) for d in dos_open) or f'<p class="muted">{e(t["none_do"])}</p>'
    done_html = "".join(f'<li>' + (f'<b>{e(d.get("id"))}</b> ' if d.get("id") else "") + f'{e(d.get("titolo"))} — {e(d.get("esito"))}</li>' for d in dos_done)

    cyc = s.get("ciclo") if isinstance(s.get("ciclo"), dict) else {}
    ndo = s.get("escalation_ciclo"); ref = s.get("indicatore_do", 3)
    risks = "".join(f"<li>{e(x)}</li>" for x in as_list(s.get("rischi")))
    deliv = "".join(f"<li>{e(x)}</li>" for x in as_list(s.get("consegne")))
    rev = cyc.get("revisione")
    cyc_txt = (f'{e(cyc.get("numero"))}' if cyc.get("numero") not in (None, "") else e(t["not_decided"])) + \
              (f' ({e(t["cycle_from"])} {e(cyc.get("inizio"))}' + (f', {e(t["review_at"])} {e(rev)}' if rev not in (None, "", "sconosciuta", "unknown") else "") + ")" if cyc.get("inizio") else "")
    if a_passo:
        att = a_passo["esito"][len("ATTESA "):] if a_passo["esito"].startswith("ATTESA") else None
        where_html = (f'<section class="card"><h2>{e(t["where"])}</h2><p>{e(t["step"])} {e(a_passo["n"])} · <b>{e(a_passo["nome"])}</b></p>'
                      f'<p class="muted">' + (f'{e(t["waiting_for"])} {e(att)}' if att else e(t["working"])) + "</p></section>")
    elif s.get("prossimo_ciclo"):
        where_html = f'<section class="card"><h2>{e(t["next"])}</h2><p>{e(s.get("prossimo_ciclo"))}</p></section>'
    else:
        where_html = ""
    per_ruolo = ""
    if consumi and consumi[-1].get("per_agente"):
        per_ruolo = ", ".join(f"{e(nome_ruolo(root, k, t))} {e(money(v, cur))}" for k, v in consumi[-1]["per_agente"].items() if v)
    spent_txt = e(money(spent, cur)) if isinstance(spent, (int, float)) else e(t["unmeasured"])

    page = f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t['title'])} · {e(s.get('progetto'))}</title>
<style>
:root{{--bg:#f5f7fa;--paper:#fff;--ink:#18202b;--muted:#566273;--rule:#dde3ea;--accent:#2f5f98;--warn:#9a6a12;--stop:#9b2c2c;--ok:#3e6470;color-scheme:light}}
@media (prefers-color-scheme:dark){{:root{{--bg:#0f141b;--paper:#151c25;--ink:#e6ebf1;--muted:#9aa6b5;--rule:#253040;--accent:#8fb4e6;--warn:#e0b768;--stop:#e9a0a0;--ok:#9fc0c9;color-scheme:dark}}}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 -apple-system,"Barlow","Helvetica Neue",Arial,sans-serif}}
.wrap{{max-width:1080px;margin:0 auto;padding:24px 16px 48px;display:grid;gap:20px}}
h1{{margin:0;font-size:26px}}h2{{margin:0 0 10px;font-size:18px}}h3{{margin:0;font-size:16px}}
.top{{display:flex;flex-wrap:wrap;gap:8px 18px;color:var(--muted);font-size:13px}}.top b{{color:var(--ink)}}
.card{{background:var(--paper);border:1px solid var(--rule);border-radius:10px;padding:16px 18px;min-width:0}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:20px}}
.bad{{border-left:4px solid var(--stop)}}.bad ul{{margin:0;padding-left:18px}}
.muted{{color:var(--muted)}}.lbl{{color:var(--muted);font-size:12px;text-transform:uppercase;letter-spacing:.05em}}
.do{{border:1px solid var(--rule);border-left:4px solid var(--accent);border-radius:8px;padding:12px 14px;margin-bottom:12px}}
.do header{{display:flex;gap:10px;align-items:baseline}}.do .id{{font:600 12px ui-monospace,Menlo,monospace;color:var(--accent)}}
.do .q{{font-weight:600;margin:8px 0}}.opts{{margin:4px 0 8px;padding-left:18px}}.meta{{margin:4px 0;font-size:14px}}
.late{{color:var(--stop);font-weight:600}}.soon{{color:var(--warn);font-weight:600}}
.bar{{height:14px;border-radius:7px;background:var(--rule);position:relative;overflow:hidden;margin:10px 0 6px}}
.bar i{{position:absolute;inset:0 auto 0 0;background:var(--ok)}}.bar.warn i{{background:var(--warn)}}.bar.stop i{{background:var(--stop)}}
.bar.unknown{{background:repeating-linear-gradient(45deg,var(--rule) 0 6px,transparent 6px 12px)}}.auto{{font-style:italic}}
.bar s{{position:absolute;top:0;bottom:0;width:2px;background:var(--ink);opacity:.5}}
table{{width:100%;border-collapse:collapse;font-size:14px}}th,td{{text-align:left;padding:8px 6px;border-bottom:1px solid var(--rule);vertical-align:top}}
th{{color:var(--muted);font-weight:600;font-size:12px;text-transform:uppercase;letter-spacing:.04em}}.ev{{word-break:break-word;color:var(--muted)}}
.legend{{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:13px;color:var(--muted)}}.legend span{{display:inline-flex;align-items:center;gap:6px}}
.dot{{display:inline-block;width:12px;height:12px;border-radius:50%;vertical-align:middle;margin-right:4px}}.dot.done{{background:var(--ok)}}.dot.prog{{background:var(--paper);border:3px solid var(--accent)}}.dot.todo{{border:2px dashed var(--muted)}}
.fasi{{display:grid;gap:8px;margin-top:12px}}.fase{{border:1px solid var(--rule);border-radius:8px;padding:8px 12px}}.fase p{{margin:4px 0}}.fase.prog{{border-color:var(--accent)}}.fase ul{{margin:4px 0;padding-left:18px;list-style:none}}
.nav{{display:flex;gap:18px;font-size:14px}}.nav a{{color:var(--accent)}}.doc h2,.doc h3,.doc h4{{margin:18px 0 8px}}.doc li.i1{{margin-left:20px}}.doc li.i2{{margin-left:40px}}.doc li.i3{{margin-left:60px}}.doc img{{max-width:100%;height:auto;background:#fff;border-radius:6px}}.doc pre{{overflow-x:auto;background:var(--bg);padding:10px;border-radius:6px}}.doclist li{{margin:6px 0}}.doclist .na{{color:var(--muted)}}
.mode{{margin:8px 0 0}}.mode a{{color:var(--accent)}}.tbl{{overflow-x:auto}}footer{{color:var(--muted);font-size:13px}}
</style></head><body><div class="wrap">
<nav class="nav"><b>{e(t['nav_view'])}</b><a href="documenti.html">{e(t['nav_docs'])}</a></nav>
<header><h1>{e(t['title'])} · {e(s.get('progetto'))}</h1>
<div class="top"><span>{e(t['phase'])}: <b>{e(s.get('fase'))}</b></span><span>{e(t['cls'])}: <b>{cls_html}</b></span>
<span>{e(t['lvl'])}: <b>{e(lvl_txt)}</b></span><span>{e(t['cycle'])}: <b>{cyc_txt}</b></span>
<span>{e(t['updated'])}: <b>{e(adesso)}</b></span></div>
<p class="mode"><span class="lbl">{e(t['mode'])}</span> <b>{e(mode_txt)}</b>{(' · ' + sr_html) if sr_html else ""}</p>
{f'<p class="muted">{e(t["vision"])}: {e(s.get("visione"))}</p>' if s.get("visione") else ""}</header>
<section class="card bad"><h2>{e(t['bad'])}</h2><ul>{bad_html}</ul></section>
<div class="grid">
<section class="card"><h2>{e(t['dos'])}</h2>{dos_html}
{f'<p class="lbl">{e(t["decided"])}</p><ul>{done_html}</ul>' if done_html else ""}
{f'<p class="muted">{e(t["do_count"])}: {e(ndo)} ({e(t["ref"])} {e(ref)})</p>' if ndo is not None else ""}</section>
<section class="card"><h2>{e(t['budget'])}</h2>
<p><b>{spent_txt}</b> {e(t['spent'])} · {e(t['cap'])} {e(money(cap, cur))}</p>
<div class="bar {bar_state}" role="img" aria-label="{e(t['budget'])}"><i style="width:{0 if pct is None else min(pct,1)*100:.0f}%"></i><s style="left:80%"></s></div>
{f'<p class="muted">{e(t["unknown_spend"])}</p>' if bar_state=="unknown" else ""}{f'<p class="muted">{e(t["measured"])} {e(b.get("misurato"))}. {per_ruolo and (e(t["by_role"]) + ": " + per_ruolo + ".")}</p>' if b.get("misurato") else ""}{f'<p class="soon">{e(t["alert80"])}</p>' if bar_state=="warn" else ""}{f'<p class="late">{e(t["block100"])}</p>' if bar_state=="stop" else ""}
{f'<p class="muted">{e(b.get("sconosciuto"))} {e(t["unknown"])}. {e(b.get("nota",""))}</p>' if b.get("sconosciuto") else (f'<p class="muted">{e(b.get("nota"))}</p>' if b.get("nota") else "")}
<p class="muted">{e(t['runs']) + ': ' + str(runs) if runs is not None else e(t['no_reg'])}</p>
<p class="muted">{e(t['gov_share'])}: {e(_share(cyc.get('quota_governo'), 'governo', 'totale', t, cur))} · {e(t['off_cat'])}: {e(_share(cyc.get('fuori_catalogo'), 'task', 'totale', t))}</p>
{f'<h2>{e(t["risks"])}</h2><ul>{risks}</ul>' if risks else ""}</section>
</div>
{build_profili(s, t, run_list)}
{build_fasi(s, t, a_passo)}
<div class="grid">
{f'<section class="card"><h2>{e(t["deliv"])}</h2><ul>{deliv}</ul></section>' if deliv else ""}
{where_html}
</div>
<footer>{e(t['foot'])}</footer>
</div></body></html>"""
    out_dir = os.path.join(reg, "vista"); os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "index.html")
    open(out, "w", encoding="utf-8").write(page)
    write_docs(s, reg, t, out_dir, page)
    print(out)

def map_docs(docs):
    """Nome della pagina generata per ogni documento presente: lo stesso in index.html e in documenti.html."""
    _DOCMAP.clear(); used = set()
    for d in docs:
        if d["ok"]:
            base = _doc_page(d["rel"])[:-5]; name = base + ".html"; k = 2
            while name.lower() in used: name = f"{base}-{k}.html"; k += 1
            used.add(name.lower()); _DOCMAP[d["rel"]] = name

def write_docs(s, reg, t, out_dir, page):
    head = page.split("<body>", 1)[0].replace(f"<title>", "<title>", 1)
    _tt = f"<title>{e(t['docs_title'])} · {e(s.get('progetto'))}</title>"
    head = _re.sub(r"<title>.*?</title>", lambda m: _tt, head, flags=_re.S)
    ddir = os.path.join(out_dir, "doc"); os.makedirs(ddir, exist_ok=True)
    for f in os.listdir(ddir):
        if f.endswith(".html"): os.remove(os.path.join(ddir, f))
    docs = collect_docs(s, reg, t)
    map_docs(docs)
    def li(d):
        if not d["ok"]:
            return f'<li class="na">{e(d["title"])} · {e(t["refused"] if d.get("refused") else t["absent"])}</li>'
        name = _DOCMAP[d["rel"]]
        body = md_to_html(open(os.path.join(reg, d["rel"]), encoding="utf-8", errors="replace").read())
        open(os.path.join(ddir, name), "w", encoding="utf-8").write(
            head.replace(f"<title>{e(t['docs_title'])}", f"<title>{e(d['title'])}") + "<body><div class=\"wrap\">"
            f'<nav class="nav"><a href="../index.html">{e(t["nav_view"])}</a><a href="../documenti.html">{e(t["back"])}</a></nav>'
            f'<article class="card doc"><p class="lbl">{e(d["title"])} · {e(d["date"])}</p>{body}</article></div></body></html>')
        return (f'<li><a href="doc/{e(name)}">{e(d["title"])}</a> <span class="muted">· {e(d["date"])}</span>'
                + (f'<br><span class="muted">{e(d["nota"])}</span>' if d.get("nota") else "") + "</li>")
    sect = ""
    for lvl, lab in (("strategico", t["strategic"]), ("manageriale", t["managerial"])):
        its = "".join(li(d) for d in docs if d["lvl"] == lvl)
        if its: sect += f'<section class="card"><h2>{e(lab)}</h2><ul class="doclist">{its}</ul></section>'
    open(os.path.join(out_dir, "documenti.html"), "w", encoding="utf-8").write(
        head + '<body><div class="wrap">'
        f'<nav class="nav"><a href="index.html">{e(t["nav_view"])}</a><b>{e(t["nav_docs"])}</b></nav>'
        f'<header><h1>{e(t["docs_title"])} · {e(s.get("progetto"))}</h1><p class="muted">{e(t["docs_hint"])}</p></header>'
        f'{sect}<footer>{e(t["foot"])}</footer></div></body></html>')

if __name__ == "__main__":
    main()
