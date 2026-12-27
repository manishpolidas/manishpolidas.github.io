/* Tax-free gain room: how much more gain a resident can book this tax year with no tax, from the ₹1.25 lakh free
   limit (section 198(2)) and the unused basic exemption (sections 196(2), 197(2), 198(3)), and how much of each
   holding to sell. Built on the tax-loss harvesting engine in eq-common.js (Q.net, Q.tax, Q.slabRate): the room is
   the largest gain whose extra tax, worked out by TB.tax, is nil. Tax year 2026-27. */
(function () {
  var T = TB.T, Q = TB.eq;
  var YEAR = TB.tax.YEAR, L = TB.tax.L;
  var ORDER = ["lt112a", "lt112", "st111a", "stSlab"];
  var WHAT = { lt112a: "long-term gains on listed shares and equity funds", lt112: "other long-term gains",
    st111a: "short-term gains on listed shares and equity funds", stSlab: "gains taxed at slab rates" };
  var SHORT = { lt112a: "Long-term, listed shares and equity funds", lt112: "Long-term, other assets",
    st111a: "Short-term, listed shares and equity funds", stSlab: "Taxed at slab rates (debt funds and other short-term)" };

  function add(g, key, amt) { var o = Object.assign({}, g); o[key] += amt; return o; }

  // ---- BEGIN round-90: units to sell, and the check on the sale date
  // How many of the units held fit in a gain of a: rounded down, to whole units if the holding is in whole units, else
  // to 3 decimals as fund units are. Every unit is taken to carry the same gain.
  function fit(p, a) {
    if (a >= p.ug) return p.un;
    var k = p.un % 1 ? 1000 : 1;
    return Math.floor(p.un * a / p.ug * k + 1e-6) / k;
  }
  function qty(n) { return n.toLocaleString("en-IN", { maximumFractionDigits: 3 }); }
  function unit(n) { return n === 1 ? " unit" : " units"; }

  // The dates are the visitor's own: no trading day or holiday is worked out here.
  function dateCheck(v) {
    var ok = function (d) { return Q.valid(d) ? d : ""; }, s = ok(v.sdt), l = ok(v.ltd), t = ok(v.stl);
    if (!s && !l && !t) return null;
    var from = YEAR.slice(0, 4) + "-04-01", end = (+YEAR.slice(0, 4) + 1) + "-03-31";
    var out = function (d) { return Q.before(d, from) || Q.before(end, d); };
    if (l && out(l)) return { k: "check", t: "<b>Check the last trading day.</b> " + Q.words(l) + " is not in tax year " + YEAR + ", which ends on " + Q.words(end) + "." };
    if (s && out(s)) return { k: Q.before(end, s) ? "late" : "check", t: "<b>" + (Q.before(end, s) ? "Too late for this year." : "Check the sale date.") + "</b> " + Q.words(s) + " is not in tax year " + YEAR + ", so a sale then does not use this year’s room." };
    if (s && l && Q.before(l, s)) return { k: "late", t: "<b>Too late for this year.</b> You plan to sell on " + Q.words(s) + ", after the last trading day you typed, " + Q.words(l) + "." };
    if (s && t && Q.before(t, s)) return { k: "check", t: "<b>Check the settlement date.</b> " + Q.words(t) + " is before the sale on " + Q.words(s) + "." };
    if (t && Q.before(end, t)) return { k: "risk", t: "<b>Cutting it close.</b> This sale settles on " + Q.words(t) + ", after the tax year ends on " + Q.words(end) + ". Which year it counts in could be questioned, so an earlier sale is safer." };
    if (s && l && s === l) return { k: "risk", t: "<b>Cutting it close.</b> " + Q.words(s) + " is the last trading day you typed. If the order fails, there is no second try this year, and it may settle after the year ends." };
    if (s && l) return { k: "ok", t: "<b>Your date is in time.</b> " + Q.words(s) + " is before the last trading day you typed, " + Q.words(l) + "." + (t ? "" : " Check when it settles too.") };
    if (s) return { k: "ask", t: "<b>Look up the last trading day.</b> Your date, " + Q.words(s) + ", is in tax year " + YEAR + ", but the market may be shut then. Type the last trading day from your exchange’s holiday list." };
    return { k: "ask", t: "<b>Add the day you plan to sell</b> to check it" + (l ? " against " + Q.words(l) : "") + "." };
  }
  // ---- END round-90

  TB.tool({
    calc: function (v) {
      var rest = { g: { st111a: v.g_st || 0, stSlab: v.g_sto || 0, lt112a: v.g_lt || 0, lt112: v.g_lto || 0 }, bf: { stl: v.bf_st || 0, ltl: v.bf_lt || 0 } };
      var pos = [], losers = 0;
      T.list(v, "p").forEach(function (r, k) {
        if (!v._given["ug_" + r._i] || !r.ug) return;
        if (r.ug < 0) { losers++; return; }
        var kd = ORDER.indexOf(r.kd) >= 0 ? r.kd : "lt112a";
        pos.push({ n: k + 1, name: (r.nm || "").trim() || "Holding " + (k + 1), b: kd, ug: r.ug, vl: r.vl || 0, un: r.un > 0 ? +r.un : 0 });
      });
      var any = rest.g.st111a || rest.g.stSlab || rest.g.lt112a || rest.g.lt112 || rest.bf.stl || rest.bf.ltl;
      if (!v._given.inc && !any && !pos.length && !losers) return { empty: true };

      var res = v.res !== "nr", slab = Q.slabRate(v, YEAR), pct = (v.cp || 0) / 100;
      var taxOf = function (g) { return Q.tax(v, Q.net(g, rest.bf, slab).b, YEAR).total; };
      var zero = taxOf({ st111a: 0, stSlab: 0, lt112a: 0, lt112: 0 });
      var cur = Object.assign({}, rest.g);
      var tax0 = taxOf(cur);

      // The picture now: TB.tax's own figures for the basic exemption and what the gains so far already use of it.
      var nb0 = Q.net(cur, rest.bf, slab).b, c0 = Q.tax(v, nb0, YEAR);
      var basicGap = res ? Math.max(0, c0.basic - c0.normal) : 0;
      var shortLeft = Math.max(0, basicGap - c0.shortfallUsed);
      var exLeft = Math.max(0, Q.EXEMPT - Math.max(0, nb0.lt112a));
      var Y = TB.tax.rebateFor(YEAR);

      // Largest extra gain of one kind, up to cap, on which TB.tax adds no tax. Tax is monotone in the gain, so a
      // binary search finds it; TB.tax rounds the tax to the rupee, so the answer is snapped to the limit it hits
      // (free limit, basic exemption, rebate limit) when it is within a few rupees of one.
      function room(g, key, cap) {
        var base = taxOf(g), lo = 0, hi = cap == null ? 5e7 : cap;
        if (taxOf(add(g, key, hi)) - base <= 0) return hi;
        for (var i = 0; i < 60 && hi - lo > 0.01; i++) {
          var mid = (lo + hi) / 2;
          if (taxOf(add(g, key, mid)) - base <= 0) lo = mid; else hi = mid;
        }
        var nb = Q.net(g, rest.bf, slab).b, c = Q.tax(v, nb, YEAR);
        var gap = res ? Math.max(0, c.basic - c.normal) : 0, sl = Math.max(0, gap - c.shortfallUsed);
        var el = Math.max(0, Q.EXEMPT - Math.max(0, nb.lt112a));
        var cands = [sl, el + sl, el, Y.upto - c.ti, L.rebateOld - c.ti, gap, Y.upto - c.normal, L.rebateOld - c.normal];
        var hit = null;
        cands.forEach(function (x) { if (x >= 0 && x <= lo + 0.01 && lo - x < 6 && (hit === null || x > hit)) hit = x; });
        return Math.max(0, hit === null ? Math.floor(lo) : Math.round(hit));
      }

      var rooms = {};
      ORDER.forEach(function (k) { rooms[k] = room(cur, k); });
      var R = rooms.lt112a;

      // From the holdings: long-term gains on listed shares and equity funds first (only they use the free limit),
      // then other long-term, short-term on shares, and gains at slab rates.
      var plan = [], left = [];
      ORDER.forEach(function (k) {
        pos.filter(function (p) { return p.b === k; }).sort(function (x, y) { return y.ug - x.ug; }).forEach(function (p) {
          var a = room(cur, p.b, p.ug);
          if (a < 1) { left.push(p); return; }
          var n = 0;   // round 90: with the units held typed, the gain is that of the units that fit
          if (p.un) {
            n = fit(p, a);
            if (!n) { p.small = true; left.push(p); return; }
            a = p.ug * n / p.un;
          }
          var frac = a / p.ug, cost = p.vl * frac * pct;
          var later = p.b === "lt112a" || p.b === "lt112" ? a * Q.SP.ltcg112a * (1 + L.cess) : 0;
          cur = add(cur, p.b, a);
          plan.push({ p: p, a: a, frac: frac, cost: cost, later: later, n: n });
        });
      });
      var tax1 = taxOf(cur);
      var booked = Q.sum(plan.map(function (x) { return x.a; })), cost = Q.sum(plan.map(function (x) { return x.cost; }));
      var later = Q.sum(plan.map(function (x) { return x.later; }));
      var after = room(cur, "lt112a");

      // Which limit sets the room for long-term gains on shares and equity funds
      var why;
      if (R <= 0) why = "none";
      else if (Math.abs(R - (exLeft + shortLeft)) < 1) why = shortLeft > 0 ? "both" : "free";
      else if (R < exLeft + shortLeft) why = "rebate";
      else why = "other";

      var verdict, sub = [];
      if (booked > 0) verdict = "Book <em>" + T.money(booked) + "</em> of gains tax-free before 31 March";
      else if (R > 0) verdict = "Room for <em>" + T.money(R) + "</em> of tax-free long-term gains this year";
      else verdict = "No tax-free room left this year";
      if (why === "both") sub.push(exLeft > 0 ? "That is the " + T.money(exLeft) + " left of the " + Q.exL() + " free limit plus " + T.money(shortLeft) + " of your basic exemption that your other income leaves unused." : "You have used the " + Q.exL() + " free limit; this is the basic exemption your other income leaves unused.");
      else if (why === "free") sub.push(res ? "That is what is left of the " + Q.exL() + " free limit; your other income uses all of your basic exemption." : "That is what is left of the " + Q.exL() + " free limit. A non-resident cannot use the basic exemption against gains.");
      else if (why === "rebate") sub.push("More would take your total income over " + T.lakh(Y.upto) + ", and the rebate on the tax on your other income would start to shrink.");
      else if (why === "none") sub.push(exLeft > 0 ? "Any gain now would add tax." : "You have used the " + Q.exL() + " free limit, and your other income uses the basic exemption.");
      if (booked > 0 && R > 0 && booked < R - 0.5 && plan.every(function (x) { return x.frac > 0.995; })) sub.push("You have " + T.money(after) + " of room left after that.");
      if (zero > 0 && tax0 - zero === 0 && R > 0) sub.push("You pay tax on your other income; these gains would add none.");

      var rows = [];
      rows.push(["Basic exemption your other income leaves unused", res ? basicGap : 0]);
      if (c0.shortfallUsed) rows.push(["Of which used by gains booked so far", -c0.shortfallUsed]);
      rows.push(["Left of the " + Q.exL() + " free limit", exLeft]);
      rows.push(["Tax-free room for long-term gains on shares and equity funds", R]);
      if (booked) {
        rows.push(["Gains to book from your holdings", booked]);
        if (cost) rows.push(["Estimated cost of selling and buying back", cost]);
        if (later) rows.push(["Possible saving on a later sale", later]);
        rows.push(["Room left after that", after]);
      }
      rows.push(["Tax on your gains so far", tax0 - zero], ["Tax on them after the plan", tax1 - zero]);

      var krows = ORDER.map(function (k) { return [SHORT[k], rooms[k]]; });
      var table = { head: ["If you book only this kind of gain", "Tax-free up to"], rows: krows };
      var ptable = null;
      if (plan.length || left.length) {
        var pr = [];
        plan.forEach(function (x) {
          pr.push([TB.esc(x.p.name), (x.n ? "Sell " + qty(x.n) + " of " + qty(x.p.un) + unit(x.p.un) + " to book " : "Sell to book ") + T.money(x.a) + (x.frac < 0.995 ? " (about " + Math.round(x.frac * 100) + "% of the holding)" : " (all of it)"), x.a, x.cost]);
        });
        left.forEach(function (p) { pr.push({ cls: "mu", cells: [TB.esc(p.name), p.small ? "Leave: the gain on one unit is more than the room left" : "Leave: no tax-free room left for " + WHAT[p.b], 0, 0] }); });
        ptable = { head: ["Holding", "What to do", "Gain booked tax-free", "Trading cost"], rows: pr };
      }

      var hint = [], dc = dateCheck(v), units = plan.some(function (x) { return x.n; });
      if (dc && (dc.k === "late" || dc.k === "risk")) sub.push(dc.t);   // round 90: a warning goes under the headline
      else if (dc) hint.push(dc.t);
      if (!res) hint.push("<b>Non-resident.</b> Sections 196(2), 197(2) and 198(3) let only a resident individual or HUF use the unused basic exemption against these gains, so your room is the free limit at most.");
      hint.push("<b>The kinds share one room.</b> The table shows each kind on its own; the basic exemption goes once, against the gains taxed at the highest rate first.");
      if (losers) hint.push("<b>Holdings with a loss are left out here.</b> Booking a loss is set off against your gains; the <a href=\"../tax-loss-harvesting-calculator/\">tax-loss harvesting calculator</a> works out which to book.");
      hint.push("Sell a few trading days before 31 March and buy back the next trading day, not the same day. Indian law has no wash-sale rule, but a sale arranged only for a tax benefit can be questioned.");

      var work = [
        ["Basic exemption unused", res ? "The basic exemption limit of your regime less your other income (sections 196(2), 197(2), 198(3); residents only)" : "None: you are non-resident", res ? basicGap : 0],
        ["Used by gains so far", "Set against the gains taxed at the highest rate first", -c0.shortfallUsed],
        ["Free limit left", T.money(Q.EXEMPT) + " less long-term gains on listed shares and equity funds booked so far (section 198(2))", exLeft],
        ["Room found by TB.tax", "The largest long-term gain on shares and equity funds that adds no tax, with the rebate, surcharge and cess", R]
      ];
      plan.forEach(function (x) { work.push(["Book " + TB.esc(x.p.name), "Up to the room left for " + WHAT[x.p.b] + (x.n ? ": " + qty(x.n) + " of " + qty(x.p.un) + unit(x.p.un) + ", rounded down" : ""), x.a]); });
      work.push(["Extra tax after the plan", "", tax1 - tax0]);

      var csv = [["Holding", "What to do", "Gain booked tax-free", "Trading cost"]].concat(plan.map(function (x) {
        return [x.p.name, "Sell " + (x.n ? qty(x.n) + unit(x.n) : Math.round(x.frac * 100) + "%"), Math.round(x.a), Math.round(x.cost)]; }));

      return {
        verdict: verdict, sub: sub.join(" "), rows: rows, table: ptable || table, hint: hint.join("<br>"), work: work, csv: csv,
        notes: ["Tax year " + YEAR + ". " + (ptable ? "Tax-free room by kind of gain: " + krows.map(function (r) { return r[0].toLowerCase() + " " + T.money(r[1]); }).join("; ") + ". " : "") + "Assumes your other income stays as entered."].concat(units ? ["The number to sell takes every unit to carry the same gain. A demat account or fund sells the oldest units first, and their gain can be larger: check it in the <a href=\"../demat-fifo-lot-picker/\">demat lot picker</a> before you sell."] : []),
        n: { room: R, exLeft: exLeft, shortLeft: shortLeft, basicGap: basicGap, roomSt: rooms.st111a, roomLto: rooms.lt112, roomSlab: rooms.stSlab,
          booked: booked, cost: cost, later: later, after: after, plans: plan.length, left: left.length, losers: losers, units: plan.length ? plan[0].n : 0, date: dc ? dc.k : "",
          tax0: tax0 - zero, tax1: tax1 - zero, extra: tax1 - tax0, why: why },
        share: "I can book " + T.money(booked || R) + " of gains tax-free this year."
      };
    }
  });
})();
