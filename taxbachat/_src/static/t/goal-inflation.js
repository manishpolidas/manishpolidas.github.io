/* Inflation calculator: what an amount today will cost in future, what a past amount is worth today (at a rate you
   choose or by the government's Cost Inflation Index), and the indexed cost of an asset for capital gains.
   The Cost Inflation Index table below is the one the CBDT notified, 2001-02 (100) to 2026-27 (384): tools/goals.py
   reads it from here to print the table on the page, so edit it in this one place. */
(function () {
  var TB = window.TB, T = TB.T, G = TB.goal;
  var money = T.money, big = G.big;
  // Long-term rates on land and buildings, from tax.js: plain (section 112) and, for property bought before
  // 23 July 2024, with indexation.
  var SP = {}; TB.tax.SPECIAL.forEach(function (s) { SP[s.key] = s.rate; });
  var R_PLAIN = SP.ltcg112, R_IDX = SP.ltcg112idx, P_PLAIN = T.pct(R_PLAIN, 1), P_IDX = T.pct(R_IDX, 1);

  /*CII*/
  var CII = [["2001-02", 100], ["2002-03", 105], ["2003-04", 109], ["2004-05", 113], ["2005-06", 117], ["2006-07", 122],
    ["2007-08", 129], ["2008-09", 137], ["2009-10", 148], ["2010-11", 167], ["2011-12", 184], ["2012-13", 200],
    ["2013-14", 220], ["2014-15", 240], ["2015-16", 254], ["2016-17", 264], ["2017-18", 272], ["2018-19", 280],
    ["2019-20", 289], ["2020-21", 301], ["2021-22", 317], ["2022-23", 331], ["2023-24", 348], ["2024-25", 363],
    ["2025-26", 376], ["2026-27", 384]];
  /*END*/
  var IDX = {};
  CII.forEach(function (r) { IDX[r[0]] = r[1]; });
  var yr = function (fy) { return +fy.slice(0, 4); };
  var r1 = function (x) { return Math.round(x * 10) / 10; };

  function fwd(v) {
    var P = G.amt(v, "amt"), n = +v.years || 0;
    if (!P && !n) return { empty: true, emptySub: "Enter an amount in today’s prices and how many years ahead, such as ₹1,00,000 and 10." };
    if (!P) return { empty: true, emptySub: "Enter the amount in today’s prices, such as ₹1,00,000." };
    if (n <= 0) return { empty: true, emptySub: "Enter how many years ahead, such as 10." };
    if (n > 100) return { empty: true, emptySub: "Check the years: this works up to 100." };
    var r = G.pct(v, "rate", 0.06), f = Math.pow(1 + r, n), fut = P * f, real = P / f;
    var rows = [], seen = {};
    [5, 10, 15, 20, 25, 30].concat([n]).sort(function (a, b) { return a - b; }).forEach(function (m) {
      if (seen[m] || m > 100) return; seen[m] = 1;
      rows.push({ cls: m === n ? "hi" : "", cells: [G.yrs(m), P * Math.pow(1 + r, m), P / Math.pow(1 + r, m)] });
    });
    return {
      verdict: money(P) + " today will cost <em>" + money(fut) + "</em> in " + G.yrs(n),
      sub: "At " + G.p(r) + " a year, prices rise " + r1((f - 1) * 100) + "% in all. Money you keep as cash will buy only what " + money(real) + " buys today.",
      cmp: [{ label: "Price in " + G.yrs(n), value: big(fut) }, { label: "What " + big(P) + " will buy then", value: big(real), win: false }],
      table: { head: ["Years ahead", "What costs " + big(P) + " today", "What " + big(P) + " buys, in today’s money"], rows: rows },
      hint: "<b>Inflation is an average.</b> Some prices, such as school fees, medical care and rent, have often risen faster than prices in general; others, such as electronics, rise slower. For a goal, use the goal’s own rate in the <a href=\"../goal-savings-calculator/\">goal savings calculator</a>.",
      work: [["Prices after " + G.yrs(n), money(P) + " × (1 + " + G.p(r) + ")^" + (Math.round(n * 100) / 100) + " = " + money(P) + " × " + f.toFixed(4), fut],
        ["Buying power of " + money(P) + " then", money(P) + " ÷ " + f.toFixed(4), real]],
      notes: ["Inflation is an assumption you can change. Consumer prices rose 4.6% in 2024-25 and 2.1% in 2025-26 (Reserve Bank of India); the Cost Inflation Index rose 5.5% a year on average from 2001-02 to 2026-27.",
        "Interest on savings is taxed, so the money in a deposit grows by less than its rate; compare the after-tax rate with inflation."],
      n: { fut: Math.round(fut), real: Math.round(real), factor: Math.round(f * 10000) / 10000 },
      share: money(P) + " today will cost " + money(fut) + " in " + G.yrs(n) + " at " + G.p(r) + " inflation.",
      csv: [["Years ahead", "What costs the amount today", "Buying power in today’s money"]].concat(rows.map(function (x) { return [x.cells[0], Math.round(x.cells[1]), Math.round(x.cells[2])]; }))
    };
  }

  function past(v) {
    var P = G.amt(v, "pamt"), byIndex = v.src === "cii";
    if (!P) return { empty: true, emptySub: "Enter an amount from the past, such as ₹10,000." };
    var f, label, how;
    if (byIndex) {
      var a = v.ifrom || "2010-11", b = v.ito || "2026-27";
      if (!IDX[a] || !IDX[b]) return { empty: true, emptySub: "Pick two years from the lists." };
      if (yr(b) < yr(a)) return { empty: true, emptySub: "The second year should be the same as or after the first." };
      f = IDX[b] / IDX[a];
      var m = yr(b) - yr(a);
      label = "the government’s Cost Inflation Index, " + a + " to " + b;
      how = "Index " + IDX[b] + " ÷ " + IDX[a] + " = " + f.toFixed(4);
      var cg = m ? Math.pow(f, 1 / m) - 1 : 0;
      var out = P * f;
      return {
        verdict: money(P) + " in " + a + " is worth <em>" + money(out) + "</em> in " + b,
        sub: "By " + label + ", prices rose " + r1((f - 1) * 100) + "% in all" + (m ? ", " + G.p(cg) + " a year on average" : "") + ". The index is a tax measure, built from 75% of the rise in urban consumer prices.",
        rows: [["Index in " + a, IDX[a] + ""], ["Index in " + b, IDX[b] + ""], ["Rise in all", r1((f - 1) * 100) + "%"], m ? ["Average rise a year", G.p(cg)] : null],
        work: [["Index in " + b + " ÷ index in " + a, how, f.toFixed(4)], ["Value in " + b, money(P) + " × " + f.toFixed(4), out]],
        notes: ["This is the Cost Inflation Index the CBDT notifies for capital gains, a tax measure. It tracks 75% of the average rise in urban consumer prices, so the price of what you buy may have risen by more or less."],
        n: { out: Math.round(out), ratio: Math.round(f * 10000) / 10000, cagr: Math.round(cg * 10000) / 100 },
        share: money(P) + " in " + a + " is worth " + money(out) + " in " + b + " by the Cost Inflation Index."
      };
    }
    var n = +v.pyears || 0;
    if (n <= 0) return { empty: true, emptySub: "Enter how many years ago, such as 15." };
    if (n > 100) return { empty: true, emptySub: "Check the years: this works up to 100." };
    var r = G.pct(v, "prate", 0.06);
    f = Math.pow(1 + r, n);
    var now = P * f;
    return {
      verdict: money(P) + " " + G.yrs(n) + " ago is worth <em>" + money(now) + "</em> today",
      sub: "At " + G.p(r) + " a year, prices rose " + r1((f - 1) * 100) + "% in all. To use the government’s own index for real years, choose it above.",
      work: [["Today’s value", money(P) + " × (1 + " + G.p(r) + ")^" + (Math.round(n * 100) / 100) + " = " + money(P) + " × " + f.toFixed(4), now]],
      notes: ["The rate is your assumption. Choose the Cost Inflation Index above to use the figures the government notified for 2001-02 onwards."],
      n: { out: Math.round(now), ratio: Math.round(f * 10000) / 10000 },
      share: money(P) + " " + G.yrs(n) + " ago is worth about " + money(now) + " today at " + G.p(r) + " a year."
    };
  }

  function index(v) {
    var C = G.amt(v, "cost"), a = v.ibuy || "2010-11", b = v.isell || "2026-27", S = G.amt(v, "sale");
    if (!C) return { empty: true, emptySub: "Enter what the asset cost you, such as ₹20,00,000." };
    if (!IDX[a] || !IDX[b]) return { empty: true, emptySub: "Pick the year you bought it and the year you sold or will sell it." };
    if (yr(b) < yr(a)) return { empty: true, emptySub: "The sale year should be the same as or after the year you bought." };
    var f = IDX[b] / IDX[a], ic = C * f;
    var work = [["Cost Inflation Index, year of sale (" + b + ")", "Notified by the CBDT", IDX[b] + ""],
      ["Cost Inflation Index, year of purchase (" + a + ")", "Notified by the CBDT", IDX[a] + ""],
      ["Indexed cost of acquisition", money(C) + " × " + IDX[b] + " ÷ " + IDX[a], ic]];
    var rows = [["Cost", C], ["Indexed cost", ic], ["Index ratio", f.toFixed(4)]];
    var verdict = "An asset bought for " + money(C) + " in " + a + " has an indexed cost of <em>" + money(ic) + "</em> in " + b;
    var sub = "The index rose from " + IDX[a] + " to " + IDX[b] + ", or " + r1((f - 1) * 100) + "%.";
    var g1 = 0, g2 = 0, t1 = 0, t2 = 0;
    if (S) {
      g1 = Math.max(0, S - C); g2 = Math.max(0, S - ic); t1 = g1 * R_PLAIN; t2 = g2 * R_IDX;
      var lower = t1 <= t2 ? P_PLAIN + " without indexation" : P_IDX + " with indexation";
      rows.push(["Gain without indexation", g1], ["Gain with indexation", g2], ["Tax at " + P_PLAIN + " on the first", t1], ["Tax at " + P_IDX + " on the second", t2]);
      work.push(["Gain without indexation", money(S) + " − " + money(C), g1], ["Tax at " + P_PLAIN, "Before cess and surcharge", t1],
        ["Gain with indexation", money(S) + " − " + money(ic) + (S < ic ? ", a loss, so nil" : ""), g2], ["Tax at " + P_IDX, "Before cess and surcharge", t2]);
      verdict += ". The lower tax is <em>" + money(Math.min(t1, t2)) + "</em>";
      sub = "At " + lower + " (before " + T.pct(TB.tax.L.cess) + " cess and any surcharge). " + sub;
    }
    var hint = yr(a) >= 2025 ? "<b>No indexation for property bought on or after 23 July 2024.</b> Land and buildings bought from that date pay " + P_PLAIN + " on the plain gain." :
      yr(a) === 2024 ? "<b>Indexation is only for land or a building bought before 23 July 2024.</b> A purchase in 2024-25 after that date pays " + P_PLAIN + " on the plain gain." :
        "<b>Indexation is allowed only on land and buildings bought before 23 July 2024</b>, held for more than 24 months and sold by a resident individual or HUF, who pay the lower of " + P_PLAIN + " without it and " + P_IDX + " with it. Gold, unlisted shares and debt funds no longer get it.";
    return {
      verdict: verdict, sub: sub, rows: rows, work: work, hint: hint,
      notes: ["Index each improvement by its own year: improvement × index of the sale year ÷ index of the year it was made. Property owned before 1 April 2001 uses its 1 April 2001 value and the index of 2001-02, which is 100.",
        "This shows the tax rate on the gain only: it leaves out the cost of selling, exemptions such as section 54 and 54EC, and other income."],
      n: { ic: Math.round(ic), ratio: Math.round(f * 10000) / 10000, g1: Math.round(g1), g2: Math.round(g2), t1: Math.round(t1), t2: Math.round(t2) },
      share: "A cost of " + money(C) + " in " + a + " is " + money(ic) + " in " + b + " after indexation."
    };
  }

  function calc(v) {
    return v.mode === "past" ? past(v) : v.mode === "cii" ? index(v) : fwd(v);
  }

  G.reg("inflation-calculator", calc, {
    render: function (r, v, ctx) {
      var c = ctx.form.classList, m = v.mode === "past" || v.mode === "cii" ? v.mode : "fwd";
      c.toggle("goal-m-fwd", m === "fwd"); c.toggle("goal-m-past", m === "past"); c.toggle("goal-m-cii", m === "cii");
      c.toggle("goal-s-cii", m === "past" && v.src === "cii");
    }
  });
})();
