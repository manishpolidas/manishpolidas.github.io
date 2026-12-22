// Crypto (VDA), intraday and F&O give the same tax, the same loss treatment and the same audit and TDS answers on every
// page that works them out, tax year 2026-27. "Tax on X" is what X adds to the year's tax (tax with it less tax
// without it), so pages that show a total and pages that show only the extra can be compared.
//   crypto-tax-calculator             one sale per gain (n.vdaTax), 1% TDS on sales (n.tds)
//   income-tax-calculator             vda; biz (a trading profit is business income at slab rates) (n.newTax / n.oldTax)
//   advance-tax-calculator            "work it out from my income": vda; biz (n.net, no TDS)
//   itr-filing-guide                  vda (n.tax); TB.fguide.itr for the form
//   pro-other-income-plan             oiVda, oiVdaLoss (n.base with less without)
//   ask                               TB.ask.taxFor on "crypto": alone only (Ask's crypto sum takes no other income)
//   intraday-tax-calculator           win / lose, fno; bfs / bfb; the audit test; advance tax (n.extra, n.total, ...)
//   fo-tax-calculator                 fprof / floss, intra; the same (n.extra, n.total, ...)
//   capital-gains-statement-analyser  a broker CSV with same-day buys and sells, read as intraday (n.onGains, n.cfSP)
//   loss-carry-forward-register       TB.lossCF: which heads a speculative or business loss may reduce, and for how long
//   tax-audit-checker                 kind "fo": the turnover limits and the presumptive rule (n.audit, n.limit)
//   tds-rate-finder                   the crypto row (194S, now 393(1) item 8(vi)): rate and limit (n.tds)
// Pages left out, by design: itr-filing-guide for trading (it covers ITR-1 and ITR-2 only, so no business income);
// Ask for trading (its gains sum leaves intraday and F&O questions out; it links to the calculators); the statement analyser
// for F&O (it lists F&O rows and leaves them out of the tax, pointing to the F&O calculator) and for crypto (not in a
// broker's capital gains file); pages that take only a net figure (income-tax, advance-tax, ITR guide) for losses.
// Differences by design, not checked as failures:
//   - The crypto page's 1% TDS estimate lets you pick the ₹10,000 or ₹50,000 yearly limit; the TDS rate finder works on
//     ₹10,000 and names ₹50,000 in words (checked: both limits give the same TDS, and the words are there).
//   - In the new regime a VDA gain that lifts total income over the rebate limit also costs part of the rebate on the
//     slab tax (TB.tax.compute's marginal relief), so at the rebate-zone income it adds more than the flat 30% + cess.
//     Every page uses the same engine and agrees; only the flat-rate check is skipped there.
//   - The register (TB.lossCF) sets a current business loss off in a fixed order of heads; the F&O page tries every order
//     of interest, short-term and long-term gains and keeps the cheapest. The amounts compared here (against intraday
//     profit, other income, carried forward) don't depend on it; with capital gains as well the heads could differ.
//   - Trading pages' turnover is the profit plus the loss typed (or each trade's, signs ignored); the checker takes the
//     turnover as typed. They are compared on the same figure.
// How the inputs are aligned: other income is slab income with no standard deduction (interest, so a business loss
// may be set off against it; pages that only take a salary get salary = income + the regime's standard deduction from
// TB.tax.L), resident, age 35, no deductions unless a check says so.
// Checks:
//   1. VDA: gains of ₹50,000, ₹3 lakh and ₹10 lakh at ₹0, a rebate-zone income, a plain income and a surcharge income,
//      both regimes: every page agrees. At ₹0 and the plain income (and the rebate-zone income in the old regime,
//      where no rebate applies) the tax is the gain × the VDA rate in TB.tax.SPECIAL × (1 + cess): no basic exemption,
//      no rebate, no slab. A loss on another sale changes nothing (crypto, pro plan); a fee on selling changes nothing
//      and a fee on buying is cost; old-regime deductions don't reduce it (crypto, income-tax, advance-tax).
//   2. 1% TDS: the crypto page's estimate equals the TDS rate finder at the ₹10,000 limit, either side of it, and the
//      rate is the finder's own.
//   3. Intraday and F&O profits of ₹1 lakh and ₹5 lakh at three incomes and both regimes: intraday, F&O,
//      income-tax (biz), advance-tax (biz) and the statement analyser (intraday) agree, and equal the slab tax on the
//      extra income from TB.tax.compute.
//   4. Losses: an intraday loss saves nothing and carries forward (intraday, analyser, register); an F&O loss comes off
//      other income but never salary (F&O, register); intraday and F&O together give the same total on both trading
//      pages and the register sets off the same amounts; earlier losses (speculative only against intraday; business
//      against both) are used the same way; the carry-forward years shown match the register's.
//   5. Audit: turnover at and over the limits (with and without cash), and the presumptive rule, on both trading pages
//      and the tax audit checker.
//   6. Advance tax and the form: the trading pages' advance tax equals the advance-tax calculator's; a senior with
//      trading income still pays it on both; ITR-3 for trading and ITR-2 (not 1) for crypto everywhere it is said.
// Known bugs are reported as SKIP with a FIXME and don't fail the run (pattern of tests/regime_crosscheck.js); once
// fixed, the test says so and the FIXME entry should be removed.
//   node taxbachat/_src/tests/trading_crosscheck.js [-v]     (build first)
const { chromium } = require("playwright");
const serve = require("./serve");

const TODAY = new Date("2026-12-22T12:00:00+05:30");   // tax year 2026-27, whatever the real clock or TB_TODAY says
const SURCH = 6000000;                                  // an income with surcharge (over the ₹50 lakh line)
let MAIN, REB;                                          // set from tax.js once a page is open

