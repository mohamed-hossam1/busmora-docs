# KAN-11 (P1-E01-T04) — Search & Retrieval Provider Benchmark

> **Experiment Date:** 2026-12-09  
> **Reviewer (AC6):** `mohamed hossam`  
> **Scope Covered:** All **10 external providers** evaluated across **2 isolated benchmark rounds** (`620` search executions + `100` live content extraction executions + `20` solo Bright Data diagnostic runs).  
> **Excluded / Deferred:** `Scrapling` (retained exclusively for `ai-crawl` per [[../../../../../strategy/decision-registry|D-32]], deferred from this run by engineer directive); Product code (`T36`); LLM model selection (`T08`).

---

## 1. Question and pass criteria

- **Core question (`OD-22`):** Which search, synthesis, and webpage/PDF extraction providers best serve an AI Research Agent operating in **Egypt (`EG`)** and **Saudi Arabia (`SA`)** across **Quick Search** and **Deep Research** modes, considering Arabic/English regional relevance, primary-source authority, full-text usefulness, latency, sustainable pricing/free-tier economics, and deterministic usage capping (`AC3` / `D-55`)?
- **Pass criteria:**
  1. High success & regional relevance across Arabic and English (`EG-ar`, `EG-en`, `SA-ar`, `SA-en`) queries (AC1).
  2. Measured per-query API latency (excluding asyncio queue wait) and measured credit/dollar cost (AC2).
  3. Clear audit of pre-call usage capping mechanisms vs `AC3` autonomous suitability (AC3).
  4. Documented source reachability gaps, WAF/PDF behavior, and geo-parameter quirks (AC4).
  5. Clear primary + fallback recommendation accounting for trial credit depletion (AC5).

---

## 2. Reproduce

- **Sandbox:** Executed in git-ignored `scratch/provider-benchmark/` (isolated `.venv`, `requirements.txt`, local `.env` not committed).
- **Redacted Evidence in Vault:**
  - Round 1 questions (`20` specific queries: 5 `EG-ar`, 5 `EG-en`, 5 `SA-ar`, 5 `SA-en`): [questions.json](evidence/questions.json)
  - Round 2 Top-5 deep multi-fact questions (`10` queries, `51` `key_facts_to_verify`): [questions_top5.json](evidence/questions_top5.json)
  - Raw metric snapshots: [round1_summary_metrics.md](evidence/round1_summary_metrics.md), [round1_extraction_results.md](evidence/round1_extraction_results.md), [brightdata_solo_summary.md](evidence/brightdata_solo_summary.md), [round2_top5_summary_metrics.md](evidence/round2_top5_summary_metrics.md)
- **Candidates Evaluated (10 External Providers):**
  1. **Exa** (`search_lite`, `search_auto`, `search_deep`, `answer`, `/contents`)
  2. **You.com** (`search_highlights`, `search_full_page`, `answer`, `research_standard`, `/v1/extract`)
  3. **Brave Search** (`web_search`, `news_search`, `answers`, `answers_citations`, `answers_research`)
  4. **Browserbase** (`/v1/search` with `exa` `fast`/`deep` & `parallel` `fast`/`advanced`; `/v1/fetch`; `/v1/sessions`)
  5. **Firecrawl** (`search_fast`, `search_scrape`, `/v2/scrape`)
  6. **Tavily** (`search_basic`, `search_advanced`, `extract_basic`, `extract_advanced`)
  7. **LangSearch** (`web_search`)
  8. **Scrapfly** (`scrape_standard`, `scrape_asp_js`)
  9. **Bright Data** (`serp_api1` concurrent & solo; `web_unlocker` skipped — card required)
  10. **Serper.dev** (`POST https://google.serper.dev/search`, tested in Round 2 Top-5)

---

## 3. Round 1 Results — All 9 Initial Providers (20 Queries + 10 Extraction Targets)

