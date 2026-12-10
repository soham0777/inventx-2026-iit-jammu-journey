# Engineering Case Study: Integrated Optical Visor (`Team 10`)

> **Provenance & Confidentiality Statement**: Case study compiled strictly from archived survey aggregates (`N = 114`), open-sourced Python ray-transfer optical simulators authored by Soham Kadu (`src/optical-simulators/`), clinical ophthalmology notes (`20 Jun 2026`), and documented Week 4 Q&A engineering critiques (`week_4_video.docx`). Proprietary claim prose, proprietary latching dimensions, and shared Fusion 360 (`.f3d`/`.f3z`) files covered under unpublished **Indian Provisional Patent Application `202611112743`** (`filed 20 Sep 2026`, co-inventors **Kushal Singh, Gurneet Kaur, Soham Kadu**) are intentionally excluded to respect Indian Patent Office confidentiality and co-inventor rights.

---

## 1. Executive Summary & Team Roles

| Attribute | Verified Record |
|---|---|
| **Programme Track** | Mobility & Transport (`Team 10`, InventX 2026 — IIT Jammu) |
| **Core Problem** | Spectacle-wearing two-wheeler commuters face ear/temple pain, fitting snag, breath fogging, frame shifting, and unsafe visual impairment inside full-face helmets. |
| **Contributors** | **Gurneet Kaur** (*GNA University* — primary `N=114` survey lead, industrial/CAD & storytelling collaboration); **Kushal Singh** (*DTU* — mechanical CAD & pitch script collaboration, helmet ergonomics demo); **Soham Prabhakar Kadu** (*Sanjivani University* — Python Gullstrand optical modeling, SLA resin outreach, prior-art research, ophthalmology clinic validation, bike road tests) |
| **Core Architecture Shift** | Generation 1 (**Pinlock-mounted outer visor concept**) $\xrightarrow{\text{Week 4 Grade F Critique}}$ Generation 2 (**Non-invasive internal chassis using 3M VHB bonding, IPD adaptability, & vertex-compensated wide-FOV optics**) |

---

## 2. Quantified Problem Definition (`N = 114` Riders)

Before designing mechanics, primary user research gathered **`114` anonymized responses** (`data/survey_summary.json`, collected `04 Jun – 02 Jul 2026`):

- **`66.7%` (`76 / 114`)** felt unsafe while riding because they could not see clearly (`Q4`).
- **`80.7%` (`92 / 114`)** reported at least one recurring friction issue wearing spectacles inside a helmet (`Q5`), led by:
  - Difficulty putting on helmet (`46.5%` / `53`),
  - Difficulty removing helmet (`41.2%` / `47`),
  - Ear/temple pain (`33.3%` / `38`),
  - Difficulty adjusting glasses once worn (`32.5%` / `37`),
  - Tightness (`26.3%` / `30`), long-ride discomfort (`24.6%` / `28`), side-of-head pressure (`21.1%` / `24`).
- **Secondary environmental compounding stressors (`Q3`)**: Rain/wind/dust (`62.3%`), night headlight glare (`41.2%`), helmet discomfort (`36.0%`), spectacles fogging (`29.8%`).

### Root Physical Conflict

Two rigid structures compete for identical head volume around the zygomatic arch and temporal bone: **spectacle temple arms** vs. **energy-absorbing EPS/cheek-pad foam**. Meanwhile, standard spectacles sit at a clinical vertex distance of $d_s \approx 12\text{–}15\text{ mm}$ from the cornea — a geometry incompatible with visor-coupled shields (`~28–40 mm`).

---

## 3. Benchmarking Design Space vs. Prior Solutions

During prior-art analysis (`Weeks 2–5`), Team 10 evaluated why five common existing approaches fall short for daily Indian motorcycle riders:

| Existing Approach | How It Works | Primary Engineering Failure Mode |
|---|---|---|
| **Standard Spectacles Under Helmet** | Rider threads temple arms behind tight cheek pads | Temple/ear pain (`33.3%`), insert/removal struggle (`46.5%`), frames bend or shift over potholes, fog inside closed shell |
| **Pinlock® Anti-Fog Inserts** | Dual-pane thermal air barrier clipped between visor pins | Solves breath fogging *only*; carries no Rx refractive power and flips away every time visor opens |
| **"Easy-Fit" Cutout Helmets** | Cheek liner carved slightly thinner near temples | Slight pain relief while stationary; still requires pulling arms on/off daily, compresses over time, still traps temple bulk |
| **Modular / Flip-Up Helmets** | Pivoting chin bar opens upward | Easier glasses put-on, **zero fix** once closed for bumps, weight (`45.6%` priority), or breath fogging |
| **Elastic Goggle / Ski Rx Inserts** | Foam compression band tensioned against inner rim | Gasket limits temporal field (`~95–100°`), foam traps summer heat/sweat, elastic shifts during hard braking |

