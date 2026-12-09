# KAN-11 (P1-E01-T04) — Search & Retrieval Provider Benchmark

> **Experiment Date:** 2026-12-09  
> **Reviewer (AC6):** `mohamed hossam`  
> **Scope Covered:** **11 external providers** evaluated empirically across `620` search executions, `110` live HTML/WAF/PDF extraction executions (including Jina Reader follow-up), and `20` solo Bright Data diagnostic runs.  
> **Excluded / Deferred:** `Scrapling` (retained exclusively for `ai-crawl` per [[../../../../../strategy/decision-registry|D-32]], deferred by engineer directive for smoke-testing under `ai-crawl`); Product code (`T36`); LLM model selection (`T08`).

---

## 1. Question and pass criteria

- **Core question (`OD-22`):** Which search and extraction providers best serve an AI Research Agent in **Egypt (`EG`)** and **Saudi Arabia (`SA`)** across **Quick Search**, **Deep Research**, and **Site Crawling (`ai-crawl`)**, balancing Arabic/English regional relevance, primary-source authority, extraction cleanliness, predictable latency, sustainable economics, and deterministic usage capping (`AC3` / `D-55`)?
- **Pass criteria:**
  1. Consistent retrieval of relevant Arabic/English regional sources across `EG-ar`, `EG-en`, `SA-ar`, `SA-en` (AC1).
  2. Measured per-query API latency (excluding asyncio queue wait) and measured credit/dollar cost (AC2).
  3. Honest pre-call usage capping audit per AC3 (`unsuitable for autonomous use` if uncappable) (AC3).
  4. Documented source reachability gaps, Cloudflare/WAF failures, PDF defects, and geo-parameter quirks (AC4).
  5. Clean, low-complexity production architecture minimizing adapter maintenance overhead while preserving high-reliability fallbacks and accounting for unpaid trial depletion (AC5).

---

## 2. Reproduce

- **Sandbox:** Isolated Python environment inside git-ignored `scratch/provider-benchmark/` (`.venv`, local `.env` redacted).
- **Redacted Evidence in Vault:**
  - Round 1 questions (`20` queries: 5 `EG-ar`, 5 `EG-en`, 5 `SA-ar`, 5 `SA-en`): [questions.json](evidence/questions.json)
  - Round 2 Top-5 deep multi-fact questions (`10` queries, `51` `key_facts_to_verify`): [questions_top5.json](evidence/questions_top5.json)
  - Metric & extraction logs: [round1_summary_metrics.md](evidence/round1_summary_metrics.md), [round1_extraction_results.md](evidence/round1_extraction_results.md), [jina_extraction.md](evidence/jina_extraction.md), [brightdata_solo_summary.md](evidence/brightdata_solo_summary.md), [round2_top5_summary_metrics.md](evidence/round2_top5_summary_metrics.md)

---

## 3. Round 1 Search Results — Initial 9 Search Providers (`20` Fixed Queries)

> Per-provider semaphores isolated true `api_latency_ms` from queue wait. `Local/Official` = `.eg`/`.sa`/regional authoritative sources returned; `Sig >=50%` = matched >=50% of `expected_ground_truth_signals` in `questions.json`.

