#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
# SPDX-License-Identifier: Apache-2.0
"""Condizione di fine turno del Coordinatore AI · Eiraman

Hook `Stop` di Claude Code (configurato in `.claude/settings.json` del kit). Impedisce al Coordinatore AI di finire il turno
senza motivo: il turno può finire solo se aspetta una risposta del Manager umano (domanda registrata con `passo.py --domanda`),
la consegna di un agente avviato, oppure il lavoro è finito. Lo decide `passo.py` (le stesse regole che il Coordinatore AI legge).
Non blocca il turno se il Coordinatore aspetta davvero: con una domanda portata al Manager umano e registrata con `--domanda`
(«ATTESA risposta del Manager») o con un agente in corso. Lo blocca se c'è una domanda rinviata dal Manager da riproporre nel
messaggio successivo e il lavoro non ha altro da attendere (CR-035, pilota 5, punto 5).

Si attiva solo nella sessione del Coordinatore AI. La riconosce, in quest'ordine:
  1. da `eiraman/.sessione-coordinatore`: il Coordinatore vi scrive all'apertura l'identificativo della sua sessione
     (`python3 tools/passo.py --sessione`); l'hook lo confronta con `session_id` dell'evento;
  2. se il file manca: dalla variabile d'ambiente EIRAMAN_RUOLO=coordinator, dal primo messaggio utente della trascrizione («sei il
     Coordinatore AI», anche dopo la nota delle sessioni collegate), oppure da una chiamata dello strumento `Bash` che esegue
     `passo.py` (non da un'altra chiamata che nomini il file: il messaggio con cui il Manager AI avvia il Coordinatore lo nomina, e
     `passo.py --sessione-manager` è del Manager AI).
     Al primo riconoscimento scrive `eiraman/.sessione-coordinatore` con il `session_id` dell'evento.
  Il file ha un identificativo per riga (più Coordinatori in parallelo, caso 2 del Manager AI). Al riavvio (CR-036) il nuovo
  Coordinatore ne aggiunge il suo come primo comando (`passo.py --sessione >> eiraman/.sessione-coordinatore`); se non l'ha fatto,
  l'hook lo aggiunge da sé quando il primo messaggio della sessione nuova dice «sei il Coordinatore AI». Senza bisogno del Manager AI.
In ogni altra sessione (Manager AI, Manager umano) non fa nulla; la sessione del Manager AI è in `eiraman/.sessione-manager-ai`.

A ogni fine turno, prima di decidere: aggiorna le spese e il contesto di ogni sessione (`consumi.py`), misura il contesto della sessione (`eiraman/.contesto`,
letto da `passo.py`) e aggiorna lo stato per gli agenti (`eiraman/stato.json`, chiave `agenti`: `spesa`, `contesto`). Non genera più la Vista: la
scrive il Manager AI (CR-035, sezione 5).

Se l'evento Stop dice che non ci sono task in background (`background_tasks` vuoto) gli agenti avviati hanno finito: quelli
senza file di uscita sono consegne mancate (`eiraman/.background_vuoto`, evento `agente_senza_uscita`, Wire dell'ambiente
al Manager AI) e `passo.py` ne propone il retry; il turno non finisce.

Se `passo.py` risponde ESEGUI esce con codice 2 e scrive il motivo su stderr: Claude Code rimanda il messaggio
al Coordinatore AI, che prosegue. Dopo due blocchi consecutivi sullo stesso passo lascia finire, scrive l'evento `stallo` in
eiraman/ambiente.jsonl, un messaggio Wire dell'ambiente per il Manager AI in eiraman/wire/ e il
rapporto di stallo `eiraman/revisore/STALLO-<passo>-<n>.md` (dati, nessun giudizio), poi lascia finire.
CR-054 (D-054-5): il messaggio del blocco dice che cosa fare adesso, preso da `passo.py`: gli avvii pronti con il loro comando (da avviare tutti nello stesso turno, anche se un
altro agente è in corso: era la causa tipica dello stallo, perché con avvii pronti l'esito è ESEGUI e «aspetto l'agente» non basta), i pacchetti di costruzione pronti, oppure il
punto di controllo mancante con la scheda da leggere. L'analisi dello stallo non è
più un passo obbligato del Coordinatore: la fa il Manager AI, che può chiederla al Revisore AI (CR-035, sezione 7). Il conteggio
dei blocchi è in eiraman/.fine_turno.json, uno per ogni `session_id` (più Coordinatori in parallelo)."""
import glob, json, os, re, sys
from datetime import datetime, timezone

