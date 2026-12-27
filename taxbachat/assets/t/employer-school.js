/* Employer school perk: Income-tax Rules, 2026, rule 15(4), Table III, serial 3. Own school, or another school by
   reason of employment: a similar school's fee less what the employee pays, taxed (the whole value) for a child whose
   value is over the per-child monthly amount; the excess-only reading shown in a note. Fees the employer pays: what
   it spends less what the employee pays. A school benefit is taken as section 17(1)(c) (director, 20% holder or
   salary in money over the rule 17 amount); fees paid as section 17(1)(f). Extra tax from TB.tax.compute.
   Figures from tools/employer_school.py through TB.T.data(). */
(function () {
  var T = TB.T, M = T.money, D = T.data(), R = D.rule, esc = TB.esc;
  var on = function (x) { return x === true || x === "1" || x === 1 || x === "on"; };
  var amt = function (x) { return Math.max(0, Math.round(TB.tax.parse(x, {}) || 0)); };
  var ul = function (a) { return '<ul class="es-l">' + a.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>"; };

  function calc(v) {
    var kids = T.list(v, "ch").map(function (r) {
      var mo = amt(r.mo);
      return { cost: amt(r.cost), pay: amt(r.pay), mo: mo > 0 ? Math.min(12, mo) : 12 };
    }).filter(function (k) { return k.cost > 0; });
    if (!kids.length) return { empty: true, emptySub: "Enter the fee a similar school charges for each child.", n: { total: 0, extra: 0, alt: 0, kids: 0 } };

    var how = v.how === "tie" || v.how === "pays" ? v.how : "own", pays = how === "pays";
    var sal = amt(v.salary), dir = on(v.dir), spec = pays || dir || !sal || sal > R.specSal;
    var rows = [], work = [], notes = [], n = { kids: kids.length }, t = 0, alt = 0;

    kids.forEach(function (k, i) {
      var val = Math.max(0, k.cost - k.pay), over = !pays && val > R.perChild, perk, why;
      if (pays) { perk = val * k.mo; why = "Fees paid for you, less what you pay (section 17(1)(f))"; }
      else if (!spec) { perk = 0; why = "Salary in money " + M(R.specSal) + " or less, not a director: not taxed (section 17(1)(c))"; }
      else if (!over) { perk = 0; why = "Value " + M(val) + " a month, within " + M(R.perChild); }
      else { perk = val * k.mo; why = "Value " + M(val) + " a month, over " + M(R.perChild) + ": the whole value"; }
      var a = pays ? perk : spec && over ? (val - R.perChild) * k.mo : 0;
      rows.push(["Child " + (i + 1), k.cost * k.mo, k.pay * k.mo, perk, why]);
      work.push(["Child " + (i + 1), "(" + M(k.cost) + (k.pay ? " less " + M(k.pay) + " you pay" : "") + ") × " + k.mo + " months", perk]);
      n["c" + (i + 1)] = perk;
      t += perk; alt += a;
    });
    work.push(["Taxable perk", "", t]);

    var rg = v.regime === "old" ? "old" : "new", extra = 0, extraAlt = 0, t0, t1;
    if (sal > 0 && t > 0) {
      var o = { regime: rg, year: TB.year() };
      t0 = TB.tax.compute(Object.assign({ salary: sal }, o)).total;
      t1 = TB.tax.compute(Object.assign({ salary: sal + t }, o)).total;
      extra = Math.max(0, t1 - t0);
      extraAlt = Math.max(0, TB.tax.compute(Object.assign({ salary: sal + alt }, o)).total - t0);
      work.push(["Your tax without the perk", rg === "old" ? "Old regime" : "New regime", t0], ["Your tax with it", "", t1], ["Extra tax", "The difference", extra]);
    }
    if (!pays && alt !== t) notes.push("The rule taxes the value where it is over " + M(R.perChild) + " a month a child. If payroll reads it as taxing only the part above that, the perk is " + M(alt) + (sal ? " and the extra tax about " + M(extraAlt) : "") + ".");
    if (!pays) notes.push("The rule says the test is on “the cost of such education or value of such benefit”; this page tests the value after what you pay. Check with payroll.");
    if (!pays && !dir && !sal) notes.push("Enter your salary in money: a school benefit is taxed only above " + M(R.specSal) + ", or for a director or 20% holder. It is counted as taxed until you do.");
    if (!pays) notes.push("The rules do not name the clause of section 17(1) this benefit falls under; this page takes it as section 17(1)(c). Check with payroll.");
    if (pays) notes.push("Fees your employer pays are valued at what it spends, with no monthly amount left out.");
    notes.push("A children's education or hostel allowance paid in cash is a separate item, not part of this perk.");
    notes.push("Information, not advice. Your employer's payroll values the perk and shows it on Form 16.");

    n.total = t; n.alt = alt; n.extra = extra; n.spec = spec;
    var steps = ["Ask payroll which school they compare with and whether they tax the whole value or the excess.",
      "Check the perk appears on your Form 16 and that TDS was cut on it."];
    return {
      n: n,
      verdict: t ? "Taxable school perk: <em>" + M(t) + "</em>" : "No taxable school perk: <em>" + M(0) + "</em>",
      sub: t ? (sal ? "It adds about " + M(extra) + " to your tax for the year." : "Enter your salary to see the extra tax.") : "On your figures the schooling is not a taxable perk.",
      table: { head: ["Child", "Fee for the year", "You pay", "Perk", "Why"],
        rows: rows.map(function (r) { return { cls: r[3] > 0 ? "hi" : "", cells: r }; }),
        foot: ["Total", "", "", t, ""] },
      rows: [["Taxable perk", t], ["Extra tax", sal ? extra : "Enter your salary"]],
      work: work, notes: notes,
      next: '<div class="nx"><p><b>Next steps</b></p>' + ul(steps) + "</div>",
      share: "Employer school perk: " + T.strip(M(t)) + ".",
      csv: [["Child", "Fee for the year", "You pay", "Perk", "Why"]].concat(rows)
    };
  }

  TB.calc["employer-school-perk-calculator"] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "employer-school-perk-calculator") TB.tool({ calc: calc });
})();
