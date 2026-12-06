#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
# SPDX-License-Identifier: Apache-2.0
"""Permessi di scrittura sul kit · Eiraman (CR-035, proposta sezione 7, riga `passo.py`)

Hook PreToolUse di Claude Code per gli strumenti Edit, Write, NotebookEdit e Bash (configurato in `.claude/settings.json` del kit).
Nessuna sessione modifica il kit, nemmeno il Manager AI (CR-038, D31): per un'eccezione il Manager AI chiede al Coordinatore una deroga
(`passo.py --deroga`). Questo hook blocca la scrittura su `tools/`, `role-profiles/`, `controllore/`, `schede/` e sui file `CONTROLLORE.md`,
`RIFERIMENTO.md`, `STATO.md` per ogni sessione; i `permissions.deny` di `.claude/settings.json` lo ripetono per Edit e Write. L'hook resta perché
copre anche Bash e perché protegge `eiraman/.sessione-manager-ai`, da cui dipendono `decisione_manager_ai` e `--deroga`: la sessione del Manager AI si
riconosce da quel file (un identificativo per riga), che il Manager AI scrive all'avvio con `python3 tools/passo.py --sessione-manager`.
Restano nei `permissions.deny` di `.claude/settings.json` per tutti: `allegati/`, `.claude/`, `eiraman/ambiente.jsonl` e `eiraman/memoria/` (Edit e Write). CR-055: questo hook dà a `eiraman/ambiente.jsonl` e a
`eiraman/memoria/` lo stesso livello degli altri percorsi protetti anche per Bash (redirezioni, `tee`, `sed -i`, `cp`, `mv`, `rm`, programmi che scrivono): li scrivono solo gli strumenti (`passo.py --nota`, `memoria.py`,
`fine_turno.py`, `consumi.py`, `registra_agente.py`), mai un comando di shell.

Edit, Write, NotebookEdit: il percorso (`file_path`, `notebook_path`) risolto dentro la cartella del progetto.
Bash: controllo prudente, per segmento del comando (separato da `;`, `&&`, `||`, `|` o a capo): una redirezione (`>`, `>>`) verso un
percorso protetto; `tee`, `rm`, `mv`, `sed -i`, `truncate` con un percorso protetto fra gli argomenti; `cp`, `install`, `ln`, `rsync`
con un percorso protetto come destinazione. Un `>` dentro le virgolette non conta. Dopo un `cd <cartella>` i percorsi relativi dei segmenti successivi sono letti da lì. Un
comando `python`, `perl`, `ruby` o `node` che nomina un percorso protetto e contiene una scrittura (`open(…, 'w')`, `write_text`,
`shutil`, `os.remove` e simili) è respinto. Anche `eiraman/.sessione-manager-ai` è protetto, una volta scritto: lo riscrive solo
un identificativo già presente nel file (alla ripresa di un progetto con un nuovo Manager AI lo cancella il Manager umano, dal
terminale). Un programma che scrive con mezzi non previsti qui sfugge: limite dichiarato, che il Revisore AI controlla confrontando
le impronte dei file del kit. Un comando python, perl, ruby o node che nomina un percorso protetto è respinto solo se contiene una scrittura vera (`open(<percorso>, 'w'|'a'|'x'|'+')`,
`write_text`, `write_bytes`, `unlink`, `os.remove` e simili, `shutil`): la lettura resta consentita. Anche il testo fra virgolette di `bash -c`, `sh -c` e `zsh -c` è controllato con le stesse regole. Il controllo
protegge da un incidente, non da un aggiramento deliberato.
Codici di uscita: 0 consente, 2 respinge (il motivo su stderr torna a chi scrive). Un evento non leggibile non blocca."""
import json, os, re, shlex, sys

__version__ = "0.2.0"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
CARTELLE = ("tools", "role-profiles", "controllore", "schede")
FILE = ("CONTROLLORE.md", "RIFERIMENTO.md", "STATO.md")
SOLO_ARGOMENTI = ("tee", "rm", "mv", "truncate", "unlink", "shred")      # ogni argomento protetto è una scrittura
DESTINAZIONE = ("cp", "install", "ln", "rsync")                           # conta l'ultimo argomento (o `-t <cartella>`)


SESSIONE = "eiraman/.sessione-manager-ai"
SCRITTI_DALLO_STRUMENTO = ("eiraman/memoria", "eiraman/ambiente.jsonl")      # CR-055: li scrivono solo gli strumenti e gli hook (`passo.py --nota`, `memoria.py`, `fine_turno.py`); Bash e gli altri strumenti come per il kit
NOMI = r"(?:tools|role-profiles|controllore|schede)/|CONTROLLORE\.md|RIFERIMENTO\.md|STATO\.md|\.sessione-manager-ai|eiraman/memoria|eiraman/ambiente\.jsonl"
LINGUAGGI = ("python", "python3", "perl", "ruby", "node")
SCRIVE = re.compile(r"open\([^)]*['\"](?:[wax][bt+]*|r[bt]*\+[bt]*)['\"]|write_text|write_bytes|\.unlink\(|shutil\.|os\.(?:remove|rename|replace|unlink|system)|subprocess")      # una lettura (`open(p)`, `'r'`) non conta (CR-055)
GUSCIO = re.compile(r"(?:^|[\s;&|(])(?:ba|z|da)?sh\s+(?:-[A-Za-z]*c[A-Za-z]*)\s+(?:'([^']*)'|\"([^\"]*)\")")


