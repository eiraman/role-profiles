# Scheda · Avviare un agente

1. Il Work Package in `eiraman/stato.json` lo apre l'hook all'avvio del primo agente (la Scoperta: titolo «Scoperta», fase «Scoperta»); la fase la dice l'id (WP-POC, WP-D, WP-S…) e la scrive lo strumento; per un pacchetto di costruzione lo apri con `python3 tools/passo.py --pacchetto <id> fase=costruzione dipende=<id,id…|nessuna> titolo="…"` (`dipende` è obbligatorio e «nessuna» si dichiara: senza, il pacchetto non è pronto; CR-047, regola 2; elenco chiuso: apertura, scoperta, poc, design, costruzione, consegna; un nome fuori elenco è rifiutato). Mai la fase a mano in `stato.json`: un pacchetto senza fase riconosciuta compare in `agenti.avvisi_pacchetti`.
2. Prendi l'ordine pronto dal comando che `passo.py` ti indica (`python3 tools/passo.py --ordine <ruolo> <work-package> <task> --giro <giro>`): compila da solo `IN`, `OUT` e `MUST`. In `IN` mette gli abstract dei pacchetti da cui dipende il pacchetto (regola 1: a ogni ruolo tranne quelli sotto hard blinding o independent context, cioè revisori, tester che verificano, giudice K1, Revisore AI, Security Officer, Design Thinking Facilitator e membri del gruppo della Scoperta sui pacchetti della Scoperta, secondo la fase registrata in `stato.json`; a questi mette solo i file di prodotto citati nel campo `ART` di quegli abstract: file regolari, mai cartelle, abstract, evidenze, regressione o casi) e, agli stessi ruoli, `eiraman/abstract/LEZIONI.md` (regola 5). L'ordine a un esecutore di costruzione porta anche i criteri di revisione (regola 6, `costruzione.md`) e lo strumento lo rifiuta senza; l'ordine a un verificatore di un pacchetto di costruzione porta il campo `TGT: object <che cosa si rivede> ; claim <che cosa si verifica> ; against <file di riferimento>` (regola 10), che si compone con `--oggetto`, `--affermazione` e `--contro`. L'ordine dell'abstract di consegna si compone con `--giro abstract`. Se lo scrivi tu, segui lo schema qui sotto; l'hook applica gli stessi controlli.
3. Avvia l'agente con lo strumento Agent: `subagent_type` uguale all'id del ruolo, quando il file `.claude/agents/<id>.md` esiste; altrimenti `model` uguale al modello del livello del ruolo, che `passo.py` ti indica. Mai il modello di un altro ruolo, mai il tuo per abitudine. Ogni run si attiva al livello del ruolo, non a quello più alto della squadra (`promozione.md`).
4. Il controllo dell'ambiente respinge un ordine non valido o fuori sequenza (nei passi da 2 a 4 solo gli avvii che `passo.py` indica) e ti dice perché: correggi e riavvia. Un agente è «in corso» finché il suo file di uscita (`OUT`) manca. In un ambiente senza hook (Codex) registri tu l'esecuzione, aggiorni `stato.json` e rigeneri la Vista prima dell'avvio.
5. Alla consegna leggi `RES`, `EV` e `VRD` della risposta. Non registri l'esecuzione: la registra l'ambiente; l'esito è il file di uscita (`OUT`) presente, il costo lo misura `tools/consumi.py`, e governo o produzione si calcola dalla famiglia del profilo. Se l'agente non consegna il file, `passo.py` propone il retry (`REF: retry <id>`). Passa alla scheda `revisione.md`.

Schema, una riga per campo, ogni campo una sola volta, in quest'ordine:

    @<id-del-ruolo> coordinator #<work-package> T:<id del task nel catalogo del ruolo> W0.2
    OBJ: <goal, one line>
    TGT: <review orders only: object <…> ; claim <…> ; against <file>>
    IN: role-profiles/<famiglia>/<id>/PROFILO.md ; <other input paths>
    OUT: <output paths>
    CRIT: <acceptance criteria>
    MUST: <obligation> ; <obligation>
    NEVER: <prohibition> ; <prohibition>

Regole: inglese telegrafico; ingressi come percorsi, non incollati; niente «!»; al massimo 800 caratteri per campo; il tuo discorso non entra nell'ordine. Le parole del Manager umano si citano fra virgolette, nella lingua in cui le ha scritte il Manager AI. Ai ruoli della famiglia Governo consegni anche `role-profiles/governo/FAMIGLIA.md`; al Security Officer anche `ALLEGATO.md` (senza, non classifica).

Ogni agente: riceve la scheda del Work Package, i profili, la context RACI (`contesto.md`) e, se esecutore, gli abstract dei pacchetti da cui dipende; non la tua discussione. Il livello di indipendenza ottenuto (contesto, modello, fornitore, persona) lo registri a ogni avvio di un verificatore.
