<!--
SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
SPDX-License-Identifier: CC-BY-4.0
-->

# Changelog of the Digital Seniority map

All notable changes to the Digital Seniority map are documented in this file: `seniority.json`, which is the version source (field `versione`), and the two documents that explain it, `SENIORITY.md` and `ISTRUZIONI-CATALOGO.md`, which have no version of their own. The local engines map has its own file, [`CHANGELOG-motori-locali.md`](CHANGELOG-motori-locali.md). The format is based on [Keep a Changelog 1.1](https://keepachangelog.com/en/1.1.0/), and versions follow the rules in [community/VERSIONING.md](https://github.com/eiraman/community/blob/main/VERSIONING.md), section 2.2 («The Digital Seniority map follows the profile rules for its own number»).

## [Unreleased]

## [0.5.2] - 2026-11-28

Bump: PATCH (0.5.1 to 0.5.2): a reference realigned to a value already in the registry, no behaviour (decision D-041-I). **Local candidate, not released.**

### Changed
- `valori_indicativi.wire` of `seniority.json`: the cap of 2,400 characters of the field `IN` is added to the indicative values (800 per field, 2,400 for `IN`, 4,000 per message), as `_dialetto/wire.json` 0.5.2 already says (`limiti.campo_caratteri_IN`). `SENIORITY.md` has no line on the Wire caps.

## [0.5.1] - 2026-11-28

Bump: PATCH (0.5.0 to 0.5.1): only references change, no behaviour (decision D-041-I). Alignment to the final text of The Eiraman Guide 1.0.0-rc.7 (Change Request CR-041, WP-41B). **Local candidate, not released.**

### Changed
- The `nota` of `seniority.json` and the citation in `MOTORE-LOCALE.md`: «RFC 0007 (candidata)» and «candidata» removed, because the Guide 1.0.0-rc.7 is final (VERSIONING.md, section 5: «The Eiraman Guide 1.0.0-rc.7»).

## [0.5.0] - 2026-11-28

**Local candidate, not published.** Change Request CR-041, decision D-041-C of the Human Manager (28/11/2026), which replaces D25 for the release. Bump: MINOR (0.4.0 to 0.5.0), because the configuration of a level changes (VERSIONING.md, section 2.2).

### Changed
- SD4, the AI Manager, runs on `opus` at effort `high` (was `claude-fable-5-2`, `medium`): the configuration used in pilots 7, 8 and A2. It works without a Do, as an exception to the scale of `opus` (`low`, `medium`), as the exception of Fable did before; the fallback note for zero data retention is dropped, because Opus has no such limit. Claude Fable 5.2 at `medium` stays documented as an alternative to measure, not as a configuration of the map. Codex and Copilot entries of SD4 do not change.
- Texts: `nota` of SD4, `quando` of SD5, `fuori_scala` in `seniority.json`; table, notes and «Fuori scala» in `SENIORITY.md`.
- Section 10 of the profiles at SD4 (`manager-ai`, `interprete`) regenerated with attiva_profilo.py. The section 10 of the other profiles still names the map version in which they were regenerated: `valida_profilo.py` does not compare that number and the cells do not change.

## [0.4.0] - 2026-11-28

**Local candidate, not published.** Change Request CR-035, proposal of the AI Manager, sections 7 and 11.4. Bump: MINOR (0.3.0 to 0.4.0), because a level changes configuration.

### Changed
- SD4 is the AI Manager (it replaces the Interpreter) and its configuration is `claude-fable-5-2` at effort `medium` (was `opus`, `low`). With zero data retention Fable 5.2 is not available: the AI Manager falls back to `opus`, effort `medium` (`nota` of the SD4 block). Codex and Copilot entries of SD4 do not change.
- The reservation «Fable only with a Do» (D11, `fuori_scala` in the map and the notes in `SENIORITY.md`) no longer applies to the AI Manager alone; xhigh, max and Fable stay Do-only for every other role. It is a change to an approved decision (D11), taken by the Human Manager on 28/11/2026.
- Texts: `quando` of SD4 and `SENIORITY.md` (table, SD4 row, notes). `valida_profilo.py` 0.6.0 no longer compares the map version number in section 10 of the profiles, so the level change does not invalidate the other profiles; the next full release regenerates section 10 everywhere.

## [0.3.0] - 2026-11-27

**Local candidate, not published.** Level assigned by role, pyramid staffing (Change Request CR-033, The Eiraman Guide 1.0.0-rc.7 candidate, RFC 0007; decisions D11 to D23 approved by the Human Manager). Bump: MINOR (0.2.1 to 0.3.0), because levels and configurations change.

### Changed

- Review of the profiles (CR-033, C2, C8): who reviews whom. SD4 gives full review to the SD3 work of Discovery (Business Analyst, User Persona) and to the Do records, and only a form check to the texts of the AI Reviewer and of the Security Officer, which reach the Human Manager unfiltered. The level of the AI Coordinator is raised by the Interpreter, one step at a time and after two stalls on the same step, not by the Coordinator itself. Texts in `seniority.json` (SD4 `quando`) and `SENIORITY.md`; the levels and configurations do not change.
- Level by role (pyramid): SD1 base, `haiku` `low` (Coordinatore AI included); SD2 planning, design and verifiers of SD1, `haiku` `high`; SD3 Business Analyst, User Persona of Discovery and reviewers of SD2 and of the risk class, `sonnet` `medium`; SD4 only the Interpreter, `opus` `low`; SD5 only after a Do, `opus` `medium`. Codex: `gpt-6-luna`, `gpt-6.2-sol`, `gpt-6.2-astra`. Copilot has three steps (Haiku, Sonnet, Opus 5.5).
- Reviewer always one level above; the highest level in use is verified by the Human Manager or a model of another provider.
- Review: oracle first, then sampling with switching rules (ISO 2859-1), risk class always 100% on a different model.
- Promotion is a rare exception, guided by the diagnosis I/A/R/P/C and the order of the ladder (`diagnosi`, `scala`); cap 5% of runs per cycle.
- Cost of errors in tokens, threshold 50% over 3 runs; the AI Coordinator raises the level of a role on its own and informs the Human Manager. No time indicator.
- Local engines as a configuration of SD1 (SD2 only after the bench): Qwen3.6-35B-A3B, Gemma 4 26B-A4B (SD1); Qwen3.6-27B, Gemma 4 31B (SD2, bench only). See `CHANGELOG-motori-locali.md` 0.2.0.
- `SENIORITY.md` rewritten (map by level, assignment by role, ladder, diagnosis, review, indicative values, who changes the map); `ISTRUZIONI-CATALOGO.md`: `seniority.ruolo`, task fields `seniority`, `tipo`, `oracolo`, `classe_rischio`; section 10 generated by `attiva_profilo.py` 0.5.0.

### Removed

- The per-task minimum level and the range `minima`/`massima` of the profile; the fallback level set in the mandate (replaced by the level of the role); the rule that a team joins at the highest level required by its tasks.


## [0.2.1] - 2026-11-27

Realignment of the references to The Eiraman Guide 1.0.0-rc.6 (Change Request CR-030, work package WP-30C). Bump: PATCH (0.2.0 to 0.2.1), because only source references change, with the same meaning. No level, configuration, fallback value or exception changes.

### Changed

- `seniority.json`, field `nota`: the citation «Guida 1.0.0-rc.3, §7.1, «Catalogue»» now cites 1.0.0-rc.6; `versione` 0.2.1, `data` 2026-11-27.
- `ISTRUZIONI-CATALOGO.md`, instruction 5: the line to add to section 1 of each profile now cites «Guida 1.0.0-rc.6, §7.1, «Fallback»» instead of rc.3.
- Section 10 of every `PROFILO.md` is regenerated: the generated text names the version of this map («versione 0.2.1»).
- Local engine: this map needs no new text. `SENIORITY.md` (point 8) already says that a local engine is not a level of this map and that its rules are in `MOTORE-LOCALE.md`; a task given to the local engine carries in the catalogue the level of its fallback row.

Earlier history: see the registry [`CHANGELOG.md`](../CHANGELOG.md) (table «Profile versions» and the entries of the releases 0.6.0 and later for the map).
