// The same home or education loan gives the same EMI, interest and balance on every money page, tax year 2026-27.
//   emi-calculator                          loan-emi.js     EMI, interest, year by year (loan years, or tax years from a
//                                                           first-EMI date), month by month; yearly prepayments
//   home-loan-prepayment-calculator         loan-prepay.js  the loan as planned and after prepaying (EMI kept or lowered)
//   rent-vs-buy-calculator                  loan-rentbuy.js EMI, interest over the loan, loan left each year; year-1 tax
//                                                           (interest, principal and stamp duty, HRA), tax on selling
//   education-loan-80e-calculator           care-edu.js     EMI, interest, balance at 31 March by tax year, the interest
//                                                           deductible in the first eight tax years (section 129)
//   vehicle-loan-balance-transfer-calculator veh-m-bt.js    the old loan's EMI, what is left to pay, the year table (the
//                                                           site's only balance transfer page; it takes up to 240 months)
// What the other cross-checks already cover, and this one doesn't repeat:
//   - vehicle_crosscheck.js: car-sized loans on the EMI calculator against the vehicle pages, the EMI calculator's
//     one-off prepayment against the vehicle prepayment page, the balance transfer saving with costs;
//   - homeloan_crosscheck.js: the tax deduction lost each year on the prepayment page and rent-vs-buy's year-1 tax
//     saving with no stamp duty and no 80C items, against the home loan tax calculator;
//   - family_crosscheck.js: the 80E page's tax saved each year (TB.care.save) and its eight-year count.
// Checks here:
//   1. Four loans (a 20-year home loan, a 15-year one, a 7-year education loan, an interest-free loan): EMI, total
//      interest and the balance after every 12 EMIs agree on every page above and with a schedule worked month by month
//      in this test, to the rupee; the EMI calculator's month-by-month table agrees to the paisa. Part-way: what is left
//      after 60 EMIs, put back into each page for the months left, gives the same EMI.
//   2. Prepayments on the home loan page, EMI kept (tenure cut) and EMI lowered: interest saved, EMIs left, the new
//      EMI and the loan left each year agree with the schedule worked here; yearly prepayments agree with the EMI
//      calculator; keeping the EMI always saves at least as much as lowering it.
//   3. Tax lines: rent-vs-buy's year-1 tax saving with stamp duty and principal inside the 80C limit (TB.tax.L.c80,
//      with no room, some room and all of it), interest up to TB.tax.L.home24b, the HRA exemption a renter keeps,
//      and the 80C claim given back on a sale within five years, all worked with TB.tax.compute; the prepayment page's
//      ₹ limits in its words match TB.tax.L; the 80E page's deduction is each tax year's interest from the EMI
//      calculator (first-EMI date given), uncapped, for the initial tax year and seven more (section 129(2)).
//   4. Blank, zero and cleared fields never show NaN, Infinity, undefined or "−₹0" on the four loan pages.
// Known disagreements are reported as SKIP with a FIXME and don't fail the run (pattern of tests/regime_crosscheck.js);
// once fixed, the test says so and the FIXME entry should be removed. Site code is not changed by this test.
//   node taxbachat/_src/tests/money_crosscheck.js [-v]      (build first)
const { chromium } = require("playwright");
const serve = require("./serve");

const TODAY = new Date("2026-12-18T12:00:00+05:30");   // tax year 2026-27, whatever the real clock or TB_TODAY says

const LOANS = [
  { P: 5000000, rate: 8.5, n: 240, what: "home loan" },
  { P: 3000000, rate: 9.15, n: 180, what: "home loan" },
  { P: 1000000, rate: 10.5, n: 84, what: "education loan" },
  { P: 600000, rate: 0, n: 60, what: "interest-free loan" }
];

// Known disagreements: check key -> note. The check still runs; a pass prints "FIXED?" so the entry can go.
const FIXME = {};

const PAGES = ["emi-calculator", "home-loan-prepayment-calculator", "rent-vs-buy-calculator", "education-loan-80e-calculator", "vehicle-loan-balance-transfer-calculator"];

