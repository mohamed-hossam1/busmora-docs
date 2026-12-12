# T05 — Run the three code repositories locally

This procedure runs the current **provisional DBOS** backend foundation plus the web shell. It does not settle the production workflow-engine decision. Keep `busmora-api`, `busmora-ai`, and `busmora-web` as sibling repositories. Use the local-only credentials in the API and AI `.env.example` files; the web needs a separate ignored `.env.local`. Never commit a real environment file.

## Prerequisites

- Node.js 24.15 or later and npm for `busmora-api`.
- Bun 1.3.14 for `busmora-web` (the version in its `package.json`).
- uv 0.13.8 or later, Docker Desktop/Engine with Compose v2, and Git for `busmora-ai`. `uv` obtains Python 3.13 from its project configuration.
- Free local ports 3000 (API), 3001 (web), 5434/5435 (API PostgreSQL), 5436 (AI PostgreSQL), 6333/6334 (Qdrant), 6379 (Redis), and 9000/9001 (object storage).

Run these commands from the workspace containing the three sibling directories. On Windows, open a separate CMD terminal for each long-running role; the commands below work in CMD. On macOS/Linux, use separate shell terminals with their platform's executable names. If an older Windows terminal cannot find Docker after installation, start a fresh terminal or add `%LOCALAPPDATA%\Programs\DockerDesktop\resources\bin` to that terminal's `PATH`.

## Prepare stores and locked dependencies

1. In `busmora-api`: run `npm.cmd ci`, then `npm.cmd run pg:init` (use `npm` on macOS/Linux). The initializer creates ignored `.env` if needed, starts its development and test PostgreSQL containers, creates the dedicated `busmora_dbos` database, and checks connectivity. In `.env`, set `FRONTEND_ORIGIN=http://localhost:3001`. Keep `PORT=3000`, `DATABASE_URL` pointing to `busmora_dev` on port 5434, and the other local-only database URLs created by the initializer.
2. In `busmora-ai`: run `uv sync --extra crawl --locked` and `uv run scrapling install`. Create ignored `.env` from `.env.example` if it does not exist (`if not exist .env copy .env.example .env` in Windows CMD; `cp .env.example .env` on macOS/Linux). In that `.env`, set `BUSMORA_AI_DBOS__SYSTEM_DATABASE_URL=postgresql://busmora:busmora_dev_password@127.0.0.1:5434/busmora_dbos`, matching the local-only API Compose database. Do not point this at the separate AI PostgreSQL database on port 5436. If port 6379 is free, run `uv run busmora-ai-qdrant-init` to start the AI stores and check the DBOS integration test. If Memurai already owns port 6379 on Windows, use the alternative below instead.
3. In `busmora-web`: run `bun.cmd install --frozen-lockfile` on Windows (or `bun` on macOS/Linux). Create ignored `.env.local` with `NEXT_PUBLIC_API_BASE_URL=http://127.0.0.1:3000`. This URL is built into browser code; use the actual API origin when building a deployed version.

### Windows when Memurai already owns port 6379

The normal AI initializer starts a Docker Redis container on port 6379. If a local Memurai service already listens there, keep that service running and do not start a second Redis server. Verify Memurai responds to `PING`, then from `busmora-ai` run:

```cmd
docker compose -f deploy/docker-compose.dev.yml up -d --wait postgres qdrant object-storage object-storage-init
uv run pytest -m integration
```

The AI `.env` example points at `redis://127.0.0.1:6379/0`, so Memurai supplies that local endpoint. The integration test checks the shared DBOS database by running a durable workflow. Each AI worker separately probes its configured stores during startup; confirm those checks and `worker_ready` in its log. Do not claim the Compose Redis container is running in this mode. If Redis is not already available on port 6379, use the normal initializer instead.

The public OpenAPI source is `busmora-api/contracts/api/openapi.json` at its published API commit. After that API change is merged, copy the exact file into `busmora-web/contracts/api/openapi.json`, record the immutable API commit in the task record, and run `bun run api:generate` followed by `bun run api:check` in the web repository. For local API compatibility checks, install the pinned `oasdiff` **v1.43.0** release for your platform and make its executable available as `oasdiff` on `PATH` or through `OASDIFF_BIN`; then run `npm run contract:check` in the API repository. API CI installs the Linux release with a verified checksum and runs this command automatically.

## Start the roles

Start each command in its own terminal and leave it running:

| Repository | Command | Role |
|---|---|---|
| `busmora-api` | `npm.cmd run start:dev` | `api-http` on port 3000 |
| `busmora-api` | `npm.cmd run build` then `npm.cmd run start:workflows` | `api-workflows` on the shared DBOS database |
| `busmora-ai` | `uv run busmora-ai-http` | `ai-http` on port 8100 |
| `busmora-ai` | `uv run busmora-ai-agent` | `ai-agent` |
| `busmora-ai` | `uv run --extra crawl busmora-ai-crawl` | `ai-crawl` |
| `busmora-ai` | `uv run busmora-workers-workflows` | `workers-workflows` |
| `busmora-ai` | `uv run busmora-workers-publish` | `workers-publish` |
| `busmora-web` | `bun.cmd run dev --port 3001` | web |

The API HTTP and AI HTTP processes have health routes. The other five backend roles report their startup and store/queue checks in process logs; they do not expose invented health ports.

## Verify and stop

1. Request `http://127.0.0.1:3000/health/ready` and `http://127.0.0.1:8100/health/ready`. Both should return HTTP 200 with `status: ready`. If either returns 503, inspect its named store checks and the role's startup output.
2. Open `http://localhost:3001/en/employee` and `http://localhost:3001/ar/employee`. Each shell should show the translated ready status from the running API. The six destinations remain empty until their business tasks are implemented. Stop the API or PostgreSQL and refresh: the status should report unavailability rather than inventing a ready value.
3. For T05 AC4, have another developer follow this procedure from a fresh checkout and record the actual commands, role readiness and any missing step in the T05 task record. A successful run on one already configured machine is useful evidence but does not complete that reproduction check.
4. Stop the eight running role terminals with Ctrl+C. In `busmora-ai`, run `docker compose -f deploy/docker-compose.dev.yml down`; in `busmora-api`, run `docker compose down` and `docker compose -f docker-compose.test.yml down`. These commands retain local data volumes. Do not add `-v` unless you intend to erase local test data.

For role-specific setup and diagnostics, see each code repository's `README.md`. The active DBOS implementation baseline is documented at the top of [System Architecture](../../../../../core/SYSTEM-ARCHITECTURE.md), while older Temporal references in the execution contract and decision registry remain to be reconciled.
