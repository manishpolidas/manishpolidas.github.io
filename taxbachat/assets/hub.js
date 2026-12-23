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

  var q = $("tq");
  if (!q) return;
  var mine = ["tfavs", "trec", "tnew"].filter(function (id) { return $(id) && !$(id).hidden; });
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
    $("tnone").hidden = any;
    mine.forEach(function (id) { $(id).hidden = !!words.length; });
    // The number of calculators found, shown under the box and read out politely once typing pauses.
    if (cnt) {
      clearTimeout(timer);
      var msg = !words.length ? "" : total ? total + " " + plural(total) + (total === 1 ? " matches" : " match") : "No calculators match";
      timer = setTimeout(function () { cnt.textContent = msg; }, words.length ? 350 : 0);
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
