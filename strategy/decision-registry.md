# Decision Registry

> A chronological record of the product and architecture decisions made during discovery and engineering baselining, with the rationale behind each.
>
> **Authority Precedence:** Current functional requirements and technical contracts are governed by **[core/prd.md](../core/prd.md)** (PRD v2.0) and the canonical specifications in `core/`. Every entry below is aligned with PRD v2.0; superseded earlier decisions are listed in §12 so their history stays visible.

---

## 1. Vision & Scope

| # | Decision | Rationale |
|---|---|---|
| D-01 | Build a focused **AI Marketing Director**, not a generic multi-employee platform | A single vertical can reach real depth, high strategic value, and demonstrable quality within the timeline. |
| D-02 | Foundational concepts stay **domain-neutral** (Employee/Director, Capability, Workflow, Integration, Task Record) | Keeps future expansion addable without redesign while shipping only the Marketing Director now. |
| D-03 | Prove extensibility by a **paper design exercise at architecture freeze** | Validates the seam without building admin/marketplace machinery or a second employee. |
| D-04 | **Phased Release Contract:** the 16-week commitment is **Phase 2 (First Production-Ready Release)** | Binds delivery to the PRD §3 capabilities: email-link and Google auth, confirmed website/manual intake (with JSON-LD + selective auto-approval), Brain Graph/List, independent Director Chat with conversation-local `AgentCanvas`, adaptive Roadmap Discovery with `AI Prefill` & inline `Ask Director`, complete actionable steps, research, document Deliverables, first-class Posts in Scheduling, real Facebook Page publishing via Composio, notifications, Settings (Arabic & English) and requested CSV/.xlsx analysis via `marketing-analyst`. Phase 3 (social link import, Instagram/X, connected analytics), Phase 4+ (AI image generation, billing) and Phase 5 (Meta Ads Management) consume no Phase 2 capacity. |
| D-05 | Team of **4 people over 16 weeks** using AI-assisted engineering (3×–5× compression; 64 person-weeks across assignees `A, B, C, D`) | Harmonizes with `planning/11-execution-contract.md` (1,950h manual baseline → 390–650h developer hours + DoD/review allowances within 1,280h planning capacity across 4 workstream owners) (PRD §13.1). |

## 2. Market & Positioning

| # | Decision | Rationale |
|---|---|---|
| D-06 | Primary launch cohort: **Arabic-first owner-operated service businesses** selling through inquiries, consultations or bookings; experienced marketers are secondary users | A coherent inquiry-to-customer workflow; a product hypothesis, not a validated market-size conclusion (PRD §2.1). |
| D-07 | Full **RTL** Arabic and English UI; native conversation and content generation in **Arabic and English only** | Simplifies UI, conversation, and generated content to clear Arabic / English selection without splitting Gulf, Egyptian, and MSA dialect registers; preserves full RTL/LTR bidirectional support. |
| D-08 | **Continuous empirical evaluation over ~24 authored cases and all active acceptance scenarios (AC-01–25, AC-27–58); paid pilots are commercial learning, not graduation prerequisites** | Production readiness requires objective evaluation and functional acceptance gates; commercial validation is tracked separately (PRD §§10, 12.2). |
| D-09 | Customer discovery **paired with continuous evaluation** | Real owner sessions generate usability evidence while held-out test suites ensure robustness. |
| D-10 | Position as an Arabic-first **Marketing Director that diagnoses before it executes**, with **provenance-backed work and honest handoffs** | Owners need a defensible next action, not more content volume. Supported work is executed; unsupported external work gets owner-ready instructions and is never represented as done by BusMora (FR-14, FR-49). |
| D-10b | Design human review for **fast operational confidence** (Post Batch Review, Brain proposals, Roadmap revision approval) | Removes the "babysitting burden" while keeping every consequential action explicitly approved. |

## 3. Product Surface

