# Scheda · Revisione e verifica di un pacchetto

Alla consegna di un esecutore (`ordine.md`, punto 5) avvii il verificatore, con un agente nuovo, un livello sopra l'esecutore (`rivisto_da` nella mappa); il lavoro del livello più alto in uso lo verifica il Manager o un modello di un altro fornitore.

1. **Prima l'oracolo.** Esegui l'oracolo (test, controlli deterministici, rubrica fissata in anticipo) prima di ogni revisione fatta da un modello.
2. **Poi la revisione, a campione**, con regole di passaggio (valori indicativi: normale 10%; rinforzata 100% dopo 2 campioni respinti su 5; ritorno a normale dopo 5 accolti; ridotta 2% con qualità stabile). Un Work Package della **classe di rischio** (architettura, sicurezza, dati personali, effetti difficili da annullare) si rivede sempre al 100%, su un modello diverso da quello dell'esecutore.
3. **Indipendenza.** Registri il livello ottenuto: contesto, modello, fornitore o persona. Ogni verifica raggiunge almeno il livello minimo che la classe di rischio del pacchetto fissa (Guida §6): sotto quel livello il pacchetto resta aperto. Per sicurezza e dati personali il tester dovrebbe usare un modello diverso dall'esecutore (raccomandazione, non obbligo).
4. **Il tester non corregge nulla in autonomia**, né la candidata né il proprio script di test: ti segnala ogni errore e la correzione la assegni tu. La correzione della candidata va alla Squad; quella dello script di test è un compito a sé, registrato, che può andare allo stesso tester. Ogni correzione riapre le verifiche interessate.
5. **Dissenso o prova mancante:** il pacchetto resta aperto (`costruzione.md`, «Chiusura»).
6. **Fallimento:** il verificatore registra la causa (I ingresso, A ambiente, R rifiuto, P profondità, C capacità) e agisci come in `promozione.md`. Un rifiuto di un modello non è un fallimento di capacità (`rifiuto-modello.md`).
7. **Chiusura e ricevuta:** `costruzione.md`. Registri il costo della revisione a parte.
Testo completo: `RIFERIMENTO.md` §3 «Delega agli agenti», «Seniority Digitale».
