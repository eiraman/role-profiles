<!--
SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
SPDX-License-Identifier: CC-BY-4.0
-->

# Changelog: Eiraman Wire

## [Unreleased]

## [0.7.0] - 2026-12-18

Bump: MINOR (0.6.1 to 0.7.0): a rule is added (VERSIONING.md, section 2.2). Change Request CR-059, lesson L7. **Local candidate, not released.**

### Added
- Rule 8, the form does not throw the work away: the schema and the limits (fields, order, caps) are written in the order, before the agent answers; the form error names the field; a reply that fails the form check is not discarded, its content is kept in a file and only the form is redone, once; if it fails again, the AI Coordinator accepts the content and records the form defect. The content is kept in `eiraman/respinti/<work-package>.md`.

### Changed
- The introduction of `WIRE.md`: a rejected message is not delivered as a message (rule 8).
- Method reference: The Eiraman Guide 1.0.0-rc.9 (candidate), whose §12 carries the same sentence, in the header of `WIRE.md` and in the `nota` of `wire.json`; `versione` and `data` of `wire.json`.
- Not changed: fields, forms and tools. `valida_wire.py` is not changed.

## [0.6.1] - 2026-12-06

Bump: PATCH (wording of one task; no field or form changes). Change Request CR-055.

### Changed
- Task `restart` (AI Coordinator to Manager AI): it asks for the restart of a lost or broken session. A long context no longer asks for a restart: the environment summarises the session and it continues (CR-055).

## [0.6.0] - 2026-12-05

Bump: MINOR (a field and a message form are added, and the allowed set of fields changes; VERSIONING.md 2.2). Change Request CR-047. **Local candidate, not released.**

### Added
- The handover abstract as a Wire message (CR-047, rules 3 and 4): task `abstract`, file `eiraman/abstract/<work-package>.md`, eight fixed fields, each once and non-empty: `RCV` (what was received), `DEC` (decisions and micro-decisions), `ASM` (assumptions), `ART` (artefacts and versions), `NEG` (negative review outcomes with their cause), `OPN` (open points), `KNW` (what whoever continues must know), `EXC` (what whoever continues must not receive). `wire.json` carries the module `abstract` (fields, meaning, 6,400 characters per message, empty placeholders); the sender is the role id.
- The field `TGT` of a review order (CR-047, rule 10), after `OBJ`: `TGT: object <…> ; claim <…> ; against <file>`. `valida_wire.py` 0.7.0 checks the three parts.

### Review fixes (CR-047, rule 3)
- Placeholders are compared without punctuation and refused by rule: a value of at most two characters (`n.a.`, `ok`, `no`, `-`) or a single repeated character (`??`, `---`, `xxxx`) is empty, as are the words of `segnaposto_vuoti` (`nil`, `tba`, `null`, `tbd`, `todo`, `nothing`, `niente`; `na`, `xx`, `ok` and `no` left the list because the rule covers them); `none` is refused for `RCV` and `ART` (`senza_none`), for `KNW` in a construction package and for `NEG` when the package has rejections. `valida_wire.check` takes an optional context.

### Changed
- `wire.json`: `campi` gains `TGT` (second place); the new keys `revisione` and `abstract`; `versione` and `data`.
- Method reference (CR-047, cross-check with the Guide): The Eiraman Guide 1.0.0-rc.8 in the header of `WIRE.md` and in the `nota` of `wire.json`.


## [0.5.2] - 2026-11-28

Bump: PATCH (0.5.1 to 0.5.2): only references change, no behaviour (decision D-041-I). Alignment to the final text of The Eiraman Guide 1.0.0-rc.7 (Change Request CR-041, WP-41B). **Local candidate, not released.**

### Changed
- The header of `WIRE.md`: «RFC 0007 (candidata)» and «candidata» removed, because the Guide 1.0.0-rc.7 is final (VERSIONING.md, section 5: «The Eiraman Guide 1.0.0-rc.7»).

## [0.5.1] - 2026-11-28 (candidata locale, non pubblicata)

Bump: PATCH. CR-038 (D32): from the AI Manager to the Coordinator the task `deroga` (a waiver) joins `answer`.


## [0.5.0] - 2026-11-28 (candidata locale, non pubblicata)

Bump: MINOR (a limit changes, VERSIONING.md 2.2). CR-037 (D30, complete inputs): `limiti.campo_caratteri_IN` 2400, so an order lists every file the role needs; the other fields keep 800. `valida_wire.py` 0.6.2 reads per-field limits.

