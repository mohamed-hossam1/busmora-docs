# MVP Definition

## AI Marketing Director — Phase 2 Release Contract (16-Week Scope)

> **Version:** 3.0 (PRD v2.0 alignment) · **Date:** 30 October 2026
> **Status:** Supporting strategy document.
> **Authority:** Product requirements, release gates and technical contracts are governed by **[PRD v2.0 (`core/prd.md`)](../core/prd.md)** and the canonical specifications in `core/`. This file summarizes them for planning; where it differs, the PRD wins.

---

## 1. Release Strategy & Phasing

BusMora is an **AI Marketing Director** for Arabic-first business owners. After a short confirmed setup, the owner chooses between direct Chat and a guided Roadmap. The Director diagnoses the likely constraint, prepares useful work, and executes supported actions only with explicit approval.

The binding commitment for the **16-week project** is **Phase 2 (First Production-Ready Release)**, delivered by **four engineers** (`A, B, C, D`) using AI-assisted engineering with 3×–5× compression (`planning/11-execution-contract.md`, PRD §13.1).

```
Phase 1: Foundation (isolation, task/deliverable persistence, knowledge and approval states,
                     events/audit, integration and background-work foundations, evaluation/observability)
   ↓
Phase 2: First Production-Ready Release (the 16-week release contract)
   ├── Email-link verification + Google sign-in (FR-01, FR-50) + optional feature-flagged Closed Beta promo/quota layer (D-73)
   ├── Website (JSON-LD + ai-crawl, selective >= 0.8 auto-approval) or manual intake into one form (FR-03–07)
   ├── Business Brain Graph (React Flow) + accessible List, Pending Brain Updates, Hybrid retrieval (D-22), owner data controls (FR-08–13)
   ├── Independent Director Chat + Orchestrator -> Director -> Specialists (SKILL.md/read_skill) + ClarificationCard + structured AgentCanvas (FR-17–23)
   ├── Saved Roadmap Discovery with AI Prefill & inline Ask Director → complete actionable step plan, Skip/Revisit, approved revisions (FR-14–16, FR-45–46, FR-51–54)
   ├── Dynamic multi-source research with fixed per-task LLM/tool/time ceilings returning graceful partial results (FR-24–28, D-55)
   ├── Text-first campaigns, visual briefs and owner media in Arabic and English (FR-29–32, D-07)
   ├── Document Deliverables (FR-41) + Posts in Scheduling: Month/Week/List/Unscheduled (FR-55, FR-57)
   ├── Governed Facebook Page publishing via Composio Managed OAuth with exact-version approval, Temporal hold until dispatch minute, and recovery (FR-33–36, D-54)
   ├── Requested one-off CSV / .xlsx analysis via active marketing-analyst (FR-38–40)
   ├── Context freshness holds (FR-48) + honest handoffs (FR-49)
   └── Settings, notifications (deep links + markAllReadBefore), full Arabic (RTL) / English (LTR) UI, guarded Admin Web UI (/admin/*) (FR-43–44, FR-56, D-74)
   ↓
Phase 3: Product Expansion
   ├── Social Profile Link intake (P3-01 — visibly "Coming Soon" in Phase 2)
   ├── Instagram Business & X publishing (P3-02)
   └── Connected platform analytics (P3-03)
   ↓
Phase 4+: Creation & Commercial Expansion
   ├── Native AI image generation (P4-01)
   └── Subscriptions, payments and quota administration (P4-02)
   ↓
Phase 5: Meta Ads Management (P5-01 — future vision only, no current tools or spend authority)
```

Retired and not replaced: Today Dashboard, Outcomes & Reviews, the Now/Next/Later roadmap model, and recurring performance reviews (FR-47 and AC-26 are retired, FR-58).

---

## 2. What the Owner Can Do (Phase 2 Experience)

