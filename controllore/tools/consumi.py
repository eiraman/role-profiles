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
Stampa anche, dagli eventi `compattazione` di `tools/memoria.py` (CR-055), quanti riassunti ha avuto ogni sessione di governo.
Lo esegue `fine_turno.py` a ogni fine turno del Coordinatore AI; `passo.py` mette il superamento dell'80% e del 100% del tetto
in prima riga e a 100% non propone avvii.

Uso: python3 tools/consumi.py [--root DIR] [--trascrizioni DIR] [--listino FILE]
     python3 tools/consumi.py --stima [--turni N] [--root DIR] [--trascrizioni DIR] [--listino FILE]
Con `--stima` (CR-036, D27) non scrive nulla: per ogni sessione e per ogni agente stampa il contesto attuale (token dell'ultimo
turno), il costo dell'ultimo turno e quello medio, il listino con la fascia oltre i 100.000 token (Haiku) e il costo atteso di N
turni in più (default 10, al costo dell'ultimo turno: il contesto cresce, la stima è prudente). Lo usa il Manager AI sulle anomalie.
Listino: prezzi per milione di token (input, output, lettura cache, scrittura cache) per famiglia di modello, nella valuta del
listino. Predefinito: quello di questo file (USD). Un file `eiraman/listino.json` o `--listino` lo sostituisce:
  {"valuta": "USD", "cambio": {"EUR": 0.92}, "modelli": {"haiku": [..4 prezzi..], "sonnet": [...], "opus": [...]}}
Se la valuta del tetto non è quella del listino e `cambio` non la dichiara, la spesa è contata 1 a 1 e l'evento lo dice
(stima prudente se la valuta del listino vale meno di quella del tetto, da correggere nel listino).
Un numero non misurato è «sconosciuto», mai zero: senza cartella delle trascrizioni lo strumento non scrive nulla."""
import collections, glob, json, os, re, sys
from datetime import datetime, timezone

__version__ = "0.2.2"
# `fasce`: oltre `oltre` token di richiesta (input + cache) un turno si paga ai prezzi della fascia (Haiku 5.5: cinque volte tanto; scritture e
# letture della cache in proporzione, perché il listino non le dà). Fable 5.2: 8 in ingresso, 40 in uscita, 0,20 lettura, 10 scrittura.
LISTINO = {"valuta": "USD", "cambio": {},
           "modelli": {"fable": [8, 40, 0.2, 10], "opus": [4, 20, 0.2, 5], "sonnet": [2, 10, 0.1, 2.5], "haiku": [0.1, 0.5, 0.01, 0.125]},
           "fasce": {"haiku": {"oltre": 100000, "prezzi": [0.5, 2.5, 0.05, 0.625]}}}
CAMPI = ("input_tokens", "output_tokens", "cache_read_input_tokens", "cache_creation_input_tokens")
INTESTAZIONE = re.compile(r"^@([a-z0-9-]+) [a-z0-9-]+ #\S+ T:\S+ W0\.2", re.M)
USCITA = re.compile(r"^OUT: ([^\s;]+)", re.M)      # primo file di uscita dell'ordine Wire: lega la spesa di un agente al suo task


def cartella_trascrizioni(root):
    base = os.environ.get("CLAUDE_CONFIG_DIR") or os.path.expanduser("~/.claude")
    return os.path.join(base, "projects", re.sub(r"[^A-Za-z0-9]", "-", os.path.abspath(root)))


def _testo(c):
    return c if isinstance(c, str) else " ".join(x.get("text", "") for x in (c or []) if isinstance(x, dict))


def leggi(path):
    """(modello, turni, token per campo, ruolo dall'ordine Wire o None, elenco dei token per turno). Un messaggio dell'assistente conta una volta."""
    u, visti, modello, ruolo, coord, per_turno, uscita = collections.Counter(), set(), None, None, False, [], None
    for line in open(path, encoding="utf-8", errors="replace"):
        try: d = json.loads(line)
        except Exception: continue
        m = d.get("message") or {}
        if m.get("role") == "user" and ruolo is None:
            tx = _testo(m.get("content"))
            h = INTESTAZIONE.search(tx)
            if h:
                ruolo = h.group(1)
                o = USCITA.search(tx)
                uscita = o.group(1) if o else None
            if "sei il coordinatore ai" in tx.lower(): coord = True
        if m.get("role") == "assistant" and isinstance(m.get("usage"), dict) and m.get("id") not in visti:
            visti.add(m.get("id")); modello = m.get("model") or modello
            t = tuple(int(m["usage"].get(k) or 0) for k in CAMPI)
            per_turno.append(t)
            for k, v in zip(CAMPI, t): u[k] += v
    return modello, len(visti), u, ("coordinator" if coord else ruolo), per_turno, uscita


def fattore(L, cur):
    """(fattore dal listino alla valuta del tetto, nota se il cambio non è dichiarato)."""
    if cur == L["valuta"]: return 1.0, ""
    if (L.get("cambio") or {}).get(cur): return float(L["cambio"][cur]), ""
    return 1.0, f"cambio {L['valuta']}/{cur} non dichiarato nel listino: contato 1 a 1"


def prezzi_turno(listino, modello, turno):
    """Prezzi (input, output, lettura, scrittura cache) per milione di quel turno: la fascia se la richiesta supera la soglia del modello."""
    p = prezzo(listino, modello)
    if p is None: return None
    m = str(modello or "").lower()
    for fam, f in (listino.get("fasce") or {}).items():
        if fam in m and turno[0] + turno[2] + turno[3] > int(f.get("oltre", 0)): return f.get("prezzi") or p
    return p


def costo_turno(listino, modello, turno):
    p = prezzi_turno(listino, modello, turno)
    return sum(v * c for v, c in zip(turno, p or (0, 0, 0, 0))) / 1e6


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
        modello, turni, u, ruolo, per_turno, uscita = leggi(f)
        if prezzo(L, modello) is None and turni: senza_prezzo.add(str(modello))
        costo = sum(costo_turno(L, modello, t) for t in per_turno)
        sub = os.sep + "subagents" + os.sep in f
        agente = ruolo or "agente" if sub else ("Coordinatore AI" if ruolo == "coordinator" else "Manager AI")   # le sessioni principali: Manager AI o Coordinatore AI
        ult = per_turno[-1] if per_turno else None
        righe.append({"file": os.path.basename(f)[:-6], "agente": agente, "modello": modello,
                      "turni": turni, "token": dict(u), "costo": round(costo, 4), "out": uscita,
                      "contesto": (ult[0] + ult[2] + ult[3]) if ult else None,
                      "costo_ultimo_turno": costo_turno(L, modello, ult) if ult else None})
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
    f, nota_cambio = fattore(L, cur)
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
                                 "per_sessione": [{k: x[k] for k in ("file", "agente", "modello", "turni", "costo", "contesto")} for x in righe]},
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


def stima(root, trascrizioni=None, listino_path=None, n=10):
    """Testo della stima per sessione e per agente (non scrive nulla). None se le trascrizioni mancano."""
    L = carica_listino(root, listino_path)
    r = calcola(root, trascrizioni, L)
    if r is None: return None
    righe, senza_prezzo = r
    o = [f"Listino ({L['valuta']} per milione di token: ingresso, uscita, lettura cache, scrittura cache)"]
    for fam, p in L["modelli"].items():
        f = (L.get("fasce") or {}).get(fam)
        o.append(f"  {fam}: {', '.join(str(x) for x in p)}" + (f"; oltre {f['oltre']} token di richiesta: {', '.join(str(x) for x in f['prezzi'])}" if f else ""))
    o += ["", f"Stima per sessione e agente: contesto attuale, costo dell'ultimo turno e medio, costo atteso di {n} turni in più (all'ultimo turno)",
          "  agente | modello | turni | contesto | ultimo turno | medio | +%d turni | speso" % n]
    tot_n = 0.0
    for x in righe:
        if not x["turni"]: continue
        ult = x["costo_ultimo_turno"] or 0.0
        att = ult * n; tot_n += att
        fascia = ""
        f = next((v for fam, v in (L.get("fasce") or {}).items() if fam in str(x["modello"]).lower()), None)
        if f and x["contesto"] is not None:
            fascia = f" [oltre {f['oltre']}: fascia alta]" if x["contesto"] > f["oltre"] else f" [sotto {f['oltre']}: mancano {f['oltre'] - x['contesto']} token alla fascia alta]"
        o.append(f"  {x['agente']} ({x['file'][:8]}) | {x['modello']} | {x['turni']} | {x['contesto']}{fascia} | {ult:.4f} | {x['costo'] / x['turni']:.4f} | {att:.2f} | {x['costo']:.2f}")
    o.append(f"Somma di +{n} turni su tutte le sessioni: {tot_n:.2f} {L['valuta']}; per un solo agente vale la sua colonna «+{n} turni».")
    if senza_prezzo: o.append("Modelli senza prezzo nel listino (contati 0): " + ", ".join(senza_prezzo))
    return "\n".join(o)


def compattazioni(root):
    """CR-055 (D-055-4): quanti riassunti ha avuto ciascuna sessione di governo (eventi `compattazione` di ambiente.jsonl)."""
    n = collections.Counter()
    try:
        for line in open(os.path.join(root, "eiraman", "ambiente.jsonl"), encoding="utf-8", errors="replace"):
            try: d = json.loads(line)
            except Exception: continue
            if isinstance(d, dict) and d.get("evento") == "compattazione": n[str(d.get("ruolo") or "?")] += 1
    except OSError:
        pass
    return dict(n)


def main(a):
    if a == ["--version"]:
        print(f"consumi.py {__version__}"); return 0
    root, tr, lp, st, n = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd(), None, None, False, 10
    while a:
        if a[0] == "--stima": st, a = True, a[1:]
        elif a[0] == "--turni" and len(a) > 1: n, a = int(a[1]), a[2:]
        elif a[0] == "--root" and len(a) > 1: root, a = a[1], a[2:]
        elif a[0] == "--trascrizioni" and len(a) > 1: tr, a = a[1], a[2:]
        elif a[0] == "--listino" and len(a) > 1: lp, a = a[1], a[2:]
        else: sys.exit("uso: consumi.py [--stima [--turni N]] [--root DIR] [--trascrizioni DIR] [--listino FILE]")
    root = os.path.abspath(root)
    if st:
        t = stima(root, tr, lp, n)
        c = compattazioni(root)      # CR-055 (D-055-4): i riassunti per sessione di governo, anche se la stima non è possibile
        riga = "Compattazioni (riassunti e prosecuzioni) per sessione di governo: " + (", ".join(f"{k} {v}" for k, v in sorted(c.items())) or "nessuna")
        if t is None:
            print("stima non possibile: cartella delle trascrizioni mancante (la spesa resta «sconosciuta»)"); print(riga); return 1
        print(t); print(riga)
        return 0
    tot = aggiorna(root, tr, lp)
    if tot is None:
        print("spesa non misurabile: cartella delle trascrizioni o eiraman/stato.json mancante (la spesa resta «sconosciuta»)")
        return 1
    print(f"speso {tot:.2f} (aggiornato eiraman/stato.json e eiraman/ambiente.jsonl)")
    c = compattazioni(root)      # CR-055 (D-055-4)
    if c: print("compattazioni (riassunti e prosecuzioni) per sessione di governo: " + ", ".join(f"{k} {v}" for k, v in sorted(c.items())))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