| # | Decision | Rationale |
|---|---|---|
| D-11 | Responsibility areas: Diagnosis/Roadmap, Research, Content/Campaigns, Governed Publishing, Requested Analysis | Complete marketing-director surface without a recurring performance-review workflow (FR-58). |
| D-12 | Output types: versioned **document Deliverables** (research, strategy, analysis, briefs), the **Roadmap** (complete step plan), and Publishing-owned **Posts** | Documents and Posts have separate owners and homes (Deliverables vs. Scheduling); a Post never needs a document origin (FR-41, FR-57). |
| D-13 | **Phase 2 Publishing Channel: Facebook Pages only (text/link and single owner-supplied image via Composio)** | Bounded social scope ensures dependable delivery, reconciliation and read-back verification via Composio; single-image support is verified in the Week-1 publishing spike. Instagram Business and X are deferred to Phase 3 (P3-02). |
| D-14 | **Text-First Campaigns, Visual Briefs & Owner Media in Phase 2; Native AI Image Generation in Phase 4+** | Removes image-generation cost uncertainty and provider churn from the 16-week timeline while delivering immediate copy value. |
| D-15 | **Choice-first** structured forms (`ClarificationCard` with 3–4 quick choices + free text / Custom + "Not sure" / Unknown / Skip / N/A) | Efficient step-by-step gap filling inside chat without blocking useful work when details are unknown (FR-18, D-72). |
| D-16 | **Explicit Post state machine** with exact-version approval, holds, uncertain-outcome reconciliation and read-back verification | Safe automation with verifiable outcomes; no blind retry (FR-34–36). |
| D-17 | **React Flow for `BrainGraph`**; **structured `AgentCanvas` side panel** (stages, thinking, sources, drafts) plus accessible event list in Employee Chat | Keeps React Flow for exploring Business Brain relationships while making the conversation-local Task Canvas clean, scannable, and free of nested graph clutter (FR-22). |
| D-18 | **Website crawl (`JSON-LD` + `ai-crawl`) or manual intake into one editable draft with selective auto-approval (`confidence >= 0.8`); Social Profile Import disabled as Coming Soon** | High-confidence AI-extracted claims (`confidence >= 0.8`) are auto-approved additively into Brain (never overwriting owner edits), while heuristic or low-confidence (`< 0.8`) claims remain `candidate` proposals for owner review. Social Profile Link intake is Phase 3 (FR-03–07, P3-01). |
| D-19 | Append-only **audit log** with provenance, conflict, freshness, retirement and deletion handling | Governance and trust in the knowledge lifecycle, under the documented retention policy (FR-13, NFR-09). |

## 4. Business Brain

| # | Decision | Rationale |
|---|---|---|
| D-20 | **PostgreSQL relational concept graph** (`brain_nodes` / `brain_edges`) + **Qdrant** vectors | One source of truth, no separate graph database to operate. |
| D-21 | **Nine canonical entity types**: Company Profile, Offering, Audience, Brand Rule, Positioning, Strategic Goal, Channel, Competitor, Company Fact | Bounded, meaningful categories for grounding. |
| D-22 | **Hybrid Brain Retrieval:** full structured approved Brain read directly from PostgreSQL by default (up to ~150–200 facts + 100% of `Brand / Procedural Rules`); **Qdrant** semantic search (+ 1–2 hop expansion) only at scale | Ensures no facts or Procedural Rules are dropped on typical SMB workspaces while preserving scalable vector+graph retrieval for larger workspaces/documents; deleted/pending/rejected/superseded data never enters context. |
| D-23 | A **document-only control route** (internal evaluation route only) | Enables the blind Brain value comparison in `evaluation.md` strictly as an internal evaluation route. |
| D-24 | **Epistemic separation & selective auto-approval in Brain updates** | Confirmed intake, explicit owner edits, and additive high-confidence crawl extractions (`confidence >= 0.8`, never overwriting owner edits) are active context; AI-proposed durable facts, interpretations, preferences, and low-confidence (`< 0.8`) crawl extractions enter Pending Brain Updates as `candidate` items for individual approval (FR-09, FR-10). |
| D-25 | Brain hypothesis: **fewer clarification turns and factual/brand corrections** vs. the document-only control | Falsifiable measure of the core value claim; the target value is frozen with the evaluation rubric (PRD §10.2). |

