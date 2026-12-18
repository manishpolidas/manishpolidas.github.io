/* Vehicle loan prepayment calculator: interest saved, charges, the new EMI or tenure, the break-even month, before and
   after schedules, and prepaying compared with investing. Loan sums in loan-lib.js, shared helpers in veh-m-lib.js. */
(function () {
  var T = TB.T, L = TB.loan, V = TB.vm, rt = V.pct;
  var link = function (slug, text) { return '<a href="' + TB.base + slug + '/">' + text + "</a>"; };
  var E = function (m) { return { empty: true, emptySub: m }; };

  // What each path is worth at the original end of the loan, investing at j a month. Path A prepays, then invests the
  // EMIs it no longer pays (less the charges); path B keeps the loan and invests the prepayments instead.
  function race(s0, s1, n0, j, f) {
    var A = -f * s1.extra0, B = s1.extra0;
    for (var m = 1; m <= n0; m++) {
      A *= 1 + j; B *= 1 + j;
      var r0 = s0.rows[m - 1], r1 = s1.rows[m - 1];
      A += (r0 ? r0.emi : 0) - (r1 ? r1.emi : 0) - (r1 ? f * r1.extra : 0);
      B += r1 ? r1.extra : 0;
    }
    return { A: A, B: B };
  }

  TB.tool({
    calc: function (v) {
      var orig = v.src === "orig", P, n0, ten = 0, paid = 0;
      if (!v._given.rate) return E("Enter the loan’s interest rate, such as 10 (0 for an interest-free loan).");
      if (v.rate > 50) return E("That rate looks too high: enter the yearly rate in per cent, such as 10.");
      if (orig) {
        if (!v.orig) return E("Enter the loan you took, its tenure in months and how many EMIs you have paid.");
        ten = Math.round(v.ten || 0); paid = Math.round(v.paid || 0);
        if (ten < 2 || ten > 240) return E("Enter the loan’s tenure in months, between 2 and 240.");
        if (paid >= ten) return E("EMIs paid must be fewer than the tenure, or there is nothing left to prepay.");
        var so = L.schedule({ P: v.orig, pct: v.rate, n: ten });
        P = paid ? so.rows[paid - 1].close : v.orig; n0 = ten - paid;
      } else {
        if (!v.out) return E("Enter what you still owe, the months left and the rate, then a prepayment.");
        n0 = Math.round(v.left || 0); P = v.out;
        if (n0 < 1 || n0 > 240) return E("Enter the months left on the loan, between 1 and 240.");
      }
      if (P < 1000) return E("What you still owe is under ₹1,000: there is little left to prepay.");
      var fore = v._given.fore ? Math.round(v.fore) : null, lock = Math.max(0, Math.round(v.lock || 0));
      if (!(v.once > 0) && !(v.mon > 0) && !(v.yr > 0) && fore == null) return E("Enter a prepayment: a one-time amount, an extra amount each month or year, or the month you will close the loan.");
      if (v.fee > 20) return E("Enter the prepayment charge as a percentage, such as 3.");
      if (fore != null && fore > n0) return E("The loan ends after " + n0 + " more EMIs: pick a closing month before that.");

      var pct = v.rate, mode = v.mode === "emi" ? "emi" : "ten";
      var gst = v._given.gst ? v.gst : 18, fee = (v.fee || 0) / 100, f = fee * (1 + gst / 100);
      var ret = (v._given.ret ? v.ret : 7) / 100, j = Math.pow(1 + ret, 1 / 12) - 1;
      var oneAt = Math.max(Math.round(v.at || 0), lock);
      if (fore != null) fore = Math.max(fore, lock);
      var plan = function (m) {
        if (fore != null && m === fore) return Infinity;
        var a = 0;
        if (v.once > 0 && m === oneAt) a += v.once;
        if (v.mon > 0 && m >= Math.max(1, lock)) a += v.mon;
        if (v.yr > 0 && m > 0 && m % 12 === 0 && m >= lock) a += v.yr;
        return a;
      };
      var s0 = L.schedule({ P: P, pct: pct, n: n0 });
      var s1 = L.schedule({ P: P, pct: pct, n: n0, mode: mode, extra: plan });
      if (!(s1.extra > 0)) return E("Nothing is prepaid: the lock-in or the timing falls after the loan would end.");

      var saved = s0.interest - s1.interest, ch = f * s1.extra, net = saved - ch, cut = s0.months - s1.months;
      var cleared = fore != null;
      var emi1 = s1.months > 1 ? s1.rows[s1.months - 2].emi : s1.emi;
      if (s1.months === 0) emi1 = 0;

      // Break-even: the first month by which interest saved so far has paid back the charges so far.
      var be = null, cs = 0, cc = f * s1.extra0, started = s1.extra0 > 0;
      if (ch > 0) {
        if (started && cs - cc >= 0) be = 0;
        for (var m = 1; m <= n0 && be == null; m++) {
          var r0 = s0.rows[m - 1], r1 = s1.rows[m - 1];
          cs += (r0 ? r0.interest : 0) - (r1 ? r1.interest : 0);
          if (r1) { cc += f * r1.extra; if (r1.extra > 0) started = true; }
          if (started && cs - cc >= 0) be = m;
        }
      }

      var g = race(s0, s1, n0, j, f);
      var gf = function (R) { var x = race(s0, s1, n0, Math.pow(1 + R, 1 / 12) - 1, f); return x.A - x.B; };
      var bR = null, lo = 0, hi = 0.5;
      if (gf(lo) <= 0) bR = 0;
      else if (gf(hi) > 0) bR = Infinity;
      else { for (var k = 0; k < 50; k++) { var mid = (lo + hi) / 2; if (gf(mid) > 0) lo = mid; else hi = mid; } bR = (lo + hi) / 2; }

      var verdict = net >= 0 ?
        (cleared ? "Closing the loan early saves <em>" + T.money(net) + "</em> after charges" : "Prepaying saves <em>" + T.money(net) + "</em> after charges") :
        "Prepaying costs <em>" + T.money(-net) + "</em> more in charges than it saves";
      var sub = cleared ? "Interest saved " + T.money(saved) + ", less " + T.money(ch) + " of charges." :
        mode === "ten" ? (cut > 0 ? "Your loan ends " + L.span(cut) + " sooner: " + s1.months + " more EMIs instead of " + s0.months + "." : "Your loan ends on time.") :
          "Your EMI falls from " + T.money(s0.emi) + " to " + T.money(emi1) + (v.mon > 0 || v.yr > 0 ? ", and keeps falling with each extra payment." : ".");
      if (lock && (v.once > 0 || fore != null)) sub += " Nothing is prepaid before month " + lock + ", your lock-in.";

      var winA = g.A >= g.B, gap = Math.abs(g.A - g.B);
      var beText = bR === 0 ? "Investing wins at any return above 0%." : bR === Infinity ? "Prepaying wins unless your investments earn over 50% a year after tax." :
        "Investing wins only if it earns more than <b>" + rt(bR * 100) + " a year after tax</b>.";
      var hint = "<b>Prepay or invest?</b> At " + rt(ret * 100) + " a year after tax, " + (winA ? "prepaying" : "investing the money") + " leaves you " + T.money(gap) +
        " better off by the time the loan would have ended, " + L.span(n0) + " from now. " + beText +
        " Prepaying is a sure return equal to the loan’s rate; an investment return is an assumption.";

      var head = ["Month", "EMI as planned", "Interest as planned", "Loan left as planned", "EMI after", "Prepaid", "Interest after", "Loan left after"];
      var rows = [];
      for (var q = 1; q <= n0; q++) {
        var a = s0.rows[q - 1], b = s1.rows[q - 1];
        rows.push({ cls: b && b.extra > 0 ? "hi" : "", cells: [q, a ? a.emi : "", a ? a.interest : "", a ? a.close : "", b ? b.emi : "", b ? b.extra : "", b ? b.interest : "", b ? b.close : ""] });
      }
      var foot = ["Total", s0.paid, s0.interest, "", s1.paid, s1.extra, s1.interest, ""];

      var work = [];
      if (orig) work.push(["What you still owe", "Your " + T.money(v.orig) + " loan after " + paid + " of " + ten + " EMIs, on the reducing balance at " + rt(pct), P]);
      work.push(["Your EMI now", T.money(P) + " over " + n0 + " months at " + rt(pct) + ": the standard EMI formula", s0.emi],
        ["Interest if you don’t prepay", s0.months + " EMIs, interest each month on what is left", s0.interest]);
      if (v.once > 0) work.push(["One-time prepayment", "After EMI " + oneAt + (oneAt === 0 ? " (now)" : "") + (s1.extra0 < v.once && oneAt === 0 ? ", capped at what you owe" : ""), v.once]);
      if (v.mon > 0) work.push(["Extra each month", "From EMI " + Math.max(1, lock) + " until the loan ends", v.mon]);
      if (v.yr > 0) work.push(["Extra each year", "After every 12th EMI", v.yr]);
      if (fore != null) work.push(["Close the loan", "Pay what is left after EMI " + fore, ""]);
      work.push(["Total prepaid", "All the extra payments added up", s1.extra],
        ["Interest after prepaying", mode === "ten" ? "Same EMI, " + s1.months + " EMIs" : "Lower EMI, same end date", s1.interest],
        ["Interest saved", "", saved]);
      if (ch) work.push(["Charges", rt(fee * 100) + " of each amount prepaid, plus GST at " + rt(gst) + " on the charge", -ch]);
      work.push(["Net saving", "", net],
        ["Prepay, then invest what it frees", "EMIs you no longer pay, invested at " + rt(ret * 100) + " a year after tax until the original end", g.A],
        ["Invest instead", "The prepayments invested at " + rt(ret * 100) + " a year after tax for the same time", g.B]);

      var notes = [
        "Prepayment charges, lock-in periods and whether you can reduce the EMI or the tenure are set by your lender: check your loan agreement. The charge and the GST on it are your inputs here, not a rate we know.",
        "We treat the charge as a percentage of each amount prepaid and the loan’s rate as fixed. Many vehicle loans are fixed-rate; a floating-rate loan to an individual for non-business use carries no prepayment charge under the Reserve Bank’s directions, so check which yours is.",
        "How the return is taxed depends on what you invest in: deposit interest and most debt-fund gains are taxed at your slab rate, equity funds on a different footing. Rules and rates change; enter the return after tax and check the current rules.",
        "If the vehicle earns you income, the loan’s interest may be a business expense: see the " + link("car-loan-tax-calculator", "car loan tax calculator") + ". Related: the " + link("vehicle-loan-balance-transfer-calculator", "balance transfer calculator") + "."
      ];

      return {
        verdict: verdict, sub: sub,
        cmp: [
          { label: "Interest as planned", value: s0.interest, rows: [["EMI", s0.emi], ["EMIs left", String(s0.months)]] },
          { label: "Interest after prepaying", value: s1.interest, win: net >= 0, rows: [["EMI", emi1], ["EMIs left", String(s1.months)]] }
        ],
        rows: [
          ["Interest saved", saved],
          ["Charges and GST on them", ch >= 0.5 ? -ch : ch > 0 ? "Less than ₹1" : "None"],
          ["Net saving", net],
          ["Break-even", ch ? (be == null ? "Never: charges are more than the interest saved" : be === 0 ? "At once" : "Month " + be) : "No charge to recoup"],
          ["Investing beats prepaying above", bR === 0 ? "0%" : bR === Infinity ? "50%" : rt(bR * 100) + " a year after tax"]
        ],
        hint: hint,
        table: { head: head, rows: rows, foot: foot },
        work: work, notes: notes,
        n: { out: Math.round(P), months0: s0.months, months1: s1.months, emi0: Math.round(s0.emi), emi1: Math.round(emi1), interest0: Math.round(s0.interest),
          interest1: Math.round(s1.interest), saved: Math.round(saved), prepaid: Math.round(s1.extra), charges: Math.round(ch), net: Math.round(net),
          be: be == null ? -1 : be, prepay: Math.round(g.A), invest: Math.round(g.B), beRet: bR === Infinity ? 50 : Math.round(bR * 10000) / 100, cut: cut },
        share: "Prepaying my vehicle loan saves " + T.money(net) + " after charges" + (cut > 0 ? " and " + L.span(cut) + " of EMIs." : "."),
        csv: [head].concat(rows.map(function (r) { return r.cells.map(function (c) { return typeof c === "number" ? Math.round(c) : c; }); }))
      };
    },
    render: function (r, v, ctx) {
      var m = v.src === "orig" ? "orig" : "out";
      [].forEach.call(ctx.form.querySelectorAll("[data-loan-show]"), function (el) {
        el.hidden = (" " + el.getAttribute("data-loan-show") + " ").indexOf(" " + m + " ") < 0;
      });
    }
  });
})();
