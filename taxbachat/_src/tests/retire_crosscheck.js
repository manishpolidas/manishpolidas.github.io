// The same exit pay gives the same tax-free part and the same tax on every page that works it out, tax year 2026-27.
//   Gratuity           gratuity-calculator (the reference: it counts service from dates), full-and-final-settlement-calculator,
//                      pro-life-events-plan (its "Leaving a job" event, TB.pro.events) and pro-retirement-plan (its exit
//                      table, TB.pro.retire): employer covered by the gratuity law, and not covered, at 4.9, 5, 5.5 and 20
//                      years, and at the ₹20 lakh ceiling (read from leave-gratuity.js, CEIL).
//   Leave encashment   leave-encashment-calculator (the reference), full-and-final-settlement-calculator,
//                      pro-life-events-plan and pro-retirement-plan: at the 10-month limit, at the ₹25 lakh career limit
//                      (read from leave-encash.js, CAP), either side of each, and at the 30-days-a-year entitlement limit.
//   Notice pay         full-and-final-settlement-calculator: notice pay received is taxed in full, as a bonus is; a notice
//                      shortfall netted from the settlement cuts the tax by what pro-life-events-plan's job-switch note says.
//   Total tax (F&F)    salary + gratuity + leave encashment at ₹8 lakh, ₹15 lakh and ₹50 lakh of salary, new and old
//                      regime: full-and-final-settlement-calculator, pro-life-events-plan, and TB.tax.compute on the
//                      salary plus the taxable parts from gratuity-calculator and leave-encashment-calculator. The extra
//                      tax gratuity-calculator and leave-encashment-calculator show is the F&F total with that item less
//                      the F&F total without it.
//   Commuted pension   family-pension-tax-calculator and pro-retirement-plan: the tax-free share (a third with gratuity,
//                      half without) for the same lump sum and share commuted.
//   Sweep              every page above over service 0 to 40 years, low to very high pay, small and huge payments, earlier
//                      tax-free use beyond the career limits, and big notice shortfalls: no tax-free part, taxable part or
//                      tax below zero, and tax-free never more than what was paid.
// By design, not checked:
//   - full-and-final-settlement-calculator and pro-retirement-plan have no "not covered by the gratuity law" choice: they
//     use 15/26 of basic for every private employer. They get the covered cases only.
//   - pro-life-events-plan asks for "Years of service counted for gratuity" (its hint: a part year over six months counts
//     as a full year), so it is given the counted years, not the raw service. The other pages take raw service.
//   - pro-life-events-plan does not work the 30-days-a-year leave limit (its note says so and links the calculators), so
//     it gets no entitlement-limit leave case.
//   - pro-retirement-plan works the tax on exit pay in the retirement year, on pension income only and in the cheaper
//     regime, so it is not in the F&F total-tax comparison. It is given age 59, retirement at 60 (one year to go, pay rise
//     0) and service so far = service at exit − 1.
//   - pro-life-events-plan takes leave encashment as an amount received, so it is given days ÷ 30 × monthly basic.
//   - care-fpen (family-pension-tax-calculator) has no gratuity or leave encashment, only commuted pension.
//   - ask-core (the Ask page) and ret-core (the return routes) compute none of these: Ask links to the calculators.
// Known bugs are reported as SKIP with a FIXME and don't fail the run (pattern of tests/regime_crosscheck.js); once fixed,
// the test says so and the FIXME entry should be removed.
//   node taxbachat/_src/tests/retire_crosscheck.js [-v]      (build first)
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");

