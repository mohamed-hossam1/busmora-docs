# Release Ledger

> **Version:** 1.0 · **Created:** 2026-12-11 · **Owner:** T07 (structure), T59 (audit)
> **Scope:** one row per active FR, NFR and acceptance scenario in [SYSTEM-ARCHITECTURE.md Appendix A](../../../../../core/SYSTEM-ARCHITECTURE.md) and [PRD v2.0](../../../../../core/prd.md). Retired `FR-47` and `AC-26` are listed once as retired and are not release obligations.
> **Rule:** a row is evidence only when it names a build, fixture and observed result. Design documents, plans, screenshots and mocks are **not** pass evidence. An empty evidence cell is honest; a fabricated one is a Critical defect.

---

## 1. How to read this ledger

### 1.1 Counts

| Set | Active | Rows below | Passed | Partial | Planned | Not measurable |
|---|---:|---:|---:|---:|---:|---:|
| Functional requirements (FR-01–58, FR-47 retired) | 57 | 57 | 0 | 5 | 52 | 0 |
| Non-functional requirements (NFR-01–09) | 9 | 9 | 0 | 2 | 7 | 0 |
| Acceptance scenarios (AC-01–25, AC-27–58, AC-26 retired) | 57 | 57 | 0 | 5 | 52 | 0 |
| **Total** | **123** | **123** | **0** | **12** | **111** | **0** |

No row is `Passed`. Week-1 evidence is real but partial: it covers local infrastructure, a test-Page publication, and provider measurements — not an end-to-end BusMora build. Gate results are in §6; they are **not measurable**, not passed.

### 1.2 Status vocabulary

| Status | Meaning |
|---|---|
| **Passed** | A real build met the row on the named fixture/load, with linked evidence. None yet. |
| **Partial** | Some real evidence exists, but the row is not met or not fully exercised. The remaining task is named. |
| **Planned — Txx** | No implementation evidence; the scheduled task that will supply it is named. |
| **Not started** | No scheduled implementation task is known. Not used for any active row. |
| **Not measurable** | The check cannot be run (no build, no reviewer, no held-out run). A gap, never a pass. |
| **Retired** | Removed from release scope; identifier reserved. |

### 1.3 Accountable owner

`A` = backend/platform, `B` = web/frontend, `C` = publishing/integration/operations, `D` = AI/research/evaluation. These are the planning workstream placeholders, not permanent named assignments. The verified Week-1 mapping is **A = Ammar Alaa, B = Abdelrahman Emad, C = Abdelrahman Mohammed, D = Mohammed Hossam** (T03 AC6). Later-week named owners are assigned at the start of each week and are **not invented here**.

### 1.4 Fixtures and load conditions

| ID | Fixture / condition |
|---|---|
| **FX-A** | Arabic Cairo service business, one workspace, confirmed Brain facts and labelled unknowns ([T07-X1](Exemplar%20Cases.md)). |
| **FX-B** | English Riyadh clinic, one workspace, price conflict and no-show data ([T07-X2](Exemplar%20Cases.md)). |
| **FX-C** | Two workspaces (Arabic owner + English owner) with separate Brain, files, connections and outputs; cross-workspace probes. |
| **FX-D** | Declared load: 2 running Tasks + 1 crawl per workspace; the 100-workspace local baseline is a **provisional capacity input**, not release evidence (SYS §2.2; T58). |
| **FX-E** | Failure injection: provider timeout, OAuth revocation, stale approval, duplicate dispatch, worker crash, ambiguous publish result. |
| **FX-F** | Data file: CSV/XLSX with unknown values, zero denominator, duplicate/overlapping rows, mixed currency and metric definitions. |
| **FX-G** | Source fixture: contradictory and hostile public pages, Arabic PDF, WAF/Cloudflare interstitial, soft-200 page. |
| **FX-H** | Mobile Arabic RTL and English LTR review/approval journey, keyboard and mixed-script content. |
| **FX-I** | Removed-surface inventory: routes, OpenAPI, schemas, jobs, notifications, UI labels. |
| **FX-J** | Publishing: Composio-authorized test Page (spike) or production Page (T63), text/link and single-image. |

