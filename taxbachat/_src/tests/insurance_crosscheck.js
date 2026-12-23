// Health and life insurance give the same answer on every page that works them out, tax year 2026-27.
// tests/deduction_crosscheck.js already compares the plain 80D caps (self, parents, senior self, senior parents) across
// the salary planners, and tests/senior_crosscheck.js the 80D caps at the age edges; this covers what they don't:
//   80D (section 126)  health-insurance-80d-calculator (the reference reading), deduction-checker, income-tax-calculator,
//                      parents-tax-planner, senior-citizen-tax-calculator (80D typed into its "other deductions"),
//                      health-insurance-cover-calculator and Ask: the ₹5,000 preventive check-up as one aggregate inside
//                      both limits, medical bills of an uninsured senior, a multi-year premium, the tax saved, and the
//                      cash rule (premiums not in cash, check-ups in any mode) in each page's words and the break pages
//   Life insurance     life-insurance-maturity-tax-calculator and life-insurance-cover-calculator against the Act's
//   (old 10(10D))      table, by date of issue (premium-to-sum-assured 20% / 10% / 15% special, ₹2.5 lakh ULIP from
//                      1 February 2021, ₹5 lakh other policies from 1 April 2023); 2% TDS over ₹1 lakh; the figures in
//                      the Ask answer and the life-insurance-maturity and ulip-maturity break pages
//   Blank and zero     health-insurance-80d-calculator, health-insurance-cover-calculator, life-insurance-cover-calculator,
//                      life-insurance-maturity-tax-calculator, parents-tax-planner and Ask: no NaN, Infinity, undefined
//                      or −₹0 on the page, and no script error
// Figures: the 80D limits are read from the site (TB.tax.L.d80, .d80Senior, .checkup and TB.adv.LIM on deduction-checker)
// and checked against ACT below, which holds them as the Income-tax Act, 2025 states them (Gazette of India
// Extraordinary, Part II Section 1, page in brackets). The life insurance limits are not in TB.tax.L: LIFE below holds
// Schedule II, Table Sl. No. 2 as printed, and the two calculators are checked against it.
// By design, not checked:
//   - income-tax-calculator and deduction-checker take your own age for the "you and family" limit, not your spouse's;
//     cases with only a senior spouse are compared on health-insurance-80d-calculator alone (see FIXME).
//   - income-tax-calculator has one field each for you and for your parents: it gets the cases with premiums only (a
//     check-up that fits in its own group is typed into the same field).
//   - senior-citizen-tax-calculator has no 80D of its own: its "other old-regime deductions" field takes the 80D the
//     Act allows, and its old-regime tax is compared with the 80D page's.
//   - the health-cover page counts premiums only (no check-ups or bills).
// Known disagreements are reported as SKIP with a FIXME and don't fail the run (pattern of tests/regime_crosscheck.js);
// once fixed, the test says so and the FIXME entry should be removed.
//   node taxbachat/_src/tests/insurance_crosscheck.js [-v]      (build first)
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");

const SITE = path.join(__dirname, "..", "..");
const TODAY = new Date("2026-12-23T12:00:00+05:30");   // tax year 2026-27, whatever the real clock or TB_TODAY says
const SAL = 1500000;   // gross salary in the cases: old regime, 30% slab after the deductions

// Section 126 of the Income-tax Act, 2025 (read in the Gazette text, 23 Dec 2026).
const ACT = {
  self: { v: 25000, at: "126(2)(a), p. 161: “… health check-up of the assessee or his family, up to ₹25000 in aggregate”" },
  parents: { v: 25000, at: "126(2)(b), p. 161: “… for the parent or parents of the assessee, up to ₹25000 in aggregate”" },
  bills: { v: 50000, at: "126(2)(c), (d), p. 161: “medical expenditure … up to ₹50000 in aggregate”" },
  checkup: { v: 5000, at: "126(3), p. 161: “… preventive health check-up, shall be allowed up to ₹ 5000 in aggregate”" },
  group: { v: 50000, at: "126(4), p. 162: “shall not exceed ₹ 50000 in aggregate of the sum specified under sub-section (2)(a) and (c) or … (2)(b) and (d)”" },
  senior: { v: 50000, at: "126(8)(a), p. 162: “such person is a senior citizen, … substituted with ₹50000 for ₹25000”" }
};
// Schedule II, Table Sl. No. 2, column C (Gazette pp. 498-499), by date of issue. pct = premium-to-sum-assured limit,
// sp = the limit for a "special policy" (disability or specified illness, Note 1(e)), cap = aggregate yearly premium.
const LIFE = [
  { from: "0000-01-01", to: "2003-03-31", pct: null, sp: null, ulipCap: null, tradCap: null },   // not in the table: no condition
  { from: "2003-04-01", to: "2012-03-31", pct: 0.20, sp: 0.20, ulipCap: null, tradCap: null },   // row 1: ≤ 20%
  { from: "2012-04-01", to: "2013-03-31", pct: 0.10, sp: 0.10, ulipCap: null, tradCap: null },   // row 2: ≤ 10%
  { from: "2013-04-01", to: "2021-01-31", pct: 0.10, sp: 0.15, ulipCap: null, tradCap: null },   // row 3: 15% special, 10% other
  { from: "2021-02-01", to: "2023-03-31", pct: 0.10, sp: 0.15, ulipCap: 250000, tradCap: null }, // row 4: ULIP ≤ ₹2,50,000
  { from: "2023-04-01", to: "9999-12-31", pct: 0.10, sp: 0.15, ulipCap: 250000, tradCap: 500000 } // row 5: and others ≤ ₹5,00,000
];
const TDS_LIFE = 100000;   // section 393(1), Table Sl. No. 8(i), p. 398: 2% on the income, threshold ₹1,00,000 ("exceeds", 393(1)(a))

