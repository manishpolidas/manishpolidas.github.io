/* Share capital gains calculator: listed and unlisted shares sold, short or long term, the 31 January 2018
   grandfathering, the ₹1.25 lakh exemption shared with other gains, and the extra tax through TB.tax. */
(function () {
  var T = TB.T, Q = TB.eq;
  var KIND = { listed: "Listed share", offmkt: "Listed share, no STT on purchase", unlisted: "Unlisted share" };

  function stop(msg) { return { empty: true, emptySub: msg }; }
  function and(a) { return a.length < 2 ? a.join("") : a.slice(0, -1).join(", ") + " and " + a[a.length - 1]; }

  // Each sale: what it was, how long held, and what the gain is.
  function sale(r, k, v) {
    var ty = KIND[r.ty] ? r.ty : "listed";
    var months = ty === "unlisted" ? 24 : 12;
    var long = Q.isLong(r.bd, r.sd, months);
    var S = r.qt * r.sp, X = r.sc || 0, B = r.qt * r.bp + (r.bc || 0), cost = B, gf = null;
    if (ty === "listed" && Q.before(r.bd, Q.GF)) {
      if (r.fm > 0) {
        cost = Q.floorCost(B, r.qt * r.fm, S);
        gf = { fmv: r.qt * r.fm, applied: cost !== B };
      } else gf = { missing: true };
    }
    var bucket = ty === "listed" ? (long ? "lt112a" : "st111a") : ty === "offmkt" ? (long ? "lt112" : "st111a") : (long ? "lt112" : "stSlab");
    var label = ({ lt112a: "Long-term, 12.5% over ₹1.25 lakh", st111a: "Short-term, 20%", lt112: "Long-term, 12.5%",
      stSlab: "Short-term, slab rate" })[bucket];
    return { n: k + 1, name: (r.nm || "").trim(), ty: ty, long: long, months: months, S: S, X: X, B: B, cost: cost, gf: gf,
      gain: S - X - cost, bucket: bucket, label: label, held: Q.held(r.bd, r.sd), bd: r.bd, sd: r.sd, qt: r.qt, bp: r.bp, sp: r.sp,
      bc: r.bc || 0 };
  }

  TB.tool({
    // round 116 J3: back to the income tax calculator's boxes, which take gains after losses
    render: function (r) {
      if (TB.giveBack) TB.giveBack.offer(r.empty ? null : { stcg111a: r.n.st111a, ltcg112a: r.n.lt112a, ltcg112: r.n.lt112, stcgslab: r.n.stSlab });
    },
    calc: function (v) {
      var rows = [], notes = [], inh = Q.inherited(v);
      Q.relabel(inh, { bd: "Previous owner’s purchase date", bp: "Previous owner’s cost a share", bc: "Previous owner’s charges when buying" });
      T.list(v, "s").forEach(function (r, k) {
        var g = function (key) { return !!v._given[key + "_" + r._i]; };
        if (!(r.bd || r.sd || g("qt") || g("bp") || g("sp"))) return;
        var miss = [];
        if (!Q.valid(r.bd)) miss.push("the purchase date");
        if (!Q.valid(r.sd)) miss.push("the sale date");
        if (!(r.qt > 0)) miss.push("the quantity");
        if (!g("bp")) miss.push("the buy price");
        if (!g("sp")) miss.push("the sell price");
        if (miss.length) { notes.push("Sale " + (k + 1) + " is not counted yet: add " + and(miss) + "."); return; }
        rows.push({ r: r, k: k });
      });
      if (!rows.length) return stop(notes.length ? notes[0] : "Add a sale: the dates you bought and sold, the quantity and the two prices.");

      var sales = [], years = {};
      for (var i = 0; i < rows.length; i++) {
        var r = rows[i].r, k = rows[i].k;
        if (Q.day(r.sd) < Q.day(r.bd)) return stop("Sale " + (k + 1) + ": the sale date is before the purchase date. Check the two dates.");
        if (Q.before(r.sd, Q.NEWRATES)) return stop("Sale " + (k + 1) + " is before 23 July 2024, when today’s capital gains rates began. This calculator covers sales on or after that date.");
        sales.push(sale(r, k, v));
        years[Q.taxYear(r.sd)] = 1;
      }
      var ykeys = Object.keys(years);
      if (ykeys.length > 1) return stop("Your sales fall in different tax years (" + and(ykeys.sort()) + "). Each year has its own ₹1.25 lakh exemption and slabs, so enter one year’s sales at a time.");
      var year = Q.yearOf(sales[0].sd), beyond = Q.taxYear(sales[0].sd) !== year;

      var g = { st111a: 0, stSlab: 0, lt112a: 0, lt112: 0 };
      sales.forEach(function (s) { g[s.bucket] += s.gain; });
      var rest = Q.rest(v);
      var d = Q.delta(v, rest, Q.plus(rest, g), year);
      var n1 = d.n1, extra = d.extra, free = Math.min(n1.b.lt112a, Q.EXEMPT), cf = n1.cfST + n1.cfLT;
      var totalGain = Q.sum(sales.map(function (s) { return s.gain; }));

      // headline
      var hl = Q.headline(d, totalGain, "sales"), sub = hl.sub, verdict = hl.verdict;
      if (beyond) sub.push("This sale falls after tax year " + year + "; the figures use the " + year + " slabs.");

      // table
      var trows = sales.map(function (s) {
        return [s.name ? TB.esc(s.name) : "Sale " + s.n, s.held, s.label, s.cost, s.S - s.X, s.gain];
      });
      var table = { head: ["Sale", "Held", "Taxed as", "Cost", "Sale value less charges", "Gain or loss"], rows: trows,
        foot: ["Total", "", "", Q.sum(sales.map(function (s) { return s.cost; })), Q.sum(sales.map(function (s) { return s.S - s.X; })), totalGain] };

      var out = Q.typeRows(d, { st111a: "Short-term, listed shares (20%)", stSlab: "Short-term, unlisted shares (your slab rate)",
        lt112a: "Long-term, listed shares", lt112: "Long-term, unlisted shares (12.5%)" });

      // hints
      var hint = [];
      sales.forEach(function (s) {
        if (s.gf && s.gf.missing) hint.push("<b>Sale " + s.n + " was bought before 1 February 2018.</b> Add the highest price on 31 January 2018 under “Charges and the 2018 price” and your cost may rise, which cuts the gain.");
        else if (s.gf && s.gf.applied) hint.push("<b>Sale " + s.n + ":</b> the cost is raised from " + T.money(s.B) + " to " + T.money(s.cost) + " because of the 31 January 2018 value.");
      });
      var today = Q.today();
      sales.forEach(function (s) {
        if (!s.long && s.gain > 0 && s.ty !== "unlisted" && !Q.before(s.sd, today)) {
          var from = Q.longFrom(s.bd, s.months), left = Math.round(Q.day(from) - Q.day(s.sd));
          if (left > 0 && left <= 120) hint.push("<b>Sale " + s.n + " is " + left + (left === 1 ? " day" : " days") + " short of long-term.</b> Sold on or after " + Q.words(from) + ", the gain would be taxed at 12.5% instead of 20%.");
        }
      });
      if (inh) hint.push(Q.INH_NOTE);
      notes.forEach(function (x) { hint.push(x); });

      // work
      var work = [];
      sales.forEach(function (s) {
        var how = s.qt + " × " + T.money(s.sp) + " = " + T.money(s.S) + " sale" + (s.X ? ", less " + T.money(s.X) + " charges" : "") +
          "; cost " + s.qt + " × " + T.money(s.bp) + (s.bc ? " + " + T.money(s.bc) + " charges" : "") + " = " + T.money(s.B) +
          (s.gf && s.gf.applied ? ", raised to " + T.money(s.cost) + " for 31 January 2018" : "") + ". Held " + s.held + ": " + s.label.toLowerCase() + ".";
        work.push([(s.name ? TB.esc(s.name) : "Sale " + s.n), how, s.gain]);
      });
      if (v.oth_lt || v.oth_st) work.push(["Other gains you entered", "Long-term " + T.money(v.oth_lt || 0) + ", short-term " + T.money(v.oth_st || 0) + ". They count towards the same limits.", (v.oth_lt || 0) + (v.oth_st || 0)]);
      work = work.concat(Q.workTail(d));

      var csv = [["Sale", "Bought", "Sold", "Quantity", "Held", "Taxed as", "Cost", "Sale value less charges", "Gain or loss"]].concat(sales.map(function (s) {
        return [s.name || "Sale " + s.n, s.bd, s.sd, s.qt, s.held, s.label, Math.round(s.cost), Math.round(s.S - s.X), Math.round(s.gain)];
      }), [["Extra tax", "", "", "", "", "", "", "", Math.round(extra)]]);

      return {
        verdict: verdict, sub: sub.join(" "), table: table, rows: out, next: Q.next(totalGain),
        hint: hint.length ? hint.join("<br>") : "", work: work, csv: csv,
        notes: ["STT (securities transaction tax) is not deducted from the gain. Short-term gains need STT on the sale; long-term gains on listed shares need it on the purchase as well, with exceptions the government has notified. Rates are for sales from 23 July 2024."],
        n: { gain: totalGain, st111a: n1.b.st111a, stSlab: n1.b.stSlab, lt112a: n1.b.lt112a, lt112: n1.b.lt112, free: free, tax: extra, with: d.t1.total, without: d.t0.total,
          cf: cf, g1: sales[0].gain, long1: sales[0].long ? 1 : 0 },
        share: "Tax on my share sales for " + year + ": " + T.money(extra) + " on gains of " + T.money(totalGain) + "."
      };
    }
  });
})();
