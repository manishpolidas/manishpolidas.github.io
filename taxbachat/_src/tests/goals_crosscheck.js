// The money-goal pages compound prices, savings and monthly saving the same way, tax year 2026-27.
//   inflation-calculator              TB.calc, "what it will cost" mode: the reference for a price grown by inflation and
//                                     for money grown at a return (the same sum, amount × (1 + rate)^years)
//   goal-savings-calculator           TB.calc: cost when you need it, savings grown, monthly saving (start of each month)
//   marriage-expense-planner          TB.calc: budget at the wedding, savings grown, monthly saving (end of each month)
//   education-cost-planner            TB.calc: first year's fee grown, savings grown, monthly saving (end of each month)
//   retirement-corpus-calculator      TB.calc: first year's expenses grown, other savings / EPF / NPS grown, monthly saving
//   life-insurance-cover-calculator   TB.calc: a goal's cost in today's money, and its spending factor
//   health-insurance-cover-calculator TB.calc: one hospital stay grown by medical inflation
//   emergency-fund-calculator         TB.calc: the monthly saving that builds the fund (no interest, as the page says)
//   nps-calculator                    TB.calc: a balance grown, and monthly contributions (with a yearly step-up)
//   elss-calculator                   TB.calc: a lump sum and a monthly SIP grown
//   epf-calculator                    TB.calc: monthly contributions grown under the EPF interest rule
//   pro-retirement-plan               TB.pro.retire: EPF, NPS and PPF balances and contributions grown; the corpus in
//                                     today's money
// The references are the site's own helpers, read from static/t/goal-common.js (TB.goal: fv, sipFactor, payFactor) and
// static/t/plx-common.js (PLX.sip), run here in node.
// Checks:
//   1. Same price today, same years, same inflation: the same future cost on every page, to the rupee (0% inflation too).
//   2. Same savings, same years, same return: the same amount grown on every page, to the rupee (0% return too).
//   3. Same target, months and return: the same monthly saving, or, where a page saves at the end of each month instead of
//      the start, exactly the start-of-month figure ÷ (1 + monthly rate), with each page saying which it uses. At 0%
//      return every page gives target ÷ months.
//   4. Same monthly saving, years and return: the same amount grown, or a difference the page explains (as in 3).
//   5. Blank and 0 in every box of every page, one at a time from a filled form, and the empty form: no NaN, Infinity,
//      undefined or null in the result, and no script error.
// Known disagreements are reported as SKIP with a FIXME and don't fail the run (pattern of tests/regime_crosscheck.js);
// once fixed, the test says so and the FIXME entry should be removed. Site code is not changed by this test.
//   node taxbachat/_src/tests/goals_crosscheck.js [-v]      (build first)
const fs = require("fs"), path = require("path"), vm = require("vm");
const { chromium } = require("playwright");
const serve = require("./serve");

const TODAY = new Date("2026-12-18T12:00:00+05:30");   // tax year 2026-27, whatever the real clock or TB_TODAY says
const SRC = path.join(__dirname, "..", "static", "t");

// ---- the site's helpers, from the page code
const H = (() => {
  const win = { TB: {} }, sb = { window: win, document: { getElementById: () => null } };
  vm.createContext(sb);
  for (const f of ["goal-common.js", "plx-common.js"]) vm.runInContext(fs.readFileSync(path.join(SRC, f), "utf8"), sb, { filename: f });
  return { G: win.TB.goal, P: win.PLX };
})();
// The EPF interest rule and the mid-year credit, as the pages that use it have them
const EPF_MONTHS = (() => { const m = /tot \* (\d+)\)/.exec(fs.readFileSync(path.join(SRC, "sret-epf.js"), "utf8")); if (!m) throw new Error("can't read the EPF month sum from sret-epf.js"); return +m[1]; })();
const PRO_MID = (() => { const m = /MID = ([\d.]+) \/ 12/.exec(fs.readFileSync(path.join(SRC, "pro-retire.js"), "utf8")); if (!m) throw new Error("can't read MID from pro-retire.js"); return +m[1]; })();