## 5. Architecture

| # | Decision | Rationale |
|---|---|---|
| D-26 | **Four deployables** (`busmora-web`, `busmora-api`, `busmora-workers`, `busmora-ai`) running several process roles from **three code repositories** (`busmora-web`, `busmora-api`, `busmora-ai`), with `busmora-docs` as the fourth repository; workers are built from `busmora-ai` | Clean separation of user-facing API, worker scheduling, and AI workloads with clear repository ownership. |
| D-27 | **Temporal Cloud** for durable workflows | Managed reliability for long-running, human-in-the-loop tasks and month-long scheduled Posts. |
| D-28 | **Worldwide processing, no pinned region** (2026-12-13; replaces the provisional single Frankfurt region) | Managed hosting (Temporal Cloud, Langfuse Cloud) lacks MENA regions; initial owners do not require in-country, EU or Frankfurt residency; P1-E01-T08 found Frankfurt/EU pinning narrows the LLM shortlist and adds cost. DPA, no-training and retention controls still apply (ADR-016). |
| D-29 | **Custom Argon2id auth** with JWT access tokens and Redis refresh rotation; **Google OIDC** added on the same session architecture | Full control over tenancy and session security (FR-50). |
| D-30 | **Cloud KMS envelope encryption** for OAuth credentials | Protects credentials at rest and in use. |
| D-31 | **LiteLLM** gateway centralized in platform with an **Arabic/English bake-off** and cost ceilings (**no BYO AI Keys**) | Provider flexibility with quality and cost control; client-supplied AI keys (`BYO AI Keys`) are explicitly forbidden in UI and API. |
| D-32 | **Scrapling retrieval adapter** retained **exclusively for website crawling (`ai-crawl`)**, never for social publishing; public search/discovery provider chosen by an early evidence-backed spike | Tailored extraction for accessible websites without promising private access or relying on brittle browser automation for social publishing (FR-24, OD-22). |
| D-33 | **Langfuse** exclusively for AI traces, token usage, latency, and errors (**no `admin_traces` in PostgreSQL**) plus **suitable human reviewers** (two, tie-break by a third) | Centralizes AI observability in Langfuse without duplicating trace tables in Postgres, paired with independent Arabic/English human quality scoring. |
| D-34 | **SSE with Last-Event-ID replay** (via Redis Streams) for the canvas | Simple, reconnectable streaming without client state in the AI service. |

## 6. Monetization

| # | Decision | Rationale |
|---|---|---|
| D-35 | **No in-product billing in Phase 2; per-workspace usage & cost metering from day one; optional feature-flagged Closed Beta promo & heavy-task quota** | Billing is Phase 4+ with no provider or price selected; Stripe does not serve Egypt/KSA merchants directly; optional Closed Beta gating is governed by D-73 behind a Feature Flag (ADR-017, P4-02). |
| D-36 | Tiers **re-derived from real API and compute costs** | Prevents high-volume operations from running a tier underwater. |

## 7. Evaluation

| # | Decision | Rationale |
|---|---|---|
| D-37 | Evaluation is **human-conducted** over a ~24-case scenario set with frozen rubrics | Repeatable, evidence-based quality assessment across held-out contrast pairs. |
| D-38 | Brain value measured by **blind treatment-vs-control** comparison | Isolates the contribution of grounding. |

## 8. Defensibility & Advanced Agent Architecture

