/**
 * wef-data.js — Shared constants, EU regions, WEF 2027-2032 role mappings,
 * Career Pivot pathways, and formatting helpers for EU-jobs v3.0.
 */

export const EU_REGIONS = [
  { code: "eu", flag: "🇪🇺", en: "EU-27" },
  { code: "at", flag: "🇦🇹", en: "Austria" },
  { code: "be", flag: "🇧🇪", en: "Belgium" },
  { code: "bg", flag: "🇧🇬", en: "Bulgaria" },
  { code: "cy", flag: "🇨🇾", en: "Cyprus" },
  { code: "cz", flag: "🇨🇿", en: "Czechia" },
  { code: "de", flag: "🇩🇪", en: "Germany" },
  { code: "dk", flag: "🇩🇰", en: "Denmark" },
  { code: "ee", flag: "🇪🇪", en: "Estonia" },
  { code: "el", flag: "🇬🇷", en: "Greece" },
  { code: "es", flag: "🇪🇸", en: "Spain" },
  { code: "fi", flag: "🇫🇮", en: "Finland" },
  { code: "fr", flag: "🇫🇷", en: "France" },
  { code: "hr", flag: "🇭🇷", en: "Croatia" },
  { code: "hu", flag: "🇭🇺", en: "Hungary" },
  { code: "ie", flag: "🇮🇪", en: "Ireland" },
  { code: "it", flag: "🇮🇹", en: "Italy" },
  { code: "lt", flag: "🇱🇹", en: "Lithuania" },
  { code: "lu", flag: "🇱🇺", en: "Luxembourg" },
  { code: "lv", flag: "🇱🇻", en: "Latvia" },
  { code: "mt", flag: "🇲🇹", en: "Malta" },
  { code: "nl", flag: "🇳🇱", en: "Netherlands" },
  { code: "pl", flag: "🇵🇱", en: "Poland" },
  { code: "pt", flag: "🇵🇹", en: "Portugal" },
  { code: "ro", flag: "🇷🇴", en: "Romania" },
  { code: "se", flag: "🇸🇪", en: "Sweden" },
  { code: "si", flag: "🇸🇮", en: "Slovenia" },
  { code: "sk", flag: "🇸🇰", en: "Slovakia" }
];

export const REGION_FLAG = Object.fromEntries(EU_REGIONS.map(r => [r.code, r.flag]));

export const EU_LANGS = [
  { code: "en", label: "EN" }, { code: "es", label: "ES" }, { code: "de", label: "DE" },
  { code: "fr", label: "FR" }, { code: "it", label: "IT" }, { code: "pt", label: "PT" },
  { code: "nl", label: "NL" }, { code: "pl", label: "PL" }, { code: "ro", label: "RO" },
  { code: "sv", label: "SV" }, { code: "da", label: "DA" }, { code: "fi", label: "FI" },
  { code: "el", label: "EL" }, { code: "cs", label: "CS" }, { code: "hu", label: "HU" },
  { code: "bg", label: "BG" }, { code: "hr", label: "HR" }, { code: "sk", label: "SK" },
  { code: "sl", label: "SL" }, { code: "lt", label: "LT" }, { code: "lv", label: "LV" },
  { code: "et", label: "ET" }, { code: "ga", label: "GA" }, { code: "mt", label: "MT" }
];

export const WEF_2032_GROUPS = {
  growth: new Set(["2529","2141","2512","2153","2521","2523","2120","2221","2514","2511"]),
  volume: new Set(["6111","7111","2221","6113","5131","8332","2635","3212","8160","5322"]),
  lost: new Set(["5230","4321","4110","4222","4311","5223","2411","4132","4211","3343"])
};

export function getWefTag(code) {
  const c = code != null ? String(code) : "";
  if (WEF_2032_GROUPS.lost.has(c)) return "lost";
  if (WEF_2032_GROUPS.growth.has(c)) return "growth";
  if (WEF_2032_GROUPS.volume.has(c)) return "volume";
  return null;
}

export const SECTOR_LABELS = {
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
  "transportation-and-material-moving": "Transport & Logistics"
};

export const SECTOR_PIVOT_CODES = {
  "office-and-administrative-support": ["2141", "2521"],
  "business-and-financial": ["2120", "2511"],
  "sales": ["2635", "3212"],
  "computer-and-information-technology": ["2529", "2523"],
  "arts-design-media-and-legal": ["2511", "2635"],
  "healthcare": ["2221", "3212"],
  "construction-and-extraction": ["2141", "7111"],
  "default": ["2141", "2521"]
};

export function getBestLanguage() {
  const supported = new Set(EU_LANGS.map(l => l.code));
  const langs = navigator.languages || [navigator.language || "en"];
  for (const l of langs) {
    const code = l.split("-")[0].toLowerCase();
    if (supported.has(code)) return code;
  }
  return "en";
}

export function fmtNum(n) {
  if (n == null || isNaN(n)) return "—";
  if (n >= 1e6) return (n / 1e6).toFixed(2) + "M";
  if (n >= 1e3) return Math.round(n / 1e3) + "K";
  return n.toLocaleString("en-US");
}

export function fmtPay(p) {
  if (p == null || isNaN(p)) return "—";
  return "€" + Math.round(p).toLocaleString("en-US");
}

export function escHtml(s) {
  return String(s ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

export function translateJobTitle(title, dict) {
  if (!title) return "";
  const k = "job_" + title.replace(/[^a-zA-Z0-9]+/g, "_").replace(/^_|_$/g, "").toLowerCase();
  return (dict && dict[k]) || title;
}

export function translateSector(slug, dict) {
  if (!slug) return "";
  const k = "cat_" + slug.replace(/-/g, "_");
  return (dict && dict[k]) || SECTOR_LABELS[slug] || slug;
}

export function showToast(msg) {
  let el = document.getElementById("toast-msg");
  if (!el) {
    el = document.createElement("div");
    el.id = "toast-msg";
    el.setAttribute("role", "status");
    el.setAttribute("aria-live", "polite");
    document.body.appendChild(el);
  }
  el.textContent = msg;
  el.classList.add("visible");
  clearTimeout(el._t);
  el._t = setTimeout(() => el.classList.remove("visible"), 2200);
}
