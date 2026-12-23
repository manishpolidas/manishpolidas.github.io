// The same pay and claims give the same tax on every professional tax planning page, tax year 2026-27.
// Each pro planner works pay out of a CTC (TB.pro.fill) and calls its own engine; this test types the same person into all
// of them and compares with income-tax-calculator (TB.calc, the reference) and with TB.tax.compute built here from the
// statute's rules (gross salary = CTC − employer PF − gratuity; HRA the least of the three; 80C, 80CCD(1B), 80D and home-loan
// interest within TB.tax.L; own NPS over the 80CCD(1B) limit through TB.tax.npsOwn).
//   pro-monthly-tax-plan        TB.pro.monthly      taxOld, taxNew, regime; saving (filling 80C, NPS, 80D, employer NPS)
//   pro-investment-plan         TB.pro.invest       base.od, base.nw, base.best; saving and chosen.after for an amount
//   pro-salary-restructuring    TB.pro.restructure  curTax (today's structure), curBasis; saving = sum of the actions
//   pro-scenario-compare        TB.pro.scenarios    today.taxOld / taxNew / best; a scenario that fills 80C
//   pro-family-multi-year-plan  TB.pro.family       years[0].taxOld / taxNew / best; saving from 80D (single person)
//   pro-life-events-plan        TB.pro.events       base.od / nw / cheaper (no event ticked)
//   pro-other-income-plan       TB.pro.income       base.od / nw / cheaper (no other income)
//   pro-plan-tracker            TB.pro.track        taxOldPlan / taxNewPlan / regimeBest (declared amounts, no saved plan)
//   pro-retirement-plan         TB.pro.retire       rows[0].taxOld / taxNew / best; saving from the employer NPS, own NPS and
//                                                   80C actions
// Cases: ordinary salaries (rent in a big city and elsewhere, own NPS over ₹50,000, home-loan interest over ₹2 lakh, 80D
// over its limit, seniors at 62 and 82, a bonus inside CTC, pay parts left blank for TB.pro.fill), one with LTA, a meal card
// and a phone reimbursement inside CTC, and salaries whose taxable income sits just under, on and just over the ₹50 lakh and
// ₹1 crore surcharge lines in each regime (worked out from TB.tax.L, so the points move with the limits). At the lines the
// reference is also checked for marginal relief: tax at the line plus the income over it is the most it can be.
// Also: no plan asks you to put money into something that saves ₹0 in the regime the plan is in.
// Already covered elsewhere, so not repeated here:
//   - pro-monthly-tax-plan's HRA, 80C, 80D and NPS figures given a yearly pay (tests/deduction_crosscheck.js)
//   - advance tax and interest on pro-monthly-tax-plan and pro-other-income-plan (tests/interest_crosscheck.js)
//   - capital gains on pro-other-income-plan (tests/cg_crosscheck.js, tests/property_cg_crosscheck.js); its ITR form
//     (tests/itr_form_crosscheck.js)
//   - car, meal card and gift vouchers on pro-salary-restructuring (tests/perks_crosscheck.js)
//   - EPF, NPS exit, the ₹7.5 lakh employer cap and pension tax on pro-retirement-plan (tests/pension_crosscheck.js), so
//     every case here keeps employer PF and NPS under the cap and own PF under the ₹2.5 lakh interest limit
// Known bugs are reported as SKIP with a FIXME and don't fail the run (pattern of tests/regime_crosscheck.js); once fixed,
// the test says so and the FIXME entry should be removed.
//   node taxbachat/_src/tests/pro_crosscheck.js [-v]      (build first)
const { chromium } = require("playwright");
const serve = require("./serve");

const TODAY = new Date("2026-12-18T12:00:00+05:30");   // tax year 2026-27, whatever the real clock or TB_TODAY says

