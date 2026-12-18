/* Shared limits and helpers for the salary structure, job change, marginal relief and payslip tools.
   Every figure here is for tax year 2026-27; the pages that use them list their sources. */
(function () {
  var TB = window.TB;
  var S = (TB.struct = {});

  S.MEAL = 200;                 // tax-free meal or meal voucher, per meal (Income-tax Rules, 2026, rule 15)
  S.GIFT = 14999;               // gifts in kind, vouchers and tokens must stay under ₹15,000 in the year
  S.RET_CAP = 750000;           // employer PF + NPS + superannuation together, a year
  S.ENPS = { "new": 0.14, old: 0.10 };
  S.PF_RATE = 0.12;
  S.PF_CEIL = 25000;            // monthly PF wage ceiling from 17 September 2026 (S.O. 5109(E))
  S.PF_CEIL_OLD = 15000;        // the ceiling before that
  S.CAR = { small: 5000, big: 7000, driver: 3000 };   // a month, employer pays running costs (rule 15)
  S.STD = { "new": TB.tax.L.stdNew, old: TB.tax.L.stdOld };

  // HRA a year, rent a year, basic (with DA) a year: the least of the three limits.
  S.hraExempt = function (basic, hra, rent, metro) {
    return Math.max(0, Math.min(hra, rent - 0.1 * basic, (metro ? 0.5 : 0.4) * basic));
  };

  S.round = function (n) { return Math.round(n); };

  // Months between two ISO dates counted the way the interest sections count them: any part of a month is a month.
  S.monthsInclusive = function (fromY, fromM, toY, toM) { return (toY - fromY) * 12 + (toM - fromM) + 1; };

  S.esc = function (s) { return TB.esc ? TB.esc(s) : String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
})();