| # | Decision | Rationale |
|---|---|---|
| D-43 | **Dual-Memory Partitioning (Semantic vs. Procedural Memory)** in Business Brain | Separates business facts (Semantic) from owner-approved working rules such as dialect and style (Procedural). |
| D-44 | **Agent Hierarchy (`Orchestrator -> Director -> Specialists`) & Active `marketing-analyst`** | Formalizes `Orchestrator -> Director -> Specialists` (`research`, `content`, and active `marketing-analyst` for requested CSV/`.xlsx` analysis) with strict `ROLE_TOOL_ALLOWLIST` per role (FR-20–21, FR-38–40). |
| D-45 | **Customer-language extraction from accessible public sources** | Preserves original wording, source and date for buyer vernacular; public comments are sampled observations, not survey results (FR-25). |
| D-46 | **Anti-Goodhart Governance via explicit approvals** | Prevents optimizing misleading proxy metrics; completion, publication and commercial impact stay distinct. |
| D-47 | **Platform-Centred Backend (NestJS as Sole Writer)** | `busmora-api` owns all domain state and migrations; Python services are stateless compute behind Temporal (ADR-003). |
| D-48 | **Internal HTTP for Quick Replies and Brain Retrieval (Amendment A1)** | Two synchronous internal endpoints (quick reply ≤ 3s and Brain search) bypass Temporal latency while keeping data ownership in api (ADR-004). |
| D-49 | **Deterministic Publishing Without LLM After Approval** | Agents only draft; publishing is deterministic execution via Composio tools in `workers-publish` held by Temporal `PostReleaseWorkflow` until the exact dispatch minute (ADR-005). |
| D-50 | **Approval Lifecycle Bound to Post Versions & Execution Details** | Approval binds to an immutable `PostVersion`, destination, `ScheduledTime` and authorization generation; any critical change creates a new version and needs fresh approval (ADR-006, FR-34). |
| D-51 | **Four Repositories (`busmora-web`, `busmora-api`, `busmora-ai`, `busmora-docs`), updated by the project owner on 2026-11-15** | Separates web, NestJS and Python ownership while retaining documentation independently. Workers live in `busmora-ai`; versioned OpenAPI and activity contracts cross repository boundaries (ADR-002). |
| D-52 | **Single Migration Toolchain (Drizzle ORM)** | `busmora-api` manages all PostgreSQL tables; Python reads eligible context via read-only views with RLS (ADR-008). |
| D-53 | **Client-Rendered Application (FE-1) Prepared for Workspace Event Shell (FE-3)** | Next.js App Router for routing/layout only; data via React Query and feature modules with public `index.ts` interfaces (ADR-009). |
| D-54 | **Composio Managed OAuth (`FACEBOOK_*` tools) Exclusively for Facebook Publishing & AC-30 Production Gate** | All Facebook Page connection and publishing use Composio Managed OAuth (`FACEBOOK_GET_USER_PAGES`, `FACEBOOK_CREATE_POST`, single-image support verified in Week 1); Temporal `PostReleaseWorkflow` holds scheduled Posts inside BusMora until the exact dispatch minute. Eliminates direct Meta App Review / Tester Mode gates and eliminates Scrapling/Playwright browser-session publishing (ADR-018, AC-30). |

## 9. Core Contracts (introduced in v1.1, retained in v2.0)

