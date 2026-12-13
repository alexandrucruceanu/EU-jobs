/**
 * sw.js — EU-jobs v3.0 Lightweight PWA Service Worker
 * Precaches core App Shell assets, serves local JSON via stale-while-revalidate,
 * and falls back cleanly for offline viewing without intercepting analytics.
 */
const CACHE_NAME = "eu-jobs-v3.0.1";
const PRECACHE_ASSETS = [
  "./",
  "./index.html",
  "./map.html",
  "./report-2032.html",
  "./ppp.html",
  "./css/tokens.css?v=3.0.1",
  "./css/shell.css?v=3.0.1",
  "./css/explorer.css?v=3.0.1",
  "./js/wef-data.js",
  "./js/shell.js",
  "./js/colors.js",
  "./js/canvas-views.js",
  "./js/table-view.js",
  "./js/coach.js",
  "./js/modals.js",
  "./js/explorer.js?v=3.0.1",
  "./js/ppp.js?v=3.0.1",
  "./shared.js",
  "./manifest.json",
  "./logo.webp",
  "./favicon.png",
  "./icon-192.png"
];

self.addEventListener("install", (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME)
      .then((cache) => cache.addAll(PRECACHE_ASSETS))
      .then(() => self.skipWaiting())
      .catch(() => self.skipWaiting())
  );
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k !== CACHE_NAME).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (event) => {
  const req = event.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;

  // HTML navigations: network-first, fallback to cache
  if (req.mode === "navigate" || (req.headers.get("accept") || "").includes("text/html")) {
    event.respondWith(
      fetch(req)
        .then((res) => {
          if (res && res.ok) {
            const copy = res.clone();
            caches.open(CACHE_NAME).then((c) => c.put(req, copy));
          }
          return res;
        })
        .catch(() => caches.match(req).then((m) => m || caches.match("./index.html")))
    );
    return;
  }

  // Local JSON & static assets: stale-while-revalidate
  event.respondWith(
    caches.match(req).then((cached) => {
      const networkFetch = fetch(req)
        .then((res) => {
          if (res && res.ok) {
            const copy = res.clone();
            caches.open(CACHE_NAME).then((c) => c.put(req, copy));
          }
          return res;
        })
        .catch(() => cached);
      return cached || networkFetch;
    })
  );
});
