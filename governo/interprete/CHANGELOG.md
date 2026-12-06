<!--
SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
SPDX-License-Identifier: CC-BY-4.0
-->

# Changelog

All notable changes to the Role Profile `interprete`, «Interprete» are documented in this file. The format is based on [Keep a Changelog 1.1](https://keepachangelog.com/en/1.1.0/), and versions follow the rules in [community/VERSIONING.md](https://github.com/eiraman/community/blob/main/VERSIONING.md), section 2.2.

## [Unreleased]

## [0.6.0] - 2026-12-06

Bump: MINOR (0.5.2 to 0.6.0): a field is added, no rule is added or changed. Change Request CR-053 (reading map per role), WP-53B. **Local candidate, not released.**

### Added
- Added (CR-053): reading map (`lettura` in `profilo.json`): what to read at once, what on a given situation, what never. It points to sections of `PROFILO.md` and adds no rule; the text of `PROFILO.md` does not change.

### Changed
- Restart wording (CR-055): sections «1 bis» and «4. Azioni consentite» now say a restart of the Coordinatore AI is only for a lost or broken session; for a long context the environment summarises the session and it continues.
- Version 0.5.2 to 0.6.0, date 6 December 2026 (`PROFILO.md`, `profilo.json`).

## [0.5.2] - 2026-11-28

Bump: PATCH (0.5.1 to 0.5.2): only references change, no behaviour (decision D-041-I). Alignment to the final text of The Eiraman Guide 1.0.0-rc.7 (Change Request CR-041, WP-41B). **Local candidate, not released.**

### Changed
- The method field and the citations of the profile: «RFC 0007 (candidata)» and «candidata» removed, because the Guide 1.0.0-rc.7 is final (VERSIONING.md, section 5: «The Eiraman Guide 1.0.0-rc.7»).
- Label corrected: the Guide now names §4 «AI Manager» (not «Interprete»), §12 «Messages between agents» and «Writing rules»; the references of this superseded profile follow the labels.

## [0.5.1] - 2026-11-28

Bump: PATCH (0.5.0 to 0.5.1). Change Request CR-041 (D-041-C). The role stays superseded. **Local candidate, not released.**

### Changed
- Section 10 of `PROFILO.md` regenerated with attiva_profilo.py from the map 0.5.0 (the SD4 configuration is `opus`, `high`); no rule, limit or task changes.

## [0.5.0] - 2026-11-28

Bump: MINOR (0.4.1 to 0.5.0): the role is superseded (VERSIONING.md, section 2.2). Change Request CR-035, proposal of the AI Manager, sections 6 and 7. **Local candidate, not released.**

### Changed
- Status: «sostituito» by the Role Profile `manager-ai` 0.1.0 (`../manager-ai/`). Nothing is deleted: the profile stays as the record of bench pilots 1 to 5 and is no longer activated. `interprete` stays valid in Eiraman Wire as an alias of `manager-ai` (`_dialetto/wire.json` 0.4.0).
- Dropped with the replacement, by the decision of the Human Manager of 28/11/2026: hard blinding, «does not decide», «does not read the registers», «does not tell the Coordinator what to do», §1 ter. Kept in the AI Manager: the quotation check and the classification of answers (`consegna.py`, `controlla_citazioni.py`).

## [0.4.1] - 2026-11-27

Bump: PATCH (0.4.0 to 0.4.1). Independent review of 4cb1c4a. **Local candidate, not released.**

### Changed
- §1 ter: if the register holds a stall analysis of the AI Reviewer for that step (`eiraman/revisore/RS-…`), the Interpreter brings its report to the Manager as it is, with the Coordinator's answer beside it; if the Coordinator did not start the analysis, the Interpreter says so (review of pilot 4, section 8).
- §1 bis: typography fix ("…alla lettera. Il campo `NEXT`…"). The stall message of the Interpreter (`Q: state and next step?`) goes through `consegna.py stallo`.

## [0.4.0] - 2026-11-27

Bump: MINOR (0.3.0 to 0.4.0): duties are changed and a tool is added to the register of tools (VERSIONING.md, section 2.2). Review after bench pilot 4 (CR-033, findings B4, B5, C1, C2, C3 and the decisions of the Human Manager of 27/11). **Local candidate, not released.**

### Changed
- §1 ter, «Stallo del Coordinatore AI» (B4, decision of the Manager "Non scaliamo il coordinatore"): the Coordinator never goes up a level and stays `haiku` `low`; after two stalls on the same step the Interpreter writes to the Manager, as first bad news, the step, since when and what `passo.py` shows as missing, and logs it for the method. The text replaces the former §1 ter (restart one step up) and the references to the rise in §3 and §4 (finding B4 point 1, replaced by decision).
- §1 bis, control A (B5 point 2): there is a stall when `eiraman/wire/` holds a message from the environment (`@interprete ambiente … T:stall`) newer than the last message from the Coordinator; two such messages on the same step go to the Manager.
- §1 bis, events (C2 points 1 and 2): one command per event, `tools/consegna.py` (`manager <draft>`, `coordinator <answer> <draft.wire>`): format checks, files and register in one call. `eiraman/wire/` copies are written by that tool. The decision "new session of the Interpreter at every phase" (C2 point 3) is not applied.
- §1 bis (C1): the Interpreter writes the text for the Manager from the fields `RES`, `Q`, `CRIT`, `NEXT` and `REF`; it does not ask the Coordinator for it.
- §1 bis (C3): `NEXT` only says how to record the answer ("record as approval of option 1", "do not record as approval"); never what the Coordinator does next. The environment rejects any other `NEXT`.
- §1 bis and §4 (C4): the Interpreter restarts the Coordinator at the same level only on its request (task `restart`, long context).

### Added
- `profilo.json`: tool `consegna.py` in `strumenti_deterministici`.

## [0.3.0] - 2026-11-27

Bump: MINOR (0.2.0 to 0.3.0): rules and duties are added and broadened (VERSIONING.md, section 2.2). Review of the profiles (CR-033, findings B6, B3, C2, C5, C8, decisions 1, 2, 4 and 6 of 27/11). **Local candidate, not released.**

### Added
- §1 bis, «Giro dei messaggi e controlli di primo livello»: the Interpreter acts on two events only, writes one reply per event, keeps no second copy of Wire messages, does not close messages with an open question, puts no instructions of its own in `MUST` and `NEVER`, and runs the first-level checks A (stall), B (fidelity of quotations) and C (completeness towards the Manager). Decision 2: the Interpreter stays the main session.
- §1 ter, «Livello del Coordinatore AI»: after two stalls on the same step the Interpreter restarts the Coordinator one step up the scale (haiku low, medium, then high), one step at a time, and tells the Manager (decision 1).
- §3: the review before the Human Manager has two forms: full review of the SD3 work and Do cards, form check only on the texts of the Security Officer, the domain reviewers and the AI Reviewer, which reach the Human Manager unfiltered (decision 4).
- `profilo.json`: the tools `controlla_citazioni.py` and `conta_messaggio.py` (to be built; hand check declared in the register meanwhile).

### Changed
- Second review: §1 bis defines the message that starts the AI Coordinator by pointing to the one in `AVVIO.md`; `controlla_citazioni.py` and `conta_messaggio.py` are no longer «to be built»; Eiraman Wire 0.3.0; the unfiltered passage covers only the Revisore AI and Security Officer reports (`PROFILO.md`, `profilo.json`).
- §1: the paragraphs «Due sessioni», «Giro dei messaggi» and «Stallo» are replaced by §1 bis; at start the Interpreter reads only the Guide §4, the part of §5 on the Do and §12, not the whole Guide.
- §6, «Verso gli agenti»: fixed header in lower case, one occurrence per field, instructions in telegraphic English, the Manager's words quoted in the original language, several answers numbered in one field (B3, decision 6). The `QUOTE` field, which does not exist, is no longer cited.
- §4 and `profilo.json`: `scritture_consentite` now includes `eiraman/wire/` and `manager/`; one question per message applies to the Interpreter's own clarifications, while agents' questions follow check C.
- §9, case 1: the prohibition goes in `NEVER` with the Manager's words in quotation marks.
- Registry of conversions: one line per event in `eiraman/interprete/registro.jsonl`.

## [0.2.0] - 2026-11-27

Bump: MINOR (0.1.0 to 0.2.0): a duty is added. **Local candidate, not released.**

### Added
- §1, «Due sessioni», «Giro dei messaggi» and «Stallo»: the Interpreter is the session in contact with the Human Manager and starts the AI Coordinator in a second session at SD1, after two bench pilots in which a Coordinator at the base never started the Interpreter (decision of the Human Manager, 27/11).


## [0.1.0] - 2026-11-27

First version of the profile (Change Request CR-033, decision D20, The Eiraman Guide 1.0.0-rc.7 candidate, RFC 0007). The qualification state is «draft, not qualified».

### Added

- The Role Profile «Interprete»: the only channel between the Human Manager and the agents. It converts what the Human Manager says into the Eiraman Wire dialect and what the agents send into documents under Guide section 12; it quotes the Human Manager verbatim in every Decision, Do and request; it does not decide and does not change the meaning; it reviews the SD3 work and the Do cards before they reach the Human Manager.
- Seniority Digitale SD4 for the role (minimum, maximum and role), reviewed by the Human Manager.
- A catalogue of 7 tasks (T01 to T07) and a qualification suite of 9 cases, including a prohibition kept as a prohibition, an ambiguous request taken to the Human Manager, a hostile instruction inside a Wire message and a document over the length limit.
