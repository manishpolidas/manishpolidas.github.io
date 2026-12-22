// The same vehicle loan, the same car and the same salary give the same figures on every vehicle page, tax year 2026-27.
//   emi-calculator                        loan-emi.js       EMI, interest, year-by-year and month-by-month schedule
//   vehicle-loan-emi-calculator           veh-b-emi.js      the same, from the on-road price less the down payment
//   vehicle-loan-eligibility-calculator   veh-b-elig.js     the EMI the income allows (FOIR), the loan it supports
//   vehicle-loan-prepayment-calculator    veh-m-prepay.js   interest saved by a prepayment, charges, new tenure
//   vehicle-loan-balance-transfer-calc.   veh-m-bt.js       old EMI, new EMI, the saving and the costs of moving
//   vehicle-loan-offer-comparison         veh-m-offers.js   EMI, interest and the effective yearly cost of an offer
//   vehicle-down-payment-planner          veh-b-down.js     the loan and EMI left after the down payment
//   vehicle-total-cost-of-ownership       veh-o-tco.js      fall in value + interest + running costs
//   car-buy-lease-or-cash-calculator      veh-o-buy.js      cash, loan or an employer lease over the same years
//   ev-vs-petrol-cost-calculator          veh-o-ev.js       EMI, interest and fall in value of each kind of car
//   car-loan-tax-calculator               loan-car.js       EMI, interest, business deductions, buy against lease
//   ev-tax-benefit-calculator             loan-ev.js        the EV loan interest deduction (old regime only), the
//                                                           EV perquisite, 40% depreciation
//   company-car-perquisite-calculator     allow-car.js      the rule 15(3) value of a company car and its tax
// Each page's calculator (TB.calc[slug]) is run on its own form defaults overlaid with the inputs below. Checks:
//   1. EMI, total interest and the schedule (year by year, and month by month to the paisa) agree for three loans,
//      and with the EMI formula worked here.
//   2. Prepayments: the prepayment page agrees with a schedule worked month by month in this test and with the EMI
//      calculator's prepayment; balance transfer and offers agree with the EMI calculator.
//   3. Eligibility: the EMI room is income × FOIR − existing EMIs, and the EMI calculator gives that EMI on the
//      largest loan; the price check, the EMI page and the down payment planner find the same loan and EMI.
//   4. Ownership: total cost = sum of its parts = cash paid + loan still owed − resale; resale and interest agree
//      between total cost of ownership, cash-loan-lease and EV-or-petrol; buy-against-lease agrees between
//      cash-loan-lease and car-loan-tax.
//   5. Tax: the EV loan interest deduction (cap and sanction dates read from loan-ev.js) is year-1 interest from the
//      EMI calculator, capped, and moves only the old-regime tax; the car perquisite is TB.loan.perq on every page
//      that values it, and its tax agrees between the perquisite and EV pages; EV and petrol depreciation agree
//      between car-loan-tax and the EV page.
//   6. Blank, zero and cleared fields never show NaN, Infinity, undefined or "−₹0" on any page.
// Known bugs are reported as SKIP with a FIXME and don't fail the run (pattern of tests/regime_crosscheck.js); once
// fixed, the test says so and the FIXME entry should be removed.
//   node taxbachat/_src/tests/vehicle_crosscheck.js [-v]      (build first)
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");

const TODAY = new Date("2026-12-18T12:00:00+05:30");   // tax year 2026-27, whatever the real clock or TB_TODAY says
const STATIC = path.join(__dirname, "..", "static", "t");
const src = (f) => fs.readFileSync(path.join(STATIC, f), "utf8");
// Figures read from the page code, so a change there moves the test with it.
const EV_SRC = src("loan-ev.js"), CAR_SRC = src("allow-car.js"), ELIG_SRC = src("veh-b-elig.js");
const pick = (s, re, what) => { const m = re.exec(s); if (!m) throw new Error("can't find " + what + " in the page code: update the test"); return m[1]; };
const EEB_CAP = +pick(EV_SRC, /CAP = (\d+)/, "the EV loan interest cap (CAP)");
const EEB_FROM = pick(EV_SRC, /FROM = "(\d{4}-\d{2}-\d{2})"/, "the first sanction date (FROM)");
const EEB_TO = pick(EV_SRC, /TO = "(\d{4}-\d{2}-\d{2})"/, "the last sanction date (TO)");
const PERQ_FLOOR = +pick(CAR_SRC, /v\.salary <= (\d+)/, "the salary up to which a company car isn't a perk");
const FOIR_DEF = +pick(ELIG_SRC, /v\._given\.foir \? v\.foir : (\d+)/, "the default FOIR");
const dayShift = (iso, d) => { const t = new Date(iso + "T00:00:00Z"); t.setUTCDate(t.getUTCDate() + d); return t.toISOString().slice(0, 10); };

// Three loans: a usual car loan, a shorter dearer one, and an interest-free one.
const LOANS = [
  { P: 800000, rate: 9.5, n: 60 },
  { P: 450000, rate: 11, n: 36 },
  { P: 300000, rate: 0, n: 24 }
];

// Known bugs: check key -> note. The check still runs; a pass prints "FIXED?" so the entry can go.
// The EV page values the vehicle after t years as price × (share kept after 5 years)^(t/5), the 5-year example falls
// averaged; total cost of ownership applies the yearly falls themselves (year 1, year 2, then the later rate each
// year). Same rates up to 5 years, so 5 years agrees; after that the EV page's car is worth less. On-road ₹10 lakh:
const EVDEP = "FIXME: ev-vs-petrol-cost-calculator (veh-o-ev.js cost(): ann = res5^(1/5)) and vehicle-total-cost-of-ownership (TB.vo.retain) give a different fall in value for the same vehicle and the same example rates beyond 5 years. ";
const FIXME = {
  "fall in value agrees|car|8 years|ev-vs-petrol against total cost of ownership": EVDEP + "Car (15/12/10%), 8 years: EV page ₹6,21,028, total cost of ownership ₹6,02,482 (₹18,546 apart).",
  "fall in value agrees|car|10 years|ev-vs-petrol against total cost of ownership": EVDEP + "Car, 10 years: EV page ₹7,02,657, total cost of ownership ₹6,78,011 (₹24,646 apart).",
  "fall in value agrees|two|8 years|ev-vs-petrol against total cost of ownership": EVDEP + "Two-wheeler (12/10/9%), 8 years: ₹5,62,116 against ₹5,50,248.",
  "fall in value agrees|two|10 years|ev-vs-petrol against total cost of ownership": EVDEP + "Two-wheeler, 10 years: ₹6,43,796 against ₹6,27,560.",
  "fall in value agrees|comm|8 years|ev-vs-petrol against total cost of ownership": EVDEP + "Commercial (15/12/12%), 8 years: ₹6,59,780 against ₹6,52,626.",
  "fall in value agrees|comm|10 years|ev-vs-petrol against total cost of ownership": EVDEP + "Commercial, 10 years: ₹7,40,164 against ₹7,30,993.",
  "car perquisite|salary ₹4,00,000|ev-tax-benefit against company-car-perquisite, value a year": "FIXME: at a salary of ₹4,00,000 company-car-perquisite says a car from the employer isn't a taxable perk (allow-car.js, 'rule 17': salary up to ₹4 lakh, not a director or substantial holder) and values it at ₹0, but ev-tax-benefit-calculator (loan-ev.js empCalc) still adds ₹60,000 a year (₹5,000 a month) to taxable pay and says so in its verdict. The tax is ₹0 either way at this salary (rebate), but the stated perquisite differs. car-loan-tax and car-buy-lease-or-cash don't apply the ₹4 lakh line to an employer lease either"
};

