# Helmet & Prescription Lens Optical Simulators

Interactive paraxial ray-tracing and vertex-distance compensation tools authored in Python during **InventX 2026 at IIT Jammu** (Weeks 4–5) to verify prescription power shift and lens-blank aperture sizing inside full-face helmets.

> **Attribution**: Original Python simulators authored by **Soham Prabhakar Kadu** (`Team 10`). Published under the MIT License for educational and student learning use.

## Files Included

| File | Original Archive Filename | Purpose |
|---|---|---|
| `helmet_optical_simulator_v1.py` | `helmet_optical_simulator.py` | Initial thin-lens + visor paraxial visual prototype |
| `helmet_optical_simulator_v2.py` | `1_helmet_optical_simulator.py` | Upgraded Gullstrand cornea/lens/retina ABCD ray-matrix model with vertex & aperture sliders |
| `one_lens_simulator.py` | `One Lens Simulator.py` | High-resolution Gullstrand eye with corneal equivalent power HUD (`Fc = F / (1 - xF)`) and aberration toggles |
| `two_lens_simulator.py` | `Two Lens Simulator.py` | Dual-lens & progressive `add_power` paraxial ray simulator |
| `vertex_distance_calculator.py` | `Vertex Distance Calculator.py` | CLI compensation table generator (`10–100 mm`) |

## Quick Start

```bash
pip install -r requirements.txt
python one_lens_simulator.py
```

### Interactive Hotkeys (`one_lens_simulator.py` / `two_lens_simulator.py`)
- `1`, `2`, `3`: Switch eye condition (`Normal 24.0 mm`, `Myopia 25.5 mm`, `Hyperopia 22.5 mm`)
- `C`: Toggle chromatic dispersion rays (Red / Green / Blue refractive indices)
- `P`: Toggle spherical aberration term
- `Q`: Close plot window

## Important Optical Sign-Convention Note (Learning Verification)

During iterative prototyping in Week 5, `one_lens_simulator.py` modeled corneal-plane equivalence using:

$$F_c = \frac{F_s}{1 - d_s F_s}$$

where moving *closer* from spectacle vertex distance $d_s$ to the cornea (`0 mm`) reduces required negative magnitude (e.g., `-5.00 D` at `15 mm` $\rightarrow$ `-4.65 D` at the cornea).

When computing the **compensated lens power $F_h$ at a larger helmet vertex distance $d_h > d_s$** ($\Delta d = d_h - d_s > 0$, moving *farther* away from the eye), maintaining the exact same corneal vergence requires dividing by `+` instead of `-`:

$$F_h = \frac{F_c}{1 + d_h F_c} = \frac{F_s}{1 + \Delta d \cdot F_s}$$

For a `-5.00 D` myope moving from `12 mm` spectacles to a `30 mm` helmet insert ($\Delta d = +0.018\text{ m}$), the compensated power required in the helmet frame increases in negative magnitude to **`-5.49 D`** ($\approx 0.5\text{ D}$ stronger). Note that in the raw archived CLI prototype `vertex_distance_calculator.py` (line 17), `denom = 1.0 - d_m * powers` used a subtraction sign suited to moving toward the eye; future students reusing that CLI table should flip `1.0 + d_m * powers` when compensating away from the eye (`insert_vd > spectacle_vd`). Retaining both the original prototype file and this explicit engineering correction note reflects the real iterative debugging process behind the case study.
