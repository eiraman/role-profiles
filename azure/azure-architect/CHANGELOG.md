<!--
SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
SPDX-License-Identifier: CC-BY-4.0
-->

# Changelog

All notable changes to the Role Profile `azure-architect`, «Architetto Azure» are documented in this file. The format is based on [Keep a Changelog 1.1](https://keepachangelog.com/en/1.1.0/), and versions follow the rules in [community/VERSIONING.md](https://github.com/eiraman/community/blob/main/VERSIONING.md), section 2.2.

## [Unreleased]

## [0.4.0] - 2026-12-06

Bump: MINOR (0.3.1 to 0.4.0), because a field is added to the profile (VERSIONING.md, section 2.2). Change Request CR-053 (reading map per role). **Local candidate, not released.**

### Added
- Reading map (`lettura` in `profilo.json`): what to read at once, what on a given situation, what never. It points to sections of this profile, restates no rule and changes no rule.

## [0.3.1] - 2026-11-28

Bump: PATCH (0.3.0 to 0.3.1): only references change, no behaviour (decision D-041-I). Alignment to the final text of The Eiraman Guide 1.0.0-rc.7 (Change Request CR-041, WP-41B). **Local candidate, not released.**

### Changed
- The method field and the citations of the profile: «RFC 0007 (candidata)» and «candidata» removed, because the Guide 1.0.0-rc.7 is final (VERSIONING.md, section 5: «The Eiraman Guide 1.0.0-rc.7»).

## [0.3.0] - 2026-11-27

Digital Seniority by role (Change Request CR-033, decisions D11-D23; The Eiraman Guide 1.0.0-rc.7, local candidate, RFC 0007). Bump: MINOR (0.2.1 to 0.3.0), because fields are added to every task (VERSIONING.md, section 2.2). **Local candidate, not released.**

### Changed

- `seniority`: level of the role SD2 (`ruolo`, `minima`, `massima`), was SD1 to SD4; every task runs at SD2. `piramide`: medio.
- Every task gains `tipo`, `oracolo` and `classe_rischio`; section 10 of `PROFILO.md` regenerated with attiva_profilo.py 0.5.0 and the map 0.3.0.
- Method: The Eiraman Guide 1.0.0-rc.7 (candidate).
- References to the Guide (`fonte`, `metodo`, header, section citations) point to The Eiraman Guide 1.0.0-rc.7 (candidate), were 1.0.0-rc.6; the section labels are unchanged (CR-041, WP-41B).

## [0.2.1] - 2026-11-27

Realignment of the profile to The Eiraman Guide 1.0.0-rc.6 and to the use of the local engine (Change Request CR-030, work package WP-30C). Bump: PATCH (0.2.0 to 0.2.1), because only source references and metadata change, with the same meaning (VERSIONING.md, section 2.2: «corrected source references with the same meaning»). No rule, limit, task, deliverable or Digital Seniority level is added, removed or changed. The qualification state stays «draft, not qualified».

### Changed

- Method: `metodo` of `profilo.json` and the `Metodo` line of `PROFILO.md` now name The Eiraman Guide 1.0.0-rc.6 and the relevant sections (`§7.1 «Fallback»`), in place of «Eiraman 0.3; Guida 1.0.0-rc.3 per il ripiego della Seniority Digitale».
- Source: the entry «Specifica Eiraman 0.3» of `competenze_fonti` (`§3, §4 bis, §5, §6, §6 bis, §7, §8, §9`) is now «The Eiraman Guide 1.0.0-rc.6», with the matching Guide sections. Its `url` now points to the Guide repository (it was empty).
- Citations: 23 «spec §N» citation(s) in `PROFILO.md` remapped to Guide sections, and 1 in `profilo.json` (`uso`, `note`, `deliverable` fields).
- Guide versions: 3 citation(s) of Guide 1.0.0-rc.1 to rc.4 now cite 1.0.0-rc.6; every cited section and label was checked against the rc.6 text.
- Section 10 of `PROFILO.md` regenerated with `attiva_profilo.py --scrivi-catalogo`: the generated text names the version of the Digital Seniority map (now 0.2.1); no task, deliverable or level changes.
- `data` of `profilo.json` set to 2026-11-27.
- Local engine: no task of this profile is assigned to the local engine; the «modello locale» entry of `motori` stays «da qualificare», as `_seniority/MOTORE-LOCALE.md` and the «Motore locale» paragraph of the family `FAMIGLIA.md` state. No change to this profile's text.
- Where the profile stops for a missing data class, the text now says «classe di dati (tabella del mandato, Guida §11, «Data classes per provider»): vale in entrambe le modalità» and no longer cites §14 «Applicability gate», which does not stop in the informative mode (the project class missing from the gate stops only in the blocking mode).
- The catalogue note that cited «(P6)» (a label of the earlier drafts) now cites Guide §6, «Independence of verification».
- The ban on changing architecture or design documents (a profile rule with no Guide counterpart) now also points to Guide §13, «Minimum content» (permitted and forbidden actions of a Role Profile).

Remap used for the citations «spec §N» of the Italian specification 0.3, now historical: §1 → Guide §2; §2 → §4; §3 → §5; §4 → §6; §4 bis → §7 (and §7.1); §5 → §8 and §8.1 (Scope Management → §9); §6 → §9 and §9.1; §6 bis → §10; §7 → §11; §8 → §12 (and §9, §14.1); §9 → §13 and §4 (the separation between code and architecture documents is a profile rule); §10 → §14 and §14.1; §11 → §15 and §5. The target is chosen by the content of each citation, using the Guide traceability table.

Earlier history: see the registry [`CHANGELOG.md`](../../CHANGELOG.md) (table «Profile versions»).