// ---- sums worked here, not taken from the site
const emiOf = (P, pct, n) => { const i = pct / 1200; if (!i) return P / n; const f = Math.pow(1 + i, n); return P * i * f / (f - 1); };
// Month by month on the reducing balance. extra(m) is paid after EMI m (m = 0: today). mode "ten": the EMI stays and
// the loan ends sooner; "emi": the EMI is worked again on what is left over the months left. The last scheduled EMI
// clears what rounding leaves.
function schedule(P, pct, n, extra, mode) {
  const i = pct / 1200, rows = [];
  let bal = P, emi = emiOf(P, pct, n), interest = 0, prepaid = 0;
  const e0 = extra ? Math.min(bal, extra(0) || 0) : 0;
  if (e0) { bal -= e0; prepaid += e0; if (mode === "emi") emi = emiOf(bal, pct, n); }
  const first = emi;
  for (let m = 1; bal > 0.005 && m <= 1200; m++) {
    const int = bal * i, pay = m === n ? bal + int : Math.min(emi, bal + int);
    bal = Math.max(0, bal - (pay - int)); if (bal < 0.005) bal = 0;
    const ex = extra && bal > 0 ? Math.min(bal, extra(m) || 0) : 0;
    if (ex) { bal -= ex; if (bal < 0.005) bal = 0; prepaid += ex; if (mode === "emi" && bal > 0) emi = emiOf(bal, pct, n - m); }
    interest += int;
    rows.push({ m, pay, int, prin: pay - int, close: bal });
  }
  return { rows, interest, months: rows.length, prepaid, emi: first, closeAt: (m) => (m <= 0 ? P - e0 : m > rows.length ? 0 : rows[m - 1].close) };
}
// Interest and principal in each block of 12 EMIs starting from EMI `from` (1-based), e.g. by tax year from a first
// EMI in month `off` of the tax year (0 = April): the first block holds 12 − off EMIs.
function blocks(s, off) {
  const out = [];
  s.rows.forEach((r, k) => { const b = Math.floor((off + k) / 12); out[b] = out[b] || { int: 0, prin: 0, close: 0, emis: 0 }; out[b].int += r.int; out[b].prin += r.prin; out[b].close = r.close; out[b].emis++; });
  return out;
}