__version__ = "0.5.0"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
MAX_BLOCCHI = 2


def _testo(m):
    c = m.get("content")
    return c if isinstance(c, str) else " ".join(x.get("text", "") for x in c if isinstance(x, dict))


def sessione_manager_ai(root):
    """Identificativi della sessione del Manager AI (`eiraman/.sessione-manager-ai`, uno per riga: l'identificativo di sessione
    che vede l'hook e, se il Manager AI lo dà, quello `local_…` dell'app, che è il campo `to` di SendMessage). Elenco vuoto se il
    file manca."""
    try:
        with open(os.path.join(root, "eiraman", ".sessione-manager-ai"), encoding="utf-8") as f:
            return [r.strip() for r in f.read().splitlines() if r.strip()]
    except OSError:
        return []


def _riconosciuto(ev, root):
    path = ev.get("transcript_path")
    if not path:
        return False
    primo = False
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                try: d = json.loads(line)
                except Exception: continue
                m = d.get("message") or {}
                if m.get("role") == "user" and not primo:
                    t = _testo(m)
                    if t.strip():
                        primo = True
                        if "sei il manager ai" in t.lower(): return False      # la sessione del Manager AI non è il Coordinatore
                        if "sei il coordinatore ai" in t.lower(): return True
                if m.get("role") == "assistant" and isinstance(m.get("content"), list):
                    for x in m["content"]:
                        if isinstance(x, dict) and x.get("type") == "tool_use" and x.get("name") == "Bash" \
                                and re.search(r"passo\.py", str((x.get("input") or {}).get("command", ""))) \
                                and "--sessione-manager" not in str((x.get("input") or {}).get("command", "")):
                            return True
    except Exception:
        return False
    return False


def _primo_messaggio_coordinatore(ev):
    """Vero se il primo messaggio utente della trascrizione è quello con cui il Manager AI avvia un Coordinatore AI."""
    try:
        with open(ev.get("transcript_path") or "", encoding="utf-8") as f:
            for line in f:
                try: m = json.loads(line).get("message") or {}
                except Exception: continue
                if m.get("role") == "user":
                    t = _testo(m).lower()
                    if t.strip(): return "sei il coordinatore ai" in t and "sei il manager ai" not in t
    except Exception:
        return False
    return False


def e_coordinatore(ev, root=None):
    """Vero se l'evento viene dalla sessione del Coordinatore AI. Al primo riconoscimento dai ripieghi scrive il file di sessione."""
    root = root or os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
    if ev.get("session_id") and ev.get("session_id") in sessione_manager_ai(root): return False   # il Manager AI non è mai il Coordinatore
    fs = os.path.join(root, "eiraman", ".sessione-coordinatore")
    try:
        with open(fs, encoding="utf-8") as f:
            reg = [r.strip() for r in f.read().splitlines() if r.strip()]      # un identificativo per riga: più Coordinatori in parallelo
        if reg:
            if ev.get("session_id") in reg: return True
            # riavvio o Coordinatore in più: una sessione nuova il cui primo messaggio la dichiara Coordinatore AI si aggiunge
            if ev.get("session_id") and _primo_messaggio_coordinatore(ev):
                try:
                    with open(fs, "a", encoding="utf-8") as f: f.write(ev["session_id"] + "\n")
                except OSError:
                    pass
                return True
            return False
    except OSError:
        pass
    if os.environ.get("EIRAMAN_RUOLO") == "coordinator" or _riconosciuto(ev, root):
        if ev.get("session_id") and os.path.isdir(os.path.join(root, "eiraman")):
            try:
                with open(fs, "w", encoding="utf-8") as f: f.write(ev["session_id"] + "\n")
            except OSError:
                pass
        return True
    return False


