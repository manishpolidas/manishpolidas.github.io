// The same sale of land or a building gives the same answer on every page that works out capital gains on property,
// tax year 2026-27. "Tax on the gain" is what the gain adds to the year's tax (tax with it less tax without it).
// Pages compared (the reference is the first):
//   property-capital-gains-calculator   TB.calc: n.lt, n.method (slab / flat / idx), n.gain, n.gainIdx, n.tax125,
//                                       n.taxIdx, n.tax; the buyer's-TDS hint; the worked example and CII table it prints
//   capital-gains-exemption-calculator  the same gain, rate "flat" or "idx", nothing reinvested (n.taxFull); then
//                                       sections 54 / 54EC / 54F with the caps read from the page's own sums
//   capital-gain-type-finder            kind "prop": long-term or short-term for the same two dates (n.long, n.test)
//   income-tax-calculator               stcgslab / ltcg112 / ltcg112idx (n.newTax with less without)
//   itr-filing-guide                    stcgslab / ltcg112 / ltcg112idx (n.tax with less without)
//   advance-tax-calculator              other / ltcg112 / ltcg112idx, "work it out from my income" (n.net with less
//                                       without); and the property page's "Advance tax on the gain" link, which fills it in
//   pro-other-income-plan               oiOtherSt / oiOtherLt / oiOtherLtIdx (n.base with less without)
//   nri-property-tds-calculator         the seller's own tax on the gain (n.taxOnGain), against the property page with
//                                       "Non-resident" and the exemption page with res "nr"
//   property-purchase-tds-calculator    1% TDS against the property page's buyer's-TDS hint
//   inflation-calculator                "indexed cost" mode: indexed cost, both gains, the lower option; and its CII
//   home-sale-net-proceeds-calculator   the tax, the buyer's TDS (both TDS pages), net = price − tax, and the tax left
//                                       with 54EC bonds against the exemption page (section 9)
//   ask                                 a property-gain question gets no share-rate tax figure and points to the
//                                       property calculator
// Pages left out, by design: capital-gains-statement-analyser (reads broker statements; no land or building rows, and
// its "other" long-term bucket is 12.5% without indexation), rent-vs-buy-calculator (a purchase made today, so no
// indexation; it sells at the end of whole years and calls year 3 on long-term, which is the same "more than 24 months"
// line), gold-tax-calculator (gold, not property; it shares TB.prop.longer), guides (no calculator on them; the break
// figures they quote are checked against the caps below).
// Rules read from the site's code, not typed here: the long-term line (gain-type.js K.prop months, checked against
// what the property page does at the edge), the 23 July 2024 date (CUT in prop-sale.js), the rates and cess
// (TB.tax.SPECIAL, TB.tax.L.cess), the CII (TB.prop.CII), the 54 / 54EC / 54F caps (probed from the exemption page).
// By-design differences, documented rather than checked as disagreements:
//   - TDS: 1% of the price (or stamp duty value) for a resident seller (property-purchase-tds-calculator, and the
//     property page's hint), the long-term / short-term rate with surcharge by the price and cess on the whole price
//     for a non-resident seller (nri-property-tds-calculator). Neither is the seller's tax.
//   - property-purchase-tds-calculator works TDS on the price by default, with a switch to the higher of price and stamp
//     duty value and a hedge on the page; the property page's hint uses the higher. Compared with the switch on.
//   - nri-property-tds-calculator takes "gain the seller will reinvest" as one figure and applies no 54 / 54EC cap
//     (the box covers both sections); compared only within the caps.
//   - inflation-calculator compares the two options on the gain alone, before cess and with no other income (it says
//     so), so with no other income its lower option can differ from the property page's; compared at an income above
//     the basic exemption.
//   - the guides' "most it saves" figures (₹6,50,000 for 54EC, ₹1.3 crore for 54) are the cap × 13% (12.5% plus cess),
//     without surcharge, as their basis line says; only the caps behind them are checked.
// Cost Inflation Index: one copy, TB.CII in static/t/cii.js. prop-lib.js (TB.prop.CII, the property, gold and
// exemption pages) and goal-inflation.js (the inflation calculator) read it in the browser; tools/property.py and
// tools/goals.py print their tables from it through taxjs.cii(). This test checks the calculators and both printed
// tables follow TB.CII year by year, and that no second copy of the table has crept back into static/, tools/ or data/.
// Known bugs are reported as SKIP with a FIXME and don't fail the run (pattern of tests/cg_crosscheck.js); once fixed,
// the test says so and the FIXME entry should be removed.
//   node taxbachat/_src/tests/property_cg_crosscheck.js [-v]     (build first)
const { chromium } = require("playwright");
const fs = require("fs");
const path = require("path");
const { execFileSync } = require("child_process");
const serve = require("./serve");

const TODAY = new Date("2026-12-18T12:00:00+05:30");   // tax year 2026-27, whatever the real clock or TB_TODAY says
const SRC = path.resolve(__dirname, "..");
const SALE = "2026-10-20";                              // every sale but the holding-period edges: tax year 2026-27

// Known bugs: check key -> note. The check still runs; a pass prints "FIXED?" so the entry can go. None at present.
// (Fixed 2026-12-22: the advance tax page and the other-income plan had no box for a long-term gain taxed at 20% with
// indexation, so the indexed gain went in their 12.5% box and the tax came out low, e.g. ₹2,85,591 against ₹4,56,945.
// Section 3b below keeps that from coming back.)
const FIXME = {};

const HELP = `
  window.__R = function (slug, inp) {
    var F = document.getElementById("tf");
    if (F && TB.T.setRows) TB.T.setRows(inp);
    var v = F ? TB.T.read(F) : { _given: {} };
    Object.keys(inp).forEach(function (k) { v[k] = inp[k]; v._given[k] = inp[k] !== "" && inp[k] != null; });
    return TB.calc[slug](v);
  };
  window.__N = function (slug, inp, key) { var r = __R(slug, inp); return r.empty ? 0 : r.n[key]; };
  // A printed Cost Inflation Index table: cells in (tax year, index) pairs, two or four to a row.
  window.__CIITABLE = function () {
    var out = {};
    document.querySelectorAll("table tr").forEach(function (tr) {
      var c = tr.querySelectorAll("td");
      for (var i = 0; i + 1 < c.length; i += 2) {
        var y = c[i].textContent.trim();
        if (/^\\d{4}-\\d{2}$/.test(y) && /^\\d+$/.test(c[i + 1].textContent.trim())) out[y] = +c[i + 1].textContent.trim();
      }
    });
    return out;
  };
`;

