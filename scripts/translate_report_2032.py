#!/usr/bin/env python3
"""
Generate native translations across all 24 official EU languages for:
1. Main app WEF 2032 navigation & Treemap filter keys -> site/i18n/<lang>.json
2. Full WEF 2027-2032 Interactive Report article -> site/i18n/report2032/<lang>.json

Uses zero-dependency urllib + Gemini REST API (gemini-3.5-flash-lite with
automatic fallback to gemini-flash-latest and key rotation).
"""

import concurrent.futures
import json
import os
import sys
import time
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
I18N_DIR = os.path.join(ROOT, "site", "i18n")
REPORT_I18N_DIR = os.path.join(I18N_DIR, "report2032")

LANGUAGES = {
    "bg": "Bulgarian",
    "cs": "Czech",
    "da": "Danish",
    "de": "German",
    "el": "Greek",
    "en": "English",
    "es": "Spanish",
    "et": "Estonian",
    "fi": "Finnish",
    "fr": "French",
    "ga": "Irish",
    "hr": "Croatian",
    "hu": "Hungarian",
    "it": "Italian",
    "lt": "Lithuanian",
    "lv": "Latvian",
    "mt": "Maltese",
    "nl": "Dutch",
    "pl": "Polish",
    "pt": "Portuguese",
    "ro": "Romanian",
    "sk": "Slovak",
    "sl": "Slovenian",
    "sv": "Swedish",
}

MAIN_APP_EN = {
    "nav_wef_report": "📊 WEF 2032 Report",
    "filter_wef": "WEF 2032",
    "filter_wef_all": "All Occupations",
    "filter_wef_any": "All WEF 2032 Listed (30)",
    "filter_wef_growth": "🚀 Fastest-Growing (%)",
    "filter_wef_volume": "📈 Most Jobs Added (Vol.)",
    "filter_wef_lost": "📉 Most Jobs Lost (Vol.)",
    "wef_badge_growth": "WEF 2032 · Fastest-Growing",
    "wef_badge_volume": "WEF 2032 · High Volume Growth",
    "wef_badge_lost": "WEF 2032 · High Displacement",
    "wef_read_report": "Read WEF 2027–2032 Interactive Report →",
}

MAIN_APP_ES = {
    "nav_wef_report": "📊 Informe WEF 2032",
    "filter_wef": "WEF 2032",
    "filter_wef_all": "Todas las ocupaciones",
    "filter_wef_any": "Todas las del WEF 2032 (30)",
    "filter_wef_growth": "🚀 Mayor crecimiento (%)",
    "filter_wef_volume": "📈 Más empleo neto (Vol.)",
    "filter_wef_lost": "📉 Mayor pérdida neta",
    "wef_badge_growth": "WEF 2032 · Mayor crecimiento",
    "wef_badge_volume": "WEF 2032 · Alto volumen neto",
    "wef_badge_lost": "WEF 2032 · Alto desplazamiento",
    "wef_read_report": "Leer Informe Interactivo WEF 2027–2032 →",
}

