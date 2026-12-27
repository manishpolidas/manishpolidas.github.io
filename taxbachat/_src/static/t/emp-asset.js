/* Employer asset perquisite: Income-tax Rules, 2026, rule 15(5)(a), Table IV. Serial 8, an asset sold or given to the
   employee: actual cost less wear and tear (computers and electronic items 50%, motor cars 20%, both on the reducing
   balance; other assets 10% of cost) for each completed year the employer used it, less what the employee paid.
   Serial 7, an asset used at home: 10% a year of cost, or the hire charge, less what the employee pays; laptops,
   computers, tablets and phones left out; a car is valued under rule 15(3) instead. Extra tax from TB.tax.compute.
   Figures from tools/emp_asset.py through TB.T.data(). */
(function () {
  var T = TB.T, M = T.money, D = T.data(), R = D.rule, esc = TB.esc;
  var amt = function (x) { return Math.max(0, Math.round(TB.tax.parse(x, {}) || 0)); };
  var ul = function (a) { return '<ul class="ea-l">' + a.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>"; };
  var NAME = { elec: "Electronic item", car: "Motor car", oth: "Other asset" };

  function calc(v) {
    var list = T.list(v, "as").map(function (r) {
      return { kd: r.kd === "car" || r.kd === "oth" ? r.kd : "elec", use: r.how === "use", cost: amt(r.cost), yrs: Math.floor(amt(r.yrs)),
        rent: amt(r.rent), mo: Math.min(12, amt(r.mo) || 12), paid: amt(r.paid) };
    }).filter(function (a) { return a.cost || a.rent; });
    if (!list.length) return { empty: true, emptySub: "Enter the asset's cost to your employer to see the perquisite.", n: { total: 0, extra: 0 } };

    var rows = [], work = [], notes = [], total = 0, carUse = false, elecUse = false, over = false;
    list.forEach(function (a, i) {
      var lab = NAME[a.kd] + " " + (i + 1), perk = 0, why = "";
      if (!a.use) {
        var val;
        if (a.kd === "oth") {
          val = Math.max(0, Math.round(a.cost * (1 - R.wtOther * a.yrs / 100)));
          why = M(a.cost) + " less " + R.wtOther + "% of cost × " + a.yrs + " year" + (a.yrs === 1 ? "" : "s");
        } else {
          var p = a.kd === "car" ? R.wtCar : R.wtElec;
          val = Math.round(a.cost * Math.pow(1 - p / 100, a.yrs));
          why = M(a.cost) + " less " + p + "% a year on the reducing balance for " + a.yrs + " year" + (a.yrs === 1 ? "" : "s");
        }
        perk = Math.max(0, val - a.paid);
        if (a.paid > val) over = true;
        work.push([lab + ": value after wear and tear", why, val]);
        if (a.paid) work.push([lab + ": less what you paid", "", -Math.min(a.paid, val)]);
        rows.push([lab, "Bought from your employer", val, a.paid, perk]);
      } else if (a.kd === "car") {
        carUse = true;
        rows.push([lab, "Used: valued under rule 15(3)", 0, a.paid, 0]);
      } else if (a.kd === "elec") {
        elecUse = true;
        rows.push([lab, "Used: left out of serial 7", 0, a.paid, 0]);
      } else {
        var yr = a.rent ? a.rent : Math.round(a.cost * R.usePct / 100), val2 = Math.round(yr * a.mo / 12);
        perk = Math.max(0, val2 - a.paid);
        work.push([lab + ": value of use", (a.rent ? "Hire charge " + M(a.rent) : R.usePct + "% of " + M(a.cost)) + " × " + a.mo + " ÷ 12 months", val2]);
        if (a.paid) work.push([lab + ": less what you pay for the use", "", -Math.min(a.paid, val2)]);
        rows.push([lab, "Used at home", val2, a.paid, perk]);
      }
      total += perk;
    });
    work.push(["Taxable perquisite", "", total]);

    var sal = amt(v.salary), rg = v.regime === "old" ? "old" : "new", extra = 0, t0 = null, t1 = null;
    if (sal > 0) {
      var o = { regime: rg, year: TB.year() };
      t0 = TB.tax.compute(Object.assign({ salary: sal }, o)).total;
      t1 = TB.tax.compute(Object.assign({ salary: sal + total }, o)).total;
      extra = Math.max(0, t1 - t0);
      work.push(["Your tax without the perquisite", rg === "old" ? "Old regime" : "New regime", t0], ["Your tax with it", "", t1], ["Extra tax", "The difference", extra]);
    }

    if (carUse) notes.push("A car you use is valued by the month under rule 15(3), Table II, not here: see the company car perquisite calculator.");
    if (elecUse) notes.push("Use of a laptop, computer, tablet or mobile phone is left out of serial 7, so no perk is shown for it. Ask payroll how they treat other electronic items you only use.");
    if (over) notes.push("Where you paid more than the value after wear and tear, the perquisite is nil; the excess is not a loss you can claim.");
    notes.push("Only completed years of your employer's use count for wear and tear; a part year does not. For use over part of the year, the 10% a year is spread by the month here: check with payroll.");
    notes.push("Information, not advice. Your employer's payroll values the perk and shows it on Form 16.");

    var steps = ["Ask payroll for the asset's actual cost and the date it was first put to use, to check the completed years.",
      "Check the perquisite appears on your Form 16 and that TDS was cut on it."];
    if (carUse) steps.push("Work out the car you use with the company car perquisite calculator.");

    return {
      n: { total: total, extra: extra, taxWith: t1, taxWithout: t0 },
      verdict: total ? "Taxable perquisite: <em>" + M(total) + "</em>" : "No taxable perquisite: <em>" + M(0) + "</em>",
      sub: total ? (sal ? "It adds about " + M(extra) + " to your tax for the year." : "Enter your salary to see the extra tax.") : "On your figures nothing here is a taxable perk.",
      table: { head: ["Asset", "How", "Value", "You paid", "Perquisite"],
        rows: rows.map(function (r) { return { cls: r[4] > 0 ? "hi" : "", cells: [r[0], r[1], r[2], r[3], r[4]] }; }),
        foot: ["Total", "", "", "", total] },
      rows: [["Taxable perquisite", total], ["Extra tax", sal ? extra : "Enter your salary"]],
      work: work, notes: notes,
      next: '<div class="nx"><p><b>Next steps</b></p>' + ul(steps) + "</div>",
      share: "Employer asset perquisite: " + T.strip(M(total)) + ".",
      csv: [["Asset", "How", "Value", "You paid", "Perquisite"]].concat(rows)
    };
  }

  TB.calc["employer-asset-perquisite-calculator"] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "employer-asset-perquisite-calculator") TB.tool({ calc: calc });
})();
