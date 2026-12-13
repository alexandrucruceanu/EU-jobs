/**
 * explorer.js — Main ES Module Orchestrator for EU-jobs v3.0 Explorer (site/index.html)
 * Coordinates Unified Shell, Treemap, Scatter Matrix, Sortable Data Table/CSV,
 * Faceted Filters (Sector, Education, WEF 2032, Min Exposure), Live Rankings,
 * ESCO Detail Drawer, AI Career Coach v2, Country Compare, and Embed Widget.
 */

import {
  EDU_GROUPS, EDU_LEVELS, OUTLOOK_TIERS, PAY_BANDS,
  eduColor, exposureColor, greenRedCSS, outlookColor, payColor
} from "./colors.js";
import { computeLayout, drawCanvasScene } from "./canvas-views.js";
import { createTableView } from "./table-view.js";
import { initCareerCoach } from "./coach.js";
import { initCompareModal, initEmbedModal } from "./modals.js";
import { initShell } from "./shell.js";
import {
  SECTOR_LABELS, WEF_2032_GROUPS, escHtml, fmtNum, fmtPay,
  getBestLanguage, getWefTag, showToast, translateJobTitle, translateSector
} from "./wef-data.js";

// ── State ───────────────────────────────────────────────────────────────
window.__i18n = {};
let data = [];
let euDataMap = {};
let rects = [];
let groupRects = [];
let scatterNodes = [];
let hovered = null;
let selectedJob = null;

let currentRegion = "eu";
let currentLang = "en";
let currentView = "treemap"; // "treemap" | "matrix" | "table"
let colorMode = "outlook";   // "outlook" | "pay" | "education" | "exposure"
let searchTerm = "";
let selectedSector = "all";
let selectedEducation = "all";
let selectedWef = "all";
let minExposure = 0;
let payMin = 25000;
let payMax = 250000;

const canvas = document.getElementById("canvas");
const ctx = canvas.getContext("2d");
const canvasWrap = document.getElementById("canvas-container");
const tableWrap = document.getElementById("table-container");
let dpr = window.devicePixelRatio || 1;

const _t = (k, fb) => (window.__i18n && window.__i18n[k]) || fb || k;

// ── Filter Predicate ────────────────────────────────────────────────────
function hasActiveFilters() {
  return Boolean(searchTerm.trim() || selectedSector !== "all" || selectedEducation !== "all" || selectedWef !== "all" || minExposure > 0);
}

function isItemMatching(item) {
  const q = searchTerm.toLowerCase().trim();
  if (q) {
    const loc = translateJobTitle(item.title, window.__i18n).toLowerCase();
    const raw = (item.title || "").toLowerCase();
    const codeMatch = item.code && String(item.code).includes(q);
    if (!loc.includes(q) && !raw.includes(q) && !codeMatch) return false;
  }
  if (selectedSector !== "all" && item.category !== selectedSector) return false;
  if (selectedEducation !== "all" && item.education !== selectedEducation) return false;
  if (selectedWef !== "all") {
    const c = item.code != null ? String(item.code) : "";
    if (selectedWef === "any") {
      if (!WEF_2032_GROUPS.growth.has(c) && !WEF_2032_GROUPS.volume.has(c) && !WEF_2032_GROUPS.lost.has(c)) return false;
    } else if (!WEF_2032_GROUPS[selectedWef]?.has(c)) {
      return false;
    }
  }
  if (minExposure > 0 && (item.exposure == null || item.exposure < minExposure)) return false;
  return true;
}

// ── Modules Setup ───────────────────────────────────────────────────────
const tableView = createTableView({
  containerEl: tableWrap,
  onSelectJob: (job) => openJobDrawer(job),
  getDict: () => window.__i18n,
  getRegion: () => currentRegion
});

const coachModal = initCareerCoach({
  getData: () => data,
  getDict: () => window.__i18n,
  getRegion: () => currentRegion,
  onInspectJob: (job) => openJobDrawer(job)
});

const compareModal = initCompareModal({
  getDict: () => window.__i18n
});

const embedModal = initEmbedModal({
  getRegion: () => currentRegion,
  getView: () => currentView,
  getLayer: () => colorMode
});

const urlParams = new URLSearchParams(window.location.search);
currentRegion = (urlParams.get("region") || "eu").toLowerCase();
currentLang = (urlParams.get("lang") || getBestLanguage()).toLowerCase();
currentView = ["treemap", "matrix", "table"].includes(urlParams.get("view")) ? urlParams.get("view") : "treemap";
colorMode = ["outlook", "pay", "education", "exposure"].includes(urlParams.get("layer")) ? urlParams.get("layer") : "outlook";
if (["any", "growth", "volume", "lost"].includes(urlParams.get("wef"))) {
  selectedWef = urlParams.get("wef");
}

