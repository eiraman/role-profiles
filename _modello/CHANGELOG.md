<!--
SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
SPDX-License-Identifier: CC-BY-4.0
-->

# Changelog

All notable changes to the Role Profile template (`_modello/PROFILO.md` and `_modello/profilo.json`) are documented in this file. The templates `business-analyst` and `user-persona` in the subfolders have their own changelogs. The format is based on [Keep a Changelog 1.1](https://keepachangelog.com/en/1.1.0/), and versions follow the rules in [community/VERSIONING.md](https://github.com/eiraman/community/blob/main/VERSIONING.md), section 2.2. The version of the template is the field `versione` of `_modello/profilo.json`.

## [Unreleased]

## [0.4.0] - 2026-12-18

Bump: MINOR (0.3.0 to 0.4.0): a section is added and two obligations are added to existing ones (VERSIONING.md, section 2.2). Change Request CR-059, lessons L2, L8 and L10. **Local candidate, not released.**

### Added
- `PROFILO.md`, section 3: subsection «Risultato atteso», mandatory for the roles that produce an artefact and for the reviewers (L2). A producer gives at least one example of the result, on a subject far from the project. A reviewer gives the classes of defect to find, each with an example, and checks that the words of the example did not end up in the product.
- `PROFILO.md`, section 9: «Prima di applicare una modifica a un profilo» (L10). The change is written as a draft outside the active roles, tried on written cases with expected outcome of two kinds (does too much, does too little), the old and the new profile are run on the same cases with the same models as production, it is applied only if the new one is not worse, and the outcome is recorded.

### Changed
- `PROFILO.md`, section 4: every action listed has a tool available in the environment; an action without a tool is not an allowed action (L8).
- `profilo.json` (`metodo`) and `PROFILO.md` (header and citations) point to The Eiraman Guide 1.0.0-rc.9 (candidate), were 1.0.0-rc.7; the section labels are unchanged.
- Compatibility: the existing profiles do not yet have the subsection «Risultato atteso»; until they do, the order to a producer points to an example of the expected result (`controllore/RIFERIMENTO.md`, «Delega agli agenti»). The validator does not require the subsection.
- `profilo.json`: `versione` 0.4.0, `data` 2026-12-18. The two example profiles `business-analyst` and `user-persona` are not changed.

## [0.3.0] - 2026-12-06

Reading map per role (Change Request CR-053, work package WP-53A). Bump: MINOR (0.2.2 to 0.3.0): a JSON field is added (VERSIONING.md, section 2.2). **Local candidate, not released.**

### Added (CR-053)
- `profilo.json`: field `lettura` (reading map: `subito`, `su_evento`, `mai`) with a filled example that is valid for this `PROFILO.md`, checked by `controllore/tools/lettura.py` 0.1.0 (rules R1-R6).
- `PROFILO.md`: a comment at the end of the file (inside section 10, so that it is not part of the preamble that is always read) explains the map and its rules R1-R7 in a few lines. No section, heading or rule changes.
- `versione` of `profilo.json` 0.3.0; `data` is 2026-12-06.

## [0.2.2] - 2026-11-28

Realignment of the template to The Eiraman Guide 1.0.0-rc.7 (candidate; Change Request CR-041, work package WP-41B). Bump: PATCH (0.2.1 to 0.2.2): corrected source references with the same meaning (VERSIONING.md, section 2.2). **Local candidate, not released.**

### Changed
- `profilo.json` (`metodo`) and `PROFILO.md` (header, citations) point to The Eiraman Guide 1.0.0-rc.7 (candidate), were 1.0.0-rc.6; the section labels are unchanged.

## [0.2.1] - 2026-11-27

Realignment of the template to The Eiraman Guide 1.0.0-rc.6 (Change Request CR-030, work package WP-30C). Bump: PATCH (0.2.0 to 0.2.1), because only a source reference and the method line change, with the same meaning (VERSIONING.md, section 2.2). No section, heading, JSON field or validator rule is added, removed or renamed, so the format that every profile follows is unchanged and no profile fails the validator because of this change.

### Changed

- Method: the `Metodo` placeholder line of `PROFILO.md` now reads «The Eiraman Guide 1.0.0-rc.6» in place of «Specifica Eiraman 0.3»; the field `metodo` of `profilo.json` reads «The Eiraman Guide 1.0.0-rc.6; §13 (limiti dichiarati), §5 e §14 (modalità di classificazione)» in place of «Eiraman 0.3; Guida 1.0.0-rc.5 per …».
- Citation: in the instruction of section 5 (forbidden actions), «spec §3» is now «Guida §5» (the sentence already cited Guide 1.0.0-rc.6, §5, «Do»).
- `versione` of `profilo.json` 0.2.1; `data` is 2026-11-27.
- Local engine: the template needs no new text. Its `motori` example keeps the «modello locale» entry «da qualificare», as `_seniority/MOTORE-LOCALE.md` and the «Motore locale» paragraph of the family files state; a new profile that is assigned a task by `_seniority/motori-locali.json` follows the rules of that file.

Remap used for «spec §N» of the Italian specification 0.3, now historical: §3 → Guide §5.

Earlier history: see the registry [`CHANGELOG.md`](../CHANGELOG.md) (table «Profile versions»).
