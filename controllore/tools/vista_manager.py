#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
# SPDX-License-Identifier: Apache-2.0
# Earlier copies distributed up to version 0.3.x under the MIT licence remain available under that licence.
"""Impaginatore della Vista del Manager · Eiraman

La Vista del Manager non la genera più uno strumento dal registro: la scrive il Manager AI, in Markdown, per una persona che non
conosce il metodo (profilo `governo/manager-ai`, «La Vista del Manager»; CR-035, proposta sezione 5). Questo strumento la impagina
e basta: legge `eiraman/vista/manager.md` e scrive `eiraman/vista/index.html`, una pagina autonoma, senza rete né dipendenze, con lo
stile di prima (chiaro e scuro). Non aggiunge nessun contenuto: né fasi, né budget, né avvisi di processo, né data di
aggiornamento, né collegamenti ai file del progetto. Il titolo della pagina è il primo titolo del testo.

Markdown ammesso: titoli (#), paragrafi, elenchi puntati e numerati, tabelle, **grassetto**, *corsivo*, `codice` e collegamenti
https. HTML nel testo e collegamenti locali non passano: sono mostrati come testo.

Uso:  python3 tools/vista_manager.py [cartella_progetto]
Stampa il percorso assoluto della pagina generata. Esce con 1 se `eiraman/vista/manager.md` manca o è vuoto."""
import html, os, re, sys

__version__ = "0.4.0"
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
th{color:var(--muted);font-weight:600;font-size:12px;text-transform:uppercase;letter-spacing:.04em}
"""


def e(x):
    return html.escape(_CTRL.sub("", str(x if x is not None else "")))


def _inline(x):
    x = e(x)
    tok = []

    def keep(s):
        tok.append(s)
        return f"\x00{len(tok) - 1}\x00"

    def lnk(m):
        txt, href = m.group(1), m.group(2)
        if re.match(r"^https://", html.unescape(href), re.I) and "\x00" not in href:
            return keep(f'<a href="{href}" rel="noopener">') + txt + keep("</a>")
        return txt                                   # collegamento locale o non https: solo il testo
    x = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", lambda m: m.group(1), x)                 # niente immagini
    x = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lnk, x)
    x = re.sub(r"`([^`]+)`", r"<code>\1</code>", x)
    x = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", x)
    x = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<i>\1</i>", x)
    return re.sub(r"\x00(\d+)\x00", lambda m: tok[int(m.group(1))], x)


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


def pagina(src):
    m = re.search(r"^#\s+(.+?)\s*$", src, re.M)
    titolo = m.group(1) if m else "Vista del Manager"
    return (f'<!doctype html><html lang="it"><head><meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n'
            f'<title>{e(re.sub(r"[*`]", "", titolo))}</title>\n<style>\n{CSS}</style></head><body><div class="wrap"><main class="card">'
            f'{md_to_html(src)}</main></div></body></html>')


def main():
    if sys.argv[1:] == ["--version"]:
        print(f"vista_manager.py {__version__}"); return 0
    root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
    src = os.path.join(root, "eiraman", "vista", "manager.md")
    try:
        testo = open(src, encoding="utf-8").read()
    except OSError:
        sys.exit(f"Manca {src}: la Vista del Manager la scrive il Manager AI (profilo governo/manager-ai).")
    if not testo.strip(): sys.exit(f"{src} è vuoto.")
    out = os.path.join(root, "eiraman", "vista", "index.html")
    with open(out, "w", encoding="utf-8") as f: f.write(pagina(testo))
    print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