1. **Sign up:** register with email/password and verify a single-use link, or use Google (plus optional feature-flagged Closed Beta promo code and phone capture when enabled). Registration asks for no business details.
2. **Confirm essential context:** choose Import from Website (`JSON-LD` + `ai-crawl`) or Manual Setup (Social Import shows **Coming Soon**). Both use the same essential schema. High-confidence AI-extracted claims (`confidence >= 0.8`) auto-approve additively into Brain (never overwriting owner edits) while heuristic/low-confidence (`< 0.8`) claims enter Pending Brain Updates for owner review.
3. **Choose a path:** after confirmation, **Chat with Marketing Director** or **Create My Roadmap**. Later logins open Chat at `/employee`.
4. **Chat directly:** ask, discuss or launch supported work without any Roadmap. Clarifications use step-by-step interactive `ClarificationCard` prompts with quick choices, free text, and "Not sure".
5. **Build a Roadmap:** a saved, adaptive Discovery starts with the goal, offers **`AI Prefill`** from Brain, and provides inline **`Ask Director`** (with approved Brain context + lightweight web search, without spawning subagents or leaving Discovery). Generation produces a complete step plan that the owner approves.
6. **Execute, skip, revisit, revise:** run eligible steps with the Director (at most two running Tasks per Workspace with atomic FIFO queue), mark owner-executed steps as **Owner-reported Done**, Skip or Revisit steps, and approve or reject revision diffs.
7. **Watch real work:** the structured `AgentCanvas` side panel (stages, thinking, sources, drafts + accessible event list) shows the selected conversation's actual Task; recoverable retries stay "Processing", terminal failures are shown honestly.
8. **Research within fixed ceilings:** research explores accessible public sources within fixed per-task LLM/tool/time ceilings enforced outside the model; exhausting a ceiling stops gracefully and returns a clear `partial` result.
9. **Create documents and Posts:** research and strategy outputs are versioned documents in Deliverables; social copy becomes Posts in Scheduling, including manual and undated drafts.
10. **Publish safely to Facebook:** approve exact versions individually or in bulk; dispatch rechecks authority, uncertain outcomes are reconciled, never blindly resent.
11. **Handle context changes:** editing a price or offer flags only dependent work and holds affected scheduled Posts until the owner resolves them.
12. **Analyze on request:** attach a CSV or `.xlsx` to an explicit Chat request for a one-off analysis with deterministic calculations; no monitoring cadence or automatic roadmap change.

---

## 3. Component Matrix

| Component | Phase 2 Release Behavior | Boundary |
|---|---|---|
| **SaaS Foundation** | Single-owner workspaces, Argon2id + Google OIDC, JWT + Redis refresh rotation, tenant isolation, 4 deployables (`web`, `api`, `workers`, `ai`). | Team roles, invites and enterprise hierarchies excluded. |
| **Intake & Onboarding** | Bounded website crawl (`JSON-LD` + `ai-crawl`, provisional ≤ 10 relevant pages) or manual entry; high-confidence extractions (`>= 0.8`) auto-approve additively; lower-confidence items enter candidate review. | Social profile import is Phase 3 (P3-01). No strategy questions in onboarding. |
| **Business Brain** | Hybrid retrieval (full structured approved PostgreSQL read by default; Qdrant + 1–2 hop expansion at scale); React Flow `BrainGraph` plus accessible list (mobile default); Procedural Rules; export and async deep delete with suppression. | Ontology designer and unrestricted graph workspace excluded. |
| **Director & Diagnosis** | `Orchestrator -> Director -> Specialists` (`research`, `content`, active `marketing-analyst`) with `SKILL.md`/`read_skill` and `ROLE_TOOL_ALLOWLIST`; five diagnostic lenses as guidance. | Health scores, multiplicative priority indexes and mandatory worksheets excluded. |
| **Roadmap** | Saved adaptive Discovery with `AI Prefill` & inline `Ask Director`; complete step plan with real dependencies; one active plan with versions/drafts/history; Skip/Revisit, owner attestation, approved revisions. | No Now/Next/Later columns, planning-column limits or periodic review dates. |
| **Chat & Orchestration** | Fast Router, `Orchestrator -> Director -> Specialists`, `ClarificationCard`, structured `AgentCanvas` side panel, durable Temporal Tasks with two-slot FIFO admission and fixed ceilings returning `partial`. | Tool invention, recursive spawning, `awaiting_budget_approval`, and simulated progress prohibited. |
| **Research Engine** | Dynamic multi-source research across accessible websites, reviews and community material, inspectable grounding, fixed per-task LLM/tool/time ceilings (FR-27). | Private/authenticated harvesting and comprehensive ad-library coverage excluded. |
| **Content** | Text in Arabic and English only (D-07), visual briefs, owner-supplied single media. | Native image generation is Phase 4+. No 4-dialect register split. |
| **Deliverables** | Versioned non-Post documents with lineage, search/filter, text/Markdown/CSV export. | No PDF/Word design suite. |
| **Scheduling & Publishing** | Posts in Month/Week/List/Unscheduled; manual New Post; drag-and-drop rescheduling; `ReviewSession` bound to `postVersionId`; Temporal holds until exact dispatch minute; real Facebook Page publishing via Composio Managed OAuth (AC-30). | Instagram Business and X are Phase 3. Video, reels, stories and carousels excluded. |
| **Requested Analysis** | CSV / `.xlsx` via active `marketing-analyst` with documented templates, mapping preview, deterministic metrics, one-off document. | No recurring capture, dashboard, connected analytics or attribution engine. |
| **Settings, Notifications & Admin** | Providers, region (country, currency, IANA zone), Arabic/English language choices, connections; contextual notifications with deep links + `markAllReadBefore`; guarded Admin Web UI (`/admin/*`). | No transient retry notifications; no operational CLI (`main.cli.ts`); no BYO AI Keys. |
| **Localization & UX** | Full Arabic RTL / English LTR, mixed-script layouts, keyboard and mobile critical journeys. | Desktop-only workflows prohibited. |

