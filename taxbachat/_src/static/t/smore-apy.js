/* Atal Pension Yojana calculator: the contribution from PFRDA's chart for the age you join and the pension you pick,
   the years paid until 60, the total paid, the corpus returned to the nominee, who can't join, and the 80CCD deduction. */
(function () {
  var T = TB.T, D = T.data() || {};
  var CHART = D.chart || [], CORPUS = D.corpus || [170000, 340000, 510000, 680000, 850000], PENS = D.pensions || [1000, 2000, 3000, 4000, 5000];
  var PER = { m: 12, q: 4, h: 2 }, STEP = { m: 1, q: 3, h: 6 };
  var NAME = { m: "monthly", q: "every three months", h: "every six months" };
  var tax = function (v, c) { return TB.tax.compute({ regime: "old", age: v.age || 30, salary: v.salary, dedOld: c }).total; };

  TB.tool({
    calc: function (v) {
      var age = Math.round(v.join || 0), pen = +v.pension || 0, fq = PER[v.freq] ? v.freq : "m";
      if (!age) return { empty: true, emptySub: "Enter the age you will be on when you join, from 18 to 40." };
      if (age < 18 || age > 40) return { empty: true, emptySub: age < 18 ? "You must be at least 18 to join the Atal Pension Yojana." : "You can join only up to age 40, so that you pay for at least 20 years until 60." };
      if (v.taxpayer && !v.member) return { empty: true, emptySub: "Anyone who is, or has ever been, an income-tax payer cannot join the Atal Pension Yojana from 1 October 2022. If you joined before that date, tick “I already have an account”." };
      var k = PENS.indexOf(pen);
      if (k < 0) return { empty: true, emptySub: "Choose a monthly pension of ₹1,000, ₹2,000, ₹3,000, ₹4,000 or ₹5,000." };
      var row = CHART.filter(function (r) { return r[0] === age; })[0];
      if (!row) return { empty: true, emptySub: "No chart row for that age." };
      var years = 60 - age, mon = row[2 + k], perPay = mon * STEP[fq], n = PER[fq];
      var yearly = perPay * n, total = yearly * years, corpus = CORPUS[k];
      var old = v.regime === "old", c0 = Math.max(0, v.c80 || 0), room = Math.max(0, (D.c80 || 150000) - c0);
      var ded = Math.min(yearly, room), perYear = 0;
      if (old && v.salary) perYear = tax(v, c0) - tax(v, c0 + ded);
      var saveTot = Math.round(perYear * years);
      var out = pen * 12;
      var be = total / out; // years of pension to get back what you paid

      var rows = [], csv = [["Your age", "Year", "Paid in the year", "Total paid", "Tax saved (old regime)"]];
      for (var y = 1; y <= years; y++) {
        var a = age + y - 1;
        rows.push({ cls: y === years ? "hi" : "", cells: [a + " to " + (a + 1), "Year " + y, yearly, yearly * y, perYear ? Math.round(perYear) : 0] });
        csv.push([a, y, yearly, yearly * y, Math.round(perYear)]);
      }
      var approx = fq !== "m";
      var work = [
        ["Pension you pick", "Guaranteed for life from age 60", pen],
        ["Monthly contribution", "PFRDA’s chart: joining at " + age + ", pension of " + T.money(pen) + " a month", mon],
        approx ? ["Each payment, " + NAME[fq], T.money(mon) + " × " + STEP[fq] + " months (indicative: your bank debits the figure from PFRDA’s chart for this frequency)", perPay] : null,
        ["Paid in a year", T.money(perPay) + " × " + n, yearly],
        ["Years you pay", "From " + age + " to 60", years + " years"],
        ["Total you pay", T.money(yearly) + " × " + years, total],
        ["Returned to your nominee", "Fixed in the scheme for this pension, after you and your spouse have both died", corpus]
      ].filter(Boolean);
      if (old && v.salary) work.push(["Tax saved a year", "Your tax without and with " + T.money(ded) + " deducted (old regime)", Math.round(perYear)]);

      var hint = "";
      if (!old) hint = "<b>No deduction in the new regime.</b> Your own APY contribution under section 80CCD(1) is deducted only in the old regime.";
      else if (!v.salary) hint = "<b>Add your salary</b> under “Your tax” to see what the 80CCD deduction saves in the old regime.";
      if (v.taxpayer && v.member) hint += (hint ? " " : "") + "<b>You can keep your account</b> if you joined before 1 October 2022. No new income-tax payer can open one.";
      if (approx) hint += (hint ? " " : "") + "<b>Check the amount with your bank.</b> PFRDA’s chart is for monthly payments; the " + NAME[fq] + " figure here is " + STEP[fq] + " times the monthly one, and the bank’s own figure for this frequency can differ by a few rupees.";

      return {
        verdict: "You pay <em>" + T.money(perPay) + "</em> " + NAME[fq] + " for a pension of <em>" + T.money(pen) + "</em> a month",
        sub: "From age 60 you get " + T.money(pen) + " a month for life, and your spouse gets the same after you. You pay for " + years + " years, " + T.money(total) + " in all, and your nominee gets " + T.money(corpus) + " after you both die.",
        rows: [["Monthly pension from 60", pen], ["Each payment, " + NAME[fq], perPay], ["Paid in a year", yearly], ["Years you pay", years + " years"], ["Total you pay", total],
          ["Pension in a year", out], ["Years of pension to get back what you paid", (Math.round(be * 10) / 10) + " years"], ["Returned to your nominee", corpus],
          old && v.salary ? ["Tax saved a year (old regime)", Math.round(perYear)] : null],
        table: { head: ["Your age", "Year", "Paid in the year", "Total paid", "Tax saved"], rows: rows },
        hint: hint,
        notes: ["The pension is fixed by the government’s guarantee at the amount you pick; the contribution depends on your joining age. Paying late adds a charge, and an account left unpaid is eventually closed: see the rules below.",
          "The chart is PFRDA’s “Indicative monthly contribution” chart. Contribution can change for new joiners; for you it stays as it was on the day you joined."],
        work: work,
        n: { monthly: mon, payment: perPay, yearly: yearly, years: years, total: total, corpus: corpus, yearlyPension: out, saveYear: Math.round(perYear), saveTotal: saveTot, breakEven: Math.round(be * 10) / 10 },
        share: "Atal Pension Yojana: joining at " + age + " for " + T.money(pen) + " a month costs " + T.money(mon) + " a month for " + years + " years.",
        csv: csv
      };
    }
  });
})();
