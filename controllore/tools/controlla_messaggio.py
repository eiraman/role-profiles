#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
# SPDX-License-Identifier: Apache-2.0
"""Controllo dei messaggi fra le due sessioni · Eiraman (C1, C3, C5 della review del pilota 4)

Hook PreToolUse di Claude Code per lo strumento SendMessage (configurato in `.claude/settings.json` del kit).
  - Messaggio della sessione del Coordinatore AI: deve passare `valida_wire.py` e avere nell'intestazione un task dell'elenco
    chiuso delle voci di «Quando scrivi al Manager» (`TASK`): first-message, group-questions, mandate, design, do, bad-news,
    delivery, answer (risposta a una domanda dell'Interprete) e restart (richiesta di riavvio per contesto lungo). Ogni altro
    messaggio, per esempio un avviso di stato, è respinto: lo stato è nella Vista.
  - Messaggio dell'Interprete (intestazione `@coordinator interprete …`): deve passare `valida_wire.py`; il campo `NEXT`, se c'è,
    comincia con `record` o `do not record` (dice solo come registrare la risposta, mai che cosa fare dopo).
Sessione del Coordinatore: la riconosce `fine_turno.e_coordinatore` (file `eiraman/.sessione-coordinatore`, poi i ripieghi).
Codici di uscita: 0 consente, 2 respinge (il motivo su stderr torna a chi scrive). Se il testo del messaggio non si trova
nell'evento (formato di SendMessage non riconosciuto) il controllo non interviene e lo dice su stderr: non blocca la comunicazione.
Se non esiste la cartella `eiraman/` non fa nulla."""
import json, os, re, sys

__version__ = "0.1.0"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
TASK = ("first-message", "group-questions", "mandate", "design", "do", "bad-news", "delivery", "answer", "restart")


def testo_del_messaggio(ev):
    ti = ev.get("tool_input") or {}
    for k in ("message", "text", "content", "prompt", "body"):
        v = ti.get(k)
        if isinstance(v, str) and v.strip(): return v
        if isinstance(v, dict):
            for kk in ("text", "message", "content"):
                if isinstance(v.get(kk), str) and v[kk].strip(): return v[kk]
    return None


def controlla(testo, W, e_coordinatore):
    """Elenco degli errori (vuoto se il messaggio passa)."""
    import valida_wire as VW
    err = VW.check(testo, W)
    m = VW.intestazione(testo, W)
    if m is None: return err
    if e_coordinatore:
        if m.group("a") == "interprete" and m.group("task") not in TASK:
            err.append(f"task «{m.group('task')}» non è una voce di «Quando scrivi al Manager»: lo stato è nella Vista. Task ammessi: " + ", ".join(TASK))
    if m.group("da") == "interprete":
        nx = next((r[6:] for r in testo.splitlines() if r.startswith("NEXT: ")), None)
        if nx is not None and not re.match(r"^(do not record|record)\b", nx.strip()):
            err.append("NEXT dell'Interprete: solo come registrare la risposta («record as approval of option 1», «do not record as approval»); "
                       "che cosa fare dopo lo dà passo.py")
    return err


def main():
    if sys.argv[1:] == ["--version"]:
        print(f"controlla_messaggio.py {__version__}"); return 0
    try:
        ev = json.load(sys.stdin)
    except Exception:
        sys.stderr.write("controlla_messaggio: evento non leggibile; messaggio non controllato.\n"); return 0
    if ev.get("tool_name") != "SendMessage": return 0
    root = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
    if not os.path.isdir(os.path.join(root, "eiraman")): return 0
    testo = testo_del_messaggio(ev)
    if testo is None:
        sys.stderr.write("controlla_messaggio: non trovo il testo nell'evento SendMessage; messaggio non controllato.\n"); return 0
    import fine_turno, valida_wire as VW
    try:
        W = json.load(open(os.path.join(root, "role-profiles", "_dialetto", "wire.json"), encoding="utf-8"))
    except Exception:
        W = VW.carica()
    coord = fine_turno.e_coordinatore(ev, root)
    err = controlla(testo, W, coord)
    if not err: return 0
    sys.stderr.write("Messaggio respinto dal controllo dell'ambiente (Guida §12, «Messages between agents»):\n- " + "\n- ".join(err) + "\n"
                     "Riscrivilo in Eiraman Wire (role-profiles/_dialetto/WIRE.md), una riga per campo.\n")
    return 2


if __name__ == "__main__":
    try:
        sys.exit(main())
    except SystemExit:
        raise
    except Exception as ex:        # un controllo che si rompe non deve fermare la comunicazione fra le sessioni
        sys.stderr.write(f"controlla_messaggio non eseguito ({ex.__class__.__name__}: {ex})\n")
        sys.exit(0)
