// The same salary gives the same annual tax, and a monthly TDS that adds up to it, on every page that works out tax on
// a salary or the TDS cut from it, tax year 2026-27. The reference is the income tax calculator (TB.calc, salary only).
//   payslip-checker                one month's pay lines × 12 (the odd rupees in the bonus box): n.annualTax, n.tdsExpected
//   in-hand-salary-calculator      CTC = gross (employer PF and gratuity outside it, PF on the wage ceiling, so the
//                                  old regime counts the employee PF under 80C: compared with the same 80C on the
//                                  income tax calculator); the TDS row of its table; and hi/in-hand-salary-calculator
//   tds-rest-of-year-calculator    the reference tax typed in: the spread (with its March true-up) adds back to it
//   two-employers-tax-calculator   the salary split 60:40 between two employers: tax on the combined pay
//   bonus-tax-calculator           salary without the bonus: n.base; with a bonus: n.extra, the bonus month's TDS
//   form-16-reader                 gross salary under 17(1), tax year 2026-27: n.taxNew, n.taxOld (rounded to ₹10, 288B)
//   pro-monthly-tax-plan           TB.pro.monthly: the year's tax and the 12 months of TDS; a bonus; a job change
//   first-job-tax-calculator       joined in April (a full year) and in July (9 months): n.taxNew, n.taxOld, n.tdsMonth,
//                                  on what it says is earned (CTC less employer PF and gratuity), employee PF under 80C
//   it-employee-tax-planner        fixed pay: n.newTax, n.oldTax, n.tdsMonth; a bonus: n.addB
//   payroll-investment-declaration nothing declared: n.beforeAnn, n.afterOld/afterNew, n.bm, and the rest of the year
//   bulk-tax-calculator            TB.pt.analyse on a one-column CSV: newTax, oldTax, tdsNew, tdsOld
//   hi/income-tax-calculator       the Hindi page against the English one
// The salaries are worked out from static/tax.js as the page loads it: the nil-tax salary in the new regime is the
// rebate limit + the new standard deduction (₹12,75,000 in 2026-27), in the old regime the old rebate limit + the old
// standard deduction (₹5,50,000). Points: well below, one rupee below, on, one rupee over, ₹1,000 and ₹25,000 over the
// new line, above the relief zone, and two fixed points in the slabs and the surcharge (₹25 lakh, ₹60 lakh).
// Checks:
//   1. every page's annual tax = the income tax calculator's, in each regime (Form 16 within ₹5: it rounds to ₹10);
//   2. ₹0 at and below the nil-tax salary, in each regime, on every page; at most ₹1 one rupee over the new-regime line;
//   3. monthly TDS × 12 = the annual tax (a page that rounds each month to the rupee with no March true-up is allowed
//      ₹6, half a rupee a month; pages with a true-up must add up exactly);
//   4. a one-off bonus raises TDS by the marginal tax on it, ITC(salary + bonus) − ITC(salary): bonus calculator (the
//      bonus month), pro-monthly-tax-plan (months before the bonus unchanged, the bonus month onwards up by exactly
//      that), IT employee planner (its "extra tax on the bonus");
//   5. two employers with the same total salary give the same total tax as one: two-employers calculator and
//      pro-monthly-tax-plan with a previous employer's salary. By design the two-employers page also shows "sep", the
//      TDS each employer works on its own pay (each gives the standard deduction and the rebate): it is checked to be no
//      more than the combined tax, not equal to it;
//   6. blank boxes, 0 in every box, and the nil-tax salary typed in with the rest blank, in each regime the page offers:
//      the rendered output has no NaN, Infinity, "undefined" or "−₹0".
// By design, and not counted as disagreements: Form 16 rounds tax to ₹10; pages that round TDS to the rupee for each of
// 12 months (payslip checker, bulk, IT employee planner, payroll declaration) can miss the year's tax by up to ₹6; the
// payslip checker spreads a bonus over all 12 months of its projection, so it is not in check 4.
// Known bugs are reported as SKIP with a FIXME and don't fail the run (pattern of tests/regime_crosscheck.js); once
// fixed, the test says so and the FIXME entry should be removed.
//   node taxbachat/_src/tests/tds_salary_crosscheck.js [-v]     (build first)
const { chromium } = require("playwright");
const serve = require("./serve");

const TODAY = new Date("2026-12-18T12:00:00+05:30");   // tax year 2026-27, whatever the real clock or TB_TODAY says
const YEAR = "2026-27";
const FIXED_POINTS = [2500000, 6000000];
const SPLIT = 0.6;          // employer 1's share of the year's salary
const BONUS = 200000;       // a one-off bonus, paid in December (month 9 of the tax year, April = 1)
const BONUS_MONTH = 9;

// Known bugs: check key -> note. The check still runs; a pass prints "FIXED?" so the entry can go.
const FIXME = {};

