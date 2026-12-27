/* Employer-paid perk tax: Income-tax Act, 2025, Schedule III, Sl. No. 10 (old 10(10CC)). Tax the employer pays on a
   perk not given as money is exempt, up to the average-rate tax on the perk (section 392(2)(b), section 2(16)); on a
   perk in money, or above that figure, it is added to salary (section 17(1)(f)). The grossed-up cash is the smallest
   extra salary that leaves the same after tax. All tax from TB.tax.compute. */
(function () {
  var T = TB.T, M = T.money, esc = TB.esc;
  var amt = function (x) { return Math.max(0, Math.round(TB.tax.parse(x, {}) || 0)); };
  var ul = function (a) { return '<ul class="pt-l">' + a.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>"; };

  function calc(v) {
    var sal = amt(v.salary), perk = amt(v.perk);
    if (!sal || !perk) return { empty: true, emptySub: sal ? "Enter the taxable value of the perk." : "Enter your gross salary in money.", n: { exempt: 0, taxed: 0 } };
    var rg = v.regime === "old" ? "old" : "new", ded = rg === "old" ? amt(v.ded) : 0;
    var kind = v.kind === "cash" || v.kind === "bill" ? v.kind : "kind";
    var full = function (s) { return TB.tax.compute({ regime: rg, year: TB.year(), salary: s, ded: ded }); };
    var tax = function (s) { return full(s).total; };

    var base = tax(sal), w = full(sal + perk), withPerk = w.total;
    var due = Math.round(w.avg * perk);
    var typed = !!(v._given && v._given.paid);
    var paid = typed ? amt(v.paid) : due;
    var inKind = Math.min(paid, due), exempt = kind === "kind" ? inKind : 0, taxed = paid - exempt;
    var total = taxed ? tax(sal + perk + taxed) : withPerk, taxOnTax = total - withPerk, own = total - paid;

    // Smallest cash, on top of the perk's value paid as salary, that leaves the same after tax.
    var keep = sal + perk + paid - total, lo = 0, hi = Math.max(1, paid), mid;
    var left = function (g) { return sal + perk + g - tax(sal + perk + g); };
    while (left(hi) < keep) hi *= 2;
    while (lo < hi) { mid = Math.floor((lo + hi) / 2); if (left(mid) >= keep) hi = mid; else lo = mid + 1; }
    var cash = lo;

    var rate = (w.avg * 100).toFixed(2) + "%", notes = [];
    var rows = [["The perk", perk, perk, "Taxed as salary, whoever pays the tax"]];
    if (exempt) rows.push(["Tax your employer pays: exempt", exempt, 0, "On a perk in kind (Schedule III, Sl. No. 10)"]);
    if (taxed) rows.push(["Tax your employer pays: taxed", taxed, taxed, kind === "cash" ? "On a perk in money" : kind === "bill" ? "Your own bill: not clearly in kind" : "Above the tax on the perk at your average rate"]);

    var work = [["Income with the perk", "After the standard deduction" + (ded ? " and deductions" : ""), w.ti],
      ["Tax on that income", rg === "old" ? "Old regime" : "New regime", withPerk],
      ["Tax on the perk at your average rate", rate + " of " + M(perk), due],
      ["Tax your employer pays", typed ? "As entered" : "Taken as the full tax on the perk", paid],
      ["Exempt", kind === "kind" ? "The lower of the two" : "None: not taken as a perk in kind", exempt],
      ["Added to your salary", "The perk" + (taxed ? " and the taxed part of the tax" : ""), perk + taxed],
      ["Your tax for the year", "", total],
      ["Left for you to pay", "After what your employer pays", own]];

    if (!due) notes.push("On these figures there is no income tax on your income even with the perk, so there is nothing for your employer to pay on it.");
    if (kind === "bill" && inKind) notes.push("The Act does not say whether your own bill, paid straight to the supplier, is a perk in money. It is shown as taxed. If payroll treats it as in kind, " + M(inKind) + " of the tax would be exempt.");
    if (kind === "kind" && taxed) notes.push("Your employer pays more than the average-rate tax on the perk. The Act exempts tax on the perk; this page takes the " + M(taxed) + " above it as taxed. Check with payroll.");
    if (kind === "kind" && typed && paid < due) notes.push("Your employer pays part of the tax on the perk. The other " + M(due - paid) + " comes from your pay.");
    if (exempt && own > base) notes.push("You still pay " + M(own - base) + " more than without the perk, because the average rate is lower than the rate on your top slice of income.");
    notes.push("Information, not advice. Your employer's payroll works out the tax it pays and shows it on Form 123.");

    var verdict, sub;
    if (!paid) { verdict = "Employer-paid tax: <em>" + M(0) + "</em>"; sub = due ? "The tax on the perk, about " + M(due) + ", comes from your pay." : "No income tax falls on the perk on these figures."; }
    else if (!taxed) { verdict = "Exempt: <em>" + M(exempt) + "</em>"; sub = "The tax your employer pays is not added to your income. In cash, it would take " + M(cash) + " to leave you with the same."; }
    else if (exempt) { verdict = "Exempt: <em>" + M(exempt) + "</em>, taxed: <em>" + M(taxed) + "</em>"; sub = "The taxed part adds " + M(taxOnTax) + " to your tax."; }
    else { verdict = "Taxed: <em>" + M(taxed) + "</em>"; sub = "The tax your employer pays is added to your salary, and costs " + M(taxOnTax) + " more tax."; }

    var out = [["Exempt tax", exempt], ["Added to your salary", perk + taxed], ["Your tax for the year", total], ["Left for you to pay", own]];
    if (exempt) out.push(["Same benefit in cash", cash], ["Saved against cash", cash - paid]);
    if (exempt) work.push(["Same benefit in cash", "Paid as salary in place of the tax, taxed in your hands", cash]);
    if (taxed) out.push(["Tax on the tax", taxOnTax]);

    var steps = ["Ask payroll for the tax it pays on this perk and how it worked it out.",
      "Match it with Form 123 and your Form 168 before you file."];
    if (kind !== "kind") steps.push("Ask whether the same benefit can be given in kind, and what its taxable value would then be.");

    return {
      n: { due: due, paid: paid, exempt: exempt, taxed: taxed, added: perk + taxed, total: total, own: own, taxOnTax: taxOnTax, cash: cash, base: base },
      verdict: verdict, sub: sub,
      table: { head: ["Item", "Amount", "Added to salary", "Why"],
        rows: rows.map(function (r) { return { cls: r[2] > 0 ? "hi" : "", cells: r }; }),
        foot: ["Total", perk + paid, perk + taxed, ""] },
      rows: out, work: work, notes: notes,
      next: '<div class="nx"><p><b>Next steps</b></p>' + ul(steps) + "</div>",
      share: "Employer-paid perk tax: exempt " + T.strip(M(exempt)) + ", taxed " + T.strip(M(taxed)) + ".",
      csv: [["Item", "Amount", "Added to salary", "Why"]].concat(rows)
    };
  }

  TB.calc["employer-paid-perk-tax-checker"] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "employer-paid-perk-tax-checker") TB.tool({ calc: calc });
})();
