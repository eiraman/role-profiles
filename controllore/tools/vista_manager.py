#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
# SPDX-License-Identifier: Apache-2.0
# Earlier copies distributed up to version 0.3.x under the MIT licence remain available under that licence.
"""Impaginatore della Vista del Manager · Eiraman

La Vista del Manager non la genera più uno strumento dal registro: la scrive il Manager AI, in Markdown, per una persona che non
conosce il metodo (profilo `governo/manager-ai`, «La Vista del Manager»; CR-035, proposta sezione 5). Questo strumento la impagina
e basta: legge `eiraman/vista/manager.md` e scrive `eiraman/vista/index.html`, una pagina autonoma, senza rete né dipendenze, con lo
stile di prima (chiaro e scuro). Non aggiunge nessun contenuto: né fasi, né budget, né avvisi di processo, né data di
aggiornamento. Genera però, dai file del progetto e non dal testo del Manager AI, la pagina dei documenti (`documenti.html`, `doc/`):
mandato, profilo di rischio originale (immutato, in bloccante), Security Report (in informativa), architettura, piano, decisioni, rischi,
revisioni del ciclo (Guida §9 «Shape of control artifacts», §14). Il link a quella pagina è nella Vista. Il titolo della pagina è il primo titolo del testo.

Markdown ammesso: titoli (#), paragrafi, elenchi puntati e numerati, tabelle, **grassetto**, *corsivo*, `codice` e collegamenti
https. HTML nel testo e collegamenti locali non passano: sono mostrati come testo.

Uso:  python3 tools/vista_manager.py [cartella_progetto]
Stampa il percorso assoluto della pagina generata. Esce con 1 se `eiraman/vista/manager.md` manca o è vuoto."""
import html, json, os, re, sys
from datetime import date

__version__ = "0.4.1"
_CTRL = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")

CSS = """:root{--bg:#f5f7fa;--paper:#fff;--ink:#18202b;--muted:#566273;--rule:#dde3ea;--accent:#2f5f98;color-scheme:light}
@media (prefers-color-scheme:dark){:root{--bg:#0f141b;--paper:#151c25;--ink:#e6ebf1;--muted:#9aa6b5;--rule:#253040;--accent:#8fb4e6;color-scheme:dark}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 -apple-system,"Barlow","Helvetica Neue",Arial,sans-serif}
.wrap{max-width:1080px;margin:0 auto;padding:24px 16px 48px}
.card{background:var(--paper);border:1px solid var(--rule);border-radius:10px;padding:16px 22px;min-width:0}
h1{margin:0 0 6px;font-size:26px}h2{margin:22px 0 8px;font-size:18px;padding-top:14px;border-top:1px solid var(--rule)}h2:first-of-type{border-top:0;padding-top:0}
h3,h4,h5{margin:16px 0 6px;font-size:16px}p{margin:8px 0}ul,ol{margin:6px 0;padding-left:22px}li.i1{margin-left:20px}li.i2{margin-left:40px}li.i3{margin-left:60px}
a{color:var(--accent)}code{font:13px ui-monospace,Menlo,monospace;background:var(--bg);padding:1px 4px;border-radius:4px}pre{overflow-x:auto;background:var(--bg);padding:10px;border-radius:6px}
.tbl{overflow-x:auto}table{width:100%;border-collapse:collapse;font-size:14px}th,td{text-align:left;padding:8px 6px;border-bottom:1px solid var(--rule);vertical-align:top}
.nav{display:flex;gap:18px;font-size:14px;margin:0 0 12px}.lbl{color:var(--muted);font-size:12px;text-transform:uppercase;letter-spacing:.05em}.muted,.na{color:var(--muted)}ul.l li{margin:6px 0}
th{color:var(--muted);font-weight:600;font-size:12px;text-transform:uppercase;letter-spacing:.04em}
"""


def e(x):
    return html.escape(_CTRL.sub("", str(x if x is not None else "")))


_BLOCKED = ("registro.jsonl", "stato.json")

def _safe_rel(reg, rel):
    """Percorso relativo dentro eiraman/, mai fuori, mai file operativi."""
    rel = str(rel or "").replace("\\", "/").strip()
    if not rel or rel.startswith("/") or re.match(r"^[A-Za-z]:", rel) or "://" in rel: return None
    full = os.path.realpath(os.path.join(reg, rel))
    base = os.path.realpath(reg)
    if not full.startswith(base + os.sep): return None
    r = os.path.relpath(full, base).replace(os.sep, "/")
    rl = r.lower()
    if rl in _BLOCKED or rl.startswith(("evidenze/", "vista/")) or rl in ("evidenze", "vista"): return None
    return r

