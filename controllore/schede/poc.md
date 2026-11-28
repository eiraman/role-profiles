# Scheda · Prova di fattibilità (POC)

Passo 6, dopo il mandato. La esegue l'analista funzionale, avviato da te (`ordine.md`), come agente proprio: valida la fattibilità in teoria o con piccoli pacchetti di prova. I pacchetti di POC producono documenti e prove e non scrivono nel prodotto: un pacchetto che ci scrive è di costruzione, qualunque fase dichiari.

1. Apri il Work Package (fase «POC») con scheda completa: criteri eseguibili, verificatore, livello minimo di indipendenza, tentativi consentiti (`costruzione.md`).
2. L'esito lo legge `passo.py` dalla prima riga dell'output dell'analista (`ESITO: positivo|negativo`); se manca lo registri tu con `--evento esito_poc esito=…`.
3. **Esito negativo, o che richiede nuovi accessi o spesa: è un Do** (`do.md`): lo registri come scelta aperta per il Manager AI (`passo.py` la registra da sé: `punto=iterazione_poc`): `integra` apre un'altra iterazione con la decisione in `IN`, `chiudi` accetta l'esito. Non costruisci finché non decide. Esito positivo senza accessi né spesa: nessun messaggio.
4. Se tempo o budget non bastano per questa fase obbligatoria ti fermi e registri una scelta aperta con la stima, il residuo e tre opzioni (più tempo o budget; scopo più piccolo; fermare il progetto). La deroga non la proponi.

Il passo è chiuso con `esito_poc` nel registro (e, se l'esito è negativo, con la decisione del Manager AI). Poi passo 7 (`design.md`). Testo completo: `RIFERIMENTO.md` §2 Ordine obbligato tappa 6.
