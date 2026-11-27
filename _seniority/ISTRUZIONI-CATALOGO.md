# Istruzioni per gli autori: catalogo dei task (Seniority Digitale)

Leggi `_seniority/SENIORITY.md` e `_seniority/seniority.json` (versione 0.3.0). Poi, per ogni profilo della tua famiglia, nel solo `profilo.json`:

1. Aggiungi `"seniority": {"ruolo": "SDx", "nota": "…"}`. `ruolo` è il livello del ruolo e vale come minima e massima. Si ricava dalla sezione 2 di `SENIORITY.md`.
2. Aggiungi `"catalogo"`: da 6 a 12 voci:
   `{"id": "T01", "task": "…", "deliverable": "…", "seniority": "SDn", "tipo": "…", "oracolo": "…", "classe_rischio": false, "note": "…"}`.
   Le ricavi dalle sezioni 3 e 4 del PROFILO.md e dalla vecchia `matrice_compiti`. Ogni task è un lavoro che il Coordinatore AI può assegnare, con il deliverable concreto che produce.
3. Campi di ogni task.
   - `seniority`: è il **livello del ruolo**, uguale a `seniority.ruolo`. Non si assegna per singolo task.
   - `tipo`: `procedura` (si ripete con passi noti), `esperienza` (serve esperienza di dominio) o `nuovo` (problema nuovo).
   - `oracolo`: `deterministico` (controllo automatico), `test`, `rubrica` (criteri fissati in anticipo) o `nessuno`.
   - `classe_rischio`: `true` se il task tocca architettura, sicurezza, dati personali o effetti difficili da annullare; altrimenti `false`.
4. **Verifica.** Un task di verifica sta **un livello sopra** il lavoro che verifica. Il ruolo verificatore ha il livello superiore: non si abbassa il livello del task nello stesso ruolo.
5. SD5 non è mai il livello di un ruolo: solo promozione, dopo un Do.
6. Elimina `matrice_compiti`. Non toccare `motori`, `unit_cost` e `mode_role`: li normalizza il Coordinatore AI con uno script.
7. Non scrivere a mano la sezione 10 di PROFILO.md. Esegui `python3 -I _strumenti/attiva_profilo.py --scrivi-catalogo <cartelle>` (attiva_profilo.py 0.5.0). Poi, nella sezione 1 di PROFILO.md, aggiungi una riga: «Seniority Digitale: vedi sezione 10; un task fuori catalogo si esegue al livello del ruolo (Guida 1.0.0-rc.7, §7.1, «Fallback»).»
8. Valida con `python3 -I _strumenti/valida_profilo.py <cartelle>` finché non esce OK. Gli errori sui campi `motori` o `unit_cost` riportali, ma non correggerli.
