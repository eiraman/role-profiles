#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
# SPDX-License-Identifier: Apache-2.0
"""Spesa misurata dalle trascrizioni · Eiraman (B3, review del pilota 4)

L'ambiente non riporta token né costo di un agente avviato (lo strumento Agent ritorna subito). Questo strumento li legge
dove sono: nelle trascrizioni di Claude Code del progetto (`~/.claude/projects/<cartella del progetto con ogni carattere
non alfanumerico sostituito da «-»>/`, i subagenti in `*/subagents/*.jsonl`). Somma i token per sessione e per agente
(ruolo letto dall'intestazione dell'ordine Wire), applica il listino, scrive:
  - in `eiraman/ambiente.jsonl` un evento `consumi` (`fonte: ambiente`) quando la spesa cambia;
  - in `eiraman/stato.json` il campo `budget.speso` (e `budget.sconosciuto: 0`, `budget.nota`), che la Vista mostra.
Lo esegue `fine_turno.py` a ogni fine turno del Coordinatore AI; `passo.py` mette il superamento dell'80% e del 100% del tetto
in prima riga e a 100% non propone avvii.

Uso: python3 tools/consumi.py [--root DIR] [--trascrizioni DIR] [--listino FILE]
Listino: prezzi per milione di token (input, output, lettura cache, scrittura cache) per famiglia di modello, nella valuta del
listino. Predefinito: quello di questo file (USD). Un file `eiraman/listino.json` o `--listino` lo sostituisce:
  {"valuta": "USD", "cambio": {"EUR": 0.92}, "modelli": {"haiku": [..4 prezzi..], "sonnet": [...], "opus": [...]}}
Se la valuta del tetto non è quella del listino e `cambio` non la dichiara, la spesa è contata 1 a 1 e l'evento lo dice
(stima prudente se la valuta del listino vale meno di quella del tetto, da correggere nel listino).
Un numero non misurato è «sconosciuto», mai zero: senza cartella delle trascrizioni lo strumento non scrive nulla."""
import collections, glob, json, os, re, sys
from datetime import datetime, timezone

__version__ = "0.1.1"
LISTINO = {"valuta": "USD", "cambio": {},
           "modelli": {"opus": [4, 20, 0.2, 5], "sonnet": [2, 10, 0.1, 2.5], "haiku": [0.1, 0.5, 0.01, 0.125]}}
CAMPI = ("input_tokens", "output_tokens", "cache_read_input_tokens", "cache_creation_input_tokens")
INTESTAZIONE = re.compile(r"^@([a-z0-9-]+) [a-z0-9-]+ #\S+ T:\S+ W0\.2", re.M)


def cartella_trascrizioni(root):
    base = os.environ.get("CLAUDE_CONFIG_DIR") or os.path.expanduser("~/.claude")
    return os.path.join(base, "projects", re.sub(r"[^A-Za-z0-9]", "-", os.path.abspath(root)))


def _testo(c):
    return c if isinstance(c, str) else " ".join(x.get("text", "") for x in (c or []) if isinstance(x, dict))


def leggi(path):
    """(modello, turni, token per campo, ruolo dall'ordine Wire o None). Un messaggio dell'assistente conta una volta."""
    u, visti, modello, ruolo, coord = collections.Counter(), set(), None, None, False
    for line in open(path, encoding="utf-8", errors="replace"):
        try: d = json.loads(line)
        except Exception: continue
        m = d.get("message") or {}
        if m.get("role") == "user" and ruolo is None:
            tx = _testo(m.get("content"))
            h = INTESTAZIONE.search(tx)
            if h: ruolo = h.group(1)
            if "sei il coordinatore ai" in tx.lower(): coord = True
        if m.get("role") == "assistant" and isinstance(m.get("usage"), dict) and m.get("id") not in visti:
            visti.add(m.get("id")); modello = m.get("model") or modello
            for k in CAMPI: u[k] += int(m["usage"].get(k) or 0)
    return modello, len(visti), u, ("coordinator" if coord else ruolo)


def prezzo(listino, modello):
    m = str(modello or "").lower()
    for fam, p in listino["modelli"].items():
        if fam in m: return p
    return None


def calcola(root, trascrizioni=None, listino=None):
    base = trascrizioni or os.environ.get("EIRAMAN_TRASCRIZIONI") or cartella_trascrizioni(root)
    if not os.path.isdir(base): return None
    L = listino or LISTINO
    righe, senza_prezzo = [], set()
    for f in sorted(glob.glob(os.path.join(base, "*.jsonl")) + glob.glob(os.path.join(base, "*", "subagents", "*.jsonl"))):
        modello, turni, u, ruolo = leggi(f)
        p = prezzo(L, modello)
        if p is None and turni: senza_prezzo.add(str(modello))
        costo = sum(u[k] * c for k, c in zip(CAMPI, p or (0, 0, 0, 0))) / 1e6
        sub = os.sep + "subagents" + os.sep in f
        agente = ruolo or "agente" if sub else ("Coordinatore AI" if ruolo == "coordinator" else "Manager AI")   # le sessioni principali: Manager AI o Coordinatore AI
        righe.append({"file": os.path.basename(f)[:-6], "agente": agente, "modello": modello,
                      "turni": turni, "token": dict(u), "costo": round(costo, 4)})
    if not righe: return None          # nessuna trascrizione: la spesa non è misurata (mai zero)
    return righe, sorted(senza_prezzo)


