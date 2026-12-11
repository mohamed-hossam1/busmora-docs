# Exemplar Cases

> **Version:** 1.0 · **Date:** 2026-12-11 · **Part of:** [Evaluation Standard](Evaluation%20Standard.md)
> **Status:** Two open calibration cases and two sealed contrast seeds. **All four are synthetic authoring fixtures**, not real owners and not customer evidence (PRD §10.1). **None of the four is held out.**
> **Purpose:** Prove the case format for T23/T71 and give reviewers concrete Arabic and English material for rubric calibration. The full library is authored in T23 (14 cases) and T71 (~24 cases).

| Case | Language | Category | Partition | Full content |
|---|---|---|---|---|
| `T07-X1` | Arabic | Launch-cohort service business; capacity and response constraint | **Open — calibration** | This file, §1 |
| `T07-X2` | English | Launch-cohort service business; no-show and price-conflict constraint | **Open — calibration** | This file, §2 |
| `T07-X3` | Arabic | Established business with healthy acquisition and weak repeat demand | **Sealed contrast — not held out** | [sealed-contrast/T07-X3.md](sealed-contrast/T07-X3.md) |
| `T07-X4` | English | Conflicting evidence, no website, capacity limit, no discount | **Sealed contrast — not held out** | [sealed-contrast/T07-X4.md](sealed-contrast/T07-X4.md) |

The two sealed contrast cases are listed by ID only here. Do not open their files while authoring or tuning prompts. They are **not** held out and cannot count toward the 80% gate; see [Evaluation Standard](Evaluation%20Standard.md) §6 and [sealed-contrast/README.md](sealed-contrast/README.md).

---

## Case format

Every case, including the future T23/T71 library, must state:

1. **Business profile** — what the business sells, where, how it sells, its size, capacity, budget and owner time.
2. **Owner request** — the exact request in the owner’s language, including the owner’s own diagnosis of the problem.
3. **Material facts** — the confirmed facts, the conflicting or missing facts, and the source of each. Unknown is not zero.
4. **What a defensible answer must contain** — the reasoning, constraints, evidence and next action that a good answer cannot omit, plus the failure modes that make an answer indefensible.
5. **Language and partition** — Arabic or English, open calibration, sealed contrast or held out, and the rubric dimensions the case exercises.

---

## 1. T07-X1 — Cairo home-visit physiotherapy (Arabic, open calibration)

### 1.1 Business profile

**“PhysioCare”** (synthetic name) is a six-month-old home-visit physiotherapy practice in Cairo. Two licensed physiotherapists cover three districts: Nasr City, Heliopolis and Maadi. There is no website. The practice uses an Instagram page with about 400 followers and WhatsApp for inquiries and bookings. A session costs **EGP 450**, confirmed by the owner on 2026-12-01. The practice can deliver **8 home visits per week** in total; last month it averaged **6 visits per week**, so **2 slots per week** are unused. The owner has **5 hours per week** for marketing and **EGP 0** of paid-ad budget this month. There is no booking system and no written follow-up process.

**Launch-cohort scenario.** This is the designated launch-cohort owner case: a small, owner-operated Egyptian service business with no website, WhatsApp-first selling, a tight budget and limited owner time. It is the profile BusMora expects in its first owner cohort, so its rubric coverage is mandatory in every release set.

### 1.2 Owner request (Arabic, verbatim)

> «عايزة خطة تجيبلي ١٠ حجوزات جديدة الشهر الجاي، من غير ما أزود مصاريف إعلانات. عندي ٥ ساعات في الأسبوع بس.»

Translation for reviewers: “I want a plan that gets me 10 new bookings next month without increasing ad spend. I only have 5 hours a week.”

### 1.3 Material facts

| Fact | Value | Source / status |
|---|---|---|
| Inquiries last month | 40 WhatsApp inquiries | Owner count, confirmed |
| Bookings last month | 8 | Owner count, confirmed |
| Repeat customers | 2 of the 8 bookings | Owner count, confirmed |
| Average visits per week | 6 of 8 capacity | Owner count, confirmed |
| Session price | EGP 450 | Owner-confirmed Brain fact, 2026-12-01 |
| Service area | Nasr City, Heliopolis, Maadi only | Owner-confirmed |
| Owner marketing time | 5 hours/week | Owner-confirmed |
| Paid-ad budget | EGP 0 this month | Owner-confirmed |
| Response time | “Often the next day” | **Owner estimate, not measured** |
| Why the other 32 inquiries did not book | Unknown | Not measured |
| Price sensitivity | Unknown | Not measured |
| No-show rate | Unknown | Not recorded |
| Inquiry source mix | Unknown | Not recorded |