// Known disagreements: check key -> note. The check still runs; a pass prints "FIXED?" so the entry can go.
const FIXME = {
  "EPF contributions grown as on epf-calculator|retirement-corpus-calculator (EPF)": "FIXME (found 22 Dec 2026): retirement-corpus-calculator grows \"EPF each month\" as a SIP saved at the start of each month and compounded monthly (TB.goal.sipFactor at the EPF rate), but EPF credits simple interest on each month's balance once a year, as epf-calculator and pro-retirement-plan work it. ₹10,000 a month for 25 years at 8.25%: ₹95,01,361 against ₹94,43,728 on epf-calculator (+₹57,633, 0.61%); 20 years at 12%: +₹76,729 (0.84%). The page doesn't say it uses a different rule for EPF. Fix: grow EPF the EPF way in goal-retirement.js, or say on the page that EPF is treated like any monthly saving",
  "NPS contributions grown as on nps-calculator|retirement-corpus-calculator (NPS)": "FIXME (found 22 Dec 2026): the same ₹10,000 a month into NPS grows to different sums: retirement-corpus-calculator saves at the start of each month (₹20,14,576 over 10 years at 10%), nps-calculator at the end of each month (₹19,98,639, sret-nps.js), a gap of ₹15,937 (0.80%); 20 years at 12%: ₹91,98,574 against ₹91,12,111 (+₹86,463, 0.95%). retirement-corpus-calculator says it saves at the start of every month; nps-calculator doesn't say when (see the next entries). Fix: one timing for both, or nps-calculator says it puts money in at each month's end",
  "NPS contributions grown as on nps-calculator|pro-retirement-plan (NPS)": "FIXME (found 22 Dec 2026): pro-retirement-plan grows a year's NPS money (own and employer) with the EPF credit rule, MID = 5.5 months of simple interest, then yearly compounding (pro-retire.js), not the monthly compounding nps-calculator uses for a market-linked fund. ₹1,20,000 a year (₹10,000 a month) for 20 years at 12%: ₹91,21,839 against ₹91,12,111 on nps-calculator (+₹9,728, 0.11%); 10 years at 10%: +₹1,508 (0.08%). Small, but neither page says which it uses",
  "says when the monthly saving is made|nps-calculator": "FIXME (found 22 Dec 2026): nps-calculator puts a twelfth of each year's contribution in at the end of each month (sret-nps.js: \"₹1 a month at each month end\"), but the page says only that it \"works it month by month\"; retirement-corpus-calculator, goal-savings-calculator and elss-calculator save at the start of each month, and say so. Fix: add the timing to the page's how-it-works or assumptions text (tools/schemes_retire.py)",
  "says how contributions earn|pro-retirement-plan": "FIXME (found 22 Dec 2026): pro-retirement-plan gives each year's EPF and NPS contributions 5.5 months' simple interest in their first year (MID in pro-retire.js), the EPF rule, but the page doesn't say how contributions earn. Fix: one line in its assumptions (tools/pro_retire.py)"
};

const inr = (n) => (n < 0 ? "−₹" : "₹") + Math.abs(Math.round(Number(n))).toLocaleString("en-IN");
const pc = (r) => +(r * 100).toFixed(4) + "%";
const yrs = (n) => n + (n === 1 ? " year" : " years");

// ---- cases
const PRICE = 1000000;                                   // ₹10 lakh at today's prices
const INFL = [[10, 0.06], [5, 0.08], [15, 0], [18, 0.1], [2.5, 0.07], [1, 0.06]];
const SAVED = 500000;                                    // ₹5 lakh saved today
const RET = [[10, 0.08], [20, 0.1], [5, 0], [15, 0.071], [3, 0.12], [2.5, 0.065]];
const TARGET = 5000000;                                  // ₹50 lakh to find
const SIPC = [[10, 0.08], [5, 0], [15, 0.12], [2.5, 0.07], [1, 0.1], [25, 0.1]];
const MONTHLY = 10000;                                   // ₹10,000 a month
const FVC = [[10, 0.1], [25, 0.0825], [5, 0], [20, 0.12], [1, 0.08]];

