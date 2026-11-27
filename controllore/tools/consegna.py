#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
# SPDX-License-Identifier: Apache-2.0
"""Un comando per evento dell'Interprete · Eiraman (C2 della review del pilota 4)

Per ogni evento l'Interprete fa i controlli di formato, scrive i file e il registro con un solo comando. Se un controllo
fallisce il comando esce con errore e non scrive nulla.

Uso:
  python3 tools/consegna.py manager <bozza.md> [--root DIR]
      Messaggio per il Manager. Controlla: parole entro il tetto (400), citazioni alla lettera nelle risposte del Manager
      (`manager/risposta-*.md`); elenca le parole del metodo usate (da spiegare: non blocca). Scrive `manager/messaggio-NN.md`
      con il numero successivo e la riga in `eiraman/interprete/registro.jsonl`.
  python3 tools/consegna.py coordinatore <risposta.txt> <bozza.wire> [--root DIR]
      Risposta del Manager e messaggio Wire per il Coordinatore AI. Salva la risposta alla lettera in `manager/risposta-NN.md`;
      controlla il Wire (`valida_wire.py`, mittente interprete, `NEXT` solo «record…» o «do not record…») e le citazioni, che
      devono comparire alla lettera nella risposta; scrive la copia in `eiraman/wire/NNNN-interprete-to-coordinator.md` e la
      riga del registro. Poi l'Interprete manda il testo al Coordinatore AI con un solo messaggio.
Rigenera la Vista dopo la scrittura."""
import glob, json, os, re, sys
from datetime import datetime, timezone

__version__ = "0.1.0"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
TETTO_PAROLE = 400


def norm(t): return " ".join(t.split())


def citazioni(t):
    return [m for pair in re.findall(r'"([^"]+)"|«([^»]+)»', t) for m in pair if m]


def prossimo(cartella, prefisso, cifre, suffisso=""):
    n = 0
    for f in glob.glob(os.path.join(cartella, prefisso + "*")):
        m = re.match(re.escape(prefisso) + r"(\d+)", os.path.basename(f))
        if m: n = max(n, int(m.group(1)))
    return n + 1


def riga_registro(root, d):
    p = os.path.join(root, "eiraman", "interprete"); os.makedirs(p, exist_ok=True)
    d = dict(data=datetime.now(timezone.utc).strftime("%Y-%m-%d"), **d)
    with open(os.path.join(p, "registro.jsonl"), "a", encoding="utf-8") as f: f.write(json.dumps(d, ensure_ascii=False) + "\n")


def risposte_del_manager(root, extra=""):
    return norm(" ".join([open(f, encoding="utf-8").read() for f in glob.glob(os.path.join(root, "manager", "risposta-*.md"))] + [extra]))


def manager(root, bozza):
    import conta_messaggio as CM
    t = open(bozza, encoding="utf-8").read()
    parole = len(re.findall(r"\S+", t))
    usati = [x for x in CM.TERMINI if re.search(r"(?<!\w)" + re.escape(x) + r"(?!\w)", t)]
    cit, err = citazioni(t), []
    if parole > TETTO_PAROLE: err.append(f"{parole} parole: oltre il tetto di {TETTO_PAROLE} (Guida §12)")
    corpo = risposte_del_manager(root)
    manca = [c for c in cit if norm(c) not in corpo]
    err += [f"citazione non trovata alla lettera nelle risposte del Manager: «{c}»" for c in manca]
    if err: sys.exit("NON consegnato:\n- " + "\n- ".join(err))
    cart = os.path.join(root, "manager"); os.makedirs(cart, exist_ok=True)
    n = prossimo(cart, "messaggio-", 2)
    rel = f"manager/messaggio-{n:02d}.md"
    with open(os.path.join(root, rel), "w", encoding="utf-8") as f: f.write(t)
    riga_registro(root, {"verso": "coordinator->manager", "originale": os.path.relpath(bozza, root), "esito": rel, "A": "n/a", "B": f"pass: {len(cit)} citazioni alla lettera" if cit else "n/a",
                         "C": f"pass: {parole} parole (tetto {TETTO_PAROLE}); parole del metodo: " + (", ".join(usati) or "nessuna"), "manuale": "nessuno (consegna.py)"})
    import passo; passo.rigenera_vista(root)
    print(f"{rel}: {parole} parole, {len(cit)} citazioni trovate alla lettera; parole del metodo da spiegare: " + (", ".join(usati) or "nessuna"))
    return 0


def coordinatore(root, risposta, bozza):
    import valida_wire as VW
    resp = open(risposta, encoding="utf-8").read()
    msg = open(bozza, encoding="utf-8").read()
    try: W = json.load(open(os.path.join(root, "role-profiles", "_dialetto", "wire.json"), encoding="utf-8"))
    except Exception: W = VW.carica()
    err = VW.check(msg, W)
    m = VW.intestazione(msg, W)
    if m is not None:
        if m.group("da") != "interprete": err.append("il mittente del messaggio deve essere «interprete»")
        nx = next((r[6:] for r in msg.splitlines() if r.startswith("NEXT: ")), None)
        if nx is not None and not re.match(r"^(do not record|record)\b", nx.strip()):
            err.append("NEXT: solo come registrare la risposta («record as approval of option 1», «do not record as approval»); non scrivi che cosa fa il Coordinatore AI dopo")
    corpo = risposte_del_manager(root, resp)
    err += [f"citazione non trovata alla lettera nella risposta del Manager: «{c}»" for c in citazioni(msg) if norm(c) not in corpo]
    if err: sys.exit("NON consegnato:\n- " + "\n- ".join(err))
    cart = os.path.join(root, "manager"); os.makedirs(cart, exist_ok=True)
    n = prossimo(cart, "risposta-", 2)
    rr = f"manager/risposta-{n:02d}.md"
    with open(os.path.join(root, rr), "w", encoding="utf-8") as f: f.write(resp)
    w = os.path.join(root, "eiraman", "wire"); os.makedirs(w, exist_ok=True)
    k = prossimo(w, "", 4)
    rw = f"eiraman/wire/{k:04d}-interprete-to-coordinator.md"
    with open(os.path.join(root, rw), "w", encoding="utf-8") as f: f.write(msg)
    riga_registro(root, {"verso": "manager->coordinator", "originale": rr, "esito": rw, "A": "n/a",
                         "B": f"pass: {len(citazioni(msg))} citazioni alla lettera; Wire valido; NEXT solo di registrazione", "C": "n/a", "manuale": "nessuno (consegna.py)"})
    import passo; passo.rigenera_vista(root)
    print(f"{rr} e {rw} scritti; Wire valido, {len(citazioni(msg))} citazioni trovate alla lettera. Manda ora il testo del Wire al Coordinatore AI.")
    return 0


def main(a):
    if a == ["--version"]:
        print(f"consegna.py {__version__}"); return 0
    root = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
    if "--root" in a:
        i = a.index("--root"); root = a[i + 1]; a = a[:i] + a[i + 2:]
    root = os.path.abspath(root)
    if len(a) == 2 and a[0] == "manager": return manager(root, a[1])
    if len(a) == 3 and a[0] == "coordinatore": return coordinatore(root, a[1], a[2])
    sys.exit("uso: consegna.py manager <bozza.md> | consegna.py coordinatore <risposta.txt> <bozza.wire> [--root DIR]")


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
