# BusMora Glossary

The shared ubiquitous language of BusMora, a platform that gives an Arabic-first small business an **AI Marketing Director**. The Director learns the business, diagnoses commercial bottlenecks, prioritizes feasible marketing work on an adaptive roadmap, prepares culturally authentic content, and safely publishes to social platforms under human approval. Terms are grouped by bounded context (see [contexts.md](./contexts.md)).

---

## Identity & Workspace

**Business**:
The real-world small or medium company (service or commercial SMB) that BusMora works for.
_Avoid_: Client, company, customer, organization

**Workspace**:
A Business's private, isolated space in BusMora, holding everything known and produced for it under single-owner isolation.
_Avoid_: Account, tenant, organization, project

**Owner** (or **User**):
The primary operator who owns a Workspace, with sole authority over its Brain, integrations, approvals, and data.
_Avoid_: Client, subscriber, admin, Sarah

**Auth Identity**:
A way the Owner signs in: email/password (optional local credential) or Google, identified by issuer + subject. Matching email never links accounts (FR-50).
_Avoid_: Login, social account

**Business Time Zone**:
The default IANA time zone a Workspace plans and schedules in, stored explicitly next to country and currency, never inferred from language. Changing it never moves an approved Post (FR-44).
_Avoid_: Locale, user time zone, browser time

---

## Business Brain & Memory

**Business Brain**:
The Workspace's permanent, reviewed memory of its Business: what it is, what it sells, who it serves, how it speaks, and its strategic decisions.
_Avoid_: Knowledge base, memory, context, company profile

**Knowledge Item**:
One structured fact about the Business, belonging to exactly one of the nine canonical Knowledge Categories.
_Avoid_: Node, fact, entity, concept, knowledge candidate (when approved)

**Knowledge Category**:
One of the nine fixed kinds of Knowledge Item: Company Profile, Offering, Audience, Brand Rule, Positioning, Strategic Goal, Channel, Competitor, Company Fact.
_Avoid_: Entity type, node type, section

**Relationship**:
A named, directed link between two Knowledge Items, such as an Offering that targets an Audience.
_Avoid_: Edge, link, connection

**Epistemic Status**:
The explicit classification of any knowledge piece: Source Observation, Owner-Provided Claim, AI Hypothesis/Interpretation, or Confirmed Decision.
_Avoid_: Certainty level, raw fact

**Onboarding Draft**:
The single editable essential-intake form (name, description, offerings, country/service area, conversion route state) filled from a website crawl (`JSON-LD` + `ai-crawl`) or manually. High-confidence AI-extracted claims (`confidence >= 0.8`) auto-approve additively into the Brain (never overwriting owner edits), while heuristic or lower-confidence (`< 0.8`) claims stay `candidate` proposals for owner review (FR-04, FR-06, D-18).
_Avoid_: Imported context, raw crawl, scraped text, auto-imported knowledge

**Procedural Rule**:
A reviewed instruction about *how* the Director should work for this Business, learned from owner edits and feedback.
_Avoid_: Style memory, calibration, guideline

**Pending Brain Update**:
An AI-proposed persistent fact, interpretation, or preference awaiting explicit owner approval before becoming persistent knowledge.
_Avoid_: Suggestion, draft knowledge, pending item

**Review**:
The owner's decision to approve, edit-and-approve, or reject a Candidate or Pending Brain Update.
_Avoid_: Approval (reserved for Posts), validation, moderation

**Context Staleness Hold**:
A safety hold placed on dependent active tasks and scheduled posts when core business facts (pricing, offers, claims) are modified (FR-48).
_Avoid_: Broken post, frozen queue

**Retirement**:
Withdrawing a current Knowledge Item from active retrieval while keeping its historical provenance.
_Avoid_: Deletion, archiving, removal

**Deletion**:
Owner-requested removal of Brain information or historical work: retrieval is suppressed immediately and derived records are cleaned up under the retention policy (FR-13, NFR-09). Distinct from Retirement.
_Avoid_: Retire, hide

**Conflict**:
Two Knowledge Items that contradict each other, surfaced to the owner rather than resolved silently.
_Avoid_: Duplicate, inconsistency

**Provenance**:
The inspectable record of where a Knowledge Item came from: website import, task, conversation, or direct owner entry.
_Avoid_: Source info, origin, lineage

**Brand Voice**:
The Brand Rules that together define how the Business sounds: tone, style, and Language.
_Avoid_: Tone of voice, brand tone, writing style

**Content Language**:
The language marketing content is written in: **Arabic** or **English** only (simplified bilingual selection without splitting Gulf, Egyptian, or MSA registers per D-07).
_Avoid_: Dialect register, 4 registers, accent, locale

**Brand Kit**:
The logo, colors, and typography detected for the Business from its website.
_Avoid_: Brand assets, brand template, style guide

---

## Marketing Director & Orchestration

**Marketing Director**:
The AI partner in a Workspace that understands business context, diagnoses commercial constraints, maintains the roadmap, and orchestrates marketing tasks.
_Avoid_: Agent, bot, copilot, employee (when emphasizing strategic direction)

