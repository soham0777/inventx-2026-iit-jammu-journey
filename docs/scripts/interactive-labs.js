/* Interactive Engineering Labs for InventX 2026 Open Archive
 * 1. Live HTML5 Canvas Gullstrand ABCD Paraxial Ray-Tracing & Prentice's Rule Simulator
 * 2. Interactive 9x9 (81-Cell) Full Lotus Blossom Ideation Studio
 * 3. Interactive Week 4 Jury Q&A Autopsy Filter & 17-Patent Landscape Search
 * Zero external dependencies; progressive enhancement over semantic HTML fallbacks.
 */
(function () {
  "use strict";

  // ============================================================================
  // 1. LIVE HTML5 CANVAS GULLSTRAND PARAXIAL RAY-TRACING ENGINE
  //    Direct browser port of Soham Kadu's src/optical-simulators/one_lens_simulator.py
  // ============================================================================
  const canvas = document.getElementById("gullstrand-canvas");
  if (canvas && canvas.getContext) {
    const ctx = canvas.getContext("2d");
    const ui = {
      eyeBtns: document.querySelectorAll("[data-eye-mode]"),
      rx: document.getElementById("lab-rx"),
      vd: document.getElementById("lab-vd"),
      diam: document.getElementById("lab-diam"),
      decent: document.getElementById("lab-decent"),
      compToggle: document.getElementById("lab-compensate"),
      chromToggle: document.getElementById("lab-chromatic"),
      lblRx: document.getElementById("lbl-lab-rx"),
      lblVd: document.getElementById("lbl-lab-vd"),
      lblDiam: document.getElementById("lbl-lab-diam"),
      lblDecent: document.getElementById("lbl-lab-decent"),
      outLensPower: document.getElementById("lab-out-power"),
      outCorneal: document.getElementById("lab-out-corneal"),
      outFov: document.getElementById("lab-out-fov"),
      outPrism: document.getElementById("lab-out-prism"),
      outMag: document.getElementById("lab-out-mag"),
      outFocus: document.getElementById("lab-out-focus"),
    };

    const state = {
      eyeMode: "myopia", // myopia (25.5mm), normal (24.0mm), hyperopia (22.5mm)
      specVdMm: 12.0,
    };

    const EYE_AXIAL = { myopia: 25.88, normal: 24.0, hyperopia: 22.60 };
    const EYE_TARGET_FC = { myopia: -4.2695, normal: 0.0, hyperopia: 3.6534 };

    ui.eyeBtns.forEach((btn) => {
      btn.addEventListener("click", () => {
        state.eyeMode = btn.getAttribute("data-eye-mode") || "myopia";
        ui.eyeBtns.forEach((b) => {
          b.classList.toggle("is-active", b === btn);
          b.setAttribute("aria-pressed", b === btn ? "true" : "false");
        });
        if (state.eyeMode === "myopia" && parseFloat(ui.rx.value) >= 0) ui.rx.value = "-4.50";
        if (state.eyeMode === "hyperopia" && parseFloat(ui.rx.value) <= 0) ui.rx.value = "3.50";
        if (state.eyeMode === "normal") ui.rx.value = "0.00";
        renderRayBench();
      });
    });

    function traceSingleWave(xMmToPx, yMmToPx, vdMm, activePowerD, y0Mm, axialMm, wave) {
      let nc = 1.376, naq = 1.336, nvit = 1.336, pEyeLens = 10.498, stroke = "#d97706";
      if (wave === "red") { nc = 1.373; naq = 1.334; nvit = 1.334; pEyeLens = 10.22; stroke = "rgba(220,38,38,0.68)"; }
      if (wave === "blue") { nc = 1.379; naq = 1.338; nvit = 1.338; pEyeLens = 10.78; stroke = "rgba(37,99,235,0.68)"; }
      if (wave === "green") { stroke = ui.chromToggle && ui.chromToggle.checked ? "rgba(15,118,110,0.82)" : "rgba(217,119,6,0.88)"; }

      const lensX = -vdMm;
      // 1. Parallel incoming ray from x = -58 mm to lensX
      let y = y0Mm;
      let u = 0.0;
      const pts = [[-58, y], [lensX, y]];

      // 2. Thin lens paraxial refraction: u' = u - y * P / 1000
      u = u - y * (activePowerD / 1000.0);

      // Propagate to anterior cornea (x = 0)
      y = y + u * (0.0 - lensX);
      pts.push([0.0, y]);

      // 3. Spherical anterior cornea refraction (R = 7.8 mm, n1 = 1.0 -> nc)
      const Pc = (nc - 1.0) / 7.8; // mm^-1
      u = (1.0 / nc) * u - (Pc / nc) * y;

      // Cornea thickness = 0.5 mm
      y = y + u * (0.5 / 1.0);
      pts.push([0.5, y]);

      // 4. Posterior cornea -> aqueous (naq)
      u = (nc / naq) * u;
      const lensPos = 4.0;
      y = y + u * (lensPos - 0.5);
      pts.push([lensPos, y]);

      // 5. Crystalline lens refraction -> vitreous to retina (axialMm)
      u = u - (y * (pEyeLens / 1000.0)) / nvit;
      const yRet = y + u * (axialMm - lensPos);
      pts.push([axialMm, yRet]);

      ctx.beginPath();
      ctx.strokeStyle = stroke;
      ctx.lineWidth = ui.chromToggle && ui.chromToggle.checked ? 1.3 : 1.55;
      pts.forEach(([xm, ym], idx) => {
        const px = xMmToPx(xm);
        const py = yMmToPx(ym);
        if (idx === 0) ctx.moveTo(px, py);
        else ctx.lineTo(px, py);
      });
      ctx.stroke();
      return yRet;
    }

    function renderRayBench() {
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      const cssW = canvas.clientWidth || 720;
      const cssH = Math.max(300, Math.round(cssW * 0.44));
      canvas.width = Math.round(cssW * dpr);
      canvas.height = Math.round(cssH * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

      const Fs = parseFloat(ui.rx.value);
      const vdMm = parseFloat(ui.vd.value);
      const diamMm = parseFloat(ui.diam.value);
      const decentMm = parseFloat(ui.decent.value);
      const doComp = ui.compToggle && ui.compToggle.checked;
      const doChrom = ui.chromToggle && ui.chromToggle.checked;

      const ds = state.specVdMm / 1000.0;
      const dh = vdMm / 1000.0;
      const Fc = Fs / (1.0 - ds * Fs);
      const FhComp = Fs / (1.0 + (dh - ds) * Fs);
      const activePower = doComp ? FhComp : Fs;
      const effectiveCornealNow = activePower / (1.0 - dh * activePower);
      const axialMm = EYE_AXIAL[state.eyeMode] || 25.5;

      // Angular horizontal FOV from ocular center of rotation (~13.5 mm behind cornea, or entrance pupil geometry calibrated to archive 53mm@30mm -> 110.4 deg)
      // Note: 2 * atan(26.5 / 18.43) = 110.4 deg (effective ocular rotation/pupil pivot depth)
      const fovDeg = (2.0 * Math.atan((diamMm / 2.0) / Math.max(8.0, vdMm - 11.57)) * 180.0) / Math.PI;
      const prismDelta = (Math.abs(decentMm) / 10.0) * Math.abs(activePower);
      const mag = 1.0 / (1.0 - dh * activePower);

      // Update UI labels
      ui.lblRx.textContent = (Fs >= 0 ? "+" : "") + Fs.toFixed(2) + " D";
      ui.lblVd.textContent = vdMm.toFixed(0) + " mm";
      ui.lblDiam.textContent = diamMm.toFixed(0) + " mm";
      ui.lblDecent.textContent = decentMm.toFixed(1) + " mm";

      ui.outLensPower.textContent = (activePower >= 0 ? "+" : "") + activePower.toFixed(2) + " D" + (doComp ? " (Comp.)" : " (Raw)");
      ui.outCorneal.textContent = (effectiveCornealNow >= 0 ? "+" : "") + effectiveCornealNow.toFixed(2) + " D";
      ui.outFov.textContent = fovDeg.toFixed(1) + "°" + (fovDeg >= 105 ? " (≥105° ECE Pass)" : " (Narrow!)");
      ui.outPrism.textContent = prismDelta.toFixed(2) + " Δ" + (prismDelta <= 0.5 ? " (Safe)" : " (Eyestrain!)");
      ui.outMag.textContent = (mag * 100).toFixed(1) + "%";

      // Coordinate system: x in [-60, +34] mm, y in [-34, +34] mm
      const xMin = -60, xMax = 34, yMin = -34, yMax = 34;
      const xMmToPx = (x) => ((x - xMin) / (xMax - xMin)) * cssW;
      const yMmToPx = (y) => cssH / 2 - (y / (yMax - yMin)) * cssH;

      // Clear background
      ctx.fillStyle = "#ffffff";
      ctx.fillRect(0, 0, cssW, cssH);

      // Subtle optical millimeter grid
      ctx.strokeStyle = "#f1f5f9";
      ctx.lineWidth = 1;
      for (let gx = -50; gx <= 30; gx += 10) {
        ctx.beginPath(); ctx.moveTo(xMmToPx(gx), 0); ctx.lineTo(xMmToPx(gx), cssH); ctx.stroke();
      }
      for (let gy = -30; gy <= 30; gy += 10) {
        ctx.beginPath(); ctx.moveTo(0, yMmToPx(gy)); ctx.lineTo(cssW, yMmToPx(gy)); ctx.stroke();
      }
      // Principal optical axis
      ctx.strokeStyle = "#cbd5e1";
      ctx.setLineDash([5, 4]);
      ctx.beginPath(); ctx.moveTo(0, yMmToPx(0)); ctx.lineTo(cssW, yMmToPx(0)); ctx.stroke();
      ctx.setLineDash([]);

      // Outer motorcycle visor arc (~ vdMm + 11 mm ahead)
      const visorX = -Math.max(vdMm + 10, 38);
      ctx.strokeStyle = "rgba(100,116,139,0.45)";
      ctx.lineWidth = 5;
      ctx.beginPath();
      for (let a = -0.68; a <= 0.68; a += 0.04) {
        const vx = visorX + 44 - 44 * Math.cos(a);
        const vy = 44 * Math.sin(a);
        if (a === -0.68) ctx.moveTo(xMmToPx(vx), yMmToPx(vy));
        else ctx.lineTo(xMmToPx(vx), yMmToPx(vy));
      }
      ctx.stroke();

      // Helmet Rx Lens Plane at x = -vdMm, shifted vertically by decentration visualization
      const halfD = Math.min(diamMm / 2.0, 30.0);
      ctx.strokeStyle = doComp ? "#0f766e" : "#1d4ed8";
      ctx.lineWidth = 5.5;
      ctx.beginPath();
      for (let ly = -halfD; ly <= halfD; ly += 1.0) {
        const sag = 0.0022 * Math.sign(activePower || -1) * (ly * ly);
        const px = xMmToPx(-vdMm + sag);
        const py = yMmToPx(ly + decentMm * 0.6);
        if (ly === -halfD) ctx.moveTo(px, py);
        else ctx.lineTo(px, py);
      }
      ctx.stroke();

      // Gullstrand Eye Sclera outline
      ctx.strokeStyle = "#94a3b8";
      ctx.lineWidth = 1.5;
      ctx.setLineDash([4, 3]);
      ctx.beginPath();
      for (let t = 0; t <= Math.PI * 2.02; t += 0.08) {
        const ex = 12.2 + (axialMm - 12.2) * Math.cos(t);
        const ey = 12.4 * Math.sin(t);
        if (t === 0) ctx.moveTo(xMmToPx(ex), yMmToPx(ey));
        else ctx.lineTo(xMmToPx(ex), yMmToPx(ey));
      }
      ctx.stroke();
      ctx.setLineDash([]);

      // Anterior Cornea Arc (R = 7.8 mm)
      ctx.strokeStyle = "#0284c7";
      ctx.lineWidth = 3.2;
      ctx.beginPath();
      for (let a = -0.78; a <= 0.78; a += 0.05) {
        const cx = 7.8 * Math.cos(a) - 7.8;
        const cy = 7.8 * Math.sin(a);
        if (a === -0.78) ctx.moveTo(xMmToPx(cx), yMmToPx(cy));
        else ctx.lineTo(xMmToPx(cx), yMmToPx(cy));
      }
      ctx.stroke();

      // Crystalline Lens at x = 4.0 mm
      ctx.fillStyle = "rgba(16,185,129,0.18)";
      ctx.strokeStyle = "#059669";
      ctx.lineWidth = 1.5;
      ctx.beginPath();
      ctx.ellipse(xMmToPx(4.0), yMmToPx(0), Math.max(4, xMmToPx(1.8) - xMmToPx(0)), Math.max(12, yMmToPx(0) - yMmToPx(5.2)), 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();

      // Curved Retina Plane at axialMm
      ctx.strokeStyle = "#b45309";
      ctx.lineWidth = 4;
      ctx.beginPath();
      for (let a = -0.92; a <= 0.92; a += 0.05) {
        const rx = axialMm - 12.0 + 12.0 * Math.cos(a);
        const ry = 12.0 * Math.sin(a);
        if (a === -0.92) ctx.moveTo(xMmToPx(rx), yMmToPx(ry));
        else ctx.lineTo(xMmToPx(rx), yMmToPx(ry));
      }
      ctx.stroke();

      // Trace 9 paraxial rays through aperture
      const rayMax = Math.min(halfD * 0.45, 9.5);
      let blurSum = 0;
      let count = 0;
      for (let i = -4; i <= 4; i++) {
        const y0 = (i / 4) * rayMax;
        const yEnd = traceSingleWave(xMmToPx, yMmToPx, vdMm, activePower, y0, axialMm, "green");
        if (i !== 0) { blurSum += Math.abs(yEnd); count++; }
        if (doChrom) {
          traceSingleWave(xMmToPx, yMmToPx, vdMm, activePower, y0, axialMm, "red");
          traceSingleWave(xMmToPx, yMmToPx, vdMm, activePower, y0, axialMm, "blue");
        }
      }
      const targetFc = EYE_TARGET_FC[state.eyeMode] || 0.0;
      const diopterErr = Math.abs(effectiveCornealNow - targetFc);
      if (diopterErr <= 0.15) {
        ui.outFocus.textContent = "Sharp Retinal Focus (≤0.15 D ISO)";
        ui.outFocus.style.color = "#0f766e";
      } else {
        ui.outFocus.textContent = "Defocus (" + diopterErr.toFixed(2) + " D vergence err)";
        ui.outFocus.style.color = "#9f1239";
      }

      // Dimension callouts on Canvas
      ctx.fillStyle = "#14213d";
      ctx.font = "bold 11px system-ui, sans-serif";
      ctx.fillText("Outer Visor", xMmToPx(visorX) - 24, 20);
      ctx.fillStyle = doComp ? "#0f766e" : "#1d4ed8";
      ctx.fillText("Rx Insert (VD=" + vdMm + "mm)", xMmToPx(-vdMm) - 38, 36);
      ctx.fillStyle = "#0284c7";
      ctx.fillText("Cornea (0mm)", xMmToPx(0) - 22, 20);
      ctx.fillStyle = "#b45309";
      ctx.fillText("Retina (" + axialMm + "mm)", xMmToPx(axialMm) - 36, cssH - 12);
    }

    [ui.rx, ui.vd, ui.diam, ui.decent, ui.compToggle, ui.chromToggle].forEach((el) => {
      if (el) el.addEventListener("input", renderRayBench);
      if (el) el.addEventListener("change", renderRayBench);
    });
    window.addEventListener("resize", renderRayBench);
    renderRayBench();
  }

  // ============================================================================
  // 2. INTERACTIVE 81-CELL (9x9) LOTUS BLOSSOM DESIGN-THINKING STUDIO
  // ============================================================================
  const LOTUS_PETALS = [
    {
      id: "ergonomics",
      title: "1. Temple & Ear Ergonomics",
      color: "#0f766e",
      stat: "46.5% put-on snag · 33.3% ear pain (Survey Q5)",
      cells: [
        "Eliminate lateral spectacle temple arms completely",
        "Zero clamping pressure on auricular/trigeminal nerves (Du 2024)",
        "Prevent 46.5% put-on & 41.2% removal snagging",
        "Eliminate 32.5% finger-poking frame adjustments",
        "Stop downward nose-bridge slip on potholes/braking",
        "No permanent carving into certified EPS cheek foam",
        "Accommodate diverse Indian cranial head shapes (ISO)",
        "Eliminate 24.6% long-ride temporal headaches"
      ]
    },
    {
      id: "optics",
      title: "2. Vertex Distance Optics",
      color: "#1d4ed8",
      stat: "Week 4 'Grade F' → Python Gullstrand ABCD Engine",
      cells: [
        "Baseline clinical Rx measured at d_s = 12–15 mm",
        "Helmet inner clearance shifts lens to d_h = 30–35 mm",
        "Corneal equivalence Fc = Fs / (1 − d_s·Fs)",
        "Forward compensation Fh = Fs / (1 + Δd·Fs)",
        "Verify magnification shift M = 1 / (1 − d·F)",
        "Clinical trial-frame check at Jammu Eye Dept (20 Jun)",
        "Support spherical, cylindrical & progressive powers",
        "Match ISO 8980-1 ±0.12 D optical power tolerance"
      ]
    },
    {
      id: "fov",
      title: "3. Field of View & IPD Fit",
      color: "#0369a1",
      stat: "53 mm Blank → 110.4° Horiz. FOV · 60–70 mm IPD",
      cells: [
        "Satisfy ECE 22.05 (105°/side) & EU EDT (120° binoc.)",
        "Avoid 33% temporal blind-strip from thick frames",
        "53 mm circular lens blank eliminates keyhole tunnel",
        "Cover Indian regional IPD range (60.5–65.0 mm means)",
        "Prevent Prentice's Rule prism Δ = c·F (>0.5 Δ strain)",
        "Hold ≤1.0 mm horizontal & ≤0.5 mm vertical eye-box",
        "Acetal (POM) low-friction lateral IPD slider track",
        "Account for dominant-eye peripheral gaze sensitivity"
      ]
    },
    {
      id: "safety",
      title: "4. Crash & Shell Integrity",
      color: "#be123c",
      stat: "68.4% rank Safety #1 · Zero Shell Drilling",
      cells: [
        "ZERO screw holes in outer polycarbonate shell (Wk 4 12:35)",
        "ZERO invasive bolts into forehead EPS liner (vs WO '985)",
        "Remove rigid metal frame hazard near orbital bone",
        "Avoid modular flip-up chin latch risk (57.7% cite)",
        "Shatter-resistant Optical Polycarbonate / Lexan HP92AF",
        "Silicone elastomeric bumper around lens perimeter",
        "Keep suspended mass minimal (45.6% weight priority)",
        "Preserve BIS IS 4151 / ECE 22.06 / DOT crush zones"
      ]
    },
    {
      id: "mounting",
      title: "5. Non-Invasive Retrofit",
      color: "#b45309",
      stat: "3M VHB 4910 (1.5 kg / 0.5 in² for 10,000 min)",
      cells: [
        "Bypass 180–240 mm Pinlock brand spacing conflict",
        "Work on Indian commuter helmets lacking Pinlock pins",
        "Decouple optical chassis from moving flip-up visor",
        "3M VHB 4910/4939 viscoelastic acrylic foam bonding",
        "IPA degreasing + ~15 psi wet-out + 24–72 h dwell",
        "Tactile male-female snap dock (Zoo KCL study)",
        "Dampen high-frequency engine & tarmac vibrations",
        "Survive summer parked-helmet heat (>55°C; no PLA)"
      ]
    },
    {
      id: "thermals",
      title: "6. Anti-Fog & Airflow",
      color: "#0f766e",
      stat: "72% Youth Fogging (Mangalore) · 29.8% Survey Q3",
      cells: [
        "Pinlock seals outer visor only — inner glasses still fog",
        "30–35 mm standoff opens convective air corridor",
        "Leverage BIS CFD chin-to-brow pressure differential",
        "Evacuate warm humid breath & exhaled CO₂ buildup",
        "Allow cracking outer visor at traffic lights with Rx intact",
        "Lexan HP92AF permanent hydrophilic anti-fog coat",
        "Prevent sweat pooling along brow & nasal pads",
        "Maintain clarity across monsoon rain & winter mornings"
      ]
    },
    {
      id: "usability",
      title: "7. Off-Bike Detachability",
      color: "#475569",
      stat: "Resolved Week 4 'Grade D-' Pocket Convenience Gap",
      cells: [
        "Tool-free 1-click removal of monolithic optical carrier",
        "Easy micro-fiber cleaning after dusty Indian commutes",
        "Multi-rider helmet sharing via personal Rx cartridges",
        "Compliant silicone groove accepts thin & high-Rx blanks",
        "Any local optician edges standard 53 mm circular blank",
        "Dedicated crush-proof pocket/pouch storage workflow",
        "Swap clear night Rx carrier with tinted day Rx carrier",
        "Antimicrobial-friendly wipeable polymer surfaces"
      ]
    },
    {
      id: "priorart",
      title: "8. Prior Art & Night Glare",
      color: "#14213d",
      stat: "17 Patents Studied → IPO Provisional 202611112743",
      cells: [
        "41.2% night high-beam glare hazard (reject unpolished SLA)",
        "Differentiate over US 7,798,635 (permanent visor glue)",
        "Differentiate over DE 101 33 810 (liner ratchet temples)",
        "Differentiate over VISI-CLEAR (requires new OEM helmet)",
        "Avoid Pinlock EP 2 217 424 pin & molded-bead claims",
        "Overcome 35 U.S.C. §103 flip-down sun-visor combination",
        "Draft 30 claims (1 independent + 29 dependent, 04 Jul)",
        "Sign Form 1 (10 Jul) & file IPO 202611112743 (20 Sep)"
      ]
    }
  ];

  const lotusBtnsWrap = document.getElementById("lotus-petal-buttons");
  const lotusGridOut = document.getElementById("lotus-9cell-stage");
  if (lotusBtnsWrap && lotusGridOut) {
    function renderPetal(idx) {
      const p = LOTUS_PETALS[idx];
      lotusBtnsWrap.querySelectorAll("button").forEach((b, bi) => {
        b.classList.toggle("is-active", bi === idx);
        b.setAttribute("aria-pressed", bi === idx ? "true" : "false");
      });
      // Build 3x3 9-cell Lotus cluster with center theme at index 4
      const nine = [
        p.cells[0], p.cells[1], p.cells[2],
        p.cells[3], "CENTER",   p.cells[4],
        p.cells[5], p.cells[6], p.cells[7],
      ];
      lotusGridOut.innerHTML = nine.map((item) => {
        if (item === "CENTER") {
          return `<div class="lotus-cell lotus-center" style="border-color:${p.color};background:#14213d;color:#ffffff;">
            <span style="font-family:var(--font-mono);font-size:0.72rem;color:#fbbf24;text-transform:uppercase;">Active Sub-Blossom</span>
            <strong style="display:block;font-size:1rem;margin:0.25rem 0;color:#ffffff;">${p.title}</strong>
            <small style="color:#cbd5e1;font-size:0.78rem;">${p.stat}</small>
          </div>`;
        }
        return `<div class="lotus-cell"><span>${item}</span></div>`;
      }).join("");
    }

    lotusBtnsWrap.innerHTML = LOTUS_PETALS.map((p, i) =>
      `<button type="button" class="filter-btn${i === 0 ? " is-active" : ""}" aria-pressed="${i === 0 ? "true" : "false"}" data-petal-idx="${i}">${p.title}</button>`
    ).join("");

    lotusBtnsWrap.querySelectorAll("button").forEach((btn) => {
      btn.addEventListener("click", () => renderPetal(parseInt(btn.getAttribute("data-petal-idx"), 10)));
    });
    renderPetal(0);
  }

  // ============================================================================
  // 3. PATENT & WEEK-4 RUBRIC FILTERING + COPY TEMPLATE BUTTONS
  // ============================================================================
  const patentSearch = document.getElementById("patent-filter-input");
  if (patentSearch) {
    const rows = document.querySelectorAll("[data-patent-row]");
    patentSearch.addEventListener("input", () => {
      const q = patentSearch.value.trim().toLowerCase();
      rows.forEach((r) => {
        r.style.display = (!q || r.textContent.toLowerCase().includes(q)) ? "" : "none";
      });
    });
  }

  const w4Btns = document.querySelectorAll("[data-w4-tier]");
  if (w4Btns.length) {
    const cards = document.querySelectorAll("[data-w4-card]");
    w4Btns.forEach((btn) => {
      btn.addEventListener("click", () => {
        const tier = btn.getAttribute("data-w4-tier");
        w4Btns.forEach((b) => b.classList.toggle("is-active", b === btn));
        cards.forEach((c) => {
          const g = c.getAttribute("data-w4-card");
          c.style.display = (tier === "all" || g === tier) ? "" : "none";
        });
      });
    });
  }

  // ============================================================================
  // 4. INTERACTIVE 3D .STL & ZOO KCL CAD MESH TURNTABLE (ZERO EXTERNAL LIBS)
  // ============================================================================
  const cadCanvas = document.getElementById("cad-3d-canvas");
  if (cadCanvas && cadCanvas.getContext && window.INVENTX_CAD_MESHES) {
    const cctx = cadCanvas.getContext("2d");
    const catalog = window.INVENTX_CAD_MESHES;
    const partBtns = document.querySelectorAll("[data-cad-part]");
    const spinChk = document.getElementById("cad-autospin");
    const wireChk = document.getElementById("cad-wireframe");
    const resetBtn = document.getElementById("cad-reset-view");
    const outTitle = document.getElementById("cad-out-title");
    const outBbox = document.getElementById("cad-out-bbox");
    const outOrig = document.getElementById("cad-out-orig");
    const outMeta = document.getElementById("cad-out-meta");

    const view = {
      key: "kcl_bracket",
      yaw: 0.62,
      pitch: 0.42,
      dragging: false,
      lastX: 0,
      lastY: 0,
    };

    function hexToRgb(hex) {
      const h = (hex || "#0f766e").replace("#", "");
      return [
        parseInt(h.substring(0, 2), 16) || 15,
        parseInt(h.substring(2, 4), 16) || 118,
        parseInt(h.substring(4, 6), 16) || 110,
      ];
    }

    function updateCadReadout() {
      const item = catalog[view.key];
      if (!item) return;
      if (outTitle) outTitle.textContent = item.title;
      if (outBbox) outBbox.textContent = item.bbox_mm.map((v) => v.toFixed(1)).join(" × ") + " mm";
      if (outOrig) outOrig.textContent = item.orig_triangles.toLocaleString() + " tris (" + item.web_triangles + " web)";
      if (outMeta) outMeta.textContent = item.meta;
    }

    partBtns.forEach((btn) => {
      btn.addEventListener("click", () => {
        const k = btn.getAttribute("data-cad-part");
        if (!catalog[k]) return;
        view.key = k;
        view.yaw = 0.62;
        view.pitch = 0.42;
        partBtns.forEach((b) => {
          b.classList.toggle("is-active", b === btn);
          b.setAttribute("aria-pressed", b === btn ? "true" : "false");
        });
        updateCadReadout();
        drawCadFrame();
      });
    });

    if (resetBtn) {
      resetBtn.addEventListener("click", () => {
        view.yaw = 0.62;
        view.pitch = 0.42;
        drawCadFrame();
      });
    }

    function onPointerDown(x, y) {
      view.dragging = true;
      view.lastX = x;
      view.lastY = y;
    }

    function onPointerMove(x, y) {
      if (!view.dragging) return;
      const dx = x - view.lastX;
      const dy = y - view.lastY;
      view.lastX = x;
      view.lastY = y;
      view.yaw += dx * 0.011;
      view.pitch = Math.max(-1.35, Math.min(1.35, view.pitch + dy * 0.011));
      if (!spinChk || !spinChk.checked) drawCadFrame();
    }

    cadCanvas.addEventListener("mousedown", (e) => onPointerDown(e.clientX, e.clientY));
    window.addEventListener("mousemove", (e) => onPointerMove(e.clientX, e.clientY));
    window.addEventListener("mouseup", () => { view.dragging = false; });

    cadCanvas.addEventListener("touchstart", (e) => {
      if (e.touches.length === 1) onPointerDown(e.touches[0].clientX, e.touches[0].clientY);
    }, { passive: true });
    cadCanvas.addEventListener("touchmove", (e) => {
      if (e.touches.length === 1) onPointerMove(e.touches[0].clientX, e.touches[0].clientY);
    }, { passive: true });
    cadCanvas.addEventListener("touchend", () => { view.dragging = false; });

    if (wireChk) wireChk.addEventListener("change", drawCadFrame);

    function drawCadFrame() {
      const item = catalog[view.key];
      if (!item) return;

      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      const cssW = cadCanvas.clientWidth || 720;
      const cssH = Math.max(295, Math.round(cssW * 0.45));
      if (cadCanvas.width !== Math.round(cssW * dpr) || cadCanvas.height !== Math.round(cssH * dpr)) {
        cadCanvas.width = Math.round(cssW * dpr);
        cadCanvas.height = Math.round(cssH * dpr);
      }
      cctx.setTransform(dpr, 0, 0, dpr, 0, 0);

      // Slate engineering blueprint backdrop + subtle grid
      cctx.fillStyle = "#0f172a";
      cctx.fillRect(0, 0, cssW, cssH);
      cctx.strokeStyle = "rgba(51, 65, 85, 0.45)";
      cctx.lineWidth = 0.8;
      for (let gx = 32; gx < cssW; gx += 32) {
        cctx.beginPath(); cctx.moveTo(gx, 0); cctx.lineTo(gx, cssH); cctx.stroke();
      }
      for (let gy = 32; gy < cssH; gy += 32) {
        cctx.beginPath(); cctx.moveTo(0, gy); cctx.lineTo(cssW, gy); cctx.stroke();
      }

      const cy = Math.cos(view.yaw), sy = Math.sin(view.yaw);
      const cp = Math.cos(view.pitch), sp = Math.sin(view.pitch);
      const scale = Math.min(cssW, cssH) * 0.36;
      const cx = cssW * 0.5;
      const czCenter = cssH * 0.52;

      function rotProj(x, y, z) {
        // Rotate around vertical Z/Y to give natural CAD turntable orbit
        const rx = x * cy - y * sy;
        const ry = x * sy + y * cy;
        const rz = z;
        const ry2 = ry * cp - rz * sp;
        const rz2 = ry * sp + rz * cp;
        const persp = 3.6 / (3.6 + ry2 * 0.55);
        return [cx + rx * scale * persp, czCenter - rz2 * scale * persp, ry2, rx, ry2, rz2];
      }

      const flat = item.tris;
      const faces = [];
      const [baseR, baseG, baseB] = hexToRgb(item.color);
      const wireOnly = Boolean(wireChk && wireChk.checked);

      for (let i = 0; i < flat.length; i += 9) {
        const p0 = rotProj(flat[i], flat[i + 1], flat[i + 2]);
        const p1 = rotProj(flat[i + 3], flat[i + 4], flat[i + 5]);
        const p2 = rotProj(flat[i + 6], flat[i + 7], flat[i + 8]);

        // 3D rotated normal for directional key + ambient lighting
        const ux = p1[3] - p0[3], uy = p1[4] - p0[4], uz = p1[5] - p0[5];
        const vx = p2[3] - p0[3], vy = p2[4] - p0[4], vz = p2[5] - p0[5];
        let nx = uy * vz - uz * vy;
        let ny = uz * vx - ux * vz;
        let nz = ux * vy - uy * vx;
        const nLen = Math.hypot(nx, ny, nz) || 1.0;
        nx /= nLen; ny /= nLen; nz /= nLen;

        // Two-sided illumination so STL triangles with mixed winding stay crisp
        const dotKey = Math.abs(nx * 0.45 - ny * 0.65 + nz * 0.61);
        const shade = 0.34 + 0.66 * dotKey;
        const depth = (p0[2] + p1[2] + p2[2]) / 3.0;
        faces.push({ p0, p1, p2, depth, shade });
      }

      // Painter's algorithm: draw farthest faces first (largest depth ry2)
      faces.sort((a, b) => b.depth - a.depth);

      for (let f = 0; f < faces.length; f++) {
        const fc = faces[f];
        cctx.beginPath();
        cctx.moveTo(fc.p0[0], fc.p0[1]);
        cctx.lineTo(fc.p1[0], fc.p1[1]);
        cctx.lineTo(fc.p2[0], fc.p2[1]);
        cctx.closePath();

        if (wireOnly) {
          cctx.strokeStyle = "rgba(110, 231, 183, 0.72)";
          cctx.lineWidth = 0.85;
          cctx.stroke();
        } else {
          const r = Math.min(255, Math.round(baseR * fc.shade + 24));
          const g = Math.min(255, Math.round(baseG * fc.shade + 32));
          const b = Math.min(255, Math.round(baseB * fc.shade + 38));
          cctx.fillStyle = `rgb(${r},${g},${b})`;
          cctx.fill();
          cctx.strokeStyle = "rgba(226, 232, 240, 0.22)";
          cctx.lineWidth = 0.55;
          cctx.stroke();
        }
      }

      // Subtle HUD caption inside blueprint canvas
      cctx.fillStyle = "#fbbf24";
      cctx.font = "700 11px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace";
      cctx.fillText("LIVE 3D MESH PROJECTION · DRAG TO ORBIT", 14, 22);
      cctx.fillStyle = "#94a3b8";
      cctx.font = "11px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace";
      cctx.fillText(item.title, 14, cssH - 14);
    }

    function tickCad() {
      if (spinChk && spinChk.checked && !view.dragging) {
        view.yaw += 0.009;
        drawCadFrame();
      }
      window.requestAnimationFrame(tickCad);
    }

    window.addEventListener("resize", drawCadFrame);
    updateCadReadout();
    drawCadFrame();
    window.requestAnimationFrame(tickCad);
  }
})();
