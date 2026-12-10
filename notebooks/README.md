# Executable Optical Physics & Ray-Matrix Notebooks (`notebooks/`)

Pre-executed Jupyter notebooks with embedded publication-grade Matplotlib plots so every derivation, printed table, and ray-convergence figure renders **natively inside GitHub's browser viewer** with zero server setup.

| Notebook | Core Equations & Engineering Outputs | Status |
|---|---|---|
| [`gullstrand_helmet_optics_walkthrough.ipynb`](./gullstrand_helmet_optics_walkthrough.ipynb) | **1.** Forward vertex-distance power compensation $F_h = \frac{F_s}{1 + (d_h - d_s)F_s}$ (`12 mm -> 30 mm`)<br>**2.** Gullstrand $2\times 2$ ABCD paraxial ray-matrix tracing proving pinpoint foveal convergence vs uncompensated blur<br>**3.** Indian IPD (`60–70 mm`) Prentice's Rule ($\Delta = c\cdot\|F\| \le 0.33\,\Delta$), `53 mm / 110.4°` binocular FOV, and **`±2.0°` astigmatic torsional vibration budget** ($F_{\text{err}} = 2\|C\|\sin\|\Delta\theta\|$) | Pre-executed (`3` embedded figures + tabular outputs) |

## Re-Running Locally

```bash
pip install -r ../src/optical-simulators/requirements.txt jupyterlab
jupyter lab gullstrand_helmet_optics_walkthrough.ipynb
```

*Related simulation modules*: [`src/optical-simulators/`](../src/optical-simulators/) · *Live HTML5 Canvas Ray-Tracer*: [`case-study.html`](../docs/case-study.html)
