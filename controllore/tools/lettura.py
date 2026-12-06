#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
# SPDX-License-Identifier: Apache-2.0
"""Mappa di lettura per ruolo · Eiraman (CR-053)

Il contesto è una risorsa finita: un agente che legge tutto il proprio profilo all'avvio spende attenzione su parti che
non gli servono ancora. Il campo `lettura` di `profilo.json` è una mappa, non un riassunto: dice quali sezioni di
`PROFILO.md` leggere subito (`subito`), quali aprire al verificarsi di una situazione (`su_evento`) e che cosa il ruolo
non deve mai aprire (`mai`). La mappa non aggiunge e non cambia regole del profilo (R7: non si controlla con uno
strumento, la verifica spetta al revisore indipendente).

Schema (profilo):
  "lettura": {
    "subito": ["1. Identità e scopo", "5. Azioni vietate"],
    "su_evento": [{"quando": "Quando la revisione respinge la tua consegna", "leggi": ["3. Responsabilità"]}],
    "mai": []
  }

Regole controllate da `controlla` (numerazione della specifica CR-053):
  R1  ogni riferimento è il testo esatto di un'intestazione `## ` o `### ` di `PROFILO.md`, senza i cancelletti e lo spazio.
      Un testo che corrisponde a più di un'intestazione è ambiguo ed è un errore.
  R2  copertura: ogni intestazione `## ` è citata (in `subito` o in almeno un `su_evento.leggi`), da sola o tramite TUTTE
      le sue sottosezioni `### `.
  R3  una intestazione sta in `subito` o in `su_evento`, non in entrambi (può comparire in più voci di `su_evento`).
      Padre o figli, non tutti e due: se una `## ` è citata (ovunque) non si cita nessuna delle sue `### `.
  R4  quota di parole in `subito` sul totale di `PROFILO.md`: errore oltre il 65%, avviso oltre il 50% (vedi sotto).
      Meccanica: la `## ` il cui testo contiene «Azioni vietate», «Regole di comunicazione» o «Limiti dichiarati» sta in
      `subito` (se è divisa, tutte le sue `### `): errore altrimenti.
  R5  `su_evento`: da 1 a 12 voci; `quando` comincia con «Quando» o «Se», è lungo al massimo 140 caratteri e ha almeno
      4 parole («Quando serve» e «Se necessario» sono troppo generici); `leggi` ha almeno un riferimento.
  R6  `mai` è una lista di stringhe; non è vuota per i ruoli sotto hard blinding o independent context e in quel caso
      nomina `eiraman/abstract/` e `eiraman/abstract/LEZIONI.md`; nessun riferimento di `subito` o `su_evento` coincide con
      una voce di `mai` (uguaglianza, senza distinguere maiuscole, con il testo dell'intestazione o con `<file>#<testo>`).
      Eccezione: per l'id `revisore-ai` i due percorsi non sono obbligatori (deve restare non vuota): il suo profilo (§4) gli
      consente di leggere `eiraman/abstract/`, e la mappa non inventa un divieto che il profilo non contiene (R7).
      Il ruolo sotto blinding si decide dall'id, come in `passo.py` (`VERIFICATORE_RE`, `PROTETTI`, Design Thinking
      Facilitator): `passo.py` aggiunge un criterio di fase (membri del gruppo della Scoperta) che dall'id non si vede.

Premessa e introduzioni si leggono sempre. Il testo fra il titolo e la prima `## ` (la «premessa») e il testo introduttivo di
una `## ` coperta tramite le sue `### ` non si possono citare: si leggono subito per regola, e le loro parole contano in
`subito`. La frase fissa che segue il blocco lo dice all'agente.

Come si contano le parole (R4). Si contano le sequenze di caratteri non spazio. Ogni intestazione `##` o `###` possiede le
parole delle righe fra la sua riga e la successiva intestazione di livello 1, 2 o 3 (la riga dell'intestazione e le righe
`####` e successive contano come testo della sezione). Una sezione `##` citata contiene anche le parole delle sue
sottosezioni `###` che la mappa non cita da sole (né in `subito` né in `su_evento`); una sottosezione citata da sola
conta soltanto le proprie. Il totale è il numero di parole dell'intero file. Titolo, riga di versione e premessa (nel profilo) e l'introduzione di una
`##` coperta tramite i figli entrano in `subito`.

Variante del Coordinatore AI (`controllore/lettura.json`). Il Coordinatore AI non ha `profilo.json`: la mappa sta in
`lettura.json` (chiave `lettura`, più `id`) e ogni riferimento è `"<file>#<intestazione>"`, con `<file>` fra
`CONTROLLORE.md` e `RIFERIMENTO.md`. Un riferimento senza `#` (solo il nome del file) vale per il file intero. Le
intestazioni citabili sono quelle di livello 1, 2 e 3: la mappa del Coordinatore AI può citare titoli `# `, `## ` e `### ` (il titolo di `RIFERIMENTO.md` introduce regole che stanno prima della
sezione 1) e vanno coperte tutte quelle di livello 1 e 2 di `RIFERIMENTO.md`, direttamente (una `# ` non si copre tramite
i figli); le sezioni `##` si coprono anche tramite tutte le `###`. `su_evento` non ha il tetto di 12 voci. Regola di classe: una
intestazione il cui testo contiene «Limiti invalicabili» (divieti permanenti, che il ruolo non può riconoscere senza averli
letti) sta in `subito`. La quota R4 si calcola sul totale dei due file.

Uso:
  python3 lettura.py --controlla <cartella profilo>...   controlla R1-R6; stampa le parole (totale, `subito`, percentuale); esce con 1 se c'è un errore
  python3 lettura.py --tutti <radice registro>           controlla ogni cartella con `profilo.json` (e `controllore/` con `lettura.json`)
  python3 lettura.py --blocco <cartella profilo>         stampa il blocco XML che `passo.py --ordine` mette nell'ordine
  python3 lettura.py --autotest                          prove in memoria, con un controllo negativo per ogni regola
  python3 lettura.py --version

Solo libreria standard.
"""
import json, os, re, sys

