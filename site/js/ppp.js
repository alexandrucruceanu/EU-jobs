/**
 * ppp.js — EU Relocation & Purchasing Power (PPP) Salary Simulator (v3.0)
 * Crosses all 436 x 27 national Eurostat salaries (data_pay_matrix.json)
 * with live Eurostat 2024 Price Level Indices (data_ppp.json, EU27 = 100).
 */

import { initShell } from "./shell.js";
import {
  EU_REGIONS, REGION_FLAG, escHtml, fmtPay, getBestLanguage, translateJobTitle
} from "./wef-data.js";

window.__i18n = {};
let payMatrix = null;
let pppData = null;
let mapPaths = null;

const params = new URLSearchParams(window.location.search);
let currentLang = (params.get("lang") || getBestLanguage()).toLowerCase();
let baseCountry = (params.get("base") || "es").toLowerCase();
if (baseCountry === "eu") baseCountry = "es";
let selectedJobCode = params.get("job") || "2512"; // Default: Software developers
let activeMode = params.get("mode") === "nominal" ? "nominal" : "ppp";
let customSalary = parseInt(params.get("salary") || "", 10) || 0;

const _t = (k, fb) => (window.__i18n && window.__i18n[k]) || fb || k;

const shell = initShell({
  activePage: "ppp",
  showRegion: false,
  initialRegion: baseCountry,
  initialLang: currentLang,
  onLangChange: (lang) => { loadLanguage(lang); syncUrl(); },
  onThemeChange: () => { renderMap(); },
  onExportPng: exportPppCardPng
});

function countryLabel(code) {
  const raw = _t("region_" + code, code.toUpperCase());
  return raw.replace(/\s*\([A-Z]{2}\)$/, "");
}

function pppColor(t) {
  // Amber (low) -> Blue (mid) -> Emerald Green (high)
  t = Math.max(0, Math.min(1, t));
  if (t < 0.5) {
    const s = t / 0.5;
    const r = Math.round(234 + (59 - 234) * s);
    const g = Math.round(179 + (130 - 179) * s);
    const b = Math.round(8 + (246 - 8) * s);
    return `rgb(${r},${g},${b})`;
  }
  const s = (t - 0.5) / 0.5;
  const r = Math.round(59 + (16 - 59) * s);
  const g = Math.round(130 + (185 - 130) * s);
  const b = Math.round(246 + (129 - 246) * s);
  return `rgb(${r},${g},${b})`;
}

function computeRows() {
  if (!payMatrix || !pppData) return [];
  const job = payMatrix.jobs[selectedJobCode] || Object.values(payMatrix.jobs)[0];
  const countries = payMatrix.countries;
  const pliMap = pppData.pli || {};

  const rows = countries.map((code, idx) => {
    const medianNominal = job.p[idx] || 0;
    const nominal = (code === baseCountry && customSalary > 0) ? customSalary : medianNominal;
    const pli = pliMap[code] || 100;
    const realPpp = Math.round(nominal * (100 / pli));
    return { code, nominal, medianNominal, pli, realPpp, neededPay: 0 };
  });

  const baseRow = rows.find(r => r.code === baseCountry) || rows[0];
  const baseVal = activeMode === "ppp" ? baseRow.realPpp : baseRow.nominal;

  rows.forEach(r => {
    const val = activeMode === "ppp" ? r.realPpp : r.nominal;
    r.deltaPct = baseVal ? Math.round(((val - baseVal) / baseVal) * 100) : 0;
    if (customSalary > 0 && baseRow.pli) {
      r.neededPay = Math.round(customSalary * (r.pli / baseRow.pli));
    }
  });

  rows.sort((a, b) => activeMode === "ppp" ? (b.realPpp - a.realPpp) : (b.nominal - a.nominal));
  return rows;
}