Default condition for every row: staging (or a named build), Arabic and English, declared load `FX-D` where the row touches runtime. A row that needs a special fixture names it.

### 1.5 Evidence tags

| Tag | What it is |
|---|---|
| **W1-T01** | Local seven-role startup; API 68 tests; AI 59 unit + 2 integration tests; health/readiness 200. **Staging AC6 deferred; required CI checks pending.** |
| **W1-T03** | Composio Managed OAuth; test-Page text/link and single-image publication; read-back; no-resend harness; revocation → `reconnect_needed`; KMS inventory specified, not built; rate limits not measured. |
| **W1-T04** | 11-provider research baseline; measured Exa/Brave/Firecrawl/Exa-contents cost and latency; selected modular stack; Scrapling smoke test deferred. |
| **T07** | This standard (rubric, severity, held-out rule, ceilings). It is a frozen definition, not product evidence. |

---

## 2. Functional requirements

| ID | Requirement | Implementation reference (tasks · module) | Accountable | Fixture / load | Evidence | Status |
|---|---|---|---|---|---|---|
| FR-01 | Accounts and workspace | T09, T13, T15 · identity | A/B | FX-A/B; FX-C | — | Planned — T09 |
| FR-02 | Navigation | T02, T26, T51, T54 · identity / frontend shell | B | FX-A/B | — | Planned — T26 |
| FR-03 | Website import | T28, T32 · identity / crawls / brain | A/D | FX-A/B; FX-G | — | Planned — T28 |
| FR-04 | Confirmed intake and selective auto-approval | T26, T32 · identity / crawls / brain | A/D | FX-A/B | — | Planned — T26 |
| FR-05 | Completion choice | T26 · identity / crawls / brain | A/B | FX-A/B | — | Planned — T26 |
| FR-06 | Unified essential business form | T26, T32 · identity / crawls / brain | A/B | FX-A/B | — | Planned — T26 |
| FR-07 | Social import visibility | T26, T59 · identity / crawls / brain | B | FX-I | — | Planned — T26 |
| FR-08 | Structured memory | T17, T24, T50, T90, T77 · brain | D/A | FX-A/B | — | Planned — T17 |
| FR-09 | Epistemic and lifecycle state | T17, T46, T50 · brain | D/A | FX-A/B | — | Planned — T17 |
| FR-10 | Update rules | T26, T46, T50, T66 · brain | D/A | FX-A/B; FX-E | — | Planned — T46 |
| FR-11 | Historical work | T18, T20, T24, T25, T86 · brain | D/A | FX-A/B | — | Planned — T18 |
| FR-12 | Interactive graph | T17, T50, T77 · brain | D/B | FX-A/B; FX-H | — | Planned — T50 |
| FR-13 | Owner data controls | T19, T50, T52, T65, T67, T69 · brain | A/D | FX-C; FX-F | — | Planned — T50 |
| FR-14 | Business-aware diagnosis | T48, T37, T56, T91 · tasks | D | FX-A/B; T56 cases | — | Planned — T48 |
| FR-15 | Marketing scope | T25, T48 · tasks | D | FX-A/B | — | Planned — T48 |
| FR-16 | Complete actionable Roadmap | T37, T41, T45, T88, T89 · tasks | D/B | FX-A/B | — | Planned — T37 |
| FR-17 | Direct Chat | T18, T22, T25, T29, T79 · conversation / tasks | D/B | FX-A/B | — | Planned — T18 |
| FR-18 | Choice-first clarification | T10, T40 · conversation / tasks | B/D | FX-A/B | — | Planned — T40 |
| FR-19 | Fast Router | T18 · tasks / AI compute | D | FX-A/B; FX-D | — | Planned — T18 |
| FR-20 | Dynamic Orchestrator | T22, T25, T42 · tasks / AI compute | D | FX-D | — | Planned — T25 |
| FR-21 | Specialist capabilities | T25, T36, T48, T35, T72, T75 · tasks / AI compute | D | FX-A/B; FX-D | — | Planned — T25 |
| FR-22 | Authentic conversation-local Canvas | T33, T40, T80 · tasks / AI compute | D/B | FX-A/B; FX-E | — | Planned — T33 |
| FR-23 | Durable work and retry presentation | T22, T33, T57 · tasks / AI compute | D/A | FX-E | — | Planned — T22 |
| FR-24 | Dynamic multi-source research | T36, T44 · tasks / crawls / brain | D | FX-G; FX-D | W1-T04 provider baseline only; not product evidence | Planned — T36 |
| FR-25 | Research output | T36, T44 · tasks / crawls / brain | D | FX-A/B; FX-G | — | Planned — T36 |
| FR-26 | Evidence quality | T44, T56 · tasks / crawls / brain | D | FX-G | — | Planned — T44 |
| FR-27 | Fixed per-task ceilings (`awaiting_budget_approval` retired) | T42 · tasks / crawls / brain | D/A | FX-D; FX-E | T07 ceilings frozen; no enforcement build | Partial — enforcement T42 |
| FR-28 | Modular research capability | T04, T36 · tasks / crawls / brain | D | FX-G | W1-T04 selected modular stack only; no product build | Planned — T36 |
| FR-29 | Flexible output size | T29, T74, T76 · deliverables / publishing | C/D | FX-A/B | — | Planned — T29 |
| FR-30 | Brand understanding and claim integrity | T32, T29, T74, T76 · deliverables / publishing | D/C | FX-A/B | — | Planned — T29 |
| FR-31 | Text-first assets | T21, T29, T47 · deliverables / publishing | C/D | FX-J | W1-T03 single-image attachment verified on a test Page | Partial — product T21/T47 |
| FR-32 | Language and audience fit | T08, T29, T56, T95 · deliverables / publishing | D/B | FX-A/B; FX-H | T07 rubric frozen (evaluation input, not product evidence) | Planned — T08/T29/T56 |
| FR-33 | Connected Facebook Page | T03, T19, T35, T38, T43, T47, T63 · publishing / connections | C | FX-J; FX-E | W1-T03 managed OAuth + test-Page publish/read-back; production T63 | Partial — production T19/T63 |
| FR-34 | Review and approval | T31, T47, T82 · publishing / connections | C/A | FX-J; FX-E | W1-T03 exact-content approval in the spike | Partial — product T31 |
| FR-35 | Scheduled execution | T35, T43, T68, T55 · publishing / connections | C | FX-J; FX-E | — | Planned — T35 |
| FR-36 | Verification and recovery | T39, T43, T55 · publishing / connections | C | FX-J; FX-E | W1-T03 read-back, no-resend harness, revocation → `reconnect_needed`; product path T39 | Partial — product T39/T43 |
| FR-37 | Other external actions | T59 · publishing / connections | C | FX-I | — | Planned — T59 |
| FR-38 | Requested file analysis | T72, T75 · deliverables / tasks | D/A | FX-F | — | Planned — T72 |
| FR-39 | Goal-based interpretation | T72, T75 · deliverables / tasks | D | FX-F | — | Planned — T72 |
| FR-40 | Evidence governance | T72, T75 · deliverables / tasks | D/A | FX-F | — | Planned — T72 |
| FR-41 | Document Deliverables | T20, T29, T52, T86 · deliverables / publishing | C/D | FX-A/B | — | Planned — T20 |
| FR-42 | Context reuse | T24, T25, T46, T50, T65, T66 · brain | D/A | FX-A/B; FX-E | — | Planned — T24 |
| FR-43 | Full localization and responsive access | T02, T10, owner-facing tasks, T54, T92 · identity / all UI | B | FX-H | — | Planned — T02/T10 |
| FR-44 | Independent language choices | T02, T18, T29, T31, T73 · identity / all UI | B/D | FX-A/B; FX-H | — | Planned — T02 |
| FR-45 | Goal and practical constraints | T30, T34 · tasks | D | FX-A/B | — | Planned — T30 |
| FR-46 | Executable steps | T37, T41, T45, T49 · tasks | D/B | FX-A/B | — | Planned — T37 |
| FR-47 | **Retired recurring-performance feature** | — | — | — | — | **Retired** (not a release obligation) |
| FR-48 | Context impact and freshness | T66, T68, T55 · brain | D/A | FX-E | — | Planned — T66 |
| FR-49 | Honest capability and handoff contract | T37, T45, T49, T59, T64, T85 · tasks | D/C | FX-A/B | — | Planned — T37 |
| FR-50 | Authentication and optional Closed Beta gating | T09, T13, T70, T83 · identity | A/B | FX-A/B; FX-C | — | Planned — T09 |
| FR-51 | Roadmap Discovery | T30, T34, T79, T84 · tasks | D/B | FX-A/B | — | Planned — T30 |
| FR-52 | Inline `Ask Director` and `AI Prefill` (`D-64`) | T79 · tasks | D/B | FX-A/B | — | Planned — T79 |
| FR-53 | Step control | T22, T45, T49 · tasks | D/A | FX-E | — | Planned — T22 |
| FR-54 | Plan lifecycle and revision | T37, T41, T88, T89 · tasks | D/B | FX-A/B | — | Planned — T37 |
| FR-55 | Scheduling | T27, T31, T35, T78, T81, T82, T87 · publishing / connections | C/B | FX-J; FX-H | — | Planned — T27 |
| FR-56 | Settings, notifications and Admin controls | T19, T43, T51, T73, T70, T83, T88, T89 · identity / connections / notifications | C/B | FX-A/B; FX-E | — | Planned — T19 |
| FR-57 | Output ownership | T27, T29, T74, T76, T79 · deliverables / publishing | C/D | FX-A/B | — | Planned — T27 |
| FR-58 | Removed surface exclusion | T02, T59 · identity / frontend shell | B | FX-I | — | Planned — T59 |