// Known bugs: check key -> note. The check still runs; a pass prints "FIXED?" so the entry can go.
const FIXME = {
  // Same facts, two answers. A trader with ₹1.5 crore of F&O turnover, ₹3 lakh profit (2%, under 6%), ₹20 lakh other
  // income and no presumptive income in the last five years: the F&O and intraday pages (TB.trade.audit in
  // trade-lib.js) say "Tax audit: Not needed", applying the rule only to someone who left presumptive tax; the tax audit
  // checker (biz-audit.js, section 58(3) of the 2025 Act) says level 1, "probably needed", reading the new Act as
  // dropping that condition. One reading should be picked and used on all three pages (or the trading pages should
  // at least say the checker's caveat).
  "audit, profit under 6%, presumptive never used|tax-audit-checker vs trading pages":
    "F&O and intraday pages: no audit; tax-audit-checker: probably (level 1), for ₹1.5 crore turnover and 2% profit with no presumptive history"
};

const HELP = `
  window.__R = function (slug, inp) {
    var F = document.getElementById("tf");
    if (F && TB.T.setRows) TB.T.setRows(inp);
    var v = F ? TB.T.read(F) : { _given: {} };
    Object.keys(inp).forEach(function (k) { v[k] = inp[k]; v._given[k] = inp[k] !== "" && inp[k] != null; });
    return TB.calc[slug](v);
  };
  // Only the page's own tool is on TB.calc: a sum for another page gives null, and both pages' answers are merged.
  window.__RN = function (slug, inp) { return TB.calc[slug] ? __R(slug, inp).n : null; };
  window.__N = function (slug, inp, key) { var r = __R(slug, inp); return r.empty ? 0 : r.n[key]; };
  window.__STD = function (rg) { return rg === "old" ? TB.tax.L.stdOld : TB.tax.L.stdNew; };
`;

// ---- 1. VDA: each takes scenarios {inc, rg, g} and returns the tax the gain adds, or null where the page can't take it.
const VDA = {
  "crypto-tax-calculator/": (sc) => sc.map((s) => {
    const r = __R("crypto-tax-calculator", { buy_1: 100000, sell_1: 100000 + s.g, other: s.inc, salary: 0, regime: s.rg, age: 35, ded: 0 });
    return r.empty ? null : r.n.vdaTax;
  }),
  "income-tax-calculator/": (sc) => sc.map((s) => {
    const k = s.rg === "old" ? "oldTax" : "newTax", run = (g) => __N("income-tax-calculator", { oth: s.inc, regime: s.rg, age: 35, vda: g }, k);
    return run(s.g) - run(0);
  }),
  "advance-tax-calculator/": (sc) => sc.map((s) => {
    const run = (g) => __N("advance-tax-calculator", { how: "inc", other: s.inc, regime: s.rg, res: "res", age: 35, tds: 0, vda: g }, "net");
    return run(s.g) - run(0);
  }),
  "itr-filing-guide/": (sc) => sc.map((s) => {
    const run = (g) => __N("itr-filing-guide", { res: "res", oth: s.inc, regime: s.rg, age: 35, vda: g }, "tax");
    return run(s.g) - run(0);
  }),
  "pro-other-income-plan/": (sc) => sc.map((s) => {
    const run = (g) => __R("pro-other-income-plan", { gross: s.inc + __STD(s.rg), regime: s.rg, age: 35, oiVda: g });
    const a = run(s.g), b = run(0);
    return a.empty || b.empty ? null : a.n.base - b.n.base;
  }),
  "ask/": (sc) => sc.map((s) => (s.inc || s.rg !== "new" ? null : TB.ask.taxFor({ gain: s.g, amounts: [] }, "tax on crypto gain of " + s.g).total))
};

