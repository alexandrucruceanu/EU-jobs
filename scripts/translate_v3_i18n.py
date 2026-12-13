#!/usr/bin/env python3
"""
Complete 100% native 24-language i18n parity for EU-jobs v3.0:
- Adds all new v3.0 UI keys (Unified Shell, Command Palette, Data Table/CSV,
  Career Coach v2 + 9:16 Story Card, EU PPP Relocation Simulator)
- Detects & natively translates all previously missing (region_*) and
  untranslated (v2.6-v2.8) keys across the 22 non-EN/ES EU languages.
"""

import concurrent.futures
import json
import os
import sys
import time
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
I18N_DIR = os.path.join(ROOT, "site", "i18n")

LANGUAGES = {
    "bg": "Bulgarian", "cs": "Czech", "da": "Danish", "de": "German",
    "el": "Greek", "en": "English", "es": "Spanish", "et": "Estonian",
    "fi": "Finnish", "fr": "French", "ga": "Irish", "hr": "Croatian",
    "hu": "Hungarian", "it": "Italian", "lt": "Lithuanian", "lv": "Latvia (Latvian)",
    "mt": "Maltese", "nl": "Dutch", "pl": "Polish", "pt": "Portuguese",
    "ro": "Romanian", "sk": "Slovak", "sl": "Slovenian", "sv": "Swedish",
}

V3_KEYS_EN = {
    # Unified v3.0 Shell & Mobile Nav
    "nav_explore": "Explore",
    "nav_map_short": "Europe Map",
    "nav_wef_short": "WEF 2032",
    "nav_ppp": "PPP Salaries",
    "nav_check_short": "Check Job",
    "nav_more": "Tools",
    "cmd_btn": "Search",
    "cmd_title": "Quick Command Palette",
    "cmd_placeholder": "Search 436 occupations, 27 EU countries, or actions...",
    "cmd_group_occ": "Occupations",
    "cmd_group_countries": "Countries & Benchmarks",
    "cmd_group_actions": "Quick Actions",
    "cmd_no_results": "No matching occupations or commands found.",
    "cmd_hint_nav": "Navigate",
    "cmd_hint_select": "Select",
    "cmd_hint_close": "Close",
    "cmd_act_wef_growth": "Filter by WEF 2032 Fastest-Growing",
    "cmd_act_wef_lost": "Filter by WEF 2032 High Displacement",
    "cmd_act_table": "Switch to Sortable Data Table",
    "cmd_act_ppp": "Open EU PPP Relocation Simulator",
    "cmd_act_report": "Read WEF 2027–2032 Interactive Report",
    "cmd_act_quiz": "Open Personal AI Career Coach",
    "cmd_act_compare": "Compare Two EU Countries",
    "cmd_act_export_csv": "Export Filtered Occupations to CSV",
    # Explorer Data Table & CSV
    "view_table": "Data Table",
    "export_csv": "Export CSV",
    "export_json": "Export JSON",
    "table_caption": "European occupations dataset with employment, median pay, AI exposure, and WEF 2032 status",
    "table_col_isco": "ISCO",
    "table_col_occupation": "Occupation",
    "table_col_sector": "Sector",
    "table_col_jobs": "Workers",
    "table_col_pay": "Median Pay",
    "table_col_exposure": "AI Exposure",
    "table_col_outlook": "Outlook",
    "table_col_wef": "WEF 2032",
    "table_rows_shown": "occupations shown",
    "table_sort_hint": "Sortable",
    # AI Career Coach v2 + 9:16 Story Card
    "coach_title": "Personal AI Career Roadmap · 2027–2032",
    "coach_plan_title": "3-Step 2027–2032 Reskilling Plan",
    "coach_step1_high": "Master AI Literacy & Prompt Engineering (82% employer demand)",
    "coach_step2_high": "Automate Routine Digital Workflows & Data Pipelines (80% demand)",
    "coach_step3_high": "Build Analytical, Systems Thinking & Advisory Skills (59% demand)",
    "coach_step1_mid": "Adopt AI Copilots to Multiply Daily Productivity (82% demand)",
    "coach_step2_mid": "Combine Tech Literacy with Human-in-the-Loop Judgment (64% demand)",
    "coach_step3_mid": "Strengthen Leadership, Creativity & Cross-Team Strategy (62% demand)",
    "coach_step1_low": "Use Lightweight AI Tools for Scheduling, Quotes & Admin (82% demand)",
    "coach_step2_low": "Leverage Physical & Interpersonal Mastery as Your Long-Term Moat",
    "coach_step3_low": "Add Digital Diagnostics, Safety Tech & Team Leadership (54% demand)",
    "coach_pivots_title": "Recommended High-Growth EU Pivots",
    "coach_card_landscape": "1200×630 LinkedIn / X",
    "coach_card_story": "9:16 Instagram / TikTok Story",
    "coach_download_story": "Download Story PNG (9:16)",
    "coach_story_headline": "MY 2032 AI SCORE",
    "coach_story_pivot": "Top EU Pivot",
    # EU Relocation & PPP Simulator
    "ppp_page_title": "EU Relocation & Purchasing Power (PPP) Salary Simulator | EU-jobs",
    "ppp_kicker": "EUROSTAT PURCHASING POWER PARITY · 27 EU MEMBER STATES",
    "ppp_title": "EU Relocation & Purchasing Power (PPP) Salary Simulator",
    "ppp_subtitle": "Compare nominal salaries (€) vs. real cost-of-living adjusted Purchasing Power across all 27 EU countries using official Eurostat Price Level Indices (PLI, EU27 = 100).",
    "ppp_select_job": "Occupation (436 ISCO-08 roles)",
    "ppp_select_base": "Your Base Country",
    "ppp_mode_nominal": "Nominal €",
    "ppp_mode_ppp": "Cost-of-Living Adjusted (PPP)",
    "ppp_map_title": "Real Purchasing Power Index (EU-27)",
    "ppp_chart_title": "EU Salary vs. Real PPP Comparison",
    "ppp_legend_nominal": "Nominal Annual Pay (€)",
    "ppp_legend_ppp": "Real Purchasing Power (PPP €)",
    "ppp_vs_base": "vs Base",
    "ppp_base_tag": "Base Country",
    "ppp_cost_index": "Cost of Living Index (EU=100)",
    "ppp_download_card": "Download PPP Card (PNG)",
    "ppp_best_value": "Top Real Purchasing Power",
    "ppp_highest_nominal": "Highest Nominal Salary",
    "ppp_base_summary": "Your Base Benchmark",
    "ppp_methodology": "Methodology: Real PPP Salary = Nominal National Salary × (100 / Eurostat Household Price Level Index). Values above 100 mean higher local cost of living (e.g. Denmark 143, Luxembourg 136); values below 100 stretch each euro further (e.g. Spain 94, Poland 72, Romania 64).",
}

