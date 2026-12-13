# Unified research report: Arabic-first bilingual LLM baseline

**BusMora — Jira P1-E01-T08 "Bilingual Arabic and English Model Baseline"**
**Synthesis date:** 2026-12-13. **Status:** a shortlist for engineering review, not a production model decision.
**Inputs:** four independent research reports (R1–R4, below), plus fact-checks against official vendor pages and searches made on 2026-12-13.

**How to read the evidence labels.**
- **[V]** checked against an official page on 2026-12-13.
- **[V-2]** confirmed by two or more independent secondary sources, but not by an official page.
- **[R#]** taken from an input report and not re-checked.
- **Not verified** means no primary source was found.
- **Requires testing** means the answer can only come from BusMora's own experiments.

> **Residency decision update (2026-12-13, engineer input).** The engineer has confirmed that BusMora does **not** need Frankfurt-pinned or EU-only inference: **worldwide processing is acceptable**. This settles Gate 1 (Part 10 row 7, Part 11 step 2).
>
> What changes:
> - **Residency is no longer a hard filter.** Every shortlisted model qualifies on its standard global pay-as-you-go endpoint.
> - **Simpler routes.** Use the Anthropic first-party API for Claude, the standard OpenAI API, the Gemini Developer API or Vertex `global`, Mistral's standard `api.mistral.ai`, and Alibaba's international endpoint. Bedrock, Vertex `eu`, Azure Data Zone EU and Mistral's EU endpoint become optional rather than required.
> - **Lower cost.** The +10% regional/EU uplifts (OpenAI regional processing, Mistral EU endpoint, possible Vertex EU) no longer apply, so OpenAI and Mistral per-call prices in this report should be read at list price. The EU figures are kept below for reference only. Budgets in Part 9 included the uplift inside the ×1.5 buffer, so they stay valid as conservative caps.
> - **More hosting options.** Together, Fireworks, Groq, DeepInfra and Cerebras serverless endpoints (US-hosted) become usable for open-weight models such as Qwen and Mistral Small, not only for anonymised bake-off prompts.
> - **Latency becomes the regional question.** Pick the provider region closest to Egyptian and Gulf users (and the backend), and measure p50/p95 from there rather than from Frankfurt.
>
> What does **not** change:
> - **Privacy and retention still matter.** Worldwide processing is a location decision, not a privacy waiver. Keep the Part 5.12 rules: no training on customer data, zero-data-retention or minimum retention where offered, signed DPAs, and no customer data sent to providers whose jurisdiction or terms BusMora's privacy review rejects. The DeepSeek first-party API (PRC) still needs an explicit privacy decision before customer data goes to it.
> - **The shortlists, the bake-off design and the $0.40 envelope** are unchanged.
> - Text below that says "EU route" or "Frankfurt" describes the original assumption. Where it conflicts with this note, **this note wins**.

**Conflict-of-interest note.** R1 was written earlier in this same session by the same assistant that wrote this synthesis. To offset that, R1 was scored against the same rules as the others, and its errors are corrected below like everyone else's.

| ID | Report | Research date | Length | Source style |
|---|---|---|---|---|
| **R1** | Claude Code deep research (`Arabic bilingual LLM shortlist.md`) | 2026-12-11 | ~81 KB | Mostly official vendor docs, arXiv/ACL papers and HF model cards; evidence tags [F]/[S]/[K] |
| **R2** | Antigravity (`P1-E01-T08-Arabic-Bilingual-LLM-Research-Report.md`) | 2026-12-11 | ~84 KB | Mostly Google-grounding redirect links (`vertexaisearch…`), OpenRouter, blogs; **references BusMora internal docs** (PRD, SYS §2.2, ADR-016, D-31/D-55, T04, T07) |
| **R3** | Gemini Neon (`busmora_p1_e01_t08_arabic_llm_research_gemini_neon.md`) | 2026-12-11 | ~70 KB | Mix of official docs, arXiv and aggregator/blog sources |
| **R4** | Google Search grounded (`deep_technical_research_report_…_googleSearch.md`) | 2026-12-13 | ~22 KB | Mostly blogs and aggregators (kevinwelter.com, benchlm.ai, waimakers, jazz.security), some OpenAI official pages |

All four reports could be read in full; none was truncated or inaccessible.

---

## Part 1 — Executive summary

1. **The central answer holds across all four reports.**
   - The best practical baseline today is a set of **closed frontier models, reached through EU-processing routes and LiteLLM**, with open-weight or EU-sovereign models as cost and sovereignty challengers.
   - **No public evidence exists that any current model (GPT-6.x, Claude 5.5, Gemini 4, Mistral 4, Qwen 4) writes native-quality Egyptian or Gulf marketing copy.** The deciding evidence must come from BusMora's own human-reviewed bake-off. All four reports agree on this, and the academic literature supports it (MSA drift, dialect steering only about 50% successful, LLM judges over-rating dialect output).

2. **Recommended Light-tier shortlist (5):**

   | Model | Price ($/1M in / out) | Role |
   |---|---|---|
   | `gpt-6-luna` | $0.10 / $0.50 | Anchor |
   | `claude-haiku-5-5` | $0.10 / $0.50 (≤100K prompt) | Anchor |
   | `gemini-3.5-flash-lite` | $0.30 / $2.50 | Google hedge; `gemini-3.1-flash-lite` at $0.25 / $1.50 is the cheaper variant |
   | `mistral-small-4` | $0.15 / $0.60, +10% on the EU endpoint | EU-sovereign Apache-2.0 option |
   | **Qwen slot** | `qwen3.8-flash` $0.15 / $0.47 hosted, or open-weight Qwen3.8-27B for a self-host path | Qwen challenger |

   **Reserve:** `gpt-6.1-terra`.

3. **Recommended Heavy-tier shortlist (5):**

   | Model | Price ($/1M in / out) | Role |
   |---|---|---|
   | `claude-sonnet-5-5` | $2 / $10 | Primary contender |
   | `gpt-6.2-sol` | $2 / $10 | Primary contender |
   | `gemini-4-hydrogen` | $1.50 / $7.50 | Primary contender |
   | `gpt-6.1-terra` | $1 / $5 | Budget heavy option |
   | `mistral-large-4` | Price conflicting: $0.68–$0.70 / $2.09–$2.10 promotional vs $1.36 / $4.18 list | EU-sovereign cost challenger |

   **Escalation benchmark only:** `claude-opus-5-5`.
   **Optional open-ecosystem slot:** `qwen4-max` (closed weights) or Qwen3.5-397B (open weights).

4. **The $0.40 per-task envelope holds only by design.**
   - Every heavy candidate fits easily for a **single** call. The most expensive shortlisted call is Opus at $0.18 for a 20k-in / 5k-out call.
   - Realistic agent loops break the envelope on Sonnet/Sol-class models once thinking tokens, an Arabic token premium and the EU uplift stack up. For example, 8 heavy calls plus thinking on Sonnet cost **$0.56**.
   - Tiered routing (light model for the intermediate steps) and prompt caching bring tasks back to **$0.06–$0.20**. They are architecture requirements, not optimisations.

5. **Residency (superseded: worldwide processing is accepted, see the note at the top; kept for reference).**
   - The Anthropic first-party API has **no EU option**, so Claude must go through Bedrock `eu.` profiles or Vertex `eu`. The Sonnet 5.5 EU profile `eu.anthropic.claude-sonnet-5-5` is confirmed on the AWS model card **[V-2]**.
   - OpenAI `eu.api.openai.com` is sales-gated and adds **+10%** **[V]**.
   - Mistral `api.eu.mistral.ai` adds **+10%** **[V-2]**.
   - **No shortlisted flagship has guaranteed Frankfurt-only pay-as-you-go inference.** The few Frankfurt-pinned options are older Gemini Flash models on Vertex `europe-west3`.

6. **Arabic-specialised models are not production APIs yet.**
   - Jais 3 is Apache-2.0 with native tool calling, but **self-host or enterprise Core42 Compass only**.
   - Fanar 2's API is gated, ALLaM 34B has no public API, humain-m3 is a research preview, and Mistral Saba is retired.
   - Use **Jais 3** (and optionally Fanar 2) as a *self-hosted dialect ceiling reference* in the bake-off, not as Phase-1 production candidates.

7. **The most important corrections to the input reports** (full change log in Part 4.4):
   - OpenAI's current flagship is **`gpt-6.3-astra` ($8/$40)**. Only R4 had it.
   - Claude IDs use **hyphens** (`claude-haiku-5-5`); R4's `claude-haiku-5.5` is wrong.
   - **Haiku 5.5 is not a sub-second model at default settings.** Artificial Analysis reports about 6.3s time-to-first-answer-token at Low effort **[V-2 snippet]**, which contradicts R2's "0.57s TTFT".
   - The detailed tokenizer ratio tables in R2/R3/R4 (Bayanat Labs index, AVELIN, the MDPI "Oct 2026" dialect study) **could not be verified** and are treated as unconfirmed.

---

## Part 2 — Original reports evaluation

### 2.1 Coverage inventory (Phase 1)

| Coverage item | R1 | R2 | R3 | R4 |
|---|---|---|---|---|
| Frontier models (exact IDs) | All 3 vendors, 4 rungs each; flagship `gpt-6.2-astra` (stale) | All 3; adds `gpt-5.4-mini`, `gemini-2.5-flash-lite`; astra price confused ($8–10/$40–50) | All 3, as a table with context and status | All 3; **only one with `gpt-6.3-astra`**; Claude IDs in wrong format; no Gemini prices |
| Arabic-focused models | 10 families with a 3-way availability split (research / weights / API) | 8 families; Core42 Compass; ALLaM tokenizer; Command A+ | 7 families; Core42 Compass One (Dec 7); ALLaM watsonx withdrawal | 5 families; brief |
| Open-weight and providers | Qwen 3.5/3.8, DeepSeek V4, Gemma 4, gpt-oss, Muse, Kimi, GLM; host-by-host prices | **Mistral Small 4 / Large 4**, Qwen4-35B-A3B, Qwen4-Max (closed), DeepSeek, Llama 4 | Mistral 4, Qwen 3.8/4, DeepSeek (MIT), Llama 4, Gemma 4 | Qwen3.8 Flash / 4 Max, DeepSeek, Llama 3.3, Mistral |
| Egyptian analysis | Deep (AL-QASIDA, ArabCulture-Dialogue, Sa'idi bias, Nile-Chat) | Medium (T07 pass/fail examples, Nile-Chat, ArzEn) | Medium–deep (DialectalArabicMMLU numbers, ArabCulture-Dialogue) | Shallow |
| Gulf analysis | Medium (UAE/KSA dialect-ID recall <10%, Alyah) | Medium (ALLaM/BALSAM KSA) | Medium (Gulf token premium; KSA scores) | Shallow |
| English and code-switching | Explicit gap (no benchmark); Arabizi slice | Strong practical examples; ArzEn/ZAEBUC | Practical examples; survey cites no benchmark | Brief |
| Benchmarks | 15 rows, 8-column audit | 6 rows | 10 rows incl. BALSAM, Palm, HELM | 4 rows |
| Pricing | Most complete (cached, batch, surcharges) | Broad incl. Mistral/Qwen/Cohere | Broad incl. batch and EU uplifts | Narrow, mostly OpenAI |
| Tokenization | Honest: one cross-vendor source; method described | Ratio table from unverifiable sources | Most detailed table, sources unverifiable | Cites an unverified MDPI study |
| LiteLLM / tools / JSON | Deepest (three JSON mechanisms, Groq limits, thinking_blocks, Arabic BFCL) | Strong practical advice (drop_params, Gemini schema stripping) | Strong provider table (Fireworks/Together/DeepInfra quirks) | Thin |
| Latency | AA at max effort only; vendor tok/s | Many low-effort numbers, mostly from OpenRouter or unverifiable | AA low-effort snapshot (one row looks copied) | None measured |
| EU / Frankfurt | 4-level matrix, most providers | Strong; ties to ADR-016 | Strong; Azure/Bedrock/Vertex details | Good 4-way framing, fewer providers |
| Privacy / retention | Deepest (developer vs provider; Anthropic conflict; Azure MAM end) | Medium | Medium–strong | Medium (oversimplified Bedrock) |
| Light/Heavy shortlists | 5 + 5 with reserves | 5 + 5 | 4 + 5 | 4 + 4 |
| Bake-off | 2 scenarios with per-model arithmetic; judge cost | 2 scenarios; ties to T07 held-out rule; reviewer hours | 2 scenarios; **gives human-review $ budget** | 2 scenarios; small |
| Sources | ~120 direct links, mostly primary | Many links, mostly opaque grounding redirects | ~90 links, mixed | ~20 links, mostly blogs |

### 2.2 Scores (0–10; one-line justifications in 2.3)

| Dimension | R1 | R2 | R3 | R4 |
|---|---:|---:|---:|---:|
| 1. Technical accuracy | 7 | 6 | 6 | 5 |
| 2. Source credibility | 8 | 5 | 6 | 4 |
| 3. Source freshness | 7 | 7 | 8 | 8 |
| 4. Research depth | 9 | 8 | 8 | 4 |
| 5. Arabic language coverage | 9 | 7 | 8 | 5 |
| 6. Egyptian dialect coverage | 8 | 7 | 7 | 4 |
| 7. Gulf dialect coverage | 7 | 6 | 7 | 4 |
| 8. Model coverage | 7 | 8 | 9 | 6 |
| 9. Benchmark quality | 9 | 6 | 8 | 4 |
| 10. Pricing accuracy | 7 | 7 | 7 | 6 |
| 11. Tokenization analysis | 7 | 5 | 6 | 4 |
| 12. Production readiness | 8 | 8 | 8 | 5 |
| 13. LiteLLM / integration accuracy | 9 | 8 | 8 | 4 |
| 14. Privacy and regional availability | 9 | 7 | 8 | 6 |
| 15. Practical relevance to BusMora | 7 | **10** | 7 | 6 |
| 16. Completeness of recommendations | 9 | 9 | 9 | 6 |
| **Mean** | **7.9** | **7.1** | **7.5** | **5.1** |

### 2.3 Qualitative assessment

**R1 is strongest overall (7.9). It is the best on evidence discipline, benchmarks, integration and privacy.**
- **Strengths:**
  - Nearly every number is tied to a primary source with an evidence tag.
  - Only R1 quantifies the MSA-drift problem with sources (ArabCulture-Dialogue ~0.45–0.5 dialect hit rate, LLM judges over-rating output, UAE/KSA dialect-ID recall of 5.8%/8.2%).
  - Most rigorous cost arithmetic, including thinking-token and Arabic-premium sensitivity.
- **Weaknesses:**
  - Missed **Mistral Small 4 / Large 4**, priced "Mistral Large" at a non-pinned $0.50/$1.50, and listed `gpt-6.2-astra` as the flagship.
  - Gave no low-effort latency at all.
  - Ignored BusMora's internal constraints (D-55, T04 search spend, T07 rubric).

**R2 is the most BusMora-specific (10/10 relevance) and the best on architecture fit.**
- **Strengths:**
  - Ties the shortlist to D-31 (central LiteLLM routing), D-55 (deterministic cost ceilings), the T04 search spend of $0.012–$0.035 per task, the T07 rubric and the held-out-set rule, and ADR-016 (provisional Frankfurt).
  - Best practical LiteLLM advice (do not set `drop_params=True` globally; Gemini strips Pydantic `minLength`/`maxLength`; separate tool nodes from schema nodes).
  - Includes Mistral 4, `qwen4-35b-a3b` and Command A+.
- **Weaknesses:**
  - Most citations are opaque `vertexaisearch` grounding redirects, so they cannot be audited.
  - Several numbers conflict with better sources: Haiku 5.5 "~0.57s TTFT", astra "$8–10/$40–50", ALLaM 34B "on IBM watsonx", and tokenizer ratios from unverifiable indexes.
  - Its internal references were **not independently checked**, because `busmora-docs` was not read in this synthesis.

**R3 has the best breadth and the best provider-quirk catalogue.**
- **Strengths:**
  - Widest model coverage.
  - Best benchmark list after R1 (BALSAM, Palm/PalmX, HELM).
  - Useful provider quirks: Fireworks `json_schema` disables reasoning output; Gemini `max_output_tokens` includes thinking tokens; Vertex regional location returns 404 for global-only models; Together passthrough endpoints disable ZDR.
  - Only report that gives a **dollar figure for human review**.
- **Weaknesses:**
  - The Sonnet 5.5 low-effort latency row duplicates the GPT-6 Luna row exactly (115–151 tok/s, 1.92–2.50s), which suggests a copy error.
  - Cites "HELM Arabic v2.0.0 (Jun 2026)" scores that could not be found.
  - Its tokenizer table rests on sources that could not be verified.
  - Recommends `drop_params=True`, which contradicts R2's safer advice.

**R4 is the weakest overall (5.1), but it was the most up to date on one critical fact.**
- **Strengths:**
  - Only report with **`gpt-6.3-astra`**, which is confirmed on the OpenAI pricing page on 2026-12-13.
  - Clear 4-way residency framing.
- **Weaknesses:**
  - Wrong Claude ID format (`claude-haiku-5.5`).
  - Says Falcon-H1-Arabic has "no public weights", which contradicts the TII Hugging Face blog cited by R1 and R3.
  - Defers Gemini pricing to "verify in GCP", although the public pricing page lists it.
  - Leans on law-firm and vendor blogs for privacy claims.
  - Oversimplifies Bedrock as "no retention by default", which ignores the Fable/Mythos 30-day covered-model retention that R1 and R3 document.

**No report wins every category.** The contribution matrix in Part 5.0 shows which report is best per category.

---

## Part 3 — Cross-report findings

### 3.1 Agreements (all four reports)

These points are retained in the unified view:
- Public benchmarks cannot select BusMora's production model.
- A private bilingual bake-off with native Egyptian and Gulf reviewers is mandatory.
- `gpt-6-luna` and `claude-haiku-5-5` cost $0.10/$0.50 per 1M tokens and are the cheapest frontier light models.
- `gpt-6.2-sol` and `claude-sonnet-5-5` cost $2/$10 and are the primary heavy contenders.
- Anthropic's first-party API has no EU residency; use Bedrock or Vertex.
- OpenAI EU residency is sales-gated, adds +10%, and covers the EU/EEA, not Frankfurt specifically.
- Jais 3 is the strongest Arabic-focused model but has no public serverless API.
- Mistral Saba is retired.
- Tool names and JSON keys should stay in English.

**Caution on agreement:** agreement does not prove a claim. Several of these points trace to the same few vendor pages; they were re-checked in Part 4.

### 3.2 Unique findings worth keeping (single-report insights)

| Finding | Report | Why it matters | Status |
|---|---|---|---|
| `gpt-6.3-astra` is the current OpenAI flagship ($8/$40) | R4 | Model naming and price | **Verified** on the OpenAI pricing page |
| LLM judges rate dialect output highly while a dialect classifier confirms the target dialect only ~50% of the time | R1 | Bake-off design: an LLM judge alone is unsafe | Verified (arXiv 2605.00119, read by R1; R3 cites the same paper) |
| UAE/KSA dialect-ID recall of 5.8%/8.2% | R1 | Automatic Gulf scoring is unreliable | Verified by R1 [F] |
| Arabic BFCL: 5–10% accuracy drop; English tool descriptions beat Arabic ones 322 to 37 | R1 (R3 cites the 5–10% figure) | Keep tool schemas in English | Verified (arXiv 2601.05101) |
| D-55 deterministic ceilings, T04 search spend $0.012–0.035 per task, T07 held-out rule | R2 | Shrinks the LLM budget inside $0.40; constrains the bake-off set | Taken from R2's reading of internal docs; **not re-checked here** |
| Gemini `responseSchema` drops Pydantic `minLength`/`maxLength`/`uniqueItems` | R2 | Validate after parsing | Not verified (plausible; test it) |
| Do not set `drop_params=True` globally (R2) vs set `drop_params=True` for fallbacks (R3) | R2 vs R3 | A silent drop of `response_format` breaks schemas | Resolved in Part 6 |
| Fireworks `json_schema` disables reasoning output | R3 | Provider quirk | Not verified |
| Together passthrough endpoints (Qwen3.6+/4-Max) disable ZDR | R3 | Privacy | Not verified |
| Mistral regional endpoint adds +10%, region `api.eu.mistral.ai` | R2, R3 | EU-sovereign route | **Verified** (Mistral docs via search) |
| Qwen4-35B-A3B Apache-2.0 open weights (Dec 2026); Qwen4-Max closed, API-only | R2 (R3 partly) | Licensing and self-host path | **Verified** by multiple outlets |
| `gemini-3.8-flash` doubles to $1.50/$7.50 on 1 Jan 2027 | R1, R2, R3 | Budget shock | **Verified** (AI Studio pricing) |
| `gemini-2.5-flash-lite` still priced at $0.10/$0.40 | R2 | Cheapest Google light fallback | **Verified** on pricing page, but on a deprecated-family track: use only as a temporary fallback |
| Azure modified abuse monitoring ending for models released on or after 1 Nov 2026 | R1 | Privacy | R1 [F]; not re-checked |
| Haiku 5.5 low-effort time to first answer token ≈ 6.3s | **This synthesis** (new) | Threatens the light-tier p95 ≤ 3s | **Partially verified** (AA page snippet) |

### 3.3 Contradictions (resolved in Part 4 or Part 6)

The main contradictions, all resolved below:
- OpenAI flagship ID and price.
- Claude ID format.
- Mistral Large 4 price.
- Haiku/Sonnet latency.
- ALLaM availability.
- Falcon-H1-Arabic weights.
- Command A price.
- Tokenizer ratios.
- Bedrock retention.
- `drop_params`.
- Whether Egyptian or Gulf is the harder dialect.

### 3.4 Important omissions across all reports

1. **Microsoft Foundry route for Claude.**
   - Anthropic's Haiku 5.5 page lists a Microsoft Foundry model ID **[V]**.
   - No report evaluated Azure Germany West Central / Data Zone EU for Claude 5.5. This is a possible third EU route.
2. **Rate limits from Egypt/Gulf and the Frankfurt backend.** No report measured round-trip latency from those regions.
3. **Output-safety behaviour on Arabic marketing.**
   - Examples: refusals for health, pharmacy or religious-season copy; over-filtering of Gulf slang.
   - None of the reports covered it, and it is a real risk for SMB categories (clinics, supplements).
4. **Prompt-caching behaviour through LiteLLM across fallbacks.** Only R3 mentions cache-sticky routing, and nobody quantified it.
5. **Batch/flex suitability for offline content generation.** This could halve heavy-tier cost for non-interactive deliverables; it was mentioned but not costed.
6. **Legal basis for Egypt/KSA → EU → US transfer chains.** Only R1 touched it (Egypt PDPL licence, SDAIA SCCs).

---

## Part 4 — Fact-checking and corrections

### 4.1 Claim-validation table

| # | Claim / finding | Reports | Evidence (checked 2026-12-13) | Status | Final conclusion |
|---|---|---|---|---|---|
| 1 | OpenAI flagship is `gpt-6.2-astra` | R1, R2, R3 | OpenAI pricing page lists **`gpt-6.3-astra`** $8/$40, cached $0.40, cache write $10 (30m) / $20 (12h); text still references "GPT-6.2 Astra" for background pricing | **Outdated** | Use `gpt-6.3-astra` as flagship; `gpt-6.2-astra` may still exist but is not the headline model |
| 2 | `gpt-6.3-astra` $8/$40, launched Dec 11 | R4 | Price matches the pricing page; launch date not confirmed | **Partially verified** | Price verified; date from R4 only |
| 3 | Astra costs "$8–10 / $40–50" | R2 | $10/$50 was the earlier `gpt-6-astra` (Sep 2026 secondary sources) | **Contradicted** | Current Astra is $8/$40 |
| 4 | `gpt-6.2-sol` $2/$10, `gpt-6.1-terra` $1/$5, `gpt-6-luna` $0.10/$0.50; cached $0.10/$0.05/$0.01 | All | OpenAI pricing page; also 30m cache-write $2.50/$1.25/$0.125 | **Verified** | Add cache-write prices (all reports omitted them) |
| 5 | +10% for regional processing on models released on or after 5 Mar 2026; background 30%/40% off | R1–R4 | OpenAI pricing page | **Verified** | — |
| 6 | Claude IDs `claude-haiku-5-5`, `claude-sonnet-5-5`, `claude-opus-5-5`, `claude-fable-5-2` | R1–R3 | Anthropic models overview | **Verified** | R4's dotted IDs (`claude-haiku-5.5`) are **wrong** and would fail in LiteLLM |
| 7 | Claude prices: Haiku from $0.10/$0.50, Sonnet $2/$10, Opus $4/$20, Fable $8/$40 | All | Anthropic models overview | **Verified** | — |
| 8 | Haiku 5.5 tokenizer ≈30% more tokens than Haiku 4.5 | R1, R3 | Haiku 5.5 overview page | **Verified** | The baseline is "vs Haiku 4.5", not "vs English" or "vs GPT" |
| 9 | Sonnet 5.5 / Haiku 5.5 thinking "always on" or cannot be disabled | R1 (Sonnet rejects disable) | Models overview lists Sonnet and Haiku 5.5 thinking as **"Adaptive"**, and Opus/Fable as **"Adaptive (always on)"**; default effort Haiku medium, Sonnet high | **Partially verified** | Opus/Fable are always on. For Sonnet/Haiku, use the lowest `effort`; whether `disabled` is accepted **requires testing** |
| 10 | Haiku 5.5 TTFT ~0.57s, 174–228 tok/s | R2 | AA release page snippet: ~243 tok/s (Max); time to first answer token **6.28s at Low**. A DeepLearning.AI snippet gives 237 tok/s | **Contradicted** (TTFT) / Partially verified (speed) | Do not assume a sub-second Haiku. Light-tier p95 ≤ 3s **requires testing** at minimum effort |
| 11 | Sonnet 5.5 low effort: 115–151 tok/s, TTFAT 1.92–2.50s | R3 | The row is identical to R3's Luna row and was not found independently | **Unsupported** | Treat Sonnet low-effort latency as Unknown |
| 12 | AA max-effort TTFT: Luna 46.9s, Sol 138.9s, Sonnet 251.4s, Haiku 169.8s, Hydrogen (xhigh) 40.3s | R1 | R1 [F] AA leaderboard | **Verified (R1)** | Shows max effort is unusable for both tiers; says nothing about low effort |
| 13 | `gemini-4-hydrogen` $1.50/$7.50; `gemini-3.8-flash` $0.75/$3.75 → $1.50/$7.50 on 1 Jan 2027; `gemini-3.5-flash-lite` $0.30/$2.50; `gemini-3.1-flash-lite` $0.25/$1.50; `gemini-2.5-flash-lite` $0.10/$0.40 | R1–R3 | AI Studio pricing page (hydrogen price per R1–R3; model listed) | **Verified** | R4's "verify in GCP console" is unnecessary for list prices |
| 14 | Vertex EU regional endpoints add +10% | R2, R3 | No official source found | **Not verified** | Ask Google; budget +10% as a conservative assumption |
| 15 | Frankfurt (`europe-west3`) ML processing guaranteed only for some Gemini Flash models | R1, R2, R3 | Vertex data-residency page lists Gemini 2.5 Flash (and 2.5 Flash Image) in europe-west3; R1/R3 also cite "Gemini 3.5 Flash" | **Partially verified** | No Gemini 4 or Claude model is confirmed Frankfurt-pinned |
| 16 | Bedrock EU geo profile `eu.anthropic.claude-sonnet-5-5` exists and keeps data in the EU | R3, R4 | AWS model card (via search); destination list confirmed for Sonnet 5 (Frankfurt source → Stockholm, Milan, Spain, Ireland, Paris), not 5.5 | **Partially verified** | EU residency yes; Frankfurt-only no. Haiku 5.5 `eu.` per R1; Opus 5.5 `eu.` per R3 only |
| 17 | Bedrock: "no retention by default / built-in ZDR" | R3, R4 | R1 documents covered-model (Fable/Mythos) 30-day retention and the cloud provider as processor | **Partially verified** | True for standard models under AWS terms; **not** for covered models |
| 18 | Mistral Large 4 $0.70/$2.10 | R2, R3, R4 | Third-party sources: $0.68/$2.09 promotional on 15 Oct; list $1.36/$4.18; "cheapest input rose 100%" | **Contradicted / unresolved** | Budget at **$1.36/$4.18 list** (conservative); confirm on mistral.ai |
| 19 | Mistral Large 4 ID `mistral-large-2610` | R2 | Docs/routers use `mistral-large-4` / `mistral-large-4-0`, version tag v26.10 | **Partially verified** | Use the alias from Mistral docs; confirm the snapshot ID |
| 20 | Mistral regional EU endpoint `api.eu.mistral.ai`, +10% | R2, R3 | Mistral docs (via search): 1.1× list; EU/EFTA data centres; control plane not regional | **Verified** | EU processing, not Frankfurt-pinned |
| 21 | Qwen4-35B-A3B is Apache-2.0 open weights (Dec 2026); Qwen4-Max is closed | R2, R3 | Multiple outlets (TechNode, Let's Data Science, The New Stack) | **Verified (V-2)** | R1's "Qwen 4 Max weight status Not verified" is now resolved: **closed** |
| 22 | `qwen3.8-flash` $0.15/$0.47 (Together) | R2, R3, R4 | Aggregators confirm; one change log says it was cut to $0.09/$0.28 on 23 Sep, another says Together raised Qwen3.8 Flash prices up to 68% | **Partially verified** | Price is volatile; re-check before the bake-off |
| 23 | Command A+ (`command-a-plus-05-2026`) $0.30/$1.50 | R2 | Aggregators disagree: $2.50/$10, $0.30/$1.50, Azure $0.80/$4.00 | **Unresolved** | Keep off the shortlist until Cohere confirms; Cohere reports 20% better Arabic tokenization |
| 24 | Command A $3.00/$10 | R3 | R1: $2.50/$10 (aggregators) | **Contradicted** (minor) | Use $2.50/$10, aggregator-only |
| 25 | ALLaM withdrawn from IBM watsonx 8 Jun 2026 | R3 (R1 secondary) | No IBM confirmation found; IBM regions page lists `allam-1-13b-instruct` in Dallas only (R1) | **Unsupported** (withdrawal) | ALLaM has no EU-routable API either way |
| 26 | ALLaM 34B available on IBM watsonx / HUMAIN IQ | R2 | Contradicted by R1/R3; not confirmed | **Contradicted** | ALLaM 34B: HUMAIN Chat only, Foundry "intended" (R1) |
| 27 | Falcon-H1-Arabic has no public weights | R4 | R1/R3 cite the TII HF blog with 3B/7B/34B releases; license wording conflicts | **Contradicted** | Weights published; license must be checked by legal |
| 28 | Jais 3: Apache-2.0, 0.9B–375B-A23B, 512K context, native tool calling, no hosted provider | R1–R4 | HF card (R1 [F]); arXiv 2611.10224 | **Verified** | — |
| 29 | Jais-3-375B ArabicMMLU 89.3%, AraIFBench 93.9% | R2 | Secondary pages citing the model card; vendor-reported | **Partially verified (vendor claim)** | Self-reported; no independent dialect generation evidence |
| 30 | Core42 Compass One (enterprise) serves Jais | R2, R3 | R3 cites an integrator article of 7 Dec 2026 | **Partially verified** | Enterprise contract, not self-serve |
| 31 | HELM Arabic v2.0.0 (Jun 2026) scores (Gemini 2.5 Flash 0.825, GPT-5.1 0.817…) | R3 | Not found; HELM Arabic (Dec 2025) and HELM Arabic Enterprise (May 2026) exist | **Unsupported** | Use HELM Arabic Enterprise (R1) instead |
| 32 | Arabic tokenizer ratios: ALLaM 0.93×, Tekken 1.24×, Qwen3.5+ 1.26×, o200k 1.36×, Gemma 4 1.48×, DeepSeek 1.65× (Bayanat Labs; AVELIN) | R2, R3 | Bayanat Labs index not found; AVELIN not checked | **Unsupported** | Keep as a hypothesis, not a fact. R2 and R3 share the numbers, likely from one source chain |
| 33 | Gulf (Kuwaiti) dialect +6.7% tokens vs MSA (+8.6% GPT-4o, +2.7% ALLaM), MDPI BDCC Oct 2026 | R3, R4 | Paper not found by search (the DOI cited by R3 was not resolved) | **Unsupported** | Plausible magnitude; must be measured |
| 34 | Arabic Tokenizers Leaderboard: Jais 1.668, o200k 2.115, Llama 3 2.374, Qwen1.5/2 2.444 tokens/word | R1 | HF jsonl (R1 [F]); corpus undocumented | **Verified (source exists)**, low methodological weight | Only reproducible cross-vendor number set; old tokenizers |
| 35 | Arabic BFCL 5–10% drop with Arabic queries | R1, R3 | arXiv 2601.05101 | **Verified** | Keep tool descriptions in English |
| 36 | ArabCulture-Dialogue: GPT-5 best judged quality, Gemini 2.5 Pro best dialect adherence (~0.505 vs 0.454) | R1, R3 | arXiv 2605.00119 | **Verified** | Predecessor evidence only; not transferable to GPT-6/Gemini 4 without testing |
| 37 | DialectalArabicMMLU: Egyptian easiest dialect; UAE/KSA hardest to identify | R1, R3 (R2 partly) | arXiv 2510.27543 | **Verified** | Comprehension only, ≤13B open models |
| 38 | LiteLLM issue #30026: `/v1/responses` ignores `eu.api.openai.com` base_url | R3 | Issue not found; LiteLLM docs say `openai/` Responses calls go to the configured `api_base` | **Unsupported** | Test EU routing explicitly; prefer `/chat/completions` until confirmed |
| 39 | Groq strict JSON only on gpt-oss-20b/120b, Qwen3.8-27B, Muse Spark Open; no tools or streaming in the same call | R1 (R3 partly) | Groq docs (R1 [F]) | **Verified (R1)** | — |
| 40 | Anthropic native structured outputs (`output_format` / `output_config.format`) on Haiku 4.5/5.5 and Sonnet/Opus 4.5+ | R1, R2, R3 | LiteLLM docs (R1 [F]); Claude docs (R3) | **Verified** | Header and field naming differ by source; follow current LiteLLM release notes |
| 41 | DeepSeek first-party API stores data in the PRC; trains on data | R1, R2, R3 | DeepSeek privacy policy (R1 [F]) confirms PRC storage; training claim not verified by R1 | **Partially verified** | Exclude the first-party API for customer data regardless |
| 42 | Gemini 4 Hydrogen ~43–44s TTFT at xhigh/default thinking | R2, R3 | R1 AA: 40.3s at xhigh | **Verified (order of magnitude)** | Cap `thinking_level` |
| 43 | Light-tier targets met "architecturally" by Luna/Haiku/Qwen | R4 | No measurement | **Requires practical testing** | — |

### 4.2 Verified prices used in this report (USD per 1M tokens; standard, global; checked 2026-12-13 unless noted)

| Model @ host | Input | Cached input | Output | Notes |
|---|---:|---:|---:|---|
| `gpt-6-luna` @ OpenAI | 0.10 | 0.01 | 0.50 | Cache write 30m $0.125 / 12h $0.25; EU +10% **[V]** |
| `gpt-6.1-terra` @ OpenAI | 1.00 | 0.05 | 5.00 | Cache write $1.25 / $2.50 **[V]** |
| `gpt-6.2-sol` @ OpenAI | 2.00 | 0.10 | 10.00 | Cache write $2.50 / $5.00 **[V]** |
| `gpt-6.3-astra` @ OpenAI | 8.00 | 0.40 | 40.00 | Cache write $10 / $20 **[V]** |
| `claude-haiku-5-5` | from 0.10 | 0.01 [R1] | from 0.50 | >100k prompt $0.50/$2.50 [R1, R2, R3] **[V for "from"]** |
| `claude-sonnet-5-5` | 2.00 | 0.10 [R1] | 10.00 | **[V]** |
| `claude-opus-5-5` | 4.00 | 0.20 [R1] | 20.00 | **[V]** |
| `gemini-2.5-flash-lite` @ AI Studio | 0.10 | 0.01 | 0.40 | Legacy family **[V]** |
| `gemini-3.1-flash-lite` @ AI Studio | 0.25 | 0.025 | 1.50 | **[V]** |
| `gemini-3.5-flash-lite` @ AI Studio | 0.30 | 0.03 | 2.50 | **[V]** |
| `gemini-3.8-flash` @ AI Studio | 0.75 → 1.50 | 0.075 → 0.15 | 3.75 → 7.50 | Change on 1 Jan 2027 **[V]** |
| `gemini-4-hydrogen` @ AI Studio | 1.50 | 0.075 | 7.50 | [R1, R2, R3, consistent]; model listed **[V]** |
| `mistral-small-4` @ Mistral | 0.15 | Not verified | 0.60 | EU endpoint 1.1× [R2, R3; regional uplift **V-2**] |
| `mistral-large-4` @ Mistral | 0.68–0.70 (promo) / **1.36 (list)** | Not verified | 2.09–2.10 / **4.18** | **Unresolved**; budget at list |
| `qwen3.8-flash` @ Together / Alibaba EU | 0.15 | Not verified | 0.47 | Volatile [V-2] |
| `qwen4-35b-a3b` @ Alibaba | 0.06 | 0.003 | 0.36 | [R2]; weights Apache-2.0 [V-2] |
| `qwen4-max` @ Alibaba / Fireworks / Together | 1.50 | 0.075 | 4.50 | Closed weights [V-2]; EU-scope price Not verified |
| Qwen3.5-397B-A17B @ DeepInfra | 0.45 | 0.22 | 3.00 | [R1] |
| DeepSeek V4.1 Flash @ Together / Fireworks | 0.30 | 0.006 | 1.20 | [R1, R2, R3] |
| Jais 3 / Fanar 2 | Self-host | — | — | H100 ~$2.90/hr, H200 ~$3.49/hr (DeepInfra) [R1]; $2–4/hr generic [R2, R3] |

### 4.3 Unresolved uncertainties (keep them visible)

- **Mistral Large 4 list price.** The figure differs by about 2× between sources.
- **Vertex EU uplift.**
- **Qwen3.8 Flash price volatility.**
- **Command A+ pricing.**
- **Whether Sonnet/Haiku 5.5 accept thinking `disabled`.**
- **Bedrock `eu.` availability for Opus/Haiku 5.5**, which is documented only in R1/R3 notes.
- **Every Arabic tokenizer ratio for current models.**
- **Whether BusMora's internal docs say what R2 says.** These are D-55, T04, T07 and ADR-016; the engineering team should confirm.

### 4.4 Change log: the most important corrections versus the original reports

0. **Residency assumption changed (2026-12-13, engineer input).** Frankfurt/EU-only processing is no longer required; worldwide processing is accepted. See the note at the top of this report for the consequences.

1. **Model ID and price fixes.**
   - Flagship OpenAI model corrected to `gpt-6.3-astra` $8/$40 (R1/R2/R3 outdated; R2's $8–10/$40–50 corrected).
   - Claude IDs corrected to the hyphen form (R4).
   - Mistral Large 4 price flagged as conflicting and budgeted conservatively at list (R2/R3/R4 used the promotional or aggregator price).
   - Mistral Large ID normalised to `mistral-large-4`.
   - Qwen4-Max confirmed closed-weight, settling R1's open question; Qwen4-35B-A3B confirmed Apache-2.0.
2. **Latency.**
   - R2's sub-second Haiku TTFT replaced by the AA Low-effort figure of ~6.3s, with p95 ≤ 3s for Haiku reclassified as "requires testing".
   - R3's duplicated Sonnet row removed.
3. **Tokenization.** All "Bayanat Labs / AVELIN / MDPI Oct 2026" ratios (R2/R3/R4) downgraded to unsupported. The R1 method (free offline counting plus vendor token-count endpoints) becomes the required first experiment.
4. **Availability.**
   - Falcon-H1-Arabic weights confirmed published (R4 corrected).
   - ALLaM watsonx claims (R2's availability, R3's withdrawal date) both downgraded.
   - HELM Arabic v2.0.0 (R3) removed in favour of HELM Arabic Enterprise.
5. **Privacy.** Bedrock "zero retention" (R4) qualified by the covered-model retention rule.
6. **Integration.** The `drop_params` conflict between R2 and R3 resolved (Part 6). LiteLLM issue #30026 (R3) marked unsupported; EU-routing is to be tested.
7. **Additions none of the reports had.**
   - OpenAI cache-write prices.
   - Microsoft Foundry as a Claude route.
   - Output-safety and refusal risk for SMB categories.
   - Unified bake-off arithmetic with both tiers costed separately.

---

## Part 5 — Unified technical research

### 5.0 Contribution matrix (which report to reuse per category)

| Research category | Strongest report | Why | What to reuse | Corrections needed |
|---|---|---|---|---|
| Frontier closed models | R1 (IDs, lifecycle) + R4 (newest flagship) | R1 is the fullest lineup with deprecations; R4 has `gpt-6.3-astra` | R1 lifecycle table; R4 flagship | R1: flagship name; R4: Claude IDs |
| Arabic-focused models | R1 | 3-way availability split per family | R1 table plus Core42 Compass (R2/R3) | ALLaM watsonx status unresolved |
| Open-weight multilingual | R3 (breadth) + R2 (Mistral 4/Qwen4) | Widest coverage, licences | Mistral 4 and Qwen4 licensing | Mistral Large 4 price |
| Egyptian dialect | R1 | Quantified MSA drift, Cairene bias, Nile-Chat | All evidence bullets | — |
| Gulf dialect | R1 + R3 | Dialect-ID recall, Alyah; R3 DialectalArabicMMLU KSA numbers | Both | — |
| Arabic benchmarks | R1 (+ R3 BALSAM/Palm) | Most rows, best per-benchmark audit | R1 table + BALSAM/Palm rows | Drop "HELM v2.0.0" |
| Model pricing | R1 (completeness) + R2/R3 (Mistral/Qwen) | Cached/batch/surcharge detail | Merged table (4.2) | Astra, Mistral L4 |
| Arabic tokenization | R1 (method honesty) | Only verifiable cross-vendor data plus a reproducible method | Method + leaderboard | R2/R3 ratios → hypotheses |
| LiteLLM compatibility | R1 + R2 | R1 has the three JSON mechanisms; R2 has drop_params and Gemini validator stripping | Both | — |
| Tool calling and structured output | R1 + R3 | Arabic BFCL; provider quirk table | Both | Verify R3 quirks |
| Latency and performance | None adequate | R1 max-effort only; R2/R3 low-effort numbers unreliable | AA method | New AA Low figure for Haiku |
| EU data residency | R1 (+ R3 Azure/Bedrock detail, R2 ADR-016 tie-in) | 4-level matrix across most providers | R1 matrix + R3 Azure notes | Sonnet 5.5 `eu.` now confirmed |
| Privacy and retention | R1 | Developer-vs-provider distinction; Anthropic conflict | R1 | — |
| Marketing-specific | R2 (product fit) + R1 (evidence) | R2: T07 pass/fail examples, fabrication as critical defect; R1: evidence vs hypothesis | Both | — |
| Light shortlist | Merged | R2/R3 add Mistral Small 4; R1 adds Qwen3.8 | See Part 7 | Haiku latency |
| Heavy shortlist | Merged | R2 adds Terra as budget heavy and Mistral Large 4 | See Part 8 | — |
| Bake-off cost | R1 (arithmetic) + R3 (human $) + R2 (T07 held-out rule) | — | See Part 9 | R4 under-scoped |

### 5.1 BusMora requirements and selection criteria (consolidated)

- **Light tier** (routing, intent, entity/JSON extraction, quick replies):
  - p95 ≤ 3s end-to-end from the production backend region (no longer assumed to be Frankfurt).
  - Strict schema output and reliable tool calling with Arabic, Egyptian, Gulf and code-switched input.
  - Cost well below $0.001 per call.
- **Heavy tier** (strategy, diagnosis, campaign and long-form copy):
  - ≤ 30s per content piece, at ~$0.40 per *task* (many calls), inclusive of search/tool spend.
  - Per R2's reading of T04, search spend is $0.012–0.035; per D-55, a deterministic ceiling that stops with a `partial` result.
- **Selection order:**
  1. ~~EU-processing route exists~~ — **no longer a filter**; worldwide processing is accepted (2026-12-13). A signed DPA and acceptable retention terms remain required.
  2. Native tools plus schema enforcement through LiteLLM.
  3. Cost inside the envelope under multi-call loops.
  4. Dialect and marketing quality, which only the bake-off can measure.
- **Internal product rule (R2, from T07 §4):** stiff MSA delivered to a Cairo audience is a *fail*, not a style choice. Fabricated stats or testimonials are a *critical* defect (T07 §3.1). Both shape the rubric.

### 5.2 Frontier closed models (current as of 2026-12-13)

**OpenAI** **[V]**
- `gpt-6-luna`, `gpt-6.1-terra`, `gpt-6.2-sol`, `gpt-6.3-astra`. All have 1.05M context and 128K output [R1, R3].
- Luna and Terra accept `reasoning: none`; Sol does not [R1, R3; per model pages].
- Shutdowns:
  - The `gpt-5` family shut down on 11 Dec 2026.
  - `gpt-4o` and `gpt-4.1` follow on 14 Jan 2027.
  - `gpt-5.1` and `gpt-5.4-nano` follow on 1 Apr 2027 [R1].
- Do not build on `gpt-5.4-mini` (R2) given the lifecycle risk.

**Anthropic** **[V]**
- `claude-haiku-5-5`, `claude-sonnet-5-5`, `claude-opus-5-5`, `claude-fable-5-2`. All have 1M context, 128K output and a June 2026 cutoff.
- Thinking is adaptive on Sonnet and Haiku, and always on for Opus and Fable.
- Routes listed on the model pages: Claude API, Bedrock, Google Cloud, Microsoft Foundry and Claude Platform on AWS.
- Fable/Mythos are "covered models" with mandatory 30-day retention [R1, R3]. Excluded on cost and privacy grounds.

**Google** **[V pricing page]**
- Flagships: `gemini-4-carbon`, `gemini-4-neon`, `gemini-4-hydrogen`.
- Flash models: `gemini-3.8-flash` (price doubles on 1 Jan 2027), `gemini-3.5-flash-lite`, `gemini-3.1-flash-lite` (R2 says it retires May 2027; not verified) and legacy `gemini-2.5-flash-lite`.
- On Gemini 3+, thinking cannot be fully disabled. Flash 3.7/3.8 reject `minimal`, and temperature below 1.0 can loop [R1 via LiteLLM docs].
- `max_output_tokens` includes thinking tokens [R3].

**Arabic evidence for all three vendors** comes from the previous generation only:
- AA Arabic index: Gemini 3.1 Pro 93, Claude Opus 4.6 92.
- ArabCulture-Dialogue: GPT-5 best on judged quality; Gemini 2.5 Pro best on dialect adherence.
- **No current-generation Arabic, dialect or marketing results exist from any vendor or independent evaluator** (all four reports agree).

### 5.3 Arabic-focused models

| Family | Weights / licence | Commercial access | Dialect evidence | Role for BusMora |
|---|---|---|---|---|
| **Jais 3** (MBZUAI IFM + Inception, Oct 2026) | Apache-2.0; 0.9B–375B-A23B; 512K | No public PAYG API; Core42 Compass/Compass One (enterprise) | Vendor: Egyptian + Gulf training; 375B ArabicMMLU 89.3 (vendor) | **Self-hosted dialect ceiling reference** (32B on 1–2 GPUs) |
| **Fanar 2 27B** (QCRI, Mar 2026) | Apache-2.0 (Gemma-3 base terms to review) | Gated `api.fanar.qa`; no prices | Card lists Egyptian/Gulf/Levantine; Fanar-2.0-Tools allows `tool_choice` auto/none only | Optional reference if access is granted |
| **ALLaM** (SDAIA/HUMAIN) | 7B preview open (4K context); 34B closed | HUMAIN Chat; Foundry "intended"; watsonx status unresolved | Strong MSA/KSA; tends to answer dialect in MSA (arXiv 2508.17378) | Not viable via API |
| **Falcon-H1-Arabic** (TII, Jan 2026) | Weights published; licence wording conflicts | No API | OALL 75.36 (34B); AraDiCE ~50–55 | Not viable |
| **Nile-Chat** (Egyptian + Arabizi) | Gemma-3 derivative | None | Best dialect average on DialectalArabicMMLU among small models | Research reference for Egyptian prompts |
| **Command R7B Arabic / Command A / A+** (Cohere) | CC-BY-NC weights | Cohere API; EU residency on direct API not verified | R7B MSA-only, weak UAE/KSA | Not shortlisted |
| **humain-m3** | Promised | Gated research preview | Unknown | Watch list |
| **Mistral Saba** | — | **Retired 2025-09-30** | — | Excluded |

### 5.4 Open-weight multilingual models and hosts (the model is not the host)

- **Qwen.**
  - **Arabic evidence:** the only family with current Arabic leaderboard evidence (QIMMA #1 Qwen3.5-397B, 68.06; HELM Arabic top open model).
  - **Open-weight options:** Qwen3.8-27B (Apache-2.0; Groq preview $0.80/$4.00, DeepInfra $0.15/$1.875 discounted, Cerebras ~1,850 tok/s) and Qwen4-35B-A3B (Apache-2.0, 1M context, AA intelligence 25; R2 reports only 27–72 tok/s on OpenRouter, a latency risk).
  - **Hosted closed:** `qwen3.8-flash` and `qwen4-max`.
  - **EU route:** Alibaba Model Studio in Frankfurt with EU scope. The DPA, the ZDR terms and corporate-parent governance must be reviewed (R2, R3).
- **Mistral.**
  - **Small 4:** Apache-2.0, 256K context.
  - **Large 4:** 1M context, ~52B active, custom licence (SaaS use allowed per R2).
  - **EU route:** `api.eu.mistral.ai` at 1.1× **[V-2]**.
  - **Tokenizer:** Tekken is claimed 3× better on Arabic than Mistral's old tokenizer **[R1, Mistral]**.
  - **Arabic evidence:** **No current Arabic or dialect evidence.** R3 notes legacy Mistral Large was weak on BALSAM.
- **DeepSeek V4.1 Flash / V4 Pro.**
  - Licence: MIT per R3 (not re-verified).
  - Cheap. Never use the first-party API (PRC storage).
  - Western hosts' serverless endpoints are US-based.
  - Arabic is Unknown.
- **Gemma 4.** Apache-2.0. Gemma 4 31B is the best open model on HELM Arabic Enterprise (0.738). Self-host candidate only.
- **Llama 4 / Muse Spark Open.**
  - Custom licences.
  - Llama 3.3 70B shows a large English-to-Arabic drop (14.7pp vs 6.9pp for Qwen3-32B; R3, vendor-cited).
  - Not shortlisted.
- **Hosts.**
  - Together, Fireworks, Groq, DeepInfra and Cerebras offer fast serverless, but **US-based**. EU is available only on dedicated or enterprise tiers.
  - Originally fine only for anonymised bake-off prompts. **With worldwide processing accepted, they are usable for customer data too**, subject to the provider's DPA and retention terms.

### 5.5 Egyptian, Gulf, English and mixed-language capability (evidence vs hypothesis)

**Evidence.**
- Models understand dialect better than they generate it.
  - AL-QASIDA: models "default to MSA".
  - AraDiCE: models encode dialect better than they generate it.
  - ArabCulture-Dialogue: dialect hit rate ~0.45–0.5 for GPT-5 and Gemini 2.5 Pro, while LLM judges rated the outputs highly.
- "Egyptian" in benchmarks means Cairene.
- Gulf sub-dialects are poorly separable by classifiers (UAE/KSA recall <10%).
- Emirati idioms are hardest for every model size.

**Egyptian vs Gulf difficulty is disputed.**
- AraDiCE says Gulf generation is easier because it is closer to MSA.
- DialectalArabicMMLU says Egyptian comprehension is easiest.
- **Reconciliation (hypothesis):** Gulf "success" partly rewards MSA-adjacent text, which classifiers cannot catch. **Gulf therefore needs more human review, not less.**

**Code-switching.**
- No benchmark exists.
- Only Jais 2 and Nile-Chat claim Arabizi or code-switching.
- Must be tested with brand names, SKUs, currencies and hashtags inline (R2 and R3 give good test examples).

**English.** All four reports assume frontier English quality is excellent; that is not in dispute. The risk is the *Arabic* side and *switching* between the two.

### 5.6 Arabic benchmarks and leaderboards (consolidated)

| Benchmark | Measures | Egyptian | Gulf | Generation? | English? | Use for BusMora |
|---|---|---|---|---|---|---|
| ArabicMMLU, MMMLU / Global-MMLU Arabic, QIMMA, OALL v2, HELM Arabic | MSA knowledge MCQ | No | No | Minimal | Some parallel | Literacy floor only |
| HELM Arabic Enterprise (May 2026) | Style-adherent business writing, finance, UAE law | No | No | **Yes** (formal MSA) | No | Best public proxy for formal copy; notes models add unsupported facts |
| BALSAM (2025) | 78 tasks incl. creative writing, dialect MT | Partial | Partial (KSA) | Yes | MT only | Useful blind generative screen |
| AraGen / 3C3H + Arabic IFEval | LLM-judged chat; instruction following | Unknown | Unknown | Yes | IFEval paired | Cheap bilingual IFEval check |
| DialectalArabicMMLU (LREC 2026) | Dialect comprehension | **Yes** | **Yes** (KSA, UAE) | No | Yes | Light-tier comprehension proxy |
| AraDiCE | Dialect QA, culture, generation | Yes | Yes | Partly | Partial | Dialect screen |
| ArabCulture-Dialogue (Apr 2026) | Dialect steering in generation | **Yes** | **Yes** | **Yes** | No | **Most relevant public method** |
| AL-QASIDA / AMIYA (VarDial 2026) | Dialect fidelity of generation | Yes | Yes (Saudi, Kuwaiti) | **Yes** | DA↔EN | Reuse the method (ADI2, ALDi) |
| Palm / PalmX | Cultural instructions, 22 countries | Yes | Yes | Yes | No | Seasonal/cultural prompts |
| Alyah (Jan 2026) | Emirati knowledge and idioms | No | UAE | No | No | UAE idioms; TII built both benchmark and winner |
| Arabic BFCL (Jan 2026) | Tool calling in Arabic | — | — | — | Yes | Tool-routing design |
| Code-switching / Arabizi | **None found** | — | — | — | — | **Gap: BusMora must build it** |

**Verdict (unanimous and supported):** public benchmarks can *filter* candidates but cannot *select* one. A private, rotated, human-reviewed bilingual set is required (designed in Part 9).

### 5.7 Marketing-specific language quality

- **Translationese.**
  - Literal calques such as «اطلق العنان لإمكانياتك» and «حلول مبتكرة مصممة خصيصاً لك» are the core product risk (R2, R3).
  - It is detectable only by native reviewers. An LLM judge is insufficient, per the ArabCulture-Dialogue evidence.
- **Sycophantic fabrication** (invented stats or testimonials) is a T07 critical defect (R2). HELM Enterprise found models "added unsupported facts" (R1). Diagnosis and copy prompts must test honest uncertainty labelling.
- **Hypotheses to test, not conclusions:**
  - Sonnet 5.5 and Sol lead on brand voice and diagnosis.
  - Gemini 4 leads on strict dialect adherence (extrapolated from Gemini 2.5 Pro).
  - Mistral 4 and Qwen are cheaper but weaker on Egyptian humour and Gulf idiom.
  - E-commerce descriptions in light MSA are where cheap light models are most likely to suffice.

### 5.8 LiteLLM, tool calling and structured output (consolidated)

| Route | LiteLLM prefix | Tools | Schema enforcement | Key caveat |
|---|---|---|---|---|
| OpenAI / `eu.api` | `openai/` (+ `api_base` for EU) | Native, strict | Native strict `json_schema` | Test EU base URL on both `/chat/completions` and `/responses` |
| Anthropic direct | `anthropic/` | Native | Native `output_format`/`output_config` on Haiku 5.5 and Sonnet/Opus 4.5+ | No EU; pass back `thinking_blocks` in tool loops (`modify_params=True`) |
| Claude on Bedrock EU | `bedrock/eu.anthropic.claude-…-5-5` | Native | Verify LiteLLM's mapping on Bedrock | Bedrock batch unsupported for Sonnet 5.5 (R3) |
| Claude on Vertex / Foundry | `vertex_ai/`, `azure_ai/` | Native | Verify | Foundry route not evaluated by any report |
| Gemini on Vertex | `vertex_ai/` | Native | `responseJsonSchema` | Validators may be stripped (R2); thinking counts against `max_output_tokens` (R3); regional 404 for global-only models (R3) |
| Mistral EU | `mistral/` + `api_base=https://api.eu.mistral.ai/v1` | Native | `json_schema` | Confirm per-model support on the EU endpoint |
| Alibaba Frankfurt | `dashscope/` or `openai/` + workspace `api_base` | Native | Model-dependent (`json_object` vs `json_schema`) | Workspace-dedicated domain required (R2) |
| Groq / Fireworks / Together / DeepInfra | Native prefixes | Native | Provider-specific; Groq strict on a subset only; no tools with schema in one Groq call | US serverless; Fireworks schema mode may disable reasoning (R3) |
| Jais 3 / Fanar (self-host) | `hosted_vllm/` or `openai/` + `api_base` | Jais 3 native (`k2_horizon` parser); Fanar auto/none only | vLLM/SGLang guided decoding (not verified) | **LiteLLM `inception/` is Inception Labs (Mercury), not Jais** (R1) |

**LangGraph and fallback rules.**

1. **Resolving `drop_params` (R2 vs R3).**
   - Do **not** set `litellm.drop_params=True` globally. Set it only on the reasoning-parameter fields inside cross-vendor fallback groups, and never allow `response_format` or `tools` to be dropped silently.
   - Enforce this with capability checks at startup (`get_supported_openai_params`, `supports_response_schema`) and in-graph Pydantic parse-and-retry.
   - **Why:** R2's failure mode (unparsed prose reaching the router) is worse than R3's (400 errors on failover). R1's "group fallbacks by capability" makes both safe.
2. **Group fallbacks by** (a) schema mechanism, (b) tool support, (c) reasoning controls and (d) **EU-residency status**, so that a failover cannot route EU data to a `global` endpoint.
3. **Keep tool names, keys and descriptions in English.** Copy Arabic values verbatim into explicitly named fields (e.g. `caption_ar`). Include Arabic and code-switched tool-routing cases in the bake-off. Expected degradation is 5–10% (Arabic BFCL; no frontier-API data).
4. **Separate tool-calling nodes from final schema-serialisation nodes** (R2). This avoids Gemini's and Groq's tool-plus-schema limits.

### 5.9 Arabic tokenization efficiency

**Verified facts.**
- Claude 4.7+ and 5.5 count ~30% more tokens than Haiku 4.5 for the same text **[V]**.
- The one cross-vendor Arabic leaderboard ranks Jais (old) 1.67 < o200k 2.12 < Command R 2.15 < Gemma 1 2.20 < Llama 3 2.37 < Qwen1.5/2 2.44 tokens/word. These are old tokenizers and the corpus is undocumented [R1].
- OpenAI's GPT-4o example shows one Arabic sentence dropping from 53 to 26 tokens between cl100k and o200k.
- Cohere reports Command A+ is 20% more token-efficient on Arabic than its predecessor [V-2].

**Unverified (treat as hypotheses).**
- R2/R3 ratio tables: ALLaM 0.93×, Tekken 1.24×, Qwen3.5+ 1.26×, o200k 1.36×, Gemma 4 1.48×, DeepSeek 1.65× vs English.
- R3/R4: Gulf +6.7% vs MSA.

The ranking direction is plausible: Arabic-vocabulary models are most efficient and DeepSeek least. **No number should enter cost models until measured.**

**Required first experiment (free, from R1).**
1. Build a parallel set of EN / MSA / Egyptian / Gulf / code-switched marketing snippets, plus FLORES-200 and MADAR.
2. Count it offline with `tiktoken` and HF `AutoTokenizer`.
3. Count it with Anthropic `count_tokens` and Gemini `countTokens`.
4. Report each model's token premium per variety, separately for input and output.

### 5.10 Latency and production availability

**Measured so far.**
- AA at max/high effort shows thinking dominates: 40–250s+ time to first answer token for Luna, Sol, Sonnet, Haiku and Hydrogen-xhigh.
- At Low effort, AA reports Haiku 5.5 at ~6.3s TTFAT [V-2 snippet], already above the light-tier 3s p95 target.
- GPT-6 Luna Low is reported at 1.92–2.50s (R3, AA); not independently re-checked.
- Vendor-stated throughput:
  - Cerebras: gpt-oss-120b ~3,000 tok/s, Qwen3.8-27B ~1,850 tok/s.
  - Groq: Qwen3.8-27B ~450 tok/s.

**Implications.**
- For the light tier, **`reasoning: none` (Luna, Terra) is the only documented way to disable thinking**. Haiku and Gemini Flash-Lite must be measured at their minimum effort.
- For the heavy tier, cap Gemini `thinking_level` and the Claude/OpenAI `effort` setting, and stream output.

**Rate limits.** R2 lists rate-limit tiers for Anthropic and OpenAI without primary sources. Treat them as Not verified; measured latency from the Frankfurt backend is Unknown.

### 5.11 EU / Frankfurt availability (4 levels)

| Route | (1) EU infrastructure | (2) EU data residency | (3) Frankfurt-guaranteed inference | (4) Contractual basis |
|---|---|---|---|---|
| OpenAI `eu.api.openai.com` | Yes | **Yes** (EEA+CH; sales-gated; +10%; region fixed per project) | No | OpenAI DPA (Ireland entity per R3) |
| Azure OpenAI / Foundry | Yes (Germany West Central) | Data Zone EU (EU processing) | Only Standard/Regional deployments in GWC; per-model **Not verified** | Microsoft DPA + EU Data Boundary |
| Anthropic first-party | No | **No** (`us`/`global`) | No | — |
| Claude @ Bedrock `eu.` | Yes (eu-central-1 source) | **Yes**: Sonnet 5.5 confirmed; Haiku/Opus per R1/R3 | **No** (routes across ~6 EU regions) | AWS DPA; cloud is the processor |
| Claude @ Vertex `eu` | Yes | Yes for listed models (Sonnet 5.5/Opus 5.5 listing not confirmed) | No | Google Cloud terms |
| Claude @ Microsoft Foundry | Yes | **Not evaluated** | Not evaluated | Microsoft DPA |
| Gemini @ Vertex | Yes | `eu` multi-region; per-model for Gemini 4 Not verified | Only some Gemini Flash models in `europe-west3` | Google Cloud DPA |
| Gemini Developer API (AI Studio) | — | **No** | No | Gemini API terms (paid tier: no training) |
| Mistral `api.eu.mistral.ai` | Yes | **Yes** (EU/EFTA; control plane not regional) | No | Mistral DPA; EU company |
| Alibaba Model Studio Frankfurt | Yes | EU scope when selected | Frankfurt endpoint and storage; inference EU-wide (R1) | Review DPA and parent entity |
| Together / Fireworks / Groq / DeepInfra / Cerebras | Dedicated/enterprise only | No on serverless | No | Provider DPAs; ZDR ≠ residency |
| DeepSeek API | — | **No (PRC)** | No | — |
| Self-host (EU GPU) | Yes | BusMora-controlled | Possible if the DC is contracted in Frankfurt | BusMora contracts |

**Decision (resolved 2026-12-13):** the engineer confirmed that neither Frankfurt-pinned inference nor EU residency is required; **worldwide processing is accepted**. Every shortlisted model qualifies on its standard global endpoint, and the table above is kept only as reference for a future EU-customer requirement.

### 5.12 Data privacy and retention (developer vs provider)

| Service | Training on API data | Default retention | ZDR |
|---|---|---|---|
| OpenAI API | No by default | Abuse logs ≤30 days | ZDR / Modified Abuse Monitoring by approval; `/v1/batches` and `/v1/files` not ZDR-eligible [R1]; R4 mentions "Private Safety Processing" (not re-checked) |
| Anthropic API | No by default | **Sources conflict:** Privacy Center says deletion within 30 days; API docs say not retained by default, except covered models (Fable/Mythos) 30 days and batch 29 days [R1] | By contract |
| Claude on Bedrock / Vertex | — | The **cloud provider** is the processor; Anthropic ZDR terms do not apply; covered models still have 30-day retention (Vertex) [R1] | Per cloud terms |
| Azure | — | Human reviewers for EEA deployments are in the EEA; **modified abuse monitoring ends for models released on or after 1 Nov 2026** [R1] | Modified abuse monitoring, as above |
| Gemini paid / Vertex | No training | Vertex in-memory cache up to 24h (can be disabled) | — |
| Gemini free tier | **Trains on data** (EEA users get paid terms) | — | — |
| Mistral | — | 30-day abuse logs | ZDR on request |
| DeepSeek first-party | — | PRC storage; no numeric retention | Excluded |
| Hosts | ZDR offered by DeepInfra, Groq and Together (excluding passthrough per R3) | — | — |

**Transfer law** (R1, technical summary, not legal advice):
- Egypt PDPL executive regulations (Nov 2025) require a licence for transfers abroad.
- KSA requires SDAIA's own SCCs.
- UAE federal transfer rules are still pending executive regulations.
- Each onward call to a US/global endpoint adds a transfer leg.

---

## Part 6 — Unified comparison matrix

**Label scale.** Excellent / Strong / Moderate / Weak / Unknown / Not verified. "pred." means extrapolated from the previous generation only. Prices are list prices, USD per 1M tokens.

| Model | Provider (EU route) | Type | Tier | Arabic comp. | Egyptian | Gulf | English | Mixed | Marketing | Reasoning | Tools | Structured output | LiteLLM | In | Out | Tokenization | Latency | EU | Privacy | Licence | Overall |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---:|---:|---|---|---|---|---|---|
| `gpt-6-luna` | OpenAI `eu.api` / Azure | Closed | Light | Strong pred. | Not verified | Not verified | Strong pred. | Unknown | Unknown | Moderate (AA 28) | Strong | Native strict | Direct | 0.10 | 0.50 | o200k-family? Not verified | `none` available; Low 1.9–2.5s (R3) | EU +10% | No training; ZDR approval | Proprietary | **Light anchor** |
| `claude-haiku-5-5` | Bedrock `eu.` / Vertex / Foundry | Closed | Light | Strong pred. | Not verified | Not verified | Strong pred. | Unknown | Unknown | Moderate (AA 37) | Strong | Native | Direct | 0.10 | 0.50 | +30% vs Haiku 4.5 [V] | **Low ≈6.3s TTFAT (AA)**; requires testing | Bedrock/Vertex EU | Cloud is processor | Proprietary | **Light anchor, latency risk** |
| `gemini-3.5-flash-lite` | Vertex `eu` | Closed | Light | Strong pred. | Not verified | Not verified | Strong | Unknown | Moderate pred. | Moderate | Supported | Native schema (validators may drop) | Direct | 0.30 | 2.50 | Unknown | AA 4.88s (max effort, R1) | Vertex EU (per-model Not verified) | No training (paid) | Proprietary | **Light (Google hedge)** |
| `gemini-3.1-flash-lite` | Vertex `eu` | Closed | Light | Not verified | Not verified | Not verified | Strong | Unknown | Unknown | Unknown | Supported | Native schema | Direct | 0.25 | 1.50 | Unknown | Unknown | As above | As above | Proprietary | Cheaper alt.; retirement date Not verified |
| `mistral-small-4` | Mistral EU | Open-weight | Light | Not verified | Not verified | Not verified | Strong | Unknown | Unknown | Moderate | Supported | `json_schema` | Direct | 0.15 (+10%) | 0.60 (+10%) | Tekken; ratio Unverified | Not verified | **EU-native** | ZDR on request | **Apache-2.0** | **Light (EU-sovereign)** |
| `qwen3.8-flash` / Qwen3.8-27B | Alibaba Frankfurt / self-host | Closed hosted / open | Light | Strong (family) | Unknown | Unknown | Strong | Unknown | Unknown | Not verified | Supported | Model-dependent | `dashscope/`, `groq/`, `deepinfra/` | 0.15 | 0.47 | Unverified | 27B: 450–1,850 tok/s | Alibaba EU scope | DPA review | Hosted closed / Apache-2.0 | **Light (Qwen slot)** |
| `gpt-6.1-terra` | OpenAI `eu.api` | Closed | Light-plus / budget Heavy | Strong pred. | Not verified | Not verified | Strong pred. | Unknown | Unknown | Strong (AA 51) | Strong | Native strict | Direct | 1.00 | 5.00 | As Luna | `none` available | EU +10% | As Luna | Proprietary | **Heavy (budget) / Light reserve** |
| `gpt-6.2-sol` | OpenAI `eu.api` / Azure | Closed | Heavy | Strong pred. | Moderate pred. (GPT-5 0.454) | Not verified | Excellent pred. | Unknown | Unknown | Excellent (AA 57) | Strong | Native strict | Direct | 2.00 | 10.00 | As Luna | No `none`; AA max 138.9s | EU +10% | As Luna | Proprietary | **Heavy primary** |
| `claude-sonnet-5-5` | Bedrock `eu.` [V-2] / Vertex | Closed | Heavy | Strong pred. (Opus 4.x 91–92) | Not verified | Not verified | Excellent pred. | Unknown | Unknown | Excellent (AA 55) | Strong | Native | Direct | 2.00 | 10.00 | +30% (Claude 4.7+) | Adaptive; low-effort Unknown | Bedrock EU | Cloud processor | Proprietary | **Heavy primary** |
| `gemini-4-hydrogen` | Vertex `eu` | Closed | Heavy | Excellent pred. (Gemini 3.x 92–93) | Moderate pred. (2.5 Pro 0.505) | Not verified | Strong pred. | Unknown | Unknown | Strong (AA 54) | Supported | Native schema | Direct | 1.50 | 7.50 | Unknown | xhigh ~40s; cap thinking | Vertex EU (per-model Not verified) | No training | Proprietary | **Heavy primary (value)** |
| `mistral-large-4` | Mistral EU | Open-weight (custom licence) | Heavy | Not verified | Not verified | Not verified | Strong | Unknown | Unknown | Strong (vendor) | Supported | `json_schema` | Direct | **1.36 list** (0.68–0.70 promo) | **4.18 list** (2.09–2.10) | Tekken | Not verified | **EU-native** | ZDR on request | Mistral custom (SaaS OK per R2) | **Heavy (EU-sovereign cost challenger)** |
| `qwen4-max` | Alibaba / Fireworks / Together | Closed | Heavy | Strong (family) | Unknown | Unknown | Strong | Unknown | Unknown | Strong (AA 43 per secondary) | Supported | Model-dependent | `dashscope/`, `fireworks_ai/` | 1.50 | 4.50 | Unverified | Unknown | EU-scope price Not verified | DPA review | Proprietary | Optional heavy slot |
| Qwen3.5-397B-A17B | DeepInfra / self-host | Open-weight | Heavy | **Strong (QIMMA #1, 68.06)** | Unknown | Unknown | Strong | Unknown | Unknown | Not verified | Not verified per host | Not verified | `deepinfra/` | 0.45 | 3.00 | Unverified | Unknown | Self-host EU possible | Host-dependent | Apache-2.0 (R2) | Optional open heavy |
| `claude-opus-5-5` | Bedrock `eu.` (R3) | Closed | Heavy (escalation) | Strong pred. | Not verified | Not verified | Excellent pred. | Unknown | Unknown | Excellent (AA 59) | Strong | Native | Direct | 4.00 | 20.00 | +30% | Always-on thinking | Bedrock EU (Not verified) | Cloud processor | Proprietary | Escalation benchmark only |
| Jais 3 (32B/375B) | Self-host / Core42 | Arabic open-weight | Reference | Strong (vendor) | Strong (vendor claim) | Strong (vendor claim) | Moderate–Strong | Unknown | Unknown | Not verified | Native (`k2_horizon`) | Engine-side | `hosted_vllm/`/`openai/` | GPU | GPU | Unknown (K2 Horizon) | Deployment-dependent | Self-host EU | BusMora-controlled | Apache-2.0 | **Dialect ceiling reference** |
| Fanar 2 27B | Gated API / self-host | Arabic open-weight | Reference | Strong (vendor) | Card lists | Card lists | Moderate | Unknown | Unknown | Unknown | Weak (auto/none) | Engine-side | `openai/`+api_base | Unknown | Unknown | Unverified | Unknown | Self-host | — | Apache-2.0 | Optional reference |
| DeepSeek V4.1 Flash | Together / Fireworks | Open-weight (MIT per R3) | Cost benchmark | Unknown | Unknown | Unknown | Strong | Unknown | Unknown | Strong | Supported | Provider-side | Direct | 0.30 | 1.20 | Unverified (claimed high) | Unknown | US serverless | Host ZDR | MIT | Not shortlisted (residency) |
| Command A / A+ | Cohere / Azure | Closed API | — | Strong (MSA) | Unknown | Unknown | Excellent | Unknown | Unknown | Strong | Supported | Supported | `cohere/` | Unresolved | Unresolved | A+ 20% better (vendor) | Unknown | Not verified | Not verified | CC-BY-NC weights | Not shortlisted |
| `gemini-2.5-flash-lite` | Vertex | Closed | Temporary fallback | Strong pred. | Unknown | Unknown | Strong | Unknown | Unknown | Moderate | Supported | Native schema | Direct | 0.10 | 0.40 | Unknown | Unknown | Vertex EU | No training | Proprietary | Fallback only (legacy family) |

---

## Part 7 — Final Light-tier shortlist

| # | Candidate | Why it is on the list | Main weakness | Cost per Light call (1k/200) | Per 1,000 calls |
|---|---|---|---|---:|---:|
| 1 | **`gpt-6-luna`** (OpenAI `eu.api`) | `reasoning: none`, native strict schema and tools, lowest price, documented EU route | Arabic/dialect untested; EU route sales-gated; AA index only 28 | $0.00020 ($0.00022 EU) | $0.20–0.22 |
| 2 | **`claude-haiku-5-5`** (Bedrock `eu.` / Vertex EU / Foundry) | Same price, native structured output, three EU-capable cloud routes | **Low-effort TTFAT ≈6.3s (AA)**, so p95 ≤ 3s is doubtful; +30% tokens vs Haiku 4.5; 5× price above 100k prompts | $0.00020 (≈$0.00026 with the +30% token effect, if that applies to Arabic) | $0.20–0.26 |
| 3 | **`gemini-3.5-flash-lite`** (Vertex `eu`) | Third-vendor hedge; native schema; high throughput (R2) | Output price 5× Luna; thinking not fully disableable; validator stripping; per-model EU listing Not verified | $0.00080 | $0.80 (+10% if the Vertex EU uplift applies) |
| 4 | **`mistral-small-4`** (`api.eu.mistral.ai`) | Only Apache-2.0 model with a first-party EU-native API; avoids US parent jurisdiction (R2); Tekken tokenizer | **Zero Arabic/dialect evidence**; latency figures from OpenRouter only | $0.00027 ($0.00030 EU) | $0.27–0.30 |
| 5 | **Qwen slot**: `qwen3.8-flash` (Alibaba Frankfurt) or Qwen3.8-27B (open, self-host) | Strongest open-family Arabic evidence; Apache-2.0 self-host exit path | Dialect Unknown; volatile pricing; Alibaba governance review; Qwen4-35B-A3B is slow (27–72 tok/s) | $0.00024 | $0.24 |

- **Reserve:** `gpt-6.1-terra` ($0.002 per call). It also supports `reasoning: none`, with much stronger reasoning (AA 51), for routing decisions that need judgement.
- **Removed vs input reports:**
  - `gemini-3.8-flash` (price doubles on 1 Jan 2027; R4 had it).
  - `qwen4-35b-a3b` as a primary pick (throughput risk; R2 had it).
  - DeepSeek V4.1 Flash (no EU serverless; R4 and R3 considered it).
- **Fallback order (light):**
  1. Luna → Haiku → Flash-Lite, all native-schema with EU routes.
  2. Mistral Small 4 as the EU-sovereign fallback once its schema reliability is confirmed.
  3. Qwen on a separate extraction-only path.
  4. Fallbacks are never allowed to cross from an EU route to a global route.

---

## Part 8 — Final Heavy-tier shortlist

Per-task costs use the profiles in Part 9.2. "EU" adds +10% where documented.

| # | Candidate | Why | Main weaknesses | Single Heavy (10k/3k) | Single Complex (20k/5k) | Fits $0.40? |
|---|---|---|---|---:|---:|---|
| 1 | **`claude-sonnet-5-5`** (Bedrock `eu.`) | Strongest predecessor Arabic knowledge scores; native schema/tools; EU profile confirmed | Default effort high; low-effort latency Unknown; +30% tokens | $0.050 | $0.090 | Yes for one call; loops only with tiered routing and caching |
| 2 | **`gpt-6.2-sol`** (`eu.api`) | GPT-5 led judged dialect quality (predecessor); best strict tools | No `reasoning: none`; EU +10% | $0.050 ($0.055 EU) | $0.090 ($0.099 EU) | As above |
| 3 | **`gemini-4-hydrogen`** (Vertex `eu`) | Cheapest closed heavy; Gemini 2.5 Pro led strict dialect adherence (predecessor) | Thinking must be capped (xhigh ~40s); per-model EU listing Not verified | $0.0375 | $0.0675 | Yes, more headroom |
| 4 | **`gpt-6.1-terra`** (`eu.api`) | Half Sol's price; `reasoning: none` available; strong AA 51 (R2's unique contribution) | Unknown whether it matches Sol/Sonnet on diagnosis and dialect copy | $0.025 | $0.045 | Yes, large headroom |
| 5 | **`mistral-large-4`** (`api.eu.mistral.ai`) | EU-native, EU company; 3–7× cheaper output than Sonnet/Sol | **No Arabic evidence**; legacy Large weak on BALSAM; price unresolved | $0.0133 (promo) / $0.0261 (list) | $0.0245 / $0.0481 | Yes, either price |

- **Escalation benchmark (not a production candidate):** `claude-opus-5-5`, $0.10 per Heavy call and $0.18 per Complex call. Use it once per task at most, as a quality ceiling in the bake-off.
- **Optional sixth slot (choose one):**
  - `qwen4-max` ($0.0285 per Heavy call, closed).
  - Qwen3.5-397B ($0.0135 per Heavy call, open, QIMMA #1).
  - Pick whichever has a confirmed EU route.
- **Self-hosted reference:** Jais-3-32B as the Egyptian/Gulf dialect ceiling (Part 9).
- **Removed vs input reports:**
  - `gpt-6.3-astra` / Fable (cost; covered-model retention).
  - `gemini-4-neon` (cost; escalation only).
  - `qwen-plus` (R3; thin evidence).
- **Fallback order (heavy):**
  1. Sonnet ↔ Sol, as cross-vendor peers.
  2. Hydrogen.
  3. Terra or Mistral Large 4 as the cost/outage tail.
  4. Opus only through explicit escalation, never automatic failover.

---

## Part 9 — Bake-off plan and budget

### 9.1 Method (consolidated from all reports)

- **Prompt set.** A private bake-off suite **separate from T07's held-out release-gate set** (R2). It is rotated, and stratified by variety and task:
  - **Varieties:** Cairene Egyptian with an Arabizi/Franco slice; Saudi, Emirati and Kuwaiti scored separately; MSA; English; code-switched text with inline brand, SKU, currency and hashtag.
  - **Tasks:** routing/intent, entity/JSON extraction, quick replies, captions, ad headlines, product descriptions, WhatsApp offers, brand-voice rewrites, EN→AR transcreation, strategy memos, five-lens diagnosis, and multi-call LangGraph chains.
- **Automated scoring.**
  - Schema validity pass@1/pass@3, tool-selection accuracy against gold labels, and English brand-name and number preservation.
  - Token counts per variety, and p50/p95 latency from the Frankfurt backend.
  - Dialect-ID/ALDi first pass, which is weak for Gulf.
  - A faithfulness check against provided facts.
- **LLM judge.**
  - A 3C3H/HELM-style rubric plus a "native, not translationese" criterion.
  - **Calibrated against a human-rated subset**, because judges over-rate dialect output.
  - Judge choice itself needs calibration: Dallah found a non-frontier judge better aligned with humans.
- **Human review (mandatory).** Native Egyptian and Gulf marketers, blind, rate:
  - fluency and translationese, dialect and register fit, brand and cultural fit, and persuasion;
  - factual grounding, where a fabrication is a critical fail.
  - Two raters plus a tie-breaker on ≥2-point spreads (T07 §5.2 per R2).
  - Pairwise Elo for the comprehensive round.
- **Settings.** Every model is run at its **production-intended reasoning setting** (minimum effort for light; capped for heavy), through LiteLLM, with `response_cost` logged.

### 9.2 Cost-per-task envelope (list prices; arithmetic shown)

The formula is `cost = in_tokens × in_price/1e6 + out_tokens × out_price/1e6`. Scenarios:
- **A:** R2's realistic multi-call task, 50k cumulative input and 10k cumulative output.
- **B:** A × 1.65 (×1.5 Arabic token premium × 1.1 EU), as a sensitivity line, not a measurement.
- **C:** 8 Heavy calls, each with 2k extra thinking tokens.
- **D:** tiered: 1 Complex + 2 Heavy on the heavy model, plus 5 Medium calls on the paired light model.

| Heavy model (light pair) | A: 50k/10k | B: A×1.65 | C: 8×(10k / 5k) | D: tiered | Verdict |
|---|---:|---:|---:|---:|---|
| `claude-sonnet-5-5` (+Haiku) | 0.20 | 0.33 | **0.56** | 0.19 | Fits only with tiering and capped thinking |
| `gpt-6.2-sol` (+Luna) | 0.20 | 0.33 | **0.56** | 0.19 | Same |
| `gemini-4-hydrogen` (+3.5 Flash-Lite) | 0.15 | 0.25 | **0.42** | 0.16 | Fits except untiered thinking loops |
| `gpt-6.1-terra` (+Luna) | 0.10 | 0.17 | 0.28 | 0.10 | Comfortable |
| `mistral-large-4`, list price (+Small 4) | 0.11 | 0.18 | 0.27 | 0.10 | Comfortable |
| `qwen4-max` | 0.12 | 0.20 | 0.30 | — | Comfortable |
| `claude-opus-5-5` (+Haiku) | **0.40** | **0.66** | **1.12** | 0.38 | Single planning call only |

**Worked arithmetic.**
- **C, Sonnet:** per call, 10,000 × $2 + 5,000 × $10 = $0.020 + $0.050 = $0.070. Eight calls give $0.56.
- **D, Sonnet + Haiku:**
  - Heavy model: Complex $0.090 + 2 × Heavy $0.050 = $0.190.
  - Light model: 5 × Medium (4,000 × $0.10 + 1,000 × $0.50)/1e6 = 5 × $0.0009 = $0.0045.
  - Total ≈ **$0.19**.
- **Mistral Large 4 at list:**
  - A: 50k × $1.36 + 10k × $4.18 = $0.068 + $0.0418 = $0.11.
  - C: 8 × (10k × $1.36 + 5k × $4.18) = 8 × $0.0345 = $0.276.
  - D: Complex $0.0481 + 2 × Heavy $0.0261 + 5 × Medium on Small 4 (5 × $0.0012 = $0.006) = $0.106.

**Reading the table.**
- Subtract R2's T04 search spend ($0.012–0.035) from $0.40 to get the LLM budget of about **$0.365–$0.39**.
- Prompt caching of shared brand context (cached input at 5–10% of list) can reduce A-type input costs by about 30–60%. It does not reduce output or thinking costs.
- **Rule:** Sonnet/Sol/Hydrogen-class models anchor the heavy tier only with light-tier delegation and capped effort. Opus is a single-call planner, never the loop model.

### 9.3 Bake-off budgets (both tiers costed separately)

**Minimal scenario: 8 models, 120 cases, 2 repetitions.**

*Light tier* (Luna, Haiku, Gemini 3.5 Flash-Lite, Mistral Small 4):
- 50 cases: MSA 6, Egyptian 14, Gulf 14 (KSA 6, UAE 5, Kuwait 3), English 6, mixed 10.
- 2 repetitions at 1,500 in / 300 out = 150K in / 30K out per model.
- Cost per model:
  - Luna: $0.015 + $0.015 = **$0.03**.
  - Haiku: **$0.03**.
  - Flash-Lite: $0.045 + $0.075 = **$0.12**.
  - Small 4: $0.0225 + $0.018 = **$0.04**.
- **Light total ≈ $0.22.**

*Heavy tier* (Sonnet, Sol, Hydrogen, Terra):
- 70 cases: MSA 8, Egyptian 20, Gulf 20, English 8, mixed 14.
- 2 repetitions at 8,000 in / 2,500 out (thinking included) = 1.12M in / 0.35M out per model.
- Cost per model:
  - Sonnet: $2.24 + $3.50 = **$5.74**.
  - Sol: **$5.74**.
  - Hydrogen: $1.68 + $2.625 = **$4.31**.
  - Terra: $1.12 + $1.75 = **$2.87**.
- **Heavy total ≈ $18.66.**

*Judge and totals:*
- LLM judge on 560 heavy outputs at Sonnet prices (3,000 in / 500 out = $0.011 each): **$6.16**.
- **Total ≈ $25. With a ×1.5 buffer for Arabic tokens, retries and the EU uplift: ≈ $38. Cap the budget at $50.**

*Human review:*
- Dialect plus mixed heavy cases: 54 × 4 models = 216 outputs, double-rated = 432 ratings.
- At about 2–3 minutes per rating, that is **≈15–22 reviewer-hours**, plus about 30% for calibration and adjudication.

**Comprehensive scenario: 13 models, 400 cases, 3 repetitions.**

*Light tier* (6 models: the 4 above, plus Gemini 3.1 Flash-Lite and `qwen3.8-flash`):
- 160 cases: MSA 20, Egyptian 45 (incl. 10 Arabizi), Gulf 45 (KSA 20, UAE 15, Kuwait 10), English 20, mixed 30.
- 480 calls × 1,500/300 = 0.72M in / 0.144M out per model.
- Cost per model:
  - Luna: $0.14. Haiku: $0.14.
  - 3.5 Flash-Lite: $0.58. 3.1 Flash-Lite: $0.40.
  - Small 4: $0.19. qwen3.8-flash: $0.18.
- **Light total ≈ $1.63.**

*Heavy tier* (Sonnet, Sol, Hydrogen, Terra, Mistral Large 4 at list, `qwen4-max`, plus Opus as escalation reference):
- 240 cases: MSA 30, Egyptian 70, Gulf 70, English 30, mixed 40.
- The cases are 200 single-call cases plus 40 five-call chains.
- Per model: 600 single calls × 8k/2.5k (4.8M / 1.5M) + 120 chains × 40k/10k (4.8M / 1.2M) = **9.6M in / 2.7M out**.
- Cost per model:
  - Sonnet: $19.20 + $27.00 = **$46.20**. Sol: **$46.20**.
  - Hydrogen: $14.40 + $20.25 = **$34.65**.
  - Terra: $9.60 + $13.50 = **$23.10**.
  - Mistral Large 4 (list): $13.06 + $11.29 = **$24.34**.
  - Qwen4-Max: $14.40 + $12.15 = **$26.55**.
  - Opus on 100 strategy cases × 3 (2.4M / 0.75M): $9.60 + $15.00 = **$24.60**.
- **Heavy total ≈ $225.64.**

*Judge, totals and optional self-hosting:*
- LLM judge on 4,620 heavy outputs × $0.011 ≈ **$50.82**.
- **Total ≈ $278. With the ×1.5 buffer: ≈ $420.**
- **Optional self-hosted Jais-3-32B reference:** 1–2 × H100 for 48h at ~$2.90/GPU-hr comes to **~$140–280** (DeepInfra rate per R1; R2/R3 quote $2–4/hr generically).
- **All-in ≈ $420–700.**

*Human review:*
- Dialect plus mixed heavy cases: 180 × 7 = 1,260 outputs per repetition. Use sampled blind pairwise Elo, for example 1,500 comparisons × 2 raters.
- That is **≈100–150 reviewer-hours**.
- Reviewer rates are not documented anywhere. R3's assumed $600–1,000 (minimal) and $2,000–3,200 (comprehensive) budgets imply about $40–50/hour. They are R3's assumptions; replace them with actual quotes.

**Comparison with the input reports.**

| Report | Minimal (API) | Comprehensive (API) |
|---|---|---|
| R1 | $46 | $516 |
| R2 | $12.5 buffered | $230–275 |
| R3 | $15–25 | $90–130 |
| R4 | $5 | $66 |

- The spread comes mainly from repetitions, judge costs and multi-call chains.
- R4's figures are under-scoped: no judge, one repetition, small sets.
- **Every report agrees that human reviewer time, not API spend, is the dominant cost.**

---

## Part 10 — Remaining unknowns and practical experiments

| # | Unknown | Why research cannot settle it | Experiment | Cost |
|---|---|---|---|---|
| 1 | Arabic, Egyptian, Gulf and mixed token premium per current tokenizer | No verifiable published data for GPT-6, Claude 5.5, Gemini 4, Mistral 4 or Qwen 3.8/4 | Free offline and token-count-API protocol (5.9) | ~$0 |
| 2 | Light-tier p95 at minimum effort from Frankfurt | Only max-effort or unverifiable figures; Haiku Low ≈ 6.3s | 200 calls per model per EU route; record TTFT/TTFAT/p95 | <$2 |
| 3 | Whether Sonnet/Haiku 5.5 accept thinking `disabled` | Docs say "Adaptive" only | Single API probe | ~$0 |
| 4 | Dialect fidelity and translationese rate under few-shot prompting | No current-generation evidence | Minimal bake-off plus human review | ~$40 API + reviewer hours |
| 5 | Arabic and code-switched tool-selection accuracy on frontier APIs | Arabic BFCL covered open models only | Gold-labelled routing set in the bake-off | Included |
| 6 | Per-model EU availability: GPT-6.x on `eu.api` and Azure GWC; Sonnet/Opus/Haiku 5.5 on Bedrock `eu.`, Vertex `eu` and Foundry EU; Gemini 4 on Vertex `eu`; Qwen on Alibaba Frankfurt; Mistral 4 on the EU endpoint | Docs incomplete or truncated | Vendor confirmation plus a live call from each EU route | ~$0 |
| 7 | ~~Whether ADR-016 requires Frankfurt-pinned or EU-wide processing~~ | **Resolved 2026-12-13: worldwide processing accepted** | Confirm ADR-016 is updated to match | — |
| 8 | Mistral Large 4 actual price, Vertex EU uplift, Qwen3.8 Flash current price, Command A+ price | Sources conflict | Read the official pricing consoles | ~$0 |
| 9 | LiteLLM EU base-URL behaviour on `/responses`, and Bedrock/Vertex structured-output mapping | Unconfirmed issue and docs | Integration smoke test | ~$0 |
| 10 | Refusal and over-filtering on SMB categories (clinics, supplements, Ramadan promos) | Not covered by any report | 30 targeted prompts per heavy model | <$2 |
| 11 | Jais 3 / Fanar 2 dialect ceiling vs frontier APIs | Only vendor claims exist | Optional self-hosted reference run | ~$140–280 |

---

## Part 11 — Final recommendation (most evidence-supported direction)

1. **Approve for the bake-off.**
   - **Light:** `gpt-6-luna`, `claude-haiku-5-5`, `gemini-3.5-flash-lite`, `mistral-small-4`, and the Qwen slot.
   - **Heavy:** `claude-sonnet-5-5`, `gpt-6.2-sol`, `gemini-4-hydrogen`, `gpt-6.1-terra`, `mistral-large-4`.
   - **References:** Opus 5.5 as the escalation reference; Jais-3-32B as an optional self-hosted dialect reference.
2. **Gate 1, this week:** ~~decide residency~~ — **resolved: worldwide processing accepted (2026-12-13)**; record it in ADR-016. Still confirm R2's reading of D-55, T04 and T07.
3. **Gate 2, at no or near-zero cost:**
   - Run the tokenizer measurement, the minimum-effort latency probe from the production backend region, the thinking-disable probe, global-endpoint smoke tests through LiteLLM, and price confirmation.
   - Drop any light model that cannot meet p95 ≤ 3s at minimum effort. **Haiku 5.5 is the most at risk.**
4. **Gate 3:** run the minimal bake-off (~$40–50 API, ~20–30 reviewer-hours) with blind native Egyptian and Gulf reviewers and a calibrated judge. Narrow the field to 2 light + 2 heavy candidates plus their fallbacks.
5. **Gate 4:** run the comprehensive round on the survivors, including multi-call LangGraph chains at capped effort and real `response_cost` logging, against the $0.40 envelope minus T04 spend. Only then propose a production pair.
6. **Architecture requirements regardless of the winner:**
   - tiered routing;
   - prompt caching of brand context;
   - capped reasoning effort per route;
   - capability-grouped LiteLLM fallbacks (residency grouping only if an EU-customer requirement returns);
   - in-graph Pydantic validation;
   - English tool schemas.

**Decision answers.**

| Question | Answer (for approval, not final) |
|---|---|
| Strongest Arabic-focused | Jais 3 (Apache-2.0, native tools); self-host or enterprise only |
| Strongest Egyptian on evidence | No current model has evidence. Comprehension: Nile-Chat-12B (research). Generation: GPT-5 and Gemini 2.5 Pro predecessors, ~0.45–0.5 hit rate |
| Strongest bilingual | Untested. Sonnet 5.5 and Sol are co-favourites; Hydrogen is the value contender |
| Most cost-effective | Light: Luna and Haiku tie ($0.20 per 1,000). Heavy closed: Terra / Hydrogen. EU-sovereign: Mistral Large 4 |
| Most promising open-weight | Qwen (3.8-27B light, 3.5-397B heavy); Mistral Small 4 for EU-native Apache-2.0 |
| Biggest risks | (1) MSA drift and translationese passing LLM judges; (2) light-tier latency with reasoning models; (3) thinking and Arabic token inflation breaking $0.40 in loops; (4) ~~residency gaps~~ (resolved: worldwide accepted) — provider retention and DPA terms instead; (5) structured-output guarantees changing across fallbacks; (6) price and lifecycle churn (Gemini 3.8 Flash on 1 Jan 2027, Mistral Large 4 promo, gpt-5 shutdowns) |

---

## Part 12 — Source bibliography

**Credibility key:**
- **A** — official vendor or provider documentation.
- **B** — peer-reviewed paper, arXiv preprint or recognised benchmark.
- **C** — independent evaluator (Artificial Analysis) or reputable tech press.
- **D** — aggregator, blog or vendor-adjacent claim.

Dates are publication or last-seen dates where known; "checked" means re-read on 2026-12-13.

### Vendor documentation (A)

| Source | Status |
|---|---|
| [OpenAI API pricing](https://developers.openai.com/api/docs/pricing) | Checked 2026-12-13 |
| [OpenAI models](https://developers.openai.com/api/docs/models) | — |
| [OpenAI deprecations](https://developers.openai.com/api/docs/deprecations) | — |
| [OpenAI data residency](https://developers.openai.com/api/docs/guides/data-residency) | — |
| [OpenAI your data](https://developers.openai.com/api/docs/guides/your-data) | — |
| [Claude models overview](https://platform.claude.com/docs/en/about-claude/models/overview) | Checked 2026-12-13 |
| [Claude Haiku 5.5 overview](https://platform.claude.com/docs/en/models/haiku-5-5/overview) | Checked 2026-12-13 |
| [Claude pricing](https://platform.claude.com/docs/en/about-claude/pricing) | — |
| [Anthropic data residency](https://platform.claude.com/docs/en/build-with-claude/data-residency) | — |
| [Anthropic API data retention](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention) | — |
| [Anthropic Privacy Center](https://privacy.claude.com/en/articles/7996866-how-long-do-you-store-my-organization-s-data) | — |
| [Gemini Developer API pricing](https://aistudio.google.com/docs/pricing) | Checked 2026-12-13 |
| [Gemini models](https://aistudio.google.com/docs/models) | — |
| [Gemini API terms](https://aistudio.google.com/docs/terms) | — |
| [Vertex AI data residency](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/data-residency) | — |
| [Vertex AI locations](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/locations) | — |
| [Vertex ZDR](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/vertex-ai-zero-data-retention) | — |
| [AWS Bedrock Claude Sonnet 5.5 model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-sonnet-5-5.html) | Via search, 2026-12-13 |
| [AWS inference profiles](https://docs.aws.amazon.com/bedrock/latest/userguide/inference-profiles-support.html) | — |
| [AWS geographic cross-Region inference](https://docs.aws.amazon.com/bedrock/latest/userguide/geographic-cross-region-inference.html) | — |
| [Azure Foundry deployment types](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/deployment-types) | — |
| [Azure data privacy](https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/openai/data-privacy) | — |
| [Mistral pricing](https://mistral.ai/pricing) | Checked 2026-12-13 (FAQ only) |
| [Mistral regional inference](https://docs.mistral.ai/inference/regional-inference) | Via search |
| [Mistral Large 4 model page](https://docs.mistral.ai/models/mistral-large-4-0) | Timed out on fetch |
| [Mistral Saba card](https://docs.mistral.ai/models/mistral-saba-25-02) | — |
| [Alibaba Model Studio regions](https://www.alibabacloud.com/help/en/model-studio/regions/) | — |
| [Alibaba Model Studio pricing](https://www.alibabacloud.com/help/en/model-studio/model-pricing) | — |
| [Groq models](https://console.groq.com/docs/models) | — |
| [Groq structured outputs](https://console.groq.com/docs/structured-outputs) | — |
| [Cerebras models](https://inference-docs.cerebras.ai/models/overview) | — |
| [Together pricing](https://www.together.ai/pricing) | — |
| [Together Qwen3.8 Flash](https://www.together.ai/models/qwen3-8-flash) | — |
| [Fireworks pricing](https://fireworks.ai/pricing) | — |
| [DeepInfra pricing](https://deepinfra.com/pricing) | — |
| [DeepSeek pricing](https://api-docs.deepseek.com/quick_start/pricing) | — |
| [DeepSeek privacy policy](https://cdn.deepseek.com/policies/en-US/deepseek-privacy-policy-2025-02-14.html) | — |
| [Cohere Command A+ changelog](https://docs.cohere.com/changelog/command-a-plus-05-2026) | — |
| [HF Jais-3-7B](https://huggingface.co/inception42/Jais-3-7B) | — |
| [HF Fanar-2-27B-Instruct](https://huggingface.co/QCRI/Fanar-2-27B-Instruct) | — |
| [Fanar OpenAPI](https://api.fanar.qa/openapi.json) | — |
| [HF Command R7B Arabic](https://huggingface.co/CohereLabs/c4ai-command-r7b-arabic-02-2025) | — |
| [Falcon-H1-Arabic blog](https://huggingface.co/blog/tiiuae/falcon-h1-arabic) | — |
| [Gemma 4 card](https://ai.google.dev/gemma/docs/core/model_card_4) | — |
| [LiteLLM providers](https://docs.litellm.ai/docs/providers) | — |
| [LiteLLM JSON mode](https://docs.litellm.ai/docs/completion/json_mode) | — |
| [LiteLLM Anthropic](https://docs.litellm.ai/docs/providers/anthropic) | — |
| [LiteLLM Gemini](https://docs.litellm.ai/docs/providers/gemini) | — |
| [LiteLLM Bedrock](https://docs.litellm.ai/docs/providers/bedrock) | — |
| [LiteLLM reasoning](https://docs.litellm.ai/docs/reasoning_content) | — |
| [LiteLLM routing](https://docs.litellm.ai/docs/routing) | — |
| [LiteLLM Responses API](https://docs.litellm.ai/docs/response_api) | — |
| [LiteLLM Inception provider](https://docs.litellm.ai/docs/providers/inception) | — |
| [LangChain ChatLiteLLM](https://docs.langchain.com/oss/python/integrations/chat/litellm) | — |

### Research and benchmarks (B)

| Source | Date |
|---|---|
| [Jais 3 paper, arXiv 2611.10224](https://arxiv.org/abs/2611.10224) | Nov 2026 |
| [Fanar 2, arXiv 2603.16397](https://arxiv.org/abs/2603.16397) | Mar 2026 |
| [Nile-Chat, arXiv 2507.04569](https://arxiv.org/html/2507.04569v1) | Jul 2025 |
| [ArabCulture-Dialogue, arXiv 2605.00119](https://arxiv.org/html/2605.00119) | Apr 2026 |
| [DialectalArabicMMLU, arXiv 2510.27543](https://arxiv.org/html/2510.27543v1) | LREC 2026 |
| [AraDiCE, arXiv 2409.11404](https://arxiv.org/html/2409.11404v1) | COLING 2025 |
| [AL-QASIDA, arXiv 2412.04193](https://arxiv.org/html/2412.04193v2) | Dec 2024 |
| [AMIYA (VarDial 2026)](https://aclanthology.org/2026.vardial-1.1.pdf) | 2026 |
| [BALSAM, arXiv 2507.22603](https://arxiv.org/abs/2507.22603) | 2025 |
| [ArabicMMLU, arXiv 2402.12840](https://arxiv.org/abs/2402.12840) | 2024 |
| [Global-MMLU, arXiv 2412.03304](https://arxiv.org/abs/2412.03304) | Dec 2024 |
| [OALL v2](https://huggingface.co/blog/leaderboard-arabic-v2) | Feb 2025 |
| [QIMMA](https://huggingface.co/blog/tiiuae/qimma-arabic-leaderboard) | Apr 2026 |
| [HELM Arabic](https://crfm.stanford.edu/2025/12/18/helm-arabic.html) | Dec 2025 |
| [HELM Arabic Enterprise](https://crfm.stanford.edu/2026/05/26/helm-arabic-enterprise.html) | May 2026 |
| [AraGen + Arabic IFEval](https://huggingface.co/blog/leaderboard-3c3h-aragen-ifeval) | Apr 2025 |
| [Arabic BFCL, arXiv 2601.05101](https://arxiv.org/html/2601.05101v1) | Jan 2026 |
| [AISA-AR-FunctionCall, arXiv 2603.16901](https://arxiv.org/pdf/2603.16901) | Mar 2026 |
| [Sa'idi bias, arXiv 2609.23955](https://arxiv.org/abs/2609.23955) | Sep 2026 |
| [ALLaM UI evaluation, arXiv 2508.17378](https://arxiv.org/pdf/2508.17378) | 2025 |
| [Dallah, arXiv 2407.18129](https://arxiv.org/pdf/2407.18129) | 2024 |
| [Arabic benchmark survey, arXiv 2510.13430](https://arxiv.org/abs/2510.13430) | Oct 2025 |
| [Petrov et al. tokenizer unfairness, arXiv 2305.15425](https://arxiv.org/abs/2305.15425) | 2023 |
| [Arabic Tokenizers Leaderboard data](https://huggingface.co/spaces/MohamedRashad/arabic-tokenizers-leaderboard/raw/main/arabic_tokenizers_leaderboard.jsonl) | Undated |

### Independent evaluators and press (C)

| Source | Notes |
|---|---|
| [Artificial Analysis leaderboard](https://artificialanalysis.ai/leaderboards/models) | — |
| [Artificial Analysis Arabic](https://artificialanalysis.ai/models/multilingual/arabic) | — |
| [Artificial Analysis Claude Haiku 5.5 release page](https://artificialanalysis.ai/models/releases/claude-haiku-5-5) | Low ≈ 6.28s TTFAT (snippet, 2026-12-13) |
| [Rest of World on Gulf labs](https://restofworld.org/2026/gulf-labs-arabic-ai-chatbots/) | Dec 2026 |
| [TechNode on Qwen4-35B-A3B](https://technode.com/2026/12/04/alibaba-opens-qwen4-35b-a3b-with-multimodal-input-and-million-token-context/) | Dec 2026 |
| [The New Stack on Qwen4 open weights](https://thenewstack.io/alibaba-qwen4-open-weights/) | — |
| [Let's Data Science on Qwen4-35B-A3B](https://letsdatascience.com/news/alibaba-qwen-releases-open-weight-qwen4-35b-a3b-under-apache-dfa38350) | — |
| [HPCwire on Jais 3](https://www.hpcwire.com/aiwire/2026/10/16/mbzuai-and-inception42-introduce-jais-3-and-arabic-speech-recognition-model/) | Oct 2026 |

### Aggregators and blogs (D)

Low weight; these sources are used only where they are marked as such.

| Source | Notes |
|---|---|
| [AnotherWrapper Mistral Large 4](https://anotherwrapper.com/tools/llm-pricing/mistral-large-4) | — |
| [usagepricing Mistral Large 4 launch](https://www.usagepricing.com/blueprint/activity/mistral-ai-2026-10-15-large-4-launch) | — |
| [PricingSaaS Together diffs](https://pricingsaas.com/companies/together/diffs/2026W42) | — |
| [getmaxim Qwen3.8 Flash](https://www.getmaxim.ai/bifrost/llm-cost-calculator/provider/together_ai/model/qwen3.8-flash) | — |
| [OpenRouter Command A+](https://openrouter.ai/cohere/command-a-plus-05-2026) | — |
| [ai-tldr Jais 3](https://ai-tldr.dev/models/jais-3/) | — |
| [eesel GPT-6 Astra pricing](https://www.eesel.ai/blog/gpt-6-astra-pricing) | — |
| R2's `vertexaisearch.cloud.google.com` grounding redirects | Not auditable; claims that rely on them alone are marked |
| R4's blog sources (kevinwelter.com, jazz.security, waimakers.com, collectivebrain.de, benchlm.ai, nops.io, meetily.ai) | — |

### Unverifiable sources cited by input reports

These should not be used until they are located:
- Bayanat Labs Arabic Token-Tax Index (R2, R3).
- AVELIN AI tokenizer rankings (R2, R3).
- "MDPI BDCC Oct 2026" dialect tokenization study (R3, R4).
- "HELM Arabic v2.0.0, Jun 2026" (R3).
- LiteLLM issue #30026 (R3).
- IBM ALLaM withdrawal on 8 Jun 2026 (R3).

### BusMora internal references

These are cited only through R2 and were **not read in this synthesis**:
- PRD v2.0
- SYSTEM-ARCHITECTURE.md §2.2 / ADR-016
- Decision Registry D-07, D-23, D-31, D-33, D-55
- P1-E01-T07 Evaluation Standard
- P1-E01-T04 Source & Provider Baseline
