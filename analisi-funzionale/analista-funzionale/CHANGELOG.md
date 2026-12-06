<!--
SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
SPDX-License-Identifier: CC-BY-4.0
-->

# Changelog

All notable changes to the Role Profile `analista-funzionale`, «Analista funzionale» are documented in this file. The format is based on [Keep a Changelog 1.1](https://keepachangelog.com/en/1.1.0/), and versions follow the rules in [community/VERSIONING.md](https://github.com/eiraman/community/blob/main/VERSIONING.md), section 2.2.

## [Unreleased]

## [0.7.0] - 2026-12-06

Bump: MINOR (0.6.1 to 0.7.0): a field is added to `profilo.json` (VERSIONING.md, section 2.2). Change Request CR-053, reading map per role. The body of `PROFILO.md` does not change. **Local candidate, not released.**

### Added

- Reading map (`lettura` in `profilo.json`, CR-053): what to read at once, what on a given situation, what never.

## [0.6.1] - 2026-11-28

Bump: PATCH (0.6.0 to 0.6.1): only references change, no behaviour (decision D-041-I). Alignment to the final text of The Eiraman Guide 1.0.0-rc.7 (Change Request CR-041, WP-41B). **Local candidate, not released.**

### Changed
- The method field and the citations of the profile: «RFC 0007 (candidata)» and «candidata» removed, because the Guide 1.0.0-rc.7 is final (VERSIONING.md, section 5: «The Eiraman Guide 1.0.0-rc.7»).

## [0.6.0] - 2026-11-28

Bump: MINOR. CR-040. The Design backlog contains the «Amministrazione e dati» section when the product handles personal data, with acceptance criteria verifiable by a user (D38); the POC runs a minimal script and starts with `ESITO:` (D40). **Local candidate, not released.**

### Changed

- References to the Guide (`fonte`, `metodo`, header, section citations) point to The Eiraman Guide 1.0.0-rc.7 (candidate), were 1.0.0-rc.6; the section labels are unchanged (CR-041, WP-41B).

## [0.5.0] - 2026-11-27

Digital Seniority by role (Change Request CR-033, decisions D11-D23; The Eiraman Guide 1.0.0-rc.7, local candidate, RFC 0007). Bump: MINOR (0.4.1 to 0.5.0), because fields are added to every task (VERSIONING.md, section 2.2). **Local candidate, not released.**

### Changed

- `seniority`: level of the role SD2 (`ruolo`, `minima`, `massima`), was SD1 to SD4; every task runs at SD2. `piramide`: medio.
- Every task gains `tipo`, `oracolo` and `classe_rischio`; section 10 of `PROFILO.md` regenerated with attiva_profilo.py 0.5.0 and the map 0.3.0.
- Method: The Eiraman Guide 1.0.0-rc.7 (candidate).

## [0.4.1] - 2026-11-27

Realignment of the profile to The Eiraman Guide 1.0.0-rc.6 and to the use of the local engine (Change Request CR-030, work package WP-30C). Bump: PATCH (0.4.0 to 0.4.1), because only source references and metadata change, with the same meaning (VERSIONING.md, section 2.2: «corrected source references with the same meaning»). No rule, limit, task, deliverable or Digital Seniority level is added, removed or changed. The qualification state stays «draft, not qualified».

### Changed

- Method: `metodo` of `profilo.json` and the `Metodo` line of `PROFILO.md` now name The Eiraman Guide 1.0.0-rc.6 and the relevant sections (`§3 «Context Consistency and Independence» e §7 (blinding), §8 «Question round», §14 «Classification mode», §7.1 «Fallback»`), in place of «Eiraman 0.3; Guida 1.0.0-rc.5 per le regole di contesto, il giro di domande della Scoperta (§8), la modalità di classificazione (§14) e il ripiego della Seniority Digitale».
- Source: the entry «Specifica Eiraman 0.3» of `competenze_fonti` (`§1, §4 K1-K2, §4 bis, §5, §6 P2, §6 bis, §8, §10, §11`) is now «The Eiraman Guide 1.0.0-rc.6», with the matching Guide sections. Its `url` now points to the Guide repository (it was empty).
- Source: 1 entry(ies) «The Eiraman Guide» of `competenze_fonti` naming rc.1 to rc.4 now name 1.0.0-rc.6.
- Citations: 26 «spec §N» citation(s) in `PROFILO.md` remapped to Guide sections, and 1 in `profilo.json` (`uso`, `note`, `deliverable` fields).
- Guide versions: 2 citation(s) of Guide 1.0.0-rc.1 to rc.4 now cite 1.0.0-rc.6; every cited section and label was checked against the rc.6 text.
- Section 10 of `PROFILO.md` regenerated with `attiva_profilo.py --scrivi-catalogo`: the generated text names the version of the Digital Seniority map (now 0.2.1); no task, deliverable or level changes.
- `data` of `profilo.json` set to 2026-11-27.
- History: the sentence «Dalla Guida 1.0.0-rc.2 la convergenza …» now cites the Guide §8 «Convergence» without the version history; the rule is unchanged (the Facilitator leads convergence).
- Local engine: no task of this profile is assigned to the local engine; the «modello locale» entry of `motori` stays «da qualificare», as `_seniority/MOTORE-LOCALE.md` and the «Motore locale» paragraph of the family `FAMIGLIA.md` state. No change to this profile's text.
- Bare references to the specification numbering replaced by Guide sections: «criterio di esclusione del §10» → Guide §14, «Out of scope at any level».
- The ban on changing architecture or design documents (a profile rule with no Guide counterpart) now also points to Guide §13, «Minimum content» (permitted and forbidden actions of a Role Profile).

Remap used for the citations «spec §N» of the Italian specification 0.3, now historical: §1 → Guide §2; §2 → §4; §3 → §5; §4 → §6; §4 bis → §7 (and §7.1); §5 → §8 and §8.1 (Scope Management → §9); §6 → §9 and §9.1; §6 bis → §10; §7 → §11; §8 → §12 (and §9, §14.1); §9 → §13 and §4 (the separation between code and architecture documents is a profile rule); §10 → §14 and §14.1; §11 → §15 and §5. The target is chosen by the content of each citation, using the Guide traceability table.

Earlier history: see the registry [`CHANGELOG.md`](../../CHANGELOG.md) (table «Profile versions»).
