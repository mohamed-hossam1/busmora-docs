# KAN-11 — P1-E01-T04 — Research source and provider baseline

- Jira: [KAN-11](https://ammaralaa470.atlassian.net/browse/KAN-11) · Epic: `P1-E01` ([KAN-1](https://ammaralaa470.atlassian.net/browse/KAN-1)) · Last verified status: **In Review**, 2026-12-09 (see Delivery)
- Business capability: None (technical Week-1 research baseline; no feature folder per [[01 - Rules/Vault Conventions]])
- Branch & Target: `feature/P1-E01-T04-research-source-and-provider-baseline` → target `epic/P1-E01-delivery-base-and-early-evidence` in `busmora-docs`
- Reviewer (AC6): `mohamed hossam`

---

## Executive Decision Baseline (Reference for `T07`, `T36`, and `ai-crawl`)

> Canonical baseline for **Quick Search**, **Deep Research**, and **Site Crawling (`ai-crawl`)**, plus empirical cost/latency inputs for `T07` resource ceilings. Full data across all **11 external providers** is documented in [[benchmark|benchmark.md]].

### 1. Architecture & Minimal-Code Design Principles

1. **Retrieval Over Black-Box Answers (`FR-28`, `D-33`, `D-55`):** Rather than paying `4–7x` more for external black-box `/answer` or `/research` wrappers that lack workspace/brand context and Langfuse visibility, the platform retrieves clean, authoritative raw sources/text and lets **BusMora LLM (`LiteLLM`)** handle planning, cross-verification, and Arabic/English synthesis under deterministic `D-55` ceilings.
2. **One Shared Page Fetcher (Zero Duplicate Code):** Do not build separate provider fetcher adapters for **Deep Research** (`Selective Extraction`) and **Site Crawling** (`ai-crawl`). Both share **one single `PageFetcher` cascade** (`Local Direct / Scrapling → Exa /contents → Firecrawl /v2/scrape → Browserbase HTML Last Resort`) exposed by `ai-crawl` / shared retrieval module:
   - `extract_url(url)` — single-URL read for Deep Research (HTML + Arabic PDFs).
   - `crawl_site(domain)` — wraps the **same** fetcher + `sitemap`/link discovery + `JSON-LD` extraction + **7-day Redis cache** (`SYSTEM-ARCHITECTURE.md §9.5`).

### 2. Selected Provider Stack (3 Core Components + Last-Resort Emergency)

| Capability | Primary Path | First Fallback | Last Resort (Emergency Only) | Explicitly Rejected / Non-Core |
|---|---|---|---|---|
| **Quick Search** (`SYS §2.2` target: `p95 ≤ 3 s`) | **`Exa /search`** (`lite` `434 ms`/`$0.004` or `auto` `526 ms`/`$0.007`, `userLocation="EG" \| "SA"`, bundled `contents`) + **BusMora LLM synthesis** *(no post-search fetch waterfall)* | **`Brave web_search`** only on Exa API failure (`5xx`/timeout; pass `country="ALL"` for `EG`) | **`Browserbase /v1/search`** (`provider="parallel"` for an independent 3rd index, or `"exa"` if only Exa key is exhausted; capped within `1,000`/mo free tier) | **Serper.dev** (`783` avg chars, `4/10` social top-3, `10` `google.com/goto` redirects), **LangSearch** (no geo/lang → foreign leakage), **Bright Data SERP** (`10%–30%` empty `HTTP 200`), **Tavily Search** (outdated 2020 Facebook post on `EG-AR-01`), **Brave Answers** (`HTTP 402` at `~$0.058/call`), **You.com `/research`** (one-time `$100` credit; eval/oracle use only) |
| **Deep Research — Retrieval Fan-Out** (`SYS §2.2` target: `≤ 5 min`) | **BusMora Planner** fans out to:<br>1. **`Exa /search`** (`auto`/`deep`) for official docs, `.gov` PDFs, companies (`9/10 OfficialTop3`)<br>2. **`Brave news_search`** strictly for recent `7–30d` news (`547–950 ms`, independent Arabic news index) | **`Brave web_search`** if Exa fails mid-run | **`Browserbase /v1/search`** (`provider="parallel"` or `"exa"`) if both Exa and Brave fail, locked under `D-55` | — |
| **Deep Research — Selective Extraction** *(runs only when Search text `< 1,500` clean chars)* | **Shared Fetcher Step 0 → Step 1:**<br>0. **`Local Direct Fetch` / `Scrapling`** (`≤ 3s` timeout, `$0`, SSRF guard)<br>1. **`Exa /contents`** (`livecrawl="fallback"`, `452 ms P50`, `10/10` usable, `2/2` Arabic PDFs, `$0.001/page`) | **`Firecrawl /v2/scrape`** (Cloudflare JS / complex Arabic PDFs only; `9/10` usable, `19.1s P50`, native caps) — or **`Scrapfly`** (`cost_budget`) for WAF HTML only | **`Browserbase /v1/fetch` or Cloud Session** for blocked HTML/JS if all else fails *(exclude `.pdf` — returns `HTTP 400`)* | **Tavily Extract** (`4.08M` raw HTML/GTM noise on `ahram.org.eg`, shallow `958` chars on `cbe.org.eg`; omitting avoids scrubber complexity vs `$1/1k` Exa), **Jina Reader** (`7/10` truly usable after Cloudflare CAPTCHAs on `ahram` & `salla`, `422` timeout on `monshaat`, `8.7s–42.7s`, no balance API), **You.com Extract** (WAF blocked on `cbe.org.eg`) |
| **Site Crawling (`ai-crawl`)** *(Onboarding & Competitor Crawls)* | **`Scrapling`** + `JSON-LD` + **7-day Redis cache** (`D-32`) + SSRF guard via the **Shared Fetcher** | **`Exa /contents`** or **`Firecrawl`** when `Scrapling` hits Cloudflare/WAF | **`Browserbase /v1/fetch` / Cloud Session** for heavy SPA/JS HTML (`D-55` free-quota locked) | **Bright Data Web Unlocker** (requires payment card) |

### 3. Mandatory Engineering Guards (`T36` & `ai-crawl`)

1. **Skip redundant fetches:** Quick Search must never trigger the fetch waterfall (`≤ 3s` SLO). Deep Research skips fetching any URL where `Exa /search` already returned `>= 1,500` clean characters.
2. **Soft-200 Quality Gate:** Never accept `HTTP 200` blindly. Reject Cloudflare/WAF interstitials (`"Just a moment..."`, `"Performing security verification"`, `"The requested URL was rejected"`), `404` pages, snippets `< 400` chars, bloated unparsed HTML (`4.08M` chars), or garbled Arabic PDF encodings (`ERECS.pdf`).
3. **Parallelism, tight local timeouts & SSRF:** Run extraction URLs concurrently (`asyncio`) with a strict `3–4 s` timeout on Step 0 local fetch and block loopback/private/link-local IP ranges (`127.0.0.1`, `169.254.169.254`, `10.0.0.0/8`).
4. **Route PDFs cleanly:** Never pass `.pdf` URLs to `Browserbase /v1/fetch` (`HTTP 400`) or `Scrapfly` (raw Base64 bytes).

### 4. Baseline Quantitative Inputs for `T07` Ceilings

- **Quick Search (`Exa lite/auto`):** `P50 = 434–526 ms` (20q) / `758–1,001 ms` (Top-5); `$0.004–$0.007 / call`; `$10/month` recurring starter credits.
- **Arabic News Fast Path (`Brave news_search`):** `P50 = 547–950 ms`; `$0.005 / call`; `$5/month` recurring (~1,000 calls).
- **Deep Search (`Exa search_deep`):** `P50 = 5.7–9.6 s`; `$0.012 / call`.
- **Selective Extraction (`Exa /contents`):** `P50 = 452 ms`; `$0.001 / page` (per content type). Fallback `Firecrawl /v2/scrape`: `P50 = 19.1 s`.
- **Autonomy & Capping Governance (`AC3` + `D-55` + `NFR-06`):** `Exa` enforces per-key hard budgets (`PATCH /team/api-keys/{id}` → `402`) and `Firecrawl` provides `/v2/credit-usage` + key caps. Because **`Brave`** and **`Browserbase`** lack native pre-call spend-cap APIs (`AC3` non-native), production code must guard every call to them behind deterministic **`D-55` in-app counters/circuit breakers** capped strictly within monthly free quotas.

---

## Acceptance criteria and plan

### Acceptance criteria (`planning/04-tasks-phase-1.md` & Jira `KAN-11`)

1. **AC1 — Fixed queries split by market & language:** Report how many fixed Egypt & Gulf Arabic/English questions returned at least one relevant, accessible source per candidate.
2. **AC2 — Measured cost & latency:** Measure real cost and latency per query (not price lists alone).
3. **AC3 — Pre-call usage capping:** State whether each provider's usage can be capped before a call; mark uncappable providers unsuitable for unbounded autonomous use.
4. **AC4 — Reachability gaps:** List source types that could not be reached (private groups, WAF blocks, PDF encoding defects).
5. **AC5 — Selected path, fallback & trial limits:** Select primary path and fallback with rationale, documenting unpaid trial limits that affected runs.
6. **AC6 — Week-1 evidence pack:** Store versioned questions, provider configurations, usage, and redacted outputs with a named reviewer (`mohamed hossam`).

### Agreed clarifications & execution plan

- **Scope adjustment (agreed 2026-12-09):** `Scrapling` (retained `ai-crawl` adapter per `D-32`) was deferred from live benchmarking by engineer directive and will receive a targeted smoke test under `ai-crawl` implementation. This baseline empirically evaluates **11 external providers** (`Exa`, `You.com`, `Brave`, `Browserbase`, `Firecrawl`, `Tavily`, `LangSearch`, `Scrapfly`, `Bright Data`, `Serper.dev`, plus `Jina Reader` on the 10 extraction targets). Original Arabic benchmark queries and returned Arabic snippets remain in Arabic verbatim.
- **AC3 vs Production Stack reconciliation (agreed 2026-12-09):** Native pre-call capping is recorded factually per AC3. Autonomous execution defaults to capped **Exa**, capped **Firecrawl** (emergency fallback), and local **Direct/Scrapling**, while keeping **Brave** (news/backup) and **Browserbase** (strict emergency last resort) enclosed by deterministic `D-55` in-app ceilings and free monthly quotas.
- **No product code changes:** All experiments executed in git-ignored `scratch/provider-benchmark/`.

---

## Decisions

- **Canonical constraints:**
  - [[../../../../../core/SYSTEM-ARCHITECTURE|SYSTEM-ARCHITECTURE.md]] (§1.3, §2.2, §9.5, §9.10, §11 OD-22, FR-24, FR-27, FR-28, NFR-06)
  - [[../../../../../strategy/decision-registry|decision-registry.md]] (`D-32` Scrapling exclusive to `ai-crawl`, `D-55` fixed per-task ceilings with graceful `partial` stop)
  - [[../../../../../planning/04-tasks-phase-1|04-tasks-phase-1.md]] (`P1-E01-T04`) & [[../../../../../planning/11-execution-contract|11-execution-contract.md]] (Week-1 completion contract)
  - [[01 - Rules/Task Lifecycle Protocol|Task Lifecycle Protocol]] & [[01 - Rules/Vault Conventions|Vault Conventions]]
- **Vault folder path (engineer-directed):** Stored under `Vault/02 - Tasks/P1/E01/T04-Research source and provider baseline/`.
- **API quirks discovered during benchmarking (for `T36` & `ai-crawl` adapters):**
  - **Brave Web/News:** Rejects `country="EG"` (`HTTP 422`); pass `country="ALL"` with `search_lang="ar"`. `Brave Answers` with `enable_research=True` requires `stream=True` and forbids `enable_citations=True` (`HTTP 422`).
  - **Browserbase:** `parallel` search does not support `userLocation="EG"`; only `fast` (`exa`/`parallel`) and `parallel advanced` are included in the 1,000 free monthly pool (`exa deep` bills `$12/1k`). `/v1/fetch` rejects PDFs (`HTTP 400`).
  - **Exa:** Legacy custom-font Arabic PDFs (e.g. `mc.gov.sa/ar/ECC/ECC_Docs/ERECS.pdf`) can produce garbled glyphs; apply readability gating and prefer official HTML (`laws.boe.gov.sa`) or `Firecrawl` fallback.
  - **You.com:** `/v1/answer` rejects `country="EG"` (`422`); `search_full_page` captures navbars/`404`s; `/v1/extract` hit WAF on `cbe.org.eg/ar`.
  - **Jina Reader:** Returned `HTTP 200` on Cloudflare security-verification pages (`ahram.org.eg`, `salla.com/pricing/`) and timed out (`422`) on `monshaat.gov.sa/ar`.
  - **Tavily Extract:** Returned `4.08M` raw HTML/GTM payload on `ahram.org.eg` and truncated text (`958` chars) on `cbe.org.eg/ar`.

---

## Changes and verification

- **Repository touched:** `busmora-docs` only (documentation-only Week-1 evidence; Red → Green code test cycle N/A per [[01 - Rules/Task Lifecycle Protocol]] §4).
- **Files in `Vault/02 - Tasks/P1/E01/T04-Research source and provider baseline/`:**
  - `Task.md`, `benchmark.md`, and `evidence/` (`README.md`, `questions.json`, `questions_top5.json`, `round1_summary_metrics.md`, `round1_extraction_results.md`, `jina_extraction.md`, `brightdata_solo_summary.md`, `round2_top5_summary_metrics.md`).

| Acceptance criterion | Verification check | Red / baseline | Green: observed outcome |
|---|---|---|---|
| AC1 — Fixed queries by market & language | Round 1 (`20` queries) + Round 2 Top-5 (`10` queries, `51` facts) | N/A | Verified across `EG-ar/en` and `SA-ar/en`; `Exa`/`Brave Web`/`You`/`Firecrawl` achieved `20/20` HTTP success in R1 and `Exa` hit `9/10 OfficialTop3` in R2 |
| AC2 — Measured cost & latency | Semaphore-isolated `api_latency_ms` + live billing responses across 11 tools | Price lists only | Measured across `460` R1 searches, `110` live extractions (incl. Jina), `20` solo Bright Data, `160` R2 Top-5 calls |
| AC3 — Pre-call usage capping audit | Docs + live `402`/`429` behavior | Open (`OD-22`) | Audited across all 11 providers; native-capped core (`Exa`, `Firecrawl`) vs `D-55`-wrapped (`Brave`, `Browserbase` last-resort) specified |
| AC4 — Unreachable source gaps | Live extraction across `.gov` portals, WAF, Arabic PDFs, news, SaaS pricing | Assumed uniform access | Recorded private social gaps, WAF rejects (`You` on `cbe`, `Jina` on `monshaat`), Cloudflare Turnstile (`Jina`/`Tavily` on `salla`), PDF failures (`Browserbase`/`Scrapfly`), `ERECS.pdf` font noise |
| AC5 — Path, fallback & trial limits | Multi-round synthesis + architectural streamlining | Open (`OD-22`) | Clean 3-pillar stack + `Browserbase` last-resort backup + shared fetcher (`T36` & `ai-crawl`) + all trial limits documented |
| AC6 — Redacted evidence pack + reviewer | Secret scan against `.env` keys + reviewer entry | Local `.env` only | `0` leaks verified across all task files; reviewer recorded as `mohamed hossam` |

---

## Delivery

- Branch: `feature/P1-E01-T04-research-source-and-provider-baseline` (targets `epic/P1-E01-delivery-base-and-early-evidence`)
- Pull Request: [PR #19](https://github.com/mohamed-hossam1/busmora-docs/pull/19) (state: **Open**)
- Jira status: Verified **In Review** on 2026-12-09 (linked `PR #19` via remote link `10000`). **Done** requires verified merge of PR #19 into `epic/P1-E01-delivery-base-and-early-evidence`.
