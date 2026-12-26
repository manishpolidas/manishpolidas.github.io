/* Foreign income in rupees (tools/fx_income.py, English only). Which day's SBI telegraphic transfer (TT) buying rate
   converts a foreign income into rupees: Income-tax Rules, 2026, Rule 206(2)(b)(i) Table: salary (item 1), interest on
   securities (2), dividends (5) and capital gains (6) use the last day of the month before the month the income is
   due, declared or paid, or the asset is sold; house property, business and other sources (3) use the last day of the
   tax year, unless the money came into India before it (Rule 206(3)). Foreign tax for credit: the last day of the
   month before the month it was paid or withheld (Rule 76(7)(b)). Form 44: within twelve months from the end of the
   tax year if the return is filed under section 263(1) or (4) (Rule 76(12)); with an updated return, by the day it is
   filed (Rule 76(13)). The page never fetches a rate: the user types it.
   TB.fxi.compute(v, today) is pure: dates are "YYYY-MM-DD" strings and today is passed in, so tests can fix it. */
(function () {
  var T = TB.T;
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var p2 = function (n) { return (n < 10 ? "0" : "") + n; };
  var valid = function (s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || "")); if (!m) return false;
    var d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
    return d.getUTCFullYear() === +m[1] && d.getUTCMonth() === +m[2] - 1 && d.getUTCDate() === +m[3] && +m[1] >= 1990 && +m[1] <= 2200;
  };
  var fmt = function (iso) { var m = iso.split("-"); return +m[2] + " " + MON[+m[1] - 1] + " " + m[0]; };
  // The last day of the month before the month of iso.
  var prevMonthEnd = function (iso) {
    var m = iso.split("-"), d = new Date(Date.UTC(+m[0], +m[1] - 1, 0));
    return d.getUTCFullYear() + "-" + p2(d.getUTCMonth() + 1) + "-" + p2(d.getUTCDate());
  };
  var tyStart = function (iso) { var m = iso.split("-"); return +m[1] >= 4 ? +m[0] : +m[0] - 1; };
  var tyLabel = function (y) { return y + "-" + p2((y + 1) % 100); };
  var num = function (x) { return typeof x === "number" && isFinite(x) && x > 0 ? x : 0; };
  var fc = function (x) { return x.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); };
  var per = function (x) { return "₹" + x.toLocaleString("en-IN", { minimumFractionDigits: 2, maximumFractionDigits: 4 }); };

  // kind: [Table item, "month" (month before) or "year" (end of tax year), what the date is, name]
  var K = {
    sal: [1, "month", "the month the salary is due, or paid in advance or as arrears", "Salary"],
    ios: [2, "month", "the month the interest is due", "Interest on securities"],
    div: [5, "month", "the month the dividend is declared, distributed or paid", "Dividends"],
    cg: [6, "month", "the month of the sale", "Capital gains"],
    "int": [3, "year", "", "Interest (other than on securities)"],
    biz: [3, "year", "", "Business or profession"],
    rent: [3, "year", "", "Rent from property"],
    oth: [3, "year", "", "Other income"]
  };

  function compute(v, today) {
    if (!valid(v.dt)) return null;
    var kind = K[v.kind] ? v.kind : "div", k = K[kind], dt = v.dt, ty = tyStart(dt);
    var early = k[1] === "year" && !!v["in"];
    var rd = k[1] === "month" ? prevMonthEnd(dt) : (ty + 1) + "-03-31";
    var amt = num(v.amt), fx = num(v.fx), ftax = num(v.ftax);
    var tdt = valid(v.tdt) ? v.tdt : dt, trd = prevMonthEnd(tdt);
    var tfx = trd === rd ? (num(v.tfx) || fx) : num(v.tfx);
    var inr = amt && fx ? Math.round(amt * fx) : null;
    var tinr = ftax && tfx ? Math.round(ftax * tfx) : null;
    var upd = v.ret === "upd";
    var f44 = ty >= 2026 ? (ty + 2) + "-03-31" : "";
    return { kind: kind, item: k[0], rule: k[1], ty: tyLabel(ty), rateDate: early ? "" : rd, taxRateDate: ftax ? trd : "",
      sameDate: trd === rd, inr: inr, taxInr: tinr, f44: upd ? "" : f44, upd: upd, form: ty >= 2026 ? "44" : "67",
      future: !early && rd > today, taxFuture: !!ftax && trd > today, early: early, oldRules: dt < "2026-04-01",
      amt: amt, fx: fx, ftax: ftax, tfx: tfx };
  }

  function calc(v) {
    var today = TB.todayIST ? TB.todayIST() : new Date().toISOString().slice(0, 10);
    var r = compute(v, today);
    if (!r) return { empty: true, emptySub: "Enter the date of the income: the day it was paid, declared or earned, or the day you sold." };
    var k = K[r.kind], what = k[3];
    var verdict, sub;
    if (r.early) {
      verdict = "The end-of-year date doesn’t apply";
      sub = "The money came into India before " + fmt((tyStart(v.dt) + 1) + "-03-31") + ", so Rule 206(3) takes this income out of " +
        "the rule’s fixed date. Ask a chartered accountant which rate to use.";
    } else {
      verdict = "Use SBI’s TT buying rate for <em>" + fmt(r.rateDate) + "</em>";
      sub = k[1] === "month" ?
        what + ": the last day of the month before " + k[2] + " (Rule 206, Table item " + r.item + ")." :
        what + ": the last day of the tax year " + r.ty + ", whenever in the year it was earned (Rule 206, Table item 3).";
    }

    var rows = [
      ["Tax year", r.ty],
      r.early ? null : ["Rate date for the income", fmt(r.rateDate)],
      r.amt ? ["Income, in the foreign currency", fc(r.amt)] : null,
      r.fx ? ["₹ for one unit", per(r.fx)] : null,
      r.inr != null ? ["Income in rupees", r.inr] : null,
      r.ftax ? ["Rate date for the foreign tax", fmt(r.taxRateDate)] : null,
      r.ftax ? ["Foreign tax, in the foreign currency", fc(r.ftax)] : null,
      r.taxInr != null ? ["Foreign tax in rupees", r.taxInr] : null,
      r.form === "44" ? ["Form 44 due by", r.upd ? "The day you file the updated return" : fmt(r.f44)] : null
    ];

    var hint;
    if (r.form === "67") hint = "<b>Income of tax year " + r.ty + " or earlier: the credit form is Form 67</b>, under the old rules. " +
      "The e-filing portal’s Form 67 help says to file it by the return due date.";
    else if (r.upd) hint = "<b>Form 44 with an updated return:</b> file it on or before the day you file the updated return, " +
      "for the income in that return (Rule 76(13)).";
    else hint = "<b>Form 44 by " + fmt(r.f44) + ":</b> within twelve months from the end of tax year " + r.ty +
      " (Rule 76(12)), as long as the return is filed by its due date or as a belated return.";

    var notes = [];
    if (!r.early && !r.fx) notes.push("Look up SBI’s TT buying rate for " + fmt(r.rateDate) + " and type it in to get the rupees.");
    if (!r.early && r.future) notes.push("That date hasn’t come yet, so its rate isn’t known. Come back after " + fmt(r.rateDate) + ".");
    if (r.ftax && !r.sameDate && !r.tfx) notes.push("The foreign tax uses a different date, " + fmt(r.taxRateDate) +
      " (the last day of the month before it was paid or withheld, Rule 76(7)(b)). Type SBI’s TT buying rate for that day to convert it.");
    else if (r.ftax && r.sameDate) notes.push("The foreign tax was withheld in the same month, so it uses the same rate date " +
      "(Rule 76(7)(b)).");
    if (r.taxFuture) notes.push("The foreign tax’s rate date hasn’t come yet.");
    if (r.form === "44" && r.taxInr != null && r.taxInr >= 1e5) notes.push("Foreign tax of ₹1 lakh or more for the year: a chartered " +
      "accountant must verify Form 44 (Rule 76(16)). Add up all your foreign tax for the year to check.");
    if (r.kind === "div") notes.push("The rule names the month the dividend is declared, distributed or paid. If those fall in " +
      "different months, it doesn’t say which one to use: ask a chartered accountant.");
    if (r.kind === "cg") notes.push("This is the date for the capital gain. How the cost of foreign shares is converted is not " +
      "in Rule 206’s table: ask a chartered accountant.");
    if (r.kind === "sal") notes.push("Salary for work abroad is taxed in India while you’re resident and ordinarily resident. " +
      "Each month’s salary has its own rate date.");
    notes.push("If SBI published no rate on the rate date (a Sunday or a bank holiday), Rule 206 doesn’t say what to use; " +
      "Rule 207, for tax deducted in India, allows the last published rate. Ask a chartered accountant.");
    if (r.oldRules) notes.push("This income is from before 1 April 2026, when the Income-tax Rules, 1962 (Rule 115) applied. " +
      "This page follows Rule 206 of the 2026 Rules: check Rule 115 for that year.");

    var work = [];
    if (!r.early) work.push(["Rate date", k[1] === "month" ? "The last day of the month before " + fmt(v.dt).replace(/^\d+ /, "") :
      "The last day of tax year " + r.ty, fmt(r.rateDate)]);
    if (r.inr != null) work.push(["Income in rupees", fc(r.amt) + " × " + per(r.fx), r.inr]);
    if (r.taxInr != null) work.push(["Foreign tax in rupees", fc(r.ftax) + " × " + per(r.tfx), r.taxInr]);

    return {
      verdict: verdict, sub: sub, rows: rows, hint: hint, notes: notes, work: work,
      n: { inr: r.inr == null ? 0 : r.inr, tax: r.taxInr == null ? 0 : r.taxInr, item: r.item },
      dates: { rate: r.rateDate, tax: r.taxRateDate, f44: r.f44, ty: r.ty, form: r.form },
      share: r.early ? "My foreign income came into India before the end-of-year rate date." :
        "Rate date for my foreign income: " + fmt(r.rateDate) + (r.inr != null ? ". In rupees: " + T.money(r.inr) : "") + "."
    };
  }

  TB.fxi = { compute: compute, prevMonthEnd: prevMonthEnd };
  TB.tool({ calc: calc });
})();
