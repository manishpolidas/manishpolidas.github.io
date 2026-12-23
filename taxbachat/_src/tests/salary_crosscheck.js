// The same salary, structure and lump sum give the same HRA exemption, tax and take-home on the salary pages that the
// other cross-checks leave out, tax year 2026-27. The reference is the income tax calculator (TB.calc, "ITC" below).
//   1. The eight HRA cities. Rule 279(1) of the Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026), Table, Sl. No. 1:
//      "Mumbai, Kolkata, Hyderabad, Pune, Bengaluru, Delhi, Chennai, Ahmedabad" at 50% of salary, "Any other place" 40%.
//      Every page whose form has a city choice names all eight in the form, so nobody in Gurugram, Noida or Thane picks
//      "Big 8 city" by mistake.
//   2. HRA, one pay structure on every page that works it out: hra-calculator (with DA, and a year split between a
//      big city and elsewhere, rule 279(2)(a) "relevant period"), salary-slip-decoder (with DA), payslip-checker
//      (basic with DA), in-hand-salary-calculator, salary-structure-optimiser (its "usual structure") and old-vs-new.
//      The exemption is the least of the three limits worked here from the rule; the old-regime tax is ITC's with
//      that exemption typed in as "HRA exemption" (and the page's own PF under 80C).
//   3. One CTC, three pages: in-hand-salary-calculator turns the CTC into basic, HRA, special allowance, PF and
//      professional tax; payslip-checker gets that month's slip (×12) and salary-slip-decoder the year's lines. Tax in
//      each regime, the HRA exemption, the TDS a month and the take-home must match. Also the decoder's own guess
//      from a CTC alone against the in-hand calculator on the same assumptions (basic half the CTC, PF on full basic).
//   4. Lump sums taxed as salary: the extra tax is ITC(salary + lump) − ITC(salary), old-regime deductions applied in
//      the old regime only (each page says "ignored in the new regime" or "old regime only"): bonus-tax-calculator,
//      salary-arrears-relief-calculator (tax with and without the arrears; its A × 1.04 within ₹2 of the difference),
//      full-and-final-settlement-calculator (the year's tax on salary + a bonus in the settlement) and
//      relocation-allowance-calculator (taxable part and extra tax), with its own rules: fares and goods on a transfer
//      with bills tax-free; a hotel up to 15 days on a transfer not valued, longer the lower of the bill and 24% of
//      salary for the days (rule 15(2) Table I Sl. No. 3); an employer deposit is an interest-free loan, not valued up
//      to ₹2,00,000 in the aggregate (rule 15(5) Table IV Sl. No. 1, column D(a)), above that interest at the SBI rate.
//   5. compare-job-offers (basic is half the fixed pay there, half the CTC with variable pay on the in-hand calculator, so
//      the in-hand calculator is given that basic; tax on salary, fixed pay in hand a month, tax on a joining bonus, variable pay at a share)
//      and salary-structure-optimiser (usual structure: tax and take-home; after: tax = ITC on what is left taxable)
//      against in-hand-salary-calculator and ITC.
//   6. two-employers-tax-calculator in the old regime with tax-free pay, deductions and other income: the combined
//      tax is ITC's; the standard deduction counted twice in TDS is one standard deduction; the two employers' TDS
//      added together is never more than the true tax.
// Already covered, so not repeated: HRA least-of-three on hra-calculator, old-vs-new, rent-to-parents and the planners
// (tests/deduction_crosscheck.js); the bonus month's TDS, two employers with salary only, payslip TDS × 12
// (tests/tds_salary_crosscheck.js); gratuity, leave and notice pay in the settlement (tests/retire_crosscheck.js); car,
// meal card and gifts (tests/perks_crosscheck.js); the pro planners (tests/pro_crosscheck.js).
// Known bugs and readings that need a decision are reported as SKIP with a FIXME and don't fail the run (pattern of
// tests/regime_crosscheck.js); once fixed, the test says so and the FIXME entry should be removed.
//   node taxbachat/_src/tests/salary_crosscheck.js [-v]      (build first; -v prints the figures)
const { chromium } = require("playwright");
const serve = require("./serve");

