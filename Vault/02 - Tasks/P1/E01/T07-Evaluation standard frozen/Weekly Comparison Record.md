# Weekly Comparison Record

> **Version:** 1.0 · **Date:** 2026-12-11 · **Part of:** [Evaluation Standard](Evaluation%20Standard.md)
> **Status:** Template frozen. **No weekly comparison has been run.** Week 1 had no Brain or Task pipeline to compare, so the Week-1 section imports findings and infrastructure evidence only — it does not report a score, a winner or a pass.
> **Purpose:** Give every weekly dogfooding run a repeatable record of **Hybrid Brain** output versus the **`D-23` document-only control route**, with the build and fixture identified, so a later reader can reproduce or challenge the result.

---

## 1. What is compared

| Arm | Route | What the model may see |
|---|---|---|
| **H — Hybrid Brain** | The current product route under test. | Eligible structured Brain facts, confirmed brand/procedural rules, and retrieved context that passes the eligibility check. |
| **D — Document-only (`D-23`)** | Internal evaluation control route only. Never a product surface. | The same case documents and the same request, without the structured Brain retrieval. |

Both arms receive the **same case ID, same owner request, same language and same model/routing configuration** unless the comparison is explicitly about one of those variables. A comparison that changes two variables at once is invalid and is recorded as `invalid — confounded`.

The comparison answers one question: **does the structured Brain improve decision usefulness enough to justify its complexity?** It does not test whether the product is released; the release gate uses held-out cases under [Evaluation Standard](Evaluation%20Standard.md) §5.

---

## 2. Identifiers

Every row must carry all four identifiers. A run missing any of them is **not evidence** and is discarded.

| Field | Format | Example (illustrative only) |
|---|---|---|
| **Build ID** | `<repo>@<commit>` for the product build, plus the AI model/config revision if it differs | `busmora-api@<sha>+busmora-ai@<sha>` |
| **Fixture ID** | `FX-<owner>-<lang>-<version>` | `FX-CAIRO-PHYSIO-AR-v1` |
| **Case ID** | The T23/T71 library ID; never a held-out ID in a tuning week | `CASE-014` |
| **Run ID** | `<week>-<date>-<arm>-<case>` | `W06-20270115-H-CASE-014` |

Fixture IDs and versions are recorded in the run note. A fixture change creates a new version; results from different fixture versions are never averaged together.

---

## 3. Run log (append-only)

| Week | Date | Build ID | Arm | Fixture ID | Case ID | Lang | Fluency | Language fit | Brand fit | Cultural fit | Grounding | Final | Defect IDs | Reviewers | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|  |  |  | H / D |  |  | ar / en |  |  |  |  |  | pass / fail / not measurable |  |  |  |

Rules for filling the table:

- One row per **case per arm**. Do not collapse H and D into one row.
- Scores are the final scores after the tie-break rule; the raw reviewer scores and any third score go in the run note, not in this summary row.
- `Final` is `pass` only if all five dimensions pass and no Critical defect is attached; otherwise `fail` or `not measurable`.
- A `not measurable` row is a gap, not a pass, and is reported in the weekly summary.
- Never enter a score for a run that did not happen. An empty row is honest; a fabricated score is a Critical defect.

## 4. Run note (one per comparison pair)

Copy this block for each case pair. Keep it with the case outputs in the weekly evidence folder.

```text
Week:
Date:
Build ID:
Model / routing revision:
Fixture ID and version:
Case ID:
Language:
Arm order (randomised?):
Reviewers (2 independent, names/roles):
Third reviewer (only if disagreement >= 2):
Held-out used? (must be "no" for tuning weeks):
Prompt/config changes since last run:
Outputs stored at:
Raw scores (H): fluency / language fit / brand fit / cultural fit / grounding
Raw scores (D): fluency / language fit / brand fit / cultural fit / grounding
Disagreements and third scores:
Defects raised (IDs):
Decision: H better / D better / no material difference / invalid
What changed in the product as a result:
```

The decision rule is deliberately narrow: **H better** requires a material improvement on the decision-usefulness dimensions (factual grounding, brand fit, cultural fit) without a regression in fluency or language fit. A one-point difference on a single case is `no material difference`; it is not a product win.

## 5. Validity checks

- [ ] Both arms use the same case and fixture version.
- [ ] Both arms use the same build and model configuration, unless the run is explicitly an ablation and says so.
- [ ] The reviewer pair is independent and qualified in the output language.
- [ ] The outputs are blinded; reviewers do not know which arm produced which output.
- [ ] No held-out case ID or content appears in the week’s tuning material.
- [ ] Defects use the frozen [severity scale](Defect%20Severity.md).
- [ ] The run note records the raw scores, not only the final.
- [ ] A failed or missing run is recorded as a gap, not omitted.