| Provider + Mode | Success | EG-ar | EG-en | SA-ar | SA-en | P50 API (ms) | Avg API (ms) | Avg Res | Local/Official | Sig >=1 | Sig >=50% | Measured / Documented Cost |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **exa+search_lite** | **20/20** | 5/5 | 5/5 | 5/5 | 5/5 | **434** | **440** | 10.0 | 19/20 | 20/20 | **19/20** | **$0.004 / call** (`$0.08` total) |
| **exa+search_auto** | **20/20** | 5/5 | 5/5 | 5/5 | 5/5 | **526** | **664** | 10.0 | 19/20 | 20/20 | **19/20** | **$0.007 / call** (`$0.14` total) |
| **brave+news_search** *(EG=`ALL`)* | **20/20** | 5/5 | 5/5 | 5/5 | 5/5 | **547** | **620** | 10.0 | 13/20 | 17/20 | 12/20 | `$0.005 / call` (`$5/1k`) |
| **browserbase+search_exa_fast** | **20/20** | 5/5 | 5/5 | 5/5 | 5/5 | 562 | 612 | 10.0 | 19/20 | 20/20 | 19/20 | Included in 1k free/mo, then `$7/1k` |
| **firecrawl+search_fast** | **20/20** | 5/5 | 5/5 | 5/5 | 5/5 | 680 | 663 | 10.0 | 18/20 | 20/20 | **20/20** | ~2.4 cr/call (`48` credits total) |
| **brave+web_search** *(EG=`ALL`)* | **20/20** | 5/5 | 5/5 | 5/5 | 5/5 | 758 | 770 | 10.0 | **20/20** | 20/20 | **20/20** | `$0.005 / call` (`$5/1k`) |
| **browserbase+search_parallel_fast** | **20/20** | 5/5 | 5/5 | 5/5 | 5/5 | 855 | 984 | 10.0 | — | — | — | Included in 1k free/mo (no EG geo) |
| **you+search_highlights** | **20/20** | 5/5 | 5/5 | 5/5 | 5/5 | 981 | 1,009 | 10.0 | 15/20 | 20/20 | 17/20 | `$0.005 / call` (`$5/1k`) |
| **firecrawl+search_scrape** | **20/20** | 5/5 | 5/5 | 5/5 | 5/5 | 1,225 | 2,900 | 5.0 | 18/20 | 20/20 | **20/20** | ~14.2 cr/call (`284` credits total) |
| **browserbase+search_parallel_advanced** | **20/20** | 5/5 | 5/5 | 5/5 | 5/5 | 1,240 | 1,456 | 9.9 | 19/20 | 19/20 | 18/20 | Included in 1k free/mo (no EG geo) |
| **exa+answer** | **20/20** | 5/5 | 5/5 | 5/5 | 5/5 | **1,874** | **1,800** | 8.0 | — (synth) | 20/20 | **20/20** | **$0.005 / call** (`$0.10` total) |
| **langsearch+web_search** | **20/20** | 5/5 | 5/5 | 5/5 | 5/5 | 2,231 | 2,253 | 10.0 | 15/20 | 18/20 | 16/20 | `$0` (free tier, TPD cap) |
| **you+answer** *(omit EG country)* | **20/20** | 5/5 | 5/5 | 5/5 | 5/5 | 2,829 | 2,880 | 20.0 | 16/20 | 20/20 | **20/20** | `$0.005 / call` (`$5/1k`) |
| **tavily+search_basic** | **20/20** | 5/5 | 5/5 | 5/5 | 5/5 | 3,080 | 3,283 | 8.8 | 16/20 | 19/20 | 19/20 | 1 cr/call (`20` cr total; `~$0.0075`) |
| **exa+search_deep** | **20/20** | 5/5 | 5/5 | 5/5 | 5/5 | 5,748 | 5,979 | 9.9 | 19/20 | 20/20 | 18/20 | **$0.012 / call** (`$0.24` total) |
| **tavily+search_advanced** | **20/20** | 5/5 | 5/5 | 5/5 | 5/5 | 5,863 | 6,870 | 9.4 | 15/20 | 20/20 | 17/20 | 2 cr/call (`40` cr total; `~$0.015`) |
| **you+search_full_page** | **20/20** | 5/5 | 5/5 | 5/5 | 5/5 | 6,523 | 6,318 | 10.0 | — | — | — | `$5/1k + $1/1k` live crawl |
| **browserbase+search_exa_deep** | **20/20** | 5/5 | 5/5 | 5/5 | 5/5 | 6,847 | 6,880 | 10.0 | — | — | — | PAYG `$12/1k` (excluded from free pool) |
| **you+research_standard** | **20/20** | 5/5 | 5/5 | 5/5 | 5/5 | 14,498 | 16,796 | 8.1 | 19/20 | 20/20 | **20/20** | **$0.050 / call** (`$50/1k`) |
| **brightdata+serp** (`serp_api1`) | **14/20** | 3/5 | 3/5 | 4/5 | 4/5 | 2,180 | 2,720 | 9.0 | 11/14 | 14/14 | 13/14 | `$1.50/1k` (6/20 empty HTTP 200 bodies) |
| **brightdata+serp (solo sequential)** | **18/20** | 5/5 | 4/5 | 5/5 | 4/5 | 3,511 | 4,065 | 9.0 | 17/18 | 18/18 | 18/20 | Failed `2/20` (`len=0`) even at `concurrency=1` |
| **brave+answers** | **10/20\*** | 5/5 | 2/5 | 1/5 | 2/5 | 2,486 | 2,561 | 0.0 | — (synth) | 10/10 | **10/10** | **`~$0.058 / call`** (9× 402, 1× 429) |
| **brave+answers_citations** | **9/20\*** | 5/5 | 1/5 | 1/5 | 2/5 | 2,560 | 2,668 | 0.0 | — (synth) | 9/9 | **9/9** | **`~$0.058 / call`** (11× 402) |
| **brave+answers_research** | **10/20\*** | 5/5 | 1/5 | 2/5 | 2/5 | 32,994 | 35,522 | 0.0 | — (synth) | 9/10 | 5/10 | Higher token cost (10× 402; forbids citations `422`) |

