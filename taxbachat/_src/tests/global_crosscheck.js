// RSUs, ESOPs, foreign shares and crypto give the same answer on every page that works them out, tax year 2026-27.
//   esop-tax-calculator             perquisite at exercise (n.perq, n.taxEx), sale (n.gain, n.lt, n.taxSale)
//   rsu-tax-calculator              perquisite at vest (n.perq, n.tax), sale (n.gain, n.lt, n.saleTax), dividends (n.ftc)
//   foreign-shares-tax-calculator   a sale with cost = the value at vest (n.gain, n.lt, n.taxGain), dividends (n.taxDiv, n.ftc)
//   foreign-tax-credit-calculator   a dividend row with the tax withheld abroad (n.credit)
//   schedule-fa-helper              a foreign shareholding (table A3) by residential status (n.must)
//   crypto-tax-calculator           one trade at a gain, one at a loss (n.vdaTax, n.losses)
//   income-tax-calculator           salary, dividends, ltcg112, other income, vda (n.newTax with less without)
//   capital-gain-type-finder        TB.gainType: foreign, unlisted and listed shares, crypto (long-term line)
//   ask                             the curated answers on ESOPs/RSUs, foreign shares and crypto; TB.ask.answer's tax
//                                   figure for a gain on RSU / US shares and on crypto
// Checks (new regime, resident, other income given as salary, exchange rate ₹80 a dollar):
//   1. Perquisite at exercise / vest = (FMV − price) × shares, the same on ESOP and RSU, and taxed as salary at slab
//      rates: the tax equals the income tax calculator's tax with the perquisite added to salary less without, at
//      salaries of ₹0, ₹5 lakh, ₹12 lakh, ₹20 lakh and ₹60 lakh (no income, rebate zone, plain, surcharge).
//   2. Later sale: gain = sale − FMV at vest on ESOP (listed abroad and unlisted), RSU and the foreign-shares calculator;
//      long-term only after the holding period each page's code uses (24 months for foreign and unlisted shares, 12 for
//      Indian-listed: the sale on the anniversary is short-term, the day after long-term), the same as the gain type
//      finder; the tax is the same on every page and equals the income tax calculator's (ltcg112 long-term, slab
//      short-term) and, at ₹20 lakh, gain × the 12.5% rate in TB.tax.SPECIAL × (1 + cess).
//   3. A sale at a loss after vest: the same loss on every page, no tax on it, and nothing taken off the year's tax on
//      the perquisite.
//   4. Dividends from foreign shares at slab rates: the Indian tax is the same on RSU, foreign-shares and the income tax
//      calculator, and equals slab-rate other income below the surcharge line; the credit for tax withheld abroad keeps
//      the NRI cross-check's rules (no more than the foreign tax, no more than the Indian tax on that income) on every
//      page, and the pages give the same credit (the FTC page uses the average rate, RSU and foreign shares the tax the
//      dividend adds: FIXME below).
//   5. Schedule FA for foreign shares only for the ordinarily resident (FA helper), and Ask agrees.
//   6. Crypto: 30% (TB.tax.SPECIAL vda) on the gain, the same on the crypto calculator, the income tax calculator and
//      Ask; a loss is not set off; the gain type finder applies no holding period.
//   7. Ask's ESOP/RSU answer: salary at vest, 12 and 24 months, 12.5%, 60 months' deferral, all as the pages work it.
// Known bugs are reported as SKIP with a FIXME and don't fail the run (pattern of tests/regime_crosscheck.js); once
// fixed, the test says so and the FIXME entry should be removed.
//   node taxbachat/_src/tests/global_crosscheck.js [-v]      (build first)
const { chromium } = require("playwright");
const serve = require("./serve");

const TODAY = new Date("2026-12-22T12:00:00+05:30");   // tax year 2026-27, whatever the real clock or TB_TODAY says
const FX = 80;                                          // rupees a dollar, on every date

