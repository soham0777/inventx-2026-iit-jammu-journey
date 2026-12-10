# Chapter 5 — The Week 4 Evaluation Crisis: Minute-by-Minute 26-Minute Jury Autopsy (`23 – 28 Jun 2026`)

> **Provenance**: `[Archive Evidence]` — Reconstructed directly from Team 10's complete 26-minute Week 4 evaluation Q&A record (`week_4_video.docx` & [`data/week4_evaluation_autopsy.json`](../../data/week4_evaluation_autopsy.json)), preserving all 10 graded dimensions (`Grades F to B+`), technical contradictions caught on stage, and the architectural pivot that produced Provisional Patent `202611112743`.

![Week 4 Evaluation Critique to Engineering Pivot](../assets/diagrams/week4-pivot-engineering-flow.svg)

---

## 1. What We Walked In With: Generation 1's Hidden Contradictions

Walking into Week 4 reviews (`23 & 25 June 2026`), Team 10 pitched an early **Pinlock-pinned elliptical insert** (*"Clear Vision. Perfect Fit. Zero Friction."*), backed by early sketches that still showed mechanical visor pins or stainless-steel attachment fasteners:

| Rejected Generation 1 Exploded Concept (`Weeks 1–3`) | Rejected 2D Piece-List Drawing (`Item 4: Fasteners`) |
|---|---|
| ![Abandoned Gen 1 Pinlock Concept](../assets/photos/gen1-pinlock-exploded-concept.jpg) | ![Abandoned Gen 1 Fastener Blueprint](../assets/photos/gen1-visor-fastener-blueprint.jpg) |
| *Early elliptical Pinlock-post carrier — flips out of view whenever the rider lifts the outer visor.* | *Early 2D piece-list drawing whose fastener callout triggered the judge's `12:35` question: "You have to drill a hole here?"* |

---

## 2. Complete 10-Dimension Timestamped Jury Autopsy (`00:00 – 26:03`)

Most portfolios hide their worst Q&A moments. Below is the **actual unvarnished scorecard** from our Week 4 review — because understanding *why* each answer earned a `D-` or `F` is the fastest way for a future InventX team to bullet-proof their own invention:

![Compound Survey Burden and Week 4 Jury Rubric](../assets/charts/survey-burden-and-week4-rubric.png)

| Timestamp | Jury Challenge / Dimension | Grade | What Went Wrong on Stage | Week 5–6 Engineering Fix |
|---|---|:---:|---|---|
| **`04:09 – 05:38`** | **Indian Helmet Market & Pinlock Universality** | **`C+`** | Claimed *"every helmet has a Pinlock."* Judges immediately countered that budget Indian commuter helmets (`< ₹1,500`) lack Pinlock pins, and pin spans vary (`180–240 mm`). | Abandoned Pinlock posts completely; moved to universal non-invasive `3M VHB` viewport receivers. |
| **`05:59 – 07:37`** | **Product Boundary & Optician Friction** | **`B`** | Judges couldn't tell if buyers purchased a whole helmet or an aftermarket attachment, and flagged multi-step optician edging friction. | Defined a standalone aftermarket modular kit accepting standard `53 mm` circular ophthalmic lens blanks. |
| **`08:01 – 09:15`** | **Why "Easy-Fit" Foam Grooves Aren't Enough** | **`B+`** | Judge noted riders already wear thin-wire sunglasses inside grooved cheek pads. | Explained temple-thickness limits plus continuous nose-bridge slip under braking/potholes (`80.7%` survey friction). |
| **`10:58 – 12:43`** | **Structural Resting & Shell Drilling** | **`D+`** | Vague `210–213 mm` verbal explanation prompted *"How is it going to rest, that's the major problem"* (`12:03`) and *"You have to drill a hole here?"* (`12:35`). | Zero drilling: specified **3M™ VHB™ 4910** acrylic foam tape (`1.5 kg / 0.5 in²` static shear for `10,000 min`) + tactile snap dock. |
| **`13:00 – 14:29`** | **Carrying Everyday Glasses Off-Bike** | **`D-`** | Dismissively replied *"put it in your pockets, it's not that big deal"* — failing empathy for fragile daily prescription glasses. | Engineered tool-free quick-release carrier detachment + crush-safe carry workflow. |
| **`16:04 – 19:06`** | **Vertex Distance Shift & Math Contradiction** | **`F`** | Introduced compensated Rx mid-Q&A without slides; quoted `-5.0 D → -4.4 D` at `40 mm` VD with inconsistent sign math; layman optician confusion. | Built **5 Python Gullstrand ABCD ray simulators**, derived exact $F_h = F_s / (1 + \Delta d \cdot F_s)$ tables, and calibrated at `30 mm` VD. |
| **`20:03 – 20:46`** | **`35 U.S.C. §103` Obviousness Warning** | **`C`** | Judge suggested putting Rx lenses into built-in flip-down sun visors, warning *"if you combine these two things... your product is obvious."* | Completed 17-patent teardown; engineered stationary viewport dock + `60–70 mm` Acetal IPD rail + silicone damping (`30` claims filed). |
| **`21:27 – 23:05`** | **Daily Ocular Switching Strain** | **`D`** | Weakly compared switching between daily glasses and helmet optics to 2-day new-spectacle adaptation. | Matched corneal-plane vergence ($F_c$) so retinal focal demand stays identical between `12 mm` glasses and `30 mm` helmet optics. |
| **`24:25 – 24:40`** | ***"Do Not Change the Distance"* & FOV Baseline** | **`C+`** | Quoted `"61.2% vs 40% FOV"` (`US7798635`) without defining angular perimetry baseline; judge delivered key advice: ***"do not change the distance."*** | Replaced vague `%` claim with exact angular perimetry: **`53 mm` circular blank = `110.4°` horizontal FOV** (`≥105°` ECE threshold). |
| **`25:13 – 26:03`** | **Silicone Gasket Thickness & Bump Retention** | **`B+`** | Explained compliant silicone groove elasticity cleanly, though road bump testing wasn't filmed yet. | Validated across **10 twilight motorcycle road-test runs** outside Gomti academic block (`09 Jul 2026`). |

---

## 3. Three Rules Future Cohorts Should Steal From Our Worst Day

`[Student Guidance]`

1. **Never Dismiss a User Inconvenience on Stage (`14:21 Grade D-`)**: The moment you say *"users can just put fragile glasses in their jeans pocket, it's not a big deal,"* you signal to jurors that you fell in love with your CAD model and stopped caring about the human user.
2. **Never Quote Unverified Back-of-Envelope Numbers (`16:04 Grade F` & `05:30 Grade C+`)**: Saying *"every helmet has Pinlock"* or quoting an unverified `-5.0 → -4.4 D` shift invites immediate technical dissection. If a number isn't backed by simulation or literature, say *"we are measuring that exact curve this week."*
3. **Treat Harsh Week 4 Critique as Your Patent Claim Checklist**: Look at the right-hand column of our table above — every single feature that made our final **25-slide Finale Master Deck** and **Provisional Patent `202611112743`** defensible was forged directly by fixing Week 4's toughest objections!

---

**Previous**: [Chapter 4 — Literature & First Drafts](./04-research-optics-modeling-and-prior-art.md) · **Next Chapter**: [Chapter 6 — Prototyping, Simulators, CAD & Field Tests](./06-prototyping-iterations-and-testing.md)