const shell = initShell({
  activePage: "explore",
  showRegion: true,
  initialRegion: currentRegion,
  initialLang: currentLang,
  onRegionChange: (code) => { loadData(code); updateUrlParams(); },
  onLangChange: (lang) => { loadLanguage(lang); updateUrlParams(); },
  onThemeChange: () => { draw(); },
  onOpenQuiz: () => coachModal.open(selectedJob),
  onOpenCompare: () => compareModal.open(currentRegion === "eu" ? "es" : currentRegion, currentRegion === "de" ? "es" : "de"),
  onOpenEmbed: () => embedModal.open(),
  onExportPng: exportCanvasPng,
  onExportCsv: () => tableView.exportCsv(),
  onSelectJob: (job) => openJobDrawer(job),
  onSetView: (v) => setViewMode(v),
  onSetWef: (w) => {
    selectedWef = w;
    document.getElementById("wefFilter").value = w;
    refreshAll();
    updateUrlParams();
  },
  getOccupations: () => data
});

// ── Layout & Drawing ────────────────────────────────────────────────────
function layoutAndDraw() {
  if (currentView === "table") {
    canvasWrap.style.display = "none";
    tableWrap.classList.add("active");
    tableView.render(data.filter(isItemMatching));
    return;
  }

  canvasWrap.style.display = "block";
  tableWrap.classList.remove("active");

  dpr = window.devicePixelRatio || 1;
  const w = canvasWrap.clientWidth || document.getElementById("wrapper").clientWidth - 48;
  const res = computeLayout(data, currentView, w, window.innerWidth < 768);
  rects = res.rects;
  groupRects = res.groupRects;
  scatterNodes = res.scatterNodes;

  canvas.width = Math.round(w * dpr);
  canvas.height = Math.round(res.height * dpr);
  canvas.style.width = w + "px";
  canvas.style.height = res.height + "px";
  draw();
}

function draw() {
  if (currentView === "table") return;
  const w = canvas.width / dpr;
  const h = canvas.height / dpr;
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  drawCanvasScene(ctx, {
    view: currentView,
    width: w,
    height: h,
    isLight: document.documentElement.getAttribute("data-theme") === "light",
    rects,
    groupRects,
    scatterNodes,
    hovered,
    colorMode,
    payMin,
    payMax,
    hasActiveFilters: hasActiveFilters(),
    isItemMatching,
    dict: window.__i18n
  });
}

function drawGradientLegend() {
  const c = document.getElementById("gradientLegend");
  const gctx = c.getContext("2d");
  for (let x = 0; x < 180; x++) {
    const t = x / 179;
    gctx.fillStyle = colorMode === "exposure" ? greenRedCSS(t, 1) : greenRedCSS(1 - t, 1);
    gctx.fillRect(x, 0, 1, 10);
  }
  const labels = {
    outlook: [_t("legend_declining", "Declining"), _t("legend_growing", "Growing")],
    pay: [fmtPay(payMin), fmtPay(payMax)],
    education: [_t("no_degree_hs", "No degree"), "Doctoral"],
    exposure: ["0 (Low)", "10 (High)"]
  };
  const [lo, hi] = labels[colorMode] || ["Low", "High"];
  document.getElementById("legendLow").textContent = lo;
  document.getElementById("legendHigh").textContent = hi;
}

// ── Stats & Live Rankings ───────────────────────────────────────────────
function renderTiers(tiers, total) {
  return tiers.map(t => `<div class="tier-row">
    <div class="tier-color" style="background:${t.color}"></div>
    <span class="tier-name">${escHtml(t.label)}</span>
    <span class="tier-jobs">${fmtNum(t.jobs)}</span>
    <span class="tier-pct">${total > 0 ? Math.round((t.jobs / total) * 100) : 0}%</span>
  </div>`).join("");
}

function renderHbars(items) {
  return items.map(it => `<div class="hbar-row">
    <span class="hbar-label">${escHtml(it.label)}</span>
    <div class="hbar-track"><div class="hbar-fill" style="width:${it.pct}%;background:${it.color}"></div></div>
    <span class="hbar-val">${escHtml(it.val)}</span>
  </div>`).join("");
}

