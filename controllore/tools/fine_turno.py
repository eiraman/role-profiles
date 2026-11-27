#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
# SPDX-License-Identifier: Apache-2.0
"""Condizione di fine turno del Coordinatore AI · Eiraman

Hook `Stop` di Claude Code (configurato in `.claude/settings.json` del kit). Impedisce al Coordinatore AI di finire il turno
senza motivo: il turno può finire solo se aspetta una risposta del Manager umano (domanda registrata con `passo.py --domanda`),
la consegna di un agente avviato, oppure il lavoro è finito. Lo decide `passo.py` (le stesse regole che il Coordinatore AI legge).

Si attiva solo nella sessione del Coordinatore AI. La riconosce, in quest'ordine:
  1. da `eiraman/.sessione-coordinatore`: il Coordinatore vi scrive all'apertura l'identificativo della sua sessione
     (`python3 tools/passo.py --sessione`); l'hook lo confronta con `session_id` dell'evento;
  2. se il file manca: dalla variabile d'ambiente EIRAMAN_RUOLO=coordinator, dal primo messaggio della trascrizione («sei il
     Coordinatore AI», anche dopo la nota delle sessioni collegate), oppure da una chiamata a `tools/passo.py` nella trascrizione.
In ogni altra sessione (Interprete, Manager umano) non fa nulla.

A ogni fine turno, prima di decidere: aggiorna le spese (`consumi.py`), misura il contesto della sessione (`eiraman/.contesto`,
letto da `passo.py`) e rigenera la Vista.

Se `passo.py` risponde ESEGUI esce con codice 2 e scrive il motivo su stderr: Claude Code rimanda il messaggio
al Coordinatore AI, che prosegue. Dopo due blocchi consecutivi sullo stesso passo lascia finire, scrive l'evento `stallo` in
eiraman/ambiente.jsonl e un messaggio Wire dell'ambiente per l'Interprete in eiraman/wire/ (controllo A del suo profilo).
Il conteggio dei blocchi è in eiraman/.fine_turno.json."""
import glob, json, os, re, sys
from datetime import datetime, timezone

__version__ = "0.2.0"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
MAX_BLOCCHI = 2


def _testo(m):
    c = m.get("content")
    return c if isinstance(c, str) else " ".join(x.get("text", "") for x in c if isinstance(x, dict))


def e_coordinatore(ev, root=None):
    """Vero se l'evento viene dalla sessione del Coordinatore AI."""
    root = root or os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
    try:
        with open(os.path.join(root, "eiraman", ".sessione-coordinatore"), encoding="utf-8") as f:
            reg = f.read().strip()
        if reg:
            return bool(ev.get("session_id")) and ev.get("session_id") == reg
    except OSError:
        pass
    if os.environ.get("EIRAMAN_RUOLO") == "coordinator":
        return True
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
                        if "sei il coordinatore ai" in t.lower(): return True
                if m.get("role") == "assistant" and isinstance(m.get("content"), list):
                    for x in m["content"]:
                        if isinstance(x, dict) and x.get("type") == "tool_use" and "tools/passo.py" in json.dumps(x.get("input", {})):
                            return True
    except Exception:
        return False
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


def scrivi_stallo(eir, a, data):
    with open(os.path.join(eir, "ambiente.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps({"evento": "stallo", "fonte": "ambiente", "data": data, "passo": a["n"], "nome": a["nome"], "mancante": a["manca"],
                            "nota": f"il Coordinatore AI ha finito il turno al passo {a['n']} senza attendere il Manager né un agente, dopo {MAX_BLOCCHI} blocchi"},
                           ensure_ascii=False) + "\n")
    # messaggio Wire dell'ambiente all'Interprete: un solo modo di comunicare lo stallo
    manca = re.sub(r"[;!~^]", ",", str(a["manca"] or "sconosciuto"))[:300]
    msg = (f"@interprete ambiente #step-{a['n']} T:stall W0.2\n"
           f"RES: coordinator stopped at step {a['n']} twice ; missing: {manca}\n"
           "REF: eiraman/ambiente.jsonl\n")
    with open(prossimo_wire(eir, "ambiente-to-interprete"), "w", encoding="utf-8") as f:
        f.write(msg)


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
    passo.rigenera_vista(root)
    a = passo.analizza(root)
    cp = os.path.join(eir, ".fine_turno.json")
    try:
        with open(cp, encoding="utf-8") as f: c = json.load(f)
    except Exception:
        c = {}
    if a["esito"] != "ESEGUI":
        if c:
            try: os.remove(cp)
            except OSError: pass
        return 0
    k = int(c.get("blocchi", 0)) + 1 if c.get("passo") == a["n"] else 1
    if k > MAX_BLOCCHI:
        scrivi_stallo(eir, a, datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
        passo.rigenera_vista(root)
        try: os.remove(cp)
        except OSError: pass
        return 0
    with open(cp, "w", encoding="utf-8") as f: json.dump({"passo": a["n"], "blocchi": k}, f)
    sys.stderr.write(f"Non puoi finire il turno: il passo {a['n']} non è chiuso e non aspetti il Manager né un agente. "
                     "Esegui `python3 tools/passo.py`.\n")
    return 2


if __name__ == "__main__":
    try:
        sys.exit(main())
    except SystemExit:
        raise
    except Exception as ex:   # un errore dello strumento non deve tenere bloccata la sessione
        sys.stderr.write(f"fine_turno.py non eseguito ({ex.__class__.__name__}: {ex})\n")
        sys.exit(0)