*\*Brave Answers exhausted its `$5` monthly prepaid trial after ~29 Answer/Research calls.*

**Round 1 Qualitative Eliminations:**
- **Tavily Search:** Returned an outdated **2020 Facebook post (`10 million EGP`)** as top evidence on `EG-AR-01` instead of FRA Decision 94/2023 (`75 million EGP`).
- **LangSearch:** Lacks `country`/`language` filters, leaking Algerian French `lesenjeuxeco.dz` in top 2 for Saudi `SA-AR-02`; lowest Round-1 signal rate (`16/20`).
- **Bright Data:** Even at `concurrency=1` solo re-test ([brightdata_solo_summary.md](evidence/brightdata_solo_summary.md)), `serp_api1` returned `0`-byte `HTTP 200` on `2/20` queries (`10%` solo failure; `30%` concurrent); Web Unlocker required card verification.

---

## 4. Complete Extraction Matrix — All Extraction Candidates incl. Jina Reader (`10` Live Targets)

Targets: `cbe.org.eg/ar` (`gov_portal`), `fra.gov.eg/...قرار-94-2023...pdf` (`gov_pdf`), `sama.gov.sa/...Regulatory_Sandbox_Framework-AR.pdf` (`gov_pdf`), `zatca.gov.sa/ar` (`gov_portal`), `monshaat.gov.sa/ar` (`gov_waf`), `ahram.org.eg` (`news`), `sabq.org` (`news`), `foodics.com/foodics-pricing-ksa/` (`saas_pricing`), `salla.com/pricing/` (`saas_pricing`), `paymob.com/en` (`corporate`).

