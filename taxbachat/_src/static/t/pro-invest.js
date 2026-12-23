/* Where to put your tax savings: the engine. TB.pro.invest(input, year) spreads a yearly amount over the options that cut tax,
   cheapest tax room first, in the regime that leaves the lowest tax, and shows an illustrative value at the end of your horizon.
   Every tax figure comes from TB.tax.compute. Pure: no page, no storage. pro-invest-page.js reads the form and draws the result. */
(function () {
  var TB = window.TB, pro = (TB.pro = TB.pro || {}), L = TB.tax.L, R = Math.round;
  var START = TB.tax.YEAR, FYEND = (parseInt(START, 10) + 1) + "-03-31";
  var n = function (x) { x = +x; return isFinite(x) && x > 0 ? x : 0; };
  var given = function (x) { return x !== "" && x != null && isFinite(+x) && String(x).trim() !== ""; };
  // Assumed yearly returns, % a year. Not forecasts: PPF and Sukanya are the government rates for config.RATE_QTR, read from the page's
  // data (tools/schemes_save.py RATES, the table the scheme pages use); EPF 8.25 (the 2025-26 rate reported); the other three are
  // placeholders the user can change.
  var SR = ((TB.T && TB.T.data && TB.T.data()) || {}).rates || {};
  var RATES = { epf: 8.25, ppf: SR.ppf, ssy: SR.ssy, fd: 7, elss: 10, nps: 9 };
  // Long-term gain on equity funds above the yearly tax-free amount (112A rate from tax.js), with cess.
  var LT = TB.tax.SPECIAL.filter(function (s) { return s.key === "ltcg112a"; })[0].rate, LT_RATE = LT * (1 + L.cess);
  var LTP = Math.round(LT * 1000) / 10 + "%", EXL = "₹" + Math.round(L.ltcgExempt / 1000) / 100 + " lakh";
  var HOME = L.c80;

  function norm(v) {
    v = v || {};
    var o = {};
    ["ctc", "basic", "hra", "enps", "epfEr", "gratuity", "epf", "rent", "age", "d80self", "d80par", "homeInt", "homePrin", "c80", "nps1b",
      "invAmt", "invPpf", "invElss", "invFd", "invSsy", "invLife"].forEach(function (k) { o[k] = n(v[k]); });
    if (o.ctc && TB.pro.fill) {
      var f = TB.pro.fill(v, v.year || START);
      o.basic = f.basic; o.hra = f.hra; o.epfEr = f.epfEr; o.epf = f.epf;
    }
    o.years = given(v.invYears) ? Math.max(1, Math.min(40, Math.round(+v.invYears))) : 10;
    o.ageGiven = n(v.age) > 0; o.age = o.ageGiven ? n(v.age) : 35;
    o.daughterAge = given(v.invDaughterAge) ? n(v.invDaughterAge) : null;
    o.rate = {};
    Object.keys(RATES).forEach(function (k) { var x = v["invR" + k.charAt(0).toUpperCase() + k.slice(1)]; o.rate[k] = given(x) ? Math.min(30, Math.max(0, +x)) : RATES[k]; });
    o.rateGiven = {};
    Object.keys(RATES).forEach(function (k) { o.rateGiven[k] = given(v["invR" + k.charAt(0).toUpperCase() + k.slice(1)]); });
    o.risk = v.invRisk === "low" || v.invRisk === "high" ? v.invRisk : "mid";
    o.liq = v.invLiq === "low" || v.invLiq === "high" ? v.invLiq : "mid";
    o.metro = v.city !== "other";
    o.parSenior = !!v.parSenior; o.daughter = !!v.invDaughter; o.enpsOk = !!v.invEnpsOk; o.vpfOk = !!v.invVpfOk; o.healthOk = !!v.invHealthOk;
    o.regime = v.regime === "old" || v.regime === "new" ? v.regime : "best";
    o.c80used = Math.max(o.c80, o.invPpf + o.invElss + o.invFd + o.invSsy + o.invLife);
    o.al = TB.pro.allow ? TB.pro.allow(v) : { lta: 0, both: 0 };   // LTA, meal card and phone inside CTC: the shared reading (pro-common.js)
    return o;
  }

  // Your own NPS in the old regime: TB.tax.npsOwn, the rule every page shares. Up to L.nps1b counts under 80CCD(1B); what is
  // above it counts under 80CCD(1), up to 10% of basic (L.enpsOld), inside the 80C limit with the other 80C items.
  var npsSplit = function (o, a) {
    a = a || {};
    return TB.tax.npsOwn(o.nps1b + (a.nps || 0), L.enpsOld * o.basic, o.epf + o.c80used + o.homePrin + (a.c80 || 0));
  };
  // The compute() input for this person in one regime, with extra claims a: enps (employer NPS), c80, nps (own NPS), d80s, d80p, extra (any deduction).
  function inpOf(o, reg, a) {
    a = a || {};
    var sal = Math.max(0, o.ctc - o.epfEr - o.gratuity - o.al.both);
    if (reg === "new") {
      var en = Math.min(o.enps + (a.enps || 0), L.enpsNew * o.basic);
      return { regime: "new", year: START, age: o.age, salary: Math.max(0, sal - en) };
    }
    var eo = Math.min(o.enps + (a.enps || 0), L.enpsOld * o.basic), hraEx = 0;
    if (o.rent > 0 && o.hra > 0) hraEx = Math.max(0, Math.min(o.hra, o.rent - 0.1 * o.basic, (o.metro ? 0.5 : 0.4) * o.basic));
    var sp = npsSplit(o, a), c80 = sp.c80;
    var d80 = Math.min(o.d80self + (a.d80s || 0), o.age >= 60 ? L.d80Senior : L.d80) + Math.min(o.d80par + (a.d80p || 0), o.parSenior ? L.d80Senior : L.d80);
    var nps = sp.b1, intr = Math.min(o.homeInt, L.home24b);
    return { regime: "old", year: START, age: o.age, salary: Math.max(0, sal - eo - hraEx - o.al.lta), hp: intr > 0 ? -intr : 0, dedOld: c80 + d80 + nps + (a.extra || 0) };
  }
  var taxOf = function (o, reg, a) { return TB.tax.compute(inpOf(o, reg, a)); };
  var rooms = function (o, reg) {
    var enps = Math.max(0, (reg === "new" ? L.enpsNew : L.enpsOld) * o.basic - o.enps), sp = npsSplit(o);
    return { enps: R(enps), c80: Math.max(0, L.c80 - sp.c80), nps: Math.max(0, L.nps1b - sp.b1),
      d80s: Math.max(0, (o.age >= 60 ? L.d80Senior : L.d80) - o.d80self), d80p: Math.max(0, (o.parSenior ? L.d80Senior : L.d80) - o.d80par) };
  };

  // What c a year (paid at the start of each year) is worth at the end, before and after tax on the return. m is the marginal rate with cess.
  function value(key, c, yrs, rate, m) {
    var r = rate / 100, fv = function (x) { return x === 0 ? c * yrs : c * (Math.pow(1 + x, yrs) - 1) / x * (1 + x); };
    var raw = fv(r), post = raw, tax = 0, how;
    if (key === "fd") { post = fv(r * (1 - m)); tax = raw - post; how = "interest taxed every year at " + R(m * 1000) / 10 + "%, so it grows at " + R(rate * (1 - m) * 100) / 100 + "% a year"; }
    else if (key === "elss") { var gain = raw - c * yrs; tax = LT_RATE * Math.max(0, gain - L.ltcgExempt); post = raw - tax; how = "gain above ₹" + L.ltcgExempt.toLocaleString("en-IN") + " taxed at " + LTP + " plus cess when sold"; }
    else if (key === "nps") { tax = 0.4 * raw * m; post = raw - tax; how = "60% tax-free; the other 40% treated as taxed at " + R(m * 1000) / 10 + "% (this site's reading)"; }
    else how = "interest and maturity tax-free";
    return { fv: R(raw), post: R(post), tax: R(tax), how: how };
  }

  var META = {
    enps: { name: "Employer NPS (80CCD(2)), through your salary", lock: "Until age 60; limited early exit", liq: "Low", tax: "60% of the corpus tax-free, the rest taxed (this site's reading)", rk: "nps", vk: "nps", deduct: "both" },
    nps1b: { name: "Your own NPS, 80CCD(1B)", lock: "Until age 60; limited early exit", liq: "Low", tax: "60% of the corpus tax-free, the rest taxed (this site's reading)", rk: "nps", vk: "nps", deduct: "old" },
    ssy: { name: "Sukanya Samriddhi (daughter)", lock: "21 years from opening; part out from 18 for education", liq: "Low", tax: "Interest and maturity tax-free", rk: "ssy", vk: "ssy", deduct: "old" },
    vpf: { name: "VPF (extra PF through payroll)", lock: "Until you leave work; early withdrawal can be taxed", liq: "Low to medium", tax: "Tax-free while your yearly PF deposits stay within ₹2.5 lakh (check)", rk: "epf", vk: "epf", deduct: "old" },
    ppf: { name: "PPF", lock: "15 years; part-withdrawals from year 7", liq: "Low", tax: "Interest and maturity tax-free", rk: "ppf", vk: "ppf", deduct: "old" },
    elss: { name: "ELSS fund", lock: "3 years", liq: "Medium", tax: "Gains above " + EXL + " a year taxed at " + LTP + " when sold", rk: "elss", vk: "elss", deduct: "old" },
    fd: { name: "5-year tax-saver FD", lock: "5 years, no early exit", liq: "Low", tax: "Interest taxed at your slab rate every year", rk: "fd", vk: "fd", deduct: "old" },
    ppfx: { name: "PPF (no deduction)", lock: "15 years; part-withdrawals from year 7", liq: "Low", tax: "Interest and maturity tax-free", rk: "ppf", vk: "ppf" },
    ssyx: { name: "Sukanya Samriddhi (no deduction)", lock: "21 years from opening; part out from 18", liq: "Low", tax: "Interest and maturity tax-free", rk: "ssy", vk: "ssy" },
    eqx: { name: "Equity fund (no deduction)", lock: "None; ELSS 3 years if you use one", liq: "High", tax: "Gains above " + EXL + " a year taxed at " + LTP + " when sold", rk: "elss", vk: "elss" },
    fdx: { name: "Bank FD or short-term deposit", lock: "As you choose", liq: "High", tax: "Interest taxed at your slab rate every year", rk: "fd", vk: "fd" }
  };

  function plan(o, reg, m) {
    var rm = rooms(o, reg), left = o.amt, a = {}, rows = [], skipped = [], base = taxOf(o, reg), prev = base.total, c80left = reg === "old" ? rm.c80 : 0;
    var y60 = Math.max(0, 60 - o.age), lockNps = !(o.liq === "high" && y60 > o.years);
    var put = function (key, room, ok, why, add) {
      var x = Math.min(left, Math.max(0, room));
      if (!ok) { if (room > 0) skipped.push({ key: key, name: META[key].name, room: R(room), why: why }); return; }
      if (x <= 0) return;
      Object.keys(add(x)).forEach(function (k) { a[k] = (a[k] || 0) + add(x)[k]; });
      left -= x;
      var after = taxOf(o, reg, a).total;
      rows.push({ key: key, amount: R(x), saved: R(prev - after), before: R(prev), after: R(after) });
      prev = after;
    };
    // 1. Employer NPS: no 80C room used, works in both regimes.
    put("enps", rm.enps, o.enpsOk && lockNps, !o.enpsOk ? "needs your employer to offer NPS through salary" : "locked until 60, beyond your horizon", function (x) { return { enps: x }; });
    if (reg === "old") {
      put("nps1b", rm.nps, lockNps, "locked until 60, beyond your horizon", function (x) { return { nps: x }; });
      // 2. The ₹1.5 lakh of 80C, in the order that suits your risk, liquidity and horizon.
      var yrs = o.years, ord;
      if (o.liq === "high") ord = ["ssy", "elss", "fd", "vpf", "ppf"];
      else if (o.risk === "high") ord = ["ssy", "elss", "vpf", "ppf", "fd"];
      else if (o.risk === "low") ord = ["ssy", "vpf", "ppf", "fd", "elss"];
      else ord = ["ssy", "vpf", "ppf", "elss", "fd"];
      var ssyOk = o.daughter && (o.invSsy > 0 || o.daughterAge == null || o.daughterAge < 10);
      var okMap = { ssy: [ssyOk, o.daughter ? "your daughter is 10 or older" : "no daughter under 10"], vpf: [o.vpfOk, "your employer's VPF is not ticked"],
        ppf: [yrs >= 7, "15-year lock-in is longer than your " + yrs + " years"], elss: [yrs >= 3, "3-year lock-in is longer than your " + yrs + " years"],
        fd: [yrs >= 5, "5-year lock-in is longer than your " + yrs + " years"] };
      var cap = { ssy: L.c80 - o.invSsy, vpf: L.c80, ppf: L.c80 - o.invPpf, elss: L.c80, fd: L.c80 };
      ord.forEach(function (k) {
        var room = Math.min(c80left, cap[k]), x = Math.min(left, Math.max(0, room));
        put(k, room, okMap[k][0], okMap[k][1], function (z) { return { c80: z }; });
        if (okMap[k][0] && x > 0) c80left -= x;
      });
    }
    // 3. Money left over: no deduction, so chosen for the returns and for how soon you need it.
    var ppfRoom = Math.max(0, L.c80 - o.invPpf - (rows.filter(function (r) { return r.key === "ppf"; })[0] || { amount: 0 }).amount);
    var ssyRoom = o.daughter && ssyOkFor(o) ? Math.max(0, L.c80 - o.invSsy - (rows.filter(function (r) { return r.key === "ssy"; })[0] || { amount: 0 }).amount) : 0;
    var rest = [];
    if (left > 0) {
      var cand = [];
      if (o.liq !== "high") { cand.push(["ssyx", ssyRoom, true]); }
      if (o.risk !== "high" && o.liq !== "high" && o.years >= 7) cand.push(["ppfx", ppfRoom, true]);
      if (o.years >= 3 && o.risk !== "low") cand.push(["eqx", Infinity, true]);
      cand.push(["fdx", Infinity, true]);
      cand.forEach(function (c) {
        var x = Math.min(left, c[1]); if (x <= 0) return;
        rows.push({ key: c[0], amount: R(x), saved: 0, before: R(prev), after: R(prev) }); left -= x;
      });
    }
    return { reg: reg, base: base.total, after: R(prev), rows: rows, skipped: skipped, claims: a, unplaced: R(left), rooms: rm, taxBase: base };
  }
  function ssyOkFor(o) { return o.daughter && (o.invSsy > 0 || o.daughterAge == null || o.daughterAge < 10); }

  function invest(input) {
    START = (input && input.year) || (TB.year ? TB.year() : TB.tax.YEAR); FYEND = (parseInt(START, 10) + 1) + "-03-31";
    var o = norm(input), today = new Date().toISOString().slice(0, 10);
    if (!o.ctc && !o.basic) return { empty: true };
    o.amt = o.invAmt;
    var bNew = taxOf(o, "new"), bOld = taxOf(o, "old");
    var mOf = function (reg) { return Math.max(0, Math.min(0.5, TB.tax.marginal(inpOf(o, reg), 10000))); };
    var mNew = mOf("new"), mOld = mOf("old");
    var pNew = plan(o, "new", mNew), pOld = plan(o, "old", mOld);
    var baseBest = Math.min(bNew.total, bOld.total), baseReg = bOld.total < bNew.total ? "old" : "new";
    var baseline = o.regime === "old" ? bOld.total : o.regime === "new" ? bNew.total : baseBest;
    var chosen = o.regime === "new" ? pNew : o.regime === "old" ? pOld : (pOld.after < pNew.after ? pOld : pNew);
    var saving = Math.max(0, R(baseline - chosen.after));
    var m = chosen.reg === "old" ? mOld : mNew;

    // Health premiums (80D): old regime only, paid on top of the amount you invest.
    var health = null;
    if (chosen.reg === "old" && o.healthOk) {
      var rm = chosen.rooms, a2 = Object.assign({}, chosen.claims), t0 = chosen.after;
      var da = { d80s: rm.d80s, d80p: rm.d80p }, t1 = taxOf(o, "old", Object.assign({}, a2, da)).total;
      if (t0 - t1 > 0) { health = { saved: R(t0 - t1), spend: rm.d80s + rm.d80p, d80s: rm.d80s, d80p: rm.d80p, before: R(t0), after: R(t1) }; chosen = Object.assign({}, chosen, { after: R(t1) }); saving = Math.max(0, R(baseline - t1)); }
    }

    // Rows: the tax levers, scaled so that they add up to the plan's saving (the regime switch, if any, is shown in the working).
    var taxRows = chosen.rows.filter(function (r) { return r.saved > 0; });
    var raw = taxRows.reduce(function (t, r) { return t + r.saved; }, 0) + (health ? health.saved : 0);
    var scale = raw > 0 && saving > 0 ? saving / raw : 0, regimeGap = R(raw - saving);
    if (raw > 0) {
      chosen.rows.forEach(function (r) { r.rawSaved = r.saved; r.saved = r.saved > 0 ? R(r.saved * scale) : 0; });
      if (health) { health.rawSaved = health.saved; health.saved = R(health.saved * scale); }
      var sumNow = chosen.rows.reduce(function (t, r) { return t + r.saved; }, 0) + (health ? health.saved : 0);
      var big = chosen.rows.slice().sort(function (x, y) { return y.saved - x.saved; })[0];
      if (big && sumNow !== saving) { if (big.saved > 0 || !health) big.saved += saving - sumNow; else health.saved += saving - sumNow; }
    }
    chosen.rows.forEach(function (r) {
      var mt = META[r.key], rt = o.rate[mt.rk];
      r.name = mt.name; r.lock = mt.lock; r.liq = mt.liq; r.tax = mt.tax; r.rate = rt;
      var vv = value(mt.vk, r.amount, o.years, rt, m);
      r.fv = vv.fv; r.post = vv.post; r.retTax = vv.tax; r.valueHow = vv.how;
      if (/^nps|^enps/.test(r.key) && 60 - o.age > o.years) r.lockNote = "Locked until 60, " + (60 - o.age) + " years away, so the value at your horizon would not all be reachable.";
    });
    chosen.rows.sort(function (x, y) { return y.saved - x.saved || y.amount - x.amount; });

    // Does the old regime win if you fill its limits?
    var rmO = pOld.rooms, full = { enps: o.enpsOk ? rmO.enps : 0, c80: rmO.c80, nps: rmO.nps, d80s: o.healthOk ? rmO.d80s : 0, d80p: o.healthOk ? rmO.d80p : 0 };
    var oldFull = taxOf(o, "old", full).total, newFull = taxOf(o, "new", { enps: o.enpsOk ? rooms(o, "new").enps : 0 }).total;
    var fillSpend = full.enps + full.c80 + full.nps, extraRoom = full.enps + full.c80 + full.nps + full.d80s + full.d80p;
    var lo = 0, hi = 5e6;
    for (var k = 0; k < 40; k++) { var mid = (lo + hi) / 2; if (taxOf(o, "old", { extra: mid }).total <= newFull) hi = mid; else lo = mid; }
    var needed = taxOf(o, "old").total <= newFull ? 0 : R(hi);
    var be = { newTax: R(newFull), oldTax: R(oldFull), diff: R(newFull - oldFull), oldWins: oldFull < newFull, spend: fillSpend, room: extraRoom, needed: needed,
      reachable: needed <= extraRoom, today: { old: bOld.total, nw: bNew.total }, parts: full };

    var newRoom = rooms(o, "new").enps, poss = Math.min(o.amt, newRoom), nCase = { base: bNew.total, after: pNew.after, saving: R(bNew.total - pNew.after), room: newRoom, put: (pNew.rows[0] && pNew.rows[0].key === "enps" ? pNew.rows[0].amount : 0), ok: o.enpsOk,
      possible: R(bNew.total - taxOf(o, "new", { enps: poss }).total), possibleAmt: R(poss) };

    // Actions: each tax move, in rupees, then the rest.
    var by = FYEND;
    var actions = chosen.rows.filter(function (r) { return r.saved > 0; }).map(function (r) {
      return { id: "invest-" + r.key, title: "Put " + moneyS(r.amount) + " into " + r.name, rupees: r.saved, by: by, docs: docsFor(r.key),
        how: "Saves about " + moneyS(r.saved) + " this year in the " + chosen.reg + " regime. Lock-in: " + r.lock + ". Returns: " + r.tax + "." };
    });
    if (health) {
      if (health.d80s > 0) actions.push({ id: "d80self", title: "Top up health cover for you and your family by " + moneyS(health.d80s), rupees: R(health.saved * health.d80s / Math.max(1, health.d80s + health.d80p)), by: by, docs: ["Premium receipt", "Policy schedule"], how: "Old-regime 80D, up to the limit. You pay the premium, which is cover you buy, not an investment." });
      if (health.d80p > 0) actions.push({ id: "d80par", title: "Top up your parents' health cover by " + moneyS(health.d80p), rupees: health.saved - (health.d80s > 0 ? R(health.saved * health.d80s / Math.max(1, health.d80s + health.d80p)) : 0), by: by, docs: ["Premium receipt by bank transfer", "Parents' policy schedule"], how: "Old-regime 80D for parents, up to the limit. Pay by a non-cash mode." });
    }
    var restAmt = chosen.rows.filter(function (r) { return !(r.saved > 0); }).reduce(function (t, r) { return t + r.amount; }, 0);
    if (restAmt > 0) actions.push({ id: "invest-rest", title: "Invest the other " + moneyS(restAmt) + " for returns, not for tax", rupees: 0, by: "", docs: ["Account statements"], how: "No deduction applies to this part; it is placed by returns, risk and how soon you need it." });

    var headline = !o.amt ? "Enter the amount you can invest to see where it goes."
      : saving > 0 ? "Putting " + moneyS(o.amt) + " here can cut about " + moneyS(saving) + " of tax this year in the " + chosen.reg + " regime."
      : "Under the figures entered, this amount would not cut your tax this year" + (chosen.reg === "new" ? " in the new regime; only employer NPS helps there." : ".");
    return { v: 1, at: today, year: START, regime: chosen.reg, saving: saving, headline: headline, actions: actions, empty: false,
      inputs: o, base: { nw: bNew.total, od: bOld.total, best: baseReg, baseline: baseline }, chosen: chosen, health: health, regimeGap: regimeGap,
      planNew: pNew, planOld: pOld, breakEven: be, newCase: nCase, marginal: m, rooms: { old: pOld.rooms, nw: pNew.rooms }, y60: Math.max(0, 60 - o.age), ageGiven: o.ageGiven };
  }

  function moneyS(x) { return "₹" + R(x).toLocaleString("en-IN"); }
  function docsFor(k) {
    return { enps: ["Employer's NPS declaration or revised salary structure", "PRAN statement"], nps1b: ["NPS contribution statement (Tier 1)", "PRAN"],
      ssy: ["Sukanya account passbook", "Daughter's birth certificate"], vpf: ["Payroll VPF request", "PF passbook"], ppf: ["PPF passbook or deposit slip"],
      elss: ["Fund statement", "Capital-gains statement later"], fd: ["Tax-saver FD receipt"] }[k] || ["Account statement"];
  }

  pro.invest = invest;
  pro.investNorm = norm;
  pro.investRates = RATES;
})();
