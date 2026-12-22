/* Several homes: up to two can be treated as self-occupied (nil annual value, Income-tax Act 2025 section 21(6) and (7));
   the rest are taxed on the higher of expected and actual rent. Tries every choice of which two to treat as self-occupied
   and keeps the cheapest, in each regime. Interest on self-occupied homes: ₹2 lakh in all (or ₹30,000 a home for repairs
   or a late-finished home), old regime only (sections 22(2), 22(5), 202). Limits from TB.tax.L (home24b, home24bLow).
   With one or two homes, a home you live in is always one of the two self-occupied: it is not tried as deemed let out.
   Tax comes from TB.tax. */
(function () {
  var T = TB.T, R = Math.round, M = T.money, L = TB.tax.L;
  var NAMES = { self: "Lived in", let: "Let out", vac: "Empty" };

  function home(h, i) {
    var kind = h.kind || "self", name = (h.name || "").trim() || "Home " + (i + 1);
    var exp = h.exp || 0, act = kind === "let" ? (h.act || 0) : 0, vac = kind === "let" ? (h.vac || 0) : 0;
    var E = exp ? exp : act;
    var AV = kind === "let" ? ((vac > 0 && act < E) ? act : Math.max(E, act)) : E;
    var mt = Math.min(h.mtax || 0, AV), NAV = Math.max(0, AV - mt), std = R(NAV * 0.3);
    var intr = (h.int || 0) + (h.pre || 0);
    return { i: i, kind: kind, name: name, AV: AV, mt: mt, NAV: NAV, std: std, intr: intr,
      cap: h.cap30 ? L.home24bLow : L.home24b, letInc: R(NAV - std - intr), eligible: kind !== "let" };
  }

  function hpFor(homes, so, regime) {
    var tot = 0, soInt = 0, lines = [];
    homes.forEach(function (h) {
      if (so.indexOf(h.i) >= 0) {
        var d = regime === "old" ? Math.min(h.intr, h.cap) : 0;
        soInt += d; lines.push({ h: h, as: "self", av: 0, inc: -d });
      } else { tot += h.letInc; lines.push({ h: h, as: "let", av: h.AV, inc: h.letInc }); }
    });
    var soUsed = Math.min(soInt, L.home24b);
    if (regime === "old" && soInt > soUsed) {   // trim the lines so they add up to the ₹2 lakh aggregate
      var over = soInt - soUsed;
      lines.forEach(function (l) { if (l.as === "self" && over > 0) { var cut = Math.min(over, -l.inc); l.inc += cut; over -= cut; } });
    }
    return { hp: tot - soUsed, lines: lines, soInt: soUsed };
  }

  function subsets(el) {
    var out = [[]];
    el.forEach(function (a) { out.push([a]); });
    for (var x = 0; x < el.length; x++) for (var y = x + 1; y < el.length; y++) out.push([el[x], el[y]]);
    return out;
  }

  TB.tool({
    calc: function (v) {
      var list = T.list(v, "p");
      var homes = list.map(function (h, i) { return home(h, i); });
      var live = homes.filter(function (h) { return h.AV || h.intr || h.mt || h.kind === "self" && false; });
      if (!live.length) return { empty: true, emptySub: "Add each home with the rent it could fetch or earns, and its interest, to see which two to treat as self-occupied." };
      var el = homes.filter(function (h) { return h.eligible; }).map(function (h) { return h.i; });
      // With one or two homes, every home you live in fits in the two self-occupied: it must be one of them.
      var lived = homes.length <= 2 ? homes.filter(function (h) { return h.kind === "self"; }).map(function (h) { return h.i; }) : [];
      var choices = subsets(el).filter(function (so) { return lived.every(function (i) { return so.indexOf(i) >= 0; }); });
      var other = { salary: v.salary, other: v.other, age: v.age };
      var res = { old: [], new: [] };
      ["old", "new"].forEach(function (rg) {
        choices.forEach(function (so) {
          var f = hpFor(homes, so, rg);
          var t = TB.tax.compute(Object.assign({ regime: rg, hp: f.hp, dedOld: v.ded }, other)).total;
          res[rg].push({ so: so, hp: f.hp, tax: t, lines: f.lines });
        });
        res[rg].sort(function (a, b) { return a.tax - b.tax || b.so.length - a.so.length || a.so[0] - b.so[0]; });
      });
      var bo = res.old[0], bn = res.new[0];
      var worstO = res.old[res.old.length - 1], worstN = res.new[res.new.length - 1];
      var base = { old: TB.tax.compute(Object.assign({ regime: "old", hp: 0, dedOld: v.ded }, other)).total,
        new: TB.tax.compute(Object.assign({ regime: "new", hp: 0 }, other)).total };
      var best = bo.tax < bn.tax ? "old" : "new", b = best === "old" ? bo : bn;
      var nm = function (so) { return so.length ? so.map(function (i) { return homes[i].name; }).join(" and ") : "none"; };

      var verdict = el.length ? (b.so.length ? "Treat <em>" + TB.esc(nm(b.so)) + "</em> as self-occupied" : "Treat <em>no home</em> as self-occupied") : "No home can be treated as self-occupied";
      var sub = "Cheapest: " + M(b.tax) + " in the " + best + " regime" + (best === "old" ? "" : "") + ". " +
        (res.old.length > 1 ? "The wrong choice costs up to " + M(Math.max(worstO.tax - bo.tax, worstN.tax - bn.tax)) + " more." : "");
      if (!el.length) sub = "Every home is let out, so each is taxed on its rent. You pay " + M(b.tax) + " in the " + best + " regime.";

      var tbl = function (rg, pick) {
        return pick.lines.map(function (l) {
          return [TB.esc(l.h.name), l.as === "self" ? "Self-occupied" : (l.h.kind === "let" ? "Let out" : "Deemed let out"), l.av, l.inc];
        });
      };
      var hint = "";
      var oSo = bo.so.length, nSo = bn.so.length;
      if (best === "old" && bo.so.length < Math.min(2, el.length)) hint = "<b>Fewer than two self-occupied.</b> In the old regime you pay less by treating " + (bo.so.length ? "only " + TB.esc(nm(bo.so)) : "none") + " as self-occupied: the others are taxed on a notional rent, but their full interest makes a loss that reduces your other income, up to ₹2 lakh.";
      var capped = homes.filter(function (h) { return b.so.indexOf(h.i) >= 0 && h.intr > h.cap; });
      var soCutOld = homes.reduce(function (a, h) { return a + (bo.so.indexOf(h.i) >= 0 ? Math.max(0, h.intr - h.cap) : 0); }, 0);
      if (!hint && best === "old" && (soCutOld || bo.hp < -L.hpLoss)) hint = "<b>Some interest gets no deduction.</b> On self-occupied homes the old regime allows ₹2 lakh of interest in all (₹30,000 a home for repairs or a late-finished home).";
      if (!hint && best === "new" && nSo) hint = "<b>The new regime is cheaper here.</b> It gives no deduction for interest on a home you live in, but a nil annual value still saves tax on its notional rent.";
      var deemed = function (p) { return homes.filter(function (h) { return h.kind !== "let" && p.so.indexOf(h.i) < 0; }); };
      var emptyExp = deemed(bo).concat(deemed(bn)).filter(function (h) { return !h.AV; }).length;
      if (emptyExp) hint += (hint ? " " : "") + "<b>Enter the rent it could fetch.</b> A home taxed as deemed let out with no rent it could fetch is counted at nil here, but the tax law takes the rent it could reasonably fetch. Enter an expected rent for each such home.";

      var mk = function (rg, p, label) {
        var o = rg === "old";
        return { label: label, value: p.tax, win: best === rg,
          rows: [["Self-occupied", nm(p.so)], ["House property", p.hp], ["Without any home", base[rg]]] };
      };
      var work = [];
      var pick = b;
      work.push(["Homes", String(homes.length) + " homes, " + el.length + " that can be self-occupied", ""]);
      work.push(["Choices tried", choices.length + " ways to pick up to two homes in each regime", ""]);
      b.lines.forEach(function (l) {
        work.push([l.h.name, l.as === "self" ? "Self-occupied: annual value nil; interest " + M(l.h.intr) + (best === "old" ? ", capped" : ", not allowed in the new regime") : "Annual value " + M(l.h.AV) + " − tax " + M(l.h.mt) + " − 30% " + M(l.h.std) + " − interest " + M(l.h.intr), l.inc]);
      });
      work.push(["House property total", best === "old" ? "Self-occupied interest is capped at ₹2 lakh in all" : "No loss against other income in the new regime", b.hp]);
      work.push(["Tax, " + best + " regime", "", b.tax], ["Tax, old regime, best choice", nm(bo.so), bo.tax], ["Tax, new regime, best choice", nm(bn.so), bn.tax]);

      var rowsT = res[best].slice(0, 8).map(function (c) { return { cls: c === res[best][0] ? "hi" : "", cells: [nm(c.so), c.hp, c.tax] }; });
      return {
        verdict: verdict, sub: sub,
        cmp: [mk("old", bo, "Old regime"), mk("new", bn, "New regime")].map(function (c) {
          c.rows = c.rows.map(function (r) { return r; }); return c;
        }),
        table: { head: [best === "old" ? "Old regime: self-occupied" : "New regime: self-occupied", "House property", "Tax"], rows: rowsT },
        html: "",
        rows: homes.map(function (h) { return null; }).concat([["Old regime tax", bo.tax], ["New regime tax", bn.tax], ["Without any home, cheaper regime", Math.min(base.old, base.new)]]),
        hint: hint, work: work,
        notes: ["A home counts as self-occupied if you live in it or cannot live in it for any reason. A home let out at any time in the year, or giving you any other benefit, can’t be one of the two.",
          "Co-owners each get the two-home relief separately. This page assumes you own each home alone.",
          "The cheapest choice is for tax this year; you pick the two homes yourself in your return and can change them each year."],
        n: { oldTax: bo.tax, newTax: bn.tax, oldHp: bo.hp, newHp: bn.hp, oldSo: bo.so.length, newSo: bn.so.length, choices: choices.length,
          oldWorst: worstO.tax, newWorst: worstN.tax, baseOld: base.old, baseNew: base.new },
        pick: { old: bo.so.map(function (i) { return homes[i].name; }), new: bn.so.map(function (i) { return homes[i].name; }) },
        share: "Treating " + nm(b.so) + " as self-occupied gives my lowest tax: " + M(b.tax) + ".",
        csv: [["Home", "Treated as", "Annual value", "Income or loss"]].concat(tbl(best, b))
      };
    }
  });
})();
