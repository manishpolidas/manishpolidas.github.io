// Gains on assets other than listed Indian shares and equity funds get the same holding period, the same rate and the
// same tax on every page that handles them, tax year 2026-27. The companion of tests/cg_crosscheck.js (listed shares
// and equity funds) and tests/property_cg_crosscheck.js (property).
// Assets, and the pages that take each one:
//   phys    physical gold or jewellery     gold-tax-calculator (phys), capital-gain-type-finder (gold)
//   dig     digital gold                   gold-tax-calculator (dig)
//   getf    gold ETF                       gold-tax-calculator (etf), mutual-fund-tax-calculator (etf), capital-gain-type-finder
//                                          (getf), capital-gains-statement-analyser (a gold ETF row, its own guess)
//   gfof    gold mutual fund / FoF         gold-tax-calculator (mf), mutual-fund-tax-calculator (other), capital-gain-type-finder
//                                          (gmf), capital-gains-statement-analyser (a gold fund of funds row)
//   sgbx    Sovereign Gold Bond sold on    gold-tax-calculator (sgbx), capital-gains-statement-analyser (an SGB row)
//           the exchange
//   debtN   debt fund bought from 1 April  mutual-fund-tax-calculator (debt), capital-gain-type-finder (debt),
//           2023 (specified mutual fund:   capital-gains-statement-analyser (a corporate bond fund row)
//           slab rate whatever the holding)
//   debtO   debt fund bought before 1 April 2023: the same three pages
//   bondG   listed government bond         capital-gains-statement-analyser (a GOI bond row, IN0 ISIN)
//   bondC   listed corporate NCD           capital-gains-statement-analyser (an NCD row, INE…07 ISIN)
//   bondB   listed corporate bond          capital-gains-statement-analyser (a "… Bond 2029" row, INE…07 ISIN)
//   unl     unlisted shares                share-capital-gains-calculator (unlisted), esop-tax-calculator (un),
//                                          capital-gain-type-finder (unl), capital-gains-statement-analyser ("Other, unlisted")
//   frn     foreign shares                 foreign-shares-tax-calculator, esop-tax-calculator (fo), capital-gain-type-finder
//                                          (frn), capital-gains-statement-analyser ("Other, unlisted")
//   reit    listed REIT units              capital-gain-type-finder (eqf), capital-gains-statement-analyser (a REIT row)
//   and every asset on income-tax-calculator (ltcg112 / stcgslab, or ltcg112a / stcg111a for REIT units), given the
//   expected treatment: that checks the rate the site's engine applies is the one the asset pages apply.
// The expected holding period ("months") is read from the site, not typed here: capital-gain-type-finder's TB.gainType
// for every asset it knows; for digital gold the gold calculator's own note ("generally treated like physical gold");
// for an SGB sold on the exchange the months in the sovereign-gold-bonds-at-maturity guide ("at 12.5% once held over
// 12 months"); for listed bonds the rule at the top of static/t/cgi-core.js ("other listed securities are long-term
// after 12 months"), and the analyser's own row for a GOI bond. 0 months: slab rate however long (debt funds from 1
// April 2023). Rates come from TB.tax.SPECIAL (ltcg112, ltcg112a, stcg111a) and TB.tax.compute.
// Each asset is sold on 20 October 2026 for ₹4 lakh, bought for ₹1 lakh on four dates: exactly 12 months before
// (short-term everywhere), 12 months and a day, exactly 24 months, and 24 months and a day (long-term everywhere but
// debt funds from 1 April 2023). Debt funds also on 1 April 2023 (still slab) and 31 March 2023 (old rules).
// Incomes: three levels, from static/tax.js (the new-regime rebate limit less ₹2 lakh, plus ₹8 lakh) and ₹60 lakh
// (surcharge). For each asset and page: the long-term / short-term call matches at every buy date, and the tax the
// gain adds matches the reference worked out from TB.tax.compute at every income.
// Sovereign Gold Bonds at maturity: the gold calculator's "held from issue to maturity" is ₹0 tax at every income
// (sold in 2026-27 and in 2025-26), its early RBI redemption and bought-on-exchange cases are taxed from 1 April 2026;
// Ask's gold answer, the income heads finder and the SGB guide all call the maturity gain tax-free.
// Text: Ask, the income heads finder and the SGB guide give the same months and rate as the calculators.
// Known bugs are reported as SKIP with a FIXME and don't fail the run (pattern of tests/regime_crosscheck.js); once
// fixed, the test says so and the FIXME entry should be removed.
//   node taxbachat/_src/tests/other_cg_crosscheck.js [-v]     (build first)
const { chromium } = require("playwright");
const serve = require("./serve");

