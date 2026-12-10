/* FD vs debt fund vs arbitrage fund: what each is worth after tax at your slab, and when each wins.
   An FD's interest is taxed every year at your slab rate; a debt fund's gain (units bought from 1 April 2023)
   is taxed at your slab rate only when you sell; an arbitrage fund is taxed as an equity fund. Tax comes from
   TB.tax, as the extra tax on top of your other taxable income, in tax year 2026-27 slabs for every year. */
(function () {
  var TB = window.TB, T = TB.T, G = TB.goal;
  var money = T.money, big = G.big;

  function ctx(v) {
    return { regime: v.regime === "old" ? "old" : "new", age: v.senior ? 60 : 30, base: G.amt(v, "income") };
  }
  // The extra tax from adding `add` of slab income, or of a capital gain (kind "stcg111a" or "ltcg112a"), to the year's income.
  function extra(c, add, kind) {
    if (!(add > 0)) return 0;
    var o = { regime: c.regime, age: c.age, other: c.base };
    var a = TB.tax.compute(o).total;
    if (kind) o[kind] = add; else o.other = c.base + add;
    return Math.max(0, TB.tax.compute(o).total - a);
  }

  // An FD with interest added every quarter, the tax on each year's interest paid out of the FD.
  function fd(P, r, n, c) {
    var B = P, tax = 0, full = Math.floor(n + 1e-9), part = n - full, q = Math.pow(1 + r / 4, 4) - 1, i, t;
    for (var y = 0; y < full; y++) { i = B * q; t = extra(c, i); B += i - t; tax += t; }
    if (part > 1e-9) { i = B * (Math.pow(1 + r / 4, 4 * part) - 1); t = extra(c, i); B += i - t; tax += t; }
    return { value: B, tax: tax, gross: P * Math.pow(1 + r / 4, 4 * n) };
  }
  // A debt fund: one gain, taxed at the slab rate in the year you sell.
  function debt(P, r, n, c) {
    var gross = P * Math.pow(1 + r, n), gain = gross - P, tax = extra(c, gain);
    return { value: gross - tax, tax: tax, gross: gross };
  }
  // An arbitrage fund: taxed as equity. 12 months or less, 20%; longer, 12.5% above ₹1.25 lakh.
  function arb(P, r, n, c) {
    var gross = P * Math.pow(1 + r, n), gain = gross - P, tax = extra(c, gain, n <= 1 + 1e-9 ? "stcg111a" : "ltcg112a");
    return { value: gross - tax, tax: tax, gross: gross };
  }
  function all(P, a, b, d, n, c) { return { fd: fd(P, a, n, c), debt: debt(P, b, n, c), arb: arb(P, d, n, c) }; }
  function winner(x) {
    var k = "fd";
    if (x.debt.value > x[k].value + 0.5) k = "debt";
    if (x.arb.value > x[k].value + 0.5) k = "arb";
    return k;
  }
  var NAME = { fd: "FD", debt: "Debt fund", arb: "Arbitrage fund" };
  var cagr = function (v0, v1, n) { return v0 > 0 && n > 0 ? Math.pow(v1 / v0, 1 / n) - 1 : 0; };

  function calc(v) {
    var P = G.amt(v, "amt"), n = +v.years || 0;
    if (!P && !n) return { empty: true, emptySub: "Enter the amount you would put away and for how many years." };
    if (!P) return { empty: true, emptySub: "Enter the amount you would invest, such as ₹5,00,000." };
    if (n <= 0) return { empty: true, emptySub: "Enter how many years you would stay invested, such as 3." };
    if (n > 40) return { empty: true, emptySub: "Check the years: this works up to 40 years." };
    var a = G.pct(v, "fdr", 0.07), b = G.pct(v, "dfr", 0.07), d = G.pct(v, "afr", 0.065);
    var c = ctx(v), x = all(P, a, b, d, n, c), w = winner(x);
    var years = G.yrs(n), given = !!(v._given && v._given.income);
    var cmpItem = function (k, label, rate, rows) {
      return { label: label, value: big(x[k].value), win: w === k, rows: rows,
        bar: Math.max(0.05, Math.min(1, (x[k].value - P) / Math.max(1, x[w].value - P))) };
    };
    var cmp = [
      cmpItem("fd", "FD at " + G.p(a), a, [["Before tax", x.fd.gross], ["Tax", x.fd.tax], ["Per year after tax", G.p(cagr(P, x.fd.value, n))]]),
      cmpItem("debt", "Debt fund at " + G.p(b), b, [["Before tax", x.debt.gross], ["Tax", x.debt.tax], ["Per year after tax", G.p(cagr(P, x.debt.value, n))]]),
      cmpItem("arb", "Arbitrage fund at " + G.p(d), d, [["Before tax", x.arb.gross], ["Tax", x.arb.tax], ["Per year after tax", G.p(cagr(P, x.arb.value, n))]])
    ];
    var rest = ["fd", "debt", "arb"].filter(function (k) { return k !== w; });
    var lead = x[w].value - Math.max(x[rest[0]].value, x[rest[1]].value);
    var verdict = lead > 0.5 ? "After tax, the <em>" + (w === "fd" ? "FD" : NAME[w].toLowerCase()) + "</em> leaves you " + big(x[w].value) : "After tax, all three leave you about <em>" + big(x[w].value) + "</em>";
    var sub = (lead > 0.5 ? "That is " + money(lead) + " more than the next best, over " + years + ", " : "Over " + years + ", ") + "at your slab rate" +
      (given ? "" : ". Enter your taxable income to see the effect of your slab") + ". Returns are assumptions, not promises.";

    // When each wins: the same sums for other holding periods.
    var rows = [], seen = {};
    [1, 2, 3, 5, 7, 10].concat([n]).sort(function (p, q) { return p - q; }).forEach(function (m) {
      if (seen[m]) return; seen[m] = 1;
      var y = all(P, a, b, d, m, c), k = winner(y);
      rows.push({ cls: m === n ? "hi" : "", cells: [G.yrs(m), y.fd.value, y.debt.value, y.arb.value, NAME[k]] });
    });
    var table = { head: ["Years", "FD", "Debt fund", "Arbitrage fund", "Wins"], rows: rows };

    var work = [
      ["FD: interest each year", money(P) + " at " + G.p(a) + ", interest added quarterly (" + G.p(Math.pow(1 + a / 4, 4) - 1) + " a year)", x.fd.gross - P],
      ["FD: tax over " + years, "Each year’s interest is added to your income that year, and the tax is paid out of the FD", x.fd.tax],
      ["FD: value after tax", "", x.fd.value],
      ["Debt fund: gain", money(P) + " × (1 + " + G.p(b) + ")^" + (Math.round(n * 100) / 100) + " − " + money(P), x.debt.gross - P],
      ["Debt fund: tax", "The whole gain is added to your income in the year you sell, at your slab rates", x.debt.tax],
      ["Debt fund: value after tax", "", x.debt.value],
      ["Arbitrage fund: gain", money(P) + " × (1 + " + G.p(d) + ")^" + (Math.round(n * 100) / 100) + " − " + money(P), x.arb.gross - P],
      ["Arbitrage fund: tax", n <= 1 ? "12 months or less: 20% on the gain, plus 4% cess" : "More than 12 months: 12.5% on the gain above ₹1.25 lakh, plus 4% cess", x.arb.tax],
      ["Arbitrage fund: value after tax", "", x.arb.value]
    ];
    var regimeName = c.regime === "old" ? "old" : "new";
    var html = '<div class="goal-tax"><h3>Liquidity, risk and TDS</h3><ul class="bullets">' +
      ["<b>FD:</b> the amount is fixed and the bank guarantees the rate. Breaking it early usually costs a penalty (often 0.5% to 1% off the rate). Deposits are insured up to ₹5 lakh a bank. The bank deducts 10% TDS if your interest from it passes ₹50,000 in a year (₹1 lakh for a senior citizen), or 20% without a PAN; if your tax will be nil, a Form 121 declaration (it replaced Forms 15G and 15H) stops it.",
        "<b>Debt fund:</b> the value moves every day. It can fall when interest rates rise or a borrower defaults, and some funds have an exit load for early sales. You can sell on any working day and get the money in a day or two. No TDS is cut for a resident; you add the gain to your return.",
        "<b>Arbitrage fund:</b> it holds shares and offsets them with futures, so it earns close to a short-term interest rate and is taxed like an equity fund. Returns can be thin or even dip in a year, and the 20% rate applies if you sell within 12 months. No TDS for a resident."]
        .map(function (s) { return "<li>" + s + "</li>"; }).join("") + "</ul></div>";
    var hint = n <= 1 ?
      "<b>Holding for 12 months or less?</b> An arbitrage fund’s gain is taxed at 20%, which can cost more than the slab rate if you are in a low slab. From 12 months, the rate is 12.5% above ₹1.25 lakh a year." :
      "<b>The debt fund’s edge is timing.</b> Its tax comes once, when you sell, so all of the money keeps compounding until then. Its weakness is that the whole gain lands in one year and can push you into a higher slab. Selling in a year when your other income is low can help.";
    var notes = [
      "Returns are assumptions, not forecasts: you set them above. Fund returns are after the fund’s own expenses and are not guaranteed, and a fund’s actual return can be below an FD’s.",
      "Tax uses the " + regimeName + " regime slabs for 2026-27 in every year, with the extra tax on top of " + (given ? "your taxable income of " + money(c.base) : "a taxable income of nil") + ", including the 4% cess" + (c.age >= 60 ? " and the senior citizen’s old-regime exemption" : "") + ". It does not count other capital gains or the ₹1.25 lakh exemption used elsewhere.",
      "Debt fund tax is at the slab rate for units bought from 1 April 2023 in a fund with more than 65% in debt and money market instruments. Older units, and funds below that line, follow other rules."
    ];
    return {
      verdict: verdict, sub: sub, cmp: cmp, table: table, html: html, hint: hint, work: work, notes: notes,
      n: { fd: Math.round(x.fd.value), debt: Math.round(x.debt.value), arb: Math.round(x.arb.value),
        fdTax: Math.round(x.fd.tax), debtTax: Math.round(x.debt.tax), arbTax: Math.round(x.arb.tax),
        fdGross: Math.round(x.fd.gross), debtGross: Math.round(x.debt.gross), arbGross: Math.round(x.arb.gross),
        win: w, lead: Math.round(lead) },
      share: "After tax, a " + money(P) + " investment for " + years + " leaves " + big(x.fd.value) + " in an FD, " + big(x.debt.value) + " in a debt fund and " + big(x.arb.value) + " in an arbitrage fund (my assumptions).",
      csv: [["Years", "FD", "Debt fund", "Arbitrage fund", "Wins"]].concat(rows.map(function (r) { return [r.cells[0], Math.round(r.cells[1]), Math.round(r.cells[2]), Math.round(r.cells[3]), r.cells[4]]; }))
    };
  }

  G.reg("fd-vs-debt-fund-calculator", calc, {});
})();
