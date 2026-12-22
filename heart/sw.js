/* Heart Emergency Card service worker: offline app shell only.
   Health data and tokens live in localStorage; Google API calls are cross-origin
   and never cached here. Bump CACHE when the shell changes. */
const CACHE = 'heart-v2';
const SHELL = ['./', './index.html', './manifest.webmanifest', './icon.svg', './icon-192.png'];
const NETWORK_WAIT_MS = 3000; // on a weak connection, fall back to the saved copy after this

self.addEventListener('install', (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(SHELL)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', (e) => {
  e.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k.startsWith('heart-') && k !== CACHE).map((k) => caches.delete(k))))
      .then(() => self.clients.claim()),
  );
});

self.addEventListener('fetch', (e) => {
  const req = e.request;
  const url = new URL(req.url);
  if (req.method !== 'GET' || url.origin !== self.location.origin) return;
  if (!url.pathname.startsWith(new URL('./', self.registration.scope).pathname)) return;

  const isNav = req.mode === 'navigate';
  const key = isNav ? './index.html' : req;

  // Network first so updates show up; use the cache when offline or slow.
  const network = fetch(req).then((res) => {
    const isHtml = (res.headers.get('content-type') || '').includes('text/html');
    if (res.ok && (!isNav || isHtml)) {
      const copy = res.clone();
      caches.open(CACHE).then((c) => c.put(key, copy));
    }
    return res;
  });
  const fromCache = () => caches.match(key).then((hit) => hit || Response.error());
  const slow = new Promise((r) => setTimeout(r, NETWORK_WAIT_MS))
    .then(() => caches.match(key))
    .then((hit) => hit || network);
  e.respondWith(Promise.race([network.catch(fromCache), slow]));
});
