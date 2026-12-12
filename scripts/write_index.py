import json

html_content = '''<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>European Job Market Visualizer</title>
<meta name="description" content="Interactive treemap, scatter matrix, country-vs-country comparison, and personal AI job exposure calculator exploring 436 ISCO-08 occupations across 27 EU member states with real Eurostat data.">
<meta name="keywords" content="EU job market, AI exposure, ISCO-08, ESCO, automation, job visualization, Eurostat, scatter matrix, AI job quiz, EU salary comparison">
<meta property="og:type" content="website">
<meta property="og:title" content="European Job Market Visualizer &amp; AI Exposure Matrix">
<meta property="og:description" content="Explore AI impact on 436 EU occupations across 24 languages with interactive treemaps, scatter matrices, WEF 2027–2032 interactive report, country benchmarks, and career impact cards.">
<meta property="og:image" content="https://eu-jobs.alexandrucruceanu.com/screenshot.png">
<meta property="og:image:secure_url" content="https://eu-jobs.alexandrucruceanu.com/screenshot.png">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:url" content="https://eu-jobs.alexandrucruceanu.com/">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="European Job Market Visualizer &amp; AI Exposure Matrix">
<meta name="twitter:description" content="Explore AI impact on 436 EU occupations across 24 languages with interactive treemaps, scatter matrices, WEF 2027–2032 report, and country benchmarks.">
<meta name="twitter:image" content="https://eu-jobs.alexandrucruceanu.com/screenshot.png">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="canonical" href="https://eu-jobs.alexandrucruceanu.com/">
<link rel="manifest" href="manifest.json">
<script defer src="https://stats.alexandrucruceanu.com/script.js" data-website-id="239c650d-5487-44a6-a4a2-45cfbc0cd97f"></script>
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "WebApplication",
  "name": "European Job Market Visualizer",
  "description": "Interactive treemap and scatter matrix exploring 436 ISCO-08 occupations across the EU, with AI exposure scoring, WEF 2027–2032 analysis, and Eurostat data.",
  "url": "https://eu-jobs.alexandrucruceanu.com/",
  "applicationCategory": "DataVisualization",
  "operatingSystem": "Any",
  "author": {
    "@type": "Person",
    "name": "Alexandru Cruceanu"
  }
}
</script>

<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-91Q0QPVNGQ"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-91Q0QPVNGQ');
</script>

<style>
*, *::before, *::after { margin: 0; padding: 0; box-sizing: border-box; }

:root {
  --bg: #0a0a0f;
  --bg2: #12121a;
  --card-bg: rgba(255,255,255,0.04);
  --border: rgba(255,255,255,0.1);
  --border-strong: rgba(255,255,255,0.22);
  --fg: #e0e0e8;
  --fg2: #888894;
  --accent: #3b82f6;
  --drawer-bg: rgba(18, 18, 26, 0.98);
  --canvas-bg: #0a0a0f;
}

html[data-theme="light"] {
  --bg: #f8fafc;
  --bg2: #ffffff;
  --card-bg: rgba(0,0,0,0.03);
  --border: rgba(0,0,0,0.1);
  --border-strong: rgba(0,0,0,0.25);
  --fg: #0f172a;
  --fg2: #64748b;
  --accent: #2563eb;
  --drawer-bg: rgba(255, 255, 255, 0.98);
  --canvas-bg: #f1f5f9;
}

body {
  background: var(--bg);
  color: var(--fg);
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', system-ui, sans-serif;
  transition: background 0.15s ease, color 0.15s ease;
  min-height: 100vh;
}

#wrapper {
  max-width: 1400px;
  width: 100%;
  margin: 0 auto;
  padding-bottom: 80px;
}

#header {
  padding: 20px 28px 16px;
  flex-shrink: 0;
}

.intro { margin-bottom: 18px; }
.intro h1 {
  font-size: 26px;
  font-weight: 700;
  letter-spacing: -0.02em;
  margin-bottom: 12px;
  display: flex;
  align-items: center;
  gap: 14px;
  flex-wrap: wrap;
}
.logo-link {
  display: flex;
  align-items: center;
  text-decoration: none;
  transition: transform 0.15s ease;
}
.logo-link:hover { transform: scale(1.05); }
.logo-img { height: 48px; width: auto; border-radius: 8px; }
.intro h1 a.repo-link {
  font-size: 13px;
  font-weight: 400;
  color: var(--fg2);
  text-decoration: none;
}
.intro h1 a.repo-link:hover { text-decoration: underline; }
.bmc-link { 
  display: inline-flex; 
  align-items: center; 
  transition: transform 0.15s ease; 
}
.bmc-link:hover { transform: scale(1.05); }
.bmc-link img { height: 32px !important; width: 116px !important; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.2); }

.intro p {
  font-size: 15px;
  line-height: 1.6;
  color: var(--fg2);
  margin-bottom: 8px;
}
.intro a { color: var(--fg2); }
.intro strong, .intro b { color: var(--fg); font-weight: 600; }

.intro details { margin: 10px 0; }
.intro summary {
  font-size: 14px;
  color: var(--fg2);
  cursor: pointer;
  user-select: none;
}
.intro summary:hover { color: var(--fg); }
.header-top { display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 12px; margin-bottom: 12px; }
.header-actions { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }

.btn-action {
  padding: 6px 12px;
  border-radius: 8px;
  font-size: 12px;
  font-weight: 500;
  background: var(--bg2);
  color: var(--fg);
  border: 1px solid var(--border);
  text-decoration: none;
  white-space: nowrap;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  transition: all 0.15s ease;
}
.btn-action:hover {
  background: var(--card-bg);
  border-color: var(--border-strong);
}
.btn-quiz {
  background: rgba(234, 179, 8, 0.12);
  border: 1px solid rgba(234, 179, 8, 0.35);
  color: #fbbf24;
  font-weight: 600;
}
.btn-quiz:hover {
  background: rgba(234, 179, 8, 0.22);
  border-color: rgba(234, 179, 8, 0.6);
  color: #fef08a;
}
.btn-compare {
  background: rgba(59, 130, 246, 0.12);
  border: 1px solid rgba(59, 130, 246, 0.35);
  color: #60a5fa;
  font-weight: 600;
}
.btn-compare:hover {
  background: rgba(59, 130, 246, 0.22);
  border-color: rgba(59, 130, 246, 0.6);
  color: #93c5fd;
}
.btn-report {
  background: rgba(16, 185, 129, 0.14);
  border: 1px solid rgba(16, 185, 129, 0.42);
  color: #34d399;
  font-weight: 600;
}
.btn-report:hover {
  background: rgba(16, 185, 129, 0.24);
  border-color: rgba(16, 185, 129, 0.7);
  color: #6ee7b7;
}
html[data-theme="light"] .btn-report {
  color: #059669;
}
.drawer-wef-banner {
  display: none;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
  flex-wrap: wrap;
  padding: 10px 12px;
  border-radius: 8px;
  border: 1px solid var(--border);
  margin-bottom: 12px;
  font-size: 12px;
  font-weight: 600;
}
.drawer-wef-banner.visible { display: flex; }
.drawer-wef-banner.growth { background: rgba(59, 130, 246, 0.12); border-color: rgba(59, 130, 246, 0.35); color: #60a5fa; }
.drawer-wef-banner.volume { background: rgba(16, 185, 129, 0.12); border-color: rgba(16, 185, 129, 0.35); color: #34d399; }
.drawer-wef-banner.lost { background: rgba(239, 68, 68, 0.12); border-color: rgba(239, 68, 68, 0.35); color: #f87171; }
.drawer-wef-banner a { color: inherit; text-decoration: underline; font-weight: 700; }

select.custom-select {
  padding: 6px 10px;
  border-radius: 8px;
  font-size: 12px;
  background: var(--bg2);
  color: var(--fg);
  border: 1px solid var(--border);
  outline: none;
  cursor: pointer;
  transition: border-color 0.15s ease;
}
select.custom-select:hover { border-color: var(--border-strong); }

/* Cookie Banner */
#cookie-banner {
  position: fixed;
  bottom: 20px;
  left: 20px;
  right: 20px;
  background: var(--drawer-bg);
  backdrop-filter: blur(10px);
  border: 1px solid var(--border);
  padding: 16px 24px;
  border-radius: 8px;
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 10000;
  box-shadow: 0 10px 30px rgba(0,0,0,0.5);
  transition: opacity 0.15s ease, transform 0.15s ease;
}
#cookie-banner.hidden { opacity: 0; transform: translateY(20px); }
.cookie-content {
  display: flex;
  align-items: center;
  gap: 20px;
  max-width: 1000px;
  width: 100%;
}
.cookie-content p { font-size: 14px; color: var(--fg2); flex: 1; margin: 0; }
.cookie-content button {
  background: var(--fg);
  color: var(--bg);
  border: none;
  padding: 8px 20px;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  transition: transform 0.15s ease;
}
.cookie-content button:hover { transform: scale(1.05); }

/* Footer */
.footer {
  text-align: center;
  padding: 40px 20px;
  margin-top: 40px;
  border-top: 1px solid var(--border);
}
#footer-quote {
  font-style: italic;
  color: var(--fg2);
  font-size: 15px;
  margin-bottom: 12px;
  min-height: 1.5em;
}
.footer-bottom { font-size: 12px; color: var(--fg2); }
.footer-bottom a { color: var(--fg); text-decoration: none; opacity: 0.7; }
.footer-bottom a:hover { opacity: 1; text-decoration: underline; }

.intro .prompt-box {
  margin-top: 8px;
  background: var(--card-bg);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 12px 16px;
  font-family: 'SF Mono', 'Menlo', 'Consolas', monospace;
  font-size: 11px;
  line-height: 1.5;
  color: var(--fg2);
  max-height: 300px;
  overflow-y: auto;
  white-space: pre-wrap;
  word-break: break-word;
}

/* Controls & Toolbar */
.toolbar-section {
  display: flex;
  flex-direction: column;
  gap: 12px;
  margin-bottom: 14px;
}
.controls-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 14px;
  flex-wrap: wrap;
}
.controls-left, .controls-right {
  display: flex;
  align-items: center;
  gap: 12px;
  flex-wrap: wrap;
}

.segmented-toggle {
  display: inline-flex;
  background: var(--bg2);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 2px;
  gap: 2px;
}
.segmented-toggle button {
  padding: 6px 14px;
  font-size: 12px;
  font-weight: 500;
  border: none;
  border-radius: 6px;
  background: transparent;
  color: var(--fg2);
  cursor: pointer;
  transition: all 0.15s ease;
  display: inline-flex;
  align-items: center;
  gap: 6px;
}
.segmented-toggle button.active {
  background: var(--card-bg);
  color: var(--fg);
  font-weight: 600;
  box-shadow: 0 1px 3px rgba(0,0,0,0.15);
}
.segmented-toggle button:hover:not(.active) { color: var(--fg); }

.color-toggle { display: flex; gap: 4px; }
.color-toggle button {
  padding: 6px 12px;
  font-size: 12px;
  font-weight: 500;
  border: 1px solid var(--border);
  border-radius: 8px;
  background: transparent;
  color: var(--fg2);
  cursor: pointer;
  transition: all 0.15s ease;
}
.color-toggle button.active {
  background: var(--card-bg);
  color: var(--fg);
  border-color: var(--border-strong);
  font-weight: 600;
}
.color-toggle button:hover:not(.active) { background: var(--card-bg); }

.gradient-legend {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 11px;
  color: var(--fg2);
}
.gradient-legend canvas { border-radius: 2px; }

.search-container { position: relative; width: 260px; }
.search-container input {
  width: 100%; padding: 6px 12px 6px 32px; font-size: 13px;
  background: var(--bg2); border: 1px solid var(--border);
  border-radius: 8px; color: var(--fg); outline: none; transition: all 0.15s ease;
}
.search-container input:focus { border-color: var(--border-strong); box-shadow: 0 0 0 2px rgba(59,130,246,0.15); }
.search-container .search-icon {
  position: absolute; left: 10px; top: 50%; transform: translateY(-50%);
  color: var(--fg2); font-size: 14px; pointer-events: none;
}

/* Faceted Filters Bar */
.filter-bar {
  display: flex;
  align-items: center;
  gap: 12px;
  background: var(--bg2);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 8px 14px;
  flex-wrap: wrap;
}
.filter-item {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 12px;
  color: var(--fg2);
}
.filter-item label { font-weight: 500; color: var(--fg); }
.filter-slider-container { display: flex; align-items: center; gap: 8px; }
.filter-slider-container input[type="range"] {
  width: 90px;
  accent-color: var(--accent);
  cursor: pointer;
}
.filter-val-badge {
  display: inline-block;
  min-width: 24px;
  text-align: center;
  font-weight: 600;
  color: var(--fg);
}
.btn-reset-filters {
  background: transparent;
  border: none;
  color: var(--fg2);
  font-size: 11px;
  text-decoration: underline;
  cursor: pointer;
  margin-left: auto;
  padding: 4px 8px;
}
.btn-reset-filters:hover { color: var(--fg); }

/* Rankings Row */
.rankings-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
  margin-bottom: 14px;
}
@media (max-width: 768px) {
  .rankings-row { grid-template-columns: 1fr; }
}

.ranking-card {
  background: var(--bg2);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 10px 14px;
}
.ranking-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 8px;
}
.ranking-header h4 {
  font-size: 11px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--fg2);
  display: flex;
  align-items: center;
  gap: 6px;
}
.ranking-list { display: flex; flex-direction: column; gap: 4px; }
.ranking-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 4px 8px;
  border-radius: 6px;
  cursor: pointer;
  font-size: 12px;
  transition: background 0.15s ease;
  text-decoration: none;
  color: var(--fg);
}
.ranking-item:hover { background: var(--card-bg); }
.ranking-item-left {
  display: flex;
  align-items: center;
  gap: 8px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
  flex: 1;
}
.ranking-badge {
  padding: 1px 6px;
  border-radius: 4px;
  font-size: 11px;
  font-weight: 700;
  font-variant-numeric: tabular-nums;
  flex-shrink: 0;
}
.ranking-pay {
  font-size: 11px;
  color: var(--fg2);
  margin-left: 8px;
  flex-shrink: 0;
}

/* Stats Row */
.stats-row {
  display: flex;
  flex-wrap: wrap;
  gap: 20px 28px;
  align-items: flex-start;
  margin-bottom: 12px;
}
.stat-section { display: flex; flex-direction: column; gap: 5px; }
.stat-section h3 {
  font-size: 11px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: var(--fg2);
}
.stat-big {
  font-size: 32px;
  font-weight: 700;
  letter-spacing: -0.03em;
  line-height: 1;
}
.stat-label { font-size: 11px; color: var(--fg2); }

.tier-bar { display: flex; flex-direction: column; gap: 3px; }
.tier-row { display: flex; align-items: center; gap: 6px; font-size: 12px; }
.tier-color { width: 10px; height: 10px; border-radius: 2px; flex-shrink: 0; }
.tier-name { flex: 1; color: var(--fg2); white-space: nowrap; }
.tier-jobs { text-align: right; white-space: nowrap; }
.tier-pct { text-align: right; width: 30px; color: var(--fg2); font-size: 11px; }

.histogram { display: flex; align-items: flex-end; gap: 2px; height: 54px; }
.histogram .bar { flex: 1; border-radius: 1px 1px 0 0; min-height: 1px; }
.hist-labels { display: flex; justify-content: space-between; font-size: 10px; color: var(--fg2); margin-top: 2px; }

.hbar-chart { display: flex; flex-direction: column; gap: 3px; }
.hbar-row { display: flex; align-items: center; gap: 6px; font-size: 12px; }
.hbar-label { width: 72px; flex-shrink: 0; color: var(--fg2); font-size: 11px; text-align: right; }
.hbar-track { flex: 1; height: 12px; background: var(--card-bg); border-radius: 2px; overflow: hidden; min-width: 36px; }
.hbar-fill { height: 100%; border-radius: 2px; }
.hbar-val { width: 30px; flex-shrink: 0; font-size: 11px; color: var(--fg); text-align: right; }

/* Canvas Container */
#canvas-container {
  position: relative;
  width: 100%;
  border-radius: 8px;
  overflow: hidden;
  background: var(--canvas-bg);
  box-shadow: 0 4px 24px rgba(0,0,0,0.2);
}
canvas#canvas { display: block; cursor: default; }

/* Tooltip */
#tooltip {
  position: fixed;
  pointer-events: none;
  background: var(--drawer-bg);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 12px 16px;
  font-size: 13px;
  line-height: 1.5;
  max-width: 340px;
  opacity: 0;
  transition: opacity 0.15s ease;
  z-index: 1000;
  box-shadow: 0 8px 32px rgba(0,0,0,0.6);
  backdrop-filter: blur(8px);
}
#tooltip.visible { opacity: 1; }
#tooltip .tt-title { font-weight: 600; font-size: 14px; margin-bottom: 6px; color: var(--fg); }
#tooltip .tt-exposure { font-size: 12px; margin-bottom: 8px; }
#tooltip .tt-stats { display: grid; grid-template-columns: auto auto; gap: 2px 12px; font-size: 12px; }
#tooltip .tt-stats .label { color: var(--fg2); }
#tooltip .tt-stats .value { color: var(--fg); text-align: right; }
#tooltip .tt-rationale { font-size: 11px; color: var(--fg2); margin-top: 8px; line-height: 1.4; border-top: 1px solid var(--border); padding-top: 8px; }

/* ESCO Detail Drawer */
#drawer-overlay {
  position: fixed;
  top: 0; left: 0; width: 100vw; height: 100vh;
  background: rgba(0,0,0,0.5);
  backdrop-filter: blur(4px);
  z-index: 9999;
  opacity: 0;
  pointer-events: none;
  transition: opacity 0.2s ease;
}
#drawer-overlay.open { opacity: 1; pointer-events: auto; }

#drawer-panel {
  position: fixed;
  top: 0; right: 0;
  width: 460px;
  max-width: 92vw;
  height: 100vh;
  background: var(--drawer-bg);
  border-left: 1px solid var(--border);
  box-shadow: -10px 0 40px rgba(0,0,0,0.5);
  z-index: 10000;
  transform: translateX(100%);
  transition: transform 0.2s cubic-bezier(0.16, 1, 0.3, 1);
  display: flex;
  flex-direction: column;
  overflow-y: auto;
}
#drawer-panel.open { transform: translateX(0); }

.drawer-header {
  padding: 20px 24px 16px;
  border-bottom: 1px solid var(--border);
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 16px;
  position: sticky;
  top: 0;
  background: var(--drawer-bg);
  z-index: 2;
}
.drawer-title-group h2 {
  font-size: 18px;
  font-weight: 700;
  line-height: 1.3;
  margin-bottom: 6px;
  color: var(--fg);
}
.drawer-badges { display: flex; align-items: center; gap: 6px; flex-wrap: wrap; }
.tag-badge {
  padding: 2px 8px;
  border-radius: 6px;
  font-size: 11px;
  font-weight: 600;
  background: var(--card-bg);
  border: 1px solid var(--border);
  color: var(--fg2);
}
.tag-badge.isco {
  background: rgba(59,130,246,0.12);
  color: var(--accent);
  border-color: rgba(59,130,246,0.3);
}

.btn-close-drawer {
  background: transparent;
  border: 1px solid var(--border);
  color: var(--fg2);
  width: 32px;
  height: 32px;
  border-radius: 8px;
  font-size: 18px;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: all 0.15s ease;
  flex-shrink: 0;
}
.btn-close-drawer:hover { background: var(--card-bg); color: var(--fg); }

.drawer-body {
  padding: 24px;
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.drawer-score-box {
  background: var(--card-bg);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 16px;
}
.score-box-top {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  margin-bottom: 8px;
}
.score-box-top .score-label {
  font-size: 12px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--fg2);
}
.score-box-top .score-val {
  font-size: 24px;
  font-weight: 800;
  letter-spacing: -0.02em;
}
.score-meter {
  height: 6px;
  background: rgba(255,255,255,0.08);
  border-radius: 3px;
  overflow: hidden;
  margin-bottom: 12px;
}
.score-meter-fill { height: 100%; border-radius: 3px; transition: width 0.3s ease; }
.score-rationale-text { font-size: 13px; line-height: 1.6; color: var(--fg); }

.drawer-stats-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
}
.drawer-stat-card {
  background: var(--card-bg);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 12px;
}
.drawer-stat-card .ds-label { font-size: 11px; color: var(--fg2); margin-bottom: 4px; }
.drawer-stat-card .ds-val { font-size: 18px; font-weight: 700; color: var(--fg); }
.drawer-stat-card .ds-sub { font-size: 11px; color: var(--fg2); margin-top: 2px; }

.drawer-benchmark-card {
  background: var(--card-bg);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 14px;
}
.benchmark-header {
  display: flex;
  justify-content: space-between;
  font-size: 12px;
  margin-bottom: 6px;
}
.benchmark-bars { display: flex; flex-direction: column; gap: 6px; margin-top: 8px; }
.benchmark-row { display: flex; align-items: center; gap: 8px; font-size: 11px; }
.benchmark-label { width: 90px; color: var(--fg2); }
.benchmark-track {
  flex: 1;
  height: 10px;
  background: rgba(255,255,255,0.05);
  border-radius: 2px;
  overflow: hidden;
}
.benchmark-fill { height: 100%; border-radius: 2px; }
.benchmark-val { width: 60px; text-align: right; font-weight: 600; color: var(--fg); }

.drawer-actions {
  display: flex;
  gap: 10px;
  margin-top: auto;
  padding-top: 10px;
}
.btn-primary-drawer {
  flex: 1;
  padding: 10px 16px;
  border-radius: 8px;
  background: var(--accent);
  color: #fff;
  font-size: 13px;
  font-weight: 600;
  text-decoration: none;
  text-align: center;
  cursor: pointer;
  border: none;
  transition: opacity 0.15s ease;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
}
.btn-primary-drawer:hover { opacity: 0.9; }

.btn-secondary-drawer {
  padding: 10px 16px;
  border-radius: 8px;
  background: var(--card-bg);
  border: 1px solid var(--border);
  color: var(--fg);
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  transition: all 0.15s ease;
}
.btn-secondary-drawer:hover { border-color: var(--border-strong); }

/* Quiz / Career Impact Modal */
#quiz-modal-overlay, #embed-modal-overlay, #compare-modal-overlay {
  position: fixed;
  top: 0; left: 0; width: 100vw; height: 100vh;
  background: rgba(0,0,0,0.65);
  backdrop-filter: blur(6px);
  z-index: 10000;
  opacity: 0;
  pointer-events: none;
  transition: opacity 0.2s ease;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 20px;
}
#quiz-modal-overlay.open, #embed-modal-overlay.open, #compare-modal-overlay.open { opacity: 1; pointer-events: auto; }

#quiz-modal-panel, #embed-modal-panel, #compare-modal-panel {
  background: var(--drawer-bg);
  border: 1px solid var(--border-strong);
  border-radius: 12px;
  max-width: 720px;
  width: 100%;
  max-height: 90vh;
  overflow-y: auto;
  box-shadow: 0 20px 50px rgba(0,0,0,0.6);
  display: flex;
  flex-direction: column;
}
#compare-modal-panel { max-width: 860px; }

.modal-header-standard {
  padding: 20px 24px 16px;
  border-bottom: 1px solid var(--border);
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
}
.modal-header-standard h2 { font-size: 20px; font-weight: 700; color: var(--fg); display: flex; align-items: center; gap: 8px; }
.modal-header-standard p { font-size: 13px; color: var(--fg2); margin-top: 4px; }

.quiz-body, .embed-modal-body, .compare-modal-body {
  padding: 24px;
  display: flex;
  flex-direction: column;
  gap: 18px;
}

.quiz-field { display: flex; flex-direction: column; gap: 6px; position: relative; }
.quiz-field label { font-size: 13px; font-weight: 600; color: var(--fg); }
.quiz-input {
  width: 100%;
  padding: 10px 14px;
  border-radius: 8px;
  background: var(--bg2);
  border: 1px solid var(--border);
  color: var(--fg);
  font-size: 14px;
  outline: none;
  transition: border-color 0.15s ease;
}
.quiz-input:focus { border-color: var(--accent); box-shadow: 0 0 0 2px rgba(59,130,246,0.2); }

.quiz-autocomplete-list {
  position: absolute;
  top: 100%;
  left: 0;
  right: 0;
  background: var(--bg2);
  border: 1px solid var(--border-strong);
  border-radius: 8px;
  max-height: 220px;
  overflow-y: auto;
  z-index: 100;
  box-shadow: 0 10px 30px rgba(0,0,0,0.4);
  display: none;
}
.quiz-autocomplete-item {
  padding: 8px 12px;
  cursor: pointer;
  font-size: 13px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  border-bottom: 1px solid var(--border);
  transition: background 0.1s ease;
}
.quiz-autocomplete-item:hover { background: var(--card-bg); }
.quiz-autocomplete-item .item-code { font-size: 11px; color: var(--accent); font-weight: 600; }

.quiz-btn-generate {
  padding: 12px 20px;
  border-radius: 8px;
  background: linear-gradient(135deg, #3b82f6, #8b5cf6);
  color: #fff;
  font-weight: 700;
  font-size: 14px;
  border: none;
  cursor: pointer;
  transition: opacity 0.15s ease, transform 0.15s ease;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
}
.quiz-btn-generate:hover { opacity: 0.95; transform: translateY(-1px); }

/* AI Match Section */
.ai-match-container {
  display: none;
  flex-direction: column;
  gap: 12px;
  background: var(--card-bg);
  border: 1px solid rgba(139, 92, 246, 0.35);
  border-radius: 10px;
  padding: 16px;
}
.ai-match-header {
  display: flex;
  align-items: center;
  gap: 10px;
}
.ai-sparkle { font-size: 20px; color: #a855f7; }
.ai-match-header strong { font-size: 14px; color: #c084fc; }
.ai-match-sub { font-size: 12px; color: var(--fg2); margin-top: 2px; }

.ai-match-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 10px;
  margin-top: 6px;
}
@media (max-width: 600px) {
  .ai-match-grid { grid-template-columns: 1fr; }
}

.ai-match-card {
  background: var(--bg2);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 10px 12px;
  cursor: pointer;
  transition: all 0.15s ease;
  display: flex;
  flex-direction: column;
  gap: 4px;
}
.ai-match-card:hover {
  border-color: #a855f7;
  transform: translateY(-2px);
  box-shadow: 0 4px 14px rgba(168, 85, 247, 0.2);
}
.ai-match-card.active {
  border-color: #a855f7;
  background: rgba(168, 85, 247, 0.1);
}

.ai-match-card-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
}
.ai-match-pill {
  font-size: 10px;
  font-weight: 700;
  padding: 2px 6px;
  border-radius: 4px;
  background: rgba(168, 85, 247, 0.2);
  color: #d8b4fe;
}
.ai-match-title {
  font-size: 13px;
  font-weight: 700;
  color: var(--fg);
  line-height: 1.3;
}
.ai-match-info {
  font-size: 11px;
  color: var(--fg2);
}

/* Card Preview Container */
.quiz-card-result-container {
  display: none;
  flex-direction: column;
  gap: 16px;
  margin-top: 8px;
  padding-top: 16px;
  border-top: 1px solid var(--border);
}
.quiz-card-preview {
  width: 100%;
  border-radius: 8px;
  overflow: hidden;
  box-shadow: 0 8px 24px rgba(0,0,0,0.35);
  border: 1px solid var(--border);
}
canvas#quizCardCanvas, canvas#compareCardCanvas { width: 100%; height: auto; display: block; }

.quiz-share-actions {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
}
.btn-share {
  padding: 8px 14px;
  border-radius: 8px;
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
  border: 1px solid var(--border);
  background: var(--bg2);
  color: var(--fg);
  text-decoration: none;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  transition: all 0.15s ease;
}
.btn-share:hover { background: var(--card-bg); border-color: var(--border-strong); }
.btn-share.primary { background: var(--accent); color: #fff; border-color: var(--accent); }
.btn-share.x-twitter { background: #000; color: #fff; border-color: #333; }
.btn-share.linkedin { background: #0a66c2; color: #fff; border-color: #0a66c2; }

/* Compare Mode Styles */
.compare-selector-bar {
  display: grid;
  grid-template-columns: 1fr auto 1fr;
  align-items: center;
  gap: 16px;
  background: var(--bg2);
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 14px 18px;
}
.compare-vs-badge {
  font-weight: 800;
  font-size: 14px;
  color: var(--accent);
  padding: 4px 10px;
  background: rgba(59,130,246,0.12);
  border-radius: 6px;
}

.compare-kpi-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 12px;
}
@media (max-width: 768px) {
  .compare-kpi-grid { grid-template-columns: 1fr 1fr; }
}

.compare-kpi-card {
  background: var(--bg2);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 12px 14px;
  display: flex;
  flex-direction: column;
  gap: 6px;
}
.compare-kpi-title { font-size: 11px; font-weight: 600; text-transform: uppercase; color: var(--fg2); }
.compare-kpi-row { display: flex; justify-content: space-between; align-items: baseline; font-size: 14px; font-weight: 700; }
.compare-kpi-diff { font-size: 11px; font-weight: 700; margin-top: 2px; }

.compare-sector-table {
  display: flex;
  flex-direction: column;
  gap: 8px;
  max-height: 280px;
  overflow-y: auto;
  background: var(--bg2);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 12px;
}
.compare-sector-row {
  display: grid;
  grid-template-columns: 140px 1fr 1fr 90px;
  align-items: center;
  gap: 10px;
  font-size: 12px;
  padding: 6px 0;
  border-bottom: 1px solid var(--border);
}
.compare-sector-row:last-child { border-bottom: none; }
.compare-sector-row .diff-tag { font-weight: 700; text-align: right; }

.embed-code-box {
  width: 100%;
  height: 80px;
  padding: 10px 12px;
  border-radius: 8px;
  background: var(--bg);
  border: 1px solid var(--border);
  color: var(--accent);
  font-family: 'SF Mono', 'Menlo', 'Consolas', monospace;
  font-size: 12px;
  line-height: 1.4;
  outline: none;
  resize: none;
}

/* Toast notification */
#toast-msg {
  position: fixed;
  bottom: 24px;
  left: 50%;
  transform: translateX(-50%) translateY(50px);
  background: #22c55e;
  color: #fff;
  padding: 8px 18px;
  border-radius: 8px;
  font-size: 13px;
  font-weight: 600;
  box-shadow: 0 8px 24px rgba(0,0,0,0.4);
  z-index: 10001;
  opacity: 0;
  pointer-events: none;
  transition: all 0.2s ease;
}
#toast-msg.show { transform: translateX(-50%) translateY(0); opacity: 1; }
</style>
</head>
<body>

<div id="wrapper">
<div id="header">
  <div class="intro">
    <div class="header-top">
      <h1>
        <a href="index.html" class="logo-link">
          <img src="logo.png" alt="EU-jobs Logo" class="logo-img">
        </a>
        <span data-i18n="title">European Job Market Visualizer</span>
        <a href="https://github.com/alexandrucruceanu/EU-jobs" target="_blank" class="repo-link">github.com/alexandrucruceanu/EU-jobs</a>
      </h1>

      <div class="header-actions">
        <!-- Personal Quiz CTA -->
        <button id="btnOpenQuiz" class="btn-action btn-quiz" title="Check your job AI exposure">
          <span>⚡</span> <span data-i18n="quiz_btn">Check Your Job</span>
        </button>

        <!-- Compare Countries CTA -->
        <button id="btnOpenCompare" class="btn-action btn-compare" title="Compare two EU countries side-by-side">
          <span>⚖️</span> <span data-i18n="btn_compare">Compare</span>
        </button>

        <!-- Embed Button -->
        <button id="btnOpenEmbed" class="btn-action" title="Embed interactive chart on your website">
          <span>&lt;/&gt;</span> <span data-i18n="btn_embed">Embed</span>
        </button>

        <!-- View Switcher -->
        <div class="segmented-toggle">
          <button id="btnViewTreemap" class="active" data-view="treemap">
            <span>▤</span> <span data-i18n="view_treemap">Treemap</span>
          </button>
          <button id="btnViewMatrix" data-view="matrix">
            <span>☩</span> <span data-i18n="view_matrix">Scatter Matrix</span>
          </button>
        </div>

        <a href="map.html" class="btn-action" title="Map View">
          <span>🗺</span> <span data-i18n="map_view">Map</span>
        </a>

        <a href="report-2032.html" id="navWefReportLink" class="btn-action btn-report" title="WEF Future of Jobs 2027–2032 Interactive Report">
          <span data-i18n="nav_wef_report">📊 WEF 2032 Report</span>
        </a>
        
        <button id="themeToggleBtn" class="btn-action" title="Toggle Theme">
          <span id="themeIcon">☀️</span>
        </button>

        <button id="exportPngBtn" class="btn-action" title="Export PNG">
          <span>📸</span> <span data-i18n="export_png">Export PNG</span>
        </button>

        <a href="https://buymeacoffee.com/alexander_th" target="_blank" rel="noopener" class="bmc-link">
          <img src="bmc-button.png" alt="Buy Me A Coffee" width="116" height="32">
        </a>

        <select id="languageSelect" class="custom-select">
          <option value="en">English (EN)</option>
          <option value="bg">Bulgarian (BG)</option>
          <option value="cs">Czech (CS)</option>
          <option value="da">Danish (DA)</option>
          <option value="de">German (DE)</option>
          <option value="el">Greek (EL)</option>
          <option value="es">Spanish (ES)</option>
          <option value="et">Estonian (ET)</option>
          <option value="fi">Finnish (FI)</option>
          <option value="fr">French (FR)</option>
          <option value="ga">Irish (GA)</option>
          <option value="hr">Croatian (HR)</option>
          <option value="hu">Hungarian (HU)</option>
          <option value="it">Italian (IT)</option>
          <option value="lt">Lithuanian (LT)</option>
          <option value="lv">Latvian (LV)</option>
          <option value="mt">Maltese (MT)</option>
          <option value="nl">Dutch (NL)</option>
          <option value="pl">Polish (PL)</option>
          <option value="pt">Portuguese (PT)</option>
          <option value="ro">Romanian (RO)</option>
          <option value="sk">Slovak (SK)</option>
          <option value="sl">Slovenian (SL)</option>
          <option value="sv">Swedish (SV)</option>
        </select>

        <select id="regionSelect" class="custom-select">
          <option value="eu" data-i18n="region_eu">European Union (EU)</option>
          <option value="at" data-i18n="region_at">Austria (AT)</option>
          <option value="be" data-i18n="region_be">Belgium (BE)</option>
          <option value="bg" data-i18n="region_bg">Bulgaria (BG)</option>
          <option value="cy" data-i18n="region_cy">Cyprus (CY)</option>
          <option value="cz" data-i18n="region_cz">Czechia (CZ)</option>
          <option value="de" data-i18n="region_de">Germany (DE)</option>
          <option value="dk" data-i18n="region_dk">Denmark (DK)</option>
          <option value="ee" data-i18n="region_ee">Estonia (EE)</option>
          <option value="el" data-i18n="region_el">Greece (EL)</option>
          <option value="es" data-i18n="region_es">Spain (ES)</option>
          <option value="fi" data-i18n="region_fi">Finland (FI)</option>
          <option value="fr" data-i18n="region_fr">France (FR)</option>
          <option value="hr" data-i18n="region_hr">Croatia (HR)</option>
          <option value="hu" data-i18n="region_hu">Hungary (HU)</option>
          <option value="ie" data-i18n="region_ie">Ireland (IE)</option>
          <option value="it" data-i18n="region_it">Italy (IT)</option>
          <option value="lt" data-i18n="region_lt">Lithuania (LT)</option>
          <option value="lu" data-i18n="region_lu">Luxembourg (LU)</option>
          <option value="lv" data-i18n="region_lv">Latvia (LV)</option>
          <option value="mt" data-i18n="region_mt">Malta (MT)</option>
          <option value="nl" data-i18n="region_nl">Netherlands (NL)</option>
          <option value="pl" data-i18n="region_pl">Poland (PL)</option>
          <option value="pt" data-i18n="region_pt">Portugal (PT)</option>
          <option value="ro" data-i18n="region_ro">Romania (RO)</option>
          <option value="se" data-i18n="region_se">Sweden (SE)</option>
          <option value="si" data-i18n="region_si">Slovenia (SI)</option>
          <option value="sk" data-i18n="region_sk">Slovakia (SK)</option>
        </select>
      </div>
    </div>

    <p data-i18n="intro1_html">This is a research tool that visualizes <b>over 400 occupations</b> from the <a href="https://ec.europa.eu/esco/portal/home">ESCO framework</a>, covering the European job market. Each rectangle's <b>area</b> is proportional to total employment. <b>Color</b> shows the selected metric &mdash; toggle between projected growth outlook, median pay, education requirements, and AI exposure. Click any tile or node to view its detailed profile and ESCO data.</p>
    <p data-i18n="intro2_html"><b>LLM-powered coloring:</b> The pipeline scores each occupation via Gemini. The "Digital AI Exposure" metric estimates how much current AI will reshape each occupation based on routine digital knowledge processing vs hands-on real-world interaction.</p>
    <p data-i18n="attribution_html"><b>Acknowledgements & Credits:</b> Based on the original open-source visualizer by <a href="https://github.com/karpathy/jobs" target="_blank" rel="noopener"><b>Andrej Karpathy</b></a> (<a href="https://karpathy.ai/jobs/" target="_blank" rel="noopener">karpathy.ai/jobs</a>), expanded and adapted for the European Union with 27 Eurostat datasets, 24 official EU languages, 2D Scatter Matrix, Country Benchmark, and embeddable widgets.</p>
    <details>
      <summary data-i18n="prompt_summary">View the Digital AI Exposure scoring prompt (example)</summary>
      <div class="prompt-box">You are an expert analyst evaluating how exposed different occupations are to AI. You will be given a detailed description of an occupation from the ESCO framework (European Skills, Competences, Qualifications and Occupations).

Rate the occupation's overall AI Exposure on a scale from 0 to 10.

AI Exposure measures: how much will AI reshape this occupation? Consider both direct effects (AI automating tasks currently done by humans) and indirect effects (AI making each worker so productive that fewer are needed).

- 0–1: Minimal exposure. Hands-on physical work.
- 2–3: Low exposure. Mostly physical/interpersonal.
- 4–5: Moderate exposure. Mix of physical & knowledge work.
- 6–7: High exposure. Predominantly knowledge work.
- 8–9: Very high exposure. Pure computer/digital knowledge tasks.
- 10: Maximum exposure. Routine information processing.</div>
    </details>
    <p data-i18n="caveat_html"><b>Caveat on Digital AI Exposure scores:</b> These are rough LLM estimates, not rigorous predictions. A high score does not predict the job will disappear. Software developers score 9/10 because AI is transforming their work &mdash; but demand for software could easily <em>grow</em> as each developer becomes more productive.</p>
    <p data-i18n="methodology_html"><b>Data Methodology:</b> Total Employment reflects exact Eurostat census figures. Growth, Pay, and Education metrics are algorithmic approximations imputed directly from official Eurostat 2-digit broad category averages.</p>
  </div>

  <div class="toolbar-section">
    <div class="controls-row">
      <div class="controls-left">
        <div class="stat-section">
          <h3 data-i18n="layer">Layer</h3>
          <div class="color-toggle" id="colorToggle">
            <button data-mode="outlook" class="active" data-i18n="btn_outlook">Growth Outlook</button>
            <button data-mode="pay" data-i18n="btn_pay">Median Pay</button>
            <button data-mode="education" data-i18n="btn_education">Education</button>
            <button data-mode="exposure" data-i18n="btn_exposure">Digital AI Exposure</button>
          </div>
        </div>

        <div class="gradient-legend">
          <span id="legendLow" data-i18n="legend_declining">Declining</span>
          <canvas id="gradientLegend" width="180" height="10"></canvas>
          <span id="legendHigh" data-i18n="legend_growing">Growing</span>
        </div>
      </div>

      <div class="controls-right">
        <div class="search-container">
          <span class="search-icon">🔍</span>
          <input type="text" id="searchInput" data-i18n-placeholder="search_placeholder" placeholder="Search by title or code...">
        </div>
      </div>
    </div>

    <!-- Faceted Filters Bar -->
    <div class="filter-bar">
      <div class="filter-item">
        <label data-i18n="filter_sector">Sector:</label>
        <select id="sectorFilter" class="custom-select" style="max-width: 180px;">
          <option value="all" data-i18n="filter_all_sectors">All Sectors</option>
        </select>
      </div>

      <div class="filter-item">
        <label data-i18n="filter_edu">Education:</label>
        <select id="eduFilter" class="custom-select" style="max-width: 180px;">
          <option value="all" data-i18n="filter_all_edu">All Levels</option>
        </select>
      </div>

      <div class="filter-item">
        <label data-i18n="filter_wef">WEF 2032:</label>
        <select id="wefFilter" class="custom-select" style="max-width: 210px;">
          <option value="all" data-i18n="filter_wef_all">All Occupations</option>
        </select>
      </div>

      <div class="filter-item filter-slider-container">
        <label data-i18n="filter_min_exposure">Min. AI Exposure:</label>
        <input type="range" id="minExposureFilter" min="0" max="10" step="1" value="0">
        <span class="filter-val-badge" id="minExposureVal">&ge; 0</span>
      </div>

      <button id="btnResetFilters" class="btn-reset-filters" data-i18n="filter_reset">Reset Filters</button>
    </div>
  </div>

  <!-- Live Rankings Row -->
  <div class="rankings-row" id="rankingsRow">
    <div class="ranking-card">
      <div class="ranking-header">
        <h4><span>⚡</span> <span data-i18n="top_exposed">Top AI-Exposed</span></h4>
      </div>
      <div class="ranking-list" id="topExposedList"></div>
    </div>
    <div class="ranking-card">
      <div class="ranking-header">
        <h4><span>🛡️</span> <span data-i18n="top_resilient">Most AI-Resilient</span></h4>
      </div>
      <div class="ranking-list" id="topResilientList"></div>
    </div>
  </div>

  <div class="stats-row">
    <div class="stat-section">
      <h3 data-i18n="total_jobs">Total jobs</h3>
      <div class="stat-big" id="statTotalJobs">&mdash;</div>
    </div>
    <div class="stat-section" id="block2"></div>
    <div class="stat-section" id="block3"></div>
    <div class="stat-section" id="block4"></div>
    <div class="stat-section" id="block5"></div>
    <div class="stat-section" id="block6"></div>
    <div class="stat-section" id="block7"></div>
    <div class="stat-section" id="block8"></div>
  </div>
</div>

<div id="canvas-container">
  <canvas id="canvas"></canvas>
</div>

<div class="footer">
  <div id="footer-quote"></div>
  <div class="footer-bottom">
    Data: <a href="https://ec.europa.eu/eurostat" target="_blank" rel="noopener">Eurostat</a> &middot;
    Taxonomy: <a href="https://esco.ec.europa.eu" target="_blank" rel="noopener">ESCO</a> &middot;
    Based on <a href="https://github.com/karpathy/jobs" target="_blank" rel="noopener">karpathy/jobs</a> by Andrej Karpathy &middot;
    <a href="https://github.com/alexandrucruceanu/EU-jobs" target="_blank" rel="noopener">EU-jobs GitHub</a>
  </div>
</div>

</div> <!-- /#wrapper -->

<!-- Tooltip -->
<div id="tooltip">
  <div class="tt-title"></div>
  <div class="tt-exposure"></div>
  <div class="tt-stats"></div>
  <div class="tt-rationale"></div>
</div>

<!-- ESCO Detail Drawer Modal -->
<div id="drawer-overlay"></div>
<div id="drawer-panel">
  <div class="drawer-header">
    <div class="drawer-title-group">
      <h2 id="drawerTitle">Occupation Title</h2>
      <div class="drawer-badges">
        <span class="tag-badge isco" id="drawerIsco">ISCO 0000</span>
        <span class="tag-badge" id="drawerCategory">Sector</span>
      </div>
    </div>
    <button class="btn-close-drawer" id="btnCloseDrawer" title="Close">&times;</button>
  </div>
  <div class="drawer-body">
    <div id="drawerWefBanner" class="drawer-wef-banner">
      <span id="drawerWefText">WEF 2032</span>
      <a href="report-2032.html" id="drawerWefLink" data-i18n="wef_read_report">Read WEF 2027–2032 Interactive Report →</a>
    </div>
    <div class="drawer-score-box">
      <div class="score-box-top">
        <span class="score-label" data-i18n="ai_risk_score">AI Exposure Score</span>
        <span class="score-val" id="drawerScoreVal">8/10</span>
      </div>
      <div class="score-meter">
        <div class="score-meter-fill" id="drawerScoreMeter"></div>
      </div>
      <p class="score-rationale-text" id="drawerRationale"></p>
    </div>

    <div class="drawer-stats-grid">
      <div class="drawer-stat-card">
        <div class="ds-label" data-i18n="country_pay">Median Pay (Region)</div>
        <div class="ds-val" id="drawerPayVal">&euro;0</div>
        <div class="ds-sub" id="drawerPaySub">Annual</div>
      </div>
      <div class="drawer-stat-card">
        <div class="ds-label" data-i18n="tt_jobs">Employment</div>
        <div class="ds-val" id="drawerJobsVal">0</div>
        <div class="ds-sub" id="drawerJobsShare">0% of total</div>
      </div>
      <div class="drawer-stat-card">
        <div class="ds-label" data-i18n="tt_outlook">Growth Outlook</div>
        <div class="ds-val" id="drawerOutlookVal">+0%</div>
        <div class="ds-sub" id="drawerOutlookDesc">Average</div>
      </div>
      <div class="drawer-stat-card">
        <div class="ds-label" data-i18n="tt_education">Education Level</div>
        <div class="ds-val" id="drawerEduVal" style="font-size:14px; font-weight:600;">Bachelor's</div>
      </div>
    </div>

    <div class="drawer-benchmark-card" id="drawerBenchmarkCard">
      <div class="benchmark-header">
        <strong data-i18n="eu_benchmark_pay">Salary Benchmark vs. EU Average</strong>
        <span id="drawerBenchmarkDiff" style="font-weight:600;"></span>
      </div>
      <div class="benchmark-bars">
        <div class="benchmark-row">
          <span class="benchmark-label" id="drawerRegionLabel">Region</span>
          <div class="benchmark-track"><div class="benchmark-fill" id="drawerRegionBar" style="background:#3b82f6;"></div></div>
          <span class="benchmark-val" id="drawerRegionPayText">&euro;0</span>
        </div>
        <div class="benchmark-row">
          <span class="benchmark-label">EU27 Avg</span>
          <div class="benchmark-track"><div class="benchmark-fill" id="drawerEuBar" style="background:#8b5cf6;"></div></div>
          <span class="benchmark-val" id="drawerEuPayText">&euro;0</span>
        </div>
      </div>
    </div>

    <div class="drawer-actions">
      <a href="#" target="_blank" class="btn-primary-drawer" id="drawerEscoLink">
        <span>↗</span> <span data-i18n="view_esco_portal">View on ESCO Portal</span>
      </a>
      <button class="btn-secondary-drawer" id="drawerShareBtn">
        <span>🔗</span> <span data-i18n="share_link">Copy Link</span>
      </button>
    </div>
  </div>
</div>

<!-- Personal Quiz & Career Card Modal -->
<div id="quiz-modal-overlay">
  <div id="quiz-modal-panel">
    <div class="modal-header-standard">
      <div>
        <h2><span>⚡</span> <span data-i18n="quiz_modal_title">Personal AI Job Impact Calculator</span></h2>
        <p data-i18n="quiz_modal_sub">Find out your AI exposure score, salary rank, and risk level across the European labor market.</p>
      </div>
      <button class="btn-close-drawer" id="btnCloseQuiz" title="Close">&times;</button>
    </div>
    <div class="quiz-body">
      <div class="quiz-field">
        <label data-i18n="quiz_step1_label">1. Enter your job title:</label>
        <input type="text" id="quizJobInput" class="quiz-input" data-i18n-placeholder="quiz_search_placeholder" placeholder="Type your job title (e.g. Fullstack Developer, Growth Hacker, Nurse)..." autocomplete="off">
        <div class="quiz-autocomplete-list" id="quizAutocompleteList"></div>
      </div>

      <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 12px;">
        <div class="quiz-field">
          <label data-i18n="quiz_step2_label">2. Select country:</label>
          <select id="quizCountrySelect" class="custom-select" style="padding: 10px; font-size: 13px;">
            <option value="eu">European Union (EU)</option>
            <option value="at">Austria (AT)</option>
            <option value="be">Belgium (BE)</option>
            <option value="bg">Bulgaria (BG)</option>
            <option value="cy">Cyprus (CY)</option>
            <option value="cz">Czechia (CZ)</option>
            <option value="de">Germany (DE)</option>
            <option value="dk">Denmark (DK)</option>
            <option value="ee">Estonia (EE)</option>
            <option value="el">Greece (EL)</option>
            <option value="es">Spain (ES)</option>
            <option value="fi">Finland (FI)</option>
            <option value="fr">France (FR)</option>
            <option value="hr">Croatia (HR)</option>
            <option value="hu">Hungary (HU)</option>
            <option value="ie">Ireland (IE)</option>
            <option value="it">Italy (IT)</option>
            <option value="lt">Lithuania (LT)</option>
            <option value="lu">Luxembourg (LU)</option>
            <option value="lv">Latvia (LV)</option>
            <option value="mt">Malta (MT)</option>
            <option value="nl">Netherlands (NL)</option>
            <option value="pl">Poland (PL)</option>
            <option value="pt">Portugal (PT)</option>
            <option value="ro">Romania (RO)</option>
            <option value="se">Sweden (SE)</option>
            <option value="si">Slovenia (SI)</option>
            <option value="sk">Slovakia (SK)</option>
          </select>
        </div>
        <div class="quiz-field">
          <label data-i18n="quiz_step3_label">3. Optional: Salary (€):</label>
          <input type="number" id="quizSalaryInput" class="quiz-input" placeholder="Official Median (€)">
        </div>
      </div>

      <button id="btnGenerateQuizCard" class="quiz-btn-generate">
        <span>✨</span> <span data-i18n="quiz_calculate_btn">Analyze & Generate Career Card</span>
      </button>

      <!-- AI Semantic Matching Suggestions Section -->
      <div class="ai-match-container" id="aiMatchContainer">
        <div class="ai-match-header">
          <span class="ai-sparkle">✨</span>
          <div>
            <strong data-i18n="ai_matching_title">AI Occupation Matcher</strong>
            <div class="ai-match-sub" id="aiMatchSub" data-i18n="ai_matching_sub">We analyzed your job title. Select the closest official European occupation:</div>
          </div>
        </div>
        <div class="ai-match-grid" id="aiMatchGrid"></div>
      </div>

      <div class="quiz-card-result-container" id="quizResultContainer">
        <div class="quiz-card-preview">
          <canvas id="quizCardCanvas" width="1200" height="630"></canvas>
        </div>

        <div class="quiz-share-actions">
          <button class="btn-share primary" id="btnDownloadQuizPng">
            <span>📥</span> <span data-i18n="quiz_download_card">Download Image (PNG)</span>
          </button>
          <button class="btn-share" id="btnCopyQuizText">
            <span>📋</span> <span data-i18n="quiz_copy_post">Copy Share Text</span>
          </button>
          <a href="#" target="_blank" class="btn-share x-twitter" id="btnShareQuizX">
            <span>𝕏</span> <span data-i18n="quiz_share_x">Share on X</span>
          </a>
          <a href="#" target="_blank" class="btn-share linkedin" id="btnShareQuizLinkedin">
            <span>in</span> <span data-i18n="quiz_share_linkedin">Share on LinkedIn</span>
          </a>
          <button class="btn-share" id="btnExploreQuizJob">
            <span>🔍</span> <span data-i18n="quiz_explore_in_treemap">Explore in Treemap</span>
          </button>
        </div>
      </div>
    </div>
  </div>
</div>

<!-- Compare Countries Modal -->
<div id="compare-modal-overlay">
  <div id="compare-modal-panel">
    <div class="modal-header-standard">
      <div>
        <h2><span>⚖️</span> <span data-i18n="compare_modal_title">EU Country-vs-Country Labor Benchmark</span></h2>
        <p data-i18n="compare_modal_sub">Compare salaries, workforce volume, and AI exposure distributions side-by-side across European member states.</p>
      </div>
      <button class="btn-close-drawer" id="btnCloseCompare" title="Close">&times;</button>
    </div>
    <div class="compare-modal-body">
      <!-- Country Dual Pickers -->
      <div class="compare-selector-bar">
        <div>
          <label style="font-size: 11px; font-weight: 700; color: var(--fg2); display: block; margin-bottom: 4px;" data-i18n="compare_country_a">Country A</label>
          <select id="compareSelectA" class="custom-select" style="width: 100%; font-size: 13px; padding: 8px 12px; font-weight: 600;">
            <option value="es">Spain (ES)</option>
            <option value="de" selected>Germany (DE)</option>
            <option value="fr">France (FR)</option>
            <option value="it">Italy (IT)</option>
            <option value="nl">Netherlands (NL)</option>
            <option value="pl">Poland (PL)</option>
            <option value="se">Sweden (SE)</option>
            <option value="at">Austria (AT)</option>
            <option value="be">Belgium (BE)</option>
            <option value="ie">Ireland (IE)</option>
            <option value="pt">Portugal (PT)</option>
            <option value="ro">Romania (RO)</option>
            <option value="dk">Denmark (DK)</option>
            <option value="fi">Finland (FI)</option>
            <option value="cz">Czechia (CZ)</option>
            <option value="el">Greece (EL)</option>
            <option value="hu">Hungary (HU)</option>
          </select>
        </div>

        <span class="compare-vs-badge">VS</span>

        <div>
          <label style="font-size: 11px; font-weight: 700; color: var(--fg2); display: block; margin-bottom: 4px;" data-i18n="compare_country_b">Country B</label>
          <select id="compareSelectB" class="custom-select" style="width: 100%; font-size: 13px; padding: 8px 12px; font-weight: 600;">
            <option value="es" selected>Spain (ES)</option>
            <option value="de">Germany (DE)</option>
            <option value="fr">France (FR)</option>
            <option value="it">Italy (IT)</option>
            <option value="nl">Netherlands (NL)</option>
            <option value="pl">Poland (PL)</option>
            <option value="se">Sweden (SE)</option>
            <option value="at">Austria (AT)</option>
            <option value="be">Belgium (BE)</option>
            <option value="ie">Ireland (IE)</option>
            <option value="pt">Portugal (PT)</option>
            <option value="ro">Romania (RO)</option>
            <option value="dk">Denmark (DK)</option>
            <option value="fi">Finland (FI)</option>
            <option value="cz">Czechia (CZ)</option>
            <option value="el">Greece (EL)</option>
            <option value="hu">Hungary (HU)</option>
          </select>
        </div>
      </div>

      <!-- Comparative KPI Cards -->
      <div class="compare-kpi-grid">
        <div class="compare-kpi-card">
          <div class="compare-kpi-title" data-i18n="compare_metric_workforce">Total Workforce</div>
          <div class="compare-kpi-row"><span id="kpiWorkforceA">0M</span> <span style="color:var(--fg2);">vs</span> <span id="kpiWorkforceB">0M</span></div>
          <div class="compare-kpi-diff" id="kpiWorkforceDiff">+0%</div>
        </div>

        <div class="compare-kpi-card">
          <div class="compare-kpi-title" data-i18n="compare_metric_salary">Avg. Annual Pay</div>
          <div class="compare-kpi-row"><span id="kpiSalaryA">€0</span> <span style="color:var(--fg2);">vs</span> <span id="kpiSalaryB">€0</span></div>
          <div class="compare-kpi-diff" id="kpiSalaryDiff">+0%</div>
        </div>

        <div class="compare-kpi-card">
          <div class="compare-kpi-title" data-i18n="compare_metric_exposure">Avg. AI Exposure</div>
          <div class="compare-kpi-row"><span id="kpiExposureA">0.0</span> <span style="color:var(--fg2);">vs</span> <span id="kpiExposureB">0.0</span></div>
          <div class="compare-kpi-diff" id="kpiExposureDiff">0.0</div>
        </div>

        <div class="compare-kpi-card">
          <div class="compare-kpi-title" data-i18n="compare_metric_wages_exposed">Wages at AI Risk</div>
          <div class="compare-kpi-row"><span id="kpiWagesA">€0B</span> <span style="color:var(--fg2);">vs</span> <span id="kpiWagesB">€0B</span></div>
          <div class="compare-kpi-diff" id="kpiWagesDiff">+0%</div>
        </div>
      </div>

      <!-- Sector by Sector Comparison Breakdown -->
      <div style="display:flex; flex-direction:column; gap:6px;">
        <label style="font-size:13px; font-weight:700;" data-i18n="compare_sector_breakdown">Sector Salary Comparison</label>
        <div class="compare-sector-table" id="compareSectorTable"></div>
      </div>

      <!-- Live Comparison Card Preview & Share Actions -->
      <div class="quiz-card-preview" style="margin-top: 8px;">
        <canvas id="compareCardCanvas" width="1200" height="630"></canvas>
      </div>

      <div class="quiz-share-actions">
        <button class="btn-share primary" id="btnDownloadComparePng">
          <span>📥</span> <span data-i18n="compare_download_card">Download Comparison Card (PNG)</span>
        </button>
        <button class="btn-share" id="btnCopyCompareText">
          <span>📋</span> <span data-i18n="quiz_copy_post">Copy Summary</span>
        </button>
        <a href="#" target="_blank" class="btn-share x-twitter" id="btnShareCompareX">
          <span>𝕏</span> <span data-i18n="compare_share_x">Share on X</span>
        </a>
        <a href="#" target="_blank" class="btn-share linkedin" id="btnShareCompareLinkedin">
          <span>in</span> <span data-i18n="compare_share_linkedin">Share on LinkedIn</span>
        </a>
      </div>
    </div>
  </div>
</div>

<!-- Embed Modal -->
<div id="embed-modal-overlay">
  <div id="embed-modal-panel">
    <div class="modal-header-standard">
      <div>
        <h2><span>&lt;/&gt;</span> <span data-i18n="embed_modal_title">Embed Interactive Visualizer</span></h2>
        <p data-i18n="embed_modal_sub">Add this live European job market visualizer to your blog, article, or website.</p>
      </div>
      <button class="btn-close-drawer" id="btnCloseEmbed" title="Close">&times;</button>
    </div>
    <div class="embed-modal-body">
      <div class="embed-config-grid" style="display: grid; grid-template-columns: 1fr 1fr 1fr 1fr; gap: 10px;">
        <div class="quiz-field">
          <label>View Mode:</label>
          <select id="embedConfigView" class="custom-select">
            <option value="treemap">Treemap View</option>
            <option value="matrix">Scatter Matrix View</option>
          </select>
        </div>
        <div class="quiz-field">
          <label>Region:</label>
          <select id="embedConfigRegion" class="custom-select">
            <option value="eu">European Union (EU)</option>
            <option value="de">Germany (DE)</option>
            <option value="fr">France (FR)</option>
            <option value="es">Spain (ES)</option>
            <option value="it">Italy (IT)</option>
            <option value="nl">Netherlands (NL)</option>
            <option value="pl">Poland (PL)</option>
            <option value="se">Sweden (SE)</option>
            <option value="at">Austria (AT)</option>
            <option value="be">Belgium (BE)</option>
            <option value="ie">Ireland (IE)</option>
            <option value="pt">Portugal (PT)</option>
            <option value="ro">Romania (RO)</option>
          </select>
        </div>
        <div class="quiz-field">
          <label>Color Layer:</label>
          <select id="embedConfigLayer" class="custom-select">
            <option value="exposure">Digital AI Exposure</option>
            <option value="pay">Median Pay</option>
            <option value="outlook">Growth Outlook</option>
          </select>
        </div>
        <div class="quiz-field">
          <label>Theme:</label>
          <select id="embedConfigTheme" class="custom-select">
            <option value="dark">Dark Theme</option>
            <option value="light">Light Theme</option>
          </select>
        </div>
      </div>

      <div class="quiz-field">
        <label>HTML Embed Code:</label>
        <textarea id="embedCodeTextarea" class="embed-code-box" readonly></textarea>
      </div>

      <div style="display: flex; gap: 8px; flex-wrap: wrap;">
        <button class="btn-share primary" id="btnCopyEmbedCode">
          <span>📋</span> <span data-i18n="embed_copy_code">Copy Embed Code</span>
        </button>
        <a href="#" target="_blank" class="btn-share" id="btnOpenEmbedPreviewTab">
          <span>↗</span> <span>Open in New Tab</span>
        </a>
      </div>

      <div class="embed-preview-wrapper" style="margin-top: 6px; display: flex; flex-direction: column; gap: 6px;">
        <label style="font-size: 12px; font-weight: 600; color: var(--fg2);" data-i18n="embed_preview_title">Live Widget Preview</label>
        <iframe id="embedPreviewIframe" src="" width="100%" height="340" frameborder="0" style="border:1px solid var(--border);border-radius:8px;background:var(--bg2);"></iframe>
      </div>
    </div>
  </div>
</div>

<div id="toast-msg">Copied to clipboard!</div>

<script>
window.__i18n = {};
function _t(key) { return window.__i18n[key] || key; }
function _t_job(title) {
  const k = "job_" + title.replace(/[^a-zA-Z0-9]+/g, '_').replace(/^_|_$/g, '').toLowerCase();
  return window.__i18n[k] || title;
}

// ── State Variables ──────────────────────────────────────────────────
let data = [];
let euDataMap = {}; // Code/Slug -> EU Benchmark data
let rects = [];     // For Treemap
let scatterNodes = []; // For Scatter Matrix
let groupRects = [];  // domain-level rectangles
let hovered = null;
let selectedJob = null;
let currentView = "treemap"; // "treemap" | "matrix"
let colorMode = "outlook";
let searchTerm = "";
let selectedSector = "all";
let selectedEducation = "all";
let selectedWef = "all";
let minExposure = 0;

const WEF_2032_GROUPS = {
  growth: new Set(["2529","2141","2512","2153","2521","2523","2120","2221","2514","2511"]),
  volume: new Set(["6111","7111","2221","6113","5131","8332","2635","3212","8160","5322"]),
  lost: new Set(["5230","4321","4110","4222","4311","5223","2411","4132","4211","3343"])
};
function getWefTag(code) {
  const c = code != null ? String(code) : "";
  if (WEF_2032_GROUPS.lost.has(c)) return "lost";
  if (WEF_2032_GROUPS.growth.has(c)) return "growth";
  if (WEF_2032_GROUPS.volume.has(c)) return "volume";
  return null;
}
let payMin = 25000, payMax = 250000;
let currentRegion = "eu";

// Quiz state
let quizSelectedJob = null;
let quizUserCustomTitle = "";

// Compare state
let compareDataA = [];
let compareDataB = [];

const canvas = document.getElementById("canvas");
const ctx = canvas.getContext("2d");
let dpr = window.devicePixelRatio || 1;
const MARGIN = 12, GAP = 1.5, CAT_PAD = 3;

// ── Sector Labels ────────────────────────────────────────────────────
const SECTOR_LABELS = {
  "management": "Management",
  "business-and-financial": "Business & Financial",
  "computer-and-information-technology": "Technology",
  "architecture-and-engineering": "Engineering",
  "life-physical-and-social-science": "Science",
  "healthcare": "Healthcare",
  "education-training-and-library": "Education",
  "arts-design-media-and-legal": "Arts, Media & Legal",
  "protective-service": "Protective Services",
  "food-preparation-and-serving": "Food & Hospitality",
  "building-and-grounds-cleaning": "Building & Grounds",
  "personal-care-and-service": "Personal Care",
  "sales": "Sales",
  "office-and-administrative-support": "Office & Admin",
  "farming-fishing-and-forestry": "Agriculture & Forestry",
  "construction-and-extraction": "Construction",
  "installation-maintenance-and-repair": "Maintenance & Repair",
  "production": "Production",
  "transportation-and-material-moving": "Transport & Logistics",
};
function sectorLabel(slug) {
  const key = "cat_" + slug.replace(/-/g, '_');
  const t = _t(key);
  return t !== key ? t : (SECTOR_LABELS[slug] || slug);
}

const EDU_LEVELS = [
  "No formal educational credential",
  "High school diploma or equivalent",
  "Postsecondary nondegree award",
  "Some college, no degree",
  "Associate's degree",
  "Bachelor's degree",
  "Master's degree",
  "Doctoral or professional degree",
];

// ── Color Scales ─────────────────────────────────────────────────────
function boostContrast(t) {
  const c = (t - 0.5) * 2;
  const b = Math.sign(c) * Math.pow(Math.abs(c), 0.55);
  return b / 2 + 0.5;
}

function greenRedCSS(t, alpha = 1) {
  t = boostContrast(Math.max(0, Math.min(1, t)));
  let r, g, b;
  if (t < 0.5) {
    const s = t / 0.5;
    r = Math.round(30 + s * 200);
    g = Math.round(180 - s * 20);
    b = Math.round(40 - s * 20);
  } else {
    const s = (t - 0.5) / 0.5;
    r = Math.round(230 + s * 25);
    g = Math.round(160 - s * 130);
    b = Math.round(20 - s * 5);
  }
  return `rgba(${r},${g},${b},${alpha})`;
}

function outlookColor(v, a) {
  if (v == null) return `rgba(128,128,128,${a})`;
  return greenRedCSS(1 - Math.max(0, Math.min(1, (v + 12) / 24)), a);
}
function payColor(v, a) {
  if (v == null) return `rgba(128,128,128,${a})`;
  const lo = Math.max(1, payMin), hi = Math.max(lo + 1, payMax);
  const t = 1 - (Math.log(Math.max(lo, Math.min(hi, v))) - Math.log(lo)) / (Math.log(hi) - Math.log(lo));
  return greenRedCSS(t, a);
}
function eduColor(idx, a) {
  if (idx < 0) return `rgba(128,128,128,${a})`;
  return greenRedCSS(1 - idx / (EDU_LEVELS.length - 1), a);
}
function exposureColor(v, a) {
  if (v == null) return `rgba(128,128,128,${a})`;
  return greenRedCSS(v / 10, a);
}

function tileColorCSS(d, alpha = 1) {
  if (colorMode === "exposure") return exposureColor(d.exposure, alpha);
  if (colorMode === "outlook") return outlookColor(d.outlook, alpha);
  if (colorMode === "pay") return payColor(d.pay, alpha);
  if (colorMode === "education") {
    return eduColor(EDU_LEVELS.indexOf(d.education), alpha);
  }
  return `rgba(128,128,128,${alpha})`;
}

function tileSubInfo(r) {
  if (colorMode === "exposure") {
    return (r.exposure != null ? r.exposure + "/10" : "") +
           (r.jobs ? " \u00b7 " + formatNumber(r.jobs) + " jobs" : "");
  }
  if (colorMode === "outlook") {
    const o = r.outlook != null ? (r.outlook > 0 ? "+" : "") + r.outlook + "%" : "";
    return o + (r.jobs ? " \u00b7 " + formatNumber(r.jobs) + " jobs" : "");
  }
  if (colorMode === "pay") {
    return (r.pay != null ? formatPay(r.pay) : "") +
           (r.jobs ? " \u00b7 " + formatNumber(r.jobs) + " " + _t("tt_jobs") : "");
  }
  if (colorMode === "education") {
    const short = {
      "No formal educational credential": "No formal",
      "High school diploma or equivalent": "HS diploma",
      "Postsecondary nondegree award": "Postsecondary",
      "Some college, no degree": "Some college",
      "Associate's degree": "Associate's",
      "Bachelor's degree": "Bachelor's",
      "Master's degree": "Master's",
      "Doctoral or professional degree": "Doctoral/Prof",
    }[r.education] || "";
    return short + (r.jobs ? " \u00b7 " + formatNumber(r.jobs) + " " + _t("tt_jobs") : "");
  }
  return "";
}

// ── Match / Filter Check ─────────────────────────────────────────────
function isItemMatching(item) {
  const searchLower = searchTerm.toLowerCase().trim();
  if (searchLower) {
    const titleMatch = _t_job(item.title).toLowerCase().includes(searchLower);
    const codeMatch = (item.code && item.code.toString().includes(searchLower));
    if (!titleMatch && !codeMatch) return false;
  }
  if (selectedSector !== "all" && item.category !== selectedSector) return false;
  if (selectedEducation !== "all" && item.education !== selectedEducation) return false;
  if (selectedWef !== "all") {
    const c = item.code != null ? String(item.code) : "";
    if (selectedWef === "any") {
      if (!WEF_2032_GROUPS.growth.has(c) && !WEF_2032_GROUPS.volume.has(c) && !WEF_2032_GROUPS.lost.has(c)) return false;
    } else if (!WEF_2032_GROUPS[selectedWef] || !WEF_2032_GROUPS[selectedWef].has(c)) {
      return false;
    }
  }
  if (minExposure > 0 && (item.exposure == null || item.exposure < minExposure)) return false;
  return true;
}

// ── Squarified Treemap Layout ─────────────────────────────────────────
function squarify(items, x, y, w, h) {
  if (items.length === 0) return [];
  if (items.length === 1) return [{ ...items[0], rx: x, ry: y, rw: w, rh: h }];
  const total = items.reduce((s, d) => s + d.value, 0);
  if (total === 0) return [];
  const results = [];
  let remaining = [...items], cx = x, cy = y, cw = w, ch = h;
  while (remaining.length > 0) {
    const remTotal = remaining.reduce((s, d) => s + d.value, 0);
    const vertical = cw >= ch;
    const side = vertical ? ch : cw;
    let row = [remaining[0]], rowSum = remaining[0].value;
    for (let i = 1; i < remaining.length; i++) {
      const candidate = [...row, remaining[i]];
      const candidateSum = rowSum + remaining[i].value;
      if (worstAspect(candidate, candidateSum, side, remTotal, vertical ? cw : ch) <
          worstAspect(row, rowSum, side, remTotal, vertical ? cw : ch)) {
        row = candidate; rowSum = candidateSum;
      } else break;
    }
    const rowFraction = rowSum / remTotal;
    const rowThickness = vertical ? cw * rowFraction : ch * rowFraction;
    let offset = 0;
    for (const item of row) {
      const itemFraction = item.value / rowSum;
      const itemLength = side * itemFraction;
      if (vertical) results.push({ ...item, rx: cx, ry: cy + offset, rw: rowThickness, rh: itemLength });
      else results.push({ ...item, rx: cx + offset, ry: cy, rw: itemLength, rh: rowThickness });
      offset += itemLength;
    }
    if (vertical) { cx += rowThickness; cw -= rowThickness; }
    else { cy += rowThickness; ch -= rowThickness; }
    remaining = remaining.slice(row.length);
  }
  return results;
}

function worstAspect(row, rowSum, side, totalArea, availableExtent) {
  const rowExtent = availableExtent * (rowSum / totalArea);
  if (rowExtent === 0) return Infinity;
  let worst = 0;
  for (const item of row) {
    const itemLen = side * (item.value / rowSum);
    if (itemLen === 0) continue;
    const aspect = Math.max(rowExtent / itemLen, itemLen / rowExtent);
    if (aspect > worst) worst = aspect;
  }
  return worst;
}

// ── Layout Computation ────────────────────────────────────────────────
function layout() {
  const wrapper = document.getElementById("wrapper");
  const w = wrapper.clientWidth;
  const isMobile = window.innerWidth < 768;
  
  if (currentView === "treemap") {
    let h;
    const tx = MARGIN, ty = MARGIN, tw = w - MARGIN * 2;
    const byCategory = {};
    for (const d of data) { if (!byCategory[d.category]) byCategory[d.category] = []; byCategory[d.category].push(d); }
    const categories = Object.keys(byCategory).map(cat => ({
      cat, items: byCategory[cat].sort((a, b) => (b.jobs || 0) - (a.jobs || 0)),
      value: byCategory[cat].reduce((s, d) => s + (d.jobs || 1), 0),
    })).sort((a, b) => b.value - a.value);

    const totalValue = categories.reduce((s, c) => s + c.value, 0);

    if (isMobile) {
      groupRects = [];
      let currentY = ty;
      const minCatH = 160;
      const baseHeight = Math.max(1200, categories.length * minCatH);
      for (const c of categories) {
        const catH = Math.max(minCatH, (c.value / totalValue) * baseHeight);
        groupRects.push({ ...c, rx: tx, ry: currentY, rw: tw, rh: catH });
        currentY += catH + GAP * 2;
      }
      h = currentY + MARGIN;
    } else {
      h = Math.round(w * 3 / 4);
      const th = h - MARGIN * 2;
      groupRects = squarify(categories, tx, ty, tw, th);
    }

    canvas.width = w * dpr; canvas.height = h * dpr;
    canvas.style.width = w + "px"; canvas.style.height = h + "px";

    rects = [];
    for (const cr of groupRects) {
      const items = cr.items.map(d => ({ ...d, value: d.jobs || 1 }));
      const innerRects = squarify(items, cr.rx + CAT_PAD, cr.ry + CAT_PAD, cr.rw - CAT_PAD * 2, cr.rh - CAT_PAD * 2);
      if (innerRects.length > 0) innerRects[0].isLargestInCat = true;
      for (const ir of innerRects) rects.push(ir);
    }
  } else {
    // Scatter Matrix Layout
    const h = isMobile ? Math.max(560, Math.round(w * 1.1)) : Math.max(650, Math.round(w * 0.58));
    canvas.width = w * dpr; canvas.height = h * dpr;
    canvas.style.width = w + "px"; canvas.style.height = h + "px";

    const padL = isMobile ? 55 : 80;
    const padR = isMobile ? 25 : 40;
    const padT = isMobile ? 35 : 50;
    const padB = isMobile ? 50 : 65;

    const plotW = w - padL - padR;
    const plotH = h - padT - padB;

    const pays = data.filter(d => d.pay != null).map(d => d.pay);
    const minP = pays.length ? Math.min(...pays) * 0.85 : 15000;
    const maxP = pays.length ? Math.max(...pays) * 1.1 : 120000;

    const maxJobs = Math.max(...data.map(d => d.jobs || 1));
    const minR = isMobile ? 4 : 5, maxR = isMobile ? 18 : 28;

    scatterNodes = data.map(d => {
      const exp = d.exposure != null ? d.exposure : 5;
      const x = padL + (exp / 10) * plotW;
      
      const pay = d.pay != null ? d.pay : minP;
      const normY = Math.max(0, Math.min(1, (pay - minP) / (maxP - minP)));
      const y = padT + (1 - normY) * plotH;

      const r = minR + Math.sqrt((d.jobs || 1) / maxJobs) * (maxR - minR);
      return { ...d, x, y, r, plotW, plotH, padL, padR, padT, padB, minP, maxP };
    });
  }
}

// ── Drawing Engine ────────────────────────────────────────────────────
function draw() {
  const isLight = document.documentElement.getAttribute("data-theme") === "light";
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  
  const w = canvas.width / dpr;
  const h = canvas.height / dpr;
  ctx.fillStyle = isLight ? "#f1f5f9" : "#0a0a0f";
  ctx.fillRect(0, 0, w, h);

  if (currentView === "treemap") {
    drawTreemap(isLight);
  } else {
    drawScatterMatrix(isLight, w, h);
  }
}

function drawTreemap(isLight) {
  for (const r of rects) {
    const isHovered = r === hovered;
    const isMatch = isItemMatching(r);
    const g = GAP / 2, rx = r.rx + g, ry = r.ry + g, rw = r.rw - g * 2, rh = r.rh - g * 2;
    if (rw <= 0 || rh <= 0) continue;

    const baseAlpha = isHovered ? 0.9 : 0.6;
    const alpha = isMatch ? baseAlpha : baseAlpha * 0.12;

    ctx.fillStyle = tileColorCSS(r, alpha);
    ctx.fillRect(rx, ry, rw, rh);

    if (isHovered || (isMatch && (searchTerm || selectedSector !== "all" || selectedWef !== "all" || minExposure > 0))) {
      ctx.strokeStyle = isHovered ? (isLight ? "#000" : "#fff") : (isLight ? "rgba(0,0,0,0.4)" : "rgba(255,255,255,0.4)");
      ctx.lineWidth = isHovered ? 2.5 : 1;
      ctx.strokeRect(rx, ry, rw, rh);
    }

    if ((rw > 50 && rh > 18) || (r.isLargestInCat && rw > 30 && rh > 14)) {
      ctx.save(); ctx.beginPath(); ctx.rect(rx + 4, ry + 2, rw - 8, rh - 4); ctx.clip();
      const fontSize = Math.min(13, Math.max(9, Math.min(rw / 10, rh / 3)));
      ctx.font = `500 ${fontSize}px -apple-system, system-ui, sans-serif`;

      const textAlpha = isMatch ? 0.9 : 0.2;
      ctx.fillStyle = isHovered ? (isLight ? "#000" : "#fff") : (isLight ? `rgba(15,23,42,${textAlpha})` : `rgba(255,255,255,${textAlpha})`);

      ctx.textBaseline = "top";
      ctx.fillText(_t_job(r.title), rx + 5, ry + 4);
      if (rh > 30 && rw > 50) {
        ctx.font = `400 ${Math.max(8, fontSize - 2)}px -apple-system, system-ui, sans-serif`;
        ctx.fillStyle = isLight ? `rgba(15,23,42,${textAlpha * 0.65})` : `rgba(255,255,255,${textAlpha * 0.65})`;
        ctx.fillText(tileSubInfo(r), rx + 5, ry + 4 + fontSize + 2);
      }
      ctx.restore();
    }
  }

  for (const gr of groupRects) {
    ctx.strokeStyle = isLight ? "rgba(0,0,0,0.15)" : "rgba(255,255,255,0.18)";
    ctx.lineWidth = 1.5;
    ctx.strokeRect(gr.rx + 0.5, gr.ry + 0.5, gr.rw - 1, gr.rh - 1);
    if (gr.rw > 40 && gr.rh > 16) {
      const label = sectorLabel(gr.cat);
      const fs = Math.min(14, Math.max(9, Math.min(gr.rw / 12, gr.rh / 5)));
      ctx.font = `700 ${fs}px -apple-system, system-ui, sans-serif`;
      ctx.textBaseline = "bottom";
      ctx.fillStyle = isLight ? "rgba(0,0,0,0.35)" : "rgba(255,255,255,0.35)";
      const metrics = ctx.measureText(label);
      const lx = gr.rx + gr.rw - metrics.width - 6;
      const ly = gr.ry + gr.rh - 4;
      ctx.fillText(label, lx, ly);
    }
  }
}

function drawScatterMatrix(isLight, w, h) {
  if (!scatterNodes.length) return;
  const sample = scatterNodes[0];
  const { padL, padR, padT, padB, minP, maxP } = sample;
  const plotW = w - padL - padR;
  const plotH = h - padT - padB;
  const midX = padL + plotW / 2;
  const midY = padT + plotH / 2;

  // 1. Quadrant Background Tints
  ctx.fillStyle = isLight ? "rgba(239, 68, 68, 0.06)" : "rgba(239, 68, 68, 0.08)";
  ctx.fillRect(midX, padT, plotW / 2, plotH / 2);
  
  ctx.fillStyle = isLight ? "rgba(34, 197, 94, 0.06)" : "rgba(34, 197, 94, 0.08)";
  ctx.fillRect(padL, padT, plotW / 2, plotH / 2);

  ctx.fillStyle = isLight ? "rgba(59, 130, 246, 0.04)" : "rgba(59, 130, 246, 0.05)";
  ctx.fillRect(padL, midY, plotW / 2, plotH / 2);

  ctx.fillStyle = isLight ? "rgba(234, 179, 8, 0.06)" : "rgba(234, 179, 8, 0.08)";
  ctx.fillRect(midX, midY, plotW / 2, plotH / 2);

  // Quadrant Watermark Titles
  ctx.font = "600 13px -apple-system, system-ui, sans-serif";
  ctx.fillStyle = isLight ? "rgba(0,0,0,0.3)" : "rgba(255,255,255,0.3)";
  
  ctx.textAlign = "right"; ctx.textBaseline = "top";
  ctx.fillText(_t("quadrant_q1"), w - padR - 12, padT + 10);
  ctx.textAlign = "left"; ctx.textBaseline = "top";
  ctx.fillText(_t("quadrant_q2"), padL + 12, padT + 10);
  ctx.textAlign = "left"; ctx.textBaseline = "bottom";
  ctx.fillText(_t("quadrant_q3"), padL + 12, h - padB - 10);
  ctx.textAlign = "right"; ctx.textBaseline = "bottom";
  ctx.fillText(_t("quadrant_q4"), w - padR - 12, h - padB - 10);

  // 2. Axes & Gridlines
  ctx.strokeStyle = isLight ? "rgba(0,0,0,0.08)" : "rgba(255,255,255,0.08)";
  ctx.lineWidth = 1;

  for (let i = 0; i <= 10; i += 2) {
    const gx = padL + (i / 10) * plotW;
    ctx.beginPath(); ctx.moveTo(gx, padT); ctx.lineTo(gx, h - padB); ctx.stroke();
    ctx.font = "11px -apple-system, system-ui, sans-serif";
    ctx.fillStyle = isLight ? "#64748b" : "#888894";
    ctx.textAlign = "center"; ctx.textBaseline = "top";
    ctx.fillText(i.toString(), gx, h - padB + 8);
  }

  const ySteps = 5;
  for (let i = 0; i <= ySteps; i++) {
    const gy = padT + (i / ySteps) * plotH;
    ctx.beginPath(); ctx.moveTo(padL, gy); ctx.lineTo(w - padR, gy); ctx.stroke();
    const val = maxP - (i / ySteps) * (maxP - minP);
    ctx.font = "11px -apple-system, system-ui, sans-serif";
    ctx.fillStyle = isLight ? "#64748b" : "#888894";
    ctx.textAlign = "right"; ctx.textBaseline = "middle";
    ctx.fillText("€" + Math.round(val / 1000) + "K", padL - 8, gy);
  }

  ctx.strokeStyle = isLight ? "rgba(0,0,0,0.2)" : "rgba(255,255,255,0.22)";
  ctx.lineWidth = 1.5;
  ctx.setLineDash([4, 4]);
  ctx.beginPath();
  ctx.moveTo(midX, padT); ctx.lineTo(midX, h - padB);
  ctx.moveTo(padL, midY); ctx.lineTo(w - padR, midY);
  ctx.stroke();
  ctx.setLineDash([]);

  ctx.font = "600 12px -apple-system, system-ui, sans-serif";
  ctx.fillStyle = isLight ? "#334155" : "#cbd5e1";
  ctx.textAlign = "center"; ctx.textBaseline = "bottom";
  ctx.fillText("← Less Exposed · AI Exposure (0–10) · Highly Exposed →", padL + plotW / 2, h - 10);

  ctx.save();
  ctx.translate(18, padT + plotH / 2);
  ctx.rotate(-Math.PI / 2);
  ctx.textAlign = "center"; ctx.textBaseline = "top";
  ctx.fillText("Median Annual Pay (€)", 0, 0);
  ctx.restore();

  // 3. Draw Nodes
  const sorted = [...scatterNodes].sort((a, b) => (b.jobs || 0) - (a.jobs || 0));
  for (const n of sorted) {
    if (n === hovered) continue;
    drawScatterBubble(n, false, isLight);
  }
  if (hovered && scatterNodes.includes(hovered)) {
    drawScatterBubble(hovered, true, isLight);
  }
}

function drawScatterBubble(n, isHovered, isLight) {
  const isMatch = isItemMatching(n);
  const baseAlpha = isHovered ? 0.95 : 0.65;
  const alpha = isMatch ? baseAlpha : baseAlpha * 0.12;

  ctx.beginPath();
  ctx.arc(n.x, n.y, isHovered ? n.r + 3 : n.r, 0, Math.PI * 2);
  ctx.fillStyle = tileColorCSS(n, alpha);
  ctx.fill();

  ctx.strokeStyle = isHovered ? (isLight ? "#000" : "#fff") : (isLight ? "rgba(0,0,0,0.2)" : "rgba(255,255,255,0.25)");
  ctx.lineWidth = isHovered ? 2.5 : 1;
  ctx.stroke();

  if (isHovered || (n.r > 16 && isMatch)) {
    ctx.font = `600 ${isHovered ? 12 : 10}px -apple-system, system-ui, sans-serif`;
    ctx.fillStyle = isLight ? "#0f172a" : "#ffffff";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    
    ctx.save();
    ctx.shadowColor = isLight ? "rgba(255,255,255,0.8)" : "rgba(0,0,0,0.8)";
    ctx.shadowBlur = 4;
    const title = _t_job(n.title);
    const truncTitle = title.length > 20 && !isHovered ? title.slice(0, 18) + "…" : title;
    ctx.fillText(truncTitle, n.x, n.y - (isHovered ? n.r + 10 : 0));
    ctx.restore();
  }
}

// ── Hit Testing ───────────────────────────────────────────────────────
function hitTest(mx, my) {
  const rect = canvas.getBoundingClientRect();
  const cx = mx - rect.left, cy = my - rect.top;

  if (currentView === "treemap") {
    for (let i = rects.length - 1; i >= 0; i--) {
      const r = rects[i];
      if (cx >= r.rx && cx < r.rx + r.rw && cy >= r.ry && cy < r.ry + r.rh) return r;
    }
  } else {
    for (let i = scatterNodes.length - 1; i >= 0; i--) {
      const n = scatterNodes[i];
      const dist = Math.hypot(cx - n.x, cy - n.y);
      if (dist <= n.r + 3) return n;
    }
  }
  return null;
}

// ── Formatters ────────────────────────────────────────────────────────
function formatNumber(n) {
  if (n == null) return "—";
  if (n >= 1e6) return (n / 1e6).toFixed(1) + "M";
  if (n >= 1e3) return Math.round(n / 1e3) + "K";
  return n.toLocaleString();
}
function formatPay(n) { return n == null ? "—" : "€" + n.toLocaleString(); }

// ── Tooltip ───────────────────────────────────────────────────────────
function tooltipHighlight(d) {
  if (colorMode === "exposure") {
    const v = d.exposure;
    if (v == null) return "";
    const color = exposureColor(v, 1);
    return `<span style="color:${color};font-weight:600;">${_t("tt_exposure")}: ${v}/10</span>` +
      `<div style="margin-top:3px;height:4px;background:rgba(255,255,255,0.08);border-radius:2px;">` +
      `<div style="height:100%;width:${v * 10}%;background:${color};border-radius:2px;"></div></div>`;
  } else if (colorMode === "outlook") {
    const v = d.outlook;
    if (v == null) return "";
    const color = outlookColor(v, 1);
    return `<span style="color:${color};font-weight:600;">${_t("tt_outlook")}: ${v > 0 ? '+' : ''}${v}%</span>` +
      (d.outlook_desc ? ` <span style="color:var(--fg2);">(${d.outlook_desc})</span>` : '') +
      `<div style="margin-top:3px;height:4px;background:rgba(255,255,255,0.08);border-radius:2px;">` +
      `<div style="height:100%;width:${Math.min(100, Math.max(0, (v + 10) / 30 * 100))}%;background:${color};border-radius:2px;"></div></div>`;
  } else if (colorMode === "pay") {
    const v = d.pay;
    if (v == null) return "";
    const color = payColor(v, 1);
    return `<span style="color:${color};font-weight:600;">${_t("tt_median_pay")}: ${formatPay(v)}</span>` +
      `<div style="margin-top:3px;height:4px;background:rgba(255,255,255,0.08);border-radius:2px;">` +
      `<div style="height:100%;width:${Math.min(100, v / payMax * 100)}%;background:${color};border-radius:2px;"></div></div>`;
  } else if (colorMode === "education") {
    const edu = d.education || "";
    const idx = EDU_LEVELS.indexOf(edu);
    const color = idx >= 0 ? eduColor(idx, 1) : "var(--fg)";
    return `<span style="color:${color};font-weight:600;">${_t("tt_education")}: ${edu || '—'}</span>`;
  }
  return "";
}

function showTooltip(d, mx, my) {
  const tt = document.getElementById("tooltip");
  tt.querySelector(".tt-title").textContent = _t_job(d.title);
  tt.querySelector(".tt-exposure").innerHTML = tooltipHighlight(d);
  tt.querySelector(".tt-stats").innerHTML = `
    <span class="label">${_t("tt_median_pay")}</span><span class="value">${formatPay(d.pay)}</span>
    <span class="label">${_t("tt_jobs")}</span><span class="value">${formatNumber(d.jobs)}</span>
    <span class="label">${_t("tt_outlook")}</span><span class="value">${d.outlook != null ? d.outlook + '%' : '—'} ${d.outlook_desc ? '(' + d.outlook_desc + ')' : ''}</span>
    <span class="label">${_t("tt_education")}</span><span class="value">${d.education || '—'}</span>`;
  tt.querySelector(".tt-rationale").textContent = colorMode === "exposure" ? (d.exposure_rationale || "") : "";
  
  let tx = mx + 16, ty = my - 16;
  if (tx + 340 > window.innerWidth) tx = mx - 356;
  if (ty < 10) ty = my + 16;
  if (ty + 200 > window.innerHeight) ty = my - 200;
  tt.style.left = tx + "px"; tt.style.top = ty + "px";
  tt.classList.add("visible");
}
function hideTooltip() { document.getElementById("tooltip").classList.remove("visible"); }

// ── ESCO Detail Drawer ────────────────────────────────────────────────
function openJobDrawer(job) {
  selectedJob = job;
  if (!job) return;

  const totalJobsInRegion = data.reduce((s, d) => s + (d.jobs || 0), 0);
  const share = totalJobsInRegion > 0 ? ((job.jobs || 0) / totalJobsInRegion * 100).toFixed(2) + "%" : "—";

  document.getElementById("drawerTitle").textContent = _t_job(job.title);
  document.getElementById("drawerIsco").textContent = job.code ? "ISCO " + job.code : "ESCO";
  document.getElementById("drawerCategory").textContent = sectorLabel(job.category);

  // Score
  const exp = job.exposure != null ? job.exposure : "—";
  document.getElementById("drawerScoreVal").textContent = exp + "/10";
  document.getElementById("drawerScoreVal").style.color = exposureColor(job.exposure, 1);
  const meterFill = document.getElementById("drawerScoreMeter");
  meterFill.style.width = (job.exposure * 10) + "%";
  meterFill.style.background = exposureColor(job.exposure, 1);
  document.getElementById("drawerRationale").textContent = job.exposure_rationale || "No specific AI rationale available.";

  // Stats Grid
  document.getElementById("drawerPayVal").textContent = formatPay(job.pay);
  document.getElementById("drawerJobsVal").textContent = formatNumber(job.jobs);
  document.getElementById("drawerJobsShare").textContent = `${share} ${_t("workforce_share")}`;
  document.getElementById("drawerOutlookVal").textContent = (job.outlook != null ? (job.outlook > 0 ? "+" : "") + job.outlook + "%" : "—");
  document.getElementById("drawerOutlookVal").style.color = outlookColor(job.outlook, 1);
  document.getElementById("drawerOutlookDesc").textContent = job.outlook_desc || "Projected Shift";
  document.getElementById("drawerEduVal").textContent = job.education || "—";

  // Benchmark vs EU
  const euItem = euDataMap[job.code] || euDataMap[job.slug];
  const euPay = euItem ? euItem.pay : job.pay;
  const regionPay = job.pay || 0;
  const maxBenchmarkPay = Math.max(regionPay, euPay, 10000);

  document.getElementById("drawerRegionLabel").textContent = currentRegion.toUpperCase();
  document.getElementById("drawerRegionPayText").textContent = formatPay(regionPay);
  document.getElementById("drawerEuPayText").textContent = formatPay(euPay);

  document.getElementById("drawerRegionBar").style.width = Math.min(100, Math.round(regionPay / maxBenchmarkPay * 100)) + "%";
  document.getElementById("drawerEuBar").style.width = Math.min(100, Math.round(euPay / maxBenchmarkPay * 100)) + "%";

  const diffEl = document.getElementById("drawerBenchmarkDiff");
  if (euPay && regionPay && currentRegion !== "eu") {
    const diffPct = Math.round((regionPay - euPay) / euPay * 100);
    diffEl.textContent = `${diffPct >= 0 ? "+" : ""}${diffPct}% vs EU Avg`;
    diffEl.style.color = diffPct >= 0 ? "#22c55e" : "#ef4444";
  } else {
    diffEl.textContent = "EU Aggregate Baseline";
    diffEl.style.color = "var(--fg2)";
  }

  // Links
  document.getElementById("drawerEscoLink").href = job.url || `https://ec.europa.eu/esco/portal/occupation`;

  // WEF 2032 Banner
  const wefTag = getWefTag(job.code);
  const wefBanner = document.getElementById("drawerWefBanner");
  if (wefTag) {
    wefBanner.className = "drawer-wef-banner visible " + wefTag;
    const badgeKey = wefTag === "lost" ? "wef_badge_lost" : wefTag === "growth" ? "wef_badge_growth" : "wef_badge_volume";
    document.getElementById("drawerWefText").textContent = _t(badgeKey);
    const activeLang = document.getElementById("languageSelect").value || "en";
    document.getElementById("drawerWefLink").href = `report-2032.html?region=${encodeURIComponent(currentRegion)}&lang=${encodeURIComponent(activeLang)}`;
  } else {
    wefBanner.className = "drawer-wef-banner";
  }

  // Open Drawer UI
  document.getElementById("drawer-overlay").classList.add("open");
  document.getElementById("drawer-panel").classList.add("open");

  // Sync URL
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

document.getElementById("drawerShareBtn").addEventListener("click", () => {
  if (!selectedJob) return;
  const url = new URL(window.location.href);
  url.searchParams.set("job", selectedJob.code || selectedJob.slug);
  url.searchParams.set("region", currentRegion);
  url.searchParams.set("view", currentView);
  
  navigator.clipboard.writeText(url.toString()).then(() => {
    showToast(_t("link_copied") || "Copied to clipboard!");
  }).catch(() => {
    prompt("Copy link:", url.toString());
  });
});

function showToast(msg) {
  const toast = document.getElementById("toast-msg");
  toast.textContent = msg;
  toast.classList.add("show");
  setTimeout(() => toast.classList.remove("show"), 2500);
}

// ── Live Rankings Updates ─────────────────────────────────────────────
function updateRankings() {
  const matchingData = data.filter(isItemMatching);
  
  // Top 5 Exposed
  const exposedSorted = [...matchingData]
    .filter(d => d.exposure != null)
    .sort((a, b) => b.exposure - a.exposure || (b.jobs || 0) - (a.jobs || 0))
    .slice(0, 5);

  const topExposedList = document.getElementById("topExposedList");
  topExposedList.innerHTML = exposedSorted.map(d => {
    const badgeColor = exposureColor(d.exposure, 1);
    return `<div class="ranking-item" data-code="${d.code || d.slug}">
      <div class="ranking-item-left">
        <span class="ranking-badge" style="background:${badgeColor};color:#000;">${d.exposure}/10</span>
        <span>${_t_job(d.title)}</span>
      </div>
      <span class="ranking-pay">${formatPay(d.pay)}</span>
    </div>`;
  }).join("") || `<div style="font-size:12px;color:var(--fg2);padding:4px;">No occupations match filters</div>`;

  // Top 5 Resilient
  const resilientSorted = [...matchingData]
    .filter(d => d.exposure != null)
    .sort((a, b) => a.exposure - b.exposure || (b.jobs || 0) - (a.jobs || 0))
    .slice(0, 5);

  const topResilientList = document.getElementById("topResilientList");
  topResilientList.innerHTML = resilientSorted.map(d => {
    const badgeColor = exposureColor(d.exposure, 1);
    return `<div class="ranking-item" data-code="${d.code || d.slug}">
      <div class="ranking-item-left">
        <span class="ranking-badge" style="background:${badgeColor};color:#000;">${d.exposure}/10</span>
        <span>${_t_job(d.title)}</span>
      </div>
      <span class="ranking-pay">${formatPay(d.pay)}</span>
    </div>`;
  }).join("") || `<div style="font-size:12px;color:var(--fg2);padding:4px;">No occupations match filters</div>`;

  document.querySelectorAll(".ranking-item").forEach(item => {
    item.addEventListener("click", () => {
      const code = item.getAttribute("data-code");
      const found = data.find(d => (d.code && d.code.toString() === code) || d.slug === code);
      if (found) openJobDrawer(found);
    });
  });
}

// ── Shared Stat Calculation ───────────────────────────────────────────
const PAY_BANDS = [
  { label: "<€35K", min: 0, max: 35000 },
  { label: "€35–50K", min: 35000, max: 50000 },
  { label: "€50–75K", min: 50000, max: 75000 },
  { label: "€75–100K", min: 75000, max: 100000 },
  { label: "€100K+", min: 100000, max: Infinity },
];

const EDU_GROUPS = [
  { label: "No degree/HS", match: ["No formal educational credential", "High school diploma or equivalent"] },
  { label: "Postsec/Assoc", match: ["Postsecondary nondegree award", "Some college, no degree", "Associate's degree"] },
  { label: "Bachelor's", match: ["Bachelor's degree"] },
  { label: "Master's", match: ["Master's degree"] },
  { label: "Doctoral/Prof", match: ["Doctoral or professional degree"] },
];

const OUTLOOK_TIERS = [
  { label: "Declining (<0%)", min: -Infinity, max: -1 },
  { label: "Slow (0–3%)", min: 0, max: 3 },
  { label: "Average (4–7%)", min: 4, max: 7 },
  { label: "Fast (8–14%)", min: 8, max: 14 },
  { label: "Much faster (15%+)", min: 15, max: Infinity },
];

function weightedAvgByGroups(groups, filterFn, metricFn) {
  return groups.map(g => {
    let wS = 0, wC = 0;
    for (const d of data) {
      if (!isItemMatching(d)) continue;
      const v = metricFn(d);
      if (v != null && d.jobs && filterFn(d, g)) { wS += v * d.jobs; wC += d.jobs; }
    }
    return { ...g, avg: wC > 0 ? wS / wC : 0, jobs: wC };
  });
}

function renderTiers(tiers, totalJobs) {
  return tiers.map(t => `<div class="tier-row">
    <div class="tier-color" style="background:${t.color}"></div>
    <span class="tier-name">${t.label}</span>
    <span class="tier-jobs">${formatNumber(t.jobs)}</span>
    <span class="tier-pct">${totalJobs > 0 ? (t.jobs / totalJobs * 100).toFixed(0) : 0}%</span>
  </div>`).join("");
}

function renderHbars(items) {
  return items.map(it => `<div class="hbar-row">
    <span class="hbar-label">${it.label}</span>
    <div class="hbar-track"><div class="hbar-fill" style="width:${it.pct}%;background:${it.color}"></div></div>
    <span class="hbar-val">${it.val}</span>
  </div>`).join("");
}

function updateStats() {
  const filtered = data.filter(isItemMatching);
  const totalJobs = filtered.reduce((s, d) => s + (d.jobs || 0), 0);
  document.getElementById("statTotalJobs").textContent = (totalJobs / 1e6).toFixed(1) + "M";

  if (colorMode === "outlook") updateOutlookStats(filtered, totalJobs);
  else if (colorMode === "pay") updatePayStats(filtered, totalJobs);
  else if (colorMode === "education") updateEducationStats(filtered, totalJobs);
  else updateExposureStats(filtered, totalJobs);

  updateRankings();
}

function updateOutlookStats(filtered, totalJobs) {
  let wS = 0, wC = 0;
  for (const d of filtered) { if (d.outlook != null && d.jobs) { wS += d.outlook * d.jobs; wC += d.jobs; } }
  const avg = wC > 0 ? wS / wC : 0;
  document.getElementById("block2").innerHTML = `<h3>${_t("avg_outlook")}</h3>
    <div class="stat-big"><span style="color:${outlookColor(avg, 1)}">${avg > 0 ? "+" : ""}${avg.toFixed(1)}%</span></div>
    <div class="stat-label">${_t("job_weighted")}</div>`;

  const buckets = [
    { lo: -Infinity, hi: -1, mid: -5 }, { lo: 0, hi: 2, mid: 1 }, { lo: 3, hi: 5, mid: 4 },
    { lo: 6, hi: 8, mid: 7 }, { lo: 9, hi: 14, mid: 11 }, { lo: 15, hi: Infinity, mid: 20 },
  ];
  const histJobs = buckets.map(() => 0);
  for (const d of filtered) { if (d.outlook != null && d.jobs) { const i = buckets.findIndex(b => d.outlook >= b.lo && d.outlook <= b.hi); if (i >= 0) histJobs[i] += d.jobs; } }
  const maxH = Math.max(...histJobs);
  document.getElementById("block3").innerHTML = `<h3>${_t("jobs_by_outlook")}</h3>
    <div class="histogram">${histJobs.map((c, i) => `<div class="bar" style="height:${Math.max(2, maxH > 0 ? c / maxH * 100 : 0)}%;background:${outlookColor(buckets[i].mid, 0.7)}"></div>`).join("")}</div>
    <div class="hist-labels"><span>&lt;0%</span><span>5%</span><span>15%+</span></div>`;

  const tiers = OUTLOOK_TIERS.map(t => {
    let jobs = 0;
    for (const d of filtered) { if (d.outlook != null && d.jobs && d.outlook >= t.min && d.outlook <= t.max) jobs += d.jobs; }
    return { ...t, jobs, color: outlookColor((t.min === -Infinity ? -8 : t.max === Infinity ? 20 : (t.min + t.max) / 2), 1) };
  });
  document.getElementById("block4").innerHTML = `<h3>${_t("outlook_tiers")}</h3><div class="tier-bar">${renderTiers(tiers, totalJobs)}</div>`;

  const byPay = weightedAvgByGroups(PAY_BANDS, (d, g) => d.pay != null && d.pay >= g.min && d.pay < g.max, d => d.outlook);
  document.getElementById("block5").innerHTML = `<h3>${_t("outlook_by_pay")}</h3><div class="hbar-chart">${renderHbars(byPay.map(g => ({
    label: g.label, val: (g.avg > 0 ? "+" : "") + g.avg.toFixed(1) + "%",
    pct: Math.max(0, Math.min(100, (g.avg + 10) / 30 * 100)), color: outlookColor(g.avg, 0.8)
  })))}</div>`;

  const byEdu = weightedAvgByGroups(EDU_GROUPS, (d, g) => g.match.includes(d.education), d => d.outlook);
  document.getElementById("block6").innerHTML = `<h3>${_t("outlook_by_education")}</h3><div class="hbar-chart">${renderHbars(byEdu.map(g => ({
    label: g.label, val: (g.avg > 0 ? "+" : "") + g.avg.toFixed(1) + "%",
    pct: Math.max(0, Math.min(100, (g.avg + 10) / 30 * 100)), color: outlookColor(g.avg, 0.8)
  })))}</div>`;

  let declining = 0;
  for (const d of filtered) { if (d.outlook != null && d.outlook < 0 && d.jobs) declining += d.jobs; }
  document.getElementById("block7").innerHTML = `<h3>${_t("declining_jobs")}</h3>
    <div class="stat-big" style="color:${outlookColor(-5, 1)}">${(declining / 1e6).toFixed(1)}M</div>
    <div class="stat-label">${_t("negative_outlook")}</div>`;

  let growing = 0;
  for (const d of filtered) { if (d.outlook != null && d.outlook > 0 && d.jobs) growing += d.jobs; }
  document.getElementById("block8").innerHTML = `<h3>${_t("growing_jobs")}</h3>
    <div class="stat-big" style="color:${outlookColor(10, 1)}">${(growing / 1e6).toFixed(1)}M</div>
    <div class="stat-label">${_t("positive_outlook")}</div>`;
}

function updatePayStats(filtered, totalJobs) {
  let wS = 0, wC = 0;
  for (const d of filtered) { if (d.pay != null && d.jobs) { wS += d.pay * d.jobs; wC += d.jobs; } }
  const avg = wC > 0 ? wS / wC : 0;
  document.getElementById("block2").innerHTML = `<h3>${_t("avg_pay")}</h3>
    <div class="stat-big"><span style="color:${payColor(avg, 1)}">&euro;${Math.round(avg / 1000)}K</span></div>
    <div class="stat-label">${_t("job_weighted")}</div>`;

  const NUM_BUCKETS = 10;
  const histStart = Math.floor(payMin / 10000) * 10000;
  const histEnd = Math.ceil(payMax / 10000) * 10000;
  const step = Math.max(5000, Math.round((histEnd - histStart) / NUM_BUCKETS / 1000) * 1000);
  const buckets = [];
  for (let i = 0; i < NUM_BUCKETS; i++) {
    const lo = histStart + i * step;
    const hi = (i === NUM_BUCKETS - 1) ? Infinity : histStart + (i + 1) * step;
    buckets.push({ lo, hi, mid: lo + step / 2 });
  }
  const histJobs = buckets.map(() => 0);
  for (const d of filtered) { if (d.pay != null && d.jobs) { const i = buckets.findIndex(b => d.pay >= b.lo && d.pay < b.hi); if (i >= 0) histJobs[i] += d.jobs; } }
  const maxH = Math.max(...histJobs);
  const fmtK = v => v >= 1000 ? "€" + Math.round(v / 1000) + "K" : "€" + v;
  const midIdx = Math.floor(NUM_BUCKETS / 2);
  document.getElementById("block3").innerHTML = `<h3>${_t("jobs_by_pay")}</h3>
    <div class="histogram">${histJobs.map((c, i) => `<div class="bar" style="height:${Math.max(2, maxH > 0 ? c / maxH * 100 : 0)}%;background:${payColor(buckets[i].mid, 0.7)}"></div>`).join("")}</div>
    <div class="hist-labels"><span>${fmtK(buckets[0].lo)}</span><span>${fmtK(buckets[midIdx].lo)}</span><span>${fmtK(buckets[NUM_BUCKETS-1].lo)}+</span></div>`;

  const tiers = PAY_BANDS.map(t => {
    let jobs = 0;
    for (const d of filtered) { if (d.pay != null && d.jobs && d.pay >= t.min && d.pay < t.max) jobs += d.jobs; }
    return { ...t, label: t.label, jobs, color: payColor(t.max === Infinity ? 130000 : (t.min + t.max) / 2, 1) };
  });
  document.getElementById("block4").innerHTML = `<h3>${_t("pay_tiers")}</h3><div class="tier-bar">${renderTiers(tiers, totalJobs)}</div>`;

  const byEdu = weightedAvgByGroups(EDU_GROUPS, (d, g) => g.match.includes(d.education), d => d.pay);
  document.getElementById("block5").innerHTML = `<h3>${_t("pay_by_education")}</h3><div class="hbar-chart">${renderHbars(byEdu.map(g => ({
    label: g.label, val: "\u20ac" + Math.round(g.avg / 1000) + "K",
    pct: Math.max(0, Math.min(100, (Math.log(Math.max(payMin, g.avg)) - Math.log(Math.max(1, payMin))) / (Math.log(Math.max(2, payMax)) - Math.log(Math.max(1, payMin))) * 100)),
    color: payColor(g.avg, 0.8)
  })))}</div>`;

  const byOl = weightedAvgByGroups(OUTLOOK_TIERS, (d, g) => d.outlook != null && d.outlook >= g.min && d.outlook <= g.max, d => d.pay);
  document.getElementById("block6").innerHTML = `<h3>${_t("pay_by_outlook")}</h3><div class="hbar-chart">${renderHbars(byOl.map(g => ({
    label: g.label.replace(/ \(.*/, ""), val: "\u20ac" + Math.round(g.avg / 1000) + "K",
    pct: Math.max(0, Math.min(100, (Math.log(Math.max(payMin, g.avg)) - Math.log(Math.max(1, payMin))) / (Math.log(Math.max(2, payMax)) - Math.log(Math.max(1, payMin))) * 100)),
    color: payColor(g.avg, 0.8)
  })))}</div>`;

  let totalWages = 0;
  for (const d of filtered) { if (d.pay != null && d.jobs) totalWages += d.pay * d.jobs; }
  document.getElementById("block7").innerHTML = `<h3>${_t("total_wages")}</h3>
    <div class="stat-big">&euro;${(totalWages / 1e12).toFixed(1)}T</div>
    <div class="stat-label">${_t("annual")}</div>`;
  document.getElementById("block8").innerHTML = "";
}

function updateEducationStats(filtered, totalJobs) {
  let bsJobs = 0;
  for (const d of filtered) {
    if (d.jobs && ["Bachelor's degree", "Master's degree", "Doctoral or professional degree"].includes(d.education)) bsJobs += d.jobs;
  }
  document.getElementById("block2").innerHTML = `<h3>${_t("bachelors_plus")}</h3>
    <div class="stat-big"><span style="color:${eduColor(5, 1)}">${(bsJobs / totalJobs * 100).toFixed(0)}%</span></div>
    <div class="stat-label">${_t("of_all_jobs")}</div>`;

  const groups = EDU_GROUPS.map((g, i) => {
    let jobs = 0;
    for (const d of filtered) { if (d.jobs && g.match.includes(d.education)) jobs += d.jobs; }
    return { ...g, jobs, idx: i };
  });
  const maxH = Math.max(...groups.map(g => g.jobs));
  document.getElementById("block3").innerHTML = `<h3>${_t("jobs_by_education")}</h3>
    <div class="histogram">${groups.map(g => `<div class="bar" style="height:${Math.max(2, maxH > 0 ? g.jobs / maxH * 100 : 0)}%;background:${eduColor(g.idx * 2, 0.7)}"></div>`).join("")}</div>
    <div class="hist-labels"><span>HS</span><span>BS</span><span>PhD</span></div>`;

  const tiers = groups.map((g, i) => ({ label: g.label, jobs: g.jobs, color: eduColor(i * 2, 1) }));
  document.getElementById("block4").innerHTML = `<h3>${_t("education_tiers")}</h3><div class="tier-bar">${renderTiers(tiers, totalJobs)}</div>`;

  const payByEdu = weightedAvgByGroups(EDU_GROUPS, (d, g) => g.match.includes(d.education), d => d.pay);
  document.getElementById("block5").innerHTML = `<h3>${_t("avg_pay_by_edu")}</h3><div class="hbar-chart">${renderHbars(payByEdu.map(g => ({
    label: g.label, val: "\u20ac" + Math.round(g.avg / 1000) + "K",
    pct: Math.max(0, Math.min(100, (Math.log(Math.max(payMin, g.avg)) - Math.log(Math.max(1, payMin))) / (Math.log(Math.max(2, payMax)) - Math.log(Math.max(1, payMin))) * 100)),
    color: payColor(g.avg, 0.8)
  })))}</div>`;

  const olByEdu = weightedAvgByGroups(EDU_GROUPS, (d, g) => g.match.includes(d.education), d => d.outlook);
  document.getElementById("block6").innerHTML = `<h3>${_t("avg_outlook_by_edu")}</h3><div class="hbar-chart">${renderHbars(olByEdu.map(g => ({
    label: g.label, val: (g.avg > 0 ? "+" : "") + g.avg.toFixed(1) + "%",
    pct: Math.max(0, Math.min(100, (g.avg + 10) / 30 * 100)), color: outlookColor(g.avg, 0.8)
  })))}</div>`;

  let noDeg = 0;
  for (const d of filtered) {
    if (d.jobs && ["No formal educational credential", "High school diploma or equivalent"].includes(d.education)) noDeg += d.jobs;
  }
  document.getElementById("block7").innerHTML = `<h3>${_t("no_degree_hs")}</h3>
    <div class="stat-big">${(noDeg / 1e6).toFixed(1)}M</div>
    <div class="stat-label">${_t("no_degree_req")}</div>`;
  document.getElementById("block8").innerHTML = "";
}

function updateExposureStats(filtered, totalJobs) {
  let wS = 0, wC = 0;
  for (const d of filtered) { if (d.exposure != null && d.jobs) { wS += d.exposure * d.jobs; wC += d.jobs; } }
  const avg = wC > 0 ? wS / wC : 0;
  document.getElementById("block2").innerHTML = `<h3>${_t("avg_exposure")}</h3>
    <div class="stat-big"><span style="color:${exposureColor(avg, 1)}">${avg.toFixed(1)}</span></div>
    <div class="stat-label">${_t("0_10")}</div>`;

  const histogram = new Array(11).fill(0);
  for (const d of filtered) { if (d.exposure != null && d.jobs) histogram[d.exposure] += d.jobs; }
  const maxH = Math.max(...histogram);
  document.getElementById("block3").innerHTML = `<h3>${_t("jobs_by_exposure")}</h3>
    <div class="histogram">${histogram.map((c, i) => `<div class="bar" style="height:${Math.max(2, maxH > 0 ? c / maxH * 100 : 0)}%;background:${exposureColor(i, 0.7)}"></div>`).join("")}</div>
    <div class="hist-labels"><span>0</span><span>5</span><span>10</span></div>`;

  const tierDefs = [
    { label: "Minimal (0\u20131)", lo: 0, hi: 1, mid: 0.5 },
    { label: "Low (2\u20133)", lo: 2, hi: 3, mid: 2.5 },
    { label: "Moderate (4\u20135)", lo: 4, hi: 5, mid: 4.5 },
    { label: "High (6\u20137)", lo: 6, hi: 7, mid: 6.5 },
    { label: "Very high (8\u201310)", lo: 8, hi: 10, mid: 9 },
  ];
  const tiers = tierDefs.map(t => {
    let jobs = 0;
    for (const d of filtered) { if (d.exposure != null && d.jobs && d.exposure >= t.lo && d.exposure <= t.hi) jobs += d.jobs; }
    return { ...t, jobs, color: exposureColor(t.mid, 1) };
  });
  document.getElementById("block4").innerHTML = `<h3>${_t("exposure_tiers")}</h3><div class="tier-bar">${renderTiers(tiers, totalJobs)}</div>`;

  const byPay = weightedAvgByGroups(PAY_BANDS, (d, g) => d.pay != null && d.pay >= g.min && d.pay < g.max, d => d.exposure);
  document.getElementById("block5").innerHTML = `<h3>${_t("exposure_by_pay")}</h3><div class="hbar-chart">${renderHbars(byPay.map(g => ({
    label: g.label, val: g.avg.toFixed(1), pct: g.avg / 10 * 100, color: exposureColor(g.avg, 0.8)
  })))}</div>`;

  const byEdu = weightedAvgByGroups(EDU_GROUPS, (d, g) => g.match.includes(d.education), d => d.exposure);
  document.getElementById("block6").innerHTML = `<h3>${_t("exposure_by_edu")}</h3><div class="hbar-chart">${renderHbars(byEdu.map(g => ({
    label: g.label, val: g.avg.toFixed(1), pct: g.avg / 10 * 100, color: exposureColor(g.avg, 0.8)
  })))}</div>`;

  let wagesExposed = 0;
  for (const d of filtered) { if (d.exposure != null && d.exposure >= 7 && d.jobs && d.pay) wagesExposed += d.jobs * d.pay; }
  document.getElementById("block7").innerHTML = `<h3>${_t("wages_exposed")}</h3>
    <div class="stat-big" style="color:${exposureColor(8, 1)}">&euro;${(wagesExposed / 1e12).toFixed(1)}T</div>
    <div class="stat-label">${_t("in_jobs_7_plus")}</div>`;
  document.getElementById("block8").innerHTML = "";
}

// ── Events ─────────────────────────────────────────────────────────────
canvas.addEventListener("mousemove", (e) => {
  const hit = hitTest(e.clientX, e.clientY);
  if (hit !== hovered) { hovered = hit; draw(); }
  if (hovered) { showTooltip(hovered, e.clientX, e.clientY); canvas.style.cursor = "pointer"; }
  else { hideTooltip(); canvas.style.cursor = "default"; }
});

canvas.addEventListener("click", (e) => {
  const hit = hitTest(e.clientX, e.clientY);
  if (hit) openJobDrawer(hit);
});

canvas.addEventListener("mouseleave", () => { hovered = null; hideTooltip(); draw(); });
function resize() { dpr = window.devicePixelRatio || 1; layout(); draw(); }

// ── Legend Gradient ───────────────────────────────────────────────────
function getLegendConfig() {
  return {
    exposure:  { low: "Low", high: "High" },
    outlook:   { low: "Declining", high: "Growing" },
    pay:       { low: "\u20ac" + Math.round(payMin / 1000) + "K", high: "\u20ac" + Math.round(payMax / 1000) + "K" },
    education: { low: "No degree", high: "Doctoral" },
  };
}

function drawGradientLegend() {
  const c = document.getElementById("gradientLegend");
  const gctx = c.getContext("2d");
  for (let x = 0; x < 180; x++) {
    const t = x / 179;
    gctx.fillStyle = colorMode === "exposure" ? greenRedCSS(t, 1) : greenRedCSS(1 - t, 1);
    gctx.fillRect(x, 0, 1, 10);
  }
  const cfg = getLegendConfig()[colorMode];
  document.getElementById("legendLow").textContent = cfg.low;
  document.getElementById("legendHigh").textContent = cfg.high;
}

// ── Layer Toggle ──────────────────────────────────────────────────────
document.getElementById("colorToggle").addEventListener("click", (e) => {
  const btn = e.target.closest("button");
  if (!btn || !btn.dataset.mode) return;
  colorMode = btn.dataset.mode;
  document.querySelectorAll("#colorToggle button").forEach(b => b.classList.remove("active"));
  btn.classList.add("active");
  updateStats();
  drawGradientLegend();
  draw();
  updateUrlParams();
});

// ── View Switcher ─────────────────────────────────────────────────────
function setViewMode(mode) {
  currentView = mode;
  document.getElementById("btnViewTreemap").classList.toggle("active", mode === "treemap");
  document.getElementById("btnViewMatrix").classList.toggle("active", mode === "matrix");
  layout();
  draw();
  updateUrlParams();
}

document.getElementById("btnViewTreemap").addEventListener("click", () => setViewMode("treemap"));
document.getElementById("btnViewMatrix").addEventListener("click", () => setViewMode("matrix"));

// ── Faceted Filters Event Handlers ────────────────────────────────────
function populateFilterDropdowns() {
  const sectorSelect = document.getElementById("sectorFilter");
  const sectors = Object.keys(SECTOR_LABELS);
  sectorSelect.innerHTML = `<option value="all">${_t("filter_all_sectors") || "All Sectors"}</option>` +
    sectors.map(s => `<option value="${s}">${sectorLabel(s)}</option>`).join("");
  sectorSelect.value = selectedSector;

  const eduSelect = document.getElementById("eduFilter");
  eduSelect.innerHTML = `<option value="all">${_t("filter_all_edu") || "All Levels"}</option>` +
    EDU_LEVELS.map(e => `<option value="${e}">${e}</option>`).join("");
  eduSelect.value = selectedEducation;

  const wefSelect = document.getElementById("wefFilter");
  wefSelect.innerHTML = `
    <option value="all">${_t("filter_wef_all") || "All Occupations"}</option>
    <option value="any">${_t("filter_wef_any") || "All WEF 2032 Listed (30)"}</option>
    <option value="growth">${_t("filter_wef_growth") || "🚀 Fastest-Growing (%)"}</option>
    <option value="volume">${_t("filter_wef_volume") || "📈 Most Jobs Added (Vol.)"}</option>
    <option value="lost">${_t("filter_wef_lost") || "📉 Most Jobs Lost (Vol.)"}</option>
  `;
  wefSelect.value = selectedWef;
}

document.getElementById("wefFilter").addEventListener("change", (e) => {
  selectedWef = e.target.value;
  updateStats();
  draw();
  updateUrlParams();
});

document.getElementById("sectorFilter").addEventListener("change", (e) => {
  selectedSector = e.target.value;
  updateStats();
  draw();
});

document.getElementById("eduFilter").addEventListener("change", (e) => {
  selectedEducation = e.target.value;
  updateStats();
  draw();
});

const minExpSlider = document.getElementById("minExposureFilter");
const minExpValBadge = document.getElementById("minExposureVal");
minExpSlider.addEventListener("input", (e) => {
  minExposure = parseInt(e.target.value, 10);
  minExpValBadge.textContent = minExposure > 0 ? `≥ ${minExposure}` : "All";
  updateStats();
  draw();
});

document.getElementById("btnResetFilters").addEventListener("click", () => {
  selectedSector = "all";
  selectedEducation = "all";
  selectedWef = "all";
  minExposure = 0;
  searchTerm = "";
  document.getElementById("sectorFilter").value = "all";
  document.getElementById("eduFilter").value = "all";
  document.getElementById("wefFilter").value = "all";
  minExpSlider.value = 0;
  minExpValBadge.textContent = "All";
  document.getElementById("searchInput").value = "";
  updateStats();
  draw();
  updateUrlParams();
});

document.getElementById("searchInput").addEventListener("input", (e) => {
  searchTerm = e.target.value;
  updateStats();
  draw();
});

// ── Theme Switcher ────────────────────────────────────────────────────
function setTheme(theme) {
  document.documentElement.setAttribute("data-theme", theme);
  localStorage.setItem("eu_jobs_theme", theme);
  document.getElementById("themeIcon").textContent = theme === "light" ? "🌙" : "☀️";
  draw();
}

document.getElementById("themeToggleBtn").addEventListener("click", () => {
  const current = document.documentElement.getAttribute("data-theme") || "dark";
  const next = current === "dark" ? "light" : "dark";
  setTheme(next);
});

// ── High-Res PNG Export ───────────────────────────────────────────────
document.getElementById("exportPngBtn").addEventListener("click", () => {
  const isLight = document.documentElement.getAttribute("data-theme") === "light";
  const exportCanvas = document.createElement("canvas");
  const expDpr = 2;
  const w = canvas.width / dpr;
  const h = canvas.height / dpr;
  const headerH = 60;

  exportCanvas.width = w * expDpr;
  exportCanvas.height = (h + headerH) * expDpr;
  const ectx = exportCanvas.getContext("2d");
  ectx.scale(expDpr, expDpr);

  ectx.fillStyle = isLight ? "#ffffff" : "#0a0a0f";
  ectx.fillRect(0, 0, w, h + headerH);

  ectx.font = "700 18px -apple-system, system-ui, sans-serif";
  ectx.fillStyle = isLight ? "#0f172a" : "#ffffff";
  ectx.fillText("EU-jobs · European Job Market Visualizer", 20, 28);

  ectx.font = "500 12px -apple-system, system-ui, sans-serif";
  ectx.fillStyle = isLight ? "#64748b" : "#888894";
  const countryName = _t("region_" + currentRegion) || currentRegion.toUpperCase();
  const viewName = currentView === "treemap" ? "Treemap View" : "Scatter Matrix View";
  const layerName = colorMode.toUpperCase();
  ectx.fillText(`Region: ${countryName}  ·  View: ${viewName}  ·  Layer: ${layerName}  ·  https://eu-jobs.alexandrucruceanu.com`, 20, 48);

  ectx.drawImage(canvas, 0, headerH, w, h);

  const link = document.createElement("a");
  link.download = `eu-jobs-${currentRegion}-${currentView}-${colorMode}.png`;
  link.href = exportCanvas.toDataURL("image/png");
  link.click();
  showToast("PNG exported successfully!");
});

// ── AI Semantic Occupation Matcher ────────────────────────────────────
const COMMON_ALIASES = {
  "prompt engineer": "2512",
  "ai engineer": "2512",
  "ai researcher": "2120",
  "machine learning": "2512",
  "ml engineer": "2512",
  "data scientist": "2120",
  "data analyst": "2511",
  "data engineer": "2511",
  "frontend": "2513",
  "backend": "2512",
  "fullstack": "2512",
  "software engineer": "2512",
  "developer": "2512",
  "programador": "2514",
  "react": "2513",
  "python": "2514",
  "devops": "2529",
  "cloud engineer": "2529",
  "cybersecurity": "2529",
  "ciberseguridad": "2529",
  "scrum master": "1219",
  "product manager": "1219",
  "product owner": "1219",
  "growth hacker": "2431",
  "seo specialist": "2431",
  "community manager": "2431",
  "social media": "2431",
  "content creator": "2642",
  "creador de contenido": "2642",
  "influencer": "2642",
  "youtuber": "2642",
  "streamer": "2642",
  "ux designer": "2166",
  "ui designer": "2166",
  "product designer": "2166",
  "graphic designer": "2166",
  "disenador": "2166",
  "barista": "5132",
  "bartender": "5132",
  "camarero": "5131",
  "waiter": "5131",
  "cocinero": "5120",
  "chef": "5120",
  "uber": "8322",
  "cab driver": "8322",
  "taxi": "8322",
  "delivery": "9331",
  "repartidor": "9331",
  "rider": "9331",
  "recruiter": "2423",
  "talent acquisition": "2423",
  "hr": "2423",
  "recursos humanos": "2423",
  "copywriter": "2641",
  "redactor": "2641",
  "translator": "2643",
  "traductor": "2643",
  "lawyer": "2611",
  "abogado": "2611",
  "attorney": "2611",
  "paralegal": "3411",
  "nurse": "2221",
  "enfermero": "2221",
  "doctor": "2211",
  "medico": "2211",
  "physician": "2211",
  "dentist": "2261",
  "dentista": "2261",
  "electrician": "7411",
  "electricista": "7411",
  "plumber": "7126",
  "fontanero": "7126",
  "mechanic": "7231",
  "mecanico": "7231",
  "carpenter": "7115",
  "carpintero": "7115",
  "accountant": "2411",
  "contable": "2411",
  "auditor": "2411",
  "bookkeeper": "4311",
  "cashier": "5230",
  "cajero": "5230",
  "receptionist": "4226",
  "recepcionista": "4226",
  "crypto": "2412",
  "trader": "3311",
  "broker": "3311"
};

function scoreSemanticMatch(query, item) {
  const q = query.toLowerCase().trim();
  const title = _t_job(item.title).toLowerCase();
  const rawTitle = (item.title || "").toLowerCase();
  const slug = (item.slug || "").toLowerCase();
  const code = (item.code || "").toString();
  const rationale = (item.exposure_rationale || "").toLowerCase();
  const cat = (item.category || "").toLowerCase();

  // 1. Alias dictionary check
  for (const [alias, targetCode] of Object.entries(COMMON_ALIASES)) {
    if ((q.includes(alias) || alias.includes(q)) && code === targetCode) {
      return 0.98;
    }
  }

  // 2. Direct exact or substring match
  if (title === q || rawTitle === q) return 0.99;
  if (title.includes(q) || rawTitle.includes(q)) return 0.93;
  if (q.includes(title) || q.includes(rawTitle)) return 0.90;

  // 3. Token-level overlap
  const qTokens = q.split(/[\s,_\-\/]+/).filter(t => t.length > 2);
  const targetTokens = (title + " " + rawTitle + " " + slug + " " + cat).split(/[\s,_\-\/]+/).filter(t => t.length > 2);
  
  let matchCount = 0;
  for (const qt of qTokens) {
    if (targetTokens.some(tt => tt.includes(qt) || qt.includes(tt))) {
      matchCount++;
    }
  }

  const tokenScore = qTokens.length > 0 ? (matchCount / qTokens.length) * 0.85 : 0;

  // 4. Rationale keyword relevance
  let rationaleBonus = 0;
  for (const qt of qTokens) {
    if (rationale.includes(qt)) rationaleBonus += 0.05;
  }

  return Math.min(0.95, tokenScore + rationaleBonus);
}

function findTopSemanticMatches(userInput) {
  const scored = data.map(item => ({
    item,
    score: scoreSemanticMatch(userInput, item)
  })).sort((a, b) => b.score - a.score);

  return scored.slice(0, 4).map((s, idx) => ({
    ...s.item,
    confidence: Math.round(Math.max(55, Math.min(98 - idx * 6, (s.score > 0 ? s.score * 100 : 70 - idx * 8))))
  }));
}

// ── Personal Quiz & Career Card Logic ─────────────────────────────────
const quizOverlay = document.getElementById("quiz-modal-overlay");
const quizJobInput = document.getElementById("quizJobInput");
const quizAutocompleteList = document.getElementById("quizAutocompleteList");
const quizCountrySelect = document.getElementById("quizCountrySelect");
const quizSalaryInput = document.getElementById("quizSalaryInput");
const quizResultContainer = document.getElementById("quizResultContainer");
const quizCardCanvas = document.getElementById("quizCardCanvas");
const aiMatchContainer = document.getElementById("aiMatchContainer");
const aiMatchGrid = document.getElementById("aiMatchGrid");

function openQuizModal(initialJob = null) {
  quizOverlay.classList.add("open");
  quizCountrySelect.value = currentRegion;
  if (initialJob) {
    selectQuizJob(initialJob, false);
  } else if (selectedJob) {
    selectQuizJob(selectedJob, false);
  }
}

function closeQuizModal() {
  quizOverlay.classList.remove("open");
  quizAutocompleteList.style.display = "none";
}

document.getElementById("btnOpenQuiz").addEventListener("click", () => openQuizModal());
document.getElementById("btnCloseQuiz").addEventListener("click", closeQuizModal);
quizOverlay.addEventListener("click", (e) => {
  if (e.target === quizOverlay) closeQuizModal();
});

quizJobInput.addEventListener("input", (e) => {
  const query = e.target.value.toLowerCase().trim();
  quizUserCustomTitle = e.target.value.trim();
  if (!query) {
    quizAutocompleteList.style.display = "none";
    return;
  }
  const matches = data.filter(d => 
    _t_job(d.title).toLowerCase().includes(query) || 
    (d.code && d.code.toString().includes(query))
  ).slice(0, 8);

  if (matches.length === 0) {
    quizAutocompleteList.style.display = "none";
    return;
  }

  quizAutocompleteList.innerHTML = matches.map(m => `
    <div class="quiz-autocomplete-item" data-code="${m.code || m.slug}">
      <span>${_t_job(m.title)}</span>
      <span class="item-code">ISCO ${m.code || ""}</span>
    </div>
  `).join("");
  quizAutocompleteList.style.display = "block";

  quizAutocompleteList.querySelectorAll(".quiz-autocomplete-item").forEach(item => {
    item.addEventListener("click", () => {
      const code = item.getAttribute("data-code");
      const job = data.find(d => (d.code && d.code.toString() === code) || d.slug === code);
      if (job) selectQuizJob(job, false);
    });
  });
});

function selectQuizJob(job, fromAiSuggestion = true) {
  quizSelectedJob = job;
  if (!fromAiSuggestion || !quizUserCustomTitle) {
    quizJobInput.value = _t_job(job.title);
  }
  quizAutocompleteList.style.display = "none";
  if (!quizSalaryInput.value) {
    quizSalaryInput.value = job.pay ? Math.round(job.pay) : "";
  }
  generateQuizCard();
}

document.getElementById("btnGenerateQuizCard").addEventListener("click", () => {
  const userInput = quizJobInput.value.trim();
  if (!userInput) {
    showToast("Please enter your job title!");
    quizJobInput.focus();
    return;
  }
  quizUserCustomTitle = userInput;

  // Check if exact match exists in data
  const exact = data.find(d => 
    _t_job(d.title).toLowerCase() === userInput.toLowerCase() ||
    (d.title || "").toLowerCase() === userInput.toLowerCase() ||
    (d.code && d.code.toString() === userInput)
  );

  if (exact) {
    aiMatchContainer.style.display = "none";
    selectQuizJob(exact, false);
    return;
  }

  // Otherwise, run AI Semantic Matching and present top suggestions
  runAiOccupationAnalysis(userInput);
});

function runAiOccupationAnalysis(userInput) {
  const matches = findTopSemanticMatches(userInput);
  if (!matches || matches.length === 0) {
    showToast("No occupation match found. Please try another term.");
    return;
  }

  // Display AI Match section
  aiMatchContainer.style.display = "flex";
  document.getElementById("aiMatchSub").textContent = `${_t("ai_matching_sub")} "${userInput}":`;

  aiMatchGrid.innerHTML = matches.map((m, idx) => {
    const iscoBadge = m.code ? `ISCO ${m.code}` : "ESCO";
    const expBadge = m.exposure != null ? `${m.exposure}/10 AI Exposure` : "";
    const activeClass = idx === 0 ? "active" : "";
    return `
      <div class="ai-match-card ${activeClass}" data-code="${m.code || m.slug}">
        <div class="ai-match-card-top">
          <span class="ai-match-pill">✨ ${m.confidence}% ${_t("ai_match_confidence")}</span>
          <span style="font-size:11px;font-weight:700;color:var(--accent);">${iscoBadge}</span>
        </div>
        <div class="ai-match-title">${_t_job(m.title)}</div>
        <div class="ai-match-info">${sectorLabel(m.category)} · ${expBadge}</div>
      </div>
    `;
  }).join("");

  aiMatchGrid.querySelectorAll(".ai-match-card").forEach(card => {
    card.addEventListener("click", () => {
      aiMatchGrid.querySelectorAll(".ai-match-card").forEach(c => c.classList.remove("active"));
      card.classList.add("active");
      const code = card.getAttribute("data-code");
      const job = data.find(d => (d.code && d.code.toString() === code) || d.slug === code);
      if (job) selectQuizJob(job, true);
    });
  });

  // Auto-select the top AI match
  selectQuizJob(matches[0], true);
}

function generateQuizCard() {
  if (!quizSelectedJob) return;
  quizResultContainer.style.display = "flex";
  
  const targetRegion = quizCountrySelect.value.toLowerCase();
  const job = quizSelectedJob;
  const userSalary = parseFloat(quizSalaryInput.value) || job.pay || 45000;
  
  const euItem = euDataMap[job.code] || euDataMap[job.slug];
  const euPay = euItem ? euItem.pay : job.pay;

  renderQuizCard(job, targetRegion, userSalary, euPay);
  updateQuizShareLinks(job, targetRegion);
}

function renderQuizCard(job, regionCode, userPay, euBenchmarkPay) {
  const c = quizCardCanvas;
  const qctx = c.getContext("2d");
  const W = 1200, H = 630;
  c.width = W; c.height = H;

  // Background Gradient
  const bgGrad = qctx.createLinearGradient(0, 0, W, H);
  bgGrad.addColorStop(0, "#0f172a");
  bgGrad.addColorStop(1, "#020617");
  qctx.fillStyle = bgGrad;
  qctx.fillRect(0, 0, W, H);

  // Subtle decorative grid lines
  qctx.strokeStyle = "rgba(255,255,255,0.04)";
  qctx.lineWidth = 1;
  for (let x = 0; x < W; x += 60) { qctx.beginPath(); qctx.moveTo(x, 0); qctx.lineTo(x, H); qctx.stroke(); }
  for (let y = 0; y < H; y += 60) { qctx.beginPath(); qctx.moveTo(0, y); qctx.lineTo(W, y); qctx.stroke(); }

  // Header Banner
  qctx.fillStyle = "rgba(59,130,246,0.15)";
  qctx.fillRect(40, 36, 1120, 56);
  qctx.strokeStyle = "rgba(59,130,246,0.3)";
  qctx.strokeRect(40, 36, 1120, 56);

  qctx.font = "700 20px -apple-system, system-ui, sans-serif";
  qctx.fillStyle = "#60a5fa";
  qctx.fillText("⚡ EU-jobs · Personal Career AI Impact Card", 60, 71);

  const regionName = (_t("region_" + regionCode) || regionCode.toUpperCase()).replace(/\s\([A-Z]{2}\)$/, "");
  qctx.font = "600 16px -apple-system, system-ui, sans-serif";
  qctx.fillStyle = "#cbd5e1";
  qctx.textAlign = "right";
  qctx.fillText(`📍 ${regionName.toUpperCase()}`, 1140, 71);
  qctx.textAlign = "left";

  // Occupation Title (show custom title if entered)
  const displayTitle = quizUserCustomTitle || _t_job(job.title);
  qctx.font = "800 36px -apple-system, system-ui, sans-serif";
  qctx.fillStyle = "#ffffff";
  qctx.fillText(displayTitle, 40, 145);

  // Sub-badge: standard ESCO mapping & category
  const standardTitle = _t_job(job.title);
  const mappingSubtitle = (quizUserCustomTitle && quizUserCustomTitle.toLowerCase() !== standardTitle.toLowerCase())
    ? `Mapped to: ${standardTitle} (ISCO ${job.code || "0000"}) · ${sectorLabel(job.category)}`
    : `ISCO ${job.code || "0000"} · ${sectorLabel(job.category)} · ${job.education || "Qualified"}`;

  qctx.font = "600 14px -apple-system, system-ui, sans-serif";
  qctx.fillStyle = "#38bdf8";
  qctx.fillText(mappingSubtitle, 40, 180);

  // Score Box (Left)
  const score = job.exposure != null ? job.exposure : 5;
  const scoreColor = exposureColor(score, 1);
  
  qctx.fillStyle = "rgba(255,255,255,0.03)";
  qctx.fillRect(40, 215, 340, 240);
  qctx.strokeStyle = "rgba(255,255,255,0.1)";
  qctx.strokeRect(40, 215, 340, 240);

  qctx.font = "600 14px -apple-system, system-ui, sans-serif";
  qctx.fillStyle = "#94a3b8";
  qctx.fillText("AI EXPOSURE SCORE", 60, 250);

  qctx.font = "900 76px -apple-system, system-ui, sans-serif";
  qctx.fillStyle = scoreColor;
  qctx.fillText(`${score}`, 60, 330);
  qctx.font = "700 28px -apple-system, system-ui, sans-serif";
  qctx.fillStyle = "#64748b";
  qctx.fillText("/ 10", 170, 330);

  // Risk Badge
  let riskText = "MODERATE EXPOSURE · AUGMENTATION";
  if (score >= 8) riskText = "CRITICAL EXPOSURE · RESTRUCTURING";
  else if (score <= 3) riskText = "HIGH RESILIENCE · SHIELDED";
  
  qctx.fillStyle = scoreColor;
  qctx.fillRect(60, 365, 300, 34);
  qctx.font = "800 12px -apple-system, system-ui, sans-serif";
  qctx.fillStyle = "#000000";
  qctx.textAlign = "center";
  qctx.fillText(riskText, 210, 386);
  qctx.textAlign = "left";

  // Rationale & Insights (Right)
  qctx.fillStyle = "rgba(255,255,255,0.03)";
  qctx.fillRect(405, 215, 755, 240);
  qctx.strokeStyle = "rgba(255,255,255,0.1)";
  qctx.strokeRect(405, 215, 755, 240);

  qctx.font = "700 16px -apple-system, system-ui, sans-serif";
  qctx.fillStyle = "#f8fafc";
  qctx.fillText("AI Automation & Task Assessment", 430, 250);

  // Wrap Rationale text
  qctx.font = "400 16px -apple-system, system-ui, sans-serif";
  qctx.fillStyle = "#cbd5e1";
  const rationale = job.exposure_rationale || "AI tools are rapidly transforming information workflows, automating routine digital tasks while augmenting specialized human judgment.";
  wrapText(qctx, rationale, 430, 285, 705, 24);

  // Bottom 3 Metric Pills
  const pW = 360, pH = 90;
  // Pill 1: Pay
  qctx.fillStyle = "rgba(255,255,255,0.04)";
  qctx.fillRect(40, 480, pW, pH);
  qctx.strokeStyle = "rgba(255,255,255,0.1)";
  qctx.strokeRect(40, 480, pW, pH);

  qctx.font = "600 12px -apple-system, system-ui, sans-serif";
  qctx.fillStyle = "#94a3b8";
  qctx.fillText("MEDIAN ANNUAL PAY", 60, 508);
  qctx.font = "800 24px -apple-system, system-ui, sans-serif";
  qctx.fillStyle = "#ffffff";
  qctx.fillText(formatPay(userPay), 60, 544);

  // Pill 2: Growth Outlook
  qctx.fillStyle = "rgba(255,255,255,0.04)";
  qctx.fillRect(420, 480, pW, pH);
  qctx.strokeStyle = "rgba(255,255,255,0.1)";
  qctx.strokeRect(420, 480, pW, pH);

  qctx.font = "600 12px -apple-system, system-ui, sans-serif";
  qctx.fillStyle = "#94a3b8";
  qctx.fillText("GROWTH OUTLOOK", 440, 508);
  qctx.font = "800 24px -apple-system, system-ui, sans-serif";
  qctx.fillStyle = outlookColor(job.outlook, 1);
  qctx.fillText((job.outlook > 0 ? "+" : "") + (job.outlook || 0) + "% " + (job.outlook_desc || ""), 440, 544);

  // Pill 3: Employment Volume
  qctx.fillStyle = "rgba(255,255,255,0.04)";
  qctx.fillRect(800, 480, pW, pH);
  qctx.strokeStyle = "rgba(255,255,255,0.1)";
  qctx.strokeRect(800, 480, pW, pH);

  qctx.font = "600 12px -apple-system, system-ui, sans-serif";
  qctx.fillStyle = "#94a3b8";
  qctx.fillText("WORKFORCE IN REGION", 820, 508);
  qctx.font = "800 24px -apple-system, system-ui, sans-serif";
  qctx.fillStyle = "#ffffff";
  qctx.fillText(`${formatNumber(job.jobs)} jobs`, 820, 544);

  // Footer Watermark
  qctx.font = "500 13px -apple-system, system-ui, sans-serif";
  qctx.fillStyle = "#64748b";
  qctx.textAlign = "center";
  qctx.fillText("https://eu-jobs.alexandrucruceanu.com  ·  Official Eurostat 2023 Census & ESCO Framework Taxonomy", W / 2, 605);
  qctx.textAlign = "left";
}

function wrapText(context, text, x, y, maxWidth, lineHeight) {
  const words = text.split(" ");
  let line = "";
  for (let n = 0; n < words.length; n++) {
    const testLine = line + words[n] + " ";
    const metrics = context.measureText(testLine);
    const testWidth = metrics.width;
    if (testWidth > maxWidth && n > 0) {
      context.fillText(line, x, y);
      line = words[n] + " ";
      y += lineHeight;
    } else {
      line = testLine;
    }
  }
  context.fillText(line, x, y);
}

function updateQuizShareLinks(job, regionCode) {
  const shareUrl = `https://eu-jobs.alexandrucruceanu.com/?job=${job.code || job.slug}&region=${regionCode}`;
  const jobName = quizUserCustomTitle || _t_job(job.title);
  const score = job.exposure != null ? job.exposure : "—";
  
  const textMsg = `🤖 My occupation (${jobName}) has a ${score}/10 AI Exposure rating in Europe according to official Eurostat & ESCO data.\n\nCheck how exposed your job is:\n${shareUrl}`;

  // X (Twitter)
  const tweetUrl = `https://twitter.com/intent/tweet?text=${encodeURIComponent(textMsg)}`;
  document.getElementById("btnShareQuizX").href = tweetUrl;

  // LinkedIn
  const linkedinUrl = `https://www.linkedin.com/sharing/share-offsite/?url=${encodeURIComponent(shareUrl)}`;
  document.getElementById("btnShareQuizLinkedin").href = linkedinUrl;

  // Copy text handler
  document.getElementById("btnCopyQuizText").onclick = () => {
    navigator.clipboard.writeText(textMsg).then(() => {
      showToast(_t("link_copied") || "Share text copied to clipboard!");
    }).catch(() => {
      prompt("Copy text:", textMsg);
    });
  };

  // Download PNG handler
  document.getElementById("btnDownloadQuizPng").onclick = () => {
    const link = document.createElement("a");
    link.download = `ai-exposure-card-${job.code || job.slug}-${regionCode}.png`;
    link.href = quizCardCanvas.toDataURL("image/png");
    link.click();
    showToast("Card image downloaded!");
  };

  // Explore in Treemap handler
  document.getElementById("btnExploreQuizJob").onclick = () => {
    closeQuizModal();
    if (currentRegion !== regionCode) {
      document.getElementById("regionSelect").value = regionCode;
      loadData(regionCode, job.code || job.slug);
    } else {
      openJobDrawer(job);
    }
  };
}

// ── Compare Countries Logic ───────────────────────────────────────────
const compareOverlay = document.getElementById("compare-modal-overlay");
const compareSelectA = document.getElementById("compareSelectA");
const compareSelectB = document.getElementById("compareSelectB");
const compareCardCanvas = document.getElementById("compareCardCanvas");

function openCompareModal() {
  compareOverlay.classList.add("open");
  if (currentRegion !== "eu") {
    compareSelectA.value = currentRegion;
    if (currentRegion === "de") compareSelectB.value = "es";
  }
  loadCompareData();
}

function closeCompareModal() {
  compareOverlay.classList.remove("open");
}

document.getElementById("btnOpenCompare").addEventListener("click", openCompareModal);
document.getElementById("btnCloseCompare").addEventListener("click", closeCompareModal);
compareOverlay.addEventListener("click", (e) => {
  if (e.target === compareOverlay) closeCompareModal();
});

compareSelectA.addEventListener("change", loadCompareData);
compareSelectB.addEventListener("change", loadCompareData);

function loadCompareData() {
  const codeA = compareSelectA.value.toLowerCase();
  const codeB = compareSelectB.value.toLowerCase();

  Promise.all([
    fetch(`data_${codeA}.json?v=` + new Date().getTime()).then(r => r.json()),
    fetch(`data_${codeB}.json?v=` + new Date().getTime()).then(r => r.json())
  ]).then(([dataA, dataB]) => {
    compareDataA = dataA;
    compareDataB = dataB;
    renderComparisonDashboard(codeA, codeB);
  }).catch(e => console.error("Error loading comparison datasets:", e));
}

function renderComparisonDashboard(codeA, codeB) {
  const nameA = (_t("region_" + codeA) || codeA.toUpperCase()).replace(/\s\([A-Z]{2}\)$/, "");
  const nameB = (_t("region_" + codeB) || codeB.toUpperCase()).replace(/\s\([A-Z]{2}\)$/, "");

  // 1. Calculate Aggregates
  const totalJobsA = compareDataA.reduce((s, d) => s + (d.jobs || 0), 0);
  const totalJobsB = compareDataB.reduce((s, d) => s + (d.jobs || 0), 0);

  let wWageA = 0, wJobsA = 0;
  compareDataA.forEach(d => { if (d.pay && d.jobs) { wWageA += d.pay * d.jobs; wJobsA += d.jobs; } });
  const avgPayA = wJobsA > 0 ? Math.round(wWageA / wJobsA) : 0;

  let wWageB = 0, wJobsB = 0;
  compareDataB.forEach(d => { if (d.pay && d.jobs) { wWageB += d.pay * d.jobs; wJobsB += d.jobs; } });
  const avgPayB = wJobsB > 0 ? Math.round(wWageB / wJobsB) : 0;

  let expSumA = 0, expJobsA = 0;
  compareDataA.forEach(d => { if (d.exposure != null && d.jobs) { expSumA += d.exposure * d.jobs; expJobsA += d.jobs; } });
  const avgExpA = expJobsA > 0 ? (expSumA / expJobsA).toFixed(1) : "0.0";

  let expSumB = 0, expJobsB = 0;
  compareDataB.forEach(d => { if (d.exposure != null && d.jobs) { expSumB += d.exposure * d.jobs; expJobsB += d.jobs; } });
  const avgExpB = expJobsB > 0 ? (expSumB / expJobsB).toFixed(1) : "0.0";

  let wagesRiskA = 0;
  compareDataA.forEach(d => { if (d.exposure >= 7 && d.pay && d.jobs) wagesRiskA += d.pay * d.jobs; });
  let wagesRiskB = 0;
  compareDataB.forEach(d => { if (d.exposure >= 7 && d.pay && d.jobs) wagesRiskB += d.pay * d.jobs; });

  // Update KPI Cards
  document.getElementById("kpiWorkforceA").textContent = (totalJobsA / 1e6).toFixed(1) + "M";
  document.getElementById("kpiWorkforceB").textContent = (totalJobsB / 1e6).toFixed(1) + "M";
  const diffJobs = totalJobsB > 0 ? Math.round((totalJobsA - totalJobsB) / totalJobsB * 100) : 0;
  document.getElementById("kpiWorkforceDiff").textContent = `${diffJobs >= 0 ? "+" : ""}${diffJobs}% vs ${codeB.toUpperCase()}`;
  document.getElementById("kpiWorkforceDiff").style.color = diffJobs >= 0 ? "#22c55e" : "#ef4444";

  document.getElementById("kpiSalaryA").textContent = formatPay(avgPayA);
  document.getElementById("kpiSalaryB").textContent = formatPay(avgPayB);
  const diffSalary = avgPayB > 0 ? Math.round((avgPayA - avgPayB) / avgPayB * 100) : 0;
  document.getElementById("kpiSalaryDiff").textContent = `${diffSalary >= 0 ? "+" : ""}${diffSalary}% vs ${codeB.toUpperCase()}`;
  document.getElementById("kpiSalaryDiff").style.color = diffSalary >= 0 ? "#22c55e" : "#ef4444";

  document.getElementById("kpiExposureA").textContent = avgExpA + "/10";
  document.getElementById("kpiExposureB").textContent = avgExpB + "/10";
  const expDiff = (parseFloat(avgExpA) - parseFloat(avgExpB)).toFixed(1);
  document.getElementById("kpiExposureDiff").textContent = `${expDiff >= 0 ? "+" : ""}${expDiff} vs ${codeB.toUpperCase()}`;
  document.getElementById("kpiExposureDiff").style.color = expDiff <= 0 ? "#22c55e" : "#ef4444";

  document.getElementById("kpiWagesA").textContent = "€" + (wagesRiskA / 1e9).toFixed(1) + "B";
  document.getElementById("kpiWagesB").textContent = "€" + (wagesRiskB / 1e9).toFixed(1) + "B";
  const diffWages = wagesRiskB > 0 ? Math.round((wagesRiskA - wagesRiskB) / wagesRiskB * 100) : 0;
  document.getElementById("kpiWagesDiff").textContent = `${diffWages >= 0 ? "+" : ""}${diffWages}% vs ${codeB.toUpperCase()}`;
  document.getElementById("kpiWagesDiff").style.color = diffWages <= 0 ? "#22c55e" : "#ef4444";

  // 2. Sector Salary Breakdown
  const sectorMapA = {}, sectorMapB = {};
  compareDataA.forEach(d => {
    if (!sectorMapA[d.category]) sectorMapA[d.category] = { paySum: 0, jobsSum: 0 };
    if (d.pay && d.jobs) { sectorMapA[d.category].paySum += d.pay * d.jobs; sectorMapA[d.category].jobsSum += d.jobs; }
  });
  compareDataB.forEach(d => {
    if (!sectorMapB[d.category]) sectorMapB[d.category] = { paySum: 0, jobsSum: 0 };
    if (d.pay && d.jobs) { sectorMapB[d.category].paySum += d.pay * d.jobs; sectorMapB[d.category].jobsSum += d.jobs; }
  });

  const sectorRows = Object.keys(SECTOR_LABELS).map(slug => {
    const sA = sectorMapA[slug] || { paySum: 0, jobsSum: 0 };
    const sB = sectorMapB[slug] || { paySum: 0, jobsSum: 0 };
    const pA = sA.jobsSum > 0 ? Math.round(sA.paySum / sA.jobsSum) : 0;
    const pB = sB.jobsSum > 0 ? Math.round(sB.paySum / sB.jobsSum) : 0;
    const diff = pB > 0 ? Math.round((pA - pB) / pB * 100) : 0;
    return { slug, label: sectorLabel(slug), pA, pB, diff };
  }).sort((a, b) => b.pA - a.pA);

  document.getElementById("compareSectorTable").innerHTML = sectorRows.map(r => `
    <div class="compare-sector-row">
      <span style="font-weight:600; overflow:hidden; text-overflow:ellipsis; white-space:nowrap;">${r.label}</span>
      <span style="color:#60a5fa; font-weight:700;">${formatPay(r.pA)} <small style="font-size:10px;color:var(--fg2);">(${codeA.toUpperCase()})</small></span>
      <span style="color:#a855f7; font-weight:700;">${formatPay(r.pB)} <small style="font-size:10px;color:var(--fg2);">(${codeB.toUpperCase()})</small></span>
      <span class="diff-tag" style="color:${r.diff >= 0 ? '#22c55e' : '#ef4444'};">${r.diff >= 0 ? '+' : ''}${r.diff}%</span>
    </div>
  `).join("");

  renderComparisonCard(codeA, codeB, nameA, nameB, avgPayA, avgPayB, totalJobsA, totalJobsB, avgExpA, avgExpB, sectorRows.slice(0, 4));
  updateCompareShareLinks(codeA, codeB, nameA, nameB, avgPayA, avgPayB);
}

function renderComparisonCard(codeA, codeB, nameA, nameB, payA, payB, jobsA, jobsB, expA, expB, topSectors) {
  const c = compareCardCanvas;
  const qctx = c.getContext("2d");
  const W = 1200, H = 630;
  c.width = W; c.height = H;

  // Background Gradient
  const bgGrad = qctx.createLinearGradient(0, 0, W, H);
  bgGrad.addColorStop(0, "#0f172a");
  bgGrad.addColorStop(1, "#020617");
  qctx.fillStyle = bgGrad;
  qctx.fillRect(0, 0, W, H);

  // Decorative grid lines
  qctx.strokeStyle = "rgba(255,255,255,0.04)";
  qctx.lineWidth = 1;
  for (let x = 0; x < W; x += 60) { qctx.beginPath(); qctx.moveTo(x, 0); qctx.lineTo(x, H); qctx.stroke(); }
  for (let y = 0; y < H; y += 60) { qctx.beginPath(); qctx.moveTo(0, y); qctx.lineTo(W, y); qctx.stroke(); }

  // Header Banner
  qctx.fillStyle = "rgba(59,130,246,0.15)";
  qctx.fillRect(40, 36, 1120, 56);
  qctx.strokeStyle = "rgba(59,130,246,0.3)";
  qctx.strokeRect(40, 36, 1120, 56);

  qctx.font = "700 20px -apple-system, system-ui, sans-serif";
  qctx.fillStyle = "#60a5fa";
  qctx.fillText("⚖️ EU-jobs · Country-vs-Country Labor & AI Benchmark", 60, 71);

  qctx.font = "600 16px -apple-system, system-ui, sans-serif";
  qctx.fillStyle = "#cbd5e1";
  qctx.textAlign = "right";
  qctx.fillText("EUROSTAT CENSUS 2023", 1140, 71);
  qctx.textAlign = "left";

  // Dual Country Titles
  const boxW = 545, boxH = 440;
  // Box A (Left)
  qctx.fillStyle = "rgba(59,130,246,0.06)";
  qctx.fillRect(40, 115, boxW, boxH);
  qctx.strokeStyle = "rgba(59,130,246,0.25)";
  qctx.strokeRect(40, 115, boxW, boxH);

  qctx.font = "800 32px -apple-system, system-ui, sans-serif";
  qctx.fillStyle = "#60a5fa";
  qctx.fillText(`${nameA.toUpperCase()} (${codeA.toUpperCase()})`, 65, 165);

  qctx.font = "600 13px -apple-system, system-ui, sans-serif";
  qctx.fillStyle = "#94a3b8";
  qctx.fillText("AVERAGE ANNUAL PAY", 65, 215);
  qctx.font = "800 38px -apple-system, system-ui, sans-serif";
  qctx.fillStyle = "#ffffff";
  qctx.fillText(formatPay(payA), 65, 260);

  qctx.font = "600 13px -apple-system, system-ui, sans-serif";
  qctx.fillStyle = "#94a3b8";
  qctx.fillText("TOTAL WORKFORCE", 65, 310);
  qctx.font = "800 30px -apple-system, system-ui, sans-serif";
  qctx.fillStyle = "#ffffff";
  qctx.fillText((jobsA / 1e6).toFixed(1) + " Million", 65, 350);

  qctx.font = "600 13px -apple-system, system-ui, sans-serif";
  qctx.fillStyle = "#94a3b8";
  qctx.fillText("AVG. AI EXPOSURE SCORE", 65, 400);
  qctx.font = "800 30px -apple-system, system-ui, sans-serif";
  qctx.fillStyle = exposureColor(parseFloat(expA), 1);
  qctx.fillText(`${expA} / 10`, 65, 440);

  // Box B (Right)
  qctx.fillStyle = "rgba(168,85,247,0.06)";
  qctx.fillRect(615, 115, boxW, boxH);
  qctx.strokeStyle = "rgba(168,85,247,0.25)";
  qctx.strokeRect(615, 115, boxW, boxH);

  qctx.font = "800 32px -apple-system, system-ui, sans-serif";
  qctx.fillStyle = "#c084fc";
  qctx.fillText(`${nameB.toUpperCase()} (${codeB.toUpperCase()})`, 640, 165);

  qctx.font = "600 13px -apple-system, system-ui, sans-serif";
  qctx.fillStyle = "#94a3b8";
  qctx.fillText("AVERAGE ANNUAL PAY", 640, 215);
  qctx.font = "800 38px -apple-system, system-ui, sans-serif";
  qctx.fillStyle = "#ffffff";
  qctx.fillText(formatPay(payB), 640, 260);

  qctx.font = "600 13px -apple-system, system-ui, sans-serif";
  qctx.fillStyle = "#94a3b8";
  qctx.fillText("TOTAL WORKFORCE", 640, 310);
  qctx.font = "800 30px -apple-system, system-ui, sans-serif";
  qctx.fillStyle = "#ffffff";
  qctx.fillText((jobsB / 1e6).toFixed(1) + " Million", 640, 350);

  qctx.font = "600 13px -apple-system, system-ui, sans-serif";
  qctx.fillStyle = "#94a3b8";
  qctx.fillText("AVG. AI EXPOSURE SCORE", 640, 400);
  qctx.font = "800 30px -apple-system, system-ui, sans-serif";
  qctx.fillStyle = exposureColor(parseFloat(expB), 1);
  qctx.fillText(`${expB} / 10`, 640, 440);

  // Pay Gap Banner in Center
  const payDiff = payB > 0 ? Math.round((payA - payB) / payB * 100) : 0;
  qctx.fillStyle = payDiff >= 0 ? "rgba(34,197,94,0.15)" : "rgba(239,68,68,0.15)";
  qctx.fillRect(40, 490, 1120, 50);
  qctx.strokeStyle = payDiff >= 0 ? "rgba(34,197,94,0.3)" : "rgba(239,68,68,0.3)";
  qctx.strokeRect(40, 490, 1120, 50);

  qctx.font = "700 16px -apple-system, system-ui, sans-serif";
  qctx.fillStyle = payDiff >= 0 ? "#4ade80" : "#f87171";
  qctx.textAlign = "center";
  const diffSign = payDiff >= 0 ? `+${payDiff}% higher` : `${payDiff}% lower`;
  qctx.fillText(`📊 Average salaries in ${nameA} are ${diffSign} compared to ${nameB} (${formatPay(Math.abs(payA - payB))} delta)`, W / 2, 522);
  qctx.textAlign = "left";

  // Watermark
  qctx.font = "500 13px -apple-system, system-ui, sans-serif";
  qctx.fillStyle = "#64748b";
  qctx.textAlign = "center";
  qctx.fillText("https://eu-jobs.alexandrucruceanu.com  ·  436 ISCO-08 Standard European Occupations", W / 2, 605);
  qctx.textAlign = "left";
}

function updateCompareShareLinks(codeA, codeB, nameA, nameB, payA, payB) {
  const shareUrl = `https://eu-jobs.alexandrucruceanu.com/?compare=1&countryA=${codeA}&countryB=${codeB}`;
  const diff = payB > 0 ? Math.round((payA - payB) / payB * 100) : 0;
  const diffStr = diff >= 0 ? `+${diff}% higher` : `${diff}% lower`;
  
  const textMsg = `⚖️ European Labor Comparison: ${nameA} vs ${nameB}\n\nAverage salaries in ${nameA} (${formatPay(payA)}) are ${diffStr} compared to ${nameB} (${formatPay(payB)}).\n\nExplore side-by-side AI risk and job market data:\n${shareUrl}`;

  // X (Twitter)
  document.getElementById("btnShareCompareX").href = `https://twitter.com/intent/tweet?text=${encodeURIComponent(textMsg)}`;

  // LinkedIn
  document.getElementById("btnShareCompareLinkedin").href = `https://www.linkedin.com/sharing/share-offsite/?url=${encodeURIComponent(shareUrl)}`;

  // Copy handler
  document.getElementById("btnCopyCompareText").onclick = () => {
    navigator.clipboard.writeText(textMsg).then(() => {
      showToast(_t("link_copied") || "Comparison copied to clipboard!");
    }).catch(() => {
      prompt("Copy text:", textMsg);
    });
  };

  // Download PNG handler
  document.getElementById("btnDownloadComparePng").onclick = () => {
    const link = document.createElement("a");
    link.download = `eu-jobs-compare-${codeA}-vs-${codeB}.png`;
    link.href = compareCardCanvas.toDataURL("image/png");
    link.click();
    showToast("Comparison card downloaded!");
  };
}

// ── Embed Modal Logic ─────────────────────────────────────────────────
const embedOverlay = document.getElementById("embed-modal-overlay");
const embedConfigView = document.getElementById("embedConfigView");
const embedConfigRegion = document.getElementById("embedConfigRegion");
const embedConfigLayer = document.getElementById("embedConfigLayer");
const embedConfigTheme = document.getElementById("embedConfigTheme");
const embedCodeTextarea = document.getElementById("embedCodeTextarea");
const embedPreviewIframe = document.getElementById("embedPreviewIframe");
const btnOpenEmbedPreviewTab = document.getElementById("btnOpenEmbedPreviewTab");

function openEmbedModal() {
  embedOverlay.classList.add("open");
  embedConfigView.value = currentView;
  embedConfigRegion.value = currentRegion;
  embedConfigLayer.value = colorMode;
  const currentTheme = document.documentElement.getAttribute("data-theme") || "dark";
  embedConfigTheme.value = currentTheme;
  updateEmbedSnippet();
}

function closeEmbedModal() {
  embedOverlay.classList.remove("open");
}

document.getElementById("btnOpenEmbed").addEventListener("click", openEmbedModal);
document.getElementById("btnCloseEmbed").addEventListener("click", closeEmbedModal);
embedOverlay.addEventListener("click", (e) => {
  if (e.target === embedOverlay) closeEmbedModal();
});

function updateEmbedSnippet() {
  const v = embedConfigView.value;
  const r = embedConfigRegion.value;
  const l = embedConfigLayer.value;
  const th = embedConfigTheme.value;

  const embedUrl = `https://eu-jobs.alexandrucruceanu.com/embed.html?region=${r}&view=${v}&layer=${l}&theme=${th}`;
  const iframeSnippet = `<iframe src="${embedUrl}" width="100%" height="600" frameborder="0" style="border:1px solid rgba(255,255,255,0.1);border-radius:8px;" loading="lazy"></iframe>`;

  embedCodeTextarea.value = iframeSnippet;
  embedPreviewIframe.src = `embed.html?region=${r}&view=${v}&layer=${l}&theme=${th}`;
  btnOpenEmbedPreviewTab.href = `embed.html?region=${r}&view=${v}&layer=${l}&theme=${th}`;
}

[embedConfigView, embedConfigRegion, embedConfigLayer, embedConfigTheme].forEach(el => {
  el.addEventListener("change", updateEmbedSnippet);
});

document.getElementById("btnCopyEmbedCode").addEventListener("click", () => {
  navigator.clipboard.writeText(embedCodeTextarea.value).then(() => {
    showToast(_t("link_copied") || "Embed code copied to clipboard!");
  }).catch(() => {
    prompt("Copy embed code:", embedCodeTextarea.value);
  });
});

// ── URL Params Management ─────────────────────────────────────────────
function updateUrlParams() {
  const url = new URL(window.location.href);
  url.searchParams.set("region", currentRegion);
  url.searchParams.set("view", currentView);
  url.searchParams.set("layer", colorMode);
  if (selectedWef && selectedWef !== "all") {
    url.searchParams.set("wef", selectedWef);
  } else {
    url.searchParams.delete("wef");
  }
  if (selectedJob) {
    url.searchParams.set("job", selectedJob.code || selectedJob.slug);
  } else {
    url.searchParams.delete("job");
  }
  window.history.replaceState({}, "", url.toString());

  const navWef = document.getElementById("navWefReportLink");
  if (navWef) {
    const activeLang = document.getElementById("languageSelect").value || "en";
    navWef.href = `report-2032.html?region=${encodeURIComponent(currentRegion)}&lang=${encodeURIComponent(activeLang)}`;
  }
}

// ── Localization & Data Loading ───────────────────────────────────────
function applyI18nToDOM() {
  document.querySelectorAll("[data-i18n]").forEach(el => {
    const key = el.getAttribute("data-i18n");
    if (window.__i18n[key]) el.innerHTML = window.__i18n[key];
  });
  document.querySelectorAll("[data-i18n-placeholder]").forEach(el => {
    const key = el.getAttribute("data-i18n-placeholder");
    if (window.__i18n[key]) el.placeholder = window.__i18n[key];
  });
  populateFilterDropdowns();
  if (window.updateFunnyFooter) window.updateFunnyFooter();
}

function loadLanguage(lang) {
  document.documentElement.lang = lang;
  const navWef = document.getElementById("navWefReportLink");
  if (navWef) navWef.href = `report-2032.html?region=${encodeURIComponent(currentRegion)}&lang=${encodeURIComponent(lang)}`;
  fetch("i18n/" + lang + ".json?v=" + new Date().getTime())
    .then(r => r.json())
    .then(dict => {
      window.__i18n = dict;
      applyI18nToDOM();
      if (data.length > 0) {
        updateStats();
        drawGradientLegend();
        draw();
      }
    }).catch(e => console.error("Missing translation:", e));
}

document.getElementById("languageSelect").addEventListener("change", (e) => {
  loadLanguage(e.target.value);
  updateUrlParams();
});

function getBestLanguage() {
  const supported = ["bg", "cs", "da", "de", "el", "en", "es", "et", "fi", "fr", "ga", "hr", "hu", "it", "lt", "lv", "mt", "nl", "pl", "pt", "ro", "sk", "sl", "sv"];
  const browserLangs = navigator.languages || [navigator.language];
  for (let l of browserLangs) {
    const code = l.split("-")[0].toLowerCase();
    if (supported.includes(code)) return code;
  }
  return "en";
}

function loadData(region, initialJobToOpen = null) {
  currentRegion = region.toLowerCase();
  
  const euPromise = Object.keys(euDataMap).length > 0 
    ? Promise.resolve() 
    : fetch("data_eu.json?v=" + new Date().getTime()).then(r => r.json()).then(euArr => {
        euArr.forEach(d => {
          if (d.code) euDataMap[d.code] = d;
          if (d.slug) euDataMap[d.slug] = d;
        });
      });

  const file = `data_${currentRegion}.json`;
  Promise.all([
    euPromise,
    fetch(file + "?v=" + new Date().getTime()).then(r => r.json())
  ]).then(([_, d]) => {
    data = d;
    const pays = data.filter(x => x.pay != null).map(x => x.pay);
    payMin = pays.length > 0 ? Math.min(...pays) : 25000;
    payMax = pays.length > 0 ? Math.max(...pays) : 250000;
    
    populateFilterDropdowns();
    updateStats();
    drawGradientLegend();
    resize();

    if (initialJobToOpen) {
      const found = data.find(x => (x.code && x.code.toString() === initialJobToOpen) || x.slug === initialJobToOpen);
      if (found) setTimeout(() => openJobDrawer(found), 200);
    }
  });
}

document.getElementById("regionSelect").addEventListener("change", (e) => {
  loadData(e.target.value);
  updateUrlParams();
});

// ── Initial Boot ──────────────────────────────────────────────────────
const urlParams = new URLSearchParams(window.location.search);
const initialRegion = urlParams.get("region") || "eu";
const initialView = urlParams.get("view") || "treemap";
const initialLayer = urlParams.get("layer") || "outlook";
const initialJob = urlParams.get("job") || null;
const initialWef = urlParams.get("wef") || "all";
const initialLang = urlParams.get("lang") || getBestLanguage();
const initialQuiz = urlParams.get("quiz") === "1";
const initialCompare = urlParams.get("compare") === "1";

if (["any", "growth", "volume", "lost"].includes(initialWef)) {
  selectedWef = initialWef;
}

const savedTheme = localStorage.getItem("eu_jobs_theme") || "dark";
setTheme(savedTheme);

colorMode = initialLayer;
document.querySelectorAll("#colorToggle button").forEach(b => {
  b.classList.toggle("active", b.dataset.mode === colorMode);
});

setViewMode(initialView);

document.getElementById("languageSelect").value = initialLang;
loadLanguage(initialLang);
document.getElementById("regionSelect").value = initialRegion;
loadData(initialRegion, initialJob);

if (initialQuiz) {
  setTimeout(() => openQuizModal(), 400);
}
if (initialCompare) {
  setTimeout(() => openCompareModal(), 400);
}

window.addEventListener("resize", resize);
</script>
<script src="shared.js"></script>
</body>
</html>
'''

with open("/home/deck/Proyectos/EU-jobs/site/index.html", "w", encoding="utf-8") as f:
    f.write(html_content)
print("Built index.html with Compare Countries Mode!")
