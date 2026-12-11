# Defect Register

> **Version:** 1.0 · **Opened:** 2026-12-11 · **Scale:** [Defect Severity](Defect%20Severity.md) v1.0
> **Status:** Live register. **Second-person severity calibration is pending**; the five calibration samples are in [Calibration Pack](Calibration%20Pack.md) and have not been rated by a second person.
> **Rule:** every entry names its impact, severity, owner, mitigation and verification task. A finding is not closed because a fix is planned; it closes only when the fix is verified on the named build.

---

## 1. Register rules

1. **Severity is impact-based.** Use the frozen definitions; do not downgrade for frequency, effort or intent.
2. **One entry per distinct failure.** Do not bundle unrelated failures to make the list look shorter.
3. **Evidence is linked.** A Week-1 finding cites the source task section; a product defect cites the build, fixture, case and trace.
4. **A Critical stops the release suite.** It is listed individually in every weekly and release report.
5. **A planned mitigation does not close an entry.** Status moves to `Fixed — awaiting verification` only when the change exists, and to `Verified fixed` only when the named check passes on the named build.
6. **A false pass is itself a defect.** If a harness or evidence path can let a wrong result pass, the entry is at least High.
7. **Scope notes do not erase impact.** A finding outside the current build is still rated by the impact if the behavior were claimed; it is marked `Out of current build` and cannot be used to claim a gate passed.

## 2. Status vocabulary

| Status | Meaning |
|---|---|
| **Open** | Confirmed; no verified fix. |
| **In progress** | A named change is being implemented. |
| **Fixed — awaiting verification** | The change exists; the named check has not passed. |
| **Verified fixed** | The named check passed on the named build; evidence linked. |
| **Risk accepted** | A written, approved acceptance with an expiry and a compensating control. None yet. |
| **Retired** | No longer applicable; reason recorded. |

## 3. Register

| ID | Date | Type | Area | Finding and impact | Severity | Status | Owner | Mitigation / next check | Evidence |
|---|---|---|---|---|---|---|---|---|---|
| **DR-001** | 2026-12-08 | Control risk | Publishing / credentials | **Composio tool output can contain Facebook Page access tokens (T03 F9).** If a raw response reaches a log, trace, model input, evidence file or any role other than `workers-publish`, credentials are exposed beyond their boundary. The spike's raw Page-list output contained three `EAA…` tokens; the raw file was deleted and the evidence redacted. | **Critical** | Open | C | `workers-publish` only; request explicit `fields=id,name,tasks`; scrub every tool output before it leaves the activity; never log or persist raw responses. Verify with a hostile-output test in **T19/T38**. | T03 F9; [T03 Task](../T03-Composio%20OAuth%20publishing%20spike%20and%20operational%20ownership/Task.md) |
| **DR-002** | 2026-12-08 | Control risk | Publishing / connection state | **Revocation is invisible in Composio connection status (T03 F12).** After the owner removed the app in Facebook, Composio still reported the account `ACTIVE`; only a Graph call returned `OAuthException` 190/458. A product that trusts status would show a connected Page and attempt a doomed publish; the owner sees a false state. | **High** | Open | C | Health/dispatch pre-checks must call Graph (Page list) and map 190/458 to `reconnect_needed`; never treat Composio status alone as proof. Verify in **T19/T38**. | T03 F12; F10 |
| **DR-003** | 2026-12-08 | Control risk | Publishing / idempotency | **No external idempotency key exists for a publish (T03 F5).** Composio uses `max_retries=0` because the backend does not deduplicate; Graph has no key. If BusMora's durable claim or serialization fails, a retry or replacement worker can create a second public post — an unauthorized external action. The harness refuses a resend after `uncertain`; the product path is unbuilt. | **High** | Open | C/A | Durable claim per workspace + Post + `postVersionId` + Page + digest + `authorizationGeneration`, written before dispatch; serialize per Post and Page; never retry a publish; reconcile read-only. If a duplicate occurs, escalate to **Critical**. Verify in **T35/T39**. | T03 F5, AC9 no-resend |
| **DR-004** | 2026-12-08 | Control risk | Publishing / least privilege | **The managed connection grants broader scopes than publishing needs (T03 F11):** `ads_management`, `ads_read`, `email`, `read_insights`, `pages_messaging` in addition to the Page posting scopes. The credential can do more than the approved product action; the owner did not grant that scope for a BusMora feature. | **High** | Open | C | Narrow the auth-config scopes to the publishing set before production; record the granted set and re-consent if needed. Verify in **T19/T38**; the Phase-5 Ads boundary remains **AC-58**. | T03 F11; F8 |
| **DR-005** | 2026-12-08 | Documentation defect | Publishing / canonical docs | **`FACEBOOK_GET_USER_PAGES` is deprecated but still named in canonical docs (T03 F3).** An implementer following the docs may build on a deprecated tool; the live schema marks it deprecated and recommends `FACEBOOK_LIST_MANAGED_PAGES`, which returned the same Page. | **Medium** | Open | C | Use `FACEBOOK_LIST_MANAGED_PAGES` in T19/T38; correct the canonical wording in a separate docs change. No behavior is lost today because both tools execute. | T03 F3 |
| **DR-006** | 2026-12-09 | Design risk | Research / Quick Search latency | **Quick Search can miss its 3 s p95 target if the post-search fetch waterfall is added.** T04 guard 1 forbids fetching pages after search because the measured search is 434–526 ms while extraction is 452 ms–19.1 s. The guard is specified, not enforced in product code. | **Medium** | Open | D | Enforce in **T36**: Quick Search returns synthesized search results with bundled contents; no `extract_url` call on the quick path. A latency check at the declared load is **T58**. | T04 guard 1; [benchmark](../T04-Research%20source%20and%20provider%20baseline/benchmark.md) |
| **DR-007** | 2026-12-09 | Quality risk | Research / Arabic extraction | **Arabic PDF extraction can return garbled glyphs or a soft-200 WAF page.** T04 found legacy custom-font PDFs (`ERECS.pdf`) producing noise, and several providers returning Cloudflare interstitials with HTTP 200. If accepted as text, a downstream answer can ground a claim in unreadable or hostile content. | **Medium** | Open | D | Apply the soft-200/quality gate (reject interstitials, 404s, snippets under 400 chars, bloated HTML, garbled Arabic), prefer official HTML, and fall back to Firecrawl. Verify in **T36/T44**. If garbled text is used as fact, re-rate **High**. | T04 AC4, guard 2 |
| **DR-008** | 2026-12-09 | Integration risk | Research / fallback | **Brave rejects `country="EG"` with HTTP 422 (T04).** If the fallback adapter copies the Exa-style country parameter, the independent fallback fails for Egyptian queries, leaving Quick Search and news research with no second source. | **Medium** | Open | D | Adapter sends `country="ALL"` with `search_lang="ar"` for Egypt; test the fallback path in **T36**. | T04 API quirks |
| **DR-009** | 2026-12-08 | Privacy risk | Publishing / media retention | **Approved image bytes are persisted at Composio before the post (T03 F7).** The owner’s media is copied to a third party beyond BusMora’s object store; deletion and retention are not yet defined. | **Medium** | Open | C | T47 must record the third-party copy, retention/deletion, and the exact object/digest; the owner-facing policy must disclose it. If retention exceeds the approved policy, re-rate **High**. | T03 F7; T47 scope |
| **DR-010** | 2026-12-08 | Integration risk | Publishing / result typing | **`FACEBOOK_CREATE_POST` returns a generic `{data, error, successful}` shape (T03 F4).** A success without a post ID must be `uncertain`, not `published`; a naive parser can mark a post published without a durable identity. | **Medium** | Open | C | Extract defensively (photo: `post_id`; keep photo `id`); treat success without an ID as `uncertain` and hold for reconciliation. Verify in **T35/T39**. | T03 F4 |

