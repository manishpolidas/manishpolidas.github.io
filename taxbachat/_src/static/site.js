/* TaxBachat shared script: saved list, copy, countdowns, calendar files and sharing. */
// Links that carry the visitor's own figures keep them after "#?" ("/emi-calculator/#?loan=500000"), the part of an
// address a browser never sends to the web host. Old links with a plain "?" still work.
// Here, before any other script runs, "#?a=1" becomes "?a=1" in the address bar only (nothing is requested), so every
// page reads its figures as before; once the page has loaded, what is left there goes back behind the "#".
(function () {
  var L = location;
  if (L.protocol === "about:" || !window.history || !history.replaceState) return;
  var put = function (u) { try { history.replaceState(history.state, "", u); } catch (e) {} };
  if (L.hash.slice(0, 2) === "#?") {
    var h = L.hash.slice(1), i = h.indexOf("#"), q = i < 0 ? h : h.slice(0, i), was;
    put(L.pathname + q + (i < 0 ? "" : h.slice(i)));
    was = L.search;
    window.addEventListener("load", function () { if (was && L.search === was) put(L.pathname + "#" + was + (L.hash.length > 1 ? L.hash : "")); });
  }
  // A link to the page already open changes only the "#" part, so read it by loading again.
  window.addEventListener("hashchange", function () { if (L.hash.slice(0, 2) === "#?") L.reload(); });
  // Links between pages: moved behind the "#" just before they are used.
  function hide(e) {
    var a = e.target && e.target.closest && e.target.closest("a[href]");
    if (!a || !a.search || a.search.length < 2 || a.origin !== L.origin || a.pathname.slice(-1) !== "/") return;
    a.setAttribute("href", a.pathname + "#" + a.search + (a.hash.length > 1 ? a.hash : ""));
  }
  ["pointerdown", "focusin", "click", "auxclick", "contextmenu", "dragstart"].forEach(function (t) { document.addEventListener(t, hide, true); });
  window.addEventListener("click", hide);   // after the page's own click handlers (the language picker writes its link then)
})();
(function () {
  var root = document.documentElement;
  var TB = (window.TB = {
    base: root.getAttribute("data-base") || "/",
    site: root.getAttribute("data-site") || location.origin,
    list: [],
    onFresh: []
  });

  TB.esc = function (s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  };
  // Indian digit grouping: 1,50,000 and 1.3 crore for big amounts.
  TB.inr = function (n, long) {
    n = Math.round(+n);
    if (!isFinite(n)) return "—";
    if (n === 0) n = 0;
    if (n < 0) return "−" + TB.inr(-n, long);
    if (!long && n >= 1e7) {
      var c = n / 1e7;
      return "₹" + (c >= 1e15 ? grp(Math.round(c)) : (Math.round(c * 100) / 100).toLocaleString("en-IN")) + " crore";
    }
    return "₹" + grp(n);
  };
  // Indian grouping at any size (toLocaleString loses digits above 1e15, so the big ones are grouped by hand).
  // One shared formatter: toLocaleString("en-IN") builds a new Intl object on every call, which is slow in a 100-row table.
  var NF = null;
  function grp(n) {
    if (n < 1e15) {
      if (NF === null) { try { NF = new Intl.NumberFormat("en-IN"); } catch (e) { NF = false; } }
      return NF ? NF.format(n) : n.toLocaleString("en-IN");
    }
    var s; try { s = BigInt(n).toString(); } catch (e) { return String(n); }
    var t = s.slice(-3), r = s.slice(0, -3);
    while (r.length > 2) { t = r.slice(-2) + "," + t; r = r.slice(0, -2); }
    return (r ? r + "," : "") + t;
  }
  TB.grp = grp;

  function readList() {
    try {
      TB.list = JSON.parse(localStorage.getItem("tb-list") || "[]");
      if (!Array.isArray(TB.list)) TB.list = [];
      TB.list = TB.list.filter(function (s) { return typeof s === "string" && s.length < 80; }).slice(0, 500);
    } catch (e) {
      TB.list = [];
    }
  }
  readList();

  TB.showMine = function () {
    var a = document.getElementById("mine");
    if (!a) return;
    a.hidden = !TB.list.length && !a.hasAttribute("data-always");
    a.lastChild.textContent = TB.list.length || "";
  };

  // Theme: the switch in the header stores tb-theme; with nothing stored, the device's setting decides.
  // A script in <head> applies a stored choice before the page paints.
  var darkMQ = window.matchMedia ? matchMedia("(prefers-color-scheme: dark)") : null;
  TB.isDark = function () {
    var t = root.getAttribute("data-theme");
    return t ? t === "dark" : !!(darkMQ && darkMQ.matches);
  };
  function readTheme() {
    var t = null;
    try { t = localStorage.getItem("tb-theme"); } catch (e) {}
    if (t === "dark" || t === "light") root.setAttribute("data-theme", t);
    else root.removeAttribute("data-theme");
  }
  function paintTheme() {
    var d = TB.isDark(), b = document.getElementById("theme");
    if (b) {
      b.setAttribute("aria-pressed", d);
      b.title = d ? "Switch to the light theme" : "Switch to the dark theme";
    }
    paintMeta();
    try { document.dispatchEvent(new CustomEvent("tb-theme", { detail: { dark: d } })); } catch (e) {}
  }
  // Browser bar colour: the page background of the current look and mode (read from --bg, so a skin needs no list here).
  function paintMeta() {
    // both metas (light and dark media): whichever the system matches shows the look and mode in use
    var m = document.querySelectorAll('meta[name="theme-color"]'), d = TB.isDark(), c = "", i;
    // seo-perf PX5: classic in light (most visitors) is the colour the page is built with: no style read at startup
    if (!d && !root.hasAttribute("data-skin")) { for (i = 0; i < m.length; i++) m[i].setAttribute("content", "#E4E6E9"); return; }
    try { c = getComputedStyle(root).getPropertyValue("--bg").trim(); } catch (e) {}
    for (i = 0; i < m.length; i++) m[i].setAttribute("content", /^#[0-9a-f]{3,8}$/i.test(c) ? c : (d ? "#121417" : "#E4E6E9"));
  }
  // Look (skin): classic has no data-skin; the others set <html data-skin>. A head script applies a saved one before paint.
  var SKINS = ["classic", "calm", "editorial", "soft"], memSkin = null;
  TB.skins = SKINS;
  TB.skin = function () {
    var a = root.getAttribute("data-skin");
    return SKINS.indexOf(a) > 0 ? a : "classic";
  };
  // seo-perf PX2: each look's rules are in assets/skins/<name>.css (not site.css). The head loads the saved one before
  // paint; a look picked or changed later is added here, last in <head> so it comes after site.css.
  function skinCss(k) {
    var u = window.TB_SKINV && TB.base + "assets/skins/" + k + ".css?v=" + TB_SKINV;
    if (!u || document.querySelector('link[data-skin="' + k + '"]')) return;
    var l = document.createElement("link");
    l.rel = "stylesheet"; l.href = u; l.setAttribute("data-skin", k);
    document.head.appendChild(l);
  }
  function readSkin() {
    var k = null;
    try { k = localStorage.getItem("tb-skin"); } catch (e) { k = memSkin; }
    if (SKINS.indexOf(k) > 0) { skinCss(k); root.setAttribute("data-skin", k); }
    else root.removeAttribute("data-skin");
  }
  function paintSkin() {
    var k = TB.skin();
    if (TB.x) TB.x.tick(k);   // seo-perf PX9: the look picker's radios are ticked by site-extra.js (also when it loads)
    paintMeta();
    try { document.dispatchEvent(new CustomEvent("tb-skin", { detail: { skin: k } })); } catch (e) {}
  }
  // ---- BEGIN seo-perf PX9: the look/theme picker's actions (TB.setSkin, TB.setTheme), the save-refused notice
  // (TB.notice, TB.fullNotice) and the "Available offline" note and "Install app" button are in assets/site-extra.js.
  // It is loaded on first use of the menu, the look picker or the theme switch, or once the page has loaded and is idle.
  // TB.extra(fn) runs fn once it is in (at once if it already is); until then these TB functions wait for it.
  // Applying a saved theme or look before paint stays in the <head> script (build.py THEME_JS, skin_css_js).
  var XQ = [], XS = null;
  TB.x = null;
  TB.extra = function (fn) {
    if (TB.x) { if (fn) fn(); return; }
    if (fn) XQ.push(fn);
    if (XS) return;
    XS = document.createElement("script");
    XS.src = TB.base + "assets/" + "site-extra.js";   // build.py adds the file's version
    XS.async = true;
    XS.onerror = function () { if (XS && XS.parentNode) XS.parentNode.removeChild(XS); XS = null; };   // tried again on next use
    document.head.appendChild(XS);
  };
  // What site-extra.js needs from here; it calls TB._xready(x) when it has run.
  TB._xc = { root: root, skins: SKINS, skinCss: skinCss, paintSkin: paintSkin, paintTheme: paintTheme,
    mem: function (k) { memSkin = k; } };
  TB._xready = function (x) {
    TB.x = x;
    x.tick(TB.skin());
    var q = XQ; XQ = [];
    q.forEach(function (f) { f(); });
  };
  TB.setSkin = function (k) { TB.extra(function () { TB.setSkin(k); }); };
  TB.notice = function (msg) { TB.extra(function () { TB.notice(msg); }); };
  document.addEventListener("toggle", function (e) {
    if (e.target && e.target.matches && e.target.matches("details.menu,details.look") && e.target.open) TB.extra();
  }, true);
  ["pointerdown", "focusin"].forEach(function (ev) {
    document.addEventListener(ev, function (e) {
      if (e.target && e.target.closest && e.target.closest("details.menu,details.look,#theme,.lklist")) TB.extra();
    }, true);
  });
  addEventListener("load", function () {
    if (window.requestIdleCallback) requestIdleCallback(function () { TB.extra(); }, { timeout: 2000 });
    else setTimeout(function () { TB.extra(); }, 200);
  });
  // ---- END
  // Why a save failed: "full" when the browser reports no room left, otherwise "off" (storage switched off or blocked).
  TB.whyNoSave = function (e) {
    var q = function (x) { return !!x && (x.name === "QuotaExceededError" || x.name === "NS_ERROR_DOM_QUOTA_REACHED" || x.code === 22 || x.code === 1014); };
    if (e && q(e)) return "full";
    try { localStorage.setItem("tb-probe", "1"); localStorage.removeItem("tb-probe"); return "full"; }
    catch (e2) { return q(e2) ? "full" : "off"; }
  };
  TB.fullNotice = function (e) { TB.extra(function () { TB.fullNotice(e); }); };   // seo-perf PX9: in site-extra.js
  TB.setTheme = function (t) { TB.extra(function () { TB.setTheme(t); }); };   // seo-perf PX9: in site-extra.js
  // Tax year: the picker in the header stores tb-year. TB.tax uses it when a calculation names no year; a
  // "tb-year" event tells calculators to run again. Other tabs follow through the storage event.
  var YRS = ["2026-27", "2025-26", "2024-25"];
  TB.years = YRS;
  var tmpYear = null;   // a year from a shared link, for this page view only
  var memYear = null;   // a year picked when the browser would not save it: kept for this page view
  TB.yc = 0;            // counts reads, so a tool can tell whether its answer uses the year
  TB.year = function () {
    TB.yc++;
    if (tmpYear) return tmpYear;
    if (memYear) return memYear;
    var y = null;
    try { y = localStorage.getItem("tb-year"); } catch (e) {}
    return YRS.indexOf(y) >= 0 ? y : YRS[0];
  };
  function paintYear(fire) {
    var y = TB.year(), s = document.getElementById("tb-yr"), n = document.getElementById("yrnote");
    if (s && s.value !== y) s.value = y;
    // From 1 April 2027 the newest year is the one being filed: its label says so (the value stays, for links).
    if (s && s.options[0] && TB.daysLeft("2027-04-01") <= 0)
      s.classList.add("filenow"), s.options[0].text = YRS[0] + " " + TB.t("(file now)");   // painted again in the page's language on "tb-i18n"
    root.setAttribute("data-year", y);
    if (y === YRS[0]) { if (n) n.parentNode.removeChild(n); }
    else {
      if (!n) {
        n = document.createElement("div");
        n.id = "yrnote"; n.className = "yrnote"; n.setAttribute("role", "status");
        var h = document.querySelector("body > header, body > .w");
        if (h && h.parentNode) h.parentNode.insertBefore(n, h.nextSibling);
        else document.body.insertBefore(n, document.body.firstChild);
      }
      n.innerHTML = '<div class="w"><p>Calculators use the <b>' + y + '</b> slabs, rebate and standard deduction.' +
        (y === "2024-25" ? " Capital gains are still taxed at the rates in force from 23 July 2024." : "") +
        " Limits, rules and tax breaks on this site are for " + YRS[0] + " unless the page says otherwise. " +
        (tmpYear ? 'This year came from a link and is not saved. <button type="button" id="yrkeep">Use ' + y + ' everywhere</button> or ' : "") +
        '<button type="button" id="yrback">Switch back to ' + YRS[0] + "</button></p></div>";
    }
    if (fire) try { document.dispatchEvent(new CustomEvent("tb-year", { detail: { year: y } })); } catch (e) {}
  }
  TB.setYear = function (y, once) {
    if (YRS.indexOf(y) < 0) y = YRS[0];
    tmpYear = null; memYear = null;
    if (once) { tmpYear = y; paintYear(true); return; }
    try { localStorage.setItem("tb-year", y); }
    catch (e) {
      memYear = y;
      TB.notice(TB.whyNoSave(e) === "full" ? "Your browser storage is full, so this year choice can't be saved. It applies until you leave this page."
        : "This year choice can't be saved in this browser. It applies until you leave this page.");
    }
    paintYear(true);
  };
  document.addEventListener("change", function (e) {
    if (e.target && e.target.id === "tb-yr") TB.setYear(e.target.value);
    if (e.target && /^tb-look/.test(e.target.name || "") && e.target.checked) TB.setSkin(e.target.value);
  });
  document.addEventListener("click", function (e) { if (e.target && e.target.id === "yrkeep") TB.setYear(TB.year()); });
  document.addEventListener("tb-i18n", function () { paintYear(false); });   // assets/i18n.js is ready: TB.t now translates
  document.addEventListener("click", function (e) { if (e.target && e.target.id === "yrback") TB.setYear(YRS[0]); });
  if (darkMQ) {
    var onDevice = function () { if (!root.hasAttribute("data-theme")) paintTheme(); };
    if (darkMQ.addEventListener) darkMQ.addEventListener("change", onDevice);
    else if (darkMQ.addListener) darkMQ.addListener(onDevice);
  }

  // The menu in the header closes on a click outside it and on Escape.
  function closeMenus(except) {
    document.querySelectorAll("details.menu[open],details.look[open],details.lng[open]").forEach(function (d) {
      if (d !== except) d.removeAttribute("open");
    });
  }
  document.addEventListener("click", function (e) {
    closeMenus(e.target.closest && e.target.closest("details.menu,details.look,details.lng"));
    if (e.target.closest && e.target.closest("#theme")) TB.setTheme(TB.isDark() ? "light" : "dark");
  });
  document.addEventListener("keydown", function (e) {
    if (e.key !== "Escape") return;
    var d = document.querySelector("details.menu[open],details.look[open],details.lng[open]");
    if (!d) return;
    d.removeAttribute("open");
    d.querySelector("summary").focus();
  });
  // ---- Languages. TB.lang is the page's language code (from <html lang>); TB.t (a piece of text) and TB.msg (a block
  // of result text) give it in that language: as it is on an English page, through the language's table on a
  // translated page (static/i18n.js replaces both).
  TB.lang = (root.getAttribute("lang") || "en").split("-")[0].toLowerCase();
  TB.t = TB.msg = function (s) { return s; };
  // The language picker in the header (<details id="tb-lang">, tools/i18n/picker.py; plain links without JS). A link
  // keeps the calculator's inputs (the ?query) and remembers the choice (localStorage "tb-lang"). Nothing redirects:
  // on an English page, a saved language that this page also has is offered in a small banner, which can be dismissed
  // (remembered in "tb-lang-off" until another language is picked). build.py renders the picker on every page that
  // has versions; a page with only the #tb-langs list (tools/i18n/README.md, "Picker data") gets one from that.
  // The query is read now, before a calculator takes it off the address (tools.js, calc.js); a calculator that can
  // write its current inputs as a query (TB.pageQuery, tools.js) gives that instead, so edits made since are kept.
  var q0 = location.search;
  (function () {
    var KEY = "tb-lang", OFF = "tb-lang-off";
    var get = function (k) { try { return localStorage.getItem(k); } catch (e) { return null; } };
    var put = function (k, v) { try { if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v); } catch (e) {} };
    var pk = document.getElementById("tb-lang") || fromData();
    if (!pk) return;
    var keep = function (a) {
      if (!a.hasAttribute("data-href")) a.setAttribute("data-href", a.getAttribute("href"));
      var q = location.search || q0;
      if (q0 && typeof TB.pageQuery === "function") try { q = TB.pageQuery(); } catch (e) {}
      a.setAttribute("href", a.getAttribute("data-href").split(/[?#]/)[0] + q);
    };
    var pick = function (a) { keep(a); put(KEY, a.getAttribute("data-lang")); put(OFF, null); };
    var links = pk.querySelectorAll("a[data-lang]");
    pk.addEventListener("toggle", function () { if (pk.open) [].forEach.call(links, keep); });
    pk.addEventListener("focusin", function (e) { if (e.target.matches && e.target.matches("a[data-lang]")) keep(e.target); });
    pk.addEventListener("click", function (e) { var a = e.target.closest && e.target.closest("a[data-lang]"); if (a) pick(a); });
    pk.addEventListener("auxclick", function (e) { var a = e.target.closest && e.target.closest("a[data-lang]"); if (a) keep(a); });
    var saved = get(KEY);
    if (TB.lang !== "en" || !saved || !/^[a-z]{2,3}$/.test(saved) || saved === "en" || get(OFF) === saved) return;
    var to = pk.querySelector('a[data-lang="' + saved + '"]'), nm = to && to.querySelector("[lang]");
    if (!to || !nm) return;
    // The offer floats over the page (no layout shift) and sits after the header in the reading and Tab order.
    var b = document.createElement("div"), p = document.createElement("p"), a = document.createElement("a"), x = document.createElement("button");
    b.className = "lgb"; b.id = "tb-lang-offer"; b.setAttribute("role", "region"); b.setAttribute("aria-label", "Language");
    a.setAttribute("hreflang", to.getAttribute("hreflang")); a.setAttribute("data-lang", saved);
    a.setAttribute("href", to.getAttribute("data-href") || to.getAttribute("href"));
    a.appendChild(nm.cloneNode(true));
    p.appendChild(document.createTextNode("This page is also in "));
    p.appendChild(a); p.appendChild(document.createTextNode("."));
    x.type = "button"; x.className = "lgx"; x.setAttribute("aria-label", "Dismiss"); x.textContent = "\u00d7";
    a.addEventListener("focus", function () { keep(a); });
    a.addEventListener("click", function () { pick(a); });
    x.addEventListener("click", function () { put(OFF, saved); b.remove(); var s = pk.querySelector("summary"); if (s) s.focus(); });
    b.appendChild(p); b.appendChild(x);
    var hd = document.querySelector("body>header");
    if (hd) hd.parentNode.insertBefore(b, hd.nextSibling); else document.body.appendChild(b);
    keep(a);

    function fromData() {
      var vs, cur = null;
      // the list is <script type="application/json" id="tb-langs"> in <head> (data-langs on <html> on older pages)
      var lj = document.getElementById("tb-langs");
      try { vs = JSON.parse((lj && lj.textContent) || root.getAttribute("data-langs") || "null"); } catch (e) { return null; }
      var nav = document.querySelector("header .links");
      if (!vs || vs.length < 2 || !nav) return null;
      var d = document.createElement("details"), s = document.createElement("summary"), w = document.createElement("div"), ul = document.createElement("ul");
      d.className = "lng"; d.id = "tb-lang"; w.className = "lgp"; ul.className = "lgl"; ul.setAttribute("lang", "en-IN");
      vs.forEach(function (v) {
        if (!v || !v.code || !v.url) return;
        var li = document.createElement("li"), a = document.createElement("a"), n = document.createElement("span");
        a.setAttribute("href", v.url); a.setAttribute("hreflang", v.tag || v.code); a.setAttribute("data-lang", v.code);
        n.setAttribute("lang", v.tag || v.code); if (v.dir === "rtl") n.setAttribute("dir", "rtl");
        n.textContent = v.native || v.code;
        if (v.tag ? v.tag === root.getAttribute("lang") : v.code === TB.lang) { a.setAttribute("aria-current", "page"); cur = n; }
        a.appendChild(n); li.appendChild(a); ul.appendChild(li);
      });
      if (!cur) return null;
      var c = cur.cloneNode(true), h = document.createElement("span");
      c.className = "lgc"; h.className = "vh"; h.setAttribute("lang", "en-IN"); h.textContent = "Language: ";
      s.appendChild(h); s.appendChild(c); w.appendChild(ul); d.appendChild(s); d.appendChild(w);
      nav.insertBefore(d, document.getElementById("theme"));   // ledger P5: where page() puts it
      nav.parentNode.classList.add("has-lng");
      return d;
    }
  })();

  // Segment groups (div.seg of toggle buttons): one Tab stop per group (roving tabindex) and the arrow keys,
  // Home and End move the choice, as a radio group does. Buttons keep aria-pressed.
  function rove(seg) {
    var bs = seg.querySelectorAll("button");
    if (!bs.length) return;
    var on = seg.querySelector('button[aria-pressed="true"]') || bs[0];
    [].forEach.call(bs, function (b) { b.tabIndex = b === on ? 0 : -1; });
  }
  function roveAll() { document.querySelectorAll(".seg").forEach(rove); }
  document.addEventListener("keydown", function (e) {
    var b = e.target && e.target.closest && e.target.closest(".seg button");
    if (!b || e.altKey || e.ctrlKey || e.metaKey) return;
    var k = e.key, bs = [].slice.call(b.parentNode.querySelectorAll("button")), i = bs.indexOf(b), j;
    if (k === "ArrowRight" || k === "ArrowDown") j = (i + 1) % bs.length;
    else if (k === "ArrowLeft" || k === "ArrowUp") j = (i - 1 + bs.length) % bs.length;
    else if (k === "Home") j = 0;
    else if (k === "End") j = bs.length - 1;
    else return;
    e.preventDefault();
    if (j === i) return;
    bs[j].tabIndex = 0; bs[j].focus();
    bs[j].click();
    rove(b.parentNode);
  });
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", roveAll); else roveAll();
  try {
    new MutationObserver(function (ms) {
      var seen = [];
      ms.forEach(function (m) {
        var t = m.target, s = m.type === "attributes" ? t.closest && t.closest(".seg") : null;
        if (s && seen.indexOf(s) < 0) { seen.push(s); rove(s); }
        else if (m.type === "childList") roveAll();
      });
    }).observe(document.documentElement, { subtree: true, childList: true, attributes: true, attributeFilter: ["aria-pressed"] });
  } catch (e) {}
  TB.saveList = function () {
    try {
      localStorage.setItem("tb-list", JSON.stringify(TB.list));
    } catch (e) { TB.fullNotice(); }
    TB.showMine();
  };
  TB.toggle = function (slug) {
    var i = TB.list.indexOf(slug);
    if (i >= 0) TB.list.splice(i, 1);
    else TB.list.push(slug);
    TB.saveList();
    return i < 0;
  };
  // "Recent" for a calculator with its own script: tb-t-<slug> as {v, at, name, summary} and the slug first in
  // tb-t-index (newest first, at most 60), as tools.js writes them. v null drops both. bump false keeps the
  // time and the order (the page only opened, or the year changed) and refreshes the summary.
  TB.recent = function (slug, v, summary, bump) {
    try {
      var key = "tb-t-" + slug, ix0 = [];
      try { ix0 = JSON.parse(localStorage.getItem("tb-t-index") || "[]"); } catch (e) {}
      var ix = (Array.isArray(ix0) ? ix0 : []).filter(function (s) { return typeof s === "string" && s !== slug; });
      if (!v) {
        if (localStorage.getItem(key) != null) localStorage.removeItem(key);
        if (Array.isArray(ix0) && ix0.indexOf(slug) >= 0) localStorage.setItem("tb-t-index", JSON.stringify(ix));
        return;
      }
      var cur = null; try { cur = JSON.parse(localStorage.getItem(key) || "null"); } catch (e) {}
      if (!bump && !cur) return;
      var h = document.querySelector("h1");
      localStorage.setItem(key, JSON.stringify({ v: v, at: bump || !cur || typeof cur.at !== "number" ? Date.now() : cur.at,
        name: h ? h.textContent.trim() : slug, summary: String(summary || "").replace(/\s+/g, " ").trim() }));
      if (bump) { ix.unshift(slug); localStorage.setItem("tb-t-index", JSON.stringify(ix.slice(0, 60))); }
    } catch (e) { if (TB.fullNotice) TB.fullNotice(e); }
  };
  TB.copyText = function (text, btn) {
    var was = btn.textContent;
    var done = function (ok) {
      btn.textContent = ok ? "Copied" : "Copy didn’t work here";
      setTimeout(function () {
        btn.textContent = was;
      }, 1600);
    };
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(text).then(function () { done(true); }, function () { done(false); });
    } else {
      var t = document.createElement("textarea");
      t.value = text;
      t.setAttribute("readonly", "");
      t.style.position = "fixed";
      t.style.opacity = "0";
      document.body.appendChild(t);
      t.select();
      var ok = false;
      try { ok = document.execCommand("copy"); } catch (e) {}
      t.remove();
      done(ok);
    }
  };
  TB.whatsapp = function (text) {
    window.open("https://wa.me/?text=" + encodeURIComponent(text), "_blank", "noopener");
  };

  // Calendar file: one all-day event per deadline, with reminders a week and a day before.
  // Fold a content line to 75 octets (continuation lines start with a space), never splitting a character.
  TB.icsFold = function (line) {
    var out = [], cur = "", n = 0, lim = 75;
    Array.from(line).forEach(function (ch) {
      var w = unescape(encodeURIComponent(ch)).length;
      if (n + w > lim) { out.push(cur); cur = " "; n = 1; lim = 75; }
      cur += ch; n += w;
    });
    out.push(cur);
    return out.join("\r\n");
  };
  TB.icsText = function (events) {
    var stamp = new Date().toISOString().replace(/[-:]/g, "").replace(/\.\d+/, "");
    var esc = function (s) { return String(s).replace(/[\\,;]/g, "\\$&").replace(/\n/g, "\\n"); };
    var L = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//TaxBachat//EN", "CALSCALE:GREGORIAN"];
    events.forEach(function (e) {
      var d = e.iso.replace(/-/g, "");
      var next = new Date(+d.slice(0, 4), +d.slice(4, 6) - 1, +d.slice(6) + 1);
      var end = "" + next.getFullYear() + String(next.getMonth() + 1).padStart(2, "0") + String(next.getDate()).padStart(2, "0");
      L.push("BEGIN:VEVENT", "UID:" + e.slug + "-" + d + "@taxbachat", "DTSTAMP:" + stamp,
        "DTSTART;VALUE=DATE:" + d, "DTEND;VALUE=DATE:" + end,
        "SUMMARY:" + esc("Last day: " + e.name), "DESCRIPTION:" + esc(e.line + " " + TB.site + "/" + e.slug + "/"),
        "URL:" + TB.site + "/" + e.slug + "/",
        "BEGIN:VALARM", "ACTION:DISPLAY", "DESCRIPTION:" + esc(e.name + " is due in a week"), "TRIGGER:-P7D", "END:VALARM",
        "BEGIN:VALARM", "ACTION:DISPLAY", "DESCRIPTION:" + esc(e.name + " is due tomorrow"), "TRIGGER:-P1D", "END:VALARM",
        "END:VEVENT");
    });
    L.push("END:VCALENDAR");
    return L.map(TB.icsFold).join("\r\n") + "\r\n";
  };
  TB.ics = function (events, filename) {
    var a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([TB.icsText(events)], { type: "text/calendar" }));
    a.download = filename || "tax-deadlines.ics";
    document.body.appendChild(a);
    a.click();
    a.remove();
  };

  // Today's date in India (Asia/Kolkata, no daylight saving), as YYYY-MM-DD, whatever the browser's time zone is.
  // The optional argument is a moment (ms or Date) to use instead of now, for tests.
  TB.todayIST = function (now) {
    var ms = now == null ? Date.now() : now instanceof Date ? now.getTime() : now;
    return new Date(ms + 330 * 6e4).toISOString().slice(0, 10);
  };
  // Days left to a date: the difference in calendar days in India. 0 on the day itself, negative after it.
  TB.daysLeft = function (iso, now) {
    return Math.round((Date.parse(iso + "T00:00:00Z") - Date.parse(TB.todayIST(now) + "T00:00:00Z")) / 864e5);
  };
  // The small-savings quarter (config.RATE_QTR), from data-rateq="end|label" on the root tag. rateNote() is the line
  // for results drawn by a script: after the quarter's last day it says these were that quarter's rates.
  var rq = (root.getAttribute("data-rateq") || "|").split("|");
  TB.rateQ = { end: rq[0], label: rq[1] };
  TB.rateNote = function (short, now) {
    var past = rq[0] && TB.daysLeft(rq[0], now) < 0;
    return (past ? "These were the rates for " + rq[1] + ". " : "") +
      (short ? "Check" : "Rates are reset every quarter; check") + " the current rate on India Post or the National Savings Institute.";
  };
  // Dated text, all by India time. [data-until]: built hidden; shown up to and including its last day, removed after it.
  // [data-from]: built hidden; shown from that day on (a note that something has ended).
  function dated() {
    document.querySelectorAll("[data-until]").forEach(function (el) {
      if (TB.daysLeft(el.getAttribute("data-until")) >= 0) { if (!el.hasAttribute("data-from")) el.hidden = false; }
      else el.parentNode.removeChild(el);
    });
    document.querySelectorAll("[data-from]").forEach(function (el) {
      if (TB.daysLeft(el.getAttribute("data-from")) <= 0) el.hidden = false;
    });
  }
  // The next advance tax date (advance tax guide and calculator), from the instalment table in data-atnext
  // ("iso|15 June 2026|15%;..."). Runs before dated(), which removes it after 31 March.
  function atnext() {
    document.querySelectorAll("[data-atnext]").forEach(function (el) {
      var rows = el.getAttribute("data-atnext").split(";").map(function (r) { return r.split("|"); });
      var last = rows[rows.length - 1], next = null, p = el.querySelector("p"), calc = el.getAttribute("data-calc");
      for (var i = 0; i < rows.length && !next; i++) if (TB.daysLeft(rows[i][0]) >= 0) next = rows[i];
      if (next) {
        var n = TB.daysLeft(next[0]);
        p.innerHTML = "<b>Next advance tax date: " + next[1] + "</b>" + (n === 0 ? ", today" : ", in " + n + (n === 1 ? " day" : " days")) +
          ". By then, " + next[2] + " of the year’s advance tax in all" +
          (next === last ? "." : " (presumptive income: all of it by " + last[1] + ").");
      } else {
        p.innerHTML = "<b>All advance tax dates for " + el.getAttribute("data-year") + " have passed.</b> " +
          (calc ? "See the <a href=\"" + calc + "\">advance tax calculator</a> for the interest." : "The calculator below works out the interest.");
      }
    });
  }
  function countdowns() {
    document.querySelectorAll("[data-left]").forEach(function (el) {
      var n = TB.daysLeft(el.getAttribute("data-left"));
      el.textContent = n > 1 ? n + " days left" : n === 1 ? "1 day left" : n === 0 ? "Today is the last day" : "Closed for this year";
    });
    document.querySelectorAll("[data-days]").forEach(function (el) {
      var n = TB.daysLeft(el.getAttribute("data-days"));
      if (n >= 0) el.textContent = n === 0 ? ", today" : ", in " + n + (n === 1 ? " day" : " days");
    });
  }

  function refresh() {
    readList();
    TB.showMine();
    TB.onFresh.forEach(function (f) { f(); });
  }
  addEventListener("pageshow", function (e) {
    if (!e.persisted) return;
    refresh();
    closeMenus();
    readTheme();
    readSkin();
    paintTheme();
    paintSkin();
    paintYear(true);
  });
  addEventListener("storage", function (e) {
    if (e.key === "tb-list") refresh();
    if (e.key === "tb-theme") { readTheme(); paintTheme(); }
    if (e.key === "tb-skin" || e.key === null) { readSkin(); paintSkin(); }
    if (e.key === "tb-year" || e.key === null) paintYear(true);
  });

  document.addEventListener("click", function (e) {
    var t = e.target.closest && e.target.closest("[data-saveall],[data-wa],#save,[data-ics-one],[data-copy-from]");
    if (!t) return;
    if (t.hasAttribute("data-saveall")) {
      t.getAttribute("data-saveall").split(" ").forEach(function (s) {
        if (s && TB.list.indexOf(s) < 0) TB.list.push(s);
      });
      TB.saveList();
      location.href = TB.base + "my-list/";
    } else if (t.hasAttribute("data-wa")) {
      TB.whatsapp(t.getAttribute("data-wa"));
    } else if (t.id === "save") {
      TB.toggle(t.getAttribute("data-slug"));
      paintSave();
    } else if (t.hasAttribute("data-ics-one")) {
      TB.ics([JSON.parse(t.getAttribute("data-ics-one"))], t.getAttribute("data-file") || "tax-deadline.ics");
    } else if (t.hasAttribute("data-copy-from")) {
      var src = document.getElementById(t.getAttribute("data-copy-from"));
      if (src) TB.copyText(src.value || src.textContent, t);
    }
  });

  function paintSave() {
    var b = document.getElementById("save");
    if (!b) return;
    var on = TB.list.indexOf(b.getAttribute("data-slug")) >= 0;
    b.setAttribute("aria-pressed", on);
    b.textContent = on ? "Saved to my list" : "Save to my list";
  }
  TB.onFresh.push(paintSave);

  // ---- Share card: TB.card({title, big, sub, lines, regime, text}) opens a preview of a PNG the person can share
  // or download. Callers pass only a saving and a regime, never a salary or other personal figure: the card draws
  // exactly the strings it is given (and the wordmark and site address). It is drawn in the site's light colours
  // whatever theme is on. TB.card.draw(o, "sq" | "wide") returns the canvas; TB.card.text(o, "wa" | "li" | "x")
  // the ready-to-paste text; TB.card.mount(el, o) puts the preview and buttons into an element.
  var CARD = (TB.card = function (o) { return CARD.open(o); });
  CARD.sizes = { sq: [1080, 1080], wide: [1200, 630] };
  CARD.regimeName = function (r) {
    var s = String(r || "").toLowerCase();
    return s.indexOf("new") === 0 ? "New regime" : s.indexOf("old") === 0 ? "Old regime" : "";
  };
  CARD.text = function (o, kind) {
    o = o || {};
    var url = o.url || TB.site + "/", core = o.text || [o.title, o.big, o.sub].filter(Boolean).join(" ");
    var lines = (o.lines || []).filter(Boolean);
    if (kind === "x") {
      var room = 280 - url.length - 14;
      core = core.length > room ? core.slice(0, room - 1).replace(/\s+\S*$/, "") + "…" : core;
      return core + ". " + url + " #IncomeTax";
    }
    if (kind === "li") {
      return core + "." + (lines.length ? "\n\n" + lines.map(function (l) { return "• " + l; }).join("\n") : "") +
        "\n\nIt took a minute, it is free, and nothing you type leaves your browser: " + url + "\n\n#IncomeTax #TaxPlanning #India";
    }
    return "*" + core + ".*" + (lines.length ? "\n" + lines.map(function (l) { return "• " + l; }).join("\n") : "") +
      "\n\nWork out yours, free and private: " + url;
  };
  // seo-perf PX9: drawing the card (CARD.draw), its preview and buttons (CARD.mount) and the dialog (CARD.open) are in
  // site-extra.js. Until it is in, TB.card(o) opens the dialog when it arrives and TB.card.mount(el, o) returns a stand-in
  // that fills el then (its set/redraw/canvas pass through once it has).
  CARD.open = function (o) { TB.extra(function () { CARD.open(o); }); };
  CARD.mount = function (el, o) {
    var real = null;
    TB.extra(function () { real = CARD.mount(el, o); });
    return { redraw: function () { if (real) real.redraw(); }, set: function (n) { o = n; if (real) real.set(n); },
      canvas: function () { return real ? real.canvas() : null; } };
  };
  // The card both calculators use. saving is rupees; none or less returns null (no card for no saving).
  CARD.saving = function (saving, how, regime) {
    if (!(saving > 0)) return null;
    var amt = TB.inr(Math.round(saving), true);
    return { title: "I legally cut my tax", big: amt, sub: how, regime: regime, text: "I legally cut my tax by " + amt + " " + how };
  };

  // ---- Privacy line: near every result, a short promise with a link to what it means.
  function privacy() {
    document.querySelectorAll(".plate.out").forEach(function (p) {
      if (p.querySelector(".tb-priv")) return;
      var q = document.createElement("p");
      q.className = "small tb-priv";
      q.innerHTML = 'Runs in your browser. Nothing you type leaves this device. <a href="' + TB.base + 'privacy/">What that means</a>';
      p.appendChild(q);
    });
  }


  // Scrollable tables: reachable and named for keyboard and screen-reader users; age fields suit a number pad.
  var seenT = {};
  function a11yPass(scope) {
    (scope || document).querySelectorAll("main table").forEach(function (t) {
      if (t.closest(".tscroll")) return;
      var w = document.createElement("div"); w.className = "tscroll"; w.style.marginTop = "0";
      t.parentNode.insertBefore(w, t); w.appendChild(t);
    });
    (scope || document).querySelectorAll(".tscroll:not([data-a11y])").forEach(function (el) {
      el.setAttribute("data-a11y", "1");
      if (!el.hasAttribute("tabindex")) el.setAttribute("tabindex", "0");
      if (!el.hasAttribute("role")) el.setAttribute("role", "region");
      if (!el.hasAttribute("aria-label")) {
        var c = el.querySelector("caption"), h = el.previousElementSibling;
        var t = c ? c.textContent : h && /^H[1-6]$/.test(h.tagName) ? h.textContent : "";
        if (!t) {   // no caption or heading: name it from its first header cell, then number repeats
          var th = el.querySelector("th");
          t = th && th.textContent.trim() ? "Table: " + th.textContent : "Table";
        }
        t = t.replace(/\s+/g, " ").trim();
        seenT[t] = (seenT[t] || 0) + 1;
        el.setAttribute("aria-label", t + (seenT[t] > 1 ? " " + seenT[t] : "") + " (scrollable)");
      }
    });
    (scope || document).querySelectorAll('input[inputmode="decimal"]').forEach(function (i) {
      if (/(^|-)age$/.test(i.id) || i.getAttribute("data-f") === "age") i.setAttribute("inputmode", "numeric");
    });
  }
  a11yPass();
  if (window.MutationObserver) {
    var pend = 0;
    new MutationObserver(function () { if (!pend) pend = setTimeout(function () { pend = 0; a11yPass(); }, 50); })
      .observe(document.body, { childList: true, subtree: true });
  }

  // Works offline and installable: a service worker for /taxbachat/ only (never the root site) keeps visited pages on this device.
  TB.pwa = { key: function (u) { try { var x = new URL(u, location.href); return x.origin + x.pathname; } catch (e) { return String(u); } }, saved: false, prompt: null };
  // seo-perf PX9: the note and the button are drawn by site-extra.js (TB.x.offlineNote, TB.x.installButton).
  function offlineNote() { TB.extra(function () { TB.x.offlineNote(); }); }
  function installButton() { TB.extra(function () { TB.x.installButton(); }); }
  if ("serviceWorker" in navigator && window.self === window.top && /^(https:|http:)$/.test(location.protocol)) {
    navigator.serviceWorker.addEventListener("message", function (e) {
      if (e.data && e.data.t === "saved" && TB.pwa.key(e.data.url) === TB.pwa.key(location.href)) { TB.pwa.saved = true; offlineNote(); }
    });
    window.addEventListener("load", function () {
      // Scope is the TaxBachat folder only, so the portfolio at the site root is not touched.
      navigator.serviceWorker.register(TB.base + "sw.js", { scope: TB.base }).then(function () { return navigator.serviceWorker.ready; })
        .then(function (r) { if (r.active) r.active.postMessage({ t: "save", url: location.href }); })
        .catch(function () {});
    });
  }
  window.addEventListener("beforeinstallprompt", function (e) { e.preventDefault(); TB.pwa.prompt = e; installButton(); });
  window.addEventListener("appinstalled", function () { TB.pwa.prompt = null; var b = document.getElementById("tb-install"); if (b) b.remove(); });

  // ---- Print summary, shared by tools.js and the quick calculators (calc.js, the salary pages, the salary simulator). At print time a short
  // sheet goes in: the date printed, the inputs as label: value pairs, and a footer that says this is information, not
  // advice, and not an official computation or form. TB.printDrop() takes it out again after printing.
  // The words go through TB.t (the page's language once assets/i18n.js has run; English as it is otherwise), so every
  // language's table carries them (tools/i18n/README.md, "Runtime"). TB.tf fills {name} slots after translating.
  TB.tf = function (s, o) { return TB.t(s).replace(/\{(\w+)\}/g, function (m, k) { return o && o[k] != null ? o[k] : m; }); };
  // The date in the page's language, always with Latin digits (-u-nu-latn); en-IN on an English page or if unknown.
  TB.dateLong = function (d) {
    var tag = root.getAttribute("lang") || "en-IN", o = { day: "numeric", month: "long", year: "numeric" };
    try { return d.toLocaleDateString(/^en/.test(tag) ? "en-IN" : tag + "-IN-u-nu-latn", o); } catch (e) { return d.toLocaleDateString("en-IN", o); }
  };
  TB.printDrop = function () {
    document.querySelectorAll(".tps").forEach(function (n) { n.remove(); });
    document.querySelectorAll("form.tps-on").forEach(function (f) { f.classList.remove("tps-on"); });
  };
  // The tax year the result is for: from the result's heading, else the year picked in the header.
  TB.printYear = function (out) {
    var h = out && out.querySelector("h2"), m = h && h.textContent.match(/20\d\d-\d\d/);
    if (m) return m[0];
    var n = TB.yc, y = TB.year ? TB.year() : ""; TB.yc = n; return y;   // a peek, not a read the tool should count
  };
  // Inputs of a plain form, by their <label> or aria-label: typed fields that are not empty, and selects, radios,
  // ticks and segmented buttons that were changed from how the page came.
  TB.printRows = function (form) {
    var rows = [], seen = {};
    var clean = function (el) { if (!el) return ""; var c = el.cloneNode(true); c.querySelectorAll("small").forEach(function (s) { s.remove(); }); return c.textContent.replace(/\s+/g, " ").trim(); };
    var labelOf = function (el) {
      var l = el.id && form.querySelector('label[for="' + el.id + '"]');
      if (l) return clean(l);
      if (el.getAttribute("aria-label")) return el.getAttribute("aria-label");
      var fld = el.closest(".fld"), lb = fld && fld.querySelector("label");
      if (lb && !lb.contains(el)) return clean(lb);
      var g = el.closest("[role=radiogroup],fieldset"), lg = g && (g.getAttribute("aria-label") || clean(g.querySelector("legend")));
      return lg || el.name || el.id || "";
    };
    form.querySelectorAll("input,select,[data-seg],.seg").forEach(function (el) {
      if (el.closest("[hidden]") || el.type === "hidden" || el.type === "button" || el.type === "submit") return;
      var lab, val;
      if (el.matches("[data-seg],.seg")) {
        if (seen.s && seen.s.indexOf(el) >= 0) return; (seen.s = seen.s || []).push(el);
        var bs = el.querySelectorAll("button"), on = el.querySelector('button[aria-pressed="true"]');
        if (!on || on === bs[0]) return;
        lab = el.getAttribute("aria-label") || labelOf(el); val = on.textContent.trim();
      } else if (el.tagName === "SELECT") {
        var op = el.options[el.selectedIndex];
        if (!op || op.defaultSelected || (el.selectedIndex === 0 && ![].some.call(el.options, function (o) { return o.defaultSelected; }))) return;
        lab = labelOf(el); val = op.textContent.trim();
      } else if (el.type === "radio") {
        if (!el.checked || el.defaultChecked || seen["r" + el.name]) return; seen["r" + el.name] = 1;
        var rl = el.closest("label"); lab = labelOf(el.closest("[role=radiogroup],fieldset") || el); val = clean(rl) || el.value;
        if (el.closest("header")) return;
      } else if (el.type === "checkbox") {
        if (el.checked === el.defaultChecked) return;
        lab = labelOf(el); val = TB.t(el.checked ? "Yes" : "No");
      } else {
        val = el.value.trim();
        if (!val) return;
        lab = labelOf(el);
        if (el.inputMode === "decimal" || el.getAttribute("inputmode") === "decimal") { var nv = TB.tax && TB.tax.parse ? TB.tax.parse(val) : +val.replace(/,/g, ""); if (isFinite(nv) && nv) val = nv.toLocaleString("en-IN"); }
      }
      if (lab) rows.push([lab, String(val)]);
    });
    return rows;
  };
  // o: {form, out, year, rows}. rows defaults to TB.printRows(form). The words are in the page's language (TB.t).
  TB.printSummary = function (o) {
    TB.printDrop();
    var form = o.form, out = o.out; if (!out) return;
    var rows = o.rows || (form ? TB.printRows(form) : []);
    var yr = o.year == null ? TB.printYear(out) : o.year;
    var day = TB.dateLong(new Date());
    var mk = function (tag, cls) { var n = document.createElement(tag); n.className = "tps " + cls; n.setAttribute("aria-hidden", "true"); return n; };
    var head = mk("div", "tps-h");
    head.innerHTML = "<p>" + TB.esc(TB.tf("Printed on {day}", { day: day })) + "</p>";
    var h1 = document.querySelector("main h1");
    if (h1 && h1.parentNode) h1.parentNode.insertBefore(head, h1.nextSibling); else if (form) form.parentNode.insertBefore(head, form);
    if (rows.length && form) {
      var box = mk("div", "tps-in");
      box.innerHTML = "<h2>" + TB.esc(TB.t("Your inputs")) + "</h2><dl>" +
        rows.map(function (r) { return "<div><dt>" + TB.esc(r[0]) + "</dt><dd>" + TB.esc(r[1]) + "</dd></div>"; }).join("") + "</dl>";
      form.insertBefore(box, form.firstChild);
      form.classList.add("tps-on");   // print shows this list in place of the form's fields
    }
    var foot = mk("p", "tps-f");
    foot.textContent = TB.t("Information, not advice. Not an official computation or form.") + " " +
      TB.tf(yr ? "Made with TaxBachat on {day}; figures for tax year {year}." : "Made with TaxBachat on {day}.", { day: day, year: yr });
    out.appendChild(foot);
  };
  // For a quick calculator: show its (server-rendered, hidden) print button and add the summary around printing.
  TB.printWire = function (form, out, btn) {
    if (!form || !out) return;
    if (btn) { btn.hidden = false; btn.addEventListener("click", function (e) { e.preventDefault(); window.print(); }); }
    window.addEventListener("beforeprint", function () { TB.printSummary({ form: form, out: out }); });
    window.addEventListener("afterprint", TB.printDrop);
  };

  // Accessibility: calculator results are a polite live region (role=status), and calculator pages, where the form
  // comes after the heading and intro, get a "Skip to calculator" link next to "Skip to content".
  function a11yCalc() {
    var outs = document.querySelectorAll(".calc .out");
    for (var i = 0; i < outs.length; i++) {
      if (!outs[i].getAttribute("role")) outs[i].setAttribute("role", "status");
      if (!outs[i].getAttribute("aria-live")) outs[i].setAttribute("aria-live", "polite");
    }
    var form = document.querySelector("main .calc form"), skip = document.querySelector("a.skip");
    if (!form || !skip || document.querySelector("a.skip-calc")) return;
    if (!form.id) form.id = "calcform";
    if (!form.hasAttribute("tabindex")) form.setAttribute("tabindex", "-1");
    var a = document.createElement("a");
    a.className = "skip skip-calc";
    a.href = "#" + form.id;
    a.textContent = TB.t("Skip to calculator");   // assets/i18n.js translates it on its first walk of the page
    skip.parentNode.insertBefore(a, skip.nextSibling);
  }

  // ==== Amount in words (round 60): a small readout under every rupee field on a calculator ("₹15 lakh") ====
  // Style: the largest Indian unit that fits (thousand, lakh, crore) with up to 2 decimals, as T.lakh writes
  // amounts: 1,25,000 is "₹1.25 lakh", 2,30,00,000 is "₹2.3 crore". When 2 decimals don't hold the amount exactly it
  // is rounded and starts "about" (12,34,56,789 is "about ₹12.35 crore"; 99,999 is "about ₹1 lakh"). Under 1,000 it
  // is the amount itself. Blank, zero and anything not understood show nothing. A loss shows a minus (−₹2 lakh).
  // Translated pages: assets/i18n.js puts the words into the page's language (the "about ₹1.5 lakh" patterns of its table).
  // Which fields: the existing rupee-field marker, an amount field from build.py fld() (.fld input, kind num: no
  // data-dec, no data-kind; not an age, which gets inputmode="numeric"), less fields whose label asks for a count
  // (days, months, years, children, members, shares, a percentage, an age). data-nowords on an input opts it out.
  // Screen readers: the readout is the input's aria-describedby, read with the field; it is not a live region (the
  // result panel already is one, and a second voice on every key would only repeat the typing). Placed with
  // position:absolute over the row's bottom rule, so showing or hiding it never moves anything (site.css .fwords).
  var AW_UNITS = [[1e7, "crore"], [1e5, "lakh"], [1e3, "thousand"]];
  var awNF = null;
  function awFmt(x) {
    if (awNF === null) { try { awNF = new Intl.NumberFormat("en-IN", { maximumFractionDigits: 2 }); } catch (e) { awNF = false; } }
    return awNF ? awNF.format(x) : String(Math.round(x * 100) / 100);
  }
  TB.amtWords = function (n) {
    n = +n;
    if (!isFinite(n) || n === 0) return "";
    var a = Math.abs(n), s = n < 0 ? "−" : "", r = Math.round(a * 100) / 100, u = 1, name = "", i;
    for (i = 0; i < AW_UNITS.length; i++) {
      if (a >= AW_UNITS[i][0]) {
        u = AW_UNITS[i][0]; name = AW_UNITS[i][1]; r = Math.round(a / u * 100) / 100;
        // 99,999 rounds to "100 thousand": say it in the next unit up instead.
        if (r >= 100 && i > 0) { u = AW_UNITS[i - 1][0]; name = AW_UNITS[i - 1][1]; r = Math.round(a / u * 100) / 100; }
        break;
      }
    }
    if (r === 0) return "";
    var exact = Math.abs(r - a / u) < 1e-9;
    return (exact ? "" : "about ") + s + "₹" + awFmt(r) + (name ? " " + name : "");
  };
  // Count labels start with what is counted ("Days in India", "Children living in a hostel", "Tenure, months") or ask
  // for an age; rupee labels such as "Rent a month" or "Children’s tuition fees" don't match.
  var AW_SKIP = new RegExp("^(days|children(?![’'])|kids|members|people|number of|shares (sold|vested|withheld|you exercised)|" +
    "which vest|disability percentage|months|years|tenure|new tenure|lock-in left|month you|current month|(or )?close the loan after|" +
    "paid after|from year|compare over|plan until|salary months|job switch: months|kilometres|meals|emis paid so far|employers in the year)\\b|\\bage\\b|" +
    ", (months|years|days)$", "i");
  // A translated page keeps each label's English in data-en (tools/i18n/site.py), so the test is the English page's.
  function awLabel(el) {
    var l = el.id && document.querySelector('label[for="' + el.id + '"]'), t = "";
    if (!l) return "";
    if (l.hasAttribute("data-en")) return l.getAttribute("data-en");
    for (var c = l.firstChild; c; c = c.nextSibling) if (c.nodeType === 3 || (c.nodeType === 1 && c.tagName !== "SMALL")) t += c.textContent;
    return t.replace(/\s+/g, " ").trim();
  }
  function awIs(el) {
    if (!el || el.tagName !== "INPUT" || el.type !== "text" || !el.parentNode || !el.parentNode.classList || !el.parentNode.classList.contains("fld")) return false;
    if (el.hasAttribute("data-dec") || el.hasAttribute("data-kind") || el.hasAttribute("data-nowords") || el.getAttribute("inputmode") === "numeric") return false;
    if (el.getAttribute("inputmode") !== "decimal" && !el.hasAttribute("data-neg")) return false;
    if (el._aw != null) return el._aw;
    return (el._aw = !AW_SKIP.test(awLabel(el)));
  }
  function awSlot(el) {
    var id = (el.id || "f") + "-w", w = document.getElementById(id);
    if (w) return w;
    w = document.createElement("span");
    w.className = "fwords"; w.id = id; w.hidden = true;
    el.parentNode.appendChild(w);
    var d = (el.getAttribute("aria-describedby") || "").split(/\s+/).filter(Boolean);
    if (d.indexOf(id) < 0) { d.push(id); el.setAttribute("aria-describedby", d.join(" ")); }
    return w;
  }
  // Show or hide one field's readout from its value (also called by tools.js T.read, so values a script fills in follow).
  TB.awPaint = function (el) {
    if (!awIs(el)) return;
    var w = awSlot(el), info = {}, t = "";
    if (TB.tax && TB.tax.parse) {
      var x = TB.tax.parse(el.value, { neg: el.hasAttribute("data-neg"), info: info });
      if (!info.bad && !info.capped) t = TB.amtWords(x);
    }
    if (w.textContent !== t) w.textContent = t;
    w.hidden = !t;
  };
  function awAll() {
    var a = document.querySelectorAll(".fld > input[type=text]");
    for (var i = 0; i < a.length; i++) TB.awPaint(a[i]);
  }
  function amtWords() {
    if (!document.querySelector(".fld > input[type=text]")) return;
    ["input", "change", "focusin"].forEach(function (ev) { document.addEventListener(ev, function (e) { TB.awPaint(e.target); }); });
    awAll();
    window.addEventListener("load", awAll);   // values a page script filled in from a saved visit or a shared link
  }
  // ==== end amount in words ====

  TB.showMine();
  privacy();
  paintTheme();
  readSkin();
  paintSkin();
  paintYear(false);
  atnext();
  dated();
  countdowns();
  paintSave();
  a11yCalc();
  amtWords();   // round 60: amount in words
})();
// A tool page whose script never started: say so once everything has loaded (tools.js removes the note when it starts).
window.addEventListener("load", function () { var n = document.getElementById("tnoload"); if (n) n.className += " on"; });
/* ---- BEGIN ledger P5 ---- the phone's bottom bar (tools/_botbar.py) and the tax year's place on phones */
(function () {
  var D = document, root = D.documentElement;
  // The tax year is in the header bar on wide screens and in the menu's first row under 760px. site.css already hides
  // it in the bar there, so nothing on the page moves.
  var yr = D.getElementById("tb-yr"), row = D.getElementById("yrow"), next = yr && yr.nextSibling;
  if (yr && row && window.matchMedia) {
    var phone = matchMedia("(max-width:760px)");
    var place = function () {
      if (phone.matches) row.appendChild(yr); else if (yr.parentNode === row) next.parentNode.insertBefore(yr, next);
      row.hidden = !phone.matches;
    };
    place();
    if (phone.addEventListener) phone.addEventListener("change", place); else if (phone.addListener) phone.addListener(place);
  }
  if (!D.getElementById("botbar")) return;
  // While a text field has the focus (an on-screen keyboard is open), the bar is out of the way. The short wait before it
  // comes back keeps it still when the focus goes from one field to the next.
  var typing = function (e) {
    return !!e && e.nodeType === 1 && (e.isContentEditable || e.nodeName === "TEXTAREA" ||
      e.nodeName === "INPUT" && !/^(checkbox|radio|range|button|submit|reset|file|color|image)$/.test(e.type));
  };
  var sync = function () { root.classList.toggle("typing", typing(D.activeElement)); };
  D.addEventListener("focusin", function (e) { if (typing(e.target)) sync(); });
  D.addEventListener("focusout", function () { setTimeout(sync, 150); });
  sync();
  // Search: /#search puts the cursor in the home page's search box.
  var find = function () {
    var t = D.getElementById("search");
    if (t && !typing(t)) t = t.querySelector("input");
    if (t) t.focus();
  };
  var asked = function () { if (location.hash === "#search") find(); };
  addEventListener("hashchange", asked);
  D.getElementById("botbar").addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[href$='#search']");
    if (a && location.hash === "#search" && a.pathname === location.pathname) setTimeout(find, 0);   // no hashchange then
  });
  if (D.readyState === "complete") asked(); else addEventListener("load", asked);
})();
/* ---- END ledger P5 ---- */
