# Optical Physics & Open-Source Python Simulator Walkthrough

> All code documented below lives cleanly under [`src/optical-simulators/`](../../src/optical-simulators/README.md) (`MIT License`, authored by **Soham Prabhakar Kadu**).

---

## 1. Why Helmet Optics Break Naive Lens Copies

Opticians grind everyday spectacles assuming the back vertex of the lens rests roughly **$d_s = 12\text{ to }15\text{ mm}$** ahead of the rider's corneal apex. Inside a helmet viewport, however, suspending lenses clear of eyelashes, brow sweat pads, and nose guards forces a larger vertex distance $d_h$ (for example **$d_h = 30\text{ mm}$**, or up to $38\text{ mm}$ if coupled onto an outer visor).

Moving a corrective lens farther from the eye changes the **effective vergence** arriving at the cornea (`Week 4 Evaluator Objection at 16:54–24:40`).

### Exact Paraxial Vergence Derivation

1. Let $F_s$ (`Diopters = m⁻¹`) be the rider's nominal spectacle prescription measured at standard vertex distance $d_s$ (`meters`).
2. The vergence required **right at the cornea** ($d = 0$) is:

$$F_c = \frac{F_s}{1 - d_s F_s}$$

3. Placing a helmet lens at a new distance $d_h$ forward in front of the cornea means collimated light must refract with power $F_h$ so its focal plane coincides identically with $1/F_c$ at the cornea (`x = 0`):

$$f_h = f_c - d_h \implies \frac{1}{F_h} = \frac{1}{F_c} - d_h \quad \text{?}$$

Check the sign carefully! For a diverging **myopic** lens ($F_c < 0$), the virtual image (`far point`) sits in front of the eye at distance $|f_c| = -1/F_c$ ahead of the cornea (`left of x = 0`). Moving the corrective lens forward by $+d_h$ brings it **closer** to that far point! Therefore $|f_h| = |f_c| - d_h$, which makes $f_h$ *shorter* in negative magnitude ($F_h$ **more negative!**). Substituting signed algebra cleanly gives:

$$F_h = \frac{F_c}{1 + d_h F_c} = \frac{F_s}{1 + (d_h - d_s) F_s}$$

### Numerical Verification Table (`d_s = 12 mm` $\rightarrow$ `d_h = 30 mm`, $\Delta d = +18\text{ mm}$)

| Nominal Spectacle Rx $F_s$ (`D`) | Equivalent Corneal Power $F_c$ (`D`) | Compensated Helmet Lens $F_h$ (`D`) | Error If Uncompensated $\|F_h - F_s\|$ |
|---|---|---|---|
| **-1.00 D** | -0.99 D | **-1.02 D** | `0.02 D` *(negligible)* |
| **-2.00 D** | -1.95 D | **-2.07 D** | `0.07 D` *(inside ±0.25 D step)* |
| **-4.00 D** | -3.82 D | **-4.31 D** | `0.31 D` *(> 1 clinical step!)* |
| **-5.00 D** | -4.72 D | **-5.49 D** | `0.49 D` *(~2 clinical steps!)* |
| **-8.00 D** | -7.30 D | **-9.35 D** | **`1.35 D` *(severe blur!)*** |
| **+4.00 D** *(hyperopia)* | +4.20 D | **+3.73 D** | `0.27 D` *(hyperopes need less + power)* |

![Vertex Distance Shift Curves](../assets/charts/vertex-distance-power-shift.png)

> **Educational Code Note (`vertex_distance_calculator.py`)**: Our archived raw CLI prototype (`line 17`) wrote `denom = 1.0 - d_m * powers`, which actually transforms toward the cornea (`F_c`) rather than away (`F_h`). We preserved the original Week 5 file verbatim for historical authenticity and documented this sign fix right inside [`src/optical-simulators/README.md`](../../src/optical-simulators/README.md) so students verify physics signs first principles before cutting glass!

---

## 2. How the Gullstrand Paraxial ABCD Matrix Simulator Works

In `one_lens_simulator.py` and `two_lens_simulator.py`, every incoming light ray at height $y$ and angle $u$ propagates through a cascade of $2 \times 2$ paraxial matrices (`[y; u]` state vectors):

1. **Free-Space Translation (`d`, index `n`)**:
   $$\mathbf{T}(d, n) = \begin{bmatrix} 1 & d/n \\ 0 & 1 \end{bmatrix}$$
2. **Spherical Corneal Refraction (`R_c = 7.8 mm`, `n_1 = 1.0`, `n_2 = 1.376`)**:
   $$\mathbf{R} = \begin{bmatrix} 1 & 0 \\ -\frac{n_2 - n_1}{R \cdot n_2} & \frac{n_1}{n_2} \end{bmatrix}$$
3. **Gullstrand Ocular Baseline Constants Implemented**:
   - Normal emmetropic axial length: `24.0 mm` (`Myopia = 25.5 mm`, `Hyperopia = 22.5 mm`)
   - Crystalline lens position: `4.0 mm` behind anterior cornea (`20.0 D` nominal internal lens power)
   - Chromatic dispersion simulation: Red (`1.373` cornea), Green (`1.376`), Blue (`1.379`) refractive index steps (`Press [C]`)
   - Spherical aberration coefficient toggle (`Press [P]`)

![Paraxial Gullstrand Ray Trace](../assets/charts/optical-ray-fov-comparison.png)

## 3. Running & Reproducing All Plots Locally

```bash
git clone https://github.com/soham0777/inventx-2026-iit-jammu-journey.git
cd inventx-2026-iit-jammu-journey/src/optical-simulators
pip install -r requirements.txt

# Launch interactive desktop GUI sliders:
python one_lens_simulator.py

# Or regenerate clean static plots without opening a GUI:
python export_publication_plots.py
```