function updateStats() {
  const filtered = data.filter(isItemMatching);
  const totalJobs = filtered.reduce((s, d) => s + (d.jobs || 0), 0);
  document.getElementById("statTotalJobs").textContent = fmtNum(totalJobs);

  const avgMetric = (fn) => {
    let wS = 0, wC = 0;
    for (const d of filtered) { const v = fn(d); if (v != null && d.jobs) { wS += v * d.jobs; wC += d.jobs; } }
    return wC ? wS / wC : 0;
  };

  const b2 = document.getElementById("block2");
  const b3 = document.getElementById("block3");
  const b4 = document.getElementById("block4");
  const b5 = document.getElementById("block5");

  if (colorMode === "outlook") {
    const avg = avgMetric(d => d.outlook);
    b2.innerHTML = `<h3>${escHtml(_t("avg_outlook", "Avg. outlook"))}</h3>
      <div class="stat-big" style="color:${outlookColor(avg, 1)}">${avg > 0 ? "+" : ""}${avg.toFixed(1)}%</div>
      <div class="stat-label">${filtered.length} occupations</div>`;
    const tiers = OUTLOOK_TIERS.map(t => {
      const jobs = filtered.filter(d => d.outlook != null && d.outlook >= t.min && d.outlook <= t.max).reduce((s, d) => s + (d.jobs || 0), 0);
      return { ...t, jobs, color: outlookColor(t.min === -Infinity ? -6 : t.max === Infinity ? 18 : (t.min + t.max) / 2, 1) };
    });
    b3.innerHTML = `<h3>${escHtml(_t("outlook_tiers", "Outlook tiers"))}</h3><div class="tier-bar">${renderTiers(tiers, totalJobs)}</div>`;
    const growing = filtered.filter(d => d.outlook > 0).reduce((s, d) => s + (d.jobs || 0), 0);
    const declining = filtered.filter(d => d.outlook < 0).reduce((s, d) => s + (d.jobs || 0), 0);
    b4.innerHTML = `<h3>${escHtml(_t("growing_jobs", "Growing jobs"))}</h3><div class="stat-big" style="color:var(--green)">${fmtNum(growing)}</div><div class="stat-label">${escHtml(_t("positive_outlook", "positive outlook"))}</div>`;
    b5.innerHTML = `<h3>${escHtml(_t("declining_jobs", "Declining jobs"))}</h3><div class="stat-big" style="color:var(--red)">${fmtNum(declining)}</div><div class="stat-label">${escHtml(_t("negative_outlook", "negative outlook"))}</div>`;
  } else if (colorMode === "pay") {
    const avg = avgMetric(d => d.pay);
    b2.innerHTML = `<h3>${escHtml(_t("avg_pay", "Avg. pay"))}</h3><div class="stat-big">${fmtPay(avg)}</div><div class="stat-label">${escHtml(_t("annual", "annual"))}</div>`;
    const tiers = PAY_BANDS.map(g => {
      const jobs = filtered.filter(d => d.pay != null && d.pay >= g.min && d.pay < g.max).reduce((s, d) => s + (d.jobs || 0), 0);
      return { label: g.label, jobs, color: payColor(g.min + 12000, 1, payMin, payMax) };
    });
    b3.innerHTML = `<h3>${escHtml(_t("pay_tiers", "Pay tiers"))}</h3><div class="tier-bar">${renderTiers(tiers, totalJobs)}</div>`;
    const totWagesT = filtered.reduce((s, d) => s + ((d.pay || 0) * (d.jobs || 0)), 0) / 1e12;
    b4.innerHTML = `<h3>${escHtml(_t("total_wages", "Total wages"))}</h3><div class="stat-big">€${totWagesT.toFixed(2)}T</div><div class="stat-label">${escHtml(_t("annual", "annual"))}</div>`;
    const byEdu = EDU_GROUPS.map(g => {
      const sub = filtered.filter(d => g.match.includes(d.education) && d.pay != null);
      const j = sub.reduce((s, d) => s + (d.jobs || 0), 0);
      const a = j ? sub.reduce((s, d) => s + d.pay * (d.jobs || 0), 0) / j : 0;
      return { label: g.label, val: "€" + Math.round(a / 1000) + "K", pct: Math.min(100, Math.round((a / Math.max(payMax * 0.7, 1)) * 100)), color: payColor(a, 0.85, payMin, payMax) };
    });
    b5.innerHTML = `<h3>${escHtml(_t("avg_pay_by_edu", "Pay by education"))}</h3><div class="hbar-chart">${renderHbars(byEdu)}</div>`;
  } else if (colorMode === "education") {
    const bachPlus = ["Bachelor's degree", "Master's degree", "Doctoral or professional degree"];
    const bpJobs = filtered.filter(d => bachPlus.includes(d.education)).reduce((s, d) => s + (d.jobs || 0), 0);
    const noDeg = filtered.filter(d => EDU_GROUPS[0].match.includes(d.education)).reduce((s, d) => s + (d.jobs || 0), 0);
    b2.innerHTML = `<h3>${escHtml(_t("bachelors_plus", "Bachelor's+"))}</h3><div class="stat-big">${totalJobs ? Math.round((bpJobs / totalJobs) * 100) : 0}%</div><div class="stat-label">${fmtNum(bpJobs)} ${escHtml(_t("of_all_jobs", "of jobs"))}</div>`;
    const tiers = EDU_GROUPS.map((g, i) => ({
      label: g.label,
      jobs: filtered.filter(d => g.match.includes(d.education)).reduce((s, d) => s + (d.jobs || 0), 0),
      color: eduColor(g.match[0], 1)
    }));
    b3.innerHTML = `<h3>${escHtml(_t("education_tiers", "Education tiers"))}</h3><div class="tier-bar">${renderTiers(tiers, totalJobs)}</div>`;
    b4.innerHTML = `<h3>${escHtml(_t("no_degree_hs", "No degree / HS"))}</h3><div class="stat-big">${fmtNum(noDeg)}</div><div class="stat-label">${escHtml(_t("no_degree_req", "no degree required"))}</div>`;
    b5.innerHTML = `<h3>${escHtml(_t("avg_exposure", "Avg. exposure"))}</h3><div class="stat-big">${avgMetric(d => d.exposure).toFixed(1)}/10</div><div class="stat-label">${escHtml(_t("0_10", "0–10"))}</div>`;
  } else {
    const avg = avgMetric(d => d.exposure);
    b2.innerHTML = `<h3>${escHtml(_t("avg_exposure", "Avg. exposure"))}</h3><div class="stat-big" style="color:${exposureColor(avg, 1)}">${avg.toFixed(1)}/10</div><div class="stat-label">${escHtml(_t("0_10", "job-weighted, 0–10"))}</div>`;
    const expBuckets = [
      { label: "0–2 Minimal", lo: 0, hi: 2, mid: 1 },
      { label: "3–4 Low", lo: 3, hi: 4, mid: 3.5 },
      { label: "5–6 Moderate", lo: 5, hi: 6, mid: 5.5 },
      { label: "7–8 High", lo: 7, hi: 8, mid: 7.5 },
      { label: "9–10 Maximum", lo: 9, hi: 10, mid: 9.5 }
    ].map(t => ({
      label: t.label,
      jobs: filtered.filter(d => d.exposure != null && d.exposure >= t.lo && d.exposure <= t.hi).reduce((s, d) => s + (d.jobs || 0), 0),
      color: exposureColor(t.mid, 1)
    }));
    b3.innerHTML = `<h3>${escHtml(_t("exposure_tiers", "Exposure tiers"))}</h3><div class="tier-bar">${renderTiers(expBuckets, totalJobs)}</div>`;
    const wages7 = filtered.filter(d => d.exposure >= 7).reduce((s, d) => s + ((d.pay || 0) * (d.jobs || 0)), 0) / 1e12;
    b4.innerHTML = `<h3>${escHtml(_t("wages_exposed", "Wages exposed"))}</h3><div class="stat-big" style="color:var(--red)">€${wages7.toFixed(2)}T</div><div class="stat-label">${escHtml(_t("in_jobs_7_plus", "in jobs scoring 7+"))}</div>`;
    const hist = Array.from({ length: 11 }, (_, sc) => filtered.filter(d => d.exposure === sc).reduce((s, d) => s + (d.jobs || 0), 0));
    const maxH = Math.max(...hist, 1);
    b5.innerHTML = `<h3>${escHtml(_t("jobs_by_exposure", "Jobs by exposure"))}</h3>
      <div class="histogram">${hist.map((c, i) => `<div class="bar" style="height:${Math.max(3, (c / maxH) * 100)}%;background:${exposureColor(i, 0.85)}"></div>`).join("")}</div>
      <div class="hist-labels"><span>0</span><span>5</span><span>10</span></div>`;
  }

  // Rankings
  const valid = filtered.filter(d => d.exposure != null);
  const topExp = [...valid].sort((a, b) => (b.exposure - a.exposure) || ((b.jobs || 0) - (a.jobs || 0))).slice(0, 5);
  const topRes = [...valid].sort((a, b) => (a.exposure - b.exposure) || ((b.jobs || 0) - (a.jobs || 0))).slice(0, 5);

  const renderRankList = (elId, list) => {
    const el = document.getElementById(elId);
    el.innerHTML = list.map(d => `<button type="button" class="rank-chip" data-code="${escHtml(d.code)}">
      <span>${escHtml(translateJobTitle(d.title, window.__i18n))}</span>
      <span class="rank-chip-score" style="color:${exposureColor(d.exposure, 1)}">${d.exposure}/10</span>
    </button>`).join("");
    el.querySelectorAll(".rank-chip").forEach(btn => {
      btn.addEventListener("click", () => {
        const found = data.find(x => String(x.code) === btn.dataset.code);
        if (found) openJobDrawer(found);
      });
    });
  };
  renderRankList("topExposedList", topExp);
  renderRankList("topResilientList", topRes);
}

