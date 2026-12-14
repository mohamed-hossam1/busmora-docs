# P1-E01-T06 — Durable cross-language work path proven end to end

- Jira: [KAN-13](https://ammaralaa470.atlassian.net/browse/KAN-13) (`P1-E01-T06`) · Status: **To Do** (transition to **In Progress** immediately before writing the first acceptance test or implementation code)
- Business capability: None (technical cross-language walking skeleton)
- Governing spec: `planning/04-tasks-phase-1.md` (`P1-E01-T06`), `core/SYSTEM-ARCHITECTURE.md` (§4.6, §4.7, §6.4, §6.5, §9.4), `core/BACKEND-TECHNICAL-DESIGN.md` (§3.4, §5.1, §8.1.3), `busmora-ai/docs/adr/0002` & `0003`

> **Note for AI Agents working on this task or repo:** Earlier planning and architecture docs (`planning/04-tasks-phase-1.md`, `core/SYSTEM-ARCHITECTURE.md`, `core/BACKEND-TECHNICAL-DESIGN.md`) referenced **Temporal**. In `P1-E01-T01` (`busmora-api` / `busmora-ai`), the orchestrator was migrated to **DBOS Transact** sharing the `busmora_dbos` PostgreSQL database. Step 1 has now aligned the current architecture docs and `AGENTS.md` to DBOS; legacy Temporal mentions in older task records, benchmarks, and research remain historical only. Implement/verify all durable orchestration on **DBOS**.

---

## Acceptance criteria and plan

### Acceptance criteria (`planning/04-tasks-phase-1.md` + agreed clarifications)

1. **AC1 — Fast acknowledgement (`< 2s`):** Starting the stub work (`POST /v1/stub/runs`) returns an acknowledgement within the provisional 2-second target on a developer machine.
2. **AC2 — Survives mid-run worker crash:** Stopping and restarting a worker (`ai-agent` or `workers-workflows`) mid-run does not lose the work; DBOS recovers and completes it once without duplicate domain writes.
3. **AC3 — Ordered SSE progress & resume:** A client disconnecting and reconnecting with `Last-Event-ID` renders missed events in order without duplicates; an expired cursor (trimmed by Redis `MAXLEN`) returns an explicit `reset` event carrying the authoritative state snapshot.
4. **AC4 — Boundary validation & drift check:** Malformed payloads are rejected at both runtime boundaries (Pydantic in `busmora-ai`, Ajv in `busmora-api`), and any mismatch between `busmora-ai/contracts/` and `busmora-api` fails an automated CI check.
5. **AC5 — Measured timings:** Record measured start acknowledgement and SSE event-delivery latencies in this task record.
6. **AC6 — Crash-before-enqueue & failure-case reconciliation:**
   - **Case 1 (Table + Queue happy path):** Command written to outbox (`pending`) → fast-path `DBOSClient.enqueue` succeeds → outbox marked `dispatched` → cross-language workflow completes (`stub_runs.status = 'completed'`).
   - **Case 2 (Table written, failed to enqueue OR crashed before marking `dispatched`):** Outbox row remains `pending` → scheduled reconciler (`FOR UPDATE SKIP LOCKED`) dispatches with the same deterministic `workflowID` (`workflowIDReusePolicy: 'return-existing'`) → executes once with zero duplicate domain work.
   - **Case 3 (Table + Queue, worker fails job):** Stub worker encounters a deterministic/injected job failure → DBOS & `platform.stub_record` persist structured `failed` status cleanly (no crash loop, no leaked secrets, terminal failure event streamed over SSE).
7. **AC7 — Payload versioning, error envelopes & secret hygiene:** Cross-language payloads are versioned, status/error envelopes distinguish retryable internal failures from terminal/unknown outcomes, and no browser state or plaintext secrets enter DBOS system tables or SSE payloads.
8. **Clarified scope (T06):**
   - Test **both** async DBOS cross-language execution (`api-http → workers-workflows → ai-agent → api-workflows`) and one synchronous `api-http → ai-http` OpenAPI-typed call authenticated with the §4.7 **60-second asymmetric internal service JWT**.
   - Add all new automated tests to GitHub Actions CI (`busmora-api` + `busmora-ai`), adding Redis to `busmora-api` CI/Compose.
   - Verify locally via Docker Compose + automated tests + real worker-kill injection; cloud staging verification remains pending until staging infra is provisioned.

### Implementation plan

#### Step 1 — Documentation & Agent-Guidance Alignment (`busmora-docs`)
1. Update remaining Temporal references to **DBOS Transact** across `core/SYSTEM-ARCHITECTURE.md`, `core/BACKEND-TECHNICAL-DESIGN.md`, `planning/04-tasks-phase-1.md` (`P1-E01-T06`), and `AGENTS.md` / `Vault/01 - Rules/`.
2. Add an explicit agent note in `busmora-docs/AGENTS.md` and this `Task.md` instructing agents to ignore legacy Temporal mentions in older planning records and use DBOS.

#### Step 2 — Canonical Cross-Language Contracts (`busmora-ai`)
1. In `packages/busmora-ai-contracts/`:
   - Add versioned Pydantic models for the T06 stub DBOS path (`StubRunInput`/`Output` for `workers.stub_run`, `StubStepInput`/`Output` for `ai.stub_step`, `StubRecordInput`/`Output` for `platform.stub_record`) plus a typed Redis Stream / Canvas progress event envelope (`StubStreamEvent.v1`) and error envelope.
   - Add `StubPingRequest` / `StubPingResponse` models to `ai-http` (`POST /internal/stub/ping`) so FastAPI exports them into `contracts/ai-http/openapi.json`.
   - Register the new stub workflows and queues in `contracts/dbos/manifest.json` (`status: "available"`).
2. Run `uv run python scripts/export_contracts.py` to regenerate `contracts/dbos/*` and `contracts/ai-http/openapi.json` and verify `export_contracts.py --check` + `oasdiff` compatibility in CI.

#### Step 3 — Python Internal HTTP Auth, Stub Workers & Redis Streams (`busmora-ai`)
1. **Service JWT verification (`ai-http`):**
   - Implement a 60-second asymmetric JWT verifier (`EdDSA`/`RS256`, public key from settings/env) on `POST /internal/stub/ping` verifying `aud=busmora-ai`, `exp`, `workspace_id`, `user_id`, and `trace_id`. Reject missing/invalid/expired tokens with `401`.
2. **Stub DBOS workflows (`workers-workflows` & `ai-agent`):**
   - `ai.stub_step` on `ai-agent` (queue `ai-agent`): accepts `StubStepInput`, supports a controllable test mode (`succeed`, `sleep_then_succeed` for worker-kill test, or `fail` for Case 3), and emits ordered progress events via a Redis adapter (`MULTI/EXEC`: `XADD` with `MAXLEN ~ N` + `HSET` companion state hash).
   - `workers.stub_run` on `workers-workflows` (queue `workflows`): orchestrates `ai.stub_step` via DBOS `portable_json` queue enqueue and dispatches `platform.stub_record` on `api-workflows` (queue `platform`) on both success and terminal failure.
3. **Tests & CI (`busmora-ai`):**
   - Unit tests for Pydantic validation rejection (AC4), JWT verification (`401` on invalid/expired/wrong-aud), and Redis `MULTI/EXEC` event + hash writer.
   - Integration tests against `deploy/docker-compose.dev.yml` (Redis + Postgres + DBOS) verifying `workers.stub_run` → `ai.stub_step` and `ai-http` JWT boundary.

#### Step 4 — API Contracts Pinning, Outbox, DBOS Reconciler, SSE & Sync Client (`busmora-api`)
1. **Infrastructure & CI (`busmora-api`):**
   - Add `redis:7.4-alpine` (`redis://127.0.0.1:6379/0`) to `docker-compose.yml`, `docker-compose.test.yml`, `.env.example`, `.env.test.example`, and `.github/workflows/ci.yml`.
2. **Contract pinning & drift check (`AC4`):**
   - Store pinned `busmora-ai` contracts snapshot under `contracts/busmora-ai/` (synced via `npm run contracts:sync` from sibling `../busmora-ai/contracts/` or pinned Git tag).
   - Generate TypeScript types (`openapi-typescript` for `ai-http` + JSON Schema → TS types) and compile **Ajv** validators for all DBOS cross-language payloads.
   - Add `npm run contracts:check` (fails if generated TS/Ajv artifacts drift from the pinned schemas, and compares against `../busmora-ai/contracts/` when present locally) and wire it into `.github/workflows/ci.yml`.
3. **Isolated Drizzle `stub` schema & Transactional Outbox (`AC6`):**
   - Add Drizzle migration for `stub_runs` (`id`, `workspace_id`, `status`, `result_summary`, `error_code`, `error_message`, `created_at`, `updated_at`) and `stub_commands` outbox (`id`, `run_id`, `workflow_id` unique, `payload_json`, `status` [`pending` | `dispatched` | `failed`], `attempts`, `max_attempts`, `locked_at`, `created_at`).
4. **DBOS client, `platform.stub_record` & 1-minute reconciler (`api-workflows`):**
   - Register `platform.stub_record` workflow on `api-workflows` (queue `platform`), validating input with Ajv and idempotently updating `stub_runs`.
   - Register a 1-minute scheduled reconciler on `api-workflows` using `FOR UPDATE SKIP LOCKED` to claim stale `pending` rows (`created_at < now() - 5s`, `attempts < max_attempts`), enqueue `workers.stub_run` via `DBOSClient.enqueue` (`serializationType: 'portable_json'`, deterministic `workflowID`, `workflowIDReusePolicy: 'return-existing'`), mark `dispatched`, or transition exhausted rows to `failed`.
5. **REST endpoints, internal HTTP client & SSE gateway (`api-http`):**
   - `POST /v1/stub/runs`: writes `stub_runs` + `stub_commands` in one Postgres transaction → immediately calls `DBOSClient.enqueue` with deterministic `workflowID` → marks outbox `dispatched` → returns `202 Accepted` (`< 2s`).
   - `POST /v1/stub/sync-ping`: signs a 60s asymmetric service JWT and calls `ai-http` `POST /internal/stub/ping` via the OpenAPI-typed client.
   - `GET /v1/streams/stub/:runId` (`platform/streams` using `ioredis`): streams live progress events over SSE (`id`, `event`, `data`), replays missed events on `Last-Event-ID` (`XRANGE`), and emits an explicit `reset` event with the companion Redis state hash snapshot when the requested ID was trimmed by `MAXLEN`.

#### Step 5 — Red-to-Green Verification, Crash-Injection Suite & Evidence Recording
1. **Automated CI test suite (Red → Green):**
   - **Outbox Case 1:** Added to table & queue → end-to-end completion, `< 2s` ack.
   - **Outbox Case 2:** Added to table, simulated crash before `DBOSClient.enqueue` (and sub-case: enqueued, simulated crash before marking `dispatched`) → reconciler recovers via deterministic `workflowID` with 1× execution.
   - **Outbox Case 3:** Added to table & queue, worker job fails → `stub_runs` marked `failed` with sanitized error envelope, terminal SSE event emitted, no secrets leaked.
   - **Boundary & Auth tests:** Ajv & Pydantic reject invalid shapes; `ai-http` returns `401` for missing/expired/invalid JWT; `contracts:check` fails on deliberate schema mismatch.
   - **SSE tests:** `Last-Event-ID` replays missed events in exact order with no duplicates; `MAXLEN` eviction triggers `reset` with authoritative snapshot.
2. **Live multi-process crash-injection verification (local):**
   - Run full stack (`./busmora dev` + `./busmora dbos`), inject a `SIGKILL` on `ai-agent` mid-run (`sleep_then_succeed`), restart `ai-agent`, and verify DBOS resumes and completes the run once.
   - Record measured ack latency, SSE delivery latency, and exact command outputs in `## Changes and verification` of this `Task.md`.

---

## Decisions

- **Q1 (DBOS over Temporal):** Confirmed using **DBOS Transact** via shared `busmora_dbos` PostgreSQL; update all Temporal references in `busmora-docs` and add an explicit AI agent guidance note.
- **Q2 (Cross-language topology):** Prove full round-trip `api-http → workers-workflows (workers.stub_run) → ai-agent (ai.stub_step) → api-workflows (platform.stub_record)`.
- **Q3 & Q11 (Sync internal HTTP + 60s asymmetric JWT):** Verify `api-http → ai-http` using the OpenAPI-typed client and enforce the §4.7 60-second asymmetric JWT (`aud=busmora-ai`, `workspace_id`, `user_id`, `trace_id`) from day one.
- **Q4 & Q8 (Transactional outbox + deterministic `workflowID`):** Write `stub_commands` outbox row in the same Postgres transaction as `stub_runs`; dispatch immediately post-commit (`< 2s` ack) and mark `dispatched`; run a 1-minute scheduled reconciler (`FOR UPDATE SKIP LOCKED`, `max_attempts`) using deterministic `workflowID` (`workflowIDReusePolicy: 'return-existing'`) so even a crash after enqueue / before `dispatched` update creates zero duplicate jobs.
- **Q5 & Q9 (Redis Streams + companion state hash + SSE):** `ai-agent` writes events (`XADD` + `MAXLEN`) and updates a state hash in one Redis `MULTI/EXEC` transaction; `api-http` (`ioredis`) bridges to SSE with `Last-Event-ID` replay and an explicit `reset` snapshot event when trimmed.
- **Q6 & Q10 (Contracts ownership & drift check):** `busmora-ai` is the contract leader (`contracts/`); `busmora-api` vendors a pinned snapshot, generates TS types + **Ajv** runtime validators, and fails CI on drift. (Ajv consumes exported JSON Schemas directly, avoiding duplicated Zod schemas.)
- **Q7 & Q12 (Local verification, Redis sharing, CI):** `busmora-api` and `busmora-ai` share `redis://127.0.0.1:6379/0` locally; add Redis to `busmora-api` Compose + GitHub Actions CI. Verify locally with automated failure-injection tests; cloud staging remains pending until staging infra exists.
- **Q13 (Isolated `stub` namespace):** Keep all T06 tables, routes, and workflows under a `stub` prefix (`stub_runs`, `stub_commands`, `/v1/stub/*`, `/v1/streams/stub/:runId`, `/internal/stub/ping`) while keeping `platform/dbos`, `platform/streams`, and `platform/ai-http` reusable for T22/T33.
- **Q14 (Three outbox/queue verification cases):** Explicitly test (1) table + queue happy path, (2) table written → enqueue failed / crashed before `dispatched` → reconciler recovery, and (3) table + queue → worker job failed.

---

## Changes and verification

### Step 1 — Documentation & agent-guidance alignment (complete)

- Replaced current-runtime Temporal terminology with **DBOS Transact** in `core/SYSTEM-ARCHITECTURE.md`, `core/BACKEND-TECHNICAL-DESIGN.md`, `core/README.md`, root `README.md`, and `planning/04-tasks-phase-1.md` (`P1-E01-T06`).
- Renamed the TypeScript worker role from `api-activities` to `api-workflows`; updated workflow/step, queue, scheduled-workflow, `busmora_dbos` system-database, recovery, and contract terminology.
- Added the explicit **orchestrator note for AI agents** in `AGENTS.md` (ignore legacy Temporal mentions; use DBOS).
- Validation: `grep -rn "Temporal" core/SYSTEM-ARCHITECTURE.md core/BACKEND-TECHNICAL-DESIGN.md planning/04-tasks-phase-1.md core/README.md README.md AGENTS.md` returns only the historical-guidance sentences in the two core-document baseline notes. Doc-only change: Red/Green tests are not applicable because no executable behavior changed.
- Historical task/benchmark records (for example `Vault/02 - Tasks/.../T01/benchmark.md`) were intentionally left as dated evidence.

*Steps 2–5 pending implementation.*

| Acceptance criterion | Test/check and command | Red: observed expected failure | Green: observed result |
|---|---|---|---|
| AC1 — `< 2s` start ack | *Pending* | — | — |
| AC2 — Worker crash/restart recovery | *Pending* | — | — |
| AC3 — SSE `Last-Event-ID` replay & `reset` | *Pending* | — | — |
| AC4 — Pydantic/Ajv validation & drift check | *Pending* | — | — |
| AC5 — Measured ack & delivery latencies | *Pending* | — | — |
| AC6 — Outbox cases 1, 2, 3 & idempotent identity | *Pending* | — | — |
| AC7 — Versioning, error envelopes & secret hygiene | *Pending* | — | — |

---

## Delivery

- Status: **Step 1 (documentation & agent-guidance alignment) complete, uncommitted for review.** Next before Step 2: create `feature/P1-E01-T06-durable-cross-language-work-path-proven-end-to-end` from `epic/P1-E01-delivery-base-and-early-evidence` in `busmora-docs`, `busmora-ai`, and `busmora-api`, then transition [KAN-13](https://ammaralaa470.atlassian.net/browse/KAN-13) to **In Progress** immediately before the first Red test.
- Cloud staging verification: **Pending** (deferred until staging infrastructure is provisioned per T01).
