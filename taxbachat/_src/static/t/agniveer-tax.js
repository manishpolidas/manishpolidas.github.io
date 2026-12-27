/* Agniveer tax calculator (tools/agniveer_tax.py). Income-tax Act, 2025: section 16(l) (Gazette page 38) puts the
   Government's contribution to the Agniveer Corpus Fund in salary; section 125(2) (page 161) takes all of it off, in
   both regimes (202(2)(a)(xii), page 227); section 125(1) takes off the Agniveer's own contribution, old regime only.
   Schedule II Sl. No. 7 (page 501): a payment from the Fund is exempt. Tax through TB.tax.compute. The package and the
   share come from the user (the scheme sets them, not the Act). */
(function () {
  var T = TB.T, M = T.money, SLUG = "agniveer-tax-calculator";
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };

  function calc(v) {
    var pkg = v.pkg > 0 ? v.pkg : 0, exit = v.exit > 0 ? v.exit : 0;
    if (!(pkg > 0)) return { empty: true, n: { salary: 0, taxNew: 0, taxOld: 0 } };
    var months = v.months > 0 ? Math.min(12, v.months) : 12, pct = v.pct > 0 ? Math.min(100, v.pct) : 30;
    var ownM = Math.round(pkg * pct / 100), govM = v.gov > 0 ? v.gov : ownM;
    var own = Math.round(ownM * months), gov = Math.round(govM * months), pay = Math.round(pkg * months);
    var salary = pay + gov, other = v.other > 0 ? v.other : 0, ded = v.ded > 0 ? v.ded : 0;
    var yr = TB.year(), rg = v.regime === "old" ? "old" : "new";
    var base = { year: yr, age: 25, salary: salary, other: other, dedNew: gov, dedOld: gov + own + ded };
    var tNew = TB.tax.compute(Object.assign({}, base, { regime: "new" }));
    var tOld = TB.tax.compute(Object.assign({}, base, { regime: "old" }));
    var mine = rg === "new" ? tNew : tOld, alt = rg === "new" ? tOld : tNew;
    var altName = rg === "new" ? "old" : "new";

    var notes = [
      "The Government's " + M(gov) + " is in your salary (section 16(l)) and comes off in full under section 125(2), in both regimes: net nil.",
      rg === "new" ? "Your own " + M(own) + " does not come off in the new regime; section 125(1) (old 80CCH) is for the old regime only."
        : "Your own " + M(own) + " comes off under section 125(1) (old 80CCH).",
      alt.total < mine.total ? "The " + altName + " regime comes to " + M(alt.total) + ", " + M(mine.total - alt.total) + " less. Pick the regime when you file."
        : "The " + altName + " regime comes to " + M(alt.total) + ", not less.",
      "The package and the " + pct + "% share are as you entered them; check them against your pay slip and Form 130."
    ];
    if (exit) notes.push("Seva Nidhi of " + M(exit) + ": a payment from the Agniveer Corpus Fund, exempt under Schedule II, Sl. No. 7 (old 10(12C)) in both regimes. It is not added to your income.");
    var work = [["Package", months + " months of " + M(pkg), pay], ["Government's contribution", "Added to salary, section 16(l)", gov],
      ["Salary", "", salary], ["Government's contribution", "Section 125(2), both regimes", -gov],
      ["Your own contribution", "Section 125(1), old regime only", rg === "old" ? -own : 0]];
    (mine.lines || []).forEach(function (l) { if (/Standard deduction|Total income|Tax at slab rates|Rebate|cess/.test(l[0])) work.push([l[0], rg === "new" ? "New regime" : "Old regime", l[1]]); });
    work.push(["Tax", "With cess", mine.total]);
    if (exit) work.push(["Seva Nidhi", "Exempt, Schedule II Sl. No. 7", 0]);

    var nx = [["agniveer-corpus-fund", "Agniveer Corpus Fund: the break"], ["exempt-receipt-finder", "Other money that is tax-free"]];
    if (other || ded) nx.push(["income-tax-calculator", "Your whole tax for the year"]);
    return {
      verdict: "Tax for " + yr + ": <em>" + M(mine.total) + "</em> in the " + rg + " regime",
      sub: "On a salary of " + M(salary) + " including the Government's Corpus Fund contribution, which comes off in full. " +
        (exit ? "The Seva Nidhi is tax-free." : ""),
      rows: [["Salary", salary], ["Government's contribution (off in both regimes)", gov], ["Your own contribution (off in the old regime)", own],
        ["Tax, new regime", tNew.total], ["Tax, old regime", tOld.total]],
      work: work, notes: notes,
      next: "<div class=\"nx\"><p><b>Next steps</b></p><ul>" + nx.map(function (x) { return "<li>" + a(x[0], x[1]) + "</li>"; }).join("") + "</ul></div>",
      n: { salary: salary, own: own, gov: gov, taxNew: tNew.total, taxOld: tOld.total, tax: mine.total, exempt: exit },
      text: "Agniveer, " + yr + ": salary " + M(salary) + "; Government's contribution " + M(gov) + " off in both regimes; own " + M(own) +
        " off in the old regime; tax new " + M(tNew.total) + ", old " + M(tOld.total) + ".",
      csv: [["Item", "Amount"], ["Salary", salary], ["Government contribution", gov], ["Own contribution", own], ["Tax new", tNew.total], ["Tax old", tOld.total], ["Seva Nidhi (exempt)", exit]]
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