function populateControls() {
  const jobSel = document.getElementById("pppJobSelect");
  const baseSel = document.getElementById("pppBaseSelect");
  if (!payMatrix) return;

  const entries = Object.entries(payMatrix.jobs).map(([code, obj]) => ({
    code,
    label: translateJobTitle(obj.t, window.__i18n)
  })).sort((a, b) => a.label.localeCompare(b.label));

  jobSel.innerHTML = entries.map(e =>
    `<option value="${escHtml(e.code)}">${escHtml(e.label)} · ISCO ${escHtml(e.code)}</option>`
  ).join("");
  if (payMatrix.jobs[selectedJobCode]) jobSel.value = selectedJobCode;
  else { selectedJobCode = entries[0].code; jobSel.value = selectedJobCode; }

  const countriesOnly = EU_REGIONS.filter(r => r.code !== "eu");
  baseSel.innerHTML = countriesOnly.map(r =>
    `<option value="${r.code}">${r.flag} ${escHtml(countryLabel(r.code))}</option>`
  ).join("");
  baseSel.value = baseCountry;
}

function renderSummaryKpis(rows) {
  if (!rows.length) return;
  const baseRow = rows.find(r => r.code === baseCountry) || rows[0];
  const topPpp = [...rows].sort((a, b) => b.realPpp - a.realPpp)[0];
  const topNom = [...rows].sort((a, b) => b.nominal - a.nominal)[0];

  const topPppDelta = baseRow.realPpp ? Math.round(((topPpp.realPpp - baseRow.realPpp) / baseRow.realPpp) * 100) : 0;

  document.getElementById("kpiBaseVal").textContent = `${REGION_FLAG[baseRow.code]} ${fmtPay(baseRow.realPpp)} PPP`;
  document.getElementById("kpiBaseSub").textContent = `${countryLabel(baseRow.code)} · ${fmtPay(baseRow.nominal)} nominal · PLI ${baseRow.pli}`;

  document.getElementById("kpiBestPppVal").textContent = `${REGION_FLAG[topPpp.code]} ${fmtPay(topPpp.realPpp)}`;
  document.getElementById("kpiBestPppSub").textContent = `${countryLabel(topPpp.code)} (${topPppDelta >= 0 ? "+" : ""}${topPppDelta}% ${_t("ppp_vs_base", "vs Base")} · PLI ${topPpp.pli})`;

  document.getElementById("kpiTopNomVal").textContent = `${REGION_FLAG[topNom.code]} ${fmtPay(topNom.nominal)}`;
  document.getElementById("kpiTopNomSub").textContent = `${countryLabel(topNom.code)} → ${fmtPay(topNom.realPpp)} PPP (PLI ${topNom.pli})`;
}

