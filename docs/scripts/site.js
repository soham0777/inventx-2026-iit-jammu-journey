/* Progressive-enhancement scripts for InventX 2026 Open Archive */
(function () {
  "use strict";

  // 1. Timeline Week/Stage Filter (Index Page)
  const filterBtns = document.querySelectorAll("[data-filter-stage]");
  const timelineEntries = document.querySelectorAll("[data-stage]");

  if (filterBtns.length && timelineEntries.length) {
    filterBtns.forEach((btn) => {
      btn.addEventListener("click", () => {
        const target = btn.getAttribute("data-filter-stage");
        filterBtns.forEach((b) => {
          b.classList.remove("is-active");
          b.setAttribute("aria-pressed", "false");
        });
        btn.classList.add("is-active");
        btn.setAttribute("aria-pressed", "true");

        timelineEntries.forEach((item) => {
          const stages = (item.getAttribute("data-stage") || "").split(/\s+/);
          if (target === "all" || stages.includes(target)) {
            item.classList.remove("is-hidden");
          } else {
            item.classList.add("is-hidden");
          }
        });
      });
    });
  }

  // 2. Interactive Optical Vertex Distance Compensation Calculator (Case Study Page)
  const rxSlider = document.getElementById("calc-rx");
  const specVdSlider = document.getElementById("calc-spec-vd");
  const helmetVdSlider = document.getElementById("calc-helmet-vd");

  if (rxSlider && specVdSlider && helmetVdSlider) {
    const outRxVal = document.getElementById("val-rx");
    const outSpecVd = document.getElementById("val-spec-vd");
    const outHelmetVd = document.getElementById("val-helmet-vd");
    const outFc = document.getElementById("res-fc");
    const outFh = document.getElementById("res-fh");
    const outDelta = document.getElementById("res-delta");
    const outVerdict = document.getElementById("res-verdict");

    function updateOptics() {
      const Fs = parseFloat(rxSlider.value);
      const dsMm = parseFloat(specVdSlider.value);
      const dhMm = parseFloat(helmetVdSlider.value);
      const ds = dsMm / 1000.0;
      const dh = dhMm / 1000.0;

      outRxVal.textContent = (Fs >= 0 ? "+" : "") + Fs.toFixed(2) + " D";
      outSpecVd.textContent = dsMm.toFixed(0) + " mm";
      outHelmetVd.textContent = dhMm.toFixed(0) + " mm";

      const denomCornea = 1.0 - ds * Fs;
      if (Math.abs(denomCornea) < 1e-4) {
        outFc.textContent = "Singularity";
        outFh.textContent = "Out of range";
        outDelta.textContent = "—";
        outVerdict.textContent = "Optical denominator near zero.";
        return;
      }

      const Fc = Fs / denomCornea;
      const denomHelmet = 1.0 + (dh - ds) * Fs;
      if (Math.abs(denomHelmet) < 1e-4) {
        outFc.textContent = (Fc >= 0 ? "+" : "") + Fc.toFixed(2) + " D";
        outFh.textContent = "Singularity";
        outDelta.textContent = "—";
        outVerdict.textContent = "Vertex distance exceeds lens focal point.";
        return;
      }

      const Fh = Fs / denomHelmet;
      const absErr = Math.abs(Fh - Fs);

      outFc.textContent = (Fc >= 0 ? "+" : "") + Fc.toFixed(2) + " D";
      outFh.textContent = (Fh >= 0 ? "+" : "") + Fh.toFixed(2) + " D";
      outDelta.textContent = absErr.toFixed(2) + " D";

      if (absErr <= 0.25) {
        outVerdict.textContent = "Within ±0.25 D tolerance step";
      } else {
        outVerdict.textContent = "Compensation required (" + Math.round(absErr / 0.25) + "× clinical steps off)";
      }
    }

    [rxSlider, specVdSlider, helmetVdSlider].forEach((el) => {
      el.addEventListener("input", updateOptics);
    });
    updateOptics();
  }

  // 3. Persistent Student Packing Checklist + Quick Search (Handbook Page)
  const checkInputs = document.querySelectorAll("[data-checklist-id]");
  if (checkInputs.length) {
    checkInputs.forEach((box) => {
      const id = "invx_chk_" + box.getAttribute("data-checklist-id");
      try {
        if (window.localStorage && localStorage.getItem(id) === "1") {
          box.checked = true;
          box.closest(".check-item")?.classList.add("is-checked");
        }
      } catch (e) { /* Ignore restricted storage */ }

      box.addEventListener("change", () => {
        const parent = box.closest(".check-item");
        if (box.checked) {
          parent?.classList.add("is-checked");
        } else {
          parent?.classList.remove("is-checked");
        }
        try {
          if (window.localStorage) {
            localStorage.setItem(id, box.checked ? "1" : "0");
          }
        } catch (e) { /* Ignore */ }
      });
    });
  }

  const searchInput = document.getElementById("handbook-search");
  if (searchInput) {
    const searchable = document.querySelectorAll("[data-searchable]");
    searchInput.addEventListener("input", () => {
      const q = searchInput.value.trim().toLowerCase();
      searchable.forEach((sec) => {
        const txt = sec.textContent.toLowerCase();
        sec.style.display = (!q || txt.includes(q)) ? "" : "none";
      });
    });
  }

  // 4. Subtle Top Editorial Reading Progress Bar
  const progressEl = document.createElement("div");
  progressEl.className = "reading-progress";
  progressEl.setAttribute("aria-hidden", "true");
  document.body.prepend(progressEl);

  function updateScrollProgress() {
    const docEl = document.documentElement;
    const scrollTop = window.scrollY || docEl.scrollTop || 0;
    const maxScroll = Math.max(1, docEl.scrollHeight - window.innerHeight);
    const pct = Math.min(100, Math.max(0, (scrollTop / maxScroll) * 100));
    progressEl.style.width = pct.toFixed(1) + "%";
  }
  window.addEventListener("scroll", updateScrollProgress, { passive: true });
  updateScrollProgress();

  // 5. 1-Click Copy Markdown Template Buttons (Handbook Page)
  const copyBtns = document.querySelectorAll("[data-copy-target]");
  if (copyBtns.length) {
    copyBtns.forEach((btn) => {
      const defaultLabel = btn.textContent;
      btn.addEventListener("click", () => {
        const targetId = btn.getAttribute("data-copy-target");
        const codeEl = targetId ? document.getElementById(targetId) : null;
        if (!codeEl) return;
        const text = codeEl.textContent || "";

        function showCopied() {
          btn.classList.add("is-copied");
          btn.textContent = "✓ Copied Markdown";
          setTimeout(() => {
            btn.classList.remove("is-copied");
            btn.textContent = defaultLabel;
          }, 2200);
        }

        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(text).then(showCopied).catch(() => fallbackCopy(text, showCopied));
        } else {
          fallbackCopy(text, showCopied);
        }
      });
    });
  }

  function fallbackCopy(text, onDone) {
    const ta = document.createElement("textarea");
    ta.value = text;
    ta.setAttribute("readonly", "");
    ta.style.position = "fixed";
    ta.style.opacity = "0";
    document.body.appendChild(ta);
    ta.select();
    try {
      document.execCommand("copy");
      onDone();
    } catch (e) { /* Ignore */ }
    document.body.removeChild(ta);
  }
})();
