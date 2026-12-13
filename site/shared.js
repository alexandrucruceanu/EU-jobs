/**
 * shared.js - Common utilities for EU-jobs v3.0
 * 100% Zero-Cookie architecture (sovereign Umami analytics only, no cookie banner needed).
 * Includes randomized localized footer quotes & Service Worker registration.
 */

let currentQuoteIndex = -1;

function updateFunnyFooter() {
  const footerQuoteEl = document.getElementById("footer-quote");
  if (!footerQuoteEl) return;

  if (currentQuoteIndex === -1) {
    currentQuoteIndex = Math.floor(Math.random() * 15) + 1;
  }

  const key = "quote_" + currentQuoteIndex;
  if (window.__i18n && window.__i18n[key]) {
    footerQuoteEl.textContent = `"${window.__i18n[key]}"`;
  }
}

window.updateFunnyFooter = updateFunnyFooter;

// Clean up any legacy cookie consent flag and register PWA Service Worker
document.addEventListener("DOMContentLoaded", () => {
  updateFunnyFooter();
  if ("serviceWorker" in navigator && location.protocol === "https:") {
    navigator.serviceWorker.register("sw.js").catch(() => {});
  }
});
