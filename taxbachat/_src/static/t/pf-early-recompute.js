/* PF withdrawn before five years (tools/pf_early_recompute.py). Income-tax Act, 2025, Schedule XI Part A paragraph 8:
   when the balance stays out of income; paragraph 9: else the total of each year's tax as if the fund had not been
   recognised, less the total of the tax paid for those years. Reading 1 adds the deduction claimed, the employer's
   contributions and all interest in the year credited; reading 2 puts the employer's share and its interest in the
   year of payment (section 18(1)(c)(ii)). Tax by TB.tax.compute on incomes typed after the standard deduction. */
(function () {
  var T = TB.T, M = T.money, SLUG = "pf-early-withdrawal-recompute";
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  var YRS = (T.data() || {}).years || [], OLDEST = "2023-24"; // the first year with new-regime slabs in tax.js
  var pos = function (x) { return Math.max(0, +x || 0); };

  function tax(year, rg, age, inc) {
    // The old regime's rates are the same for every year listed, so an older year uses the oldest year's entry.
    return TB.tax.compute({ regime: rg, year: year < OLDEST ? OLDEST : year, age: Math.max(0, age), other: inc, std: 0 }).total;
  }
  function next(xs) { return "<div class=\"nx\"><p><b>Next steps</b></p><ul>" + xs.map(function (x) { return "<li>" + a(x[0], x[1]) + "</li>"; }).join("") + "</ul></div>"; }

  function calc(v) {
    var g = v._given || {}, yrs = pos(v.yrs), none = { extra: 0, alt: 0, free: 0 };
    var ex = null;
    if (v.move === "pf") ex = ["pf", "Moved to a new employer’s recognised PF", "Paragraph 8(1)(c)"];
    else if (v.move === "nps") ex = ["nps", "Whole balance moved to a notified pension scheme", "Paragraph 8(1)(d)"];
    else if (yrs >= 5) ex = ["five", "Five years or more of continuous service", "Paragraph 8(1)(a)"];
    else if (v.why === "health") ex = ["health", "The job ended because of ill-health", "Paragraph 8(1)(b)(i)"];
    else if (v.why === "close") ex = ["close", "The employer’s business shrank or closed", "Paragraph 8(1)(b)(ii)"];
    else if (v.why === "other") ex = ["other", "A cause beyond your control", "Paragraph 8(1)(b)(iii)"];
    if (ex) {
      var keep = ["Keep proof of the exception: " + (ex[0] === "five" ? "the service history in your passbook, with any transfers in." :
        ex[0] === "pf" || ex[0] === "nps" ? "the transfer confirmation." : "the medical papers, closure notice or termination letter.")];
      if (ex[0] === "other") keep.push("The Act does not list what counts as beyond your control. A resignation by choice usually does not; check your facts with a chartered accountant.");
      if (ex[0] === "pf") keep.push("Only the part moved is covered. Anything you took out is tested separately.");
      return { verdict: "Tax-free: <em>no recomputation</em>", sub: ex[1] + ". " + ex[2] + " of Schedule XI Part A keeps the balance out of your income.",
        rows: [["Extra tax", 0]], work: [["Exception that applies", ex[1], ex[2]]], notes: keep,
        next: next([["epf-withdrawal-tax-calculator", "Will TDS be cut on the payout?"]]),
        n: { extra: 0, alt: 0, free: 1, ex: ex[0] }, text: "PF balance: tax-free. " + ex[1] + " (" + ex[2] + ", Schedule XI Part A)." };
    }
    if (!g.yrs) return { empty: true, emptySub: "Enter your years of continuous service.", n: none };

    var age = pos(v.age), list = [], skip = [], pf = 0, erAll = 0, noInc = [], typed = [];
    YRS.forEach(function (y, k) {
      var r = { y: y, k: k, rg: v["rg" + k] === "old" ? "old" : "new", inc: pos(v["inc" + k]), ded: pos(v["ded" + k]), er: pos(v["er" + k]), ie: pos(v["ie" + k]), ir: pos(v["ir" + k]) };
      var own = r.ded + r.ie, em = r.er + r.ir;
      pf += own + em;
      if (k && !r.inc && !own && !em) return;
      erAll += em;
      if (r.rg === "new" && y < OLDEST) { skip.push(y); return; }
      if (!r.inc && own + em) noInc.push(y);
      r.filed = tax(y, r.rg, age - k, r.inc);
      r.paid = k && g["tax" + k] ? pos(v["tax" + k]) : r.filed;
      if (k && g["tax" + k]) typed.push(r);
      r.t1 = tax(y, r.rg, age - k, r.inc + own + em);
      r.own = own; r.em = em;
      list.push(r);
    });
    if (!pf) return { empty: true, emptySub: "Enter each year’s PF contributions and interest from your passbook.", n: none };

    var paid = 0, s1 = 0, s2 = 0, n = { free: 0 };
    list.forEach(function (r) {
      r.t2 = tax(r.y, r.rg, age - r.k, r.inc + r.own + (r.k ? 0 : erAll));
      paid += r.paid; s1 += r.t1; s2 += r.t2;
      n["y" + r.k] = r.t1 - r.paid;
    });
    var extra = Math.max(0, s1 - paid), alt = Math.max(0, s2 - paid);
    n.extra = extra; n.alt = alt; n.paid = paid; n.again = s1; n.years = list.length; n.skipped = skip.length;

    var notes = [];
    if (skip.length) notes.push("<b>Left out: " + skip.join(" and ") + ".</b> This site does not have the new-regime slabs for " + (skip.length > 1 ? "those years" : "that year") + ", so the real total can be higher.");
    if (noInc.length) notes.push("No income entered for " + noInc.join(", ") + ": taken as nil. Enter the total income from that year’s return.");
    if (list.some(function (r) { return r.rg === "new" && r.ded; })) notes.push("You entered a deduction for PF in a new-regime year. That regime does not allow it for your own contributions, so check that year’s return.");
    typed.forEach(function (r) {
      if (Math.abs(r.paid - r.filed) > 100) notes.push(r.y + ": the tax you typed, " + M(r.paid) + ", is " + (r.paid < r.filed ? "less" : "more") + " than " + M(r.filed) + ", the tax on the income you typed. That gap is inside the result; check the income, regime and any income taxed at special rates.");
    });
    notes.push("Reading 2 puts the employer’s share and its interest, " + M(erAll) + ", in " + YRS[0] + ", the year it was paid. The Act does not say which reading paragraph 9 means. Ask a chartered accountant before you file.");
    notes.push("This is on top of the rest of your " + YRS[0] + " tax. Any TDS on the payout counts against it.");

    var rows = list.map(function (r) {
      return { cells: [r.y + (r.rg === "old" ? " (old)" : ""), r.inc, r.own + r.em, r.paid, r.t1, r.t1 - r.paid] };
    });
    var head = ["Year", "Income as filed", "Added back", "Tax paid", "Tax worked out again", "Difference"];
    var work = [["Exception", "Under five years, no forced exit, no transfer", "None applies"]];
    list.forEach(function (r) {
      work.push([r.y, "Income " + M(r.inc) + " + deduction taken back " + M(r.ded) + " + employer " + M(r.er) + " + interest " + M(r.ie + r.ir), r.t1]);
    });
    work.push(["Total worked out again", "Paragraph 9(a)", s1], ["Total tax paid", typed.length ? "As typed, or worked out where blank" : "Worked out from the incomes typed", paid],
      ["Extra tax", "Paragraph 9(b): the first total less the second, never below nil", extra],
      ["Extra tax, reading 2", M(s2) + " less " + M(paid), alt]);
    return {
      verdict: "Extra tax: " + (skip.length ? "at least " : "about ") + "<em>" + M(extra) + "</em>",
      sub: "No exception applies, so " + list.length + (list.length === 1 ? " year is" : " years are") + " worked out again as if the fund had never been recognised. If the employer’s share is taxed only when paid, it is about " + M(alt) + ".",
      table: { head: head, rows: rows, foot: ["Total", "", "", paid, s1, s1 - paid] },
      rows: [["Extra tax, year by year", extra], ["Extra tax, employer’s share taxed when paid", alt]],
      work: work, notes: notes,
      next: next([["epf-withdrawal-tax-calculator", "Work out the TDS on the payout"], ["advance-tax-calculator", "Extra tax to pay? Check your advance tax"]]),
      n: n,
      text: "PF taken out before five years: extra tax about " + M(extra) + " worked out year by year, or " + M(alt) + " if the employer’s share is taxed when paid.",
      csv: [head].concat(rows.map(function (r) { return r.cells; }), [["Total", "", "", paid, s1, s1 - paid], [], ["Extra tax", extra], ["Extra tax, reading 2", alt]])
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
