#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
# SPDX-License-Identifier: Apache-2.0
# Earlier copies distributed up to version 0.3.x under the MIT licence remain available under that licence.
"""Impaginatore della Vista del Manager · Eiraman

La Vista del Manager non la genera più uno strumento dal registro: la scrive il Manager AI, in Markdown, per una persona che non
conosce il metodo (profilo `governo/manager-ai`, «La Vista del Manager»; CR-035, proposta sezione 5). Questo strumento la impagina
e basta: legge `eiraman/vista/manager.md` e scrive `eiraman/vista/index.html`, una pagina autonoma, senza rete né dipendenze, con lo
stile di prima (chiaro e scuro). Al testo non aggiunge nulla: né budget, né avvisi di processo, né data di aggiornamento. Sotto il
testo aggiunge però l'**albero del progetto** (CR-036, richiesta del Manager umano: fasi → task → team, cliccabile), che genera dai file
(stato, registro, `ambiente.jsonl`, trascrizioni per la spesa di ogni task) e non dal testo del Manager AI: senza codici dei Work Package né di
task e senza nomi di modelli. Genera però, dai file del progetto e non dal testo del Manager AI, la pagina dei documenti (`documenti.html`, `doc/`):
mandato, profilo di rischio originale (immutato, in bloccante), Security Report (in informativa), architettura, piano, decisioni, rischi,
revisioni del ciclo, rilievi rimandati alla versione successiva (CR-057: `eiraman/rimandati.md`, scritto da `passo.py`; compare dopo il primo triage e anche se `stato.json` dichiara `documenti`) (Guida §9 «Shape of control artifacts», §14). Il link a quella pagina è nella Vista. Il titolo della pagina è il primo titolo del testo.

Forma executive (CR-052, D-052-1 e D-052-4). Il testo ha due sole sezioni: `## In evidenza` (da una a quattro voci, ciascuna un titolo `###` con
poche frasi) e `## Il resto in breve` (al massimo 300 parole; c'è solo se c'è altro da dire). Sopra le sezioni restano il titolo `#` e la riga dei
collegamenti `[Documenti di progetto](documenti.html) · [Storico delle decisioni](storico.html)`. Lo strumento controlla i limiti e, se non sono
rispettati, **non scrive nulla** ed esce con 1, con un messaggio che dice che cosa correggere: zero o più di quattro voci, riassunto oltre 300 parole,
una terza sezione `##`, «Il resto in breve» doppio o prima di «In evidenza», testo prima della prima sezione oltre al titolo e a una o due righe di
collegamenti, un secondo titolo `#`, un blocco di codice non chiuso, titoli `####` o più profondi, `###` senza spazio o senza testo, titoli `###` fuori da «In evidenza». I titoli di sezione si confrontano senza
ornamenti (`**In evidenza**`, `In evidenza:`). Le parole del riassunto non contano segni di elenco, tabelle, citazioni, enfasi e URL. Un testo nella forma
precedente (nessuno dei due titoli) viene impaginato comunque, con un avviso su stderr. Se `manager.md` o `storico.md` sono collegamenti simbolici o non
file ordinari, o se sono collegamenti simbolici `eiraman`, `eiraman/vista`, `index.html`, `storico.html`, `documenti.html`, `doc/` o i file in `doc/`, lo strumento rifiuta; a ogni rifiuto dice che la pagina che si vede resta quella precedente. I collegamenti a `documenti.html` e
`storico.html` mancanti nel testo li aggiunge lo strumento nella navigazione.
L'elenco completo (ogni iniziativa del Manager AI e le decisioni del Manager umano con le sue parole) sta nella pagina dello storico: il Manager AI
scrive `eiraman/vista/storico.md` (la più recente per prima) e lo strumento la impagina in `eiraman/vista/storico.html`, con il collegamento di
ritorno alla Vista e la stessa Markdown ammessa. Se `storico.md` manca, la pagina è generata lo stesso, con una riga che dice che non c'è ancora
nulla da leggere (così il collegamento nella Vista non è mai rotto).

Markdown ammesso: titoli (#), paragrafi, elenchi puntati e numerati, tabelle, **grassetto**, *corsivo*, `codice` e collegamenti
https. HTML nel testo e collegamenti locali non passano: sono mostrati come testo.

Uso:  python3 tools/vista_manager.py [cartella_progetto]
Stampa il percorso assoluto della pagina generata. Esce con 1 se `eiraman/vista/manager.md` manca o è vuoto, o se la forma executive non è rispettata."""
import html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))     # con python3 -I la cartella dello script non è nel percorso
from datetime import date

