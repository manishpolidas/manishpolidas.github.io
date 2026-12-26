/* REIT and InvIT payout tax calculator (tools/reit_invit.py). Income-tax Act, 2025: section 223(1) and (3), each part
   of the payout keeps the nature it had in the trust; Schedule V, Sl. 3 to 5, only interest, rent and the dividend from
   a company that chose section 200 are taxed; section 92(2)(k), the specified sum A - B - C on repayments; section
   72(4), the rest of a repayment comes off the cost; section 393(1), Table Sl. 4(ii), TDS (rate from the page data).
   The tax from TB.tax.compute with and without the taxable parts, each regime. */
(function () {
  var T = TB.T, M = T.money;
  var R = (T.data() || {}).r || {};
  var r2 = function (x) { return Math.round(x * 100) / 100; };
  // A per-unit amount, with paise when it has them: ₹97.65, ₹100.
  var pu = function (x) {
    x = r2(Math.max(0, x)); var w = Math.floor(x), p = Math.round((x - w) * 100);
    return TB.inr(w, true) + (p ? "." + (p < 10 ? "0" : "") + p : "");
  };

  TB.tool({
    calc: function (v) {
      if (!(R.tds > 0)) return { empty: true, emptySub: "The rules did not load. Reload the page.", n: { taxable: 0 } };
      var int = v.int || 0, div = v.div || 0, rent = v.rent || 0, oth = v.oth || 0, rep = v.rep || 0;
      var units = v.units || 0, issue = v.issue || 0, prev = v.prev || 0, taxed = v.taxed || 0, cost = v.cost || 0;
      if ([int, div, rent, oth, rep, units, issue, prev, taxed, cost, v.inc || 0].some(function (x) { return x < 0; }))
        return { empty: true, emptySub: "The amount can’t be below zero.", n: { taxable: 0 } };
      if (!(int || div || rent || oth || rep)) return { empty: true, n: { taxable: 0 } };
      if (rep && !units) return { empty: true, emptySub: "Enter the number of units you hold.", n: { taxable: 0 } };
      if (rep && !issue) return { empty: true, emptySub: "Enter the issue price per unit.", n: { taxable: 0 } };

      // Dividend: taxed only if the company chose section 200 (Schedule V, Sl. 5(b)).
      var divT = v.spv === "yes" ? div : 0, divX = div - divT;
      // Repayment: the specified sum of section 92(2)(k), per unit, no more than this year's repayment.
      var per = units ? rep / units : 0, A = prev + per;
      var spec = Math.max(0, A - issue - taxed), specU = Math.min(per, spec);
      var specT = Math.round(specU * units), cut = rep - specT;
      var taxable = int + rent + divT + specT, exempt = divX + oth;
      var tds = Math.round((int + rent + divT) * R.tds / 100);

      var base = { year: TB.tax.YEAR, age: v.age || 0, other: v.inc || 0, dedOld: 0, dedNew: 0 };
      var X = {};
      ["new", "old"].forEach(function (g) {
        var b = Object.assign({}, base, { regime: g });
        var w = Object.assign({}, b, { other: base.other + int + rent + specT, div: divT });
        var t0 = TB.tax.compute(b), t1 = TB.tax.compute(w);
        X[g] = { without: t0.total, with: t1.total, extra: t1.total - t0.total };
      });

      var rows = [], notes = [];
      if (int) rows.push(["Interest", int]);
      if (divT) rows.push(["Dividend, taxable", divT]);
      if (divX) rows.push(["Dividend, exempt", divX]);
      if (rent) rows.push(["Rent", rent]);
      if (oth) rows.push(["Other income, exempt", oth]);
      if (rep) rows.push(["Repayment taxed as specified sum", specT], ["Repayment that cuts your cost", cut]);
      rows.push(["Taxable in your hands", taxable], ["Exempt", exempt]);
      if (tds) rows.push(["TDS by the trust", tds]);
      if (taxable) rows.push(["Extra tax, new regime", X["new"].extra], ["Extra tax, old regime", X.old.extra]);

      var newCost = null;
      if (rep) {
        rows.push(["Repaid per unit, earlier years and this year (A)", pu(A)], ["Issue price per unit (B)", pu(issue)]);
        if (taxed) rows.push(["Taxed per unit in earlier years (C)", pu(taxed)]);
        rows.push(["Specified sum per unit (A − B − C)", pu(spec)]);
      }
      if (cost && units) {
        newCost = Math.max(0, cost - cut / units);
        rows.push(["Cost per unit, before", pu(cost)], ["Cost per unit, after", pu(newCost)]);
        if (cut / units > cost) notes.push("The repayment not taxed is more than your cost, so the new cost is shown as nil. How the rest is treated is not settled on this site.");
      } else if (rep) notes.push("Enter your cost per unit to see the new cost.");

      if (divX) notes.push("The dividend is exempt because the company did not choose section 200. No TDS is deducted on it.");
      if (divT) notes.push("The dividend is taxed because the company chose section 200.");
      if (rep && !specT) notes.push("Repayments on each unit are still within its issue price, so none of this year’s repayment is taxed. It comes off your cost instead.");
      if (specT) notes.push("Repayments on each unit have passed its issue price. The part above it is taxed as income from other sources (section 92(2)(k)); the Act’s TDS table has no row for it.");
      if (tds) notes.push("TDS at " + R.tds + "% on interest, rent and taxable dividend (section 393(1), Table Sl. 4(ii)), for a resident. Claim it in your return.");

      var sub = "Exempt: " + M(exempt) + "." + (rep ? " Cuts your cost: " + M(cut) + "." : "");
      return {
        verdict: "Taxable in your hands: <em>" + M(taxable) + "</em>", sub: sub, rows: rows,
        table: taxable ? { head: ["Tax for the year", "New regime", "Old regime"],
          rows: [{ cells: ["Without the payout", X["new"].without, X.old.without] }, { cells: ["With the payout", X["new"].with, X.old.with] },
            { cls: "hi", cells: ["Extra tax", X["new"].extra, X.old.extra] }] } : null,
        notes: notes,
        n: { taxable: taxable, exempt: exempt, spec: specT, cut: cut, tds: tds, newExtra: X["new"].extra, oldExtra: X.old.extra,
          newCost: newCost == null ? -1 : r2(newCost) },
        csv: [["Item", "Amount"]].concat(rows.map(function (r) { return [r[0], r[1]]; }))
      };
    }
  });
})();