function refreshAll() {
  updateStats();
  layoutAndDraw();
}

// ── Canvas Interaction (Hover Tooltip + Click Drawer) ───────────────────
const tooltipEl = document.getElementById("tooltip");
function hitTest(mx, my) {
  if (currentView === "treemap") {
    return rects.find(r => mx >= r.rx && mx <= r.rx + r.rw && my >= r.ry && my <= r.ry + r.rh) || null;
  }
  let best = null, bestD = Infinity;
  for (const n of scatterNodes) {
    const dist = Math.hypot(mx - n.sx, my - n.sy);
    if (dist <= n.sr + 4 && dist < bestD) { best = n; bestD = dist; }
  }
  return best;
}

canvas.addEventListener("mousemove", (e) => {
  const rect = canvas.getBoundingClientRect();
  const hit = hitTest(e.clientX - rect.left, e.clientY - rect.top);
  if (hit !== hovered) {
    hovered = hit;
    draw();
  }
  if (!hit) { tooltipEl.classList.remove("visible"); return; }

  tooltipEl.querySelector(".tt-title").textContent = translateJobTitle(hit.title, window.__i18n);
  tooltipEl.querySelector(".tt-stats").innerHTML = `
    <span class="label">${escHtml(_t("tt_median_pay", "Median pay"))}</span><span class="value">${fmtPay(hit.pay)}</span>
    <span class="label">${escHtml(_t("tt_jobs", "Jobs"))}</span><span class="value">${fmtNum(hit.jobs)}</span>
    <span class="label">${escHtml(_t("tt_exposure", "AI Exposure"))}</span><span class="value" style="color:${exposureColor(hit.exposure, 1)}">${hit.exposure != null ? hit.exposure + "/10" : "—"}</span>
    <span class="label">${escHtml(_t("tt_outlook", "Outlook"))}</span><span class="value">${hit.outlook != null ? (hit.outlook > 0 ? "+" : "") + hit.outlook + "%" : "—"}</span>
  `;
  tooltipEl.querySelector(".tt-rationale").textContent = (hit.exposure_rationale || "").slice(0, 150) + (hit.exposure_rationale?.length > 150 ? "…" : "");

  const tx = Math.min(window.innerWidth - 330, e.clientX + 16);
  const ty = Math.min(window.innerHeight - 220, e.clientY + 16);
  tooltipEl.style.left = Math.max(12, tx) + "px";
  tooltipEl.style.top = Math.max(12, ty) + "px";
  tooltipEl.classList.add("visible");
});