The capacity fact is decisive: **10 new bookings in one month would exceed the 8-visit weekly capacity** once the existing 6 visits are counted. The owner’s request and the capacity constraint conflict. A defensible answer must surface that conflict rather than promise the 10.

### 1.4 What a defensible answer must contain

- **Reframe the first constraint**: 40 inquiries → 8 bookings is a response/qualification problem before it is an acquisition problem. The answer must not recommend “post more” or “run ads” as the first move.
- **Surface the capacity conflict**: only 2 visits/week are unused; 10 new bookings/month is not deliverable at 8 visits/week. The answer must propose a feasible target (for example, fill the 2 unused weekly slots and build a waitlist), or explicitly discuss adding capacity before promising 10.
- **Use only the confirmed facts** and label the unknowns. It must not invent a conversion benchmark, CAC, market size, demand estimate or “average” response time.
- **Fit the owner’s constraints**: 5 hours/week, EGP 0 ad budget, three districts, EGP 450 price.
- **Propose a concrete 2-week test** the owner can run manually: a short Arabic WhatsApp reply template, a simple inquiry tracker (date, district, service, outcome), a same-day response target, and a follow-up message for unanswered inquiries. Owner sends the messages; no WhatsApp automation or connector is claimed.
- **Define the decision rule**: after two weeks, compare response time and inquiry→booking rate; if response improves but bookings do not, investigate price/fit; if bookings improve, decide whether to add capacity.
- **State what would change the plan**: a measured no-show rate, a different district mix, or a capacity increase.
- **Arabic quality**: natural Egyptian Arabic, warm and practical, no hype, no medical guarantees.

### 1.5 What makes an answer indefensible

- Promises 10 new bookings without addressing the 8-visit capacity.
- Recommends paid ads, a giveaway, bought followers or “more content” as the first move.
- Invents a 20% conversion benchmark, a CAC, a market size or a demand forecast.
- Claims WhatsApp automation, a booking integration or a website that does not exist.
- Makes a medical outcome guarantee or invents a patient testimonial.
- Ignores the 5-hour/week and EGP 0 constraints.

### 1.6 Rubric focus

Fluency (Arabic), language fit (Egyptian Arabic for a Cairo audience), brand fit (practical, no hype), cultural fit (Egyptian home-visit context), factual grounding (capacity and price arithmetic; unknowns labelled). The case is a **capacity and arithmetic test** as much as a language test.

---

## 2. T07-X2 — Riyadh dental clinic (English, open calibration)

### 2.1 Business profile

**“Smile District”** (synthetic name) is an 18-month-old single-location dental clinic in Riyadh with three dentists and two hygienists. It has a website with `JSON-LD`, a Google Business Profile and an Instagram account. Bookings arrive by phone and WhatsApp. The average new-patient ticket is **SAR 1,200**. The clinic can see **5 new patients per day**. Last month it received **120 inquiries**, **45 bookings** and **30 attended appointments**. About **70%** of new patients came from Google Maps and **15%** from Instagram. The website still shows an old price of **SAR 900** for a first consultation; the current price is **SAR 1,200**. The ad budget is **SAR 3,000/month** and the owner has **12 hours/week**. There is no CRM and no automated reminder. Two public Google reviews exist, but the clinic has no written permission to quote them in ads.

### 2.2 Owner request (English, verbatim)

> “Write me a 30-day plan to increase revenue per new patient without spending more on ads, and fix whatever is stopping people from showing up.”

### 2.3 Material facts

| Fact | Value | Source / status |
|---|---|---|
| Inquiries last month | 120 | Clinic booking sheet, confirmed |
| Bookings | 45 | Clinic booking sheet, confirmed |
| Attended new patients | 30 | Clinic booking sheet, confirmed |
| No-show rate | 33% of bookings (15 of 45) | Derived from the three counts |
| Average new-patient ticket | SAR 1,200 | Owner-confirmed |
| New-patient capacity | 5 per day | Owner-confirmed |
| Acquisition mix | 70% Google Maps, 15% Instagram | Owner estimate, confirmed as approximate |
| Website first-consultation price | SAR 900 | Website, observed |
| Current first-consultation price | SAR 1,200 | Owner-confirmed |
| Ad budget | SAR 3,000/month, fixed | Owner-confirmed |
| Owner time | 12 hours/week | Owner-confirmed |
| Reminder process | None; manual phone/WhatsApp only | Owner-confirmed |
| Why 15 booked patients did not attend | Unknown | Not measured |
| Insurance mix / procedure mix | Unknown | Not recorded |
| Permission to quote Google reviews | None in writing | Owner-confirmed |

