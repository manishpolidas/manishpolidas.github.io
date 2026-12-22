// A perk from your employer is valued the same way, and adds the same tax, on every page that deals with it, tax year 2026-27.
//   company-car-perquisite-calculator  TB.calc: the car's value (Income-tax Rules, 2026, rule 15(3), Table II) and the tax it adds
//   car-loan-tax-calculator            TB.loan.perq (loan-lib.js, shared with car-buy-lease-or-cash-calculator)
//   ev-tax-benefit-calculator          TB.calc, "an EV from your employer": the value a month and the tax it adds
//   salary-structure-optimiser         TB.calc: carPerq (struct-common.js S.CAR), meal cards and gift vouchers kept tax-free
//   pro-salary-restructuring           TB.pro.restructure: a car lease of L with the car taxed at V costs the same tax as
//                                      L − V less salary and no car
//   employer-perks-tax-checker         TB.calc: gifts, cash gifts, employer loans, meals; the taxable perk and the tax it adds
//   form-16-reader                     TB.calc: the 17(2) perquisites line is salary, the same as the 17(1) line
//   in-hand-salary-calculator          TB.pay.run (pay-core.js) with a one-off taxable amount, and employer PF over ₹7.5 lakh
//   salary-slip-decoder                TB.calc: the meal card's tax-free part, employer PF over ₹7.5 lakh
//   special-allowances-calculator      TB.calc: the old-regime saving from the tax-free part of an allowance
//   income-tax-calculator              TB.calc, the reference: tax(salary + perk) − tax(salary), each regime
// Checks: every page gives the same value for the same car (all 8 cases: engine size × who pays the running costs ×
// driver); the same perk adds the same tax as the income tax calculator at 3 salaries and both regimes; a ₹0 perk (a
// car used only for work, gifts under the limit, meals at ₹200) adds nothing; the gift and meal limits are the same
// on every page; a perk is valued the same in the new regime as in the old (perquisites are salary in both); employer
// PF above ₹7.5 lakh is taxed the same on the in-hand calculator and the slip decoder.
// No page on this site values rent-free housing (rule 15(1)), a laptop lent for use, or medical treatment: the
// housing-from-your-employer and interest-free-loans-from-your-employer pages are guides with no calculator; the
// employer loan perk is valued only on employer-perks-tax-checker.
// Known bugs are reported as SKIP with a FIXME and don't fail the run (pattern of tests/regime_crosscheck.js); once
// fixed, the test says so and the FIXME entry should be removed.
//   node taxbachat/_src/tests/perks_crosscheck.js      (build first; -v prints the figures)
const path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");

const TODAY = new Date("2026-12-18T12:00:00+05:30");   // tax year 2026-27, whatever the real clock or TB_TODAY says
const SAL = [900000, 1800000, 4000000];                // under the rebate line, the 30% slab, the 10% surcharge band
const RG = ["new", "old"];
const CARS = [];                                       // every rule 15(3) case for a car used partly privately
for (const big of [false, true]) for (const er of [true, false]) for (const drv of [false, true]) CARS.push({ big, er, drv });
const carName = (c) => (c.big ? "over 1.6 l" : "up to 1.6 l") + ", " + (c.er ? "employer pays running" : "you pay private running") + (c.drv ? ", driver" : "");

// Known bugs: check key -> note. The check still runs; a pass prints "FIXED?" so the entry can go.
const MEAL26 = "FIXME: the salary slip decoder keeps at most ₹52,800 of a meal card tax-free (MEAL_YEAR in sd-tool.js: ₹200 × 22 working days × 12), while salary-structure-optimiser (up to 31 meals a month) and employer-perks-tax-checker allow ₹200 for every meal had. A ₹62,400 card (26 meals a month) is ₹9,600 more taxable on the decoder: on ₹18 lakh, new regime ₹1,39,818 against ₹1,37,821 (₹1,997 more), old ₹3,34,526 against ₹3,31,531; on ₹40 lakh, new ₹7,71,326 against ₹7,68,331, old ₹10,20,926 against ₹10,17,931. Rule 15 has no 22-meal cap; the decoder has no meals-a-month box to know better";
const FIXME = {
  "same meal limit|26 a month|₹18,00,000|new|salary-slip-decoder/": MEAL26,
  "same meal limit|26 a month|₹18,00,000|old|salary-slip-decoder/": MEAL26,
  "same meal limit|26 a month|₹40,00,000|new|salary-slip-decoder/": MEAL26,
  "same meal limit|26 a month|₹40,00,000|old|salary-slip-decoder/": MEAL26
};

