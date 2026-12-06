#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
# SPDX-License-Identifier: Apache-2.0
"""Controllo dei messaggi del Coordinatore AI · Eiraman (C1, C3, C5 della review del pilota 4; CR-035, pilota 5)

Hook PreToolUse di Claude Code per lo strumento SendMessage (configurato in `.claude/settings.json` del kit). Si applica **solo ai
messaggi della sessione del Coordinatore AI**: i messaggi di ogni altra sessione (il Manager AI, il Manager umano) passano senza
controllo (nel pilota 5 aveva respinto un messaggio dell'Interprete alla sessione madre).
Per un messaggio del Coordinatore:
  - il destinatario (`to` nel `tool_input`) deve essere la sessione del Manager AI, presa da `eiraman/.sessione-manager-ai`
    (un identificativo per riga); se il file manca o `to` non è fra quelli scritti, il messaggio è respinto: nel pilota 5 un
    Coordinatore aveva scritto alla sessione del banco;
  - deve passare `valida_wire.py` e avere nell'intestazione un task dell'elenco chiuso delle voci di «Quando scrivi al Manager»
    (`TASK`): first-message, group-questions, decision (scelta aperta per il Manager AI: mandato, Design e planning, Do, tetto…;
    nessuna richiesta di approvazione), bad-news, delivery, answer (risposta a una domanda del Manager AI) e restart (richiesta
    di riavvio per una sessione persa o rotta: CR-055, il contesto lungo non la giustifica). Ogni altro messaggio, per esempio un avviso di stato, è respinto:
    lo stato è in `eiraman/stato.json`.
Sessione del Coordinatore: la riconosce `fine_turno.e_coordinatore` (file `eiraman/.sessione-coordinatore`, un identificativo per riga, poi i ripieghi).
Codici di uscita: 0 consente, 2 respinge (il motivo su stderr torna a chi scrive). Se il testo del messaggio non si trova
nell'evento (formato di SendMessage non riconosciuto) il controllo del testo non interviene e lo dice su stderr: non blocca la
comunicazione. Se non esiste la cartella `eiraman/` non fa nulla."""
import json, os, re, sys

__version__ = "0.3.2"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# `decision`: una scelta aperta per il Manager AI, che decide (CR-036, D26); sostituisce `mandate`, `design` e `do`, che chiedevano un'approvazione
TASK = ("first-message", "group-questions", "decision", "bad-news", "delivery", "answer", "restart")


def testo_del_messaggio(ev):
    ti = ev.get("tool_input") or {}
    for k in ("message", "text", "content", "prompt", "body"):
        v = ti.get(k)
        if isinstance(v, str) and v.strip(): return v
        if isinstance(v, dict):
            for kk in ("text", "message", "content"):
                if isinstance(v.get(kk), str) and v[kk].strip(): return v[kk]
    return None


def destinatario(ev):
    ti = ev.get("tool_input") or {}
    v = ti.get("to")
    return v.strip() if isinstance(v, str) and v.strip() else None


def controlla_destinatario(ev, manager):
    """Errori sul destinatario del messaggio del Coordinatore (`manager`: identificativi della sessione del Manager AI)."""
    to = destinatario(ev)
    if not manager:
        return ["la sessione del Manager AI non è registrata (manca `eiraman/.sessione-manager-ai`): il Manager AI la scrive all'avvio "
                "con `python3 tools/passo.py --sessione-manager`; senza, non si sa a chi mandare il messaggio"]
    if to is None:
        return ["il messaggio non ha destinatario (`to`): il destinatario è la sessione del Manager AI"]
    if to not in manager:
        return [f"destinatario «{to}» non è la sessione del Manager AI ({', '.join(manager)}): il Coordinatore AI scrive solo al Manager AI"]
    return []


def controlla(testo, W):
    """Elenco degli errori di un messaggio del Coordinatore AI (vuoto se il messaggio passa)."""
    import valida_wire as VW
    err = VW.check(testo, W)
    m = VW.intestazione(testo, W)
    if m is None: return err
    if m.group("a") in ("manager-ai", "interprete") and m.group("task") not in TASK:
        err.append(f"task «{m.group('task')}» non è una voce di «Quando scrivi al Manager»: lo stato è in stato.json. Task ammessi: " + ", ".join(TASK))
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
    import fine_turno, valida_wire as VW
    if not fine_turno.e_coordinatore(ev, root): return 0      # solo i messaggi del Coordinatore AI
    err = controlla_destinatario(ev, fine_turno.sessione_manager_ai(root))
    testo = testo_del_messaggio(ev)
    if testo is None:
        sys.stderr.write("controlla_messaggio: non trovo il testo nell'evento SendMessage; testo non controllato.\n")
    else:
        try:
            W = json.load(open(os.path.join(root, "role-profiles", "_dialetto", "wire.json"), encoding="utf-8"))
        except Exception:
            W = VW.carica()
        err += controlla(testo, W)
    if not err: return 0
    sys.stderr.write("Messaggio respinto dal controllo dell'ambiente (Guida §12, «Messages between agents»):\n- " + "\n- ".join(err) + "\n"
                     "Riscrivilo in Eiraman Wire (role-profiles/_dialetto/WIRE.md), una riga per campo, e mandalo al Manager AI.\n")
    return 2


if __name__ == "__main__":
    try:
        sys.exit(main())
    except SystemExit:
        raise
    except Exception as ex:        # un controllo che si rompe non deve fermare la comunicazione fra le sessioni
        sys.stderr.write(f"controlla_messaggio non eseguito ({ex.__class__.__name__}: {ex})\n")
        sys.exit(0)
