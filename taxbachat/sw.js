/* TaxBachat service worker. Scope: /taxbachat/ only. Keeps pages and files on this device so they open without a network.
   Nothing here sends anything anywhere: it only reads from this site and the copies already in this browser. */
var CACHE = "tb-390a31cedd";
var BASE = "/taxbachat/";
var SHELL = [
 "/taxbachat/",
 "/taxbachat/calculators/",
 "/taxbachat/offline/",
 "/taxbachat/privacy/",
 "/taxbachat/assets/favicon.svg",
 "/taxbachat/assets/icon-192.png",
 "/taxbachat/assets/home.js?v=652760e8",
 "/taxbachat/assets/hub.js?v=6d0a11c8",
 "/taxbachat/assets/site.css?v=948740dc",
 "/taxbachat/assets/site.js?v=6bb54c6a",
 "/taxbachat/assets/tax.js?v=26c8293d",
 "/taxbachat/assets/tools.js?v=b403e486",
 "/taxbachat/assets/fonts/barlow-latin-400-normal.woff2",
 "/taxbachat/assets/fonts/barlow-latin-600-normal.woff2"
];
var OFFLINE = BASE + "offline/";

self.addEventListener("install", function (e) {
  e.waitUntil(caches.open(CACHE).then(function (c) {
    return Promise.all(SHELL.map(function (u) {
      return c.add(new Request(u, { cache: "reload" })).catch(function () {});
    }));
  }).then(function () { return self.skipWaiting(); }));
});

// Old versions go; only this version's cache stays.
self.addEventListener("activate", function (e) {
  e.waitUntil(caches.keys().then(function (ks) {
    return Promise.all(ks.filter(function (k) { return k.indexOf("tb-") === 0 && k !== CACHE; })
      .map(function (k) { return caches.delete(k); }));
  }).then(function () { return self.clients.claim(); }));
});

function keyOf(url) { var u = new URL(url, self.location.href); return u.origin + u.pathname; }

function saveHtml(req, res) {
  if (!res || !res.ok || res.type !== "basic" || res.redirected) return res;
  var copy = res.clone();
  caches.open(CACHE).then(function (c) { return c.put(keyOf(req.url || req), copy); });
  return res;
}

self.addEventListener("fetch", function (e) {
  var req = e.request, url = new URL(req.url);
  if (req.method !== "GET" || url.origin !== self.location.origin || url.pathname.indexOf(BASE) !== 0) return;
  if (url.pathname.indexOf(BASE + "assets/") === 0) {
    // Files under assets/ carry a version in the address, so a saved copy is always the right one.
    e.respondWith(caches.match(req).then(function (hit) {
      if (hit) return hit;
      return fetch(req).then(function (res) {
        if (res.ok && res.status === 200 && res.type === "basic") {
          var copy = res.clone();
          caches.open(CACHE).then(function (c) { return c.put(req, copy); });
        }
        return res;
      });
    }));
    return;
  }
  var wantsHtml = req.mode === "navigate" || (req.headers.get("accept") || "").indexOf("text/html") >= 0;
  if (!wantsHtml) return;
  // Pages: the network first, so you see the latest; the saved copy, then the offline page, when there is no network.
  e.respondWith(fetch(req).then(function (res) { return saveHtml(req, res); }).catch(function () {
    return caches.match(keyOf(req.url)).then(function (hit) { return hit || caches.match(OFFLINE); })
      .then(function (r) { return r || new Response("Offline", { status: 503, headers: { "content-type": "text/plain" } }); });
  }));
});

// A page asks to be saved (the first visit happens before this worker is in charge) and is told when it is.
self.addEventListener("message", function (e) {
  var d = e.data;
  if (!d || d.t !== "save" || typeof d.url !== "string") return;
  var k = keyOf(d.url), src = e.source;
  if (k.indexOf(self.location.origin + BASE) !== 0 || k.indexOf(BASE + "assets/") >= 0) return;
  e.waitUntil(caches.open(CACHE).then(function (c) {
    return c.match(k).then(function (hit) {
      if (hit) return true;
      return fetch(k).then(function (res) {
        if (!res.ok || res.type !== "basic" || res.redirected) return false;
        var copy = res.clone();
        return c.put(k, res).then(function () { return copy.text(); }).then(function (html) {
          // The scripts and styles this page loads were fetched before this worker was in charge; save them too.
          var urls = [], m, re = /(?:src|href)="(\/[^"]*?\/assets\/[^"]+)"/g;
          while ((m = re.exec(html))) if (m[1].indexOf(BASE + "assets/") === 0 && urls.indexOf(m[1]) < 0) urls.push(m[1]);
          return Promise.all(urls.map(function (u) {
            return c.match(u).then(function (h) { return h || c.add(u); }).catch(function () {});
          }));
        }).then(function () { return true; });
      }).catch(function () { return false; });
    });
  }).then(function (ok) { if (src && ok) src.postMessage({ t: "saved", url: k }); }));
});
