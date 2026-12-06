<!--
SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
SPDX-License-Identifier: CC-BY-4.0
-->

# Changelog

All notable changes to the Role Profile `facilitatore-design-thinking`, «Facilitatore di Design Thinking» are documented in this file. The format is based on [Keep a Changelog 1.1](https://keepachangelog.com/en/1.1.0/), and versions follow the rules in [community/VERSIONING.md](https://github.com/eiraman/community/blob/main/VERSIONING.md), section 2.2.

## [Unreleased]

## [0.11.0] - 2026-12-06

Bump: MINOR (0.10.1 to 0.11.0): a field is added to `profilo.json` (VERSIONING.md, section 2.2). Change Request CR-053, reading map per role. The body of `PROFILO.md` does not change. **Local candidate, not released.**

### Added

- Reading map (`lettura` in `profilo.json`, CR-053): what to read at once, what on a given situation, what never.

## [0.10.1] - 2026-11-28

Bump: PATCH (0.10.0 to 0.10.1): only references change, no behaviour (decision D-041-I). Alignment to the final text of The Eiraman Guide 1.0.0-rc.7 (Change Request CR-041, WP-41B). **Local candidate, not released.**

### Changed
- The method field and the citations of the profile: «RFC 0007 (candidata)» and «candidata» removed, because the Guide 1.0.0-rc.7 is final (VERSIONING.md, section 5: «The Eiraman Guide 1.0.0-rc.7»).
- Label corrected: the label «Two differences between people and machines» of §2 is «Four differences between people and machines» in the final text.

## [0.10.0] - 2026-11-28

Bump: MINOR. CR-039 (D35, D36): the criteria the Facilitator proposes (C1 to C6) are of content and coincide with the four of the kit; door, undo cost, Delphi consensus and the members' positions are notes; the Facilitator restates in Principles, **proposed** Decisions and open points (Guide §8), which the Human Manager or the AI Manager confirms; the K1 judge answers «Sappiamo abbastanza per costruire ciò che la persona ha chiesto?» with three outcomes and receives the Manager's answers and the AI Manager's decisions. **Local candidate, not released.**

### Changed

- References to the Guide (`fonte`, `metodo`, header, section citations) point to The Eiraman Guide 1.0.0-rc.7 (candidate), were 1.0.0-rc.6; the section labels are unchanged (CR-041, WP-41B).

## [0.9.2] - 2026-11-28

Bump: PATCH. The date in `profilo.json` and in `PROFILO.md` is 28 November 2026 (it was left at 27 November in 0.9.1).


## [0.9.1] - 2026-11-28

Bump: PATCH. CR-037 (D29): the group's questions go to the AI Manager in the synthesis of each iteration, not to the Human Manager at a gate; the consensus is sought inside the synthesis and another iteration is opened only if the AI Manager integrates (point 5). **Local candidate, not released.**


## [0.9.0] - 2026-11-27

Digital Seniority by role (Change Request CR-033, decisions D11-D23; The Eiraman Guide 1.0.0-rc.7, local candidate, RFC 0007). Bump: MINOR (0.8.0 to 0.9.0), because fields are added to every task (VERSIONING.md, section 2.2). **Local candidate, not released.**

### Changed

- `seniority`: level of the role SD1 (`ruolo`, `minima`, `massima`), was SD1 to SD4; every task runs at SD1. `piramide`: basso.
- Every task gains `tipo`, `oracolo` and `classe_rischio`; section 10 of `PROFILO.md` regenerated with attiva_profilo.py 0.5.0 and the map 0.3.0.
- Method: The Eiraman Guide 1.0.0-rc.7 (candidate).

## [0.8.0] - 2026-11-27

Realignment of the profile to The Eiraman Guide 1.0.0-rc.6 and to the use of the local engine (Change Request CR-030, work package WP-30C). Bump: MINOR (0.7.0 to 0.8.0), because a limit is added to what the profile may do with the local engine (VERSIONING.md, section 2.2: «a rule, limit or task is added or broadened»). No rule is removed. The qualification state stays «draft, not qualified».

### Changed

- Method: `metodo` of `profilo.json` and the `Metodo` line of `PROFILO.md` now name The Eiraman Guide 1.0.0-rc.6 and the relevant sections (`§3 «Context Consistency and Independence» e §7 (blinding), §8 «Question round» e «Convergence», §14 «Classification mode», §7.1 «Fallback»`), in place of «Eiraman 0.3; Guida 1.0.0-rc.5 per le regole di contesto, il giro di domande e la convergenza della Scoperta (§8), la modalità di classificazione (§14) e il ripiego della Seniority Digitale».
- Source: the entry «Specifica Eiraman 0.3» of `competenze_fonti` (`§4 K1-K3, §4 bis, §5 Design Thinking affidato all'AI`) is now «The Eiraman Guide 1.0.0-rc.6», with the matching Guide sections. Its `url` now points to the Guide repository (it was empty).
- Source: 1 entry(ies) «The Eiraman Guide» of `competenze_fonti` naming rc.1 to rc.4 now name 1.0.0-rc.6.
- Citations: 12 «spec §N» citation(s) in `PROFILO.md` remapped to Guide sections.
- Guide versions: 2 citation(s) of Guide 1.0.0-rc.1 to rc.4 now cite 1.0.0-rc.6; every cited section and label was checked against the rc.6 text.
- Section 10 of `PROFILO.md` regenerated with `attiva_profilo.py --scrivi-catalogo`: the generated text names the version of the Digital Seniority map (now 0.2.1); no task, deliverable or level changes.
- `data` of `profilo.json` set to 2026-11-27.
- History: the sentence «Dalla Guida 1.0.0-rc.2 la convergenza …» now cites the Guide §8 «Convergence» without the version history; the rule is unchanged (the Facilitator leads convergence).
- Local engine: the sentence that made a local model «an option» now says it is an option only under the conditions of `_seniority/MOTORE-LOCALE.md` (engine «da qualificare», no task assigned to this profile; its qualification is done separately). This conditions a permitted use, hence the MINOR bump.
- Bare references to the specification numbering replaced by Guide sections: «criterio di esclusione del §10» → Guide §14, «Out of scope at any level».

Remap used for the citations «spec §N» of the Italian specification 0.3, now historical: §1 → Guide §2; §2 → §4; §3 → §5; §4 → §6; §4 bis → §7 (and §7.1); §5 → §8 and §8.1 (Scope Management → §9); §6 → §9 and §9.1; §6 bis → §10; §7 → §11; §8 → §12 (and §9, §14.1); §9 → §13 and §4 (the separation between code and architecture documents is a profile rule); §10 → §14 and §14.1; §11 → §15 and §5. The target is chosen by the content of each citation, using the Guide traceability table.

Earlier history: see the registry [`CHANGELOG.md`](../../CHANGELOG.md) (table «Profile versions»).
