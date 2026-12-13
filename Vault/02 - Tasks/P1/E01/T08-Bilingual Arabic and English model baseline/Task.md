# KAN-15 — P1-E01-T08 — Bilingual Arabic and English model baseline

- Jira: [KAN-15](https://ammaralaa470.atlassian.net/browse/KAN-15) · Epic: `P1-E01` ([KAN-1](https://ammaralaa470.atlassian.net/browse/KAN-1)) · Last verified status: **In Review**, 2026-12-13 (see Delivery)
- Business capability: None (technical Week-2 model baseline; no feature folder per [[01 - Rules/Vault Conventions]])
- Branch & Target: `feature/P1-E01-T08-bilingual-arabic-and-english-model-baseline` → `epic/P1-E01-delivery-base-and-early-evidence` in `busmora-docs` (created 2026-12-13)
- Research: [[research|research.md]] (unified synthesis of four desk-research reports, fact-checked 2026-12-13). No `benchmark.md`: no measured runs were made (see Decisions).

---

## Selection record (engineer decision, 2026-12-13)

> **Basis: desk research only.** The engineer directed selecting the best candidates straight from [[research|research.md]] instead of running the bake-off. Every figure below is a **list-price estimate from the report**, not a measurement. Arabic/English quality, latency and cost per call are **not measured** for any model.

| Tier | Role | Model (LiteLLM id) | Why (from research.md Parts 7–8) | Estimated cost |
|---|---|---|---|---|
| **Light** | Primary | `openai/gpt-6-luna` | `reasoning: none`, native strict JSON schema and tools, lowest price ($0.10 / $0.50 per 1M) | Quick reply (1k in / 200 out): **≈ $0.0002** |
| **Light** | Fallback | `gemini/gemini-3.5-flash-lite` | Different vendor, native schema, high throughput ($0.30 / $2.50 per 1M) | Quick reply: **≈ $0.0008** |
| **Heavy** | Primary | `anthropic/claude-sonnet-5-5` | Ranked #1 heavy: strongest predecessor Arabic knowledge scores, native schema and tools ($2 / $10 per 1M) | Typical task: **≈ $0.19** (≈ $0.25 if the +30% Claude token effect applies) |
| **Heavy** | Fallback | `openai/gpt-6.2-sol` | Cross-vendor peer: predecessor led judged dialect quality, best strict tools ($2 / $10 per 1M) | Typical task: **≈ $0.19** |

- **Not selected:** `claude-haiku-5-5` (≈ 6.3 s time to first answer token at low effort, so p95 ≤ 3 s is doubtful); `gemini-4-hydrogen`, `gpt-6.1-terra` and `mistral-large-4` stay as cheaper heavy reserves; `claude-opus-5-5` for explicit escalation only, never automatic failover.
- **Fallback rule:** light Luna → Flash-Lite; heavy Sonnet ↔ Sol. Fallbacks are grouped by capability (schema mechanism, tool support, reasoning controls); never silently drop `response_format` or `tools` (research.md §5.9).

### Expected cost under fixed ceilings (AC4)

- **Quick reply** (not a Task; 1 light call): ≈ **$0.0002** on Luna, ≈ $0.0003 with a ×1.5 Arabic token premium. Proposed value for T07 §7.2 "Provisional — T08" cell.
- **Typical content/diagnosis task** (research.md §9.2 profile D, tiered): 1 complex heavy call (20k / 5k) + 2 heavy calls (10k / 3k) + 5 light calls (4k / 1k).
  - Sonnet: $0.090 + 2 × $0.050 = $0.190; Luna: 5 × $0.0009 = $0.0045; total **≈ $0.19**. Plus T04 search spend $0.012–0.035 → **≈ $0.21–0.23**, inside the $0.40 provisional ceiling.
- **Ceilings needed to hold that** (`D-55`, proposed for T25/T29/T42 to confirm): at most **3 heavy calls and 5 light calls per content task**, reasoning effort capped (low/medium), prompt caching of brand context. Without tiering, 8 heavy calls with thinking cost ≈ **$0.56** and break the ceiling.

---

## Acceptance criteria and status

| AC | Requirement | Status |
|---|---|---|
| AC1 | Every candidate run on every Arabic/English prompt via LiteLLM; outputs kept | **Not met — waived by engineer** (no runs) |
| AC2 | Latency and cost per call measured and traced in Langfuse | **Not met — waived** (list-price estimates only) |
| AC3 | Arabic/English quality notes; unreviewed dimensions marked | **Partly**: desk-research evidence only; **all quality dimensions unreviewed for every selected model** |
| AC4 | Light + heavy with fallbacks; quick-reply and typical-task cost under ceilings | **Met on estimates** (selection record above) |
| AC5 | Weekly team feedback and comparative results | **Comparative desk results only** (research.md Part 6); **no team feedback recorded** |

**Carry-forward risk:** the selection is unverified. The first real Arabic/English measurements now happen in **T18** (product integration, via Langfuse) and **T56** (expanded quality checkpoint), which must start validation rather than only expand it. The unmeasured items to check first: Luna's Arabic quality and schema reliability on dialect input; Sonnet's latency at capped effort; real Arabic token counts.

---

## Decisions

- **Canonical constraints:** [SYSTEM-ARCHITECTURE.md](../../../../../core/SYSTEM-ARCHITECTURE.md) §2.2 (p95 quick reply ≤ 3 s, content ≤ 30 s/piece, $0.40/task provisional), §4.8, OD-4, ADR-016; [decision-registry.md](../../../../../strategy/decision-registry.md) `D-07`, `D-23`, `D-28`, `D-31`, `D-33`, `D-55`; [prd.md](../../../../../core/prd.md) NFR-06/07; `busmora-ai` `docs/adr/0005` (LiteLLM SDK behind `LLMPort`); [[02 - Tasks/P1/E01/T07-Evaluation standard frozen/Evaluation Standard|T07 Evaluation Standard]] §7.2.
- **Residency (engineer, 2026-12-13):** no Frankfurt or EU pinning; worldwide processing accepted. ADR-016, K-11, SYS §4.9 and `D-28` updated. Selected models use their standard global endpoints; DPA, no-training and retention controls still apply.
- **Bake-off skipped (engineer, 2026-12-13):** "choose the best from the report directly." The proposed 720-call bake-off plan (24 bilingual prompts, $50 cap, blind review) was not run; it remains available as the template for T56.
- **Hybrid Brain vs `D-23` control comparison:** not run; deferred to T56.
- **Engineer's independent candidates:** not supplied; selection uses the AI desk research only.

---

## Changes and verification

- `busmora-docs` (uncommitted, on `epic/P1-E01-delivery-base-and-early-evidence`):
  - `Vault/02 - Tasks/P1/E01/T08-Bilingual Arabic and English model baseline/research.md` and `Task.md` (new);
  - `core/SYSTEM-ARCHITECTURE.md` — ADR-016, K-11, §4.9 Region;
  - `strategy/decision-registry.md` — `D-28`.
- No code, harness or API calls. Red/Green not applicable (documentation-only decision record).

---

## Delivery

- Branch: `feature/P1-E01-T08-bilingual-arabic-and-english-model-baseline` (targets `epic/P1-E01-delivery-base-and-early-evidence`); delivery commit `a0ed827`.
- Pull Request: [PR #24](https://github.com/mohamed-hossam1/busmora-docs/pull/24) (state: **Open**).
- Jira status: verified **In Review** on 2026-12-13 (transition from To Do at PR opening). **Done** requires verified merge of PR #24 into `epic/P1-E01-delivery-base-and-early-evidence`.