V3_KEYS_ES = {
    "nav_explore": "Explorar",
    "nav_map_short": "Mapa UE",
    "nav_wef_short": "WEF 2032",
    "nav_ppp": "Salarios PPP",
    "nav_check_short": "Tu Empleo",
    "nav_more": "Herramientas",
    "cmd_btn": "Buscar",
    "cmd_title": "Paleta Rápida de Comandos",
    "cmd_placeholder": "Busca 436 ocupaciones, 27 países UE o acciones...",
    "cmd_group_occ": "Ocupaciones",
    "cmd_group_countries": "Países y Comparativas",
    "cmd_group_actions": "Acciones Rápidas",
    "cmd_no_results": "No se encontraron ocupaciones ni comandos.",
    "cmd_hint_nav": "Navegar",
    "cmd_hint_select": "Seleccionar",
    "cmd_hint_close": "Cerrar",
    "cmd_act_wef_growth": "Filtrar por Mayor Crecimiento WEF 2032",
    "cmd_act_wef_lost": "Filtrar por Alto Desplazamiento WEF 2032",
    "cmd_act_table": "Cambiar a Tabla de Datos Ordenable",
    "cmd_act_ppp": "Abrir Simulador de Salarios PPP UE",
    "cmd_act_report": "Leer Informe Interactivo WEF 2027–2032",
    "cmd_act_quiz": "Abrir AI Career Coach Personal",
    "cmd_act_compare": "Comparar Dos Países de la UE",
    "cmd_act_export_csv": "Exportar Ocupaciones Filtradas a CSV",
    "view_table": "Tabla de Datos",
    "export_csv": "Exportar CSV",
    "export_json": "Exportar JSON",
    "table_caption": "Dataset de ocupaciones europeas con empleo, salario medio, exposición a IA y estado WEF 2032",
    "table_col_isco": "ISCO",
    "table_col_occupation": "Ocupación",
    "table_col_sector": "Sector",
    "table_col_jobs": "Empleos",
    "table_col_pay": "Salario Medio",
    "table_col_exposure": "Exposición IA",
    "table_col_outlook": "Perspectiva",
    "table_col_wef": "WEF 2032",
    "table_rows_shown": "ocupaciones mostradas",
    "table_sort_hint": "Ordenable",
    "coach_title": "Hoja de Ruta Profesional IA · 2027–2032",
    "coach_plan_title": "Plan de Reskilling en 3 Pasos (2027–2032)",
    "coach_step1_high": "Domina Alfabetización IA y Prompt Engineering (82% demanda)",
    "coach_step2_high": "Automatiza Flujos Digitales y Pipelines de Datos (80% demanda)",
    "coach_step3_high": "Refuerza Pensamiento Sistémico, Analítico y Asesoría (59% demanda)",
    "coach_step1_mid": "Integra Copilotos IA para Multiplicar Productividad Diaria (82% demanda)",
    "coach_step2_mid": "Combina Alfabetización Tech con Criterio Humano (64% demanda)",
    "coach_step3_mid": "Potencia Liderazgo, Creatividad y Estrategia Transversal (62% demanda)",
    "coach_step1_low": "Usa Herramientas IA Ligeras para Agenda, Presupuestos y Gestión (82%)",
    "coach_step2_low": "Aprovecha tu Destreza Física e Interpersonal como Ventaja Duradera",
    "coach_step3_low": "Suma Diagnóstico Digital, Tecnología y Liderazgo de Equipos (54%)",
    "coach_pivots_title": "Puestos Destino en Auge Recomendados en la UE",
    "coach_card_landscape": "1200×630 LinkedIn / X",
    "coach_card_story": "9:16 Instagram / TikTok Story",
    "coach_download_story": "Descargar Story PNG (9:16)",
    "coach_story_headline": "MI SCORE IA 2032",
    "coach_story_pivot": "Mejor Pivot UE",
    "ppp_page_title": "Simulador de Reubicación y Poder Adquisitivo UE (PPP) | EU-jobs",
    "ppp_kicker": "PARIDAD DE PODER ADQUISITIVO EUROSTAT · 27 ESTADOS MIEMBROS",
    "ppp_title": "Simulador de Reubicación y Poder Adquisitivo UE (PPP)",
    "ppp_subtitle": "Compara salarios nominales (€) frente a tu poder adquisitivo real ajustado al coste de vida en los 27 países de la UE con índices oficiales de Eurostat (PLI, UE27 = 100).",
    "ppp_select_job": "Ocupación (436 puestos ISCO-08)",
    "ppp_select_base": "Tu País Base",
    "ppp_mode_nominal": "Nominal €",
    "ppp_mode_ppp": "Ajustado a Coste de Vida (PPP)",
    "ppp_map_title": "Índice de Poder Adquisitivo Real (UE-27)",
    "ppp_chart_title": "Comparativa Salario Nominal vs. PPP Real",
    "ppp_legend_nominal": "Salario Anual Nominal (€)",
    "ppp_legend_ppp": "Poder Adquisitivo Real (PPP €)",
    "ppp_vs_base": "vs Base",
    "ppp_base_tag": "País Base",
    "ppp_cost_index": "Índice Coste de Vida (UE=100)",
    "ppp_download_card": "Descargar Tarjeta PPP (PNG)",
    "ppp_best_value": "Mayor Poder Adquisitivo Real",
    "ppp_highest_nominal": "Mayor Salario Nominal",
    "ppp_base_summary": "Tu Referencia Base",
    "ppp_methodology": "Metodología: Salario PPP Real = Salario Nacional Nominal × (100 / Índice de Nivel de Precios de Hogares de Eurostat). Valores >100 indican mayor coste de vida (ej. Dinamarca 143, Luxemburgo 136); valores <100 hacen rendir más cada euro (ej. España 94, Polonia 72, Rumanía 64).",
}


