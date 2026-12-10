# Chapter 6 — Engineering, Python Optical Simulators, CAD & Road Tests (`29 Jun – 9 Jul 2026`)

> **Provenance & IP Boundary**: All simulation equations, open-source Python code (`src/optical-simulators/`), generic Zoo KCL cantilever study (`src/cad-cantilever-concept/`), and field-test dates are directly verified. Exact mechanical interlocking geometry, specific tolerances, and Fusion 360 (`.f3d`/`.f3z`) assemblies covered by co-owned unpublished Provisional Patent **`202611112743`** remain intentionally excluded (`docs/reference/SOURCE_TO_PUBLIC_MAPPING.md`).

---

## 1. Building Virtual Optical Lab Tools (`Weeks 4–5`)

Waiting weeks for custom polycarbonate prescription castings would have blown past Finale Day. Instead, I opened Python, `NumPy`, and `Matplotlib` and wrote progressive versions of a **Helmet Optical Ray-Transfer & Vertex Distance Simulator** (`helmet_optical_simulator_v1.py` $\rightarrow$ `v2.py` $\rightarrow$ `one_lens_simulator.py` $\rightarrow$ `two_lens_simulator.py`).

![Gullstrand Paraxial Ray-Transfer Simulation](../assets/charts/optical-ray-fov-comparison.png)
*Paraxial ray-transfer diagram reproduced directly from our verified `one_lens_simulator.py` model parameters: showing outer motorcycle visor (~40 mm), helmet Rx lens plane (`d_h = 30 mm`, `53 mm` blank), cornea (`R = 7.8 mm, n = 1.376`), and myopic retina (`25.5 mm`).*

### What the Math Actually Solved

When standard spectacles sit at $d_s = 12\text{ to }15\text{ mm}$ from the cornea, the equivalent vergence power delivered at the corneal plane is:

$$F_c = \frac{F_s}{1 - d_s F_s}$$

Inside a helmet, clearances above the nasal bridge and eyebrow push an internal optical mount farther out (e.g., $d_h = 30\text{ mm}$). Holding optical clarity equal at the cornea requires compensating the lens power $F_h$:

$$F_h = \frac{F_c}{1 + d_h F_c} = \frac{F_s}{1 + \Delta d \cdot F_s}, \quad \Delta d = d_h - d_s$$

![Vertex Distance Optical Shift Curves](../assets/charts/vertex-distance-power-shift.png)
*Plotted across myopic powers `-1.0 D` to `-10.0 D`: for mild prescriptions (`-2.0 D`), moving +18 mm forward changes effective power by ~0.07 D (inside typical ±0.25 D clinical tolerance), whereas at `-6.0 D` to `-10.0 D` the error balloons past `0.7 D – 2.2 D` if uncompensated.*

Using these simulations and aperture ray geometry (`Simulation Output for Word.docx` `[Archive Evidence]`):
- **Lens Blank Diameter**: **`53 mm`** circular optical blank avoids peripheral frame clipping while maintaining **`~110.4°` horizontal field of view (`FOV`)** at **`30 mm` vertex distance**.
- **Mechanical Sizing Check**: Verified horizontal bridge & lens aperture clearance inside standard full-face shell viewports (`horizontal top width ~44.7 mm`, `vertical height ~52.3 mm` sketch geometry).

---

## 2. Multidisciplinary Mechanical & Material Engineering (`Team 10 Collaboration`)

While optical modeling anchored prescription accuracy, **Kushal Singh**, **Gurneet Kaur**, and I iterated across hardware materials, fabrication methods, and fitment:

- **3D Printing & Transparent Optical Tests**: Evaluated **Formlabs Form 3BL Clear Resin (`v4.1`)** vs fused-deposition (`FDM`) structural brackets paired with real ophthalmic optical lenses (optical lens substrate studies: polycarbonate **Lexan HP92AF** anti-fog compatibility vs commercial prescription cutouts).
- **Low-Friction Linear Adjustment**: Specified **Acetal (`POM`)** sliding mechanics for **Interpupillary Distance (`IPD`)** centering paired with flexible silicone gaskets for breath deflection and comfortable sealing.
- **Parametric Code CAD Experiment (`src/cad-cantilever-concept/`)**: Explored parametric snap-fit locking geometries in **Zoo KCL** (`56 × 44 × 14 mm` generic dual cantilever bracket with `1.0 mm` root fillets) alongside multi-part assemblies in **Autodesk Fusion 360**.

---

## 3. From Studio Bench to Asphalt (`7 – 9 July 2026`)

Prototypes look convincing under lab LEDs; motorcycles expose vibration, glare, breath mist, and peripheral blind spots within thirty seconds:

- **Tuesday, 7 July (`Studio Bench Portraits & Prototype Stills`)**: Assembled black full-face SMK test helmet fitted with 3D-printed mounting carrier and optical lenses (`[Archive Evidence]`).
- **Thursday Evening, 9 July (`19:13–19:21 IST` — Twilight Field Tests)**: Outside **गोमती (`GOMTI`)** academic building at IIT Jammu (`[Archive Evidence]`), we recorded **ten consecutive riding and mount inspection videos** on an actual motorcycle at dusk — checking twilight headlight scatter, vibration stability under helmeted riding, and off-bike fit alongside Kushal and Gurneet — just hours before Finale slides locked (`25 slides`, including live riding GIF evidence).

*(Consistent with our strict privacy & safety guidelines, raw `.MOV` road videos carrying vehicle plates, third-party faces, and unpublished patent assemblies remain stored strictly inside the user's private offline vault.)*

---

**Previous**: [Chapter 5 — Week 4 Evaluation Crisis](./05-week4-critique-and-the-engineering-pivot.md) · **Next Chapter**: [Chapter 7 — Socratic Mentors, Weekly Reviews & Campus Life](./07-mentors-evaluations-and-campus-life.md)
