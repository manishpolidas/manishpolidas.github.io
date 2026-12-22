/* Mutual fund tax calculator: gains on equity, debt, gold, international and other funds, by fund type and
   dates, with IDCW (dividends) added, through TB.tax. */
(function () {
  var T = TB.T, Q = TB.eq;
  var NAME = { eq: "Equity-oriented", debt: "Debt", etf: "Listed ETF", other: "Other fund" };

  function stop(msg) { return { empty: true, emptySub: msg }; }

  function redeem(r, k, inh) {
    var ty = NAME[r.ty] ? r.ty : "eq";
    var f = Q.fund(ty, r.bd, r.sd), asked = false;
    // Debt fund units inherited or gifted: whether the 1 April 2023 rule looks at the previous owner's purchase date is
    // not settled, so the date you got the units is used (the previous owner's date if you left it blank).
    if (inh && ty === "debt" && Q.valid(r.rd)) f = Q.fund(ty, r.rd, r.sd);
    else if (inh && ty === "debt") asked = true;
    var S = r.rv, X = r.xl || 0, B = r.ci, cost = B, gf = null;
    if (ty === "eq" && Q.before(r.bd, Q.GF)) {
      if (r.fm > 0) { cost = Q.floorCost(B, r.fm, S); gf = { applied: cost !== B }; }
      else gf = { missing: true };
    }
    return { n: k + 1, name: (r.nm || "").trim(), ty: ty, f: f, S: S, X: X, B: B, cost: cost, gf: gf, gain: S - X - cost,
      held: Q.held(r.bd, r.sd), bd: r.bd, sd: r.sd, rd: inh && ty === "debt" ? r.rd : "", asked: asked };
  }

  TB.tool({
    calc: function (v) {
      var rows = [], notes = [], inh = Q.inherited(v);
      Q.relabel(inh, { bd: "Previous owner’s purchase date", ci: "Previous owner’s cost" });
      T.list(v, "m").forEach(function (r, k) {
        var g = function (key) { return !!v._given[key + "_" + r._i]; };
        if (!(r.bd || r.sd || g("ci") || g("rv"))) return;
        var miss = [];
        if (!Q.valid(r.bd)) miss.push("the purchase date");
        if (!Q.valid(r.sd)) miss.push("the redemption date");
        if (!g("ci")) miss.push("the amount invested");
        if (!g("rv")) miss.push("the redemption value");
        if (miss.length) { notes.push("Redemption " + (k + 1) + " is not counted yet: add " + Q.and(miss) + "."); return; }
        rows.push({ r: r, k: k });
      });
      if (!rows.length && !v.idcw) return stop(notes.length ? notes[0] : "Add a redemption: the fund type, the dates you bought and sold, what you invested and what you received.");
      var sales = [], years = {};
      for (var i = 0; i < rows.length; i++) {
        var r = rows[i].r, k = rows[i].k;
        if (Q.day(r.sd) < Q.day(r.bd)) return stop("Redemption " + (k + 1) + ": the redemption date is before the purchase date. Check the two dates.");
        if (Q.before(r.sd, Q.NEWRATES)) return stop("Redemption " + (k + 1) + " is before 23 July 2024, when today’s capital gains rates began. This calculator covers redemptions on or after that date.");
        sales.push(redeem(r, k, inh));
        years[Q.taxYear(r.sd)] = 1;
      }
      if (Object.keys(years).length > 1) return stop("Your redemptions fall in different tax years (" + Q.and(Object.keys(years).sort()) + "). Each year has its own ₹1.25 lakh exemption and slabs, so enter one year at a time.");
      var year = sales.length ? Q.yearOf(sales[0].sd) : TB.tax.YEAR;
      var beyond = sales.length && Q.taxYear(sales[0].sd) !== year;

      var g = { st111a: 0, stSlab: 0, lt112a: 0, lt112: 0 };
      sales.forEach(function (s) { g[s.f.bucket] += s.gain; });
      var idcw = v.idcw || 0, more = { div: idcw };
      var rest = Q.rest(v);
      var d = Q.delta(v, rest, Q.plus(rest, g), year, more);
      var idcwTax = idcw ? Q.tax(v, d.n0.b, year, more).total - Q.tax(v, d.n0.b, year, { div: 0 }).total : 0;
      var totalGain = Q.sum(sales.map(function (s) { return s.gain; }));
      var free = Math.min(d.n1.b.lt112a, Q.EXEMPT), cf = d.n1.cfST + d.n1.cfLT;

      var hl = sales.length ? Q.headline(d, totalGain, "redemptions") : { verdict: "Tax on your IDCW: <em>" + T.money(idcwTax) + "</em>", sub: [] };
      var sub = hl.sub, verdict = hl.verdict;
      if (sales.length && idcw) sub.push("Your IDCW adds " + T.money(idcwTax) + " more, taxed at your slab rate.");
      if (beyond) sub.push("This redemption falls after tax year " + year + "; the figures use the " + year + " slabs.");

      var table = sales.length ? { head: ["Fund", "Held", "Taxed as", "Cost", "Value less exit load", "Gain or loss"],
        rows: sales.map(function (s) {
          return [(s.name ? TB.esc(s.name) : "Redemption " + s.n) + " <small>(" + NAME[s.ty] + ")</small>", s.held, s.f.label, s.cost, s.S - s.X, s.gain];
        }),
        foot: ["Total", "", "", Q.sum(sales.map(function (s) { return s.cost; })), Q.sum(sales.map(function (s) { return s.S - s.X; })), totalGain] } : null;

      var out = sales.length ? Q.typeRows(d, { st111a: "Short-term, equity funds (20%)", stSlab: "Slab rate: debt funds and short-term gains on other funds",
        lt112a: "Long-term, equity funds", lt112: "Long-term, other funds (12.5%)" }) : [];
      if (idcw) out.splice(Math.max(0, out.length - 3), 0, ["IDCW received, taxed at your slab rate", idcw], ["Extra tax on the IDCW", idcwTax]);
      if (!sales.length) out.push(["Your tax with the IDCW", d.t1.total], ["Your tax without it", d.t1.total - idcwTax], ["Extra tax on the IDCW", idcwTax]);

      var hint = [];
      sales.forEach(function (s) {
        if (s.gf && s.gf.missing) hint.push("<b>Redemption " + s.n + " was bought before 1 February 2018.</b> Add the value of those units on 31 January 2018 (units × NAV) under “Exit load and the 2018 value” and your cost may rise, which cuts the gain.");
        else if (s.gf && s.gf.applied) hint.push("<b>Redemption " + s.n + ":</b> the cost is raised from " + T.money(s.B) + " to " + T.money(s.cost) + " because of the 31 January 2018 value.");
        if (inh && s.ty === "debt") hint.push("<b>Redemption " + s.n + ":</b> the 1 April 2023 rule for debt fund units is counted from the date you got the units" + (s.asked ? " (add it under “Exit load and the 2018 value”; until then the previous owner’s purchase date is used)" : "") + ". Whether the previous owner’s purchase date counts instead is not settled here, so check with a chartered accountant.");
        if (s.ty === "debt" && !inh && !Q.before(s.bd, Q.DEBT)) hint.push("<b>Redemption " + s.n + ":</b> debt fund units bought from 1 April 2023 are taxed at your slab rate however long you held them. The holding period makes no difference (section 76 of the Income-tax Act, 2025).");
        if (s.ty === "etf" && !s.f.long && s.gain > 0 && !Q.before(s.sd, Q.today())) {
          var from = Q.longFrom(s.bd, 12), left = Math.round(Q.day(from) - Q.day(s.sd));
          if (left > 0 && left <= 120) hint.push("<b>Redemption " + s.n + " is " + left + (left === 1 ? " day" : " days") + " short of long-term.</b> Sold on or after " + Q.words(from) + ", the gain would be taxed at 12.5% instead of your slab rate.");
        }
        if ((s.ty === "eq") && !s.f.long && s.gain > 0 && !Q.before(s.sd, Q.today())) {
          var f2 = Q.longFrom(s.bd, 12), l2 = Math.round(Q.day(f2) - Q.day(s.sd));
          if (l2 > 0 && l2 <= 120) hint.push("<b>Redemption " + s.n + " is " + l2 + (l2 === 1 ? " day" : " days") + " short of long-term.</b> Sold on or after " + Q.words(f2) + ", the gain would be taxed at 12.5% instead of 20%.");
        }
      });
      if (inh) hint.push(Q.INH_NOTE);
      if (idcw > 10000) hint.push("<b>TDS on IDCW.</b> A fund house that pays you more than ₹10,000 of IDCW in the year deducts 10% tax. Check the credit in your AIS and Form 26AS.");
      notes.forEach(function (x) { hint.push(x); });

      var work = [];
      sales.forEach(function (s) {
        var how = "Value " + T.money(s.S) + (s.X ? ", less " + T.money(s.X) + " exit load" : "") + "; cost " + T.money(s.B) +
          (s.gf && s.gf.applied ? ", raised to " + T.money(s.cost) + " for 31 January 2018" : "") + ". Held " + s.held + ": " + s.f.label.toLowerCase() + ".";
        work.push([(s.name ? TB.esc(s.name) : "Redemption " + s.n) + " (" + NAME[s.ty] + ")", how, s.gain]);
      });
      if (sales.length) work = work.concat(Q.workTail(d));
      if (idcw) work.push(["IDCW", "Added to your income at slab rates; no interest on a loan can be deducted from it from 2026-27", idcwTax]);

      var csv = [["Fund", "Type", "Bought", "Sold", "Held", "Taxed as", "Cost", "Value less exit load", "Gain or loss"]].concat(sales.map(function (s) {
        return [s.name || "Redemption " + s.n, NAME[s.ty], s.bd, s.sd, s.held, s.f.label, Math.round(s.cost), Math.round(s.S - s.X), Math.round(s.gain)];
      }), [["Extra tax", "", "", "", "", "", "", "", Math.round(d.extra + idcwTax)]]);

      return {
        verdict: verdict, sub: sub.join(" "), table: table, rows: out, html: Q.next(totalGain, [["swp-tax-calculator", "Taking a monthly income instead? Tax on an SWP"]]), hint: hint.join("<br>"), work: work, csv: csv,
        notes: ["Fund types follow the law, not the fund house’s label: the factsheet’s portfolio shows whether a fund holds 65% or more in Indian shares, or more than 65% in debt and money market instruments. STT on redemption is not deductible."],
        n: { gain: totalGain, st111a: d.n1.b.st111a, stSlab: d.n1.b.stSlab, lt112a: d.n1.b.lt112a, lt112: d.n1.b.lt112, free: free,
          tax: d.extra, idcwTax: idcwTax, cf: cf, g1: sales.length ? sales[0].gain : 0, long1: sales.length && sales[0].f.long ? 1 : 0 },
        share: "Tax on my mutual fund redemptions for " + year + ": " + T.money(d.extra + idcwTax) + "."
      };
    }
  });
})();
