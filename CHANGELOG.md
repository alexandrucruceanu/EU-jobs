# Changelog

All notable changes to this project are documented in this file.

## [3.1.0] — 2026-12-13

### Added
- **B4 Isometric Cyber-Glass Observatory Homepage (`site/index.html`, `site/css/home.css`, `site/js/home.js`)** — Simplified, high-impact graphical landing page featuring a 3D-tilted interactive EU-27 vector map over a perspective dot-grid horizon, 7 pulsing capital light beacons (Madrid, Paris, Berlin, Rome, Amsterdam, Warsaw, Stockholm), 3 frosted-glass floating telemetry cards (`79% AI Adoption`, `+89M Net WEF Jobs`, and live dynamic country Real PPP / Workers / AI card), inline career/country search with instant summary card, and 3 micro-visual feature portals.
- **Dedicated Explorer Route (`site/explore.html`) & Zero-Break Deep-Link Router** — Moved the full interactive Treemap / Scatter Matrix / Sortable Data Table Explorer to `explore.html` while keeping 100% compatibility for legacy `/?job=`, `/?region=`, `/?view=`, `/?quiz=1`, `/?compare=1`, and `/?wef=` URLs via an instant pre-render redirect.
- **Personal Gross Salary Comparator in EU PPP Simulator (`site/ppp.html`, `site/js/ppp.js`)** — Added an optional annual gross salary input (`?salary=`) calculating the exact nominal salary required in every EU-27 country to preserve your current purchasing power lifestyle.
- **24-Language Native Localization (`scripts/translate_v31_i18n.py`)** — Translated all 30 new Observatory & personal PPP keys natively across all 24 official EU languages.

### Fixed
- **Mobile Responsive Overflow Hardening (v3.0.1 → v3.1.0)** — Eliminated horizontal viewport expansion from long ESCO `<select>` option labels across all pages (`minmax(0, 1fr)`, `min-width: 0`, `overflow-x: clip`), hid desktop `⌘K` kbd badges on mobile headers, and replaced static PPP map legend labels with live formatted € min/max values.

## [3.0.0] — 2026-12-13

### Added
- **Unified v3.0 App Shell & Global `⌘K` Command Palette (`site/js/shell.js`, `site/css/shell.css`)** — Single-row sticky header across all 4 pages (`index.html`, `map.html`, `report-2032.html`, `ppp.html`), native Popover Tools menu (`⋯`), keyboard-navigable `<dialog>` Quick Command Palette (`⌘K` / `Ctrl+K`) searching 436 occupations, 27 EU countries, and instant actions, plus persistent mobile bottom navigation bar.
- **Accessible Sortable Data Table + 1-Click CSV & JSON Export (`site/js/table-view.js`)** — 3rd Explorer view mode (`Treemap | Matrix | Data Table`) with accessible sortable column headers (`aria-sort`, `Intl.Collator`), live screen-reader status announcements, and instant RFC 4180 CSV / JSON export of the filtered dataset.
- **EU Relocation & Purchasing Power (PPP) Salary Simulator (`site/ppp.html`, `site/js/ppp.js`, `scripts/fetch_ppp.py`)** — New interactive page crossing all 436 × 27 Eurostat national salaries (`site/data_pay_matrix.json`) with live official Eurostat 2024 Price Level Indices (`prc_ppp_ind`, `PLI_EU27_2020`, `site/data_ppp.json`), interactive EU-27 choropleth map, dual Nominal vs. Real PPP ranked bars, URL deep-linking, and 1200×630 PNG share card export.
- **Personal AI Career Coach v2 & Dual Card Studio (`site/js/coach.js`)** — Upgraded career calculator with WEF 2027–2032 trajectory badge, 3-step tailored reskilling roadmap, 2 high-growth EU career pivot recommendations with live national salary uplift, and dual PNG export (`1200×630` LinkedIn/X Landscape + `1080×1920` 9:16 Instagram/TikTok Story).
- **Mobile-First PWA & Offline Service Worker (`site/sw.js`, `site/manifest.json`)** — Precached App Shell, stale-while-revalidate local JSON datasets, proper `192×192` / `512×512` maskable icons, app shortcuts, and bottom-sheet ESCO detail drawer on mobile.

