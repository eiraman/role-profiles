#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
# SPDX-License-Identifier: Apache-2.0
"""Condizione di fine turno del Coordinatore AI · Eiraman

Hook `Stop` di Claude Code (configurato in `.claude/settings.json` del kit). Impedisce al Coordinatore AI di finire il turno
senza motivo: il turno può finire solo se aspetta una risposta del Manager umano, la consegna di un agente avviato, oppure
il lavoro è finito. Lo decide `passo.py` (le stesse regole che il Coordinatore AI legge).

Si attiva solo nella sessione del Coordinatore AI. La riconosce dalla variabile d'ambiente EIRAMAN_RUOLO=coordinator oppure,
se manca (Claude Code non la passa alle sessioni avviate da un'altra sessione), dal primo messaggio della trascrizione
(`transcript_path` dell'evento), che per il Coordinatore contiene «sei il Coordinatore AI». In ogni altra sessione
(Interprete, Manager umano) non fa nulla.

Se `passo.py` risponde ESEGUI esce con codice 2 e scrive il motivo su stderr: Claude Code rimanda il messaggio
al Coordinatore AI, che prosegue. Dopo due blocchi consecutivi sullo stesso passo lascia finire e scrive l'evento `stallo`
in eiraman/registro.jsonl (la Vista lo mostra come cattiva notizia, l'Interprete lo legge: controllo A del suo profilo).
Il conteggio dei blocchi è in eiraman/.fine_turno.json."""
import json, os, sys
from datetime import datetime, timezone

__version__ = "0.1.1"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
MAX_BLOCCHI = 2


def e_coordinatore(path):
    """Vero se il primo messaggio dell'utente nella trascrizione fa del ricevente il Coordinatore AI."""
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                m = (json.loads(line).get("message") or {})
                if m.get("role") != "user":
                    continue
                c = m.get("content")
                t = c if isinstance(c, str) else " ".join(x.get("text", "") for x in c if isinstance(x, dict))
                if t.strip() and "<system-reminder>" not in t[:20]:
                    return "sei il coordinatore ai" in t.lower()
    except Exception:
        return False
    return False


def main():
    if sys.argv[1:] == ["--version"]:
        print(f"fine_turno.py {__version__}"); return 0
    try:
        ev = json.load(sys.stdin)
    except Exception:
        ev = {}
    if os.environ.get("EIRAMAN_RUOLO") != "coordinator" and not e_coordinatore(ev.get("transcript_path")):
        return 0
    root = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
    eir = os.path.join(root, "eiraman")
    if not os.path.isdir(eir):
        return 0
    import passo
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
        with open(os.path.join(eir, "registro.jsonl"), "a", encoding="utf-8") as f:
            f.write(json.dumps({"evento": "stallo", "fonte": "ambiente", "data": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                                "passo": a["n"], "nome": a["nome"], "mancante": a["manca"],
                                "nota": f"il Coordinatore AI ha finito il turno al passo {a['n']} senza attendere il Manager né un agente, dopo {MAX_BLOCCHI} blocchi"},
                               ensure_ascii=False) + "\n")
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
