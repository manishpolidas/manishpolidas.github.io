/* Chit fund return calculator: month-by-month table, effective annual rate, and the rate for every month you might take the pot. */
(function () {
  var T = TB.T, C = TB.chit;
  var one = function (v, m, disc, V, n, c) {
    return C.sim({ V: V, n: n, c: c, disc: disc, mode: v.mode === "same" ? "same" : "next", noDiv: !!v.nodiv, take: m });
  };

  TB.tool({
    calc: function (v) {
      var V = v.chit, n = Math.round(v.members || 0), take = Math.round(v.take || 0);
      if (!V) return { empty: true, emptySub: "Enter the chit value to start." };
      if (n < 2 || n > 100) return { empty: true, emptySub: "Members (and months) must be between 2 and 100." };
      if (take < 1 || take > n) return { empty: true, emptySub: "The month you take the pot must be between 1 and " + n + "." };
      var c = Math.max(0, v.comm || 0) / 100;
      if (c >= 0.5) return { empty: true, emptySub: "Check the commission: it is a percent of the chit value, such as 5." };
      var disc = C.discounts(v.pat, v.d1 || 0, v.dn || 0, v.dlist, n);
      if (!disc) return { empty: true, emptySub: "Paste the monthly discounts as percents, for example 20, 18, 15, 12, 10." };
      if (disc.some(function (d) { return d < 0 || d >= 100; })) return { empty: true, emptySub: "Each monthly discount must be a percent from 0 to under 100." };

      var s = one(v, take, disc, V, n, c);
      var rm = C.irr(s.cf);
      if (rm != null && Math.abs(rm) < 1e-9) rm = 0;
      var borrowed = s.before < s.paid / 2;
      var ra = rm == null ? null : C.annual(rm);
      var below = disc.filter(function (d) { return d / 100 < c - 1e-12; }).length;

      // the rate for every possible month
      var all = [], mx = 0, i, bars = [];
      for (i = 1; i <= n; i++) {
        var si = one(v, i, disc, V, n, c), ri = C.irr(si.cf);
        var rai = ri == null ? null : C.annual(ri);
        all.push(rai);
        if (rai != null) mx = Math.max(mx, Math.min(10, Math.abs(rai)));
      }
      var step = n > 24 ? Math.ceil(n / 24) : 1;
      for (i = 1; i <= n; i++) {
        if (i % step && i !== n && i !== take) continue;
        var a = all[i - 1];
        bars.push(["Month " + i, a == null ? "—" : C.srate(a), a == null || !mx ? 0 : Math.min(10, Math.abs(a)) / mx,
          i === take ? "win" : (a != null && a < 0 ? "mu" : "acc")]);
      }
      var okAll = all.filter(function (x) { return x != null; });
      var lo = Math.min.apply(null, okAll), hi = Math.max.apply(null, okAll);

      // against an FD and a loan: carry every cash flow forward to the last month at that rate
      var fdr = (v.fdr || 0) / 100, ln = (v.loanr || 0) / 100, marg = 0, taxNote = "";
      if (v.salary) {
        marg = TB.tax.marginal({ regime: v.regime === "old" ? "old" : "new", salary: v.salary, age: v.age || 30 }, 10000);
        taxNote = "Your next ₹10,000 of income is taxed at " + T.pct(marg, 1) + " (cess included), so the FD’s interest is cut by that much.";
      } else if (fdr) taxNote = "No salary entered, so the FD is shown before tax. Enter your salary to see it after tax.";
      var fdPost = fdr * (1 - marg);
      var vsFd = C.fv(s.cf, C.monthly(fdPost)), vsLn = C.fv(s.cf, C.monthly(ln));
      var cmp = [
        { label: "This chit", value: C.srate(ra), rows: [["Per month", rm == null ? "—" : T.pct(rm, 2)], ["Nominal, 12 × monthly", rm == null ? "—" : T.pct(12 * rm, 1)]], bar: 1 },
        { label: marg ? "FD after tax" : "FD", value: T.pct(fdPost, 2), rows: [["FD rate", T.pct(fdr, 2)], ["Chit is " + (vsFd >= 0 ? "ahead by" : "behind by"), T.money(Math.abs(vsFd))]], bar: mx ? Math.min(1, Math.max(0, fdPost) / mx) : 0 },
        { label: "Personal loan", value: T.pct(ln, 2), rows: [["Chit is " + (vsLn >= 0 ? "cheaper by" : "dearer by"), T.money(Math.abs(vsLn))]], bar: mx ? Math.min(1, ln / mx) : 0 }];

      var verdict, sub = "";
      if (rm == null) {
        verdict = "The effective rate <em>can’t be computed</em> for these numbers";
        sub = "The cash flows never change between paying in and receiving, so there is no rate to find.";
      } else if (borrowed) {
        verdict = "You effectively borrowed at <em>" + C.srate(ra) + " a year</em>";
        sub = "You take the pot in month " + take + ", receive " + T.money(s.recv) + " and pay in " + T.money(s.paid) + " in all. " +
          (ra > ln ? "That costs more than the " + T.pct(ln, 1) + " on your personal loan." : "That costs less than the " + T.pct(ln, 1) + " on your personal loan.");
      } else {
        verdict = ra >= 0 ? "You effectively earned <em>" + C.rate(ra) + " a year</em>" : "You effectively lost <em>" + C.rate(-ra) + " a year</em>";
        sub = "You take the pot in month " + take + ", pay in " + T.money(s.paid) + " after dividends and receive " + T.money(s.recv) + ". " +
          "An FD at " + T.pct(fdr, 1) + " pays " + T.pct(fdPost, 1) + (marg ? " after tax" : "") + ".";
      }

      var rows = s.rows.map(function (r) {
        return { cls: r.m === take ? "hi" : "", cells: [String(r.m), T.pct(r.disc, 1), r.inst, r.div, r.net, r.got || "—", r.flow] };
      });
      var rd = function (x) { return Math.round(x * 100) / 100; };
      var csv = [["Month", "Discount percent", "Instalment", "Dividend earned", "Net paid", "Pot received", "Net cash flow"]].concat(
        s.rows.map(function (r) { return [r.m, +(r.disc * 100).toFixed(4), rd(r.inst), rd(r.div), rd(r.net), rd(r.got), rd(r.flow)]; }),
        [[], ["Monthly rate", rm == null ? "" : rm], ["Effective annual rate", ra == null ? "" : ra], ["Nominal annual rate (12 x monthly)", rm == null ? "" : 12 * rm]]);

      var notes = ["Each month’s discount, less the foreman’s commission of " + T.pct(c, 2) + " of the chit value, is the dividend pool, shared equally among " + n + " members. " +
        (v.mode === "same" ? "Your share is taken off that month’s instalment." : "Your share is taken off the next month’s instalment; the last month’s is paid to you in cash that month.") +
        (v.nodiv ? " After you take the pot you get no dividend." : ""),
        "A bid below the commission is treated as equal to it, because the commission comes out of the discount.", taxNote].filter(Boolean);
      if (below) notes.push(below + " month" + (below > 1 ? "s have" : " has") + " a discount below the commission; raised to the commission.");
      if (v.pat === "list" && C.parseList(v.dlist).length < n) notes.push("Your list has fewer than " + n + " discounts, so the last one is repeated.");

      return {
        verdict: verdict, sub: sub, cmp: cmp,
        table: { head: ["Month", "Discount", "Instalment", "Dividend earned", "Net paid", "Pot received", "Net cash"], rows: rows, foot: ["Total", "", s.S * n, s.divTot, s.paid, s.recv, s.recv - s.paid] },
        html: "<h3>The effective rate for every month you could take the pot</h3>" + (okAll.length ?
          "<p class=\"mu\">From " + C.srate(lo) + " to " + C.srate(hi) + " a year. Change “Month you take the pot” to move the green bar. A positive rate is a cost if you take the pot early and a return if you take it late. A dash means no single rate fits that month, usually because you pay in more than you receive around it.</p>" : "") + T.bars(bars),
        rows: [["Instalment, every month", s.S], ["You pay in all, after dividends", s.paid], ["You receive", s.recv], ["Dividends you earn", s.divTot]],
        notes: notes,
        n: { rm: rm, ra: ra, nominal: rm == null ? null : 12 * rm, paid: s.paid, recv: s.recv, divTot: s.divTot, bars: all.length, borrowed: borrowed ? 1 : 0, vsFd: vsFd, vsLn: vsLn, first: all[0], last: all[n - 1], inst: s.S, fdPost: fdPost },
        csv: csv
      };
    }
  });
})();