// Known disagreements and readings that need a decision: check key -> note.
const FIXME = {
  "uninsured senior's bills with a premium in the same group|deduction-checker/|H13 senior parents: premium ₹20,000 + bills ₹40,000 (parents)":
    "FIXME (needs a decision): with a premium and an uninsured senior's bills in the same group (two parents, one insured, one not), " +
    "health-insurance-80d-calculator and parents-tax-planner count both (₹50,000); deduction-checker counts only the premium (₹20,000) and " +
    "says “parents’ medical bills count only if they have no health insurance”. Section 126(7) bars bills only for the person who is insured, " +
    "so both can count when they are different people; the checker has one field per group and can't tell. Decide which reading the " +
    "checker should take (or add a hint that bills of a different, uninsured senior still count)",
  "uninsured senior's bills with a premium in the same group|deduction-checker/|H14 you 65: premium ₹10,000 for your children + your own bills ₹30,000":
    "FIXME (needs a decision): same as H13 for your own group: a 65-year-old who insures only the children and pays their own medical bills " +
    "gets ₹40,000 on the 80D page and ₹10,000 on deduction-checker",
  "senior spouse raises the limit|income-tax-calculator/": "FIXME (page limitation): 126(8)(a) raises the limit when the insured person is a senior; " +
    "with you 45 and your spouse 62 on a ₹45,000 floater, health-insurance-80d-calculator and Ask's 80D answer give ₹45,000, while " +
    "income-tax-calculator (and deduction-checker) take only your own age and give ₹25,000. Needs a “spouse 60 or older” input on those pages",
  "126(2)(c) literal reading|health-insurance-80d-calculator/": "FIXME (reading needs a decision): 126(2)(c) gives “medical expenditure incurred " +
    "on the health of the assessee or any member of his family, up to ₹50000”, and 126(7) adds the no-insurance condition only for a " +
    "senior citizen; read literally, a non-senior's bills could count within the ₹50,000 of 126(4) (₹25,000 premium + ₹25,000 bills = ₹50,000 " +
    "for a family under 60). Every page, the break pages and Ask follow the 1961 Act's 80D (bills only for an uninsured senior: ₹25,000 here). " +
    "Keep the site's reading until the CBDT or the e-filing utility says otherwise; the check records the gap",
  "Ask names the ULIP date|ask life-insurance": "FIXME (Ask text, tools/assistant.py, shared): the answer says “for policies issued from April 2023, " +
    "your yearly premiums total ₹5 lakh or less (₹2.5 lakh for ULIPs)”; the ₹2.5 lakh ULIP limit applies from 1 February 2021 " +
    "(Schedule II Sl. No. 2, row 4). A ULIP from March 2021 with ₹2.6 lakh a year is taxable on both calculators but reads as untested in the answer",
  "Ask: death payout exception|ask life-insurance": "FIXME (Ask text, tools/assistant.py, shared): “A death payout is tax-free in every case” — " +
    "Schedule II Sl. No. 2, column C (c)(ii) takes out a keyman policy (and (c)(i) a sum under section 127(4)). The calculator, the break pages " +
    "and the cover calculator's FAQ now name the keyman exception"
};

const HELP = `
  window.__R = function (slug, inp) {
    var F = document.getElementById("tf");
    if (F && TB.T.setRows) TB.T.setRows(inp);
    var v = F ? TB.T.read(F) : { _given: {} };
    Object.keys(inp).forEach(function (k) { v[k] = inp[k]; v._given[k] = inp[k] !== "" && inp[k] != null && inp[k] !== 0 && inp[k] !== false; });
    return TB.calc[slug](v);
  };
`;

