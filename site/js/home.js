/**
 * home.js — EU-jobs v3.1 B4 Isometric Cyber-Glass Observatory Homepage
 * Drives the interactive 3D-tilted EU-27 SVG map, 7 pulsing capital beacons,
 * live floating telemetry cards, inline career/country search + instant summary card.
 */

import { initShell } from "./shell.js";
import {
  EU_REGIONS, REGION_FLAG, escHtml, fmtPay, fmtNum,
  getBestLanguage, translateJobTitle, getWefTag
} from "./wef-data.js";

window.__i18n = {};
let mapPaths = null;
let summaryData = null;
let pppData = null;
let payMatrix = null;
let euJobs = [];

const params = new URLSearchParams(window.location.search);
let currentLang = (params.get("lang") || getBestLanguage()).toLowerCase();
let activeCountry = (params.get("country") || "de").toLowerCase();
if (activeCountry === "eu") activeCountry = "de";

const _t = (k, fb) => (window.__i18n && window.__i18n[k]) || fb || k;

// 7 iconic EU capitals positioned accurately on mainland polygons in eu_map_paths.json
const CAPITAL_BEACONS = [
  { code: "es", name: "Madrid", x: 328, y: 497 },
  { code: "fr", name: "Paris", x: 411, y: 392 },
  { code: "nl", name: "Amsterdam", x: 446, y: 337 },
  { code: "de", name: "Berlin", x: 524, y: 335 },
  { code: "it", name: "Rome", x: 516, y: 496 },
  { code: "pl", name: "Warsaw", x: 595, y: 342 },
  { code: "se", name: "Stockholm", x: 576, y: 216 }
];

const FEATURED_PILLS = ["de", "fr", "es", "it", "nl", "pl", "se", "ie", "at", "be"];

const shell = initShell({
  activePage: "home",
  showRegion: false,
  initialRegion: activeCountry,
  initialLang: currentLang,
  onLangChange: (lang) => { loadLanguage(lang); },
  onThemeChange: () => { renderIsometricMap(); },
  getOccupations: () => euJobs
});

function countryName(code) {
  const raw = _t("region_" + code, code.toUpperCase());
  return raw.replace(/\s*\([A-Z]{2}\)$/, "");
}

// Luminous emerald -> cyan -> electric blue palette matching B4 Observatory aesthetic
function observatoryColor(t) {
  t = Math.max(0, Math.min(1, t));
  if (t < 0.5) {
    const s = t / 0.5;
    const r = Math.round(16 + (34 - 16) * s);
    const g = Math.round(185 + (170 - 185) * s);
    const b = Math.round(129 + (218 - 129) * s);
    return `rgb(${r},${g},${b})`;
  }
  const s = (t - 0.5) / 0.5;
  const r = Math.round(34 + (59 - 34) * s);
  const g = Math.round(170 + (130 - 170) * s);
  const b = Math.round(218 + (246 - 218) * s);
  return `rgb(${r},${g},${b})`;
}

function updateLiveCountryTelemetry(code) {
  if (!summaryData || !summaryData[code]) return;
  activeCountry = code;
  const d = summaryData[code];
  const pli = (pppData && pppData.pli && pppData.pli[code]) || 100;
  const realPppAvg = Math.round((d.avg_pay || 0) * (100 / pli));

  // Highlight active SVG polygon & pill
  document.querySelectorAll("#obsMapSvg .obs-eu").forEach(el => {
    el.classList.toggle("active-country", el.getAttribute("data-code") === code);
  });
  document.querySelectorAll(".obs-country-pill").forEach(el => {
    el.classList.toggle("active", el.dataset.code === code);
  });

  const card = document.getElementById("telePppCard");
  card.href = `ppp.html?base=${encodeURIComponent(code)}&lang=${encodeURIComponent(currentLang)}`;

  const flag = REGION_FLAG[code] || "🇪🇺";
  document.getElementById("telePppVal").innerHTML = `<span>${flag} €${Math.round(realPppAvg / 1000)}K</span>`;
  document.getElementById("telePppLbl").textContent = `${countryName(code)} · ${_t("home_stat_ppp", "Real PPP")}`;
  document.getElementById("telePppMeta").innerHTML =
    `<span>${_t("home_stat_workers", "Workers")}: ${fmtNum(d.total_jobs)}</span><span>${_t("home_stat_ai", "AI Score")}: ${(d.avg_exposure || 5).toFixed(1)}/10</span>`;

  const pctPay = Math.min(100, Math.max(18, Math.round((realPppAvg / 72000) * 100)));
  const pctAi = Math.min(100, Math.max(15, Math.round(((d.avg_exposure || 5) / 10) * 100)));
  document.getElementById("teleBarPay").style.width = pctPay + "%";
  document.getElementById("teleBarAi").style.width = pctAi + "%";
}

