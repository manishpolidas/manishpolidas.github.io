/* Two employers in one year: the tax on the combined salary, the TDS that fell short, and the interest if it is not paid in time. */
(function () {
  var T = TB.T, S = TB.struct, money = T.money;
  var K = function (n) { return Math.round(n); };
  var MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];

  var I = TB.itax, YEAR = "2026-27", PL = I.plan(YEAR);   // advance tax dates and interest rules: itax-lib.js
  var DUE = "2027-07-31";   // due date of the return for salaried people

  function taxOn(v, rg, sal, share) {
    var o = { regime: rg, salary: Math.max(0, sal - (rg === "old" ? v.exempt * share : 0)), other: v.other * share };
    if (rg === "old") o.dedOld = v.ded * share;
    return TB.tax.compute(o);
  }

  function parts(iso) { var a = iso.split("-"); return { y: +a[0], m: +a[1], d: +a[2] }; }

  // Interest if the whole shortfall B is paid on one day: sections 234C and 234B (now 425 and 424), and 234A (now 423),
  // worked by TB.itax as on the interest calculator: each shortfall rounded down to ₹100, 1% a month or part of one.
  function interest(B, iso, applies) {
    var out = { c: 0, b: 0, a: 0, months: 0 };
    if (!applies || B <= 0) return out;
    var paid = [0, 0, 0, 0, 0];
    if (iso <= PL.last) {
      // Advance tax: the first window the payment falls in (by 15 June ... 16 to 31 March).
      var k = 0;
      while (k < 4 && iso > PL.all[k].iso) k++;
      paid[k] = B;
    }
    out.c = I.i234c({ year: YEAR, due: B, paid: paid }).total;
    if (iso > PL.last) {
      var b = I.i234b({ year: YEAR, assessed: B, adv: 0, sat: B, satDate: iso, end: iso });
      out.b = b.total;
      out.months = b.parts.length ? b.parts[0].months : 0;
      out.a = I.i234a({ tax: B, due: DUE, filed: iso }).total;
    }
    return out;
  }

  function dateWords(iso) { var p = parts(iso); return p.d + " " + MONTHS[p.m - 1] + " " + p.y; }

  // ---- BEGIN round-107 H28: "the year is over". The box for months still to come goes (unless it holds a value: then it stays, and says
  // it is not used), the hints of the second employer's boxes ask for final figures, and the steps leave out what is too late.
  function en(s) { return '<span lang="en-IN">' + s + "</span>"; }
  var HINTS = { sal2: "Gross salary for April 2026 to March 2027, from its Form 130 (the old Form 16) or your March payslip",
    tds2: "For the whole year, from its Form 130 or Form 26AS", left: "Not used: you said the year is over" }, first = {};
  function yearOver(over) {
    Object.keys(HINTS).forEach(function (id) {
      var el = document.getElementById(id), box = el && el.closest(".fld"), s = box && box.querySelector("label small");
      if (!s) return;
      if (first[id] == null) first[id] = s.innerHTML;
      s.innerHTML = over ? en(HINTS[id]) : first[id];
      if (id === "left") box.hidden = over && !el.value.trim();
    });
  }
  // ---- END round-107 H28

  TB.tool({
    render: function (r, v) { yearOver(v.over === "yes"); },   // round-107 H28
    calc: function (v) {
      var over = v.over === "yes", left = over ? 0 : v.left;   // round-107 H28
      var rg = v.regime === "old" ? "old" : "new";
      if (over && (!v.sal1 || !v.sal2)) return { empty: true, emptySub: en("Enter the salary from each employer, as on its Form 130.") };
      if (!v.sal1 || !v.sal2) return { empty: true, emptySub: "Enter the salary from both employers for the year. Include the months still to come from the new one." };
      var sal = v.sal1 + v.sal2, s1 = v.sal1 / sal, s2 = v.sal2 / sal;
      var r = taxOn(v, rg, sal, 1);
      var tds = v.tds1 + v.tds2;
      var short = r.total - tds, B = Math.max(0, short);
      var t1 = taxOn(v, rg, v.sal1, s1), t2 = taxOn(v, rg, v.sal2, s2), sep = t1.total + t2.total;
      var pay = /^\d{4}-\d{2}-\d{2}$/.test(v.pay || "") ? v.pay : DUE;
      var applies = B >= 10000 && !v.senior;
      var it = interest(B, pay, applies), ti = K(it.c + it.b + it.a);

      var std = rg === "new" ? S.STD["new"] : S.STD.old, lost = Math.min(std, v.sal1) + Math.min(std, v.sal2) - Math.min(std, sal);
      var verdict, sub;
      if (short > 0) {
        verdict = "Your TDS falls short by <em>" + money(short) + "</em>";
        sub = "Your tax for the year is " + money(r.total) + " and your two employers deducted " + money(tds) + ". You owe the difference when you file, or earlier to avoid interest.";
      } else if (short < 0) {
        verdict = "Your TDS covers your tax, with <em>" + money(-short) + "</em> to come back";
        sub = "Your tax is " + money(r.total) + " and " + money(tds) + " was deducted. File your return to claim the refund.";
      } else {
        verdict = "Your TDS matches your tax of <em>" + money(r.total) + "</em>";
        sub = "Nothing more to pay.";
      }

      var why = [];
      if (rg === "new") {
        why.push("Each employer gave you its own ₹75,000 standard deduction; you get it once, so " + money(lost) + " of income was left untaxed in TDS.");
        if (sep < r.total) why.push("Each also applied the zero-tax slabs and the rebate to its own pay alone. Together the two TDS amounts would be " + money(sep) + " against a true " + money(r.total) + ".");
      } else {
        why.push("Each employer gave you a ₹50,000 standard deduction; you get it once, so " + money(lost) + " of income was left untaxed in TDS.");
        if (sep < r.total) why.push("Each also gave you the ₹2.5 lakh tax-free slab and the lower slabs separately. Together the two TDS amounts would be about " + money(sep) + " against a true " + money(r.total) + ".");
      }

      var todo = [];
      if (B > 0) {
        if (over) todo.push(en("<b>Pay the gap yourself.</b> The year is over, so it can no longer come out of that year’s salary. Pay the " + money(B) + " as self-assessment tax on the e-filing portal before you file."));
        else todo.push("<b>Tell the new employer now.</b> Give it Form 122 with your old salary and the TDS the old employer deducted, with Form 130 from the old employer. It then deducts tax on the whole year’s pay" +
          (left > 0 ? ": about " + money(Math.ceil(B / left)) + " a month over the " + left + " month" + (left === 1 ? "" : "s") + " left" : "") + ".");
        if (!over) todo.push("<b>Or pay it yourself.</b> Pay the " + money(B) + " as advance tax on the e-filing portal by an instalment date, or as self-assessment tax before you file.");
        if (over && applies) todo.push(en("<b>Pay soon.</b> Interest of 1% a month is added for each month, or part of one, that you wait. Paying on " + dateWords(pay) + " costs about " + money(ti) + "."));
        else if (applies) todo.push("<b>Pay early.</b> With " + money(B) + " due after TDS, advance tax applies, and interest of 1% a month runs on what you leave unpaid. Paying on " + dateWords(pay) + " costs about " + money(ti) + ".");
        else if (v.senior) todo.push("<b>No advance tax for you.</b> A resident aged 60 or over with no business income pays no advance tax, so no interest runs before the due date. Pay the balance before you file.");
        else todo.push("<b>No interest while the shortfall is under ₹10,000.</b> Advance tax applies only when tax after TDS is ₹10,000 or more. Pay it before you file by " + dateWords(DUE) + ".");
        // round-107: section 423(1) of the 2025 Act is not tied to advance tax, so it reaches these two cases as well. Not in the sums here.
        if (!applies && pay > DUE) todo.push(en("<b>Filing late?</b> If your return goes in after " + dateWords(DUE) + ", interest of 1% a month (section 423, old 234A) runs on tax still unpaid, whatever your age and however small the gap. It is not in the figures here."));
        todo.push("<b>When you file,</b> claim both employers’ TDS from Form 130, AIS and Form 26AS, and the standard deduction once.");
      } else {
        todo.push("Check that both employers’ TDS appears in your AIS and Form 26AS before you file, and claim the standard deduction once.");
      }

      var dates = [["2026-12-15", "15 December 2026"], ["2027-03-15", "15 March 2027"], ["2027-03-31", "31 March 2027"], [DUE, "31 July 2027, the due date"]];
      if (over) dates = [["2027-04-30", "30 April 2027"], ["2027-05-31", "31 May 2027"], ["2027-06-30", "30 June 2027"], dates[3]];   // round-107 H28
      if (v.pay && !dates.some(function (x) { return x[0] === pay; })) dates.push([pay, dateWords(pay)]);
      var ptab = null;
      if (applies) {
        ptab = { head: ["If you pay the shortfall on", "Interest", "Total to pay"], rows: dates.map(function (x) {
          var q = interest(B, x[0], true), tot = K(q.a + q.b + q.c);
          return { cls: x[0] === pay ? "hi" : "", cells: [x[1], tot, B + tot] };
        }) };
      }

      var rows = [
        ["Salary from both employers", sal],
        ["Tax on the combined pay", r.total],
        ["TDS by employer 1", v.tds1],
        ["TDS by employer 2", v.tds2],
        [short >= 0 ? "Shortfall" : "Extra TDS to be refunded", Math.abs(short)]
      ];
      if (applies) rows.push(["Interest if you pay on " + dateWords(pay), ti]);

      var work = [
        ["Salary from both employers", "Added together: the tax is worked out on the whole year’s income", sal],
        rg === "old" && v.exempt ? ["Less HRA, LTA and other exemptions", "Old regime", -Math.min(v.exempt, sal)] : null
      ].filter(Boolean);
      r.lines.forEach(function (l) { if (l[0] !== "Salary") work.push([l[0], "", l[1]]); });
      work.push(["Less TDS by employer 1", "", -v.tds1], ["Less TDS by employer 2", "", -v.tds2], [short >= 0 ? "Shortfall" : "Extra TDS to be refunded", "", Math.abs(short)]);
      if (applies) {
        work.push(["Interest under 234C (now 425)", "1% a month on the part of each advance-tax instalment that was missed, rounded down to ₹100", K(it.c)]);
        if (it.b) work.push(["Interest under 234B (now 424)", it.months + " month" + (it.months === 1 ? "" : "s") + " at 1% from 1 April 2027", K(it.b)]);
        if (it.a) work.push(["Interest under 234A (now 423)", "1% a month from the due date, 31 July 2027", K(it.a)]);
      }

      return {
        verdict: verdict, sub: sub,
        cmp: [{ label: "Tax for the year", value: r.total, win: false }, { label: "TDS deducted", value: tds, win: short <= 0, rows: [["Employer 1", v.tds1], ["Employer 2", v.tds2]] }],
        rows: rows, table: ptab, hint: why.join(" "),
        html: "<ol class=\"struct-todo\">" + todo.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ol>",
        work: work,
        notes: ["Interest is estimated for one payment on the date shown, with nothing paid before. Advance tax or self-assessment tax you have already paid should come off the shortfall first."],
        n: { total: r.total, tds: tds, shortfall: short, sep: sep, lost: lost, int234B: it.b, int234C: it.c, int234A: it.a, interest: ti, months: it.months, perMonth: left > 0 && B > 0 ? Math.ceil(B / left) : 0, applies: applies ? 1 : 0 },
        csv: [["Item", "Amount"]].concat(rows.map(function (x) { return [x[0], x[1]]; })),
        share: "Changed jobs this year: my TDS falls short by " + money(Math.max(0, short)) + " against a tax of " + money(r.total) + "."
      };
    }
  });
})();
