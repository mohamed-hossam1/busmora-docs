# Held-out partition

> **Status:** **Empty by design until T23.** T07 authored four exemplar cases; all four are calibration/authoring seeds, and the two sealed ones live in [sealed-contrast/](../sealed-contrast/README.md). They are **not** held out and cannot count toward the 80% gate.
> **Authority:** [Evaluation Standard](../Evaluation%20Standard.md) §6. **Register:** [manifest.json](manifest.json).

A case is held out only when it is authored for that purpose by someone who is **not** a prompt author, sealed before any tuning run, and registered here. The author of this standard has seen the T07 cases, so those cases cannot be independent held-out evidence. Pretending otherwise would weaken the release gate.

## 1. Membership (planned)

| Source | Minimum | Status | Owner |
|---|---:|---|---|
| **T23 case library** | At least 4 held-out cases, balanced Arabic and English | Pending T23 | D / evaluation lead |
| **T71 final library** | The full final held-out set (target ~24 cases, balanced by language and category) | Pending T71 | D / evaluation lead |
| **T93 checkpoint evaluation** | Uses the T71 held-out set; does not create a separate partition | Pending T93 | D / evaluation lead |
| **Replacement cases** | One-for-one for any contaminated or retired case | As needed | Evaluation lead |

Until T23 registers the first case, the partition is empty. An empty partition means **no held-out result exists**, not that the gate passes.

## 2. Authoring and sealing rule

1. The case author must not write, edit or tune the prompts, routing or retrieval configuration being evaluated.
2. The case must not be shown to a prompt author before the release scoring window.
3. The case is stored only in this folder, hashed with SHA-256, and entered in [manifest.json](manifest.json) with ID, language, category, file, hash, author, custodian, seal date and status.
4. The case ID, content and hash must not appear in prompt files, tuning notes, few-shot examples or reviewer-training material.
5. A case that is exposed or used in tuning is retired. It cannot count toward the gate; a replacement is authored and sealed before the next release run.

## 3. Enforcement

| Control | Mechanism | Status |
|---|---|---|
| **Sealed storage** | Custodian-only access to this folder; not linked from tuning notes. | Active |
| **Register** | [manifest.json](manifest.json) is the single source of truth for membership. | Active, empty |
| **Run declaration** | Every experiment records `case_ids`; the custodian checks the intersection with the register before the run. A non-empty intersection blocks it. | Active |
| **Pre-merge check** | Prompt/config files and tuning records must not contain a held-out ID or text hash. Manual now; automated CI with T23. | Partial — CI pending T23 |
| **Blinded scoring** | Scoring packs hide the arm; outputs do not return to prompt authors until the gate result is recorded. | Defined |
| **Contamination** | Record in the [Defect Register](../Defect%20Register.md) as High; Critical if it invalidates a release claim; retire and replace. | Defined |

## 4. Adding a case

1. Author the case with the [case checklist](../Exemplar%20Cases.md) and label it `HELD-OUT`.
2. Store the full file here; leave only the ID in any open index.
3. Run `sha256sum <file>` and add the entry to [manifest.json](manifest.json).
4. Record the addition in `last_change`, and note the build/date the case is first eligible for.
5. Do not run the case until the custodian unseals it for a named candidate.

## 5. Unsealing and reporting

- Unseal only for a named build and scoring window; record the build, date and custodian in the manifest.
- Report results separately for Arabic and English, with counts and denominators.
- Never merge held-out results into a tuning-case percentage or a single favourable number.
- Reseal after scoring unless the case is retired with a written reason.

## 6. Current gap statement

As of **2026-12-11**:

- held-out cases registered: **0**;
- held-out cases scored: **0**;
- 80% gate result: **not measurable**;
- confirming tasks: **T23** (first ≥4), **T71** (full set), **T93** (checkpoint), **T98** (final regression).

This is a gap, not a pass. It must be reported as such in every release summary until T71 registers and scores the set.