const TODAY = new Date("2026-12-22T12:00:00+05:30");   // tax year 2026-27, whatever the real clock or TB_TODAY says
const SURCH = 6000000;
const SD = "2026-10-20", COST = 100000, GAIN = 300000;
const BUYS = { "12m": "2025-10-20", "12m+1d": "2025-10-19", "24m": "2024-10-20", "24m+1d": "2024-10-19" };
const DEBT_BUYS = { "from 1 Apr 2023": "2023-04-01" }, OLD_BUYS = { "before 1 Apr 2023": "2023-03-31" };
const ASSETS = {
  phys: ["Physical gold", BUYS], dig: ["Digital gold", BUYS], getf: ["Gold ETF", BUYS], gfof: ["Gold fund of funds", BUYS],
  sgbx: ["SGB sold on the exchange", BUYS], debtN: ["Debt fund bought from 1 April 2023", Object.assign({}, BUYS, DEBT_BUYS)],
  debtO: ["Debt fund bought before 1 April 2023", OLD_BUYS], bondG: ["Listed government bond", BUYS], bondC: ["Listed corporate NCD", BUYS],
  bondB: ["Listed corporate bond", BUYS],
  unl: ["Unlisted shares", BUYS], frn: ["Foreign shares", BUYS], reit: ["Listed REIT units", BUYS]
};

// Known bugs: check key -> note. The check still runs; a pass prints "FIXED?" so the entry can go.
const FIXME = {
  "tax|bondC|capital-gains-statement-analyser/":
    "FIXME: the analyser's own guess reads a listed company NCD (\"Kaveri Cement Ltd 8.25% NCD 2029\", ISIN INE123A07015: the 07 " +
    "marks a debenture, not a share) as shares or an equity fund, by the \"Ltd\" in its name, so a short-term gain pays 20% (111A) " +
    "instead of slab and a long-term one gets the ₹1.25 lakh 112A exemption. ₹3 lakh gain held 12 months: ₹1,04,000 at ₹10 lakh " +
    "income (wanted ₹78,000), ₹62,400 at ₹20 lakh (wanted ₹78,000), ₹68,640 at ₹60 lakh (wanted ₹1,02,960); Fix in auto() in static/t/cgi-core.js (an INE…07/08 ISIN is a debenture: othL).",
  "holding period|bondB|capital-gains-statement-analyser/":
    "FIXME: a listed corporate bond row (\"Tapti Power Ltd 7.9% Secured Bond 2029\", ISIN INE456B07023) is read as a debt fund " +
    "by the word \"Bond\" (K_DEBT in static/t/cgi-core.js), and bought from 1 April 2023 it is then slab-rate whatever the holding " +
    "(st76). The analyser's own rule (\"other listed securities are long-term after 12 months\"; section 50AA/76 covers unlisted " +
    "bonds and market-linked debentures) makes it long-term after 12 months: held 12 months and a day, 24 months, 24 months and a " +
    "day it says short-term.",
  "tax|bondB|capital-gains-statement-analyser/":
    "FIXME: the same listed bond read as a debt fund (see the holding-period entry): ₹3 lakh gain held 12 months and a day pays " +
    "slab, ₹78,000 at ₹20 lakh income (wanted ₹39,000 at 12.5%) and ₹1,02,960 at ₹60 lakh (wanted ₹42,900); at ₹10 lakh ₹78,000 " +
    "(wanted ₹80,600: the gain takes the income over the rebate limit either way, and slab tax on it happens to be less)."
};