const TODAY = new Date("2026-12-18T12:00:00+05:30");   // tax year 2026-27, whatever the real clock or TB_TODAY says
const SRC = path.join(__dirname, "..", "static", "t");
const lit = (file, re) => {
  const m = re.exec(fs.readFileSync(path.join(SRC, file), "utf8"));
  if (!m) throw new Error("can't read the limit " + re + " from " + file);
  return +m[1];
};
// Limits as the site's own code has them
const GRAT_CAP = lit("leave-gratuity.js", /\bCEIL\s*=\s*(\d+)/);
const LEAVE_CAP = lit("leave-encash.js", /\bCAP\s*=\s*(\d+)/);
const CAPS_ELSEWHERE = {   // the same limits typed into the other pages' code; each must equal the reference
  "pro-retire.js GRAT_CAP": lit("pro-retire.js", /\bGRAT_CAP\s*=\s*(\d+)/),
  "pro-retire.js LEAVE_CAP": lit("pro-retire.js", /\bLEAVE_CAP\s*=\s*(\d+)/),
  "leave-fnf.js gratuity": lit("leave-fnf.js", /Math\.min\(grat,\s*(\d+)/),
  "leave-fnf.js leave": lit("leave-fnf.js", /Math\.min\(leaveAmt,\s*(\d+)/),
  "pro-events.js gratuity": lit("pro-events.js", /Math\.min\(([\de.]+),\s*gCap/),
  "pro-events.js leave": lit("pro-events.js", /Math\.min\(o\.evLeaveLeave,\s*([\de.]+)/)
};

// Known bugs: check key -> note. The check still runs; a pass prints "FIXED?" so the entry can go.
const FIXME = {
  "gratuity|covered 4.9 years, basic ₹50,000|full-and-final-settlement-calculator/": "FIXME: the F&F calculator multiplies by the years as typed (4.9). Its own hint says a part year over six months counts as a full year, so 4 years 10 months should count as 5, as on gratuity-calculator: 15/26 × ₹50,000 × 4.9 = ₹1,41,346 tax-free against ₹1,44,231",
  "gratuity|covered 5.5 years, basic ₹50,000|full-and-final-settlement-calculator/": "FIXME: the F&F calculator multiplies by 5.5 years as typed. A part year of exactly six months does not count (only more than six does), so the law counts 5 years: ₹1,58,654 tax-free against ₹1,44,231 on gratuity-calculator",
  "gratuity|covered 4.9 years, basic ₹50,000|pro-retirement-plan/": "FIXME: the retirement plan counts completed years only (Math.floor), so 4 years 10 months is 4 years: ₹1,15,385 tax-free against ₹1,44,231 on gratuity-calculator (5 years: a part year over six months counts for a covered employer)",
  "gratuity|not covered 4.9 years, basic ₹50,000|pro-life-events-plan/": "FIXME: for an employer not covered by the gratuity law, the tax-free formula counts completed years only (4), but pro-life-events-plan's years field says to round a part year over six months up (5): ½ × ₹50,000 × 5 = ₹1,25,000 against ₹1,00,000 on gratuity-calculator",
  "leave|L5 entitlement: 5 years, 240 days at credit|full-and-final-settlement-calculator/": "FIXME: the F&F calculator does not apply the limit of 30 days of leave for each year of service (it has the years field). 5 years entitle at most 150 days: ₹2,50,000 tax-free on leave-encashment-calculator and pro-retirement-plan, ₹4,00,000 on the F&F calculator (all 240 days)",
  "commuted pension|no share commuted typed, no gratuity|pro-retirement-plan/": "FIXME: with a commuted lump sum but no share commuted typed, pro-retirement-plan makes the whole ₹6,00,000 taxable (exempt 0); family-pension-tax-calculator takes a blank share as 100% and exempts half, ₹3,00,000. One of them should change: ask for the share, or read blank the same way"
};

const inr = (n) => (n < 0 ? "−₹" : "₹") + Math.abs(Math.round(Number(n))).toLocaleString("en-IN");
const LEFT = "2026-11-30";
// Service at exit: dates for gratuity-calculator, raw years for the pages that take a number, and the years the law
// counts for a covered employer (a part year over six months counts) and for one not covered (completed years).
const SERVICE = [
  { y: "4.9", joined: "2022-01-07", dec: 4.9, cnt: 5, done: 4 },    // 4 years 10 months 24 days
  { y: "5", joined: "2021-12-01", dec: 5, cnt: 5, done: 5 },
  { y: "5.5", joined: "2021-06-01", dec: 5.5, cnt: 5, done: 5 },    // 5 years 6 months exactly: six months don't count
  { y: "20", joined: "2006-12-01", dec: 20, cnt: 20, done: 20 }
];
const GRAT = [];
for (const s of SERVICE) for (const cov of [true, false]) GRAT.push({ ...s, cov, basic: 50000 });
// at the ceiling: covered 15/26 × 2,00,000 × 20 = 23,07,692 → the cap; not covered ½ × 2,00,000 × 20 = exactly the cap
for (const basic of [200000, 250000]) for (const cov of [true, false]) GRAT.push({ ...SERVICE[3], cov, basic, atCap: true });
GRAT.forEach((c) => { c.id = (c.cov ? "covered " : "not covered ") + c.y + " years, basic " + inr(c.basic); c.recv = 3000000; });

const LEAVE = [
  { id: "L1 10-month limit: 400 days at credit", avg: 50000, years: 20, days: 400 },
  { id: "L2 exactly 10 months: 300 days", avg: 50000, years: 20, days: 300 },
  { id: "L3 just under 10 months: 299 days", avg: 50000, years: 20, days: 299 },
  { id: "L4 career limit: 10 months of ₹3 lakh", avg: 300000, years: 30, days: 300 },
  { id: "L4b exactly the career limit: 10 months of ₹2.5 lakh", avg: 250000, years: 30, days: 300 },
  { id: "L5 entitlement: 5 years, 240 days at credit", avg: 50000, years: 5, days: 240, entitle: true }
];
LEAVE.forEach((c) => { c.cash = c.days / 30 * c.avg; });

// F&F: 10 years' service, basic ₹80,000 a month; gratuity paid ₹2 lakh over the 15/26 formula; 360 days of leave
const FNF_B = 80000, FNF_YRS = 10, FNF_GRAT = Math.round(15 / 26 * FNF_B * FNF_YRS) + 200000, FNF_DAYS = 360;
const INCOMES = [800000, 1500000, 5000000];

// ---- per-page runners, run in the page
const RUN = {
  grat: (cases) => {
    const C = TB.calc["gratuity-calculator"], F = document.getElementById("tf");
    return cases.map((c) => {
      const v = TB.T.read(F);
      Object.assign(v, { sector: c.cov === false ? "not" : "cov", how: "norm", joined: c.joined, left: c.left, basic: c.basic, da: 0, total: 0, rule50: false,
        avg10: 0, recv: c.recv || 0, prior: c.prior || 0, sal: c.sal || 0, regime: c.regime || "new", age: 35, oth: 0, ded: 0 });
      const r = C(v);
      return r.empty ? { empty: r.emptySub } : r.n;
    });
  },
  leave: (cases) => {
    const C = TB.calc["leave-encashment-calculator"], F = document.getElementById("tf");
    return cases.map((c) => {
      const v = TB.T.read(F);
      Object.assign(v, { when: "leave", sector: "pvt", avg: c.avg, years: c.years, credit: c.days, perYear: c.perYear || 30, availed: c.availed || 0,
        recv: c.recv || 0, prior: c.prior || 0, sal: c.sal || 0, regime: c.regime || "new", age: 35, oth: 0, ded: 0 });
      const r = C(v);
      return r.empty ? { empty: r.emptySub } : r.n;
    });
  },
  fnf: (cases) => {
    const C = TB.calc["full-and-final-settlement-calculator"], F = document.getElementById("tf");
    return cases.map((c) => {
      const v = TB.T.read(F);
      Object.assign(v, { emp: "pvt", lastday: "", gross: c.gross || c.basic * 2, basic: c.basic, dpaid: c.dpaid || 0, dmonth: 30, years: c.years || 0,
        leaveD: c.leaveD || 0, leaveRate: 0, grat: c.grat || 0, bonus: c.bonus || 0, npay: c.npay || 0, sep: "none", sepAmt: 0,
        nreq: c.nreq || 0, nserved: c.nserved || 0, nbasis: c.nbasis || "basic", claw: c.claw || 0, pf: 0, pt: 0, tds: 0,
        sal: c.sal || 0, regime: c.regime || "new", age: 35, oth: 0, ded: 0 });
      const r = C(v);
      return r.empty ? { empty: r.emptySub } : r.n;
    });
  },
  // pro-life-events-plan, "Leaving a job": salary = CTC (no employer PF or gratuity inside it), whole year paid
  events: (cases) => cases.map((c) => {
    const x = TB.pro.events({ ctc: c.sal || 1500000, basic: (c.sal || 1500000) / 2, hra: 0, epfEr: 0, epf: 0, regime: c.regime || "new", age: 35,
      evLeave: true, evLeaveMonths: c.months == null ? 12 : c.months, evLeaveYears: c.years || 0, evLeaveBasic: c.basic || 0, evLeaveCovered: c.cov !== false,
      evLeaveGrat: c.grat || 0, evLeaveLeave: c.leave || 0 }, "2026-27");
    if (x.empty) return { empty: true };
    const d = x.events.filter((e) => e.id === "leave")[0], s = d.steps;
    return { gEx: s[1][2], gTax: s[2][2], lEx: s[3][2], lTax: s[4][2], after: d.after };
  }),
  // pro-life-events-plan, "Job switch": the tax a netted notice recovery saves, from its note
  eventsNotice: (cases) => cases.map((c) => {
    const x = TB.pro.events({ ctc: c.sal, basic: c.sal / 2, hra: 0, epfEr: 0, epf: 0, regime: c.regime, age: 35, evJob: true, evJobMonths: 6, evJobNotice: c.notice }, "2026-27");
    const d = x.events.filter((e) => e.id === "job")[0], m = /could cut about ₹([\d,]+)/.exec((d.notes || []).join(" "));
    return { cut: m ? +m[1].replace(/,/g, "") : null, after: d.after };
  }),
  // pro-retirement-plan's exit table: age 59, retiring at 60, so the pay and basic at exit are today's
  retire: (cases) => cases.map((c) => {
    const x = TB.pro.retire({ age: 59, retAge: 60, basic: (c.basic || 0) * 12, retService: Math.max(0, (c.years || 0) - 1), retGrat: c.grat == null ? "" : c.grat,
      retLeaveDays: c.days || 0, retCommuteLump: c.comm || 0, retCommutePct: c.pct == null ? "" : c.pct, payRise: 0 }, "2026-27");
    return x.empty ? { empty: true } : x.exit;
  }),
  fpen: (cases) => {
    const C = TB.calc["family-pension-tax-calculator"], F = document.getElementById("tf");
    return cases.map((c) => {
      const v = TB.T.read(F);
      Object.assign(v, { kind: "fam", fp: 0, oth: 0, age: 62, ded: 0, ctype: c.grat ? "grat" : "nogr", comm: c.comm, cpct: c.pct || 0 });
      const r = C(v);
      return r.empty ? { empty: r.emptySub } : r.n;
    });
  },
  // the site's own tax on a salary
  tax: (cases) => cases.map((c) => TB.tax.compute({ regime: c.regime, age: 35, salary: c.salary, other: 0 }).total)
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
    return (pages[rel] = p);
  };
  const PAGE = { grat: "gratuity-calculator/", leave: "leave-encashment-calculator/", fnf: "full-and-final-settlement-calculator/",
    events: "pro-life-events-plan/", eventsNotice: "pro-life-events-plan/", retire: "pro-retirement-plan/", fpen: "family-pension-tax-calculator/",
    tax: "gratuity-calculator/" };
  const run = async (k, cases) => (await open(PAGE[k])).evaluate(`(${RUN[k]})(${JSON.stringify(cases)})`);
  const results = [];
  const check = (key, ok, detail) => results.push({ key, ok: !!ok, detail });
  const near = (a, b) => typeof a === "number" && typeof b === "number" && Math.abs(a - b) <= 1;
  const log = [];

  // ---- 0. the limits typed into other pages' code are the reference limits
  for (const [k, x] of Object.entries(CAPS_ELSEWHERE)) {
    const want = /GRAT|gratuity/.test(k) ? GRAT_CAP : LEAVE_CAP;
    check("limit in code|" + k, x === want, k + " is " + inr(x) + ", the reference is " + inr(want));
  }

  // ---- 1. gratuity: tax-free part for the same service, pay and amount paid
  {
    const ref = await run("grat", GRAT.map((c) => ({ ...c, left: LEFT })));
    const fnf = await run("fnf", GRAT.map((c) => ({ basic: c.basic, years: c.dec, grat: c.recv })));
    const ev = await run("events", GRAT.map((c) => ({ basic: c.basic, years: c.cov ? c.cnt : c.cnt, cov: c.cov, grat: c.recv })));
    const rt = await run("retire", GRAT.map((c) => ({ basic: c.basic, years: c.dec, grat: c.recv })));
    GRAT.forEach((c, i) => {
      const want = ref[i].exempt;
      // the law, from the site's own cap: covered 15/26 × basic × counted years, not covered ½ × basic × completed years
      const law = Math.round(Math.min(GRAT_CAP, c.cov ? 15 / 26 * c.basic * c.cnt : 0.5 * c.basic * c.done, c.recv));
      check("gratuity law|" + c.id, near(want, law), "gratuity-calculator says " + inr(want) + " tax-free, the rule gives " + inr(law));
      if (c.atCap) check("gratuity at the cap|" + c.id, want === GRAT_CAP, "tax-free " + inr(want) + ", the cap is " + inr(GRAT_CAP));
      const line = [c.id + ": gratuity-calculator " + inr(want)];
      const cmp = (rel, got) => {
        line.push(rel.replace(/\/$/, "") + " " + inr(got));
        check("gratuity|" + c.id + "|" + rel, near(got, want), rel + " says " + inr(got) + " tax-free, gratuity-calculator says " + inr(want));
      };
      if (c.cov) { cmp("full-and-final-settlement-calculator/", fnf[i].gratEx); cmp("pro-retirement-plan/", rt[i].grat.exempt); }
      cmp("pro-life-events-plan/", ev[i].gEx);
      // taxable = paid − tax-free on each page
      check("gratuity taxable|" + c.id, ref[i].taxable === c.recv - want && near(ev[i].gTax, c.recv - ev[i].gEx) && near(rt[i].grat.taxable, c.recv - rt[i].grat.exempt),
        "taxable parts: gratuity-calculator " + inr(ref[i].taxable) + ", pro-life-events-plan " + inr(ev[i].gTax) + ", pro-retirement-plan " + inr(rt[i].grat.taxable));
      log.push(line.join(", "));
    });
  }

  // ---- 2. leave encashment
  {
    const ref = await run("leave", LEAVE);
    const fnf = await run("fnf", LEAVE.map((c) => ({ basic: c.avg, years: c.years, leaveD: c.days })));
    const ev = await run("events", LEAVE.map((c) => ({ basic: c.avg, years: c.years, leave: c.cash })));
    const rt = await run("retire", LEAVE.map((c) => ({ basic: c.avg, years: c.years, days: c.days })));
    LEAVE.forEach((c, i) => {
      const want = ref[i].exempt;
      const law = Math.round(Math.min(c.cash, LEAVE_CAP, 10 * c.avg, Math.min(c.days, 30 * c.years) / 30 * c.avg));
      check("leave law|" + c.id, near(want, law), "leave-encashment-calculator says " + inr(want) + " tax-free, the rule gives " + inr(law));
      if (/career limit/.test(c.id)) check("leave at the cap|" + c.id, want === LEAVE_CAP, "tax-free " + inr(want) + ", the cap is " + inr(LEAVE_CAP));
      const line = [c.id + ": leave-encashment-calculator " + inr(want)];
      const cmp = (rel, got) => {
        line.push(rel.replace(/\/$/, "") + " " + inr(got));
        check("leave|" + c.id + "|" + rel, near(got, want), rel + " says " + inr(got) + " tax-free, leave-encashment-calculator says " + inr(want));
      };
      cmp("full-and-final-settlement-calculator/", fnf[i].leaveEx);
      cmp("pro-retirement-plan/", rt[i].leave.exempt);
      if (!c.entitle) cmp("pro-life-events-plan/", ev[i].lEx);
      log.push(line.join(", "));
    });
  }

  // ---- 3. F&F total tax: salary + gratuity + leave encashment
  {
    const cases = [];
    for (const sal of INCOMES) for (const regime of ["new", "old"]) cases.push({ sal, regime });
    const g = await run("grat", cases.map((c) => ({ joined: "2016-12-01", left: LEFT, basic: FNF_B, recv: FNF_GRAT, sal: c.sal, regime: c.regime })));
    const l = await run("leave", cases.map((c) => ({ avg: FNF_B, years: FNF_YRS, days: FNF_DAYS, sal: c.sal, regime: c.regime })));
    const fnfIn = (c, o) => Object.assign({ basic: FNF_B, years: FNF_YRS, sal: c.sal, regime: c.regime }, o);
    const fAll = await run("fnf", cases.map((c) => fnfIn(c, { grat: FNF_GRAT, leaveD: FNF_DAYS })));
    const fG = await run("fnf", cases.map((c) => fnfIn(c, { grat: FNF_GRAT })));
    const fL = await run("fnf", cases.map((c) => fnfIn(c, { leaveD: FNF_DAYS })));
    const f0 = await run("fnf", cases.map((c) => fnfIn(c, {})));
    const ev = await run("events", cases.map((c) => ({ sal: c.sal, regime: c.regime, basic: FNF_B, years: FNF_YRS, grat: FNF_GRAT, leave: FNF_DAYS / 30 * FNF_B })));
    const ref = await run("tax", cases.map((c, i) => ({ regime: c.regime, salary: c.sal + g[i].taxable + l[i].taxable })));
    cases.forEach((c, i) => {
      const id = inr(c.sal) + " salary, " + c.regime + " regime";
      log.push("F&F " + id + ": TB.tax.compute(salary + taxable parts) " + inr(ref[i]) + ", full-and-final " + inr(fAll[i].tds) + ", pro-life-events-plan " + inr(ev[i].after) +
        "  (taxable: gratuity " + inr(g[i].taxable) + ", leave " + inr(l[i].taxable) + ")");
      check("F&F tax|" + id + "|full-and-final-settlement-calculator/", near(fAll[i].tds, ref[i]), "full-and-final says " + inr(fAll[i].tds) + ", the tax on salary plus the taxable parts is " + inr(ref[i]));
      check("F&F tax|" + id + "|pro-life-events-plan/", near(ev[i].after, ref[i]), "pro-life-events-plan says " + inr(ev[i].after) + ", the tax on salary plus the taxable parts is " + inr(ref[i]));
      check("extra tax|" + id + "|gratuity-calculator/", near(g[i].tax, fG[i].tds - f0[i].tds), "gratuity-calculator's extra tax " + inr(g[i].tax) + ", full-and-final with and without the gratuity differ by " + inr(fG[i].tds - f0[i].tds));
      check("extra tax|" + id + "|leave-encashment-calculator/", near(l[i].tax, fL[i].tds - f0[i].tds), "leave-encashment-calculator's extra tax " + inr(l[i].tax) + ", full-and-final with and without the leave differ by " + inr(fL[i].tds - f0[i].tds));
    });
  }

  // ---- 4. notice pay: paid in place of notice is taxed in full; a shortfall netted from the settlement cuts the tax
  {
    const cases = [];
    for (const sal of INCOMES) for (const regime of ["new", "old"]) cases.push({ sal, regime });
    const P = 120000, N = 60000;   // notice pay received; shortfall of 30 days on ₹60,000 basic a month
    const fBonus = await run("fnf", cases.map((c) => ({ basic: 60000, sal: c.sal, regime: c.regime, bonus: P })));
    const fNpay = await run("fnf", cases.map((c) => ({ basic: 60000, sal: c.sal, regime: c.regime, npay: P })));
    const fNet = await run("fnf", cases.map((c) => ({ basic: 60000, sal: c.sal - P, regime: c.regime, bonus: P, nreq: 60, nserved: 30 })));
    const fFull = await run("fnf", cases.map((c) => ({ basic: 60000, sal: c.sal - P, regime: c.regime, bonus: P })));
    const ref = await run("tax", cases.map((c) => ({ regime: c.regime, salary: c.sal + P })));
    const ev = await run("eventsNotice", cases.map((c) => ({ sal: c.sal, regime: c.regime, notice: N })));
    cases.forEach((c, i) => {
      const id = inr(c.sal) + " salary, " + c.regime + " regime";
      check("notice pay taxed in full|" + id, fNpay[i].tds === fBonus[i].tds && near(fNpay[i].tds, ref[i]),
        "notice pay " + inr(P) + ": tax " + inr(fNpay[i].tds) + "; the same as a bonus " + inr(fBonus[i].tds) + "; tax on salary + it " + inr(ref[i]));
      check("notice recovery|" + id + "|full-and-final-settlement-calculator/", fNet[i].noticeRec === N, "shortfall recovered " + inr(fNet[i].noticeRec) + ", wanted " + inr(N));
      const cut = fFull[i].tds - fNet[i].tds;
      check("notice recovery cuts tax|" + id + "|pro-life-events-plan/", ev[i].cut === null ? cut === 0 : near(ev[i].cut, cut),
        "pro-life-events-plan says netting " + inr(N) + " cuts about " + (ev[i].cut == null ? "nothing" : inr(ev[i].cut)) + ", full-and-final's tax falls by " + inr(cut));
      log.push("Notice " + id + ": recovery of " + inr(N) + " cuts tax by " + inr(cut) + " (full-and-final), " + (ev[i].cut == null ? "-" : inr(ev[i].cut)) + " (pro-life-events-plan)");
    });
  }

  // ---- 5. commuted pension: tax-free share
  {
    const cases = [
      { id: "a third commuted, with gratuity", comm: 600000, pct: 33, grat: true },
      { id: "half commuted, with gratuity", comm: 600000, pct: 50, grat: true },
      { id: "half commuted, no gratuity", comm: 600000, pct: 50, grat: false },
      { id: "all commuted, no gratuity", comm: 600000, pct: 100, grat: false },
      { id: "no share commuted typed, no gratuity", comm: 600000, pct: null, grat: false }
    ];
    const fp = await run("fpen", cases);
    const rt = await run("retire", cases.map((c) => ({ years: 3, grat: c.grat ? 500000 : 0, comm: c.comm, pct: c.pct })));
    cases.forEach((c, i) => {
      check("commuted pension|" + c.id + "|pro-retirement-plan/", near(rt[i].commute.exempt, fp[i].commEx),
        "pro-retirement-plan exempts " + inr(rt[i].commute.exempt) + ", family-pension-tax-calculator " + inr(fp[i].commEx));
      log.push("Commuted " + c.id + ": family-pension-tax-calculator " + inr(fp[i].commEx) + ", pro-retirement-plan " + inr(rt[i].commute.exempt));
    });
  }

  // ---- 6. sweep: nothing below zero, tax-free never above what was paid
  {
    const bad = {};
    const flag = (rel, ok, what) => { if (!ok) (bad[rel] = bad[rel] || []).push(what); };
    const yrs = []; for (let y = 0; y <= 40; y += 0.5) yrs.push(y);
    const pays = [10000, 80000, 300000, 1500000];
    const big = 30000000;
    // gratuity-calculator: service from dates in steps of six months, covered and not, paid blank / small / huge, earlier use past the cap
    const gc = [];
    for (const y of yrs) for (const basic of pays) for (const cov of [true, false]) for (const recv of [0, 50000, big]) for (const prior of [0, 2 * GRAT_CAP]) {
      const d = new Date(Date.UTC(2026, 11, 1)); d.setUTCMonth(d.getUTCMonth() - Math.round(y * 12));
      gc.push({ joined: d.toISOString().slice(0, 10), left: LEFT, basic, cov, recv, prior, sal: 2000000, regime: prior ? "old" : "new", tag: y + "y " + basic + " " + cov + " " + recv + " " + prior });
    }
    (await run("grat", gc)).forEach((n, i) => {
      if (n.empty) return;
      flag("gratuity-calculator/", n.exempt >= 0 && n.taxable >= 0 && n.tax >= 0 && n.exempt <= n.gratuity && n.taxable === n.gratuity - n.exempt, gc[i].tag + " → " + JSON.stringify(n));
    });
    const lc = [];
    for (const y of yrs) for (const avg of pays) for (const days of [1, 300, 900]) for (const availed of [0, 5000]) for (const prior of [0, 2 * LEAVE_CAP])
      lc.push({ avg, years: y || 0.5, days, availed, prior, sal: 2000000, tag: y + "y " + avg + " " + days + "d " + availed + " " + prior });
    (await run("leave", lc)).forEach((n, i) => {
      if (n.empty) return;
      flag("leave-encashment-calculator/", n.exempt >= 0 && n.taxable >= 0 && n.tax >= 0 && n.exempt <= n.recv + 1, lc[i].tag + " → " + JSON.stringify(n));
    });
    const fc = [];
    for (const y of yrs) for (const basic of pays) for (const grat of [0, big]) for (const leaveD of [0, 900]) for (const short of [0, 90])
      fc.push({ basic, gross: basic * 2, years: y, grat, leaveD, nreq: short, nserved: 0, nbasis: "gross", claw: short ? 500000 : 0, sal: short ? 0 : 1500000,
        tag: y + "y " + basic + " grat " + grat + " leave " + leaveD + " short " + short });
    (await run("fnf", fc)).forEach((n, i) => {
      if (n.empty) return;
      flag("full-and-final-settlement-calculator/", n.taxable >= 0 && n.tds >= 0 && n.leaveEx >= 0 && n.gratEx >= 0 && n.leaveEx <= n.leaveAmt + 1 && n.gratEx <= fc[i].grat, fc[i].tag + " → " + JSON.stringify(n));
    });
    const ec = [];
    for (const y of yrs) for (const basic of pays) for (const cov of [true, false]) for (const months of [0, 6, 12])
      ec.push({ sal: 1500000, basic, years: y, cov, months, grat: y % 2 ? big : 50000, leave: y % 2 ? 50000 : big, tag: y + "y " + basic + " " + cov + " " + months + "m" });
    (await run("events", ec)).forEach((n, i) => {
      flag("pro-life-events-plan/", [n.gEx, n.gTax, n.lEx, n.lTax, n.after].every((x) => x >= 0) && n.gEx <= ec[i].grat && n.lEx <= ec[i].leave, ec[i].tag + " → " + JSON.stringify(n));
    });
    const rc = [];
    for (const y of yrs) for (const basic of pays) for (const grat of [null, 0, big]) for (const days of [0, 900])
      rc.push({ basic, years: y, grat, days, comm: grat === big ? 1000000 : 0, pct: grat === big ? 20 : null, tag: y + "y " + basic + " grat " + grat + " " + days + "d" });
    (await run("retire", rc)).forEach((x, i) => {
      if (x.empty) return;
      const ok = [x.grat.exempt, x.grat.taxable, x.leave.exempt, x.leave.taxable, x.commute.exempt, x.commute.taxable, x.tax.lumpExtra].every((v) => v >= 0) &&
        x.grat.exempt <= x.grat.received && x.leave.exempt <= x.leave.cash && x.commute.exempt <= x.commute.lump;
      flag("pro-retirement-plan/", ok, rc[i].tag + " → " + JSON.stringify({ grat: x.grat, leave: x.leave, commute: x.commute, lumpExtra: x.tax.lumpExtra }));
    });
    const counts = { "gratuity-calculator/": gc.length, "leave-encashment-calculator/": lc.length, "full-and-final-settlement-calculator/": fc.length,
      "pro-life-events-plan/": ec.length, "pro-retirement-plan/": rc.length };
    for (const [rel, n] of Object.entries(counts)) {
      const b = bad[rel] || [];
      check("sweep: nothing negative|" + rel, !b.length, rel + ": " + b.length + " of " + n + " cases, first " + b.slice(0, 2).join("; "));
      log.push("Sweep " + rel + ": " + n + " cases");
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
      else console.log("FIXED? " + r.key.replace(/\|/g, " / ") + "\n     " + fx + "\n     It passes now: remove its FIXME entry in tests/retire_crosscheck.js.");
    } else if (!r.ok) { fails++; console.log("FAIL " + r.key.replace(/\|/g, " / ") + ": " + r.detail); }
  }
  Object.keys(FIXME).filter((k) => !seen.has(k)).forEach((k) => console.log("FIXME entry matches no check (remove it): " + k));
  if (process.argv.includes("-v")) console.log("\nCap read from the code: gratuity " + inr(GRAT_CAP) + ", leave encashment " + inr(LEAVE_CAP) + "\n  " + log.join("\n  "));
  console.log(`retire cross-check: 7 pages, ${GRAT.length} gratuity cases, ${LEAVE.length} leave cases, ${INCOMES.length} incomes × 2 regimes for F&F and notice pay; ` +
    `${results.length} checks, ${fails} failed, ${skipped} known-bug checks skipped (FIXME above)`);
  process.exit(fails ? 1 : 0);
})();
