# Prior-Art Patent Landscape (17 Patents) & Scientific Literature Synthesis (7 Studies)

> Machine-readable dataset available at [`data/prior_art_patents.json`](../../data/prior_art_patents.json). Binary PDFs of third-party patents and journal articles remain excluded to respect publisher copyright.

---

## 1. Official Public Programme Sources (`Maker Bhavan Foundation`)

- **InventX Official Overview & 2026 Cohort Outcomes**: [https://makerbhavanfoundation.org/programs/inventx/](https://makerbhavanfoundation.org/programs/inventx/)
  - **2026 Multi-Campus Scale**: `59 students` across `20 teams` (*IIT Jammu & IIT Gandhinagar*), spanning `17 IITs`, `4 NITs`, `1 BITS`, and `33 private colleges` (`30 students / 10 three-member teams` at IIT Jammu).
  - **2026 Publicly Announced IIT Jammu Winners**:
    1. **1st Prize (`₹2,00,000`)**: Urjit Bhavsar, Karishma Batra, Krutarth Patel — *Syringe with a Retractable Needle*
    2. **2nd Prize (`₹1,00,000`)**: Abhinav, Ujjwal, Priyanka — *Anti Snag Zip System*
    3. **3rd Prize (`₹50,000`)**: Saloni Morbale, Dev Vora, Jatin Saini — *Sleep Compatible Jet Nebulizer*

---

## 2. Core Helmet-Optics Patent Teardown (`7 Primary Patents`)

To clear **`35 U.S.C. §102` (Novelty)** and **`35 U.S.C. §103` / Indian Patents Act Sec. 2(1)(ja) (Inventive Step)** after Week 4's obviousness challenge (`20:37`), Team 10 analyzed seven direct helmet-eyewear disclosures:

| Patent / Publication | Assignee / Inventor | Core Architecture | Engineering Limitation / Why It Fails Daily Indian Commuters |
|---|---|---|---|
| **`DE 101 33 810 C1`** *(2003)* | Harald Rudorf | Bracket mounted between outer shell & liner at eye level (*Lidspaltenhöhe*) with sagittal ratchet (*Rastermechanismus*) & elongated pantoscopic tilt slots (*Langlöcher*). | Requires custom shortened eyeglass temples (*Brillenbügel*) and specialized liner-to-shell insertion pockets unavailable on standard aftermarket helmets. |
| **`US 7,798,635 B1`** *(2010)* | David Shindler | Index-matched transparent adhesive permanently bonds an Rx lens (`≥40%` aperture) directly onto the inner concavity of the flip-up helmet shield. | **Flips out of sight whenever the rider cracks or lifts the visor at traffic stops**; zero IPD adjustment; permanently locks visor to a single user. |
| **`US 9,918,508 B2`** *(2018)* | Alphamicron Inc. | Flexible border "buffer zone" & sloped mechanical ramp conforming a flat 2D electro-optic liquid-crystal tint cell onto a 3D double-curved visor without stress birefringence or weather-gasket snag. | Dynamic tint attenuation only (`0.00 D` optical power); wired controller complexity; still mounted on moving outer shield. |
| **`US 11,350,689 B2`** *(2022)* | Gentex Corp. | Tactical ballistic visor tensioned via viscoelastic bungee cords into military side dovetail accessory rails with 3-piece quick-strip facial seal. | Depends on external combat dovetail rails absent on civilian full-face motorcycle helmets. |
| **`IN App VISI-CLEAR`** *(2023)* | Chandigarh Group of Colleges | Native dual-visor helmet with built-in inner "true fit frame" for swappable diopter lenses, dedicated anti-fog air ducts, and antimicrobial liner (`-20 °C to 140 °C`). | Requires brand-new OEM helmet molding; **cannot retrofit** the tens of millions of BIS/ECE helmets already owned by riders. |
| **`WO 1996/012985 A1`** *(1996)* | Edward Trakhtenberg | Threaded bolt + polygonal anti-rotation peg screwed directly into thickened forehead EPS foam; snap-on portable temples convert insert back into off-bike glasses. | **Invasively puncturing the forehead EPS impact liner compromises crash energy attenuation** under DOT/ECE/BIS homologation. |
| **`WO 2013/055217 A2`** *(2013)* | Derek Arnold / HD Inspiration | In-mold lamination fusing a low-UV-stabilizer photochromic outer layer onto a UV-stabilized polycarbonate shield. | Photochromic tint manufacturing method only; zero refractive prescription or IPD mechanics. |

---

## 3. Reverse-Engineering the Pinlock® Patent Portfolio (`10 Patents`)

In Weeks 1–3, Team 10 initially pitched mounting prescription lens carriers onto existing **Pinlock®** anti-fog visor posts. Studying ten Pinlock & double-shield patents (`EP 2 217 424 B1`, `EP 2 765 879 B1`, `WO 2023/110663 A1`, `EP 3 469 941 A1`, `US 6,405,373 B1`, `WO 2008/096178 A1`, `US 8,984,672 B2`, `US 5,765,235 A1`, `US 6,922,850 B1`, `WO 2016/168001 A1`) revealed why a Pinlock-pinned Rx insert is **physically non-universal**:

![Pinlock Brand Spacing & Air-Gap Analysis](../assets/charts/pinlock-brand-spacing-incompatibility.png)

1. **60 mm Pin-to-Pin Spread (`180–240 mm`)**: Pin spacing is model-locked across `159` partner brands (`Compact/Youth ~180–200 mm`, `Scorpion ~200 mm`, `AGV ~210 mm`, `HJC/Sedici ~215 mm` with proprietary HJ pins, `Shoei/Bell ~220 mm`, `Arai ~225 mm`, `Schuberth modular ~230+ mm`). Even within one brand (`AGV Sportmodular` vs `AGV K6`), pin geometry changes.
2. **Budget Indian Helmet Reality**: Entry-level BIS commuter helmets (`< ₹1,500`) rarely ship with Pinlock posts at all (`Week 4 Jury Critique at 04:09–05:38`).
3. **Flexible Moisture Film vs. Rigid Diopter Mass**: Pinlock's `0.5 mm → 2.5 mm` graduated silicone air-gap (`Pinlock 30 / 70 / 120 / 120XLT / 200`) relies on flexing a `~0.5 mm` hydrophilic sheet under eccentric pin compression — unsuitable for holding rigid prescription lenses stationary relative to the pupil.

---

## 4. Seven Peer-Reviewed & Ophthalmic Engineering Benchmarks

| Domain & Study | Sample / Standard | Verified Quantitative Findings Used in Engineering Design |
|---|---|---|
| **Indian Urban Youth Spectacle Challenges** *(Mangalore Tier-2 College Study)* | `N = 118` undergrads (`mean age 20.76`) | **`72%` fogging**, **`67.6%` scratches/smudges**, **`66%` rain blur**, `64.5%` fragile handling stress, `61%` cost (`p = 0.038`) & dependency, `56%` improper fit & mask/sunglass incompatibility (`p = 0.041`), **`51.7%` glare**, `45%` activity restriction. |
| **European Driving Test (`EDT`) Visual Field Perimetry** *(EU Dir. 2009/113/EC & ECE 22.05)* | `N = 30` binocular perimetry + `ECE 22.05` | Legal driving requires **`≥120°` horizontal (`≥50°`/side) × `40°` vertical** VF; `ECE 22.05` visors require **`105°`/side (`210°` total) × `52°` vertical**. Thick frames induced peripheral scotomas in **`37%` (`Frame B`)** vs `1` missed point in thin `Frame A`; wide temples cut temporal eye-motion VF by **`33%`**; larger vertex distance worsened frame scotomas. |
| **Indian BIS Full-Face Helmet CFD & Structural FEA** | `N = 100` riders + `58 cm` BIS SolidWorks/ANSYS | `25 MPa` side static FEA + `3D steady RANS k-ε` CFD proved high-pressure forehead scoops routed to low-pressure chin/side grooves evacuate exhaled $\text{CO}_2$ and reduce chin wake while lowering peak von Mises stress. |
| **Cranial Clamping Pain & Helmet Avoidance** *(Du et al., 2024; Wang et al. Logit; Karachi)* | Logit behavioral + clamping force trials | Cranial discomfort rises linearly with temple clamping force (`p < 0.01`; `2.3×` faster fatigue in female/older wearers); glasses incompatibility linked to up to **`57%` helmet non-compliance**; Karachi non-users cited bulk/discomfort (`44%`), heat (`34%`), and restricted vision (`25%`). |
| **Anthropometric IPD & Prentice's Rule Prismatic Tolerance** *(ISO 8624 / ISO 8980-1)* | Indian regional means & Hofstetter (`90%` span) | Adult IPD spans **`60–70 mm`** (`NW India ~60.5 mm`, `North ~62.52 mm`, `South ~62.72 mm`, `Central/South ~63.5 mm`, `Hofstetter ~65.0 mm`). By **Prentice's Rule ($\Delta = c \cdot F$)**, just `2 mm` decentration on `-4.00 D` induces **`0.8 Δ` prism**, demanding `≤1.0 mm` horizontal eye-box adjustability (`Acetal POM` rails) and **`±0.12 D`** (`ISO 8980-1`) vertex power calibration. |

![IPD Anthropometry and Prentice's Rule Prism Chart](../assets/charts/ipd-prentice-prism-tolerance.png)