| # | Decision | Rationale |
|---|---|---|
| D-55 | **Fixed Per-Task LLM/Tool/Time Ceilings with Graceful `partial` Stop (`awaiting_budget_approval` Retired)** | Enforces fixed per-task LLM, tool-call, and time ceilings deterministically outside the model; exhausted ceilings stop gracefully and return clear `partial` results without pausing for owner budget-extension approval (`awaiting_budget_approval` retired; `FR-27` / `AC-09` repurposed to fixed ceilings & graceful `partial` stop). |
| D-56 | **Requested one-off CSV + Excel `.xlsx` analysis (FR-38–40)** | Only on an explicit Chat request; template mapping preview, deterministic calculation in application code, one-off analytical document; no recurring capture, dashboard or automatic plan revision. |
| D-57 | **Context Staleness & Freshness Holds (FR-48)** | Material changes to core business facts version the context, flag dependent work, and hold only conflicting scheduled Posts until owner resolution. |
| D-58 | **Honest Capability & Unsupported Handoff Contract (FR-49)** | Unsupported external actions generate ready-to-use artifacts, instructions, and completion checklists; owner-reported completion stays labelled. |
| D-59 | **Five diagnostic lenses as guidance (FR-14)** | Offer/audience, destination, conversion, acquisition and existing-customer opportunities, constrained by capacity/fulfillment; useful guidance, not a numeric score or mandatory worksheet. |
| D-60 | **~24-Case Evaluation Suite & PRD §10.2 release gates** | Held-out contrast pairs; ≥80% pass without major correction overall and per language (Arabic, English); zero critical truthfulness/control violations; active acceptance scenarios pass; ten-minute first-value usability target. |

## 10. PRD v2.0 Redesign Decisions

| # | Decision | Rationale |
|---|---|---|
| D-61 | **Email-link verification + Google OIDC** (code flow, state, PKCE S256, nonce); identity is issuer + subject; never merge on matching email | Secure low-friction signup without account takeover (FR-50, ADR-012). |
| D-62 | **Minimal essential intake with `JSON-LD` + selective auto-approval (`confidence >= 0.8`)** | Essential fields only (name, description, offerings, country/service area, conversion route state, optional pricing); high-confidence crawl extractions (`>= 0.8`) auto-approve additively without overwriting owner edits while lower-confidence items stay candidates (FR-06, D-18, ADR-021). |
| D-63 | **Independent Chat and Roadmap** after setup; normal login opens `/employee`, no last-route restoration | Chat never requires a Roadmap; owners choose their path (FR-02, FR-05, FR-17). |
| D-64 | **Saved adaptive Discovery with inline `Ask Director` (replacing `Research this` / `question_research_links`)** | Discovery persists drafts/answers and provides inline `Ask Director` equipped with approved Brain context and lightweight web search tools without spawning subagents or leaving the Discovery flow (FR-51–52). |
| D-65 | **One active complete step Roadmap** with immutable versions, drafts, archived history and approved revision diffs | Real dependencies block execution; Skip/Revisit and owner-reported completion are distinct from verified completion (FR-16, FR-53–54, ADR-022). |
| D-66 | **Two running Tasks per Workspace** with atomic, FIFO admission | Bounded cost/concurrency across conversations, with truthful waiting state (FR-53, AC-41). |
| D-67 | **Posts are Publishing-owned and live in Scheduling** (Month/Week/List/Unscheduled, manual New Post, undated drafts) | One authoritative copy; no document-to-Post auto-creation (FR-55, FR-57, ADR-023). |
| D-68 | **Conversation-local Canvas; recoverable retries stay Processing** | Truthful comprehension without retry noise; terminal failure surfaced honestly (FR-22–23, ADR-024). |
| D-69 | **Retire Today Dashboard, Outcomes & Reviews and Now/Next/Later** with no replacement | Removes recurring review work from the release; FR-47 and AC-26 reserved as retired (FR-58). |
| D-70 | **Phase 5 Meta Ads Management (`/ads`) as future vision only** | No current Ads connector, tool or spend permission in Phase 2 (P5-01, AC-58). |

## 10b. Finalized Architectural & Product Alignments (D-71 to D-74)