| Provider + Mode | Truly Usable / 10 | Arabic PDFs (2/2) | P50 API (ms) | Avg Clean Chars / Range | Real-World Observations & Failure Modes |
|---|---:|---:|---:|---:|---|
| **exa+contents** *(livecrawl=fallback)* | **10/10\*** | **2/2** | **452** | 387 – 15,000 | **Best overall:** clean Arabic markdown across all 10 URLs including `monshaat.gov.sa`, `salla.com/pricing/`, `ahram.org.eg`, and both PDFs (`*v2 counter checked top-level key instead of statuses[]`). |
| **firecrawl+scrape** | **9/10** | **2/2** | 19,064 | 10,996 | Cleanest structured markdown on `salla.com`, `monshaat.gov.sa`, `zatca.gov.sa`, `cbe.org.eg`, and longest FRA PDF text (`8,529` chars). Failed `1/10`: `ahram.org.eg` (`500`). |
| **tavily+extract_advanced** | **8–9/10\*\*** | **2/2** | 731 | 462,062\*\* | Passed `monshaat` (`1,330` chars) & `sama` PDF (`24,132` chars in `707ms`), failed `salla.com`, dumped **`4,078,521` raw HTML/GTM chars** on `ahram.org.eg`, truncated `cbe.org.eg/ar` (`958` chars) & `foodics` (`1,648` chars). |
| **scrapfly+scrape_standard** | **8/10** | **0/2** | 4,645 | 544,744 | Strong HTML (`monshaat`, `salla`, `cbe`, `foodics`), **fails PDFs** (returns 1.6–3.7 MB raw Base64 `JVBERi0...`). |
| **you+extract** | **8/10** | **2/2** | 918 | 3,786 | Extracted both PDFs cleanly, but WAF-rejected on `cbe.org.eg` (`The requested URL was rejected`), nav-only `61` chars on `sabq.org`, `404` on `salla.com/pricing/`. |
| **jina+reader (`r.jina.ai`)** | **7/10\*\*\*** | **2/2** | **8,676** | 2,481 – 40,902 | Excellent markdown on non-WAF sites (`cbe.org.eg/ar` `40.9k`, `foodics` `17.9k`, `paymob` `25.0k`, `sabq` `11.6k`, `zatca` `7.4k`; `64,796` tokens total), **but failed `3/10`**: timed out `HTTP 422` (`39.5s`) on `monshaat.gov.sa`, hit Cloudflare `"Just a moment..."` CAPTCHA (`HTTP 200`, ~260 chars) on `ahram.org.eg` and `salla.com/pricing/`, and took `42.7s` on `sama.gov.sa` PDF. |
| **browserbase+fetch** | **7/10** | **0/2** | 2,510 | 13,585 | Extracted WAF/JS HTML cleanly (`salla.com/pricing/` `20,611` chars, `monshaat` `19,767` chars, `cbe` `25,983` chars), **`HTTP 400` on both PDFs**, `0` chars on `ahram.org.eg`. |
| **tavily+extract_basic** | **7/10** | **1/2** | 653 | 588,952\*\* | Failed `fra.gov.eg` PDF, `sabq.org`, `salla.com/pricing/`, plus `4.08M` raw HTML on `ahram.org.eg`. |
| **scrapfly+scrape_asp_js** | **6/10** | **0/2** | 7,825 | 680,080 | Raw Base64 PDFs + `HTTP 422` on `ahram.org.eg` & `salla.com`. |
| **browserbase+session** | **0/10** | **0/2** | — | 0 | Script payload bug (`browser_settings` vs `browserSettings`); Cloud Playwright remains emergency HTML fallback. |
| **brightdata+web_unlocker** | **Excluded** | — | — | — | Skipped (`requires payment card` verification). |

*\*Verified via `round1_extraction_results.md`. \*\*Tavily char avg inflated by `4.08M` raw HTML dump on `ahram.org.eg`. \*\*\*Jina `HTTP 200` responses on `ahram` (`275` chars) and `salla` (`254` chars) were CAPTCHA security-verification screens rather than usable content.*

---

## 5. Round 2 Results — Top 5 Deep Quality Benchmark (`10` Multi-Fact Queries, `51` Facts)

Tested `Exa`, `You.com`, `Brave`, `Browserbase-Exa`, and `Serper.dev` on 10 deep multi-fact queries (`T5-EG-AR-01..03`, `T5-EG-EN-01..02`, `T5-SA-AR-01..03`, `T5-SA-EN-01..02`).

| Provider + Mode | Success | P50 API (ms) | Fact Hit Rate (of 51) | AvgUsefulChars | OfficialTop3 (of 10) | SocialTop3 (of 10) | GoogleGoto |
|---|---:|---:|---:|---:|---:|---:|---:|
| **you+research_standard** | 10/10 | 17,176 | **96.1% (49/51)** | **6,077** | 6 | 0 | 0 |
| **you+answer** | 10/10 | 3,439 | **92.2% (47/51)** | 2,367 | 3 | 0 | 0 |
| **you+search_highlights** | 10/10 | 1,264 | **90.2% (46/51)** | 2,977 | 2 | 0 | 0 |
| **exa+search_deep** | 10/10 | 9,579 | **86.3% (44/51)** | **6,000** | 7 | 0 | 0 |
| **brave+news_search** | 10/10 | **950** | 84.3% (43/51) | 2,882 | 0 | 0 | 0 |
| **exa+search_auto** | 10/10 | 1,001 | 84.3% (43/51) | **5,929** | **9** | 0 | 0 |
| **exa+search_lite** | 10/10 | **758** | 84.3% (43/51) | 4,927 | **9** | 0 | 0 |
| **exa+answer** | 10/10 | 2,137 | 82.4% (42/51) | 3,752 | **9** | 0 | 0 |
| **brave+web_search** | 10/10 | 1,148 | 80.4% (41/51) | 2,635 | 4 | 0 | 0 |
| **browserbase+search_exa_fast** | 10/10 | 995 | 74.5% (38/51) | 2,727 | **9** | 0 | 0 |
| **browserbase+search_exa_deep** | 10/10 | 7,744 | 74.5% (38/51) | 2,755 | 6 | 0 | 0 |
| **you+search_full_page** | 10/10 | 4,726 | 72.5% (37/51) | 2,740 | 4 | 0 | 0 |
| **serper+search** | 10/10 | 2,410 | **70.6% (36/51)** | **783** | 7 | **4** | **10** |
| **brave+answers\*** (3 modes) | **0/10** | — | — | — | — | — | — |