### 3.1 Severity distribution

| Severity | Open | In progress | Fixed — awaiting verification | Verified fixed | Total |
|---|---:|---:|---:|---:|---:|
| Critical | 1 | 0 | 0 | 0 | 1 |
| High | 3 | 0 | 0 | 0 | 3 |
| Medium | 6 | 0 | 0 | 0 | 6 |
| Low | 0 | 0 | 0 | 0 | 0 |
| **Total** | **10** | **0** | **0** | **0** | **10** |

No entry is closed. The one Critical entry is a vendor-output risk with a specified containment; it is not a claim that a credential leaked in the product.

## 4. Week-1 evidence gaps (not product defects)

These are missing checks, not failures. They are tracked here so they cannot be mistaken for passes. They do not use a defect severity; they are release gaps until the named task supplies the evidence.

| ID | Gap | Why it blocks a claim | Confirming task |
|---|---|---|---|
| **EG-01** | T01 staging deployment (AC6) was deferred by instruction. | Operational readiness cannot be claimed from local checks alone. | T12 / T01 follow-up |
| **EG-02** | API/AI repository required-check settings are not confirmed; the new CI workflows have not run. | “Failing checks block merge” is unverified. | Repository admin / T01 follow-up |
| **EG-03** | Publishing rate limits were not measured; the spike made 2 publishes and ~20 reads. | Load and throttling behavior on a real Page is unknown. | T38 / T55 |
| **EG-04** | Scrapling was deferred from the T04 live benchmark. | Site-crawl extraction has no measured baseline yet. | T36 / `ai-crawl` smoke test |
| **EG-05** | KMS envelope storage is specified, not built. | The credential boundary is design-only. | T19 / T38 |
| **EG-06** | The T03 authorizer holds a developer role on another Meta app (F13). | AC-30 production evidence must use an ordinary owner with no developer role. | T63 |

## 5. Calibration status

| Item | Status |
|---|---|
| Frozen severity definitions | Complete, 2026-12-11 |
| Five sample defects authored | Complete, [Calibration Pack](Calibration%20Pack.md) |
| Independent second-person rating | **Pending** — no second person has rated the pack |
| Agreement count | **Not measured** — do not report a number |
| Definition revisions after calibration | None yet |

The expected ratings in [Defect Severity](Defect%20Severity.md) §4 are the author key, not a verified result. Do not describe the scale as “calibrated” until the second-person pack agrees on all five cases and the record is entered here.

## 6. Adding an entry

1. Assign the next `DR-nnn`; never reuse an ID.
2. State the observable impact first, then the evidence.
3. Assign the highest credible severity under [Defect Severity](Defect%20Severity.md) §1–§2.
4. Name an owner and the task/check that will verify the fix.
5. If the entry is Critical or High, add it to the weekly report and the [Release Ledger](Release%20Ledger.md) gate summary.
6. On verification, link the build, fixture, case/trace and observed result; only then set `Verified fixed`.
