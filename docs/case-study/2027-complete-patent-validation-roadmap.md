# 2027 Complete Patent Specification & Hardware Homologation Validation Roadmap

> **Scope & Patent Governance Note**: Indian Provisional Patent Application **`202611112743`** (*Integrated Optical Visor*) was filed on **`20 September 2026`** naming co-inventors **Gurneet Kaur** (*GNA University*), **Kushal Singh** (*Delhi Technological University*), and **Soham Prabhakar Kadu** (*Sanjivani University*). Under **Section 9(1) of the Indian Patents Act, 1970**, a Complete Specification (and any international PCT priority filing) must be lodged within **12 months (`on or before 20 September 2027`)**.
>
> This document outlines the **public, standards-aligned bench and homologation test roadmap** required to move a 6-week university invention prototype toward production-grade mechanical and ophthalmic validation — without disclosing confidential legal claim boundaries (`Claims 1–30`) or proprietary CAD tolerances.

---

## 1. Why Post-Finale Validation Matters for Student Inventors

A 6-week residential sprint like **InventX** proves:
1. **Human need** (`N = 114` primary survey respondents; `66.7%` unsafe/obstructed vision compromises),
2. **First-principles optical viability** (Gullstrand ABCD ray-tracing + clinical trial-frame acuity at Jammu Ophthalmology Clinic on `20 June 2026` + dusk road ride on `09 July 2026`), and
3. **Prior-art differentiation** (`17` patents analyzed across outer-visor curvature vs removable brow-mounted optical carrier).

Turning a **TRL-4 / TRL-5 functional prototype** into a **road-homologated safety accessory (TRL-7+)** requires four quantitative durability and safety campaigns during the 12-month provisional-to-complete window.

---

## 2. Four Quantitative Engineering Test Protocols (`2026–2027`)

