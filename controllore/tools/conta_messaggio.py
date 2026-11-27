#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
# SPDX-License-Identifier: Apache-2.0
"""Conteggio di un messaggio per il Manager umano · Eiraman (controllo C dell'Interprete)

Uso: python3 tools/conta_messaggio.py <testo> [--max 400] [--termini FILE]
Stampa parole, punti interrogativi e le parole del metodo usate (elenco predefinito, o un file con un termine per riga).
Esce con 1 se le parole superano il tetto (Guida §12: 400). Non giudica se le parole del metodo sono spiegate: lo fa chi controlla."""
import re, sys

__version__ = "0.1.0"
TERMINI = ["Wave", "Work Package", "Squad", "Guardrail", "Blinding", "Wire", "Scope Management", "Delegate", "Escalation", "Seniority",
           "Discovery group", "Facilitatore", "K1", "Gate", "Role Profile", "Do", "Principi", "Digital Seniority", "AI Scrum Master"]


def main(a):
    if a == ["--version"]:
        print(f"conta_messaggio.py {__version__}"); return 0
    tetto, termini = 400, TERMINI
    if "--max" in a:
        i = a.index("--max"); tetto = int(a[i + 1]); a = a[:i] + a[i + 2:]
    if "--termini" in a:
        i = a.index("--termini"); termini = [r.strip() for r in open(a[i + 1], encoding="utf-8") if r.strip()]; a = a[:i] + a[i + 2:]
    if len(a) != 1: sys.exit("uso: conta_messaggio.py <testo> [--max 400] [--termini FILE]")
    t = open(a[0], encoding="utf-8").read()
    parole = len(re.findall(r"\S+", t))
    usati = [x for x in termini if re.search(r"(?<!\w)" + re.escape(x) + r"(?!\w)", t)]
    print(f"parole: {parole} (tetto {tetto})\npunti interrogativi: {t.count('?')}\nparole del metodo: " + (", ".join(usati) or "nessuna"))
    return 1 if parole > tetto else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
