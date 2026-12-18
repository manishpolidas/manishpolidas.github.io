/* Tax by year comparison: the same income taxed under each of the last four years' rules, in both regimes. */
(function () {
  var T = TB.T;
  var YEARS = ["2023-24", "2024-25", "2025-26", "2026-27"];
  var KEY = function (y) { return y.slice(2, 4) + y.slice(5); };
  var STD = function (y) { return TB.tax.stdFor(y); };   // the new regime's standard deduction that year (tax.js)
  var WHY = {
    "2024-25": "Budget of July 2024: the new regime’s standard deduction rose from ₹50,000 to ₹75,000 and the slabs widened (nil to ₹3 lakh, then 5% up to ₹7 lakh, 10% to ₹10 lakh, 15% to ₹12 lakh).",
    "2025-26": "Budget of February 2025: new slabs of ₹4 lakh each (nil to ₹4 lakh, then 5% to 25%, 30% above ₹24 lakh) and a rebate that makes income up to ₹12 lakh tax-free.",
    "2026-27": "No change in slabs, standard deduction or rebate. The Income-tax Act, 2025 replaced the 1961 Act, and the Finance Act, 2026 left individual rates alone."
  };

  function one(v, year, regime, std) {
    var o = { regime: regime, year: year, salary: v.salary, other: v.other, age: v.age };
    if (regime === "old") o.dedOld = v.ded;
    if (std != null) o.std = std;
    return TB.tax.compute(o);
  }

  TB.tool({
    calc: function (v) {
      if (!v.salary && !v.other) return { empty: true, emptySub: "Enter your salary or other income to compare the years." };
      var res = {}, n = {};
      YEARS.forEach(function (y) {
        res[y] = { nw: one(v, y, "new"), od: one(v, y, "old") };
        n["new_" + KEY(y)] = res[y].nw.total;
        n["old_" + KEY(y)] = res[y].od.total;
      });
      var rows = YEARS.map(function (y, i) {
        var a = res[y], prev = i ? res[YEARS[i - 1]].nw.total : null;
        var best = a.nw.total <= a.od.total ? "New" : "Old";
        var ch = prev === null ? "" : a.nw.total - prev === 0 ? "No change" : (a.nw.total < prev ? "Down " : "Up ") + T.money(Math.abs(a.nw.total - prev));
        return { cls: y === "2026-27" ? "hi" : "", cells: [y, a.nw.total, a.od.total, best + " regime is cheaper" + (a.nw.total === a.od.total ? " (the same)" : ""), ch] };
      });
      var max = 0;
      YEARS.forEach(function (y) { max = Math.max(max, res[y].nw.total, res[y].od.total); });
      var bars = [];
      YEARS.forEach(function (y) {
        bars.push([y + ", new regime", res[y].nw.total, max ? res[y].nw.total / max : 0, "acc"]);
        bars.push([y + ", old regime", res[y].od.total, max ? res[y].od.total / max : 0, "mu"]);
      });
      // Why the new-regime tax moved: the standard deduction alone, then slabs and rebate.
      var why = [];
      for (var i = 1; i < YEARS.length; i++) {
        var y = YEARS[i], p = YEARS[i - 1];
        var now = res[y].nw.total, was = res[p].nw.total, saved = was - now;
        var stdPart = 0;
        if (STD(y) !== STD(p)) stdPart = one(v, y, "new", STD(p)).total - now;
        var line = "<b>" + p + " to " + y + ".</b> ";
        if (saved === 0) line += "Your tax is the same, " + (now ? T.money(now) : "nil") + ". ";
        else if (saved > 0) line += "You pay " + T.money(saved) + " less. ";
        else line += "You pay " + T.money(-saved) + " more. ";
        if (stdPart) line += "The higher standard deduction accounts for " + T.money(stdPart) + " of it" + (saved - stdPart ? " and the new slabs and rebate for " + T.money(saved - stdPart) : "") + ". ";
        line += WHY[y];
        why.push(line);
      }
      var a23 = res["2023-24"].nw.total, a27 = res["2026-27"].nw.total, o27 = res["2026-27"].od.total;
      var diff = a23 - a27;
      var verdict = diff > 0 ? "You pay <em>" + T.money(diff) + " less</em> in 2026-27 than in 2023-24 (new regime)"
        : diff < 0 ? "You pay <em>" + T.money(-diff) + " more</em> in 2026-27 than in 2023-24 (new regime)"
          : "Your new-regime tax is <em>the same</em> in 2026-27 and 2023-24";
      return {
        verdict: verdict,
        sub: "New regime 2026-27: " + T.money(a27) + ". Old regime 2026-27: " + T.money(o27) + ". The old regime’s rules did not change in these years, so only your own deductions move its tax.",
        table: { head: ["Tax year", "New regime", "Old regime", "Cheaper", "Change, new regime"], rows: rows },
        html: "<h3>Tax in each year</h3>" + T.bars(bars) + "<h3>Why it changed</h3><ul class=\"tyc-why\"><li>" + why.join("</li><li>") + "</li></ul>",
        notes: ["The old regime figures use the deductions you entered; the new regime ignores them. Both include surcharge, marginal relief and 4% cess."],
        n: n,
        csv: [["Tax year", "New regime", "Old regime"]].concat(YEARS.map(function (y) { return [y, res[y].nw.total, res[y].od.total]; })),
        share: "The same income taxed in 2023-24 to 2026-27: " + T.money(a23) + " then " + T.money(a27) + " in the new regime."
      };
    }
  });
})();
