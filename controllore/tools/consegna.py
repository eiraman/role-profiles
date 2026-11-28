#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
# SPDX-License-Identifier: Apache-2.0
"""Un comando per evento del Manager AI · Eiraman (C2 della review del pilota 4; CR-035)

Per ogni evento il Manager AI fa i controlli di formato, scrive i file e il registro con un solo comando. Se un controllo
fallisce il comando esce con errore e non scrive nulla.

Uso:
  python3 tools/consegna.py manager <bozza.md> [--root DIR]
      Messaggio per il Manager. Controlla: parole entro il tetto (400); al massimo 5 punti interrogativi fuori dalle
      citazioni (`limiti.domande_per_messaggio` in `eiraman/stato.json`: pilota 5, punto 2); le citazioni attribuite al
      Manager (introdotte da «ha scritto», «ha detto», «sue parole», «sua risposta» e simili) devono comparire alla lettera
      nelle sue risposte (`manager/risposta-*.md`); le altre citazioni (per esempio le formule di risposta proposte) danno un
      avviso e non bloccano; elenca le parole del metodo usate (da spiegare: non blocca). Scrive `manager/messaggio-NN.md`
      con il numero successivo e la riga in `eiraman/interprete/registro.jsonl` (il nome della cartella è rimasto).
  python3 tools/consegna.py coordinatore <risposta.txt> <bozza.wire> [--root DIR]
      Risposta del Manager e messaggio Wire per il Coordinatore AI. Salva la risposta alla lettera in `manager/risposta-NN.md`;
      controlla il Wire (`valida_wire.py`, mittente manager-ai o l'alias interprete, `NEXT` solo «record…» o «do not record…»)
      e le citazioni, che devono comparire alla lettera nella risposta; scrive la copia in
      `eiraman/wire/NNNN-manager-ai-to-coordinator.md` e la riga del registro. Poi il Manager AI manda il testo al Coordinatore
      AI con un solo messaggio.
  python3 tools/consegna.py stallo <bozza.wire> [--root DIR]
      Messaggio del Manager AI al Coordinatore AI per uno stallo: Wire valido, il solo campo `Q` (che comincia con «state»),
      nessuna risposta del Manager. Scrive la copia in `eiraman/wire/` e la riga del registro.
La Vista non si rigenera qui: la scrive il Manager AI e la impagina `vista_manager.py` (CR-035, sezione 5)."""
import glob, hashlib, json, os, re, sys
from datetime import datetime, timezone

__version__ = "0.3.0"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
TETTO_PAROLE = 400


def norm(t): return " ".join(t.split())


def impronta(t): return hashlib.sha256(norm(t).encode("utf-8")).hexdigest()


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


CUE = re.compile(r"\b(ha scritto|ha detto|ha risposto|ha confermato|scrive|sue parole|sua risposta|parole del Manager|risposta del Manager|"
                 r"dice|risponde|testualmente|alla lettera)\b[^«\"]{0,40}$", re.I)   # confini di parola: «rispondere», «indice», «scriverà» non contano


def citazioni_attribuite(t):
    """(attribuite al Manager, altre): una citazione è attribuita se poco prima c'è una formula come «ha scritto»."""
    att, altre = [], []
    for m in re.finditer(r'"([^"]+)"|«([^»]+)»', t):
        q = m.group(1) or m.group(2)
        (att if CUE.search(t[max(0, m.start() - 70):m.start()]) else altre).append(q)
    return att, altre


def senza_citazioni(t):
    """Il testo senza le parti fra virgolette («…», "…") e senza codice: lì i punti interrogativi non sono domande del messaggio."""
    return re.sub(r'"[^"]*"|«[^»]*»|`[^`]*`', " ", t)


def domande(t):
    return senza_citazioni(t).count("?")