### Changed
- **Modular Zero-Build Frontend Architecture** — Replaced the 4,000-line `site/index.html` monolith and retired `scripts/write_index.py` in favor of clean native ES Modules (`site/js/{explorer,shell,wef-data,colors,canvas-views,table-view,coach,modals,ppp}.js`) and shared CSS (`site/css/{tokens,shell,explorer}.css`).
- **100% Zero-Cookie Analytics (Umami-Only)** — Removed `gtag.js` from all pages and removed the cookie consent banner from `site/shared.js`, leaving only privacy-first, cookieless Umami analytics with zero CSP console errors.
- **100% 24-Language i18n Parity (`scripts/translate_v3_i18n.py`)** — Completed native translations of all 274 UI, country, and v3.0 keys across all 24 official EU languages.
- **436/436 (100%) AI Exposure Scoring** — Scored the final remaining occupation (`woodworking-machine-tool-setters-and-operators`) with `gemini-3.5-flash-lite` and regenerated all 28 Eurostat payloads + `site/data_pay_matrix.json`.
- **Asset & Repo Optimization** — Removed 20.1 MB `deploy.tar.gz` and obsolete build scripts; compressed `logo.webp` (3.1 KB), `logo.png` (23 KB), and `favicon.png` (6.4 KB).

### Fixed
- **Nginx Security Header Inheritance (`nginx.conf`)** — Preserved `CSP`, `HSTS`, `X-Content-Type-Options`, `Referrer-Policy`, and `Permissions-Policy` across all `location` blocks (including `/sw.js`, `.json`, and static assets), added `manifest-src` and `worker-src`, and removed unused Google Tag Manager origins.
- Fixed legacy `github.io` canonical/JSON-LD URLs and legend title keys in `site/map.html`, plus Greece region code (`gr` → `el`) and complete 27-country dropdown in `site/embed.html`.

## [2.9.0] — 2026-12-12

### Added
- **Interactive WEF Future of Jobs Report 2027 (2027–2032) Dossier (`site/report-2032.html`)** — Hybrid scrollytelling + Bento KPI + interactive analytics article crossing the World Economic Forum's 6th Future of Jobs Report (+217M created, −128M displaced, +89M net jobs, 79% AI integration, 64% reskilling / 14% left behind, 53% vs 29% skill erosion paradox) live against all 27 EU member states' Eurostat & ESCO data.
- **Interactive Career Pivot Simulator (Transition Pathways)** — Glowing SVG node-and-bezier career transition graph mapping 6 high-displacement roles through rising WEF bridge skills (AI Literacy 82%, Automation 80%, etc.) to growing EU roles with live national salary uplift estimates.
- **All 30 WEF Roles × Real EU Benchmarks Explorer** — Accessible tabbed tables covering Fastest-Growing (%), Most Jobs Added (Volume), and Most Jobs Lost (Volume) with live country employment, median pay, AI exposure, and direct Treemap deep links.
- **WEF 2032 Native Filter & ESCO Drawer Badges in Main Visualizer (`site/index.html`)** — Added `#wefFilter` (`?wef=any|growth|volume|lost`) across Treemap and Scatter Matrix plus contextual WEF 2032 badges in the occupation detail drawer.
- **24 Official EU Languages Localization (`site/i18n/report2032/*.json`)** — Full native translation of the entire WEF 2032 interactive dossier and navigation/filter controls across all 24 EU languages via `scripts/translate_report_2032.py`.
- **1200×630 WEF × EU Country Infographic Exporter** — On-demand Canvas 2D PNG summary card generator tailored to the active country and language.

### Fixed
- Restored full 440-occupation AI exposure dataset (`data/json/scores_eu.json`) and rebuilt all 28 Eurostat country payloads (`site/data*.json`).
- Permanently synchronized OpenGraph, Twitter Card, canonical URL, and sitemap metadata to `https://eu-jobs.alexandrucruceanu.com/`.

## [2.8.0] — 2026-09-01

### Added
- **Country-vs-Country Labor Benchmark Mode (`⚖️ Compare Countries`)** — Side-by-side comparative dashboard enabling direct labor market analysis between any two EU member states (e.g. Spain 🇪🇸 vs. Germany 🇩🇪, France 🇫🇷 vs. Poland 🇵🇱).
- **Comparative KPI Analytics Engine** — Real-time computation of Total Workforce, Weighted Average Annual Pay (€), Aggregate AI Exposure Index (0–10), and Total Wages at Risk (€B) with percentage deltas.
- **Sector Salary Benchmark Table** — Dynamic side-by-side salary ranking across all 19 ESCO sectors with color-coded wage gap indicators.
- **1200x630 Social Comparison Card Generator** — Canvas 2D engine rendering high-impact dual-country share cards with country badges, key wage disparity banners, and social share intents for LinkedIn and X (Twitter).
- **Deep-linking Support for Comparisons** — URL parameter support (`?compare=1&countryA=es&countryB=de`) for direct link sharing and analytical discussions.

## [2.7.0] — 2026-09-01

