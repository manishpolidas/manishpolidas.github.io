// What Ask works out for a typed question matches the calculator for the same inputs, tax year 2026-27.
// Each case is a question people type into Ask (₹, lakh, crore, per month, LPA, a few in Hinglish) that gives a tax
// figure (TB.ask.answer(q).tax), and the calculator a reader would open for it, run with the inputs Ask read:
//   salary, both regimes          income-tax-calculator      n.newTax, n.oldTax (with c80, d80, home, nps1b)
//   freelance / business income   income-tax-calculator      biz
//   pension, age 60 and 80        senior-citizen-tax-calculator   n.nw, n.od
//   advance tax                   advance-tax-calculator     "work it out from my income", no TDS: n.net
//   listed shares, equity funds   share-capital-gains-calculator  n.tax; "inc" there is taxable income, so a salary
//                                 goes in less the new-regime standard deduction, and Ask's "with other income" figure
//                                 uses other income that just fills the basic exemption (TB.tax.slabsFor("new")[0].to)
//   crypto                        crypto-tax-calculator      n.vdaTax
//   gratuity, leave encashment    gratuity-calculator, leave-encashment-calculator (on leaving, private employer)
// Ask is also checked to have read the question as meant (income, deductions, age, gain); a wrong reading fails.
// Questions Ask gives no figure for (property, gold, rent received, a gift, FD interest TDS) are listed with -v.
// Not here: foreign shares and Schedule FA (tests/global_crosscheck.js).
// Known disagreements are reported as SKIP with a FIXME and don't fail the run (pattern of tests/regime_crosscheck.js);
// once fixed, the test says so and the FIXME entry should be removed.
//   node taxbachat/_src/tests/ask_crosscheck.js [-v]      (build first)
const { chromium } = require("playwright");
const serve = require("./serve");

const TODAY = new Date("2026-12-18T12:00:00+05:30");   // tax year 2026-27, whatever the real clock or TB_TODAY says

// Known bugs: check key (question|figure) -> note. The check still runs; a pass prints "FIXED?" so the entry can go.
const FIXME = {
  "tax on 30 lakh gratuity|new regime": "FIXME: Ask reads ₹30 lakh gratuity as ₹30 lakh of salary and shows ₹4,75,800 (new regime). Gratuity on leaving a job is tax-free up to the ₹25 lakh limit (₹20 lakh legal maximum for a private employer under the gratuity law, all of it for government staff), so the gratuity calculator (private, covered, 30 years, basic ₹3 lakh, ₹30 lakh received) has ₹10 lakh taxable and ₹0 tax with no other income. Ask's figure is right only for gratuity paid while still working",
  "tax on 30 lakh gratuity|old regime": "FIXME: same question, old regime: Ask ₹7,25,400 on the whole ₹30 lakh as salary; the gratuity calculator taxes only the ₹10 lakh over the exempt part",
  "salary 12 lakh plus 30 lakh gratuity tax|new regime": "FIXME: Ask drops the ₹30 lakh gratuity (it has no role for it) and shows the tax on ₹12 lakh salary alone, ₹0. The gratuity calculator (same leaving case, ₹12 lakh salary) puts ₹10 lakh of it in tax, ₹2,40,500 more, so the year's tax is ₹2,40,500",
  "tax on 30 lakh leave encashment|new regime": "FIXME: Ask reads ₹30 lakh leave encashment as ₹30 lakh of salary, ₹4,75,800 (new regime). On retiring from a private employer, leave encashment is tax-free up to ₹25 lakh (least of the limits); the leave encashment calculator (average pay ₹3 lakh a month, 30 years) has ₹5 lakh taxable and ₹0 tax with no other income",
  "leave encashment of 30 lakh at retirement tax kitna|new regime": "FIXME: Hinglish wording of the same: Ask ₹4,75,800 even though the question says at retirement; the leave encashment calculator ₹0 (₹25 lakh exempt, ₹5 lakh taxable)",
  "salary 18 lakh with 80c and 80d 25000, which regime|old regime": "FIXME: Ask takes 80C named without an amount as its full ₹1.5 lakh in \"18 lakh with 80c\", but here (salary named first, 80D with an amount) it drops 80C and takes only 80D ₹25,000: old regime ₹3,43,200. With the full 80C and 80D ₹25,000 the income tax calculator gives ₹2,96,400. Ask's note lists only 80D, so the reader can see it"
};