**Diagnostic Lenses**:
The five perspectives used as guidance to find the primary constraint: offer/audience, destination, conversion, acquisition, and existing-customer opportunities, all constrained by capacity/fulfillment (FR-14). Guidance only, never a numeric score or mandatory worksheet.
_Avoid_: STAR lenses, audit framework, marketing scorecard, health score

**Constraint Hypothesis**:
The Director's calibrated assessment of which specific commercial bottleneck limits the owner's goal right now.
_Avoid_: Bottleneck analysis, strategy guess

**Adaptive Marketing Roadmap**:
The prioritized, capacity-aware plan of vertical marketing steps and dependency DAG maintained by the Director (FR-16, FR-53–54). *Historical note*: The earlier v1.1 "Now/Next/Later" column/horizon structure is retired in v2.0 (FR-58, AC-57).
_Avoid_: Backlog, task list, project plan, Now/Next/Later board columns

**Curated Task Recipe**:
A pre-configured, structured template for a common marketing task (e.g. goal discovery, claim-proof inspection, offer/message drafting, campaign preparation, governed Facebook publishing, requested file analysis) (PRD §5.13). Not a mandatory step or a new module.
_Avoid_: Workflow template, agent prompt

**Orchestrator**:
The top-level multi-agent coordinator in the **`Orchestrator -> Director -> Specialists`** hierarchy that loads context via Hybrid Brain Retrieval, enforces `ROLE_TOOL_ALLOWLIST`, loads modular `SKILL.md` files via `read_skill`, routes to the Director and specialists (`research`, `content`, active `marketing-analyst`), and enforces fixed execution ceilings.
_Avoid_: Supervisor, main agent, planner

**Fast Router**:
The fast, cost-conscious AI routing step that handles simple conversation directly and routes substantive work to the Orchestrator.
_Avoid_: Intent classifier, triage bot

**Conversation**:
An ongoing exchange of messages between the owner and the Marketing Director.
_Avoid_: Chat, session, thread

**Quick Reply**:
An immediate answer to a simple greeting or question that does not start a substantive Task ($\le 3\text{s}$).
_Avoid_: Simple task, chat response

**Task**:
One unit of marketing work with explicit rationale, effort, dependencies, completion conditions, and review criteria (FR-46).
_Avoid_: Job, request, workflow, run

**Per-Task Resource Ceiling**:
The fixed LLM token/cost, tool-call, and time ceiling enforced deterministically outside the model for a Task (`awaiting_budget_approval` retired per D-55); reaching a ceiling stops gracefully and returns a clear **`partial`** result.
_Avoid_: Tool limit, token pool, budget extension approval

**Honest Handoff**:
Clear instructions, copy, and completion checklists provided for unsupported external work (e.g. WhatsApp follow-up or live website edits), never claimed as executed by BusMora (FR-49).
_Avoid_: Unsupported error, manual fallback

**Clarification (`ClarificationCard`)**:
A step-by-step interactive clarification card inside Chat where the Director requests essential missing details using quick choices, free text, and "Not sure" (FR-18, D-15, D-72).
_Avoid_: Question, prompt, interruption, "Search yourself", "Research this"

**Roadmap Discovery**:
The saved, resumable adaptive questionnaire behind Create My Roadmap; supports **`AI Prefill`** from Brain and inline **`Ask Director`** (approved Brain context + lightweight web search without spawning subagents or leaving Discovery); the first question selects the goal (FR-51, FR-52, D-64, D-72).
_Avoid_: Onboarding interview, strategy wizard, "Use in Roadmap"

**Step Execution / Owner-reported Done**:
What actually happened to a Roadmap Step. Owner-reported Done is the owner's attestation, never platform verification; Skip is neither completion nor cancellation (FR-53).
_Avoid_: Verified, finished (for attested work)

**Canvas (`AgentCanvas`)**:
The clean, structured side panel in Employee Chat (stages, thinking, sources, drafts + accessible event list) showing the selected conversation's actual Task; distinct from **`BrainGraph`** (React Flow) in Business Brain; recoverable retries show as Processing (FR-22–23, D-17).
_Avoid_: Decision canvas, workflow visualization, React Flow agent graph in chat

**Partial Result**:
An honest, bounded deliverable produced when retrieval or authorized budget is exhausted, clearly disclosing limitations.
_Avoid_: Degraded result, failure

---

## Market Intelligence

**Onboarding Crawl**:
The bounded first read of the Business's own website (provisional ≤ 10 relevant pages, ≤ 5 min) whose extraction prefills the Onboarding Draft.
_Avoid_: Site scraper, full crawl

**Research Crawl**:
Dynamic multi-source search and retrieval across public web pages, customer reviews, and community sentiment within an authorized budget.
_Avoid_: Scraping job, data collection

**Snapshot**:
The preserved copy of an external page as it was when crawled, retaining access timestamp.
_Avoid_: Cache, raw page, dump

