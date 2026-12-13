# Tech Stack

## Data Collection & Processing

| Technology | Purpose |
|:--|:--|
| **Python 3.11 / 3.13** | All backend scripts (scraping, parsing, scoring, PPP fetch, i18n, build) |
| **ESCO REST API** | Source for 436 ISCO-08 Unit Group occupation data |
| **Eurostat API** | Official EU-27 LFS employment, SES earnings, and `prc_ppp_ind` 2024 Price Level Indices |
| **Google Gemini 3.5 Flash-Lite** | AI exposure scoring (436/436) and 24-language i18n translation via `google-genai` SDK |
| **python-dotenv** | Secure environment variable management |

## Frontend

| Technology | Purpose |
|:--|:--|
| **Zero-Build Native ES Modules** | Modular Vanilla JS (`site/js/*.js`) + shared CSS (`site/css/*.css`) with zero bundlers or external CDNs |
| **Unified v3.0 App Shell** | Single-row sticky header, Popover Tools menu, native `<dialog>` `⌘K` Command Palette, and mobile PWA bottom bar (`site/js/shell.js`) |
| **Canvas API (2D)** | Squarified treemap rendering, 2D Scatter Matrix quadrant engine, and Dual Social Card / Story PNG Studio (`1200×630` & `1080×1920`) |
| **Accessible Sortable Table + Export** | WAI-ARIA `aria-sort` + `Intl.Collator` table view with 1-click RFC 4180 CSV & JSON export (`site/js/table-view.js`) |
| **EU Relocation PPP Simulator** | Official Eurostat 2024 PLI × 436 × 27 salary matrix (`site/ppp.html`, `site/js/ppp.js`) with SVG Europe choropleth map |
| **Personal AI Career Coach v2** | Semantic occupation matcher, WEF 3-step reskilling roadmap, 2 EU career pivots, and Dual Card Exporter (`site/js/coach.js`) |
| **Country Compare & Embed Modals** | Dual-country benchmark dashboard and live `<iframe />` widget generator (`site/js/modals.js`, `site/embed.html`) |
| **WEF 2027–2032 Interactive Dossier** | Hybrid scrollytelling (`site/report-2032.html`), CSS scroll-driven animations, SVG Sankey & Career Pivot Simulator, 24-language i18n |
| **PWA Service Worker** | Offline App Shell precaching and stale-while-revalidate JSON caching (`site/sw.js`, `site/manifest.json`) |
| **Theme Engine** | Light/Dark theme switching via CSS Custom Properties (`color-scheme`) and adaptive Canvas |
| **Custom i18n Engine** | 24 official EU language JSON dictionaries with 100% UI key parity (`site/i18n/*.json`) |
| **Umami Analytics (Zero-Cookie)** | Privacy-respecting, cookieless analytics via `stats.alexandrucruceanu.com` (zero Google cookies, no consent popup) |

## Infrastructure

| Technology | Purpose |
|:--|:--|
| **Docker (Multi-Stage)** | `python:3.11-slim` data builder → hardened `nginx:alpine` static runtime |
| **Hardened Nginx** | Explicit security headers (`CSP`, `HSTS`, `X-Content-Type-Options`, `Referrer-Policy`, `Permissions-Policy`) across every location block |
| **Self-Hosted Debian NUC** | Sovereign deployment via `scripts/deploy.sh` (`eu_jobs_app`, port `3050:80`) behind `https://eu-jobs.alexandrucruceanu.com` |
| **Git & GitHub** | Version control (`alexandrucruceanu/EU-jobs`) |

## Data Standards

| Standard | Usage |
|:--|:--|
| **ISCO-08** | International Standard Classification of Occupations (4-digit codes) |
| **ESCO** | European Skills, Competences, Qualifications and Occupations framework |
| **Eurostat `prc_ppp_ind`** | Purchasing Power Parities & Household Price Level Indices (`PLI_EU27_2020`, 2024) |
| **NACE Rev. 2** | EU statistical classification of economic activities (via Eurostat) |

## File Formats

| Format | Files |
|:--|:--|
| JSON | `site/data*.json`, `site/data_ppp.json`, `site/data_pay_matrix.json`, `data/json/*.json`, `site/i18n/**/*.json` |
| CSV | `data/csv/occupations_*.csv` |
| Markdown | `prompt.md`, `pages/*.md`, `docs/*.md` |
| HTML | `site/index.html`, `site/ppp.html`, `site/map.html`, `site/report-2032.html`, `site/embed.html` |
| CSS | `site/css/tokens.css`, `site/css/shell.css`, `site/css/explorer.css` |
| JS | `site/js/*.js` (ES Modules), `site/shared.js` (SW registration & localized quotes), `site/sw.js` (PWA Service Worker) |
| XML / Manifest | `site/sitemap.xml`, `site/manifest.json`, `site/robots.txt` |

