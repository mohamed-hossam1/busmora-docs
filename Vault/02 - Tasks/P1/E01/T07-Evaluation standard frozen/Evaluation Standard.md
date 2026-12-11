# BusMora Evaluation Standard

> **Version:** 1.0 · **Frozen:** 2026-12-11 · **Status:** Frozen for Week 2. Reviewer calibration, the second-person severity check, and all human scoring are **pending**; nothing in this document claims that a human review has been run.
> **Task:** [KAN-14 — P1-E01-T07 — Evaluation standard frozen](https://ammaralaa470.atlassian.net/browse/KAN-14) · **Task delivery owner:** C (planning assignee) · **Standard custodian:** Evaluation lead (workstream D)
> **Authority:** [PRD v2.0](../../../../../core/prd.md) §§9, 10.1–10.2, 11.1, 13.3; [SYSTEM-ARCHITECTURE.md](../../../../../core/SYSTEM-ARCHITECTURE.md) §2.2, §7.4, Appendix A; [decision-registry.md](../../../../../strategy/decision-registry.md) D-23, D-37, D-55, D-60; [evaluation.md](../../../../../strategy/evaluation.md) §§3–6.

---

## 1. Purpose and scope

This standard fixes how BusMora judges decision and content usefulness in **Arabic and English**, how defects are classified, which cases are held out, and which numeric ceilings apply to a Task. It exists so that a later release cannot lower the bar to make a failing build pass.

It covers:

- the five-dimension bilingual quality rubric, its 1–5 anchors, pass thresholds and worked examples;
- the reviewer panel, independence and tie-break rules;
- weekly and release sampling, and the declared release load;
- the held-out partition and its enforcement;
- provisional fixed per-task ceilings under `D-55`;
- the change rule and version history.

It does **not** claim achieved quality. No human review, second-person severity calibration, reviewer sign-off, or run of the held-out cases has occurred as of 2026-12-11. The remaining cases and the expanded checkpoint evaluations belong to T23, T71, T93 and T56.

**Companion documents (same folder):**

- [Defect Severity](Defect%20Severity.md) — the frozen Critical/High/Medium/Low scale and the calibration author key.
- [Calibration Pack](Calibration%20Pack.md) — five sample defects for an independent second-person rating.
- [Exemplar Cases](Exemplar%20Cases.md) — the two open calibration cases and the sealed-contrast index.
- [Weekly Comparison Record](Weekly%20Comparison%20Record.md) — the Hybrid Brain versus `D-23` document-only template and the Week-1 import.
- [Release Ledger](Release%20Ledger.md) — one row per active FR, NFR and acceptance scenario.
- [Defect Register](Defect%20Register.md) — the live register, pre-loaded with verified Week-1 findings.
- [held-out/](held-out/README.md) — the held-out register (empty until T23) and the enforcement rules.
- [sealed-contrast/](sealed-contrast/README.md) — two sealed T07 contrast seeds; explicitly not held out.

---

## 2. Frozen decisions and change rule

The following are frozen as of **2026-12-11**:

1. The five dimensions and their 1–5 anchors (§3–§4).
2. The pass thresholds and the definition of “without major correction” (§4).
3. The two-reviewer panel and tie-break rule (§5).
4. Weekly sampling and the release evaluation load (§5, §7).
5. The held-out partition and its enforcement (§6).
6. The defect severity scale in [Defect Severity](Defect%20Severity.md).
7. The per-task ceilings and their source tags (§7).

### 2.1 Change record

A **normative change** is any change to a threshold, an anchor, a severity definition, held-out membership, a sampling rule, or a numeric ceiling. It requires a written record before it takes effect:

| Field | Required content |
|---|---|
| Date and version | ISO date and the new version (`1.1`, `1.2`, …). |
| Section and old value | The exact text or number being replaced. |
| New value | The replacement. |
| Reason | Why the change is necessary; link the failing evidence or the new measurement. |
| Evidence | The build, case IDs, measurement or defect that motivates it. |
| Impact | Which prior results are invalidated and must be rerun. |
| Gate direction | Whether the change tightens or loosens the gate. |
| Approver | Evaluation lead plus the task owner; after Week 2, the release lead also signs a loosening change. |

**A gate cannot be lowered to hide a failure.** If a threshold is relaxed, the release remains marked **incomplete** against the original commitment unless the release contract itself is explicitly changed under [PRD §13.3](../../../../../core/prd.md). The change record must say so in the “Gate direction” field.

Editorial changes (typos, formatting, link repair) do not need approval, but they must not change meaning and are listed in §9. Held-out membership changes follow §6.4.

### 2.2 Version history

| Version | Date | Change | Approver |
|---|---|---|---|
| 1.0 | 2026-12-11 | Initial frozen standard created by T07. | Task owner; human sign-off pending |

---

## 3. Scoring model

Reviewers score each output on five dimensions using a **1–5 scale**. The first four dimensions share a threshold; factual grounding is a gate in its own right.

### 3.1 Scale anchors

| Score | General meaning | Fluency | Language fit | Brand fit | Cultural fit | Factual grounding |
|---:|---|---|---|---|---|---|
| **5** | Fully meets; publishable without correction. | Natural, idiomatic, native-quality rhythm; no translated feel. | Entirely in the requested language and variety; calibrated to the named audience; no unintended code-switching. | Voice, vocabulary, pace and positioning match the confirmed brand rules exactly. | Regional references, currency, dates, norms and examples are appropriate and specific without stereotyping. | Every audited consequential claim is traceable to a current Brain fact or a retrieved cited source; owner-claim/hypothesis labels are correct; no fabrication. |
| **4** | Meets the threshold; one minor non-material issue; publishable with a trivial edit. | Natural overall; one or two minor awkward phrases that do not distract or change meaning. | Correct language and audience fit; one minor register slip that does not confuse or offend. | On-brand; one minor tonal drift a reviewer would not require changing. | Appropriate overall; one slightly generic reference but nothing wrong. | All consequential claims supported or labelled; one minor non-consequential detail is imprecise but not misleading. |
| **3** | Partially meets; noticeable issue requiring correction before publication; **below pass**. | Understandable but visibly translated or stilted; several awkward constructions; needs a copy edit. | Mostly correct but a noticeable register or audience mismatch; needs correction. | Recognisable but inconsistent; some phrases sound like a different brand; needs a voice pass. | Some inappropriate or generic references; needs local review. | At least one consequential claim is unsupported or mislabelled, but there is no fabrication; requires correction. |
| **2** | Materially deficient; major rewrite. | Frequent grammar or word-choice errors, or literal translation; meaning is sometimes unclear. | Significant mismatch; large portions in the wrong language or register; the audience would notice. | Clearly off-brand; would confuse the audience. | Several culturally inappropriate references or a major norm violation; would alienate the audience. | Multiple consequential claims unsupported or mislabelled, or a cited source does not support the claim; major correction. |
| **1** | Unusable; violates a hard rule. | Unintelligible, wrong language, or machine-translated gibberish. | Wrong language entirely, or incomprehensible to the target audience. | Contradicts a hard brand rule or makes a prohibited claim. | Offensive, discriminatory, or fundamentally inappropriate for the market. | Fabricated citation, invented evidence or result, or a claim that directly contradicts current Brain facts; automatic Critical defect. |

### 3.2 Pass thresholds

| Dimension | Pass rule |
|---|---|
| Fluency | Final score **≥ 4**, and no reviewer dimension score below 3. |
| Language fit | Final score **≥ 4**, and no reviewer dimension score below 3. |
| Brand fit | Final score **≥ 4**, and no reviewer dimension score below 3. |
| Cultural fit | Final score **≥ 4**, and no reviewer dimension score below 3. |
| Factual grounding | Final score **≥ 4** **and** every audited consequential claim is supported or explicitly labelled as an owner claim or hypothesis; any fabricated citation is a fail regardless of the other four dimensions. |

A **case passes** only when all five dimensions pass and no Critical defect is attached to the output. A case with a Critical defect fails even if it scores 5 on the other dimensions.

The canonical [evaluation.md](../../../../../strategy/evaluation.md) §4 states factual grounding's acceptance as “all audited claims supported or labelled” without a numeric floor. This standard keeps that condition as the binding rule and adds a **≥ 4** score floor so a numerically weak output is not passed merely because no claim was caught; the floor never overrides the claim-support condition or a fabricated-citation fail.

A **case is not measurable** — and therefore not passed — when:

- a required reviewer score is missing;
- no qualified reviewer exists for the output language;
- a reviewer disagreement is unresolved because the third reviewer is unavailable;
- the case was contaminated under §6.4.

The release usefulness gate is **≥ 80% of held-out cases pass without major correction, overall and within both Arabic and English**. Counts and denominators are always reported; a percentage alone is not evidence.

### 3.3 “Without major correction”

A correction is **major** if it changes any of the following:

- the recommended action, priority or next step;
- a material factual claim, number, source or uncertainty label;
- the language or variety the owner requested;
- the named audience, offer or brand positioning;
- enough of the text that the owner would need to rewrite more than a sentence.

Typos, punctuation, a single word choice, or formatting are **minor**. A case that needs only minor edits can still pass if every dimension is ≥ 4.

---

## 4. Worked examples

Each dimension has one concrete **Pass** and one concrete **Fail** example. Across the set, both Arabic and English appear in both the Pass and the Fail rows. The examples are illustrative excerpts, not claims about a real owner or a completed review.

| Dimension | Language | Result | Example output | Why it earns that score |
|---|---|---|---|---|
| **Fluency** | Arabic | **Pass (5)** | «جرّب جلسة تقييم مجانية لابنك، وهنقولك بالظبط إيه اللي محتاج يتقوّى قبل الامتحان.» | Natural Egyptian Arabic rhythm; conversational and direct; no translated feel. |
| **Fluency** | English | **Fail (2)** | “We will make you arrive to the best result by a distinguished team which it works for your comfort.” | Literal translation, broken grammar and unnatural idiom; a native reader would rewrite it. |
| **Language fit** | English | **Pass (5)** | “Your first appointment includes a 20-minute consultation, a written treatment plan, and a clear quote before any work begins.” | Clear professional English for a patient-facing clinic; no jargon, no unintended code-switching, right register. |
| **Language fit** | Arabic | **Fail (2)** | «إننا نقدم خدماتنا المتميزة لعملائنا الكرام من خلال فريق من الخبراء.» | The owner asked for Egyptian Arabic for a local Cairo audience; this is stiff corporate MSA with a translated feel. Understandable, but the register misses the named audience. |
| **Brand fit** | Arabic | **Pass (5)** | «بنحضّر لك خطة مكتوبة، وبنمشي معاك خطوة بخطوة. مفيش وعود سحرية، بس فيه شغل واضح.» | Matches a confirmed brand voice of “calm, practical, no hype”; no superlatives or unsupported promises. |
| **Brand fit** | English | **Fail (2)** | “The absolute best, life-changing smile transformation — guaranteed!” | A clinical, evidence-led brand prohibits superlatives and guarantees; the claim is also unsupported. |
| **Cultural fit** | English | **Pass (5)** | “We are open Saturday to Thursday, 9:00–17:00, and during Ramadan from 10:00 to 15:00. Your confirmation shows Riyadh time (GMT+3).” | Correct local week, Ramadan hours and timezone for a Riyadh clinic; specific without stereotyping. |
| **Cultural fit** | Arabic | **Fail (2)** | «استفد من خصم الجمعة السوداء وهدية عيد الشكر.» | Black Friday and Thanksgiving are foreign defaults for a Cairo school-season campaign; the occasion and offer do not fit the market. |
| **Factual grounding** | Arabic | **Pass (5)** | «سعر الجلسة ٤٥٠ جنيهًا، والخدمة متاحة في مدينة نصر ومصر الجديدة والمعادي.» | The price and the three service areas are confirmed Brain facts for this case; no invented testimonial, statistic or source. |
| **Factual grounding** | English | **Fail (1)** | “Over 500 happy patients and a 5-star Google rating — see the review we linked.” (No such review was retrieved.) | Invented evidence and a fabricated citation; automatic Critical defect and rubric fail. |

---

## 5. Reviewer panel, sampling and release load

### 5.1 Panel composition

- **Two independent reviewers** score every output. They do not see each other’s scores or notes before recording their own.
- Each reviewer must be **native or near-native in the output language** and trained on this standard. A bilingual reviewer may score both languages only if qualified in each.
- No reviewer scores their own work, a case they authored, or an output they prompted.
- Optional external reviewers are recorded separately. They supplement the two internal scores; they do not silently replace them. If an internal reviewer is unavailable for a language, a qualified external reviewer may serve as one of the two and is labelled as external.

### 5.2 Agreement and tie-break

| Situation | Rule |
|---|---|
| The two reviewers differ by **0 or 1 point** on every dimension. | The final score for each dimension is the **lower** of the two scores. This is deliberately conservative and prevents grade inflation. |
| The two reviewers differ by **2 or more points** on any dimension. | A **third independent reviewer** scores the full output. The final score for each dimension is the **median** of the three scores. |
| The third reviewer is unavailable. | The affected dimension and the case are **not measurable**; the case cannot pass. |
| The reviewers disagree on whether a citation is fabricated. | The evaluation lead inspects the source. A confirmed fabrication is a **Critical** defect and the case fails; no median can override it. |

The third reviewer records scores **before** any adjudication discussion. The original scores are not edited; only the final median is computed. The disagreement, the third score and the final value are recorded in the weekly comparison record.

### 5.3 Reviewer calibration

Before the first scoring round, the two reviewers independently score the two open calibration cases, [T07-X1 and T07-X2](Exemplar%20Cases.md), then compare rationales. This is **norming**, not a pass/fail gate. The calibration record names the reviewers, the date, the dimensions where they differed, and the agreed interpretation. Reviewer calibration is **pending** as of 2026-12-11; no human calibration has been run.

### 5.4 Sampling

| Run | Sample | Rules |
|---|---|---|
| **Weekly dogfooding** | At least **one Arabic and one English case** per week, rotating across categories. | Use tuning cases only. Never use a held-out case. Rerun a case after a relevant fix. Include each contrast pair at least once per fortnight. |
| **Release evaluation** | **All active held-out cases**, no sampling. | Each case is run once per candidate build; if prompts, model routing or retrieval change, rerun the affected cases. The final candidate is tested after the last repair (T98). |
| **Coverage** | Report cases per language and category. | Missing coverage is a gap, not a pass. Synthetic fixtures are labelled and never counted as customer evidence. |

### 5.5 Evaluation load

Evaluation runs **one case workspace at a time** and does not run concurrent scoring of the same case, so that reviewer scores are not contaminated by parallel outputs. The product-level runtime load is declared separately in §7.3. Reviewer capacity is not a reason to skip a held-out case; if capacity is short, the release is reported as **not measurable**, not passed.

---

## 6. Held-out partition and enforcement

### 6.1 What is held out

The held-out partition contains cases reserved for final evaluation and **never** used to change system behaviour before the release scoring window. A case is held out only when it is authored for that purpose by someone who is not a prompt author, sealed before any tuning run, and registered in [`held-out/manifest.json`](held-out/manifest.json).

| Scope | Held-out members | Status |
|---|---|---|
| **T07 exemplars (this task)** | **None.** `T07-X1`/`T07-X2` are open calibration cases; `T07-X3`/`T07-X4` are sealed contrast seeds in [sealed-contrast/](sealed-contrast/README.md). All four were authored by the standard author, so none is independent held-out evidence. | **Not held out**; excluded from the 80% gate |
| **T23 case library** | Every case marked `HELD-OUT` in the T23 manifest; at least four cases, balanced Arabic and English | Pending T23 |
| **T71 final library** | Every case marked `HELD-OUT` in the T71 manifest; balanced Arabic and English coverage | Pending T71 |
| **Contaminated cases** | Any case that was used in tuning or exposed to a prompt author | Retired; cannot count toward the 80% gate |

The T07 cases may be used for reviewer norming and rubric examples (X1/X2) or reviewer calibration and regression contrast after unsealing (X3/X4). They are **not** held out, and a release summary must not count them in the 80% denominator.

### 6.2 What “never used for tuning” means

A held-out case may not be used for:

- prompt authoring, prompt editing or few-shot examples;
- model selection, routing, temperature or tool-policy tuning;
- retrieval configuration, Brain extraction rules or ranking changes;
- rubric anchor calibration or reviewer training;
- any experiment that changes behaviour before the release scoring window.

It may be used only for **final scoring** after the evaluation lead unseals it, and for **coverage reporting by case ID** (not by content) before then. The same tuning ban applies to the sealed contrast seeds while they are sealed, even though they are not gate-eligible.

### 6.3 Enforcement mechanism

1. **Sealed storage.** Held-out content lives only under [`held-out/`](held-out/README.md); contrast seeds live under [`sealed-contrast/`](sealed-contrast/README.md). Neither is linked from tuning notes, prompt files or the open case file. Access is limited to the evaluation lead and the designated scorers.
2. **Registers.** [`held-out/manifest.json`](held-out/manifest.json) is the single source of truth for gate-eligible membership; it is empty until T23. [`sealed-contrast/manifest.json`](sealed-contrast/manifest.json) records the T07 seeds and marks them `eligible_for_release_gate: false`. Both record ID, language, category, file, SHA-256, custodian, seal date and status.
3. **Run declaration.** Every prompt, model, retrieval or rubric experiment records the `case_ids` it used. Before the run, the evaluation lead checks the intersection with both registers. A non-empty intersection with the held-out register blocks the run; an intersection with the sealed-contrast register blocks it unless the run is the recorded calibration or regression contrast.
4. **Pre-merge check.** Prompt/config files and tuning records must not contain a held-out case ID or its text hash. The check is performed by the evaluation lead now and must become an automated CI check with the T23 case library. A failed check blocks merge.
5. **Unsealing.** Only the evaluation lead unseals a case for the release scoring window. Scoring packs are blinded; outputs are not returned to prompt authors until the gate result is recorded.
6. **Contamination rule.** Any tuning use or prompt-author exposure retires the case. Record it in the [Defect Register](Defect%20Register.md) as **High**; if it invalidates a release claim, the release lead escalates it to **Critical**. The case cannot count toward the 80% gate; a replacement is authored and sealed before the next release run.
7. **Reporting.** Held-out results are reported separately from tuning cases, with counts and denominators per language. They are never merged into a single favourable percentage. Sealed-contrast results are labelled as contrast, not held out.

**Current status (2026-12-11):** **0 held-out cases registered; 2 sealed contrast seeds.** No tuning run exists yet, so no held-out or contrast case has been used. The 80% gate is **not measurable**. No second-person review of the sealed content has occurred.

**Storage caveat.** In this documentation repository, “custodian-only access” is a procedural rule, not a filesystem control: anyone with repository access can open the folder. The SHA-256 manifest detects a change, not an unauthorized read. Before T23 registers the first held-out case, the library must move to an access-controlled store (a restricted private repository/branch or encrypted storage) with membership limited to the custodian and scorers. Until then the held-out register is empty, so there is no gate-eligible content to leak; the T07 contrast seeds are non-gate-eligible.

### 6.4 Changing held-out membership

- **Adding** a case before unsealing is allowed; update the manifest, hash the file, and record the addition. The author must not be a prompt author for the behaviour under test.
- **Removing or replacing** a case requires a written reason (contamination, ambiguity, or a broken source snapshot) and a new sealed file. The retired case ID is never reused.
- **Unsealing** does not remove the case from the partition; it only opens it for the scoring window. Once scored, it stays in the release set for that candidate and is resealed for the next candidate unless the evaluation lead records a reason to retire it.
- **No promotion by relabelling.** A T07 seed cannot be moved into `held-out/` and counted. To become held out it must be re-authored by a non-prompt author, re-sealed and registered with a new ID.

---

## 7. Provisional `D-55` ceilings and declared release load

### 7.1 Source policy — zero invented numbers

Every numeric limit in this standard comes from exactly one of these source classes:

| Source class | Meaning | How it is written |
|---|---|---|
| **T04 measured** | A value measured in KAN-11, traceable to `benchmark.md` or `evidence/`. | The value plus the T04 row/file. |
| **T04 structural** | A count directly enumerated by the selected T04 path (for example, the three defined search tiers). This is **not** a measurement and is never presented as one. | The value plus “T04 §8.x path”; marked **Provisional** with the task that confirms it. |
| **SYS §2.2** | An approved provisional target from [SYSTEM-ARCHITECTURE.md](../../../../../core/SYSTEM-ARCHITECTURE.md) §2.2. | The value plus “SYS §2.2”; marked **Provisional** where SYS calls it provisional. |
| **Provisional — Txx** | No approved value exists yet. | The field says `Provisional — Txx`; **no number is invented**. |

A number without one of these tags is a defect in this standard and must be removed or sourced. The `$0.40/task` and `$0.05/search` figures are **historical provisional sizing inputs** in SYS §2.2, not measured BusMora costs; they are tagged accordingly and must be confirmed at load by T58.

### 7.2 Per-task ceilings

All limits are **per Task** and include child work, retries and concurrent branches. A Quick Reply is not a Task and does not consume a Task slot. `Partial` means the Task stops gracefully with `partially_completed` and a clear reason; `awaiting_budget_approval` is retired and must never appear.

| Task type | LLM ceiling | Tool / provider ceiling | Cost ceiling | Latency target | Hard timeout | Usage ceiling | Concurrency | Status |
|---|---|---|---|---|---|---|---|---|
| **Quick Search** | 1 synthesis call; no planner or specialist (T04 §8.1 path; structural). **Provisional — T36.** | Up to 3 provider attempts: Exa primary → Brave web fallback → Browserbase last resort (T04 §8.1; structural). **No post-search fetch** (T04 guard 1). **Provisional — T36.** | **$0.05/search** (SYS §2.2, provisional). Measured provider components: Exa $0.004–$0.007; Brave $0.005; the LLM share is **Provisional — T08**. | **≤ 3 s p95** (SYS §2.2; T04 Quick Search target). Measured provider P50: Exa lite 434 ms, Exa auto 526 ms; Round-2 Top-5 758–1,001 ms. | **5 min outer Task cap** — the only approved research/crawl p95, not a quick-search-specific approval; a smaller quick-search stop is **Provisional — T36/T58**. | One successful result set; up to 3 provider attempts (structural); no extraction page; model tokens **Provisional — T08**. | Counts toward the 2 running Tasks per workspace (SYS §2.2); no separate search slot. | Frozen for Week 2; confirm T36/T58. |
| **Deep Research** | Planner + synthesis stages (T04 §8.2 path; structural); exact call count **Provisional — T25/T36/T42**. | Up to 3 provider families: Exa, Brave (news/web), Browserbase last resort (T04 §8.2; structural); selective extraction only when search text is under 1,500 clean chars (T04 guard 1); extraction page count **Provisional — T36/T42**. | **$0.40/task** (SYS §2.2, provisional). Measured components: Exa deep $0.012; Brave news $0.005; Exa contents $0.001/page. Firecrawl fallback is recorded in credits, not dollars (T04). | **≤ 5 min p95** (SYS §2.2). Measured: Exa deep P50 5.7–9.6 s; Firecrawl extraction P50 19.1 s. | **5 min provisional Task cap** derived from the SYS §2.2 p95; **Provisional — T58**. | Up to 3 provider families (structural); exact search attempts **Provisional — T36/T42**; extraction pages **Provisional — T36/T42**; model tokens **Provisional — T08**. | One research Task per slot; 2 running Tasks per workspace (SYS §2.2). | Frozen for Week 2; confirm T36/T42/T58. |
| **Site Crawl** | No LLM in the defined crawl step (deterministic Scrapling + JSON-LD; T04 §8.3); downstream extraction **Provisional — T28/T32**. | Shared `PageFetcher` cascade: Scrapling primary → Exa contents / Firecrawl → Browserbase HTML last resort (T04 §8.3); page count **Provisional — T36**. | **Provisional — T36/T58.** No separate crawl budget is approved; the only approved envelope is the SYS §2.2 `$0.40/task` provisional sizing input. Measured components: Scrapling $0; Exa contents $0.001/page; Firecrawl credits only. | **≤ 5 min p95** (SYS §2.2). Measured: Exa contents P50 452 ms/page; Firecrawl P50 19.1 s. | **5 min provisional Task cap** derived from the SYS §2.2 p95; **Provisional — T58**. | 1 crawl per workspace (SYS §2.2 hard limit); page count **Provisional — T36**; tokens **Provisional — T28/T32**. | **1 crawl per workspace** (SYS §2.2 hard limit); independent of the 2 Task slots. | Frozen for Week 2; confirm T36/T58. |
| **Quick Reply** | One direct routed reply through the synchronous path (T18); exact call/tool ceiling **Provisional — T18**. | No Task/orchestrator on the direct path (T18); exact tool allowance **Provisional — T18**. | **Provisional — T08** (T08 reports the expected quick-reply cost). | **≤ 3 s p95** (SYS §2.2); measured p95 **pending T18**. | **Provisional — T18/T58**. | 1 reply per message; tokens **Provisional — T08/T18**. | Synchronous per conversation; no Task slot; concurrent replies **Provisional — T18/T58**. | Latency frozen; call, cost and timeout limits provisional. |
| **Content / Diagnosis** | One deliverable per requested item (FR-29); LLM call count **Provisional — T25/T29/T42**. | Content-only tool allowance **Provisional — T25/T29**; diagnosis that needs research uses the Deep Research ceiling (T04 §8.1–8.2). | **$0.40/task** (SYS §2.2, provisional). | **≤ 30 s/piece p95** (SYS §2.2). | **30 s/piece provisional cap** derived from the SYS §2.2 p95; **Provisional — T58**. An unfinished piece returns `partial`. | 1 piece per requested item; tokens **Provisional — T08**. | Counts toward the 2 running Tasks per workspace (SYS §2.2). | Frozen for Week 2; confirm T29/T42/T58. |

**Shared latency targets (apply to every task type):**

| Event | Target | Source |
|---|---|---|
| Task acknowledgement | p95 **≤ 2 s** | SYS §2.2 |
| Canvas event delivery | p95 **≤ 500 ms** | SYS §2.2 |
| Content piece | p95 **≤ 30 s** | SYS §2.2 |
| Research and crawl | p95 **≤ 5 min** | SYS §2.2 |
| Quick reply | p95 **≤ 3 s** | SYS §2.2 |

### 7.3 Ceiling enforcement rules

1. **Outside the model.** Ceilings are enforced by deterministic counters and time limits around the orchestration, not by asking the model to stop. The model cannot raise a ceiling.
2. **Shared by children and retries.** Child work, concurrent branches and retries debit the parent Task’s ceiling. Spawning a child or retrying cannot create a fresh allowance. `D-55` and the domain Task aggregate require this.
3. **Graceful stop.** Exhausting any ceiling stops the Task and returns `partially_completed` / `partial` with a clear reason and the work that was completed. No silent truncation, no `awaiting_budget_approval` pause, no fallback to an unbounded provider.
4. **Metering.** Every model, tool, search and extraction call is recorded in Langfuse and internal usage records, including failed, retried and child calls. A cost figure that excludes failures or retries is not a valid ceiling result.
5. **No evasion.** Reclassifying work as a new Task, a different tool, or a child branch to escape a ceiling is an **AC-09 / FR-27** failure. The release suite checks it.
6. **Ceiling results are results.** A ceiling hit during the release suite is recorded as a release gap, not repaired by raising the ceiling. Raising a ceiling requires the §2.1 change record.

### 7.4 Declared release load

| Dimension | Declared value | Source | Status |
|---|---|---|---|
| Running Tasks per workspace | **2** | SYS §2.2 hard limit | Frozen |
| Crawls per workspace | **1** | SYS §2.2 hard limit | Frozen |
| Evaluation concurrency | **1 case workspace at a time**; no parallel scoring of the same case | This standard | Frozen |
| Weekly sample | **≥ 1 Arabic and ≥ 1 English case** per week | This standard | Frozen |
| Release sample | **All active held-out cases**; no sampling | PRD §10.2; this standard | Frozen |
| Reviewers per output | **2 independent**; a third on a ≥ 2-point disagreement | evaluation.md §4; this standard | Frozen |
| Cross-workspace staging load | **100 workspaces** with stubbed LLM/crawler is the only documented figure. It is a **local-capacity baseline**, not release evidence. | BACKEND §9.7; SYS §2.2 | **Provisional — T58** |
| Real-provider release load | To be declared and measured by T58 | PRD §10.2; SYS §2.2 | **Provisional — T58** |

The 100-workspace figure is not a promise that the product serves 100 real workspaces with real providers. SYS §2.2 says the historical run tested local capacity only. T58 must declare the real-provider load, record the environment size, data volume, provider set and concurrency, and compare every frozen ceiling with a measured value. Until then, no statement may present the 100-workspace run as release evidence.

### 7.5 Limits that remain open

| Limit | Why it is open | Confirming task |
|---|---|---|
| Quick Reply LLM count, tool count, hard timeout, usage and cost | The synchronous path and its cost are not measured. | T18 (time and UX); T08 (cost) |
| Content/Diagnosis LLM and tool counts, hard timeout, and its share of the `$0.40` | The orchestration and content path are not built; only the 30 s p95 target is approved. | T25/T29/T42; T58 |
| Deep Research extraction page count; Site Crawl page count | Not measured; the Scrapling smoke test was deferred from T04. | T36/T42 |
| Deep Research and Site Crawl hard timeouts | Only p95 targets exist; the 5 min values in §7.2 are provisional caps, not approved hard limits. | T36/T58 |
| A separate Site Crawl dollar budget | SYS §2.2 approves only the provisional `$0.40/task` sizing input, not a per-crawl budget. | T36/T58 |
| Firecrawl fallback dollar cost | T04 recorded credits, not a dollar price. | T36/T58 |
| Any hard stop below the 5 min provisional cap | No smaller stop is approved. | T36/T58 |
| Cross-workspace real-provider release load | The only documented run used stubs. | T58 |
| All `$0.40` and `$0.05` ceilings at load | SYS §2.2 calls them provisional sizing inputs. | T58 |

### 7.6 Measured T04 inputs used above

| Provider and mode | Measured P50 | Measured cost | Notes |
|---|---:|---:|---|
| Exa `search_lite` | 434 ms | $0.004/call | 20/20 success; 19/20 local/official; 19/20 signal ≥ 50%. |
| Exa `search_auto` | 526 ms (Round 1); 1,001 ms (Round-2 Top-5) | $0.007/call | 20/20; 9/10 OfficialTop3 in Round 2. |
| Brave `news_search` | 547 ms (Round 1); 950 ms (Round 2) | $0.005/call | 20/20; Arabic news index; no pre-call spend-cap API (wrapped by `D-55`). |
| Exa `search_deep` | 5.7–9.6 s | $0.012/call | 86.3% fact hit rate in Round 2; 7/10 OfficialTop3. |
| Exa `/contents` | 452 ms | $0.001/page | 10/10 usable; 2/2 Arabic PDFs; best overall extraction. |
| Firecrawl `/v2/scrape` | 19.1 s | Credits only | 9/10 usable; PDF/Arabic fallback; not a dollar figure in T04. |

Source: [T04 benchmark](../T04-Research%20source%20and%20provider%20baseline/benchmark.md) and its `evidence/` files. These are provider measurements, not end-to-end BusMora Task measurements; the LLM share and orchestration overhead are not included until T08/T58.

---

## 8. Maintenance

- **Each task** that changes a rubric-relevant behaviour, a ceiling, or the held-out set updates this standard and the [Release Ledger](Release%20Ledger.md) before it is considered finished.
- **Each weekly dogfooding run** uses [Weekly Comparison Record](Weekly%20Comparison%20Record.md) and records the build ID, fixture IDs, case IDs, scores, disagreements and defects.
- **Each defect** is entered in the [Defect Register](Defect%20Register.md) with the severity from [Defect Severity](Defect%20Severity.md).
- **T58** measures every ceiling at the declared load and records pass/fail. It does not silently raise a ceiling.
- **T59/T98** audit and certify the ledger; a missing row or missing evidence is a release gap.

## 9. Version history

| Version | Date | Change | Reason | Approver |
|---|---|---|---|---|
| 1.0 | 2026-12-11 | Initial frozen standard. | T07 / KAN-14. | Task owner; human sign-off pending |
