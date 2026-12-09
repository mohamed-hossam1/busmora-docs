# KAN-11 — P1-E01-T04 — Research source and provider baseline

- Jira: [KAN-11](https://ammaralaa470.atlassian.net/browse/KAN-11) · Epic: `P1-E01` ([KAN-1](https://ammaralaa470.atlassian.net/browse/KAN-1)) · Last verified status: **In Review**, 2026-12-09 (see Delivery)
- Business capability: None (technical Week-1 research baseline; no feature folder per [[01 - Rules/Vault Conventions]])
- Branch & Target: `feature/P1-E01-T04-research-source-and-provider-baseline` → target `epic/P1-E01-delivery-base-and-early-evidence` in `busmora-docs`
- Reviewer (AC6): `mohamed hossam`

---

## الملخص النهائي وقرار الاختيار للتاسكات القادمة (Decision Baseline for `T07`, `T36`)

> هذا القسم هو المرجع التنفيذي المعتمد لبناء وضعَي **Quick Search** و **Deep Research** ومهمة **Site Crawling (`ai-crawl`)** وتثبيت حدود الميزانية والاستخدام في الأسابيع القادمة (`T07` resource ceilings و`T36` research engine). القياسات الكاملة لجميع الـ **11 أداة خارجية** في [[benchmark|benchmark.md]].

### 1) المعمارية المعتمدة حسب الدور (Clean Production Stack — 3 محاور أساسية + طوارئ أخيرة)

**المبدأ المعماري الحاكم (`FR-28` + `D-33` + `D-55`):**
بدلاً من شراء إجابات مغلقة (`Black-Box /answer` أو `/research`) من مزودين خارجيين أو تعقيد الصيانة بـ 4–7 مزودين متوازيين، تعتمد المنصة على **جلب مصادر خام عالية الدقة ونظيفة** ثم يقوم **BusMora LLM (`LiteLLM`)** بالتخطيط والتوليف والتحقق وفق سياق العميل وتحت تتبع `Langfuse` وسقوف `D-55`.

| الدور | المسار الأساسي (Primary) | التكميل / الاحتياط الأول (Fallback) | الحل الأخير للطوارئ (Last Resort Only) | المستبعد من كود الإنتاج (Rejected / Non-Core) |
|---|---|---|---|---|
| **1. Quick Search** *(سقف `SYS §2.2`: P95 ≤ 3 ثواني)* | **`Exa /search`** (`lite` `434ms`/`$0.004` أو `auto` `526ms`/`$0.007`, مع `userLocation="EG" \| "SA"` + `contents` مدمج) + **توليف داخل BusMora LLM** *(بلا Fetch إضافي)* | **`Brave web_search`** فقط إذا تعطل API الخاص بـ Exa (`5xx`/Timeout؛ `country="ALL"` لـ EG) | **`Browserbase /v1/search`** (`provider="parallel"` لفهرس مستقل ثالث، أو `"exa"` إذا نفد مفتاح Exa فقط؛ مقيد بحصة `1,000`/شهر المجانية) | **Serper.dev** (`783` حرف، `4/10` سوشيال أول 3، روابط `google.com/goto`)، **LangSearch** (بلا Geo/Lang)، **Bright Data SERP** (`10%–30%` ردود فارغة `HTTP 200`)، **Tavily Search** (أرجع بوست فيسبوك 2020 خاطئ في `EG-AR-01`)، **Brave Answers** (`HTTP 402` عند `~$0.058/طلب`)، **You.com `/research`** (رصيد `$100` مؤقت؛ يُستخدم اختيارياً للـ evaluation لا كمسار إنتاج دائم) |
| **2. Deep Research — Retrieval Fan-Out** *(سقف `SYS §2.2`: ≤ 5 دقائق)* | **BusMora Planner** يوزع الاستعلامات على:<br>① **`Exa /search`** (`auto`/`deep`) للوثائق الرسمية وPDFs والشركات (`9/10 OfficialTop3`)<br>② **`Brave news_search`** فقط للاستعلامات الزمنية الحديثة (`7–30d`, `547–950ms`، فهرس أخبار عربي مستقل) | **`Brave web_search`** إذا تعطل Exa أثناء جولة البحث | **`Browserbase /v1/search`** (`provider="parallel"` أو `"exa"`) إذا تعطل كل من Exa وBrave، تحت سقف `D-55` | — |
| **3. Deep Research — Selective Extraction Waterfall** *(فقط للروابط المفتقرة للنص الكافي)* | ① **`Local Direct Fetch` / `Scrapling`** (`≤ 3s timeout`, `$0`, + SSRF Guard) ← ② **`Exa /contents`** (`livecrawl="fallback"`, `452 ms P50`, `10/10` صالح، 2/2 PDF عربي، `$0.001/صفحة`) | **`Firecrawl /v2/scrape`** (للـ Cloudflare/PDF المعقد فقط، `9/10`، `19.1s P50`, أقوى تحكم رصيد) — أو **`Scrapfly`** (`cost_budget`) لـ WAF HTML فقط | **`Browserbase /v1/fetch` أو Cloud Session** للـ HTML/JS الثقيل إذا فشل الجميع *(يُمنع تمرير `.pdf` لـ Browserbase لأنه يرد `HTTP 400`)* | **Tavily Extract** (رمى `4.08M` HTML خام على `ahram` وضعيف في `cbe`؛ حذفه يزيل تعقيد التنظيف بدون توفير حقيقي أمام `$1/1k` في Exa)، **Jina Reader** (`7/10` فعلي بعد كشف Cloudflare `"Just a moment..."` على `ahram` و`salla` و`422` على `monshaat`؛ أبطأ `8.7s–42.7s`، وبدون Balance API)، **You.com Extract** (WAF على `cbe.org.eg`) |
| **4. Site Crawling (`ai-crawl`)** *(Onboarding & Competitor Crawls)* | **`Scrapling`** + `JSON-LD` extraction + **7-day Redis cache** (`D-32`) + SSRF guard داخل دور `ai-crawl` في `busmora-ai` | **`Exa /contents`** أو **`Firecrawl`** (للصفحات/المواقع المحمية بـ Cloudflare أو WAF التي يعجز عنها `Scrapling` محلياً) | **`Browserbase Fetch / Cloud Session`** لصفحات SPA/JS المحمية (`HTML` فقط، تحت سقف `D-55`) | **Bright Data Web Unlocker** (يتطلب بطاقة دفع) |

### 2) قواعد هندسية إلزامية في تنفيذ الفلو (`T36` & `ai-crawl` Engineering Guards)

1. **لا تكرار Fetch غير مبرر:** في `Quick Search` يُمنع تشغيل Waterfall Fetch بعد `Exa /search` حفاظاً على سقف `≤ 3 ثواني`. وفي `Deep Research` إذا أعاد `Exa /search` نصاً كافياً للرابط (`>= 1,500` حرف نظيف)، لا تُنفَّذ سلسلة الاستخراج لهذا الرابط.
2. **بوابة جودة إجبارية (`Quality Gate` ضد `Soft-200`):** لأن الاختبارات كشفت صفحات تحدي كابتشا وحظر ترجع `HTTP 200` (`"Just a moment..."`, `"Performing security verification"`, `"The requested URL was rejected"`, `"404"`, نصوص `< 400` حرف، أو ضخ `4.08M` HTML خام، أو ترميز PDF مشوش مثل `ERECS.pdf`)، يجب تمرير مخرجات كل خطوة على فحص صلاحية قبل التوقف والقبول.
3. **التوازي والمهل الصارمة:** خطوة الـ `Direct Fetch ($0)` تلتزم بمهلة `≤ 3–4 ثواني` وبمنع SSRF الصارم، وتعمل الروابط بالتوازي (`asyncio`) لا بالتتابع.
4. **عزل PDF عن Browserbase وScrapfly:** لا يُمرَّر أي رابط `.pdf` إلى `Browserbase /v1/fetch` (`HTTP 400`) ولا `Scrapfly` (يرجع Base64 PDF خام).

### 3) أرقام مرجعية أولية لـ `T07` (Cost & Latency Inputs)

- **Quick Search (`Exa lite/auto`):** P50 API latency = `434–526 ms` (20q) / `758–1,001 ms` (Top-5)؛ التكلفة = `$0.004–$0.007 / call`؛ الرصيد المتجدد = `$10/شهر`.
- **Arabic News Fast Path (`Brave news_search`):** P50 API latency = `547–950 ms`؛ التكلفة = `$0.005 / call`؛ الرصيد المتجدد = `$5/شهر` (~1,000 طلب).
- **Deep Search (`Exa search_deep`):** P50 API latency = `5.7–9.6 s`؛ التكلفة = `$0.012 / call`.
- **Selective Extraction (`Exa /contents`):** P50 API latency = `452 ms`؛ التكلفة = `$0.001 / page` (per content type). Fallback `Firecrawl /v2/scrape`: P50 = `19.1 s`.
- **ضابط التشغيل التلقائي (`AC3` + `D-55` + `NFR-06`):** `Exa` محمي بـ Hard Key Budget Cap (`PATCH /team/api-keys/{id}` → `402`)، و`Firecrawl` محمي بـ `/v2/credit-usage` + Key Caps. أما **`Brave`** و**`Browserbase`** (Last Resort) فلهما سجل `AC3 Non-Native` (بلا Pre-call Cap API رسمي)، ولذلك لا يُسمح باستدعائهما إلا عبر **سقف حتمي داخل المنصة (`D-55` deterministic per-task/monthly counter)** مقيد داخل الحصص المجانية.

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

- **Scope adjustment (agreed 2026-12-09):** `Scrapling` (retained `ai-crawl` adapter per `D-32`) was not benchmarked live in this search/extraction run per engineer instruction and should be smoke-tested when implementing/hardening `ai-crawl`. This record covers **11 external providers** (`Exa`, `You.com`, `Brave`, `Browserbase`, `Firecrawl`, `Tavily`, `LangSearch`, `Scrapfly`, `Bright Data`, `Serper.dev`, and `Jina Reader` on the 10 extraction URLs).
- **AC3 vs Production Stack reconciliation (agreed 2026-12-09):** Each provider's native pre-call capping capability is stated factually per AC3. Autonomous production relies primarily on capped **Exa** + **Firecrawl** (emergency) + local **Direct/Scrapling**, while keeping **Brave** (news/backup) and **Browserbase** (strict last-resort emergency only) locked inside deterministic in-app `D-55` ceilings and free monthly quotas.
- **No product code changes:** Isolated experiments lived in git-ignored `scratch/provider-benchmark/`.

---

## Decisions

- **Canonical constraints:**
  - [[../../../../../core/SYSTEM-ARCHITECTURE|SYSTEM-ARCHITECTURE.md]] (§1.3, §2.2, §9.5, §9.10, §11 OD-22, FR-24, FR-27, FR-28, NFR-06)
  - [[../../../../../strategy/decision-registry|decision-registry.md]] (`D-32` Scrapling exclusive to `ai-crawl`, `D-55` fixed per-task ceilings with graceful `partial` stop)
  - [[../../../../../planning/04-tasks-phase-1|04-tasks-phase-1.md]] (`P1-E01-T04`) & [[../../../../../planning/11-execution-contract|11-execution-contract.md]] (Week-1 completion contract)
  - [[01 - Rules/Task Lifecycle Protocol|Task Lifecycle Protocol]] & [[01 - Rules/Vault Conventions|Vault Conventions]]
- **Vault location choice (engineer-directed):** Stored under `Vault/02 - Tasks/P1/E01/T04-Research source and provider baseline/`.
- **API quirks discovered during benchmarking (for `T36` & `ai-crawl` adapters):**
  - **Brave Web/News:** Rejects `country="EG"` (`HTTP 422`); must pass `country="ALL"` with `search_lang="ar"`. `Brave Answers` with `enable_research=True` requires `stream=True` and forbids `enable_citations=True` (`HTTP 422`).
  - **Browserbase:** `parallel` search does not support `userLocation="EG"`; only `fast` (`exa`/`parallel`) and `parallel advanced` are in the 1,000 free monthly pool (`exa deep` is `$12/1k`). `/v1/fetch` rejects PDFs (`HTTP 400`).
  - **Exa:** Legacy custom-font Arabic PDFs (e.g. `mc.gov.sa/ar/ECC/ECC_Docs/ERECS.pdf`) can exhibit font-glyph noise; use readability gating and prefer official HTML (`laws.boe.gov.sa`) or `Firecrawl` fallback.
  - **You.com:** `/v1/answer` rejects `country="EG"` (`422`); `search_full_page` pulls navbars/404s; `/v1/extract` hit WAF on `cbe.org.eg/ar`.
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
| AC5 — Path, fallback & trial limits | Multi-round synthesis + architectural streamlining | Open (`OD-22`) | Clean 3-pillar stack + `Browserbase` last-resort backup + `Scrapling` `ai-crawl` alignment + all trial limits documented |
| AC6 — Redacted evidence pack + reviewer | Secret scan against `.env` keys + reviewer entry | Local `.env` only | `0` leaks verified across all task files; reviewer recorded as `mohamed hossam` |

---

## Delivery

- Branch: `feature/P1-E01-T04-research-source-and-provider-baseline` (targets `epic/P1-E01-delivery-base-and-early-evidence`)
- Pull Request: [PR #19](https://github.com/mohamed-hossam1/busmora-docs/pull/19) (state: **Open**)
- Jira status: Verified **In Review** on 2026-12-09 (linked `PR #19` via remote link `10000`). **Done** requires verified merge of PR #19 into `epic/P1-E01-delivery-base-and-early-evidence`.
