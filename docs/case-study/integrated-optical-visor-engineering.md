# Engineering Case Study: Integrated Optical Visor (`Team 10`)

> **Live Interactive Browser Workbench**: Try our real-time **[HTML5 Canvas Gullstrand Ray-Tracing & Prentice's Rule Optical Lab](https://soham0777.github.io/inventx-2026-iit-jammu-journey/case-study.html#gullstrand-lab)** directly in the browser, or run the unit-tested Python simulators locally from [`src/optical-simulators/`](../../src/optical-simulators/README.md).
>
> **IP Confidentiality Notice**: Proprietary claim prose, numbered patent CAD drawings (`Figs. 1–4`), and shared `.f3d`/`.f3z` assemblies covered under unpublished **Indian Provisional Patent Application `202611112743`** (`filed 20 Sep 2026`, co-inventors **Kushal Singh, Gurneet Kaur, Soham Kadu**) remain strictly excluded.

---

## 1. Executive Summary & Multidisciplinary Attribution

| Dimension | Verified Engineering Record |
|---|---|
| **Cohort & Track** | InventX 2026 — IIT Jammu (`Team Number 10`, *Mobility & Transport*) |
| **Problem Triad** | **(1)** Cranial temple/ear tissue compression (`80.7%` friction; up to `57%` helmet avoidance in literature); **(2)** Optical vertex shift (`12–15 mm → 30–35 mm`) & Prentice's Rule prismatic decentration across `60–70 mm` adult IPD; **(3)** Non-universal visor/Pinlock ecosystems (`180–240 mm` pin spread). |
| **Team 10 Roles** | **Gurneet Kaur** (*GNA University* — primary `N = 114` rider survey lead, industrial/CAD & visual storytelling collaborator, co-inventor); **Kushal Singh** (*DTU* — mechanical CAD collaborator, pitch script lead `Script_InventX26`, helmet ergonomics demonstrator, co-inventor); **Soham Prabhakar Kadu** (*Sanjivani University* — 5 Python Gullstrand ABCD optical simulators, 17-patent & 7-paper literature synthesis, SLA Clear resin inquiry, Jammu eye-clinic trial-frame check, twilight motorcycle field tests, co-inventor). |
| **Tagline Evolution** | Gen 1 (*"Clear Vision. Perfect Fit. Zero Friction."*) $\longrightarrow$ Gen 3 Finale (***"Focus on the Road, Not Your Glasses"***) |

![Ishikawa Root-Cause Fishbone Analysis](../assets/diagrams/ishikawa-root-cause-fishbone.svg)

---

## 2. Empirical Problem Quantification (`N = 114` Primary Survey + `4` Published Studies)

| Primary Metric (`data/survey_summary.json`, `N = 114`) | Count / Share | External Literature Corroboration |
|---|---|---|
| **Felt unsafe riding due to unclear vision (`Q4`)** | **`76 / 114` (`66.7%`)** *(rises to `70.7%` among spectacle-issue riders)* | WHO road safety & EU Driving Test (`EDT ≥120° × 40°` binocular perimetry mandate). |
| **Experienced ≥1 spectacle-helmet friction issue (`Q5`)** | **`92 / 114` (`80.7%`)** | Wang et al. Logit study (`up to 57%` helmet non-compliance linked to eyewear incompatibility). |
| **Suffered ≥3 simultaneous friction issues per ride** | **`53 / 114` (`46.5%`)** | Du et al. (2024): cranial discomfort rises linearly with temple clamping force (`p < 0.01`). |
| **Donning (`46.5%`) / Doffing (`41.2%`) / Ear pain (`33.3%`)** | **`80 / 114` (`70.2%` fit/pain)** | EDT Perimetry (`N = 30`): wide temples cut temporal eye-motion visual field by **`33%`**. |
| **Rain/wind/dust (`62.3%`), Night glare (`41.2%`), Fog (`29.8%`)** | Compounding environmental hazards | Mangalore Youth Survey (`N = 118`): **`72%` fogging**, **`67.6%` scratches**, **`66%` rain blur**, **`51.7%` glare**. |

---

## 3. Why Existing Solutions & Generation 1 Failed (`17-Patent Benchmark`)

![Pinlock Spacing and Air-Gap Incompatibility](../assets/charts/pinlock-brand-spacing-incompatibility.png)

| Solution / Patent Family | Mechanism | Physical or Regulatory Failure Mode |
|---|---|---|
| **Standard Spectacles Under Helmet** | Temple arms wedged between skull & EPS/cheek liner | Auricular/trigeminal nerve compression (`33.3%`), `33%` temporal blind strip (thick arms), frame slip on potholes, orbital injury risk. |
| **Pinlock® Inserts (`EP 2 217 424 B1` + 9 patents)** | `0.5–2.5 mm` sealed hydrophilic moisture film between visor pins | Zero refractive power; **pin spacing varies `180–240 mm` across brands**; absent on budget Indian commuter helmets; flips away when visor opens. |
| **Direct Visor-Bonded Rx (`US 7,798,635 B1`)** | Index-matched adhesive permanently glues Rx lens (`≥40%` area) to visor | **Loses corrective vision whenever rider cracks visor at traffic lights**; non-shareable; zero IPD calibration. |
| **Invasive Forehead Peg (`WO 1996/012985 A1`)** | Threaded bolt driven into thickened forehead EPS foam | **Puncturing EPS crush foam violates DOT / ECE 22.06 / BIS IS 4151 crash attenuation.** |
| **Liner Ratchet / Native Dual-Visor (`DE 101 33 810`, `VISI-CLEAR`)** | Custom shortened temples or factory-molded inner visor | Requires proprietary OEM helmet manufacturing; cannot retrofit millions of existing helmets. |
| **Modular Flip-Up / Contact Lenses** | Hinged chin bar or corneal contact lenses | Modular chin latches carry `57.7%` crash disengagement citation + excess weight (`45.6%` rider concern); contact lenses suffer highway wind desiccation, dust foreign-body risk, & UV exposure (`Finale Slide 17`). |

---

## 4. Three-Generation Architectural Evolution

![Three-Generation Prototype Genealogy](../assets/diagrams/three-generation-prototype-genealogy.svg)

---

## 5. Mathematical & Optical Engineering Proof

1. **Corneal Vergence & Forward Vertex Compensation**:
   $$F_c = \frac{F_s}{1 - d_s F_s}, \qquad F_h = \frac{F_s}{1 + (d_h - d_s) F_s}, \qquad M = \frac{1}{1 - d_h F_h}$$
   Verified via 6 automated unit tests (`python -m unittest discover -s src/optical-simulators/tests`).
2. **Prentice's Rule Prismatic Tolerance & `60–70 mm` IPD Track**:
   $$\Delta = c_{\text{cm}} \cdot |F|$$
   At `-4.00 D`, a `2 mm` horizontal IPD mismatch induces `0.8 Δ` prism (`> 0.5 Δ` clinical comfort threshold), requiring `≤ 1.0 mm` horizontal eye-box positioning across the `60–70 mm` adult IPD range via self-lubricating **Acetal (`POM`)** sliders.
3. **Aperture & Perimetry Sizing**:
   A **`53 mm` circular optical polycarbonate blank** positioned at **`30 mm` vertex distance** preserves **`~110.4°` horizontal FOV**, exceeding the `105°` `ECE 22.05` lateral benchmark while maintaining a **`30–35 mm` convective air corridor** (aligned with Indian BIS CFD forehead-to-chin $\text{CO}_2$/moisture evacuation).

---

## 6. Materials & Structural Selection Matrix

| Subsystem | Selected Material | Engineering Justification & Bench Spec | Pitfall Avoided |
|---|---|---|---|
| **Viewport Anchor** | **3M™ VHB™ 4910 / 4939** Acrylic Foam | Supports **`1.5 kg` on `0.5 in²` for `10,000 min`** static shear; viscoelastic vibration damping; `0` drilled holes. | Avoided shell drilling (`Week 4 12:35` safety failure). |
| **Optical Carrier** | **Lexan™ HP92AF** Polycarbonate *(prototyped via PETG/TPU & SLA Clear v4.1)* | High impact toughness, permanent hydrophilic anti-fog hard-coat, thermal stability `> 120 °C`. | Avoided `PLA` softening (`> 55 °C` inside sun-parked helmets). |
| **Refractive Blanks** | **Optical-Grade Polycarbonate / CR-39 (`53 mm`)** | Shatter-resistant, UV-400 blocking, zero stair-step diffraction under oncoming night headlights (`41.2%` glare hazard). | Avoided unpolished SLA resin night-headlight scatter. |
| **IPD Linear Rail** | **Acetal (`POM`)** | Low kinetic friction, self-lubricating, high dimensional stability against highway dust. | Avoided galling/sticking in `60–70 mm` lateral slides. |
| **Lens Retainer** | **Transparent Silicone Rubber** | Compliant grooved seat grips varying diopter edge thicknesses & isolates road pothole shock (`Week 4 Grade B+`). | Avoided brittle rigid snap cracking on high-minus edges. |

---

**Next**: [Optical Physics Derivations & Simulator CLI Guide](./optical-physics-and-simulators.md) · [17-Patent & 7-Study Literature Index](../reference/RESEARCH_AND_PRIOR_ART.md)
