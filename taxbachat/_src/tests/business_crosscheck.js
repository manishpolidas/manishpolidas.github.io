// The same business facts give the same answer on every page that models them, tax year 2026-27.
//   presumptive-tax-calculator      biz-presumptive.js: section 58 profit (old 44AD 6%/8%, 44ADA 50%), limits, tax, audit
//   freelancer-tax-calculator       biz-freelancer.js: the 50% scheme, tax on it, audit flag, advance tax
//   business-expense-calculator     bd-expense.js: taxable profit from books, its presumptive comparison, MSME bills
//   business-cash-flow-planner      biz-cashflow.js: presumptive or book profit, tax, advance tax after TDS
//   tax-audit-checker               biz-audit.js on TB.auditRule (audit-rule.js): scheme limits, deemed profit, audit
//   msme-payment-tracker            biz-msme.js: section 37(2)(g) (old 43B(h)) disallowance and the extra tax on it
//   business-capex-tax-calculator   biz-capex.js: tax saved by depreciation (individual and firm)
//   partner-remuneration-calculator partner-pay.js: the firm's tax
//   income-tax-calculator           the "Profit from business or profession" field
//   advance-tax-calculator          "from my income" with business profit; presumptive = one instalment by 15 March
//   which-itr-form                  TB.fguide.itr: ITR-4 for presumptive income, ITR-3 otherwise
// Checks:
//   1. presumptive profit and whether the scheme is open agree for business and profession turnovers around the
//      ₹2 crore / ₹3 crore and ₹50 lakh / ₹75 lakh limits and the 5% cash line;
//   2. tax on the same business profit agrees, new and old regime, at five profits worked out from static/tax.js
//      (below the rebate line, on it, just over it, above the marginal-relief zone, ₹30 lakh), and matches
//      TB.tax.compute; capex's tax saved and the MSME tracker's extra tax are differences of that same tax;
//   3. the audit verdict agrees between the audit checker (TB.auditRule) and the presumptive and freelancer pages;
//   4. advance tax: one instalment by 15 March on presumptive income, four (15/45/75/100%) otherwise, same amounts;
//   5. MSME bills: the tracker's disallowance and extra tax agree with the business expense calculator's MSME tick;
//   6. a firm's tax agrees between partner-pay, capex (firm) and the MSME tracker (firm);
//   7. the ITR form: presumptive income open → ITR-4 on the chooser, else ITR-3.
// Known disagreements are reported as SKIP with a FIXME and don't fail the run (pattern of tests/regime_crosscheck.js).
//   node taxbachat/_src/tests/business_crosscheck.js [-v]      (build first)
const path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");

const TODAY = new Date("2026-12-18T12:00:00+05:30");   // tax year 2026-27, whatever the real clock or TB_TODAY says

// Known bugs: check key -> note. The check still runs; a pass prints "FIXED?" so the entry can go.
const FIXME = {
};

// Run TB.calc[slug] on a list of inputs, the way tests/run.js does: the form's values overlaid with the input.
function runCalc(slug, cases) {
  return cases.map((c) => {
    const form = document.getElementById("tf");
    if (form && TB.T.setRows) TB.T.setRows(c);
    const v = form ? TB.T.read(form) : { _given: {} };
    Object.keys(c).forEach((k) => { v[k] = c[k]; v._given[k] = c[k] !== "" && c[k] != null; });
    const r = TB.calc[slug](v);
    return JSON.parse(JSON.stringify(r === undefined ? null : r, (k, x) => (x === Infinity ? "Infinity" : /^(html|csv|work)$/.test(k) ? undefined : x)));
  });
}