| # | Decision | Rationale |
|---|---|---|
| D-71 | **Modular `SKILL.md` Progressive Loading (`read_skill`) & `ROLE_TOOL_ALLOWLIST`** | Specialist and Director capabilities load modular `SKILL.md` instructions progressively on demand via `read_skill` with strict `ROLE_TOOL_ALLOWLIST` per role (`Orchestrator`, `Director`, `research`, `content`, `marketing-analyst`). Skill count/curation is left flexible for the AI/Agent owner and is never hardcoded in specs. |
| D-72 | **Interactive `ClarificationCard` & Discovery `AI Prefill`** | Employee Chat renders step-by-step interactive `ClarificationCard` prompts (quick choices + free text + "Not sure", D-15); Roadmap Discovery includes an `AI Prefill` button that pre-fills answers from Business Brain for owner review. |
| D-73 | **Feature-Flagged Closed Beta Access Layer (Promo + Phone + Heavy Quota)** | Optional Feature-Flagged access layer supporting single-use promo codes (`BUSM-XXXX-XXXX`), E.164 phone capture, and configurable heavy-task quotas (`heavy_task_runs`) for Closed Beta launches while strictly preserving `D-61` email-link verification, Google OIDC, and non-merging account identity rules. |
| D-74 | **Guarded `Admin Web UI` (`/admin/*`) Replacing Operational CLI** | Removes CLI-only administration (`main.cli.ts` / `BTD-ADR-16`) completely and provides guarded `/admin/*` web routes (strict Admin RBAC + Feature Flags) for managing Beta Promos, QR cards, CSV export, heavy quota overrides, and operator support actions; AI traces remain exclusively in Langfuse (D-33). |

## 11. Deferred Provider Selections

| # | Item | Default | Decision Point |
|---|---|---|---|
| D-39 | Embedding model | OpenAI `text-embedding-3-small`-class | Week 1–2 bake-off |
| D-40 | Image generation model (Phase 4+) | Hosted text-to-image | Phase 4 planning |
| D-41 | Object storage provider | S3-compatible (R2 / MinIO) | Week 1–2 |
| D-42 | Rotating proxy vendor | Managed residential proxy provider | After the research provider spike (OD-22) |

## 12. Superseded Decisions (history)

| Earlier decision | Superseded by |
|---|---|
| One release with full scope; 5 students over 24 weeks (~2,400h) | D-04, D-05 (phased Phase 2 contract, 4 people over 16 weeks) |
| Paid pilot with 1–3 businesses as a goal | D-08 (paid pilots are commercial learning only) |
| Facebook + Instagram + X publishing; brand-template image composites | D-13, D-14 |
| 4 content registers (Egyptian, Gulf-oriented, MSA, English) | D-07 (Arabic and English only) |
| Meta Graph API Tester Mode / App Review (AC-30) and Scrapling/Playwright browser-session publishing | D-54 (Composio Managed OAuth exclusively; Temporal holds scheduled Posts until dispatch minute) |
| React Flow graph inside Employee Chat Canvas | D-17 (React Flow for `BrainGraph` only; structured `AgentCanvas` side panel in Chat) |
| 10-page onboarding crawl requiring full manual confirmation of every item without auto-approval | D-18, D-24, D-62 (`JSON-LD` + selective auto-approval `confidence >= 0.8` additive only) |
| Pure Qdrant vector+hop retrieval for all Brain reads | D-22 (Hybrid Brain Retrieval: full PostgreSQL read by default + Qdrant at scale) |
| `awaiting_budget_approval` pause & owner budget-extension flow (FR-27 / AC-09) | D-55 (fixed per-task ceilings with graceful `partial` stop) |
| `Research this` conversation-hop, `question_research_links`, and `Use in Roadmap` (FR-52 / AC-37) | D-64 (inline `Ask Director` in Discovery with Brain + lightweight web search, no subagents) |
| CLI-only operator interface (`main.cli.ts` / `BTD-ADR-16`) | D-74 (guarded `Admin Web UI` at `/admin/*`) |
| Performance CSV diagnosis; v1.1 manual aggregate outcome capture (FR-47) | D-56, D-69 |
| v1.1 Now/Next/Later roadmap and Today Dashboard | D-65, D-69 |

---