| Protocol ID | Subsystem Under Test | Primary Failure Mode Addressed | Quantitative Pass Criterion | Applicable Reference Standard |
|---|---|---|---|---|
| **VAL-01** | Toric / Astigmatic Lens Carrier Seat | Road-vibration torsional twist $\Delta\theta$ inducing oblique cross-cylinder blur $F_{\text{err}} = 2\|C\|\sin\|\Delta\theta\|$ | $\|\Delta\theta\| \le \mathbf{2.0^\circ}$ across `15–120 Hz` swept-sine vibration ($\implies F_{\text{err}} \le 0.175\text{ D}$ at $\|C\| = 2.50\text{ D}$) | ISO 8980-1 / ANSI Z80.1 cylinder axis tolerance |
| **VAL-02** | Acetal (POM) Linear IPD Slide & Detents | Monsoon grit + sweat increasing sliding force or shifting `60–70 mm` IPD centration | Centration drift $\le \mathbf{\pm 0.65\text{ mm}}$ ($\Delta \le 0.33\,\Delta$ at $5.0\text{ D}$ per Prentice's Rule) after `2,500` cycles with ISO 12103-1 A2 fine dust | ISO 8980-1 prismatic imbalance; Prentice's Rule |
| **VAL-03** | Brow Anchor Interface (Mechanical / Acrylic VHB) | Thermal creep on parked tarmac (`+65°C`) or brittle shock in Himalayan cold (`-10°C`) | Zero peel delamination and `< 0.25 mm` optical-axis sag after `72 hr @ +65°C / 85% RH` + `24 hr @ -10°C` thermal shock (`10` cycles) | Automotive acrylic foam bond shear/peel soak |
| **VAL-04** | Full-Face Helmet Shell & Eyeport Envelope | Encroachment into EPS crush zone, chin-bar impact deflection envelope, or anti-fog airflow starvation | **Zero** modification to certified EPS liner; controlled breakaway release outside primary headform anvil impact zone; luminous transmittance $\tau_v \ge 80\%$ (clear) | **BIS IS 4151:2015** (India) & **UN ECE R22.06** |

---

### Protocol Details & Reproducible Bench Setups

#### VAL-01: Dynamic Torsional Vibration Rig (`±2.0°` Cylinder Stability)
- **Physics Basis**: As derived in [`notebooks/gullstrand_helmet_optics_walkthrough.ipynb`](../../notebooks/gullstrand_helmet_optics_walkthrough.ipynb), a rider with `-2.50 D` astigmatism experiences `0.175 D` of residual cross-cylinder blur at `2.0°` rotation, rising to `0.436 D` (unacceptable highway blur) at `5.0°`.
- **Bench Setup**: Mount a full-face BIS IS 4151 helmet on an electrodynamic shaker table excited with single-cylinder Indian commuter motorcycle handlebar/head-transmitted spectra (`15–120 Hz`, `1.5 g` RMS, `2 hours` per axis). Project a `650 nm` low-power collimated alignment cross through an etched reticle on the CR-39 carrier onto a millimeter grid `2.0 m` downstream to resolve `0.05°` angular drift continuously.

#### VAL-02: `1,000 km` Equivalent Dust, Perspiration & Detent Wear Rig
- **Physics Basis**: At `5.00 D` sphere power, every `1.0 mm` (`0.1 cm`) of horizontal decentration induces `0.50 Δ` of prism ($\Delta = c \cdot |F|$). Dual-eye counter-drift rapidly causes eye strain on night highways.
- **Bench Setup**: Actuate left and right IPD carriages across the `60–70 mm` span for `2,500` cycles while misting synthetic human sweat (`ISO 3160-2`, `pH 5.5` NaCl/lactic acid/urea) and `ISO 12103-1 A2` Arizona road dust. Measure breakaway detent force (`target: 4.5–8.0 N` — firm against potholes, effortless by gloved thumb) before and after cycling.

#### VAL-03: Indian Climatic Extremes Thermal-Humidity Soak (`-10°C` to `+65°C`)
- **Environmental Envelope**: A black helmet left on a motorcycle fuel tank in May in Maharashtra or Jammu easily reaches `+62°C` internal brow temperature, whereas winter rides in Tangmarg/Sanasar drop below `0°C`.
- **Bench Setup**: Apply a continuous `3.0×` gravity dead-load (`~1.2 N` static shear/cantilever moment on a `< 40 g` polycarbonate/CR-39 sub-assembly) inside an environmental chamber cycling `-10°C <-> +65°C` (`85% RH`), logging vertical optical pitch tilt ($\Delta\phi \le 0.5^\circ$).

#### VAL-04: BIS IS 4151 & UN ECE R22.06 Homologation Boundary Audit
- **Non-Negotiable Safety Rule**: **Never drill, carve, slot, or compress the expanded polystyrene (EPS) energy-absorbing liner of a motorcycle helmet.**
- **Verification Checklist**:
  1. Confirm the upper brow mount occupies strictly the non-EPS comfort-liner trim / upper eyeport bezel clearance zone above the `ECE R22.06` peripheral vision plane (`105°` left/right horizontal aperture, `7°` upward brow clearance).
  2. Verify sacrificial polymer snap release under excessive frontal chin-bar deflection so no rigid edge can contact the nasal bridge.
  3. Run misting / breath-box fogging comparisons confirming the `15–22 mm` air gap behind the outer visor maintains natural defogging convection across the `53 mm` prescription optic.

---

## 3. 12-Month Provisional-to-Complete Patent Milestone Timeline (`Future Student Guide`)

> *Educational reference for student teams filing Indian Provisional Specifications after university innovation programmes (not legal advice; always consult your institute IP cell and registered patent agent).*

| Window | Milestone | Action Items for All Co-Inventors |
|---|---|---|
| **Month 0 (`Sep 2026`)** | Provisional Filing (`Form 1`, `Form 2`) | Establish priority date (`202611112743`); freeze publication of raw claims, numbered drawings, and novel dimensional ratios. |
| **Months 1–4 (`Oct 2026 – Jan 2027`)** | Analytical & Optical Envelope Freeze | Finalize Gullstrand ABCD + non-paraxial off-axis ray aberration tables across `-8.00 D` to `+6.00 D` and cylinder powers up to `-3.50 D`. |
| **Months 5–8 (`Feb – May 2027`)** | Injection-Mold DFM & Bench Protocols (`VAL-01..04`) | Transition from 3D-printed PLA/SLA prototypes to machined Acetal (POM) / molded polycarbonate test coupons; log quantitative vibration, dust, and thermal creep data. |
| **Months 9–10 (`Jun – Jul 2027`)** | Empirical Examples & Embodiment Drafting | Supply quantitative bench results (`VAL-01..04`) and alternative mechanical embodiments to the authorized Patent Agent to strengthen independent and dependent claims. |
| **Months 11–12 (`Aug – 20 Sep 2027`)** | **Complete Specification Filing (`Section 9`)** | Review final claims & formal drawings with all co-inventors (`Gurneet Kaur`, `Kushal Singh`, `Soham Prabhakar Kadu`) and file Complete Specification prior to the 12-month statutory deadline. |

---

*Related Engineering Files*:
- [Systems Engineering Case Study](./integrated-optical-visor-engineering.md)
- [Gullstrand Optical Physics & Python Simulators](./optical-physics-and-simulators.md)
- [Executed Jupyter Optical Workbench (`notebooks/gullstrand_helmet_optics_walkthrough.ipynb`)](../../notebooks/gullstrand_helmet_optics_walkthrough.ipynb)
- [17-Patent & 7-Study Prior-Art Matrix](../reference/RESEARCH_AND_PRIOR_ART.md)