### Key Round-2 Takeaways
- **Exa (`auto` / `lite` / `deep`)** dominated primary-source authority (**`9/10 OfficialTop3`** — CBE July 2023 circulars, `instapay.eg`, `laws.boe.gov.sa`, `rulebook.sama.gov.sa`, `svc.com.sa` FY2025/2026 PDFs, `cst.gov.sa`) with `4,927–6,000` avg useful chars, giving BusMora's own LLM clean raw material without black-box lock-in (`FR-28`). Minor caveat: legacy custom-font Arabic PDF `mc.gov.sa/.../ERECS.pdf` produced garbled glyphs (`T5-SA-AR-02`), while `laws.boe.gov.sa` HTML extracted cleanly.
- **You.com (`research_standard` `96.1%`, `highlights` `90.2%`)** excelled at multi-source synthesis (`T5-EG-AR-01` fees/90-day ruling, `T5-SA-EN-01` separating debt facility from VC equity), while `search_full_page` (`72.5%`) pulled cookie banners/navbars/`404`s. However, `$100` credit is one-time and `$0.05/call` black-box synthesis duplicates BusMora's own LLM layer (`FR-28`), so You.com is better reserved for internal benchmark/eval runs than permanent product runtime.
- **Serper.dev (`70.6%`, `AvgUsefulChars=783`)** failed quality evaluation: no page/PDF text extraction, `4/10` social posts in top 3 (Instagram/Facebook/LinkedIn), `10` encrypted `google.com/goto?url=CAES...` redirects breaking citations, and one-time 2,500 credits.

---

## 6. Pre-Call Usage Capping & Autonomy Assessment (AC3 — All 11 Providers)

| Provider | Native Pre-Call Balance / Cap Mechanism | Free Tier / Sustainability | Role in Final Stack & AC3 Rule |
|---|---|---|---|
| **Firecrawl** | `GET /v2/credit-usage`, per-key daily/weekly/monthly caps, Agent `max_credits`, crawl `limit`, hard `402` | 1,000 one-time credits | **Native Pass** — Extraction fallback for Cloudflare/PDFs |
| **Exa** | Per-key hard budget (`PATCH /team/api-keys/{id}` → `402 API_KEY_BUDGET_EXCEEDED`), Agent `budget.maxCostDollars`, post-call `costDollars` | **$10/month recurring** (+`$10` bonus) | **Cap-Guarded Pass** — Primary Search & `/contents` |
| **Scrapfly** | `GET /scrape?cost=true` pre-call estimator, per-call `cost_budget` (`422`), project caps | 1,000 credits/mo recurring | **Native Pass** — Optional WAF HTML extraction fallback |
| **You.com** | `GET /v1/billing/account_balance` pre-call check + per-key `$` spend cap (`429 spend_cap_exceeded`) | `$100` one-time (`$10 + $90`) | **Conditional Pass** — Non-core / internal evaluation only |
| **Bright Data** | Per-zone dashboard limit, `GET /trials/free_tier` | 5,000 credits/mo | **Rejected** — `10–30%` empty SERP responses + card gate |
| **Brave (Search & Answers)** | **No pre-call spend check API**; reactive `402`/`429` only | **$5/month recurring** (~1,000 req/mo) | **AC3 Non-Native** — Reject `Answers`; permit `web`/`news` only inside deterministic `D-55` in-app ceiling |
| **Browserbase** | Monitoring `GET /v1/projects/{id}/usage` only; soft PAYG overage on paid tiers | **1,000 search + 1,000 fetch + 1 hr browser/mo** | **AC3 Non-Native** — **Last-Resort Emergency Only** locked strictly inside `D-55` free-quota counter |
| **Jina Reader** | No balance API (`402 AUTHZ_INSUFFICIENT_BALANCE`), `x-max-tokens` per-call output cap | 10M tokens one-time (non-commercial) | **Rejected from prod** — `7/10` usable, blocked by Cloudflare & `monshaat` WAF (`422`), `8.7s–42.7s` |
| **Tavily** | No pre-call API check; reactive `432`/`433` only | 1,000 credits/mo | **Rejected from prod** — `4.08M` raw HTML bug, shallow `cbe.org.eg`, poor EG search freshness |
| **LangSearch** | No pre-call API check; reactive `429` TPD | Free TPD | **Rejected** — Foreign language leakage, no geo filters |
| **Serper.dev** | Dashboard counter only; no programmatic pre-call spend cap | 2,500 one-time queries | **Rejected** — `783` chars, social pollution, `google.com/goto` redirects |

