# Technical Systems & Optical Engineering Case Study (`docs/case-study/`)

Engineering monographs documenting the problem formulation, three-generation mechanical evolution, Gullstrand ABCD paraxial ray-tracing physics, and post-provisional hardware homologation protocols for Team 10's *Integrated Optical Visor*.

| Monograph | Technical Focus | Key Artifacts & Equations |
|---|---|---|
| [`integrated-optical-visor-engineering.md`](./integrated-optical-visor-engineering.md) | Systems Architecture, Design Alternatives & Hardware Evolution | Gen-1 $\to$ Gen-2 $\to$ Gen-3 trade-off matrix, material selection (`CR-39` vs `SLA Clear` vs `PC`), clear attribution across co-inventors (`Gurneet Kaur`, `Kushal Singh`, `Soham Prabhakar Kadu`). |
| [`optical-physics-and-simulators.md`](./optical-physics-and-simulators.md) | Gullstrand Paraxial Optics, Prentice's Rule & Python Workbench | Forward vertex compensation $F_h = \frac{F_s}{1 + (d_h - d_s)F_s}$, ABCD ray matrices, `53 mm / 110.4°` FOV derivation, guide to [`src/optical-simulators/`](../../src/optical-simulators/). |
| [`2027-complete-patent-validation-roadmap.md`](./2027-complete-patent-validation-roadmap.md) | Post-Finale Hardware Homologation & 12-Month Patent Roadmap (`2026–2027`) | 4 bench protocols (`VAL-01` `±2.0°` cylinder vibration, `VAL-02` Acetal dust/sweat wear, `VAL-03` `-10°C..+65°C` thermal creep, `VAL-04` `BIS IS 4151 / ECE R22.06` boundary audit). |

*Explore interactively with the Live HTML5 Canvas Gullstrand Ray-Tracer & 3D CAD Turntable*: [`case-study.html`](https://soham0777.github.io/inventx-2026-iit-jammu-journey/case-study.html)
