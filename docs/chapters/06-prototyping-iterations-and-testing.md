# Chapter 6 — Three-Generation Hardware Genealogy, Python Optical Simulators & Road Tests (`29 Jun – 9 Jul 2026`)

> **Provenance & IP Boundary**: All simulation equations, unit-tested Python modules (`src/optical-simulators/`), parametric Zoo KCL cantilever study (`src/cad-cantilever-concept/`), 2D blank geometry, and road-test timestamps are directly verified. Numbered patent drawing callouts and Fusion 360 (`.f3d`/`.f3z`) assemblies covered by co-owned unpublished Provisional Patent **`202611112743`** remain intentionally excluded.

![Three-Generation Prototype Genealogy](../assets/diagrams/three-generation-prototype-genealogy.svg)

---

## 1. Virtual Optical Lab (`Weeks 4–5`): Gullstrand ABCD Matrices & Prentice's Rule

Rather than cutting lenses blindly after Week 4's `Grade F` vertex-distance reckoning, I built five progressive Python optical simulators (`helmet_optical_simulator_v1.py` → `v2.py` → `one_lens_simulator.py` → `two_lens_simulator.py` → `vertex_distance_calculator.py`, now backed by automated unit tests in `src/optical-simulators/tests/test_optics_physics.py`):

![Gullstrand Paraxial Ray-Transfer Simulation](../assets/charts/optical-ray-fov-comparison.png)

### Three Governing Optical Constraints Verified

1. **Vertex Distance Power Compensation (`12–15 mm → 30 mm`)**:
   $$F_c = \frac{F_s}{1 - d_s F_s}, \qquad F_h = \frac{F_s}{1 + (d_h - d_s) F_s}$$
   For a `-5.00 D` rider ($d_s = 12\text{ mm}$), suspending optics at $d_h = 30\text{ mm}$ requires **`-5.49 D`** (`~2` clinical `0.25 D` steps stronger) to deliver identical retinal focus (`-4.72 D` corneal vergence).
2. **Circular Blank Sizing & Perimetry (`53 mm` Blank → `110.4°` Horizontal FOV)**:
   ![2D Parametric Lens Blank CAD Sketch](../assets/photos/cad-2d-aperture-sketch.jpg)
   *Archived 2D parametric CAD sketch (`44.712 mm` top chord, `52.307 mm` vertical height, `39.20 mm` radius) pairing `53 mm` circular lens blanks with `~110.4°` horizontal angular coverage — clearing the `ECE 22.05` (`105°`) and `US7798635` (`40%` area) benchmarks without peripheral tunnel vision.*
3. **Anthropometric IPD (`60–70 mm`) & Prentice's Rule Prismatic Alignment ($\Delta = c \cdot |F|$)**:
   ![IPD Anthropometry and Prentice's Rule](../assets/charts/ipd-prentice-prism-tolerance.png)
   *Because adult Indian regional IPD means span `60.5 mm` to `65.0 mm` (`60–70 mm` 90% adult range), even a `2 mm` decentration on `-4.00 D` induces `0.8 prism diopters` (`> 0.5 Δ` comfort limit), proving mathematically why low-friction **Acetal (`POM`)** lateral IPD rails were mandatory.*

---

## 2. Materials Engineering, Non-Invasive Bonding & Polymer Prototypes

Together, **Gurneet Kaur**, **Kushal Singh**, and **Soham Kadu** translated those constraints into physical subsystems:

- **Non-Invasive Structural Bonding (`Zero Shell Holes`)**: Specified **3M™ VHB™ 4910 / 4939** acrylic foam tape (`supports 1.5 kg on 0.5 in² for 10,000 minutes` static shear test; `~15 psi` wet-out pressure; `24–72 h` bond build after IPA degreasing) so helmet impact certification remains uncompromised.
- **Polymer & Elastomer Stack**:
  - **Optical Chassis Target**: Hard-coated **Lexan™ HP92AF** anti-fog polycarbonate (`explored alongside Formlabs Form 3BL Clear v4.1 SLA resin` and rigid/flexible **`TPU` `.stl` test prints** `1_Model.stl [211.0 mm]`, `3_Model_tpu.stl [230.9 mm]`).
  - **Refractive Lenses**: Shatter-resistant **Optical-Grade Polycarbonate / CR-39** ground `53 mm` blanks (eliminating raw 3D-printed layer scatter against oncoming night high beams).
  - **IPD Linear Mechanism**: Self-lubricating, wear-resistant **Acetal (`POM`)** sliding tracks.
  - **Vibration & Thickness Damper**: Compliant **Transparent Silicone Rubber** grooved gaskets absorbing pothole shock across thin and thick diopter edges.
  - **Parametric Code CAD**: `56 × 44 × 14 mm` dual-cantilever snap-fit locking study written in **Zoo KCL v2.0** (`src/cad-cantilever-concept/dual_cantilever_bracket.kcl`) alongside 5-part assemblies in **Autodesk Fusion 360**.

---

## 3. Studio Bench & Dusk Motorcycle Field Validation (`07 – 09 July 2026`)

- **07 July 2026 (`Green-Cloth Studio Shoot`)**: Assembled the full-face black SMK helmet prototype with 3D-printed viewport latches and optical carrier across `10` studio validation stills (`[Archive Evidence]`).
- **08–09 July 2026 (`Slide Deck Expansion 18 → 23 → 25 Slides`)**: Integrated WHO global vision metrics, Mangalore community medicine benchmarks, vertex compensation charts, and contact-lens environmental failure modes (wind desiccation, UV, dust).
- **09 July 2026 (`19:13–19:21 IST` — Ten Twilight Road-Test Runs)**: Outside **गोमती (`GOMTI`)** academic block at IIT Jammu, co-inventor **Kushal Singh** rode ten consecutive 1080p motorcycle bump-stability runs at dusk while we documented first-person viewport sightlines, headlight glare clarity, and visor-open airflow independence hours before Grand Finale booths opened (full video suite on [`../videos.html`](../videos.html)):

| First-Person Rider POV (`53 mm` Dual Apertures) | Dusk Campus Road Trial (`09 Jul 2026`, Plate Pixelated) |
|---|---|
| ![First-Person Rider POV](../assets/gifs/pov-through-visor.gif) | ![Kushal Singh Dusk Field Trial](../assets/gifs/kushal-field-test.gif) |

---

**Previous**: [Chapter 5 — Week 4 Jury Autopsy](./05-week4-critique-and-the-engineering-pivot.md) · **Next Chapter**: [Chapter 7 — Socratic Mentors & Himalayan Breathers](./07-mentors-evaluations-and-campus-life.md)
