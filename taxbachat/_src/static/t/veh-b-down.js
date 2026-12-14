/* Vehicle down payment planner: the down payment your savings grow into by the date you buy, the loan and EMI that
   leaves, and buying now with a bigger loan against waiting. Sums in veh-b-lib.js. */
(function () {
  var T = TB.T, L = TB.loan, V = TB.vehb, M = T.money, R = Math.round;
  var PH = { rate: function (d) { return d.rate; }, ten: function (d) { return d.ten / 12; }, ltv: function (d) { return d.ltv; } };

  // Months from today to an ISO date, at least 0.
  function monthsTo(iso) {
    var x = /^(\d{4})-(\d{2})-(\d{2})/.exec(iso || "");
    if (!x) return null;
    var now = new Date(), t = new Date(+x[1], +x[2] - 1, +x[3]);
    return Math.max(0, Math.round(((t - now) / 864e5) / 30.4375));
  }

  TB.tool({
    render: function (r, v, ctx) { V.wire(ctx, V.defaults(v.vt), PH); },
    calc: function (v) {
      var d = V.defaults(v.vt);
      if (!(v.price > 0)) return { empty: true, emptySub: "Enter the on-road price of the vehicle you are saving for, at today’s prices." };
      var dm = monthsTo(v.when), mo = dm != null ? dm : v._given.mo ? Math.round(v.mo) : null;
      if (mo == null) return { empty: true, emptySub: "Enter how many months until you buy, or pick the date." };
      if (mo > 240) return { empty: true, emptySub: "Enter 240 months (20 years) or fewer." };
      var m = V.months(v, d), n = m.n;
      if (n < 1) return { empty: true, emptySub: "Enter a tenure of at least 1 month." };
      if (n > 120) return { empty: true, emptySub: "Enter a tenure of 10 years (120 months) or less." };
      var rate = v._given.rate ? v.rate : d.rate, ltv = v._given.ltv ? v.ltv : d.ltv, ret = v.ret || 0, infl = v.infl || 0;
      if (rate > 50) return { empty: true, emptySub: "That rate looks too high: enter the yearly rate in per cent, such as 9.5." };
      if (!(ltv > 0) || ltv > 100) return { empty: true, emptySub: "Enter the share of the price your lender funds, from 1 to 100 per cent." };
      if (ret > 50) return { empty: true, emptySub: "That return looks too high: enter the yearly return in per cent, such as 6." };
      var i = ret / 1200, sav = v.sav || 0, ms = v.ms || 0;
      var fv = function (t) { return i ? sav * Math.pow(1 + i, t) + (ms * (Math.pow(1 + i, t) - 1)) / i : sav + ms * t; };
      var pr = function (t) { return v.price * Math.pow(1 + infl / 100, t / 12); };

      // Buying after t months with whatever has been saved by then (never more than the price).
      var plan = function (t) {
        var P = pr(t), dp = Math.min(fv(t), P), want = P - dp, loan = Math.min(want, (P * ltv) / 100), top = want - loan;
        var emi = loan > 0 ? L.emi(loan, rate, n) : 0, int = emi * n - loan;
        return { t: t, price: P, dp: dp, loan: loan, top: top, emi: emi, int: int, total: P + int };
      };
      var now = plan(0), end = plan(mo);
      var pts = [0, Math.round(mo / 4), Math.round(mo / 2), Math.round((3 * mo) / 4), mo].filter(function (x, k, a) { return a.indexOf(x) === k; }).sort(function (a, b) { return a - b; });
      var plans = pts.map(plan);
      var dpt = v._given.dpt ? v.dpt : 20, reach = null;
      for (var t = 0; t <= 240; t++) { if (fv(t) >= (pr(t) * dpt) / 100 - 1e-9) { reach = t; break; } }

      var work = [["Savings by the date", "Today’s savings grown at " + V.rt(ret) + " a year (" + V.rt(ret / 12, 3) + " a month) for " + mo + " months, plus " + M(ms) + " added at the end of each month", end.dp],
        ["Vehicle price then", M(v.price) + (infl ? " raised " + V.rt(infl) + " a year for " + +(mo / 12).toFixed(2) + " years" : " (no price rise assumed)"), end.price],
        ["Loan needed", "The price less the down payment, kept within the lender’s " + ltv + "% funding share", end.loan],
        ["EMI", "Standard formula on that loan at " + V.rt(rate) + " for " + n + " months", end.emi],
        ["Interest", "All the EMIs less the loan", end.int],
        ["Buying now instead", "Your savings of " + M(sav) + " as the down payment, on today’s price of " + M(v.price), now.emi]];

      var saved = now.int - end.int, extra = end.total - now.total;
      var r = {
        verdict: mo > 0 ? "In " + L.span(mo) + " you could put down <em>" + M(end.dp) + "</em>" : "Buying now, your down payment is <em>" + M(end.dp) + "</em>",
        sub: end.loan > 0 ? "That leaves a loan of " + V.lk(end.loan) + " and an EMI of " + M(end.emi) + " over " + L.span(n) + " at " + V.rt(rate) + "." : "That covers the whole price: no loan needed.",
        cmp: mo > 0 ? [{ label: "Buy now", value: now.emi, rows: [["Down payment", now.dp], ["Loan", now.loan], ["Total interest", now.int], ["Price plus interest", now.total]] },
          { label: "Buy in " + L.span(mo), value: end.emi, win: saved > 0 && extra <= 0, rows: [["Down payment", end.dp], ["Loan", end.loan], ["Total interest", end.int], ["Price plus interest", end.total]] }] : null,
        table: { head: ["Buy after", "Down payment", "Vehicle price", "Loan", "EMI", "Total interest", "Price plus interest"],
          rows: plans.map(function (p) { return { cls: p.t === mo ? "hi" : "", cells: [p.t === 0 ? "Now" : L.span(p.t), p.dp, p.price, p.loan, p.emi, p.int, p.total]}; }) },
        work: work,
        hint: (mo > 0 ? "Waiting " + L.span(mo) + " " + (saved >= 0 ? "saves " + M(saved) + " of interest" : "adds " + M(-saved) + " of interest") + ", but " +
          (extra > 0.5 ? "the price you pay (price plus interest) is " + M(extra) + " higher because of the price rise." : extra < -0.5 ? "the price you pay (price plus interest) is " + M(-extra) + " lower." : "the price plus interest is about the same.") + " It also leaves you without the vehicle meanwhile, which this does not put a figure on. " : "") +
          (reach != null ? "A down payment of " + dpt + "% of the price is reached in " + (reach ? L.span(reach) : "no time: you already have it") + "." : "A down payment of " + dpt + "% is not reached within 20 years at this saving rate.") +
          (end.top > 0.5 ? " At the date, your savings fall " + M(end.top) + " short of what the lender would need up front, so you would have to find that too." : ""),
        notes: ["Returns are not guaranteed and tax on them is not counted. The rate, tenure and loan-to-value left blank use examples for the kind of vehicle, not current offers; the lender’s terms are in your loan agreement. Prices of the vehicle, road tax and insurance change: edit the price rise to suit.",
          "For the full month-by-month schedule on the loan, use the <a href=\"" + TB.base + "vehicle-loan-emi-calculator/\">vehicle loan EMI calculator</a>."],
        csv: [["Buy after (months)", "Down payment", "Vehicle price", "Loan", "EMI", "Total interest", "Price plus interest"]].concat(plans.map(function (p) {
          return [p.t, R(p.dp), R(p.price), R(p.loan), R(p.emi), R(p.int), R(p.total)];
        })),
        n: { dp: R(end.dp), price: R(end.price), loan: R(end.loan), emi: R(end.emi), int: R(end.int), total: R(end.total), nowEmi: R(now.emi), nowInt: R(now.int), nowLoan: R(now.loan),
          saved: R(saved), extra: R(extra), reach: reach == null ? -1 : reach, top: R(end.top), rows: plans.length, months: mo },
        share: "Saving for a vehicle: in " + L.span(mo) + " I could put down about " + V.lk(end.dp) + "."
      };
      if (!r.cmp) delete r.cmp;
      return r;
    }
  });
})();