function renderMap() {
  if (!mapPaths || !payMatrix || !pppData) return;
  const rows = computeRows();
  const byCode = Object.fromEntries(rows.map(r => [r.code, r]));
  const vals = rows.map(r => activeMode === "ppp" ? r.realPpp : r.nominal);
  const minV = Math.min(...vals), maxV = Math.max(...vals);
  const minEl = document.getElementById("pppMapMin");
  const maxEl = document.getElementById("pppMapMax");
  if (minEl) minEl.textContent = "€" + Math.round(minV / 1000) + "K";
  if (maxEl) maxEl.textContent = "€" + Math.round(maxV / 1000) + "K";

  const svg = document.getElementById("pppMapSvg");
  svg.setAttribute("viewBox", `0 0 ${mapPaths.width || 800} ${mapPaths.height || 660}`);
  svg.innerHTML = "";

  const isLight = document.documentElement.getAttribute("data-theme") === "light";

  if (mapPaths.context) {
    for (const d of Object.values(mapPaths.context)) {
      const p = document.createElementNS("http://www.w3.org/2000/svg", "path");
      p.setAttribute("d", d);
      p.setAttribute("fill", isLight ? "#e2e8f0" : "#151521");
      p.setAttribute("stroke", isLight ? "#cbd5e1" : "#1f1f2e");
      p.setAttribute("stroke-width", "0.6");
      svg.appendChild(p);
    }
  }

  const tooltip = document.getElementById("pppTooltip");
  const bindHover = (el, code) => {
    const r = byCode[code];
    if (!r) return;
    el.addEventListener("mouseenter", () => {
      tooltip.innerHTML = `
        <div style="font-weight:750;font-size:13.5px;margin-bottom:4px;">${REGION_FLAG[code]} ${escHtml(countryLabel(code))}</div>
        <div style="font-size:12px;color:var(--fg2);">${fmtPay(r.nominal)} nominal · <strong style="color:var(--green);">${fmtPay(r.realPpp)} PPP</strong></div>
        <div style="font-size:11.5px;margin-top:4px;display:flex;gap:8px;align-items:center;">
          <span style="padding:2px 7px;border-radius:6px;font-weight:700;background:${r.deltaPct >= 0 ? "var(--green-soft)" : "var(--amber-soft)"};color:${r.deltaPct >= 0 ? "var(--green)" : "var(--amber)"};">
            ${code === baseCountry ? escHtml(_t("ppp_base_tag", "Base")) : `${r.deltaPct >= 0 ? "+" : ""}${r.deltaPct}% ${escHtml(_t("ppp_vs_base", "vs Base"))}`}
          </span>
          <span style="color:var(--fg2);">PLI ${r.pli}</span>
        </div>`;
      tooltip.classList.add("visible");
    });
    el.addEventListener("mousemove", (e) => {
      tooltip.style.left = Math.min(window.innerWidth - 260, e.clientX + 14) + "px";
      tooltip.style.top = Math.min(window.innerHeight - 130, e.clientY + 14) + "px";
    });
    el.addEventListener("mouseleave", () => tooltip.classList.remove("visible"));
    el.addEventListener("click", () => {
      baseCountry = code;
      document.getElementById("pppBaseSelect").value = code;
      renderAll();
      syncUrl();
    });
  };

  for (const [code, d] of Object.entries(mapPaths.eu)) {
    const r = byCode[code];
    const v = r ? (activeMode === "ppp" ? r.realPpp : r.nominal) : minV;
    const t = maxV > minV ? (v - minV) / (maxV - minV) : 0.5;
    const path = document.createElementNS("http://www.w3.org/2000/svg", "path");
    path.setAttribute("d", d);
    path.setAttribute("class", "ppp-country");
    path.setAttribute("fill", pppColor(t));
    path.setAttribute("stroke", code === baseCountry ? "#ffffff" : (isLight ? "#ffffff" : "#0a0a0f"));
    path.setAttribute("stroke-width", code === baseCountry ? "2.4" : "0.9");
    bindHover(path, code);
    svg.appendChild(path);
  }

  // Malta marker
  if (!mapPaths.eu.mt && byCode.mt) {
    const r = byCode.mt;
    const t = maxV > minV ? ((activeMode === "ppp" ? r.realPpp : r.nominal) - minV) / (maxV - minV) : 0.5;
    const circ = document.createElementNS("http://www.w3.org/2000/svg", "circle");
    circ.setAttribute("cx", "548"); circ.setAttribute("cy", "615"); circ.setAttribute("r", "5.5");
    circ.setAttribute("class", "ppp-country");
    circ.setAttribute("fill", pppColor(t));
    circ.setAttribute("stroke", baseCountry === "mt" ? "#ffffff" : "#0a0a0f");
    circ.setAttribute("stroke-width", baseCountry === "mt" ? "2" : "0.9");
    bindHover(circ, "mt");
    svg.appendChild(circ);
  }
}

function renderBars(rows) {
  const maxBar = Math.max(...rows.map(r => Math.max(r.nominal, r.realPpp)), 1);
  const container = document.getElementById("pppBarsList");

  container.innerHTML = rows.map(r => {
    const isBase = r.code === baseCountry;
    const nomPct = Math.max(4, Math.round((r.nominal / maxBar) * 100));
    const pppPct = Math.max(4, Math.round((r.realPpp / maxBar) * 100));
    const deltaText = isBase
      ? _t("ppp_base_tag", "Base")
      : `${r.deltaPct >= 0 ? "+" : ""}${r.deltaPct}% ${_t("ppp_vs_base", "vs Base")}`;
    const badgeCls = isBase ? "base" : (r.deltaPct >= 0 ? "pos" : "neg");

    const equivLine = (customSalary > 0 && !isBase && r.neededPay > 0)
      ? `<div class="ppp-equiv-note">${escHtml(_t("ppp_needed_tag", "Equivalent to keep your lifestyle"))}: ${fmtPay(r.neededPay)}</div>`
      : "";

    return `<div class="ppp-row ${isBase ? "is-base" : ""}" data-code="${r.code}">
      <div class="ppp-row-meta">
        <div class="ppp-country-name">${REGION_FLAG[r.code]} <span>${escHtml(countryLabel(r.code))}</span> <span class="pli-chip">PLI ${r.pli}</span></div>
        <div class="ppp-row-nums">Nominal ${fmtPay(r.nominal)} · <strong style="color:var(--green);">PPP ${fmtPay(r.realPpp)}</strong></div>
        ${equivLine}
      </div>
      <div class="ppp-dual-bars">
        <div class="ppp-bar-line"><div class="ppp-bar nom" style="width:${nomPct}%"></div></div>
        <div class="ppp-bar-line"><div class="ppp-bar ppp" style="width:${pppPct}%"></div></div>
      </div>
      <span class="ppp-delta-pill ${badgeCls}">${escHtml(deltaText)}</span>
    </div>`;
  }).join("");

  container.querySelectorAll(".ppp-row").forEach(row => {
    row.addEventListener("click", () => {
      baseCountry = row.dataset.code;
      document.getElementById("pppBaseSelect").value = baseCountry;
      renderAll();
      syncUrl();
    });
  });
}

