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
  // Tax-free HRA from the saved HRA calculator, worked the way that calculator does it (allow-hra.js): the rent is for the months rented,
  // and salary and HRA are spread over the months.
  var fl = function (x) { return Math.max(0, +TB.tax.parse(String(x == null ? "" : x)) || 0); };
  G.hraFrom = function (h) {
    var sal = fl(h.basic) + fl(h.da), ex = 0;
    if (h.how === "rows") {
      for (var k = 1; k <= 12; k++) {
        var pm = fl(h["pm_" + k]), pr = fl(h["pr_" + k]), pb = fl(h["pb_" + k]), ph = fl(h["ph_" + k]);
        if (!pm || pm > 12 || !(pr || pb || ph)) continue;
        ex += Math.round(TB.allow.hra((pb ? pb : sal / 12) * pm, (ph ? ph : fl(h.hra) / 12) * pm, pr * pm, h["pc_" + k] === "other" ? "other" : "metro").ex);
      }
      return ex;
    }
    var m = fl(h.months) > 0 ? fl(h.months) : 12;
    if (m > 12 || !fl(h.rent)) return 0;
    return Math.round(TB.allow.hra(sal * m / 12, fl(h.hra) * m / 12, fl(h.rent), h.city).ex);
  };
  G.sources = function (store) {
    var out = [], get = function (slug) { var o = store("tb-t-" + slug); return o && o.v && typeof o.v === "object" ? o.v : null; };
    var tx = get("income-tax-calculator");
    if (tx) { var a = {}; NUM.concat(["age"]).forEach(function (k) { if (num(tx[k])) a[k] = num(tx[k]); }); out.push({ name: "Your saved income tax calculator", vals: a, seg: { res: tx.res, emp: tx.emp }, chk: { parsen: tx.parsen } }); }
    var f = store("tb-doc-f16");
    if (f && typeof f === "object") {
      var b = {}, m = { hra: "hraex", lta: "lta", ptax: "pt", nps2: "enps", c80: "c80", nps1b: "nps1b", d80: "d80", tds: "tds", age: "age" };
      Object.keys(m).forEach(function (k) { if (num(f[k])) b[m[k]] = num(f[k]); });
      var gross = num(f.s171) + num(f.perq) + num(f.prof);   // Form 16 gross salary: sections 17(1), 17(2) and 17(3), as the AIS matcher adds them
      if (gross) b.salary = gross;
      if (num(f.exempt) > num(f.hra) + num(f.lta)) b.oexempt = num(f.exempt) - num(f.hra) - num(f.lta);
      out.push({ name: "The Form 16 you kept in this browser", vals: b, seg: { regime: f.regime, res: f.res }, chk: {} });
    }
    var h = get("hra-calculator");
    if (h && TB.allow) {
      var ex = G.hraFrom(h);
      if (ex > 0) out.push({ name: "Your saved HRA calculator", vals: { hraex: ex }, seg: {}, chk: {} });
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
      // Fill once for each set of saved figures: when the same figures come round again the person may have changed or cleared a field, so leave it.
      var PK = "tb-itrg-pre", sig = JSON.stringify(PRE.map(function (s) { return [s.name, s.vals, s.seg, s.chk]; })), seen = "";
      try { seen = localStorage.getItem(PK) || ""; } catch (e) {}
      var setSegs = [], SEGN = { res: "Residence", regime: "Regime", emp: "Employer" };
      if (PRE.length && seen !== sig) {
        PRE.forEach(function (s) {
          Object.keys(s.vals).forEach(function (k) {
            var e = el(k);
            if (e && !e.value && !filled.some(function (x) { return x[0] === k; })) { e.value = String(s.vals[k]); filled.push([k, s.name]); }
          });
          Object.keys(s.chk).forEach(function (k) { var e = el(k); if (e && s.chk[k] && !e.checked) e.checked = true; });
          Object.keys(s.seg || {}).forEach(function (k) {
            var b = s.seg[k] ? segBtn(k, s.seg[k]) : null;
            if (!b || setSegs.indexOf(k) >= 0) return;
            setSegs.push(k);
            if (b.getAttribute("aria-pressed") !== "true") b.click();
          });
        });
        try { localStorage.setItem(PK, sig); } catch (e) {}
      }
      // Count the houses if it was left at none.
      var hv = form.querySelector('.seg[data-seg="hp"] button[aria-pressed="true"]');
      if (hv && hv.getAttribute("data-v") === "0") {
        var n = (num(el("home") && el("home").value) ? 1 : 0) + (num(el("lrent") && el("lrent").value) || num(el("lint") && el("lint").value) ? 1 : 0);
        if (n) { var b = segBtn("hp", String(n)); if (b) b.click(); }
      }
      // How the business income is worked out is asked only once its box is ticked.
      var showKind = function () { var c = el("biz"), k = el("bizkind"); if (c && k) k.closest(".fld").hidden = !c.checked; };
      form.addEventListener("change", showKind);
      form.addEventListener("input", showKind);
      showKind();
      ctx.pre = PRE; ctx.prof = prof;
      TB.itrgCtx = ctx;
      if (filled.length || setSegs.length) {
        fire();
        var names = [], note = document.getElementById("itrg-fill"), low = function (n) { return n.charAt(0).toLowerCase() + n.slice(1); };
        filled.forEach(function (x) { if (names.indexOf(low(x[1])) < 0) names.push(low(x[1])); });
        PRE.forEach(function (s) { if (Object.keys(s.seg || {}).some(function (k) { return setSegs.indexOf(k) >= 0 && s.seg[k]; }) && names.indexOf(low(s.name)) < 0) names.push(low(s.name)); });
        if (note) {
          note.hidden = false;
          note.textContent = "Filled in " + (filled.length ? filled.length + " empty field" + (filled.length === 1 ? "" : "s") : "your choices") + " from " + names.join(" and ") + "."
            + (setSegs.length && filled.length ? " Also set: " + setSegs.map(function (k) { return SEGN[k].toLowerCase(); }).join(", ") + "." : "") + " Change any of them.";
        }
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
    reset: function (ctx) { var c = ctx.form.querySelector("#biz"), k = ctx.form.querySelector("#bizkind"); if (c && k) k.closest(".fld").hidden = !c.checked; },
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
          hint: "Use the <a href=\"../which-itr-form/\">ITR form finder</a> to check, and ask a chartered accountant for business accounts.", n: r.n,
          text: "This checklist covers ITR-1 and ITR-2 only. What was entered points to " + nm + ", which has its own schedules for business or professional income. Use the ITR form finder and ask a chartered accountant." };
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
