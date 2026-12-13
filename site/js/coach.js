/**
 * coach.js — Personal AI Career Coach v2 + Semantic Occupation Matcher
 * + Dual Card Exporter Studio (1200x630 LinkedIn/X + 1080x1920 9:16 Instagram/TikTok Story).
 */

import { exposureColor } from "./colors.js";
import {
  EU_REGIONS, REGION_FLAG, SECTOR_PIVOT_CODES,
  escHtml, fmtPay, getWefTag, showToast, translateJobTitle
} from "./wef-data.js";

const COMMON_ALIASES = {
  "prompt engineer": "2512", "ai engineer": "2512", "machine learning": "2512", "ml engineer": "2512",
  "data scientist": "2120", "data analyst": "2511", "data engineer": "2511", "frontend": "2513",
  "backend": "2512", "fullstack": "2512", "full stack": "2512", "software engineer": "2512",
  "developer": "2512", "programador": "2514", "react": "2513", "python": "2514",
  "devops": "2529", "cloud engineer": "2529", "cybersecurity": "2529", "ciberseguridad": "2529",
  "scrum master": "1219", "product manager": "1219", "product owner": "1219",
  "growth hacker": "2431", "seo specialist": "2431", "community manager": "2431", "social media": "2431",
  "content creator": "2642", "creador de contenido": "2642", "influencer": "2642", "youtuber": "2642",
  "ux designer": "2166", "ui designer": "2166", "product designer": "2166", "graphic designer": "2166",
  "barista": "5132", "bartender": "5132", "camarero": "5131", "waiter": "5131",
  "cocinero": "5120", "chef": "5120", "uber": "8322", "taxi": "8322", "delivery": "9331", "rider": "9331",
  "recruiter": "2423", "hr": "2423", "recursos humanos": "2423", "copywriter": "2641", "redactor": "2641",
  "translator": "2643", "traductor": "2643", "lawyer": "2611", "abogado": "2611", "paralegal": "3411",
  "nurse": "2221", "enfermero": "2221", "enfermera": "2221", "doctor": "2211", "medico": "2211",
  "dentist": "2261", "electrician": "7411", "electricista": "7411", "plumber": "7126", "fontanero": "7126",
  "mechanic": "7231", "carpenter": "7115", "accountant": "2411", "contable": "2411",
  "auditor": "2411", "bookkeeper": "4311", "cashier": "5230", "cajero": "5230",
  "receptionist": "4226", "recepcionista": "4226", "trader": "3311", "broker": "3311"
};

