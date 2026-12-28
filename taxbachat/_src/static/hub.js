/* Calculators hub: find a calculator, your favourites, and the ones you used last (all kept in this browser). */
(function () {
  var D = document, TB = window.TB;
  var $ = function (id) { return D.getElementById(id); };
  // The list comes from the cards already on the page: name, blurb and link from each card, extra search words from data-k.
  var by = Object.create(null), cardsAll = [].slice.call(D.querySelectorAll(".tgrp .tcards a[data-s]"));
  var txt = function (a, sel) { var x = a.querySelector(sel); return x ? x.textContent : ""; };
  cardsAll.forEach(function (a) {
    var e = { slug: a.getAttribute("data-s"), name: txt(a, "b"), blurb: txt(a, "span"), url: a.getAttribute("href") };
    a._k = (e.name + " " + e.blurb + " " + (a.getAttribute("data-k") || "")).toLowerCase();
    if (!by[e.slug]) by[e.slug] = e;
    // "New" chip for a calculator added in the last 30 days: data-new is its last day, by India time (as [data-until]).
    var nu = a.getAttribute("data-new"), b = a.querySelector("b");
    if (nu && b && TB.daysLeft(nu) >= 0) {
      var i = D.createElement("i");
      i.className = "tn";
      i.textContent = "New";
      b.appendChild(D.createTextNode(" "));
      b.appendChild(i);
    }
  });
  var get = function (k, d) {
    try {
      var v = JSON.parse(localStorage.getItem(k) || d), w = JSON.parse(d);
      if (Array.isArray(w)) return Array.isArray(v) ? v.filter(function (s) { return typeof s === "string"; }) : w;
      return v && typeof v === "object" && !Array.isArray(v) ? v : w;
    } catch (e) { return JSON.parse(d); }
  };
  var card = function (e, note) {
    return '<a href="' + e.url + '"><b>' + TB.esc(e.name) + "</b><span>" + TB.esc(e.blurb) + "</span>" +
      (note ? "<i>" + TB.esc(note) + "</i>" : "") + "</a>";
  };

  // round 116 J7: "Start with these" for this month (India time), when build.py HUB_SEASONS has a set for it.
  var mo = String(+TB.todayIST().slice(5, 7)), sets = [].slice.call(D.querySelectorAll("#tstart [data-mo]"));
  if (sets.some(function (s) { return s.getAttribute("data-mo").split(" ").indexOf(mo) >= 0; }))
    sets.forEach(function (s) { s.hidden = s.getAttribute("data-mo").split(" ").indexOf(mo) < 0; });

  var favs = get("tb-fav", "[]").filter(function (s) { return by[s]; });
  if (favs.length && $("tfavs")) {
    $("tfavl").innerHTML = favs.map(function (s) { return card(by[s]); }).join("");
    $("tfavs").hidden = false;
  }
  var rec = get("tb-t-index", "[]").filter(function (s) { return by[s]; }).slice(0, 6);
  if (rec.length && $("trec")) {
    $("trecl").innerHTML = rec.map(function (s) {
      var x = get("tb-t-" + s, "null");
      return card(by[s], x && typeof x.summary === "string" ? "Last time: " + x.summary : "");
    }).join("");
    $("trec").hidden = false;
  }

  // ---- BEGIN ledger P3: categories are <details> that share a name (one open at a time)
  var cats = [].slice.call(D.querySelectorAll("details.tgrp")), was = null, finding = false;
  // Closing a long category above the one you tap must not move the tapped heading out of view.
  cats.forEach(function (d) {
    d.querySelector("summary").addEventListener("click", function () {
      var s = this, top = s.getBoundingClientRect().top;
      requestAnimationFrame(function () {
        var by = s.getBoundingClientRect().top - top;
        if (Math.abs(by) > 1) window.scrollBy({ top: by, behavior: "instant" });
      });
    });
  });
  // While you search, every category with a match is open; clearing the search puts back the one you had open.
  function openAll(on) {
    if (on && !finding) was = cats.filter(function (d) { return d.open; })[0] || null;
    if (on) cats.forEach(function (d) { d.removeAttribute("name"); d.open = !d.hidden; });
    else if (finding) cats.forEach(function (d) { d.open = d === was; d.setAttribute("name", "calc-subject"); });
    finding = on;
  }
  // A link to #salary opens that category (newer browsers do this by themselves, as the id is inside the <details>).
  function openHash() {
    var t = location.hash.length > 1 && $(location.hash.slice(1)), d = t && t.closest("details.tgrp");
    if (d && !d.open) { d.open = true; t.scrollIntoView(); }
  }
  openHash();
  window.addEventListener("hashchange", openHash);
  // ---- END ledger P3
  var q = $("tq");
  if (!q) return;
  var mine = ["tfavs", "trec", "tstart", "tpick", "tnew"].filter(function (id) { return $(id) && !$(id).hidden; });
  var cnt = $("tcount"), timer = 0;
  var plural = function (n) { return n === 1 ? "calculator" : "calculators"; };
  var norm = function (s) {
    return s.toLowerCase().replace(/(\d)\s*-\s*([a-z])/g, "$1$2").replace(/\b(section|sec|u\/s)\b\.?/g, " ").replace(/[^a-z0-9₹ ]+/g, " ").replace(/\s+/g, " ").trim();
  };
  var loose = function (s) { return s.toLowerCase().replace(/[^a-z0-9₹]/g, ""); };
  var SYN = { kiraya: ["rent"], mediclaim: ["health insurance", "mediclaim"], bima: ["insurance"] };
  function filter() {
    var words = norm(q.value).split(" ").filter(Boolean), any = false, seen = Object.create(null), total = 0;
    D.querySelectorAll(".tgrp").forEach(function (g) {
      var n = 0, all = 0;
      g.querySelectorAll(".tcards a").forEach(function (a) {
        var k = a._k || "", kl = a._kl || (a._kl = loose(k));
        // each word may be a little misspelt (a missing last letter or two on a long word), and punctuation is ignored
        var hit = words.every(function (w) {
          return (SYN[w] || [w]).some(function (x) { return k.indexOf(x) >= 0 || kl.indexOf(x) >= 0 || (x.length >= 6 && k.indexOf(x.slice(0, -2)) >= 0); });
        });
        a.hidden = !hit;
        all++;
        if (hit) { n++; if (!seen[a.getAttribute("data-s")]) { seen[a.getAttribute("data-s")] = 1; total++; } }
      });
      g.hidden = !n;
      if (n) any = true;
      // the group's count: "3 of 14 calculators" while searching
      var c = g.querySelector(".sec span[data-n]"), v = g.querySelector("h2 .vh");
      var t = words.length && n !== all ? n + " of " + all + " " + plural(all) : all + " " + plural(all);
      if (c) c.textContent = t;
      if (v) v.textContent = "(" + t + ")";
    });
    openAll(!!words.length);
    $("tnone").hidden = any;
    mine.forEach(function (id) { $(id).hidden = !!words.length; });
    // The number of calculators found, shown under the box and read out politely once typing pauses.
    if (cnt) {
      clearTimeout(timer);
      var msg = !words.length ? "" : total ? total + " " + plural(total) + (total === 1 ? " matches" : " match") : "No calculators match";
      if (words.length) timer = setTimeout(function () { cnt.textContent = msg; }, 350);
      else cnt.textContent = "";
    }
  }
  // "/" jumps to the search, unless you are typing in another box. The hint shows only where there is a keyboard.
  D.addEventListener("keydown", function (ev) {
    if (ev.key !== "/" || ev.ctrlKey || ev.metaKey || ev.altKey || ev.isComposing || ev.defaultPrevented) return;
    var t = ev.target;
    if (t && t.nodeType === 1 && (t.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName) || t.closest("[contenteditable]"))) return;
    ev.preventDefault();
    q.focus();
    q.select();
  });
  if ($("tkh") && window.matchMedia && matchMedia("(hover:hover) and (pointer:fine)").matches) $("tkh").hidden = false;
  q.addEventListener("input", filter);
  var start = new URLSearchParams(location.search).get("q");
  if (start) { q.value = start; filter(); }
})();
