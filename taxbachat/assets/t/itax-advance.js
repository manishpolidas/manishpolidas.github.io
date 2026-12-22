/* Advance tax calculator for tax year 2026-27: what's due by 15 June, 15 September, 15 December and 15 March, the
   shortfall at each date and the interest under 234C (now 425) it costs, with the next date picked out and the
   dates as a calendar file. The year's tax is typed in, or worked out by TB.tax from income. */
(function () {
  var T = TB.T, X = TB.itax, money = T.money, YEAR = "2026-27";

  function show(v) {
    var inc = v.how === "inc", a = document.getElementById("itax-tq"), b = document.getElementById("itax-iq");
    if (a) a.hidden = inc;
    if (b) b.hidden = !inc;
  }

  TB.tool({
    init: function (ctx) {
      show(T.read(ctx.form));
      document.addEventListener("click", function (e) {
        var b = e.target.closest && e.target.closest("[data-itax-ics]");
        if (b && ctx.last && ctx.last.ics && ctx.last.ics.length) TB.ics(ctx.last.ics, "advance-tax-" + YEAR + ".ics");
      });
    },
    render: function (r, v) { show(v); },
    calc: function (v) {
      var g = function (k) { return Math.max(0, +v[k] || 0); };
      var inc = v.how === "inc", age = Math.round(g("age")), res = v.res !== "nr", tax, eng = null;
      if (inc) {
        eng = TB.tax.compute({ regime: v.regime === "old" ? "old" : "new", year: YEAR, age: age, resident: res, salary: g("salary"),
          other: g("biz") + g("other"), div: g("div"), stcg111a: g("stcg111a"), ltcg112a: g("ltcg112a"), ltcg112: g("ltcg112"),
          ltcg112idx: g("ltcg112idx"), vda: g("vda"), ded: g("ded") });
        tax = eng.total;
        if (!eng.ti) return { empty: true, emptySub: "Enter your income for the year, or switch to typing in your tax." };
      } else {
        tax = g("tax");
        if (!tax) return { empty: true, emptySub: "Enter your tax for the year, or switch to working it out from your income." };
      }
      var tds = g("tds"), net = Math.max(0, tax - tds), paid = [g("p1"), g("p2"), g("p3"), g("p4"), g("p5")], have = X.sum(paid);
      var business = v.bt === "yes" || v.bt === "pres" || (inc && g("biz") > 0), single = v.bt === "pres";
      var today = X.ok(v.asof) ? v.asof : X.today(), pl = X.plan(YEAR, single);
      var head = [["Your tax for the year", inc ? "Worked out from your income in the " + (v.regime === "old" ? "old" : "new") + " regime" : "As you entered it", tax],
        ["Less TDS and TCS for the year", "", -tds], ["Advance tax for the year", "Tax less TDS and TCS", net]];
      var base = { n: { net: net, payNext: 0, fixed: 0, paid: have, skip: 0, due: 0 } };

      if (net < 10000) return Object.assign(base, {
        verdict: "No advance tax <em>needed</em>",
        sub: net ? "Your tax after TDS and TCS is " + money(net) + ", under ₹10,000. Pay it as self-assessment tax before you file." :
          "Your TDS and TCS cover your tax for the year.",
        work: head.concat([["Under ₹10,000?", "Advance tax is due only when the year’s tax after TDS and TCS is ₹10,000 or more", "Yes"]]),
        hint: tds > tax ? "<b>A refund is likely.</b> Your TDS and TCS are " + money(tds - tax) + " more than your tax: claim it back in your return." : ""
      });
      if (X.noAdvance(res, age, business)) return Object.assign(base, {
        verdict: "No advance tax <em>for you</em>",
        sub: "Residents aged 60 or more with no business or professional income don’t pay advance tax. Pay the " + money(net) +
          (TB.daysLeft && TB.daysLeft("2027-07-31") < 0 ? " as self-assessment tax before you file. The due date, 31 July 2027, has passed: interest for a late return (234A, now 423) applies to tax left unpaid after it." :
          " as self-assessment tax before you file, by 31 July 2027, and no interest runs."),
        work: head.concat([["Resident, 60 or older, no business income?", "Then advance tax doesn’t apply, and nor does interest for missing it", "Yes"]]),
        hint: "<b>File on time.</b> Interest for a late return (234A, now 423) still applies to tax left unpaid after the due date.",
        n: { net: net, payNext: 0, fixed: 0, paid: have, skip: 0, due: net - have }
      });

      // The instalments, what each needs, what was paid by then, and 234C interest on any shortfall.
      var c = X.i234c({ year: YEAR, due: net, paid: paid, single: single }), next = null, fixed = 0, rows = [], work = head.slice(), ics = [];
      c.rows.forEach(function (x) {
        var past = x.iso < today, isNext = !past && !next;
        if (isNext) next = x;
        if (past) fixed += x.interest;
        var need = Math.round(x.need), toPay = Math.max(0, need - x.paid);
        rows.push({ cls: isNext ? "hi" : past ? "mu" : "", cells: [X.words(x.iso) + " (" + T.pct(x.pct) + ")", need, x.paid,
          past ? (x.short ? "Short " + money(Math.round(x.short)) : x.paid < Math.round(x.need) ? "Short " + money(Math.round(x.need) - x.paid) + ", no interest" : "Paid") : toPay ? toPay : "Paid", past ? x.interest : x.interest ? "If missed: " + money(x.interest) : 0] });
        work.push([X.words(x.iso) + ": " + T.pct(x.pct) + " of it", "Due by then " + money(need) + ", paid by then " + money(x.paid) +
          (x.free ? ": at least " + T.pct(x.tol) + ", so no interest" : x.short ? ", short by " + money(Math.round(x.short)) : ""), need]);
        if (x.interest) work.push(["Interest under 234C (now 425)" + (past ? "" : ", if not paid"), money(x.amt) + " rounded down to ₹100 × 1% × " + x.months + (x.months > 1 ? " months" : " month"), x.interest]);
        if (!past && toPay) ics.push({ iso: x.iso, slug: "advance-tax-calculator", name: "Advance tax " + money(toPay) + " (" + T.pct(x.pct) + " of the year’s)",
          line: "Pay " + money(toPay) + " of advance tax for tax year " + YEAR + " through e-Pay Tax, so " + money(need) + " in all is paid by " + X.words(x.iso) + "." });
      });

      // Paying nothing more: interest on every short instalment and, from 1 April, 234B to a return filed on 31 July.
      var b = X.i234b({ year: YEAR, assessed: net, adv: have, end: business ? pl.dueBiz : pl.due }), skip = c.total + b.total;
      var verdict, sub, hint = "", left = net - have;
      if (next) {
        var payNext = Math.max(0, Math.round(next.need) - next.paid), after = c.rows.filter(function (x) { return x.iso > next.iso; })[0];
        verdict = payNext ? "Pay <em>" + money(payNext) + "</em> by " + X.words(next.iso) : "Nothing to pay <em>by " + X.words(next.iso) + "</em>";
        sub = payNext ? "That brings what you’ve paid to " + T.pct(next.pct) + " of the " + money(net) + " of advance tax due for " + YEAR + "." :
          left > 0 ? "You’ve already paid " + T.pct(next.pct) + " of the " + money(net) + " due for " + YEAR + "." + (after ? " Next: " + money(Math.max(0, Math.round(after.need) - after.paid)) + " more by " + X.words(after.iso) + "." : "") :
            "Your advance tax for " + YEAR + " is fully paid.";
        base.n.payNext = payNext;
      } else if (today <= pl.last) {
        verdict = left > 0 ? "Pay <em>" + money(left) + "</em> by 31 March 2027" : "Your advance tax is <em>fully paid</em>";
        sub = left > 0 ? "The last instalment was due on 15 March, but tax paid by 31 March still counts as advance tax, which keeps interest under 234B away." : "";
        base.n.payNext = Math.max(0, left);
      } else {
        verdict = left > 0 ? "Pay <em>" + money(left) + "</em> now, as self-assessment tax" : "Your advance tax was <em>fully paid</em>";
        sub = left > 0 ? "The tax year is over. Interest of 1% a month runs from 1 April 2027 until you pay." : "";
        base.n.payNext = Math.max(0, left);
      }
      if (fixed) hint = "<b>Interest already due: " + money(fixed) + ".</b> You were short at " + c.rows.filter(function (x) { return x.iso < today && x.interest; })
        .map(function (x) { return X.words(x.iso); }).join(", ").replace(/, ([^,]*)$/, " and $1") + ". That interest under 234C is fixed now and is paid with your tax when you file; paying on time from here keeps it from growing.";
      else if (skip > 0 && left > 0) hint = "<b>Skipping costs.</b> If you pay nothing more this year, interest would come to about " + money(skip) +
        (TB.daysLeft && TB.daysLeft(business ? "2027-08-31" : "2027-07-31") < 0 ? " by the due date, " + (business ? "31 August" : "31 July") + " 2027, and interest of 1% a month runs until you pay." :
        " by the time you file on " + (business ? "31 August" : "31 July") + " 2027.");
      if (fixed && skip > fixed && left > 0) hint += " Paying nothing more would take it to about " + money(skip) + ".";

      var notes = [
        "Pay through e-Pay Tax on the <a href=\"https://www.incometax.gov.in/\" rel=\"noopener\">e-filing portal</a>, choosing advance tax for tax year " + YEAR + ".",
        "A capital gain, dividend or lottery win later in the year? Pay its tax in the next instalment: no interest is charged for the earlier dates.",
        "If what you pay by 31 March is under 90% of the advance tax due, interest under 234B (now 424) runs at 1% a month from 1 April until you pay."
      ];
      notes.push("This calculator plans advance tax for " + YEAR + ", whichever tax year is chosen at the top of the page, because the due dates belong to that year.");
      // Short at a date that has passed: the interest calculator, with these figures filled in through its link.
      var shortAt = c.rows.filter(function (x) { return x.iso < today && x.paid < Math.round(x.need); }), link = "";
      if (shortAt.length) {
        var q = ["year=" + YEAR, "tax=" + Math.round(tax)];
        if (tds) q.push("tds=" + Math.round(tds));
        paid.forEach(function (x, i) { if (x) q.push("p" + (i + 1) + "=" + Math.round(x)); });
        if (age) q.push("age=" + age);
        if (!res) q.push("res=nr");
        if (single || business) q.push("bt=" + (single ? "pres" : "yes"));
        link = TB.base + "interest-234-calculator/?" + q.join("&");
        notes.unshift("You paid less than was due by " + shortAt.map(function (x) { return X.words(x.iso); }).join(", ").replace(/, ([^,]*)$/, " and $1") +
          ". <a href=\"" + link + "\">Work out the interest in detail</a> on the interest calculator, with your figures filled in.");
      }
      if (single) notes.unshift("With presumptive income under 44AD or 44ADA (now section 58), all of the year’s advance tax is due in one go by 15 March.");
      if (eng && eng.lines) work = eng.lines.map(function (l) { return [l[0], "", l[1]]; }).concat(work.slice(1));
      // The last step is the headline figure: what to pay next, or what is left.
      if (next) work.push(["Pay by " + X.words(next.iso), "Due by then " + money(Math.round(next.need)) + ", paid by then " + money(next.paid), base.n.payNext]);
      else work.push(["Left to pay", "Advance tax for the year " + money(net) + ", paid so far " + money(have), Math.max(0, left)]);
      base.n.fixed = fixed;
      base.n.skip = skip;
      base.n.due = left;
      if (ics.length) base.n.events = ics.length;
      return Object.assign(base, {
        verdict: verdict, sub: sub, hint: hint, notes: notes, work: work, i234url: link,
        table: { head: ["Due date", "Due by then", "Paid by then", "Still to pay", "Interest, 234C"], rows: rows },
        rows: [["Advance tax for the year", net], ["Paid so far", have], left > 0 ? ["Left to pay", left] : null, fixed ? ["Interest already due", fixed] : null],
        html: ics.length ? '<p class="itax-cal"><button class="btn ghost" type="button" data-itax-ics>Add the due dates to my calendar</button>' +
          '<small>A calendar file with each date and amount, with reminders a week and a day before. It’s made in this browser.</small></p>' : "",
        ics: ics,
        share: T.strip(verdict) + ": my advance tax for " + YEAR + ".",
        csv: [["Due date", "Due by then", "Paid by then", "Still to pay", "Interest, 234C"]].concat(rows.map(function (x) { return x.cells; }))
      });
    }
  });
})();
