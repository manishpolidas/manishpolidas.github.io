/* Holiday and tour perk: Income-tax Rules, 2026, rule 15(5), Table IV, serial 2 (section 17(1)(e), any salary level).
   Each trip: the employer's spending, less leave travel concession and what the employee pays; a stay at the
   employer's own facility not open to all alike at the public price. Recovery is written only for an extended tour,
   so the figure without it is given in a note for the rest. Extra tax from TB.tax.compute. */
(function () {
  var T = TB.T, M = T.money, esc = TB.esc;
  var amt = function (x) { return Math.max(0, Math.round(TB.tax.parse(x, {}) || 0)); };
  var ul = function (a) { return '<ul class="ht-l">' + a.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>"; };
  var KIND = { hol: "Holiday", fam: "Family on official tour", ext: "Tour extended into vacation" };

  function calc(v) {
    var trips = T.list(v, "tr").map(function (r) {
      var k = { kind: KIND[r.kind] ? r.kind : "hol", trav: amt(r.trav), stay: amt(r.stay), tour: amt(r.tour), oth: amt(r.oth),
        fac: r.fac === "own" || r.fac === "all" ? r.fac : "out", pub: amt(r.pub), pay: amt(r.pay) };
      k.lta = k.kind === "hol" ? Math.min(k.trav, amt(r.lta)) : 0;
      k.ltaOff = k.kind !== "hol" && amt(r.lta) > 0;
      if (k.fac !== "own") k.pub = 0;
      return k;
    }).filter(function (k) { return k.trav + k.stay + k.tour + k.oth + k.pub > 0; });
    if (!trips.length) return { empty: true, emptySub: "Enter what your employer paid for a trip.", n: { total: 0, extra: 0, gross: 0, trips: 0 } };

    var sal = amt(v.salary), rows = [], work = [], notes = [], n = { trips: trips.length }, t = 0, gross = 0, alt = 0;
    var noPub = false, all = false, ltaOff = false, lta = 0;
    trips.forEach(function (k, i) {
      var pub = k.fac === "own" && k.pub > 0, stay = pub ? k.pub : k.stay, name = "Trip " + (i + 1);
      if (k.fac === "own" && !pub) noPub = true;
      if (k.fac === "all" && k.stay) all = true;
      if (k.ltaOff) ltaOff = true;
      lta += k.lta;
      var val = k.trav - k.lta + stay + k.tour + k.oth, perk = Math.max(0, val - k.pay);
      [["travel", k.trav], ["stay" + (pub ? ", at the public price" : ""), stay], ["touring", k.tour], ["meals and other", k.oth]].forEach(function (h) {
        if (h[1]) work.push([name + ": " + h[0], "", h[1]]);
      });
      if (k.lta) work.push([name + ": less leave travel concession", "Worked out separately", -k.lta]);
      if (k.pay) work.push([name + ": less what you paid", k.pay > val ? "Up to the value" : "", -Math.min(k.pay, val)]);
      work.push([name + ": taxable value", KIND[k.kind], perk]);
      rows.push([name + ": " + KIND[k.kind].toLowerCase(), val, k.pay, perk]);
      n["t" + (i + 1)] = perk;
      t += perk; gross += val; alt += k.kind === "ext" ? perk : val;
    });
    work.push(["Taxable perk", "", t]);

    var rg = v.regime === "old" ? "old" : "new", extra = 0, t0, t1;
    if (sal > 0 && t > 0) {
      var o = { regime: rg, year: TB.year() };
      t0 = TB.tax.compute(Object.assign({ salary: sal }, o)).total;
      t1 = TB.tax.compute(Object.assign({ salary: sal + t }, o)).total;
      extra = Math.max(0, t1 - t0);
      work.push(["Your tax without the perk", rg === "old" ? "Old regime" : "New regime", t0], ["Your tax with it", "", t1], ["Extra tax", "The difference", extra]);
    }
    if (noPub) notes.push("A stay at your employer's own holiday home not open to all employees alike is valued at what others charge the public. Enter that price; until then your employer's cost is used.");
    if (all) notes.push("For a holiday home open to all employees alike the rule gives no separate value, so your employer's cost is used. Some payrolls may take it as nil: ask yours.");
    if (alt !== t) notes.push("The rule says in words that what you pay comes off only for an extended tour. If payroll does not take it off the other trips, the perk is " + M(alt) + ".");
    if (lta) notes.push("Leave travel concession of " + M(lta) + " is left out here. Any part of it that is not exempt is taxed as salary.");
    if (ltaOff) notes.push("Leave travel concession is counted only on a holiday trip, so the amount entered on a tour is ignored.");
    notes.push("Information, not advice. Your employer's payroll values the perk and shows it on Form 16.");

    n.total = t; n.gross = gross; n.alt = alt; n.extra = extra;
    var steps = ["Keep the tour approval, and bills split by person and by official and extra days.",
      "Ask payroll whether it takes off what you paid.",
      "Check the perk appears on your Form 16 and that TDS was cut on it."];
    return {
      n: n,
      verdict: t ? "Taxable holiday and tour perk: <em>" + M(t) + "</em>" : "No taxable holiday perk: <em>" + M(0) + "</em>",
      sub: t ? (sal ? "It adds about " + M(extra) + " to your tax for the year." : "Enter your salary to see the extra tax.") : "What you paid, or your leave travel concession, covers the value here.",
      table: { head: ["Trip", "Value", "You paid", "Perk"],
        rows: rows.map(function (r) { return { cls: r[3] > 0 ? "hi" : "", cells: r }; }),
        foot: ["Total", gross, "", t] },
      rows: [["Taxable perk", t], ["Extra tax", sal ? extra : "Enter your salary"]],
      work: work, notes: notes,
      next: '<div class="nx"><p><b>Next steps</b></p>' + ul(steps) + "</div>",
      share: "Holiday and tour perk: " + T.strip(M(t)) + ".",
      csv: [["Trip", "Value", "You paid", "Perk"]].concat(rows)
    };
  }

  TB.calc["holiday-and-tour-perk-calculator"] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "holiday-and-tour-perk-calculator") TB.tool({ calc: calc });
})();
