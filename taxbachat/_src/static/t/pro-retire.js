/* Retirement and long-term tax plan: the engine. TB.pro.retire(input, year) projects EPF/VPF, NPS and PPF to retirement year by year, applies the
   tax rules on the way (EPF interest on own contributions above the yearly limit, the ₹7.5 lakh employer cap) and at exit (NPS, gratuity,
   leave encashment, commuted pension, EPF withdrawal), compares the regimes over the career, and ranks what to do now.
   Every tax figure comes from TB.tax.compute. Pure: no page, no storage. pro-retire-page.js reads the form and draws the result.
   The return rates are assumptions typed by the user (defaults are labelled assumed). Later years assume today's law. */
(function () {
  var TB = window.TB, pro = (TB.pro = TB.pro || {}), L = TB.tax.L, R = Math.round;
  var START = TB.tax.YEAR, FYEND = (parseInt(START, 10) + 1) + "-03-31";
  var LIM_EPF = 250000, LIM_EPF_NOER = 500000, GRAT_CAP = 2000000, LEAVE_CAP = 2500000, PPF_MAX = 150000, ER_CAP = 750000, MID = 5.5 / 12;
  // The default PPF assumption: the government rate for config.RATE_QTR, from the page's data (tools/schemes_save.py RATES, the
  // table the scheme pages use). Still an assumption: the user can type another.
  var PPF_RATE = (((TB.T && TB.T.data && TB.T.data()) || {}).ppf);
  var n = function (x) { x = +x; return isFinite(x) && x > 0 ? x : 0; };
  var has = function (x) { return x !== "" && x != null && isFinite(+x) && String(x).trim() !== ""; };
  var yl = function (i) { var a = parseInt(START, 10) + i; return a + "-" + String(a + 1).slice(2); };

  function norm(v) {
    v = v || {};
    var o = {};
    ["ctc", "basic", "hra", "enps", "epfEr", "gratuity", "bonus", "epf", "rent", "age", "d80self", "d80par", "homeInt", "homePrin", "c80", "nps1b",
      "retEpfBal", "retNpsBal", "retPpfBal", "retPpf", "retSuper", "retService", "retLeaveDays", "retGrat", "retCommuteLump", "retPension"].forEach(function (k) { o[k] = n(v[k]); });
    o.retAge = has(v.retAge) && +v.retAge > 0 ? Math.round(+v.retAge) : 60;
    o.payRise = Math.min(50, n(v.payRise));
    o.rEpf = has(v.retRateEpf) ? Math.min(30, n(v.retRateEpf)) : 8.25;
    o.rNps = has(v.retRateNps) ? Math.min(30, n(v.retRateNps)) : 10;
    o.rPpf = has(v.retRatePpf) ? Math.min(30, n(v.retRatePpf)) : PPF_RATE;
    o.rAnn = has(v.retRateAnn) ? Math.min(20, n(v.retRateAnn)) : 6;
    o.infl = has(v.retInfl) ? Math.min(20, n(v.retInfl)) : 6;
    o.commutePct = Math.min(100, n(v.retCommutePct));
    o.gov = v.retGov === "govt" || v.retGov === true;
    var minAnn = o.gov ? 40 : 20;
    o.annPct = has(v.retAnnuity) ? Math.min(100, Math.max(minAnn, n(v.retAnnuity))) : 40;
    o.metro = v.city !== "other"; o.parSenior = !!v.parSenior;
    o.regime = v.regime === "old" || v.regime === "new" ? v.regime : "best";
    o.pfGiven = { basic: has(v.basic), hra: has(v.hra), epfEr: has(v.epfEr), epf: has(v.epf) };
    if (o.ctc && TB.pro.fill) { var f = TB.pro.fill(v, v.year || START); o.basic = f.basic; o.hra = f.hra; o.epfEr = f.epfEr; o.epf = f.epf; }
    o.alv = { lta: n(v.lta), food: n(v.food), phone: n(v.phone) };   // LTA, meal card and phone inside CTC (see taxAt)
    return o;
  }

  // One year's tax in both regimes. g = pay growth factor; adj adds a move: enps, nps1b, c80 (extra), other (extra taxable income).
  function taxAt(o, g, adj, force) {
    adj = adj || {};
    var basic = o.basic * g, hra = o.hra * g, enps = o.enps * g + (adj.enps || 0), epfEr = o.epfEr * g, epf = o.epf * g;
    // the meal card and phone come off salary in both regimes, LTA in the old regime only: TB.pro.allow, the reading every pro
    // page shares (pro-common.js)
    var al = TB.pro.allow ? TB.pro.allow({ lta: o.alv.lta * g, food: o.alv.food * g, phone: o.alv.phone * g }) : { lta: 0, both: 0 };
    var salary = Math.max(0, o.ctc * g - epfEr - o.gratuity * g - al.both), other = adj.other || 0;
    var enpsNew = Math.min(enps, L.enpsNew * basic), enpsOld = Math.min(enps, L.enpsOld * basic);
    var nw = TB.tax.compute({ regime: "new", year: START, age: o.age, salary: Math.max(0, salary - enpsNew), other: other });
    var hraEx = o.rent > 0 && hra > 0 ? Math.max(0, Math.min(hra, o.rent - 0.1 * basic, (o.metro ? 0.5 : 0.4) * basic)) : 0;
    // Your own NPS: TB.tax.npsOwn, the rule every page shares. Over ₹50,000 it counts under 80CCD(1), up to 10% of basic,
    // inside the 80C limit.
    var sp = TB.tax.npsOwn(o.nps1b + (adj.nps1b || 0), L.enpsOld * basic, epf + Math.min(PPF_MAX, o.retPpf) + o.c80 + o.homePrin + (adj.c80 || 0));
    var c80 = sp.c80;
    var d80 = Math.min(o.d80self, o.age >= 60 ? L.d80Senior : L.d80) + Math.min(o.d80par, o.parSenior ? L.d80Senior : L.d80);
    var nps = sp.b1, intr = Math.min(o.homeInt, L.home24b);
    var ded = c80 + d80 + nps;
    var od = TB.tax.compute({ regime: "old", year: START, age: o.age, salary: Math.max(0, salary - enpsOld - hraEx - al.lta), hp: intr > 0 ? -intr : 0, other: other, dedOld: ded });
    var best = od.total < nw.total ? "old" : "new", used = force === "old" || force === "new" ? force : best;
    return { nw: nw.total, od: od.total, total: used === "old" ? od.total : nw.total, reg: used, cheaper: best, claims: ded + hraEx + intr, salary: salary,
      enpsRoomNew: Math.max(0, R(L.enpsNew * basic - enps)), enpsRoomOld: Math.max(0, R(L.enpsOld * basic - enps)), c80Used: c80, nwr: nw, odr: od };
  }

  // After-tax value factor of an NPS rupee at exit, and the tax rate on the pension, in a year whose only income is the pension.
  // sal: an employer's pension (and lump sums taxed as salary), with the standard deduction; other: an annuity bought from an
  // insurer (the NPS annuity), which is income from other sources, as on senior-citizen-tax-calculator.
  function pensionTax(sal, age, other) {
    var a = TB.tax.compute({ regime: "new", year: START, age: age, salary: sal, other: other || 0 }).total, b = TB.tax.compute({ regime: "old", year: START, age: age, salary: sal, other: other || 0 }).total;
    return { nw: a, od: b, best: Math.min(a, b), reg: b < a ? "old" : "new" };
  }

  function retire(v, year) {
    var o = norm(v), today = new Date().toISOString().slice(0, 10);
    if (!(o.age > 0) || !(o.retAge > o.age) || o.retAge > 80) return { empty: true, needAge: true };
    var N = o.retAge - o.age, g1 = 1 + o.payRise / 100, hasPay = o.ctc > 0;
    var epfLimit = o.epfEr > 0 ? LIM_EPF : LIM_EPF_NOER, rows = [], flags = {};
    var eB = o.retEpfBal, nB = o.retNpsBal, pB = o.retPpfBal, ta = 0, taxableAll = 0, firstOver = null, firstErCap = null, svc0 = o.retService;
    var cumNew = 0, cumOld = 0, cumBest = 0, firstReg = null, flip = null, intTax = 0, erTax = 0;
    for (var t = 0; t < N; t++) {
      var g = Math.pow(g1, t), epfOwn = o.epf * g, epfEr = o.epfEr * g, enps = o.enps * g, sup = o.retSuper * g, nOwn = o.nps1b, ppf = Math.min(PPF_MAX, o.retPpf);
      var rE = o.rEpf / 100, rN = o.rNps / 100, rP = o.rPpf / 100;
      var eOpen = eB, nOpen = nB, pOpen = pB;
      // EPF by the EPF rule (interest on the monthly balance, credited at the year's end); NPS, a market-linked fund, with a
      // twelfth put in at each month's end and grown month by month: the rules epf-calculator and nps-calculator use (grow-lib.js).
      eB = TB.grow.epfYear(eOpen, (epfOwn + epfEr) / 12, rE).close;
      nB = TB.grow.npsYear(nOpen, enps + nOwn, rN);
      pB = (pOpen + ppf) * (1 + rP);
      // Own EPF and VPF above the yearly limit go to a separate account whose interest is taxed every year.
      var excess = Math.max(0, epfOwn - epfLimit), tInt = ta * rE + excess * rE * MID;
      ta = ta * (1 + rE) + excess * (1 + rE * MID);
      if (excess > 0 && firstOver == null) firstOver = t;
      var er = epfEr + enps + sup, erEx = Math.max(0, er - ER_CAP);
      if (erEx > 0 && firstErCap == null) firstErCap = t;
      var row = { year: yl(t), age: o.age + t, pay: R(o.ctc * g), epfContrib: R(epfOwn + epfEr), epfClose: R(eB), npsContrib: R(enps + nOwn), npsClose: R(nB), ppfDep: R(ppf), ppfClose: R(pB),
        taxableInt: R(tInt), erTotal: R(er), erExcess: R(erEx), ownEpf: R(epfOwn), tax: null };
      if (hasPay) {
        var tx = taxAt(o, g, { other: tInt + erEx }, o.regime), tx0 = (tInt + erEx) > 0 ? taxAt(o, g, {}, o.regime) : tx;
        var ex = tx.total - tx0.total;
        if (tInt + erEx > 0) { intTax += ex; if (erEx > 0) erTax += Math.max(0, tx.total - taxAt(o, g, { other: tInt }, o.regime).total); }
        row.taxNew = tx.nw; row.taxOld = tx.od; row.best = tx.cheaper; row.claims = R(tx.claims); row.tax = tx.total; row.extraTax = R(Math.max(0, ex));
        if (firstReg == null) firstReg = tx.cheaper;
        if (flip == null && tx.cheaper !== firstReg) flip = { year: yl(t), age: o.age + t };
        cumNew += tx.nw; cumOld += tx.od; cumBest += Math.min(tx.nw, tx.od);
      }
      taxableAll += tInt;
      rows.push(row);
    }
    var last = Math.pow(g1, N), basicM = o.basic * last / 12;
    var epfEnd = eB, npsEnd = nB, ppfEnd = pB;

    // ---- Exit rules
    // Completed years for the 5-year test, leave and EPF; for the gratuity formula the law (covered employer, as this plan
    // assumes) counts a part year over six months as a full year: TB.leave.yearsCounted, as on gratuity-calculator.
    var svcYears = Math.floor(Math.round((svc0 + N) * 1e6) / 1e6), gratYears = TB.leave.yearsCounted(svc0 + N, true), x = {};
    var form = 15 / 26 * basicM * gratYears;
    var gratGot = has(v.retGrat) ? n(v.retGrat) : (svcYears >= 5 ? form : 0);
    x.grat = { service: gratYears, completed: svcYears, formula: R(form), received: R(gratGot), exempt: R(o.gov ? gratGot : Math.min(GRAT_CAP, form, gratGot)), eligible: svcYears >= 5 };
    x.grat.taxable = Math.max(0, x.grat.received - x.grat.exempt);
    var leaveCash = o.retLeaveDays / 30 * basicM, leaveCap30 = svcYears * basicM;
    x.leave = { days: o.retLeaveDays, cash: R(leaveCash), tenMonths: R(10 * basicM), entitle: R(leaveCap30), exempt: R(o.gov ? leaveCash : Math.min(leaveCash, LEAVE_CAP, 10 * basicM, leaveCap30)) };
    x.leave.taxable = Math.max(0, x.leave.cash - x.leave.exempt);
    // Share commuted left blank: 100% is assumed, as on family-pension-tax-calculator. It gives the smallest tax-free part, so
    // the plan never overstates the exemption; the report says so and asks for the share.
    var pctAssumed = o.retCommuteLump > 0 && !(o.commutePct > 0), pctUsed = pctAssumed ? 100 : o.commutePct;
    var cl = o.retCommuteLump, cp = pctUsed / 100, frac = x.grat.received > 0 ? 1 / 3 : 1 / 2;
    x.commute = { lump: cl, pct: pctUsed, pctAssumed: pctAssumed, exempt: !cl ? 0 : o.gov ? cl : (cp > 0 ? (cp <= frac ? cl : R(cl * frac / cp)) : 0), frac: frac === 1 / 3 ? "a third" : "half" };
    x.commute.taxable = Math.max(0, cl - x.commute.exempt);
    // NPS: 60% of the corpus is tax-free; the annuity share buys a pension taxed as income; cash above 60% is taxed at slab rates (this site's reading).
    var cash = npsEnd * (1 - o.annPct / 100), free = Math.min(cash, 0.6 * npsEnd), cashTax = Math.max(0, cash - free), ann = npsEnd * o.annPct / 100, pen = ann * o.rAnn / 100;
    x.nps = { corpus: R(npsEnd), annPct: o.annPct, cash: R(cash), free: R(free), taxableCash: R(cashTax), annuity: R(ann), pension: R(pen), minAnn: o.gov ? 40 : 20 };
    var penOther = o.retPension * 12;
    var base = pensionTax(penOther, Math.max(60, o.retAge), pen), withLump = pensionTax(penOther + cashTax + x.grat.taxable + x.leave.taxable + x.commute.taxable, Math.max(60, o.retAge), pen);
    x.tax = { pension: base.best, reg: base.reg, lumpExtra: Math.max(0, withLump.best - base.best), pensionIncome: R(pen + penOther) };
    var yrsSvc = svcYears;
    x.epf = { balance: R(epfEnd), taxFreeNow: yrsSvc >= 5, taxableAcct: R(ta), service: yrsSvc };

    // ---- Regime choice over the career
    var reg = null;
    if (hasPay) {
      var r0 = rows[0] || {}, w = rows.map(function (r) { return { year: r.year, age: r.age, pay: r.pay, taxNew: r.taxNew, taxOld: r.taxOld, best: r.best, claims: r.claims, gap: r.taxNew - r.taxOld }; });
      reg = { rows: w, first: firstReg, flip: flip, cumNew: R(cumNew), cumOld: R(cumOld), cumBest: R(cumBest), stayOldCost: R(cumOld - cumBest), stayNewCost: R(cumNew - cumBest) };
    }

    // ---- Next rupee: ₹1 lakh into each route, today
    var cmp = null, int0c = Math.max(0, o.epf - epfLimit) * (o.rEpf / 100) * MID, erEx0c = Math.max(0, o.epfEr + o.enps + o.retSuper - ER_CAP);
    if (hasPay) {
      var b0 = taxAt(o, 1, { other: int0c + erEx0c }, o.regime), unit = 100000, yrs = N, grow = function (r, tax, amt) { return amt * Math.pow(1 + r / 100, yrs); };
      var roomVpf = Math.max(0, epfLimit - o.epf), roomPpf = Math.max(0, PPF_MAX - Math.min(PPF_MAX, o.retPpf));
      var room80c = Math.max(0, L.c80 - b0.c80Used), roomN = Math.max(0, L.nps1b - o.nps1b), roomE = Math.max(0, Math.min(b0.reg === "old" ? b0.enpsRoomOld : b0.enpsRoomNew, ER_CAP - (o.epfEr + o.enps + o.retSuper)));
      var cut = function (adj, amt) {
        var a = { other: int0c + erEx0c }; Object.keys(adj).forEach(function (k) { a[k] = adj[k] * amt; });
        var t = taxAt(o, 1, a, o.regime).total; return Math.max(0, b0.total - t);
      };
      var mpen = (pensionTax(penOther, Math.max(60, o.retAge), pen + 100000).best - base.best) / 100000;
      var vAmt = Math.min(unit, roomVpf), vEx = unit - vAmt, rE2 = o.rEpf / 100;
      // VPF above the limit: its interest is taxed each year at today's marginal rate.
      var mRate = TB.tax.marginal({ regime: b0.reg, year: START, age: o.age, salary: b0.salary }, 10000);
      var vFv = grow(o.rEpf, 0, vAmt) + grow(o.rEpf * (1 - mRate), 0, vEx);
      cmp = [
        { id: "vpf", name: "Extra VPF", limit: "Own EPF + VPF within " + epfLimit.toLocaleString("en-IN"), room: R(roomVpf), cut: R(cut({ c80: 1 }, Math.min(unit, room80c))), rate: o.rEpf,
          fv: R(vFv), after: R(vFv), lock: "Until you leave the job; withdrawals rules apply", note: vEx > 0 ? "Interest on the part above the limit is taxed every year at your rate, so it grows at about " + (o.rEpf * (1 - mRate)).toFixed(1) + "% after tax." : "Interest is tax-free while own EPF and VPF stay within the limit." },
        { id: "ppf", name: "PPF", limit: "₹1.5 lakh a year", room: R(roomPpf), cut: R(cut({ c80: 1 }, Math.min(unit, room80c, roomPpf))), rate: o.rPpf,
          fv: R(grow(o.rPpf, 0, unit)), after: R(grow(o.rPpf, 0, unit)), lock: "15-year account, partial withdrawals only after 5 years", note: "Interest and maturity are tax-free." },
        { id: "nps1b", name: "Your own NPS, 80CCD(1B)", limit: "₹50,000 a year, old regime", room: R(roomN), cut: R(cut({ nps1b: 1 }, Math.min(unit, roomN))), rate: o.rNps,
          fv: R(grow(o.rNps, 0, unit)), after: R(grow(o.rNps, 0, unit) * (1 - 0.4 * mpen)), lock: "Till retirement age; the annuity part is paid as a taxed pension", note: "60% of the corpus is tax-free at exit; the annuity share is taxed as income." },
        { id: "enps", name: "Employer NPS, through step 1", limit: (b0.reg === "old" ? "10%" : "14%") + " of basic, within the ₹7.5 lakh employer cap", room: R(roomE), cut: R(cut({ enps: 1 }, Math.min(unit, roomE))), rate: o.rNps,
          fv: R(grow(o.rNps, 0, unit)), after: R(grow(o.rNps, 0, unit) * (1 - 0.4 * mpen)), lock: "Till retirement age", note: "Cuts tax in both regimes; your employer must offer it." }
      ];
      cmp.forEach(function (c) { c.cutPct = unit ? R(100 * c.cut / Math.min(unit, Math.max(c.room, 0) || 1)) : 0; c.perUnit = c.room > 0 ? R(c.cut * unit / Math.min(unit, c.room)) : 0; });
      cmp.mpen = mpen;
    }

    // ---- Actions now, each worked one after the other so the rupees add up to the plan's saving
    var excess0 = Math.max(0, o.epf - epfLimit), int0 = excess0 * (o.rEpf / 100) * MID;
    var er0 = o.epfEr + o.enps + o.retSuper, erEx0 = Math.max(0, er0 - ER_CAP);
    var adj = { other: int0 + erEx0 }, acts = [], b = hasPay ? taxAt(o, 1, adj, o.regime) : null, cur = b ? b.total : 0, skipped = [];
    var pushAct = function (id, title, adjMore, how, docs, by, risk, extra) {
      var a2 = Object.assign({}, adj); Object.keys(adjMore).forEach(function (k) { a2[k] = (a2[k] || 0) + adjMore[k]; });
      var t = taxAt(o, 1, a2, o.regime).total, r = cur - t;
      if (r > 0.5) { acts.push(Object.assign({ id: id, title: title, rupees: R(r), by: by, docs: docs, how: how, risk: risk }, extra || {})); adj = a2; cur = t; }
      else skipped.push({ id: id, title: title, why: "it does not lower your tax under the figures entered" });
    };
    if (hasPay) {
      var rE0 = Math.max(0, Math.min(b.reg === "old" ? b.enpsRoomOld : b.enpsRoomNew, ER_CAP - er0));
      if (rE0 > 0) pushAct("enps", "Ask for " + M0(rE0) + " a year more as employer NPS", { enps: rE0 },
        "Employer NPS comes off taxable pay in both regimes, up to " + (o.regime === "old" ? "10%" : "14%") + " of basic and within the ₹7.5 lakh cap on employer EPF, NPS and superannuation together. It must be set up through payroll: see step 1.",
        ["Payroll NPS option form", "PRAN statement"], FYEND, "Locked in till retirement; 60% tax-free at exit and the rest as a taxed pension. Your employer must offer it.");
      var rN0 = Math.max(0, L.nps1b - o.nps1b);
      if (rN0 > 0) pushAct("nps1b", "Put " + M0(rN0) + " into your own NPS", { nps1b: rN0 }, "80CCD(1B) lets you deduct up to ₹50,000 more in the old regime, on top of 80C.", ["NPS contribution statement"], FYEND,
        "Old regime only. Locked in till retirement; part of the corpus must buy a pension.");
      var r80 = Math.max(0, Math.min(PPF_MAX - Math.min(PPF_MAX, o.retPpf), L.c80 - b.c80Used));
      if (r80 > 0) pushAct("c80", "Put " + M0(r80) + " into PPF to use up 80C", { c80: r80 }, "Old regime only: PPF fills the rest of the ₹1.5 lakh 80C limit; interest and maturity are tax-free. Skip it when your PF and loan principal already fill 80C.", ["PPF passbook entry"], FYEND,
        "15-year lock-in; the deposit must reach the account within the year.");
      if (int0 > 0) pushAct("retire-vpf-cap", "Keep own EPF and VPF within " + M0(epfLimit) + " a year", { other: -int0 },
        "Your own EPF and VPF this year are " + M0(R(o.epf)) + ", " + M0(R(excess0)) + " over the limit. Interest on the part above the limit is taxed as income each year. Lower the VPF, or move the excess to PPF or NPS.",
        ["PF passbook", "Form 16 / payslip showing PF"], FYEND, "The saving shown is one year's tax on that year's interest; it grows each year the excess stays.");
      if (erEx0 > 0) acts.push({ id: "retire-er-cap", title: "Cut employer EPF, NPS and superannuation by " + M0(R(erEx0)), rupees: 0, by: FYEND, docs: ["Salary structure", "Form 16"],
        how: "Together they are " + M0(R(er0)) + ", above the ₹7.5 lakh cap, so the excess is taxed as salary (already counted in your tax above). Its tax is not counted as a saving here.", risk: "Ask payroll which part to trim." });
    } else if (int0 > 0) {
      acts.push({ id: "retire-vpf-cap", title: "Keep own EPF and VPF within " + M0(epfLimit) + " a year", rupees: 0, by: FYEND, docs: ["PF passbook"], how: "Add your pay to see the tax. Interest on the part above the limit is taxed.", risk: "" });
    }
    acts.sort(function (a, c) { return c.rupees - a.rupees; });
    var saving = acts.reduce(function (t, a) { return t + a.rupees; }, 0);
    // The total is the sum of the three rounded balances, so the figures on the page add up.
    var corpus = R(epfEnd) + R(npsEnd) + R(ppfEnd);
    var headline = saving > 0 ? "Retirement moves can cut about ₹" + saving.toLocaleString("en-IN") + " of tax a year now, and your projected corpus is about ₹" + corpus.toLocaleString("en-IN") + " at " + o.retAge + "."
      : "Projected corpus about ₹" + corpus.toLocaleString("en-IN") + " at " + o.retAge + ". " + (hasPay ? "No retirement move lowers this year's tax under the figures entered." : "Add your pay to see the tax moves.");

    return { v: 1, at: today, year: START, regime: b ? b.reg : (o.regime === "old" ? "old" : "new"), saving: saving, headline: headline, actions: acts, empty: false,
      inputs: o, years: N, rows: rows, epfEnd: R(epfEnd), npsEnd: R(npsEnd), ppfEnd: R(ppfEnd), total: corpus, totalToday: R((epfEnd + npsEnd + ppfEnd) / Math.pow(1 + o.infl / 100, N)),
      epfLimit: epfLimit, firstOver: firstOver == null ? null : yl(firstOver), firstErCap: firstErCap == null ? null : yl(firstErCap), taxableInt: R(taxableAll), intTax: R(intTax), erTax: R(erTax),
      exit: x, regimeCareer: reg, compare: cmp, skipped: skipped, base: b, planTax: hasPay ? R(cur) : 0, basicLast: R(basicM * 12), hasPay: hasPay };
  }
  function M0(x) { return "₹" + Math.round(x).toLocaleString("en-IN"); }

  pro.retire = retire;
  pro.retireNorm = norm;
})();
