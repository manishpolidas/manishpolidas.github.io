/* A box on one calculator, worked out on another, and brought back. The page with the box (income tax) sends the visitor
   out with "#?back=1"; the other calculator then shows "Use this in the income tax calculator", which comes back with
   "#?put=hraex:120000". Only the named boxes change: the rest is what this browser saved as they typed. If it is not saved
   (figures from a shared link, or storage is off), the links carry those figures too, behind the "#". Nothing is sent.
   Loaded before the calculator's own script, while "?back=" and "?put=" are still in the address (site.js puts them there). */
(function () {
  var D = document, TB = window.TB, P = new URLSearchParams(location.search), back = P.get("back"), put = P.get("put");
  var G = (TB.giveBack = {});
  // Boxes that may be filled. "own": it can also hold gains the share calculator knows nothing of, so a figure there is kept.
  G.BOX = { hraex: "", stcg111a: "", ltcg112a: "", ltcg112: "own", stcgslab: "own" };

  // {hraex: 120000.4} -> "hraex:120000"
  G.pack = function (vals) {
    return Object.keys(vals).filter(function (k) { return k in G.BOX && isFinite(vals[k]) && vals[k] >= 0; })
      .map(function (k) { return k + ":" + Math.round(vals[k]); }).join(",");
  };
  // What to do with each box: "set" the figure, "left" (a figure was there and stays) or nothing. had(k) is what box k holds.
  G.plan = function (s, had) {
    return String(s || "").split(",").map(function (x) {
      var i = x.indexOf(":"), k = x.slice(0, i), t = x.slice(i + 1), n = Number(t), h;
      if (i < 1 || !Object.prototype.hasOwnProperty.call(G.BOX, k) || !/^\d{1,11}$/.test(t)) return null;
      h = had(k);
      if (h == null || (!n && (!h || G.BOX[k]))) return null;
      return { k: k, n: n, how: G.BOX[k] && h && h !== n ? "left" : "set" };
    }).filter(Boolean);
  };
  // The way back: `from` is what the first page sent ("1", or "?a=1&b=2" when its figures were not saved).
  G.href = function (from, vals) {
    var q = new URLSearchParams(String(from).charAt(0) === "?" ? String(from).slice(1) : "");
    q["delete"]("put"); q["delete"]("back");
    q = q.toString();
    return "../income-tax-calculator/#?" + (q ? q + "&" : "") + "put=" + G.pack(vals);
  };

  // On the other calculator: the button under the headline, only for someone who came from the box.
  G.offer = function (vals) {
    if (!back) return;
    var p = D.getElementById("tgive"), sub = D.getElementById("tsub"), a;
    if (!p) {
      if (!sub || !vals) return;
      p = D.createElement("p"); p.id = "tgive";
      a = D.createElement("a"); a.className = "btn"; a.textContent = "Use this in the income tax calculator";
      p.appendChild(a); sub.parentNode.insertBefore(p, sub.nextSibling);
    }
    p.hidden = !vals;
    if (vals) p.querySelector("a").setAttribute("href", G.href(back, vals));
  };

  function saves() {
    if (D.getElementById("tlinknote")) return false;
    try { localStorage.setItem("tb-probe", "1"); localStorage.removeItem("tb-probe"); return true; } catch (e) { return false; }
  }
  function note(el, how, n) {
    var s = D.createElement("small"), t = D.createElement("span"), b;
    s.className = "gbn"; s.setAttribute("role", "status");
    t.textContent = how === "set" ? "Filled in from the other calculator." : "This box already had a figure, so we left it. Add this gain yourself:";
    s.appendChild(t);
    if (how !== "set") { b = D.createElement("b"); b.textContent = " " + TB.T.money(n); s.appendChild(b); }
    el.parentNode.appendChild(s);
    el.addEventListener("input", function () { s.remove(); });
  }
  // On the page with the boxes: links to these calculators ask for the result back; a result that came back goes in.
  G.home = function (ctx, slugs) {
    var set = function (e) {
      var a = e.target && e.target.closest && e.target.closest("a[href]"), u = a ? a.getAttribute("href").split("#")[0] : "";
      if (!a || !slugs.some(function (s) { return u.slice(-s.length - 2) === "/" + s + "/"; })) return;
      a.setAttribute("href", u + "#?back=" + (saves() ? "1" : encodeURIComponent(TB.pageQuery() || "1")));
    };
    ["pointerdown", "focusin", "click"].forEach(function (t) { ctx.form.addEventListener(t, set, true); });
    if (!put) return;
    if (/[?&]put=/.test(location.search)) history.replaceState(history.state, "", location.pathname);   // a reload must not fill it again
    var first = null, box = function (k) { var el = D.getElementById(k); return el && ctx.form.contains(el) ? el : null; };
    G.plan(put, function (k) { var el = box(k); return el ? TB.tax.parse(el.value) : null; }).forEach(function (x) {
      var el = box(x.k), d = el.closest("details");
      if (x.how === "set") el.value = TB.grp(x.n);
      note(el, x.how, x.n);
      if (d) d.open = true;
      first = first || el;
    });
    if (!first) return;
    ctx.update();
    window.addEventListener("load", function () { first.scrollIntoView({ block: "center" }); });
  };
})();
