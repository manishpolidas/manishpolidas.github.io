// The same retirement money gives the same tax answer on every page that works it out, tax year 2026-27.
//   EPF withdrawal     epf-withdrawal-tax-calculator (the reference), tds-rate-finder (its EPF row) and pro-retirement-plan
//                      (TB.pro.retire, exit.epf.taxFreeNow): the five-year rule at 4, 4.99, 5 and 7 years of service and
//                      on a forced exit; TDS either side of the limit and at it, with and without PAN; the taxable part
//                      (employer's share and its interest, own share up to the 80C claimed, interest on it). Rate, limit
//                      and no-PAN rate are read from the EPF page's data and must match the rate finder's row.
//   EPF interest       epf-calculator and pro-retirement-plan: own EPF and VPF a year just under and just over the limit
//                      (₹2.5 lakh with an employer contribution, ₹5 lakh without: read from epf-calculator's data), and
//                      whether any interest becomes taxable.
//   ₹7.5 lakh cap      epf-calculator, nps-calculator, employer-nps-calculator and pro-retirement-plan: employer EPF, NPS
//                      and superannuation a year one rupee under, at, one rupee over and well over the cap (TB.tax.L.retireCap):
//                      the same amount taxed as a perk.
//   Employer NPS       employer-nps-calculator, nps-calculator and income-tax-calculator: the 80CCD(2) deduction at 14% of
//                      basic pay and DA (new regime, and government staff in the old) and 10% (private, old), below, at and
//                      above it; the same tax saved. At a ₹12 lakh basic in the 30% slab the saving is the ₹52,416 the
//                      employer-nps-contribution page quotes.
//   Own NPS and APY    nps-calculator, nps-vatsalya-calculator, atal-pension-yojana-calculator and income-tax-calculator,
//                      old regime: the tax saved by the same contribution, with the 80C limit empty and full (80CCD(1B),
//                      ₹50,000 from TB.tax.L.nps1b, is on top of 80C), and NPS Vatsalya sharing it with the parent's own NPS.
//   NPS exit           nps-calculator, retirement-corpus-calculator and pro-retirement-plan (zero returns, so the corpus is
//                      the balance typed in): 60% of the corpus tax-free, cash above 60% taxed, the rest an annuity, for
//                      private (80% cash) and government (60%) subscribers; the ₹8 lakh small-corpus line on nps-calculator
//                      and nps-vatsalya-calculator.
//   Pension tax        pro-retirement-plan's tax on the pension in the year after retirement against
//                      senior-citizen-tax-calculator: an employer's pension (salary) and an NPS annuity.
//   Commutation        family-pension-tax-calculator and pro-retirement-plan: government (all exempt), with gratuity (a
//                      third of the full value), without (half), at 33%, 50% and 100% commuted.
//   Family pension     family-pension-tax-calculator and income-tax-calculator: tax with the same family pension.
//   Text               the EPF pages' sentences on the TDS limit match the calculator (no TDS up to and including ₹50,000).
//   Blank and zero     every calculator above, every box empty and then every box 0: no NaN, Infinity or "undefined" on
//                      the page or in the result's numbers.
// By design, not checked:
//   - the Unified Pension Scheme and commuted-pension pages are articles with no calculator; their figures are checked by
//     tests/break_figures.py.
//   - the corpus at retirement: each page grows money its own way (monthly, mid-year, yearly), so only the exit rules are
//     compared, on a corpus typed in with zero returns.
//   - retirement-corpus-calculator always takes the most cash allowed; it gets only the 80% (private) and 60% (government) cases.
//   - pro-retirement-plan makes at least 20% (private) or 40% (government) buy an annuity and has no small-corpus case.
//   - NPS Vatsalya counts only under 80CCD(1B) (no 80CCD(1) for a child's account), so above ₹50,000 with the 80C limit
//     empty it is compared with nothing.
//   - the size of the taxable EPF interest: epf-calculator works month by month, pro-retirement-plan with a mid-year
//     average, so only whether there is any is compared.
// Known bugs are reported as SKIP with a FIXME and don't fail the run (pattern of tests/regime_crosscheck.js); once fixed,
// the test says so and the FIXME entry should be removed.
//   node taxbachat/_src/tests/pension_crosscheck.js [-v]      (build first)
const path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");

const TODAY = new Date("2026-12-18T12:00:00+05:30");   // tax year 2026-27, whatever the real clock or TB_TODAY says

