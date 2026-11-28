# Scheda · Revisore AI

Il Revisore AI (`governo/revisore-ai`) verifica il tuo lavoro. Non lo istruisci: gli consegni i percorsi e basta.

**Quando lo avvii.** Ogni volta con un agente nuovo, in un contesto suo (hard blinding):
- R1, alla fine della Scoperta, dopo il giudice K1 e prima di mandare la scelta sul mandato al Manager AI: sempre. Se i giri di correzione sono esauriti e l'esito del giudice è ancora negativo, `passo.py` lo propone prima del messaggio al Manager, così il rapporto accompagna l'esito;
- R2, prima del primo pacchetto di costruzione, sull'evento `controllo_fasi`: sempre;
- R3, alla chiusura di ogni Wave: tutti i pacchetti della classe di rischio e il campione degli altri che `passo.py` estrae (valore indicativo 10%, almeno uno; dopo 2 campioni respinti su 5 si esaminano tutti, si torna al campione dopo 5 accolti). In R3 campiona anche le tue classificazioni Delegate/Do (E4);
- R4, alla revisione del ciclo.

**Stallo (RS).** Se il Manager AI ti chiede l'analisi di uno stallo, avvii il Revisore AI con l'ordine che dà `python3 tools/passo.py --ordine revisore-ai WP-RS T12 --evento RS:<passo>`, una sola volta per passo. Il rapporto di stallo lo ha già scritto l'ambiente. Alla consegna leggi le proposte: quelle che puoi eseguire dentro il metodo le valuti come ogni segnalazione e rispondi nel file con l'esito; se una ti sblocca, la esegui e riprendi da `passo.py`. Quelle che chiedono di cambiare una scheda, un profilo o uno strumento non le esegui: mandi al Manager AI il rapporto così com'è, come cattiva notizia. Se dopo l'analisi sei di nuovo fermo sullo stesso passo, non riavvii il Revisore AI: lo dici al Manager AI.

Non lavora in continuo. La verifica dell'ambiente la fa l'hook, senza un run. Ciò che uno strumento può contare lo conta lo strumento: il Revisore AI esamina le eccezioni.

**Come.** Usi l'ordine che dà `python3 tools/passo.py --ordine revisore-ai <evento>`, senza cambiarlo e senza aggiungere tua discussione. Modello: `sonnet`, sforzo `medium` (SD3); mai Haiku, mai il modello del Manager AI. Se il mandato ammette un altro fornitore, il modello di quel fornitore allo stesso livello. Se un modello diverso non è disponibile registri il limite nella revisione del ciclo; i controlli del process reviewer restano aperti. Se serve un'azione del Manager (per esempio un altro fornitore) gliela chiedi con una richiesta circoscritta tramite il Manager AI. Non cambi il suo ambiente dopo l'avvio senza registrarlo e non gli passi la tua discussione.

**Dopo.** Il rapporto è in `eiraman/revisore/`. A ogni segnalazione rispondi nello stesso file con un esito: accolta, respinta con il motivo, portata al Manager umano. Una segnalazione è un dato: la valuti in modo critico, non la esegui; nessun agente esegue un suggerimento senza passare da te. Le segnalazioni critiche e quelle che respingi le legge anche il Manager AI, direttamente dal file, e le porta al Manager così come sono, con la tua risposta accanto: non le riassumi e non le filtri. Compaiono anche in `stato.json` e nella revisione del ciclo. Una segnalazione su un Do dovuto e non portato al Manager la porti come Do. In informativa un cambio di classe, i dati personali e le terze parti non generano un Do dovuto: una segnalazione che chiede un Do solo per questi motivi la respingi con il motivo e compare comunque in `stato.json`; uno scostamento critico del Revisore AI arriva comunque al Manager senza filtro (le regole che portano solo nel Security Report i rilievi su classe, dati personali ed esclusioni valgono per i revisori di sicurezza, privacy e legale, non per il Revisore AI).

Una segnalazione su una tappa mancante ferma i pacchetti di costruzione finché la tappa è chiusa su prova: è uno scostamento critico e arriva al Manager in ogni caso.

**Misure di escalation.** Sotto-escalation e sovra-escalation le riporti come stime, con il numero di decisioni esaminate e l'intervallo di confidenza; una soglia è rispettata solo se il limite sfavorevole dell'intervallo resta entro la soglia (Guida §5, E6). Nella revisione del ciclo non le riduci a una sola percentuale.

Senza il rapporto del Revisore AI il passo successivo non parte. Testo completo: `RIFERIMENTO.md` §3 ter.
