#!/usr/bin/env python3
"""
Add EU-jobs v3.1 (B4 Isometric Observatory Homepage + PPP Personal Salary Comparator)
keys natively across all 24 official EU languages using Gemini 3.5 Flash-Lite.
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
    "hu": "Hungarian", "it": "Italian", "lt": "Lithuanian", "lv": "Latvian",
    "mt": "Maltese", "nl": "Dutch", "pl": "Polish", "pt": "Portuguese",
    "ro": "Romanian", "sk": "Slovak", "sl": "Slovenian", "sv": "Swedish",
}

V31_EN = {
    "nav_home": "Home",
    "home_page_title": "EU-jobs — 198 Million European Jobs. One Living Map.",
    "home_kicker": "EUROPEAN LABOR OBSERVATORY · v3.1",
    "home_hero_line1": "198 Million Jobs.",
    "home_hero_line2": "One Living Map.",
    "home_hero_sub": "Explore real-time EU labor shifts, purchasing power wages, and 2032 AI forecasts across 436 ESCO occupations.",
    "home_search_placeholder": "Search any career or EU country...",
    "home_cta_explore": "Launch Explorer",
    "home_cta_coach": "Check My Job",
    "home_tele_ai": "AI Adoption by 2032",
    "home_tele_wef": "Net WEF Jobs",
    "home_tele_ppp": "Top Real PPP",
    "home_tele_hint": "Tap any EU country on the map",
    "home_portal_treemap_title": "436 Occupations Treemap",
    "home_portal_treemap_sub": "Explore sectors, pay, scatter matrix & CSV table",
    "home_portal_ppp_title": "PPP Cost-of-Living Simulator",
    "home_portal_ppp_sub": "Adjust salaries & compare real purchasing power",
    "home_portal_wef_title": "WEF 2027–2032 Dossier",
    "home_portal_wef_sub": "Global forecasts, career pivots & top rising skills",
    "home_quick_explorer": "Open in Explorer",
    "home_quick_ppp": "Simulate PPP Move",
    "home_quick_coach": "AI Career Plan",
    "home_stat_workers": "Workers",
    "home_stat_pay": "Avg Pay",
    "home_stat_ppp": "Real PPP",
    "home_stat_ai": "AI Score",
    "ppp_custom_label": "Your Current Gross Salary (€/yr, optional)",
    "ppp_custom_placeholder": "e.g. 38000 (blank = Eurostat median)",
    "ppp_needed_tag": "Equivalent to keep your lifestyle",
    "ppp_custom_banner": "Matching your €{base} lifestyle in {country} requires:",
}

V31_ES = {
    "nav_home": "Inicio",
    "home_page_title": "EU-jobs — 198 Millones de Empleos Europeos. Un Mapa Vivo.",
    "home_kicker": "OBSERVATORIO LABORAL EUROPEO · v3.1",
    "home_hero_line1": "198 Millones de Empleos.",
    "home_hero_line2": "Un Mapa Vivo.",
    "home_hero_sub": "Explora salarios ajustados a coste de vida (PPP), cambios laborales y previsiones IA 2032 en 436 profesiones de la UE.",
    "home_search_placeholder": "Busca cualquier profesión o país de la UE...",
    "home_cta_explore": "Abrir Explorador",
    "home_cta_coach": "Analizar Mi Empleo",
    "home_tele_ai": "Adopción IA en 2032",
    "home_tele_wef": "Empleos Netos WEF",
    "home_tele_ppp": "Mayor PPP Real",
    "home_tele_hint": "Toca cualquier país de la UE en el mapa",
    "home_portal_treemap_title": "Treemap de 436 Profesiones",
    "home_portal_treemap_sub": "Explora sectores, salarios, matriz IA y tabla CSV",
    "home_portal_ppp_title": "Simulador Salarial PPP",
    "home_portal_ppp_sub": "Ajusta salarios y compara poder adquisitivo real",
    "home_portal_wef_title": "Informe WEF 2027–2032",
    "home_portal_wef_sub": "Previsiones, pivotes de carrera y habilidades clave",
    "home_quick_explorer": "Ver en Explorador",
    "home_quick_ppp": "Simular Mudanza PPP",
    "home_quick_coach": "Plan de Carrera IA",
    "home_stat_workers": "Trabajadores",
    "home_stat_pay": "Salario Medio",
    "home_stat_ppp": "PPP Real",
    "home_stat_ai": "Riesgo IA",
    "ppp_custom_label": "Tu Salario Bruto Actual (€/año, opcional)",
    "ppp_custom_placeholder": "ej. 38000 (vacío = mediana Eurostat)",
    "ppp_needed_tag": "Equivalente para igualar tu nivel de vida",
    "ppp_custom_banner": "Mantener tu nivel de vida de €{base} en {country} requiere:",
}


def load_keys():
    env_path = os.path.join(ROOT, ".env")
    if os.path.exists(env_path):
        with open(env_path) as f:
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
        f"Translate all values in this JSON object from English into natural, concise, idiomatic {lang_name} "
        f"(EU language code: {lang_code}).\n"
        "RULES:\n"
        "1. Keep ALL JSON keys identical.\n"
        "2. Keep proper names, numbers, placeholders, and acronyms verbatim (EU-jobs, WEF, Eurostat, ESCO, PPP, CSV, v3.1, 198, 436, 2032, 2027–2032, {base}, {country}, €).\n"
        "3. Keep titles/labels punchy and short so they fit cleanly in UI buttons and cards.\n"
        "4. Return ONLY a valid JSON object with the exact same keys.\n\n"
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
                return {k: (parsed[k] if isinstance(parsed.get(k), str) and parsed[k].strip() else to_translate[k]) for k in to_translate}
        except Exception as e:
            last_err = e
            time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"Failed {lang_code}: {last_err}")


def main():
    keys = load_keys()
    for code, patch in (("en", V31_EN), ("es", V31_ES)):
        p = os.path.join(I18N_DIR, f"{code}.json")
        d = json.load(open(p, encoding="utf-8"))
        d.update(patch)
        json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"  OK en & es updated (+{len(V31_EN)} v3.1 keys)")

    def handle_lang(code, name):
        p = os.path.join(I18N_DIR, f"{code}.json")
        d = json.load(open(p, encoding="utf-8"))
        translated = call_gemini(keys, code, name, V31_EN)
        d.update(translated)
        json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        return code, len(translated)

    others = [(c, n) for c, n in LANGUAGES.items() if c not in ("en", "es")]
    errors = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(handle_lang, c, n): c for c, n in others}
        for fut in concurrent.futures.as_completed(futs):
            c = futs[fut]
            try:
                _, cnt = fut.result()
                print(f"  OK {c}: +{cnt} v3.1 keys")
            except Exception as e:
                errors.append((c, str(e)))
                print(f"  FAIL {c}: {e}", file=sys.stderr)
    if errors:
        sys.exit(1)
    print("ALL 24 EU LANGUAGES UPDATED FOR v3.1!")


if __name__ == "__main__":
    main()