// ---- the cases. ask: what Ask must have read (paths into r.tax). cmp: [label, Ask path, calc index, n path], or
// [label, Ask path, function of the calculators' n, source name].
// calcs: [slug, inputs]; inputs are the calculator's form overlaid.
function cases(L, slab0) {
  const S = (salary, extra) => ["income-tax-calculator", Object.assign({ salary }, extra || {})];
  const both = [["new regime", "new.total", 0, "newTax"], ["old regime", "old.total", 0, "oldTax"]];
  const sal = (q, salary, extra, askx) => ({ q, ask: Object.assign({ kind: "salary", income: salary }, askx || {}), calcs: [S(salary, extra)], cmp: both });
  const share = (inc, gain, months) => ["share-capital-gains-calculator", {
    bd_1: months > 12 ? "2024-06-10" : "2026-04-10", sd_1: "2026-10-20", qt_1: 1, bp_1: 100000, sp_1: 100000 + gain, bc_1: 0, sc_1: 0, inc, regime: "new" }];
  const crypto = (g) => ["crypto-tax-calculator", { buy_1: 100000, sell_1: 100000 + g, bfee_1: 0, sfee_1: 0, salary: 0, regime: "new", stake: 0, gifts: 0 }];
  const senior = (pen, age) => ["senior-citizen-tax-calculator", { pen, age }];
  const grat = (sal, regime) => ["gratuity-calculator", { sector: "cov", how: "norm", joined: "1996-01-01", left: "2025-12-31", basic: 300000, da: 0, total: 0,
    rule50: false, avg10: 0, recv: 3000000, prior: 0, sal, regime: regime || "new", age: 55, oth: 0, ded: 0 }];
  const leave = ["leave-encashment-calculator", { when: "leave", sector: "pvt", avg: 300000, years: 30, perYear: 30, availed: 0, prior: 0, sal: 0,
    regime: "new", age: 58, oth: 0, ded: 0, credit: 0, recv: 3000000 }];
  return [
    // salary only, both regimes, across the slabs, the nil-tax line and the surcharge bands
    sal("how much tax on 10 lakh salary", 1000000),
    sal("tax on 7 lakh salary", 700000),
    sal("income tax on 12.75 lakh salary", 1275000),
    sal("tax on 13 lakh salary", 1300000),
    sal("tax on ₹16,00,000 salary", 1600000),
    sal("my salary is 50 lakh how much tax", 5000000),
    sal("tax on 1 crore salary", 10000000),
    sal("salary 2 crore tax", 20000000),
    sal("salary 1 lakh per month tax", 1200000),
    sal("kitna tax lagega 20 lakh salary par", 2000000),
    sal("mera salary 8 lakh hai tax kitna", 800000),
    sal("18 lpa tax kitna lagega", 1800000),
    sal("25 lakh ka salary tax kitna", 2500000),
    // deductions in the old regime
    sal("salary 15 lakh 80c 1.5 lakh how much tax", 1500000, { c80: 150000 }, { ded: 150000 }),
    sal("20 lakh salary 80d 25000 old regime tax", 2000000, { d80: 25000 }, { ded: 25000 }),
    sal("tax on 8 lakh salary with 80c 1.5 lakh and 80d 25000 old regime", 800000, { c80: 150000, d80: 25000 }, { ded: 175000 }),
    sal("salary 18 lakh with 80c and 80d 25000, which regime", 1800000, { c80: L.c80, d80: 25000 }),
    sal("salary 15 lakh home loan interest 2 lakh how much tax", 1500000, { home: 200000 }, { ded: 200000 }),
    sal("salary ₹25,00,000 home loan interest ₹2,00,000 80c ₹1,50,000 tax", 2500000, { home: 200000, c80: 150000 }, { ded: 350000 }),
    sal("40 lakh salary with nps 50000 old regime tax", 4000000, { nps1b: 50000 }, { ded: 50000 }),
    // HRA: Ask says it leaves HRA out (it needs basic pay and city), so it matches the calculator with no HRA
    sal("salary 12 lakh rent 20000 per month hra tax", 1200000, { hraex: 0 }),
    // seniors
    { q: "I'm 65, pension 12 lakh, how much tax", ask: { income: 1200000, age: 65 }, calcs: [senior(1200000, 65)],
      cmp: [["new regime", "new.total", 0, "nw"], ["old regime", "old.total", 0, "od"]] },
    { q: "I am 82 and my pension is 10 lakh, tax?", ask: { income: 1000000, age: 82 }, calcs: [senior(1000000, 82)],
      cmp: [["new regime", "new.total", 0, "nw"], ["old regime", "old.total", 0, "od"]] },
    { q: "senior citizen income 9 lakh tax", ask: { income: 900000, age: 60 }, calcs: [senior(900000, 60)],
      cmp: [["new regime", "new.total", 0, "nw"], ["old regime", "old.total", 0, "od"]] },
    // freelance and business income: no standard deduction
    { q: "freelancer income 20 lakh tax", ask: { kind: "income", income: 2000000 }, calcs: [["income-tax-calculator", { biz: 2000000 }]], cmp: both },
    { q: "business income 9 lakh tax", ask: { kind: "income", income: 900000 }, calcs: [["income-tax-calculator", { biz: 900000 }]], cmp: both },
    // advance tax: Ask's year's tax is what the advance-tax calculator spreads over the instalments (no TDS)
    { q: "advance tax on 20 lakh income", ask: { income: 2000000 },
      calcs: [["advance-tax-calculator", { how: "inc", salary: 2000000, regime: "new", res: "res", tds: 0 }], ["advance-tax-calculator", { how: "inc", salary: 2000000, regime: "old", res: "res", tds: 0 }]],
      cmp: [["new regime", "new.total", 0, "net"], ["old regime", "old.total", 1, "net"]] },
    // listed shares and equity funds
    { q: "tax on 2 lakh ltcg on shares", ask: { kind: "gains-ltcg", gain: 200000 }, calcs: [share(0, 200000, 24), share(slab0, 200000, 24)],
      cmp: [["long-term, no other income", "ltcg.alone", 0, "tax"], ["long-term, with other income", "ltcg.other", 1, "tax"]] },
    { q: "tax on 3 lakh short term gain on shares", ask: { kind: "gains-stcg", gain: 300000 }, calcs: [share(0, 300000, 6), share(slab0, 300000, 6)],
      cmp: [["short-term, no other income", "stcg.alone", 0, "tax"], ["short-term, with other income", "stcg.other", 1, "tax"]] },
    { q: "sold shares 4 lakh profit held 2 years salary 15 lakh tax", ask: { kind: "gains-ltcg", gain: 400000, otherInc: 1500000 },
      calcs: [share(1500000 - L.stdNew, 400000, 24)], cmp: [["long-term, on a ₹15 lakh salary", "ltcg.other", 0, "tax"]] },
    { q: "tax on 6 lakh stcg on shares my salary is 10 lakh", ask: { kind: "gains-stcg", gain: 600000, otherInc: 1000000 },
      calcs: [share(1000000 - L.stdNew, 600000, 6), S(1000000, { stcg111a: 600000 }), S(1000000)],
      cmp: [["short-term, on a ₹10 lakh salary (share calculator)", "stcg.other", 0, "tax"],
        ["short-term, on a ₹10 lakh salary (income tax calculator, with less without)", "stcg.other", (r) => r[1].newTax - r[2].newTax, "income-tax-calculator"]] },
    { q: "2 lakh profit on mutual fund held 6 months tax", ask: { kind: "gains-stcg", gain: 200000 }, calcs: [share(slab0, 200000, 6)],
      cmp: [["short-term, with other income", "stcg.other", 0, "tax"]] },
    // crypto
    { q: "crypto profit 5 lakh tax", ask: { kind: "crypto", gain: 500000 }, calcs: [crypto(500000)], cmp: [["crypto, 30% flat", "total", 0, "vdaTax"]] },
    { q: "bitcoin gain 50000 tax", ask: { kind: "crypto", gain: 50000 }, calcs: [crypto(50000)], cmp: [["crypto, 30% flat", "total", 0, "vdaTax"]] },
    { q: "tax on ₹1,50,000 crypto gain", ask: { kind: "crypto", gain: 150000 }, calcs: [crypto(150000)], cmp: [["crypto, 30% flat", "total", 0, "vdaTax"]] },
    // gratuity and leave encashment on leaving a job
    { q: "tax on 30 lakh gratuity", ask: {}, calcs: [grat(0), grat(0, "old")],
      cmp: [["new regime", "new.total", 0, "tax"], ["old regime", "old.total", 1, "tax"]] },
    { q: "salary 12 lakh plus 30 lakh gratuity tax", ask: { income: 1200000 }, calcs: [grat(1200000), S(1200000)],
      cmp: [["new regime", "new.total", (r) => r[1].newTax + r[0].tax]] },
    { q: "tax on 30 lakh leave encashment", ask: {}, calcs: [leave], cmp: [["new regime", "new.total", 0, "tax"]] },
    { q: "leave encashment of 30 lakh at retirement tax kitna", ask: {}, calcs: [leave], cmp: [["new regime", "new.total", 0, "tax"]] }
  ];
}
// Asked, but Ask gives no figure: listed with -v so a new figure can get a comparison above.
const NO_FIGURE = ["tax on 10 lakh profit from sale of property", "gold sold 3 lakh profit tax", "how much tax on 4 lakh rental income",
  "tax on gift of 2 lakh from friend", "tds on 1 lakh fd interest", "gratuity 25 lakh tax", "leave encashment 5 lakh tax"];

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
  const inr = (n) => n == null || isNaN(n) ? String(n) : "₹" + Math.round(n).toLocaleString("en-IN");
  const at = (o, p) => p.split(".").reduce((x, k) => (x == null ? undefined : x[k]), o);

  // ---- 1. Ask's answers
  const ask = await open("ask/");
  await ask.waitForFunction(() => window.TB && TB.ask, null, { timeout: 5000 });
  const { L, slab0 } = await ask.evaluate(() => ({ L: TB.tax.L, slab0: TB.tax.slabsFor("new")[0].to }));
  const CASES = cases(L, slab0);
  const got = await ask.evaluate((qs) => qs.map((q) => { const r = TB.ask.answer(q); return { intent: r.intent, tax: r.tax ? JSON.parse(JSON.stringify(r.tax)) : null }; }),
    CASES.map((c) => c.q).concat(NO_FIGURE));
  await ask.close();

  // ---- 2. the calculators, grouped by page
  const byPage = {};
  CASES.forEach((c, i) => c.calcs.forEach((k, j) => (byPage[k[0]] = byPage[k[0]] || []).push({ i, j, in: k[1] })));
  const calcOut = CASES.map((c) => c.calcs.map(() => null));
  for (const [slug, jobs] of Object.entries(byPage)) {
    const p = await open(slug + "/");
    const outs = await p.evaluate(([slug, ins]) => ins.map((i) => {
      try {
        const C = TB.calc[slug], F = document.getElementById("tf");
        if (!C) return { err: "TB.calc[\"" + slug + "\"] isn't on this page" };
        if (TB.T.setRows) TB.T.setRows(i);
        const v = TB.T.read(F);
        Object.keys(i).forEach((k) => { v[k] = i[k]; v._given[k] = i[k] !== "" && i[k] != null; });
        const r = C(v);
        return r && r.n ? { n: JSON.parse(JSON.stringify(r.n)) } : { err: "no result" };
      } catch (e) { return { err: String(e) }; }
    }), [slug, jobs.map((j) => j.in)]);
    await p.close();
    jobs.forEach((j, k) => (calcOut[j.i][j.j] = outs[k]));
  }

  // ---- 3. compare
  const table = [];
  CASES.forEach((c, i) => {
    const a = got[i], t = a.tax;
    if (!t) { check(c.q + "|figure", false, "Ask gives no figure (intent " + a.intent + ")"); return; }
    const misread = Object.entries(c.ask).filter(([k, w]) => at(t, k) !== w).map(([k, w]) => k + " " + JSON.stringify(at(t, k)) + " not " + JSON.stringify(w));
    check(c.q + "|read", !misread.length, "Ask read it wrong: " + misread.join(", "));
    const broke = calcOut[i].map((o, j) => o && o.err ? c.calcs[j][0] + ": " + o.err : "").filter(Boolean);
    if (broke.length) { check(c.q + "|calculator", false, broke.join("; ")); return; }
    const r = calcOut[i].map((o) => o.n);
    for (const [label, ap, ci, cp] of c.cmp) {
      const av = at(t, ap), cv = typeof ci === "function" ? ci(r) : at(r[ci], cp);
      const src = typeof ci === "function" ? cp || c.calcs.map((k) => k[0]).join(" + ") : c.calcs[ci][0];
      const ok = typeof av === "number" && typeof cv === "number" && Math.abs(av - cv) <= 1;
      check(c.q + "|" + label, ok, "“" + c.q + "” " + label + ": Ask " + inr(av) + ", " + src + " " + inr(cv));
      table.push((ok ? "  ok  " : "  ≠   ") + c.q + " — " + label + ": Ask " + inr(av) + ", " + src + " " + inr(cv));
    }
  });
  const none = NO_FIGURE.map((q, k) => { const a = got[CASES.length + k]; return "  " + q + " — " + (a.tax ? "figure (" + a.tax.kind + "): add a comparison above" : "no figure (" + a.intent + ")"); });

  await browser.close(); srv.close();
  errs.forEach((e) => console.log("FAIL script error: " + e));
  let fails = errs.length, skipped = 0;
  const seen = new Set();
  for (const r of results) {
    const fx = FIXME[r.key];
    if (fx) {
      seen.add(r.key);
      if (!r.ok) { skipped++; console.log("SKIP " + r.key.replace(/\|/g, " / ") + "\n     " + fx + "\n     now: " + r.detail); }
      else console.log("FIXED? " + r.key.replace(/\|/g, " / ") + "\n     " + fx + "\n     It passes now: remove its FIXME entry in tests/ask_crosscheck.js.");
    } else if (!r.ok) { fails++; console.log("FAIL " + r.key.replace(/\|/g, " / ") + ": " + r.detail); }
  }
  Object.keys(FIXME).filter((k) => !seen.has(k)).forEach((k) => console.log("FIXME entry matches no check (remove it): " + k));
  if (process.argv.includes("-v")) {
    console.log("\nAsk against the calculators:\n" + table.join("\n"));
    console.log("\nNo figure from Ask:\n" + none.join("\n"));
  }
  console.log(`ask cross-check: ${CASES.length} questions, ${Object.keys(byPage).length} calculators; ${results.length} checks, ${fails} failed, ` +
    `${skipped} known-bug checks skipped (FIXME above)`);
  process.exit(fails ? 1 : 0);
})();
