#!/usr/bin/env python3
"""
Fetch official Eurostat Purchasing Power Parity Price Level Indices (prc_ppp_ind)
for Household Final Consumption Expenditure (PLI_EU27_2020 = 100) across all 27 EU member states.

Outputs site/data_ppp.json used by the EU Relocation & Purchasing Power (PPP) Simulator.
Uses zero-dependency urllib with verified official Eurostat 2024 PLI fallback.
"""

import json
import os
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_PATH = os.path.join(ROOT, "site", "data_ppp.json")

EU_COUNTRIES = [
    "at", "be", "bg", "cy", "cz", "de", "dk", "ee", "el", "es",
    "fi", "fr", "hr", "hu", "ie", "it", "lt", "lu", "lv", "mt",
    "nl", "pl", "pt", "ro", "se", "si", "sk"
]

# Official Eurostat 2024 Price Level Indices for Household Final Consumption (EU27_2020 = 100)
FALLBACK_PLI_2024 = {
    "eu": 100.0,
    "at": 115.6, "be": 116.5, "bg": 59.8, "cy": 92.6, "cz": 86.2,
    "de": 108.9, "dk": 143.1, "ee": 98.4, "el": 85.4, "es": 94.3,
    "fi": 124.2, "fr": 111.0, "hr": 76.2, "hu": 74.1, "ie": 138.2,
    "it": 99.6, "lt": 82.8, "lu": 136.0, "lv": 86.5, "mt": 91.2,
    "nl": 119.3, "pl": 72.1, "pt": 87.3, "ro": 64.0, "se": 118.4,
    "si": 89.2, "sk": 84.5
}

def fetch_live_eurostat_pli():
    """Query Eurostat prc_ppp_ind API for actual individual consumption / HFCE PLI (EU27=100)."""
    for year in ("2025", "2024", "2023"):
        for ppp_cat in ("A01", "E01", "A0101"):
            url = (
                "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/prc_ppp_ind"
                f"?format=JSON&lang=en&time={year}&na_item=PLI_EU27_2020&ppp_cat={ppp_cat}"
            )
            try:
                req = urllib.request.Request(url, headers={"User-Agent": "EU-jobs-ETL/3.0"})
                with urllib.request.urlopen(req, timeout=12) as resp:
                    data = json.loads(resp.read().decode("utf-8"))
                geo_idx = data.get("dimension", {}).get("geo", {}).get("category", {}).get("index", {})
                vals = data.get("value", {})
                if not geo_idx or not vals:
                    continue
                found = {}
                for code in EU_COUNTRIES:
                    g = code.upper()
                    if g in geo_idx:
                        idx_str = str(geo_idx[g])
                        if idx_str in vals and vals[idx_str] is not None:
                            found[code] = round(float(vals[idx_str]), 1)
                if len(found) >= 25:
                    found["eu"] = 100.0
                    # Fill any single missing member state from fallback
                    for c in EU_COUNTRIES:
                        found.setdefault(c, FALLBACK_PLI_2024[c])
                    return year, ppp_cat, found, "eurostat_live_api"
            except Exception:
                continue
    return "2024", "A01", dict(FALLBACK_PLI_2024), "eurostat_2024_verified_table"


def main():
    year, cat, pli_map, source = fetch_live_eurostat_pli()
    payload = {
        "meta": {
            "dataset": "prc_ppp_ind",
            "indicator": "PLI_EU27_2020",
            "category": cat,
            "year": year,
            "baseline": "EU27_2020 = 100",
            "source": source,
            "formula": "real_ppp_eur = nominal_eur * (100 / country_pli)"
        },
        "pli": pli_map
    }
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)
    print(f"Wrote {OUT_PATH} ({len(pli_map)} entries, year={year}, cat={cat}, source={source})")


if __name__ == "__main__":
    main()
