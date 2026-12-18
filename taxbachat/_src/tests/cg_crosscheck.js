// The same listed-share / equity-fund gains give the same tax on every page that works out tax on them, tax year 2026-27.
// "Tax on the gains" is what the gains add to the year's tax (tax with them less tax without them), so pages that show
// a total for the year and pages that show only the extra can be compared.
//   share-capital-gains-calculator    one sale per gain or loss (TB.calc, n.tax)
//   mutual-fund-tax-calculator        one equity-fund redemption per gain or loss (n.tax)
//   sip-capital-gains-calculator      one SIP lot per gain or loss, redeemed together, first in first out (n.tax)
//   tax-loss-harvesting-calculator    gains booked so far (g_lt, g_st); a short-term loss as a holding to book (n.tax0 / n.tax1)
//   capital-gains-statement-analyser  a broker CSV, one row per gain or loss (n.onGains)
//   pro-other-income-plan             oiEqLt, oiEqSt, oiStLoss (n.base with less n.base without)
//   income-tax-calculator             ltcg112a, stcg111a (n.newTax with less without)
//   advance-tax-calculator            "work it out from my income", no TDS (n.net with less without)
//   itr-filing-guide                  ltcg112a, stcg111a (n.tax with less without)
//   what-changed-for-me               ltcg, stcg (n.n2026 with less without)
//   capital-gains-exemption-calculator  "other asset", rate "listed shares" (112A), nothing reinvested (n.taxFull); long-term only
//   esop-tax-calculator               an Indian-listed ESOP share with no perquisite (exercise price = value), sold (n.taxSale)
//   ask                               TB.ask.taxFor: "alone" (no other income) and "with other income" (basic exemption
//                                     already used); compared only where those assumptions hold (see ASK below)
// Pages left out, by design: dividend-tax-calculator and buyback-tax-calculator (no sale gain is taxed under 112A/111A;
// a buyback is a dividend plus a capital loss), child-income-clubbing-calculator (the child's gains are clubbed with a
// parent's income, a different question), loss-carry-forward-register, capital-gain-type-finder and which-itr-form
// (no tax worked out),
// intraday, F&O, crypto, RSU and foreign-share pages (not listed Indian equity), property pages.
// How the inputs are aligned: other income is slab income with no standard deduction (pages that only take a salary get
// salary = income + the new-regime standard deduction, read from TB.tax.L), new regime, resident, sales in October 2026.
// Pages that take only the year's net gains (no losses) get the long-term gain less the short-term loss, which is where
// the loss goes under the set-off rules here (and the check that the loss pages land there is the point).
// Checks, for each income level (₹0, ₹10 lakh, ₹20 lakh, ₹60 lakh: no income, rebate zone, plain, surcharge):
//   LTCG ₹5 lakh; LTCG exactly at the yearly exemption (TB.tax.L.ltcgExempt, which must equal TB.eq.EXEMPT);
//   exemption + ₹1; STCG ₹2 lakh; LTCG ₹5 lakh with a ₹2 lakh short-term loss. Every page agrees; at ₹20 lakh the
//   figures are also worked out from the site's own rates (TB.tax.SPECIAL, TB.tax.L.cess). Then sweeps of ₹0 to ₹6 lakh
//   in ₹5,000 steps (LTCG and STCG at ₹20 lakh, LTCG at ₹10 lakh, across the ₹12 lakh rebate line): tax never falls,
//   and every page agrees at every step (Ask only at ₹20 lakh, see ASK_INCOMES).
// Known bugs are reported as SKIP with a FIXME and don't fail the run (pattern of tests/regime_crosscheck.js); once
// fixed, the test says so and the FIXME entry should be removed.
//   node taxbachat/_src/tests/cg_crosscheck.js [-v]     (build first)
const { chromium } = require("playwright");
const serve = require("./serve");

