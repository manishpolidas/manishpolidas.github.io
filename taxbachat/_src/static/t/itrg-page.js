/* What to type where: fills the form from what other tools saved in this browser, draws the checklist from
   TB.itrg.build (itrg-core.js) and keeps the ticks. Nothing leaves the browser. */
(function () {
  var T = TB.T, G = TB.itrg, TK = "tb-itrg-ticks", SRC = {}, PRE = {};
  var NUM = ["salary", "hraex", "lta", "oexempt", "pt", "enps", "basic", "home", "lrent", "mtax", "lint", "sav", "fd", "div", "fpen", "oth",
    "stcg111a", "ltcg112a", "ltcg112", "ltcg112idx", "stcgslab", "vda", "lottery", "c80", "nps1b", "d80", "d80p", "e80", "g80", "odd", "dboth", "tds", "tcs", "adv"];
  var PM = { salary: "salary", home: "home", basic: "basic" };
  var json = function (k) { try { var o = JSON.parse(localStorage.getItem(k) || "null"); return o && typeof o === "object" ? o : null; } catch (e) { return null; } };
  var num = function (x) { return Math.max(0, Math.round(TB.tax.parse(String(x == null ? "" : x)) || 0)); };
  var ticks = function () { return json(TK) || {}; };

  // The figures each saved tool can give, as {field: number} with the name to show.
  G.sources = function (store) {
    var out = [], get = function (slug) { var o = store("tb-t-" + slug); return o && o.v && typeof o.v === "object" ? o.v : null; };
    var tx = get("income-tax-calculator");
    if (tx) { var a = {}; NUM.concat(["age"]).forEach(function (k) { if (num(tx[k])) a[k] = num(tx[k]); }); out.push({ name: "Your saved income tax calculator", vals: a, seg: { res: tx.res, emp: tx.emp }, chk: { parsen: tx.parsen } }); }
    var f = store("tb-doc-f16");
    if (f && typeof f === "object") {
      var b = {}, m = { s171: "salary", hra: "hraex", ptax: "pt", c80: "c80", nps1b: "nps1b", d80: "d80", tds: "tds" };
      Object.keys(m).forEach(function (k) { if (num(f[k])) b[m[k]] = num(f[k]); });
      if (num(f.exempt) > num(f.hra)) b.oexempt = num(f.exempt) - num(f.hra);
      out.push({ name: "The Form 16 you kept in this browser", vals: b, seg: { regime: f.regime }, chk: {} });
    }
    var h = get("hra-calculator");
    if (h && TB.allow && num(h.basic) && num(h.hra) && (num(h.rent) || num(h.pm_1))) {
      var ex = TB.allow.hra(num(h.basic) + num(h.da), num(h.hra), num(h.rent) * (+h.months || 12) / 12, h.city);
      out.push({ name: "Your saved HRA calculator", vals: { hraex: Math.round(ex.ex) }, seg: {}, chk: {} });
    }
    var l = get("home-loan-tax-calculator");
    if (l) {
      var c = {};
      if (l.use === "let") { if (num(l.home)) c.lint = num(l.home); if (num(l.rentin)) c.lrent = num(l.rentin); if (num(l.mtax)) c.mtax = num(l.mtax); }
      else if (num(l.home)) c.home = num(l.home);
      out.push({ name: "Your saved home-loan calculator", vals: c, seg: {}, chk: {} });
    }
    return out;
  };
  G.srcMap = function (v) {
    var m = {};
    (v._pre || []).slice().reverse().forEach(function (s) { Object.keys(s.vals).forEach(function (k) { if (num(v[k]) && num(v[k]) === s.vals[k]) m[k] = s.name; }); });
    if (v._prof) Object.keys(PM).forEach(function (k) { if (num(v[k]) && num(v[k]) === num(v._prof[PM[k]])) m[k] = m[k] || "Your profile"; });
    return m;
  };

  TB.tool({
    followYear: true,
    init: function (ctx) {
      var form = ctx.form, fire = function () { form.dispatchEvent(new Event("input", { bubbles: true })); };
      var store = function (k) { return json(k); };
      PRE = G.sources(store);
      var prof = TB.profile.get(), filled = [];
      var el = function (id) { return form.querySelector("#" + id); };
      var segBtn = function (n, val) { var b = form.querySelector('.seg[data-seg="' + n + '"] button[data-v="' + val + '"]'); return b; };
      PRE.forEach(function (s) {
        Object.keys(s.vals).forEach(function (k) {
          var e = el(k);
          if (e && !e.value && !filled.some(function (x) { return x[0] === k; })) { e.value = String(s.vals[k]); filled.push([k, s.name]); }
        });
        Object.keys(s.chk).forEach(function (k) { var e = el(k); if (e && s.chk[k] && !e.checked) e.checked = true; });
      });
      // Count the houses if it was left at none.
      var hv = form.querySelector('.seg[data-seg="hp"] button[aria-pressed="true"]');
      if (hv && hv.getAttribute("data-v") === "0") {
        var n = (num(el("home") && el("home").value) ? 1 : 0) + (num(el("lrent") && el("lrent").value) || num(el("lint") && el("lint").value) ? 1 : 0);
        if (n) { var b = segBtn("hp", String(n)); if (b) b.click(); }
      }
      ctx.pre = PRE; ctx.prof = prof;
      TB.itrgCtx = ctx;
      if (filled.length) {
        fire();
        var names = [], note = document.getElementById("itrg-fill");
        filled.forEach(function (x) { if (names.indexOf(x[1]) < 0) names.push(x[1]); });
        if (note) { note.hidden = false; note.textContent = "Filled in " + filled.length + " empty fields from " + names.join(", ").toLowerCase() + ", kept in this browser. Change any of them."; }
      }
      document.addEventListener("change", function (e) {
        var c = e.target; if (!c || !c.getAttribute || !c.getAttribute("data-k")) return;
        var t = ticks(); if (c.checked) t[c.getAttribute("data-k")] = 1; else delete t[c.getAttribute("data-k")];
        try { localStorage.setItem(TK, JSON.stringify(t)); } catch (x) { if (TB.fullNotice) TB.fullNotice(); }
        count(); });
      var count = function () {
        var all = document.querySelectorAll(".itrg-l input[data-k]"), on = document.querySelectorAll(".itrg-l input[data-k]:checked"), s = document.getElementById("itrg-count");
        if (s) s.textContent = all.length ? on.length + " of " + all.length + " lines ticked" : "";
      };
      ctx.count = count;
    },
    render: function (r, v, ctx) {
      var clr = document.getElementById("itrg-clear");
      if (clr && !clr.getAttribute("data-b")) {
        clr.setAttribute("data-b", "1");
        clr.addEventListener("click", function () { try { localStorage.removeItem(TK); } catch (x) {} document.querySelectorAll(".itrg-l input[data-k]").forEach(function (c) { c.checked = false; }); if (ctx.count) ctx.count(); });
      }
      if (ctx.count) ctx.count();
    },
    calc: function (v) {
      var w = Object.assign({}, v, { _pre: PRE, _prof: TB.profile.get() });
      w._src = G.srcMap(w);
      var r = G.build(w);
      if (r.empty) return { empty: true, emptySub: "Enter your salary and other income, or open the calculators you used before: figures saved in this browser are filled in for you." };
      if (r.other) {
        var nm = r.other === 3 ? "ITR-3" : "ITR-4";
        return { verdict: "This guide covers <em>ITR-1 and ITR-2</em>", sub: "What you entered points to " + nm + ", which has its own schedules for business or professional income.",
          hint: "Use the <a href=\"../which-itr-form/\">ITR form finder</a> to check, and ask a chartered accountant for business accounts.", n: r.n };
      }
      var vals = { n: r.n };
      return {
        verdict: "Fill in <em>ITR-" + r.form + "</em>: " + r.rows.length + " lines to check",
        sub: (v.regime === "old" ? "Old" : "New") + " regime. Tax " + T.money(r.R.total) + " here, " + T.money(r.X.total) + " in the other regime.",
        html: "<p class=\"itrg-h\"><b>A checklist to help you fill the return yourself. It is not the return.</b> Field names on the e-filing portal may differ from these plain words; "
          + "the form for tax year 2026-27 may not be out yet, so check each line against the form you open. <span id=\"itrg-count\" class=\"itrg-c\"></span> <button type=\"button\" class=\"lnk\" id=\"itrg-clear\">Clear ticks</button></p>"
          + G.html(r, ticks()),
        csv: G.csv(r),
        hint: "Information, not advice. Tick each line as you enter it and compare it with the document named beside it. Your ticks stay in this browser.",
        text: "Return checklist, ITR-" + r.form + ", " + (v.regime === "old" ? "old" : "new") + " regime:\n" + r.rows.map(function (x) { return "- " + x.label + ": " + (typeof x.amt === "number" ? T.money(x.amt) : x.amt); }).join("\n"),
        n: r.n
      };
    }
  });
})();
