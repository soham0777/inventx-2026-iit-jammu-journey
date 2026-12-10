# Open Anonymized Engineering Datasets (`data/`)

Zero-PII structured JSON datasets distilled from Team 10's **`1,604`-file (`100%` SHA-256 verified) InventX 2026 private documentary vault**. Every dataset has been audited to exclude personal phone numbers, email addresses, respondent names, commercial vendor quotations, and unpublished patent claims.

| Dataset File | Records / Sample | Primary Provenance | Used By |
|---|---|---|---|
| [`survey_summary.json`](./survey_summary.json) | `N = 114` Indian two-wheeler riders (`88` wearing spectacles / vision correction) | *Rider Safety & Helmet Comfort Survey* initiated by **Gurneet Kaur** (*Team 10, June 2026*); full frequency distributions + multi-symptom burden cross-tabulations (`66.7%` unsafe compromises, `73.9%` severe temple pain, `80.7%` fogging) | [`export_publication_plots.py`](../src/optical-simulators/export_publication_plots.py), [`design-thinking.html`](../docs/design-thinking.html) |
| [`week4_evaluation_autopsy.json`](./week4_evaluation_autopsy.json) | `10` timestamped Jury Q&A evaluations (`04:09` to `26:03`, Grades `F` to `B+`) | Week 4 Mid-Program Technical Review transcript & rubric (`week_4_video.docx`, `24 June 2026`) | [`export_publication_plots.py`](../src/optical-simulators/export_publication_plots.py), [`interactive-labs.js`](../docs/scripts/interactive-labs.js), [Chapter 5](../docs/chapters/05-week4-critique-and-the-engineering-pivot.md) |
| [`prior_art_patents.json`](./prior_art_patents.json) | `17` international patents + `7` peer-reviewed clinical/CFD papers + `Pinlock` `180–240 mm` benchmark | Prior-art dossiers (`7_patents.docx`, `HELMET MOUNTED PRESCRIPTION LENS.docx`, `Pinlock.docx`) compiled during Weeks 2–4 | [`interactive-labs.js`](../docs/scripts/interactive-labs.js), [`RESEARCH_AND_PRIOR_ART.md`](../docs/reference/RESEARCH_AND_PRIOR_ART.md) |
| [`archive_telemetry.json`](./archive_telemetry.json) | `17,462` crawled Drive records (`1.34 TB`) $\to$ `1,604` curated vault files + `.stl` triangle telemetry & slide evolution (`7 -> 25` slides) | Master archive index (`FILE_INVENTORY.csv`, `INTEGRITY_CHECKSUMS.txt`) | [`export_publication_plots.py`](../src/optical-simulators/export_publication_plots.py), [`index.html`](../docs/index.html) |

## License & Citation

Published under **Creative Commons Attribution 4.0 International (`CC BY 4.0`)**. When citing these anonymized figures in student reports or academic coursework, credit:
> *Team 10 (Gurneet Kaur, Kushal Singh, Soham Prabhakar Kadu), InventX 2026 — IIT Jammu Open Engineering Documentary Repository (2026).*
