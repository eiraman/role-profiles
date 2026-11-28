# Scheda · Design e planning

Passo 7. Design e planning è iterativo (CR-037): un'iterazione è un giro della Squad e la decisione del Manager AI (`integra` o `chiudi`); per un progetto piccolo di norma una. Design e planning è un Work Package dedicato che **non esegui tu**: lo assegni a una Squad in shared context (analista funzionale, architetto applicativo, architetti infrastrutturali, AI Scrum Master), ciascuno un agente che avvii tu (`ordine.md`, `contesto.md`). La Squad produce il primo Product Backlog, i documenti architetturali e i KPI di progetto su cui lavora il Revisore AI. Tu fissi i criteri del pacchetto, ne verifichi la chiusura e porti al Manager AI, come scelta aperta, le proposte che richiedono una decisione. Non partecipi al lavoro.

1. Il pacchetto non scrive nel prodotto.
2. Alla chiusura l'AI Scrum Master consegna l'abstract (`contesto.md`); senza abstract non si chiude.
3. **Fine di ogni iterazione, scelta aperta per il Manager AI** (`decision`, `passo.py --scelta … punto=iterazione_design allegato=<output della Squad> esiti=<…>`): Principi (che si congelano qui), Decisioni con impatto di business e budget che ne risultano, con stima e spesa misurata; le decisioni reversibili della scheda di ingaggio con impatto di business tornano qui. Un solo messaggio, con la riga dello stato delle fasi (`consegna.md`). Non chiedi un'approvazione.
4. Il Manager AI decide con `decisione_manager_ai punto=iterazione_design scelta=<integra|chiudi> motivo=…`, scritta da lui. Con `integra` `passo.py` ti dà di nuovo gli avvii della Squad, con gli output precedenti e il testo della decisione in `IN`; con `chiudi` il passo è chiuso. Il Manager AI giudica se servono integrazioni, con le sue leggi: la spesa di un'iterazione in più pesa se non cambia il risultato.
5. Mantieni `eiraman/architettura.md` (High Level Architectural View, `vista.md`).
6. Le tappe da 3 a 7 si fanno una volta per progetto e restano valide finché la Visione non cambia. Se la Visione cambia, è un nuovo progetto (`change-request.md`).

Poi passo 8: prima di ogni pacchetto di costruzione `costruzione.md`. Testo completo: `RIFERIMENTO.md` §3 «Design e planning come Work Package».
