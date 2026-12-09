# KAN-11 (`P1-E01-T04`) — Sanitized Benchmark Evidence

All API keys and private credentials have been removed from this directory. All live runs were executed on **2026-12-09** inside a git-ignored, dependency-isolated Python sandbox (`scratch/provider-benchmark/`).

## Contents

- [questions.json](questions.json): Round 1 fixed benchmark dataset (`20` queries across `EG-ar`, `EG-en`, `SA-ar`, `SA-en`).
- [questions_top5.json](questions_top5.json): Round 2 Top-5 deep multi-fact quality dataset (`10` queries, `51` `key_facts_to_verify`).
- [round1_summary_metrics.md](round1_summary_metrics.md): Un-queued API latency, HTTP error counts, credit/cost totals, and extraction metrics across the initial 9 providers (`460` search runs + `100` extraction runs).
- [round1_extraction_results.md](round1_extraction_results.md): Per-URL extraction outcomes across `10` Egypt and Saudi targets (`.gov` portals, 2 official Arabic PDFs, Arabic news, SaaS pricing, corporate).
- [jina_extraction.md](jina_extraction.md): Follow-up live extraction benchmark for Jina Reader (`r.jina.ai`) on the exact same `10` Egypt & Saudi targets (`7/10` truly usable after filtering Cloudflare bot-verification pages).
- [brightdata_solo_summary.md](brightdata_solo_summary.md): Follow-up sequential (`concurrency=1`) diagnostic run on Bright Data `serp_api1` confirming `18/20` (`2/20` empty `HTTP 200` bodies).
- [round2_top5_summary_metrics.md](round2_top5_summary_metrics.md): Round 2 metrics and fact hit-rate comparison across the final 5 contenders (`Exa`, `You.com`, `Brave`, `Browserbase-Exa`, `Serper.dev` — `160` search runs).
