/* TaxBachat service worker. Scope: /taxbachat/ only. Keeps pages and files on this device so they open without a network.
   Nothing here sends anything anywhere: it only reads from this site and the copies already in this browser. */
var CACHE = "__CACHE__";
var BASE = "__BASE__";
var SHELL = __SHELL__;
var OFFLINE = BASE + "offline/";
var LANGS = __LANGS__;   // the built languages: an unopened address under BASE + code + "/" gets offline/<code>/
// Each language's common table (assets/i18n/<code>.js): not in SHELL; saved with the first page opened in that language.
var LANG_TABLES = __LANG_TABLES__;
function langOf(path) {
  for (var i = 0; i < LANGS.length; i++) if (path.indexOf(BASE + LANGS[i] + "/") === 0) return LANGS[i];
  return null;
}
function offlineFor(path) {
  for (var i = 0; i < LANGS.length; i++) if (path.indexOf(BASE + LANGS[i] + "/") === 0) return OFFLINE + LANGS[i] + "/";
  return OFFLINE;
}

self.addEventListener("install", function (e) {
  e.waitUntil(caches.open(CACHE).then(function (c) {
    return Promise.all(SHELL.map(function (u) {
      var get = function () { return c.add(new Request(u, { cache: "reload" })); };
      // one retry after a short pause (a busy network can drop a file); never fail the install over one file
      return get().catch(function () {
        return new Promise(function (r) { setTimeout(r, 1500); }).then(get);
      }).catch(function () {});
    }));
  }).then(function () { return self.skipWaiting(); }));
});

// Old versions go, but the pages the visitor had saved move to the new cache first (pages only; the files they load come
// with them, so a saved page still has its own scripts and styles). A page opened again online is refreshed as usual.
function carryOver(old) {
  return caches.open(CACHE).then(function (nc) {
    return Promise.all(old.map(function (k) {
      return caches.open(k).then(function (oc) {
        return oc.keys().then(function (reqs) {
          var pages = reqs.filter(function (r) { return new URL(r.url).pathname.indexOf(BASE + "assets/") !== 0; });
          return Promise.all(pages.map(function (r) {
            return nc.match(r).then(function (have) {
              if (have) return null;
              return oc.match(r).then(function (res) {
                if (!res) return null;
                var copy = res.clone();
                return nc.put(r, res).then(function () { return /\.json$|\.txt$/.test(r.url) ? "" : copy.text(); }).then(function (html) {
                  var m, re = /(?:src|href)="(\/[^"]*?\/assets\/[^"]+)"/g, urls = [];
                  while ((m = re.exec(html))) if (m[1].indexOf(BASE + "assets/") === 0 && urls.indexOf(m[1]) < 0) urls.push(m[1]);
                  return Promise.all(urls.map(function (u) {
                    return nc.match(u).then(function (h) { return h || oc.match(u).then(function (x) { return x ? nc.put(u, x) : null; }); });
                  }));
                });
              });
            });
          }));
        });
      }).catch(function () {});
    }));
  });
}

self.addEventListener("activate", function (e) {
  e.waitUntil(caches.keys().then(function (ks) {
    var old = ks.filter(function (k) { return k.indexOf("tb-") === 0 && k !== CACHE; });
    return carryOver(old).catch(function () {}).then(function () {
      return Promise.all(old.map(function (k) { return caches.delete(k); }));
    });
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
  if (url.pathname === BASE + "tools.json") {
    // The calculator list (the My page reads it): the network first, the saved copy without one.
    e.respondWith(fetch(req).then(function (res) {
      if (res.ok && res.type === "basic") { var copy = res.clone(); caches.open(CACHE).then(function (c) { return c.put(url.origin + url.pathname, copy); }); }
      return res;
    }).catch(function () { return caches.match(url.origin + url.pathname, { ignoreVary: true }).then(function (r) { return r || Response.error(); }); }));
    return;
  }
  var wantsHtml = req.mode === "navigate" || (req.headers.get("accept") || "").indexOf("text/html") >= 0;
  if (!wantsHtml) return;
  // Pages: the network first, so you see the latest; the saved copy, then the offline page, when there is no network.
  e.respondWith(fetch(req).then(function (res) { return saveHtml(req, res); }).catch(function () {
    return caches.match(keyOf(req.url)).then(function (hit) { return hit || caches.match(offlineFor(url.pathname)).then(function (o) { return o || caches.match(OFFLINE); }); })
      .then(function (r) { return r || new Response("Offline", { status: 503, headers: { "content-type": "text/plain" } }); });
  }));
});

// A page asks to be saved (the first visit happens before this worker is in charge) and is told when it is.
self.addEventListener("message", function (e) {
  var d = e.data;
  if (!d || d.t !== "save" || typeof d.url !== "string") return;
  var k = keyOf(d.url), src = e.source;
  if (k.indexOf(self.location.origin + BASE) !== 0 || k.indexOf(BASE + "assets/") >= 0) return;
  // Only pages: a path ending in "/" or ".html". Never the worker itself, the JSON files or anything else.
  var pth = new URL(k).pathname;
  if (!(/\/$/.test(pth) || /\.html$/.test(pth)) || pth === BASE + "sw.js") return;
  e.waitUntil(caches.open(CACHE).then(function (c) {
    return c.match(k).then(function (hit) {
      if (hit) return true;
      return fetch(k).then(function (res) {
        if (!res.ok || res.type !== "basic" || res.redirected) return false;
        var copy = res.clone();
        return c.put(k, res).then(function () { return copy.text(); }).then(function (html) {
          // The scripts and styles this page loads were fetched before this worker was in charge; save them too.
          var urls = [], m, re = /(?:src|href)="(\/[^"]*?\/assets\/[^"]+)"/g, lg = langOf(pth);
          while ((m = re.exec(html))) if (m[1].indexOf(BASE + "assets/") === 0 && urls.indexOf(m[1]) < 0) urls.push(m[1]);
          if (lg && LANG_TABLES[lg] && urls.indexOf(LANG_TABLES[lg]) < 0) urls.push(LANG_TABLES[lg]);
          return Promise.all(urls.map(function (u) {
            return c.match(u).then(function (h) { return h || c.add(u); }).catch(function () {});
          }));
        }).then(function () { return true; });
      }).catch(function () { return false; });
    });
  }).then(function (ok) { if (src && ok) src.postMessage({ t: "saved", url: k }); }));
});
