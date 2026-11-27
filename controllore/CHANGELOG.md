<!--
SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
SPDX-License-Identifier: CC-BY-4.0
-->

# Changelog

All notable changes to the AI Coordinator profile (`controllore/`: `CONTROLLORE.md`, `AVVIO.md`, `STATO.md`
and `tools/vista_manager.py`) are documented in this file. The format is based on
[Keep a Changelog 1.1](https://keepachangelog.com/en/1.1.0/), and versions follow the rules in
[community/VERSIONING.md](https://github.com/eiraman/community/blob/main/VERSIONING.md). The version source is
the `Versione` line of `CONTROLLORE.md` (decision D-VER-2: one changelog per artifact).

Versions up to 0.12.0 are recorded in the registry [CHANGELOG.md](../CHANGELOG.md), in the table "Profile
versions" of each release. This file starts with 0.13.0.

## [Unreleased]

## [0.14.0] - 2026-11-27

*Fourth amendment before release (27/11, bench pilot 3: Discovery run by the Facilitator alone):* §3 bis «Chi avvia i membri»: an agent cannot start agents, so the AI Coordinator starts every member of the Discovery group itself, each with its own Wire work order; the Facilitator runs the rounds through files. `tools/vista_manager.py` shows as automatic bad news a Discovery package in progress or done with fewer than five members in its squad.

*Third amendment before release (27/11, decision of the Human Manager after bench pilot 3: packages and runs missing from the Manager View):* new `tools/registra_agente.py` 0.1.0, a Claude Code PreToolUse hook on Agent and Task (`claude-settings.json`, shipped in the kit as `.claude/settings.json`): it refuses a work order not in Eiraman Wire, records the run in `registro.jsonl` (`tipo: run`, source «ambiente»), updates the Work Package and the active roles in `stato.json` and regenerates the Manager View. `tools/vista_manager.py` counts runs recorded as `tipo` or `evento` «run» and shows, as automatic bad news, agent work without recorded runs. §3 «Avvio di un agente: il controllo dell'ambiente»; `AVVIO.md` mentions the hook.

*Second amendment before release (27/11, decision of the Human Manager after bench pilot 2):* the AI Coordinator works in a session started by the Interpreter; §2 step 0 «Due sessioni» replaces «Istanzia l'Interprete»; §3 «Comunicazione» routes every exchange with the Human Manager through the Interpreter and asks to run at once the steps that need no Manager (for example the Security Officer gate in the informative mode); `AVVIO.md` starts the Interpreter session and no longer links `CONTROLLORE.md` as permanent instructions.


*Amended before release, after the first bench pilot of the candidate (27/11):* §2 step 0 instantiates the Interpreter before the first message to the Human Manager; §3 «Comunicazione» states the channel (chat or the file the assignment names, also when relayed by the session that started the Coordinator), the outgoing and incoming round through the Interpreter, and no choice by default (silence is not consent, Guide §5); `AVVIO.md` says the same and loses a duplicated parenthesis.

**Local candidate, not published.** Change Request CR-033 of the method project, decisions approved by the human Manager. Method: The Eiraman Guide 1.0.0-rc.7 (candidate, RFC 0007); seniority map 0.3.0; Eiraman Wire 0.2.0.

Bump: MINOR, marked **breaking** (profile at 0.y.z). The profile stays **draft, not qualified**.

### Changed
- `CONTROLLORE.md`, §3 "Seniority Digitale": rewritten as a routing procedure. The AI Coordinator works at SD1 (haiku, low). Every run is activated at the level of the role (`seniority.ruolo`), never at the highest level of the squad. A task outside the catalogue runs at the level of the role. The reviewer works one level above (`rivisto_da`). The oracle runs first, then sampled review with passing rules; the risk class is always reviewed at 100% on a different model. Promotion is rare: the reviewer records the cause (I, A, R, P, C) and the order of action follows it. Cap on promotions and error-cost threshold come from the mandate (indicative 5%; 50% of tokens over 3 runs). Above the threshold, and if the cause is not I, the AI Coordinator may raise the role level alone and informs the Manager in the Manager's View. No time indicator.
- `CONTROLLORE.md`, §3 "Comunicazione" (new): the AI Coordinator no longer speaks to the human Manager directly; everything goes through the Interpreter, who quotes verbatim. Messages between agents follow Eiraman Wire and pass the format check. Short context rule for every agent.
- `CONTROLLORE.md`, §1, §2, §3 (Delega, Retrospettiva), §3 ter, §5, §8, §9 (CX-18): Revisore AI and Security Officer run on a model different from the Coordinator (with the Coordinator on Haiku: Sonnet, SD3); references to the new rules; version and method lines.
- `AVVIO.md`, `STATO.md`: method line and independence note updated.

### Removed
- The fallback level of SD3 (SD4 for architecture, security and hard-to-undo effects) for tasks outside the catalogue.
- The rule that an agent enters the squad at the highest level among its tasks.
- The rule that an out-of-catalogue task is promoted at its first capability failure.
- The rule that the reviewer works "at least" at the level of the executor.
- "Where available" on the different model of the Security Officer and the Revisore AI.

## [0.13.0] - 2026-11-27

Scope: Change Request CR-030 of the method project, Work Package WP-30B. The profile's normative base becomes
The Eiraman Guide 1.0.0-rc.6 alone, instead of the Italian specification 0.3 plus four blocks of Guide deltas.

Bump: MINOR, marked **breaking** (profile at 0.y.z; VERSIONING.md 2.2 and 2.6). The precedence rule is
reversed: the specification 0.3 (`framework/Eiraman.md`) no longer prevails over the profile and is no longer
read; `guide/EIRAMAN-GUIDE.md` does. A rule that only the specification 0.3 set, and that neither the Guide nor
this profile carries, is no longer required. No operative rule of the profile is removed: each rule of the four
delta blocks and each rule cited to the specification is kept, mapped to the Guide or kept as a profile rule.
The profile stays **draft, not qualified**; no qualification case is added or removed.

### Changed

- `CONTROLLORE.md`, header: "Metodo: The Eiraman Guide 1.0.0-rc.6" (was "Specifica Eiraman 0.3 e The Eiraman
  Guide 1.0.0-rc.5").
- `CONTROLLORE.md` §1: the AI Coordinator applies The Eiraman Guide 1.0.0-rc.6 (canonical English text; curated
  Italian translation 1.0.0-rc.6+it.1); `guide/EIRAMAN-GUIDE.md` in the working folder, when present, prevails
  over the profile in a conflict. **Breaking** (was: the specification 0.3 in `framework/Eiraman.md` prevailed,
  except for the Guide rules listed in §1).
- `CONTROLLORE.md` §1: the four delta blocks (Guide 1.0.0-rc.2 to rc.5, "on these points this profile prevails
  over the specification 0.3") become one list of Guide rules grouped by RFC (0001, 0003, 0004, 0005), each with
  its Guide paragraph and the profile section that applies it. Every item is kept.
- `CONTROLLORE.md`: every reference to the specification 0.3 ("spec §N") is remapped to the Guide paragraph that
  carries the rule (§4, §5, §6, §7, §7.1, §8, §8.1, §9, §11, §12, §13, §14.2, §15). Where the Guide leaves a value
  to the mandate, the profile names the Guidance of the Extended Framework (`guidance/VALUES.md`, fallback SD3)
  or states its own indicative value (one page per decision record). The rule on the project that maintains the
  method, and the list of what the High Level Architectural View leaves out, are stated as profile rules.
- `CONTROLLORE.md`: "Guida 1.0.0-rc.5, §N" is written "Guida §N", since the Guide 1.0.0-rc.6 is the base.
- `CONTROLLORE.md` §7: the hostile-input rule cites Guide §11, "Hostile-input test" (was "P4", a label with no
  source in the Guide or the specification 0.3).
- `CONTROLLORE.md` §1 bis, §3 and §8: the local engine is referred to `_seniority/MOTORE-LOCALE.md` and to the
  Guide (§7 "Hard blinding", §11 "Data classes per provider", §14 "Local engines in the informative mode"), with
  its state "da qualificare" on all three tasks of the AI Coordinator. In §3, listing the local engine in the
  mandate's table of data classes per provider is stated as a registry convention (rules 4 and 9 of
  `MOTORE-LOCALE.md`), not as a Guide rule. Tasks and fallbacks are unchanged.
- `CONTROLLORE.md` §8, table "Modelli abilitati": the local engine row now also requires qualification on the
  task, states that the engine is "da qualificare" on every task, and requires approval by the Human Manager in
  both modes (blocking: registry convention), as §3 already did. This narrows the row: before, it bound the
  local engine only in the informative mode and left the blocking mode unconstrained.
- `CONTROLLORE.md` §3 and §9 (CX-05): the label "PA-6" is removed; the rule cites Guide §6, "Security and
  personal data", only.
- `CONTROLLORE.md` §3 quater: the profile has its own version and this changelog; earlier versions are in the
  registry changelog.
- `AVVIO.md`: the reference to the Guide is written "Guida §14" (was "Guida 1.0.0-rc.5, §14").
- `AVVIO.md`: the kit carries the Guide as `guide/EIRAMAN-GUIDE.md` and `guide/EIRAMAN-GUIDE.it.md`, and the
  start message reads `guide/EIRAMAN-GUIDE.md` (was the specification as `framework/Eiraman.md`).
- `STATO.md`: example `"metodo": "The Eiraman Guide 1.0.0-rc.6"` (was "Eiraman 0.3; Guida 1.0.0-rc.5"); the
  denominator rule cites Guide §12 only.

- Decision D-031 of the Human Manager: the release targets The Eiraman Guide 1.0.0-rc.6 (candidate), not rc.5.
  rc.6 changes only Guide §2 and §15 and the Status line; numbering and labels are unchanged, so no rule of the
  profile changes.
- `CONTROLLORE.md` §2 bis: one parenthetical sentence cites Guide §2, "The method applies to itself" (the Human
  Manager gives the direction, the AI Coordinator translates it into change requests, choices and suggestions,
  the Human Manager decides by Do). It restates the existing procedure and adds no rule. Guide §15, "Measuring
  the method", binds the maintainers of the method, not the AI Coordinator of a project: nothing is added for it.

### Open points

- `CONTROLLORE.md` and `AVVIO.md` cite the curated Italian translation 1.0.0-rc.6+it.1
  (`guide/EIRAMAN-GUIDE.it.md`). It is not released yet: it ships with the next release of the `guide`
  repository, and this version depends on that release.
