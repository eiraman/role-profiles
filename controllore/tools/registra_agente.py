#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
# SPDX-License-Identifier: Apache-2.0
"""Controllo dell'ambiente prima dell'avvio di un agente · Eiraman

Hook PreToolUse di Claude Code per gli strumenti Agent e Task (configurato in `.claude/settings.json` del kit).
Prima che un agente parta:
  1. controlla che l'ordine di lavoro sia un messaggio Eiraman Wire (Guida 1.0.0-rc.7, §12, «Messages between
     agents»): intestazione `@<ruolo> <mittente> #<work-package> T:<task> W0.2` e nessun `!` o `!!` fuori dal
     codice; se no, l'avvio è respinto con il motivo, e il Coordinatore AI lo riscrive;
  2. registra l'esecuzione in `eiraman/registro.jsonl` (`tipo: run`, fonte «ambiente») con ruolo, Work Package,
     task, modello e descrizione (Guida §7.1, «Cost per level»; §11, «Run traceability»);
  3. aggiorna `eiraman/stato.json`: il Work Package indicato (creato «in corso» se manca) e il ruolo in
     `profili_attivi`, con il numero di esecuzioni;
  4. rigenera la Vista del Manager con `tools/vista_manager.py`.

Se la cartella `eiraman/` non esiste (progetto non ancora avviato) il controllo non interviene.
Codici di uscita: 0 consente l'avvio, 2 lo respinge (il messaggio su stderr torna all'agente che avvia).
"""
import json, os, re, subprocess, sys
from datetime import datetime, timezone

__version__ = "0.1.0"
HEADER = re.compile(r"^@(?P<a>[a-z0-9-]+) (?P<da>[a-z0-9-]+) #(?P<wp>\S+) T:(?P<task>\S+) W0\.\d+$")


def root():
    return os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()


def respingi(motivo):
    sys.stderr.write(
        "Avvio dell'agente respinto dal controllo dell'ambiente (Guida §12, «Messages between agents»): " + motivo + "\n"
        "Riscrivi l'ordine di lavoro in Eiraman Wire (role-profiles/_dialetto/WIRE.md). Esempio di prime righe:\n"
        "@security-officer coordinator #WP-G-01 T:gate W0.2\n"
        "OBJ: applicability gate, informative mode\n"
        "IN: role-profiles/governo/security-officer/PROFILO.md ; role-profiles/governo/security-officer/ALLEGATO.md ; richiesta.md\n"
        "NEVER: do not read allegati/\n"
        "OUT: eiraman/security-report.md\n")
    sys.exit(2)


def main():
    try:
        ev = json.load(sys.stdin)
    except Exception:
        return 0
    if ev.get("tool_name") not in ("Agent", "Task"):
        return 0
    base = root()
    eir = os.path.join(base, "eiraman")
    if not os.path.isdir(eir):
        return 0
    ti = ev.get("tool_input") or {}
    prompt = str(ti.get("prompt") or "")
    righe = [r for r in prompt.splitlines() if r.strip()]
    m = HEADER.match(righe[0].strip()) if righe else None
    if not m:
        respingi("la prima riga non è un'intestazione Wire «@<ruolo> <mittente> #<work-package> T:<task> W0.2».")
    senza_codice = re.sub(r"`[^`]*`", "", prompt)
    if re.search(r"(^|\s)!{1,2}(?=\s|\w)", senza_codice):
        respingi("obblighi e divieti vanno scritti a parole nei campi MUST e NEVER, non con «!» o «!!».")
    ruolo, wp, task = m.group("a"), m.group("wp"), m.group("task")
    modello = ti.get("model") or "ereditato"
    ora = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    with open(os.path.join(eir, "registro.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps({"tipo": "run", "evento": "run", "fonte": "ambiente", "data": ora, "profilo": ruolo,
                            "wp": wp, "task": task, "modello": modello,
                            "descrizione": ti.get("description") or "", "esito": "avviato"}, ensure_ascii=False) + "\n")
    sp = os.path.join(eir, "stato.json")
    if os.path.exists(sp):
        try:
            s = json.load(open(sp, encoding="utf-8"))
            pk = s.get("pacchetti") if isinstance(s.get("pacchetti"), list) else []
            p = next((x for x in pk if isinstance(x, dict) and x.get("id") == wp), None)
            if p is None:
                p = {"id": wp, "titolo": ti.get("description") or wp, "stato": "in corso", "squad": []}
                pk.append(p)
            sq = p.setdefault("squad", [])
            if not any(isinstance(x, dict) and x.get("profilo") == ruolo and x.get("modello") == modello for x in sq):
                sq.append({"ruolo": ruolo, "profilo": ruolo, "modello": modello})
            s["pacchetti"] = pk
            pa = s.get("profili_attivi") if isinstance(s.get("profili_attivi"), list) else []
            r = next((x for x in pa if isinstance(x, dict) and x.get("profilo") == ruolo and x.get("modello") == modello), None)
            if r is None:
                r = {"ruolo": ruolo, "profilo": ruolo, "modello": modello, "work_package": [], "esecuzioni": 0}
                pa.append(r)
            if wp not in r.setdefault("work_package", []):
                r["work_package"].append(wp)
            r["esecuzioni"] = int(r.get("esecuzioni") or 0) + 1
            s["profili_attivi"] = pa
            s["aggiornato"] = ora[:10]
            tmp = sp + ".tmp"
            json.dump(s, open(tmp, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
            os.replace(tmp, sp)
        except Exception as ex:
            sys.stderr.write(f"Nota: stato.json non aggiornato ({ex.__class__.__name__}); l'esecuzione è registrata.\n")
    vm = os.path.join(base, "tools", "vista_manager.py")
    if os.path.exists(vm):
        subprocess.run([sys.executable, "-I", vm, base], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)
    return 0


if __name__ == "__main__":
    sys.exit(main())