## 3. Non-functional requirements

| ID | Requirement | Implementation reference (tasks · scope) | Accountable | Fixture / load | Evidence | Status |
|---|---|---|---|---|---|---|
| NFR-01 | Truthful state | T22, T33, T35, T39, T49, T59, T77, T78, T81 · all modules | A–D | FX-E | — | Planned — T22 |
| NFR-02 | Source integrity | T32, T36, T44, T56 · all modules | D/A | FX-G | — | Planned — T32 |
| NFR-03 | Workspace security | T09, T13, T15, T19, T53 · all modules | A/C | FX-C | W1-T03 credential boundary and KMS inventory **specified, not built**; isolation untested | Partial — T15/T53 |
| NFR-04 | Untrusted input handling | T20, T25, T28, T32, T44, T53, T72, T75 · all modules | A/D | FX-G; FX-F | — | Planned — T20 |
| NFR-05 | Durable execution and recovery | T06, T16, T22, T39, T43, T55, T57, T60, T69 · all modules | A/C | FX-E | W1-T01 local role readiness only; not durable execution evidence | Planned — T06/T39 |
| NFR-06 | Resource accountability | T14, T18, T42, T58 · all modules | A/D | FX-D | W1-T04 provider costs/latency; no per-task accounting or declared-load run | Partial — T14/T58 |
| NFR-07 | Accessible bilingual operation | T02, T10, T31, T54, T56, T92, T95 · all modules | B | FX-H | — | Planned — T02/T10 |
| NFR-08 | Observability and guarded operations | T11, T14, T64, T83 · all modules | A/C | FX-D | W1-T01 health/readiness only; no Langfuse/admin/runbook evidence | Planned — T11/T14 |
| NFR-09 | Data control | T16, T50, T52, T60, T64, T65, T67, T69 · all modules | A/D | FX-C; FX-F | — | Planned — T16 |