**Research Signal**:
A piece of crawled material judged to show authentic buyer intent or market sentiment.
_Avoid_: Lead, mention, insight

**Buyer Vernacular**:
The authentic words and phrases real buyers use about a problem or category, captured in Research Reports.
_Avoid_: Keywords, customer language

**Source Citation**:
The inspectable reference a Deliverable gives for a claim: origin URL, platform, and access date.
_Avoid_: Reference, link, footnote

---

## Deliverables & Requested Analysis

**Deliverable**:
A versioned non-Post document (research, strategy, analysis, brief) saved in the Workspace. Social Posts are never Deliverables (FR-41, FR-57).
_Avoid_: Artifact, output, report, content calendar

**Research Report**:
A Deliverable synthesizing competitive findings, customer pain points, and strategic recommendations with inspectable citations.
_Avoid_: Research brief, market analysis

**Campaign**:
A grouping of related planning documents and independent Posts, linked by campaign/task/step references without duplicating Post content.
_Avoid_: Content package, content calendar, post batch

**Analysis Upload**:
A CSV or Excel (`.xlsx`) file attached to an explicit Chat request, mapped to a documented template before deterministic metrics are computed (FR-38).
_Avoid_: Performance report, analytics export

**Analysis Report**:
The one-off Deliverable produced by requested file analysis, with limitations and no recurring cadence or automatic roadmap change (FR-39–40).
_Avoid_: Performance diagnosis, analytics dashboard, BI report, outcome review

---

## Governed Publishing

**Post**:
One piece of social content owned by Governed Publishing and shown in Scheduling. It may be an undated, unconnected draft (`scheduledTime: null`, shown under Unscheduled) until it is prepared for approval (FR-55, FR-57).
_Avoid_: Publication, update, approval card, content calendar entry

**Scheduling**:
The single home for every Post: Month (desktop default), Week, List and Unscheduled views, plus the editor and Batch Review (FR-55).
_Avoid_: Content calendar, publishing queue

**Post Version**:
An immutable snapshot of a Post's text, media, destination, and execution parameters; approval always binds to a specific Post Version.
_Avoid_: Draft, revision

**Batch Review**:
The Scheduling view where the owner inspects, edits, approves, or rejects the exact displayed Post Versions individually or in bulk (FR-34, AC-51).
_Avoid_: Approval queue, review inbox, outcome review

**Approval**:
The owner's explicit consent that an exact Post Version, destination, scheduled time/timezone, and delivery lateness allowance may be published.
_Avoid_: Review (reserved for Candidates), sign-off

**Scheduled Time** (`ScheduledTime`):
The authoritative value object defining when and how a Post is planned to publish: `{ instant, zone, latenessAllowanceMinutes }`. `instant` is an absolute UTC timestamp (ISO 8601 / RFC 3339); `zone` is an explicit valid IANA timezone identifier (e.g. `Africa/Cairo`); and `latenessAllowanceMinutes` is a non-negative integer specifying the maximum permitted delivery window before requiring re-approval. For unscheduled drafts, `scheduledTime` is `null`.
_Avoid_: Publish slot, post date, raw timestamp without timezone

**Lateness Allowance**:
The maximum disclosed delivery window after the Scheduled Time during which publishing is still permitted before requiring re-approval.
_Avoid_: Grace period, timeout

**Publish Attempt**:
One idempotent try at putting an approved Post Version live on its platform.
_Avoid_: Dispatch, execution, job

**Read-Back Verification**:
Confirming, after dispatch, that the post actually exists on the external platform before marking it published.
_Avoid_: Confirmation, check

---

## Channel Connections

**Platform**:
An external social network BusMora publishes to via **Composio Managed OAuth (`FACEBOOK_*`)**: **Facebook Pages** in Phase 2 (held in Temporal `PostReleaseWorkflow` until the exact dispatch minute); **Instagram Business** and **X** in Phase 3.
_Avoid_: Channel (reserved for Brain category), network, provider

**Connected Account**:
A Business's authorized account on a Platform that the owner has connected to BusMora via Composio Managed OAuth.
_Avoid_: Social account, integration

**Reconnect Needed**:
The state of a Connected Account whose OAuth authorization has expired or been revoked and requires owner reconnection.
_Avoid_: Expired token, disconnected

---

## Usage, Audit & Evaluation

**Usage Record**:
A measured amount of costly resources (model tokens, search calls, compute) attributed to a Workspace and Task.
_Avoid_: Billing event, charge

**Audit Event**:
An append-only record that a governed action occurred: Approval, Review, publish, Retirement, or account connection change.
_Avoid_: Log, history entry

**Scenario**:
One of the 24 authored realistic business cases used to evaluate system quality under fixed rubrics.
_Avoid_: Test case, benchmark task

**Evaluation Round**:
A structured scoring pass of the scenario library by native human reviewers across **Arabic and English**.
_Avoid_: Test run, eval

**Treatment and Control**:
The two blind configurations used to measure Business Brain value: with the Brain (Treatment), or with raw documents only (Control).
_Avoid_: A/B test, baseline