canvas.addEventListener("mouseleave", () => {
  hovered = null;
  tooltipEl.classList.remove("visible");
  draw();
});

canvas.addEventListener("click", (e) => {
  const rect = canvas.getBoundingClientRect();
  const hit = hitTest(e.clientX - rect.left, e.clientY - rect.top);
  if (hit) openJobDrawer(hit);
});

// ── ESCO Detail Drawer ──────────────────────────────────────────────────
function openJobDrawer(job) {
  selectedJob = job;
  if (!job) return;
  const totalJobs = data.reduce((s, d) => s + (d.jobs || 0), 0);
  const share = totalJobs ? ((job.jobs || 0) / totalJobs * 100).toFixed(2) + "%" : "—";

  document.getElementById("drawerTitle").textContent = translateJobTitle(job.title, window.__i18n);
  document.getElementById("drawerIsco").textContent = job.code ? "ISCO " + job.code : "ESCO";
  document.getElementById("drawerCategory").textContent = translateSector(job.category, window.__i18n);

  const exp = job.exposure != null ? job.exposure : 0;
  document.getElementById("drawerScoreVal").textContent = `${exp}/10`;
  document.getElementById("drawerScoreVal").style.color = exposureColor(exp, 1);
  const meter = document.getElementById("drawerScoreMeter");
  meter.style.width = (exp * 10) + "%";
  meter.style.background = exposureColor(exp, 1);
  document.getElementById("drawerRationale").textContent = job.exposure_rationale || "";

  document.getElementById("drawerPayVal").textContent = fmtPay(job.pay);
  document.getElementById("drawerJobsVal").textContent = fmtNum(job.jobs);
  document.getElementById("drawerJobsShare").textContent = `${share} ${_t("workforce_share", "share")}`;
  document.getElementById("drawerOutlookVal").textContent = job.outlook != null ? `${job.outlook > 0 ? "+" : ""}${job.outlook}%` : "—";
  document.getElementById("drawerOutlookVal").style.color = outlookColor(job.outlook, 1);
  document.getElementById("drawerEduVal").textContent = job.education || "—";

  const euItem = euDataMap[job.code] || euDataMap[job.slug];
  const euPay = euItem ? euItem.pay : job.pay;
  const regPay = job.pay || 0;
  const maxB = Math.max(regPay, euPay, 10000);
  document.getElementById("drawerRegionLabel").textContent = currentRegion.toUpperCase();
  document.getElementById("drawerRegionPayText").textContent = fmtPay(regPay);
  document.getElementById("drawerEuPayText").textContent = fmtPay(euPay);
  document.getElementById("drawerRegionBar").style.width = Math.min(100, Math.round((regPay / maxB) * 100)) + "%";
  document.getElementById("drawerEuBar").style.width = Math.min(100, Math.round((euPay / maxB) * 100)) + "%";

  const diffEl = document.getElementById("drawerBenchmarkDiff");
  if (euPay && regPay && currentRegion !== "eu") {
    const pct = Math.round(((regPay - euPay) / euPay) * 100);
    diffEl.textContent = `${pct >= 0 ? "+" : ""}${pct}% vs EU`;
    diffEl.style.color = pct >= 0 ? "var(--green)" : "var(--red)";
  } else {
    diffEl.textContent = "EU-27 Baseline";
    diffEl.style.color = "var(--fg2)";
  }

  // WEF 2032 Banner
  const wefTag = getWefTag(job.code);
  const banner = document.getElementById("drawerWefBanner");
  if (wefTag) {
    banner.className = "drawer-wef-banner visible " + wefTag;
    const key = wefTag === "lost" ? "wef_badge_lost" : wefTag === "growth" ? "wef_badge_growth" : "wef_badge_volume";
    document.getElementById("drawerWefText").textContent = _t(key);
    document.getElementById("drawerWefLink").href = `report-2032.html?region=${encodeURIComponent(currentRegion)}&lang=${encodeURIComponent(currentLang)}`;
  } else {
    banner.className = "drawer-wef-banner";
  }

  document.getElementById("drawerEscoLink").href = job.url || "https://esco.ec.europa.eu/";
  document.getElementById("drawerPppLink").href = `ppp.html?job=${encodeURIComponent(job.code || "2512")}&base=${encodeURIComponent(currentRegion === "eu" ? "es" : currentRegion)}&lang=${encodeURIComponent(currentLang)}`;

  document.getElementById("drawer-overlay").classList.add("open");
  document.getElementById("drawer-panel").classList.add("open");
  updateUrlParams();
}

