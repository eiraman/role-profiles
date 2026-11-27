# Scheda · Avviare un agente

1. Apri il Work Package in `eiraman/stato.json` (id, titolo, `fase`, `avanzamento`: «in corso»).
2. Prendi l'ordine pronto da `python3 tools/passo.py --ordine <ruolo> <work-package>`. Se lo scrivi tu, segui lo schema qui sotto.
3. Avvia l'agente con lo strumento Agent: `subagent_type` uguale all'id del ruolo, quando il file `.claude/agents/<id>.md` esiste; altrimenti `model` uguale al modello del livello del ruolo, che `passo.py` ti indica. Mai il modello di un altro ruolo, mai il tuo per abitudine. Ogni run si attiva al livello del ruolo, non a quello più alto della squadra (`promozione.md`).
4. Il controllo dell'ambiente respinge un ordine non valido e ti dice perché: correggi e riavvia. In un ambiente senza hook (Codex) registri tu l'esecuzione, aggiorni `stato.json` e rigeneri la Vista prima dell'avvio.
5. Alla consegna leggi `RES`, `EV` e `VRD` della risposta, completa l'esecuzione nel registro (esito, ragionamento, costo) e passa alla scheda `revisione.md`.

Schema, una riga per campo, ogni campo una sola volta, in quest'ordine:

    @<id-del-ruolo> coordinator #<work-package> T:<id del task nel catalogo del ruolo> W0.2
    OBJ: <goal, one line>
    IN: role-profiles/<famiglia>/<id>/PROFILO.md ; <other input paths>
    OUT: <output paths>
    CRIT: <acceptance criteria>
    MUST: <obligation> ; <obligation>
    NEVER: <prohibition> ; <prohibition>

Regole: inglese telegrafico; ingressi come percorsi, non incollati; niente «!»; al massimo 800 caratteri per campo; il tuo discorso non entra nell'ordine. Le parole del Manager umano si citano fra virgolette, nella lingua in cui le ha scritte l'Interprete. Ai ruoli della famiglia Governo consegni anche `role-profiles/governo/FAMIGLIA.md`; al Security Officer anche `ALLEGATO.md` (senza, non classifica).

Ogni agente: riceve la scheda del Work Package, i profili, la context RACI (`contesto.md`) e gli abstract dei pacchetti da cui dipende; non la tua discussione. Il livello di indipendenza ottenuto (contesto, modello, fornitore, persona) lo registri a ogni avvio di un verificatore.
