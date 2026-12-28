/* Tax-loss harvesting calculator: which losses to book to cut this year's tax, and which long-term gains to
   book to use the ₹1.25 lakh free limit, with the cost of trading and the tax saved. Tax year 2026-27. */
(function () {
  var T = TB.T, Q = TB.eq;
  var YEAR = TB.tax.YEAR;

  function bucket(ak, tm) { return ak === "eq" ? (tm === "lt" ? "lt112a" : "st111a") : (tm === "lt" ? "lt112" : "stSlab"); }
  var WHAT = { st111a: "short-term, shares and equity funds", lt112a: "long-term, shares and equity funds", stSlab: "short-term, other assets",
    lt112: "long-term, other assets" };

  // ---- BEGIN round-110 I8: the last safe day to sell. The last trading day is the visitor's own: no holiday list is kept here.
  function when(v) {
    var end = (+YEAR.slice(0, 4) + 1) + "-03-31", from = YEAR.slice(0, 4) + "-04-01", W = Q.words;
    var s = Q.valid(v.sdt) ? v.sdt : "", l = Q.valid(v.ltd) ? v.ltd : "", why = "Shares settle the next trading day";
    var out = function (d) { return Q.before(d, from) || Q.before(end, d); };
    if (l && out(l)) return "<b>Check the last trading day.</b> " + W(l) + " is not in tax year " + YEAR + ", which ends on " + W(end) + ".";
    if (s && (Q.before(end, s) || l && Q.before(l, s))) return "<b>Too late for this year.</b> " + W(s) + " is after " + W(l && Q.before(l, s) ? l : end) + (l && Q.before(l, s) ? ", the last trading day you typed." : ", when the tax year ends.");
    if (s && out(s)) return "<b>Check the sale date.</b> " + W(s) + " is not in tax year " + YEAR + ".";
    if (s && l && s === l) return "<b>Cutting it close.</b> " + W(s) + " is the last trading day you typed. " + why + ", which would be after the year ends, and which year the sale counts in could be questioned. Sell at least one trading day earlier.";
    if (s && l) return "<b>Your date is in time.</b> " + why + ", so a sale on " + W(s) + " should settle by " + W(l) + ", the last trading day you typed.";
    if (l) return "<b>Last safe day to sell: the trading day before " + W(l) + ".</b> " + why + ", so that sale settles by then. A day or two earlier leaves room for an order that fails.";
    return "<b>Last safe day to sell: the trading day before the last trading day of the year.</b> " + why + ", and " + W(end) + " can be a market holiday. Your stock exchange’s holiday list has the date.";
  }
  // ---- END round-110 I8

  TB.tool({
    calc: function (v) {
      var pos = [], notes = [];
      // round-110 I8: one total of each kind of loss, typed with or without a minus, stands in for a list of holdings
      var tot = [["tl_st", "st", "Your short-term losses"], ["tl_lt", "lt", "Your long-term losses"]].filter(function (t) { return v[t[0]]; });
      var totAll = Q.sum(tot.map(function (t) { return Math.abs(v[t[0]]); }));
      tot.forEach(function (t) {
        var L = Math.abs(v[t[0]]);
        pos.push({ n: 0, name: t[2], ak: "eq", tm: t[1], ug: -L, vl: (v.tl_vl || 0) * L / totAll, b: bucket("eq", t[1]), tot: true });
      });
      T.list(v, "p").forEach(function (r, k) {
        if (!v._given["ug_" + r._i]) return;
        if (!r.ug) return;
        pos.push({ n: k + 1, name: (r.nm || "").trim() || "Holding " + (k + 1), ak: r.ak === "ot" ? "ot" : "eq", tm: r.tm === "st" ? "st" : "lt",
          ug: r.ug, vl: r.vl || 0, b: bucket(r.ak === "ot" ? "ot" : "eq", r.tm === "st" ? "st" : "lt") });
      });
      var rest = { g: { st111a: v.g_st || 0, stSlab: v.g_sto || 0, lt112a: v.g_lt || 0, lt112: v.g_lto || 0 }, bf: { stl: v.bf_st || 0, ltl: v.bf_lt || 0 } };
      var any = rest.g.st111a || rest.g.stSlab || rest.g.lt112a || rest.g.lt112 || rest.bf.stl || rest.bf.ltl;
      if (!pos.length) return { empty: true, emptySub: any ? "Add the losses you could book, in all, or list your holdings one by one." : "Enter the gains you have booked so far this year, and the losses your holdings show now." };

      var slab = Q.slabRate(v, YEAR), pct = (v.cp || 0) / 100;
      var zero = Q.tax(v, { st111a: 0, stSlab: 0, lt112a: 0, lt112: 0 }, YEAR).total;
      var taxOf = function (g) { return Q.tax(v, Q.net(g, rest.bf, slab).b, YEAR).total; };
      var add = function (g, key, amt) { var o = Object.assign({}, g); o[key] += amt; return o; };
      var cur = Object.assign({}, rest.g);
      var tax0 = taxOf(cur);

      // 1. losses: take the one that saves most tax, then the next, while the tax saved beats the cost of trading.
      var losers = pos.filter(function (p) { return p.ug < 0; }), plan = [], skipped = [], left = losers.slice();
      while (left.length) {
        var best = null, base = taxOf(cur);
        left.forEach(function (p) {
          var full = base - taxOf(add(cur, p.b, p.ug));
          if (full > 0.5 && (!best || full > best.full)) best = { p: p, full: full };
        });
        if (!best) break;
        var p = best.p, L = -p.ug, lo = 0, hi = L;
        for (var it = 0; it < 40; it++) {
          var mid = (lo + hi) / 2;
          if (base - taxOf(add(cur, p.b, -mid)) >= best.full - 0.01) hi = mid; else lo = mid;
        }
        var a = Math.min(L, Math.ceil(hi / 100) * 100);
        var frac = a / L, cost = p.vl * frac * pct, save = base - taxOf(add(cur, p.b, -a));
        left = left.filter(function (x) { return x !== p; });
        if (save - cost <= 0) { skipped.push({ p: p, why: "cost" }); continue; }
        cur = add(cur, p.b, -a);
        plan.push({ p: p, a: a, frac: frac, save: save, cost: cost, rest: L - a });
      }
      left.forEach(function (p) { skipped.push({ p: p, why: "none" }); });
      var afterLoss = taxOf(cur);

      // 2. long-term gains on listed shares and equity funds, up to what is left of the free limit
      var nb = Q.net(cur, rest.bf, slab).b;
      var room = Math.max(0, Q.EXEMPT - Math.max(0, nb.lt112a));
      var gains = pos.filter(function (p) { return p.ug > 0 && p.b === "lt112a"; }).sort(function (x, y) { return y.ug - x.ug; });
      var harvest = [];
      gains.forEach(function (p) {
        if (room <= 0.5) return;
        var a = Math.min(p.ug, room), frac = a / p.ug, cost = p.vl * frac * pct;
        room -= a;
        harvest.push({ p: p, a: a, frac: frac, cost: cost, later: a * Q.SP.ltcg112a * (1 + TB.tax.L.cess) });
        cur = add(cur, "lt112a", a);
      });
      var finalTax = taxOf(cur);
      var gainsTax = tax0 - zero, afterGains = finalTax - zero;
      var saved = Math.max(0, tax0 - afterLoss), costLoss = Q.sum(plan.map(function (x) { return x.cost; }));
      var costGain = Q.sum(harvest.map(function (x) { return x.cost; }));
      var booked = Q.sum(harvest.map(function (x) { return x.a; })), later = Q.sum(harvest.map(function (x) { return x.later; }));
      var cfNow = Q.net(rest.g, rest.bf, slab), cfAfter = Q.net(cur, rest.bf, slab);

      // headline
      var verdict, sub = [];
      if (saved - costLoss > 0.5) verdict = "Worth doing: booking these losses cuts your tax by <em>" + T.money(saved) + "</em>";
      else if (booked > 0) verdict = "You can book <em>" + T.money(booked) + "</em> of long-term gains tax-free";
      else verdict = "No harvest worth doing this year";
      var noVal = plan.length && plan.every(function (x) { return !x.p.vl; }) && pct > 0;
      if (saved > 0.5 && noVal) sub.push("That is before trading costs: it is worth it as long as selling and buying back costs less than this.");
      else if (saved > 0.5) sub.push("Trading costs of about " + T.money(costLoss) + " bring the net saving to " + T.money(saved - costLoss) + ".");
      if (booked > 0) sub.push("Booking " + T.money(booked) + " of long-term gains uses the " + Q.exL() + " free limit and raises your cost, which could cut a later tax bill by up to " + T.money(later) + ".");
      if (verdict.indexOf("No harvest") === 0) {
        if (!losers.length && !gains.length) sub.push("None of your holdings shows a loss, and none is a long-term gain on listed shares or equity funds.");
        else if (skipped.some(function (x) { return x.why === "cost"; })) sub.push("Selling would cost more than it saves.");
        else if (nb.lt112a >= Q.EXEMPT) sub.push("You have already used the " + Q.exL() + " free limit, and no loss would save tax this year.");
        else sub.push("Booking your losses would save no tax this year" + (gainsTax ? "." : ": there is no taxed gain to set them against.") + (losers.length ? " They can still be carried forward if you book them and file on time." : ""));
      }

      var cmp = [{ label: "Tax on your gains so far", value: gainsTax }, { label: "After the plan", value: afterGains, win: afterGains <= gainsTax, bar: gainsTax ? afterGains / gainsTax : 0 }];

      var trows = [];
      plan.forEach(function (x) {
        trows.push([TB.esc(x.p.name), "Sell to book a loss of " + T.money(x.a) + (x.frac < 0.995 ? " (about " + Math.round(x.frac * 100) + "% of " + (x.p.tot ? "that total" : "the holding") + ")" : ""), -x.a, x.save, x.cost]);
      });
      harvest.forEach(function (x) {
        trows.push([TB.esc(x.p.name), "Sell to book a gain of " + T.money(x.a) + (x.frac < 0.995 ? " (about " + Math.round(x.frac * 100) + "% of the holding)" : "") + ", tax-free", x.a, 0, x.cost]);
      });
      skipped.forEach(function (x) {
        if (plan.some(function (y) { return y.p === x.p; })) return;
        trows.push({ cls: "mu", cells: [TB.esc(x.p.name), x.why === "cost" ? "Leave: the tax saved is less than the cost of selling" : "Leave: booking this loss would save no tax this year", x.p.ug, 0, 0] });
      });
      var table = trows.length ? { head: ["Holding", "What to do", "Gain or loss booked", "Tax saved this year", "Trading cost"], rows: trows } : null;

      var rows = [["Tax on your gains so far", gainsTax], ["Tax on them after the plan", afterGains], ["Tax saved this year", saved]];
      if (costLoss || costGain) rows.push(["Estimated cost of selling and buying back", costLoss + costGain]);
      if (booked) rows.push(["Long-term gains booked within the " + Q.exL() + " limit", booked], ["Possible saving on a later sale", later]);
      var cf = cfAfter.cfST + cfAfter.cfLT, cf0 = cfNow.cfST + cfNow.cfLT;
      if (cf > cf0 + 0.5 || cf > 0.5) rows.push(["Losses carried forward after the plan", cf]);

      var hint = [];
      hint.push("<b>Buying back.</b> Indian law has no wash-sale rule for shares, but a sale and repurchase set up only to create a loss can be questioned, and nothing here says it is safe. A purchase in the same trade as the sale can be netted as an intraday trade, which is business income, not a capital loss. The general anti-avoidance rule and the rules on bonus and dividend stripping (section 175) also exist. Ask a CA before large moves.");
      if (plan.some(function (x) { return x.rest > 1; })) hint.push("<b>Part of a loss is left.</b> Booking the whole loss would carry the rest forward; it saves no tax this year but may help against future gains, if your return is filed by the due date.");
      hint.unshift(when(v));
      if (totAll && losers.length > tot.length) hint.push("<b>Totals and a list.</b> You typed a total and also listed holdings with a loss. Both are counted, so leave out of the total any loss you listed.");

      var work = [["Gains so far", "Short-term shares and funds " + T.money(rest.g.st111a) + ", long-term " + T.money(rest.g.lt112a) + (rest.g.stSlab || rest.g.lt112 ? ", other " + T.money(rest.g.stSlab + rest.g.lt112) : ""), rest.g.st111a + rest.g.lt112a + rest.g.stSlab + rest.g.lt112],
        ["Tax on them now", "Losses brought forward are set off first, then the free limit and the rates are applied on top of your other income", gainsTax]];
      plan.forEach(function (x) { work.push(["Book " + TB.esc(x.p.name), "Loss of " + T.money(x.a) + " (" + WHAT[x.p.b] + "). " + (x.p.ug < 0 ? "A short-term loss meets any gain; a long-term loss only long-term gains." : ""), x.save]); });
      work.push(["Room left in the " + Q.exL() + " free limit", T.money(Q.EXEMPT) + " less long-term gains on listed shares and equity funds after the losses", Q.pos(Q.EXEMPT - Math.max(0, nb.lt112a))]);
      harvest.forEach(function (x) { work.push(["Book a gain on " + TB.esc(x.p.name), "Up to the room left; tax now is nil, and your cost for next time goes up by the same amount", x.a]); });
      work.push(["Tax on your gains after the plan", "", afterGains]);

      var csv = [["Holding", "What to do", "Gain or loss booked", "Tax saved this year", "Trading cost"]].concat(trows.map(function (r) {
        var c = Array.isArray(r) ? r : r.cells; return [T.strip(c[0]), c[1], Math.round(c[2]), Math.round(c[3]), Math.round(c[4])]; }));

      return {
        verdict: verdict, sub: sub.join(" "), cmp: cmp, table: table, rows: rows, hint: hint.join("<br>"), work: work, csv: csv,
        notes: ["The plan uses tax year " + YEAR + " (to 31 March 2027). The saving assumes your other income and gains stay as entered. Losses are set off against the gains that cost most tax first."],
        n: { tax0: gainsTax, tax1: afterGains, saved: saved, costLoss: costLoss, costGain: costGain, booked: booked, later: later, lossBooked: Q.sum(plan.map(function (x) { return x.a; })),
          plans: plan.length, harvests: harvest.length, skipped: skipped.length, room: Q.pos(Q.EXEMPT - Math.max(0, nb.lt112a)), cf: cf },
        share: "Tax-loss harvesting could cut my tax by " + T.money(saved) + " this year."
      };
    }
  });
})();