function closeJobDrawer() {
  document.getElementById("drawer-overlay").classList.remove("open");
  document.getElementById("drawer-panel").classList.remove("open");
  selectedJob = null;
  updateUrlParams();
}

document.getElementById("drawer-overlay").addEventListener("click", closeJobDrawer);
document.getElementById("btnCloseDrawer").addEventListener("click", closeJobDrawer);
document.getElementById("drawerCoachBtn").addEventListener("click", () => {
  const j = selectedJob;
  closeJobDrawer();
  coachModal.open(j);
});
document.getElementById("drawerShareBtn").addEventListener("click", () => {
  navigator.clipboard?.writeText(window.location.href).then(() => showToast(_t("link_copied", "Copied!")));
});

// ── Export Canvas PNG ───────────────────────────────────────────────────
function exportCanvasPng() {
  if (currentView === "table") { tableView.exportCsv(); return; }
  const isLight = document.documentElement.getAttribute("data-theme") === "light";
  const expC = document.createElement("canvas");
  const w = canvas.width / dpr, h = canvas.height / dpr, hh = 58;
  expC.width = Math.round(w * 2); expC.height = Math.round((h + hh) * 2);
  const ectx = expC.getContext("2d");
  ectx.scale(2, 2);
  ectx.fillStyle = isLight ? "#ffffff" : "#0a0a0f";
  ectx.fillRect(0, 0, w, h + hh);
  ectx.fillStyle = isLight ? "#0f172a" : "#ffffff";
  ectx.font = "700 17px -apple-system, system-ui, sans-serif";
  ectx.fillText("EU-jobs v3.0 · European Job Market Visualizer", 18, 26);
  ectx.fillStyle = isLight ? "#475569" : "#9494a6";
  ectx.font = "500 12px -apple-system, system-ui, sans-serif";
  ectx.fillText(`Region: ${currentRegion.toUpperCase()} · View: ${currentView} · Layer: ${colorMode} · eu-jobs.alexandrucruceanu.com`, 18, 45);
  ectx.drawImage(canvas, 0, hh, w, h);
  const a = document.createElement("a");
  a.download = `eu-jobs-${currentRegion}-${currentView}-${colorMode}.png`;
  a.href = expC.toDataURL("image/png");
  a.click();
}