// Known bugs: check key -> note. The check still runs; a pass prints "FIXED?" so the entry can go.
const FIXME = {
  "APY tax saved|join 18 for ₹1,000 (₹504 a year), 80C full|atal-pension-yojana-calculator/": "FIXME: with the ₹1.5 lakh 80C limit already full, atal-pension-yojana-calculator saves ₹0 on ₹504 a year of APY (it deducts APY only inside the 80C/80CCE room), while the same amount as own NPS on income-tax-calculator (TB.tax.npsOwn) goes under 80CCD(1B) and saves ₹157 at the 30% slab. APY is a pension scheme notified under section 80CCD, so 80CCD(1B)'s extra ₹50,000 should cover it too: the APY page should use TB.tax.npsOwn",
  "APY tax saved|join 30 for ₹3,000 (₹4,164 a year), 80C full|atal-pension-yojana-calculator/": "FIXME: as above: ₹4,164 a year of APY with 80C full: APY page ₹0, income-tax-calculator (80CCD(1B)) ₹1,299",
  "APY tax saved|join 40 for ₹5,000 (₹17,448 a year), 80C full|atal-pension-yojana-calculator/": "FIXME: as above: ₹17,448 a year of APY with 80C full: APY page ₹0, income-tax-calculator (80CCD(1B)) ₹5,444",
  "NPS small corpus|₹8,00,000|nps-vatsalya-calculator/": "FIXME: a corpus of exactly ₹8 lakh: nps-calculator lets all ₹8,00,000 out as a lump sum (P <= small), nps-vatsalya-calculator only ₹6,40,000, 80% (it tests P < small). PFRDA's rule is \"₹8 lakh or less\"; sret-nvat.js should use <=",
  "pension tax|NPS annuity ₹15,00,000 a year|pro-retirement-plan/": "FIXME: pro-retirement-plan taxes the NPS annuity as salary, with the standard deduction (pensionTax(pen + penOther) puts both in salary): ₹97,500 on ₹15 lakh a year at 60. An annuity bought from an insurer is income from other sources, as senior-citizen-tax-calculator has it (its annuity box): ₹1,09,200. Only an employer's pension is salary; the plan should put the annuity in other",
  "pension tax|NPS annuity ₹30,00,000 a year|pro-retirement-plan/": "FIXME: as above: ₹30 lakh of NPS annuity: pro-retirement-plan ₹4,75,800 (as salary), senior-citizen-tax-calculator ₹4,99,200 (other income)",
  "EPF TDS wording|epf-withdrawal-after-five-years/": "FIXME: the article says \"TDS of 10% applies when the payout is ₹50,000 or more\"; epf-withdrawal-tax-calculator and tds-rate-finder cut no TDS on exactly ₹50,000 (both say TDS is only above ₹50,000 and flag the old \"from ₹50,000\" rule as uncertain). The sentence should say \"above ₹50,000\", or the calculators should change if the 2025 Act says otherwise",
  "EPF TDS wording|epf-calculator/ (notes)": "FIXME: epf-calculator's note says \"TDS of 10% if it is ₹50,000 or more\"; the EPF withdrawal calculator and TDS rate finder cut none at exactly ₹50,000 (see the entry above)"
};