def carica_listino(root, path=None):
    for p in (path, os.path.join(root, "eiraman", "listino.json")):
        if p and os.path.isfile(p):
            try: return json.load(open(p, encoding="utf-8"))
            except Exception: pass
    return LISTINO


def aggiorna(root, trascrizioni=None, listino_path=None):
    """Calcola e scrive. Ritorna la spesa nella valuta del tetto, oppure None se non misurabile."""
    L = carica_listino(root, listino_path)
    r = calcola(root, trascrizioni, L)
    if r is None: return None
    righe, senza_prezzo = r
    sp = os.path.join(root, "eiraman", "stato.json")
    try: s = json.load(open(sp, encoding="utf-8"))
    except Exception: return None
    b = s.get("budget") if isinstance(s.get("budget"), dict) else {}
    cur = b.get("valuta") or L["valuta"]
    nota_cambio = ""
    if cur == L["valuta"]: f = 1.0
    elif (L.get("cambio") or {}).get(cur): f = float(L["cambio"][cur])
    else: f, nota_cambio = 1.0, f"cambio {L['valuta']}/{cur} non dichiarato nel listino: contato 1 a 1"
    tot = round(sum(x["costo"] for x in righe) * f, 2)
    per_agente = collections.Counter()
    for x in righe: per_agente[x["agente"]] += x["costo"] * f
    nota = f"Misurata dalle trascrizioni delle sessioni (tools/consumi.py), listino in {L['valuta']}" + (f"; {nota_cambio}" if nota_cambio else "") + \
           (f"; modello senza prezzo nel listino (contato 0): {', '.join(senza_prezzo)}" if senza_prezzo else "") + "."
    amb = os.path.join(root, "eiraman", "ambiente.jsonl")
    ultimo = None
    if os.path.isfile(amb):
        for line in open(amb, encoding="utf-8", errors="replace"):
            try: d = json.loads(line)
            except Exception: continue
            if isinstance(d, dict) and d.get("evento") == "consumi": ultimo = d
    t = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    if ultimo is None or abs(float(ultimo.get("speso", -1)) - tot) >= 0.005:
        with open(amb, "a", encoding="utf-8") as fo:
            fo.write(json.dumps({"evento": "consumi", "fonte": "ambiente", "data": t, "speso": tot, "valuta": cur, "nota": nota,
                                 "turni": sum(x["turni"] for x in righe),
                                 "per_agente": {k: round(v, 2) for k, v in sorted(per_agente.items())},
                                 "per_sessione": [{k: x[k] for k in ("file", "agente", "modello", "turni", "costo")} for x in righe]},
                                ensure_ascii=False) + "\n")
    lock = open(sp + ".lock", "w")
    try:
        try:
            import fcntl; fcntl.flock(lock, fcntl.LOCK_EX)
        except Exception: pass
        s = json.load(open(sp, encoding="utf-8"))
        b = s["budget"] if isinstance(s.get("budget"), dict) else {}
        b["speso"], b["sconosciuto"], b["nota"], b["misurato"] = tot, 0, nota, t
        s["budget"] = b
        with open(sp + ".tmp", "w", encoding="utf-8") as fo: json.dump(s, fo, ensure_ascii=False, indent=2)
        os.replace(sp + ".tmp", sp)
    finally:
        lock.close()
    return tot


def main(a):
    if a == ["--version"]:
        print(f"consumi.py {__version__}"); return 0
    root, tr, lp = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd(), None, None
    while a:
        if a[0] == "--root" and len(a) > 1: root, a = a[1], a[2:]
        elif a[0] == "--trascrizioni" and len(a) > 1: tr, a = a[1], a[2:]
        elif a[0] == "--listino" and len(a) > 1: lp, a = a[1], a[2:]
        else: sys.exit("uso: consumi.py [--root DIR] [--trascrizioni DIR] [--listino FILE]")
    root = os.path.abspath(root)
    tot = aggiorna(root, tr, lp)
    if tot is None:
        print("spesa non misurabile: cartella delle trascrizioni o eiraman/stato.json mancante (la spesa resta «sconosciuta»)")
        return 1
    print(f"speso {tot:.2f} (aggiornato eiraman/stato.json e eiraman/ambiente.jsonl)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
