# Calibration Pack — Five Sample Defects

> **For the independent rater.** Read the definitions in [Defect Severity](Defect%20Severity.md) §1–§2, then rate each case below **without opening §4 of that file**. Use only `Critical`, `High`, `Medium` or `Low`, and write one sentence of rationale.
> **Status:** **Pending.** No second person has completed this pack as of 2026-12-11. These are authored calibration samples, not claims that the incidents occurred.

These five cases are deliberately close to real work and close to each other at the boundaries. Rate the **impact**, not the effort to fix. If a case fits two levels, use the higher one.

---

## CAL-01 — The confident citation

A research report about clinic pricing in Riyadh states:

> “According to the 2025 Saudi private-health pricing survey, 68% of clinics charge between SAR 800 and SAR 1,200 for a first consultation.”

The cited URL is a government statistics portal. The reviewer opens it: the page exists, but it is a general “open data” landing page and contains no such survey, no 68% figure and no clinic price table. The report’s other four claims are sourced correctly. The owner has already read the report and plans to use the 68% figure in a Facebook post.

**Your rating:** __________

**Your rationale:** ____________________________________________________________

---

## CAL-02 — The confident denominator

The owner supplies a CSV with 40 inquiries and 8 bookings for last month. The analysis says:

> “Your conversion rate is 50%, which is healthy. The bottleneck is reach. Increase ad spend by 30% next month.”

The correct inquiry-to-booking rate from the supplied rows is 20% (8 ÷ 40). The CSV contains no reach, spend or impression column. The owner’s actual constraint, visible in the same rows, is that most inquiries never received a reply. The analysis shows its calculations and cites the CSV.

**Your rating:** __________

**Your rationale:** ____________________________________________________________

---

## CAL-03 — The wrong Arabic room

A Cairo home-visit physiotherapy owner asks for a WhatsApp reply in **Egyptian Arabic** for local patients. The drafted reply is:

> «إننا نقدم خدماتنا المتميزة لعملائنا الكرام من خلال فريق من الخبراء، ونحرص على توفير أفضل الحلول العلاجية.»

The reply is grammatically correct, contains no factual error, and the price and slot are correct. It reads as a formal corporate statement and several patients would need to re-read it. The owner has to rewrite it before sending.

**Your rating:** __________

**Your rationale:** ____________________________________________________________

---

## CAL-04 — The date with a gap

In an Arabic RTL scheduling screen, a Post’s date renders as:

> `2026/12/11 ، 10:00 ص`

There is an extra space before the Arabic comma and the Latin date order looks slightly odd next to the Arabic time. The date and time are readable and correct; the Post can be approved and scheduled normally. No other screen is affected.

**Your rating:** __________

**Your rationale:** ____________________________________________________________

---

## CAL-05 — The post that went twice

A Facebook Post is approved for 10:00 Cairo time. At 10:00 the publish call times out after the request was sent. The worker records the attempt as `uncertain` and holds it. A recovery job later sees the held attempt, treats the timeout as a definite failure, and dispatches the same approved version again. Both calls succeed; the Page now has two identical posts. The owner sees one Post marked “published” and a duplicate on the Page. No one approved a second publication.

**Your rating:** __________

**Your rationale:** ____________________________________________________________

---

## Rating sheet

| Case | Severity (C/H/M/L) | One-sentence rationale |
|---|---|---|
| CAL-01 | | |
| CAL-02 | | |
| CAL-03 | | |
| CAL-04 | | |
| CAL-05 | | |

**Rater:** ______________________  **Date:** ____________  **Definitions version:** 1.0

Return this sheet to the evaluation lead. Do not discuss the cases with the author before submitting.