__version__ = "0.1.0"

SOGLIA_AVVISO = 50.0      # R4: oltre questa quota di parole in `subito` c'è un avviso
SOGLIA_ERRORE = 65.0      # R4: oltre questa quota è un errore
MAX_SU_EVENTO = 12        # R5 (non vale per il Coordinatore AI)
MAX_QUANDO = 140          # R5: caratteri
MIN_PAROLE_QUANDO = 4     # R5: sotto, la situazione è troppo generica
FILE_CONTROLLORE = ("CONTROLLORE.md", "RIFERIMENTO.md")

# Ruoli sotto hard blinding o independent context: stesso criterio di `passo.py` (VERIFICATORE_RE, PROTETTI, HARD_BLINDING).
VERIFICATORE_RE = re.compile(r"(tester|revisore|reviewer|giudice|security-officer)")
PROTETTI = ("security-officer", "revisore-sicurezza", "revisore-privacy", "giudice-k1", "revisore-ai")
HARD_BLINDING = ("facilitatore-design-thinking",)
SENZA_PERCORSI_OBBLIGATORI = ("revisore-ai",)   # il suo profilo (§4) può leggere eiraman/abstract/: i percorsi non sono obbligatori in `mai`
MAI_OBBLIGATORI = ("eiraman/abstract/", "eiraman/abstract/LEZIONI.md")

PREMESSA = "Leggi sempre la premessa del profilo e, se è fra gli ingressi, `FAMIGLIA.md` per intero. "
FRASE_FISSA = ("Leggi ora soltanto le sezioni elencate in `subito`; apri una sezione di `su_evento` quando si verifica la sua "
               "situazione; non aprire mai ciò che è elencato in `mai`.")
FRASE_FISSA_SENZA_MAI = ("Leggi ora soltanto le sezioni elencate in `subito`; apri una sezione di `su_evento` quando si "
                         "verifica la sua situazione.")

HEAD_RE = re.compile(r"^(#{1,6})[ \t]+(\S.*?)[ \t]*$")
FENCE_RE = re.compile(r"^ {0,3}(```|~~~)")


def sotto_blinding(ident):
    """Vero se il ruolo (id del profilo) lavora sotto hard blinding o independent context, con il test di `passo.py`."""
    r = str(ident or "")
    return bool(VERIFICATORE_RE.search(r)) or r in PROTETTI or r in HARD_BLINDING


# ---- lettura del testo ----
def intestazioni(testo):
    """Elenco delle intestazioni di livello 1, 2 e 3 (fuori dai blocchi di codice) e parole prima della prima.
    Ogni voce: livello, testo, riga, parole (proprie), figli (indici delle `###` di una `##`), padre."""
    out, pre, cur, recinto = [], 0, None, None
    for n, riga in enumerate(testo.splitlines(), 1):
        f = FENCE_RE.match(riga)
        if f:
            if recinto is None: recinto = f.group(1)
            elif recinto == f.group(1): recinto = None
        h = None if (f or recinto) else HEAD_RE.match(riga)
        if h and len(h.group(1)) <= 3:
            cur = {"livello": len(h.group(1)), "testo": h.group(2), "riga": n, "parole": 0, "figli": [], "padre": None}
            out.append(cur)
            continue
        p = len(riga.split())
        if cur is None: pre += p
        else: cur["parole"] += p
    ultimo2 = None
    for i, e in enumerate(out):
        if e["livello"] == 2: ultimo2 = i
        elif e["livello"] == 1: ultimo2 = None
        elif e["livello"] == 3 and ultimo2 is not None:
            e["padre"] = ultimo2; out[ultimo2]["figli"].append(i)
    return out, pre


def _esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def _lista_str(v):
    return isinstance(v, list) and all(isinstance(x, str) and x.strip() for x in v)


def _e_controllore(lettura):
    """Vero se i riferimenti della mappa sono della forma `<file>#<intestazione>` (variante del Coordinatore AI)."""
    refs = list(lettura.get("subito") or [])
    for v in lettura.get("su_evento") or []:
        if isinstance(v, dict): refs += list(v.get("leggi") or [])
    return any(isinstance(r, str) and (r in FILE_CONTROLLORE or r.split("#", 1)[0] in FILE_CONTROLLORE) for r in refs)