function points(F) {
  const nil = F.rebateUpto + F.L.stdNew, oldNil = F.L.rebateOld + F.L.stdOld, end = F.reliefEnd + F.L.stdNew;
  const above = Math.ceil(end / 100000) * 100000 + 100000;
  return { nil, oldNil, gs: [...new Set([oldNil - 1, oldNil, oldNil + 1000, nil - 500000, nil - 1, nil, nil + 1, nil + 1000, nil + 25000, above, ...FIXED_POINTS])].sort((a, b) => a - b) };
}

// ---- per-page sums, run in the page. Each takes the salaries and returns rows {g, nw, old, ...}.
const PAGES = {
  "payslip-checker/": (gs) => {
    const C = TB.calc["payslip-checker"], F = document.getElementById("tf");
    const run = (g, rg) => {
      const v = TB.T.read(F), m = Math.floor(g / 12);
      Object.assign(v, { month: "2026-11", basic: m, hra: 0, special: 0, oth: 0, pf: 0, pt: 0, tds: 0, odd: 0, net: 0, state: "", rent: 0, months: 12, bonus: g - 12 * m, ded: 0, regime: rg, city: "metro" });
      return C(v).n;
    };
    return gs.map((g) => { const a = run(g, "new"), b = run(g, "old"); return { g, nw: a.annualTax, old: b.annualTax, tdsNew: a.tdsExpected, tdsOld: b.tdsExpected, months: 12 }; });
  },
  "in-hand-salary-calculator/": (gs) => {
    const C = TB.calc["in-hand-salary-calculator"], F = document.getElementById("tf");
    const run = (g, rg) => {
      const v = TB.T.read(F);
      Object.assign(v, { ctc: g, varT: 0, pfIn: false, gratIn: false, pf: "cap", regime: rg, state: "", rent: 0, other80c: 0, dedOther: 0 });
      v._given.ctc = true;
      const r = C(v), row = r.table.rows.find((x) => Array.isArray(x) && /\(TDS\)/.test(x[0]));
      return { n: r.n, tdsM: -row[1], tdsY: -row[2] };
    };
    return gs.map((g) => {
      const a = run(g, "new"), b = run(g, "old");
      return { g, nw: a.n.taxNew, old: a.n.taxOld, c80: Math.min(TB.tax.L.c80, a.n.eePf), tdsNew: Math.round(a.tdsM), tdsYNew: a.tdsY, tdsOld: Math.round(b.tdsM), tdsYOld: b.tdsY, months: 12 };
    });
  },
  "two-employers-tax-calculator/": (gs, o) => {
    const C = TB.calc["two-employers-tax-calculator"], F = document.getElementById("tf");
    const run = (g, rg) => {
      const v = TB.T.read(F), s1 = Math.round(g * o.split);
      Object.assign(v, { sal1: s1, sal2: g - s1, tds1: 0, tds2: 0, left: 0, other: 0, exempt: 0, ded: 0, pay: "", senior: false, regime: rg });
      Object.assign(v._given, { sal1: true, sal2: true });
      return C(v).n;
    };
    return gs.map((g) => { const a = run(g, "new"), b = run(g, "old"); return { g, nw: a.total, old: b.total, sepNew: a.sep, sepOld: b.sep }; });
  },
  "bonus-tax-calculator/": (gs, o) => {
    const C = TB.calc["bonus-tax-calculator"], F = document.getElementById("tf");
    const run = (g, rg, B) => {
      const v = TB.T.read(F);
      Object.assign(v, { salary: g, bonus: B, nps: 0, basic: 0, ded: 0, enps: 0, govt: false, age: 0, regime: rg });
      Object.assign(v._given, { salary: true, bonus: true });
      return C(v).n;
    };
    return gs.map((g) => {
      const a = run(g, "new", o.bonus), b = run(g, "old", o.bonus);
      return { g, nw: a.base, old: b.base, nwB: a.withB, oldB: b.withB, extraNew: a.extra, extraOld: b.extra, xNew: a.extraNew, xOld: a.extraOld,
        tdsNew: a.tdsUsual, tdsOld: b.tdsUsual, monthNew: a.tdsMonth, monthOld: b.tdsMonth, months: 12 };
    });
  },
  "form-16-reader/": (gs, o) => {
    const C = TB.calc["form-16-reader"], F = document.getElementById("tf");
    return gs.map((g) => {
      const v = TB.T.read(F);
      ["s171", "perq", "prof", "exempt", "hra", "lta", "ptax", "tds", "moretds", "adv", "other", "more", "hp", "c80", "nps1b", "nps2", "d80", "dother", "taxable", "age"].forEach((k) => { v[k] = 0; });
      Object.assign(v, { s171: g, yr: o.year, regime: "new", res: "res", late: false });
      v._given.s171 = true;
      const n = C(v).n;
      return { g, nw: n.taxNew, old: n.taxOld };
    });
  },
  "pro-monthly-tax-plan/": (gs, o) => {
    const now = Date.parse("2026-04-10T12:00:00+05:30");
    const run = (x) => TB.pro.monthly(Object.assign({ now, year: o.year, epf: "", basic: "" }, x));
    return gs.map((g) => {
      const out = { g };
      ["new", "old"].forEach((rg) => {
        const k = rg === "new" ? "New" : "Old";
        const a = run({ gross: g, regime: rg }), b = run({ gross: g, regime: rg, bonus: o.bonus, bmonth: o.bmonth });
        const c = run({ gross: g, regime: rg, bonus: o.bonus, bmonth: o.bmonth, bonusKnown: true });
        const s1 = Math.round(g * o.split), j = run({ gross: (g - s1) * 2, monthsPaid: 6, prevSalary: s1, prevTds: 0, regime: rg });
        out[rg === "new" ? "nw" : "old"] = a.tax;
        out["tds" + k] = a.rows[0].tds;
        out["sum" + k] = a.rows.reduce((s, r) => s + r.tds, 0);
        out["total" + k] = a.totalTds;
        out["march" + k] = a.rows[11].tds;
        out["bTax" + k] = b.tax;
        out["bBefore" + k] = b.rows.slice(0, o.bmonth - 1).map((r, i) => r.tds - a.rows[i].tds);
        out["bAfter" + k] = b.rows.slice(o.bmonth - 1).reduce((s, r) => s + r.tds, 0) - a.rows.slice(o.bmonth - 1).reduce((s, r) => s + r.tds, 0);
        out["bSum" + k] = b.rows.reduce((s, r) => s + r.tds, 0);
        out["kSum" + k] = c.rows.reduce((s, r) => s + r.tds, 0);
        out["job" + k] = j.tax;
        out["jobSum" + k] = j.rows.reduce((s, r) => s + r.tds, 0);
      });
      out.months = 12;
      return out;
    });
  },
  "first-job-tax-calculator/": (gs) => {
    // The CTC is the salary; the page takes employer PF and gratuity out of it, so it is compared on what it says is
    // earned (n.earned), and in the old regime with the employee PF it counts under 80C (P.run, for the months worked).
    const C = TB.calc["first-job-tax-calculator"], F = document.getElementById("tf");
    const run = (g, rg, month) => {
      const v = TB.T.read(F);
      Object.assign(v, { ctc: g, month: String(month), join: 0, other: 0, state: "", basicPct: 0, rent: 0, other80c: 0, dedOther: 0, regime: rg, pf: "cap", city: "metro" });
      v._given.ctc = true;
      const o = TB.pay.opts(v); o.basic = 0;
      const s = TB.pay.run(o), f = (12 - month) / 12;
      return Object.assign({ pf: Math.round(s.eePf * f) }, C(v).n);
    };
    return gs.map((g) => {
      const a = run(g, "new", 0), b = run(g, "old", 0), j = run(g, "new", 3), k = run(g, "old", 3);
      return { g, s: a.earned, nw: a.taxNew, old: a.taxOld, c80: Math.min(TB.tax.L.c80, a.pf), tdsNew: a.tdsMonth, tdsOld: b.tdsMonth, months: 12,
        julyEarned: j.earned, julyNew: j.taxNew, julyTds: j.tdsMonth, julyMonths: j.months, julyOld: k.taxOld, julyTdsOld: k.tdsMonth, julyPf: j.pf };
    });
  },
  "it-employee-tax-planner/": (gs, o) => {
    const C = TB.calc["it-employee-tax-planner"], F = document.getElementById("tf");
    const run = (g, B) => {
      const v = TB.T.read(F);
      ["bonus", "rsu", "esop", "age", "basic", "epf", "epfer", "enps", "hra", "rent", "home", "c80", "d80", "d80p", "other"].forEach((k) => { v[k] = 0; });
      Object.assign(v, { fixed: g, bonus: B, city: "metro", parsen: "no" });
      v._given.fixed = true; v._given.basic = false;
      return C(v).n;
    };
    return gs.map((g) => {
      const a = run(g, 0), b = run(g, o.bonus);
      return { g, nw: a.newTax, old: a.oldTax, best: a.best ? "old" : "new", tdsBest: a.tdsMonth, months: 12, addB: b.addB, bestB: b.best ? "old" : "new" };
    });
  },
  "payroll-investment-declaration/": (gs) => {
    const C = TB.calc["payroll-investment-declaration"], F = document.getElementById("tf");
    const run = (g, rg) => {
      const v = TB.T.read(F);
      ["basic", "age", "hra", "rent", "epf", "prin", "c80x", "nps", "enps", "d80", "d80p", "home", "lta", "months", "paid"].forEach((k) => { v[k] = 0; v._given[k] = false; });
      Object.assign(v, { salary: g, regime: rg, city: "metro", sr: false, srp: false });
      v._given.salary = true;
      return C(v).n;
    };
    return gs.map((g) => {
      const a = run(g, "new"), b = run(g, "old");
      return { g, nw: a.beforeAnn, old: b.beforeAnn, afterNew: a.afterNew, afterOld: a.afterOld, tdsNew: a.bm, tdsOld: b.bm, months: 12,
        restNew: a.paid + a.nowM * a.left, restOld: b.paid + b.nowM * b.left, left: a.left };
    });
  },
  "bulk-tax-calculator/": (gs) => {
    const A = TB.pt.analyse("name,gross salary\n" + gs.map((g, i) => "E" + i + "," + g).join("\n"), "file");
    return gs.map((g, i) => {
      const r = A.records.find((x) => x.name === "E" + i);
      return r ? { g, nw: r.newTax, old: r.oldTax, tdsNew: r.tdsNew, tdsOld: r.tdsOld, months: 12 } : { g, nw: null, old: null, err: JSON.stringify(A.errors).slice(0, 200) };
    });
  }
};
// Hindi pages: the same calculation code as the English page, so the same sums.
PAGES["hi/in-hand-salary-calculator/"] = PAGES["in-hand-salary-calculator/"];
PAGES["hi/income-tax-calculator/"] = (gs) => {
  const C = TB.calc["income-tax-calculator"], F = document.getElementById("tf");
  return gs.map((g) => { const v = TB.T.read(F); v.salary = g; v._given.salary = true; const n = C(v).n; return { g, nw: n.newTax, old: n.oldTax }; });
};

