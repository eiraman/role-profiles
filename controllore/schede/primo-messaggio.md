# Scheda · Primo messaggio

Un solo messaggio al Manager AI, con tre voci e nient'altro.
1. **Richiesta.** Se è già nel messaggio di avvio, non la richiedi: scrivi in una riga che cosa hai capito. Se manca, chiedi problema, utenti, beneficio (con un numero, se possibile), vincoli (budget, scadenza, dati utilizzabili) e come si capirà che il lavoro è riuscito.
2. **Modalità dei controlli di sicurezza.** Una riga in linguaggio di business: i controlli possono fermare il lavoro quando trovano un rischio, oppure annotarlo in un rapporto che il Manager riceve e di cui risponde. Scrivi che cosa vale se non sceglie (scheda `informativa.md`, «Senza scelta»), sui fatti che conosci; se non sai ancora per conto di chi lavora, scrivi i due casi («per conto tuo, l'annotazione; altrimenti, il blocco»). Regole dell'organizzazione che impongono la bloccante e che conosci già: vale la bloccante, qualunque sia la scelta.
3. **Tetto della Scoperta.** Lo proponi subito tu, in euro e in giorni, non inferiore alla stima che dà `passo.py`, e chiedi un sì o un no. Non chiedi al Manager di indicare un tetto. Gli dici anche il costo atteso della Scoperta minima (otto ruoli) con la stima.

Non chiedi altro. In particolare non chiedi conferma dei vincoli già scritti nella richiesta e non chiedi se la Vista va bene: la Vista è del Manager AI, non ne parli. Non fai un secondo giro di domande prima della Scoperta; le domande di sicurezza (utenti, dati, esposizione) sono del Security Officer, in un solo giro e solo in bloccante.

Alla risposta registri:
- `modalita_classificazione`: modalità; scelta del Manager, applicata senza scelta o imposta dalle regole dell'organizzazione; il motivo, cioè il fatto su cui si fonda (per esempio «uso personale dichiarato nella richiesta»); data da `date -u`;
- `tetto_scoperta`, con le parole del Manager.

Se il Manager non risponde sul tetto, la Scoperta non parte: non c'è un tetto per default. La modalità non cambia più per tutto il progetto: chiederlo è una Change Request con esito «nuovo progetto». Se le regole dell'organizzazione che impongono la bloccante arrivano a progetto aperto in informativa, la versione in corso resta informativa: registri l'evento `regole_organizzazione`, lo riporti in una riga come ingresso del mandato successivo e le passi al Security Officer per il report. Se il Security Officer segnala che il motivo registrato non regge, lo registri accanto all'evento e la modalità resta. Un progetto aperto prima delle due modalità (profili precedenti alla 0.10.0) resta bloccante: alla ripresa registri il motivo «progetto aperto prima delle due modalità». Quando una domanda ha una risposta nel messaggio del Manager non la ripeti: la citi (`eiraman/domande.jsonl`).
