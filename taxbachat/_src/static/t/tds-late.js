/* TDS late interest and late fee. Section 398(3)(a) of the Income-tax Act, 2025 (old 201(1A)): 1% a month or part of a month from
   the date TDS was deductible to the date it was deducted, and 1.5% from the date it was deducted to the date it was paid, when it
   was paid after the deposit due date. Section 427 (old 234E): a fee of so much a day while a statement is late, up to the tax
   deductible. The rates come from the page data (tools/tds_late.py RATES); the dates from rules 218 and 219 of the Rules, 2026.
   Months are counted two ways, since the text does not say which month it means: each calendar month touched, or months from the
   start date. Dates are "YYYY-MM-DD" strings throughout. */
(function () {
  var T = TB.T, M = T.money;
  var D = (T.data() || {}).r || {};
  var R1 = D.late_deduct, R15 = D.late_pay, FEE = D.fee_day, START = D.start || "2026-04-01";
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var p2 = function (n) { return (n < 10 ? "0" : "") + n; };
  var ok = function (s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || "")); if (!m) return false;
    var d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
    return d.getUTCFullYear() === +m[1] && d.getUTCMonth() === +m[2] - 1 && d.getUTCDate() === +m[3] && +m[1] >= 1990 && +m[1] <= 2200;
  };
  var words = function (iso) { var m = iso.split("-"); return +m[2] + " " + MON[+m[1] - 1] + " " + m[0]; };
  var dayNo = function (iso) { var m = iso.split("-"); return Math.round(Date.UTC(+m[0], +m[1] - 1, +m[2]) / 864e5); };
  var iso = function (dn) { var d = new Date(dn * 864e5); return d.getUTCFullYear() + "-" + p2(d.getUTCMonth() + 1) + "-" + p2(d.getUTCDate()); };
  var lastDay = function (y, m) { return new Date(Date.UTC(y, m, 0)).getUTCDate(); };   // m is 1-12
  // The same date n months on; the 31st becomes the month's last day (31 January + 1 month = 28 or 29 February).
  function addMonths(s, n) {
    var y = +s.slice(0, 4), m = +s.slice(5, 7) - 1 + n, d = +s.slice(8, 10);
    y += Math.floor(m / 12); m = ((m % 12) + 12) % 12;
    return y + "-" + p2(m + 1) + "-" + p2(Math.min(d, lastDay(y, m + 1)));
  }
  // Months, part of a month counting as a whole one, from `from` to `to`. None if `to` is not after `from`.
  //   cal:  every calendar month the period touches (31 May to 1 June is 2)
  //   date: months counted from the start date (15 May to 15 June is 1, to 16 June is 2; 31 May to 1 June is 1)
  function months(from, to, how) {
    if (!(to > from)) return 0;
    if (how === "date") { var n = 1; while (addMonths(from, n) < to) n++; return n; }
    return (+to.slice(0, 4) - +from.slice(0, 4)) * 12 + (+to.slice(5, 7) - +from.slice(5, 7)) + 1;
  }
  // Deposit due date for TDS deducted on `d` (rule 218): Form 141 cases, 30 days from the end of the month (218(3)); otherwise the
  // 7th of the next month, or 30 April for March (218(2)).
  function depositDue(d, form) {
    var y = +d.slice(0, 4), m = +d.slice(5, 7);
    if (form === "141") return iso(dayNo(y + "-" + p2(m) + "-" + p2(lastDay(y, m))) + 30);
    if (m === 3) return y + "-04-30";
    return (m === 12 ? y + 1 : y) + "-" + p2(m === 12 ? 1 : m + 1) + "-07";
  }
  // Statement due date for TDS deducted (or due) on `d` (rule 219): Form 141 as the deposit; quarterly forms 31 July, 31 October,
  // 31 January, 31 May.
  function statementDue(d, form) {
    if (form === "141") return depositDue(d, form);
    var y = +d.slice(0, 4), m = +d.slice(5, 7);
    return m >= 4 && m <= 6 ? y + "-07-31" : m >= 7 && m <= 9 ? y + "-10-31" : m >= 10 ? (y + 1) + "-01-31" : y + "-05-31";
  }
  var mo = function (n) { return n + (n === 1 ? " month" : " months"); };
  var dy = function (n) { return n + (n === 1 ? " day" : " days"); };
  var pc = function (r) { return T.pct(r); };

  // The whole sum for one set of inputs and one way of counting months.
  function work(o, how) {
    var r = { mA: 0, mB: 0, intA: 0, intB: 0 };
    if (o.st !== "time") {
      r.endA = o.st === "late" ? o.ded : (o.payee || o.paid);
      r.mA = months(o.due, r.endA, how);
      r.intA = Math.round(o.amt * R1 * r.mA);
    }
    if (o.ded && o.paid > o.depDue) {
      r.mB = months(o.ded, o.paid, how);
      r.intB = Math.round(o.amt * R15 * r.mB);
    }
    return r;
  }

  function calc(v) {
    var amt = v.amt, st = v.st === "time" || v.st === "none" ? v.st : "late", form = /^(140|138|144|141)$/.test(v.form) ? v.form : "140";
    var how = v.mc === "date" ? "date" : "cal", other = how === "date" ? "cal" : "date";
    if (!(R1 > 0 && R15 > 0 && FEE > 0)) return { empty: true, emptySub: "The rates did not load. Reload the page." };
    if (!v._given.amt || !amt) return { empty: true, emptySub: "Enter the TDS amount and the date it should have been deducted." };
    if (amt < 0) return { empty: true, emptySub: "The TDS amount can’t be below zero." };
    if (!ok(v.due_on)) return { empty: true, emptySub: "Enter the date the TDS should have been deducted: the date you paid or credited the amount, whichever came first." };
    var due = v.due_on;
    if (due < START) return { empty: true, emptySub: "This works under the Income-tax Act, 2025, for TDS due from " + words(START) + ". Where the payment or credit was on or before 31 March 2026, the 1961 Act applies (sections 201(1A) and 234E)." };
    var ded = st === "time" ? due : st === "late" ? (ok(v.ded_on) ? v.ded_on : "") : "";
    if (st === "late" && !ded) return { empty: true, emptySub: "Enter the date you actually deducted the TDS, or choose “Yes, on time” or “No, not deducted”." };
    if (ded && ded < due) return { empty: true, emptySub: "The date you deducted can’t be before the date it should have been deducted. If you deducted early, choose “Yes, on time”." };
    if (!ok(v.paid_on)) return { empty: true, emptySub: "Enter the date you deposited the TDS, or the day you plan to." };
    var paid = v.paid_on;
    if (ded && paid < ded) return { empty: true, emptySub: "The deposit date can’t be before the date you deducted the TDS." };
    if (!ded && paid < due) return { empty: true, emptySub: "The deposit date can’t be before the date the TDS should have been deducted." };
    var payee = st === "none" && ok(v.payee) && v.payee >= due && v.payee < paid ? v.payee : "";

    var base = ded || due, depDue = depositDue(base, form);
    var given = ok(v.ret_due), retDue = given ? v.ret_due : statementDue(base, form);
    var filed = ok(v.filed) ? v.filed : "";
    var whole = v._given.whole && v.whole > 0 ? v.whole : 0, cap = Math.max(amt, whole);

    var o = { amt: amt, st: st, due: due, ded: ded, paid: paid, payee: payee, depDue: depDue };
    var w = work(o, how), alt = work(o, other);
    var days = filed ? Math.max(0, dayNo(filed) - dayNo(retDue)) : 0, feeRaw = days * FEE, fee = Math.min(feeRaw, cap);
    var total = w.intA + w.intB + fee, altTotal = alt.intA + alt.intB + fee;
    var label = how === "cal" ? "calendar months touched" : "months from the start date";
    var lateFiled = filed && filed > retDue, monthAfter = addMonths(retDue, 1);

    // How we worked it out.
    var wk = [["TDS amount", "As you entered", amt], ["Should have been deducted on", "The date of payment or credit, whichever came first", words(due)]];
    if (st === "time") wk.push(["Interest for deducting late, 398(3)(a)(i), old 201(1A)", "Deducted on time, so nothing is charged", 0]);
    else wk.push(["Interest for " + (st === "late" ? "deducting late" : "not deducting") + ", 398(3)(a)(i), old 201(1A)",
      words(due) + " to " + words(w.endA) + (st === "none" ? (payee ? ", the date of the payee’s return (398(3)(c))" : ", the date you deposited it") : ", the date you deducted it") +
      ": " + mo(w.mA) + " (" + label + "). " + M(amt) + " × " + pc(R1) + " × " + w.mA, w.intA]);
    wk.push(["Deposit due date", (form === "141" ? "30 days from the end of the month" : +base.slice(5, 7) === 3 ? "30 April, for March" : "The 7th of the next month") +
      (st === "none" ? " after the TDS fell due (rule 218)" : " after you deducted it (rule 218)"), words(depDue)]);
    if (st === "none") wk.push(["Interest for depositing late, 398(3)(a)(ii)", "Nothing was deducted, so this part does not apply", 0]);
    else if (paid <= depDue) wk.push(["Interest for depositing late, 398(3)(a)(ii)", "Deposited on " + words(paid) + ", by the due date, so nothing is charged", 0]);
    else wk.push(["Interest for depositing late, 398(3)(a)(ii), old 201(1A)", "Deposited on " + words(paid) + ", after the due date, so interest runs from the date of deduction, " +
      words(ded) + ": " + mo(w.mB) + " (" + label + "). " + M(amt) + " × " + pc(R15) + " × " + w.mB, w.intB]);
    wk.push(["Statement due date", given ? "As you entered" : form === "141" ? "Form 141: 30 days from the end of the month (rule 219(5))" :
      "Form " + form + ": the quarter’s due date (rule 219(4))", words(retDue)]);
    if (!filed) wk.push(["Late fee, section 427, old 234E", "Enter the date you filed or plan to file to work it out", 0]);
    else if (!days) wk.push(["Late fee, section 427, old 234E", "Filed on " + words(filed) + ", by the due date, so no fee", 0]);
    else wk.push(["Late fee, section 427, old 234E", words(retDue) + " to " + words(filed) + ": " + dy(days) + " × " + M(FEE) + " = " + M(feeRaw) +
      (feeRaw > cap ? ", capped at the tax deductible, " + M(cap) : ", under the cap of " + M(cap)), fee]);
    wk.push(["Interest and fee in all", "", total]);

    var notes = [];
    if (alt.intA + alt.intB !== w.intA + w.intB)
      notes.push("<b>The other way of counting.</b> With " + (other === "cal" ? "calendar months" : "months counted from the start date") + ", the interest is " +
        M(alt.intA + alt.intB) + " instead of " + M(w.intA + w.intB) + " (" + (alt.mA ? mo(alt.mA) + " at " + pc(R1) : "") + (alt.mA && alt.mB ? ", " : "") +
        (alt.mB ? mo(alt.mB) + " at " + pc(R15) : "") + "), " + M(altTotal) + " in all. The Act does not say which month it means.");
    if ((w.intA || w.intB) && amt % 100) {
      var a100 = Math.floor(amt / 100) * 100, r100 = Math.round(a100 * R1 * w.mA) + (w.mB ? Math.round(a100 * R15 * w.mB) : 0);
      notes.push("If the TDS is rounded down to " + M(a100) + " first (rule 269(c), not confirmed for TDS interest), the interest is " + M(r100) + ".");
    }
    if (st === "none") notes.push(payee ? "The 1% runs to the payee’s return only if you are not treated as in default: the payee included the income, paid the tax, and an accountant certifies it in Form 149 (section 398(2))."
      : "The Act runs the 1% to the date the tax “is deducted”. Where it never was, we count to the date you deposit it. That reading is not confirmed; if the payee has filed and paid, see the optional box for the payee’s return.");
    if (st === "late" && !given) notes.push("The deposit and statement dates follow " + MON[+ded.slice(5, 7) - 1] + ", the month you deducted. If your statement for that payment was due on another date, enter it.");
    if (st === "none" && !given) notes.push("The statement date follows the month the TDS fell due. If your statement for it was due on another date, enter it.");
    if (whole && whole < amt) notes.push("The TDS in the whole statement can’t be less than this TDS, so the cap is " + M(amt) + ".");

    var hint = "";
    if (lateFiled && filed > monthAfter) hint = "<b>Penalty risk.</b> Filed more than a month after " + words(retDue) + ", so the Assessing Officer may also impose a penalty of ₹10,000 to ₹1,00,000 (section 461, old 271H).";
    else if (lateFiled) hint = "<b>No penalty for the delay</b> if the TDS, the fee and the interest are paid before you file, and you file by " + words(monthAfter) + " (section 461(2)).";
    else if (!filed && (w.intA || w.intB)) hint = "Pay the interest before you file the statement (section 398(3)(b)). Add the filing date to see any late fee.";
    else if (!total) hint = "No interest or fee on these dates.";

    var n = { total: total, intA: w.intA, intB: w.intB, fee: fee, mA: w.mA, mB: w.mB, days: days, altTotal: altTotal, altA: alt.intA, altB: alt.intB };
    var parts = [w.intA ? M(w.intA) + " for " + (st === "none" ? "not deducting" : "deducting late") : "", w.intB ? M(w.intB) + " for depositing late" : "",
      fee ? M(fee) + " late fee" : ""].filter(Boolean);
    return {
      verdict: total ? "Interest and fee: <em>" + M(total) + "</em>" : "No interest or fee <em>on these dates</em>",
      sub: parts.length ? parts.join(", ").replace(/, ([^,]*)$/, " and $1") + ". Months counted as " + label + "." : "TDS deducted and deposited on time" + (filed ? " and the statement filed by its due date." : "."),
      hint: hint,
      cmp: [
        { label: "Deducting late, 1% a month", value: w.intA, rows: [["Months", String(w.mA)]] },
        { label: "Depositing late, 1.5% a month", value: w.intB, rows: [["Months", String(w.mB)]] },
        { label: "Late statement fee", value: fee, rows: [["Days late", filed ? String(days) : "Not entered"]] }
      ],
      rows: [["Deposit was due by", words(depDue)], ["Statement was due by", words(retDue)], ["Total", total]],
      work: wk, notes: notes, n: n,
      csv: [["Step", "How", "Amount"]].concat(wk.map(function (x) { return [x[0], T.strip(String(x[1])), typeof x[2] === "number" ? x[2] : String(x[2])]; })),
      text: "TDS late interest and fee: " + M(total) + " (" + M(w.intA) + " for deducting late, " + M(w.intB) + " for depositing late, " + M(fee) + " late fee). Worked out on TaxBachat; not advice."
    };
  }

  TB.tdsLate = { months: months, addMonths: addMonths, depositDue: depositDue, statementDue: statementDue };
  // ---- BEGIN round-79 tds-not-deducted-expense-disallowance, tds-default-relief-payee-filed: both pages load this script (with
  // tools/tds_late.py RATES as page data r) and take their interest from calc, so all three agree.
  TB.tdsLate.valid = ok;
  TB.tdsLate.words = words;
  TB.calc["tds-late-interest-fee-calculator"] = calc;
  var tf = document.getElementById("tf");
  if (!tf || tf.getAttribute("data-tool") === "tds-late-interest-fee-calculator") TB.tool({ calc: calc });
  // ---- END round-79 tds-not-deducted-expense-disallowance, tds-default-relief-payee-filed
})();
