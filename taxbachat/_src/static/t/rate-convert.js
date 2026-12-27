/* Monthly interest rate converter: "2 rupees a month on every 100", a daily rate or a flat rate, as a rate for a year, and
   what is owed on a loan. The flat-rate sum is the one on the flat vs reducing rate calculator (TB.vehb.solveRate in
   veh-b-lib.js). Pure: no storage, no requests. */
(function () {
  var T = TB.T, V = TB.vehb, M = T.money, R = Math.round;
  var c2 = V.c2, pc = function (x) { return x > 10000 ? "over 10,000%" : c2(x).toLocaleString("en-IN") + "%"; };
  var ask = function (s) { return { empty: true, emptySub: s }; };

  TB.tool({
    calc: function (v) {
      var how = v.how, flat = how === "fy" || how === "fm", x = v.rate;
      if (!v._given.rate || !(x >= 0)) return ask("Enter the rate you were told, such as 2 for “2 rupees a month on every ₹100”.");
      var most = { pm: 50, pd: 5, fy: 200, fm: 15 }[how];
      if (x > most) return ask("Enter a rate of " + most + " or less here. Check whether it was quoted by the day, the month or the year.");
      var P = v.amt > 0 ? v.amt : 0, t = v.per > 0 ? v.per : 0;
      var years = v.unit === "y" ? t : v.unit === "d" ? t / 365 : t / 12;
      if (years > 40) return ask("Enter a period of 40 years or less.");
      var r;

      if (flat) {
        var n = v.unit === "d" ? 0 : R(years * 12);
        if (!t || v.unit === "d" || Math.abs(years * 12 - n) > 1e-6 || n < 1) return ask("Enter how long you repay for, in whole months or years. A flat rate can’t be converted without it.");
        var fy = how === "fm" ? x * 12 : x, base = P || 100000, int = (base * fy * n) / 1200, emi = (base + int) / n;
        var red = V.solveRate(base, emi, n);
        r = { verdict: "That is really about <em>" + pc(red) + "</em> a year",
          sub: "A flat rate charges interest on the full loan every month, even after you have paid part of it back. " +
            (P ? "On " + M(P) + " you repay " + M(base + int) + " in " + n + (n === 1 ? " instalment" : " instalments") + " of " + M(emi) + "." : "Enter the loan amount to see the instalment."),
          rows: [["Flat rate a year", pc(fy)], ["Real yearly rate, on what you still owe", pc(red)]],
          work: [["Flat rate for a year", how === "fm" ? x + "% a month × 12" : "As quoted", pc(fy)],
            ["Interest", M(base) + " × " + c2(fy) + "% × " + n + " ÷ 12", int],
            ["Each instalment", "(" + M(base) + " + " + M(int) + ") ÷ " + n, emi],
            ["Real yearly rate", "The rate, charged only on what is still owed, at which these instalments clear the loan (found by trial)", pc(red)]],
          notes: ["Equal monthly instalments, the first one a month after you borrow. Fees are not counted: they push the real rate up."],
          n: { year: c2(fy), real: c2(red), interest: P ? R(int) : null, due: P ? R(base + int) : null, emi: P ? R(emi) : null } };
        if (P) r.rows.push(["Interest", int], ["You repay in all", base + int], ["Each month", emi]);
        else r.work[1][1] += " (an example of " + M(base) + ")";
        return r;
      }

      var day = how === "pd", k = day ? 365 : 12, word = day ? "day" : "month", yr = x * k;
      var eff = (Math.pow(1 + x / 100, k) - 1) * 100, periods = years * k, comp = v.kind === "comp";
      r = { verdict: "That is <em>" + pc(yr) + "</em> a year",
        sub: "₹" + x + " on every ₹100 each " + word + ", for " + k + (day ? " days" : " months") + ". If unpaid interest is added to the loan every " + word + ", it works out to " + pc(eff) + " a year.",
        rows: [["Yearly rate, simple interest", pc(yr)], ["Yearly rate if interest is added to the loan", pc(eff)]],
        work: [["Rate for a year", x + "% × " + k, pc(yr)], ["With interest on interest", "(1 + " + x + " ÷ 100)<sup>" + k + "</sup> − 1", pc(eff)]],
        notes: [day ? "A year is taken as 365 days." : "A month is one-twelfth of a year.", "Fees are not counted: they push the real rate up."],
        n: { year: c2(yr), eff: c2(eff), simple: null, compound: null, due: null } };
      if (P) r.rows.push(["Interest each " + word, (P * x) / 100]);
      if (P && t) {
        var si = (P * x * periods) / 100, ci = P * (Math.pow(1 + x / 100, periods) - 1);
        if (!(P + ci < 1e14)) return ask("Enter a shorter period: with interest on interest this grows too large to show.");
        var due = P + (comp ? ci : si), len = t + " " + { d: "day", m: "month", y: "year" }[v.unit] + (t === 1 ? "" : "s");
        r.sub = "On " + M(P) + " for " + len + " you would owe " + M(due) + ": " + M(comp ? ci : si) + " of it is interest" +
          (comp ? ", with unpaid interest added to the loan every " + word + "." : ".");
        r.cmp = [{ label: "Simple interest: you owe", value: P + si, win: !comp, rows: [["Interest", si]] },
          { label: "Interest on interest: you owe", value: P + ci, win: comp, rows: [["Interest", ci]] }];
        r.work.push(["Simple interest", M(P) + " × " + x + "% × " + c2(periods) + " " + word + "s", si],
          ["Interest on interest", M(P) + " × ((1 + " + x + " ÷ 100)<sup>" + c2(periods) + "</sup> − 1)", ci],
          ["You owe at the end", M(P) + " + " + M(comp ? ci : si), due]);
        r.notes.push("Nothing is paid back until the end of the period.");
        r.n.simple = R(si); r.n.compound = R(ci); r.n.due = R(due);
      } else r.hint = P ? "Add how long the loan runs to see the total you would owe." : "Add the amount and how long the loan runs to see the total you would owe.";
      return r;
    }
  });
})();
