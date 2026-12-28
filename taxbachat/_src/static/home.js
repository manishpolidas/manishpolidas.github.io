/* TaxBachat home page: the savings scale and the filters. */
(function () {
  var TB = window.TB;
  var $ = function (s) { return document.querySelector(s); };
  var $$ = function (s) { return Array.prototype.slice.call(document.querySelectorAll(s)); };
  var DATA = JSON.parse($("#tb-data").textContent);
  var SITE = TB.site;

  /* ---------- The scale: every break with a figure, on one rupee scale ---------- */
  var R = (function () {
    var svg = $("#rsvg");
    var PTS = DATA.pts;
    var lo = Math.log10(300), hi = Math.log10(3e7);
    var byS = {};
    PTS.forEach(function (p) { byS[p[0]] = p; });
    var f = function (v) { return (Math.log10(Math.max(300, Math.min(3e7, v))) - lo) / (hi - lo); };
    var label = function (v, short) {
      if (v >= 1e7) return "₹" + v / 1e7 + (short ? "Cr" : " crore");
      if (v >= 1e5) return "₹" + v / 1e5 + (short ? "L" : " lakh");
      if (v >= 1e3) return "₹" + v / 1e3 + "k";
      return "₹" + v;
    };
    // seo-perf PX4: the scale is drawn once it is on screen and the browser is idle (not during page load); the
    // sweep and a hover redraw only the pin, and a square's tooltip (<title>) is added when the pointer reaches it.
    var self = { hover: DATA.pick, on: null, sweepX: null, onHover: null, ready: false };
    var geo = null;
    function count(on, list) {
      $("#rcount").textContent = (on ? list.length + " of " + PTS.length + " with a figure match your filters." : PTS.length + " breaks with a figure.") + " Pick one to see it.";
    }
    function pinHtml() {
      var on = self.on, cur = byS[self.hover];
      if (!geo || !cur || (on && !on[self.hover])) return { h: "", px: null };
      var W = geo.W, base = geo.base, px = geo.X(cur[2]);
      var cx = self.sweepX === null ? px : self.sweepX, right = cx > W * 0.58;
      var tx = right ? cx - 10 : cx + 10, an = right ? "end" : "start";
      return { px: px, h: '<path d="M' + cx + " 6V" + (base + 6) + '" stroke="#FF4A00" stroke-width="2"/><path d="M' + (cx - 5) +
        ' 0h10l-5 7z" fill="#FF4A00"/><text x="' + tx + '" y="20" text-anchor="' + an + '" font-size="15" font-weight="600">' +
        TB.esc(cur[1]) + '</text><text class="c" x="' + tx + '" y="40" text-anchor="' + an + '" font-size="19">up to ' +
        TB.inr(cur[2]) + "</text>" };
    }
    function drawPin() {
      var g = svg.querySelector("g.rp"), p = pinHtml();
      if (g) g.innerHTML = p.h;
      return p.px;
    }
    self.draw = function () {
      var on = self.on;
      var list = on ? PTS.filter(function (p) { return on[p[0]]; }) : PTS;
      count(on, list);
      if (!self.ready) return null;
      var W = svg.clientWidth, H = svg.clientHeight;
      if (!W) return null;
      var pad = 12, base = H - 34, step = W < 560 ? 6 : 7, sz = step - 2, cols = {}, sq = "";
      var X = function (v) { return pad + f(v) * (W - pad * 2); };
      geo = { W: W, base: base, X: X };
      for (var i = list.length - 1; i >= 0; i--) {
        var p = list[i], x = Math.round(X(p[2]) / step) * step, n = (cols[x] = (cols[x] || 0) + 1);
        sq += '<rect x="' + (x - sz / 2) + '" y="' + (base - 4 - n * step) + '" width="' + sz + '" height="' + sz +
          '" fill="' + (self.hover === p[0] ? "#FF4A00" : "#000") + '" data-s="' + p[0] + '"></rect>';
      }
      var minor = "";
      for (var k = 0; k <= 100; k++) minor += "M" + X(Math.pow(10, lo + (hi - lo) * k / 100)).toFixed(1) + " " + base + "v4";
      var ax = '<path d="' + minor + '" stroke="#585D65" stroke-width=".7"/>';
      [300, 1e3, 3e3, 1e4, 3e4, 1e5, 3e5, 1e6, 3e6, 1e7, 3e7].forEach(function (v) {
        var major = [1e3, 1e4, 1e5, 1e6, 1e7].indexOf(v) >= 0;
        if (W < 560 && !major) return;
        var x = X(v);
        ax += '<path d="M' + x + " " + base + "v" + (major ? 13 : 8) + '" stroke="#000" stroke-width="' + (major ? 1.4 : 1) + '"/>' +
          '<text class="c" x="' + x + '" y="' + (base + 28) + '" font-size="' + (major ? 15 : 13) + '" text-anchor="middle" fill="' +
          (major ? "#000" : "#585D65") + '">' + label(v, W < 560) + "</text>";
      });
      var pin = pinHtml();
      svg.innerHTML = '<path d="M' + pad + " " + base + "H" + (W - pad) + '" stroke="#000" stroke-width="1.6"/>' + ax + sq +
        '<g class="rp">' + pin.h + "</g>";
      return pin.px;
    };
    self.hot = function (s) {
      if (s === self.hover || !byS[s]) return;
      var old = self.hover;
      self.hover = s;
      if (self.ready) {
        var a = svg.querySelector('rect[data-s="' + old + '"]'), b = svg.querySelector('rect[data-s="' + s + '"]');
        if (a) a.setAttribute("fill", "#000");
        if (b) b.setAttribute("fill", "#FF4A00");
        drawPin();
      }
      if (self.onHover) self.onHover(s);
    };
    function sweep() {
      var end = self.draw();
      if (end === null || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
      var t0 = performance.now();
      var tick = function (now) {
        var p = Math.min(1, (now - t0) / 1100), e = 1 - Math.pow(1 - p, 3);
        self.sweepX = 12 + (end - 12) * e;
        drawPin();
        if (p < 1) requestAnimationFrame(tick);
        else { self.sweepX = null; drawPin(); }
      };
      requestAnimationFrame(tick);
    }
    // Draw (with the sweep) the first time the scale is on screen, when the browser has a moment.
    self.sweep = function () {
      var go = function () {
        if (self.ready) return;
        self.ready = true;
        (window.requestIdleCallback || function (f) { return setTimeout(f, 1); })(sweep, { timeout: 1500 });
      };
      if (!window.IntersectionObserver) return go();
      var io = new IntersectionObserver(function (es) {
        if (es.some(function (e) { return e.isIntersecting; })) { io.disconnect(); go(); }
      });
      io.observe(svg);
    };
    function tip(e) {
      var r = e.target, s = r.getAttribute && r.getAttribute("data-s");
      if (!s || !byS[s] || r.firstChild) return s;
      var t = document.createElementNS("http://www.w3.org/2000/svg", "title");
      t.textContent = byS[s][1] + ": up to " + TB.inr(byS[s][2]);
      r.appendChild(t);
      return s;
    }
    svg.addEventListener("mouseover", tip);
    svg.addEventListener("mousemove", function (e) {
      var s = tip(e);
      if (s) self.hot(s);
    });
    svg.addEventListener("click", function (e) {
      var s = e.target.getAttribute && e.target.getAttribute("data-s");
      if (s) location.href = TB.base + s + "/";
    });
    if (window.ResizeObserver) new ResizeObserver(function () { if (self.ready) self.draw(); }).observe(svg);
    return self;
  })();

  /* ---------- Rows and state ---------- */
  var fed = $("#fed");
  var rows = $$("#fed .it").map(function (e) {
    var d = e.dataset, b = +(d.b || 0);
    return {
      e: e, w: e.parentNode, slug: d.slug, c: d.c, f: d.f.split(" "), k: d.k, h: d.h, r: d.r, d: d.d || "", b: b,
      o: d.s === "ended" ? -3 : b || (d.k === "Tax-free later" ? -1 : -2),
      s: d.s || "open", n: "n" in d, cl: "cl" in d, l: d.l || "",
      name: e.querySelector(".nm").textContent, line: e.querySelector(".ds").textContent,
      law: (e.querySelector(".lw") || {}).textContent || "", basis: (e.querySelector(".upto em") || {}).textContent || "",
      rg: (e.querySelector(".rg") || {}).textContent || "",
      t: (e.textContent + " " + (d.x || "")).toLowerCase()
    };
  });
  var bySlug = {};
  rows.forEach(function (r) { bySlug[r.slug] = r; r.tn = r.t.replace(/\s+/g, ""); });
  var OPEN = rows.filter(function (r) { return r.s !== "ended"; }).length;
  var ORDER = { dec15: 1, dec31: 2, mar15: 3, mar31: 4, itr: 5, itrbiz: 5.5, event: 6, "": 9 };
  var ord = function (k) { return k in ORDER ? ORDER[k] : 8; };
  var DL = DATA.deadlines;
  var t = { q: "", rg: "", state: "", sort: "worth", cat: "all", who: [], k: "", h: "", w: "", v: "", n: false, o: false, c: false, m: false, more: false };
  // Rows un-saved while "Saved only" is on stay in view until the next filter change, so focus is not lost.
  var keepSaved = {};
  var isSaved = function (r) { return TB.list.indexOf(r.slug) >= 0 || !!keepSaved[r.slug]; };
  var sorted = "worth|";

  var P = new URLSearchParams(location.search);
  ["q", "rg", "state", "sort", "cat", "k", "h", "w", "v"].forEach(function (k) { if (P.get(k)) t[k] = P.get(k); });
  if (["worth", "soon", "az", "sec"].indexOf(t.sort) < 0) t.sort = "worth";
  if (P.get("who")) t.who = P.get("who").split(",");
  t.n = P.get("n") === "1";
  t.o = P.get("o") === "1";
  t.c = P.get("c") === "1";
  t.state = (t.state || "").toUpperCase();
  try {
    if (!P.toString()) {
      var saved = JSON.parse(localStorage.getItem("tb-f") || "{}");
      if (saved.state) t.state = saved.state;
      if (saved.who) t.who = saved.who;
      if (saved.rg) t.rg = saved.rg;
    }
  } catch (e) {}
  if (!DATA.states[t.state]) t.state = "";
  // ---- BEGIN ledger P2: the full list is folded under "See all"; a link or a saved filter that points into it opens it.
  var ALL = $("#all220");
  function inList() { try { return location.hash.length > 1 && !!ALL.querySelector(location.hash); } catch (e) { return false; } }
  function openList(go) {
    ALL.open = true;
    if (go) $("#list").scrollIntoView();
  }
  if (P.toString() || t.state || t.who.length || t.rg) ALL.open = true;
  if (inList()) openList(true);
  window.addEventListener("hashchange", function () { if (inList()) openList(true); });
  var printed = false;
  window.addEventListener("beforeprint", function () { if (!ALL.open) { ALL.open = printed = true; } });
  window.addEventListener("afterprint", function () { if (printed) { ALL.open = printed = false; } });
  // ---- END ledger P2

  // Search: every typed word has to be somewhere in the row (any order), punctuation ignored ("24b" finds "24(b)"),
  // a few everyday words mapped to the site's wording, and a missing last letter or two forgiven on long words.
  var SYN = { kiraya: ["rent", "kiraya"], mediclaim: ["health insurance", "mediclaim"], bima: ["insurance", "bima"], pf: ["provident fund", "pf"],
    sgb: ["sovereign gold", "sgb"], ssy: ["sukanya", "ssy"], wedding: ["marriage", "wedding"], shaadi: ["marriage", "shaadi"] };
  var loose = function (x) { return x.toLowerCase().replace(/[^a-z0-9₹]/g, ""); };
  // Words of a row: split on spaces and punctuation, plus each space-separated chunk with punctuation removed ("24(b)" -> "24b"),
  // so a typed word has to start a word ("rsu" no longer hides inside "pursue", "rent" not inside "current").
  function toks(x) {
    var o = {};
    x.toLowerCase().split(/\s+/).forEach(function (c) { var l = loose(c); if (l) o[l] = 1; });
    x.toLowerCase().split(/[^a-z0-9₹]+/).forEach(function (c) { if (c) o[c] = 1; });
    return Object.keys(o);
  }
  rows.forEach(function (r) { r.tl = loose(r.t); r.tk = toks(r.t); r.nk = toks(r.name); });
  var starts = function (tk, lx) { return tk.some(function (w) { return w.indexOf(lx) === 0; }); };
  function qParts(q) {
    return q.replace(/(\d)\s*-\s*([a-z])/g, "$1$2").replace(/\b(section|sec|u\/s|§)\b\.?/g, " ").split(/\s+/).filter(Boolean);
  }
  function wordHit(tk, w) {
    return (SYN[w] || [w]).some(function (x) {
      return x.split(/\s+/).every(function (y) {
        var ly = loose(y);
        return ly && (starts(tk, ly) || (ly.length >= 6 && starts(tk, ly.slice(0, -2))));
      });
    });
  }
  function qOK(r) {
    if (!t.q) return true;
    var q = t.q.toLowerCase().trim();
    var bare = q.replace(/^(section|sec\.?|u\/s|§)\s*/, "").replace(/\s+/g, "");
    if (r.t.indexOf(q) >= 0 && /\d/.test(q)) return true;
    if (bare.length > 1 && /\d/.test(bare) && r.tn.indexOf(bare) >= 0) return true;
    var ws = qParts(q);
    return ws.length > 0 && ws.every(function (w) { return wordHit(r.tk, w); });
  }
  // Rows whose name has every word rank above rows where the words are only in the small print.
  function qScore(r) {
    var ws = qParts(t.q.toLowerCase().trim());
    return ws.length && ws.every(function (w) { return wordHit(r.nk, w); }) ? 2 : 1;
  }
  function match(r, skipCat) {
    if (!qOK(r)) return false;
    if (!skipCat && t.cat !== "all" && r.c !== t.cat) return false;
    if (t.who.length && !r.f.some(function (x) { return t.who.indexOf(x) >= 0; })) return false;
    if (t.rg === "new" && r.r === "old") return false;
    if (t.rg === "old" && r.r === "new") return false;
    if (t.k && r.k !== t.k) return false;
    if (t.h && r.h !== t.h) return false;
    if (t.w && (t.w === "any" ? r.d : r.d !== t.w)) return false;
    if (t.v) {
      var b = r.b;
      if ((t.v === "big" && b < 1e5) || (t.v === "mid" && (b < 1e4 || b >= 1e5)) ||
          (t.v === "small" && (b <= 0 || b >= 1e4)) || (t.v === "dep" && b)) return false;
    }
    if (t.n && !r.n) return false;
    if (t.o && r.s === "ended") return false;
    if (t.c && !r.cl) return false;
    if (t.m && !isSaved(r)) return false;
    return true;
  }
  function cmp(a, b) {
    if (t.sort === "az") return a.name.localeCompare(b.name);
    if (t.sort === "soon") return ord(a.d) - ord(b.d) || b.o - a.o;
    if (t.sort === "sec") return (!a.l - !b.l) || a.l.localeCompare(b.l, undefined, { numeric: true }) || b.o - a.o;
    return (t.q && (b.sc || 0) - (a.sc || 0)) || b.o - a.o;
  }
  var label = function (sel) {
    var el = $(sel);
    if (!el) return "";
    var c = el.cloneNode(true), sup = c.querySelector("sup");
    if (sup) sup.remove();
    return c.textContent.trim();
  };
  function described() {
    var bits = [];
    if (t.rg) bits.push(t.rg === "new" ? "works in the new regime" : "the old regime");
    if (t.who.length) bits.push("who: " + t.who.map(function (w) { return label('.key[data-who="' + w + '"]') || w; }).join(", "));
    if (t.state && stateInfo) bits.push("state: " + stateInfo.n);
    if (t.cat !== "all") bits.push("topic: " + label('#topics [data-cat="' + t.cat + '"]'));
    if (t.w) bits.push(label('.opt[data-f="w"][data-v="' + t.w + '"]'));
    if (t.k) bits.push(label('.opt[data-f="k"][data-v="' + t.k + '"]'));
    if (t.c) bits.push("has a calculator");
    if (t.m) bits.push("the ones I saved");
    return bits.join("; ");
  }
  function prompt() {
    var d = described();
    return "Read " + SITE + "/breaks.md, the list of every income-tax break in India for tax year 2026-27" +
      (d ? " (I filtered it to " + d + ")" : "") +
      ". I'll attach last year's ITR, my Form 16 (now Form 130) and my AIS; if they aren't attached, ask me for them, or for the figures you need, before you start. " +
      "First tell me whether the old or the new regime is cheaper for me. Then tell me which breaks apply to me, what each is worth on my numbers and which I have to act on by 31 March. " +
      "For each one that fits, open its page (the .md link on its line) and use its steps, what you need and what to watch out for to tell me exactly what to do and by when. " +
      "Never count two that share a limit twice (80C's ₹1.5 lakh covers many), and say what you would need to know to be sure.";
  }
  function markdown(list) {
    var d = described();
    var out = "# Income-tax breaks in India" + (d ? " (" + d + ")" : "") + ", tax year 2026-27\nFrom " + SITE + "/. Information, not advice.\n\n";
    if (stateInfo) {
      out += stateInfo.rows.map(function (a) { return "- **" + a.name + "** (" + stateInfo.n + "): " + a.line; }).join("\n");
      if (stateInfo.rows.length) out += "\n";
    }
    return out + list.map(function (r) {
      return "- **" + r.name + "** (" + (r.law || "no section of its own") + "; " + r.rg + "): " + r.line +
        (r.b ? " Up to " + TB.inr(r.b) + " a year " + r.basis + "." : "") +
        (r.d && DL[r.d] ? (r.d === "event" ? " Timing: at a sale, a job change or retirement." : " Deadline: " + DL[r.d] + ".") : "") + " " + SITE + "/" + r.slug + ".md";
    }).join("\n");
  }

  var shown = rows, NOTHING = $("#nothing").textContent;
  function paint(soft) {
    if (soft !== true) keepSaved = {};
    shown = rows.filter(function (r) { return match(r); });
    var keep = new Set(shown);
    rows.forEach(function (r) { r.w.hidden = !keep.has(r); });
    if (t.q) rows.forEach(function (r) { r.sc = qScore(r); });
    var skey = t.sort + "|" + t.q;
    if (skey !== sorted) {
      sorted = skey;
      var frag = document.createDocumentFragment();
      rows.slice().sort(cmp).forEach(function (r) { frag.appendChild(r.w); });
      fed.appendChild(frag);
    }
    shown.sort(cmp);
    $("#nothing").hidden = shown.length > 0;
    $("#nothing").textContent = t.m && !TB.list.length ? "Nothing saved yet. Press Save on any break to keep it on My list." : NOTHING;
    var openShown = shown.filter(function (r) { return r.s !== "ended"; }).length;
    $("#rtext").innerHTML = "<b>" + openShown + "</b> of " + OPEN + " breaks" +
      (t.state && stateInfo ? " and <b>" + stateInfo.rows.length + "</b> for " + TB.esc(stateInfo.n) : "") +
      { worth: ", worth most first", soon: ", soonest deadline first", az: ", A to Z", sec: ", by section" }[t.sort] + ".";
    var hiddenByFilters = t.q ? rows.filter(function (r) { return qOK(r) && !match(r); }).length : 0;
    if (hiddenByFilters) {
      $("#rtext").innerHTML += ' <span class="hid">' + hiddenByFilters + " more " + (hiddenByFilters === 1 ? "matches" : "match") +
        " your search but " + (hiddenByFilters === 1 ? "is" : "are") + ' hidden by your filters. <button class="lnk" id="unhide">Show ' +
        (hiddenByFilters === 1 ? "it" : "them") + "</button></span>";
    }
    var active = t.who.length + ["k", "h", "w", "v", "rg"].filter(function (k) { return t[k]; }).length +
      (t.n ? 1 : 0) + (t.o ? 1 : 0) + (t.c ? 1 : 0) + (t.m ? 1 : 0) + (t.cat !== "all" ? 1 : 0) + (t.q ? 1 : 0);
    $("#clear").hidden = !active;
    $$("#topics button").forEach(function (b) {
      var c = b.getAttribute("data-cat");
      var n = rows.filter(function (r) { return r.s !== "ended" && (c === "all" || r.c === c) && match(r, true); }).length;
      b.lastChild.textContent = n;
      b.hidden = !n && c !== "all";
      b.className = t.cat === c ? "on" : "";
    });
    $$(".key").forEach(function (b) { b.setAttribute("aria-pressed", t.who.indexOf(b.getAttribute("data-who")) >= 0); });
    $$(".opt").forEach(function (b) { b.classList.toggle("on", (t[b.getAttribute("data-f")] || "") === b.getAttribute("data-v")); });
    $$(".tog").forEach(function (b) {
      var k = b.getAttribute("data-t"), c = b.querySelector(".tc");
      b.setAttribute("aria-pressed", !!t[k]);
      if (!c) return;
      // How many open breaks this switch would leave, with every other filter as it is.
      // "Saved only" counts what is saved now, not rows kept in view after an un-save.
      var was = t[k], kept = keepSaved;
      t[k] = true;
      if (k === "m") keepSaved = {};
      var n = rows.filter(function (r) { return r.s !== "ended" && match(r); }).length;
      t[k] = was;
      keepSaved = kept;
      c.textContent = n;
    });
    $$(".rail [data-when]").forEach(function (b) {
      var w = b.getAttribute("data-when");
      if (w) b.setAttribute("aria-pressed", t.w === w);
    });
    var more = ["k", "h", "w", "v"].filter(function (k) { return t[k]; }).length + (t.n ? 1 : 0) + (t.o ? 1 : 0) + (t.c ? 1 : 0) + (t.m ? 1 : 0);
    $("#nf").textContent = more || "";
    $("#panel").classList.toggle("on", t.more);
    $("#more").setAttribute("aria-expanded", t.more);
    $("#sort").value = t.sort;
    $("#st").value = t.state;
    $("#rg").value = t.rg;
    $("#st").classList.toggle("on", !!t.state);
    $("#rg").classList.toggle("on", !!t.rg);
    if ($("#q").value !== t.q) $("#q").value = t.q;
    notes();
    var on = {};
    shown.forEach(function (r) { on[r.slug] = 1; });
    R.on = shown.length === rows.length ? null : on;
    var top = shown.filter(function (r) { return r.b; })[0];
    if (R.on && !on[R.hover] && top) { R.hover = top.slug; R.onHover(top.slug); }
    R.draw();
    $("#promptBox").textContent = prompt();
    var oc = $("#openC"), og = $("#openG");
    if (oc) {
      oc.href = "https://claude.ai/new?q=" + encodeURIComponent(prompt());
      og.href = "https://chatgpt.com/?q=" + encodeURIComponent(prompt());
    }
    var u = new URLSearchParams();
    ["q", "rg", "state", "cat", "k", "h", "w", "v"].forEach(function (k) {
      if (t[k] && t[k] !== "all") u.set(k, k === "state" ? t[k].toLowerCase() : t[k]);
    });
    if (t.sort !== "worth") u.set("sort", t.sort);
    if (t.who.length) u.set("who", t.who.join(","));
    if (t.n) u.set("n", "1");
    if (t.o) u.set("o", "1");
    if (t.c) u.set("c", "1");
    var qs = u.toString();
    history.replaceState(null, "", location.pathname + (qs ? "?" + qs : "") + location.hash);
    try { localStorage.setItem("tb-f", JSON.stringify({ state: t.state, who: t.who, rg: t.rg })); } catch (e) {}
  }

  var stateInfo = null;
  function pickState() {
    stateInfo = t.state ? DATA.states[t.state] : null;
    var box = $("#stsec");
    if (!stateInfo) {
      box.hidden = true;
      box.innerHTML = "";
      paint();
      return;
    }
    var s = stateInfo;
    box.innerHTML = '<div class="sec"><h2>' + TB.esc(s.n) + '</h2><span><a href="' + TB.base + "states/" + s.slug + '/">' +
      (s.rows.length ? s.rows.length + " state " + (s.rows.length === 1 ? "item" : "items") + ", on a page of its own" : "Its page") + "</a></span></div>" +
      (s.rows.length ? s.rows.map(function (a) {
        return '<div class="strow"><span class="nm">' + TB.esc(a.name) + '</span><span class="ds">' + TB.esc(a.line) +
          '</span><span class="tags"><span>' + TB.esc(a.kind) + "</span>" + (a.dl && DL[a.dl] ? '<span class="dl">By ' + DL[a.dl] + "</span>" : "") + "</span></div>";
      }).join("") : '<p class="none">State items for ' + TB.esc(s.n) + " are still being researched. Every all-India break below still applies.</p>") +
      '<div class="sec"><h2>All India</h2><span></span></div>';
    box.hidden = false;
    paint();
  }
  function notes() {
    $$("#fed .stn").forEach(function (n) { n.remove(); });
    if (!stateInfo) return;
    Object.keys(stateInfo.notes || {}).forEach(function (slug) {
      var r = bySlug[slug];
      if (!r) return;
      var s = document.createElement("span");
      s.className = "stn";
      s.textContent = stateInfo.notes[slug];
      r.e.children[1].appendChild(s);
    });
  }

  R.onHover = function (s) {
    var h = $(".it.hot");
    if (h) h.classList.remove("hot");
    if (bySlug[s]) bySlug[s].e.classList.add("hot");
  };
  fed.addEventListener("mouseover", function (e) {
    var it = e.target.closest(".it");
    if (it) R.hot(it.getAttribute("data-slug"));
  });

  function reset() {
    t.cat = "all"; t.who = []; t.k = t.h = t.w = t.v = t.rg = ""; t.n = t.o = t.c = t.m = false;
  }
  document.addEventListener("click", function (e) {
    var n = e.target, a;
    if ((a = n.closest(".key[data-who]"))) {
      var w = a.getAttribute("data-who"), i = t.who.indexOf(w);
      if (i >= 0) t.who.splice(i, 1); else t.who.push(w);
      return paint();
    }
    if ((a = n.closest(".rail [data-when]"))) {
      var d = a.getAttribute("data-when");
      t.w = d && t.w !== d ? d : "";
      paint();
      return openList(true);  // ledger P2
    }
    if ((a = n.closest("#topics [data-cat]"))) { t.cat = a.getAttribute("data-cat"); return paint(); }
    if ((a = n.closest(".opt[data-f]"))) { t[a.getAttribute("data-f")] = a.getAttribute("data-v"); return paint(); }
    if ((a = n.closest(".tog[data-t]"))) { var k = a.getAttribute("data-t"); t[k] = !t[k]; return paint(); }
    if ((a = n.closest("button[data-copy]"))) {
      return TB.copyText(a.getAttribute("data-copy") === "prompt" ? prompt() : markdown(shown), a);
    }
    if (n.closest("#more")) { t.more = !t.more; return paint(); }
    if (n.id === "unhide") { reset(); return paint(); }
    if (n.id === "clear") { t.q = ""; reset(); return paint(); }
  });
  $("#q").addEventListener("input", function (e) { t.q = e.target.value; paint(); });
  $("#sort").addEventListener("change", function (e) { t.sort = e.target.value; paint(); });
  $("#rg").addEventListener("change", function (e) { t.rg = e.target.value; paint(); });
  $("#st").addEventListener("change", function (e) { t.state = e.target.value; pickState(); });

  function paintSaves() {
    $$("#fed .sv").forEach(function (b) {
      var s = b.getAttribute("data-s"), on = TB.list.indexOf(s) >= 0;
      b.setAttribute("aria-pressed", on);
      b.textContent = on ? "Saved" : "Save";
      b.setAttribute("aria-label", (on ? "Saved: " : "Save ") + (bySlug[s] ? bySlug[s].name : s));
    });
    var n = TB.list.filter(function (s) { return bySlug[s]; }).length, lk = $("#mylk b");
    if (lk) lk.textContent = n;
  }
  fed.addEventListener("click", function (e) {
    var b = e.target.closest(".sv");
    if (!b) return;
    var s = b.getAttribute("data-s");
    TB.toggle(s);
    if (t.m && TB.list.indexOf(s) < 0) keepSaved[s] = 1;
    paintSaves();
    paint(true);
  });
  paintSaves();
  TB.onFresh.push(function () { paintSaves(); paint(true); });

  // ---- BEGIN ledger P2: the search at the top asks for breaks by the list's own rules, and can show them all in it.
  TB.homeBreaks = function (q) {
    var was = t.q;
    t.q = q;
    var out = rows.filter(function (r) { return r.s !== "ended" && qOK(r); });
    out.forEach(function (r) { r.sc = qScore(r); });
    var lead = function (r) { return r.name.toLowerCase().indexOf(q.toLowerCase()) === 0 ? 1 : 0; };
    out.sort(function (a, b) { return lead(b) - lead(a) || b.sc - a.sc || b.o - a.o; });
    t.q = was;
    return out.map(function (r) { return { name: r.name, note: r.rg, url: r.e.getAttribute("href"), top: r.sc > 1 }; });
  };
  TB.homeShow = function (q) { reset(); t.q = q; paint(); openList(true); $("#q").focus({ preventScroll: true }); };
  // ---- END ledger P2
  pickState();
  R.onHover(R.hover);
  R.sweep();
})();

/* Returning visitors: the calculators last used in this browser (same saved entries the calculators hub reads). */
(function () {
  var D = document, TB = window.TB, box = D.getElementById("hcont"), list = D.getElementById("hcontl");
  if (!box || !list) return;
  try {
    var DATA = JSON.parse(D.getElementById("tb-data").textContent), known = Object.create(null);
    (DATA.tools || []).forEach(function (s) { known[s] = 1; });
    var get = function (k) { try { return JSON.parse(localStorage.getItem(k) || "null"); } catch (e) { return null; } };
    var ix = get("tb-t-index");
    if (!Array.isArray(ix)) return;
    var out = [];
    for (var i = 0; i < ix.length && out.length < 3; i++) {
      var s = ix[i];
      if (typeof s !== "string" || !known[s]) continue;
      var x = get("tb-t-" + s);
      if (!x || typeof x !== "object" || Array.isArray(x) || typeof x.name !== "string" || !x.name) continue;
      out.push('<a href="' + DATA.base + s + '/"><b>' + TB.esc(x.name) + "</b>" +
        (typeof x.summary === "string" && x.summary ? "<span>Last time: " + TB.esc(x.summary) + "</span>" : "") + "</a>");
    }
    if (!out.length) return;
    list.innerHTML = out.join("");
    box.hidden = false;
  } catch (e) {}
})();

/* "Coming up in the next 30 days": the tax calendar rows (DATA.soon, from tools/tax_calendar.py) due from today to
   30 days on, India time. Hidden when none is due, and with scripts off. The 31 December card (deadline_card() in
   build.py) keeps the row it shows; the build leaves that row out of DATA.soon. */
(function () {
  var D = document, TB = window.TB, box = D.getElementById("soon"), list = D.getElementById("soonl");
  if (!box || !list) return;
  var MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], MAX = 6;
  var rows = [];
  try { rows = JSON.parse(D.getElementById("tb-data").textContent).soon || []; } catch (e) {}
  function draw() {
    var due = rows.filter(function (r) { var n = TB.daysLeft(r[0]); return n >= 0 && n <= 30; });
    if (!due.length) { box.hidden = true; list.innerHTML = ""; return; }
    var html = due.slice(0, MAX).map(function (r) {
      var n = TB.daysLeft(r[0]), d = +r[0].slice(8, 10) + " " + MON[+r[0].slice(5, 7) - 1];
      return '<li><time datetime="' + r[0] + '"><b>' + d + "</b><i>" +
        (n === 0 ? "today" : "in " + n + (n === 1 ? " day" : " days")) + (r[5] ? ", roughly" : "") + "</i></time><div><b>" + TB.esc(r[1]) + "</b>" +
        (r[2] ? "<span>" + TB.esc(r[2]) + "</span>" : "") + '<a href="' + TB.esc(r[3]) + '">' + TB.esc(r[4]) + "</a></div></li>";
    });
    if (due.length > MAX) html.push('<li class="more"><a href="' + TB.esc(box.querySelector(".sec a").getAttribute("href")) + '">' +
      (due.length - MAX) + " more in the tax calendar</a></li>");
    list.innerHTML = html.join("");
    box.hidden = false;
  }
  draw();
  TB.onFresh.push(draw);
})();

