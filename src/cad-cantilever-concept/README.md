# Parametric Cantilever Snap-Fit Bracket Study (Zoo KCL)

> **Scope & IP Notice**: This KCL script (`dual_cantilever_bracket.kcl`, archived from local CAD exploration as `main.kcl`) is a **generic `56 × 44 × 14 mm` dual cantilever snap-fit locking bracket** created to learn code-driven parametric CAD alongside visual assembly modeling. It does **not** expose any co-owned or proprietary structural geometry from Indian Provisional Patent Application `202611112743`.

## Why Parametric Code CAD Matters in Six-Week Sprints

At InventX, late-stage evaluator critiques (`Week 4`) often force rapid dimensional changes (`±1–2 mm` beam length, relief gaps, or snap hook retention angles). Modeling generic mechanical concepts in parametric code (`Zoo Modeling App / KCL`) lets student teams track dimensional diffs cleanly in Git alongside Fusion 360 assemblies.

## Key Geometric Parameters (`dual_cantilever_bracket.kcl`)
- `overallWidth = 56mm`, `overallHeight = 44mm`, `partDepth = 14mm`
- Cantilever arm geometry: `beamLength = 24.5mm`, `beamThickness = 3.0mm`, `hookProjection = 2.0mm`
- Stress-relief root fillets: `rootFilletRadius = 1.0mm` at both inner and outer cantilever roots

Designed to open cleanly in [Zoo Modeling App](https://zoo.dev/) (`KCL v2.0` syntax).
