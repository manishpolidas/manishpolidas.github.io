// The same senior citizen gives the same answer on every page that knows about age, tax year 2026-27.
//   senior-citizen-tax-calculator   TB.calc: pension, bank interest, SCSS interest, both regimes, 80TTB, TDS, Form 121,
//                                   advance tax
//   income-tax-calculator           TB.calc with age: pension as salary, FD interest (80TTB at 60), family pension, 80D
//   refund-estimator                TB.calc with age, the year's tax worked out from income
//   advance-tax-calculator          TB.calc, "work it out from my income", and its senior exemption
//   interest-234-calculator         TB.calc: 234B and 234C, and the senior exemption from them
//   deposit-interest-tax-calculator TB.calc: one bank, under 60 / 60 or over, 80TTB, TDS
//   deposit-return-calculator       TB.calc: a one-year FD paying out its interest, senior or not, TDS
//   form-15g-15h-checker            TB.calc: Form 121 (old 15G/15H), the tax on the income and the bank's TDS limit
//   scss-calculator                 TB.calc (TB.ssav.scss): tax with the SCSS interest, 80TTB, TDS
//   health-insurance-80d-calculator TB.calc: 80D limits for you and your parents, tax saved
//   parents-tax-planner             TB.calc: a parent's own tax (60 and 80 groups), 80D and 80DDB for a senior parent
//   family-pension-tax-calculator   TB.calc with age, against the income tax calculator's family pension
// Every limit is read from the site's code: the old-regime basic exemption at each age from TB.tax.slabsFor, 80TTB,
// 80D, the old-regime rebate line and the standard deductions from TB.tax.L, the bank TDS limits from the SCSS page's
// data, the 80DDB limits from static/t/adv-core.js. The reference tax is TB.tax.compute with 80TTB on all deposit
// interest (bank, co-operative bank and post office, SCSS included) for a resident aged 60 or more, old regime.
// Ages: 59 and 60, 79 and 80 (the edges), 65 and 85. A birthday on 1 April: the law counts the age as reached the day
// before, so someone born on 1 April 1967 is 60 for all of 2026-27; pages asking "your age on 31 March" should say so.
// Known bugs are reported as SKIP with a FIXME and don't fail the run (pattern of tests/regime_crosscheck.js); once
// fixed, the test says so and the FIXME entry should be removed.
//   node taxbachat/_src/tests/senior_crosscheck.js [-v]     (build first)
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");

const SITE = path.join(__dirname, "..", "..");
const TODAY = new Date("2026-12-22T12:00:00+05:30");   // tax year 2026-27, whatever the real clock or TB_TODAY says
const AGES = [59, 60, 65, 79, 80, 85];
const PENSIONS = [0, 300000, 600000, 1000000];

// Known bugs: check key -> note. The check still runs; a pass prints "FIXED?" so the entry can go.
const FIXME = {};
const fx = (keys, note) => keys.forEach((k) => { FIXME[k] = note; });
fx(["same tax|senior-citizen-tax-calculator (SCSS)|old|age 60", "same tax|senior-citizen-tax-calculator (SCSS)|old|age 65",
  "same tax|senior-citizen-tax-calculator (SCSS)|old|age 79", "same tax|senior-citizen-tax-calculator (SCSS)|old|age 80",
  "same tax|senior-citizen-tax-calculator (SCSS)|old|age 85"],
  "FIXME: the senior citizen tax calculator gives no 80TTB on SCSS interest (\"SCSS interest: taxable, with no 80TTB\"), while the SCSS calculator takes it under 80TTB with the bank interest. " +
  "SCSS is a deposit with a post office or bank, which 80TTB covers, and the site's 80TTB guide says post office deposits count. It matters while bank interest is under the ₹50,000 cap. E.g. 65, ₹6 lakh pension, ₹40,000 bank interest, ₹8,200 SCSS interest, old regime: " +
  "SCSS calculator ₹20,800, senior calculator ₹22,506 (₹8,200 more taxed at 20% plus cess)");
fx(["same tax|deposit-interest-tax-calculator/|old|age 80", "same tax|deposit-interest-tax-calculator/|old|age 85",
  "same tax|deposit-return-calculator/|old|age 80", "same tax|deposit-return-calculator/|old|age 85",
  "same tax|form-15g-15h-checker/|old|age 80", "same tax|form-15g-15h-checker/|old|age 85"],
  "FIXME: the deposit interest calculator, the deposit return calculator and the Form 121 checker have only \"under 60\" and \"60 or over\", and work out the tax at age 65, " +
  "so an 80-year-old's old-regime tax uses the ₹3 lakh exemption, not ₹5 lakh. Only income over the ₹5 lakh rebate line is affected (below it the rebate makes both nil, so the Form 121 verdict is right). " +
  "E.g. 80, no pension, ₹5,51,000 FD interest (₹5,01,000 after 80TTB), old regime: income tax calculator and senior calculator ₹208, these pages ₹10,608 (the deposit return calculator's tax on the interest is off by the same ₹10,400 only when the interest takes income over the line; " +
  "with ₹6 lakh pension and ₹60,000 interest the deposit interest calculator and the Form 121 checker say ₹22,880 against ₹12,480)");