## 4. Acceptance scenarios

| ID | Scenario | Requirements | Accountable | Fixture / load | Evidence | Status |
|---|---|---|---|---|---|---|
| AC-01 | Website onboarding | FR-03, FR-04 | A/D | FX-A/B; FX-G | — | Planned — T26/T28/T32 |
| AC-02 | Manual onboarding | FR-06 | A/B | FX-A/B | — | Planned — T26 |
| AC-03 | Brain governance | FR-04, FR-08, FR-09, FR-10, FR-12, FR-42 | D/A | FX-A/B | — | Planned — T17/T46/T50 |
| AC-04 | Diagnosis and Roadmap | FR-14, FR-15, FR-16, FR-45, FR-46 | D/B | FX-A/B | — | Planned — T30/T37/T41/T48 |
| AC-05 | Direct work | FR-11, FR-17 | D/B | FX-A/B | — | Planned — T25/T29 |
| AC-06 | Dynamic orchestration | FR-19, FR-20, FR-21 | D | FX-D | — | Planned — T18/T25/T42 |
| AC-07 | Authentic AgentCanvas | FR-21, FR-22 | D/B | FX-E | — | Planned — T33/T40 |
| AC-08 | Multi-source research | FR-24, FR-25, FR-26, FR-28 | D | FX-G; FX-D | W1-T04 provider baseline only; no end-to-end run | Planned — T36/T44 |
| AC-09 | Fixed ceilings and graceful partial stop | FR-20, FR-27, FR-28 | D/A | FX-D; FX-E | T07 standard frozen; enforcement not built | Partial — T42 |
| AC-10 | Campaign creation | FR-29, FR-30, FR-31 | C/D | FX-A/B | — | Planned — T29/T74/T76 |
| AC-11 | Language experience | FR-32, FR-43, FR-44 | B | FX-H | — | Planned — T02/T29/T54 |
| AC-12 | Facebook publishing (Composio) | FR-31, FR-33, FR-34, FR-36 | C | FX-J; FX-E | W1-T03 text/link + single image published and read back on a test Page; no scheduled dispatch yet | Partial — T31/T35/T43 |
| AC-13 | Approval invalidation | FR-34, FR-35 | C | FX-J; FX-E | — | Planned — T31/T55 |
| AC-14 | Requested file analysis | FR-38, FR-39, FR-40 | D/A | FX-F | — | Planned — T72/T75 |
| AC-15 | History and control | FR-11, FR-13, FR-41, FR-42 | A/D | FX-C; FX-F | — | Planned — T19/T52/T65 |
| AC-16 | Honest availability | FR-07, FR-37, FR-49 | B/C | FX-I | — | Planned — T26/T59 |
| AC-17 | Operational readiness | FR-01, FR-13, FR-23 | A/C | FX-C; FX-E; FX-D | W1-T01 local roles/tests/health; staging, security, recovery, load pending | Partial — T53/T59/T60 |
| AC-18 | New service business, unknown audience | FR-14, FR-25, FR-45 | D | FX-A/B | — | Planned — T37/T48/T56 |
| AC-19 | Many inquiries, few qualified | FR-14, FR-45 | D | FX-A/B | — | Planned — T48/T56 |
| AC-20 | Material practical constraints | FR-14, FR-45 | D | FX-A/B | — | Planned — T30/T34/T37 |
| AC-21 | No website, working messaging route | FR-06, FR-14, FR-45 | D/B | FX-A/B | — | Planned — T26/T37 |
| AC-22 | One scoped Arabic Post | FR-17, FR-29, FR-30, FR-32, FR-57 | C/D | FX-A/B; FX-J | — | Planned — T29 |
| AC-23 | Offer/price changes after approval | FR-10, FR-48 | D/C | FX-E | — | Planned — T66/T68/T55 |
| AC-24 | Best task needs an unsupported connector | FR-15, FR-37, FR-46, FR-49, FR-53 | D/C | FX-A/B | — | Planned — T37/T45/T49 |
| AC-25 | Unknown outcomes, zero denominator, bad data | FR-38, FR-39 | D/A | FX-F | — | Planned — T72/T75 |
| AC-26 | **Retired** | — | — | — | — | **Retired** (identifier reserved) |
| AC-27 | Contradictory or malicious public source | FR-03, FR-09, FR-24, FR-26 | D/A | FX-G | — | Planned — T28/T32/T44/T53 |
| AC-28 | Timeout, revocation, cancel race, overdue | FR-35, FR-36 | C | FX-J; FX-E | W1-T03 revocation → `reconnect_needed`; no-resend harness; live timeout/race pending | Partial — T39/T43 |
| AC-29 | Mobile mixed-script review and approval | FR-01, FR-12, FR-43, FR-44 | B | FX-H | — | Planned — T31/T54/T73 |
| AC-30 | Ordinary owner connects and publishes via Composio | FR-33 | C | FX-J; FX-D | W1-T03 test Page only; authorizer holds a developer role on another Meta app (F13). Not production ordinary-owner evidence | Partial — T19/T63 |
| AC-31 | Email verification link | FR-01, FR-50 | A/B | FX-A/B | — | Planned — T09 |
| AC-32 | Google identity | FR-01, FR-50 | A/B | FX-A/B | — | Planned — T70 |
| AC-33 | Optional offering pricing | FR-06 | A/B | FX-A/B | — | Planned — T26 |
| AC-34 | Completion and return routing | FR-02, FR-05, FR-56 | B | FX-A/B | — | Planned — T26/T51 |
| AC-35 | Choice-first `ClarificationCard` | FR-18 | B/D | FX-A/B | — | Planned — T10/T40 |
| AC-36 | Wizard persistence and `AI Prefill` | FR-51 | B/D | FX-A/B | — | Planned — T30/T34 |
| AC-37 | Inline `Ask Director` in Discovery | FR-18, FR-52 | D/B | FX-A/B | — | Planned — T79 |
| AC-38 | Knowledge reuse | FR-08, FR-11, FR-42, FR-51 | D/A | FX-A/B | — | Planned — T34/T84 |
| AC-39 | Execute step | FR-46, FR-53 | D/B | FX-E | — | Planned — T45 |
| AC-40 | Skip and Revisit | FR-46, FR-53 | D/B | FX-E | — | Planned — T49 |
| AC-41 | Task capacity across conversations | FR-20, FR-53 | D/A | FX-D | — | Planned — T22/T40/T45/T57 |
| AC-42 | Conversation Canvas switching | FR-22 | D/B | FX-E | — | Planned — T33/T80 |
| AC-43 | Recoverable retry UX | FR-23 | D/B | FX-E | — | Planned — T22/T33/T51/T57 |
| AC-44 | Terminal failure | FR-23 | D/B | FX-E | — | Planned — T22/T33/T57 |
| AC-45 | Strategic revision | FR-16, FR-40, FR-54 | D/B | FX-A/B | — | Planned — T37/T41/T88 |
| AC-46 | One active Roadmap | FR-16, FR-54 | D/B | FX-E | — | Planned — T37/T41/T88 |
| AC-47 | Document lineage | FR-41, FR-57 | C/D | FX-A/B | — | Planned — T20/T29/T52 |
| AC-48 | Manual New Post | FR-55, FR-57 | C/B | FX-J | — | Planned — T27/T31 |
| AC-49 | Unscheduled drafts | FR-55, FR-57 | C/B | FX-J | — | Planned — T27/T31 |
| AC-50 | Calendar views | FR-43, FR-55 | B/C | FX-H | — | Planned — T27/T55/T78 |
| AC-51 | Bulk approval | FR-34, FR-55 | C/B | FX-E | — | Planned — T31/T82 |
| AC-52 | Rescheduling | FR-34, FR-35, FR-44, FR-55 | C/B | FX-J; FX-H | — | Planned — T31/T55 |
| AC-53 | Historical publication | FR-36, FR-55 | C | FX-J | — | Planned — T39/T43 |
| AC-54 | Connection recovery | FR-33, FR-35, FR-55, FR-56 | C | FX-J; FX-E | — | Planned — T19/T43/T55 |
| AC-55 | Contextual notifications | FR-56 | B/C | FX-A/B | — | Planned — T51 |
| AC-56 | Removed route absence | FR-02, FR-58 | B | FX-I | — | Planned — T02/T59 |
| AC-57 | Step model absence checks | FR-16, FR-58 | B/D | FX-I | — | Planned — T37/T59 |
| AC-58 | Deferred Meta Ads | FR-37 | C | FX-I | — | Planned — T59 |

