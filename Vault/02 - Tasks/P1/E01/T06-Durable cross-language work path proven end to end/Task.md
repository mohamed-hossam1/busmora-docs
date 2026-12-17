# P1-E01-T06 — Durable cross-language work path proven end to end

> **Current decision, 15 December 2026.** Use the application PostgreSQL database with a separate `dbos` schema. Enqueue and send through DBOS using the same open transaction as domain writes. Earlier outbox, cron, and after-commit approaches are superseded.

- Jira: [KAN-13](https://ammaralaa470.atlassian.net/browse/KAN-13) (`P1-E01-T06`) · Status: **In Progress** (PRs opened; Jira transition pending)
- Business capability: None (technical cross-language walking skeleton)
- Governing spec: `planning/04-tasks-phase-1.md` (`P1-E01-T06`), `core/SYSTEM-ARCHITECTURE.md` (§3.5, §4.6, §4.7, §6.4, §6.5, §9.4), `core/BACKEND-TECHNICAL-DESIGN.md` (§2.3, §3, §3.4, §5.1, §8.1.3), `busmora-ai/docs/adr/0002`, `0003` & `0008`

> **Note for AI Agents working on this task or repo:** The durable workflow orchestrator is **DBOS Transact**, sharing the application database in the `dbos` schema. If future tasks mention temporal ignore it and work with DBOS.

---

## Acceptance criteria and plan

### Acceptance criteria (`planning/04-tasks-phase-1.md` + agreed clarifications)

1. **AC1 — Fast acknowledgement (`< 2s`):** Starting the stub work (`POST /v1/stub/runs`) returns an acknowledgement within the provisional 2-second target on a developer machine.
2. **AC2 — Survives mid-run worker crash:** Stopping and restarting a worker (`ai-agent` or `workers-workflows`) mid-run does not lose the work; DBOS recovers and completes it once without duplicate domain writes.
3. **AC3 — Ordered SSE progress & resume:** A client disconnecting and reconnecting with `Last-Event-ID` or `?after=` renders missed events in order without duplicates; an expired cursor (trimmed by Redis `MAXLEN` or TTL) returns an explicit `reset` event carrying the authoritative state snapshot.
4. **AC4 — Boundary validation & drift check:** Malformed payloads are rejected at both runtime boundaries (Pydantic in `busmora-ai`, Ajv in `busmora-api`), and any mismatch between `busmora-ai/contracts/` and `busmora-api` or non-additive schema evolution fails automated CI checks.
5. **AC5 — Measured timings:** Record measured start acknowledgement and SSE event-delivery latencies in this task record.
6. **AC6 — Atomic workflow enqueue:** The run and portable DBOS workflow commit in the same PostgreSQL transaction. Enqueue failure or process loss before commit rolls both back. Process loss after commit leaves both durable. Workers may start later and recover the queued work. Worker failure records a sanitized terminal result.
7. **AC7 — Payload versioning, error envelopes & secret hygiene:** Cross-language payloads are versioned and validated, status/error envelopes distinguish retryable internal failures from terminal/unknown outcomes, and no browser state or plaintext secrets enter DBOS system tables or SSE payloads.
8. **Clarified scope (T06):**
   - Test **both** async DBOS cross-language execution (`api-http → workers-workflows → ai-agent → api-workflows`) and one synchronous `api-http → ai-http` OpenAPI-typed call authenticated with the §4.7 **60-second asymmetric internal service JWT**.
   - Add automated tests to GitHub Actions CI (`busmora-api` + `busmora-ai`), adding Redis to `busmora-api` CI/Compose.
   - Verify locally via Docker Compose + automated tests + real worker-kill and transaction-boundary `SIGKILL` injection; cloud staging verification remains pending until staging infrastructure is provisioned.

### Implementation plan

#### Step 1 — Documentation & Agent-Guidance Alignment (`busmora-docs`)
1. Replace Temporal and separate-DBOS/outbox references with **DBOS Transact** sharing the application PostgreSQL `dbos` schema across `busmora-docs`.
2. Add explicit agent guidance in `busmora-docs/AGENTS.md`, `core/SYSTEM-ARCHITECTURE.md`, `core/BACKEND-TECHNICAL-DESIGN.md`, and this `Task.md` stating: "If future tasks mention temporal ignore it and work with DBOS."

#### Step 2 — Canonical Cross-Language Contracts (`busmora-ai`)
1. In `packages/busmora-ai-contracts/`:
   - Add versioned Pydantic models for the T06 stub DBOS path (`StubRunInput`/`Output` for `workers.stub_run`, `StubStepInput`/`Output` for `ai.stub_step`, `StubRecordInput`/`Output` for `platform.stub_record`) sharing `_StubInvocationInput`, plus versioned `StubStreamEvent` (`v1`), `StubRunSnapshot` (`v1`), and `StubErrorEnvelope`.
   - Add `StubPingRequest` / `StubPingResponse` models to `ai-http` (`POST /internal/stub/ping`) so FastAPI exports them into `contracts/ai-http/openapi.json`.
   - Register the stub workflows and queues in `contracts/dbos/manifest.json` (`status: "available"`).
2. Regenerate `contracts/` with `uv run python scripts/export_contracts.py` and verify `export_contracts.py --check`, `oasdiff` compatibility, and `scripts/check_contracts_compat.py` (additive JSON Schema & manifest evolution) in CI.

#### Step 3 — Python Internal HTTP Auth, Stub Workers & Redis Streams (`busmora-ai`)
1. **Service JWT verification (`ai-http`):**
   - Implement a 60-second asymmetric JWT verifier (`EdDSA`/`RS256`, public key from settings/env) on `POST /internal/stub/ping` verifying `aud=busmora-ai`, `exp`, `iat`, `workspace_id`, `user_id`, and `trace_id` (rejecting invalid/missing/expired tokens with `401` and body/claim `trace_id` mismatches with `400`). Exclude stub HTTP routes when `environment == "production"`.
2. **Stub DBOS workflows (`workers-workflows` & `ai-agent`):**
   - `ai.stub_step` on `ai-agent` (queue `ai-agent`): accepts `StubStepInput`, supports `succeed`, `sleep_then_succeed` (durable `DBOS.sleep_async`), and `fail`, and emits ordered progress events via `RedisStubEventSink` (`WATCH` + `MULTI/EXEC`: `XADD` with `MAXLEN ~ 1000` + `HSET` companion state hash + TTL).
   - `workers.stub_run` on `workers-workflows` (queue `workflows`): orchestrates `ai.stub_step` via `DBOSClient` (`dbos_client` in `bootstrap/worker_runtime.py`) and dispatches `platform.stub_record` on `api-workflows` (queue `platform`) on both success and terminal failure. Exclude stub workflows when `environment == "production"`.
3. **Tests & CI (`busmora-ai`):**
   - Unit and integration tests covering Pydantic validation rejection, JWT verification, Redis `WATCH`/`MULTI/EXEC` replay safety, production gating, import boundaries, contract drift, and additive compatibility.

#### Step 4 — API Contracts, Transactional DBOS, SSE & Sync Client (`busmora-api`)
1. **Infrastructure & CI (`busmora-api`):**
   - Add `redis:7.4-alpine` to `docker-compose.yml`, `docker-compose.test.yml` (`127.0.0.1:6380`), `.env.example`, `.env.test.example`, and `.github/workflows/ci.yml`, plus `.github/workflows/stub-cross-language.yml`.
2. **Contract pinning & drift check (`AC4`):**
   - Pin `busmora-ai` contracts under `contracts/busmora-ai/` and `contracts/pin.json` via `scripts/contracts.mjs`, generating TS types and compiling shared Ajv validators in `src/platform/contracts/contracts.ts`.
   - Wire `npm run contracts:check` and `npm run test:contracts` into CI.
3. **Isolated Drizzle `stub` schema & atomic enqueue (`AC6`):**
   - Create `stub.stub_runs` in `drizzle/0000_stub_runs.sql`. Use the same checked-out `pg` client for the Drizzle transaction and `enqueuePortableWorkflowInTransaction` (`platform/dbos/dbos-client.ts`) so run creation and `workers.stub_run` enqueue commit or roll back atomically in PostgreSQL's `dbos` schema.
4. **DBOS `platform.stub_record` (`api-workflows`):**
   - Register `platform.stub_record` on the `platform` queue (omitted when `NODE_ENV=production`) to persist terminal run state idempotently (`workspaceId`-first `StubRepository` methods).
5. **REST endpoints, internal HTTP client & SSE gateway (`api-http`):**
   - Expose Swagger-documented, `StubEnvironmentGuard`-protected routes (omitted from `AppModule` in `production`): `POST /v1/stub/runs` (`202`), `POST /v1/stub/sync-ping` (`200`), and `GET /v1/streams/stub/:runId?workspace_id=...&after=...` (replaying from `Last-Event-ID` or `?after=`, refreshing PostgreSQL fallback on empty/expired Redis keys, and emitting `reset` with `StubRunSnapshot` when trimmed or expired).

#### Step 5 — Red-to-Green Verification, Crash-Injection Suite & Evidence Recording
1. Verify atomic commit, rollback on enqueue failure, rollback after enqueue, offline worker acceptance, post-commit/pre-commit `SIGKILL` recovery, worker `SIGKILL` recovery, terminal failure persistence, JWT/Pydantic/Ajv boundaries, `?after=` and `Last-Event-ID` SSE replay, and stale-fallback post-expiry `reset`.
2. Record measured acknowledgement and SSE event-delivery latencies plus final verification commands and counts below.

---

## Decisions

- **Q1 (DBOS Transact):** Confirmed using **DBOS Transact** in the application PostgreSQL database's `dbos` schema; replaced Temporal references across `busmora-docs` and added the AI agent directive.
- **Q2 (Cross-language topology):** Prove full round-trip `api-http → workers-workflows (workers.stub_run) → ai-agent (ai.stub_step) → api-workflows (platform.stub_record)`.
- **Q3 & Q11 (Sync internal HTTP + 60s asymmetric JWT):** Verify `api-http → ai-http` using the OpenAPI-typed client and enforce the §4.7 60-second asymmetric JWT (`aud=busmora-ai`, `workspace_id`, `user_id`, `trace_id`) from day one.
- **Q4 & Q8 (Atomic shared-database transactional enqueue):** Use the application PostgreSQL database with a separate `dbos` schema. Pass the checked-out open `pg` transaction to Drizzle and `DBOSClient.enqueuePortableInTransaction`. No custom outbox table, lease table, or relay cron is used.
- **Q5 & Q9 (Redis Streams + companion state hash + SSE):** `ai-agent` writes events (`XADD` + `MAXLEN`) and updates the companion state hash in one Redis `WATCH` + `MULTI/EXEC` transaction; `api-http` (`ioredis` via `platform/streams/redis-stream.ts`) bridges to SSE with `Last-Event-ID` / `?after=` replay and explicit `reset` snapshot fallback when trimmed or expired.
- **Q6 & Q10 (Contracts ownership & drift/compatibility checks):** `busmora-ai` is the contract leader (`contracts/`); `busmora-api` vendors a pinned snapshot, generates TS types + shared Ajv runtime validators, and fails CI on drift (`contracts:check`) while `busmora-ai` CI checks additive DBOS/event schema compatibility (`check_contracts_compat.py`) and OpenAPI compatibility (`oasdiff`).
- **Q7 & Q12 (Local verification, Redis isolation, CI):** `busmora-api` tests use isolated test Redis (`127.0.0.1:6380/15`, `docker-compose.test.yml`) and test PostgreSQL (`127.0.0.1:5435`). Cloud staging remains pending until staging infrastructure exists.
- **Q13 (Isolated `stub` namespace & production gating):** Keep T06 tables, routes, and workflows under `stub` (`stub.stub_runs`, `/v1/stub/*`, `/v1/streams/stub/:runId`, `/internal/stub/ping`), excluded when `NODE_ENV=production` / `BUSMORA_AI_ENVIRONMENT=production`, while keeping `platform/dbos`, `platform/streams`, and `platform/ai-http` reusable and domain-agnostic.
- **Q14 (Atomic enqueue verification):** Verify commit, rollback on/after enqueue, process loss before/after commit, offline workers, and terminal worker failure.

---

## Changes and verification

### Step 1 — Documentation & agent-guidance alignment (`busmora-docs`)

- Aligned current runtime orchestration and transactional DBOS `dbos`-schema terminology across `AGENTS.md`, `README.md`, `domain/README.md`, `core/SYSTEM-ARCHITECTURE.md`, `core/BACKEND-TECHNICAL-DESIGN.md`, `planning/04-tasks-phase-1.md` (`P1-E01-T06`), `planning/11-execution-contract.md`, and `P1-E01-T01` (`Task.md`, `benchmark.md`).

### Step 2 & Step 3 — Contracts, Python workers, auth, and compatibility checks (`busmora-ai`)

- `packages/busmora-ai-contracts/src/busmora_ai_contracts/stub.py`: `_StubInvocationInput`, `StubRunInput`/`Output`, `StubStepInput`/`Output`, `StubRecordInput`/`Output`, `StubErrorEnvelope`, `StubRunSnapshot` (`v1`), `StubStreamEvent` (`v1`), `StubPingRequest`, and `StubPingResponse`.
- `contracts/`: exported `24` files via `scripts/export_contracts.py`; added `scripts/check_contracts_compat.py` + `tests/contracts/test_contracts_compat.py` and wired into `.github/workflows/ci.yml` alongside `oasdiff`.
- `src/busmora_ai/`: `adapters/auth/service_jwt.py` (`PyJWTServiceJwtVerifier`), `adapters/events/redis_stub_events.py` (`RedisStubEventSink`), `application/stub_events.py` (`StubStepEvents`), `entrypoints/http/stub.py`, `entrypoints/workflows/stub.py`, `bootstrap/worker_runtime.py` (`dbos_client`), and production gating in `entrypoints/http/app.py`, `main_http.py`, `main_agent.py`, and `main_workflows.py` (with `tests/architecture/test_import_boundaries.py` keeping `dbos` out of `main_*`).

### Step 4 & Step 5 — Transactional API implementation, SSE gateway & live acceptance (`busmora-api`)

- **Contracts & platform helpers:** pinned contracts at `0.1.0` with SHA-256 `c4bdfd63b45d24269804d53508d7f6636a0d9dfd93ec9f092e2ab9134053877d` (`contracts/pin.json`), single shared Ajv instance (`src/platform/contracts/contracts.ts`), shared PEM helper (`src/platform/config/service-jwt-key.ts`), generic `enqueuePortableWorkflowInTransaction` (`src/platform/dbos/dbos-client.ts`), generic `postInternalAiJson` / `signServiceToken` (`src/platform/ai-http/ai-http.client.ts`), and generic atomic Lua stream reader with `Last-Event-ID`/`?after=` parsing and stale-fallback refresh (`src/platform/streams/redis-stream.ts`).
- **Stub module & database:** `drizzle/0000_stub_runs.sql` (`stub.stub_runs`), `StubRepository` (`workspaceId`-first `get`), `StubService` (atomic Drizzle + DBOS enqueue), `StubRecordService` (`platform.stub_record`, gated out of `production` in `main.workflows.ts`), `StubPingService`, `StubStreamService` (`src/stub/stub-stream.service.ts`), and Swagger-annotated `StubController` + `StubModule` (omitted from `AppModule` in `production`).
- **Test isolation:** `validateEnv`, `test/integration/stub-transaction.int-spec.ts`, and `scripts/stub-live.mjs` use isolated test Redis on `127.0.0.1:6380/15` (matching `docker-compose.test.yml` and `.env.test.example`), never falling back to dev port `6379`.

### Final measured timings and verification (17 December 2026)

- **Live cross-language harness (`busmora-api/scripts/stub-live.mjs`):**
  - Command: `TEST_DATABASE_URL=postgresql://busmora_test:busmora_test_password@127.0.0.1:5435/busmora_test TEST_REDIS_URL=redis://127.0.0.1:6380/15 node scripts/stub-live.mjs` → **8/8 scenarios passed** (`real asymmetric JWT + invalid HTTP boundaries`, `workers offline atomic enqueue + restart recovery`, `succeed`, `fail`, `kill-ai-agent` SIGKILL, `kill-workers-workflows` SIGKILL, `SIGKILL before commit`, `SIGKILL after commit`).
  - **Measured start acknowledgement latencies (AC1, AC5):** `[60.29, 48.74, 41.07, 23.51, 32.95]` ms (**23.51–60.29 ms**, all under the provisional 2,000 ms target).
  - **Measured live SSE event-delivery latencies (AC5):** `[37, 109, 83, 44, 28, 90, 57, 23, 22, 85, 52]` ms (**22–109 ms**, UTC event timestamp to local SSE frame receipt, including post-recovery events and 100 ms stream polling).
  - Raw sanitized output: [evidence/atomic-acceptance.json](evidence/atomic-acceptance.json).
- **`busmora-api` checks:**
  - `npm run lint`: 0 warnings, 0 errors (60 files)
  - `npm run typecheck`: passed
  - `npm run build`: passed
  - `npx drizzle-kit check`: passed
  - `npm run contracts:check`: passed (`c4bdfd63b45d24269804d53508d7f6636a0d9dfd93ec9f092e2ab9134053877d`)
  - `npm run test:contracts`: 1/1 passed
  - `npm run test:dev-setup`: 3/3 passed
  - `npm test -- --runInBand`: 8 suites, 77 tests passed
  - `NODE_ENV=test npm run test:e2e -- --runInBand`: 6 suites, 48 tests passed
  - `test/jest-integration.json` (`--env-file-if-exists` replaced by sourcing `.env.test` under Node `v20.20.2`): 3 suites, 16 tests passed (including stale-fallback post-expiry `reset` and `?after=` parsing)
  - `git diff --check`: clean
- **`busmora-ai` checks:**
  - `.venv/bin/ruff format --check .`: 92 files formatted
  - `.venv/bin/ruff check .`: passed
  - `.venv/bin/python -m pyright`: 0 errors, 0 warnings
  - `.venv/bin/python -m pytest -q`: 118 passed, 6 integration deselected
  - `.venv/bin/python -m pytest -m integration -q`: 6 passed, 118 deselected
  - `.venv/bin/python scripts/export_contracts.py --check`: `contracts/ is up to date (24 files).`
  - `.venv/bin/python scripts/check_contracts_compat.py --base-ref HEAD`: `DBOS and event schemas are additively compatible.`
  - `git diff --check`: clean

| Criterion | Final local evidence |
|---|---|
| AC1 — fast acknowledgement | Five real HTTP requests: `23.51–60.29 ms` (`< 2s`) |
| AC2 — worker recovery | `SIGKILL`/restart of both `ai-agent` and `workers-workflows`; run completes once |
| AC3 — replay/reset | Live HTTP SSE, `Last-Event-ID` / `?after=` replay, `MAXLEN` `reset`, and stale-fallback post-expiry `reset` |
| AC4 — contracts | Pydantic/Ajv rejection, `contracts:check`, `test:contracts`, `export_contracts.py --check`, and `check_contracts_compat.py` |
| AC5 — measured timings | Raw samples recorded above and in [evidence/atomic-acceptance.json](evidence/atomic-acceptance.json) |
| AC6 — transactional recovery | Atomic commit, rollback on/after enqueue, `SIGKILL` before/after commit, offline workers, deterministic identity, one terminal write |
| AC7 — safe envelopes/history | Versioned payloads/snapshots (`v1`), terminal/unknown error envelopes, 60s asymmetric JWT boundary, history/payload canary checks |

---

## Open questions, limitations and delivery

1. **Staging remains pending** under the agreed Q7/Q12 deferral until staging infrastructure is provisioned. The original Jira completion evidence asks for Week-2 staging; no cloud deployment is claimed.
2. **Delivery PRs (target `epic/P1-E01-delivery-base-and-early-evidence`):**
   - `busmora-api`: https://github.com/mohamed-hossam1/busmora-api/pull/4 (`4be5005`)
   - `busmora-ai`: https://github.com/engakhattab/busmora-ai/pull/9 (`4f85483`)
   - `busmora-docs`: https://github.com/mohamed-hossam1/busmora-docs/pull/25 (`031721b`)
   - Merge order: merge `busmora-ai` contracts/workers before or alongside `busmora-api`.
3. **Jira `KAN-13` AC6 text** still describes the earlier reconciliation mechanism and legacy Temporal wording pending engineer review/update; no remote Jira mutation was executed.
4. **Operational constraints:** first boot on an empty DBOS system database initializes SDK migrations through `api-workflows` before concurrent Python worker startup. End-user auth, real LLM calls, business Tasks, and Canvas UI remain out of scope and stub routes/workflows are disabled in `production`.