// Blank and zero fields: a filled form for each page (ids typed in, buttons by name).
const FILLED = {
  "emi-calculator": [{ amt: 5000000, rate: 8.5, ten: 20, start: "2026-04-05", pyr: 100000 }, { amt: 1000000, rate: 0, ten: 7, nrate: 9, nfrom: 2, pre: 50000, prey: 2 }],
  "home-loan-prepayment-calculator": [{ out: 5000000, rate: 8.5, left: 20, once: 500000, yearly: 100000, fee: 2, salary: 1800000, oded: 150000, ret: 8 }],
  "rent-vs-buy-calculator": [{ price: 8000000, down: 2000000, stamp: 7, maint: 36000, rate: 8.5, ten: 20, rent: 25000, rise: 5, app: 5, ret: 8, sell: 2, yrs: 20,
    salary: 2400000, basic: 1000000, hra: 400000, c80: 50000, oded: 25000 }],
  "education-loan-80e-calculator": [{ loan: 1000000, rate: 10.5, years: 7, inc: 1500000, age: 30 }]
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
  const LIM = await inPage("rent-vs-buy-calculator", () => ({ c80: TB.tax.L.c80, home24b: TB.tax.L.home24b }));

  const results = [];   // {key, ok, detail}
  const check = (key, ok, detail) => results.push({ key, ok: !!ok, detail: detail || "" });
  const inr = (n) => (typeof n !== "number" ? String(n) : (n < 0 ? "−₹" : "₹") + Math.abs(Math.round(n)).toLocaleString("en-IN"));
  const R = Math.round;
  const near = (a, b, tol) => typeof a === "number" && typeof b === "number" && Math.abs(a - b) <= (tol == null ? 0 : tol);
  const same = (key, got, want, tol, what) => check(key, near(got, want, tol), (what || "") + "got " + JSON.stringify(got) + ", wanted " + JSON.stringify(want) + (tol ? " (±" + tol + ")" : ""));
  const lk = (L) => inr(L.P) + " at " + L.rate + "% for " + L.n + " months";
  const rowVal = (r, label) => { const x = (r.rows || []).find((q) => q && String(q[0]).startsWith(label)); return x ? x[1] : undefined; };
  const table = [];

  // ---- 1. EMI, interest and the balance after every 12 EMIs, for each loan
  const ref = {};
  for (const L of LOANS) {
    const k = lk(L), yrs = L.n / 12, s = schedule(L.P, L.rate, L.n), years = Math.ceil(L.n / 12);
    const wantEmi = R(emiOf(L.P, L.rate, L.n)), wantInt = R(s.interest);
    const line = [k, "EMI " + wantEmi, "interest " + wantInt];
    const agree = (page, field, got, want, tol) => { line.push(page.replace(/-calculator$/, "") + " " + field + "=" + got); same("EMI and interest agree|" + k + "|" + page + " " + field, got, want, tol, page + ": "); };
    // closes[y] = what a page says is left after 12(y + 1) EMIs
    const closesAgree = (page, closes) => {
      const bad = [];
      for (let y = 0; y < years; y++) if (!near(R(closes[y]), R(s.closeAt(12 * (y + 1))), 0)) bad.push("after " + 12 * (y + 1) + " EMIs " + inr(closes[y]) + " vs " + inr(s.closeAt(12 * (y + 1))));
      check("balance after N EMIs agrees|" + k + "|" + page, closes.length === years && !bad.length, page + ": " + closes.length + " years against " + years + "; " + bad.slice(0, 3).join("; "));
    };

    // EMI calculator: loan years, and month by month to the paisa
    const e = await calc("emi-calculator", { amt: L.P, rate: L.rate, ten: yrs, unit: "y", start: "" });
    agree("emi-calculator", "EMI", e.n.emi, wantEmi);
    agree("emi-calculator", "interest", e.n.interest, wantInt);
    agree("emi-calculator", "total repaid", e.n.total, R(L.P + s.interest));
    closesAgree("emi-calculator", e.table.rows.map((r) => r[r.length - 1]));
    {
      const c2 = (x) => Math.round(x * 100) / 100, vm = e.csv.slice(1), bad = [];
      s.rows.forEach((m, i) => { const r = vm[i]; if (!r || r[4] !== c2(m.int) || r[7] !== c2(m.close) || r[3] !== c2(m.pay)) bad.push("EMI " + m.m + ": " + JSON.stringify(r)); });
      check("month by month agrees|" + k + "|emi-calculator", vm.length === s.months && !bad.length, vm.length + " months against " + s.months + "; " + bad.slice(0, 2).join("; "));
    }
    // Prepayment page: the "as planned" side, with a ₹1 prepayment so it has something to show
    {
      const pp = await calc("home-loan-prepayment-calculator", { out: L.P, rate: L.rate, left: yrs, once: 1, yearly: 0, mode: "ten", fee: 0, regime: "new", salary: 0 });
      agree("home-loan-prepayment-calculator", "EMI", pp.n.emi0, wantEmi);
      agree("home-loan-prepayment-calculator", "interest", pp.n.interest0, wantInt);
      same("EMI and interest agree|" + k + "|home-loan-prepayment-calculator EMIs", pp.n.months0, L.n, 0);
      closesAgree("home-loan-prepayment-calculator", pp.table.rows.map((r) => r.cells[3]));
    }
    // Rent vs buy: price = loan + a down payment of ₹1 lakh
    {
      const rb = await calc("rent-vs-buy-calculator", { price: L.P + 100000, down: 100000, rate: L.rate, ten: yrs, rent: 20000, yrs: years, salary: 0 });
      agree("rent-vs-buy-calculator", "EMI", rb.n.emi, wantEmi);
      agree("rent-vs-buy-calculator", "interest", R(rowVal(rb, "Interest over the loan") || 0), wantInt);
      same("EMI and interest agree|" + k + "|rent-vs-buy-calculator loan", rb.n.loan, L.P, 0);
      closesAgree("rent-vs-buy-calculator", rb.csv.slice(1).map((r) => r[2]));
    }
    // Education loan page: repayment from April, so its tax years are loan years
    {
      const ed = await calc("education-loan-80e-calculator", { loan: L.P, rate: L.rate, years: yrs, sfy: "2026", smon: "0", inc: 0, age: 30 });
      agree("education-loan-80e-calculator", "EMI", ed.n.emi, wantEmi);
      agree("education-loan-80e-calculator", "interest", ed.n.totInt, wantInt);
      if (L.rate) closesAgree("education-loan-80e-calculator", ed.table.rows.map((r) => r.cells[4]));
    }
    // Balance transfer page: the old loan, moved at the same rate with no costs
    {
      const bt = await calc("vehicle-loan-balance-transfer-calculator", { out: L.P, rate: L.rate, left: L.n, nrate: L.rate, nten: L.n, pf: 0, fc: 0, oth: 0, fin: "paid" });
      agree("vehicle-loan-balance-transfer-calculator", "EMI", bt.n.e0, wantEmi);
      agree("vehicle-loan-balance-transfer-calculator", "interest (still to pay − loan)", bt.n.totalOld - L.P, wantInt, 1);
      same("EMI and interest agree|" + k + "|vehicle-loan-balance-transfer-calculator same rate saves nothing", bt.n.saving, 0, 0);
      closesAgree("vehicle-loan-balance-transfer-calculator", bt.table.rows.map((r) => r[3]));
    }
    // Part-way: what is left after 60 EMIs (as the EMI calculator's month table has it), over the months left
    if (L.n > 60) {
      const left = L.n - 60, owed = e.csv[60][7];
      same("balance after N EMIs agrees|" + k + "|left after 60 EMIs, worked here", owed, Math.round(s.closeAt(60) * 100) / 100, 0.01);
      const e2 = await calc("emi-calculator", { amt: owed, rate: L.rate, ten: left, unit: "m", start: "" });
      const p2 = await calc("home-loan-prepayment-calculator", { out: owed, rate: L.rate, left: left / 12, once: 1, yearly: 0, mode: "ten", fee: 0, regime: "new" });
      const b2 = await calc("vehicle-loan-balance-transfer-calculator", { out: owed, rate: L.rate, left, nrate: L.rate, nten: left, pf: 0, fc: 0, oth: 0 });
      const d2 = await calc("education-loan-80e-calculator", { loan: owed, rate: L.rate, years: left / 12, sfy: "2026", smon: "0", inc: 0, age: 30 });
      for (const [pg, got] of [["emi-calculator", e2.n.emi], ["home-loan-prepayment-calculator", p2.n.emi0], ["vehicle-loan-balance-transfer-calculator", b2.n.e0], ["education-loan-80e-calculator", d2.n.emi]])
        same("same EMI on what is left after 60 EMIs|" + k + "|" + pg, got, wantEmi, 0, pg + " on " + inr(owed) + " over " + left + " months: ");
      same("same EMI on what is left after 60 EMIs|" + k + "|interest still to pay", e2.n.interest, R(s.rows.slice(60).reduce((a, r) => a + r.int, 0)), 1, "emi-calculator: ");
    }
    ref[k] = { e, s };
    table.push(line.join("  "));
  }

  // ---- 2. prepayments on the home loan page: EMI kept (tenure cut) and EMI lowered
  {
    const cases = [
      { what: "₹5,00,000 today", once: 500000, yearly: 0, x: (m) => (m === 0 ? 500000 : 0) },
      { what: "₹1,00,000 after every 12th EMI", once: 0, yearly: 100000, x: (m) => (m > 0 && m % 12 === 0 ? 100000 : 0), emi: { pyr: 100000 } },
      { what: "₹2,00,000 today and ₹50,000 after every 12th EMI", once: 200000, yearly: 50000, x: (m) => (m === 0 ? 200000 : m % 12 === 0 ? 50000 : 0) },
      { what: "more than is owed, today", once: 1e8, yearly: 0, x: (m) => (m === 0 ? 1e8 : 0) }
    ];
    for (const L of LOANS) for (const c of cases) {
      const yrs = L.n / 12, base = schedule(L.P, L.rate, L.n), got = {};
      for (const mode of ["ten", "emi"]) {
        const k = lk(L) + "|" + c.what + "|" + (mode === "ten" ? "EMI kept" : "EMI lowered");
        const mine = schedule(L.P, L.rate, L.n, c.x, mode);
        const pp = await calc("home-loan-prepayment-calculator", { out: L.P, rate: L.rate, left: yrs, once: c.once, yearly: c.yearly, mode, fee: 0, regime: "new", salary: 0 });
        got[mode] = pp;
        same("prepayment, worked here|" + k + "|interest saved", pp.n.saved, R(base.interest - mine.interest), 0, "home-loan-prepayment-calculator: ");
        same("prepayment, worked here|" + k + "|interest after prepaying", pp.n.interest1, R(mine.interest), 0, "home-loan-prepayment-calculator: ");
        same("prepayment, worked here|" + k + "|EMIs left", pp.n.months1, mine.months, 0, "home-loan-prepayment-calculator: ");
        same("prepayment, worked here|" + k + "|EMIs cut", pp.n.cut, L.n - mine.months, 0, "home-loan-prepayment-calculator: ");
        same("prepayment, worked here|" + k + "|EMI after prepaying", pp.n.emi1, mine.months ? R(mode === "emi" ? mine.rows[0].pay : base.emi) : 0, 0, "home-loan-prepayment-calculator: ");
        const bad = [];
        pp.table.rows.forEach((r, y) => { if (!near(R(r.cells[4]), R(mine.closeAt(12 * (y + 1))), 0)) bad.push("year " + (y + 1) + " " + inr(r.cells[4]) + " vs " + inr(mine.closeAt(12 * (y + 1)))); });
        check("prepayment, worked here|" + k + "|loan left each year", pp.table.rows.length === Math.ceil(L.n / 12) && !bad.length, bad.slice(0, 3).join("; "));
        if (c.emi) {
          const e = await calc("emi-calculator", Object.assign({ amt: L.P, rate: L.rate, ten: yrs, unit: "y", start: "", pmode: mode }, c.emi));
          same("prepayment agrees with emi-calculator|" + k + "|interest saved", e.n.saved, pp.n.saved, 0, "emi-calculator against home-loan-prepayment-calculator: ");
          same("prepayment agrees with emi-calculator|" + k + "|EMIs", e.n.months, pp.n.months1, 0, "emi-calculator against home-loan-prepayment-calculator: ");
          same("prepayment agrees with emi-calculator|" + k + "|interest", e.n.interest, pp.n.interest1, 0, "emi-calculator against home-loan-prepayment-calculator: ");
        }
      }
      const k = lk(L) + "|" + c.what;
      if (L.rate) check("keeping the EMI saves at least as much as lowering it|" + k, got.ten.n.saved >= got.emi.n.saved,
        "EMI kept saves " + inr(got.ten.n.saved) + ", EMI lowered " + inr(got.emi.n.saved));
      else same("at 0% a prepayment saves no interest|" + k, got.ten.n.saved + got.emi.n.saved, 0, 0);
    }
    // The prepayment page's words name the site's limits
    const txt = await inPage("home-loan-prepayment-calculator", () => {
      const r = TB.calc["home-loan-prepayment-calculator"](Object.assign(TB.T.read(document.getElementById("tf")),
        { out: 3000000, rate: 8.5, left: 18, once: 500000, yearly: 0, mode: "ten", regime: "old", salary: 1800000, _given: { rate: true } }));
      return { t: JSON.stringify([r.notes, r.work]).replace(/<[^>]+>/g, ""), c80: TB.T.lakh(TB.tax.L.c80), h: TB.T.lakh(TB.tax.L.home24b) };
    });
    check("prepayment page names TB.tax.L.c80 (" + txt.c80 + ")|home-loan-prepayment-calculator", txt.t.includes(txt.c80 + " limit"), "its note on 80C (now 123) doesn't say “" + txt.c80 + " limit”");
    check("prepayment page names TB.tax.L.home24b (" + txt.h + ")|home-loan-prepayment-calculator", txt.t.includes("up to " + txt.h + " a year"), "its tax line doesn't say “up to " + txt.h + " a year”");
  }

  // ---- 3. tax lines
  // 3a. rent vs buy, year 1: interest up to home24b, principal + stamp duty inside the 80C room, HRA a renter keeps
  {
    const L = LOANS[0], down = 2000000, price = L.P + down, stampPct = 7, stamp = price * stampPct / 100;
    const y1 = blocks(schedule(L.P, L.rate, L.n), 0)[0];
    const cases = [];
    for (const salary of [1800000, 4000000]) for (const room of ["all", "some", "none"]) {
      const c80 = room === "all" ? 0 : room === "some" ? LIM.c80 - 40000 : LIM.c80;
      cases.push({ salary, c80, oded: 50000, basic: 0, hra: 0, room });
    }
    cases.push({ salary: 2400000, c80: 0, oded: 0, basic: 1000000, hra: 400000, metro: true, room: "all, HRA" });
    cases.push({ salary: 2400000, c80: LIM.c80, oded: 0, basic: 1000000, hra: 600000, metro: false, room: "none, HRA" });
    for (const c of cases) {
      const k = "salary " + inr(c.salary) + ", 80C room " + c.room;
      const rent = 30000;
      const rb = await calc("rent-vs-buy-calculator", { price, down, stamp: stampPct, rate: L.rate, ten: L.n / 12, rent, yrs: 20, salary: c.salary, basic: c.basic, hra: c.hra,
        city: c.metro ? "metro" : "other", c80: c.c80, oded: c.oded, maint: 0 });
      const want = await inPage("rent-vs-buy-calculator", ([c, int, prin, stamp, rentY]) => {
        const L = TB.tax.L, t = (o) => TB.tax.compute(o).total;
        const hraEx = c.hra > 0 && c.basic > 0 ? Math.max(0, Math.min(c.hra, rentY - 0.1 * c.basic, (c.metro ? 0.5 : 0.4) * c.basic)) : 0;
        const own = Math.min(L.c80, c.c80), withHome = Math.min(L.c80, c.c80 + prin + stamp);
        const nw = t({ regime: "new", salary: c.salary });
        const rentT = Math.min(nw, t({ regime: "old", salary: c.salary - hraEx, ded: own + c.oded }));
        const buyT = Math.min(nw, t({ regime: "old", salary: c.salary, hp: -Math.min(int, L.home24b), ded: withHome + c.oded }));
        return { saved: rentT - buyT, hraEx, home80: withHome - own };
      }, [c, y1.int, y1.prin, stamp, rent * 12]);
      same("rent-vs-buy year-1 tax, worked with TB.tax|" + k + "|tax buying saves", rb.n.tax1, R(want.saved), 0,
        "interest " + inr(y1.int) + " (cap " + inr(LIM.home24b) + "), principal " + inr(y1.prin) + " + stamp duty " + inr(stamp) + " into " + inr(LIM.c80 - Math.min(LIM.c80, c.c80)) + " of 80C room: ");
      same("rent-vs-buy year-1 tax, worked with TB.tax|" + k + "|HRA exemption given up", rb.n.hra1, R(want.hraEx), 0);
    }
    // Selling after one year at no gain: the only tax on the sale is the 80C claim given back (if the old regime was used)
    for (const salary of [1800000, 4000000]) {
      const k = "salary " + inr(salary) + ", sold after 1 year, no gain";
      const rb = await calc("rent-vs-buy-calculator", { price, down, stamp: stampPct, rate: L.rate, ten: L.n / 12, rent: 30000, yrs: 1, app: 0, sell: 0, salary, basic: 0, hra: 0, c80: 0, oded: 0, maint: 0 });
      const want = await inPage("rent-vs-buy-calculator", ([salary, int, prin, stamp]) => {
        const L = TB.tax.L, t = (o) => TB.tax.compute(o).total, nw = t({ regime: "new", salary });
        const ded = Math.min(L.c80, prin + stamp), oldIn = { regime: "old", salary, hp: -Math.min(int, L.home24b), ded };
        const buy = Math.min(nw, t(oldIn)), back = t(oldIn) < nw ? ded : 0;
        if (!back) return { tax: 0, back };
        return { tax: Math.max(0, Math.min(t(Object.assign({}, oldIn, { other: back })), nw) - buy), back };
      }, [salary, y1.int, y1.prin, stamp]);
      same("rent-vs-buy 80C given back on a sale within five years|" + k, rb.n.saleTax, R(want.tax), 0, "80C claim given back " + inr(want.back) + ": ");
    }
  }

  // 3b. education loan (section 129): each tax year's interest from the EMI calculator with the same first EMI, all of
  // it deductible (no cap) in the initial tax year and the seven after it, nothing later
  {
    const MON = ["04", "05", "06", "07", "08", "09", "10", "11", "12", "01", "02", "03"];
    for (const [P, rate, yrs, smon] of [[1000000, 10.5, 7, 0], [4000000, 11, 12, 9], [2500000, 9.5, 10, 6], [300000, 12, 2, 11]]) {
      const n = yrs * 12, k = inr(P) + " at " + rate + "% for " + yrs + " years, first EMI in " + ["April", "May", "June", "July", "August", "September", "October", "November", "December", "January", "February", "March"][smon];
      const start = (smon >= 9 ? 2027 : 2026) + "-" + MON[smon] + "-05";
      const ed = await calc("education-loan-80e-calculator", { loan: P, rate, years: yrs, sfy: "2026", smon: String(smon), inc: 0, age: 30 });
      const e = await calc("emi-calculator", { amt: P, rate, ten: yrs, unit: "y", start });
      const mine = blocks(schedule(P, rate, n), smon);
      const er = e.table.rows, dr = ed.table.rows.map((r) => r.cells);
      const bad = [];
      dr.forEach((c, y) => {
        const x = er[y] || [];
        if (c[0] !== x[0]) bad.push("row " + (y + 1) + " is " + c[0] + " against " + x[0]);
        if (!near(c[2], R(x[3]), 0) || !near(c[2], R(mine[y].int), 0)) bad.push(c[0] + " interest " + inr(c[2]) + " vs " + inr(x[3]) + " (worked " + inr(mine[y].int) + ")");
        if (!near(c[4], R(x[x.length - 1]), 0)) bad.push(c[0] + " balance at 31 March " + inr(c[4]) + " vs " + inr(x[x.length - 1]));
        if (parseInt(c[1], 10) !== mine[y].emis) bad.push(c[0] + " " + c[1] + " vs " + mine[y].emis + " EMIs");
      });
      check("80E tax years agree with emi-calculator|" + k, dr.length === er.length && dr.length === mine.length && !bad.length, dr.length + " tax years against " + er.length + "; " + bad.slice(0, 3).join("; "));
      const want8 = mine.slice(0, 8).reduce((a, b) => a + b.int, 0), all = mine.reduce((a, b) => a + b.int, 0);
      same("80E deduction: initial tax year and seven more, no cap|" + k + "|deductible", ed.n.ded, R(want8), 1, "interest in the first " + Math.min(8, mine.length) + " tax years: ");
      same("80E deduction: initial tax year and seven more, no cap|" + k + "|years", ed.n.yrs, Math.min(8, mine.length), 0);
      same("80E deduction: initial tax year and seven more, no cap|" + k + "|interest after the eighth year", ed.n.lost, R(all - want8), 1);
      same("80E deduction: initial tax year and seven more, no cap|" + k + "|first year's interest = emi-calculator", ed.n.firstInt, R(er[0][3]), 0);
      const late = dr.slice(8).filter((c) => c[5] !== 0);
      check("80E deduction: initial tax year and seven more, no cap|" + k + "|nothing deductible after the eighth tax year", !late.length, late.map((c) => c[0] + " " + inr(c[5])).join(", "));
    }
  }

  // ---- 4. blank, zero and cleared fields: no NaN, Infinity, undefined or −₹0 in what the page shows
  const BAD = /NaN|Infinity|undefined|[−-]\s?₹\s?0(?![\d,.]*[1-9])|₹\s?[−-]/;
  for (const slug of Object.keys(FILLED)) {
    const hits = await inPage(slug, ([variants, BADs]) => {
      const BAD = new RegExp(BADs), F = document.getElementById("tf"), out = [];
      const nums = [...F.querySelectorAll("input")].filter((e) => !/checkbox|radio|hidden|date/.test(e.type) && e.id && e.id !== "tb-yr");
      const fire = (e) => { e.dispatchEvent(new Event("input", { bubbles: true })); e.dispatchEvent(new Event("change", { bubbles: true })); };
      const set = (id, x) => { const el = document.getElementById(id); if (el) { el.value = String(x); fire(el); } };
      const look = (what) => {
        const t = document.querySelector("main").innerText, m = BAD.exec(t);
        if (m) out.push(what + ": “" + t.slice(Math.max(0, m.index - 60), m.index + 20).replace(/\s+/g, " ") + "”");
      };
      const dt = F.querySelector('input[type="date"]');
      nums.forEach((e) => set(e.id, ""));
      if (dt) set(dt.id, "");
      look("everything blank");
      nums.forEach((e) => set(e.id, "0"));
      look("everything 0");
      variants.forEach((vals, vi) => {
        nums.forEach((e) => set(e.id, ""));
        if (dt) set(dt.id, "");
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
    }, [FILLED[slug], BAD.source]);
    check("no NaN or −₹0|" + slug, !hits.length, hits.length + " states: " + hits.slice(0, 4).join("; "));
  }
  // The same through the calculators, with the segmented choices too (buttons the sweep above doesn't press)
  {
    const tries = [
      ["home-loan-prepayment-calculator", { out: 5000000, rate: 0, left: 20, once: 0, yearly: 100000, mode: "emi", regime: "old", salary: 0 }],
      ["home-loan-prepayment-calculator", { out: 5000000, rate: 8.5, left: 20, once: 5000000, mode: "emi", regime: "old", salary: 1800000 }],
      ["home-loan-prepayment-calculator", { out: 1, rate: 8.5, left: 0.1, once: 1, mode: "ten", regime: "new" }],
      ["rent-vs-buy-calculator", { price: 5000000, down: 5000000, rate: "", ten: "", rent: 20000, salary: 1800000, city: "metro" }],
      ["rent-vs-buy-calculator", { price: 5000000, down: 0, stamp: 0, rate: 0, ten: 20, rent: 20000, rise: 0, app: 0, ret: 0, sell: 0, salary: 1800000 }],
      ["emi-calculator", { amt: 5000000, rate: 8.5, ten: 240, unit: "m", start: "2026-04-05", pyr: 100000, pmode: "emi" }],
      ["emi-calculator", { amt: 5000000, rate: 0, ten: 20, unit: "y", start: "2027-03-31", nrate: 0, nfrom: 1, keep: "ten" }],
      ["education-loan-80e-calculator", { loan: 1000000, rate: 0, years: 5, sfy: "2026", smon: "11", inc: 1500000, age: 30 }],
      ["education-loan-80e-calculator", { loan: 1000000, rate: 10, years: 0.1, sfy: "2026", smon: "0", inc: 0, age: "" }]
    ];
    for (const [slug, inp] of tries) {
      const r = await calc(slug, inp);
      const t = JSON.stringify(r).replace(/<[^>]+>/g, "");
      const m = /NaN|Infinity|undefined|−₹0(?![\d,.]*[1-9])/.exec(t);
      check("no NaN or −₹0|" + slug + "|" + JSON.stringify(inp), !m, m ? "… " + t.slice(Math.max(0, m.index - 80), m.index + 20) + " …" : "");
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
      else console.log("FIXED? " + r.key.replace(/\|/g, " / ") + "\n     " + fx + "\n     It passes now: remove its FIXME entry in tests/money_crosscheck.js.");
    } else if (!r.ok) { fails++; console.log("FAIL " + r.key.replace(/\|/g, " / ") + ": " + r.detail); }
  }
  Object.keys(FIXME).filter((k) => !seen.has(k)).forEach((k) => console.log("FIXME entry matches no check (remove it): " + k));
  if (process.argv.includes("-v")) console.log("\nEMI and interest by page:\n  " + table.join("\n  ") + "\n\nRead from static/tax.js: 80C limit " + inr(LIM.c80) + ", home-loan interest cap " + inr(LIM.home24b));
  console.log(`money cross-check: ${PAGES.length} pages, ${LOANS.length} loans; ${results.length} checks, ${fails} failed, ${skipped} known-disagreement checks skipped (FIXME above)`);
  process.exit(fails ? 1 : 0);
})();