// Known bugs: check key -> note. The check still runs; a pass prints "FIXED?" so the entry can go.
// Found 22 Dec 2026 (site code not changed by this test).
const ALLOW = "FIXME: the shared tb-pro fields lta, food and phone are parts of CTC, and the pro pages disagree on them. " +
  "pro-salary-restructuring and pro-scenario-compare take LTA as tax-free in the old regime and the meal card (₹200 a meal, 22 days) " +
  "and the phone reimbursement as tax-free in both; pro-monthly-tax-plan takes only LTA off (its form has no meal card or phone, " +
  "static/t/pro-monthly.js annual()); pro-investment-plan, pro-family-multi-year-plan, pro-life-events-plan, pro-other-income-plan, " +
  "pro-plan-tracker and pro-retirement-plan tax all three as salary (they work pay out as CTC − employer PF − gratuity and never read " +
  "these fields). Case A1 (₹15 lakh CTC, LTA ₹60,000, meal card ₹52,800, phone ₹24,000): new regime ₹79,903 on restructure and scenarios, " +
  "₹91,884 on the other seven; old regime ₹1,17,374, ₹1,41,336 on the monthly plan and ₹1,60,056 on the other six. Decide one reading " +
  "(probably TB.pro.fill returning the tax-free allowances) and use it on every step";
const FIXME = {
  "old-regime tax|S6 ₹18 lakh, own NPS ₹1 lakh, 80C empty|pro-other-income-plan/": "FIXME: pro-other-income-plan counts own NPS only up to " +
    "the 80CCD(1B) limit (static/t/pro-income.js oneRegime: Math.min(o.nps1b, L.nps1b), and 80C as Math.min(L.c80, epf + c80 + homePrin)), " +
    "so NPS above ₹50,000 never reaches 80CCD(1) inside the 80C limit. Every other pro page and income-tax-calculator use TB.tax.npsOwn. " +
    "Case S6 (₹18 lakh CTC, basic ₹9 lakh, own NPS ₹1 lakh, 80C empty): old regime ₹2,32,440 against ₹2,16,840, ₹15,600 too much " +
    "(₹50,000 of 80CCD(1) at 30% plus cess). Fix: use TB.tax.npsOwn(o.nps1b, L.enpsOld * o.basic, o.epf + o.c80 + o.homePrin) as pro-invest.js does",
  "no ₹0 put-money actions|pro-monthly-tax-plan/": "FIXME: in the new regime pro-monthly-tax-plan still lists \"Put ₹X into 80C\", " +
    "\"Your own NPS\" and both 80D items as actions, each worth ₹0 (static/t/pro-monthly.js: the actions filter keeps every item with room; " +
    "the oldOnly flag it works out is never used). E.g. S6 (₹18 lakh, new regime): ₹1,00,000 into 80C, ₹25,000 and ₹25,000 of 80D, all ₹0. " +
    "pro-plan-tracker reads \"Put ₹X\" actions from the saved monthly plan (fromParts) and adds them to the amounts it tracks, so the ₹0 items " +
    "become targets there too. pro-investment-plan and pro-retirement-plan list only what cuts tax in the plan's regime. Also at ₹0 tax " +
    "(S1, S5, S8) employer NPS is listed with ₹0",
  "LTA, meal card and phone in CTC|pro-monthly-tax-plan/": ALLOW,
  "LTA, meal card and phone in CTC|pro-investment-plan/": ALLOW,
  "LTA, meal card and phone in CTC|pro-family-multi-year-plan/": ALLOW,
  "LTA, meal card and phone in CTC|pro-life-events-plan/": ALLOW,
  "LTA, meal card and phone in CTC|pro-other-income-plan/": ALLOW,
  "LTA, meal card and phone in CTC|pro-plan-tracker/": ALLOW,
  "LTA, meal card and phone in CTC|pro-retirement-plan/": ALLOW
};

