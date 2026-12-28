/* TaxBachat: income tax for individuals, tax years 2023-24 to 2026-27. Shared by every calculator.

   TB.tax.total(income, regime, age)   tax on income taxed at slab rates, resident, 2026-27 (fast path)
   TB.tax.compute({...})               any mix of income: slab, capital gains at special rates, crypto, lottery;
                                       rebate, surcharge with its 15% cap and marginal relief, and 4% cess
   TB.tax.both({...})                  compute() in each regime, and which costs less
   TB.tax.marginal({...}, step)        tax on the next rupees of slab income, as a rate
   TB.tax.ftc({...}, rows)             foreign tax credit (Rule 76(7)(a), old rule 128(8)): each foreign income's
                                       Indian tax at the average rate, and the lower of it and the foreign tax
   TB.tax.slabsFor(regime, age, resident, year)
   TB.tax.rebateFor(year), stdFor(year), reliefEnd(year)   new-regime rebate {upto, max}, standard deduction on
                                       salary, and the income where the rebate's marginal relief runs out
   TB.tax.num("15l")                   typed amounts to whole rupees; TB.tax.parse(v, {dec, neg}) keeps decimals or a minus
   TB.tax.L                            limits for 2026-27 that many tools share
   TB.tax.NEXT, yearKey(y), limitsFor(y)   the next tax year, once the BUDGET block below is filled (else null) */