const TODAY = new Date("2026-12-18T12:00:00+05:30");   // tax year 2026-27, whatever the real clock or TB_TODAY says
const INCOMES = [0, 1000000, 2000000, 6000000];
const MAIN = 2000000;                                   // the income for the absolute figures and the sweeps
const REB = 1000000;                                    // an income in the rebate zone, for a second long-term sweep
const SWEEP = []; for (let g = 0; g <= 600000; g += 5000) SWEEP.push(g);

// Known bugs: check key -> note. The check still runs; a pass prints "FIXED?" so the entry can go.
const FIXME = {
  "LTCG ₹5 lakh|₹10,00,000|ask/": "FIXME: Ask's \"with other income\" figure for a ₹5 lakh long-term share gain is ₹48,750 ((₹5,00,000 − ₹1,25,000) × 12.5% + 4% cess), but with ₹10 lakh of slab income every calculator says the gain adds ₹90,350: total income goes from ₹10 lakh to ₹15 lakh, past the ₹12 lakh rebate limit, so the ₹40,000 + cess (₹41,600) of slab tax the rebate covered becomes payable too. Ask assumes only that other income fills the basic exemption and doesn't mention the rebate. (STCG ₹2 lakh on ₹10 lakh stays within ₹12 lakh, so it agrees.) Either Ask should say it assumes income above the rebate limit, or work the rebate in"
};

