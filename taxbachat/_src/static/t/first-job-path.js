/* Hook of first-job-path (tools/first_job_path.py): the month's take-home and the first year's tax, both from the first job tax
   calculator itself (t/pay-first.js with t/pay-core.js), so the two pages cannot disagree. Its rates are for tax year 2026-27:
   a job that starts in another year gets the list without the sum. */
(function () {
  var T = TB.T, M = T.money;
  (TB.path = TB.path || {})["first-job-path"] = function (v, U, D, today) {
    var gap = U.num(v.start) - U.num(today);
    if (gap > 366 || gap < -366) return { empty: true, emptySub: "Check the date: this list is for a job that starts within a year of today." };
    var y = U.taxYear(v.start), r = U.returnBy(y, false, today), c = D.dates[y] || {}, rent = Math.max(0, v.rent || 0);
    var job = y === D.sumYear && v.ctc > 0 ? TB.calc["first-job-tax-calculator"]({ ctc: v.ctc, month: String((+v.start.slice(5, 7) + 8) % 12), state: v.state, regime: "new", join: v.jb, _given: {} }) : null;
    var n = job && !job.empty ? job.n : null, home = n ? Math.round(n.inhandMonth) : 0;
    var o = {
      vals: { ty: U.tyWords(y), month: String((+v.start.slice(5, 7) + 8) % 12), inYear: y === D.sumYear, home: home, rentY: rent * 12,
        proofIso: c.proof && c.proof > v.start ? c.proof : "", proof: !!(c.proof && c.proof > v.start), certIso: c.cert || "", cert: !!c.cert,
        retIso: r ? r.iso : "", ret: r ? "yes" : "no", retNote: r && r.late ? " The usual date has passed; this is the last date for a late return." : "" },
      n: { home: home, tax: n ? n.taxNew : null, months: n ? n.months : null, left: n && rent ? home - rent : null, ret: r ? r.iso : "" }
    };
    if (!n) {
      o.sub = !v.ctc ? "Add your yearly CTC to see about how much will reach your bank each month." :
        y !== D.sumYear ? "Your job starts in tax year " + U.tyWords(y) + ". We work out take-home for " + U.tyWords(D.sumYear) + " only, so here is the list without it." : job.emptySub;
      return o;
    }
    o.verdict = "About <em>" + M(home) + "</em> a month should reach your bank";
    o.sub = "That is for a full month, after PF" + (n.pt ? ", professional tax" : "") + " and income tax. Your first pay can be less if you join in the middle of a month.";
    o.rows = [["CTC, divided by 12", Math.round(v.ctc / 12)], ["Reaches your bank each month", home], rent ? ["Left after rent", home - rent] : null,
      ["Income tax for " + U.tyWords(y) + ", " + n.months + (n.months === 1 ? " month" : " months") + " of pay", n.taxNew]];
    o.hint = rent > home ? "<b>The rent is more than your take-home pay.</b> Look for a place to share, or a lower rent, before you sign." :
      v.state ? "" : "Choose your state too. Some states take a small professional tax from pay.";
    o.notes = ["This is an estimate in the new tax regime, with basic pay at half of CTC and the employer’s PF and gratuity inside it. Your offer letter may split it another way."];
    return o;
  };
})();
