# Scheda · Prova di fattibilità (POC)

Passo 6, dopo il mandato. La esegue l'analista funzionale, avviato da te (`ordine.md`), come agente proprio: esegue una **prova vera** (CR-040, D40): uno script minimo che gira davvero sul rischio tecnico principale (per esempio avvia il server, crea una prenotazione e la legge), con il comando e il suo output nel file di uscita; la prova solo sulla carta non vale. I pacchetti di POC producono documenti e prove e non scrivono nel prodotto: un pacchetto che ci scrive è di costruzione, qualunque fase dichiari.

1. Il Work Package della POC ha la fase «POC» (la scrive lo strumento, `ordine.md`), con scheda completa: criteri eseguibili, verificatore, livello minimo di indipendenza, tentativi consentiti (`costruzione.md`).
2. L'esito lo legge `passo.py` dalla prima riga dell'output dell'analista (`ESITO: positivo|negativo`); se manca lo registri tu con `--evento esito_poc esito=…`.
3. **Esito negativo, o che richiede nuovi accessi o spesa: è un Do** (`do.md`): lo registri come scelta aperta per il Manager AI (`passo.py` la registra da sé: `punto=iterazione_poc`): `integra` apre un'altra iterazione con la decisione in `IN`, `chiudi` accetta l'esito. Non costruisci finché non decide. Esito positivo senza accessi né spesa: nessun messaggio.
4. Se tempo o budget non bastano per questa fase obbligatoria ti fermi e registri una scelta aperta con la stima, il residuo e tre opzioni (più tempo o budget; scopo più piccolo; fermare il progetto). La deroga non la proponi.

Il passo è chiuso con `esito_poc` nel registro (e, se l'esito è negativo, con la decisione del Manager AI). Se il rischio tecnico è nullo il Manager AI può saltare la POC con una deroga (`--deroga salta task=<file di uscita della POC>`): la POC non è un controllo obbligatorio, e una POC saltata vale come positiva. Poi passo 7 (`design.md`). Testo completo: `RIFERIMENTO.md` §2 Ordine obbligato tappa 6.