## [0.4.3] - 2026-11-28 (candidata locale, non pubblicata)

Bump: PATCH. Reverted: the task `restart` is back in the closed list of the Coordinator's tasks to the AI Manager (Human Manager: «Rimuovi dalla change la modifica sulla soglia il Manager AI la sta gestendo bene»).


## [0.4.2] - 2026-11-28 (candidata locale, non pubblicata)

Bump: PATCH. CR-036 after pilot 7: the task `restart` leaves the closed list of the Coordinator's tasks (the context is not the Coordinator's concern); `controlla_messaggio.py` 0.3.1.

## [0.4.1] - 2026-11-28 (candidata locale, non pubblicata)

Bump: PATCH. Change Request CR-036 (D26): in the closed list of the Coordinator's tasks to the AI Manager, `decision` (an open choice for the AI Manager) replaces `mandate`, `design` and `do`; `controlla_messaggio.py` 0.3.0 applies it.

## [0.4.0] - 2026-11-28 (candidata locale, non pubblicata)

Bump: MINOR (0.3.1 to 0.4.0): a sender is added (VERSIONING.md, section 2.2). Change Request CR-035, proposal of the AI Manager, section 7.

### Added
- `wire.json`: `manager-ai` is an allowed sender and recipient id; `interprete` stays allowed as an alias of `manager-ai` (`alias`). `valida_wire.py` does not change: it reads the senders from the register.

### Changed
- `WIRE.md`: the messages between the AI Coordinator and the AI Manager use `@manager-ai coordinator …` and `@coordinator manager-ai …`; the stall notice of the environment goes to `@manager-ai`. The example of the Human Manager's answers uses `manager-ai`. The text for a person is written by the AI Manager.

## [0.3.1] - 2026-11-27 (candidata locale, non pubblicata)

Bump: PATCH (0.3.0 to 0.3.1). Review dopo il pilota 4 (CR-033, B5 punto 2 e C1).

### Changed
- `wire.json`: i mittenti ammessi sono anche `ambiente`, per l'avviso di stallo che `fine_turno.py` scrive all'Interprete (B5, punto 2). `valida_wire.py` non cambia: legge i mittenti dal registro.
- `WIRE.md`: i task dei messaggi dal Coordinatore AI all'Interprete sono un elenco chiuso (C1, C5), controllato da `controlla_messaggio.py`.

## [0.3.0] - 2026-11-27 (candidata locale, non pubblicata)

Review dei profili (CR-033, B3): una sola forma di Wire fra `WIRE.md`, `wire.json`, `valida_wire.py` (tools 0.5.0) e l'hook `registra_agente.py` 0.2.0. Nei piloti nessuno dei 32 messaggi fra Interprete e Coordinatore AI superava il controllo.

### Changed
- `WIRE.md`: the valid examples are those of `wire.json`; the hook shows the schema with placeholders.
- Intestazione: id in minuscolo per destinatario e mittente; i mittenti ammessi sono `coordinator` e `interprete` (`wire.json`: `mittenti`). Il Coordinatore AI è `coordinator`, l'Interprete `interprete`.
- Più elementi numerati (risposte o domande) vanno in un solo campo, `MUST: 1 "…" ; 2 "…"`: niente campi ripetuti, niente `Q1:`, `NOTA:` o `QUOTE:`.
- Lingua (decisione 6 della review): istruzioni in inglese telegrafico; parole del Manager umano nella lingua originale, fra virgolette.
- `!` e `!!` e gli altri simboli vietati non si cercano più dentro il codice e dentro le parole citate (`"…"`, `«…»`).
- Promozione: `REF: promotion <causa> <evidenza>`, controllata dall'hook (`wire.json`: `promozione`).

### Added
- `wire.json`: `mittenti`, `lingua`, `separatore_elementi`, `promozione`, `schema` ed `esempio` (lo schema e l'esempio validi che l'hook mostra al rifiuto), `esempio_risposte_manager`.

## [0.2.0] - 2026-11-27 (candidata locale, non pubblicata)

### Added
- Prima versione nel registro (CR-033, D19), dalla bozza 0.1 provata il 27/11.
- Rispetto alla 0.1: campi `MUST` e `NEVER` scritti a parole; verdetti a parole (`pass`, `pass-cond`, `fail`); vietati `!`, `!!`, `✓`, `✗`, `∅`, `~` e `^`; regole su che cosa inviare; tetti di lunghezza; `wire.json` per il validatore.