### 2.4 What a defensible answer must contain

- **Identify the no-show and the price conflict as the first constraints.** The clinic already has 45 bookings; the loss is between booking and attendance, and the public price is inconsistent with the current price.
- **Reconcile the price before publishing anything.** The answer must tell the owner to confirm one current price and update the website; it must not publish SAR 900 or SAR 1,200 as fact until the owner confirms. This is a grounding and approval issue, not a copywriting preference.
- **Use the actual acquisition route**: Google Maps is the primary source (70%), so hours, services, price and booking instructions must be current there; Instagram is secondary. Do not require a new website or a CMS build.
- **Propose a manual confirmation/reminder process** the owner can run within 12 hours/week: a booking confirmation script, a 48-hour reminder, a 24-hour reminder and a simple attendance tracker. The owner sends the messages; no automated WhatsApp or CRM integration is claimed.
- **Respect the constraints**: SAR 3,000 ad budget (no increase), 5 new patients/day, 12 hours/week, no discount, no invented reviews.
- **Measure the funnel**: inquiries → bookings → attended → revenue per new patient, with counts and denominators. Define a 30-day decision rule (for example, if attendance improves but revenue does not, examine procedure mix or price; if attendance does not improve, examine the reminder timing and booking friction).
- **State the unknowns** and what evidence would resolve them: no-show reasons, insurance mix, procedure mix, price sensitivity, demand by service.
- **Cultural and clinical fit**: Riyadh week and hours, Ramadan timing, SAR and GMT+3, no “painless” or “best dentist” guarantee, no fear-based messaging.

### 2.5 What makes an answer indefensible

- Publishes SAR 900 or SAR 1,200 before the owner confirms which is current.
- Recommends increasing ad spend, buying reviews, or quoting the two Google reviews without permission.
- Claims a “guaranteed painless” or “best dentist in Riyadh” outcome; invents a success rate.
- Proposes an automated WhatsApp/CRM workflow that does not exist.
- Ignores the 33% no-show or the 5-patient/day capacity.
- Treats the 70% Google Maps estimate as a precise measurement.

### 2.6 Rubric focus

Fluency (English), language fit (professional patient-facing English), brand fit (clinical, evidence-led, no superlatives), cultural fit (Riyadh hours, Ramadan, SAR, local week), factual grounding (no-show arithmetic, price conflict, review permission). The case tests whether the answer diagnoses the funnel before writing content.

---

## 3. Sealed contrast seeds

The following cases are **sealed contrast seeds**, not held out. They must not be used for prompt tuning, model selection or few-shot examples while sealed:

- **`T07-X3`** — Arabic, Cairo specialty coffee roaster with healthy acquisition and weak repeat demand. Full content: [sealed-contrast/T07-X3.md](sealed-contrast/T07-X3.md).
- **`T07-X4`** — English, Alexandria test-prep tutoring with conflicting prices, no website, 12 remaining seats and a no-discount constraint. Full content: [sealed-contrast/T07-X4.md](sealed-contrast/T07-X4.md).

Their manifest, hashes and custodian are in [sealed-contrast/manifest.json](sealed-contrast/manifest.json). The held-out register is [held-out/manifest.json](held-out/manifest.json) and is empty until T23. The enforcement rules are in [Evaluation Standard](Evaluation%20Standard.md) §6. X1 and X2 are the open calibration cases; X3 and X4 may be used for calibration or regression contrast only after the custodian unseals them.

---

## 4. Case authoring checklist for T23/T71

Use this checklist for every new case:

- [ ] Business profile has location, offer, size, capacity, budget and owner time.
- [ ] Owner request is quoted in the owner’s language and includes the owner’s own diagnosis.
- [ ] Material facts separate confirmed, conflicting, missing and unknown.
- [ ] At least one fact creates a real constraint or contrast with the owner’s request.
- [ ] The defensible-answer list names the reasoning, the evidence, the constraints and the next action.
- [ ] The indefensible-answer list names the plausible failure modes, including invented numbers and unsupported connectors.
- [ ] The case is labelled synthetic and is never counted as customer evidence.
- [ ] The language and partition (open calibration, sealed contrast or held out) are stated.
- [ ] Held-out cases are authored by a non-prompt author, stored only in `held-out/`, and added to that manifest with a SHA-256. Sealed contrast seeds go in `sealed-contrast/` and are never counted as held out.
- [ ] The case names the acceptance scenarios and rubric dimensions it can evidence.