def manager(root, bozza):
    import conta_messaggio as CM
    t = open(bozza, encoding="utf-8").read()
    ult = sorted(glob.glob(os.path.join(root, "manager", "messaggio-*.md")))
    if ult and impronta(open(ult[-1], encoding="utf-8").read()) == impronta(t):     # stessa bozza richiamata: nessun doppione (pilota 6)
        print(f"{os.path.relpath(ult[-1], root)}: identico alla bozza, già consegnato; nessun nuovo messaggio creato")
        return 0
    parole = len(re.findall(r"\S+", t))
    usati = [x for x in CM.TERMINI if re.search(r"(?<!\w)" + re.escape(x) + r"(?!\w)", t)]
    cit, err = citazioni(t), []
    att, altre = citazioni_attribuite(t)
    if parole > TETTO_PAROLE: err.append(f"{parole} parole: oltre il tetto di {TETTO_PAROLE} (Guida §12)")
    import passo
    lim, nq = passo.limite_domande(root), domande(t)
    if nq > lim: err.append(f"{nq} domande (punti interrogativi fuori dalle citazioni): oltre il limite di {lim} per messaggio; "
                            f"le altre vanno nel messaggio successivo")
    corpo = risposte_del_manager(root)
    manca = [c for c in att if norm(c) not in corpo]
    err += [f"citazione attribuita al Manager non trovata alla lettera nelle sue risposte: «{c}»" for c in manca]
    if err: sys.exit("NON consegnato:\n- " + "\n- ".join(err))
    for c in altre:
        if norm(c) not in corpo: sys.stderr.write(f"avviso: «{c}» non è attribuita al Manager e non compare nelle sue risposte (formula proposta?): non blocca\n")
    cart = os.path.join(root, "manager"); os.makedirs(cart, exist_ok=True)
    n = prossimo(cart, "messaggio-", 2)
    rel = f"manager/messaggio-{n:02d}.md"
    with open(os.path.join(root, rel), "w", encoding="utf-8") as f: f.write(t)
    riga_registro(root, {"verso": "coordinator->manager", "originale": os.path.relpath(bozza, root), "esito": rel, "A": "n/a", "B": f"pass: {len(att)} citazioni attribuite al Manager alla lettera; {len(altre)} altre" if cit else "n/a",
                         "C": f"pass: {parole} parole (tetto {TETTO_PAROLE}); {nq} domande (limite {lim}); parole del metodo: " + (", ".join(usati) or "nessuna"), "manuale": "nessuno (consegna.py)"})
    print(f"{rel}: {parole} parole, {len(att)} citazioni del Manager trovate alla lettera ({len(altre)} altre); parole del metodo da spiegare: " + (", ".join(usati) or "nessuna"))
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
        if m.group("da") not in ("manager-ai", "interprete"): err.append("il mittente del messaggio deve essere «manager-ai»")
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
    rw = f"eiraman/wire/{k:04d}-manager-ai-to-coordinator.md"
    with open(os.path.join(root, rw), "w", encoding="utf-8") as f: f.write(msg)
    riga_registro(root, {"verso": "manager->coordinator", "originale": rr, "esito": rw, "A": "n/a",
                         "B": f"pass: {len(citazioni(msg))} citazioni alla lettera; Wire valido; NEXT solo di registrazione", "C": "n/a", "manuale": "nessuno (consegna.py)"})
    print(f"{rr} e {rw} scritti; Wire valido, {len(citazioni(msg))} citazioni trovate alla lettera. Manda ora il testo del Wire al Coordinatore AI.")
    return 0


def stallo(root, bozza):
    import valida_wire as VW
    msg = open(bozza, encoding="utf-8").read()
    try: W = json.load(open(os.path.join(root, "role-profiles", "_dialetto", "wire.json"), encoding="utf-8"))
    except Exception: W = VW.carica()
    err = VW.check(msg, W)
    m = VW.intestazione(msg, W)
    if m is not None and (m.group("da") not in ("manager-ai", "interprete") or m.group("a") != "coordinator"): err.append("l'intestazione deve essere `@coordinator manager-ai …`")
    campi = [r.split(":", 1)[0] for r in msg.splitlines()[1:] if r.strip()]
    q = next((r[3:].strip() for r in msg.splitlines() if r.startswith("Q: ")), "")
    if campi != ["Q"] or not q.lower().startswith("state"): err.append("lo stallo ha il solo campo `Q: state and next step?` (senza suggerire il passo)")
    if err: sys.exit("NON consegnato:\n- " + "\n- ".join(err))
    w = os.path.join(root, "eiraman", "wire"); os.makedirs(w, exist_ok=True)
    rw = f"eiraman/wire/{prossimo(w, '', 4):04d}-manager-ai-to-coordinator.md"
    with open(os.path.join(root, rw), "w", encoding="utf-8") as f: f.write(msg)
    riga_registro(root, {"verso": "manager-ai->coordinator", "originale": "stallo (messaggio dell'ambiente)", "esito": rw, "A": "stallo: Q senza suggerire il passo",
                         "B": "n/a", "C": "n/a", "manuale": "nessuno (consegna.py)"})
    print(f"{rw} scritto. Manda ora il testo al Coordinatore AI.")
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
    if len(a) == 2 and a[0] == "stallo": return stallo(root, a[1])
    sys.exit("uso: consegna.py manager <bozza.md> | consegna.py coordinatore <risposta.txt> <bozza.wire> | consegna.py stallo <bozza.wire> [--root DIR]")


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