// ---- 80D cases. ps/cs/bs = your group's premium, check-up and uninsured senior's bills; ys = years the premium pays for;
// ssr = someone in your group is a senior (age 65 = you, unless sp: a senior spouse only); pp/cp/bp, yp, psr for parents.
const CASES = [
  { id: "H1 premium ₹30,000, under 60", ps: 30000 },
  { id: "H2 ₹20,000 + senior parents ₹30,000", ps: 20000, pp: 30000, psr: true },
  { id: "H3 premium ₹25,000 + check-up ₹5,000", ps: 25000, cs: 5000 },
  { id: "H4 premium ₹20,000 + check-up ₹5,000", ps: 20000, cs: 5000 },
  { id: "H5 premium ₹20,000 + check-up ₹8,000", ps: 20000, cs: 8000 },
  { id: "H6 check-ups only: ₹3,000 + parents ₹4,000", cs: 3000, cp: 4000 },
  { id: "H7 full premium + check-up ₹5,000, parents ₹20,000 + check-up ₹5,000", ps: 25000, cs: 5000, pp: 20000, cp: 5000 },
  { id: "H8 senior parents, no insurance, bills ₹60,000", bp: 60000, psr: true },
  { id: "H9 parents under 60, bills ₹30,000", bp: 30000 },
  { id: "H10 you 65, no insurance, bills ₹40,000", bs: 40000, ssr: true },
  { id: "H11 you 65 premium ₹60,000, senior parents ₹70,000", ps: 60000, ssr: true, pp: 70000, psr: true },
  { id: "H12 three-year premium ₹60,000 + parents two-year ₹40,000", ps: 60000, ys: 3, pp: 40000, yp: 2 },
  { id: "H13 senior parents: premium ₹20,000 + bills ₹40,000", pp: 20000, bp: 40000, psr: true, mixed: true },
  { id: "H14 you 65: premium ₹10,000 for your children + your own bills ₹30,000", ps: 10000, bs: 30000, ssr: true, mixed: true },
  { id: "H15 you 65: premium ₹40,000 + check-up ₹5,000 + senior parents' check-up ₹5,000", ps: 40000, cs: 5000, ssr: true, cp: 5000, psr: true },
  { id: "H16 spouse 62 (you 45): floater ₹45,000", ps: 45000, ssr: true, sp: true }
];
// The reference: section 126 as the site reads it (bills only for an uninsured senior; the ₹5,000 check-up one aggregate
// for both groups, inside each group's limit, used first where it counts).
function ref(c, L) {
  const limS = c.ssr ? ACT.senior.v : ACT.self.v, limP = c.psr ? ACT.senior.v : ACT.parents.v;
  const premS = (c.ps || 0) / (c.ys || 1), premP = (c.pp || 0) / (c.yp || 1);
  const baseS = Math.min(limS, premS + (c.ssr ? c.bs || 0 : 0)), baseP = Math.min(limP, premP + (c.psr ? c.bp || 0 : 0));
  const cS = Math.max(0, Math.min(c.cs || 0, ACT.checkup.v, limS - baseS));
  const cP = Math.max(0, Math.min(c.cp || 0, ACT.checkup.v - cS, limP - baseP));
  return { dS: Math.round(baseS + cS), dP: Math.round(baseP + cP), cS, cP, limS, limP };
}

// ---- life insurance cases: issue date, kind, yearly premium, sum assured, special policy, other policies' yearly premium
const LCASES = [
  { id: "L1 2001, premium 50% of cover", issue: "2001-06-01", prem: 500000, sa: 1000000 },
  { id: "L2 2008, 20%", issue: "2008-01-01", prem: 200000, sa: 1000000 },
  { id: "L3 2008, 21%", issue: "2008-01-01", prem: 210000, sa: 1000000 },
  { id: "L4 2012-08, special policy, 14%", issue: "2012-08-01", prem: 140000, sa: 1000000, dis: true },
  { id: "L5 2014, special policy, 14%", issue: "2014-05-01", prem: 140000, sa: 1000000, dis: true },
  { id: "L6 2014, 12%", issue: "2014-05-01", prem: 120000, sa: 1000000 },
  { id: "L7 ULIP 2022, ₹2,60,000 on ₹40 lakh", issue: "2022-03-10", prem: 260000, sa: 4000000, ulip: true },
  { id: "L8 traditional 2022, ₹6 lakh on ₹1 crore", issue: "2022-03-10", prem: 600000, sa: 10000000 },
  { id: "L9 traditional 2023-06, ₹5 lakh on ₹1 crore", issue: "2023-06-15", prem: 500000, sa: 10000000 },
  { id: "L10 traditional 2023-06, ₹5,00,001", issue: "2023-06-15", prem: 500001, sa: 10000000 },
  { id: "L11 traditional 2024, ₹3 lakh + ₹2.5 lakh on others", issue: "2024-01-10", prem: 300000, sa: 5000000, oth: 250000 },
  { id: "L12 ULIP 2024, ₹2.5 lakh", issue: "2024-01-10", prem: 250000, sa: 4000000, ulip: true },
  { id: "L13 ULIP 2020-12, ₹3 lakh on ₹40 lakh", issue: "2020-12-15", prem: 300000, sa: 4000000, ulip: true },
  { id: "L14 ULIP 2024, special policy, 14%", issue: "2024-01-10", prem: 140000, sa: 1000000, ulip: true, dis: true },
  { id: "L15 issued 31 March 2012, 18%", issue: "2012-03-31", prem: 180000, sa: 1000000 },
  { id: "L16 issued 1 April 2012, 18%", issue: "2012-04-01", prem: 180000, sa: 1000000 }
];
function lifeRef(c) {
  const row = LIFE.find((r) => c.issue >= r.from && c.issue <= r.to);
  const pct = row.pct == null ? null : c.dis ? row.sp : row.pct;
  if (pct != null && c.prem > c.sa * pct) return { ok: false, why: "premium over " + Math.round(pct * 100) + "%" };
  const cap = c.ulip ? row.ulipCap : row.tradCap;
  if (cap != null && c.prem + (c.oth || 0) > cap) return { ok: false, why: "premiums over " + cap };
  return { ok: true, why: pct == null ? "no test" : "within " + Math.round(pct * 100) + "%" + (cap ? " and " + cap : "") };
}
const ERA = (d) => d < "2003-04-01" ? "old" : d < "2012-04-01" ? "e1" : d < "2013-04-01" ? "e2a" : d < "2021-02-01" ? "e2" : d < "2023-04-01" ? "e3" : "e4";