### 3.1 Search Matrix (`20` Fixed Queries — Un-Queued API Latency)

> Every API call ran under per-provider semaphores; `P50 API` and `Avg API` exclude asyncio queue waiting time. `Local/Official` = returned `.eg`/`.sa`/regional authoritative sources. `Sig >=50%` = matched >=50% of `expected_ground_truth_signals` in `questions.json`.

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
| **tavily+search_basic** | **20/20** | 5/5 | 5/5 | 5/5 | 5/5 | 3,080 | 3,283 | 8.8 | 16/20 | 19/20 | 19/20 | 1 credit/call (`20` cr total; `~$0.0075`) |
| **exa+search_deep** | **20/20** | 5/5 | 5/5 | 5/5 | 5/5 | 5,748 | 5,979 | 9.9 | 19/20 | 20/20 | 18/20 | **$0.012 / call** (`$0.24` total) |
| **tavily+search_advanced** | **20/20** | 5/5 | 5/5 | 5/5 | 5/5 | 5,863 | 6,870 | 9.4 | 15/20 | 20/20 | 17/20 | 2 credits/call (`40` cr total; `~$0.015`) |
| **you+search_full_page** | **20/20** | 5/5 | 5/5 | 5/5 | 5/5 | 6,523 | 6,318 | 10.0 | — | — | — | `$5/1k + $1/1k` live crawl |
| **browserbase+search_exa_deep** | **20/20** | 5/5 | 5/5 | 5/5 | 5/5 | 6,847 | 6,880 | 10.0 | — | — | — | PAYG `$12/1k` (not in monthly free pool) |
| **you+research_standard** | **20/20** | 5/5 | 5/5 | 5/5 | 5/5 | 14,498 | 16,796 | 8.1 | 19/20 | 20/20 | **20/20** | **$0.050 / call** (`$50/1k`) |
| **brightdata+serp** (`serp_api1`) | **14/20** | 3/5 | 3/5 | 4/5 | 4/5 | 2,180 | 2,720 | 9.0 | 11/14 | 14/14 | 13/14 | `$1.50/1k` (6/20 empty HTTP 200 bodies) |
| **brightdata+serp (solo sequential)** | **18/20** | 5/5 | 4/5 | 5/5 | 4/5 | 3,511 | 4,065 | 9.0 | 17/18 | 18/18 | 18/20 | Still failed `2/20` (`len=0`) even at conc=1 |
| **brave+answers** | **10/20\*** | 5/5 | 2/5 | 1/5 | 2/5 | 2,486 | 2,561 | 0.0 | — (synth) | 10/10 | **10/10** | **`~$0.058 / call`** (9× 402, 1× 429) |
| **brave+answers_citations** | **9/20\*** | 5/5 | 1/5 | 1/5 | 2/5 | 2,560 | 2,668 | 0.0 | — (synth) | 9/9 | **9/9** | **`~$0.058 / call`** (11× 402) |
| **brave+answers_research** | **10/20\*** | 5/5 | 1/5 | 2/5 | 2/5 | 32,994 | 35,522 | 0.0 | — (synth) | 9/10 | 5/10 | Higher token cost (10× 402; forbids citations `422`) |

*\*Brave Answers exhausted its `$5` monthly prepaid credit after ~29 Answer/Research calls.*

**Round 1 Qualitative Elimination Reasons (Providers dropped before Round 2):**
- **Tavily:** Returned an outdated **2020 Facebook post (`10 million EGP`)** as top evidence on `EG-AR-01` instead of current FRA Decision 94/2023 (`75 million EGP`); lacked pre-call spend cap.
- **LangSearch:** Lacks `country`/`language` parameters, returning an Algerian French article (`lesenjeuxeco.dz`) in top 2 for Saudi `SA-AR-02`; lowest Round-1 signal rate (`16/20`).
- **Bright Data:** Even when throttled down to sequential concurrency=1 in a dedicated solo re-test ([brightdata_solo_summary.md](evidence/brightdata_solo_summary.md)), `serp_api1` still returned `HTTP 200` with `0`-byte empty body on `2/20` queries (`10%` unexplained drop rate; `30%` under concurrent load); Web Unlocker required payment card verification.
- **Firecrawl & Scrapfly:** Strongest extraction/capping tools, **not dropped for capability**, rather scoped specifically to content extraction & trial conservation (`Firecrawl` consumed ~1,000 credits and `Scrapfly` consumed ~80% of free monthly credits during Round 1 heavy search+scrape runs).