const inr = (n) => (n == null ? String(n) : (n < 0 ? "−₹" : "₹") + Math.abs(Math.round(n)).toLocaleString("en-IN"));

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ serviceWorkers: "block" });
  await ctx.clock.setFixedTime(TODAY);
  await ctx.route((u) => !u.href.startsWith(base.replace(/taxbachat\/$/, "")), (r) => r.abort());   // no network
  const errs = [], pages = {};
  const page = async (rel) => {
    if (pages[rel]) return pages[rel];
    const p = await ctx.newPage();
    p.on("pageerror", (e) => errs.push(rel + ": " + e.message));
    const r = await p.goto(base + rel + "/", { waitUntil: "load" });
    if (!r || r.status() !== 200) throw new Error(rel + " didn't load");
    await p.waitForTimeout(150);
    return (pages[rel] = p);
  };
  const calc = async (slug, cases) => (await page(slug)).evaluate(`(${runCalc})(${JSON.stringify(slug)}, ${JSON.stringify(cases)})`);
  const results = [];
  const check = (key, ok, detail) => results.push({ key, ok: !!ok, detail });
  const table = [];

  // The site's figures, and the reference tax: TB.tax.compute on business profit alone.
  const F = await (await page("income-tax-calculator")).evaluate(() => ({
    upto: TB.tax.rebateFor(TB.tax.YEAR).upto, end: TB.tax.reliefEnd(TB.tax.YEAR), year: TB.tax.YEAR
  }));
  const refTax = async (list) => (await page("income-tax-calculator")).evaluate((list) =>
    list.map(([rg, x]) => TB.tax.compute({ regime: rg, age: 35, resident: true, other: Math.max(0, x) }).total), list);
  const AGE = 35;

  // ---- 1. presumptive profit and the scheme's limits
  // [label, kind, digital, cash]. Business: 6% of digital + 8% of cash, up to ₹2 crore, ₹3 crore with cash at 5% or
  // less. Profession: 50%, up to ₹50 lakh, ₹75 lakh with cash at 5% or less.
  const SCHEME = [
    ["business ₹50 lakh, 20% cash", "biz", 4000000, 1000000],
    ["business ₹1.5 crore, all digital", "biz", 15000000, 0],
    ["business ₹2 crore, 10% cash", "biz", 18000000, 2000000],
    ["business ₹2.15 crore, 7% cash", "biz", 20000000, 1500000],
    ["business ₹3 crore, 3.3% cash", "biz", 29000000, 1000000],
    ["business ₹3.1 crore, all digital", "biz", 31000000, 0],
    ["profession ₹30 lakh, all digital", "prof", 3000000, 0],
    ["profession ₹50 lakh, 10% cash", "prof", 4500000, 500000],
    ["profession ₹60 lakh, 8.3% cash", "prof", 5500000, 500000],
    ["profession ₹72 lakh, 2.8% cash", "prof", 7000000, 200000],
    ["profession ₹75 lakh, all digital", "prof", 7500000, 0],
    ["profession ₹76 lakh, all digital", "prof", 7600000, 0]
  ];
  {
    const pres = await calc("presumptive-tax-calculator", SCHEME.map(([, k, d, c]) => ({ kind: k, dig: d, cash: c, age: AGE, res: "res" })));
    const aud = await calc("tax-audit-checker", SCHEME.map(([, k, d, c]) => ({ kind: k, turn: d + c, cash: c, listed: true, regime: "new", age: AGE })));
    const cf = await calc("business-cash-flow-planner", SCHEME.map(([, k, d, c]) => ({ kind: k, books: "pres", m1: d + c, cashr: c / (d + c) * 100,
      regime: "new", tdsr: "0", gst: "no", sup: "svc", state: "MH" })));
    const ex = await calc("business-expense-calculator", SCHEME.map(([, k, d, c]) => ({ kind: k, rec: d + c, cash: c, cat_1: "oth", amt_1: 1000, age: AGE })));
    const profRows = SCHEME.map((s, i) => [s, i]).filter(([s]) => s[1] === "prof");
    const fl = await calc("freelancer-tax-calculator", profRows.map(([[, , d, c]]) => ({ ind: d + c, cashr: c, prof: "yes", tdsr: "0", age: AGE })));
    SCHEME.forEach(([label, k, d, c], i) => {
      const tot = d + c, low = c / tot <= 0.05;
      const want = k === "biz" ? Math.round(0.06 * d + 0.08 * c) : Math.round(tot / 2);
      const lim = k === "biz" ? (low ? 3e7 : 2e7) : (low ? 75e5 : 50e5), open = tot <= lim ? 1 : 0;
      const P = pres[i].n, A = aud[i].n, C = cf[i].n, E = ex[i].n;
      const got = { presumptive: [P.deemed, P.eligible, P.limit], audit: [A.deemed, A.scope], cashflow: [C.route ? C.profit : null, C.route],
        expense: [E.pres < 0 ? null : Math.round(E.pres), E.pres < 0 ? 0 : 1] };
      const fi = profRows.findIndex(([, j]) => j === i);
      if (fi >= 0) got.freelancer = [fl[fi].n.pres || null, fl[fi].n.eligible];
      table.push(label + ": deemed " + inr(want) + ", limit " + inr(lim) + ", open " + open + "  " + JSON.stringify(got));
      check("scheme limit|" + label + "|presumptive-tax-calculator", P.limit === lim && P.eligible === open,
        "limit " + inr(P.limit) + ", open " + P.eligible + "; wanted " + inr(lim) + ", " + open);
      check("deemed profit|" + label + "|presumptive-tax-calculator", P.deemed === want, inr(P.deemed) + ", wanted " + inr(want));
      check("deemed profit|" + label + "|tax-audit-checker", A.deemed === want, inr(A.deemed) + ", wanted " + inr(want));
      check("scheme open|" + label + "|tax-audit-checker", A.scope === open, "scope " + A.scope + ", presumptive page says " + open);
      check("scheme open|" + label + "|business-cash-flow-planner", C.route === open, "route " + (C.route ? "presumptive" : "books") + ", wanted " + (open ? "presumptive" : "books"));
      if (open) check("deemed profit|" + label + "|business-cash-flow-planner", C.profit === want, inr(C.profit) + ", wanted " + inr(want));
      check("scheme open|" + label + "|business-expense-calculator", (E.pres >= 0 ? 1 : 0) === open, "presumptive comparison " + (E.pres >= 0 ? "shown" : "not shown") + ", wanted " + (open ? "shown" : "not shown"));
      if (open) check("deemed profit|" + label + "|business-expense-calculator", Math.round(E.pres) === want, inr(E.pres) + ", wanted " + inr(want));
      if (fi >= 0) {
        const N = fl[fi].n;
        check("scheme open|" + label + "|freelancer-tax-calculator", N.eligible === open, "eligible " + N.eligible + ", wanted " + open);
        if (open) check("deemed profit|" + label + "|freelancer-tax-calculator", N.pres === want, inr(N.pres) + ", wanted " + inr(want));
      }
    });
  }

  // ---- 2. tax on the same business profit, new and old regime, every page that taxes it
  // Profits from tax.js: ₹5 lakh under the rebate limit, on it (₹12 lakh: nil in the new regime), ₹10,000 over it
  // (marginal relief), the first ₹1 lakh step above the relief zone, and ₹30 lakh.
  const PROFITS = [F.upto - 500000, F.upto, F.upto + 10000, Math.ceil(F.end / 100000) * 100000 + 100000, 3000000];
  if (!(F.upto + 10000 < F.end)) throw new Error("the marginal-relief zone is under ₹10,000 wide: pick a new point inside it");
  const taxRows = {};
  {
    const ref = {}, list = [];
    PROFITS.forEach((p) => ["new", "old"].forEach((rg) => list.push([rg, p])));
    (await refTax(list)).forEach((t, i) => { ref[list[i][0] + list[i][1]] = t; });
    const got = {};   // page -> regime -> [tax at each profit]
    const put = (pg, rg, arr) => { (got[pg] = got[pg] || {})[rg] = arr; };
    // presumptive: profession, fees = 2 × profit, all by bank
    let r = await calc("presumptive-tax-calculator", PROFITS.map((p) => ({ kind: "prof", dig: 2 * p, cash: 0, age: AGE, res: "res" })));
    put("presumptive-tax-calculator", "new", r.map((x) => x.n.taxNew)); put("presumptive-tax-calculator", "old", r.map((x) => x.n.taxOld));
    // freelancer: same fees, no TDS, no costs; the 50% scheme box shows both regimes
    r = await calc("freelancer-tax-calculator", PROFITS.map((p) => ({ ind: 2 * p, prof: "yes", tdsr: "0", age: AGE })));
    const cmpRow = (x, lab) => { const row = x.cmp[0].rows.find((y) => y[0] === lab); return row ? row[1] : null; };
    put("freelancer-tax-calculator", "new", r.map((x) => cmpRow(x, "New regime"))); put("freelancer-tax-calculator", "old", r.map((x) => cmpRow(x, "Old regime")));
    // business expense: receipts ₹40 lakh less one cost so the profit is the point
    r = await calc("business-expense-calculator", PROFITS.map((p) => ({ kind: "biz", rec: 4000000, cat_1: "oth", amt_1: 4000000 - p, age: AGE })));
    put("business-expense-calculator", "new", r.map((x) => x.n.taxNew)); put("business-expense-calculator", "old", r.map((x) => x.n.taxOld));
    // cash-flow planner on books: receipts ₹40 lakh in April, expenses so the profit is the point
    for (const rg of ["new", "old"]) {
      r = await calc("business-cash-flow-planner", PROFITS.map((p) => ({ kind: "biz", books: "reg", m1: 4000000, exp: 4000000 - p, regime: rg,
        tdsr: "0", gst: "no", sup: "svc", state: "MH" })));
      put("business-cash-flow-planner", rg, r.map((x) => x.n.tax));
    }
    // income tax calculator: the business field
    r = await calc("income-tax-calculator", PROFITS.map((p) => ({ biz: p, age: AGE, res: "res" })));
    put("income-tax-calculator", "new", r.map((x) => x.n.newTax)); put("income-tax-calculator", "old", r.map((x) => x.n.oldTax));
    // advance tax calculator, from my income: the year's tax (no TDS) is its "advance tax for the year"
    for (const rg of ["new", "old"]) {
      r = await calc("advance-tax-calculator", PROFITS.map((p) => ({ how: "inc", regime: rg, biz: p, bt: "yes", age: AGE, res: "res", tds: 0 })));
      put("advance-tax-calculator", rg, r.map((x) => x.n.net));
    }
    for (const rg of ["new", "old"]) PROFITS.forEach((p, i) => {
      const want = ref[rg + p], line = [rg + " " + inr(p) + ": compute " + inr(want)];
      for (const pg of Object.keys(got)) {
        const t = got[pg][rg][i];
        line.push(pg.replace(/-calculator|-planner/, "") + "=" + t);
        check("tax on business profit|" + rg + "|" + inr(p) + "|" + pg, t === want, pg + " says " + inr(t) + ", TB.tax.compute says " + inr(want));
      }
      taxRows[rg + p] = line.join("  ");
    });
    // absolute: nil on the rebate line in the new regime, and marginal relief just over it
    check("nil on the rebate line|" + inr(F.upto), ref["new" + F.upto] === 0, "new-regime tax on " + inr(F.upto) + " of profit is " + inr(ref["new" + F.upto]));
    const L = await (await page("income-tax-calculator")).evaluate(() => TB.tax.L);
    check("marginal relief|" + inr(F.upto + 10000), ref["new" + (F.upto + 10000)] === Math.round(10000 * (1 + L.cess)),
      inr(ref["new" + (F.upto + 10000)]) + ", wanted ₹10,000 over the line plus cess");

    // capex (individual, new regime): tax saved by the first year's depreciation is tax(profit) − tax(profit − dep)
    const CP = [F.upto + 100000, F.upto + 600000, 3000000];
    r = await calc("business-capex-tax-calculator", CP.map((p) => ({ cost: 1000000, put: "2026-06-15", block: "pm15", who: "ind", regime: "new",
      profit: p, oth: 0, age: AGE, mfg: false, newm: false, spec: false })));
    const capList = [];
    CP.forEach((p, i) => capList.push(["new", p], ["new", p - r[i].n.dep1]));
    const capRef = await refTax(capList);
    CP.forEach((p, i) => {
      const want = capRef[2 * i] - capRef[2 * i + 1];
      check("capex tax saved|ind new|" + inr(p) + "|business-capex-tax-calculator", r[i].n.normSaved1 === want,
        "depreciation " + inr(r[i].n.dep1) + " saves " + inr(r[i].n.normSaved1) + "; TB.tax.compute says " + inr(capRef[2 * i]) + " − " + inr(capRef[2 * i + 1]) + " = " + inr(want));
    });
  }

  // ---- 3. the audit verdict: audit checker (TB.auditRule) against the presumptive and freelancer pages
  // [label, kind, receipts (all digital), declared profit or null for the scheme's]
  const AUD = [
    ["profession ₹30 lakh, declares ₹16 lakh (over 50%)", "prof", 3000000, 1600000],
    ["profession ₹40 lakh, declares ₹10 lakh (under 50%)", "prof", 4000000, 1000000],
    ["profession ₹60 lakh on the 50% scheme", "prof", 6000000, null],
    ["profession ₹80 lakh, over the scheme, books ₹30 lakh", "prof", 8000000, 3000000],
    ["business ₹30 lakh, declares ₹1 lakh (income under the exemption)", "biz", 3000000, 100000],
    ["business ₹1.5 crore, declares ₹5 lakh (under 6%)", "biz", 15000000, 500000],
    ["business ₹1.5 crore on the 6% scheme", "biz", 15000000, null]
  ];
  {
    const aud = await calc("tax-audit-checker", AUD.map(([, k, t, p]) => Object.assign({ kind: k, turn: t, cash: 0, listed: true, regime: "new", age: AGE }, p == null ? {} : { profit: p })));
    const pres = await calc("presumptive-tax-calculator", AUD.map(([, k, t, p]) => Object.assign({ kind: k, dig: t, cash: 0, age: AGE, res: "res" }, p == null ? {} : { actual: p })));
    const fr = AUD.map((a, i) => [a, i]).filter(([a]) => a[1] === "prof");
    // freelancer: costs that bring the actual profit to the declared figure (or none: the 50% scheme is used anyway)
    const fl = await calc("freelancer-tax-calculator", fr.map(([[, , t, p]]) => ({ ind: t, prof: "yes", tdsr: "0", age: AGE, othx: p == null ? 0 : t - p })));
    AUD.forEach(([label, k, t, p], i) => {
      const lv = aud[i].n.audit, want = lv > 0 ? 1 : 0, P = pres[i].n;
      table.push("audit " + label + ": checker level " + lv + "; presumptive " + (P.eligible ? (P.audit == null ? "no audit flag" : "audit " + P.audit) : "not eligible") +
        (fr.some(([, j]) => j === i) ? "; freelancer audit " + fl[fr.findIndex(([, j]) => j === i)].n.audit : ""));
      if (P.eligible) {
        const pa = P.audit ? 1 : 0;   // set only when the books show less than the scheme's profit
        check("audit|" + label + "|presumptive-tax-calculator", pa === want, "presumptive page says " + (pa ? "audit" : "no audit") + ", the audit checker says level " + lv);
      }
      const fi = fr.findIndex(([, j]) => j === i);
      if (fi >= 0) {
        const fa = fl[fi].n.audit;
        check("audit|" + label + "|freelancer-tax-calculator", fa === want, "freelancer page says " + (fa ? "audit" : "no audit") +
          " (fees " + inr(t) + ", " + (fl[fi].n.eligible ? "on the 50% scheme, profit " + inr(fl[fi].n.pres) : "actual profit " + inr(fl[fi].n.actual)) + "), the audit checker (TB.auditRule) says level " + lv);
      }
    });
  }

  // ---- 4. advance tax: one instalment by 15 March on presumptive income, four otherwise
  {
    const PP = 2000000;   // presumptive profit: profession, ₹40 lakh of fees
    const want1 = (await refTax([["new", PP]]))[0];
    const pres = (await calc("presumptive-tax-calculator", [{ kind: "prof", dig: 2 * PP, cash: 0, age: AGE, res: "res" }]))[0];
    const fl = (await calc("freelancer-tax-calculator", [{ ind: 2 * PP, prof: "yes", tdsr: "0", age: AGE }]))[0];
    const cf = (await calc("business-cash-flow-planner", [{ kind: "prof", books: "pres", m1: 2 * PP, cashr: 0, regime: "new", tdsr: "0", gst: "no", sup: "svc", state: "MH" }]))[0];
    const adv = (await calc("advance-tax-calculator", [{ how: "inc", regime: "new", biz: PP, bt: "pres", age: AGE, res: "res", tds: 0 }]))[0];
    const plans = {
      "presumptive-tax-calculator": pres.table && pres.table.rows.map((x) => [x[0], x[2]]),
      "freelancer-tax-calculator": fl.table && fl.table.rows.map((x) => [x[0], x[2]]),
      "advance-tax-calculator": adv.table && adv.table.rows.map((x) => [String(x.cells[0]), x.cells[1]])
    };
    // the cash-flow planner puts its schedule in html; its n gives the number of instalments and the amount
    check("one instalment|presumptive|business-cash-flow-planner", cf.n.inst === 1 && cf.n.adv === want1, "instalments " + cf.n.inst + ", amount " + inr(cf.n.adv) + "; wanted 1 of " + inr(want1));
    for (const [pg, rows] of Object.entries(plans)) {
      const ok = rows && rows.length === 1 && /15 March 2027/.test(rows[0][0]) && rows[0][1] === want1;
      check("one instalment|presumptive|" + pg, ok, pg + " plan " + JSON.stringify(rows) + "; wanted one payment of " + inr(want1) + " by 15 March 2027");
    }
    table.push("advance tax on " + inr(PP) + " presumptive: " + inr(want1) + " by 15 March 2027  " + JSON.stringify(plans));

    // books: ₹30 lakh of profit; the presumptive page with fees over the limit and books, the freelancer page for
    // other work, the cash-flow planner on books, the advance tax calculator with business income
    const BP = 3000000;
    const want4 = (await refTax([["new", BP]]))[0], cum = [0.15, 0.45, 0.75, 1].map((x) => Math.round(want4 * x));
    const pres4 = (await calc("presumptive-tax-calculator", [{ kind: "prof", dig: 8000000, cash: 0, actual: BP, age: AGE, res: "res" }]))[0];
    const fl4 = (await calc("freelancer-tax-calculator", [{ ind: BP, prof: "no", tdsr: "0", age: AGE }]))[0];
    const cf4 = (await calc("business-cash-flow-planner", [{ kind: "prof", books: "reg", m1: BP, exp: 0, regime: "new", tdsr: "0", gst: "no", sup: "svc", state: "MH" }]))[0];
    const adv4 = (await calc("advance-tax-calculator", [{ how: "inc", regime: "new", biz: BP, bt: "yes", age: AGE, res: "res", tds: 0 }]))[0];
    const plans4 = {
      "presumptive-tax-calculator": pres4.table && pres4.table.rows.map((x) => x[2]),
      "freelancer-tax-calculator": fl4.table && fl4.table.rows.map((x) => x[2]),
      "advance-tax-calculator": adv4.table && adv4.table.rows.map((x) => x.cells[1])
    };
    check("four instalments|books|business-cash-flow-planner", cf4.n.inst === 4 && cf4.n.adv === want4, "instalments " + cf4.n.inst + ", amount " + inr(cf4.n.adv) + "; wanted 4 adding to " + inr(want4));
    for (const [pg, rows] of Object.entries(plans4))
      check("four instalments|books|" + pg, JSON.stringify(rows) === JSON.stringify(cum), pg + " cumulative " + JSON.stringify(rows) + "; wanted " + JSON.stringify(cum) + " (15/45/75/100% of " + inr(want4) + ")");
  }

  // ---- 5. MSME bills: the tracker against the business expense calculator's MSME tick
  {
    // [label, bill (tracker), unpaid on 31 March?]
    const BILLS = [
      ["micro bill ₹2 lakh, accepted 10 Jan 2027, no agreement, unpaid", { typ_1: "micro", amt_1: 200000, inv_1: "2027-01-08", acc_1: "2027-01-10" }],
      ["small bill ₹3.5 lakh, accepted 1 Feb 2027, 45 days agreed, paid 20 April 2027", { typ_1: "small", amt_1: 350000, inv_1: "2027-02-01", acc_1: "2027-02-01", days_1: 45, paid_1: "2027-04-20" }]
    ];
    const REC = 2000000, OTHER = 400000;   // receipts, and costs that have no problem
    for (const [label, bill] of BILLS) {
      const amt = bill.amt_1;
      const profitWith = REC - OTHER - amt;      // the bill deducted
      const tr = (await calc("msme-payment-tracker", [Object.assign({ sup_1: "Supplier", ent: "ind", regime: "new", inc: profitWith }, bill)]))[0];
      const ex = await calc("business-expense-calculator", [
        { kind: "biz", rec: REC, cat_1: "oth", amt_1: OTHER, cat_2: "oth", amt_2: amt, msme_2: true, age: AGE },
        { kind: "biz", rec: REC, cat_1: "oth", amt_1: OTHER, cat_2: "oth", amt_2: amt, msme_2: false, age: AGE }]);
      const extraEx = ex[0].n.taxNew - ex[1].n.taxNew;
      const want = (await refTax([["new", profitWith + amt], ["new", profitWith]])).reduce((a, b) => a - b);
      table.push("MSME " + label + ": tracker disallows " + inr(tr.n.dis) + ", extra tax " + inr(tr.n.extra) + "; expense calculator disallows " + inr(ex[0].n.disMsme) + ", extra tax " + inr(extraEx));
      check("MSME disallowed|" + label + "|msme-payment-tracker", tr.n.dis === amt, "tracker disallows " + inr(tr.n.dis) + ", wanted " + inr(amt));
      check("MSME disallowed|" + label + "|business-expense-calculator", ex[0].n.disMsme === tr.n.dis, "expense calculator disallows " + inr(ex[0].n.disMsme) + ", tracker " + inr(tr.n.dis));
      check("MSME profit|" + label + "|business-expense-calculator", ex[0].n.profit === profitWith + amt, "profit " + inr(ex[0].n.profit) + ", wanted " + inr(profitWith + amt));
      check("MSME extra tax|" + label, tr.n.extra === extraEx && extraEx === want, "tracker " + inr(tr.n.extra) + ", expense calculator " + inr(extraEx) + ", TB.tax.compute " + inr(want));
    }
  }

  // ---- 6. a firm's tax: partner-pay, capex (firm) and the MSME tracker (firm)
  {
    const FP = [5000000, 10000000, 10200000, 20000000];   // taxable profit: under, at, just over (marginal relief) and over ₹1 crore surcharge line
    const DEP = 150000;   // ₹10 lakh of plant at 15%, used all year
    const pts = []; FP.forEach((x) => pts.push(x, x - DEP));
    const pp = await calc("partner-remuneration-calculator", pts.map((x) => ({ bp: x, wpay: 0, npay: 0, cap: 0, rate: 0, deed: true })));
    const firm = {}; pts.forEach((x, i) => { firm[x] = pp[i].n.tax; });
    const cx = await calc("business-capex-tax-calculator", FP.map((p) => ({ cost: 1000000, put: "2026-06-15", block: "pm15", who: "firm", profit: p, oth: 0, mfg: false, newm: false, spec: false })));
    const ms = await calc("msme-payment-tracker", FP.map((p) => ({ sup_1: "Supplier", typ_1: "micro", amt_1: DEP, inv_1: "2027-01-08", acc_1: "2027-01-10", ent: "firm", inc: p - DEP })));
    FP.forEach((p, i) => {
      const want = firm[p] - firm[p - DEP];
      table.push("firm " + inr(p) + ": partner-pay tax " + inr(firm[p]) + "; " + inr(DEP) + " less profit saves " + inr(want) + "; capex " + inr(cx[i].n.normSaved1) + ", MSME extra " + inr(ms[i].n.extra));
      check("firm tax|" + inr(p) + "|business-capex-tax-calculator", cx[i].n.dep1 === DEP && cx[i].n.normSaved1 === want,
        "capex: depreciation " + inr(cx[i].n.dep1) + " saves " + inr(cx[i].n.normSaved1) + "; partner-pay's firm tax " + inr(firm[p]) + " − " + inr(firm[p - DEP]) + " = " + inr(want));
      check("firm tax|" + inr(p) + "|msme-payment-tracker", ms[i].n.extra === want,
        "MSME tracker (firm): " + inr(DEP) + " disallowed adds " + inr(ms[i].n.extra) + "; partner-pay's firm tax " + inr(firm[p]) + " − " + inr(firm[p - DEP]) + " = " + inr(want));
    });
  }

  // ---- 7. the ITR form: presumptive income → ITR-4 when the scheme is open and nothing else rules it out
  {
    const CASES = [
      ["presumptive profession, resident", { kind: "prof", dig: 3000000, cash: 0, res: "res" }, { rs: "res", biz: "pres" }, 4],
      ["presumptive, non-resident", { kind: "prof", dig: 3000000, cash: 0, res: "nr" }, { rs: "nr", biz: "pres" }, 3],
      ["eleven goods vehicles", Object.assign({ kind: "veh" }, ...Array.from({ length: 11 }, (_, k) => ({ ["vt_" + (k + 1)]: "light", ["mo_" + (k + 1)]: 12, ["wt_" + (k + 1)]: 0 }))), { rs: "res", biz: "pres", gv: true }, 3],
      ["books (profession over the limit)", { kind: "prof", dig: 8000000, cash: 0, actual: 3000000, res: "res" }, { rs: "res", biz: "books" }, 3]
    ];
    const pres = await calc("presumptive-tax-calculator", CASES.map((c) => Object.assign({ age: AGE }, c[1])));
    const itr = await calc("which-itr-form", CASES.map((c) => c[2]));
    CASES.forEach(([label, , , want], i) => {
      const open = pres[i].n.eligible, note = (pres[i].notes || []).join(" "), says4 = open && /ITR-4/.test(note);
      table.push("ITR " + label + ": presumptive eligible " + open + ", chooser ITR-" + itr[i].n.form);
      check("ITR form|" + label + "|which-itr-form", itr[i].n.form === want, "chooser says ITR-" + itr[i].n.form + ", wanted ITR-" + want);
      check("ITR form|" + label + "|presumptive-tax-calculator", (says4 ? 4 : 3) === want, "presumptive page " + (open ? "is open" : "isn’t open") +
        (says4 ? " and names ITR-4" : "") + "; the chooser says ITR-" + itr[i].n.form);
    });
    // freelancer: the 50% scheme names ITR-4; actual profit names ITR-3
    const fl = await calc("freelancer-tax-calculator", [{ ind: 3000000, prof: "yes", tdsr: "0", age: AGE }, { ind: 3000000, prof: "no", tdsr: "0", age: AGE }]);
    [[fl[0], 4, "50% scheme"], [fl[1], 3, "actual profit"]].forEach(([r, want, lab]) => {
      const note = (r.notes || []).join(" "), f = /File ITR-4/.test(note) ? 4 : /File ITR-3/.test(note) ? 3 : 0;
      check("ITR form|freelancer " + lab + "|freelancer-tax-calculator", f === want, "freelancer page names ITR-" + f + ", the chooser ITR-" + want);
    });
  }

  // ---- BEGIN round-61 freelancer-rate: the fee the rate calculator finds, entered on the freelancer tax calculator, gives
  // the target take-home to the rupee, and one rupee less does not. Take-home = fees − costs − the tax the fees add
  // (the freelancer page's n.extra). Books cases use prof "no" there so it taxes actual profit too; fixed-regime cases
  // read that regime's tax from the page's comparison cards (no other income, so the tax without fees is 0).
  {
    const RT = [
      // [label, rate inputs]
      ["₹25 lakh, ₹2 lakh costs, 50% scheme", { want: 2500000, cost: 200000, route: "pres", regime: "best", tdsr: "10" }],
      ["₹8 lakh, no costs, 50% scheme", { want: 800000, cost: 0, route: "pres", regime: "best", tdsr: "0" }],
      ["₹40 lakh, ₹5 lakh costs, 50% scheme", { want: 4000000, cost: 500000, route: "pres", regime: "best", tdsr: "10" }],
      ["₹62 lakh, ₹3 lakh costs, 50% scheme near the ₹75 lakh limit", { want: 6200000, cost: 300000, route: "pres", regime: "best", tdsr: "10" }],
      ["₹70 lakh, ₹2 lakh costs, 50% scheme over the limit", { want: 7000000, cost: 200000, route: "pres", regime: "best", tdsr: "10" }],
      ["₹48 lakh, cash 10%, 50% scheme over the ₹50 lakh limit", { want: 4800000, cost: 0, cashp: 10, route: "pres", regime: "best", tdsr: "0" }],
      ["₹30 lakh, other income ₹4 lakh, deductions ₹2 lakh, 50% scheme", { want: 3000000, cost: 100000, intr: 400000, ded: 200000, route: "pres", regime: "best", tdsr: "10" }],
      ["₹18 lakh, ₹6 lakh costs, actual profit", { want: 1800000, cost: 600000, route: "books", regime: "best", tdsr: "10" }],
      ["₹12,05,000, no costs, actual profit (past marginal relief)", { want: 1205000, cost: 0, route: "books", regime: "best", tdsr: "0" }],
      ["₹1.2 crore, ₹10 lakh costs, actual profit (surcharge)", { want: 12000000, cost: 1000000, route: "books", regime: "best", tdsr: "10" }],
      ["₹25 lakh, ₹20 lakh costs, other income ₹3 lakh, actual profit", { want: 2500000, cost: 2000000, intr: 300000, ded: 200000, route: "books", regime: "best", tdsr: "2" }],
      ["₹20 lakh, ₹1 lakh costs, 50% scheme, old regime", { want: 2000000, cost: 100000, route: "pres", regime: "old", tdsr: "10" }],
      ["₹5,05,000, no costs, actual profit, old regime (past the rebate)", { want: 505000, cost: 0, route: "books", regime: "old", tdsr: "0" }],
      ["₹35 lakh, ₹4 lakh costs, actual profit, new regime", { want: 3500000, cost: 400000, route: "books", regime: "new", tdsr: "10" }],
      ["₹15 lakh, age 65, old regime, 50% scheme", { want: 1500000, cost: 50000, age: 65, route: "pres", regime: "old", tdsr: "10" }]
    ];
    const ins = RT.map(([, c]) => Object.assign({ days: 200, hrs: 6, gst: "no", intr: 0, ded: 0, cashp: 0, age: AGE }, c));
    const rate = await calc("freelancer-rate-calculator", ins);
    const fin = (c, F) => ({ ind: F, abr: 0, tdsr: c.tdsr, othx: c.cost, rent: 0, net: 0, lap: 0, soft: 0, trav: 0, share: 0, prof: c.route === "books" ? "no" : "yes",
      intr: c.intr, ded: c.ded, age: c.age, cashr: Math.round(F * c.cashp / 100), sal: 0, saltds: 0, paid: 0 });
    const fl = await calc("freelancer-tax-calculator", ins.flatMap((c, i) => [fin(c, rate[i].n.fee), fin(c, rate[i].n.fee - 1)]));
    // The take-home the freelancer page gives on the rate page's route and regime.
    const take = (c, r) => {
      if (c.regime === "best") return r.n.fees - r.n.exp - r.n.extra;
      const card = (r.cmp || []).find((b) => (c.route === "books" ? /regime/i.test(b.label) && b.label.toLowerCase().startsWith(c.regime) : /^50% scheme/.test(b.label)));
      if (!card) return null;
      const tax = c.route === "books" ? card.value : (card.rows.find((x) => x[0] === (c.regime === "new" ? "New regime" : "Old regime")) || [])[1];
      return r.n.fees - r.n.exp - tax;
    };
    RT.forEach(([label], i) => {
      const c = ins[i], R = rate[i].n, A = fl[2 * i], Z = fl[2 * i + 1];
      const tA = take(c, A), tZ = take(c, Z);
      table.push("rate " + label + ": fee " + inr(R.fee) + ", take-home " + inr(R.take) + "; freelancer page " + inr(tA) + ", at fee − ₹1 " + inr(tZ));
      check("rate round trip|" + label + "|freelancer-rate-calculator", R.reach === 1 && R.take === c.want, "rate page take-home " + inr(R.take) + ", wanted " + inr(c.want));
      check("rate round trip|" + label + "|freelancer-tax-calculator", tA === c.want, "fee " + inr(R.fee) + " gives take-home " + inr(tA) + " on the freelancer page, wanted " + inr(c.want));
      check("rate smallest fee|" + label + "|freelancer-tax-calculator", tZ != null && tZ < c.want, "fee " + inr(R.fee - 1) + " already gives " + inr(tZ));
      if (c.route === "pres") check("rate scheme open|" + label + "|freelancer-tax-calculator", R.scheme === A.n.eligible, "rate page scheme " + R.scheme + ", freelancer page " + A.n.eligible);
      if (c.regime === "best") {
        check("rate tax|" + label + "|freelancer-tax-calculator", R.tax === A.n.tax, "rate page tax " + inr(R.tax) + ", freelancer page " + inr(A.n.tax));
        check("rate advance tax|" + label + "|freelancer-tax-calculator", R.due === A.n.due && R.tds === A.n.tds, "rate page TDS " + inr(R.tds) + ", due " + inr(R.due) +
          "; freelancer page " + inr(A.n.tds) + ", " + inr(A.n.due));
        if (!c.intr) check("rate keep|" + label + "|freelancer-tax-calculator", A.n.keep === c.want, "freelancer page keeps " + inr(A.n.keep));
      }
    });
    // The audit verdict on the actual-profit route against the tax audit checker (TB.auditRule) for the same fees.
    const bk = RT.map((x, i) => i).filter((i) => ins[i].route === "books" || !rate[i].n.scheme);
    const aud = await calc("tax-audit-checker", bk.map((i) => ({ kind: "prof", turn: rate[i].n.fee, cash: Math.round(rate[i].n.fee * ins[i].cashp / 100), listed: true,
      profit: rate[i].n.fee - ins[i].cost, regime: rate[i].n.old ? "old" : "new", age: ins[i].age, oth: ins[i].intr })));
    bk.forEach((i, j) => check("rate audit|" + RT[i][0] + "|tax-audit-checker", (rate[i].n.audit === 2) === (aud[j].n.audit === 2),
      "rate page audit level " + rate[i].n.audit + ", audit checker " + aud[j].n.audit));
  }
  // ---- END round-61 freelancer-rate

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
      else console.log("FIXED? " + r.key.replace(/\|/g, " / ") + "\n     " + fx + "\n     It passes now: remove its FIXME entry in tests/business_crosscheck.js.");
    } else if (!r.ok) { fails++; console.log("FAIL " + r.key.replace(/\|/g, " / ") + ": " + r.detail); }
  }
  Object.keys(FIXME).filter((k) => !seen.has(k)).forEach((k) => console.log("FIXME entry matches no check (remove it): " + k));
  if (process.argv.includes("-v")) {
    console.log("\n" + table.join("\n"));
    console.log("\nTax on business profit:\n  " + Object.values(taxRows).join("\n  "));
  }
  console.log(`business cross-check: ${Object.keys(pages).length} pages; ${results.length} checks, ${fails} failed, ${skipped} known-bug checks skipped (FIXME above)`);
  process.exit(fails ? 1 : 0);
})();