def misura_contesto(path):
    """Token del contesto all'ultimo turno dell'assistente della trascrizione (input, lettura e scrittura della cache)."""
    u = None
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                try: m = (json.loads(line).get("message") or {})
                except Exception: continue
                if m.get("role") == "assistant" and isinstance(m.get("usage"), dict): u = m["usage"]
    except Exception:
        return None
    if not u: return None
    return sum(int(u.get(k) or 0) for k in ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens"))


def prossimo_wire(eir, suffisso):
    n = 0
    for f in glob.glob(os.path.join(eir, "wire", "*")):
        m = re.match(r"(\d+)", os.path.basename(f))
        if m: n = max(n, int(m.group(1)))
    return os.path.join(eir, "wire", f"{n + 1:04d}-{suffisso}.md")


def scrivi_wire_ambiente(eir, n, res, task="stall"):
    msg = f"@manager-ai ambiente #step-{n} T:{task} W0.2\nRES: {res}\nREF: eiraman/ambiente.jsonl\n"
    with open(prossimo_wire(eir, "ambiente-to-manager-ai"), "w", encoding="utf-8") as f:
        f.write(msg)


def rapporto_stallo(root, a, storia):
    """Rapporto di stallo per il Revisore AI: dati e nessun giudizio (review del pilota 4, §8)."""
    eir = os.path.join(root, "eiraman")
    os.makedirs(os.path.join(eir, "revisore"), exist_ok=True)
    k = len(glob.glob(os.path.join(eir, "revisore", "STALLO-%d-*" % a["n"]))) + 1
    rel = f"eiraman/revisore/STALLO-{a['n']}-{k}.md"
    def coda(p, n):
        try: return open(p, encoding="utf-8", errors="replace").read().splitlines()[-n:]
        except OSError: return []
    wire = sorted(glob.glob(os.path.join(eir, "wire", "*.md")))
    def ultimi(*suff): return [os.path.relpath(f, root) for f in wire if f.endswith(suff)][-3:]
    ver = []
    try:
        ver.append(next(l for l in open(os.path.join(root, "CONTROLLORE.md"), encoding="utf-8") if l.startswith("Versione")).strip()[:80])
    except Exception: ver.append("CONTROLLORE.md: versione non letta")
    ver.append("schede: %d file" % len(glob.glob(os.path.join(root, "schede", "*.md"))))
    for f in sorted(glob.glob(os.path.join(root, "tools", "*.py"))):
        m = re.search(r'__version__ = "([^"]+)"', open(f, encoding="utf-8", errors="replace").read())
        ver.append(f"tools/{os.path.basename(f)} {m.group(1) if m else '?'}")
    righe = [f"# Rapporto di stallo · passo {a['n']} · stallo {k}", "",
             "Dati dell'ambiente, senza giudizio. Lo legge il Manager AI, che può passarlo al Revisore AI (compito T12, analisi di uno stallo).", "",
             f"## Passo e punto di controllo mancante", f"- passo {a['n']}: {a['nome']}", f"- mancante: {a['manca']}", "",
             "## Ultime tre uscite di passo.py (a ogni fine turno)"] + [f"- {json.dumps(x, ensure_ascii=False)}" for x in storia[-3:]] + \
            ["", "## Ultimi venti eventi del registro"] + [f"    {l}" for l in coda(os.path.join(eir, "registro.jsonl"), 20)] + \
            ["", "## Domande aperte"] + [f"- {d.get('id')}: {d.get('testo')} (passo {d.get('passo')}, messaggio {d.get('messaggio')})" for d in a["st"].aperte()] + \
            ["", "## Ultimi tre messaggi Wire per verso"] + [f"- coordinator->manager-ai: {x}" for x in ultimi("coordinator-to-manager-ai.md", "coordinator-to-interprete.md")] + \
            [f"- manager-ai->coordinator: {x}" for x in ultimi("manager-ai-to-coordinator.md", "interprete-to-coordinator.md")] + \
            ["", "## Versioni"] + [f"- {x}" for x in ver]
    with open(os.path.join(root, rel), "w", encoding="utf-8") as f: f.write("\n".join(righe) + "\n")
    return rel, k


def scrivi_stallo(eir, a, data):
    with open(os.path.join(eir, "ambiente.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps({"evento": "stallo", "fonte": "ambiente", "data": data, "passo": a["n"], "nome": a["nome"], "mancante": a["manca"],
                            "avvii_pronti": len(a.get("avvii") or []) + len(getattr(a["st"], "pronte_costr", []) or []), "agenti_in_corso": len(a["st"].in_corso),      # CR-054, D-054-5: la causa dello stallo si misura
                            "nota": f"il Coordinatore AI ha finito il turno al passo {a['n']} senza attendere il Manager né un agente, dopo {MAX_BLOCCHI} blocchi"},
                           ensure_ascii=False) + "\n")
    manca = re.sub(r"[;!~^]", ",", str(a["manca"] or "sconosciuto"))[:300]     # messaggio Wire dell'ambiente: un solo modo di comunicare lo stallo
    scrivi_wire_ambiente(eir, a["n"], f"coordinator stopped at step {a['n']} twice ; missing: {manca}")


