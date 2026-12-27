/* Superannuation payout checker (tools/superannuation_payout.py). Income-tax Act, 2025, Schedule II Sl. No. 8 (Gazette
   page 501): a payment from an approved superannuation fund is exempt (a) on death, (b) in lieu of or commuting the
   annuity on retirement at or after the specified age or on incapacity, (c) refund on death, (d) refund on leaving
   otherwise, up to contributions made before the Act began (1 April 2026) with interest, (e) transfer to NPS.
   Otherwise the employer's contributions and interest are profits in lieu of salary (section 18(1)(c)(ii), page 40)
   and the trustees deduct tax at the average rate of the previous three years (Schedule XI Part B para 7(1), page 553;
   section 392(6)(b)). Tax by TB.tax.compute, with and without the taxable part. */
(function () {
  var T = TB.T, M = T.money, SLUG = "superannuation-payout-checker";
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  var EV = {
    retire: ["Lump sum in place of the annuity on retirement", "(b)"],
    incap: ["Lump sum in place of the annuity on incapacity", "(b)"],
    death: ["Payment on the member's death", "(a) and (c)"],
    nps: ["Transfer to your NPS account", "(e)"],
    leave: ["Refund on leaving before retirement", "(d)"],
    other: ["Other payment during service", ""]
  };
  var YRS = ["2025-26", "2024-25", "2023-24"];
  function pct(x) { return (Math.round(x * 10000) / 100).toFixed(2) + "%"; }

  function calc(v) {
    var ev = EV[v.ev] ? v.ev : "retire", emp = +v.emp > 0 ? +v.emp : 0, own = +v.own > 0 ? +v.own : 0;
    if (!emp && !own) return { empty: true, emptySub: "Enter the employer's contributions and interest in the payment.", n: { exempt: 0, taxable: 0, tds: 0, tax: 0 } };
    var total = emp + own, free = ev !== "leave" && ev !== "other", exempt, taxable, preEx = 0;
    if (free) { exempt = total; taxable = 0; }
    else {
      // Sl. No. 8(d), read as written: the refund is tax-free up to the pre-Act contributions and interest.
      if (ev === "leave") preEx = Math.min(emp, +v.pre > 0 ? +v.pre : 0);
      taxable = emp - preEx;          // own contributions and interest: not profits in lieu of salary
      exempt = total - taxable;
    }
    var empTaxed = free ? 0 : emp;    // if the pre-Act part is not tax-free after all

    // Trustees' rate: Schedule XI Part B para 7(1), years typed (fewer if a member for less than three years).
    var ti = 0, tt = 0, used = [];
    for (var k = 1; k <= 3; k++) {
      var yi = +v["yi" + k] > 0 ? +v["yi" + k] : 0, yt = +v["yt" + k] > 0 ? +v["yt" + k] : 0;
      if (yi) { ti += yi; tt += yt; used.push(YRS[k - 1]); }
    }
    var rate = ti ? tt / ti : 0, tds = Math.round(taxable * rate);

    var yr = TB.year(), rg = v.rg === "old" ? "old" : "new", age = +v.age > 0 ? +v.age : 45, inc = +v.inc > 0 ? +v.inc : 0;
    var base = { regime: rg, year: yr, age: age, std: 0 };
    var t0 = TB.tax.compute(Object.assign({}, base, { other: inc })).total;
    var tax = TB.tax.compute(Object.assign({}, base, { other: inc + taxable })).total - t0;
    var taxAll = TB.tax.compute(Object.assign({}, base, { other: inc + empTaxed })).total - t0;
    var bal = tax - tds;

    var work = [["Event", EV[ev][0], ""], ["Employer's contributions and interest", "", emp], ["Your own contributions and interest", "Not profits in lieu of salary, section 18(1)(c)(ii)", own]];
    if (free) work.push(["Tax-free", "Schedule II Sl. No. 8" + EV[ev][1], exempt]);
    else {
      if (ev === "leave") work.push(["Pre-Act part, tax-free", "Sl. No. 8(d), contributions before 1 April 2026 with interest", preEx]);
      work.push(["Taxable", "Profits in lieu of salary, section 18(1)(c)(ii)", taxable],
        ["Trustees' rate", used.length ? "Tax " + M(tt) + " ÷ income " + M(ti) + ", " + used.join(", ") : "No earlier years typed", pct(rate)],
        ["Tax deducted by the trustees", "Schedule XI Part B paragraph 7(1)", tds]);
    }
    work.push(["Tax the payout adds", rg + " regime, with cess, " + yr, tax]);
    if (!free) work.push([bal >= 0 ? "Still to pay" : "Refund due", "Tax it adds less TDS", Math.abs(bal)]);

    var notes = [];
    if (ev === "retire" || ev === "incap") notes.push("The annuity the fund pays you later is pension, taxed as salary each year (section 16(b)). Rule 308 caps the commutation at a third (gratuity received) or a half of the annuity's commuted value.");
    if (ev === "nps") notes.push("The transfer must go to your account under the section 124 pension scheme (NPS). Withdrawals from NPS later follow its own rules.");
    if (ev === "death") notes.push("Tax-free for the family whether paid as benefit or as a refund of contributions.");
    if (ev === "leave") notes.push("Sl. No. 8(d) is read as written: contributions made before 1 April 2026, when the Income-tax Act, 2025 began, and interest on them are tax-free. If that part is taxed after all, the payout adds " + M(taxAll) + " instead of " + M(tax) + ". Not confirmed: ask the trustees.");
    if (!free && !used.length) notes.push("Enter your income and tax for the earlier years to see the trustees' TDS.");
    if (!free && used.length < 3) notes.push("Fewer than three years typed: taken as the years you were a member (paragraph 7(1)(b)).");
    if (!free) notes.push("Moving the balance to NPS instead would be tax-free (Sl. No. 8(e)).");

    var nx = [];
    if (!free) nx.push(["full-and-final-settlement-calculator", "Your full and final settlement"]);
    nx.push(["commuted-pension-calculator", "Commuted pension from your employer: the tax-free part"]);
    if (!free && bal > 0) nx.push(["pay-self-assessment-tax-before-filing", "Pay the balance as self-assessment tax before filing"]);
    return {
      verdict: free ? "<em>Tax-free</em>: " + M(exempt) : taxable ? "Taxable: <em>" + M(taxable) + "</em>" : "<em>Tax-free</em>: " + M(exempt),
      sub: free ? EV[ev][0] + ", Schedule II Sl. No. 8" + EV[ev][1] + ", in both regimes."
        : "Trustees deduct about " + M(tds) + "; the payout adds about " + M(tax) + " to your tax for " + yr + ".",
      rows: [["Payment", total], ["Tax-free", exempt], ["Taxable", taxable], ["TDS by trustees", tds], ["Tax it adds", tax]],
      work: work, notes: notes,
      next: "<div class=\"nx\"><p><b>Next steps</b></p><ul>" + nx.map(function (x) { return "<li>" + a(x[0], x[1]) + "</li>"; }).join("") + "</ul></div>",
      n: { exempt: exempt, taxable: taxable, tds: tds, tax: tax, taxAll: taxAll, rate: Math.round(rate * 1e6) / 1e6, free: free ? 1 : 0 },
      text: "Superannuation payout, " + yr + ": " + EV[ev][0] + "; tax-free " + M(exempt) + ", taxable " + M(taxable) + ", TDS " + M(tds) + ", tax added " + M(tax) + ".",
      csv: [["Item", "Amount"], ["Payment", total], ["Tax-free", exempt], ["Taxable", taxable], ["TDS", tds], ["Tax added", tax]]
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
