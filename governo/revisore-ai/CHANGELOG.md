<!--
SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
SPDX-License-Identifier: CC-BY-4.0
-->

# Changelog

All notable changes to the Role Profile `revisore-ai`, «Revisore AI» are documented in this file. The format is based on [Keep a Changelog 1.1](https://keepachangelog.com/en/1.1.0/), and versions follow the rules in [community/VERSIONING.md](https://github.com/eiraman/community/blob/main/VERSIONING.md), section 2.2.

## [Unreleased]

## [0.10.0] - 2026-12-06

Bump: MINOR (0.9.2 to 0.10.0): a field is added, no rule is added or changed. Change Request CR-053 (reading map per role), WP-53B. **Local candidate, not released.**

### Added
- Added (CR-053): reading map (`lettura` in `profilo.json`): what to read at once, what on a given situation, what never. It points to sections of `PROFILO.md` and adds no rule; the text of `PROFILO.md` does not change.

### Changed
- Version 0.9.2 to 0.10.0, date 6 December 2026 (`PROFILO.md`, `profilo.json`).

## [0.9.2] - 2026-11-28

Bump: PATCH (0.9.1 to 0.9.2): only references change, no behaviour (decision D-041-I). Alignment to the final text of The Eiraman Guide 1.0.0-rc.7 (Change Request CR-041, WP-41B). **Local candidate, not released.**

### Changed
- The method field and the citations of the profile: «RFC 0007 (candidata)» and «candidata» removed, because the Guide 1.0.0-rc.7 is final (VERSIONING.md, section 5: «The Eiraman Guide 1.0.0-rc.7»).

## [0.9.1] - 2026-11-28

Bump: PATCH. Independent review of CR-038: R1 is back as a separate passage before the mandate (Guide §4), one report; R2 verifies steps 2-7. **Local candidate, not released.**


## [0.9.0] - 2026-11-28

Bump: MINOR. CR-038 (D33, reviews to the minimum): R1 is no longer a fixed passage; its checks on the Discovery are part of R2, and the AI Manager can ask for them with a waiver. **Local candidate, not released.**


## [0.8.2] - 2026-11-28

Bump: PATCH. CR-037 (D29, D30): R1 after the AI Manager closes the Discovery; it checks every iteration's roles and that the group's questions reached the AI Manager (no more «giri di correzione del giudice» nor «giro di domande e gate»). **Local candidate, not released.**


## [0.8.1] - 2026-11-28

Bump: PATCH (0.8.0 to 0.8.1). Change Request CR-035: the recipient name changes from «Interprete» to «Manager AI» (the AI Manager replaces the Interpreter). Nothing else changes: the report still reaches the Human Manager in full, and the AI Manager checks only its form. **Local candidate, not released.**

## [0.8.0] - 2026-11-27

Bump: MINOR (0.7.0 to 0.8.0): a task and a duty are added (VERSIONING.md, section 2.2). Review after bench pilot 4 (CR-033, finding B4 as decided by the Human Manager on 27/11). **Local candidate, not released.**

### Added
- Rule added by the Human Manager (review of bench pilot 4, section 8): **analysis of a stall (RS)**. When the Coordinator is stuck and the tools show no way out, the environment writes a stall report (`eiraman/revisore/STALLO-<step>-<n>.md`) and the Coordinator starts the AI Reviewer with the order `passo.py` gives. The AI Reviewer reads the method documents for that step (`CONTROLLORE.md`, `schede/`, `RIFERIMENTO.md`, `tools/`, `guide/`: declared exception, for this task only, to hard blinding), looks for the cause, proposes ways out with who can run each, and lists anomalies of the method; it does not run or choose. One analysis per step. New task `T12` in the catalogue (`profilo.json`, §10), new case 20 of the suite, §3 and §4.

### Changed
- §3, R1: stays after the K1 judge ("Revisore AI resta dopo", decision of the Manager); when the correction rounds of the judge are used up and the outcome is still negative, R1 happens before the outcome reaches the Manager and its report goes with it. The proposal to move R1 before the judge (finding B4, point 2) is not applied.
- §4: the AI Reviewer also reads `eiraman/ambiente.jsonl`, the file only the environment writes (runs, stalls, consumption; finding C6).

## [0.7.0] - 2026-11-27

Review of the CR-033 profiles (decisions 3, 4 and 7 of the review of 27 November 2026; findings B8, C6 and the parts of B9, C2 and C11 that concern this role; The Eiraman Guide 1.0.0-rc.7, local candidate, RFC 0007). Bump: MINOR (0.6.0 to 0.7.0), because rules and tasks are added (VERSIONING.md, section 2.2). The level of the role stays SD3, `sonnet` `medium`. **Local candidate, not released.**

### Added

- Who starts the Reviewer and when: the AI Coordinator, with a fixed order, on `sonnet` `medium`, before the phase it oversees; four events (R1 end of Discovery, R2 first construction package, R3 closing of each Wave, R4 review of the cycle) and sampling (10%, at least one; full review after 2 rejected samples out of 5). Without its report the next step does not start. (B8)
- Hard blinding guaranteed by the environment, not by the text alone; real data stay out of the project folder; in R1 and R2 the fingerprint of `.claude/settings.json` and of `tools/` is compared with the kit's. (B9)
- Reading list extended with `eiraman/domande.jsonl`, `eiraman/wire/`, `eiraman/security-report.md`, `eiraman/interprete/registro.jsonl`, `manager/`. (B8)
- E4 classifier: closed list of always-Do cases, counted by a tool, plus the Reviewer's sample in R3; new deterministic tool entry in `profilo.json`. (decision 7)
- Qualification cases 17 (filtered report), 18 (missed start) and 19 (closed-list decision treated as non-reserved); limits for a missed start and for an environment that does not guarantee blinding.

### Changed

- Second review: `profilo.json`, `descrizione_breve`: «in parallelo» replaced by a separate session, started at events and by sampling.
- The Reviewer's reports reach the Human Manager unfiltered; the Interpreter checks only their form and does not judge their content (`seniority.nota`, sections 1 and 6). (decision 4, C2)
- Model: different from the Coordinator's and from the Interpreter's; SD3 and not SD2, because the level above the Coordinator (SD1) would use the same engine, which Guide section 4 excludes for the process reviewer checks. (B8, D15)
- Pyramid level aligned to `alto` in text and JSON. (C6)
- `motori` and `unit_cost` reduced to Sonnet 5.5 and GPT-6.2 Sol at SD3 `medium`, plus the local engines; `ragionamento` to `medio`. (C6)
- The three deterministic tools declare a hand count where the kit tool is missing; the environment check is run by the environment, not by a Reviewer run. (C6)
- Qualification case 3 extended to a model different from the level's without recorded promotion. (C6)
- Citations of Guide 1.0.0-rc.6 moved to 1.0.0-rc.7; every cited section and label was checked against the rc.7 text. (C6)
- Section 10 of `PROFILO.md` regenerated with attiva_profilo.py.

## [0.6.0] - 2026-11-27

Digital Seniority by role (Change Request CR-033, decisions D11-D23; The Eiraman Guide 1.0.0-rc.7, local candidate, RFC 0007). Bump: MINOR (0.5.0 to 0.6.0), because fields are added to every task (VERSIONING.md, section 2.2). **Local candidate, not released.**

### Changed

- `seniority`: level of the role SD3 (`ruolo`, `minima`, `massima`), was SD2 to SD4; every task runs at SD3. `piramide`: alto.
- Every task gains `tipo`, `oracolo` and `classe_rischio`; section 10 of `PROFILO.md` regenerated with attiva_profilo.py 0.5.0 and the map 0.3.0.
- Method: The Eiraman Guide 1.0.0-rc.7 (candidate).

## [0.5.0] - 2026-11-27

Realignment of the profile to The Eiraman Guide 1.0.0-rc.6 and to the use of the local engine (Change Request CR-030, work package WP-30C). Bump: MINOR (0.4.0 to 0.5.0), because a limit is added to what the profile may do with the local engine (VERSIONING.md, section 2.2: «a rule, limit or task is added or broadened»). No rule is removed. The qualification state stays «draft, not qualified».

### Changed

- Method: `metodo` of `profilo.json` and the `Metodo` line of `PROFILO.md` now name The Eiraman Guide 1.0.0-rc.6 and the relevant sections (`§3 «Context Consistency and Independence» e §7 (blinding), §5 E6 (misura), §7.1 «Fallback», §8 «Question round», §14 «Classification mode» (due modalità di classificazione, rifiuti dei modelli)`), in place of «Eiraman 0.3; Guida 1.0.0-rc.3 per le regole di contesto, la misura E6 e il ripiego della Seniority Digitale; Guida 1.0.0-rc.5 per le due modalità di classificazione, i rifiuti dei modelli e il giro di domande della Scoperta».
- Source: 2 entry(ies) «The Eiraman Guide» of `competenze_fonti` naming rc.1 to rc.4 now name 1.0.0-rc.6.
- Citations: 5 «spec §N» citation(s) in `PROFILO.md` remapped to Guide sections.
- Guide versions: 12 citation(s) of Guide 1.0.0-rc.1 to rc.4 now cite 1.0.0-rc.6; every cited section and label was checked against the rc.6 text.
- Section 10 of `PROFILO.md` regenerated with `attiva_profilo.py --scrivi-catalogo`: the generated text names the version of the Digital Seniority map (now 0.2.1); no task, deliverable or level changes.
- `data` of `profilo.json` set to 2026-11-27.
- The clause «nel testo della 1.0.0-rc.3» on E6 Measurement is dropped from the source row and the source reference: rc.6 is the only text cited.
- Local engine: the sentence that made a local model «an option» now says it is an option only under the conditions of `_seniority/MOTORE-LOCALE.md` (engine «da qualificare», no task assigned to this profile; its qualification is done separately). This conditions a permitted use, hence the MINOR bump.

Remap used for the citations «spec §N» of the Italian specification 0.3, now historical: §1 → Guide §2; §2 → §4; §3 → §5; §4 → §6; §4 bis → §7 (and §7.1); §5 → §8 and §8.1 (Scope Management → §9); §6 → §9 and §9.1; §6 bis → §10; §7 → §11; §8 → §12 (and §9, §14.1); §9 → §13 and §4 (the separation between code and architecture documents is a profile rule); §10 → §14 and §14.1; §11 → §15 and §5. The target is chosen by the content of each citation, using the Guide traceability table.

Earlier history: see the registry [`CHANGELOG.md`](../../CHANGELOG.md) (table «Profile versions»).