def che_fare(a, rinviate):
    """Che cosa fare adesso (CR-054, D-054-5): dice il lavoro che c'è, non solo «esegui passo.py». Gli avvii pronti si avviano tutti, anche con altri agenti in corso."""
    import passo
    st = a["st"]
    if a.get("avvii"):
        cmd = " ; ".join(passo.comando_ordine(x) for x in a["avvii"][:6])
        in_c = (" Aspettare gli agenti già avviati non basta: gli avvii pronti partono comunque nello stesso turno." if st.in_corso else "")
        return f"Hai {len(a['avvii'])} avvii pronti da avviare ORA tutti insieme, con più chiamate Agent in un solo messaggio: {cmd}.{in_c} Poi finisci il turno."
    if getattr(st, "pronte_costr", None):
        return ("Hai pacchetti di costruzione pronti da avviare ORA tutti insieme (" + ", ".join(st.pronte_costr[:6]) + "): per ciascuno `python3 tools/passo.py --ordine <esecutore> <pacchetto>`, "
                "poi un messaggio con più chiamate Agent. Poi finisci il turno.")
    if rinviate and a["esito"] == "FINE":
        return "Riproponi le domande rinviate nel messaggio successivo al Manager AI (`--domanda … --riproposta <id>`), poi finisci il turno."
    fl = [e for e in st.fallite]
    if fl:
        return "Un agente non ha consegnato il file di uscita: avvia il retry (`REF: retry <id>` nell'ordine) con il comando che `python3 tools/passo.py` indica."
    return (f"Nessun avvio pronto: manca «{a['manca']}» al passo «{a['nome']}»" + (f" (scheda: {a['scheda']})" if a.get("scheda") else "")
            + ". Leggi la scheda e fai quel passo, oppure registra la domanda o la scelta aperta che il passo richiede; poi esegui `python3 tools/passo.py`.")


