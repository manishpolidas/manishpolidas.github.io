/* Pension scheme exit tax: Income-tax Act, 2025, section 124(6) to (12) and Schedules II and III. On closure or
   opting out (at 60 or early) the cash is income (124(6)) but exempt up to 60% of the total amount payable
   (Schedule II Sl. No. 6); money used for an annuity in the same tax year is not received (124(9)); the annuity
   pension is income. A nominee on the subscriber's death (124(7)) and a parent, guardian or nominee on a minor's
   death (124(8)): not income. Unified Pension Scheme: up to 60% of the individual corpus exempt (Sl. No. 15), the
   lump sum amount exempt (Sl. No. 16), the pool corpus transfer not received (124(12)). Partial withdrawal: exempt
   up to 25% of the subscriber's own contributions (Schedule III Sl. No. 4). Tax: TB.tax.total. */
(function () {
  var T = TB.T, M = T.money, esc = TB.esc;
  var EXIT = 0.6, PART = 0.25;   // Schedule II Sl. Nos. 6 and 15 (60%); Schedule III Sl. No. 4 (25%)
  var amt = function (x) { return Math.max(0, Math.round(TB.tax.parse(x, {}) || 0)); };
  var ul = function (a) { return '<ul class="ne-l">' + a.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>"; };
  var EV = { exit: "Closing NPS at retirement", early: "Leaving NPS early", nominee: "A nominee's claim on death",
    minor: "A minor's account closed on the child's death", ups: "Unified Pension Scheme exit", partial: "A partial withdrawal" };

  function calc(v) {
    var ev = EV[v.ev] ? v.ev : "exit", corp = amt(v.corp), lump = amt(v.lump), annIn = String(v.ann == null ? "" : v.ann).trim();
    var upsl = amt(v.upsl), own = amt(v.own), pen = amt(v.pen), ti = amt(v.ti), rg = v.rg === "old" ? "old" : "new";
    var age = +v.age === 80 ? 80 : +v.age === 60 ? 60 : 30, later = !!v.later;
    var E0 = { n: { exempt: 0, taxable: 0, annuity: 0, extra: 0, penTax: 0 } };
    if (ev === "partial") {
      if (!lump) return Object.assign({ empty: true, emptySub: "Enter the partial withdrawal and your own contributions so far to see what is taxed." }, E0);
      if (!own) return Object.assign({ empty: true, emptySub: "Enter your own contributions so far: the tax-free part is a share of them." }, E0);
    } else if (!corp && !(ev === "ups" && upsl)) return Object.assign({ empty: true, emptySub: "Enter the total amount payable on closure to see what is taxed." }, E0);

    var work = [], notes = [], exempt = 0, taxable = 0, ann = 0, why;
    if (ev === "partial") {
      var room = Math.round(own * PART);
      exempt = Math.min(lump, room); taxable = lump - exempt;
      work.push(["Withdrawn", "", lump], ["Tax-free limit", Math.round(PART * 100) + "% of your own contributions " + M(own) + " (Schedule III, Sl. No. 4)", room],
        ["Exempt", "", exempt], ["Taxed", "Above the limit", taxable]);
      why = "A partial withdrawal is exempt up to " + Math.round(PART * 100) + "% of your own contributions.";
      if (taxable) notes.push("PFRDA normally lets you withdraw only up to its own limit; check the figure, as anything above the tax-free part is taxed.");
    } else if (ev === "nominee" || ev === "minor") {
      if (!lump) lump = corp;
      ann = amt(annIn) || Math.max(0, corp - lump);
      exempt = lump;
      work.push(["Received in cash", "", lump], ["Not income", ev === "nominee" ? "Section 124(7)" : "Section 124(8)", exempt]);
      if (ann) work.push(["Used to buy an annuity", "The pension it pays is taxed", ann]);
      why = ev === "nominee" ? "What a nominee receives on the subscriber's death is not the nominee's income (section 124(7)), with no 60% limit."
        : "What a parent, guardian or nominee receives when a minor's account is closed on the child's death is not their income (section 124(8)).";
    } else {
      if (lump > corp && corp) notes.push("The cash is more than the total payable; check the figures.");
      ann = amt(annIn) || Math.max(0, corp - lump);
      var cap = Math.round(corp * EXIT);
      exempt = Math.min(lump, cap); taxable = lump - exempt;
      work.push([ev === "ups" ? "Individual corpus" : "Total amount payable", "", corp], ["Taken in cash", "", lump],
        ["Tax-free limit", Math.round(EXIT * 100) + "% of " + M(corp) + (ev === "ups" ? " (Schedule II, Sl. No. 15)" : " (Schedule II, Sl. No. 6)"), cap],
        ["Cash exempt", "", exempt], ["Cash taxed", "Above the limit (section 124(6))", taxable]);
      if (ev === "ups" && upsl) { exempt += upsl; work.push(["Lump sum amount", "Exempt in full (Schedule II, Sl. No. 16)", upsl]); }
      if (ann) {
        if (later) { taxable += ann; work.push(["Annuity bought in a later year", "Counted as received (section 124(9) covers only the same tax year)", ann]); notes.push("The annuity is bought in a later tax year, so this page counts that money as received and taxed; check this with your adviser before you wait."); }
        else work.push(["Used to buy an annuity", "Same tax year: not received (section 124(9))", ann]);
      }
      if (ev === "ups") notes.push("Money moved from the individual corpus to the pool corpus is not counted as received (section 124(12)).");
      if (ev === "early") notes.push("The tax rule for an early exit is the same (outside government, leaving after 15 years in NPS counts as a normal exit, not an early one); PFRDA decides how much you may take in cash and how much must buy an annuity.");
      why = taxable ? "Cash above " + Math.round(EXIT * 100) + "% of the " + (ev === "ups" ? "individual corpus" : "total") + " is taxed as your income."
        : "Your cash is within " + Math.round(EXIT * 100) + "% of the " + (ev === "ups" ? "individual corpus" : "total") + ", so none of it is taxed.";
    }

    var extra = 0, penTax = 0;
    if (taxable) { extra = TB.tax.total(ti + taxable, rg, age, TB.year()) - TB.tax.total(ti, rg, age, TB.year()); work.push(["Extra tax this year", (rg === "new" ? "New" : "Old") + " regime, on " + M(ti) + " + " + M(taxable) + ", with surcharge and cess", extra]); }
    if (pen) { penTax = TB.tax.total(ti + pen, rg, age, TB.year()) - TB.tax.total(ti, rg, age, TB.year()); work.push(["Tax on the annuity pension, a year", "On " + M(ti) + " + " + M(pen) + " of pension", penTax]); }

    notes.unshift(why);
    if (pen) notes.push("The annuity pension is taxed each year as income, for a nominee too; the insurer may deduct TDS.");
    if (ev === "partial" && lump) notes.push("Section 124(6) does not mention partial withdrawals. This page counts the part above the exempt share as income; the Act does not say so outright, so ask your adviser.");
    if (ev !== "partial" && ev !== "nominee" && ev !== "minor") notes.push("Section 124(6) taxes amounts for which a deduction was allowed; if part of your corpus never got a deduction, ask your adviser.");
    notes.push("Information, not advice. Not the Income Tax Department or PFRDA.");

    var steps = ["Show " + M(exempt) + " as exempt income" + (taxable ? " and " + M(taxable) + " as taxed income" : "") + " in the return for the year you receive it."];
    if (taxable) steps.push("Add the tax to your advance tax for the year, or pay it before you file.");
    if (ann) steps.push("Compare annuity rates from several insurers before you buy.");

    return {
      n: { exempt: exempt, taxable: taxable, annuity: ann, extra: extra, penTax: penTax },
      verdict: taxable ? "Taxed: <em>" + M(taxable) + "</em>" : "Not taxed: <em>" + M(exempt) + "</em> tax-free",
      sub: EV[ev] + ": " + M(exempt) + " tax-free" + (taxable ? ", " + M(taxable) + " taxed, about " + M(extra) + " extra tax." : ".") + (ann ? " " + M(ann) + " buys an annuity." : ""),
      rows: [["Tax-free", exempt], ["Taxed", taxable], ["Extra tax", extra]].concat(ann ? [["Annuity purchase", ann]] : []).concat(pen ? [["Tax on pension, a year", penTax]] : []),
      work: work, notes: notes,
      next: '<div class="nx"><p><b>Next steps</b></p>' + ul(steps) + "</div>",
      share: EV[ev] + ": " + T.strip(M(exempt)) + " tax-free, " + T.strip(M(taxable)) + " taxed.",
      csv: [["Item", "Amount"], ["Tax-free", exempt], ["Taxed", taxable], ["Extra tax", extra], ["Annuity purchase", ann], ["Tax on pension a year", penTax]]
    };
  }

  TB.calc["pension-scheme-exit-tax-checker"] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "pension-scheme-exit-tax-checker") TB.tool({ calc: calc });
})();