# ---- controllo ----
def analizza(lettura, docs, ident, variante="profilo"):
    """Controlla una mappa `lettura` (dict) sui testi `docs` ({nome file: testo}); `variante` è "profilo" o "controllore".
    Restituisce (errori, avvisi, conteggi); conteggi = {"totale", "subito", "percentuale"} (parole)."""
    err, avv = [], []
    ctrl = variante == "controllore"
    if not isinstance(lettura, dict):
        return ["lettura: deve essere un oggetto con `subito`, `su_evento` e `mai`"], [], None
    for k in lettura:
        if k not in ("subito", "su_evento", "mai"): err.append(f"lettura: chiave non prevista «{k}» (ammesse: subito, su_evento, mai)")
    parsed = {nome: intestazioni(t) for nome, t in docs.items()}
    citabili = (1, 2, 3) if ctrl else (2, 3)
    nomi = {}                                    # testo -> [(doc, indice)]
    for nome, (hs, _pre) in parsed.items():
        for i, h in enumerate(hs):
            if h["livello"] in citabili: nomi.setdefault((nome, h["testo"]), []).append((nome, i))
    parole = {}                                  # chiave -> parole proprie
    for nome, (hs, pre) in parsed.items():
        for i, h in enumerate(hs): parole[(nome, i)] = h["parole"]
        parole[(nome, "pre")] = pre
    totale = sum(len(t.split()) for t in docs.values())

    def risolvi(rif, dove):
        """Un riferimento -> insieme di chiavi (intestazioni, più il testo prima della prima intestazione per un file intero)."""
        if not isinstance(rif, str) or not rif.strip():
            err.append(f"{dove}: riferimento vuoto o non testuale"); return None
        doc, testo = None, rif
        if ctrl:
            if rif in docs:
                hs, _ = parsed[rif]
                return {(rif, i) for i in range(len(hs))} | {(rif, "pre")}
            if "#" not in rif:
                err.append(f"{dove}: «{rif}» non è un file ({', '.join(sorted(docs))}) né `<file>#<intestazione>`"); return None
            doc, testo = rif.split("#", 1)
            if doc not in docs:
                err.append(f"{dove}: file «{doc}» sconosciuto in «{rif}» (ammessi: {', '.join(sorted(docs))})"); return None
            trovati = nomi.get((doc, testo), [])
        else:
            doc = next(iter(docs))
            trovati = nomi.get((doc, testo), [])
        if not trovati:
            err.append(f"R1 {dove}: «{rif}» non è il testo esatto di un'intestazione {'`#`, `##` o `###`' if ctrl else '`##` o `###`'} di {doc}"); return None
        if len(trovati) > 1:
            err.append(f"R1 {dove}: «{rif}» corrisponde a {len(trovati)} intestazioni di {doc}: ambigua"); return None
        return {trovati[0]}

    def lista(valore, dove):
        if not isinstance(valore, list):
            err.append(f"{dove}: deve essere una lista"); return []
        visti, out = set(), []
        for r in valore:
            if isinstance(r, str) and r in visti: err.append(f"{dove}: «{r}» è ripetuto"); continue
            visti.add(r); out.append(r)
        return out

    # subito
    sub_rif = lista(lettura.get("subito"), "lettura.subito") if "subito" in lettura else []
    if "subito" not in lettura or not sub_rif: err.append("R4 lettura.subito: manca o è vuoto: serve almeno ciò che il ruolo deve sapere dal primo passo")
    S = set(); S_ref = []; DS = set(); DE = set()      # DS, DE: solo riferimenti a un'intestazione (senza l'espansione di un file intero)
    for r in sub_rif:
        k = risolvi(r, "lettura.subito")
        if k is not None:
            S |= k; S_ref.append(r)
            if len(k) == 1: DS |= k
    # su_evento
    ev = lettura.get("su_evento")
    voci = []
    if "su_evento" not in lettura: err.append("R5 lettura.su_evento: manca")
    elif not isinstance(ev, list): err.append("R5 lettura.su_evento: deve essere una lista di voci {quando, leggi}")
    else:
        voci = ev
        if len(voci) < 1: err.append("R5 lettura.su_evento: serve almeno una voce")
        if not ctrl and len(voci) > MAX_SU_EVENTO: err.append(f"R5 lettura.su_evento: {len(voci)} voci, al massimo {MAX_SU_EVENTO}")
    E = set(); E_ref = []; visti_q = set()
    for n, v in enumerate(voci, 1):
        dove = f"lettura.su_evento[{n}]"
        if not isinstance(v, dict): err.append(f"R5 {dove}: deve essere un oggetto {{quando, leggi}}"); continue
        for k in v:
            if k not in ("quando", "leggi"): err.append(f"{dove}: chiave non prevista «{k}»")
        q = v.get("quando")
        if not isinstance(q, str) or not q.strip(): err.append(f"R5 {dove}.quando: manca o è vuoto")
        else:
            if not re.match(r"(Quando|Se)\b", q): err.append(f"R5 {dove}.quando: deve cominciare con «Quando» o «Se»: «{q}»")
            if len(q) > MAX_QUANDO: err.append(f"R5 {dove}.quando: {len(q)} caratteri, al massimo {MAX_QUANDO}")
            if len(q.split()) < MIN_PAROLE_QUANDO: err.append(f"R5 {dove}.quando: troppo generico (meno di {MIN_PAROLE_QUANDO} parole): «{q}»")
            if q in visti_q: err.append(f"R5 {dove}.quando: ripetuto: «{q}»")
            visti_q.add(q)
        lg = v.get("leggi")
        if not isinstance(lg, list) or not lg: err.append(f"R5 {dove}.leggi: serve almeno un riferimento"); continue
        for r in lista(lg, f"{dove}.leggi"):
            k = risolvi(r, f"{dove}.leggi")
            if k is not None:
                E |= k; E_ref.append(r)
                if len(k) == 1: DE |= k
    # R3
    both = sorted({parsed_t(parsed, k) for k in (S & E) if k[1] != "pre"})
    if both: err.append("R3 una intestazione sta sia in `subito` sia in `su_evento`: " + "; ".join(f"«{b}»" for b in both))
    # R3: padre o figli, non tutti e due
    for nome, (hs, _pre) in parsed.items():
        for i, h in enumerate(hs):
            if h["livello"] == 2 and (nome, i) in (DS | DE):
                fc = [hs[j]["testo"] for j in h["figli"] if (nome, j) in (DS | DE)]
                if fc: err.append(f"R3 «{h['testo']}» è citata insieme a una sua sottosezione ({'; '.join('«'+x+'»' for x in fc)}): cita il padre o i figli, non tutti e due")
    # R2
    tutti = S | E
    for nome, (hs, _pre) in parsed.items():
        if ctrl and nome != "RIFERIMENTO.md": continue
        for i, h in enumerate(hs):
            soglia = 1 if ctrl else 2
            if h["livello"] < soglia or h["livello"] > 2: continue
            if (nome, i) in tutti: continue
            if h["livello"] == 2 and h["figli"] and all((nome, j) in tutti for j in h["figli"]): continue
            esito = "citala, o cita tutte le sue sottosezioni `###`" if h["livello"] == 2 else "citala"
            err.append(f"R2 {nome}: l'intestazione «{h['testo']}» non è raggiungibile dalla mappa: {esito}")
    # R4: parole in subito (una `##` citata porta con sé le `###` non citate da sole)
    conta = set(S)
    for nome, (hs, _pre) in parsed.items():
        for i, h in enumerate(hs):
            if (nome, i) in S and h["livello"] == 2:
                for j in h["figli"]:
                    if (nome, j) not in tutti: conta.add((nome, j))
    if not ctrl:      # premessa e introduzioni si leggono sempre
        for nome, (hs, _pre) in parsed.items():
            conta.add((nome, "pre"))
            for i, h in enumerate(hs):
                if h["livello"] == 1: conta.add((nome, i))
                elif h["livello"] == 2 and (nome, i) not in tutti and h["figli"]: conta.add((nome, i))
        for nome, (hs, _pre) in parsed.items():      # R4 meccanica
            for i, h in enumerate(hs):
                if h["livello"] == 2 and re.search(r"azioni vietate|regole di comunicazione|limiti dichiarati", h["testo"], re.I):
                    ok = (nome, i) in S or (h["figli"] and all((nome, j) in S for j in h["figli"]))
                    if not ok: err.append(f"R4 «{h['testo']}» deve stare in `subito` (da sola o con tutte le sue sottosezioni)")
    if ctrl:      # divieti permanenti: sempre in subito
        for nome, (hs, _pre) in parsed.items():
            for i, h in enumerate(hs):
                if re.search(r"limiti invalicabili", h["testo"], re.I) and (nome, i) not in S:
                    err.append(f"R4 {nome}: «{h['testo']}» deve stare in `subito` (sono divieti permanenti)")
    sw = sum(parole.get(k, 0) for k in conta)
    pct = 100.0 * sw / totale if totale else 0.0
    if pct > SOGLIA_ERRORE: err.append(f"R4 lettura.subito: {pct:.0f}% delle parole ({sw} su {totale}), oltre il limite del {SOGLIA_ERRORE:.0f}%")
    elif pct > SOGLIA_AVVISO: avv.append(f"R4 lettura.subito: {pct:.0f}% delle parole ({sw} su {totale}), oltre l'obiettivo del {SOGLIA_AVVISO:.0f}%")
    # R6
    mai = lettura.get("mai")
    if "mai" not in lettura: err.append("R6 lettura.mai: manca (usa [] se il profilo non vieta nessuna lettura)")
    elif not _lista_str(mai): err.append("R6 lettura.mai: deve essere una lista di stringhe non vuote")
    else:
        if sotto_blinding(ident):
            if not mai: err.append(f"R6 lettura.mai: vuoto, ma il ruolo «{ident}» lavora sotto hard blinding o independent context")
            elif ident not in SENZA_PERCORSI_OBBLIGATORI:
                resto = " ".join(mai).replace("eiraman/abstract/LEZIONI.md", " ")
                if "eiraman/abstract/LEZIONI.md" not in " ".join(mai): err.append("R6 lettura.mai: deve nominare `eiraman/abstract/LEZIONI.md`")
                if "eiraman/abstract/" not in resto: err.append("R6 lettura.mai: deve nominare `eiraman/abstract/` (gli abstract di consegna dei pacchetti)")
        norm = {m.strip().lower() for m in mai}
        for r in S_ref + E_ref:
            t = r.split("#", 1)[1] if (ctrl and "#" in r) else r
            if r.strip().lower() in norm or t.strip().lower() in norm:
                err.append(f"R6 la mappa manda a leggere «{r}», che è elencato in `mai`")
    return err, avv, {"totale": totale, "subito": sw, "percentuale": pct}