function renderAll() {
  const rows = computeRows();
  renderSummaryKpis(rows);
  renderMap();
  renderBars(rows);
}

function exportPppCardPng() {
  const rows = computeRows();
  if (!rows.length) return;
  const job = payMatrix.jobs[selectedJobCode];
  const jobTitle = translateJobTitle(job.t, window.__i18n);
  const c = document.createElement("canvas");
  c.width = 1200; c.height = 630;
  const ctx = c.getContext("2d");

  const bg = ctx.createLinearGradient(0, 0, 1200, 630);
  bg.addColorStop(0, "#0a0a12"); bg.addColorStop(1, "#11192e");
  ctx.fillStyle = bg; ctx.fillRect(0, 0, 1200, 630);
  ctx.fillStyle = "#3b82f6"; ctx.fillRect(0, 0, 600, 6);
  ctx.fillStyle = "#10b981"; ctx.fillRect(600, 0, 600, 6);

  ctx.fillStyle = "#60a5fa";
  ctx.font = "700 15px -apple-system, system-ui, sans-serif";
  ctx.fillText(`EU-JOBS · EUROSTAT PURCHASING POWER (PPP) SALARY SIMULATOR · BASE: ${countryLabel(baseCountry).toUpperCase()}`, 48, 54);

  ctx.fillStyle = "#ffffff";
  ctx.font = "800 34px -apple-system, system-ui, sans-serif";
  ctx.fillText(`${jobTitle.slice(0, 48)} (ISCO ${selectedJobCode})`, 48, 102);

  // Pick top 6 + base country if not in top 6
  const topList = rows.slice(0, 7);
  if (!topList.some(r => r.code === baseCountry)) {
    const b = rows.find(r => r.code === baseCountry);
    if (b) topList[6] = b;
  }
  const maxBar = Math.max(...topList.map(r => Math.max(r.nominal, r.realPpp)), 1);

  topList.forEach((r, i) => {
    const y = 148 + i * 60;
    ctx.fillStyle = r.code === baseCountry ? "#fbbf24" : "#e2e8f0";
    ctx.font = "700 16px -apple-system, system-ui, sans-serif";
    ctx.fillText(`${REGION_FLAG[r.code]} ${countryLabel(r.code)}`, 48, y + 18);

    ctx.fillStyle = "#94a3b8";
    ctx.font = "500 13px -apple-system, system-ui, sans-serif";
    ctx.fillText(`Nominal ${fmtPay(r.nominal)}  ·  PPP ${fmtPay(r.realPpp)} (PLI ${r.pli})`, 48, y + 38);

    const bx = 390, bw = 610;
    ctx.fillStyle = "rgba(255,255,255,0.06)";
    ctx.beginPath(); ctx.roundRect(bx, y + 4, bw, 13, 6); ctx.fill();
    ctx.fillStyle = "#3b82f6";
    ctx.beginPath(); ctx.roundRect(bx, y + 4, Math.max(16, (r.nominal / maxBar) * bw), 13, 6); ctx.fill();

    ctx.fillStyle = "rgba(255,255,255,0.06)";
    ctx.beginPath(); ctx.roundRect(bx, y + 23, bw, 13, 6); ctx.fill();
    ctx.fillStyle = "#10b981";
    ctx.beginPath(); ctx.roundRect(bx, y + 23, Math.max(16, (r.realPpp / maxBar) * bw), 13, 6); ctx.fill();

    ctx.fillStyle = r.code === baseCountry ? "#fbbf24" : (r.deltaPct >= 0 ? "#34d399" : "#f59e0b");
    ctx.font = "700 15px -apple-system, system-ui, sans-serif";
    const dStr = r.code === baseCountry ? "BASE" : `${r.deltaPct >= 0 ? "+" : ""}${r.deltaPct}%`;
    ctx.fillText(dStr, 1030, y + 26);
  });

  ctx.fillStyle = "#64748b";
  ctx.font = "600 14px -apple-system, system-ui, sans-serif";
  ctx.fillText("Blue = Nominal € · Green = Real Cost-of-Living Adjusted PPP € · eu-jobs.alexandrucruceanu.com/ppp.html", 48, 594);

  const a = document.createElement("a");
  a.download = `eu-jobs-ppp-${selectedJobCode}-${baseCountry}.png`;
  a.href = c.toDataURL("image/png");
  a.click();
}