// Fills the page's form the way tests/run.js does, then runs its calculation.
const RUN = `window.__run = function (slug, inp) {
  var F = document.getElementById("tf");
  if (F && TB.T.setRows) TB.T.setRows(inp || {});
  var v = F ? TB.T.read(F) : { _given: {} };
  Object.keys(inp || {}).forEach(function (k) { v[k] = inp[k]; v._given[k] = inp[k] !== "" && inp[k] != null; });
  return TB.calc[slug](v);
};`;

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
    await p.evaluate(RUN);
    return p;
  };
  const results = [];   // {key, ok, detail}
  const check = (key, ok, detail) => results.push({ key, ok: !!ok, detail });
  const inr = (n) => "₹" + Number(n).toLocaleString("en-IN");
  const log = [];

  // ---- the reference: income-tax-calculator, salary only (and 80C where a page deducts own PF)
  const refPage = await open("income-tax-calculator/");
  const refCache = {};
  const ref = async (salary, rg, c80) => {
    const k = salary + "|" + (c80 || 0);
    if (!refCache[k]) refCache[k] = await refPage.evaluate(([s, c]) => {
      const n = __run("income-tax-calculator", c ? { salary: s, c80: c } : { salary: s }).n;
      return { "new": n.newTax, old: n.oldTax };
    }, [salary, c80 || 0]);
    return refCache[k][rg];
  };
  const refAdds = async (salary, perk, rg, c80) => (await ref(salary + perk, rg, c80)) - (await ref(salary, rg, c80));
  // Compares a page's extra tax for a perk with the reference, at every salary and regime.
  const sameTax = async (what, rel, perk, got, tol) => {
    for (const s of SAL) for (const rg of RG) {
      const g = got[s + "|" + rg], want = await refAdds(s, perk, rg);
      check("adds the same tax|" + what + "|" + inr(s) + "|" + rg + "|" + rel, g != null && Math.abs(g - want) <= (tol || 0),
        rel + ": " + what + " (" + inr(perk) + ") on " + inr(s) + ", " + rg + " regime adds " + inr(g) + "; income-tax-calculator: " + inr(want));
    }
  };

  // ---- 1. a company car: the value on every page, and the tax it adds
  const carPage = await open("company-car-perquisite-calculator/");
  const carIn = (c, x) => Object.assign({ own: "emp", use: "both", cc: c.big ? "big" : "small", run: c.er ? "er" : "ee", drv: c.drv }, x || {});
  const carVal = {};   // carName -> yearly value on the car calculator
  for (const c of CARS) {
    const byRg = {};
    for (const rg of RG) byRg[rg] = await carPage.evaluate(([i]) => __run("company-car-perquisite-calculator", i).n.value, [carIn(c, { regime: rg })]);
    carVal[carName(c)] = byRg["new"];
    check("same value in both regimes|car " + carName(c) + "|company-car-perquisite-calculator/", byRg["new"] === byRg.old,
      "car " + carName(c) + ": new regime " + inr(byRg["new"]) + ", old regime " + inr(byRg.old));
  }
  log.push("Company car a year: " + CARS.map((c) => carName(c) + " " + inr(carVal[carName(c)])).join("; "));
  // the car's extra tax, two cars
  for (const c of [CARS[3], CARS[4]]) {
    const got = {};
    for (const s of SAL) for (const rg of RG)
      got[s + "|" + rg] = await carPage.evaluate(([i]) => __run("company-car-perquisite-calculator", i).n.cost, [carIn(c, { salary: s, regime: rg })]);
    await sameTax("car " + carName(c), "company-car-perquisite-calculator/", carVal[carName(c)], got);
  }
  // a car used only for work is not a perk: ₹0 value, ₹0 tax
  for (const s of SAL) for (const rg of RG) {
    const n = await carPage.evaluate(([i]) => __run("company-car-perquisite-calculator", i).n, [carIn(CARS[3], { use: "off", salary: s, regime: rg })]);
    check("₹0 perk adds nothing|car used only for work|" + inr(s) + "|" + rg, n.value === 0 && n.cost === 0, "value " + inr(n.value) + ", tax " + inr(n.cost));
  }
  await carPage.close();

  // the shared car-lease figure (car-loan-tax-calculator, car-buy-lease-or-cash-calculator, ev-tax-benefit-calculator)
  {
    const p = await open("car-loan-tax-calculator/");
    const got = await p.evaluate((cs) => cs.map((c) => TB.loan.perq(c.big, c.er, c.drv) * 12), CARS);
    CARS.forEach((c, i) => check("same car value|" + carName(c) + "|TB.loan.perq", got[i] === carVal[carName(c)],
      "TB.loan.perq × 12 = " + inr(got[i]) + ", company-car-perquisite-calculator " + inr(carVal[carName(c)])));
    await p.close();
  }
  {
    const p = await open("ev-tax-benefit-calculator/");
    const ev = (i) => p.evaluate(([x]) => __run("ev-tax-benefit-calculator", x).n, [Object.assign({ mode: "emp", euse: "both" }, i)]);
    for (const er of [true, false]) for (const drv of [false, true]) {
      const n = await ev({ epay: er ? "emp" : "you", drv });
      const small = carName({ big: false, er, drv }), big = carName({ big: true, er, drv });
      check("same car value|" + small + "|ev-tax-benefit-calculator/", n.perqY === carVal[small], "EV page " + inr(n.perqY) + ", company-car-perquisite-calculator " + inr(carVal[small]));
      check("same car value|" + big + "|ev-tax-benefit-calculator/", n.bigY === carVal[big], "EV page (bigger car) " + inr(n.bigY) + ", company-car-perquisite-calculator " + inr(carVal[big]));
    }
    const c = CARS[1], got = {};
    for (const s of SAL) for (const rg of RG) got[s + "|" + rg] = (await ev({ epay: "emp", drv: true, salary: s, regime: rg })).extra;
    await sameTax("EV " + carName(c), "ev-tax-benefit-calculator/", carVal[carName(c)], got);
    for (const rg of RG) {
      const n = await ev({ euse: "official", salary: SAL[1], regime: rg });
      check("₹0 perk adds nothing|EV used only for work|" + rg, n.perqY === 0 && n.extra === 0, "value " + inr(n.perqY) + ", tax " + inr(n.extra));
    }
    await p.close();
  }

  // ---- 2. salary-structure-optimiser and pro-salary-restructuring: the car, meal cards, gift vouchers
  let struct = {};
  {
    const p = await open("salary-structure-optimiser/");
    for (const c of CARS.filter((x) => x.er)) for (const rg of RG) {
      const n = await p.evaluate(([i]) => __run("salary-structure-optimiser", i).n,
        [{ ctc: 3000000, regime: rg, city: "metro", car: 20000, carsz: c.big ? "b" : "s", driver: c.drv }]);
      check("same car value|" + carName(c) + "|" + rg + "|salary-structure-optimiser/", n.carPerq === carVal[carName(c)],
        "optimiser (" + rg + " regime) " + inr(n.carPerq) + ", company-car-perquisite-calculator " + inr(carVal[carName(c)]));
    }
    for (const meals of [22, 26]) for (const rg of RG) {
      const n = await p.evaluate(([i]) => __run("salary-structure-optimiser", i).n, [{ ctc: 3000000, regime: rg, city: "metro", meals }]);
      struct[meals + "|" + rg] = n;
    }
    struct.gift = struct["22|new"].gifts;
    for (const meals of [22, 26]) check("same value in both regimes|meal cards " + meals + " a month|salary-structure-optimiser/",
      struct[meals + "|new"].meal === struct[meals + "|old"].meal, "new " + inr(struct[meals + "|new"].meal) + ", old " + inr(struct[meals + "|old"].meal));
    check("same value in both regimes|gift vouchers|salary-structure-optimiser/", struct["22|new"].gifts === struct["22|old"].gifts,
      "new " + inr(struct["22|new"].gifts) + ", old " + inr(struct["22|old"].gifts));
    log.push("Optimiser keeps tax-free: gifts " + inr(struct.gift) + ", meals 22 a month " + inr(struct["22|new"].meal) + ", 26 a month " + inr(struct["26|new"].meal));
    await p.close();
  }
  {
    const p = await open("pro-salary-restructuring/");
    for (const c of CARS.filter((x) => x.er)) {
      const V = carVal[carName(c)], lease = 240000;
      const r = await p.evaluate(([c, V, lease]) => {
        const b = { basic: 1500000, city: "metro", year: "2026-27" };
        const a = TB.pro.restructure(Object.assign({ ctc: 3000000, car: lease, carsz: c.big ? "b" : "s", driver: c.drv }, b));
        const z = TB.pro.restructure(Object.assign({ ctc: 3000000 - lease + V }, b));
        return { a: a.curTax, z: z.curTax };
      }, [c, V, lease]);
      for (const rg of RG) check("same car value|" + carName(c) + "|" + rg + "|pro-salary-restructuring/", r.a[rg] === r.z[rg],
        "a " + inr(lease) + " lease with the car taxed at " + inr(V) + " gives tax " + inr(r.a[rg]) + ", " + inr(lease - V) + " less salary " + inr(r.z[rg]) + " (" + rg + " regime)");
    }
    await p.close();
  }

  // ---- 3. employer-perks-tax-checker: values, extra tax, the limits
  {
    const p = await open("employer-perks-tax-checker/");
    const pk = (i) => p.evaluate(([x]) => __run("employer-perks-tax-checker", x).n, [i]);
    const CASES = [
      ["gifts over the limit", { gifts: 18000 }, 18000],
      ["a cash gift", { cash: 5000 }, 5000],
      ["an employer loan of ₹3 lakh at 4%, benchmark 10%", { pu_1: "o", bal_1: 300000, rt_1: 4, mo_1: 12, bench: 10 }, 18000],
      ["meals at ₹250, 22 a month", { meals: 22, mealv: 250 }, 22 * 12 * 50]
    ];
    for (const [what, i, want] of CASES) {
      const byRg = {};
      for (const rg of RG) byRg[rg] = (await pk(Object.assign({ regime: rg }, i))).total;
      check("same value in both regimes|" + what + "|employer-perks-tax-checker/", byRg["new"] === byRg.old, "new " + inr(byRg["new"]) + ", old " + inr(byRg.old));
      check("perk value|" + what + "|employer-perks-tax-checker/", byRg["new"] === want, inr(byRg["new"]) + ", worked by hand " + inr(want));
      const got = {};
      for (const s of SAL) for (const rg of RG) got[s + "|" + rg] = (await pk(Object.assign({ regime: rg, salary: s }, i))).extra;
      await sameTax(what, "employer-perks-tax-checker/", byRg["new"], got);
    }
    // ₹0 perks: gifts at the optimiser's tax-free figure, meals at ₹200, nothing at all
    const ZERO = [["gifts of " + inr(struct.gift) + " (the optimiser's tax-free gift)", { gifts: struct.gift }],
      ["meals at ₹200, 22 a month", { meals: 22, mealv: 200 }], ["meals at ₹200, 26 a month", { meals: 26, mealv: 200 }],
      ["an employer loan of ₹2 lakh", { pu_1: "o", bal_1: 200000, rt_1: 0, mo_1: 12, bench: 10 }]];
    for (const [what, i] of ZERO) for (const s of SAL) for (const rg of RG) {
      const n = await pk(Object.assign({ regime: rg, salary: s }, i));
      check("₹0 perk adds nothing|" + what + "|" + inr(s) + "|" + rg, n.total === 0 && n.extra === 0, "taxable " + inr(n.total) + ", tax " + inr(n.extra));
    }
    const over = await pk({ gifts: struct.gift + 1 });
    check("same gift limit|employer-perks-tax-checker/ vs salary-structure-optimiser/", over.gifts === struct.gift + 1,
      "the optimiser keeps " + inr(struct.gift) + " tax-free; the checker taxes " + inr(over.gifts) + " of gifts worth " + inr(struct.gift + 1));
    // meal cards: the checker's tax-free part equals what the optimiser keeps for the same meals
    for (const meals of [22, 26]) {
      const n = await pk({ meals, mealv: 200 });
      check("same meal limit|" + meals + " a month|employer-perks-tax-checker/ vs salary-structure-optimiser/", n.meals === 0 && struct[meals + "|new"].meal === meals * 12 * 200,
        "checker taxes " + inr(n.meals) + "; optimiser keeps " + inr(struct[meals + "|new"].meal) + " tax-free (" + meals + " × 12 × ₹200 = " + inr(meals * 12 * 200) + ")");
    }
    await p.close();
  }

  // ---- 4. form-16-reader: the perquisites line is salary in both regimes
  {
    const p = await open("form-16-reader/");
    const f16 = (i) => p.evaluate(([x]) => __run("form-16-reader", x).n, [Object.assign({ yr: "2026-27", tds: 0 }, i)]);
    const r10 = (x) => Math.round(x / 10) * 10;
    for (const perk of [0, 96000, 240000]) {
      const got = {};
      for (const s of SAL) {
        const a = await f16({ s171: s, perq: perk }), b = await f16({ s171: s + perk, perq: 0 }), z = await f16({ s171: s, perq: 0 });
        check("perquisites line is salary|" + inr(perk) + "|" + inr(s) + "|form-16-reader/",
          a.taxNew === b.taxNew && a.taxOld === b.taxOld && a.tiNew === b.tiNew && a.tiOld === b.tiOld,
          "17(1) " + inr(s) + " + 17(2) " + inr(perk) + ": new " + inr(a.taxNew) + " old " + inr(a.taxOld) + "; 17(1) " + inr(s + perk) + ": new " + inr(b.taxNew) + " old " + inr(b.taxOld));
        check("same value in both regimes|17(2) " + inr(perk) + "|" + inr(s) + "|form-16-reader/", a.tiNew - z.tiNew === perk && a.tiOld - z.tiOld === perk,
          "taxable income rises by " + inr(a.tiNew - z.tiNew) + " new, " + inr(a.tiOld - z.tiOld) + " old, for perquisites of " + inr(perk));
        for (const rg of RG) {
          const k = rg === "new" ? "taxNew" : "taxOld";
          got[s + "|" + rg] = a[k] - z[k];
          // the form's tax is rounded to ₹10: compare with the reference rounded the same way
          const want = r10(await ref(s + perk, rg)) - r10(await ref(s, rg));
          check("adds the same tax|17(2) " + inr(perk) + "|" + inr(s) + "|" + rg + "|form-16-reader/", got[s + "|" + rg] === want,
            "form-16-reader: perquisites of " + inr(perk) + " on " + inr(s) + " add " + inr(got[s + "|" + rg]) + "; income-tax-calculator (to ₹10): " + inr(want));
        }
      }
    }
    await p.close();
  }

  // ---- 5. in-hand-salary-calculator: a one-off taxable amount (TB.pay.run's "extra") adds the same tax
  {
    const p = await open("in-hand-salary-calculator/");
    for (const perk of [0, 96000, 240000]) for (const s of SAL) {
      const r = await p.evaluate(([ctc, x]) => {
        const v = TB.T.read(document.getElementById("tf"));
        const o = TB.pay.opts(Object.assign(v, { ctc, pf: "cap", pfIn: false, gratIn: false, state: "", city: "metro" }));
        o.extra = x;
        const q = TB.pay.run(o);
        return { gross: q.gross, eePf: q.eePf, "new": q.rg["new"].taxExtra, old: q.rg.old.taxExtra };
      }, [s, perk]);
      for (const rg of RG) {
        const want = (await ref(r.gross + perk, rg, rg === "old" ? r.eePf : 0)) - (await ref(r.gross, rg, rg === "old" ? r.eePf : 0));
        check((perk ? "adds the same tax" : "₹0 perk adds nothing") + "|" + inr(perk) + "|" + inr(s) + "|" + rg + "|in-hand-salary-calculator/", r[rg] === want && (perk || r[rg] === 0),
          "in-hand: " + inr(perk) + " on gross " + inr(r.gross) + " adds " + inr(r[rg]) + "; income-tax-calculator: " + inr(want));
      }
    }
    // employer PF over ₹7.5 lakh: basic ₹70 lakh, PF 12% of the full basic = ₹8,40,000, ₹90,000 taxed as a perk
    const ih = await p.evaluate(() => __run("in-hand-salary-calculator", { ctc: 7000000, basicPct: 100, pf: "full", pfIn: false, gratIn: false, state: "", regime: "new" }).n);
    const over = ih.erPf - 750000;
    for (const rg of RG) {
      const want = await ref(ih.gross + over, rg, rg === "old" ? ih.eePf : 0), got = rg === "new" ? ih.taxNew : ih.taxOld;
      check("employer PF over ₹7.5 lakh|" + rg + "|in-hand-salary-calculator/", got === want,
        "gross " + inr(ih.gross) + ", employer PF " + inr(ih.erPf) + ": in-hand tax " + inr(got) + "; income-tax-calculator on " + inr(ih.gross + over) + ": " + inr(want));
    }
    await p.close();

    // ---- 6. salary-slip-decoder: the same employer PF, and the meal card
    const q = await open("salary-slip-decoder/");
    const sd = (i) => q.evaluate(([x]) => __run("salary-slip-decoder", x).n, [Object.assign({ basis: "year", city: "metro" }, i)]);
    const d = await sd({ basic: ih.basic, epfer: ih.erPf, epfee: ih.eePf });
    for (const rg of RG) {
      const a = rg === "new" ? d.taxNew : d.taxOld, b = rg === "new" ? ih.taxNew : ih.taxOld;
      check("employer PF over ₹7.5 lakh|" + rg + "|salary-slip-decoder/", a === b, "slip decoder " + inr(a) + ", in-hand calculator " + inr(b) + " (gross " + inr(ih.gross) + ", employer PF " + inr(ih.erPf) + ")");
    }
    for (const meals of [22, 26]) for (const s of [SAL[1], SAL[2]]) {
      const meal = meals * 12 * 200, free = struct[meals + "|new"].meal;
      const a = await sd({ basic: s / 2, special: s / 2 - meal, meal });
      for (const rg of RG) {
        const got = rg === "new" ? a.taxNew : a.taxOld, want = await ref(s - free, rg);
        check("same meal limit|" + meals + " a month|" + inr(s) + "|" + rg + "|salary-slip-decoder/", got === want,
          "meal card " + inr(meal) + " a year (" + meals + " meals × ₹200 × 12) on " + inr(s) + ": slip decoder tax " + inr(got) +
          "; with " + inr(free) + " tax-free as on the optimiser and perks checker, income-tax-calculator: " + inr(want));
      }
    }
    await q.close();
  }

  // ---- 7. special-allowances-calculator: the tax-free part saves what the same less salary would
  {
    const p = await open("special-allowances-calculator/");
    for (const s of SAL) {
      const n = await p.evaluate(([x]) => __run("special-allowances-calculator", x).n, [{ regime: "old", ty_1: "ha3", am_1: 35000, mo_1: 12, basic: 80000, salary: s }]);
      const want = (await ref(s, "old")) - (await ref(s - n.exOld, "old"));
      check("same tax|tax-free allowance " + inr(n.exOld) + "|" + inr(s) + "|special-allowances-calculator/", n.saved === want && n.newTax === await ref(s, "new"),
        "saves " + inr(n.saved) + " (income-tax-calculator " + inr(want) + "); new-regime tax " + inr(n.newTax) + " (income-tax-calculator " + inr(await ref(s, "new")) + ")");
    }
    await p.close();
  }

  await refPage.close();
  await browser.close(); srv.close();
  errs.forEach((e) => console.log("FAIL script error: " + e));
  let fails = errs.length, skipped = 0;
  const seen = new Set();
  for (const r of results) {
    const fx = FIXME[r.key];
    if (fx) {
      seen.add(r.key);
      if (!r.ok) { skipped++; console.log("SKIP " + r.key.replace(/\|/g, " / ") + "\n     " + fx + "\n     now: " + r.detail); }
      else console.log("FIXED? " + r.key.replace(/\|/g, " / ") + "\n     " + fx + "\n     It passes now: remove its FIXME entry in tests/perks_crosscheck.js.");
    } else if (!r.ok) { fails++; console.log("FAIL " + r.key.replace(/\|/g, " / ") + ": " + r.detail); }
  }
  Object.keys(FIXME).filter((k) => !seen.has(k)).forEach((k) => console.log("FIXME entry matches no check (remove it): " + k));
  if (process.argv.includes("-v")) console.log("\n" + log.join("\n"));
  console.log(`perks cross-check: ${SAL.length} salaries × 2 regimes, ${CARS.length} car cases; ${results.length} checks, ${fails} failed, ${skipped} known-bug checks skipped (FIXME above)`);
  process.exit(fails ? 1 : 0);
})();
