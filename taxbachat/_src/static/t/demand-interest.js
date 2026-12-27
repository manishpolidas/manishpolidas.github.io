/* Tax demand interest. Section 411 of the Income-tax Act, 2025 (old 220): a notice of demand is paid within 30 days of its
   service (411(1)); after that, simple interest at 1% for every month or part of a month, from the day after the last date to
   the day of payment (411(3), as substituted by the Finance Act, 2026). Each amount is rounded down to a multiple of ₹100 first
   (rule 269(c)). The rate, the days and the rounding step come from the page data (tools/demand_interest.py RATES). Months are
   counted two ways, since the text does not say which month it means: months from the start of the period, or each calendar
   month touched. Payments are set against the amount in the notice, oldest first. Dates are "YYYY-MM-DD" strings. */
(function () {
  var T = TB.T, M = T.money;
  var D = (T.data() || {}).r || {};
  var RATE = D.rate, DAYS = D.days, STEP = D.round || 1, START = D.start || "2026-04-01";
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
  function addMonths(s, n) {
    var y = +s.slice(0, 4), m = +s.slice(5, 7) - 1 + n, d = +s.slice(8, 10);
    y += Math.floor(m / 12); m = ((m % 12) + 12) % 12;
    return y + "-" + p2(m + 1) + "-" + p2(Math.min(d, lastDay(y, m + 1)));
  }
  // Months, part of a month counting as a whole one, in the period from the day after `last` to `to` (both inclusive).
  //   date: months counted from the start (last date 10 July: to 10 August is 1, to 11 August is 2)
  //   cal:  every calendar month the period touches
  function months(last, to, how) {
    if (!(to > last)) return 0;
    if (how === "date") { var n = 1; while (addMonths(last, n) < to) n++; return n; }
    var s = iso(dayNo(last) + 1);
    return (+to.slice(0, 4) - +s.slice(0, 4)) * 12 + (+to.slice(5, 7) - +s.slice(5, 7)) + 1;
  }
  var mo = function (n) { return n + (n === 1 ? " month" : " months"); };
  var down = function (a) { return Math.floor(a / STEP) * STEP; };

  // Interest on every part (each payment, then what is unpaid) for one way of counting months.
  function work(parts, last, how) {
    return parts.map(function (p) {
      var m = months(last, p.on, how), base = down(p.amt);
      return { amt: p.amt, on: p.on, paid: p.paid, m: m, base: base, int: Math.round(base * RATE * m) };
    });
  }
  var sum = function (rs) { return rs.reduce(function (a, r) { return a + r.int; }, 0); };

  function calc(v) {
    var how = v.mc === "cal" ? "cal" : "date", other = how === "date" ? "cal" : "date";
    if (!(RATE > 0 && DAYS > 0)) return { empty: true, emptySub: "The rates did not load. Reload the page." };
    var amt = v.amt;
    if (!v._given.amt || !amt || !ok(v.served)) return { empty: true, emptySub: "Enter the amount in the notice and the date it was served on you." };
    if (amt < 0) return { empty: true, emptySub: "The amount can’t be below zero." };
    var served = v.served;
    if (served < START) return { empty: true, emptySub: "This works under the Income-tax Act, 2025, for a notice served from " + words(START) + ". For an earlier notice, the 1961 Act (section 220) governs the time before that date." };
    var days = v._given.days && v.days > 0 ? Math.round(v.days) : DAYS;
    if (days > DAYS) return { empty: true, emptySub: "The days allowed to pay can’t be more than " + DAYS + " (section 411(1))." };
    var last = iso(dayNo(served) + days), start = iso(dayNo(last) + 1);

    var pays = [], paidAll = 0;
    for (var i = 1; i <= 3; i++) {
      var a = v._given["p" + i] ? v["p" + i] : 0, d = ok(v["d" + i]) ? v["d" + i] : "";
      if (!a && !d) continue;
      if (a < 0) return { empty: true, emptySub: "A payment can’t be below zero." };
      if (!a || !d) return { empty: true, emptySub: "Each payment needs both an amount and the date it was paid." };
      if (d < served) return { empty: true, emptySub: "A payment can’t be dated before the notice was served." };
      pays.push({ amt: a, on: d, paid: true });
      paidAll += a;
    }
    if (paidAll > amt) return { empty: true, emptySub: "The payments add up to more than the amount in the notice." };
    pays.sort(function (x, y) { return x.on < y.on ? -1 : x.on > y.on ? 1 : 0; });
    var left = amt - paidAll, upto = ok(v.upto) ? v.upto : TB.todayIST();
    if (left > 0 && upto < served) return { empty: true, emptySub: "The date to work out interest up to can’t be before the notice was served." };
    var parts = pays.slice();
    if (left > 0) parts.push({ amt: left, on: upto, paid: false });

    var w = work(parts, last, how), alt = work(parts, last, other), total = sum(w), altTotal = sum(alt);
    var label = how === "cal" ? "calendar months touched" : "months from the start date";

    var wk = [["Amount in the notice", "As you entered", amt],
      ["Last date to pay, section 411(1)", days + " days from " + words(served) + ", the day the notice was served", words(last)]];
    w.forEach(function (r) {
      var what = r.paid ? "Paid " + M(r.amt) + " on " + words(r.on) : "Still unpaid: " + M(r.amt);
      var how2 = !r.m ? (r.paid ? "Paid by the last date: no interest" : "Not past the last date on " + words(r.on) + ": no interest")
        : words(start) + " to " + words(r.on) + ": " + mo(r.m) + " (" + label + "). " + M(r.base) + " × " + T.pct(RATE) + " × " + r.m;
      wk.push([what, how2, r.int]);
    });
    wk.push(["Interest in all, section 411(3)", "", total]);

    var notes = [];
    if (altTotal !== total)
      notes.push("<b>The other way of counting.</b> With " + (other === "cal" ? "calendar months" : "months counted from the start date") +
        ", the interest is " + M(altTotal) + " instead of " + M(total) + ". The Act does not say which month it means.");
    if (total && w.some(function (r) { return r.m && r.base !== r.amt; }))
      notes.push("Each amount was rounded down to a multiple of " + M(STEP) + " before the interest was worked out (rule 269(c)).");
    if (v.appeal === "yes") {
      notes.push("<b>Appeal filed.</b> The Assessing Officer may treat you as not in default on the amount in dispute while the appeal is pending (section 411(12)). That holds off recovery but does not stop the interest. If the appeal reduces the demand, the interest is reduced and any excess refunded (section 411(6)).");
      notes.push("If this demand is for a penalty under section 439, no interest is charged up to the date of the appeal order (section 411(3)(b)).");
    }
    if (total) notes.push("<b>Waiver.</b> You can apply to have this interest reduced or waived if paying it causes genuine hardship, the delay was beyond your control, and you co-operated with the assessment and the recovery (section 411(7)).");

    var hint = "";
    if (left > 0 && upto <= last) hint = "<b>Need more time or instalments?</b> Apply to the Assessing Officer before " + words(last) + " (section 411(5)).";
    else if (left > 0) hint = "<b>Past the last date.</b> Interest runs at " + T.pct(RATE) + " a month on what is unpaid, and you are treated as in default (section 411(10)).";
    else if (!total) hint = "No interest on these dates.";

    var n = { total: total, altTotal: altTotal, left: left, paid: paidAll, days: days, months: w.map(function (r) { return r.m; }),
      ints: w.map(function (r) { return r.int; }) };
    return {
      verdict: total ? "Interest: <em>" + M(total) + "</em>" : "No interest <em>on these dates</em>",
      sub: "Last date to pay: " + words(last) + ". Months counted as " + label + ".",
      hint: hint,
      rows: [["Last date to pay", words(last)], ["Interest starts", words(start)], ["Paid", paidAll], ["Still unpaid", left], ["Interest", total],
        ["Total with the unpaid amount", left + total]],
      work: wk, notes: notes, n: n,
      csv: [["Step", "How", "Amount"]].concat(wk.map(function (x) { return [x[0], T.strip(String(x[1])), typeof x[2] === "number" ? x[2] : String(x[2])]; })),
      text: "Tax demand interest: " + M(total) + " on a notice of " + M(amt) + ", last date to pay " + words(last) + ". Worked out on TaxBachat; not advice."
    };
  }

  TB.demandInterest = { months: months };
  // round-80 pay-demand-or-stay-planner loads this file as its interest engine: only start the tool on its own page.
  TB.calc["tax-demand-interest-calculator"] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "tax-demand-interest-calculator") TB.tool({ calc: calc });
})();