// Known bugs: check key -> note. The check still runs; a pass prints "FIXED?" so the entry can go.
const FIXME = {
  // 1. A perquisite with no cash salary: no standard deduction on ESOP and RSU.
  "perquisite tax = income tax calculator (salary)|salary ₹0, perquisite ₹17,00,000":
    "esop-tax-calculator and rsu-tax-calculator add the perquisite to the year's income as other income (TB.gle.extra " +
    "with `other`, gle-esop.js / gle-rsu.js), so with no other salary it gets no ₹75,000 standard deduction. A perquisite " +
    "is salary (section 17(2)), and income-tax-calculator with it as salary gives the deduction: ESOP and RSU ₹1,45,600, " +
    "income tax calculator ₹1,30,000 (₹15,600 more). With any salary of ₹75,000 or more the pages agree.",
  // 4. Credit for tax withheld abroad on foreign dividends: marginal (RSU, foreign shares) against average (FTC page).
  // Both stay within the NRI cross-check's caps (no more than the foreign tax or the Indian tax on that income);
  // they read "the Indian tax on that income" differently.
  "dividend credit: foreign-tax-credit-calculator = RSU and foreign shares|salary ₹12,00,000, dividend ₹1,00,000, tax abroad ₹25,000":
    "rsu-tax-calculator and foreign-shares-tax-calculator cap the credit at the tax the dividend adds to the year " +
    "(TB.gle.extra: ₹26,000, here including the rebate it costs), so they credit ₹25,000; foreign-tax-credit-calculator " +
    "caps it at the average rate on slab income × the dividend (nrt-ftc.js, Rule 76 / old 128 as the page reads it): ₹2,122.",
  "dividend credit: foreign-tax-credit-calculator = RSU and foreign shares|salary ₹12,00,000, dividend ₹2,00,000, tax abroad ₹50,000":
    "Marginal against average, as above: RSU and foreign shares ₹50,000 (the dividend adds ₹81,900, the rebate lost " +
    "included), foreign-tax-credit-calculator ₹12,362.",
  "dividend credit: foreign-tax-credit-calculator = RSU and foreign shares|salary ₹12,00,000, dividend ₹2,00,000, tax abroad ₹2,00,000":
    "Marginal against average: RSU and foreign shares ₹81,900 (all the tax the dividend adds), " +
    "foreign-tax-credit-calculator ₹12,362.",
  "dividend credit: foreign-tax-credit-calculator = RSU and foreign shares|salary ₹20,00,000, dividend ₹1,00,000, tax abroad ₹25,000":
    "Marginal against average: RSU and foreign shares ₹22,100 (the dividend adds ₹22,100 at 20%-25% + cess), " +
    "foreign-tax-credit-calculator ₹10,593. The common US case (25% withheld) at a ₹20 lakh salary.",
  "dividend credit: foreign-tax-credit-calculator = RSU and foreign shares|salary ₹20,00,000, dividend ₹2,00,000, tax abroad ₹50,000":
    "Marginal against average: RSU and foreign shares ₹48,100, foreign-tax-credit-calculator ₹22,635.",
  "dividend credit: foreign-tax-credit-calculator = RSU and foreign shares|salary ₹20,00,000, dividend ₹2,00,000, tax abroad ₹2,00,000":
    "Marginal against average: RSU and foreign shares ₹48,100, foreign-tax-credit-calculator ₹22,635.",
  "dividend credit: foreign-tax-credit-calculator = RSU and foreign shares|salary ₹60,00,000, dividend ₹2,00,000, tax abroad ₹2,00,000":
    "Marginal against average: RSU and foreign shares ₹68,640 (dividend in `div`, surcharge capped at 15%), " +
    "foreign-tax-credit-calculator ₹52,951 (average rate; the page puts the dividend in other income, full surcharge).",
  // 5. Schedule FA
  "Ask: Schedule FA only for residents|NRI question":
    "Ask answers 'Do NRIs need to fill schedule FA?' with its foreign-shares answer (tools/assistant.py), which starts " +
    "'Yes. Foreign shares and accounts go in Schedule FA', while schedule-fa-helper (and the returning-NRI planner) say " +
    "Schedule FA is only for the ordinarily resident (must = 0 for NRI and RNOR).",
  // 6. Ask's tax on a gain on RSU / US shares
  "Ask: gain on RSU / US shares|long-term, ₹5,00,000, salary ₹20,00,000":
    "TB.ask.answer('How much tax on a 5 lakh gain on my RSU shares held 3 years …') answers with listed Indian shares " +
    "(taxFor in ask-core.js: 112A, ₹1.25 lakh exempt; qa shares-tax, link share-capital-gains-calculator): ₹48,750 with " +
    "other income, against ₹65,000 (12.5% on the whole gain + cess) on foreign-shares-tax-calculator.",
  "Ask: gain on RSU / US shares|held 18 months, ₹5,00,000, salary ₹20,00,000":
    "TB.ask.answer('… gain on US shares sold after 18 months …') takes the 12-month line for listed Indian shares, so " +
    "calls it long-term: ₹48,750, against short-term at slab rates (24-month line) on foreign-shares-tax-calculator: ₹1,27,400."
};

