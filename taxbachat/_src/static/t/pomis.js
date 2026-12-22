/* Post Office Monthly Income Scheme: monthly payout, five-year total, caps, tax on the interest and TDS.
   The rate (rates.mis), the caps (mis) and the TDS limits (tds) are the page's data, from tools/schemes_save.py for
   the quarter in config.RATE_QTR; nothing here is a current rate. Tax goes through TB.tax.compute; 80TTB is TB.tax.L.ttb. */
(function () {
  var T = TB.T, M = T.money, L = TB.tax.L;
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  var rp = function (x) { return +(x * 100).toFixed(2) + "%"; };

  TB.tool({
    calc: function (v) {
      var d = T.data() || {}, mis = d.mis || {}, tds = d.tds || {}, g = v._given || {};
      var cur = (d.rates || {}).mis || d.rate || 0;
      var amt = v.amt || 0, lo = mis.min || 1000, step = mis.step || 1000;
      if (!(amt > 0)) return { empty: true, emptySub: "Enter the amount you put in to see the monthly payout." };
      if (amt < lo) return { empty: true, emptySub: "The least you can put in is " + M(lo) + "." };
      if (g.rate && !(v.rate > 0)) return { empty: true, emptySub: "Enter the interest rate as a percentage, such as " + (cur || 7) + "." };
      if (g.rate && v.rate > 20) return { empty: true, emptySub: "That rate looks too high. Type it as a percentage, such as " + (cur || 7) + "." };
      var rateIn = g.rate ? v.rate : cur;
      if (!(rateIn > 0)) return { empty: true, emptySub: "Enter the interest rate from the post office." };
      var r = rateIn / 100, current = !g.rate || Math.abs(rateIn - cur) < 1e-9;

      var holders = v.acct === "3" ? 3 : v.acct === "2" ? 2 : 1, joint = holders > 1;
      var cap = joint ? mis.joint : mis.single;
      var dep = Math.floor(Math.min(amt, cap || amt) / step) * step, excess = amt - dep;
      var monthly = Math.round(dep * r / 12), yearly = monthly * 12, years = mis.years || 5, total = monthly * 12 * years;

      // Tax on your share of a year's interest: tax with it less tax without it.
      var share = 1 / holders, mine = Math.round(yearly * share);
      var senior = v.sen === "y" || v.sen === "y80", old = v.regime === "old";
      var base = { regime: v.regime, age: v.sen === "y80" ? 80 : senior ? 65 : 30, year: TB.year(), salary: v.salary || 0, other: v.oinc || 0 };
      var without = TB.tax.compute(Object.assign({}, base, { dedOld: 0, dedNew: 0 }));
      var ttb = old && senior ? Math.min(L.ttb, mine) : 0;
      var withI = TB.tax.compute(Object.assign({}, base, { other: base.other + mine, dedOld: ttb, dedNew: 0 }));
      var tax = Math.max(0, withI.total - without.total), tax5 = tax * years;
      var keepM = Math.round((mine - tax) / 12);
      var slab = mine > 0 ? tax / mine : 0;

      // TDS: the post office looks at all the interest it pays you in a year (the first holder's PAN for a joint account).
      var limit = senior ? (tds.senior || 100000) : (tds.other || 50000), noPan = v.pan === "n";
      var tdsRate = noPan ? 0.20 : (tds.rate || 0.10), seen = yearly + (v.same || 0);
      var tdsY = seen > limit ? Math.round(yearly * tdsRate) : 0;

      var verdict = "You get <em>" + M(monthly) + "</em> a month";
      var sub = M(yearly) + " a year and " + M(total) + " over " + years + " years, on a deposit of " + M(dep) + " at " + rp(r) + ". " +
        (tax > 0 ? "Tax on " + (joint ? "your share of " : "") + "it: about <b>" + M(tax) + "</b> a year." : "No tax on " + (joint ? "your share of " : "") + "it at your income.");
      var notes = [];
      if (cap && amt > cap)
        notes.push("A " + (joint ? "joint" : "single") + " account takes at most " + M(cap) + " across all your Monthly Income accounts, so " + M(amt - cap) +
          " of what you entered is left out." + (joint ? "" : " A joint account takes up to " + M(mis.joint) + "."));
      else if (excess > 0) notes.push("Deposits are in multiples of " + M(step) + ", so " + M(dep) + " is used.");
      notes.push(current ? rp(r) + " is the rate for accounts opened " + d.quarter + ", fixed for the five years."
        : "You typed " + rp(r) + ", the rate fixed when your account was opened. New accounts opened " + d.quarter + " get " + rp(cur / 100) + ".");
      if (joint) notes.push("Tax is worked out on an equal share (" + (holders === 2 ? "half" : "a third") + ") of the interest. Interest is taxed in the hands of whoever’s money it is; if all the money is yours, choose Single to see the tax on all of it.");
      if (tdsY > 0) notes.push("The post office pays you more than " + M(limit) + " of interest a year, so it cuts " + (noPan ? "20% (no PAN)" : "10%") + ": " + M(tdsY) + " a year. TDS is not the tax; you claim it against your tax in the return." +
        (tax === 0 ? " Your tax looks nil: a declaration at the start of the year can stop it. See the " + a("form-15g-15h-checker", "Form 121 checker") + "." : ""));
      if (!old && senior) notes.push("The new regime has no 80TTB, so all the interest is taxed; the rebate still makes income up to ₹12 lakh tax-free.");
      notes.push("No 80C on the deposit. Closing early: not in the first year; 2% of the deposit is cut before three years, 1% after.");

      var rows = [["Deposit used", dep], ["Monthly payout", monthly], ["A year", yearly], ["Over " + years + " years", total],
        [joint ? "Your share of a year’s interest" : null, joint ? mine : null],
        ["Tax on it a year, with cess", tax], ["Tax over " + years + " years", tax5], [joint ? "Your share a month, after tax" : "Monthly payout after tax", keepM],
        ["TDS a year", tdsY || "None"]];
      rows = rows.filter(function (x) { return x[0] != null; });
      var work = [["Deposit", excess > 0 ? "What you entered, up to the " + M(cap) + " cap, in multiples of " + M(step) : "What you entered", dep],
        ["Monthly payout", M(dep) + " × " + rp(r) + " ÷ 12", monthly],
        ["A year", "12 payouts", yearly],
        ["Five years", years * 12 + " payouts", total]];
      if (joint) work.push(["Your share", "A year’s interest ÷ " + holders, mine]);
      if (ttb) work.push(["80TTB", "Up to " + M(L.ttb) + " of the interest, old regime, 60 or over", ttb]);
      work.push(["Tax without the interest", (v.regime === "old" ? "Old" : "New") + " regime, " + TB.year(), without.total]);
      work.push(["Tax with the interest", "Same, with " + M(mine) + " more income", withI.total]);
      work.push(["Tax on the interest", "The difference" + (mine > 0 ? ", about " + rp(slab) + " of it" : ""), tax]);
      work.push(["TDS", (seen > limit ? "Interest from the post office " + M(seen) + " is above " : "Interest from the post office " + M(seen) + " is not above ") + M(limit), tdsY]);

      return {
        verdict: verdict, sub: sub, rows: rows, work: work, notes: notes,
        hint: "Information, not advice. Check the rate and limits with the post office before you invest.",
        n: { dep: dep, excess: amt - dep, monthly: monthly, yearly: yearly, total: total, mine: mine, tax: tax, tax5: tax5,
             keep: keepM, tds: tdsY, rate: r, cap: cap },
        text: "Post Office Monthly Income Scheme: " + M(dep) + " at " + rp(r) + " pays " + M(monthly) + " a month, " + M(total) + " over " + years + " years; tax on it about " + M(tax) + " a year.",
        csv: [["Deposit", dep], ["Rate %", +(r * 100).toFixed(2)], ["Account", joint ? "Joint, " + holders + " adults" : "Single"], ["Monthly payout", monthly],
          ["A year", yearly], ["Five years", total], ["Tax a year", tax], ["Tax over five years", tax5], ["TDS a year", tdsY]]
      };
    }
  });
})();