function renderIsometricMap() {
  if (!mapPaths || !summaryData) return;
  const svg = document.getElementById("obsMapSvg");
  svg.setAttribute("viewBox", "215 30 595 600");
  svg.innerHTML = "";

  const ns = "http://www.w3.org/2000/svg";
  const defs = document.createElementNS(ns, "defs");
  defs.innerHTML = `
    <linearGradient id="beaconBeam" x1="0" y1="1" x2="0" y2="0">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.95"/>
      <stop offset="55%" stop-color="#38bdf8" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="#38bdf8" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="beaconHalo" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.95"/>
      <stop offset="45%" stop-color="#38bdf8" stop-opacity="0.5"/>
      <stop offset="100%" stop-color="#38bdf8" stop-opacity="0"/>
    </radialGradient>
  `;
  svg.appendChild(defs);

  // 1. Subtle context non-EU landmasses
  if (mapPaths.context) {
    const gCtx = document.createElementNS(ns, "g");
    for (const d of Object.values(mapPaths.context)) {
      const p = document.createElementNS(ns, "path");
      p.setAttribute("d", d);
      p.setAttribute("class", "obs-context");
      gCtx.appendChild(p);
    }
    svg.appendChild(gCtx);
  }

  // 2. Extruded 3D depth silhouette directly below EU-27 polygons
  const gDepth = document.createElementNS(ns, "g");
  gDepth.setAttribute("transform", "translate(4, 10)");
  for (const d of Object.values(mapPaths.eu)) {
    const p = document.createElementNS(ns, "path");
    p.setAttribute("d", d);
    p.setAttribute("class", "obs-depth-shadow");
    gDepth.appendChild(p);
  }
  svg.appendChild(gDepth);

  // Compute pay scale for luminous emerald -> cyan -> blue gradient
  const pays = Object.keys(summaryData).filter(k => k !== "eu").map(k => summaryData[k].avg_pay || 30000);
  const minP = Math.min(...pays), maxP = Math.max(...pays);

  // 3. Interactive EU-27 polygons
  const gEu = document.createElementNS(ns, "g");
  const bindCountry = (el, code) => {
    el.setAttribute("data-code", code);
    el.setAttribute("tabindex", "0");
    el.setAttribute("role", "button");
    el.setAttribute("aria-label", countryName(code));
    el.addEventListener("mouseenter", () => updateLiveCountryTelemetry(code));
    el.addEventListener("focus", () => updateLiveCountryTelemetry(code));
    el.addEventListener("click", () => {
      window.location.href = `explore.html?region=${encodeURIComponent(code)}&lang=${encodeURIComponent(currentLang)}`;
    });
    el.addEventListener("keydown", (e) => {
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        window.location.href = `explore.html?region=${encodeURIComponent(code)}&lang=${encodeURIComponent(currentLang)}`;
      }
    });
  };

  for (const [code, d] of Object.entries(mapPaths.eu)) {
    const p = document.createElementNS(ns, "path");
    const pay = summaryData[code] ? summaryData[code].avg_pay : minP;
    const t = maxP > minP ? (pay - minP) / (maxP - minP) : 0.5;
    p.setAttribute("d", d);
    p.setAttribute("class", "obs-eu" + (code === activeCountry ? " active-country" : ""));
    p.setAttribute("fill", observatoryColor(t));
    bindCountry(p, code);
    gEu.appendChild(p);
  }

  // Malta marker
  if (!mapPaths.eu.mt && summaryData.mt) {
    const c = document.createElementNS(ns, "circle");
    c.setAttribute("cx", "548"); c.setAttribute("cy", "615"); c.setAttribute("r", "6");
    c.setAttribute("class", "obs-eu");
    c.setAttribute("fill", observatoryColor(0.45));
    bindCountry(c, "mt");
    gEu.appendChild(c);
  }
  svg.appendChild(gEu);

  // 4. 7 Pulsing Vertical Capital Beacons
  const gBeacons = document.createElementNS(ns, "g");
  gBeacons.setAttribute("pointer-events", "none");
  CAPITAL_BEACONS.forEach((b, idx) => {
    const g = document.createElementNS(ns, "g");

    const halo = document.createElementNS(ns, "circle");
    halo.setAttribute("cx", b.x); halo.setAttribute("cy", b.y); halo.setAttribute("r", "12");
    halo.setAttribute("fill", "url(#beaconHalo)");
    g.appendChild(halo);

    const ring = document.createElementNS(ns, "circle");
    ring.setAttribute("cx", b.x); ring.setAttribute("cy", b.y); ring.setAttribute("r", "6");
    ring.setAttribute("class", "obs-beacon-ring");
    ring.style.animationDelay = `${idx * 0.35}s`;
    g.appendChild(ring);

    const beam = document.createElementNS(ns, "rect");
    beam.setAttribute("x", b.x - 1.5); beam.setAttribute("y", b.y - 42);
    beam.setAttribute("width", "3"); beam.setAttribute("height", "42");
    beam.setAttribute("rx", "1.5");
    beam.setAttribute("fill", "url(#beaconBeam)");
    g.appendChild(beam);

    const dot = document.createElementNS(ns, "circle");
    dot.setAttribute("cx", b.x); dot.setAttribute("cy", b.y); dot.setAttribute("r", "3.2");
    dot.setAttribute("fill", "#ffffff");
    g.appendChild(dot);

    const txt = document.createElementNS(ns, "text");
    txt.setAttribute("x", b.x);
    txt.setAttribute("y", b.y + 18);
    txt.setAttribute("text-anchor", "middle");
    txt.setAttribute("class", "obs-beacon-label");
    txt.textContent = b.name;
    g.appendChild(txt);

    gBeacons.appendChild(g);
  });
  svg.appendChild(gBeacons);

  updateLiveCountryTelemetry(activeCountry);
}

