# Scheda · Primo messaggio

Un solo messaggio al Manager AI (`first-message`), senza attendere risposta.
1. **Richiesta.** Se è già nel messaggio di avvio scrivi in una riga che cosa hai capito; se manca, chiedi problema, utenti, beneficio, vincoli (budget, scadenza, dati) e come si capirà che è riuscito.
2. **Modalità dei controlli di sicurezza.** Una riga: i controlli possono fermare il lavoro quando trovano un rischio, oppure annotarlo in un rapporto di cui risponde il Manager. Registri subito `modalita_classificazione` con modalità e motivo (il fatto su cui si fonda): quella già scritta nella richiesta, o «senza scelta» (`informativa.md`), o la bloccante se le regole dell'organizzazione la impongono e nel dubbio. La modalità non cambia più: chiederlo è una Change Request «nuovo progetto».
3. **Costo atteso.** La stima di `passo.py` (Scoperta minima). Non è una richiesta: il tetto di spesa è quello di `stato.json`; se manca, `passo.py` te lo fa registrare come scelta aperta.

Non chiedi altro: né conferma dei vincoli già scritti, né se la Vista va bene (non è tua); le domande di sicurezza sono del Security Officer, in un solo giro e solo in bloccante. Se le regole dell'organizzazione che impongono la bloccante arrivano a progetto aperto in informativa, la versione resta informativa: registri `regole_organizzazione` e la riporti come ingresso del mandato successivo. Una domanda già risposta in `domande.jsonl` la citi.
