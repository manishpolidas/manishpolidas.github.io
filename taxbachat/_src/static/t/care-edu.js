/* Education loan interest (80E, now section 129): the EMI schedule by tax year, the interest that is deductible
   (no cap, but only for eight years from the year repayment starts), and the tax saved in the old regime. */
(function () {
  var T = TB.T, M = T.money, R = Math.round;
  var MON = ["April", "May", "June", "July", "August", "September", "October", "November", "December", "January", "February", "March"];

  TB.tool({
    calc: function (v) {
      if (!v.loan) return { empty: true, emptySub: "Enter the loan amount, the interest rate and how many years you will take to repay it." };
      var n = R((v.years || 0) * 12);
      if (n < 1) return { empty: true, emptySub: "Enter the repayment period in years: at least one month." };
      if (n > 480) return { empty: true, emptySub: "That repayment period is over 40 years. Check the number of years." };
      if (v.rate < 0 || v.rate > 40) return { empty: true, emptySub: "Enter the yearly interest rate as a percentage, such as 10.5." };
      var r = v.rate / 1200, P = v.loan;
      var emi = r ? P * r / (1 - Math.pow(1 + r, -n)) : P / n;
      var start = +v.sfy || 2026, sm = Math.max(0, Math.min(11, +v.smon || 0));

      // Month by month, grouped by tax year (April to March).
      var years = [], bal = P, totInt = 0;
      for (var i = 0; i < n; i++) {
        var k = Math.floor((sm + i) / 12), y = years[k];
        if (!y) y = years[k] = { fy: start + k, emis: 0, int: 0, prin: 0, close: 0 };
        var it = bal * r, pr = i === n - 1 ? bal : emi - it;
        bal -= pr; y.emis++; y.int += it; y.prin += pr; y.close = Math.max(0, bal); totInt += it;
      }
      years = years.filter(Boolean);
      var base = v.inc > 0 ? TB.tax.compute({ regime: "old", other: v.inc, std: 0, age: v.age }).total : 0;
      var ded = 0, saved = 0, yrs = 0, rows = [], csv = [["Tax year", "EMIs", "Interest", "Principal", "Balance at 31 March", "Deductible interest", "Tax saved"]];
      years.forEach(function (y, idx) {
        var d = idx < 8 ? y.int : 0, s = 0;
        if (d && v.inc > 0) s = base - TB.tax.compute({ regime: "old", other: v.inc, std: 0, age: v.age, dedOld: d }).total;
        ded += d; saved += s; if (d) yrs++;
        var label = y.fy + "-" + String(y.fy + 1).slice(2);
        rows.push({ cls: idx < 8 ? "" : "mu", cells: [label, y.emis + (y.emis === 1 ? " EMI" : " EMIs"), R(y.int), R(y.prin), R(y.close), R(d), v.inc > 0 ? s : "–"] });
        csv.push([label, y.emis, R(y.int), R(y.prin), R(y.close), R(d), s]);
      });
      var lost = totInt - ded;

      if (!totInt) return {
        empty: false, verdict: "No interest, so nothing to deduct", sub: "At a 0% rate the EMI is " + M(R(emi)) + " and all of it is principal. Section 80E covers interest only.",
        rows: [["EMI", R(emi)]], n: { emi: R(emi), totInt: 0, ded: 0, saved: 0, yrs: 0 }
      };

      var hint = "";
      if (lost > 1) hint = "<b>Part of the interest is outside the eight years.</b> " + M(R(lost)) + " of interest falls after the eighth tax year of repayment and earns no deduction.";
      else if (n > 96) hint = "";
      if (!v.inc) hint += (hint ? " " : "") + "Enter your income to see the tax saved each year.";
      var first = years[0].fy + "-" + String(years[0].fy + 1).slice(2), last = years[Math.min(7, years.length - 1)];
      var lastL = last.fy + "-" + String(last.fy + 1).slice(2);

      return {
        verdict: v.inc > 0 ? "You save about <em>" + M(saved) + "</em> in tax over " + yrs + " " + (yrs === 1 ? "year" : "years") : "You can deduct <em>" + M(R(ded)) + "</em> of interest",
        sub: "EMI " + M(R(emi)) + " a month. Interest over the whole loan is " + M(R(totInt)) + "; " + M(R(ded)) + " of it is deductible, from " + first + " to " + lastL + ", in the old regime only.",
        cmp: [{ label: "Monthly EMI", value: R(emi) }, { label: "Total interest", value: R(totInt) }, { label: "Deductible", value: R(ded), win: true }],
        table: { head: ["Tax year", "EMIs paid", "Interest", "Principal", "Balance at 31 March", "Deductible interest", "Tax saved"], rows: rows,
          foot: ["Total", n + (n === 1 ? " EMI" : " EMIs"), R(totInt), R(P), "", R(ded), v.inc > 0 ? saved : "–"] },
        hint: hint,
        work: [
          ["Monthly rate", v.rate + "% a year ÷ 12", T.pct(r, 3)],
          ["EMI", "P × r ÷ (1 − (1 + r)^−n) with " + n + " months", R(emi)],
          ["Interest over the loan", M(R(emi * n)) + " paid − " + M(P) + " borrowed", R(totInt)],
          ["Deductible interest", "Interest in the first eight tax years of repayment", R(ded)],
          ["Tax saved", v.inc > 0 ? "Old regime tax on " + M(v.inc) + ", with and without each year’s interest" : "Enter your income", saved]
        ],
        notes: ["Interest is counted month by month from the first EMI; the first tax year may hold only a few EMIs, and the eight years run from that year.",
          "Interest the lender adds to the loan during a study break (moratorium) counts when you pay it through the EMIs, so the loan amount here should be what you owe when repayment starts."],
        n: { emi: R(emi), totInt: R(totInt), ded: R(ded), saved: saved, yrs: yrs, rows: years.length, firstInt: R(years[0].int), lost: R(lost) },
        share: "My education loan interest is deductible for " + yrs + " years and saves about " + M(saved) + " in tax.",
        csv: csv
      };
    }
  });
})();