function renderCountryPills() {
  const wrap = document.getElementById("obsCountryStrip");
  wrap.innerHTML = FEATURED_PILLS.map(code => `
    <a class="obs-country-pill${code === activeCountry ? " active" : ""}" data-code="${code}" href="explore.html?region=${code}&lang=${encodeURIComponent(currentLang)}">
      <span aria-hidden="true">${REGION_FLAG[code] || ""}</span>
      <span>${escHtml(countryName(code))}</span>
    </a>
  `).join("");

  wrap.querySelectorAll(".obs-country-pill").forEach(a => {
    a.addEventListener("mouseenter", () => updateLiveCountryTelemetry(a.dataset.code));
  });
}

// Inline Hero Search + Instant Summary Card
function showInlineJobCard(job) {
  const card = document.getElementById("obsQuickCard");
  const title = translateJobTitle(job.title, window.__i18n);
  const exp = job.exposure != null ? job.exposure : 5;
  const expColor = exp >= 7 ? "var(--red)" : exp >= 4 ? "var(--amber)" : "var(--green)";

  // Find best Real PPP destination from payMatrix
  let bestPppText = fmtPay(job.pay);
  if (payMatrix && payMatrix.jobs[String(job.code)] && pppData && pppData.pli) {
    const pays = payMatrix.jobs[String(job.code)].p;
    let bestC = "de", bestVal = 0;
    payMatrix.countries.forEach((c, i) => {
      const v = Math.round((pays[i] || 0) * (100 / (pppData.pli[c] || 100)));
      if (v > bestVal) { bestVal = v; bestC = c; }
    });
    bestPppText = `${REGION_FLAG[bestC] || ""} €${Math.round(bestVal / 1000)}K`;
  }

  const wefTag = getWefTag(job.code);
  const wefIcon = { growth: "🚀", volume: "📈", lost: "📉" }[wefTag] || "";
  const wefBadge = wefTag ? ` · ${wefIcon} WEF 2032` : "";
  const q = `?region=${encodeURIComponent(activeCountry)}&lang=${encodeURIComponent(currentLang)}`;

  document.getElementById("obsQuickTitle").textContent = title;
  document.getElementById("obsQuickSub").textContent = `ISCO ${job.code} · ${fmtNum(job.jobs)} EU${wefBadge}`;
  document.getElementById("obsQmAi").innerHTML = `<span style="color:${expColor};">${exp}/10</span>`;
  document.getElementById("obsQmPay").textContent = fmtPay(job.pay);
  document.getElementById("obsQmPpp").textContent = bestPppText;

  document.getElementById("obsQuickLinkExplore").href = `explore.html${q}&job=${encodeURIComponent(job.code || job.slug)}`;
  document.getElementById("obsQuickLinkPpp").href = `ppp.html?job=${encodeURIComponent(job.code)}&base=${encodeURIComponent(activeCountry)}&lang=${encodeURIComponent(currentLang)}`;
  document.getElementById("obsQuickLinkCoach").href = `explore.html${q}&quiz=1&job=${encodeURIComponent(job.code || job.slug)}`;

  card.classList.add("visible");
}

