# KAN-11 — P1-E01-T04 — Research source and provider baseline

- Jira: [KAN-11](https://ammaralaa470.atlassian.net/browse/KAN-11) · Epic: `P1-E01` ([KAN-1](https://ammaralaa470.atlassian.net/browse/KAN-1)) · Last verified status: **In Review**, 2026-12-09 03:26 +02:00 (verified before opening PR; see Delivery)
- Business capability: None (technical Week-1 research baseline; no feature folder per [[01 - Rules/Vault Conventions]])
- Branch & Target: `feature/P1-E01-T04-research-source-and-provider-baseline` → target `epic/P1-E01-delivery-base-and-early-evidence` in `busmora-docs`
- Reviewer (AC6): `mohamed hossam`

---

## الملخص النهائي وقرار الاختيار للتاسكات القادمة (Decision Baseline for `T07`, `T36`)

> هذا القسم هو المرجع التنفيذي المعتمد لبناء وضعَي **Quick Search** و **Deep Research** وتثبيت حدود الميزانية والاستخدام في الأسابيع القادمة (`T07` resource ceilings و`T36` research engine). التفاصيل الكاملة والقياسات لجميع الـ 10 أدوات في [[benchmark|benchmark.md]].

### 1) المعمارية المعتمدة حسب الدور

| الدور | الاختيار الأساسي (Primary) | الاحتياطي / المكمل (Fallback / Overflow) | المستبعد نهائياً (Rejected) |
|---|---|---|---|
| **Quick Search (بحث سريع + مصادر رسمية)** | **Exa `/search`** (`auto` `$0.007` أو `lite` `$0.004`, مع `userLocation="EG" \| "SA"` + `contents`) و**Exa `/answer`** (`$0.005`) | **Brave `news_search`** للأخبار العربية الحديثة (`$5/شهر` متجدد) + **Browserbase `search`** (`provider="exa", mode="fast"`, **1,000 طلب/شهر مجاني متجدد**) | **Serper.dev** (محتوى فقير `783` حرف، 40% سوشيال في أول 3، روابط `google.com/goto` مشفرة)، **LangSearch** (بلا Geo/Lang ويُسرّب نتائج أجنبية)، **Bright Data SERP** (70%–90% استقرار، ردود فارغة `HTTP 200`)، **Tavily** (أرجع بوست فيسبوك قديم خاطئ في `EG-AR-01`)، **Brave Answers** (استنزف الرصيد `HTTP 402` عند `~$0.058/طلب`) |
| **Deep Research (بحث متعدد الخطوات + توليف)** | **Exa `search_deep`** (`$0.012`, `86.3%` دقة حقائق و`6,000` حرف متوسط محتوى) أو Exa Agent (`budget.maxCostDollars`) + تلخيص عبر LLM المنصة | **You.com `research_standard`** (`96.1%` أعلى دقة حقائق في الاختبار، `$0.05/call`) و**You.com `search_highlights`** (`90.2%`, `$0.005/call`) **حتى نفاد الرصيد الترحيبي (`$100` مرة واحدة)** مع فحص مسبق عبر `GET /v1/billing/account_balance` *(وتجنب `search_full_page` نهائياً)* | **Brave `answers_research`** (`5/10` تغطية إشارات قبل نفاد الرصيد، `HTTP 402`، ولا يدعم الاستشهادات `422` مع البحث)، **Browserbase `search_exa_deep`** (خارج الحصة المجانية، `$12/1k`) |
| **Content Extraction (صفحات الويب + PDF عربي)** | **Exa `/contents`** (`livecrawl="fallback"`, `10/10` صالح للاستخدام، **2/2 PDF عربي**، `452 ms` P50، `$1/1k` صفحة) | **Firecrawl `/v2/scrape`** (`9/10` صالح، **2/2 PDF عربي**، `19.1 s` P50، أقوى تحكم في الرصيد) → **Scrapfly** (`asp=true, render_js=true, cost_budget`) لصفحات الـ WAF HTML فقط *(لا يقرأ PDF)* | **Bright Data Web Unlocker** (يتطلب بطاقة دفع)، **You.com Extract** لقراءة المواقع الكاملة (مرفوض WAF على `cbe.org.eg`)، **Browserbase Fetch** للـ PDF (`HTTP 400`)، **Tavily Extract** (رمى `4.08M` حرف HTML غير نظيف على `ahram.org.eg`) |
| **Site Crawling (`ai-crawl`)** | **Scrapling** *(محتفظ به حصرياً لـ `ai-crawl` وفق القرار `D-32`؛ تم تأجيل قياسه الفعلي في هذه الجولة بتوجيه المهندس)* | — | — |

### 2) أرقام مرجعية أولية لـ `T07` (Cost & Latency Inputs)

- **Quick Search (`Exa lite/auto`):** P50 API latency = `422–519 ms` (جولة 20 سؤال) / `758–1,001 ms` (جولة Top-5 العميقة)؛ التكلفة المباشرة = `$0.004–$0.007 / call`؛ الرصيد الشهري المجاني المتجدد = `$10/شهر` (~1,428 `auto` أو 2,500 `lite`).
- **Arabic News Fast Path (`Brave news_search`):** P50 API latency = `547–950 ms`؛ التكلفة = `$0.005 / call`؛ الرصيد الشهري المتجدد = `$5/شهر` (~1,000 طلب).
- **Deep Search (`Exa search_deep`):** P50 API latency = `5.7–9.6 s`؛ التكلفة = `$0.012 / call`؛ بديل فائق الدقة طالما يتوافر رصيد الـ `$100`: `You.com research_standard` (`14.4–17.2 s` P50، `$0.050 / call`).
- **Content Extraction (`Exa /contents`):** P50 API latency = `452 ms`؛ التكلفة = `$0.001 / page` (per content type). Fallback `Firecrawl /v2/scrape`: P50 = `19.1 s`.
- **ضابط التشغيل التلقائي (`AC3` + `D-55` + `NFR-06`):** يُطبق هذا التسلسل بالاعتماد على حدود المفاتيح الصلبة (`Exa` key budget `402`، `You.com` spend cap `429` + `account_balance`، `Firecrawl` credit-usage + per-key cap، `Scrapfly` `cost_budget` + `?cost=true`)، مع إلزام `busmora` بفرض **حدود حتمية داخلية لكل مهمة (`D-55` deterministic LLM/tool/time ceiling)** خاصة عند استدعاء الأدوات التي تفتقر لـ pre-call cap API (`Brave`, `Browserbase`).

---

## Acceptance criteria and plan

### Acceptance criteria (`planning/04-tasks-phase-1.md` & Jira `KAN-11`)

1. **AC1 — Fixed queries split by market & language:** Report how many of the fixed Egypt & Gulf Arabic/English questions returned at least one relevant, accessible source per candidate.
2. **AC2 — Measured cost & latency:** Measure real cost and latency per query (not price lists alone).
3. **AC3 — Pre-call usage capping:** State whether each provider's usage can be capped before a call; mark providers that cannot be capped as unsuitable for autonomous use.
4. **AC4 — Reachability gaps:** List source types that could not be reached (e.g., private groups, WAF blocks, PDF encoding defects).
5. **AC5 — Selected path, fallback & trial limits:** Select one primary path and one fallback with reasons, stating unpaid trial limits that affected results.
6. **AC6 — Week-1 evidence pack:** Versioned questions, provider configuration, actual usage, and redacted results enter the Week-1 evidence pack with a named reviewer (`mohamed hossam`).

### Agreed clarifications & execution plan

- **Scope adjustment (agreed 2026-12-09):** `Scrapling` (retained `ai-crawl` adapter per `D-32`) is deferred out of this baseline run per engineer instruction; this record covers all **10 external search/extraction providers** tested across two isolated Python benchmarks (`20` broad Egypt/SA queries + `10` live HTML/PDF extraction targets in Round 1, followed by `10` deep multi-fact queries across `51` verified facts in Round 2 Top-5).
- **AC3 vs Production Stack reconciliation (agreed 2026-12-09):** Each provider's native pre-call capping capability is stated factually per AC3 (`Brave`, `Browserbase` overage, `Tavily`, `LangSearch`, and `Serper` lack native pre-call caps and are unsafe for unbounded autonomous spend). At the same time, the agreed production stack retains **Exa** (with key budget caps), **You.com** (with `account_balance` pre-check + spend cap while `$100` credit lasts), **Brave News/Web**, and **Browserbase Exa-fast** (1,000 free calls/mo) governed inside BusMora by deterministic `D-55` per-task ceilings.
- **No product code changes:** Isolated experiments lived in git-ignored `scratch/provider-benchmark/`. Canonical documentation, redacted questions, and summarized metrics live here in `busmora-docs/Vault/02 - Tasks/P1/E01/T04-Research source and provider baseline/`.

---

## Decisions

- **Canonical constraints:**
  - [[../../../../../core/SYSTEM-ARCHITECTURE|SYSTEM-ARCHITECTURE.md]] (§11 OD-22, FR-24, FR-27, FR-28, NFR-06)
  - [[../../../../../strategy/decision-registry|decision-registry.md]] (`D-32` Scrapling exclusive to `ai-crawl`, `D-55` fixed per-task ceilings with graceful `partial` stop)
  - [[../../../../../planning/04-tasks-phase-1|04-tasks-phase-1.md]] (`P1-E01-T04`) & [[../../../../../planning/11-execution-contract|11-execution-contract.md]] (Week-1 completion contract)
  - [[01 - Rules/Task Lifecycle Protocol|Task Lifecycle Protocol]] & [[01 - Rules/Vault Conventions|Vault Conventions]]
- **Vault location choice (engineer-directed):** Stored under `Vault/02 - Tasks/P1/E01/T04-Research source and provider baseline/` rather than `Vault/02 - Tasks/KAN-11/`.
- **API quirks discovered during benchmarking (must be handled by future `T36` adapters):**
  - **Brave Web/News:** Rejects `country="EG"` (`HTTP 422`); must pass `country="ALL"` with `search_lang="ar"` (or omit `country`). `Brave Answers` with `enable_research=True` requires `stream=True` and forbids `enable_citations=True` (`HTTP 422`).
  - **You.com:** `/v1/answer` rejects `country="EG"` (`HTTP 422`); omit `country` for Egypt Answer calls while keeping it for `/v1/search` and `SA`. Avoid `extraction_mode="full_page"` (captures navbars/cookie banners/404s; use `highlights`).
  - **Browserbase:** `parallel` search does not support `userLocation="EG"`; must use `provider="exa"` for Egypt localization. Only `fast` (`exa`/`parallel`) and `parallel advanced` are covered in the 1,000 free monthly searches; `exa deep`/`deep-lite` are billed PAYG (`$12/1k`). `fetch` rejects PDFs (`HTTP 400`).
  - **Exa:** Excellent Arabic PDF text extraction overall, except legacy custom-font Arabic PDFs (e.g. `mc.gov.sa/ar/ECC/ECC_Docs/ERECS.pdf` in `T5-SA-AR-02`) can produce garbled glyphs; `T36` should score decoded Arabic readability and prefer official HTML (`laws.boe.gov.sa`) or fallback to `Firecrawl` when PDF glyph noise is high.

---

## Changes and verification

- **Repository touched:** `busmora-docs` only (documentation-only Week-1 evidence; Red → Green code test cycle is not applicable per [[01 - Rules/Task Lifecycle Protocol]] §4).
- **Files added on `feature/P1-E01-T04-research-source-and-provider-baseline`:**
  - `Vault/02 - Tasks/P1/E01/T04-Research source and provider baseline/Task.md`
  - `Vault/02 - Tasks/P1/E01/T04-Research source and provider baseline/benchmark.md`
  - `Vault/02 - Tasks/P1/E01/T04-Research source and provider baseline/evidence/README.md`
  - `Vault/02 - Tasks/P1/E01/T04-Research source and provider baseline/evidence/questions.json`
  - `Vault/02 - Tasks/P1/E01/T04-Research source and provider baseline/evidence/questions_top5.json`
  - `Vault/02 - Tasks/P1/E01/T04-Research source and provider baseline/evidence/round1_summary_metrics.md`
  - `Vault/02 - Tasks/P1/E01/T04-Research source and provider baseline/evidence/round1_extraction_results.md`
  - `Vault/02 - Tasks/P1/E01/T04-Research source and provider baseline/evidence/brightdata_solo_summary.md`
  - `Vault/02 - Tasks/P1/E01/T04-Research source and provider baseline/evidence/round2_top5_summary_metrics.md`

| Acceptance criterion | Verification check | Red / baseline | Green: observed outcome |
|---|---|---|---|
| AC1 — Fixed queries by market & language | Round 1 (`20` queries) + Round 2 Top-5 (`10` queries, `51` facts) | N/A (empirical discovery benchmark) | Verified across all `5 EG-ar`, `5 EG-en`, `5 SA-ar`, `5 SA-en` (R1) + `3 EG-ar`, `2 EG-en`, `3 SA-ar`, `2 SA-en` (R2); `Exa`/`Brave Web`/`You`/`Firecrawl` achieved `20/20` HTTP success and `100%` relevant source discovery |
| AC2 — Measured cost & latency | Semaphore-isolated `api_latency_ms` + live API usage/cost payloads | Documented price lists only (unverified before runs) | Measured on all 640+ total calls; `Exa` `$0.004–$0.012`, `Brave Answers` `~$0.058`, `You Research` `$0.050`, `Firecrawl` `2.4–14.2 cr` |
| AC3 — Pre-call usage capping audit | Docs inspection + live `402`/`429` behavior | Open question (`OD-22`) | Audited across all 10 providers in `benchmark.md`; native-capable vs non-capable providers distinguished and mapped to `D-55` |
| AC4 — Unreachable source gaps | Live extraction against `fra.gov.eg`, `cbe.org.eg`, `sama.gov.sa`, `monshaat.gov.sa`, `ahram.org.eg` + search audit | Assumed uniform HTML/PDF access | Documented exact gaps: closed FB/WA/TG, WAF (`you+extract` on `cbe.org.eg`), PDF failures (`Browserbase`/`Scrapfly`), `ERECS.pdf` font encoding, `google.com/goto` redirects (`Serper`) |
| AC5 — Path, fallback & trial limits | Two-round comparative synthesis + quality/richness audit | Open decision (`OD-22`) | Final stack + fallbacks + trial limits (`Brave $5` 402 after ~29 calls, `Firecrawl 1000cr`, `Scrapfly 80%`, `You $100` one-time, `Serper 2.5k` one-time) documented |
| AC6 — Redacted evidence pack + reviewer | Secret scan across Vault task folder + reviewer sign-off entry | Raw `.env` keys in local sandbox only | Zero secrets verified via `grep`; reviewer recorded as `mohamed hossam` |

---

## Delivery

- Branch: `feature/P1-E01-T04-research-source-and-provider-baseline` (base commit `9251831`, target `epic/P1-E01-delivery-base-and-early-evidence`)
- Pull Request: [PR #19](https://github.com/mohamed-hossam1/busmora-docs/pull/19) (state: **Open**, targets `epic/P1-E01-delivery-base-and-early-evidence`)
- Jira status: Verified **In Review** on 2026-12-09 (statusCategory: `In Progress` / `In Review`, id `10002`, last status change `2026-12-09T03:26:32+02:00`). Per [[01 - Rules/Task Lifecycle Protocol]], **Done** requires verified merge of PR #19 into `epic/P1-E01-delivery-base-and-early-evidence`.
