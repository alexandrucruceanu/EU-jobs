/**
 * shell.js — Unified EU-jobs v3.0 App Shell
 * Renders single-row desktop header, Popover Tools menu, native <dialog> ⌘K Command Palette,
 * and mobile persistent bottom navigation bar across all pages.
 */

import {
  EU_REGIONS, EU_LANGS, REGION_FLAG, escHtml, fmtPay, translateJobTitle, showToast
} from "./wef-data.js";

export function initShell(opts = {}) {
  const {
    mountId = "v3-shell-mount",
    activePage = "explore", // "explore" | "map" | "report" | "ppp"
    showRegion = true,
    initialRegion = "eu",
    initialLang = "en",
    onRegionChange = null,
    onLangChange = null,
    onThemeChange = null,
    onOpenQuiz = null,
    onOpenCompare = null,
    onOpenEmbed = null,
    onExportPng = null,
    onExportCsv = null,
    onSelectJob = null,
    onSetView = null,
    onSetWef = null,
    getOccupations = null
  } = opts;

  let curRegion = initialRegion;
  let curLang = initialLang;
  let dict = window.__i18n || {};
  let cmdOccupationsCache = null;

  const _t = (k, fb) => (dict && dict[k]) || fb || k;

  const mount = document.getElementById(mountId);
  if (!mount) return null;

  const qBase = () => `?region=${encodeURIComponent(curRegion)}&lang=${encodeURIComponent(curLang)}`;

  const regionOptionsHtml = EU_REGIONS.map(r =>
    `<option value="${r.code}" data-i18n-region="region_${r.code}">${r.flag} ${r.en}</option>`
  ).join("");

  const langOptionsHtml = EU_LANGS.map(l =>
    `<option value="${l.code}">${l.label}</option>`
  ).join("");

  mount.innerHTML = `
    <header class="v3-header">
      <div class="v3-header-inner">
        <a href="index.html?lang=${encodeURIComponent(curLang)}" class="v3-brand" id="shellBrandLink">
          <picture>
            <source srcset="logo.webp" type="image/webp">
            <img src="logo.png" alt="EU-jobs" width="34" height="34">
          </picture>
          <span>EU-jobs</span>
          <span class="v3-version-pill">v3.1</span>
        </a>

        <nav class="v3-nav" aria-label="Primary">
          <a href="index.html?lang=${encodeURIComponent(curLang)}" id="shellNavHome" ${activePage === "home" ? 'aria-current="page"' : ""}>
            <span aria-hidden="true">✦</span> <span class="nav-txt" data-shell-i18n="nav_home">Home</span>
          </a>
          <a href="explore.html${qBase()}" id="shellNavExplore" ${activePage === "explore" ? 'aria-current="page"' : ""}>
            <span aria-hidden="true">▤</span> <span class="nav-txt" data-shell-i18n="nav_explore">Explore</span>
          </a>
          <a href="map.html?lang=${encodeURIComponent(curLang)}" id="shellNavMap" ${activePage === "map" ? 'aria-current="page"' : ""}>
            <span aria-hidden="true">🗺</span> <span class="nav-txt" data-shell-i18n="nav_map_short">Europe Map</span>
          </a>
          <a href="report-2032.html${qBase()}" id="shellNavReport" ${activePage === "report" ? 'aria-current="page"' : ""}>
            <span aria-hidden="true">📊</span> <span class="nav-txt" data-shell-i18n="nav_wef_short">WEF 2032</span>
          </a>
          <a href="ppp.html?base=${encodeURIComponent(curRegion === "eu" ? "es" : curRegion)}&lang=${encodeURIComponent(curLang)}" id="shellNavPpp" ${activePage === "ppp" ? 'aria-current="page"' : ""}>
            <span aria-hidden="true">💶</span> <span class="nav-txt" data-shell-i18n="nav_ppp">PPP Salaries</span>
          </a>
          <button type="button" id="shellNavQuizBtn" class="nav-coach-pill">
            <span aria-hidden="true">⚡</span> <span class="nav-txt" data-shell-i18n="nav_check_short">Check Job</span>
          </button>
        </nav>

        <div class="v3-utils">
          ${showRegion ? `
            <label for="regionSelect" class="visually-hidden">EU Region</label>
            <select id="regionSelect" class="v3-select" aria-label="EU Region">${regionOptionsHtml}</select>
          ` : ""}
          <label for="languageSelect" class="visually-hidden">Language</label>
          <select id="languageSelect" class="v3-select lang-compact" aria-label="Language">${langOptionsHtml}</select>

          <button type="button" id="shellCmdBtn" class="v3-icon-btn" aria-label="Open Quick Command Palette">
            <span aria-hidden="true">🔍</span>
            <span class="v3-cmd-txt" data-shell-i18n="cmd_btn">Search</span>
            <kbd class="v3-kbd">⌘K</kbd>
          </button>

          <button type="button" id="themeToggleBtn" class="v3-icon-btn" aria-label="Toggle color theme">
            <span id="themeIcon" aria-hidden="true">☀️</span>
          </button>

          <button type="button" id="shellToolsBtn" class="v3-icon-btn v3-tools-anchor" popovertarget="shellToolsMenu" aria-label="More tools">
            <span aria-hidden="true">⋯</span>
          </button>
          <ul id="shellToolsMenu" class="v3-tools-menu" popover="auto">
            <li><button type="button" id="toolCompareBtn"><span aria-hidden="true">⚖️</span> <span data-shell-i18n="btn_compare">Compare Countries</span></button></li>
            <li><button type="button" id="toolEmbedBtn"><span aria-hidden="true">&lt;/&gt;</span> <span data-shell-i18n="btn_embed">Embed</span></button></li>
            ${onExportPng ? `<li><button type="button" id="toolExportPngBtn"><span aria-hidden="true">📸</span> <span data-shell-i18n="export_png">Export PNG</span></button></li>` : ""}
            ${onExportCsv ? `<li><button type="button" id="toolExportCsvBtn"><span aria-hidden="true">⬇</span> <span data-shell-i18n="export_csv">Export CSV</span></button></li>` : ""}
            <li class="v3-tools-sep" aria-hidden="true"></li>
            <li><a href="https://buymeacoffee.com/alexander_th" target="_blank" rel="noopener"><span aria-hidden="true">☕</span> <span>Buy Me a Coffee</span></a></li>
            <li><a href="https://github.com/alexandrucruceanu/EU-jobs" target="_blank" rel="noopener"><span aria-hidden="true">⭐</span> <span>GitHub (MIT)</span></a></li>
          </ul>
        </div>
      </div>
    </header>

    <!-- Mobile Persistent Bottom Navigation Bar -->
    <nav class="v3-mobile-nav" aria-label="Mobile Primary">
      <div class="v3-mobile-nav-inner">
        <a href="index.html?lang=${encodeURIComponent(curLang)}" id="mobNavHome" ${activePage === "home" ? 'aria-current="page"' : ""}>
          <span class="mob-ico" aria-hidden="true">✦</span>
          <span data-shell-i18n="nav_home">Home</span>
        </a>
        <a href="explore.html${qBase()}" id="mobNavExplore" ${activePage === "explore" ? 'aria-current="page"' : ""}>
          <span class="mob-ico" aria-hidden="true">▤</span>
          <span data-shell-i18n="nav_explore">Explore</span>
        </a>
        <a href="report-2032.html${qBase()}" id="mobNavReport" ${activePage === "report" ? 'aria-current="page"' : ""}>
          <span class="mob-ico" aria-hidden="true">📊</span>
          <span data-shell-i18n="nav_wef_short">WEF 2032</span>
        </a>
        <a href="ppp.html?base=${encodeURIComponent(curRegion === "eu" ? "es" : curRegion)}&lang=${encodeURIComponent(curLang)}" id="mobNavPpp" ${activePage === "ppp" ? 'aria-current="page"' : ""}>
          <span class="mob-ico" aria-hidden="true">💶</span>
          <span data-shell-i18n="nav_ppp">PPP</span>
        </a>
        <button type="button" id="mobNavQuizBtn">
          <span class="mob-ico" aria-hidden="true">⚡</span>
          <span data-shell-i18n="nav_check_short">Check Job</span>
        </button>
      </div>
    </nav>

    <!-- Native <dialog> Quick Command Palette (⌘K) -->
    <dialog id="cmdPaletteDialog" closedby="any" aria-labelledby="cmdDialogTitle">
      <h1 id="cmdDialogTitle" class="visually-hidden" data-shell-i18n="cmd_title">Quick Command Palette</h1>
      <div class="cmd-head">
        <span aria-hidden="true">🔍</span>
        <input type="search" id="cmdPaletteInput" class="cmd-input" autofocus autocomplete="off" placeholder="Search 436 occupations, 27 EU countries, or actions...">
        <button type="button" class="cmd-esc-btn" id="cmdCloseBtn">ESC</button>
      </div>
      <div class="cmd-results" id="cmdPaletteResults" role="listbox" aria-label="Command search results"></div>
      <div class="cmd-footer">
        <span><kbd class="v3-kbd">↑↓</kbd> <span data-shell-i18n="cmd_hint_nav">Navigate</span></span>
        <span><kbd class="v3-kbd">↵</kbd> <span data-shell-i18n="cmd_hint_select">Select</span></span>
        <span><kbd class="v3-kbd">ESC</kbd> <span data-shell-i18n="cmd_hint_close">Close</span></span>
      </div>
    </dialog>
  `;

  // Sync initial select values & theme
  const regionSel = document.getElementById("regionSelect");
  const langSel = document.getElementById("languageSelect");
  if (regionSel) regionSel.value = curRegion;
  if (langSel) langSel.value = curLang;

  function applyTheme(theme, notify = true) {
    document.documentElement.setAttribute("data-theme", theme);
    localStorage.setItem("eu_jobs_theme", theme);
    const ico = document.getElementById("themeIcon");
    if (ico) ico.textContent = theme === "light" ? "🌙" : "☀️";
    if (notify && onThemeChange) onThemeChange(theme);
  }
  applyTheme(localStorage.getItem("eu_jobs_theme") || "dark", false);

  document.getElementById("themeToggleBtn").addEventListener("click", () => {
    const cur = document.documentElement.getAttribute("data-theme") || "dark";
    applyTheme(cur === "dark" ? "light" : "dark", true);
  });

  // Update cross-page navigation links with current region & lang
  function syncNavLinks() {
    const q = qBase();
    const qLang = "?lang=" + encodeURIComponent(curLang);
    const pppBase = curRegion === "eu" ? "es" : curRegion;
    const setHref = (id, href) => { const el = document.getElementById(id); if (el) el.href = href; };
    setHref("shellBrandLink", "index.html" + qLang);
    setHref("shellNavHome", "index.html" + qLang);
    setHref("mobNavHome", "index.html" + qLang);
    setHref("shellNavExplore", "explore.html" + q);
    setHref("mobNavExplore", "explore.html" + q);
    setHref("shellNavMap", "map.html" + qLang);
    setHref("shellNavReport", "report-2032.html" + q);
    setHref("mobNavReport", "report-2032.html" + q);
    setHref("shellNavPpp", `ppp.html?base=${encodeURIComponent(pppBase)}&lang=${encodeURIComponent(curLang)}`);
    setHref("mobNavPpp", `ppp.html?base=${encodeURIComponent(pppBase)}&lang=${encodeURIComponent(curLang)}`);
  }

  if (regionSel) {
    regionSel.addEventListener("change", (e) => {
      curRegion = e.target.value;
      syncNavLinks();
      if (onRegionChange) onRegionChange(curRegion);
    });
  }
  if (langSel) {
    langSel.addEventListener("change", (e) => {
      curLang = e.target.value;
      syncNavLinks();
      if (onLangChange) onLangChange(curLang);
    });
  }

  // Trigger Quiz / Compare / Embed / Export
  const triggerQuiz = () => {
    if (onOpenQuiz) onOpenQuiz();
    else window.location.href = `explore.html${qBase()}&quiz=1`;
  };
  document.getElementById("shellNavQuizBtn").addEventListener("click", triggerQuiz);
  document.getElementById("mobNavQuizBtn").addEventListener("click", triggerQuiz);

  const toolsMenu = document.getElementById("shellToolsMenu");
  const closeTools = () => { try { if (toolsMenu.matches(":popover-open")) toolsMenu.hidePopover(); } catch (_) {} };

  document.getElementById("toolCompareBtn").addEventListener("click", () => {
    closeTools();
    if (onOpenCompare) onOpenCompare();
    else window.location.href = `explore.html${qBase()}&compare=1`;
  });
  document.getElementById("toolEmbedBtn").addEventListener("click", () => {
    closeTools();
    if (onOpenEmbed) onOpenEmbed();
    else window.location.href = `explore.html${qBase()}&embed=1`;
  });
  const expPng = document.getElementById("toolExportPngBtn");
  if (expPng && onExportPng) expPng.addEventListener("click", () => { closeTools(); onExportPng(); });
  const expCsv = document.getElementById("toolExportCsvBtn");
  if (expCsv && onExportCsv) expCsv.addEventListener("click", () => { closeTools(); onExportCsv(); });

  // Safari fallback for closedby="any" (Modern Web Guidance)
  const cmdDialog = document.getElementById("cmdPaletteDialog");
  if (!("closedBy" in HTMLDialogElement.prototype)) {
    let pressedOutside = false;
    const isOut = (e) => {
      const r = cmdDialog.getBoundingClientRect();
      return e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom;
    };
    cmdDialog.addEventListener("pointerdown", (e) => { pressedOutside = isOut(e); });
    cmdDialog.addEventListener("pointerup", (e) => { if (pressedOutside && isOut(e)) cmdDialog.close(); });
  }

  // Command Palette logic
  const cmdInput = document.getElementById("cmdPaletteInput");
  const cmdResults = document.getElementById("cmdPaletteResults");
  let cmdFlatItems = [];
  let cmdSelectedIdx = 0;

  async function ensureCmdOccupations() {
    if (getOccupations) {
      const live = getOccupations();
      if (live && live.length > 0) return live;
    }
    if (cmdOccupationsCache) return cmdOccupationsCache;
    try {
      const res = await fetch(`data_${curRegion}.json`);
      cmdOccupationsCache = await res.json();
      return cmdOccupationsCache;
    } catch (_) {
      return [];
    }
  }

  function renderCmdSelection() {
    const btns = cmdResults.querySelectorAll(".cmd-item");
    btns.forEach((b, i) => b.classList.toggle("selected", i === cmdSelectedIdx));
    if (btns[cmdSelectedIdx]) btns[cmdSelectedIdx].scrollIntoView({ block: "nearest" });
  }

  async function updateCmdList() {
    const q = (cmdInput.value || "").trim().toLowerCase();
    const occs = await ensureCmdOccupations();
    cmdFlatItems = [];
    let html = "";

    // 1. Occupations
    const matchedOccs = occs.filter(d => {
      if (!q) return ["2512", "2221", "2411", "4311", "5230"].includes(String(d.code));
      const loc = translateJobTitle(d.title, dict).toLowerCase();
      return loc.includes(q) || d.title.toLowerCase().includes(q) || String(d.code || "").includes(q);
    }).slice(0, 6);

    if (matchedOccs.length > 0) {
      html += `<div class="cmd-group-label">${escHtml(_t("cmd_group_occ", "Occupations"))}</div>`;
      matchedOccs.forEach(d => {
        const idx = cmdFlatItems.length;
        cmdFlatItems.push({
          run: () => {
            if (onSelectJob) onSelectJob(d);
            else window.location.href = `explore.html${qBase()}&job=${encodeURIComponent(d.code || d.slug)}`;
          }
        });
        const expText = d.exposure != null ? `${d.exposure}/10 AI` : "";
        html += `<button type="button" class="cmd-item" data-cmd-idx="${idx}" role="option">
          <span class="cmd-item-left"><span aria-hidden="true">💼</span><span class="cmd-item-title">${escHtml(translateJobTitle(d.title, dict))}</span></span>
          <span class="cmd-item-meta">${expText} · ${fmtPay(d.pay)}</span>
        </button>`;
      });
    }

    // 2. Countries
    const matchedCountries = EU_REGIONS.filter(r => {
      const label = (_t("region_" + r.code, r.en)).toLowerCase();
      return !q ? ["eu", "es", "de", "fr"].includes(r.code) : (label.includes(q) || r.en.toLowerCase().includes(q) || r.code === q);
    }).slice(0, 4);

    if (matchedCountries.length > 0) {
      html += `<div class="cmd-group-label">${escHtml(_t("cmd_group_countries", "Countries & Benchmarks"))}</div>`;
      matchedCountries.forEach(r => {
        const idx = cmdFlatItems.length;
        cmdFlatItems.push({
          run: () => {
            curRegion = r.code;
            if (regionSel) regionSel.value = r.code;
            syncNavLinks();
            if (onRegionChange) onRegionChange(r.code);
            else window.location.href = `explore.html?region=${encodeURIComponent(r.code)}&lang=${encodeURIComponent(curLang)}`;
          }
        });
        html += `<button type="button" class="cmd-item" data-cmd-idx="${idx}" role="option">
          <span class="cmd-item-left"><span aria-hidden="true">${r.flag}</span><span class="cmd-item-title">${escHtml(_t("region_" + r.code, r.en))}</span></span>
          <span class="cmd-item-meta">${r.code.toUpperCase()}</span>
        </button>`;
      });
    }

    // 3. Quick Actions
    const actions = [
      { icon: "📊", label: _t("cmd_act_report", "Read WEF 2027–2032 Interactive Report"), run: () => { window.location.href = `report-2032.html${qBase()}`; } },
      { icon: "💶", label: _t("cmd_act_ppp", "Open EU PPP Relocation Simulator"), run: () => { window.location.href = `ppp.html?base=${encodeURIComponent(curRegion === "eu" ? "es" : curRegion)}&lang=${encodeURIComponent(curLang)}`; } },
      { icon: "🚀", label: _t("cmd_act_wef_growth", "Filter by WEF 2032 Fastest-Growing"), run: () => { if (onSetWef) onSetWef("growth"); else window.location.href = `explore.html${qBase()}&wef=growth`; } },
      { icon: "📋", label: _t("cmd_act_table", "Switch to Sortable Data Table"), run: () => { if (onSetView) onSetView("table"); else window.location.href = `explore.html${qBase()}&view=table`; } },
      { icon: "⚡", label: _t("cmd_act_quiz", "Open Personal AI Career Coach"), run: triggerQuiz },
      { icon: "⚖️", label: _t("cmd_act_compare", "Compare Two EU Countries"), run: () => { if (onOpenCompare) onOpenCompare(); else window.location.href = `explore.html${qBase()}&compare=1`; } }
    ];
    if (onExportCsv) {
      actions.push({ icon: "⬇", label: _t("cmd_act_export_csv", "Export Filtered Occupations to CSV"), run: onExportCsv });
    }

    const matchedActions = actions.filter(a => !q || a.label.toLowerCase().includes(q)).slice(0, 5);
    if (matchedActions.length > 0) {
      html += `<div class="cmd-group-label">${escHtml(_t("cmd_group_actions", "Quick Actions"))}</div>`;
      matchedActions.forEach(a => {
        const idx = cmdFlatItems.length;
        cmdFlatItems.push(a);
        html += `<button type="button" class="cmd-item" data-cmd-idx="${idx}" role="option">
          <span class="cmd-item-left"><span aria-hidden="true">${a.icon}</span><span class="cmd-item-title">${escHtml(a.label)}</span></span>
          <span class="cmd-item-meta">↵</span>
        </button>`;
      });
    }

    if (!cmdFlatItems.length) {
      html = `<div style="padding:20px; text-align:center; color:var(--fg2); font-size:13.5px;">${escHtml(_t("cmd_no_results", "No results found."))}</div>`;
    }

    cmdResults.innerHTML = html;
    cmdSelectedIdx = 0;
    renderCmdSelection();
    cmdResults.querySelectorAll(".cmd-item").forEach(btn => {
      btn.addEventListener("click", () => {
        const i = parseInt(btn.dataset.cmdIdx, 10);
        cmdDialog.close();
        if (cmdFlatItems[i]) cmdFlatItems[i].run();
      });
    });
  }

  function openCmdPalette() {
    cmdInput.value = "";
    cmdDialog.showModal();
    cmdInput.focus();
    updateCmdList();
  }

  document.getElementById("shellCmdBtn").addEventListener("click", openCmdPalette);
  document.getElementById("cmdCloseBtn").addEventListener("click", () => cmdDialog.close());
  cmdInput.addEventListener("input", updateCmdList);

  cmdInput.addEventListener("keydown", (e) => {
    if (e.key === "ArrowDown") {
      e.preventDefault();
      if (cmdFlatItems.length) cmdSelectedIdx = (cmdSelectedIdx + 1) % cmdFlatItems.length;
      renderCmdSelection();
    } else if (e.key === "ArrowUp") {
      e.preventDefault();
      if (cmdFlatItems.length) cmdSelectedIdx = (cmdSelectedIdx - 1 + cmdFlatItems.length) % cmdFlatItems.length;
      renderCmdSelection();
    } else if (e.key === "Enter" && cmdFlatItems[cmdSelectedIdx]) {
      e.preventDefault();
      const target = cmdFlatItems[cmdSelectedIdx];
      cmdDialog.close();
      target.run();
    }
  });

  // Global keyboard shortcut: Cmd+K / Ctrl+K
  document.addEventListener("keydown", (e) => {
    if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") {
      e.preventDefault();
      if (cmdDialog.open) cmdDialog.close();
      else openCmdPalette();
    }
  });

  // Public API for pages to update translations & region/lang
  return {
    applyTranslations(newDict) {
      dict = newDict || window.__i18n || {};
      mount.querySelectorAll("[data-shell-i18n]").forEach(el => {
        const k = el.getAttribute("data-shell-i18n");
        if (dict[k]) el.textContent = dict[k];
      });
      if (regionSel) {
        Array.from(regionSel.options).forEach(opt => {
          const code = opt.value;
          const flag = REGION_FLAG[code] || "";
          const tr = dict["region_" + code] || opt.textContent;
          const clean = tr.replace(/\s*\([A-Z]{2}\)$/, "");
          opt.textContent = `${flag} ${clean}`;
        });
      }
      cmdInput.placeholder = _t("cmd_placeholder", "Search 436 occupations, 27 EU countries, or actions...");
    },
    setRegion(code) {
      curRegion = code;
      if (regionSel) regionSel.value = code;
      cmdOccupationsCache = null;
      syncNavLinks();
    },
    setLang(code) {
      curLang = code;
      if (langSel) langSel.value = code;
      syncNavLinks();
    },
    openCmdPalette,
    showToast
  };
}
