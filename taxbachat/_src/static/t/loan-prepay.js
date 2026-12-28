/* Home loan prepayment calculator: interest saved and months cut, the tax deduction lost in the old regime,
   and prepaying compared with investing the same money. Loan sums in loan-lib.js, tax from TB.tax. */
(function () {
  var T = TB.T, L = TB.loan, CAP = TB.tax.L.home24b;
  var rt = function (x) { return +(+x).toFixed(2) + "%"; };
  var link = function (slug, text) { return '<a href="' + TB.base + slug + '/">' + text + "</a>"; };

  // Interest, and the year-end balance, for each loan year of a schedule.
  function byYear(s, years) {
    var out = [];
    for (var y = 1; y <= years; y++) {
      var int = 0, close = 0;
      for (var k = 12 * (y - 1); k < 12 * y; k++) {
        var r = s.rows[k];
        if (r) { int += r.interest; close = r.close; }
      }
      out.push({ int: int, close: close });
    }
    return out;
  }

  // What each path is worth at the original end of the loan, investing at ret a year after tax.
  //   Prepay: EMIs it no longer needs, and yearly amounts it can't use once the loan is gone, are invested;
  //   the extra tax and any charges come out of that pot. Invest: the prepayments go into investments instead.
  // reg(m) is the regular extra meant for month m (yearly, monthly, an extra EMI), before the loan runs out.
  function race(s0, s1, n0, ret, taxLost, fee, once, reg) {
    var j = Math.pow(1 + ret, 1 / 12) - 1;
    var A = once - s1.extra0 - fee * s1.extra0, B = once;
    for (var m = 1; m <= n0; m++) {
      A *= 1 + j; B *= 1 + j;
      var r0 = s0.rows[m - 1], r1 = s1.rows[m - 1];
      A += (r0 ? r0.emi : 0) - (r1 ? r1.emi : 0);
      var want = reg(m);
      if (want > 0) {
        var used = r1 ? r1.extra : 0;
        A += want - used - fee * used;
        B += want;
      }
      if (m % 12 === 0) A -= taxLost[m / 12 - 1] || 0;
    }
    return { A: A, B: B };
  }

  TB.tool({
    calc: function (v) {
      if (!v.out) return { empty: true, emptySub: "Enter what you still owe, the rate and the years left, then a prepayment." };
      if (!v.left) return { empty: true, emptySub: "Enter the years left on the loan (14.5 for 14 years 6 months)." };
      var n0 = Math.round(v.left * 12);
      if (n0 < 1 || n0 > 480) return { empty: true, emptySub: "Enter between 1 month (0.1) and 40 years left." };
      if (!v._given.rate) return { empty: true, emptySub: "Enter the loan’s interest rate, such as 8.5." };
      if (v.rate > 50) return { empty: true, emptySub: "That rate looks too high: enter the yearly rate in per cent, such as 8.5." };
      if (!(v.once > 0) && !(v.yearly > 0) && !(v.xmon > 0) && !v.xemi) return { empty: true, emptySub: "Enter a prepayment: a one-time amount, an amount every year, or both." };
      if (v.fee > 20) return { empty: true, emptySub: "Enter the prepayment charge as a percentage, such as 2." };
      if (v.xup > 50) return { empty: true, emptySub: "Enter the yearly raise as a percentage of 50 or less, such as 10." };

      var P = v.out, pct = v.rate, mode = v.mode === "emi" ? "emi" : "ten", fee = (v.fee || 0) / 100;
      var ret = (v._given.ret ? v.ret : 8) / 100, old = v.regime === "old";
      var s0 = L.schedule({ P: P, pct: pct, n: n0 });
      // ---- BEGIN round-87: an extra EMI a year, an extra every month, and a yearly raise on every regular extra
      var more = v.xmon > 0 || !!v.xemi, up = 1 + (v.xup > 0 ? v.xup : 0) / 100;
      var reg = function (m) {
        var a = v.xmon > 0 ? v.xmon : 0;
        if (m % 12 === 0) a += (v.yearly > 0 ? v.yearly : 0) + (v.xemi ? s0.emi : 0);
        return a && up > 1 ? a * Math.pow(up, Math.ceil(m / 12) - 1) : a;
      };
      var regular = more || v.yearly > 0, raised = regular && up > 1;
      // ---- END round-87
      var s1 = L.schedule({ P: P, pct: pct, n: n0, mode: mode, extra: function (m) { return m === 0 ? v.once || 0 : reg(m); } });
      var years = Math.ceil(n0 / 12), y0 = byYear(s0, years), y1 = byYear(s1, years);
      var saved = s0.interest - s1.interest, fees = fee * s1.extra, cleared = s1.months === 0;

      // Old regime: interest up to ₹2 lakh a year on the home you live in comes off your income.
      var taxLost = [], lost = 0, tax = !!(old && v.salary > 0);
      var taxAt = function (int) { return TB.tax.compute({ regime: "old", salary: v.salary, hp: -Math.min(int, CAP), ded: v.oded || 0 }).total; };
      for (var y = 0; y < years; y++) {
        var t = tax ? taxAt(y1[y].int) - taxAt(y0[y].int) : 0;
        taxLost.push(t); lost += t;
      }
      // At the margin this year: the tax the next ₹10,000 of interest saves.
      var mt = 0, int1 = y0[0].int;
      if (tax && int1 > 0) {
        var step = Math.min(10000, int1);
        mt = Math.max(0, (taxAt(int1 - step) - taxAt(int1)) / step);
      }
      var post = pct * (1 - mt);

      var g = race(s0, s1, n0, ret, taxLost, fee, v.once || 0, reg);
      var f = function (R) { var x = race(s0, s1, n0, R, taxLost, fee, v.once || 0, reg); return x.A - x.B; };
      var be = null, lo = 0, hi = 0.5;
      if (f(lo) <= 0) be = 0;
      else if (f(hi) > 0) be = Infinity;
      else {
        for (var k = 0; k < 50; k++) { var mid = (lo + hi) / 2; if (f(mid) > 0) lo = mid; else hi = mid; }
        be = (lo + hi) / 2;
      }
      // Under half a rupee shows as ₹0; keep its sign off so it doesn't read "−₹0".
      if (Math.abs(fees) < 0.5) fees = 0;
      var net = saved - lost - fees; if (Math.abs(net) < 0.5) net = 0;
      var cut = s0.months - s1.months;
      var emi1 = s1.months ? (mode === "emi" ? s1.rows[0].emi : s1.emi) : 0;
      var endWord = L.span(n0);

      var verdict = cleared ? "Prepaying clears the loan and saves <em>" + T.money(saved) + "</em> of interest" :
        "Prepaying saves <em>" + T.money(saved) + "</em> of interest";
      var sub = cleared ? "That pays off everything you owe today." :
        mode === "ten" ? (cut > 0 ? "Your loan ends " + L.span(cut) + " sooner: " + s1.months + " EMIs instead of " + s0.months + "." : "Your loan ends on time.") :
          "Your EMI falls from " + T.money(s0.emi) + " to " + T.money(emi1) + (v.xmon > 0 ? ", and falls again after each extra payment." : v.yearly > 0 || v.xemi ? ", and falls again after each yearly prepayment." : ".");
      if (old && !tax) sub += " Add your salary to see the tax deduction you give up.";

      var winA = g.A >= g.B, gap = Math.abs(g.A - g.B);
      var beText = be === 0 ? "Investing wins at any return above 0%." : be === Infinity ? "Prepaying wins unless your investments earn over 50% a year after tax." :
        "Investing wins only if it earns more than <b>" + rt(be * 100) + " a year after tax</b>.";
      var hint = "<b>Prepay or invest?</b> At " + rt(ret * 100) + " a year after tax, " + (winA ? "prepaying" : "investing the money") + " leaves you " +
        T.money(gap) + " better off by the time the loan would have ended, " + endWord + " from now. " + beText;

      var head = ["Year", "Interest as planned", "Interest after prepaying"].concat(old ? ["Extra tax"] : [], ["Loan left as planned", "Loan left after prepaying"]);
      var rows = y0.map(function (a, k) {
        return { cls: y1[k].close === 0 && (k === 0 || y1[k - 1].close > 0) && a.close > 0 ? "hi" : "",
          cells: ["Year\u00a0" + (k + 1), a.int, y1[k].int].concat(old ? [taxLost[k]] : [], [a.close, y1[k].close]) };
      });
      var foot = ["Total", s0.interest, s1.interest].concat(old ? [lost] : [], ["", ""]);

      var work = [
        ["Your EMI now", T.money(P) + " over " + n0 + " months at " + rt(pct), s0.emi],
        ["Interest if you don’t prepay", "Month by month on the reducing balance, " + s0.months + " EMIs", s0.interest]
      ];
      if (v.once > 0) work.push(["Prepay now", (s1.extra0 < v.once ? "Only what you owe, " + T.money(s1.extra0) + ", can be prepaid" : "Comes straight off the loan"), -s1.extra0]);
      if (more || raised) {
        var parts = [];
        if (v.xmon > 0) parts.push(T.money(v.xmon) + " every month");
        if (v.yearly > 0) parts.push(T.money(v.yearly) + " a year");
        if (v.xemi) parts.push("one extra EMI of " + T.money(s0.emi) + " a year");
        work.push(["Regular extras", parts.join(" + ") + (raised ? ", raised by " + rt(v.xup) + " each year," : "") + " while the loan lasts", -(s1.extra - s1.extra0)]);
      } else if (v.yearly > 0) work.push(["Prepay every 12 EMIs", T.money(v.yearly) + " a year while the loan lasts", -(s1.extra - s1.extra0)]);
      work.push(["Interest after prepaying", mode === "ten" ? "Same EMI, " + s1.months + " EMIs" : "Lower EMI, same end date", s1.interest],
        ["Interest saved", "", saved]);
      if (old) work.push(["Tax deduction lost", tax ? "Interest up to ₹2 lakh a year is deducted in the old regime; less interest means a smaller deduction" : "Add your salary to work this out", lost ? -lost : 0]);
      if (fees) work.push(["Prepayment charges", rt(fee * 100) + " of what you prepay", -fees]);
      work.push(["Net saving", "", net],
        ["Prepay, then invest what it frees", "EMIs you no longer pay are invested at " + rt(ret * 100) + " a year after tax until the original end", g.A],
        ["Invest instead", "The same money invested at " + rt(ret * 100) + " a year after tax for the same time", g.B]);

      var notes = [
        "Expected returns are assumptions, not forecasts. Prepaying earns a sure return equal to the loan’s rate; investments can do better or worse.",
        "We treat each 12 EMIs from now as one tax year and assume your salary, deductions and the loan’s rate stay as they are."
      ];
      if (old) notes.push("For a home you live in. On a let-out home the ₹2 lakh limit does not apply, so prepaying can give up more deduction. In the new regime, a loss from interest above the rent can’t be set off against your salary or other income (section 202(2)(b)(ii)).");
      notes.push("A prepayment also counts as principal under section 80C (now 123), but only if you have room in its ₹1.5 lakh limit after EPF and other savings, so we leave it out.");
      notes.push("See your whole home-loan tax picture in the " + link("home-loan-tax-calculator", "home loan tax calculator") + ", or try other changes in the " + link("emi-calculator", "EMI calculator") + ".");

      if (more || raised) notes.unshift("Before you start, ask your lender how to send the extra so that it reduces the loan at once, and is not kept as an advance EMI.");

      return {
        verdict: verdict,
        sub: sub,
        cmp: [
          { label: "Interest if you don’t prepay", value: s0.interest, rows: [["EMI", s0.emi], ["EMIs left", String(s0.months)]] },
          { label: "Interest after prepaying", value: s1.interest, win: true, rows: [["EMI", emi1], ["EMIs left", String(s1.months)]] }
        ],
        rows: [
          ["Interest saved", saved],
          old ? ["Tax deduction lost (old regime)" + (tax ? "" : "<small>Add your salary to work it out</small>"), lost ? -lost : 0] : ["Tax effect", "None in the new regime"],
          fees ? ["Prepayment charges", -fees] : null,
          ["Net saving", net],
          ["What the loan costs you after tax now", tax && mt > 0 ? rt(post) + " a year" : rt(pct) + " a year"],
          ["Investing beats prepaying above", be === 0 ? "0%" : be === Infinity ? "50%" : rt(be * 100) + " a year after tax"],
          v.xemi ? ["One extra EMI a year" + (raised ? "<small>In the first year</small>" : ""), s0.emi] : null,
          more || raised ? ["Extra you pay in all", s1.extra] : null
        ],
        hint: hint,
        table: { head: head, rows: rows, foot: foot },
        work: work,
        notes: notes,
        n: { interest0: Math.round(s0.interest), interest1: Math.round(s1.interest), saved: Math.round(saved), months0: s0.months, months1: s1.months,
          cut: cut, emi0: Math.round(s0.emi), emi1: Math.round(emi1), taxLost: Math.round(lost), fees: Math.round(fees), net: Math.round(net),
          prepay: Math.round(g.A), invest: Math.round(g.B), be: be === Infinity ? 50 : Math.round(be * 10000) / 100, post: Math.round(post * 100) / 100, extra: Math.round(s1.extra) },
        share: "Prepaying my home loan saves " + T.money(saved) + " of interest" + (cut > 0 ? " and " + L.span(cut) + " of EMIs." : "."),
        csv: [head].concat(rows.map(function (r) { return r.cells.map(function (c) { return typeof c === "number" ? Math.round(c) : c; }); }))
      };
    }
  });
})();