// ---- cases. All yearly. Pay parts are given in full so no page has to guess them.
// ctc, basic, hra, epfEr (employer PF), epf (own PF and VPF), gratuity; city "metro" | "other"; rent; c80 (other 80C items);
// homePrin, homeInt; nps1b (own NPS); enps (employer NPS, inside CTC); d80self, d80par, parSenior; age.
function cases(L, S) {
  const pf = Math.round(0.12 * 25000 * 12);   // employer PF on the ₹25,000 wage ceiling
  const P = (o) => Object.assign({ gratuity: 0, bonus: 0, lta: 0, food: 0, phone: 0, city: "metro", rent: 0, c80: 0, homePrin: 0, homeInt: 0, nps1b: 0, enps: 0, d80self: 0, d80par: 0, parSenior: false, age: 35 }, o);
  const list = [
    P({ id: "S1 ₹12 lakh, rent, big city", ctc: 1200000, basic: 600000, hra: 300000, epfEr: pf, epf: pf, rent: 240000, c80: 50000, d80self: L.d80 }),
    P({ id: "S2 ₹20 lakh, VPF, employer NPS, senior parents", ctc: 2000000, basic: 800000, hra: 400000, epfEr: pf, epf: 96000, rent: 480000, c80: 54000,
      nps1b: L.nps1b, enps: Math.round(L.enpsOld * 800000), d80self: L.d80, d80par: L.d80Senior, parSenior: true }),
    P({ id: "S3 ₹30 lakh, elsewhere, home loan, own NPS over 1B", ctc: 3000000, basic: 1200000, hra: 480000, epfEr: pf, epf: 144000, city: "other", rent: 360000,
      homeInt: L.home24b + 50000, homePrin: 100000, nps1b: L.nps1b + 30000, d80self: L.d80 + 5000 }),
    P({ id: "S4 ₹15 lakh, age 62, senior 80D", ctc: 1500000, basic: 750000, hra: 375000, epfEr: pf, epf: pf, rent: 300000, c80: 60000, d80self: L.d80Senior, age: 62 }),
    P({ id: "S5 ₹9 lakh, no claims", ctc: 900000, basic: 450000, hra: 180000, epfEr: pf, epf: pf }),
    P({ id: "S6 ₹18 lakh, own NPS ₹1 lakh, 80C empty", ctc: 1800000, basic: 900000, hra: 450000, epfEr: 0, epf: 0, rent: 420000, nps1b: 100000 }),
    P({ id: "S7 ₹25 lakh with a ₹2 lakh bonus inside CTC", ctc: 2500000, bonus: 200000, basic: 1000000, hra: 500000, epfEr: pf, epf: pf, rent: 600000, c80: 40000, d80self: L.d80 }),
    P({ id: "S8 ₹12 lakh, age 82", ctc: 1200000, basic: 600000, hra: 0, epfEr: 0, epf: 0, c80: 100000, d80self: L.d80Senior, age: 82 }),
    // basic, HRA and PF left blank: every page fills them from the CTC (TB.pro.fill: half of CTC, 50% of basic in a big city,
    // 12% of basic up to the PF wage ceiling TB.struct.PF_CEIL), and the reference does the same here
    P({ id: "S9 ₹16 lakh, pay parts blank", ctc: 1600000, basic: "", hra: "", epfEr: "", epf: "", rent: 300000, c80: 30000,
      fill: { basic: 800000, hra: 400000, epfEr: Math.round(0.12 * Math.min(800000, 12 * S.PF_CEIL)), epf: Math.round(0.12 * Math.min(800000, 12 * S.PF_CEIL)) } }),
    // LTA, a meal card and a phone reimbursement inside CTC. The reference takes them as pro-salary-restructuring and
    // pro-scenario-compare do: LTA claimed in full against tickets (old regime only), the meal card within S.MEAL a meal for 22
    // working days a month and the phone repaid against bills of the same amount (both regimes).
    P({ id: "A1 ₹15 lakh, LTA, meal card and phone in CTC", allow: true, ctc: 1500000, basic: 600000, hra: 300000, epfEr: pf, epf: pf, rent: 300000,
      lta: 60000, food: S.MEAL * 22 * 12, phone: 24000 })
  ];
  // Surcharge lines: taxable income at the line −₹1,000, on it, +₹1,000 and +₹25,000, in each regime. New regime: taxable =
  // gross − stdNew; old regime: taxable = gross − stdOld − own PF (80C), with no other claim.
  for (const E of [5e6, 1e7]) for (const d of [-1000, 0, 1000, 25000]) {
    const lab = (E === 5e6 ? "₹50 lakh" : "₹1 crore") + (d < 0 ? " −" : " +") + "₹" + Math.abs(d).toLocaleString("en-IN");
    list.push(P({ id: "E new " + lab, edge: { rg: "new", E, d }, ctc: E + d + L.stdNew + pf, basic: Math.round((E + d) * 0.4), hra: 0, epfEr: pf, epf: pf }));
    list.push(P({ id: "E old " + lab, edge: { rg: "old", E, d }, ctc: E + d + L.stdOld + pf + pf, basic: Math.round((E + d) * 0.4), hra: 0, epfEr: pf, epf: pf }));
  }
  return list;
}

// The page input every pro engine reads (the shared tb-pro names).
const SHARED = ["ctc", "basic", "hra", "epfEr", "epf", "gratuity", "bonus", "lta", "food", "phone", "city", "rent", "c80", "homePrin", "homeInt", "nps1b", "enps",
  "d80self", "d80par", "parSenior", "age"];

