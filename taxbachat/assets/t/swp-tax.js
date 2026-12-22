/* SWP tax calculator: a systematic withdrawal plan, month by month. The fund's NAV follows the assumed yearly return
   (compounded by the day from the first purchase); each withdrawal sells units first-in, first-out; the part of it that
   is a gain is short or long term by the site's mutual fund rules (TB.eq.fund, eq-common.js), and each tax year's gains
   are taxed through TB.eq.delta / TB.tax on top of the person's other income. Optional: the same money in an FD. */
(function () {
  var T = TB.T, Q = TB.eq, M = T.money;
  var NAV0 = 10, MAX_YEARS = 40, MAX_RET = 50, MAX_SIP = 120;
  var NAME = { eq: "Equity-oriented fund", debt: "Debt fund", other: "Other hybrid fund" };
  var ZERO = function () { return { st111a: 0, stSlab: 0, lt112a: 0, lt112: 0 }; };

  function stop(msg) { return { empty: true, emptySub: msg }; }
  function firstOfNextMonth() {
    var t = Q.today(), a = t.split("-");
    return Q.addMonths(a[0] + "-" + a[1] + "-01", 1);
  }

  // Extra tax for a year of gains g (buckets of eq-common.js) on top of the person's other income.
  function yearTax(v, g, year) {
    var none = { g: ZERO(), bf: { stl: 0, ltl: 0 } };
    return Q.delta(v, none, { g: g, bf: { stl: 0, ltl: 0 } }, year);
  }
  // Extra tax for a year's FD interest, at slab rates on top of the same other income.
  function fdTax(v, interest, year) {
    if (!(interest > 0)) return 0;
    var o = { regime: v.regime === "old" ? "old" : "new", age: v.age, resident: v.res !== "nr", year: year, std: 0, other: v.inc || 0 };
    var a = TB.tax.compute(o).total;
    o.other += interest;
    return Math.max(0, TB.tax.compute(o).total - a);
  }

  TB.tool({
    calc: function (v) {
      var cp = v.cp || 0, wd = v.wd || 0, ty = NAME[v.ty] ? v.ty : "eq", sip = v.pm === "sip";
      if (!(cp > 0)) return stop("Enter the amount you invested.");
      if (!Q.valid(v.bd)) return stop("Add the date you invested (for a SIP, the first instalment).");
      if (!(wd > 0)) return stop("Enter the monthly withdrawal.");
      if (!(v.yrs > 0)) return stop("Enter for how many years you will withdraw.");
      if (Q.before(v.bd, Q.GF)) return stop("Purchases before 1 February 2018 are not covered here: the 31 January 2018 value rule applies to them. Use the mutual fund tax calculator for those units.");
      var notes = [];
      var yrs = Math.min(v.yrs, MAX_YEARS), months = Math.max(1, Math.round(yrs * 12));
      if (v.yrs > MAX_YEARS) notes.push("Withdrawals are worked out for " + MAX_YEARS + " years, the most this calculator covers.");
      var ret = Math.max(0, v.ret || 0);
      if (ret > MAX_RET) { notes.push("A return above " + MAX_RET + "% a year is not realistic; " + MAX_RET + "% is used."); ret = MAX_RET; }
      var r = ret / 100;
      var n = sip ? Math.min(MAX_SIP, Math.max(1, Math.round(v.sm || 0))) : 1;
      if (sip && !(v.sm >= 1)) return stop("Enter how many monthly SIP instalments you made.");
      if (sip && v.sm > MAX_SIP) notes.push("A SIP of up to " + MAX_SIP + " instalments is covered; " + MAX_SIP + " are used.");

      var d0 = Q.day(v.bd);
      var nav = function (s) { return NAV0 * Math.pow(1 + r, (Q.day(s) - d0) / 365); };
      var lots = [];
      for (var k = 0; k < n; k++) {
        var dt = Q.addMonths(v.bd, k), amt = cp / n, p = nav(dt);
        lots.push({ d: dt, u: amt / p, c: p });   // units left, cost a unit
      }
      var lastBuy = lots[lots.length - 1].d;
      var sd = Q.valid(v.sd) ? v.sd : firstOfNextMonth();
      if (!Q.valid(v.sd)) notes.push("No first withdrawal date given: " + Q.words(sd) + " is used.");
      if (Q.day(sd) <= Q.day(lastBuy)) return stop("The first withdrawal must come after " + (sip ? "the last SIP instalment (" + Q.words(lastBuy) + ")" : "the date you invested") + ".");
      if (Q.before(sd, Q.NEWRATES)) return stop("The first withdrawal is before 23 July 2024, when today’s capital gains rates began. This calculator covers withdrawals from that date.");

      // ---- the withdrawals
      var years = [], byYear = {}, out = 0, capital = 0, made = 0, exhausted = false, endDate = sd, stMonths = 0;
      var first = null, v0 = 0, left = 0, li = 0;
      for (var j = 0; j < months; j++) {
        var date = Q.addMonths(sd, j), p2 = nav(date), units = 0;
        for (var a = li; a < lots.length; a++) units += lots[a].u;
        var value = units * p2;
        if (j === 0) v0 = value;
        if (value < 0.5) { exhausted = true; break; }
        var w = Math.min(wd, value), last = w >= value - 0.005;
        var need = last ? units : w / p2, g = ZERO(), cost = 0, anyShort = false;
        while (need > 1e-12 && li < lots.length) {
          var L = lots[li], take = Math.min(L.u, need), c = take * L.c, f = Q.fund(ty, L.d, date);
          g[f.bucket] += take * p2 - c;
          if (f.bucket === "st111a" || f.bucket === "stSlab") anyShort = true;
          cost += c; L.u -= take; need -= take;
          if (L.u <= 1e-12) { L.u = 0; li++; }
        }
        if (last) { w = value; li = lots.length; exhausted = true; }
        var yk = Q.taxYear(date), Y = byYear[yk];
        if (!Y) { Y = byYear[yk] = { key: yk, out: 0, cap: 0, g: ZERO(), n: 0, fdInt: 0 }; years.push(Y); }
        Y.out += w; Y.cap += cost; Y.n++;
        Object.keys(g).forEach(function (b) { Y.g[b] += g[b]; });
        if (anyShort) stMonths++;
        if (!first) first = { w: w, cap: cost, st: g.st111a + g.stSlab, lt: g.lt112a + g.lt112 };
        out += w; capital += cost; made++; endDate = date;
        left = last ? 0 : value - w;
        if (last) break;
      }

      // ---- tax, year by year
      var tax = 0, st = 0, lt = 0, ltTaxable = 0;
      years.forEach(function (Y) {
        Object.keys(Y.g).forEach(function (b) { Y.g[b] = Math.max(0, Math.round(Y.g[b] * 100) / 100); });
        var year = Q.yearOf(Y.key.slice(0, 4) + "-04-01");
        Y.year = year;
        Y.d = yearTax(v, Y.g, year);
        Y.tax = Math.max(0, Y.d.extra);
        Y.st = Y.g.st111a + Y.g.stSlab; Y.lt = Y.g.lt112a + Y.g.lt112;
        tax += Y.tax; st += Y.st; lt += Y.lt;
        ltTaxable += Math.max(0, Y.d.n1.b.lt112a - Q.EXEMPT);
      });
      var gain = st + lt;

      // ---- the same money in an FD (optional): the fund's value on the first withdrawal date, interest each month
      // at rate/12 added before that month's withdrawal, the year's interest taxed at slab rates.
      var fdr = Math.min(Math.max(0, v.fdr || 0), MAX_RET) / 100, fd = null;
      if (fdr > 0 && v0 > 0) {
        var B = v0, fYears = {}, fMade = 0, fOut = 0, fInt = 0, fTax = 0, fEx = false;
        for (var m = 0; m < months; m++) {
          var fdate = Q.addMonths(sd, m), fk = Q.taxYear(fdate);
          var i = m > 0 ? B * fdr / 12 : 0;
          B += i; fInt += i;
          fYears[fk] = (fYears[fk] || 0) + i;
          var fw = Math.min(wd, B);
          fOut += fw; B -= fw; fMade++;
          if (B < 0.5) { B = 0; fEx = true; break; }
        }
        Object.keys(fYears).forEach(function (k) {
          var t = fdTax(v, fYears[k], Q.yearOf(k.slice(0, 4) + "-04-01"));
          fTax += t;
          if (byYear[k]) byYear[k].fdTax = t;
        });
        fd = { tax: fTax, left: B, months: fMade, out: fOut, interest: fInt, exhausted: fEx };
      }

      // ---- the result
      var inHand = out - tax;
      var verdict = tax > 0.5 ? "Tax on your withdrawals: <em>" + M(tax) + "</em>" : "<em>No tax</em> on these withdrawals";
      var sub = ["You take out " + M(out) + " in " + made + (made === 1 ? " withdrawal" : " withdrawals") + "; " + M(capital) +
        " of it is your own money back and " + M(gain) + " is gain."];
      if (tax > 0.5 && out > 0) sub.push("The tax is " + T.pct(tax / out, 1) + " of what you take out.");
      if (exhausted) sub.push("The money runs out with the withdrawal on " + Q.words(endDate) + ".");
      else sub.push("After the last withdrawal, on " + Q.words(endDate) + ", about " + M(left) + " is left in the fund.");

      var hasFd = !!fd;
      var head = ["Tax year", "Withdrawn", "Your money back", "Short-term gain", "Long-term gain", "Tax", "In hand after tax"];
      if (hasFd) head.push("FD: tax on interest");
      var rows = years.map(function (Y) {
        var row = [Y.key + (Y.n < 12 ? " (" + Y.n + (Y.n === 1 ? " month)" : " months)") : ""), Y.out, Y.cap, Y.st, Y.lt, Y.tax, Y.out - Y.tax];
        if (hasFd) row.push(Y.fdTax || 0);
        return row;
      });
      var foot = ["Total", out, capital, st, lt, tax, inHand];
      if (hasFd) foot.push(fd.tax);
      // Drop a gains column that is nil in every year, so the table fits a phone.
      var drop = [st ? -1 : 3, lt ? -1 : 4];
      var keep = function (a) { return a.filter(function (x, i) { return drop.indexOf(i) < 0; }); };
      var table = { head: keep(head), rows: rows.map(keep), foot: keep(foot) };

      var lines = [["Withdrawals made", String(made) + (exhausted ? " (money runs out)" : "")], ["Total withdrawn", out],
        ["Of which your money back", capital], ["Of which gain", gain],
        st ? ["Short-term gains, all years", st] : null, lt ? ["Long-term gains, all years", lt] : null,
        ["Tax, all years", tax], ["In hand after tax", inHand], exhausted ? null : ["Left in the fund at the end", left]];

      var cmp = null;
      if (fd) {
        cmp = [
          { label: "SWP from the fund: tax", value: tax, rows: [["Taken out", out], ["Tax", tax], ["Left at the end", left]], win: tax <= fd.tax },
          { label: "FD at " + T.pct(fdr, 2) + ": tax", value: fd.tax, rows: [["Taken out", fd.out], ["Tax on interest", fd.tax], ["Left at the end", fd.left]], win: fd.tax < tax }
        ];
      }

      var hint = [];
      if (ty === "eq" && stMonths) hint.push("<b>" + stMonths + (stMonths === 1 ? " withdrawal sells" : " withdrawals sell") + " units held 12 months or less</b>, taxed at " + Q.pc(Q.SP.stcg111a) + ". Units held more than 12 months are long-term.");
      if (ty === "other" && stMonths) hint.push("<b>" + stMonths + (stMonths === 1 ? " withdrawal sells" : " withdrawals sell") + " units held 24 months or less</b>, taxed at your slab rate. Held longer, the gain is taxed at " + Q.pc(Q.SP.ltcg112) + ".");
      if (ty === "debt" && !Q.before(v.bd, Q.DEBT)) hint.push("<b>Debt fund units bought from 1 April 2023</b> are taxed at your slab rate however long you hold them (section 76 of the Income-tax Act, 2025).");
      if (ty === "eq" && lt > 0) hint.push("Long-term gains on equity funds and listed shares up to " + Q.exL() + " a year are tax-free, together. Gains on shares or other funds you sell in the same year use up the same limit.");
      if (fd && fd.tax < tax - 0.5 && (lt > 0 || st > 0) && ty !== "debt")
        hint.push("<b>Here the FD costs less tax.</b> FD interest is taxed at slab rates, where the basic exemption and the rebate (section 156, once 87A) can wipe it out; " +
          "in the new regime the rebate is limited to tax at slab rates (section 156(3)), so it does not cover tax on gains at " + Q.pc(Q.SP.ltcg112) + " and " + Q.pc(Q.SP.stcg111a) + ".");
      if (r === 0) hint.push("With a 0% return there is no gain: every withdrawal is your own money back, so there is no tax.");
      notes.forEach(function (x) { hint.push(x); });

      var work = [
        ["NAV path", "Starts at " + M(NAV0) + " a unit on " + Q.words(v.bd) + " and grows " + T.pct(r, 1) + " a year, by the day", ""],
        ["Units bought", sip ? n + " instalments of " + M(cp / n) + ", one a month from " + Q.words(v.bd) : "All on " + Q.words(v.bd), cp],
        ["Value on the first withdrawal date", Q.words(sd), v0],
        ["Withdrawals", made + " of up to " + M(wd) + ", units sold oldest first", out],
        ["Less your money back", "What the units sold cost", -capital],
        ["Gains", "Short-term " + M(st) + ", long-term " + M(lt), gain]
      ];
      years.forEach(function (Y) {
        work.push(["Tax for " + Y.key, (Y.year !== Y.key ? "With the " + Y.year + " slabs and rates. " : "") + "Extra tax on these gains on top of your other income, cess included", Y.tax]);
      });
      work.push(["Total tax", "", tax]);

      var csv = [head].concat(rows.map(function (rw) { return rw.map(function (x) { return typeof x === "number" ? Math.round(x) : x; }); }),
        [foot.map(function (x) { return typeof x === "number" ? Math.round(x) : x; })]);

      var first1 = first || { w: 0, cap: 0, st: 0, lt: 0 };
      return {
        verdict: verdict, sub: sub.join(" "), cmp: cmp, table: table, rows: lines, hint: hint.join("<br>"), work: work, csv: csv,
        notes: ["The return is your assumption: a real fund’s NAV moves every day, so the gains and the tax will differ. " +
          "Years after " + TB.tax.YEAR + " use the " + TB.tax.YEAR + " slabs and rates, and your other income is taken as the same every year." +
          (fd ? " FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out." : "")],
        n: { months: made, out: out, capital: capital, gain: gain, st: st, lt: lt, tax: tax, inHand: inHand, left: left,
          exhausted: exhausted ? 1 : 0, years: years.length, stMonths: stMonths, ltTaxable: ltTaxable, v0: v0,
          y1tax: years.length ? years[0].tax : 0, y1st: years.length ? years[0].st : 0, y1lt: years.length ? years[0].lt : 0,
          w1: first1.w, w1cap: first1.cap, w1st: first1.st, w1lt: first1.lt,
          fdTax: fd ? fd.tax : 0, fdLeft: fd ? fd.left : 0, fdMonths: fd ? fd.months : 0, fdInt: fd ? fd.interest : 0 },
        share: "My SWP: " + M(out) + " taken out, " + M(tax) + " tax over " + years.length + (years.length === 1 ? " tax year." : " tax years.")
      };
    }
  });
})();