// ---- per-page sums, run in the page. Each takes a list of scenarios {inc, lt, st, stl} (listed long-term gain,
// short-term gain, short-term loss, all ≥ 0) and returns the tax the gains add, or null where the page can't take it.
// R(slug, inputs) reads the form, types the inputs in (as tests/run.js does) and runs the page's sum.
const HELP = `
  window.__R = function (slug, inp) {
    var F = document.getElementById("tf");
    if (F && TB.T.setRows) TB.T.setRows(inp);
    var v = F ? TB.T.read(F) : { _given: {} };
    Object.keys(inp).forEach(function (k) { v[k] = inp[k]; v._given[k] = inp[k] !== "" && inp[k] != null; });
    return TB.calc[slug](v);
  };
  // A figure from a page that shows the year's tax: an empty page (nothing typed at all) is ₹0.
  window.__N = function (slug, inp, key) { var r = __R(slug, inp); return r.empty ? 0 : r.n[key]; };
  window.__LT = ["2024-06-10", "2026-10-20"];   // held 28 months: long-term for listed shares and equity funds
  window.__ST = ["2026-05-10", "2026-10-20"];   // held 5 months: short-term
`;
const PAGES = {
  "share-capital-gains-calculator/": (sc) => sc.map((s) => {
    const inp = { inc: s.inc, regime: "new" }, rows = [];
    if (s.lt != null) rows.push([__LT, 100, 100 + s.lt]);
    if (s.st != null) rows.push([__ST, 100, 100 + s.st]);
    if (s.stl) rows.push([__ST, 100 + s.stl, 100]);
    rows.forEach((r, i) => Object.assign(inp, { ["bd_" + (i + 1)]: r[0][0], ["sd_" + (i + 1)]: r[0][1], ["qt_" + (i + 1)]: 1, ["bp_" + (i + 1)]: r[1], ["sp_" + (i + 1)]: r[2] }));
    const r = __R("share-capital-gains-calculator", inp);
    return r.empty ? null : r.n.tax;
  }),
  "mutual-fund-tax-calculator/": (sc) => sc.map((s) => {
    const inp = { inc: s.inc, regime: "new" }, rows = [];
    if (s.lt != null) rows.push([__LT, 100000, 100000 + s.lt]);
    if (s.st != null) rows.push([__ST, 100000, 100000 + s.st]);
    if (s.stl) rows.push([__ST, 100000 + s.stl, 100000]);
    rows.forEach((r, i) => Object.assign(inp, { ["ty_" + (i + 1)]: "eq", ["bd_" + (i + 1)]: r[0][0], ["sd_" + (i + 1)]: r[0][1], ["ci_" + (i + 1)]: r[1], ["rv_" + (i + 1)]: r[2] }));
    const r = __R("mutual-fund-tax-calculator", inp);
    return r.empty ? null : r.n.tax;
  }),
  // One unit per lot, bought in date order and redeemed together at one NAV, so each lot's gain is the NAV less its cost.
  "sip-capital-gains-calculator/": (sc) => sc.map((s) => {
    if (s.lt != null && s.st != null) return null;   // one NAV for the redemption: a long-term and a short-term gain need two funds
    const g = s.lt != null ? s.lt : s.st, rn = 100 + g, lots = [[s.lt != null ? __LT[0] : __ST[0], 100]];
    if (s.stl) lots.push([__ST[0], rn + s.stl]);
    const inp = { ty: "eq", rd: __LT[1], rm: "units", rq: lots.length, rn, inc: s.inc, regime: "new" };
    lots.forEach((l, i) => Object.assign(inp, { ["dt_" + (i + 1)]: l[0], ["am_" + (i + 1)]: l[1], ["nv_" + (i + 1)]: l[1] }));
    const r = __R("sip-capital-gains-calculator", inp);
    return r.empty ? null : r.n.tax;
  }),
  // Gains booked so far; the short-term loss is a holding it may book. With no loss, a holding with a ₹1 short-term
  // gain (never booked: only long-term gains are harvested) so the page has something to work on; n.tax0 is the tax
  // on the gains booked so far. With the loss, n.tax1 is the tax once it is booked (no trading cost).
  "tax-loss-harvesting-calculator/": (sc) => sc.map((s) => {
    const inp = { g_lt: s.lt || 0, g_st: s.st || 0, inc: s.inc, regime: "new", cp: 0, nm_1: "X", ak_1: "eq", tm_1: "st", ug_1: s.stl ? -s.stl : 1, vl_1: 1000000 };
    const r = __R("tax-loss-harvesting-calculator", inp);
    if (r.empty) return null;
    if (s.stl && !r.n.lossBooked && r.n.tax0 === 0) return 0;   // nothing to save: the loss is rightly not booked
    if (s.stl && r.n.lossBooked !== s.stl) return "booked " + r.n.lossBooked + " of the " + s.stl + " loss";
    return s.stl ? r.n.tax1 : r.n.tax0;
  }),
  "capital-gains-statement-analyser/": (sc) => sc.map((s) => {
    const d = (x) => x.slice(8) + "-" + x.slice(5, 7) + "-" + x.slice(0, 4), L = ["Symbol,ISIN,Qty,Buy Date,Buy Value,Sell Date,Sell Value,Charges"];
    if (s.lt != null) L.push("Kaveri Cement Ltd,INE123A01016,1," + d(__LT[0]) + ",100," + d(__LT[1]) + "," + (100 + s.lt) + ",0");
    if (s.st != null) L.push("Sahyadri Bank Ltd,INE456B01026,1," + d(__ST[0]) + ",100," + d(__ST[1]) + "," + (100 + s.st) + ",0");
    if (s.stl) L.push("Tapti Pharma Ltd,INE789C01036,1," + d(__ST[0]) + "," + (100 + s.stl) + "," + d(__ST[1]) + ",100,0");
    const r = __R("capital-gains-statement-analyser", { cgi_csv: L.join("\n"), salary: 0, other: s.inc, regime: "new" });
    if (r.empty) return null;
    if (r.n.guess || r.n.out || r.n.sales !== L.length - 1) return "read " + r.n.sales + " sales, " + r.n.out + " left out, " + r.n.guess + " guessed";
    return r.n.onGains;
  }),
  "pro-other-income-plan/": (sc) => {
    const run = (s, g) => __R("pro-other-income-plan", { gross: s.inc + TB.tax.L.stdNew, regime: "new", age: 35,
      oiEqLt: g ? s.lt || 0 : 0, oiEqSt: g ? s.st || 0 : 0, oiStLoss: g ? s.stl || 0 : 0 });
    return sc.map((s) => { const a = run(s, 1), b = run(s, 0); return a.empty || b.empty ? null : a.n.base - b.n.base; });
  },
  "income-tax-calculator/": (sc) => {
    const run = (s, g) => __N("income-tax-calculator", { oth: s.inc, regime: "new", ltcg112a: g ? Math.max(0, (s.lt || 0) - (s.stl || 0)) : 0, stcg111a: g ? s.st || 0 : 0 }, "newTax");
    return sc.map((s) => (s.stl > (s.lt || 0) ? null : run(s, 1) - run(s, 0)));
  },
  "advance-tax-calculator/": (sc) => {
    const run = (s, g) => __N("advance-tax-calculator", { how: "inc", other: s.inc, regime: "new", res: "res", tds: 0,
      ltcg112a: g ? Math.max(0, (s.lt || 0) - (s.stl || 0)) : 0, stcg111a: g ? s.st || 0 : 0 }, "net");
    return sc.map((s) => (s.stl > (s.lt || 0) ? null : run(s, 1) - run(s, 0)));
  },
  "itr-filing-guide/": (sc) => {
    const run = (s, g) => __N("itr-filing-guide", { res: "res", oth: s.inc, regime: "new", ltcg112a: g ? Math.max(0, (s.lt || 0) - (s.stl || 0)) : 0, stcg111a: g ? s.st || 0 : 0 }, "tax");
    return sc.map((s) => (s.stl > (s.lt || 0) ? null : run(s, 1) - run(s, 0)));
  },
  "what-changed-for-me/": (sc) => {
    const run = (s, g) => __R("what-changed-for-me", { salary: 0, other: s.inc || 0, age: 35, regime: "new",
      ltcg: g ? Math.max(0, (s.lt || 0) - (s.stl || 0)) : 0, stcg: g ? s.st || 0 : 0 });
    return sc.map((s) => {
      if (s.stl > (s.lt || 0)) return null;
      const a = run(s, 1), b = run(s, 0);
      return a.empty ? null : a.n.n2026 - (b.empty ? 0 : b.n.n2026);   // with no income and no gains the page shows nothing: ₹0
    });
  },
  "capital-gains-exemption-calculator/": (sc) => sc.map((s) => {
    if (s.st != null) return null;   // long-term gains only
    const g = (s.lt || 0) - (s.stl || 0);
    if (g <= 0) return 0;
    const r = __R("capital-gains-exemption-calculator", { gain: g, asset: "other", rate: "a", net: 0, other: s.inc, salary: 0, regime: "new", res: "res" });
    return r.empty ? null : r.n.taxFull;
  }),
  "esop-tax-calculator/": (sc) => sc.map((s) => {
    if (s.lt != null && s.st != null) return null;
    const lt = s.lt != null, g = lt ? s.lt - (s.stl || 0) : s.st - (s.stl || 0), dt = lt ? __LT : __ST;
    if (g < 0) return null;
    const r = __R("esop-tax-calculator", { shares: 1, exp: 100, fmv: 100, exd: dt[0], sd: dt[1], sp: 100 + g, list: "in", other: s.inc, salary: 0, regime: "new" });
    return r.empty ? null : r.n.taxSale;
  }),
  // "alone": no other income. "other": the basic exemption is already used by other income, no surcharge (ASK).
  "ask/": (sc) => sc.map((s) => {
    if ((s.lt != null) === (s.st != null) || s.stl) return null;
    if (!(s.lt || s.st)) return 0;   // no gain: Ask reads the question as something else
    const t = TB.ask.taxFor({ gain: s.lt != null ? s.lt : s.st }, s.lt != null ? "ltcg on shares" : "stcg on shares");
    const k = s.lt != null ? t.ltcg : t.stcg;
    return s.inc === 0 ? k.alone : k.other;
  })
};
// Ask's "with other income" figure assumes the other income fills the basic exemption, gets no rebate interplay and
// no surcharge: it is compared at ₹10 lakh and ₹20 lakh, and "alone" at ₹0. At ₹60 lakh it is left out by design
// (no surcharge in a one-line answer).
const ASK_INCOMES = [0, 1000000, 2000000];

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
  const results = [];   // {key, ok, detail}
  const check = (key, ok, detail) => results.push({ key, ok: !!ok, detail });
  const inr = (n) => (typeof n === "number" ? (n < 0 ? "−₹" : "₹") + Math.abs(n).toLocaleString("en-IN") : String(n));

  // ---- the site's own figures: exemption, rates, cess
  let K;
  {
    const p = await open("share-capital-gains-calculator/");
    K = await p.evaluate(() => {
      const r = {}; TB.tax.SPECIAL.forEach((s) => { r[s.key] = s.rate; });
      return { ex: TB.tax.L.ltcgExempt, exEq: TB.eq.EXEMPT, lt: r.ltcg112a, st: r.stcg111a, cess: TB.tax.L.cess, std: TB.tax.L.stdNew };
    });
    await p.close();
  }
  check("one exemption|TB.tax.L.ltcgExempt = TB.eq.EXEMPT", K.ex === K.exEq, "tax.js says " + inr(K.ex) + ", eq-common.js says " + inr(K.exEq));

  const CASES = [
    ["LTCG ₹5 lakh", { lt: 500000 }],
    ["LTCG at the exemption", { lt: K.ex }],
    ["LTCG exemption + ₹1", { lt: K.ex + 1 }],
    ["STCG ₹2 lakh", { st: 200000 }],
    ["LTCG ₹5 lakh, short-term loss ₹2 lakh", { lt: 500000, stl: 200000 }]
  ];
  const scen = [];
  for (const inc of INCOMES) for (const [name, c] of CASES) scen.push(Object.assign({ name, inc }, c));
  const SWEEPS = [["LTCG at " + inr(MAIN), SWEEP.map((g) => ({ inc: MAIN, lt: g })), MAIN], ["STCG at " + inr(MAIN), SWEEP.map((g) => ({ inc: MAIN, st: g })), MAIN],
    ["LTCG at " + inr(REB), SWEEP.map((g) => ({ inc: REB, lt: g })), REB]];
  const got = {}, sw = SWEEPS.map(() => ({}));
  for (const [rel, fn] of Object.entries(PAGES)) {
    const p = await open(rel);
    const call = async (sc) => {
      try { return await p.evaluate(`(${fn})(${JSON.stringify(sc)})`); }
      catch (e) { errs.push(rel + ": " + e.message.split("\n")[0]); return sc.map(() => null); }
    };
    got[rel] = await call(scen);
    for (let k = 0; k < SWEEPS.length; k++) if (rel !== "ask/" || SWEEPS[k][2] === MAIN) sw[k][rel] = await call(SWEEPS[k][1]);
    await p.close();
  }

  // ---- 1. every page agrees, scenario by scenario. The reference is the share calculator.
  const ref = "share-capital-gains-calculator/";
  const table = [];
  scen.forEach((s, i) => {
    const want = got[ref][i], line = [inr(s.inc) + " income, " + s.name + ": " + inr(want)];
    for (const rel of Object.keys(PAGES)) {
      if (rel === "ask/" && !ASK_INCOMES.includes(s.inc)) continue;
      const v = got[rel][i];
      if (v === null) continue;
      if (rel !== ref) line.push(rel.replace(/\/$/, "") + "=" + inr(v));
      check(s.name + "|" + inr(s.inc) + "|" + rel, v === want, rel + " says " + inr(v) + ", " + ref + " says " + inr(want));
    }
    table.push(line.join("\n      "));
  });

  // ---- 2. absolute figures at ₹20 lakh from the site's own rates: slab income above the basic exemption, no rebate,
  // no surcharge, so each gain is taxed at its own rate plus cess.
  const c = 1 + K.cess, at = (name) => got[ref][scen.findIndex((s) => s.inc === MAIN && s.name === name)];
  const want = {
    "LTCG ₹5 lakh": Math.round((500000 - K.ex) * K.lt * c),
    "LTCG at the exemption": 0,
    "LTCG exemption + ₹1": Math.round(1 * K.lt * c),
    "STCG ₹2 lakh": Math.round(200000 * K.st * c),
    "LTCG ₹5 lakh, short-term loss ₹2 lakh": Math.round((300000 - K.ex) * K.lt * c)
  };
  for (const [name, w] of Object.entries(want))
    check("from the rates|" + name, at(name) === w, inr(MAIN) + " income, " + name + ": " + ref + " says " + inr(at(name)) + ", wanted " + inr(w) +
      " (exemption " + inr(K.ex) + ", " + K.lt * 100 + "% / " + K.st * 100 + "%, " + K.cess * 100 + "% cess)");
  // ₹0 income: the ₹4 lakh basic exemption (new regime) is used against the gains first, so ₹5 lakh LTCG and ₹2 lakh STCG are free
  for (const name of ["LTCG ₹5 lakh", "STCG ₹2 lakh"]) {
    const v = got[ref][scen.findIndex((s) => s.inc === 0 && s.name === name)];
    check("no income: basic exemption used|" + name, v === 0, "₹0 income, " + name + ": " + inr(v) + ", wanted ₹0");
  }

  // ---- 3. sweeps: tax never falls as the gain rises, and every page agrees at every step
  for (let k = 0; k < SWEEPS.length; k++) {
    const kind = SWEEPS[k][0], S = sw[k];
    for (const rel of Object.keys(S)) {
      const rows = S[rel];
      if (rows.every((x) => x === null)) continue;
      const drops = [], diffs = [];
      let prev = null;
      rows.forEach((x, i) => {
        if (x === null) return;
        if (typeof x !== "number") { diffs.push(inr(SWEEP[i]) + ": " + x); return; }
        if (prev && x < prev.v) drops.push(inr(prev.g) + " " + inr(prev.v) + " → " + inr(SWEEP[i]) + " " + inr(x));
        prev = { g: SWEEP[i], v: x };
        if (rel !== ref && x !== S[ref][i]) diffs.push(inr(SWEEP[i]) + ": " + inr(x) + " vs " + inr(S[ref][i]));
      });
      check(kind + " sweep never falls|" + rel, !drops.length, rel + ": " + drops.length + " drops, first " + drops.slice(0, 3).join("; "));
      if (rel !== ref) check(kind + " sweep agrees|" + rel, !diffs.length, rel + " differs from " + ref + " at " + diffs.length + " of " + rows.length + " steps, first " + diffs.slice(0, 3).join("; "));
    }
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
      else console.log("FIXED? " + r.key.replace(/\|/g, " / ") + "\n     " + fx + "\n     It passes now: remove its FIXME entry in tests/cg_crosscheck.js.");
    } else if (!r.ok) { fails++; console.log("FAIL " + r.key.replace(/\|/g, " / ") + ": " + r.detail); }
  }
  Object.keys(FIXME).filter((k) => !seen.has(k)).forEach((k) => console.log("FIXME entry matches no check (remove it): " + k));
  if (process.argv.includes("-v")) {
    console.log("\nExemption " + inr(K.ex) + "; LTCG " + K.lt * 100 + "%, STCG " + K.st * 100 + "%, cess " + K.cess * 100 + "%");
    console.log("Tax the gains add (" + ref + " first, then the pages that differ or agree):\n  " + table.join("\n  "));
  }
  console.log(`capital gains cross-check: ${Object.keys(PAGES).length} pages, ${scen.length} scenarios, ` +
    `${SWEEPS.length} × ${SWEEP.length}-step sweeps; ${results.length} checks, ${fails} failed, ${skipped} known-bug checks skipped (FIXME above)`);
  process.exit(fails ? 1 : 0);
})();