function setupInlineSearch() {
  const input = document.getElementById("obsSearchInput");
  const drop = document.getElementById("obsSearchDrop");

  const renderDrop = () => {
    const q = (input.value || "").trim().toLowerCase();
    if (!q) { drop.classList.remove("open"); return; }

    const matches = [];
    // Match occupations
    euJobs.forEach(d => {
      const loc = translateJobTitle(d.title, window.__i18n).toLowerCase();
      if (loc.includes(q) || d.title.toLowerCase().includes(q) || String(d.code || "").includes(q)) {
        matches.push({ type: "job", item: d });
      }
    });
    // Match countries
    EU_REGIONS.filter(r => r.code !== "eu").forEach(r => {
      const label = countryName(r.code).toLowerCase();
      if (label.includes(q) || r.en.toLowerCase().includes(q) || r.code === q) {
        matches.push({ type: "country", item: r });
      }
    });

    const top = matches.slice(0, 7);
    if (!top.length) {
      drop.innerHTML = `<div style="padding:10px;font-size:12.5px;color:var(--fg2);text-align:center;">${escHtml(_t("cmd_no_results", "No results found."))}</div>`;
      drop.classList.add("open");
      return;
    }

    drop.innerHTML = top.map((m, idx) => {
      if (m.type === "job") {
        const d = m.item;
        return `<button type="button" class="obs-drop-item" data-idx="${idx}" role="option">
          <span class="obs-drop-left"><span aria-hidden="true">💼</span><span class="obs-drop-title">${escHtml(translateJobTitle(d.title, window.__i18n))}</span></span>
          <span class="obs-drop-meta">${d.exposure}/10 AI · ${fmtPay(d.pay)}</span>
        </button>`;
      }
      const r = m.item;
      return `<button type="button" class="obs-drop-item" data-idx="${idx}" role="option">
        <span class="obs-drop-left"><span aria-hidden="true">${r.flag}</span><span class="obs-drop-title">${escHtml(countryName(r.code))}</span></span>
        <span class="obs-drop-meta">${r.code.toUpperCase()} →</span>
      </button>`;
    }).join("");

    drop.querySelectorAll(".obs-drop-item").forEach(btn => {
      btn.addEventListener("click", () => {
        const chosen = top[parseInt(btn.dataset.idx, 10)];
        drop.classList.remove("open");
        if (chosen.type === "job") {
          input.value = translateJobTitle(chosen.item.title, window.__i18n);
          showInlineJobCard(chosen.item);
        } else {
          updateLiveCountryTelemetry(chosen.item.code);
          window.location.href = `explore.html?region=${encodeURIComponent(chosen.item.code)}&lang=${encodeURIComponent(currentLang)}`;
        }
      });
    });
    drop.classList.add("open");
  };

  input.addEventListener("input", renderDrop);
  document.addEventListener("click", (e) => {
    if (!e.target.closest(".obs-search-wrap")) drop.classList.remove("open");
  });
  document.getElementById("obsSearchKbdBtn").addEventListener("click", () => {
    if (shell) shell.openCmdPalette();
  });
  document.getElementById("obsQuickClose").addEventListener("click", () => {
    document.getElementById("obsQuickCard").classList.remove("visible");
  });
}