const inr = (n) => (n < 0 ? "−₹" : "₹") + Math.abs(Math.round(n)).toLocaleString("en-IN");
const strip = (h) => h.replace(/<script[\s\S]*?<\/script>/g, " ").replace(/<style[\s\S]*?<\/style>/g, " ").replace(/<[^>]+>/g, " ")
  .replace(/&nbsp;/g, " ").replace(/&#8377;|&#x20b9;/gi, "₹").replace(/&rsquo;|&#8217;/g, "’").replace(/&amp;/g, "&").replace(/\s+/g, " ");
const pageText = (rel) => { const f = path.join(SITE, rel, "index.html"); return fs.existsSync(f) ? strip(fs.readFileSync(f, "utf8")) : null; };

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ serviceWorkers: "block" });
  await ctx.clock.setFixedTime(TODAY);
  await ctx.route((u) => !u.href.startsWith(base.replace(/taxbachat\/$/, "")), (r) => r.abort());   // no network
  await ctx.addInitScript(HELP);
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
  const results = [], log = [];
  const check = (key, ok, detail) => results.push({ key, ok: !!ok, detail });

  // ---- 1. the limits the site holds, against section 126
  const hp = await open("health-insurance-80d-calculator/");
  const L = await hp.evaluate(() => TB.tax.L);
  const dc = await open("deduction-checker/");
  const LIM = await dc.evaluate(() => TB.adv.LIM);
  for (const [k, site, act] of [["d80", L.d80, ACT.self], ["d80 (parents)", L.d80, ACT.parents], ["d80Senior", L.d80Senior, ACT.senior],
    ["d80Senior (group aggregate)", L.d80Senior, ACT.group], ["d80Senior (bills)", L.d80Senior, ACT.bills], ["checkup", L.checkup, ACT.checkup],
    ["TB.adv.LIM.d80", LIM.d80, ACT.self], ["TB.adv.LIM.d80sr", LIM.d80sr, ACT.senior], ["TB.adv.LIM.chk", LIM.chk, ACT.checkup]])
    check("limit against the Act|" + k, site === act.v, k + " is " + inr(site) + "; section " + act.at);

  // ---- 2. the 80D cases on each page
  const PAGES = {
    "health-insurance-80d-calculator/": (c) => {
      const r = __R("health-insurance-80d-calculator", { pself: c.ps || 0, yself: String(c.ys || 1), cself: c.cs || 0, bself: c.bs || 0, selfsr: !!c.ssr,
        ppar: c.pp || 0, ypar: String(c.yp || 1), cpar: c.cp || 0, bpar: c.bp || 0, parsr: !!c.psr, inc: c.inc, age: c.age });
      return r.empty ? { empty: true } : { dS: r.n.dS, dP: r.n.dP, tax1: r.n.tax1, saved: r.n.saved };
    },
    "deduction-checker/": (c) => {
      if ((c.ys || 1) > 1 || (c.yp || 1) > 1 || c.sp) return null;
      const r = __R("deduction-checker", { salary: c.sal, basic: 600000, age: c.ssr ? 65 : 35, d80s: c.ps || 0, d80sc: c.cs || 0, smed: c.bs || 0,
        d80p: c.pp || 0, d80pc: c.cp || 0, pmed: c.bp || 0, page: c.psr ? "60" : "u60" });
      return r.empty ? { empty: true } : { dS: r.n.d80s, dP: r.n.d80p, old: r.n.taxOld };
    },
    "income-tax-calculator/": (c) => {
      // premiums only (a check-up typed into the same field when it fits that group's limit and the ₹5,000)
      if (c.bs || c.bp || (c.ys || 1) > 1 || (c.yp || 1) > 1 || (c.cs || 0) + (c.cp || 0) > TB.tax.L.checkup) return null;
      const r = __R("income-tax-calculator", { year: "2026-27", age: c.sp ? 45 : c.ssr ? 65 : 35, res: "res", salary: c.sal,
        d80: (c.ps || 0) + (c.cs || 0), d80p: (c.pp || 0) + (c.cp || 0), parsen: !!c.psr });
      return r.empty ? { empty: true } : { old: r.n.oldTax };
    },
    "parents-tax-planner/": (c) => {
      if (c.ps || c.cs || c.bs || c.cp || (c.yp || 1) > 1 || !(c.pp || c.bp)) return null;
      const r = __R("parents-tax-planner", { salary: c.sal, other: 0, ded: 0, age: 35, page: c.psr ? 66 : 55, ppen: 0, pint: 0,
        pprem: c.pp || 0, pbills: c.bp || 0, ddb: 0, dis: "", gift: 0, rate: 0 });
      // bills alone for a parent under 60 count for nothing: the page then asks for the parent's age instead of a result
      if (r.empty) return /60 or older/.test(r.emptySub || "") && !c.psr && !c.pp ? { dP: 0 } : { empty: true, sub: r.emptySub };
      return { dP: r.n.d80d };
    },
    "health-insurance-cover-calculator/": (c) => {
      if (c.cs || c.cp || c.bs || c.bp || (c.ys || 1) > 1 || (c.yp || 1) > 1) return null;
      const r = __R("health-insurance-cover-calculator", { ages: c.sp ? "45, 62" : c.ssr ? "65, 60" : "35, 33", tier: "metro", parents: !!c.pp,
        pages: c.psr ? "66, 62" : "55, 52", pers: 500000, emp: 0, ppers: 0, bill: 0, prem: c.ps || 0, pprem: c.pp || 0, inc: c.inc });
      return r.empty ? { empty: true } : { D: r.n.d80, saved: r.n.saved };
    }
  };
  const table = [];
  for (const c of CASES) {
    c.sal = SAL; c.age = c.sp ? 45 : c.ssr ? 65 : 35; c.inc = SAL - L.stdOld;
    const want = ref(c, L), D = want.dS + want.dP;
    const refTax = await hp.evaluate((o) => TB.tax.compute(o).total, { regime: "old", year: "2026-27", age: c.age, salary: SAL, dedOld: D });
    const row = [c.id + ": want " + inr(want.dS) + " + " + inr(want.dP)];
    const got = {};
    for (const [rel, fn] of Object.entries(PAGES)) {
      const p = await open(rel);
      const g = await p.evaluate(`(${fn})(${JSON.stringify(c)})`);
      if (!g) continue;
      got[rel] = g;
      if (g.empty) { check("80D|" + rel + "|" + c.id, false, rel + " shows its empty state"); continue; }
      const key = (c.mixed && rel !== "health-insurance-80d-calculator/" ? "uninsured senior's bills with a premium in the same group|" : "80D|") + rel + "|" + c.id;
      if (g.dS != null) check(key, g.dS === want.dS, rel + " counts " + inr(g.dS) + " for you and your family, section 126 " + inr(want.dS));
      if (g.dP != null) check(key + (g.dS != null ? " (parents)" : ""), g.dP === want.dP, rel + " counts " + inr(g.dP) + " for parents, section 126 " + inr(want.dP));
      if (g.D != null) check(key, g.D === D, rel + " counts " + inr(g.D) + " in all, section 126 " + inr(D));
      if (g.old != null && !(c.mixed && rel !== "health-insurance-80d-calculator/")) {
        const k2 = c.sp && rel === "income-tax-calculator/" ? "senior spouse raises the limit|" + rel : "80D old-regime tax|" + rel + "|" + c.id;
        check(k2, g.old === refTax, rel + " old-regime tax " + inr(g.old) + ", TB.tax.compute with " + inr(D) + " of 80D " + inr(refTax));
      }
      row.push(rel.replace(/\/$/, "") + " " + [g.dS, g.dP, g.D, g.old].filter((x) => x != null).map(inr).join("/"));
    }
    // the 80D page's tax after the deduction is TB.tax.compute's on the slab income; the cover page saves the same
    const h = got["health-insurance-80d-calculator/"];
    if (h && !h.empty) {
      check("80D page tax|" + c.id, h.tax1 === refTax, "health-insurance-80d-calculator " + inr(h.tax1) + ", TB.tax.compute " + inr(refTax));
      const hc = got["health-insurance-cover-calculator/"];
      if (hc && !hc.empty) check("tax saved|health-insurance-cover-calculator/|" + c.id, hc.saved === h.saved, "cover page saves " + inr(hc.saved) + ", 80D page " + inr(h.saved));
    }
    // senior-citizen-tax-calculator, pension = the salary, 80D the Act allows in "other deductions"
    if (c.ssr && !c.sp) {
      const s = await (await open("senior-citizen-tax-calculator/")).evaluate((o) => {
        const r = __R("senior-citizen-tax-calculator", { age: 65, pen: o.sal, bint: 0, scss: 0, ann: 0, rent: 0, ded: o.D, res: "res", biz: false, same: false });
        return r.empty ? null : r.n.od;
      }, { sal: SAL, D });
      check("80D old-regime tax|senior-citizen-tax-calculator/|" + c.id, s === refTax, "senior calculator " + inr(s) + " with " + inr(D) + " typed in, TB.tax.compute " + inr(refTax));
    }
    table.push(row.join("  "));
  }
  // check-up: the ₹5,000 is one sum for both groups (H7 and H15 above), and can be paid in cash; premiums can't.
  // the literal reading of 126(2)(c): a non-senior's bills (FIXME above records the site's reading)
  {
    const r = await hp.evaluate(() => __R("health-insurance-80d-calculator", { pself: 25000, bself: 25000, selfsr: false, yself: "1", ypar: "1" }).n.dS);
    check("126(2)(c) literal reading|health-insurance-80d-calculator/", r === ACT.group.v, "premium ₹25,000 + bills ₹25,000, family under 60: the page counts " + inr(r) +
      "; read literally, 126(2)(c) with 126(4) gives " + inr(ACT.group.v));
    const hint = await hp.evaluate(() => __R("health-insurance-80d-calculator", { pself: 10000, bself: 25000, selfsr: false, yself: "1", ypar: "1" }).hint);
    check("non-senior bills are named as left out|health-insurance-80d-calculator/", /senior citizen with no health insurance/.test(hint), "hint: " + hint);
  }
  // parents-tax-planner: bills for a parent under 60 say why they are left out
  {
    const p = await open("parents-tax-planner/");
    const r = await p.evaluate(() => { const a = __R("parents-tax-planner", { salary: 1500000, page: 55, pbills: 30000 }), b = __R("parents-tax-planner", { salary: 1500000, page: 55, pbills: 30000, pprem: 10000 });
      return { a: a.emptySub || "", b: b.hint || "" }; });
    check("parents under 60: bills are named as left out|parents-tax-planner/", /60 or older/.test(r.a) && /left out/.test(r.b), "empty: “" + r.a + "”; with a premium: “" + r.b + "”");
  }

  // ---- 3. the cash rule and the check-up words on each page
  const words = [
    ["health-insurance-80d-calculator/", [/Only the preventive check-up can be paid in cash/, /not cash/, /Cash is allowed/]],
    ["deduction-checker/", null],
    ["health-insurance-80d/", [/cash gets nothing/, /₹25,000/, /₹50,000/]],
    ["parents-health-insurance-80d/", [/₹25,000/, /₹50,000/, /no health insurance/]],
    ["preventive-health-check-up/", [/₹5,000/, /Cash is allowed/, /parents included/, /within the ₹25,000 or ₹50,000/]],
    ["medical-bills-of-an-uninsured-senior/", [/₹50,000/, /cash payments don/, /premiums or bills, not both/]]
  ];
  for (const [rel, res] of words) {
    if (!res) continue;
    // a calculator: the page, plus the notes of a result (they show once something is typed)
    const t = rel.endsWith("-calculator/") ? await (await open(rel)).evaluate(() => document.querySelector("main").textContent.replace(/\s+/g, " ") + " " +
      (__R("health-insurance-80d-calculator", { pself: 20000, yself: "1", ypar: "1" }).notes || []).join(" ")) : pageText(rel);
    if (!t) { check("page exists|" + rel, false, rel + " not built"); continue; }
    for (const re of res) check("words|" + rel + "|" + re.source, re.test(t), rel + " doesn't say " + re);
  }
  {
    const f = await dc.evaluate(() => __R("deduction-checker", { salary: 1500000, d80s: 20000, d80sc: 4000, d80pc: 3000, cash80d: true }).html || "");
    check("cash flag and the ₹5,000|deduction-checker/", /paid in cash don.t count/.test(f) && /check-ups can be paid in cash/.test(f) && /₹5,000 in all/.test(f), "flags: " + f);
  }

  // ---- 4. Ask: the 80D figures and its own sum
  const ask = await open("ask/");
  const AQ = await ask.evaluate(() => { const g = (id) => { const x = TB.ask.qa(id); return x ? x.a : ""; }; return { d80: g("80d"), gaps: g("other-gaps"), senior: g("senior-benefits"), life: g("life-insurance") }; });
  for (const f of [inr(L.d80), inr(L.d80Senior), inr(L.checkup)]) check("ask figure|80d|" + f, AQ.d80.includes(f), "Ask's 80D answer doesn't say " + f + ": " + AQ.d80);
  check("ask: check-up inside the limits|80d", /inside these limits/.test(AQ.d80) && /spouse/.test(AQ.d80), AQ.d80);
  check("ask figure|other-gaps|" + inr(L.d80Senior), AQ.gaps.includes(inr(L.d80Senior)), AQ.gaps);
  check("ask figure|senior-benefits|" + inr(L.d80Senior), AQ.senior.includes(inr(L.d80Senior)), AQ.senior);
  for (const [q, age, d80, par] of [["salary 15 lakh 80d 40000 tax", 0, 40000, false], ["salary 15 lakh, 80d 20000 old regime tax", 0, 20000, false],
    ["I am 65, salary 15 lakh, 80d 70000 tax", 65, 70000, false]]) {
    const r = await ask.evaluate((s) => { const r = TB.ask.answer(s); return r && r.tax ? { old: r.tax.old.total, assume: r.tax.assume.join(" ") } : null; }, q);
    if (!r) { check("ask sum|" + q, false, "Ask gives no figure"); continue; }
    const want = Math.min(d80, age >= 60 ? L.d80Senior : L.d80);
    const it = await (await open("income-tax-calculator/")).evaluate((o) => __R("income-tax-calculator", { year: "2026-27", age: o.age, res: "res", salary: 1500000, d80: o.d80 }).n.oldTax, { age, d80 });
    check("ask 80D cap|" + q, r.assume.includes("80D " + inr(want)), "Ask's working: " + r.assume + " (wanted 80D " + inr(want) + ")");
    check("ask old regime|" + q + "|income-tax-calculator/", r.old === it, "Ask " + inr(r.old) + ", income-tax-calculator " + inr(it));
    log.push("Ask \"" + q + "\": old " + inr(r.old));
  }

  // ---- 5. life insurance: both calculators against Schedule II
  const mp = await open("life-insurance-maturity-tax-calculator/"), cp = await open("life-insurance-cover-calculator/");
  const ltab = [];
  for (const c of LCASES) {
    const want = lifeRef(c);
    const m = await mp.evaluate((c) => {
      const r = __R("life-insurance-maturity-tax-calculator", { pay_kind: "mat", ptype: c.ulip ? "ulip" : "trad", issue: c.issue, prem: c.prem, sa: c.sa, dis: !!c.dis,
        oth: c.oth || 0, paid: c.prem * 5, pay: c.prem * 6, regime: "new", inc: 1200000 });
      return { exempt: r.n.exempt, cg: r.n.capGains, sub: r.sub || "", tds: r.n.tds, income: r.n.income };
    }, c);
    const g = await cp.evaluate((c) => {
      const r = __R("life-insurance-cover-calculator", { pol: c.ulip ? "ulip" : "trad", era: c.era, prem: c.prem, sa: c.sa, totprem: c.prem + (c.oth || 0), dis: !!c.dis });
      return { ok: r.n.payOk };
    }, Object.assign({ era: ERA(c.issue) }, c));
    check("maturity|life-insurance-maturity-tax-calculator/|" + c.id, m.exempt === (want.ok ? 1 : 0), "page says " + (m.exempt === 1 ? "exempt" : m.exempt === 0 ? "taxable" : "can't tell") +
      " (" + m.sub + "); Schedule II: " + (want.ok ? "exempt" : "taxable") + ", " + want.why);
    check("maturity|life-insurance-cover-calculator/|" + c.id, g.ok === (want.ok ? 1 : 0), "page says " + (g.ok ? "tax-free" : "may be taxable") + " (era " + ERA(c.issue) + "); Schedule II: " + (want.ok ? "exempt" : "taxable") + ", " + want.why);
    if (c.ulip && !want.ok) check("taxable ULIP is capital gains|" + c.id, m.cg === 1, "capGains " + m.cg);
    if (!c.ulip && !want.ok) check("2% TDS on the income part|" + c.id, m.tds === Math.round(m.income * 0.02), "TDS " + inr(m.tds) + " on " + inr(m.income));
    check("no stray decimals|" + c.id, !/\d\.\d{5,}%/.test(m.sub), m.sub);
    ltab.push(c.id + ": " + (want.ok ? "exempt" : "taxable") + " (" + want.why + "); maturity " + m.exempt + ", cover " + g.ok);
  }
  // TDS threshold: "exceeds" ₹1,00,000
  {
    const t = await mp.evaluate((lim) => [lim, lim + 1].map((pay) => __R("life-insurance-maturity-tax-calculator", { pay_kind: "mat", ptype: "trad", issue: "2015-04-01",
      prem: 200000, sa: 1000000, oth: 0, paid: pay - 50000, pay, regime: "new", inc: 0 }).n.tds), TDS_LIFE);
    check("TDS only above ₹1 lakh|life-insurance-maturity-tax-calculator/", t[0] === 0 && t[1] === 1000, "payout " + inr(TDS_LIFE) + ": TDS " + inr(t[0]) + "; " + inr(TDS_LIFE + 1) + ": " + inr(t[1]) + " (2% of ₹50,000 = ₹1,000)");
  }
  // death: exempt whatever the premium, keyman named
  {
    const d = await mp.evaluate(() => __R("life-insurance-maturity-tax-calculator", { pay_kind: "dth", ptype: "trad", issue: "", prem: 900000, sa: 1000000, paid: 100, pay: 800000, regime: "new" }));
    check("death payout exempt|life-insurance-maturity-tax-calculator/", d.n.exempt === 1 && /keyman/.test(d.sub), d.sub);
  }
  // the words: Ask, the two break pages, the calculator pages
  check("ask figures|life-insurance", ["10%", "₹5 lakh", "₹2.5 lakh", "April 2023"].every((f) => AQ.life.includes(f)), AQ.life);
  check("Ask names the ULIP date|ask life-insurance", /February 2021/.test(AQ.life), AQ.life);
  check("Ask: death payout exception|ask life-insurance", !/in every case/.test(AQ.life), AQ.life);
  for (const [rel, res, not] of [
    ["life-insurance-maturity/", [/10% of the sum assured/, /₹5 lakh/, /April 2023/, /more than ₹1 lakh/, /keyman/], [/₹1 lakh or more/, /in every case/]],
    ["ulip-maturity/", [/₹2\.5 lakh/, /1 February 2021/, /10% of the sum assured/, /capital gains/, /keyman/], [/always tax-free/]],
    ["life-insurance-maturity-tax-calculator/", [/20%/, /before 1 April 2003/, /keyman/], [/not checked here/, /exempt in every case/]],
    ["life-insurance-cover-calculator/", [/20%/, /1 April 2013/, /₹5 lakh/, /₹2\.5 lakh/], []]]) {
    const t = pageText(rel);
    if (!t) { check("page exists|" + rel, false, rel + " not built"); continue; }
    for (const re of res) check("words|" + rel + "|" + re.source, re.test(t), rel + " doesn't say " + re);
    for (const re of not) check("words|" + rel + "|not " + re.source, !re.test(t), rel + " says " + re + ": … " + (t.match(new RegExp(".{0,80}" + re.source + ".{0,40}")) || [""])[0] + " …");
  }

  // ---- 6. blank and zero inputs: nothing broken on the page
  for (const p of Object.values(pages)) await p.close();
  for (const k of Object.keys(pages)) delete pages[k];
  const ZERO = (ids) => Object.fromEntries(ids.map((i) => [i, "0"]));
  const BLANK = [
    ["health-insurance-80d-calculator/", {}], ["health-insurance-80d-calculator/", ZERO(["pself", "cself", "bself", "ppar", "cpar", "bpar", "inc", "age"])],
    ["health-insurance-80d-calculator/", { pself: "20000", inc: "0" }], ["health-insurance-80d-calculator/", { cself: "5000", age: "0" }],
    ["health-insurance-80d-calculator/", { bself: "30000" }], ["health-insurance-80d-calculator/", { pself: "200000", selfsr: true, inc: "100000" }],
    ["health-insurance-cover-calculator/", {}], ["health-insurance-cover-calculator/", { ages: "0" }], ["health-insurance-cover-calculator/", { ages: "abc" }],
    ["health-insurance-cover-calculator/", Object.assign({ ages: "35" }, ZERO(["pers", "emp", "ppers", "bill", "infl", "years", "prem", "pprem", "inc"]))],
    ["health-insurance-cover-calculator/", { ages: "35, 33", parents: true, pages: "", prem: "20000", pprem: "30000", inc: "0" }],
    ["health-insurance-cover-calculator/", { ages: "70", years: "60", infl: "100" }],
    ["life-insurance-cover-calculator/", {}], ["life-insurance-cover-calculator/", ZERO(["age", "inc", "spend", "loans", "goal", "cover", "sav", "prem", "sa", "totprem"])],
    ["life-insurance-cover-calculator/", { age: "35", inc: "0" }], ["life-insurance-cover-calculator/", { age: "35", inc: "1200000", retire: "35" }],
    ["life-insurance-cover-calculator/", { age: "35", inc: "1200000", infl: "0", ret: "0", rep: "0", share: "0", sup: "0" }],
    ["life-insurance-cover-calculator/", { prem: "100000", sa: "0" }], ["life-insurance-cover-calculator/", { prem: "0", sa: "1000000" }],
    ["life-insurance-cover-calculator/", { age: "35", inc: "1200000", cover: "900000000" }],
    ["life-insurance-maturity-tax-calculator/", {}], ["life-insurance-maturity-tax-calculator/", ZERO(["pay", "paid", "prem", "sa", "oth", "inc"])],
    ["life-insurance-maturity-tax-calculator/", { pay: "800000" }], ["life-insurance-maturity-tax-calculator/", { pay: "800000", issue: "2015-04-01" }],
    ["life-insurance-maturity-tax-calculator/", { pay: "800000", issue: "2015-04-01", prem: "0", sa: "0", paid: "0", inc: "0" }],
    ["life-insurance-maturity-tax-calculator/", { pay: "50000", paid: "900000", issue: "2024-01-01", prem: "900000", sa: "1000000" }],
    ["parents-tax-planner/", { salary: "1200000", pbills: "30000", page: "0" }], ["parents-tax-planner/", { salary: "0", pprem: "50000", page: "70" }]
  ];
  const showBad = (txt) => [/NaN/, /Infinity/, /undefined/, /[−-]₹\s?0(?![\d.,])/, /₹\s?-/].map((re) => { const m = re.exec(txt); return m ? txt.slice(Math.max(0, m.index - 60), m.index + 20).replace(/\s+/g, " ") : null; }).filter(Boolean);
  for (const [rel, vals] of BLANK) {
    const p = await ctx.newPage();
    p.on("pageerror", (e) => errs.push(rel + " " + JSON.stringify(vals) + ": " + e.message));
    await p.goto(base + rel, { waitUntil: "load" });
    await p.waitForTimeout(100);
    const txt = await p.evaluate(async (vals) => {
      for (const k of Object.keys(vals)) {
        const x = vals[k], seg = document.querySelector('[data-seg="' + k + '"]'), e = document.getElementById(k);
        if (seg) { const b = seg.querySelector('button[data-v="' + x + '"]'); if (b) b.click(); continue; }
        if (!e) continue;
        if (e.type === "checkbox") { e.checked = !!x; e.dispatchEvent(new Event("change", { bubbles: true })); continue; }
        e.value = String(x);
        e.dispatchEvent(new Event(e.tagName === "SELECT" ? "change" : "input", { bubbles: true }));
      }
      await new Promise((ok) => setTimeout(ok, 250));
      const out = document.getElementById("tout") || document.querySelector("main");
      return out ? out.innerText : "";
    }, vals);
    await p.close();
    const bad = showBad(txt);
    check("no NaN, Infinity, undefined or −₹0|" + rel.replace(/\/$/, "") + "|" + (Object.keys(vals).length ? JSON.stringify(vals) : "all blank"), !bad.length, "… " + bad.join(" | ") + " …");
  }
  {
    const p = await ctx.newPage();
    p.on("pageerror", (e) => errs.push("ask/: " + e.message));
    await p.goto(base + "ask/", { waitUntil: "load" });
    await p.waitForTimeout(150);
    for (const q of ["80d 0", "salary 0 with 80d", "health insurance premium 0 for parents", "lic maturity 0 premium taxable", "term cover for 0 income", "salary 15 lakh 80d 0"]) {
      const txt = await p.evaluate(async (q) => {
        const i = document.getElementById("ask-q"), f = document.getElementById("ask-form");
        i.value = q; f.requestSubmit();
        await new Promise((ok) => setTimeout(ok, 250));
        return (document.getElementById("ask-log") || document.querySelector("main")).innerText;
      }, q);
      const bad = showBad(txt);
      check("no NaN, Infinity, undefined or −₹0|ask|" + q, !bad.length, "… " + bad.join(" | ") + " …");
    }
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
      else console.log("FIXED? " + r.key.replace(/\|/g, " / ") + "\n     " + fx + "\n     It passes now: remove its FIXME entry in tests/insurance_crosscheck.js.");
    } else if (!r.ok) { fails++; console.log("FAIL " + r.key.replace(/\|/g, " / ") + ": " + r.detail); }
  }
  Object.keys(FIXME).filter((k) => !seen.has(k)).forEach((k) => console.log("FIXME entry matches no check (remove it): " + k));
  if (process.argv.includes("-v")) console.log("\n80D cases:\n  " + table.join("\n  ") + "\n\nLife insurance:\n  " + ltab.join("\n  ") + "\n\n" + log.join("\n") + "\n");
  console.log(`insurance cross-check: ${CASES.length} 80D cases, ${LCASES.length} life cases, ${BLANK.length} blank/zero forms + Ask; ` +
    `${results.length} checks, ${fails} failed, ${skipped} known-bug checks skipped (FIXME above)`);
  process.exit(fails ? 1 : 0);
})();
