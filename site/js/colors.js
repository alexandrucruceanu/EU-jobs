/**
 * colors.js — Color interpolation scales, tier definitions, and sub-label helpers
 * for EU-jobs v3.0 Treemap, Scatter Matrix, and Data Table.
 */

export const EDU_LEVELS = [
  "No formal educational credential",
  "High school diploma or equivalent",
  "Postsecondary nondegree award",
  "Some college, no degree",
  "Associate's degree",
  "Bachelor's degree",
  "Master's degree",
  "Doctoral or professional degree",
];

export const PAY_BANDS = [
  { label: "<€35K", min: 0, max: 35000 },
  { label: "€35–50K", min: 35000, max: 50000 },
  { label: "€50–75K", min: 50000, max: 75000 },
  { label: "€75–100K", min: 75000, max: 100000 },
  { label: "€100K+", min: 100000, max: Infinity },
];

export const EDU_GROUPS = [
  { label: "No degree/HS", match: ["No formal educational credential", "High school diploma or equivalent"] },
  { label: "Postsec/Assoc", match: ["Postsecondary nondegree award", "Some college, no degree", "Associate's degree"] },
  { label: "Bachelor's", match: ["Bachelor's degree"] },
  { label: "Master's", match: ["Master's degree"] },
  { label: "Doctoral/Prof", match: ["Doctoral or professional degree"] },
];

export const OUTLOOK_TIERS = [
  { label: "Declining (<0%)", min: -Infinity, max: -1 },
  { label: "Slow (0–3%)", min: 0, max: 3 },
  { label: "Average (4–7%)", min: 4, max: 7 },
  { label: "Fast (8–14%)", min: 8, max: 14 },
  { label: "Much faster (15%+)", min: 15, max: Infinity },
];

export function boostContrast(t) {
  const c = (t - 0.5) * 2;
  const b = Math.sign(c) * Math.pow(Math.abs(c), 0.55);
  return b / 2 + 0.5;
}

export function greenRedCSS(t, alpha = 1) {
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
    b = Math.round(20 + s * 5);
  }
  return `rgba(${r},${g},${b},${alpha})`;
}

export function outlookColor(v, a = 1) {
  if (v == null) return `rgba(128,128,128,${a})`;
  return greenRedCSS(1 - Math.max(0, Math.min(1, (v + 12) / 32)), a);
}

export function payColor(v, a = 1, payMin = 25000, payMax = 250000) {
  if (v == null) return `rgba(128,128,128,${a})`;
  const t = 1 - (Math.log(Math.max(payMin, Math.min(payMax, v))) - Math.log(payMin)) / (Math.log(payMax) - Math.log(payMin));
  return greenRedCSS(t, a);
}

export function eduColor(edu, a = 1) {
  const idx = EDU_LEVELS.indexOf(edu);
  if (idx < 0) return `rgba(128,128,128,${a})`;
  return greenRedCSS(1 - idx / (EDU_LEVELS.length - 1), a);
}

export function exposureColor(v, a = 1) {
  if (v == null) return `rgba(128,128,128,${a})`;
  return greenRedCSS(v / 10, a);
}

export function tileColorCSS(d, colorMode, alpha, payMin, payMax) {
  if (colorMode === "outlook") return outlookColor(d.outlook, alpha);
  if (colorMode === "pay") return payColor(d.pay, alpha, payMin, payMax);
  if (colorMode === "education") return eduColor(d.education, alpha);
  return exposureColor(d.exposure, alpha);
}

export function tileSubInfo(r, colorMode, fmtNumFn) {
  const jobsStr = r.jobs ? fmtNumFn(r.jobs) + " jobs" : "";
  if (colorMode === "outlook") {
    return (r.outlook != null ? (r.outlook > 0 ? "+" : "") + r.outlook + "%" : "") + (jobsStr ? " · " + jobsStr : "");
  }
  if (colorMode === "pay") {
    return (r.pay != null ? "€" + Math.round(r.pay / 1000) + "K" : "") + (jobsStr ? " · " + jobsStr : "");
  }
  if (colorMode === "education") {
    const shortEdu = {
      "No formal educational credential": "No formal",
      "High school diploma or equivalent": "High school",
      "Postsecondary nondegree award": "Postsecondary",
      "Some college, no degree": "Some college",
      "Associate's degree": "Associate's",
      "Bachelor's degree": "Bachelor's",
      "Master's degree": "Master's",
      "Doctoral or professional degree": "Doctoral",
    };
    return (shortEdu[r.education] || "") + (jobsStr ? " · " + jobsStr : "");
  }
  return (r.exposure != null ? r.exposure + "/10" : "") + (jobsStr ? " · " + jobsStr : "");
}