const APRIL1 = "FIXME (wording): the page asks for \"your age on 31 March\" but does not say that someone born on 1 April is counted as a year older (the law treats the age as reached the day before the birthday). " +
  "Born 1 April 1967: 60 for 2026-27. Typing 59 instead of 60 on the income tax calculator, ₹6 lakh pension and ₹60,000 FD interest, old regime: ₹35,880 instead of ₹22,880, and no 80TTB, ₹50,000 80D or advance-tax exemption";
const AGE_PAGES = ["senior-citizen-tax-calculator/", "income-tax-calculator/", "refund-estimator/", "advance-tax-calculator/", "interest-234-calculator/",
  "deposit-interest-tax-calculator/", "form-15g-15h-checker/", "scss-calculator/", "health-insurance-80d-calculator/", "parents-tax-planner/", "family-pension-tax-calculator/"];
AGE_PAGES.forEach((p) => { FIXME["birthday on 1 April explained|" + p] = APRIL1; });
fx(["advance-tax exemption|income-tax-calculator/|age 60|res", "advance-tax exemption|income-tax-calculator/|age 79|res", "advance-tax exemption|income-tax-calculator/|age 80|res"],
  "FIXME: the income tax calculator notes \"With ₹10,000 or more still to pay after TDS, advance tax may be due\" for a resident aged 60 or more with no business income. " +
  "The advance tax calculator, the interest calculator (no 234B/234C) and the senior citizen calculator all say advance tax does not apply. E.g. resident 60, ₹15 lakh pension, new regime: " +
  "₹97,500 to pay, the income tax calculator points to advance tax, the advance tax calculator says \"No advance tax for you\"");

// In each page: __R(slug, inputs) reads the form, types the inputs in (as tests/run.js does) and runs the page's sum;
// __REF the reference tax.
const HELP = `
  window.__R = function (slug, inp) {
    var F = document.getElementById("tf");
    if (F && TB.T.setRows) TB.T.setRows(inp);
    var v = F ? TB.T.read(F) : { _given: {} };
    Object.keys(inp).forEach(function (k) { v[k] = inp[k]; v._given[k] = inp[k] !== "" && inp[k] != null; });
    return TB.calc[slug](v);
  };
  // s = {P: pension (salary), B: deposit interest eligible for 80TTB, X: other slab income, age, rg, res, ded}
  window.__TTB = function (s) { var L = TB.tax.L; return s.rg === "old" && s.res !== false && s.age >= 60 ? Math.min(L.ttb, s.B || 0) : 0; };
  window.__REF = function (s) {
    return TB.tax.compute({ regime: s.rg, year: "2026-27", age: s.age, resident: s.res !== false, salary: s.P || 0,
      other: (s.B || 0) + (s.X || 0), dedOld: __TTB(s) + (s.ded || 0), dedNew: 0 });
  };
  window.__STD = function (P, rg) { var L = TB.tax.L; return Math.min(P, rg === "old" ? L.stdOld : L.stdNew); };
  window.__WORK = function (r, re) { var w = (r.work || []).find(function (x) { return re.test(x[0]); }); return w ? w[w.length - 1] : null; };
`;

