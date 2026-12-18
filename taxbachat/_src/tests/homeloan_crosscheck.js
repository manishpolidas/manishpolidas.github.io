// Home-loan interest and house property income or loss agree across every page that works them out, tax year 2026-27.
//   home-loan-tax-calculator          TB.calc: self-occupied and let-out, joint share, five-part pre-construction
//                                     interest, the ₹30,000 limit for a late-finished home
//   rental-income-tax-calculator      TB.calc: one let-out home, co-owner share, pre-construction interest
//   multiple-properties-tax-calculator TB.calc: self-occupied and let-out homes, ₹2 lakh in all
//   income-tax-calculator (and hi/)   TB.calc: home you live in, plus a let-out home's rent and interest
//   itr-filing-guide                  TB.itrg.build: the same fields as the income tax calculator, one regime at a time
//   old-vs-new (and hi/)              the page itself (calc.js): home-loan interest typed in, both taxes read off the page
//   march-tax-saver (and hi/)         TB.calc: home-loan interest among the deductions you have
//   payroll-investment-declaration    TB.calc: old-regime tax after the declaration
//   it-employee-tax-planner           TB.calc: home-loan interest
//   couple-tax-planner                TB.calc: a joint loan split between two co-borrowers
//   huf-tax-calculator                TB.calc: an HUF's let-out house (its taxable income, from the comparison boxes)
//   loss-carry-forward-register       TB.calc: a house property loss set off this year, carried forward or lost
//   home-loan-prepayment-calculator   TB.calc: the tax deduction lost in each year, old regime; nothing in the new
//   rent-vs-buy-calculator            TB.calc: tax buying saves in year 1
//   ask                               TB.ask.answer: "salary ... and home loan interest ..." questions
// Checks, for the same inputs:
//   - self-occupied interest of 0, ₹1, the cap − 1, the cap, the cap + 1 and well over it: every page deducts
//     min(interest, cap) in the old regime and gives the same old-regime tax; the new regime gives nothing for it;
//   - let-out: rent less property tax less 30% less interest, giving income, nil, or a loss just under, at, just over
//     and well over the set-off limit: the same income or loss everywhere; the old regime sets off up to the limit and
//     carries the rest forward; the new regime sets off nothing (the site says so: section 202) and carries nothing;
//   - co-borrowers: each claims their own share of the interest, each up to their own cap;
//   - pre-construction interest, one fifth a year for five years, on every page that takes it, inside the
//     self-occupied cap (Finance Act 2026) and in full against rent;
//   - the year-by-year tax effect on the prepayment and rent-vs-buy calculators matches the home loan calculator for
//     that year's interest (to the rupee, give or take ₹1 for paise of interest);
//   - blank and zero inputs: no "NaN", "Infinity", "undefined" or "−₹0" in what the page shows.
// The caps (TB.tax.L.home24b, TB.tax.L.hpLoss, the standard deductions) are read from static/tax.js; the ₹30,000 limit
// for repairs or a late-finished home is read from the home loan calculator's code.
// By design, not compared:
//   - Ask answers salary questions only: a question about rent received gets a curated answer, not a sum
//     (taxFor returns null for "rental"), so it has no let-out case. It takes the interest as a deduction rather than as a
//     house property loss, which gives the same tax whenever the salary covers it. It reads a figure under ₹1,000 only
//     with ₹ before it (so ages and counts aren't taken as amounts), so the interest is asked with a ₹ sign.
//   - The salary planners (old-vs-new, march-tax-saver, payroll-investment-declaration, it-employee-tax-planner,
//     couple-tax-planner, ask, rent-vs-buy, prepayment) take only a home you live in, not a let-out home.
//   - income-tax-calculator, itr-filing-guide, multiple-properties-tax-calculator and couple-tax-planner have no
//     pre-construction field in five parts (multiple-properties takes this year's fifth, so it gets the fifth);
//     income-tax-calculator has no co-owner share.
//   - The HUF calculator has no salary and no rebate (an HUF gets neither): only its taxable income is compared.
//   - multiple-properties-tax-calculator needs some figure for a home, so it gets no "interest 0" case.
//   - Other pages take the interest on a home you live in as one input among many and cap it with TB.tax.L.home24b:
//     the CTC-based pro planners, salary-simulator, advance-tax-calculator, the Form 16 checker, bulk-tax-calculator,
//     the salary pages and the deduction pickers. They aren't compared here; regime_crosscheck.js and
//     deduction_crosscheck.js cover their salary and other deductions.
// Known disagreements are reported as SKIP with a FIXME and don't fail the run (pattern of tests/regime_crosscheck.js).
//   node taxbachat/_src/tests/homeloan_crosscheck.js [-v]      (build first)
const { chromium } = require("playwright");
const serve = require("./serve");

const TODAY = new Date("2026-12-18T12:00:00+05:30");   // tax year 2026-27, whatever the real clock or TB_TODAY says
const YEAR = "2026-27";
const SALARIES = [1500000, 2500000];