// Dates as YYYY-MM-DD strings, the same month arithmetic as prop-lib.js (a day past the month's end is its last day).
const pad = (n) => (n < 10 ? "0" : "") + n;
const addMonths = (iso, n) => {
  let y = +iso.slice(0, 4), m = +iso.slice(5, 7) - 1 + n; const d = +iso.slice(8, 10);
  y += Math.floor(m / 12); m = ((m % 12) + 12) % 12;
  return y + "-" + pad(m + 1) + "-" + pad(Math.min(d, new Date(Date.UTC(y, m + 1, 0)).getUTCDate()));
};
const shift = (iso, days) => new Date(Date.parse(iso + "T00:00:00Z") + days * 864e5).toISOString().slice(0, 10);
const fy = (iso) => (+iso.slice(5, 7) >= 4 ? +iso.slice(0, 4) : +iso.slice(0, 4) - 1);
const fyName = (y) => y + "-" + String(y + 1).slice(2);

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
  const ev = async (p, rel, fn, arg) => {
    try { return await p.evaluate(`(${fn})(${JSON.stringify(arg)})`); }
    catch (e) { errs.push(rel + ": " + e.message.split("\n")[0]); return null; }
  };
  const results = [];
  const check = (key, ok, detail) => results.push({ key, ok: !!ok, detail });
  const inr = (n) => (typeof n === "number" ? (n < 0 ? "−₹" : "₹") + Math.abs(n).toLocaleString("en-IN") : String(n));
  const near = (a, b) => typeof a === "number" && typeof b === "number" && Math.abs(a - b) <= 1;   // compute() rounds each total

  // ---- the rules, from the site's code
  const CUT = (/var CUT = "(\d{4}-\d{2}-\d{2})"/.exec(fs.readFileSync(path.join(SRC, "static/t/prop-sale.js"), "utf8")) || [])[1];
  if (!CUT) throw new Error("couldn't read CUT from prop-sale.js");
  let K;
  {
    const p = await open("property-capital-gains-calculator/");
    K = await p.evaluate(() => {
      const r = {}; TB.tax.SPECIAL.forEach((s) => { r[s.key] = s.rate; });
      return { flat: r.ltcg112, idx: r.ltcg112idx, cess: TB.tax.L.cess, CII: TB.CII, LATEST: TB.CII_LATEST, propSame: TB.prop.CII === TB.CII && TB.prop.LATEST === TB.CII_LATEST,
        upto: TB.tax.rebateFor(TB.tax.YEAR).upto, std: TB.tax.L.stdNew, basic: TB.tax.slabsFor("new", 35, true, TB.tax.YEAR)[0].to };
    });
    await p.close();
  }
  let N;
  {
    const p = await open("capital-gain-type-finder/");
    N = await p.evaluate(() => TB.gainType({ kind: "prop", bd: "2020-01-01", sd: "2026-01-01" }).months);
    await p.close();
  }
  if (!(N > 0)) throw new Error("couldn't read the long-term line for property from gain-type.js");
  const MAIN = K.upto + 800000, REB = K.upto - 200000, INCOMES = [0, REB, MAIN];   // as in tests/cg_crosscheck.js

  // ---- the sales. pdate, pcost, sprice, stamp (0 = none), sdate.
  const SALES = [
    { id: "idx wins (2015)", pdate: "2015-06-10", pcost: 4500000, sprice: 9000000 },
    { id: "flat wins (2023)", pdate: "2023-05-10", pcost: 5000000, sprice: 9000000 },
    { id: "bought the day before " + CUT, pdate: shift(CUT, -1), pcost: 5000000, sprice: 6000000 },
    { id: "bought on " + CUT, pdate: CUT, pcost: 5000000, sprice: 6000000 },
    { id: "bought after " + CUT, pdate: shift(CUT, 9), pcost: 5000000, sprice: 7000000 },
    { id: "indexed cost above the price (2010)", pdate: "2010-05-01", pcost: 5000000, sprice: 8000000 },
    { id: "sale = cost", pdate: "2018-05-01", pcost: 6000000, sprice: 6000000 },
    { id: "sale = cost, stamp value at 110%", pdate: "2018-05-01", pcost: 6000000, sprice: 6000000, stamp: 6600000 },
    { id: "sale = cost, stamp value over 110%", pdate: "2018-05-01", pcost: 6000000, sprice: 6000000, stamp: 6600001 },
    { id: "short-term", pdate: "2025-08-01", pcost: 5000000, sprice: 6500000 },
    { id: "price under ₹50 lakh, stamp value over", pdate: "2016-04-01", pcost: 2000000, sprice: 4800000, stamp: 5200000 },
    { id: "large gain, surcharge (2012)", pdate: "2012-04-15", pcost: 20000000, sprice: 120000000 }
  ].map((s) => Object.assign({ stamp: 0, sdate: SALE }, s));
  // Holding-period edges: on the date N months on (short-term) and the day after (long-term); month ends; 29 February.
  const EDGES = [];
  [["", addMonths(SALE, -N), SALE], ["month end ", "2024-08-31", addMonths("2024-08-31", N)], ["29 February ", "2024-02-29", addMonths("2024-02-29", N)],
    ["31 January ", "2025-01-31", addMonths("2025-01-31", N)]].forEach(([nm, b, s]) => {
    EDGES.push({ id: nm + "sold " + N + " months on", pdate: b, sdate: s, want: 0 });
    EDGES.push({ id: nm + "sold the day after", pdate: b, sdate: shift(s, 1), want: 1 });
  });
  EDGES.forEach((e) => Object.assign(e, { pcost: 5000000, sprice: 6000000, stamp: 0 }));

  // ---- 1. the property page: every sale at every income, resident and non-resident
  const MAINFN = (sc) => sc.map((s) => {
    const r = __R("property-capital-gains-calculator", { acq: "buy", pdate: s.pdate, pcost: s.pcost, sdate: s.sdate, sprice: s.sprice,
      stamp: s.stamp, tcost: 0, tds: 0, impd_1: "", impa_1: 0, fmv01: 0, stamp01: 0, salary: 0, other: s.inc, ded: 0, age: 35, regime: "new", res: s.res });
    if (r.empty) return { empty: r.emptySub };
    const n = r.n, m = /about (₹[\d,]+) here/.exec(r.hint || "");
    return { lt: n.lt, method: n.method, tax: n.tax, gain: n.gain, gainIdx: n.gainIdx, tax125: n.tax125, taxIdx: n.taxIdx, idxCost: n.idxCost,
      consideration: n.consideration, cmp: (r.cmp || []).map((c) => c.label), tdsHint: m ? +m[1].replace(/[^\d]/g, "") : 0 };
  });
  const scen = [];
  for (const res of ["res", "nr"]) for (const inc of INCOMES) for (const s of SALES) scen.push(Object.assign({ inc, res }, s));
  const edgeScen = EDGES.map((e) => Object.assign({ inc: MAIN, res: "res" }, e));
  let main, edgeMain, example, tableCII;
  {
    const rel = "property-capital-gains-calculator/", p = await open(rel);
    main = await ev(p, rel, MAINFN, scen);
    edgeMain = await ev(p, rel, MAINFN, edgeScen);
    // The worked example the page prints, and the sale it describes run through the page (no other income, new regime).
    example = await p.evaluate(() => {
      const rows = {}; document.querySelectorAll("table tr").forEach((tr) => {
        const c = tr.querySelectorAll("td"); if (c.length === 2) rows[c[0].textContent.trim()] = +c[1].textContent.replace(/[^\d]/g, "");
      });
      const r = __R("property-capital-gains-calculator", { acq: "buy", pdate: "2015-06-10", pcost: 4500000, impd_1: "2019-03-15", impa_1: 500000,
        sdate: "2026-08-20", sprice: 9000000, stamp: 0, tcost: 100000, tds: 0, salary: 0, other: 0, regime: "new", res: "res" });
      const pick = (re) => { const k = Object.keys(rows).find((x) => re.test(x)); return k ? rows[k] : null; };
      return { printed: { flat: pick(/^Tax at 12\.5%/), idx: pick(/^Tax at 20%/), gain: pick(/^Without indexation/), gainIdx: pick(/^With indexation/) },
        page: { flat: r.n.tax125, idx: r.n.taxIdx, gain: r.n.gain, gainIdx: r.n.gainIdx } };
    });
    tableCII = await p.evaluate(() => __CIITABLE());
    await p.close();
  }
  const at = (inc, res, id) => main[scen.findIndex((s) => s.inc === inc && s.res === res && s.id === id)];
  scen.forEach((s, i) => { if (main[i].empty) check("property page works it out|" + s.id + "|" + inr(s.inc) + "|" + s.res, false, main[i].empty); });

  // ---- 2. what the property page does, from the site's own rules
  for (const s of SALES) {
    const r = at(MAIN, "res", s.id), nr = at(MAIN, "nr", s.id), before = s.pdate < CUT;
    if (!r || r.empty) continue;
    const lt = s.sdate > addMonths(s.pdate, N), full = s.stamp * 10 > s.sprice * 11 ? s.stamp : s.sprice, gain = full - s.pcost;
    check("long-term line|" + s.id, r.lt === (lt ? 1 : 0), s.id + ": property page says " + (r.lt ? "long" : "short") + "-term, the " + N + "-month line says " + (lt ? "long" : "short"));
    check("sale price used|" + s.id, r.consideration === full, s.id + ": property page uses " + inr(r.consideration) + ", wanted " + inr(full) + " (stamp duty value counts only above 110% of the price)");
    if (gain <= 0) {
      check("no gain, no tax|" + s.id, r.tax === 0 && nr.tax === 0, s.id + ": tax " + inr(r.tax) + " (resident), " + inr(nr.tax) + " (non-resident)");
      continue;
    }
    if (!lt) continue;
    const offered = r.cmp.length === 2;
    check("both options offered only before " + CUT + "|" + s.id, offered === before, s.id + ": bought " + s.pdate + ", options shown: " + (r.cmp.join(" / ") || "12.5% only"));
    check("non-resident: 12.5% only|" + s.id, nr.method === "flat" && !nr.cmp.length, s.id + ": non-resident method " + nr.method + ", options " + nr.cmp.join(" / "));
    if (!before) { check("bought on or after " + CUT + ": 12.5%|" + s.id, r.method === "flat", s.id + ": method " + r.method); continue; }
    const ic = Math.round(s.pcost * K.CII[fy(s.sdate)] / K.CII[Math.max(2001, fy(s.pdate))]);
    check("indexed cost from TB.prop.CII|" + s.id, r.idxCost === ic, s.id + ": indexed cost " + inr(r.idxCost) + ", wanted " + inr(ic));
    check("the lower option is used|" + s.id, r.tax === Math.min(r.tax125, r.taxIdx) && (r.method === "idx") === (r.taxIdx < r.tax125),
      s.id + ": 12.5% " + inr(r.tax125) + ", 20% indexed " + inr(r.taxIdx) + ", method " + r.method + ", tax " + inr(r.tax));
    if (full - ic < 0) check("indexed cost above the price: no tax with indexation|" + s.id, r.taxIdx === 0 && r.tax === 0 && r.method === "idx",
      s.id + ": indexed cost " + inr(ic) + " over " + inr(full) + "; 20% option " + inr(r.taxIdx) + ", tax " + inr(r.tax) + ", method " + r.method);
    // At ₹20 lakh of other income there is no rebate, and while the income with the gain stays within ₹50 lakh no
    // surcharge: each option is its rate plus cess.
    if (MAIN + gain <= 5e6) {
      const w125 = Math.round(gain * K.flat * (1 + K.cess)), wIdx = Math.round(Math.max(0, full - ic) * K.idx * (1 + K.cess));
      check("from the rates|" + s.id, near(r.tax125, w125) && near(r.taxIdx, wIdx), s.id + " at " + inr(MAIN) + ": 12.5% " + inr(r.tax125) + " (wanted " + inr(w125) +
        "), 20% indexed " + inr(r.taxIdx) + " (wanted " + inr(wIdx) + ")");
    }
  }
  // the edges, against the line read from gain-type.js
  edgeScen.forEach((e, i) => check("holding edge, property page|" + e.id, edgeMain[i] && edgeMain[i].lt === e.want,
    e.id + " (" + e.pdate + " to " + e.sdate + "): property page says " + (edgeMain[i] && (edgeMain[i].lt ? "long" : edgeMain[i].empty || "short")) + "-term, wanted " + (e.want ? "long" : "short")));
  // the worked example
  for (const k of ["flat", "idx", "gain", "gainIdx"])
    check("worked example|" + k, example.printed[k] != null && example.printed[k] === example.page[k], "property page prints " + inr(example.printed[k]) + " for " + k + ", its sums give " + inr(example.page[k]));

  // ---- 3. the other pages, per sale and income
  const useG = (m) => (m.method === "idx" ? Math.max(0, m.gainIdx) : Math.max(0, m.gain));
  const OTHERS = {
    // The gain the property page shows, taxed the way it chose; nothing reinvested.
    "capital-gains-exemption-calculator/": (sc) => sc.map((s) => {
      if (!s.m.lt || s.m.method === "none") return null;
      const g = s.useG; if (g <= 0) return 0;
      const r = __R("capital-gains-exemption-calculator", { gain: g, rate: s.m.method === "idx" ? "idx" : "flat", asset: "land", sdate: s.sdate, net: 0,
        newhouse: 0, cgas: 0, bonds: 0, newagri: 0, salary: 0, other: s.inc, ded: 0, age: 35, regime: "new", res: s.res });
      return r.empty ? null : r.n.taxFull;
    }),
    "income-tax-calculator/": (sc) => sc.map((s) => {
      if (s.res !== "res" || s.m.method === "none") return null;
      const k = !s.m.lt ? "stcgslab" : s.m.method === "idx" ? "ltcg112idx" : "ltcg112";
      const run = (g) => __N("income-tax-calculator", { oth: s.inc, regime: "new", [k]: g ? s.useG : 0 }, "newTax");
      return run(1) - run(0);
    }),
    "itr-filing-guide/": (sc) => sc.map((s) => {
      if (s.res !== "res" || s.m.method === "none") return null;
      const k = !s.m.lt ? "stcgslab" : s.m.method === "idx" ? "ltcg112idx" : "ltcg112";
      const run = (g) => __N("itr-filing-guide", { res: "res", oth: s.inc, regime: "new", [k]: g ? s.useG : 0 }, "tax");
      return run(1) - run(0);
    }),
    // A long-term gain goes in the 20% indexed box when the property page chose indexation, else in the 12.5% box.
    "advance-tax-calculator/": (sc) => sc.map((s) => {
      if (s.res !== "res" || s.m.method === "none") return null;
      const idx = s.m.method === "idx";
      const run = (g) => __N("advance-tax-calculator", { how: "inc", other: s.inc + (g && !s.m.lt ? s.useG : 0), regime: "new", res: "res", tds: 0,
        ltcg112: g && s.m.lt && !idx ? s.useG : 0, ltcg112idx: g && idx ? s.useG : 0 }, "net");
      return run(1) - run(0);
    }),
    "pro-other-income-plan/": (sc) => sc.map((s) => {
      if (s.res !== "res" || s.m.method === "none") return null;
      const idx = s.m.method === "idx";
      const run = (g) => __R("pro-other-income-plan", { gross: s.inc + TB.tax.L.stdNew, regime: "new", age: 35,
        oiOtherSt: g && !s.m.lt ? s.useG : 0, oiOtherLt: g && s.m.lt && !idx ? s.useG : 0, oiOtherLtIdx: g && idx ? s.useG : 0 });
      const a = run(1), b = run(0);
      return a.empty ? null : a.n.base - (b.empty ? 0 : b.n.base);
    }),
    // The seller's own tax, worked out for a lower deduction certificate: non-resident only.
    "nri-property-tds-calculator/": (sc) => sc.map((s) => {
      if (s.res !== "nr") return null;
      const r = __R("nri-property-tds-calculator", { price: s.sprice, sdv: s.stamp, cost: s.pcost, exp: 0, ex: 0, oinc: s.inc, sreg: "new",
        term: s.m.lt ? "lt" : "st", nopan: false, buyer: "ind", pd: "" });
      return r.empty ? null : r.n.taxOnGain;
    })
  };
  const cases = scen.map((s, i) => Object.assign({}, s, { m: main[i], useG: main[i].empty ? 0 : useG(main[i]) })).filter((s) => !s.m.empty);
  const got = {};
  for (const [rel, fn] of Object.entries(OTHERS)) {
    const p = await open(rel);
    got[rel] = (await ev(p, rel, fn, cases)) || cases.map(() => null);
    await p.close();
  }
  const table = [];
  cases.forEach((s, i) => {
    const line = [inr(s.inc) + " " + s.res + ", " + s.id + ": " + inr(s.m.tax) + " (" + s.m.method + ", gain " + inr(s.useG) + ")"];
    for (const rel of Object.keys(OTHERS)) {
      const v = got[rel][i];
      if (v === null) continue;
      line.push(rel.replace(/\/$/, "") + "=" + inr(v));
      check(s.id + "|" + inr(s.inc) + "|" + rel, v === s.m.tax, s.res + ", " + inr(s.inc) + " other income, " + s.id + ": " + rel + " says " + inr(v) +
        ", property-capital-gains-calculator says " + inr(s.m.tax) + " (" + s.m.method + ", gain " + inr(s.useG) + ")");
    }
    table.push(line.join("\n      "));
  });
  // ---- 3b. regression (the 20% indexed box on the advance tax page and the other-income plan, 2026-12-22)
  // Where indexation wins, the indexed gain in the 12.5% box gives less tax than the property page, and in the 20% box
  // the same: the two boxes are taxed apart. Every resident sale where indexation wins, at every income.
  {
    const idxCases = cases.filter((s) => s.res === "res" && s.m.method === "idx" && s.useG > 0);
    check("regression: sales where indexation wins|property page", idxCases.length >= 3, idxCases.length + " resident sales where indexation wins, with a gain");
    for (const rel of ["advance-tax-calculator/", "pro-other-income-plan/"]) {
      const p = await open(rel);
      const v = await ev(p, rel, (sc) => sc.map((s) => {
        const adv = location.pathname.indexOf("advance-tax") >= 0;
        const run = (k, g) => adv
          ? __N("advance-tax-calculator", { how: "inc", other: s.inc, regime: "new", res: "res", tds: 0, ltcg112: 0, ltcg112idx: 0, [k]: g }, "net")
          : (function () { const r = __R("pro-other-income-plan", { gross: s.inc + TB.tax.L.stdNew, regime: "new", age: 35, oiOtherSt: 0, oiOtherLt: 0, oiOtherLtIdx: 0,
            [k === "ltcg112" ? "oiOtherLt" : "oiOtherLtIdx"]: g }); return r.empty ? 0 : r.n.base; })();
        const z = run("ltcg112", 0);
        return [run("ltcg112", s.useG) - z, run("ltcg112idx", s.useG) - z];
      }), idxCases);
      const label = { "advance-tax-calculator/": "ltcg112idx", "pro-other-income-plan/": "oiOtherLtIdx" }[rel];
      idxCases.forEach((s, i) => {
        const x = v && v[i];
        check("regression: 20% indexed box|" + s.id + "|" + inr(s.inc) + "|" + rel, x && x[1] === s.m.tax && x[0] < x[1],
          inr(s.inc) + ", " + s.id + ": " + rel + " gain of " + inr(s.useG) + " in " + label + " " + inr(x && x[1]) + " (property page " + inr(s.m.tax) +
          "), in the 12.5% box " + inr(x && x[0]) + " (should be less)");
      });
      // The form has the box (a field with that id), so a visitor can enter it.
      const has = await p.evaluate((id) => !!document.getElementById(id), label);
      check("regression: the form has the 20% indexed box|" + rel, has, rel + " has no #" + label + " field");
      await p.close();
    }
  }
  // The property page's "Advance tax on the gain" link: opened from a real result, it fills the advance tax page with
  // the gain in the box for the rate the property page used, and that page's tax goes up by the property page's tax.
  {
    const pick = ["idx wins (2015)", "flat wins (2023)", "short-term", "large gain, surcharge (2012)"];
    const want = { "idx wins (2015)": "ltcg112idx", "flat wins (2023)": "ltcg112", "short-term": "other", "large gain, surcharge (2012)": "ltcg112idx" };
    for (const id of pick) {
      const s = cases.find((c) => c.res === "res" && c.inc === MAIN && c.id === id);
      if (!s) { check("advance tax link|" + id, false, "no such sale"); continue; }
      if (id === "large gain, surcharge (2012)" && s.m.method !== "idx") want[id] = "ltcg112";
      const q = new URLSearchParams({ acq: "buy", pdate: s.pdate, pcost: s.pcost, sdate: s.sdate, sprice: s.sprice, salary: 0, other: s.inc, regime: "new", res: "res", age: 35 });
      const pp = await open("property-capital-gains-calculator/?" + q.toString());
      let href = null;
      try {
        await pp.waitForFunction(() => { const a = document.querySelector("#tnext a[data-href0]"); return a && a.getAttribute("href").indexOf("?") > 0; }, null, { timeout: 5000 });
        href = await pp.evaluate(() => document.querySelector("#tnext a[data-href0]").getAttribute("href"));
      } catch (e) { errs.push("property page link, " + id + ": " + e.message.split("\n")[0]); }
      await pp.close();
      if (!href) { check("advance tax link|" + id, false, "the link carries no figures"); continue; }
      const lq = new URLSearchParams(href.split("?")[1]), k = want[id];
      const gotG = k === "other" ? +lq.get("other") - s.inc : +lq.get(k);
      const other = ["ltcg112", "ltcg112idx"].filter((x) => x !== k && lq.get(x));
      check("advance tax link: the right box|" + id, gotG === s.useG && !other.length && lq.get("how") === "inc",
        id + ": link " + href + "; wanted " + k + " = " + inr(s.useG) + (other.length ? ", and nothing in " + other.join(", ") : ""));
      const ap = await open("advance-tax-calculator/" + href.slice(href.indexOf("?")));
      const d = await ev(ap, "advance-tax-calculator/", (x) => {
        const withIt = __R("advance-tax-calculator", {});
        const without = __R("advance-tax-calculator", x.k === "other" ? { other: x.inc } : { [x.k]: 0 });
        return [withIt.empty ? null : withIt.n.net, without.empty ? 0 : without.n.net];
      }, { k, inc: s.inc });
      await ap.close();
      check("advance tax link: the tax matches|" + id, d && d[0] - d[1] === s.m.tax,
        id + ": the advance tax page opened from the link adds " + inr(d && d[0] - d[1]) + ", the property page says " + inr(s.m.tax));
    }
  }
  // Both options, put straight into the income tax calculator: the 12.5% and 20% figures the property page compares.
  {
    const rel = "income-tax-calculator/", p = await open(rel);
    const both = cases.filter((s) => s.res === "res" && s.m.cmp.length === 2);
    const v = await ev(p, rel, (sc) => sc.map((s) => {
      const run = (k, g) => __N("income-tax-calculator", { oth: s.inc, regime: "new", [k]: g }, "newTax");
      return [run("ltcg112", Math.max(0, s.m.gain)) - run("ltcg112", 0), run("ltcg112idx", Math.max(0, s.m.gainIdx)) - run("ltcg112idx", 0)];
    }), both);
    both.forEach((s, i) => check("both options|" + s.id + "|" + inr(s.inc) + "|" + rel, v && v[i][0] === s.m.tax125 && v[i][1] === s.m.taxIdx,
      inr(s.inc) + ", " + s.id + ": income tax calculator 12.5% " + inr(v && v[i][0]) + " / 20% " + inr(v && v[i][1]) + ", property page " + inr(s.m.tax125) + " / " + inr(s.m.taxIdx)));
    await p.close();
  }

  // ---- 4. the exemption page: the property page's gain wiped out by bonds or a house; the caps
  let caps;
  {
    const rel = "capital-gains-exemption-calculator/", p = await open(rel);
    // The caps, read from the page's sums: far more invested than any cap.
    caps = await p.evaluate(() => {
      const b = { rate: "flat", sdate: "2026-10-20", cgas: 0, newagri: 0, salary: 0, other: 0, regime: "new", res: "res", owned: "0" };
      const R = (x) => __R("capital-gains-exemption-calculator", Object.assign({}, b, x)).n;
      const e54 = R({ gain: 5e9, asset: "house", newhouse: 5e9, bonds: 0, net: 0 }).e54;
      const e54ec = R({ gain: 5e9, asset: "land", newhouse: 0, bonds: 5e9, net: 0 }).e54ec;
      const G = 5e9, Nn = 6e9, e54f = R({ gain: G, asset: "land", newhouse: 5e10, bonds: 0, net: Nn }).e54f;
      return { c54: e54, c54ec: e54ec, c54f: Math.round(e54f * Nn / G) };
    });
    const lt = cases.filter((s) => s.res === "res" && s.inc === MAIN && s.m.lt && s.useG > 0);
    const v = await ev(p, rel, (sc) => sc.map((s) => {
      const b = { rate: s.m.method === "idx" ? "idx" : "flat", sdate: s.sdate, newhouse: 0, cgas: 0, bonds: 0, newagri: 0, salary: 0, other: s.inc, regime: "new", res: "res" };
      const bonds = __R("capital-gains-exemption-calculator", Object.assign({}, b, { gain: s.useG, asset: "land", bonds: s.useG })).n;
      const house = __R("capital-gains-exemption-calculator", Object.assign({}, b, { gain: s.useG, asset: "house", newhouse: s.useG })).n;
      const f = __R("capital-gains-exemption-calculator", Object.assign({}, b, { gain: s.useG, asset: "land", net: s.sprice, newhouse: s.sprice })).n;
      return { bonds: [bonds.exempt, bonds.tax, bonds.saved, bonds.taxFull], house: [house.exempt, house.tax, house.saved, house.taxFull], f: [f.exempt, f.tax] };
    }), lt);
    lt.forEach((s, i) => {
      const x = v && v[i]; if (!x) return;
      const w54ec = Math.min(s.useG, caps.c54ec), whole = w54ec === s.useG;
      check("54EC bonds = the gain|" + s.id, x.bonds[0] === w54ec && (x.bonds[1] === 0) === whole && (!whole || x.bonds[2] === s.m.tax) && x.bonds[3] === s.m.tax,
        s.id + ": exempt " + inr(x.bonds[0]) + " of " + inr(s.useG) + " (wanted " + inr(w54ec) + ", the cap " + inr(caps.c54ec) + "), tax left " + inr(x.bonds[1]) + ", saved " + inr(x.bonds[2]) +
        ", tax with nothing reinvested " + inr(x.bonds[3]) + " (property page tax " + inr(s.m.tax) + ")");
      check("54 house = the gain: no tax|" + s.id, x.house[0] === s.useG && x.house[1] === 0 && x.house[2] === s.m.tax,
        s.id + ": exempt " + inr(x.house[0]) + ", tax left " + inr(x.house[1]) + ", saved " + inr(x.house[2]) + " (property page tax " + inr(s.m.tax) + ")");
      const w54f = Math.round(s.useG * Math.min(s.sprice, caps.c54f) / s.sprice);   // the share of the net price invested, up to the cap
      check("54F, whole net price into a house|" + s.id, x.f[0] === w54f && (x.f[1] === 0) === (w54f === s.useG), s.id + ": exempt " + inr(x.f[0]) + " (wanted " + inr(w54f) +
        ", the cap " + inr(caps.c54f) + " of a " + inr(s.sprice) + " net price), tax left " + inr(x.f[1]));
    });
    await p.close();
  }
  // The break pages behind the guides: their "most it saves" is cap × rate.
  const brk = JSON.parse(execFileSync("python3", ["-c",
    "import json,sys; sys.path.insert(0,'.'); from data.home_invest import B; print(json.dumps({b['slug']: [b.get('upto'), b.get('rate')] for b in B}))"], { cwd: SRC, encoding: "utf8" }));
  for (const [slug, cap, name] of [["section-54-new-house", caps.c54, "54"], ["section-54ec-bonds", caps.c54ec, "54EC"], ["section-54f-house-from-any-asset", caps.c54f, "54F"]]) {
    const b = brk[slug], c = b && b[1] ? Math.round(b[0] / b[1]) : null;
    check("cap|" + name, c === cap, "section " + name + ": the exemption page caps at " + inr(cap) + ", the " + slug + " break works its figure on " + inr(c));
  }

  // ---- 5. the holding period: gain-type finder against the property page, every sale and every edge
  {
    const rel = "capital-gain-type-finder/", p = await open(rel);
    const all = SALES.concat(EDGES);
    const v = await ev(p, rel, (sc) => sc.map((s) => { const r = __R("capital-gain-type-finder", { kind: "prop", bd: s.pdate, sd: s.sdate, inh: false, pd: "" }); return r.empty ? null : r.n.long; }), all);
    const mainLt = SALES.map((s) => at(MAIN, "res", s.id).lt).concat(edgeMain.map((x) => x.lt));
    all.forEach((s, i) => check("holding period|" + s.id + "|" + rel, v && v[i] === mainLt[i], s.id + " (" + s.pdate + " to " + s.sdate + "): " + rel + " says " +
      (v && v[i] === 1 ? "long" : "short") + "-term, the property page " + (mainLt[i] ? "long" : "short") + "-term"));
    // Inherited: the previous owner's date counts on both pages.
    const inh = await ev(p, rel, () => __R("capital-gain-type-finder", { kind: "prop", bd: "2025-11-01", sd: "2026-10-20", inh: true, pd: "2015-01-01" }).n.long);
    check("holding period|inherited|" + rel, inh === 1, "inherited 1 November 2025 from an owner who bought in 2015, sold 20 October 2026: " + rel + " says " + (inh ? "long" : "short") + "-term");
    await p.close();
  }
  {
    const rel = "nri-property-tds-calculator/", p = await open(rel);
    const t = await p.evaluate(() => document.getElementById("tf").textContent);
    check("holding period|nri-property-tds-calculator label", t.indexOf("Over " + N + " months") >= 0, "the term switch on " + rel + " should say “Over " + N + " months”");
    // the exemption page, non-resident, with a reinvestment inside the 54EC cap: the NRI page's seller tax agrees
    const s = SALES[0], m = at(MAIN, "nr", s.id), ex = Math.min(caps.c54ec, Math.round(m.gain / 2));
    const a = await ev(p, rel, (x) => __R("nri-property-tds-calculator", { price: x.sprice, sdv: 0, cost: x.pcost, exp: 0, ex: x.ex, oinc: x.inc, sreg: "new", term: "lt", buyer: "ind", pd: "" }).n.taxOnGain,
      Object.assign({ ex, inc: MAIN }, s));
    await p.close();
    const q = await open("capital-gains-exemption-calculator/");
    const b = await ev(q, "capital-gains-exemption-calculator/", (x) => __R("capital-gains-exemption-calculator", { gain: x.g, rate: "flat", asset: "land", sdate: x.sdate, net: 0, newhouse: 0, cgas: 0,
      bonds: x.ex, newagri: 0, salary: 0, other: x.inc, regime: "new", res: "nr" }).n.tax, { g: m.gain, ex, sdate: s.sdate, inc: MAIN });
    await q.close();
    check("non-resident, part reinvested|" + s.id, a === b, s.id + ", " + inr(ex) + " into 54EC bonds, non-resident: nri-property-tds-calculator " + inr(a) + ", exemption page " + inr(b));
  }

  // ---- 6. buyer's TDS: the property page's hint against the purchase TDS page (higher of price and stamp value)
  {
    const rel = "property-purchase-tds-calculator/", p = await open(rel);
    const v = await ev(p, rel, (sc) => sc.map((s) => {
      const r = __R("property-purchase-tds-calculator", { price: s.sprice, sdv: s.stamp, basis: "high", land: "bld", res: "res", ss_1: 0, bs_1: 0, dt_1: "", am_1: 0, sp_1: "y" });
      return r.n.tds;
    }), SALES);
    // The property page gives the hint only with a gain (a sale with no gain returns before it), so only those.
    SALES.forEach((s, i) => { const h = at(MAIN, "res", s.id).tdsHint; if (!(at(MAIN, "res", s.id).gain > 0)) return;
      check("buyer's TDS|" + s.id, v && v[i] === h, s.id + " (price " + inr(s.sprice) + ", stamp value " + inr(s.stamp) + "): " + rel + " " + inr(v && v[i]) + ", property page hint " + inr(h)); });
    await p.close();
  }

  // ---- 7. inflation calculator: indexed cost, the two gains and the lower option; and every page follows cii.js
  let ciiInf = {};
  {
    const rel = "inflation-calculator/", p = await open(rel);
    const idx = SALES.filter((s) => s.pdate < CUT && s.sdate > addMonths(s.pdate, N) && s.stamp === 0 && s.sprice > s.pcost);
    const v = await ev(p, rel, (sc) => sc.map((s) => __R("inflation-calculator", { mode: "cii", cost: s.pcost, ibuy: s.ibuy, isell: s.isell, sale: s.sprice }).n),
      idx.map((s) => Object.assign({ ibuy: fyName(Math.max(2001, fy(s.pdate))), isell: fyName(fy(s.sdate)) }, s)));
    idx.forEach((s, i) => {
      const n = v && v[i], m = at(MAIN, "res", s.id); if (!n) return;
      check("indexed cost|" + s.id + "|" + rel, n.ic === m.idxCost, s.id + ": " + rel + " " + inr(n.ic) + ", property page " + inr(m.idxCost));
      check("gains|" + s.id + "|" + rel, n.g1 === Math.max(0, m.gain) && n.g2 === Math.max(0, m.gainIdx), s.id + ": " + rel + " " + inr(n.g1) + " / " + inr(n.g2) +
        ", property page " + inr(m.gain) + " / " + inr(m.gainIdx));
      if (MAIN + Math.max(0, m.gain) <= 5e6) {   // no surcharge: the lower option, with cess, is the property page's tax
        const lowIdx = n.t2 < n.t1, w = Math.round(Math.min(n.t1, n.t2) * (1 + K.cess));
        check("lower option|" + s.id + "|" + rel, lowIdx === (m.method === "idx") && near(w, m.tax), s.id + " at " + inr(MAIN) + ": " + rel + " picks " + (lowIdx ? "20% indexed" : "12.5%") +
          ", " + inr(w) + " with cess; property page " + m.method + ", " + inr(m.tax));
      }
    });
    ciiInf = await p.evaluate((last) => {
      const out = {}; for (let y = 2001; y <= last; y++) {
        const a = y + "-" + String(y + 1).slice(2), r = __R("inflation-calculator", { mode: "past", src: "cii", pamt: 100, ifrom: a, ito: a });
        out[a] = r.empty ? null : +(r.rows.find((x) => x && /^Index in/.test(x[0])) || [])[1];
      }
      return { calc: out, page: __CIITABLE() };
    }, K.LATEST);
    await p.close();
  }
  {
    const years = Object.keys(K.CII).map(Number);
    check("CII years|TB.CII", years[0] === 2001 && years[years.length - 1] === K.LATEST && years.length === K.LATEST - 2000,
      "TB.CII runs " + years[0] + " to " + years[years.length - 1] + " (" + years.length + " years), TB.CII_LATEST is " + K.LATEST);
    check("CII read from cii.js|prop-lib.js", K.propSame, "TB.prop.CII / TB.prop.LATEST are not TB.CII / TB.CII_LATEST");
    const diffs = [], printed = [];
    years.forEach((y) => {
      const a = fyName(y), w = K.CII[y];
      if (ciiInf.calc[a] !== w) diffs.push(a + ": inflation calculator " + ciiInf.calc[a] + ", TB.CII " + w);
      if (a in ciiInf.page && ciiInf.page[a] !== w) diffs.push(a + ": inflation page table " + ciiInf.page[a] + ", TB.CII " + w);
      if (a in tableCII) { printed.push(a); if (tableCII[a] !== w) diffs.push(a + ": property page table " + tableCII[a] + ", TB.CII " + w); }
    });
    check("CII follows cii.js|goal-inflation.js, tools/property.py, tools/goals.py", !diffs.length, diffs.join("; "));
    // No second copy: a table entry for the latest year ("2026-27", 384 or 2026: 384) outside cii.js.
    const la = fyName(K.LATEST), lv = K.CII[K.LATEST], copies = [];
    const entry = new RegExp("[\"']" + la + "[\"']\\s*,\\s*[\"']?" + lv + "\\b|\\b" + K.LATEST + "\\s*:\\s*" + lv + "\\b");
    const walk = (d) => fs.readdirSync(d, { withFileTypes: true }).forEach((e) => {
      const f = path.join(d, e.name);
      if (e.isDirectory()) walk(f);
      else if (/\.(js|py)$/.test(e.name) && f !== path.join(SRC, "static/t/cii.js") && entry.test(fs.readFileSync(f, "utf8"))) copies.push(path.relative(SRC, f));
    });
    ["static", "tools", "data"].forEach((d) => walk(path.join(SRC, d)));
    check("CII one copy|static/t/cii.js", !copies.length, "a CII table entry for " + la + " outside static/t/cii.js: " + copies.join(", "));
    check("CII tables printed|both pages", Object.keys(ciiInf.page).length === years.length && printed.length > 0 && printed.indexOf(fyName(K.LATEST)) >= 0,
      "inflation page prints " + Object.keys(ciiInf.page).length + " years, property page " + printed.length + " (" + printed.join(", ") + ")");
  }

  // ---- 9. home-sale-net-proceeds-calculator (round 61): the same sale, no loan and no costs. Its tax is the property
  // page's; its TDS is the purchase TDS page's (higher of price and stamp value) for a resident and the NRI page's for a
  // non-resident; net after tax is the price less the tax; with bonds set aside, the tax left is the exemption page's
  // (never more: it takes the lower of the 12.5% and the indexed route after the exemption, as the property page does
  // before it; equal when the bonds cover the whole gain).
  {
    const HS = "home-sale-net-proceeds-calculator";
    const base = (s) => ({ asset: "land", acq: "buy", pdate: s.pdate, pcost: s.pcost, sdate: s.sdate, sprice: s.sprice, stamp: s.stamp,
      impd_1: "", impa_1: 0, fmv01: 0, stamp01: 0, loan: 0, brok: 0, ocost: 0, salary: 0, other: s.inc, ded: 0, age: 35, regime: "new", res: s.res,
      newhouse: 0, cgas: 0, owned: "0", two: false, lowcert: false });
    const ltc = cases.filter((s) => s.m.lt && s.useG > 0);
    let hs, hsB;
    {
      const rel = HS + "/", p = await open(rel);
      hs = await ev(p, rel, (sc) => sc.map((s) => { const r = __R("home-sale-net-proceeds-calculator", Object.assign(s.b, { bonds: 0 })); return r.empty ? null : r.n; }),
        cases.map((s) => ({ b: base(s) })));
      hsB = await ev(p, rel, (sc) => sc.map((s) => { const r = __R("home-sale-net-proceeds-calculator", Object.assign(s.b, { bonds: s.bonds })); return r.empty ? null : r.n; }),
        ltc.map((s) => ({ b: base(s), bonds: Math.min(s.useG, caps.c54ec) })));
      await p.close();
    }
    let tdsR, tdsN, exT;
    {
      const rel = "property-purchase-tds-calculator/", p = await open(rel);
      tdsR = await ev(p, rel, (sc) => sc.map((s) => __R("property-purchase-tds-calculator", { price: s.sprice, sdv: s.stamp, basis: "high", land: "bld", res: "res",
        ss_1: 0, bs_1: 0, dt_1: "", am_1: 0, sp_1: "y" }).n.tds), cases);
      await p.close();
    }
    {
      const rel = "nri-property-tds-calculator/", p = await open(rel);
      tdsN = await ev(p, rel, (sc) => sc.map((s) => __R("nri-property-tds-calculator", { price: s.sprice, sdv: s.stamp, cost: 0, exp: 0, ex: 0, oinc: 0, sreg: "new",
        term: s.m.lt ? "lt" : "st", buyer: "ind", pd: s.sdate }).n.tds), cases);
      await p.close();
    }
    {
      const rel = "capital-gains-exemption-calculator/", p = await open(rel);
      exT = await ev(p, rel, (sc) => sc.map((s) => __R("capital-gains-exemption-calculator", { gain: s.useG, rate: s.m.method === "idx" ? "idx" : "flat", asset: "land",
        sdate: s.sdate, net: 0, newhouse: 0, cgas: 0, bonds: Math.min(s.useG, s.cap), newagri: 0, salary: 0, other: s.inc, ded: 0, age: 35, regime: "new", res: s.res }).n.tax),
        ltc.map((s) => Object.assign({ cap: caps.c54ec }, s)));
      await p.close();
    }
    cases.forEach((s, i) => {
      const n = hs && hs[i], tag = s.id + "|" + inr(s.inc) + "|" + s.res;
      if (!n) { check(HS + " works it out|" + tag, false, "no answer"); return; }
      const wantTds = s.res === "nr" ? tdsN && tdsN[i] : tdsR && tdsR[i];
      check(HS + " tax|" + tag, n.tax === s.m.tax, tag + ": " + HS + " " + inr(n.tax) + ", property page " + inr(s.m.tax));
      check(HS + " TDS|" + tag, n.tds === wantTds, tag + ": " + HS + " " + inr(n.tds) + ", " + (s.res === "nr" ? "NRI" : "purchase") + " TDS page " + inr(wantTds));
      check(HS + " net = price − tax|" + tag, n.net === s.sprice - s.m.tax && n.cash === s.sprice - n.tds && n.due === n.tax - n.tds,
        tag + ": net " + inr(n.net) + " (want " + inr(s.sprice - s.m.tax) + "), cash " + inr(n.cash) + ", due " + inr(n.due));
    });
    ltc.forEach((s, i) => {
      const n = hsB && hsB[i], e = exT && exT[i], tag = s.id + "|" + inr(s.inc) + "|" + s.res, whole = Math.min(s.useG, caps.c54ec) === s.useG;
      if (!n) { check(HS + " with bonds works it out|" + tag, false, "no answer"); return; }
      check(HS + " bonds: exemption page tax|" + tag, whole ? n.tax === e : n.tax <= e,
        tag + ": " + inr(Math.min(s.useG, caps.c54ec)) + " in bonds, " + HS + " tax " + inr(n.tax) + ", exemption page " + inr(e) + (whole ? " (should be equal)" : " (should be no more)"));
    });
  }

  // ---- 8. Ask: a property gain gets no listed-share tax figure, and the property calculator
  {
    const rel = "ask/", p = await open(rel);
    const a = await ev(p, rel, () => {
      if (TB.ask.warm) TB.ask.warm();
      return ["How much tax on a gain of 30 lakh from selling my flat after 5 years?", "tax on 30 lakh capital gain on land"].map((q) => {
        const r = TB.ask.answer(q);
        return { q, tax: r && r.tax ? r.tax.kind : null, tools: ((r && r.tools) || []).map((t) => t.slug || t).slice(0, 3) };
      });
    });
    (a || []).forEach((x) => check("ask|" + x.q, !x.tax && x.tools.indexOf("property-capital-gains-calculator") >= 0,
      "“" + x.q + "”: tax figure " + (x.tax || "none") + ", tools " + x.tools.join(", ")));
    await p.close();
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
      else console.log("FIXED? " + r.key.replace(/\|/g, " / ") + "\n     " + fx + "\n     It passes now: remove its FIXME entry in tests/property_cg_crosscheck.js.");
    } else if (!r.ok) { fails++; console.log("FAIL " + r.key.replace(/\|/g, " / ") + ": " + r.detail); }
  }
  Object.keys(FIXME).filter((k) => !seen.has(k)).forEach((k) => console.log("FIXME entry matches no check (remove it): " + k));
  if (process.argv.includes("-v")) {
    console.log("\nLong-term after " + N + " months; indexation for property bought before " + CUT + "; 12.5% / 20%, cess " + K.cess * 100 + "%; caps 54 " +
      inr(caps.c54) + ", 54EC " + inr(caps.c54ec) + ", 54F " + inr(caps.c54f));
    console.log("Tax the sale adds (property page first, then the pages that take it):\n  " + table.join("\n  "));
  }
  console.log(`property capital gains cross-check: ${1 + Object.keys(OTHERS).length + 6} pages, ${SALES.length} sales × ${INCOMES.length} incomes × 2 residencies, ` +
    `${EDGES.length} holding edges; ${results.length} checks, ${fails} failed, ${skipped} known-bug checks skipped (FIXME above)`);
  process.exit(fails ? 1 : 0);
})();