REPORT_EN = {
    "page_title": "WEF Future of Jobs 2027–2032 × EU-jobs Interactive Report",
    "skip_to_content": "Skip to main content",
    "nav_treemap": "Treemap",
    "nav_matrix": "Scatter Matrix",
    "nav_map": "Map",
    "nav_report": "WEF 2032 Report",
    "nav_quiz": "Check Your Job",
    "export_png": "Export Infographic",
    "share_btn": "Share",
    "copied": "Link copied!",
    "region_aria": "Select EU country or aggregate",
    "lang_aria": "Select language",
    "hero_kicker": "SPECIAL INTERACTIVE DOSSIER · WEF 2027–2032 × EUROSTAT EU-27",
    "hero_title": "The Future of Jobs 2027–2032: AI, Churn & Europe's Workforce",
    "hero_subtitle": "An interactive breakdown of the World Economic Forum's 6th Future of Jobs Report (2027–2032) cross-referenced live against 198 million European workers across all 27 EU member states.",
    "meta_source": "WEF Future of Jobs Report 2027",
    "meta_sample": "1,500+ Employers · 24M+ Workers · 55 Economies",
    "meta_cross": "Live Eurostat & ESCO Cross-Analysis",
    "kpi_ai_label": "Roles Integrating AI",
    "kpi_ai_sub": "Employers expect AI deployment across 79% of job roles by 2032",
    "kpi_reskill_label": "Workforce Reskilling",
    "kpi_reskill_sub": "64 in 100 workers need retraining; 14 in 100 risk being left behind",
    "kpi_net_label": "Net Global Jobs",
    "kpi_net_sub": "+217M created (15%) vs −128M displaced (9%) → +6% net shift",
    "kpi_erosion_label": "Skill Erosion Paradox",
    "kpi_erosion_sub": "53% warn of AI skill erosion, yet only 29% actively mitigate it",
    "scroll_section_title": "Four Structural Forces Reshaping Work by 2032",
    "scroll_section_sub": "Scroll through the chapters—or click any chapter card—to animate the interactive data stage on the right.",
    "stage_label": "INTERACTIVE DATA STAGE",
    "ch1_tag": "01 · GLOBAL CHURN",
    "ch1_title": "The +89M Net Expansion Hides Massive Structural Churn",
    "ch1_body": "Between 2027 and 2032, employers project 217 million new roles (15% of covered employment) while 128 million legacy roles are displaced (9%). Job creation outpaces losses by 89 million—but transitions rarely happen within the same desk. Rather than mass layoffs alone, 59% of companies plan to redesign roles and 50% will reassign staff internally, while 17% expect net headcount cuts in redundant functions.",
    "ch1_pill1": "+217M Created",
    "ch1_pill2": "−128M Displaced",
    "ch1_pill3": "59% Redesign Roles",
    "ch2_tag": "02 · THE EU-27 PARADOX",
    "ch2_title": "High AI Exposure (8.0/10) Splits Europe into Two Opposite Worlds",
    "ch2_body": "Crossing WEF's global lists with EU-jobs' Eurostat & ESCO data uncovers a striking bifurcation. Both the Top 10 declining clerical roles (8.0/10 AI exposure) and the fastest-growing tech roles (8.1/10 AI exposure) sit at identical AI exposure—yet face opposite economic futures: automation replaces routine digital processing, while augmenting AI, security, and automation specialists. Meanwhile, net volume growth is powered by physical care, construction, and logistics roles averaging just 3.2/10 exposure.",
    "ch2_pill1": "8.0/10 Clerical Risk",
    "ch2_pill2": "8.1/10 Tech Boom",
    "ch2_pill3": "3.2/10 Physical Moat",
    "ch3_tag": "03 · THE 1-IN-7 TRAP",
    "ch3_title": "64% Must Reskill, 14% Risk Being Left Behind—and Skills Are Eroding",
    "ch3_body": "Roughly 40% of core workplace skills will transform by 2032. Employers estimate 64 out of every 100 workers will need substantial upskilling or reskilling, yet 14 out of 100—one in seven workers—are unlikely to receive training support. Compounding this gap is the Skill Erosion Paradox: 53% of organizations fear over-reliance on AI will erode independent human judgment, but only 29% have frameworks to prevent it.",
    "ch3_pill1": "40% Skills Change",
    "ch3_pill2": "14 in 100 Left Behind",
    "ch3_pill3": "53% vs 29% Erosion Gap",
    "ch4_tag": "04 · SKILLS & TECH SHIFT",
    "ch4_title": "AI Literacy Hits 82% While Traditional Coding Fragments",
    "ch4_body": "AI literacy has vaulted to the #1 rising capability globally (82% of employers, already core for 53% in 2027), followed closely by AI, automation & data application (80%) and cybersecurity (68%). Yet the shift is not purely technical: agility & resilience (63%), creative thinking (62%), and systems thinking (59%) dominate employer priorities—while routine Web Developers (−22%) and Software Testers (−16%) face automated compression.",
    "ch4_pill1": "82% AI Literacy",
    "ch4_pill2": "Web Devs −22%",
    "ch4_pill3": "Security +44%",
    "stage_sankey_title": "Global Labor Flow 2027–2032",
    "stage_sankey_created": "+217M Created (15%)",
    "stage_sankey_displaced": "−128M Displaced (9%)",
    "stage_sankey_net": "+89M Net Growth (+6%)",
    "stage_corp_redesign": "59% Redesign roles",
    "stage_corp_reassign": "50% Reassign internally",
    "stage_corp_reduce": "17% Expect net cuts",
    "stage_paradox_title": "WEF 2032 Lists × Live {region} Data",
    "stage_paradox_sub": "Workers, median pay, and Gemini AI exposure recalculated live for the selected region.",
    "cluster_lost": "WEF Top 10 Lost (Clerical & Retail)",
    "cluster_growth": "WEF Fastest-Growing (AI, Security, Math)",
    "cluster_volume": "WEF Top 10 Volume (Care, Trades, Logistics)",
    "workers_label": "workers",
    "ai_exp_short": "AI Exp",
    "median_pay_short": "Median pay",
    "stage_waffle_title": "Out of Every 100 Workers by 2032",
    "waffle_btn_reskill": "Reskilling Gap (64 / 14)",
    "waffle_btn_erosion": "Skill Erosion (53 vs 29)",
    "waffle_legend_stable": "36 Stable / No retraining needed",
    "waffle_legend_trained": "50 Reskilled with support",
    "waffle_legend_behind": "14 Risk being left behind (1 in 7)",
    "erosion_bar_risk": "53% Recognize AI Skill Erosion Risk",
    "erosion_bar_act": "29% Actively Implementing Mitigation",
    "erosion_gap_note": "24-point governance gap between recognizing AI dependency risk and protecting human expertise.",
    "stage_skills_title": "Top Rising Skills 2027–2032 (% Employers)",
    "shifts_title": "Job Market Shifts 2027–2032: All 30 WEF Roles in {region}",
    "shifts_sub": "Explore every occupation ranked by the WEF report paired with real Eurostat employment, national median pay, and EU-jobs AI exposure. Click any row to inspect it directly in the Treemap.",
    "tab_growth": "Fastest-Growing (%)",
    "tab_volume": "Most Jobs Added (Volume)",
    "tab_lost": "Most Jobs Lost (Volume)",
    "btn_open_wef_treemap": "Open WEF 2032 Filter in Treemap ↗",
    "col_rank": "#",
    "col_role": "WEF Role & Mapped EU ISCO-08",
    "col_wef_signal": "WEF Signal",
    "col_eu_jobs": "Jobs ({region})",
    "col_eu_pay": "Median Pay",
    "col_ai_exp": "AI Exposure",
    "col_action": "Treemap",
    "inspect_btn": "Inspect ↗",
    "signal_fast_growth": "High % Growth",
    "signal_net_add": "High Net Volume",
    "signal_net_loss": "High Net Decline",
    "pivot_title": "Interactive Career Pivot Simulator (Transition Pathways)",
    "pivot_sub": "Inspired by the WEF 2027 Transition Pathways framework: select a high-displacement role to visualize the bridge skills and target growing careers—with live salary uplift estimates for {region}.",
    "pivot_select_label": "Select a high-displacement role to pivot from:",
    "pivot_col_origin": "Declining Role",
    "pivot_col_bridge": "Bridge Skills (WEF 2032)",
    "pivot_col_targets": "Growing Target Roles",
    "pivot_uplift_label": "Est. Salary Uplift ({region})",
    "pivot_cta_quiz": "⚡ Run Personal AI Career Calculator",
    "skills_section_title": "Top 10 Skills on the Rise & Role Checker",
    "skills_section_sub": "Percentage of employers expecting greater use of each capability by 2032, plus an instant checker against all 30 WEF roles and 436 EU occupations.",
    "skills_filter_all": "All 10 Skills",
    "skills_filter_tech": "AI & Tech (4)",
    "skills_filter_human": "Human & Cognitive (6)",
    "checker_title": "Is Your Job on the WEF 2032 List?",
    "checker_label": "Search any job title or ISCO code",
    "checker_placeholder": "Try 'Cashier', 'Nurse', 'Accountant', 'Software', 'Data Entry'...",
    "checker_empty": "Start typing to check WEF 2032 status & live EU-jobs metrics.",
    "checker_no_match": "Not directly listed in the WEF Top 30—try the AI Career Calculator for semantic matching across all 436 EU occupations.",
    "checker_open_quiz": "Analyze in AI Calculator →",
    "takeaway_title": "Bottom Line: Reshaping Over Replacement",
    "takeaway_body": "The WEF 2027–2032 outlook confirms a dual reality: most roles will not vanish overnight, but nearly four out of five (79%) will be fundamentally reshaped by AI. Combining proactive AI literacy (82%) and workflow automation (80%) with durable human strengths—resilience, creativity, systems thinking, and leadership—is the highest-leverage career strategy for European workers over the next five years.",
    "source_note": "Sources: World Economic Forum Future of Jobs Report 2027 (Dec 2026; 2027–2032 horizon), Eurostat Labour Force & Structural Earnings Surveys, ESCO ISCO-08 Taxonomy, and EU-jobs AI Exposure Scoring.",
    "credits_karpathy": "Inspired by karpathy/jobs by Andrej Karpathy",
    "skill_1": "AI literacy",
    "skill_2": "AI, automation & data application",
    "skill_3": "Cybersecurity & networks",
    "skill_4": "Technological literacy (non-AI)",
    "skill_5": "Agility, flexibility & resilience",
    "skill_6": "Creative thinking",
    "skill_7": "Analytical & systems thinking",
    "skill_8": "Curiosity & lifelong learning",
    "skill_9": "Leadership & social influence",
    "skill_10": "Collaboration",
    "role_g1": "Security management specialists",
    "role_g2": "Process automation specialists",
    "role_g3": "AI & machine learning specialists",
    "role_g4": "Internet of things (IoT) specialists",
    "role_g5": "Data warehousing specialists",
    "role_g6": "Information security analysts",
    "role_g7": "Mathematicians, actuaries & statisticians",
    "role_g8": "Nurses",
    "role_g9": "Full stack engineers",
    "role_g10": "Big data specialists",
    "role_v1": "Agricultural workers",
    "role_v2": "Construction trades workers",
    "role_v3": "Nurses",
    "role_v4": "Gardeners, horticultural & nursery workers",
    "role_v5": "Food & beverage serving workers",
    "role_v6": "Heavy truck & bus drivers",
    "role_v7": "Social work & counselling professionals",
    "role_v8": "Health technologists & technicians",
    "role_v9": "Food processing workers",
    "role_v10": "Personal care workers",
    "role_l1": "Cashiers",
    "role_l2": "Material-recording & stock-keeping clerks",
    "role_l3": "Administrative assistants",
    "role_l4": "Customer service workers",
    "role_l5": "Accounting, bookkeeping & payroll clerks",
    "role_l6": "Shop salespersons",
    "role_l7": "Accountants & auditors",
    "role_l8": "Data entry clerks",
    "role_l9": "Bank tellers & related clerks",
    "role_l10": "Executive assistants",
    "pivot_note_accounting": "Financial rule logic transfers cleanly into automated ERP workflows, audit analytics, and data governance.",
    "pivot_note_cashier": "High-touch customer empathy and daily operations experience bridge smoothly into healthcare support and social care.",
    "pivot_note_admin": "Cross-team coordination and operational scheduling map directly to workflow automation and security/compliance ops.",
    "pivot_note_dataentry": "Structured data hygiene expertise scales directly into SQL/BI warehousing, ETL pipelines, and AI data curation.",
    "pivot_note_customer": "Communication, conflict resolution, and client empathy power human-in-the-loop AI operations and counselling roles.",
    "pivot_note_stock": "Physical inventory control and supply-chain fluency transition naturally into IoT telemetry, automation, and smart logistics.",
    "infographic_subtitle": "WEF Future of Jobs 2027–2032 × Real Eurostat Data",
    "infographic_footer": "Interactive dossier at eu-jobs.alexandrucruceanu.com/report-2032.html",
}

