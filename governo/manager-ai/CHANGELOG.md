<!--
SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
SPDX-License-Identifier: CC-BY-4.0
-->

# Changelog

All notable changes to the Role Profile `manager-ai`, «Manager AI» (AI Manager) are documented in this file. The format is based on [Keep a Changelog 1.1](https://keepachangelog.com/en/1.1.0/), and versions follow the rules in [community/VERSIONING.md](https://github.com/eiraman/community/blob/main/VERSIONING.md), section 2.2.

## [Unreleased]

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