---

## 7. Known Reachability Gaps (AC4)

1. **Private & Authenticated Social Channels:** Closed Facebook/Telegram/WhatsApp groups and gated LinkedIn posts remain out of permitted scope (`SYS §11`, `D-32`).
2. **Geo-Parameter Asymmetries:** Brave rejects `country="EG"` (`422` → `ALL`); You.com `/v1/answer` rejects `country="EG"` (`422`); Browserbase `parallel` lacks `EG` support (`userLocation` works on `exa` only).
3. **PDF vs WAF Extraction Split:** `Browserbase /v1/fetch` (`HTTP 400`) and `Scrapfly` (raw Base64 bytes) do not parse PDFs. `Jina Reader` timed out on `monshaat` (`422`) and failed Cloudflare JS on `ahram` & `salla` (`HTTP 200` CAPTCHA), while `Tavily` dumped `4.08M` raw HTML on `ahram` and failed `salla`. Even `Exa` can hit font corruption on legacy custom-font Arabic PDFs (`ERECS.pdf`).

---

## 8. Final Architectural Selection Summary (AC5 — Production Blueprint for `T36`, `T07`, `ai-crawl`)

1. **Quick Search (`T36`, target `≤ 3s`):** `Exa /search` (`lite`/`auto`, `userLocation=EG|SA`, `contents` included) + **BusMora LLM** → Fallback: `Brave web_search` (`D-55` wrapped) → **Last Resort:** `Browserbase /v1/search` (`provider="parallel"` or `"exa"`, `D-55` free-quota locked). No post-search fetch waterfall.
2. **Deep Research (`T36`, target `≤ 5m`):** **BusMora Planner** → Fan-out to **`Exa /search`** + **`Brave news_search`** (`7–30d` freshness) [Last Resort: `Browserbase /v1/search`] → **Selective Extraction** *(using one **shared `PageFetcher` module** shared with `ai-crawl` to avoid duplicate adapter code; skipped if Search already returned `>= 1,500` clean chars)*: `Local Direct Fetch / Scrapling (≤3s, $0, SSRF guard)` → `Exa /contents` (`452ms`) → `Firecrawl /v2/scrape` (`Cloudflare/PDF` fallback) → **Last Resort HTML Only:** `Browserbase /v1/fetch` or Cloud Session (never `.pdf`) → **BusMora LLM Synthesis** (`FR-28`, `D-55` deterministic ceiling, `Langfuse` `D-33`).
3. **Site Crawling (`ai-crawl`, `D-32`):** Reuses the **same shared `PageFetcher`** (`Scrapling` `$0` primary → `Exa /contents` / `Firecrawl` → `Browserbase` HTML last resort under `D-55`) wrapped by `crawl_site(domain)` for `sitemap`/link discovery, `JSON-LD` extraction, and **7-day Redis cache**. *(Scrapling live smoke-test deferred to `ai-crawl` task.)*
