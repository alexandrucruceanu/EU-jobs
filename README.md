# European Job Market Visualizer

An interactive analytical platform and treemap exploring **436 ISCO-08 occupations** across all **27 EU member states**, crossing official Eurostat census employment data with LLM AI exposure scoring.

> [!NOTE]
> **Acknowledgements & Lineage**: This project is directly inspired by and builds upon the brilliant open-source work of **[Andrej Karpathy](https://github.com/karpathy)** in **[karpathy/jobs](https://github.com/karpathy/jobs)** ([karpathy.ai/jobs](https://karpathy.ai/jobs/)). We took Karpathy's original US-centric concept and treemap architecture and adapted/expanded it for the European labor market ecosystem.

🔗 **Live demo**: [https://eu-jobs.alexandrucruceanu.com](https://eu-jobs.alexandrucruceanu.com)

---

## Features

| Feature | Details |
|:--|:--|
| **Unified v3.0 App Shell & `⌘K`** | Single-row sticky header, Popover Tools menu, global `⌘K` Command Palette, and mobile PWA bottom nav |
| **436 occupations (100% scored)** | Full ISCO-08 Level 4 (Unit Groups) from the ESCO taxonomy — 436/436 scored by Gemini 3.5 Flash-Lite |
| **27 EU member states** | Per-country data with real Eurostat employment & earnings figures |
| **3 Explorer Views + CSV/JSON** | Squarified Treemap, 2D Scatter Matrix, and Accessible Sortable Data Table with 1-click CSV & JSON export |
| **EU Relocation PPP Simulator** | Compare Nominal € vs. Cost-of-Living adjusted Purchasing Power (`prc_ppp_ind`, 2024) across all 27 countries (`site/ppp.html`) |
| **WEF 2027–2032 Report** | Interactive hybrid scrollytelling dossier, Career Pivot Simulator, and WEF Treemap filter across 24 languages |
| **AI Career Coach v2 & 9:16 Story** | Personal risk score, WEF 3-step reskilling plan, 2 EU career pivots, and `1200×630` + `1080×1920` Story PNG exports |
| **AI Semantic Matcher** | Freeform job title analyzer mapping to closest ESCO standard roles |
| **Interactive map view** | Choropleth map of Europe with 4 metric layers (`site/map.html`) |
| **Country-vs-Country Benchmark** | Side-by-side comparative dashboard with KPI cards, sector wage gaps, and share cards |
| **Embeddable Widgets (`<iframe />`)** | Standalone responsive widget generator (`site/embed.html`) for external blogs and media outlets |
| **Faceted Filtering & Rankings** | Real-time filters by Sector, Education, WEF 2032 status, Min. Exposure slider, and Top 5 leaderboards |
| **ESCO Detail Drawer** | Rich profile (bottom sheet on mobile) with Gemini AI rationale, WEF status, and EU salary benchmark |
| **Dark & Light Mode** | Native theme switcher with CSS Custom Properties and adaptive Canvas rendering |
| **100% 24-Language i18n** | All 24 official EU languages with full UI parity, ESCO native titles, and localized footer quotes |
| **Zero-Cookie & Offline PWA** | Privacy-first cookieless Umami analytics (no cookie banner), Service Worker (`sw.js`), and installable `manifest.json` |


## Screenshots

The interactive treemap grouped by industry sector:

![Treemap](preview-eu-jobs.png)

## Data Pipeline

```
scrape_eu.py → process_eu.py → make_csv_eu.py → score.py → build_site_data.py
                                                              ↓
                                                         site/data.json
```

| Step | Script | Output |
|:--:|:--|:--|
| 1 | `scripts/scrape_eu.py` | Download ESCO taxonomy JSON into `raw_data/` |
| 2 | `scripts/process_eu.py` | Parse into clean Markdown (`pages/`) |
| 3 | `scripts/make_csv_eu.py` | Build structured CSV with EU-adapted stats |
| 4 | `scripts/score.py` | Generate AI exposure scores via Gemini API |
| 5 | `scripts/build_site_data.py` | Merge CSV + scores → `site/data_*.json`, `site/data_summary.json`, `site/data_pay_matrix.json` |
| 6 | `scripts/fetch_ppp.py` | Fetch live Eurostat `prc_ppp_ind` Price Level Indices → `site/data_ppp.json` |
| 7 | `scripts/translate_v3_i18n.py` | Maintain 100% 24-language EU UI parity across `site/i18n/*.json` |
| 8 | `scripts/inject_native_titles.py` | Inject official ESCO job titles per language |

## Quick Start

```bash
# Clone
git clone https://github.com/alexandrucruceanu/EU-jobs.git
cd EU-jobs

# Set up API key
cp .env.example .env
# Edit .env and add your Gemini API key (https://aistudio.google.com/apikey)

# Install dependencies
pip install google-genai python-dotenv requests

# Rebuild from scratch (optional — data files are already included)
python scripts/scrape_eu.py
python scripts/process_eu.py
python scripts/make_csv_eu.py
python scripts/score.py
python scripts/build_site_data.py

# Serve locally
python -m http.server 8000 --directory site
```

## Key Files

| File | Description |
|:--|:--|
| `occupations_eu.csv` | Structured stats: pay, education, employment, growth |
| `occupations_*.csv` | Per-country structured stats (e.g., `occupations_de.csv`) |
| `scores_eu.json` | AI exposure scores (0–10) with rationales |
| `site/data.json` | Default frontend payload (EU aggregate) |
| `site/data_*.json` | Per-country frontend payloads (e.g., `data_de.json`) |
| `site/data_summary.json` | Country-level aggregates for map view |
| `site/data_ppp.json` | Official Eurostat 2024 Price Level Indices (`prc_ppp_ind`, EU27 = 100) |
| `site/data_pay_matrix.json` | Compact 436 × 27 national salary matrix for the PPP Simulator |
| `site/index.html` + `site/js/*.js` | Modular zero-build ES Modules Explorer (Treemap, Scatter Matrix, Data Table, AI Career Coach v2) |
| `site/ppp.html` | EU Relocation & Purchasing Power (PPP) Salary Simulator |
| `site/report-2032.html` | WEF Future of Jobs 2027–2032 Interactive Dossier |
| `site/map.html` | Interactive EU-27 choropleth map view |
| `site/embed.html` | Standalone `<iframe />` embeddable widget |
| `site/i18n/*.json` | 24 language dictionaries (100% UI key parity) |
| `site/sw.js` & `site/manifest.json` | Offline-ready PWA Service Worker and installable manifest |
| `site/sitemap.xml` | Search engine indexing guide |
| `prompt.md` | Full dataset summary for LLM analysis |


## 🚀 Self-Hosted Deployment (NUC)

Este proyecto ha migrado de GitHub Pages a una infraestructura **soberana** autoalojada en un servidor NUC bajo Docker.

### Pipeline de Despliegue Autónomo
El despliegue oficial se realiza a través de **Antigravity** (este agente). Para actualizar el servidor, simplemente indica:

> "Ejecuta el despliegue de EU-jobs"

**El flujo automatizado incluye:**
1.  **Data Sync:** Construcción local de JSONs con `scripts/build_site_data.py`.
2.  **Atomic Bundle:** Empaquetado en `tar.gz` para compatibilidad Linux.
3.  **SSH/SCP:** Transferencia segura al NUC (`192.168.1.247`).
4.  **Docker Orchestration:** `docker compose up --build -d` con Nginx endurecido.
5.  **Health Check & Self-Healing:** Verificación del puerto 3050 y reinicio automático en caso de fallo.

---

## 🏗️ Stack Tecnológico (NUC)
- **Host:** NUC Server (Proxmox/Debian)
- **Puerto:** 3050 (Interno)
- **Servidor:** Nginx Alpine (Hardened Config)
- **Data Build:** Python 3.11-slim

## 🔑 Licencia

MIT — see the original [karpathy/jobs](https://github.com/karpathy/jobs) repository.
