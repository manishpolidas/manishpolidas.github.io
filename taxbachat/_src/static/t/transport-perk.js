/* Transport employer free travel: Income-tax Rules, 2026, rule 15(4), Table III, serial 4: the public fare less what
   the employee pays, for private journeys. Airline and railway staff, and employers not in transport, are outside the
   serial. Taken as a section 17(1)(c) benefit (director, 20% holder or salary in money over the rule 17 amount).
   Extra tax from TB.tax.compute. Figures from tools/transport_perk.py through TB.T.data(). */
(function () {
  var T = TB.T, M = T.money, D = T.data(), R = D.rule, esc = TB.esc;
  var on = function (x) { return x === true || x === "1" || x === 1 || x === "on"; };
  var amt = function (x) { return Math.max(0, Math.round(TB.tax.parse(x, {}) || 0)); };
  var ul = function (a) { return '<ul class="tf-l">' + a.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>"; };

  function calc(v) {
    var js = T.list(v, "jr").map(function (r) {
      return { fare: amt(r.fare), num: amt(r.num) || 1, paid: amt(r.paid) };
    }).filter(function (k) { return k.fare > 0; });
    if (!js.length) return { empty: true, emptySub: "Enter the public fare for a journey you or your family took.", n: { total: 0, extra: 0, value: 0 } };

    var biz = /^(ship|goods|air|rail|none)$/.test(v.biz) ? v.biz : "bus", excl = biz === "air" || biz === "rail", inn = !excl && biz !== "none";
    var sal = amt(v.salary), dir = on(v.dir), spec = dir || !sal || sal > R.specSal;
    var why = excl ? "Airline and railway staff are left out of this rule" : biz === "none" ? "Your employer does not carry passengers or goods"
      : !spec ? "Salary in money " + M(R.specSal) + " or less, not a director: not taxed (section 17(1)(c))" : "";
    var rows = [], work = [], notes = [], n = {}, t = 0, value = 0;
    js.forEach(function (k, i) {
      var val = Math.max(0, k.fare - k.paid) * k.num, perk = inn && spec ? val : 0, name = "Journey " + (i + 1);
      rows.push([name, k.fare * k.num, k.paid * k.num, perk, why || (val ? "Public fare less what you pay" : "You pay the public fare")]);
      work.push([name, "(" + M(k.fare) + (k.paid ? " less " + M(k.paid) + " you pay" : "") + ") × " + k.num, val]);
      n["j" + (i + 1)] = perk;
      value += val; t += perk;
    });
    if (why) work.push(["Not counted", why, -value]);
    work.push(["Taxable perk", "", t]);

    var rg = v.regime === "old" ? "old" : "new", extra = 0, t0, t1;
    if (sal > 0 && t > 0) {
      var o = { regime: rg, year: TB.year() };
      t0 = TB.tax.compute(Object.assign({ salary: sal }, o)).total;
      t1 = TB.tax.compute(Object.assign({ salary: sal + t }, o)).total;
      extra = Math.max(0, t1 - t0);
      work.push(["Your tax without the perk", rg === "old" ? "Old regime" : "New regime", t0], ["Your tax with it", "", t1], ["Extra tax", "The difference", extra]);
    }
    if (excl) notes.push("The rule leaves out airline and railway staff but does not say in words that their free travel is tax-free. A separate catch-all (rule 15(5), Table IV, serial 9) values other benefits at the employer's cost. Ask payroll how it treats staff travel.");
    if (biz === "none") notes.push("This rule covers only employers who carry passengers or goods. Tickets another employer pays for may be a holiday perk, valued at its cost: use the holiday and tour perk calculator.");
    if (inn && !dir && !sal) notes.push("Enter your salary in money: this benefit is taxed only above " + M(R.specSal) + ", or for a director or 20% holder. It is counted as taxed until you do.");
    if (inn) notes.push("The rules do not name the clause of section 17(1) this benefit falls under; this page takes it as section 17(1)(c). Check with payroll.");
    notes.push("Information, not advice. Your employer's payroll values the perk and shows it on Form 16.");

    n.total = t; n.value = value; n.extra = extra; n.spec = spec; n.covered = inn;
    var steps = inn ? ["Keep each ticket or pass, the public fare on that day and proof of what you paid.",
      "Check the perk appears on your Form 16 and that TDS was cut on it."]
      : [excl ? "Ask payroll how it treats staff travel and whether it adds anything to Form 16." : "Work out tickets your employer paid for as a holiday or tour instead."];
    return {
      n: n,
      verdict: t ? "Taxable free travel perk: <em>" + M(t) + "</em>" : inn ? "No taxable travel perk: <em>" + M(0) + "</em>" : "Not valued under this rule: <em>" + M(0) + "</em>",
      sub: t ? (sal ? "It adds about " + M(extra) + " to your tax for the year." : "Enter your salary to see the extra tax.")
        : why ? why + "." : "You pay the public fare, so there is no perk.",
      table: { head: ["Journey", "Public fare", "You pay", "Perk", "Why"],
        rows: rows.map(function (r) { return { cls: r[3] > 0 ? "hi" : "", cells: r }; }),
        foot: ["Total", "", "", t, ""] },
      rows: [["Taxable perk", t], ["Extra tax", sal ? extra : "Enter your salary"]],
      work: work, notes: notes,
      next: '<div class="nx"><p><b>Next steps</b></p>' + ul(steps) + "</div>",
      share: "Free travel perk: " + T.strip(M(t)) + ".",
      csv: [["Journey", "Public fare", "You pay", "Perk", "Why"]].concat(rows)
    };
  }

  TB.calc["transport-employer-free-travel-perk"] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "transport-employer-free-travel-perk") TB.tool({ calc: calc });
})();