_PREFIX = "../"  # da eiraman/vista/ a eiraman/; nelle pagine di doc/ è "../../"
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
    if not dec or re.match(r"^[a-z][a-z0-9+.-]*:", dec, re.I) or dec.startswith(("/", "\\")): return None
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
        return keep(f'<img alt="{alt}" src="{_PREFIX}{_q(r)}">') if r else alt
    x = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", img, x)
    def lnk(m):
        txt, href = m.group(1), m.group(2)
        if "\x00" in href: return txt
        if re.match(r"^https://", html.unescape(href), re.I): return keep(f'<a href="{href}" rel="noopener">') + txt + keep("</a>")
        if href in ("documenti.html",) or re.match(r"^doc/[A-Za-z0-9_-]+\.html$", href): return keep(f'<a href="{href}">') + txt + keep("</a>")
        r = _local(href)
        if not r: return txt
        dest = _DOCMAP.get(r) if r.lower().endswith(".md") else None
        if r.lower().endswith(".md") and not dest: return txt
        return keep(f'<a href="{e(("doc/" + dest) if dest else _PREFIX + _q(r))}">') + txt + keep("</a>")
    x = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lnk, x)
    x = re.sub(r"`([^`]+)`", r"<code>\1</code>", x)
    x = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", x)
    x = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<i>\1</i>", x)
    return re.sub(r"\x00(\d+)\x00", lambda m: tok[int(m.group(1))], x)

_DOCMAP = {}  # percorso relativo .md -> nome della pagina generata

def _doc_page(rel):
    return re.sub(r"[^A-Za-z0-9_-]+", "-", rel[:-3] if rel.endswith(".md") else rel).strip("-") + ".html"

def md_to_html(src):
    out, para, lst, tbl, code = [], [], None, [], None

    def flush():
        nonlocal para, lst, tbl
        if para: out.append("<p>" + _inline(" ".join(para)) + "</p>"); para = []
        if lst: out.append(f"<{lst[0]}>" + "".join(f'<li class="i{d}">{_inline(i)}</li>' for d, i in lst[1]) + f"</{lst[0]}>"); lst = None
        if tbl:
            rows = [[c.strip() for c in r.strip().strip("|").split("|")] for r in tbl if not re.match(r"^\s*\|?[\s:|-]+\|?\s*$", r)]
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
        m = re.match(r"^(#{1,4})\s+(.*)$", line)
        if m: flush(); n = len(m.group(1)); out.append(f"<h{n}>{_inline(m.group(2))}</h{n}>"); continue
        if line.strip().startswith("|"):
            if para or lst: flush()
            tbl.append(line); continue
        elif tbl: flush()
        m = re.match(r"^(\s*)([-*]|\d+[.)])\s+(.*)$", line)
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



DEFAULT_DOCS = [("mandato.md", "Mandato", "strategico"), ("profilo-di-rischio.md", "Profilo di rischio originale", "strategico"),
                ("architettura.md", "High Level Architectural View", "manageriale"), ("piano.md", "High Level Plan", "manageriale"),
                ("decisioni.md", "Registro delle decisioni", "manageriale"), ("rischi.md", "Risk Log", "manageriale"),
                ("executive.md", "Executive Description", "manageriale"), ("performance.md", "Performance Analysis", "manageriale")]

def collect_docs(s, reg):
    """Documenti di progetto del Manager umano: da `documenti` di stato.json, altrimenti l'elenco di default, più il Security Report
    in modalità informativa e le revisioni del ciclo. Il profilo di rischio originale e il Security Report non si riassumono."""
    items = []
    declared = s.get("documenti") if isinstance(s.get("documenti"), list) else []
    for d in declared:
        if isinstance(d, dict): items.append((d.get("percorso"), str(d.get("titolo") or d.get("percorso") or ""), str(d.get("livello") or "manageriale").lower()))
    if not declared:
        items += DEFAULT_DOCS
        cdir = os.path.join(reg, "ciclo")
        if os.path.isdir(cdir):
            items += [(f"ciclo/{f}", f"Revisione del ciclo · {f[:-3]}", "manageriale") for f in sorted(os.listdir(cdir), reverse=True) if f.endswith(".md")]
    srel = ((s.get("security_report") or {}).get("percorso") if isinstance(s.get("security_report"), dict) else None) or "security-report.md"
    if str(s.get("modalita") or "").lower() == "informativa" and srel not in [i[0] for i in items]:
        items.insert(1, (srel, "Security Report", "manageriale"))
    res = []
    for rel, title, lvl in items:
        r = _safe_rel(reg, rel)
        ok = bool(r) and os.path.isfile(os.path.join(reg, r))
        if not ok and rel in ("profilo-di-rischio.md",): continue      # solo in modalità bloccante, quando esiste
        res.append(dict(refused=not r, rel=r or str(rel or ""), title=title, lvl="strategico" if lvl.startswith("strateg") else "manageriale", ok=ok,
                        date=(date.fromtimestamp(os.path.getmtime(os.path.join(reg, r))).isoformat() if ok else None)))
    return res