## 5. Week-1 evidence index

| Source | Build / state | Verified | Not verified | Rows touched |
|---|---|---|---|---|
| **T01 (KAN-8)** | Local API/AI worktrees; no staging deployment | Seven roles start; HTTP readiness 200; API 68 tests; AI 59 unit + 2 integration; local stores healthy | Staging (AC6); repository required-check settings; full e2e suite green locally | FR-01, NFR-05, NFR-08, AC-17 |
| **T03 (KAN-10)** | Composio 0.35.1; toolkit `20261207_00`; test Page “Love Link” | Managed OAuth; Page list; text/link and single-image publish; read-back; no-resend harness; revocation → `reconnect_needed`; secrets scrubbed | Product connection code; scheduled dispatch; rate limits; KMS build; production ordinary-owner access | FR-31, FR-33, FR-34, FR-36, NFR-03, AC-12, AC-28, AC-30 |
| **T04 (KAN-11)** | 11-provider benchmark; no product build | Exa lite/auto 434/526 ms at $0.004/$0.007; Brave news 547–950 ms at $0.005; Exa deep 5.7–9.6 s at $0.012; Exa contents 452 ms at $0.001/page; Firecrawl 19.1 s; selected stack; Scrapling deferred | End-to-end Task cost/latency; Quick Search synthesis; extraction page counts; Scrapling smoke test | FR-24, FR-28, NFR-06, AC-08 |
| **T07 (this task)** | Documentation only | Rubric, severity, held-out rule and ceilings frozen | No human scoring, calibration, held-out run or ceiling measurement | FR-27, FR-32, AC-09 |

