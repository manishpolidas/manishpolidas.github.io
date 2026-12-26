/* Why is my tax different? Tax on two sets of figures, A and B, from TB.tax.compute (static/tax.js) for TB.tax.YEAR,
   and a waterfall: each input switched from A's value to B's, in the listed order and in reverse, averaged, so the
   steps add up to the gap. No rate or limit is typed here. See tools/tax_diff.py. */
(function () {
  var T = TB.T, D = T.data() || { fields: [] }, M = T.money;
  var KEYS = ["rg", "age"].concat(D.fields.map(function (f) { return f.k; }));
  var LABEL = { rg: "Tax regime", age: "Age" };
  D.fields.forEach(function (f) { LABEL[f.k] = f.label; });

  function side(v, s) {
    var o = {};
    KEYS.forEach(function (k) { o[k] = k === "rg" ? (v["rg_" + s] === "old" ? "old" : "new") : Math.max(0, +v[k + "_" + s] || 0); });
    return o;
  }
  function tax(o) {
    return TB.tax.compute({
      year: TB.tax.YEAR, regime: o.rg, age: o.age, salary: o.sal, other: o.oth, hp: -o.hl,
      dedOld: o.ded + o.enps, dedNew: o.enps, stcg111a: o.st, ltcg112a: o.lt, ltcg112: o.lto
    }).total;
  }
  // Switch the inputs from a to b one at a time in the given order; the change in tax at each step.
  function walk(a, b, order) {
    var cur = Object.assign({}, a), prev = tax(cur), out = {};
    order.forEach(function (k) { cur[k] = b[k]; var t = tax(cur); out[k] = t - prev; prev = t; });
    return out;
  }
  function shown(k, x) { return k === "rg" ? (x === "old" ? "Old" : "New") : k === "age" ? String(x || "–") : M(x); }

  function calc(v) {
    var a = side(v, "a"), b = side(v, "b");
    var inc = function (o) { return o.sal + o.oth + o.st + o.lt + o.lto; };
    if (!inc(a) && !inc(b)) return { empty: true, emptySub: "Enter a salary or other income for A and for B." };
    var ta = tax(a), tb = tax(b), gap = tb - ta;
    var f = walk(a, b, KEYS), r = walk(a, b, KEYS.slice().reverse()), steps = [], n = { a: ta, b: tb, gap: gap };
    KEYS.forEach(function (k) {
      var d = Math.round((f[k] + r[k]) / 2);
      n["d_" + k] = d;
      if (a[k] !== b[k] || d) steps.push({ k: k, d: d, inter: f[k] !== r[k] });
    });
    // Rounding: put any rupee left over on the largest step so the steps add up to the gap exactly.
    var sum = steps.reduce(function (s, x) { return s + x.d; }, 0);
    if (steps.length && sum !== gap) {
      var big = steps.reduce(function (m, x) { return Math.abs(x.d) > Math.abs(m.d) ? x : m; }, steps[0]);
      big.d += gap - sum; n["d_" + big.k] = big.d;
    }
    steps.sort(function (x, y) { return Math.abs(y.d) - Math.abs(x.d); });
    var max = steps.reduce(function (m, x) { return Math.max(m, Math.abs(x.d)); }, 0) || 1;
    var bars = steps.map(function (x) {
      return [LABEL[x.k] + (x.inter ? " *" : ""), (x.d > 0 ? "+" : x.d < 0 ? "−" : "") + M(Math.abs(x.d)), Math.abs(x.d) / max, x.d > 0 ? "acc" : x.d < 0 ? "win" : "mu"];
    });
    var o = { n: n };
    if (!gap) { o.verdict = "A and B pay the <em>same tax</em>"; o.sub = "Both pay " + M(ta) + " for tax year " + TB.tax.YEAR + "."; }
    else {
      o.verdict = "B pays <em>" + M(Math.abs(gap)) + (gap > 0 ? " more" : " less") + "</em> than A";
      var top = steps[0];
      o.sub = top && top.d ? "The biggest reason: " + LABEL[top.k].toLowerCase() + " (" + (top.d > 0 ? "+" : "−") + M(Math.abs(top.d)) + ")." : "";
      n.top = top ? KEYS.indexOf(top.k) : -1;
    }
    o.cmp = [{ label: "A", value: M(ta), win: ta < tb }, { label: "B", value: M(tb), win: tb < ta }];
    o.html = "<p><b>What explains the gap</b> (a plus adds to B’s tax, a minus cuts it):</p>" + T.bars(bars) +
      (steps.some(function (x) { return x.inter; }) ? "<p class=\"small\">* This input works together with another (for example, a deduction that counts only in the old regime, or a rebate or surcharge line), so its share depends on the order; the average of both orders is shown.</p>" : "");
    o.table = {
      head: ["Input", "A", "B", "Effect on B’s tax"], cls: "td-t",
      rows: KEYS.map(function (k) { return [LABEL[k], shown(k, a[k]), shown(k, b[k]), (n["d_" + k] > 0 ? "+" : n["d_" + k] < 0 ? "−" : "") + M(Math.abs(n["d_" + k]))]; }),
      foot: ["Total tax", M(ta), M(tb), (gap > 0 ? "+" : gap < 0 ? "−" : "") + M(Math.abs(gap))]
    };
    o.notes = ["Tax for tax year " + TB.tax.YEAR + " with rebate, surcharge, marginal relief and cess, from the same engine as the income tax calculator.",
      "Deductions are taken as typed; old-regime deductions and home-loan interest count only in the old regime."];
    o.csv = [["Input", "A", "B", "Effect on B's tax"]].concat(KEYS.map(function (k) { return [LABEL[k], a[k], b[k], n["d_" + k]]; }), [["Total tax", ta, tb, gap]]);
    return o;
  }

  // Income tax calculator link -> this page's fields (tools/income_tax.py names). Read as text, nothing is fetched.
  var MAP = {
    sal: ["salary"], oth: ["sav", "fd", "div", "fpen", "oth", "biz", "stcgslab"], hl: ["home"],
    ded: ["c80", "nps1b", "d80", "d80p", "e80", "g80", "odd", "hraex", "lta", "oexempt", "pt"], enps: ["enps", "dboth"],
    st: ["stcg111a"], lt: ["ltcg112a"], lto: ["ltcg112", "ltcg112idx"], age: ["age"]
  };
  function fromLink(text) {
    var q = String(text || "").trim(), i = q.indexOf("?");
    if (i < 0) return null;
    var P = new URLSearchParams(q.slice(i + 1).split("#")[0]), out = {}, any = false, skip = [];
    Object.keys(MAP).forEach(function (k) {
      var s = 0, got = false;
      MAP[k].forEach(function (p) { if (P.has(p)) { got = true; s += Math.max(0, TB.tax.parse(P.get(p))); } });
      if (got) { out[k] = s; any = true; }
    });
    ["lrent", "mtax", "lint", "vda", "lottery"].forEach(function (p) { if (P.has(p) && TB.tax.parse(P.get(p))) skip.push(p); });
    return any ? { v: out, skip: skip } : null;
  }

  TB.calc["why-is-my-tax-different"] = calc;
  TB.taxDiff = { calc: calc, fromLink: fromLink };
  var tf = document.getElementById("tf");
  if (!tf || tf.getAttribute("data-tool") !== "why-is-my-tax-different") return;
  TB.tool({
    calc: calc,
    init: function (ctx) {
      var $ = function (id) { return document.getElementById(id); }, msg = function (t) { var m = $("td-msg"); if (m) m.textContent = t; };
      var setv = function (id, val) {
        var el = $(id); if (!el) return;
        el.value = val ? String(val) : ""; el.dispatchEvent(new Event("input", { bubbles: true })); el.dispatchEvent(new Event("change", { bubbles: true }));
      };
      var setRg = function (s, val) {
        var b = ctx.form.querySelector('[data-seg="rg_' + s + '"] button[data-v="' + (val === "old" ? "old" : "new") + '"]');
        if (b) b.click();
      };
      var copy = function (from, to) {
        var v = T.read(ctx.form);
        setRg(to, v["rg_" + from]);
        KEYS.forEach(function (k) { if (k !== "rg") setv(k + "_" + to, v[k + "_" + from] || ""); });
      };
      $("td-cp-a").addEventListener("click", function () { copy("b", "a"); });
      $("td-cp-b").addEventListener("click", function () { copy("a", "b"); });
      var load = function (s) {
        var r = fromLink(($("lnk") || {}).value);
        if (!r) { msg("That does not look like a shared income tax calculator link with figures in it."); return; }
        Object.keys(r.v).forEach(function (k) { setv(k + "_" + s, r.v[k]); });
        msg("Loaded into " + s.toUpperCase() + ". The regime is not in the link: pick it above." +
          (r.skip.length ? " Not carried over: rent from a let-out home, crypto and winnings; add their effect to other income by hand." : ""));
      };
      $("td-la").addEventListener("click", function () { load("a"); });
      $("td-lb").addEventListener("click", function () { load("b"); });
    }
  });
})();