function syncPortalLinks() {
  const qLang = `?lang=${encodeURIComponent(currentLang)}`;
  const qReg = `?region=${encodeURIComponent(activeCountry)}&lang=${encodeURIComponent(currentLang)}`;
  document.getElementById("obsBtnExplore").href = `explore.html${qLang}`;
  document.getElementById("obsBtnCoach").href = `explore.html${qLang}&quiz=1`;
  document.getElementById("portalTreemap").href = `explore.html${qLang}`;
  document.getElementById("portalPpp").href = `ppp.html?base=${encodeURIComponent(activeCountry)}&lang=${encodeURIComponent(currentLang)}`;
  document.getElementById("portalWef").href = `report-2032.html${qReg}`;
  document.getElementById("teleAiCard").href = `report-2032.html${qReg}`;
  document.getElementById("teleWefCard").href = `report-2032.html${qReg}`;
}

function applyTranslations() {
  document.documentElement.lang = currentLang;
  if (window.__i18n.home_page_title) document.title = window.__i18n.home_page_title;

  document.querySelectorAll("[data-i18n]").forEach(el => {
    const k = el.getAttribute("data-i18n");
    if (window.__i18n[k]) el.textContent = window.__i18n[k];
  });
  const inp = document.getElementById("obsSearchInput");
  if (inp && window.__i18n.home_search_placeholder) {
    inp.placeholder = window.__i18n.home_search_placeholder;
  }
  if (shell) shell.applyTranslations(window.__i18n);
  if (window.updateFunnyFooter) window.updateFunnyFooter();
  syncPortalLinks();
  renderCountryPills();
  if (summaryData) updateLiveCountryTelemetry(activeCountry);
}

function loadLanguage(lang) {
  currentLang = lang;
  const url = new URL(window.location.href);
  url.searchParams.set("lang", lang);
  window.history.replaceState({}, "", url.toString());

  fetch(`i18n/${lang}.json?v=3.1.0`)
    .then(r => r.json())
    .then(dict => {
      window.__i18n = dict;
      applyTranslations();
    })
    .catch(() => {});
}

// Boot
setupInlineSearch();
loadLanguage(currentLang);

Promise.all([
  fetch("eu_map_paths.json").then(r => r.json()),
  fetch("data_summary.json").then(r => r.json()),
  fetch("data_ppp.json").then(r => r.json()),
  fetch("data_pay_matrix.json").then(r => r.json()),
  fetch("data_eu.json").then(r => r.json())
]).then(([paths, summary, ppp, matrix, jobs]) => {
  mapPaths = paths;
  summaryData = summary;
  pppData = ppp;
  payMatrix = matrix;
  euJobs = jobs;
  renderIsometricMap();
  renderCountryPills();
});