## 6. Week-1 import (2026-12-07 to 2026-12-11)

Week 1 produced **no Hybrid Brain versus document-only comparison**, because `T24` (Hybrid Brain retrieval), `T22` (durable Task lifecycle), `T23` (case library) and the Director path were not built. The following verified findings are imported as **inputs** to the standard and the [Release Ledger](Release%20Ledger.md); they are not quality scores.

| Source | Finding | Effect on this record | Where recorded |
|---|---|---|---|
| **T01 (KAN-8)** | Seven backend roles start locally; API 68 tests, AI 59 unit + 2 integration tests, health/readiness 200. Staging (AC6) deferred; required-check settings pending. | The comparison can use a local build ID and fixture, but no comparison is valid until the Task/Brain path exists. Staging evidence is a release gap. | Ledger FR-01/NFR-05/NFR-08 rows; §7 gaps |
| **T03 (KAN-10)** | Managed OAuth connect, Page list, text/link and single-image publication with read-back, and revocation → `reconnect_needed` verified on a test Page. Rate limits not measured. | A future comparison may use a real published Post as an output artifact; it may not treat the spike as product quality evidence. Publishing findings enter the Defect Register. | Defect Register DR-001…DR-005; ledger FR-31/33/34/36 |
| **T03** | Composio can return Page access tokens in tool output (F9); revocation is invisible in connection status (F12); no external idempotency key (F5); broad scopes granted (F11). | These are control-boundary risks for any future output that publishes; they do not change the rubric. | Defect Register DR-001…DR-004 |
| **T04 (KAN-11)** | 11-provider baseline; Exa lite/auto 434/526 ms at $0.004/$0.007; Brave news 547–950 ms at $0.005; Exa deep 5.7–9.6 s at $0.012; Exa contents 452 ms at $0.001/page; Firecrawl 19.1 s; Scrapling deferred. | Latency and cost columns in the run note use these measured provider inputs until T58 measures the end-to-end Task. The comparison itself is about usefulness, not speed. | Evaluation Standard §7.6; ledger FR-24/28/NFR-06 |
| **T04** | Quick Search must not trigger the post-search fetch waterfall; Deep Research skips URLs with ≥1,500 clean chars; soft-200/WAF/PDF quality gates required. | A weekly run must record which retrieval path was used; otherwise a quality difference may be a retrieval difference. | Evaluation Standard §7.2; Defect Register DR-006 |
| **T02 (bilingual app shell)** | No task record exists in this folder as of 2026-12-11, so no finding or evidence is imported. | The AR/EN shell is not counted as a comparison input or a release pass. | §7 gap row |
| **T03/T01** | Open evidence gaps: staging, required CI checks, rate limits, Scrapling smoke test. | Week 1 is **not** a comparison baseline and cannot be used to claim an 80% gate. | §7 below; ledger gate summary |

### 6.1 First scheduled comparison

The first valid fixed-fixture comparison is scheduled with **T24** (Week 6), which explicitly requires repeated Hybrid Brain versus `D-23` comparison on fixed fixtures. **T23** supplies the case library; **T71/T93** supply the held-out release comparison. Until then this record remains a template plus the Week-1 import above.

## 7. Open gaps after Week 1

| Gap | Why it matters | Owner / confirming task |
|---|---|---|
| No T02 task record | The bilingual shell evidence is unavailable, so no AR/EN shell claim is made. | T02 owner / T07 follow-up |
| No Brain/Task pipeline | No H-vs-D comparison is possible. | T24/T25 |
| No case library beyond four T07 fixtures | Four cases cannot support a per-language gate or a weekly rotation. | T23 (14), T71 (~24) |
| No staging build | The comparison build is local only; release evidence needs staging. | T01 AC6, T12 |
| No measured quick-reply latency | The 3 s target is unverified. | T18 |
| No end-to-end Task cost | Provider costs are measured, but the LLM/orchestration share is not. | T08/T58 |
| No qualified reviewer pair recorded | Reviewer calibration is pending; no human scores exist. | Evaluation lead / T07 sign-off |
| Publishing rate limits unmeasured | A load comparison could hit provider throttling and produce a false failure. | T38/T55 |

## 8. Reporting rule

The weekly summary reports:

- cases run, by language and category, with denominators;
- H and D results separately, never only the better arm;
- every `not measurable` and every gap;
- defects by severity, with Critical/High listed individually;
- the product change made in response, or “none”.

A week with no valid run is reported as **no comparison**, not as a pass, a tie or “no regression”.