// The reference: the income tax calculator, salary only, with an optional 80C amount. qs: [{s, c80}] -> [{nw, old}]
const REF = (qs) => {
  const C = TB.calc["income-tax-calculator"], F = document.getElementById("tf");
  if (TB.T.setRows) TB.T.setRows({});
  return qs.map((q) => {
    const v = TB.T.read(F);
    v.salary = q.s; v._given.salary = true;
    if (q.c80) { v.c80 = q.c80; v._given.c80 = true; }
    const n = C(v).n;
    return { nw: n.newTax, old: n.oldTax };
  });
};

// Blank and zero inputs, as a person would type them, then the nil-tax salary typed into the page's salary boxes with
// every other box blank, in each regime the page offers. Returns, for each state, the bad bits of the rendered text.
// NIL_FIELDS: the boxes that take the salary, and how the nil-tax salary goes in them (payslip: a month's basic).
const NIL_FIELDS = {
  "income-tax-calculator/": (n) => ({ salary: n }), "hi/income-tax-calculator/": (n) => ({ salary: n }),
  "payslip-checker/": (n) => ({ basic: n / 12 }), "in-hand-salary-calculator/": (n) => ({ ctc: n }), "hi/in-hand-salary-calculator/": (n) => ({ ctc: n }),
  "tds-rest-of-year-calculator/": () => ({ tax: 0 }), "two-employers-tax-calculator/": (n) => ({ sal1: n * 0.6, sal2: n * 0.4 }),
  "bonus-tax-calculator/": (n) => ({ salary: n, bonus: 0 }), "form-16-reader/": (n) => ({ s171: n }), "pro-monthly-tax-plan/": (n) => ({ gross: n }),
  "first-job-tax-calculator/": (n) => ({ ctc: n }), "it-employee-tax-planner/": (n) => ({ fixed: n }), "payroll-investment-declaration/": (n) => ({ salary: n }),
  "bulk-tax-calculator/": (n) => ({ csv: "name,gross salary\nA," + n })
};
const BLANKS = async (p, rel, nil) => p.evaluate(async ([fill]) => {
  const F = document.getElementById("tf"), out = {};
  const texts = () => F.querySelectorAll("input[type=text], input:not([type]), textarea");
  const fire = (e) => { e.dispatchEvent(new Event("input", { bubbles: true })); e.dispatchEvent(new Event("change", { bubbles: true })); };
  const RX = /NaN|Infinity|undefined|[−-]\s?₹\s?0(?![\d,.])|₹\s?[−-]0(?![\d,.])/;
  const bad = () => {
    const t = (document.getElementById("tout") || document.querySelector("main")).innerText, i = t.search(RX);
    return i < 0 ? "" : t.match(RX)[0] + " in: …" + t.slice(Math.max(0, i - 80), i + 40).replace(/\s+/g, " ") + "…";
  };
  const wait = () => new Promise((r) => setTimeout(r, 50));
  const regimes = [...F.querySelectorAll('.seg[data-seg="regime"] button')];
  const each = async (name) => {
    if (!regimes.length) { await wait(); out[name] = bad(); return; }
    for (const b of regimes) { b.click(); await wait(); const x = bad(); if (x) { out[name] = b.getAttribute("data-v") + " regime: " + x; return; } }
    out[name] = "";
  };
  texts().forEach((e) => { e.value = ""; fire(e); });
  await each("blank");
  texts().forEach((e) => { e.value = e.tagName === "TEXTAREA" ? "name,gross salary\nA,0" : "0"; fire(e); });
  await each("zero");
  texts().forEach((e) => { e.value = ""; fire(e); });
  Object.entries(fill).forEach(([id, x]) => { const e = document.getElementById(id); if (e) { e.value = typeof x === "number" ? String(Math.round(x)) : x; fire(e); } });
  await each("nil");
  out.shown = (document.getElementById("tv") || {}).innerText || "";
  return out;
}, [NIL_FIELDS[rel] ? NIL_FIELDS[rel](nil) : {}]);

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
    return p;
  };
  const results = [];   // {key, ok, detail}
  const check = (key, ok, detail) => results.push({ key, ok: !!ok, detail });
  const inr = (n) => (n < 0 ? "−" : "") + "₹" + Math.abs(Number(n)).toLocaleString("en-IN");

  // ---- the site's figures and the salaries to test
  const ref = await open("income-tax-calculator/");
  const F = await ref.evaluate(() => ({ L: TB.tax.L, rebateUpto: TB.tax.rebateFor(TB.tax.YEAR).upto, reliefEnd: TB.tax.reliefEnd(TB.tax.YEAR), year: TB.year() }));
  if (F.year !== YEAR) throw new Error("the pinned clock gives tax year " + F.year + ", not " + YEAR);
  const { nil, oldNil, gs: GS } = points(F);
  const opts = { split: SPLIT, bonus: BONUS, bmonth: BONUS_MONTH, year: YEAR };

  // ---- every page
  const got = {}, blanks = {};
  for (const [rel, fn] of Object.entries(PAGES)) {
    const p = await open(rel);
    got[rel] = await p.evaluate(`(${fn})(${JSON.stringify(GS)}, ${JSON.stringify(opts)})`);
    blanks[rel] = await BLANKS(p, rel, nil);
    await p.close();
  }
  for (const rel of ["tds-rest-of-year-calculator/"]) {
    const p = await open(rel);
    blanks[rel] = await BLANKS(p, rel, nil);
    await p.close();
  }
  blanks["income-tax-calculator/"] = await BLANKS(ref, "income-tax-calculator/", nil);

  // ---- the reference figures every page is compared with
  const qs = [], key = (s, c80) => s + "|" + (c80 || 0);
  const want = (s, c80) => { const k = key(s, c80); if (!qs.some((q) => key(q.s, q.c80) === k)) qs.push({ s, c80 }); };
  for (const g of GS) {
    want(g); want(g + BONUS);
    for (const rel of Object.keys(got)) { const r = got[rel].find((x) => x.g === g); if (!r) continue; want(r.s || g); if (r.c80) want(r.s || g, r.c80); if (r.julyEarned) { want(r.julyEarned); want(r.julyEarned, Math.min(F.L.c80, r.julyPf)); } }
  }
  await ref.reload({ waitUntil: "load" }); await ref.waitForTimeout(150);
  const refOut = await ref.evaluate(`(${REF})(${JSON.stringify(qs)})`);
  await ref.close();
  const R = {}; qs.forEach((q, i) => { R[key(q.s, q.c80)] = refOut[i]; });
  const itc = (s, rg, c80) => R[key(s, c80)][rg === "new" ? "nw" : "old"];

  // ---- the rest-of-year page: the reference tax typed in, no TDS yet (12 months) and 8 months' TDS paid (4 left)
  const rest = {};
  {
    const p = await open("tds-rest-of-year-calculator/");
    const taxes = [...new Set(GS.flatMap((g) => [itc(g, "new"), itc(g, "old")]))];
    rest.rows = await p.evaluate((taxes) => {
      const C = TB.calc["tds-rest-of-year-calculator"], F = document.getElementById("tf");
      return taxes.map((t) => {
        const run = (tds, months) => { const v = TB.T.read(F); Object.assign(v, { tax: t, tds, months }); Object.assign(v._given, { tax: true, tds: true, months: true }); return C(v).n; };
        const a = run(0, 12), paid = Math.round(t / 12) * 8, b = run(paid, 4), c = (() => { const v = TB.T.read(F); Object.assign(v, { tax: t, tds: 0, months: 0 }); v._given.tax = true; v._given.months = false; return C(v).n; })();
        return { t, full: a.monthly * (a.left - 1) + a.last, monthly: a.monthly, rest: paid + b.monthly * (b.left - 1) + b.last, today: c.left, todayFull: c.monthly * (c.left - 1) + c.last };
      });
    }, taxes);
    await p.close();
  }

  // ---- 1. same annual tax as the income tax calculator, in each regime
  const tol = (rel) => (rel === "form-16-reader/" ? 5 : 0);   // Form 16: tax rounded to ₹10 (section 288B), as the page says
  const table = [];
  for (const g of GS) {
    const line = [inr(g) + "  new " + inr(itc(g, "new")) + " old " + inr(itc(g, "old"))];
    for (const rel of Object.keys(got)) {
      const r = got[rel].find((x) => x.g === g);
      if (!r) continue;
      for (const rg of ["new", "old"]) {
        const v = rg === "new" ? r.nw : r.old, c80 = rg === "old" && r.c80 ? r.c80 : 0, w = itc(r.s || g, rg, c80);
        if (v == null) { check("annual tax|" + rg + "|" + inr(g) + "|" + rel, false, rel + " gave no figure " + (r.err || "")); continue; }
        check("annual tax|" + rg + "|" + inr(g) + "|" + rel, Math.abs(v - w) <= tol(rel),
          rel + " says " + inr(v) + ", income-tax-calculator says " + inr(w) + (r.s ? " on the " + inr(r.s) + " the page counts as salary" : "") + (c80 ? " (with the same " + inr(c80) + " of employee PF under 80C)" : ""));
      }
      if (rel !== "hi/income-tax-calculator/") line.push(rel.replace(/\/$/, "") + "=" + r.nw + "/" + r.old);
    }
    table.push(line.join("  "));
  }
  // first job, joined in July: 9 months' salary, the tax on what is earned
  for (const g of GS) {
    const r = got["first-job-tax-calculator/"].find((x) => x.g === g);
    check("annual tax|new|" + inr(g) + "|first-job (joined July)", r.julyNew === itc(r.julyEarned, "new"), "first job from July: earns " + inr(r.julyEarned) + ", tax " + inr(r.julyNew) + ", income-tax-calculator " + inr(itc(r.julyEarned, "new")));
    const pf = Math.min(F.L.c80, r.julyPf);
    check("annual tax|old|" + inr(g) + "|first-job (joined July)", r.julyOld === itc(r.julyEarned, "old", pf), "first job from July, old regime: " + inr(r.julyOld) + ", income-tax-calculator " + inr(itc(r.julyEarned, "old", pf)) + " with " + inr(pf) + " 80C");
  }

  // ---- 2. nil at and below the nil-tax salary, at most ₹1 one rupee over the new-regime line
  for (const rel of Object.keys(got)) {
    for (const r of got[rel]) {
      const s = r.s || r.g;   // the salary the page taxes
      if (s <= nil) check("nil up to the line|new|" + inr(r.g) + "|" + rel, r.nw === 0, rel + ": " + inr(s) + " salary, new-regime tax " + inr(r.nw) + ", wanted ₹0 up to " + inr(nil));
      if (s <= oldNil) check("nil up to the line|old|" + inr(r.g) + "|" + rel, r.old === 0, rel + ": " + inr(s) + " salary, old-regime tax " + inr(r.old) + ", wanted ₹0 up to " + inr(oldNil));
      if (r.g === nil + 1) check("₹1 over the line|" + rel, r.nw >= 0 && r.nw <= 1, rel + ": " + inr(r.g) + " gross, new-regime tax " + inr(r.nw) + ", wanted at most ₹1");
      for (const k of ["tdsNew", "tdsOld"]) {
        const lim = /New/.test(k) ? nil : oldNil;
        if (r[k] != null && s <= lim) check("nil TDS up to the line|" + k + "|" + inr(r.g) + "|" + rel, r[k] === 0, rel + ": " + inr(r.g) + " gross, " + k + " " + inr(r[k]) + ", wanted ₹0");
      }
    }
  }
  for (const x of rest.rows) if (x.t === 0) check("nil TDS for nil tax|tds-rest-of-year-calculator/", x.monthly === 0 && x.full === 0, "tax ₹0 gives " + inr(x.monthly) + " a month");

  // ---- 3. monthly TDS adds up to the annual tax
  const SPREAD = 6;   // 12 months rounded to the rupee with no true-up: at most half a rupee a month
  for (const rel of Object.keys(got)) {
    for (const r of got[rel]) {
      for (const rg of ["new", "old"]) {
        const k = rg === "new" ? "New" : "Old", t = rg === "new" ? r.nw : r.old;
        if (r["tds" + k] != null && r.months && !/pro-monthly/.test(rel))
          check("TDS × 12 = tax|" + rg + "|" + inr(r.g) + "|" + rel, Math.abs(r["tds" + k] * 12 - t) <= SPREAD, rel + ": " + inr(r["tds" + k]) + " a month × 12 = " + inr(r["tds" + k] * 12) + ", tax " + inr(t));
        if (r["tdsY" + k] != null) check("TDS year column = tax|" + rg + "|" + inr(r.g) + "|" + rel, r["tdsY" + k] === t, rel + ": TDS row's year column " + inr(r["tdsY" + k]) + ", tax " + inr(t));
      }
      if (/pro-monthly/.test(rel)) for (const k of ["New", "Old"]) {
        const t = k === "New" ? r.nw : r.old;
        check("TDS adds up exactly (March true-up)|" + k + "|" + inr(r.g) + "|" + rel, r["sum" + k] === t && r["total" + k] === t,
          rel + ": 12 months add to " + inr(r["sum" + k]) + " (totalTds " + inr(r["total" + k]) + "), tax " + inr(t) + ", April " + inr(r["tds" + k]) + ", March " + inr(r["march" + k]));
      }
      if (rel === "payroll-investment-declaration/") {
        check("TDS so far + the rest = tax|new|" + inr(r.g) + "|" + rel, Math.abs(r.restNew - r.nw) <= SPREAD, rel + ": " + (12 - r.left) + " months paid + " + r.left + " to come = " + inr(r.restNew) + ", tax " + inr(r.nw));
        check("TDS so far + the rest = tax|old|" + inr(r.g) + "|" + rel, Math.abs(r.restOld - r.old) <= SPREAD, rel + ": " + inr(r.restOld) + ", tax " + inr(r.old));
        check("nothing declared: after = before|" + inr(r.g) + "|" + rel, r.afterNew === r.nw && r.afterOld === r.old, rel + ": after declaring nothing new " + inr(r.afterNew) + " old " + inr(r.afterOld) + ", before " + inr(r.nw) + " / " + inr(r.old));
      }
      if (r.julyMonths != null) {
        check("TDS × months worked = tax|new|" + inr(r.g) + "|first-job (joined July)", Math.abs(r.julyTds * r.julyMonths - r.julyNew) <= 0.01 * r.julyMonths,
          "joined July: " + r.julyTds + " a month × " + r.julyMonths + " = " + (r.julyTds * r.julyMonths).toFixed(2) + ", tax " + inr(r.julyNew));
      }
    }
  }
  if (got["it-employee-tax-planner/"]) for (const r of got["it-employee-tax-planner/"]) {
    const t = r.best === "old" ? r.old : r.nw;
    check("TDS × 12 = tax|best|" + inr(r.g) + "|it-employee-tax-planner/", Math.abs(r.tdsBest * 12 - t) <= SPREAD, "it-employee-tax-planner: " + inr(r.tdsBest) + " × 12 = " + inr(r.tdsBest * 12) + ", tax in the " + r.best + " regime " + inr(t));
    check("cheaper regime|" + inr(r.g) + "|it-employee-tax-planner/", r.best === (r.old < r.nw ? "old" : "new"), "it-employee-tax-planner picks " + r.best + ": new " + inr(r.nw) + ", old " + inr(r.old));
  }
  for (const x of rest.rows) {
    check("spread adds up|12 months|" + inr(x.t) + "|tds-rest-of-year-calculator/", x.full === x.t, "12 months: " + inr(x.monthly) + " × 11 + March = " + inr(x.full) + ", tax " + inr(x.t));
    check("spread adds up|8 paid, 4 left|" + inr(x.t) + "|tds-rest-of-year-calculator/", x.rest === x.t, "8 months paid + 4 to come = " + inr(x.rest) + ", tax " + inr(x.t));
    check("spread adds up|from today|" + inr(x.t) + "|tds-rest-of-year-calculator/", x.today === 4 && x.todayFull === x.t, "months left on 18 December: " + x.today + " (wanted 4, December to March), adding to " + inr(x.todayFull));
  }

  // ---- 4. a bonus raises TDS by the marginal tax on it
  for (const g of GS) {
    const mNew = itc(g + BONUS, "new") - itc(g, "new"), mOld = itc(g + BONUS, "old") - itc(g, "old");
    const b = got["bonus-tax-calculator/"].find((x) => x.g === g);
    check("bonus: tax on it|new|" + inr(g) + "|bonus-tax-calculator/", b.extraNew === mNew && b.xNew === mNew && b.nwB === itc(g + BONUS, "new"), "bonus " + inr(BONUS) + " on " + inr(g) + ": page " + inr(b.extraNew) + ", marginal tax " + inr(mNew));
    check("bonus: tax on it|old|" + inr(g) + "|bonus-tax-calculator/", b.extraOld === mOld && b.xOld === mOld && b.oldB === itc(g + BONUS, "old"), "bonus " + inr(BONUS) + " on " + inr(g) + ", old regime: page " + inr(b.extraOld) + ", marginal tax " + inr(mOld));
    check("bonus: bonus-month TDS|new|" + inr(g) + "|bonus-tax-calculator/", Math.abs(b.monthNew - b.tdsNew - mNew) <= 1, "bonus month " + inr(b.monthNew) + " − usual " + inr(b.tdsNew) + " = " + inr(b.monthNew - b.tdsNew) + ", marginal tax " + inr(mNew));
    check("bonus: bonus-month TDS|old|" + inr(g) + "|bonus-tax-calculator/", Math.abs(b.monthOld - b.tdsOld - mOld) <= 1, "old regime: bonus month " + inr(b.monthOld) + " − usual " + inr(b.tdsOld) + ", marginal tax " + inr(mOld));
    const p = got["pro-monthly-tax-plan/"].find((x) => x.g === g);
    for (const [k, m] of [["New", mNew], ["Old", mOld]]) {
      const t = itc(g + BONUS, k.toLowerCase());
      check("bonus: year's tax|" + k + "|" + inr(g) + "|pro-monthly-tax-plan/", p["bTax" + k] === t && p["bSum" + k] === t && p["kSum" + k] === t,
        "with a " + inr(BONUS) + " bonus: tax " + inr(p["bTax" + k]) + ", TDS adds to " + inr(p["bSum" + k]) + " (bonus known from April: " + inr(p["kSum" + k]) + "), income-tax-calculator " + inr(t));
      check("bonus: months before it unchanged|" + k + "|" + inr(g) + "|pro-monthly-tax-plan/", p["bBefore" + k].every((d) => d === 0), "TDS change in April to " + (BONUS_MONTH - 1) + " months before the bonus: " + p["bBefore" + k].join(", "));
      check("bonus: later months up by the marginal tax|" + k + "|" + inr(g) + "|pro-monthly-tax-plan/", p["bAfter" + k] === m, "TDS from the bonus month to March rises by " + inr(p["bAfter" + k]) + ", marginal tax " + inr(m));
    }
    const it = got["it-employee-tax-planner/"].find((x) => x.g === g);
    if (it.best === it.bestB) {
      const m = it.best === "old" ? mOld : mNew;
      check("bonus: tax on it|" + it.best + "|" + inr(g) + "|it-employee-tax-planner/", it.addB === m, "it-employee-tax-planner: extra tax on the bonus " + inr(it.addB) + ", marginal tax " + inr(m) + " (" + it.best + " regime)");
    }
  }

  // ---- 5. two employers, same total salary: same total tax as one
  for (const g of GS) {
    const t = got["two-employers-tax-calculator/"].find((x) => x.g === g), p = got["pro-monthly-tax-plan/"].find((x) => x.g === g);
    for (const [rg, k] of [["new", "New"], ["old", "Old"]]) {
      const w = itc(g, rg), sep = t["sep" + k];
      // already in check 1 (annual tax), and here: the by-design TDS on each employer's own pay is never more than the true tax
      check("two employers: TDS each alone ≤ true tax|" + rg + "|" + inr(g) + "|two-employers-tax-calculator/", sep <= w, "each employer alone: " + inr(sep) + ", one salary of " + inr(g) + ": " + inr(w));
      check("two employers: job change|" + rg + "|" + inr(g) + "|pro-monthly-tax-plan/", p["job" + k] === w && p["jobSum" + k] === w,
        "previous employer " + inr(Math.round(g * SPLIT)) + " + 6 months of the new one: tax " + inr(p["job" + k]) + ", TDS adds to " + inr(p["jobSum" + k]) + ", one salary " + inr(w));
    }
  }

  // ---- 6. blank and zero inputs
  for (const [rel, o] of Object.entries(blanks)) {
    check("no NaN or −₹0|blank|" + rel, !o.blank, rel + " with every box blank: " + o.blank);
    check("no NaN or −₹0|zero|" + rel, !o.zero, rel + " with 0 in every box: " + o.zero);
    check("no NaN or −₹0|nil-tax salary|" + rel, !o.nil, rel + " with " + inr(nil) + " of salary and every other box blank: " + o.nil);
    if (!/tds-rest/.test(rel)) check("a result for the nil-tax salary|" + rel, o.shown && !/^\s*$/.test(o.shown), rel + ": no headline with " + inr(nil) + " typed in");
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
      else console.log("FIXED? " + r.key.replace(/\|/g, " / ") + "\n     " + fx + "\n     It passes now: remove its FIXME entry in tests/tds_salary_crosscheck.js.");
    } else if (!r.ok) { fails++; console.log("FAIL " + r.key.replace(/\|/g, " / ") + ": " + r.detail); }
  }
  Object.keys(FIXME).filter((k) => !seen.has(k)).forEach((k) => console.log("FIXME entry matches no check (remove it): " + k));
  if (process.argv.includes("-v")) {
    console.log("\nHeadline with " + inr(nil) + " of salary typed in:\n  " + Object.entries(blanks).map(([r, o]) => r + ": " + o.shown.replace(/\s+/g, " ")).join("\n  "));
    console.log("\nAnnual tax new/old (nil-tax salary " + inr(nil) + " new, " + inr(oldNil) + " old):\n  " + table.join("\n  "));
  }
  const pages = Object.keys(got).length + 2;   // + tds-rest-of-year and the reference
  console.log(`TDS and salary cross-check: ${pages} pages, ${GS.length} salaries; ${results.length} checks, ${fails} failed, ${skipped} known-bug checks skipped (FIXME above)`);
  process.exit(fails ? 1 : 0);
})();
