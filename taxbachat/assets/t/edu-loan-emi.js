/* Education loan: the balance when EMIs begin, the EMI, and the saving from paying interest during the course.
   Before EMIs: interest by the day over 365 on each payment from its date. "simple": joins the loan once, at the start of
   EMIs; "month"/"quarter": joins at each step, counted back from that date. After: whole-rupee EMI (rounded up), interest
   to the paisa, last payment clears the rest, so the total paid is always what was owed plus the interest. */
(function () {
  var T = TB.T, Q = TB.eq, L = TB.loan, M = T.money, R = Math.round;
  var r2 = function (x) { return Math.round((x + 1e-9) * 100) / 100; };
  var MODES = { simple: "simple interest", month: "interest added every month", quarter: "interest added every 3 months" };

  // pays: [{a, d}]; start: the date EMIs run from. pay: null (nothing), "all", or rupees a month towards the interest.
  function grow(pays, rate, start, mode, pay) {
    var first = pays[0].d, marks = [start], k = 1, d = Q.addMonths(start, -1);
    while (Q.before(first, d)) { marks.unshift(d); k++; d = Q.addMonths(start, -k); }
    var step = mode === "month" ? 1 : mode === "quarter" ? 3 : 0, n = marks.length;
    var lent = 0, added = 0, due = 0, paid = 0, from = first;
    marks.forEach(function (to, j) {
      due += (lent + added) * rate / 36500 * (Q.day(to) - Q.day(from));
      pays.forEach(function (p) {
        if (Q.before(p.d, to) && !Q.before(p.d, from)) { due += p.a * rate / 36500 * (Q.day(to) - Q.day(p.d)); lent += p.a; }
      });
      // A payment dated on the day EMIs begin is owed but has earned no interest yet.
      if (to === start) pays.forEach(function (p) { if (p.d === start) lent += p.a; });
      if (pay !== null) {
        var x = pay === "all" ? due + added : Math.min(pay, due + added), y = Math.min(x, due);
        due -= y; added -= x - y; paid += x;
      }
      if (step && (n - 1 - j) % step === 0) { added += due; due = 0; }
      from = to;
    });
    return { owe: R(lent + added + due), paid: R(paid) };
  }

  function repay(B, rate, n) {
    var emi = Math.ceil(L.emi(B, rate, n) - 1e-6), bal = B, i = rate / 1200, rows = [], tot = 0;
    for (var m = 1; m <= n && bal > 0; m++) {
      var int = r2(bal * i), last = m === n || bal + int <= emi, p = last ? r2(bal + int) : emi;
      bal = last ? 0 : r2(bal + int - p); tot = r2(tot + p);
      rows.push({ m: m, emi: p, interest: int, principal: p - int, extra: 0, close: bal });
    }
    return { emi: emi, rows: rows, count: rows.length, last: rows[rows.length - 1].emi, total: tot, interest: tot - B };
  }

  TB.tool({
    calc: function (v) {
      var no = function (s) { return { empty: true, emptySub: s }; };
      var bad = "", pays = [];
      T.list(v, "el_pays").forEach(function (r) {
        if (!r.elA && !r.elD) return;
        if (!(r.elA > 0)) bad = bad || "Enter the amount for each payment that has a date.";
        else if (!r.elD) bad = bad || "Enter the date for each amount the lender paid.";
        else if (!Q.valid(r.elD)) bad = bad || "Check the dates the lender paid.";
        else pays.push({ a: r.elA, d: r.elD });
      });
      if (bad) return no(bad);
      if (!pays.length) return no("Enter each amount the lender paid out, with its date.");
      pays.sort(function (a, b) { return Q.day(a.d) - Q.day(b.d); });
      var lent = pays.reduce(function (s, p) { return s + p.a; }, 0), rate = v.el_rate, n = R((v.el_yrs || 0) * 12);
      if (lent < 10000) return no("Enter payments that add up to at least ₹10,000.");
      if (!v._given.el_rate) return no("Enter the yearly interest rate, such as 10.");
      if (rate < 0 || rate > 30) return no("Check the rate: enter the yearly rate in per cent, up to 30.");
      if (!v.el_end) return no("Enter the date the course ends.");
      if (!Q.valid(v.el_end)) return no("Check the date the course ends.");
      if (!v._given.el_wait) return no("Enter how many months you wait after the course. Enter 0 for none.");
      if (v.el_wait < 0 || v.el_wait > 60 || v.el_wait !== R(v.el_wait)) return no("Enter the wait in whole months, from 0 to 60.");
      if (n < 1) return no("Enter how many years you will take to repay.");
      if (n > 360) return no("Enter 30 years or less to repay.");
      var start = Q.addMonths(v.el_end, v.el_wait);
      if (Q.day(start) - Q.day(pays[0].d) > 5479) return no("Check the dates: EMIs would begin more than 15 years after the first payment.");
      if (pays.some(function (p) { return Q.before(start, p.d); })) return no("Check the dates: the lender paid some money after EMIs begin.");

      var ns = !MODES[v.el_mode], mode = ns ? "month" : v.el_mode;
      var base = grow(pays, rate, start, mode, null), A = repay(base.owe, rate, n), add = base.owe - lent;
      var part = v.el_pay > 0, early = grow(pays, rate, start, mode, part ? v.el_pay : "all"), B = repay(early.owe, rate, n);
      var all = R(A.total), all2 = early.paid + R(B.total), save = all - all2;
      var other = grow(pays, rate, start, mode === "simple" ? "month" : "simple", null), O = repay(other.owe, rate, n);
      var firstEmi = Q.addMonths(start, 1), lastEmi = Q.addMonths(start, A.count);

      var ys = L.years(A.rows, firstEmi), rows = ys.map(function (g) { return [g.label, R(g.paid), R(g.interest), R(g.principal), R(g.close)]; });
      var label = part ? "Pay up to " + M(v.el_pay) + " a month" : "Pay the interest as it comes";
      var r = {
        verdict: "Your EMI will be about <em>" + M(A.emi) + "</em> a month",
        sub: add > 0 ? "You borrowed " + M(lent) + ". With " + M(add) + " of interest, you will owe " + M(base.owe) + " when EMIs begin." : "You will owe " + M(base.owe) + " when EMIs begin.",
        rows: [["You borrowed", lent], ["Interest before EMIs begin", add], ["You owe on " + Q.words(start), base.owe], ["First EMI", Q.words(firstEmi)],
          ["Last payment", M(A.last) + " on " + Q.words(lastEmi)], ["All payments together", all]],
        table: { head: ["Tax year", "You pay", "Interest", "Loan paid off", "Still owed"], rows: rows, foot: ["Total", all, all - base.owe, base.owe, ""] },
        work: [["Interest before EMIs begin", MODES[mode] + ", by the day, from each date the lender paid", add],
          ["EMI", M(base.owe) + " at " + rate + "% a year over " + n + (n === 1 ? " month" : " months") + ", rounded up", A.emi],
          ["All payments", A.count > 1 ? (A.count - 1) + " × " + M(A.emi) + " + last payment " + M(A.last) : "One payment", all],
          ["Check", "What you owe " + M(base.owe) + " + interest during EMIs " + M(all - base.owe), all]],
        notes: ["The last payment can be smaller, because the EMI is rounded up to a full rupee.",
          "If the rate changes, or the lender pays out more, work it out again."],
        n: { lent: lent, start: start, add: add, owe: base.owe, emi: A.emi, count: A.count, last: R(A.last), total: all, emiInt: all - base.owe,
          paidEarly: early.paid, oweEarly: early.owe, emiEarly: B.emi, totalEarly: all2, save: save, oweOther: other.owe, emiOther: O.emi,
          sums: R((A.count - 1) * A.emi + A.last) === all && lent + add === base.owe },
        share: "My education loan EMI after the course: about " + M(A.emi) + " a month."
      };
      if (rate > 0 && add > 0) {
        r.cmp = [
          { label: "Pay nothing until EMIs begin", value: all, win: false, rows: [["You owe then", base.owe], ["EMI", A.emi]] },
          { label: label, value: all2, win: save > 0, rows: [["Paid before EMIs", early.paid], ["You owe then", early.owe], ["EMI", B.emi]] }
        ];
        r.hint = save > 0 ? "<b>" + label + " and you save about " + M(save) + " in all.</b> The two totals above include everything you pay, before and after EMIs begin."
          : "Over this loan, paying early makes almost no difference to the total.";
        r.work.push(["Saved by paying early", M(all) + " − (" + M(early.paid) + " + " + M(R(B.total)) + ")", save]);
        if (ns) r.notes.unshift("You were not sure how interest is counted, so this uses the costlier way: added every month. If it is simple, you would owe " + M(other.owe) + " and the EMI would be " + M(O.emi) + ". Ask your lender.");
        else if (mode === "simple") r.notes.unshift("If your lender adds the interest to the loan every month instead, you would owe " + M(other.owe) + " and the EMI would be " + M(O.emi) + ".");
        else r.notes.unshift("If your lender counts simple interest instead, you would owe " + M(other.owe) + " and the EMI would be " + M(O.emi) + ".");
        r.notes.push("Money paid early is money you can’t use for something else. The saving is in plain rupees and does not count that.");
      }
      return r;
    }
  });
})();
