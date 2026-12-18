/* Income tax slab calculator: the tax on slab income, slab by slab, in either regime and any of the last four years.
   The reference tool: TB.tool wires the form, saving, sharing and the output; calc only turns inputs into a result. */
(function () {
  var T = TB.T;
  var band = function (s) {
    if (!s.from) return "Up to " + T.lakh(s.to);
    return s.to === Infinity ? "Above " + T.lakh(s.from) : T.lakh(s.from) + " to " + T.lakh(s.to);
  };

  TB.tool({
    followYear: true,
    calc: function (v) {
      if (!v.inc) return { empty: true, emptySub: "Enter your taxable income to see each slab." };
      var res = v.res !== "nr", rg = v.regime === "old" ? "old" : "new";
      var o = { regime: rg, year: v.year, age: v.age, resident: res, other: v.inc, std: 0 };
      var r = TB.tax.compute(o);
      var rows = TB.tax.slabsFor(rg, v.age, res, r.year).map(function (s) {
        var part = Math.max(0, Math.min(v.inc, s.to) - s.from);
        return { cls: part ? "" : "mu", cells: [band(s), T.pct(s.rate), part, Math.round(part * s.rate)] };
      });
      var next = TB.tax.marginal(o, 10000);
      var name = rg === "new" ? "new regime" : "old regime";
      var hint = "", reb = TB.tax.rebateFor(r.year), L = TB.tax.L, upto = T.lakh(reb.upto);
      if (rg === "new" && res && v.inc <= reb.upto && r.slabTax) hint = "<b>Nil tax.</b> The rebate takes off all " + T.money(r.slabTax) + " because your income is " + upto + " or less.";
      else if (rg === "new" && res && r.rebate) hint = "<b>Marginal relief.</b> Your tax is capped at the " + T.money(v.inc - reb.upto) + " you earn above " + upto + ", so " + T.money(r.rebate) + " comes off.";
      else if (r.relief) hint = "<b>Marginal relief on surcharge.</b> Crossing a surcharge line can’t cost more than the income above it, so " + T.money(r.relief) + " comes off.";
      else if (!res && v.inc <= reb.upto && r.slabTax && rg === "new") hint = "<b>No rebate for non-residents.</b> A resident on this income would pay nothing.";

      var work = [["Income taxed at slab rates", "", v.inc], ["Tax slab by slab", "Each slab’s rate on the part of your income inside it", r.slabTax]];
      if (r.rebate) work.push(["Less the rebate", rg === "new" ? "Up to " + T.money(reb.max) + " for income up to " + upto + ", with marginal relief above it" : "Up to " + T.money(L.rebateOldMax) + " for income up to " + T.lakh(L.rebateOld), -r.rebate]);
      if (r.surcharge) work.push(["Add surcharge at " + T.pct(r.surRate), "On income above ₹50 lakh", r.surcharge]);
      if (r.relief) work.push(["Less marginal relief on surcharge", "", -r.relief]);
      work.push(["Add cess at 4%", "Health and education cess on the tax and surcharge", r.cess], ["Total tax", "", r.total]);

      return {
        verdict: "Your tax: <em>" + T.money(r.total) + "</em>",
        sub: (r.total ? "That is " + T.pct(r.total / v.inc, 1) + " of your income in the " + name + " for " + r.year + ". " : "No tax in the " + name + " for " + r.year + ". ") +
          (next > 1 ? "Until marginal relief runs out, each extra ₹100 you earn adds about ₹" + Math.round(next * 100) + " to your tax." :
            "Your next ₹10,000 is taxed at " + T.pct(next, 1) + "."),
        table: { head: ["Slab", "Rate", "Your income in it", "Tax"], rows: rows, foot: ["Tax at slab rates", "", v.inc, r.slabTax] },
        rows: [r.rebate ? ["Rebate", -r.rebate] : null, r.surcharge ? ["Surcharge", r.surcharge] : null, r.relief ? ["Marginal relief", -r.relief] : null,
          ["Cess, 4%", r.cess], ["Total tax", r.total]],
        hint: hint,
        work: work,
        n: { total: r.total, slabTax: r.slabTax, rebate: r.rebate, surcharge: r.surcharge, relief: r.relief, cess: r.cess, next: Math.round(next * 1000) / 1000 },
        share: "My income tax for " + r.year + " in the " + name + ": " + T.money(r.total) + ".",
        csv: [["Slab", "Rate", "Your income in it", "Tax"]].concat(rows.map(function (x) { return [x.cells[0], x.cells[1], x.cells[2], x.cells[3]]; }),
          [["Rebate", "", "", -r.rebate], ["Surcharge", "", "", r.surcharge - r.relief], ["Cess", "", "", r.cess], ["Total tax", "", "", r.total]])
      };
    }
  });
})();