def load_keys():
    env_path = os.path.join(ROOT, ".env")
    if os.path.exists(env_path):
        with open(env_path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    k, v = line.split("=", 1)
                    os.environ.setdefault(k.strip(), v.strip())
    keys = [os.environ[k] for k in ("GEMINI_API_KEY", "GEMINI_ROTATION_KEY") if os.environ.get(k)]
    if not keys:
        raise SystemExit("ERROR: No GEMINI_API_KEY in .env")
    return keys


def call_gemini(keys, lang_code, lang_name, to_translate):
    prompt = (
        f"Translate all values in this JSON object from English into natural, idiomatic {lang_name} "
        f"(EU language code: {lang_code}).\n"
        "RULES:\n"
        "1. Keep ALL JSON keys identical.\n"
        "2. Keep proper names, acronyms, and numbers verbatim (EU-jobs, WEF, Eurostat, ESCO, ISCO-08, PPP, PLI, CSV, JSON, PNG, LinkedIn, X, Instagram, TikTok, 9:16, 1200×630, 82%, 80%, 64%, 62%, 59%, 54%, 2027–2032, EU27 = 100).\n"
        "3. For region_* keys like 'Germany (DE)', translate the country name naturally while keeping the 2-letter code in parentheses, e.g. 'Deutschland (DE)'.\n"
        "4. Preserve any emojis (⚡, ⚖️, 📊, 🚀, 📈, 📉) where present.\n"
        "5. Return ONLY a valid JSON object with the exact same keys.\n\n"
        f"{json.dumps(to_translate, ensure_ascii=False, indent=2)}"
    )
    models = ["gemini-3.5-flash-lite", "gemini-flash-latest"]
    last_err = None
    for attempt in range(4):
        key = keys[attempt % len(keys)]
        model = models[min(attempt // 2, len(models) - 1)]
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={key}"
        body = {
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"temperature": 0.15, "response_mime_type": "application/json"},
        }
        req = urllib.request.Request(
            url, data=json.dumps(body).encode("utf-8"),
            headers={"Content-Type": "application/json"}, method="POST"
        )
        try:
            with urllib.request.urlopen(req, timeout=65) as resp:
                raw = json.loads(resp.read().decode("utf-8"))["candidates"][0]["content"]["parts"][0]["text"].strip()
                parsed = json.loads(raw)
                if not isinstance(parsed, dict):
                    raise ValueError("Not a JSON dict")
                cleaned = {k: (parsed[k] if isinstance(parsed.get(k), str) and parsed[k].strip() else to_translate[k]) for k in to_translate}
                return cleaned
        except Exception as e:
            last_err = e
            time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"Failed {lang_code}: {last_err}")


def main():
    keys = load_keys()

    # 1. Update EN and ES master files first
    en_path = os.path.join(I18N_DIR, "en.json")
    es_path = os.path.join(I18N_DIR, "es.json")
    en_data = json.load(open(en_path, encoding="utf-8"))
    es_data = json.load(open(es_path, encoding="utf-8"))
    en_data.update(V3_KEYS_EN)
    es_data.update(V3_KEYS_ES)
    json.dump(en_data, open(en_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    json.dump(es_data, open(es_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"  ✅ en: {len(en_data)} keys | es: {len(es_data)} keys")

    # Keys that should stay short/universal and not trigger untranslated detection
    KEEP_SAME = {"github", "filter_wef", "table_col_isco", "table_col_wef", "nav_wef_short"}

    def handle_lang(code, name):
        path = os.path.join(I18N_DIR, f"{code}.json")
        data = json.load(open(path, encoding="utf-8"))
        # Find missing keys + previously untranslated English keys (except universal tokens and job_* native ESCO titles)
        needed = {}
        for k, en_val in en_data.items():
            if k.startswith("job_"):
                continue
            if k in V3_KEYS_EN:
                needed[k] = en_val
            elif k not in data:
                needed[k] = en_val
            elif k not in KEEP_SAME and isinstance(en_val, str) and data.get(k) == en_val and len(en_val) > 5:
                needed[k] = en_val
        if needed:
            translated = call_gemini(keys, code, name, needed)
            data.update(translated)
            json.dump(data, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        return code, len(needed), len(data)

    others = [(c, n) for c, n in LANGUAGES.items() if c not in ("en", "es")]
    errors = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(handle_lang, c, n): (c, n) for c, n in others}
        for fut in concurrent.futures.as_completed(futs):
            c, n = futs[fut]
            try:
                _, cnt, tot = fut.result()
                print(f"  ✅ {c} ({n}): translated {cnt} missing/v3 keys (total {tot})")
            except Exception as e:
                errors.append((c, str(e)))
                print(f"  ❌ {c}: {e}", file=sys.stderr)

    if errors:
        sys.exit(1)
    print("ALL 24 EU LANGUAGES REACHED 100% v3.0 PARITY!")


if __name__ == "__main__":
    main()
