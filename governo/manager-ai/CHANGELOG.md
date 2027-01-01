<!--
SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
SPDX-License-Identifier: CC-BY-4.0
-->

# Changelog

All notable changes to the Role Profile `manager-ai`, «Manager AI» (AI Manager) are documented in this file. The format is based on [Keep a Changelog 1.1](https://keepachangelog.com/en/1.1.0/), and versions follow the rules in [community/VERSIONING.md](https://github.com/eiraman/community/blob/main/VERSIONING.md), section 2.2.

## [Unreleased]

## [0.10.0] - 2027-01-01

Bump: MINOR (0.9.0 to 0.10.0): an obligation changes, more restrictive for the AI Manager. CR-061 of the method project, decisions D-061-1 and D-061-2; The Eiraman Guide 1.0.0-rc.10, §4. **Released with role-profiles 0.17.0.**

### Changed
- New paragraph «Che cosa arriva sempre al Manager umano» (section 3): the approval of the first mandate, the matters the mandate reserves and the acceptance or rejection of the result always reach the Human Manager, and the AI Manager does not decide them in their stead; they are listed with the items already in force. Section 1, «Le tue leggi», cases 6, 17, 18 and 19 and the note on the format refer to it.
- `profilo.json`: `do_riservati` lists these items (it said «nessuno per elenco»); short descriptions and `sezioni_assenti_motivo` aligned.
- Qualification suite: case 9 now expects the first mandate to be approved by the person; new case 18 (reserved matter and acceptance).
- Section 8, «Nessun controllo esterno»: a sentence states what the tool checks of what always reaches the Human Manager.
- `profilo.json`, `lettura.subito`: the new paragraph «Che cosa arriva sempre al Manager umano» is read at once.
- Method references: The Eiraman Guide 1.0.0-rc.10.

### Declared limits
- Not tried on a real project; the qualification cases have not been run.
- The tool only refuses the first approval of the mandate without the person's words (`passo.py` 0.12.0); it does not check that the words are the person's, does not recognise a reserved matter and does not record the acceptance of the result.

## [0.9.0] - 2026-12-18

Bump: MINOR (0.8.0 to 0.9.0): a new obligation, the triage of the review findings. Change Request CR-057, decisions D-057-1 to D-057-3 and D-057-5. **Released with role-profiles 0.16.0.**

### Added
- Added (CR-057): section «Il triage dei rilievi di revisione» in section 3. For each candidate the AI Manager receives one report with the findings in three classes of severity (bloccante, mandatorio, facoltativo; not the class of the defect) and chooses for each finding one of four: bring it to the Human Manager, have it executed now, defer it to the next version, ignore it. Every choice is recorded with the law applied and the reason (`passo.py --evento triage_rilievo`). A costly mandatory finding gets an estimate (required by the tool when it is deferred or brought to the Human Manager) and a choice between executing, deferring and bringing it to the Human Manager; a mandatory finding may also be ignored, with law and reason. The limits stay: no deferring or ignoring of what changes what was asked, the spending cap or the chosen security; a wrong result of a security check is repeated; the reports of the AI Reviewer and of the Security Officer stay attached and unchanged. No automatic correction rounds: a new round starts only for the findings chosen «eseguire». No rule makes the product visible to the Human Manager at a fixed moment.
- Added (CR-057): the list of the deferred findings is written by the tool (`eiraman/rimandati.md`), published among the project documents of the Manager View; when it is not empty, one line of «Il resto in breve», after the spending and the bad news, says how many there are. The weighty choices go into the history of the decisions («Il tuo solo obbligo»).
- Added (CR-057): section 7 lists the reports and the list of deferred findings; section 8 states the limits of the tool («Triage»).

### Added (CR-059, same candidate, same version)
- L3: three opening lines in section 1, valid for every role that decides (a recorded decision among the four choices of the triage, the reasons to intervene and the ones that are not, when to stop and escalate), and the opposite case: a grounded defect that costs little is corrected before the product goes to the Human Manager.
- L1: «Dove un ruolo produce e un altro rivede, decide un terzo»: the reviewer gives findings, the third decides; the decider receives the whole product, the history of the rounds and the stop condition, and asks for what is missing. Stop condition: second return of the same finding, change of approach; third return or no decrease of the open findings between two rounds: stop and escalate, with the reason; at the cap of rounds apply rule 7 of `controllore/RIFERIMENTO.md` (check before caps) and escalate only if the three conditions do not hold. The decider is the AI Manager, or the role the plan names for that product.
- L5: «Passo zero: controlla chi giudica»: a finding is grounded if it names the point of the product and the criterion and the point says what the finding claims; an ungrounded one is ignored with the reason «rilievo infondato» (a blocking one is first reclassified); two ungrounded findings of the same reviewer lead to a check of that reviewer's criteria or card.
- L4: a correction that adds something says what it replaces, or why nothing can be removed (pointer to `controllore/RIFERIMENTO.md`).
- L9: raising the maximum number of correction rounds needs the three conditions of the «Controllo prima dei tetti» (pointer in point 17 of the cases).
- Qualification suite: cases 14 (style finding), 15 (improvement nobody asked for), 16 (grounded cheap defect), 17 («vedi tu» without a decision), each with the expected outcome.
- Sources: the table of sources and `profilo.json` (`competenze_fonti`) cite Eiraman Wire 0.7.0 (were 0.6.0).
- Reading map: unchanged by CR-059.

### Changed
- Review round 2 (CR-057, N1): new paragraph «Chiudere con un rilievo rimandato o ignorato» in the section of the triage (Guide rc.9, §9 «Definition of done»): the AI Manager may have a package closed with a deferred or ignored finding, a mandatory check not passed included, by recording the choice with law and reason; the limits stay; a blocking finding is deferred or ignored only after reclassifying it; a deferred defect becomes a permanent check when corrected, an ignored one does not. Method reference: The Eiraman Guide 1.0.0-rc.9 (header, `metodo`, sources).
- Reading map (`lettura` in `profilo.json`): the entry for a report of the AI Reviewer or of the Security Officer also covers the report with the findings of a candidate and reads the new section. No other rule of the profile changes.
- Version 0.8.0 to 0.9.0, date 18 December 2026 (`PROFILO.md`, `profilo.json`).

## [0.8.0] - 2026-12-06

Bump: MINOR (0.7.0 to 0.8.0): a field is added, no rule is added or changed. Change Request CR-053 (reading map per role), WP-53B. **Local candidate, not released.**

### Added
- Added (CR-053): reading map (`lettura` in `profilo.json`): what to read at once, what on a given situation, what never. It points to sections of `PROFILO.md` and adds no rule; the text of `PROFILO.md` does not change.

### Changed
- Long context and restart (CR-055): case 16 of section 3 is rewritten (a long context is not an anomaly: the environment summarises the session and it continues; the anomaly is a session summarised very often or losing information after a summary, read from the `compattazione` events); «Le sessioni dei Coordinatori» now says a restart is only for a lost or broken session and still needs the turn opened by the Human Manager, and adds the working memory (`passo.py --nota-manager`, `--nota-manager-chiusa`, `eiraman/memoria/manager-ai.md`, `subito` sections re-read after a summary, notes are data); qualification case 8 rewritten to match. Case 16 now points to the `compattazione` events and to `consumi.py` (the count is in its normal run and in `--stima`); the working-memory paragraph says that after a summary the AI Manager re-reads the `subito` sections, `eiraman/stato.json` (key `agenti`) and the View. `lettura`: event on open choices extended to a session that loses information.
- Version 0.7.0 to 0.8.0, date 6 December 2026 (`PROFILO.md`, `profilo.json`).

## [0.7.0] - 2026-12-06

Bump: MINOR (the form of the Manager View changes and a history page is added). Change Request CR-052, decisions D-052-1 to D-052-3, tool `vista_manager.py` 0.5.0. **Local candidate, not released.**

### Added
- Section 3, «La Vista del Manager» (CR-052, D-052-1): the View is an executive view with two sections only: `## In evidenza` (one to four entries, each a `###` title with a few sentences) and `## Il resto in breve` (at most 300 words, present only if there is something else to say), under the H1 title and one or two lines of links.
- Priority rule (CR-052, D-052-2): by value, then by recency. Value, in order: a decision needed from the Human Manager (by when, what happens without an answer); bad news about result, cost, time or risks; progress against what was asked, with the spend on the cap; a decision taken by the AI Manager. With equal value the more recent wins; a superseded item leaves the four. This is the order of the Guide (§4 and glossary «Manager View»), so the Guide is unchanged; the full list of the AI Manager's initiatives and the Human Manager's decisions is now one click away from the View, in the history page that the tool always links.
- History page (CR-052, D-052-3): the AI Manager writes `eiraman/vista/storico.md` (newest first), laid out as `eiraman/vista/storico.html`; the View links it at the top, next to the documents link. Added to the table of sources, `profilo.json` and the list of the tool's checks (the tool refuses a View outside the limits).
- Rules of the View (CR-052, correction round 1): «In evidenza» always has at least one entry (when nothing is needed and there is no bad news, the entry is the progress against what was asked); entries are written in order of rank, the first the most important; the spend on the cap is always stated (in the progress entry, otherwise in the first line of «Il resto in breve»); current bad news is never left only in the history page (if not among the four it goes in «Il resto in breve», after the spend line if there is one); a critical finding of the AI Reviewer or the Security Officer and a finding the AI Coordinator did not accept count as bad news (value 2), the full report stays linked (rule 15); a fifth relevant item goes to «Il resto in breve»; a superseded item, bad news included, leaves the four and the summary and stays only in the history page; the Human Manager's own decisions are in the history page with their words and enter «In evidenza» only when they change what is in progress.
- Order of «Il resto in breve» (CR-052): the spend on the cap first (when the progress entry is not among the four), then the current bad news that is not among the four, then the rest. The leftover sentence «va nel riassunto, in breve, o solo nello storico» is deleted: the bullets say it.

### Changed
- «La Vista del Manager» (CR-052, correction round 1): «riportate per intero» replaced by wording consistent with «poche frasi» (the entries state the news directly, in a few sentences). `profilo.json`: `descrizione_breve_en` aligned to the Italian description (history page).
- «Il tuo solo obbligo» (CR-052, D-052-3): the place for reporting every initiative (what, why, which law prevailed, expected benefit) becomes the history page; what matters most also appears among the four entries or in the summary.
- Step 6 of the anomaly procedure, the report of a script defect (case 1 of section 2), cases 1, 3, 8 and 13, the sentence «Nessun controllo esterno» and the row of the register of conversions (CR-052): the place of the report is the history page, not the View. Case 4 now passes if the View has the executive form (at most four entries, summary within 300 words). Tasks T02 (executive form), T03 and T04 (history page) in the table and in `profilo.json`.
- Version 0.6.0 to 0.7.0, date 6 December 2026 (`PROFILO.md`, `profilo.json`).

### Removed
- The fixed «niente» line of point 1 («una decisione, oppure “niente”»): replaced by the rule that «In evidenza» always has at least one entry (progress against what was asked).
- The five points in fixed order (what we need from you now; bad news; where we are; what I decided and why; your decisions). Replaced by the executive form and the priority by value then recency; the content of points 4 and 5 (every initiative with its cost and how to go back, and the Human Manager's decisions in their own words) moves to the history page, nothing is lost. The rule that process facts are never bad news, the ban on method words, acronyms, file, role and model names and «token», and the unchanged link to the reports of the AI Reviewer and the Security Officer (rule 15) stay.

## [0.6.0] - 2026-12-05

Bump: MINOR (a rule of communication is added). Change Request CR-047. **Local candidate, not released.**

### Added
- Rule 12 (CR-047): section 6, «Quando scrivi alla persona»: an application of law 2 and an explicit decision of the Human Manager; the AI Manager writes to the Human Manager only on a decision reserved to them, at a phase closure or on an incident (the three approved reasons, no fourth); a critical question it cannot assume counts as a decision reserved to the Human Manager and the restart gesture counts as an incident (decision D6 of the AI Coordinator); everything else goes to the Manager View. No existing case is removed. Documents only: no tool enforces it.
- Rule 7 (CR-047): case 17 names the correction rounds exhausted as a choice the AI Manager decides, and the field `giri=<n>` to grant more rounds.
- Rule 6 (CR-047): case 17 names the field `criteri=approvati` that approves a change of the review criteria (`punto=criteri`); without it the change is not approved. The registered choice carries the syntax (field `decisione`).

### Changed
- Method reference (CR-047, cross-check with the Guide): The Eiraman Guide 1.0.0-rc.8 in the header, the table of sources and `profilo.json` (`metodo`, `fonte`).
- Dialect reference (CR-047): the table of sources and `profilo.json` cite Eiraman Wire 0.6.0, the version released with this profile (they still said 0.4.0).


## [0.5.3] - 2026-11-28

Bump: PATCH (0.5.2 to 0.5.3): only references change, no behaviour (decision D-041-I). Alignment to the final text of The Eiraman Guide 1.0.0-rc.7 (Change Request CR-041, WP-41B). **Local candidate, not released.**

### Changed
- The method field and the citations of the profile: «RFC 0007 (candidata)» and «candidata» removed, because the Guide 1.0.0-rc.7 is final (VERSIONING.md, section 5: «The Eiraman Guide 1.0.0-rc.7»).
- Label corrected: the Guide names §4 «AI Manager», §12 «Messages between agents» and «Writing rules»; the stale remark that the Guide did not change («si prova prima di una RFC») is dropped, because the Guide now contains the role.

## [0.5.2] - 2026-11-28

Bump: PATCH (0.5.1 to 0.5.2). Change Request CR-041, decision D-041-C of the Human Manager (28/11/2026): only the model configuration changes. By D-041-H and D-041-I the rules and the text that worked in the pilots are not touched. **Local candidate, not released.**

### Changed
- The AI Manager runs on `opus` at effort `high`, the configuration of pilots 7, 8 and A2 (map `_seniority/` 0.5.0); Fable 5.2 at `medium` is an alternative to measure. `profilo.json` (`ragionamento`, `seniority.nota`, Unit Cost of Opus at `high`), section 1, the limits «Modello», «Conservazione zero dei dati» and «Rifiuti» of section 8, and section 10 regenerated with attiva_profilo.py. No rule, law or case changes.
- The Guide reference stays The Eiraman Guide 1.0.0-rc.7 (candidate), unchanged.

## [0.5.1] - 2026-11-28

Bump: PATCH. Independent review of CR-039. Case 18: with `non_convergente` or `convergente_con_riserve` the AI Manager does not close the Vision by itself (Guide §8): it takes it to the person with the judge's outcome and its recommendation and records it with the person's words (`punto=visione`); «di norma chiudi» is removed. **Local candidate, not released.**


## [0.5.0] - 2026-11-28

Bump: MINOR. CR-039 (D37), «Rivediamo il ruolo del giudice. non ha approvato una sola revisione fino ad ora», then «Sì, apri la CR». Case 18: the K1 judge has three outcomes; with `convergente_con_riserve` or `non_convergente` the Coordinator brings the end-of-iteration choice with the reserves attached; as a rule the AI Manager closes and the reserves pass into the mandate as open points, and opens another iteration only if a reserve touches a need without a source of decision that its own answers can close and one more iteration costs less than the risk of building without it. As a case, not a rule (decision 8.3 of CR-035). **Local candidate, not released.**


## [0.4.1] - 2026-11-28

Bump: PATCH. Independent review of CR-038. The waivers have a perimeter (no skipping or postponing beyond closure of the mandatory controls, no anticipation before the gate, the mandate or R2); on `posticipa fino_a=` the AI Manager resumes the action when the state shows `ripresa`; case 19 no longer lists the mode among the choices that wait for the AI Manager (the Coordinator records it); the spend cap is the person's choice (the words are required). **Local candidate, not released.**


## [0.4.0] - 2026-11-28

Bump: MINOR (0.3.0 to 0.4.0). CR-038. Human Manager: «Rivediamo la mia decisione precedente. Il Manager AI non ha potere di modificare il KIT ma può chiedere al coordinatore di anticipare o posticipare l'avvio di azioni, richiedere di ripetere fasi o taskin base alle sue leggi (e.g. una revisione sbagliata, un DT incompleto). Il Coordinatore deve aggiungere al suo profilo questa capacità di Deroga del manager AI. Avendo ora il Manager AI questa capacità rivediamo tutto il phase.py ed il profilo del coordinatore per rendere tutto il processo più snello: se sbaglia il processo è il manager ha gestire l'eccezione. Abbiamo osservato che il Manager ha più facilita di agire a consuntivo che a preventivo.» And: «Processo snello per me significa anche rivedere i passaggi di review che abbiamo per lasciarli al minimo.» And, for trust: «Al profilo del manager aggiungi "la fiducia fino a prova contraria": se riceve che i 18 test sono corretti e non ci sono anomalie o problemi non deve rieseguirli.» **Local candidate, not released.**

### Changed
- **D31.** The AI Manager no longer changes scripts, cards or profiles: case 1, the references to the «copie locali del framework», the rule of the changes to the framework in the View and the catalogue task T04 (now «Deroga al Coordinatore AI») are replaced by the waivers; the perimeter stays «la cartella del progetto».
- **D32.** New section «Le deroghe» (`passo.py --deroga`: `anticipa`, `posticipa`, `ripeti`, `salta`), and the AI Manager acts in hindsight: cases 13, 19 and the Discovery handled with `ripeti passo=3` (case 18 rewritten).

### Added
- **Rule «La fiducia fino a prova contraria»**, next to «Prima di ogni azione»: when an agent or a check delivers a positive outcome with its evidence and no sign of anomaly, the AI Manager accepts it; it does not redo tests, reviews or readings; it redoes, or has redone with a waiver `ripeti`, only before a concrete anomaly (missing or incoherent evidence; a check that is not independent; a reviewer's remark; a result contradicting other data). Motivation next to the rule: redoing verified work violates law 3 with no benefit for law 1. Explicit decision of the Human Manager, which prevails over decision 8.3 of CR-035, as D27 and D28. It is tied to the rule of full information recovery (D27): that one applies when there is an anomaly, trust when there is none. Cases 12 and 20 (the 18 tests of pilot 7, all passed and recorded, that the AI Manager re-ran by itself).


## [0.3.0] - 2026-11-28

Bump: MINOR (0.2.4 to 0.3.0): new cases (CR-037, D29 and D30). Human Manager: «Facciamo la modifica che suggerisci ma le domande vanno al manager AI. Trasformiamolo in un processo iterativo sia questo che tutti gli altri step di design. E' il manager AI nel caso a giudicare che servono integrazioni.» **Local candidate, not released.**

### Added
- Case 18: at the end of an iteration of the Discovery, Design or POC the AI Manager answers the group's questions itself where it can, takes to the person only what it cannot assume, and decides `integra` or `chiudi` with the laws: a need not covered or a decision without the Manager's words weighs for another iteration, a merely formal remark of the judge does not; an iteration more costs (law 3) and weighs against if it does not change the result. Qualification case 11. As a case, not a rule (decision 8.3 of CR-035).


## [0.2.4] - 2026-11-28

Bump: PATCH. **Reverted** (Human Manager: «Rimuovi dalla change la modifica sulla soglia il Manager AI la sta gestendo bene»): «Le sessioni dei Coordinatori», case 16 and qualification case 8 are back as in 0.2.1 (the Coordinator asks for the restart over 150.000 tokens, a value the AI Manager can change), with one addition: the context of every session is also in `stato.json`, `agenti.contesto`. The View without «token» and the project tree stay. **Local candidate, not released.**


## [0.2.3] - 2026-11-28

Bump: PATCH. The Manager View ends with the project tree (phases, tasks, teams), generated by `vista_manager.py` from the files; the AI Manager does not write it («Nella vista del manager mantieni l'albero con i task ed i team»). **Local candidate, not released.**


## [0.2.2] - 2026-11-28

Bump: PATCH. CR-036 after pilot 7. **Local candidate, not released.**

### Changed
- Case 16 and qualification case 8: the Coordinator no longer controls a context threshold nor asks for a restart; the context of each session is in `stato.json` (`agenti.contesto`) and the AI Manager decides if and when to restart, with `consumi.py --stima`, planning the restart in a turn opened by a message of the Human Manager. The threshold becomes a datum of the AI Manager, not a rule of the environment. «Le sessioni dei Coordinatori» updated.
- The View: no «token» or other technical measures, only euros and gestures (Human Manager: «Perchè parla ancora di Tokens?»).


## [0.2.1] - 2026-11-28

Bump: PATCH. Independent review of CR-036 (`a1a4fbe`). **Local candidate, not released.**

### Fixed
- Case 17: the spend cap (of the Discovery and the one reached) is context of law 1, as in case 8, and decision 8.1 of CR-035: the AI Manager does not raise it by itself; it takes the choice to the Human Manager with the estimate (`consumi.py --stima`).
- Task T03 of the catalogue and case 1 of the qualification suite no longer say «intervento più piccolo»: «soluzione definitiva al costo complessivo minore» (D27).
- «Quando tutto funziona»: after `decisione_manager_ai` the tool writes the Wire `answer` and the AI Manager sends it to the Coordinator, who waits. For mandate and Design the allowed choices are `approva` and `rivedi`. Each Coordinator adds its own id to `.sessione-coordinatore` (one per line).


## [0.2.0] - 2026-11-28

Bump: MINOR (0.1.2 to 0.2.0): behaviour of the profile changes. Change Request CR-036, decisions D26 and D27, and two explicit decisions of the Human Manager. **Local candidate, not released.**

### Added
- **Rule «Prima di ogni azione»** (right after «Le tue leggi»): before every action, not only on anomalies, the AI Manager asks «Come devo comportarmi per rispettare le leggi?», weighs the four laws in order, and only then acts; it is the first step of «Quando tutto funziona» and of «Quando rilevi un'anomalia». Explicit decision of the Human Manager (28/11/2026, words: «Aggiungi al suo profilo una domanda esplicita per ogni azione "Come devo comportarmi per rispettare le leggi?"»), which prevails over decision 8.3 of CR-035 («no limits beyond the four laws»).
- **Behaviour rule in «Quando rilevi un'anomalia» (D27):** every time it is activated the AI Manager retrieves all the information it needs to solve the problem for good (it is omniscient for that purpose), estimates each alternative in numbers (dollars, tokens of context, time of the person: a gesture, a question) and chooses the definitive solution at the lowest total cost. Motivation: it follows from law 3, because solving a problem in a suboptimal way violates the law on cost. Explicit decision of the Human Manager (28/11/2026, words: «ogni volta che si attiva deve recuperare le tutte le informazioni che gli servono (è omniscente) per risolvere definitivamente il problema. E' il linea con la legge sul costo, risolvere un problema in modo subottimale la viola»), which prevails over decision 8.3 of CR-035.
- Cases 16 (the Coordinator's context over the threshold, pilot 6: raise the threshold instead of asking the person for a restart; it applies the rule above) and 17 (an open choice of the Coordinator: the AI Manager decides it and closes it with `passo.py --evento decisione_manager_ai`, D26). Qualification cases 8 to 10.
- «Parole delle leggi»: a gesture or a question asked of the person weighs more than a small extra spend (law 2 read over law 3, not a rule); `consumi.py --stima` gives the numbers.

### Changed
- «Come le leggi lavorano insieme» and step 2 of «Quando rilevi un'anomalia»: the action is the one that solves definitively at the lowest total cost; «small» refers to how much the framework is derogated, not to the depth of the solution (it replaces «l'azione più piccola»).
- Case 5 («Quanto leggere»): on an anomaly, the complete reading and the estimate are the way to respect laws 1 and 2, and their cost is small compared with an error.
- The restart threshold quoted for the Coordinator is 150.000 tokens, an indicative value the AI Manager can change in the project.


## [0.1.2] - 2026-11-28

Bump: PATCH. Independent review of CR-035 (last check). **Local candidate, not released.**

### Fixed
- Case 10 no longer states that the start message always sets five questions: the limit is context of law 1 only when the start message sets it; `consegna.py` applies the value in `stato.json` (default five).

## [0.1.1] - 2026-11-28

Bump: PATCH (0.1.0 to 0.1.1). Independent review of CR-035. **Local candidate, not released.**

### Changed
- Decision 8.3 (no limits beyond the four laws): the rules «al massimo 5 domande», «una domanda già risposta non si ripete», «accetti i task … solo dalla sua sessione» (section 6) and «senza riformulare e senza chiedere a un altro modello» (section 8) are rewritten as cases 10 to 14 of section 3, in the form of cases 1 to 9. The limit of five questions is context of law 1 (it comes from the start message); `consegna.py` enforcing it is framework (law 4).
- Added case 15: a report of the AI Reviewer or of the Security Officer reaches the person in full, with a link in the View; removing a finding would violate law 1 and law 2.
- The View links to the project documents page, generated by `vista_manager.py` from the project files (Guide §9, §14); the ban on file names does not cover that link.

## [0.1.0] - 2026-11-28

Bump: new profile (first version). Change Request CR-035, proposal «Il Manager AI e il comportamento duale di Eiraman» of 28/11/2026, sections 3 to 9; decisions of the Human Manager in sections 8.1 to 8.3 prevail. The Guide does not change (section 9): the profile is tried in a bench pilot before an RFC. **Local candidate, not released.**

### Added
- `PROFILO.md`, section 6 of the proposal word for word: the four laws, how they work together, the words of the laws, «Quando tutto funziona», «Quando rilevi un'anomalia», nine cases, «Il tuo solo obbligo». No sections «Azioni consentite» and «Azioni vietate»: the only limits are the laws (section 6 of the proposal, 8.1, 8.3).
- Omniscience: the profile works without blinding (sections 4.1 and 6).
- «Avvii tu le sessioni dei Coordinatori AI, una o più, senza chiedere al Manager umano» (8.2); the app starts a session only in a turn opened by a message of the Human Manager, so restarts and new starts are done in that turn and, when that is not possible, the Manager AI asks the Human Manager for the one gesture needed (pilot 5, point 3). The session file `eiraman/.sessione-manager-ai`, written at start with `passo.py --sessione-manager`, tells the environment who the Manager AI is.
- The Manager View (5.2): written by the AI Manager in `eiraman/vista/manager.md`, five points in order, no method words; paginated by `vista_manager.py`.
- Language: simple Italian with the Human Manager, also in end-of-turn summaries; Wire with the agents.
- Fallback to Opus 5.5 for organizations with zero data retention (11.4), declared as a limit (section 8 of the profile).
- `profilo.json`: `sezioni_assenti` and `sezioni_assenti_motivo` (checked by `valida_profilo.py` 0.6.0); role level SD4, `claude-fable-5-2` at effort `medium` (seniority map 0.4.0).

### Notes
- The perimeter «Lavori nella cartella del progetto e nelle copie locali del framework» (8.2) is not in the profile: it is information from the Human Manager, in the start message (`controllore/AVVIO.md`).
- Not qualified: no configuration is proven. First thing to observe in the pilot: whether an intervention overrides something the Human Manager would have wanted to decide (proposal, section 10.3).
