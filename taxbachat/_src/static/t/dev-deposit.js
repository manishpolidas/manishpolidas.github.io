/* Development deposit deduction: Income-tax Act, 2025, section 48 with Schedule IX (tea, coffee, rubber; old 33AB)
   and section 49 with Schedule X (site restoration). Deduction = lower of the deposit (Schedule X: with interest
   credited) and capIX% / capX% of the business profit before it, if deposited in time and audited; none in the new
   regime (section 202(2)(a)(vii), (viii)) or for a section 200 company (section 205(1)(e), (f)). Deemed profits of the
   year: withdrawal on closure (Schedule X: less the Government's profit or production share), amounts spent on
   barred items, amounts released and not used, and the deducted part of an asset sold within sellYears years.
   Tax: TB.tax.compute (old or new regime) for an individual or HUF, TB.tax.ENTITY for a firm or company, surcharge
   with marginal relief and cess (as company-mat.js). Figures from tools/dev_deposit.py through TB.T.data(). */
(function () {
  var T = TB.T, M = T.money, D = T.data(), R = D.rule, esc = TB.esc, SLUG = "development-deposit-deduction-calculator";
  var amt = function (x) { return Math.max(0, Math.round(TB.tax.parse(x, {}) || 0)); };
  var ul = function (a) { return '<ul class="dd-l">' + a.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>"; };

  function withSur(x, rate, sur) {
    if (!(x > 0)) return 0;
    var surAt = function (y) { var s = 0; sur.forEach(function (l) { if (y > l[0]) s = l[1]; }); return s; };
    var tot = x * rate * (1 + surAt(x));
    sur.forEach(function (l) { if (l[0] > 0 && x > l[0]) tot = Math.min(tot, l[0] * rate * (1 + surAt(l[0])) + (x - l[0])); });
    return Math.round(tot * (1 + TB.tax.L.cess));
  }

  function calc(v) {
    var E = TB.tax.ENTITY, x = v.sch === "x", ent = ({ "new": 1, firm: 1, co: 1, co200: 1 })[v.ent] ? v.ent : "ind";
    var profit = Math.round(TB.tax.parse(v.profit, {}) || 0), other = amt(v.other), dep = amt(v.dep), intr = x ? amt(v.intr) : 0;
    var wclose = amt(v.wclose), share = x ? Math.min(amt(v.share), wclose) : 0, wart = amt(v.wart), wunused = amt(v.wunused);
    var asset = amt(v.asset), toGov = v.toGov === "yes";
    if (!profit && !dep && !intr && !wclose && !wart && !wunused && !asset)
      return { empty: true, emptySub: "Enter the business profit and the amount you deposited to see the deduction.", n: { ded: 0, saved: 0 } };

    var cap = x ? R.capX : R.capIX, sch = x ? "Schedule X" : "Schedule IX", sec = x ? "section 49" : "section 48";
    var why = [];
    if (ent === "new") why.push("The new regime is worked out without " + sec + " (section 202(2)(a)).");
    if (ent === "co200") why.push("A company under section 200 works out its income without " + sec + " (section 205(1)).");
    if (v.intime === "no") why.push(x ? "The deposit must be made before the end of the tax year (" + sch + ", para 2(1)(b))." :
      "The deposit must be made within six months of the year's end or by the return due date, if earlier (" + sch + ", para 2(1)(b)).");
    if (v.audit === "no") why.push("The business's accounts must be audited and the report filed by the tax audit date (" + sch + ", para 2(1)(c)).");
    var base = dep + intr, limit = Math.round(Math.max(0, profit) * cap / 100);
    var ded = why.length ? 0 : Math.min(base, limit);

    var closeTax = x ? wclose - share : wclose, assetTax = toGov ? 0 : asset;
    var deemed = closeTax + wart + wunused + assetTax;

    var work = [["Profit of the business", "Before this deduction", profit]];
    if (base) work.push(["Deposited" + (intr ? ", with interest credited" : ""), intr ? M(dep) + " + " + M(intr) + " interest" : "", base]);
    work.push(["Cap", cap + "% of " + M(Math.max(0, profit)), limit]);
    work.push(["Deduction", why.length ? "Not allowed" : "The lower of the two", -ded]);
    if (closeTax) work.push(["Withdrawn on closure", x ? M(wclose) + " less " + M(share) + " payable to the Government" : "Whole amount taxed", closeTax]);
    if (wart) work.push(["Spent on barred items", "", wart]);
    if (wunused) work.push(["Released and not used in the year", "", wunused]);
    if (asset) work.push(["Asset sold within " + R.sellYears + " years", toGov ? "Sold to the Government or a Government body: not taxed" : "Part of cost met by the deduction", assetTax]);
    var biz = profit - ded + deemed;
    work.push(["Business income after this", "", biz]);

    var tax = function (y) {
      if (ent === "ind" || ent === "new") return TB.tax.compute({ regime: ent === "ind" ? "old" : "new", other: Math.max(0, y), year: TB.year() }).total;
      if (ent === "firm") return withSur(y, E.firm.rate, E.firm.sur);
      if (ent === "co200") return withSur(y, E.company200.rate, E.company200.sur);
      return withSur(y, E.company.rate, E.company.sur);
    };
    var t1 = tax(biz + other), t0 = tax(profit + deemed + other), saved = Math.max(0, t0 - t1);
    work.push(["Tax with the deduction", other ? "With your other income of " + M(other) : "", t1], ["Tax without it", "", t0], ["Tax saved", "", saved]);

    var notes = why.slice();
    if (!why.length && base > limit) notes.push("You deposited " + M(base - limit) + " more than the cap. A deduction once allowed cannot be claimed again in another year (para 2(3)); the extra is not deducted this year.");
    if (profit <= 0) notes.push("With no profit from the business, the cap is nil, so nothing is deducted this year.");
    if (wclose && !x) notes.push("Schedule IX taxes a withdrawal on closing the business or dissolving a firm. Money released on closure after a death, an HUF partition or a company's liquidation is not taxed: leave it out.");
    if (ent === "co") notes.push("At the " + Math.round(E.company.rate * 100) + "% rate, for a company whose turnover is within the limit; a larger company pays " + Math.round(E.company.rateBig * 100) + "%. Minimum alternate tax on book profit is not cut by this deduction: check it on the MAT calculator.");
    if (x && wart) notes.push("Schedule X says an amount spent on barred items is not allowed as a deduction (para 3(2)); it is shown here as income of this year. How it reaches a deduction of an earlier year is not spelt out: check with a chartered accountant.");
    notes.push("Spending from the account for the business is not deducted again as an expense (para 4).");
    notes.push("Information, not advice. Your accountant's audit report sets the figures.");

    var steps = ["Keep the deposit receipts and the account statement for the year.",
      "Get the audit report in " + (x ? "Form No. 183" : "Form No. 182") + " filed by the tax audit date, and claim the deduction in the old regime return."];
    if (deemed) steps.push("Show the withdrawal or sale as business income in this year's return.");

    var verdict = ded ? "Deduction: <em>" + M(ded) + "</em>" : "No deduction: <em>" + M(0) + "</em>";
    var sub = ded ? "It saves about " + M(saved) + " of tax for the year." : (why.length ? why[0] : "Enter the amount you deposited.");
    if (deemed) sub += " " + M(deemed) + " taken out or sold is taxed as business profit.";
    return {
      n: { ded: ded, limit: limit, deemed: deemed, biz: biz, saved: saved, taxWith: t1, taxWithout: t0 },
      verdict: verdict, sub: sub,
      rows: [["Deduction", ded], ["Taxed on withdrawals and sales", deemed], ["Business income after this", biz], ["Tax saved", saved]],
      work: work, notes: notes,
      next: '<div class="nx"><p><b>Next steps</b></p>' + ul(steps) + "</div>",
      share: "Development deposit deduction: " + T.strip(M(ded)) + ".",
      csv: [["Item", "Note", "Amount"]].concat(work)
    };
  }

  TB.calc[SLUG] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === SLUG) TB.tool({ calc: calc });
})();
