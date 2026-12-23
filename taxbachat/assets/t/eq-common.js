/* Shares and mutual funds: what the five equity calculators share (dates and holding periods, fund types,
   set-off of capital losses, and tax on the gains through TB.tax). Loaded before each eq-*.js script. */
(function () {
  var TB = window.TB;
  var Q = (TB.eq = {});
  var DAY = 864e5;
  var MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];

  // Rates and the yearly exemption come from tax.js (TB.tax.SPECIAL, TB.tax.L), so a Budget change is made there once.
  Q.SP = {};                  // special rates by key: stcg111a, ltcg112a, ltcg112, ltcg112idx, ...
  TB.tax.SPECIAL.forEach(function (s) { Q.SP[s.key] = s.rate; });
  Q.EXEMPT = TB.tax.L.ltcgExempt;   // long-term gains on listed shares and equity funds that are tax-free each year
  Q.pc = function (r) { return TB.T.pct(r, 1); };       // 0.125 -> "12.5%"
  Q.exL = function () { return TB.T.lakh(Q.EXEMPT); };  // "₹1.25 lakh"
  Q.NEWRATES = "2024-07-23";  // today's capital gains rates apply to transfers from this date
  Q.GF = "2018-02-01";        // shares and units bought before this date get the 31 January 2018 value as a floor
  Q.SPEC_END = "2025-04-01";  // from this sale date the 12.5% long-term rule (after 24 months) covers other funds too
  Q.DEBT = "2023-04-01";      // debt fund units bought from this date are taxed at slab rates whatever the holding

  // ---- dates, as "YYYY-MM-DD"
  function ymd(s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s || "");
    if (!m) return null;
    var y = +m[1], mo = +m[2], d = +m[3], t = new Date(Date.UTC(y, mo - 1, d));
    return t.getUTCFullYear() === y && t.getUTCMonth() === mo - 1 && t.getUTCDate() === d ? [y, mo, d] : null;
  }
  Q.valid = function (s) { return !!ymd(s); };
  Q.day = function (s) { var a = ymd(s); return a ? Date.UTC(a[0], a[1] - 1, a[2]) / DAY : NaN; };
  Q.iso = function (n) { return new Date(n * DAY).toISOString().slice(0, 10); };
  Q.before = function (a, b) { return Q.day(a) < Q.day(b); };
  Q.today = function () { return TB.todayIST(); };
  Q.words = function (s) { var a = ymd(s); return a ? a[2] + " " + MON[a[1] - 1] + " " + a[0] : ""; };
  // The same day n months later; when the month is shorter the last day of it.
  Q.addMonths = function (s, n) {
    var a = ymd(s);
    if (!a) return "";
    var t = a[1] - 1 + n, y = a[0] + Math.floor(t / 12), m = ((t % 12) + 12) % 12;
    var last = new Date(Date.UTC(y, m + 1, 0)).getUTCDate();
    return Q.iso(Date.UTC(y, m, Math.min(a[2], last)) / DAY);
  };
  // Held for more than n months on the day of sale: long-term. Held for n months or less: short-term.
  Q.isLong = function (buy, sell, n) { return Q.day(sell) > Q.day(Q.addMonths(buy, n)); };
  Q.longFrom = function (buy, n) { return Q.iso(Q.day(Q.addMonths(buy, n)) + 1); };
  // "1 year 2 months 5 days"
  Q.held = function (buy, sell) {
    var a = ymd(buy), b = ymd(sell);
    if (!a || !b) return "";
    var months = (b[0] - a[0]) * 12 + (b[1] - a[1]);
    if (Q.day(Q.addMonths(buy, months)) > Q.day(sell)) months -= 1;
    var days = Math.round(Q.day(sell) - Q.day(Q.addMonths(buy, months)));
    var y = Math.floor(months / 12), m = months % 12, out = [];
    if (y) out.push(y + (y === 1 ? " year" : " years"));
    if (m) out.push(m + (m === 1 ? " month" : " months"));
    if (days || !out.length) out.push(days + (days === 1 ? " day" : " days"));
    return out.join(" ");
  };
  // Tax year of a date: "2026-27"
  Q.taxYear = function (s) {
    var a = ymd(s);
    if (!a) return "";
    var y = a[1] >= 4 ? a[0] : a[0] - 1;
    return y + "-" + String((y + 1) % 100).padStart(2, "0");
  };
  Q.yearOf = function (s) { var y = Q.taxYear(s); return TB.tax.YEARS.indexOf(y) >= 0 ? y : TB.tax.YEAR; };

  // ---- the rest of the person's picture
  Q.rate = function (r) { return r ? TB.T.pct(r, 1) : "0%"; };
  Q.pos = function (x) { return Math.max(0, x || 0); };

  // The tax on the next rupee of slab income, used to decide which short-term gains a loss should meet first.
  Q.slabRate = function (v, year) {
    return TB.tax.marginal({ regime: v.regime === "old" ? "old" : "new", age: v.age, resident: v.res !== "nr",
      year: year, std: 0, other: v.inc || 0 }, 10000);
  };

  // Set off capital losses against gains. g holds the year's result in each bucket, a loss as a minus:
  //   st111a   short-term, listed shares and equity funds (20%)
  //   stSlab   short-term, anything else (slab rates)
  //   lt112a   long-term, listed shares and equity funds (12.5% above 1.25 lakh)
  //   lt112    long-term, anything else (12.5%)
  // bf: losses brought forward {stl, ltl}, as plus numbers. A short-term loss can meet any gain, a long-term
  // loss only long-term gains. Losses are set off against the gains that cost most tax first (sections 108 and 111).
  // Returns the gains left to tax, and the losses left to carry forward.
  Q.net = function (g, bf, slab) {
    var b = { st111a: 0, stSlab: 0, lt112a: 0, lt112: 0 }, stl = 0, ltl = 0;
    Object.keys(b).forEach(function (k) {
      var x = +g[k] || 0;
      if (x >= 0) b[k] = x;
      else if (k.indexOf("st") === 0) stl -= x;
      else ltl -= x;
    });
    stl += (bf && bf.stl) || 0;
    ltl += (bf && bf.ltl) || 0;
    var curStl = stl, curLtl = ltl;
    var segs = [
      { k: "stSlab", lt: false, cap: b.stSlab, rate: slab == null ? 0.3 : slab / 1.04 },
      { k: "st111a", lt: false, cap: b.st111a, rate: Q.SP.stcg111a },
      { k: "lt112", lt: true, cap: b.lt112, rate: Q.SP.ltcg112 },
      { k: "lt112a", lt: true, cap: Math.max(0, b.lt112a - Q.EXEMPT), rate: Q.SP.ltcg112a },
      { k: "lt112a", lt: true, cap: Math.min(b.lt112a, Q.EXEMPT), rate: 0 }
    ];
    var take = function (pool, list) {
      list.slice().sort(function (x, y) { return y.rate - x.rate; }).forEach(function (s) {
        var t = Math.min(pool, s.cap);
        s.cap -= t; pool -= t;
      });
      return pool;
    };
    ltl = take(ltl, segs.filter(function (s) { return s.lt; }));
    stl = take(stl, segs);
    var out = { st111a: 0, stSlab: 0, lt112a: 0, lt112: 0 };
    segs.forEach(function (s) { out[s.k] += s.cap; });
    return { b: out, cfST: stl, cfLT: ltl, usedST: curStl - stl, usedLT: curLtl - ltl };
  };

  // Tax for the year with these gains (already set off) on top of the person's other income.
  Q.tax = function (v, b, year, more) {
    more = more || {};
    return TB.tax.compute({
      regime: v.regime === "old" ? "old" : "new", age: v.age, resident: v.res !== "nr", year: year, std: 0,
      other: (v.inc || 0) + (b.stSlab || 0) + (more.other || 0), div: more.div || 0,
      stcg111a: b.st111a || 0, ltcg112a: b.lt112a || 0, ltcg112: b.lt112 || 0
    });
  };

  // What the gains add to the tax bill. before: gains already booked or earned elsewhere; after: those and these.
  // Each is {g, bf} for Q.net. Returns the extra tax and both computations.
  Q.delta = function (v, before, after, year, more) {
    var slab = Q.slabRate(v, year);
    var n0 = Q.net(before.g, before.bf, slab), n1 = Q.net(after.g, after.bf, slab);
    var t0 = Q.tax(v, n0.b, year, more), t1 = Q.tax(v, n1.b, year, more);
    return { extra: t1.total - t0.total, t0: t0, t1: t1, n0: n0, n1: n1, slab: slab };
  };


  // ---- the headline and the rows under it, shared by the calculators that sell things
  // d is the result of Q.delta, gain the total gain or loss in rupees, noun "sales" or "redemptions".
  Q.headline = function (d, gain, noun) {
    var T = TB.T, b = d.n1.b, extra = d.extra, cf = d.n1.cfST + d.n1.cfLT, sub = [], verdict;
    var taxable = b.st111a + b.stSlab + b.lt112a + b.lt112;
    if (extra > 0) {
      verdict = "Tax on these " + noun + ": <em>" + T.money(extra) + "</em>";
      if (gain > 0) sub.push("That is " + T.pct(extra / gain, 1) + " of the " + T.money(gain) + " you gained.");
    } else if (gain < 0) {
      verdict = "A loss of <em>" + T.money(-gain) + "</em>, so no tax";
    } else {
      verdict = "<em>No tax</em> on these " + noun;
      if (taxable <= 0) sub.push("Losses cancel the gains.");
      else if (b.st111a + b.stSlab + b.lt112 === 0 && b.lt112a <= Q.EXEMPT) sub.push("The gains are long-term gains on listed shares and equity funds, within the " + Q.exL() + " a year that is tax-free.");
      else sub.push("Your other income is low enough that the unused basic exemption or the rebate covers the tax.");
    }
    if (extra > 0 && b.lt112a > 0 && b.lt112a <= Q.EXEMPT) sub.push("Your long-term gains on listed shares and equity funds are inside the " + Q.exL() + " free limit.");
    if (cf > 0) sub.push("A loss of " + T.money(cf) + " carries forward for 8 years if you file your return by the due date.");
    return { verdict: verdict, sub: sub };
  };
  // The figures under the headline: gains by type, what is free, the tax with and without.
  Q.typeRows = function (d, names) {
    var b = d.n1.b, free = Math.min(b.lt112a, Q.EXEMPT), out = [];
    names = names || {};
    if (b.st111a) out.push([names.st111a || "Short-term, listed shares and equity funds (" + Q.pc(Q.SP.stcg111a) + ")", b.st111a]);
    if (b.stSlab) out.push([names.stSlab || "Short-term, taxed at your slab rate", b.stSlab]);
    if (b.lt112a) out.push([names.lt112a || "Long-term, listed shares and equity funds", b.lt112a]);
    if (b.lt112a) out.push(["Of which tax-free, up to " + Q.exL() + " a year", -free]);
    if (b.lt112) out.push([names.lt112 || "Long-term, other assets (" + Q.pc(Q.SP.ltcg112) + ")", b.lt112]);
    out.push(["Your tax with these gains", d.t1.total], ["Your tax without them", d.t0.total], ["Extra tax", d.extra]);
    return out;
  };
  // The last steps of "How we worked it out".
  Q.workTail = function (d) {
    var T = TB.T, n1 = d.n1, b = n1.b, free = Math.min(b.lt112a, Q.EXEMPT), w = [];
    if (n1.usedST || n1.usedLT) w.push(["Losses set off", "A short-term loss meets any gain, a long-term loss only long-term gains. Brought-forward losses work the same way.", -(n1.usedST + n1.usedLT)]);
    if (b.lt112a) w.push(["Tax-free long-term gains on listed shares and equity funds", "The first " + T.money(Q.EXEMPT) + " a year (section 198 of the Income-tax Act, 2025; 112A before)", -free]);
    w.push(["Tax on your income and these gains", "Slabs, special rates, rebate, surcharge and cess, worked out by the same engine as the slab calculator", d.t1.total]);
    w.push(["Less tax without them", "Your other income, and any other gains you entered", -d.t0.total]);
    w.push(["Extra tax", "", d.extra]);
    return w;
  };
  // The rest of the person's year as Q.delta wants it: what is already there, and brought-forward losses.
  Q.rest = function (v) {
    return { g: { st111a: v.oth_st || 0, stSlab: 0, lt112a: v.oth_lt || 0, lt112: 0 }, bf: { stl: v.bf_st || 0, ltl: v.bf_lt || 0 } };
  };
  Q.plus = function (rest, g) {
    return { g: { st111a: rest.g.st111a + (g.st111a || 0), stSlab: rest.g.stSlab + (g.stSlab || 0), lt112a: rest.g.lt112a + (g.lt112a || 0), lt112: rest.g.lt112 + (g.lt112 || 0) }, bf: rest.bf };
  };
  Q.and = function (a) { return a.length < 2 ? a.join("") : a.slice(0, -1).join(", ") + " and " + a[a.length - 1]; };

  // ---- what kind of fund
  // type: eq (65% or more in Indian shares), debt (more than 65% in debt and money market), etf (listed gold,
  // silver or international fund), other (everything else bought from the fund house).
  Q.FUNDS = [
    ["eq", "Equity-oriented fund (65% or more in Indian shares)"],
    ["debt", "Debt fund (more than 65% in debt and money market)"],
    ["etf", "Gold, silver or international ETF bought on the exchange"],
    ["other", "Other fund: gold or international fund of funds, hybrid under 65% in both"]
  ];
  Q.fund = function (type, buy, sell) {
    var o = { type: type, long: false, rule: "", bucket: "", months: 24, label: "" };
    if (type === "eq") {
      o.months = 12;
      o.long = Q.isLong(buy, sell, 12);
      o.bucket = o.long ? "lt112a" : "st111a";
    } else if (type === "debt" && !Q.before(buy, Q.DEBT)) {
      o.months = 0;
      o.bucket = "stSlab";
    } else if (type === "other" && !Q.before(buy, Q.DEBT) && Q.before(sell, Q.SPEC_END)) {
      // A specified mutual fund (under 35% in Indian shares) bought from 1 April 2023 is taxed at slab rates
      // for sales up to 31 March 2025, whatever the holding.
      o.months = 0;
      o.bucket = "stSlab";
    } else {
      o.months = type === "etf" ? 12 : 24;
      o.long = Q.isLong(buy, sell, o.months);
      o.bucket = o.long ? "lt112" : "stSlab";
    }
    o.label = ({ lt112a: "Long-term, " + Q.pc(Q.SP.ltcg112a) + " over " + Q.exL(), st111a: "Short-term, " + Q.pc(Q.SP.stcg111a), lt112: "Long-term, " + Q.pc(Q.SP.ltcg112),
      stSlab: o.months === 0 ? "Slab rate, whatever the holding" : "Short-term, slab rate" })[o.bucket];
    return o;
  };

  // The cost to use for a listed share or equity fund unit bought before 1 February 2018: the higher of what it
  // cost and the lower of its value on 31 January 2018 and the sale value (section 90(7) of the Income-tax Act, 2025).
  // Inherited or gifted: the previous owner's cost and holding period are yours (section 73(1) and 90(9)-(10) of the
  // Income-tax Act, 2025), so the dates and the cost typed in are theirs. The labels say so.
  Q.inherited = function (v) { return v.how === "inherited"; };
  // Next steps under a result with a gain or loss: links to tools that follow on from it. Empty when there is none.
  // more: extra [slug, text] links for one calculator, after the shared three.
  Q.next = function (gain, more) {
    if (!Math.round(gain || 0)) return "";
    return '<p class="nx" id="cg-next"><b>Next steps:</b> ' + [
      ["advance-tax-calculator", "Gains can mean advance tax"],
      ["which-itr-form", "Which ITR form? (short-term gains, or long-term gains above " + Q.exL() + ", usually mean ITR-2)"],
      ["capital-gains-statement-analyser", "Got a broker statement?"]
    ].concat(more || []).map(function (t) { return '<a href="../' + t[0] + '/">' + t[1] + "</a>"; }).join(" · ") + "</p>";
  };
  Q.INH_NOTE = "<b>Inherited or gifted.</b> Your cost is what the previous owner paid, and the time they held it counts as yours " +
    "(Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). " +
    "The 31 January 2018 rule applies by the previous owner’s purchase date.";
  Q.relabel = function (inh, map) {
    if (typeof document === "undefined") return;
    Object.keys(map).forEach(function (pre) {
      var ls = document.querySelectorAll('label[for^="' + pre + '_"]');
      for (var i = 0; i < ls.length; i++) {
        var l = ls[i], n = l.firstChild;
        if (!n || n.nodeType !== 3) continue;
        if (l.getAttribute("data-l0") === null) l.setAttribute("data-l0", n.nodeValue);
        n.nodeValue = inh ? map[pre] : l.getAttribute("data-l0");
      }
    });
  };

  Q.floorCost = function (cost, fmv, sale) { return Math.max(cost, Math.min(fmv, sale)); };

  // ---- small helpers for results
  Q.sum = function (a) { return a.reduce(function (s, x) { return s + x; }, 0); };
  Q.sign = function (n) { return n < 0 ? "loss" : "gain"; };
  Q.round = function (n) { return Math.round(n); };
  Q.money = function (n) { return TB.T.val(Math.round(n)); };
  // A gain as "₹1,25,000" or a loss as "−₹40,000"
  Q.signed = function (n) { return TB.T.val(Math.round(n)); };

  // Dates typed in many ways: 2024-04-05, 05-04-2024, 5/4/2024, 5 Apr 2024. Day first for numbers.
  Q.parseDate = function (s) {
    s = String(s || "").trim();
    var m = /^(\d{4})[-\/.](\d{1,2})[-\/.](\d{1,2})$/.exec(s), y, mo, d;
    if (m) { y = +m[1]; mo = +m[2]; d = +m[3]; }
    else if ((m = /^(\d{1,2})[-\/.](\d{1,2})[-\/.](\d{4})$/.exec(s))) { d = +m[1]; mo = +m[2]; y = +m[3]; }
    else if ((m = /^(\d{1,2})[ -]([A-Za-z]{3})[a-z]*[ ,-]+(\d{4})$/.exec(s))) {
      d = +m[1]; mo = MON.map(function (x) { return x.toLowerCase(); }).indexOf(m[2].toLowerCase()) + 1; y = +m[3];
      if (!mo) return "";
    } else return "";
    var out = y + "-" + String(mo).padStart(2, "0") + "-" + String(d).padStart(2, "0");
    return ymd(out) ? out : "";
  };
})();
