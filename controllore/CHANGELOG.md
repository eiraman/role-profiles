<!--
SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
SPDX-License-Identifier: CC-BY-4.0
-->

# Changelog

All notable changes to the AI Coordinator profile (`controllore/`: `CONTROLLORE.md`, `RIFERIMENTO.md`, `QUALIFICAZIONE.md`,
`schede/`, `AVVIO.md`, `STATO.md` and the tools) are documented in this file. The format is based on
[Keep a Changelog 1.1](https://keepachangelog.com/en/1.1.0/), and versions follow the rules in
[community/VERSIONING.md](https://github.com/eiraman/community/blob/main/VERSIONING.md). The version source is
the `Versione` line of `CONTROLLORE.md` (decision D-VER-2: one changelog per artifact).

Versions up to 0.12.0 are recorded in the registry [CHANGELOG.md](../CHANGELOG.md), in the table "Profile
versions" of each release. This file starts with 0.13.0.

## [Unreleased]

## [0.25.0] - 2026-12-10

Bump: MINOR (new obligations and new tool behaviour: one report with three classes of severity and a triage by the Manager AI; a dependency map, an impact list and a completeness check before closing; `passo.py` 0.11.0, `vista_manager.py` 0.6.0). Change Requests CR-057 (triage of the review findings by the Manager AI) and CR-058 (completeness and coherence; dependency map), decisions D-057-1 to D-057-3 and D-057-5 and D-058-1 to D-058-4. **Local candidate, not released.**

### Added
- CR-057, D-057-1 (`schede/revisione.md`, `RIFERIMENTO.md` «Triage dei rilievi e completezza», `CONTROLLORE.md` rule 6 bis): one report per candidate, `eiraman/rapporti/<package>-<round>.md`, one line per finding, `- <id> | bloccante|mandatorio|facoltativo | <defect class> | <text>`. The severity is not the class of the defect (D-054-3), which stays. `passo.py --ordine` adds to the verifier `MUST` the clause to rank each finding in the three classes (the instruction is in the order and in the card, not in the profiles; the profiles of the reviewers are unchanged).
- CR-057, D-057-2 and D-057-5 (`passo.py` 0.11.0): new event `triage_rilievo`, written only by the Manager AI session (`--evento triage_rilievo rapporto=… rilievo=<id> scelta=<umano|eseguire|rimandare|ignorare> legge=<1-4> tocca=<nessuno|richiesta|tetto|sicurezza> motivo="…" [gravita=…] [stima="…"] [per=<version>]`). The tool refuses: a finding that is not in the report; a missing law or reason; any choice but `umano` when `tocca` is not `nessuno` (what was asked, the spending cap or the chosen security go to the Human Manager); `rimandare` or `ignorare` on a `bloccante` (it is reclassified with `gravita=`, and the class of the report stays in `gravita_rapporto`); a `mandatorio` that is deferred or brought to the Human Manager without `stima` (not for «eseguire»; ignoring a mandatory finding is allowed with law and reason). The last choice per finding wins.
- CR-057, D-057-2 (`passo.py` 0.11.0, `registra_agente.py` unchanged: it calls the same check): after a review report, `--ordine` and the hook refuse the order to the builder while a finding of the last report has no choice, or none is chosen «eseguire»: no automatic correction round.
- CR-057, D-057-3 (`passo.py` 0.11.0, `vista_manager.py` 0.6.0): `passo.py` rewrites `eiraman/rimandati.md` at every choice (the findings whose last choice is «rimandare», in business language, with reason, estimate and target version); the page of the project documents of the Manager View lists it after the first triage. `agenti.triage` of `stato.json` carries the reports, the findings without a choice and the number of deferred findings.
- CR-058, D-058-1 and D-058-2 (`passo.py` 0.11.0): the dependency map is `eiraman/dipendenze.md`, one line per component `- <component> | usa: <…|nessuno> | usato da: <…|nessuno>`; `--ordine` and the hook refuse the order to a construction builder if it is missing or malformed; the order puts it in `IN`. The builder does not write the map (two parallel packages would write it together): it writes its changes in `eiraman/dipendenze/<package>.md`, which is in `OUT`, and the Coordinator merges them at closing; closing is refused while a component of the proposal is not in the map. The Design does not get a step for it in the tool (declared limit): the card `design.md` asks the Squad, and the missing map is a notice in `agenti.avvisi_pacchetti`.
- CR-058, D-058-3 (`passo.py` 0.11.0): impact list `eiraman/impatti/<package>.md` (`- <component>: <why it depends>` or `Nessun impatto: <reason>`; every component is in the map); required, and put in `IN`, for the order to a builder (the check «component is in the map» is made at the order only, never again on a package already closed); the order tells the builder to treat every item.
- CR-058, D-058-4 (`passo.py` 0.11.0): completeness and coherence check before closing, `eiraman/completezza/<package>.md`: one line per item of the impact list (`modificato`, or `invariato, <reason>` of at least three words), one line `Forma vecchia:` and one `Mappa: aggiornata|invariata, <reason>`. The construction step does not count a package as closed without it; a package closed before, without an impact list, stays closed with a notice. The record must exist before the order to the verifier, which `--ordine` and the hook refuse without it; the verifier order carries the impact list, the check and the proposal, and a clause to check them.
- `schede/design.md`, `costruzione.md`, `ordine.md`, `consegna.md`, `vista.md`, `deroga.md`, `revisore-ai.md`, `STATO.md` (`agenti.triage`): the same rules, where the step happens. `deroga.md`: a derogation skips neither the completeness check nor the triage.

### Review round 2 (same candidate, same version)

- `AVVIO.md` and the example in `STATO.md` name the Guide 1.0.0-rc.9 (candidate), the version the closing exception is written against.
- N1 (decision of the Human Manager, in the Guide rc.9, §9 «Definition of done»): the AI Manager MAY have a package closed with a finding that it defers or ignores in the triage, a mandatory check not passed included, only by recording the choice with the law and the reason; the recorded choice is not dissent. The limits stay (what was asked, the spending cap, the chosen security; a wrong security check is repeated; blocking mode). A blocking finding is deferred or ignored only after it is reclassified in the triage (the tool already enforces it). A deferred defect becomes a permanent check when corrected, an ignored one does not. Rule 6 of `CONTROLLORE.md`, «Chiusura» of `RIFERIMENTO.md` and of `schede/costruzione.md` carry the exception. Method reference: The Eiraman Guide 1.0.0-rc.9 (candidate) in `CONTROLLORE.md` and `RIFERIMENTO.md`.
- N2: when the only thing left is the triage the step answers `ATTESA triage del Manager AI su: …` (not `ESEGUI`), so the turn can end; tried with `fine_turno.py`.
- N3: the AI Coordinator merges the builder's map proposal **before** the order to the verifier; `--ordine` and the hook refuse the verifier order until the components of the proposal are in the map (the closing check stays), and the verifier order carries the merged map.

### Review round 1 (same candidate, same version)
- B1: the impact list is checked against the current map only when an order is composed; a closed package is never reopened because the map changed.
- B2: one `--rifiuto` per report (`rapporto=<file>`, after the triage), so the findings do not exhaust the correction rounds; the builder order carries in `IN` an extract, `eiraman/estratti/<report>.md`, with only the findings chosen «eseguire» (causes: a text that lists test cases is replaced by the defect class).
- M1 (dependency proposal in `OUT`), M2 and M3 (estimate and `tocca` rules, above), M4 (a notice «IN ATTESA DEL TRIAGE» in the step and a `decision` message to the Manager AI at every new report), M5 (`vista_manager.py`: `rimandati.md` is always among the documents when it exists, even if `stato.json` declares `documenti`), M6 (completeness before the verifier), M8 (mapping of the three classes to `ISS` `hi|md|lo|info`, dialect unchanged).
- F1 («Nessun rilievo» is a valid empty report), F2 (the report name is `<package>-<round number>.md`, the last is the highest round; `WP-3` and `WP-3-bis` do not mix), F4 (no label for a deferred mandatory finding in `rimandati.md`), F7 (wording of `RIFERIMENTO.md`).

### Changed
- `CONTROLLORE.md` and `RIFERIMENTO.md` to 0.25.0 (date 10 December 2026): rule 6 mentions the completeness check; new rule 6 bis; new paragraph «Triage dei rilievi e completezza (CR-057, CR-058)»; «Chiusura» and «Design e planning come Work Package» of §3 and the line of §2 on the findings of the safety reviewers follow.

### Declared limits
- The tool checks that the choices, the map, the impact list and the completeness record exist and agree; it does not run the search of the old form in the project, and it does not judge whether a choice or an estimate is reasonable.
- The Design has no step in `passo.py` that asks for the dependency map: the check is at the first construction order. Packages already open need the map and an impact list before their next order.
- From 0.25.0 the order to the verifier of a package that is still open needs the impact list, the completeness record and the merged map proposal, and `--rifiuto` needs `rapporto=` when the package has a review report.
- The exception to the Definition of done is carried by the texts and by the recorded choice (`triage_rilievo`); the tool does not judge the mandatory checks themselves, so it neither opens nor closes a package on that basis.
- Not exercised on a real project: the new behaviour was tried on a scratch project only.

## [0.24.0] - 2026-12-06

Bump: MINOR (new tool behaviour: owned files per package, parallel starts as the rule, class of the defect, end-of-run event, reading map in the order; `passo.py` 0.10.0, `registra_agente.py` 0.6.0, `fine_turno.py` 0.5.0). Change Request CR-054, decisions D-054-1 to D-054-7, and the integration point of CR-053. **Local candidate, not released.**

### Added
- `passo.py` 0.10.0 (CR-054, D-054-1): new field `file=<paths|nessuno>` of `--pacchetto`, mandatory when a construction package is opened (`nessuno` is explicit; paths relative to the project, never `..` or the whole folder). A package opened before, without `file`, stays valid: it is treated as «file non dichiarati», the tool says so and does not check overlap for it.
- `passo.py` 0.10.0 (CR-054, D-054-1): in the construction step the tool lists the ready packages (never started, or rejected after the last run; dependencies closed; `--ordine` checks passed; files disjoint from the packages in progress and from the ones already chosen) as «PACCHETTI PRONTI», says why the others are not ready, and tells the Coordinator to start ALL of them in the same turn. The outcome is ESEGUI also when another agent is in progress. The same instruction now heads the list of ready starts of the other steps.
- `passo.py` 0.10.0 and `registra_agente.py` 0.6.0 (CR-054, D-054-1): `--ordine` and the hook refuse the order to an executor when its files overlap those of a package with an agent in progress (same path, one inside the other's folder, or a pattern that covers the other), with the exact files and what to do.
- `passo.py` 0.10.0 (CR-054, D-054-2): the construction step reports the packages whose candidate is delivered and has no verification started, and tells the Coordinator to start all the verifiers and testers of each candidate together; it does not force the start (review is sampled).
- `passo.py` 0.10.0 (CR-054, D-054-3): `--rifiuto` requires `classe` (the class of the defect, one short phrase) and writes it in `rifiuto_revisione`; the verifier order carries, in `MUST`, the single instruction to state the class and every variant found and to verify the whole candidate in one pass. At the second rejection of the same package on the same class the tool says that the builder must change approach and asks to record it with the new event `approccio_cambiato` (`wp`, `classe`, `approccio`, one sentence without test cases); until recorded, `--ordine` and the hook refuse the executor order; the order that follows carries the class to fix as a whole and the new approach in `CRIT`. Rejections recorded before, without `classe`, are not counted.
- `registra_agente.py` 0.6.0 (CR-054, D-054-4): a rejected order now reports the first line received, and every rejection gives the exact command that produces a valid order (`python3 tools/passo.py --ordine <role> <work-package> <task>`, with `--oggetto`, `--affermazione`, `--contro` for the verifiers of a construction package); role, package and task are read from the rejected order even when its header is wrong.
- `fine_turno.py` 0.5.0 (CR-054, D-054-5): the message that refuses the end of the turn says what to do now: the ready starts with their commands (to be started together even if another agent is in progress, the typical cause of the stalls: with ready starts the outcome is ESEGUI and waiting for an agent is not enough), the ready construction packages, or the missing checkpoint with the card to read. The `stallo` event records how many ready starts and how many agents in progress there were.
- `registra_agente.py` 0.6.0 and `claude-settings.json` (CR-054, D-054-6): new `SubagentStop` hook, same script; it writes in `eiraman/ambiente.jsonl` an event `fine_agente` with the same `id` as the start (`run`), profile, package, task, date and `durata_s`, and the field `abbinamento` (`intestazione`, read from the agent transcript; `tipo_agente`; `nessuno`). For every event that names SubagentStop it never blocks the agent. Declared limits: it depends on the fields Claude Code passes to the hook; two identical runs together are matched by start order; without hooks (Codex) the end is not recorded; what is «in progress» is still decided by the output file.
- `passo.py` 0.10.0 (CR-053): `--ordine` appends the reading map of the role (`blocco_lettura` of `lettura.py`, imported when needed: without the module, or for a profile without `lettura`, the order is the same as before). Wire accepts only `KEY: value` lines, so the XML block is written in `eiraman/lettura/<package>-<role>-<round|task>.md` (not in `evidenze/`, where a file named after the package counts as a receipt) and cited in `IN` after the inputs, with one clause in `MUST` when it fits the 800 characters of the field.
- `CONTROLLORE.md`, `RIFERIMENTO.md` (CR-054, D-054-1, D-054-5, D-054-7; CR-053): the order is compiled only with `passo.py --ordine`; with ready starts the turn does not end, even if an agent is in progress; independent work continues while a decision or a question is open (D-054-7); the order carries the reading map and the agent reads at once only what is under `subito` (CR-053). `RIFERIMENTO.md` gets the paragraph «Tempo e rilavorazioni (CR-054)» with the detail of D-054-1 to D-054-7 and the events `approccio_cambiato` and `fine_agente`.
- `schede/ordine.md`, `schede/costruzione.md`, `schede/revisione.md` (CR-054, D-054-1 to D-054-4): `file=` in the opening of a package; parallel starts in the same turn; reviewers and testers of the same candidate together with one correction round; `classe` in `--rifiuto` and the change of approach at the second rejection of the same class; the instruction to the reviewers (class and every variant) stated once, in `revisione.md` and in the verifier order.
- `STATO.md`, `AVVIO.md` (CR-054): `pacchetti[].file` in the format of `stato.json`; the end-of-run event and the command in a rejected order in the description of the hooks.

- `tools/lettura.py` 0.1.0 and `controllore/lettura.json` (CR-053): the reading-map checker and the Coordinator's own map (listed here because `AVVIO.md` now lists `tools/lettura.py` among the tools to copy into a project; the tool and the map are described in their own files).
- `passo.py` 0.10.0 (CR-053, correction round 1): when a profile has a `lettura` map and `tools/lettura.py` is missing, `--ordine` prints an explicit warning on stderr instead of silently dropping the map; `AVVIO.md` lists `tools/lettura.py` in the tools to copy. When the map is present, the clause «read the reading map … first» replaces «read PROFILO.md first» in `MUST` (one reading instruction); a map file that cannot be written is a clean error; `ruolo`, `work-package`, `task` and `--giro` must be plain names (letters, digits, `.`, `_`, `-`), so no path can be built from them.
- `passo.py` 0.10.0 (CR-054, D-054-1, correction round 1): at the spending cap the construction step lists no ready packages and gives no invitation to start, the outcome is not ESEGUI for them, `fine_turno.py` demands no starts, and `--ordine` refuses any start (except the stall analysis) as the hook does. With a `posticipa` derogation of the Manager AI on step 8 the ready list is not shown and the outcome is the postponed one; `anticipa`, `ripeti` and `salta` do not touch the ready list.
- `passo.py` 0.10.0 (CR-054, D-054-1, correction round 1): `file=` paths are normalised with `normpath`, compared without case, an empty path (`./`) and braces are refused, and two patterns with the same root before the first `* ? [` count as overlapping (when in doubt, overlap). A package moved to the construction phase without `file=` gets the same error as a new one; only packages already in construction before CR-054 keep the warning. The hints to open a package now show `file=<percorsi|nessuno>`.
- `passo.py` 0.10.0 (CR-054, D-054-3, correction round 1): the class name is compared without case, punctuation and extra spaces; when a new class is registered on a package that already has classes, the tool shows the existing ones. `CONTROLLORE.md` states the class and the change of approach in one sentence.
- `passo.py` 0.10.0 (CR-054, D-054-1, correction round 1): the «Non pronto» entries are one line each and never cut, so the command to run is always complete; the per-package status lines are no longer dropped.
- `registra_agente.py` 0.6.0 (CR-054, D-054-6, correction round 1): without `tool_use_id` the run `id` is unique (date and random suffix), and one `fine_agente` closes one run even if older records share an id. An unreadable event that names SubagentStop is never rejected (exit 0); any other unreadable event is treated as a start and refused. The command in a rejected order finds the work package even when the first line has no `#`.
- `passo.py` 0.10.0 (CR-054, D-054-1, correction round 2): two patterns are disjoint when both end with a literal suffix after their last wildcard, the suffixes differ and neither ends with the other (`src/*.py` and `src/*.js`, `*.py` and `*.js`). Everything else stays conservative: in doubt, overlap (`src/*.py` with `src/*_test.py`, `src/*` with `src/*.py`, `src/*.py` with `src/sub/y.py` or `src/sub`). A pattern and a literal path always count as overlapping when the pattern could cover a file inside it, because a literal path with a dot may be a folder (`src/*.py` with `src/v1.2`, and so also with `src/a.js`): declare both as patterns or as literal files to run them together.
- `passo.py` 0.10.0 (CR-054, correction round 2): identifiers of role, work package, task and `--giro` must match `[A-Za-z0-9][A-Za-z0-9._-]*`; a new package id passed to `--pacchetto` must match it too. Stated in `RIFERIMENTO.md` (point 4 of «Tempo e rilavorazioni»).
- `passo.py` 0.10.0 (CR-054, correction round 2): `stampa` prints up to 18 extra lines (was 8) so the ready list, the not-ready lines and the package status lines are not cut; `--ordine` at the spending cap exempts the orders with an `RS` event (stall analysis), as the hook does; an active `posticipa` derogation that names a role or a task (without `passo`) adds one line next to the ready list saying which deferral is active and that the role or task must not be started.
- `.github/workflows/validate-profiles.yml` (CR-053, correction round 1): the step «Reading maps (CR-053)» runs with `if: always()`, so it reports even when the previous validator step fails.
- `tools/memoria.py` 0.1.0 (CR-055, D-055-1, D-055-2): new tool. Working memory of the Coordinatore AI and of the Manager AI in `eiraman/memoria/<role>.md`: a STATE part written only by the tool from the registers (capped, long lists end with «… e altri N») and a NOTES part (one line each, at most 300 characters, at most 30 open, refused when it holds a secret, an `allegati/` or discovery-evidence path, or, for the Coordinatore AI, cases or regression); the file stays under 9,000 characters. Hooks `--pre-compact` (regenerates the state, records the event `compattazione`, prints the summary instructions) and `--session-start` (after compaction prints the role line, the role's own memory and the instruction to re-read the `subito` reading map, run `passo.py` and continue; records `ripresa_dopo_compattazione`). Role from the kit session files, with a fallback marker written by PreCompact when `session_id` changes; nothing is printed for a subagent (payload with `agent_id`) or an unknown session; always exit 0. `--autotest` (46 checks).
- `claude-settings.json` (CR-055): hooks `PreCompact` and `SessionStart` (matcher `compact`) running `tools/memoria.py`; `permissions.deny` for Edit and Write on `eiraman/memoria/**`; setting `autoCompactWindow` 200000 (verified on the Claude Code documentation; a changeable choice, per-model settings and `/autocompact` take precedence).
- `passo.py` 0.10.0 (CR-055, D-055-1): commands `--nota "<text>"` and `--nota-chiusa <n>` (Coordinatore AI; refused from the Manager AI session) and `--nota-manager "<text>"` and `--nota-manager-chiusa <n>` (Manager AI session only, checked as `--deroga` is); every run regenerates the STATE of the memory files; `--sessione` and `--sessione-manager` show the existing memory on stderr, so a restarted session starts from it; `agenti.compattazioni` counts the summaries per role.
- `claude-settings.json`, `AVVIO.md`, `passo.py` 0.10.0 (CR-055, fix): `tools/memoria.py` is added to the list of tools to copy; the hook commands of `PreCompact`, `SessionStart` and `SubagentStop` first test that the script exists and exit 0 when it does not (a missing script would make python exit 2, which blocks compaction or the end of a subagent); `passo.py` warns on stderr when `tools/memoria.py` is missing; `AVVIO.md` states what the Claude Code documentation says on `autoCompactWindow` (applies to every model, capped at the model's context window) and what is unverified.
- `tools/memoria.py` 0.1.0, `passo.py` 0.10.0, `permessi.py`, `fine_turno.py`, `consumi.py`, `STATO.md`, `AVVIO.md`, `RIFERIMENTO.md` (CR-055, correction round 1): default `limiti.soglia_contesto` 100000 (was 150000; existing projects keep their value; the threshold plus a margin must stay below `autoCompactWindow`), and the PreCompact instructions no longer depend on the reminder: they ask the summary for a «Da non perdere» section that the resumed session saves with `--nota`.
- `passo.py` 0.10.0 (CR-055, correction round 1): `--nota` and `--nota-chiusa` are accepted only from the session registered in `eiraman/.sessione-coordinatore` (declared limit: a subagent sharing its parent's session id passes the same check). `permessi.py`: `eiraman/memoria/` and `eiraman/ambiente.jsonl` get the same protection against Bash writes as the other protected paths (redirections, `tee`, `sed -i`, `cp`, `mv`, `rm`, writing programs), and Edit and Write on them are refused by the hook as well.
- `tools/memoria.py` 0.1.0 (CR-055, correction round 1): after a summary with a changed `session_id`, the memory is returned only with a proof (the open marker's own session id, or the first user message of the transcript naming the role; with two roles compacting in one window the transcript decides); without proof the session gets one neutral line and no alias is written. The Manager AI SessionStart text tells it to read `eiraman/stato.json` (key `agenti`) and the Vista instead of running `passo.py`. Note path checks normalise `//`, `/./`, `..`, backslashes and percent-encoding; a key word (token, key, password…) is a secret only when followed by a value of 8+ characters in at least two character classes, and card numbers need a valid Luhn check after dates are removed.
- `tools/memoria.py` 0.1.0, `fine_turno.py` (CR-055, correction round 1): STATE also covers the iteration in progress before construction (round, delivered, awaited), the rejections per package (correction rounds used over the limit, classes, pending change of approach) and a Manager-shaped state for the Manager AI (Coordinator sessions, choices and questions waiting, last message received and whether answered, spending, summaries); at PreCompact an unreadable register keeps the last good STATE marked «NON AGGIORNATO» with the time; `fine_turno.py` refreshes both files at every end of turn. `consumi.py --stima` also prints the summaries count.
- `permessi.py` (CR-055, correction round 2): a python, perl, ruby or node command naming a protected path is refused only when it holds a real write (`open(<path>, w|a|x|+)`, `write_text`, `write_bytes`, `unlink`, `os.remove`, `shutil` and similar), not any `.write`, so reads of `eiraman/ambiente.jsonl` stay allowed (the refusal message says so); the quoted text of `bash -c`, `sh -c` and `zsh -c` is scanned with the same rules; `RIFERIMENTO.md` and the docstring state that the check guards against accidents, not a deliberate bypass.
- `consumi.py` 0.2.2 (CR-055, D-055-4): reports how many summaries (`compattazione` events) each governance session had.
- `CONTROLLORE.md`, `RIFERIMENTO.md` (§3), `AVVIO.md`, `STATO.md` (CR-055): working memory and compaction described; `STATO.md` documents `agenti.compattazioni` and the new meaning of `limiti.soglia_contesto`.

### Changed
- `passo.py` 0.10.0 (CR-054, D-054-1): the step «Costruzione, un pacchetto alla volta» is renamed «Costruzione, i pacchetti pronti in parallelo» (`CONTROLLORE.md`, table of the steps, and the tool); the text «i pacchetti indipendenti possono andare in parallelo» of `costruzione.md` and `RIFERIMENTO.md` becomes the rule, within capacity and the spending cap (Guide §8, «Parallelism»).
- `passo.py` 0.10.0: steps 8 and 9 move to their own function `passo_costruzione`, with the same output; it lets the construction step be tested alone. No behaviour change.
- `CONTROLLORE.md`, `RIFERIMENTO.md`: version 0.23.0 to 0.24.0, 6 December 2026.
- `CONTROLLORE.md`, `RIFERIMENTO.md`, `AVVIO.md`, `STATO.md`, `passo.py` 0.10.0, `controlla_messaggio.py` (CR-055, D-055-3): a long context no longer asks for a restart. The section «Contesto lungo e riavvio» becomes «Memoria di lavoro e contesto lungo»; above `limiti.soglia_contesto` `passo.py` tells the Coordinatore AI to save notes with `--nota` (it used to tell it to ask the Manager AI to restart it with a `restart` message); the session is summarised and continues. The `restart` task stays only for a lost or broken session. `limiti.soglia_contesto` keeps its name and default (150000) and becomes the point of the reminder. The sentence of `RIFERIMENTO.md` point 12 on the restart as an incident now speaks of a lost or broken session; `AVVIO.md` «Avvii e riavvii» is rewritten the same way.

### Removed
- Nothing is removed.

## [0.23.0] - 2026-12-06

Bump: MINOR (new tool behaviour: the Manager View has an executive form that the tool enforces; new page `storico.html`; `vista_manager.py` 0.5.0). Change Request CR-052, decisions D-052-1 to D-052-4. **Local candidate, not released.**

### Added
- `vista_manager.py` 0.5.0 (CR-052, D-052-4): checks the executive form of `eiraman/vista/manager.md` and, when it is not respected, writes no page and exits with 1 and a message in plain Italian that says what to correct: zero or more than four `###` entries in `## In evidenza`, more than 300 words in `## Il resto in breve`, any other `##` section, `###` entries outside «In evidenza».
- `vista_manager.py` 0.5.0 (CR-052, D-052-3): lays out `eiraman/vista/storico.md` (written by the AI Manager, newest first) as `eiraman/vista/storico.html`, with the same layout and Markdown rules as the View and a link back to the View; `storico.html` is accepted as a link target in the text. When `storico.md` is missing the page is still generated, with a short empty-state line, so the link in the View is never broken (choice of the executor: the simpler of the two options).
- `vista_manager.py` 0.5.0 (CR-052): a View in the previous form (neither «In evidenza» nor «Il resto in breve» in any `##` heading) is still laid out, with a notice on stderr that says the form is the previous one and how to move to the new one.
- `vista_manager.py` 0.5.0 (CR-052, correction round 1): section headings are compared after casefold and after stripping `*`, `_`, backticks and a trailing `:` (`## **In evidenza**` and `## In evidenza:` are accepted); a View with «Il resto in breve» but no «In evidenza» is refused. Also refused: a duplicate «Il resto in breve», «Il resto in breve» before «In evidenza», any text before the first `##` other than the H1 and the lines of links (see the next lines), headings of level 4 or deeper, `###` without a space or with an empty title.
- `vista_manager.py` 0.5.0 (CR-052, correction round 1): the link to `storico.html` is always present: when the text has none, the tool adds it to the navigation, as it does for `documenti.html`. The summary word count drops list markers, table rules and pipes, blockquote marks, emphasis marks, backticks and link URLs, and counts only tokens with a letter or a digit (300 passes, 301 is refused). `manager.md` and `storico.md` are refused when they are symlinks or not regular files. Every refusal says that the page shown is still the previous one when an `index.html` exists.
- `vista_manager.py` 0.5.0 (CR-052, correction round 2): before writing anything the tool refuses (exit 1, nothing written) when a symbolic link is found among: `eiraman`, `eiraman/vista`, the existing outputs `index.html`, `storico.html`, `documenti.html`, the folder `doc/` and the files in it; and, as in round 1, the two sources `manager.md` and `storico.md` when they are symlinks or not regular files. The project folder argument itself is resolved as before and not checked.
- `vista_manager.py` 0.5.0 (CR-052, correction round 2): the lines of links above the first section accept the separators `·`, `|`, `-`, `–`, `—`, `,`, `/` and may be one or two; any other text there is refused with a message that says what is allowed (the title and one or two lines made only of links) and to move the text into the first entry. A line that starts with `#` without a space is plain text, not a title, and gets the same message. A second `# ` title anywhere in the executive form is refused. An unclosed code fence in the executive form is refused with a message that says to close it.

### Changed
- `AVVIO.md` (CR-052): the line that describes the Manager View to the Human Manager now describes the executive view (at most four items in evidence, a summary of the rest) and the history page.
- `RIFERIMENTO.md` (CR-052): version line and the folder map of `eiraman/vista/` (adds `storico.md` and `storico.html`).
- `CONTROLLORE.md`, `RIFERIMENTO.md`: version 0.22.0 to 0.23.0, 6 December 2026.

### Removed
- Nothing is removed. The content of the previous five-point form moves to the history page; the project tree (CR-036) and `documenti.html` are unchanged.

## [0.22.0] - 2026-12-05

Bump: MINOR (new obligations and tool behaviour; `passo.py` 0.9.0, `registra_agente.py` 0.5.0, `valida_wire.py` 0.7.0, Wire 0.6.0). Change Request CR-047: the context a closing agent leaves must reach the agents that continue, and the build and review loop must converge. **Local candidate, not released.** A project state written by 0.21.6 does not crash: what is missing is reported with the command that adds it (`Da completare` in the output of `passo.py` and in `agenti.avvisi_pacchetti`).

### Added
- Rule 1 (CR-047): `passo.py --ordine` adds to `IN` the abstract of every package the new package depends on; a declared dependency without a valid abstract makes the order refused. For the POC and Design packages that the environment opens, the dependency is the one of the phase (Discovery, then Discovery and POC).
- Rule 2 (CR-047): `passo.py --pacchetto` requires `dipende=<id,id…|nessuna>`, on first opening and where a package lacks it; ids are checked against `stato.json`; a construction order for a package without `dipende` is refused (tool and hook).
- Rule 3 (CR-047): the abstract is a Wire message `T:abstract` with eight fixed fields (Wire 0.6.0); a package closes only if the abstract has all the fields, each non-empty (`abstract_errori`, checked at closure in step 8). `passo.py --ordine <role> <package> <task> --giro abstract` composes the order that writes it.
- Rule 4 (CR-047): Discovery (before R1), POC (before Design) and Design (before R2) close with an abstract; `passo.py` offers the start (Facilitator T11, functional analyst T05, AI Scrum Master T08). For a phase already past, the missing abstract is a notice, not a stop.
- Rule 5 (CR-047): `eiraman/abstract/LEZIONI.md`, one line per closed package taken from the field `KNW` by `passo.py` (automatic); `--ordine` adds it to `IN` for every role except those under hard blinding or independent context (`senza_blinding`); the hook refuses an order that gives it to a tester, a reviewer, the K1 judge, the AI Reviewer or the Security Officer (hard blinding, independent context).
- Rule 6 (CR-047): review criteria (what is looked at, pass or fail, one or two examples) in a file fixed before construction (`--pacchetto … criteri=<file>`, three non-empty sections checked); the order to a construction executor carries it in `IN` and `CRIT` and is refused without it (tool and hook); the criteria cannot change after the first order (fingerprint in the log). The order to the executor carries the cause of the last rejection, never the list of cases; the order to a verifier asks for undisclosed cases of its own and at least one negative control.
- Rule 7 (CR-047): `passo.py --rifiuto <package> causa=… regressione=<file in eiraman/regressione/>` makes every rejected defect a permanent check and counts a correction round; the limit is `limiti.giri_correzione` (from the mandate, default 2); when exhausted the package is suspended and `passo.py` opens a choice (`punto=giri_correzione`) for the AI Manager, who can grant more rounds with `giri=<n>`. Verifier orders list the regression files of the same area (`area=`, default the package id).
- Rule 8 (CR-047): `--pacchetto … prova=si` declares a trial build; construction orders for it are refused by `passo.py --ordine` and by the hook, and the package does not close, without `eiraman/evidenze/<package>-isolamento.md` (sections «Prova positiva» and «Prova negativa», each with `Comando:` and `Esito:`). The tool checks that the proof is recorded and complete; it does not run it.
- Rule 10 (CR-047): the order to a verifier of a construction package carries `TGT: object … ; claim … ; against <file>` (`--oggetto`, `--affermazione`, `--contro`); refused without it (tool and hook).
- Rule 11 (CR-047): Design closes with the staffing list (`eiraman/evidenze/<package>-scrum-master-ai-T09-staffing<k>.md`): per role «nel registro» or «mancante; copertura: profilo vicino … con limite … | nuovo profilo … | passo saltato …»; `passo.py` checks it (a role declared present must exist, a missing one needs its coverage) before the choice of the AI Manager and attaches it.

### Review fixes of the candidate (CR-047, same version)
- Rule 1 (CR-047, decision D1): `--ordine` adds the dependency abstracts to `IN` for every role except those under hard blinding or independent context (new `senza_blinding`: reviewers, verifier testers, K1 judge, AI Reviewer, Security Officer, Discovery group members); for those excluded roles it adds only the product files cited in the field `ART` of those abstracts (`file_citati`): regular files, never folders, and nothing under `eiraman/abstract/`, `eiraman/evidenze/`, `eiraman/regressione/` or `eiraman/casi/` (real paths, case-folded). `RIFERIMENTO.md` box 1 and §3, `QUALIFICAZIONE.md` CX-05, cards `contesto` and `ordine` aligned.
- Rules 3 and 4 (CR-047): the abstract order has exactly one OUT path (its own abstract) and the hook skips the checks of rules 2, 6, 7, 8 and 10 only when every OUT path is that abstract.
- Rule 5 (CR-047): paths in `IN` are resolved (realpath, case-insensitive); a folder that contains `LEZIONI.md` or an index file (`…-ingressi-…`) that lists it is refused for blinded roles, by `--ordine` and by the hook. The cards say blinding is by order: no hook restricts reads.
- Rule 6 (CR-047): `--rifiuto` refuses a cause that is more than one sentence, lists cases (`case`, `caso`, numbered items, `;`) or quotes the regression file; the executor's `NEVER` adds `eiraman/regressione/` and `eiraman/casi/` (reviewer's cases); the verifier order carries the criteria file in `IN`; after a `decisione_manager_ai` on the package the criteria fingerprint is recorded again, and the hook records it for hand-written orders; the three criteria sections need three distinct headings. Texts say «l'ordine non consegna mai i casi all'esecutore».
- Rule 3 (CR-047): placeholders are compared without punctuation (`n.a.`, `??`, `---`, `nil`, `tba`, `null`, `tbd`, `todo`, `xx`, `ok`, `no`, `nothing`, `niente`); `none` is refused for `RCV` and `ART`, for `KNW` in a construction package and for `NEG` when the package has `rifiuto_revisione` events (`valida_wire.py` `check(…, ctx)`, Wire 0.6.0).
- Rule 3 (CR-047, decision D2): a construction package closed before the first CR-047 event (no `dipende`, no `criteri_fissati`) gets a notice, not a reopening; only new closures are blocked.
- Rule 5 (CR-047): `LEZIONI.md` lines are written only for packages that are closed (or phases that are past), `none` is no lesson, and a rewritten abstract replaces its line.
- Rule 7 (CR-047, decision D5): an executor order is refused (tool and hook) on a package with an open `giri_correzione` choice; `limiti.giri_correzione` must be an integer >= 0, otherwise `--rifiuto` and executor orders report the error; the mandate value is the maximum correction rounds of the Work Package record, a counter separate from the «tentativi consentiti» that promotion uses (D5, reworded after the cross-check with the Guide: two counters).
- Rule 8 (CR-047, decision D3): the isolation proof needs, in each of its two sections, `Comando:` and an explicit `Esito: superata`; the tool checks that the proof is recorded and passed, it does not run it (known limit, stated in the cards).
- Rule 10 (CR-047, decision D4): the hook checks that the file after `against` exists; the box in `RIFERIMENTO.md` says the orders the tool builds around a fixed object already name it.
- Rule 2 (CR-047): `--pacchetto` rejects dependency cycles; an update of a Discovery, POC or Design package opened before CR-047 proceeds with a notice instead of requiring `dipende`; the hint of step 8 and card `costruzione` include `dipende=`.
- Notices (CR-047): `passo.py` prints every notice «Da completare» (up to six, then the count of the hidden ones); the label no longer says CR-047.
- Rules 3 and 4 (CR-047): `scrum-master-ai` 0.4.2, task T08 lists the eight fields of the abstract.
- Documents: events `criteri_fissati` and `rifiuto_revisione` described in `RIFERIMENTO.md` and `STATO.md`.
- Fixed (not CR-047 rules): `file_con_prefisso` no longer lets `WP-1` match `WP-10` (the next character must not be alphanumeric); CR-047 listed here because the new abstract and closure checks rely on it.
- B1-bis (CR-047, rule 1, decision D1): `file_citati` returns only regular files cited in `ART`, never folders, and nothing under `eiraman/abstract/`, `eiraman/evidenze/`, `eiraman/regressione/` or `eiraman/casi/` (real paths, case-folded); `--ordine` and the hook refuse any `eiraman/abstract/` path (or a folder that contains it) in the `IN` of a non-executor (`cita_abstract`).
- Rule 5 (CR-047): the hook again refuses an order of a blinded role that names `eiraman/abstract/LEZIONI.md` anywhere in its text (case-folded substring), not only in `IN`.
- Rule 6 (CR-047): `causa_errori` compares with the regression file in both directions (the cause contains a line, is contained in a line after the `caso:`/`case:` label, or shares at least 60% of its words with a line); `case`/`caso` count only as a label (`case:`, `caso 1`) or numbered items, so «upper case e-mail …» and «in ogni caso …» pass; abbreviations (`e.g.`, `i.e.`, `es.`, `ecc.`) do not end a sentence.
- Rule 6 (CR-047): the criteria fingerprint is recorded again only after a `decisione_manager_ai` on a choice about the criteria (`punto=criteri`, or `allegato` = the criteria file); a decision on `giri_correzione` does not fix edited criteria. New `punto` `criteri`; the refusal message names the command that opens the choice.
- Rule 2 (CR-047): the hook refuses an order to a construction role on a package that is not in `stato.json` (it no longer creates it with `fase: None`) and prints the `--pacchetto` command; Discovery, POC and Design orders are unaffected (checked by running the phase flow).
- Rule 8 (CR-047, decision D3): only a line that is exactly `Esito: superata` (optional final period) counts.
- Rule 3 (CR-047): placeholders `xx`, `ok`, `no`, `nothing`, `niente` are refused too (`_dialetto/wire.json`).
- Notices (CR-047): the update notice of a phase package without `dipende` no longer says «aperto prima di CR-047».
- Registry CHANGELOG: `Da aggiornare (CR-047)` replaced by `Da completare`; the `scrum-master-ai` line cites rules 3 and 4.
- B2 (CR-047, rules 1 and 5, decision D1): the test for abstracts and `LEZIONI.md` is `senza_blinding(root, ruolo, wp)` (every role except reviewers, verifier testers, protected roles and Discovery packages), not `esecutore`; POC and Design orders carry the phase abstracts and `LEZIONI.md` again, and the hook uses the same test. Rules 2, 6, 7 and 8 keep `esecutore`.
- Rule 6 (CR-047): the criteria fingerprint is fixed again only if the decision on the criteria choice carries `criteri=approvati`; a decision that rejects the change leaves the order refused until the criteria file is restored (message and `RIFERIMENTO.md` give the syntax).
- Registry CHANGELOG: D5 listed before D6.
- B3 (CR-047, rules 1 and 5, decision D1): the Discovery exclusion of `senza_blinding` is decided by the phase registered for the package in `eiraman/stato.json` (new `fase_pacchetto`), not by an id prefix; only an unregistered id (or one registered with an unrecognised phase) falls back to the ids the tool composes, matched with exact patterns (new `tipo_id`; `fase_per_id` rewritten on it: `WP-S[-n]`, `WP-G[-<wave>]`, `WP-R1`…`WP-R4`, `WP-R3-<wave>`, `WP-RS`, `WP-POC[-n]`, `WP-D[-n]`). Construction packages such as `WP-SEC-01`, `WP-GUI-01` or `WP-R10-01` now get the dependency abstracts and `LEZIONI.md`; tool and hook pass the registered packages to the same test.
- Rule 1 and 5 (CR-047, decision D1): the Design Thinking Facilitator is excluded on every package (`HARD_BLINDING`), as `RIFERIMENTO.md` §3 and §3 bis list it under hard blinding; box 1 and 5 of `RIFERIMENTO.md`, cards `contesto` and `ordine` name it and the Discovery members on Discovery packages, and say the phase is the registered one.
- Rules 2, 6, 7, 8 and 10 (CR-047): `--ordine` and the hook use one predicate for the construction checks, `pacchetto_costruzione` (package registered with the construction phase), and one refusal, `fase_ordine_errore`: a construction role does not start on a package that is not registered (and is not an id the tool composes) or that has an unrecognised phase, and a construction executor does not start on a Discovery, POC or Design package. `WP-DB-01`, `WP-POC2-01` or `WP-D2-01` registered as construction no longer skip criteria and isolation proof, and the hook no longer refuses the tool's own order.
- Rules 1, 4 and 8 (CR-047): every other id-prefix test of `passo.py` and `registra_agente.py` uses the registered phase or the exact patterns: default phase dependencies (`dipendenze`), the POC protection of `protetto`, the waiver `ripeti passo=3|6|7` (`file_di_fase`, gate files excluded from the Discovery), «Design already started» (`aggiorna_lezioni` and the POC abstract notice), title and phase of a package the hook opens (`tipo_id`).
- Rule 5 (CR-047, decision D1): the header written into a new `LEZIONI.md`, the comment of `LEZIONI` and the docstrings of `esecutore`, `cita_abstract` and `file_citati` no longer say «executors only» or «non-executor role».
- Rules 6 and 7 (CR-047): a choice registered for `punto=criteri` or `giri_correzione` carries the field `decisione` with the syntax the AI Manager uses (`criteri=approvati`, `giri=<n>`), shown in `agenti.scelte_aperte` and printed for the Wire `decision`; `--scelta … punto=criteri` needs `wp=` of a construction package; `decisione_manager_ai` refuses `criteri=` other than `approvati` and `giri=` that is not an integer >= 1; the answer Wire states an approved criteria change or the rounds granted. `STATO.md` describes the field.
- Rule 8 (CR-047, decision D3): each of the two sections of the isolation proof appears once, with its own heading, and has exactly one `Esito:` line, subsections included, equal to `Esito: superata`; a section with a failing outcome and a passed one is refused.
- Rule 3 (CR-047): placeholders are refused by rule, not by a longer list: a value of at most two characters or a single repeated character (punctuation removed) is empty; `wire.json` keeps the words (`nil`, `tba`, `tbd`, `todo`, `null`, `nothing`, `niente`) and drops `na`, `xx`, `ok`, `no`, now covered by the rule.
- Rule 7 (CR-047, decision D5, reworded after the cross-check with the Guide 1.0.0-rc.8): two counters. `giri_correzione` (default 2) is the maximum correction rounds of the Work Package record, separate from the «tentativi consentiti» that promotion uses (Guide §7.1, §9); the «tentativi consentiti» keep their outcome, a decision point. `RIFERIMENTO.md` (Wave) and card `costruzione` reworded; `STATO.md` maps the Guide's field «maximum correction rounds» to `limiti.giri_correzione` plus the grants `giri=<n>`. Documents only.
- Method reference (CR-047, cross-check with the Guide): The Eiraman Guide 1.0.0-rc.8 (Italian translation 1.0.0-rc.8+it.1) in the headers of `CONTROLLORE.md`, `RIFERIMENTO.md` and `QUALIFICAZIONE.md`, in `RIFERIMENTO.md` §1 and the version note, in `AVVIO.md` and in the `metodo` of `STATO.md`. The docstrings of `tools/passo.py` and `tools/registra_agente.py` cite rc.8 too (one word each, no behaviour change).
- Rule 1 (CR-047, decision D1): card `ordine` says the registered phase decides and the id only for an unregistered id the tool composes; `CONTROLLORE.md` names the D1 exception (blinded roles get only the files cited in `ART`). Documents only.
- Rules 8 and 11 (CR-047): terms aligned with the Italian Guide: «Isolamento dei test» for rule 8 in the `RIFERIMENTO.md` box («prova di isolamento» stays for the proof); «controllo degli organici» next to «Staffing» in box 11 and card `design`.
- Rule 9 (CR-047): the `RIFERIMENTO.md` box says the short trial reaches the Human Manager through the AI Manager, as card `costruzione` does.

### Known limits
- Qualification cases for the CR-047 rules are not added to `QUALIFICAZIONE.md`; they are to be written before qualification.
- Blinding is by order: no hook restricts what an agent reads.

### Changed
- Rule 9 (CR-047), documents only: when an acceptance criterion is a use judgment of the Human Manager, the first delivery is a short trial for the Human Manager; a substitute indicator may support it, never replace it (`costruzione.md`, `design.md`, `mandato.md`).
- Rule 12 (CR-047), documents only, in `governo/manager-ai` 0.6.0: see its changelog; decision D6 of the AI Coordinator (the three approved reasons only; a critical question counts as a reserved decision, the restart gesture as an incident) is in the registry CHANGELOG.
- `CONTROLLORE.md`, `RIFERIMENTO.md` (new box «CR-047, regole 1–12»), `STATO.md` (new package fields, `limiti.giri_correzione`, `rifiuti_revisione`), cards `contesto`, `ordine`, `costruzione`, `revisione`, `design`, `scoperta`, `poc`, `revisore-ai`, `mandato`: aligned to the rules above.
- `registra_agente.py` 0.5.0: the hook applies the checks of rules 2, 5, 6, 8 and 10 to every order on a construction package.


## [0.21.6] - 2026-11-28

Bump: PATCH (0.21.5 to 0.21.6): only references change, no behaviour (decision D-041-I). Alignment to the final text of The Eiraman Guide 1.0.0-rc.7 (Change Request CR-041, WP-41B). **Local candidate, not released.**

### Changed
- The headers and the citations of `CONTROLLORE.md`, `RIFERIMENTO.md`, `QUALIFICAZIONE.md` and `AVVIO.md`: «RFC 0007 (candidata)» and «candidata» removed, because the Guide 1.0.0-rc.7 is final (VERSIONING.md, section 5: «The Eiraman Guide 1.0.0-rc.7»).

## [0.21.5] - 2026-11-28
Bump: PATCH (0.21.4 to 0.21.5). Change Request CR-041 (D-041-C, D-041-H, D-041-I). **Local candidate, not released.**

### Changed
- `AVVIO.md`: the main session (AI Manager) runs on `opus`, effort `high` (was Fable 5.2 at `medium`), as in pilots 7, 8 and A2. No rule, card or tool changes: by D-041-H and D-041-I the behaviour that worked in the pilots is not modified.

## [0.21.4] - 2026-11-28
Bump: PATCH (0.21.3 to 0.21.4). Last check of `fe3feaa`. **Local candidate, not released.**

### Fixed
- `passo.py` 0.8.4: `--deroga salta ruolo=analista-funzionale` (or its task) is refused, with a message that explains it: the functional analyst produces the Design backlog (T06) on which D38, D39 and D41 rest and belongs to the Discovery group (Guide §8). `deroga.md` aligned.
- A long list of backlog items still to do no longer overflows the `MUST` field (800 characters, so `--ordine` refused): beyond 480 characters the tool writes `eiraman/evidenze/<wp>-da-fare.md`, cites it in `MUST` and adds it to `IN`.


## [0.21.3] - 2026-11-28
Bump: PATCH (0.21.2 to 0.21.3). Pilot 8: the developer made a second empty round, re-checking what was done and writing no pages, access, list upload or start command, because the order did not say what was missing (with CR-040 the backlog reached the tester, not the developer). **Local candidate, not released.**

### Fixed
- `passo.py` 0.8.3 (D41 extended): `--ordine <developer>` puts in `IN` the Design backlog and, if it exists, the previous output of the same order; in `MUST` it lists the backlog items not yet covered, derived by the tool by comparing each bulleted item with the previous output and the files in `consegna/` (an item is covered when at least half of its words appear there). When it cannot derive them it says «build the whole backlog: complete the items not yet built». `costruzione.md` and `python-developer` 0.4.0 aligned.


## [0.21.2] - 2026-11-28
Bump: PATCH (0.21.1 to 0.21.2). Independent review of `08d01b6`, `83ef3a7`, `1e08290`; the Guide does not change. **Local candidate, not released.**

### Fixed
- **POC (D40) and Guide §8** («All five phases MUST be executed»). `--deroga salta` on the POC task is refused like the mandatory controls (`passo.py` 0.8.2, `protetto`), and `poc.md`, `deroga.md`, `RIFERIMENTO.md` say so; when the technical risk is nil the POC stays minimal (a few lines run, or the check of the environment such as the Python version and the server start, with `ESITO:`). The phrase «skipped with a waiver» is removed from the D40 entry of 0.21.0.
- **Step 8 without packages.** `passo.py` prints the exact command `python3 tools/passo.py --pacchetto <id> fase=costruzione titolo=…` instead of «aprili dal piano».
- **Wave gate in the hook.** `registra_agente.py` 0.4.4 rejects the start of a construction role on a package of a Wave before that Wave's gate is closed (Guide §14); tried before and after the gate.


## [0.21.1] - 2026-11-28
Bump: PATCH (0.21.0 to 0.21.1). Pilots 7 and 8: construction stopped because `passo.py` recognised as construction packages only those with the phase written «Scale»; packages added by hand had another name, and in pilot 7 the Design packages were marked «Scoperta» (the hook copied the project phase). **Local candidate, not released.**

### Fixed
- `passo.py` 0.8.1: the phase of a package is written by the tool: `--pacchetto <id> fase=<apertura|scoperta|poc|design|costruzione|consegna> [titolo=…]`, closed list; a name outside the list is refused with the allowed ones; common synonyms (`scale`, `costruzione`, `build`, `sviluppo`, `design`, `consegna`…) are recognised and normalised to the kit's names. A package without a recognised phase shows in the state for agents (`avvisi_pacchetti`) instead of blocking silently.
- `registra_agente.py` 0.4.3: a package opened by the hook takes its phase from its id (`WP-POC` is «POC», `WP-D` and `WP-R2` «Design e planning», `WP-S`, `WP-G`, `WP-R1` «Scoperta»), no longer from the project phase.
- `ordine.md`, `costruzione.md`, `poc.md`, `STATO.md` aligned: the Coordinator opens construction packages with `--pacchetto`, never writing the phase by hand.


## [0.21.0] - 2026-11-28
Bump: MINOR (0.20.1 to 0.21.0). Change Request CR-040, decisions D38 to D42. Human Manager: «Facciamo anche un'analisi della fase di design dopo 7 ed 8», then «Sì, apri la CR». Facts (`ANALISI-DESIGN-P7-P8.md`, `QA-PILOTA7.md`): the four blockers of the pilot 7 acceptance test are functions missing from the backlog (replacing the demo data with the real ones, deleting somebody else's booking, managing colleagues, unlocking); no role of the Design handles security and data; the POC is on paper only; the backlog has no acceptance criteria verifiable by a user; the base documents stay those of the opening. The Guide does not change. **Local candidate, not released.**

### Changed
- **D38, complete backlog.** `design.md` and the functional analyst profile: when the product handles personal data the backlog has the section «Amministrazione e dati» (importing or replacing the real data, correction, deletion, unlocking, retention) and every item has an acceptance criterion verifiable «da utente». `passo.py` 0.8.0 checks the section and the criteria and reports a miss in the state for agents (`agenti.avvisi_backlog`); it blocks nothing (the AI Manager decides in hindsight).
- **D39, backlog review.** The security and privacy reviewers review the backlog once, at the end of each Design iteration, before R2: two starts of the Design (`giro=backlog<k>`), so in the same iteration they do not work twice; their outcomes go with the end-of-Design choice. No new role.
- **D40, real POC.** `poc.md` and the analyst's order: a minimal script that really runs on the main technical risk, with command and output, first line `ESITO:`. The POC is never skipped (Guide §8); when the technical risk is nil it stays minimal: a few lines run, or the check of the environment, with the line `ESITO:`.
- **D41, tests from the criteria.** `costruzione.md` and the functional tester profile: the backlog's acceptance criteria are the tester's tests, run on the screens or with HTTP requests as the user would; `passo.py --ordine tester-funzionale` carries the backlog in `IN`.
- **D42, base documents.** The simplest solution: at the end of the Design `passo.py` updates `architettura.md`, `piano.md` and `decisioni.md` by itself with an extract from the Design, in a marked block «Dal Design» that replaces the previous one (the alternative, making `vista_manager.py` show them as outdated, leaves them stale). `RIFERIMENTO.md`, `STATO.md` aligned.


## [0.20.1] - 2026-11-28
Bump: PATCH (0.20.0 to 0.20.1). Independent review of CR-039 (`b398bbd`); the Guide does not change, so where a point touched a MUST the kit is made conform. **Local candidate, not released.**

### Fixed
- **Wire not repeated.** `passo.py` 0.7.1 prints «scrivi il Wire `decision` in <file>» for every open choice whose message file is missing, at each run (it appeared only in the turn that registered the choice, then ESEGUI without a command and a false stall).
- **Reserves in the mandate.** When the judge's outcome is `convergente_con_riserve` (or `non_convergente` approved by the person), step 5 lists the judge's file among the inputs and the mandate choice (`--scelta … punto=mandato`) carries the reserves by itself (`riserve`: the file, `punti_aperti`: the list), so they no longer depend on the text of `mandato.md` alone.
- **Projects already open.** `esito_giudice` values of before are translated: `superato` is `convergente`, `non_superato` is `non_convergente`.
- **Non convergent Discovery (Guide §8: «the Human Manager MUST then approve the Vision or relaunch»).** With `non_convergente`, and by the same rule with `convergente_con_riserve`, the choice on the Vision is reserved to the Human Manager: `passo.py` registers it itself (`punto=visione`, outcome and reserves attached), the AI Manager takes it to the person with the judge's outcome and its recommendation (it may group it with other questions) and records it with the person's words, `decisione_manager_ai punto=visione scelta=<approva|rilancia> parole=…` (the command refuses it without the words, and the AI Manager cannot close the Discovery by itself); `rilancia` opens another iteration, `approva` goes on and the reserves pass into the mandate as open points. `scoperta.md` and `RIFERIMENTO.md` updated.


## [0.20.0] - 2026-11-28
Bump: MINOR (0.19.1 to 0.20.0). Change Request CR-039, decisions D35, D36, D37. Human Manager: «Rivediamo il ruolo del giudice. non ha approvato una sola revisione fino ad ora», then «Sì, apri la CR». Facts: the K1 judge issued 6 judgements in 3 pilots (4, 7, 8), all negative, about 0.6 dollars each; after CR-036 to CR-038 the decisions are taken by the Human Manager and the AI Manager and the group produces questions and hypotheses, but the criteria still asked for group Decisions with door, undo cost and Delphi consensus, and the judge saw neither the Manager's answers nor the AI Manager's decisions. The Guide does not change. **Local candidate, not released.**

### Changed
- **D35, content criteria.** The judge answers one question: «Sappiamo abbastanza per costruire ciò che la persona ha chiesto?». The fixed criteria that `passo.py --criteri` adds (`CRITERI_FISSI`) become: every need of the request and of the Manager's answers has a source of decision (Manager's words, AI Manager's decision, Decision proposed by the group and confirmed, or a declared open point); no contradictions among the sources; every reserved matter has a value or an open point; the risks for people and data are indicated. Door, undo cost, Delphi consensus and the members' positions are notes, not reasons for a negative outcome.
- **D36, complete inputs.** `passo.py --ordine giudice-k1` puts in `IN` (through the index file when needed): the synthesis, the reviewers' outcomes, the Manager's answers (`manager/risposta-*.md`), the AI Manager's decisions and waivers (a new file `evidenze/<wp>-decisioni-manager-ai.md` written from the register) and the criteria file. Hard blinding stays: no raw contributions of the members. Replayed on a copy of pilot 8: the package has exactly these files.
- **D37, three outcomes.** `convergente`, `convergente_con_riserve` (with the open points listed) and `non_convergente`, read from the first line `ESITO:` of the judge's file or from `--evento esito_giudice esito=…` (which accepts only the three). `convergente` goes on by itself; the other two lead to the AI Manager's end-of-iteration choice (`integra` | `chiudi`) with the reserves attached, which `passo.py` registers by itself; as a rule it closes and the reserves pass into the mandate as open points (`mandato.md`). `scoperta.md`, `RIFERIMENTO.md`, `QUALIFICAZIONE.md` aligned.
- **Reading of the Guide, to carry into an RFC.** Guide §8 «Convergence» asks the Facilitator to restate the answers as Principles, Decisions and open points and iterate to consensus. The kit reads the Decisions of the group as **Decisions proposed by the group and confirmed by the Human Manager or by the AI Manager**. The Guide is unchanged; if the pilots hold, the reading should be made explicit with an RFC.
- Note (Guide §15, «Measuring the method»): in the comparison of pilot 7 against the pair, the baseline reaches a similar result at about one twentieth of the cost; it is a single run, not a campaign, so it does not trigger the Guide's obligation.


## [0.19.1] - 2026-11-28
Bump: PATCH (0.19.0 to 0.19.1). Independent review of CR-038 (`16e3dac`); where a point touched a MUST of the Guide, the compliant behaviour is restored. **Local candidate, not released.**

### Fixed
- **High 1.** `passo.py` 0.6.1: `--deroga salta` and `posticipa` refuse the Security Officer, the security and privacy reviewers, the K1 judge, the AI Reviewer and the tasks of the risk class (D22), by role or by output file; the refusal cites the rule (Guide §5, §6, §14) and points to `ripeti`. A postponement of those controls is allowed only with `fino_a=<date>`, never with an open condition, and `posticipa passo=2` is refused. `Stato.saltato` ignores such a waiver even if written by hand.
- **High 2.** `anticipa` has a perimeter (`anticipo_ammesso`): nothing before the security gate (the gate itself excepted) or before the approved mandate, no construction role before R2. It is checked when the waiver is written, when `passo.py` applies it and in `registra_agente.py` 0.4.2, which also rejects any construction role before R2 at every step.
- **High 3.** Gate at every Wave (Guide §14): restored in `gate.md` and `informativa.md` 8 (informative mode: registration by reference, `gate_scopo_invariato`) and in `passo.py`, which gives the Security Officer's start for each Wave of open packages (`evidenze/WP-G-<Wave>-security-officer-T02-wave-<Wave>.md`) before the Wave's work. `costruzione.md` stays consistent.
- **High 4.** `ripeti` on the Security Officer reopens the gate (the gate closes only on a fresh `security-report.md`, and the start is proposed again); `ripeti` on R2 works: the waiver stores a `ts` with milliseconds, so a file written in the same second no longer counts as fresh. Both tried.
- **R1 before the mandate** (Guide §4) restored as a separate passage, one report: `passo.py` step 4, `revisore-ai.md`, core, `mandato.md`, `RIFERIMENTO.md`, `vista_manager.py` 0.4.5. Cost in the simulation: one more review run (5 to 6).
- **Notes.** `posticipa fino_a=`: the state for agents (`deroghe`) shows `ripresa` once the date has passed, and `deroga.md` and `manager-ai` say that the AI Manager resumes the action then. The spend cap: a `budget.tetto` in `stato.json` no longer opens the Discovery; it needs `decisione_manager_ai punto=tetto_scoperta tetto=… parole=…` (the Human Manager's words), and `passo.py` registers the open choice itself (CR-036 point 2 stays closed). Normative text restored: in `gate.md` «I trattamenti che il Manager adotta diventano Decisioni e passano dalla loro revisione»; in `revisore-ai.md` the stop of construction on a missing step and the fallback without a different model.


## [0.19.0] - 2026-11-28
Bump: MINOR (0.18.0 to 0.19.0): procedure, tools and cards change. Change Request CR-038, decisions D31, D32, D33. Human Manager: «Rivediamo la mia decisione precedente. Il Manager AI non ha potere di modificare il KIT ma può chiedere al coordinatore di anticipare o posticipare l'avvio di azioni, richiedere di ripetere fasi o taskin base alle sue leggi (e.g. una revisione sbagliata, un DT incompleto). Il Coordinatore deve aggiungere al suo profilo questa capacità di Deroga del manager AI. Avendo ora il Manager AI questa capacità rivediamo tutto il phase.py ed il profilo del coordinatore per rendere tutto il processo più snello: se sbaglia il processo è il manager ha gestire l'eccezione. Abbiamo osservato che il Manager ha più facilita di agire a consuntivo che a preventivo.» And: «Processo snello per me significa anche rivedere i passaggi di review che abbiamo per lasciarli al minimo.» The Guide does not change. **Local candidate, not released.**

### Changed
- **D31, the AI Manager does not change the kit.** `permessi.py` 0.2.0 blocks every session, the AI Manager included, from writing to `tools/`, `role-profiles/`, `controllore/`, `schede/`, `CONTROLLORE.md`, `RIFERIMENTO.md`, `STATO.md`; `claude-settings.json` repeats it with static `deny` rules on Edit and Write. The hook stays (instead of going back to static rules only) because it also covers Bash and protects `eiraman/.sessione-manager-ai`, which `decisione_manager_ai` and `--deroga` rely on. `AVVIO.md` and the kit README (`site`) no longer say the AI Manager changes the kit.
- **D32, waivers.** `passo.py` 0.6.0 `--deroga <anticipa|posticipa|ripeti|salta> legge=<n> motivo=… [passo=|task=|ruolo=]`, only from the AI Manager's session: `anticipa` starts an action now; `posticipa` defers it until a resume condition (`fino_a`, `finche_manca`, `finche_non`); `ripeti` redoes a task, a role or a phase (3, 6, 7 open another iteration; 8 redoes the reviews) with the given inputs: files written before the waiver do not count; `salta` removes a superfluous action (role or task, never a step: the Guide's order does not change; added type, consistent with case 3 of `manager-ai`). `passo.py` applies the waivers when it computes the step and the ready starts; `registra_agente.py` (unchanged) accepts the starts a waiver admits, because it reads the same list of ready starts; the Wire task `deroga` goes from the AI Manager to the Coordinator (`_dialetto` 0.5.1). New card `deroga.md` and fixed rule 13: the Coordinator executes, records and goes on; it does not discuss the waiver nor take it to the person.
- **D33, lean process.** Waiting points that stop `passo.py` without a security or budget reason are removed: the gate closes with the Security Officer's output file (no event); the convergence criteria are fixed by `passo.py` from the plan; the POC outcome is read from the first line `ESITO:` of the analyst's output; the phases check (`controllo_fasi`) is dropped (the step order guarantees it); the choices at the end of Design and of a negative POC are registered by `passo.py` itself; the Discovery cap is no longer a decision when the project has `budget.tetto`; the Discovery iteration closes by itself, and the AI Manager reopens it, in hindsight, with a waiver `ripeti passo=3`. Still blocking: the security chosen, the spend cap, the choices reserved to the person (mode, mandate, Do) and the Guide's order. Core 11,268 to 8,213 characters; cards 64,544 to 54,727 (with the new `deroga.md`). Waiting returns of `passo.py` 13 to 12 (and the manual registrations of the ordinary path from 11 to 3).
- **Reviews to the minimum (D33).** Security Officer: at opening and at each change of mandate (no repetition per Wave or on unchanged scope). Security and privacy reviewers and K1 judge: once per iteration (Guide §8; kept distinct, see the report), the judge after the reviewers with their outcomes in `IN`. AI Reviewer: three fixed passages, R2 (which absorbs R1), R3 (sample) and R4; any other check on demand with a waiver. Domain reviewers in construction and the end-of-Wave check unchanged (independent review before closing a package, risk class at 100%, sample otherwise).
- **Absorbed from the review of CR-037.** First Discovery iteration with the members the Guide §8 asks for (the later ones are proportioned: `limiti.ruoli_iterazione`); orphan references to `gate_domande` and to the correction round removed (`STIMA` updated); `IN` beyond 2,400 characters goes in an index file `eiraman/evidenze/<wp>-ingressi-<role>-<round>.md`; «chiudi» on a negative POC means accepting the outcome (`poc.md`); `QUALIFICAZIONE.md` and `RIFERIMENTO.md` aligned.
- `vista_manager.py` 0.4.4 follows the new tasks.


## [0.18.0] - 2026-11-28
Bump: MINOR (0.17.5 to 0.18.0): procedure, tools and cards change. Change Request CR-037, decisions D29 and D30, after the analysis of the Discovery of bench pilot 7 (33 runs, 16.7 euros; 12% to exploration, 63% governance, 25% controls; three formal K1 rejections; two correction rounds that did not change the product, one of which lost a decision of the Manager; three times an agent lacked inputs). Human Manager: «Facciamo la modifica che suggerisci ma le domande vanno al manager AI. Trasformiamolo in un processo iterativo sia questo che tutti gli altri step di design. E' il manager AI nel caso a giudicare che servono integrazioni.» The Guide does not change. **Local candidate, not released.**

### Changed
- **Discovery and Design as iterations (D29).** `passo.py` 0.5.0 replaces the fixed sequence of the Discovery (plan, question round, divergence, collection, reformulation, packages, reviewers, judge) with iterations: one round of a few members, one synthesis of the Facilitator, one check (K1 judge and security and privacy reviewers, once, in parallel) and the decision of the AI Manager, `integra` or `chiudi` (`decisione_manager_ai punto=iterazione_scoperta`). `integra` opens another iteration with the previous synthesis and the decision in `IN`; `chiudi` leads to the final report and R1. The same for Design and planning (`iterazione_design`, one round of the Squad) and for a negative POC (`iterazione_poc`). The decision writes `eiraman/evidenze/decisione-<punto>-<n>.md` (reason, answers, law or words). The members of an iteration are proportioned by the tool to the size of the project (class 1 small: Business Analyst and UX designer), or by `limiti.ruoli_iterazione` in `stato.json`, which the AI Manager can change.
- **Group questions go to the AI Manager (D29).** They are in the synthesis; the AI Manager answers where it can and takes to the person only what it cannot assume. `gate_domande` and `punto=domande_gruppo` are dropped (the choice is the end of the iteration). Mandate: `approva` or `rivedi`.
- **Proportion of the checks (D30).** The K1 judge stays, once per iteration, on the **content** (every need covered, every decision tied to the Manager's words); traceability among members and the written agreement are notes. Security and privacy reviewers once per iteration on the synthesis. No automatic correction rounds: `GIRI_CORREZIONE` and the correction branch are removed; the judge's outcome is an input of the AI Manager's decision. The fixed criteria of the Discovery are the two content ones.
- **Complete inputs (D30).** `passo.py --ordine` compiles `IN` with every file the role needs in the iteration (request, criteria, plan, previous synthesis, contributions, the Manager's answers `manager/risposta-NN.md`, the AI Manager's decisions). `_dialetto` 0.5.0: `IN` up to 2400 characters (`valida_wire.py` 0.6.2); the other fields keep 800.
- `vista_manager.py` 0.4.3: the tree shows iterations. `scoperta.md` rewritten; `design.md`, `poc.md`, core, `RIFERIMENTO.md` (paragraph of precedence in §3 bis), `STATO.md`, `QUALIFICAZIONE.md` aligned; `revisore-ai.md` (R1).


## [0.17.5] - 2026-11-28
Bump: PATCH (0.17.4 to 0.17.5). CR-036. **Local candidate, not released.**

### Reverted
- The withdrawal of the context threshold from the Coordinator (entry «The context threshold leaves the Coordinator (D26)» of 0.17.3) is **reverted**. Human Manager, after pilot 7: «Rimuovi dalla change la modifica sulla soglia il Manager AI la sta gestendo bene». In pilot 7, with the previous kit, the AI Manager refused the restart and raised the threshold by itself to 250.000, estimating about one cent per turn. Back as in 0.17.2: `SOGLIA_CONTESTO` 150.000 in `passo.py` 0.4.4, changeable with `limiti.soglia_contesto` in `stato.json`; the message «Contesto lungo» to the Coordinator; the task `restart` (`controlla_messaggio.py` 0.3.2, core, cards, `AVVIO.md`, `STATO.md`, `WIRE.md`, `_dialetto` 0.4.3); `fine_turno.py` 0.4.4 measures `.contesto` again; case 16 and qualification case 8 of `manager-ai` 0.2.4.
- Kept from 0.17.3: the open choice for the group questions (`punto=domande_gruppo` with attachment), `agenti.contesto` in the state for agents (the AI Manager uses it to estimate), the View without «token».


## [0.17.4] - 2026-11-28
Bump: PATCH (0.17.3 to 0.17.4). CR-036, request of the Human Manager for the Manager View: «Nella vista del manager mantieni l'albero con i task ed i team». **Local candidate, not released.**

### Added
- `vista_manager.py` 0.4.2: under the text of the AI Manager the View shows the **project tree**, generated from the files (state, register, `ambiente.jsonl`) and not from the AI Manager's text: phases, then tasks in plain Italian with their state (done, in progress, to do), then the **team** of each task (readable role names, e.g. «Giudice indipendente», «UX designer»; status «ha lavorato», «al lavoro», «senza consegna», «previsto»). Style and click-to-open detail of the 0.3.x tree, light and dark. No Work Package or task codes. The spend of each task in the budget currency, when measured: `consumi.py` 0.2.2 reads the first `OUT:` path of each agent's order in the transcripts and `vista_manager.py` links it to the task. Models are not shown (the View forbids model names).


## [0.17.3] - 2026-11-28
Bump: PATCH (0.17.2 to 0.17.3). Change Request CR-036 after bench pilot 7 (`sportello-cr036a`). **Local candidate, not released.**

### Fixed
- **The context threshold leaves the Coordinator (D26).** At 157.000 tokens `passo.py` told the Coordinator to ask for a restart; it sent a `restart` Wire and waited, and `fine_turno` blocked it because `passo.py` still answered ESEGUI. The threshold is a cost decision, so it belongs to the AI Manager. `passo.py` 0.4.3 no longer prints «Contesto lungo» and drops `SOGLIA_CONTESTO`/`limiti.soglia_contesto`; `controlla_messaggio.py` 0.3.1 drops the task `restart` (`_dialetto` 0.4.2); `CONTROLLORE.md`, `AVVIO.md` and the cards no longer mention it. `fine_turno.py` 0.4.3 no longer measures `.contesto` and never blocks for the context; `consumi.py` 0.2.1 records the context of each session in the event `consumi`, and `passo.py` copies it in `stato.json` → `agenti.contesto` (like the spend). The AI Manager reads it and decides if and when to restart, with `consumi.py --stima`.
- **Group questions (D26).** The Coordinator wrote that choosing 5 of the 28 reconciled items «non spetta a me» and stopped without writing to anyone. `gate_domande` now points to an open choice: `passo.py --scelta … punto=domande_gruppo allegato=<file of the reconciled items>` and a `decision` Wire; the AI Manager chooses and takes the questions to the person, then closes with `decisione_manager_ai punto=domande_gruppo`; the Coordinator then writes `gate_domande`. `scoperta.md` aligned.
- Human Manager, after pilot 7: «Perchè parla ancora di Tokens?». The View of the AI Manager (`manager-ai` 0.2.2) no longer uses «token» or other technical measures.


## [0.17.2] - 2026-11-28
Bump: PATCH (0.17.1 to 0.17.2). Last check of CR-036 (`2aa518a`). **Local candidate, not released.**

### Fixed
- `passo.py` 0.4.2 (`scelte_aperte`): a `decisione_manager_ai` without `id` closes only the choices of the same point registered **before** it (after «rivedi» on the mandate the new choice stayed wrongly closed, with two blocks and a false stall). When one choice is open for the point, the command writes its `id` too.
- `fine_turno.py` 0.4.2: the block counter in `.fine_turno.json` is kept per `session_id` (with three Coordinators the third went to stall without having been blocked); the old single-counter file is discarded.


## [0.17.1] - 2026-11-28
Bump: PATCH (0.17.0 to 0.17.1). Independent review of CR-036 (`a1a4fbe`). **Local candidate, not released.**

### Fixed
- `passo.py` 0.4.1: `decisione_manager_ai` on mandate and Design accepts only `scelta=<approva|rivedi>`; «rivedi» (with `motivo=`) writes `eiraman/evidenze/decisione-<punto>-rivedi-<n>.md`, keeps the step on `mandato.md`/`design.md` and, for Design, gives the Squad's orders again with that file in `IN`. The Discovery cap is now an open choice decided by the AI Manager (`punto=tetto_scoperta`, `tetto=`): the security gate does not depend on it, the Discovery does. After a decision the tool writes the Wire `answer` for the waiting Coordinator.
- Spend cap at 100%: `passo.py` does not let the turn end until `--scelta punto=tetto` is registered (then ATTESA); registering it makes the environment write a Wire to the AI Manager (`fine_turno.scrivi_wire_ambiente`, task `cap`, as for a stall). `registra_agente.py` 0.4.1 refuses every start above the cap in all steps (it was only steps 2 to 4; the RS stall analysis stays allowed).
- `fine_turno.py` 0.4.1: `.sessione-coordinatore` holds one id per line (parallel Coordinators); a new session adds its id instead of replacing the previous one; `controlla_messaggio.py` follows. The cards say `>>`.
- `do.md`: the reminder at the first deadline and the exit of the package from the Wave at the second (Guide §5) are back: the Coordinator informs the AI Manager, who reminds the person.
- `primo-messaggio.md`, `RIFERIMENTO.md` §2 and §5: the Discovery cap is proposed as an open choice, not «fixed» by the Coordinator. `RIFERIMENTO.md` §5: «approvazioni del Manager umano» becomes «decisioni del Manager AI».

### Notes
- The words of the Human Manager for D26 (CR-036, 28/11/2026, after pilot 6): «Togliamo approvazioni e revisioni di costo dal compito del Coordinatore in tutte le fasi. Lo traccia nelle informazioni che manda al Manager AI che decide come comportarsi.» The same request, point 2 (D27): «Aumentiamo la competenza di contesto del manager AI nel momento in cui si verifica un problema deve avere accesso a tutte le informazioni e fare le stime. Doveva capire che la seconda sessione non doveva partire con un piccolo incremento ma stimarlo meglio.»


## [0.17.0] - 2026-11-28
Bump: MINOR (0.16.1 to 0.17.0): procedure, tools and cards change. Change Request CR-036: decisions D26 (approvals and cost reviews leave the Coordinator in every phase) and D27 (the AI Manager's context competence, in `governo/manager-ai` 0.2.0), and the corrections of bench pilot 6. The Guide does not change. **Local candidate, not released.**

### Changed (D26)
- **The Coordinator asks no approvals and reviews no costs, in any phase.** `CONTROLLORE.md` (rule 4, table, «Quando scrivi al Manager», «Messaggi al Manager AI»), `RIFERIMENTO.md` (precedence paragraph at the top, §2 point 2, §4, §5), `AVVIO.md`, `STATO.md`, `QUALIFICAZIONE.md` and the cards `primo-messaggio`, `scoperta`, `mandato`, `poc`, `design`, `do`, `promozione`, `sopra-livello`, `bloccante`, `informativa`, `consegna`, `costruzione`, `change-request`, `revisore-ai`, `rifiuto-modello`, `vista`: the reserved choices (Discovery cap, mandate, Design and planning, Do, judge model without a free model, promotions, level, above-level, spend cap) are no longer asked for approval. The Coordinator records the measured spend, the estimates and the **open choices** with alternatives and effect, sends a `decision` message and goes on with the work that does not depend on them. D17 (the Coordinator raises a role's level by itself) is removed: the AI Manager decides.
- `passo.py` 0.4.0: new `--scelta` (event `scelta_aperta`: text, alternatives, estimate, dependent package, spend measured at the time); the checkpoints that waited for an approval wait for a **decision of the AI Manager**, closed by `--evento decisione_manager_ai` (`punto`, `scelta`, `legge` or `parole`), refused unless the session is in `.sessione-manager-ai`; the Coordinator can no longer write `mandato_approvato`, `approvazione_design`, `decisione_scoperta`, `modello_giudice`, `poc_decisione` (still read in projects already open). `tetto_scoperta` is written by the Coordinator with `stima`. New answer «ATTESA decisione del Manager AI»; a package suspended by an open choice does not stop the others. The 100% spend block stays, and is reported to the AI Manager. `stato.json` key `agenti` gains `stime`, `scelte_aperte`, `scelte_decise` and `spesa.per_agente`, `contesto`, `soglia_contesto`.
- `controlla_messaggio.py` 0.3.0: tasks `mandate`, `design` and `do` are replaced by `decision`.

### Changed (pilot 6)
- `passo.py`: context threshold 150.000 tokens (was 90.000; the base context of the environment is about 74.000), indicative, changeable with `limiti.soglia_contesto` in `stato.json`.
- `fine_turno.py` 0.4.0: after a restart a new session whose first message says «sei il Coordinatore AI» replaces the old one in `.sessione-coordinatore`; `passo.py --sessione` refuses the AI Manager's id; the new Coordinator rewrites the file as its first command (`apertura.md`), no AI Manager needed.
- `consegna.py` 0.3.0: `manager` compares the fingerprint of the last message and creates no duplicate when called again on the same draft.
- `consumi.py` 0.2.0: Haiku 5.5 band above 100.000 tokens of request (0.50 in, 2.50 out per million; cache proportional), applied per turn; Fable 5.2 added (8, 40, 0.20, 10); new `--stima [--turni N]` (D27): context, cost per turn, price list with the band, expected cost of N more turns, per session and agent.


## [0.16.1] - 2026-11-28
Bump: PATCH (0.16.0 to 0.16.1). Independent review of CR-035. **Local candidate, not released.**

### Fixed
- **Blocking 1.** `passo.py` 0.3.1 `--sessione-manager` always writes both ids of the session, `CLAUDE_CODE_SESSION_ID` (the UUID of the hook, read by `permessi.py`) and `CLAUDE_CODE_HOST_SESSION_ID` (the `local_…` id, the `to` of `SendMessage`, read by `controlla_messaggio.py`), plus the arguments. `fine_turno.py` 0.3.1 never takes for the Coordinator a session whose id is in `.sessione-manager-ai`, nor one whose first message says «sei il Manager AI», so the AI Manager running `passo.py --risposta` no longer writes its id to `.sessione-coordinatore`. `AVVIO.md` and the start prompt (kit `LEGGIMI.md`) say so; a new Manager AI session after a resume needs the file removed by the Human Manager.
- `vista_manager.py` 0.4.1 again generates the project documents page (`documenti.html`, `doc/`) from the files, not from the AI Manager's text: mandate, original risk profile (`profilo-di-rischio.md`, unchanged), Security Report in the informative mode, architecture, plan, decisions, risks, cycle reviews (Guide §9, §14). `RIFERIMENTO.md` §5 bis and `STATO.md` aligned.
- `schede/apertura.md`: the sentence on `ambiente.jsonl` is last and says «solo per questo file». `schede/revisore-ai.md`: no longer cites «STALLO: avvia il Revisore AI».
- `permessi.py` 0.1.1: a `>` inside quotes is not a redirection; `cd <dir> && …` is followed; `python`/`perl`/`ruby`/`node` that name a protected path and write are refused; `eiraman/.sessione-manager-ai` is protected once written (only an id already in it can rewrite it).

## [0.16.0] - 2026-11-28
Bump: MINOR (0.15.3 to 0.16.0): procedure, tools and cards change (VERSIONING.md, section 2.2). Change Request CR-035: proposal «Il Manager AI e il comportamento duale di Eiraman» of 28/11/2026 (sections 5, 7, 8, 9) and the corrections of bench pilot 5 (`CR-033-PILOTI-A1.md`). The Guide does not change. **Local candidate, not released.**

### Changed (proposal, section 7)
- `CONTROLLORE.md` (row 5, proposal section 7): the main session is the AI Manager (`governo/manager-ai`), who is the Coordinator's boss: the fixed rules hold «salvo istruzione scritta del Manager AI, che cita la legge applicata». Rule 12 is dropped (the level stays `haiku` `low` in the header; the AI Manager may restart the Coordinator at another level; the stall analysis is no longer a mandatory step: the AI Manager does it and may ask the AI Reviewer). «Interprete» becomes «Manager AI» in `CONTROLLORE.md`, `RIFERIMENTO.md` 0.16.0, `QUALIFICAZIONE.md`, the cards and the tools that count roles or senders. `RIFERIMENTO.md` §5 bis is rewritten: the Manager View is the AI Manager's.
- `AVVIO.md`: the main session is the AI Manager on `claude-fable-5-2` at effort `medium` (proposal 11.3), `opus` 5.5 with zero data retention (11.4); the start message carries «Lavori nella cartella del progetto e nelle copie locali del framework» and the creation of `eiraman/.sessione-manager-ai` (8.2); the AI Manager starts the Coordinators, one or more, without asking (8.2).
- `vista_manager.py` 0.4.0 (section 5): no longer generates the page from the register. It paginates `eiraman/vista/manager.md`, written by the AI Manager, into `eiraman/vista/index.html` with the same style (light and dark) and nothing added. The hook `registra_agente.py`, `fine_turno.py`, `consegna.py` and `passo.py` no longer call it.
- `STATO.md`, `schede/vista.md`, `schede/apertura.md`, `schede/primo-messaggio.md`: `stato.json` is the state for agents (section 5.1). New `limiti.domande_per_messaggio`. `passo.py` 0.3.0 `aggiorna_stato_agenti`, called by `fine_turno.py` at every end of turn, writes the key `agenti` (output file of each package and whether it exists, last `passo.py` answer, stalls, open and deferred questions with their message, starts refused by the hook with the reason, measured spend); `registra_agente.py` 0.4.0 records `avvio_respinto` in `ambiente.jsonl`.
- `claude-settings.json` (section 7, row `passo.py`): the denials on `tools/`, `role-profiles/`, `controllore/` and `CONTROLLORE.md` are removed (kept: `allegati/`, `.claude/`, `eiraman/ambiente.jsonl`). New `PreToolUse` hook on `Edit|Write|NotebookEdit|Bash`, `tools/permessi.py` 0.1.0: it blocks writes to `tools/`, `role-profiles/`, `controllore/`, `schede/`, `CONTROLLORE.md`, `RIFERIMENTO.md` and `STATO.md` unless the session is the AI Manager's (`eiraman/.sessione-manager-ai`, written by `passo.py --sessione-manager`); with the file missing nobody can write there. For Bash a prudent check: redirections, `tee`, `rm`, `mv`, `sed -i`, `truncate`, and `cp`/`install`/`ln`/`rsync` to those paths. `schede/`, `RIFERIMENTO.md` and `STATO.md` are protected too because the kit copies them next to `CONTROLLORE.md`.
- Wire: sender `manager-ai` (`interprete` alias); copies in `eiraman/wire/` are named `…-coordinator-to-manager-ai.md` and `…-manager-ai-to-coordinator.md`; the stall notice goes to `@manager-ai`. The folder `eiraman/interprete/` keeps its name (the AI Manager's register).
- `fine_turno.py` 0.3.0: no longer blocks a further time to start the AI Reviewer after a stall; it writes the stall event, the Wire notice and the stall report and lets the turn end. `consumi.py`: the main session label is «Manager AI».

### Added (bench pilot 5)
- **Point 1 · deferred questions.** `passo.py --risposta <id> esito=rinviata [<file>]`: a question the Human Manager rejected or deferred («rifatemele dopo», D-006 of the pilot) is no longer open, so it gives no ATTESA; `passo.py` lists it as something to put in the next message, and `--domanda "<testo>" <file> --riproposta <id>` (or the same text) closes it as «riproposta».
- **Point 2.** `consegna.py` 0.2.0, `manager`: rejects a message with more questions than the limit (5, `stato.json` `limiti.domande_per_messaggio`); it counts `?` outside quotations and code.
- **Point 3.** The restart threshold drops from 150.000 to 90.000 tokens (`passo.py`: Haiku 5.5 costs five times as much above 100.000 tokens). `CONTROLLORE.md` and `AVVIO.md`: the AI Manager performs restarts and new starts in the turn opened by a message of the Human Manager; when it cannot, it asks the Human Manager for the one gesture needed. The Coordinator loads less: no Guide, one card at a time, a shorter core (9.269 to 9.182 characters) and state format (`STATO.md` 9.189 to 4.484); cards 63.546 to 61.880 characters in total.
- **Point 4.** `controlla_messaggio.py` 0.2.0: applies only to messages of the Coordinator's session (in pilot 5 it rejected a message of the Interpreter to the parent session); checks that the recipient (`to` in the `SendMessage` input) is one of the identifiers in `eiraman/.sessione-manager-ai` (in pilot 5 a Coordinator wrote to the bench session); with the file missing the message is rejected.
- **Point 5.** `fine_turno.py` 0.3.0: does not block the turn when the Coordinator really waits (a question carried to the Manager with `--domanda`, or an agent in progress); blocks it when a deferred question is left to repropose and nothing else is awaited. The session of the AI Manager is never taken for the Coordinator.

## [0.15.3] - 2026-11-28
### Fixed
- `schede/apertura.md`: the opening no longer lists `ambiente.jsonl` among the files to create, and says not to create or touch it; one command per file, and a denied command does not stop the others. In bench pilot 5 the AI Coordinator joined the creation of `eiraman/` with a `touch` of `ambiente.jsonl`, the environment denied the whole command and the Coordinator stopped at step 0.

## [0.15.2] - 2026-11-27
### Fixed
- `tools/consegna.py` 0.1.2: the cues that attribute a quotation to the Human Manager match whole words only, so a proposed answer («Può rispondere con «1»») is no longer taken for a Manager quotation (independent review of `ae01e13`, finding 2).
- `schede/scoperta.md`: restored the sentence «Ogni avvio della correzione riceve in `IN` il file dell'esito del giudice», removed in 0.15.0 without an entry; the tool already behaves so.
### Notes
- A project started with 0.14.x cannot be resumed with 0.15.x: output files have new names (one entry, one output file, B8) and `passo.py` would restart the Discovery. Start a new project.
- `SCADENZA_AGENTE` (900 s in `passo.py`) is a fallback only: the reliable signal is `background_tasks` in the Stop event.

## [0.15.1] - 2026-11-27

Bump: PATCH (0.15.0 to 0.15.1). Independent review (Opus) of 4cb1c4a, all findings applied. **Local candidate, not released.** Tools: `passo.py` 0.2.1, `registra_agente.py` 0.3.1, `fine_turno.py` 0.2.1, `vista_manager.py` 0.3.1, `consegna.py` 0.1.1, `consumi.py` 0.1.1.

### Fixed
- **Blocking 1** `fine_turno.py`: the fallback no longer recognises the Interpreter (its start message names `tools/passo.py`): the Coordinator is recognised only by a `Bash` call that runs `passo.py`, or by the first user message; at the first recognition the hook writes `eiraman/.sessione-coordinatore` with the `session_id` of the event.
- **2** `consegna.py manager`: only quotations attributed to the Manager ("ha scritto", "ha detto", "sue parole", "sua risposta" and similar) must appear in his answers; the others (proposed answer formulas) give a warning and do not block. New `consegna.py stallo` for the stall message of the Interpreter (`Q: state…`).
- **3** `passo.py`: the exact command `--evento decisione_scoperta scelta=<approva|rilancia>` is printed and any other key is refused; "rilancia" reopens the Discovery with a new package (`WP-S-0n`) and a new plan of the Facilitator (checkpoints of the Discovery restart after the last relaunch; R1 report per round `R1-0n.md`); after an approved non-convergent Discovery the final report and the engagement sheet are not skipped.
- **4** `registra_agente.py`: `REF: retry` skips only the sequence check, not the check of the judge's model.
- **5** Silent agent: an agent with no output file is "in course" for 15 minutes at most (`SCADENZA_AGENTE`) and, when the Stop event shows no background task (`background_tasks` empty), no longer at all; `passo.py` proposes the retry (`REF: retry <id>` in the order) and prints the failed agents; `fine_turno.py` blocks the turn and writes the environment Wire to the Interpreter (event `agente_senza_uscita`).
- **6** An output file counts as delivered only if written after the start of the run (the Security Officer output `security-report.md` exists since the opening).
- **7** `passo.py` and the Manager View read runs from `registro.jsonl` (`tipo: run`, `fonte: ambiente`) when `ambiente.jsonl` has none.
- **8** `RIFERIMENTO.md`, `ordine.md`, `apertura.md`, `promozione.md`: who records outcome and cost now (the run file by the hook, the output file, `consumi.py`), and the governance/production share is computed from the family of the profile; requests nobody can satisfy are removed.
- **9** Manager View 0.3.1: phase and project name always filled (from `passo.py` and the folder); "Decise" also reads mode, mandate, design, judge model and Discovery decision; legacy bad news strings closed by the matching event (`LEGACY_CHIUSURE`); `mode_of` reads `modalita_classificazione`; the hook opens `WP-R<n>` with its phase; spend labels "Interprete" and "Coordinatore AI" (`consumi.py` labels the main sessions); mandatory checks passed over the total per phase (`QUALIFICAZIONE.md` 35); `--version`.
- **10** Rule 8 of the review (the Manager: analysis of a stall by the AI Reviewer) **applied**: `fine_turno.py` writes `eiraman/revisore/STALLO-<step>-<n>.md` and blocks once more with the single action; `passo.py` adds the event `RS` (task T12), prints "STALLO: avvia il Revisore AI" until `RS-<step>…` exists; the hook always admits that start; core rule 12 and the card `revisore-ai.md` ("Stallo"); AI Reviewer 0.8.0 (task T12, case 20), Interpreter 0.4.1. Of the three triggers only the first is built (the `stallo` event, two end-of-turn blocks); "ESEGUI with no change in the register for two turns" and "same start rejected three times" are **not** built: they need a turn counter and a rejection counter that do not exist yet; to be added if the pilots show those stalls.
- Notes: capitals in `scoperta.md` and the Interpreter profile; `passo.py` says `--domanda`; `--evento` and the other writing commands give a readable error when `eiraman/` is missing; a package without `id` no longer makes every start fail; `apertura.md` records the project decision D-… on the shape of the View (Guide section 9).

## [0.15.0] - 2026-11-27

Bump: MINOR (0.14.0 to 0.15.0): procedure, tools and cards change (VERSIONING.md, section 2.2). Review after bench pilot 4 (CR-033, REVIEW-PILOTA4-FABLE: findings B1 to B9 and C1 to C6, with the decisions of the Human Manager of 27/11 that prevail over the proposals). **Local candidate, not released.**

### Changed
- **B1** `tools/passo.py` 0.2.0, `CONTROLLORE.md`: an open question no longer stops the turn when independent work is ready ("ATTESA" only if no start is ready and no agent is running). A question stops the turn only if it was registered with `passo.py --domanda "<text>" <message file>` at the current step and the message file exists; `--risposta` closes it. Core, "Quando scrivi al Manager": "A question you did not send is not registered".
- **B2** (decision: **two rounds** of correction, then the Manager, threshold `giudizi >= 3`) `passo.py`, `schede/scoperta.md`: after a negative judge outcome `passo.py` computes one correction round at a time (Facilitator fixes the package, security and privacy reviewers, Facilitator packages for the judge, judge again), twice; after the third negative outcome the outcome goes to the Manager as is. Every order gets the judge outcome in `IN`. The `-fix` suffix of the review's draft is not used: one entry, one output file (B8).
- **B3** `tools/registra_agente.py` 0.3.0, `passo.py`, `claude-settings.json`: `PostToolUse` is removed (the Agent tool returns at once, the event fires at start). The start record carries `out`; an agent is "in course" while its output file is missing. New `tools/consumi.py` 0.1.0 reads the session transcripts, sums tokens per session and per agent (role from the Wire header), applies the price list, writes the `consumi` event and `budget.speso`; `fine_turno.py` runs it at every end of turn. `passo.py` prints the 80% and 100% of the cap on the first lines and at 100% proposes no start.
- **B4 (version of the decision of 27/11)** The Coordinator **never goes up a level** (`haiku` `low`): `CONTROLLORE.md` rule 12, `schede/promozione.md`, `AVVIO.md`, `RIFERIMENTO.md` no longer mention the rise; the Interpreter writes the stall to the Manager (profile 0.4.0, §1 ter). The AI Reviewer **stays after the judge, at step 4**; when the correction rounds are used up `passo.py` proposes R1 before the message to the Manager. Manager View bad news: "Scoperta chiusa o portata al Manager senza la verifica del Revisore AI". Not applied: moving R1 before the judge (point 2).
- **B5** `tools/fine_turno.py` 0.2.0: the Coordinator session is recognised from `eiraman/.sessione-coordinatore` (written with `passo.py --sessione`), with the earlier recognition as fallback (plus a call to `tools/passo.py` in the transcript). On a stall it also writes a Wire message from the environment to the Interpreter (`eiraman/wire/NNNN-ambiente-to-interprete.md`, sender `ambiente` added to `_dialetto/wire.json` 0.3.1); `passo.py` prints "Stalli su questo passo: N" (without the sentence on the rise, by decision).
- **B6** `passo.py`, `registra_agente.py`, `schede/scoperta.md`: the model of the K1 judge is computed (first model of haiku, sonnet, opus that no member used); the hook rejects a used model; a Do only if no model is free (event `modello_giudice`).
- **B7** `passo.py --ordine giudice-k1` fills `IN` (package, reviewers outcomes, criteria, `<wp>-motori.md` written from the register) and exits with an error naming a missing file; the hook rejects an order that is not among the ready ones at steps 2 to 4 (exception `REF: retry <id>`; decision "ok" of the Manager); "Ruoli obbligatori non ancora avviati" is printed only when nothing is ready. The R1 report is not in the judge `IN` (R1 comes after the judge).
- **B8** `passo.py`: every entry of the Discovery plan has its own output file `<wp>-<role>-<task>-<round>.md` and is done when the file exists and is not empty (no counting by role); `--giro` selects the entry.
- **B9** `passo.py --criteri`: after the plan, `criteri_convergenza` is a checkpoint; the command copies the criteria section, adds the three fixed criteria of the kit, writes the file and the event with its fingerprint, and refuses a second confirmation; later orders carry the file in `IN`.
- **C1, C5** New `tools/controlla_messaggio.py` 0.1.0 (hook `PreToolUse` on `SendMessage`): messages of the Coordinator must be valid Wire with a task from the closed list; messages of the Interpreter need a `NEXT` that starts with `record` or `do not record`. Core, "Messaggi all'Interprete": content goes in the fields. The list also has `restart` (not in the review, needed by C4).
- **C2 (points 1 and 2 only; point 3 not applied by decision)** New `tools/consegna.py` 0.1.0: one command per Interpreter event.
- **C3** see Interpreter 0.4.0 and C1.
- **C4** `AVVIO.md`: the start message no longer asks to read the Guide; `passo.py` prints "Contesto lungo" above 150,000 tokens (measured by `fine_turno.py` in `eiraman/.contesto`).
- **C5** `passo.py`: the Discovery package is never the gate package (fallback `WP-S-01`; the hook opens it as "Scoperta"); `MUST` carries the classification mode; `OUT` adds the profile's `scritture_consentite`.
- **C6** The hook writes runs, stalls and consumption in `eiraman/ambiente.jsonl` (denied to `Edit` and `Write` in `claude-settings.json`); checkpoints go through `passo.py --evento <name>` (closed list, `fonte: coordinatore`). A shell can still bypass it: the AI Reviewer compares line counts with the agents' transcripts.
- **Manager View** (request of the Human Manager, after the review) `tools/vista_manager.py` 0.3.0: regenerated at every end of turn, by `consegna.py` and by every writing command of `passo.py` (the "Aggiornato" time is the generation time); bad news computed from the register (negative judge outcome, stall, spend, AI Reviewer missing) and manual ones with `chiusa_da`; decisions of the Manager read from `approvazione_do` and `risposta_manager`; no Work Package (no tree, no package table, no column): phases with deliverables and technical, acceptance and publication states, "non ancora deciso" for empty fields; level, class and cycle written explicitly; one table of roles (readable name, effort from the level map, tasks and runs from the register); "where we are" from `passo.py`; measured spend with the bar. `schede/vista.md`, `STATO.md` updated.
- Core `CONTROLLORE.md` 0.15.0: closed list of message tasks, `--evento` and `--domanda`; steps 3 and 4 of the table.
- `schede/apertura.md`, `ordine.md`, `scoperta.md`, `revisore-ai.md`, `vista.md`, `promozione.md`, `RIFERIMENTO.md`, `QUALIFICAZIONE.md`, `STATO.md`: aligned.

### Not applied (decisions of the Human Manager of 27/11)
C2 point 3 (new Interpreter session at every phase); C7 (bench with the Coordinator started from the command line, answer "no"; the limit stays declared in the pilot report); B4 point 2 (R1 before the judge).

### Not verified
Event names of the hooks on the Claude Code version in use (`SendMessage` matcher, the format of its `tool_input`, `session_id` in the `Stop` event); the environment variable with the session id read by `passo.py --sessione`.


## [0.14.0] - 2026-11-27

*Sixth amendment (bench pilot 4):* `tools/fine_turno.py` 0.1.2 recognises the Coordinator also when the first message of the session opens with the app's linked-sessions note; 0.1.1 skipped that message and the Stop hook never fired.

*Fifth amendment before release (27/11, independent review of the profiles, "review Fable", REVIEW-PROFILI-FABLE; the Human Manager decided: "Rileggi il file aggiornato ed esegui tutte le modifiche", so the recommendations of its section 5 apply). The profile of 130,000 characters did not fit one read and sat entirely in context (findings B1, B7, B8, C1, C3, C4, C7, C8, C9, C10, C11 and the notes of section 3 that touch these files). Same version 0.14.0, still a local candidate. Three levels replace the single file:*

- **New files.** `CONTROLLORE.md` is now the **core** (about 7,900 characters, always in context): fixed rules, a ten-step procedure with a checkpoint per step, "A ogni turno" (run `tools/passo.py`, read the card, finish the turn only in three cases), "Quando scrivi al Manager" (closed list of seven items, one message per item, no confirmations), "Messaggi all'Interprete". `schede/` holds 21 cards of at most 6,000 characters each: `apertura`, `primo-messaggio`, `gate`, `informativa`, `bloccante`, `sopra-livello`, `scoperta`, `revisore-ai`, `mandato`, `poc`, `design`, `costruzione`, `contesto`, `ordine`, `revisione`, `promozione`, `rifiuto-modello`, `change-request`, `do`, `consegna`, `vista`. `RIFERIMENTO.md` keeps the full current text, sections 1 to 7, with the historical numbering that cards and qualification cite; the cards are operational digests, not extracts: no part of the reference was cut except the duplicates listed below. `QUALIFICAZIONE.md` holds the former sections 8 (qualification) and 9 (context audit), word for word apart from CX-18 and CX-24.
- **Where each old section went** (old section -> new file; the full text stays in `RIFERIMENTO.md` in every case):

| Old section | New place |
|---|---|
| Header, 1 (identity), rules of 7 (limits) | core, "Regole fisse"; full text in `RIFERIMENTO.md` |
| 1 bis (hard blinding) | `apertura.md`, `contesto.md` |
| 2 points 0, 1, 5, 6 (sessions, state, resume, View) | `apertura.md` |
| 2 point 2 (first message, mode, cap) | `primo-messaggio.md` |
| 2 point 3 (gate), common part | `gate.md` |
| 2 point 3, informative mode | `informativa.md` |
| 2 point 3, blocking mode | `bloccante.md` |
| 2 ter (above the qualified level) | `sopra-livello.md` |
| 2 point 4 (mandate), 3 bis "Scheda di ingaggio" | `mandato.md` |
| 2 point 7 and "Ordine obbligato" step 5 | core table, `revisore-ai.md` |
| 2 "Ordine obbligato", POC | core table, `poc.md` |
| 2 "Controllo delle fasi", 3 "Wave", "Delega", "Chiusura", K1-K9 | `costruzione.md`, `revisione.md` |
| 2 "Nessuna riduzione" | core rule 5, `poc.md`, `change-request.md` |
| 2 bis (Change Request) | `change-request.md` |
| 3 Design and planning as a Work Package | `design.md` |
| 3 "Comunicazione" (start of an agent, Wire) | `ordine.md`, core "Messaggi all'Interprete" |
| 3 context, RACI, blinding, new agent, abstract | `contesto.md` |
| 3 "Seniority Digitale", "Retrospettiva" | `promozione.md` |
| 3 "Azione rifiutata da un modello" | `rifiuto-modello.md`, core rule 10 |
| 3 bis (Discovery group) | `scoperta.md` |
| 3 ter (Revisore AI) | `revisore-ai.md` |
| 3 quater (versions) | `consegna.md` |
| 4 (escalation and decisions) | `do.md` |
| 5 (what you deliver) | `consegna.md`, `vista.md` |
| 5 bis (Manager View) | `vista.md` |
| 6 (project register) | `apertura.md` |
| 8, 9 | `QUALIFICAZIONE.md` |

- **Text removed as duplicate (all in `RIFERIMENTO.md` / `QUALIFICAZIONE.md`).** The rule "Revisore AI and Security Officer on a different model" was written five times (3 "Delega", 3 "Hard blinding", 3 ter, CX-18, CX-24): it now stands once, in 3 "Delega", as an obligation of the profile (stricter than the Guide, which recommends it for the Security Officer: note N7); CX-18 and CX-24 point to it. "Il silenzio non approva" (four times) stays in 4 and in the core. The local engine (about 900 words in six places) is cut to one paragraph in 3 "Seniority Digitale" and the line "oggi non lo usi" in the core; removed: the long informative-mode paragraph on the Do before the mandate and the procedure of the first-message check "con il ripiego dichiarato" (the form check now belongs to the Interpreter). Step 5 "Revisore AI avviato" of the "Ordine obbligato" is replaced by the four-event rule; the number 5 is kept unused so that "tappe da 2 a 7" still resolves.
- **Decisions of the Human Manager applied.** B1 core/cards/reference/qualification split. B7 first message: three items, closed list of questions, cap proposed by the Coordinator, no second round, Manager View adaptation is a notice not a question. B8 Revisore AI started by the Coordinator with a fixed order (`tools/passo.py --ordine`), Sonnet medium (SD3), at four events (R1 end of Discovery, R2 first construction package, R3 every Wave closure with a sample of 10%, R4 cycle review), reports read by the Interpreter without filter (decision 4). C1 form checks (400 words, method words, risk-profile comparison) move to the Interpreter; fallback "work without Interpreter" replaced by "ask to open the Interpreter session". C3 judge K1 stays as it is: a Do at every project when no model differs from all members; stated plainly in `scoperta.md` and `do.md`. C4 minimum Discovery of eight roles, every member started by the Coordinator, `passo.py` lists the starts; cost measured in the next pilot. C7 separate informative card. C8 and "1 ter": Coordinator at haiku low; after two stalls one step (haiku medium, then high), executed by the Interpreter. C9 `AVVIO.md`: Interpreter in the main session, start message without the full Guide, resume as "Riprendi come Interprete Eiraman", `.claude/settings.json` and tools listed, View opened by the Interpreter, real data outside the project folder (decision 9). C10 dates from `date -u` (core rule 7, `STATO.md`). C11 E4 classifier: closed list counted by the tool plus a sample by the Revisore AI. N5, N6, N7 applied (Wire numbering from `passo.py`, "never zero", CX-24 obligation). Tool names (`tools/passo.py`, `fine_turno.py`, `registra_agente.py`) are those of the review; the tools are written elsewhere. Wire language (decision 6): English telegraphic instructions, Manager quotations in the original language.

*Fourth amendment before release (27/11, bench pilot 3: Discovery run by the Facilitator alone):* §3 bis «Chi avvia i membri»: an agent cannot start agents, so the AI Coordinator starts every member of the Discovery group itself, each with its own Wire work order; the Facilitator runs the rounds through files. `tools/vista_manager.py` shows as automatic bad news a Discovery package in progress or done with fewer than five members in its squad.

*Third amendment before release (27/11, decision of the Human Manager after bench pilot 3: packages and runs missing from the Manager View):* new `tools/registra_agente.py` 0.1.0, a Claude Code PreToolUse hook on Agent and Task (`claude-settings.json`, shipped in the kit as `.claude/settings.json`): it refuses a work order not in Eiraman Wire, records the run in `registro.jsonl` (`tipo: run`, source «ambiente»), updates the Work Package and the active roles in `stato.json` and regenerates the Manager View. `tools/vista_manager.py` counts runs recorded as `tipo` or `evento` «run» and shows, as automatic bad news, agent work without recorded runs. §3 «Avvio di un agente: il controllo dell'ambiente»; `AVVIO.md` mentions the hook.

*Second amendment before release (27/11, decision of the Human Manager after bench pilot 2):* the AI Coordinator works in a session started by the Interpreter; §2 step 0 «Due sessioni» replaces «Istanzia l'Interprete»; §3 «Comunicazione» routes every exchange with the Human Manager through the Interpreter and asks to run at once the steps that need no Manager (for example the Security Officer gate in the informative mode); `AVVIO.md` starts the Interpreter session and no longer links `CONTROLLORE.md` as permanent instructions.


*Amended before release, after the first bench pilot of the candidate (27/11):* §2 step 0 instantiates the Interpreter before the first message to the Human Manager; §3 «Comunicazione» states the channel (chat or the file the assignment names, also when relayed by the session that started the Coordinator), the outgoing and incoming round through the Interpreter, and no choice by default (silence is not consent, Guide §5); `AVVIO.md` says the same and loses a duplicated parenthesis.

**Local candidate, not published.** Change Request CR-033 of the method project, decisions approved by the human Manager. Method: The Eiraman Guide 1.0.0-rc.7 (candidate, RFC 0007); seniority map 0.3.0; Eiraman Wire 0.3.0.

Bump: MINOR, marked **breaking** (profile at 0.y.z). The profile stays **draft, not qualified**.

### Changed
- Second review: `AVVIO.md` defines the message with which the Interpreter starts the AI Coordinator (the only one with «Da ora sei il Coordinatore AI Eiraman di questo progetto», recognised by `fine_turno.py`), no longer cites `attiva_profilo.py` and `.claude/agents/` as kit files, and states the protected folders and `allegati/`; `schede/`, `RIFERIMENTO.md` and `QUALIFICAZIONE.md` sit in the kit root; `STATO.md` documents `tipo: coordinamento` and the environment runs, and drops the example date; `schede/do.md` and `informativa.md` point to `RIFERIMENTO.md` for the rules they summarise; `tools/registra_agente.py` docstring lists both senders.
- `CONTROLLORE.md`, §3 "Seniority Digitale": rewritten as a routing procedure. The AI Coordinator works at SD1 (haiku, low). Every run is activated at the level of the role (`seniority.ruolo`), never at the highest level of the squad. A task outside the catalogue runs at the level of the role. The reviewer works one level above (`rivisto_da`). The oracle runs first, then sampled review with passing rules; the risk class is always reviewed at 100% on a different model. Promotion is rare: the reviewer records the cause (I, A, R, P, C) and the order of action follows it. Cap on promotions and error-cost threshold come from the mandate (indicative 5%; 50% of tokens over 3 runs). Above the threshold, and if the cause is not I, the AI Coordinator may raise the role level alone and informs the Manager in the Manager's View. No time indicator.
- `CONTROLLORE.md`, §3 "Comunicazione" (new): the AI Coordinator no longer speaks to the human Manager directly; everything goes through the Interpreter, who quotes verbatim. Messages between agents follow Eiraman Wire and pass the format check. Short context rule for every agent.
- `CONTROLLORE.md`, §1, §2, §3 (Delega, Retrospettiva), §3 ter, §5, §8, §9 (CX-18): Revisore AI and Security Officer run on a model different from the Coordinator (with the Coordinator on Haiku: Sonnet, SD3); references to the new rules; version and method lines.
- `AVVIO.md`, `STATO.md`: method line and independence note updated.

### Removed
- The fallback level of SD3 (SD4 for architecture, security and hard-to-undo effects) for tasks outside the catalogue.
- The rule that an agent enters the squad at the highest level among its tasks.
- The rule that an out-of-catalogue task is promoted at its first capability failure.
- The rule that the reviewer works "at least" at the level of the executor.
- "Where available" on the different model of the Security Officer and the Revisore AI.

## [0.13.0] - 2026-11-27

Scope: Change Request CR-030 of the method project, Work Package WP-30B. The profile's normative base becomes
The Eiraman Guide 1.0.0-rc.6 alone, instead of the Italian specification 0.3 plus four blocks of Guide deltas.

Bump: MINOR, marked **breaking** (profile at 0.y.z; VERSIONING.md 2.2 and 2.6). The precedence rule is
reversed: the specification 0.3 (`framework/Eiraman.md`) no longer prevails over the profile and is no longer
read; `guide/EIRAMAN-GUIDE.md` does. A rule that only the specification 0.3 set, and that neither the Guide nor
this profile carries, is no longer required. No operative rule of the profile is removed: each rule of the four
delta blocks and each rule cited to the specification is kept, mapped to the Guide or kept as a profile rule.
The profile stays **draft, not qualified**; no qualification case is added or removed.

### Changed

- `CONTROLLORE.md`, header: "Metodo: The Eiraman Guide 1.0.0-rc.6" (was "Specifica Eiraman 0.3 e The Eiraman
  Guide 1.0.0-rc.5").
- `CONTROLLORE.md` §1: the AI Coordinator applies The Eiraman Guide 1.0.0-rc.6 (canonical English text; curated
  Italian translation 1.0.0-rc.6+it.1); `guide/EIRAMAN-GUIDE.md` in the working folder, when present, prevails
  over the profile in a conflict. **Breaking** (was: the specification 0.3 in `framework/Eiraman.md` prevailed,
  except for the Guide rules listed in §1).
- `CONTROLLORE.md` §1: the four delta blocks (Guide 1.0.0-rc.2 to rc.5, "on these points this profile prevails
  over the specification 0.3") become one list of Guide rules grouped by RFC (0001, 0003, 0004, 0005), each with
  its Guide paragraph and the profile section that applies it. Every item is kept.
- `CONTROLLORE.md`: every reference to the specification 0.3 ("spec §N") is remapped to the Guide paragraph that
  carries the rule (§4, §5, §6, §7, §7.1, §8, §8.1, §9, §11, §12, §13, §14.2, §15). Where the Guide leaves a value
  to the mandate, the profile names the Guidance of the Extended Framework (`guidance/VALUES.md`, fallback SD3)
  or states its own indicative value (one page per decision record). The rule on the project that maintains the
  method, and the list of what the High Level Architectural View leaves out, are stated as profile rules.
- `CONTROLLORE.md`: "Guida 1.0.0-rc.5, §N" is written "Guida §N", since the Guide 1.0.0-rc.6 is the base.
- `CONTROLLORE.md` §7: the hostile-input rule cites Guide §11, "Hostile-input test" (was "P4", a label with no
  source in the Guide or the specification 0.3).
- `CONTROLLORE.md` §1 bis, §3 and §8: the local engine is referred to `_seniority/MOTORE-LOCALE.md` and to the
  Guide (§7 "Hard blinding", §11 "Data classes per provider", §14 "Local engines in the informative mode"), with
  its state "da qualificare" on all three tasks of the AI Coordinator. In §3, listing the local engine in the
  mandate's table of data classes per provider is stated as a registry convention (rules 4 and 9 of
  `MOTORE-LOCALE.md`), not as a Guide rule. Tasks and fallbacks are unchanged.
- `CONTROLLORE.md` §8, table "Modelli abilitati": the local engine row now also requires qualification on the
  task, states that the engine is "da qualificare" on every task, and requires approval by the Human Manager in
  both modes (blocking: registry convention), as §3 already did. This narrows the row: before, it bound the
  local engine only in the informative mode and left the blocking mode unconstrained.
- `CONTROLLORE.md` §3 and §9 (CX-05): the label "PA-6" is removed; the rule cites Guide §6, "Security and
  personal data", only.
- `CONTROLLORE.md` §3 quater: the profile has its own version and this changelog; earlier versions are in the
  registry changelog.
- `AVVIO.md`: the reference to the Guide is written "Guida §14" (was "Guida 1.0.0-rc.5, §14").
- `AVVIO.md`: the kit carries the Guide as `guide/EIRAMAN-GUIDE.md` and `guide/EIRAMAN-GUIDE.it.md`, and the
  start message reads `guide/EIRAMAN-GUIDE.md` (was the specification as `framework/Eiraman.md`).
- `STATO.md`: example `"metodo": "The Eiraman Guide 1.0.0-rc.6"` (was "Eiraman 0.3; Guida 1.0.0-rc.5"); the
  denominator rule cites Guide §12 only.

- Decision D-031 of the Human Manager: the release targets The Eiraman Guide 1.0.0-rc.6 (candidate), not rc.5.
  rc.6 changes only Guide §2 and §15 and the Status line; numbering and labels are unchanged, so no rule of the
  profile changes.
- `CONTROLLORE.md` §2 bis: one parenthetical sentence cites Guide §2, "The method applies to itself" (the Human
  Manager gives the direction, the AI Coordinator translates it into change requests, choices and suggestions,
  the Human Manager decides by Do). It restates the existing procedure and adds no rule. Guide §15, "Measuring
  the method", binds the maintainers of the method, not the AI Coordinator of a project: nothing is added for it.

### Open points

- `CONTROLLORE.md` and `AVVIO.md` cite the curated Italian translation 1.0.0-rc.6+it.1
  (`guide/EIRAMAN-GUIDE.it.md`). It is not released yet: it ships with the next release of the `guide`
  repository, and this version depends on that release.
