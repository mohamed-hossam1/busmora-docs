# Product & Business Strategy (`strategy/`)

This directory documents the **business strategy, MVP delivery boundaries, evaluation benchmarks, and historical governance records** for BusMora.

> **Authority Precedence:** Authoritative functional requirements, acceptance criteria, and technical contracts are governed by **[core/prd.md](../core/prd.md)** (PRD v2.0) and the canonical specifications in `core/`. All strategy documents are aligned with PRD v2.0 and provide business rationale and planning context; where they differ, the PRD wins.

---

## Strategy Documents

```mermaid
flowchart TD
    BM["1. Business Model & Value Prop<br/><i>Value Canvas, Defensibility & Commercial Hypotheses</i>"]
    MVP["2. MVP Definition (Phase 2)<br/><i>16-Week Contract, 4 Engineers, 7 Journeys</i>"]
    EVAL["3. Evaluation Plan<br/><i>~24 Cases, PRD §10.2 Gates, AR/EN Rubrics</i>"]
    DR["4. Decision Registry<br/><i>Decisions D-01 to D-74 + Superseded History</i>"]

    BM --> MVP
    MVP --> EVAL
    MVP --> DR
```

### 1. [Business Model & Value Proposition (`business-model-value-proposition.md`)](./business-model-value-proposition.md)
* **Value proposition canvas** for the primary service-business owner and the secondary marketer.
* **Defensibility hypotheses** (context continuity, last-mile execution infrastructure, regional language layer, governed autonomy), to be tested rather than assumed.
* **Commercial model:** no in-product billing, price or payment provider in Phase 2; per-workspace usage and cost metering from day one; packaging decided later from observed repeat use and real costs (P4-02).

### 2. [MVP Definition & Release Boundaries (`mvp-definition.md`)](./mvp-definition.md)
* **Release Boundary:** Strict 16-week timeline committed to **Phase 2 (First Production-Ready Release)** delivered by 4 engineers (`A, B, C, D`) with 3×–5× AI-assisted compression (`planning/11-execution-contract.md`).
* **Personas:** Sarah, owner of an Arabic-first service business selling via inquiries or bookings (primary); an experienced marketer (secondary).
* **Core Product Flow:** sign-up (email link or Google) $\rightarrow$ confirmed essential intake $\rightarrow$ Chat **or** Roadmap Discovery $\rightarrow$ bounded research and Tasks $\rightarrow$ documents in Deliverables and Posts in Scheduling $\rightarrow$ exact-approval Facebook publishing $\rightarrow$ requested one-off analysis, context holds (FR-48) and honest handoffs (FR-49).

### 3. [Evaluation Framework & Quality Benchmarks (`evaluation.md`)](./evaluation.md)
* **The 24-Case Scenario Library:** Authored contrast pairs testing sparse context, fulfillment constraints, dialect authenticity, and failure recovery.
* **Arabic & English Fluency Rubrics:** Strict scoring across Fluency, Language Fit, Brand Fit, Cultural Fit, and Factual Grounding (≥ 80% pass rate on held-out suite without major correction).
* **Brain Value Experiment:** Blind treatment vs. control; the numeric target is frozen with the rubric in weeks 1–2.
* **Binding Acceptance Gates:** all active AC-01–25 and AC-27–58 (AC-26 retired), zero critical truthfulness/control violations, and the ten-minute first-value usability target.

### 4. [Authoritative Decision Registry (`decision-registry.md`)](./decision-registry.md)
* Chronological record of product and architecture decisions (D-01 to D-74), aligned with PRD v2.0 and finalized engineering decisions, plus a superseded-decisions history.
* The PRD remains the tie-breaker; the registry explains why each choice was made.