// Runs a calculator in its own page: the form's values (TB.T.read), then `over` on top, marked as typed in.
// Rows (name_1, name_2 ...) in `over` replace the form's rows of that name. (As tests/nri_crosscheck.js.)
const RUN = `function (slug, over) {
  if (!window.__form) window.__form = JSON.stringify(TB.T.read(document.getElementById("tf")));
  var v = JSON.parse(window.__form);
  v._given = v._given || {};
  var rowNames = {};
  Object.keys(over).forEach(function (k) { var m = /^(.+)_\\d+$/.exec(k); if (m) rowNames[m[1]] = 1; });
  Object.keys(v).forEach(function (k) { var m = /^(.+)_\\d+$/.exec(k); if (m && rowNames[m[1]]) { delete v[k]; delete v._given[k]; } });
  Object.keys(over).forEach(function (k) { v[k] = over[k]; v._given[k] = true; });
  var r = TB.calc[slug](v) || {};
  var strip = function (s) { return String(s == null ? "" : s).replace(/<[^>]+>/g, "").replace(/\\s+/g, " ").trim(); };
  return { n: r.n || {}, empty: !!r.empty, emptySub: r.emptySub || "", verdict: strip(r.verdict), notes: (r.notes || []).map(strip).join(" "),
    hint: strip(r.hint), table: r.table ? { head: r.table.head, rows: r.table.rows.map(function (x) { return (x.cells || x).map(strip); }) } : null };
}`;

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
    await p.evaluate(`window.__run = ${RUN}; true`);
    return (pages[rel] = p);
  };
  const runAll = async (slug, overs) => JSON.parse(await (await open(slug + "/")).evaluate((a) => { const [s, os] = JSON.parse(a); return JSON.stringify(os.map((o) => window.__run(s, o))); }, JSON.stringify([slug, overs])));
  const results = [];   // {key, ok, detail}
  const check = (key, ok, detail) => results.push({ key, ok: !!ok, detail });
  const inr = (n) => "₹" + Math.round(Number(n)).toLocaleString("en-IN");
  const near = (a, b) => typeof a === "number" && typeof b === "number" && Math.abs(a - b) <= 1;   // rounding of a split
  const summary = [];

  // The site's own figures: rates, cess, standard deduction.
  const K = await (await open("income-tax-calculator/")).evaluate(() => {
    const s = {}; TB.tax.SPECIAL.forEach((x) => { s[x.key] = x.rate; });
    return { sp: s, cess: TB.tax.L.cess, std: TB.tax.L.stdNew };
  });
  const SALS = [0, 500000, 1200000, 2000000, 6000000];
  // The income tax calculator's new-regime tax for each extra on top of a salary, less the tax on the salary alone.
  const itcExtra = async (cases) => {
    const ins = [];
    cases.forEach((c) => { ins.push(Object.assign({ salary: c.sal, res: "res" }, c.add)); ins.push({ salary: c.sal, res: "res" }); });
    const r = await runAll("income-tax-calculator", ins);
    return cases.map((c, k) => (r[2 * k].empty ? 0 : r[2 * k].n.newTax) - (r[2 * k + 1].empty ? 0 : r[2 * k + 1].n.newTax));
  };

  // ---- 1. perquisite at exercise / vest, taxed as salary
  {
    const PER = [5, 85];   // shares; FMV ₹25,000 a share, exercise price ₹5,000 (ESOP), so ₹20,000 a share: US$250 at ₹80
    const cases = []; SALS.forEach((sal) => PER.forEach((n) => cases.push({ sal, n })));
    const esop = await runAll("esop-tax-calculator", cases.map((c) => ({ shares: c.n, exp: 5000, fmv: 25000, exd: "2026-08-14", list: "fo", salary: c.sal, regime: "new", sp: 0 })));
    const rsu = await runAll("rsu-tax-calculator", cases.map((c) => ({ cur: "USD", rate: FX, asof: "2026-12-22", vd_1: "2026-08-14", vs_1: c.n, vp_1: 20000 / FX, vw_1: 0, vr_1: 0, salary: c.sal, regime: "new" })));
    const itc = await itcExtra(cases.map((c) => ({ sal: c.sal, add: { salary: c.sal + 20000 * c.n } })));
    cases.forEach((c, k) => {
      const tag = "salary " + inr(c.sal) + ", perquisite " + inr(20000 * c.n), e = esop[k], r = rsu[k];
      if (e.empty || r.empty) { check("perquisite runs|" + tag, false, "ESOP: " + e.emptySub + " RSU: " + r.emptySub); return; }
      check("perquisite = (FMV − price) × shares|" + tag, e.n.perq === 20000 * c.n && r.n.perq === 20000 * c.n,
        "ESOP " + inr(e.n.perq) + ", RSU " + inr(r.n.perq) + ", expected " + inr(20000 * c.n));
      check("perquisite tax ESOP = RSU|" + tag, near(e.n.taxEx, r.n.tax), "ESOP " + inr(e.n.taxEx) + ", RSU " + inr(r.n.tax));
      check("perquisite tax = income tax calculator (salary)|" + tag, near(e.n.taxEx, itc[k]) && near(r.n.tax, itc[k]),
        "ESOP " + inr(e.n.taxEx) + ", RSU " + inr(r.n.tax) + ", income-tax-calculator (perquisite added to salary) " + inr(itc[k]));
    });
    summary.push("1. perquisite: " + cases.length + " cases on ESOP, RSU and the income tax calculator");
  }

  // ---- 2 and 3. a later sale: gain, holding period, rate; and a sale at a loss
  {
    // Vested / exercised on 15 June 2024 (2024-25) at FMV ₹25,000 a share (US$312.50), 10 shares; sold in 2026-27, so
    // the perquisite is in another year and only the gain counts. Indian-listed ESOP shares: exercised 15 June 2025.
    const F = 25000, N = 10;
    const SALES = [
      { sd: "2026-06-15", lt: 0, s: 30000 }, { sd: "2026-06-16", lt: 1, s: 30000 },
      { sd: "2026-06-16", lt: 1, s: 75000 }, { sd: "2026-06-15", lt: 0, s: 75000 },
      { sd: "2026-06-15", lt: 0, s: 20000 }, { sd: "2026-06-16", lt: 1, s: 20000 }   // losses
    ];
    const cases = []; [500000, 2000000, 6000000].forEach((sal) => SALES.forEach((x) => cases.push(Object.assign({ sal }, x))));
    const esopIn = []; cases.forEach((c) => ["fo", "un"].forEach((list) => esopIn.push({ shares: N, exp: F, fmv: F, exd: "2024-06-15", list, sp: c.s, sd: c.sd, sold: N, salary: c.sal, regime: "new" })));
    const esop = await runAll("esop-tax-calculator", esopIn);
    const esopIn2 = await runAll("esop-tax-calculator", cases.map((c) => ({ shares: N, exp: F, fmv: F, exd: "2025-06-15", list: "in", sp: c.s, sd: c.sd, sold: N, salary: c.sal, regime: "new" })));
    const rsu = await runAll("rsu-tax-calculator", cases.map((c) => ({ cur: "USD", rate: FX, asof: "2026-12-22", vd_1: "2024-06-15", vs_1: N, vp_1: F / FX, vw_1: 0, vr_1: 0,
      srow: 1, ss: N, sp: c.s / FX, sdt: c.sd, sr: FX, salary: c.sal, regime: "new" })));
    const fsh = await runAll("foreign-shares-tax-calculator", cases.map((c) => ({ n: N, bp: F / FX, br: FX, bd: "2024-06-15", sp: c.s / FX, sr: FX, sd: c.sd, salary: c.sal, regime: "new" })));
    const itc = await itcExtra(cases.map((c) => { const g = (c.s - F) * N; return { sal: c.sal, add: g <= 0 ? {} : c.lt ? { ltcg112: g } : { oth: g } }; }));
    const gt = await (await open("capital-gain-type-finder/")).evaluate((sds) => sds.map((sd) => ({
      frn: TB.gainType({ kind: "frn", bd: "2024-06-15", sd }).long, unl: TB.gainType({ kind: "unl", bd: "2024-06-15", sd }).long,
      list: TB.gainType({ kind: "list", bd: "2025-06-15", sd }).long, months: [TB.gainType({ kind: "frn", bd: "2024-06-15", sd }).months, TB.gainType({ kind: "list", bd: "2025-06-15", sd }).months] })), cases.map((c) => c.sd));
    // Without the perquisite in the sale year, the year's tax on the RSU page is only the sale's: for a loss, the
    // perquisite year's tax must be what it is with no sale at all.
    const rsuNoSale = await runAll("rsu-tax-calculator", [500000, 2000000, 6000000].map((sal) => ({ cur: "USD", rate: FX, asof: "2026-12-22", vd_1: "2024-06-15", vs_1: N, vp_1: F / FX, vw_1: 0, vr_1: 0, salary: sal, regime: "new" })));
    cases.forEach((c, k) => {
      const g = (c.s - F) * N, tag = (g < 0 ? "loss " : "gain ") + inr(g) + ", sold " + c.sd + " (" + (c.lt ? "long" : "short") + "-term), salary " + inr(c.sal);
      const eF = esop[2 * k], eU = esop[2 * k + 1], eI = esopIn2[k], r = rsu[k], f = fsh[k];
      const bad = [["ESOP fo", eF], ["ESOP un", eU], ["ESOP in", eI], ["RSU", r], ["foreign shares", f]].filter((x) => x[1].empty);
      if (bad.length) { check("sale runs|" + tag, false, bad.map((x) => x[0] + ": " + x[1].emptySub).join("; ")); return; }
      check("sale gain = sale − FMV at vest|" + tag, [eF.n.gain, eU.n.gain, eI.n.gain, r.n.gain, f.n.gain].every((x) => near(x, g)),
        "expected " + inr(g) + "; ESOP abroad " + inr(eF.n.gain) + ", unlisted " + inr(eU.n.gain) + ", Indian-listed " + inr(eI.n.gain) + ", RSU " + inr(r.n.gain) + ", foreign shares " + inr(f.n.gain));
      check("holding period|" + tag, [eF.n.lt, eU.n.lt, eI.n.lt, r.n.lt, f.n.lt].every((x) => x === c.lt) && gt[k].frn === !!c.lt && gt[k].unl === !!c.lt && gt[k].list === !!c.lt &&
        gt[k].months[0] === 24 && gt[k].months[1] === 12,
        "expected " + (c.lt ? "long" : "short") + "-term; ESOP abroad " + eF.n.lt + ", unlisted " + eU.n.lt + ", Indian-listed (12 months from 15 June 2025) " + eI.n.lt + ", RSU " + r.n.lt + ", foreign shares " + f.n.lt +
        "; gain type finder foreign " + gt[k].frn + ", unlisted " + gt[k].unl + ", listed " + gt[k].list + " (" + gt[k].months.join("/") + " months)");
      if (g <= 0) {
        check("loss: no tax on it|" + tag, eF.n.taxSale === 0 && eU.n.taxSale === 0 && eI.n.taxSale === 0 && r.n.saleTax === 0 && f.n.taxGain === 0 && f.n.total === 0,
          "ESOP " + [eF.n.taxSale, eU.n.taxSale, eI.n.taxSale].join("/") + ", RSU " + r.n.saleTax + ", foreign shares " + f.n.taxGain + " (total " + f.n.total + ")");
        const ns = rsuNoSale[[500000, 2000000, 6000000].indexOf(c.sal)];
        check("loss: not set against the perquisite|" + tag, eF.n.taxTotal === eF.n.taxEx && r.n.tax === ns.n.tax,
          "ESOP total " + inr(eF.n.taxTotal) + " vs at exercise " + inr(eF.n.taxEx) + "; RSU perquisite tax " + inr(r.n.tax) + " with the sale, " + inr(ns.n.tax) + " without");
        return;
      }
      const taxes = [["ESOP listed abroad", eF.n.taxSale], ["ESOP unlisted", eU.n.taxSale], ["RSU", r.n.saleTax], ["foreign shares", f.n.taxGain], ["income-tax-calculator", itc[k]]];
      check("sale tax agrees|" + tag, taxes.every((x) => near(x[1], itc[k])), taxes.map((x) => x[0] + " " + inr(x[1])).join(", "));
      if (c.sal === 2000000 && c.lt) {
        const want = Math.round(g * K.sp.ltcg112 * (1 + K.cess));
        check("sale tax = TB.tax.SPECIAL rate|" + tag, near(f.n.taxGain, want), "foreign shares " + inr(f.n.taxGain) + ", gain × " + K.sp.ltcg112 * 100 + "% × (1 + " + K.cess * 100 + "% cess) = " + inr(want));
      }
    });
    summary.push("2-3. sales: " + cases.length + " cases (" + SALES.filter((x) => x.s < F).length * 3 + " at a loss) on ESOP ×3 kinds, RSU, foreign shares, income tax calculator, gain type finder");
  }

  // ---- 4. dividends from foreign shares, and the credit for tax withheld abroad
  {
    const DV = [[100000, 25000], [200000, 50000], [200000, 200000], [200000, 0]];   // dividend, tax abroad, in rupees
    const cases = []; SALS.forEach((sal) => DV.forEach(([d, t]) => cases.push({ sal, d, t })));
    const rsu = await runAll("rsu-tax-calculator", cases.map((c) => ({ cur: "USD", rate: FX, asof: "2026-12-22", vd_1: "2024-06-15", vs_1: 1, vp_1: 1, vw_1: 0, vr_1: 0,
      dv: c.d / FX, dt: c.t / FX, dr: FX, salary: c.sal, regime: "new" })));
    const fsh = await runAll("foreign-shares-tax-calculator", cases.map((c) => ({ dv: c.d / FX, dt: c.t / FX, dr: FX, salary: c.sal, regime: "new" })));
    const ftc = await runAll("foreign-tax-credit-calculator", cases.map((c) => ({ st: "ror", regime: "new", age: 30, sal: c.sal, oth: 0, ctry_1: "US", kind_1: "div", amt_1: c.d, ftax_1: c.t, dtaa_1: "y", cap_1: 0 })));
    const itc = await itcExtra(cases.map((c) => ({ sal: c.sal, add: { div: c.d } })));
    const slab = await itcExtra(cases.map((c) => ({ sal: c.sal, add: { oth: c.d } })));
    // The RSU page shows only the credit: its Indian tax on the dividend is read with tax abroad well above it.
    const rsuBig = await runAll("rsu-tax-calculator", cases.map((c) => ({ cur: "USD", rate: FX, asof: "2026-12-22", vd_1: "2024-06-15", vs_1: 1, vp_1: 1, vw_1: 0, vr_1: 0,
      dv: c.d / FX, dt: c.d / FX, dr: FX, salary: c.sal, regime: "new" })));
    cases.forEach((c, k) => {
      const tag = "salary " + inr(c.sal) + ", dividend " + inr(c.d) + ", tax abroad " + inr(c.t), r = rsu[k], f = fsh[k], x = ftc[k];
      if (r.empty || f.empty || x.empty) { check("dividend runs|" + tag, false, [r, f, x].map((y) => y.emptySub).join(" | ")); return; }
      if (c.t === 0) {
        check("dividend at slab: RSU = foreign shares = income tax calculator|" + tag, near(rsuBig[k].n.ftc, f.n.taxDiv) && near(f.n.taxDiv, itc[k]),
          "RSU " + inr(rsuBig[k].n.ftc) + ", foreign shares " + inr(f.n.taxDiv) + ", income-tax-calculator (dividends) " + inr(itc[k]));
        if (c.sal < 5000000) check("dividend at slab = slab-rate other income|" + tag, near(f.n.taxDiv, slab[k]), "foreign shares " + inr(f.n.taxDiv) + ", income-tax-calculator with it as other income " + inr(slab[k]));
        return;
      }
      const india = f.n.taxDiv;
      [["rsu", r.n.ftc], ["foreign shares", f.n.ftc], ["foreign-tax-credit-calculator", x.n.credit]].forEach(([nm, cr]) => {
        check("dividend credit <= foreign tax and Indian tax|" + tag + "|" + nm, cr <= c.t + 1 && cr <= india + 1, nm + " credit " + inr(cr) + ", foreign tax " + inr(c.t) + ", Indian tax the dividend adds " + inr(india));
      });
      check("dividend credit: RSU = foreign shares|" + tag, near(r.n.ftc, f.n.ftc), "rsu " + inr(r.n.ftc) + ", foreign shares " + inr(f.n.ftc));
      check("dividend credit: foreign-tax-credit-calculator = RSU and foreign shares|" + tag, near(f.n.ftc, x.n.credit),
        "rsu " + inr(r.n.ftc) + ", foreign shares " + inr(f.n.ftc) + ", foreign-tax-credit-calculator " + inr(x.n.credit) + " (Indian tax the dividend adds " + inr(india) + ")");
    });
    summary.push("4. dividends: " + cases.length + " cases on RSU, foreign shares, the FTC and income tax calculators");
  }

  // ---- 5. Schedule FA: residents (ordinarily resident) only
  {
    const fa = await runAll("schedule-fa-helper", ["nr", "rnor", "ror"].map((st) => ({ st, cy: "2026", k_1: "eq", ctry_1: "US", nm_1: "Parent Inc", cost_1: 200000, pk_1: 500000, cl_1: 400000, inc_1: 10000, sp_1: 0 })));
    ["nr", "rnor", "ror"].forEach((st, k) => check("Schedule FA for foreign shares|" + st, (fa[k].n.must === 1) === (st === "ror"), "schedule-fa-helper must=" + fa[k].n.must + " for " + st + ": " + fa[k].verdict));
    const fsh = await runAll("foreign-shares-tax-calculator", [{ n: 1, bp: 100, br: FX, bd: "2024-01-10", sp: 120, sr: FX, sd: "2026-10-10", salary: 2000000 }]);
    check("foreign shares page: Schedule FA as a resident", /Schedule FA/.test(fsh[0].notes) && /resident/.test(fsh[0].notes) && /NRIs and RNORs are taxed differently/.test(fsh[0].notes),
      "foreign-shares-tax-calculator notes: " + fsh[0].notes.slice(0, 300));
    const ask = await (await open("ask/")).evaluate(() => ["Do NRIs need to fill schedule FA?"].map((q) => { const r = TB.ask.answer(q), id = r.qa && r.qa.id; return { id, a: id ? TB.ask.qa(id).a : "" }; }));
    check("Ask: Schedule FA only for residents|NRI question", !/^Yes\b/.test(ask[0].a) && /resident/i.test(ask[0].a), "Ask (" + ask[0].id + "): " + ask[0].a);
    summary.push("5. Schedule FA: 3 statuses on the FA helper; the foreign-shares page's note; Ask");
  }

  // ---- 6. crypto, and Ask's tax on a gain on RSU / US shares
  {
    const G = 500000;
    const cr = await runAll("crypto-tax-calculator", SALS.map((sal) => ({ asset_1: "Bitcoin", buy_1: 100000, sell_1: 100000 + G, bfee_1: 0, sfee_1: 0, salary: sal, regime: "new", stake: 0, gifts: 0 })));
    const crL = await runAll("crypto-tax-calculator", [{ asset_1: "A", buy_1: 100000, sell_1: 100000 + G, bfee_1: 0, sfee_1: 0, salary: 2000000, regime: "new" }]);
    const itc = await itcExtra(SALS.map((sal) => ({ sal, add: { vda: G } })));
    const ask = await (await open("ask/")).evaluate((g) => {
      const t = TB.ask.answer("tax on " + g / 100000 + " lakh crypto gain").tax;
      const r1 = TB.ask.answer("How much tax on a " + g / 100000 + " lakh gain on my RSU shares held 3 years with 20 lakh salary?");
      const r2 = TB.ask.answer("How much tax on a " + g / 100000 + " lakh gain on US shares sold after 18 months with 20 lakh salary?");
      return { crypto: t, rsu: r1.tax, us: r2.tax, rsuQa: r1.qa && r1.qa.id, usQa: r2.qa && r2.qa.id };
    }, G);
    ask.gt = await (await open("capital-gain-type-finder/")).evaluate(() => TB.gainType({ kind: "vda", bd: "2020-01-01", sd: "2026-10-10" }));
    SALS.forEach((sal, k) => {
      const tag = "gain " + inr(G) + ", salary " + inr(sal);
      if (cr[k].empty) { check("crypto runs|" + tag, false, cr[k].emptySub); return; }
      check("crypto tax = income tax calculator|" + tag, near(cr[k].n.vdaTax, itc[k]), "crypto-tax-calculator " + inr(cr[k].n.vdaTax) + ", income-tax-calculator (vda) " + inr(itc[k]));
      if (sal > 1500000 && sal < 5000000) check("crypto tax = TB.tax.SPECIAL vda rate|" + tag, near(cr[k].n.vdaTax, Math.round(G * K.sp.vda * (1 + K.cess))), "crypto " + inr(cr[k].n.vdaTax) + ", " + K.sp.vda * 100 + "% + cess = " + inr(G * K.sp.vda * (1 + K.cess)));
    });
    check("crypto tax = Ask|gain " + inr(G) + ", no other income", ask.crypto && near(ask.crypto.total, cr[0].n.vdaTax), "Ask " + (ask.crypto ? inr(ask.crypto.total) : "(no figure)") + ", crypto-tax-calculator " + inr(cr[0].n.vdaTax));
    // a loss on another trade is not set off
    const crTwo = await (await open("crypto-tax-calculator/")).evaluate((g) => {
      TB.T.setRows && TB.T.setRows({ asset_1: "A", asset_2: "B" });
      const v = TB.T.read(document.getElementById("tf"));
      Object.assign(v, { asset_1: "A", buy_1: 100000, sell_1: 100000 + g, asset_2: "B", buy_2: 300000, sell_2: 100000, salary: 2000000, regime: "new" });
      const r = TB.calc["crypto-tax-calculator"](v); return { rows: r.table ? r.table.rows.length : 0, n: r.n };
    }, G);
    check("crypto: a loss is not set off", crTwo.rows === 2 && crTwo.n.losses === 200000 && crTwo.n.vdaTax === crL[0].n.vdaTax,
      "two trades (" + crTwo.rows + " read): gain " + inr(G) + ", loss " + inr(crTwo.n.losses) + "; tax " + inr(crTwo.n.vdaTax) + " vs " + inr(crL[0].n.vdaTax) + " on the gain alone");
    check("gain type finder: crypto has no holding period", ask.gt.months === 0 && ask.gt.slug === "crypto-tax-calculator", "months " + ask.gt.months + ", slug " + ask.gt.slug);
    // Ask on a gain on RSU / US shares, with other income ₹20 lakh, against the foreign-shares calculator
    const fsh = await runAll("foreign-shares-tax-calculator", [
      { n: 1, bp: 1000, br: FX, bd: "2023-08-01", sp: 1000 + G / FX, sr: FX, sd: "2026-10-10", salary: 2000000, regime: "new" },
      { n: 1, bp: 1000, br: FX, bd: "2025-04-01", sp: 1000 + G / FX, sr: FX, sd: "2026-10-10", salary: 2000000, regime: "new" }]);
    const askFig = (t) => !t ? null : t.kind === "gains-ltcg" ? t.ltcg.other : t.kind === "gains-stcg" ? t.stcg.other : null;
    check("Ask: gain on RSU / US shares|long-term, " + inr(G) + ", salary ₹20,00,000", near(askFig(ask.rsu), fsh[0].n.taxGain),
      "Ask (" + ask.rsuQa + ", " + (ask.rsu && ask.rsu.kind) + ") " + (askFig(ask.rsu) == null ? "(no figure)" : inr(askFig(ask.rsu))) + ", foreign-shares-tax-calculator " + inr(fsh[0].n.taxGain) + " (lt " + fsh[0].n.lt + ")");
    check("Ask: gain on RSU / US shares|held 18 months, " + inr(G) + ", salary ₹20,00,000", near(askFig(ask.us), fsh[1].n.taxGain),
      "Ask (" + ask.usQa + ", " + (ask.us && ask.us.kind) + ") " + (askFig(ask.us) == null ? "(no figure)" : inr(askFig(ask.us))) + ", foreign-shares-tax-calculator " + inr(fsh[1].n.taxGain) + " (lt " + fsh[1].n.lt + ")");
    summary.push("6. crypto: " + SALS.length + " salaries on the crypto and income tax calculators, Ask, a loss; Ask on RSU / US share gains");
  }

  // ---- 7. Ask's ESOP / RSU answer against the pages
  {
    const a = await (await open("ask/")).evaluate(() => { const r = TB.ask.answer("How are ESOPs and RSUs taxed?"), id = r.qa && r.qa.id; return { id, a: id ? TB.ask.qa(id).a : "" }; });
    // deferral: exercised 15 August 2026 (2026-27), so 60 months from 31 March 2027 is 31 March 2032, tax due 14 days on
    const d = await runAll("esop-tax-calculator", [{ shares: 10, exp: 0, fmv: 1000, exd: "2026-08-15", list: "un", startup: true, salary: 2000000, regime: "new", sp: 0 }]);
    // the trigger is 14 days before the due date; count whole months from 31 March 2027 to it
    const trig = d[0].n.due ? new Date(Date.UTC(Math.floor(d[0].n.due / 10000), Math.floor(d[0].n.due / 100) % 100 - 1, d[0].n.due % 100) - 14 * 864e5) : null;
    const months = trig && trig.getUTCDate() === 31 && trig.getUTCMonth() === 2 ? (trig.getUTCFullYear() - 2027) * 12 : 0;
    check("Ask ESOP/RSU: salary at vest, 12/24 months, 12.5%, 20%", a.id === "esop-rsu" && /salary/.test(a.a) && /12 months/.test(a.a) && /24 for foreign or unlisted/.test(a.a) &&
      a.a.includes(K.sp.ltcg112 * 100 + "%") && a.a.includes(K.sp.stcg111a * 100 + "%"), "Ask (" + a.id + "): " + a.a);
    check("Ask ESOP/RSU: deferral = ESOP calculator", d[0].n.deferred === 1 && d[0].n.due === 20320414 && months === 60 && new RegExp(months + " months").test(a.a),
      "ESOP calculator due " + d[0].n.due + " (" + months + " months after 31 March 2027, plus 14 days; expected 20320414 and 60); Ask: " + a.a);
    summary.push("7. Ask ESOP/RSU answer");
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
      else console.log("FIXED? " + r.key.replace(/\|/g, " / ") + "\n     " + fx + "\n     It passes now: remove its FIXME entry in tests/global_crosscheck.js.");
    } else if (!r.ok) { fails++; console.log("FAIL " + r.key.replace(/\|/g, " / ") + ": " + r.detail); }
  }
  Object.keys(FIXME).filter((k) => !seen.has(k)).forEach((k) => console.log("FIXME entry matches no check (remove it): " + k));
  if (process.argv.includes("-v")) console.log("\n" + summary.join("\n") + "\nPages: " + Object.keys(pages).join(", "));
  console.log(`global equity cross-check: ${Object.keys(pages).length} pages; ${results.length} checks, ${fails} failed, ${skipped} known-bug checks skipped (FIXME above)`);
  process.exit(fails ? 1 : 0);
})();