---

### 3.2 Extraction Matrix (`10` Live Egypt & Saudi HTML/WAF/PDF Targets)

Targets tested: `fra.gov.eg/...قرار-94-2023...pdf` (`gov_pdf`), `sama.gov.sa/...Regulatory_Sandbox_Framework-AR.pdf` (`gov_pdf`), `cbe.org.eg/ar` (`gov_portal`), `monshaat.gov.sa/ar` (`gov_waf`), `zatca.gov.sa/ar` (`gov_portal`), `paymob.com/en` (`corporate`), `salla.com/pricing/` (`saas_pricing`), `foodics.com/foodics-pricing-ksa/` (`saas_pricing`), `ahram.org.eg` (`news`), `sabq.org` (`news`).

| Provider + Mode | Truly Usable / 10 | Arabic PDFs (2/2) | P50 API (ms) | Avg Clean Chars (Raw Metrics) | Observed Behavior & Failures |
|---|---:|---:|---:|---:|---|
| **exa+contents** *(livecrawl=fallback)* | **10/10\*** | **2/2** | **452** | 387 – 15,000 | **Best overall:** readable Arabic markdown on all 10 targets including both gov PDFs and `cbe.org.eg` (`*raw script checked top-level status vs statuses[]`). |
| **firecrawl+scrape** | **9/10** | **2/2** | 19,064 | 10,996 | Cleanest structured markdown on `salla.com`, `monshaat.gov.sa`, `zatca.gov.sa`, `cbe.org.eg`, both PDFs. Failed `1/10`: `ahram.org.eg` (`500`). |
| **tavily+extract_advanced** | **9/10** | **2/2** | 731 | 462,062 | Failed `1/10`: `salla.com/pricing/`. Dumped `4,078,521` raw HTML/GTM chars on `ahram.org.eg`. |
| **scrapfly+scrape_standard** | **8/10** | **0/2** | 4,645 | 544,744 | Good HTML (`monshaat`, `salla`, `cbe`), **fails PDF parsing** (returns 1.6–3.7 MB raw Base64 `JVBERi0...`). |
| **you+extract** | **8/10** | **2/2** | 918 | 3,786 | Extracted both PDFs cleanly, but blocked by WAF on `cbe.org.eg` (`The requested URL was rejected`), nav-only 61 chars on `sabq.org`, `404` on `salla.com/pricing/`. |
| **browserbase+fetch** | **7/10** | **0/2** | 2,510 | 13,585 | `HTTP 400` on both PDFs (unsupported); `0` chars on `ahram.org.eg`. |
| **tavily+extract_basic** | **7/10** | **1/2** | 653 | 588,952 | Failed `fra.gov.eg` PDF, `sabq.org`, `salla.com/pricing/`. |
| **scrapfly+scrape_asp_js** | **6/10** | **0/2** | 7,825 | 680,080 | Raw Base64 on 2 PDFs + `HTTP 422` on `ahram.org.eg` & `salla.com` (`cost_budget=30`). |
| **browserbase+session** | **0/10** | **0/2** | — | 0 | Schema mismatch in benchmark call (`browser_settings` vs `browserSettings`). |
| **brightdata+web_unlocker** | **Excluded** | — | — | — | Skipped (`requires payment card` verification). |

---

