/* Panellog service worker.
   Network first for the app shell, so a new build is picked up as soon as the
   phone is online; the cache is only a fallback for when it is not. Nothing is
   cached from anywhere except this app's own files, and no photo or record ever
   leaves the browser. */
const CACHE = 'panellog-v1';
const SHELL = ['./', './index.html', './manifest.webmanifest', './colors.json'];
self.addEventListener('install', (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(SHELL)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', (e) => {
  e.waitUntil(caches.keys().then((keys) => Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', (e) => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;
  e.respondWith(
    fetch(req).then((res) => {
      if (res && res.ok && (req.mode === 'navigate' || /\.(html|webmanifest|png|css|js)$/.test(url.pathname))) {
        const copy = res.clone();
        caches.open(CACHE).then((c) => c.put(req, copy));
      }
      return res;
    }).catch(() => caches.match(req).then((hit) => hit || caches.match('./index.html')))
  );
});
