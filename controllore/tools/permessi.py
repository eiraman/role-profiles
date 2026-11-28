#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
# SPDX-License-Identifier: Apache-2.0
"""Permessi di scrittura sul kit · Eiraman (CR-035, proposta sezione 7, riga `passo.py`)

Hook PreToolUse di Claude Code per gli strumenti Edit, Write, NotebookEdit e Bash (configurato in `.claude/settings.json` del kit).
Il Manager AI può modificare, per il progetto, gli script e i Role Profile (legge 1 e legge 4 del suo profilo): per questo
`.claude/settings.json` non nega più la scrittura su `tools/`, `role-profiles/`, `controllore/`, `schede/` e sui file `CONTROLLORE.md`,
`RIFERIMENTO.md`, `STATO.md`. Il divieto resta per ogni altra sessione, ed è di questo hook: blocca la scrittura su quei percorsi
quando la sessione **non** è quella del Manager AI.

La sessione del Manager AI si riconosce da `eiraman/.sessione-manager-ai` (un identificativo per riga), che il Manager AI scrive
all'avvio con `python3 tools/passo.py --sessione-manager`. Se il file manca, nessuno può scrivere su quei percorsi.
Restano nei `permissions.deny` di `.claude/settings.json` per tutti: `allegati/`, `.claude/` e `eiraman/ambiente.jsonl`.

Edit, Write, NotebookEdit: il percorso (`file_path`, `notebook_path`) risolto dentro la cartella del progetto.
Bash: controllo prudente, per segmento del comando (separato da `;`, `&&`, `||`, `|` o a capo): una redirezione (`>`, `>>`) verso un
percorso protetto; `tee`, `rm`, `mv`, `sed -i`, `truncate` con un percorso protetto fra gli argomenti; `cp`, `install`, `ln`, `rsync`
con un percorso protetto come destinazione. Non vede una scrittura fatta da un programma (per esempio uno script Python), e non impedisce a un'altra sessione di
riscrivere `eiraman/.sessione-manager-ai` (un nuovo Manager AI deve poterlo fare alla ripresa): limiti dichiarati, che il Revisore AI
controlla confrontando le impronte dei file del kit.
Codici di uscita: 0 consente, 2 respinge (il motivo su stderr torna a chi scrive). Un evento non leggibile non blocca."""
import json, os, re, shlex, sys

__version__ = "0.1.0"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
CARTELLE = ("tools", "role-profiles", "controllore", "schede")
FILE = ("CONTROLLORE.md", "RIFERIMENTO.md", "STATO.md")
SOLO_ARGOMENTI = ("tee", "rm", "mv", "truncate", "unlink", "shred")      # ogni argomento protetto è una scrittura
DESTINAZIONE = ("cp", "install", "ln", "rsync")                           # conta l'ultimo argomento (o `-t <cartella>`)


def protetto(path, root):
    """Vero se `path` (assoluto o relativo alla cartella del progetto) sta nei percorsi protetti del kit."""
    if not path: return False
    p = path.replace("$CLAUDE_PROJECT_DIR", root).replace("${CLAUDE_PROJECT_DIR}", root)
    p = os.path.realpath(p if os.path.isabs(p) else os.path.join(root, p))
    base = os.path.realpath(root)
    if p != base and not p.startswith(base + os.sep): return False
    rel = os.path.relpath(p, base).replace(os.sep, "/")
    return rel in FILE or rel in CARTELLE or rel.split("/", 1)[0] in CARTELLE


def segmenti(cmd):
    return [x for x in re.split(r"\s*(?:&&|\|\||;|\||\n)\s*", cmd) if x.strip()]


def argomenti(seg):
    try: return shlex.split(seg)
    except ValueError: return seg.split()


def comando_scrive(cmd, root):
    """Il primo percorso protetto che il comando Bash scrive, o None."""
    for seg in segmenti(cmd):
        for m in re.finditer(r"(?<![\w&>])\d?>>?\s*(?!&)([^\s;|&<>]+)", seg):      # redirezione verso un file (non `2>&1`)
            if protetto(m.group(1).strip("'\""), root): return m.group(1)
        a = argomenti(seg)
        while a and (re.match(r"^[A-Za-z_]\w*=", a[0]) or a[0] in ("sudo", "env", "command", "nohup")): a = a[1:]
        if not a: continue
        verbo = os.path.basename(a[0])
        args = [x for x in a[1:] if not x.startswith("-") or x == "-"]
        if verbo == "sed" and any(re.match(r"^-[A-Za-z]*i", x) or x.startswith("--in-place") for x in a[1:]):
            for x in args:
                if protetto(x, root): return x
        elif verbo in SOLO_ARGOMENTI:
            for x in args:
                if protetto(x, root): return x
        elif verbo in DESTINAZIONE:
            dest = None
            for i, x in enumerate(a):
                if x in ("-t", "--target-directory") and i + 1 < len(a): dest = a[i + 1]
            if dest is None and args: dest = args[-1]
            if dest and protetto(dest, root): return dest
    return None


def percorso_scritto(ev, root):
    ti = ev.get("tool_input") or {}
    nome = ev.get("tool_name")
    if nome in ("Edit", "Write"):
        p = ti.get("file_path")
        return p if isinstance(p, str) and protetto(p, root) else None
    if nome == "NotebookEdit":
        p = ti.get("notebook_path") or ti.get("file_path")
        return p if isinstance(p, str) and protetto(p, root) else None
    if nome == "Bash":
        c = ti.get("command")
        return comando_scrive(c, root) if isinstance(c, str) else None
    return None


def main():
    if sys.argv[1:] == ["--version"]:
        print(f"permessi.py {__version__}"); return 0
    try:
        ev = json.load(sys.stdin)
    except Exception:
        sys.stderr.write("permessi: evento non leggibile; scrittura non controllata.\n"); return 0
    if ev.get("tool_name") not in ("Edit", "Write", "NotebookEdit", "Bash"): return 0
    root = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
    p = percorso_scritto(ev, root)
    if p is None: return 0
    import fine_turno
    manager = fine_turno.sessione_manager_ai(root)
    if manager and ev.get("session_id") and ev["session_id"] in manager: return 0
    motivo = ("la sessione del Manager AI non è registrata (manca `eiraman/.sessione-manager-ai`): nessuno può scrivere lì"
              if not manager else "solo la sessione del Manager AI può scrivere lì")
    sys.stderr.write(f"Scrittura respinta dal controllo dell'ambiente: «{p}» è nel kit (tools/, role-profiles/, controllore/, schede/, "
                     f"CONTROLLORE.md, RIFERIMENTO.md, STATO.md) e {motivo}. Se serve una modifica, chiedila al Manager AI con un messaggio.\n")
    return 2


if __name__ == "__main__":
    try:
        sys.exit(main())
    except SystemExit:
        raise
    except Exception as ex:        # un controllo che si rompe non deve fermare ogni scrittura
        sys.stderr.write(f"permessi.py non eseguito ({ex.__class__.__name__}: {ex})\n")
        sys.exit(0)