// ---- in-page helpers, added to every page
const HELP = `
  window.__in = function (c, more) { var o = { regime: "best" }; ${JSON.stringify(SHARED)}.forEach(function (k) { o[k] = c[k]; }); return Object.assign(o, more || {}); };
  // A plan's actions that ask you to put money somewhere, as [id, title, rupees], with the regime the plan is in.
  window.__acts = function (r, rg) { return { rg: rg || r.regime, list: (r.actions || []).filter(function (a) { return /^(Put|Top up)/.test(a.title || ""); }).map(function (a) { return [a.id, a.title, a.rupees]; }) }; };
  // The reference built from the rules: gross = CTC less employer PF and gratuity; employer NPS is inside it.
  window.__REF = function (c, add) {
    add = add || {};
    var L = TB.tax.L, x = Object.assign({}, c, c.fill || {}); Object.keys(add).forEach(function (k) { x[k] = (x[k] || 0) + add[k]; });
    // the meal card and the phone reimbursement are tax-free in both regimes, LTA in the old only (see case A1)
    var both = x.food + x.phone, gross = Math.max(0, x.ctc - x.epfEr - x.gratuity - both);
    var nw = TB.tax.compute({ regime: "new", year: TB.tax.YEAR, age: x.age, salary: gross, dedNew: Math.min(x.enps, L.enpsNew * x.basic) });
    var hraEx = x.rent > 0 && x.hra > 0 ? Math.max(0, Math.min(x.hra, x.rent - 0.1 * x.basic, (x.city === "other" ? 0.4 : 0.5) * x.basic)) : 0;
    var sp = TB.tax.npsOwn(x.nps1b, L.enpsOld * x.basic, x.epf + x.c80 + x.homePrin);
    var d80 = Math.min(x.d80self, x.age >= 60 ? L.d80Senior : L.d80) + Math.min(x.d80par, x.parSenior ? L.d80Senior : L.d80);
    var hi = Math.min(x.homeInt, L.home24b);
    var od = TB.tax.compute({ regime: "old", year: TB.tax.YEAR, age: x.age, salary: Math.max(0, gross - hraEx - x.lta), hp: hi ? -hi : 0,
      dedOld: Math.min(x.enps, L.enpsOld * x.basic) + sp.c80 + sp.b1 + d80 });
    return { od: od.total, nw: nw.total, pick: od.total < nw.total ? "old" : "new", hraEx: Math.round(hraEx), gross: gross, x: x, odr: od, nwr: nw,
      c80: sp.c80, b1: sp.b1, d80: d80, hi: hi };
  };
`;