__version__ = "0.6.0"
_CTRL = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")

CSS = """:root{--bg:#f5f7fa;--paper:#fff;--ink:#18202b;--muted:#566273;--rule:#dde3ea;--accent:#2f5f98;--ok:#2e7d4f;color-scheme:light}
@media (prefers-color-scheme:dark){:root{--bg:#0f141b;--paper:#151c25;--ink:#e6ebf1;--muted:#9aa6b5;--rule:#253040;--accent:#8fb4e6;--ok:#5fbf85;color-scheme:dark}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 -apple-system,"Barlow","Helvetica Neue",Arial,sans-serif}
.wrap{max-width:1080px;margin:0 auto;padding:24px 16px 48px}
.card{background:var(--paper);border:1px solid var(--rule);border-radius:10px;padding:16px 22px;min-width:0}
h1{margin:0 0 6px;font-size:26px}h2{margin:22px 0 8px;font-size:18px;padding-top:14px;border-top:1px solid var(--rule)}h2:first-of-type{border-top:0;padding-top:0}
h3,h4,h5{margin:16px 0 6px;font-size:16px}p{margin:8px 0}ul,ol{margin:6px 0;padding-left:22px}li.i1{margin-left:20px}li.i2{margin-left:40px}li.i3{margin-left:60px}
a{color:var(--accent)}code{font:13px ui-monospace,Menlo,monospace;background:var(--bg);padding:1px 4px;border-radius:4px}pre{overflow-x:auto;background:var(--bg);padding:10px;border-radius:6px}
.tbl{overflow-x:auto}table{width:100%;border-collapse:collapse;font-size:14px}th,td{text-align:left;padding:8px 6px;border-bottom:1px solid var(--rule);vertical-align:top}
.nav{display:flex;gap:18px;font-size:14px;margin:0 0 12px}.lbl{color:var(--muted);font-size:12px;text-transform:uppercase;letter-spacing:.05em}.muted,.na{color:var(--muted)}ul.l li{margin:6px 0}
th{color:var(--muted);font-weight:600;font-size:12px;text-transform:uppercase;letter-spacing:.04em}
.treebox{overflow-x:auto}.tree{display:block;width:100%;min-width:720px;height:auto}
.tree .br{fill:none;stroke:var(--rule);stroke-width:2}.tree .cost{font-size:12px;fill:var(--muted)}
.tree .nroot{fill:var(--accent)}.tree .nroot+.tl{fill:var(--paper)}.tree .nwave{fill:var(--paper);stroke:var(--muted);stroke-width:1.5}.tree .nwave.done{stroke:var(--ok)}.tree .nwave.prog{stroke:var(--accent);stroke-width:2.5}
.tree .tl{font-size:13px;font-weight:600;fill:var(--ink)}.tree .wt{font-size:13px;fill:var(--ink)}
.tree .n-done{fill:var(--ok);stroke:var(--ok)}.tree .tick{fill:none;stroke:var(--paper);stroke-width:3;stroke-linecap:round;stroke-linejoin:round}
.tree .n-prog{fill:var(--paper);stroke:var(--accent);stroke-width:3}.tree .n-arc{fill:var(--accent);stroke:none}.tree .n-todo{fill:var(--paper);stroke:var(--muted);stroke-width:2;stroke-dasharray:4 3}
.tree a.nd{cursor:pointer}.tree a.nd:hover circle,.tree a.nd:focus circle{stroke:var(--accent);stroke-width:4}
.legend{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:13px;color:var(--muted)}.legend span{display:inline-flex;align-items:center;gap:6px}
.dot{display:inline-block;width:12px;height:12px;border-radius:50%;vertical-align:middle;margin-right:4px}.dot.done{background:var(--ok)}.dot.prog{background:var(--paper);border:3px solid var(--accent)}.dot.todo{border:2px dashed var(--muted)}
.wplist{display:grid;gap:8px;margin-top:12px}.wpc{border:1px solid var(--rule);border-radius:8px;padding:8px 12px}.wpc summary{cursor:pointer}.wpc.sel{border-color:var(--accent);box-shadow:0 0 0 2px var(--accent) inset}.meta{margin:4px 0;font-size:14px}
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
        if href in ("documenti.html", "storico.html") or re.match(r"^doc/[A-Za-z0-9_-]+\.html$", href): return keep(f'<a href="{href}">') + txt + keep("</a>")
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
                ("executive.md", "Executive Description", "manageriale"), ("performance.md", "Performance Analysis", "manageriale"),
                ("rimandati.md", "Rilievi rimandati alla versione successiva", "manageriale")]      # CR-057, D-057-3: lo scrive `passo.py` dal triage del Manager AI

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
    if "rimandati.md" not in [i[0] for i in items] and os.path.isfile(os.path.join(reg, "rimandati.md")):      # CR-057: sempre, anche se stato.json dichiara `documenti`
        items.append(("rimandati.md", "Rilievi rimandati alla versione successiva", "manageriale"))
    srel = ((s.get("security_report") or {}).get("percorso") if isinstance(s.get("security_report"), dict) else None) or "security-report.md"
    if str(s.get("modalita") or "").lower() == "informativa" and srel not in [i[0] for i in items]:
        items.insert(1, (srel, "Security Report", "manageriale"))
    res = []
    for rel, title, lvl in items:
        r = _safe_rel(reg, rel)
        ok = bool(r) and os.path.isfile(os.path.join(reg, r))
        if not ok and rel in ("profilo-di-rischio.md", "rimandati.md"): continue      # il profilo di rischio solo in bloccante, quando esiste; l'elenco dei rimandati dopo il primo triage (CR-057)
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


# ---------- Albero del progetto: fasi, task, team (CR-036; generato dai file, non dal testo del Manager AI) ----------
_FASI = ("Scoperta", "Prova di fattibilità", "Design e planning", "Costruzione", "Accettazione ed esercizio")
_STEP_FASE = {0: 0, 1: 0, 2: 0, 3: 0, 4: 0, 5: 0, 6: 1, 7: 2, 8: 3, 9: 4}
_NOMI = {"giudice-k1": "Giudice indipendente", "coordinator": "Coordinatore AI"}


def _nome(root, pid):
    if pid in _NOMI: return _NOMI[pid]
    try:
        import passo
        prof, _ = passo.trova_profilo(root, pid)
        if prof and prof.get("nome"): return re.sub(r"\s*\(modello\)$", "", str(prof["nome"]))
    except Exception:
        pass
    return str(pid).replace("-", " ").capitalize()


def _compiti(root, st, a, costi):
    """[(fase, stato, [task])] dai file del progetto. Un task: descrizione, stato (done|prog|todo), team [{nome, stato, spesa}], spesa."""
    import passo
    fatto, in_corso = st.fatto, {o for e in st.in_corso for o in st._outs(e)}
    def task(desc, voci, stato=None):
        t = []
        for ru, out in voci:
            sp = costi.get(out)
            t.append({"nome": _nome(root, ru), "stato": "done" if fatto(out) else ("prog" if out in in_corso else ("stop" if sp is not None else "todo")), "spesa": sp})
        if stato is None:
            stati = [x["stato"] for x in t]
            stato = "done" if stati and all(x == "done" for x in stati) else ("prog" if any(x in ("done", "prog", "stop") for x in stati) else "todo")
        sp = [x["spesa"] for x in t if x["spesa"] is not None]
        return {"desc": desc, "stato": stato, "team": t, "spesa": round(sum(sp), 2) if sp else None}
    def semplice(desc, ruolo, stato, spesa=None):
        return {"desc": desc, "stato": stato, "team": [{"nome": _nome(root, ruolo), "stato": "done" if stato == "done" else ("prog" if stato == "prog" else "todo"), "spesa": spesa}], "spesa": spesa}
    wp, ids, _ = passo.scoperta_wp(st)
    out = lambda ru, ta, gi=None: passo.calc_out(ru, wp, ta, gi)
    gate = [e for e in st.ev("gate_applicabilita") if str(e.get("stato", "")).lower().startswith("eseguito")]
    t0 = [task("Controllo di sicurezza all'apertura", [("security-officer", "eiraman/security-report.md")], "done" if gate else None)]
    k = st.iterazione("scoperta")[0]
    t0.append(task("Piano della Scoperta e criteri di convergenza", [(passo.FAC, out(passo.FAC, "T01", "piano"))]))
    for it in range(1, k + 1):
        mem = passo.ruoli_iterazione(st, it)
        pre = f"Iterazione {it} · " if k > 1 else ""
        t0.append(task(pre + "Giro dei membri del gruppo", [(ru, out(ru, ta, "giro%d" % it)) for ru, ta in mem]))
        t0.append(task(pre + "Sintesi: domande del gruppo e decisioni proposte", [(passo.FAC, out(passo.FAC, "T04", "sintesi%d" % it))]))
        t0.append(task(pre + "Revisioni di sicurezza e di privacy",
                       [(passo.SIC, out(passo.SIC, "T02", "revisione%d" % it)), (passo.PRI, out(passo.PRI, "T02", "revisione%d" % it))]))
        t0.append(task(pre + "Giudizio indipendente sul contenuto", [(passo.JUD, out(passo.JUD, "T01", "giudizio%d" % it))]))
    rf = passo.REPORT_FINALE
    t0.append(task("Report finale e scheda di ingaggio", [(rf[0], out(rf[0], rf[1], "%s%d" % (rf[2], k)))]))
    t0.append(semplice("Verifica indipendente della Scoperta", "revisore-ai", "done" if passo.file_con_prefisso(root, "revisore", "R1") else "todo"))
    t0.append(semplice("Scheda di ingaggio e mandato", "coordinator", "done" if st.approvato("mandato") else ("prog" if a and a["n"] == 5 else "todo")))
    pc = st.wp_fase(1); wpp = pc[0]["id"] if pc else "WP-POC-01"
    kp = st.iterazione("poc")[0]
    o_poc = passo.calc_out("analista-funzionale", wpp, "T05", "giro%d" % kp)
    t1 = [semplice("Prova di fattibilità", "analista-funzionale", "done" if st.ev("esito_poc") else ("prog" if a and a["n"] == 6 else "todo"), costi.get(o_poc))]
    ds = st.wp_fase(2); wpd = ds[0]["id"] if ds else "WP-D-01"
    kd = st.iterazione("design")[0]
    t2 = [task(d, [(ru, passo.calc_out(ru, wpd, ta, "giro%d" % kd))]) for ru, ta, d in
          (("analista-funzionale", "T06", "Backlog e flussi di lavoro"), ("ux-designer", "T02", "Architettura dell'informazione"))]
    t3 = []
    for p in st.wp_fase(3):
        runs = [e for e in st.runs if e.get("wp") == p["id"]]
        ruoli = list(dict.fromkeys(str(e.get("profilo")) for e in runs)) or [str(m.get("profilo") or m.get("ruolo")) for m in (p.get("squad") or []) if isinstance(m, dict)]
        sp = [costi[o] for e in runs for o in st._outs(e) if o in costi]
        d = passo.chiuso(p)
        t3.append({"desc": str(p.get("descrizione") or p.get("titolo") or "Lavoro di costruzione"),
                   "stato": "done" if d else ("prog" if runs or str(p.get("avanzamento", "")).lower() in ("in corso", "in progress") else "todo"),
                   "team": [{"nome": _nome(root, r), "stato": "done" if d else "prog", "spesa": None} for r in ruoli], "spesa": round(sum(sp), 2) if sp else None})
    if not t3: t3 = [{"desc": "Da pianificare: i lavori nascono dal Design e planning", "stato": "todo", "team": [], "spesa": None}]
    r4 = passo.file_con_prefisso(root, "revisore", "R4")
    t4 = [semplice("Revisione del ciclo e consegna", "revisore-ai", "done" if (st.ha("consegna") and r4) else ("prog" if a and a["n"] == 9 else "todo"))]
    cur = None
    if a: cur = 5 if a["n"] == 10 else _STEP_FASE.get(a["n"])
    res = []
    for i, ts in enumerate((t0, t1, t2, t3, t4)):
        stati = [t["stato"] for t in ts]
        if cur is not None: fs = "done" if i < cur else ("prog" if i == cur else "todo")
        else: fs = "done" if ts and all(x == "done" for x in stati) else ("prog" if any(x != "todo" for x in stati) else "todo")
        res.append((_FASI[i], fs, ts))
    return res


def _short(x, n):
    x = str(x or "")
    return x if len(x) <= n else x[:n - 1] + "…"


def albero(root, s):
    """Albero del progetto (fasi → task → team), generato dai file: stato, registro, ambiente.jsonl e le trascrizioni (spesa per task).
    Niente codici dei Work Package né di task, niente nomi di modelli. Stringa vuota se il progetto non è aperto con il kit."""
    try:
        import passo, consumi
        st = passo.Stato(root)
        if not st.ha("avvio_progetto"): return ""
        a = passo.analizza(root)
    except Exception:
        return ""
    costi, nota = {}, ""
    cur = str(s["budget"].get("valuta") or "EUR") if isinstance(s.get("budget"), dict) else "EUR"
    try:
        L = consumi.carica_listino(root)
        r = consumi.calcola(root, None, L)
        if r:
            f, n_ = consumi.fattore(L, cur)
            nota = "circa " if n_ else ""
            for x in r[0]:
                if x.get("out"): costi[x["out"]] = costi.get(x["out"], 0.0) + x["costo"] * f
    except Exception:
        costi = {}
    fasi = _compiti(root, st, a, costi)
    lab = {"done": "fatto", "prog": "in corso", "todo": "da fare"}
    def eur(v): return "" if v is None else f"{nota}{v:.2f} {cur}"
    rows = [(i, fn, fs, t) for i, (fn, fs, ts) in enumerate(fasi) for t in ts]
    rowh, top, n = 56, 24, len(rows)
    H = max(140, top * 2 + n * rowh)
    xr, xf, xt = 85, 315, 600
    ys = [top + k * rowh + rowh / 2 for k in range(n)]
    fy = {}
    for k, (i, fn, fs, t) in enumerate(rows): fy.setdefault(i, []).append(ys[k])
    fy = {i: sum(v) / len(v) for i, v in fy.items()}
    ry = H / 2
    g = [f'<svg class="tree" viewBox="0 0 1000 {H:.0f}" role="img" aria-label="Albero del progetto">']
    for i in fy: g.append(f'<path class="br" d="M{xr + 75} {ry:.0f} C{xr + 130} {ry:.0f} {xf - 130} {fy[i]:.0f} {xf - 90} {fy[i]:.0f}"/>')
    for k, (i, fn, fs, t) in enumerate(rows): g.append(f'<path class="br" d="M{xf + 90} {fy[i]:.0f} C{xf + 170} {fy[i]:.0f} {xt - 110} {ys[k]:.0f} {xt - 20} {ys[k]:.0f}"/>')
    g.append(f'<rect class="nroot" x="{xr - 75}" y="{ry - 20:.0f}" width="150" height="40" rx="8"/><text class="tl" x="{xr}" y="{ry + 5:.0f}" text-anchor="middle">{e(_short(s.get("progetto") or "Progetto", 18))}</text>')
    for i, (fn, fs, ts) in enumerate(fasi):
        g.append(f'<rect class="nwave {fs}" x="{xf - 90}" y="{fy[i] - 17:.0f}" width="180" height="34" rx="17"/><text class="tl" x="{xf}" y="{fy[i] + 5:.0f}" text-anchor="middle">{e(_short(fn, 26))}</text>')
    cards = []
    for k, (i, fn, fs, t) in enumerate(rows):
        y, stt, sid = ys[k], t["stato"], f"t-{k}"
        node = (f'<circle class="n-done" cx="{xt}" cy="{y:.0f}" r="16"/><path class="tick" d="M{xt - 7} {y:.0f} l5 5 l10 -11"/>' if stt == "done" else
                f'<circle class="n-prog" cx="{xt}" cy="{y:.0f}" r="16"/><circle class="n-arc" cx="{xt}" cy="{y:.0f}" r="6"/>' if stt == "prog" else
                f'<circle class="n-todo" cx="{xt}" cy="{y:.0f}" r="16"/>')
        g.append(f'<a href="#{sid}" class="nd" data-wp="{sid}">{node}<text class="wt" x="{xt + 26}" y="{y + 4:.0f}">{e(_short(t["desc"], 50))}</text>'
                 f'<text class="cost" x="{xt + 26}" y="{y + 19:.0f}">{len(t["team"])} {"ruolo" if len(t["team"]) == 1 else "ruoli"}</text></a>')
        tr = "".join(f'<tr><td>{e(m["nome"])}</td><td>{e({"done": "ha lavorato", "prog": "al lavoro", "stop": "senza consegna", "todo": "previsto"}[m["stato"]])}</td><td>{e(eur(m["spesa"]))}</td></tr>' for m in t["team"])
        cards.append(f'<details class="wpc" id="{sid}"><summary><span class="dot {stt}"></span><b>{e(t["desc"])}</b> <span class="muted">· {e(fn)} · {lab[stt]}</span></summary>'
                     + (f'<p class="meta"><span class="lbl">Spesa del task:</span> {e(eur(t["spesa"]))}</p>' if t["spesa"] is not None else "")
                     + f'<p class="lbl">Team</p><div class="tbl"><table><thead><tr><th>Ruolo</th><th>Stato</th><th>Spesa</th></tr></thead><tbody>{tr}</tbody></table></div></details>')
    g.append("</svg>")
    legend = ('<p class="legend"><span><span class="dot done"></span>Fatto</span><span><span class="dot prog"></span>In corso</span>'
              '<span><span class="dot todo"></span>Da fare</span></p>')
    js = ("<script>(function(){function o(h){var d=document.getElementById(h);if(!d)return;"
          "document.querySelectorAll('details.wpc').forEach(function(x){x.classList.remove('sel')});d.open=true;d.classList.add('sel');d.scrollIntoView({block:'nearest',behavior:'smooth'});}"
          "document.querySelectorAll('a.nd').forEach(function(a){a.addEventListener('click',function(ev){ev.preventDefault();o(a.getAttribute('data-wp'));history.replaceState(null,'','#'+a.getAttribute('data-wp'));});});"
          "if(location.hash)o(location.hash.slice(1));})();</script>")
    return ('<section class="card" id="albero"><h2>Albero del progetto</h2><p class="muted">Clicca un task per vederne il team e la spesa. '
            f'Lo genera lo strumento dai file del progetto.</p>{legend}<div class="treebox">{"".join(g)}</div><div class="wplist">{"".join(cards)}</div>{js}</section>')


def pagina(src, albero_html=""):
    m = re.search(r"^#\s+(.+?)\s*$", src, re.M)
    titolo = re.sub(r"[*`]", "", m.group(1)) if m else "Vista del Manager"
    mancano = [f'<a href="{h}">{t}</a>' for h, t in (("documenti.html", "Documenti di progetto"), ("storico.html", "Storico delle decisioni")) if h not in src]
    nav = '<nav class="nav"><b>Vista</b>' + "".join(mancano) + "</nav>" if mancano else ""
    return PAGE_HEAD.replace("@@TITLE@@", e(titolo)) + f'<div class="wrap">{nav}<main class="card">{md_to_html(src)}</main>{albero_html}</div></body></html>'


def pagina_storico(src):
    """`storico.html`: l'elenco completo delle iniziative e delle decisioni, scritto dal Manager AI in `storico.md` (CR-052, D-052-3)."""
    nav = '<nav class="nav"><a href="index.html">Vista</a><b>Storico delle decisioni</b><a href="documenti.html">Documenti di progetto</a></nav>'
    if src is None or not src.strip():
        corpo = "<h1>Storico delle decisioni</h1><p>Non c'è ancora nulla da leggere qui.</p>"; titolo = "Storico delle decisioni"
    else:
        m = re.search(r"^#\s+(.+?)\s*$", src, re.M)
        titolo = re.sub(r"[*`]", "", m.group(1)) if m else "Storico delle decisioni"
        corpo = md_to_html(src)
    return PAGE_HEAD.replace("@@TITLE@@", e(titolo)) + f'<div class="wrap">{nav}<main class="card">{corpo}</main></div></body></html>'