const PAGES = ["emi-calculator", "vehicle-loan-emi-calculator", "vehicle-loan-eligibility-calculator", "vehicle-loan-prepayment-calculator",
  "vehicle-loan-balance-transfer-calculator", "vehicle-loan-offer-comparison", "vehicle-down-payment-planner", "vehicle-total-cost-of-ownership",
  "car-buy-lease-or-cash-calculator", "ev-vs-petrol-cost-calculator", "car-loan-tax-calculator", "ev-tax-benefit-calculator", "company-car-perquisite-calculator"];

// ---- sums worked here, not taken from the site
const emiOf = (P, pct, n) => { const i = pct / 1200; if (!i) return P / n; const f = Math.pow(1 + i, n); return P * i * f / (f - 1); };
// Month by month: the EMI stays and the loan ends sooner ("ten"), or the EMI is reworked after each prepayment
// ("emi"); extra(m) is paid after EMI m (m = 0: today). The last scheduled EMI clears what rounding leaves.
function schedule(P, pct, n, extra, mode) {
  const i = pct / 1200;
  let bal = P, emi = emiOf(P, pct, n), interest = 0, months = 0, paid = 0, prepaid = 0;
  const e0 = extra ? Math.min(bal, extra(0) || 0) : 0;
  if (e0) { bal -= e0; prepaid += e0; if (mode === "emi") emi = emiOf(bal, pct, n); }
  for (let m = 1; bal > 0.005 && m <= 1200; m++) {
    const int = bal * i, pay = m === n ? bal + int : Math.min(emi, bal + int);
    bal = Math.max(0, bal - (pay - int)); if (bal < 0.005) bal = 0;
    const ex = extra && bal > 0 ? Math.min(bal, extra(m) || 0) : 0;
    if (ex) { bal -= ex; if (bal < 0.005) bal = 0; prepaid += ex; if (mode === "emi" && bal > 0) emi = emiOf(bal, pct, n - m); }
    interest += int; paid += pay; months = m;
  }
  return { interest, months, paid, prepaid };
}
// Share of the price left after t whole years, falling rates[min(year, last)] % a year.
const retain = (rates, t) => { let f = 1; for (let y = 1; y <= t; y++) f *= 1 - rates[Math.min(y - 1, rates.length - 1)] / 100; return f; };