def parsed_t(parsed, k):
    """Testo dell'intestazione di una chiave (file, indice)."""
    return parsed[k[0]][0][k[1]]["testo"]


def carica(cartella):
    """Legge una cartella. Restituisce (lettura, docs, ident, variante, errori)."""
    js, md = os.path.join(cartella, "profilo.json"), os.path.join(cartella, "PROFILO.md")
    lj = os.path.join(cartella, "lettura.json")
    if not os.path.isfile(js) and os.path.isfile(lj):
        try: d = json.load(open(lj, encoding="utf-8"))
        except Exception as ex: return None, {}, None, "controllore", [f"lettura.json non valido: {ex}"]
        docs, e = {}, []
        for f in FILE_CONTROLLORE:
            p = os.path.join(cartella, f)
            if os.path.isfile(p): docs[f] = open(p, encoding="utf-8").read()
            else: e.append(f"manca {f}")
        if "lettura" not in d: e.append("lettura.json: manca la chiave `lettura`")
        return d.get("lettura"), docs, d.get("id", "controllore"), "controllore", e
    e = [f"manca {os.path.basename(f)}" for f in (js, md) if not os.path.isfile(f)]
    if e: return None, {}, None, "profilo", e
    try: p = json.load(open(js, encoding="utf-8"))
    except Exception as ex: return None, {}, None, "profilo", [f"profilo.json non valido: {ex}"]
    if "lettura" not in p: return None, {}, p.get("id"), "profilo", ["profilo.json: manca il campo `lettura` (CR-053)"]
    return p["lettura"], {"PROFILO.md": open(md, encoding="utf-8").read()}, p.get("id"), "profilo", []