def map_docs(docs):
    _DOCMAP.clear(); used = set()
    for d in docs:
        if d["ok"]:
            base = _doc_page(d["rel"])[:-5]; name = base + ".html"; k = 2
            while name.lower() in used: name = f"{base}-{k}.html"; k += 1
            used.add(name.lower()); _DOCMAP[d["rel"]] = name

def write_docs(s, reg, out_dir):
    """`documenti.html` e `doc/*.html`, generati dai file del progetto, non dal testo del Manager AI (Guida §9, «Shape of control artifacts»)."""
    progetto = e(s.get("progetto"))
    ddir = os.path.join(out_dir, "doc"); os.makedirs(ddir, exist_ok=True)
    for f in os.listdir(ddir):
        if f.endswith(".html"): os.remove(os.path.join(ddir, f))
    docs = collect_docs(s, reg)
    map_docs(docs)
    def head(t): return PAGE_HEAD.replace("@@TITLE@@", e(t))
    def li(d):
        if not d["ok"]: return f'<li class="na">{e(d["title"])} · {"non mostrato: percorso non ammesso" if d["refused"] else "non ancora prodotto"}</li>'
        name = _DOCMAP[d["rel"]]
        global _PREFIX
        _PREFIX = "../../"
        body = md_to_html(open(os.path.join(reg, d["rel"]), encoding="utf-8", errors="replace").read())
        open(os.path.join(ddir, name), "w", encoding="utf-8").write(head(d["title"]) + '<div class="wrap"><nav class="nav"><a href="../index.html">Vista</a><a href="../documenti.html">Documenti di progetto</a></nav>'
            f'<article class="card"><p class="lbl">{e(d["title"])} · {e(d["date"])}</p>{body}</article></div></body></html>')
        return f'<li><a href="doc/{e(name)}">{e(d["title"])}</a> <span class="muted">· {e(d["date"])}</span></li>'
    sect = ""
    for lvl, lab in (("strategico", "Strategici"), ("manageriale", "Manageriali")):
        its = "".join(li(d) for d in docs if d["lvl"] == lvl)
        if its: sect += f'<section class="card"><h2>{lab}</h2><ul>{its}</ul></section>'
    open(os.path.join(out_dir, "documenti.html"), "w", encoding="utf-8").write(head("Documenti di progetto · " + str(s.get("progetto") or "")) +
        '<div class="wrap"><nav class="nav"><a href="index.html">Vista</a><b>Documenti di progetto</b></nav>'
        f'<header><h1>Documenti di progetto · {progetto}</h1></header>{sect}</div></body></html>')

PAGE_HEAD = ('<!doctype html><html lang="it"><head><meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n'
             '<title>@@TITLE@@</title>\n<style>\n' + CSS + '</style></head><body>')


def pagina(src):
    m = re.search(r"^#\s+(.+?)\s*$", src, re.M)
    titolo = re.sub(r"[*`]", "", m.group(1)) if m else "Vista del Manager"
    nav = "" if "documenti.html" in src else '<nav class="nav"><b>Vista</b><a href="documenti.html">Documenti di progetto</a></nav>'
    return PAGE_HEAD.replace("@@TITLE@@", e(titolo)) + f'<div class="wrap">{nav}<main class="card">{md_to_html(src)}</main></div></body></html>'


def main():
    if sys.argv[1:] == ["--version"]:
        print(f"vista_manager.py {__version__}"); return 0
    global _REG, _PREFIX
    root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
    reg = _REG = os.path.join(root, "eiraman")
    src = os.path.join(reg, "vista", "manager.md")
    try:
        testo = open(src, encoding="utf-8").read()
    except OSError:
        sys.exit(f"Manca {src}: la Vista del Manager la scrive il Manager AI (profilo governo/manager-ai).")
    if not testo.strip(): sys.exit(f"{src} è vuoto.")
    try: s = json.load(open(os.path.join(reg, "stato.json"), encoding="utf-8"))
    except Exception: s = {}
    if not isinstance(s, dict): s = {}
    out_dir = os.path.join(reg, "vista")
    write_docs(s, reg, out_dir)                          # prima i documenti: md_to_html conosce così le pagine generate
    _PREFIX = "../"
    out = os.path.join(out_dir, "index.html")
    with open(out, "w", encoding="utf-8") as f: f.write(pagina(testo))
    print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
