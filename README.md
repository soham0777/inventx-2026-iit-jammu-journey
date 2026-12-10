# InventX 2026 · IIT Jammu

### Six weeks, three teammates, one problem: wearing glasses inside a motorcycle helmet.

![Team 10's six weeks as a signal trace: selected 8 May, first prints 30 May, clinic trial frame 20 June, a Grade F at the Week 4 jury, optics in Python, road tests 9 July, finale 10 July, patent filed 20 September](./docs/assets/diagrams/journey-trace-banner.svg)

[![Tests](https://github.com/soham0777/inventx-2026-iit-jammu-journey/actions/workflows/ci-verify.yml/badge.svg)](https://github.com/soham0777/inventx-2026-iit-jammu-journey/actions/workflows/ci-verify.yml)
[![Website](https://img.shields.io/badge/read_it-as_a_website-0a0f1a?logo=githubpages&logoColor=22d3ee)](https://soham0777.github.io/inventx-2026-iit-jammu-journey/)
[![Ray tracer](https://img.shields.io/badge/try-the_ray_tracer-0a0f1a?logo=html5&logoColor=fbbf24)](https://soham0777.github.io/inventx-2026-iit-jammu-journey/case-study.html)
[![Code: MIT](https://img.shields.io/badge/code-MIT-1d4ed8)](./LICENSE)
[![Docs: CC BY 4.0](https://img.shields.io/badge/docs_%26_data-CC_BY_4.0-b45309)](./ATTRIBUTION_AND_PERMISSIONS.md)

In summer 2026 I spent six weeks at IIT Jammu in **InventX**, a residential invention programme run by
Maker Bhavan Foundation. Our team, **Team 10**, picked a problem most riders with glasses know too well:
the helmet presses the frames, the visor fogs, and the road goes blurry. We built three generations of a
fix, got a **Grade F** from the jury in Week 4, rebuilt the optics from first principles, and filed
**Indian provisional patent 202611112743** in September.

This repo is the honest record of those six weeks: the story, the data, the code, and a guide for whoever
goes next.

> An independent student write-up. Not an official publication of IIT Jammu or Maker Bhavan Foundation;
> for programme dates and rules, see [makerbhavanfoundation.org/programs/inventx](https://makerbhavanfoundation.org/programs/inventx/).

---

## The team

| | Home institution | What they drove |
|---|---|---|
| **Gurneet Kaur** | GNA University, Punjab | Led the rider survey (114 responses), industrial design and the visual story; co-presented the finale |
| **Kushal Singh** | Delhi Technological University | Mechanical CAD, the pitch script, the live helmet-and-glasses fit demo; co-presented the finale |
| **Soham Kadu** (me) | Sanjivani University, Maharashtra | The Python optics simulators, prior-art review, the eye-clinic trial-frame check and the road tests; led the finale demo |

All three of us are co-inventors on application **202611112743**.

---

## The story in five moments

**1. The question (Week 1–2).** We asked 114 riders about their helmets. **66.7%** said poor vision had
made them feel unsafe on the road, and **80.7%** of all respondents reported at least one problem with
glasses under a helmet.

| What riders told us | How heavy the burden is |
|---|---|
| ![Rider survey: main problems with glasses under a helmet](./docs/assets/charts/survey-rider-challenges.png) | ![How many problems each rider reported at once, and the Week 4 jury grades](./docs/assets/charts/survey-burden-and-week4-rubric.png) |

**2. The first idea (Week 1–3).** A prescription insert pinned to the visor's Pinlock pins. It looked neat
on paper.

**3. The jury (Week 4).** It did not survive 26 minutes of questions. The insert flipped away whenever the
visor opened, pin spacing differs by brand (180–240 mm), drilling a helmet is a safety no-go, and moving
the lens farther from the eye shifts its power. That last point earned a **Grade F**. One judge's advice
stuck with us: *"do not change the distance."* The whole review, question by question, is in
[chapter 5](./docs/chapters/05-week4-critique-and-the-engineering-pivot.md).

**4. The rebuild (Week 4–6).** We moved the lens to a fixed viewport inside the helmet, held with 3M VHB
tape instead of holes, with an acetal slider for 60–70 mm eye spacing. I wrote ray-matrix models of the
eye in Python to size it: a **53 mm lens at 30 mm from the eye keeps about 110° of horizontal view**.
We checked prescriptions with a trial frame at a Jammu eye clinic (20 Jun) and rode the prototype at
dusk on campus (9 Jul).

| Light through the eye, lens at two distances | How eye spacing turns into unwanted prism |
|---|---|
| ![Ray trace and field of view](./docs/assets/charts/optical-ray-fov-comparison.png) | ![Eye spacing and Prentice's rule](./docs/assets/charts/ipd-prentice-prism-tolerance.png) |

**5. The finale (10 Jul) and after.** We demoed live. We did not win one of the three cash prizes, and
[chapter 8](./docs/chapters/08-finale-patents-and-reflections.md) says so plainly. All three of us signed the
patent form that evening, and the provisional application was filed on **20 Sep 2026**.

![Three generations of the prototype, from the rejected visor insert to the final viewport](./docs/assets/diagrams/three-generation-prototype-genealogy.svg)

---

## From the six weeks

| The Tinkerers' Lab back home | Trial frame at the eye clinic, 20 Jun | Sanasar, 13 Jun | Devi Pind trek, 27 Jun |
|---|---|---|---|
| ![Soham at the Sanjivani Tinkerers' Lab](./docs/assets/photos/soham-tinkerers-lab.jpg) | ![An ophthalmic trial frame used to check prescriptions](./docs/assets/photos/ophthalmology-trial-frame.jpg) | ![Sanasar meadow](./docs/assets/photos/sanasar-misty-meadow-arms-wide.jpg) | ![Devi Pind trek](./docs/assets/photos/devi-pind-trek-portrait.jpg) |

---

## What's inside

| If you want… | Go to |
|---|---|
| The whole story, in eight chapters | [website](https://soham0777.github.io/inventx-2026-iit-jammu-journey/documentary.html) · [Markdown](./docs/chapters/) |
| To play with the optics | [ray tracer and 3D models in the browser](https://soham0777.github.io/inventx-2026-iit-jammu-journey/case-study.html) · [Jupyter notebook](./notebooks/gullstrand_helmet_optics_walkthrough.ipynb) · [Python simulators](./src/optical-simulators/) |
| The design-thinking work | [empathy map, 9×9 lotus grid, Week 4 review](https://soham0777.github.io/inventx-2026-iit-jammu-journey/design-thinking.html) |
| To go to InventX yourself | [field guide for the next cohort](https://soham0777.github.io/inventx-2026-iit-jammu-journey/handbook.html) · [six copy-paste templates](./docs/templates/) · [honest FAQ](./docs/handbook/07-faq.md) |
| The engineering case study | [system and three generations](./docs/case-study/integrated-optical-visor-engineering.md) · [optics and simulators](./docs/case-study/optical-physics-and-simulators.md) · [what testing is still needed](./docs/case-study/2027-complete-patent-validation-roadmap.md) |
| The raw numbers | [survey summary](./data/survey_summary.json) · [Week 4 review](./data/week4_evaluation_autopsy.json) · [17 prior-art patents and 7 papers we read](./data/prior_art_patents.json) |
| Dates and sources | [timeline](./docs/reference/CHRONOLOGICAL_TIMELINE.md) · [prior art](./docs/reference/RESEARCH_AND_PRIOR_ART.md) · [what was kept private, and why](./docs/reference/SOURCE_TO_PUBLIC_MAPPING.md) |

## Run it

```bash
git clone https://github.com/soham0777/inventx-2026-iit-jammu-journey.git
cd inventx-2026-iit-jammu-journey

# the 10 optics tests (vergence, Prentice's rule, cylinder)
python -m unittest discover -s src/optical-simulators/tests -p "test_*.py" -v

# how much a prescription shifts when the lens moves from 12 mm to 30 mm
python src/optical-simulators/vertex_distance_calculator.py --vd 30 --spec-vd 12

# the interactive ray simulator (needs numpy and matplotlib)
pip install -r src/optical-simulators/requirements.txt
python src/optical-simulators/one_lens_simulator.py

# the website, offline
python -m http.server --directory docs 8080
```

## What stays private

The patent application is unpublished, so its claims, numbered figures and CAD files are not here. Neither
are photos of people who didn't agree to be shown, number plates, vendor quotes, logos or private
messages. [`SOURCE_TO_PUBLIC_MAPPING.md`](./docs/reference/SOURCE_TO_PUBLIC_MAPPING.md) lists what was
left out.

## Licence

Code (`src/`, `docs/scripts/`, `docs/styles/`): [MIT](./LICENSE). Writing, data, notebooks, diagrams and
templates (`docs/`, `data/`, `notebooks/`): CC BY 4.0, credit *Soham Kadu, Team 10, InventX 2026*.
Details in [`ATTRIBUTION_AND_PERMISSIONS.md`](./ATTRIBUTION_AND_PERMISSIONS.md) and
[`CONTRIBUTING.md`](./CONTRIBUTING.md).
