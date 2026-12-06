<!--
SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
SPDX-License-Identifier: CC-BY-4.0
-->

# Changelog

All notable changes to the Role Profile `databricks-ml-engineer`, «ML Engineer Databricks» are documented in this file. The format is based on [Keep a Changelog 1.1](https://keepachangelog.com/en/1.1.0/), and versions follow the rules in [community/VERSIONING.md](https://github.com/eiraman/community/blob/main/VERSIONING.md), section 2.2.

## [Unreleased]

## [0.5.0] - 2026-12-06

Bump: MINOR (0.4.1 to 0.5.0): a field is added to `profilo.json` (VERSIONING.md, section 2.2). Change Request CR-053, reading map per role. The body of `PROFILO.md` does not change. **Local candidate, not released.**

### Added

- Reading map (`lettura` in `profilo.json`, CR-053): what to read at once, what on a given situation, what never.

## [0.4.1] - 2026-11-28

Bump: PATCH (0.4.0 to 0.4.1): only references change, no behaviour (decision D-041-I). Alignment to the final text of The Eiraman Guide 1.0.0-rc.7 (Change Request CR-041, WP-41B). **Local candidate, not released.**

### Changed
- The method field and the citations of the profile: «RFC 0007 (candidata)» and «candidata» removed, because the Guide 1.0.0-rc.7 is final (VERSIONING.md, section 5: «The Eiraman Guide 1.0.0-rc.7»).

## [0.4.0] - 2026-11-27

Digital Seniority by role (Change Request CR-033, decisions D11-D23; The Eiraman Guide 1.0.0-rc.7, local candidate, RFC 0007). Bump: MINOR (0.3.0 to 0.4.0), because fields are added to every task (VERSIONING.md, section 2.2). **Local candidate, not released.**

### Changed

- `seniority`: level of the role SD1 (`ruolo`, `minima`, `massima`), was SD1 to SD4; every task runs at SD1. `piramide`: basso.
- Every task gains `tipo`, `oracolo` and `classe_rischio`; section 10 of `PROFILO.md` regenerated with attiva_profilo.py 0.5.0 and the map 0.3.0.
- Method: The Eiraman Guide 1.0.0-rc.7 (candidate).
- References to the Guide (`fonte`, `metodo`, header, section citations) point to The Eiraman Guide 1.0.0-rc.7 (candidate), were 1.0.0-rc.6; the section labels are unchanged (CR-041, WP-41B).

## [0.3.0] - 2026-11-27

Realignment of the profile to The Eiraman Guide 1.0.0-rc.6 and to the use of the local engine (Change Request CR-030, work package WP-30C). Bump: MINOR, marked **breaking** (0.2.0 to 0.3.0; profile at 0.y.z: VERSIONING.md, sections 2.2 and 2.6). The reserved Do «uso di dati personali nel training» no longer applies in every case: it applies in the blocking mode or when the data leaves the organisation, so an obligation that was required before is no longer required in the informative mode when the data stay in the organisation (a requirement narrowed, which would be MAJOR and at 0.y.z is MINOR, breaking). The rest of the change is source references and metadata with the same meaning. No other rule, limit, task, deliverable or Digital Seniority level is added, removed or changed. The qualification state stays «draft, not qualified».

### Changed

- Method: `metodo` of `profilo.json` and the `Metodo` line of `PROFILO.md` now name The Eiraman Guide 1.0.0-rc.6 and the relevant sections (`§7.1 «Fallback»`), in place of «Eiraman 0.3; Guida 1.0.0-rc.3 per il ripiego della Seniority Digitale».
- Source: the entry «Specifica Eiraman 0.3» of `competenze_fonti` (`§3, §4 bis, §5, §6, §6 bis, §7, §9`) is now «The Eiraman Guide 1.0.0-rc.6», with the matching Guide sections. Its `url` now points to the Guide repository (it was empty).
- Citations: 6 «spec §N» citation(s) in `PROFILO.md` remapped to Guide sections. The «Convenzione delle fonti» line now reads «Guida §N» in place of «spec §N».
- Guide versions: 3 citation(s) of Guide 1.0.0-rc.1 to rc.4 now cite 1.0.0-rc.6; every cited section and label was checked against the rc.6 text.
- Section 10 of `PROFILO.md` regenerated with `attiva_profilo.py --scrivi-catalogo`: the generated text names the version of the Digital Seniority map (now 0.2.1); no task, deliverable or level changes.
- `data` of `profilo.json` set to 2026-11-27.
- Local engine: no task of this profile is assigned to the local engine; the «modello locale» entry of `motori` stays «da qualificare», as `_seniority/MOTORE-LOCALE.md` and the «Motore locale» paragraph of the family `FAMIGLIA.md` state. No change to this profile's text.
- Where the profile stops for a missing data class, the text now says «classe di dati (tabella del mandato, Guida §11, «Data classes per provider»): vale in entrambe le modalità» and no longer cites §14 «Applicability gate», which does not stop in the informative mode.
- Reserved Do «uso di dati personali nel training» (`PROFILO.md` and `do_riservati`) now reads «in modalità bloccante oppure se il dato esce dall'organizzazione (Guida §5, «Do»)»: in the informative mode personal data go to the Security Report and are not a Do on that ground alone. **Breaking**: this narrows the profile's reserved Do to what the Guide §5 requires, and is the reason for the 0.3.0 bump; no other reserved Do changes.

Remap used for the citations «spec §N» of the Italian specification 0.3, now historical: §1 → Guide §2; §2 → §4; §3 → §5; §4 → §6; §4 bis → §7 (and §7.1); §5 → §8 and §8.1 (Scope Management → §9); §6 → §9 and §9.1; §6 bis → §10; §7 → §11; §8 → §12 (and §9, §14.1); §9 → §13 and §4 (the separation between code and architecture documents is a profile rule); §10 → §14 and §14.1; §11 → §15 and §5. The target is chosen by the content of each citation, using the Guide traceability table.

Earlier history: see the registry [`CHANGELOG.md`](../../CHANGELOG.md) (table «Profile versions»).
