/* Salary TDS with Form 122 (rule 204(1) of the Income-tax Rules, 2026; section 392(4) of the Income-tax Act, 2025).
   Without the form the employer works on salary alone. With it, the year's tax counts the house property loss and other
   income, and the TDS and TCS taken elsewhere come off. Section 392(4)(b): only the loss and those credits can lower salary
   TDS; other income can only raise it. The loss in each regime is TB.tax.compute's (old regime up to TB.tax.L.hpLoss; new
   regime none), as on t/rent-let.js and t/allow-home.js. What is left is spread evenly over the months to March, as on
   t/tds-rest.js. No tax figures of its own. */
(function () {
  var T = TB.T, M = T.money, R = Math.round, L = TB.tax.L;
  var NAMES = ["April", "May", "June", "July", "August", "September", "October", "November", "December", "January", "February", "March"];

  function monthsLeft(iso) {
    var m = +String(iso).slice(5, 7);
    return m >= 4 ? 16 - m : 4 - m;
  }
  function span(left) { return left === 1 ? "March" : NAMES[12 - left] + " to March"; }
  function plural(n, w) { return n + " " + w + (n === 1 ? "" : "s"); }
  // Spread what is left evenly, rounded to the rupee; the last month takes the rest (rounded down if rounding up would
  // leave it below zero).
  function spread(due, left) {
    if (!left || !due) return { monthly: 0, last: 0 };
    var m = R(due / left), last = due - m * (left - 1);
    if (last < 0) { m = Math.floor(due / left); last = due - m * (left - 1); }
    return { monthly: m, last: last };
  }

  function calc(v) {
    if (!v._given.salary) return { empty: true, emptySub: "Enter your salary for the year to start." };
    var rg = v.regime === "old" ? "old" : "new", sal = v.salary, ded = v.ded || 0, tds = v.tds || 0;
    var oth = v.other || 0, loss = v.hploss || 0, cr = v.credits || 0, age = v.age || 0;
    var today = v._today || TB.todayIST(), given = !!v._given.months, left = given ? v.months : monthsLeft(today);
    if ([sal, ded, tds, oth, loss, cr, age].some(function (x) { return x < 0; }))
      return { verdict: "Check your figures", sub: "Type each amount as a plain figure, not below zero. Type the house property loss as a positive amount." };
    if (!(left >= 0) || left > 12 || left !== Math.floor(left))
      return { verdict: "Check the months left", sub: "Months left is a whole number from 0 to 12. Leave it blank to count from today’s date in India." };

    var base = { regime: rg, salary: sal, ded: ded, age: age };
    var A = TB.tax.compute(base);                                            // what the employer sees without Form 122
    var B = TB.tax.compute({ regime: rg, salary: sal, ded: ded, age: age, hp: -loss, other: oth });   // with it
    var lossUsed = loss ? (rg === "old" ? Math.min(loss, L.hpLoss) : 0) : 0, lossCf = rg === "old" ? loss - lossUsed : 0;
    var tNo = A.total, tYes = Math.max(0, B.total - cr);
    var dNo = Math.max(0, tNo - tds), dYes = Math.max(0, tYes - tds);
    var sNo = spread(dNo, left), sYes = spread(dYes, left);
    var balNo = B.total - cr - tds - dNo, balYes = B.total - cr - tds - dYes;   // + to pay when you file, − refund
    var keep = dNo - dYes;
    var nothing = !oth && !loss && !cr;
    var verdict, sub, hint = "";
    var when = left ? span(left) : "";
    var bal = function (b) { return b > 0 ? M(b) + " to pay when you file" : b < 0 ? M(-b) + " back as a refund when you file" : "nothing to settle when you file"; };

    if (nothing) {
      verdict = "Nothing to give on Form 122";
      sub = "Enter other income, a house property loss or TDS and TCS from elsewhere to see what Form 122 changes.";
    } else if (!left) {
      verdict = "No months are left for payroll to use Form 122";
      sub = "Everything is settled in your return: on these figures, " + bal(balNo) + ".";
    } else if (keep > 0) {
      verdict = "Give Form 122 and keep <em>" + M(keep) + "</em> more in your pay, " + when;
      sub = "TDS of about " + M(sYes.monthly) + " a month instead of " + M(sNo.monthly) + ". Without it, " + bal(balNo) + "; with it, " + bal(balYes) + ".";
    } else if (keep < 0) {
      verdict = "Form 122 raises your TDS by <em>" + M(-keep) + "</em>, " + when;
      sub = "About " + M(sYes.monthly) + " a month instead of " + M(sNo.monthly) + ". The tax on your other income is more than the credits, so it is due anyway: "
        + "without the form, " + bal(balNo) + "; with it, " + bal(balYes) + ".";
    } else {
      verdict = "Form 122 doesn’t change your TDS " + (left > 1 ? when : "in March");
      sub = (tds >= tNo && tds >= tYes ? "The TDS so far already covers the year’s tax either way. " : "") + "On these figures, " + bal(balYes) + ".";
    }

    if (loss && rg === "new")
      hint = "<b>The loss doesn’t count in the new regime.</b> A house property loss can’t reduce your salary or other income in the new regime, so the "
        + M(loss) + " lowers neither your tax nor your TDS. The interest on a let-out home still comes off its rent; a loss left over is lost. "
        + "In the old regime up to " + T.lakh(L.hpLoss) + " of it would come off.";
    else if (lossCf)
      hint = "<b>Only " + M(lossUsed) + " of the loss counts this year.</b> In the old regime up to " + T.lakh(L.hpLoss) + " of a house property loss comes off your "
        + "salary and other income. The other " + M(lossCf) + " carries forward for 8 years, against house property income only, if you file on time.";
    else if (keep < 0)
      hint = "<b>Why give it anyway?</b> Tax on other income not covered by TDS is due by advance tax or when you file, with interest if it was paid late. "
        + "Having it deducted from your pay settles it as you go.";
    else if (tds > tYes && left)
      hint = "TDS so far is already more than the year’s tax with Form 122, so payroll typically deducts nothing more. The " + M(tds - tYes) + " extra comes back as a refund when you file.";

    var wsRows = [
      ["(a) Salary from another employer this year", "Not worked out here", "If you changed jobs, see the two employers calculator"],
      ["(b) Loss from house property", loss, loss ? (rg === "old" ? "Counts up to " + T.lakh(L.hpLoss) + ". Lender’s name, address and PAN on Form 124" : "Doesn’t lower TDS in the new regime") : "None entered"],
      ["(c) Income under other heads", oth, oth ? "Interest, rent, dividends. Not a loss under any other head" : "None entered"],
      ["(d) TDS and TCS taken elsewhere", cr, cr ? "From Form 26AS or your AIS; keep the certificates" : "None entered"]
    ];
    var rows = [
      ["Tax for the year on salary alone", tNo],
      ["Tax for the year with Form 122", B.total],
      cr ? ["Less TDS and TCS from elsewhere", -cr] : null,
      ["TDS the employer needs for the year, with Form 122", tYes],
      ["TDS deducted so far", tds],
      ["Months left", plural(left, "month")],
      left ? ["TDS each month without Form 122", sNo.monthly] : null,
      left ? ["TDS each month with Form 122", sYes.monthly] : null,
      left ? [keep >= 0 ? "You keep, " + when : "Extra TDS, " + when, Math.abs(keep)] : null,
      ["When you file, without Form 122", balNo > 0 ? M(balNo) + " to pay" : balNo < 0 ? M(-balNo) + " refund" : "Nothing"],
      ["When you file, with Form 122", balYes > 0 ? M(balYes) + " to pay" : balYes < 0 ? M(-balYes) + " refund" : "Nothing"]
    ];
    var how = given ? plural(left, "month") + " as you entered" : plural(left, "month") + " from today’s date in India (" + today + ")";
    var work = [["Without Form 122", "Tax on salary alone, " + rg + " regime", tNo]];
    A.lines.forEach(function (l) { work.push(["", l[0], l[1]]); });
    work.push(["With Form 122", "Tax with the loss and other income", B.total]);
    B.lines.forEach(function (l) { work.push(["", l[0], l[1]]); });
    if (cr) work.push(["Less TDS and TCS from elsewhere", "Section 392(4)(a)(v)", -cr]);
    work.push(["TDS needed for the year", "Not below zero", tYes], ["Less TDS so far", "", -tds], ["Months left", how, plural(left, "month")]);
    if (left) work.push(["Each month without", M(dNo) + " ÷ " + left, sNo.monthly], ["Each month with", M(dYes) + " ÷ " + left, sYes.monthly]);

    return {
      verdict: verdict, sub: sub, hint: hint,
      cmp: left && !nothing ? [
        { label: "Without Form 122", value: sNo.monthly, rows: [["To March", dNo]], win: sNo.monthly < sYes.monthly },
        { label: "With Form 122", value: sYes.monthly, rows: [["To March", dYes]], win: sYes.monthly < sNo.monthly }
      ] : null,
      rows: rows,
      table: { head: ["Form 122 worksheet (rule 204(1))", "Amount", "Note"], rows: wsRows },
      work: work,
      notes: ["Information, not advice. Section 392(4)(b) of the Income-tax Act, 2025: salary TDS is reduced only for a house property loss and TDS or TCS "
        + "taken elsewhere. A loss under any other head can’t go on Form 122.",
        "The even spread is the usual payroll method; your employer works the final TDS from its own records and the proofs it accepts. "
        + "Special-rate income such as capital gains is left out."],
      n: { tNo: tNo, tAll: B.total, tYes: tYes, dNo: dNo, dYes: dYes, mNo: sNo.monthly, mYes: sYes.monthly, lastNo: sNo.last, lastYes: sYes.last,
        keep: keep, balNo: balNo, balYes: balYes, lossUsed: lossUsed, lossCf: lossCf, left: left },
      share: left && keep > 0 ? "Form 122 lowers my TDS by " + M(keep) + ", " + when + "." : "I checked what Form 122 does to my salary TDS.",
      csv: [["Item", "Amount"]].concat(rows.filter(Boolean)).concat([["", ""], ["Form 122 worksheet", "Amount", "Note"]]).concat(wsRows)
    };
  }

  TB.tool({ calc: calc });
})();
