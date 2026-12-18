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
})();
