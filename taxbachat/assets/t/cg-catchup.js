/* Capital gain advance tax catch-up (tools/cg_catchup.py). Several gains or dividends with dates, on top of the year's other income
   and the advance tax already paid: what each gain adds (TB.tax.compute with and without it, in date order), what to pay
   by each date left, and the interest under section 425 (old 234C) that is already fixed. Section 425(4): no interest on a
   shortfall from capital gains if the tax on them is paid in full in the remaining instalments or by 31 March. Dates,
   thresholds and interest come from TB.itax (itax-lib.js). */
(function () {
  var T = TB.T, X = TB.itax, M = T.money, SLUG = "capital-gain-advance-tax-catchup", YEAR = "2026-27";
  var pos = function (x) { return Math.max(0, +x || 0); };
  var amt = function (x) { return Math.max(0, Math.round(TB.tax.parse(x, {}) || 0)); };
  var KEY = { est: "stcg111a", elt: "ltcg112a", lt: "ltcg112", st: "other", div: "div" };
  var NAME = { est: "Shares or equity funds, short-term", elt: "Shares or equity funds, long-term", lt: "Other long-term gain", st: "Other short-term gain", div: "Dividend" };

  function calc(v) {
    var none = { pay: 0, net: 0, fixed: 0 }, given = v._given || {};
    var single = v.biz === "pre", biz = v.biz === "yes" || single, res = v.res !== "nr", pl = X.plan(YEAR, single);
    var today = X.ok(v.asof) ? v.asof : X.today();
    var raw = T.list(v, "gain").map(function (r) { return { kind: KEY[r.gk] ? r.gk : "est", d: X.ok(r.gd) ? r.gd : "", g: amt(r.ga), no: r._i }; })
      .filter(function (r) { return r.g || r.d; });
    var list = raw.filter(function (r) { return r.g && r.d >= pl.start && r.d <= pl.last; });
    if (!raw.length) return { empty: true, emptySub: "Enter each gain or dividend, with its date and the amount.", n: none };
    if (!list.length) return { empty: true, emptySub: "Add an amount and a date from " + X.words(pl.start) + " to " + X.words(pl.last) + " for at least one gain or dividend.", n: none };
    if (!given.age || !v.age) return { empty: true, emptySub: "Enter your age on 31 March 2027.", n: none };
    if (today < pl.start) return { empty: true, emptySub: "Pick a day on or after " + X.words(pl.start) + " as the day to work from.", n: none };
    list.sort(function (a, b) { return a.d < b.d ? -1 : a.d > b.d ? 1 : a.no - b.no; });

    // The year's tax without the gains, then with each gain added in date order.
    var o = { regime: v.reg === "old" ? "old" : "new", year: YEAR, age: v.age, resident: res, salary: pos(v.sal), other: pos(v.oth),
      ded: pos(v.ded), stcg111a: 0, ltcg112a: 0, ltcg112: 0, div: 0 };
    var tds = pos(v.tds), base = TB.tax.compute(o).total, tax = base, reg = Math.max(0, base - tds), net = reg, later = [0, 0, 0, 0, 0];
    list.forEach(function (r) {
      o[KEY[r.kind]] += r.g;
      var t = Math.max(tax, TB.tax.compute(o).total), nn = Math.max(0, t - tds), w = 0;
      while (w < 4 && r.d > pl.all[w].iso) w++;
      r.tax = t - tax; r.add = nn - net; r.w = w; r.by = w < 4 ? pl.all[w].iso : pl.last;
      if (single && w < 3) r.by = pl.all[3].iso;
      later[w] += r.add; tax = t; net = nn;
    });
    var gains = net - reg, gtax = tax - base;
    var paid = [v.p1, v.p2, v.p3, v.p4, v.p5].map(pos), have = X.sum(paid), left = Math.max(0, net - have);
    var last = biz ? pl.dueBiz : pl.due, notes = [], next = [];

    var gtable = list.map(function (r) { return [X.words(r.d) + (r.d > today ? " (expected)" : ""), NAME[r.kind], r.g, r.tax, r.add]; });
    var work = [["Tax for the year without the gains", "In the " + o.regime + " regime, with cess", base]];
    list.forEach(function (r) { work.push(["Tax added by the item of " + X.words(r.d), NAME[r.kind] + ", " + M(r.g) + "; next date " + X.words(r.by), r.tax]); });
    work.push(["TDS and TCS for the year", "", -tds], ["Tax after TDS", "", net]);
    var skipped = raw.length - list.length;
    if (skipped) notes.push(skipped + (skipped === 1 ? " item is" : " items are") + " left out: each needs an amount and a date from " + X.words(pl.start) + " to " + X.words(pl.last) + ".");

    var out = { n: { pay: 0, net: net, reg: reg, gains: gains, gtax: gtax, fixed: 0, low: 0, skip: 0, left: left }, notes: notes, work: work };
    var senior = X.noAdvance(res, v.age, biz), due = X.i234b({ year: YEAR, assessed: net, adv: 0, end: pl.april }).applies;
    if (senior || !due) {
      out.verdict = senior ? "<em>No advance tax</em>: " + M(left) + " goes with the return" : "<em>No advance tax</em>: " + M(net) + " is left after TDS";
      out.sub = senior ? "You are a resident aged 60 or more with no business income, so advance tax does not apply even with these gains (section 403(3)). Pay the balance before you file, by " + X.words(last) + "."
        : "Advance tax starts when the year’s tax after TDS is ₹10,000 or more (section 404)." + (left ? " Pay the " + M(left) + " before you file, by " + X.words(last) + "." : "");
      out.rows = [["Tax the gains add", gtax], ["Tax after TDS", net], ["Left to pay with the return", left]];
      out.table = { head: ["Date", "Item", "Amount", "Tax it adds", "After TDS"], rows: gtable };
      out.next = '<p><b>Next steps</b></p><ul class="cc-l"><li>Pay the balance as self-assessment tax before you file.</li><li>Check your TDS in the Annual Information Statement first.</li></ul>';
      out.text = T.strip(out.verdict) + ".";
      out.csv = [["Item", "Amount"], ["Tax the gains add", gtax], ["Tax after TDS", net], ["Left to pay", left]];
      return out;
    }

    // What to pay by each date left: the share of the regular tax due by then, and the whole tax on gains made by then.
    var plan = [], upto = have, sum = function (k) { return X.sum(later.slice(0, k + 1)); };
    pl.inst.forEach(function (d) {
      if (d.iso < today) return;
      var need = Math.round(d.pct * reg + sum(d.k)), pay = Math.max(0, need - upto);
      upto += pay;
      plan.push({ iso: d.iso, pay: pay, reg: Math.round(d.pct * reg), g: Math.round(sum(d.k)), pct: d.pct });
    });
    if (today <= pl.last && (later[4] || !plan.length)) plan.push({ iso: pl.last, pay: Math.max(0, Math.round(net) - upto), reg: Math.round(reg), g: Math.round(gains), pct: 1 });

    // Interest already fixed at dates that have passed. hi: a gain counts from the first date after it. lo: 425(4) by its
    // words, no gain counts at all if its tax is paid in full by 31 March.
    var over = today > pl.last, met = !over || have >= net, late = list.some(function (r) { return r.w > (single ? 3 : 0); });
    var past = function (rows) { return Math.round(X.sum(rows.filter(function (r) { return r.iso < today; }).map(function (r) { return r.interest; }))); };
    var c = X.i234c({ year: YEAR, due: net, paid: paid, single: single, later: met ? later : [] });
    var hi = past(c.rows), lo = met ? Math.min(hi, past(X.i234c({ year: YEAR, due: reg, paid: paid, single: single }).rows)) : hi;
    var none425 = X.i234c({ year: YEAR, due: net, paid: paid, single: single }).total;
    var b = function (end) { return X.i234b({ year: YEAR, assessed: net, adv: have, end: end }).total; };
    var skip = Math.round((have >= net ? c.total : none425) + b(last)), b424 = over ? Math.round(b(today)) : 0;
    c.rows.forEach(function (r) {
      if (r.iso < today) work.push(["Interest at " + X.words(r.iso), T.pct(r.pct) + " of " + M(Math.round(r.base)) + ", less " + M(r.paid) + " paid by then" +
        (r.interest ? ": short " + M(r.amt) + " × 1% × " + r.months + (r.months > 1 ? " months" : " month") : r.free ? ": at least " + T.pct(r.tol) + ", so nothing" : ": nothing short"), Math.round(r.interest)]);
    });
    work.push(["Advance tax paid so far", "", -have], ["Left for the year", "", left]);

    var relief = !late ? "Relief for late gains is not needed: everything came before the first date it was due. "
      : met ? (have >= net ? "The relief in section 425(4) applies. " : "The relief in section 425(4) applies if you pay in full by " + X.words(pl.last) + ". ") : "";
    var first = plan.filter(function (p) { return p.pay > 0; })[0], verdict, sub;
    if (over) {
      verdict = left ? "<em>" + M(left) + "</em> left to pay as self-assessment tax" : "The tax on your gains is <em>fully paid</em>";
      sub = left ? X.words(pl.last) + " has passed with part of the tax unpaid, so the relief for gains in section 425(4) may not cover you. Pay now to stop more interest." :
        "What you paid by " + X.words(pl.last) + " covers the year’s tax after TDS. " + relief;
    } else if (first) {
      verdict = "Pay <em>" + M(first.pay) + "</em> by " + X.words(first.iso);
      sub = "They add " + M(gains) + " to the year’s tax after TDS. " + relief + (late ? "Then they cost no interest for the dates before they came." : "");
    } else {
      verdict = "Nothing more to pay: <em>you have caught up</em>";
      sub = "The " + M(have) + " paid so far covers the year’s tax after TDS, gains included. " + relief;
    }
    if (hi || b424) {
      var h = "<b>" + M(hi + b424) + " of interest looks fixed already.</b> ";
      if (hi) h += "It is for " + c.rows.filter(function (r) { return r.iso < today && r.interest; }).map(function (r) { return X.words(r.iso); }).join(", ").replace(/, ([^,]*)$/, " and $1") + ". ";
      if (b424) h += M(b424) + " of it is under section 424, and it grows each month until you pay. ";
      if (lo < hi) h += "Read by its words, section 425(4) could bring it down to " + M(lo) + ", because it asks only that the tax on a gain is paid in full by " + X.words(pl.last) + ".";
      out.hint = h.trim();
    }
    if (gains < gtax) notes.push("Your TDS was more than the tax on your other income, so " + M(gtax - gains) + " of the tax on the gains is already covered.");
    if (list.some(function (r) { return r.d > today; })) notes.push("Gains dated after " + X.words(today) + " are treated as planned sales. Work it out again if the sale changes.");
    if (paid.some(function (x, i) { return x && i > 0 && today <= pl.all[i - 1].iso; })) notes.push("You entered a payment for a period that has not begun. It is counted as if already paid.");
    if (list.some(function (r) { return r.kind === "elt"; })) notes.push("The yearly " + T.lakh(TB.tax.L.ltcgExempt) + " tax-free amount for long-term gains on shares goes to your earliest such gains first.");
    if (list.some(function (r) { return r.kind === "div"; })) notes.push("The relief does not cover a loan or advance from a closely held company that is taxed as a dividend (section 425(6)).");
    notes.push("The interest is an estimate. The tax department works out the final figure from your return, where gains and dividends are reported by period.");

    if (first) next.push("Pay " + M(first.pay) + " through e-Pay Tax on the e-filing portal, as advance tax for tax year " + YEAR + ".");
    else if (over && left) next.push("Pay " + M(left) + " plus the interest as self-assessment tax, then file by " + X.words(last) + ".");
    next.push("Keep the challan and the sale statement for each gain. The return asks when in the year each gain or dividend came.");
    if (!over) next.push("Sell again before 31 March? Add the gain here and pay its tax by " + X.words(pl.last) + " at the latest.");

    out.n.pay = first ? first.pay : 0; out.n.fixed = hi; out.n.low = lo; out.n.skip = skip; out.n.b424 = b424; out.n.relief = late && met ? 1 : 0;
    plan.forEach(function (p, i) { out.n["d" + (i + 1)] = p.pay; });
    list.forEach(function (r, i) { out.n["g" + (i + 1)] = r.add; });
    out.verdict = verdict; out.sub = sub;
    out.rows = [["Tax the gains and dividends add, after TDS", gains], ["Tax after TDS, whole year", net], ["Advance tax paid so far", have], ["Left for the year", left],
      hi + b424 ? ["Interest already fixed, about", hi + b424] : null, left ? ["Interest if you pay nothing until " + X.words(last) + ", about", skip] : null].filter(Boolean);
    out.table = plan.length ? { head: ["Pay by", "Share of regular tax", "Regular tax due by then", "Tax on gains and dividends by then", "Pay now or by then"], rows: plan.map(function (p) {
      return { cls: p === first ? "hi" : "", cells: [X.words(p.iso), T.pct(p.pct), p.reg, p.g, p.pay] };
    }) } : { head: ["Date", "Item", "Amount", "Tax it adds", "After TDS"], rows: gtable };
    out.next = '<p><b>Next steps</b></p><ul class="cc-l"><li>' + next.join("</li><li>") + "</li></ul>";
    out.text = T.strip(verdict) + ". Tax on gains after TDS " + M(gains) + "; left for the year " + M(left) + ".";
    out.csv = [["Date", "Item", "Amount", "Tax it adds", "After TDS"]].concat(gtable, [["", "", "", "", ""], ["Pay by", "", "", "", "Amount"]], plan.map(function (p) { return [X.words(p.iso), "", "", "", p.pay]; }));
    return out;
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