## 4. Round 2 Results — Top 5 Deep Quality Benchmark (`10` Multi-Fact Questions, `51` Facts)

To verify **which surviving provider returns the richest, deepest, most authoritative data** (beyond simple keyword presence), the final 5 contenders (`Exa`, `You.com`, `Brave`, `Browserbase-Exa`, `Serper.dev`) were tested on 10 deep multi-fact queries (`T5-EG-AR-01..03`, `T5-EG-EN-01..02`, `T5-SA-AR-01..03`, `T5-SA-EN-01..02` — e.g. CBE digital bank licensing, InstaPay 2025/2026 fees, Consumer Law 181/2018, Valu EGX/Amazon deal, SAMA Open Banking AIS/PIS, Saudi E-Commerce Law & Business Center verification, SVC 2025/2026 VC deals, CST CCRF/CCSPR residency).

> **Richness & Authority Definitions:**
> - **Fact Hit Rate:** Percentage of the `51` `key_facts_to_verify` matched in returned synthesis/content.
> - **AvgUsefulChars:** Mean clean character payload across top-5 results per question (`raw_top5.json` audit).
> - **OfficialTop3:** Count of questions (`0–10`) with a primary `.gov` / regulator / official source (`cbe.org.eg`, `sama.gov.sa`, `svc.com.sa`, `instapay.eg`, `cst.gov.sa`, `splonline.com.sa`, `laws.boe.gov.sa`, etc.) in the top 3 results.
> - **SocialTop3:** Count of questions (`0–10`) polluted by Instagram/Facebook/LinkedIn in the top 3 results.
> - **GoogleGoto:** Occurrences of encrypted `https://www.google.com/goto?url=CAES...` redirects in top-5 URLs.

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

### Key Quality Findings Across the Top 5

1. **Exa (`search_auto` / `search_lite` / `search_deep`):**
   - **Unmatched primary-source retrieval (`9/10 OfficialTop3`):** Directly surfaced `cbe.org.eg` July 2023 circulars, `instapay.eg`, `laws.boe.gov.sa`, `rulebook.sama.gov.sa`, `svc.com.sa` FY2025/2026 PDFs, and `cst.gov.sa` decisions with `5,929–6,000` avg useful chars ready for LLM grounding.
   - **Minor defect observed:** Legacy custom-font Arabic PDFs (`mc.gov.sa/ar/ECC/ECC_Docs/ERECS.pdf` in `T5-SA-AR-02`) produced garbled glyphs; HTML pages (`laws.boe.gov.sa`) in the same query extracted cleanly.
