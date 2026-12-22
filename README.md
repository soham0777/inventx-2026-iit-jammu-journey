# InventX 2026 · IIT Jammu

### Six weeks, three teammates, one problem: wearing glasses inside a motorcycle helmet.

![Team 10's six weeks as a signal trace: selected 8 May, first prints 30 May, clinic trial frame 20 June, a Grade F at the Week 4 jury, optics in Python, road tests 9 July, finale 10 July, patent filed 20 September](./docs/assets/diagrams/journey-trace-banner.svg)

[![Tests](https://github.com/soham0777/inventx-2026-iit-jammu-journey/actions/workflows/ci-verify.yml/badge.svg)](https://github.com/soham0777/inventx-2026-iit-jammu-journey/actions/workflows/ci-verify.yml)
[![Website](https://img.shields.io/badge/read_it-as_a_website-0a0f1a?logo=githubpages&logoColor=22d3ee)](https://soham0777.github.io/inventx-2026-iit-jammu-journey/)
[![Videos & Storyboards](https://img.shields.io/badge/watch-11_videos_%26_storyboards-0a0f1a?logo=youtube&logoColor=f87171)](https://soham0777.github.io/inventx-2026-iit-jammu-journey/videos.html)
[![Ray tracer](https://img.shields.io/badge/try-the_ray_tracer_%26_3D_CAD-0a0f1a?logo=html5&logoColor=fbbf24)](https://soham0777.github.io/inventx-2026-iit-jammu-journey/case-study.html)
[![Jupyter](https://img.shields.io/badge/notebook-executed_optics-0f766e)](./notebooks/gullstrand_helmet_optics_walkthrough.ipynb)
[![Code: MIT](https://img.shields.io/badge/code-MIT-1d4ed8)](./LICENSE)
[![Docs: CC BY 4.0](https://img.shields.io/badge/docs_%26_data-CC_BY_4.0-b45309)](./ATTRIBUTION_AND_PERMISSIONS.md)

In summer 2026 I spent six weeks at IIT Jammu in **InventX**, a residential invention programme run by Maker Bhavan Foundation. Our team, **Team 10**, picked a problem most riders with glasses know too well: the helmet presses the frames, the visor fogs, and the road goes blurry. We built three generations of a fix, got a **Grade F** from the jury in Week 4, rebuilt the optics from first principles, and filed **Indian provisional patent 202611112743** in September.

This repo is the honest record of those six weeks: the story, the videos, the storyboards, the data, the code, and a field guide for whoever goes next.

> An independent student write-up. Not an official publication of IIT Jammu or Maker Bhavan Foundation; for programme dates and rules, see [makerbhavanfoundation.org/programs/inventx](https://makerbhavanfoundation.org/programs/inventx/).

---

## See it in motion

| Rider's-eye POV (`53 mm` lenses, `110.4°` view) | Modular optical carrier render *(Team 10)* | Finale-eve dusk campus test *(`09 Jul`, plate blurred)* |
|---|---|---|
| ![First-person rider POV through the dual 53 mm prescription lenses on IIT Jammu campus road](./docs/assets/gifs/pov-through-visor.gif) | ![Consented Finale motion render of Team 10 modular optical carrier](./docs/assets/gifs/cad-carrier-render.gif) | ![Kushal Singh testing the retrofitted SMK helmet on IIT Jammu campus road](./docs/assets/gifs/kushal-field-test.gif) |
| *Suspended inside the viewport — clear lane sightlines with zero frame arms touching the ears.* | *Circular CR-39 blanks seated on an acetal (`60–70 mm`) eye-spacing bridge.* | *Ridden by teammate **Kushal Singh** outside Gomti block (`19:13–19:21 IST`).* |

**[Watch all 11 self-hosted videos — 5 prototype & road trials, 5 Day-2 *"Unnecessary Inventions"* skits with audio, and Sanasar mist — plus official Instagram/YouTube reels →](https://soham0777.github.io/inventx-2026-iit-jammu-journey/videos.html)**

---

## The team

| | Home institution | What they drove |
|---|---|---|
| **Gurneet Kaur** | GNA University, Punjab | Led the rider survey (114 responses), industrial design and the visual story; co-presented the finale |
| **[Kushal Singh](https://github.com/KushallSinghh)** | Delhi Technological University | Mechanical CAD, the pitch script, the helmet-and-glasses fit demo and the `09 Jul` dusk KTM test runs; co-presented the finale |
| **Soham Kadu** (me) | Sanjivani University, Maharashtra | The Python optics simulators, prior-art review (`17` patents & `7` papers read), the eye-clinic trial-frame check, filming the road tests, and leading the finale booth demo |

All three of us are equal co-inventors on application **202611112743**.

---

## The story in five moments (and two storyboards)

![Six-act documentary storyboard from the 2025 rejection to Indian Provisional Patent 202611112743](./docs/assets/diagrams/six-act-documentary-storyboard.svg)

**1. The question (Week 1–2).** Before touching CAD, our cohort broke the ice on `01 Jun` by building funny 48-hour *"Unnecessary Inventions"* (`NECKFLIX`, `LEAN LOOP`, `Med Punch`, and a plate-rim phone clip), then turned serious: we asked **114 riders** about wearing glasses inside helmets. **66.7%** said poor vision had made them feel unsafe on the road, and **80.7%** reported friction between their frames and helmet padding.

| What riders told us (`N = 114`) | Compound symptom burden & Week 4 jury grades |
|---|---|
| ![Rider survey: main problems with glasses under a helmet](./docs/assets/charts/survey-rider-challenges.png) | ![How many problems each rider reported at once, and the Week 4 jury grades](./docs/assets/charts/survey-burden-and-week4-rubric.png) |

**2. The first idea (Week 1–3).** A prescription insert pinned directly to the outer visor's Pinlock posts. It looked neat on paper.

**3. The jury (Week 4).** It did not survive 26 minutes of cross-examination. The insert flipped out of sight whenever the visor opened, Pinlock spacing differs across helmet brands (`180–240 mm`), drilling a helmet shell is a safety no-go, brush-off answers about pocket storage earned a **Grade D-**, and moving a lens farther from the eye shifts its effective diopter power — earning a **Grade F**. One judge's advice anchored everything that followed: *"do not change the distance."* The full review, timestamp by timestamp, is in [chapter 5](./docs/chapters/05-week4-critique-and-the-engineering-pivot.md).

![Commuter user-experience storyboard contrasting baseline spectacle pain against the redesigned Gen-3 workflow including 2-second pocket detach](./docs/assets/diagrams/rider-experience-ux-storyboard.svg)

**4. The rebuild (Week 4–6).** Storyboarding the rider's full 60-second on-bike and off-bike ritual forced a clean architecture: a stationary upper-brow dock bonded with **3M VHB** tape (zero shell holes), a low-friction **acetal (POM)** slider covering `60–70 mm` eye spacing, and a 2-second clip-out pocket sleeve for walking off the bike. After checking trial frames at a Jammu eye clinic (`20 Jun`), I modeled the eye with Gullstrand ABCD ray matrices in Python: a **53 mm vertex-compensated lens at 30 mm keeps `110.4°` of horizontal view**. Teammate Kushal rode ten dusk test runs outside Gomti block on `09 Jul`.

| Light through the eye, lens at two distances | How eye-spacing error turns into unwanted prism |
|---|---|
| ![Ray trace and field of view](./docs/assets/charts/optical-ray-fov-comparison.png) | ![Eye spacing and Prentice's rule](./docs/assets/charts/ipd-prentice-prism-tolerance.png) |

**5. The finale (`10 Jul`) and after.** We demoed live before the seven-member Grand Finale Jury. We did not win one of the three cash prizes, and [chapter 8](./docs/chapters/08-finale-patents-and-reflections.md) says so plainly while celebrating the teams who did. All three of us signed Patent Form 1 together that afternoon, and our provisional application **`202611112743`** was filed on **20 Sep 2026**.

![Three generations of the prototype, from the rejected visor insert to the final viewport](./docs/assets/diagrams/three-generation-prototype-genealogy.svg)

---

## From the six weeks

| The Tinkerers' Lab back home | Trial frame at the eye clinic, 20 Jun | Sanasar, 13 Jun | Devi Pind trek, 27 Jun |
|---|---|---|---|
| ![Soham at the Sanjivani Tinkerers' Lab](./docs/assets/photos/soham-tinkerers-lab.jpg) | ![An ophthalmic trial frame used to check prescriptions](./docs/assets/photos/ophthalmology-trial-frame.jpg) | ![Sanasar meadow](./docs/assets/photos/sanasar-misty-meadow-arms-wide.jpg) | ![Devi Pind trek](./docs/assets/photos/devi-pind-trek-portrait.jpg) |

<details>
<summary><strong>🎬 Official InventX 2026 Instagram Reels, YouTube Demo Playlist, Finale Jury &amp; Press Links</strong></summary>

<br>

- **Maker Bhavan Foundation Instagram Reel (`@makerbhavan_india`)** — [Inside IIT Jammu campus life, safety & student experience](https://www.instagram.com/reels/DW0vzhfiPfJ/)
- **IIT Jammu Protospace Lab Reel (`@iit.jammu`)** — [24/7 Protospace additive-manufacturing & laser hub tour with Prof. Navneet Kumar](https://www.instagram.com/reel/DKJfCAnuEnL/)
- **Maker Bhavan Foundation YouTube Playlist** — [Official Invention Demo Video reference playlist for applicants](https://www.youtube.com/playlist?list=PLLdWYJiGarnTDITIlxiNPhSpf1AFl_1Md)
- **IIT Jammu Official Grand Finale Post** — [*"Prototype. Pitch. Patent."* naming the 7-member Finale Jury, 5 IITJ Coordinators, Top-3 Winners & 3 Special Awards](https://www.facebook.com/IITJammuOfficial/posts/prototype-pitch-patentthe-7th-edition-of-invent-x-2026-organized-by-maker-bhavan/1622673716313671)
- **IIT Jammu X Thread (`26 Jun 2026`)** — [Week 3 Guest Evaluation panel & prototype iteration highlights](https://x.com/IITJammu/status/2070503354955153678)
- **National Media Coverage** — [Economic Times Education (`16 Jul`)](https://education.economictimes.indiatimes.com/news/industry/india-needs-engineers-with-a-maker-mindset-to-realise-viksit-bharat-vision-maker-bhavan-foundation/132431722) · [Top News J&K (`11 Jul`)](https://topnewsjk.in/jammu/maker-bhavan-foundation-iit-jammu-conclude-7th-edition-of-inventx-30-student-innovators-build-10-patent-ready-prototypes) · [PIB Govt. of India](https://pib.gov.in/PressReleasePage.aspx?PRID=2280873&lang=2&reg=48) (`1,000+` applicants → `60` seats across IIT Jammu & IITGN; `120+` cumulative patents)

</details>

<details>
<summary><strong>⚡ Watch the Five Day-2 "Unnecessary Inventions" Cohort Skits (`01 Jun 2026`, with Audio)</strong></summary>

<br>

Stream all five 48-hour icebreaker videos on **[`videos.html#icebreaker-skits`](https://soham0777.github.io/inventx-2026-iit-jammu-journey/videos.html#icebreaker-skits)**:
1. **`NECKFLIX`** (`38.5s`) — 3D-printed wristwatch chin tower for sleepy laptop lectures.
2. **`Snack-Plate Phone Clip`** (`16.9s`) — Fusion 360 + green PLA clip snapping a phone onto a dinner plate rim.
3. **`LEAN LOOP`** (`29.0s`) — Carabiner-slung plush pillow hanging from overhead bus handrails.
4. **`Med Punch`** (`40.3s`) — Wearable 3D-printed ring attachment for popping pills out of blister packs.
5. **`UNO on the Hostel Lawn`** (`39.6s`) — Green 3D-printed card dispenser tested live on the IIT Jammu lawn.

</details>

---

## What's inside

| If you want… | Go to |
|---|---|
| Watch the 11 videos & visual storyboards | [video cinema & storyboards](https://soham0777.github.io/inventx-2026-iit-jammu-journey/videos.html) |
| The whole story, in eight chapters | [website](https://soham0777.github.io/inventx-2026-iit-jammu-journey/documentary.html) · [Markdown](./docs/chapters/) |
| To play with the optics & 3D prints | [ray tracer and 3D CAD turntable in the browser](https://soham0777.github.io/inventx-2026-iit-jammu-journey/case-study.html) · [Jupyter notebook](./notebooks/gullstrand_helmet_optics_walkthrough.ipynb) · [Python simulators](./src/optical-simulators/) |
| The design-thinking & UX storyboard work | [empathy map, UX storyboard, 9×9 lotus grid, Week 4 review](https://soham0777.github.io/inventx-2026-iit-jammu-journey/design-thinking.html) |
| To go to InventX yourself | [field guide for the next cohort](https://soham0777.github.io/inventx-2026-iit-jammu-journey/handbook.html) · [six 1-click copy templates](./docs/templates/) · [honest FAQ](./docs/handbook/07-faq.md) |
| The engineering case study | [system and three generations](./docs/case-study/integrated-optical-visor-engineering.md) · [optics and simulators](./docs/case-study/optical-physics-and-simulators.md) · [2027 homologation test roadmap](./docs/case-study/2027-complete-patent-validation-roadmap.md) |
| The raw numbers | [survey summary](./data/survey_summary.json) · [Week 4 review](./data/week4_evaluation_autopsy.json) · [17 prior-art patents and 7 papers we read](./data/prior_art_patents.json) |
| Dates and sources | [timeline](./docs/reference/CHRONOLOGICAL_TIMELINE.md) · [prior art](./docs/reference/RESEARCH_AND_PRIOR_ART.md) · [what was kept private, and why](./docs/reference/SOURCE_TO_PUBLIC_MAPPING.md) |

## Run it

```bash
git clone https://github.com/soham0777/inventx-2026-iit-jammu-journey.git
cd inventx-2026-iit-jammu-journey

# the 10 optics tests (vergence, Prentice's rule, cylinder twist, FOV)
python -m unittest discover -s src/optical-simulators/tests -p "test_*.py" -v

# how much a prescription shifts when the lens moves from 12 mm to 30 mm
python src/optical-simulators/vertex_distance_calculator.py --vd 30 --spec-vd 12

# the interactive desktop ray simulator (needs numpy and matplotlib)
pip install -r src/optical-simulators/requirements.txt
python src/optical-simulators/one_lens_simulator.py

# the complete 6-page website & 11-video cinema, offline
python -m http.server --directory docs 8080
```

## What stays private

The patent application (`202611112743`) is unpublished, so its claims, numbered figures and editable `.f3d` CAD files are not here. Team demonstration clips and Day-2 cohort skits appear with participant consent and pixelated vehicle number plates; unconsented portraits, vendor quotes, institutional logos and private messages stay offline. [`SOURCE_TO_PUBLIC_MAPPING.md`](./docs/reference/SOURCE_TO_PUBLIC_MAPPING.md) lists every boundary.

## Licence

Code (`src/`, `docs/scripts/`, `docs/styles/`): [MIT](./LICENSE). Writing, storyboards, data, notebooks, diagrams and templates (`docs/`, `data/`, `notebooks/`): CC BY 4.0, credit *Soham Kadu, Team 10, InventX 2026*. Details in [`ATTRIBUTION_AND_PERMISSIONS.md`](./ATTRIBUTION_AND_PERMISSIONS.md) and [`CONTRIBUTING.md`](./CONTRIBUTING.md).