function syncUrl() {
  const url = new URL(window.location.href);
  url.searchParams.set("job", selectedJobCode);
  url.searchParams.set("base", baseCountry);
  url.searchParams.set("mode", activeMode);
  url.searchParams.set("lang", currentLang);
  if (customSalary > 0) url.searchParams.set("salary", String(customSalary));
  else url.searchParams.delete("salary");
  window.history.replaceState({}, "", url.toString());
}

function applyTranslations() {
  document.documentElement.lang = currentLang;
  if (window.__i18n.ppp_page_title) document.title = window.__i18n.ppp_page_title;
  document.querySelectorAll("[data-i18n]").forEach(el => {
    const k = el.getAttribute("data-i18n");
    if (window.__i18n[k]) el.textContent = window.__i18n[k];
  });
  const salInp = document.getElementById("pppCustomSalary");
  if (salInp && window.__i18n.ppp_custom_placeholder) {
    salInp.placeholder = window.__i18n.ppp_custom_placeholder;
  }
  if (shell) shell.applyTranslations(window.__i18n);
  if (window.updateFunnyFooter) window.updateFunnyFooter();
  if (payMatrix) { populateControls(); renderAll(); }
}

async function loadLanguage(lang) {
  currentLang = lang;
  window.__i18n = await fetch(`i18n/${lang}.json?v=3.1.0`).then(r => r.json());
  applyTranslations();
}

// Event listeners
const salInputEl = document.getElementById("pppCustomSalary");
if (customSalary > 0) salInputEl.value = String(customSalary);
salInputEl.addEventListener("input", (e) => {
  const v = parseInt(e.target.value, 10);
  customSalary = (Number.isFinite(v) && v >= 5000 && v <= 500000) ? v : 0;
  renderAll();
  syncUrl();
});
document.getElementById("pppJobSelect").addEventListener("change", (e) => {
  selectedJobCode = e.target.value;
  renderAll();
  syncUrl();
});
document.getElementById("pppBaseSelect").addEventListener("change", (e) => {
  baseCountry = e.target.value;
  renderAll();
  syncUrl();
});
const btnNom = document.getElementById("btnModeNominal");
const btnPpp = document.getElementById("btnModePpp");
function setMode(m) {
  activeMode = m;
  btnNom.classList.toggle("active", m === "nominal");
  btnPpp.classList.toggle("active", m === "ppp");
  renderAll();
  syncUrl();
}
btnNom.addEventListener("click", () => setMode("nominal"));
btnPpp.addEventListener("click", () => setMode("ppp"));
document.getElementById("btnDownloadPppCard").addEventListener("click", exportPppCardPng);

// Boot
btnNom.classList.toggle("active", activeMode === "nominal");
btnPpp.classList.toggle("active", activeMode === "ppp");

Promise.all([
  loadLanguage(currentLang),
  fetch("data_pay_matrix.json").then(r => r.json()),
  fetch("data_ppp.json").then(r => r.json()),
  fetch("eu_map_paths.json").then(r => r.json())
]).then(([, matrix, ppp, paths]) => {
  payMatrix = matrix;
  pppData = ppp;
  mapPaths = paths;
  populateControls();
  renderAll();
});