const HELP = `
  window.__R = function (slug, inp) {
    var F = document.getElementById("tf");
    if (F && TB.T.setRows) TB.T.setRows(inp);
    var v = F ? TB.T.read(F) : { _given: {} };
    Object.keys(inp).forEach(function (k) { v[k] = inp[k]; v._given[k] = inp[k] !== "" && inp[k] != null; });
    return TB.calc[slug](v);
  };
`;
// Each takes a list of scenarios {a (asset), bd, sd, inc, cost, sale} and returns {lt (1/0, or null if the page doesn't
// say), tax (the tax the gain adds, or null), why} or null where the page doesn't take that asset.
const PAGES = {
  "gold-tax-calculator/": (sc) => sc.map((s) => {
    const k = { phys: "phys", dig: "dig", getf: "etf", gfof: "mf", sgbx: "sgbx" }[s.a];
    if (!k) return null;
    const r = __R("gold-tax-calculator", { kind: k, bdate: s.bd, cost: s.cost, sdate: s.sd, proceeds: s.sale, other: s.inc, salary: 0, regime: "new", gst: 0, mkg: 0, scost: 0, intr: 0 });
    return r.empty ? { lt: null, tax: null, why: r.emptySub } : { lt: r.n.lt, tax: r.n.tax };
  }),
  "mutual-fund-tax-calculator/": (sc) => sc.map((s) => {
    const ty = { getf: "etf", gfof: "other", debtN: "debt", debtO: "debt" }[s.a];
    if (!ty) return null;
    const r = __R("mutual-fund-tax-calculator", { inc: s.inc, regime: "new", ty_1: ty, bd_1: s.bd, sd_1: s.sd, ci_1: s.cost, rv_1: s.sale });
    return r.empty ? { lt: null, tax: null, why: r.emptySub } : { lt: r.n.long1, tax: r.n.tax };
  }),
  "share-capital-gains-calculator/": (sc) => sc.map((s) => {
    if (s.a !== "unl") return null;
    const r = __R("share-capital-gains-calculator", { inc: s.inc, regime: "new", ty_1: "unlisted", bd_1: s.bd, sd_1: s.sd, qt_1: 1, bp_1: s.cost, sp_1: s.sale });
    return r.empty ? { lt: null, tax: null, why: r.emptySub } : { lt: r.n.long1, tax: r.n.tax };
  }),
  "esop-tax-calculator/": (sc) => sc.map((s) => {
    const l = { unl: "un", frn: "fo" }[s.a];
    if (!l) return null;   // no perquisite: exercise price = value on the exercise date = the cost
    const r = __R("esop-tax-calculator", { shares: 1, exp: s.cost, fmv: s.cost, exd: s.bd, sd: s.sd, sp: s.sale, list: l, other: s.inc, salary: 0, regime: "new" });
    return r.empty ? { lt: null, tax: null, why: r.emptySub } : { lt: r.n.lt, tax: r.n.taxSale };
  }),
  "foreign-shares-tax-calculator/": (sc) => sc.map((s) => {
    if (s.a !== "frn") return null;   // one share at $1,000 → $4,000, ₹100 a dollar on both dates
    const r = __R("foreign-shares-tax-calculator", { n: 1, bp: s.cost / 100, br: 100, sp: s.sale / 100, sr: 100, bd: s.bd, sd: s.sd, dv: 0, dt: 0, lrs: 0, prior: 0,
      bfee: 0, sfee: 0, purpose: "inv", other: s.inc, salary: 0, regime: "new" });
    return r.empty ? { lt: null, tax: null, why: r.emptySub } : { lt: r.n.lt, tax: r.n.taxGain };
  }),
  "capital-gain-type-finder/": (sc) => sc.map((s) => {
    const k = { phys: "gold", getf: "getf", gfof: "gmf", debtN: "debt", debtO: "debt", unl: "unl", frn: "frn", reit: "eqf" }[s.a];
    if (!k) return null;
    const r = TB.gainType({ kind: k, bd: s.bd, sd: s.sd });
    return { lt: r.long == null ? null : r.long ? 1 : 0, tax: null, months: r.months };
  }),
  // One CSV row per sale; the type is the analyser's own guess from the name and ISIN, except unlisted and foreign
  // shares, where the person picks "Other, unlisted" for every row (cgi_def), as the page asks them to.
  "capital-gains-statement-analyser/": (sc) => sc.map((s) => {
    const R = {
      getf: ["Nippon India ETF Gold BeES", "INF204KB17I5"], gfof: ["Sample Gold Fund of Funds - Direct Plan - Growth", "INF0XA101GF1"],
      sgbx: ["Sovereign Gold Bond 2.50% 2028 Series VI", "IN0020200245"], debtN: ["Sample Corporate Bond Fund - Direct Plan - Growth", "INF0XA109CB2"],
      debtO: ["Sample Corporate Bond Fund - Direct Plan - Growth", "INF0XA109CB2"], bondG: ["GOI 7.18% 2033", "IN0020230085"],
      bondC: ["Kaveri Cement Ltd 8.25% NCD 2029", "INE123A07015"], bondB: ["Tapti Power Ltd 7.9% Secured Bond 2029", "INE456B07023"], unl: ["Sahyadri Agro Pvt Ltd", "INE999Z01011", "othU"],
      frn: ["Apple Inc", "US0378331005", "othU"], reit: ["Embassy Office Parks REIT", "INE041025011"]
    }[s.a];
    if (!R) return null;
    const d = (x) => x.slice(8) + "-" + x.slice(5, 7) + "-" + x.slice(0, 4);
    const csv = ["Symbol,ISIN,Qty,Buy Date,Buy Value,Sell Date,Sell Value,Charges", R[0] + "," + R[1] + ",1," + d(s.bd) + "," + s.cost + "," + d(s.sd) + "," + s.sale + ",0"].join("\n");
    const inp = { cgi_csv: csv, salary: 0, other: s.inc, regime: "new" };
    if (R[2]) inp.cgi_def = R[2];
    const r = __R("capital-gains-statement-analyser", inp);
    if (r.empty) return { lt: null, tax: null, why: r.emptySub };
    const a = TB.cgi.auto(R[0], R[1]), why = "read as " + (R[2] || a.t) + (R[2] ? " (chosen)" : " (" + a.why + (r.n.guess ? ", a guess" : "") + ")");
    if (r.n.sales !== 1 || r.n.out) return { lt: null, tax: null, why: why + "; read " + r.n.sales + " sales, " + r.n.out + " left out" };
    return { lt: (r.n.lt112 || r.n.lt125) ? 1 : 0, tax: r.n.onGains, why: why };
  })
};

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ serviceWorkers: "block" });
  await ctx.clock.setFixedTime(TODAY);
  await ctx.route((u) => !u.href.startsWith(base.replace(/taxbachat\/$/, "")), (r) => r.abort());   // no network
  const errs = [];
  const open = async (rel) => {
    const p = await ctx.newPage();
    p.on("pageerror", (e) => errs.push(rel + ": " + e.message));
    const r = await p.goto(base + rel, { waitUntil: "load" });
    if (!r || r.status() !== 200) throw new Error(rel + " didn't load");
    await p.waitForTimeout(150);
    await p.evaluate(HELP);
    return p;
  };
  const results = [];
  const check = (key, ok, detail) => results.push({ key, ok: !!ok, detail });
  const inr = (n) => (typeof n === "number" ? (n < 0 ? "−₹" : "₹") + Math.abs(n).toLocaleString("en-IN") : String(n));
  const addMonths = (iso, n) => {   // the same day n months on; a shorter month gives its last day (as the pages do)
    const y = +iso.slice(0, 4), m0 = +iso.slice(5, 7) - 1 + n, d = +iso.slice(8, 10), Y = y + Math.floor(m0 / 12), M = ((m0 % 12) + 12) % 12;
    const last = new Date(Date.UTC(Y, M + 1, 0)).getUTCDate();
    return Y + "-" + String(M + 1).padStart(2, "0") + "-" + String(Math.min(d, last)).padStart(2, "0");
  };

  // ---- the site's figures, and the texts that state months and rates
  let K, TXT;
  {
    const p = await open("capital-gain-type-finder/");
    K = await p.evaluate(() => {
      const r = {}; TB.tax.SPECIAL.forEach((s) => { r[s.key] = s.rate; });
      return { sp: r, upto: TB.tax.rebateFor(TB.tax.YEAR).upto, pct: TB.T.pct(r.ltcg112, 1) };
    });
    await p.close();
  }
  const INCOMES = [K.upto - 200000, K.upto + 800000, SURCH];
  {
    const T = {};
    let p = await open("ask/");
    T.ask = await p.evaluate(() => { const o = {}; (JSON.parse(document.getElementById("tb-data").textContent).qa || []).forEach((q) => { o[q.id] = q.a; }); return o; });
    await p.close();
    p = await open("income-heads-finder/");
    T.heads = await p.evaluate(() => { return TB.fguide.items(); });
    await p.close();
    p = await open("sovereign-gold-bonds-at-maturity/");
    T.sgb = await p.evaluate(() => document.querySelector("main").innerText.replace(/\s+/g, " "));
    await p.close();
    TXT = T;
  }
  const sgbM = /exchange is a capital gain, at ([\d.]+%) once held over (\d+) months/.exec(TXT.sgb);
  check("text|SGB guide states the exchange-sale rule", !!sgbM, "no \"at 12.5% once held over N months\" in the sovereign-gold-bonds-at-maturity guide");

  // ---- expected treatment of each asset: months (0 = slab whatever the holding), and the rate keys
  // reference months for the type finder's assets; the rest as the header explains
  const EXP = {};
  {
    const p = await open("capital-gain-type-finder/");
    const gt = await p.evaluate(() => ({ gold: TB.gainType({ kind: "gold", bd: "2024-01-01", sd: "2026-10-20" }).months, getf: TB.gainType({ kind: "getf", bd: "2024-01-01", sd: "2026-10-20" }).months,
      gmf: TB.gainType({ kind: "gmf", bd: "2024-01-01", sd: "2026-10-20" }).months, debtN: TB.gainType({ kind: "debt", bd: "2024-01-01", sd: "2026-10-20" }).months,
      debtO: TB.gainType({ kind: "debt", bd: "2023-03-31", sd: "2026-10-20" }).months, unl: TB.gainType({ kind: "unl", bd: "2024-01-01", sd: "2026-10-20" }).months,
      frn: TB.gainType({ kind: "frn", bd: "2024-01-01", sd: "2026-10-20" }).months, eqf: TB.gainType({ kind: "eqf", bd: "2024-01-01", sd: "2026-10-20" }).months} ));
    await p.close();
    const a = await open("capital-gains-statement-analyser/");
    const gov = await a.evaluate(() => TB.cgi.auto("GOI 7.18% 2033", "IN0020230085").t);
    await a.close();
    check("analyser reads a GOI bond as a listed security|", gov === "othL", "TB.cgi.auto gives " + gov + " for a GOI bond (IN0 ISIN), wanted othL");
    const sl = ["ltcg112", "other"], eq = ["ltcg112a", "stcg111a"];
    Object.assign(EXP, {
      phys: [gt.gold, sl], dig: [gt.gold, sl], getf: [gt.getf, sl], gfof: [gt.gmf, sl], sgbx: [sgbM ? +sgbM[2] : 12, sl],
      debtN: [gt.debtN, sl], debtO: [gt.debtO, sl], bondG: [12, sl], bondC: [12, sl], bondB: [12, sl], unl: [gt.unl, sl], frn: [gt.frn, sl], reit: [gt.eqf, eq]
    });
  }

  // ---- scenarios, and the reference tax from TB.tax.compute
  const scen = [];
  for (const [a, [, buys]] of Object.entries(ASSETS))
    for (const [hold, bd] of Object.entries(buys)) for (const inc of INCOMES) {
      const m = EXP[a][0], lt = m === 0 ? 0 : SD > addMonths(bd, m) ? 1 : 0;
      scen.push({ a, hold, bd, sd: SD, inc, cost: COST, sale: COST + GAIN, lt, key: lt ? EXP[a][1][0] : EXP[a][1][1] });
    }
  {
    const p = await open("income-tax-calculator/");
    const ref = await p.evaluate((sc) => sc.map((s) => {
      const b = { regime: "new", salary: 0, other: s.inc }, w = Object.assign({}, b);
      if (s.key === "other") w.other += s.gain; else w[s.key] = s.gain;
      return TB.tax.compute(w).total - TB.tax.compute(b).total;
    }), scen.map((s) => ({ inc: s.inc, key: s.key, gain: GAIN })));
    ref.forEach((t, i) => { scen[i].ref = t; });
    // the income tax calculator given the expected treatment: ltcg112 / stcgslab, or ltcg112a / stcg111a
    const itc = await p.evaluate((sc) => sc.map((s) => {
      const f = { other: "stcgslab", ltcg112: "ltcg112", ltcg112a: "ltcg112a", stcg111a: "stcg111a" }[s.key];
      const run = (g) => { const inp = { oth: s.inc, regime: "new", ltcg112: 0, stcgslab: 0, ltcg112a: 0, stcg111a: 0 }; inp[f] = g; const r = __R("income-tax-calculator", inp); return r.empty ? 0 : r.n.newTax; };
      return { lt: null, tax: run(s.gain) - run(0) };
    }), scen.map((s) => ({ inc: s.inc, key: s.key, gain: GAIN })));
    await p.close();
    scen.forEach((s, i) => { s.got = { "income-tax-calculator/": itc[i] }; });
  }
  // the reference, checked once against the rates: at the middle income (no rebate, no surcharge) a long-term gain
  // pays its rate plus cess
  for (const s of scen.filter((x) => x.inc === INCOMES[1] && x.lt && x.key === "ltcg112"))
    check("reference from the rates|" + s.a + "|" + s.hold, s.ref === Math.round(GAIN * K.sp.ltcg112 * 1.04), inr(s.inc) + " income, " + ASSETS[s.a][0] + ", " + s.hold + ": " + inr(s.ref) + ", wanted " + inr(Math.round(GAIN * K.sp.ltcg112 * 1.04)));

  for (const [rel, fn] of Object.entries(PAGES)) {
    const p = await open(rel);
    let got;
    try { got = await p.evaluate(`(${fn})(${JSON.stringify(scen.map((s) => ({ a: s.a, bd: s.bd, sd: s.sd, inc: s.inc, cost: s.cost, sale: s.sale })))})`); }
    catch (e) { errs.push(rel + ": " + e.message.split("\n")[0]); got = scen.map(() => null); }
    got.forEach((g, i) => { if (g) scen[i].got[rel] = g; });
    await p.close();
  }

  // ---- 1. per asset and page: the long-term call at every buy date, the tax at every buy date and income
  const table = [];
  for (const a of Object.keys(ASSETS)) {
    const S = scen.filter((s) => s.a === a), pages = new Set();
    S.forEach((s) => Object.keys(s.got).forEach((r) => pages.add(r)));
    table.push(ASSETS[a][0] + " (" + (EXP[a][0] ? "long-term after " + EXP[a][0] + " months" : "slab rate whatever the holding") + "): " + [...pages].map((r) => r.replace(/\/$/, "")).join(", "));
    for (const rel of pages) {
      const ltBad = [], taxBad = [], notes = new Set();
      for (const s of S) {
        const g = s.got[rel];
        if (!g) continue;
        if (g.why) notes.add(g.why);
        if (g.lt != null && g.lt !== s.lt && s.inc === INCOMES[0]) ltBad.push(s.hold + " (bought " + s.bd + "): " + (g.lt ? "long" : "short") + "-term, wanted " + (s.lt ? "long" : "short") + "-term");
        if (g.lt == null && g.tax == null) taxBad.push(s.hold + " at " + inr(s.inc) + ": no result (" + g.why + ")");
        else if (g.tax != null && g.tax !== s.ref) taxBad.push(s.hold + " at " + inr(s.inc) + ": " + inr(g.tax) + ", wanted " + inr(s.ref));
      }
      const why = notes.size ? " [" + [...notes].join("; ") + "]" : "";
      if (rel !== "income-tax-calculator/") check("holding period|" + a + "|" + rel, !ltBad.length, ASSETS[a][0] + " on " + rel + why + ": " + ltBad.join("; "));
      check("tax|" + a + "|" + rel, !taxBad.length, ASSETS[a][0] + " on " + rel + why + ", " + taxBad.length + " wrong, first " + taxBad.slice(0, 4).join("; "));
      if (rel === "capital-gain-type-finder/") {
        const mBad = S.filter((s) => s.got[rel] && s.got[rel].months !== EXP[a][0] && !(EXP[a][0] === 0 && s.bd < "2023-04-01"));
        if (a !== "debtO") check("months|" + a + "|" + rel, !mBad.length, ASSETS[a][0] + ": the type finder says " + (mBad[0] && mBad[0].got[rel].months) + " months, wanted " + EXP[a][0]);
      }
    }
  }

  // ---- 2. Sovereign Gold Bonds at maturity: exempt; early redemption and exchange-bought bonds taxed from 1 April 2026
  {
    const p = await open("gold-tax-calculator/");
    const g = await p.evaluate((x) => x.map((s) => {
      const r = __R("gold-tax-calculator", { kind: s.k, bdate: s.bd, cost: 100000, sdate: s.sd, proceeds: 400000, other: s.inc, salary: 0, regime: "new", gst: 0, mkg: 0, scost: 0, intr: 0 });
      return r.empty ? null : { tax: r.n.tax, exempt: r.n.exempt, verdict: r.verdict };
    }), [].concat(...INCOMES.map((inc) => [
      { k: "sgbm", bd: "2018-10-20", sd: SD, inc }, { k: "sgbm", bd: "2017-11-13", sd: "2026-03-10", inc },
      { k: "sgbr", bd: "2021-10-20", sd: SD, inc }, { k: "sgbb", bd: "2021-10-20", sd: SD, inc }])));
    await p.close();
    const ltRef = {};
    for (const inc of INCOMES) ltRef[inc] = scen.find((s) => s.a === "sgbx" && s.inc === inc && s.lt).ref;
    INCOMES.forEach((inc, j) => {
      const [m26, m25, r, b] = g.slice(j * 4, j * 4 + 4);
      check("SGB at maturity exempt|gold-tax-calculator|" + inr(inc), m26 && m26.tax === 0 && m26.exempt === 1 && /^Tax-free/.test(m26.verdict), inr(inc) + ": " + JSON.stringify(m26));
      check("SGB at maturity exempt, 2025-26|gold-tax-calculator|" + inr(inc), m25 && m25.tax === 0 && m25.exempt === 1, inr(inc) + ": " + JSON.stringify(m25));
      check("SGB redeemed early taxed from 2026-27|gold-tax-calculator|" + inr(inc), r && !r.exempt && r.tax === ltRef[inc], inr(inc) + ": " + JSON.stringify(r) + ", wanted " + inr(ltRef[inc]));
      check("SGB bought on exchange, redeemed, taxed from 2026-27|gold-tax-calculator|" + inr(inc), b && !b.exempt && b.tax === ltRef[inc], inr(inc) + ": " + JSON.stringify(b) + ", wanted " + inr(ltRef[inc]));
    });
    const ag = TXT.ask.gold || "", hs = TXT.heads.sgbred || {};
    check("SGB at maturity exempt|ask", /Sovereign Gold Bond[’']s gain at maturity is tax-free/.test(ag), "Ask's gold answer: " + ag);
    check("SGB at maturity exempt|income-heads-finder", (hs.h || []).includes("ex") && /tax-free/i.test(hs.tl || ""), "sgbred: " + JSON.stringify(hs));
    check("SGB at maturity exempt|sovereign-gold-bonds-at-maturity", /redeems a Sovereign Gold Bond at maturity is tax-free/.test(TXT.sgb), "the guide's lead doesn't say the maturity gain is tax-free");
  }

  // ---- 3. the months and rates the texts state match the calculators
  {
    const pc = K.pct, a = TXT.ask, h = TXT.heads;
    const tx = [
      ["ask|gold", a.gold, new RegExp("Physical gold held over " + EXP.phys[0] + " months is long-term \\(" + pc.replace(".", "\\.") + "\\)")],
      ["ask|mf-tax", a["mf-tax"], new RegExp("bought from April 2023 are taxed at your slab rate however long you hold them; older units pay " + pc.replace(".", "\\.") + " after " + EXP.debtO[0] + " months")],
      ["ask|esop-rsu", a["esop-rsu"], new RegExp("\\(" + EXP.frn[0] + " for foreign or unlisted")],
      ["income-heads-finder|gold", (h.gold || {}).why, new RegExp("Physical gold held over " + EXP.phys[0] + " months gives a long-term gain at " + pc.replace(".", "\\."))],
      ["income-heads-finder|mfdebt", (h.mfdebt || {}).why, new RegExp("from 1 April 2023 are taxed at your slab rate however long you hold them\\. Older units pay " + pc.replace(".", "\\.") + " after " + EXP.debtO[0] + " months")],
      ["income-heads-finder|unlisted", (h.unlisted || {}).why, new RegExp("unlisted and foreign shares are long-term after " + EXP.unl[0] + " months, at " + pc.replace(".", "\\."))],
      ["sovereign-gold-bonds-at-maturity|exchange sale", sgbM ? sgbM[1] : "", new RegExp("^" + pc.replace(".", "\\.") + "$")]
    ];
    if (EXP.unl[0] !== EXP.frn[0]) check("text|unlisted and foreign shares share one period", false, "unlisted " + EXP.unl[0] + ", foreign " + EXP.frn[0] + " months, but the texts give one figure for both");
    for (const [k, t, re] of tx) check("text|" + k, re.test(t || ""), k + " says: " + t);
  }

  await browser.close(); srv.close();
  errs.forEach((e) => console.log("FAIL script error: " + e));
  let fails = errs.length, skipped = 0;
  const seen = new Set();
  for (const r of results) {
    const fx = FIXME[r.key];
    if (fx) {
      seen.add(r.key);
      if (!r.ok) { skipped++; console.log("SKIP " + r.key.replace(/\|/g, " / ") + "\n     " + fx + "\n     now: " + r.detail); }
      else console.log("FIXED? " + r.key.replace(/\|/g, " / ") + "\n     " + fx + "\n     It passes now: remove its FIXME entry in tests/other_cg_crosscheck.js.");
    } else if (!r.ok) { fails++; console.log("FAIL " + r.key.replace(/\|/g, " / ") + ": " + r.detail); }
  }
  Object.keys(FIXME).filter((k) => !seen.has(k)).forEach((k) => console.log("FIXME entry matches no check (remove it): " + k));
  if (process.argv.includes("-v")) {
    console.log("\nIncomes " + INCOMES.map(inr).join(", ") + "; gain " + inr(GAIN) + " sold " + SD + "; " + K.pct + " long-term (ltcg112)");
    console.log("  " + table.join("\n  "));
  }
  console.log(`other capital gains cross-check: ${Object.keys(ASSETS).length} assets, ${scen.length} scenarios, ` +
    `${Object.keys(PAGES).length + 1} pages; ${results.length} checks, ${fails} failed, ${skipped} known-bug checks skipped (FIXME above)`);
  process.exit(fails ? 1 : 0);
})();