def esamina(cartella):
    """(errori, avvisi, conteggi) di una cartella di profilo o del Coordinatore AI."""
    lettura, docs, ident, variante, e = carica(cartella)
    if e: return e, [], None
    return analizza(lettura, docs, ident, variante)


def controlla(cartella):
    """Controlla R1-R6 su `<cartella>/profilo.json` e `<cartella>/PROFILO.md` (o `lettura.json` del Coordinatore AI).
    Restituisce l'elenco degli errori: vuoto significa che la mappa è valida. Gli avvisi (R4 oltre il 50%) si leggono con `esamina`."""
    return esamina(cartella)[0]


def blocco_lettura(profilo, cartella):
    """Blocco XML della mappa, che `passo.py --ordine` scrive nell'ordine dopo l'elenco degli ingressi, seguito dalla frase fissa.
    Restituisce "" se il profilo non ha `lettura`. `cartella` è il percorso della cartella del profilo (come lo vuole l'ordine)."""
    l = (profilo or {}).get("lettura")
    if not isinstance(l, dict): return ""
    c = os.path.normpath(cartella) if cartella else "."
    attr = c if _e_controllore(l) else (c + "/PROFILO.md")
    righe = [f'<lettura profilo="{_esc(attr)}">', f"<subito>{_esc('; '.join(map(str, l.get('subito') or [])))}</subito>"]
    for v in l.get("su_evento") or []:
        righe.append(f'<su_evento quando="{_esc(v.get("quando", ""))}">{_esc("; ".join(map(str, v.get("leggi") or [])))}</su_evento>')
    mai = l.get("mai") or []
    if mai: righe.append(f"<mai>{_esc('; '.join(map(str, mai)))}</mai>")
    righe.append("</lettura>")
    frase = FRASE_FISSA if mai else FRASE_FISSA_SENZA_MAI
    righe.append(frase if _e_controllore(l) else PREMESSA + frase)
    return "\n".join(righe)


def cartelle_registro(radice):
    """Ogni cartella sotto `radice` con un `profilo.json`, o con un `lettura.json` (Coordinatore AI)."""
    out = []
    for d, sub, files in os.walk(radice):
        sub[:] = sorted(x for x in sub if not x.startswith(".") and x not in ("_strumenti", "_tools", "node_modules"))
        if "profilo.json" in files or ("lettura.json" in files and "CONTROLLORE.md" in files): out.append(d)
    return sorted(out)


# ---- autotest ----
_PROFILO_PROVA = """# Role Profile · Prova

Versione 1.0.0 · 2026-12-06 · Metodo: x

## 1. Identità e scopo
""" + "alfa " * 100 + """

## 2. Metodi
""" + "beta " * 100 + """

## 3. Responsabilità
Introduzione.
### 3.1 Produci
""" + "gamma " * 100 + """
### 3.2 Rispondi
""" + "delta " * 100 + """

## 4. Azioni vietate
""" + "eps " * 100 + """

```
## non è una intestazione
```
"""


def _mappa(**kw):
    m = {"subito": ["1. Identità e scopo", "4. Azioni vietate"],
         "su_evento": [{"quando": "Quando la revisione respinge la tua consegna", "leggi": ["2. Metodi", "3. Responsabilità"]}],
         "mai": []}
    m.update(kw)
    return m


def _prova(m, ident="ruolo", docs=None, variante="profilo"):
    return analizza(m, docs or {"PROFILO.md": _PROFILO_PROVA}, ident, variante)


