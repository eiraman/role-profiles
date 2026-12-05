#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
# SPDX-License-Identifier: Apache-2.0
"""Controllo deterministico del formato Eiraman Wire (registro `_dialetto/wire.json`).

Uso: python3 valida_wire.py <messaggio.wire> [...]
Il registro si trova accanto allo strumento (cartella `_strumenti/` del registro: `../_dialetto/wire.json`), oppure nel
kit di un progetto (`tools/` accanto a `role-profiles/`: `../role-profiles/_dialetto/wire.json`), oppure nel registro che contiene `controllore/tools/`
(`../../_dialetto/wire.json`), oppure dal percorso della variabile EIRAMAN_WIRE. È la stessa forma che applica l'hook `registra_agente.py`.
Esce con 1 se un messaggio non rispetta il formato: un messaggio respinto non si consegna (Guida §12)."""
import json, os, re, sys

__version__ = "0.7.0"
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def percorso_wire():
    for p in (os.environ.get("EIRAMAN_WIRE"), os.path.join(BASE, "_dialetto", "wire.json"),
              os.path.join(BASE, "role-profiles", "_dialetto", "wire.json"),
              os.path.join(BASE, "..", "_dialetto", "wire.json")):
        if p and os.path.isfile(p): return p
    return None

def carica():
    p = percorso_wire()
    if not p: raise FileNotFoundError("wire.json non trovato (cercato in _dialetto/ e in role-profiles/_dialetto/)")
    return json.load(open(p, encoding="utf-8"))

def libero(v):
    """Il valore senza codice (`…`) e senza parole citate («…», "…"): lì i controlli sui simboli non guardano."""
    return re.sub(r"`[^`]*`|\"[^\"]*\"|«[^»]*»", "", v)

def intestazione(testo, W):
    righe = testo.strip("\n").split("\n")
    return re.match(W["intestazione"], righe[0]) if righe else None

def modulo_abstract(m, W):
    """Il modulo `abstract` di wire.json se l'intestazione è quella di un handover abstract (`T:abstract`, CR-047 regole 3 e 4); altrimenti None."""
    ab = W.get("abstract")
    return ab if (ab and m and m.group("task") == ab.get("task", "abstract")) else None

def errori_tgt(v, W):
    """Il campo TGT di un ordine di revisione (CR-047, regola 10): tre parti, `object …` ; `claim …` ; `against …`, ciascuna con un contenuto."""
    parti = (W.get("revisione") or {}).get("parti") or ["object", "claim", "against"]
    el = [x.strip() for x in v.split(W.get("separatore_elementi", " ; ").strip())]
    if len(el) != len(parti) or any(not e.startswith(p + " ") or not e[len(p):].strip() for e, p in zip(el, parti)):
        return ["campo TGT: servono tre parti nell'ordine «%s», ciascuna con un contenuto" % " ; ".join(p + " <…>" for p in parti)]
    return []

def check(testo, W, ctx=None):
    err = []; righe = testo.rstrip("\n").split("\n")
    m = re.match(W["intestazione"], righe[0]) if righe else None
    ab = modulo_abstract(m, W)
    campi = ab["campi"] if ab else W["campi"]
    if not m: err.append("intestazione non valida")
    elif W.get("mittenti") and not ab and m.group("da") not in W["mittenti"]:
        err.append("mittente «%s» non ammesso: %s" % (m.group("da"), " o ".join(W["mittenti"])))
    tetto_msg = ab.get("messaggio_caratteri", W["limiti"]["messaggio_caratteri"]) if ab else W["limiti"]["messaggio_caratteri"]
    if len(testo) > tetto_msg: err.append(f"messaggio oltre {tetto_msg} caratteri")
    ordine = []; valori = {}
    for i, r in enumerate(righe[1:], 2):
        c = re.match(r"^([A-Z]+): (.+)$", r)
        if not c: err.append(f"riga {i}: non è un campo «CHIAVE: valore»"); continue
        k, v = c.groups()
        if k not in campi: err.append(f"riga {i}: campo «{k}» non ammesso"); continue
        ordine.append(k); valori.setdefault(k, v)
        lim = W["limiti"].get("campo_caratteri_" + k, W["limiti"]["campo_caratteri"])     # IN può essere più lungo: tutti i file che servono al ruolo (CR-037)
        if len(v) > lim: err.append(f"riga {i}: campo {k} oltre {lim} caratteri")
        if k == "VRD" and v.split()[0] not in W["verdetti"]: err.append(f"riga {i}: verdetto «{v.split()[0]}» non ammesso")
        if k == "DX" and v.split()[0] not in W["diagnosi"]: err.append(f"riga {i}: diagnosi «{v.split()[0]}» non ammessa")
        if k == "TGT": err += [f"riga {i}: " + x for x in errori_tgt(v, W)]
        senza = libero(v)
        for s in sorted(W["simboli_vietati"], key=len, reverse=True):
            if s in ("!", "!!"):
                if re.search(r"!{1,2}(?=\s|\w|$)", senza) and "!=" not in senza: err.append(f"riga {i}: simbolo «!» o «!!» vietato: scrivi obblighi e divieti nei campi MUST e NEVER"); break
            elif s in senza: err.append(f"riga {i}: simbolo «{s}» vietato"); break
    if ordine != sorted(ordine, key=campi.index): err.append("campi fuori ordine: " + " ".join(campi))
    if len(ordine) != len(set(ordine)): err.append("campo ripetuto: un campo una sola volta, più elementi separati da « ; » e numerati")
    if ab:      # abstract (CR-047, regola 3): tutti i campi fissi, ciascuno una volta e non vuoto, non solo il file
        vuoti = {re.sub(r"[\W_]+", "", x.lower()) for x in ab.get("segnaposto_vuoti", [])}
        ctx = ctx or {}
        for k in campi:
            if k not in valori: err.append("abstract: manca il campo %s (%s)" % (k, ab.get("significato", {}).get(k, ""))); continue
            n = re.sub(r"[\W_]+", "", valori[k].lower())      # senza punteggiatura: «n/a», «n.a.», «??», «---» sono vuoti
            # segnaposto per regola, non per elenco: al più due caratteri («ok», «no», «xx», «-»), un solo carattere ripetuto («xxxx», «0000»), o una voce di `segnaposto_vuoti`
            if len(n) <= 2 or len(set(n)) == 1 or n in vuoti: err.append("abstract: il campo %s è vuoto: scrivi il contenuto, o «none» se non c'è nulla" % k)
            elif n == "none":
                if k in ab.get("senza_none", []): err.append("abstract: il campo %s non può essere «none»: dice che cosa è stato ricevuto o prodotto" % k)
                elif k == "KNW" and ctx.get("costruzione"): err.append("abstract: KNW non può essere «none» in un pacchetto di costruzione: scrivi che cosa deve sapere chi prosegue")
                elif k == "NEG" and ctx.get("rifiuti"): err.append("abstract: NEG non può essere «none»: il pacchetto ha %d rifiuti della revisione registrati" % ctx["rifiuti"])
    return err

def main(a):
    if a == ["--version"]: print(f"valida_wire.py {__version__}"); return 0
    try: W = carica()
    except FileNotFoundError as ex: print(ex, file=sys.stderr); return 2
    bad = 0
    for f in a:
        e = check(open(f, encoding="utf-8").read(), W)
        print(("OK   " if not e else "NO   ") + f)
        for x in e: print("     - " + x)
        bad += bool(e)
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