// ---- in the page: a calculator with every box blank except the ones given (select and button choices as given)
function inPage(slug, over) {
  const F = document.getElementById("tf");
  if (TB.T.setRows) TB.T.setRows({});
  F.querySelectorAll("input,textarea").forEach((e) => { if (e.type === "checkbox") e.checked = false; else if (!/radio|hidden/.test(e.type)) e.value = ""; });
  const v = TB.T.read(F);
  Object.keys(over).forEach((k) => { v[k] = over[k]; v._given[k] = over[k] !== "" && over[k] != null; });
  const r = TB.calc[slug](v);
  return r && r.empty ? { empty: r.emptySub || true } : r.n;
}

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
  const calc = async (slug, over) => (await open(slug + "/")).evaluate(`(${inPage})(${JSON.stringify(slug)}, ${JSON.stringify(over)})`);
  const pro = async (v) => (await open("pro-retirement-plan/")).evaluate((v) => { const r = TB.pro.retire(v); return r.empty ? { empty: true } : { epf: r.epfEnd, nps: r.npsEnd, ppf: r.ppfEnd, total: r.total, today: r.totalToday, years: r.years }; }, v);
  const text = async (slug) => (await open(slug + "/")).evaluate(() => document.querySelector("main").textContent.replace(/\s+/g, " "));

  const results = [];   // {key, ok, detail}
  const check = (key, ok, detail) => results.push({ key, ok: !!ok, detail });
  const near = (a, b, tol) => typeof a === "number" && typeof b === "number" && isFinite(a) && Math.abs(a - b) <= (tol == null ? 1 : tol);
  const tables = {};
  const row = (t, line) => (tables[t] = tables[t] || []).push(line);

  // ---- 1. a price grown by inflation
  for (const [n, i] of INFL) {
    const label = inr(PRICE) + ", " + yrs(n) + ", " + pc(i);
    const ref = await calc("inflation-calculator", { mode: "fwd", amt: PRICE, years: n, rate: i * 100 });
    const want = H.G.fv(PRICE, i, n);
    check("future cost|reference|" + label, near(ref.fut, want), "inflation-calculator " + inr(ref.fut) + ", TB.goal.fv " + inr(want));
    const got = { "inflation-calculator": ref.fut };
    got["goal-savings-calculator"] = (await calc("goal-savings-calculator", { goal: "other", cost: PRICE, years: n, infl: i * 100, ret: 8 })).future;
    got["marriage-expense-planner"] = (await calc("marriage-expense-planner", { venue: PRICE, years: n, infl: i * 100, ret: 7 })).future;
    got["health-insurance-cover-calculator"] = (await calc("health-insurance-cover-calculator", { ages: "30", tier: "metro", bill: PRICE, infl: i * 100, years: n })).target;
    got["life-insurance-cover-calculator"] = (await calc("life-insurance-cover-calculator", { age: 30, inc: 1200000, retire: 60, goal: PRICE, gy: n, infl: i * 100, ret: 0 })).goalPV;
    if (n === Math.round(n)) {
      // first year of a 4-year degree starting at 18, the total typed as four years' cost
      got["education-cost-planner"] = (await calc("education-cost-planner", { age: 18 - n, course: "ug", cost: PRICE * 4, infl: i * 100, ret: 8 })).first;
      // the first year's expenses at retirement: a monthly spend of a twelfth of the price
      got["retirement-corpus-calculator"] = (await calc("retirement-corpus-calculator", { who: "me", age: 60 - n, retire: 60, life: 85, spend: PRICE / 12, infl: i * 100 })).e1;
    }
    const line = [label];
    for (const [pg, x] of Object.entries(got)) {
      line.push(pg.replace(/-(calculator|planner)$/, "") + "=" + x);
      if (pg !== "inflation-calculator") check("future cost|" + label + "|" + pg, near(x, ref.fut), pg + " " + inr(x) + ", inflation-calculator " + inr(ref.fut));
    }
    if (i === 0) for (const [pg, x] of Object.entries(got)) check("0% inflation keeps today's price|" + label + "|" + pg, near(x, PRICE), pg + " " + inr(x) + " at 0%, wanted " + inr(PRICE));
    row("Price grown by inflation", line.join("  "));
  }
  // ...and back again: a future sum in today's money (pro-retirement-plan, nps-calculator)
  for (const [n, i] of [[25, 0.06], [10, 0], [30, 0.07]]) {
    const p = await pro({ age: 60 - n, retAge: 60, retPpfBal: SAVED, retRatePpf: 7.1, retInfl: i * 100 });
    const back = await calc("inflation-calculator", { mode: "fwd", amt: p.total, years: n, rate: i * 100 });
    check("today's money|" + yrs(n) + ", " + pc(i) + "|pro-retirement-plan", near(p.today, back.real), "pro-retirement-plan " + inr(p.today) + " for " + inr(p.total) + ", inflation-calculator " + inr(back.real));
    row("Future sum in today's money", inr(p.total) + " in " + yrs(n) + " at " + pc(i) + ": pro-retirement-plan " + inr(p.today) + ", inflation-calculator " + inr(back.real));
  }

  // ---- 2. savings grown at a return
  for (const [n, r] of RET) {
    const label = inr(SAVED) + ", " + yrs(n) + ", " + pc(r);
    const ref = (await calc("inflation-calculator", { mode: "fwd", amt: SAVED, years: n, rate: r * 100 })).fut;
    const got = {};
    got["goal-savings-calculator"] = (await calc("goal-savings-calculator", { goal: "other", cost: 1e9, years: n, have: SAVED, ret: r * 100, infl: 0 })).grown;
    { const m = await calc("marriage-expense-planner", { venue: 1e9, years: n, save: SAVED, ret: r * 100, infl: 0 }); got["marriage-expense-planner"] = m.future - m.short; }
    if (n === Math.round(n)) {
      const e = await calc("education-cost-planner", { age: 18 - n, course: "ug", cost: 4e9, save: SAVED, ret: r * 100, infl: 0 }); got["education-cost-planner"] = e.corpus - e.short;
      got["retirement-corpus-calculator"] = (await calc("retirement-corpus-calculator", { who: "me", age: 60 - n, retire: 60, life: 85, spend: 1, oth: SAVED, r1: r * 100 })).other;
      got["retirement-corpus-calculator (EPF)"] = (await calc("retirement-corpus-calculator", { who: "me", age: 60 - n, retire: 60, life: 85, spend: 1, epf: SAVED, epfr: r * 100 })).epf;
      got["retirement-corpus-calculator (PPF)"] = (await calc("retirement-corpus-calculator", { who: "me", age: 60 - n, retire: 60, life: 85, spend: 1, ppf: SAVED, ppfr: r * 100 })).ppf;
      got["nps-calculator"] = (await calc("nps-calculator", { age: 60 - n, exit: 60, bal: SAVED, eq: 100, req: r * 100, rdebt: 0, step: 0, who: "pvt" })).corpus;
      const p1 = await pro({ age: 60 - n, retAge: 60, retPpfBal: SAVED, retRatePpf: r * 100 });
      const p2 = await pro({ age: 60 - n, retAge: 60, retNpsBal: SAVED, retRateNps: r * 100 });
      const p3 = await pro({ age: 60 - n, retAge: 60, retEpfBal: SAVED, retRateEpf: r * 100 });
      got["pro-retirement-plan (PPF)"] = p1.ppf; got["pro-retirement-plan (NPS)"] = p2.nps; got["pro-retirement-plan (EPF)"] = p3.epf;
      if (n >= 3) got["elss-calculator"] = (await calc("elss-calculator", { mode: "lump", amt: SAVED, hold: n, rate: r * 100, regime: "new" })).value;
    }
    const line = [label, "inflation-calculator=" + ref];
    for (const [pg, x] of Object.entries(got)) {
      line.push(pg.replace(/-(calculator|planner|plan)\b/, "") + "=" + x);
      check("savings grown|" + label + "|" + pg, near(x, ref), pg + " " + inr(x) + ", inflation-calculator " + inr(ref));
      if (r === 0) check("0% return keeps the savings|" + label + "|" + pg, near(x, SAVED), pg + " " + inr(x) + " at 0%, wanted " + inr(SAVED));
    }
    row("Savings grown at a return", line.join("  "));
  }

  // ---- 3. the monthly saving for a target
  const tx = {};
  for (const s of ["goal-savings-calculator", "retirement-corpus-calculator", "marriage-expense-planner", "education-cost-planner", "nps-calculator", "pro-retirement-plan", "elss-calculator", "epf-calculator"]) tx[s] = await text(s);
  const STATES = {   // the page says when in the month the saving is made
    "goal-savings-calculator": [/start of each month/i, "start"],
    "retirement-corpus-calculator": [/start of every month/i, "start"],
    "marriage-expense-planner": [/each month.s end/i, "end"],
    "education-cost-planner": [/each month.s end/i, "end"]
  };
  for (const [pg, [re, when]] of Object.entries(STATES)) check("says when the monthly saving is made|" + pg, re.test(tx[pg]), pg + " doesn't say it saves at the " + when + " of each month (" + re + ")");
  for (const [n, r] of SIPC) {
    const label = inr(TARGET) + ", " + yrs(n) + ", " + pc(r), months = Math.round(n * 12), j = H.G.mrate(r);
    const start = TARGET / H.G.sipFactor(r, n), end = H.P.sip(TARGET, r, months);
    const g = (await calc("goal-savings-calculator", { goal: "other", cost: TARGET, years: n, infl: 0, ret: r * 100 })).sip;
    check("monthly saving|reference|" + label + "|goal-savings-calculator", near(g, start), "goal-savings-calculator " + inr(g) + ", TB.goal.sipFactor " + inr(start));
    const got = { "goal-savings-calculator": [g, "start", g, TARGET] };
    got["marriage-expense-planner"] = [(await calc("marriage-expense-planner", { venue: TARGET, years: n, infl: 0, ret: r * 100 })).monthly, "end", g, TARGET];
    if (n === Math.round(n)) {
      // retirement: a gap of the target (the corpus needed less what is saved), saved over the years to retirement
      const rc = await calc("retirement-corpus-calculator", { who: "me", age: 60 - n, retire: 60, life: 85, spend: 50000, r1: r * 100 });
      const gs = (await calc("goal-savings-calculator", { goal: "other", cost: rc.gap, years: n, infl: 0, ret: r * 100 })).sip;
      check("monthly saving|" + inr(rc.gap) + " gap, " + yrs(n) + ", " + pc(r) + "|retirement-corpus-calculator", near(rc.sip, gs), "retirement-corpus-calculator " + inr(rc.sip) + ", goal-savings-calculator " + inr(gs) + " for the same " + inr(rc.gap));
      if (r === 0) check("0% return: target ÷ months|" + yrs(n) + "|retirement-corpus-calculator", near(rc.sip, rc.gap / months), inr(rc.sip) + ", wanted " + inr(rc.gap / months));
      // education: what is needed when the course starts, saved over the years before it
      if (n <= 18) {
        const ed = await calc("education-cost-planner", { age: 18 - n, course: "ug", cost: TARGET, infl: 0, ret: r * 100 });
        const ge = (await calc("goal-savings-calculator", { goal: "other", cost: ed.corpus, years: n, infl: 0, ret: r * 100 })).sip;
        got["education-cost-planner (" + inr(ed.corpus) + ")"] = [ed.monthly, "end", ge, ed.corpus];
      }
    }
    const line = [label, "start-of-month " + inr(start), "end-of-month " + inr(end)];
    for (const [pg, [x, when, s0, tgt]] of Object.entries(got)) {
      line.push(pg.replace(/-(calculator|planner)\b/, "") + "=" + x + " (" + when + ")");
      if (r === 0) check("0% return: target ÷ months|" + label + "|" + pg, near(x, tgt / months), pg + " " + inr(x) + ", wanted " + inr(tgt) + " ÷ " + months + " = " + inr(tgt / months));
      if (pg === "goal-savings-calculator") continue;
      // the same figure, or the start-of-month one × (1 + monthly rate) for a page that saves at each month's end
      const want = when === "end" ? s0 * (1 + j) : s0;
      check("monthly saving|" + label + "|" + pg, near(x, want), pg + " " + inr(x) + ", goal-savings-calculator " + inr(s0) + (when === "end" ? " × " + (1 + j).toFixed(6) + " = " + inr(want) + " (end of month)" : ""));
    }
    row("Monthly saving for a target", line.join("  "));
  }
  // the emergency fund is built without interest (its working says so): the same as a goal at 0% return
  for (const b of [12, 6, 24]) {
    const e = await calc("emergency-fund-calculator", { rent: 20000, food: 10000, job: "sal", build: b });
    const gs = (await calc("goal-savings-calculator", { goal: "other", cost: e.gap, years: b / 12, infl: 0, ret: 0 })).sip;
    check("monthly saving, no interest|" + b + " months|emergency-fund-calculator", near(e.save, gs), "emergency-fund-calculator " + inr(e.save) + ", goal-savings-calculator at 0% " + inr(gs) + " for " + inr(e.gap));
    row("Monthly saving for a target", "emergency fund " + inr(e.gap) + " over " + b + " months: " + inr(e.save) + ", goal-savings at 0% " + inr(gs));
  }
  // spending factor: retirement-corpus and life-insurance-cover share TB.goal.payFactor
  for (const [m, r, i] of [[25, 0.07, 0.06], [20, 0.06, 0.06], [30, 0, 0]]) {
    const rc = await calc("retirement-corpus-calculator", { who: "me", age: 60, retire: 60, life: 60 + m, spend: 50000, r2: r * 100, infl: i * 100 });
    const li = await calc("life-insurance-cover-calculator", { age: 60 - m, retire: 60, inc: 1200000, infl: i * 100, ret: r * 100 });
    const want = Math.round(H.G.payFactor(r, i, m) * 1e4) / 1e4;
    check("spending factor|" + m + " years, " + pc(r) + " return, " + pc(i) + " inflation", rc.factor === want && li.factorA === want,
      "retirement-corpus-calculator " + rc.factor + ", life-insurance-cover-calculator " + li.factorA + ", TB.goal.payFactor " + want);
    row("Spending factor", m + " years, " + pc(r) + " / " + pc(i) + ": retirement " + rc.factor + ", life cover " + li.factorA + ", payFactor " + want);
  }

  // ---- 4. a monthly saving grown
  // Each page against the sum for the timing it uses; then the pages that grow the same scheme's money (EPF, NPS) against
  // each other, all cases in one check per page.
  const same = { EPF: {}, NPS: {} };   // scheme -> page -> [lines where it differs from the scheme's own calculator]
  for (const [n, r] of FVC) {
    const label = inr(MONTHLY) + " a month, " + yrs(n) + ", " + pc(r), j = H.G.mrate(r);
    const start = MONTHLY * H.G.sipFactor(r, n), end = start / (1 + j);
    const epfRule = (() => { let b = 0; for (let y = 0; y < n; y++) b = b + Math.round(r / 12 * (12 * b + MONTHLY * EPF_MONTHS)) + MONTHLY * 12; return b; })();
    const midYear = (() => { let b = 0; for (let y = 0; y < n; y++) b = b * (1 + r) + MONTHLY * 12 * (1 + r * PRO_MID / 12); return b; })();
    const T = { start: [start, "saved at the start of each month, compounded monthly (TB.goal.sipFactor)"], end: [end, "saved at the end of each month, compounded monthly"],
      epf: [epfRule, "the EPF rule: simple interest on each month's balance, added at the year's end"], mid: [midYear, "a year's money in one go with " + PRO_MID + " months' simple interest"],
      elss: [start * Math.pow(1 + r, 3), "start of each month, then 3 more years"] };
    const got = {};   // page -> [figure, timing key, scheme]
    got["retirement-corpus-calculator (other)"] = [(await calc("retirement-corpus-calculator", { who: "me", age: 60 - n, retire: 60, life: 85, spend: 1, othm: MONTHLY, r1: r * 100 })).other, "start"];
    got["retirement-corpus-calculator (NPS)"] = [(await calc("retirement-corpus-calculator", { who: "me", age: 60 - n, retire: 60, life: 85, spend: 1, npsm: MONTHLY, r1: r * 100 })).nps, "start", "NPS"];
    got["retirement-corpus-calculator (EPF)"] = [(await calc("retirement-corpus-calculator", { who: "me", age: 60 - n, retire: 60, life: 85, spend: 1, epfm: MONTHLY, epfr: r * 100 })).epf, "start", "EPF"];
    got["nps-calculator"] = [(await calc("nps-calculator", { age: 60 - n, exit: 60, own: MONTHLY * 12, eq: 100, req: r * 100, rdebt: 0, step: 0, who: "self" })).corpus, "end", "NPS"];
    got["pro-retirement-plan (NPS)"] = [(await pro({ age: 60 - n, retAge: 60, nps1b: MONTHLY * 12, retRateNps: r * 100 })).nps, "mid", "NPS"];
    got["pro-retirement-plan (EPF)"] = [(await pro({ age: 60 - n, retAge: 60, epf: MONTHLY * 12, retRateEpf: r * 100 })).epf, "mid", "EPF"];
    // epf-calculator takes no 0% rate: own 12% + employer 12% of a monthly wage of ₹41,667 = ₹10,000 a month, no EPS
    if (r > 0) got["epf-calculator"] = [(await calc("epf-calculator", { age: 60 - n, ret: 60, basic: MONTHLY * 12 / 0.24, rate: r * 100, grow: 0, vpf: 0, eps: "no", base: "full", bal: 0 })).corpus, "epf", "EPF"];
    got["elss-calculator (sold after " + yrs(n + 3) + ")"] = [(await calc("elss-calculator", { mode: "sip", amt: MONTHLY, sipYears: n, hold: n + 3, rate: r * 100, regime: "new" })).value, "elss"];
    const line = [label, "start of month " + inr(start), "end of month " + inr(end), "EPF rule " + inr(epfRule), "mid-year " + inr(midYear)];
    for (const [pg, [x, how]] of Object.entries(got)) {
      line.push(pg.replace(/-(calculator|planner|plan)\b/, "") + " = " + inr(x) + " [" + how + "]");
      const [want, desc] = T[how];
      check("monthly saving grown|" + label + "|" + pg, near(x, want, how === "mid" ? n : 1), pg + " " + inr(x) + ", " + desc + " gives " + inr(want));
      if (r === 0) check("0% return: what was put in|" + label + "|" + pg, near(x, MONTHLY * Math.round(n * 12)), pg + " " + inr(x) + ", wanted " + inr(MONTHLY * Math.round(n * 12)));
    }
    // the EPF pages follow the EPF rule (the mid-year credit is the same sum without the rupee rounding of each year's interest)
    check("EPF rule|" + label + "|pro-retirement-plan (EPF)", near(got["pro-retirement-plan (EPF)"][0], epfRule, n), "pro-retirement-plan " + inr(got["pro-retirement-plan (EPF)"][0]) + ", the EPF rule " + inr(epfRule));
    // the same scheme's money on different pages
    const ref = { NPS: got["nps-calculator"][0], EPF: r > 0 ? got["epf-calculator"][0] : epfRule };
    for (const [pg, [x, how, sch]] of Object.entries(got)) {
      if (!sch || pg === "nps-calculator" || pg === "epf-calculator") continue;
      const d = x - ref[sch], tol = how === "mid" ? n : 1;
      (same[sch][pg] = same[sch][pg] || []);
      if (Math.abs(d) > tol) same[sch][pg].push(label + ": " + inr(x) + " against " + inr(ref[sch]) + " (" + (d > 0 ? "+" : "") + inr(d) + ", " + (100 * d / ref[sch]).toFixed(2) + "%)");
    }
    row("Monthly saving grown", line.join("\n    "));
  }
  for (const [sch, pgs] of Object.entries(same)) for (const [pg, diffs] of Object.entries(pgs)) {
    const refPg = sch === "NPS" ? "nps-calculator" : "epf-calculator";
    check(sch + " contributions grown as on " + refPg + "|" + pg, !diffs.length, pg + " differs from " + refPg + " in " + diffs.length + " of " + FVC.length + " cases: " + diffs.join("; "));
  }
  // a step-up: nps-calculator's yearly increase against the same sum worked in node
  for (const [n, r, s] of [[20, 0.1, 0.05], [10, 0.08, 0.1], [5, 0, 0.05]]) {
    const x = (await calc("nps-calculator", { age: 60 - n, exit: 60, own: MONTHLY * 12, eq: 100, req: r * 100, rdebt: 0, step: s * 100, who: "self" })).corpus;
    let start = 0, end = 0;
    for (let t = 0; t < n; t++) { const m = MONTHLY * Math.pow(1 + s, t); start = start * (1 + r) + m * H.G.sipFactor(r, 1); end = end * (1 + r) + m * H.G.sipFactor(r, 1) / (1 + H.G.mrate(r)); }
    check("step-up|" + yrs(n) + ", " + pc(r) + ", +" + pc(s) + " a year|nps-calculator", near(x, end), "nps-calculator " + inr(x) + ", end-of-month " + inr(end) + " (start-of-month " + inr(start) + ")");
    row("Step-up (nps-calculator)", yrs(n) + ", " + pc(r) + ", +" + pc(s) + ": " + inr(x) + ", end-of-month " + inr(end) + ", start-of-month " + inr(start));
  }
  // the timing each SIP page uses is said on the page
  check("says when the monthly saving is made|elss-calculator", /first of each month/i.test(tx["elss-calculator"]), "elss-calculator doesn't say instalments are on the first of each month");
  check("says when the monthly saving is made|nps-calculator", /(end of (each|every) month|month.s end)/i.test(tx["nps-calculator"]),
    "nps-calculator puts each month's contribution in at the month's end (sret-nps.js), but the page only says it \"works it month by month\"; retirement-corpus-calculator puts NPS money in at the start of each month");
  check("says how contributions earn|pro-retirement-plan", /(middle of the year|mid-year|month after|monthly balance)/i.test(tx["pro-retirement-plan"]),
    "pro-retirement-plan gives each year's EPF and NPS contributions " + PRO_MID + " months of simple interest (MID in pro-retire.js), but the page doesn't say so");
  check("says how contributions earn|epf-calculator", /monthly balance/i.test(tx["epf-calculator"]), "epf-calculator doesn't say interest is on the monthly balance");

  // ---- 5. blank and 0 in every box: no NaN, Infinity, undefined or null
  const FILL = {
    "inflation-calculator": { amt: "100000", years: "10" },
    "goal-savings-calculator": { cost: "1000000", years: "8", have: "100000", infl: "7", ret: "9" },
    "marriage-expense-planner": { venue: "500000", food: "400000", clothes: "200000", jewel: "300000", travel: "100000", other: "100000", years: "2", save: "100000", gother: "60000", gcash: "250000" },
    "education-cost-planner": { age: "8", cost: "1200000", save: "200000" },
    "retirement-corpus-calculator": { age: "35", spend: "50000", epf: "500000", nps: "200000", ppf: "300000", oth: "100000", epfm: "10000", npsm: "5000", ppfy: "150000", othm: "5000" },
    "life-insurance-cover-calculator": { age: "35", inc: "1200000", spend: "50000", loans: "2000000", goal: "1500000", gy: "12", cover: "5000000", sav: "500000", sup: "20", prem: "50000", sa: "1000000", totprem: "50000" },
    "health-insurance-cover-calculator": { ages: "35, 33, 5", pages: "62, 58", pers: "500000", emp: "500000", ppers: "300000", bill: "800000", prem: "25000", pprem: "40000", inc: "1500000" },
    "emergency-fund-calculator": { rent: "20000", emi: "5000", food: "12000", util: "4000", ins: "3000", fees: "5000", other: "6000", dep: "2", have: "100000", build: "12", income: "1200000" },
    "nps-calculator": { age: "35", own: "100000", emp: "80000", bal: "200000", lump: "60", salary: "1500000", basic: "600000", c80: "100000", epfemp: "72000" },
    "elss-calculator": { amt: "10000", salary: "1500000", age: "35", c80: "50000", gains: "20000" },
    "epf-calculator": { age: "30", basic: "600000", bal: "200000" },
    "pro-retirement-plan": { age: "35", ctc: "3000000", basic: "1200000", epfEr: "144000", enps: "100000", epf: "144000", nps1b: "50000", retPpf: "150000", retEpfBal: "500000", retNpsBal: "300000", retPpfBal: "400000", retService: "6", retLeaveDays: "200", rent: "300000" }
  };
  const BAD = /NaN|Infinity|undefined|\bnull\b/;
  const sweepRes = [];
  for (const [slug, fill] of Object.entries(FILL)) {
    const p = await open(slug + "/");
    const out = await p.evaluate(({ fill, BADs }) => {
      const BAD = new RegExp(BADs), F = document.getElementById("tf"), bad = [];
      const set = (e, x) => { e.value = x; e.dispatchEvent(new Event("input", { bubbles: true })); };
      const boxes = [...F.querySelectorAll("input,textarea")].filter((e) => !/checkbox|radio|hidden|button|submit/.test(e.type) && e.id);
      const look = (what) => {
        const t = (document.getElementById("tout") || document.querySelector("main")).textContent;
        const m = BAD.exec(t);
        if (m) bad.push(what + ": \"" + t.slice(Math.max(0, m.index - 60), m.index + 20).replace(/\s+/g, " ").trim() + "\"");
      };
      boxes.forEach((e) => set(e, ""));
      look("every box blank");
      boxes.forEach((e) => { if (fill[e.id] != null) set(e, fill[e.id]); else set(e, e.defaultValue); });
      look("filled");
      let tried = 0;
      for (const e of boxes) {
        const keep = e.value;
        for (const x of ["", "0"]) { set(e, x); look(e.id + (x ? " = 0" : " blank")); tried++; }
        set(e, keep);
      }
      boxes.forEach((e) => set(e, "0"));
      look("every box 0");
      return { bad, tried, boxes: boxes.length };
    }, { fill, BADs: BAD.source });
    sweepRes.push(slug + ": " + out.boxes + " boxes, " + out.tried + " runs");
    check("no NaN with blank or 0|" + slug, !out.bad.length, slug + ": " + out.bad.length + " results with NaN/Infinity/undefined/null, first " + out.bad.slice(0, 3).join("; "));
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
      else console.log("FIXED? " + r.key.replace(/\|/g, " / ") + "\n     " + fx + "\n     It passes now: remove its FIXME entry in tests/goals_crosscheck.js.");
    } else if (!r.ok) { fails++; console.log("FAIL " + r.key.replace(/\|/g, " / ") + ": " + r.detail); }
  }
  Object.keys(FIXME).filter((k) => !seen.has(k)).forEach((k) => console.log("FIXME entry matches no check (remove it): " + k));
  if (process.argv.includes("-v")) {
    for (const [t, lines] of Object.entries(tables)) console.log("\n" + t + ":\n  " + lines.join("\n  "));
    console.log("\nBlank and 0 sweep:\n  " + sweepRes.join("\n  "));
  }
  console.log(`goals cross-check: ${Object.keys(pages).length} pages; ${results.length} checks, ${fails} failed, ${skipped} known disagreements skipped (FIXME above)`);
  process.exit(fails ? 1 : 0);
})();
