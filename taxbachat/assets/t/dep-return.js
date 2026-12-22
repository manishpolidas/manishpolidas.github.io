/* Deposit return after tax: FD, RD and post office deposits. The TDS limits and rates are copied from static/t/dep-int.js
   (interest income and TDS planner); the 80TTB cap is TB.tax.L.ttb and the tax on the interest goes through TB.tax like there.
   Post Office Time Deposit: India Post's scheme rule, as on the tax-saver FD page (static/t/ssav-calc.js, pay "po"): interest
   worked out quarterly and paid out once a year, amount × ((1 + rate ÷ 4)^4 − 1) a year, not added to the deposit. The
   "reinvested" view (tdre = "re") is an illustration of putting each year's interest back at the same rate. */
(function () {
  var T = TB.T, M = T.money, L = TB.tax.L;
  var NAME = { fdc: "Bank FD, cumulative", fdp: "Bank FD, interest paid out", rd: "Recurring deposit", mis: "Post Office Monthly Income Scheme", td: "Post Office Time Deposit" };
  var NPY = { q: 4, m: 12, y: 1 };
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  // From dep-int.js: TDS rounded to the paisa, then to the rupee.
  function tdsOf(base, rate) { return Math.round(Math.round(base * rate * 100) / 100); }

  // Value after t years of a lump sum compounded n times a year.
  function grow(P, r, n, t) { return P * Math.pow(1 + r / n, n * t); }
  // RD: instalment R at the start of each month, compounded quarterly; value after m months.
  function rdValue(R, r, m) {
    var s = 0, i = r / 4;
    for (var j = 1; j <= m; j++) s += R * Math.pow(1 + i, (m - j + 1) / 3);
    return s;
  }
  // Monthly IRR of flows -R at months 0..N-1 and +F at N, by bisection; returned as a yearly rate.
  function rdYield(R, N, F) {
    var lo = -0.5, hi = 1, f = function (x) {
      var s = 0; for (var j = 0; j < N; j++) s -= R * Math.pow(1 + x, N - j); return s + F;
    };
    for (var k = 0; k < 80; k++) { var mid = (lo + hi) / 2; if (f(mid) > 0) hi = mid; else lo = mid; }
    return Math.pow(1 + (lo + hi) / 2, 12) - 1;
  }

  TB.tool({
    calc: function (v) {
      var sch = NAME[v.sch] ? v.sch : "fdc", amt = v.amt || 0, r = (v.rate || 0) / 100;
      var months = Math.round((v.yrs || 0) * 12 + (v.mon || 0)), t = months / 12;
      if (amt <= 0) return { empty: true, emptySub: "Enter the amount you deposit, or the monthly instalment for an RD." };
      if (!(v._given && v._given.rate)) return { empty: true, emptySub: "Enter the interest rate from your bank or the post office." };
      if (months <= 0) return { empty: true, emptySub: "Enter a tenure of at least one month." };
      if (months > 360) return { empty: true, emptySub: "Enter a tenure of 30 years or less." };

      var senior = v.sen === "y" || v.sen === "y80", old = v.regime === "old", noPan = v.pan === "n";
      var td = sch === "td", tdRe = td && v.tdre === "re", tdPaid = td && !tdRe, cum = sch === "fdc" || tdRe;
      var n = td ? 4 : NPY[v.cmp] || 4;   // the Time Deposit is compounded quarterly by its rules
      var yf = Math.pow(1 + r / 4, 4), tdYear = function (mm) { return amt * (Math.pow(1 + r / 4, 4 * mm / 12) - 1); };
      var invested = sch === "rd" ? amt * months : amt, maturity, bal;
      if (cum) { bal = function (x) { return grow(amt, r, n, x / 12); }; maturity = bal(months); }
      else if (sch === "rd") { bal = function (x) { return rdValue(amt, r, Math.min(x, months)); }; maturity = bal(months); }
      else if (tdPaid) {   // whole years at amount × (yf − 1); a part year at the quarterly rate for its months
        bal = function (x) { return amt; };
        maturity = amt + (Math.floor(months / 12) * amt * (yf - 1) + tdYear(months % 12));
      }
      else { bal = function (x) { return amt; }; maturity = amt + amt * r * t; }
      maturity = Math.round(maturity);
      var payout = sch === "fdp" || sch === "mis" || tdPaid, monthly = amt * r / 12;
      var interest = maturity - invested;
      if (payout && !tdPaid) interest = Math.round(amt * r * t);

      var yr = TB.year(), inc = v.inc || 0, limit = senior ? 100000 : 50000, rate = noPan ? 0.20 : 0.10;
      var base = { regime: v.regime, age: v.sen === "y80" ? 80 : senior ? 65 : 30, year: yr, other: inc, std: 0 };
      var without = TB.tax.compute(Object.assign({}, base, { dedOld: 0, dedNew: 0 }));
      var cache = {};
      function taxOn(i) {
        i = Math.round(i); if (i <= 0) return 0;
        if (cache[i] != null) return cache[i];
        var ded = old && senior ? Math.min(L.ttb, i) : 0;
        var w = TB.tax.compute(Object.assign({}, base, { other: inc + i, dedOld: ded, dedNew: 0 }));
        return (cache[i] = Math.max(0, w.total - without.total));
      }
      var nY = Math.ceil(months / 12), rows = [], totTds = 0, totTax = 0, csv = [["Year of deposit", "Interest earned", "TDS at one bank", "Tax on the interest", "Value at year end"]];
      for (var k = 1; k <= nY; k++) {
        var m0 = (k - 1) * 12, m1 = Math.min(k * 12, months), iy;
        if (tdPaid) iy = tdYear(m1 - m0); else if (payout) iy = amt * r * (m1 - m0) / 12; else iy = bal(m1) - bal(m0) - (sch === "rd" ? amt * (m1 - m0) : 0);
        iy = Math.round(iy);
        var tds = iy > limit ? tdsOf(iy, rate) : 0, tx = taxOn(iy);
        totTds += tds; totTax += tx;
        var end = payout ? amt : Math.round(bal(m1));
        rows.push({ cls: tds ? "hi" : "", cells: ["Year " + k, iy, tds ? tds : "None", tx, end] });
        csv.push([k, iy, tds, tx, end]);
      }
      var post = maturity - totTax, postInt = interest - totTax, ypre, ypost;
      if (cum) { ypre = Math.pow(1 + r / n, n) - 1; ypost = Math.pow(post / amt, 1 / t) - 1; }
      else if (sch === "rd") { ypre = rdYield(amt, months, maturity); ypost = rdYield(amt, months, post); }
      else { ypre = tdPaid ? yf - 1 : r; ypost = postInt / amt / t; }
      var infl = (v.infl || 0) / 100, hasInfl = !!(v._given && v._given.infl), real = (1 + ypost) / (1 + infl) - 1;
      var yname = payout ? "simple, interest not reinvested" : "a year, compounded";

      var verdict = "After tax you keep <em>" + M(post) + "</em>" + (payout ? " (deposit plus interest)" : " at maturity") + (tdRe ? ", if you reinvest the interest" : "");
      var sub = "Interest " + M(interest) + ", tax on it " + M(totTax) + ". Yield after tax about <b>" + T.pct(ypost, 2) + "</b> against " + T.pct(ypre, 2) + " before tax" +
        (hasInfl ? "; after " + T.pct(infl, 1) + " inflation about <b>" + T.pct(real, 2) + "</b>." : ".");
      var notes = [];
      if ((cum && !tdRe) || sch === "rd") notes.push("The usual practice is that interest on a cumulative deposit is taxed each year as it accrues, not only at maturity. Check this with your bank and in your return.");
      if (sch === "rd") notes.push("The RD sum assumes each instalment is deposited at the start of a month and compounded quarterly. Banks round differently, so the maturity in your passbook may differ a little.");
      if (tdPaid) notes.push("Post Office Time Deposit: interest is worked out quarterly and paid out once a year, as India Post’s rules for the scheme say: " +
        "amount × ((1 + rate ÷ 4)^4 − 1) = " + M(Math.round(amt * (yf - 1))) + " a year. It is not added to the deposit, so the interest does not earn interest. " +
        "To see it as if you put each year’s interest back, choose “Reinvested by you”.");
      if (tdRe) notes.push("Reinvested view, not the scheme’s rule: the post office pays the Time Deposit’s interest out every year. This assumes you put each year’s interest back " +
        "at the same rate, compounded quarterly; paid out, the interest is " + M(Math.round(Math.floor(months / 12) * amt * (yf - 1) + tdYear(months % 12))) + ".");
      if (payout && !tdPaid) notes.push("Payout is simple interest each month: amount × rate ÷ 12 = " + M(Math.round(monthly)) + ". The payout is not reinvested here.");
      if (sch === "mis" || sch === "td") notes.push("Post Office scheme limits and tenures change: check the current limits with India Post.");
      if (totTds > 0) notes.push("TDS shown assumes this is your only deposit at that bank and a rate of " + (noPan ? "20% (no PAN)" : "10%") + " above " + M(limit) + " a year. If your tax for the year will be nil, see the " + a("form-15g-15h-checker", "Form 121 checker") + ".");
      if (!old && senior) notes.push("The new regime has no 80TTB deduction, so all the interest is taxed.");
      notes.push("Interest is taxed whether or not TDS is cut. See also the " + a("deposit-interest-tax-calculator", "interest income and TDS planner") + ", the " + a("fd-vs-debt-fund-calculator", "FD or debt fund calculator") + " and the " + a("inflation-calculator", "inflation calculator") + ".");

      var rowsOut = [["Amount put in", invested], ["Maturity value", maturity], ["Total interest", interest], ["TDS over the tenure (one bank)", totTds],
        ["Tax on the interest, with cess", totTax], ["After-tax maturity", post], ["Yield before tax", T.pct(ypre, 2)], ["Yield after tax", T.pct(ypost, 2)]];
      if (hasInfl) rowsOut.push(["Yield after tax and inflation", T.pct(real, 2)]);
      if (payout && !tdPaid) rowsOut.splice(1, 0, ["Monthly payout", Math.round(monthly)]);
      if (tdPaid) rowsOut.splice(1, 0, ["Interest paid out a year", Math.round(amt * (yf - 1))]);

      return {
        verdict: verdict, sub: sub, rows: rowsOut,
        table: { head: ["Year", "Interest earned", "TDS at one bank", "Tax on the interest", payout ? "Deposit" : "Value at year end"], rows: rows, cls: "dr-t" },
        work: [["Scheme", NAME[sch] + (tdPaid ? ", worked out quarterly, paid out yearly" : tdRe ? ", interest reinvested by you (illustration)" : "") + (cum && !td ? ", compounded " + (v.cmp === "m" ? "monthly" : v.cmp === "y" ? "yearly" : "quarterly") : ""), ""],
          ["Maturity", tdPaid ? "amount + amount × ((1 + rate ÷ 4)^4 − 1) × years" : cum ? "amount × (1 + rate ÷ n)^(n × years)" : sch === "rd" ? "instalments compounded quarterly" : "amount + amount × rate × years", maturity],
          ["Interest", "Maturity less the money put in", interest],
          ["Tax on the interest", "Tax with the interest less tax without it, each year, " + yr, totTax],
          ["TDS", (noPan ? "20% (no PAN)" : "10%") + " on a year's interest above " + M(limit), totTds],
          ["After-tax maturity", "Maturity less tax on the interest", post],
          ["Yield after tax", yname, T.pct(ypost, 2)]],
        notes: notes,
        hint: "Information, not advice. Rates are the ones you enter. Check each figure against your bank's certificate and your AIS.",
        n: { maturity: maturity, interest: interest, monthly: Math.round(monthly), yearly: tdPaid ? Math.round(amt * (yf - 1)) : 0, tds: totTds, tds1: rows[0].cells[2] === "None" ? 0 : rows[0].cells[2],
             tax: totTax, post: post, ypre: ypre, ypost: ypost, real: real, years: nY, invested: invested },
        text: NAME[sch] + ": maturity " + M(maturity) + ", interest " + M(interest) + ", tax on it " + M(totTax) + ", after tax " + M(post) + ", yield after tax " + T.pct(ypost, 2) + ".",
        csv: [["Scheme", NAME[sch]], ["Amount", amt], ["Rate %", v.rate], ["Months", months], []].concat(csv).concat([[], ["Maturity", maturity], ["Interest", interest], ["Tax on interest", totTax], ["After-tax maturity", post]])
      };
    }
  });
})();
