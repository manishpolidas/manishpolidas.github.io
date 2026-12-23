/* SIP calculator: a monthly SIP with an optional yearly step-up, grown at an assumed return, year by year; then the
   tax if every unit were redeemed at the end. Each instalment goes in at the start of a month and the value is read at
   the end of the last month (an annuity due). The monthly rate is the one that compounds to the yearly return
   (TB.grow.mrate, grow-lib.js). Every instalment is a lot; on the final redemption each lot is short or long term by
   the site's mutual fund rules (TB.eq.fund, eq-common.js) and the gains are taxed through TB.eq.delta / TB.tax, with
   the long-term exemption from TB.tax.L. */
(function () {
  var T = TB.T, Q = TB.eq, G = TB.grow, M = T.money;
  var MAX_YEARS = 40, MAX_RET = 50, MAX_STEP = 50, MAX_INFL = 30;
  var NAME = { eq: "equity-oriented fund", debt: "debt fund", other: "hybrid fund" };
  var ZERO = function () { return { st111a: 0, stSlab: 0, lt112a: 0, lt112: 0 }; };

  function stop(msg) { return { empty: true, emptySub: msg }; }
  function firstOfNextMonth() {
    var a = Q.today().split("-");
    return Q.addMonths(a[0] + "-" + a[1] + "-01", 1);
  }
  function clampPct(x, max, notes, what) {
    x = Math.max(0, x || 0);
    if (x > max) { notes.push("A " + what + " above " + max + "% a year is not realistic; " + max + "% is used."); x = max; }
    return x / 100;
  }

  TB.tool({
    calc: function (v) {
      var amt = v.amt || 0, ty = NAME[v.ty] ? v.ty : "eq", notes = [];
      if (!(amt > 0)) return stop("Enter how much you put in each month.");
      if (!(v.yrs >= 0.5)) return stop("Enter for how many years the SIP runs, such as 10.");
      var yrs = Math.min(MAX_YEARS, Math.max(1, Math.round(v.yrs)));
      if (v.yrs > MAX_YEARS) notes.push("The SIP is worked out for " + MAX_YEARS + " years, the most this calculator covers.");
      else if (yrs !== v.yrs) notes.push("Whole years only: " + yrs + (yrs === 1 ? " year is" : " years are") + " used.");
      var r = clampPct(v.ret, MAX_RET, notes, "return");
      var su = clampPct(v.su, MAX_STEP, notes, "step-up");
      var f = clampPct(v.infl, MAX_INFL, notes, "price rise");
      var i = G.mrate(r), N = yrs * 12;

      var sd = Q.valid(v.sd) ? v.sd : firstOfNextMonth();
      if (!Q.valid(v.sd)) notes.push("No first instalment date given: " + Q.words(sd) + " is used.");
      if (Q.before(sd, Q.DEBT)) return stop("Start on or after 1 April 2023: this calculator uses today’s rules for funds bought from that date.");
      var rd = Q.addMonths(sd, N);
      if (Q.before(rd, Q.NEWRATES)) return stop("The SIP would end before 23 July 2024, when today’s capital gains rates began. Pick a later start or more years.");

      // ---- the instalments, month by month; each is a lot redeemed on rd
      var lots = [], years = [], g = ZERO(), inv = 0, value = 0, st = 0, lt = 0, stLots = 0;
      for (var y = 0; y < yrs; y++) {
        var a = amt * Math.pow(1 + su, y), Y = { n: y + 1, a: a, put: 0 };
        for (var k = 0; k < 12; k++) {
          var m = y * 12 + k, dt = Q.addMonths(sd, m), worth = a * Math.pow(1 + i, N - m), fd = Q.fund(ty, dt, rd);
          lots.push({ d: dt, a: a, v: worth });
          g[fd.bucket] += worth - a;
          if (fd.long) lt += worth - a; else { st += worth - a; stLots++; }
          Y.put += a; inv += a; value += worth;
        }
        // value at the end of year y+1: every instalment so far, grown to that date
        var end = (y + 1) * 12, val = 0;
        for (var j = 0; j < end; j++) val += lots[j].a * Math.pow(1 + i, end - j);
        Y.inv = inv; Y.val = val; Y.gain = val - inv; Y.real = f ? val / Math.pow(1 + f, y + 1) : val;
        years.push(Y);
      }
      var gain = value - inv;

      // ---- tax if everything is redeemed on rd
      var year = Q.yearOf(rd), none = { g: ZERO(), bf: { stl: 0, ltl: 0 } };
      var d = Q.delta(v, none, { g: g, bf: { stl: 0, ltl: 0 } }, year);
      var tax = Math.max(0, d.extra), after = value - tax, free = Math.min(d.n1.b.lt112a, Q.EXEMPT);
      var disc = f ? Math.pow(1 + f, yrs) : 1, real = value / disc, realAfter = after / disc;

      // ---- the result
      var sub = ["You put in " + M(inv) + " over " + yrs + (yrs === 1 ? " year" : " years") + "; the gain is " + M(gain) + "."];
      sub.push("Redeemed in full on " + Q.words(rd) + ", the tax would be " + M(tax) + ", leaving " + M(after) + ".");
      if (f) sub.push("At " + T.pct(f, 1) + " a year price rise, " + M(after) + " then buys what " + M(realAfter) + " buys today.");

      var lines = [["Total invested", inv], ["Gain", gain], ["Value at the end", value],
        st ? ["Short-term part of the gain", st] : null, lt ? ["Long-term part of the gain", lt] : null,
        ["Tax if you redeem it all at the end", tax], ["Value after that tax", after],
        f ? ["Value at the end, in today’s money", real] : null, f ? ["After tax, in today’s money", realAfter] : null];

      var head = ["Year", "Monthly SIP", "Put in that year", "Total invested", "Value at year end", "Gain"];
      if (f) head.push("Value in today’s money");
      var rows = years.map(function (Y) {
        var row = [String(Y.n), Y.a, Y.put, Y.inv, Y.val, Y.gain];
        if (f) row.push(Y.real);
        return row;
      });
      var table = { head: head, rows: rows };

      var hint = [], longM = ty === "eq" ? 12 : 24;
      if (ty === "eq" && stLots) hint.push("<b>The last " + stLots + (stLots === 1 ? " instalment is" : " instalments are") + " held 12 months or less</b> on the day you redeem, so " + (stLots === 1 ? "its" : "their") + " gain is short-term, taxed at " + Q.pc(Q.SP.stcg111a) + ". Units held more than 12 months are long-term: " + Q.pc(Q.SP.ltcg112a) + " above " + Q.exL() + " a year.");
      if (ty === "other" && stLots) hint.push("<b>The last " + stLots + (stLots === 1 ? " instalment is" : " instalments are") + " held 24 months or less</b>, so " + (stLots === 1 ? "its" : "their") + " gain is taxed at your slab rate. Held longer, the gain is taxed at " + Q.pc(Q.SP.ltcg112) + ", with no tax-free limit.");
      if (ty === "debt") hint.push("<b>A debt fund (specified mutual fund) bought from 1 April 2023</b> is taxed at your slab rate however long you hold it (section 76 of the Income-tax Act, 2025).");
      if (ty === "eq" && d.n1.b.lt112a > Q.EXEMPT) hint.push("Redeeming everything at once uses only one year’s " + Q.exL() + " tax-free limit. Spreading the redemptions over several tax years, or an " +
        '<a href="../swp-tax-calculator/">SWP</a>, uses the limit each year. Long-term gains on shares and other equity funds sold in the same year share it.');
      if (r === 0) hint.push("With a 0% return there is no gain, so no tax: the value is what you put in.");
      notes.forEach(function (x) { hint.push(x); });

      var work = [
        ["Monthly rate", T.pct(r, 2) + " a year compounds monthly at " + T.pct(i, 4) + ": (1 + " + T.pct(r, 2) + ") to the power 1/12, less 1", ""],
        ["Instalments", N + " months, each at the start of the month from " + Q.words(sd) + (su ? "; the monthly amount rises " + T.pct(su, 1) + " each year" : ""), inv]
      ];
      if (!su) work.push(["Value at the end (step-up 0)", M(amt) + " × ((1 + i)^" + N + " − 1) ÷ i × (1 + i), with i the monthly rate: an annuity due", value]);
      else work.push(["Value at the end", "Each instalment grown for the months left until " + Q.words(rd) + ", added up", value]);
      work.push(["Gain", "Value less what you put in", gain]);
      if (st) work.push(["Short-term gains", ty === "eq" ? "Instalments held 12 months or less on " + Q.words(rd) : ty === "other" ? "Instalments held 24 months or less" : "Debt fund: every instalment, whatever the holding", st]);
      if (lt) work.push(["Long-term gains", "Instalments held more than " + longM + " months (section 2(101) of the Income-tax Act, 2025)", lt]);
      work = work.concat(Q.workTail(d));

      var csv = [head].concat(rows.map(function (rw) { return rw.map(function (x) { return typeof x === "number" ? Math.round(x) : x; }); }));

      return {
        verdict: "Your SIP could grow to <em>" + M(value) + "</em>", sub: sub.join(" "), rows: lines, table: table,
        hint: hint.join("<br>"), work: work, csv: csv,
        notes: ["The return is your assumption, the same every month: a real fund’s value rises and falls, so the result will differ. " +
          "Each instalment goes in at the start of a month; the value is at the end of the last month. " +
          "The tax uses the " + year + " slabs and rates" + (Q.taxYear(rd) !== year ? " (the redemption falls in " + Q.taxYear(rd) + ", whose rates are not known yet)" : "") +
          ", your other income as entered, and no other gains that year. Exit loads and stamp duty are left out."],
        n: { invested: inv, value: value, gain: gain, tax: tax, after: after, real: real, realAfter: realAfter, st: st, lt: lt,
          stLots: stLots, months: N, free: free, years: yrs, y1val: years[0].val, lastA: years[years.length - 1].a },
        share: "My SIP of " + M(amt) + " a month for " + yrs + (yrs === 1 ? " year" : " years") + " at an assumed " + T.pct(r, 1) + ": " + M(value) + ", " + M(after) + " after tax."
      };
    }
  });
})();