### Added
- **Embeddable Interactive Visualizer Widget (`site/embed.html`)** — Lightweight, responsive standalone canvas widget designed for seamless `<iframe />` embedding on third-party news outlets, blogs, academic articles, and labor reports.
- **Interactive Embed Modal Generator** — In-app modal with configurable view mode (Treemap / Matrix), country selection, active layer (AI Exposure, Pay, Growth), dark/light theme options, and instant HTML snippet generator.
- **Live Embed Preview** — Real-time interactive widget sandbox preview in the modal before copying code.
- **AI Semantic Occupation Matcher & Suggestions Grid** — Intelligent keyword, alias, and semantic rationale scoring engine for freeform user titles (e.g. Prompt Engineer, Growth Hacker, Bartender, Data Scientist) displaying the top 4 closest ISCO-08 standard matches.
- **Updated Nginx Zero-Trust CSP Framing** — Configured `frame-ancestors *` and removed restrictive `X-Frame-Options` to enable universal embedding.

## [2.6.0] — 2026-09-01

### Added
- **Personal AI Job Impact Calculator & Quiz Modal** — Fast, searchable occupation autocomplete across 436 ESCO roles with regional country and salary inputs.
- **Dynamic 1200x630 Social Share Card Generator** — Canvas 2D engine rendering high-impact viral cards formatted for LinkedIn, X (Twitter), and Instagram with risk badges, AI exposure score gauges, and salary benchmarks.
- **Viral Social Sharing Intent Suite** — Instant 1-click sharing to X, LinkedIn, formatted text clipboard copy, and direct PNG image download.
- **Deep-linking & Quiz Query Param** — `?quiz=1` opens calculator directly for viral campaigns; `?job=...` focuses directly on specific career profiles.

## [2.5.0] — 2026-09-01

### Added
- **2D Scatter Matrix & Quadrant Analysis** — Interactive 2D visualization plotting AI Exposure (0–10) vs. Median Annual Pay (€) categorized into 4 quadrants (High Pay/High Exposure, High Pay/Low Exposure, Low Pay/Low Exposure, Low Pay/High Exposure) with employment-scaled nodes.
- **Faceted Multi-Dimensional Filters** — Real-time filtering toolbar with Sector domain dropdown, Education level selector, and Minimum AI Exposure range slider (`0` to `10`).
- **Live Occupational Rankings** — Dynamic "Top 5 AI-Exposed" vs. "Most AI-Resilient" leaderboards that automatically adapt to the current country and active filters.
- **ESCO Detail Profile Drawer** — Glassmorphic slide-in drawer on node/tile click featuring Gemini AI rationale, country employment share, and salary benchmark comparisons vs. the EU27 aggregate average.
- **Dark & Light Mode** — Seamless theme toggle with CSS custom variables, adaptive canvas rendering for light/dark palettes, and `localStorage` persistence.
- **Branded High-Res PNG Export** — 2x high-resolution snapshot generator with region, layer, view mode, and date watermark.
- **Deep-linking URL State** — URL synchronization for `region`, `view`, `layer`, `job`, `theme`, and `lang`.
- **Multilingual Support for New Features** — Injected translation keys across all 24 official EU language dictionaries.

## [2.4.0] — 2026-03-28

### Added
- **Premium Branding Refinement** — Updated the app icon (`logo-eu-jobs.png`) to reduce background space for a cleaner, edge-to-edge look.
- **Interactive Header Logo** — Integrated the refined premium logo across all views as a clickable link to the homepage, including a 1.05x scale hover effect.
- **Full SEO Optimization** — Implemented `sitemap.xml` for efficient indexing and `manifest.json` for PWA support (installable on mobile).
- **Structured Data Integration** — Added JSON-LD (Schema.org) metadata to `index.html` and `map.html` to improve rich results in search engines.
- **Canonical URL Enforcement** — Consistently applied canonical links to prevent duplicate content indexing.


## [2.3.0] — 2026-03-28

### Added
- **Uncodixfy UI Alignment** — Updated structural components (buttons, dropdowns, cookie banners) to a strict 8px border-radius standard for a premium aesthetic.
- **Snappy Transitions** — Altered all dynamic animation logic across the platform from standard timings to snappy 150ms ease transitions.
- **Portfolio Meta-Data** — Created `portfolio-meta.json` with multi-lingual project descriptions and Tech Stack definitions.
- **Visual Artifacts** — Produced a tailored logo (`logo-eu-jobs.png`) and optimized interactive UI mockup (`preview-eu-jobs.png`), correctly referenced in `README.md`.

## [2.2.0] — 2026-03-25

### Added
- **Eurostat Earnings Data Fix** — Restored real median hourly earnings by fixing indicator codes (`MED_E_EUR`) and implementing a 2018 fallback for missing 2022 aggregate data.
- **ISCO-08 Depth Mapping** — Implemented 1-digit major group to 2nd-digit sub-major group data distribution for earnings metrics.