const TODAY = new Date("2026-12-18T12:00:00+05:30");   // tax year 2026-27, whatever the real clock or TB_TODAY says
const RG = ["new", "old"];
// Rule 279(1), Table, Sl. No. 1, column B (Bengaluru is "Bangalore" in rule 15's list of cities, so both spellings pass).
const RULE279 = ["Mumbai", "Kolkata", "Hyderabad", "Pune", "Bengaluru", "Delhi", "Chennai", "Ahmedabad"];
const LOAN_FREE = 200000;   // rule 15(5), Table IV, Sl. No. 1, column D(a): "not exceeding ₹2,00,000 in the aggregate"
// Pages with a city choice for HRA (every built page with a "city" segment, found on 23 Dec 2026).
const CITY_PAGES = ["compare-job-offers", "couple-tax-planner", "deduction-checker", "first-job-tax-calculator", "hra-calculator",
  "in-hand-salary-calculator", "it-employee-tax-planner", "missing-tax-benefits", "old-vs-new", "payroll-investment-declaration",
  "payslip-checker", "pro-family-multi-year-plan", "pro-investment-plan", "pro-life-events-plan", "pro-monthly-tax-plan",
  "pro-other-income-plan", "pro-plan-tracker", "pro-retirement-plan", "pro-salary-restructuring", "pro-scenario-compare",
  "regime-breakeven-finder", "rent-to-parents-calculator", "rent-vs-buy-calculator", "salary-hike-calculator", "salary-simulator",
  "salary-slip-decoder", "salary-structure-optimiser"];

// Known bugs: check key -> note. The check still runs; a pass prints "FIXED?" so the entry can go.
// Fixed on 23 Dec 2026 (round 62), with the regression cases below: old-regime deductions were taken off in the new regime
// on full-and-final-settlement, salary-arrears-relief, gratuity and leave-encashment (TB.leave.extraTax and the arrears
// page passed `ded`, which TB.tax.compute applies in both regimes); relocation-allowance valued a deposit over ₹20,000
// (the old rule 3(7)(i) figure) where rule 15 of the 2026 Rules leaves loans up to ₹2,00,000 alone; payslip-checker,
// compare-job-offers, first-job-tax-calculator, it-employee-tax-planner and payroll-investment-declaration offered
// "Big 8 city" without naming the eight.
const PRO_CITY = "FIXME (needs the pro pages' owner): the form offers \"8 big cities\" / \"One of the eight big cities\" without naming them " +
  "(rule 279: Mumbai, Kolkata, Hyderabad, Pune, Bengaluru, Delhi, Chennai, Ahmedabad). Someone in Gurugram, Noida or Thane can pick it and get a " +
  "50% limit for 40%: on basic ₹6 lakh, HRA ₹3.6 lakh and rent ₹4.8 lakh that is ₹3,00,000 tax-free instead of ₹2,40,000. Add the list as the city " +
  "segment's hint in tools/pro_*.py, as tools/pay.py does for the in-hand calculator";
const FIXME = {};
for (const s of ["pro-family-multi-year-plan", "pro-investment-plan", "pro-life-events-plan", "pro-monthly-tax-plan", "pro-other-income-plan",
  "pro-plan-tracker", "pro-retirement-plan", "pro-scenario-compare"]) FIXME["names the eight HRA cities|" + s] = PRO_CITY;

// Fills the page's form the way tests/run.js does, then runs its calculation.
const RUN = `window.__run = function (slug, inp) {
  var F = document.getElementById("tf");
  if (F && TB.T.setRows) TB.T.setRows(inp || {});
  var v = F ? TB.T.read(F) : { _given: {} };
  Object.keys(inp || {}).forEach(function (k) { v[k] = inp[k]; v._given[k] = inp[k] !== "" && inp[k] != null; });
  return TB.calc[slug](v);
};`;