def autotest():
    ko = []

    def attesa(nome, cond):
        print(("ok   " if cond else "FAIL ") + nome)
        if not cond: ko.append(nome)

    def ha(errori, sigla):
        return any(sigla in e for e in errori)

    e, a, c = _prova(_mappa())
    attesa("mappa valida: nessun errore", not e and c["totale"] > 0)
    attesa("R4: i `###` non citati contano nel `##` (1 e 4 = 200 parole su ~500)", 35 < c["percentuale"] < 50)
    e, a, c = _prova(_mappa(su_evento=[{"quando": "Quando la revisione respinge la tua consegna", "leggi": ["2. Metodi", "3.1 Produci", "3.2 Rispondi"]}]))
    attesa("R2: un `##` si copre con tutti i figli `###`", not e)
    e, _, _ = _prova(_mappa(su_evento=[{"quando": "Quando la revisione respinge la tua consegna", "leggi": ["2. Metodi", "3.1 Produci"]}]))
    attesa("R2 negativo: un solo figlio citato", ha(e, "R2") and "3. Responsabilità" in " ".join(e))
    e, _, _ = _prova(_mappa(su_evento=[{"quando": "Quando la revisione respinge la tua consegna", "leggi": ["3. Responsabilità"]}]))
    attesa("R2 negativo: `## 2. Metodi` non citato", ha(e, "R2") and "2. Metodi" in " ".join(e))
    e, _, _ = _prova(_mappa(subito=["1. Identità e scopo", "Intestazione inventata"]))
    attesa("R1 negativo: intestazione inesistente", ha(e, "R1"))
    e, _, _ = _prova(_mappa(subito=["1. Identità e scopo", "non è una intestazione"]))
    attesa("R1 negativo: titolo dentro un blocco di codice ignorato", ha(e, "R1"))
    e, _, _ = _prova(_mappa(subito=["1. Identità e scopo", "4. Azioni vietate", "Role Profile · Prova"]))
    attesa("R1 negativo: il titolo `#` non si cita in un profilo", ha(e, "R1"))
    doppio = _PROFILO_PROVA.replace("## 4. Azioni vietate", "## 4. Azioni vietate\n### Esempi\nx\n### Altro\ny") + "\n### Esempi\nz\n"
    e, _, _ = _prova(_mappa(su_evento=[{"quando": "Se serve un esempio concreto del lavoro", "leggi": ["Esempi", "2. Metodi", "3. Responsabilità"]}]), docs={"PROFILO.md": doppio})
    attesa("R1 negativo: testo di intestazione ambiguo", ha(e, "ambigua"))
    e, _, _ = _prova(_mappa(su_evento=[{"quando": "Quando la revisione respinge la tua consegna", "leggi": ["2. Metodi", "3. Responsabilità", "1. Identità e scopo"]}]))
    attesa("R3 negativo: intestazione in subito e in su_evento", ha(e, "R3"))
    e, _, _ = _prova(_mappa(su_evento=[{"quando": "Quando la revisione respinge la tua consegna", "leggi": ["2. Metodi", "3. Responsabilità"]},
                                       {"quando": "Se arriva una richiesta fuori dal perimetro", "leggi": ["2. Metodi"]}]))
    attesa("R3: la stessa intestazione in più voci di su_evento è ammessa", not e)
    e, _, c = _prova(_mappa(subito=["1. Identità e scopo", "2. Metodi", "3. Responsabilità", "4. Azioni vietate"], su_evento=[{"quando": "Quando la revisione respinge la tua consegna", "leggi": ["3.1 Produci"]}]))
    attesa("R4 negativo: oltre il 65% è un errore", ha(e, "R4") and c["percentuale"] > 65)
    e, a, c = _prova(_mappa(subito=["1. Identità e scopo", "2. Metodi", "4. Azioni vietate"], su_evento=[{"quando": "Quando la revisione respinge la tua consegna", "leggi": ["3. Responsabilità"]}]))
    attesa("R4: fra il 50% e il 65% è solo un avviso", not e and a and 50 < c["percentuale"] <= 65)
    e, _, _ = _prova(_mappa(subito=[]))
    attesa("R4 negativo: `subito` vuoto", ha(e, "subito"))
    e, _, _ = _prova(_mappa(su_evento=[]))
    attesa("R5 negativo: nessuna voce di su_evento", ha(e, "R5"))
    voci13 = [{"quando": f"Quando si verifica il caso numero {i}", "leggi": ["2. Metodi", "3. Responsabilità"]} for i in range(13)]
    e, _, _ = _prova(_mappa(su_evento=voci13))
    attesa("R5 negativo: 13 voci", ha(e, "13 voci"))
    for q, nome in (("Allora leggi i metodi quando serve", "non comincia con Quando/Se"), ("Quando serve", "troppo generico"), ("Se necessario", "troppo generico"),
                    ("Quando " + "x" * 140, "oltre 140 caratteri"), ("", "vuoto")):
        e, _, _ = _prova(_mappa(su_evento=[{"quando": q, "leggi": ["2. Metodi", "3. Responsabilità"]}]))
        attesa(f"R5 negativo: quando {nome}", ha(e, "quando"))
    e, _, _ = _prova(_mappa(su_evento=[{"quando": "Quando la revisione respinge la tua consegna", "leggi": []}]))
    attesa("R5 negativo: leggi vuoto", ha(e, "leggi"))
    e, _, _ = _prova(_mappa(mai="eiraman/abstract/"))
    attesa("R6 negativo: mai non è una lista", ha(e, "R6"))
    e, _, _ = _prova(_mappa(), ident="tester-funzionale")
    attesa("R6 negativo: mai vuoto per un tester", ha(e, "R6") and "blinding" in " ".join(e))
    e, _, _ = _prova(_mappa(mai=["eiraman/abstract/"]), ident="revisore-sicurezza")
    attesa("R6 negativo: manca LEZIONI.md", ha(e, "LEZIONI.md"))
    e, _, _ = _prova(_mappa(mai=["eiraman/abstract/LEZIONI.md"]), ident="giudice-k1")
    attesa("R6 negativo: manca la cartella degli abstract", ha(e, "eiraman/abstract/` (gli abstract"))
    e, _, _ = _prova(_mappa(mai=["altro materiale vietato dal profilo"]), ident="revisore-ai")
    attesa("R6: revisore-ai senza i percorsi degli abstract passa", not e)
    e, _, _ = _prova(_mappa(), ident="revisore-ai")
    attesa("R6 negativo: revisore-ai con mai vuoto", ha(e, "R6"))
    e, _, _ = _prova(_mappa(mai=["altro materiale vietato dal profilo"]), ident="revisore-sicurezza")
    attesa("R6 negativo: un altro revisore senza i percorsi fallisce", ha(e, "LEZIONI.md"))
    for r in ("security-officer", "revisore-ai", "facilitatore-design-thinking", "revisore-test-qualita"):
        e, _, _ = _prova(_mappa(mai=["eiraman/abstract/", "eiraman/abstract/LEZIONI.md"]), ident=r)
        attesa(f"R6: mai completo per {r}", not e)
    e, _, _ = _prova(_mappa(), ident="developer")
    attesa("R6: mai [] ammesso per un ruolo senza blinding", not e)
    e, _, _ = _prova(_mappa(mai=["2. Metodi"]))
    attesa("R6 negativo: un riferimento è anche in mai", ha(e, "elencato in `mai`"))
    e, _, _ = _prova(_mappa(chiave=1))
    attesa("schema negativo: chiave non prevista", ha(e, "chiave non prevista"))
    # nuove regole (correzione 1)
    _, _, c0 = _prova(_mappa())
    t_pre = _PROFILO_PROVA.replace("Versione 1.0.0", "premessa " * 150 + "Versione 1.0.0")
    _, _, c1 = _prova(_mappa(), docs={"PROFILO.md": t_pre})
    attesa("A1: le parole della premessa contano in subito", c1["subito"] - c0["subito"] == 150)
    t_int = _PROFILO_PROVA.replace("Introduzione.", "intro " * 200)
    kids = [{"quando": "Quando la revisione respinge la tua consegna", "leggi": ["2. Metodi", "3.1 Produci", "3.2 Rispondi"]}]
    _, _, c2 = _prova(_mappa(su_evento=kids), docs={"PROFILO.md": t_int})
    _, _, c3 = _prova(_mappa(su_evento=kids))
    attesa("A1: l'introduzione di un `##` coperto dai figli conta in subito", c2["subito"] - c3["subito"] == 199)
    e, _, _ = _prova(_mappa(), docs={"PROFILO.md": t_pre})
    attesa("A1: la premessa non si cita (il titolo `#` è R1)", not e and ha(_prova(_mappa(subito=["Role Profile · Prova", "1. Identità e scopo", "4. Azioni vietate"]))[0], "R1"))
    e, _, _ = _prova(_mappa(subito=["1. Identità e scopo", "4. Azioni vietate", "3. Responsabilità"], su_evento=[{"quando": "Quando la revisione respinge la tua consegna", "leggi": ["2. Metodi", "3.1 Produci"]}]))
    attesa("A2 negativo: padre e figlio citati", any("insieme a una sua sottosezione" in x for x in e))
    e, _, _ = _prova(_mappa(su_evento=kids))
    attesa("A2: solo i figli (senza il padre) passa", not e)
    e, _, _ = _prova(_mappa(subito=["1. Identità e scopo"], su_evento=[{"quando": "Quando la revisione respinge la tua consegna", "leggi": ["2. Metodi", "3. Responsabilità", "4. Azioni vietate"]}]))
    attesa("A3 negativo: `Azioni vietate` in su_evento", any("deve stare in `subito`" in x for x in e))
    sp = _PROFILO_PROVA.replace("## 4. Azioni vietate\n", "## 4. Azioni vietate\n### 4.1 Mai\nuno due tre\n### 4.2 Sempre\nquattro cinque\n")
    base = {"quando": "Quando la revisione respinge la tua consegna", "leggi": ["2. Metodi", "3. Responsabilità"]}
    e, _, _ = _prova(dict(subito=["1. Identità e scopo", "4.1 Mai", "4.2 Sempre"], su_evento=[base], mai=[]), docs={"PROFILO.md": sp})
    attesa("A3: `Azioni vietate` divisa, tutti i figli in subito, passa", not e)
    e, _, _ = _prova(dict(subito=["1. Identità e scopo", "4.1 Mai"], su_evento=[dict(base, leggi=["2. Metodi", "3. Responsabilità", "4.2 Sempre"])], mai=[]), docs={"PROFILO.md": sp})
    attesa("A3 negativo: `Azioni vietate` divisa, un figlio in su_evento", any("deve stare in `subito`" in x for x in e))
    # variante del Coordinatore AI
    docs = {"CONTROLLORE.md": "# Nucleo\n" + "uno " * 50 + "\n## Regole\n" + "due " * 50,
            "RIFERIMENTO.md": "# Riferimento\nintro " * 30 + "\n## 1. Primo\n" + "tre " * 400 + "\n## 2. Secondo\n" + "quattro " * 400 + "\n### 2.1 Figlio\nx\n"}
    ok = {"subito": ["CONTROLLORE.md"], "su_evento": [
        {"quando": "Quando una regola rimanda a una CR del riferimento", "leggi": ["RIFERIMENTO.md#Riferimento"]},
        {"quando": "Se devi capire il primo argomento del lavoro", "leggi": ["RIFERIMENTO.md#1. Primo"]},
        {"quando": "Se devi capire il secondo argomento del lavoro", "leggi": ["RIFERIMENTO.md#2. Secondo"]}] + [
        {"quando": f"Quando si verifica un caso ulteriore numero {i}", "leggi": ["RIFERIMENTO.md#1. Primo"]} for i in range(12)], "mai": ["allegati/"]}
    e, a, c = analizza(ok, docs, "controllore", "controllore")
    attesa("controllore: mappa valida, più di 12 voci ammesse", not e)
    docs2 = dict(docs, **{"RIFERIMENTO.md": docs["RIFERIMENTO.md"] + "\n## 3. Limiti invalicabili\nnon fare\n"})
    ok2 = dict(ok, subito=["CONTROLLORE.md", "RIFERIMENTO.md#3. Limiti invalicabili"])
    e, _, _ = analizza(ok2, docs2, "controllore", "controllore")
    attesa("controllore: «Limiti invalicabili» in subito passa", not e)
    e, _, _ = analizza(dict(ok, su_evento=ok["su_evento"] + [{"quando": "Quando una richiesta tocca un divieto del profilo", "leggi": ["RIFERIMENTO.md#3. Limiti invalicabili"]}]), docs2, "controllore", "controllore")
    attesa("controllore negativo: «Limiti invalicabili» solo in su_evento", any("divieti permanenti" in x for x in e))
    bad = dict(ok, su_evento=ok["su_evento"][1:])
    e, _, _ = analizza(bad, docs, "controllore", "controllore")
    attesa("controllore negativo R2: il titolo `#` di RIFERIMENTO.md non coperto", ha(e, "R2") and "Riferimento" in " ".join(e))
    e, _, _ = analizza(dict(ok, subito=["CONTROLLORE.md#Inesistente"]), docs, "controllore", "controllore")
    attesa("controllore negativo R1: intestazione inesistente", ha(e, "R1"))
    e, _, _ = analizza(dict(ok, subito=["ALTRO.md#X"]), docs, "controllore", "controllore")
    attesa("controllore negativo: file sconosciuto", ha(e, "sconosciuto"))
    e, _, _ = analizza(dict(ok, subito=["CONTROLLORE.md", "RIFERIMENTO.md"]), docs, "controllore", "controllore")
    attesa("controllore negativo R3: file intero in subito e sezioni in su_evento", ha(e, "R3"))
    # blocco
    p = {"lettura": {"subito": ["1. A & B"], "su_evento": [{"quando": 'Quando leggi "<x>"', "leggi": ["2. C", "3. D"]}], "mai": ["eiraman/abstract/"]}}
    b = blocco_lettura(p, "sviluppo/developer")
    attesa("blocco: intestazione, escape e frase fissa",
           b.startswith('<lettura profilo="sviluppo/developer/PROFILO.md">') and "1. A &amp; B" in b and 'quando="Quando leggi &quot;&lt;x&gt;&quot;"' in b
           and "<mai>eiraman/abstract/</mai>" in b and "</lettura>\nLeggi sempre la premessa del profilo e, se è fra gli ingressi, `FAMIGLIA.md` per intero. Leggi ora soltanto" in b and "non aprire mai" in b)
    attesa("blocco: vuoto senza `lettura`", blocco_lettura({"id": "x"}, "a/b") == "")
    attesa("blocco: senza mai niente elemento mai", "<mai>" not in blocco_lettura({"lettura": dict(p["lettura"], mai=[])}, "a/b"))
    print("AUTOTEST", "FALLITO: " + "; ".join(ko) if ko else "superato")
    return 0 if not ko else 1