def _titolo(t):
    """Titolo di una sezione `##` confrontabile: senza ornamenti (`*`, `_`, apici inversi, `:` finale), in minuscolo."""
    return re.sub(r"[*_`]", "", t).strip().rstrip(":").strip().casefold()


def _parole(righe):
    """Parole del riassunto (CR-052): senza segni di elenco, righe di tabella, citazioni, enfasi e URL dei collegamenti; solo ciò che ha una lettera o una cifra."""
    n = 0
    for r in righe:
        if re.match(r"^\s*\|?[\s:|-]+\|?\s*$", r): continue
        r = re.sub(r"^\s*(>\s*)+", "", r)
        r = re.sub(r"^\s*([-*+]|\d+[.)])\s+", "", r)
        r = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", r).replace("|", " ")
        r = re.sub(r"[*`]", " ", r)
        n += sum(1 for t in r.split() if re.search(r"[^\W_]", t))
    return n


def controlla_forma(src):
    """Controlla la forma executive (CR-052, D-052-4). Restituisce (errori, avvisi): ogni errore dice che cosa correggere."""
    sezioni, cur, fence, prima, h1, nav = [], None, False, [], 0, 0   # sezioni: [titolo, [righe], numero di voci ###]
    err, fuori = [], 0
    for line in src.splitlines():
        if line.strip().startswith("```"):
            fence = not fence
            if cur: cur[1].append(line)
            continue
        if fence:
            if cur: cur[1].append(line)
            continue
        m = re.match(r"^(#{1,6})(.*)$", line)
        if m:
            n, resto = len(m.group(1)), m.group(2)
            if n == 2 and re.match(r"^\s+\S", resto) or n == 2 and not resto.strip():
                cur = [resto.strip(), [], 0]; sezioni.append(cur); continue
            if n == 3:
                if re.match(r"^\s+\S", resto):
                    if cur and _titolo(cur[0]) == "in evidenza": cur[2] += 1
                    else: fuori += 1
                else: err.append("c'è un titolo `###` senza spazio o senza testo: scrivi `### Titolo della voce`.")
                continue
            if n >= 4:
                err.append("ci sono titoli di quarto livello o più profondi (`####`): le voci hanno solo il titolo `###`; il resto è testo.")
                continue
            if n == 1 and re.match(r"^\s+\S", resto):
                h1 += 1
                if h1 == 2: err.append("c'è più di un titolo `#`: ne serve uno solo, in cima. Per dividere il testo usa le voci `###` di «In evidenza».")
                continue
        if cur: cur[1].append(line); continue
        if line.strip():
            if not re.sub(r"\[[^\]]*\]\([^)]*\)|[\s·|\-–—,/]", "", line) and nav < 2: nav += 1
            else: prima.append(line)
    nomi = [_titolo(t[0]) for t in sezioni]
    if "in evidenza" not in nomi and "il resto in breve" not in nomi:
        return [], ["questa Vista è nella forma precedente (cinque punti): la impagino lo stesso. Per passare alla forma executive scrivi solo "
                    "`## In evidenza` (da una a quattro voci `###`, per valore e poi per attualità) e `## Il resto in breve` (al massimo 300 parole), "
                    "e sposta l'elenco completo in `eiraman/vista/storico.md`."]
    if "in evidenza" not in nomi: err.append("manca la sezione `## In evidenza`: è obbligatoria, con da una a quattro voci.")
    if nomi.count("in evidenza") > 1: err.append("«In evidenza» compare più di una volta: tienine una sola.")
    if nomi.count("il resto in breve") > 1: err.append("«Il resto in breve» compare più di una volta: tienine una sola.")
    if "in evidenza" in nomi and "il resto in breve" in nomi and nomi.index("il resto in breve") < nomi.index("in evidenza"):
        err.append("«Il resto in breve» sta prima di «In evidenza»: l'ordine è «In evidenza», poi «Il resto in breve».")
    if prima: err.append("c'è testo tra il titolo e la prima sezione: sopra le sezioni sono ammessi solo il titolo `#` e una o due righe fatte soltanto di collegamenti. Sposta quel testo nella prima voce di «In evidenza».")
    if fence: err.append("c'è un blocco di codice (```) non chiuso: chiudilo con ``` oppure toglilo.")
    for t in sezioni:
        if _titolo(t[0]) in ("in evidenza", "il resto in breve"): continue
        err.append(f"c'è una sezione `## {t[0]}` che la forma executive non prevede: le sezioni sono solo «In evidenza» e «Il resto in breve».")
    for t in sezioni:
        if _titolo(t[0]) == "in evidenza":
            if t[2] == 0: err.append("«In evidenza» non ha voci: scrivine da una a quattro, ciascuna con un titolo `###` e poche frasi.")
            elif t[2] > 4: err.append(f"«In evidenza» ha {t[2]} voci: tienine al massimo quattro, le più rilevanti per valore e attualità, e porta le altre in «Il resto in breve» o nello storico.")
        if _titolo(t[0]) == "il resto in breve":
            parole = _parole(t[1])
            if parole > 300: err.append(f"«Il resto in breve» ha {parole} parole: ne bastano 300 al massimo. Accorcia o sposta il dettaglio nello storico.")
    if fuori: err.append(f"ci sono {fuori} titoli `###` fuori da «In evidenza»: le voci con titolo stanno solo lì; nel resto usa paragrafi o elenchi.")
    return err, []