---

## 4. Scope Boundaries & Exclusions

| Feature | Phase 2 Status | Alternative |
|---|---|---|
| **Instagram Business & X Publishing** | Phase 3 | Phase 2 publishes to Facebook Pages only. |
| **Social Profile URL Import** | Phase 3 | Shown disabled as **Coming Soon**. |
| **Connected Platform Analytics** | Phase 3 | Explicitly supplied CSV / `.xlsx` in Chat. |
| **Native AI Image Generation** | Phase 4+ | Visual briefs and owner media. |
| **In-Product Billing** | Phase 4+ | Internal usage metering and task allowances from day one. |
| **Meta Ads Management** | Phase 5 | Ad copy and briefs; the owner runs ads elsewhere. |
| **Today Dashboard / Outcomes & Reviews / recurring reviews** | Retired | None (FR-58). |
| **Multi-User / Team Roles** | Out of scope | Single-owner workspace. |
| **WhatsApp / DM automation** | Out of scope | Response drafts for the owner. |
| **Website / CMS deployment** | Out of scope | Ready-to-paste copy with an owner checklist. |

---

## 5. Personas

### Primary: Sarah — owner of a service business
* **Who:** founder or lead operator of an owner-operated service business in Egypt or a named GCC country (e.g. clinic, consultancy, studio, training provider) that gets customers through inquiries, consultations or bookings. A website is optional; WhatsApp, phone or a social page may be her conversion route.
* **Working style:** Arabic-first, bilingual, handles marketing alongside running the business, no marketing department.
* **Pain points:** generic translated-sounding Arabic; re-explaining her business to every tool; hopping between tools; not knowing what to work on next with limited time and budget.
* **What she needs:** a Marketing Director that understands her offer and conversion route, recommends a feasible next action with its evidence, prepares usable work, and publishes to Facebook only with her exact approval.

### Secondary: an experienced marketer or owner-marketer
* Uses direct Chat and Tasks for research, planning, copy and publishing to save time, with the same Brain and controls. Marketing expertise is not required by the product.

The launch cohort is a product hypothesis to evaluate, not a validated market (PRD §2.1).

---

## 6. Core User Journeys

### Journey 1: Sign Up & Confirm Essential Context
* Sarah signs up with Google (or email and a verification link).
* She enters her website; the crawl (`JSON-LD` + `ai-crawl`) extracts offerings and brand cues, auto-approving high-confidence (`>= 0.8`) facts additively while keeping lower-confidence items in review; she edits and confirms.
* She is offered **Chat with Marketing Director** or **Create My Roadmap**.
* Target: useful first output within ten minutes of active interaction (measured, not claimed).

### Journey 2: Direct Chat
* Sarah asks for one Arabic Facebook post about a new service.
* The Director asks one choice-first clarification, then creates a Post in Scheduling, with no forced research, campaign or duplicate Deliverable (AC-22).

### Journey 3: Roadmap Discovery & Execution
* Sarah chooses "get more qualified inquiries" as her goal, optionally uses **`AI Prefill`** from Brain, and asks an inline **`Ask Director`** question (using Brain + lightweight web search without leaving Discovery).
* The Director proposes a complete step plan with evidence, uncertainty and dependencies. She approves it.
* She runs one step with the Director, marks an owner-executed step as Done (owner-reported), and skips another; the dependent step stays blocked and the Director suggests a revision.

### Journey 4: Research Within Fixed Ceilings
* Sarah asks for a review of local competitors. The `AgentCanvas` side panel shows real stages, sources, and draft steps.
* When the task reaches its fixed LLM/tool/time ceiling, it stops gracefully and returns an honest **`partial`** report with citations, saved as a Deliverable.

### Journey 5: Campaign, Scheduling & Composio Facebook Publishing
* She requests a two-week campaign in Arabic. Planning goes to Deliverables; the Posts appear in Scheduling.
* In Batch Review she approves the exact displayed versions (`postVersionId`). One is rescheduled by drag, which creates a new version and requires fresh approval.
* Temporal `PostReleaseWorkflow` holds the scheduled Post until the exact dispatch minute, then `workers-publish` rechecks authority and publishes via Composio; a timeout becomes "uncertain" and is reconciled rather than resent.

### Journey 6: Context Change
* Sarah raises a price from EGP 5,000 to EGP 8,000. Only dependent documents are flagged and only the affected scheduled Post is held until she resolves it (FR-48).

### Journey 7: Requested Analysis & Honest Handoff
* She attaches last month's ad export (`.xlsx`) and asks what happened. After a mapping preview, she gets a one-off analysis with deterministic numbers and stated limitations.
* For a WhatsApp follow-up sequence, the Director produces ready-to-send drafts and a checklist, never claiming it sent anything (FR-49).

