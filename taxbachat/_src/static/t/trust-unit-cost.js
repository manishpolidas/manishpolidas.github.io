/* REIT and InvIT unit cost tracker (tools/trust_unit_cost.py). Income-tax Act, 2025: 92(2)(k), a repayment is taxed only as far as the
   total repaid on the unit since issue is above the issue price; 72(4), the rest comes off the cost. Taking min(repayment, A - B) payout
   by payout is A - B - C, because C is what the earlier payouts already bore. Gain at the sale date; tax from TB.tax.compute. */
(function () {
  var T = TB.T, Q = TB.eq, M = T.money, SLUG = "business-trust-unit-cost-tracker", START = "2023-04-01";   // START: see the module
  var r2 = function (x) { return Math.round(x * 100) / 100; };
  // A per-unit amount, with paise when it has them: ₹97.65, ₹100.
  var pu = function (x) {
    var p = Math.round(Math.max(0, x) * 100), w = Math.floor(p / 100);
    p -= w * 100;
    return TB.inr(w, true) + (p ? "." + (p < 10 ? "0" : "") + p : "");
  };
  var stop = function (s) { return { empty: true, emptySub: s, n: { cost: -1, spec: 0, gain: 0, tax: 0 } }; };

  function calc(v) {
    var g = v._given || {}, iss = Q.pos(v.iss), qty = Q.pos(v.qty), cpu = Q.pos(v.cpu), prev = Q.pos(v.prev), today = Q.today();
    if (!iss) return stop("Enter the issue price per unit.");
    if (!qty) return stop("Enter how many units you bought.");
    if (!g.cpu) return stop("Enter what you paid per unit.");
    var bd = Q.valid(v.bd) ? v.bd : "", sold = v.sp > 0, sd = sold ? (Q.valid(v.sd) ? v.sd : today) : "", sq = sold ? Q.pos(v.sq) || qty : 0, notes = [];
    if (sq > qty) return stop("Enter no more units sold than the " + qty + " you bought.");
    if (sold && bd && Q.before(sd, bd)) return stop("Enter a sale date after the date you bought.");

    var pay = [], miss = 0, early = 0, late = 0;
    T.list(v, "pay").forEach(function (r) {
      var x = { d: r.pd, rep: Q.pos(r.pr), inc: Q.pos(r.pi), ex: Q.pos(r.px) };
      if (!(x.rep || x.inc || x.ex)) return;
      if (!Q.valid(x.d)) { miss++; return; }
      if (bd && Q.before(x.d, bd)) { early++; return; }
      if (sold && sq === qty && Q.before(sd, x.d)) { late++; return; }
      pay.push(x);
    });
    if (!pay.length && !miss && !early && !late) return stop("Enter at least one payout.");
    if (!pay.length) return stop(miss ? "Add the date of each payout." : "Enter payouts received while you held the units. Check the dates.");
    pay.sort(function (a, b) { return Q.day(a.d) - Q.day(b.d); });

    // Payout by payout, per unit. A: repaid since issue. After a part sale, later payouts are on the units left.
    var A = prev, cost = cpu, costSale = cpu, over = 0, overSale = 0, spec = 0, specYr = 0, inc = 0, ex = 0, cut = 0, old = false, up = false, Y = TB.year();
    pay.forEach(function (x) {
      var after = sold && Q.before(sd, x.d), n = after ? qty - sq : qty;
      A += x.rep;
      x.A = A;
      var above = Math.min(x.rep, Math.max(0, A - iss));
      if (above > 1e-9 && Q.before(x.d, START)) old = true;
      x.tax = Q.before(x.d, START) ? 0 : above;
      x.cut = x.rep - x.tax;
      over += Math.max(0, x.cut - cost);
      cost = Math.max(0, cost - x.cut);
      x.cost = cost;
      if (!after) { costSale = cost; overSale = over; }
      spec += x.tax * n; cut += x.cut * n; inc += x.inc * n; ex += x.ex * n;
      if (Q.taxYear(x.d) === Y) specYr += x.tax * n;
      if (Q.before(today, x.d)) up = true;
    });
    spec = Math.round(spec); specYr = Math.round(specYr); inc = Math.round(inc); ex = Math.round(ex); cut = Math.round(cut);

    // Tax the extra income adds this year, then the tax the gain adds on top.
    var base = { regime: v.regime === "old" ? "old" : "new", age: v.age || 0, resident: v.res !== "nr", year: Y, std: 0, other: Q.pos(v.inc), ltcg112a: Q.pos(v.og) };
    var total = function (add) {
      var o = Object.assign({}, base);
      Object.keys(add).forEach(function (k) { o[k] = (o[k] || 0) + add[k]; });
      return TB.tax.compute(o).total;
    };
    var taxS = specYr ? Math.max(0, total({ other: specYr }) - total({})) : 0;

    var gain = 0, plain = 0, long = false, taxG = 0, rated = false, X = Q.pos(v.sc), rows = [], work = [], hint = [];
    if (sold) {
      gain = Math.round(sq * v.sp - X - sq * costSale);
      plain = Math.round(sq * v.sp - X - sq * cpu);
      long = !!bd && Q.isLong(bd, sd, 12);
      rated = !!bd && !Q.before(sd, Q.NEWRATES);
      if (rated && gain > 0) {
        var key = v.stt === "no" ? (long ? "ltcg112" : "other") : long ? "ltcg112a" : "stcg111a", a0 = {}, a1 = {};
        if (specYr && Q.taxYear(sd) === Y) a0.other = a1.other = specYr;
        a1[key] = (a1[key] || 0) + gain;
        taxG = Math.max(0, total(a1) - total(a0));
      }
    }

    var left = Math.max(0, iss - A), unsold = !sold || sq < qty, verdict, sub;
    if (sold) {
      verdict = gain < 0 ? "A loss of <em>" + M(-gain) + "</em> on the sale" : "Your gain on the sale is <em>" + M(gain) + "</em>";
      sub = "Your cost at the sale is " + pu(costSale) + " a unit, not the " + pu(cpu) + " you paid.";
      if (costSale >= cpu) sub = "No repayment came off your cost before the sale, so it is still the " + pu(cpu) + " a unit you paid.";
      else if (gain !== plain) hint.push("Using the price you paid would " + (plain < 0 && gain >= 0 ? "show a loss of " + M(-plain) : "put the result " + M(gain - plain) + " too low") + ". Check that your broker’s report uses the reduced cost.");
    } else {
      verdict = "Your cost is now <em>" + pu(cost) + "</em> a unit";
      sub = cut ? "You paid " + pu(cpu) + ". Repayments that were not taxed brought it down." : "None of the payouts reduced it.";
    }
    if (left > 0.004) hint.push("Another " + pu(left) + " a unit can be repaid before any repayment is taxed.");
    else hint.push("Repayments have reached the issue price. Each further repayment is taxed in full at your slab rate and no longer cuts your cost.");

    rows.push(["Cost per unit you paid", pu(cpu)]);
    if (sold) rows.push(["Cost per unit at the sale", pu(costSale)]);
    if (unsold) rows.push([sold ? "Cost per unit of the units you still hold" : "Cost per unit now", pu(cost)]);
    rows.push(["Repayments that cut your cost", cut], ["Repayments taxed above the issue price", spec]);
    if (specYr) rows.push(["Tax on that part, " + Y, taxS]);
    if (sold) {
      rows.push(["Gain or loss on the sale", gain]);
      if (bd) rows.push(["Kind of " + (gain < 0 ? "loss" : "gain"), long ? "Long-term" : "Short-term"]);
      if (rated && gain > 0) rows.push(["Tax on the gain", taxG]);
    }
    if (inc) rows.push(["Interest, rent and taxable dividend received", inc]);
    if (ex) rows.push(["Exempt part received", ex]);

    if (sold) {
      work.push(["Sale price", sq + " × " + pu(v.sp), Math.round(sq * v.sp)]);
      if (X) work.push(["Charges", "On the sale", -Math.round(X)]);
      work.push(["Cost of the units sold", sq + " × " + pu(costSale), -Math.round(sq * costSale)], ["Gain or loss", "What is left", gain]);
    }

    if (!bd) notes.push("Add the date you bought the units" + (sold ? " to see whether the gain is long-term and the tax on it." : " to check that each payout is yours."));
    if (sold && bd && !rated) notes.push("The sale was before 23 July 2024, when other rates applied, so no tax is shown.");
    if (sold && rated && gain > 0 && Q.taxYear(sd) !== Y) notes.push("The sale is in " + Q.taxYear(sd) + ". The tax shown uses " + Y + " rates and may differ.");
    if (sold && rated && gain > 0) notes.push(v.stt === "no" ? (long ? "Without STT, the long-term rate is " + Q.pc(Q.SP.ltcg112) + " and there is no yearly tax-free amount." : "Without STT, a short-term gain is taxed at your slab rate.")
      : long ? "Long-term gains with STT paid are taxed at " + Q.pc(Q.SP.ltcg112a) + " above " + Q.exL() + " a year, shared with your other listed shares and equity funds." : "Short-term gains with STT paid are taxed at " + Q.pc(Q.SP.stcg111a) + ".");
    if (sold && gain < 0) notes.push("A capital loss can be set off against other capital gains, and carried forward if you file on time. No tax is saved in the figures here.");
    if (spec > specYr) notes.push(M(spec - specYr) + " of the taxed part belongs to other tax years. Check that it was in the return for each year.");
    if (over > 0.004) notes.push("Repayments were " + pu(over) + " a unit more than your cost" + (sold && overSale < over ? " (some after the sale)" : "") + ". The Act does not say how that extra is treated. The cost is shown as nil: ask a chartered accountant.");
    if (prev > iss) notes.push("Repayments before you bought were already above the issue price. This assumes the part above was taxed in the earlier holders’ hands.");
    if (old) notes.push("A repayment before April 2023 went above the issue price. It is not shown as taxed, because we understand the rule began with 2023-24.");
    if (bd && Q.before(bd, Q.GF)) notes.push("You bought before February 2018. The value on 31 January 2018 may raise your cost for a long-term gain. It is not used here.");
    if (miss) notes.push(miss + (miss === 1 ? " payout is" : " payouts are") + " left out for want of a date.");
    if (early) notes.push(early + (early === 1 ? " payout is" : " payouts are") + " dated before you bought and left out. Add those repayments to “Repaid per unit before you bought”.");
    if (late) notes.push(late + (late === 1 ? " payout is" : " payouts are") + " dated after you sold all the units and left out. If the right to it arose before the sale, ask how it changes your cost.");
    if (up) notes.push("A payout has a date still to come. The figures assume it is paid as entered.");

    var head = ["Payout", "Tax year", "Repaid per unit", "Repaid since issue", "Taxed per unit", "Off your cost", "Cost after"];
    var tr = pay.map(function (x) {
      return { cls: x.tax > 0.004 ? "hi" : "", cells: [Q.words(x.d), Q.taxYear(x.d), pu(x.rep), pu(x.A), pu(x.tax), pu(x.cut), pu(x.cost)] };
    });
    var todo = ["Keep each year’s statement from the trust: it shows how the payout was split."];
    if (specYr) todo.push("Show " + M(specYr) + " as income from other sources in your " + Y + " return.");
    if (sold) todo.push("Report the sale with the reduced cost of " + pu(costSale) + " a unit.");
    if (unsold) todo.push("Note your cost of " + pu(cost) + " a unit for the day you sell.");

    return {
      verdict: verdict, sub: sub, hint: hint.join("<br>"), rows: rows, table: { head: head, rows: tr }, work: work, notes: notes,
      next: "<p><b>What to do</b></p><ul><li>" + todo.join("</li><li>") + "</li></ul>",
      n: { cost: r2(cost), costSale: sold ? r2(costSale) : -1, cut: cut, spec: spec, specYr: specYr, taxS: taxS, gain: gain, long: long ? 1 : 0, taxG: taxG, tax: taxS + taxG,
        left: r2(left), over: r2(over), inc: inc, ex: ex, used: pay.length },
      text: T.strip(verdict) + ". " + sub,
      csv: [head].concat(tr.map(function (r) { return r.cells; }))
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