def protetto(path, root, cwd=None):
    """Vero se `path` (assoluto o relativo a `cwd`, di norma la cartella del progetto) sta nei percorsi protetti del kit."""
    if not path: return False
    p = path.replace("$CLAUDE_PROJECT_DIR", root).replace("${CLAUDE_PROJECT_DIR}", root)
    p = os.path.realpath(p if os.path.isabs(p) else os.path.join(cwd or root, p))
    base = os.path.realpath(root)
    if p != base and not p.startswith(base + os.sep): return False
    rel = os.path.relpath(p, base).replace(os.sep, "/")
    if rel == SESSIONE: return os.path.exists(p)           # protetto solo dopo la prima scrittura
    return rel in FILE or rel in CARTELLE or rel.split("/", 1)[0] in CARTELLE or rel in SCRITTI_DALLO_STRUMENTO or any(rel.startswith(c + "/") for c in SCRITTI_DALLO_STRUMENTO)


def segmenti(cmd):
    return [x for x in re.split(r"\s*(?:&&|\|\||;|\||\n)\s*", cmd) if x.strip()]


def argomenti(seg):
    try: return shlex.split(seg)
    except ValueError: return seg.split()


def senza_virgolette(seg):
    """(segmento con le parti fra virgolette sostituite da segnaposto, elenco dei testi): un `>` fra virgolette non è una redirezione."""
    q = []
    def sost(m):
        q.append(m.group(0)); return f"\x01{len(q) - 1}\x01"
    return re.sub(r"\"[^\"]*\"|'[^']*'", sost, seg), q


def comando_scrive(cmd, root):
    """Il primo percorso protetto che il comando Bash scrive, o None (controllo prudente)."""
    cwd = root
    for m in GUSCIO.finditer(cmd):      # `bash -c '…'`, `sh -c "…"`: lo stesso controllo sul comando fra virgolette
        inner = m.group(1) or m.group(2) or ""
        r = comando_scrive(inner, root) if inner and inner != cmd else None
        if r: return r
    if re.search(r"(?:^|[\s/\"'])(?:" + NOMI + r")", cmd) and re.search(r"(?:^|[\s;&|(])(?:" + "|".join(LINGUAGGI) + r")\S*\s", cmd) and SCRIVE.search(cmd):
        return "un programma (python, perl, ruby, node) che scrive su un percorso protetto (la sola lettura è consentita: per scrivere usa lo strumento del kit)"
    for seg in segmenti(cmd):
        sq, q = senza_virgolette(seg)
        for m in re.finditer(r"(?<![\w&>])\d?>>?\s*(?!&)([^\s;|&<>]+)", sq):      # redirezione verso un file (non `2>&1`)
            t = re.sub(r"\x01(\d+)\x01", lambda x: q[int(x.group(1))], m.group(1)).strip("'\"")
            if protetto(t, root, cwd): return t
        a = argomenti(seg)
        while a and (re.match(r"^[A-Za-z_]\w*=", a[0]) or a[0] in ("sudo", "env", "command", "nohup")): a = a[1:]
        if not a: continue
        verbo = os.path.basename(a[0])
        if verbo == "cd" and len(a) > 1:
            d = a[1].replace("$CLAUDE_PROJECT_DIR", root)
            cwd = os.path.realpath(d if os.path.isabs(d) else os.path.join(cwd, d)); continue
        args = [x for x in a[1:] if not x.startswith("-") or x == "-"]
        if "--sessione-manager" in a and protetto(SESSIONE, root): return SESSIONE
        if verbo == "sed" and any(re.match(r"^-[A-Za-z]*i", x) or x.startswith("--in-place") for x in a[1:]):
            for x in args:
                if protetto(x, root, cwd): return x
        elif verbo in SOLO_ARGOMENTI:
            for x in args:
                if protetto(x, root, cwd): return x
        elif verbo in DESTINAZIONE:
            dest = None
            for i, x in enumerate(a):
                if x in ("-t", "--target-directory") and i + 1 < len(a): dest = a[i + 1]
            if dest is None and args: dest = args[-1]
            if dest and protetto(dest, root, cwd): return dest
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
    if os.path.basename(str(p)) == ".sessione-manager-ai" or str(p) == SESSIONE:      # il file di sessione: solo un identificativo già scritto lo riscrive
        if manager and ev.get("session_id") and ev["session_id"] in manager: return 0
        sys.stderr.write("Scrittura respinta: `eiraman/.sessione-manager-ai` lo riscrive solo la sessione che vi è già scritta (alla ripresa lo cancella il Manager umano).\n")
        return 2
    if re.search(r"eiraman/(?:memoria|ambiente\.jsonl)", str(p).replace("\\", "/")):
        sys.stderr.write(f"Scrittura respinta: «{p}» la scrivono solo gli strumenti del kit (`python3 tools/passo.py --nota \"<testo>\"` per la memoria di lavoro; l'ambiente per gli eventi), non un comando di shell (CR-055).\n")
        return 2
    sys.stderr.write(f"Scrittura respinta dal controllo dell'ambiente: «{p}» è nel kit (tools/, role-profiles/, controllore/, schede/, "
                     f"CONTROLLORE.md, RIFERIMENTO.md, STATO.md) e nessuna sessione lo modifica, nemmeno il Manager AI (CR-038, D31). "
                     f"Per un'eccezione il Manager AI usa una deroga (`passo.py --deroga`).\n")
    return 2


if __name__ == "__main__":
    try:
        sys.exit(main())
    except SystemExit:
        raise
    except Exception as ex:        # un controllo che si rompe non deve fermare ogni scrittura
        sys.stderr.write(f"permessi.py non eseguito ({ex.__class__.__name__}: {ex})\n")
        sys.exit(0)
