/* Sovereign Gold Bond exit route (tools/sgb_exit.py): RBI redemption against a sale on the exchange, after tax. Section 70(1)(x) of
   the Income-tax Act, 2025 as replaced by the Finance Act, 2026, section 43: exempt only for an individual who held from original
   issue till maturity. Other exits are capital gains, long-term after 12 months. Tax: TB.prop.extra (TB.tax.compute). */
(function () {
  var T = TB.T, P = TB.prop, M = P.M, FROM = "2026-04-01", LIFE = 96, CAP = 1e11;
  var pos = P.pos, stop = function (s) { return { empty: true, emptySub: s }; };

  // One exit: what is left after tax. intr is interest received by waiting for this exit.
  function exit(base, got, cost, costs, lt, exempt, intr) {
    var gain = got - cost - costs, add = { other: intr };
    if (!exempt && gain > 0) { if (lt) add.ltcg112 = gain; else add.other += gain; }
    var tax = P.extra(base, add).tax;
    return { got: got, gain: gain, tax: tax, net: got - costs + intr - tax, lt: lt, exempt: exempt };
  }

  P.add("sovereign-gold-bond-exit-route", {
    calc: function (v) {
      var units = pos(v.units), uc = pos(v.ucost), rp = pos(v.rprice), mp = pos(v.mprice), need = [];
      if (!P.valid(v.bdate)) need.push("the date you got the bond");
      if (!units) need.push("the units");
      if (!uc) need.push("the cost of one unit");
      if (!P.valid(v.rdate)) need.push("the redemption date");
      if (!rp) need.push("the RBI price");
      if (!P.valid(v.mdate)) need.push("the exchange sale date");
      if (!mp) need.push("the exchange price");
      if (need.length) return stop("Enter " + need.join(", ") + " to compare the two exits.");
      if (units * Math.max(uc, rp, mp) > CAP) return stop("Enter smaller amounts. One of these is too large to work with.");
      if (v.rdate < FROM || v.mdate < FROM) return stop("Enter exit dates from 1 April 2026. For an earlier exit, use the gold tax calculator.");
      if (v.rdate <= v.bdate || v.mdate <= v.bdate) return stop("Enter exit dates that are after the date you got the bond.");
      var how = v.how === "mkt" || v.how === "inh" ? v.how : "orig", mat = v.rkind !== "early", intr = pos(v.intr), charges = pos(v.mcost);
      var full = P.addMonths(v.bdate, LIFE);
      if (how === "orig" && mat && v.rdate < P.addMonths(full, -1)) return stop("Choose early redemption, or check the dates. A bond issued on " + P.day(v.bdate) + " would normally mature around " + P.day(full) + ".");

      var base = P.income(v, P.yearName(P.LATEST)), cost = units * uc, exempt = how === "orig" && mat;
      var rl = P.longer(v.bdate, v.rdate, 12), ml = P.longer(v.bdate, v.mdate, 12);
      var r = exit(base, units * rp, cost, 0, rl, exempt, intr), m = exit(base, units * mp, cost, charges, ml, false, 0);
      var diff = Math.round(r.net) - Math.round(m.net);

      // The exchange price a unit that leaves as much as the RBI route. What is left rises with the price, so halve the gap.
      var lo = 0, hi = (r.net + charges + cost) / units * 3, i, mid;
      for (i = 0; i < 50; i++) { mid = (lo + hi) / 2; if (exit(base, units * mid, cost, charges, ml, false, 0).net < r.net) lo = mid; else hi = mid; }
      var match = Math.ceil(hi - 1e-6);

      var way = function (x) { return x.gain <= 0 ? "No gain to tax" : x.exempt ? "Tax-free" : x.lt ? "Taxed as long-term" : "Taxed at your slab rates"; };
      var verdict = diff > 0 ? "Redeeming with the RBI leaves you <em>" + M(diff) + "</em> more" : diff < 0 ? "Selling on the exchange leaves you <em>" + M(-diff) + "</em> more" : "Both exits leave you <em>the same</em>";
      var sub = "After tax: " + M(r.net) + " from the RBI, " + M(m.net) + " from the exchange.";
      var hint = "The exchange would have to pay about <b>" + M(match) + "</b> a unit to match the RBI.";
      var notes = [];
      if (exempt) notes.push("The RBI gain is tax-free because you applied at issue and would hold to maturity. Keep the allotment letter or holding statement.");
      else if (how === "mkt") notes.push("You bought the bond on the exchange, so the RBI gain is taxed even at maturity.");
      else if (how === "inh") notes.push("For an inherited or gifted bond, the Act does not say clearly whether redemption at maturity is tax-free. It is taxed here, to be careful. The previous owner’s cost and dates are used.");
      else notes.push("Early redemption with the RBI has been taxed since 1 April 2026, even if you applied at issue.");
      if (how === "orig" && !mat && v.rdate < P.addMonths(v.bdate, 60)) notes.push("Early redemption normally opens only after the fifth year. Check with your bank or broker that this date is allowed.");
      if (how === "orig" && !mat) notes.push("If you hold to maturity, around " + P.day(full) + ", the gain would be tax-free under the current rule.");
      if (v.rdate > v.mdate && P.addMonths(v.mdate, 1) < v.rdate) notes.push("The RBI money comes later, on " + P.day(v.rdate) + ". What you could earn on the exchange money until then is not counted.");
      if (m.gain < 0) notes.push("The exchange sale makes a loss of " + M(-m.gain) + ". It may be set off against other capital gains, which is not counted here.");
      if (exempt && r.gain < 0) notes.push("A loss on a tax-free redemption generally can’t be set off.");
      if (P.fy(v.rdate) > P.LATEST || P.fy(v.mdate) > P.LATEST) notes.push("An exit after 31 March " + (P.LATEST + 1) + " is worked out at " + P.yearName(P.LATEST) + " rates. A later Budget can change them.");

      var g = function (x) { return x.gain < 0 ? "Loss of " + M(-x.gain) : M(x.gain); };
      var head = ["", "RBI redemption", "Exchange sale"], t = [
        ["Date", P.day(v.rdate), P.day(v.mdate)], ["You receive", M(r.got), M(m.got)], ["Charges", M(0), M(charges)], ["Cost of the bond", M(cost), M(cost)], ["Gain", g(r), g(m)], ["How the gain is taxed", way(r), way(m)]];
      if (intr) t.push(["Interest while you wait", M(intr), M(0)]);
      t.push([intr ? "Tax on the gain and that interest" : "Tax on the gain", M(r.tax), M(m.tax)], ["Left after tax", M(r.net), M(m.net)]);
      return {
        verdict: verdict, sub: sub, hint: hint, notes: notes,
        rows: [["Left after tax, RBI", r.net], ["Left after tax, exchange", m.net], ["Tax, RBI", r.tax], ["Tax, exchange", m.tax], ["Exchange price that matches the RBI, a unit", match]],
        table: { head: head, rows: t.map(function (x, k) { return { cls: k === t.length - 1 ? "hi" : "", cells: x }; }) },
        next: "<p><b>What to do</b></p><ul><li>Check today’s exchange bids against " + M(match) + " a unit.</li><li>" + (exempt ? "Confirm the maturity date and your bank details with the bank, post office or broker that holds the bond." : "For early redemption, ask your bank, post office or broker for the last date to apply.") + "</li><li>Report the gain" + (exempt ? ", or the tax-free redemption," : "") + " in your return for the year of the exit.</li></ul>",
        n: { rnet: r.net, mnet: m.net, rtax: r.tax, mtax: m.tax, diff: diff, match: match, exempt: exempt ? 1 : 0, rgain: r.gain, mgain: m.gain, mlt: ml ? 1 : 0 },
        text: T.strip(verdict) + ". " + sub, csv: [head].concat(t)
      };
    }
  });
})();