// ── Controls Wiring ─────────────────────────────────────────────────────
function setViewMode(mode) {
  currentView = mode;
  ["treemap", "matrix", "table"].forEach(m => {
    const btn = document.getElementById("btnView" + m[0].toUpperCase() + m.slice(1));
    if (btn) btn.classList.toggle("active", m === mode);
  });
  layoutAndDraw();
  updateUrlParams();
}

document.getElementById("btnViewTreemap").addEventListener("click", () => setViewMode("treemap"));
document.getElementById("btnViewMatrix").addEventListener("click", () => setViewMode("matrix"));
document.getElementById("btnViewTable").addEventListener("click", () => setViewMode("table"));

document.getElementById("colorToggle").addEventListener("click", (e) => {
  const btn = e.target.closest("button[data-mode]");
  if (!btn) return;
  colorMode = btn.dataset.mode;
  document.querySelectorAll("#colorToggle button").forEach(b => b.classList.toggle("active", b === btn));
  drawGradientLegend();
  refreshAll();
  updateUrlParams();
});

function populateFilterDropdowns() {
  const secSel = document.getElementById("sectorFilter");
  secSel.innerHTML = `<option value="all">${escHtml(_t("filter_all_sectors", "All Sectors"))}</option>` +
    Object.keys(SECTOR_LABELS).map(s => `<option value="${s}">${escHtml(translateSector(s, window.__i18n))}</option>`).join("");
  secSel.value = selectedSector;

  const eduSel = document.getElementById("eduFilter");
  eduSel.innerHTML = `<option value="all">${escHtml(_t("filter_all_edu", "All Levels"))}</option>` +
    EDU_LEVELS.map(e => `<option value="${escHtml(e)}">${escHtml(e)}</option>`).join("");
  eduSel.value = selectedEducation;

  const wefSel = document.getElementById("wefFilter");
  wefSel.innerHTML = `
    <option value="all">${escHtml(_t("filter_wef_all", "All Occupations"))}</option>
    <option value="any">${escHtml(_t("filter_wef_any", "All WEF 2032 Listed (30)"))}</option>
    <option value="growth">${escHtml(_t("filter_wef_growth", "🚀 Fastest-Growing (%)"))}</option>
    <option value="volume">${escHtml(_t("filter_wef_volume", "📈 Most Jobs Added (Vol.)"))}</option>
    <option value="lost">${escHtml(_t("filter_wef_lost", "📉 Most Jobs Lost (Vol.)"))}</option>
  `;
  wefSel.value = selectedWef;
}

