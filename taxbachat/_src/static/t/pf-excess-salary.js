/* Recognised PF: excess taxed as salary (tools/pf_excess_salary.py). Income-tax Act, 2025, Schedule XI Part A
   paragraph 6 (Gazette page 550), charged through sections 7(1)(a) and 16(i). As substituted by the Finance Act, 2026,
   section 127(a)(iii), from 1 April 2026: only interest credited above the notified rate. Before that (tax year
   2025-26, 1961 Act): also the employer's contributions above 12% of salary. Interest above the notified rate =
   interest credited x (rate credited - notified rate) / rate credited. Extra tax: TB.tax.total. */
(function () {
  var T = TB.T, M = T.money, D = T.data() || {}, NEW = D.year, PREV = D.prev, SLUG = "recognised-pf-excess-salary-checker";
  var pos = function (x) { return +x > 0 ? +x : 0; };
  var r2 = function (x) { return Math.round(x * 100) / 100 + "%"; };
  var li = function (s, t) { return '<li><a href="../' + s + '/">' + t + "</a></li>"; };

  function calc(v) {
    var yr = v.yr === PREV ? PREV : NEW, old = yr === PREV;
    var sal = pos(v.sal), er = pos(v.er), int = pos(v.int), rc = pos(v.rc), rn = pos(v.rn);
    var none = { c12: 0, taxC: 0, taxI: 0, total: 0, extra: 0 };
    var empty = function (t) { return { empty: true, emptySub: t, n: none }; };
    if (!er && !int) return empty("Enter your employer's PF contribution or the interest credited for the year.");
    if (er && !sal) return empty("Enter your basic pay and DA for the year, to work out 12% of it.");
    if (int && !rc) return empty("Enter the interest rate your PF trust credited.");
    if (int && !rn) return empty("Enter the notified rate: ask your PF trust or payroll for it.");
    if (rc > 30 || rn > 30) return empty("Enter interest rates as a yearly %, up to 30.");

    var lim = Math.round(sal * D.pct), c12 = Math.max(0, er - lim), taxC = old ? c12 : 0;
    var taxI = int && rc > rn ? Math.round(int * (rc - rn) / rc) : 0, total = taxC + taxI;
    var rg = v.rg === "old" ? "old" : "new", age = pos(v.age) || 30, ti = pos(v.ti), extra = null;
    if (ti && total) extra = TB.tax.total(ti + total, rg, age, yr) - TB.tax.total(ti, rg, age, yr);

    var work = [];
    if (er) work.push(["12% of salary", M(sal) + " × 12%", lim], ["Employer's PF above 12%", M(er) + " less " + M(lim) + (c12 ? "" : ": within 12%"), c12],
      ["Taxed as salary", old ? "Tax year " + PREV + ": the 12% limit applied" : "From 1 April 2026 the 12% limit is gone from paragraph 6", taxC]);
    if (int) work.push(["Rate above the notified rate", r2(rc) + " less " + r2(rn), r2(Math.max(0, rc - rn))],
      ["Interest above the notified rate", taxI ? M(int) + " × " + r2(rc - rn) + " ÷ " + r2(rc) : "The credited rate is not above it", taxI]);
    work.push(["Added to your salary income", "", total]);
    if (extra != null) work.push(["Extra tax on it", (rg === "new" ? "New" : "Old") + " regime, on " + M(ti) + " + " + M(total) + ", with surcharge and cess", extra]);

    var notes = [], cap = TB.tax.L.retireCap;
    if (c12 && !old) notes.push("Your employer pays " + M(c12) + " above 12%. For " + yr + " that alone is not taxed, because the Finance Act, 2026 took the 12% limit out of paragraph 6. It would have counted in " + PREV + ".");
    if (er > cap) notes.push("Your employer's PF alone is above " + M(cap) + ". The part above that yearly limit is a taxable perk under a separate rule, not included here.");
    else if (er) notes.push("A separate limit still applies: employer PF, NPS and superannuation above " + M(cap) + " a year in all is a taxable perk. It is not included here.");
    if (old && c12 && er > cap) notes.push("Both limits touch the same money in " + PREV + ". Ask payroll how it avoided counting it twice.");
    if (taxI) notes.push("If part of this interest is already taxed because your own contributions passed the yearly limit, do not add that part again.");
    if (int && !er) notes.push("Only the interest was checked: no employer contribution was entered.");
    if (er && !int) notes.push("Only the contribution was checked: enter the interest and both rates to check the interest too.");
    if (total && !ti) notes.push("Enter your taxable income to see the extra tax.");

    var nx = [];
    if (total) nx.push("<li>Check that your " + (old ? "Form 16" : "Form 130") + " for " + yr + " includes " + M(total) + " in salary. If not, ask payroll, or add it in your return.</li>");
    if (old && total) nx.push(li("return-routes-2026-27", "Already filed for " + PREV + "? Ways to correct a return"));
    if (er) nx.push(li("employer-pf-nps-excess-calculator", "Check the yearly limit on employer PF, NPS and superannuation"));
    nx.push(li("pf-taxable-interest-calculator", "Your own PF and VPF: taxable interest year by year"));

    return {
      n: { c12: c12, taxC: taxC, taxI: taxI, total: total, extra: extra || 0 },
      verdict: total ? "Taxed as salary: <em>" + M(total) + "</em>" : "Nothing taxed as salary under this rule",
      sub: total ? (taxC ? M(taxC) + " employer PF above 12%" + (taxI ? " and " : "") : "") + (taxI ? M(taxI) + " interest above the notified rate" : "") + (extra != null ? "; about " + M(extra) + " extra tax." : ".")
        : c12 ? "Employer PF above 12% of salary is not taxed by this rule for " + yr + "." : "What you entered is within the limits for " + yr + ".",
      rows: [["Employer's PF above 12%", c12], ["Of that, taxed", taxC], ["Interest above the notified rate", taxI], ["Added to salary", total]].concat(extra != null ? [["Extra tax", extra]] : []),
      work: work, notes: notes,
      next: '<div class="nx"><p><b>Next steps</b></p><ul>' + nx.join("") + "</ul></div>",
      share: "Recognised PF, " + yr + ": " + T.strip(M(total)) + " taxed as salary.",
      csv: [["Item", "Amount"], ["Tax year", yr], ["Employer PF above 12%", c12], ["Of that, taxed", taxC], ["Interest above the notified rate", taxI], ["Added to salary", total], ["Extra tax", extra == null ? "" : extra]]
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