// In each page: __R(slug, inputs) reads the form, types the inputs in (as tests/run.js does) and runs the page's sum.
const HELP = `
  window.__R = function (slug, inp) {
    var F = document.getElementById("tf");
    if (F && TB.T.setRows) TB.T.setRows(inp);
    var v = F ? TB.T.read(F) : { _given: {} };
    Object.keys(inp).forEach(function (k) { v[k] = inp[k]; v._given[k] = inp[k] !== "" && inp[k] != null; });
    return TB.calc[slug](v);
  };
  // Every number in a result that is not finite, by path.
  window.__BAD = function (o) {
    var bad = [], seen = [];
    (function walk(x, p) {
      if (typeof x === "number") { if (!isFinite(x)) bad.push(p + "=" + x); return; }
      if (typeof x === "string") { if (/NaN|Infinity|undefined/.test(x)) bad.push(p + ": " + x.slice(0, 80)); return; }
      if (!x || typeof x !== "object" || seen.indexOf(x) >= 0) return;
      seen.push(x);
      Object.keys(x).forEach(function (k) { if (typeof x[k] !== "function") walk(x[k], p + "." + k); });
    })(o, "");
    return bad;
  };
`;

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
  // Run a page's sum on a list of inputs; pick(r) runs in the page and returns what to compare.
  const run = async (rel, list, pick) => {
    const p = await open(rel), slug = rel.replace(/\/$/, "");
    return p.evaluate(`(${JSON.stringify(list)}).map(function (inp) { var r = __R(${JSON.stringify(slug)}, inp); return (${pick})(r, inp); })`);
  };
  const retire = async (list, pick) => {
    const p = await open("pro-retirement-plan/");
    return p.evaluate(`(${JSON.stringify(list)}).map(function (inp) { var r = TB.pro.retire(inp, TB.tax.YEAR); return (${pick})(r, inp); })`);
  };
  const results = [];   // {key, ok, detail}
  const check = (key, ok, detail) => results.push({ key, ok: !!ok, detail });
  const inr = (n) => (n == null ? "—" : (n < 0 ? "−₹" : "₹") + Math.abs(Math.round(n)).toLocaleString("en-IN"));
  const near = (a, b, tol) => a != null && b != null && Math.abs(a - b) <= (tol == null ? 1 : tol);
  const log = [];

  // ---- the site's figures
  const p0 = await open("epf-withdrawal-tax-calculator/");
  const F = await p0.evaluate(() => ({ L: TB.tax.L, epfw: TB.T.data() }));
  const L = F.L, EW = F.epfw;
  const rf = await open("tds-rate-finder/");
  const RF = await rf.evaluate(() => TB.T.data().rows.find((r) => r.old === "192A"));
  const EC = await (await open("epf-calculator/")).evaluate(() => TB.T.data());
  const NC = await (await open("nps-calculator/")).evaluate(() => TB.T.data());
  const CAP = L.retireCap, SLAB30 = 0.3 * (1 + L.cess);

  // ---- 1. EPF withdrawal: five-year rule, TDS, taxable part
  check("EPF TDS figures|tds-rate-finder/", RF && RF.rate === EW.rate && RF.thr === EW.thr && RF.np === EW.np && RF.n25 === EW.sec,
    "tds-rate-finder's 192A row: rate " + (RF && RF.rate) + ", limit " + (RF && RF.thr) + ", no PAN " + (RF && RF.np) + ", section " + (RF && RF.n25) +
    "; epf-withdrawal-tax-calculator: " + EW.rate + ", " + EW.thr + ", " + EW.np + ", " + EW.sec);
  {
    const THR = EW.thr, cases = [];
    // one withdrawal split 40/40/10/10 between own share, employer's share and the interest on each
    const split = (t) => { const ee = Math.round(t * 0.4), er = Math.round(t * 0.4), inte = Math.round(t * 0.1); return { ee, er, inte, intr: t - ee - er - inte }; };
    for (const yrs of [4, 4.99, 5, 7]) for (const t of [THR - 1, THR, THR + 1, 300000]) for (const pan of ["y", "n"])
      cases.push(Object.assign({ yrs, pan, why: "", f15: "n", c80: 0, sal: 1500000, oth: 0, regime: "new" }, split(t)));
    cases.push(Object.assign({ yrs: 2, why: "forced", pan: "y", f15: "n", c80: 0, sal: 1500000, oth: 0, regime: "new" }, split(300000)));
    // own share claimed under 80C in part: only that much of it is taxable
    cases.push(Object.assign({ yrs: 3, pan: "y", why: "", f15: "n", c80: 50000, sal: 1500000, oth: 0, regime: "old" }, split(300000)));
    const ew = await run("epf-withdrawal-tax-calculator/", cases, (r) => r.n);
    const fr = await run("tds-rate-finder/", cases.map((c) => ({ pay: "epf", amt: c.ee + c.er + c.inte + c.intr, prior: 0, pan: c.pan })), (r) => r.n);
    const pr = await retire(cases.map((c) => ({ age: 50, retAge: 51, retService: c.yrs - 1, retEpfBal: c.ee + c.er + c.inte + c.intr, retRateEpf: 0 })), (r) => r.exit.epf);
    cases.forEach((c, i) => {
      const t = c.ee + c.er + c.inte + c.intr, n = ew[i], free = c.yrs >= 5 || c.why === "forced";
      const tag = inr(t) + ", " + c.yrs + " years" + (c.why ? " (" + c.why + ")" : "") + (c.pan === "n" ? ", no PAN" : "");
      const wantTaxable = free ? 0 : c.er + c.intr + Math.min(c.c80, c.ee) + c.inte;
      const wantTds = free || t <= THR ? 0 : Math.round(t * (c.pan === "n" ? EW.np : EW.rate));
      check("EPF tax-free|" + tag, n.taxFree === (free ? 1 : 0), "epf-withdrawal-tax-calculator says " + (n.taxFree ? "tax-free" : "taxable") + ", the five-year rule says " + (free ? "tax-free" : "taxable"));
      check("EPF taxable part|" + tag, n.taxable === wantTaxable, "epf-withdrawal-tax-calculator: " + inr(n.taxable) + ", wanted " + inr(wantTaxable));
      check("EPF TDS|" + tag, n.tds === wantTds, "epf-withdrawal-tax-calculator: TDS " + inr(n.tds) + ", wanted " + inr(wantTds));
      if (!free) check("EPF TDS|" + tag + "|tds-rate-finder/", fr[i].tds === n.tds, "tds-rate-finder: " + inr(fr[i].tds) + ", epf-withdrawal-tax-calculator: " + inr(n.tds));
      if (c.why !== "forced") check("EPF five years|" + c.yrs + " years|pro-retirement-plan/", pr[i].taxFreeNow === free,
        "pro-retirement-plan says " + (pr[i].taxFreeNow ? "tax-free" : "taxable") + " after " + c.yrs + " years (counted " + pr[i].service + "), epf-withdrawal-tax-calculator " + (free ? "tax-free" : "taxable"));
      if (c.yrs === 4 && c.pan === "y") log.push("EPF " + inr(t) + " at 4 years: taxable " + inr(n.taxable) + ", TDS " + inr(n.tds) + " (rate finder " + inr(fr[i].tds) + "), extra tax " + inr(n.extraTax));
    });
    // the extra tax is the tax with the taxable part less the tax without it
    const ex = await p0.evaluate(`(${JSON.stringify(cases)}).map(function (c) {
      var r = __R("epf-withdrawal-tax-calculator", c).n, rg = c.regime === "old" ? "old" : "new";
      var a = TB.tax.compute({ regime: rg, year: TB.year(), salary: c.sal, other: c.oth }).total;
      var b = TB.tax.compute({ regime: rg, year: TB.year(), salary: c.sal + r.salPart + r.eePart, other: c.oth + r.othPart }).total;
      return [r.extraTax, Math.max(0, Math.round(b - a))];
    })`);
    ex.forEach((x, i) => check("EPF extra tax|" + i, x[0] === x[1], "case " + i + ": " + inr(x[0]) + ", wanted " + inr(x[1])));
  }

  // ---- 2. EPF interest: own contributions over the yearly limit
  {
    // base "full": own EPF = 12% of basic a month, rounded. These basics give a year's own EPF just under and just over each limit.
    const own = (basic) => 12 * Math.round(basic / 12 * 0.12);
    const pts = [[EC.thr, false], [EC.thr2, true]].flatMap(([lim, noer]) => {
      const b0 = Math.floor(lim / 0.12 / 100) * 100;   // own EPF at or just under the limit
      let lo = b0; while (own(lo) > lim) lo -= 100;
      let hi = lo; while (own(hi) <= lim) hi += 100;
      return [{ basic: lo, noer, lim }, { basic: hi, noer, lim }];
    });
    const ec = await run("epf-calculator/", pts.map((p) => ({ basic: p.basic, age: 40, ret: 43, grow: 0, rate: EC.rate, vpf: 0, bal: 0, base: "full", eps: "yes", noer: p.noer, salary: 0, enps: 0, epsy: 0 })), (r) => r.n);
    const pr = await retire(pts.map((p) => ({ age: 40, retAge: 43, epf: own(p.basic), epfEr: p.noer ? 0 : 100000, retRateEpf: EC.rate })), (r) => ({ ti: r.taxableInt, lim: r.epfLimit }));
    pts.forEach((p, i) => {
      const o = own(p.basic), over = o > p.lim, tag = inr(o) + " own EPF a year" + (p.noer ? ", no employer share" : "");
      check("EPF interest taxed|" + tag + "|epf-calculator/", (ec[i].tint > 0) === over, "epf-calculator: taxable interest " + inr(ec[i].tint) + " over 3 years; the limit is " + inr(p.lim));
      check("EPF interest taxed|" + tag + "|pro-retirement-plan/", (pr[i].ti > 0) === over && pr[i].lim === p.lim, "pro-retirement-plan: limit " + inr(pr[i].lim) + ", taxable interest " + inr(pr[i].ti) + "; epf-calculator's limit is " + inr(p.lim));
      log.push("EPF interest: " + tag + ": epf-calculator " + inr(ec[i].tint) + ", pro-retirement-plan " + inr(pr[i].ti));
    });
  }

  // ---- 3. the ₹7.5 lakh cap on employer EPF, NPS and superannuation
  {
    const basic = 1800000, erEpf = 12 * Math.round(basic / 12 * 0.12);   // epf-calculator, base full: employer's 12% (EPF and EPS)
    const enpsList = [CAP - erEpf - 1, CAP - erEpf, CAP - erEpf + 1, CAP - erEpf + 200000];
    const S = 10000000;
    const ec = await run("epf-calculator/", enpsList.map((e) => ({ basic, age: 30, ret: 31, grow: 0, rate: EC.rate, vpf: 0, bal: 0, base: "full", eps: "yes", noer: false, salary: 0, enps: e, epsy: 0 })), (r) => ({ x: r.n.capEx, emp: r.n.emp1 }));
    const nc = await run("nps-calculator/", enpsList.map((e) => ({ who: "pvt", age: 30, exit: 60, own: 0, emp: e, bal: 0, step: 0, eq: 50, req: 10, rdebt: 7, lump: "60", ann: 6, inf: 6, salary: 0, basic: 0, c80: 0, epfemp: erEpf })), (r) => r.n.capEx);
    const en = await run("employer-nps-calculator/", enpsList.map((e) => ({ basic: S, da: 0, salary: S, pct: e / S * 100, epfer: erEpf, saf: 0, emp: "pvt", regime: "new", age: 30, ret: 9, grow: 5, ded: 0, other: 0 })), (r) => ({ x: r.n.X, c: r.n.C }));
    const pr = await retire(enpsList.map((e) => ({ age: 30, retAge: 31, epfEr: erEpf, enps: e })), (r) => r.rows[0].erExcess);
    enpsList.forEach((e, i) => {
      const want = Math.max(0, erEpf + e - CAP), tag = inr(erEpf) + " EPF + " + inr(e) + " NPS";
      check("₹7.5 lakh cap|" + tag + "|epf-calculator/", ec[i].x === want, "epf-calculator: " + inr(ec[i].x) + " taxed as a perk (employer total " + inr(ec[i].emp) + "), wanted " + inr(want));
      check("₹7.5 lakh cap|" + tag + "|nps-calculator/", nc[i] === want, "nps-calculator: " + inr(nc[i]) + ", wanted " + inr(want));
      check("₹7.5 lakh cap|" + tag + "|employer-nps-calculator/", en[i].x === want && en[i].c === e, "employer-nps-calculator: " + inr(en[i].x) + " (contribution " + inr(en[i].c) + "), wanted " + inr(want));
      check("₹7.5 lakh cap|" + tag + "|pro-retirement-plan/", pr[i] === want, "pro-retirement-plan: " + inr(pr[i]) + ", wanted " + inr(want));
      log.push("Cap: " + tag + ": wanted " + inr(want) + "; epf " + inr(ec[i].x) + ", nps " + inr(nc[i]) + ", employer-nps " + inr(en[i].x) + ", pro " + inr(pr[i]));
    });
  }

  // ---- 4. employer NPS, 80CCD(2): deduction and tax saved
  {
    const S = 1200000, SAL = 4000000, cases = [];
    for (const rg of ["new", "old"]) for (const emp of ["pvt", "govt"]) for (const pc of [0.08, 0.1, 0.14, 0.2]) cases.push({ rg, emp, C: Math.round(pc * S) });
    const en = await run("employer-nps-calculator/", cases.map((c) => ({ basic: S, da: 0, salary: SAL, pct: c.C / S * 100, epfer: 0, saf: 0, emp: c.emp, regime: c.rg, age: 30, ret: 9, grow: 5, ded: 0, other: 0 })), (r) => ({ D: r.n.D, saved: r.n.saved }));
    const nc = await run("nps-calculator/", cases.map((c) => ({ who: c.emp, age: 30, exit: 60, own: 0, emp: c.C, bal: 0, step: 0, eq: 50, req: 10, rdebt: 7, lump: "60", ann: 6, inf: 6, salary: SAL, basic: S, c80: 0, epfemp: 0, regime: c.rg })), (r) => ({ D: r.n.ccd2, saved: r.n.saved }));
    const it = await run("income-tax-calculator/", cases.flatMap((c) => [0, c.C].map((e) => ({ year: "2026-27", salary: SAL, basic: S, enps: e, emp: c.emp }))), (r) => ({ nw: r.n.newTax, od: r.n.oldTax }));
    cases.forEach((c, i) => {
      const rate = c.rg === "new" || c.emp === "govt" ? L.enpsNew : L.enpsOld, D = Math.min(c.C, Math.round(rate * S)), saved = Math.round(D * SLAB30);
      const a = it[2 * i], b = it[2 * i + 1], itSaved = c.rg === "new" ? a.nw - b.nw : a.od - b.od;
      const tag = c.rg + " regime, " + c.emp + ", " + inr(c.C) + " on " + inr(S) + " basic";
      check("80CCD(2) deduction|" + tag + "|employer-nps-calculator/", en[i].D === D, "employer-nps-calculator deducts " + inr(en[i].D) + ", wanted " + inr(D) + " (" + rate * 100 + "% of basic)");
      check("80CCD(2) deduction|" + tag + "|nps-calculator/", nc[i].D === D, "nps-calculator deducts " + inr(nc[i].D) + ", wanted " + inr(D));
      check("80CCD(2) tax saved|" + tag + "|employer-nps-calculator/", near(en[i].saved, saved), "employer-nps-calculator saves " + inr(en[i].saved) + ", wanted " + inr(saved) + " (30% slab plus cess)");
      check("80CCD(2) tax saved|" + tag + "|nps-calculator/", near(nc[i].saved, saved), "nps-calculator saves " + inr(nc[i].saved) + ", wanted " + inr(saved));
      check("80CCD(2) tax saved|" + tag + "|income-tax-calculator/", near(itSaved, saved), "income-tax-calculator: tax falls by " + inr(itSaved) + ", wanted " + inr(saved));
      log.push("80CCD(2) " + tag + ": deduct " + inr(D) + ", save " + inr(saved) + "; employer-nps " + inr(en[i].saved) + ", nps " + inr(nc[i].saved) + ", itc " + inr(itSaved));
    });
    // the employer-nps-contribution page's "₹52,416 on an example basic pay and DA of ₹12 lakh"
    const txt = await (await open("employer-nps-contribution/")).evaluate(() => document.querySelector("main").textContent.replace(/\s+/g, " "));
    const m = txt.match(/₹([\d,]+)(?: a year)? on an example basic pay and DA of ₹12 lakh/);
    const quoted = m ? +m[1].replace(/,/g, "") : null, calc = en[cases.findIndex((c) => c.rg === "new" && c.emp === "pvt" && c.C === Math.round(0.14 * S))].saved;
    check("employer NPS figure|employer-nps-contribution/", quoted === calc, "employer-nps-contribution quotes " + inr(quoted) + " at a ₹12 lakh basic; employer-nps-calculator saves " + inr(calc) + " at 14% in the 30% slab");
  }

  // ---- 5. own NPS, NPS Vatsalya and APY in the old regime: 80CCD(1), 80CCD(1B)
  {
    const SAL = 3000000, BASIC = 1500000, cases = [];
    for (const c80 of [0, L.c80]) for (const X of [30000, L.nps1b, 80000]) cases.push({ c80, X });
    const nc = await run("nps-calculator/", cases.map((c) => ({ who: "pvt", age: 30, exit: 60, own: c.X, emp: 0, bal: 0, step: 0, eq: 50, req: 10, rdebt: 7, lump: "60", ann: 6, inf: 6, salary: SAL, basic: BASIC, c80: c.c80, epfemp: 0, regime: "old" })), (r) => r.n.saved);
    const nv = await run("nps-vatsalya-calculator/", cases.map((c) => ({ cage: 5, amt: c.X, step: 0, bal: 0, eq: 50, req: 10, rdebt: 7, ann: 6, salary: SAL, own1b: 0, oded: c.c80, regime: "old" })), (r) => r.n.saved);
    const it = await run("income-tax-calculator/", cases.flatMap((c) => [0, c.X].map((x) => ({ year: "2026-27", salary: SAL, basic: BASIC, c80: c.c80, nps1b: x, emp: "pvt" }))), (r) => r.n.oldTax);
    cases.forEach((c, i) => {
      const itSaved = it[2 * i] - it[2 * i + 1], b1 = Math.min(c.X, L.nps1b), ccd1 = Math.min(c.X - b1, 0.1 * BASIC, L.c80 - c.c80);
      const want = Math.round((b1 + ccd1) * SLAB30), tag = inr(c.X) + " NPS, 80C " + (c.c80 ? "full" : "empty");
      check("own NPS tax saved|" + tag + "|nps-calculator/", near(nc[i], want), "nps-calculator saves " + inr(nc[i]) + ", wanted " + inr(want));
      check("own NPS tax saved|" + tag + "|income-tax-calculator/", near(itSaved, want), "income-tax-calculator: tax falls by " + inr(itSaved) + ", wanted " + inr(want));
      if (c.X <= L.nps1b || c.c80) {
        const wv = Math.round(b1 * SLAB30);
        check("NPS Vatsalya tax saved|" + tag + "|nps-vatsalya-calculator/", near(nv[i], wv), "nps-vatsalya-calculator saves " + inr(nv[i]) + ", wanted " + inr(wv) + " (80CCD(1B) only)");
      }
      log.push("Own NPS " + tag + ": nps " + inr(nc[i]) + ", itc " + inr(itSaved) + ", vatsalya " + inr(nv[i]));
    });
    // Vatsalya shares the ₹50,000 with the parent's own NPS
    const sh = await run("nps-vatsalya-calculator/", [{ cage: 5, amt: L.nps1b, step: 0, bal: 0, eq: 50, req: 10, rdebt: 7, ann: 6, salary: SAL, own1b: 30000, oded: L.c80, regime: "old" }], (r) => ({ saved: r.n.saved, room: r.n.room }));
    check("NPS Vatsalya shares 80CCD(1B)", sh[0].room === L.nps1b - 30000 && near(sh[0].saved, Math.round((L.nps1b - 30000) * SLAB30)), "own NPS ₹30,000: room " + inr(sh[0].room) + ", saved " + inr(sh[0].saved));
    // APY: the yearly contribution from PFRDA's chart, the same tax saving as the same amount of own NPS
    const ap = [];
    for (const c80 of [0, L.c80]) for (const [join, pen] of [[18, 1000], [30, 3000], [40, 5000]]) ap.push({ join, pension: pen, freq: "m", salary: SAL, regime: "old", c80, age: 30 });
    const apy = await run("atal-pension-yojana-calculator/", ap, (r) => ({ y: r.n.yearly, s: r.n.saveYear }));
    const ait = await run("income-tax-calculator/", ap.flatMap((a, i) => [0, apy[i].y].map((x) => ({ year: "2026-27", age: 30, salary: SAL, basic: BASIC, c80: a.c80, nps1b: x, emp: "pvt" }))), (r) => r.n.oldTax);
    ap.forEach((a, i) => {
      const itSaved = ait[2 * i] - ait[2 * i + 1], tag = "join " + a.join + " for " + inr(a.pension) + " (" + inr(apy[i].y) + " a year), 80C " + (a.c80 ? "full" : "empty");
      check("APY tax saved|" + tag + "|atal-pension-yojana-calculator/", near(apy[i].s, itSaved), "atal-pension-yojana-calculator saves " + inr(apy[i].s) + "; the same amount as own NPS on income-tax-calculator saves " + inr(itSaved));
      log.push("APY " + tag + ": apy " + inr(apy[i].s) + ", itc " + inr(itSaved));
    });
  }

  // ---- 6. NPS exit: 60% tax-free, the rest of the cash taxed, the annuity
  {
    const cases = [];
    for (const P of [5000000, 10000000]) {
      cases.push({ P, who: "pvt", cash: 0.8 }, { P, who: "pvt", cash: 0.6 }, { P, who: "govt", cash: 0.6 });
    }
    const nc = await run("nps-calculator/", cases.map((c) => ({ who: c.who, age: 59, exit: 60, own: 0, emp: 0, bal: c.P, step: 0, eq: 50, req: 0, rdebt: 0, lump: String(c.cash * 100), ann: 6, inf: 6, salary: 0, basic: 0, c80: 0, epfemp: 0 })),
      (r) => ({ P: r.n.corpus, cash: r.n.lump, free: r.n.free, tax: r.n.taxable, ann: r.n.annuity }));
    const rc = await run("retirement-corpus-calculator/", cases.map((c) => ({ age: 60, retire: 60, life: 85, spend: 50000, nps: c.P, npsgov: c.who === "govt", r1: 10, r2: 7, infl: 6 })),
      (r) => ({ P: r.n.nps, free: r.n.npsFree, tax: r.n.npsExtra, ann: r.n.npsAnnuity }));
    const pr = await retire(cases.map((c) => ({ age: 59, retAge: 60, retNpsBal: c.P, retRateNps: 0, retAnnuity: Math.round((1 - c.cash) * 100), retGov: c.who === "govt" ? "govt" : "" })),
      (r) => ({ P: r.exit.nps.corpus, cash: r.exit.nps.cash, free: r.exit.nps.free, tax: r.exit.nps.taxableCash, ann: r.exit.nps.annuity }));
    cases.forEach((c, i) => {
      const want = { cash: Math.round(c.P * c.cash), free: Math.round(c.P * NC.tax_free), tax: Math.round(c.P * (c.cash - NC.tax_free)), ann: Math.round(c.P * (1 - c.cash)) };
      const tag = inr(c.P) + ", " + c.who + ", " + c.cash * 100 + "% cash", show = (o) => "cash " + inr(o.cash) + ", tax-free " + inr(o.free) + ", taxed " + inr(o.tax) + ", annuity " + inr(o.ann);
      const same = (o) => ["free", "tax", "ann"].every((k) => near(o[k], want[k])) && (o.cash == null || near(o.cash, want.cash));
      check("NPS exit|" + tag + "|nps-calculator/", same(nc[i]), "nps-calculator: " + show(nc[i]) + "; wanted " + show(want));
      check("NPS exit|" + tag + "|pro-retirement-plan/", same(pr[i]), "pro-retirement-plan: " + show(pr[i]) + "; wanted " + show(want));
      const maxCash = c.who === "govt" ? NC.lump_max.govt : NC.lump_max.pvt;
      if (c.cash === maxCash) check("NPS exit|" + tag + "|retirement-corpus-calculator/", same(rc[i]), "retirement-corpus-calculator: " + show(rc[i]) + "; wanted " + show(want));
      log.push("NPS exit " + tag + ": wanted " + show(want));
    });
    // the ₹8 lakh line: at or under it all of the corpus can come out
    const sm = [NC.small - 1, NC.small, NC.small + 1];
    const ncs = await run("nps-calculator/", sm.map((P) => ({ who: "pvt", age: 59, exit: 60, own: 0, emp: 0, bal: P, step: 0, eq: 50, req: 0, rdebt: 0, lump: "100", ann: 6, inf: 6, salary: 0, basic: 0, c80: 0, epfemp: 0 })), (r) => ({ cash: r.n.lump, free: r.n.free }));
    const nvs = await run("nps-vatsalya-calculator/", sm.map((P) => ({ cage: 17, amt: 0, step: 0, bal: P, eq: 50, req: 0, rdebt: 0, ann: 6, salary: 0, own1b: 0, oded: 0, regime: "new" })), (r) => r.n.lump);
    sm.forEach((P, i) => {
      const all = P <= NC.small, want = all ? P : Math.round(P * NC.lump_max.pvt);
      check("NPS small corpus|" + inr(P) + "|nps-calculator/", near(ncs[i].cash, want) && near(ncs[i].free, Math.round(P * NC.tax_free)), "nps-calculator: cash " + inr(ncs[i].cash) + " (tax-free " + inr(ncs[i].free) + "), wanted " + inr(want));
      check("NPS small corpus|" + inr(P) + "|nps-vatsalya-calculator/", near(nvs[i], want), "nps-vatsalya-calculator: lump sum at 18 " + inr(nvs[i]) + " from a corpus of " + inr(P) + "; nps-calculator lets " + inr(ncs[i].cash) + " out (all of it at ₹8 lakh or less)");
    });
  }

  // ---- 7. tax on the pension in the first year after retirement: pro-retirement-plan against the senior citizen calculator
  {
    const sc = [];
    // an employer's pension (salary), and an NPS annuity (bought from an insurer), each of ₹6 lakh, ₹15 lakh and ₹30 lakh a year
    for (const y of [600000, 1500000, 3000000]) sc.push({ kind: "employer pension", y }, { kind: "NPS annuity", y });
    const pr = await retire(sc.map((s) => s.kind === "employer pension"
      ? { age: 59, retAge: 60, retPension: s.y / 12 }
      : { age: 59, retAge: 60, retNpsBal: s.y / 0.2 / 0.06, retRateNps: 0, retAnnuity: 20, retRateAnn: 6 }), (r) => ({ inc: r.exit.tax.pensionIncome, tax: r.exit.tax.pension }));
    const se = await run("senior-citizen-tax-calculator/", sc.map((s) => ({ age: 60, pen: s.kind === "employer pension" ? s.y : 0, ann: s.kind === "NPS annuity" ? s.y : 0, bint: 0, scss: 0, rent: 0, ded: 0, res: "res", biz: false, same: false })), (r) => r.n.tax);
    sc.forEach((s, i) => {
      const tag = s.kind + " " + inr(s.y) + " a year";
      check("pension tax|" + tag + "|pro-retirement-plan/", near(pr[i].inc, s.y) && near(pr[i].tax, se[i]), "pro-retirement-plan: income " + inr(pr[i].inc) + ", tax " + inr(pr[i].tax) + "; senior-citizen-tax-calculator: " + inr(se[i]) + " (cheaper regime, age 60)");
      log.push("Pension tax " + tag + ": pro " + inr(pr[i].tax) + ", senior " + inr(se[i]));
    });
  }

  // ---- 8. commuted pension
  {
    const LUMP = 600000, cases = [];
    for (const ctype of ["govt", "grat", "nogr"]) for (const pct of [33, 50, 100]) cases.push({ ctype, pct });
    const fp = await run("family-pension-tax-calculator/", cases.map((c) => ({ kind: "fam", fp: 0, oth: 0, ded: 0, age: 60, ctype: c.ctype, comm: LUMP, cpct: c.pct })), (r) => r.n.commEx);
    const pr = await retire(cases.map((c) => Object.assign({ age: 59, retAge: 60, retCommuteLump: LUMP, retCommutePct: c.pct, retGov: c.ctype === "govt" ? "govt" : "" }, c.ctype === "grat" ? { retGrat: 100000 } : {})), (r) => r.exit.commute.exempt);
    cases.forEach((c, i) => {
      const frac = c.ctype === "grat" ? 1 / 3 : 1 / 2, want = c.ctype === "govt" ? LUMP : Math.round(Math.min(LUMP, LUMP / (c.pct / 100) * frac));
      const tag = c.ctype + ", " + c.pct + "% commuted";
      check("commuted pension|" + tag + "|family-pension-tax-calculator/", near(fp[i], want), "family-pension-tax-calculator: exempt " + inr(fp[i]) + ", wanted " + inr(want));
      check("commuted pension|" + tag + "|pro-retirement-plan/", near(pr[i], want), "pro-retirement-plan: exempt " + inr(pr[i]) + ", wanted " + inr(want));
    });
  }

  // ---- 9. family pension: the same tax on the family pension calculator and the income tax calculator
  {
    const cases = [];
    for (const f of [30000, 45000, 75000, 90000, 300000]) for (const oth of [0, 1500000]) cases.push({ f, oth });
    const fp = await run("family-pension-tax-calculator/", cases.map((c) => ({ kind: "fam", fp: c.f, oth: c.oth, ded: 0, age: 45, comm: 0 })), (r) => ({ nw: r.n.taxNew, od: r.n.taxOld }));
    const it = await run("income-tax-calculator/", cases.map((c) => ({ year: "2026-27", age: 45, fpen: c.f, oth: c.oth })), (r) => ({ nw: r.n.newTax, od: r.n.oldTax }));
    cases.forEach((c, i) => {
      const tag = inr(c.f) + " family pension, " + inr(c.oth) + " other income";
      check("family pension tax|" + tag + "|income-tax-calculator/", near(fp[i].nw, it[i].nw) && near(fp[i].od, it[i].od),
        "family-pension-tax-calculator: new " + inr(fp[i].nw) + ", old " + inr(fp[i].od) + "; income-tax-calculator: new " + inr(it[i].nw) + ", old " + inr(it[i].od));
    });
  }

  // ---- 10. what the EPF pages say about the TDS limit
  {
    const THR = EW.thr, lim = "₹" + THR.toLocaleString("en-IN");
    const re = new RegExp("TDS[^.]*" + lim.replace(/[₹,]/g, (x) => "\\" + x) + " or more|" + lim.replace(/[₹,]/g, (x) => "\\" + x) + " or more[^.]*TDS");
    const texts = {};
    for (const rel of ["epf-withdrawal-after-five-years/", "employer-pf-contribution/", "epf-and-vpf/", "transfer-epf-when-changing-jobs/", "epf-withdrawal-tax-calculator/"]) {
      texts[rel] = await (await open(rel)).evaluate(() => document.querySelector("main").textContent.replace(/\s+/g, " "));
    }
    texts["epf-calculator/ (notes)"] = (await run("epf-calculator/", [{ basic: 600000, age: 30, ret: 58, grow: 0, rate: EC.rate, vpf: 0, base: "full", eps: "yes" }], (r) => (r.notes || []).join(" ")))[0];
    for (const [rel, t] of Object.entries(texts)) {
      const m = t.match(re);
      check("EPF TDS wording|" + rel, !m, rel + " says \"" + (m && m[0].trim()) + "\", but epf-withdrawal-tax-calculator and tds-rate-finder cut no TDS on a payout of exactly " + lim + " (TDS only above it)");
    }
  }

  // ---- 11. blank and zero: no NaN on any calculator
  const CALCS = ["epf-withdrawal-tax-calculator/", "epf-calculator/", "nps-calculator/", "nps-vatsalya-calculator/", "employer-nps-calculator/",
    "atal-pension-yojana-calculator/", "retirement-corpus-calculator/", "family-pension-tax-calculator/", "senior-citizen-tax-calculator/", "pro-retirement-plan/"];
  for (const rel of CALCS) {
    const p = await open(rel);
    for (const mode of ["blank", "zero"]) {
      const bad = await p.evaluate((mode) => {
        const ins = [...document.querySelectorAll("main input")].filter((e) => !/checkbox|radio|hidden|file/.test(e.type));
        ins.forEach((e) => { e.value = mode === "zero" ? "0" : ""; e.dispatchEvent(new Event("input", { bubbles: true })); e.dispatchEvent(new Event("change", { bubbles: true })); });
        const t = document.querySelector("main").innerText;
        const m = t.match(/.{0,40}(NaN|Infinity|undefined).{0,40}/);
        return m ? m[0] : "";
      }, mode);
      check("no NaN|" + mode + "|" + rel, !bad, rel + " with every box " + mode + ": \"" + bad + "\"");
    }
    // the sum itself, every input blank and every input 0, with the page's choices as they are
    const nums = await p.evaluate((rel) => {
      const slug = rel.replace(/\/$/, ""), out = [];
      const ids = [...document.querySelectorAll("main input")].filter((e) => !/checkbox|radio|hidden|file/.test(e.type) && e.id).map((e) => e.id);
      for (const z of ["", 0]) {
        const inp = {}; ids.forEach((k) => { inp[k] = z; });
        let r;
        try { r = slug === "pro-retirement-plan" ? TB.pro.retire(Object.assign({}, inp), TB.tax.YEAR) : __R(slug, inp); }
        catch (e) { out.push((z === "" ? "blank" : "zero") + ": threw " + e.message); continue; }
        __BAD(r).slice(0, 3).forEach((b) => out.push((z === "" ? "blank" : "zero") + ": " + b));
      }
      // pro-retirement-plan with an age and nothing else
      if (slug === "pro-retirement-plan") __BAD(TB.pro.retire({ age: 30, retAge: 60 }, TB.tax.YEAR)).slice(0, 3).forEach((b) => out.push("age only: " + b));
      return out;
    }, rel);
    check("no NaN in the sum|" + rel, !nums.length, rel + ": " + nums.join("; "));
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
      else console.log("FIXED? " + r.key.replace(/\|/g, " / ") + "\n     " + fx + "\n     It passes now: remove its FIXME entry in tests/pension_crosscheck.js.");
    } else if (!r.ok) { fails++; console.log("FAIL " + r.key.replace(/\|/g, " / ") + ": " + r.detail); }
  }
  Object.keys(FIXME).filter((k) => !seen.has(k)).forEach((k) => console.log("FIXME entry matches no check (remove it): " + k));
  if (process.argv.includes("-v")) console.log("\n" + log.join("\n"));
  console.log(`pension cross-check: ${Object.keys(pages).length} pages; ${results.length} checks, ${fails} failed, ${skipped} known-bug checks skipped (FIXME above)`);
  process.exit(fails ? 1 : 0);
})();
