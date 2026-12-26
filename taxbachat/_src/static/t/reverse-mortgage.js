/* Reverse mortgage calculator. Income-tax Act, 2025 (Gazette text):
   section 70(1)(zh) (page 113): section 67 does not apply to a transfer "of a capital asset in a transaction of reverse
   mortgage under a scheme notified by the Central Government".
   section 11, Schedule III, Table Sl. No. 35 (page 512): "Any amount received as a loan, either in lump sum or in
   instalment, in a transaction of reverse mortgage referred to in section 70(1)(zh)", eligible person "Any individual",
   conditions "Nil". Neither is amended by the Finance Act, 2026.
   The lender's terms (share of the value lent, interest rate, years, payout options) are not in the Act or Rules: they
   are the user's inputs, with no defaults. The sizing is this page's model: the loan with interest, added monthly at
   rate / 12, reaches value x share at the end of the payment years; payments at the start of each month, quarter or
   year. Tax on other income from TB.tax.compute. */
(function () {
  var T = TB.T, M = T.money;
  var STEP = { m: 1, q: 3, y: 12, l: 0 };
  var EACH = { m: "a month", q: "a quarter", y: "a year", l: "once, at the start" };
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  var R = function (n) { return Math.round(n); };
  var yrsTxt = function (n) { return (Math.round(n * 100) / 100) + (n === 1 ? " year" : " years"); };

  // Payment months 0 .. N-1 for the mode (lump sum: month 0 only).
  function payMonths(mode, N) {
    var s = STEP[mode], out = [];
    if (!s) return [0];
    for (var t = 0; t < N; t += s) out.push(t);
    return out;
  }

  TB.tool({
    calc: function (v) {
      var val = v.val, ltv = v.ltv, rate = v.rate, yrs = v.yrs, mode = STEP.hasOwnProperty(v.mode) ? v.mode : "m";
      if (!val || !v._given.ltv || !v._given.rate || !yrs) {
        return { empty: true, emptySub: "Enter your home’s value and, from your lender’s offer, the share it lends, the interest rate and the years the payments run. This page has no figures of its own for these." };
      }
      if (val < 0 || ltv <= 0 || ltv > 100) return { empty: true, emptySub: "The share the lender lends must be more than 0% and at most 100% of the value." };
      if (rate < 0 || rate > 50) return { empty: true, emptySub: "Enter the yearly interest rate as a percentage between 0 and 50." };
      var N = Math.round(yrs * 12);
      if (N < 1 || yrs > 50) return { empty: true, emptySub: "Enter the years the payments run: at least one month and at most 50 years." };
      var stay = Math.max(0, Math.min(50, v.stay || 0)), S = Math.round(stay * 12);
      var g = (v.grow || 0) / 100, m = rate / 1200;
      var cap = val * ltv / 100;

      var pm = payMonths(mode, N), f = 0;
      pm.forEach(function (t) { f += Math.pow(1 + m, N - t); });
      var pay = cap / f, count = pm.length, paid = pay * count;
      var payR = R(pay);

      // Year-by-year balance, month by month: the payment at the start of the month, interest at its end.
      var rows = [], csv = [["Year", "Received in the year", "Received to date", "Loan balance", "Home value", "Equity left"]];
      var bal = 0, got = 0, gotYr = 0, under = null, isPay = {};
      pm.forEach(function (t) { isPay[t] = true; });
      var TOT = N + S, years = Math.ceil(TOT / 12);
      for (var t = 0; t < TOT; t++) {
        if (t < N && isPay[t]) { bal += pay; got += pay; gotYr += pay; }
        bal *= 1 + m;
        if ((t + 1) % 12 === 0 || t + 1 === TOT) {
          var yy = (t + 1) / 12, home = val * Math.pow(1 + g, yy), eq = home - bal;
          var lab = (t + 1) % 12 === 0 ? String(yy) : yrsTxt(R(yy * 100) / 100);
          var row = [lab, R(gotYr), R(got), R(bal), R(home), R(eq)];
          var cls = t + 1 === N ? "hi" : (eq < -0.5 ? "mu" : "");
          rows.push(cls ? { cls: cls, cells: row } : row);
          csv.push([lab, M(R(gotYr)), M(R(got)), M(R(bal)), M(R(home)), M(R(eq))]);
          if (eq < -0.5 && under === null) under = lab;
          gotYr = 0;
        }
      }
      var homeEnd = val * Math.pow(1 + g, N / 12), eqEnd = homeEnd - cap;
      var balLast = cap * Math.pow(1 + m, S), homeLast = val * Math.pow(1 + g, TOT / 12), eqLast = homeLast - balLast;

      var out = { n: { cap: R(cap), pay: payR, count: count, paid: R(paid), interest: R(cap - paid), homeEnd: R(homeEnd),
        eqEnd: R(eqEnd), balLast: R(balLast), eqLast: R(eqLast), monthly: R(paid / N) } };
      var when = mode === "l" ? "" : " for " + yrsTxt(yrs);
      out.verdict = mode === "l"
        ? "You receive <em>" + M(payR) + "</em> at the start, not taxed as income"
        : "You receive <em>" + M(payR) + " " + EACH[mode] + "</em>" + when + ", not taxed as income";
      out.sub = "The loan, with interest, reaches " + M(R(cap)) + " (" + ltv + "% of " + M(R(val)) + ") when the payments stop. "
        + (eqEnd >= 0 ? "About " + M(R(eqEnd)) + " of the home’s value is left then." : "That is more than the home is worth then on your figures.");
      out.rows = [
        ["Most you can owe: " + ltv + "% of today’s value", R(cap)],
        [mode === "l" ? "One payment at the start" : "Payment " + EACH[mode], payR],
        mode === "l" ? null : ["Number of payments", String(count)],
        mode === "m" || mode === "l" ? null : ["The same spread over each month", R(paid / N)],
        ["Total you receive", R(paid)],
        ["Interest added by the time the payments stop", R(cap - paid)],
        ["Loan balance when the payments stop", R(cap)],
        ["Home value then" + (g ? ", rising " + v.grow + "% a year" : ", with no rise"), R(homeEnd)],
        ["Equity left then", R(eqEnd)],
        S ? ["Loan balance " + yrsTxt(stay) + " later", R(balLast)] : null,
        S ? ["Equity left " + yrsTxt(stay) + " later", R(eqLast)] : null
      ];
      out.table = { head: ["Year", "Received in the year", "Received to date", "Loan balance", "Home value", "Equity left"], rows: rows };
      out.work = [
        ["Most you can owe", M(R(val)) + " × " + ltv + "%", R(cap)],
        ["Interest a month", rate + "% ÷ 12 = " + (Math.round(m * 1e6) / 1e4) + "%", String(Math.round(m * 1e6) / 1e4) + "%"],
        ["Growth factor", (mode === "l" ? "One payment growing " + N + " months" : count + " payments, each growing with interest until month " + N) + ": " + (Math.round(f * 1000) / 1000), String(Math.round(f * 1000) / 1000)],
        ["Payment", M(R(cap)) + " ÷ " + (Math.round(f * 1000) / 1000), payR],
        ["Total you receive", (mode === "l" ? "One payment" : count + " × " + M(payR)), R(paid)],
        ["Home value when the payments stop", M(R(val)) + (g ? " × " + (1 + g) + " ^ " + (Math.round(N / 12 * 100) / 100) : ", no rise"), R(homeEnd)],
        ["Equity left", "Home value less the loan balance", R(eqEnd)]
      ];
      var notes = [
        "The share, rate and years are your lender’s terms as you entered them; none of them is an official figure. Lenders also set who can borrow and may size the payments another way, re-value the home or change the rate: check the offer.",
        "The payouts are a loan, not income: Schedule III, Table Sl. No. 35 of the Income-tax Act, 2025 (section 11) keeps “any amount received as a loan, either in lump sum or in instalment, in a transaction of reverse mortgage” out of an individual’s total income. Mortgaging the house is not a transfer for capital gains (section 70(1)(zh)). Both need the loan to be under the scheme notified by the Central Government, which this page did not read: ask your lender whether its product is under it.",
        "When the house is finally sold to repay the loan, that sale is not exempted by these rules, so a capital gain can arise: see the " + a("property-capital-gains-calculator", "property capital gains calculator") + "."
      ];
      if (S) notes.push("After the payments stop this page keeps adding interest at the same rate and makes no more payments. Your lender’s terms for that period may differ.");
      if (under !== null) {
        out.hint = "On your figures the loan is more than the home is worth from year " + under + ". What happens then (whether the lender can recover more than the sale price) depends on your loan agreement.";
      }
      if (mode !== "m") notes.push("Payments " + (mode === "l" ? "in one sum" : EACH[mode].replace("a ", "every ")) + " are taken to be made at the start of the period, with interest still added monthly.");

      // Tax on other income (optional): the payouts add nothing to it.
      if (v.pen > 0 || v.oth > 0) {
        var regime = v.regime === "old" ? "old" : "new";
        var tx = TB.tax.compute({ regime: regime, age: v.age || 0, salary: v.pen || 0, other: v.oth || 0 });
        out.n.tax = tx.total;
        out.n.ti = tx.ti;
        out.rows.push(["Taxable income from your pension and other income (" + regime + " regime)", tx.ti]);
        out.rows.push(["Tax on it, with cess (the payouts add nothing)", tx.total]);
        notes.push("Your tax is worked out on your pension and other income only" + (regime === "old" ? ", with the old regime’s higher basic exemption at 60 and 80 if you entered your age, but no deductions" : "") + ". For deductions, deposit interest and TDS, use the " + a("senior-citizen-tax-calculator", "senior citizen tax calculator") + ".");
      }
      out.notes = notes;
      out.next = "<p class=\"nx\"><b>Next:</b> " + a("senior-citizen-tax-calculator", "your tax on pension and interest") + " · " + a("home-sale-net-proceeds-calculator", "selling the house instead") + " · " + a("retirement-corpus-calculator", "your retirement needs") + "</p>";
      out.csv = csv;
      out.text = T.strip(out.verdict) + ". " + out.sub;
      out.share = "Reverse mortgage: " + M(payR) + " " + EACH[mode] + (mode === "l" ? "" : " for " + yrsTxt(yrs)) + ", not taxed as income.";
      return out;
    }
  });
})();