// ---- per-page sums. Each takes the scenario list and returns [{i, tax, ...}] (tax null where the page can't take it).
const PAGES = {
  "senior-citizen-tax-calculator/": (sc) => sc.map((s, i) => {
    const r = __R("senior-citizen-tax-calculator", { age: s.age, pen: s.P, bint: s.B, scss: 0, ann: 0, rent: 0, ded: 0, res: s.res === false ? "nr" : "res", biz: false, same: false });
    if (r.empty) return { i, tax: null, empty: true };
    return { i, tax: s.rg === "old" ? r.n.od : r.n.nw, ttb: r.n.ttb, exOld: r.n.exOld, nil: r.n.tax === 0, f121: /Form 121\.<\/b> Your tax for the year is nil/.test(r.hint || "") };
  }),
  "income-tax-calculator/": (sc) => sc.map((s, i) => {
    const r = __R("income-tax-calculator", { year: "2026-27", age: s.age, salary: s.P, fd: s.B, res: s.res === false ? "nr" : "res" });
    return { i, tax: r.empty ? 0 : s.rg === "old" ? r.n.oldTax : r.n.newTax };
  }),
  "refund-estimator/": (sc) => sc.map((s, i) => {
    if (s.res === false) return { i, tax: null };
    const r = __R("refund-estimator", { yr: "2026-27", regime: s.rg, age: s.age, sal: s.P, oth: s.B, ded: __TTB(s), tds: 0, tds2: 0, tcs: 0, adv: 0, sat: 0 });
    return { i, tax: r.empty ? null : r.n.tax };
  }),
  "advance-tax-calculator/": (sc) => sc.map((s, i) => {
    const r = __R("advance-tax-calculator", { how: "inc", regime: s.rg, age: s.age, res: s.res === false ? "nr" : "res", salary: s.P, other: s.B, ded: __TTB(s), bt: "no", tds: 0 });
    return { i, tax: r.empty ? 0 : r.n.net };
  }),
  "deposit-interest-tax-calculator/": (sc) => sc.map((s, i) => {
    if (s.res === false || !s.B) return { i, tax: null };
    const r = __R("deposit-interest-tax-calculator", { age: s.age >= 60 ? "s60" : "u60", res: "res", regime: s.rg, pan: "y", inc: s.P - __STD(s.P, s.rg), ded: 0, nm_1: "Bank A", ty_1: "fd", am_1: s.B });
    return { i, tax: r.empty ? null : r.n.taxWith, ded: r.n.deduction };
  }),
  "deposit-return-calculator/": (sc) => sc.map((s, i) => {
    if (s.res === false || !s.B) return { i, tax: null };
    const r = __R("deposit-return-calculator", { sch: "fdp", amt: s.B * 10, rate: 10, yrs: 1, mon: 0, sen: s.age >= 60 ? "y" : "n", pan: "y", regime: s.rg, inc: s.P - __STD(s.P, s.rg) });
    // its figure is the tax the interest adds: add back the tax without it
    return { i, tax: r.empty ? null : r.n.tax + __REF(Object.assign({}, s, { B: 0 })).total };
  }),
  "form-15g-15h-checker/": (sc) => sc.map((s, i) => {
    if (s.res === false) return { i, tax: null };
    const ti = Math.round(__REF(s).ti);
    if (!ti) return { i, tax: null };
    const r = __R("form-15g-15h-checker", { age: s.age >= 60 ? "s60" : "u60", res: "res", who: "ind", regime: s.rg, inc: ti, cg: 0, kind: "bank", pamt: s.B });
    return { i, tax: r.empty ? null : r.n.tax, ok: r.n && r.n.ok };
  }),
  "scss-calculator/": (sc) => sc.map((s, i) => {
    if (s.res === false) return { i, tax: null };
    // ₹1 lakh at 8.2%: ₹8,200 a year of SCSS interest on top of the bank interest
    const r = __R("scss-calculator", { amt: 100000, rate: 8.2, ext: "5", age: s.age, salary: s.P, oint: s.B, oinc: 0, c80: 0, same: 0, regime: s.rg });
    return { i, tax: r.empty ? null : r.n.withI, yr: r.n && r.n.year };
  }),
  "senior-citizen-tax-calculator (SCSS)": (sc) => sc.map((s, i) => {
    if (s.res === false) return { i, tax: null };
    const r = __R("senior-citizen-tax-calculator", { age: s.age, pen: s.P, bint: s.B, scss: 8200, ann: 0, rent: 0, ded: 0, res: "res", biz: false, same: false });
    return { i, tax: r.empty ? null : s.rg === "old" ? r.n.od : r.n.nw };
  }),
  "parents-tax-planner/": (sc) => sc.map((s, i) => {
    if (s.res === false) return { i, tax: null };
    const grp = s.age >= 80 ? 80 : s.age >= 60 ? 60 : 0;
    // the parent's tax shows once money is invested in their name: ₹100 at 1% (₹1 of interest)
    const r = __R("parents-tax-planner", { salary: 1000000, other: 0, ded: 0, age: 40, page: String(grp), ppen: s.P, pint: s.B, pprem: 0, pbills: 0, ddb: 0, dis: "", gift: 100, rate: 1 });
    return { i, low: r.empty ? null : __WORK(r, /parent’s tax before/) };
  })
};
// pages that take SCSS interest compare with the reference that has it (₹8,200) as 80TTB deposit interest
const SCSS_PAGES = ["scss-calculator/", "senior-citizen-tax-calculator (SCSS)"];

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ serviceWorkers: "block" });
  await ctx.clock.setFixedTime(TODAY);
  await ctx.route((u) => !u.href.startsWith(base.replace(/taxbachat\/$/, "")), (r) => r.abort());   // no network
  await ctx.addInitScript(HELP);
  const errs = [];
  const open = async (rel) => {
    const p = await ctx.newPage();
    p.on("pageerror", (e) => errs.push(rel + ": " + e.message));
    const r = await p.goto(base + rel, { waitUntil: "load" });
    if (!r || r.status() !== 200) throw new Error(rel + " didn't load");
    await p.waitForTimeout(150);
    return p;
  };
  const results = [];   // {key, ok, detail}
  const check = (key, ok, detail) => results.push({ key, ok: !!ok, detail });
  const inr = (n) => (n == null ? "—" : (n < 0 ? "−₹" : "₹") + Math.abs(Math.round(n)).toLocaleString("en-IN"));

  // ---- the site's figures
  const p0 = await open("senior-citizen-tax-calculator/");
  const F = await p0.evaluate(() => {
    const ex = {}; [0, 59, 60, 65, 79, 80, 85].forEach((a) => { ex[a] = { res: TB.tax.slabsFor("old", a, true)[0].to, nr: TB.tax.slabsFor("old", a, false)[0].to }; });
    return { L: TB.tax.L, ex };
  });
  const L = F.L, EX = F.ex;
  // deposit interest: under and over the 80TTB cap, interest-only incomes just over the basic exemption at 60 and at 80
  // (old regime, after 80TTB), and just over the old-regime rebate line, where 60-79 and 80+ part
  const BS = [...new Set([L.ttb - 10000, L.ttb, L.ttb + 10000, EX[60].res + L.ttb + 1000, EX[80].res + L.ttb + 1000, L.rebateOld + L.ttb + 10000, 200000])].sort((a, b) => a - b);
  const SC = [];
  for (const age of AGES) for (const rg of ["old", "new"]) for (const P of PENSIONS) for (const B of BS) SC.push({ age, rg, P, B, res: true });
  for (const age of [65, 85]) for (const rg of ["old", "new"]) for (const P of [0, 600000]) for (const B of [L.ttb, 200000]) SC.push({ age, rg, P, B, res: false });

  // ---- 1. old-regime basic exemption read from the code: 2.5 lakh under 60, higher at 60 and at 80 (residents only)
  check("basic exemption steps|60", EX[59].res < EX[60].res && EX[60].res === EX[79].res, "slabsFor old: 59 " + inr(EX[59].res) + ", 60 " + inr(EX[60].res) + ", 79 " + inr(EX[79].res));
  check("basic exemption steps|80", EX[79].res < EX[80].res && EX[80].res === EX[85].res, "slabsFor old: 79 " + inr(EX[79].res) + ", 80 " + inr(EX[80].res) + ", 85 " + inr(EX[85].res));
  check("basic exemption steps|non-resident", EX[65].nr === EX[0].res && EX[85].nr === EX[0].res, "non-resident 65 " + inr(EX[65].nr) + ", 85 " + inr(EX[85].nr) + ", under 60 " + inr(EX[0].res));
  {
    const sen = await p0.evaluate(`(${PAGES["senior-citizen-tax-calculator/"]})(${JSON.stringify(SC)})`);
    for (const age of AGES.filter((a) => a >= 60)) for (const res of [true, false]) {
      const rows = SC.map((s, i) => [s, sen[i]]).filter(([s, r]) => s.age === age && s.res === res && r.exOld != null);
      if (!rows.length) continue;
      const want = res ? EX[age].res : EX[age].nr, bad = rows.filter(([, r]) => r.exOld !== want);
      check("exemption shown|senior-citizen-tax-calculator/|age " + age + (res ? "" : " non-resident"), !bad.length, bad.length ? "says " + inr(bad[0][1].exOld) + ", TB.tax.slabsFor says " + inr(want) : "");
    }
    const r59 = SC.map((s, i) => [s, sen[i]]).filter(([s]) => s.age === 59);
    check("refuses under 60|senior-citizen-tax-calculator/", r59.every(([, r]) => r.empty), "age 59 gave a result");
  }

  // ---- 2. the same tax on every page, each scenario; reference TB.tax.compute with 80TTB on deposit interest
  const got = {};
  for (const [rel, fn] of Object.entries(PAGES)) {
    const url = rel.replace(/ \(.*\)$/, "/").replace(/\/\/$/, "/");
    const p = rel === "senior-citizen-tax-calculator/" ? p0 : await open(url);
    got[rel] = await p.evaluate(`(${fn})(${JSON.stringify(SC)})`);
    if (p !== p0) await p.close();
  }
  const refs = await p0.evaluate((sc) => sc.map((s) => {
    const a = __REF(s).total, b = __REF(Object.assign({}, s, { B: s.B + 8200 })).total;
    const o = __REF(Object.assign({}, s, { rg: "old" })).total, n = __REF(Object.assign({}, s, { rg: "new" })).total;
    return { tax: a, scss: b, low: Math.min(o, n), ti: __REF(s).ti, ttb: __TTB(s) };
  }), SC);
  const desc = (s) => (s.res ? "" : "non-resident ") + s.age + ", pension " + inr(s.P) + ", interest " + inr(s.B) + ", " + s.rg;
  const table = [];
  for (const rel of Object.keys(PAGES)) {
    const groups = {};
    SC.forEach((s, i) => {
      const r = got[rel][i];
      let have, want;
      if (rel === "parents-tax-planner/") {
        if (s.rg !== "old" || r.low == null) return;        // one figure a parent: their cheaper regime
        have = r.low; want = refs[i].low;
      } else {
        if (r.tax == null) return;
        have = r.tax; want = SCSS_PAGES.includes(rel) ? refs[i].scss : refs[i].tax;
      }
      const k = "same tax|" + rel + "|" + (rel === "parents-tax-planner/" ? "cheaper" : s.rg) + "|age " + s.age + (s.res ? "" : " non-resident");
      (groups[k] = groups[k] || []).push({ s, have, want });
    });
    for (const [k, rows] of Object.entries(groups)) {
      const bad = rows.filter((x) => x.have !== x.want);
      check(k, !bad.length, bad.length + " of " + rows.length + " differ from TB.tax.compute; first: " + bad.slice(0, 2).map((x) => desc(x.s) + ": " + inr(x.have) + " vs " + inr(x.want)).join("; "));
    }
  }
  SC.forEach((s, i) => { if (s.res && s.P === 600000 && s.rg === "old") table.push(desc(s) + "  ref " + inr(refs[i].tax) + "  " +
    Object.keys(PAGES).map((rel) => rel.replace(/\/$/, "") + "=" + inr(got[rel][i].tax != null ? got[rel][i].tax : got[rel][i].low)).join("  ")); });

  // ---- 3. 80TTB: the cap applied the same way (old regime, resident 60+ only)
  SC.forEach((s, i) => {
    const sen = got["senior-citizen-tax-calculator/"][i], dep = got["deposit-interest-tax-calculator/"][i];
    // the senior calculator shows 80TTB for either regime; it counts only in the old
    if (!sen.empty && s.rg === "old") check("80TTB cap|senior-citizen-tax-calculator/|" + (s.res ? "resident" : "non-resident"), sen.ttb === refs[i].ttb, desc(s) + ": 80TTB " + inr(sen.ttb) + ", wanted " + inr(refs[i].ttb));
    if (dep.ded != null && s.rg === "old" && s.age >= 60) check("80TTB cap|deposit-interest-tax-calculator/", dep.ded === refs[i].ttb, desc(s) + ": deduction " + inr(dep.ded) + ", wanted " + inr(refs[i].ttb));
  });

  // ---- 4. bank TDS limit for seniors (and under 60), from the SCSS page's data; each page deducts above it, not at it
  {
    const p = await open("scss-calculator/");
    const T = await p.evaluate(() => TB.T.data().tds);
    const scss = await p.evaluate((T) => [59, 60, 80].map((age) => {
      const lim = age >= 60 ? T.senior : T.other;
      return [0, 1].map((d) => ({ age, at: lim + d, tds: __R("scss-calculator", { amt: 100000, rate: 8.2, age, salary: 0, oint: 0, same: lim + d - 8200, regime: "new" }).n.tds }));
    }).flat(), T);
    await p.close();
    const lims = { s: T.senior, u: T.other };
    const rows = [];
    scss.forEach((x) => rows.push(["scss-calculator/", x.age, x.at, x.tds > 0]));
    const pg = async (rel, fn) => { const q = await open(rel); const r = await q.evaluate(fn, lims); await q.close(); return r; };
    (await pg("deposit-interest-tax-calculator/", (lm) => [59, 60, 80].map((age) => [0, 1].map((d) => {
      const at = (age >= 60 ? lm.s : lm.u) + d;
      return ["deposit-interest-tax-calculator/", age, at, __R("deposit-interest-tax-calculator", { age: age >= 60 ? "s60" : "u60", res: "res", regime: "new", pan: "y", inc: 0, nm_1: "A", ty_1: "fd", am_1: at }).n.tds > 0];
    })).flat())).forEach((x) => rows.push(x));
    (await pg("deposit-return-calculator/", (lm) => [59, 60, 80].map((age) => [0, 1].map((d) => {
      const at = (age >= 60 ? lm.s : lm.u) + d;
      return ["deposit-return-calculator/", age, at, __R("deposit-return-calculator", { sch: "fdp", amt: at * 10, rate: 10, yrs: 1, mon: 0, sen: age >= 60 ? "y" : "n", pan: "y", regime: "new", inc: 0 }).n.tds1 > 0];
    })).flat())).forEach((x) => rows.push(x));
    (await pg("senior-citizen-tax-calculator/", (lm) => [60, 80].map((age) => [0, 1].map((d) => {
      const at = lm.s + d, r = __R("senior-citizen-tax-calculator", { age, pen: 0, bint: at, scss: 0, ann: 0, rent: 0, ded: 0, res: "res" });
      return ["senior-citizen-tax-calculator/", age, at, /deducts TDS/.test(r.hint || "")];
    })).flat())).forEach((x) => rows.push(x));
    for (const [rel, age, at, cut] of rows) {
      const lim = age >= 60 ? T.senior : T.other;
      check("bank TDS limit|" + rel + "|" + (age >= 60 ? "60+" : "under 60"), cut === at > lim, rel + " age " + age + ", " + inr(at) + " of interest at one bank: " + (cut ? "TDS" : "no TDS") + "; the limit is " + inr(lim));
    }
    const g = await pg("form-15g-15h-checker/", () => ["u60", "s60"].map((a) => __R("form-15g-15h-checker", { age: a, res: "res", who: "ind", regime: "new", inc: 100000, kind: "bank", pamt: 1 }).n.limit));
    check("bank TDS limit|form-15g-15h-checker/|under 60", g[0] === T.other, "Form 121 checker's bank limit under 60 " + inr(g[0]) + ", SCSS page data " + inr(T.other));
    check("bank TDS limit|form-15g-15h-checker/|60+", g[1] === T.senior, "Form 121 checker's bank limit at 60+ " + inr(g[1]) + ", SCSS page data " + inr(T.senior));
  }

  // ---- 5. Form 121 (15H): allowed exactly when the tax worked out is nil; the senior calculator offers it then too
  SC.forEach((s, i) => {
    const g = got["form-15g-15h-checker/"][i], sen = got["senior-citizen-tax-calculator/"][i];
    if (g.ok != null) check("Form 121 iff nil tax|form-15g-15h-checker/|" + s.rg, !!g.ok === (refs[i].tax === 0), desc(s) + ": checker says " + (g.ok ? "yes" : "no") + ", tax " + inr(refs[i].tax));
    if (!sen.empty && s.res && s.rg === "old") {
      const nilLow = Math.min(refs[i].tax, refs[SC.findIndex((t) => t.age === s.age && t.P === s.P && t.B === s.B && t.res && t.rg === "new")].tax) === 0;
      check("Form 121 iff nil tax|senior-citizen-tax-calculator/", sen.f121 === nilLow, desc(s) + ": " + (sen.f121 ? "offers" : "doesn't offer") + " Form 121, cheaper-regime tax " + (nilLow ? "nil" : "not nil"));
    }
  });

  // ---- 6. advance tax: residents 60+ with no business income are out of it, on every page that decides it
  {
    const cases = []; for (const age of [59, 60, 79, 80]) for (const res of [true, false]) for (const biz of [false, true]) cases.push({ age, res, biz });
    const exempt = (c) => c.res && c.age >= 60 && !c.biz;
    const run = async (rel, fn) => { const q = await open(rel); const r = await q.evaluate(`(${fn})(${JSON.stringify(cases)})`); await q.close(); return r; };
    const adv = await run("advance-tax-calculator/", (cs) => cs.map((c) => /for you/.test(__R("advance-tax-calculator", { how: "inc", regime: "new", age: c.age, res: c.res ? "res" : "nr", salary: 1500000, other: 0, bt: c.biz ? "yes" : "no", tds: 0 }).verdict)));
    const i234 = await run("interest-234-calculator/", (cs) => cs.map((c) => { const n = __R("interest-234-calculator", { year: "2026-27", tax: 200000, tds: 0, age: c.age, res: c.res ? "res" : "nr", bt: c.biz ? "yes" : "no" }).n; return !n.b && !n.c; }));
    const sen = await run("senior-citizen-tax-calculator/", (cs) => cs.map((c) => { const r = __R("senior-citizen-tax-calculator", { age: c.age, pen: 1500000, bint: 0, res: c.res ? "res" : "nr", biz: c.biz }); return r.empty ? null : r.n.adv === 0; }));
    const itx = await run("income-tax-calculator/", (cs) => cs.map((c) => { const r = __R("income-tax-calculator", { year: "2026-27", age: c.age, res: c.res ? "res" : "nr", salary: c.biz ? 0 : 1500000, biz: c.biz ? 1500000 : 0 }); return !(r.notes || []).some((x) => /advance tax may be due/.test(x)); }));
    cases.forEach((c, i) => {
      const d = (c.res ? "resident" : "non-resident") + " " + c.age + (c.biz ? " with business income" : "") + ": ";
      const k = "|age " + c.age + "|" + (c.res ? "res" : "nr") + (c.biz ? "|business" : "");
      check("advance-tax exemption|advance-tax-calculator/" + k, adv[i] === exempt(c), d + (adv[i] ? "exempt" : "not exempt"));
      check("advance-tax exemption|interest-234-calculator/" + k, i234[i] === exempt(c), d + (i234[i] ? "no 234B/234C" : "234B/234C charged"));
      if (sen[i] != null) check("advance-tax exemption|senior-citizen-tax-calculator/" + k, sen[i] === exempt(c), d + (sen[i] ? "exempt" : "not exempt"));
      check("advance-tax exemption|income-tax-calculator/" + k, itx[i] === exempt(c), d + (itx[i] ? "no advance-tax note" : "\"advance tax may be due\""));
    });
  }

  // ---- 7. 80D: senior limits for you and for your parents; 80DDB for a senior parent
  {
    const incs = [400000, 700000, 1500000];
    const cs = []; for (const age of [59, 60, 79, 80]) for (const inc of incs) cs.push({ age, inc });
    const q = await open("health-insurance-80d-calculator/");
    const h = await q.evaluate((cs) => cs.map((c) => {
      const n = __R("health-insurance-80d-calculator", { selfsr: c.age >= 60, pself: 1e6, yself: "1", cself: 0, bself: 0, parsr: c.age >= 60, ppar: 1e6, ypar: "1", cpar: 0, bpar: 0, inc: c.inc, age: c.age }).n;
      return { dS: n.dS, dP: n.dP, tax1: n.tax1 };
    }), cs);
    await q.close();
    const q2 = await open("income-tax-calculator/");
    const it = await q2.evaluate((cs) => cs.map((c) => __R("income-tax-calculator", { year: "2026-27", age: c.age, oth: c.inc, d80: 1e6, d80p: 1e6, parsen: c.age >= 60 }).n.oldTax), cs);
    const ref = await q2.evaluate((cs) => cs.map((c) => { const L = TB.tax.L, cap = c.age >= 60 ? L.d80Senior : L.d80;
      return { cap, two: TB.tax.compute({ regime: "old", age: c.age, other: c.inc, std: 0, dedOld: 2 * cap }).total }; }), cs);
    await q2.close();
    const q3 = await open("parents-tax-planner/");
    const pt = await q3.evaluate(() => [0, 60, 80].map((g) => __R("parents-tax-planner", { salary: 1000000, age: 40, page: String(g), pprem: 1e6, ddb: 1e6, gift: 0 }).n));
    await q3.close();
    cs.forEach((c, i) => {
      const d = "age " + c.age + ", income " + inr(c.inc) + ": ";
      check("80D cap|health-insurance-80d-calculator/|self|age " + c.age, h[i].dS === ref[i].cap, d + "80D for you " + inr(h[i].dS) + ", TB.tax.L says " + inr(ref[i].cap));
      check("80D cap|health-insurance-80d-calculator/|parents|age " + c.age, h[i].dP === ref[i].cap, d + "80D for parents " + inr(h[i].dP) + ", TB.tax.L says " + inr(ref[i].cap));
      // both limits used; the health page's tax after them, the income tax calculator's and the reference agree
      check("80D tax|health-insurance-80d-calculator/|age " + c.age, h[i].tax1 === ref[i].two, d + "health page " + inr(h[i].tax1) + ", reference " + inr(ref[i].two));
      check("80D tax|income-tax-calculator/|age " + c.age, it[i] === ref[i].two, d + "income tax calculator " + inr(it[i]) + ", reference " + inr(ref[i].two));
    });
    const adv = fs.readFileSync(path.join(__dirname, "..", "static", "t", "adv-core.js"), "utf8");
    const ddb = +(adv.match(/\bddb: (\d+)/) || [])[1], ddbSr = +(adv.match(/\bddbSr: (\d+)/) || [])[1];
    [0, 60, 80].forEach((g, i) => {
      const cap = g ? L.d80Senior : L.d80, dc = g ? ddbSr : ddb;
      check("80D cap|parents-tax-planner/|parent " + (g || "under 60"), pt[i].d80d === cap, "parent group " + (g || "under 60") + ": 80D " + inr(pt[i].d80d) + ", TB.tax.L says " + inr(cap));
      check("80DDB cap|parents-tax-planner/|parent " + (g || "under 60"), pt[i].d80ddb === dc, "parent group " + (g || "under 60") + ": 80DDB " + inr(pt[i].d80ddb) + ", adv-core.js says " + inr(dc));
    });
  }

  // ---- 8. family pension with age: the family pension calculator and the income tax calculator agree
  {
    const cs = []; for (const age of AGES) for (const fp of [180000, 600000, 900000]) for (const oth of [0, 200000]) cs.push({ age, fp, oth });
    const q = await open("family-pension-tax-calculator/");
    const a = await q.evaluate((cs) => cs.map((c) => __R("family-pension-tax-calculator", { kind: "fam", fp: c.fp, oth: c.oth, ded: 0, age: c.age, comm: 0 }).n), cs);
    await q.close();
    const q2 = await open("income-tax-calculator/");
    const b = await q2.evaluate((cs) => cs.map((c) => __R("income-tax-calculator", { year: "2026-27", age: c.age, fpen: c.fp, oth: c.oth }).n), cs);
    await q2.close();
    cs.forEach((c, i) => {
      const d = "age " + c.age + ", family pension " + inr(c.fp) + ", other " + inr(c.oth) + ": ";
      check("family pension|old|age " + c.age, a[i].taxOld === b[i].oldTax, d + "family pension page " + inr(a[i].taxOld) + ", income tax calculator " + inr(b[i].oldTax));
      check("family pension|new|age " + c.age, a[i].taxNew === b[i].newTax, d + "family pension page " + inr(a[i].taxNew) + ", income tax calculator " + inr(b[i].newTax));
    });
  }

  // ---- 9. birthday on 1 April: pages asking for the age on 31 March say that it counts as the day before
  for (const rel of AGE_PAGES) {
    const html = fs.readFileSync(path.join(SITE, rel, "index.html"), "utf8").replace(/<[^>]+>/g, " ");
    check("birthday on 1 April explained|" + rel, /born on 1 April|birthday (is |falls )?on 1 April|1 April birthday/i.test(html), rel + " has no word on a 1 April birthday");
  }

  await browser.close(); srv.close();
  errs.forEach((e) => console.log("FAIL script error: " + e));
  let fails = errs.length, skipped = 0;
  const seen = new Set(), byKey = {};
  for (const r of results) { const b = (byKey[r.key] = byKey[r.key] || { ok: true, detail: "" }); if (!r.ok && b.ok) { b.ok = false; b.detail = r.detail; } }
  for (const [key, r] of Object.entries(byKey)) {
    const note = FIXME[key];
    if (note) {
      seen.add(key);
      if (!r.ok) { skipped++; if (process.argv.includes("-v")) console.log("SKIP " + key.replace(/\|/g, " / ") + "\n     now: " + r.detail); }
      else console.log("FIXED? " + key.replace(/\|/g, " / ") + "\n     " + note + "\n     It passes now: remove its FIXME entry in tests/senior_crosscheck.js.");
    } else if (!r.ok) { fails++; console.log("FAIL " + key.replace(/\|/g, " / ") + ": " + r.detail); }
  }
  // each FIXME note once, with how many checks it covers
  const notes = {};
  Object.entries(FIXME).forEach(([k, n]) => { if (seen.has(k) && !byKey[k].ok) (notes[n] = notes[n] || []).push(k); });
  Object.entries(notes).forEach(([n, ks]) => console.log("SKIP " + ks.length + " check" + (ks.length > 1 ? "s" : "") + " (" + ks.map((k) => k.replace(/\|/g, " / ")).slice(0, 3).join("; ") + (ks.length > 3 ? "; …" : "") + ")\n     " + n));
  Object.keys(FIXME).filter((k) => !seen.has(k)).forEach((k) => console.log("FIXME entry matches no check (remove it): " + k));
  if (process.argv.includes("-v")) console.log("\nOld regime, ₹6 lakh pension:\n  " + table.join("\n  "));
  console.log(`senior cross-check: ${Object.keys(PAGES).length + 5} page sums, ${SC.length} scenarios, ages ${AGES.join("/")}; ` +
    `${Object.keys(byKey).length} checks (${results.length} cases), ${fails} failed, ${skipped} known-bug checks skipped (FIXME above)`);
  process.exit(fails ? 1 : 0);
})();
