/* Other income and capital gains plan: the engine. TB.pro.income(input, year) returns your tax with and without each kind of income,
   how each is taxed, advance tax, the ITR form, and the actions that cut tax, ranked by rupees. Every tax figure comes from TB.tax.compute.
   Pure: no page, no storage. pro-income-page.js reads the form and draws the result.
   Order of the sums: (1) the salary side, as step 1 and 3 work it; (2) each income in its own bucket (slab, 20% equity short-term,
   12.5% long-term, 30% crypto); (3) capital losses set off the way the law allows, trying the orders that cost least;
   (4) the actions, applied one after another so their rupees add up to the saving. */
(function () {
  var TB = window.TB, pro = (TB.pro = TB.pro || {}), L = TB.tax.L, R = Math.round;
  var START = TB.tax.YEAR, EX = L.ltcgExempt, CESS = 1 + L.cess;
  var n = function (x) { x = +x; return isFinite(x) && x > 0 ? x : 0; };
  var M = function (x) { return TB.inr ? TB.inr(R(x), true) : "₹" + R(x).toLocaleString("en-IN"); };
  // Capital gains rates from tax.js (TB.tax.SPECIAL), and the figures as the text shows them ("12.5%", "₹1.25 lakh").
  var SP = {}; TB.tax.SPECIAL.forEach(function (s) { SP[s.key] = s.rate; });
  var pc = function (r) { return Math.round(r * 1000) / 10 + "%"; };
  var EXL = "₹" + Math.round(EX / 1000) / 100 + " lakh", LTP = pc(SP.ltcg112a), STP = pc(SP.stcg111a);
  var ADV = 10000;   // advance tax applies when the tax left after TDS is this much or more (the site's figure, see adv-core.js)
  var PRES_LIM = 5e6;   // 44ADA receipts limit used here: ₹50 lakh (₹75 lakh needs 5% or less in cash: not assumed)

  var NUM = ["ctc", "basic", "hra", "enps", "epfEr", "gratuity", "epf", "gross", "rent", "age", "d80self", "d80par", "homeInt", "homePrin", "c80", "nps1b",
    "oiSav", "oiFd", "oiFdTds", "oiDiv", "oiDivTds", "oiRent", "oiMuni", "oiRentInt", "oiEqSt", "oiEqLt", "oiEqUnreal", "oiHoldGain", "oiOtherSt", "oiOtherLt", "oiOtherLtIdx",
    "oiStLoss", "oiLtLoss", "oiLossBook", "oiEsopPerq", "oiEsopGain", "oiFee", "oiFeeCost", "oiFeeTds", "oiVda", "oiVdaLoss", "oiVdaTds"];

  function norm(v, year) {
    v = v || {};
    var o = {};
    NUM.forEach(function (k) { o[k] = n(v[k]); });
    o.salaryGiven = o.ctc > 0 || o.gross > 0;
    if (o.ctc && TB.pro.fill) {
      var f = TB.pro.fill(v, year);
      o.basic = f.basic; o.hra = f.hra; o.epfEr = f.epfEr; o.epf = f.epf;
      o.salary = Math.max(0, o.ctc - o.epfEr - o.gratuity);
    } else o.salary = o.gross;
    // LTA, meal card and phone inside CTC: the meal card and phone come off salary in both regimes, LTA in the old regime only
    // (TB.pro.allow, the reading every pro page shares, pro-common.js)
    o.al = TB.pro.allow ? TB.pro.allow(v) : { lta: 0, both: 0 };
    o.metro = v.city !== "other";
    o.parSenior = !!v.parSenior;
    o.oiEsopIn = !!v.oiEsopIn;
    o.oiEsopKind = /^(stl|ltl|sto|lto)$/.test(v.oiEsopKind) ? v.oiEsopKind : "ltl";
    o.oiLossKind = v.oiLossKind === "lt" ? "lt" : "st";
    o.oiFeeProf = v.oiFeeProf === "no" ? "no" : "yes";
    o.regime = v.regime === "old" || v.regime === "new" ? v.regime : "best";
    o.oiHoldBuy = /^\d{4}-\d{2}-\d{2}$/.test(v.oiHoldBuy || "") ? v.oiHoldBuy : "";
    o.oiHoldSell = /^\d{4}-\d{2}-\d{2}$/.test(v.oiHoldSell || "") ? v.oiHoldSell : "";
    o.asof = /^\d{4}-\d{2}-\d{2}$/.test(v.asof || "") ? v.asof : (TB.todayIST ? TB.todayIST() : new Date().toISOString().slice(0, 10));
    return o;
  }

  // Dates, in UTC so no time zone moves a day.
  var dt = function (s) { var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s); return m ? new Date(Date.UTC(+m[1], +m[2] - 1, +m[3])) : null; };
  var iso = function (d) { return d.toISOString().slice(0, 10); };
  function addMonths(d, k) {
    var y = d.getUTCFullYear(), m = d.getUTCMonth() + k, day = d.getUTCDate(), last = new Date(Date.UTC(y, m + 1, 0)).getUTCDate();
    return new Date(Date.UTC(y, m, Math.min(day, last)));
  }
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var words = function (s) { return +s.slice(8) + " " + MON[+s.slice(5, 7) - 1] + " " + s.slice(0, 4); };

  // The income side: every figure in S is a rupee amount a year, kept apart so each can be taken out and the tax recomputed.
  function mkState(o) {
    var holdLong = null, holdFrom = "";
    if (o.oiHoldGain > 0 && o.oiHoldBuy && o.oiHoldSell) {
      var b = dt(o.oiHoldBuy), s = dt(o.oiHoldSell);
      holdFrom = iso(new Date(addMonths(b, 12).getTime() + 864e5));   // listed equity: long-term once held for more than 12 months
      holdLong = s > addMonths(b, 12);
    }
    var perq = o.oiEsopPerq;
    return { sav: o.oiSav, fd: o.oiFd, div: o.oiDiv, rent: o.oiRent, muni: o.oiMuni, rentInt: o.oiRentInt,
      eqSt: o.oiEqSt, eqLt: o.oiEqLt, otherSt: o.oiOtherSt, otherLt: o.oiOtherLt, otherLtIdx: o.oiOtherLtIdx, stLoss: o.oiStLoss, ltLoss: o.oiLtLoss,
      perq: perq, salAdj: o.oiEsopIn ? 0 : perq, esop: o.oiEsopGain, esopKind: o.oiEsopKind,
      hold: holdLong === null ? 0 : o.oiHoldGain, holdLong: holdLong, holdFrom: holdFrom,
      fee: o.oiFee > 0 ? Math.max(0, o.oiFee - o.oiFeeCost) : 0, vda: o.oiVda, tta: false, defer: 0 };
  }
  var copy = function (S, ch) { var x = {}; for (var k in S) x[k] = S[k]; for (var j in (ch || {})) x[j] = ch[j]; return x; };

  // The five buckets of capital gains: listed equity short and long term, everything else short (slab) and long (12.5%), and
  // long-term gains on land or buildings bought before 23 July 2024 that a resident has taxed at 20% with indexation (ltIdx).
  function buckets(S) {
    var b = { stEq: S.eqSt, ltEq: S.eqLt, stOth: S.otherSt, ltOth: S.otherLt, ltIdx: S.otherLtIdx || 0 };
    if (S.hold) b[S.holdLong ? "ltEq" : "stEq"] += S.hold;
    if (S.esop) b[{ stl: "stEq", ltl: "ltEq", sto: "stOth", lto: "ltOth" }[S.esopKind]] += S.esop;
    return b;
  }
  // Short-term loss sets off any gain; long-term loss only long-term gains. The orders tried are the ones that can differ in tax.
  var ST_ORD = [["stEq", "ltIdx", "stOth", "ltOth", "ltEq"], ["stOth", "stEq", "ltIdx", "ltOth", "ltEq"]];
  var LT_ORD = [["ltIdx", "ltOth", "ltEq"], ["ltEq", "ltIdx", "ltOth"]];
  function setoff(b, stL, ltL, so, lo) {
    var x = { stEq: b.stEq, ltEq: b.ltEq, stOth: b.stOth, ltOth: b.ltOth, ltIdx: b.ltIdx }, st = stL, lt = ltL;
    LT_ORD[lo].forEach(function (k) { var t = Math.min(lt, x[k]); x[k] -= t; lt -= t; });
    ST_ORD[so].forEach(function (k) { var t = Math.min(st, x[k]); x[k] -= t; st -= t; });
    return { b: x, carryST: st, carryLT: lt };
  }

  // Tax for one scenario in one regime.
  function oneRegime(o, S, rg) {
    var tta = 0, hraEx = 0;
    var enps = Math.min(o.enps, (rg === "old" ? L.enpsOld : L.enpsNew) * o.basic);
    var salary = Math.max(0, o.salary + S.salAdj - enps - o.al.both);
    var letOut = S.rent > 0 || S.rentInt > 0 ? 0.7 * Math.max(0, S.rent - S.muni) - S.rentInt : 0;
    var home = Math.min(o.homeInt, L.home24b);
    var ded = 0, hp = letOut;
    if (rg === "old") {
      if (o.rent > 0 && o.hra > 0) hraEx = Math.max(0, Math.min(o.hra, o.rent - 0.1 * o.basic, (o.metro ? 0.5 : 0.4) * o.basic));
      salary = Math.max(0, salary - hraEx - o.al.lta);
      hp = letOut - home;
      // own NPS: TB.tax.npsOwn, the rule every page shares (80CCD(1B) up to its limit, the rest under 80CCD(1) inside the 80C limit)
      var sp = TB.tax.npsOwn(o.nps1b, L.enpsOld * o.basic, o.epf + o.c80 + o.homePrin);
      var d80 = Math.min(o.d80self, o.age >= 60 ? L.d80Senior : L.d80) + Math.min(o.d80par, o.parSenior ? L.d80Senior : L.d80);
      ded = sp.c80 + sp.b1 + d80;
      if (S.tta) tta = o.age >= 60 ? Math.min(L.ttb, S.sav + S.fd) : Math.min(L.tta, S.sav);
      ded += tta;
    }
    var best = null, bk = buckets(S);
    for (var so = 0; so < 2; so++) for (var lo = 0; lo < 2; lo++) {
      var s = setoff(bk, S.stLoss, S.ltLoss, so, lo), b = s.b;
      b.ltEq = Math.max(0, b.ltEq - S.defer);
      var r = TB.tax.compute({ regime: rg, year: START, age: o.age, salary: salary, hp: hp,
        other: S.sav + S.fd + b.stOth + S.fee, div: S.div, stcg111a: b.stEq, ltcg112a: b.ltEq, ltcg112: b.ltOth, ltcg112idx: b.ltIdx, vda: S.vda, dedOld: ded, dedNew: 0 });
      if (!best || r.total < best.r.total) best = { r: r, set: s, b: b };
    }
    return { total: best.r.total, res: best.r, set: best.set, b: best.b, tta: tta, hraEx: R(hraEx), letOut: R(letOut), salary: salary, ded: ded, rg: rg };
  }
  function taxOf(o, S, force) {
    var a = oneRegime(o, S, "new"), b = oneRegime(o, S, "old");
    var pick = force === "old" || force === "new" ? force : (b.total < a.total ? "old" : "new");
    var x = pick === "old" ? b : a;
    x.nw = a.total; x.od = b.total; x.cheaper = b.total < a.total ? "old" : "new";
    return x;
  }

  // Each kind of income in its own group, so it can be taken out. zero(S) returns S without that group.
  var GROUPS = [
    ["interest", "Savings and FD interest", function (S) { return copy(S, { sav: 0, fd: 0, tta: false }); }],
    ["dividend", "Dividends", function (S) { return copy(S, { div: 0 }); }],
    ["rent", "Rent from a let-out home", function (S) { return copy(S, { rent: 0, muni: 0, rentInt: 0 }); }],
    ["eq", "Gains on listed shares and equity funds", function (S) { return copy(S, { eqSt: 0, eqLt: 0, hold: 0 }); }],
    ["othg", "Other capital gains (debt funds, gold, property, unlisted)", function (S) { return copy(S, { otherSt: 0, otherLt: 0, otherLtIdx: 0 }); }],
    ["loss", "Capital losses set off", function (S) { return copy(S, { stLoss: 0, ltLoss: 0 }); }],
    ["perq", "ESOP or RSU value at vest or exercise (salary)", function (S, o) { return copy(S, { salAdj: o.oiEsopIn ? -Math.min(S.perq, o.salary) : 0 }); }],
    ["esop", "Sale of ESOP or RSU shares", function (S) { return copy(S, { esop: 0 }); }],
    ["fee", "Freelance or side income", function (S) { return copy(S, { fee: 0 }); }],
    ["vda", "Crypto and other virtual digital assets", function (S) { return copy(S, { vda: 0 }); }]
  ];
  var has = function (S, k) {
    return { interest: S.sav + S.fd, dividend: S.div, rent: S.rent + S.rentInt, eq: S.eqSt + S.eqLt + S.hold, othg: S.otherSt + S.otherLt + S.otherLtIdx,
      loss: S.stLoss + S.ltLoss, perq: S.perq, esop: S.esop, fee: S.fee, vda: S.vda }[k] > 0;
  };

  function adviceDates(y) { return [[y + "-06-15", 0.15], [y + "-09-15", 0.45], [y + "-12-15", 0.75], [(y + 1) + "-03-15", 1]]; }

  function income(input, year) {
    START = year || (input && input.year) || (TB.year ? TB.year() : TB.tax.YEAR);
    var y0 = parseInt(START, 10), FYEND = (y0 + 1) + "-03-31", o = norm(input, START);
    var S0 = mkState(o);
    var any = ["interest", "dividend", "rent", "eq", "othg", "loss", "perq", "esop", "fee", "vda"].some(function (k) { return has(S0, k); });
    if (!o.salaryGiven && !any) return { empty: true };
    var today = o.asof, taxes = {};
    var base = taxOf(o, S0, o.regime), rg = base.rg;
    var salOnly = GROUPS.reduce(function (S, g) { return g[0] === "perq" ? S : g[2](S, o); }, S0);

    // 1. Tax with and without each kind of income, in the regime the full figures pick.
    var rows = [];
    GROUPS.forEach(function (g) {
      if (!has(S0, g[0])) return;
      var w = taxOf(o, g[2](S0, o), rg);
      rows.push({ id: g[0], label: g[1], with: base.total, without: w.total, extra: base.total - w.total });
    });
    rows.sort(function (a, b) { return Math.abs(b.extra) - Math.abs(a.extra); });

    // 2. Actions, one after another on the same figures, so this-year rupees add up. Later-year rupees are kept apart.
    var S = S0, cur = base, acts = [], notes = [], later = 0;
    var add = function (id, title, rupees, by, docs, how, when) { acts.push({ id: "income-" + id, title: title, rupees: R(rupees), by: by || "", docs: docs, how: how, when: when || "year" }); };

    // 80TTA or 80TTB on savings and deposit interest: old regime only.
    if (S.sav + S.fd > 0) {
      var s1 = copy(S, { tta: true }), t1 = taxOf(o, s1, o.regime), gain = cur.total - t1.total;
      if (gain > 0) {
        var senior = o.age >= 60;
        add("80tta", senior ? "Claim up to ₹50,000 of deposit interest under 80TTB" : "Claim up to ₹10,000 of savings-account interest under 80TTA", gain, "",
          ["Bank interest certificates or the AIS", "Savings-account and deposit statements"],
          (senior ? "From age 60, up to ₹50,000 of interest on savings, FDs and RDs with banks, co-operative banks and the post office comes off income. " : "Up to ₹10,000 of savings-account interest (not FD or RD interest) comes off income. ") +
          "Old regime only, claimed in the return. Using it takes your tax in the " + (t1.rg === "old" ? "old" : "new") + " regime to " + M(t1.total) + ".");
        S = s1; cur = t1;
      } else if (cur.rg === "new" && S.sav + S.fd > 0)
        notes.push("80TTA and 80TTB apply only in the old regime, and the old regime does not lower your tax here even with them, so no claim is listed.");
    }

    // 44ADA presumptive profit instead of actual profit.
    var presOk = o.oiFeeProf === "yes" && o.oiFee > 0 && o.oiFee <= PRES_LIM, pres = R(o.oiFee * 0.5), actual = S.fee, feeRoute = "actual";
    if (presOk) {
      var s2 = copy(S, { fee: pres }), t2 = taxOf(o, s2, o.regime), d2 = cur.total - t2.total;
      if (d2 > 0) {
        add("44ada", "Report freelance profit under the 50% presumptive scheme (44ADA)", d2, "",
          ["Receipts register or bank statements showing fees", "Form 26AS or AIS for TDS on fees", "Proof your work is a listed profession"],
          "Profit is taken as 50% of receipts (" + M(pres) + ") instead of your actual " + M(actual) + ", with no books needed if you stay at or above it. " +
          "Only certain professions qualify, and the receipts limit is ₹50 lakh here (₹75 lakh only if 5% or less is in cash: not assumed). It cuts your tax from " + M(cur.total) + " to " + M(t2.total) + ".");
        S = s2; cur = t2; feeRoute = "pres";
      } else if (d2 < 0)
        notes.push("The 50% scheme would add " + M(-d2) + " to your tax against your actual profit, so it is not recommended; if you report less than 50% you need books, and an audit above the basic exemption.");
    } else if (o.oiFee > 0 && o.oiFeeProf === "yes" && o.oiFee > PRES_LIM) notes.push("Receipts above ₹50 lakh: the 50% scheme (44ADA) is not assumed to apply.");
    else if (o.oiFee > 0) notes.push("The 50% scheme (44ADA) covers only certain professions; other freelance work is taxed on actual profit with books.");

    // Book a loss before the year ends against gains made so far. A short-term loss sets off any gain, a long-term loss only long-term gains.
    if (o.oiLossBook > 0 && (buckets(S).stEq + buckets(S).stOth + buckets(S).ltEq + buckets(S).ltOth + buckets(S).ltIdx) > 0) {
      var lt = o.oiLossKind === "lt", sB = lt ? copy(S, { ltLoss: S.ltLoss + o.oiLossBook }) : copy(S, { stLoss: S.stLoss + o.oiLossBook });
      var tB = taxOf(o, sB, o.regime), g = cur.total - tB.total;
      if (g > 0) {
        add("book-loss", "Sell loss-making holdings before 31 March to set the loss off against your gains", g, FYEND,
          ["Contract notes and the broker’s capital gains statement", "Purchase dates for each lot"],
          "Selling holdings that are down by " + M(o.oiLossBook) + " now sets that " + (lt ? "long-term loss off against long-term gains only" : "short-term loss off against any gain") + " this year, cutting tax by " + M(g) + ". " +
          "Check how long you held them: the holding period decides which kind of loss it is. You can buy back, but the shares you hold afterwards start a new cost and date.");
        S = sB; cur = tB;
      }
    }

    // Move long-term gains above the yearly exemption into next year, which has a fresh ₹1.25 lakh.
    var bk1 = cur.b, excess = Math.max(0, bk1.ltEq - EX);
    if (excess > 0) {
      var mv = Math.min(excess, EX), s3 = copy(S, { defer: S.defer + mv }), t3 = taxOf(o, s3, o.regime), d3 = cur.total - t3.total;
      if (d3 > 0) {
        add("defer-ltcg", "Move " + M(mv) + " of long-term share gains into next tax year", d3, FYEND,
          ["Broker’s capital gains statement", "Contract notes showing each sale date"],
          "Your long-term gains on listed shares and equity funds are " + M(bk1.ltEq) + ", " + M(excess) + " over the " + EXL + " tax-free limit. Selling " + M(mv) + " of it after 31 March uses next year’s fresh " + EXL + " instead, " +
          "so the saving is " + M(d3) + " if next year’s exemption is unused. A fall in price while you wait is a risk.");
        S = s3; cur = t3; taxes.deferred = mv;
      }
    }

    // A holding sold within 12 months: wait for the long-term date.
    if (S.hold && S.holdLong === false) {
      var s4 = copy(S, { holdLong: true }), t4 = taxOf(o, s4, o.regime), d4 = cur.total - t4.total;
      if (d4 > 0) {
        add("hold-long", "Hold the share or fund until " + words(S.holdFrom) + ", when the gain turns long-term", d4, S.holdFrom,
          ["Purchase contract note or statement showing the buy date", "Sale date plan"],
          "Bought " + words(o.oiHoldBuy) + " and planned to sell " + words(o.oiHoldSell) + ": under a year, so the " + M(S.hold) + " gain is short-term at " + STP + ". Sold on or after " + words(S.holdFrom) +
          " it is long-term at " + LTP + ", with the first " + EXL + " a year tax-free. The saving is " + M(d4) + ". The price can move while you wait.");
        S = s4; cur = t4;
        if (S.holdFrom > FYEND) notes.push("The long-term date, " + words(S.holdFrom) + ", falls after 31 March, so waiting moves the sale into the next tax year.");
      }
    }
    var thisYear = acts.reduce(function (t, a) { return t + a.rupees; }, 0);
    var plan = taxOf(o, S, o.regime), bkP = plan.b;

    // Harvest: sell and re-buy up to the unused exemption so the cost resets. The saving comes when you sell later.
    var used = Math.min(bkP.ltEq, EX), room = Math.max(0, EX - bkP.ltEq), unreal = Math.min(room, o.oiEqUnreal);
    var hv = R(unreal * SP.ltcg112a * CESS);
    if (room > 0 && (o.oiEqUnreal > 0 || o.oiEqSt + o.oiEqLt + o.oiHoldGain > 0)) {
      add("harvest-ltcg", "Book long-term gains up to " + M(room) + " before 31 March (tax-free) and buy back", hv, FYEND,
        ["Broker’s capital gains statement", "Contract notes for the sale and the re-purchase"],
        (o.oiEqUnreal > 0 ? "You have " + M(o.oiEqUnreal) + " of long-term gain not yet booked. " : "Enter the long-term gain still sitting in your holdings to see the figure. ") +
        "Selling up to " + M(room) + " (the part of the " + EXL + " limit your sales have not used) costs no tax, and buying back resets your cost, so that much is never taxed later. " +
        "The saving, " + M(hv) + (o.oiEqUnreal > 0 ? "" : " per ₹" + room.toLocaleString("en-IN") + " booked, at most") + ", comes when you later sell at today’s " + LTP + " plus cess, before any surcharge. Brokerage and STT apply, and the buy-back price can differ from your sale price.", "later");
      later += hv;
    }

    // TDS on interest: Form 121 (the old 15G and 15H) only when the year's tax is nil.
    if (o.oiFd + o.oiSav > 0) {
      var nil = plan.total === 0, senior2 = o.age >= 60;
      // Section 393(6), Note: under 60 the interest and dividends covered must also stay within the basic exemption limit.
      var base121 = TB.tax.slabsFor(o.regime === "old" ? "old" : "new", o.age, true)[0].to, over121 = !senior2 && o.oiFd + o.oiDiv > base121;
      if (nil && over121 && o.oiFdTds > 0) notes.push("<span lang=\"en-IN\">Your tax is nil, but under 60 you can’t give Form 121 when your interest and dividends are over your basic exemption limit of " + M(base121) + ". The TDS of " + M(o.oiFdTds) + " comes back through your return.</span>");
      else
      if (nil && o.oiFdTds > 0) add("form121", "Give the bank Form 121 (the old " + (senior2 ? "15H" : "15G") + ") so it stops deducting TDS on interest", 0, "",
        ["Form 121 declaration to each bank, before the interest is credited", "Your PAN"],
        "Your total tax for the year works out at " + M(0) + ", so you may give the bank this declaration and keep " + M(o.oiFdTds) + " of TDS in hand instead of waiting for a refund. It is not a saving of tax, only of cash flow, and it is allowed only when your tax for the year will really be nil.");
      else if (o.oiFdTds > 0) notes.push("Form 121 (the old 15G and 15H) is for people whose tax for the year will be nil. Your tax comes to " + M(plan.total) + ", so TDS of " + M(o.oiFdTds) + " is simply a credit against it in your return.");
    }

    // Losses: say what is carried forward.
    var carry = plan.set;
    if (carry.carryST + carry.carryLT > 0) {
      add("carry-loss", "File your return on time so " + M(carry.carryST + carry.carryLT) + " of unused capital loss carries forward", 0, "",
        ["Broker’s capital gains statement", "Return filed by the due date"],
        "Losses left after set-off (" + M(carry.carryST) + " short-term, " + M(carry.carryLT) + " long-term) carry forward for eight years only if you report them in a return filed on time. A long-term loss sets off only long-term gains.");
    }
    if (o.oiVdaLoss > 0) notes.push("A loss on crypto (" + M(o.oiVdaLoss) + ") cannot be set off against any other income or gain, and cannot be carried forward, so it saves no tax.");
    if (o.oiHoldGain > 0 && !S.hold) notes.push("Enter both the buy date and the planned sale date to test the holding.");
    if (o.oiEsopPerq > 0) notes.push(o.oiEsopIn ? "You said your ESOP or RSU value is already in the pay above (Form 16 salary), so it is counted once, as salary." : "Your ESOP or RSU value is added to your salary here. If your Form 16 already shows it, tick that box so it is not counted twice.");
    if (o.rent > 0 || S.rent > 0) {
      acts.push({ id: "income-rent-papers", title: "Keep the rent agreement, receipts and municipal tax receipts for the let-out home", rupees: 0, by: "",
        docs: ["Rent agreement and receipts", "Municipal tax receipts", "Home-loan interest certificate", "Tenant’s TDS certificate, if any"],
        how: "The 30% repairs deduction is automatic (nothing to prove); municipal tax and loan interest need the papers if the department asks.", when: "year" });
    }

    // Advance tax on what the employer does not deduct tax on.
    var planOnly = taxOf(o, salOnly, o.regime), tds = o.oiFdTds + o.oiDivTds + o.oiFeeTds + o.oiVdaTds;
    var extra = Math.max(0, plan.total - planOnly.total), net = Math.max(0, extra - tds);
    var feeFree = feeRoute === "pres" ? Math.max(0, plan.total - taxOf(o, copy(S, { fee: 0 }), o.regime).total - o.oiFeeTds) : 0;
    var adv = { extra: extra, tds: tds, net: net, needed: false, reason: "", rows: [] };
    if (net < ADV) adv.reason = "Tax on this income after TDS is " + M(net) + ", under " + M(ADV) + ", so advance tax is not due. Pay any balance when you file.";
    else if (o.age >= 60 && !(S.fee > 0)) adv.reason = "Residents aged 60 or more with no business or professional income do not pay advance tax. Pay any balance, with interest if any, when you file.";
    else {
      adv.needed = true;
      var rest = Math.max(0, net - feeFree), prev = 0, ds = adviceDates(y0);
      ds.forEach(function (p, i) {
        var cum = R(rest * p[1]) + (i === 3 ? R(feeFree) : 0), pay = cum - prev;
        adv.rows.push({ iso: p[0], pct: p[1], cum: cum, pay: pay, past: p[0] < today }); prev = cum;
      });
      adv.presumptiveShare = R(feeFree);
    }

    // Which return form.
    var bP = buckets(S), why = [], stAny = bP.stEq + bP.stOth > 0 || S.stLoss > 0;
    var ltBig = Math.max(0, bP.ltEq - S.defer) > EX || bP.ltOth > 0 || bP.ltIdx > 0;
    if (stAny) why.push("short-term capital gains or losses");
    if (ltBig) why.push("long-term gains above " + EXL + " on listed shares, or long-term gains on other assets");
    if (S.vda > 0 || o.oiVdaLoss > 0) why.push("crypto (Schedule VDA)");
    if (S.ltLoss > 0 || carry.carryST + carry.carryLT > 0) why.push("capital losses to set off or carry forward");
    if (S.esop && /o$/.test(S.esopKind)) why.push("shares that may be foreign or unlisted (Schedule FA may apply)");
    if (plan.res.ti > 5e6) why.push("total income above ₹50 lakh");
    var biz = S.fee > 0 || o.oiFee > 0;
    var heavy = why.length > 0;
    var form = biz ? (feeRoute === "pres" && !heavy ? "ITR-4" : "ITR-3") : (heavy ? "ITR-2" : "ITR-1");
    var formNote = biz ? (heavy ? "Freelance income with capital gains or other items that ITR-4 does not take means ITR-3." :
      "Freelance income reported under the 50% scheme can go in ITR-4 if nothing else rules it out; on actual profit with books it goes in ITR-3.") :
      (heavy ? "These items rule out ITR-1." : "Salary, interest, dividends, rent from up to two homes and long-term share gains up to " + EXL + " fit ITR-1.");
    var formNow = biz ? (o.oiFeeProf === "yes" && presOk && !heavy ? "ITR-4 (50% scheme) or ITR-3 (actual profit)" : "ITR-3") : form;

    acts.sort(function (a, b2) { return b2.rupees - a.rupees; });
    var saving = acts.reduce(function (t, a) { return t + a.rupees; }, 0);
    var headline = saving > 0 ? "Moves on your other income are worth about ₹" + saving.toLocaleString("en-IN") + (later ? ", of which ₹" + later.toLocaleString("en-IN") + " comes in later years." : " this year.") :
      "Under the figures entered, no move cuts the tax on your other income this year.";
    return { v: 1, at: today, year: START, regime: plan.rg, saving: saving, headline: headline, actions: acts.map(function (a) { return { id: a.id, title: a.title, rupees: a.rupees, by: a.by, docs: a.docs, how: a.how }; }),
      empty: false, inputs: o, base: base, plan: plan, rows: rows, adv: adv, form: form, formNow: formNow, formWhy: why, formNote: formNote, notes: notes, later: later,
      thisYear: thisYear, acts: acts, rg: rg, state: S, base0: S0, carry: carry, ex: { used: used, room: room }, feeRoute: feeRoute, feePres: pres, feeActual: actual,
      FYEND: FYEND, extra: taxes };
  }

  pro.income = income;
  pro.incomeNorm = norm;
})();
