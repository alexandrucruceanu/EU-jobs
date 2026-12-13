/**
 * modals.js — Country-vs-Country Benchmark Modal & Embeddable Widget Generator Modal (v3.0)
 * Uses native <dialog> with light-dismiss fallback (Modern Web Guidance).
 */

import {
  EU_REGIONS, REGION_FLAG, SECTOR_LABELS,
  escHtml, fmtNum, fmtPay, showToast, translateSector
} from "./wef-data.js";

function wireDialogLightDismiss(dialog) {
  if ("closedBy" in HTMLDialogElement.prototype) return;
  let pressedOut = false;
  const out = (e) => {
    const r = dialog.getBoundingClientRect();
    return e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom;
  };
  dialog.addEventListener("pointerdown", (e) => { pressedOut = out(e); });
  dialog.addEventListener("pointerup", (e) => { if (pressedOut && out(e)) dialog.close(); });
}

export function initCompareModal({ getDict }) {
  const dialog = document.getElementById("compareDialog");
  const selA = document.getElementById("compareSelectA");
  const selB = document.getElementById("compareSelectB");
  const kpiGrid = document.getElementById("compareKpiGrid");
  const sectorBody = document.getElementById("compareSectorBody");
  const cardCanvas = document.getElementById("compareCardCanvas");

  wireDialogLightDismiss(dialog);

  const optsHtml = EU_REGIONS.map(r => `<option value="${r.code}">${r.flag} ${r.en}</option>`).join("");
  selA.innerHTML = optsHtml;
  selB.innerHTML = optsHtml;
  selA.value = "es";
  selB.value = "de";

  const cache = {};
  async function loadCountry(code) {
    if (cache[code]) return cache[code];
    const arr = await fetch(`data_${code}.json`).then(r => r.json());
    cache[code] = arr;
    return arr;
  }

  function summarize(arr) {
    let jobs = 0, wPay = 0, wExp = 0, expJobs = 0, wagesRisk = 0;
    const bySec = {};
    for (const d of arr) {
      const j = d.jobs || 0;
      jobs += j;
      if (d.pay != null) wPay += d.pay * j;
      if (d.exposure != null) { wExp += d.exposure * j; expJobs += j; }
      if (d.exposure >= 7 && d.pay != null) wagesRisk += d.pay * j;
      if (!bySec[d.category]) bySec[d.category] = { wPay: 0, jobs: 0 };
      if (d.pay != null) { bySec[d.category].wPay += d.pay * j; bySec[d.category].jobs += j; }
    }
    const secAvg = {};
    for (const [k, v] of Object.entries(bySec)) secAvg[k] = v.jobs ? v.wPay / v.jobs : 0;
    return {
      jobs,
      avgPay: jobs ? wPay / jobs : 0,
      avgExp: expJobs ? wExp / expJobs : 0,
      wagesRiskB: wagesRisk / 1e9,
      secAvg
    };
  }

  async function renderComparison() {
    const dict = getDict();
    const _t = (k, fb) => (dict && dict[k]) || fb || k;
    const cA = selA.value, cB = selB.value;
    const [dA, dB] = await Promise.all([loadCountry(cA), loadCountry(cB)]);
    const sA = summarize(dA), sB = summarize(dB);
    const nA = `${REGION_FLAG[cA]} ${cA.toUpperCase()}`;
    const nB = `${REGION_FLAG[cB]} ${cB.toUpperCase()}`;

    const payDiffPct = sA.avgPay ? Math.round(((sB.avgPay - sA.avgPay) / sA.avgPay) * 100) : 0;
    kpiGrid.innerHTML = [
      { lbl: _t("compare_metric_workforce", "Total Workforce"), a: fmtNum(sA.jobs), b: fmtNum(sB.jobs) },
      { lbl: _t("compare_metric_salary", "Avg. Annual Pay"), a: fmtPay(sA.avgPay), b: fmtPay(sB.avgPay), tag: `${payDiffPct >= 0 ? "+" : ""}${payDiffPct}%` },
      { lbl: _t("compare_metric_exposure", "Avg. AI Exposure"), a: sA.avgExp.toFixed(1) + "/10", b: sB.avgExp.toFixed(1) + "/10" },
      { lbl: _t("compare_metric_wages_exposed", "Wages at AI Risk"), a: `€${sA.wagesRiskB.toFixed(0)}B`, b: `€${sB.wagesRiskB.toFixed(0)}B` }
    ].map(k => `<div class="compare-kpi-card">
      <div style="font-size:11px;color:var(--fg2);margin-bottom:6px;">${escHtml(k.lbl)}</div>
      <div style="display:flex;justify-content:space-between;font-size:14px;font-weight:750;">
        <span style="color:var(--accent);">${nA}: ${k.a}</span>
      </div>
      <div style="display:flex;justify-content:space-between;font-size:14px;font-weight:750;margin-top:3px;">
        <span style="color:var(--purple);">${nB}: ${k.b}</span>
        ${k.tag ? `<span style="color:var(--green);font-size:12px;">${k.tag}</span>` : ""}
      </div>
    </div>`).join("");

    const sectors = Object.keys(SECTOR_LABELS);
    sectorBody.innerHTML = sectors.map(sec => {
      const pA = sA.secAvg[sec] || 0, pB = sB.secAvg[sec] || 0;
      const pct = pA ? Math.round(((pB - pA) / pA) * 100) : 0;
      return `<tr>
        <td>${escHtml(translateSector(sec, dict))}</td>
        <td class="num-cell">${fmtPay(pA)}</td>
        <td class="num-cell">${fmtPay(pB)}</td>
        <td class="num-cell" style="color:${pct >= 0 ? "var(--green)" : "var(--red)"};">${pct >= 0 ? "+" : ""}${pct}%</td>
      </tr>`;
    }).join("");

    // Render 1200x630 share card
    cardCanvas.width = 1200; cardCanvas.height = 630;
    const ctx = cardCanvas.getContext("2d");
    const g = ctx.createLinearGradient(0, 0, 1200, 630);
    g.addColorStop(0, "#0a0a12"); g.addColorStop(1, "#12172b");
    ctx.fillStyle = g; ctx.fillRect(0, 0, 1200, 630);
    ctx.fillStyle = "#3b82f6"; ctx.fillRect(0, 0, 600, 6);
    ctx.fillStyle = "#a855f7"; ctx.fillRect(600, 0, 600, 6);
    ctx.fillStyle = "#ffffff"; ctx.font = "800 38px -apple-system, system-ui, sans-serif";
    ctx.fillText(`EU-JOBS BENCHMARK: ${nA}  vs  ${nB}`, 52, 86);
    ctx.fillStyle = "#94a3b8"; ctx.font = "500 18px -apple-system, system-ui, sans-serif";
    ctx.fillText("Official Eurostat Employment, Weighted Median Annual Pay & AI Exposure", 52, 122);

    const drawBox = (x, title, st, col) => {
      ctx.fillStyle = "rgba(255,255,255,0.05)";
      ctx.strokeStyle = col; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.roundRect(x, 164, 530, 360, 12); ctx.fill(); ctx.stroke();
      ctx.fillStyle = col; ctx.font = "800 30px -apple-system, system-ui, sans-serif";
      ctx.fillText(title, x + 28, 220);
      ctx.fillStyle = "#ffffff"; ctx.font = "700 44px -apple-system, system-ui, sans-serif";
      ctx.fillText(fmtPay(st.avgPay) + " / yr", x + 28, 296);
      ctx.fillStyle = "#cbd5e1"; ctx.font = "600 22px -apple-system, system-ui, sans-serif";
      ctx.fillText(`Workforce: ${fmtNum(st.jobs)}`, x + 28, 360);
      ctx.fillText(`Avg. AI Exposure: ${st.avgExp.toFixed(1)} / 10`, x + 28, 404);
      ctx.fillText(`Wages at AI Risk: €${st.wagesRiskB.toFixed(0)}B`, x + 28, 448);
    };
    drawBox(52, nA, sA, "#3b82f6");
    drawBox(618, nB, sB, "#a855f7");
    ctx.fillStyle = "#64748b"; ctx.font = "600 16px -apple-system, system-ui, sans-serif";
    ctx.fillText("eu-jobs.alexandrucruceanu.com/?compare=1", 52, 586);
  }

  selA.addEventListener("change", renderComparison);
  selB.addEventListener("change", renderComparison);
  document.getElementById("btnSwapCompare").addEventListener("click", () => {
    const tmp = selA.value; selA.value = selB.value; selB.value = tmp;
    renderComparison();
  });
  document.getElementById("btnCompareDownload").addEventListener("click", () => {
    const a = document.createElement("a");
    a.download = `eu-jobs-compare-${selA.value}-vs-${selB.value}.png`;
    a.href = cardCanvas.toDataURL("image/png");
    a.click();
  });
  document.getElementById("btnCloseCompare").addEventListener("click", () => dialog.close());

  return {
    open(countryA, countryB) {
      if (countryA) selA.value = countryA;
      if (countryB) selB.value = countryB;
      dialog.showModal();
      renderComparison();
    }
  };
}

