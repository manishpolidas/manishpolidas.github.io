/* Calculators hub: find a calculator, your favourites, and the ones you used last (all kept in this browser). */
(function () {
  var D = document, TB = window.TB;
  var $ = function (id) { return D.getElementById(id); };
  var all = JSON.parse(($("tb-hub") || {}).textContent || "[]"), by = {};
  all.forEach(function (e) { by[e.slug] = e; });
  var get = function (k, d) { try { return JSON.parse(localStorage.getItem(k) || d) || JSON.parse(d); } catch (e) { return JSON.parse(d); } };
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
      return card(by[s], x && x.summary ? "Last time: " + x.summary : "");
    }).join("");
    $("trec").hidden = false;
  }

  var q = $("tq");
  if (!q) return;
  var mine = ["tfavs", "trec"].filter(function (id) { return $(id) && !$(id).hidden; });
  var norm = function (s) { return s.toLowerCase().replace(/[^a-z0-9₹ ]+/g, " ").replace(/\s+/g, " ").trim(); };
  function filter() {
    var words = norm(q.value).split(" ").filter(Boolean), any = false;
    D.querySelectorAll(".tgrp").forEach(function (g) {
      var n = 0;
      g.querySelectorAll(".tcards a").forEach(function (a) {
        var k = a.getAttribute("data-k") || "";
        var hit = words.every(function (w) { return k.indexOf(w) >= 0; });
        a.hidden = !hit;
        if (hit) n++;
      });
      g.hidden = !n;
      if (n) any = true;
    });
    $("tnone").hidden = any;
    mine.forEach(function (id) { $(id).hidden = !!words.length; });
  }
  q.addEventListener("input", filter);
  var start = new URLSearchParams(location.search).get("q");
  if (start) { q.value = start; filter(); }
})();
