#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
# SPDX-License-Identifier: Apache-2.0
"""Controllo delle citazioni · Eiraman (controllo B dell'Interprete)

Uso: python3 tools/controlla_citazioni.py <testo> [--risposte "manager/risposta-*.md"]
Ogni testo fra virgolette (`"…"`, `«…»`) di <testo> deve comparire alla lettera in uno dei file delle risposte del Manager
umano (spazi normalizzati, maiuscole e punteggiatura invariate). Esce con 1 e stampa le citazioni non trovate; con 0 stampa
il numero di citazioni controllate. Non giudica il senso: controlla solo che le parole siano quelle."""
import glob, os, re, sys

__version__ = "0.1.0"


def norm(t):
    return " ".join(t.split())


def main(a):
    if a == ["--version"]:
        print(f"controlla_citazioni.py {__version__}"); return 0
    pat = "manager/risposta-*.md"
    if "--risposte" in a:
        i = a.index("--risposte"); pat = a[i + 1]; a = a[:i] + a[i + 2:]
    if len(a) != 1: sys.exit('uso: controlla_citazioni.py <testo> [--risposte "manager/risposta-*.md"]')
    corpo = norm(" ".join(open(f, encoding="utf-8").read() for f in glob.glob(pat)))
    if not corpo: sys.exit(f"nessun file di risposta trovato per «{pat}»")
    cit = [m for pair in re.findall(r'"([^"]+)"|«([^»]+)»', open(a[0], encoding="utf-8").read()) for m in pair if m]
    manca = [c for c in cit if norm(c) not in corpo]
    for c in manca: print(f"NON TROVATA: «{c}»")
    if not manca: print(f"OK: {len(cit)} citazioni trovate alla lettera")
    return 1 if manca else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
