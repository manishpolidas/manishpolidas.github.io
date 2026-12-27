/* Does a senior pay advance tax? (tools/senior_advance_tax.py). Income-tax Act, 2025, section 403(3): not a resident
   individual aged 60 or more at any time in the year with no business or professional income; 404 and 405: otherwise due
   when tax less TDS and TCS reaches the threshold. The rule, the instalments and the interest are TB.itax (itax-lib.js);
   tax from income is TB.tax.compute. */
(function () {
  var T = TB.T, X = TB.itax, M = T.money, SLUG = "senior-advance-tax-exemption-checker";
  var pos = function (x) { return Math.max(0, +x || 0); };
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };

  function calc(v) {
    var g = v._given || {}, none = { exempt: 0, applies: 0, balance: 0 };
    if (!g.age || !v.age) return { empty: true, emptySub: "Enter the age on 31 March 2027.", n: none };
    if (v.age > 120) return { empty: true, emptySub: "Enter the age in years: " + v.age + " looks too high.", n: none };
    var byInc = v.how === "inc", res = v.res !== "nr", biz = v.biz === "yes" || v.biz === "pre", single = v.biz === "pre";
    var tax = pos(v.tax), yr = TB.year();
    if (byInc) {
      if (!pos(v.pen) && !pos(v.oth) && !pos(v.st) && !pos(v.lt) && !pos(v.olt) && !(biz && pos(v.binc)))
        return { empty: true, emptySub: "Enter the income for the year, under “Income, if you want the tax worked out”.", n: none };
      tax = TB.tax.compute({ regime: v.reg === "old" ? "old" : "new", year: yr, age: v.age, resident: res, salary: pos(v.pen),
        other: pos(v.oth) + (biz ? pos(v.binc) : 0), stcg111a: pos(v.st), ltcg112a: pos(v.lt), ltcg112: pos(v.olt), ded: pos(v.ded) }).total;
    } else if (!g.tax) return { empty: true, emptySub: "Enter the expected tax for the year, or pick “Work it out from income”.", n: none };

    var tds = pos(v.tds), adv = pos(v.adv), due = Math.max(0, tax - tds), left = tax - tds - adv;
    var exempt = X.noAdvance(res, v.age, biz), pl = X.plan(yr, single), last = biz ? pl.dueBiz : pl.due, by = X.words(last);
    // 404's threshold is the one i234b tests: it says whether advance tax was due at all on this amount.
    var b = X.i234b({ year: yr, assessed: due, adv: 0, sat: due, satDate: last, end: last });
    var over = b.applies, applies = !exempt && over;
    var cost = over ? Math.round(b.total + X.i234c({ year: yr, due: due, paid: [], single: single }).total) : 0;
    var bal = Math.max(0, left), back = Math.max(0, -left);

    var fails = [];
    if (v.age < 60) fails.push("the age is under 60 all year");
    if (!res) fails.push("the rule is only for a resident");
    if (biz) fails.push("there is business or professional income");
    var why = fails.length > 1 ? fails.slice(0, -1).join(", ") + " and " + fails[fails.length - 1] : fails[0] || "";
    var tail = bal ? M(bal) + " is left to pay before filing, by " + by + "." : back ? M(back) + " comes back as a refund, claimed in the return." : "Nothing is left to pay.";
    var verdict, sub;
    if (exempt) {
      verdict = "<em>No advance tax</em>" + (bal ? ": pay " + M(bal) + " with the return" : back ? ": a refund of " + M(back) + " to claim" : ", and nothing left to pay");
      sub = "Resident, 60 or more in the year and no business or professional income: section 403(3) covers this. " + tail;
    } else if (!applies) {
      verdict = "<em>No advance tax</em>: " + (due ? "only " + M(due) + " is left after TDS" : "TDS covers the tax");
      sub = "The senior exemption does not apply because " + why + ", but the tax after TDS is under ₹10,000, so no one pays advance tax on it (section 404). " + tail;
    } else {
      verdict = "<em>Advance tax applies</em>: " + M(due) + " for the year";
      sub = "The senior exemption does not apply because " + why + ", and the tax after TDS is ₹10,000 or more. " +
        (adv ? "After the " + M(adv) + " already paid: " + tail.charAt(0).toLowerCase() + tail.slice(1) : "Pay it by the dates below; whatever is left goes with the return.");
    }

    var today = X.today(), rows = applies ? pl.inst.map(function (d) {
      var need = Math.round(d.pct * due);
      return [X.words(d.iso), Math.round(d.pct * 100) + "%", need, Math.max(0, need - adv), d.iso < today ? "Date passed" : "Ahead"];
    }) : null;
    var notes = [];
    if (exempt && over) notes.push("Someone not covered who skipped every instalment and paid on " + by + " would owe about " + M(cost) + " in interest. You owe none of it if the balance is paid by then.");
    if (applies) {
      notes.push("The interest shown is for paying no advance tax at all until " + by + ". Tax on capital gains and dividends that came later in the year can be paid in the instalments left, or by 31 March, without interest for the earlier dates.");
      if (rows.some(function (r) { return r[4] === "Date passed"; })) notes.push("A date that has passed can’t be undone, but tax paid by 31 March still counts as advance tax (section 408(3)) and keeps the interest down.");
    }
    if (v.age === 59) notes.push("Turning 60 on any day up to 31 March 2027 is enough. Check the age you typed.");
    if (biz && v.age >= 60 && res) notes.push("Only the business or professional income stands in the way. Check that it really is that: interest, rent and ordinary investment gains are not.");
    if (exempt && v.age >= 75) notes.push("At 75 or more, with only pension and interest from one bank, a return may not be needed either.");

    var work = [["1. Age 60 or more in the year", "Section 403(3)(b)", v.age >= 60 ? "Yes" : "No"], ["2. Resident", "Section 403(3)", res ? "Yes" : "No"],
      ["3. No business or professional income", "Section 403(3)(a)", biz ? "No" : "Yes"],
      [byInc ? "Tax worked out from the income" : "Expected tax", "With cess", tax], ["TDS and TCS", "Section 405(1)", -tds], ["Tax after TDS", exempt ? "Above or below ₹10,000 makes no difference here" : "Against the ₹10,000 line in section 404", due]];
    if (adv) work.push(["Advance tax already paid", "", -adv]);

    var nx = applies ? [["advance-tax-calculator", "See each instalment with the payments you made"], ["interest-234-calculator", "Work out the interest for late instalments"]]
      : [["must-i-file-itr-checker", "Check whether a return is due"], v.age >= 75 ? ["senior-75-no-return-check", "See if the bank can deduct the tax so no return is needed"] : ["form-15g-15h-checker", "Tax nil for the year? Stop TDS with Form 121"]];
    var line = exempt ? "No advance tax (section 403(3))" : applies ? "Advance tax applies" : "No advance tax: under the ₹10,000 line";
    var figs = [["Tax after TDS", due], back ? ["Refund to claim", back] : ["Balance to pay with the return", bal]];
    if (applies) figs.push(["Interest if none is paid until " + by, cost]);
    return {
      verdict: verdict, sub: sub,
      table: rows ? { head: ["Pay by", "Share in all", "Total due by then", "Still to pay by then", "Status"], rows: rows } : null,
      rows: figs, work: work, notes: notes,
      next: "<div class=\"nx\"><p><b>Next steps</b></p><ul>" + nx.map(function (x) { return "<li>" + a(x[0], x[1]) + "</li>"; }).join("") + "</ul></div>",
      n: { exempt: exempt ? 1 : 0, applies: applies ? 1 : 0, tax: tax, due: due, balance: bal, refund: back, cost: cost },
      text: line + ". Tax after TDS " + M(due) + ", " + (back ? "refund " + M(back) : "balance with the return " + M(bal)) + ".",
      csv: [["Item", "Amount"], ["Expected tax", tax], ["TDS and TCS", tds], ["Advance tax paid", adv], ["Balance", bal], ["Refund", back], ["Result", line]]
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