REPORT_ES = {
    "page_title": "Informe WEF El Futuro del Empleo 2027–2032 × EU-jobs",
    "skip_to_content": "Saltar al contenido principal",
    "nav_treemap": "Treemap",
    "nav_matrix": "Matriz 2D",
    "nav_map": "Mapa",
    "nav_report": "Informe WEF 2032",
    "nav_quiz": "Analiza tu empleo",
    "export_png": "Exportar Infografía",
    "share_btn": "Compartir",
    "copied": "¡Enlace copiado!",
    "region_aria": "Seleccionar país de la UE o agregado europeo",
    "lang_aria": "Seleccionar idioma",
    "hero_kicker": "DOSSIER INTERACTIVO ESPECIAL · WEF 2027–2032 × EUROSTAT UE-27",
    "hero_title": "El Futuro del Empleo 2027–2032: IA, Recambio y Fuerza Laboral Europea",
    "hero_subtitle": "Análisis interactivo del 6.º informe Future of Jobs del Foro Económico Mundial (2027–2032), cruzado en directo con 198 millones de trabajadores europeos en los 27 estados miembros de la UE.",
    "meta_source": "WEF Future of Jobs Report 2027",
    "meta_sample": "+1.500 empleadores · +24M trabajadores · 55 economías",
    "meta_cross": "Cruce en vivo con Eurostat y ESCO",
    "kpi_ai_label": "Roles con IA integrada",
    "kpi_ai_sub": "Las empresas prevén desplegar IA en el 79% de los puestos para 2032",
    "kpi_reskill_label": "Necesitan Reciclaje",
    "kpi_reskill_sub": "64 de cada 100 trabajadores requieren formación; 14 de cada 100 corren riesgo de quedar atrás",
    "kpi_net_label": "Saldo Neto Global",
    "kpi_net_sub": "+217M creados (15%) frente a −128M desplazados (9%) → +6% neto",
    "kpi_erosion_label": "Paradoja de Erosión",
    "kpi_erosion_sub": "El 53% teme pérdida de habilidades por IA, pero solo el 29% toma medidas",
    "scroll_section_title": "Cuatro Fuerzas Estructurales que Redefinen el Trabajo en 2032",
    "scroll_section_sub": "Haz scroll por los capítulos —o haz clic en cualquiera— para animar el escenario interactivo de la derecha.",
    "stage_label": "ESCENARIO INTERACTIVO DE DATOS",
    "ch1_tag": "01 · RECAMBIO GLOBAL",
    "ch1_title": "La expansión neta de +89M esconde una enorme rotación estructural",
    "ch1_body": "Entre 2027 y 2032, los empleadores proyectan 217 millones de nuevos empleos (15% del empleo cubierto) frente a 128 millones de puestos desplazados (9%). La creación supera a la pérdida en 89 millones, pero la transición rara vez ocurre en el mismo escritorio: el 59% de las compañías rediseñará puestos y el 50% reasignará plantilla internamente, mientras un 17% prevé recortes netos en áreas redundantes.",
    "ch1_pill1": "+217M Creados",
    "ch1_pill2": "−128M Desplazados",
    "ch1_pill3": "59% Rediseña Roles",
    "ch2_tag": "02 · LA PARADOJA UE-27",
    "ch2_title": "Una exposición IA de 8,0/10 divide a Europa en dos mundos opuestos",
    "ch2_body": "Al cruzar las listas del WEF con Eurostat y ESCO emerge una bifurcación contundente. Tanto el Top 10 de puestos administrativos en declive (8,0/10 de exposición IA) como los perfiles tecnológicos que más crecen (8,1/10) comparten idéntica exposición a la IA, pero con destinos opuestos: la automatización sustituye la rutina digital mientras potencia a especialistas en IA, seguridad y automatización. El gran volumen neto recae en cuidados, construcción y logística (3,2/10).",
    "ch2_pill1": "8,0/10 Riesgo Clerical",
    "ch2_pill2": "8,1/10 Auge Tech",
    "ch2_pill3": "3,2/10 Foso Físico",
    "ch3_tag": "03 · LA TRAMPA DEL 1 DE CADA 7",
    "ch3_title": "El 64% debe reciclarse, un 14% queda atrás y las habilidades se erosionan",
    "ch3_body": "Cerca del 40% de las competencias laborales cambiarán antes de 2032. El 64% de la plantilla mundial necesitará formación adicional, pero 14 de cada 100 trabajadores (1 de cada 7) probablemente no la recibirán. A ello se suma la Paradoja de Erosión de Habilidades: el 53% de las empresas advierte que depender de la IA debilita la pericia humana independiente, pero solo el 29% implementa marcos para mitigarlo.",
    "ch3_pill1": "40% Cambio de Skills",
    "ch3_pill2": "14 de 100 Quedan Atrás",
    "ch3_pill3": "53% vs 29% Brecha Erosión",
    "ch4_tag": "04 · BOOM DE ALFABETIZACIÓN IA",
    "ch4_title": "La alfabetización en IA alcanza el 82% mientras el código tradicional se fragmenta",
    "ch4_body": "La alfabetización en IA lidera con claridad como la habilidad más demandada (82% de los empleadores; ya esencial para el 53% en 2027), seguida de aplicación de IA, automatización y datos (80%) y ciberseguridad (68%). Sin embargo, la ventaja decisiva es híbrida: agilidad y resiliencia (63%), pensamiento creativo (62%) y pensamiento sistémico (59%) despuntan mientras perfiles rutinarios como desarrolladores web (−22%) y testers (−16%) sufren presión automatizada.",
    "ch4_pill1": "82% Alfabetización IA",
    "ch4_pill2": "Web Devs −22%",
    "ch4_pill3": "Seguridad +44%",
    "stage_sankey_title": "Flujo Laboral Global 2027–2032",
    "stage_sankey_created": "+217M Creados (15%)",
    "stage_sankey_displaced": "−128M Desplazados (9%)",
    "stage_sankey_net": "+89M Saldo Neto (+6%)",
    "stage_corp_redesign": "59% Rediseña roles",
    "stage_corp_reassign": "50% Reasigna internamente",
    "stage_corp_reduce": "17% Prevé recortes netos",
    "stage_paradox_title": "Listas WEF 2032 × Datos Reales de {region}",
    "stage_paradox_sub": "Trabajadores, salario medio y exposición IA recalculados en tiempo real para la región seleccionada.",
    "cluster_lost": "Top 10 Pérdida WEF (Clerical y Comercio)",
    "cluster_growth": "Mayor Crecimiento % WEF (IA, Seguridad, Mates)",
    "cluster_volume": "Top 10 Volumen WEF (Cuidados, Oficios, Logística)",
    "workers_label": "trabajadores",
    "ai_exp_short": "Exp. IA",
    "median_pay_short": "Salario medio",
    "stage_waffle_title": "De cada 100 trabajadores para 2032",
    "waffle_btn_reskill": "Brecha Reskilling (64 / 14)",
    "waffle_btn_erosion": "Erosión Skills (53 vs 29)",
    "waffle_legend_stable": "36 Estables / Sin reciclaje urgente",
    "waffle_legend_trained": "50 Reciclados con formación",
    "waffle_legend_behind": "14 Riesgo de quedar atrás (1 de cada 7)",
    "erosion_bar_risk": "53% Reconoce riesgo de erosión por IA",
    "erosion_bar_act": "29% Aplica medidas de mitigación",
    "erosion_gap_note": "Brecha de 24 puntos entre detectar la pérdida de autonomía humana por la IA y proteger el talento.",
    "stage_skills_title": "Top Habilidades en Auge 2027–2032 (% Empleadores)",
    "shifts_title": "Cambios del Mercado 2027–2032: Los 30 Puestos del WEF en {region}",
    "shifts_sub": "Explora cada ocupación del informe WEF junto a su empleo real de Eurostat, salario medio nacional y puntuación de exposición IA. Pulsa cualquier fila para inspeccionarla en el Treemap.",
    "tab_growth": "Mayor crecimiento (%)",
    "tab_volume": "Más empleo neto (Volumen)",
    "tab_lost": "Mayor pérdida (Volumen)",
    "btn_open_wef_treemap": "Abrir filtro WEF 2032 en el Treemap ↗",
    "col_rank": "#",
    "col_role": "Puesto WEF y Equivalente ISCO-08 UE",
    "col_wef_signal": "Señal WEF",
    "col_eu_jobs": "Empleos ({region})",
    "col_eu_pay": "Salario Medio",
    "col_ai_exp": "Exposición IA",
    "col_action": "Treemap",
    "inspect_btn": "Ver ↗",
    "signal_fast_growth": "Alto crecimiento %",
    "signal_net_add": "Alto volumen neto",
    "signal_net_loss": "Fuerte caída neta",
    "pivot_title": "Simulador Interactivo de Pivot de Carrera (Rutas de Transición)",
    "pivot_sub": "Inspirado en el marco de Rutas de Transición del WEF 2027: elige un puesto con alto desplazamiento para visualizar las competencias puente y carreras destino en auge con la mejora salarial estimada en {region}.",
    "pivot_select_label": "Elige un puesto en declive desde el que pivotar:",
    "pivot_col_origin": "Puesto en Declive",
    "pivot_col_bridge": "Competencias Puente (WEF 2032)",
    "pivot_col_targets": "Puestos Destino en Auge",
    "pivot_uplift_label": "Salto salarial estimado ({region})",
    "pivot_cta_quiz": "⚡ Abrir Calculadora Personal de Impacto IA",
    "skills_section_title": "Top 10 Habilidades en Auge y Comprobador de Puestos",
    "skills_section_sub": "Porcentaje de empleadores que esperan mayor uso de cada habilidad para 2032, más un buscador instantáneo sobre los 30 puestos WEF y las 436 ocupaciones europeas.",
    "skills_filter_all": "Todas (10)",
    "skills_filter_tech": "IA y Tecnología (4)",
    "skills_filter_human": "Humanas y Cognitivas (6)",
    "checker_title": "¿Está tu puesto en las listas del WEF 2032?",
    "checker_label": "Busca cualquier puesto o código ISCO",
    "checker_placeholder": "Prueba 'Cajero', 'Enfermería', 'Contable', 'Software', 'Datos'...",
    "checker_empty": "Empieza a escribir para consultar su estado en el WEF 2032 y métricas reales en la UE.",
    "checker_no_match": "No figura directamente en el Top 30 del WEF: prueba la Calculadora IA para emparejamiento semántico en las 436 ocupaciones europeas.",
    "checker_open_quiz": "Analizar en la Calculadora IA →",
    "takeaway_title": "Conclusión Clave: Transformación antes que Extinción",
    "takeaway_body": "El horizonte 2027–2032 del WEF confirma una doble realidad: la mayoría de los empleos no desaparecerán de golpe, pero casi cuatro de cada cinco (79%) cambiarán radicalmente con la IA. Combinar formación proactiva en alfabetización IA (82%) y automatización (80%) con fortalezas humanas —resiliencia, creatividad, pensamiento sistémico y liderazgo— es la mejor ventaja profesional para los próximos cinco años en Europa.",
    "source_note": "Fuentes: World Economic Forum Future of Jobs Report 2027 (dic. 2026; horizonte 2027–2032), Eurostat (Encuestas LFS y SES), taxonomía europea ESCO ISCO-08 y puntuación de Exposición IA de EU-jobs.",
    "credits_karpathy": "Inspirado en karpathy/jobs de Andrej Karpathy",
    "skill_1": "Alfabetización en IA",
    "skill_2": "Aplicación de IA, automatización y datos",
    "skill_3": "Ciberseguridad y redes",
    "skill_4": "Alfabetización tecnológica (no IA)",
    "skill_5": "Agilidad, flexibilidad y resiliencia",
    "skill_6": "Pensamiento creativo",
    "skill_7": "Pensamiento analítico y sistémico",
    "skill_8": "Curiosidad y aprendizaje continuo",
    "skill_9": "Liderazgo e influencia social",
    "skill_10": "Colaboración",
    "role_g1": "Especialistas en gestión de seguridad",
    "role_g2": "Especialistas en automatización de procesos",
    "role_g3": "Especialistas en IA y aprendizaje automático",
    "role_g4": "Especialistas en Internet de las Cosas (IoT)",
    "role_g5": "Especialistas en almacenamiento de datos",
    "role_g6": "Analistas de seguridad de la información",
    "role_g7": "Matemáticos, actuarios y estadísticos",
    "role_g8": "Enfermeros y profesionales de enfermería",
    "role_g9": "Ingenieros Full Stack",
    "role_g10": "Especialistas en Big Data",
    "role_v1": "Trabajadores agrícolas",
    "role_v2": "Trabajadores de la construcción",
    "role_v3": "Enfermeros y profesionales de enfermería",
    "role_v4": "Jardineros y trabajadores de viveros",
    "role_v5": "Personal de servicio de alimentos y bebidas",
    "role_v6": "Conductores de camiones pesados y autobuses",
    "role_v7": "Profesionales de trabajo social y orientación",
    "role_v8": "Tecnólogos y técnicos sanitarios",
    "role_v9": "Trabajadores de procesamiento de alimentos",
    "role_v10": "Trabajadores de cuidados personales",
    "role_l1": "Cajeros y taquilleros",
    "role_l2": "Empleados de registro de materiales y stock",
    "role_l3": "Asistentes administrativos",
    "role_l4": "Personal de atención al cliente",
    "role_l5": "Auxiliares de contabilidad y nóminas",
    "role_l6": "Dependientes y vendedores en tienda",
    "role_l7": "Contables y auditores",
    "role_l8": "Operadores de entrada de datos",
    "role_l9": "Cajeros de banco y afines",
    "role_l10": "Asistentes ejecutivos y de dirección",
    "pivot_note_accounting": "La lógica financiera y normativa se transfiere con fluidez hacia automatización ERP, analítica de auditoría y gobierno del dato.",
    "pivot_note_cashier": "La empatía en el trato diario y gestión operativa abren una vía sólida hacia técnicos sanitarios y cuidados personales.",
    "pivot_note_admin": "La coordinación transversal y organización ejecutiva encajan directamente en automatización de flujos y gestión de seguridad.",
    "pivot_note_dataentry": "El dominio de datos estructurados escala de forma directa a almacenes de datos, pipelines BI/SQL y curación de datos para IA.",
    "pivot_note_customer": "La comunicación, resolución de conflictos y empatía impulsan roles híbridos de orientación social y operaciones CX con IA.",
    "pivot_note_stock": "El control de inventarios y la cadena de suministro evolucionan de forma natural hacia telemetría IoT, automatización y logística avanzada.",
    "infographic_subtitle": "WEF El Futuro del Empleo 2027–2032 × Datos Reales Eurostat",
    "infographic_footer": "Dossier interactivo en eu-jobs.alexandrucruceanu.com/report-2032.html",
}