// Known disagreements: check key -> note. The check still runs; a pass prints "FIXED?" so the entry can go.
const FIXME = {
  "₹ before both figures: the same sum|ask|salary ₹15,00,000, interest ₹2,00,000": "FIXME: Ask, 'My salary is ₹15,00,000 and home loan interest is " +
    "₹2,00,000. How much tax?' gives no sum: the ₹15,00,000 is read as the home-loan interest (homeint ₹15,00,000, no salary) and the curated " +
    "home-loan-interest answer is shown instead. Without the ₹ signs, or with '15 lakh', it works out old-regime tax ₹1,95,000 (checked above). Found 18 Dec 2026",
  "the lower limit|multiple-properties-tax-calculator|interest ₹1,50,000, limit ₹30,000": "FIXME: one home you live in, late-finished (₹30,000 limit), " +
    "₹1,50,000 interest, salary ₹20 lakh, no 'rent it could fetch' typed. The home loan calculator deducts ₹30,000 (old-regime tax ₹4,04,040). " +
    "multiple-properties-tax-calculator tries treating the home as deemed let out instead, at a nil annual value because the rent it could fetch is blank, " +
    "so all ₹1,50,000 of interest becomes a loss set off against salary (house property −₹1,50,000, old-regime tax ₹3,66,600, ₹37,440 less) and it advises " +
    "treating no home as self-occupied. A deemed-let-out home is taxed on the rent it could fetch, which is never nil; the page's 'enter an expected rent' " +
    "hint shows only with more than two homes. With a rent it could fetch typed (₹2,40,000) the two pages agree (checked below). Found 18 Dec 2026"
};

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ serviceWorkers: "block" });
  await ctx.clock.setFixedTime(TODAY);
  await ctx.route((u) => !u.href.startsWith(base.replace(/taxbachat\/$/, "")), (r) => r.abort());   // no network
  const errs = [];
  const pages = {};
  const open = async (rel) => {
    if (pages[rel]) return pages[rel];
    const p = await ctx.newPage();
    p.on("pageerror", (e) => errs.push(rel + ": " + e.message));
    const r = await p.goto(base + rel, { waitUntil: "load" });
    if (!r || r.status() !== 200) throw new Error(rel + " didn't load");
    await p.waitForTimeout(150);
    pages[rel] = p;
    return p;
  };
  // Run a tool's calc with these inputs on top of the form's defaults (as tests/run.js does, rows made first).
  const calc = async (rel, slug, list) => (await open(rel)).evaluate(([slug, list]) => {
    const F = document.getElementById("tf"), C = TB.calc[slug];
    return list.map((inp) => {
      if (F && TB.T.setRows) TB.T.setRows(inp);
      const v = F ? TB.T.read(F) : { _given: {} };
      Object.keys(inp).forEach((k) => { v[k] = inp[k]; v._given[k] = inp[k] !== "" && inp[k] != null; });
      const r = C(v);
      return { n: r.n || {}, empty: !!r.empty, emptySub: r.emptySub || "", cmp: r.cmp || null, table: r.table ? r.table.rows.map((x) => x.cells || x) : null };
    });
  }, [slug, list]);
  // The engine, for the figures every page should reach.
  const engine = async (list) => (await open("income-tax-calculator/")).evaluate((list) => list.map((o) => TB.tax.compute(o).total), list);

  const results = [];   // {key, ok, detail}
  const check = (key, ok, detail) => results.push({ key, ok: !!ok, detail });
  const inr = (n) => (n < 0 ? "−" : "") + "₹" + Math.abs(Math.round(Number(n))).toLocaleString("en-IN");
  const eq = (a, b, tol) => typeof a === "number" && typeof b === "number" && Math.abs(a - b) <= (tol || 0);

  // ---- the site's own limits
  const R0 = await (await open("home-loan-tax-calculator/")).evaluate(() => {
    const L = TB.tax.L, src = TB.calc["home-loan-tax-calculator"].toString(), m = /v\.late \? (\d+) : (\d+)/.exec(src);
    return { cap: L.home24b, loss: L.hpLoss, stdOld: L.stdOld, stdNew: L.stdNew, cap30: m ? +m[1] : null, capHl: m ? +m[2] : null };
  });
  check("limits read from tax.js and the home loan calculator", R0.cap > 0 && R0.loss > 0 && R0.cap30 > 0 && R0.stdOld > 0, JSON.stringify(R0));
  check("the home loan calculator's own self-occupied cap is TB.tax.L.home24b|home-loan-tax-calculator", R0.capHl === R0.cap,
    "allow-home.js uses " + inr(R0.capHl) + ", TB.tax.L.home24b is " + inr(R0.cap));
  const CAP = R0.cap, LOSS = R0.loss, CAP30 = R0.cap30;

  // ---- 1. a home you live in: interest just under, at and over the cap
  const XS = [0, 1, CAP - 1, CAP, CAP + 1, CAP + 150000];
  const SO = [];
  SALARIES.forEach((S) => XS.forEach((X) => SO.push({ S, X })));
  const soWant = await engine(SO.flatMap(({ S, X }) => [{ regime: "old", salary: S, hp: -Math.min(X, CAP) }, { regime: "new", salary: S }]));
  SO.forEach((c, i) => { c.old = soWant[2 * i]; c.nw = soWant[2 * i + 1]; c.lbl = "salary " + inr(c.S) + ", interest " + inr(c.X); });
  const soCheck = (page, c, got) => {
    if (got.empty) { check("works out a result|" + page + "|" + c.lbl, false, "empty: " + got.emptySub); return; }
    if (got.ded != null) check("interest deducted, old regime = min(interest, cap)|" + page + "|" + c.lbl, got.ded === Math.min(c.X, CAP), inr(got.ded) + ", want " + inr(Math.min(c.X, CAP)));
    if (got.old != null) check("old-regime tax|" + page + "|" + c.lbl, got.old === c.old, inr(got.old) + ", want " + inr(c.old) + " (salary less " + inr(R0.stdOld) + " less " + inr(Math.min(c.X, CAP)) + ")");
    if (got.nw != null) check("new regime: no relief for a home you live in|" + page + "|" + c.lbl, got.nw === c.nw, inr(got.nw) + ", want " + inr(c.nw) + " (the tax with no loan)");
    if (got.best != null) check("cheaper regime's tax|" + page + "|" + c.lbl, got.best === Math.min(c.old, c.nw), inr(got.best) + ", want " + inr(Math.min(c.old, c.nw)));
  };
  const hl = await calc("home-loan-tax-calculator/", "home-loan-tax-calculator", SO.map((c) => ({ use: "self", home: c.X, prin: c.X ? 0 : 1, salary: c.S })));
  SO.forEach((c, i) => {
    soCheck("home-loan-tax-calculator", c, { empty: hl[i].empty, emptySub: hl[i].emptySub, ded: hl[i].n.ded, old: hl[i].n.oldTax, nw: hl[i].n.newTax });
    if (!hl[i].empty) {
      check("interest over the cap shown as not deducted|home-loan-tax-calculator|" + c.lbl, hl[i].n.lost === Math.max(0, c.X - CAP), inr(hl[i].n.lost));
      check("new regime saves nothing|home-loan-tax-calculator|" + c.lbl, hl[i].n.nSave === 0, inr(hl[i].n.nSave));
    }
  });
  for (const rel of ["income-tax-calculator/", "hi/income-tax-calculator/"]) {
    const r = await calc(rel, "income-tax-calculator", SO.map((c) => ({ year: YEAR, salary: c.S, home: c.X })));
    SO.forEach((c, i) => soCheck(rel.replace(/\/$/, ""), c, { empty: r[i].empty, emptySub: r[i].emptySub, old: r[i].n.oldTax, nw: r[i].n.newTax,
      ded: -r[i].n.hpOld }));
  }
  const itrg = await (await open("itr-filing-guide/")).evaluate(([list, year]) => list.map((c) => ["old", "new"].map((rg) => {
    const r = TB.itrg.build({ year, salary: c.S, home: c.X, regime: rg, _given: {} });
    return r.empty ? null : r.n.tax;
  })), [SO, YEAR]);
  SO.forEach((c, i) => soCheck("itr-filing-guide", c, { old: itrg[i][0], nw: itrg[i][1] }));
  for (const rel of ["march-tax-saver/", "hi/march-tax-saver/"]) {
    const r = await calc(rel, "march-tax-saver", SO.map((c) => ({ sal: c.S, home: c.X, basic: 0, epf: 0, c80: 0, d80s: 0, d80p: 0, nps: 0, other: 0, age: "30" })));
    SO.forEach((c, i) => soCheck(rel.replace(/\/$/, ""), c, { empty: r[i].empty, emptySub: r[i].emptySub, old: r[i].n.cur, nw: r[i].n.newT }));
  }
  const pd = await calc("payroll-investment-declaration/", "payroll-investment-declaration", SO.map((c) => ({ salary: c.S, basic: 0, age: 30, regime: "old",
    hra: 0, rent: 0, epf: 0, prin: 0, c80x: 0, nps: 0, enps: 0, d80: 0, d80p: 0, home: c.X, lta: 0 })));
  SO.forEach((c, i) => soCheck("payroll-investment-declaration", c, { empty: pd[i].empty, emptySub: pd[i].emptySub, ded: pd[i].n.home, old: pd[i].n.afterOld, nw: pd[i].n.afterNew }));
  const sx = await calc("it-employee-tax-planner/", "it-employee-tax-planner", SO.map((c) => ({ fixed: c.S, home: c.X })));
  SO.forEach((c, i) => soCheck("it-employee-tax-planner", c, { empty: sx[i].empty, emptySub: sx[i].emptySub, old: sx[i].n.oldTax, nw: sx[i].n.newTax }));
  const cp = await calc("couple-tax-planner/", "couple-tax-planner", SO.map((c) => ({ a_sal: c.S, hl_int: c.X, hl_sa: 100 })));
  SO.forEach((c, i) => soCheck("couple-tax-planner", c, { empty: cp[i].empty, emptySub: cp[i].emptySub, best: cp[i].n.beforeA }));
  const SOm = SO.filter((c) => c.X > 0);
  const mp = await calc("multiple-properties-tax-calculator/", "multiple-properties-tax-calculator", SOm.map((c) => ({ name_1: "Home", kind_1: "self", int_1: c.X, salary: c.S })));
  SOm.forEach((c, i) => soCheck("multiple-properties-tax-calculator", c, { empty: mp[i].empty, emptySub: mp[i].emptySub, ded: -mp[i].n.oldHp, old: mp[i].n.oldTax, nw: mp[i].n.newTax }));
  // old-vs-new: typed into the page itself
  for (const rel of ["old-vs-new/", "hi/old-vs-new/"]) {
    const p = await open(rel);
    const r = await p.evaluate(async (list) => {
      const set = (id, x) => { const e = document.getElementById(id); e.value = x === "" ? "" : String(x); e.dispatchEvent(new Event("input", { bubbles: true })); };
      const rs = (t) => +(t.replace(/[^\d]/g, "") || 0);
      const row = (names) => { const dt = [...document.querySelectorAll("#oldDl dt")].find((d) => names.includes(d.textContent.trim())); return dt ? rs(dt.nextElementSibling.textContent) : 0; };
      const out = [];
      for (const c of list) {
        document.querySelectorAll("main input").forEach((e) => { if (!/checkbox|radio|hidden/.test(e.type) && e.value) set(e.id, ""); });
        set("gross", c.S); set("home", c.X || "");
        await new Promise((ok) => setTimeout(ok, 30));
        out.push({ ded: row(["Home loan interest", "गृह ऋण का ब्याज"]), old: rs(document.getElementById("oldTax").textContent), nw: rs(document.getElementById("newTax").textContent) });
      }
      return out;
    }, SO);
    SO.forEach((c, i) => soCheck(rel.replace(/\/$/, ""), c, r[i]));
  }
  // Ask
  const ask = await (await open("ask/")).evaluate((list) => list.map((c) => {
    const q = "My salary is " + c.S / 1e5 + " lakh and home loan interest is ₹" + c.X.toLocaleString("en-IN") + ". How much tax?";
    const a = TB.ask.answer(q), t = a.tax;
    return t && t.old ? { old: t.old.total, nw: t["new"].total, ded: t.ded, q } : { empty: true, emptySub: "no sum for: " + q + " (" + a.intent + ")" };
  }), SO);
  SO.forEach((c, i) => soCheck("ask", c, ask[i]));
  // the same question with ₹ before both figures
  const askR = await pages["ask/"].evaluate(() => { const a = TB.ask.answer("My salary is ₹15,00,000 and home loan interest is ₹2,00,000. How much tax?");
    return { intent: a.intent, sal: a.nums.salary || 0, hi: a.nums.homeint || 0, old: a.tax && a.tax.old ? a.tax.old.total : null }; });
  const askWant = SO.find((c) => c.S === 1500000 && c.X === CAP);
  check("₹ before both figures: the same sum|ask|salary ₹15,00,000, interest ₹2,00,000", askR.intent === "tax-calc" && askR.sal === 1500000 && askR.hi === CAP && askR.old === askWant.old,
    "intent " + askR.intent + ", salary read " + inr(askR.sal) + ", interest read " + inr(askR.hi) + ", old-regime tax " + (askR.old == null ? "none" : inr(askR.old)) + "; want " + inr(askWant.old));

  // ---- 2. a let-out home: income, nil, and a loss under, at and over the set-off limit
  const RENT = 240000, MTAX = 20000, NAV = RENT - MTAX, R30 = Math.round(NAV * 0.3), ROOM = NAV - R30;   // what the interest must pass for a loss
  const LOSSES = [-50000, 0, 1, LOSS - 1, LOSS, LOSS + 1, 2 * LOSS + 12345];
  const LO = [];
  SALARIES.forEach((S) => LOSSES.forEach((loss) => LO.push({ S, loss, I: ROOM + loss })));
  const loWant = await engine(LO.flatMap(({ S, loss }) => [{ regime: "old", salary: S, hp: -loss }, { regime: "new", salary: S, hp: -loss }, { regime: "new", salary: S }]));
  LO.forEach((c, i) => {
    c.old = loWant[3 * i]; c.nw = loWant[3 * i + 1]; c.nw0 = loWant[3 * i + 2];
    c.setoff = Math.max(0, Math.min(c.loss, LOSS)); c.cf = Math.max(0, c.loss - LOSS);
    c.lbl = "salary " + inr(c.S) + ", rent " + inr(RENT) + ", property tax " + inr(MTAX) + ", interest " + inr(c.I) + " (" + (c.loss > 0 ? "loss " + inr(c.loss) : "income " + inr(-c.loss)) + ")";
  });
  const loCheck = (page, c, got) => {
    if (got.empty) { check("works out a result|" + page + "|" + c.lbl, false, "empty: " + got.emptySub); return; }
    if (got.hp != null) check("income or loss from the house|" + page + "|" + c.lbl, got.hp === -c.loss, inr(got.hp) + ", want " + inr(-c.loss) + " (" + inr(NAV) + " − 30% " + inr(R30) + " − " + inr(c.I) + ")");
    if (got.hpOld != null) check("house property in the old regime, after the set-off limit|" + page + "|" + c.lbl, got.hpOld === (c.loss > 0 ? -c.setoff : -c.loss), inr(got.hpOld) + ", want " + inr(c.loss > 0 ? -c.setoff : -c.loss));
    if (got.hpNew != null) check("house property in the new regime: a loss isn't set off|" + page + "|" + c.lbl, got.hpNew === Math.max(0, -c.loss), inr(got.hpNew) + ", want " + inr(Math.max(0, -c.loss)));
    if (got.setoff != null) check("old regime: set off up to the limit|" + page + "|" + c.lbl, got.setoff === c.setoff, inr(got.setoff) + ", want " + inr(c.setoff));
    if (got.cf != null) check("old regime: the rest carried forward|" + page + "|" + c.lbl, got.cf === c.cf, inr(got.cf) + ", want " + inr(c.cf));
    if (got.newLost != null) check("new regime: the whole loss is lost|" + page + "|" + c.lbl, got.newLost === Math.max(0, c.loss), inr(got.newLost) + ", want " + inr(Math.max(0, c.loss)));
    if (got.old != null) check("old-regime tax|" + page + "|" + c.lbl, got.old === c.old, inr(got.old) + ", want " + inr(c.old));
    if (got.nw != null) check("new-regime tax|" + page + "|" + c.lbl, got.nw === c.nw && (c.loss < 0 || got.nw === c.nw0), inr(got.nw) + ", want " + inr(c.nw) + (c.loss >= 0 ? " (no loss set off: " + inr(c.nw0) + ")" : ""));
  };
  const hlL = await calc("home-loan-tax-calculator/", "home-loan-tax-calculator", LO.map((c) => ({ use: "let", home: c.I, prin: 0, rentin: RENT, mtax: MTAX, salary: c.S })));
  LO.forEach((c, i) => loCheck("home-loan-tax-calculator", c, { empty: hlL[i].empty, emptySub: hlL[i].emptySub, hp: hlL[i].n.hp, setoff: hlL[i].n.setoff, cf: hlL[i].n.cf,
    newLost: hlL[i].n.newLost, old: hlL[i].n.oldTax, nw: hlL[i].n.newTax }));
  const rl = await calc("rental-income-tax-calculator/", "rental-income-tax-calculator", LO.map((c) => ({ rent: RENT / 12, mtax: MTAX, int: c.I, salary: c.S })));
  LO.forEach((c, i) => loCheck("rental-income-tax-calculator", c, { empty: rl[i].empty, emptySub: rl[i].emptySub, hp: rl[i].n.hp, setoff: rl[i].n.setoff, cf: rl[i].n.cf,
    old: rl[i].n.oldTax, nw: rl[i].n.newTax }));
  const mpL = await calc("multiple-properties-tax-calculator/", "multiple-properties-tax-calculator", LO.map((c) => ({ name_1: "Flat", kind_1: "let", act_1: RENT, mtax_1: MTAX, int_1: c.I, salary: c.S })));
  LO.forEach((c, i) => loCheck("multiple-properties-tax-calculator", c, { empty: mpL[i].empty, emptySub: mpL[i].emptySub, hp: mpL[i].n.oldHp, old: mpL[i].n.oldTax, nw: mpL[i].n.newTax }));
  for (const rel of ["income-tax-calculator/", "hi/income-tax-calculator/"]) {
    const r = await calc(rel, "income-tax-calculator", LO.map((c) => ({ year: YEAR, salary: c.S, lrent: RENT, mtax: MTAX, lint: c.I })));
    LO.forEach((c, i) => loCheck(rel.replace(/\/$/, ""), c, { empty: r[i].empty, emptySub: r[i].emptySub, hpOld: r[i].n.hpOld, hpNew: r[i].n.hpNew, old: r[i].n.oldTax, nw: r[i].n.newTax }));
  }
  const itrgL = await (await open("itr-filing-guide/")).evaluate(([list, year, RENT, MTAX]) => list.map((c) => ["old", "new"].map((rg) => {
    const r = TB.itrg.build({ year, salary: c.S, lrent: RENT, mtax: MTAX, lint: c.I, regime: rg, _given: {} });
    return r.empty ? null : r.n.tax;
  })), [LO, YEAR, RENT, MTAX]);
  LO.forEach((c, i) => loCheck("itr-filing-guide", c, { old: itrgL[i][0], nw: itrgL[i][1] }));
  // HUF: no salary, so the other income stands in for it; the taxable income shows what the house added or took off
  const OTH = 1500000;
  const huf = await calc("huf-tax-calculator/", "huf-tax-calculator", LOSSES.map((loss) => ({ rent: RENT, munic: MTAX, hli: ROOM + loss, oth: OTH, src: "", c80: 0, d80: 0 })));
  LOSSES.forEach((loss, i) => {
    const lbl = "other income " + inr(OTH) + ", rent " + inr(RENT) + ", municipal tax " + inr(MTAX) + ", interest " + inr(ROOM + loss), r = huf[i];
    if (r.empty || !r.cmp) { check("works out a result|huf-tax-calculator|" + lbl, false, "empty: " + r.emptySub); return; }
    const tiN = r.cmp[0].rows[0][1], tiO = r.cmp[1].rows[0][1];
    check("taxable income, old regime (loss set off up to the limit)|huf-tax-calculator|" + lbl, tiO === OTH + (loss > 0 ? -Math.min(loss, LOSS) : -loss),
      inr(tiO) + ", want " + inr(OTH + (loss > 0 ? -Math.min(loss, LOSS) : -loss)));
    check("taxable income, new regime (no loss set off)|huf-tax-calculator|" + lbl, tiN === OTH + Math.max(0, -loss), inr(tiN) + ", want " + inr(OTH + Math.max(0, -loss)));
  });
  // Loss register: the loss as worked out above, against salary after the standard deduction
  const LOp = LO.filter((c) => c.loss > 0);
  const lcIn = [];
  LOp.forEach((c) => ["old", "new"].forEach((rg) => lcIn.push({ yr_1: YEAR, typ_1: "hp", amt_1: c.loss, ot_1: "yes", i_sal: c.S - R0.stdOld, regime: rg, cy: YEAR })));
  const lc = await calc("loss-carry-forward-register/", "loss-carry-forward-register", lcIn);
  LOp.forEach((c, i) => {
    const o = lc[2 * i].n, nw = lc[2 * i + 1].n;
    check("old regime: set off up to the limit, the rest carried|loss-carry-forward-register|" + c.lbl, o.setoff === c.setoff && o.carried === c.cf && o.lapsed === 0,
      "set off " + inr(o.setoff) + ", carried " + inr(o.carried) + ", lost " + inr(o.lapsed) + "; want " + inr(c.setoff) + ", " + inr(c.cf) + ", ₹0");
    check("new regime: nothing set off or carried, the loss is lost|loss-carry-forward-register|" + c.lbl, nw.setoff === 0 && nw.carried === 0 && nw.lapsed === c.loss,
      "set off " + inr(nw.setoff) + ", carried " + inr(nw.carried) + ", lost " + inr(nw.lapsed) + "; want ₹0, ₹0, " + inr(c.loss));
  });

  // ---- 3. co-borrowers: each claims their own share, up to their own cap
  const JOINT = [{ H: 300000, P: 200000, sa: 50 }, { H: 500000, P: 200000, sa: 50 }, { H: 2 * CAP, P: 0, sa: 50 }, { H: 2 * CAP + 2, P: 0, sa: 50 }, { H: 600000, P: 300000, sa: 30 }];
  const SA = 2000000, SB = 1200000;
  const jIn = [];
  JOINT.forEach((j) => { jIn.push({ use: "self", home: j.H, prin: j.P, share: j.sa, salary: SA }); jIn.push({ use: "self", home: j.H, prin: j.P, share: 100 - j.sa, salary: SB }); });
  const hlJ = await calc("home-loan-tax-calculator/", "home-loan-tax-calculator", jIn);
  const cpJ = await calc("couple-tax-planner/", "couple-tax-planner", JOINT.map((j) => ({ a_sal: SA, b_sal: SB, hl_int: j.H, hl_prin: j.P, hl_sa: j.sa })));
  JOINT.forEach((j, i) => {
    const a = hlJ[2 * i].n, b = hlJ[2 * i + 1].n, lbl = "interest " + inr(j.H) + ", principal " + inr(j.P) + ", split " + j.sa + "/" + (100 - j.sa);
    const wantA = Math.min(Math.round(j.H * j.sa / 100), CAP), wantB = Math.min(Math.round(j.H * (100 - j.sa) / 100), CAP);
    check("each co-borrower deducts their share up to their own cap|home-loan-tax-calculator|" + lbl, a.ded === wantA && b.ded === wantB,
      "you " + inr(a.ded) + ", co-owner " + inr(b.ded) + "; want " + inr(wantA) + " and " + inr(wantB) + " (" + inr(wantA + wantB) + " in all)");
    check("the co-owner's share shown is the other part|home-loan-tax-calculator|" + lbl, a.coI === j.H - Math.round(j.H * j.sa / 100), inr(a.coI));
    const c = cpJ[i].n;
    check("each partner's tax with their share of the loan|couple-tax-planner|" + lbl,
      c.beforeA === Math.min(a.oldTax, a.newTax) && c.beforeB === Math.min(b.oldTax, b.newTax),
      "couple planner " + inr(c.beforeA) + " and " + inr(c.beforeB) + "; home loan calculator for each share " + inr(Math.min(a.oldTax, a.newTax)) + " and " + inr(Math.min(b.oldTax, b.newTax)));
  });
  // a jointly owned let-out home: each co-owner's share of the rent and interest
  const JL = [{ I: 400000, sa: 50 }, { I: 900000, sa: 50 }, { I: 900000, sa: 25 }];
  const hlJL = await calc("home-loan-tax-calculator/", "home-loan-tax-calculator", JL.map((j) => ({ use: "let", home: j.I, prin: 0, rentin: RENT, mtax: MTAX, share: j.sa, salary: SA })));
  const rlJL = await calc("rental-income-tax-calculator/", "rental-income-tax-calculator", JL.map((j) => ({ rent: RENT / 12, mtax: MTAX, int: j.I, share: j.sa, salary: SA })));
  JL.forEach((j, i) => {
    const lbl = "let out, rent " + inr(RENT) + ", interest " + inr(j.I) + ", your share " + j.sa + "%", a = hlJL[i].n, b = rlJL[i].n;
    const s = j.sa / 100, want = Math.round(NAV * s - Math.round(NAV * s * 0.3) - j.I * s);
    check("co-owner's income or loss from the house|home-loan-tax-calculator|" + lbl, a.hp === want, inr(a.hp) + ", want " + inr(want));
    check("co-owner's income or loss from the house|rental-income-tax-calculator|" + lbl, b.hp === want, inr(b.hp) + ", want " + inr(want));
    check("co-owner: same set-off, carry forward and taxes|rental-income-tax-calculator vs home-loan-tax-calculator|" + lbl,
      a.setoff === b.setoff && a.cf === b.cf && a.oldTax === b.oldTax && a.newTax === b.newTax,
      "home loan: set off " + inr(a.setoff) + ", carried " + inr(a.cf) + ", taxes " + inr(a.oldTax) + " / " + inr(a.newTax) + "; rental: " + inr(b.setoff) + ", " + inr(b.cf) + ", " + inr(b.oldTax) + " / " + inr(b.newTax));
  });

  // ---- 4. pre-construction interest in five parts
  const PRE = 300000, FIFTH = PRE / 5, POS = { 1: "2026", 2: "2025", 3: "2024", 4: "2023", 5: "2022" };
  const steps = [0, 1, 2, 3, 4, 5];
  // let out: in full, against the rent
  const preL = steps.map((k) => ({ k, I: 100000 }));
  const hlP = await calc("home-loan-tax-calculator/", "home-loan-tax-calculator", preL.map((c) => ({ use: "let", home: c.I, prin: 0, rentin: RENT, mtax: MTAX, pre: PRE, pos: c.k ? POS[c.k] : "done", salary: SA })));
  const rlP = await calc("rental-income-tax-calculator/", "rental-income-tax-calculator", preL.map((c) => ({ rent: RENT / 12, mtax: MTAX, int: c.I, pre: PRE, prey: String(c.k), salary: SA })));
  preL.forEach((c, i) => {
    const lbl = "let out, interest " + inr(c.I) + ", pre-construction " + inr(PRE) + (c.k ? ", part " + c.k + " of 5" : ", none this year (finished before April 2022)");
    const fifth = c.k ? FIFTH : 0, want = ROOM - c.I - fifth;
    check("one fifth this year|home-loan-tax-calculator|" + lbl, hlP[i].n.pre5 === fifth, inr(hlP[i].n.pre5) + ", want " + inr(fifth));
    check("one fifth this year|rental-income-tax-calculator|" + lbl, rlP[i].n.pre5 === fifth, inr(rlP[i].n.pre5) + ", want " + inr(fifth));
    check("income or loss from the house|home-loan-tax-calculator|" + lbl, hlP[i].n.hp === want, inr(hlP[i].n.hp) + ", want " + inr(want));
    check("income or loss from the house|rental-income-tax-calculator|" + lbl, rlP[i].n.hp === want, inr(rlP[i].n.hp) + ", want " + inr(want));
    check("same taxes|rental-income-tax-calculator vs home-loan-tax-calculator|" + lbl, hlP[i].n.oldTax === rlP[i].n.oldTax && hlP[i].n.newTax === rlP[i].n.newTax,
      inr(hlP[i].n.oldTax) + " / " + inr(hlP[i].n.newTax) + " vs " + inr(rlP[i].n.oldTax) + " / " + inr(rlP[i].n.newTax));
  });
  // a home you live in: the fifth shares the cap with this year's interest; multiple-properties takes the fifth as typed
  const preS = [];
  [100000, 150000, CAP, 0].forEach((X) => [1, 3, 5].forEach((k) => preS.push({ X, k })));
  const hlPS = await calc("home-loan-tax-calculator/", "home-loan-tax-calculator", preS.map((c) => ({ use: "self", home: c.X, prin: 0, pre: PRE, pos: POS[c.k], salary: SA })));
  const mpPS = await calc("multiple-properties-tax-calculator/", "multiple-properties-tax-calculator", preS.map((c) => ({ name_1: "Home", kind_1: "self", int_1: c.X, pre_1: FIFTH, salary: SA })));
  preS.forEach((c, i) => {
    const lbl = "lived in, interest " + inr(c.X) + ", pre-construction " + inr(PRE) + ", part " + c.k + " of 5", want = Math.min(c.X + FIFTH, CAP);
    check("interest and the fifth inside the cap|home-loan-tax-calculator|" + lbl, hlPS[i].n.ded === want && hlPS[i].n.lost === c.X + FIFTH - want,
      "deducted " + inr(hlPS[i].n.ded) + ", not deducted " + inr(hlPS[i].n.lost) + "; want " + inr(want) + " and " + inr(c.X + FIFTH - want));
    check("interest and the fifth inside the cap|multiple-properties-tax-calculator|" + lbl, mpPS[i].n.oldHp === -want, inr(mpPS[i].n.oldHp) + ", want " + inr(-want));
    check("same old-regime tax|multiple-properties-tax-calculator vs home-loan-tax-calculator|" + lbl, mpPS[i].n.oldTax === hlPS[i].n.oldTax && mpPS[i].n.newTax === hlPS[i].n.newTax,
      inr(mpPS[i].n.oldTax) + " / " + inr(mpPS[i].n.newTax) + " vs " + inr(hlPS[i].n.oldTax) + " / " + inr(hlPS[i].n.newTax));
  });
  // not finished yet: nothing deductible
  const nf = await calc("home-loan-tax-calculator/", "home-loan-tax-calculator", [{ use: "self", home: 150000, prin: 100000, pre: PRE, pos: "no", salary: SA }]);
  check("home not finished: nothing deducted|home-loan-tax-calculator", nf[0].n.ded === 0 && nf[0].n.c80 === 0 && nf[0].n.save === 0, "deducted " + inr(nf[0].n.ded) + ", 80C " + inr(nf[0].n.c80) + ", saved " + inr(nf[0].n.save));
  // the lower limit for a late-finished home (or repairs)
  const LATE = [CAP30 - 1, CAP30, CAP30 + 1, 150000];
  const hlLate = await calc("home-loan-tax-calculator/", "home-loan-tax-calculator", LATE.flatMap((X) => [{ use: "self", home: X, prin: 0, late: true, salary: SA }, { use: "self", home: X, prin: 0, purpose: "fix", salary: SA }]));
  const mpLate = await calc("multiple-properties-tax-calculator/", "multiple-properties-tax-calculator", LATE.map((X) => ({ name_1: "Home", kind_1: "self", int_1: X, cap30_1: true, salary: SA })));
  const mpLateExp = await calc("multiple-properties-tax-calculator/", "multiple-properties-tax-calculator", LATE.map((X) => ({ name_1: "Home", kind_1: "self", exp_1: RENT, int_1: X, cap30_1: true, salary: SA })));
  LATE.forEach((X, i) => {
    const lbl = "interest " + inr(X) + ", limit " + inr(CAP30), want = Math.min(X, CAP30);
    check("late-finished home: the lower limit|home-loan-tax-calculator|" + lbl, hlLate[2 * i].n.ded === want, inr(hlLate[2 * i].n.ded) + ", want " + inr(want));
    check("repairs: the lower limit|home-loan-tax-calculator|" + lbl, hlLate[2 * i + 1].n.ded === want, inr(hlLate[2 * i + 1].n.ded) + ", want " + inr(want));
    check("the lower limit|multiple-properties-tax-calculator|" + lbl, mpLate[i].n.oldHp === -want && mpLate[i].n.oldTax === hlLate[2 * i].n.oldTax,
      "house property " + inr(mpLate[i].n.oldHp) + ", old tax " + inr(mpLate[i].n.oldTax) + "; home loan calculator " + inr(-hlLate[2 * i].n.ded) + ", " + inr(hlLate[2 * i].n.oldTax));
    check("the lower limit, with the rent it could fetch|multiple-properties-tax-calculator|" + lbl + ", rent it could fetch " + inr(RENT), mpLateExp[i].n.oldHp === -want && mpLateExp[i].n.oldTax === hlLate[2 * i].n.oldTax,
      "house property " + inr(mpLateExp[i].n.oldHp) + ", old tax " + inr(mpLateExp[i].n.oldTax) + "; home loan calculator " + inr(-hlLate[2 * i].n.ded) + ", " + inr(hlLate[2 * i].n.oldTax));
  });
  // two homes you live in: the cap is for both together
  const two = await calc("multiple-properties-tax-calculator/", "multiple-properties-tax-calculator",
    [[120000, 79999], [120000, 80000], [120000, 80001], [150000, 150000]].map(([a, b]) => ({ name_1: "A", kind_1: "self", int_1: a, name_2: "B", kind_2: "self", int_2: b, salary: SA })));
  [[120000, 79999], [120000, 80000], [120000, 80001], [150000, 150000]].forEach(([a, b], i) => {
    const want = -Math.min(a + b, CAP);
    check("two homes you live in: one cap for both|multiple-properties-tax-calculator|interest " + inr(a) + " + " + inr(b), two[i].n.oldHp === want && two[i].n.oldSo === 2,
      "house property " + inr(two[i].n.oldHp) + " with " + two[i].n.oldSo + " self-occupied; want " + inr(want) + " with 2");
  });

  // ---- 5. the prepayment calculator: the deduction lost each year matches the home loan calculator
  const PP = { out: 3000000, rate: 8.5, left: 18, once: 500000, mode: "ten", fee: 0, salary: SA, oded: 0 };
  const pp = await calc("home-loan-prepayment-calculator/", "home-loan-prepayment-calculator", [Object.assign({ regime: "old" }, PP), Object.assign({ regime: "new" }, PP),
    Object.assign({ regime: "old" }, PP, { out: 1500000, once: 300000 })]);
  check("new regime: no tax deduction lost|home-loan-prepayment-calculator", pp[1].n.taxLost === 0, "tax lost " + inr(pp[1].n.taxLost));
  for (const r of [pp[0], pp[2]]) {
    const rows = (r.table || []).slice(0, 6).map((cells) => ({ y: String(cells[0]).replace(/\u00a0/g, " "), i0: Math.round(cells[1]), i1: Math.round(cells[2]), lost: Math.round(cells[3]) }));
    const hlY = await calc("home-loan-tax-calculator/", "home-loan-tax-calculator", rows.flatMap((x) => [{ use: "self", home: x.i0, prin: 0, salary: SA }, { use: "self", home: x.i1, prin: 0, salary: SA }]));
    check("year rows|home-loan-prepayment-calculator", rows.length === 6, rows.length + " rows");
    rows.forEach((x, k) => {
      const want = hlY[2 * k + 1].n.oldTax - hlY[2 * k].n.oldTax;
      check("tax deduction lost matches the home loan calculator|home-loan-prepayment-calculator|loan " + inr(r === pp[0] ? PP.out : 1500000) + ", " + x.y + ": interest " + inr(x.i0) + " → " + inr(x.i1),
        eq(x.lost, want, 1), "extra tax " + inr(x.lost) + "; home loan calculator: old-regime tax " + inr(hlY[2 * k].n.oldTax) + " → " + inr(hlY[2 * k + 1].n.oldTax) + " = " + inr(want));
    });
  }

  // ---- 6. rent vs buy: tax buying saves in year 1 (no HRA, no stamp duty) = the home loan calculator's saving
  const RB = [{ price: 2000000, down: 500000 }, { price: 5000000, down: 1000000 }, { price: 9000000, down: 1000000 }];
  const RBS = [SA, 900000];
  const rbIn = [];
  RB.forEach((h) => RBS.forEach((S) => rbIn.push(Object.assign({ stamp: 0, maint: 0, rate: 8.5, ten: 20, rent: 25000, salary: S, basic: 0, hra: 0, c80: 0, oded: 0 }, h))));
  const rb = await calc("rent-vs-buy-calculator/", "rent-vs-buy-calculator", rbIn);
  const yr1 = await (await open("rent-vs-buy-calculator/")).evaluate((list) => list.map((c) => {
    const s = TB.loan.schedule({ P: c.price - c.down, pct: c.rate, n: c.ten * 12 });
    let i = 0, p = 0; s.rows.slice(0, 12).forEach((r) => { i += r.interest; p += r.principal; });
    return { i: Math.round(i), p: Math.round(p) };
  }), rbIn);
  const hlRB = await calc("home-loan-tax-calculator/", "home-loan-tax-calculator", rbIn.map((c, k) => ({ use: "self", home: yr1[k].i, prin: yr1[k].p, salary: c.salary })));
  rbIn.forEach((c, k) => {
    const lbl = "loan " + inr(c.price - c.down) + ", salary " + inr(c.salary) + ": year-1 interest " + inr(yr1[k].i) + ", principal " + inr(yr1[k].p);
    check("tax buying saves in year 1|rent-vs-buy-calculator|" + lbl, eq(rb[k].n.tax1, hlRB[k].n.save, 1), "rent vs buy " + inr(rb[k].n.tax1) + ", home loan calculator " + inr(hlRB[k].n.save));
  });

  // ---- 7. blank and zero inputs: nothing broken on the page
  const BLANK = [
    ["home-loan-tax-calculator/", {}], ["home-loan-tax-calculator/", { home: 0, prin: 0, salary: 0 }],
    ["home-loan-tax-calculator/", { home: 0, prin: 100000, salary: 1500000 }], ["home-loan-tax-calculator/", { home: 1, salary: 1500000 }],
    ["home-loan-tax-calculator/", { use: "let", home: 0, rentin: 0, mtax: 0, salary: 0 }],
    ["home-loan-tax-calculator/", { use: "let", home: ROOM, rentin: RENT, mtax: MTAX, salary: 1500000 }],
    ["home-loan-tax-calculator/", { use: "let", home: 100000, rentin: RENT, mtax: MTAX, salary: 0 }],
    ["home-loan-tax-calculator/", { home: 150000, share: 0, salary: 1500000 }],
    ["home-loan-tax-calculator/", { home: 150000, pre: 0, pos: "2026", salary: 1500000 }],
    ["home-loan-tax-calculator/", { home: 0, pre: 300000, pos: "no", salary: 1500000 }],
    ["rental-income-tax-calculator/", {}], ["rental-income-tax-calculator/", { rent: 0, int: 0, mtax: 0, salary: 0 }],
    ["rental-income-tax-calculator/", { rent: RENT / 12, mtax: MTAX, int: ROOM, salary: 1500000 }],
    ["rental-income-tax-calculator/", { rent: RENT / 12, mtax: MTAX, int: ROOM + 300000 }],
    ["rental-income-tax-calculator/", { rent: RENT / 12, months: 0, int: 100000, salary: 1500000 }],
    ["rental-income-tax-calculator/", { rent: 0, int: 100000, salary: 1500000 }],
    ["multiple-properties-tax-calculator/", {}], ["multiple-properties-tax-calculator/", { exp_1: 0, int_1: 0, salary: 0 }],
    ["multiple-properties-tax-calculator/", { kind_1: "let", act_1: RENT, mtax_1: MTAX, int_1: ROOM, salary: 1500000 }],
    ["income-tax-calculator/", {}], ["income-tax-calculator/", { salary: 0, home: 0, lrent: 0, lint: 0 }],
    ["income-tax-calculator/", { salary: 1500000, lrent: RENT, mtax: MTAX, lint: ROOM }],
    ["income-tax-calculator/", { salary: 1500000, home: 0, lint: 300000 }],
    ["hi/income-tax-calculator/", { salary: 1500000, lrent: RENT, mtax: MTAX, lint: ROOM }],
    ["hi/income-tax-calculator/", { salary: 0, home: 0 }],
    ["couple-tax-planner/", {}], ["couple-tax-planner/", { a_sal: 0, hl_int: 0, hl_prin: 0, hl_sa: 0 }],
    ["couple-tax-planner/", { a_sal: 1500000, hl_int: 300000, hl_sa: 0 }],
    ["loss-carry-forward-register/", {}], ["loss-carry-forward-register/", { typ_1: "hp", amt_1: 0, regime: "old" }],
    ["huf-tax-calculator/", {}], ["huf-tax-calculator/", { rent: 0, hli: 0, oth: 0 }], ["huf-tax-calculator/", { rent: RENT, munic: MTAX, hli: ROOM }],
    ["home-loan-prepayment-calculator/", {}], ["home-loan-prepayment-calculator/", { out: 0, rate: 0, left: 0, once: 0, salary: 0, regime: "old" }],
    ["home-loan-prepayment-calculator/", { out: 3000000, rate: 8.5, left: 18, once: 500000, regime: "old", salary: 0 }],
    ["rent-vs-buy-calculator/", {}], ["rent-vs-buy-calculator/", { price: 0, down: 0, rent: 0, salary: 0 }],
    ["rent-vs-buy-calculator/", { price: 5000000, down: 5000000, rent: 25000, salary: 1500000 }],
    ["march-tax-saver/", { sal: 1500000, home: 0 }], ["payroll-investment-declaration/", { salary: 1500000, home: 0, regime: "old" }],
    ["it-employee-tax-planner/", { fixed: 1500000, home: 0 }],
    ["old-vs-new/", { gross: 0, home: 0 }], ["old-vs-new/", { gross: 1500000, home: 0 }], ["hi/old-vs-new/", { gross: "", home: "" }]
  ];
  for (const [rel, vals] of BLANK) {
    const p = await ctx.newPage();
    p.on("pageerror", (e) => errs.push(rel + " " + JSON.stringify(vals) + ": " + e.message));
    await p.goto(base + rel, { waitUntil: "load" });
    await p.waitForTimeout(100);
    const txt = await p.evaluate(async (vals) => {
      if (TB.T && TB.T.setRows && document.getElementById("tf")) TB.T.setRows(vals);
      for (const k of Object.keys(vals)) {
        const x = vals[k], id = k, seg = document.querySelector('[data-seg="' + id + '"]'), e = document.getElementById(id);
        if (seg) { const b = seg.querySelector('button[data-v="' + x + '"]'); if (b) b.click(); continue; }
        if (!e) continue;
        if (e.type === "checkbox") { e.checked = !!x; e.dispatchEvent(new Event("change", { bubbles: true })); continue; }
        e.value = x === "" ? "" : String(x);
        e.dispatchEvent(new Event(e.tagName === "SELECT" ? "change" : "input", { bubbles: true }));
      }
      await new Promise((ok) => setTimeout(ok, 250));
      const out = document.getElementById("tout") || document.querySelector("main");
      return out ? out.innerText : "";
    }, vals);
    await p.close();
    const bad = [/NaN/, /Infinity/, /undefined/, /[−-]₹\s?0(?![\d.,])/, /₹\s?-/].map((re) => { const m = re.exec(txt); return m ? txt.slice(Math.max(0, m.index - 60), m.index + 20).replace(/\s+/g, " ") : null; }).filter(Boolean);
    check("no NaN, Infinity, undefined or −₹0|" + rel.replace(/\/$/, "") + "|" + (Object.keys(vals).length ? JSON.stringify(vals) : "all blank"), !bad.length, "… " + bad.join(" | ") + " …");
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
      else console.log("FIXED? " + r.key.replace(/\|/g, " / ") + "\n     " + fx + "\n     It passes now: remove its FIXME entry in tests/homeloan_crosscheck.js.");
    } else if (!r.ok) { fails++; console.log("FAIL " + r.key.replace(/\|/g, " / ") + ": " + r.detail); }
    else if (process.argv.includes("-v")) console.log("ok   " + r.key.replace(/\|/g, " / "));
  }
  Object.keys(FIXME).filter((k) => !seen.has(k)).forEach((k) => console.log("FIXME entry matches no check (remove it): " + k));
  console.log(`home loan cross-check: ${Object.keys(pages).length} pages, cap ${inr(CAP)}, loss set-off ${inr(LOSS)}, late/repairs ${inr(CAP30)}; ${results.length} checks, ${fails} failed, ` +
    `${skipped} known disagreements skipped (FIXME above)`);
  process.exit(fails ? 1 : 0);
})();