// ---- page adapters, run in the page: each takes a case and returns { od, nw, pick } and anything else to compare.
const PAGES = {
  "pro-monthly-tax-plan/": `(c) => {
    var r = TB.pro.monthly(__in(c));
    return { od: r.taxOld, nw: r.taxNew, pick: r.regime, saving: r.saving, acts: __acts(r), items: (r.invest || []).map(function (x) { return [x.key, x.room, x.saving]; }) };
  }`,
  "pro-investment-plan/": `(c) => {
    var r = TB.pro.invest(__in(c, { invAmt: 0 })), a = TB.pro.invest(__in(c, { invAmt: 200000, invYears: 15, invVpfOk: true, invEnpsOk: true }));
    return { od: r.base.od, nw: r.base.nw, pick: r.base.best, acts: __acts(a, a.regime), inv: { saving: a.saving, regime: a.regime, after: a.chosen.after, baseline: a.base.baseline, claims: a.chosen.claims } };
  }`,
  "pro-salary-restructuring/": `(c) => {
    var r = TB.pro.restructure(__in(c));
    var sum = r.actions.reduce(function (t, a) { return t + a.rupees; }, 0);
    return { od: r.curTax.old, nw: r.curTax["new"], pick: r.curBasis, saving: r.saving, acts: __acts(r, r.regimeWin), sum: sum, opt: r.optTax[r.regimeWin], cur: r.curTax[r.curBasis] };
  }`,
  "pro-scenario-compare/": `(c) => {
    var r = TB.pro.scenarios({ today: __in(c), list: [{ name: "Fill 80C", over: { c80: TB.tax.L.c80 } }], chosen: 1 });
    var t = r.today, x = r.list[0];
    return { od: t.taxOld, nw: t.taxNew, pick: t.best, sc: { taxOld: x.taxOld, taxNew: x.taxNew, tax: x.tax, saving: r.pro.saving } };
  }`,
  "pro-family-multi-year-plan/": `(c) => {
    var r = TB.pro.family(__in(c, { famMarried: "no" })), y = r.years[0];
    return { od: y.taxOld, nw: y.taxNew, pick: y.best, saving: r.saving, acts: __acts(r, y.best) };
  }`,
  "pro-life-events-plan/": `(c) => {
    var r = TB.pro.events(__in(c));
    return { od: r.base.od, nw: r.base.nw, pick: r.base.cheaper };
  }`,
  "pro-other-income-plan/": `(c) => {
    var r = TB.pro.income(__in(c));
    return { od: r.base.od, nw: r.base.nw, pick: r.base.cheaper };
  }`,
  "pro-plan-tracker/": `(c) => {
    var r = TB.pro.track(__in(c, { parts: {}, asOf: "2026-12-18" }));
    return { od: r.taxOldPlan, nw: r.taxNewPlan, pick: r.regimeBest };
  }`,
  "pro-retirement-plan/": `(c) => {
    if (c.age >= 75) return { skip: true };   // retirement age must be above today's age and at most 80
    var r = TB.pro.retire(__in(c, { retAge: c.age >= 60 ? c.age + 5 : 60, retEpfBal: 0, retNpsBal: 0 }), TB.tax.YEAR), y = r.rows[0];
    var amt = function (id) { var a = r.actions.filter(function (x) { return x.id === id; })[0]; return a ? +a.title.replace(/^[^₹]*₹([\\d,]+).*$/, "$1").replace(/,/g, "") : 0; };
    return { od: y.taxOld, nw: y.taxNew, pick: y.best, saving: r.saving, regime: r.regime, acts: __acts(r), amts: { enps: amt("enps"), nps1b: amt("nps1b"), c80: amt("c80") } };
  }`
};

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ serviceWorkers: "block" });
  await ctx.clock.setFixedTime(TODAY);
  await ctx.route((u) => !u.href.startsWith(base.replace(/taxbachat\/$/, "")), (r) => r.abort());   // no network
  await ctx.addInitScript(HELP);
  const errs = [];
  const pages = {};
  const open = async (rel) => {
    if (pages[rel]) return pages[rel];
    const p = await ctx.newPage();
    p.on("pageerror", (e) => errs.push(rel + ": " + e.message));
    const r = await p.goto(base + rel, { waitUntil: "load" });
    if (!r || r.status() !== 200) throw new Error(rel + " didn't load");
    await p.waitForTimeout(150);
    return (pages[rel] = p);
  };
  const results = [];   // {key, ok, detail}
  const check = (key, ok, detail) => results.push({ key, ok: !!ok, detail });
  const inr = (n) => (n == null || isNaN(n) ? "—" : (n < 0 ? "−₹" : "₹") + Math.abs(Math.round(n)).toLocaleString("en-IN"));

  // ---- the reference: income-tax-calculator given the same gross salary and claims, and the rules built here
  const itc = await open("income-tax-calculator/");
  const L = await itc.evaluate(() => TB.tax.L);
  const S = await (await open("pro-salary-restructuring/")).evaluate(() => ({ PF_CEIL: TB.struct.PF_CEIL, MEAL: TB.struct.MEAL }));
  const CASES = cases(L, S);
  const REF = await itc.evaluate((list) => list.map((c) => {
    const R = __REF(c), F = document.getElementById("tf"), v = TB.T.read(F);
    const x = R.x, o = { salary: R.gross, basic: x.basic, hraex: R.hraEx, lta: x.lta, enps: x.enps, c80: x.epf + x.c80 + x.homePrin, nps1b: x.nps1b,
      d80: x.d80self, d80p: x.d80par, parsen: !!x.parSenior, age: x.age, home: x.homeInt };
    Object.assign(v, o); for (const k in o) v._given[k] = !!o[k];
    const n = TB.calc["income-tax-calculator"](v).n;
    // marginal relief at the surcharge lines: tax and surcharge above a line can't rise by more than the income over it
    let mr = null;
    if (c.edge && c.edge.d > 0) {
      const t = c.edge.rg === "old" ? R.odr : R.nwr, line = __REF(Object.assign({}, c, { ctc: c.ctc - c.edge.d }));
      const t0 = c.edge.rg === "old" ? line.odr : line.nwr;
      mr = { ti: t.ti, ti0: t0.ti, pre: t.total - t.cess, pre0: t0.total - t0.cess, relief: t.relief, sur: t.surcharge, sur0: t0.surcharge };
    }
    return { id: c.id, ref: { od: R.od, nw: R.nw, pick: R.pick }, itc: { od: n.oldTax, nw: n.newTax, pick: n.bestOld ? "old" : "new" }, mr: mr,
      tiOld: R.odr.ti, tiNew: R.nwr.ti };
  }), CASES);
  const ref = {};
  REF.forEach((r) => { ref[r.id] = r; });
  const tbl = [], log = [];
  for (const r of REF) {
    check("reference agrees with income-tax-calculator|" + r.id, r.ref.od === r.itc.od && r.ref.nw === r.itc.nw,
      r.id + ": rules here old " + inr(r.ref.od) + " new " + inr(r.ref.nw) + "; income-tax-calculator old " + inr(r.itc.od) + " new " + inr(r.itc.nw));
    if (r.mr) {
      const m = r.mr, over = m.ti - m.ti0;
      check("marginal relief at the line|" + r.id, m.pre <= m.pre0 + over + 1,
        r.id + ": tax before cess " + inr(m.pre) + " at " + inr(m.ti) + ", the line's " + inr(m.pre0) + " + " + inr(over) + " over it = " + inr(m.pre0 + over));
    }
  }

  // ---- every pro page against income-tax-calculator: tax in each regime and the cheaper regime
  const got = {};
  for (const [rel, fn] of Object.entries(PAGES)) {
    const p = await open(rel);
    got[rel] = await p.evaluate(`(${JSON.stringify(CASES)}).map(function (c) { try { return (${fn})(c); } catch (e) { return { err: e.message }; } })`);
  }
  CASES.forEach((c, i) => {
    const want = ref[c.id].itc, line = [c.id.padEnd(46) + " itc old " + inr(want.od).padStart(11) + " new " + inr(want.nw).padStart(11) + " " + want.pick];
    for (const rel of Object.keys(PAGES)) {
      const g = got[rel][i], nm = rel.replace(/\/$/, "");
      if (g.err) { check("runs|" + c.id + "|" + rel, false, nm + " threw: " + g.err); continue; }
      if (g.skip) continue;
      const bits = [];
      if (g.od !== want.od) bits.push("old " + inr(g.od) + " vs " + inr(want.od));
      if (g.nw !== want.nw) bits.push("new " + inr(g.nw) + " vs " + inr(want.nw));
      if (c.allow) {
        // one check a page for the allowances case, so a page that ignores them is one entry
        check("LTA, meal card and phone in CTC|" + rel, !bits.length && g.pick === want.pick, nm + ": " + (bits.join(", ") || "same tax") + "; picks " + g.pick + ", income-tax-calculator " + want.pick);
        if (bits.length || g.pick !== want.pick) line.push("    " + nm + ": " + (bits.join(", ") || "") + (g.pick !== want.pick ? " picks " + g.pick : ""));
        continue;
      }
      check("old-regime tax|" + c.id + "|" + rel, g.od === want.od, nm + " old regime " + inr(g.od) + ", income-tax-calculator " + inr(want.od));
      check("new-regime tax|" + c.id + "|" + rel, g.nw === want.nw, nm + " new regime " + inr(g.nw) + ", income-tax-calculator " + inr(want.nw));
      if (want.od !== want.nw) check("cheaper regime|" + c.id + "|" + rel, g.pick === want.pick, nm + " picks " + g.pick + ", income-tax-calculator " + want.pick + " (old " + inr(want.od) + ", new " + inr(want.nw) + ")");
      if (bits.length || (want.od !== want.nw && g.pick !== want.pick)) line.push("    " + nm + ": " + (bits.join(", ") || "") + (g.pick !== want.pick ? " picks " + g.pick : ""));
    }
    tbl.push(line.join("\n"));
  });

  // ---- a plan in the new regime asks you to put money only where it cuts tax there (employer NPS): an action to put money
  // into 80C, your own NPS or 80D that saves ₹0 in the plan's regime is money spent for nothing
  for (const rel of Object.keys(PAGES)) {
    const bad = [];
    CASES.forEach((c, i) => { const g = got[rel][i]; if (!g.acts || c.edge) return; g.acts.list.forEach((a) => { if (!(a[2] > 0)) bad.push(c.id.split(" ")[0] + " (" + g.acts.rg + "): “" + a[1] + "” ₹0"); }); });
    if (CASES.some((c, i) => got[rel][i].acts)) check("no ₹0 put-money actions|" + rel, !bad.length, rel.replace(/\/$/, "") + ": " + bad.length + " actions ask for money that saves nothing, e.g. " + bad.slice(0, 4).join("; "));
  }

  // ---- the savings they claim, recomputed with the reference
  const it = async (list) => itc.evaluate((l) => l.map((x) => { const R = __REF(x.c, x.add); return { od: R.od, nw: R.nw }; }), list);
  const ordinary = CASES.filter((c) => !c.edge && !c.allow);
  // pro-monthly-tax-plan: the plan fills 80C, own NPS to the 1B limit, 80D and employer NPS; its saving is today's tax less
  // the tax with all of them, in the regime it picks
  {
    const asks = ordinary.map((c) => {
      const g = got["pro-monthly-tax-plan/"][CASES.indexOf(c)], room = {};
      (g.items || []).forEach((x) => { room[x[0]] = x[1]; });
      return { c, add: { c80: room.c80 || 0, nps1b: room.nps1b || 0, d80self: room.d80self || 0, d80par: room.d80par || 0, enps: room.enps || 0 } };
    });
    const after = await it(asks);
    asks.forEach((a, k) => {
      const g = got["pro-monthly-tax-plan/"][CASES.indexOf(a.c)], rg = g.pick, want = (rg === "old" ? ref[a.c.id].itc.od : ref[a.c.id].itc.nw) - (rg === "old" ? after[k].od : after[k].nw);
      check("saving claimed|" + a.c.id + "|pro-monthly-tax-plan/", g.saving === want, "pro-monthly-tax-plan says " + inr(g.saving) + " (" + rg + " regime, filling " + JSON.stringify(a.add) + "); the reference " + inr(want));
      log.push("pro-monthly-tax-plan  " + a.c.id + ": " + rg + ", saving " + inr(g.saving) + " (reference " + inr(want) + "); rooms " + JSON.stringify(a.add));
      // in the new regime only employer NPS can cut tax, so an old-regime item there should not carry a saving
      if (rg === "new") (g.items || []).forEach((x) => { if (x[0] !== "enps") check("new regime: no saving from old-only items|" + a.c.id + "|" + x[0], !(x[2] > 0), x[0] + " saves " + inr(x[2]) + " in the new regime"); });
    });
  }
  // pro-investment-plan: ₹2 lakh to place; the tax after is the reference with the claims it makes, in its regime
  {
    const asks = ordinary.map((c) => {
      const cl = got["pro-investment-plan/"][CASES.indexOf(c)].inv.claims || {};
      return { c, add: { enps: cl.enps || 0, c80: cl.c80 || 0, nps1b: cl.nps || 0, d80self: cl.d80s || 0, d80par: cl.d80p || 0 } };
    });
    const after = await it(asks);
    asks.forEach((a, k) => {
      const v = got["pro-investment-plan/"][CASES.indexOf(a.c)].inv, w = v.regime === "old" ? after[k].od : after[k].nw;
      const base0 = Math.min(ref[a.c.id].itc.od, ref[a.c.id].itc.nw);
      check("tax after the plan|" + a.c.id + "|pro-investment-plan/", v.after === w, "pro-investment-plan: " + inr(v.after) + " after placing ₹2 lakh (" + v.regime + ", claims " + JSON.stringify(a.add) + "); the reference " + inr(w));
      check("saving claimed|" + a.c.id + "|pro-investment-plan/", v.saving === Math.max(0, base0 - w), "pro-investment-plan says " + inr(v.saving) + "; the reference: cheaper regime today " + inr(base0) + " less " + inr(w) + " = " + inr(base0 - w));
      log.push("pro-investment-plan   " + a.c.id + ": " + v.regime + ", saving " + inr(v.saving) + ", after " + inr(v.after) + " (reference " + inr(w) + "); claims " + JSON.stringify(a.add));
    });
  }
  // pro-salary-restructuring: the actions add up to the headline, which is today's tax less the plan's
  ordinary.forEach((c) => {
    const g = got["pro-salary-restructuring/"][CASES.indexOf(c)];
    check("actions add up|" + c.id + "|pro-salary-restructuring/", g.sum === g.saving && g.saving === g.cur - g.opt,
      "pro-salary-restructuring: actions " + inr(g.sum) + ", headline " + inr(g.saving) + ", today " + inr(g.cur) + " less the plan " + inr(g.opt) + " = " + inr(g.cur - g.opt));
  });
  // pro-scenario-compare: "fill 80C" (other 80C items at the limit) against the reference with the same items
  {
    const asks = ordinary.map((c) => ({ c, add: { c80: L.c80 - c.c80 } }));
    const after = await it(asks);
    asks.forEach((a, k) => {
      const s = got["pro-scenario-compare/"][CASES.indexOf(a.c)].sc;
      check("scenario old-regime tax|" + a.c.id + "|pro-scenario-compare/", s.taxOld === after[k].od, "pro-scenario-compare, 80C filled: old " + inr(s.taxOld) + ", the reference " + inr(after[k].od));
      const t0 = got["pro-scenario-compare/"][CASES.indexOf(a.c)], want = Math.min(ref[a.c.id].itc.od, ref[a.c.id].itc.nw) - Math.min(after[k].od, after[k].nw);
      check("scenario saving|" + a.c.id + "|pro-scenario-compare/", s.saving === want, "pro-scenario-compare: filling 80C saves " + inr(s.saving) + "; the reference (cheaper regime before and after) " + inr(want) + " (today " + inr(Math.min(t0.od, t0.nw)) + ")");
    });
  }
  // pro-family-multi-year-plan, one person: the moves are 80D for self and parents up to their limits
  {
    const asks = ordinary.map((c) => ({ c, add: { d80self: Math.max(0, (c.age >= 60 ? L.d80Senior : L.d80) - c.d80self), d80par: Math.max(0, (c.parSenior ? L.d80Senior : L.d80) - c.d80par) } }));
    const after = await it(asks);
    asks.forEach((a, k) => {
      const g = got["pro-family-multi-year-plan/"][CASES.indexOf(a.c)], want = Math.max(0, Math.min(ref[a.c.id].itc.od, ref[a.c.id].itc.nw) - Math.min(after[k].od, after[k].nw));
      check("saving claimed|" + a.c.id + "|pro-family-multi-year-plan/", g.saving === want, "pro-family-multi-year-plan says " + inr(g.saving) + "; the reference with 80D filled " + inr(want));
    });
  }
  // pro-retirement-plan: employer NPS, own NPS and 80C actions, taken one after the other, in its regime
  {
    const asks = ordinary.filter((c) => !got["pro-retirement-plan/"][CASES.indexOf(c)].skip).map((c) => { const g = got["pro-retirement-plan/"][CASES.indexOf(c)]; return { c, add: { enps: g.amts.enps, nps1b: g.amts.nps1b, c80: g.amts.c80 } }; });
    const after = await it(asks);
    asks.forEach((a, k) => {
      const g = got["pro-retirement-plan/"][CASES.indexOf(a.c)], before = g.pick === "old" ? ref[a.c.id].itc.od : ref[a.c.id].itc.nw;
      const aft = g.regime === "old" ? after[k].od : after[k].nw, want = before - aft;
      check("saving claimed|" + a.c.id + "|pro-retirement-plan/", g.saving === want, "pro-retirement-plan says " + inr(g.saving) + " (" + g.pick + " → " + g.regime + ", actions " + JSON.stringify(a.add) + "); the reference " + inr(want));
      log.push("pro-retirement-plan   " + a.c.id + ": saving " + inr(g.saving) + " (reference " + inr(want) + "); actions " + JSON.stringify(a.add));
    });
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
      else console.log("FIXED? " + r.key.replace(/\|/g, " / ") + "\n     " + fx + "\n     It passes now: remove its FIXME entry in tests/pro_crosscheck.js.");
    } else if (!r.ok) { fails++; console.log("FAIL " + r.key.replace(/\|/g, " / ") + ": " + r.detail); }
  }
  Object.keys(FIXME).filter((k) => !seen.has(k)).forEach((k) => console.log("FIXME entry matches no check (remove it): " + k));
  if (process.argv.includes("-v")) {
    console.log("\nTax by case: income-tax-calculator, then each pro page that differs:\n" + tbl.join("\n"));
    console.log("\nSavings:\n  " + log.join("\n  "));
  }
  console.log(`pro cross-check: ${Object.keys(PAGES).length} pro pages, ${CASES.length} cases; ${results.length} checks, ${fails} failed, ${skipped} known-bug checks skipped (FIXME above)`);
  process.exit(fails ? 1 : 0);
})();