(function () {
  var TB = window.TB;
  var YEAR = "2026-27";

  var NEW = [[4e5, 0], [8e5, 0.05], [12e5, 0.1], [16e5, 0.15], [20e5, 0.2], [24e5, 0.25], [Infinity, 0.3]];
  // The new regime by tax year: slabs, standard deduction on salary, and the rebate (section 87A, now 156).
  var YEARS = {
    "2023-24": { slabs: [[3e5, 0], [6e5, 0.05], [9e5, 0.1], [12e5, 0.15], [15e5, 0.2], [Infinity, 0.3]],
      std: 50000, rebateUpto: 7e5, rebateMax: 25000 },
    "2024-25": { slabs: [[3e5, 0], [7e5, 0.05], [10e5, 0.1], [12e5, 0.15], [15e5, 0.2], [Infinity, 0.3]],
      std: 75000, rebateUpto: 7e5, rebateMax: 25000 },
    "2025-26": { slabs: NEW, std: 75000, rebateUpto: 12e5, rebateMax: 60000 },
    "2026-27": { slabs: NEW, std: 75000, rebateUpto: 12e5, rebateMax: 60000 }
  };
  // ---- BEGIN budget-day: next year's figures. Fill this ONE block on Budget day (MAINTAINING.md, "Budget day").
  // status "" and every figure null: next year is offered nowhere. Never put in a figure you have not read in the
  // Finance Bill or Act. "same" means you read it and it is as in 2026-27. taxjs.next_year() stops the build if the
  // block is half filled. Rates as fractions (0.05), money in rupees; bands [upper end, rate], last end Infinity.
  var BUDGET = {
    year: "2027-28",
    status: "",            // "" | "proposed" (Finance Bill) | "enacted" (Finance Act, after assent)
    date: "",              // "YYYY-MM-DD": the day of the Bill, or of the assent
    source: "",            // the document read, in words
    url: "",               // its page on a .gov.in site
    slabs: null,           // new regime: [[end, rate], ...] or "same"
    std: null,             // new regime: standard deduction on salary
    rebateUpto: null,      // new regime: taxable income up to which the rebate applies
    rebateMax: null,       // new regime: the most the rebate can be
    oldSlabs: null,        // old regime by age: { 0: [[end, rate], ...], 60: [...], 80: [...] } or "same"
    surcharge: null,       // { "new": [[income over, rate], ...], old: [...], cap: rate on gains and dividends } or "same"
    cess: null,            // a fraction, or "same"
    special: null,         // rates that changed, by SPECIAL key: { stcg111a: rate, ... } or "same"
    limits: null           // limits that changed, by TB.tax.L key (taxjs.NEXT_LIMITS): { c80: rupees, ... } or "same"
  };
  // ---- END budget-day
  // The old regime has not changed since 2017-18. The higher exemptions at 60 and 80 are for residents only.
  function OLD(age, res, Y) {
    if (Y && Y.oldSlabs) return Y.oldSlabs[res !== false && age >= 80 ? 80 : res !== false && age >= 60 ? 60 : 0];
    if (res !== false && age >= 80) return [[5e5, 0], [10e5, 0.2], [Infinity, 0.3]];
    return [[res !== false && age >= 60 ? 3e5 : 2.5e5, 0], [5e5, 0.05], [10e5, 0.2], [Infinity, 0.3]];
  }
  function slabTax(inc, slabs) {
    var tax = 0, prev = 0;
    for (var i = 0; i < slabs.length; i++) {
      var top = slabs[i][0], r = slabs[i][1];
      if (inc > prev) tax += (Math.min(inc, top) - prev) * r;
      prev = top;
    }
    return tax;
  }
  // Tax before surcharge and cess, after the rebate: up to rebateMax off up to the rebate limit in the new regime (nil
  // up to ₹12 lakh in 2026-27, as compute() does) with marginal relief above it, and up to L.rebateOldMax (₹12,500) off up to L.rebateOld (₹5 lakh) in the old.
  // TB.tyc counts calculations that fell back to the picked year, so a tool can label its result with it.
  function chosen(y) { if (YEARS[y]) return y; TB.tyc = (TB.tyc || 0) + 1; return TB.year ? TB.year() : YEAR; }
  function baseTax(inc, regime, age, year) {
    var Y = YEARS[chosen(year)];
    var tax = slabTax(inc, regime === "new" ? Y.slabs : OLD(age, true, Y)), W = Y.lim || LIM;
    if (regime === "new") tax = inc <= Y.rebateUpto ? Math.max(0, tax - Y.rebateMax) : Math.min(tax, inc - Y.rebateUpto);
    else if (inc <= W.rebateOld) tax = Math.max(0, tax - W.rebateOldMax);
    return tax;
  }
  function sRate(inc, regime, Y) {
    if (Y && Y.sur) return Y.sur[regime === "old" ? "old" : "new"].reduce(function (r, x) { return inc > x[0] ? x[1] : r; }, 0);
    if (inc > 5e7 && regime === "old") return 0.37;
    if (inc > 2e7) return 0.25;
    if (inc > 1e7) return 0.15;
    if (inc > 5e6) return 0.1;
    return 0;
  }
  function sLines(regime, Y) {
    if (Y && Y.sur) return Y.sur[regime === "old" ? "old" : "new"].map(function (x) { return x[0]; });
    return regime === "new" ? [5e6, 1e7, 2e7] : [5e6, 1e7, 2e7, 5e7];
  }
  // Total tax on income taxed at slab rates: surcharge with marginal relief, then 4% cess.
  function total(inc, regime, age, year) {
    inc = Math.max(0, inc);
    var Y = YEARS[year]; // only a named year can have its own surcharge and cess (the budget-day block)
    var t = baseTax(inc, regime, age, year) * (1 + sRate(inc, regime, Y));
    var lines = sLines(regime, Y);
    var th = lines.filter(function (x) { return inc > x; }).pop();
    if (th) t = Math.min(t, baseTax(th, regime, age, year) * (1 + sRate(th, regime, Y)) + (inc - th));
    return Math.round(t * (1 + ((Y && Y.lim) || LIM).cess));
  }

  // Income taxed at special rates, for gains from 23 July 2024. In order: the basic exemption left over
  // from slab income is used against the highest rate first. Fields: key, rate, surcharge capped at 15%,
  // left-over exemption usable (residents), rebate allowed in the old regime, label.
  var SPECIAL = [
    ["ltcg112idx", 0.2, true, true, true, "Long-term gains with indexation, 20%"],
    ["stcg111a", 0.2, true, true, true, "Short-term gains on listed shares and equity funds, 20%"],
    ["ltcg112", 0.125, true, true, true, "Other long-term gains, 12.5%"],
    ["ltcg112a", 0.125, true, true, false, "Long-term gains on listed shares and equity funds, 12.5% over ₹1.25 lakh"],
    ["vda", 0.3, false, false, true, "Crypto and other virtual digital assets, 30%"],
    ["lottery", 0.3, false, false, true, "Lottery, game-show and online-game winnings, 30%"],
    // round-79 nri-sportsperson-entertainer-tax: section 211 of the 2025 Act, foreign sportspersons and entertainers (see TB.tax.nr211)
    ["nr211", 0.2, false, false, false, "Foreign sportsperson’s or entertainer’s income, 20%"]
  ];
  var EX112A = 125000;
  // Limits for tax year 2026-27 that many tools share (exported as TB.tax.L). Check a tool's own sources before
  // relying on one. stdNew and rebateNew are this year's entry in YEARS (one source). The old-regime rebate (87A, now
  // 156): up to rebateOldMax on taxable income up to rebateOld.
  var LIM = {
    stdNew: YEARS[YEAR].std, stdOld: 50000, c80: 150000, nps1b: 50000, d80: 25000, d80Senior: 50000, checkup: 5000,
    home24b: 200000, home24bLow: 30000, hpLoss: 200000, ltcgExempt: EX112A, tta: 10000, ttb: 50000, rebateNew: YEARS[YEAR].rebateUpto, rebateOld: 5e5,
    rebateOldMax: 12500, enpsNew: 0.14, enpsOld: 0.1, retireCap: 750000, giftFree: 50000, meal: 200, cess: 0.04
  };
  var pos = function (x) { return Math.max(0, +x || 0); };
  // ---- BEGIN budget-day: the filled block becomes YEARS.next, which only a page that asks for yearKey("2027-28")
  // gets; TB.tax.YEARS does not list it, so no other page picks up proposed rates by accident.
  var NEXT = (function (B) {
    var now = YEARS[YEAR], keep = function (v, w) { return v === "same" ? w : v; };
    var full = (B.status === "proposed" || B.status === "enacted") && Object.keys(B).every(function (k) { return B[k] != null && B[k] !== ""; });
    if (!full) return null;
    var Y = { label: B.year, slabs: keep(B.slabs, now.slabs), std: keep(B.std, now.std), rebateUpto: keep(B.rebateUpto, now.rebateUpto),
      rebateMax: keep(B.rebateMax, now.rebateMax), oldSlabs: keep(B.oldSlabs, null), sur: keep(B.surcharge, null), sp: keep(B.special, {}) };
    Y.lim = Object.assign({}, LIM, keep(B.limits, {}), { stdNew: Y.std, rebateNew: Y.rebateUpto, cess: keep(B.cess, LIM.cess) });
    YEARS.next = Y;
    var prop = B.status === "proposed", en = function (t) { return '<span lang="en-IN">' + t + "</span>"; };
    return { year: B.year, status: B.status, label: B.year + (prop ? " (proposed)" : ""),
      mark: prop ? " " + en("(proposed " + B.year + " rates, not law)") : "",
      note: en(prop ? "<b>Proposed, not law.</b> These are the Budget’s proposals for tax year " + B.year + ", which starts on 1 April " + B.year.slice(0, 4) +
        ". Parliament can change them. Your " + YEAR + " tax is not affected. Limits the Budget did not change are as in " + YEAR + "."
        : "Tax year " + B.year + " starts on 1 April " + B.year.slice(0, 4) + ". These are the enacted rates. Limits that did not change are as in " + YEAR + ".") };
  })(BUDGET);
  function yearKey(y) { return NEXT && y === NEXT.year ? "next" : y; }
  function limitsFor(y) { return (YEARS[y] && YEARS[y].lim) || LIM; }
  function pc(x) { return Math.round(x * 1e4) / 100 + "%"; }
  function spRate(s, Y) { return Y.sp && Y.sp[s[0]] != null ? Y.sp[s[0]] : s[1]; }
  function spLabel(s, Y) {
    var t = s[5], W = Y.lim;
    if (Y.sp && Y.sp[s[0]] != null) t = t.replace(/[\d.]+%/, pc(Y.sp[s[0]]));
    return W && W.ltcgExempt !== EX112A ? t.replace("₹1.25 lakh", "₹" + W.ltcgExempt / 1e5 + " lakh") : t;
  }
  // ---- END budget-day

  function core(o, rg, Y, age, res, normal, sp) {
    var ti = normal, W = Y.lim || LIM;
    SPECIAL.forEach(function (s) { ti += sp[s[0]]; });
    var slabs = rg === "new" ? Y.slabs : OLD(age, res, Y);
    var basic = slabs[0][1] === 0 ? slabs[0][0] : 0;
    var slabT = slabTax(normal, slabs);
    var short = res ? Math.max(0, basic - normal) : 0, used = 0, tx = {}, base = {};
    SPECIAL.forEach(function (s) {
      var k = s[0], amt = sp[k];
      if (k === "ltcg112a") amt = Math.max(0, amt - W.ltcgExempt);
      if (s[3] && short > 0) {
        var u = Math.min(short, amt);
        amt -= u; short -= u; used += u;
      }
      base[k] = amt;
      tx[k] = amt * spRate(s, Y);
    });
    var specT = 0;
    SPECIAL.forEach(function (s) { specT += tx[s[0]]; });
    var pre = slabT + specT, rebate = 0;
    if (res) {
      if (rg === "new") {
        // Not against tax at special rates. Just above the limit, tax can't exceed the income over it.
        if (ti <= Y.rebateUpto) rebate = Math.min(slabT, Y.rebateMax);
        else if (pre > ti - Y.rebateUpto) rebate = Math.min(slabT, pre - (ti - Y.rebateUpto));
      } else if (ti <= W.rebateOld) {
        rebate = Math.min(W.rebateOldMax, pre - tx.ltcg112a - tx.vda); // not on crypto (VDA) tax
      }
    }
    var slabA = Math.max(0, slabT - rebate);
    var r = sRate(ti, rg, Y), cap = Y.sur ? Y.sur.cap : 0.15;
    var divPart = normal > 0 ? slabA * Math.min(1, pos(o.div) / normal) : 0;
    var capped = tx.ltcg112idx + tx.stcg111a + tx.ltcg112 + tx.ltcg112a + divPart;
    var full = slabA - divPart + tx.vda + tx.lottery + tx.nr211;
    var sur = r ? full * r + capped * Math.min(r, cap) : 0;
    return { ti: ti, basic: basic, slabT: slabT, specT: specT, tx: tx, base: base, used: used, rebate: rebate,
      after: pre - rebate, rate: r, sur: sur, cap: cap };
  }

  function compute(o) {
    o = o || {};
    var rg = o.regime === "old" ? "old" : "new";
    var year = chosen(o.year), Y = YEARS[year], W = Y.lim || LIM;
    var age = +o.age || 0, res = o.resident !== false;
    var salary = pos(o.salary);
    var std = o.std != null ? Math.min(pos(o.std), salary) : Math.min(salary, rg === "new" ? Y.std : W.stdOld);
    // A loss from house property comes off other income only in the old regime, up to ₹2 lakh a year.
    var hp = +o.hp || 0, hpUsed = hp < 0 ? (rg === "old" ? Math.max(hp, -W.hpLoss) : 0) : hp;
    var other = pos(o.other) + pos(o.div);
    var gross = Math.max(0, salary - std + hpUsed + other);
    var dedIn = o["ded" + (rg === "old" ? "Old" : "New")];
    var ded = Math.min(pos(dedIn != null ? dedIn : o.ded), gross);
    var normal = gross - ded, sp = {};
    SPECIAL.forEach(function (s) { sp[s[0]] = pos(o[s[0]]); });
    var c = core(o, rg, Y, age, res, normal, sp);

    // Marginal relief: above each surcharge line, tax and surcharge can't rise by more than the income over it.
    var relief = 0, th = sLines(rg, Y).filter(function (x) { return c.ti > x; }).pop();
    if (c.rate && th) {
      var cut = c.ti - th, n2 = normal - Math.min(cut, normal), sp2 = {};
      cut -= normal - n2;
      SPECIAL.slice().reverse().forEach(function (s) {
        var k = s[0], take = Math.min(cut, sp[k]);
        sp2[k] = sp[k] - take; cut -= take;
      });
      var t = core(o, rg, Y, age, res, n2, sp2);
      relief = Math.max(0, c.after + c.sur - (t.after + t.sur + (c.ti - th)));
    }
    var beforeCess = c.after + c.sur - relief, cess = beforeCess * W.cess, tot = Math.round(beforeCess + cess);

    var L = [], add = function (label, n) { if (n) L.push([label, Math.round(n)]); };
    add("Salary", salary);
    add("Standard deduction", -std);
    add(hp < 0 ? "Loss from house property" + (rg === "old" ? ", up to ₹" + W.hpLoss / 1e5 + " lakh" : ": not allowed in the new regime") : "Income from house property", hpUsed);
    add("Other income taxed at slab rates", other);
    add("Deductions", -ded);
    L.push(["Income taxed at slab rates", Math.round(normal)]);
    SPECIAL.forEach(function (s) { add(spLabel(s, Y), sp[s[0]]); });
    L.push(["Total income", Math.round(c.ti)]);
    L.push(["Tax at slab rates", Math.round(c.slabT)]);
    if (sp.ltcg112a) add("Long-term gains on listed shares and equity funds that are tax-free", -Math.min(sp.ltcg112a, W.ltcgExempt));
    if (c.used) add("Basic exemption left over from slab income, used against gains", -c.used);
    add("Tax at special rates", c.specT);
    add("Rebate", -c.rebate);
    add("Surcharge" + (c.rate ? ", " + Math.round(c.rate * 100) + "%" + (c.rate > c.cap && c.specT ? " (" + pc(c.cap) + " on gains and dividends)" : "") : ""), c.sur);
    add("Marginal relief on surcharge", -relief);
    add("Health and education cess, " + pc(W.cess), cess);
    L.push(["Total tax", tot]);

    return {
      regime: rg, year: Y.label || year, age: age, resident: res, salary: salary, std: std, hp: hpUsed, other: other, gross: gross,
      ded: ded, normal: normal, special: sp, exempt112a: Math.min(sp.ltcg112a, W.ltcgExempt), taxed: c.base, shortfallUsed: c.used,
      ti: c.ti, basic: c.basic, slabTax: Math.round(c.slabT), specialTax: Math.round(c.specT), specialBy: c.tx,
      rebate: Math.round(c.rebate), surRate: c.rate, surcharge: Math.round(c.sur), relief: Math.round(relief),
      cess: Math.round(cess), total: tot, avg: c.ti > 0 ? tot / c.ti : 0, lines: L
    };
  }

  function both(o) {
    var n = compute(Object.assign({}, o, { regime: "new" })), d = compute(Object.assign({}, o, { regime: "old" }));
    return { "new": n, old: d, best: d.total < n.total ? "old" : "new", diff: Math.abs(n.total - d.total) };
  }
  function marginal(o, step) {
    step = step || 10000;
    var a = compute(o), b = compute(Object.assign({}, o, { other: pos(o.other) + step }));
    return (b.total - a.total) / step;
  }
  // Foreign tax credit, Rule 76(7)(a) of the Income-tax Rules, 2026 (old rule 128(8)): for each source, "the lower of
  // the tax payable under the Act on such income and the foreign tax paid on such income". The rule doesn't say how to
  // find the Indian tax on one income; this takes the average rate, as section 160(3)(c) defines the "Indian rate of
  // tax" (tax after reliefs ÷ total income) for countries with no treaty, and as treaties' "attributable to that
  // income" is commonly read: the tax on income at slab rates ÷ that income, times the foreign income (after its share
  // of the standard deduction for salary); a long-term gain under section 112 (old) takes its share of the tax on those
  // gains. o is compute()'s input with the foreign income already in it. rows: [{kind: "slab" | "sal" | "ltcg", amt,
  // ftax}], ftax being the foreign tax that can count (after any treaty cap). Returns t (compute(o)), tL and tS (the
  // tax on long-term gains and the rest), avg, squeeze (below 1 when deductions leave less slab income than the
  // foreign income), rows with inc, india and credit, and credit (their sum, no more than the year's tax).
  function ftc(o, rows) {
    var t = compute(o);
    var tL = Math.min(t.total, Math.round((t.specialBy.ltcg112 || 0) * (1 + Math.min(t.surRate, 0.15)) * (1 + LIM.cess)));
    var tS = t.total - tL, avg = t.normal > 0 ? tS / t.normal : 0, fL = pos(o.ltcg112);
    var stdShare = t.salary > 0 ? t.std / t.salary : 0, slab = 0;
    var out = (rows || []).map(function (r) {
      var x = { kind: r.kind === "sal" || r.kind === "ltcg" ? r.kind : "slab", amt: pos(r.amt), ftax: pos(r.ftax) };
      x.inc = x.kind === "sal" ? x.amt * (1 - stdShare) : x.amt;
      x.india = x.kind === "ltcg" ? (fL ? tL * Math.min(1, x.amt / fL) : 0) : x.inc * avg;
      if (x.kind !== "ltcg") slab += x.india;
      return x;
    });
    var squeeze = slab > tS + 0.5 ? tS / slab : 1, credit = 0;
    out.forEach(function (x) {
      if (x.kind !== "ltcg") x.india *= squeeze;
      x.india = Math.round(x.india);
      x.credit = Math.min(x.ftax, x.india);
      credit += x.credit;
    });
    return { t: t, tL: tL, tS: tS, avg: avg, squeeze: squeeze, rows: out, credit: Math.min(credit, t.total) };
  }
  function slabsFor(regime, age, res, year) {
    var s = regime === "old" ? OLD(+age || 0, res, YEARS[year]) : YEARS[chosen(year)].slabs, prev = 0;
    return s.map(function (x) { var r = { from: prev, to: x[0], rate: x[1] }; prev = x[0]; return r; });
  }

  // "15l", "15 lakh", "1.2 cr", "15,00,000" or "75k" to rupees. dec keeps decimals (rates, years); neg allows a minus.
  function parse(v, opt) {
    opt = opt || {};
    if (v == null) return 0;
    var s = String(v).toLowerCase().replace(/[₹,\s]/g, "").replace(/^(rs\.?|inr)(?=[\d.])/, "").replace(/\/-$/, ""), sign = 1, bad = function () { if (opt.info) opt.info.bad = true; return 0; };
    if (s === "") return 0;
    if (/^[-−(]/.test(s)) {
      if (!opt.neg) return bad();
      sign = -1; s = s.replace(/^[-−(]|\)$/g, "");
    }
    var m = /^(\d*\.?\d+(?:e[+-]?\d+)?|\d+\.)(cr|crore|crores|l|lakh|lakhs|lac|lacs|k|%)?$/.exec(s);
    if (!m) return bad();
    var n = parseFloat(m[1]), u = m[2] || "";
    if (!isFinite(n)) return bad();
    if (u[0] === "c") n *= 1e7;
    else if (u[0] === "l") n *= 1e5;
    else if (u === "k") n *= 1e3;
    if (n > 1e10) { n = 1e10; if (opt.info) opt.info.capped = true; } // a cap: bigger inputs only break loops and print ₹∞
    return sign * (opt.dec ? n : Math.round(n));
  }
  function num(v) { return parse(v); }

  // Your own NPS (Tier I) in the old regime, the one rule every page uses. Up to ₹50,000 counts under 80CCD(1B)
  // (room1b: what NPS Vatsalya leaves of it; all of it if not given). What is above that counts under 80CCD(1), up to
  // cap (10% of basic pay and DA for an employee, 20% of gross total income for anyone else), inside the one ₹1.5 lakh
  // limit of 80CCE that 80C and 80CCC share: 80CCD(1B) is "excluding deduction claimed under 80CCD(1)" (e-filing
  // portal, ITR-1 help). c80: the other 80C items, before the limit.
  // Returns b1 (80CCD(1B)), ccd1 (80CCD(1) before the ₹1.5 lakh limit), c80 (80C and 80CCD(1) together, within the
  // limit) and ccd1In (the part of ccd1 that fits; the 80C items count first).
  function npsOwn(own, cap, c80, room1b, lims) {
    var lim = lims || TB.tax.L, o = Math.max(0, +own || 0), items = Math.max(0, +c80 || 0);
    var b1 = Math.min(o, room1b == null ? lim.nps1b : Math.max(0, Math.min(lim.nps1b, room1b)));
    var ccd1 = Math.max(0, Math.min(o - b1, +cap || 0));
    var inC = Math.min(lim.c80, items + ccd1);
    return { b1: b1, ccd1: ccd1, c80: inC, ccd1In: inC - Math.min(lim.c80, items) };
  }

  // Where the new-regime rebate's marginal relief runs out: the income at which tax at slab rates first equals the
  // income over the rebate limit (₹12,70,588.24 in 2026-27). Not rounded; below it, relief can apply.
  function reliefEnd(y) {
    var Y = YEARS[chosen(y)], u = Y.rebateUpto, prev = 0;
    for (var i = 0; i < Y.slabs.length; i++) {
      var top = Y.slabs[i][0], r = Y.slabs[i][1], lo = Math.max(prev, u);
      if (top > lo && r < 1) {
        var x = lo + (slabTax(lo, Y.slabs) - (lo - u)) / (1 - r);
        if (x <= top) return x;
      }
      prev = top;
    }
    return u;
  }

  TB.tax = {
    YEAR: YEAR, YEARS: Object.keys(YEARS).filter(function (y) { return y !== "next"; }), BUDGET: BUDGET, NEXT: NEXT, yearKey: yearKey, limitsFor: limitsFor, total: total, compute: compute, both: both, marginal: marginal, ftc: ftc,
    slabsFor: slabsFor, npsOwn: npsOwn, rebateFor: function (y) { var Y = YEARS[chosen(y)]; return { upto: Y.rebateUpto, max: Y.rebateMax }; },
    stdFor: function (y) { return YEARS[chosen(y)].std; }, reliefEnd: reliefEnd, num: num, parse: parse, SPECIAL: SPECIAL.map(function (s) { return { key: s[0], rate: s[1], label: s[5] }; }),
    L: LIM // limits for 2026-27 that many tools share (above)
  };
  // BEGIN round-60 business-structure: tax rates for a firm (or LLP) and a domestic company, tax year 2026-27.
  // Finance Act, 2026 (Gazette, 30 March 2026), First Schedule, Part I-B: Paragraph C (pp. 112-113) "In the case of
  // every firm ... On the whole of the total income 30%"; Paragraph E (p. 113) domestic company "25% of the total
  // income" where "total turnover or the gross receipt in the tax year 2024-25 does not exceed ₹ 400 crores", else 30%;
  // Paragraph F, Table 1 (p. 115) surcharge: Sl. 4 firm 12% over ₹1 crore; Sl. 5 domestic company 7% over ₹1 crore,
  // 12% over ₹10 crore; Table 2 (pp. 115-116) marginal relief at those lines. Section 3(4)(b), Table Sl. No. 9 (p. 18):
  // a domestic company taxed under section 200 or 201 of the 2025 Act pays a flat 10% surcharge. Section 200 of the
  // Income-tax Act, 2025 (p. 224): "the rate of 22%, at the option of a person being a domestic company" (old 115BAA).
  // Section 3(15) (p. 39): 4% Health and Education Cess on tax and surcharge (TB.tax.L.cess).
  // sur: [[income over, rate], ...]; marginal relief applies at each line. Read by static/t/biz-structure.js.
  TB.tax.ENTITY = {
    firm: { rate: 0.30, sur: [[1e7, 0.12]] },
    company: { rate: 0.25, rateBig: 0.30, bigTurnover: 4e9, sur: [[1e7, 0.07], [1e8, 0.12]] },
    company200: { rate: 0.22, sur: [[0, 0.10]] }
  };
  // END round-60 business-structure
  // BEGIN round-64 amt-calculator: alternate minimum tax on persons other than companies, tax year 2026-27.
  // Income-tax Act, 2025, section 206(2) (Gazette pp. 240-241; the Finance Act, 2026 amends section 206(1) and (3),
  // not sub-section (2)): (b)(ii) "at the rate of 9%" for an IFSC unit earning solely in convertible
  // foreign exchange, "15%" for a co-operative society, "18.5%" in any other case; (d)(iii) individuals, HUFs, AOPs,
  // BOIs and artificial juridical persons left out "if the adjusted total income ... does not exceed twenty lakh
  // rupees"; (g) credit carried forward, not "beyond the fifteenth tax year".
  // Finance Act, 2026, section 3(4)(b), Table (sections "193, 194, 199, 206, ..."): Sl. No. 1 individuals and HUFs 10%
  // over ₹50 lakh, 15% over ₹1 crore, 25% over ₹2 crore, 37% over ₹5 crore; Sl. No. 4 co-operative societies 7% over
  // ₹1 crore, 12% over ₹10 crore (Sl. No. 5, firms: TB.tax.ENTITY.firm); section 3(5): marginal relief at those lines
  // for income taxed under section 206(2). First Schedule, Part I-B, Paragraph B: a co-operative society's rates
  // (10% up to ₹10,000, 20% to ₹20,000, 30% above). Cess: TB.tax.L.cess. Read by static/t/amt.js and tools/amt.py.
  TB.tax.AMT = {
    rate: 0.185, coop: 0.15, ifsc: 0.09, freeUpto: 2e6, carryYears: 15,
    indSur: [[5e6, 0.10], [1e7, 0.15], [2e7, 0.25], [5e7, 0.37]],
    coopSur: [[1e7, 0.07], [1e8, 0.12]],
    coopSlabs: [[1e4, 0.10], [2e4, 0.20], [Infinity, 0.30]]
  };
  // END round-64 amt-calculator
  // BEGIN round-71 rent-to-nri-landlord-tds-calculator: TDS on a sum paid to a non-resident individual, tax year 2026-27.
  // Income-tax Act, 2025, section 393(2) Table Sl. No. 17 (Gazette p. 407): "any other sum chargeable under the
  // provisions of this Act, not being income chargeable under the head "Salaries"", paid to a non-resident, at "Rates
  // in force". Finance Act, 2026, First Schedule, Part II, item 1(b)(i)(O), non-resident Indian, "on the whole of the
  // other income 30%" (item 1(b)(ii)(N), any other non-resident person other than a company, also 30%); its surcharge
  // Table: Sl. No. 1 (individual, HUF, not under section 202) 10% over ₹50 lakh, 15% over ₹1 crore, 25% over ₹2 crore,
  // 37% over ₹5 crore, on the income paid or likely to be paid (= TB.tax.AMT.indSur); Sl. No. 2 (income taxed under
  // section 202, the new regime) the same but "exceeds ₹ 20000000, at the rate of 25%" (cap202). Section 397(2)(b)(i)
  // (Gazette p. 420): without a PAN, the higher of the rate in force or "20% in any other case" (noPan). Section
  // 22(1)(a) (Gazette p. 47): "30% of the annual value" off house property income (hpStd, for the landlord's estimate).
  // Cess: TB.tax.L.cess. Read by static/t/rent-nri-tds.js.
  TB.tax.NR_TDS = { other: 0.30, sur: TB.tax.AMT.indSur, cap202: 0.25, noPan: 0.20, hpStd: 0.30 };
  // END round-71 rent-to-nri-landlord-tds-calculator
  // BEGIN round-79 nri-sportsperson-entertainer-tax: section 211 of the Income-tax Act, 2025 (old 115BBA, Gazette pp. 247-248), 20% on the
  // gross; TDS section 393(2) Table Sl. No. 1 (p. 405), 20%. A person's own tax: TB.tax.compute({nr211: amount, resident: false}).
  // Finance Act, 2026, section 3(4)(b) Table and section 3(7) Table: individuals and associations as TB.tax.AMT.indSur (section 202: no
  // more than 25%); "Every company, other than a domestic company" 2% over ₹1 crore, 5% over ₹10 crore. Marginal relief is for the
  // final tax, not for TDS. Read by static/t/nri-performer.js.
  TB.tax.nr211 = (function () {
    var RATE = SPECIAL.filter(function (s) { return s[0] === "nr211"; })[0][1], CO = [[1e7, 0.02], [1e8, 0.05]];
    function sur(a, list) { var s = 0; list.forEach(function (r) { if (a > r[0]) s = r[1]; }); return s; }
    return {
      rate: RATE,
      tds: function (a, who, reg) {
        var s = who === "co" ? sur(a, CO) : sur(a, TB.tax.AMT.indSur);
        if (who !== "co" && reg !== "old") s = Math.min(s, TB.tax.NR_TDS.cap202);
        return a * RATE * (1 + s) * (1 + LIM.cess);
      },
      company: function (a) {
        var x = a * RATE * (1 + sur(a, CO));
        CO.forEach(function (r) { if (a > r[0]) x = Math.min(x, r[0] * RATE * (1 + sur(r[0], CO)) + (a - r[0])); });
        return Math.round(x * (1 + LIM.cess));
      }
    };
  })();
  // END round-79 nri-sportsperson-entertainer-tax
  // BEGIN round-65 startup-tax-holiday-planner: the startup deduction, section 140 of the Income-tax Act, 2025 (old
  // 80-IAC). Section 140(1)-(2) (Gazette p. 172): 100% of the profit "for any three consecutive tax years out of ten
  // years beginning from the year in which the eligible start-up is incorporated"; section 140(16)(b) (pp. 174-175):
  // a company or LLP "incorporated on or after the 1st April, 2016 but before the 1st April, 2030", total turnover not
  // exceeding "one hundred crore rupees", changed to three hundred crore by the Finance Act, 2026, section 46 ("for
  // the word 'one', the word 'three' shall be substituted"), in force from 1 April 2026 (its section 1(2)(a)).
  // mat: section 206(1)(b)(ii) "at a rate of 15%", changed to "14%" by the Finance Act, 2026 (Bill clause 50,
  // "Amendment of section 206"). The rate itself lives in TB.tax.MAT.rate (company-mat-calculator block below);
  // STARTUP.mat is set from it there, so the two pages cannot drift. Read by static/t/startup-holiday.js and
  // tools/startup_holiday.py.
  TB.tax.STARTUP = { turnover: 3e9, incFrom: 2016, incBefore: 2030, window: 10, years: 3 };
  // END round-65 startup-tax-holiday-planner
  // BEGIN round-65 company-mat-calculator: minimum alternate tax on a company's book profit, tax year 2026-27.
  // Income-tax Act, 2025, section 206(1)(b) (Gazette p. 232): "at the rate of 9%" for an IFSC unit deriving its income
  // solely in convertible foreign exchange; "(ii) in case of any other company, at a rate of 15%", for which the
  // Finance Act, 2026 (section 59, amending section 206; Bill clause 50) substitutes "14%". Section 206(3)(b) as
  // substituted by the same section: old MAT credit (section 115JAA of the 1961 Act) of a domestic company that has
  // opted for section 200(5) or 201(2) is set off "to the extent of 25% of the tax payable", for up to the "fifteenth
  // tax year" after the year it first became allowable. Surcharge on MAT: Finance Act, 2026, section 3(4)(b), Table
  // Sl. No. 6 (domestic company, the rows that name section 206) = TB.tax.ENTITY.company.sur; cess TB.tax.L.cess.
  // Read by static/t/company-mat.js and tools/company_mat.py.
  TB.tax.MAT = { rate: 0.14, ifsc: 0.09, setoff: 0.25, carryYears: 15 };
  TB.tax.STARTUP.mat = TB.tax.MAT.rate;  // one MAT rate for the startup planner and the MAT calculator
  // END round-65 company-mat-calculator
  // BEGIN round-72 aop-boi-member-tax-calculator, co-operative-society-tax-calculator: tax year 2026-27.
  // AOP / BOI: Finance Act, 2026, First Schedule, Part I-B, Paragraph A (individual, HUF, AOP, BOI: the slab rates of
  // TB.tax.slabsFor) and Paragraph F, Table 1: Sl. No. 1 (AOP other than one of only companies, BOI) 10% over ₹50 lakh,
  // 15% over ₹1 crore, 25% over ₹2 crore, 37% over ₹5 crore (= TB.tax.AMT.indSur); Sl. No. 2 "Association of persons
  // consisting of only companies as its members" 10% over ₹50 lakh, 15% over ₹1 crore (coSur). Section 3(4)(b) Table
  // Sl. Nos. 10 and 11 (income under section 202): the same, but 25% at most (TB.tax.NR_TDS.cap202).
  // Co-operative society: Paragraph B slabs and Paragraph F Table 1 Sl. No. 3 surcharge = TB.tax.AMT.coopSlabs/coopSur.
  // Income-tax Act, 2025, section 203(1) (Gazette p. 228) "at the rate of 22%, at the option of a person being a
  // co-operative society resident in India" (opt203); section 204(1) Table (p. 229) "(a) 15% on the total income" of
  // a new manufacturing co-operative society (opt204); Finance Act, 2026, section 3(4)(b) Table Sl. No. 12 ("203 or
  // 204", "Every co-operative society resident in India", "10%") (optSur). Section 149(2)(c) (p. 181) other
  // activities "(i) ₹ 100000, if the society is a consumers' co-operative society; and (ii) ₹ 50000, in any other case"
  // (c149Cons, c149Oth); section 149(2)(f) (p. 182) "where the gross total income does not exceed ₹ 20000" (f149Gti).
  // Read by static/t/aop-boi.js and static/t/coop-tax.js.
  TB.tax.AOP = { sur: TB.tax.AMT.indSur, coSur: [[5e6, 0.10], [1e7, 0.15]], cap202: TB.tax.NR_TDS.cap202 };
  TB.tax.COOP = { opt203: 0.22, opt204: 0.15, optSur: 0.10, c149Cons: 1e5, c149Oth: 5e4, f149Gti: 2e4 };
  // END round-72 aop-boi-member-tax-calculator, co-operative-society-tax-calculator
  TB.totalTax = total;
})();
