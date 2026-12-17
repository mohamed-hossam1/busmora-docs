# KAN-8 — Backend runs locally with automated checks

> **Setup decision updated, 15 December 2026.** The application database hosts the `dbos` schema. All DBOS roles connect to that database using scoped credentials. Transactional enqueue shares the domain transaction. The former `busmora_dbos` setup is superseded. Drain or migrate existing workflows before switching and retain old history as required. See [benchmark decision](benchmark.md).


- Jira: [KAN-8](https://ammaralaa470.atlassian.net/browse/KAN-8) · Last verified status: **In Review**, 2026-12-07
- Business capability: None (technical foundation)

## Acceptance criteria and plan

### Acceptance criteria

1. A second team member can start the backend process roles and stores on a clean machine by following the documented procedure.
2. Each process role reports liveness and whether it can reach the stores it is allowed to use. Worker readiness may use process/queue checks; it does not require an HTTP endpoint on each worker.
3. Failing checks block a proposed change from merging in both `busmora-api` and `busmora-ai`; passing checks allow it.
4. At least one example test runs in each language runtime in CI.
5. Repositories contain no real secrets, and local secret setup is documented.
6. The backend skeleton is deployed to access-controlled bootstrap staging and real health/store checks are recorded in the Week-1 record.
7. Dependency versions are locked; all seven backend roles have documented readiness probes; CI runs lint, type checks, tests and builds with named module/schema ownership.

### Agreed direction

- Use the existing `busmora-ai` `chore/foundation-setup` work as the baseline, as requested, and align role ownership and instructions with the current canonical BusMora docs.
- Keep the work scoped to `busmora-api`, `busmora-ai`, and this task record. `busmora-web` is outside KAN-8.
- Use API Jest + Supertest; AI pytest + pytest-asyncio + Temporal's testing environment; Ruff and strict Pyright; `oasdiff` for contract compatibility; and k6 for load testing.
- Defer AWS/staging wiring as requested. Complete local and CI work and record AC6 as pending; no deployment provider or credentials are required for the remaining acceptance criteria.
- Leave all changes uncommitted and do not push.

### Implementation plan

1. Reconcile the AI foundation branch's role boundaries with the current seven-role contract: API owns `api-http` and `api-activities`; AI/workers owns `workers-workflows`, `workers-publish`, `ai-http`, `ai-agent`, and `ai-crawl`.
2. Establish a clean-machine local startup path for the approved stores and all seven backend roles, with HTTP health routes for HTTP roles, startup/queue checks for workers, and secrets supplied via ignored local environment files.
3. Add or align locked dependencies and PR CI in API and AI for lint, type checks, tests, contracts, and builds; document required branch checks.
4. Run the repository checks that apply, update this record with actual outcomes, and leave staging evidence pending if no target/access is provided.

## Decisions

- **Repo state:** `busmora-api`, `busmora-web`, and `busmora-docs` exist on GitHub. `busmora-ai` has an empty `main` and the existing foundation setup on `origin/chore/foundation-setup`; that branch has no PR. The engineer directed that the foundation branch be used.
- **Canonical constraints:** `busmora-docs/core/SYSTEM-ARCHITECTURE.md` §2.4, §4.3 and §4.9; `core/BACKEND-TECHNICAL-DESIGN.md`; `planning/11-execution-contract.md`; `Vault/01 - Rules/Task Lifecycle Protocol.md`; and the repository `AGENTS.md` files govern this work.
- **Role ownership:** Current execution contract puts Python workers in `busmora-ai`; the AI branch's README currently says workflow/publish roles belong in `busmora-api`, so it will be corrected to match the current docs.
- **Test tooling:** The engineer accepted the recommended set above. The API already uses Jest and Supertest; the AI foundation branch already uses pytest, pytest-asyncio, Ruff and strict Pyright. Official references: [Jest](https://jestjs.io/docs/getting-started), [NestJS testing](https://docs.nestjs.com/fundamentals/testing), [pytest](https://pytest.org/en/stable/getting-started.html), [Temporal Python testing](https://python.temporal.io/temporalio.testing.html), and [k6](https://grafana.com/docs/k6/latest/using-k6/).
- **Staging:** OD-16 leaves provider/runtime and staging access open in the canonical docs. No provider/project/credentials are recorded yet; AC6 is pending until a target is supplied and exercised.
- **Staging scope update:** The engineer explicitly directed us to leave AWS wiring for now. No AWS/provider work is part of this implementation; AC6 remains pending.
- **Merge enforcement:** CI workflows can be added in code, but repository-level required-check rules are external settings. GitHub currently reports read-only access for the API and AI repositories, so enforcement cannot be confirmed or configured from this session.

## Changes and verification

Jira transitioned to **In Progress** immediately before implementation tests/code, as required by the task lifecycle protocol.

| Acceptance criterion | Evidence/check | Result |
|---|---|---|
| AC1 — clean-machine local startup | API and AI READMEs document both store initializers, local secrets, and all seven roles. API/AI stores were healthy. All seven processes ran together locally; both HTTP roles returned readiness HTTP 200, and all five Temporal workers passed startup probes. | Verified locally; API HTTP used a temporary alternate port because port 3000 was occupied by another local app |
| AC2 — liveness/readiness | HTTP roles expose liveness and dependency readiness. Worker roles run startup probes for their allowed stores and Temporal before polling; container liveness is process-based. | Implemented; API HTTP health e2e passed (3 tests), AI HTTP readiness returned 200, and all five worker startup probes passed locally |
| AC3 — failing checks block merge | New API and existing AI GitHub Actions workflows run required code checks on PRs. Repository branch-protection rules cannot be configured or verified with the connected read-only GitHub access. | CI added/aligned; required-check setting pending repository admin |
| AC4 — example tests in each language | API Jest/Supertest suite; AI pytest/pytest-asyncio suite including Temporal activity test environment. | API 68 unit tests passed; AI 59 unit tests and 2 integration tests passed |
| AC5 — no committed secrets and local setup documented | `.env` and `.env.test` are ignored; examples contain local-only values. | Documented and checked in the worktree |
| AC6 — private bootstrap staging and evidence | AWS wiring was explicitly deferred by the engineer. | Pending by instruction |
| AC7 — locked dependencies, seven roles, checks, ownership | API `package-lock.json` with Node 24 requirement; AI `uv.lock`. API CI lint/typecheck/tests/e2e/build; AI CI format/lint/Pyright/pytest/contracts/compatibility/load/integration/images. Role readiness and module/schema ownership are documented. | Implemented; repository settings still need required CI checks, and the new CI workflow run remains pending |

### Verification outcomes

| Repository | Command/check | Outcome |
|---|---|---|
| API | `npm run lint`, `npm run typecheck`, `npm run build` | Passed |
| API | `npm ci --no-audit --no-fund` (Node 24.19.0) | Passed from the updated `package-lock.json` |
| API | `NODE_ENV=test npm run test -- --runInBand` | 68 tests passed |
| API | `NODE_ENV=test PORT=3000 FRONTEND_ORIGIN=http://localhost:3000 TEST_DATABASE_URL=<local test URL> npm run test:e2e -- --runInBand --testPathPatterns=health.e2e-spec.ts` | 3 tests passed. Required test-only env values were supplied explicitly. |
| API | `npm run test:dev-setup` | 3 initializer tests passed: creates `.env`, preserves existing values while filling missing settings, rejects remote database URLs |
| API | `npm run pg:init` | Development and test Postgres containers healthy; `SELECT 1` passed; database integration suite passed (3 tests). No Drizzle migrations exist yet, so none were applied. |
| API | Full `NODE_ENV=test npm run test:e2e -- --runInBand` | Not fully green locally: existing app/Swagger e2e tests could not connect to PostgreSQL on `127.0.0.1:5435`; CI now provides a PostgreSQL service. |
| AI | `ruff format --check`, `ruff check`, strict Pyright, full unit `pytest`, contracts `--check` | Passed: 59 tests, 2 integration tests deselected; no lint/type errors; contracts current (10 generated files). |
| AI | All seven backend processes started against the local stores and Temporal service | Passed: API and AI HTTP readiness returned 200; API activities and all four Python workers passed startup checks. Processes stopped after the smoke check. |
| AI | CI compatibility/load checks | Added `oasdiff` OpenAPI breaking-change comparison and a k6 readiness load check; GitHub workflow execution is pending. |
| AI | Qdrant initializer and integration suite | Local Qdrant/store stack started; integration suite passed (2 tests). The machine's `uv` is 0.13.6 (project requires >=0.13.8), so this session invoked the entrypoint through the project Python interpreter. The local bootstrap SQL grant and host port collision were corrected; AI Postgres binds to `127.0.0.1:5436`. |
| AI | Initializer-specific checks | 4 Qdrant initializer unit tests passed; Ruff and strict Pyright passed. |

## Delivery

API local commit `93ae4e7` (`feat(KAN-8): bootstrap local API backend`) and AI local commit `6f1e6f8` (`feat(KAN-8): align AI workers and local checks`) were created on `codex/KAN-8-backend-bootstrap`. Pushes to `mohamed-hossam1/busmora-api` and `engakhattab/busmora-ai` were rejected with HTTP 403 for account `am-mar7`; neither remote branch nor code PR exists. Docs commit `6118563` (`docs(KAN-8): record verification and delivery state`) was pushed to `mohamed-hossam1/busmora-docs`; draft [PR #15](https://github.com/mohamed-hossam1/busmora-docs/pull/15) is open. Jira transitioned to **In Review** after that PR opened. API/AI PRs remain pending repository write access. This post-PR receipt update is local and uncommitted because it requires a follow-up docs commit. Required-check branch settings still need repository-admin verification, the new CI jobs need a workflow run, and AC6 staging remains deferred by instruction. Task completion is separate from Jira Done; staging and merge evidence are required before closure.
