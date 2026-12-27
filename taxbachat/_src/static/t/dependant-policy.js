/* Disabled dependant policy checker: section 127 of the Income-tax Act, 2025. The policy conditions (127(1)(b), (2)),
   the deduction (127(1), (3), (6) to (8)) and the income if the dependant dies first (127(4), (5)). Tax from
   TB.tax.compute, the deduction's saving from TB.care.save (static/t/care-common.js). Figures: tools/disability_cert.py. */
(function () {
  var T = TB.T, M = T.money, R = T.data().rule, esc = TB.esc;
  var on = function (x) { return x === true || x === "1" || x === 1 || x === "on"; };
  var amt = function (x) { return Math.max(0, Math.round(TB.tax.parse(x, {}) || 0)); };
  var ul = function (a) { return '<ul class="dp-l">' + a.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>"; };

  function calc(v) {
    var pct = +v.pct || 0, prem = amt(v.prem), paid = Math.max(amt(v.paid), prem), care = amt(v.care), inc = amt(v.inc);
    if (!pct || pct > 100) return { empty: true, emptySub: "Enter the disability percentage, from 1 to 100." };
    if (!paid && !care) return { empty: true, emptySub: "Enter the premium you pay." };
    var old = v.regime !== "new", ev = v.ev || "none", notes = [], steps = [], work = [];

    // The policy: each test is "yes", "no" or "ask".
    var tests = [
      ["Approved scheme for a disabled dependant", v.appr === "no" ? "no" : v.appr === "ask" ? "ask" : "yes",
        v.appr === "no" ? "An ordinary policy doesn't count" : v.appr === "ask" ? "Ask the insurer to confirm it in writing" : "As the insurer confirms"],
      ["Pays at the right time", v.trig === "date" || v.trig === "sixtyon" ? "no" : "yes",
        v.trig === "date" ? "It must pay on your death, or from 60 once premiums stop" : v.trig === "sixtyon" ? "A payout from 60 counts only once premiums have stopped" : v.trig === "sixty" ? "From 60, once premiums stop" : "On your death"],
      ["Right nominee", v.nom === "else" || v.nom === "none" ? "no" : "yes",
        v.nom === "else" ? "The nominee must receive it for your dependant's benefit" : v.nom === "none" ? "Nominate your dependant, or a person or trust for them" : "For your dependant's benefit"]
    ];
    var pol = tests.some(function (t) { return t[1] === "no"; }) ? "no" : tests.some(function (t) { return t[1] === "ask"; }) ? "ask" : "yes";
    // You and your dependant.
    var who = [
      ["Your dependant", v.rel === "other" || !on(v.dep) ? "no" : "yes", v.rel === "other" ? "Only a spouse, child, parent, brother or sister" : on(v.dep) ? "Depends mainly on you" : "Must depend wholly or mainly on you"],
      ["Disability of " + R.minPct + "% or more", pct < R.minPct ? "no" : "yes", pct + "% on the certificate"],
      ["Certificate covers this year", on(v.cert) ? "yes" : "no", on(v.cert) ? "File a copy with the return" : "A new certificate is needed"],
      ["They don't claim it themselves", on(v.own) ? "no" : "yes", on(v.own) ? "Then you can't claim for them" : ""],
      ["Resident in India", on(v.res) ? "yes" : "no", ""],
      ["Old regime", old ? "yes" : "no", old ? "" : "The new regime gives no such deduction"]
    ];
    var whoOk = who.every(function (t) { return t[1] === "yes"; });

    var cap = pct < R.minPct ? 0 : pct >= R.sevPct ? R.severe : R.base;
    var counts = (pol === "no" ? 0 : prem) + care, ded = whoOk && counts ? cap : 0, spent = Math.min(ded, counts);
    var save = ded && inc ? TB.care.save(inc, ded, v.age) : null, saveLow = ded && inc ? TB.care.save(inc, spent, v.age) : null;
    work.push(["Deduction limit", (pct >= R.sevPct ? "Severe disability, " + R.sevPct + "% or more" : "Under " + R.sevPct + "%") + " (section 127)", cap]);
    work.push(["Premium and care that count", pol === "no" ? "The premium is left out: the policy fails a condition" : "This year's premium and other care", counts]);
    work.push(["Deduction", whoOk ? "" : "A condition about you or your dependant is not met", ded]);

    // The dependant dies first: what was paid in is income in the year it is received (127(4)).
    var first = ev === "first", recd = amt(v.recd), before = first ? amt(v.before) : 0, taxable = 0, extra = 0, pend = first && !recd;
    if (first && pol !== "no") {
      taxable = recd ? Math.min(recd, paid) : paid;
      work.push(["Taxed as your income", recd && recd !== paid ? "The lower of the premiums, " + M(paid) + ", and what came back, " + M(recd) : "The premiums you paid in (section 127(4))", taxable]);
      if (inc) {
        var o = { regime: old ? "old" : "new", other: inc, std: 0, age: v.age, dedOld: old ? ded : 0, year: TB.year() };
        var t0 = TB.tax.compute(o).total, t1 = TB.tax.compute(Object.assign({}, o, { other: inc + taxable })).total;
        extra = Math.max(0, t1 - t0);
        work.push(["Your tax without it", old ? "Old regime" : "New regime", t0], ["Your tax with it", "", t1], ["Extra tax", "The difference", extra]);
      }
      if (recd && recd < paid) notes.push("You got back less than you paid in. This page taxes only what came back; the section speaks of “the amount paid or deposited”, so it could be read as all " + M(paid) + ". Ask a chartered accountant.");
      if (recd > paid) notes.push("The " + M(recd - paid) + " above your premiums is not worked out here. The life insurance exemption leaves out sums received under section 127(4), so check how it is taxed.");
      if (pend) notes.push("Nothing has come back yet. It is income of the tax year in which you receive it, so the tax falls in that year.");
      if (before) notes.push(v.trig === "both" || v.trig === "sixty" ? M(before) + " your dependant received before they died is not taxed by this rule (section 127(5))."
        : "The exception for money your dependant had already received is for payouts from 60. This policy doesn't pay from 60, so check why it was paid.");
      notes.push("The rule makes no exception for years in which you claimed no deduction. Ask a chartered accountant if you claimed for only some years.");
    } else if (first) {
      notes.push("The policy fails a condition, so the rule that taxes the premiums you get back may not fit. If you claimed the deduction for it in earlier years, ask a chartered accountant.");
    }
    if (ev === "me" || ev === "sixty") {
      notes.push("The rule that taxes the premiums applies only if the dependant dies first, so nothing is taxed under it here. Check separately whether an annuity is your dependant's own income.");
      if (ev === "sixty" && +v.age && +v.age < 60) notes.push("You entered an age under 60. The payout from 60 needs the policyholder to be 60 or older.");
      if (ev === "sixty" && v.trig !== "both" && v.trig !== "sixty") notes.push("You chose a policy that doesn't meet the condition for a payout from 60. Check the policy's terms.");
    }

    if (ded && counts < ded) notes.push("The Act says “up to” " + M(ded) + ". If that is limited to what you spent, the deduction is " + M(spent) + (saveLow ? " and the tax saved " + M(saveLow.saved) : "") + ". It is not confirmed, so keep the receipts.");
    if (pol === "no" && care && ded) notes.push("The deduction here rests on your care spending, not on the policy.");
    if (pol === "ask" && ded) notes.push("The deduction assumes the insurer confirms the scheme is approved.");
    if (pct < R.minPct) notes.push("For autism, cerebral palsy or multiple disability the " + R.minPct + "% test may be read differently: ask a chartered accountant.");

    if (v.appr !== "yes") steps.push("Ask the insurer in writing whether the scheme is approved for section 127.");
    if (tests[1][1] === "no") steps.push("Ask whether the payout terms can be changed before you pay more premiums.");
    if (tests[2][1] === "no") steps.push("Change the nominee to your dependant, or a person or trust for their benefit.");
    if (!on(v.cert)) steps.push("Get a new disability certificate issued in the tax year you want to claim for.");
    if (first && taxable) steps.push("Report the amount in the return for the year you receive it, and check your advance tax.");
    steps.push("Keep the policy wording, premium receipts and the disability certificate together.");

    var verdict, sub;
    if (first && taxable) {
      verdict = "Taxed as your income: <em>" + M(taxable) + "</em>";
      sub = (inc ? "About " + M(extra) + " of extra tax" : "Enter your income to see the tax") + (pend ? ", in the year you receive it." : inc ? " for the year you receive it." : ".");
    } else {
      verdict = !paid ? "No policy entered: <em>care spending only</em>" : pol === "yes" ? "Your policy <em>meets the conditions</em>" : pol === "ask" ? "Your policy <em>may qualify</em>: confirm the approval" : "Your policy <em>doesn't qualify</em>";
      sub = ded ? "Deduction this year: " + (counts < ded ? "up to " : "") + M(ded) + (save ? ", saving about " + M(save.saved) + " in tax." : ".") : !whoOk ? "No deduction this year: a condition about you or your dependant is not met." : "No deduction this year.";
    }
    var lab = { yes: "Met", no: "Not met", ask: "To confirm" };
    var trs = (paid ? tests : []).concat(who).map(function (t) { return { cls: t[1] === "yes" ? "" : "hi", cells: [t[0], lab[t[1]], t[2]] }; });
    return {
      verdict: verdict, sub: sub,
      rows: [["Policy", !paid ? "None entered" : pol === "yes" ? "Meets the conditions" : pol === "ask" ? "To confirm" : "Doesn't qualify"], ["Deduction this year", ded],
        save ? ["Tax it saves", save.saved] : null, first ? ["Taxed as your income", taxable] : null, first && taxable && inc ? ["Extra tax", extra] : null],
      table: { head: ["Condition", "Result", "Why"], rows: trs },
      work: work, notes: notes,
      next: '<div class="nx"><p><b>Next steps</b></p>' + ul(steps) + "</div>",
      n: { pol: pol, who: whoOk, ded: ded, spent: spent, saved: save ? save.saved : 0, taxable: taxable, extra: extra },
      share: T.strip(verdict) + ".",
      csv: [["Condition", "Result", "Why"]].concat(trs.map(function (r) { return r.cells; }), [["Deduction this year", ded, ""], ["Taxed as your income", taxable, ""], ["Extra tax", extra, ""]])
    };
  }

  TB.tool({ calc: calc });
})();
