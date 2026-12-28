/* Salary arrears relief (section 89, now 157): tax this year with and without the arrears, against the extra tax
   the same pay would have caused in each earlier year. Tax is compared before cess, as in Form 10E and Form 39. */
(function () {
  var T = TB.T;

  // Slabs as [upper limit, rate] for tax years before 2023-24. The old regime has not changed since 2017-18;
  // the new regime of 2020-21 to 2022-23 has no standard deduction and is shown on income after any deduction.
  var NEW_20 = [[250000, 0], [500000, 0.05], [750000, 0.1], [1000000, 0.15], [1250000, 0.2], [1500000, 0.25], [Infinity, 0.3]];
  function oldSlabs(age) {
    if (age >= 80) return [[500000, 0], [1000000, 0.2], [Infinity, 0.3]];
    return [[age >= 60 ? 300000 : 250000, 0], [500000, 0.05], [1000000, 0.2], [Infinity, 0.3]];
  }
  function slabTax(inc, slabs) {
    var t = 0, prev = 0;
    for (var i = 0; i < slabs.length; i++) {
      if (inc > prev) t += (Math.min(inc, slabs[i][0]) - prev) * slabs[i][1];
      prev = slabs[i][0];
    }
    return t;
  }
  // Surcharge bands: income over the limit pays that rate. Marginal relief keeps tax plus surcharge from rising
  // by more than the income over the limit.
  function bands(year) {
    return year === "2018-19" ? [[1e7, 0.15], [5e6, 0.1]] : [[5e7, 0.37], [2e7, 0.25], [1e7, 0.15], [5e6, 0.1]];
  }
  function before(year, rg, age, inc) {
    var slabs = rg === "new" ? NEW_20 : oldSlabs(age);
    var t = slabTax(inc, slabs);
    if (year === "2018-19") { if (inc <= 350000) t = Math.max(0, t - 2500); }
    else if (inc <= 500000) t = Math.max(0, t - 12500);
    return t;
  }
  function oldYearTax(year, rg, age, inc) {
    inc = Math.max(0, inc);
    rg = year < "2020-21" ? "old" : rg;
    var b = bands(year), rate = 0, th = 0, i;
    for (i = 0; i < b.length; i++) if (inc > b[i][0]) { th = b[i][0]; rate = b[i][1]; break; }
    var t = before(year, rg, age, inc) * (1 + rate);
    if (th) {
      var lower = 0;
      for (i = 0; i < b.length; i++) if (b[i][0] < th) { lower = b[i][1]; break; }
      t = Math.min(t, before(year, rg, age, th) * (1 + lower) + (inc - th));
    }
    return t;
  }
  // Tax before cess for any year.
  function pre(year, rg, age, inc) {
    inc = Math.max(0, inc);
    if (year >= "2023-24") {
      var r = TB.tax.compute({ regime: rg, year: year, age: age, other: inc, std: 0 });
      return r.total - r.cess;
    }
    return oldYearTax(year, rg, age, inc);
  }

  // ---- BEGIN round-107 H20: the date of receipt picks the tax year. Section 15(1)(c) of the 2025 Act taxes arrears in the year
  // they are "paid or allowed". Blank, or a date in 2026-27: this page's usual answer. A date in 2027-28: worked by
  // t/next-year.js, which labels it. Earlier: the 1961 Act and Form 10E, not worked here.
  var N = TB.nextYear, y0 = +N.YR.slice(0, 4);
  function when(v) {
    var d = /^\d{4}-\d{2}-\d{2}$/.test(v.recv || "") ? v.recv : "";
    if (d && d < y0 + "-04-01") return { stop: "Choose a date from 1 April " + y0 + ". Arrears received before that belong to an earlier year, when the old Form 10E (section 89 of the 1961 Act) applied. This page does not work out those years." };
    if (d > (y0 + 2) + "-03-31") return { stop: "Choose a date up to 31 March " + (y0 + 2) + ". This page does not go further ahead." };
    return { nx: d > (y0 + 1) + "-03-31" ? N.at("Arrears received from April " + (y0 + 1) + " count in tax year " + N.NY + ".") : null };
  }
  // ---- END round-107 H20

  TB.tool({
    render: function (r, v) {   // round-107 H20
      var L = when(v).nx || null, tip = document.getElementById("recvt");
      if (tip) tip.hidden = !L;
      N.paint(r, L);
    },
    calc: function (v) {
      var W = when(v), nx = W.nx, YL = nx ? nx.label : "2026-27";   // round-107 H20
      if (W.stop) return { empty: true, emptySub: N.mark(W.stop) };
      var rows = T.list(v, "yr");
      var list = rows.map(function (r) { return { year: r.yr, arr: r.arr || 0, inc: r.inc || 0, rg: r.rg === "old" ? "old" : "new" }; })
        .filter(function (r) { return r.arr > 0; });
      var total = list.reduce(function (a, r) { return a + r.arr; }, 0);
      if (!total) return { empty: true, emptySub: "Enter the arrears you received and the year each part belongs to." };
      if (list.some(function (r) { return r.year >= YL; })) return { empty: true, emptySub: N.mark("Choose an earlier year in each row. Pay for " + YL + " that you got in " + YL + " is ordinary salary for the year: add it to your salary instead. Got it after March " + (y0 + 1) + "? Put that date in the first box.") };   // round-107 H20
      if (!v.sal) return { empty: true, emptySub: nx ? N.mark("Enter your salary for " + YL + ", without the arrears.") : "Enter your salary for 2026-27, without the arrears." };
      var rg = v.regime === "old" ? "old" : "new", age = v.age || 0;
      // Deductions are typed as old-regime ones ("ignored in the new regime"): dedOld only, as TB.tax.compute applies a plain `ded` in both.
      var o = { regime: rg, year: nx ? nx.year : "2026-27", age: age, salary: v.sal, dedOld: v.ded || 0, dedNew: 0 };
      var w0 = TB.tax.compute(o), w1 = TB.tax.compute(Object.assign({}, o, { salary: v.sal + total }));
      var p0 = w0.total - w0.cess, p1 = w1.total - w1.cess;
      var A = p1 - p0;

      var B = 0, lines = [];
      list.forEach(function (r) {
        var a = pre(r.year, r.rg, age, r.inc), b = pre(r.year, r.rg, age, r.inc + r.arr), d = b - a;
        B += d;
        lines.push({ cells: [r.year + (r.year < "2020-21" && r.rg === "new" ? " (old regime)" : ""), r.arr, r.inc, Math.round(a), Math.round(b), Math.round(d)] });
      });
      var relief = Math.max(0, A - B), cess = nx ? nx.L.cess : 0.04;
      var saving = Math.round(relief * (1 + cess));
      var after = w1.total - saving;

      var work = [["Salary for " + YL + " with the arrears", T.money(v.sal) + " + " + T.money(total), v.sal + total],
        ["Tax with the arrears", "Before cess", Math.round(p1)], ["Tax without the arrears", "Before cess", Math.round(p0)],
        ["A: extra tax this year because of the arrears", "", Math.round(A)]];
      lines.forEach(function (l) { work.push(["Extra tax in " + l.cells[0], "Tax on " + T.money(l.cells[2] + l.cells[1]) + " less tax on " + T.money(l.cells[2]), l.cells[5]]); });
      work.push(["B: extra tax in the earlier years", "Total of the years above", Math.round(B)],
        ["Relief", "A less B, never below nil", Math.round(relief)],
        ["Saving with cess", "Relief plus " + T.pct(cess) + " cess on it", saving]);

      return {
        verdict: (nx ? nx.wrap : String)(relief > 0 ? "Your relief: <em>" + T.money(Math.round(relief)) + "</em>" : "No relief: <em>nil</em>"),
        sub: relief > 0 ? "Claim it with Form 39 and it cuts your tax by about " + T.money(saving) + " with cess, from " + T.money(w1.total) + " to " + T.money(after) + "." :
          "Spreading the arrears over the earlier years would not lower your tax, so Form 39 will not help here.",
        cmp: [{ label: "Tax this year with the arrears", value: w1.total, rows: [["Without the arrears", w0.total], ["Extra tax from the arrears", w1.total - w0.total]] },
          { label: "After relief", value: after, win: relief > 0, rows: [["Saving", saving]] }],
        table: { head: ["Year", "Arrears", "Income that year", "Tax without", "Tax with", "Extra tax"], rows: lines,
          foot: ["Earlier years", total, "", "", "", Math.round(B)] },
        hint: "<b>File Form 39 first.</b> Form 39 (which replaced Form 10E) is filed on the e-filing portal before you file your return, which then claims the relief. For the tax year 2026-27 onwards, Form 39 applies; for 2025-26 and earlier, the old Form 10E (section 89).",
        work: work,
        notes: ["Tax for years before 2023-24 uses slab tables built into this page, checked against the Finance Acts of those years. Your age today is used for every year.",
          "The relief is the tax this year on the arrears less the tax the same arrears would have caused in the earlier years, as Rule 21AA’s method did; the new Rule 73 of the Income-tax Rules, 2026 carries it on."],
        n: { A: Math.round(A), B: Math.round(B), relief: Math.round(relief), saving: saving, taxWith: w1.total, taxWithout: w0.total, total: total },
        csv: (nx ? [["Received in tax year " + YL + nx.plain, "", "", "", "", ""]] : []).concat([["Year", "Arrears", "Income that year", "Tax without", "Tax with", "Extra tax"]], lines.map(function (l) { return l.cells; }))
      };
    }
  });
})();
