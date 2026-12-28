/* TDS for the rest of the year: tax for the year less TDS so far, spread evenly over the months left to March.
   No tax figures of its own. Months left, this month included, from today's date in India: January 3, February 2, March 1;
   April to December, the months to March (April 12, December 4). */
(function () {
  var T = TB.T, M = T.money, R = Math.round;
  var NAMES = ["April", "May", "June", "July", "August", "September", "October", "November", "December", "January", "February", "March"];

  // Months left in the tax year from a YYYY-MM-DD date, this month included.
  function monthsLeft(iso) {
    var m = +String(iso).slice(5, 7);
    return m >= 4 ? 16 - m : 4 - m;
  }
  // "January to March", "March", "April to March".
  function span(left) {
    return left === 1 ? "March" : NAMES[12 - left] + " to March";
  }
  function plural(n, w) { return n + " " + w + (n === 1 ? "" : "s"); }

  // ---- BEGIN round-98 G5: the second route. The year's tax from salary and regime, all of it from TB.tax.compute (static/tax.js).
  var J = TB.jan, EN = '<span lang="en-IN">';
  function fromSalary(v) {
    var old = v.regime === "old";
    return TB.tax.compute({ year: TB.year(), regime: old ? "old" : "new", salary: v.salary, age: v.age || 30, dedOld: old ? v.ded || 0 : 0 }).total;
  }
  function calc(v) {
    if (v.how !== "sal") return rest(v);
    if (!v._given.salary) return { empty: true, emptySub: EN + "Enter your salary for the whole year, and the TDS cut so far.</span>" };
    if (v.salary < 5e4) return { empty: true, emptySub: EN + "Enter your salary for the whole year, not one month.</span>" };
    var tax = fromSalary(v), from = EN + "On a salary of " + M(v.salary) + ", " + (v.regime === "old" ? "old regime" + (v.ded ? ", " + M(v.ded) + " of deductions" : "") : "new regime") + "</span>";
    var left = v._given.months ? v.months : monthsLeft(v._today || TB.todayIST());
    // With no TDS typed after April, "nothing deducted so far" would be a guess that makes every month look too high.
    if (tax && !v._given.tds && left < 12) return {
      verdict: EN + "Your tax for the year is about <em>" + M(tax) + "</em></span>",
      sub: EN + "Now add the TDS cut so far, from your last payslip, to see what each month to March takes. Type 0 if none was cut.</span>",
      rows: [["Tax for the year", tax]], work: [["Tax for the year", from, tax]], n: { tax: tax, left: left, need: 1 },
      share: "I worked out my TDS for the rest of the year."
    };
    var r = rest(Object.assign({}, v, { tax: tax, _given: Object.assign({}, v._given, { tax: true }) }));
    if (r.work) r.work[0][1] = from;
    return r;
  }
  function render(r, v) {
    var sal = v.how === "sal", both = document.getElementById("jp-both");
    J.show(["ask", sal ? "sal" : "tax"].concat(sal && v.regime === "old" ? ["old"] : []));
    both.hidden = !(v._given.tax && v._given.salary);
    if (!both.hidden) both.textContent = sal ? "Using your salary, not the tax typed below." : "Using the tax you typed below, not your salary.";
    if (r.empty && sal && J.en) document.getElementById("tv").textContent = "Enter your salary to see your TDS to March.";
    J.keep(r, v);
  }
  // Figures for the other two January pages, only on a click and only inside this browser (jan-path.js).
  if (J) J.carry(function (slug, v) {
    var sal = v.how === "sal", o = {}, g = v._given;
    if (sal && g.salary) { o[slug === "march-tax-saver" ? "sal" : "salary"] = v.salary; o.regime = v.regime; if (g.age) o.age = v.age; }
    if (slug === "proof-gap-rescue") { if (g.tds && v.tds > 0) o.tds = v.tds; if (g.months) o.months = v.months; }
    return o;
  });
  // ---- END round-98 G5

  function rest(v) {
    if (!v._given.tax) return { empty: true, emptySub: "Enter your tax for the year to see the months left." };
    var tax = v.tax, tds = v.tds || 0, today = v._today || TB.todayIST();
    var given = !!v._given.months, left = given ? v.months : monthsLeft(today);
    if (tax < 0 || tds < 0) return { verdict: "Check your figures", sub: "The tax for the year and the TDS so far can’t be below zero." };
    if (!(left >= 0) || left > 12 || left !== Math.floor(left))
      return { verdict: "Check the months left", sub: "Months left is a whole number from 0 to 12. Leave it blank to count from today’s date in India." };

    var rem = tax - tds, due = Math.max(0, rem), over = Math.max(0, -rem), elapsed = 12 - left;
    var monthly = left && due ? R(due / left) : 0, last = left && due ? due - monthly * (left - 1) : 0;
    // A few rupees over many months: rounding up would leave March below zero (₹5 over 7 months is ₹1 a month and −₹1 in
    // March), so round down and let March take the rest.
    var down = last < 0;
    if (down) { monthly = Math.floor(due / left); last = due - monthly * (left - 1); }
    var avg = elapsed ? R(tds / elapsed) : null;
    var how = given ? plural(left, "month") + " as you entered" : plural(left, "month") + " from today’s date in India (" + today + ")";
    var typical = "Typical; your employer’s payroll may differ.";
    var verdict, sub, hint = "";

    if (!left) {
      verdict = "No months are left in this tax year";
      sub = due ? M(due) + " of tax is still due. It can no longer come out of this year’s salary: pay it yourself before you file your return."
        : over ? "You have paid " + M(over) + " more than the tax for the year. It comes back as a refund when you file your return."
        : "The TDS so far matches the tax for the year.";
    } else if (over) {
      verdict = "No more TDS: you are <em>" + M(over) + "</em> over";
      sub = "TDS so far is more than the tax for the year, so payroll typically deducts nothing more from " + span(left) + ". The " + M(over) +
        " extra comes back as a refund when you file your return. " + typical;
    } else if (!due) {
      verdict = tax ? "No more TDS is needed" : "Nothing to deduct";
      sub = tax ? "The TDS so far already covers the tax for the year, so payroll typically deducts nothing from " + span(left) + ". " + typical
        : "With no tax for the year, there is no TDS to deduct from " + span(left) + ".";
    } else {
      verdict = "About <em>" + M(monthly) + "</em> a month in TDS" + (left > 1 ? ", " + span(left) : " in March");
      sub = "Tax left " + M(due) + " spread evenly over " + plural(left, "month") + (left > 1 && last !== monthly ? ", with " + M(last) + " in March" : "") + ". " + typical;
      if (avg != null) {
        var d = monthly - avg;
        hint = d > 0 ? "<b>More than before:</b> " + M(d) + " a month above your average so far of " + M(avg) + " (" + M(tds) + " over " + plural(elapsed, "month") + ")."
          : d < 0 ? "<b>Less than before:</b> " + M(-d) + " a month below your average so far of " + M(avg) + " (" + M(tds) + " over " + plural(elapsed, "month") + ")."
          : "The same as your average so far of " + M(avg) + " a month.";
      }
    }
    if (over && left) hint = "Your employer may still deduct if its own figure for the year is higher. If you think it is too high, ask payroll for its working.";

    var rows = [["Tax for the year", tax], ["TDS deducted so far", tds], [over ? "Paid over the tax for the year" : "Tax left", over ? over : due],
      ["Months left", plural(left, "month")]];
    if (left) rows.push(["TDS each month from now", monthly]);
    if (left > 1 && last !== monthly) rows.push(["In March, with the rupees left over", last]);
    if (avg != null) rows.push(["Average a month so far", avg]);
    if (over) rows.push(["Refund when you file, on these figures", over]);

    var work = [["Tax for the year", "As you entered", tax], ["Less TDS so far", "", tds],
      [over ? "Paid over" : "Tax left", over ? "TDS so far minus the tax for the year" : "Tax for the year minus TDS so far", over || due],
      ["Months left", how, plural(left, "month")]];
    if (left && due) work.push(["Each month", M(due) + " ÷ " + left + (down ? ", rounded down so March is not below zero" : ", rounded to the nearest rupee"), monthly]);
    if (left > 1 && last !== monthly) work.push(["March", M(due) + " − " + M(monthly) + " × " + (left - 1), last]);
    if (avg != null) work.push(["Average so far", M(tds) + " ÷ " + plural(elapsed, "month"), avg]);

    return {
      verdict: verdict, sub: sub, hint: hint,
      cmp: left && avg != null && !over ? [
        { label: "Average a month so far", value: avg, bar: Math.max(avg, monthly) ? avg / Math.max(avg, monthly) : 0 },
        { label: "Each month from now", value: monthly, bar: Math.max(avg, monthly) ? monthly / Math.max(avg, monthly) : 0, win: monthly <= avg }
      ] : null,
      rows: rows, work: work,
      notes: ["Information, not advice. The even spread is the usual payroll method; your employer works the final TDS from its own records, "
        + "the proofs it accepted and any bonus.", "Months left, this month included: January 3, February 2, March 1; April to December, the months to March. "
        + "Rounded to the nearest rupee; the last month takes what is left over."],
      n: { tax: tax, tds: tds, rem: due, over: over, left: left, monthly: monthly, last: last, avg: avg == null ? -1 : avg, elapsed: elapsed },
      share: left && due ? "My TDS for " + span(left) + ": about " + M(monthly) + " a month." : "I worked out my TDS for the rest of the year.",
      csv: [["Item", "Amount"]].concat(rows)
    };
  }

  TB.tdsRest = { monthsLeft: monthsLeft, span: span };
  TB.tool({ calc: calc, render: render });
})();