const hraWant = (sal, hra, rent, metro) => (rent > 0 && hra > 0 ? Math.max(0, Math.min(hra, rent - 0.1 * sal, (metro ? 0.5 : 0.4) * sal)) : 0);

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
    await p.evaluate(RUN);
    return (pages[rel] = p);
  };
  const calc = async (slug, inp) => (await open(slug + "/")).evaluate(([s, x]) => {
    const r = __run(s, x);
    return r && r.empty ? { empty: r.emptySub } : { n: r.n, table: r.table ? (r.table.rows || []).map((x) => x.cells || x) : null };
  }, [slug, inp]);
  const results = [];   // {key, ok, detail}
  const check = (key, ok, detail) => results.push({ key, ok: !!ok, detail });
  const inr = (n) => (n < 0 ? "−" : "") + "₹" + Math.abs(Math.round(n)).toLocaleString("en-IN");
  const log = [];
  // ITC, both regimes. o: salary, hraex, c80, pt, odd (other old-regime deductions), oth (other income), enps, basic.
  const itc = async (o) => { const r = await calc("income-tax-calculator", o); return { new: r.n.newTax, old: r.n.oldTax }; };
  const L = await (await open("income-tax-calculator/")).evaluate(() => TB.tax.L);

  // ---- 1. the eight cities of rule 279, named in every form with a city choice
  for (const s of CITY_PAGES) {
    const p = await ctx.newPage();
    const r = await p.goto(base + s + "/", { waitUntil: "load" });
    if (!r || r.status() !== 200) { check("page loads|" + s, false, s + " didn't load"); await p.close(); continue; }
    const t = await p.evaluate(() => {
      const f = document.getElementById("tf") || document.querySelector("main form");
      return f && f.querySelector('[data-seg^="city"]') ? f.textContent : null;
    });
    await p.close();
    if (t == null) { check("has a city choice|" + s, false, s + ": no form with a city segment (remove it from CITY_PAGES if it was dropped)"); continue; }
    const miss = RULE279.filter((c) => !t.includes(c) && !(c === "Bengaluru" && t.includes("Bangalore")));
    check("names the eight HRA cities|" + s, !miss.length, s + ": the form's city choice doesn't name " + miss.join(", "));
  }

  // ---- 2. HRA: one structure on every page that works it out (yearly figures; sal = basic + DA)
  const HRA = [
    { id: "big city, 50% limit", basic: 600000, da: 0, hra: 360000, rent: 480000, metro: true, gross: 1500000 },
    { id: "elsewhere, 40% limit", basic: 600000, da: 0, hra: 360000, rent: 480000, metro: false, gross: 1500000 },
    { id: "rent limit", basic: 600000, da: 0, hra: 300000, rent: 300000, metro: true, gross: 1400000 },
    { id: "HRA limit", basic: 800000, da: 0, hra: 200000, rent: 600000, metro: true, gross: 1800000 },
    { id: "rent under 10%", basic: 800000, da: 0, hra: 200000, rent: 60000, metro: false, gross: 1800000 },
    { id: "basic + DA, elsewhere", basic: 500000, da: 100000, hra: 250000, rent: 400000, metro: false, gross: 1300000 },
    { id: "basic + DA, big city, high pay", basic: 1600000, da: 400000, hra: 1000000, rent: 1500000, metro: true, gross: 4200000 }
  ];
  const hraLog = [];
  for (const c of HRA) {
    const sal = c.basic + c.da, want = Math.round(hraWant(sal, c.hra, c.rent, c.metro)), city = c.metro ? "metro" : "other", special = c.gross - sal - c.hra;
    const ref = await itc({ salary: c.gross, hraex: want });
    const line = [c.id + ": want " + inr(want) + ", ITC old " + inr(ref.old)];
    const cmp = (page, ex, old, refOld) => {
      check("HRA exemption|" + c.id + "|" + page, Math.abs(ex - want) <= 1, page + ": " + inr(ex) + " tax-free, rule 279 gives " + inr(want) + " (salary " + inr(sal) + ", HRA " + inr(c.hra) + ", rent " + inr(c.rent) + ", " + city + ")");
      if (old != null) check("old-regime tax with HRA|" + c.id + "|" + page, old === refOld, page + ": old regime " + inr(old) + ", income-tax-calculator with " + inr(want) + " HRA exemption " + inr(refOld));
      line.push(page.replace(/-calculator|-checker|-decoder/, "") + " " + inr(ex) + "/" + (old == null ? "-" : inr(old)));
    };
    { const r = await calc("hra-calculator", { basic: c.basic, da: c.da, hra: c.hra, rent: c.rent, city, salary: c.gross, how: "year" }); cmp("hra-calculator", r.n.ex, r.n.oldTax, ref.old); }
    { const r = await calc("salary-slip-decoder", { basis: "year", basic: c.basic, da: c.da, hra: c.hra, special, rent: c.rent, city }); cmp("salary-slip-decoder", r.n.hraEx, r.n.taxOld, ref.old); }
    {
      const r = await calc("payslip-checker", { month: "2026-11", basic: sal / 12, hra: c.hra / 12, special: special / 12, oth: 0, pf: 0, pt: 0, tds: 0, odd: 0, net: 0,
        state: "", rent: c.rent, months: 12, bonus: 0, ded: 0, regime: "old", city });
      cmp("payslip-checker", r.n.hraEx || 0, r.n.annualTax, ref.old);
    }
    if (!c.da) {
      // in-hand: basic and HRA typed as the structure, CTC = gross (PF and gratuity outside it); its own PF is under 80C
      const r = await calc("in-hand-salary-calculator", { ctc: c.gross, basic: c.basic, hraPct: c.hra / c.basic * 100, pf: "full", pfIn: false, gratIn: false, state: "", city, rent: c.rent, regime: "old" });
      cmp("in-hand-salary-calculator", r.n.hraEx, r.n.taxOld, (await itc({ salary: c.gross, hraex: want, c80: r.n.eePf })).old);
      // optimiser, usual structure: CTC = gross + employer PF on full basic; its HRA now typed in
      const er = Math.round(0.12 * c.basic);
      const o = await calc("salary-structure-optimiser", { ctc: c.gross + er, regime: "old", city, rent: c.rent, basicpct: c.basic / (c.gross + er) * 100, pf: "full",
        other: 0, basic0: c.basic, hra0: c.hra, pt: 0, c80: 0, ded: 0, meals: 0, phone: 0, books: 0, lta: 0, car: 0, npsmax: false });
      const oref = (await itc({ salary: c.gross, hraex: want, c80: er })).old;
      check("old-regime tax with HRA|" + c.id + "|salary-structure-optimiser", o.n.taxBeforeOld === oref, "salary-structure-optimiser usual structure: old regime " + inr(o.n.taxBeforeOld) + ", income-tax-calculator with " + inr(want) + " HRA exemption and " + inr(er) + " PF " + inr(oref));
      line.push("optimiser -/" + inr(o.n.taxBeforeOld));
      // old-vs-new: typed in
      const p = await open("old-vs-new/");
      const v = await p.evaluate((c) => {
        const set = (id, x) => { const e = document.getElementById(id); e.value = x == null ? "" : String(x); e.dispatchEvent(new Event("input")); };
        document.querySelectorAll("main input").forEach((e) => { if (!/checkbox|radio|hidden/.test(e.type) && e.value) set(e.id, ""); });
        document.querySelector('[data-seg="city"] button[data-v="' + (c.metro ? "big" : "other") + '"]').click();
        set("basic", c.basic); set("hra", c.hra); set("rent", c.rent); set("gross", c.gross);
        const rs = (t) => +(t.replace(/[^\d]/g, "") || 0);
        const dt = [...document.querySelectorAll("#oldDl dt")].find((d) => d.textContent.trim() === "HRA exemption");
        return { ex: dt ? rs(dt.nextElementSibling.textContent) : 0, old: rs(document.getElementById("oldTax").textContent) };
      }, c);
      cmp("old-vs-new", v.ex, v.old, ref.old);
    }
    hraLog.push(line.join("; "));
  }
  // a year split between a big city and elsewhere: each stretch on its own salary, HRA and rent (rule 279(2)(a))
  {
    const c = { basic: 720000, hra: 360000, rentM: 35000 };
    const half = (m) => hraWant(c.basic / 2, c.hra / 2, c.rentM * 6, m);
    const want = Math.round(half(true)) + Math.round(half(false));
    const r = await calc("hra-calculator", { how: "rows", basic: c.basic, da: 0, hra: c.hra, salary: 1500000, pm_1: 6, pr_1: c.rentM, pc_1: "metro", pm_2: 6, pr_2: c.rentM, pc_2: "other" });
    check("HRA exemption|six months in a big city, six elsewhere|hra-calculator", r.n && Math.abs(r.n.ex - want) <= 1,
      "hra-calculator: " + (r.n ? inr(r.n.ex) : r.empty) + ", each half-year worked on its own gives " + inr(want));
    hraLog.push("split year: want " + inr(want) + ", hra-calculator " + (r.n ? inr(r.n.ex) : r.empty));
  }

  // ---- 3. one CTC: in-hand calculator, payslip checker, slip decoder
  const ctcLog = [];
  for (const ctc of [900000, 1500000, 2800000, 6000000]) for (const pf of ["cap", "full"]) for (const [city, rent] of [["metro", 420000], ["other", 0]]) for (const state of ["", "MH"]) {
    const id = inr(ctc) + ", PF " + pf + ", " + city + (rent ? " rent " + inr(rent) : "") + (state ? ", " + state : "");
    const ih = {};
    for (const rg of RG) ih[rg] = (await calc("in-hand-salary-calculator", { ctc, pf, pfIn: true, gratIn: true, state, city, rent, regime: rg })).n;
    const n = ih.new, tax = { new: n.taxNew, old: n.taxOld }, take = { new: ih.new.inhandYear, old: ih.old.inhandYear };
    const sd = (await calc("salary-slip-decoder", { basis: "year", basic: n.basic, hra: n.hra, special: n.special, epfer: n.erPf, epfee: n.eePf, grat: n.grat, pt: n.pt, rent, city, ctc })).n;
    const line = [id + ": gross " + inr(n.gross) + ", basic " + inr(n.basic) + ", HRA " + inr(n.hra) + ", PF " + inr(n.eePf) + ", PT " + inr(n.pt)];
    for (const rg of RG) {
      const ps = (await calc("payslip-checker", { month: "2026-11", basic: n.basic / 12, hra: n.hra / 12, special: n.special / 12, oth: 0, pf: n.eePf / 12, pt: n.pt / 12,
        tds: 0, odd: 0, net: 0, state: "", rent, months: 12, bonus: 0, ded: 0, regime: rg, city })).n;
      check("same tax|" + id + "|" + rg + "|payslip-checker", ps.annualTax === tax[rg], "payslip-checker " + inr(ps.annualTax) + ", in-hand-salary-calculator " + inr(tax[rg]));
      check("same TDS a month|" + id + "|" + rg + "|payslip-checker", ps.tdsExpected === Math.round(tax[rg] / 12), "payslip-checker " + inr(ps.tdsExpected) + " a month, in-hand " + inr(tax[rg] / 12));
      const net = ps.netExpected - ps.tdsExpected, ihm = rg === "new" ? n.inhandNew : n.inhandOld;
      check("same take-home a month|" + id + "|" + rg + "|payslip-checker", Math.abs(net - ihm) <= 1, "payslip-checker net " + inr(net) + ", in-hand " + inr(ihm));
      if (rg === "old" && rent) check("same HRA exemption|" + id + "|payslip-checker", Math.abs((ps.hraEx || 0) - n.hraEx) <= 1, "payslip-checker " + inr(ps.hraEx || 0) + ", in-hand " + inr(n.hraEx));
      const st = rg === "new" ? sd.taxNew : sd.taxOld, sk = rg === "new" ? sd.takeNew : sd.takeOld;
      check("same tax|" + id + "|" + rg + "|salary-slip-decoder", st === tax[rg], "salary-slip-decoder " + inr(st) + ", in-hand-salary-calculator " + inr(tax[rg]));
      check("same take-home a year|" + id + "|" + rg + "|salary-slip-decoder", Math.abs(sk - take[rg]) <= 1, "salary-slip-decoder " + inr(sk) + ", in-hand " + inr(take[rg]));
      line.push(rg + " tax " + inr(tax[rg]) + " take " + inr(take[rg]) + " (slip " + inr(ps.annualTax) + ", decoder " + inr(st) + "/" + inr(sk) + ")");
    }
    if (rent) check("same HRA exemption|" + id + "|salary-slip-decoder", Math.abs(sd.hraEx - n.hraEx) <= 1, "salary-slip-decoder " + inr(sd.hraEx) + ", in-hand " + inr(n.hraEx));
    // and both against ITC on the in-hand calculator's own lines
    const ref = await itc({ salary: n.gross + Math.max(0, n.erPf - L.retireCap), hraex: Math.round(n.hraEx), c80: n.eePf, pt: n.pt });
    for (const rg of RG) check("tax = income-tax-calculator|" + id + "|" + rg + "|in-hand-salary-calculator", Math.abs(tax[rg] - ref[rg]) <= 1,
      "in-hand " + inr(tax[rg]) + ", income-tax-calculator on gross " + inr(n.gross) + " (HRA exemption, PF under 80C, PT in the old regime) " + inr(ref[rg]));
    ctcLog.push(line.join("; "));
  }
  // the decoder's guess from a CTC alone (basic half the CTC, PF and gratuity on it, HRA 50% or 40% of basic)
  for (const ctc of [1200000, 2500000]) for (const city of ["metro", "other"]) {
    const n = (await calc("in-hand-salary-calculator", { ctc, pf: "full", pfIn: true, gratIn: true, state: "", city, rent: 0, regime: "new" })).n;
    const sd = (await calc("salary-slip-decoder", { basis: "year", ctc, city })).n;
    check("CTC alone|" + inr(ctc) + " " + city + "|salary-slip-decoder", sd.est === 1 && sd.gross === n.gross && sd.hraA === n.hra && sd.taxNew === n.taxNew && sd.taxOld === n.taxOld,
      "decoder from a CTC alone: gross " + inr(sd.gross) + ", HRA " + inr(sd.hraA) + ", tax " + inr(sd.taxNew) + "/" + inr(sd.taxOld) + "; in-hand (basic 50%, PF on full basic): gross " +
      inr(n.gross) + ", HRA " + inr(n.hra) + ", tax " + inr(n.taxNew) + "/" + inr(n.taxOld));
  }

  // ---- 4. lump sums taxed as salary: the extra tax is ITC's difference; old-regime deductions only in the old regime
  const lumpLog = [];
  const DED = 150000;
  for (const sal of [900000, 1500000, 3000000, 5200000]) for (const lump of [100000, 400000]) for (const rg of RG) {
    const id = inr(sal) + " + " + inr(lump) + ", " + rg;
    const r0 = await itc({ salary: sal, odd: DED }), r1 = await itc({ salary: sal + lump, odd: DED });
    const t0 = r0[rg], t1 = r1[rg], want = t1 - t0;
    const b = (await calc("bonus-tax-calculator", { salary: sal, bonus: lump, regime: rg, ded: DED, nps: 0, enps: 0 })).n;
    check("lump sum tax|" + id + "|bonus-tax-calculator", b.base === t0 && b.withB === t1 && b.extra === want,
      "bonus-tax-calculator: " + inr(b.base) + " → " + inr(b.withB) + " (extra " + inr(b.extra) + "); income-tax-calculator " + inr(t0) + " → " + inr(t1) + " (" + inr(want) + ")");
    const a = (await calc("salary-arrears-relief-calculator", { sal, ded: DED, regime: rg, yr_1: "2025-26", arr_1: lump, inc_1: 1000000, rg_1: "new" })).n;
    check("lump sum tax|" + id + "|salary-arrears-relief-calculator", a.taxWithout === t0 && a.taxWith === t1 && Math.abs(Math.round(a.A * 1.04) - want) <= 2,
      "salary-arrears-relief-calculator: " + inr(a.taxWithout) + " → " + inr(a.taxWith) + ", A " + inr(a.A) + " before cess; income-tax-calculator " + inr(t0) + " → " + inr(t1));
    const f = (await calc("full-and-final-settlement-calculator", { emp: "pvt", gross: 100000, basic: 40000, dpaid: 0, dmonth: 30, leaveD: 0, grat: 0, bonus: lump, npay: 0, sep: "none",
      sepAmt: 0, nreq: 0, nserved: 0, claw: 0, pf: 0, pt: 0, tds: 0, sal, regime: rg, ded: DED, oth: 0, joined: "", lastday: "" })).n;
    check("lump sum tax|" + id + "|full-and-final-settlement-calculator", f.taxable === lump && f.tds === t1,
      "full-and-final-settlement-calculator: taxable " + inr(f.taxable) + ", the year's tax " + inr(f.tds) + "; income-tax-calculator on " + inr(sal + lump) + " " + inr(t1));
    const x = (await calc("relocation-allowance-calculator", { kind: "transfer", mode: "bills", bills: true, travel: 0, goods: 0, insur: 0, hotel: 0, hotel_days: 0, lump, lump_spent: 0,
      brok: 0, deposit: 0, bonus: 0, repaid: 0, salary: sal, regime: rg, ded: DED, age: 30 })).n;
    check("lump sum tax|" + id + "|relocation-allowance-calculator", x.taxable === lump && x.extra === want,
      "relocation-allowance-calculator: taxable " + inr(x.taxable) + ", extra tax " + inr(x.extra) + "; income-tax-calculator " + inr(want));
    lumpLog.push(id + ": ITC " + inr(t0) + " → " + inr(t1) + "; bonus " + inr(b.extra) + ", arrears " + inr(a.taxWith - a.taxWithout) + ", F&F " + inr(f.tds - t0) + ", relocation " + inr(x.extra));
  }
  // relocation's own rules (salary ₹18 lakh, new regime)
  {
    const S = 1800000, base0 = { kind: "transfer", mode: "bills", bills: true, travel: 0, goods: 0, insur: 0, hotel: 0, hotel_days: 0, lump: 0, lump_spent: 0, brok: 0,
      deposit: 0, bonus: 0, repaid: 0, salary: S, regime: "new", ded: 0, age: 30 };
    const R = async (o) => (await calc("relocation-allowance-calculator", Object.assign({}, base0, o))).n;
    const cases = [
      ["fares and goods on a transfer, with bills", { travel: 40000, goods: 60000, insur: 5000 }, 0],
      ["fares and goods, cash allowance without bills", { travel: 40000, goods: 60000, mode: "cash", bills: false }, 100000],
      ["fares and goods on joining a new job", { travel: 40000, goods: 60000, kind: "join" }, 100000],
      ["hotel 15 days on a transfer", { hotel: 90000, hotel_days: 15 }, 0],
      ["hotel 16 days on a transfer", { hotel: 150000, hotel_days: 16 }, Math.min(150000, Math.round(0.24 * S * 16 / 365))],
      ["hotel 10 days on joining", { hotel: 90000, hotel_days: 10, kind: "join" }, Math.min(90000, Math.round(0.24 * S * 10 / 365))],
      ["deposit ₹1,50,000 (a loan under ₹2 lakh)", { deposit: 150000, rate: 9, deposit_months: 12 }, 0],
      ["deposit ₹2,00,000 (on the limit)", { deposit: LOAN_FREE, rate: 9, deposit_months: 12 }, 0],
      ["deposit ₹3,00,000 for 12 months at 9%", { deposit: 300000, rate: 9, deposit_months: 12 }, 27000],
      ["deposit ₹3,00,000 for 6 months at 9%", { deposit: 300000, rate: 9, deposit_months: 6 }, 13500],
      ["brokerage", { brok: 50000 }, 50000]
    ];
    for (const [id, o, want] of cases) {
      const n = await R(o);
      check("relocation item|" + id + "|relocation-allowance-calculator", n && n.taxable === want, "relocation-allowance-calculator: " + (n ? inr(n.taxable) : "no result") + " taxable, wanted " + inr(want));
      lumpLog.push("relocation " + id + ": taxable " + (n ? inr(n.taxable) : "-") + " (want " + inr(want) + ")");
    }
  }

  // ---- 5. compare-job-offers and salary-structure-optimiser against the in-hand calculator and ITC
  const offLog = [];
  const rowOf = (t, re) => { const r = (t || []).find((x) => re.test(String(x[0]))); return r ? r.slice(1) : null; };
  for (const rg of RG) for (const [A, B] of [[1000000, 1600000], [2400000, 4000000]]) {
    const city = "metro", rent = 360000, JOIN = 300000, VR = 400000;
    const o = await calc("compare-job-offers", { regime: rg, incl: true, basicPct: "", other80c: 0, dedOther: 0,
      name_1: "A", fixed_1: A, vr_1: 0, pay_1: "", join_1: JOIN, claw_1: 0, stock_1: 0, ben_1: 0, pf_1: "cap", state_1: "", city_1: city, rent_1: rent,
      name_2: "B", fixed_2: B, vr_2: VR, pay_2: 50, join_2: 0, claw_2: 0, stock_2: 0, ben_2: 0, pf_2: "cap", state_2: "", city_2: city, rent_2: rent });
    if (!o.table) { check("result|" + rg + "|compare-job-offers", false, "compare-job-offers gave no result: " + o.empty); continue; }
    const taxRow = rowOf(o.table, /^Tax a year on salary/), monRow = rowOf(o.table, /^Fixed pay in hand a month/), joinRow = rowOf(o.table, /^Joining bonus after tax/);
    for (const [k, F, vr, pay] of [[0, A, 0, 100], [1, B, VR, 50]]) {
      const ih = (await calc("in-hand-salary-calculator", { ctc: F + vr, varT: vr, varPct: pay, basic: Math.round(F / 2), pf: "cap", pfIn: true, gratIn: true, state: "", city, rent, regime: rg })).n;
      const id = inr(F) + (vr ? " + variable " + inr(vr) + " at " + pay + "%" : "") + ", " + rg;
      const ref = await itc({ salary: ih.gross + vr * pay / 100, hraex: Math.round(ih.hraEx), c80: ih.eePf });
      check("tax on salary|" + id + "|compare-job-offers", Math.abs(-taxRow[k] - ref[rg]) <= 1, "compare-job-offers " + inr(-taxRow[k]) + ", income-tax-calculator " + inr(ref[rg]) + " on " + inr(ih.gross + vr * pay / 100));
      const ihm = rg === "new" ? ih.inhandNew : ih.inhandOld;
      check("fixed pay in hand a month|" + id + "|compare-job-offers", Math.abs(monRow[k] - ihm) <= 1, "compare-job-offers " + inr(monRow[k]) + ", in-hand-salary-calculator " + inr(ihm));
      if (k === 0) {
        const r1 = await itc({ salary: ih.gross + JOIN, hraex: Math.round(ih.hraEx), c80: ih.eePf });
        const jt = JOIN - joinRow[0], want = r1[rg] - ref[rg];
        check("tax on a joining bonus|" + id + "|compare-job-offers", Math.abs(jt - want) <= 1, "compare-job-offers " + inr(jt) + " on a " + inr(JOIN) + " joining bonus, income-tax-calculator " + inr(want));
      }
      offLog.push("offer " + id + ": tax " + inr(-taxRow[k]) + " (ITC " + inr(ref[rg]) + "), a month " + inr(monRow[k]) + " (in-hand " + inr(ihm) + ")");
    }
  }
  for (const ctc of [1300000, 2400000, 4500000]) for (const rg of RG) for (const [city, rent] of [["metro", 480000], ["other", 0]]) {
    const id = inr(ctc) + ", " + rg + ", " + city;
    const ih = (await calc("in-hand-salary-calculator", { ctc, pf: "cap", pfIn: true, gratIn: true, state: "MH", city, rent, regime: rg })).n;
    const op = (await calc("salary-structure-optimiser", { ctc, regime: rg, city, rent, basicpct: 50, pf: "ceil", other: ih.grat, basic0: "", hra0: "", pt: ih.pt, c80: 0, ded: 0,
      meals: 0, phone: 0, books: 0, lta: 0, car: 0, npsmax: false })).n;
    const ihTax = rg === "new" ? ih.taxNew : ih.taxOld, opTax = rg === "new" ? op.taxBeforeNew : op.taxBeforeOld, ihm = rg === "new" ? ih.inhandNew : ih.inhandOld;
    check("usual structure tax|" + id + "|salary-structure-optimiser", opTax === ihTax, "optimiser usual structure " + inr(opTax) + ", in-hand-salary-calculator " + inr(ihTax));
    check("usual structure take-home a month|" + id + "|salary-structure-optimiser", Math.abs(op.takeBefore - ihm) <= 1, "optimiser " + inr(op.takeBefore) + ", in-hand " + inr(ihm));
    // after: ITC on the salary left taxable, with the employer NPS it adds
    const left = ctc - ih.grat - op.erPF - op.gifts - op.meal - op.phone - op.lta;
    const ref = await itc({ salary: left, hraex: rg === "old" ? op.hra : 0, c80: op.erPF, pt: ih.pt, enps: op.enps, basic: op.basic });
    const opAfter = rg === "new" ? op.taxAfterNew : op.taxAfterOld;
    check("suggested structure tax|" + id + "|salary-structure-optimiser", opAfter === ref[rg],
      "optimiser after " + inr(opAfter) + " (gifts " + inr(op.gifts) + ", employer NPS " + inr(op.enps) + (op.hra ? ", HRA " + inr(op.hra) : "") + "); income-tax-calculator on " + inr(left) + ": " + inr(ref[rg]));
    offLog.push("optimiser " + id + ": usual " + inr(opTax) + " (in-hand " + inr(ihTax) + "), after " + inr(opAfter) + " (ITC " + inr(ref[rg]) + ")");
  }

  // ---- 6. two employers, old regime with tax-free pay, deductions and other income
  for (const [s1, s2, ex, ded, oth] of [[600000, 900000, 200000, 150000, 50000], [1800000, 1200000, 300000, 200000, 0], [400000, 500000, 0, 150000, 100000]]) {
    const id = inr(s1) + " + " + inr(s2) + ", exempt " + inr(ex) + ", deductions " + inr(ded) + ", other " + inr(oth);
    const t = (await calc("two-employers-tax-calculator", { sal1: s1, sal2: s2, tds1: 0, tds2: 0, left: 4, regime: "old", other: oth, exempt: ex, ded, senior: false, pay: "" })).n;
    const ref = (await itc({ salary: s1 + s2, hraex: ex, odd: ded, oth })).old;
    check("combined tax|" + id + "|two-employers-tax-calculator", t.total === ref, "two-employers " + inr(t.total) + ", income-tax-calculator " + inr(ref));
    check("one standard deduction lost|" + id + "|two-employers-tax-calculator", t.lost === L.stdOld, "two-employers says " + inr(t.lost) + " was counted twice, the old standard deduction is " + inr(L.stdOld));
    check("TDS of the two no more than the tax|" + id + "|two-employers-tax-calculator", t.sep <= t.total, "each employer on its own: " + inr(t.sep) + " together, true tax " + inr(t.total));
    lumpLog.push("two employers " + id + ": " + inr(t.total) + " (ITC " + inr(ref) + "), separately " + inr(t.sep));
  }
  // and a deduction typed in the new regime is ignored there (the regression for TB.leave.extraTax and the arrears page)
  for (const sal of [1500000, 3000000]) {
    const t0 = (await itc({ salary: sal })).new, t1 = (await itc({ salary: sal + 200000 })).new;
    const a = (await calc("salary-arrears-relief-calculator", { sal, ded: 300000, regime: "new", yr_1: "2025-26", arr_1: 200000, inc_1: 1000000, rg_1: "new" })).n;
    const f = (await calc("full-and-final-settlement-calculator", { emp: "pvt", gross: 100000, basic: 40000, dpaid: 0, dmonth: 30, bonus: 200000, sep: "none", nreq: 0, nserved: 0,
      sal, regime: "new", ded: 300000, tds: 0 })).n;
    check("old-regime deductions ignored in the new regime|" + inr(sal) + "|salary-arrears-relief-calculator", a.taxWithout === t0 && a.taxWith === t1,
      "with ₹3,00,000 typed under 'Deductions in the old regime', new regime: " + inr(a.taxWithout) + " → " + inr(a.taxWith) + "; income-tax-calculator " + inr(t0) + " → " + inr(t1));
    check("old-regime deductions ignored in the new regime|" + inr(sal) + "|full-and-final-settlement-calculator", f.tds === t1,
      "with ₹3,00,000 typed under 'Deductions in the old regime', new regime tax " + inr(f.tds) + "; income-tax-calculator " + inr(t1));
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
      else console.log("FIXED? " + r.key.replace(/\|/g, " / ") + "\n     " + fx + "\n     It passes now: remove its FIXME entry in tests/salary_crosscheck.js.");
    } else if (!r.ok) { fails++; console.log("FAIL " + r.key.replace(/\|/g, " / ") + ": " + r.detail); }
  }
  Object.keys(FIXME).filter((k) => !seen.has(k)).forEach((k) => console.log("FIXME entry matches no check (remove it): " + k));
  if (process.argv.includes("-v")) {
    console.log("\nHRA (exemption / old-regime tax):\n  " + hraLog.join("\n  "));
    console.log("\nOne CTC, three pages:\n  " + ctcLog.join("\n  "));
    console.log("\nLump sums and two employers:\n  " + lumpLog.join("\n  "));
    console.log("\nOffers and the optimiser:\n  " + offLog.join("\n  "));
  }
  console.log(`salary cross-check: ${CITY_PAGES.length} city forms, ${HRA.length + 1} HRA cases, 32 CTC structures, 16 lump sums × 4 pages; ` +
    `${results.length} checks, ${fails} failed, ${skipped} known-bug checks skipped (FIXME above)`);
  process.exit(fails ? 1 : 0);
})();