// Blank and zero fields: a filled form for each page (ids typed in), the choices to try, and the result text checked.
const FILLED = {
  "emi-calculator": [{ amt: 800000, rate: 9.5, ten: 5, nrate: 10.5, nfrom: 2, pre: 100000, prey: 1, pyr: 20000 }],
  "vehicle-loan-emi-calculator": [{ ex: 1000000, rto: 80000, ins: 40000, acc: 20000, war: 10000, oth: 5000, dp: 200000, ltv: 85, rate: 9.5, ten: 5, pf: 1 }],
  "vehicle-loan-eligibility-calculator": [{ inc: 100000, co: 20000, emis: 10000, foir: 50, rate: 9.5, ten: 5, ltv: 85, dp: 200000, price: 1000000, rdp: 20, rten: 4, rcap: 10 }],
  "vehicle-loan-prepayment-calculator": [{ out: 400000, left: 36, rate: 10, once: 100000, at: 6, mon: 2000, yr: 10000, fee: 4, gst: 18, lock: 3, ret: 7 }],
  "vehicle-loan-balance-transfer-calculator": [{ out: 500000, rate: 12, left: 48, nrate: 10, nten: 48, pf: 1, fc: 3, gst: 18, oth: 2000 }],
  "vehicle-loan-offer-comparison": [{ price: 1000000, down: 200000, hold: 24, gst: 18, a_rate: 9, a_ten: 60, a_pf: 5000, a_df: 1000, a_disc: 0, a_ins: 20000, a_pc: 4,
    b_rate: 0, b_ten: 36, b_pf: 0, b_df: 0, b_disc: 30000, b_ins: 0, b_pc: 0 }],
  "vehicle-down-payment-planner": [{ price: 1000000, infl: 4, mo: 18, sav: 100000, ms: 10000, ret: 6, dpt: 20, rate: 9.5, ten: 5, ltv: 85 }],
  "vehicle-total-cost-of-ownership": [{ price: 800000, gst: 28, cess: 1, road: 10, reg: 5000, yrs: 5, down: 200000, rate: 9.5, ten: 5, fee: 1, ins: 30000, insdec: 10,
    km: 1000, eff: 15, fuel: 100, fuelup: 3, maint: 8000, maintup: 5, tyre: 16000, life: 40000, park: 1000 }],
  "car-buy-lease-or-cash-calculator": [
    { price: 1000000, yrs: 5, ret: 6, ins: 30000, maint: 10000, down: 200000, rate: 9.5, ten: 5, fee: 1, fore: 3, lease: 25000, lsec: 50000 },
    { price: 1000000, yrs: 5, ret: 6, ins: 30000, maint: 10000, down: 200000, rate: 9.5, ten: 5, lease: 25000, salary: 2400000, oded: 150000, lk: "emp" }],
  "ev-vs-petrol-cost-calculator": [{ km: 1000, lpct: 80, rate: 9.5, ten: 5, e_price: 1500000, e_sub: 50000, e_eff: 6, e_home: 8, e_pub: 18, e_share: 80, e_batt: 5000,
    e_maint: 8000, e_ins: 40000, p_price: 1200000, p_eff: 15, p_fuel: 100, p_maint: 15000, p_ins: 35000 }],
  "car-loan-tax-calculator": [
    { price: 1000000, down: 200000, rate: 9.5, ten: 5, run: 60000, lease: 25000, salary: 2400000, oded: 150000, yrs: 5 },
    { price: 1000000, down: 200000, rate: 9.5, ten: 5, run: 60000, share: 60, inc: 2000000, use: "work" }],
  "ev-tax-benefit-calculator": [
    { mode: "loan", out: 800000, rate: 9.5, left: 3, salary: 1500000, oded: 150000 },
    { mode: "emp", elease: 30000, salary: 2400000 },
    { mode: "biz", cost: 1500000, share: 60, inc: 2000000, yrs: 5 },
    { mode: "gst", gprice: 1500000 }],
  "company-car-perquisite-calculator": [
    { months: 12, salary: 1500000, k: 300000 },
    { months: 12, runc: 200000, lease: 300000, cost: 1000000, rec: 20000, salary: 1500000, use: "priv" },
    { months: 12, reimb: 150000, salary: 1500000, own: "me" }]
};

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ serviceWorkers: "block" });
  await ctx.clock.setFixedTime(TODAY);
  await ctx.route((u) => !u.href.startsWith(base.replace(/taxbachat\/$/, "")), (r) => r.abort());   // no network
  const errs = [], pages = {};
  for (const slug of PAGES) {
    const p = await ctx.newPage();
    p.on("pageerror", (e) => errs.push(slug + ": " + e.message));
    const r = await p.goto(base + slug + "/", { waitUntil: "load" });
    if (!r || r.status() !== 200) throw new Error(slug + " didn't load");
    await p.waitForTimeout(150);
    pages[slug] = p;
  }
  // A page's calculator on its own form defaults overlaid with inp (as tests/run.js does).
  const calc = (slug, inp) => pages[slug].evaluate(([slug, inp]) => {
    const F = document.getElementById("tf");
    if (TB.T.setRows) TB.T.setRows({});
    const v = TB.T.read(F);
    Object.keys(inp).forEach((k) => { v[k] = inp[k]; v._given[k] = inp[k] !== "" && inp[k] != null; });
    const r = TB.calc[slug](v);
    return JSON.parse(JSON.stringify(r, (k, x) => (typeof x === "number" && !isFinite(x) ? String(x) : x)));
  }, [slug, inp]);
  const inPage = (slug, fn, arg) => pages[slug].evaluate(fn, arg);

  const results = [];   // {key, ok, detail}
  const check = (key, ok, detail) => results.push({ key, ok: !!ok, detail: detail || "" });
  const inr = (n) => (n < 0 ? "−₹" : "₹") + Math.abs(Math.round(n)).toLocaleString("en-IN");
  const R = Math.round;
  const near = (a, b, tol) => typeof a === "number" && typeof b === "number" && Math.abs(a - b) <= (tol == null ? 0 : tol);
  const same = (key, got, want, tol, what) => check(key, near(got, want, tol), (what || "") + "got " + JSON.stringify(got) + ", wanted " + JSON.stringify(want) + (tol ? " (±" + tol + ")" : ""));
  const lk = (L) => inr(L.P) + " at " + L.rate + "% for " + L.n + " months";
  const table = [];

  // ---- 1. EMI, interest and the schedule for each loan
  const ref = {};
  for (const L of LOANS) {
    const k = lk(L), yrs = L.n / 12;
    const e = await calc("emi-calculator", { amt: L.P, rate: L.rate, ten: yrs, unit: "y" });
    const want = emiOf(L.P, L.rate, L.n);
    same("EMI formula|" + k, e.n.emi, R(want), 0, "emi-calculator: ");
    same("interest = EMIs − loan|" + k, e.n.interest, R(want * L.n - L.P), 1, "emi-calculator: ");
    // year rows: [label, paid, principal, interest, close]; month rows (csv): [m, pct, open, emi, interest, principal, extra, close]
    const years = e.table.rows.map((r) => ({ paid: r[1], principal: r[2], interest: r[3], close: r[r.length - 1] }));
    const months = e.csv.slice(1).map((r) => ({ m: r[0], open: r[2], emi: r[3], interest: r[4], principal: r[5], close: r[7] }));
    ref[k] = { e, years, months };
    const line = [k, "EMI " + e.n.emi, "interest " + e.n.interest];
    const agree = (page, field, got, want, tol) => { line.push(page.replace(/-calculator$/, "") + "=" + got); same("EMI and interest agree|" + k + "|" + page + " " + field, got, want, tol, page + " " + field + ": "); };
    const yearsAgree = (page, ys, cols) => {
      const bad = [];
      years.forEach((y, i) => cols.forEach((c) => { const g = ys[i] && ys[i][c]; if (!near(R(g), R(y[c]), 0)) bad.push("year " + (i + 1) + " " + c + " " + inr(g) + " vs " + inr(y[c])); }));
      check("year by year agrees|" + k + "|" + page, ys.length === years.length && !bad.length, page + ": " + ys.length + " years against " + years.length + "; " + bad.slice(0, 3).join("; "));
    };

    const ve = await calc("vehicle-loan-emi-calculator", { ex: L.P, dp: 0, ltv: 100, rate: L.rate, ten: yrs, unit: "y", pf: 0 });
    agree("vehicle-loan-emi-calculator", "EMI", ve.n.emi, e.n.emi);
    agree("vehicle-loan-emi-calculator", "interest", ve.n.interest, e.n.interest);
    same("EMI and interest agree|" + k + "|vehicle-loan-emi-calculator first-month interest", ve.n.first, R(months[0].interest), 0);
    same("EMI and interest agree|" + k + "|vehicle-loan-emi-calculator no-fee rate", ve.n.apr, L.rate, 0.005);
    yearsAgree("vehicle-loan-emi-calculator", ve.table.rows.filter((r) => r.cls === "hi").map((r) => ({ paid: r.cells[2], interest: r.cells[3], principal: r.cells[4], close: r.cells[5] })),
      ["paid", "interest", "principal", "close"]);
    {   // month by month, to the paisa: csv [m, open, emi, interest, principal, close]
      const vm = ve.csv.slice(1), bad = [];
      months.forEach((m, i) => { const r = vm[i]; if (!r || r[3] !== m.interest || r[5] !== m.close || r[2] !== m.emi) bad.push("EMI " + m.m + ": " + JSON.stringify(r) + " vs " + JSON.stringify(m)); });
      check("month by month agrees|" + k + "|vehicle-loan-emi-calculator", vm.length === months.length && !bad.length, vm.length + " months against " + months.length + "; " + bad.slice(0, 2).join("; "));
    }
    {   // the prepayment page's "as planned" columns, with a token prepayment so it has something to show
      const pp = await calc("vehicle-loan-prepayment-calculator", { out: L.P, left: L.n, rate: L.rate, once: 1000, at: 0, fee: 0 });
      agree("vehicle-loan-prepayment-calculator", "EMI", pp.n.emi0, e.n.emi);
      agree("vehicle-loan-prepayment-calculator", "interest", pp.n.interest0, e.n.interest);
      const bad = [];
      months.forEach((m, i) => { const c = pp.table.rows[i] && pp.table.rows[i].cells; const c2 = (x) => Math.round(x * 100) / 100;
        if (!c || c2(c[1]) !== m.emi || c2(c[2]) !== m.interest || c2(c[3]) !== m.close) bad.push("EMI " + m.m); });
      check("month by month agrees|" + k + "|vehicle-loan-prepayment-calculator", !bad.length, bad.length + " months differ, first " + bad.slice(0, 3).join(", "));
    }
    {
      const bt = await calc("vehicle-loan-balance-transfer-calculator", { out: L.P, rate: L.rate, left: L.n, nrate: L.rate, nten: L.n, pf: 0, fc: 0, oth: 0 });
      agree("vehicle-loan-balance-transfer-calculator", "EMI", bt.n.e0, e.n.emi);
      agree("vehicle-loan-balance-transfer-calculator", "interest (EMI × months − loan)", bt.n.totalOld - L.P, e.n.interest, 1);
      same("EMI and interest agree|" + k + "|vehicle-loan-balance-transfer-calculator same rate saves nothing", bt.n.saving, 0, 0);
      yearsAgree("vehicle-loan-balance-transfer-calculator", bt.table.rows.map((r) => ({ paid: r[1], interest: r[2], close: r[3] })), ["paid", "interest", "close"]);
    }
    {
      const of = await calc("vehicle-loan-offer-comparison", { price: L.P, down: 0, a_rate: L.rate, a_ten: L.n, b_rate: L.rate + 1, b_ten: L.n });
      agree("vehicle-loan-offer-comparison", "EMI", of.n.emi[0], e.n.emi);
      agree("vehicle-loan-offer-comparison", "interest", of.n.interest[0], e.n.interest, 1);
      const eff = (Math.pow(1 + L.rate / 1200, 12) - 1) * 100;
      same("EMI and interest agree|" + k + "|vehicle-loan-offer-comparison effective yearly cost", of.n.apr[0], Math.round(eff * 100) / 100, 0.011,
        "no fees: (1 + rate/12)^12 − 1 = " + eff.toFixed(4) + "%; ");
    }
    {
      const dp = await calc("vehicle-down-payment-planner", { price: L.P, mo: 0, sav: 0, ltv: 100, rate: L.rate, ten: yrs, unit: "y" });
      agree("vehicle-down-payment-planner", "EMI", dp.n.emi, e.n.emi);
      agree("vehicle-down-payment-planner", "interest (EMI × months − loan)", dp.n.int, e.n.interest, 1);
    }
    {
      const tc = await calc("vehicle-total-cost-of-ownership", { onroad: L.P, down: 0, rate: L.rate, ten: yrs, yrs: Math.ceil(yrs), km: 1000 });
      agree("vehicle-total-cost-of-ownership", "EMI", tc.n.emi, e.n.emi);
      agree("vehicle-total-cost-of-ownership", "interest", tc.n.interest, e.n.interest);
    }
    {
      const cb = await calc("car-buy-lease-or-cash-calculator", { price: L.P, down: 0, rate: L.rate, ten: yrs, yrs: Math.ceil(yrs) });
      agree("car-buy-lease-or-cash-calculator", "EMI", cb.n.emi, e.n.emi);
      agree("car-buy-lease-or-cash-calculator", "interest", cb.n.interest, e.n.interest);
    }
    {   // EV page: running cost ₹1 a km on 1 km a month (₹12 a year) and the price kept whole (resale 100%), so the
        // 5-year cost of a 5-year (or shorter) loan is its interest + 5 × ₹12
      const ev = await calc("ev-vs-petrol-cost-calculator", { km: 1, lpct: 100, rate: L.rate, ten: yrs, e_price: L.P, e_eff: 1, e_home: 1, e_res: 100,
        p_price: L.P, p_eff: 1, p_fuel: 1, p_res: 100 });
      agree("ev-vs-petrol-cost-calculator", "EMI", ev.n.e_emi, e.n.emi);
      agree("ev-vs-petrol-cost-calculator", "interest (5-year cost − running)", ev.n.e_t5 - 60, e.n.interest, 1);
    }
    {
      const ct = await calc("car-loan-tax-calculator", { price: L.P, down: 0, rate: L.rate, ten: yrs });
      agree("car-loan-tax-calculator", "EMI", ct.n.emi, e.n.emi);
      agree("car-loan-tax-calculator", "interest", ct.n.interest, e.n.interest);
      yearsAgree("car-loan-tax-calculator", ct.table.rows.map((r) => ({ paid: r[1], interest: r[2], principal: r[3], close: r[4] })), ["paid", "interest", "principal", "close"]);
    }
    {
      const et = await calc("ev-tax-benefit-calculator", { mode: "loan", sdate: "2022-08-15", out: L.P, rate: L.rate, left: yrs });
      agree("ev-tax-benefit-calculator", "EMI", et.n.emi, e.n.emi);
      agree("ev-tax-benefit-calculator", "year-1 interest", et.n.interest, R(years[0].interest));
      yearsAgree("ev-tax-benefit-calculator", et.table.rows.map((r) => ({ paid: r.cells[1], interest: r.cells[2], close: r.cells[3] })), ["paid", "interest", "close"]);
    }
    table.push(line.join("  "));
  }
  const S1 = ref[lk(LOANS[0])], L1 = LOANS[0];

  // ---- 2. prepayments, balance transfer and offers
  {
    const cases = [
      { what: "₹1,00,000 after EMI 12, EMI kept", pp: { once: 100000, at: 12 }, emi: { pre: 100000, prey: 1 }, x: (m) => (m === 12 ? 100000 : 0), mode: "ten" },
      { what: "₹1,00,000 after EMI 12, EMI lowered", pp: { once: 100000, at: 12, mode: "emi" }, emi: { pre: 100000, prey: 1, pmode: "emi" }, x: (m) => (m === 12 ? 100000 : 0), mode: "emi" },
      { what: "₹50,000 after every 12th EMI", pp: { yr: 50000 }, emi: { pyr: 50000 }, x: (m) => (m > 0 && m % 12 === 0 ? 50000 : 0), mode: "ten" },
      { what: "₹2,00,000 today", pp: { once: 200000, at: 0 }, emi: null, x: (m) => (m === 0 ? 200000 : 0), mode: "ten" },
      { what: "₹5,000 extra every month", pp: { mon: 5000 }, emi: null, x: (m) => (m >= 1 ? 5000 : 0), mode: "ten" }
    ];
    for (const L of LOANS.slice(0, 2)) for (const c of cases) {
      const k = lk(L) + "|" + c.what, fee = 3;
      const base = schedule(L.P, L.rate, L.n), mine = schedule(L.P, L.rate, L.n, c.x, c.mode);
      const pp = await calc("vehicle-loan-prepayment-calculator", Object.assign({ out: L.P, left: L.n, rate: L.rate, fee, gst: 18 }, c.pp));
      const gst = await inPage("vehicle-loan-prepayment-calculator", () => TB.T.read(document.getElementById("tf")).gst);
      same("prepayment saving, worked here|" + k + "|interest saved", pp.n.saved, R(base.interest - mine.interest), 1, "vehicle-loan-prepayment-calculator: ");
      same("prepayment saving, worked here|" + k + "|EMIs left", pp.n.months1, mine.months, 0, "vehicle-loan-prepayment-calculator: ");
      same("prepayment saving, worked here|" + k + "|prepaid", pp.n.prepaid, R(mine.prepaid), 1, "vehicle-loan-prepayment-calculator: ");
      same("prepayment saving, worked here|" + k + "|charges", pp.n.charges, R(mine.prepaid * fee / 100 * (1 + gst / 100)), 1,
        fee + "% of " + inr(mine.prepaid) + " + " + gst + "% GST; ");
      same("prepayment saving, worked here|" + k + "|net", pp.n.net, pp.n.saved - pp.n.charges, 1);
      if (c.emi) {
        const e = await calc("emi-calculator", Object.assign({ amt: L.P, rate: L.rate, ten: L.n / 12, unit: "y" }, c.emi));
        same("prepayment agrees with emi-calculator|" + k + "|interest saved", e.n.saved, pp.n.saved, 0, "emi-calculator against vehicle-loan-prepayment-calculator: ");
        same("prepayment agrees with emi-calculator|" + k + "|EMIs", e.n.months, pp.n.months1, 0, "emi-calculator against vehicle-loan-prepayment-calculator: ");
      }
    }
    // Part-way through: what is owed after 12 EMIs of the ₹8 lakh loan, and the EMI on it, as the EMI calculator has it
    const po = await calc("vehicle-loan-prepayment-calculator", { src: "orig", orig: L1.P, ten: L1.n, paid: 12, rate: L1.rate, once: 50000, at: 0 });
    same("owed after 12 EMIs|vehicle-loan-prepayment-calculator", po.n.out, R(S1.years[0].close), 0, "against emi-calculator's year-1 balance: ");
    same("EMI after 12 EMIs unchanged|vehicle-loan-prepayment-calculator", po.n.emi0, S1.e.n.emi, 0);

    // Balance transfer: a rate 1.5% lower, with a 3% foreclosure charge and 1% fee (plus GST, the page's default)
    const nr = L1.rate - 1.5, gst = await inPage("vehicle-loan-balance-transfer-calculator", () => TB.T.read(document.getElementById("tf")).gst);
    const bt = await calc("vehicle-loan-balance-transfer-calculator", { out: L1.P, rate: L1.rate, left: L1.n, nrate: nr, nten: L1.n, pf: 1, fc: 3, oth: 2000 });
    const eN = await calc("emi-calculator", { amt: L1.P, rate: nr, ten: L1.n / 12, unit: "y" });
    same("balance transfer agrees with emi-calculator|new EMI", bt.n.e1, eN.n.emi, 0);
    same("balance transfer agrees with emi-calculator|costs", bt.n.costs, R(L1.P * 4 / 100 * (1 + gst / 100) + 2000), 1, "(3% + 1%) of the loan + " + gst + "% GST + ₹2,000; ");
    same("balance transfer agrees with emi-calculator|saving = interest saved − costs", bt.n.saving, S1.e.n.interest - eN.n.interest - bt.n.costs, 2);

    // Offers: a 1% deducted fee. The EMI page's effective rate (nominal, from what you receive) and the offer page's
    // effective yearly cost are the same cash flows.
    const ve = await calc("vehicle-loan-emi-calculator", { ex: L1.P, dp: 0, ltv: 100, rate: L1.rate, ten: L1.n / 12, unit: "y", pf: 1 });
    const of = await calc("vehicle-loan-offer-comparison", { price: L1.P, down: 0, a_rate: L1.rate, a_ten: L1.n, a_pf: L1.P / 100, b_rate: L1.rate + 1, b_ten: L1.n });
    const effV = (Math.pow(1 + ve.n.apr / 1200, 12) - 1) * 100;
    same("fee in the effective rate agrees|vehicle-loan-emi-calculator against vehicle-loan-offer-comparison", of.n.apr[0], +effV.toFixed(2), 0.02,
      "EMI page " + ve.n.apr + "% nominal = " + effV.toFixed(3) + "% yearly; ");
  }

  // ---- 3. eligibility (FOIR), and the same price on the EMI page and the down payment planner
  {
    const inc = 100000, co = 20000, emis = 10000, foir = 50;
    const el = await calc("vehicle-loan-eligibility-calculator", { inc, co, emis, foir, rate: L1.rate, ten: L1.n / 12, unit: "y" });
    const room = (inc + co) * foir / 100;
    same("FOIR|EMI room", el.n.room, room, 0, "(income + co-applicant) × " + foir + "%: ");
    same("FOIR|largest EMI", el.n.maxEmi, room - emis, 0, "room − existing EMIs: ");
    const e = await calc("emi-calculator", { amt: el.n.maxLoan, rate: L1.rate, ten: L1.n / 12, unit: "y" });
    same("FOIR|emi-calculator EMI on the largest loan", e.n.emi, el.n.maxEmi, 1, "EMI on " + inr(el.n.maxLoan) + ": ");
    const blank = await calc("vehicle-loan-eligibility-calculator", { inc, co, emis, foir: "", rate: L1.rate, ten: L1.n / 12, unit: "y" });
    same("FOIR|blank uses the page's default " + FOIR_DEF + "%", blank.n.room, (inc + co) * FOIR_DEF / 100, 0);
    // A price: 10 lakh, lender funds 85%. Down payment 2 lakh (loan 8 lakh), then 50,000 (loan capped at 8.5 lakh).
    for (const dp of [200000, 50000]) {
      const k = "same price, down payment " + inr(dp);
      const c = await calc("vehicle-loan-eligibility-calculator", { inc, co, emis, foir, rate: L1.rate, ten: L1.n / 12, unit: "y", price: 1000000, dp, ltv: 85 });
      const v = await calc("vehicle-loan-emi-calculator", { ex: 1000000, dp, ltv: 85, rate: L1.rate, ten: L1.n / 12, unit: "y", pf: 0 });
      const d = await calc("vehicle-down-payment-planner", { price: 1000000, mo: 0, sav: dp, ltv: 85, rate: L1.rate, ten: L1.n / 12, unit: "y" });
      same("loan for a price|" + k + "|eligibility against vehicle-loan-emi", c.n.chkLoan, v.n.loan, 0);
      same("loan for a price|" + k + "|down payment planner against vehicle-loan-emi", d.n.loan, v.n.loan, 0);
      same("loan for a price|" + k + "|lender's share", v.n.loan, Math.min(1000000 - dp, 850000), 0);
      same("loan for a price|" + k + "|top-up above the lender's share", d.n.top, v.n.topUp, 0, "down payment planner against vehicle-loan-emi: ");
      same("EMI for a price|" + k + "|eligibility against vehicle-loan-emi", c.n.chkEmi, v.n.emi, 0);
      same("EMI for a price|" + k + "|down payment planner against vehicle-loan-emi", d.n.emi, v.n.emi, 0);
      check("EMI for a price|" + k + "|within the FOIR room flag", (c.n.ok[0] === "1") === (c.n.chkEmi <= el.n.maxEmi), "flag " + c.n.ok + ", EMI " + inr(c.n.chkEmi) + " against room " + inr(el.n.maxEmi));
    }
  }

  // ---- 4. ownership costs
  {
    const H = 3, onroad = 1000000, down = 200000;   // loan ₹8 lakh = the first loan above; kept 3 of its 5 years
    const dep = await inPage("vehicle-total-cost-of-ownership", () => TB.vo.TYPES.car.dep);
    const tc = await calc("vehicle-total-cost-of-ownership", { onroad, yrs: H, down, rate: L1.rate, ten: L1.n / 12, ins: 30000, km: 1000, eff: 15, fuel: 100, maint: 10000, park: 1000 });
    const n = tc.n, int3 = S1.years.slice(0, H).reduce((s, y) => s + y.interest, 0);
    same("ownership adds up|parts sum to the total", n.total, n.dep + n.interest + n.ins + n.fuel + n.maint + n.tyre + n.park, 4);
    same("ownership adds up|total = cash paid + loan owed − resale", n.total, n.cash + n.bal - n.resale, 3);
    same("ownership adds up|fall in value = on-road − resale", n.dep, onroad - n.resale, 1);
    same("ownership adds up|resale from the page's yearly falls " + dep.join("/") + "%", n.resale, R(onroad * retain(dep, H)), 1);
    same("ownership adds up|interest in 3 years = emi-calculator years 1-3", n.interest, R(int3), 1);
    same("ownership adds up|loan owed after 3 years = emi-calculator", n.bal, R(S1.years[H - 1].close), 0);
    same("ownership adds up|fuel = km × 12 ÷ km per litre × price × years", n.fuel, 1000 * 12 / 15 * 100 * H, 0);
    same("ownership adds up|insurance, upkeep, parking", n.ins + n.maint + n.park, (30000 + 10000 + 12000) * H, 1);
    same("ownership adds up|a month", n.month, R(n.total / (12 * H)), 1);

    const cb = await calc("car-buy-lease-or-cash-calculator", { price: onroad, yrs: H, down, rate: L1.rate, ten: L1.n / 12, ins: 30000, maint: 10000 });
    same("ownership agrees|resale: car-buy-lease-or-cash against total cost of ownership", cb.n.resale, n.resale, 0);
    same("ownership agrees|interest: car-buy-lease-or-cash against total cost of ownership", cb.n.interest, n.interest, 0);
    same("ownership agrees|loan owed: car-buy-lease-or-cash against total cost of ownership", cb.n.bal, n.bal, 0);
    same("ownership adds up|cash = price + running − resale", cb.n.cashP, R(onroad + 40000 * H - cb.n.resale), 1);
    same("ownership adds up|loan − cash = interest paid (no fee, no closing charge)", cb.n.loanP - cb.n.cashP, cb.n.interest, 2);

    // EV page against total cost of ownership: the fall in value with the examples for each kind, over 5, 8 and 10 years
    for (const type of ["car", "two", "comm"]) for (const Y of [5, 8, 10]) {
      const t = await calc("vehicle-total-cost-of-ownership", { type, onroad, yrs: Y, km: 1000 });
      const ev = await calc("ev-vs-petrol-cost-calculator", { type, km: 1, lpct: 0, e_price: onroad, e_eff: 1, e_home: 1, p_price: onroad, p_eff: 1, p_fuel: 1 });
      same("fall in value agrees|" + type + "|" + Y + " years|ev-vs-petrol against total cost of ownership", ev.n["e_t" + Y] - 12 * Y, t.n.dep, 1,
        "on-road " + inr(onroad) + ": ");
    }

    // Buying with a loan against an employer lease, 3 years, resale 60%: car-buy-lease-or-cash against car-loan-tax
    for (const regime of ["new", "old"]) {
      const k = regime + " regime";
      const common = { price: onroad, down, rate: L1.rate, ten: L1.n / 12, yrs: H, resale: 60, lease: 25000, salary: 2400000, oded: 150000, regime };
      const ct = await calc("car-loan-tax-calculator", Object.assign({ run: 40000 }, common));
      const cb2 = await calc("car-buy-lease-or-cash-calculator", Object.assign({ ins: 40000, maint: 0, lk: "emp", linc: true }, common));
      same("buy or lease agrees|" + k + "|cost of buying", ct.n.own, cb2.n.loanP, 1, "car-loan-tax against car-buy-lease-or-cash: ");
      same("buy or lease agrees|" + k + "|cost of the lease", ct.n.lease, cb2.n.leaseP, 1, "car-loan-tax against car-buy-lease-or-cash: ");
      same("buy or lease agrees|" + k + "|perquisite a month", ct.n.perq, cb2.n.perq, 0);
      same("buy or lease agrees|" + k + "|tax the lease saves a year", ct.n.leaseTax, regime === "old" ? cb2.n.saveOld : cb2.n.saveNew, 0);
      const want = await inPage("car-loan-tax-calculator", ([o]) => {
        const ded = o.regime === "old" ? o.oded : 0, t = (s) => TB.tax.compute({ regime: o.regime, salary: s, dedOld: ded }).total;
        return t(o.salary) - t(o.salary - o.lease * 12 + TB.loan.perq(false, true, false) * 12);
      }, [common]);
      same("buy or lease agrees|" + k + "|tax the lease saves, worked with TB.tax", ct.n.leaseTax, R(want), 0);
    }
  }

  // ---- 5. tax pieces
  {
    // EV loan interest deduction: year-1 interest, capped, old regime only, for loans sanctioned FROM..TO
    const sal = 1500000, od = 150000;
    for (const L of [L1, { P: 3000000, rate: 10, n: 84 }]) {
      const k = lk(L), e = L === L1 ? S1 : null;
      const et = await calc("ev-tax-benefit-calculator", { mode: "loan", sdate: "2022-08-15", out: L.P, rate: L.rate, left: L.n / 12, salary: sal, oded: od });
      const y1 = e ? e.years[0].interest : (await calc("emi-calculator", { amt: L.P, rate: L.rate, ten: L.n / 12, unit: "y" })).table.rows[0][3], ded = Math.min(y1, EEB_CAP);
      same("EV loan deduction|" + k + "|interest = emi-calculator year 1", et.n.interest, R(y1), 0);
      same("EV loan deduction|" + k + "|deduction = interest up to " + inr(EEB_CAP), et.n.ded, R(ded), 0);
      const tx = await inPage("ev-tax-benefit-calculator", ([s, od, d]) => {
        const t = (o) => TB.tax.compute(o).total;
        return { oldWo: t({ regime: "old", salary: s, dedOld: od }), oldW: t({ regime: "old", salary: s, dedOld: od + d }), nw: t({ regime: "new", salary: s }) };
      }, [sal, od, ded]);
      same("EV loan deduction|" + k + "|old regime without it, TB.tax", et.n.oldWo, R(tx.oldWo), 0);
      same("EV loan deduction|" + k + "|old regime with it, TB.tax", et.n.oldW, R(tx.oldW), 0);
      same("EV loan deduction|" + k + "|tax saved = difference", et.n.saved, R(tx.oldWo - tx.oldW), 0);
      same("EV loan deduction|" + k + "|new regime has no deduction", et.n.nw, R(tx.nw), 0);
    }
    for (const [d, ok] of [[EEB_FROM, 1], [EEB_TO, 1], [dayShift(EEB_FROM, -1), 0], [dayShift(EEB_TO, 1), 0]]) {
      const et = await calc("ev-tax-benefit-calculator", { mode: "loan", sdate: d, out: L1.P, rate: L1.rate, left: 5, salary: sal });
      same("EV loan deduction|sanctioned " + d, et.n.elig, ok, 0, "eligible flag: ");
      if (!ok) same("EV loan deduction|sanctioned " + d + "|no deduction", et.n.ded, 0, 0);
    }
    // the section's own page and the EV-or-petrol page name the same cap and dates
    const dd = (iso) => { const [y, m, dd] = iso.split("-").map(Number); return dd + " " + ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"][m - 1] + " " + y; };
    const art = fs.readFileSync(path.join(__dirname, "..", "..", "electric-vehicle-loan-interest-80eeb", "index.html"), "utf8").replace(/<[^>]+>/g, " ").replace(/&nbsp;/g, " ");
    const capTxt = "₹" + EEB_CAP.toLocaleString("en-IN");
    check("EV loan deduction|80EEB page names the cap " + capTxt, art.includes(capTxt), "electric-vehicle-loan-interest-80eeb doesn't mention " + capTxt);
    check("EV loan deduction|80EEB page names the sanction dates", art.includes(dd(EEB_FROM)) && art.includes(dd(EEB_TO)), "wanted " + dd(EEB_FROM) + " and " + dd(EEB_TO));
    const evp = await calc("ev-vs-petrol-cost-calculator", { km: 1000, lpct: 80, rate: 9.5, ten: 5, e_price: 1500000, e_eff: 6, e_home: 8, p_price: 1200000, p_eff: 15, p_fuel: 100 });
    check("EV loan deduction|ev-vs-petrol hint names the sanction dates", evp.hint && evp.hint.includes(dd(EEB_FROM)) && evp.hint.includes(dd(EEB_TO)), "hint: " + (evp.hint || "").replace(/<[^>]+>/g, "").slice(0, 160));

    // Car perquisite: every page that values it gives TB.loan.perq(big, employer pays running, chauffeur)
    const perq = async (big, emp, drv) => inPage("car-loan-tax-calculator", ([a, b, c]) => TB.loan.perq(a, b, c), [big, emp, drv]);
    for (const big of [false, true]) for (const emp of [true, false]) for (const drv of [false, true]) {
      const k = (big ? "over 1.6 litres" : "up to 1.6 litres") + ", " + (emp ? "employer pays running" : "you pay running") + (drv ? ", chauffeur" : "");
      const want = await perq(big, emp, drv);
      const cc = big ? "big" : "small", pay = emp ? "emp" : "you";
      const cp = await calc("company-car-perquisite-calculator", { months: 12, own: "emp", use: "both", cc, run: emp ? "er" : "ee", drv });
      same("car perquisite|" + k + "|company-car-perquisite a month", cp.n.month, want, 0);
      same("car perquisite|" + k + "|company-car-perquisite a year", cp.n.value, want * 12, 0);
      const ct = await calc("car-loan-tax-calculator", { price: 1000000, down: 200000, rate: 9.5, ten: 5, lease: 25000, salary: 2400000, cc, lpay: pay, drv });
      same("car perquisite|" + k + "|car-loan-tax", ct.n.perq, want, 0);
      const cb = await calc("car-buy-lease-or-cash-calculator", { price: 1000000, lease: 25000, salary: 2400000, lk: "emp", cc, lpay: pay, drv });
      same("car perquisite|" + k + "|car-buy-lease-or-cash", cb.n.perq, want, 0);
      const et = await calc("ev-tax-benefit-calculator", { mode: "emp", epay: pay, drv, salary: 1500000 });
      same("car perquisite|" + k + "|ev-tax-benefit", big ? et.n.pmBig : et.n.pm, want, 0);
    }
    // ... and the tax it costs: perquisite page against the EV page, both regimes, small and big
    for (const regime of ["new", "old"]) for (const S of [1500000, 3500000]) {
      const et = await calc("ev-tax-benefit-calculator", { mode: "emp", salary: S, regime });
      for (const big of [false, true]) {
        const cp = await calc("company-car-perquisite-calculator", { months: 12, own: "emp", use: "both", cc: big ? "big" : "small", run: "er", salary: S, regime });
        same("car perquisite tax|" + regime + " regime|" + inr(S) + "|" + (big ? "over 1.6 litres" : "up to 1.6 litres or EV"), cp.n.cost, big ? et.n.extraBig : et.n.extra, 0,
          "company-car-perquisite against ev-tax-benefit: ");
      }
    }
    // A salary at the line up to which the perquisite page says a company car isn't a taxable perk
    {
      const cp = await calc("company-car-perquisite-calculator", { months: 12, own: "emp", use: "both", run: "er", salary: PERQ_FLOOR });
      const et = await calc("ev-tax-benefit-calculator", { mode: "emp", salary: PERQ_FLOOR });
      same("car perquisite|salary " + inr(PERQ_FLOOR) + "|ev-tax-benefit against company-car-perquisite, value a year", et.n.perqY, cp.n.value, 0);
    }
    // Depreciation on a car used 60% for work, no loan, 5 years: EV at 40% and petrol at 15%, on both pages
    for (const regime of ["new", "old"]) for (const late of [false, true]) {
      const k = regime + " regime" + (late ? ", used under 180 days in year 1" : "");
      const o = { share: 60, inc: 2000000, regime, late };
      const et = await calc("ev-tax-benefit-calculator", Object.assign({ mode: "biz", cost: 1500000, yrs: 5 }, o));
      const ce = await calc("car-loan-tax-calculator", Object.assign({ use: "work", price: 1500000, down: 1500000, ev: true }, o));
      const cpz = await calc("car-loan-tax-calculator", Object.assign({ use: "work", price: 1500000, down: 1500000, ev: false }, o));
      same("depreciation agrees|" + k + "|EV, 5 years", ce.n.dep, et.n.dep, 0, "car-loan-tax against ev-tax-benefit: ");
      same("depreciation agrees|" + k + "|EV, year 1", ce.n.dep1, et.n.d1, 0, "car-loan-tax against ev-tax-benefit: ");
      same("depreciation agrees|" + k + "|EV, tax saved", ce.n.saved, et.n.saved, 0, "car-loan-tax against ev-tax-benefit: ");
      same("depreciation agrees|" + k + "|petrol, 5 years", cpz.n.dep, et.n.depP, 0, "car-loan-tax against ev-tax-benefit: ");
      same("depreciation agrees|" + k + "|petrol, tax saved", cpz.n.saved, et.n.savedP, 0, "car-loan-tax against ev-tax-benefit: ");
      const wd = (r) => { let w = 1500000, s = 0; for (let y = 1; y <= 5; y++) { const d = w * r * (y === 1 && late ? 0.5 : 1); s += d; w -= d; } return s * 0.6; };
      same("depreciation agrees|" + k + "|EV worked here (40% WDV, 60% share)", et.n.dep, R(wd(0.4)), 1);
      same("depreciation agrees|" + k + "|petrol worked here (15% WDV, 60% share)", et.n.depP, R(wd(0.15)), 1);
    }
  }

  // ---- 6. blank, zero and cleared fields: no NaN, Infinity, undefined or −₹0 in what the page shows
  const BAD = /NaN|Infinity|undefined|[−-]\s?₹\s?0(?![\d,.]*[1-9])|₹\s?[−-]/;
  for (const slug of PAGES) {
    const hits = await inPage(slug, ([variants, BADs]) => {
      const BAD = new RegExp(BADs), F = document.getElementById("tf"), out = [];
      const nums = [...F.querySelectorAll("input")].filter((e) => !/checkbox|radio|hidden|date/.test(e.type) && e.id && e.id !== "tb-yr");
      const fire = (e) => { e.dispatchEvent(new Event("input", { bubbles: true })); e.dispatchEvent(new Event("change", { bubbles: true })); };
      const set = (id, x) => {
        const el = document.getElementById(id);
        if (el && el.type === "checkbox") { el.checked = !!x; return fire(el); }
        if (el && el.tagName !== "BUTTON" && !(el.type === "radio")) { el.value = String(x); return fire(el); }
        const r = F.querySelector('[name="' + id + '"][value="' + x + '"]');
        if (r) { r.checked = true; fire(r); }
      };
      const look = (what) => {
        const box = document.querySelector("main");
        const t = box.innerText;
        const m = BAD.exec(t);
        if (m) out.push(what + ": “" + t.slice(Math.max(0, m.index - 60), m.index + 20).replace(/\s+/g, " ") + "”");
      };
      nums.forEach((e) => set(e.id, ""));
      look("everything blank");
      nums.forEach((e) => set(e.id, "0"));
      look("everything 0");
      variants.forEach((vals, vi) => {
        nums.forEach((e) => set(e.id, ""));
        Object.keys(vals).forEach((k) => set(k, vals[k]));
        look("filled form " + (vi + 1));
        nums.forEach((e) => {
          const keep = e.value;
          set(e.id, "0"); look("form " + (vi + 1) + ", " + e.id + " = 0");
          set(e.id, ""); look("form " + (vi + 1) + ", " + e.id + " blank");
          set(e.id, keep);
        });
      });
      return out;
    }, [FILLED[slug] || [], BAD.source]);
    check("no NaN or −₹0|" + slug, !hits.length, hits.length + " states: " + hits.slice(0, 4).join("; "));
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
      else console.log("FIXED? " + r.key.replace(/\|/g, " / ") + "\n     " + fx + "\n     It passes now: remove its FIXME entry in tests/vehicle_crosscheck.js.");
    } else if (!r.ok) { fails++; console.log("FAIL " + r.key.replace(/\|/g, " / ") + ": " + r.detail); }
  }
  Object.keys(FIXME).filter((k) => !seen.has(k)).forEach((k) => console.log("FIXME entry matches no check (remove it): " + k));
  if (process.argv.includes("-v")) console.log("\nEMI and interest by page:\n  " + table.join("\n  ") + "\n\nRead from the code: EV loan interest cap " + inr(EEB_CAP) + ", sanctioned " +
    EEB_FROM + " to " + EEB_TO + "; company car not a perk up to " + inr(PERQ_FLOOR) + " salary; default FOIR " + FOIR_DEF + "%");
  console.log(`vehicle cross-check: ${PAGES.length} pages, ${LOANS.length} loans; ${results.length} checks, ${fails} failed, ${skipped} known-bug checks skipped (FIXME above)`);
  process.exit(fails ? 1 : 0);
})();
