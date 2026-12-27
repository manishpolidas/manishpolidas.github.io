/* This year's loss set-off planner. For losses of tax year 2026-27 only: set-off inside each head (section 108), then
   house property and business losses against other heads (section 109), in both regimes, with the tax saved from
   TB.tax.compute, and what carries forward. The Act fixes no order between the heads a loss may meet, so the page tries
   the orders that can matter and keeps the cheapest and the dearest. Capital losses are netted by Q.net (eq-common.js). */
(function () {
  var T = TB.T, Q = TB.eq, L = TB.tax.L, YEAR = TB.tax.YEAR;
  var LIFE = { hp: 8, biz: 8, spec: 4, stl: 8, ltl: 8 };
  var NAME = { hp: "House property loss", biz: "Business loss", spec: "Speculation loss", stl: "Short-term capital loss", ltl: "Long-term capital loss" };
  var LATER = { hp: "house property income", biz: "business income", spec: "speculation profit", stl: "any capital gain", ltl: "long-term gains" };
  var POOL = { sal: "salary", oth: "other sources", hp: "house property income", biz: "business income", stSlab: "short-term gains at slab rates",
    st111a: "short-term gains on listed shares and equity funds", lt112: "other long-term gains",
    ltX: "long-term gains on listed shares and equity funds", ltF: "long-term gains on listed shares and equity funds" };
  var SLAB = ["oth", "hp", "biz", "stSlab"];
  var PERMS = [["st111a", "lt112", "ltX"], ["st111a", "ltX", "lt112"], ["lt112", "st111a", "ltX"], ["lt112", "ltX", "st111a"], ["ltX", "st111a", "lt112"], ["ltX", "lt112", "st111a"]];
  var pos = Q.pos;
  function sum(o, ks) { return ks.reduce(function (a, k) { return a + o[k]; }, 0); }
  function lastYear(k) { var y = +YEAR.slice(0, 4) + LIFE[k]; return y + "-" + String((y + 1) % 100).padStart(2, "0"); }

  function taxOf(p, rg, v) {
    return TB.tax.compute({ regime: rg, year: YEAR, age: v.age, resident: v.res !== "nr", salary: 0, std: 0,
      other: p.sal + sum(p, SLAB), ded: rg === "old" ? pos(v.ded) : 0, stcg111a: p.st111a, ltcg112: p.lt112, ltcg112a: p.ltX + p.ltF }).total;
  }

  // One way of meeting the losses: x of them against slab income, the rest against special-rate gains in the order given.
  function place(p0, h, b, x, perm) {
    var p = Object.assign({}, p0), by = { hp: {}, biz: {} }, left = { hp: h, biz: b };
    function take(who, ks, cap) {
      var done = 0;
      ks.forEach(function (k) {
        var a = Math.min(left[who], p[k], cap - done);
        if (!(a > 0)) return;
        p[k] -= a; left[who] -= a; done += a; by[who][k] = (by[who][k] || 0) + a;
      });
      return done;
    }
    x -= take("hp", ["sal"], x);
    x -= take("biz", SLAB, x);
    take("hp", SLAB, x);
    var sp = perm.concat("ltF");
    take("biz", sp, Infinity); take("hp", sp, Infinity);
    take("biz", SLAB, Infinity); take("hp", ["sal"].concat(SLAB), Infinity);
    return { p: p, by: by, left: left };
  }

  function run(v, rg) {
    var old = rg === "old", sal = pos(v.sal), std = Math.min(sal, old ? L.stdOld : L.stdNew);
    var hpNet = (v.hp || 0) - (old ? Math.min(pos(v.hps), L.home24b) : 0);
    var bz = v.biz || 0, spv = v.spec || 0, same = bz < 0 && spv > 0 ? Math.min(-bz, spv) : 0;
    var loss = { hp: pos(-hpNet), biz: pos(-bz), spec: pos(-spv), stl: pos(-(v.st || 0)) + pos(-(v.sto || 0)), ltl: pos(-(v.lt || 0)) + pos(-(v.lto || 0)) };
    var g = { st111a: v.st || 0, stSlab: v.sto || 0, lt112a: v.lt || 0, lt112: v.lto || 0 };
    function pools(b) {
      return { sal: sal - std, oth: pos(v.oth), hp: pos(hpNet), biz: pos(bz) + pos(spv) - same, stSlab: b.stSlab, st111a: b.st111a, lt112: b.lt112,
        ltX: pos(b.lt112a - L.ltcgExempt), ltF: Math.min(b.lt112a, L.ltcgExempt) };
    }
    // No losses at all: what the income alone would be taxed at.
    var before = pools({ st111a: pos(g.st111a), stSlab: pos(g.stSlab), lt112a: pos(g.lt112a), lt112: pos(g.lt112) });
    before.biz = pos(bz) + pos(spv);
    var tax0 = taxOf(before, rg, v), h = old ? Math.min(loss.hp, L.hpLoss) : 0, b = loss.biz - same, best = null, worst = null;
    var slabs = TB.tax.slabsFor(rg, v.age, v.res !== "nr", YEAR), ded = old ? pos(v.ded) : 0;
    // A capital loss may meet slab-rate short-term gains first or special-rate gains first.
    (loss.stl ? [0.3, 0] : [0.3]).forEach(function (sr) {
      var net = Q.net(g, null, sr), p0 = pools(net.b), slab = p0.sal + sum(p0, SLAB), all = h + b;
      PERMS.forEach(function (perm) {
        var xs = [all, 0], run2 = 0;
        slabs.forEach(function (s) { xs.push(slab - ded - s.from); });
        perm.forEach(function (k) { run2 += p0[k]; xs.push(all - run2); });
        xs.forEach(function (x) {
          if (x < 0 || x > all) return;
          var r = place(p0, h, b, x, perm);
          r.tax = taxOf(r.p, rg, v); r.net = net;
          if (!best || r.tax < best.tax) best = r;
          if (!worst || r.tax > worst.tax) worst = r;
        });
      });
    });
    var late = v.ontime === "no", out = {};
    var cf = { hp: loss.hp - h + best.left.hp, biz: best.left.biz, spec: loss.spec, stl: best.net.cfST, ltl: best.net.cfLT };
    Object.keys(loss).forEach(function (k) {
      var lost = cf[k] > 0 && (k === "hp" ? !old : late);
      out[k] = { amt: loss[k], used: loss[k] - cf[k], cf: lost ? 0 : cf[k], lost: lost ? cf[k] : 0, last: lastYear(k) };
    });
    var by = { hp: best.by.hp, biz: best.by.biz };
    var stSt = pos(g.st111a) + pos(g.stSlab) - best.net.b.st111a - best.net.b.stSlab;
    return { stSt: stSt, stLt: out.stl.used - stSt, rg: rg, tax0: tax0, tax: best.tax, worst: worst.tax, saved: tax0 - best.tax, out: out, by: by, same: same,
      cf: sum(cf, Object.keys(cf)) - Object.keys(out).reduce(function (a, k) { return a + out[k].lost; }, 0),
      lost: Object.keys(out).reduce(function (a, k) { return a + out[k].lost; }, 0) };
  }

  TB.tool({
    calc: function (v) {
      var any = ["sal", "hp", "hps", "biz", "spec", "oth", "st", "sto", "lt", "lto"].some(function (k) { return v[k]; });
      if (!any) return { empty: true };
      var R = { "new": run(v, "new"), old: run(v, "old") };
      var pick = v.view === "new" || v.view === "old" ? v.view : R.old.tax < R["new"].tax ? "old" : "new";
      var r = R[pick], o = R[pick === "new" ? "old" : "new"], m = T.money, keys = Object.keys(LIFE).filter(function (k) { return r.out[k].amt || o.out[k].amt; });
      if (!keys.length) return { empty: true, emptySub: "Enter at least one loss, with a minus sign, to see what it can be set off against." };

      function where(k) {
        var a = {}, s = r.by[k] || {};
        if (k === "stl") { if (r.stSt > 0) a["short-term gains"] = r.stSt; if (r.stLt > 0) a["long-term gains"] = r.stLt; }
        if (k === "ltl" && r.out.ltl.used) a["long-term gains"] = r.out.ltl.used;
        if (k === "biz" && r.same) a["speculation profit"] = r.same;
        Object.keys(s).forEach(function (p) { a[POOL[p]] = (a[POOL[p]] || 0) + s[p]; });
        return Object.keys(a).map(function (p) { return [p, a[p]]; });
      }
      var trows = [], work = [], tail = [], csv = [["Loss", "Amount", "Set off this year", "Against", "Carried forward", "Last year to use it", "Lost"]];
      keys.forEach(function (k) {
        var x = r.out[k];
        if (!x.amt) return;
        var ws = where(k), w = ws.map(function (q) { return m(q[1]) + " against " + q[0]; }).join("; ");
        if (x.cf) tail.push(["Carry forward: " + NAME[k].toLowerCase(), "Against " + LATER[k] + ", up to tax year " + x.last, x.cf]);
        if (x.lost) tail.push(["Lost: " + NAME[k].toLowerCase(), k === "hp" ? "New regime: no carry forward" : "Return filed late: no carry forward", x.lost]);
        trows.push([NAME[k], x.amt, x.used, x.cf]);
        csv.push([NAME[k], Math.round(x.amt), Math.round(x.used), w, Math.round(x.cf), x.cf ? x.last : "", Math.round(x.lost)]);
      });
      // The steps in the order they are taken: inside the head first, then across heads, then what is left.
      [["biz", 1], ["stl", 1], ["ltl", 1], ["biz", 0], ["hp", 0]].forEach(function (q) {
        where(q[0]).forEach(function (z) {
          var inside = q[0] === "stl" || q[0] === "ltl" || z[0] === "speculation profit";
          if (inside === !!q[1]) work.push([(work.length + 1) + ". " + NAME[q[0]], (inside ? "Same head: against " : "Other head: against ") + z[0], z[1]]);
        });
      });
      work = work.concat(tail);
      var RN = { "new": "new regime", old: "old regime" }, spread = r.worst - r.tax, hint = [], nx = [];
      var sub = ["Tax falls from " + m(r.tax0) + " to " + m(r.tax) + " in the " + RN[pick] + "."];
      if (o.tax !== r.tax) sub.push("The " + RN[o.rg] + " would be " + m(o.tax) + ", " + m(Math.abs(o.tax - r.tax)) + (o.tax > r.tax ? " more." : " less."));
      if (r.cf) sub.push(m(r.cf) + " carries forward.");
      if (r.lost) sub.push(m(r.lost) + " is lost.");
      if (spread > 0) hint.push("<b>The order matters here.</b> The figure takes your losses in the cheapest order. The Act does not say which income a loss meets first; if your return form uses another order, the tax could be up to " + m(r.worst) + ". Check the set-off schedule before you file.");
      if (v.hps && pick === "new") hint.push("<b>Interest on a home you live in</b> is not deductible in the new regime, so it makes no loss there.");
      if (r.out.hp.lost) hint.push("<b>New regime and a house loss.</b> It meets only house property income of this year. The rest is not set off and does not carry forward.");
      if (r.out.hp.cf && pick === "old") hint.push("<b>House property loss.</b> At most " + T.lakh(L.hpLoss) + " can reduce other income in a year.");
      if (r.out.biz.amt && v.sal > 0) hint.push("<b>Salary is out of reach.</b> A business or F&amp;O loss never reduces salary.");
      if (v.ontime === "no" && ["biz", "spec", "stl", "ltl"].some(function (k) { return r.out[k].lost; })) hint.push("<b>Filing late costs you the leftover.</b> These losses carry forward only from a return filed on time. The set-off within this year is still worked out as shown.");
      if (v.ontime === "no" && r.out.hp.cf) hint.push("<b>House loss in a late return.</b> The late-return bar does not name house property loss, so this page carries it forward. Check this with an adviser.");
      if ((v.biz || v.spec) && pick === "old") hint.push("<b>Business income and the old regime.</b> The old regime has to be chosen by the return’s due date, and going back is restricted.");
      if (r.out.stl.cf || r.out.ltl.cf) nx.push("<li>You have capital loss to spare: gains you book by 31 March of a kind it can meet would use it. See the <a href=\"../tax-loss-harvesting-calculator/\">tax-loss harvesting calculator</a>.</li>");
      if (r.cf) nx.push("<li>File by the due date and keep the balance in the <a href=\"../loss-carry-forward-register/\">loss carry-forward register</a>.</li>");
      if (r.out.hp.used && pick === "old") nx.push("<li>On salary? Your employer can count the house loss in your TDS: <a href=\"../salary-tds-other-credits-form-122/\">Form 122 calculator</a>.</li>");

      var rows = [["Tax with no losses, " + RN[pick], r.tax0], ["Tax after set-off, " + RN[pick], r.tax], ["Tax saved this year", r.saved]];
      if (spread > 0) rows.push(["Tax if the losses are taken in the dearest order", r.worst]);
      rows.push(["Tax after set-off, " + RN[o.rg], o.tax], ["Losses carried forward", r.cf], ["Losses that are lost", r.lost]);
      return {
        verdict: r.saved > 0 ? "Your losses save <em>" + m(r.saved) + "</em> of tax this year" : "Your losses save <em>no tax</em> this year",
        sub: sub.join(" "), rows: rows, table: trows.length ? { head: ["Loss", "Amount", "Set off", "Carried on"], rows: trows } : null,
        hint: hint.join("<br>"), csv: csv,
        work: work.concat(["new", "old"].map(function (k) { return ["Tax saved, " + RN[k], m(R[k].tax0) + " less " + m(R[k].tax), R[k].saved]; })),
        notes: ["Tax year " + YEAR + ", losses of this year only. Tax includes the rebate, surcharge and cess. Crypto and lottery or game winnings are left out: a crypto loss cannot be set off, and no loss reduces crypto income."],
        next: nx.length ? "<div class=\"nx\"><p><b>Next steps</b></p><ul>" + nx.join("") + "</ul></div>" : "",
        n: { rg: pick, saved: r.saved, tax0: r.tax0, tax: r.tax, worst: r.worst, taxNew: R["new"].tax, taxOld: R.old.tax, cf: r.cf, lost: r.lost,
          hpUsed: r.out.hp.used, hpCf: r.out.hp.cf, bizUsed: r.out.biz.used, bizCf: r.out.biz.cf, specCf: r.out.spec.cf, stCf: r.out.stl.cf, ltCf: r.out.ltl.cf }
      };
    }
  });
})();
