# KAN-10 Composio spike — runbook

Throwaway, dependency-isolated sandbox (git-ignored via `scratch/`). Not product code.
Canonical record: `busmora-docs/Vault/02 - Tasks/KAN-10/Task.md`.

```powershell
cd D:\Busmora\busmora-ai\scratch\benchmarks\KAN-10
uv sync                       # composio==0.35.1, isolated .venv
copy .env.example .env        # fill COMPOSIO_API_KEY yourself; never commit
```

| Step | Command | Writes to Facebook? |
|---|---|---|
| 1 Versions + tool schemas | `uv run python spike.py preflight` | No |
| 2 Managed auth config (once) | `uv run python spike.py setup-auth-config` → put id in `.env` | No |
| 3 Connect (owner opens link in own browser) | `uv run python spike.py connect` | No |
| 4 Page selection | `uv run python spike.py pages` | No |
| 5 Safe-response probes | `uv run python spike.py negative --label baseline` | No |
| 6 Text/link post | `uv run python spike.py publish text --page-id <id> --message "..." --link <url>` (dry run) then add `--yes` | **Yes** |
| 7 Test image | `uv run python spike.py make-image` | No |
| 8 Single-image post | `uv run python spike.py publish image --page-id <id> --message "..."` (dry run) then `--yes` | **Yes** |
| 9 Read-back | `uv run python spike.py readback --post-id <page_post> --page-id <id> --marker "#kan10spike <attempt>"` | No |
| 10 Uncertain outcome | `uv run python spike.py reconcile --attempt-id <attempt>` | No |
| 11 Revocation | Owner removes the app in Facebook Business integrations, then `status`, `pages`, `negative --label after-revocation` | No |

Rules: run each `--yes` only after the owner approves the exact dry-run text. Never re-run a publish whose
state is `dispatching` or `uncertain`; the harness refuses it. Only `out/redacted/` may be copied to evidence,
and only after a manual review.