/* ---- BEGIN ledger P2: the search at the top of the home page. Calculators come from tools.json (the file Ask reads),
   fetched when the box is first used; breaks from the list already in the page. What is typed stays in this browser. ---- */
(function () {
  var D = document, TB = window.TB, q = D.getElementById("hq"), box = D.getElementById("hres"), say = D.getElementById("hsay");
  if (!q || !box) return;
  var tools = null, asked = false, timer = 0, MAX = 5;
  var norm = function (s) { return s.toLowerCase().replace(/[^a-z0-9₹]+/g, " ").trim(); };
  function load() {
    if (asked) return;
    asked = true;
    fetch(TB.base + "tools.json").then(function (r) { return r.json(); }).then(function (d) {
      tools = d.tools.map(function (x) {
        return { name: x.name, note: x.blurb, url: TB.base + x.slug + "/", n: " " + norm(x.name) + " " + norm(x.name).replace(/ /g, ""),
          t: " " + norm([x.name, x.blurb, x.slug, (x.keywords || []).join(" ")].join(" ")) };
      });
      draw();
    }).catch(function () { asked = false; });
  }
  function calcs(text) {
    var ws = norm(text.replace(/(\d)\s*-\s*([a-z])/gi, "$1$2")).split(" ").filter(function (w) { return w && !/^(section|sec|calculator|calculators)$/.test(w); });
    if (!ws.length || !tools) return [];
    var has = function (s, w) { return s.indexOf(" " + w) >= 0 || (w.length >= 6 && s.indexOf(" " + w.slice(0, -2)) >= 0); };
    return tools.map(function (x, i) {
      var all = function (s) { return ws.every(function (w) { return has(s, w); }); };
      return { x: x, i: i, s: all(x.n) ? (x.n.indexOf(" " + ws.join(" ")) === 0 ? 3 : 2) : all(x.t) ? 1 : 0 };
    }).filter(function (r) { return r.s; }).sort(function (a, b) { return b.s - a.s || a.i - b.i; }).map(function (r) { return r.x; });
  }
  function group(title, list, more) {
    if (!list.length) return "";
    return "<h2>" + title + '</h2><ul>' + list.slice(0, MAX).map(function (r) {
      return '<li><a href="' + TB.esc(r.url) + '"><b>' + TB.esc(r.name) + "</b><span>" + TB.esc(r.note) + "</span></a></li>";
    }).join("") + (list.length > MAX ? "<li>" + more + "</li>" : "") + "</ul>";
  }
  function draw() {
    var v = q.value.trim();
    clearTimeout(timer);
    if (v.length < 2) { box.hidden = true; box.innerHTML = ""; say.textContent = ""; return; }
    var c = calcs(v), b = TB.homeBreaks(v);
    var cs = group("Calculators", c, '<a class="hall" href="' + TB.base + "calculators/#?q=" + encodeURIComponent(v) + '">See all ' + c.length + " calculators</a>");
    var bs = group("Tax breaks", b, '<a class="hall" id="hallb" href="#list">See all ' + b.length + " tax breaks</a>");
    // The kind whose name matches comes first; calculators on a tie.
    var html = b.length && b[0].top && !(c.length && calcTop(v, c[0])) ? bs + cs : cs + bs;
    var none = !c.length && !b.length;
    box.innerHTML = html || (tools ? '<p>Nothing matches. Try a plainer word, or <a href="' + TB.base + 'calculators/">see every calculator</a>.</p>' : "<p>Searching…</p>");
    box.hidden = false;
    timer = setTimeout(function () {
      say.textContent = none ? (tools ? "Nothing matches" : "") : c.length + (c.length === 1 ? " calculator, " : " calculators, ") + b.length + (b.length === 1 ? " tax break" : " tax breaks");
    }, 600);
  }
  function calcTop(v, x) { return norm(v).split(" ").every(function (w) { return x.n.indexOf(" " + w) >= 0; }); }
  q.addEventListener("focus", load);
  q.addEventListener("input", function () { load(); draw(); });
  q.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && q.value) { q.value = ""; draw(); e.preventDefault(); }
    if (e.key === "ArrowDown") { var a = box.querySelector("a"); if (a) { a.focus(); e.preventDefault(); } }
  });
  // Enter moves to the first answer (and puts a phone's keyboard away); with none, to the calculators.
  q.form.addEventListener("submit", function (e) {
    e.preventDefault();
    draw();
    var a = box.querySelector("li a"), v = q.value.trim();
    if (a) a.focus();
    else location.href = TB.base + "calculators/" + (v && !tools ? "#?q=" + encodeURIComponent(v) : "");
  });
  box.addEventListener("click", function (e) {
    if (e.target.closest("#hallb")) { e.preventDefault(); TB.homeShow(q.value.trim()); }
  });
  // "/#find" (a Search link on another page) puts the cursor in the box.
  function here() { if (location.hash === "#find") q.focus(); }
  window.addEventListener("hashchange", here);
  here();
  if (q.value) { load(); draw(); }
})();
/* ---- END ledger P2 ---- */