---

## 4. Critical Constraints Engineered From Week 4 Critique

Instead of adding unnecessary electronics or cutting holes into certified EPS/polycarbonate shells, Team 10 anchored Iteration 2 around five testable engineering constraints (`docs/chapters/05-week4-critique-and-the-engineering-pivot.md`):

1. **Non-Invasive Mounting (`Zero Shell Drilling`)**: Evaluated **3M™ VHB™ 4910 / 4939** industrial acrylic foam tape (~15 psi firm wet-out pressure, 24–72 h dwell curing) inside the viewport rim so helmet impact attenuation integrity stays completely unmodified.
2. **Decoupled From Outer Visor Motion**: Anchoring optics inside the viewport rather than onto the outer polycarbonate visor means riders keep crisp road prescription vision even if they crack the outer windshield slightly at traffic lights in traffic or monsoon humidity.
3. **Vertex-Compensated Optics (`No Blind Diopter Copy`)**: As lenses move away from `12–15 mm` toward `~30 mm`, effective prescription vergence shifts predictably (`docs/case-study/optical-physics-and-simulators.md`). Compensated blanks keep retinal image sharpness constant.
4. **Wide Aperture Sizing (`53 mm` Blank / `110.4°` Horizontal FOV)**: Simulating rotational scanning angles confirmed that a generous `53 mm` circular lens blank clears peripheral cornering sightlines (~`110.4°` horizontal coverage at `30 mm` VD) instead of creating narrow "keyhole" tunnel vision.
5. **User Adjustability (`IPD`) & Quick Release**: Low-friction **Acetal (`POM`)** adjustment tracks adapt across varying human interpupillary distances while quick detachment answers Week 4's convenience feedback (`Grade D-` -> detachable carrier concept).

---

## 5. Material & Fabrication Matrix

| Component | Material / Process Evaluated | Selection Rationale | Documented Learning / Failure Lesson |
|---|---|---|---|
| **Refractive Lenses** | Ground Ophthalmic Substrates (`CR-39 / Polycarbonate`) vs Clear SLA Resin (`Formlabs Form 3BL Clear v4.1`) | SLA Clear resin evaluated early via vendor quotation for rapid prototyping housings, whereas standard optical grinding provides scratch-free, night-glare-safe diopters | Printed clear SLA resin exhibits subtle layer scatter under bright night headlights unless polished & UV-coated rigorously — use real optical blanks for eye-line testing! |
| **Linear IPD Sliding Track** | **Acetal (`POM`)** | Low kinetic friction coefficient, high dimensional rigidity, zero galling | Prevents jammed adjustments after dust/monsoon grit enters viewport |
| **Structural Brackets** | Engineered Polymers (`PETG/ASA/ABS` test prints + `Zoo KCL` snap studies + `Lexan` housing target) | High heat deflection temperature (`HDT`) inside parked Indian helmets under summer sun | **Critical Lesson**: Standard PLA softens in parked helmets (>55 °C)! Always validate thermal deflection when picking filament/resin for vehicles |
| **Perimeter Interface** | Silicone Gaskets + **3M VHB** Tape | Shock damping + vibration isolation + non-destructive attachment | Surface IPA degreasing before VHB application is mandatory (`24–72 h` full strength build) |

---

## 6. Validation Trajectory & Remaining Limitations

- **Clinical Ophthalmology Reality Check (`20 Jun 2026`)**: Verified trial frame spacing and IPD graduation ergonomics inside a real clinical eye room in Jammu.
- **Computational Ray-Trace Validation (`Weeks 4–5`)**: Executed paraxial matrix models across `normal (24.0 mm)`, `myopia (25.5 mm)`, and `hyperopia (22.5 mm)` eye baselines (`src/optical-simulators/`).
- **Twilight On-Road Helmet Validation (`09 Jul 2026`)**: Tested assembled black SMK full-face prototype under twilight riding outside Gomti academic block (`IIT Jammu`) before Finale jury pitch (`10 Jul 2026`).

### Honest Engineering Limitations (Future Improvement Roadmap `[Student Guidance]`)
1. **Astigmatic Cylindrical Axis Tolerance**: Suspended inserts without temple anchor pressure must keep torsional rotation strictly `< ±2°` for high-cylinder astigmatism riders.
2. **Thermal & Crash Certification**: Real consumer commercialization requires drop/impact acceleration sled validation under BIS `IS 4151` / `ECE 22.06` / `DOT` test regimes — outside a 6-week academic prototyping budget.
3. **Sweat / Dust Ingress on Rails**: Long-term road testing (`>1,000 km`) is still required to benchmark Acetal sliding clearances against fine highway dust.

---

**Next**: [Optical Physics & Python Simulator Deep Dive](./optical-physics-and-simulators.md)
