# KAN-10 — P1-E01-T03 Composio OAuth publishing spike and operational ownership

- Jira: [KAN-10](https://ammaralaa470.atlassian.net/browse/KAN-10) · Last verified status: **In Review**, 2026-12-08 18:15:50 +02:00 (see Delivery). Earlier: In Progress at 17:57:21 +02:00 (id 21). That transition came after the spike work had started, because the Atlassian connector was disconnected at the start.
- Business capability: None (technical spike; no feature folder)
- Epic: KAN-1 (P1-E01). Task branch `feature/P1-E01-T03-composio-oauth-publishing-spike-and-operational-ownership` → target `epic/P1-E01-delivery-base-and-early-evidence` in `busmora-docs` and `busmora-ai`. Both epic branches were created locally from `origin/main` on 2026-12-08 and are not pushed yet.

## Acceptance criteria and plan

### Acceptance criteria (from Jira / [planning/04](../../../planning/04-tasks-phase-1.md))

1. The spike record specifies the owner-authorized Composio Managed OAuth flow for text/link and single-image publishing, without Meta App Review / Tester Mode or browser-session automation.
2. An authorized test publication records destination, post identity or permalink, image attachment verification (`FR-31`), and visible read-back; OAuth tokens and secrets are absent from evidence.
3. Permission revocation, token expiry, invalid Page selection, and ambiguous publication each have a defined safe response.
4. `workers-publish` alone may dereference/decrypt connection secrets; workspace isolation and disconnect invalidation are specified.
5. Operational activities have named owners; company setup, payment administration and optional bilingual feedback proceed in parallel.
6. The four people's skills and weekly assignments are mapped against the AI-assisted human-effort envelope.
7. Findings enter the Week-1 dogfooding record and T07 imports them into the ledger.
8. Composio account/Page identity checks and rate-limit / idempotency boundaries are documented per [file 11](../../../planning/11-execution-contract.md#composio-managed-oauth-safety).
9. The record distinguishes a definite pre-submit failure from an unknown result and defines the no-resend, cancellation and lazy-reconnect contracts. Package versions and verified `FACEBOOK_*` tool actions are reproducible.

Out of scope: product connection code (T19), scheduled dispatch (T35), production hardening (T38).

### Implementation plan (approved 2026-12-08)

1. Branches as above. Add `scratch/` to the `busmora-ai` `.gitignore`. This is the only tracked change in that repository; product manifests and lockfiles are untouched.
2. Isolated sandbox `busmora-ai/scratch/benchmarks/KAN-10/` (own `pyproject.toml`/`uv.lock`/`.venv`) with harness `spike.py`. A sanitized copy is in [evidence/harness/](evidence/harness/).
3. Live run by the owner, step by step, with explicit approval before each publish (runbook below): preflight → managed auth config → Connect Link opened by the owner in their own browser → Page list → safe-response probes → text/link post → single-image post → read-back → revocation probe.
4. Copy only manually reviewed `out/redacted/` files into `evidence/` and fill the AC2 evidence table.
5. Contract sections below (AC1, AC3, AC4, AC8, AC9), ownership tables (AC5–AC6), Week-1 findings (AC7).

### Defaults adopted for open questions (engineer approved the plan without answering them; confirm or override)

| # | Question | Default applied |
|---|---|---|
| Q1 | Composio project / API key | Team Composio project; key only in the ignored sandbox `.env`, entered by the engineer |
| Q2 | Facebook account / Page | Dedicated test Page owned by the engineer; the authorizer's Meta developer-app role is recorded (affects AC-30 inference) |
| Q3 | Deprecated `FACEBOOK_GET_USER_PAGES` | Harness calls both; recommend `FACEBOOK_LIST_MANAGED_PAGES`. Updating the canonical docs' wording is a separate docs change |
| Q4 | Image source | Local file uploaded through Composio's file upload (`photo`), not a public URL |
| Q5 | Test posts after evidence | Kept until review; deleted only with explicit engineer approval (irreversible) |
| Q6 | KMS | Inventory and envelope design specified, not built (no KMS provider yet, OD-16) |
| Q7 | Names for A–D and ops owners | **Answered** 2026-12-08 (see AC5/AC6) |
| Q8 | `busmora-ai` delivery | `.gitignore` change on the task branch in `busmora-ai` |

## Decisions

### Constraints and sources

- [planning/11-execution-contract.md](../../../planning/11-execution-contract.md) §Publishing through Composio Managed OAuth, §Composio Managed OAuth safety, §Duplicate prevention and cancellation boundary, §Dashboard lazy Reconnect, §Approved image integrity, §Week 1 completion contract.
- [core/SYSTEM-ARCHITECTURE.md](../../../core/SYSTEM-ARCHITECTURE.md) §4.3 (`workers-publish`: no DB access), §4.6, §4.7 (OAuth credentials decrypted only in `workers-publish`), §4.8, ADR-005, ADR-018, R-01/R-02.
- Python sandbox matches `busmora-ai` runtime: Python 3.13, `uv` 0.13.8.

### Findings (documented vs. observed)

| # | Finding | Source / type | Consequence |
|---|---|---|---|
| F1 | Latest stable `composio` is **0.35.1** (requires Python ≥3.11,<3.16); `1.0.0.devN` pre-releases are being published daily | PyPI, 2026-12-08 (observed) | Pin `composio==0.35.1` for the spike; T38 re-pins deliberately and does not adopt 1.0 dev builds |
| F2 | Facebook toolkit version `20261207_00`; direct `tools.execute` **requires** a pinned toolkit version (`ToolVersionRequiredError` for `latest`) | Composio docs + SDK source `core/models/tools.py` (observed in code) | Toolkit version is part of the reproducible manifest; workers must pin it |
| F3 | **`FACEBOOK_GET_USER_PAGES` is deprecated** (`is_deprecated: true` in the live schema) but still executes; replacement `FACEBOOK_LIST_MANAGED_PAGES` returns the same Page | Observed live 2026-12-08 (`preflight`, `pages`) | Use `LIST_MANAGED_PAGES`. Conflict with the architecture and execution-contract wording; propose a separate docs update |
| F4 | Publish tools: `FACEBOOK_CREATE_POST` (required `page_id`, `message`; optional `link`, `published`, …) and `FACEBOOK_CREATE_PHOTO_POST` (required `page_id`; `photo`/`media`/`url`, `message`, …). Declared output is generic `{data, error, successful}`. Observed `data`: text `{id: <page>_<post>}`; photo `{id: <photo id>, post_id: <page>_<post>}` | Live schema + live responses 2026-12-08 | The worker extracts the ID defensively (photo: use `post_id`, keep the photo `id`); a success without an ID is `uncertain`, never `published` |
| F9 | **Composio tool output can contain Facebook Page access tokens**: the raw `LIST_MANAGED_PAGES`/`GET_USER_PAGES` response included 3 `EAA…` tokens | Observed live 2026-12-08 (raw file deleted; redacted copy clean) | Corrects the original assumption that BusMora never receives Facebook tokens. `workers-publish` must request explicit `fields=id,name,tasks`, scrub every tool output before it leaves the activity, and never log or return raw responses |
| F10 | Composio validates `page_id` against the connection's managed Pages **before** calling Graph ("…was not found in your managed pages…"), with no Graph error code | Observed live (`negative --label baseline`) | Classified as a definite pre-submit failure (harness updated after the first run had conservatively labelled it `uncertain`) |
| F11 | The granted permissions on the managed connection also include `ads_management`, `ads_read`, `email`, `read_insights`, `pages_messaging` | Observed live (`FACEBOOK_LIST_PERMISSIONS`) | Broader than publishing needs; narrowing scopes on the auth config goes to T19/T38 |
| F12 | **After the owner removed the app in Facebook Business integrations, Composio still reported the connected account `ACTIVE`** (`status_reason: null`, `updated_at` unchanged). Every Graph call failed with `OAuthException` code 190 / subcode 458 ("user has not authorized application …"). `FACEBOOK_LIST_PERMISSIONS` returned only a generic "Facebook rejected the request…" with no code | Observed live 2026-12-08 15:49 UTC (`status`, `pages`, `negative --label after-revocation`) | Composio connection status is **not** a revocation signal. Health and dispatch pre-checks must call Graph (Page list) and map 190/458 to `reconnect_needed`. Generic messages without a code must not be relied on |
| F13 | The Composio-managed Meta app ID (`906793271469061`, from the 458 error) is different from the engineer's own Meta app ("Busmora", Administrator role, development mode) | Observed live + engineer's developers.facebook.com screenshot | The authorizing account has **no role on the authorizing app**, so the publication did not depend on App Review / Tester Mode for that app. Caveat: the account does hold a developer role on another app; T63's ordinary-owner production evidence should still use an account with no Meta developer role |
| F5 | `tools.execute` uses a `max_retries=0` client because "the backend does not deduplicate executions"; reads keep 2 retries; default timeout 60 s read / 5 s connect | SDK source `composio/client/__init__.py` `without_retries` (observed in code) | No external idempotency key exists. BusMora's durable claim per `postVersionId` is the only duplicate guard; never wrap the publish activity in retries |
| F6 | Managed-OAuth connections use `connected_accounts.link()` (Connect Link); `initiate()` is rejected for Composio-managed OAuth | Composio docs (documented) | T19 uses Connect Link + callback; harness uses `link()` |
| F7 | Local image upload goes to a Composio presigned S3 location before the tool runs (`FileUploadable.from_path`) | SDK source `core/models/_files.py` (observed in code) | Approved image bytes transit and persist at Composio; T47 must account for this third-party copy (retention/deletion) |
| F8 | Default Composio Facebook scopes include `pages_manage_posts`, `pages_read_engagement`, `pages_show_list`, `business_management` and also messaging/insights scopes. Meta App Review applies to users without a role on the **app**, and with managed auth that app is Composio's | Composio docs (documented) | AC-30 inference only holds if the spike authorizer has no role on Composio's Meta app (expected) and preferably no Meta developer role at all; record who authorized. Narrowing scopes on the auth config is a T19/T38 decision |

Alternatives considered: direct Graph API with own Meta app (rejected by D-54: needs App Review); browser-session publishing (forbidden); `FACEBOOK_CREATE_MULTI_PHOTO_POST` (out of scope, single image only); public-URL image (rejected for T47's no-arbitrary-URL rule).

### AC1 — Owner-authorized flow (specified)

1. A BusMora operator creates **one Composio-managed Facebook auth config** (`use_composio_managed_auth`). No own Meta app, no App Review, no Tester Mode.
2. For a workspace connection, the server creates a **Connect Link** (`connected_accounts.link(user_id=<opaque per-workspace-connection id>, auth_config_id)`). The owner opens it in **their own browser** and authorizes Facebook. Nothing is automated, and BusMora never sees the Facebook password or token.
3. The connection becomes `ACTIVE`. `workers-publish` lists managed Pages (`FACEBOOK_LIST_MANAGED_PAGES`) and the owner selects one. The Page ID plus the `CREATE_CONTENT` task is checked.
4. Text/link: `FACEBOOK_CREATE_POST {page_id, message, link?, published: true}`. Single image: upload the approved bytes, then `FACEBOOK_CREATE_PHOTO_POST {page_id, message, photo}`.
5. Read-back: `FACEBOOK_GET_POST {post_id, fields: id,message,permalink_url,from,is_published,attachments{…}}` confirms destination, content marker, permalink and photo attachment.

### AC3 / AC9 — Safe-response matrix

| Case | Detection | Classification | Safe response |
|---|---|---|---|
| Unpinned toolkit version, schema/validation error, Page not in managed list, missing `CREATE_CONTENT`, image digest mismatch, connection not `ACTIVE`, stale `authorizationGeneration` | Before the publish call | **Definite pre-submit failure** | Nothing sent. Fix and retry is allowed only with this durable proof |
| Token expired / invalid (Graph 190, 102, 46x) | `successful=false` with a Graph auth error | Definite failure → `reconnect_needed` | Pause the connection's queue, notify, lazy `Reconnect`; never auto-restart the publish |
| Permission revoked (Graph 10, 200, 299) or connection disabled | Graph permission error / Composio account status | Definite failure → `reconnect_needed` | Same; reconnection never revives an attempt whose generation was invalidated |
| Invalid Page selection | Pre-check against managed Pages; Graph 100/803 on call | Definite pre-submit failure (pre-check) or definite failure | Hold the Post; owner re-selects the Page; new approval if the destination changes |
| Rate limited (Graph 4, 17, 32, 613; HTTP 429) | Graph error on the publish call | Definite failure → `held` | No automatic resend of the publish; release only through the scheduler after backoff with fresh rechecks |
| Timeout, connection lost, worker crash after dispatch starts, 5xx, unknown error shape, success without post ID | Any exception after the attempt record is written | **`uncertain`** | Hold the Post. **No resend**, ever, by retry, reset or replacement worker. Read-only reconciliation (T39) through Page history, using the durable marker/identity. Absence from history is not proof of non-publication; more than one match is ambiguous and stays held |
| Success with post ID | `successful=true` with `id`/`post_id` | `submitted` | Read-back required before `published` |

**No-resend contract:** the attempt is recorded durably before the call (journal `state=dispatching`). A logical publication (workspace, Post, `postVersionId`, Page, content/media digest, `authorizationGeneration`) is dispatched at most once. Only a durably proven pre-submit failure permits another dispatch. The harness enforces this: a second `publish` for the same logical key is refused unless the previous state was a pre-submit failure.

**Cancellation:** before the dispatch minute, cancellation cancels or supersedes the scheduled dispatch hold with zero Facebook side effects. After dispatch is authorized, cancellation is a stop request. The Post shows `cancelled` only if no submission is established; otherwise it shows verified `published` or `uncertain`. Retraction is never claimed.

**Lazy reconnect:** auth/permission failures record `reconnect_needed` idempotently and expose `Reconnect`. Reconnect is a new single-use Connect Link bound to user, workspace, connection and expected `authorizationGeneration`. On success, `workers-publish` re-verifies the Page and the API commits only if the generation is still current. Disconnect or reconnect advances the generation and invalidates queued attempts.

### AC4 — Credential boundary and KMS inventory (specified, not built)

| Item | Secret? | Held by | Storage | Never in |
|---|---|---|---|---|
| Composio project API key | Yes | `workers-publish` only (runtime secret) | Secrets store | Code, DB tables, prompts, Langfuse, logs, `ai-*` roles |
| Composio auth-config ID | Sensitive config | `workers-publish`, `api` (to create Connect Links) | Config / secrets store | Evidence, logs |
| Composio connected-account ID / per-connection `user_id` (the connection reference) | **Yes**: it lets a holder of the API key act on the Page | Encrypted by `api` (KMS envelope); decrypted only in `workers-publish` memory | Postgres as KMS ciphertext + key version, scoped to workspace + connection + `authorizationGeneration` | Plaintext anywhere; `ai-http`, `ai-agent`, `ai-crawl` |
| Facebook user/Page access tokens | Yes | Composio holds them. **They can appear in tool output (F9)**, so only `workers-publish` may ever see them, transiently in memory | Never stored by BusMora | Everywhere else in BusMora; `workers-publish` requests explicit fields and scrubs every tool output; the harness redacts any `EAA…` value |
| Page ID, post ID, permalink | No (publication evidence) | `api` | Postgres | n/a |
| Connect Link URL | Short-lived bearer | Owner's browser | Not stored | Logs, evidence |

Workspace isolation: one Composio `user_id` per workspace connection, never shared across workspaces. Every dispatch payload carries workspace, connection reference ID, Page, `postVersionId` and `authorizationGeneration`, and `workers-publish` verifies all of them before decrypting. Disconnect revokes or deletes the Composio connected account, advances `authorizationGeneration`, and makes queued attempts under the old generation fail as pre-submit.

### AC8 — Identity, rate-limit and idempotency boundaries

- Identity: before every irreversible call, verify that the connected account is `ACTIVE`, that the Page ID is in `FACEBOOK_LIST_MANAGED_PAGES` with `CREATE_CONTENT`, the workspace ↔ connection binding, `authorizationGeneration`, and the immutable `postVersionId` / content digest.
- Idempotency: **Composio and Graph provide no idempotency key** (F5). Duplicate prevention is BusMora's durable claim and serialization per Post and per Page. A local key is not proof of external idempotency.
- Rate limits: Graph Page/app throttling (codes 4/17/32/613) and Composio HTTP 429. Reads may retry with backoff; the publish call never does. Measured limits: **not measured**. The spike made only 2 publishes and about 20 reads, and hit no throttling. Load and rate behaviour belong to T38/T55; deliberately triggering Page throttling on a real Page was out of scope.

## Changes and verification

Touched:
- `busmora-ai/.gitignore` adds `scratch/` (confirmed with `git check-ignore`).
- `busmora-ai/scratch/benchmarks/KAN-10/` (ignored): `pyproject.toml`, `uv.lock`, `spike.py`, `.env.example`, `README.md`, `assets/kan10-test.png` (generated, 600×315, sha256 `764e5237…6b46ce`).
- `busmora-docs/Vault/02 - Tasks/KAN-10/Task.md` and `evidence/harness/` (sanitized copy of the harness and manifest).

Documentation/spike task: Red/Green is not applicable. Validation is the live spike plus the offline harness checks below.

| Acceptance criterion | Check and command | Red | Green |
|---|---|---|---|
| AC9 versions reproducible | `uv sync` → `composio 0.35.1` imported from the sandbox `.venv`; root `pyproject.toml`/`uv.lock` unchanged (`git status`) | n/a | Passed 2026-12-08 |
| AC3 classification | Offline: Graph 190/200 → `reconnect_needed`; 32/4 → `rate_limited_hold`; 100 → `invalid_request`; unknown → `uncertain` | Found a bug (escaped JSON hid `"code"`, so 32 became `uncertain`) | Fixed and re-run: all as expected |
| AC9 no-resend | Seeded journal `uncertain` attempt, then `publish … --yes` | n/a | Refused with exit 1, "No resend; use `reconcile`" |
| AC2 no secrets in evidence | `redact()` on a sample with `EAA…` token, `ca_…` id, Connect Link, `s3key`, user id | n/a | All redacted; Page/post IDs kept |
| AC1 managed OAuth flow | `setup-auth-config` → `connect` (engineer opened the Connect Link in their own browser) → `pages` | n/a | Auth config `OAUTH2`, `is_composio_managed: true`; connection `ACTIVE`; 1 Page with `CREATE_CONTENT`. No own Meta app, App Review, Tester Mode or browser automation |
| AC3 safe responses (live, non-publishing) | `negative --label baseline` | First run classified Composio's managed-Page rejection as `uncertain` (too conservative) | After fix: unpinned version refused locally (`ToolVersionRequiredError`); invalid Page caught by pre-check; Composio-side Page rejection → `definite_failure:pre_submit_invalid_page` |
| AC2 publication + read-back | `publish text/image --yes` (engineer approved exact content), `readback` | n/a | Both `submitted` → read-back verified (table below) |
| AC9 no-resend (live journal) | Journal `latest_state` for both logical keys | n/a | Both `submitted`; harness would refuse a repeat. (Repeating the actual `publish --yes` command was deliberately not re-run.) |
| AC2 secrets absent | Regex scan (`EAA…`, `lk_`, `ca_`, `ak_`, signed CDN `oh=`, link-shim `h=`) + manual review of `evidence/runs/` | Raw Page-list output contained tokens (F9) | Raw file deleted; evidence clean; signed CDN query and link-shim hash stripped |
| AC3 revocation (live) | Engineer removed the app in Facebook; then `status`, `pages`, `negative --label after-revocation`, publish pre-check | Pre-check first reported `invalid_page_selection` (right outcome, wrong cause) | After fix: Graph 190/458 → `reconnect_needed`; publish pre-check → `definite_failure:pre_submit (page_list_failed -> reconnect_needed)`; no publish call made. Composio status stayed `ACTIVE` (F12) |
| AC3 token expiry | Not observable in a spike | — | Specified only: the same Graph 190 family (subcodes 463/467) → `reconnect_needed` |
| AC5/AC6 | Ownership tables | n/a | Names, A–D mapping and six operational owners recorded (engineer, 2026-12-08); per-person skills and two coordination owners still open |

### AC2 — Publication evidence (live, 2026-12-08, composio 0.35.1, toolkit `20261207_00`, Python 3.13.18)

Destination: Facebook Page **"Love Link"** (`1027528817111527`), the engineer's test Page, which the engineer confirmed before publishing. Both posts were published once each with `published: true`.

| Format | Post ID | Permalink | Read-back | Image attachment (FR-31) | Evidence |
|---|---|---|---|---|---|
| Text/link | `1027528817111527_122133460688988990` | https://www.facebook.com/122133460736988990/posts/122133460688988990 | `from.id` = Page ✔; message incl. marker `#kan10spike d4b587c270e4` ✔; `is_published` ✔; link attachment `share` → `example.com` ✔; created 15:38:20 UTC | n/a | [publish](evidence/runs/20261208T153823Z-publish-text-d4b587c270e4.json), [read-back](evidence/runs/20261208T153831Z-readback-122133460688988990.json) |
| Single image | `1027528817111527_122133460784988990` (photo `122133460766988990`) | https://www.facebook.com/122133460736988990/posts/122133460784988990 | `from.id` = Page ✔; marker `#kan10spike 1805774bee1b` ✔; `is_published` ✔; created 15:38:44 UTC | attachment `type=photo`, `target.id` = returned photo ID ✔, 600×315 = uploaded dimensions ✔ (source sha256 `764e5237…6b46ce`; Facebook re-encodes, so byte equality is not expected) | [publish](evidence/runs/20261208T153847Z-publish-image-1805774bee1b.json), [read-back](evidence/runs/20261208T153858Z-readback-122133460784988990.json) |

Attempt journal: [attempts.jsonl](evidence/runs/attempts.jsonl) (`dispatching` written before each call, then `submitted`). The engineer will remove both test posts manually; the permalinks above will then stop resolving, and the read-back JSON remains the evidence.

### AC5 — Operational ownership (engineer, 2026-12-08)

| Activity | Owner | Runs in parallel? | When |
|---|---|---|---|
| Company setup / registration | **Mohammed Hossam** | Yes, not a delivery gate | Ongoing |
| Payment administration (Composio, LLM, cloud billing) | **Abdelrahman Emad** | Yes, not a delivery gate | Ongoing |
| Progressive infrastructure provisioning (bootstrap T01–T04, model access T08, managed staging T12, Composio Managed OAuth T19, production T60) | **Ammar Alaa** | Yes, in the consuming task's week | Weeks 1, 2, 3–4, 5–6, 13–14 |
| Weekly staging deploy and team dogfooding record | **Ammar Alaa** | — | End of every week |
| Client validation sessions | **Abdelrahman Mohammed** | — | Weekly from Week 1 (labelled separately from dogfooding) |
| Optional external bilingual (AR/EN) feedback | **Mohammed Hossam** | Yes, never blocks core work | As available |
| Composio project / auth-config administration and key rotation | Not named by the engineer; defaults to the T03 integration lead (Abdelrahman Mohammed) until confirmed | — | From Week 1 |
| Peer-review and staging-slot assignment; schema-merge and publishing-state coordination | Not named by the engineer (integration owner) | — | Start of each week |

Company setup, payment administration and bilingual feedback each have a different owner from the Week-1 delivery tasks they run alongside, and none of them gates delivery (AC5).

**Reusable asset:** the Composio-managed Facebook auth config created in this spike (`OAUTH2`, `is_composio_managed: true`) is **kept in the team Composio project for reuse in upcoming tasks (T19 onwards)**, at the engineer's request. Its ID lives only in the ignored sandbox `.env`, never in evidence. The spike's connected account was deleted.

### AC6 — Skills and weekly assignment vs. effort envelope

Envelope ([file 11](../../../planning/11-execution-contract.md#ai-assisted-capacity)): 577.4–877 human hours over 64 person-weeks, about 9.0–13.7 h per person-week against a 20 h allocation. Week 1 placeholders: A → T01, B → T02, **C → T03** (18 h baseline means 3.6–6 h human at 5×–3×, plus up to 3 manual-equivalent DoD hours), D → T04. Mapping A–D to real people and strengths is XD-1 ([09](../../../planning/09-risks-overflow-decisions.md)).

Team (engineer, 2026-12-08): **Mohammed Hossam, Abdelrahman Mohammed, Ammar Alaa, Abdelrahman Emad.**

| Placeholder | Week-1 task | Person | Basis | Skills / strengths |
|---|---|---|---|---|
| A | T01 (KAN-8): backend skeletons | Ammar Alaa | Engineer, 2026-12-08 | Not provided |
| B | T02: bilingual web shell | Abdelrahman Emad | Engineer, 2026-12-08 | Not provided |
| C | T03 (KAN-10): Composio publishing spike | Abdelrahman Mohammed | Engineer confirmed, 2026-12-08 | Not provided |
| D | T04: research cases and provider measurements | Mohammed Hossam | Engineer, 2026-12-08 | Not provided |

Week-1 load per person: one delivery task each, plus the operational duties in AC5. Ammar Alaa carries the most (T01 + infrastructure + weekly dogfooding); watch his load against the 20 h allocation. Recording skills/strengths per person is still open, and so is the weekly assignment beyond Week 1, which follows the planning tables by placeholder.

### AC7 — Week-1 dogfooding findings (for T07 import)

- F3: deprecated `FACEBOOK_GET_USER_PAGES` conflicts with the canonical docs' wording.
- F4/F5: no typed post ID and no external idempotency. The safety model rests on BusMora's durable claim.
- F7: image bytes persist at Composio. This is a T47 retention consideration.
- F8/F11: the granted scope set includes ads/messaging/insights.
- F12: revocation is invisible in Composio connection status; only Graph calls reveal it (190/458).
- F13: the authorizer has no role on Composio's Meta app but is an Administrator of the team's own "Busmora" development app. T63 should use an account with no developer role.
- F9: **Composio returns Page access tokens in tool output.** Scrubbing is mandatory in `workers-publish` (T19/T38).
- F10: Composio pre-validates `page_id`; treated as a pre-submit failure.
- Live outcome: managed OAuth connect, Page listing, text/link and single-image publication with read-back, and owner revocation → `reconnect_needed` all verified on 2026-12-08.

### Runbook

See `busmora-ai/scratch/benchmarks/KAN-10/README.md`; a copy is in [evidence/harness/README.md](evidence/harness/README.md). Each `publish --yes` requires the engineer's approval of the exact dry-run content.

## Delivery

Delivered for review on 2026-12-08 (receipts below). Cleanup: the Facebook authorization was revoked by the engineer, and the Composio connected account was deleted at the engineer's request on 2026-12-08 ([evidence](evidence/runs/20261208T155624Z-delete-connected-account.json): 1 deleted, 0 remaining). The Composio-managed auth config is kept on purpose for reuse. The engineer will remove the two test posts manually. Jira moved to In Progress (see header). Open for review (not blocking delivery): per-person skills (AC6), owners for Composio administration and weekly coordination (AC5/AC6), and the separate docs update for F3/F9. Merge dependency: the `busmora-ai` and `busmora-docs` PRs are reviewed together; neither depends on the other at runtime.

| Receipt | Value |
|---|---|
| Epic branches pushed | `epic/P1-E01-delivery-base-and-early-evidence` at `origin/main` in both repos (busmora-ai `d9fcdad`, busmora-docs `9fbc806`) |
| busmora-ai commit / PR | `6e37287` · [engakhattab/busmora-ai#4](https://github.com/engakhattab/busmora-ai/pull/4) → epic branch |
| busmora-docs commit / PR | `8390c49` (+ this receipt update) · [mohamed-hossam1/busmora-docs#18](https://github.com/mohamed-hossam1/busmora-docs/pull/18) → epic branch |
| Jira | **In Review**, 2026-12-08 18:15:50 +02:00 (transition id 31; previous In Progress) |
| Checks | No CI-relevant code changed; validation is the live spike and offline harness checks above. Done only after both PRs merge into the epic branch |