## 6. PRD §10.2 gate summary (2026-12-11)

| Gate | Status | Basis |
|---|---|---|
| ≥80% of held-out cases pass without major correction, overall and per language | **Not measurable** | No held-out run; the held-out register is empty until T23; two sealed T07 contrast seeds are not gate-eligible; T23/T71/T93 pending. |
| Zero Critical truth/control violations in the finite suite | **Not measurable** | No product suite has run. The severity scale is frozen; no Critical product defect has been adjudicated. |
| No unresolved Critical/High security or recovery defect | **Not measurable** | Week-1 control risks are open with mitigations specified; T53/T55/T59 must verify. |
| Grounded claims (no fabricated evidence) | **Not measurable** | Rubric and grounding gate frozen; T44/T56 must run the audit. |
| Usable Arabic and English mobile journeys | **Not measurable** | T02/T10/T54 not complete; no mobile evidence. |
| Production ordinary-owner Composio access | **Partial** | Test-Page spike only; T19/T63 required. |
| Measured declared-load and resource limits | **Not measurable** | Provider measurements exist; no end-to-end declared-load run; T58 required. |

**Release statement:** the ledger is structurally complete (123 active rows) and evidence-honest. It is **not** a release certification. No gate is passed.

## 7. Maintenance

- Every task that completes a requirement updates its row with the build, fixture, evidence link and status before the task is closed.
- A task that changes behavior invalidates affected prior evidence; mark the row `Partial` or `Planned` until rerun.
- T59 audits every row; T58 fills the measured limits; T98 certifies the final candidate.
- A missing row, a row with no evidence, or a row that cites a mock as real is a release gap. It is recorded in the [Defect Register](Defect%20Register.md), not hidden by a percentage.
