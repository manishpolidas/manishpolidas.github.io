/* Hook of job-loss-path (tools/job_loss_path.py): how many months the money lasts, and the return date of the tax year.
   Months = (savings + final dues still to come) / must-pay spending a month, cut to one decimal so it never overstates. */
(function () {
  var T = TB.T;
  (TB.path = TB.path || {})["job-loss-path"] = function (v, U, D, today) {
    var sav = Math.max(0, v.sav || 0), dues = Math.max(0, v.dues || 0), spend = Math.max(0, v.spend || 0), all = sav + dues;
    if (!spend) return { empty: true, emptySub: "Enter what your home must spend in a month." };
    var cut = function (x) { return Math.floor(x * 10 + 1e-9) / 10; };
    var m = cut(all / spend), alone = cut(sav / spend), less = cut(all / (spend * 0.8));
    var w = function (x) { return x + (x === 1 ? " month" : " months"); };
    var from = v.last > today ? v.last : today, whole = Math.floor(m), long = m > 120;
    var end = long ? "" : U.add(U.addMonths(from, whole), Math.round((m - whole) * 30));
    var y = U.taxYear(v.last), r = U.returnBy(y, false, today), cutBack = v.how === "laid" || v.how === "vrs";
    return {
      vals: { ty: U.tyWords(y), retIso: r ? r.iso : "", ret: r ? "yes" : "no", retNote: r && r.late ? " The usual date has passed; this is the last date for a late return." : "",
        why: cutBack ? "cut" : "job", sep: v.how === "laid" ? "retr" : v.how === "vrs" ? "vrs" : "", esiOpen: v.last <= D.esiTill },
      verdict: !all ? "You have <em>no savings to use</em> yet" : long ? "Your money can last <em>more than 10 years</em>" : m < 1 ? "Your money can last <em>less than a month</em>" : "Your money can last about <em>" + w(m) + "</em>",
      sub: !all ? "Start with your final dues and your lenders. The steps below are in order." : long ? "The steps below are in order. Take them one at a time." :
        "That is until about " + U.words(end) + ", if you spend " + T.money(spend) + " a month and nothing else comes in.",
      rows: [["Savings you can use", sav], dues ? ["Final dues still to come", dues] : null, ["Must-pay spending a month", spend],
        dues ? ["If the dues are late, savings alone last", w(alone)] : null, all && !long ? ["If you spend one-fifth less", w(less)] : null],
      hint: m < 3 ? "<b>Under three months.</b> Do the lender and spending steps first. Asking for more time is easier before an EMI is missed." : "",
      notes: ["PF, gold, a home and money you could borrow are not counted. Interest and price rises are left out."],
      n: { months: m, alone: alone, less: less, end: end, ret: r ? r.iso : "" }
    };
  };
})();
