/* Shared sums for the trading calculators, intraday (trade-intraday.js) and F&O (trade-fo.js), tax year 2026-27.

   TB.trade.book(v, f)      profit and loss from the totals or from the rows (bought for, sold for)
   TB.trade.expenses(v)     the expense fields added up
   TB.trade.one(o, regime)  losses set off as the law allows, then tax through TB.tax.compute
   TB.trade.run(o, key)     one() in both regimes, and again without the activity in o[key] for the difference
   TB.trade.audit(o)        the tax-audit test under section 44AB (now 63): TB.auditRule in audit-rule.js
   TB.trade.advance(...)    advance tax instalments
   TB.trade.report(p)       the result object both calculators show

   The law used (Income-tax Act, 1961 section, then the Income-tax Act, 2025 one):
   - Intraday shares are speculative (43(5), now 66(31)); F&O on a recognised exchange is not.
   - A speculative loss offsets only speculative profit, and carries forward 4 years (73, now 113).
   - Another business loss offsets speculative profit (same head, 70, now 108), then any other head except salary
     (71, now 109); the rest carries forward 8 years against business income only (72, now 112).
   - Losses carry forward only from a return filed by the due date (80, now 121).
   Tax itself is never worked out here: TB.tax.compute does it. */
(function () {
  var T = TB.T;
  // The short-term rate on listed shares (111A), from tax.js.
  var STCG = TB.tax.SPECIAL.filter(function (s) { return s.key === "stcg111a"; })[0].rate;
  var pos = function (x) { return Math.max(0, +x || 0); };
  var L = (TB.trade = { pos: pos });
  var M = function (n) { return T.money(n); };
  // Every order in which a business loss can go against other income; one() keeps the one that leaves least tax.
  var ORDERS = [["other", "stcg", "ltcg"], ["stcg", "other", "ltcg"], ["other", "ltcg", "stcg"],
    ["stcg", "ltcg", "other"], ["ltcg", "other", "stcg"], ["ltcg", "stcg", "other"]];
  var DUE = "31 August 2027", DUE_AUDIT = "31 October 2027";
  // Dated text: true once an India-time date is past (site.js TB.daysLeft); the wording switches the day after.
  var gone = function (iso) { return !!(TB.daysLeft && TB.daysLeft(iso) < 0); };
  var LATE = "a late return is possible until 31 December 2027, with a fee of ₹1,000, or ₹5,000 if your income is over ₹5 lakh";
  // Advance tax dates for 2026-27: label, date, share of the year's tax paid by then, short label for the table.
  L.DATES = [["15 June 2026", "2026-06-15", 0.15, "15 Jun 2026"], ["15 September 2026", "2026-09-15", 0.45, "15 Sep 2026"],
    ["15 December 2026", "2026-12-15", 0.75, "15 Dec 2026"], ["15 March 2027", "2027-03-15", 1, "15 Mar 2027"]];

  // Profit and loss (as positive numbers) from the totals, or from the rows when f.mode is "row".
  L.book = function (v, f) {
    var row = v[f.mode] === "row", rows = [], win = 0, lose = 0;
    if (row) {
      T.list(v, f.rep).forEach(function (r) {
        var b = pos(r.buy), s = pos(r.sell);
        if (!b && !s) return;
        var d = s - b;
        if (d > 0) win += d; else lose -= d;
        rows.push({ buy: b, sell: s, d: d });
      });
    } else {
      win = pos(v[f.win]);
      lose = pos(v[f.lose]);
    }
    return { row: row, rows: rows, win: win, lose: lose, gross: win - lose, turnover: win + lose };
  };

  L.EXP = [["brk", "Brokerage and exchange charges"], ["stt", "STT"], ["net", "Internet and phone"],
    ["dep", "Depreciation on your computer and phone"], ["adv", "Advisory, data and software"], ["oth", "Other trading costs"]];
  L.expenses = function (v) {
    var lines = [], total = 0;
    L.EXP.forEach(function (e) { var x = pos(v[e[0]]); if (x) { lines.push([e[1], x]); total += x; } });
    return { total: total, lines: lines };
  };

  // The inputs both calculators share, with the two trading results given.
  L.inputs = function (v, res) {
    return { spec: +res.spec || 0, biz: +res.biz || 0, salary: pos(v.salary), other: pos(v.other), stcg: pos(v.stcg),
      ltcg: pos(v.ltcg), bfs: pos(v.bfs), bfb: pos(v.bfb), ded: pos(v.ded), age: pos(v.age), res: v.res !== "nr",
      regime: v.regime === "old" ? "old" : "new" };
  };

  // Set-off and tax in one regime. o.spec is the speculative result and o.biz the other business result, both after
  // expenses; a loss is negative.
  L.one = function (o, rg) {
    var s = +o.spec || 0, b = +o.biz || 0, x = { regime: rg, bizVsSpec: 0, bfsUsed: 0, bfbUsed: 0 };
    // 1. Same head: a business loss comes off speculative profit. A speculative loss stays where it is.
    if (b < 0 && s > 0) { x.bizVsSpec = Math.min(s, -b); s -= x.bizVsSpec; b += x.bizVsSpec; }
    x.cfSpec = Math.max(0, -s); s = Math.max(0, s);
    var loss = Math.max(0, -b); b = Math.max(0, b);
    // 2. Earlier losses: speculative ones against speculative profit, then other business losses against any business
    //    profit, other business first (a speculative loss can use only speculative profit).
    x.bfsUsed = Math.min(s, pos(o.bfs)); s -= x.bfsUsed;
    var u = Math.min(b, pos(o.bfb)); b -= u; x.bfbUsed = u;
    u = Math.min(s, pos(o.bfb) - x.bfbUsed); s -= u; x.bfbUsed += u;
    x.spec = s; x.biz = b;
    // 3. Other heads: what is left of a business loss comes off other income and capital gains, never salary.
    var best = null;
    ORDERS.forEach(function (ord) {
      var got = { other: pos(o.other), stcg: pos(o.stcg), ltcg: pos(o.ltcg) }, used = { other: 0, stcg: 0, ltcg: 0 }, left = loss;
      ord.forEach(function (k) { var q = Math.min(left, got[k]); got[k] -= q; used[k] = q; left -= q; });
      var t = TB.tax.compute({ regime: rg, age: o.age, resident: o.res !== false, salary: pos(o.salary),
        other: b + s + got.other, stcg111a: got.stcg, ltcg112a: got.ltcg, dedOld: pos(o.ded), dedNew: 0 });
      if (!best || t.total < best.t.total) best = { t: t, used: used, left: left };
    });
    x.tax = best.t; x.used = best.used; x.cfBiz = best.left;
    x.setoff = x.bizVsSpec + best.used.other + best.used.stcg + best.used.ltcg;
    x.bfsLeft = pos(o.bfs) - x.bfsUsed; x.bfbLeft = pos(o.bfb) - x.bfbUsed;
    return x;
  };

  // Both regimes, and both again without the activity in o[key] ("spec" or "biz") to show what it adds or saves.
  L.run = function (o, key) {
    var rg = o.regime === "old" ? "old" : "new", b0 = Object.assign({}, o), r = { rg: rg };
    b0[key] = 0;
    r["new"] = L.one(o, "new"); r.old = L.one(o, "old");
    r.base = { "new": L.one(b0, "new"), old: L.one(b0, "old") };
    r.me = r[rg]; r.alt = r[rg === "new" ? "old" : "new"];
    r.diff = r.me.tax.total - r.base[rg].tax.total;
    return r;
  };

  // The audit test is TB.auditRule (audit-rule.js), the same rule as the tax audit checker: turnover over ₹10 crore
  // (₹1 crore with more than 5% in cash), unless the profit declared is the presumptive one (section 63(2)); or, within
  // the presumptive scheme's limits, profit under 6% of turnover with income above the basic exemption (section 58(3),
  // "probably", level 1; level 2 after using the scheme in the last five years, section 58(7) and (8)). Trading is all
  // by bank, so the presumptive profit is 6% of the trading turnover; the cash box ("receipts or payments") is taken as
  // more than 5% of both, the stricter reading.
  L.audit = function (o) {
    var t = pos(o.turnover) + pos(o.oturn);
    var a = TB.auditRule({ kind: "biz", turnover: t, lowR: !o.cash, lowP: !o.cash, used: !!o.presum, profit: o.profit,
      deemed: pos(o.turnover) ? Math.round(0.06 * pos(o.turnover)) : 0, ti: o.ti, basic: o.basic });
    a.need = a.level > 0;
    return a;
  };

  function today() {
    var d = new Date(), p = function (n) { return (n < 10 ? "0" : "") + n; };
    return d.getFullYear() + "-" + p(d.getMonth() + 1) + "-" + p(d.getDate());
  }
  // Advance tax: due when the year's tax after TDS is ₹10,000 or more; 15%, 45%, 75% and 100% by the four dates.
  L.advance = function (total, tds, paid, on) {
    var due = Math.max(0, total - pos(tds)), a = { due: due, need: due >= 10000, paid: pos(paid) }, d = on || today();
    a.rows = L.DATES.map(function (x) { return { label: x[0], iso: x[1], pct: x[2], short: x[3], cum: Math.round(due * x[2]) }; });
    a.next = a.rows.filter(function (x) { return x.iso >= d; })[0] || null;
    a.now = Math.max(0, (a.next ? a.next.cum : due) - a.paid);
    return a;
  };

  function count(rows, sign) {
    var n = rows.filter(function (r) { return sign > 0 ? r.d > 0 : r.d < 0; }).length;
    return n + (n === 1 ? " trade" : " trades");
  }
  function words(a) { return a.length < 2 ? a.join("") : a.slice(0, -1).join(", ") + " and " + a[a.length - 1]; }
  var cap = function (s) { return s.charAt(0).toUpperCase() + s.slice(1); };

  // The result both calculators show. p: kind "spec" | "biz", what ("intraday" | "F&O"), bk, ex, v, o, run, prem.
  L.report = function (p) {
    var v = p.v, o = p.o, R = p.run, rg = R.rg, me = R.me, t = me.tax, base = R.base[rg], bk = p.bk, ex = p.ex;
    var spec = p.kind === "spec", what = p.what, net = bk.gross - ex.total;
    var otherNet = spec ? o.biz : o.spec, otherName = spec ? "F&O" : "intraday";
    var rname = rg === "new" ? "new regime" : "old regime", aname = rg === "new" ? "old regime" : "new regime";
    var basic = TB.tax.slabsFor(rg, o.age, o.res)[0].to;
    var aud = L.audit({ turnover: bk.turnover, oturn: v.oturn, cash: v.cash, presum: v.presum, profit: net, ti: t.ti, basic: basic });
    // TDS left blank: assume the employer deducts the tax on the salary alone, as payroll does.
    var tdsGiven = !!(v._given && v._given.tds), tds = pos(v.tds);
    if (!tdsGiven && o.salary) tds = TB.tax.compute({ regime: rg, age: o.age, resident: o.res, salary: o.salary, dedOld: o.ded, dedNew: 0 }).total;
    var adv = L.advance(t.total, tds, v.paid);
    var extra = Math.max(0, R.diff), saved = Math.max(0, -R.diff), due = aud.need ? DUE_AUDIT : DUE;
    var u = me.used, tgt = [];
    if (me.bizVsSpec) tgt.push("intraday profit");
    if (u.other) tgt.push("interest and other income");
    if (u.stcg) tgt.push("short-term gains");
    if (u.ltcg) tgt.push("long-term gains");
    var verdict, sub, notes = [], hints = [];

    // ---------------------------------------------------------------- the headline
    if (net > 0) {
      var eaten = (spec ? me.bfsUsed + Math.min(net, me.bfbUsed) : Math.min(net, me.bfbUsed)) + (spec ? me.bizVsSpec : 0);
      if (extra) {
        verdict = "Tax on your " + what + " profit: <em>" + M(extra) + "</em>";
        sub = M(net) + " of profit after expenses is " + (spec ? "speculative business income" : "business income") +
          ", taxed at your slab rate on top of your other income. Your total tax for " + TB.year() + " in the " + rname + ": " + M(t.total) + ".";
      } else {
        verdict = "No tax on your " + what + " profit";
        sub = eaten >= net ? "Losses " + (spec && me.bizVsSpec ? "from F&O and earlier years" : "from earlier years") + " cover all " + M(net) + " of it." :
          rg === "new" && o.res && t.ti <= TB.tax.rebateFor().upto ? "Your total income of " + M(t.ti) + " is within " + T.lakh(TB.tax.rebateFor().upto) + ", so the rebate covers the tax." :
          "Your income stays within the tax-free limit.";
      }
    } else if (net < 0) {
      var lossAmt = -net;
      if (spec) {
        verdict = "Your intraday loss of <em>" + M(lossAmt) + "</em> carries forward";
        sub = "A speculative loss offsets only speculative profit, so it can’t reduce your salary, other income" +
          (otherNet > 0 ? " or F&O profit" : "") + ". Use it against intraday profit in the next four years; " + (gone("2027-08-31") ? "only a return filed by the due date, " + DUE + ", keeps it, and that date has passed." : "file your return by " + DUE + " to keep it.");
      } else if (saved) {
        verdict = "Your F&O loss saves <em>" + M(saved) + "</em> this year";
        sub = M(me.setoff) + " of it is set off against your " + words(tgt) + (me.cfBiz ? ", and " + M(me.cfBiz) +
          " carries forward for up to eight years." : ". Nothing is left to carry forward.") + " None of it can reduce your salary.";
      } else if (me.cfBiz) {
        verdict = (me.setoff ? "<em>" + M(me.cfBiz) + "</em> of your F&O loss carries forward" : "Your F&O loss of <em>" + M(lossAmt) + "</em> carries forward");
        sub = "A business loss can’t be set off against salary. Use it against business income, F&O and intraday profit included, " +
          "in the next eight years; " + (gone("2027-08-31") ? "only a return filed by the due date, " + DUE + ", keeps it, and that date has passed." : "file your return by " + DUE + " to keep it.");
      } else {
        verdict = "Your F&O loss is used up, but saves no tax";
        sub = "The law sets it off against your " + words(tgt) + ", which wasn’t taxed anyway, so nothing is left to carry forward.";
      }
    } else {
      verdict = "No " + what + " profit or loss after expenses";
      sub = "Your expenses take the result to nil, so the trading adds no tax. Your total tax for " + TB.year() + " in the " + rname + ": " + M(t.total) + ".";
    }

    // ---------------------------------------------------------------- key figures
    var rows = [
      [cap(what) + (net < 0 ? " loss" : " profit") + " after expenses", Math.abs(net)],
      ["Turnover for the tax audit test", bk.turnover],
      ["Tax audit", aud.why === "turnover" ? "Needed: turnover over " + aud.limWords : aud.why === "lock-in" ? "Needed: see below" :
        aud.level === 1 ? "Probably needed: check with your CA" : aud.overT ? "Not needed on the presumptive scheme: see below" : "Not needed"],
      ["Return", gone(aud.need ? "2027-10-31" : "2027-08-31") ? "ITR-3, due by " + due + ", which has passed; " + LATE : "ITR-3, by " + due],
      me.cfSpec ? ["Speculative loss to carry forward, four years", me.cfSpec] : null,
      me.cfBiz ? ["Business loss to carry forward, eight years", me.cfBiz] : null,
      adv.need ? (adv.next ? ["Advance tax to pay by " + adv.next.label, adv.now || "Paid up"] : ["Advance tax still to pay", adv.now || "Paid up"]) :
        ["Advance tax", "Not needed"]
    ];

    // ---------------------------------------------------------------- both regimes
    var cmp = ["new", "old"].map(function (g) {
      var x = R[g].tax, d = x.total - R.base[g].tax.total, oth = R[g === "new" ? "old" : "new"].tax.total;
      return { label: (g === "new" ? "New regime" : "Old regime") + (g === rg ? ", yours" : ""), value: x.total, win: x.total < oth,
        rows: [["Total income", x.ti], [net < 0 ? "Tax the loss saves" : "Tax on the " + what + " profit", Math.abs(d)]] };
    });

    // ---------------------------------------------------------------- tables
    var html = "", table = null;
    if (bk.row && bk.rows.length) {
      table = { head: ["Trade", "Bought for", "Sold for", "Profit or loss", "In turnover"], rows: bk.rows.map(function (r, i) {
        return [String(i + 1), r.buy, r.sell, r.d, Math.abs(r.d)];
      }), foot: ["Total", "", "", bk.gross, bk.turnover] };
    }
    if (!spec && net < 0) {
      var lt = { head: ["Your F&O loss", "Amount"], rows: [["Set off against intraday profit", me.bizVsSpec],
        ["Set off against interest and other income", u.other], ["Set off against short-term gains", u.stcg],
        ["Set off against long-term gains", u.ltcg], ["Carried forward, up to eight years", me.cfBiz]].filter(function (r) { return r[1]; }),
        foot: ["Loss after expenses", -net] };
      if (table) html += '<p class="trade-h">Where the loss goes</p>' + T.table(lt); else table = lt;
    }
    if (adv.need) {
      html += '<p class="trade-h">Advance tax for 2026-27, on ' + M(adv.due) + " of tax after TDS</p>" + T.table({
        head: ["By", "Share", "Total by then", "Instalment"], rows: adv.rows.map(function (x, i) {
          return { cls: adv.next && x.iso === adv.next.iso ? "hi" : "", cells: [x.short, T.pct(x.pct), x.cum, x.cum - (i ? adv.rows[i - 1].cum : 0)] };
        }) });
    }

    // ---------------------------------------------------------------- how we worked it out
    var work = [["Profit on winning trades", bk.row ? count(bk.rows, 1) : "", bk.win],
      ["Loss on losing trades", bk.row ? count(bk.rows, -1) : "", -bk.lose]];
    ex.lines.forEach(function (l) { work.push(["Less " + (/^[A-Z]{2}/.test(l[0]) ? l[0] : l[0].charAt(0).toLowerCase() + l[0].slice(1)), "", -l[1]]); });
    work.push([cap(what) + " result after expenses", spec ? "Speculative business income" : "Non-speculative business income", net]);
    if (otherNet) work.push([cap(otherName) + " result after its expenses", spec ? "Non-speculative business income" : "Speculative business income", otherNet]);
    if (me.bizVsSpec) work.push(["F&O loss set off against intraday profit", "Same head of income, so this is allowed", -me.bizVsSpec]);
    if (me.bfsUsed) work.push(["Less speculative losses from earlier years", "Only against speculative profit", -me.bfsUsed]);
    if (me.bfbUsed) work.push(["Less business losses from earlier years", "Against any business profit", -me.bfbUsed]);
    if (u.other) work.push(["Business loss set off against interest and other income", "Never against salary", -u.other]);
    if (u.stcg) work.push(["Business loss set off against short-term gains", "Taxed at " + T.pct(STCG, 1) + ", so this saves the most", -u.stcg]);
    if (u.ltcg) work.push(["Business loss set off against long-term gains", "Before the " + T.lakh(TB.tax.L.ltcgExempt) + " exemption", -u.ltcg]);
    if (me.cfSpec) work.push(["Speculative loss carried forward", "Four tax years, against speculative profit only", me.cfSpec]);
    if (me.cfBiz) work.push(["Business loss carried forward", "Eight tax years, against business income only", me.cfBiz]);
    work.push(["Trading income left to tax", "After the set-offs above; it joins your other income at slab rates", me.spec + me.biz]);
    t.lines.forEach(function (l) { work.push([l[0] === "Other income taxed at slab rates" ? "Trading and other income at slab rates" : l[0], "", l[1]]); });
    work.push(["Tax without the " + what + " trading", "The same income without it, in the " + rname, base.tax.total]);
    work.push([net < 0 ? "Tax the loss saves" : "Extra tax from the " + what + " trading", "", Math.abs(R.diff)]);
    if (adv.due || tds) {
      work.push(["Less TDS", tdsGiven ? "What you entered" : "Assumed: the tax on your salary alone, which your employer deducts", -Math.min(tds, t.total)]);
      work.push(["Tax left for advance tax", adv.need ? "₹10,000 or more, so it is paid in instalments" : "Under ₹10,000, so no advance tax", adv.due]);
    }

    // ---------------------------------------------------------------- hints and notes
    if (aud.need && aud.why === "turnover")
      hints.push("<b>Tax audit needed.</b> Your business turnover of " + M(aud.t) + " is above the " + aud.limWords + " limit. A chartered " +
        (gone("2027-10-31") ? "accountant audits your accounts; Form 26 was due by 30 September 2027 and your return by " + DUE_AUDIT + "." :
        gone("2027-09-30") ? "accountant audits your accounts; Form 26 was due by 30 September 2027, and your return is due by " + DUE_AUDIT + "." :
        "accountant audits your accounts and files Form 26 by 30 September 2027, and your return is due by " + DUE_AUDIT + "."));
    if (aud.why === "lock-in")
      hints.push("<b>Tax audit needed.</b> You used presumptive tax in the last five years and now declare less than 6% of your " +
        what + " turnover as profit, with income above the basic exemption (section 58(7) and (8)). See a chartered accountant: " +
        "you need books and an audit, and you can’t go back to presumptive tax for five years.");
    if (!aud.level && aud.overT)
      hints.push("<b>Over the " + aud.limWords + " limit, but within the presumptive scheme.</b> Section 63(2) excuses the audit if you " +
        "declare your profit under the presumptive scheme (section 58(2)): at least 6% of turnover, " + M(aud.deemed) + " here. Whether " +
        "traders can use the scheme is disputed; if you declare from your books instead, you need an audit. Check with your CA.");
    if (spec && net < 0 && otherNet > 0)
      hints.push("<b>Your intraday loss can’t reduce your F&O profit.</b> A speculative loss offsets only speculative profit; the " +
        M(otherNet) + " of F&O profit is taxed in full.");
    if (aud.why === "lower")
      hints.push(TB.auditRule.caveat(what + " turnover", M(aud.deemed) + " (6%)", true));
    if (R.alt.tax.total < t.total)
      hints.push("<b>The " + aname + " would cost " + M(t.total - R.alt.tax.total) + " less.</b> With business income you are in the new " +
        "regime unless you opt out with a form filed by the return’s due date, and once out you can come back only once.");
    if (aud.near)
      hints.push("<b>Close to the audit limit.</b> Your turnover is " + T.pct(aud.t / aud.lim) + " of the " + aud.limWords +
        " limit. Count every trade, and check the turnover with your chartered accountant before 31 March 2027.");
    if (!spec && u.ltcg && pos(o.ltcg) <= TB.tax.L.ltcgExempt)
      notes.push("Part of the loss goes against long-term gains that the " + T.lakh(TB.tax.L.ltcgExempt) + " exemption would have left untaxed. The return’s " +
        "set-off schedule works this way; ask a chartered accountant if it matters to you.");
    if (spec && bk.row && !pos(v.stt)) {
      var sold = bk.rows.reduce(function (a, r) { return a + r.sell; }, 0);
      if (sold) notes.push("STT on these sales would be about " + M(Math.round(sold * 0.00025)) + " (0.025% of what you sold for). Add it under " +
        "expenses from your contract notes.");
    }
    if (!spec && pos(p.prem))
      notes.push("Under the older edition of the guidance note, which added the premium on options sold, your turnover would be " +
        M(bk.turnover + pos(p.prem)) + ".");
    if (!tdsGiven && tds && adv.due) notes.push("Advance tax assumes TDS of " + M(tds) + ", the tax on your salary alone, which your employer " +
      "deducts. Enter your own figure under Tax audit and advance tax.");
    if (adv.need && o.age >= 60) notes.push("The advance tax exemption for seniors doesn’t apply to you: you have business income.");
    if (adv.need && !adv.next) notes.push("Tax paid by 31 March 2027 still counts as advance tax; after that, pay it as self-assessment tax before you file.");
    if (adv.need) notes.push("Missing an instalment costs interest of 1% a month on the shortfall: see the " +
      '<a href="' + TB.base + 'interest-234-calculator/">interest calculator</a>.');
    if (me.bfsLeft || me.bfbLeft) notes.push("Earlier losses still unused: " + (me.bfsLeft ? M(me.bfsLeft) + " speculative" : "") +
      (me.bfsLeft && me.bfbLeft ? " and " : "") + (me.bfbLeft ? M(me.bfbLeft) + " business" : "") + ". They keep their own time limits.");
    notes.push("Turnover follows the ICAI guidance note on tax audit: the profit or loss on each trade, added up without the sign. " +
      "ICAI’s guidance note under the new Act was still a draft in December 2026.");
    if (!o.res) notes.push("Non-residents get no rebate, and the higher old-regime exemptions at 60 and 80 are for residents only.");

    var csv = [["Step", "How", "Amount"]].concat(work.map(function (w) { return [T.strip(w[0]), T.strip(w[1]), w[2]]; }));
    return {
      verdict: verdict, sub: sub, cmp: cmp, rows: rows, table: table, html: html, hint: hints[0] || "",
      work: work, notes: hints.slice(1).concat(notes), csv: csv,
      share: T.strip(verdict) + ". " + cap(what) + " turnover " + M(bk.turnover) + "; tax audit " + (aud.level === 2 ? "needed" : aud.level ? "probably needed" : "not needed") + ".",
      n: { net: net, turnover: bk.turnover, win: bk.win, lose: bk.lose, expenses: ex.total, extra: extra, saved: saved,
        total: t.total, totalNew: R["new"].tax.total, totalOld: R.old.tax.total, ti: t.ti,
        cfSpec: me.cfSpec, cfBiz: me.cfBiz, bfsUsed: me.bfsUsed, bfbUsed: me.bfbUsed, bizVsSpec: me.bizVsSpec,
        vsOther: u.other, vsStcg: u.stcg, vsLtcg: u.ltcg, audit: aud.need ? 1 : 0, auditLevel: aud.level, tds: tds, advDue: adv.due, advNeed: adv.need ? 1 : 0,
        adv75: adv.rows[2].cum, older: bk.turnover + pos(p.prem) }
    };
  };

  // Show the totals or the rows, whichever the "mode" buttons pick.
  L.mode = function (ctx, rep) {
    var b = ctx.form.querySelector('[data-seg="mode"] [aria-pressed="true"]'), row = !!b && b.getAttribute("data-v") === "row";
    var tot = ctx.form.querySelector(".trade-tot"), fs = ctx.form.querySelector('[data-rep="' + rep + '"]');
    if (tot) tot.hidden = row;
    if (fs) fs.hidden = !row;
  };
})();
