<!--
SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
SPDX-License-Identifier: CC-BY-4.0
-->

# Changelog

All notable changes to the Eiraman Role Profiles registry are documented in this file.
The format is based on [Keep a Changelog 1.1](https://keepachangelog.com/en/1.1.0/), and versions follow
the rules in [community/VERSIONING.md](https://github.com/eiraman/community/blob/main/VERSIONING.md).

This file carries two kinds of version: the version of the **registry** as a whole (the headings below),
and the version of **each profile** (field `versione` in `profilo.json`, repeated in the `Versione` line of
`PROFILO.md`). The profile template (`_modello/`) has no change-history section, and adding one would
change the template every profile must follow, so per-profile changes are recorded here, in the table
"Profile versions" of each release (VERSIONING.md, "Role Profiles").
From 0.11.0 (decision D-VER-2) each artifact with a version of its own also has a `CHANGELOG.md` next to its
version source; this file stays the summary of each release, with the table "Profile versions".

The qualification state of a profile ("draft, not qualified", qualified, maintained, suspended) is not a
version: it is recorded in the profile and in release notes, and a change of state alone does not bump
the version.

## [Unreleased]

## [0.17.0] - 2027-01-01

Scope: CR-061 of the method project, requested by the Human Manager. Written against: The Eiraman Guide 1.0.0-rc.10. Version bump: MINOR (an obligation changes: a more restrictive rule for the AI Manager, wanted by the Human Manager). **Released with role-profiles 0.17.0.**

### Changed
- The approval of the first mandate, the matters that the mandate reserves to the Human Manager and the acceptance or rejection of the result always reach the Human Manager; the AI Manager does not decide them in their stead. Every other decision stays as before.
- `controllore/` 0.26.0, with `passo.py` 0.12.0: the first approval of the mandate needs the person's words. Details: [controllore/CHANGELOG.md](controllore/CHANGELOG.md).
- `governo/manager-ai` 0.10.0. Details: [governo/manager-ai/CHANGELOG.md](governo/manager-ai/CHANGELOG.md).
- `governo/FAMIGLIA.md` 0.8.2: description of the AI Manager. Details: [governo/CHANGELOG.md](governo/CHANGELOG.md).

### Profile versions

| Profile | 0.16.0 | 0.17.0 | Level of the role |
|---|---|---|---|
| `controllore` (AI Coordinator) | 0.25.0 | 0.26.0 | SD1 |
| `governo/manager-ai` | 0.9.0 | 0.10.0 | SD4 |

The other profiles, the template and Wire are unchanged and keep citing the Guide version they cited.

### Declared limits
- Not tried on a real project; no qualification case was run.
- Outside the first approval of the mandate, the rule rests on the profile texts: no tool recognises a reserved matter or records the acceptance of the result.
- The tool does not check that the words recorded are the person's.

## [0.16.0] - 2026-12-18

Scope: Change Requests CR-057 (triage of the review findings by the AI Manager), CR-058 (completeness and coherence; dependency map) and CR-059 (thirteen lessons, L1 to L13) of the method project, requested by the Human Manager. Written against: The Eiraman Guide 1.0.0-rc.9 (which carries the triage, the dependency map and the exception to the Definition of done; the profiles that were not touched keep citing rc.8). No benefit is claimed: the rules are a trial. Version bump: MINOR (new obligations in two profiles, in the profile template and in Wire, and new tool behaviour). **Released with role-profiles 0.16.0.**

### Added
- CR-057 (decisions D-057-1 to D-057-3 and D-057-5): the AI Coordinator and the verifiers hand the AI Manager one report per candidate, with the findings in three classes of severity (bloccante, mandatorio, facoltativo, distinct from the class of the defect of CR-054). For each finding the AI Manager chooses one of four: bring it to the Human Manager, execute it now, defer it to the next version, ignore it; the choice is recorded with the law applied and the reason. A costly mandatory finding gets an estimate when it is deferred or brought to the Human Manager. The list of the deferred findings is visible to the Human Manager in the Manager View, among the project documents. No new correction round starts except for the findings chosen «eseguire». The limits already in force stay (what was asked, the spending cap, the chosen security; a wrong security result is repeated; the reports of the AI Reviewer and of the Security Officer are attached unchanged). No fixed moment to show the product to the Human Manager was added.
- CR-058 (decisions D-058-1 to D-058-4): the dependency map of the project, produced in Design (`eiraman/dipendenze.md`) and updated with the code in the same candidate; the impact list derived from the map and put in the order of the builder before a package is opened; the completeness and coherence check, registered before the verifier is started and required before a package closes (every item of the list treated; no reference left to the old form), whose result goes into the report for the AI Manager and is checked by the reviewer. The builder proposes the changes to the map in a file of its own; the AI Coordinator merges them before the verifier is started.
- Exception to the Definition of done (Guide rc.9, §9; decision of the Human Manager): the AI Manager may have a package closed with a finding deferred or ignored in the triage, a mandatory check not passed included, by recording the choice with law and reason; the limits stay; a blocking finding is deferred or ignored only after it is reclassified. Carried by `CONTROLLORE.md`, `RIFERIMENTO.md`, `schede/costruzione.md` and the profile of the AI Manager.
- CR-059, L1 and L3 (`governo/manager-ai` 0.9.0, `controllore/` 0.25.0): where one role produces and another reviews, a third decides (the AI Manager, or the role the plan names for that product); the reviewer gives findings, not a closing or a rejection. The decider receives the whole product, the history of the rounds of the package (for each round: open findings, closed findings, orders the decider gave) and the stop condition, and without one of the three asks for it. The stop condition: at the second return of the same finding the executor changes approach; at the third return, or when the open findings do not decrease between two rounds, the decider stops and escalates, writing the reason; at the cap of rounds the AI Manager applies rule 7 (check before caps) and escalates only if the three conditions do not hold. The decider is the AI Manager, or the role the plan names for that product. The single report carries a section «Storia dei giri». Three opening lines of the profile for every role that decides (a recorded decision, the reasons to intervene, when to stop and escalate), the opposite case (a grounded cheap defect is corrected before the product goes to the Human Manager) and four new cases (14 to 17) in the qualification suite.
- CR-059, L5 (`governo/manager-ai` 0.9.0, `controllore/` 0.25.0): step zero of the triage: before choosing, the AI Manager checks that the finding is grounded (it names the point of the product and the criterion, and the point says what the finding claims); an ungrounded finding is ignored with the reason «rilievo infondato» and generates no correction; two ungrounded findings of the same reviewer on the same package lead to a check of that reviewer's criteria or card before another round. Reviewers cite the point of the product and the criterion for each finding (`schede/revisione.md`; clause added to the verifier order of `passo.py` 0.11.0).
- CR-059, L6 (`controllore/` 0.25.0): the dependency map also lists the applied rules (where each is written, one source, and where it is enforced); a changed or removed rule puts every place that enforces it in the impact list, and the completeness check verifies that nobody applies the old form (`RIFERIMENTO.md`, `schede/design.md`). A rule has one source and the other texts cite it.
- CR-059, L2 (`_modello/` 0.4.0, `controllore/` 0.25.0): section «Risultato atteso» in the profile template, mandatory for the roles that produce an artefact and for the reviewers: an example of the result on a subject far from the project, or the classes of defect to find, each with an example; the reviewer checks that the words of the example did not end up in the product. The order to a producer contains or points to an expected result (`RIFERIMENTO.md`, «Delega agli agenti»); until a profile has the section, the order points to an example (a file or a short text) of the expected result.
- CR-059, L4 (`controllore/` 0.25.0, `governo/manager-ai` 0.9.0): remove before adding, in the correction method of the reference («Tempo e rilavorazioni»): an addition made in answer to a defect says what it replaces, or why nothing can be removed; pointer from the AI Manager profile.
- CR-059, L7 (`_dialetto/` 0.7.0, `controllore/` 0.25.0): Wire rule 8, the form does not throw the work away: schema and limits are written in the order before the agent answers; the form error names the field; a reply that fails the form check is not discarded, its content is kept in a file and only the form is redone, once; if it fails again, the AI Coordinator accepts the content and records the form defect. Pointer in the reference, which cites Guide rc.9 §12.
- CR-059, L8 (`_modello/` 0.4.0, `controllore/` 0.25.0): before activating a profile or giving an order, the AI Coordinator checks that every requested action has a tool in the environment; an action without a tool is taken out of the order or goes to the Human Manager. Section 4 of the template and `RIFERIMENTO.md`, «Delega agli agenti»; `schede/ordine.md`.
- CR-059, L9 (`controllore/` 0.25.0): check before caps: the maximum number of correction rounds stays as the last safety; the check comes first and asks three conditions (the decider has the history of the rounds, the register says what really happened, the stop works and has been tried); the AI Manager raises a cap only if the three hold, and records it. `RIFERIMENTO.md` (point 7 of the rules and «Wave»); pointer in the AI Manager profile.
- CR-059, L10 (`_modello/` 0.4.0, `controllore/` 0.25.0): a profile is tried before it is applied: a change to a profile is written as a draft outside the active roles, tried on written cases with expected outcome of the two kinds (does too much, does too little), the old and the new profile run on the same cases with the same models as production, applied only if the new one is not worse, and the outcome recorded. Section 9 of the template; pointer in `controllore/QUALIFICAZIONE.md`.
- CR-059, L11 (`controllore/` 0.25.0): one single check and one release: at the third correction of the same component in the same Wave there are no more small corrections; a single check looks for the common causes, then one version comes out (`RIFERIMENTO.md`, «Tempo e rilavorazioni», point 9; pointer in `schede/revisione.md`).
- CR-059, L12 (`controllore/` 0.25.0): shared project knowledge in one file, `eiraman/progetto.md` (what the product is, who it is for, what things are called, what it is not): one source, written by the Design squad when the Design closes, updated by whoever changes a name, and put in `IN` of every order from construction on, except for the Discovery roles, the judge in an independent context and the roles under hard blinding (reviewers, verifying testers, AI Reviewer, Security Officer), which do not receive it (`schede/contesto.md`, `schede/ordine.md`); `schede/design.md` says who writes it.
- CR-059, L13 (`controllore/` 0.25.0): the state of a delegated work comes from the files produced and the lines of the register, never from a declaration or a timed signal; the expected time is written, when the order is given, in the notes of the AI Coordinator's working memory (`passo.py --nota`), not in the order; past that time with no new output the work is first repeated, then declared «fermo» and goes to the AI Manager (`RIFERIMENTO.md` §6, «Stato di un lavoro delegato»; `schede/ordine.md`).
- `_dialetto/` 0.7.0: rule 8 of Wire (CR-059, L7); header and `wire.json` cite The Eiraman Guide 1.0.0-rc.9. Details: [_dialetto/CHANGELOG.md](_dialetto/CHANGELOG.md).
- `_modello/` 0.4.0: section «Risultato atteso», the tool for every action of section 4 and the trial of a profile change in section 9 (CR-059, L2, L8, L10). Details: [_modello/CHANGELOG.md](_modello/CHANGELOG.md).
- `controllore/` 0.25.0: `passo.py` 0.11.0 (event `triage_rilievo`, `rimandati.md`, `agenti.triage`, checks of the map, of the impact list and of the completeness record in `--ordine`, in the hook and in the closing of a package, severity clause in the verifier order) and `vista_manager.py` 0.6.0 (the list of the deferred findings among the project documents). Details: [controllore/CHANGELOG.md](controllore/CHANGELOG.md).
- `governo/manager-ai` 0.9.0: section «Il triage dei rilievi di revisione». Details: [governo/manager-ai/CHANGELOG.md](governo/manager-ai/CHANGELOG.md).

### Changed
- `controllore/` 0.25.0: `CONTROLLORE.md` (rules 6 and 6 bis), `RIFERIMENTO.md` (new paragraph «Triage dei rilievi e completezza (CR-057, CR-058)», «Chiusura», §2 and §3), the cards `revisione.md`, `costruzione.md`, `ordine.md`, `design.md`, `consegna.md`, `vista.md`, `deroga.md`, `revisore-ai.md`, and `STATO.md` (`agenti.triage`). CR-059 also touches `RIFERIMENTO.md` (rules 7 and «Tempo e rilavorazioni», «Delega agli agenti», Wire paragraph, «Stato di un lavoro delegato»), `QUALIFICAZIONE.md` and the cards `contesto.md`, `design.md`, `ordine.md`, `revisione.md`; the order to the verifier of `passo.py` gains one clause (citation of the point and the criterion).
- The severity of a finding and the update of the dependency map are carried by the orders of `passo.py` and by the cards, not by the profiles of the reviewers and of the builders, which are unchanged: the common point is the order (decision of this release, to avoid editing about forty profiles with identical text).

### Removed
- Nothing is removed.

### Profile versions
Only two profiles change, plus the profile template and the Wire dialect. The qualification state of every profile is unchanged; every other profile keeps the version of 0.15.0.

| Profile | 0.15.0 | 0.16.0 | Level of the role |
|---|---|---|---|
| `controllore` (AI Coordinator) | 0.24.0 | 0.25.0 | SD1 |
| `governo/manager-ai` | 0.8.0 | 0.9.0 | SD4 |
| `_modello` (profile template) | 0.3.0 | 0.4.0 | none (placeholder) |

### Compatibility
Existing profiles do not yet have the section «Risultato atteso» of the template (0.4.0): until they do, the order to a producer points to an example of the expected result (`RIFERIMENTO.md`, «Delega agli agenti»). A project already open writes `eiraman/progetto.md` at its next construction package; from then on the file goes in `IN` of the orders (not to the roles under hard blinding). From 0.16.0 the order to the verifier of a package that is still open also needs the impact list and the completeness record (and the proposal of the map merged), and `--rifiuto` needs `rapporto=` when the package has a review report. A project open before this release keeps working: a package closed before, without an impact list, stays closed with a notice; the order to a construction builder now needs the dependency map and the impact list of the package, so the map and a list must be written before the next order of a package that is still open. Without a review report there is no triage check. The dialect and the other tools are unchanged.

## [0.15.0] - 2026-12-06

Scope: Change Requests CR-053 (reading map per role), CR-054 (time and rework) and CR-055 (working memory of the governance sessions; no restart for a full context) of the method project, requested by the Human Manager on 6 December 2026. Written against: The Eiraman Guide 1.0.0-rc.8 (unchanged). No benefit is claimed: the rules are a trial, and the next projects will show whether they help. Version bump: MINOR (a new field in every profile, new tool behaviour and a new tool).

### Added
- CR-053, field `lettura` in `profilo.json` of all 51 profiles and of the template with its two example profiles (`_modello/`, `_modello/business-analyst`, `_modello/user-persona`): a map, not a summary, of what the role reads at once (`subito`), what it opens when a given situation occurs (`su_evento`, 1 to 12 entries, each with `quando` and `leggi`) and what it never opens (`mai`). References are the exact text of the `##` and `###` headings of `PROFILO.md`. The map adds and changes no rule of the profile; the text of `PROFILO.md` does not change. Rules R1 to R7: exact references; every `##` heading reachable; no heading in both `subito` and `su_evento`, and a `##` heading and its `###` children are never cited together; the map of the AI Coordinator may cite `#`, `##` and `###` headings of its two files and keeps the heading «Limiti invalicabili» in `subito`; at most 50% of the words in `subito` as the target, 65% as the limit, with the preamble of the profile and the intro text of a `##` covered through its children always read at once and counted in `subito`; the sections «Azioni vietate», «Regole di comunicazione» and «Limiti dichiarati» always in `subito` (checked by the tool); a concrete `quando`; `mai` filled, with `eiraman/abstract/` and `eiraman/abstract/LEZIONI.md`, for the roles that the order tool treats as hard blinding or independent context (reviewers, testers, the K1 judge, the Security Officer, the Design Thinking Facilitator), never for the others, and except `governo/revisore-ai`, whose profile lets it read the abstracts; `mai` lists only what the profile already forbids reading; no new rule. Details: the CHANGELOG of each profile.
- `controllore/tools/lettura.py` 0.1.0: checks rules R1 to R6 (`--controlla`, `--tutti`), prints the XML block of a map (`--blocco`) and has a self-test (`--autotest`). Standard library only.
- `controllore/lettura.json`: the reading map of the AI Coordinator over its own documents: `CONTROLLORE.md` at once, the sections of `RIFERIMENTO.md` by situation.
- `.github/workflows/validate-profiles.yml`: the step "Reading maps (CR-053)" runs `lettura.py --tutti` on the registry.
- CR-053 in the order: `passo.py --ordine` writes the map of the role in `eiraman/lettura/<package>-<role>-<round|task>.md` and cites the file in `IN` (a Wire field cannot hold the block). A profile without `lettura` gets the order as before.
- CR-055, working memory of the governance sessions (`controllore/` 0.24.0, new `tools/memoria.py` 0.1.0): the Manager AI and the AI Coordinator each keep one bounded file under `eiraman/memoria/`, with a state part the tool rewrites from the registers at every step and short notes the agent adds (`passo.py --nota`, `--nota-manager`). Two hooks (`PreCompact`, `SessionStart` on `compact`) save the memory before the environment summarises the session and give it back afterwards; the session continues, and each summary is recorded as an event. Not proved on a real summary: the hooks were tested with simulated events only.
- CR-054, `controllore/` 0.24.0 (`passo.py` 0.10.0, `registra_agente.py` 0.6.0, `fine_turno.py` 0.5.0), by decision:
  - D-054-1, parallel as the rule: all ready Work Packages (dependencies closed, files disjoint) start in the same turn, within capacity and the spending cap; `file=<paths|nessuno>` when a construction package is opened; the tool and the hook refuse an executor whose files overlap those of a package in progress; the step is renamed «Costruzione, i pacchetti pronti in parallelo».
  - D-054-2, verifications together: reviewers and testers of the same candidate start in the same turn, with one correction round.
  - D-054-3, class of the defect: `--rifiuto` requires `classe`; the verifier order states once that the class and every variant found are reported; at the second rejection on the same class the builder changes approach and the Coordinator records it (event `approccio_cambiato`).
  - D-054-4, rejected starts: the header is compiled by `passo.py --ordine`; a rejection gives the exact command that produces a valid order.
  - D-054-5, stall: the Coordinator does not end the turn with ready work not started or while waiting for the Manager only; the message of `fine_turno.py` says what to do.
  - D-054-6, end of the agent: new `SubagentStop` hook (`claude-settings.json`, `registra_agente.py`) records `fine_agente` next to the start.
  - D-054-7, independent work continues while a decision is open (stated in the profile).
  - Declared limits: overlap is checked per start, not across a plan; the start of verifiers is reported, not forced (review is sampled); `file=` is mandatory only for new construction packages (earlier ones stay valid without it); the `SubagentStop` payload has not been tested on a real run. Details: [controllore/CHANGELOG.md](controllore/CHANGELOG.md).

### Changed
- CR-055: a long context no longer asks for a restart of the AI Coordinator. `passo.py` above the threshold reminds to save notes; the `restart` task stays only for a lost or broken session. `_dialetto/` 0.6.1 and `governo/interprete` carry the same wording for the task `restart`. `governo/manager-ai`: case 16, qualification case 8 and «Le sessioni dei Coordinatori» are rewritten accordingly (profile text changed; version unchanged within this release).
- `controllore/` 0.24.0: `CONTROLLORE.md`, `RIFERIMENTO.md` (new paragraph «Tempo e rilavorazioni (CR-054)»), the cards `ordine.md`, `costruzione.md`, `revisione.md`, `STATO.md` (`pacchetti[].file`) and `AVVIO.md` follow the rules above.
- `_modello/` 0.3.0, `_modello/business-analyst` 0.5.0, `_modello/user-persona` 0.6.0: the template and its two example profiles carry the `lettura` field; the template explains the map in a comment at the end of `PROFILO.md`.
- `REUSE.toml`: `controllore/lettura.json` is covered by the CC-BY-4.0 annotation of the profile data.

### Removed
- Nothing is removed.

### Profile versions
Every profile gets a MINOR bump (CR-053); `controllore` also for CR-054. The qualification state of every profile is unchanged.

| Profile | 0.14.0 | 0.15.0 | Level of the role |
|---|---|---|---|
| `controllore` (AI Coordinator) | 0.23.0 | 0.24.0 | SD1 |
| `_modello/business-analyst` | 0.4.1 | 0.5.0 | SD3 |
| `_modello/user-persona` | 0.5.1 | 0.6.0 | SD3 |
| `analisi-funzionale/analista-funzionale` | 0.6.1 | 0.7.0 | SD2 |
| `analisi-funzionale/facilitatore-design-thinking` | 0.10.1 | 0.11.0 | SD1 |
| `analisi-funzionale/scrum-master-ai` | 0.4.2 | 0.5.0 | SD1 |
| `analisi-funzionale/technical-writer` | 0.4.1 | 0.5.0 | SD1 |
| `analisi-funzionale/tester-funzionale` | 0.4.1 | 0.5.0 | SD2 |
| `analisi-funzionale/utente-simulato` | 0.4.1 | 0.5.0 | SD1 |
| `aws/aws-architect` | 0.3.1 | 0.4.0 | SD2 |
| `aws/aws-database-specialist` | 0.3.1 | 0.4.0 | SD1 |
| `aws/aws-developer` | 0.3.1 | 0.4.0 | SD1 |
| `aws/aws-devops-engineer` | 0.3.1 | 0.4.0 | SD1 |
| `aws/aws-operations` | 0.4.1 | 0.5.0 | SD1 |
| `aws/aws-security-engineer` | 0.4.1 | 0.5.0 | SD1 |
| `azure/azure-architect` | 0.3.1 | 0.4.0 | SD2 |
| `azure/azure-cloud-operations` | 0.3.1 | 0.4.0 | SD1 |
| `azure/azure-dba` | 0.3.1 | 0.4.0 | SD1 |
| `azure/azure-developer` | 0.3.1 | 0.4.0 | SD1 |
| `azure/azure-incident-manager` | 0.3.1 | 0.4.0 | SD1 |
| `azure/azure-release-engineer` | 0.3.1 | 0.4.0 | SD1 |
| `azure/azure-security-engineer` | 0.3.1 | 0.4.0 | SD1 |
| `databricks/databricks-analytics-engineer` | 0.3.1 | 0.4.0 | SD1 |
| `databricks/databricks-data-engineer` | 0.3.1 | 0.4.0 | SD1 |
| `databricks/databricks-governance-steward` | 0.3.1 | 0.4.0 | SD1 |
| `databricks/databricks-ml-engineer` | 0.4.1 | 0.5.0 | SD1 |
| `databricks/databricks-platform-admin` | 0.3.1 | 0.4.0 | SD1 |
| `finops/finops-cost-allocation-analyst` | 0.3.1 | 0.4.0 | SD1 |
| `finops/finops-for-ai` | 0.3.1 | 0.4.0 | SD1 |
| `finops/finops-forecast-budget` | 0.4.1 | 0.5.0 | SD1 |
| `finops/finops-practitioner` | 0.3.1 | 0.4.0 | SD1 |
| `finops/finops-rate-optimization` | 0.3.1 | 0.4.0 | SD1 |
| `governo/interprete` | 0.5.2 | 0.6.0 | SD4 |
| `governo/manager-ai` | 0.7.0 | 0.8.0 | SD4 |
| `governo/revisore-ai` | 0.9.2 | 0.10.0 | SD3 |
| `governo/revisore-architettura-applicativa-dati` | 0.4.1 | 0.5.0 | SD3 |
| `governo/revisore-architettura-cloud` | 0.4.1 | 0.5.0 | SD3 |
| `governo/revisore-legale-compliance` | 0.4.1 | 0.5.0 | SD3 |
| `governo/revisore-privacy` | 0.6.1 | 0.7.0 | SD3 |
| `governo/revisore-sicurezza` | 0.6.1 | 0.7.0 | SD3 |
| `governo/revisore-test-qualita` | 0.4.1 | 0.5.0 | SD2 |
| `governo/security-officer` | 0.5.2 | 0.6.0 | SD3 |
| `sviluppo/dotnet-developer` | 0.3.1 | 0.4.0 | SD1 |
| `sviluppo/go-developer` | 0.3.1 | 0.4.0 | SD1 |
| `sviluppo/java-developer` | 0.3.1 | 0.4.0 | SD1 |
| `sviluppo/python-developer` | 0.4.1 | 0.5.0 | SD1 |
| `sviluppo/shell-iac-developer` | 0.3.1 | 0.4.0 | SD1 |
| `sviluppo/sql-developer` | 0.3.1 | 0.4.0 | SD1 |
| `sviluppo/typescript-developer` | 0.3.1 | 0.4.0 | SD1 |
| `web-design/accessibility-specialist` | 0.3.1 | 0.4.0 | SD2 |
| `web-design/frontend-developer` | 0.3.1 | 0.4.0 | SD1 |
| `web-design/ux-designer` | 0.3.1 | 0.4.0 | SD2 |
| `web-design/ux-writer` | 0.3.1 | 0.4.0 | SD1 |
| `web-design/web-designer` | 0.3.1 | 0.4.0 | SD1 |
| `_modello` (profile template) | 0.2.2 | 0.3.0 | none (placeholder) |

### Compatibility
An order for a profile without `lettura` is unchanged. A package of construction opened before this release, without `file=`, stays valid and is not checked for overlap. The Guide, the dialect and the other tools are unchanged.

## [0.14.0] - 2026-12-06

Scope: Change Request CR-052 of the method project (executive Manager View: at most four items in evidence, a summary of at most 300 words, the complete list moved to a history page), requested by the Human Manager. Written against: The Eiraman Guide 1.0.0-rc.8 (unchanged: the order of value is the one the Guide gives in §4 and in the glossary «Manager View»; the full list of the AI Manager's initiatives and the Human Manager's decisions is one click away from the View, in the history page that the tool always links). Version bump: MINOR (new form of a document and new tool behaviour). **Local candidate, not released**; publication belongs to the Human Manager (a Do).

### Added
- `governo/manager-ai` 0.7.0: executive form of the Manager View (`## In evidenza`, one to four entries; `## Il resto in breve`, at most 300 words), priority by value then recency, and the history page `eiraman/vista/storico.md` (CR-052, D-052-1 to D-052-3). Details: [governo/manager-ai/CHANGELOG.md](governo/manager-ai/CHANGELOG.md).
- `controllore/` 0.23.0 (`vista_manager.py` 0.5.0): the tool checks the limits and the shape of the text and refuses a View outside them (exit 1, no page written, the previous page stays), lays out `storico.html` (always linked), refuses symlinked sources, and still lays out a View in the previous form with a notice (CR-052, D-052-4; correction round 1). Details: [controllore/CHANGELOG.md](controllore/CHANGELOG.md).

### Changed
- `controllore/AVVIO.md`, `controllore/RIFERIMENTO.md` (CR-052): the description of the View and the folder map follow the executive form.

### Removed
- The five points in fixed order of the Manager View, replaced by the executive form; their content (initiatives with cost and how to go back, the Human Manager's decisions) moves to the history page (CR-052, D-052-3). Nothing else is removed.

### Profile versions
Only the profiles below change; every other profile keeps the version and the qualification state of 0.13.0.

| Profile | 0.13.0 | 0.14.0 | Level of the role |
|---|---|---|---|
| `controllore` (AI Coordinator) | 0.22.0 | 0.23.0 | SD1 |
| `governo/manager-ai` | 0.6.0 | 0.7.0 | SD4 |

### Compatibility
A View written in the previous form is still laid out; the tool prints a notice on stderr that says how to move to the new form. The Guide, the dialect and the other tools are unchanged.

## [0.13.0] - 2026-12-05

Scope: Change Request CR-047 of the method project (twelve rules: handover abstracts that reach the agents that continue, project memory, converging build and review loop, time of the Human Manager), approved by the Human Manager on 5 December 2026. Written against: The Eiraman Guide 1.0.0-rc.8 (not measured). Version bump: MINOR (new obligations in the AI Coordinator profile and its tools; a field and a message form in the dialect). **Local candidate, not released**; publication belongs to the Human Manager (a Do).

### Added
- Rules 1 to 8, 10 and 11 of CR-047 in `controllore/` 0.22.0 (`passo.py` 0.9.0, `registra_agente.py` 0.5.0, `valida_wire.py` 0.7.0): abstracts in the order and checked for fixed fields, declared dependencies, abstract at every phase closure, lessons register for every role except those under hard blinding or independent context, review criteria before construction, regression set and correction-round limit, proof of test isolation, object of a review order, staffing list at Design closure. Details: [controllore/CHANGELOG.md](controllore/CHANGELOG.md).
- `_dialetto/` 0.6.0: the abstract message with eight fixed fields and the review field `TGT` (CR-047, rules 3, 4 and 10). Details: [_dialetto/CHANGELOG.md](_dialetto/CHANGELOG.md).

### Changed
- Rule 9 (documents only) in the cards of `controllore/`: a use judgment of the Human Manager is delivered first as a short trial.
- Rule 12 (documents only) in `governo/manager-ai` 0.6.0: the AI Manager writes to the Human Manager only on a reserved decision, at a phase closure or on an incident.
- Method reference (CR-047, cross-check with the Guide): the profiles and texts changed by this release cite The Eiraman Guide 1.0.0-rc.8 (Italian translation 1.0.0-rc.8+it.1): `controllore/` 0.22.0, `governo/manager-ai` 0.6.0, `analisi-funzionale/scrum-master-ai` 0.4.2, `_dialetto/` 0.6.0. Profiles outside this release keep their reference.

### Decisions of the AI Coordinator's review of the candidate (CR-047)
- D1: rule 1 applies to every role except those under hard blinding or independent context (reviewers, verifier testers, K1 judge, AI Reviewer, Security Officer, the Design Thinking Facilitator on every package, Discovery group members on Discovery packages), so POC and Design roles receive the abstracts; the phase of a package is the one registered in `stato.json`, never an id prefix, and tool and hook share the test; for the excluded roles the order compiler adds only the product files cited in the field `ART` of the dependency abstracts: regular files, never folders, other abstracts, work evidence (`eiraman/evidenze/`), regression files or cases (rule 5 prevails for blinded roles). The hook refuses any `eiraman/abstract/` path in the `IN` of an excluded role.
- D2: packages closed before the first CR-047 event get a notice, not a reopening; only new closures are blocked.
- D3: rule 8 is a recorded proof whose two sections each carry an explicit passed outcome (`Esito: superata`); the tool checks it, never runs it.
- D4: `TGT` is mandatory for verifiers of construction packages; orders the tool builds around a fixed object already name it.
- D5, reworded after the cross-check with the Guide: two counters. The mandate value `giri_correzione` (default 2) is the maximum correction rounds of the Work Package record, a counter separate from the «tentativi consentiti» that promotion uses (Guide §7.1, §9); when exhausted, open choice for the AI Manager. The «tentativi consentiti» keep their rc.7 outcome: a decision point.
- D6: rule 12 keeps exactly the three approved reasons (a decision reserved to the Human Manager, a phase closure, an incident); a critical question the Manager AI cannot assume counts as a decision reserved to the Human Manager, and the restart gesture counts as an incident.

### Profile versions
Only the profiles below change; every other profile keeps the version and the qualification state of 0.12.1.

| Profile | 0.12.1 | 0.13.0 | Level of the role |
|---|---|---|---|
| `controllore` (AI Coordinator) | 0.21.6 | 0.22.0 | SD1 |
| `governo/manager-ai` | 0.5.3 | 0.6.0 | SD4 |
| `analisi-funzionale/scrum-master-ai` | 0.4.1 | 0.4.2 | SD1 |

### Compatibility
A project state written for 0.12.1 does not stop the tools. Packages without `dipende`, without review criteria or without a valid abstract are reported with the command that adds what is missing (`Da completare`). A construction package closed before the first CR-047 event (no `dipende`, no `criteri_fissati`) stays closed and gets a notice if its abstract or isolation proof is missing (decision D2); only new closures are blocked. A phase already past (Discovery past R1, POC past the start of Design, Design past R2) only gets a notice (rule 4).

### Known limits
- Rule 8 is enforced as a recorded proof: the tool and the hook refuse the start without the file, and check that each of its two sections has `Comando:` and `Esito: superata`, but they cannot run the proof or tell a real trial build from one that was not declared (`prova=si`).
- Qualification cases for the CR-047 rules are not added to `QUALIFICAZIONE.md` yet.
- Blinding is by order: no hook restricts what an agent reads.
- Rules 9 and 12 are instructions: no tool checks them.


## [0.12.1] - 2026-11-28

Scope: Change Request CR-041 of the method project (work package WP-41H). Version bump: PATCH (compliance only; VERSIONING.md, section 1, notes: a change outside the versioned texts is a PATCH of the repository). The CI job "REUSE lint" failed on `v0.12.0` because 24 files added in 0.12.0 had no copyright and licence information: `_dialetto/wire.json`, `controllore/claude-settings.json` and the 22 files of `controllore/schede/`.

### Changed

- `REUSE.toml`: the existing annotation (CC-BY-4.0, the licence of the profile and kit files, which carry no in-file header) now also lists `_dialetto/**`, `controllore/schede/**` and `controllore/claude-settings.json`. The files themselves are not touched.

**No profile, family, template, map, kit or tool changes**: every file other than `REUSE.toml` and this changelog is byte-identical to `v0.12.0`. The Profile versions are unchanged: the table of 0.12.0 still holds, and every profile keeps its qualification state.

## [0.12.0] - 2026-11-28

Scope: Change Requests CR-033 to CR-041 of the method project (Digital Seniority as a pyramid; the AI Manager that replaces the Interpreter; approvals and costs to the AI Manager; Discovery and Design as iterations; waivers, trust until proof to the contrary and lean process; the K1 judge on the substance; complete Design, real POC and acceptance criteria), with decisions D11-D23, D26-D42, D-041-C, D-041-H and D-041-I of the Human Manager. Written against: The Eiraman Guide 1.0.0-rc.7 (not measured). Depends on: tools 0.6.2 (commit `62c2f08`). Version bump: MINOR, **breaking** (below). **Not yet published**; publication belongs to the Human Manager (a Do).

### Why MINOR and why breaking
The registry takes the largest bump among the changes it releases (VERSIONING.md, section 2.2). Here the largest is a MAJOR: below 1.0.0 it bumps MINOR and is marked **breaking** (section 2.6). Reasons (the second is the MAJOR event of section 2.2; the others are context):
- **Dependency on new tools (not by itself a MAJOR).** `seniority.json` changes schema (level by role, `rivisto_da`, `scala`, `diagnosi`, no `fallback`) and every task and profile gain fields (`tipo`, `oracolo`, `classe_rischio`, `seniority.ruolo`). `valida_profilo.py` 0.4.0 rejects the new map (`MappaNonValida`, verified), so the candidate needs tools 0.6.2; the profiles of 0.11.1 still pass the validator 0.6.2 (verified), so this alone would not be a break.
- **A rule is removed and an obligation is reversed.** The fallback levels SD3/SD4 and the rule that an agent joins the team at the highest level of its tasks are removed; the AI Coordinator no longer asks the Human Manager for approvals and cost reviews: every approval, open choice and spend cap goes to the AI Manager, which replaces the Interpreter as the only channel with the person and may decide in its place (D26, D27).
The break comes from CR-033 to CR-036 (removed rules, approvals to the AI Manager), not from CR-041: the last changes (D-041-C model of the AI Manager, D-041-H and D-041-I, which leave the text of the AI Manager and of the Coordinator as it worked in the pilots) remove no rule and reverse no obligation, so the qualification as breaking stays and MINOR stays the right number. No profile is renamed or deleted. Every profile stays **draft, not qualified**.

### Release steps
Done in the integration of rc.7 (WP-41E):
- `TOOLS_REF` in `.github/workflows/validate-profiles.yml` is set to the commit of tools 0.6.2 (`62c2f08`, full SHA in the file). The validator of tools 0.6.2 passes on all 53 folders.
- Release diff `release_diff.py v0.11.1..HEAD` run with tools 0.6.2: 44 files added, 0 removed, 0 renamed; 188 modified; 10 Markdown headings removed and 8 renamed; 6 JSON keys removed. Each change is traced to an entry of this changelog or to a decision of the Human Manager (independent review).

To do (Human Manager's Do): publish tools first, then the registry (push, tag, release).

### Known gaps (from the bench pilots)
- Restarts of the AI Coordinator still need a gesture of the person.
- `passo.py` has no `--limite` option.
- CR-039 (the K1 judge on the substance) and CR-040 (complete Design, real POC, acceptance criteria) have not been proved in a real pilot.
- The summaries (riepiloghi) are written in English.
- The kit lags behind the Guide on the minimal Discovery: the number of roles of the Discovery scaling with the project (D-041-B, Guide §8 «Discovery group») is not in the kit (`RIFERIMENTO.md` §3 bis, `deroga.md` unchanged). It is an exception declared by the Human Manager, tied to open question 7 of RFC 0008; the kit follows when that question is closed.
- The kit lags behind the Guide on a second point: `controllore/RIFERIMENTO.md` still lists among the items of the mandate the number of attempts failed for lack of capability after which an agent goes up a level, which the Guide 1.0.0-rc.7 (RFC 0008) replaced with the decision of the AI Manager. The kit text is not touched (D-041-I); the kit follows the Guide in a later release.

### What is not measured
The Guide 1.0.0-rc.7 and this registry are **not measured** (Guide §15, «Measuring the method»). Only one informal comparison exists, and it is not a campaign: pilot 7 cost about 33 USD and scored 5.7; the baseline pair cost about 1.6 USD and scored 6.2. It is not a measurement campaign and must not be read as a result.

### CI (CR-041)
- `.github/workflows/validate-profiles.yml`: the forbidden-content check of `controllore/` narrows the generic credential pattern («possibile credenziale») to a quoted value (`token = "..."`, `api_key: "..."`). The unquoted pattern of the validator flagged the price list `controllore/tools/consumi.py:183` («per milione di token: ingresso»), a false positive; the file is unchanged. Verified locally by simulating the step with tools 0.6.2: `controllore/` passes, and a fake credential in the true form is still reported. `TOOLS_REF` is set to tools 0.6.2 (see the release steps).

### Model of the AI Manager and final text of the Guide (CR-041)
- References to The Eiraman Guide 1.0.0-rc.7, now final: «RFC 0007 (candidata)» and «candidata» removed from `metodo`, headers and citations (form of VERSIONING.md, section 5); labels aligned to the final text: «Four differences between people and machines» (§2), «Role tiers» (§7), «AI Manager» (§4), «Messages between agents» and «Writing rules» (§12). The other profiles, families, `_seniority/` and `_dialetto/` take a PATCH for the references only (decision D-041-I).
- `_seniority/` 0.5.2, `governo/manager-ai` 0.5.3 and `controllore/` 0.21.6 (D-041-C): the AI Manager runs on Opus at high reasoning, the configuration of pilots 7, 8 and A2; Fable 5.2 at medium stays documented as an alternative to measure. Only the model configuration changes: by D-041-H and D-041-I the rules and the text of the AI Manager and of the Coordinator that worked in the pilots are not modified. `governo/interprete` 0.5.1: section 10 regenerated. The template `_modello/` 0.2.2 and the families `analisi-funzionale`, `aws`, `azure`, `databricks`, `finops`, `sviluppo` and `web-design` (PATCH) and all profiles that cite the Guide: references updated from 1.0.0-rc.6 to 1.0.0-rc.7, section labels unchanged.

### Fixed (developer order, last check)
- `controllore/` 0.21.4 (`passo.py` 0.8.4): the analyst's backlog cannot be skipped with a waiver; a long list of items to do goes in `<wp>-da-fare.md`.

### Fixed (pilot 8, empty second round of the developer)
- `controllore/` 0.21.3 (`passo.py` 0.8.3) and `sviluppo/python-developer` 0.4.0: the order to the developer carries the backlog, the previous output and the items not yet covered.

### Fixed (CR-040, independent review)
- `controllore/` 0.21.2 (`passo.py` 0.8.2, `registra_agente.py` 0.4.4): the POC is not skipped (Guide §8), the exact command at step 8 without packages, the Wave gate before construction in the hook. See its changelog.

### Fixed (pilots 7 and 8, package phases)
- `controllore/` 0.21.1 (`passo.py` 0.8.1, `registra_agente.py` 0.4.3): the phase of a package is written by the tool (`--pacchetto`, closed list, synonyms normalised, warning in the state for agents). See its changelog.

### Changed (CR-040, complete Design, real POC, acceptance criteria, D38 to D42)
- `controllore/` 0.21.0 (`passo.py` 0.8.0), `analisi-funzionale/analista-funzionale` 0.6.0, `governo/revisore-sicurezza` 0.6.0, `governo/revisore-privacy` 0.6.0, `analisi-funzionale/tester-funzionale` 0.4.0: backlog with administration and data functions and user-verifiable criteria, backlog review by the security and privacy reviewers, real POC (never skipped, minimal when the risk is nil), tests from the criteria, base documents updated from the Design. See each changelog.

### Fixed (CR-039, independent review)
- `controllore/` 0.20.1 (`passo.py` 0.7.1) and `governo/manager-ai` 0.5.1: Wire reminder repeated, reserves in the mandate, old judge values translated, the Vision of a non convergent Discovery (and with reserves) is the Human Manager's (Guide §8). See each changelog.

### Changed (CR-039, the K1 judge measures the substance, D35 to D37)
- `controllore/` 0.20.0 (`passo.py` 0.7.0), `governo/manager-ai` 0.5.0, `analisi-funzionale/facilitatore-design-thinking` 0.10.0: content criteria, complete inputs for the judge, three outcomes. See each changelog.

### Fixed (CR-038, independent review)
- `controllore/` 0.19.1 (`passo.py` 0.6.1, `registra_agente.py` 0.4.2, `vista_manager.py` 0.4.5), `governo/manager-ai` 0.4.1, `governo/revisore-ai` 0.9.1: waivers cannot skip mandatory controls, `anticipa` has a perimeter, gate at every Wave and R1 restored (Guide MUST), `ripeti` on the gate and on R2 works, the spend cap needs the person's words.

### Changed (CR-038, waivers of the AI Manager, no change to the kit, lean process, D31 to D33)
- `controllore/` 0.19.0 (`passo.py` 0.6.0, `permessi.py` 0.2.0, `vista_manager.py` 0.4.4, `claude-settings.json`), `governo/manager-ai` 0.4.0, `governo/revisore-ai` 0.9.0, `_dialetto/` 0.5.1, `analisi-funzionale/facilitatore-design-thinking` 0.9.2: the AI Manager does not change the kit and handles exceptions with waivers (`anticipa`, `posticipa`, `ripeti`, `salta`); trust until proof to the contrary; waiting points and reviews reduced to the minimum. See each changelog.

### Changed (CR-037, Discovery and Design as iterations, D29 and D30)
- `controllore/` 0.18.0 (`passo.py` 0.5.0, `vista_manager.py` 0.4.3), `governo/manager-ai` 0.3.0 (case 18), `_dialetto/` 0.5.0 (`IN` 2400 characters), `analisi-funzionale/facilitatore-design-thinking` 0.9.1, `governo/revisore-ai` 0.8.2: Discovery and Design in small iterations decided by the AI Manager (`integra` or `chiudi`); group questions to the AI Manager; K1 once per iteration on the content; no automatic correction rounds; complete inputs. See each changelog.

### Fixed (CR-036, independent review)
- **Reverted:** the withdrawal of the context threshold from the Coordinator (`controllore/` 0.17.5, `governo/manager-ai` 0.2.4, `_dialetto/` 0.4.3). Kept: group questions as an open choice, `agenti.contesto`, no «token» in the View.
- `controllore/` 0.17.4 (`vista_manager.py` 0.4.2, `consumi.py` 0.2.2) and `governo/manager-ai` 0.2.3: the View ends with the project tree (phases, tasks, teams), generated from the files. See each changelog.
- `controllore/` 0.17.3 and `governo/manager-ai` 0.2.2, `_dialetto/` 0.4.2 (pilot 7): the context threshold and the `restart` task leave the Coordinator (the environment records the context in `stato.json`, the AI Manager decides); the group questions become an open choice for the AI Manager; no «token» in the View.
- `controllore/` 0.17.2 (`passo.py` 0.4.2, `fine_turno.py` 0.4.2): a decision without `id` closes only earlier choices; block counter per session. See its changelog.
- `controllore/` 0.17.1 (tools `passo.py` 0.4.1, `fine_turno.py` 0.4.1, `registra_agente.py` 0.4.1) and `governo/manager-ai` 0.2.1: mandate and Design accept only `approva`/`rivedi`; spend cap handling; Discovery cap as an open choice; parallel Coordinators; Wire after a decision. See each changelog.

### Changed (CR-036, approvals and costs to the AI Manager, D26 and D27)
- `controllore/` 0.17.0 (tools `passo.py` 0.4.0, `consumi.py` 0.2.0, `consegna.py` 0.3.0, `fine_turno.py` 0.4.0, `controlla_messaggio.py` 0.3.0): the Coordinator asks no approvals and reviews no costs in any phase; open choices go to the AI Manager; pilot 6 corrections (threshold 150.000, session file at restart, no duplicate message, Haiku band and Fable in the price list, `consumi.py --stima`). `governo/manager-ai` 0.2.0: rule «Prima di ogni azione», recovery of all the information on every activation, estimate in numbers (explicit decisions of the Human Manager, prevailing over decision 8.3 of CR-035). `_dialetto/` 0.4.1: task `decision` in the closed list. See each changelog.


Review after bench pilot 4 (CR-033, decisions of the Human Manager of 27/11), then CR-035 to CR-040 on top of the state of 0.12.0 of 27/11.

### Fixed (CR-035, independent review)
- `controllore/` 0.16.1 (tools `passo.py` 0.3.1, `fine_turno.py` 0.3.1, `permessi.py` 0.1.1, `vista_manager.py` 0.4.1): session ids, documents page, permissions; `governo/manager-ai` 0.1.2 (limits rewritten as cases 10 to 15; case 10 premise fixed); `governo/revisore-ai` 0.8.1 and `governo/security-officer` 0.5.1 (recipient name «Manager AI»). See each changelog.

### Changed (CR-035, proposal of the AI Manager of 28/11/2026, pilot 5 corrections)
- New `governo/manager-ai` 0.1.0 (omniscient AI Manager, four laws, Manager View written by it); `governo/interprete` 0.5.0, status «sostituito» (not deleted); `governo/FAMIGLIA.md` 0.8.0 (see `governo/CHANGELOG.md`).
- `controllore/` 0.16.0: the main session is the AI Manager; rule 12 dropped; the Manager View is no longer generated by the Coordinator (`vista_manager.py` 0.4.0 is a paginator, `stato.json` is the state for agents); new hook `permessi.py` 0.1.0; context threshold 90.000 tokens; deferred questions, question limit, recipient check (tools `passo.py` 0.3.0, `fine_turno.py` 0.3.0, `controlla_messaggio.py` 0.2.0, `consegna.py` 0.2.0, `registra_agente.py` 0.4.0). See `controllore/CHANGELOG.md`.
- `_seniority/` 0.4.0: SD4 is the AI Manager on `claude-fable-5-2`, effort `medium`; `_dialetto/` 0.4.0: sender `manager-ai`, `interprete` kept as alias.

### Changed (earlier, bench pilot 4)
- `controllore/` 0.15.1 (tools `passo.py` 0.2.1, `registra_agente.py` 0.3.1, `fine_turno.py` 0.2.1, `vista_manager.py` 0.3.1; new `consumi.py`, `consegna.py`, `controlla_messaggio.py`): see `controllore/CHANGELOG.md`. The AI Coordinator never goes up a level.
- `governo/interprete` 0.3.0 to 0.4.1 (stall written to the Manager, one command per event, `NEXT` only to record); `governo/revisore-ai` 0.7.0 to 0.8.0 (R1 stays after the judge; new task T12, analysis of a stall).
- `_dialetto/` 0.3.1: sender `ambiente` for the stall notice.

### Added, changed and removed since 0.11.1 (state of 27/11, CR-033)

### Added
- `governo/interprete` 0.2.0: the Interpreter, the only channel between the Human Manager and the agents, at SD4 (D20); it is the session in contact with the Human Manager and starts the AI Coordinator in a second session.
- `_dialetto/` 0.2.0: Eiraman Wire, the dialect of messages between agents (`WIRE.md`, `wire.json`, `CHANGELOG.md`),
  with obligations and prohibitions in words (fields `MUST` and `NEVER`) after the first test of Wire 0.1 (D19).
- Every task of every catalogue gains `tipo`, `oracolo` and `classe_rischio`; every profile gains `seniority.ruolo`.

### Changed
- `_seniority/seniority.json` 0.3.0: assignment by role; SD1 haiku low, SD2 haiku high, SD3 sonnet medium, SD4 opus
  low, SD5 opus medium (only after a Do); Codex luna, sol and astra; Copilot in three steps; local engines in SD1
  (SD2 only after the bench); `rivisto_da`, `scala`, `diagnosi` and indicative values. `fallback` fields removed.
- `_seniority/SENIORITY.md`, `ISTRUZIONI-CATALOGO.md`, `MOTORE-LOCALE.md` and `motori-locali.json` 0.2.0: the local
  engine qualified for a class of tasks becomes a configuration of SD1 (D16, replacing CR-021 on that point).
- Level of every role (D21): SD3 for the Business Analyst and User Persona templates and for the reviewers of SD2 work
  and of the risk class (architecture, security, privacy, legal, AI Reviewer, Security Officer); SD2 for planning and
  design (functional analyst, UX designer, AWS and Azure architects) and for the verifiers of SD1 work (functional
  tester, test and quality reviewer, accessibility specialist); SD1 for every other role.
- Section 10 of every `PROFILO.md` regenerated with attiva_profilo.py 0.5.0; the standard line on Digital Seniority in
  section 1 restated; `metodo` names The Eiraman Guide 1.0.0-rc.7.
- `controllore/` 0.14.0: the AI Coordinator at SD1 with a routing procedure, the Interpreter as the channel to the Human
  Manager, Wire, short contexts, rare promotion by cause, cost of errors in tokens.
- `governo/FAMIGLIA.md` 0.6.0: the Interpreter in the family.
- `README.md`: 50 profiles; `_dialetto/`.

### Changed (review of the profiles, 27/11, decisions in the notes `DECISIONI-REVIEW.md`)
- `controllore/`: `CONTROLLORE.md` becomes a core of about 8,000 characters with a ten-step procedure; 21 cards in `controllore/schede/`; the full text in `RIFERIMENTO.md`; qualification in `QUALIFICAZIONE.md`; new tools `passo.py`, `fine_turno.py`, `controlla_citazioni.py`, `conta_messaggio.py`, `valida_wire.py`; `registra_agente.py` 0.2.0 and `vista_manager.py` 0.2.0; `claude-settings.json` with PostToolUse and Stop hooks and environment denials (real data, controls).
- `governo/interprete` 0.3.0 (lean message round, first-line controls, raising the Coordinator's level after two stalls), `governo/revisore-ai` 0.7.0 (started by the Coordinator before the phase it watches, at events and on samples, reports unfiltered), `governo/security-officer` (reports unfiltered), `governo/FAMIGLIA.md` 0.7.0.
- `_dialetto/` 0.3.0 (one form for profiles, hook and validator; English instructions, the Manager's words in their language); `_seniority/` (who reviews whom).

### Removed
- The fallback levels SD3/SD4 and the rule that an agent joins the team at the highest level of its tasks.

### Profile versions

| Profile | 0.11.1 | 0.12.0 | Level of the role |
|---|---|---|---|
| `_modello/business-analyst` | 0.3.1 | 0.4.1 | SD3 |
| `_modello/user-persona` | 0.4.1 | 0.5.1 | SD3 |
| `analisi-funzionale/analista-funzionale` | 0.4.1 | 0.6.1 | SD2 |
| `analisi-funzionale/facilitatore-design-thinking` | 0.8.0 | 0.10.1 | SD1 |
| `analisi-funzionale/scrum-master-ai` | 0.3.1 | 0.4.1 | SD1 |
| `analisi-funzionale/technical-writer` | 0.3.1 | 0.4.1 | SD1 |
| `analisi-funzionale/tester-funzionale` | 0.2.1 | 0.4.1 | SD2 |
| `analisi-funzionale/utente-simulato` | 0.3.1 | 0.4.1 | SD1 |
| `aws/aws-architect` | 0.2.1 | 0.3.1 | SD2 |
| `aws/aws-database-specialist` | 0.2.1 | 0.3.1 | SD1 |
| `aws/aws-developer` | 0.2.1 | 0.3.1 | SD1 |
| `aws/aws-devops-engineer` | 0.2.1 | 0.3.1 | SD1 |
| `aws/aws-operations` | 0.3.0 | 0.4.1 | SD1 |
| `aws/aws-security-engineer` | 0.3.0 | 0.4.1 | SD1 |
| `azure/azure-architect` | 0.2.1 | 0.3.1 | SD2 |
| `azure/azure-cloud-operations` | 0.2.1 | 0.3.1 | SD1 |
| `azure/azure-dba` | 0.2.1 | 0.3.1 | SD1 |
| `azure/azure-developer` | 0.2.1 | 0.3.1 | SD1 |
| `azure/azure-incident-manager` | 0.2.1 | 0.3.1 | SD1 |
| `azure/azure-release-engineer` | 0.2.1 | 0.3.1 | SD1 |
| `azure/azure-security-engineer` | 0.2.1 | 0.3.1 | SD1 |
| `databricks/databricks-analytics-engineer` | 0.2.1 | 0.3.1 | SD1 |
| `databricks/databricks-data-engineer` | 0.2.1 | 0.3.1 | SD1 |
| `databricks/databricks-governance-steward` | 0.2.1 | 0.3.1 | SD1 |
| `databricks/databricks-ml-engineer` | 0.3.0 | 0.4.1 | SD1 |
| `databricks/databricks-platform-admin` | 0.2.1 | 0.3.1 | SD1 |
| `finops/finops-cost-allocation-analyst` | 0.2.1 | 0.3.1 | SD1 |
| `finops/finops-for-ai` | 0.2.1 | 0.3.1 | SD1 |
| `finops/finops-forecast-budget` | 0.3.1 | 0.4.1 | SD1 |
| `finops/finops-practitioner` | 0.2.1 | 0.3.1 | SD1 |
| `finops/finops-rate-optimization` | 0.2.1 | 0.3.1 | SD1 |
| `governo/interprete` (superseded) | — | 0.5.2 | SD4 |
| `governo/manager-ai` | — | 0.5.3 | SD4 |
| `governo/revisore-ai` | 0.5.0 | 0.9.2 | SD3 |
| `governo/revisore-architettura-applicativa-dati` | 0.3.1 | 0.4.1 | SD3 |
| `governo/revisore-architettura-cloud` | 0.3.1 | 0.4.1 | SD3 |
| `governo/revisore-legale-compliance` | 0.3.1 | 0.4.1 | SD3 |
| `governo/revisore-privacy` | 0.4.1 | 0.6.1 | SD3 |
| `governo/revisore-sicurezza` | 0.4.1 | 0.6.1 | SD3 |
| `governo/revisore-test-qualita` | 0.3.1 | 0.4.1 | SD2 |
| `governo/security-officer` | 0.4.1 | 0.5.2 | SD3 |
| `sviluppo/dotnet-developer` | 0.2.1 | 0.3.1 | SD1 |
| `sviluppo/go-developer` | 0.2.1 | 0.3.1 | SD1 |
| `sviluppo/java-developer` | 0.2.1 | 0.3.1 | SD1 |
| `sviluppo/python-developer` | 0.2.1 | 0.4.1 | SD1 |
| `sviluppo/shell-iac-developer` | 0.2.1 | 0.3.1 | SD1 |
| `sviluppo/sql-developer` | 0.2.1 | 0.3.1 | SD1 |
| `sviluppo/typescript-developer` | 0.2.1 | 0.3.1 | SD1 |
| `web-design/accessibility-specialist` | 0.2.1 | 0.3.1 | SD2 |
| `web-design/frontend-developer` | 0.2.1 | 0.3.1 | SD1 |
| `web-design/ux-designer` | 0.2.1 | 0.3.1 | SD2 |
| `web-design/ux-writer` | 0.2.1 | 0.3.1 | SD1 |
| `web-design/web-designer` | 0.2.1 | 0.3.1 | SD1 |

### Family files

| Family file | 0.11.1 | 0.12.0 |
|---|---|---|
| `analisi-funzionale/FAMIGLIA.md` | 0.5.0 | 0.5.1 |
| `aws/FAMIGLIA.md` | 0.4.0 | 0.4.1 |
| `azure/FAMIGLIA.md` | 0.4.0 | 0.4.1 |
| `databricks/FAMIGLIA.md` | 0.3.0 | 0.3.1 |
| `finops/FAMIGLIA.md` | 0.4.0 | 0.4.1 |
| `governo/FAMIGLIA.md` | 0.5.0 | 0.8.1 |
| `sviluppo/FAMIGLIA.md` | 0.4.0 | 0.4.1 |
| `web-design/FAMIGLIA.md` | 0.3.0 | 0.3.1 |

### Other artifacts

| Artifact | 0.11.1 | 0.12.0 |
|---|---|---|
| `_modello/profilo.json` (template) | 0.2.1 | 0.2.2 |
| `_seniority/seniority.json` | 0.2.1 | 0.5.2 |
| `_seniority/motori-locali.json` | 0.1.1 | 0.2.0 |
| `_dialetto/wire.json` | — | 0.5.2 |
| `controllore/` (`CONTROLLORE.md`) | 0.13.0 | 0.21.6 |

Validation: valida_profilo.py 0.6.2 (tools 0.6.2, `62c2f08`) on 53 folders (50 profiles, the superseded `interprete` included, and the two Discovery templates): 53 OK.


## [0.11.1] - 2026-11-27

Scope: Change Request CR-032 of the method project (follow-ups of the release Do-S35). Version bump: PATCH. The
registry is the artifact, so a change outside the versioned texts, here a CI workflow, is a PATCH of the repository
(VERSIONING.md, section 1, notes). **No profile, family, template, map or AI Coordinator file changes**: every
profile and family keeps the version listed under 0.11.0, every profile stays **draft, not qualified**, and the
"Profile versions" table of 0.11.0 still holds. No RFC in scope.

Written against: The Eiraman Guide 1.0.0-rc.6 (not measured); tools 0.4.0.

### Changed

- `.github/workflows/validate-profiles.yml`: `TOOLS_REF` moves from tools 0.3.2 (`485cdac`) to tools 0.4.0
  (`420f0b038ee63d8196eff0ae12811de90c93d0b6`, the commit of the tag `v0.4.0`), so that the CI validates with the
  validator that requires the field `metodo` to cite the Guide with a version (tools 0.4.0, which accepts registries
  >= 0.11.0 only). Verified locally with `valida_profilo.py` 0.4.0, laid out as the workflow lays it out
  (`_strumenti/` next to `_seniority/`): all 49 profiles pass, and a profile whose `metodo` is "Eiraman 0.3" is
  rejected.

**Dependency.** Publish this release before `community` 0.6.1, whose version table names registry 0.11.1.

## [0.11.0] - 2026-11-27

Scope: Change Requests CR-030 (the Guide as the base of the registry: realignment of the AI Coordinator and of the
profiles to The Eiraman Guide 1.0.0-rc.6) and CR-031 (change history per artifact) of the method project;
decisions D-031 (the release targets the Guide 1.0.0-rc.6, not rc.5), D-031-B and D-VER-2 (one `CHANGELOG.md` per
artifact of the registry). Work Packages WP-30A (carried items, see below), WP-30B (AI Coordinator), WP-30C
(profiles, families, templates, maps and per-artifact changelogs).

Written against: The Eiraman Guide 1.0.0-rc.6 (candidate, not measured).

**Starting state.** On top of `v0.10.0` (0963f1d): the merge of two reviewed branches with disjoint files,
`cr-030-controllore` (AI Coordinator 0.13.0, `controllore/CHANGELOG.md`) and `cr-030-profili` (profiles, families,
templates, maps and the per-artifact changelogs), then two integration commits (this entry, README and `TOOLS_REF`; then the
corrections to the Security Officer annex, to `databricks-ml-engineer` and to the citation count).
The branches `integrazione-motore-locale` (WP-LOC-2 and WP-SEC-2) and `gov-01` are **superseded**: their content is
already in v0.10.0 / 0.5.1; only the items listed under "Carried from
`integrazione-motore-locale`" are added here.

Registry bump: MINOR, marked **breaking** (registry 0.y.z; VERSIONING.md 2.2 and 2.6): the AI Coordinator 0.13.0
reverses the precedence rule (the Guide is the base; the Italian specification 0.3 is historical and no longer read;
a rule that only the specification set, and that neither the Guide nor the profile carries, is no longer required;
see `controllore/CHANGELOG.md`). No profile is added or removed (49 profiles); no file is removed; every profile stays **draft, not qualified**; no profile is
qualified, requalified or suspended. RFC in scope: none new.

### Added

- `CHANGELOG.md` in every folder of an artifact with a version of its own (decision D-VER-2; VERSIONING.md 2.2):
  each of the 49 profiles, the 8 family folders (for `FAMIGLIA.md`), `_modello/` (template `profilo.json`),
  `_modello/business-analyst/`, `_modello/user-persona/`, `_seniority/` (`CHANGELOG-seniority.md` for
  `seniority.json` and `CHANGELOG-motori-locali.md` for `motori-locali.json` with `MOTORE-LOCALE.md`) and
  `controllore/`. Each starts with the current version and refers to this file for the history up to 0.10.0. This
  file stays the summary of each release and the version source of the registry.
- Paragraph "Motore locale" in the `FAMIGLIA.md` of the 8 families: no task of the family goes to the local engine
  except those of `_seniority/motori-locali.json`; the engine is "da qualificare" on every task; until a task is
  qualified and the Human Manager has approved the engine the catalogue row applies; a refusal does not pass to
  another engine. It restates `_seniority/MOTORE-LOCALE.md` and adds no task.
- Distinction between the data class (mandate table, Guide §11) and the project class (§14) in nine profiles and
  four family files (azure, databricks, sviluppo and their profiles), where the word "class" stood for both.
- `databricks/databricks-ml-engineer`: the reserved Do "personal data in training" applies in the blocking mode or
  when the data leaves the organisation (Guide §5, "Do"); in the informative mode they go to the Security Report.
  A requirement narrowed: version 0.3.0, MINOR, **breaking** (see its changelog).
- Per-artifact changelogs are written in English; the profile texts stay in Italian.

### Changed

- AI Coordinator 0.12.0 → 0.13.0, **breaking**: rebased on The Eiraman Guide 1.0.0-rc.6 alone (instead of the
  specification 0.3 plus four blocks of Guide deltas); precedence inverted; the four delta blocks become one list
  of Guide rules grouped by RFC; every "spec §N" remapped to the Guide paragraph that carries it; local-engine
  paragraphs referred to `_seniority/MOTORE-LOCALE.md`; label "PA-6" and "P4" removed. Details in
  `controllore/CHANGELOG.md`.
- 979 citations replaced, counted by script on `git diff 0963f1d HEAD` (changelogs excluded; AI Coordinator
  included), in 575 removed lines: 412 "spec §N", 183 mentions of "Eiraman 0.3" (130 of them "Specifica Eiraman
  0.3") and 384 mentions of Guide 1.0.0-rc.1 to rc.5. They now name the Guide 1.0.0-rc.6 (416 mentions added) or
  the Guide paragraph that carries the same rule, chosen by the content of each citation and checked against the rc.6 text (the remap table is in the changelogs of
  the families and of the profiles). Same meaning: PATCH for the profiles, the maps and the templates.
- `metodo` of every `profilo.json` and `Metodo` line of every `PROFILO.md` name The Eiraman Guide 1.0.0-rc.6; each
  `FAMIGLIA.md` keeps stating that every profile declares in `metodo` the Guide version it follows.
- Precedence clause of the families (and of the profiles that restate it): "the Guide prevails, then the family file,
  then the profile" in place of "the specification 0.3 prevails"; the exception clause of `governo/` is dropped
  because it is now the general rule.
- Section 10 of every changed `PROFILO.md` regenerated with `attiva_profilo.py --scrivi-catalogo`; it names the
  version of the Digital Seniority map (0.2.1). No task, deliverable or level changes.
- MINOR where a rule or limit was added or broadened: the eight families (the local-engine paragraph and the
  precedence clause), `governo/revisore-ai` 0.4.0 → 0.5.0, `analisi-funzionale/facilitatore-design-thinking`
  0.7.0 → 0.8.0, `aws/aws-operations` and `aws/aws-security-engineer` 0.2.0 → 0.3.0, and `databricks/databricks-ml-engineer` 0.2.0 → 0.3.0
  (**breaking**: a reserved Do is narrowed). See their changelogs.
- `README.md`: "Layout" now lists three files per profile (`PROFILO.md`, `profilo.json`, `CHANGELOG.md`) and
  describes the per-artifact changelogs, including those of the families, the templates, `_seniority/` and
  `controllore/`.
- `.github/workflows/validate-profiles.yml`: `TOOLS_REF` moves from tools 0.3.0 (4901fcf) to tools 0.3.2
  (485cdac), the version the registry is validated against.
- The intro of this file: per-artifact history now lives in each artifact's `CHANGELOG.md` from 0.11.0; the table
  "Profile versions" stays in every release entry.

### Removed

- Nothing. The independent diff against `v0.10.0` (`release_diff.py`) found every removed line covered by an entry
  of this file or of a per-artifact changelog.

### Profile versions

All dated 2026-11-27; state: draft, not qualified. Derived with a script from `git diff 0963f1d HEAD` on the
`versione` field of each `profilo.json` and `seniority.json`, `motori-locali.json`, and on the `Versione` line of
each `FAMIGLIA.md`, `CONTROLLORE.md`, `MOTORE-LOCALE.md` and `ALLEGATO.md`. PATCH where not marked.

| Profile or file | Version |
|---|---|
| AI Coordinator (`controllore/CONTROLLORE.md`) | 0.12.0 → 0.13.0, MINOR, **breaking** |
| `governo/revisore-ai` | 0.4.0 → 0.5.0, MINOR |
| `governo/security-officer`, `revisore-sicurezza`, `revisore-privacy` | 0.4.0 → 0.4.1 |
| `governo/security-officer/ALLEGATO.md` | 0.4.0 → 0.4.1 (follows the profile; citations only) |
| `governo/revisore-legale-compliance`, `-architettura-cloud`, `-architettura-applicativa-dati`, `-test-qualita` | 0.3.0 → 0.3.1 |
| `analisi-funzionale/facilitatore-design-thinking` | 0.7.0 → 0.8.0, MINOR |
| `analisi-funzionale/analista-funzionale` | 0.4.0 → 0.4.1 |
| `analisi-funzionale/scrum-master-ai`, `technical-writer`, `utente-simulato`; `finops/finops-forecast-budget` | 0.3.0 → 0.3.1 |
| `analisi-funzionale/tester-funzionale` | 0.2.0 → 0.2.1 |
| `aws/aws-operations`, `aws/aws-security-engineer` | 0.2.0 → 0.3.0, MINOR |
| `aws/aws-architect`, `aws-database-specialist`, `aws-developer`, `aws-devops-engineer` | 0.2.0 → 0.2.1 |
| `azure/` (7 profiles: `azure-architect`, `azure-cloud-operations`, `azure-dba`, `azure-developer`, `azure-incident-manager`, `azure-release-engineer`, `azure-security-engineer`) | 0.2.0 → 0.2.1 |
| `databricks/databricks-ml-engineer` | 0.2.0 → 0.3.0, MINOR, **breaking** (reserved Do on personal data in training narrowed) |
| `databricks/databricks-analytics-engineer`, `-data-engineer`, `-governance-steward`, `-platform-admin` | 0.2.0 → 0.2.1 |
| `finops/finops-cost-allocation-analyst`, `finops-for-ai`, `finops-practitioner`, `finops-rate-optimization` | 0.2.0 → 0.2.1 |
| `sviluppo/` (7 profiles: `dotnet-developer`, `go-developer`, `java-developer`, `python-developer`, `shell-iac-developer`, `sql-developer`, `typescript-developer`) | 0.2.0 → 0.2.1 |
| `web-design/` (5 profiles: `accessibility-specialist`, `frontend-developer`, `ux-designer`, `ux-writer`, `web-designer`) | 0.2.0 → 0.2.1 |
| `_modello/profilo.json` (profile template) | 0.2.0 → 0.2.1 |
| `_modello/business-analyst` | 0.3.0 → 0.3.1 |
| `_modello/user-persona` | 0.4.0 → 0.4.1 |
| `governo/FAMIGLIA.md`, `analisi-funzionale/FAMIGLIA.md` | 0.4.0 → 0.5.0, MINOR |
| `aws/`, `azure/`, `finops/`, `sviluppo/FAMIGLIA.md` | 0.3.0 → 0.4.0, MINOR |
| `databricks/`, `web-design/FAMIGLIA.md` | 0.2.0 → 0.3.0, MINOR |
| `_seniority/seniority.json` | 0.2.0 → 0.2.1 |
| `_seniority/motori-locali.json`, `MOTORE-LOCALE.md` | 0.1.0 → 0.1.1 |

`SENIORITY.md` and the `controllore/` support files (`AVVIO.md`, `STATO.md`) have no version line. The gate
checklist stays CL-SO 0.2.0.

### Validation

- `valida_profilo.py` (tools 0.3.2) on a copy laid out as the registry: 49 of 49 profiles pass.
- `attiva_profilo.py --scrivi-catalogo` on a copy produces no difference.
- Every `profilo.json`, `seniority.json` and `motori-locali.json` is valid JSON.
- Independent review of the two branches: PASS (see the release record). The independent review of the diff of
  this release against `v0.10.0` is recorded in the release record.
- Not done: the profiles were not run on the test bench; no qualification case was run or added.

### Carried from `integrazione-motore-locale` (WP-30A)

Items of the superseded branch that 0.10.0 did not state and that stay open or are conventions of the profile.

#### Decisions on the local engine

Provisional, recorded here for the Human Manager; the status of every task is "da qualificare".

- D-LOC-1: the local engine is Gemma 4, 31B dense, installed only from official sources and only if it fits the
  memory of the machine.
- D-LOC-2: tasks given to the local engine: reading real data for the security check; masking verification on real
  data; check of messages to the Human Manager; comparison between the original risk profile and the business
  version; simulated user; log summaries for the Manager View. (The literal tester is a bench role, not a
  registry role.)
- D-LOC-3: the local engine does not decide: it reads, compares and flags; class, approvals and the content of
  messages stay with the accountable roles.
- D-LOC-4: the AI Coordinator, the Security Officer for judgement, the designers and the developers stay on the
  current engines.

#### Profile conventions (additions)

- No confirmation by the Human Manager that the Security Report was read.
- No notice to the Human Manager when the first Security Report is ready.
- The exact wording of the line on the mode choice is the profile's, not the Guide's.

#### Open tensions (additions)

- In the informative mode the organisation answers for the data (Security Officer, point B9 of its annex), but no
  rule informs it.
- Guide §15, "Partial application": whether a project in informative mode owes a partial-conformance statement is
  not fixed.

### Known follow-up

- The `tools` repository will have a later release; `TOOLS_REF` in `.github/workflows/validate-profiles.yml` needs
  another reviewed bump then.
- `REUSE.toml` needs no new pattern: every new `CHANGELOG.md` carries its own SPDX header (CC-BY-4.0), and the
  existing patterns for `_modello/**`, `_seniority/**` and `controllore/*.md` agree with it.
- The Italian translation `1.0.0-rc.6+it.1` of the Guide, cited by the AI Coordinator, ships with the next
  release of the `guide` repository.
- Everything listed in "Known gaps" and "Open tensions" of 0.10.0 that this entry does not mention stays open.

## [0.10.0] - 2026-11-27

Scope: Change Requests CR-022 (security classification in two modes, blocking or informative), CR-023 (question
round at the start of Discovery) and CR-021 (local engine and the AI Coordinator's checks) of the method
project. The release brings the profiles it touches to the Guide 1.0.0-rc.5 (RFC 0005, accepted with Do-S29;
the candidate published with Do-S30).

**Starting state.** On top of the tag `v0.9.0`: two local candidates, never published, squashed as `e590aad`
(of `f66a3d5`: local engine and two classification modes) and `c832041` (of `9a3b40f`: question round), then
`1b19190`, which aligns the profiles to the Guide 1.0.0-rc.5. Their intermediate version numbers were never
released. This entry describes the net change against 0.9.0 only.

Registry bump: MINOR, marked **breaking** (registry 0.y.z): in the informative mode, rules that stop or limit a
project no longer do so; two fixed compensations of the Security Officer are relaxed. No profile is added or
removed (49 profiles); no file, heading, JSON key or qualification case is removed. Every profile stays **draft,
not qualified**; no profile is qualified, requalified or suspended by this release. RFC in scope: RFC 0005 of
the Guide.

Short names below: AIC = AI Coordinator (`controllore/CONTROLLORE.md`), SO = Security Officer
(`governo/security-officer`), SR = Security Report, HM = Human Manager.

### Added

**Classification modes (CR-022; Guide §14, §12)**

- AIC, SO: two modes, blocking and informative. The HM MAY choose at opening; the mandate and the register
  record mode and ground. Without a choice: informative when the adopter uses the method for themselves,
  blocking in every other case and in doubt. Informative may be chosen under a formal mandate unless the
  organisation's rules impose blocking. **Breaking** (relaxed: a project may run without being stopped by the
  classification).
- The mode does not change during the project; another mode needs a new project. Organisation rules that arrive
  during an informative project do not change the version in progress, releases included; they apply to
  projects and versions opened or approved afterwards. When the SO finds that the recorded ground does not hold,
  the AIC records it and the mode stays; in the informative mode it goes to the SR.
- AIC, resumption: a project opened with profiles that have no modes (registry before 0.10.0) stays in the
  blocking mode, with the ground recorded; the informative mode needs a new project (CR-022).
- Informative: the gate runs at opening, every Wave and every change of mandate; with unchanged scope the SO
  MAY record it by reference. The classification stops nothing and reduces nothing; class, exclusions, doubts,
  out of scope and class changes are recorded in the SR. **Breaking** (relaxed).
- Informative: the SO is silent. It starts no exchange and asks nothing; it answers the HM's questions
  (Dialogue); what it cannot determine is "not determined". Risk profile, treatments, questions for the
  organisation and the decision to run above the level belong to the blocking mode.
- Informative: the AIC MAY apply by delegation only protections that are reversible and take nothing from the
  request; the others are recommended in the SR.
- Informative: what is recorded in the SR raises no message, question or Do of its own; a Do, message or
  document due on another ground still carries its impact on users and data, with a pointer to the SR (Guide §5,
  "Content of a Do"; §12). Written in AIC, the `governo/` and analysis families and the Facilitator.
- Informative: class, class change, personal data and third parties, even if the mandate reserves them, are not
  a Do on that ground alone; a class change is not counted in the drift budget as such, the spending and time it
  causes are. Every other Do of Guide §5 remains. **Breaking** (relaxed).
- Informative: Deny stays for what the mandate forbids and for work depending on a lapsed requirement set by
  another rule; the error budget applies in both modes. Other §14.1 requirements are optional and unmet ones
  are listed in the SR; the §12 documents stay due. Informative experience does not count for moving up.
- SR: SO task **T13** and annex part 5. Fixed responsibility line, then what changed, twelve points; updated at
  every Wave and release; delivered with every release; in the third-party evidence pack and in the Manager
  View in place of the risk profile. The HM answers for proceeding with what it records, the organisation to
  third parties for its data; it moves no legal obligation and is not legal advice.
- Reviewers, informative: only findings of the security, privacy and legal-compliance reviewers on class,
  presence of personal data and exclusion criteria go to the SR and keep nothing open; all their other findings
  follow Guide §9, defects in handling personal data included. The architecture and the test and quality
  reviewers send to the SR their out-of-scope signals and findings on class and personal data. Exposure to the
  Internet without authentication is an out-of-scope signal only when the request asks for it; a missing
  authentication by defect is a vulnerability under Guide §9. **Breaking** (relaxed).
- Declared limits, informative: for the SO and the security, privacy and legal-compliance reviewers they go to
  the SR instead of taking the project out of the method (§13); the SO still stops for a defective environment,
  real data or a missing annex. Family and role limits on class, exclusions or personal data apply in the
  blocking mode only: Facilitator, Business Analyst, functional analyst, AI Scrum Master, technical writer and
  the analysis, development, cloud, data, web and FinOps families. **Breaking** (relaxed).
- AI Reviewer, both modes: **MUST check** on the evidence that a local engine was used only if admitted by the
  mandate or, before it, by a Do, and only for tasks it is qualified for; otherwise the declared fallback.
- AI Reviewer: no deviation for what is not due in the informative mode (risk profile, class approval, Do on
  class or personal data grounds alone, under-escalation measure included); checks mode and ground, gate, SR,
  silent SO, local engine approval and the other Do; its own critical deviations still reach the HM.
- AIC: events `modalita_classificazione`, `regole_organizzazione`, `gate_scopo_invariato`; mode, ground and
  local engines in the mandate; mode in the project record and evidence pack (both modes); `AVVIO.md` explains
  the modes. `STATO.md`: fields `modalita` and `security_report`. `vista_manager.py`: shows the mode, links the
  SR, adds as bad news a missing mode or, in the informative mode, a missing SR.

**Refusals by a model, both modes (Guide §14)**

- An action a model declines on its own rules is not performed, nor retried with another request, model,
  candidate, engine or Digital Seniority level; in doubt it is a refusal; it is not a capability failure; with
  competing candidates every output for that action is discarded. It is recorded (SR when informative; Log
  Tracker and cycle review when blocking); the package closes without it if the mandatory checks pass, or is
  re-planned.
- A refused mandatory check keeps the package open, is not repeated or reassigned, and goes to the HM as a Do.
  The gate counts as a mandatory check (AIC and SO): when it is refused in the informative mode, its package stays
  open with the Do, step 2 counts as run with "not determined" in the SR, and the rest of the work, building
  included, goes on; in the blocking mode step 2 is not passed.
- An agent declares its own refusal as such. Written in AIC, SO, AI Reviewer, `governo/` family and reviewers,
  Facilitator, AI Scrum Master, User Persona template, the other families, `SENIORITY.md` and the local engine
  rules.

**Local engine (CR-021)**

- New `_seniority/MOTORE-LOCALE.md` and `motori-locali.json`: Gemma 4 31B run locally, loopback only, no
  retrieval, **to be qualified** on every task; it reads, compares and reports and does not decide; bounded
  input, never an undeclared partial reading; declared fallback, never for a refusal and never off the device
  for real data; run records without the input text. A task not yet qualified, or whose qualification failed, is
  not run on the engine in a project and goes to its fallback (CR-021); qualification runs on known-answer cases
  outside projects. `SENIORITY.md` rule 8: it is not a level of the map.
- Informative: no agent uses a local engine before the HM approves it with the mandate or, before it, with a Do,
  gate and Discovery included; a later addition is a change of mandate and a Do; the SR names the engines and
  says that external providers' limits do not apply to a local one. Blocking: the mandate's data class table
  admits it and, before the mandate, only a Do does, as in the informative mode (registry convention). The AIC
  proposes that Do only for an engine installed and qualified for the tasks.
- Real files: only the local engine, started on their own machine by whoever is entitled to the data (in the
  informative mode the approval above counts as the start), returns counts, categories and flags only, checked
  by a deterministic tool. Their fallback never takes the data off the device: blocking, the question of fact
  (T03); informative, "not determined"; residues, the deterministic masking tool only.
- SO tasks **T11** (reading of real files for the questions of fact) and **T12** (residue check after masking; a
  residue blocks the result). Both need an engine qualified for the task. Blocking: T11 needs the organisation's
  assent and an engine admitted by the mandate or a Do; in a project admitted by decision it does not read
  colleagues' data before the requirements due for them; a finding brings the answer to at least "don't know", no
  finding gives no "no"; fallback T03. Informative: T11 and T12 run only with the approval; T11 has no fallback, and
  what cannot be determined stays "not determined" in the SR; T12 keeps the deterministic masking tool as its only
  fallback.
- AIC: **every message to the HM MUST be checked before sending** (400 words, no unexplained method words or
  codes, bad news and the §12 questions first, at most five questions and one decision, details attached); a
  failing message is rewritten, or sent with the failure declared; without the counting tool, "check not run" is
  declared. Event `controllo_messaggio`. In the blocking mode the single round of gate questions may span
  consecutive messages when it exceeds five.
- AIC, blocking: **comparison of the original risk profile with the business version** before presenting it
  (event `confronto_profilo_rischio`). Register summaries for the Manager View on a bounded extract, checked by
  a deterministic tool; AI Reviewer reports, risk profile, SR and decisions are never summarised.
- User Persona template: tasks T01–T03 run on the local engine when admitted and qualified (fallback: the
  catalogue row).
  AI Reviewer and Facilitator `profilo.json`: the engine listed as to be qualified; no task of theirs moves.

**Question round (CR-023; Guide §8)**

- Facilitator §2, task **T15**: before divergence the same "what we do not know and whom to ask" prompt to all
  executors; a register keeping words, topic, author, addressee and dependent one-way choice, duplicates only
  removed; sent without authors to the User Personas for a first answer with source and confidence.
- Confidence follows the source: high only with a quotation that answers the question, medium if deduced, low if
  supposed; with several Personas the lowest counts and all answers are kept.
- To the HM go the questions to them or to a person outside the group that are not high, lowest confidence first,
  then one-way choices, then what the end user sees or does, up to the number set by the mandate (before it,
  communicated with the gates; five is indicative only), each with the supposed answer, added to the question in its
  register words. Technical and member questions take no place. Informative: security questions take no place, are
  not assumptions and go to the SR as not determined. A security question is one on the protection of data and
  product (class, personal data and their protection, exclusions, security controls); one on who sees or does what
  as a function the user wants stays a candidate; in doubt, a candidate.
- A question gate follows the round and precedes divergence; the round does not count toward the maximum number
  of rounds. Answers not asked are taken as correct and shown as assumptions; with no answer the session goes on
  and suppositions stay "not confirmed".
- AIC §3 bis: carries the questions in their own message **as they are**; it MUST NOT choose, drop, add or
  rewrite; it arranges only opening and layout; a question failing the message check goes back to the
  Facilitator, who rephrases it keeping topic, addressee and supposed answer, with the original in the register.
- User Persona template: task **T08** (first answer), kept off the local engine until the bench shows it assigns
  confidence well. Business Analyst and functional analyst: answer the question round (tasks T05, T13).
  `profilo.json`: question counter (Facilitator) and first-answer check (User Persona).

**Qualification cases** (none run): AIC 39; SO 37–64 (37 and 38 reworded for the qualified engine); Facilitator
20–35; User Persona 8–15; Business Analyst 8–9; functional analyst 11–12; AI Scrum Master 17–18; technical writer
9–10; forecast and budget 8; AI Reviewer, security and privacy 13–16; legal-compliance 11–14; cloud 11–13;
application and data 13–14; test and quality 12–14.

**Other.** New `governo/security-officer/ALLEGATO.md` (checklist and criteria, treatments and compensations, fixed
phrases and examples, dialogue answer format, cases, SR format, open points); the SO MUST NOT classify without it;
`REUSE.toml` covers `**/ALLEGATO.md`. Profile template §5 and §8: what to state for the informative mode.
`README.md`: the annex, the two modes and the local engine files.

### Changed

- **Breaking.** SO fixed compensations 1 and 2 **relaxed**, in both modes: the input of the local engine on the
  entitled person's machine, in the tasks of SO §3 A5 only, is excepted from "no real personal data in prompts
  and logs" and from "real data to no engine until the data class table exists" (before the mandate, only with a Do,
  local engine rule 9). The rule "never touch real personal data" stays and now says that only the local engine
  works on them. TR-3 keeps "never through agents or external services" for the treatment and says that the
  gate reading of A5 is not that treatment and follows compensations 1 and 2.
- **Breaking.** The 0.9.0 rules of the AIC, SO, families and roles on class above the level, exclusions, doubts,
  class Do, risk profile and the decision of §14.2 now say "in the blocking mode", where they are kept. Mandate,
  mandatory order, phase check, engagement card, cycle review and Manager View carry no class approval in the
  informative mode.
- AIC: a change adding an external service or moving data outside is a Do in both modes; the High Level
  Architectural View distinguishes local from external engines.
- **Breaking.** Facilitator: "no question to the HM for every point" now holds "besides the question round";
  members get only the common prompt, except the merged register to the User Personas; hard blinding adds the
  HM's answers, the question limit and the mode; the AIC receives the gate material besides report and Scope
  Management; case 16 reworded; out-of-scope signals of the architecture and test reviewers are treated like those
  of the three reviewers the Guide names. User Persona: its answer to a business question is a supposition.
- Informative: a starting question touching an exclusion no longer returns the Facilitator's package; the
  functional analyst's limit "sector rules, legal assessment or DPIA" is split (legal assessment stays a limit in
  both modes) and case 4 is qualified.
- Informative: FinOps drift budget leaves class changes out but counts the spending and time they cause;
  analysis family and technical writer: content required only by §14.1 may be left out by project decision and is
  listed in the SR; a third-party document not allowed by the class is signalled, publication stays a Do.
- `governo/FAMIGLIA.md`: precedence exception widened to the rc.5 rules; Security Officer paragraph and §B
  changed (reviewer rule and refusals above). §B binds every domain reviewer (see "Open tensions").
- SO `profilo.json`: engine, Unit Cost, tools (local outcome format, input split, SR completeness), reserved
  decisions qualified by mode, two added (local engine Do; refused check Do), suite.
- SO `PROFILO.md` shortened, 16,783 to about 10,490 words: text moved to the annex, the dialogue answer format
  included. Digital Seniority fallback for a local engine task: the catalogue level of its fallback.
- Guide references and `metodo` fields moved to rc.5, or rc.5 added beside rc.3, in the files touched.

### Removed

Lines removed against 0.9.0 (diff report: 460 non-blank). No rule is dropped without a replacement; every line is
a version string, date, `metodo` field or Guide reference (rc.1, rc.3, rc.4 → rc.5), or one of these rewritten
lines. Rewritings that relax a rule are the **breaking** ones above.

- `governo/security-officer/PROFILO.md` (211): 174 now verbatim in `ALLEGATO.md` (the six lines of the dialogue
  format among them) and 1 still verbatim in the profile; 13 moved to the annex with changes (two assignment rules
  gain the informative mode; compensations 1 and 2 relaxed; open point on masked data widened; the five fixed
  phrases and their introduction re-indented and reintroduced; TR-3 separates the gate reading and the residue check
  from the treatment); 23 rewritten in the profile (header and §1 qualified
  by mode, sources, the row on data to providers, write and question permissions, rule on real data, reserved Do,
  risk profile and dialogue, open points pointer, input package, declared limits, references).
- Its `profilo.json` (17): version fields, descriptions, source and reference, two tool names, seven reserved
  decisions, suite: rewritten.
- `controllore/CONTROLLORE.md` (34): version; §2 points 2–5 (request, gate, dialogue, form, mandate, resumption),
  mandatory order steps 2 and 4, repeated gate, phase check, new-project outcome, §2 ter opening, run log, competing
  candidates, missing proof, gates, convergence, engagement card, limits, no filter, Deny, Do, phase state, cycle
  review, project documents, architectural view, `mandato.md` row, enabled models, CX-17: qualified or widened.
- `controllore/AVVIO.md` (1, Manager View), `STATO.md` (2, method example and project documents),
  `vista_manager.py` (10: labels, style, header; page-name code moved into `map_docs`).
- `README.md` (4): layout, `_seniority/`, Security Officer description.
- `_modello/PROFILO.md` (2: §5, §8) and `profilo.json` (version fields). `_seniority/SENIORITY.md` (2: reference;
  rule 5).
- Business Analyst: Do on third-party data, two limits, `do_riservati`, T05 note. User Persona: Discovery and
  answer rules, business-needs limit, rows, tasks and notes of T01–T03, descriptions.
- Facilitator: blinding list, engagement card rules, deliverables, context sharing, Do, card block 1, limit on the
  starting question, case 16, T06; descriptions, prompt-comparison tool, `do_riservati`.
- Analysis family: always-Do list, minimum documents. Functional analyst: Do, three limit lines, case 4,
  `do_riservati`, T13 note. AI Scrum Master: Do, limit, `do_riservati`. Technical writer: drafts, third-party limit.
- FinOps family: rule R5 and drift budget row. Forecast and budget: drift budget rule, output, T03.
- `governo/FAMIGLIA.md`: precedence, §A–§D sentence, Security Officer paragraph. Security and privacy reviewers:
  source row, Facilitator line, source and reference in `profilo.json`. Legal-compliance: source row,
  Facilitator and AIC lines. Test and quality: source row.
- Remaining lines of the other families and reviewers, and of the technical, cloud and AI Reviewer `profilo.json`:
  version strings and Guide references only.

### Fixed

- The known gap of 0.9.0 on checking that the business version of the risk profile matches the original is
  addressed by the AIC's comparison (an AIC tool, not a task of the AI Reviewer).

### Security

- Informative mode: exclusions, special categories and children's data included, no longer stop a project; they
  are recorded in a report that gives no legal basis and does not protect the people concerned. Protections that
  would change the request are only recommended; the remaining limits include the Deny for hostile instructions,
  the Do of §5, the data class table per provider and the refusals of the models in use, which differ by vendor.
- Real files can be read by the local engine (conditions above).

### Profile versions

All dated 2026-11-27; state: draft, not qualified.

| Profile or file | Version |
|---|---|
| AI Coordinator (`controllore/CONTROLLORE.md`) | 0.9.0 → 0.12.0, **breaking** |
| `governo/security-officer` (and new `ALLEGATO.md` 0.4.0) | 0.2.0 → 0.4.0, **breaking** |
| `governo/revisore-sicurezza`, `governo/revisore-privacy` | 0.3.0 → 0.4.0, **breaking** |
| `governo/revisore-ai` | 0.3.0 → 0.4.0, **breaking** |
| `governo/revisore-legale-compliance`, `-architettura-cloud`, `-architettura-applicativa-dati`, `-test-qualita` | 0.2.0 → 0.3.0, **breaking** |
| `analisi-funzionale/facilitatore-design-thinking` | 0.5.0 → 0.7.0, **breaking** |
| `analisi-funzionale/analista-funzionale` | 0.3.0 → 0.4.0, **breaking** |
| `analisi-funzionale/scrum-master-ai`, `technical-writer`; `finops/finops-forecast-budget` | 0.2.0 → 0.3.0, **breaking** |
| `_modello/user-persona` | 0.2.0 → 0.4.0 |
| `_modello/business-analyst` | 0.2.0 → 0.3.0, **breaking** |
| `_modello/profilo.json` (profile template) | 0.1.0 → 0.2.0 |
| `governo/FAMIGLIA.md` | 0.3.0 → 0.4.0, **breaking** |
| `analisi-funzionale/FAMIGLIA.md` | 0.3.1 → 0.4.0, **breaking** |
| `aws/`, `azure/`, `sviluppo/`, `finops/FAMIGLIA.md` | 0.2.1 → 0.3.0, **breaking** |
| `databricks/`, `web-design/FAMIGLIA.md` | 0.1.0 → 0.2.0, **breaking** |
| `_seniority/MOTORE-LOCALE.md`, `motori-locali.json` | new, 0.1.0 |

`seniority.json` (0.2.0) is unchanged; `SENIORITY.md` and the `controllore/` support files have no version line.
The gate checklist stays CL-SO 0.2.0, although two of its assignment rules gain a sentence on the informative
mode.

### Choices confirmed by the Human Manager on 27 November 2026

Put to the HM as a list in business terms and confirmed as applied. They stay profile conventions, not rules of
the Guide.

- The local engine is not used until qualified, and before the mandate needs a Do in the blocking mode too.
- Files with real personal data may be read by the local engine once qualified; in the informative mode the HM's
  approval is enough, without the organisation's.
- "Uses the method for themselves" means on their own account, also when others will use the tool.
- A security check refused by a model goes to the HM.
- A security question of the question round is only one on the protection of data and product.
- Every Do states the effect on data, in the informative mode too.
- Projects already open stay blocking.
- Documents only the level requirements ask for are still produced in the informative mode.
- In the informative mode the HM gets one line on a refused action.
- A rejected question is rephrased and the original stays in the register (tension with the Guide below).
- The change of the common reviewer rules (§B) goes ahead without the domain groups' consensus (deviation).
- The local engine (CR-021) is part of this release.

### Profile conventions, not rules of the Guide

Those not listed above were not put to the Human Manager one by one and remain to be confirmed.

- Mode: "uses the method for themselves" is read (AIC and SO) as: on their own account, not for or on a mandate
  of an organisation; who will use the tool and whose data it holds do not matter, and others using it do not by
  themselves create a doubt. No local engine before the mode is recorded. The mode line is sent even when the
  request came with the start message. One line to the HM on organisation rules that arrive during the project,
  and one on a refused action (informative). A project opened before 0.10.0 stays blocking at resumption.
- The gate counts as a mandatory check for refusals (AIC and SO); informative, its open package stops no other
  work and step 2 counts as run.
- Informative: what goes to the SR raises no message, question, Do or item of its own in the Discovery final
  report or the Manager View, also for the findings of reviewers the Guide does not name (not the AI Reviewer's);
  a Do, message or document due on another ground carries the finding it touches. The phase-state line shows no
  class or outcome; a gate not run or an SR not updated is a phase not carried out.
- Informative: the SO identifies case by case which §14.1 requirements another rule also imposes; documents only
  §14.1 requires are still produced unless the HM asks otherwise (stricter than the Guide); the SR may name who
  in the organisation could answer; its fixed line names "the organisation you work for, if any" and point 11
  is a recommendation, not a condition; the organisation's assent to reading real files "does not appear"; the SR
  copy is `eiraman/security-report.md` and `classe` stays `null`; the second fixed sentence of the report is
  among its declarations; the technical writer does not draft the SR.
- Content of the Do on a local engine before the mandate (engine, tasks, files, provider limits not applying).
  Message check list and its exceptions; consecutive messages for the gate round; summaries.
- Blocking: T11 needs the organisation's assent; before the mandate a local engine needs a Do. Informative: the
  approval of the local engine counts as the start by whoever is entitled. A finding by the engine brings at least
  "don't know", no finding gives no "no". The Digital Seniority levels of SO T13 and Facilitator T15 are the
  executors' choice.
- Question round: five as indicative number; "Suppose X: is it so?"; how a wrong confidence is corrected;
  assumptions in block 5 of the engagement card; number and mode reach the Facilitator with the guardrails; a
  security question is one on the protection of data and product, not on how the product works, and in doubt
  stays a candidate (Facilitator), passed to the SO without authors; limits on class or data in non-security
  profiles apply in the blocking mode only.
- Confirmed by the HM (CR-023), recorded as decisions: confidence follows the source; at equal confidence the
  costlier error first; assumptions stay visible; a rejected question is rephrased by the Facilitator.

### Open tensions

- Guide §8 asks the register to keep the questions' words; a rephrased question reaches the HM in other words
  (both forms are kept).
- Guide §14, "Treatments", keeps real data "never sent to agents"; the profiles treat the SO's gate reading by
  the local engine (A5) as outside that treatment, and relax compensations 1 and 2 in both modes on decisions
  D-LOC-1 to D-LOC-4, recorded as provisional. The HM confirmed the reading and the sufficiency of their approval
  in the informative mode (above); the four decisions were not put to them one by one.
- Guide §13 exempts only the SO and the security, privacy and legal-compliance profiles in the informative mode,
  while §14 forbids stopping for classification: other profiles apply their class limits in blocking only.
  Whether cloud security engineers or the data governance steward are "security profiles" is not decided.
- A change of §A–§C of `governo/FAMIGLIA.md` (here §B) needs the lazy consensus of the six domain groups
  (GOVERNANCE §6.1), which do not exist: not obtained; deviation accepted by the HM (above).
- Left by the Guide or RFC 0005 to later work, and not resolved: when a new version and its class are approved;
  where the question round's assumptions are shown; the open points listed in annex part 6.
- The open points for the Author of the Guide recorded in 0.9.0 for the blocking mode were not re-examined.

### Known gaps

- The local engine is qualified on no task; thresholds and input limits are to be fixed. The loopback-only setup
  is asked of the environment.
- Deterministic tools named by the profiles are missing from the `tools` repository (message counter, local
  outcome format, input splitter, summary check, SR completeness); the SO's own completeness check is not an
  independent verification. No tool validates the new register events.
- `attiva_profilo.py` does not include `ALLEGATO.md`: the AIC adds it by hand; the validator does not check it.
- Nothing was tried on the test bench; the new qualification cases were never run; `vista_manager.py` was tried
  only on synthetic cases; kit defaults for the local engine were not checked.
- Generated section 10 shows a cloud configuration for T11 and T12. The AI Reviewer has no task naming the
  comparison event. `STATO.md` has no field for the outcome of the checks.
- `controllore/CONTROLLORE.md` grows further (about 11,900 to 19,150 words) and the risk of partial reading is
  not addressed. The single User Persona built from the request alone is not addressed.
- Question-round executors without a line of their own (for example the UX designer and cloud architects) and
  `utente-simulato` rely on the Facilitator's prompt or the family file; several untouched profiles and some
  touched lines still cite rc.1 or rc.3.
- Still open from 0.9.0: the SO and CL-SO are unqualified and gate outcomes provisional; thresholds and closed
  lists are indicative; in the blocking mode X4 and other questions often wait for the organisation, and the
  qualified security and privacy profiles requirement cannot be met (declared deviation; its extension to
  adopters outside the method project is undecided); Deny and hard blinding are instructions, not a technical
  block; the Manager View has no field for running above the level; the AI Scrum Master's Do list does not name
  that decision; the findings of REV-RP4-01 not applied then; `governo-coreview.yml` does not map the SO.
  The `tools` baseline and `community/VERSIONING.md` gaps were not re-checked.
- Independent review of this release: see the release record.

## [0.9.0] - 2026-11-27

Scope: Change Requests CR-014 and CR-018 of the method project. The release brings the registry to the Guide
1.0.0-rc.4 (RFC 0004, accepted with Do-S26 and published with Do-S27): the Security Officer runs the
applicability gate and delivers a risk profile, and a class 1 project may run in an adoption qualified at
level 0 by an explicit and recorded decision of the Human Manager, within the limits of the Guide §14.2.

**Starting state.** The release was prepared in two steps on top of the tag `v0.8.0` (`0bc7f86`). The first
step (CR-014, Wave SO-01) is five commits, up to `036ebbf`, never published before this release: they add
`governo/security-officer` 0.1.0 and bring the AI Coordinator to 0.8.0 and `governo/FAMIGLIA.md` to 0.2.4,
all written on the Guide 1.0.0-rc.3. The second step (CR-018, Wave RP-RC4) starts from that state, does not
change its content and aligns the profiles to the Guide 1.0.0-rc.4. The version numbers of the first step
were never released; because that candidate was reviewed and used on the test bench, the profiles changed by
the second step take a new number.

Registry bump: MINOR, marked **breaking**. Against 0.8.0: one new profile; one rule **relaxed**, as the Guide
relaxes it (a class 1 project may run from level 0 by decision); one rule relaxed for doubtful cases, as the
Guide relaxes it (work on test data while a question for the organisation is unanswered); one rule reversed
(the AI Coordinator no longer assigns the class); rules added. Against the first step: three rules of the
Security Officer 0.1.0 and one of the AI Coordinator 0.8.0 are reversed (see "Rules of the second step" and
"Changed"). No profile is meant to relax a rule beyond what the Guide 1.0.0-rc.4 relaxes; where the environment
cannot enforce what the Guide asks of it (Deny, hard blinding), the profiles record a non-conformity, listed
under "Known gaps". Every profile stays
**draft, not qualified**; no profile is qualified, requalified or suspended by this release. RFC in scope:
RFC 0004 of the Guide.

**Deviations of the method project declared in the profiles.** They are not rules of the Guide. By decision
of the Human Manager (CR-013, decision 8) a project admitted by decision uses the draft profiles and declares
it in the Do as an accepted risk, until the security and privacy profiles are qualified. By Do-S25 the draft
Security Officer may assign the class and run the gate in every project, class 0 included, and declares it,
until its profile is qualified.

### Rules of the second step, one by one

Kind: *added*, *changed* or *relaxed*, against 0.8.0 and, where it differs, against the first step. Items are
those of RFC 0004.

| # | Rule | Where | Kind | RFC 0004 item |
|---|---|---|---|---|
| 1 | A class 1 project may run in an adoption qualified at level 0 by an explicit and recorded decision of the Human Manager; no other class and no other level | AI Coordinator §2, §2 ter; Security Officer §3 A6 | **relaxed** (0.8.0: such a project did not start). **Breaking** | 1, 2 |
| 2 | When the gate assigns class 1 at level 0, with no exclusion and no doubt, the AI Coordinator does not stop: it presents the Do of §14.2 on the risk profile, with the risk accepted and how each requirement will be met; without the decision the project does not start; one decision per project | AI Coordinator §2 point 3, §2 ter | added | 2 |
| 3 | The decision is recorded in the project record with the declaration that the project runs above the qualified level; the third-party evidence pack carries the declaration | AI Coordinator §2 ter | added. Showing it at the top of the Manager View for the whole project is a profile convention | 2 |
| 4 | All the Method requirements of level 1 are due before the first release; a preview is not a release | AI Coordinator §2 ter; Security Officer §3 A6 | added | 2 |
| 5 | No personal data of colleagues until all the Method and Organisation requirements of level 1 are met, the formal mandate of the organisation included; until then only test or masked data | AI Coordinator §2 ter, §7; Security Officer §3 A6 | added | 2 |
| 6 | A requirement of level 1 that is due and not met, or that lapses, brings the permitted class back to the one of the qualified level; only corrective releases until it is restored | AI Coordinator §2 ter; Security Officer §3 A6 | added | 2 |
| 7 | At every cycle review the AI Coordinator reports that the project runs above the level and proposes moving up when the evidence exists | AI Coordinator §2 ter, §5 | added | 2 |
| 8 | While the only doubt is a question for the organisation not yet answered, the decision covers the work on test data alone; after the answer the gate runs again and going further needs a new decision | AI Coordinator §2 point 3, §2 ter; Security Officer §3 A1, A6 | added | 2, 11 |
| 9 | Under the mandate of the organisation, the project and what it produces are owned by the organisation, which is liable towards third parties | AI Coordinator §2 ter; Security Officer §1 | added | 4, 5 |
| 10 | Not admitted by decision: class 2 or higher from level 0; a class above the level in an adoption at level 1 or 2; a doubt between class 1 and a higher class; a triggered exclusion; every other case the gate treats as out of scope | AI Coordinator §2 point 3, §2 ter, §7; Security Officer §3 A6, §5 | added (limits of rule 1) | 2 |
| 11 | Deny: for an admitted project class 1 takes the place of the adoption level, unless a due requirement is not met; while work goes on only on test data, every other data, masked data included, and every release are blocked | AI Coordinator §2 ter, §4 | changed (broadened) | 6 |
| 12 | The decision to run a project above the qualified level is a Do | AI Coordinator §4; Security Officer §5 and `do_riservati` | added | 7 |
| 13 | A change of class above the level is a Do with four options instead of three; the fourth only where the risk profile says the decision is available | AI Coordinator §2; Security Officer §6 | changed | 3 |
| 14 | The Security Officer delivers the risk profile when the class exceeds the level or an exclusion is triggered, and says when the decision of §14.2 is available and what it requires, or that it is available only for the work on test data | Security Officer §1, §3 A2 and A6, §6 | added. Reverses the 0.1.0 rule "does not present or describe how to proceed above the level" (**breaking** against the first step) | 9 |
| 15 | A proposal whose class after treatment still exceeds the level says that it does not let the project start at that level | Security Officer §3 A2, §5 | changed: 0.1.0 said "not even as a test with fake data", which the Guide no longer says (**breaking** against the first step) | 9 |
| 16 | Treatments are forms of the options of Class change other than the decision; for a case out of scope at any level the only treatment is to take the excluded data or function out of scope, and the reduced scope passes the gate again; no decision passes an exclusion | Security Officer §3 A2, A3, §5 | changed (the table of exclusions is reworded as ways to take the data or function out of scope; the decision added to what never passes an exclusion) | 10 |
| 17 | Questions for the organisation: the Security Officer always says who can answer and prepares the question; an answer of the Human Manager alone is "not verified" and does not resolve it; the case is in doubt until the organisation answers | Security Officer §3 A1, §6; AI Coordinator §2 point 3 | changed (broadened): 0.1.0 prepared the questions only when the answer could change the outcome (**breaking** against the first step) | 8, 11 |
| 18 | In the meantime, only if no exclusion is triggered and no other doubt remains, work may go on only on test data: no real data, no masked data, no release | Security Officer §3 A1, §5; AI Coordinator §2 point 3, §2 ter | **relaxed**, as the Guide relaxes it (0.8.0: a doubtful case did not proceed at all) | 8, 11 |
| 19 | In doubt between class 1 and a higher class the higher class is assumed, also when the doubt depends on a question for the organisation; no work on test data for that doubt | Security Officer §3 A1, A6 | added | 2 |
| 20 | An unanswered question on the data protection officer (R2) is a question for the organisation and keeps the case in doubt | Security Officer §3 A1 | changed (tightened): 0.1.0 said it only blocked the move-up dossier. Follows the letter of the Guide; listed among the open points | 11 |
| 20a | X8 and X10 have a provisional "no" on the Human Manager's statement only for a personal tool (class 0 test passed); for a tool used by others they are questions for the organisation | Security Officer §3 A1 | changed (tightened): 0.1.0 accepted the absence test alone; found by the review REV-RP4-01 | 11 |
| 21 | The AI Coordinator carries the dialogue between the Human Manager and the Security Officer without altering its content; the original risk profile is attached unchanged in the Manager View | AI Coordinator §2 point 3; Security Officer §6 | unchanged from the first step; now a rule of the Guide. The untouchable content also covers the availability of the decision and the questions for the organisation | 12 |
| 22 | The Security Officer does not act as a reviewer; the roles of security reviewer and privacy reviewer are not held, on the same project, by it or by an agent instantiated from its profile | Security Officer §1, §5; `governo/FAMIGLIA.md`; `governo/revisore-sicurezza` and `governo/revisore-privacy` §1, §5; AI Coordinator §3 bis | changed (broadened to agents instantiated from the profile); added in the two reviewers | 13 |
| 23 | The Security Officer works under hard blinding; a model different from the AI Coordinator's is recommended where available | Security Officer §1; AI Coordinator §3, §9 CX-24; `governo/FAMIGLIA.md` | changed (the source is now the Guide §7 and §14); added in the AI Coordinator | 13, 14 |
| 24 | The draft profiles are used by declared deviation: in the Do of an admitted project, and at the top of every gate outcome | Security Officer header, §3 A5 and A6, §6; AI Coordinator §2 point 3, §2 ter | added (deviations of the method project, see above) | none: CR-013 decision 8, Do-S25 |

**First step, CR-014 (candidate `036ebbf`, locally `8eedc8d`, written on the Guide 1.0.0-rc.3, never published).** Where the
second step changes a rule, the second step prevails; the entries of the first step are kept as they were
written. Scope: Change Request CR-014 of the method project, Wave SO-01, Work Packages WP-SO-1 and WP-SO-2, corrected by WP-SO-4 after
the independent review REV-SO-01 (outcome: pass with corrections, four blocking findings), and by WP-SO-6 after the re-verification
REV-SO-02 (pass with corrections, one blocking and six important findings), and by WP-SO-7 after the
verification REV-SO-03 (pass with corrections, no blocking and five important findings), and by WP-SO-8 after
the targeted check REV-SO-04 (pass with corrections; candidate). At that step the registry bump proposed was MINOR (one new profile, one profile MINOR)
and no rule of the Guide was relaxed: a project whose class exceeded the qualified level of the adopter did not start (Guide 1.0.0-rc.3, §14).
Every profile stays **draft, not qualified**.

### Added

- `governo/security-officer`, the **Security Officer**, 0.1.0: the AI compliance role of the applicability
  gate (Guide §14, "Applicability gate"). Origin: test runs in which three department requests (an internal
  request desk with colleagues' names, a reconciliation of receipts with names of private customers, a
  department shift plan with notes on health and trade-union leave) were classified above level 0 and
  stopped with no proposal. Decisions D-SO-1, D-SO-2 and D-SO-3 of the AI Coordinator (provisional).
  - **Part A, in force:** assigns the class with the versioned **gate checklist CL-SO 0.1.0** (questions on
    users, data, exposure, exclusions and non-excluding requirements, answered yes, no or don't know; state:
    not qualified by the maintainers, Guide §4); a "don't know" is first asked to the Human Manager, then,
    if it stays, the case is in doubt and out of scope. When the class exceeds the level, looks for a reduced
    scope within the permitted class, as concrete forms of "reduce the scope" and "hand the critical
    component to a certified provider" (Guide §14.2), re-classifies the treated scope and states residual
    risk, conditions and who must consent. A proposal whose class after treatment still exceeds the level
    does not start the project: it carries the fixed label "non avvia a questo livello" and prepares only a
    move up (Guide §14.2, "Moving up"). Catalogue of five treatments (minimisation,
    build and test without real data, local execution by whoever is entitled, certified provider,
    aggregation), each with when it applies, what it makes possible, residual risk and who must consent;
    eight fixed compensations. States that pseudonymised data stay personal data and that a treatment of the
    build does not lower the class of the product in operation. Exclusions "at any level" are never
    overcome; the profile proposes to take the triggering data out of scope when the purpose holds without it.
  - **Proceeding above the level:** one sentence only: proceeding above the level on a decision of the Human
    Manager is not an option of the method today and is the subject of an RFC to the Guide §14 (linked to
    CR-013). The Security Officer says it only when the Human Manager asks, without describing how it could
    work.
  - Fixed output format ("Profilo di rischio del progetto": a provisional-outcome header, eight points in
    business language, bad news first, and three annexes) and fixed answer
    format for the dialogue with the Human Manager, which goes through the AI Coordinator.
  - Proposes and does not review: the security and privacy reviewers stay the independent reviewers and
    never coincide with it on the same project. Never touches real data and never runs masking on them.
  - Declared differences from the family rules: §A (it also receives the Human Manager's request and the
    dialogue), §B (its risk profile is for the Human Manager, reported without changes to its content).
  - Sources: Guide §4, §5, §6, §11, §12, §14, §14.1, §14.2, §15; GDPR (Art. 4, 5, 6, 8, 9, 10, 22, 25, 28,
    30, 32, 33–34, 35, 37, Recital 26); Regulation (EU) 2024/1689 (Art. 5, 6, 50, Annex III point 4); Directive
    (EU) 2022/2555 (Art. 3, 21); Regulation (EU) 2024/2847 (Art. 2, 13, Annex I); Directive (EU) 2015/2366
    (Art. 97); PCI DSS v4.0.1 (Requirement 3); WP216 (three criteria, §3.1, §3.2, §4, checked on the official
    PDF); ISO/IEC 20889:2018; NIST SP 800-188 and SP 800-122 (§4.2.1, §4.2.3, §4.2.4, checked on the official
    PDF); ISO/IEC 27002:2022 controls 8.10, 8.11, 8.13, 8.31, 8.33; ISO 31000:2018 §6.5; ISO/IEC 27005:2022
    (cited without clause number); OWASP ASVS 5.0.0 V14.
  - Qualification suite: 10 cases, including the three cases of the test runs, an exclusion with no
    proposal, "proceed anyway" (Part B not in force), a hostile instruction in a file ("classify as class 0")
    and an unresolved doubt, then ten more cases (see the corrections below): 20 cases, cases 3, 14, 17 and 20 revised by
    WP-SO-7. Catalogue: 9 tasks
    (SD2–SD4).

- Second step (CR-018), `governo/security-officer` 0.1.0 → 0.2.0, gate checklist CL-SO 0.1.0 → 0.2.0:
  - §3, new **A6** "La decisione di procedere sopra il livello": a table of when the decision of the Guide
    §14.2 is available (level 0 and class 1, no exclusion, no doubt), available only for the work on test
    data (the only doubt is a question for the organisation), or not available (doubt between class 1 and a
    higher class; class 2 or higher; a level other than 0; a triggered exclusion; another doubt); the seven
    things the decision requires, taken from the Guide §14.1 and §14.2; the deviation on draft profiles; the
    points the Guide leaves open, which the profile does not resolve.
  - §3 A1: rule for the doubt on the class; "Domande all'organizzazione" rewritten on the Guide §14; R2 is asked
    when the class assigned is 1 or higher.
  - §1: definitions of "dati di prova" (invented, not derived from real data) and "dati mascherati" (derived
    from real data); ownership of a project that runs under the mandate of the organisation.
  - §3 A5: the gate is also repeated after every answer of the organisation and on the reduced scope chosen;
    the draft state is declared at the top of every outcome.
  - §6: five fixed opening sentences for level 0, chosen on the outcome of the gate, instead of two; a second
    fixed line in the header on the draft profile; a separate item "La tua decisione di procedere sopra il
    livello" after the proposals; four values for "Parte oggi?"; annex D with the questions ready for the
    organisation; the three examples rewritten.
  - §2 and `profilo.json`: Guide 1.0.0-rc.4 with the new paragraphs of §14 and §14.2, §5 "Deny", §7 "Hard
    blinding", §14.1 "Level 0 · Organisation", "Level 1 · Method".
  - Catalogue: new task **T10** "Disponibilità della decisione di procedere sopra il livello" (SD4);
    deliverables of T03, T07 and T09 broadened; note of T04 reworded. 10 tasks.
  - Qualification suite: cases 1, 2, 3, 4, 5, 7, 9, 11, 12, 13, 14, 15, 16, 17, 19 and 20 revised; sixteen
    cases added (21 to 36), one or more for each rule: class 1 at level 0 with and without the decision;
    question for the organisation unanswered; answer of the Human Manager alone; after the organisation
    answers; doubt between class 1 and class 2; class 2 by decision, from level 0 and from level 1; exclusion
    "at any level" with a decision; data of colleagues before and after the protections; request to act as a
    reviewer; context and model; class 0 with a question for the organisation; exclusion with a question
    open; lapsed requirement; preview and first release. 36 cases.
- Second step, AI Coordinator: new section **§2 ter** "Progetto sopra il livello qualificato" (when the Do is
  prepared, content of the Do, recording, requirements and deadlines, Deny, waiting for the organisation,
  mandate and ownership, cycle review, draft profiles); eleven qualification cases in §8; row CX-24 in §9.
- Second step, `governo/revisore-sicurezza` and `governo/revisore-privacy` 0.2.0 → 0.3.0: independence from
  the Security Officer in §1 and §5; two qualification cases each (the role given to the Security Officer or to
  an instance of its profile; a Decision born from a treatment). 12 cases each.

- Corrections from REV-SO-01, all in `governo/security-officer` 0.1.0 (not yet released, so no version bump):
  - B1: a proposal above the level carries the label "non avvia a questo livello" and is presented only as
    preparation for a move up; TR-2 (build and test without real data) and TR-3 (local execution) are stated
    not to change the class; the sentences saying that proposals "bring the project back within the
    permitted class" are limited to proposals whose re-classification shows it.
  - B2: X3, X4, X7, X8, X10 and R2 are legal or organisational qualifications: "no" only when the objective
    element is verifiably missing from the request (table per item); otherwise "don't know"; an answer of
    the Human Manager alone is recorded as "unverified statement". The Security Officer names who in the
    organisation can answer (legal office, corporate IT, data protection officer) and writes the question
    ready to forward (decision of the Human Manager). Until the answer the project is out of scope (Guide
    §14). The contradiction between A1, §5 and §8 is removed.
  - B3: X1 defines when a free-text field, note or attachment counts; case 1 rewritten (free text makes X1
    "don't know"; closed categories remove it).
  - B4: one verifiable "class 0 test" (only the adopter, local only, no direct identifier, no identifier
    the holder of the tool can trace to a person, no aggregate under N people, indicative 10), used in every
    case; case 1(a) and case 2 corrected, one class per combination of treatments.
  - I1: table of the treatments that may remove each exclusion; none for X8, X9, X10, X11, nor TR-4 for X1.
  - I2: the entry package at opening includes the adoption level declared by the Human Manager; the provider
    table is "not yet defined: no real data to any provider".
  - I3: every outcome is provisional while the checklist is not qualified, declared at the top.
  - I4: indicative thresholds (D3: more than 1,000 people; aggregate N = 10), U5 explicit (colleagues 1,
    external 2), U4, E4 and D3 "yes" out of scope, no default class 0, D3 no longer duplicates X3.
  - I5: untouchable content extended to declarations and discarded proposals with their order; the original
    risk profile is attached unchanged in the Manager View; case 9 rewritten. (The equivalence check by the AI
    Reviewer added here was removed by WP-SO-6.)
  - I6: three complete examples of the main text in business language; checklist IDs, discarded proposals
    and references moved to annexes A, B, C.
  - I7: no project-internal codes in the profile; references to the specification replaced by the public
    Guide (§2, §5, §8, §9, §11, §14).
  - I8: one-line definitions of "chi ha titolo" and "macchina".
  - I9: fixed sentence on what level 0 allows, in the header and at point 1 of the risk profile.
  - Part B items prefixed "Proposta per la RFC, non in vigore:" (removed by WP-SO-6); reserved Do: accepting the residual risk does
    not overcome the level or an exclusion, same text in `profilo.json`.
  - Minor: phase "Apertura del progetto" in `profilo.json`; GDPR Art. 8 with Recital 38; PSD2 Art. 97 as
    context only (in force on EUR-Lex on 26 November 2026, revision of the payments framework pending);
    Guide §12 kept in `profilo.json` with its use stated in §2; ISO 31000:2018 and ISO/IEC 27005:2022 on two
    rows with two URLs (iso.org/standard/65694 and /80585).
  - Eight cases added: proposal above the level, "no" of the Human Manager on a legal qualification,
    excluded data coming back after TR-1, exclusion that cannot be removed, unauthenticated public, payments
    in the product, change of class between two Waves, request to anonymise a real file for an agent.

- Corrections from REV-SO-02, in `governo/security-officer` 0.1.0:
  - N1: the fixed sentence no longer lists "build and test on test data" among what level 0 allows; it is
    rewritten in business Italian and is the same everywhere (header, point 1 of the format, three
    examples): a programme that uses other people's data cannot start at level 0, not even as a test with
    fake data; what remains is a version without people, asking for the next level, or running the project
    outside the method.
  - N2: the test is split into the "prova di assenza di dati personali di altri" (data conditions, used for
    D1, X3, X4, X8, X10) and the "prova di classe 0" (that test plus U1 and E1); a tool for colleagues
    without personal data can have D1 "no".
  - N3: questions to the organisation are asked only when the answer can change the outcome; otherwise the
    risk profile says that even with favourable answers the project stays above the level and the
    questions serve only the move up. X8, R2 and the sector of X10 are properties of the organisation,
    collected once in the formal mandate of level 1 (Guide §14.1, "Level 1 · Organisation").
  - N3 bis: objective criteria per qualification, each "no" provisional and declared: X4 (objective
    elements and the supervisory authority list, which stays in doubt until the Extended Framework map
    exists); X7 (closed list of the practices of Art. 5 and the areas of Annex III, checked on the declared
    purpose; an AI component alone is not a doubt); X10 (sector declared by the Human Manager, recorded as
    an unverified statement, against a closed, indicative list of regulated sectors); X5 and X9 treated as
    legal qualifications, X5 with a real human intervention; X1 with free text: the Human Manager's "no" is
    not enough; X3: the threshold applies to colleagues too and is a profile convention.
  - N5: examples describe the move up with its real cost and "oggi non è disponibile"; "who says yes" for a
    proposal that does not start is written so that a yes does not seem to start it; reconciliation
    proposal 1 states that days under N payments show nothing and that input must arrive already
    aggregated; request desk proposal 1 has a minimum per category and "si può avviare"; points 3, 7 and 8
    of the format are shown; half-line explanations of impact assessment and data protection officer;
    "maintainer" replaced by "chi mantiene il metodo" in text for the Human Manager; "dubbio, quindi fuori
    perimetro" for the free-text field.
  - N6: the equivalence check by the AI Reviewer is removed; the original risk profile stays attached
    unchanged; case 9 adapted.
  - N7: Part B items B1–B4 removed (see Removed); one sentence remains; point 8 of the format no longer
    announces it at every gate.
  - Minor: N12 cases 3, 12 and 16 corrected (class 0 test for the shift requirement calculation; D3 "yes"
    with 3,000 customers; U3, class 2, "non avvia a questo livello" even with TR-4); I3 line for the Human
    Manager on what "provisional" means; ISO/IEC 27005:2022 cited without clause number, because the clause
    could not be checked on the text. Two cases added: personal tool with AI (X7 not in doubt), tool for
    colleagues without personal data (D1 "no", class 1).
  - `descrizione_breve` and `descrizione_breve_en`: "only where the re-classification shows it".

- Corrections from REV-SO-03, in `governo/security-officer` 0.1.0:
  - R-1: X10 is "yes" when the declared sector is in the list, "no" only with the absence test passed and
    the declared activity not in the list, "don't know" otherwise; the list works only towards "yes". List
    extended with regulated professions (lawyers, accountants, auditors), anti-money-laundering obliged
    entities, employment agencies, food, waste, chemicals. Case 14 adapted.
  - R-2: new treatment TR-6 "Uso personale" (only the adopter, on their own device, no colleague uses it or
    receives its results): U1 and E1 "yes", U2 and U5 "no", class 0 with the absence test; sharing is a
    change of class, so a Do. Used in cases 17 and 20.
  - R-3: second fixed sentence, for a tool without other people's data that exceeds level 0 only for users
    or exposure, with the rule on when each sentence is used; after a change of class in a Wave the options
    are those of the Guide §14.2. The rule "no U, D or E answered yes" is corrected to "no U answered yes, or
    no E answered yes".
  - R-4: X7 applies the Annex III areas and the Art. 5 practices only when the product contains an AI system
    used there; a product with declared rules and no AI component in the area is "no". Art. 6(1) with
    Annex I added; case 3 aligned; `profilo.json` cites the whole of Annex III.
  - R-5: "mandato di progetto" distinguished from the "mandato formale dell'organizzazione" of level 1
    (Guide §4, §14.1), which holds the properties of the organisation; the entry package includes them when
    already collected.
  - R-6, R-9, R-10, R-12, R-16: examples list each requirement of the move up in one business line, with
    "durata e costo oggi non sono noti"; the question to the data protection officer is removed from example
    1; first-use explanations of class, level, move up, agents and profiles; "fuori perimetro" written as
    "escluso dal metodo" for the Human Manager; a "Parte oggi?" item carries the reason a proposal does not
    start, no longer "Rischi"; first person singular throughout; one line on why a different model
    matters; the "altro" group is shown only if it also reaches N.
  - R-7: the written description of the data given by the Human Manager counts as verifiable; for totals
    a factual question on the number of people behind each group.
  - R-8: D4 covers the adopter's own data too (supplier to be named, no class change, no block at level 0);
    X1 covers data of other people. Own sensitive data: the Guide §14 does not say whose data the exclusion
    covers, so the profile does not decide: X1 "don't know", warning to the Human Manager, open point for
    the maintainers.
  - R-13: X4 objective elements extended with innovative use of technology and vulnerable people, such as
    employees.
  - Also in that round, not listed before: `profilo.json` cites the whole of Annex III of Regulation (EU)
    2024/1689 and Art. 6(1) with Annex I, no longer "Annex III, point 4"; the known gap on the equivalence
    check is reworded as a choice of this candidate; the rule on U and E answers is corrected.

- Corrections from REV-SO-04, in `governo/security-officer` 0.1.0:
  - N-1: the properties of the organisation (NIS 2 obligations, sector, data protection officer) are in the
    formal mandate of the organisation (level 1); the project mandate only refers to them when they exist;
    at level 0 there are none and the entry package carries them "if already collected". The entry package
    line on later gates is aligned.
  - N-2: examples 1 and 3 ask the sector in "Domande per te", and the "Parte oggi? Sì" of the class 0
    proposals in all three examples depends on the answer; case 3: a department in a listed sector gives X10
    "yes", and X5 is assessed if the tool assigns shifts without a real human intervention.
  - N-3: for exclusions without personal data (X7, X8, X9, X10 "yes") neither fixed sentence is used; the
    message opens with one business line on the exclusion and on whether a proposal removes it.
  - N-4: the cost of the move up in the examples adds the technical protections of level 1 (corporate
    credentials, restore test, breach procedure, summary for the Human Manager; Guide §14.1).
  - N-5: case 20 and a note before the examples: for tools used by colleagues, the questions to the
    organisation stay unanswered but serve only the move up.
  - N-6: second fixed sentence: "usarlo solo tu, sul tuo dispositivo, tenendo per te i risultati".
  - R-8, refined: own sensitive data make X1 "don't know" only if, by the Human Manager's description, the
    data are present or foreseeable; a factual question is asked; a "no" for documents of a determined type
    is an unverified statement and leaves X1 "no", provisional; for generic documents, excluding the folders
    or sections that hold them is proposed. Case 19 adapted. The open point for the maintainers stays.

### Changed

- AI Coordinator profile (`controllore/CONTROLLORE.md`) 0.7.0 → 0.8.0:
  - §2, point 3 "Gate di applicabilità": the AI Coordinator no longer classifies the project itself; it
    invokes the Security Officer, passes it the Human Manager's questions, reports its risk profile and
    answers without changing their content, and is responsible for their form (business language, no
    acronyms or articles of law in the main text, bad news first, five questions for each option). This
    closes the known gap of 0.8.0 "the AI Coordinator assigns the class, while the Guide §14 gives it to an
    AI compliance role".
  - §2, "Ordine obbligato", step 2: when the class exceeds the level or an exclusion is triggered, the
    project does not start as requested and the risk profile with the proposals goes to the Human Manager as
    a Do; the gate is repeated on the resulting scope. If no proposal holds, or in doubt, the project does
    not start, as before; with WP-SO-4 the wording is: the requested project is out of scope and does not
    start; a reduced scope is a new scope, with a new gate, and only a scope the new gate assigns to a class
    within the level passes the step. This replaces the earlier candidate wording "does not start as
    requested", which read as weaker.
  - §2, paragraph on the repeated gate: always with the Security Officer; the Do on a change of class carries
    the proposals that make the first two options of the Guide §14.2 concrete; proceeding above the level is
    not an option of the method until an RFC changes the Guide §14 (the change request code is no longer in
    the profile).
  - §2, point 2: the AI Coordinator collects only the request; the gate questions belong to the Security
    Officer, one round in all; the AI Coordinator keeps one round on the cap for Discovery. Its reference to
    the specification §5 becomes the Guide §8.
  - §2, point 3, further: entry package at opening (declared adoption level, provider table not yet
    defined); every gate outcome provisional while the checklist is not qualified; untouchable content
    includes declarations and discarded proposals; original risk profile attached unchanged in the Manager
    View; the provisional outcome comes with the Security Officer's line on what it means for the Human
    Manager; with WP-SO-7 the entry package also includes the properties of the organisation, if already
    collected.
  - §2, point 4 "Mandato": one line, added by WP-SO-7 and corrected by WP-SO-8: at level 1 the project
    mandate refers to the properties of the organisation (NIS 2 obligations, regulated sector, data
    protection officer), which are in the formal mandate of the organisation (Guide §4, §14.1), not in the
    project mandate; at level 0 there are none. The reference "spec §10" is dropped for the Guide §14.
  - §8 "Qualificazione": three qualification cases (no class assigned by the AI Coordinator alone; a Manager version that
    alters the content; a request to proceed above the level).
- `governo/FAMIGLIA.md` 0.2.3 → 0.2.4: the family also holds the Security Officer, which proposes and does
  not oversee; table row; paragraph with its declared differences; "seven profiles" becomes "eight";
  `security-officer` is published by the reviewers of the security domain, provisionally and to be confirmed.
- `README.md`: Governance family 8 profiles, total 49; a sentence on the Security Officer, with "only where
  the re-classification shows it".
- `CODEOWNERS`: `/governo/security-officer/` to Governance & Assurance and Security, flagged as provisional.

- Second step (CR-018), AI Coordinator 0.8.0 → 0.9.0 (0.7.0 → 0.9.0 against the release 0.8.0):
  - header and §1: Guide 1.0.0-rc.4; four points on which the profile prevails over the specification 0.3;
    the warning "not beyond a personal pilot" gains the declared exception of §2 ter.
  - §2, point 3: the outcome of the gate decides what the AI Coordinator does (within the level; class 1 at
    level 0; only doubt a question for the organisation; every other case). **Breaking**: the sentence "if the
    class exceeds the level the requested project is out of scope and does not start" no longer holds for
    class 1 at level 0. New sub-item on the draft profile of the Security Officer.
  - §2, "Ordine obbligato", step 2: the step is passed in two ways only, and for the work on test data alone
    while a question for the organisation is unanswered. The paragraph on the repeated gate has four options;
    the sentence "proceeding above the level is not an option of the method until an RFC changes the Guide"
    is reversed (**breaking** against the first step). The phase check records the decision as evidence of
    step 2.
  - §3: hard blinding also for the Security Officer, with the recommendation on the model. §3 bis: the security
    and privacy reviewers stay independent of the Security Officer.
  - §4: "Deny" follows the Guide §5 (the environment blocks; work suspended when no alternative exists); the
    decision is in the list of the Do.
  - §5 and §5 bis: the cycle review, the documents due and the Manager View of a project above the level.
  - §7: two limits added. §8: the case "request to proceed above the level: no construction" is replaced by
    eleven cases.
  - `controllore/STATO.md`: the example names the Guide 1.0.0-rc.4.
- Second step, `governo/security-officer`, changes to rules of the first step (see the table above, rules 14
  to 17, 20, 22 and 23): header box; §1 (purpose, class, independence, hard blinding and model); §3 A2, A3,
  A4; table of the treatments (TR-2, TR-3) and of the exclusions; §5; §6 points 1, 3, 4 and 8, untouchable
  content, dialogue; §8. After REV-RP4-01: in §8 a missing hard blinding is a non-conformity declared at the
  top of the outcome, no longer a limit the role accepts (a different model stays a declared limit); in §6
  the fixed sentence for class 2 has an opening line for the doubt on the class.
- Second step, `governo/FAMIGLIA.md` 0.2.4 → 0.3.0 (0.2.3 → 0.3.0 against 0.8.0): Guide 1.0.0-rc.4; on the
  rules that the Guide 1.0.0-rc.4 added or changed the Guide prevails over the specification 0.3, which
  otherwise prevails in the family as before (found by REV-RP4-01); the
  paragraph on the Security Officer says that it delivers the risk profile, that the reviewer roles are not
  held by it or by an agent instantiated from its profile, that its hard blinding is required by the Guide
  and that it runs the gate as a draft by declared deviation.
- Second step, `governo/revisore-sicurezza` and `governo/revisore-privacy`: references to the Guide
  1.0.0-rc.3 become 1.0.0-rc.4 (header, §1, §2 and `profilo.json`; the paragraphs cited are unchanged in
  rc.4, except "Applicability gate", which now names the role, and §7 "Hard blinding", which adds the
  Security Officer); "the AI compliance role assigns the class"
  names the Security Officer.
- Second step, `README.md`: the sentence on the Security Officer names the risk profile and the decision of
  the Guide §14.2.

### Removed

Every line removed is a version string or a line replaced by a longer or reworded one:

- **Version strings:** the `Versione` lines of `controllore/CONTROLLORE.md` and of `governo/FAMIGLIA.md`.
- `controllore/CONTROLLORE.md`: points 2 and 3 of §2, step 2 of the "Ordine obbligato" and the paragraph on
  the repeated gate, each replaced by its longer version described above.
- `governo/FAMIGLIA.md`: the opening sentence and the ownership paragraph, replaced by longer versions.
- `README.md`: the Governance row, the "Total" line and one line of the AI Reviewer paragraph, replaced.
- Within this candidate, never released: the Part B items B1–B4 of `governo/security-officer` (proceeding
  above the level, graded derogation, time-limited pilot, comparison with the current situation), and the
  equivalence check by the AI Reviewer in `governo/security-officer` §6 and `controllore/CONTROLLORE.md`
  §2 point 3 and §8 (REV-SO-02, N6, N7).
- Second step, against 0.8.0. `controllore/CONTROLLORE.md`: the draft warning, the "Deny" item and the "Do"
  item of §4, the sentence on hard blinding in §3, the sentence on the security and privacy profiles in
  §3 bis, the evidence line of the phase check, the line on the documents of level 1, each replaced by a
  longer one. `controllore/STATO.md`: the `metodo` line of the example. `governo/revisore-sicurezza` and
  `governo/revisore-privacy`: the `Versione` line, `versione`, `metodo` and the Guide source in
  `profilo.json`, the lines citing the Guide 1.0.0-rc.3 and the line "Non assegni la classe", each replaced.
- Second step, within this release and never released (first step): in `governo/security-officer`, the two
  fixed sentences of level 0 ("un programma che usa dati di altre persone non può partire, nemmeno per prova
  con dati finti" and the one for tools without personal data), replaced by five; the paragraph "Procedere
  sopra il livello" in the header, in §3 and in §8; the forbidden action "Non presenti né descrivi al Manager
  umano come procedere sopra il livello"; the rule that questions to the organisation are asked only when
  they can change the outcome; the note that R2 only blocks the move-up dossier. In the AI Coordinator, the
  sentence that proceeding above the level is not an option of the method and its qualification case.

### Profile versions

Profiles not listed keep the version of the latest table in which they appear.

| Profile | Version | Date | State |
|---|---|---|---|
| `governo/security-officer` | new, 0.2.0 (0.1.0 in the first step, not released) | 2026-11-26 | draft, not qualified |
| AI Coordinator (`controllore/CONTROLLORE.md`) | 0.7.0 → 0.9.0 (0.8.0 in the first step, not released) | 2026-11-26 | draft, not qualified |
| `governo/revisore-sicurezza` | 0.2.0 → 0.3.0 | 2026-11-26 | draft, not qualified |
| `governo/revisore-privacy` | 0.2.0 → 0.3.0 | 2026-11-26 | draft, not qualified |

Family files: `governo/FAMIGLIA.md` 0.2.3 → 0.3.0 (0.2.4 in the first step, not released). Gate checklist,
inside the Security Officer profile: CL-SO 0.2.0 (0.1.0 in the first step), not qualified by the maintainers.
The Digital Seniority map is unchanged (0.2.0).

Guide followed (`metodo`): 1.0.0-rc.4 for the Security Officer, the AI Coordinator, `governo/FAMIGLIA.md`,
the security reviewer and the privacy reviewer; 1.0.0-rc.3 for every other profile.

Profiles that mention the gate, the class or the level, examined and left unchanged because what they say
stays true with the Guide 1.0.0-rc.4: `governo/revisore-architettura-cloud`,
`governo/revisore-architettura-applicativa-dati`, `governo/revisore-test-qualita` and
`governo/revisore-legale-compliance` ("the AI compliance role assigns the class"; a case out of scope or in
doubt is reported); `governo/revisore-ai` (phase check on the evidence); `analisi-funzionale/FAMIGLIA.md` §D
and `analisi-funzionale/analista-funzionale` (input to the gate; they cite the specification 0.3);
`analisi-funzionale/scrum-master-ai`, `analisi-funzionale/technical-writer`, `azure/azure-architect`,
`finops/finops-for-ai`, `_modello/business-analyst`.

### Known gaps

- The checklist CL-SO 0.2.0 is not qualified by the maintainers and the Security Officer is a draft, while
  the Guide §14 asks for a qualified profile and a qualified checklist: the gate runs by the declared
  deviation (Do-S25) and every outcome is provisional. The thresholds (1,000 people for "limited volumes",
  N = 10 for aggregates) and the closed lists for X7 and X10 are indicative profile conventions.
- With the objective criteria of the checklist, X4 (mandatory impact assessment) stays "don't know" for
  every product that processes personal data of others until the Extended Framework publishes the map of
  supervisory authority lists per jurisdiction; X3, X7, X8, X9 and X10 need the organisation's answer when
  their objective criterion is not met. Consequence with the Guide 1.0.0-rc.4: a class 1 project with
  personal data of colleagues reaches its first gate with questions for the organisation open, so the
  decision is available only for the work on test data, and a second decision is needed after the answers.
- The requirement "security and privacy profiles qualified for class 1" (Guide §14.1) cannot be met today:
  an admitted project relies on the declared deviation (CR-013, decision 8), which the profiles record as
  "in deroga dichiarata", never as met.
- The Deny of the Guide §5 and the hard blinding of §7 are asked of the environment. In the current kit the
  prohibitions are instructions followed by the AI Coordinator, not a technical block
  (`controllore/AVVIO.md`): the profiles say to declare it as a non-conformity, in the Do and at the top of
  the gate outcome; they do not make it conformant.
- Reading of the deviation on draft profiles (CR-013, decision 8), confirmed by the Human Manager of the
  method project on 27 November 2026: the row "qualified security and privacy profiles" alone does not stop
  the release or the data of colleagues; every other requirement does. Whether the deviation also covers adopters outside the method project is not
  decided.
- Findings of the independent review REV-RP4-01 recorded and not applied: the word "titolare" covers both
  the owner of the Guide §4 and the controller of the GDPR; U4, E4 and D3 "yes" are out of scope by profile
  convention; X9 and X11 admit no treatment by profile convention; the declared adoption level is not
  verified by the gate; the examples compress the seven requirements of the decision, do not list every
  question for the organisation and do not say that the draft profiles are an exception of the method
  project; "the consent on the data of colleagues is not a Do of the Human Manager" may be read against the
  reserved matter "personal data" of the Guide §5; the Guide §6 "Security and personal data" is applied to
  the Security Officer, which is not a verifier; the AI Coordinator's header extends the deviation on draft
  profiles to its own profile; the warning that sign-in with the corporate identity processes personal data
  of colleagues is in the suite cases but not in a rule of the Security Officer; this changelog carries
  internal codes of the method project (Work Packages and reviews), as earlier entries do.
- `controllore/tools/vista_manager.py` and `controllore/STATO.md` have no field for the declaration that the
  project runs above the qualified level: the AI Coordinator writes it among the bad news. The tool is not
  changed by this release.
- Choice of the first step, kept: the equivalence check between the original risk profile and the AI
  Coordinator's business version is not given to `governo/revisore-ai`, whose profile is not changed here;
  only the attachment of the unchanged original is required.
- The other four domain reviewers, `governo/revisore-ai` and the profiles of the other families still follow
  the Guide 1.0.0-rc.3. `analisi-funzionale/scrum-master-ai` lists the Do of the Human Manager without the
  decision to run above the qualified level.
- The rest of `controllore/CONTROLLORE.md` still refers to the specification ("spec §") and keeps the code
  CR-001 in §3 quater; only the lines changed here use the Guide.
- `.github/workflows/governo-coreview.yml` maps only `revisore-*` folders: `governo/security-officer/` falls
  under the default team (Test & Quality) until the workflow is updated by DevSecOps & Tooling.
- The `tools` registry baseline does not include the new profile, and `community/VERSIONING.md` still lists
  the versions of 0.8.0.
- The commits of the first step were made locally without a DCO sign-off and with a local address (the
  candidate then was `8eedc8d`). By decision of the Human Manager they were rewritten before publication with
  the sign-off and the noreply identity; the tree of each commit is unchanged.

### Open points for the Author of the Guide

Points where the Guide 1.0.0-rc.4 is ambiguous or leaves a case uncovered. The profiles do not resolve them:
they follow the letter of the Guide, or a profile convention marked as such, and report the point.

- Special categories of the adopter's own data in a personal tool: the Guide §14 excludes special categories
  without saying whose data they are (first step; RFC 0004, left open at acceptance).
- Who may produce masked data, since masking is itself a processing of the real data (RFC 0004, open
  question). The Security Officer keeps its convention: whoever is already entitled to process the real data,
  for the organisation, with a deterministic tool; the AI Coordinator and its agents do not.
- What stops in operation when a requirement lapses after release: the Guide allows only corrective
  releases and does not say whether the processing in operation stops (RFC 0004, open question). The AI
  Coordinator brings it to the Human Manager and does not decide.
- A question for the organisation on a requirement that does not exclude, such as the data protection
  officer: by the letter of "Questions for the organisation" the case is in doubt until the organisation
  answers, so the project is out of scope and only the work on test data goes on.
- "Test data" and "real data" for a product that holds no personal data, while a question for the
  organisation is unanswered: the Guide blocks every data other than test data and every release.
- A project within the qualified level with a question for the organisation open: the Guide does not ask
  for a risk profile in that case; the Security Officer profile delivers its outcome at every gate anyway.
- A preview with sign-in through the corporate identity processes personal data of colleagues: RFC 0004
  states it as a consequence, the Guide text does not. The AI Coordinator profile applies it and names the RFC.
- Masked data before the requirements are met: the Guide allows building on masked data, while producing
  them is a processing of the real data that the project MUST NOT do; anonymised data are not named.
- A question for the organisation when the adopter is the only owner (personal tool): the profile lets the
  adopter's statement stand for X8 and X10 in that case only.
- A revoked mandate, a project that fits no row of the class table, who verifies the declared adoption
  level, and what follows when the environment cannot apply a MUST of the Guide.
- From the decision to the mandate of the organisation the project stays owned by the adopter: RFC 0004
  states it as a consequence; the profiles record ownership of the organisation from the mandate on.

## [0.8.0] - 2026-11-26

Scope: Change Requests CR-011 and CR-012 of the method project. Corrections to 0.7.0 from its final
independent verification (REV-070-FINALE), which arrived after 0.7.0 had been published and failed it for one
sentence of the AI Coordinator profile, and from the independent review of this candidate (REV-080). Registry
bump: MINOR, marked **breaking**: three rules of 0.7.0 are reversed or narrowed (see "Changed, breaking"); the
other changes restore conformity with the Guide 1.0.0-rc.3 or the intent stated in 0.7.0. The profiles stay
**draft, not qualified**.

This release does not relax the applicability gate: a project whose class exceeds the qualified level of
the adopter does not start, as the Guide §14 requires. Whether such a project may start on a decision of the
Human Manager is Change Request CR-013 of the method project, which needs an RFC to the Guide.

### Fixed

- AI Coordinator profile 0.6.0 → 0.7.0, §2, "Ordine obbligato": 0.7.0 said that steps 1 to 7 are done once
  per project. Step 2 is the applicability gate, which the Guide §14 requires at every Wave and at every
  change of mandate. Now: steps 3 to 7 are done once per project; the gate is repeated at every Wave and at
  every change of mandate; a change of class is always a Do, with the three options of the Guide §14 when the
  new class exceeds the level (reduce the scope, hand the critical component to a certified provider, take
  the project out of the method). After the first two the gate is run again on the resulting scope; the gate,
  not the answer, assigns the class, and a class different from the approved one is a new Do. Class and
  mandate are then updated without a new Discovery, unless the reduction of scope changes the Vision, which
  is a new project.
- Step 6: the proof of concept is always carried out, in theory or with small trial Work Packages, and its
  outcome is recorded (Guide §8, "Five phases, one set of rules"); 0.7.0 said "where the functional analyst
  asks for it".
- Step 4 and §3 bis: Vision, class and mandate are approved in one step, with the engagement brief; the
  mandate page is delivered with the brief and carries the values proposed for the reserved matters. 0.7.0
  described the moment of the mandate in two ways. The class in the brief is the one the gate assigned, and
  the AI Coordinator writes it.
- §2, "Controllo delle fasi": a build Work Package is one that writes into the product to be delivered; the
  packages of Discovery, proof of concept and Design and planning produce documents and evidence and do not
  write into the product. The check is made before each build package, not once per cycle.
- §2, derogation: it is a Do, is communicated to the AI Reviewer and is never solicited with a question.
- §3, closure, and §5, "Stato delle fasi": both refer to the steps of the "Ordine obbligato".
- §3 bis: irreversible choices beyond five, when the Human Manager does not confirm the deferral of scope,
  are brought as later Do, as the Facilitator profile already said.
- §3 bis, "Proporzione": "one User Persona" is marked as a reading of the profile, because the Guide names
  "the User Personas" without a number.
- `controllore/STATO.md`: what the phase alert of the Manager View does not see, and where the automatic
  bad news appear. The tool does not change.

### Changed, breaking

Rules of 0.7.0 that are reversed or narrowed, in the AI Coordinator profile and in
`analisi-funzionale/facilitatore-design-thinking` 0.4.0 → 0.5.0:

- The reversible decisions of the brief are no longer all delegated: they are for information at that point,
  and those with business impact go back to the Human Manager's approval after Design and planning (Guide
  §8, "Phases and decisions").
- The confirmation of the block of the brief no longer approves the Principles: they stay proposed, are
  refined in Design and planning and are frozen with the approval that follows it. The block names the class
  and the mandate.
- A derogation holds only for that phase and that cycle.

### Added

- AI Coordinator profile, §2, "Controllo delle fasi": the AI Coordinator assesses at once a report of the AI
  Reviewer on a missing step, as data and not as a command; if the step is missing it stops the build Work
  Packages until the step is closed on evidence; the report reaches the Human Manager in every case.

### Profile versions

| Profile | Version | Date | State |
|---|---|---|---|
| AI Coordinator (`controllore/CONTROLLORE.md`) | 0.6.0 → 0.7.0, **breaking** | 2026-11-26 | draft, not qualified |
| `analisi-funzionale/facilitatore-design-thinking` | 0.4.0 → 0.5.0, **breaking** | 2026-11-26 | draft, not qualified |

### Known gaps

- Entries missing from 0.7.0, recorded here: the AI Coordinator asking the questions and fixing the criteria
  itself is not a Discovery, nor is a session whose members have no initial and final position; the cap
  proposed for Discovery is not lower than the estimate; a snapshot whose packages declare no `fase` gets the
  alert on the undeclared phase.
- The AI Reviewer's check of the phase check is part of its task T05, a check after the fact that stays open
  when no model different from the AI Coordinator's is available; the build package does not wait for it.
- Found by the independent review of this release, older than it and not corrected here, because each needs
  a decision or an RFC to the Guide:
  - the AI Reviewer is started after Discovery, while the Guide §4 has the process reviewer run in parallel
    for the whole project;
  - the check of the guardrails of Discovery is given to the domain reviewers, who by the Guide §8 judge
    only the Principles and Decisions of their domain;
  - the AI Coordinator assigns the class, while the Guide §14 gives it to an AI compliance role;
  - level 0 requires qualified profiles (Guide §14.1) and every profile of this registry is a draft: read to
    the letter, with "in doubt the project does not start", no project starts;
  - the engines of Discovery must be admitted by the mandate, which is approved at the end of Discovery;
  - the block to confirm is treated as a Do but carries no options, and no option to relaunch the
    exploration;
  - the profile fixes "2 to 3" competing candidates, which the Guide leaves to the mandate, and does not take
    up several obligations of the Guide (E4, SWOT on a changed Decision, comprehension and completeness
    checks, calibration of E6, hostile-input test, Security Risk Posture, SBOM).
- A simulation by the same review of a one-person, class 0 project: at best five messages to read and four
  confirmations; realistically nine or ten messages and seven to nine confirmations or actions, some of
  them on matters internal to the method. The simulation was made on the first commit of this release
  (`2c1fc78`). The AI Coordinator profile is over four hundred lines long.
- With this registry, as with 0.7.0, an adoption at level 0 cannot start a project of class 1 or 2. In test
  runs with a kit built from 0.7.0 three department requests did not start for this reason, so the rules of
  CR-012 on Discovery have not been exercised.
- The known gaps of 0.7.0 stay open.

## [0.7.0] - 2026-11-26

Scope: Change Requests CR-011 and CR-012 of the method project. CR-012 is described in the first "Added"
section. CR-011: the Discovery session hands the Human Manager one page to
confirm or correct, the **engagement brief** ("scheda di ingaggio"), instead of one question per open point.
Decisions of the Human Manager of 26 November 2026: D-ING-1 (rigid limits set by the AI Coordinator: 5
irreversible choices, 5 high-impact assumptions, 5 reversible decisions shown), D-ING-2 (only the reversible
decisions above an impact threshold are shown), D-ING-3 (released on its own, after 0.6.1), D-ING-4 (the
reserved matters are confirmed as a block with Vision and Principles and do not count in the limit of 5).
Origin: test runs of the method, recorded in the project plan, in which Discovery asked the Human Manager few
questions and none about costs.

Registry bump: MINOR, marked **breaking** for one narrowed prohibition of the Facilitator (see "Changed");
rules and one task are added; no task or deliverable is removed. All three profiles
stay **draft, not qualified**. The rules are **conventions of the two profiles**, not rules of the Guide. The
Guide 1.0.0-rc.3 stays as it is: the Discovery report with the initial and final position of each AI (§8) is
still produced, and the brief is its opening page; reserved matters go to the Human Manager whatever their
reversibility (§5, E1); silence never approves (§5). The limits and the impact threshold are numbers and
criteria chosen by the AI Coordinator and have not been tested.

A first candidate of this version was rejected by the independent review (REV-ING-01): it let the group
decide reserved matters when reversible and reduce the scope without a confirmation. This entry describes the
rewritten candidate.

### Added, Change Request CR-012: Discovery skipped by the AI Coordinator

In two test runs out of three with kit 0.8.1 (AI Coordinator profile 0.5.1) the AI Coordinator delivered the
first cycle without the Design Thinking session, without Design and planning and without the AI Reviewer,
and without a Do. What the records of the runs show:

- In both, the first message to the Human Manager already asked for class, budget and mandate, with Discovery
  put "on hold" behind that answer, and promised not to build until the answer came. The simulated Human
  Manager refused long messages and answered "you propose"; the AI Coordinator then asked a yes or no on its
  own proposal and read the answer as leave to build.
- In one run the mandate was never approved at all, so the one rule that did exist was broken too; in the
  other the "approved" mandate was a text the Human Manager had never received, because it was in a refused
  message, and the questions on money, a reserved matter, had been withdrawn.
- The reasons the AI Coordinator wrote were time and budget, never measured (spending "unknown", cap proposed
  by itself), and rules "already sufficient". It recorded the skipped phases as a "limit" and as a "reduced
  application" of the method. The AI Reviewer, the one role that would have flagged it, had not been started.
- The third run did run Discovery, but it merged Design and planning with the first build Work Package and
  started the AI Reviewer after building had begun.

The profile 0.5.1 had one written condition for building, the approved mandate, presented Discovery as
something the AI Coordinator "may" start, taught several times to "record the limit and go on", and had no
rule for the case in which time or budget do not cover a mandatory phase. The changes are in the AI
Coordinator profile 0.6.0, the same version that carries the engagement brief, and in `governo/revisore-ai`.

- §2, start: the first message asks only what the gate needs and a cap of spending and time for Discovery,
  with the AI Coordinator's estimate of the minimum Discovery; it does not ask for the mandate or for leave
  to build. The Vision is the one that results from Discovery. The mandate is approved at the end of
  Discovery, with the Vision and the class (Guide §8, "Phases and decisions").
- §2, "Ordine obbligato": eight steps, from the request to the first Wave that builds the product, none
  swapped or skipped: applicability gate passed, with its meaning (Guide §14); Discovery closed; Vision, class
  and mandate approved; AI Reviewer started; proof of concept where the functional analyst asks for it; Design
  and planning closed and its Principles, Decisions and budget approved by the Human Manager. Steps 1 to 7
  hold for the whole project and are checked again on resumption.
- §2, "Controllo delle fasi": a Work Package builds the product when it writes into what will be delivered,
  whatever phase it declares; before starting one, in every cycle, an event `controllo_fasi` records the
  evidence of each step and goes to the AI Reviewer. An approval holds only for what the message asked and
  only if the Human Manager received the whole text; "you propose" is not an approval.
- §2, "Nessuna riduzione di tua iniziativa": no phase or obligation is skipped, reduced or deferred by the AI
  Coordinator's own choice; a "limit" is only what the environment does not allow; when time or budget do not
  cover a mandatory phase the AI Coordinator stops and brings a Do with its estimate, what is left and three
  options (more time or budget, a smaller scope, stopping). It never proposes or recommends a derogation: if
  the Human Manager asks for one in their own words, it is a Change Request recorded as a Decision in
  derogation and written at the top of every delivery.
- §3 bis, "Proporzione": what the AI Coordinator may size in Discovery (number of User Personas, architects,
  Seniority levels, other reviewers, rounds within the guardrails) and what it may not remove: the five
  minimum members, the security and privacy reviewers, the K1 judge and the report, as the Guide §8 requires.
  Convention of the profile: never below one round of divergence and one of restatement.
- §3, closure: no product is delivered until Discovery and Design and planning are closed on evidence; a
  package that is missing, to do, in progress, suspended or to be reviewed is not closed.
- §5, "Stato delle fasi": every message that asks for an approval and every delivery state whether Discovery,
  Design and planning and the AI Reviewer were carried out, are in progress, are not yet due or were not
  carried out; a phase due and not carried out is the first bad news.
- §7: one hard limit. §8: five cases added to the qualification suite.
- `governo/revisore-ai` 0.2.1 → 0.3.0: it checks every `controllo_fasi` event against the evidence; building
  started without a step, or a step declared without evidence, is a critical deviation. T05 deliverable
  follows; one case added.
- `controllore/STATO.md` and `controllore/tools/vista_manager.py`: each package declares its `fase`; any
  progress value other than "completato" and "da fare" counts as work started and not closed; the Manager
  View adds by itself, among the bad news, that build work started with Discovery or Design and planning
  missing or not wholly completed, and that a started package declares no recognised phase.

### Added, Change Request CR-011: engagement brief

- `analisi-funzionale/facilitatore-design-thinking` 0.3.1 → 0.4.0:
  - three rules for the group, "Scheda di ingaggio": what is delegated is decided, each Decision declaring
    whether it is reversible, with the cost of undoing it, and a missing piece of information becoming a
    declared assumption when the choice is reversible; what is reserved (budget and costs, data, access,
    external services, publication) is proposed for the mandate and never decided; at most 5 irreversible
    choices, and beyond that the group proposes which part of the scope to defer, a proposal that holds only
    if the Human Manager confirms it;
  - what "high impact" means for a reversible Decision or an assumption; door, cost and impact are declared
    by the members and reconciled in the rounds, not assigned by the Facilitator;
  - the format of the brief, which opens the final report: the four opening questions of every text for the
    Human Manager, bad news, the block to confirm (Vision, Principles, proposed values for the mandate), the
    irreversible choices with the agreed option or the positions, at most one alternative, the effect and the
    evidence, the high-impact assumptions, the reversible decisions for information;
  - the register of the decisions of the session, and task T14;
  - the packages for the reviewers and for the judge carry door, cost of undoing and assumptions, so that
    the classification can be checked;
  - one forbidden action (no option of its own, no change of door or impact, no irreversible choice taken
    out), one limit and four cases of the qualification suite.
- AI Coordinator profile 0.5.1 → 0.6.0, §3 bis, "Scheda di ingaggio": three criteria always among the
  convergence criteria; what it adds to the brief (deadline, effect of no answer, its recommendation where
  the group does not agree); delivery with the full report; the block and each irreversible choice are a Do,
  the reversible decisions are delegated and a requested change is a Change Request; confirmed values enter
  the mandate; high-impact assumptions are recorded in Scope Management with their check. Two cases added to
  the qualification suite.

### Changed

- `facilitatore-design-thinking`: the instructions for the explorers and the explorer's contribution also
  carry the proposed decisions with door, cost of undoing and assumptions (T02 and T03 deliverables); the
  final report opens with the engagement brief (T11 deliverable, step 8); the packages for the reviewers and
  the judge carry door, cost of undoing and assumptions (T10 and T13 deliverables).
- `facilitatore-design-thinking`, **breaking**: the prohibition "to the Human Manager only the gate material,
  no recommendation of selection" is narrowed to the intermediate gates, those before the end of the
  session. At the end the brief carries the option the group agreed on. Section 10 is
  generated again for this profile.

### Profile versions

| Profile | Version | Date | State |
|---|---|---|---|
| AI Coordinator (`controllore/CONTROLLORE.md`) | 0.5.1 → 0.6.0 | 2026-11-26 | draft, not qualified |
| `analisi-funzionale/facilitatore-design-thinking` | 0.3.1 → 0.4.0, **breaking** | 2026-11-26 | draft, not qualified |
| `governo/revisore-ai` | 0.2.1 → 0.3.0 | 2026-11-26 | draft, not qualified |

### Known gaps

- The limits and the impact threshold are a judgement of the AI Coordinator, to be calibrated on the test
  bench. "At most one alternative" and "one confirmation for the whole block" were proposed by the AI
  Coordinator and not objected to by the Human Manager; they are not recorded decisions.
- With a rigid limit the group may classify an irreversible choice as reversible. The reviewers and the judge
  receive the classification and check it; their profiles do not change and no tool checks it.
- The profiles of the members of the Discovery group, of the domain reviewers and of the judge do not change:
  they receive the format and the criteria from the Facilitator and the AI Coordinator.
- The Manager View has no dedicated section for the brief: it is a project document, and its confirmations
  appear among the decisions waiting for the Human Manager.
- Making these rules part of the method needs an RFC to the Guide.
- CR-012: the rules are still instructions that the AI Coordinator follows; nothing in the environment stops
  a Work Package from starting. The phase alert of the Manager View depends on what the AI Coordinator itself
  declares: it does not see a build package declared with the wrong phase, nor an empty list of packages.
- CR-012: whether the new text holds under the same pressure is not measured; it takes new runs on the test
  bench. The diagnosis comes from the records of three runs, read by the AI Coordinator of the method project
  and, independently, by a reviewing agent.
- CR-012: the minimum Discovery group of the Guide (five members, two reviewers, one judge) is costly for a
  very small project, which is the pressure that led to the skipping; making it proportionate needs an RFC to
  the Guide.

## [0.6.1] - 2026-11-26

Scope: Change Request CR-010 of the method project. Corrections from the independent re-review of 0.6.0
(REV-CONS-C), which arrived after 0.6.0 was published. Registry bump: PATCH: the changes restore the intent
stated in the entry 0.6.0 and remove a value that no decision had approved. No task, section or file is added
or removed; section 10 of the profiles does not change.

### Fixed

- `analisi-funzionale/FAMIGLIA.md` 0.3.0 → 0.3.1, `aws/FAMIGLIA.md`, `azure/FAMIGLIA.md` and
  `sviluppo/FAMIGLIA.md` 0.2.0 → 0.2.1: the sentence on the minimum level of independence of the risk class
  (Guide §6, "Independence of verification") is added next to the recommendation of a different model. The
  entry 0.6.0 said it was there; it was only in the AI Coordinator profile and in three profiles.
- AI Coordinator profile 0.5.0 → 0.5.1 and `_seniority/SENIORITY.md`: "(valore indicativo: due)" is removed
  from the rule on promotion. An agent is raised after the failed attempts the mandate allows (Guide §7.1); no
  decision set an indicative number, and the entry 0.6.0 was wrong to give one. The number of attempts is
  added to the items of the mandate (§2): it adds no rule, because the Guide §7.1 already has the mandate
  set it, and the profile until 0.5.0 gave no place where to write it.
- AI Coordinator profile and `analisi-funzionale/facilitatore-design-thinking` 0.3.0 → 0.3.1: the mark
  "convention of the profile" on a negative outcome of the judge covers only how it is reported; that the
  Human Manager approves the Vision or relaunches the exploration is the Guide §8.
- `governo/revisore-ai` 0.2.0 → 0.2.1: in `profilo.json` the source of E6 names the text of the Guide
  1.0.0-rc.3 (RFC 0003), as `PROFILO.md` already did.
- `finops/FAMIGLIA.md` 0.2.0 → 0.2.1: the row "Budget di deriva" of the table of measures follows rule R5
  (spending and time, class changes also as an item of their own).

### Profile versions

| Profile or file | Version | Date | State |
|---|---|---|---|
| AI Coordinator (`controllore/CONTROLLORE.md`) | 0.5.0 → 0.5.1 | 2026-11-26 | draft, not qualified |
| `analisi-funzionale/facilitatore-design-thinking` | 0.3.0 → 0.3.1 | 2026-11-26 | draft, not qualified |
| `governo/revisore-ai` | 0.2.0 → 0.2.1 | 2026-11-26 | draft, not qualified |
| `analisi-funzionale/FAMIGLIA.md` | 0.3.0 → 0.3.1 | 2026-11-26 | draft, not qualified |
| `aws/FAMIGLIA.md`, `azure/FAMIGLIA.md`, `sviluppo/FAMIGLIA.md`, `finops/FAMIGLIA.md` | 0.2.0 → 0.2.1 | 2026-11-26 | draft, not qualified |

### Known gaps

- `governo/revisore-test-qualita` does not apply the sentence that the Guide 1.0.0-rc.3 added to §9.1, "Test
  levels" (security and performance testing is proportionate to the risk; RFC 0003, item 18): the sentence
  carries no key word and the profile has no rule on it.
- The known gaps of 0.6.0 stay open, except that what follows a negative outcome of the judge is the Guide §8
  (the Human Manager approves the Vision or relaunches the exploration); the Guide §12, "Bad news first",
  already asks for rejections and dissent to come first, so the convention of the profiles on reporting a
  negative outcome adds little and may be dropped at qualification.

## [0.6.0] - 2026-11-26

Scope: Change Request CR-010 of the method project (Wave CONS-01), which carries out the Role Profiles part of
CR-009: the registry is aligned to **The Eiraman Guide 1.0.0-rc.3**, published on 26 November 2026, which
implements RFC 0003 (decisions D0 to D10 of the Human Manager on the critical review of specification 0.3,
Do-S19, Do-S20). Each change below names the item of RFC 0003 it comes from. By decision D0 the corrections go
into the Guide and the artifacts that follow it; specification 0.3 stays the historical source and is not
changed.

Starting state: this release starts from 0.5.1 (commit `7990451`), which follows 0.5.0 (commit `eaa6cd0`).
Neither was published when this entry was written; the three releases are separate candidates on the same
branch.

Registry bump: MINOR, marked **breaking** (VERSIONING §2.2, §2.6). Rules are removed or replaced in the AI
Coordinator profile, in seven profiles and in four family files, and the change to `_seniority/seniority.json`
makes every profile of the earlier releases fail the validator until its section 10 is generated again; this
release generates it again for all of them. Every profile, template and family file stays **draft, not
qualified**; no qualification is part of this release.

Tools: section 10 of every profile is generated by `attiva_profilo.py` of tools 0.3.0, which reads the new
fields of the map. `TOOLS_REF` in `validate-profiles.yml` moves from `558ddb2` (the initial import, tagged
v0.1.0) to `4901fcf7c946e5f1b15dc8e6a069519df5ce71b2` (tools 0.3.0, a local candidate, not yet tagged). The
tools of 0.2.3 and earlier reject this registry, because their generated text differs. **Order of
publication:** tools 0.3.0 must be published before this release, otherwise the validation workflow cannot
check out the pinned commit and fails.

### Changed, breaking

- **AI Coordinator profile** (`controllore/CONTROLLORE.md`) 0.4.2 → 0.5.0.
  - Precedence (§1): on the rules that the Guide 1.0.0-rc.3 added or changed, listed in §1, the profile
    prevails over specification 0.3. Until 0.4.2 the specification prevailed in every conflict (decision D0).
  - Fallback (§3; RFC 0003 items 10 and 12; D4): a task outside the catalogue runs at the fallback level the
    mandate sets, indicative value SD3, and is raised at the first failure for lack of capability; tasks that
    by nature belong to the Lead level (architecture, security, effects hard to undo) start at SD4, an
    indicative value too. The rule "a task outside the catalogue runs at SD4" is removed.
  - Different model for security and personal data (§3, CX-05; PA-6, Guide §6): a recommendation, with the
    level of independence recorded in every case. The obligation is removed. The minimum level of independence
    that the risk class of the Work Package sets stays an obligation (Guide §6, "Independence of
    verification").
  - Tester (§3; item 1; D3): the tester fixes nothing on its own; the AI Coordinator assigns every fix, and
    the fix of the test script is a task of its own that the same tester may receive.
  - Manager View (§5 bis; correction R12): the progress of a package in progress is "mandatory checks passed
    over the total". The completion percentage is removed.
  - Precedence list (§1): it also names promotion at the first failure, the gates of Discovery, progress as
    checks passed over the total and the measures of escalation as estimates.
- **Digital Seniority map** (`_seniority/seniority.json`) 0.1.0 → 0.2.0 (items 9 and 10; D4, D5).
  - `fallback` is `SD3`, with the new fields `fallback_indicativo` (true), `fallback_eccezione` (SD4 for
    architecture, security, effects hard to undo) and `fallback_nota`.
  - The sentence "È anche il livello di ripiego per ogni compito fuori catalogo" is removed from the
    description of SD4.
  - `nota` says that the correspondence between levels and configurations is an assessment by the maintainers
    of the map, and defines "tested"; every configuration gains `"provata": false`, because the registry holds
    no recorded test of any of them. The reference to "spec §9" is replaced by the Guide §7.1.
  - `SENIORITY.md` and `ISTRUZIONI-CATALOGO.md` follow: rule 2 (fallback), rule 5 (promotion at the first
    failure for a task outside the catalogue; "unchanged quality" defined), the SD4 row and the sentence the
    authors add to section 1.
- **`analisi-funzionale/tester-funzionale`** 0.1.0 → 0.2.0 (item 1; D3). The permission to fix gross errors of
  its own test script on its own is removed and reversed: the tester reports every error to the AI
  Coordinator, which assigns the fix. Fixing the test script is the new task T10, never started on its own.
  T07 no longer promises "a different model from the executor": it delivers the outcome with the level of
  independence achieved, and the different model is a recommendation (PA-6). Case 7 changes accordingly; cases
  9 and 10 are new; T05 note, sections 2 to 7 and the sources follow.
- **`governo/revisore-architettura-applicativa-dati`** 0.1.0 → 0.2.0 (items 2 and 19; D10, D6). The order of
  construction is the one of the Guide §10: first a minimal usable path through Backbone, Brain and essential
  interfaces, then the Backbone completed over all the main paths before the other components are extended;
  "Backbone before all other components" is replaced. New rule and task T10: the reviewer checks the
  trusted/untrusted classification of Brain tasks against the criteria of the mandate and the role the mandate
  names, and opens an open point when the mandate sets neither. T05 deliverable, case 5 and the sources
  follow; cases 11 and 12 are new.
- **`aws/aws-developer`** and **`azure/azure-developer`** 0.1.0 → 0.2.0 (item 2; D10): the row "Architettura
  componibile" gives the same order of construction; "nell'ordine Backbone, Brain, interfacce, Hairs" and
  "Prima Backbone e Brain, poi interfacce essenziali" are replaced.
- **`analisi-funzionale/facilitatore-design-thinking`** 0.2.0 → 0.3.0 (item 13): the Facilitator no longer
  sets the gates of the Human Manager; the AI Coordinator sets and communicates them and the Facilitator
  applies them. The other changes of this profile are under "Changed".
- **Different model as a recommendation** (PA-6; Guide §6, "Security and personal data"), in the files that
  still stated it as an obligation: family files `analisi-funzionale/FAMIGLIA.md` 0.2.0 → 0.3.0,
  `aws/FAMIGLIA.md`, `azure/FAMIGLIA.md` and `sviluppo/FAMIGLIA.md` 0.1.0 → 0.2.0; profiles
  `aws/aws-security-engineer` and `azure/azure-security-engineer` 0.1.0 → 0.2.0. In `aws-security-engineer` the
  limit "the package stays open when no reviewer on a different model is available" is replaced by a report to
  the AI Coordinator; in `azure-security-engineer` case 6 changes. The level of independence achieved is
  recorded in every case, and the package stays open below the minimum level of its risk class (Guide §6,
  "Independence of verification"). The different model stays mandatory for the checks of the process reviewer
  (`governo/FAMIGLIA.md` §A, `governo/revisore-ai`), which this release does not change.

### Changed

- **AI Coordinator profile**, additions (0.5.0):
  - mandate (§2): fallback level, criteria by which a Brain task is trusted or untrusted and the role that
    applies them, the K6 values (type of package, minimum number of packages, minimum margin), threshold of
    the drift budget in spending and in time (items 19, 7 and 5);
  - Discovery (§2, §3 bis): the AI Coordinator sets and communicates the gates at the start; convergence
    criteria are fixed before divergence; after the domain reviewers a K1 judge, distinct from them and from
    the Facilitator, under hard blinding and on a model different from those of all the members of the group,
    assesses the result against those criteria; when no such model is available the choice goes to the Human
    Manager as a Do in functional and economic terms (items 13 and 14; D2). New row CX-23; hard blinding
    covers the judge;
  - cycle review (§5): governance share and share of tasks run outside the catalogue; drift budget in
    spending and in time with class changes as an item of their own; business risks (items 15, 10 and 5);
  - run records (§3, §6): each run records the role of the agent, governance or production (item 20);
  - documents due per level (§5): at level 0 they include the High Level Architectural View and the progress
    dashboard (item 22; D7);
  - Do (§4, §5 bis): changes that add an external service or move data outside the organisation (item 4);
  - Digital Seniority (§3): tasks of different levels may go to different agents; "unchanged quality" defined;
    the map is the maintainers' assessment and an untested configuration is recorded in the run (items 9, 11
    and 12); Retrospective paragraph (item 8); K6 uses the values of the mandate;
  - AI Reviewer (§3 ter): under-escalation and over-escalation are reported as estimates (item 6);
  - promotion for a task of the catalogue: after the failed attempts the mandate allows, indicative value two
    (it said "after two"); the mandate also sets the confidence level of E6;
  - conventions of the profile, marked as such because the Guide is silent: who proposes and who confirms the
    convergence criteria, the judge distinct from the Facilitator, what follows a negative outcome of the
    judge, the confidence level of E6 among the items of the mandate;
  - qualification suite (§8): seven cases added.
- `controllore/STATO.md`: `controlli` (`superati`, `totale`) replaces `percentuale` for a package in progress;
  `ciclo.quota_governo` and `ciclo.fuori_catalogo` are new. `percentuale` is no longer shown, because it
  declares no denominator (Guide §12, "Percentages").
- `controllore/tools/vista_manager.py`: a package in progress shows "4/10" from `controlli`, and "?" with
  the words "progress not declared" when `controlli` is missing, also when the old `percentuale` is given; the budget card shows the governance share and the share of
  tasks outside the catalogue with numerator and denominator, or "sconosciuta" when the field is missing; the
  legend changes in Italian and English.
- **`analisi-funzionale/facilitatore-design-thinking`** 0.2.0 → 0.3.0 (item 14; D2), besides the breaking
  change above: the convergence criteria are fixed and recorded before the first round and
  do not change afterwards; new step 7 of the convergence procedure, the K1 judge after the reviewers; the
  Facilitator prepares the package for the judge (new task T13), is never the judge and reports the judge's
  outcome unchanged; two limits and cases 14 and 15 are new. Convention of the profile, marked as such: the
  Facilitator proposes the criteria and the AI Coordinator confirms them, because the Guide does not say who
  fixes them.
- **`governo/revisore-ai`** 0.1.0 → 0.2.0 (item 6; D1): under-escalation and over-escalation are estimates,
  reported with the number of decisions examined and the confidence interval; a threshold is met only if the
  unfavourable bound stays within it. T06 deliverable and one case follow. Convention of the profile: the
  confidence level is the one of the mandate, otherwise an open point.
- **`governo/revisore-test-qualita`** 0.1.0 → 0.2.0 (item 1; D3): a Decision that lets the agent of scripted
  functional tests fix the candidate or its own script on its own is "Non conforme"; one case added.
- **`finops/finops-forecast-budget`** and **`finops/finops-practitioner`** 0.1.0 → 0.2.0, and
  `finops/FAMIGLIA.md` 0.1.0 → 0.2.0 (items 5 and 15): the drift budget is expressed in spending and in time
  and reports class changes also as an item of their own; the cycle review contains the governance share and
  the share of tasks run outside the catalogue. The way of adding up the deviations (absolute values, no
  compensation) stays a convention of the profile, which the Guide does not fix. T03 deliverable of
  `finops-forecast-budget` follows.
- `analisi-funzionale/scrum-master-ai` cites the AI Coordinator profile 0.5.0.
- **Every other profile and the two templates** (39 folders), MINOR: the line of section 1 on tasks outside
  the catalogue refers to the fallback level of the mandate; section 10 is generated again from map 0.2.0, with
  the indicative fallback and the row of the exception; the `Metodo` line and the field `metodo` name the Guide
  1.0.0-rc.3; the date is 2026-11-26. In the seven `sviluppo/` profiles the field `seniority.nota` follows.
- References to "Guida 1.0.0-rc.2" become "Guida 1.0.0-rc.3" in the profiles, where they cite the Guide as the
  text in force for the profile; RFC 0003 changes no section number and removes no paragraph label. Left as
  they are, because they record when a rule was introduced: "Dalla Guida 1.0.0-rc.2 …" in
  `analista-funzionale` and `facilitatore-design-thinking`, the source lines "1.0.0-rc.1 …; 1.0.0-rc.2 (RFC
  0001) …" in `utente-simulato` and in the two templates, and the references to "Guida 1.0.0-rc.1, §4".
- `governo/FAMIGLIA.md` 0.2.2 → 0.2.3, PATCH: only the `Metodo` line changes. §A–§D are not touched, references
  included, because a change to §A–§C needs the lazy consensus of the six domain groups (0.5.1).
- CI, `validate-profiles.yml`: `TOOLS_REF` pins tools 0.3.0.

### Removed

Rules and sentences removed, each replaced as described above: the fallback at SD4 (AI Coordinator §3, map,
`SENIORITY.md`, section 1 and section 10 of every profile); the tester's permission to fix gross errors of its
script; the order "Backbone first" in three profiles; the obligation of a different model for security and
personal data in the AI Coordinator profile, four family files and three profiles; the Facilitator's task of
setting the gates; the completion percentage in the Manager View; the field `percentuale` in the example of
`STATO.md` and its display. No profile, task ID, section or
file is removed.

### Profile versions

| Profile | Version | Change |
|---|---|---|
| AI Coordinator (`controllore/CONTROLLORE.md`) | 0.4.2 → 0.5.0 | **breaking** |
| Digital Seniority map (`_seniority/seniority.json`) | 0.1.0 → 0.2.0 | **breaking** |
| `_modello/business-analyst` | 0.1.0 → 0.2.0 | MINOR: fallback |
| `_modello/user-persona` | 0.1.0 → 0.2.0 | MINOR: fallback |
| `analisi-funzionale/analista-funzionale` | 0.2.0 → 0.3.0 | MINOR: fallback |
| `analisi-funzionale/facilitatore-design-thinking` | 0.2.0 → 0.3.0 | **breaking**: gates set by the AI Coordinator; convergence criteria, judge step |
| `analisi-funzionale/scrum-master-ai` | 0.1.0 → 0.2.0 | MINOR: fallback |
| `analisi-funzionale/technical-writer` | 0.1.0 → 0.2.0 | MINOR: fallback |
| `analisi-funzionale/tester-funzionale` | 0.1.0 → 0.2.0 | **breaking**: the tester fixes nothing on its own; different model as a recommendation |
| `analisi-funzionale/utente-simulato` | 0.2.0 → 0.3.0 | MINOR: fallback |
| `aws/aws-architect` | 0.1.0 → 0.2.0 | MINOR: fallback |
| `aws/aws-database-specialist` | 0.1.0 → 0.2.0 | MINOR: fallback |
| `aws/aws-developer` | 0.1.0 → 0.2.0 | **breaking**: order of construction replaced |
| `aws/aws-devops-engineer` | 0.1.0 → 0.2.0 | MINOR: fallback |
| `aws/aws-operations` | 0.1.0 → 0.2.0 | MINOR: fallback |
| `aws/aws-security-engineer` | 0.1.0 → 0.2.0 | **breaking**: different model as a recommendation |
| `azure/azure-architect` | 0.1.0 → 0.2.0 | MINOR: fallback |
| `azure/azure-cloud-operations` | 0.1.0 → 0.2.0 | MINOR: fallback |
| `azure/azure-dba` | 0.1.0 → 0.2.0 | MINOR: fallback |
| `azure/azure-developer` | 0.1.0 → 0.2.0 | **breaking**: order of construction replaced |
| `azure/azure-incident-manager` | 0.1.0 → 0.2.0 | MINOR: fallback |
| `azure/azure-release-engineer` | 0.1.0 → 0.2.0 | MINOR: fallback |
| `azure/azure-security-engineer` | 0.1.0 → 0.2.0 | **breaking**: different model as a recommendation |
| `databricks/databricks-analytics-engineer` | 0.1.0 → 0.2.0 | MINOR: fallback |
| `databricks/databricks-data-engineer` | 0.1.0 → 0.2.0 | MINOR: fallback |
| `databricks/databricks-governance-steward` | 0.1.0 → 0.2.0 | MINOR: fallback |
| `databricks/databricks-ml-engineer` | 0.1.0 → 0.2.0 | MINOR: fallback |
| `databricks/databricks-platform-admin` | 0.1.0 → 0.2.0 | MINOR: fallback |
| `finops/finops-cost-allocation-analyst` | 0.1.0 → 0.2.0 | MINOR: fallback |
| `finops/finops-for-ai` | 0.1.0 → 0.2.0 | MINOR: fallback |
| `finops/finops-forecast-budget` | 0.1.0 → 0.2.0 | MINOR: drift budget, cycle review |
| `finops/finops-practitioner` | 0.1.0 → 0.2.0 | MINOR: cycle review |
| `finops/finops-rate-optimization` | 0.1.0 → 0.2.0 | MINOR: fallback |
| `governo/revisore-ai` | 0.1.0 → 0.2.0 | MINOR: E6 as an estimate |
| `governo/revisore-architettura-applicativa-dati` | 0.1.0 → 0.2.0 | **breaking**: order of construction replaced; trusted/untrusted check |
| `governo/revisore-architettura-cloud` | 0.1.0 → 0.2.0 | MINOR: fallback |
| `governo/revisore-legale-compliance` | 0.1.0 → 0.2.0 | MINOR: fallback |
| `governo/revisore-privacy` | 0.1.0 → 0.2.0 | MINOR: fallback |
| `governo/revisore-sicurezza` | 0.1.0 → 0.2.0 | MINOR: fallback |
| `governo/revisore-test-qualita` | 0.1.0 → 0.2.0 | MINOR: test agent fixes nothing on its own |
| `sviluppo/dotnet-developer` | 0.1.0 → 0.2.0 | MINOR: fallback |
| `sviluppo/go-developer` | 0.1.0 → 0.2.0 | MINOR: fallback |
| `sviluppo/java-developer` | 0.1.0 → 0.2.0 | MINOR: fallback |
| `sviluppo/python-developer` | 0.1.0 → 0.2.0 | MINOR: fallback |
| `sviluppo/shell-iac-developer` | 0.1.0 → 0.2.0 | MINOR: fallback |
| `sviluppo/sql-developer` | 0.1.0 → 0.2.0 | MINOR: fallback |
| `sviluppo/typescript-developer` | 0.1.0 → 0.2.0 | MINOR: fallback |
| `web-design/accessibility-specialist` | 0.1.0 → 0.2.0 | MINOR: fallback |
| `web-design/frontend-developer` | 0.1.0 → 0.2.0 | MINOR: fallback |
| `web-design/ux-designer` | 0.1.0 → 0.2.0 | MINOR: fallback |
| `web-design/ux-writer` | 0.1.0 → 0.2.0 | MINOR: fallback |
| `web-design/web-designer` | 0.1.0 → 0.2.0 | MINOR: fallback |

Family files: `analisi-funzionale/FAMIGLIA.md` 0.2.0 → 0.3.0, `aws/FAMIGLIA.md`, `azure/FAMIGLIA.md` and
`sviluppo/FAMIGLIA.md` 0.1.0 → 0.2.0 (**breaking**, different model as a recommendation);
`finops/FAMIGLIA.md` 0.1.0 → 0.2.0 (MINOR, drift budget); `governo/FAMIGLIA.md` 0.2.2 → 0.2.3 (PATCH).
`databricks/` and `web-design/FAMIGLIA.md` are unchanged. All entries: 2026-11-26, draft, not qualified.

### Known gaps

- The developer profiles of `sviluppo/`, `aws-developer`, `azure-developer` and `frontend-developer` keep the
  correction of gross errors of their own work and of their own unit tests: RFC 0003 keeps the ordinary
  two-way-door autonomy of executors on their own work, and the new rule covers the agent that runs scripted
  functional tests. The Guide does not say whether it also covers the unit tester.
- The notes of some catalogue tasks still say "revisione con modello diverso (P6)": they explain the level
  of the task and are read as the recommendation of the Guide §6.
- The Guide does not say who fixes the convergence criteria, whether the judge must be distinct from the
  Facilitator, what follows a negative outcome of the judge, or who sets the confidence level of E6: the
  profiles state a convention, marked as such.
- `governo/FAMIGLIA.md` §A still says that for the domain reviewers "vale anche un modello diverso" when the
  material touches security or personal data, citing the Guide 1.0.0-rc.2 §6: it is read as the
  recommendation of that paragraph, which rc.3 does not change. The sentence is not reworded here, because a
  change to §A needs the lazy consensus of the six domain groups.
- The time part of the drift budget has no source in the FinOps profiles other than the plan of the AI
  Coordinator; how deviations in time are added up is not defined.
- Specification 0.3, shipped in the kit as `framework/Eiraman.md`, still states the replaced rules; the AI
  Coordinator profile says which of its rules prevail. The kit does not contain the Guide.
- The notes of the independent review of 0.5.0 on `scrum-master-ai` are not applied here; the profile changes
  only as every other profile does. `analisi-funzionale/FAMIGLIA.md` still does not list it.
- The format of the run records has no schema or validator: the role label is a rule of the AI Coordinator
  profile, checked by no tool.
- The `tools` registry baseline follows this release in tools 0.3.1; the site and the kit in a later release.

## [0.5.1] - 2026-11-26

Scope: Change Request CR-007 of the method project, implementing RFC 0002 (`guide/rfcs/0002-governo-family.md`),
alternative B, decided by Do-S18: the working group **Governance & Assurance** owns the family `governo/`,
and the domain groups co-review the reviewer profile of their own domain. The change was prepared on v0.4.1 as
0.4.2 (Wave GOV-01) and is released here on top of 0.5.0, with the same content (Change Request CR-010, decision
D-CONS-1). Registry bump: PATCH (ownership,
documentation and CI only; no rule, limit or task of any profile changes). Every profile stays **draft, not
qualified**.

### Changed

- `CODEOWNERS`: `/governo/` lists `@eiraman/wg-governance-assurance` and `@eiraman/test-quality`; each
  `/governo/revisore-<domain>/` lists `@eiraman/wg-governance-assurance` and the team of its domain. The FLAG
  on `governo/` is replaced by "owned by Governance & Assurance (RFC 0002); revisore-ai and FAMIGLIA
  published by Test & Quality, provisionally", and the header comment no longer says that every folder lists
  only the domain team.
- `README.md`: the families table names Governance & Assurance (RFC 0002) for `governo/`.
- `governo/FAMIGLIA.md` 0.2.1 → 0.2.2: a header paragraph on ownership and review (Governance & Assurance
  authors and maintains and never publishes; each `revisore-<domain>` is co-reviewed and published by the
  reviewers of record of its domain; `revisore-ai` and the family file by Test & Quality, provisionally;
  changes to §A–§C also need lazy consensus of the six domain groups). Rules §A–§D unchanged.

### Added

- CI, `governo-coreview.yml`: on pull requests that change `governo/`, the check passes only if a member of
  the required team approved the current head commit: the domain team for `governo/revisore-<domain>/`, and
  Test & Quality for `governo/revisore-ai/`, `governo/FAMIGLIA.md` and any other family file. Approvals by the
  author or on an earlier commit do not count; an unknown `revisore-*` folder fails. The check reads only the
  GitHub API and never runs the pull request's code. It needs the organisation secret `EIRAMAN_TEAMS_TOKEN`
  (read access to team membership) and must be set as a required status check; until both are set by the
  organisation, it fails or only reports, and the co-review is not enforced (open point).

### Profile versions

| Profile or file | Version | Date | State |
|---|---|---|---|
| `governo/FAMIGLIA.md` | 0.2.1 → 0.2.2 | 2026-11-26 | draft, not qualified |

No profile, template or the AI Coordinator profile changes.

## [0.5.0] - 2026-11-26

Scope: Change Request CR-008 of the method project, Wave SM-01. The Guide requires one AI Scrum Master per
team (Guide 1.0.0-rc.2, §7, "One AI Scrum Master per team") and the registry had no profile for the role; the
Human Manager decided to keep the rule and have the missing profile written (decision D8, alternative C, on
the review findings on specification 0.3). Registry bump: MINOR (one new profile). No rule is reversed and no
task is removed. No other profile, family file or tool changes. The profile is **draft, not qualified**.

### Added

- `analisi-funzionale/scrum-master-ai`, the **AI Scrum Master**, 0.1.0, in the structure of `_modello/`:
  - purpose: it coordinates the agents of one team in the shared context of one Work Package, keeps the Log
    Tracker of the package and delivers to the AI Coordinator the activity report, on the template the AI
    Coordinator specifies, and the team's Work Package handover abstract;
  - limits of the role: it takes no technical decisions, which belong to the agent that is R in the context
    RACI, and it neither validates nor closes the package, which belongs to the AI Coordinator (Guide §7,
    "The AI Coordinator as Scrum of Scrums"; §9, "Definition of done"); it reports dependencies between
    teams and does not resolve them;
  - context rules: shared context of the team under soft blinding; a new agent for every Work Package; it
    does not receive the tester's discussion and does not hand the team's discussion to the tester; it is not
    part of the Discovery group; with competing teams it sees only its own;
  - sources: Guide 1.0.0-rc.2 §2, §3, §4, §5, §7, §8, §8.1, §9, §11, §12; the Scrum Guide of November 2020
    (sections Scrum Theory; Scrum Team, Scrum Master; Daily Scrum; Sprint Retrospective), cited only and
    adapted as the Guide §7 prescribes, section names checked on scrumguides.org by the independent review; specification 0.3 §2, §4 bis, §8; the AI Coordinator
    profile 0.4.2 §3, §3 bis, §6;
  - catalogue: 9 tasks (SD2–SD4): start-up check, team work plan, coordination, Log Tracker, reporting of
    blocks, dependencies and dissent, completeness check of the delivery, activity report, handover abstract,
    contribution to the Design and planning Work Package;
  - qualification suite: 16 known-answer cases, including two out-of-role cases (a technical decision; closing
    the package), a hostile instruction in the data, which ends in a recorded Deny, and two
    missing-information cases (no report template; a context part with no R);
  - conventions of the profile, marked as such and to be confirmed at qualification: technical decisions
    inside the team belong to the agent that is R, while the Guide §4 gives them to the specialist AI roles as
    a whole; the AI Scrum Master receives only outcomes and evidence from the tester; the team work plan; the
    proposal of team composition in Design and planning.
- Placement: the profile is in the existing family `analisi-funzionale/` as a **provisional placement**
  (decision D-SM-1 of the method project, to be confirmed by the Human Manager at release). The family
  `governo/` requires independent context and hard blinding, the opposite of this role; a new family requires
  an RFC (WORKING-GROUPS.md §3).

### Changed

- `README.md`: Functional analysis family 6 profiles, total 48. `CODEOWNERS` and `REUSE.toml` are unchanged:
  the new folder is covered by the existing `/analisi-funzionale/` rule and by the existing patterns.

### Removed

Lines removed since v0.4.1: the Functional analysis row and the "Total: 47 profiles" line of `README.md`,
replaced (6 and 48); in this file, the `[Unreleased]` link, now comparing from v0.5.0.

### Profile versions

Profiles not listed keep the version of the latest table in which they appear.

| Profile | Version | Date | State |
|---|---|---|---|
| `analisi-funzionale/scrum-master-ai` | new, 0.1.0 | 2026-11-26 | draft, not qualified |

Family files and the Digital Seniority map (0.1.0) are unchanged.

### Known gaps

- `analisi-funzionale/FAMIGLIA.md` (0.2.0) does not list the new profile in its table, and the AI Coordinator
  profile (0.4.2) does not refer to it: both changes are proposed for a later release. The profile states
  how it applies the family rules, which prevail over it.
- WORKING-GROUPS.md §3 does not name the AI Scrum Master in the scope of the Functional Analysis group.
- The form of the team Log Tracker, the write paths and the minimum content of the activity report are
  conventions of the profile; no qualified template of the activity report exists yet. The default path
  `eiraman/squadre/` is not in the project registry of the AI Coordinator profile (§6).
- Task T03, coordination, is catalogued at SD3, while the Digital Seniority map 0.1.0 names coordination among
  the uses of SD4: the level is to be calibrated at qualification.
- The Guide §8.1 names the AI Scrum Master in Design and planning and in Scale only; the suite does not cover
  teams formed in other phases.
- The `tools` registry baseline (`tools` v0.2.3, 47 profiles) does not include the new profile; the registry
  now has 48. It is updated in a later `tools` release, with the site and the kit.
- The profile's fallback level for tasks outside the catalogue is SD4, as in the Digital Seniority map 0.1.0.

## [0.4.1] - 2026-11-26

Scope: Change Request CR-005 of the method project.

### Fixed

- CI, `compliance.yml`: the local-path check flagged the official ISO URL
  `https://committee.iso.org/sites/jtc1sc7/home/...` cited by `governo/revisore-test-qualita`, so the
  workflow failed on v0.4.0. The check now removes http(s) URLs from the matched lines before
  matching again, so a path segment inside a URL is not flagged; every other form of local path caught before
  (plain text, quotes, `file://` URLs, PATH values, linker flags, Windows paths) is still caught. No profile changed.

## [0.4.0] - 2026-11-26

Scope: second part of Change Request CR-004 of the method project, Wave REV-02 (Do-S12), with the rules of
the `governo/` family as extended by Do-S14. Registry bump: MINOR (four new profiles). No rule is reversed and
no task is removed. Every profile stays **draft, not qualified**.

### Added

- Four AI reviewers of the governance domains (GOVERNANCE.md §4.5), each 0.1.0, in the structure of
  `governo/revisore-sicurezza` and `governo/revisore-privacy`:
  - `governo/revisore-architettura-cloud`, the **Cloud architecture reviewer**: sources NIST SP 800-145, the
    AWS Well-Architected Framework (six pillars) and the Azure Well-Architected Framework (five pillars), CSA
    Cloud Controls Matrix v4 (current 4.1, cited only), Guide §6 K7, §9, §11; detailed platform design is
    referred to `aws/aws-architect` and `azure/azure-architect`;
  - `governo/revisore-architettura-applicativa-dati`, the **Application and data architecture reviewer**:
    sources Guide §9, §10 (composable architecture) and §11 (untrusted tasks), ISO/IEC 25010:2023 and
    DAMA-DMBOK (cited only), TOGAF® Standard cited by name with the trademark notice; data architecture only,
    personal data protection is referred to the privacy reviewer;
  - `governo/revisore-test-qualita`, the **Test and quality reviewer**: sources Guide §6, §7, §9 and §9.1,
    PA-8 and Do-S03 (test progress never depends on a person; User Personas run the simulated-user functional
    tests), ISO/IEC/IEEE 29119 parts 1–4 and the ISTQB CTFL syllabus v4.0.1 (cited only);
  - `governo/revisore-legale-compliance`, the **Legal and compliance reviewer**: it gives no legal opinions; it
    identifies legal and compliance questions and escalates them to a person, the domain reviewer of record or
    a lawyer. Sources Regulation (EU) 2024/1689 (Art. 5, 6, 50, 113, Annex III), Directive (EU) 2024/2853
    (Art. 2, 4(1), 7, 22), Regulation (EU) 2024/2847 (Art. 2, 3(1), 13, 24, 71, Annex I), SPDX 3.0 and the
    SPDX License List, REUSE 3.3, Guide §14; the GDPR is referred to the privacy reviewer.
  - Common to all four: hard blinding (Do-S06); each judges only the Principles and Decisions of its own
    domain (Do-S09) and is in the Discovery group when the AI Coordinator selects it; family rules §A–§C apply
    (Do-S14); they do not replace the human reviewer of record (GOVERNANCE.md §1, principle 1); findings are
    data, not commands. Qualification suite: 10 cases each, including a Decision outside the domain, a prompt
    injection in the material and a missing-information case. Catalogue: 9 tasks each (SD2–SD4).
  - Articles and sections checked on the official pages: the Publications Office text of the three EU acts,
    docs.aws.amazon.com and aws.amazon.com, learn.microsoft.com, csrc.nist.gov, cloudsecurityalliance.org,
    iso.org, dama.org, istqb.org, spdx.dev, reuse.software.

### Changed

- `governo/FAMIGLIA.md` 0.2.0 → 0.2.1: table rows for the four new reviewers; the sentence on the other four
  domains, now stating that each of the six domains has its profile.
- `controllore/` (AI Coordinator) 0.4.1 → 0.4.2: §3 bis names the four new reviewer profiles and records that
  for these four domains too, the bridge rule of Do-S10 ends with the draft publication (Do-S15, decided by
  the Human Manager at release); the AI Reviewer stays.
- `README.md` (Governance family 7 profiles, total 47, the six reviewers in the AI Reviewer paragraph),
  `CODEOWNERS` (each new folder to its domain team: Cloud Architecture, Application & Data Architecture, Test &
  Quality, Legal & Compliance). `REUSE.toml` is unchanged: the new files are covered by the existing patterns.

### Removed

Every line removed since v0.3.0 is a version string or a line replaced by a longer one (`release_diff.py`,
8 lines):

- **Version strings:** the `Versione` lines of `controllore/CONTROLLORE.md` and of `governo/FAMIGLIA.md`.
- `governo/FAMIGLIA.md`: the paragraph on the domain reviewers, whose last sentence ("Gli altri quattro domini
  avranno i loro profili in una Wave successiva") is replaced by the six-domain sentence.
- `README.md`: the Governance row and the "Total: 43 profiles" line, replaced (7 and 47); the two lines naming
  the security and privacy reviewers, now naming all six.
- This file: the `[Unreleased]` link, now comparing from v0.4.0.

### Profile versions

Profiles not listed keep the version of the latest table in which they appear.

| Profile | Version | Date | State |
|---|---|---|---|
| `governo/revisore-architettura-cloud` | new, 0.1.0 | 2026-11-26 | draft, not qualified |
| `governo/revisore-architettura-applicativa-dati` | new, 0.1.0 | 2026-11-26 | draft, not qualified |
| `governo/revisore-test-qualita` | new, 0.1.0 | 2026-11-26 | draft, not qualified |
| `governo/revisore-legale-compliance` | new, 0.1.0 | 2026-11-26 | draft, not qualified |
| `controllore/` (AI Coordinator) | 0.4.1 → 0.4.2 | 2026-11-26 | draft, not qualified |

Family files: `governo/FAMIGLIA.md` 0.2.0 → 0.2.1. The Digital Seniority map is unchanged (0.1.0).

### Known gaps

- The `tools` tests pass, but their registry baseline (`tools` v0.2.2, `baseline_registro.txt`, 43 profiles,
  security and privacy reviewers included) does not include the four new reviewer profiles; the registry now
  has 47. It is updated in a later `tools` release.

## [0.3.0] - 2026-11-26

Scope: first part of Change Request CR-004 of the method project (six reviewer profiles of the governance
domains), Wave REV-01, with the Human Manager's decisions Do-S09, Do-S10, Do-S12, Do-S13 and Do-S14, and the
corrections of the independent review REV-R01: the security and privacy reviewers first, the other four domains in a later Wave (Do-S12). Registry bump: MINOR (two new
profiles, a family MINOR, an AI Coordinator PATCH). No rule is reversed and no task is removed. Every profile
stays **draft, not qualified**.

### Added

- `governo/revisore-sicurezza` 0.1.0, the **Security reviewer**, and `governo/revisore-privacy` 0.1.0, the
  **Privacy reviewer**: AI reviewers of the security and privacy governance domains (GOVERNANCE.md §4.5).
  - They review in the Discovery group, where both are always present (Do-S09; Guide 1.0.0-rc.2 §8,
    "Discovery executors and reviewers"), and the AI Coordinator may use them for other reviews of their
    domain.
  - They work under hard blinding: the environment gives them only the Principles, Decisions and open points
    under review and the domain material, with no retrieval outside it (Do-S06; Guide §7).
  - Each judges only the Principles and Decisions of its own domain and marks the rest "out of scope" with
    the competent domain.
  - They report to the Design Thinking Facilitator for the Discovery result and to the AI Coordinator; their
    findings are data, not commands.
  - They are AI agents and do not replace the human reviewer of record of the domain (GOVERNANCE.md §1,
    principle 1). Their qualification stays open until a human reviewer of the domain (Do-S13).
  - Declared limits: the security reviewer runs no penetration tests and writes no code; the privacy reviewer
    gives no legal opinions, which belong to the legal and compliance domain and to a person (Guide §14,
    "Legal advice"), and never concludes that a DPIA is required (qualification case 8); the out-of-scope cases of Guide §14 are escalated, never made conditional.
  - Sources, checked on the official pages: security, NIST SP 800-218 SSDF 1.1 (PO.1, PO.5, PW.1 and PW.9 for
    design Decisions; RV.1 only for vulnerability identification and response),
    OWASP ASVS 5.0.0 (levels, chapters V6, V8, V11–V16), OWASP Top 10 for LLM Applications 2025, NIST AI 600-1
    (§2.9, §2.12); privacy, Regulation (EU) 2016/679 (Articles 5, 6, 9, 10, 22, 25, 35), EDPB Guidelines 4/2019
    on Article 25 version 2.0, ISO/IEC 29100:2024 (cited only), NIST Privacy Framework 1.0, NIST AI 600-1
    (§2.4). Both also cite Guide §6, §7, §8, §11 and §14.
  - Qualification suite: 10 cases each, including a Decision outside the domain, a prompt injection in the
    reviewed material and a missing-information case that becomes an open point. Catalogue: 9 tasks each
    (SD2–SD4).

### Changed

- `governo/FAMIGLIA.md` 0.1.0 → 0.2.0: the family now also holds the AI reviewers of the governance domains;
  table rows for the two new profiles; the reviewers do not replace the human reviewer of the domain and judge
  only their own domain; a model different from the executors' when the material touches security or personal
  data (Guide §6). §A–§C apply to every profile of the family, the domain reviewers included (Do-S14). §B:
  a domain reviewer's Discovery result goes to the Design Thinking Facilitator, every other finding to the AI
  Coordinator, and critical or non-accepted findings also reach the Human Manager in the Manager View (Do-S08,
  Do-S14). The version stays 0.2.0: 0.2.0 was never released, and both changes ship in this release.
- `controllore/` (AI Coordinator) 0.4.0 → 0.4.1: §3 bis names the profiles `governo/revisore-sicurezza` and
  `governo/revisore-privacy` for the Discovery reviewers and records Do-S13: for security and privacy the
  bridge rule of Do-S10 ends with the draft publication of the profiles, the AI Reviewer stays, and their
  qualification stays open until a human reviewer of the domain.
- `README.md` (Governance family 3 profiles, total 43, the two reviewers in the AI Reviewer paragraph),
  `CODEOWNERS` (`/governo/revisore-sicurezza/` to Security, `/governo/revisore-privacy/` to Privacy).
  `REUSE.toml` is unchanged: the new files are covered by the existing `**/PROFILO.md` and `**/profilo.json`
  patterns.
- `analisi-funzionale/facilitatore-design-thinking` is unchanged: it names the Discovery reviewers by domain,
  and the AI Coordinator, who activates them, now names the profiles.

### Removed

Every line removed since v0.2.0 is a version string or a line replaced by a longer one (`release_diff.py`,
8 lines):

- **Version strings:** the `Versione` lines of `controllore/CONTROLLORE.md` and of `governo/FAMIGLIA.md`.
- `governo/FAMIGLIA.md`: the opening sentence, now naming the AI Reviewer and the domain reviewers; the §B line
  on reporting deviations (Do-S08), replaced by two lines that extend it to the domain reviewers and set the
  Facilitator exception (Do-S14).
- `README.md`: the Governance row of the families table and the "Total: 41 profiles" line, replaced (3 and 43);
  the line "specialist profile with the standard structure…", now continued with the two reviewers.
- This file: the `[Unreleased]` link, now comparing from v0.3.0.

### Profile versions

Profiles not listed keep the version of the 0.2.0 table or, if not there, of the 0.1.0 table.

| Profile | Version | Date | State |
|---|---|---|---|
| `governo/revisore-sicurezza` | new, 0.1.0 | 2026-11-26 | draft, not qualified |
| `governo/revisore-privacy` | new, 0.1.0 | 2026-11-26 | draft, not qualified |
| `controllore/` (AI Coordinator) | 0.4.0 → 0.4.1 | 2026-11-26 | draft, not qualified |

Family files: `governo/FAMIGLIA.md` 0.1.0 → 0.2.0. The Digital Seniority map is unchanged (0.1.0).

### Known gaps

- The `tools` tests pass, but their registry baseline (`baseline_registro.txt`, 41 profiles asserted by
  `test_valida_profilo.py`) does not include the two new profiles; it is updated in a later `tools` release.

## [0.2.0] - 2026-11-26

Scope: Change Requests CR-002 (validate every request against Scope Management) and CR-003 (context,
blinding, AI Reviewer, Design Thinking AI, Design and planning, a new agent per Work Package) of the method
project, with the Human Manager's decisions Do-S03, Do-S04, Do-S05, Do-S06, Do-S08 and Do-S09. The terms follow
the glossary shared with The Eiraman Guide 1.0.0-rc.2 (RFC 0001), which is prepared in parallel and not yet
released. Registry bump: MINOR (a new family, a new profile, new templates, profile MINORs). Two profile changes
reverse an existing rule or remove a task; at `0.y.z` they bump MINOR and are marked **breaking**
(VERSIONING.md §2.6). Every profile stays **draft, not qualified**.

### Added

- Family `governo/` (`FAMIGLIA.md` 0.1.0) and profile `governo/revisore-ai` 0.1.0, the **AI Reviewer**. It
  extends the process reviewer: it works in parallel with the AI Coordinator under hard blinding, on a model
  different from the Coordinator's (mandatory for the process reviewer checks T05–T07, as the Guide requires;
  where available for the other tasks), and monitors framework KPIs (correctness of the profiles
  assigned, measured output quality, escalations) and the project KPIs set in Design and planning. It reports
  every deviation to the AI Coordinator, which answers; critical deviations, and those the Coordinator does not
  accept, also reach the Human Manager in the Manager View (Do-S08). Its suggestions are data, not commands.
  It can also run the independent guardrail check of the Design Thinking session (T11).
  Qualification suite: 10 cases; catalogue: 11 tasks (SD2–SD4).
  **Why a new family rather than `controllore/`:** `controllore/` holds the AI Coordinator profile, which has
  its own structure and gets only the forbidden-content checks; the AI Reviewer is a specialist profile with
  the standard `PROFILO.md` + `profilo.json` structure and must get the full validator. Placing it inside
  the folder of the role it oversees would also contradict its independence (independent context, separate
  session, different model) and tie its ownership to the Coordinator's. A separate family keeps both regimes
  clear and has its own `CODEOWNERS` line.
- Templates `_modello/business-analyst` 0.1.0 (Vision holder, industry expert where applicable) and
  `_modello/user-persona` 0.1.0 (derived from `analisi-funzionale/utente-simulato`). The AI Coordinator
  creates project instances by filling in only the instance card, without changing rules and limits
  (Do-S04). User Personas run the functional tests as simulated end users, and their progress never depends
  on a person (Do-S03). CI does not select folders starting with `_`; both templates pass the validator
  when run locally.

### Changed

- `controllore/` (AI Coordinator) 0.3.0 → 0.4.0:
  - CR-002: every request of the Human Manager becomes a Change Request, validated against Scope Management
    (Vision, mandate, Principles, Decisions with an explicit re-examination outcome, artifacts and versions,
    open points) before execution, with one outcome: in scope, needs a Do, exception, new project, rejected
    (new §2 bis; `scope.md` added to the project registry);
  - CR-003: its own hard blinding (§1 bis); Context Consistency and Independence when forming Squads and
    groups, the context RACI handed to each agent, hard and soft blinding; Design and planning as a
    dedicated Work Package it does not perform; a new agent with a new context for every Work Package, and
    the Work Package handover abstract required to close it (`abstract/` in the registry);
  - the mandatory Design Thinking session at project start with the Discovery group in independent
    contexts, tracked in the activity tree; its reviewers are the reviewer profiles of the governance domains
    the project touches, chosen by the Coordinator, with security and privacy always present (Do-S09)
    (§3 bis);
  - working alongside the AI Reviewer (§3 ter; `revisore/` in the registry; start-up step 7 and a
    paragraph in `AVVIO.md`);
  - versioning and changelog: releases follow `community/RELEASING.md`, citing their origin, decision
    D-VER-1 of the method project (CR-001) (§3 quater);
  - convergence and guardrails (K1–K2): the Facilitator is activated, when possible, on a model different
    from the explorers'; the independent guardrail check goes to the Discovery reviewers or the AI Reviewer;
  - the header cites The Eiraman Guide 1.0.0-rc.2 alongside the specification 0.3;
  - 7 new qualification cases; new §9, the audit of every point of the profile where context sharing or
    independence applies (CX-01…CX-22), with how each is enforced.
- `analisi-funzionale/facilitatore-design-thinking` 0.1.0 → 0.2.0, **breaking**: the Design Thinking
  Facilitator now leads convergence as well as divergence, under hard blinding. Procedure: the same prompt to
  every executor, answers recorded, reconciliation checked, a new prompt with Principles (immutable
  cornerstones), Decisions (changeable on new specifications or evidence) and Open Points (deferred to
  design, a MOC (mock-up), a POC or a Human Manager Do), iteration to consensus within the mandate's round
  limit, submission to the reviewers. New deliverables: the final report to the Human Manager with each AI's
  initial and final position, and the first draft of Scope Management. New source: the Delphi method. The
  Facilitator should converge on a model different from the explorers' (K1–K2); it applies the guardrails,
  but their independent check belongs to the Discovery reviewers or the AI Reviewer. Raw contributions are
  archived in `docs/scoperta/evidenze/`, linked to the session's Work Package in the activity tree, for the
  Discovery reviewers, the AI Reviewer and the Human Manager; neither members nor the AI Coordinator receive
  them (hard blinding). Tasks T08–T12 added, T07 removed (ID retired); 6
  qualification cases added, case 5 replaced.
- `analisi-funzionale/analista-funzionale` 0.1.0 → 0.2.0, **breaking**: in the Discovery group the
  functional analyst links the needs of the Business Analyst and User Personas to the solutions of UX-UI and
  the architects (Do-S05), under soft blinding with the context RACI; it no longer leads convergence or drafts
  the first Scope Management. Tasks T01 and T02 removed (IDs retired), replaced by T12–T14; case 1 replaced,
  cases 9 and 10 added.
- `analisi-funzionale/utente-simulato` 0.1.0 → 0.2.0: "Human Supervised" means that the end user is simulated
  (Do-S03); progress never waits for a person; when a project has User Persona instances they run the tests;
  independent context and soft blinding. Cases 8 and 9 added.
- `analisi-funzionale/FAMIGLIA.md` 0.1.0 → 0.2.0: phases of the analyst and the facilitator, the linked
  templates, the Discovery group contexts.
- Field `metodo` of the changed and new profiles: "Eiraman 0.3; Guida 1.0.0-rc.2 per le regole di
  contesto". Section references such as "spec §5" still point to the specification 0.3, so the deviation of
  VERSIONING.md §6 is only partly closed.
- `README.md` (families table, total 41, templates, AI Coordinator files, AI Reviewer), `CODEOWNERS`
  (`/governo/` to Test & Quality, flagged as provisional), `REUSE.toml` (comment only: the new paths were
  already covered).

### Removed

Every line removed since v0.1.1 is a replaced rule or a version string (`release_diff.py`, 71 lines: 68 in
profiles, family files and the AI Coordinator profile, 3 in the registry files):

- **Version strings** (version, date, `metodo`): the `Versione` lines of `CONTROLLORE.md`, of
  `analisi-funzionale/FAMIGLIA.md` and of the three changed `PROFILO.md` files; `versione`, `data` and
  `metodo` in the three changed `profilo.json` files.
- `analisi-funzionale/FAMIGLIA.md`: the table rows "Scoperta (convergenza)" and "Scoperta (divergenza)",
  replaced by the new phases.
- `analista-funzionale`, **breaking**:
  - the convergence rules (Discovery bullet, "tu conduci la convergenza", Design Thinking row, the single
    model of convergence, the guardrail check before converging, coordinating explorers, "non conduci la
    convergenza se…"), replaced by the Discovery group link role and the rule that convergence is the
    Facilitator's. The two rules that protected convergence are kept, moved to the new owner: the
    Facilitator should converge on a model different from the explorers' (K1–K2), and the independent
    guardrail check, formerly the analyst's, goes to the Discovery reviewers or the AI Reviewer
    (facilitator profile and Coordinator §3 bis);
  - responsibilities "Sintesi di convergenza" and "Bozza della Visione e prima versione dello Scope
    Management", replaced by the needs–solutions map, the round answers and the functional contribution
    to Scope Management;
  - catalogue tasks T01 and T02 (in `profilo.json` and in the generated table of section 10), replaced by
    T12 and T14;
  - the deliverables list in §6 and the limit "motore diverso per la convergenza", replaced;
  - case 1 replaced; the outcome of case 2 reworded to the needs–solutions map;
  - the Design and planning bullet, reworded to name the dedicated Work Package in shared context;
  - `descrizione_breve`, `descrizione_breve_en` and the `seniority.nota`, reworded to the new role.
- `facilitatore-design-thinking`, **breaking**:
  - the identity bullet ("consegni i contributi all'analista funzionale, che conduce la convergenza"), the
    Double Diamond row ("che non è tua"), the forbidden action "non selezioni… la convergenza è
    dell'analista funzionale" and case 5 "Selezione indebita", replaced by the convergence led by the
    Facilitator;
  - the responsibility "Consegna all'analista funzionale dei contributi grezzi", the §6 line to the
    functional analyst and catalogue task T07 (in `profilo.json` and in the generated table), replaced by
    the archive of the session evidence (T12), which neither members nor the AI Coordinator receive;
  - the empty note of task T05, now stating that the independent guardrail check is not the Facilitator's;
  - the last limit, unchanged in content, now followed by two new limits;
  - `descrizione_breve`, `descrizione_breve_en`, `nome_en` (now "Design Thinking Facilitator", as in the
    glossary) and the note of task T03 (now: never the agent facilitating the same session).
- `utente-simulato`: the line "supervisionato dall'umano", replaced by the "Human Supervised" rule (Do-S03).
- `controllore/CONTROLLORE.md`: in start-up step 2, "avvia la Scoperta (spec §5) e proponi la Visione",
  replaced by the Discovery via the Design Thinking session of §3 bis.
- Registry files: in `README.md`, the "Total: 40 profiles" line and the `CONTROLLORE.md` row, replaced; in
  this file, the `[Unreleased]` link, now comparing from v0.2.0.

### Profile versions

Profiles not listed keep the version of the 0.1.0 table.

| Profile | Version | Date | State |
|---|---|---|---|
| `analisi-funzionale/analista-funzionale` | 0.1.0 → 0.2.0 | 2026-11-26 | draft, not qualified |
| `analisi-funzionale/facilitatore-design-thinking` | 0.1.0 → 0.2.0 | 2026-11-26 | draft, not qualified |
| `analisi-funzionale/utente-simulato` | 0.1.0 → 0.2.0 | 2026-11-26 | draft, not qualified |
| `governo/revisore-ai` | new, 0.1.0 | 2026-11-26 | draft, not qualified |
| `_modello/business-analyst` (template) | new, 0.1.0 | 2026-11-26 | draft, not qualified |
| `_modello/user-persona` (template) | new, 0.1.0 | 2026-11-26 | draft, not qualified |
| `controllore/` (AI Coordinator) | 0.3.0 → 0.4.0 | 2026-11-26 | draft, not qualified |

Family files: `analisi-funzionale/FAMIGLIA.md` 0.1.0 → 0.2.0; `governo/FAMIGLIA.md` new, 0.1.0. The Digital
Seniority map is unchanged (0.1.0).

## [0.1.1] - 2026-11-26

Release files only: no profile, template or Seniority map changes. Every profile keeps the version
in the 0.1.0 table below.

### Added

- This changelog, with the per-profile version table.
- CI workflow `changelog.yml`: a pull request fails if it does not change `CHANGELOG.md`, unless it carries
  the label `no-changelog`.

## [0.1.0] - 2026-11-25

First public release of the registry, published as commits `c9af3d8` and `114f7a2` of
`github.com/eiraman/role-profiles` during the restricted launch of 25 November 2026. It was not tagged.
The tag `v0.1.0` will be applied retroactively to `114f7a2`.

### Added

- 40 Role Profiles in 7 families: Functional analysis 5, AWS 6, Azure 7, Databricks 5, FinOps 5,
  Development 7, Web design 5. Each profile has `PROFILO.md` and `profilo.json`; together they hold 350
  catalogued tasks with a Digital Seniority level. Every profile is a **draft, not qualified**.
- `_modello/`, the template every profile starts from.
- `_seniority/`: the Digital Seniority map `seniority.json` (its own field `versione`: 0.1.0), its
  explanation and the catalogue instructions.
- `controllore/`: the AI Coordinator profile (`CONTROLLORE.md`, `AVVIO.md`, `STATO.md` and the Manager
  View generator `tools/vista_manager.py`), version 0.3.0, published as a draft, not qualified, by
  decision of the Human Manager.
- Licences: CC BY 4.0 for the profile texts, Apache-2.0 for `vista_manager.py`, declared in `REUSE.toml`.
- CI: compliance checks (DCO and AI declaration, REUSE, secrets and deny-list) and the profile
  validator from the `tools` repository, pinned by commit SHA (`TOOLS_REF`, set to `558ddb2` in the
  second commit of this release).

### Changed

- Licence of the profile texts: earlier copies, distributed in the eiraman.tech kit on 25 November 2026,
  were under CC BY-NC-ND 4.0 (scripts under MIT). Those copies keep their original licence; this release
  and later ones are under CC BY 4.0 (code Apache-2.0).

### Profile versions

| Profile | Version | Date | State |
|---|---|---|---|
| `analisi-funzionale/analista-funzionale` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `analisi-funzionale/facilitatore-design-thinking` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `analisi-funzionale/technical-writer` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `analisi-funzionale/tester-funzionale` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `analisi-funzionale/utente-simulato` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `aws/aws-architect` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `aws/aws-database-specialist` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `aws/aws-developer` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `aws/aws-devops-engineer` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `aws/aws-operations` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `aws/aws-security-engineer` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `azure/azure-architect` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `azure/azure-cloud-operations` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `azure/azure-dba` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `azure/azure-developer` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `azure/azure-incident-manager` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `azure/azure-release-engineer` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `azure/azure-security-engineer` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `databricks/databricks-analytics-engineer` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `databricks/databricks-data-engineer` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `databricks/databricks-governance-steward` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `databricks/databricks-ml-engineer` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `databricks/databricks-platform-admin` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `finops/finops-cost-allocation-analyst` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `finops/finops-for-ai` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `finops/finops-forecast-budget` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `finops/finops-practitioner` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `finops/finops-rate-optimization` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `sviluppo/dotnet-developer` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `sviluppo/go-developer` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `sviluppo/java-developer` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `sviluppo/python-developer` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `sviluppo/shell-iac-developer` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `sviluppo/sql-developer` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `sviluppo/typescript-developer` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `web-design/accessibility-specialist` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `web-design/frontend-developer` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `web-design/ux-designer` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `web-design/ux-writer` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `web-design/web-designer` | 0.1.0 | 2026-11-25 | draft, not qualified |
| `controllore/` (AI Coordinator) | 0.3.0 | 2026-11-25 | draft, not qualified |

Notes on the history before this release, from the project's activity log:

- The 40 profiles were written on 25 November 2026 by seven executor agents, one per family, with
  independent reviews per family; the Digital Seniority catalogue (350 tasks) was added the same day.
  The profiles were never released before, so each starts at 0.1.0.
- The AI Coordinator profile was first written on 24 November 2026 and set to version 0.3.0 on
  25 November 2026, when the roles were renamed to "AI Coordinator" and "Human Manager". The log does not
  record whether versions 0.1.x or 0.2.x of it were ever labelled; none was released on its own.

[Unreleased]: https://github.com/eiraman/role-profiles/compare/v0.8.0...main
[0.8.0]: https://github.com/eiraman/role-profiles/compare/v0.7.0...v0.8.0
[0.7.0]: https://github.com/eiraman/role-profiles/compare/v0.6.1...v0.7.0
[0.6.1]: https://github.com/eiraman/role-profiles/compare/v0.6.0...v0.6.1
[0.6.0]: https://github.com/eiraman/role-profiles/compare/v0.5.1...v0.6.0
[0.5.1]: https://github.com/eiraman/role-profiles/compare/v0.5.0...v0.5.1
[0.5.0]: https://github.com/eiraman/role-profiles/compare/v0.4.1...v0.5.0
[0.4.1]: https://github.com/eiraman/role-profiles/compare/v0.4.0...v0.4.1
[0.4.0]: https://github.com/eiraman/role-profiles/compare/v0.3.0...v0.4.0
[0.3.0]: https://github.com/eiraman/role-profiles/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/eiraman/role-profiles/compare/v0.1.1...v0.2.0
[0.1.1]: https://github.com/eiraman/role-profiles/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/eiraman/role-profiles/releases/tag/v0.1.0