def load_env():
    env_path = os.path.join(ROOT, ".env")
    keys = []
    if os.path.exists(env_path):
        with open(env_path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    k, v = line.split("=", 1)
                    os.environ.setdefault(k.strip(), v.strip())
    for env_name in ("GEMINI_API_KEY", "GEMINI_ROTATION_KEY"):
        val = os.environ.get(env_name)
        if val:
            keys.append(val)
    if not keys:
        raise SystemExit("ERROR: No GEMINI_API_KEY found in .env")
    return keys


def call_gemini_translate(keys, lang_code, lang_name, payload_dict):
    prompt = (
        f"Translate all values of the following JSON object from English into natural, idiomatic {lang_name} "
        f"(official EU language code: {lang_code}).\n"
        "STRICT RULES:\n"
        "1. Keep ALL JSON keys identical and untranslated.\n"
        "2. Preserve ALL placeholders like {region} verbatim.\n"
        "3. Preserve ALL exact numbers, percentages, signs, symbols, and proper names (WEF, Eurostat, ESCO, ISCO-08, EU-jobs, Andrej Karpathy, karpathy/jobs, 79%, 64%, +89M, +217M, −128M, 53%, 29%, 82%, 80%, 68%, 40%, 14, −22%, −16%, +44%, +43%, +38%, 8.0/10, 8.1/10, 3.2/10).\n"
        "4. Preserve leading emojis/arrows (📊, 🚀, 📈, 📉, ⚡, ↗, →) exactly where they appear.\n"
        "5. Return ONLY a valid JSON object matching the exact keys.\n\n"
        f"{json.dumps(payload_dict, ensure_ascii=False, indent=2)}"
    )

    models = ["gemini-3.5-flash-lite", "gemini-flash-latest"]
    last_err = None

    for attempt in range(4):
        key = keys[attempt % len(keys)]
        model = models[min(attempt // 2, len(models) - 1)]
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={key}"
        body = {
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {
                "temperature": 0.15,
                "response_mime_type": "application/json",
            },
        }
        req = urllib.request.Request(
            url,
            data=json.dumps(body).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                raw = data["candidates"][0]["content"]["parts"][0]["text"].strip()
                parsed = json.loads(raw)
                if not isinstance(parsed, dict):
                    raise ValueError("Response is not a JSON object")
                # Fill any accidentally dropped keys with EN fallback
                missing = [k for k in payload_dict if k not in parsed or not isinstance(parsed[k], str)]
                if len(missing) > 5:
                    raise ValueError(f"Too many missing keys ({len(missing)}): {missing[:5]}")
                for k in missing:
                    parsed[k] = payload_dict[k]
                # Keep exact key set
                cleaned = {k: parsed[k] for k in payload_dict}
                return cleaned
        except Exception as e:
            last_err = e
            time.sleep(1.5 * (attempt + 1))

    raise RuntimeError(f"Failed translating {lang_code} ({lang_name}): {last_err}")


def process_language(keys, lang_code, lang_name):
    os.makedirs(REPORT_I18N_DIR, exist_ok=True)
    main_path = os.path.join(I18N_DIR, f"{lang_code}.json")
    report_path = os.path.join(REPORT_I18N_DIR, f"{lang_code}.json")

    if lang_code == "en":
        main_new = dict(MAIN_APP_EN)
        report_new = dict(REPORT_EN)
    elif lang_code == "es":
        main_new = dict(MAIN_APP_ES)
        report_new = dict(REPORT_ES)
    else:
        combined_src = {**{f"__MAIN__{k}": v for k, v in MAIN_APP_EN.items()}, **REPORT_EN}
        translated = call_gemini_translate(keys, lang_code, lang_name, combined_src)
        main_new = {k: translated[f"__MAIN__{k}"] for k in MAIN_APP_EN}
        report_new = {k: translated[k] for k in REPORT_EN}

    # Merge into site/i18n/<lang>.json
    with open(main_path, "r", encoding="utf-8") as f:
        existing_main = json.load(f)
    existing_main.update(main_new)
    with open(main_path, "w", encoding="utf-8") as f:
        json.dump(existing_main, f, ensure_ascii=False, indent=2)

    # Write site/i18n/report2032/<lang>.json
    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(report_new, f, ensure_ascii=False, indent=2)

    return lang_code, len(main_new), len(report_new)


def main():
    keys = load_env()
    print(f"Translating WEF 2032 keys across all {len(LANGUAGES)} official EU languages...")
    results = []
    errors = []

    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as executor:
        futures = {
            executor.submit(process_language, keys, code, name): (code, name)
            for code, name in LANGUAGES.items()
        }
        for fut in concurrent.futures.as_completed(futures):
            code, name = futures[fut]
            try:
                res = fut.result()
                results.append(res)
                print(f"  ✅ {code} ({name}): +{res[1]} main keys, {res[2]} report keys")
            except Exception as e:
                errors.append((code, str(e)))
                print(f"  ❌ {code} ({name}): {e}", file=sys.stderr)

    print(f"\nCompleted: {len(results)}/{len(LANGUAGES)} languages, {len(errors)} errors.")
    if errors:
        sys.exit(1)


if __name__ == "__main__":
    main()
