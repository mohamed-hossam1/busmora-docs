# KAN-14 — P1-E01-T07 — Evaluation standard frozen

- Jira: [KAN-14](https://ammaralaa470.atlassian.net/browse/KAN-14) · Last verified status: **In Review**, 2026-12-11 07:08 +0200 (Jira showed **Done** before delivery with no merged PR; corrected to **In Review** when the branch was delivered for review)
- Epic: `P1-E01` ([KAN-1](https://ammaralaa470.atlassian.net/browse/KAN-1)) · Branch `feature/P1-E01-T07-evaluation-standard-frozen` → `epic/P1-E01-delivery-base-and-early-evidence` in `busmora-docs`
- Business capability: None (evaluation standard and release control)

## Acceptance criteria and plan

### Acceptance criteria (from [planning/04](../../../../../planning/04-tasks-phase-1.md) and Jira)

1. Each rubric dimension has a scale, a pass threshold and a worked example of a pass and a fail.
2. “Critical” and “High” each have a definition a second person applies to five sample defects with the same result as the author.
3. The held-out rule says which cases may never be used for prompt tuning and how that is enforced.
4. Each numeric limit names its source: a T04 measurement or an approved provisional SYS §2.2 target; later-measurement limits are marked provisional with the confirming task.
5. The standard is dated, and the change rule requires a written reason.
6. Each exemplar case states the business, the request, the material facts and what a defensible answer must contain.

### Agreed scope deliverables

- Provisional `D-55` per-task ceilings for Quick Search, Deep Research, Site Crawl, Quick Reply and Content/Diagnosis across LLM, tool, cost, latency, timeout, usage and concurrency.
- Bilingual rubric and four exemplar cases, including one launch-cohort owner scenario.
- Weekly `Hybrid Brain` versus `D-23` document-only comparison template with build and fixture IDs; Week-1 findings imported.
- Release Ledger with one row per active FR, NFR and AC; structured Defect Register using the frozen severity scale.
- Held-out partition defined and enforced by a register, access control, run declaration and a pre-merge check; empty until T23/T71.

### Plan

1. Read the canonical sources and Week-1 task records; confirm KAN-14 scope.
2. Freeze the rubric, pass thresholds, reviewer panel, sampling, held-out rule, change rule and provisional ceilings in one dated standard.
3. Author the severity scale and five-case calibration pack; import Week-1 defects and evidence gaps.
4. Author four bilingual cases; keep X1/X2 open for calibration and seal X3/X4 as contrast seeds with a SHA-256 manifest; define the empty held-out register for T23/T71.
5. Build the 123-row Release Ledger and the comparison template; import only verified Week-1 evidence.
6. Validate links, table widths, manifest hashes and row counts; record the actual results below.

## Decisions

- **Repository and branch:** `busmora-docs` only. No changes to `busmora-api`, `busmora-ai` or `busmora-web`. Work stays on `feature/P1-E01-T07-evaluation-standard-frozen`; no merge or push to `main`.
- **Frozen date:** **2026-12-11**. Version 1.0 of each document.
- **Rubric:** five dimensions (`Fluency`, `Language fit`, `Brand fit`, `Cultural fit`, `Factual grounding`) scored 1–5; dimensions pass at final ≥4 with no reviewer score below 3; grounding also requires every audited consequential claim to be supported or explicitly labelled, and a fabricated citation is an automatic Critical fail.
- **Reviewer panel:** two independent, blind, language-qualified reviewers; a difference of 0–1 point uses the lower score; 2+ points triggers a third reviewer and the median. A missing reviewer or language qualification makes the case **not measurable**, not passed.
- **Severity:** Critical/High/Medium/Low defined by impact, not frequency or effort. The second-person calibration is **pending**; the author key in [Defect Severity](Defect%20Severity.md) §4 is not a verified result.
- **Held-out:** **No T07 case is held out.** `T07-X1` and `T07-X2` are open calibration cases; `T07-X3` and `T07-X4` are sealed contrast seeds in [sealed-contrast/](sealed-contrast/README.md), not gate-eligible. The held-out partition is empty until T23 (≥4 cases) and T71 (full set); its register and enforcement are in [held-out/](held-out/README.md). Enforcement is a register, non-prompt authorship, custodian-only access, a `case_ids` declaration before every run, and a pre-merge check that becomes CI with T23.
- **Numeric ceilings:** every number is tagged **T04 measured**, **T04 structural**, **SYS §2.2**, or **Provisional — Txx**. SYS p95 targets are not relabelled as approved hard timeouts; where a provisional hard cap equals a p95 target, the derivation is stated and T58 confirms it. No `$0.40/crawl` or similar invented budget; only the approved `$0.40/task` and `$0.05/search` provisional sizing inputs are cited.
- **Ledger:** 57 active FRs (FR-47 retired), 9 NFRs and 57 active ACs (AC-26 retired). Week-1 evidence is imported only where a real check exists. No row is `Passed`; every PRD §10.2 gate is **not measurable** or, for Composio production access, **partial**.
- **Week-1 evidence boundaries:** T01 staging and required CI checks are pending; T03 rate limits and KMS build are pending; T04 Scrapling is deferred; no T02 task record exists, so no bilingual-shell evidence is imported. These are recorded as gaps, not as passes.
- **No human claims:** no reviewer calibration, human bilingual review, held-out scoring or second-person severity check has been run. The documents say so explicitly.

## Changes and verification

Created under `Vault/02 - Tasks/P1/E01/T07-Evaluation standard frozen/`:

| File | Content |
|---|---|
| [Evaluation Standard](Evaluation%20Standard.md) | Dated rubric, thresholds, examples, reviewer panel, sampling, held-out rule, change rule and provisional `D-55` ceilings. |
| [Defect Severity](Defect%20Severity.md) | Frozen Critical/High/Medium/Low definitions, boundary rules, calibration protocol and author key. |
| [Calibration Pack](Calibration%20Pack.md) | Five sample defects for an independent second-person rating. |
| [Exemplar Cases](Exemplar%20Cases.md) | Two open bilingual calibration cases (X1 Arabic launch cohort, X2 English) and the sealed-contrast index. |
| [held-out/](held-out/README.md) | Empty held-out register until T23/T71, membership rules, enforcement and current gap statement. |
| [sealed-contrast/](sealed-contrast/README.md) | Sealed X3/X4 contrast seeds, SHA-256 manifest, unsealing rules; explicitly not held out. |
| [Weekly Comparison Record](Weekly%20Comparison%20Record.md) | Hybrid Brain vs `D-23` template with build/fixture IDs, validity checks and the Week-1 import. |
| [Release Ledger](Release%20Ledger.md) | 57 FR + 9 NFR + 57 AC rows, Week-1 evidence index and PRD §10.2 gate summary. |
| [Defect Register](Defect%20Register.md) | Ten Week-1 entries using the frozen scale, plus evidence gaps and calibration status. |

Documentation-only task: the Red → Green code cycle is **not applicable** per [Task Lifecycle Protocol](../../../../01%20-%20Rules/Task%20Lifecycle%20Protocol.md) §4. Verification is document and evidence validation.

| Acceptance criterion | Check | Red | Green (observed) |
|---|---|---|---|
| AC1 — rubric scale, threshold, pass/fail example per dimension | Inspect §3–§4 of the standard | No standard existed | Five dimensions with 1–5 anchors, pass rules, and one Pass + one Fail example per dimension; Arabic and English both appear in Pass and Fail rows |
| AC2 — Critical/High definitions applied by a second person | Definitions and five samples authored; independent rating **not run** | No definitions existed | Definitions and pack complete; **AC2 not yet verified** — second-person rating is pending, so no agreement is claimed |
| AC3 — held-out rule and enforcement | Inspect §6; verify both registers and hashes | No held-out rule | Ban on tuning, non-prompt authorship, sealed storage, held-out register (empty until T23), contrast register, run declaration, pre-merge check, contamination rule; X3/X4 hashes match |
| AC4 — every numeric limit sourced | Trace each number in §7.2 to T04, SYS §2.2 or `Provisional — Txx` | No ceilings existed | All limits tagged; open limits named with confirming tasks; no invented hard timeout or per-crawl budget |
| AC5 — dated standard and written change rule | Inspect §2 and version history | No date or change rule | Dated 2026-12-11; change record requires reason, evidence, impact, gate direction and approver; gates cannot be lowered to hide failure |
| AC6 — exemplar case content | Inspect X1–X4 | No cases existed | Four cases (AR/EN), each with business, request, material facts and defensible-answer requirements; X1 is the launch-cohort scenario |
| Ledger completeness | Count active rows and retired rows | No ledger | 57 FR + 9 NFR + 57 AC active; FR-47 and AC-26 shown as retired; 0 passed, 12 partial, 111 planned |
| Defect register | Inspect entries and severity use | No register | 10 entries: 1 Critical, 3 High, 6 Medium; every entry has owner, mitigation and confirming task |
| Links and tables | Relative-link and table-width check over all 12 Markdown files | — | 0 broken links; 0 table-width mismatches |
| Manifest integrity | `sha256sum` against both manifests | — | Both X3/X4 contrast-seed hashes match; held-out register validates as empty |

### Skipped or pending checks

- **Second-person severity calibration:** not run; no second person has rated the five samples. AC2 remains open.
- **Human bilingual review:** not run; no reviewer has scored an output.
- **Held-out scoring:** not run; the held-out partition is empty until T23 and no candidate build exists.
- **Automated held-out CI check:** specified, not implemented; T23/T71/T93.
- **Declared-load ceiling measurement:** not run; T58.
- **PR opened:** not yet. The branch is pushed; this environment has no GitHub CLI or API token, so the PR must be opened from the compare link below.
- **Merge:** not performed; **Done** requires verified merge into `epic/P1-E01-delivery-base-and-early-evidence`.

## Delivery

- **Branch:** `feature/P1-E01-T07-evaluation-standard-frozen`, pushed to `origin`.
- **Commit:** `c0b94bdb93fd96a062b26d089e809352e6c1c294` — `docs(KAN-14): freeze evaluation standard, severity scale and release ledger`.
- **PR:** not opened in this environment (no `gh` and no GitHub API token). Open from the compare link:
  `https://github.com/mohamed-hossam1/busmora-docs/compare/epic/P1-E01-delivery-base-and-early-evidence...feature/P1-E01-T07-evaluation-standard-frozen?expand=1`
  Title: `docs(KAN-14): P1-E01-T07 — Evaluation standard frozen`.
- **Jira:** **In Review**, verified 2026-12-11 07:08 +0200. Jira was **Done** before delivery without a merged PR; that status was corrected because no delivery PR has merged.
- **Done:** pending verified merge of the delivery PR into the epic branch. The second-person calibration and human review remain pending and must not be reported as complete.

