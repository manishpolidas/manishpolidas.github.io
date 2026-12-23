/* Shared by the business calculators (presumptive tax, tax audit, freelancer, MSME payments): dates, the basic
   exemption, the parts of a form that suit one kind of work, and the advance tax timetable for the tax year today falls in.
   Income tax itself always comes from TB.tax. */
(function () {
  var TB = window.TB;
  var B = (TB.biz = TB.biz || {});
  // Dated text for tax year 2026-27's return: true once an India-time date is past (site.js TB.daysLeft).
  B.gone = function (iso) { return !!(TB.daysLeft && TB.daysLeft(iso) < 0); };
  B.LATE = "a late return is possible until 31 December 2027, with a fee of ₹1,000, or ₹5,000 if your income is over ₹5 lakh";
  // "by 31 August 2027" (with audit: "... or by 31 October 2027 with an audit") until 31 August 2027, then the late-return form.
  B.fileBy = function (audit) {
    if (!B.gone("2027-08-31")) return "by 31 August 2027" + (audit ? " or by 31 October 2027 with an audit" : "");
    if (audit && !B.gone("2027-10-31")) return "by 31 October 2027 with an audit; without one the 31 August 2027 due date has passed, and " + B.LATE;
    return "late: the due date has passed, and " + B.LATE;
  };
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
    "November", "December"];

  // "2027-03-31" -> whole days since 1 January 1970 (UTC, so time zones can't shift a date); null if not a real date.
  B.day = function (s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || "").trim());
    if (!m) return null;
    var t = Date.UTC(+m[1], +m[2] - 1, +m[3]), d = new Date(t);
    if (d.getUTCMonth() !== +m[2] - 1 || d.getUTCDate() !== +m[3]) return null;
    return t / 864e5;
  };
  // Days -> "16 March 2027".
  B.words = function (n) {
    var d = new Date(n * 864e5);
    return d.getUTCDate() + " " + MON[d.getUTCMonth()] + " " + d.getUTCFullYear();
  };
  // The tax year that contains a day: 2026 for 1 April 2026 to 31 March 2027.
  B.yearOf = function (n) {
    var d = new Date(n * 864e5);
    return d.getUTCMonth() >= 3 ? d.getUTCFullYear() : d.getUTCFullYear() - 1;
  };
  B.START = B.day("2026-04-01");
  B.END = B.day("2027-03-31");

  // The income on which no tax is charged at all (₹4 lakh new; ₹2.5, 3 or 5 lakh old). Section 58(3)'s books and
  // audit rule turns on it.
  B.basic = function (regime, age, res) {
    var s = TB.tax.slabsFor(regime === "old" ? "old" : "new", +age || 0, res !== false);
    return s[0].rate === 0 ? s[0].to : 0;
  };

  // Show only the parts of a form meant for one kind of work: <div class="biz-k" data-k="biz prof">.
  B.show = function (form, kind) {
    if (!form) return;
    form.querySelectorAll(".biz-k").forEach(function (el) {
      el.hidden = (" " + el.getAttribute("data-k") + " ").indexOf(" " + kind + " ") < 0;
    });
  };

  // Advance tax for 2026-27 on `due` (tax after TDS). Nothing is due below ₹10,000. On presumptive business or
  // professional income it can all be paid by 15 March; otherwise 15%, 45%, 75% and 100% by the four dates.
  // The dates are those of the tax year today falls in (India time), so from 1 April 2027 they are 2027-28's; `now`
  // (ms or Date) is for tests.
  B.advance = function (due, oneGo, now) {
    if (due < 10000) return [];
    var y = B.yearOf(B.day(TB.todayIST(now)));
    if (oneGo) return [["By 15 March " + (y + 1), "All of it", due]];
    return [["By 15 June " + y, "15%", 0.15], ["By 15 September " + y, "45%", 0.45], ["By 15 December " + y, "75%", 0.75],
      ["By 15 March " + (y + 1), "100%", 1]].map(function (x) { return [x[0], x[1] + " in all", Math.round(due * x[2])]; });
  };

  // An amount shown against a limit: exact rupees when it is within ₹1 lakh of it, so "₹3 crore is over the ₹3 crore limit" can't happen.
  B.near = function (n, lim) { return Math.abs(n - lim) < 1e5 ? TB.T.money(n) : TB.T.lakh(n); };
  // "₹2.5 crore" style for limits.
  B.lim = function (n) { return TB.T.lakh(n); };

  // ---- BEGIN round-61 freelancer engine: shared by the freelancer tax calculator (biz-freelancer.js) and the
  // freelancer rate calculator (biz-rate.js), so the rate page's fee fed back into the tax page gives the same tax.
  // Needs t/audit-rule.js. o: fees (Indian and foreign, before TDS and GST), exp (costs for the actual-profit route),
  // listed (a profession on the 50% list), cash (fees received in cash), age, sal, other (other income), ded (old-regime
  // deductions). The 50% scheme (section 58(2), Table Sl. No. 3) is open when TB.auditRule says the receipts are in its
  // scope: a listed profession, up to ₹75 lakh with cash at 5% or less, ₹50 lakh otherwise.
  B.freelance = function (o) {
    var fees = Math.max(0, +o.fees || 0), exp = Math.max(0, +o.exp || 0), cash = Math.min(fees, Math.max(0, +o.cash || 0));
    var age = +o.age || 0, sal = Math.max(0, +o.sal || 0), intr = Math.max(0, +o.other || 0), ded = Math.max(0, +o.ded || 0);
    var actual = fees - exp, listed = o.listed !== false;
    var ar = TB.auditRule({ kind: "prof", turnover: fees, cash: cash, listed: listed });
    var ok = ar.scope, plim = ar.plim, pres = ar.deemed;
    var both = function (profit) {
      return TB.tax.both({ age: age, salary: sal, other: Math.max(0, intr + profit), dedOld: ded, dedNew: 0 });
    };
    var none = o.none || both(0), P = ok ? both(pres) : null, A = both(actual);
    var best = function (x) { return x[x.best]; };
    var R = ok ? P : A, t = best(R);
    var tiA = best(A).ti, exA = B.basic(A.best, age, true);
    return {
      fees: fees, exp: exp, actual: actual, cash: cash, share: fees ? cash / fees : 0, listed: listed, ok: ok, plim: plim, pres: pres,
      none: none, P: P, A: A, R: R, route: ok ? "pres" : "books", rb: R.best, t: t,
      taxP: P ? best(P).total : null, taxA: best(A).total, tiA: tiA, exA: exA,
      // Declaring 50% within the scheme's limit keeps you out of audit (section 63(2)).
      auditA: (ok && actual < pres && tiA > exA) || (fees > 5e6 && !ok),
      keep: fees + sal + intr - exp - t.total, extra: t.total - best(none).total
    };
  };
  // ---- END round-61 freelancer engine
})();
