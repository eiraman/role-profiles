<!--
SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
SPDX-License-Identifier: CC-BY-4.0
-->

# Changelog

All notable changes to the common rules of the family «Governo (governance)» (`FAMIGLIA.md`) are documented in this file. The Role Profiles of the family have their own changelogs, in their folders. The format is based on [Keep a Changelog 1.1](https://keepachangelog.com/en/1.1.0/), and versions follow the rules in [community/VERSIONING.md](https://github.com/eiraman/community/blob/main/VERSIONING.md), section 2.2, applied to the family file.

## [Unreleased]

## [0.8.2] - 2027-01-01

Bump: PATCH (0.8.1 to 0.8.2): the description of the AI Manager follows its profile 0.10.0 (CR-061); no rule of the family changes. **Released with role-profiles 0.17.0.**

### Changed
- «Differenze dichiarate del Manager AI»: the AI Manager may decide in the Human Manager's stead except what always reaches the Human Manager (The Eiraman Guide 1.0.0-rc.10, §4).

## [0.8.1] - 2026-11-28

Bump: PATCH (0.8.0 to 0.8.1): only references change, no behaviour (decision D-041-I). Alignment to the final text of The Eiraman Guide 1.0.0-rc.7 (Change Request CR-041, WP-41B). **Local candidate, not released.**

### Changed
- The header and the citations of `FAMIGLIA.md`: «RFC 0007 (candidata)» and «candidata» removed, because the Guide 1.0.0-rc.7 is final (VERSIONING.md, section 5: «The Eiraman Guide 1.0.0-rc.7»).

## [0.8.0] - 2026-11-28

The Role Profile «Manager AI» replaces the «Interprete» in the family (Change Request CR-035, proposal of the AI Manager, sections 6 and 7). Bump: MINOR (0.7.0 to 0.8.0), because a role is added and one is superseded (VERSIONING.md, section 2.2). **Local candidate, not released.**

### Changed
- The row «Interprete» becomes «Manager AI» (`manager-ai/`, omniscient, bound only by four laws); the Interpreter is marked superseded (`interprete/`, 0.5.0, not deleted). The paragraph «Differenze dichiarate dell'Interprete» becomes «Differenze dichiarate del Manager AI»: no hard blinding, no «does not decide», the text for the person is the Manager View that it writes.

### Changed (CR-041, WP-41B)
- `FAMIGLIA.md`: the family includes the AI Manager (not the Interpreter, which is superseded) among the profiles that do not oversee (introductory paragraph).

## [0.7.0] - 2026-11-27

Clarification of the paragraph «Differenze dell'Interprete» (CR-033, review of the profiles, decision 4). Bump: MINOR (0.6.0 to 0.7.0), because a limit is stated (VERSIONING.md, section 2.2). No rule is removed. **Local candidate, not released.**

### Changed

- `FAMIGLIA.md` (second review): the different model of the Security Officer is an obligation, not a recommendation; the unfiltered passage covers only the reports of the Revisore AI and of the Security Officer (the domain reviewers' work follows the normal review); method references of the current text moved to «1.0.0-rc.7 candidata».
- The paragraph «Differenze dichiarate dell'Interprete»: of the texts of the Security Officer, the domain reviewers and the AI Reviewer, the Interpreter checks only the form; they reach the Human Manager unfiltered.

## [0.6.0] - 2026-11-27

The Role Profile «Interprete» is added to the family (Change Request CR-033, decision D20, The Eiraman Guide 1.0.0-rc.7 candidate, RFC 0007). Bump: MINOR (0.5.0 to 0.6.0), because a role is added (VERSIONING.md, section 2.2: «a rule, limit or task is added or broadened»). No rule is removed.

### Added

- The row «Interprete» in the family table and the paragraph «Differenze dichiarate dell'Interprete»: the only channel between the Human Manager and the agents, SD4, hard blinding limited to what the conversion needs, no deviation reports of its own.

## [0.5.0] - 2026-11-27

Realignment of the family rules to The Eiraman Guide 1.0.0-rc.6 and to the use of the local engine (Change Request CR-030, work package WP-30C). Bump: MINOR (0.4.0 to 0.5.0), because the paragraph «Motore locale» adds a stated limit to the family rules (VERSIONING.md, section 2.2: «a rule, limit or task is added or broadened»), even though it restates `_seniority/MOTORE-LOCALE.md`. No rule is removed.

### Added

- The paragraph «Motore locale», the same for every family. It says that no task of the family is assigned to the local engine except those listed in `_seniority/motori-locali.json` (here, the Security Officer's T11 and T12; the Revisore AI is an engine «da qualificare» without tasks); that the engine is «da qualificare» on every task and, until a task is qualified and the Human Manager has approved the engine, the task follows the catalogue row of the profile (fallback); that a refusal does not pass to another engine; and that the «modello locale» row of `motori` in each profile only states the minimum size and assigns nothing. It restates `_seniority/MOTORE-LOCALE.md` (rules 1, 3, 7, 9, 10); it introduces no new local-engine task.

### Changed

- Method: the `Metodo` line of `FAMIGLIA.md` now names The Eiraman Guide 1.0.0-rc.6 in place of «Specifica Eiraman 0.3 e Guida 1.0.0-rc.5».
- Precedence clause: «prevale la specifica Eiraman, poi questo file, poi il profilo; fanno eccezione le regole che la Guida 1.0.0-rc.4 e la 1.0.0-rc.5 hanno aggiunto o cambiato …, sulle quali prevale la Guida» now reads «prevale la Guida (The Eiraman Guide), poi questo file, poi il profilo». The exception clause is dropped because it is now the general rule: the Guide prevails on everything, so no rule is lost.
- Citations: the source table or list that named the specification 0.3 now names the Guide sections.
- Guide versions: 7 citation(s) of Guide 1.0.0-rc.1 to rc.4 now cite 1.0.0-rc.6; every cited section and label was checked against the rc.6 text.
- The sentence «Un modello locale è un'opzione quando l'hardware lo consente» now points to the «Motore locale» paragraph: a local model is an option only under its conditions.
- Section numbering and wording of the rules are otherwise unchanged; no rule is removed.

Remap used for the citations «spec §N» of the Italian specification 0.3, now historical: §1 → Guide §2; §2 → §4; §3 → §5; §4 → §6; §4 bis → §7 (and §7.1); §5 → §8 and §8.1 (Scope Management → §9); §6 → §9 and §9.1; §6 bis → §10; §7 → §11; §8 → §12 (and §9, §14.1); §9 → §13 and §4 (the separation between code and architecture documents is a profile rule); §10 → §14 and §14.1; §11 → §15 and §5. The target is chosen by the content of each citation, using the Guide traceability table.

Earlier history: see the registry [`CHANGELOG.md`](../CHANGELOG.md) (table «Profile versions»).