2. **You.com (`research_standard`, `answer`, `search_highlights` vs `full_page`):**
   - **`research_standard` (`96.1%`):** Highest synthesis completeness — surfaced hard-to-find specifics (e.g., EGP 1M / USD 50k CBE review fee, 90-day ruling window, 1% / EGP 200M single-depositor limit in `T5-EG-AR-01`; separating Tamara's `$1.4B` asset-backed debt facility from Saudi VC `$1.72B` equity total in `T5-SA-EN-01`; including AI prompts/embeddings under Saudi data residency in `T5-SA-EN-02`).
   - **`search_highlights` (`90.2%`, `1.26s P50`, `$5/1k`)** vastly outperformed `search_full_page` (`72.5%`), which captured cookie banners, ads, `404` pages (`news.al3dsa.com`), and `Error 403` (`laws.boe.gov.sa`).
   - **Limitation:** `$100` onboarding credit (`$10 + $90`) is **one-time**, and `you+answer` relied more on secondary blogs (`OfficialTop3 = 3/10`).
3. **Brave (`web_search` / `news_search`):**
   - Fast (`950 ms P50` news) and sustainable (`$5/mo` recurring, ~1,000 req/mo); strong for recent Arabic/regional news (`Amwal Al Ghad`, `Jawlah`, `Youm7`, `EnterpriseAM`), weaker on direct `.gov` PDF retrieval (`OfficialTop3 = 0/10` news, `4/10` web).
   - `brave+answers*` hit `HTTP 402 CREDIT_EXHAUSTED` on all 30 Round-2 calls because its `$5` trial pool was depleted in Round 1.
4. **Browserbase (`provider="exa", mode="fast"`):**
   - Mirrors Exa's exact official sources (`9/10 OfficialTop3`, `995 ms P50`) with shorter excerpts (`2,727` vs `5,929` chars → `74.5%` facts), giving a valuable **1,000 free calls/month recurring overflow** tier.
5. **Serper.dev (`serper+search`) — Rejected:**
   - Weakest usefulness (`AvgUsefulChars = 783`, `70.6%` facts); no page/PDF content extraction; **`4/10` queries had social media posts in top 3** (`T5-EG-EN-02` #1 LinkedIn & #2 Facebook, `T5-EG-AR-02` #1 & #3 Instagram, `T5-SA-AR-01` #2 & #5 Instagram, `T5-SA-AR-03` #1 Facebook); **`10` encrypted `google.com/goto?url=CAES...` redirects** breaking direct citation URLs; 2,500 credits are **one-time only**.

---

## 5. Pre-Call Usage Capping & Autonomy Assessment (AC3)

| Provider | Native Pre-Call Balance / Cap Mechanism | Free Tier / Sustainability | AC3 Status & BusMora Operational Rule |
|---|---|---|---|
| **Firecrawl** | `GET /v2/credit-usage`, per-key daily/weekly/monthly caps, Agent `max_credits`, crawl `limit` pre-flight, hard `402` stop | 1,000 one-time credits (exhausted quickly by search+scrape) | **Native Pass** — Suitable for autonomous Extraction fallback |
| **Exa** | Per-key hard budget (`PATCH /team/api-keys/{id}` → `402 API_KEY_BUDGET_EXCEEDED`), Agent `budget.maxCostDollars`, post-call `costDollars`; no pre-flight quote endpoint | **$10/month recurring reset** (+`$10` onboarding bonus) | **Cap-Guarded Pass** — Enforce key budget + `D-55` per-task ceiling; primary autonomous search & `/contents` |
| **Scrapfly** | `GET /scrape?cost=true` pre-call estimator, per-call `cost_budget` param (`422`), project caps | 1,000 credits/mo recurring (hard quota stop) | **Native Pass** — Suitable for WAF-protected HTML fallback |
| **You.com** | `GET /v1/billing/account_balance` pre-call balance check + per-key `$` spend cap (`429 spend_cap_exceeded`) | `$100` one-time (`$10` signup + `$90` verified); 100/day keyless MCP (no Research) | **Conditional Pass** — Must call `account_balance` + key spend cap; use for Deep Research boost until `$100` ends |
| **Bright Data** | Per-zone dashboard usage limit; `GET /trials/free_tier`; Web Unlocker requires payment card | 5,000 credits/mo | **Excluded** — Unacceptable SERP drop rate (`10–30%` empty HTTP 200) + card gate |
| **Brave (Search & Answers)** | **No pre-call spend check API**; reactive `402`/`429` only (confirmed via mid-run `402` exhaustion) | **$5/month recurring** (~1,000 Web/News calls; Answers burns `$5` in ~29 calls) | **AC3 Non-Native (`No Pre-Call API`)** — Reject `Answers`; permit `web`/`news` only inside BusMora's deterministic `D-55` in-app ceiling & prepaid free budget |
| **Browserbase** | Project monitoring `GET /v1/projects/{id}/usage` only; soft allocations with PAYG overage on paid plans | **1,000 free search calls/mo** (`exa fast` / `parallel`) | **AC3 Non-Native (`Soft Overage`)** — Enforce strict `D-55` in-app call counter locked within free monthly quota; never leave unbounded PAYG |
| **Tavily** | No pre-call API check; reactive `432`/`433` only | 1,000 credits/mo | **Fail + Rejected** — Quality error on `EG-AR-01` + no pre-call cap |
| **LangSearch** | No pre-call API check; opaque reactive `429` TPD | Free TPD tier | **Fail + Rejected** — No geo/lang control + no pre-call cap |
| **Serper.dev** | Dashboard counter only; no per-key programmatic pre-call spend cap | 2,500 one-time queries | **Fail + Rejected** — Poor richness (`783` chars), social noise, `google.com/goto` redirects |

---

## 6. Known Reachability Gaps (AC4)

1. **Private & Authenticated Social Channels:** Closed Facebook groups/pages, private WhatsApp/Telegram channels, and login-walled LinkedIn posts cannot be reliably extracted by public search APIs and are out of permitted scope (`SYS §11`, `D-32`).
2. **Geo-Parameter Restrictions:** Brave rejects `country="EG"` (`422` → requires `ALL`); You.com `/v1/answer` rejects `country="EG"` (`422` → must omit `country`); Browserbase `parallel` lacks `EG` (`userLocation` requires `exa` provider).
3. **PDF Parsing Limitations:** `Scrapfly` (returns raw Base64 PDF bytes) and `Browserbase /v1/fetch` (`HTTP 400`) do not parse PDFs. Only `Exa /contents`, `Firecrawl /v2/scrape`, `Tavily`, and `You.com` parse PDFs — and legacy custom-font Arabic government PDFs (e.g., `mc.gov.sa/.../ERECS.pdf`) can still exhibit glyph corruption in OCR/font tables, requiring HTML preference or readability gating.
4. **WAF Blocks on Egyptian Government Sites:** `You.com /v1/extract` was rejected by WAF on `https://www.cbe.org.eg/ar` (`The requested URL was rejected`), whereas `Exa /contents`, `Firecrawl`, and `Scrapfly` succeeded.
5. **Redirect & Social Pollution in Raw SERP (`Serper.dev`):** Returned `google.com/goto?url=CAES...` encrypted links (10 times across Top-5 top-5 slots) and ranked social posts at `#1–#2`.

---

## 7. Final Selected Architecture & Downstream Rules (AC5 — Reference for Future Tasks)

1. **Quick Search (`T36` Mode 1):**
   - **Primary:** `Exa /search` (`type="auto"` / `"lite"`, `userLocation="EG"|"SA"`, `contents` highlights/text) or `Exa /answer` for direct single-pass Q&A (`$0.004–$0.007/call`, `9/10` official sources in top 3).
   - **Fresh Arabic News Complement:** `Brave news_search` (`950 ms` P50, `$5/mo` recurring) wrapped by `D-55` in-app counter.
   - **Monthly Free Overflow:** `Browserbase /v1/search` (`provider="exa", mode="fast"`, 1,000 free calls/mo) wrapped by `D-55` in-app counter.
2. **Deep Research (`T36` Mode 2):**
   - **Primary Sustainable Path:** `Exa /search` (`type="deep"` `$0.012` / `type="auto"`) + `Exa /contents` (`livecrawl="fallback"`, `$1/1k` pages) + internal LLM report synthesis (replaces `$0.05` external research synthesis at ~4× lower recurring cost with full citation & Arabic control).
   - **High-Precision Credit-Bounded Tier (Until `$100` Depletes):** `You.com research_standard` (`96.1%` accuracy) or `You.com search_highlights` (`90.2%`) guarded by pre-call `GET /v1/billing/account_balance` and key spend caps; never invoke `you+search_full_page`.
3. **Extraction Fallback Chain:**
   - `Exa /contents` → `Firecrawl /v2/scrape` (for complex JS or corrupted PDF font retry) → `Scrapfly` (`asp=true, render_js=true, cost_budget` for WAF HTML only); `ai-crawl` uses `Scrapling` (`D-32`).
