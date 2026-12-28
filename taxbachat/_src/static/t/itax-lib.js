/* Shared sums for the income tax, advance tax and interest calculators (income_tax.py).
   Dates are "YYYY-MM-DD" strings. Every function is pure.

   TB.itax.months(from, to)    months or part of a month from one day to another, both included; the one counter
                               the site uses (the late fee, refund and updated-return calculators call it too)
   TB.itax.down100(n)          an amount rounded down to a multiple of ₹100, as interest is worked on
   TB.itax.plan(year, single)  advance tax dates for a tax year: 15%, 45%, 75% and 100%, or 100% by 15 March
   TB.itax.i234a/i234b/i234c   interest for a late return, for advance tax under 90%, and for short instalments
   TB.itax.noAdvance(res, age, business)  true for a resident aged 60 or more with no business or professional income,
                               who pays no advance tax (and so no 234B or 234C): the one rule for every calculator */
(function () {
  var X = (TB.itax = {});
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];

  X.ok = function (iso) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(iso || "");
    if (!m) return false;
    var d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
    return d.getUTCMonth() === +m[2] - 1 && d.getUTCDate() === +m[3];
  };
  var P = function (iso) { return iso.split("-").map(Number); };
  // Today in India.
  X.today = function () { return new Date(Date.now() + 330 * 6e4).toISOString().slice(0, 10); };
  X.words = function (iso) { var p = P(iso); return p[2] + " " + MON[p[1] - 1] + " " + p[0]; };
  X.next = function (iso) {
    var p = P(iso), d = new Date(Date.UTC(p[0], p[1] - 1, p[2] + 1));
    return d.toISOString().slice(0, 10);
  };
  // Months, or part of a month, in the period from `from` to `to`, both days included: 1 August to 31 August is
  // one month and 1 August to 1 September is two. A period that ends before it starts has none.
  // The site's one counter (ret-core.js's TB.ret.months calls it too). Months are counted from the start date: a
  // month that starts on day D ends on day D-1 of the next month, or on that month's last day if it is shorter, so
  // 31 August to 30 September 2026 is one month and 1 October starts the second; 31 January to 28 February 2027 is one.
  // VERIFY.md row 50: the site's reading of "a month or part of a month" for a period that starts on the 29th to 31st.
  X.months = function (from, to) {
    if (!X.ok(from) || !X.ok(to) || to < from) return 0;
    var a = P(from), b = P(to);
    return (b[0] - a[0]) * 12 + (b[1] - a[1]) + (b[2] >= a[2] ? 1 : 0);
  };
  X.noAdvance = function (res, age, business) { return !!res && age >= 60 && !business; };
  // ---- BEGIN round 116 J6: the one thing to do next, from the year's tax and what is paid. Advance tax is payable "where the
  // amount of such tax payable during that year, as computed under this Part, is ₹10000 or more" (section 404; section 405
  // takes off TDS and TCS, not advance tax already paid), but not by a resident of 60 or more with no business or
  // professional income (section 403(3)). An amount paid by 31 March still counts as advance tax (section 408(3)). Gazette p. 434.
  X.MIN_ADVANCE = 10000;
  // o: {year, total, tds, tcs, adv, res, age, biz (true or false), today}. Returns null outside 1 April to the due date of the
  // return, else {k, amt, by}: "refund", "done", "adv" (amt is what the next date needs), "late" (16 to 31 March), "senior", "file".
  X.nextStep = function (o) {
    var pl = X.plan(o.year), day = o.today || X.today(), file = o.biz ? pl.dueBiz : pl.due;
    var net = (o.total || 0) - (o.tds || 0) - (o.tcs || 0), adv = o.adv || 0, due = Math.round(net - adv), i, d, need;
    if (day < pl.start || day > file) return null;
    if (due <= 0) return { k: due ? "refund" : "done", amt: -due || 0, by: file };
    if (net >= X.MIN_ADVANCE) {
      if (X.noAdvance(o.res, o.age, o.biz)) return { k: "senior", amt: due, by: file };
      for (i = 0; i < pl.inst.length; i++) {
        d = pl.inst[i]; need = Math.min(due, Math.ceil(d.pct * net - adv));
        if (d.iso >= day && need > 0) return { k: "adv", amt: need, by: d.iso };
      }
      if (day <= pl.last) return { k: "late", amt: due, by: pl.last };
    }
    return { k: "file", amt: due, by: file };
  };
  // ---- END round 116 J6
  X.down100 = function (n) { return n > 0 ? Math.floor(n / 100 + 1e-9) * 100 : 0; };
  X.sum = function (a) { return a.reduce(function (s, x) { return s + (+x || 0); }, 0); };

  // Advance tax for a tax year ("2026-27"): the instalments, the share of the year's tax due by each, the share
  // below which interest is charged (12% and 36% for the first two), and the months of interest a shortfall costs.
  // `single`: presumptive tax under 44AD or 44ADA, paid in one go by 15 March.
  X.plan = function (year, single) {
    var y = +String(year).slice(0, 4) || 2026, z = y + 1;
    var all = [
      { iso: y + "-06-15", pct: 0.15, tol: 0.12, months: 3 },
      { iso: y + "-09-15", pct: 0.45, tol: 0.36, months: 3 },
      { iso: y + "-12-15", pct: 0.75, tol: 0.75, months: 3 },
      { iso: z + "-03-15", pct: 1, tol: 1, months: 1 }
    ];
    all.forEach(function (d, i) { d.k = i; });
    return { year: y + "-" + String(z).slice(2), inst: single ? [all[3]] : all, all: all, last: z + "-03-31",
      april: z + "-04-01", due: z + "-07-31", dueBiz: z + "-08-31", start: y + "-04-01" };
  };
  // The five windows advance tax can be paid in, for labels: by 15 June ... 16 to 31 March.
  X.windows = function (year) {
    var y = +String(year).slice(0, 4) || 2026, z = y + 1, s = String(y), t = String(z);
    return ["by 15 June " + s, "16 June to 15 September " + s, "16 September to 15 December " + s,
      "16 December " + s + " to 15 March " + t, "16 to 31 March " + t];
  };

  // Interest for deferring advance tax (234C, now 425). o: {year, due: tax due on returned income (tax less TDS,
  // TCS and relief), paid: [five window amounts], single, later: [tax on gains, dividends or winnings that came in
  // each window, the first ignored]}. Each instalment's shortfall, rounded down to ₹100, costs 1% a month: three
  // months for June, September and December, one for March. Nothing is charged for June if 12% was paid, or for
  // September if 36% was. Tax on gains, dividends and winnings that came after an instalment date isn't due in it.
  X.i234c = function (o) {
    var pl = X.plan(o.year, o.single), paid = o.paid || [], later = o.later || [], cum = 0, by = [], rows = [], tot = 0;
    for (var i = 0; i < 4; i++) { cum += +paid[i] || 0; by.push(cum); }
    pl.inst.forEach(function (d) {
      var after = X.sum(later.slice(d.k + 1)), base = Math.max(0, (o.due || 0) - after);
      var need = d.pct * base, have = by[d.k], free = have >= d.tol * base;
      var shortBy = free ? 0 : Math.max(0, need - have), amt = X.down100(shortBy), int = amt * 0.01 * d.months;
      tot += int;
      rows.push({ iso: d.iso, k: d.k, pct: d.pct, tol: d.tol, base: base, need: need, paid: have, free: free && have < need,
        short: shortBy, amt: amt, months: d.months, interest: int, after: after });
    });
    return { rows: rows, total: tot };
  };

  // Interest for advance tax under 90% of the assessed tax (234B, now 424). o: {year, assessed: tax less TDS,
  // TCS and relief, adv: advance tax paid by 31 March, sat, satDate: self-assessment tax and the day it was paid,
  // end: the day we stop counting tax that is still unpaid (the filing date)}. From 1 April, 1% a month or part
  // of a month on the shortfall rounded down to ₹100, to the day it is paid; then on what's left. r.unpaid is tax
  // still unpaid at the end, on which interest goes on running.
  X.i234b = function (o) {
    var pl = X.plan(o.year), a = o.assessed || 0, adv = o.adv || 0;
    var r = { total: 0, parts: [], short: 0, unpaid: 0, applies: false };
    if (a < 10000 || adv >= 0.9 * a) return r;
    r.applies = true;
    var short = a - adv, start = pl.april, end = X.ok(o.end) && o.end >= start ? o.end : start;
    var sat = Math.min(o.sat || 0, short), d = X.ok(o.satDate) && o.satDate >= start ? o.satDate : "";
    r.short = short;
    r.unpaid = short - (d ? sat : 0);
    var add = function (from, to, amt) {
      var m = X.months(from, to);
      r.parts.push({ from: from, to: to, amt: X.down100(amt), months: m, interest: X.down100(amt) * 0.01 * m });
    };
    if (sat > 0 && d) {
      add(start, d, short);
      // The month the tax is paid in is charged on the full shortfall, so the rest runs from the next 1st.
      var p = P(d), nm = new Date(Date.UTC(p[0], p[1], 1)).toISOString().slice(0, 10);
      if (short - sat > 0 && end >= nm) add(nm, end, short - sat);
    } else add(start, end, short);
    r.total = X.sum(r.parts.map(function (p) { return p.interest; }));
    return r;
  };

  // Interest for a late return (234A, now 423). o: {tax: tax less TDS, TCS, relief and advance tax, satBefore:
  // self-assessment tax paid by the due date, due, filed}. 1% a month or part of a month from the day after the
  // due date to the day you file, on the tax still unpaid on the due date, rounded down to ₹100.
  X.i234a = function (o) {
    var r = { total: 0, months: 0, amt: 0 };
    if (!X.ok(o.due) || !X.ok(o.filed) || o.filed <= o.due) return r;
    r.amt = X.down100((o.tax || 0) - (o.satBefore || 0));
    r.months = X.months(X.next(o.due), o.filed);
    r.m1 = r.months; r.rem = r.amt;
    // Tax paid after the due date but by the day of filing: the month it is paid in is charged on the full amount.
    if (o.paid > 0 && X.ok(o.paidOn) && o.paidOn > o.due && o.paidOn <= o.filed) {
      r.m1 = Math.min(r.months, X.months(X.next(o.due), o.paidOn));
      r.rem = X.down100(Math.max(0, (o.tax || 0) - (o.satBefore || 0) - o.paid));
    }
    r.total = r.amt * 0.01 * r.m1 + r.rem * 0.01 * (r.months - r.m1);
    return r;
  };
})();
