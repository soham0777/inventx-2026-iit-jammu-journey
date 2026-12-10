# Handbook 04 — Rapid Prototyping, Math-Before-Mold & Hardware Playbook

> **`[Student Guidance]`**: Six weeks passes blindingly fast once machining, supplier shipping, and failed 3D prints eat days. Here is how to move fast without cutting sloppy corners.

---

## 1. Simulate Physics First (`1 Hour of Python Saves 5 Days of Printing`)

If your invention involves optics, springs, cantilevered snap-fits, heat transfer, or linkage kinematics:
- Write a **quick parametric script or NumPy/Matplotlib ray/force diagram (`like src/optical-simulators/`)** BEFORE firing overnight SLA prints.
- Parametrize your CAD (`Zoo KCL`, `Fusion User Parameters`) so changing thickness from `2.5 mm` to `3.2 mm` updates seamlessly when mentors flag flex under load.

---

## 2. Respect Fabrication Lead Times & Material Realities

| Process / Material | Reality in a 6-Week Residential Cohort | Practical Rule of Thumb |
|---|---|---|
| **FDM 3D Printing (`PLA/PETG/ABS`)** | Fastest local iteration (`2–6 h`), ideal for fitment bucks & brackets. | Never leave `PLA` field prototypes inside parked vehicles or sunny helmets (`>55 °C` warps cleanly fitted brackets overnight!). Step up to `PETG / ASA / POM`. |
| **Optical / SLA Resin (`Formlabs Clear`)** | Requires ordering specialized consumables if out of stock (`we queried Formlabs Clear v4.1 in Wk 2`), meticulous IPA wash, UV cure, sanding & optical clear-coat. | For optical lens testing (`glare, diopter clarity`), buy real ground optical/CR-39 lenses early rather than assuming fresh clear SLA prints stay optically crystal at night. |
| **Adhesives & Non-Invasive Mounts** | Drilling shells or critical host parts invites immediate safety rejection (`Week 4`). | Specify true structural bonding (`e.g. 3M VHB`, clean surface prep with IPA + 15 psi wet-out + patience for 24 h cure!) instead of weak hot-glue drops. |
| **Off-the-Shelf Hardware** | McMaster-equivalent delivery to Jammu takes days — local markets & existing broken consumer units hold treasure. | Buy standard calipers, gaskets, spring pins, or optical blanks Day 1–7 rather than waiting for Week 5 panic. |

---

## 3. Track Every Version With Clean Iteration Logs

Do not throw away cracked prototypes (`Gen 1`, `Gen 2`, `Gen 3`). Photograph each broken bracket against a ruler or grid mat, and log what failed (`date`, `change`, `test result`) in [`docs/templates/prototype-iteration-and-bom-log.md`](../templates/prototype-iteration-and-bom-log.md). Judges trust engineers who show three real failed springs before Version 4 held load far more than teams claiming Version 1 worked magically.

---

**Previous**: [Handbook 03 — Empathy & Design Thinking Guide](./03-design-thinking-lotus-and-empathy-guide.md) · **Next**: [Handbook 05 — Working With Mentors & Surviving Reviews](./05-working-with-mentors-and-weekly-reviews.md)