def main():
    if sys.argv[1:] == ["--version"]:
        print(f"fine_turno.py {__version__}"); return 0
    try:
        ev = json.load(sys.stdin)
    except Exception:
        ev = {}
    root = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
    eir = os.path.join(root, "eiraman")
    if not os.path.isdir(eir) or not e_coordinatore(ev, root):
        return 0
    try:                                               # spese e contesto: se falliscono, il controllo prosegue
        import consumi
        tp = ev.get("transcript_path")
        consumi.aggiorna(root, os.path.dirname(tp) if tp else None)   # la cartella della trascrizione è quella del progetto
    except Exception as ex:
        sys.stderr.write(f"consumi non aggiornati ({ex.__class__.__name__}: {ex})\n")
    try:
        c = misura_contesto(ev.get("transcript_path") or "")
        if c is not None:
            with open(os.path.join(eir, ".contesto"), "w", encoding="utf-8") as f: f.write(str(c))
    except Exception:
        pass
    import passo
    bg = ev.get("background_tasks")
    if isinstance(bg, list) and not bg:      # nessun agente in background: quelli senza file di uscita non consegneranno più
        st0 = passo.Stato(root)
        if st0.in_corso:
            t = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
            with open(os.path.join(eir, ".background_vuoto"), "w", encoding="utf-8") as f: f.write(t)
            ruoli = sorted({str(e.get("profilo")) for e in st0.in_corso})
            with open(os.path.join(eir, "ambiente.jsonl"), "a", encoding="utf-8") as f:
                f.write(json.dumps({"evento": "agente_senza_uscita", "fonte": "ambiente", "data": t, "ruoli": ruoli,
                                    "out": [o for e in st0.in_corso for o in st0._outs(e)]}, ensure_ascii=False) + "\n")
            scrivi_wire_ambiente(eir, passo.analizza(root)["n"], "agents finished without output file ; missing: " + ", ".join(ruoli))
    a = passo.analizza(root)
    try:
        with open(os.path.join(eir, ".passo_storia.jsonl"), "a", encoding="utf-8") as f:
            f.write(json.dumps({"data": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "passo": a["n"], "esito": a["esito"], "manca": a["manca"]}, ensure_ascii=False) + "\n")
    except OSError:
        pass
    try:                                               # stato per gli agenti: chiave `agenti` di stato.json (CR-035, sezione 5.1)
        passo.aggiorna_stato_agenti(root)
    except Exception as ex:
        sys.stderr.write(f"stato per gli agenti non aggiornato ({ex.__class__.__name__}: {ex})\n")
    try:                                               # memoria di lavoro (CR-055): lo STATO si rigenera a ogni fine turno, così una sessione persa fra due turni riparte da una memoria corrente
        import memoria
        memoria.scrivi_tutte(root)
    except Exception as ex:
        sys.stderr.write(f"memoria di lavoro non aggiornata ({ex.__class__.__name__}: {ex})\n")
    cp = os.path.join(eir, ".fine_turno.json")
    try:
        with open(cp, encoding="utf-8") as f: tutti = json.load(f)
        if not isinstance(tutti, dict) or "blocchi" in tutti: tutti = {}      # formato precedente (un solo contatore): si riparte
    except Exception:
        tutti = {}
    sid = str(ev.get("session_id") or "-")
    c = tutti.get(sid) or {}

    def salva(nuovo):
        if nuovo is None: tutti.pop(sid, None)
        else: tutti[sid] = nuovo
        try:
            if tutti:
                with open(cp, "w", encoding="utf-8") as f: json.dump(tutti, f)
            elif os.path.exists(cp): os.remove(cp)
        except OSError:
            pass
    rinviate = a.get("rinviate") or []
    # una domanda rinviata non si perde: a lavoro «finito» o in ESEGUI il turno non finisce finché non è riproposta
    if a["esito"] != "ESEGUI" and not (a["esito"] == "FINE" and rinviate):
        if c: salva(None)
        return 0
    k = int(c.get("blocchi", 0)) + 1 if c.get("passo") == a["n"] else 1
    if k > MAX_BLOCCHI:
        scrivi_stallo(eir, a, datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
        storia = [json.loads(l) for l in open(os.path.join(eir, ".passo_storia.jsonl"), encoding="utf-8") if l.strip()] if os.path.exists(os.path.join(eir, ".passo_storia.jsonl")) else []
        rel, _ = rapporto_stallo(root, a, storia)
        salva(None)
        return 0
    salva({"passo": a["n"], "blocchi": k})
    sys.stderr.write(f"Non puoi finire il turno: il passo {a['n']} non è chiuso e non aspetti il Manager né un agente. "
                     + ("Hai domande rinviate da riproporre: " + ", ".join(str(d.get("id")) for d in rinviate) + ". " if rinviate else "")
                     + che_fare(a, rinviate) + "\n")
    return 2


if __name__ == "__main__":
    try:
        sys.exit(main())
    except SystemExit:
        raise
    except Exception as ex:   # un errore dello strumento non deve tenere bloccata la sessione
        sys.stderr.write(f"fine_turno.py non eseguito ({ex.__class__.__name__}: {ex})\n")
        sys.exit(0)