export function initCareerCoach({ getData, getDict, getRegion, onInspectJob }) {
  const dialog = document.getElementById("coachDialog");
  const jobInput = document.getElementById("coachJobInput");
  const acList = document.getElementById("coachAutocomplete");
  const countrySel = document.getElementById("coachCountrySelect");
  const salaryInput = document.getElementById("coachSalaryInput");
  const aiMatchBox = document.getElementById("coachAiMatchBox");
  const aiMatchGrid = document.getElementById("coachAiMatchGrid");
  const workspace = document.getElementById("coachWorkspace");
  const previewCanvas = document.getElementById("coachCardCanvas");

  let activeJob = null;
  let customTitle = "";
  let cardMode = "landscape"; // "landscape" (1200x630) | "story" (1080x1920)
  let countryDataCache = {};

  const _t = (k, fb) => (getDict() && getDict()[k]) || fb || k;

  // Populate country selector
  countrySel.innerHTML = EU_REGIONS.map(r => `<option value="${r.code}">${r.flag} ${r.en}</option>`).join("");

  // Safari closedby="any" fallback
  if (!("closedBy" in HTMLDialogElement.prototype)) {
    let pressedOutside = false;
    const isOut = (e) => {
      const r = dialog.getBoundingClientRect();
      return e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom;
    };
    dialog.addEventListener("pointerdown", (e) => { pressedOutside = isOut(e); });
    dialog.addEventListener("pointerup", (e) => { if (pressedOutside && isOut(e)) dialog.close(); });
  }

  function scoreSemanticMatch(query, item) {
    const dict = getDict();
    const q = query.toLowerCase().trim();
    const title = translateJobTitle(item.title, dict).toLowerCase();
    const raw = (item.title || "").toLowerCase();
    const slug = (item.slug || "").toLowerCase();
    const code = String(item.code || "");
    const rationale = (item.exposure_rationale || "").toLowerCase();
    const cat = (item.category || "").toLowerCase();

    for (const [alias, targetCode] of Object.entries(COMMON_ALIASES)) {
      if ((q.includes(alias) || alias.includes(q)) && code === targetCode) return 0.98;
    }
    if (title === q || raw === q) return 0.99;
    if (title.includes(q) || raw.includes(q)) return 0.93;
    if (q.includes(title) || q.includes(raw)) return 0.90;

    const qTokens = q.split(/[\s,_\-\/]+/).filter(t => t.length > 2);
    const tTokens = `${title} ${raw} ${slug} ${cat}`.split(/[\s,_\-\/]+/).filter(t => t.length > 2);
    let hits = 0;
    for (const qt of qTokens) {
      if (tTokens.some(tt => tt.includes(qt) || qt.includes(tt))) hits++;
    }
    const tokenScore = qTokens.length ? (hits / qTokens.length) * 0.85 : 0;
    let bonus = 0;
    for (const qt of qTokens) if (rationale.includes(qt)) bonus += 0.05;
    return Math.min(0.95, tokenScore + bonus);
  }

  async function getRegionItems(code) {
    if (code === getRegion() && getData().length) return getData();
    if (countryDataCache[code]) return countryDataCache[code];
    const arr = await fetch(`data_${code}.json`).then(r => r.json());
    countryDataCache[code] = arr;
    return arr;
  }

  function buildReskillingSteps(exp) {
    if (exp >= 7) {
      return [
        { text: _t("coach_step1_high", "Master AI Literacy & Prompt Engineering (82%)"), badge: "82%", col: "var(--accent)" },
        { text: _t("coach_step2_high", "Automate Routine Digital Workflows & Data Pipelines (80%)"), badge: "80%", col: "var(--purple)" },
        { text: _t("coach_step3_high", "Build Analytical, Systems Thinking & Advisory Skills (59%)"), badge: "59%", col: "var(--amber)" }
      ];
    }
    if (exp >= 4) {
      return [
        { text: _t("coach_step1_mid", "Adopt AI Copilots to Multiply Daily Productivity (82%)"), badge: "82%", col: "var(--accent)" },
        { text: _t("coach_step2_mid", "Combine Tech Literacy with Human Judgment (64%)"), badge: "64%", col: "var(--purple)" },
        { text: _t("coach_step3_mid", "Strengthen Leadership, Creativity & Strategy (62%)"), badge: "62%", col: "var(--green)" }
      ];
    }
    return [
      { text: _t("coach_step1_low", "Use Lightweight AI Tools for Scheduling & Admin (82%)"), badge: "82%", col: "var(--accent)" },
      { text: _t("coach_step2_low", "Leverage Physical & Interpersonal Mastery as Your Moat"), badge: "Moat", col: "var(--green)" },
      { text: _t("coach_step3_low", "Add Digital Diagnostics & Team Leadership (54%)"), badge: "54%", col: "var(--amber)" }
    ];
  }

  async function renderCoachingDashboard(job, displayCustom = "") {
    activeJob = job;
    customTitle = displayCustom;
    aiMatchBox.style.display = "none";
    workspace.style.display = "grid";

    const dict = getDict();
    const cCode = countrySel.value || getRegion();
    const items = await getRegionItems(cCode);
    const localJob = items.find(x => String(x.code) === String(job.code)) || job;
    const byCode = Object.fromEntries(items.map(x => [String(x.code), x]));

    const exp = localJob.exposure != null ? localJob.exposure : 5;
    const pay = localJob.pay || 0;
    const userSal = parseFloat(salaryInput.value) || null;
    const wef = getWefTag(localJob.code);
    const titleStr = customTitle || translateJobTitle(localJob.title, dict);
    const flag = REGION_FLAG[cCode] || "🇪🇺";
    const regName = (_t("region_" + cCode, cCode.toUpperCase())).replace(/\s*\([A-Z]{2}\)$/, "");

    document.getElementById("coachActiveSubtitle").textContent = `${titleStr} · ISCO ${localJob.code || "—"} · ${flag} ${regName}`;

    // KPI boxes
    const expEl = document.getElementById("coachExpVal");
    expEl.textContent = `${exp}/10`;
    expEl.style.color = exposureColor(exp, 1);

    const badgeEl = document.getElementById("coachWefBadge");
    if (wef === "lost") {
      badgeEl.textContent = _t("wef_badge_lost", "WEF Top 10 Displaced");
      badgeEl.style.color = "var(--red)";
    } else if (wef === "growth") {
      badgeEl.textContent = _t("wef_badge_growth", "WEF Fastest-Growing");
      badgeEl.style.color = "var(--accent)";
    } else if (wef === "volume") {
      badgeEl.textContent = _t("wef_badge_volume", "WEF High Volume Growth");
      badgeEl.style.color = "var(--green)";
    } else {
      badgeEl.textContent = exp >= 7 ? _t("quiz_result_badge_high", "High Restructuring") : exp >= 4 ? _t("quiz_result_badge_mid", "AI Augmentation") : _t("quiz_result_badge_low", "Shielded Role");
      badgeEl.style.color = exposureColor(exp, 1);
    }

    document.getElementById("coachPayVal").textContent = fmtPay(userSal || pay);

    // 3-Step Reskilling Plan
    const steps = buildReskillingSteps(exp);
    document.getElementById("coachStepsList").innerHTML = steps.map((s, idx) => `
      <div class="coach-step">
        <span><strong>${idx + 1}.</strong> ${escHtml(s.text)}</span>
        <span style="padding:2px 8px;border-radius:999px;font-size:11px;font-weight:700;background:var(--bg3);color:${s.col};white-space:nowrap;">${escHtml(s.badge)}</span>
      </div>`).join("");

    // 2 High-Growth EU Pivot Roles
    const pivotCodes = SECTOR_PIVOT_CODES[localJob.category] || SECTOR_PIVOT_CODES.default;
    const pivots = pivotCodes.map(c => byCode[c]).filter(Boolean);
    document.getElementById("coachPivotsGrid").innerHTML = pivots.map(p => {
      const delta = (p.pay || 0) - pay;
      const deltaStr = `${delta >= 0 ? "+" : "−"}€${Math.abs(Math.round(delta)).toLocaleString("en-US")}/yr`;
      return `<button type="button" class="coach-pivot-card" data-pivot-code="${escHtml(p.code)}">
        <div style="font-weight:700;font-size:13px;margin-bottom:4px;">${escHtml(translateJobTitle(p.title, dict))} ↗</div>
        <div style="display:flex;justify-content:space-between;font-size:12px;">
          <span style="color:var(--green);font-weight:700;">${deltaStr}</span>
          <span style="color:var(--fg2);">${fmtPay(p.pay)} · AI ${p.exposure}/10</span>
        </div>
      </button>`;
    }).join("");

    document.querySelectorAll("#coachPivotsGrid .coach-pivot-card").forEach(btn => {
      btn.addEventListener("click", () => {
        const target = getData().find(x => String(x.code) === btn.dataset.pivotCode);
        dialog.close();
        if (target && onInspectJob) onInspectJob(target);
      });
    });

    // Draw Export Card
    drawCareerCard(localJob, titleStr, flag + " " + regName, userSal || pay, pivots[0] ? translateJobTitle(pivots[0].title, dict) : "Process Automation");
  }

  function drawCareerCard(job, titleStr, countryLabel, payVal, topPivotTitle) {
    const isStory = cardMode === "story";
    const W = isStory ? 1080 : 1200;
    const H = isStory ? 1920 : 630;
    previewCanvas.width = W;
    previewCanvas.height = H;
    const ctx = previewCanvas.getContext("2d");

    const exp = job.exposure != null ? job.exposure : 5;
    const expCol = exposureColor(exp, 1);

    const bg = ctx.createLinearGradient(0, 0, W, H);
    bg.addColorStop(0, "#090910");
    bg.addColorStop(0.5, "#111428");
    bg.addColorStop(1, "#090a12");
    ctx.fillStyle = bg;
    ctx.fillRect(0, 0, W, H);

    // Top gradient bar
    const topG = ctx.createLinearGradient(0, 0, W, 0);
    topG.addColorStop(0, "#3b82f6");
    topG.addColorStop(0.5, "#a855f7");
    topG.addColorStop(1, "#10b981");
    ctx.fillStyle = topG;
    ctx.fillRect(0, 0, W, isStory ? 12 : 6);

    if (isStory) {
      // 9:16 Vertical Neon Instagram/TikTok Story Card (1080x1920)
      ctx.textAlign = "center";
      ctx.fillStyle = "#60a5fa";
      ctx.font = "700 28px -apple-system, system-ui, sans-serif";
      ctx.fillText("EU-JOBS × WEF 2027–2032", W / 2, 160);

      ctx.fillStyle = "#94a3b8";
      ctx.font = "600 32px -apple-system, system-ui, sans-serif";
      ctx.fillText(countryLabel, W / 2, 220);

      ctx.fillStyle = "#ffffff";
      ctx.font = "800 54px -apple-system, system-ui, sans-serif";
      ctx.fillText(titleStr.slice(0, 30), W / 2, 340);

      ctx.fillStyle = "#cbd5e1";
      ctx.font = "700 34px -apple-system, system-ui, sans-serif";
      ctx.fillText(_t("coach_story_headline", "MY 2032 AI SCORE").toUpperCase(), W / 2, 500);

      // Glowing Ring Gauge
      const cx = W / 2, cy = 830, rad = 220;
      ctx.beginPath();
      ctx.arc(cx, cy, rad, 0, Math.PI * 2);
      ctx.strokeStyle = "rgba(255,255,255,0.09)";
      ctx.lineWidth = 34;
      ctx.stroke();

      ctx.beginPath();
      ctx.arc(cx, cy, rad, -Math.PI / 2, -Math.PI / 2 + (Math.PI * 2 * (exp / 10)));
      ctx.strokeStyle = expCol;
      ctx.lineWidth = 34;
      ctx.lineCap = "round";
      ctx.stroke();

      ctx.fillStyle = expCol;
      ctx.font = "900 132px -apple-system, system-ui, sans-serif";
      ctx.fillText(`${exp}/10`, cx, cy + 44);

      // Salary & Pivot boxes
      ctx.fillStyle = "rgba(255,255,255,0.05)";
      ctx.strokeStyle = "rgba(255,255,255,0.16)";
      ctx.lineWidth = 2;
      ctx.beginPath(); ctx.roundRect(96, 1170, W - 192, 180, 20); ctx.fill(); ctx.stroke();
      ctx.fillStyle = "#94a3b8";
      ctx.font = "600 28px -apple-system, system-ui, sans-serif";
      ctx.fillText(_t("country_pay", "Median Annual Pay"), W / 2, 1234);
      ctx.fillStyle = "#ffffff";
      ctx.font = "800 62px -apple-system, system-ui, sans-serif";
      ctx.fillText(fmtPay(payVal), W / 2, 1312);

      ctx.fillStyle = "rgba(16,185,129,0.12)";
      ctx.strokeStyle = "rgba(16,185,129,0.45)";
      ctx.beginPath(); ctx.roundRect(96, 1390, W - 192, 190, 20); ctx.fill(); ctx.stroke();
      ctx.fillStyle = "#34d399";
      ctx.font = "700 28px -apple-system, system-ui, sans-serif";
      ctx.fillText(`${_t("coach_story_pivot", "Top EU Pivot").toUpperCase()} · WEF 2032`, W / 2, 1456);
      ctx.fillStyle = "#ffffff";
      ctx.font = "800 42px -apple-system, system-ui, sans-serif";
      ctx.fillText(topPivotTitle.slice(0, 32), W / 2, 1526);

      ctx.fillStyle = "#64748b";
      ctx.font = "600 28px -apple-system, system-ui, sans-serif";
      ctx.fillText("eu-jobs.alexandrucruceanu.com", W / 2, 1820);
      ctx.textAlign = "left";
    } else {
      // 1200x630 Horizontal LinkedIn / X Card
      ctx.textAlign = "left";
      ctx.fillStyle = "#60a5fa";
      ctx.font = "700 16px -apple-system, system-ui, sans-serif";
      ctx.fillText(`EU-JOBS × WEF 2027–2032  ·  ${countryLabel.toUpperCase()}`, 54, 62);

      ctx.fillStyle = "#ffffff";
      ctx.font = "800 40px -apple-system, system-ui, sans-serif";
      ctx.fillText(titleStr.slice(0, 40), 54, 122);

      ctx.fillStyle = "#94a3b8";
      ctx.font = "500 18px -apple-system, system-ui, sans-serif";
      ctx.fillText(`ISCO-08 ${job.code || "—"}  ·  ${_t("country_pay", "Median Pay")}: ${fmtPay(payVal)}`, 54, 160);

      // Left rationale + pivot
      ctx.fillStyle = "rgba(255,255,255,0.045)";
      ctx.strokeStyle = "rgba(255,255,255,0.14)";
      ctx.lineWidth = 1;
      ctx.beginPath(); ctx.roundRect(54, 198, 740, 220, 12); ctx.fill(); ctx.stroke();

      ctx.fillStyle = "#cbd5e1";
      ctx.font = "500 17px -apple-system, system-ui, sans-serif";
      const words = (job.exposure_rationale || "").split(" ");
      let line = "", y = 240;
      for (const w of words) {
        const test = line ? line + " " + w : w;
        if (ctx.measureText(test).width > 690 && y < 390) {
          ctx.fillText(line, 76, y); line = w; y += 28;
        } else line = test;
      }
      if (line && y <= 398) ctx.fillText(line.slice(0, 88), 76, y);

      ctx.fillStyle = "rgba(16,185,129,0.14)";
      ctx.strokeStyle = "rgba(16,185,129,0.45)";
      ctx.beginPath(); ctx.roundRect(54, 444, 740, 90, 12); ctx.fill(); ctx.stroke();
      ctx.fillStyle = "#34d399";
      ctx.font = "700 14px -apple-system, system-ui, sans-serif";
      ctx.fillText(`${_t("coach_story_pivot", "TOP EU PIVOT").toUpperCase()} · WEF 2032`, 76, 476);
      ctx.fillStyle = "#ffffff";
      ctx.font = "700 22px -apple-system, system-ui, sans-serif";
      ctx.fillText(topPivotTitle.slice(0, 48), 76, 512);

      // Right Score Ring
      const cx = 990, cy = 340, rad = 128;
      ctx.beginPath(); ctx.arc(cx, cy, rad, 0, Math.PI * 2);
      ctx.strokeStyle = "rgba(255,255,255,0.08)"; ctx.lineWidth = 22; ctx.stroke();
      ctx.beginPath(); ctx.arc(cx, cy, rad, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * (exp / 10));
      ctx.strokeStyle = expCol; ctx.lineWidth = 22; ctx.lineCap = "round"; ctx.stroke();

      ctx.textAlign = "center";
      ctx.fillStyle = expCol;
      ctx.font = "900 68px -apple-system, system-ui, sans-serif";
      ctx.fillText(`${exp}/10`, cx, cy + 20);
      ctx.fillStyle = "#94a3b8";
      ctx.font = "600 15px -apple-system, system-ui, sans-serif";
      ctx.fillText(_t("ai_risk_score", "AI EXPOSURE"), cx, cy + 56);

      ctx.textAlign = "left";
      ctx.fillStyle = "#64748b";
      ctx.font = "600 15px -apple-system, system-ui, sans-serif";
      ctx.fillText("eu-jobs.alexandrucruceanu.com", 54, 588);
    }
  }

  // Autocomplete input
  jobInput.addEventListener("input", () => {
    const q = jobInput.value.trim().toLowerCase();
    customTitle = jobInput.value.trim();
    if (!q) { acList.style.display = "none"; return; }
    const dict = getDict();
    const matches = getData().filter(d =>
      translateJobTitle(d.title, dict).toLowerCase().includes(q) ||
      d.title.toLowerCase().includes(q) ||
      String(d.code || "").includes(q)
    ).slice(0, 7);

    if (!matches.length) { acList.style.display = "none"; return; }
    acList.innerHTML = matches.map(m =>
      `<button type="button" class="autocomplete-item" data-code="${escHtml(m.code)}">
        <span>${escHtml(translateJobTitle(m.title, dict))}</span>
        <span style="color:var(--fg2);font-size:11.5px;">ISCO ${m.code}</span>
      </button>`
    ).join("");
    acList.style.display = "block";
    acList.querySelectorAll(".autocomplete-item").forEach(btn => {
      btn.addEventListener("click", () => {
        const found = getData().find(x => String(x.code) === btn.dataset.code);
        if (found) {
          jobInput.value = translateJobTitle(found.title, getDict());
          acList.style.display = "none";
          renderCoachingDashboard(found, "");
        }
      });
    });
  });

  // Analyze button (exact match OR AI Semantic Matcher grid!)
  document.getElementById("btnCoachAnalyze").addEventListener("click", () => {
    acList.style.display = "none";
    const q = jobInput.value.trim();
    if (!q) return;
    const dict = getDict();
    const exact = getData().find(d =>
      translateJobTitle(d.title, dict).toLowerCase() === q.toLowerCase() ||
      d.title.toLowerCase() === q.toLowerCase() ||
      String(d.code) === q
    );
    if (exact) {
      renderCoachingDashboard(exact, "");
      return;
    }

    // Semantic matcher Top 4 cards
    const top4 = getData().map(item => ({ item, score: scoreSemanticMatch(q, item) }))
      .sort((a, b) => b.score - a.score)
      .slice(0, 4)
      .map((s, idx) => ({
        ...s.item,
        conf: Math.round(Math.max(58, Math.min(98 - idx * 5, (s.score > 0 ? s.score * 100 : 72 - idx * 8))))
      }));

    workspace.style.display = "none";
    aiMatchBox.style.display = "block";
    aiMatchGrid.innerHTML = top4.map(m => `
      <button type="button" class="ai-match-card" data-code="${escHtml(m.code)}">
        <div style="display:flex;justify-content:space-between;margin-bottom:4px;">
          <strong style="font-size:13.5px;">${escHtml(translateJobTitle(m.title, dict))}</strong>
          <span style="color:var(--accent);font-size:11.5px;font-weight:700;">✨ ${m.conf}%</span>
        </div>
        <div style="font-size:12px;color:var(--fg2);">ISCO ${m.code} · AI ${m.exposure}/10 · ${fmtPay(m.pay)}</div>
      </button>`).join("");

    aiMatchGrid.querySelectorAll(".ai-match-card").forEach(btn => {
      btn.addEventListener("click", () => {
        const chosen = getData().find(x => String(x.code) === btn.dataset.code);
        if (chosen) renderCoachingDashboard(chosen, q);
      });
    });
  });

  // Card Format Switcher (1200x630 vs 9:16 Story)
  const btnLand = document.getElementById("btnCardLandscape");
  const btnStory = document.getElementById("btnCardStory");
  const setCardMode = (m) => {
    cardMode = m;
    btnLand.classList.toggle("active", m === "landscape");
    btnStory.classList.toggle("active", m === "story");
    if (activeJob) renderCoachingDashboard(activeJob, customTitle);
  };
  btnLand.addEventListener("click", () => setCardMode("landscape"));
  btnStory.addEventListener("click", () => setCardMode("story"));

  countrySel.addEventListener("change", () => { if (activeJob) renderCoachingDashboard(activeJob, customTitle); });
  salaryInput.addEventListener("change", () => { if (activeJob) renderCoachingDashboard(activeJob, customTitle); });

  document.getElementById("btnCoachDownload").addEventListener("click", () => {
    const a = document.createElement("a");
    a.download = `eu-jobs-coach-${cardMode}-${activeJob ? activeJob.code : "card"}.png`;
    a.href = previewCanvas.toDataURL("image/png");
    a.click();
  });

  document.getElementById("btnCoachShareX").addEventListener("click", () => {
    if (!activeJob) return;
    const text = `My 2032 AI Exposure Score on EU-jobs: ${activeJob.exposure}/10 for ${customTitle || activeJob.title} 🇪🇺⚡ Check yours:`;
    window.open(`https://twitter.com/intent/tweet?text=${encodeURIComponent(text)}&url=${encodeURIComponent("https://eu-jobs.alexandrucruceanu.com/?quiz=1")}`, "_blank", "noopener");
  });

  document.getElementById("btnCoachShareLi").addEventListener("click", () => {
    window.open(`https://www.linkedin.com/sharing/share-offsite/?url=${encodeURIComponent("https://eu-jobs.alexandrucruceanu.com/?quiz=1")}`, "_blank", "noopener");
  });

  document.getElementById("btnCloseCoach").addEventListener("click", () => dialog.close());

  return {
    open(initialJob = null) {
      countrySel.value = getRegion();
      dialog.showModal();
      if (initialJob) {
        jobInput.value = translateJobTitle(initialJob.title, getDict());
        renderCoachingDashboard(initialJob, "");
      } else if (!activeJob && getData().length) {
        const def = getData().find(x => String(x.code) === "4311") || getData()[0];
        jobInput.value = translateJobTitle(def.title, getDict());
        renderCoachingDashboard(def, "");
      }
    }
  };
}