---

## 7. Success Criteria & Release Gates

Release acceptance follows PRD §10.2. No paid customer or fixed tester count is required.

| Area | Release Gate |
|---|---|
| **Acceptance scenarios** | All active AC-01–25 and AC-27–58 pass against real implementations (AC-26 retired). |
| **Truthfulness & control** | Zero critical violations in the release suite: invented evidence, unauthorized action, budget bypass, cross-workspace disclosure or fake execution. |
| **Usefulness** | ≥ 80% of held-out cases pass the frozen human rubric without major correction, overall and within both Arabic and English. |
| **Grounding** | All audited consequential claims have inspectable support or are labelled owner claims/hypotheses. |
| **Publication** | Retry, concurrency, cancellation, revocation, version/context change, late-job and uncertain-result scenarios pass with real Composio Page evidence. |
| **Calculations / imports** | Deterministic fixtures match; unknown, zero, duplicate, period and unit/currency cases pass. |
| **Recovery / security** | No unresolved critical/high defects in access, credential, deletion, backup/restore, durable-job and rollback checks. |
| **Usability** | No blocking defect in Arabic/English critical journeys; ten-minute first-value target measured. |
| **Ordinary owner access** | AC-30: an ordinary owner connects via Composio Managed OAuth and publishes through the production configuration. |
| **Runtime / resources** | Task-specific latency, timeout, concurrency and cost ceilings documented and met at a declared release load. |

Product measures (PRD §10.3): confirmed setup → chosen Chat or Roadmap → requested Task → accepted output → recorded execution or attestation, plus return use, correction effort, clarification burden and cost per accepted output. Numeric targets are frozen with the evaluation rubric in weeks 1–2.

---

## 8. Delivery Timeline & Workstream Ownership (16 Weeks)

Four engineers (`A, B, C, D`) over 16 weeks give 64 person-weeks (1,280 planning human hours at 20h/week), delivering all 99 tasks across 7 Epics under the approved 3×–5× AI-assisted execution contract (`planning/11-execution-contract.md`, PRD §13.1).

```mermaid
gantt
    title BusMora Phase 2 Delivery Timeline (16 Weeks)
    dateFormat  X
    axisFormat  W%s
    section Phases
    Phase 1 Foundation (Weeks 1-6, T01-T24) :active, p1, 0, 6
    Phase 2 Build (Weeks 7-13, T25-T52, T65-T91) :active, p2, 6, 13
    Phase 2 Release & Hardening (Weeks 14-16, T53-T64, T92-T99) :crit, p3, 13, 16
```

### Assignee Ownership (`A, B, C, D`)
* **Assignee A (Backend / Platform Lead):** NestJS modular monolith, Drizzle ORM, isolation, audit/usage/notifications, Temporal platform activities, Admin Web UI & Beta Promo APIs.
* **Assignee B (Frontend / UX Lead):** `busmora-web` Next.js CSR shell, Design System 3.0 (RTL/LTR Arabic & English), `ClarificationCard`, `AgentCanvas`, `BrainGraph` (React Flow), Roadmap Discovery (`AI Prefill`, `Ask Director`), Scheduling UI, Admin Web UI.
* **Assignee C (Integrations & Publishing Lead):** Composio Managed OAuth (`FACEBOOK_*`), Temporal `PostReleaseWorkflow` (holding until dispatch minute), single-image publishing, reconciliation, holds, AC-30 production evidence.
* **Assignee D (AI / Research & Evaluation Lead):** `busmora-ai` (`Orchestrator -> Director -> Specialists`), modular `SKILL.md` / `read_skill`, `ai-crawl` (`JSON-LD` + selective auto-approval), Hybrid Brain Retrieval, active `marketing-analyst`, Langfuse observability, ~24-case evaluation.

Milestones follow PRD §13.2 and `planning/02-roadmap-and-schedule.md` (Weeks 1–2 contracts and Composio/research spikes; Weeks 3–6 Phase 1 foundation; Weeks 7–13 Phase 2 feature build; Weeks 14–16 verification, security/load hardening, AC-30 production validation, and release certification). If capacity falls short, apply PRD §13.3: simplify within the contract, never cut truthful state, authorization, data controls, recovery, languages or real native workflows.

---

## 9. Extensibility

The domain models (Workspaces, Knowledge Items, Relationships, Tasks, Roadmaps, Deliverables, Posts, Post Versions, Approvals and events) are domain-neutral. Phase 3 (Instagram/X, social link import, connected analytics), Phase 4+ (image generation, billing) and Phase 5 (Meta Ads) plug into these aggregates and the Composio/publishing seam without foundational redesign, and each needs its own evaluation before it is labelled available.