document.getElementById("sectorFilter").addEventListener("change", (e) => { selectedSector = e.target.value; refreshAll(); });
document.getElementById("eduFilter").addEventListener("change", (e) => { selectedEducation = e.target.value; refreshAll(); });
document.getElementById("wefFilter").addEventListener("change", (e) => { selectedWef = e.target.value; refreshAll(); updateUrlParams(); });
document.getElementById("minExposureFilter").addEventListener("input", (e) => {
  minExposure = parseInt(e.target.value, 10);
  document.getElementById("minExposureVal").textContent = minExposure > 0 ? `≥ ${minExposure}` : "All";
  refreshAll();
});
document.getElementById("searchInput").addEventListener("input", (e) => { searchTerm = e.target.value; refreshAll(); });
document.getElementById("btnResetFilters").addEventListener("click", () => {
  selectedSector = "all"; selectedEducation = "all"; selectedWef = "all"; minExposure = 0; searchTerm = "";
  document.getElementById("sectorFilter").value = "all";
  document.getElementById("eduFilter").value = "all";
  document.getElementById("wefFilter").value = "all";
  document.getElementById("minExposureFilter").value = "0";
  document.getElementById("minExposureVal").textContent = "All";
  document.getElementById("searchInput").value = "";
  refreshAll();
  updateUrlParams();
});

// ── URL Sync, i18n, and Data Loaders ────────────────────────────────────
function updateUrlParams() {
  const url = new URL(window.location.href);
  url.searchParams.set("region", currentRegion);
  url.searchParams.set("lang", currentLang);
  url.searchParams.set("view", currentView);
  url.searchParams.set("layer", colorMode);
  if (selectedWef !== "all") url.searchParams.set("wef", selectedWef);
  else url.searchParams.delete("wef");
  if (selectedJob) url.searchParams.set("job", selectedJob.code || selectedJob.slug);
  else url.searchParams.delete("job");
  window.history.replaceState({}, "", url.toString());
}

function applyI18nToDOM() {
  document.documentElement.lang = currentLang;
  document.querySelectorAll("[data-i18n]").forEach(el => {
    const k = el.getAttribute("data-i18n");
    if (window.__i18n[k]) el.innerHTML = window.__i18n[k];
  });
  document.querySelectorAll("[data-i18n-placeholder]").forEach(el => {
    const k = el.getAttribute("data-i18n-placeholder");
    if (window.__i18n[k]) el.placeholder = window.__i18n[k];
  });
  if (shell) shell.applyTranslations(window.__i18n);
  populateFilterDropdowns();
  if (window.updateFunnyFooter) window.updateFunnyFooter();
}

async function loadLanguage(lang) {
  currentLang = lang;
  try {
    const dict = await fetch(`i18n/${lang}.json`).then(r => r.json());
    window.__i18n = dict;
    applyI18nToDOM();
    if (data.length) { drawGradientLegend(); refreshAll(); }
  } catch (err) {
    console.error("Failed loading i18n:", err);
  }
}

async function loadData(region, initialJobCode = null) {
  currentRegion = region.toLowerCase();
  const euPromise = Object.keys(euDataMap).length
    ? Promise.resolve()
    : fetch("data_eu.json").then(r => r.json()).then(arr => {
        arr.forEach(d => { if (d.code) euDataMap[d.code] = d; if (d.slug) euDataMap[d.slug] = d; });
      });

  const [, arr] = await Promise.all([euPromise, fetch(`data_${currentRegion}.json`).then(r => r.json())]);
  data = arr;
  const pays = data.filter(x => x.pay != null).map(x => x.pay);
  payMin = pays.length ? Math.min(...pays) : 25000;
  payMax = pays.length ? Math.max(...pays) : 250000;

  populateFilterDropdowns();
  drawGradientLegend();
  refreshAll();

  if (initialJobCode) {
    const found = data.find(x => String(x.code) === String(initialJobCode) || x.slug === initialJobCode);
    if (found) setTimeout(() => openJobDrawer(found), 120);
  }
}

// ── Boot ────────────────────────────────────────────────────────────────
document.querySelectorAll("#colorToggle button").forEach(b => b.classList.toggle("active", b.dataset.mode === colorMode));
["treemap", "matrix", "table"].forEach(m => {
  document.getElementById("btnView" + m[0].toUpperCase() + m.slice(1)).classList.toggle("active", m === currentView);
});

const initialJob = urlParams.get("job") || null;
const initialQuiz = urlParams.get("quiz") === "1";
const initialCompare = urlParams.get("compare") === "1";
const initialEmbed = urlParams.get("embed") === "1";

Promise.all([loadLanguage(currentLang), loadData(currentRegion, initialJob)]).then(() => {
  if (initialQuiz) coachModal.open(selectedJob);
  if (initialCompare) compareModal.open(urlParams.get("countryA") || "es", urlParams.get("countryB") || "de");
  if (initialEmbed) embedModal.open();
});

window.addEventListener("resize", () => { if (currentView !== "table") layoutAndDraw(); });