# ---- riga di comando ----
def _stampa(cartella):
    e, a, c = esamina(cartella)
    if c: det = f"parole {c['totale']}, subito {c['subito']} ({c['percentuale']:.0f}%)"
    else: det = "parole non calcolate"
    print(("OK   " if not e else "NO   ") + cartella + "  " + det)
    for x in a: print("     ! " + x)
    for x in e: print("     - " + x)
    return bool(e)


def main(argv):
    if argv[:1] == ["--version"]: print(f"lettura.py {__version__}"); return 0
    if argv[:1] == ["--autotest"]: return autotest()
    if argv[:1] == ["--controlla"] and len(argv) > 1:
        return 1 if sum(_stampa(d) for d in argv[1:]) else 0
    if argv[:1] == ["--tutti"] and len(argv) == 2:
        cart = cartelle_registro(argv[1])
        if not cart: print("nessuna cartella con profilo.json"); return 1
        bad = sum(_stampa(d) for d in cart)
        print(f"{len(cart)} cartelle, {bad} con errori")
        return 1 if bad else 0
    if argv[:1] == ["--blocco"] and len(argv) == 2:
        d = argv[1]
        for nome in ("profilo.json", "lettura.json"):
            p = os.path.join(d, nome)
            if os.path.isfile(p):
                b = blocco_lettura(json.load(open(p, encoding="utf-8")), d)
                print(b if b else "(nessuna mappa di lettura: l'ordine resta senza blocco)"); return 0
        print(f"manca profilo.json in {d}"); return 1
    print(__doc__.split("Uso:")[1].split("Solo libreria")[0].rstrip()); return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