export function initEmbedModal({ getRegion, getView, getLayer }) {
  const dialog = document.getElementById("embedDialog");
  const regSel = document.getElementById("embedRegionSel");
  const viewSel = document.getElementById("embedViewSel");
  const layerSel = document.getElementById("embedLayerSel");
  const themeSel = document.getElementById("embedThemeSel");
  const codeBox = document.getElementById("embedCodeBox");
  const iframe = document.getElementById("embedPreviewFrame");

  wireDialogLightDismiss(dialog);
  regSel.innerHTML = EU_REGIONS.map(r => `<option value="${r.code}">${r.flag} ${r.en}</option>`).join("");

  function updateEmbed() {
    const src = `https://eu-jobs.alexandrucruceanu.com/embed.html?region=${regSel.value}&view=${viewSel.value}&layer=${layerSel.value}&theme=${themeSel.value}`;
    codeBox.value = `<iframe src="${src}" width="100%" height="620" style="border:1px solid #222;border-radius:8px;" title="EU-jobs Interactive Visualizer" loading="lazy"></iframe>`;
    iframe.src = `embed.html?region=${regSel.value}&view=${viewSel.value}&layer=${layerSel.value}&theme=${themeSel.value}`;
  }

  [regSel, viewSel, layerSel, themeSel].forEach(el => el.addEventListener("change", updateEmbed));
  document.getElementById("btnCopyEmbed").addEventListener("click", () => {
    navigator.clipboard?.writeText(codeBox.value).then(() => showToast("Embed code copied!"));
  });
  document.getElementById("btnCloseEmbed").addEventListener("click", () => dialog.close());

  return {
    open() {
      regSel.value = getRegion();
      viewSel.value = getView() === "matrix" ? "matrix" : "treemap";
      layerSel.value = getLayer();
      themeSel.value = document.documentElement.getAttribute("data-theme") || "dark";
      dialog.showModal();
      updateEmbed();
    }
  };
}