def _file_ordinario(path):
    """Vero se il file esiste ed è un file ordinario, non un collegamento simbolico."""
    return os.path.isfile(path) and not os.path.islink(path)


def main():
    if sys.argv[1:] == ["--version"]:
        print(f"vista_manager.py {__version__}"); return 0
    global _REG, _PREFIX
    root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
    reg = _REG = os.path.join(root, "eiraman")
    src = os.path.join(reg, "vista", "manager.md")
    out_dir = os.path.join(reg, "vista")
    def rifiuta(righe):
        for x in righe: print(x, file=sys.stderr)
        if os.path.exists(os.path.join(out_dir, "index.html")): print("La pagina che si vede resta quella precedente.", file=sys.stderr)
        return 1
    ddoc = os.path.join(out_dir, "doc")
    cand = [reg, out_dir, os.path.join(out_dir, "index.html"), os.path.join(out_dir, "storico.html"), os.path.join(out_dir, "documenti.html"), ddoc]
    if os.path.isdir(ddoc) and not os.path.islink(ddoc): cand += [os.path.join(ddoc, f) for f in os.listdir(ddoc)]
    for c in cand:
        if os.path.islink(c):
            return rifiuta([f"{c} è un collegamento simbolico: lo strumento non scrive attraverso i collegamenti. Sostituiscilo con una cartella o un file veri. Non ho scritto nessuna pagina."])
    if os.path.lexists(src) and not _file_ordinario(src):
        return rifiuta([f"{src} non è un file ordinario (è un collegamento o altro): scrivi la Vista in un file vero. Non ho scritto nessuna pagina."])
    sto = os.path.join(out_dir, "storico.md")
    if os.path.lexists(sto) and not _file_ordinario(sto):
        return rifiuta([f"{sto} non è un file ordinario (è un collegamento o altro): scrivi lo storico in un file vero. Non ho scritto nessuna pagina."])
    try:
        testo = open(src, encoding="utf-8").read()
    except OSError:
        sys.exit(f"Manca {src}: la Vista del Manager la scrive il Manager AI (profilo governo/manager-ai).")
    if not testo.strip(): sys.exit(f"{src} è vuoto.")
    try: s = json.load(open(os.path.join(reg, "stato.json"), encoding="utf-8"))
    except Exception: s = {}
    if not isinstance(s, dict): s = {}
    errori, avvisi = controlla_forma(testo)
    for a in avvisi: print("Avviso: " + a, file=sys.stderr)
    if errori:
        return rifiuta([f"La Vista non rispetta la forma executive; correggi {src} e rilancia (non ho scritto nessuna pagina):"] + ["  - " + x for x in errori])
    write_docs(s, reg, out_dir)                          # prima i documenti: md_to_html conosce così le pagine generate
    _PREFIX = "../"
    out = os.path.join(out_dir, "index.html")
    with open(out, "w", encoding="utf-8") as f: f.write(pagina(testo, albero(root, s)))
    try: storico = open(sto, encoding="utf-8").read()
    except OSError: storico = None
    with open(os.path.join(out_dir, "storico.html"), "w", encoding="utf-8") as f: f.write(pagina_storico(storico))
    print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