### Changed
- **Project Structure Reorganization** — Cleaned up the root directory and moved files into professional subfolders: `/data`, `/scripts`, `/docs`, `/raw_data`, and `/pages`.
- **Global Path Update** — Refactored all 14 utility scripts to support the new directory architecture.

## [2.1.0] — 2026-03-24

### Added
- **24-Language Localized Quotes** — 15 "sad-funny" job market quotes translated across all official EU languages, appearing randomly in the footer.
- **Dynamic i18n Quote Management** — Integrated `window.updateFunnyFooter()` into the shared translation engine in `shared.js`.
- **Cookie Consent Banner** — Functional cookie acceptance popup with glassmorphism design on both Treemap and Map views.
- **Search Engine Optimization** — Created `robots.txt` and verified meta tags for better discoverability.

### Fixed
- **Malta Position Correction** — Fixed the geographic coordinates for Malta on the Map view (Albers projection).

### Changed
- **UI Parity** — Unified header and footer styles between `index.html` (Treemap) and `map.html` (Map), ensuring a consistent premium look.

## [2.0.0] — 2026-03-23

### Added
- **27 EU member states** — Per-country data for all EU countries (AT, BE, BG, CY, CZ, DE, DK, EE, EL, ES, FI, FR, HR, HU, IE, IT, LT, LU, LV, MT, NL, PL, PT, RO, SE, SI, SK)
- **Interactive map view** (`site/map.html`) — Choropleth map of Europe with 4 metric layers (Employment, Growth, Pay, AI Exposure)
- **Country summary data** (`site/data_summary.json`) — Aggregated statistics per country for map visualization
- **SVG map generator** — Python script to generate EU map paths from Natural Earth 110m GeoJSON
- **Region URL parameter** — `index.html?region=de` loads Germany directly
- **Map ↔ Treemap navigation** — Bidirectional links between map and treemap views

### Fixed
- **Job inflation for small countries** — Heuristic fallback job counts now scale proportionally to each country's real workforce size
- **Pay data not country-specific** — Added wage level indices (Eurostat earn_ses_annual) so pay reflects real country wage levels (e.g., Bulgaria ~€12K, Luxembourg ~€65K)
- **Eurostat earnings key mismatch** — `fetch_eurostat.py` saved as `"earnings_annual"` but CSV builder read `"earnings"` — fixed
- **Double ×2080 conversion** — Removed duplicate hourly-to-annual pay conversion in fetch script

### Changed
- `fetch_eurostat.py` — Expanded to fetch all 27 EU country codes; fixed earnings storage key
- `make_csv_eu.py` — Dynamic region processing with job scaling and wage level indices
- `build_site_data.py` — Generates per-country JSON files and `data_summary.json` with weighted averages
- `index.html` — Region selector with all 27 countries; dynamic data loading; map navigation link
- `i18n/en.json` and `i18n/es.json` — Added translation keys for all 27 EU member states

## [1.1.0] — 2026-03-20

### Added
- **Mobile-responsive layout** — Treemap categories stack vertically on small screens (<768px)
- **Enhanced label visibility** — Largest job cells in each category now prioritize title display
- **Dynamic canvas scaling** — Treemap height adjusts to fit vertical stacking on mobile

## [1.0.0] — 2026-03-19

### Added
- **436 ISCO-08 occupations** scraped from the official ESCO taxonomy API
- **Real Eurostat 2023 census data** — 198M total EU27 employment figures
- **AI exposure scoring** — Gemini 3.1 Flash-Lite scores (0–10) for every occupation
- **24-language support** — Full UI translation with official ESCO job titles
- **19 sector domain grouping** — Treemap organized by industry (Healthcare, Technology, Construction, etc.)
- **Real-time search** — Filter by job title or 4-digit ISCO code with visual highlighting
- **Methodology disclaimer** — Transparent data sourcing note in all languages
- **GitHub Pages deployment** — Auto-deploy via Actions workflow
- **Security hardening** — API keys moved to `.env`, `.env.example` template provided

### Changed
- Forked from [karpathy/jobs](https://github.com/karpathy/jobs) (US BLS data)
- Replaced US BLS scraper/parser with EU ESCO/ISCO-08 pipeline
- `score.py` refactored for Gemini API with rate-limit handling and UTF-8 support
- `build_site_data.py` now computes sector categories from ISCO 2-digit codes
- `index.html` rewritten for EU terminology (€, ESCO, ISCO codes, multilingual header)
- Currency display changed from USD ($) to EUR (€)

### Removed
- Original US BLS scraper, parser, and data files (moved to `.archive/`)
- Hardcoded API keys from source files

## [0.0.0] — 2024-xx-xx (Original)

Initial release by [Andrej Karpathy](https://github.com/karpathy/jobs) — US BLS occupational data with AI exposure treemap.