// ---- 3. trading profit: scenarios {inc, rg, p, kind ("spec" intraday | "biz" F&O)}; the tax the profit adds.
const TRADE = {
  "intraday-tax-calculator/": (sc) => sc.map((s) => (s.kind !== "spec" ? null :
    __R("intraday-tax-calculator", { win: s.p, other: s.inc, salary: 0, regime: s.rg, age: 35 }).n.extra)),
  "fo-tax-calculator/": (sc) => sc.map((s) => (s.kind !== "biz" ? null :
    __R("fo-tax-calculator", { fprof: s.p, other: s.inc, salary: 0, regime: s.rg, age: 35 }).n.extra)),
  "income-tax-calculator/": (sc) => sc.map((s) => {
    const k = s.rg === "old" ? "oldTax" : "newTax", run = (p) => __N("income-tax-calculator", { oth: s.inc, regime: s.rg, age: 35, biz: p }, k);
    return run(s.p) - run(0);
  }),
  "advance-tax-calculator/": (sc) => sc.map((s) => {
    const run = (p) => __N("advance-tax-calculator", { how: "inc", other: s.inc, regime: s.rg, res: "res", age: 35, tds: 0, biz: p }, "net");
    return run(s.p) - run(0);
  }),
  // One same-day buy and sell of a listed share: read as intraday.
  "capital-gains-statement-analyser/": (sc) => sc.map((s) => {
    if (s.kind !== "spec") return null;
    const csv = ["Symbol,ISIN,Qty,Buy Date,Buy Value,Sell Date,Sell Value,Charges", "Kaveri Cement Ltd,INE123A01016,1,15-07-2026,100,15-07-2026," + (100 + s.p) + ",0"].join("\n");
    const r = __R("capital-gains-statement-analyser", { cgi_csv: csv, salary: 0, other: s.inc, regime: s.rg, age: 35, ded: 0 });
    if (r.empty) return null;
    if (r.n.intra !== s.p) return "read intraday " + r.n.intra + " of " + s.p;
    return r.n.onGains;
  })
};

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ serviceWorkers: "block" });
  await ctx.clock.setFixedTime(TODAY);
  await ctx.route((u) => !u.href.startsWith(base.replace(/taxbachat\/$/, "")), (r) => r.abort());   // no network
  const errs = [], pages = {};
  const open = async (rel) => {
    if (pages[rel]) return pages[rel];
    const p = await ctx.newPage();
    p.on("pageerror", (e) => errs.push(rel + ": " + e.message));
    const r = await p.goto(base + rel, { waitUntil: "load" });
    if (!r || r.status() !== 200) throw new Error(rel + " didn't load");
    await p.waitForTimeout(150);
    await p.evaluate(HELP);
    return (pages[rel] = p);
  };
  const ev = async (rel, fn, arg) => {
    const p = await open(rel);
    try { return await p.evaluate(`(${fn})(${JSON.stringify(arg)})`); }
    catch (e) { errs.push(rel + ": " + e.message.split("\n")[0]); return null; }
  };
  // The same sum on the intraday and the F&O page, each answering for its own tool, merged.
  const merge = (a, b) => a == null ? b : b == null ? a : Array.isArray(a) ? a.map((x, i) => merge(x, b[i])) :
    typeof a === "object" ? Object.fromEntries(Object.keys(a).map((k) => [k, merge(a[k], b[k])])) : a;
  const both = async (fn, arg) => merge(await ev("intraday-tax-calculator/", fn, arg), await ev("fo-tax-calculator/", fn, arg));
  const results = [];   // {key, ok, detail}
  const check = (key, ok, detail) => results.push({ key, ok: !!ok, detail });
  const inr = (n) => (typeof n === "number" ? (n < 0 ? "−₹" : "₹") + Math.abs(n).toLocaleString("en-IN") : String(n));
  const near = (a, b) => typeof a === "number" && typeof b === "number" && Math.abs(a - b) <= 1;

  // ---- the site's own figures
  const K = await ev("crypto-tax-calculator/", () => {
    const r = {}; TB.tax.SPECIAL.forEach((s) => { r[s.key] = s.rate; });
    return { vda: r.vda, cess: TB.tax.L.cess, upto: TB.tax.rebateFor(TB.tax.YEAR).upto, rebOld: TB.tax.L.rebateOld,
      basic: TB.tax.slabsFor("new", 35, true, TB.tax.YEAR)[0].to };
  });
  MAIN = K.upto + 800000; REB = K.upto - 200000;
  if (!(REB > K.basic && REB > K.rebOld && MAIN + 1000000 < 5e6)) throw new Error("income levels out of their zones");
  const INCOMES = [0, REB, MAIN, SURCH], RG = ["new", "old"], c = 1 + K.cess;

  // ================================================================ 1. VDA
  const GAINS = [50000, 300000, 1000000], vsc = [];
  for (const inc of INCOMES) for (const rg of RG) for (const g of GAINS) vsc.push({ inc, rg, g });
  const vgot = {};
  for (const [rel, fn] of Object.entries(VDA)) vgot[rel] = (await ev(rel, fn, vsc)) || vsc.map(() => null);
  const vref = "crypto-tax-calculator/", vtable = [];
  vsc.forEach((s, i) => {
    const want = vgot[vref][i], line = [inr(s.inc) + " " + s.rg + ", VDA gain " + inr(s.g) + ": " + inr(want)];
    for (const rel of Object.keys(VDA)) {
      const v = vgot[rel][i];
      if (v === null || rel === vref) continue;
      line.push(rel.replace(/\/$/, "") + "=" + inr(v));
      check("VDA " + inr(s.g) + "|" + inr(s.inc) + " " + s.rg + "|" + rel, v === want, rel + " says " + inr(v) + ", " + vref + " says " + inr(want));
    }
    vtable.push(line.join("\n      "));
    // Flat rate, no basic exemption, no rebate: at ₹0, at the plain income, and at the rebate-zone income in the old
    // regime (over the old rebate limit). In the new regime at the rebate-zone income a gain that lifts total income
    // over the rebate limit also costs part of the rebate on the slab tax, so there it is checked for agreement only.
    if (s.inc === 0 || s.inc === MAIN || (s.inc === REB && s.rg === "old")) {
      const w = Math.round(s.g * K.vda * c);
      check("VDA flat rate|" + inr(s.g) + "|" + inr(s.inc) + " " + s.rg, near(want, w),
        inr(s.inc) + " " + s.rg + ": " + inr(want) + ", wanted " + inr(w) + " (" + K.vda * 100 + "% + " + K.cess * 100 + "% cess)");
    }
  });
  // Losses, fees and deductions
  {
    const G = 300000, flat = Math.round(G * K.vda * c);
    const cr = await ev("crypto-tax-calculator/", (a) => {
      const run = (x) => __R("crypto-tax-calculator", Object.assign({ other: a.MAIN, salary: 0, regime: "new", age: 35 }, x)).n;
      return {
        alone: run({ buy_1: 100000, sell_1: 100000 + a.G }).vdaTax,
        withLoss: run({ buy_1: 100000, sell_1: 100000 + a.G, buy_2: 200000, sell_2: 100000 }).vdaTax,
        sellFee: run({ buy_1: 100000, sell_1: 100000 + a.G, sfee_1: 5000 }).vdaTax,
        buyFee: run({ buy_1: 100000, sell_1: 100000 + a.G, bfee_1: 5000 }).vdaTax,
        less: run({ buy_1: 100000, sell_1: 100000 + a.G - 5000 }).vdaTax,
        ded: __R("crypto-tax-calculator", { buy_1: 100000, sell_1: 100000 + a.G, other: 0, salary: 0, regime: "old", age: 35, ded: 150000 }).n.vdaTax,
        lossOnly: run({ buy_1: 200000, sell_1: 100000 }).vdaTax
      };
    }, { G, MAIN });
    check("VDA loss not set off|crypto-tax-calculator", cr.withLoss === cr.alone, "gain " + inr(G) + " alone " + inr(cr.alone) + ", with a ₹1 lakh loss on another sale " + inr(cr.withLoss));
    check("VDA loss alone saves nothing|crypto-tax-calculator", cr.lossOnly === 0, "a ₹1 lakh loss only: " + inr(cr.lossOnly));
    check("VDA fee on selling not deducted|crypto-tax-calculator", cr.sellFee === cr.alone, "with a ₹5,000 selling fee " + inr(cr.sellFee) + ", without " + inr(cr.alone));
    check("VDA fee on buying is cost|crypto-tax-calculator", cr.buyFee === cr.less, "with a ₹5,000 buying fee " + inr(cr.buyFee) + ", gain ₹5,000 less " + inr(cr.less));
    check("VDA old-regime deductions don't reduce it|crypto-tax-calculator", near(cr.ded, flat), "₹0 income, old regime, ₹1.5 lakh deductions: " + inr(cr.ded) + ", wanted " + inr(flat));
    const it = await ev("income-tax-calculator/", (a) => __N("income-tax-calculator", { vda: a.G, regime: "old", age: 35, c80: 150000 }, "oldTax"), { G });
    check("VDA old-regime deductions don't reduce it|income-tax-calculator", near(it, flat), "80C ₹1.5 lakh, only a VDA gain: old-regime tax " + inr(it) + ", wanted " + inr(flat));
    const ad = await ev("advance-tax-calculator/", (a) => __N("advance-tax-calculator", { how: "inc", vda: a.G, regime: "old", res: "res", age: 35, tds: 0, ded: 150000 }, "net"), { G });
    check("VDA old-regime deductions don't reduce it|advance-tax-calculator", near(ad, flat), "₹1.5 lakh deductions, only a VDA gain: " + inr(ad) + ", wanted " + inr(flat));
    const pr = await ev("pro-other-income-plan/", (a) => {
      const run = (g, l) => __R("pro-other-income-plan", { gross: a.MAIN + __STD("new"), regime: "new", age: 35, oiVda: g, oiVdaLoss: l }).n.base;
      return { gain: run(a.G, 0) - run(0, 0), loss: run(a.G, 100000) - run(0, 0), lossOnly: run(0, 100000) - run(0, 0) };
    }, { G, MAIN });
    check("VDA loss not set off|pro-other-income-plan", pr.loss === pr.gain && pr.gain === cr.alone, "gain " + inr(G) + ": " + inr(pr.gain) + ", with a ₹1 lakh loss " + inr(pr.loss) + ", crypto page " + inr(cr.alone));
    check("VDA loss alone saves nothing|pro-other-income-plan", pr.lossOnly === 0, "a ₹1 lakh loss only: " + inr(pr.lossOnly));
  }

  // ================================================================ 2. 1% TDS on VDA
  {
    const fin = await ev("tds-rate-finder/", (sells) => {
      const row = TB.T.data().rows.filter((r) => r.id === "crypto")[0];
      return { rate: row.rate, thr: row.thr, tt: row.tt, tds: sells.map((s) => __R("tds-rate-finder", { pay: "crypto", amt: s, prior: 0, pan: "y" }).n.tds) };
    }, [10000, 10001, 50000, 50001, 100000, 2500000]);
    const SELLS = [fin.thr, fin.thr + 1, 50000, 50001, 100000, 2500000];
    const cr = await ev("crypto-tax-calculator/", (a) => {
      const run = (s, thr) => __R("crypto-tax-calculator", { buy_1: s, sell_1: s, other: 0, regime: "new", thr: thr }).n.tds;
      return { at: a.S.map((s) => run(s, a.thr)), hi: a.S.map((s) => run(s, 50000)) };
    }, { S: SELLS, thr: fin.thr });
    check("VDA TDS rate|tds-rate-finder", fin.rate === 0.01, "the finder's crypto rate is " + fin.rate * 100 + "%");
    SELLS.forEach((s, i) => {
      check("VDA TDS at the " + inr(fin.thr) + " limit|sales " + inr(s), cr.at[i] === fin.tds[i] && fin.tds[i] === (s > fin.thr ? Math.round(s * fin.rate) : 0),
        "sales " + inr(s) + ": crypto page " + inr(cr.at[i]) + ", TDS rate finder " + inr(fin.tds[i]));
      check("VDA TDS at the ₹50,000 limit|sales " + inr(s), cr.hi[i] === (s > 50000 ? Math.round(s * fin.rate) : 0), "sales " + inr(s) + ": crypto page " + inr(cr.hi[i]));
    });
    // By design: the finder works on the general ₹10,000 limit and names the ₹50,000 one in words; the crypto page
    // lets you pick. Check the words are there, so the two pages describe the same limits.
    check("VDA TDS ₹50,000 limit named|tds-rate-finder", /50,000/.test(fin.tt), "the finder's crypto row says: " + fin.tt);
  }

  // ================================================================ 3. trading profit
  const PROFITS = [100000, 500000], TINC = [REB, MAIN, SURCH], tsc = [];
  for (const kind of ["spec", "biz"]) for (const inc of TINC) for (const rg of RG) for (const p of PROFITS) tsc.push({ kind, inc, rg, p });
  const tgot = {};
  for (const [rel, fn] of Object.entries(TRADE)) tgot[rel] = (await ev(rel, fn, tsc)) || tsc.map(() => null);
  const eng = await ev("intraday-tax-calculator/", (sc) => sc.map((s) => {
    const t = (o) => TB.tax.compute({ regime: s.rg, age: 35, resident: true, other: o, dedOld: 0, dedNew: 0 }).total;
    return t(s.inc + s.p) - t(s.inc);
  }), tsc);
  const ttable = [];
  tsc.forEach((s, i) => {
    const name = (s.kind === "spec" ? "intraday" : "F&O") + " profit " + inr(s.p), line = [inr(s.inc) + " " + s.rg + ", " + name + ": slab tax " + inr(eng[i])];
    for (const rel of Object.keys(TRADE)) {
      const v = tgot[rel][i];
      if (v === null) continue;
      line.push(rel.replace(/\/$/, "") + "=" + inr(v));
      check(name + "|" + inr(s.inc) + " " + s.rg + "|" + rel, v === eng[i], rel + " says " + inr(v) + ", slab tax on the extra income is " + inr(eng[i]));
    }
    ttable.push(line.join("\n      "));
  });
  // Intraday and F&O are taxed alike when there is a profit and no loss: the same profit, the same tax.
  tsc.filter((s) => s.kind === "spec").forEach((s, i) => {
    const j = tsc.findIndex((x) => x.kind === "biz" && x.inc === s.inc && x.rg === s.rg && x.p === s.p);
    const a = tgot["intraday-tax-calculator/"][i], b = tgot["fo-tax-calculator/"][j];
    check("intraday = F&O on a profit|" + inr(s.p) + "|" + inr(s.inc) + " " + s.rg, a === b, "intraday " + inr(a) + ", F&O " + inr(b));
  });

  // ================================================================ 4. losses
  {
    const L = await both((a) => {
      const I = (x) => __RN("intraday-tax-calculator", Object.assign({ salary: 0, age: 35 }, x));
      const F = (x) => __RN("fo-tax-calculator", Object.assign({ salary: 0, age: 35 }, x));
      const T = (o) => TB.tax.compute(Object.assign({ age: 35, resident: true, dedOld: 0, dedNew: 0 }, o)).total;
      const out = {};
      a.RG.forEach((rg) => {
        const o = { regime: rg, other: a.MAIN }, sal = { regime: rg, salary: a.MAIN + __STD(rg) };
        out[rg] = {
          intraLoss: I(Object.assign({ win: 50000, lose: 150000 }, o)),
          foLoss: F(Object.assign({ fprof: 100000, floss: 400000 }, o)),
          foLossSal: F(Object.assign({ fprof: 100000, floss: 400000 }, sal)),
          foLossSmall: F(Object.assign({ floss: 300000 }, { regime: rg, other: 100000, salary: a.MAIN + __STD(rg) })),
          saveWant: T({ regime: rg, other: a.MAIN }) - T({ regime: rg, other: a.MAIN - 300000 }),
          saveSmallWant: T({ regime: rg, salary: a.MAIN + __STD(rg), other: 100000 }) - T({ regime: rg, salary: a.MAIN + __STD(rg) }),
          // intraday +2L with F&O −1L; intraday −1L with F&O +2L: the same facts typed on each page
          mixA: [I(Object.assign({ win: 200000, fno: -100000 }, o)), F(Object.assign({ floss: 100000, intra: 200000 }, o))],
          mixB: [I(Object.assign({ lose: 100000, fno: 200000 }, o)), F(Object.assign({ fprof: 200000, intra: -100000 }, o))],
          mixC: [I(Object.assign({ win: 150000, fno: -300000 }, o)), F(Object.assign({ floss: 300000, intra: 150000 }, o))],
          // earlier losses
          bfsI: I(Object.assign({ win: 200000, bfs: 150000 }, o)), bfbI: I(Object.assign({ win: 200000, bfb: 100000 }, o)),
          bfsF: F(Object.assign({ fprof: 200000, bfs: 100000 }, o)), bfbF: F(Object.assign({ fprof: 200000, bfb: 100000 }, o)),
          rowsI: I(Object.assign({ lose: 100000 }, o)), rowsF: F(Object.assign({ floss: 100000 }, sal))
        };
      });
      return out;
    }, { MAIN, RG });
    const cg = await ev("capital-gains-statement-analyser/", (a) => {
      const csv = (p) => ["Symbol,ISIN,Qty,Buy Date,Buy Value,Sell Date,Sell Value,Charges",
        "Kaveri Cement Ltd,INE123A01016,1,15-07-2026," + (p < 0 ? 100 - p : 100) + ",15-07-2026," + (p < 0 ? 100 : 100 + p) + ",0"].join("\n");
      const out = {};
      a.RG.forEach((rg) => {
        out[rg] = { loss: __R("capital-gains-statement-analyser", { cgi_csv: csv(-100000), salary: 0, other: a.MAIN, regime: rg, age: 35, ded: 0 }).n,
          bf: __R("capital-gains-statement-analyser", { cgi_csv: csv(200000), salary: 0, other: a.MAIN, regime: rg, age: 35, ded: 0, bf_sp: 150000 }).n,
          html: __R("capital-gains-statement-analyser", { cgi_csv: csv(-100000), salary: 0, other: a.MAIN, regime: rg, age: 35, ded: 0 }).html || "" };
      });
      return out;
    }, { MAIN, RG });
    const reg = await ev("loss-carry-forward-register/", () => {
      const R = (rows, inc) => {
        const r = TB.lossCF({ rows: rows, inc: inc, regime: "new", cy: "2026-27" }), it = r.items;
        return it.map((x) => ({ used: x.used, left: x.left, by: x.by, last: x.last, status: x.status }));
      };
      return {
        spec: R([{ yr: "2026-27", typ: "spec", amt: 100000 }], { oth: 2000000 }),
        bizOth: R([{ yr: "2026-27", typ: "biz", amt: 300000 }], { oth: 2000000 }),
        bizSal: R([{ yr: "2026-27", typ: "biz", amt: 300000 }], { sal: 2000000 }),
        bizSpec: R([{ yr: "2026-27", typ: "biz", amt: 100000 }], { spec: 200000, oth: 2000000 }),
        specBiz: R([{ yr: "2026-27", typ: "spec", amt: 100000 }], { biz: 200000, oth: 2000000 }),
        bfsSpec: R([{ yr: "2025-26", typ: "spec", amt: 150000 }], { spec: 200000, oth: 2000000 }),
        bfbSpec: R([{ yr: "2025-26", typ: "biz", amt: 100000 }], { spec: 200000, oth: 2000000 }),
        bfsBiz: R([{ yr: "2025-26", typ: "spec", amt: 100000 }], { biz: 200000, oth: 2000000 }),
        bfbBiz: R([{ yr: "2025-26", typ: "biz", amt: 100000 }], { biz: 200000, oth: 2000000 }),
        bfbOth: R([{ yr: "2025-26", typ: "biz", amt: 100000 }], { oth: 2000000 })
      };
    });
    for (const rg of RG) {
      const x = L[rg], g = cg[rg], tag = "|" + rg;
      // an intraday loss
      check("intraday loss saves nothing|intraday-tax-calculator" + tag, x.intraLoss.extra === 0 && x.intraLoss.saved === 0 && x.intraLoss.cfSpec === 100000,
        "₹1 lakh net loss with " + inr(MAIN) + " other income: extra " + inr(x.intraLoss.extra) + ", saved " + inr(x.intraLoss.saved) + ", carried " + inr(x.intraLoss.cfSpec));
      check("intraday loss saves nothing|capital-gains-statement-analyser" + tag, g.loss.onGains === 0 && g.loss.cfSP === 100000,
        "₹1 lakh same-day loss: tax " + inr(g.loss.onGains) + ", carried " + inr(g.loss.cfSP));
      // an F&O loss: off other income, never salary
      check("F&O loss off other income|fo-tax-calculator" + tag, x.foLoss.saved === x.saveWant && x.foLoss.vsOther === 300000 && x.foLoss.cfBiz === 0,
        "₹3 lakh net loss, " + inr(MAIN) + " interest: saved " + inr(x.foLoss.saved) + " (slab tax on ₹3 lakh less income " + inr(x.saveWant) + "), set off " + inr(x.foLoss.vsOther) + ", carried " + inr(x.foLoss.cfBiz));
      check("F&O loss never off salary|fo-tax-calculator" + tag, x.foLossSal.saved === 0 && x.foLossSal.cfBiz === 300000,
        "₹3 lakh net loss, salary only: saved " + inr(x.foLossSal.saved) + ", carried " + inr(x.foLossSal.cfBiz));
      check("F&O loss off interest, not salary|fo-tax-calculator" + tag, x.foLossSmall.saved === x.saveSmallWant && x.foLossSmall.vsOther === 100000 && x.foLossSmall.cfBiz === 200000,
        "₹3 lakh loss, salary and ₹1 lakh interest: saved " + inr(x.foLossSmall.saved) + " (want " + inr(x.saveSmallWant) + "), set off " + inr(x.foLossSmall.vsOther) + ", carried " + inr(x.foLossSmall.cfBiz));
      // intraday and F&O together: the same total, set-off and carry-forward on both pages
      for (const [nm, pair] of [["intraday +₹2 lakh, F&O −₹1 lakh", x.mixA], ["intraday −₹1 lakh, F&O +₹2 lakh", x.mixB], ["intraday +₹1.5 lakh, F&O −₹3 lakh", x.mixC]]) {
        const [i, f] = pair, ks = ["total", "bizVsSpec", "cfSpec", "cfBiz", "vsOther"];
        const bad = ks.filter((k) => i[k] !== f[k]);
        check("intraday and F&O together|" + nm + tag, !bad.length, bad.map((k) => k + ": intraday page " + inr(i[k]) + ", F&O page " + inr(f[k])).join("; "));
      }
      check("F&O loss off intraday profit|" + rg, x.mixA[0].bizVsSpec === 100000 && x.mixC[0].bizVsSpec === 150000 && x.mixC[0].vsOther === 150000,
        "F&O −₹1 lakh vs intraday +₹2 lakh: " + inr(x.mixA[0].bizVsSpec) + "; F&O −₹3 lakh vs intraday +₹1.5 lakh: " + inr(x.mixC[0].bizVsSpec) + " then " + inr(x.mixC[0].vsOther) + " off interest");
      check("intraday loss not off F&O profit|" + rg, x.mixB[0].cfSpec === 100000 && x.mixB[1].cfSpec === 100000, "carried: intraday page " + inr(x.mixB[0].cfSpec) + ", F&O page " + inr(x.mixB[1].cfSpec));
      // earlier losses
      check("earlier speculative loss off intraday profit|intraday-tax-calculator" + tag, x.bfsI.bfsUsed === 150000, "₹1.5 lakh against ₹2 lakh: used " + inr(x.bfsI.bfsUsed));
      check("earlier speculative loss off intraday profit|capital-gains-statement-analyser" + tag, g.bf.intraT === 50000 && g.bf.onGains === x.bfsI.extra,
        "₹1.5 lakh against ₹2 lakh: taxed " + inr(g.bf.intraT) + ", tax " + inr(g.bf.onGains) + " (intraday page " + inr(x.bfsI.extra) + ")");
      check("earlier business loss off intraday profit|intraday-tax-calculator" + tag, x.bfbI.bfbUsed === 100000, "used " + inr(x.bfbI.bfbUsed));
      check("earlier speculative loss not off F&O profit|fo-tax-calculator" + tag, x.bfsF.bfsUsed === 0, "used " + inr(x.bfsF.bfsUsed));
      check("earlier business loss off F&O profit|fo-tax-calculator" + tag, x.bfbF.bfbUsed === 100000, "used " + inr(x.bfbF.bfbUsed));
    }
    // The register sets off the same amounts against the same heads.
    const one = (k) => reg[k][0];
    check("register: intraday loss|loss-carry-forward-register", one("spec").used === 0 && one("spec").left === 100000, JSON.stringify(one("spec")));
    check("register: F&O loss off other income|loss-carry-forward-register", one("bizOth").by.oth === 300000 && one("bizOth").left === 0, JSON.stringify(one("bizOth")));
    check("register: F&O loss never off salary|loss-carry-forward-register", one("bizSal").used === 0 && one("bizSal").left === 300000, JSON.stringify(one("bizSal")));
    check("register: F&O loss off intraday profit first|loss-carry-forward-register", one("bizSpec").by.spec === L.new.mixA[0].bizVsSpec,
      "register " + inr(one("bizSpec").by.spec) + ", trading pages " + inr(L.new.mixA[0].bizVsSpec));
    check("register: intraday loss not off F&O profit|loss-carry-forward-register", one("specBiz").left === L.new.mixB[0].cfSpec, "register carries " + inr(one("specBiz").left) + ", trading pages " + inr(L.new.mixB[0].cfSpec));
    check("register: earlier speculative loss off intraday profit|loss-carry-forward-register", one("bfsSpec").used === L.new.bfsI.bfsUsed, "register " + inr(one("bfsSpec").used) + ", intraday page " + inr(L.new.bfsI.bfsUsed));
    check("register: earlier business loss off intraday profit|loss-carry-forward-register", one("bfbSpec").used === L.new.bfbI.bfbUsed, "register " + inr(one("bfbSpec").used) + ", intraday page " + inr(L.new.bfbI.bfbUsed));
    check("register: earlier speculative loss not off F&O profit|loss-carry-forward-register", one("bfsBiz").used === L.new.bfsF.bfsUsed, "register " + inr(one("bfsBiz").used) + ", F&O page " + inr(L.new.bfsF.bfsUsed));
    check("register: earlier business loss off F&O profit|loss-carry-forward-register", one("bfbBiz").used === L.new.bfbF.bfbUsed, "register " + inr(one("bfbBiz").used) + ", F&O page " + inr(L.new.bfbF.bfbUsed));
    check("register: earlier business loss not off other income|loss-carry-forward-register", one("bfbOth").used === 0, "register used " + inr(one("bfbOth").used));
    // Years: the register's "last year to use" for a 2026-27 loss, against the words on the trading pages and the analyser.
    const yrs = (last) => +last.slice(0, 4) - 2026, W = { four: 4, eight: 8 };
    const specY = yrs(one("spec").last), bizY = yrs(one("bizOth").last);
    const rowY = (rows, re) => { const r = (rows || []).filter((x) => x && re.test(x[0]))[0]; const m = r && /(\w+) years?/.exec(r[0]); return m ? W[m[1]] || +m[1] : null; };
    const rI = await ev("intraday-tax-calculator/", () => __R("intraday-tax-calculator", { lose: 100000, other: 2000000, age: 35 }).rows);
    const rF = await ev("fo-tax-calculator/", () => __R("fo-tax-calculator", { floss: 100000, salary: 2000000, age: 35 }).rows);
    const iY = rowY(rI, /^Speculative loss to carry forward/), fY = rowY(rF, /^Business loss to carry forward/);
    check("years: speculative loss|intraday-tax-calculator", iY === specY, "intraday page " + iY + " years, register " + specY);
    check("years: business loss|fo-tax-calculator", fY === bizY, "F&O page " + fY + " years, register " + bizY);
    const m = /(\d+) years for capital losses and (\d+) for intraday/.exec(cg.new.html);
    check("years: speculative loss|capital-gains-statement-analyser", m && +m[2] === specY, m ? "analyser " + m[2] + " years, register " + specY : "no years in the analyser's loss note");
  }

  // ================================================================ 5. audit
  {
    const CHK = await ev("tax-audit-checker/", () => {
      const run = (t, x) => __R("tax-audit-checker", Object.assign({ kind: "fo", turn: t, age: 35, regime: "new" }, x)).n;
      return { lim: run(5e8, { cpay: "low" }).limit, limC: run(5e8, { cpay: "high" }).limit };
    });
    const cases = [["low cash", {}, {}, CHK.lim], ["over 5% in cash", { cash: true }, { cpay: "high" }, CHK.limC]];
    for (const [nm, tx, cx, lim] of cases) {
      for (const t of [lim, lim + 2]) {
        const cA = await ev("tax-audit-checker/", (a) => __R("tax-audit-checker", Object.assign({ kind: "fo", turn: a.t, age: 35, regime: "new", profit: 0 }, a.cx)).n, { t, cx });
        const tr = await both((a) => {
          const r = (slug, w) => __RN(slug, Object.assign({}, w, { age: 35 }, a.tx));
          return [r("intraday-tax-calculator", { win: a.t / 2, lose: a.t / 2 }), r("fo-tax-calculator", { fprof: a.t / 2, floss: a.t / 2 })];
        }, { t, tx });
        const want = t > lim ? 1 : 0;
        check("audit, " + nm + "|turnover " + inr(t), tr[0].audit === want && tr[1].audit === want && (cA.audit >= 2 ? 1 : 0) === want && tr[0].turnover === t && tr[1].turnover === t,
          "limit " + inr(lim) + " (tax audit checker): intraday page " + tr[0].audit + ", F&O page " + tr[1].audit + ", checker level " + cA.audit + "; turnover read " + inr(tr[0].turnover) + " / " + inr(tr[1].turnover));
      }
    }
    // The limits themselves: ₹10 crore with little cash, ₹1 crore otherwise.
    check("audit limits|tax-audit-checker", CHK.lim === 1e8 && CHK.limC === 1e7, "checker limits " + inr(CHK.lim) + " and " + inr(CHK.limC));
    // Presumptive rule: ₹1.5 crore turnover, ₹3 lakh profit (2%, under 6%), income above the basic exemption.
    for (const used of [true, false]) {
      const t = 15000000, p = 300000;
      const cA = await ev("tax-audit-checker/", (a) => __R("tax-audit-checker", { kind: "fo", turn: a.t, profit: a.p, oth: a.MAIN, age: 35, regime: "new", cpay: "low", used: a.used }).n, { t, p, MAIN, used });
      const tr = await both((a) => [__RN("fo-tax-calculator", { fprof: (a.t + a.p) / 2, floss: (a.t - a.p) / 2, other: a.MAIN, age: 35, presum: a.used }),
        __RN("intraday-tax-calculator", { win: (a.t + a.p) / 2, lose: (a.t - a.p) / 2, other: a.MAIN, age: 35, presum: a.used })], { t, p, MAIN, used });
      const lvl = cA.audit, tag = used ? "presumptive used in the last five years" : "presumptive never used";
      check("audit, profit under 6%, " + tag + "|tax-audit-checker vs trading pages", tr[0].audit === tr[1].audit && (lvl >= 1 ? 1 : 0) === tr[0].audit,
        inr(t) + " turnover, " + inr(p) + " profit, " + inr(MAIN) + " other income: F&O page audit " + tr[0].audit + ", intraday page " + tr[1].audit + ", tax audit checker level " + lvl + " (2 needed, 1 probably, 0 not)");
    }
  }

  // ================================================================ 6. advance tax and the form
  {
    for (const rg of RG) for (const age of [35, 65]) {
      const tr = await both((a) => ["intraday-tax-calculator", "fo-tax-calculator"].map((s) => !TB.calc[s] ? null :
        __R(s, Object.assign(s === "fo-tax-calculator" ? { fprof: 500000 } : { win: 500000 }, { other: a.MAIN, regime: a.rg, age: a.age, tds: 0 }))), { MAIN, rg, age });
      const ad = await ev("advance-tax-calculator/", (a) => __R("advance-tax-calculator", { how: "inc", other: a.MAIN, biz: 500000, regime: a.rg, res: "res", age: a.age, tds: 0 }), { MAIN, rg, age });
      const pay = (r) => { const x = (r.rows || []).filter((z) => z && /^Advance tax to pay by/.test(z[0]))[0]; return x ? x[1] : null; };
      for (const [i, s] of [[0, "intraday"], [1, "F&O"]]) {
        check("advance tax|" + s + "|" + rg + " age " + age, tr[i].n.advDue === ad.n.net && tr[i].n.advNeed === 1 && !/for you/.test(ad.verdict || "") && pay(tr[i]) === ad.n.payNext,
          s + " page: due " + inr(tr[i].n.advDue) + ", needed " + tr[i].n.advNeed + ", to pay by the next date " + inr(pay(tr[i])) +
          "; advance-tax calculator: " + inr(ad.n.net) + ", next " + inr(ad.n.payNext) + ", verdict " + JSON.stringify((ad.verdict || "").replace(/<[^>]+>/g, "")));
      }
    }
    const fg = await ev("itr-filing-guide/", () => ({
      fo: TB.fguide.itr({ rs: "res", who: "ind", fo: "yes", sal: "yes" }).n.form,
      vda: TB.fguide.itr({ rs: "res", who: "ind", vda: "yes", sal: "yes" }).n.form,
      guide: __R("itr-filing-guide", { res: "res", salary: 1500000, vda: 100000, regime: "new" }).n.form
    }));
    const it = await both(() => ["intraday-tax-calculator", "fo-tax-calculator"].map((s) => !TB.calc[s] ? null :
      ((__R(s, s === "fo-tax-calculator" ? { fprof: 100000 } : { win: 100000 }).rows || []).filter((z) => z && z[0] === "Return")[0] || [])[1]));
    const ca = await ev("capital-gains-statement-analyser/", () => __R("capital-gains-statement-analyser", { cgi_csv: "Symbol,ISIN,Qty,Buy Date,Buy Value,Sell Date,Sell Value,Charges\nKaveri Cement Ltd,INE123A01016,1,15-07-2026,100,15-07-2026,50100,0", other: 0, regime: "new" }).html || "");
    check("ITR-3 for trading|which-itr-form", fg.fo === 3, "TB.fguide.itr with F&O or intraday: ITR-" + fg.fo);
    check("ITR-3 for trading|trading pages", it.every((x) => /^ITR-3\b/.test(x || "")), "intraday page " + JSON.stringify(it[0]) + ", F&O page " + JSON.stringify(it[1]));
    check("ITR-3 for trading|capital-gains-statement-analyser", /ITR-3/.test(ca), "the analyser's form note with an intraday sale doesn't name ITR-3");
    check("ITR-2 for crypto|which-itr-form", fg.vda === 2 && fg.guide === 2, "TB.fguide.itr with crypto: ITR-" + fg.vda + "; itr-filing-guide: ITR-" + fg.guide);
  }

  for (const p of Object.values(pages)) await p.close();
  await browser.close(); srv.close();
  errs.forEach((e) => console.log("FAIL script error: " + e));
  let fails = errs.length, skipped = 0;
  const seen = new Set();
  for (const r of results) {
    const fx = FIXME[r.key];
    if (fx) {
      seen.add(r.key);
      if (!r.ok) { skipped++; console.log("SKIP " + r.key.replace(/\|/g, " / ") + "\n     " + fx + "\n     now: " + r.detail); }
      else console.log("FIXED? " + r.key.replace(/\|/g, " / ") + "\n     " + fx + "\n     It passes now: remove its FIXME entry in tests/trading_crosscheck.js.");
    } else if (!r.ok) { fails++; console.log("FAIL " + r.key.replace(/\|/g, " / ") + ": " + r.detail); }
  }
  Object.keys(FIXME).filter((k) => !seen.has(k)).forEach((k) => console.log("FIXME entry matches no check (remove it): " + k));
  if (process.argv.includes("-v")) {
    console.log("\nVDA " + K.vda * 100 + "%, cess " + K.cess * 100 + "%; incomes " + INCOMES.map(inr).join(", "));
    console.log("Tax the VDA gain adds (crypto page first):\n  " + vtable.join("\n  "));
    console.log("Tax the trading profit adds:\n  " + ttable.join("\n  "));
  }
  console.log(`trading cross-check: ${Object.keys(VDA).length} VDA pages, ${Object.keys(TRADE).length} trading pages, register, audit checker, ` +
    `TDS finder; ${vsc.length + tsc.length} scenarios; ${results.length} checks, ${fails} failed, ${skipped} known-bug checks skipped (FIXME above)`);
  process.exit(fails ? 1 : 0);
})();
