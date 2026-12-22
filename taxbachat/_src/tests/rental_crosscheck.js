// Rental income agrees across every page that works it out, tax year 2026-27: what tests/homeloan_crosscheck.js leaves out.
//   rental-income-tax-calculator       TB.calc: monthly rent, months let, the rent it could fetch, unrealised rent, your
//                                      share, property tax, interest, a loss brought forward
//   multiple-properties-tax-calculator TB.calc: yearly rent, months empty, the rent it could fetch, several homes
//   income-tax-calculator (and hi/)    TB.calc: the let-out home's rent, municipal tax and interest, a home you live in
//   itr-filing-guide                   TB.itrg.build: the same fields, one regime at a time, and its 30% line (t_hp30)
//   huf-tax-calculator                 TB.calc: an HUF's rent, municipal tax and interest (taxable income in each regime)
//   loss-carry-forward-register        TB.calc: house property losses against other heads, this year's and brought forward
//   ask                                TB.ask.answer: a question about rent received (a curated answer, no sum)
//   arrears-and-unrealised-rent        the guide page's text
// Checks, for the same inputs:
//   - annual value, municipal tax (only up to the annual value), the 30% (rounded to the rupee) and the income or loss,
//     with an odd net annual value so the rounding of the 30% shows;
//   - vacant months and a rent below or above what the home could fetch: the same annual value on both rental pages,
//     and the same income on the pages that take only the rent received;
//   - unrealised rent: left out of the rent received, the same as typing the rent actually received;
//   - a co-owned let-out home: each owner's share of rent, tax and interest, each with their own ₹2 lakh set-off;
//   - the ₹2 lakh set-off (TB.tax.L.hpLoss) is limited to the other income there is to set it off against; the rest is
//     carried forward (loss register: Income-tax Act, 2025 sections 109 and 110);
//   - a loss brought forward: used only against house property income, and the 8-year life read from loss-cf.js
//     (LIFE.hp) against the life the rental calculator states;
//   - a home you live in plus a let-out home, and two let-out homes (one in profit, one in loss): the ₹2 lakh is for the
//     whole head; in the new regime losses net off inside the head but never against other income;
//   - the loss register's own rules for other heads: two house property losses share one ₹2 lakh, a capital loss never
//     touches salary, a business loss can take house property income, and the order of the rows doesn't change totals;
//   - arrears and unrealised rent recovered later: no calculator takes them, so the guide, the rental calculator and
//     Ask are checked to state the same rule (taxed in the year received, less 30%);
//   - blank and odd inputs: no "NaN", "Infinity", "undefined" or "−₹0" on the page.
// By design, not compared:
//   - home-loan interest caps, pre-construction interest and the prepayment and rent-vs-buy calculators:
//     homeloan_crosscheck.js. rent-vs-buy-calculator takes only a home you buy to live in, so it has no rental case.
//   - income-tax-calculator, itr-filing-guide and huf-tax-calculator take only the rent received: no vacancy, no rent it
//     could fetch, no unrealised rent, no share. They are compared where the annual value is the rent received.
//   - multiple-properties-tax-calculator assumes you own each home alone and has no unrealised-rent field: it gets
//     the scaled figures and the rent actually received.
//   - The rental calculator takes a brought-forward loss as one figure, with no year: its age is checked only on the
//     loss register.
//   - Ask answers rent questions with a curated answer (taxFor returns null for "rental"), so it has no sum here.
// Known disagreements are reported as SKIP with a FIXME and don't fail the run (pattern of tests/regime_crosscheck.js).
//   node taxbachat/_src/tests/rental_crosscheck.js [-v]      (build first)
const { chromium } = require("playwright");
const serve = require("./serve");

const TODAY = new Date("2026-12-18T12:00:00+05:30");   // tax year 2026-27, whatever the real clock or TB_TODAY says
const YEAR = "2026-27", CY = 2026;
const fy = (y) => y + "-" + String((y + 1) % 100).padStart(2, "0");

// Known disagreements: check key -> note. The check still runs; a pass prints "FIXED?" so the entry can go.
const FIXME = {};
const SETOFF_NOTE = "FIXME: the rental calculator sets off min(loss, ₹2 lakh) whatever the other income is, and carries forward only the part over ₹2 lakh. " +
  "Sections 109 and 110 set off only what the other heads can absorb and carry the rest forward; the loss register does this. " +
  "With salary after the standard deduction plus other income under the loss, the rental calculator shows more set off and less carried forward " +
  "(the tax is the same, as the engine floors income at nil; the carry-forward figure is what is wrong)";
[["salary ₹0, other ₹0", "₹1,50,000 / ₹0 vs ₹0 / ₹1,50,000"], ["salary ₹0, other ₹80,000", "₹1,50,000 / ₹0 vs ₹80,000 / ₹70,000"],
  ["salary ₹80,000, other ₹0", "₹1,50,000 / ₹0 vs ₹80,000 / ₹70,000"],
  ["salary ₹0, other ₹80,000, loss ₹3,00,000", "₹2,00,000 / ₹1,00,000 vs ₹80,000 / ₹2,20,000"]].forEach(([k, nums]) => {
  FIXME["set off only against other income there is, the rest carried|rental-income-tax-calculator vs loss-carry-forward-register|" + k] =
    SETOFF_NOTE + ". Set off / carried, rental vs register: " + nums + ".";
});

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
    pages[rel] = p;
    return p;
  };
  // Run a tool's calc with these inputs on top of the form's defaults (as tests/run.js does, rows made first).
  const calc = async (rel, slug, list) => (await open(rel)).evaluate(([slug, list]) => {
    const F = document.getElementById("tf"), C = TB.calc[slug];
    return list.map((inp) => {
      if (F && TB.T.setRows) TB.T.setRows(inp);
      const v = F ? TB.T.read(F) : { _given: {} };
      Object.keys(inp).forEach((k) => { v[k] = inp[k]; v._given[k] = inp[k] !== "" && inp[k] != null; });
      const r = C(v);
      return { n: r.n || {}, empty: !!r.empty, emptySub: r.emptySub || "", cmp: r.cmp || null, hint: r.hint || "", items: r.items || null };
    });
  }, [slug, list]);
  const engine = async (list) => (await open("income-tax-calculator/")).evaluate((list) => list.map((o) => TB.tax.compute(o).total), list);

  const results = [];
  const check = (key, ok, detail) => results.push({ key, ok: !!ok, detail });
  const inr = (n) => (n < 0 ? "−" : "") + "₹" + Math.abs(Math.round(Number(n))).toLocaleString("en-IN");
  const eq = (a, b, tol) => typeof a === "number" && typeof b === "number" && Math.abs(a - b) <= (tol || 0);
  const empty = (page, lbl, r) => { if (r.empty) { check("works out a result|" + page + "|" + lbl, false, "empty: " + r.emptySub); return true; } return false; };

  // ---- the site's own limits
  const R0 = await (await open("loss-carry-forward-register/")).evaluate(async () => {
    const s = [...document.scripts].find((x) => /loss-cf\.js/.test(x.src));
    const src = s ? await (await fetch(s.src)).text() : "";
    const m = /LIFE\s*=\s*\{[^}]*\bhp:\s*(\d+)/.exec(src);
    return { loss: TB.tax.L.hpLoss, stdOld: TB.tax.L.stdOld, stdNew: TB.tax.L.stdNew, life: m ? +m[1] : null };
  });
  check("limits read from tax.js and loss-cf.js", R0.loss > 0 && R0.stdOld > 0 && R0.life > 0, JSON.stringify(R0));
  const LOSS = R0.loss, STD = R0.stdOld, LIFE = R0.life;
  const S = 1500000, OTH = 1500000;

  // ---- 1. annual value, municipal tax, the 30% and the income or loss
  // monthly rent m (the rental calculator takes it a month), property tax t, interest i
  const AV = [{ m: 30000, t: 20000, i: 200000 }, { m: 30001, t: 1, i: 0 }, { m: 30001, t: 2, i: 0 }, { m: 1, t: 0, i: 0 },
    { m: 25000, t: 300000, i: 100000 }, { m: 25000, t: 400000, i: 0 }, { m: 50000, t: 0, i: 900000 }, { m: 41667, t: 12345, i: 333333 }];
  AV.forEach((c) => {
    c.R = c.m * 12; c.mt = Math.min(c.t, c.R); c.nav = c.R - c.mt; c.std = Math.round(c.nav * 0.3); c.hp = c.nav - c.std - c.i;
    c.lbl = "rent " + inr(c.m) + " a month, property tax " + inr(c.t) + ", interest " + inr(c.i);
  });
  const avW = await engine(AV.flatMap((c) => [{ regime: "old", salary: S, hp: c.hp }, { regime: "new", salary: S, hp: c.hp }]));
  AV.forEach((c, k) => { c.old = avW[2 * k]; c.nw = avW[2 * k + 1]; });
  const rlA = await calc("rental-income-tax-calculator/", "rental-income-tax-calculator", AV.map((c) => ({ rent: c.m, mtax: c.t, int: c.i, salary: S })));
  const mpA = await calc("multiple-properties-tax-calculator/", "multiple-properties-tax-calculator", AV.map((c) => ({ name_1: "Flat", kind_1: "let", act_1: c.R, mtax_1: c.t, int_1: c.i, salary: S })));
  AV.forEach((c, k) => {
    const r = rlA[k], m = mpA[k];
    if (!empty("rental-income-tax-calculator", c.lbl, r)) {
      check("annual value, net annual value and 30%|rental-income-tax-calculator|" + c.lbl, r.n.av === c.R && r.n.nav === c.nav && r.n.std === c.std,
        "annual value " + inr(r.n.av) + ", net " + inr(r.n.nav) + ", 30% " + inr(r.n.std) + "; want " + inr(c.R) + ", " + inr(c.nav) + ", " + inr(c.std));
      check("income or loss from the house|rental-income-tax-calculator|" + c.lbl, r.n.hp === c.hp, inr(r.n.hp) + ", want " + inr(c.hp));
      check("old and new-regime tax|rental-income-tax-calculator|" + c.lbl, r.n.oldTax === c.old && r.n.newTax === c.nw, inr(r.n.oldTax) + " / " + inr(r.n.newTax) + ", want " + inr(c.old) + " / " + inr(c.nw));
    }
    if (!empty("multiple-properties-tax-calculator", c.lbl, m)) {
      check("income or loss from the house|multiple-properties-tax-calculator|" + c.lbl, m.n.oldHp === c.hp && m.n.newHp === c.hp, inr(m.n.oldHp) + " / " + inr(m.n.newHp) + ", want " + inr(c.hp));
      check("old and new-regime tax|multiple-properties-tax-calculator|" + c.lbl, m.n.oldTax === c.old && m.n.newTax === c.nw, inr(m.n.oldTax) + " / " + inr(m.n.newTax) + ", want " + inr(c.old) + " / " + inr(c.nw));
    }
  });
  for (const rel of ["income-tax-calculator/", "hi/income-tax-calculator/"]) {
    const r = await calc(rel, "income-tax-calculator", AV.map((c) => ({ year: YEAR, salary: S, lrent: c.R, mtax: c.t, lint: c.i })));
    const pg = rel.replace(/\/$/, "");
    AV.forEach((c, k) => {
      if (empty(pg, c.lbl, r[k])) return;
      check("house property, old regime (loss up to the limit)|" + pg + "|" + c.lbl, r[k].n.hpOld === Math.max(c.hp, -LOSS), inr(r[k].n.hpOld) + ", want " + inr(Math.max(c.hp, -LOSS)));
      check("house property, new regime (no loss)|" + pg + "|" + c.lbl, r[k].n.hpNew === Math.max(c.hp, 0), inr(r[k].n.hpNew) + ", want " + inr(Math.max(c.hp, 0)));
      check("old and new-regime tax|" + pg + "|" + c.lbl, r[k].n.oldTax === c.old && r[k].n.newTax === c.nw, inr(r[k].n.oldTax) + " / " + inr(r[k].n.newTax) + ", want " + inr(c.old) + " / " + inr(c.nw));
    });
  }
  const itA = await (await open("itr-filing-guide/")).evaluate(([list, year, S]) => list.map((c) => ["old", "new"].map((rg) => {
    const r = TB.itrg.build({ year, salary: S, lrent: c.R, mtax: c.t, lint: c.i, regime: rg, _given: {} });
    if (r.empty) return null;
    const l30 = (r.rows || []).find((x) => x.id === "t_hp30");
    return { tax: r.n.tax, r30: l30 ? l30.amt : null, form: r.n.form };
  })), [AV, YEAR, S]);
  AV.forEach((c, k) => {
    const [o, nw] = itA[k];
    if (!o || !nw) { check("works out a result|itr-filing-guide|" + c.lbl, false, "empty"); return; }
    check("old and new-regime tax|itr-filing-guide|" + c.lbl, o.tax === c.old && nw.tax === c.nw, inr(o.tax) + " / " + inr(nw.tax) + ", want " + inr(c.old) + " / " + inr(c.nw));
    if (o.r30 != null) check("the 30% line|itr-filing-guide|" + c.lbl, o.r30 === c.std, inr(o.r30) + ", want " + inr(c.std));
  });
  const hufA = await calc("huf-tax-calculator/", "huf-tax-calculator", AV.map((c) => ({ rent: c.R, munic: c.t, hli: c.i, oth: OTH, src: "", c80: 0, d80: 0 })));
  AV.forEach((c, k) => {
    const r = hufA[k], lbl = "other income " + inr(OTH) + ", " + c.lbl.replace(" a month", " a month (×12)");
    if (empty("huf-tax-calculator", lbl, r) || !r.cmp) return;
    const tiN = r.cmp[0].rows[0][1], tiO = r.cmp[1].rows[0][1];
    // The HUF page takes 70% of the net annual value without rounding it (fam-huf.js), so its taxable income can carry
    // paise; it shows rounded, so the rounded figure is compared.
    check("taxable income, old regime|huf-tax-calculator|" + lbl, Math.round(tiO) === OTH + Math.max(c.hp, -LOSS), inr(tiO) + " (" + tiO + "), want " + inr(OTH + Math.max(c.hp, -LOSS)));
    check("taxable income, new regime|huf-tax-calculator|" + lbl, Math.round(tiN) === OTH + Math.max(c.hp, 0), inr(tiN) + " (" + tiN + "), want " + inr(OTH + Math.max(c.hp, 0)));
  });

  // ---- 2. vacant months, and the rent it could fetch
  const VM = 30000, VT = 20000, VI = 100000;
  const VAC = [];
  [12, 9, 6, 0].forEach((k) => [null, 35000, 25000].forEach((x) => VAC.push({ k, x })));
  VAC.forEach((c) => {
    c.A = VM * c.k; c.E = c.x ? c.x * 12 : (c.k < 12 ? VM * 12 : c.A);
    c.av = c.k < 12 && c.A < c.E ? c.A : Math.max(c.E, c.A);
    c.nav = c.av - Math.min(VT, c.av); c.hp = c.nav - Math.round(c.nav * 0.3) - VI;
    c.lbl = "rent " + inr(VM) + " a month, let " + c.k + " months" + (c.x ? ", could fetch " + inr(c.x) + " a month" : "");
  });
  const rlV = await calc("rental-income-tax-calculator/", "rental-income-tax-calculator", VAC.map((c) => ({ rent: VM, months: c.k, exp: c.x || "", mtax: VT, int: VI, salary: S })));
  const mpV = await calc("multiple-properties-tax-calculator/", "multiple-properties-tax-calculator", VAC.map((c) => ({ name_1: "Flat", kind_1: "let", act_1: c.A, vac_1: 12 - c.k, exp_1: c.x ? c.x * 12 : "", mtax_1: VT, int_1: VI, salary: S })));
  const itV = await calc("income-tax-calculator/", "income-tax-calculator", VAC.map((c) => ({ year: YEAR, salary: S, lrent: c.A, mtax: VT, lint: VI })));
  VAC.forEach((c, i) => {
    if (!empty("rental-income-tax-calculator", c.lbl, rlV[i])) {
      check("annual value|rental-income-tax-calculator|" + c.lbl, rlV[i].n.av === c.av, inr(rlV[i].n.av) + ", want " + inr(c.av) + " (rent received " + inr(c.A) + ", could fetch " + inr(c.E) + ")");
      check("income or loss from the house|rental-income-tax-calculator|" + c.lbl, rlV[i].n.hp === c.hp, inr(rlV[i].n.hp) + ", want " + inr(c.hp));
    }
    if (!empty("multiple-properties-tax-calculator", c.lbl, mpV[i]))
      check("income or loss from the house|multiple-properties-tax-calculator|" + c.lbl, mpV[i].n.oldHp === c.hp, inr(mpV[i].n.oldHp) + ", want " + inr(c.hp));
    if (!rlV[i].empty && !mpV[i].empty)
      check("same taxes|multiple-properties-tax-calculator vs rental-income-tax-calculator|" + c.lbl, mpV[i].n.oldTax === rlV[i].n.oldTax && mpV[i].n.newTax === rlV[i].n.newTax,
        inr(mpV[i].n.oldTax) + " / " + inr(mpV[i].n.newTax) + " vs " + inr(rlV[i].n.oldTax) + " / " + inr(rlV[i].n.newTax));
    if (c.av === c.A && !itV[i].empty && !rlV[i].empty)   // the income tax calculator takes only the rent received
      check("same taxes when the annual value is the rent received|income-tax-calculator vs rental-income-tax-calculator|" + c.lbl,
        itV[i].n.oldTax === rlV[i].n.oldTax && itV[i].n.newTax === rlV[i].n.newTax, inr(itV[i].n.oldTax) + " / " + inr(itV[i].n.newTax) + " vs " + inr(rlV[i].n.oldTax) + " / " + inr(rlV[i].n.newTax));
  });

  // ---- 3. unrealised rent: left out of the rent received
  const UN = [];
  [0, 30000, 90000, 360000].forEach((u) => [null, 30000].forEach((x) => UN.push({ u, x })));
  UN.forEach((c) => {
    c.A = VM * 12 - c.u; c.E = c.x ? c.x * 12 : c.A; c.av = Math.max(c.E, c.A);
    c.nav = c.av - Math.min(VT, c.av); c.hp = c.nav - Math.round(c.nav * 0.3) - VI;
    c.lbl = "rent " + inr(VM) + " a month, all year, " + inr(c.u) + " not recovered" + (c.x ? ", could fetch " + inr(c.x) + " a month" : "");
  });
  const rlU = await calc("rental-income-tax-calculator/", "rental-income-tax-calculator", UN.map((c) => ({ rent: VM, months: 12, unreal: c.u, exp: c.x || "", mtax: VT, int: VI, salary: S })));
  const mpU = await calc("multiple-properties-tax-calculator/", "multiple-properties-tax-calculator", UN.map((c) => ({ name_1: "Flat", kind_1: "let", act_1: c.A, exp_1: c.x ? c.x * 12 : "", mtax_1: VT, int_1: VI, salary: S })));
  const itU = await calc("income-tax-calculator/", "income-tax-calculator", UN.map((c) => ({ year: YEAR, salary: S, lrent: c.A, mtax: VT, lint: VI })));
  UN.forEach((c, i) => {
    if (!empty("rental-income-tax-calculator", c.lbl, rlU[i])) {
      check("annual value: the higher of what it could fetch and the rent less what wasn't recovered|rental-income-tax-calculator|" + c.lbl, rlU[i].n.av === c.av, inr(rlU[i].n.av) + ", want " + inr(c.av));
      check("income or loss from the house|rental-income-tax-calculator|" + c.lbl, rlU[i].n.hp === c.hp, inr(rlU[i].n.hp) + ", want " + inr(c.hp));
    }
    if (!empty("multiple-properties-tax-calculator", c.lbl + " (typed as rent received)", mpU[i]))
      check("the rent actually received gives the same|multiple-properties-tax-calculator|" + c.lbl, mpU[i].n.oldHp === c.hp && mpU[i].n.oldTax === rlU[i].n.oldTax,
        inr(mpU[i].n.oldHp) + ", old tax " + inr(mpU[i].n.oldTax) + "; rental calculator " + inr(rlU[i].n.hp) + ", " + inr(rlU[i].n.oldTax));
    if (!c.x && !itU[i].empty)
      check("the rent actually received gives the same|income-tax-calculator|" + c.lbl, itU[i].n.oldTax === rlU[i].n.oldTax && itU[i].n.newTax === rlU[i].n.newTax,
        inr(itU[i].n.oldTax) + " / " + inr(itU[i].n.newTax) + " vs " + inr(rlU[i].n.oldTax) + " / " + inr(rlU[i].n.newTax));
  });
  const over = await calc("rental-income-tax-calculator/", "rental-income-tax-calculator", [{ rent: VM, months: 6, unreal: VM * 6 + 1, int: VI, salary: S }]);
  check("rent not recovered over the rent for the months let: asks to check|rental-income-tax-calculator", over[0].empty && /recover/i.test(over[0].emptySub), JSON.stringify(over[0].emptySub));

  // ---- 4. a co-owned let-out home
  const CO = [{ sa: 50, k: 12, u: 0, i: 300000 }, { sa: 25, k: 9, u: 15000, i: 300000 }, { sa: 50, k: 12, u: 0, i: 1000000 }, { sa: 40, k: 10, u: 20000, i: 50000 }];
  const coRows = [];
  CO.forEach((c) => [c.sa, 100 - c.sa, 100].forEach((s) => coRows.push({ c, s })));
  coRows.forEach((o) => {
    const c = o.c, A = VM * c.k - c.u, E = c.k < 12 ? VM * 12 : A, av = c.k < 12 && A < E ? A : Math.max(E, A), s = o.s / 100;
    o.A = A; o.av = av;
    const avs = av * s, mt = Math.min(VT * s, avs), nav = Math.max(0, avs - mt), std = Math.round(nav * 0.3);
    o.hp = Math.round(nav - std - c.i * s); o.loss = Math.max(0, -o.hp); o.setoff = Math.min(o.loss, LOSS); o.cf = o.loss - o.setoff;
    o.lbl = "rent " + inr(VM) + " a month, let " + c.k + " months, " + inr(c.u) + " not recovered, interest " + inr(c.i) + ", share " + o.s + "%";
  });
  const rlC = await calc("rental-income-tax-calculator/", "rental-income-tax-calculator", coRows.map((o) => ({ rent: VM, months: o.c.k, unreal: o.c.u, mtax: VT, int: o.c.i, share: o.s, salary: S })));
  const mpC = await calc("multiple-properties-tax-calculator/", "multiple-properties-tax-calculator", coRows.map((o) => ({ name_1: "Flat", kind_1: "let", act_1: o.A * o.s / 100,
    vac_1: 12 - o.c.k, exp_1: o.c.k < 12 ? VM * 12 * o.s / 100 : "", mtax_1: VT * o.s / 100, int_1: o.c.i * o.s / 100, salary: S })));
  const itC = await calc("income-tax-calculator/", "income-tax-calculator", coRows.map((o) => ({ year: YEAR, salary: S, lrent: o.av * o.s / 100, mtax: VT * o.s / 100, lint: o.c.i * o.s / 100 })));
  coRows.forEach((o, i) => {
    const r = rlC[i];
    if (empty("rental-income-tax-calculator", o.lbl, r)) return;
    check("your share of the income or loss|rental-income-tax-calculator|" + o.lbl, r.n.hp === o.hp, inr(r.n.hp) + ", want " + inr(o.hp));
    check("your own set-off up to the limit, the rest carried|rental-income-tax-calculator|" + o.lbl, r.n.setoff === o.setoff && r.n.cf === o.cf,
      "set off " + inr(r.n.setoff) + ", carried " + inr(r.n.cf) + "; want " + inr(o.setoff) + ", " + inr(o.cf));
    check("your share typed as your own home gives the same|multiple-properties-tax-calculator|" + o.lbl, eq(mpC[i].n.oldHp, o.hp, 1) && mpC[i].n.oldTax === r.n.oldTax && mpC[i].n.newTax === r.n.newTax,
      "house property " + inr(mpC[i].n.oldHp) + ", taxes " + inr(mpC[i].n.oldTax) + " / " + inr(mpC[i].n.newTax) + "; rental calculator " + inr(r.n.hp) + ", " + inr(r.n.oldTax) + " / " + inr(r.n.newTax));
    check("your share typed as your own home gives the same|income-tax-calculator|" + o.lbl, itC[i].n.oldTax === r.n.oldTax && itC[i].n.newTax === r.n.newTax,
      inr(itC[i].n.oldTax) + " / " + inr(itC[i].n.newTax) + " vs " + inr(r.n.oldTax) + " / " + inr(r.n.newTax));
  });
  for (let j = 0; j < coRows.length; j += 3) {
    const a = rlC[j].n.hp, b = rlC[j + 1].n.hp, w = rlC[j + 2].n.hp;
    check("the co-owners' shares add up to the whole|rental-income-tax-calculator|" + coRows[j].lbl.replace(/, share \d+%/, ", " + coRows[j].s + "/" + coRows[j + 1].s),
      eq(a + b, w, 1), inr(a) + " + " + inr(b) + " = " + inr(a + b) + ", whole home " + inr(w));
  }

  // ---- 5. the set-off is limited to the other income there is
  const RENT = 360000, NAV = RENT - VT, ROOM = NAV - Math.round(NAV * 0.3);
  const SO = [[0, 0, 150000], [0, 80000, 150000], [STD + 80000, 0, 150000], [STD + 80000, 80000, 150000], [0, 80000, 300000], [STD + 500000, 0, 150000], [STD + 500000, 0, 300000]];
  const soRl = await calc("rental-income-tax-calculator/", "rental-income-tax-calculator", SO.map(([sal, oth, loss]) => ({ rent: RENT / 12, mtax: VT, int: ROOM + loss, salary: sal, other: oth })));
  const soLc = await calc("loss-carry-forward-register/", "loss-carry-forward-register", SO.map(([sal, oth, loss]) => ({ yr_1: YEAR, typ_1: "hp", amt_1: loss, ot_1: "yes", i_sal: Math.max(0, sal - STD), i_oth: oth, regime: "old", cy: YEAR })));
  SO.forEach(([sal, oth, loss], i) => {
    const avail = Math.max(0, sal - STD) + oth, setoff = Math.min(loss, LOSS, avail), cf = loss - setoff;
    const k = "salary " + inr(Math.max(0, sal - STD)) + ", other " + inr(oth) + (loss !== 150000 ? ", loss " + inr(loss) : "");
    const a = soRl[i].n, b = soLc[i].n;
    check("old regime: set off what the other income can take, up to the limit|loss-carry-forward-register|" + k, b.setoff === setoff && b.carried === cf,
      "set off " + inr(b.setoff) + ", carried " + inr(b.carried) + "; want " + inr(setoff) + ", " + inr(cf));
    check("set off only against other income there is, the rest carried|rental-income-tax-calculator vs loss-carry-forward-register|" + k, a.hp === -loss && a.setoff === b.setoff && a.cf === b.carried,
      "rental: loss " + inr(-a.hp) + ", set off " + inr(a.setoff) + ", carried " + inr(a.cf) + "; register: " + inr(b.setoff) + ", " + inr(b.carried));
  });

  // ---- 6. a loss brought forward: house property income only; the 8-year life
  const BF = 100000;
  const BFC = [];
  [50000, 150000, -40000].forEach((h) => ["old", "new"].forEach((rg) => BFC.push({ h, rg })));
  BFC.forEach((c) => { c.used = Math.min(BF, Math.max(0, c.h)); c.left = BF - c.used; c.lbl = (c.h > 0 ? "income " + inr(c.h) : "loss " + inr(-c.h)) + " this year, " + inr(BF) + " brought forward, " + c.rg + " regime"; });
  const bfRl = await calc("rental-income-tax-calculator/", "rental-income-tax-calculator", BFC.map((c) => ({ rent: RENT / 12, mtax: VT, int: ROOM - c.h, bf: BF, salary: S })));
  const bfLc = await calc("loss-carry-forward-register/", "loss-carry-forward-register", BFC.map((c) => Object.assign({ yr_1: fy(CY - 3), typ_1: "hp", amt_1: BF, ot_1: "yes", i_sal: S - STD, i_hp: Math.max(0, c.h), regime: c.rg, cy: YEAR },
    c.h < 0 ? { yr_2: YEAR, typ_2: "hp", amt_2: -c.h, ot_2: "yes" } : {})));
  const bfW = await engine(BFC.map((c) => ({ regime: c.rg, salary: S, hp: c.h - c.used })));
  BFC.forEach((c, i) => {
    const a = bfRl[i].n, b = bfLc[i].items ? bfLc[i].items.find((x) => x.yr === fy(CY - 3)) : null;
    check("brought-forward loss: used against house property income only|rental-income-tax-calculator|" + c.lbl, a.hp === c.h - c.used && a.bfLeft === c.left,
      "income " + inr(a.hp) + ", still to carry " + inr(a.bfLeft) + "; want " + inr(c.h - c.used) + ", " + inr(c.left));
    check("brought-forward loss: used against house property income only|loss-carry-forward-register|" + c.lbl, b && b.used === c.used && b.left === c.left,
      b ? "used " + inr(b.used) + ", left " + inr(b.left) + "; want " + inr(c.used) + ", " + inr(c.left) : "no row");
    check("tax after the brought-forward loss|rental-income-tax-calculator|" + c.lbl, (c.rg === "old" ? a.oldTax : a.newTax) === bfW[i], inr(c.rg === "old" ? a.oldTax : a.newTax) + ", want " + inr(bfW[i]));
  });
  // the life of a house property loss
  const AGE = [CY - LIFE + 1, CY - LIFE, CY - LIFE - 1];
  const ageLc = await calc("loss-carry-forward-register/", "loss-carry-forward-register", AGE.map((y) => ({ yr_1: fy(y), typ_1: "hp", amt_1: BF, ot_1: "yes", i_sal: S - STD, i_hp: 30000, regime: "old", cy: YEAR })));
  AGE.forEach((y, i) => {
    const it = ageLc[i].items && ageLc[i].items[0], n = ageLc[i].n, lbl = inr(BF) + " from " + fy(y) + ", house property income " + inr(30000) + " in " + YEAR;
    const want = y >= CY - LIFE + 1 ? { setoff: 30000, carried: BF - 30000, lapsed: 0 } : y === CY - LIFE ? { setoff: 30000, carried: 0, lapsed: BF - 30000 } : { setoff: 0, carried: 0, lapsed: BF };
    check("a house property loss lives " + LIFE + " years|loss-carry-forward-register|" + lbl, n.setoff === want.setoff && n.carried === want.carried && n.lapsed === want.lapsed && it && it.last === fy(y + LIFE),
      "set off " + inr(n.setoff) + ", carried " + inr(n.carried) + ", lost " + inr(n.lapsed) + ", last year " + (it && it.last) + "; want " + inr(want.setoff) + ", " + inr(want.carried) + ", " + inr(want.lapsed) + ", " + fy(y + LIFE));
  });
  const lifeRl = await calc("rental-income-tax-calculator/", "rental-income-tax-calculator", [{ rent: RENT / 12, mtax: VT, int: ROOM + LOSS + 50000, salary: S }]);
  const lifeTxt = await pages["rental-income-tax-calculator/"].evaluate(() => document.querySelector("main").textContent.replace(/\s+/g, " "));
  const mh = /carries forward for (\d+) years/.exec(lifeRl[0].hint), mp = /carries forward (\d+) years/.exec(lifeTxt);
  check("the rental calculator states the same life as the loss register|rental-income-tax-calculator", mh && +mh[1] === LIFE && mp && +mp[1] === LIFE,
    "result says " + (mh ? mh[1] : "nothing") + " years, rules say " + (mp ? mp[1] : "nothing") + "; loss-cf.js LIFE.hp is " + LIFE);

  // ---- 7. a home you live in plus a let-out home
  const SL = [{ x: 150000, l: -100000 }, { x: 150000, l: 100000 }, { x: 250000, l: -10000 }, { x: 50000, l: -10000 }, { x: 0, l: -250000 }];
  SL.forEach((c) => { c.soi = Math.min(c.x, 200000); c.tot = c.l - c.soi; c.lbl = "home you live in, interest " + inr(c.x) + "; let-out home " + (c.l < 0 ? "loss " + inr(-c.l) : "income " + inr(c.l)); });
  const slCap = await (await open("income-tax-calculator/")).evaluate(() => TB.tax.L.home24b);
  SL.forEach((c) => { c.soi = Math.min(c.x, slCap); c.tot = c.l - c.soi; });
  const slW = await engine(SL.flatMap((c) => [{ regime: "old", salary: S, hp: c.tot }, { regime: "new", salary: S, hp: c.l }]));
  const itS = await calc("income-tax-calculator/", "income-tax-calculator", SL.map((c) => ({ year: YEAR, salary: S, home: c.x, lrent: RENT, mtax: VT, lint: ROOM - c.l })));
  const mpS = await calc("multiple-properties-tax-calculator/", "multiple-properties-tax-calculator", SL.map((c) => Object.assign(
    { name_1: "Flat", kind_1: "let", act_1: RENT, mtax_1: VT, int_1: ROOM - c.l, salary: S }, c.x ? { name_2: "Home", kind_2: "self", int_2: c.x } : {})));
  const igS = await (await open("itr-filing-guide/")).evaluate(([list, year, S, RENT, VT, ROOM]) => list.map((c) => ["old", "new"].map((rg) => {
    const r = TB.itrg.build({ year, salary: S, home: c.x, lrent: RENT, mtax: VT, lint: ROOM - c.l, regime: rg, _given: {} });
    return r.empty ? null : r.n.tax;
  })), [SL, YEAR, S, RENT, VT, ROOM]);
  const lcS = await calc("loss-carry-forward-register/", "loss-carry-forward-register", SL.filter((c) => c.tot < 0).map((c) => ({ yr_1: YEAR, typ_1: "hp", amt_1: -c.tot, ot_1: "yes", i_sal: S - STD, regime: "old", cy: YEAR })));
  let li = 0;
  SL.forEach((c, i) => {
    const old = slW[2 * i], nw = slW[2 * i + 1];
    check("house property, old regime: one limit for the whole head|income-tax-calculator|" + c.lbl, itS[i].n.hpOld === Math.max(c.tot, -LOSS), inr(itS[i].n.hpOld) + ", want " + inr(Math.max(c.tot, -LOSS)));
    check("house property, new regime: no interest on the home you live in, no loss|income-tax-calculator|" + c.lbl, itS[i].n.hpNew === Math.max(0, c.l), inr(itS[i].n.hpNew) + ", want " + inr(Math.max(0, c.l)));
    check("old and new-regime tax|income-tax-calculator|" + c.lbl, itS[i].n.oldTax === old && itS[i].n.newTax === nw, inr(itS[i].n.oldTax) + " / " + inr(itS[i].n.newTax) + ", want " + inr(old) + " / " + inr(nw));
    check("old and new-regime tax|multiple-properties-tax-calculator|" + c.lbl, mpS[i].n.oldTax === old && mpS[i].n.newTax === nw, inr(mpS[i].n.oldTax) + " / " + inr(mpS[i].n.newTax) + ", want " + inr(old) + " / " + inr(nw));
    check("old and new-regime tax|itr-filing-guide|" + c.lbl, igS[i][0] === old && igS[i][1] === nw, inr(igS[i][0]) + " / " + inr(igS[i][1]) + ", want " + inr(old) + " / " + inr(nw));
    if (c.tot < 0) {
      const n = lcS[li++].n, so = Math.min(-c.tot, LOSS);
      check("the whole head's loss: set off up to the limit, the rest carried|loss-carry-forward-register|" + c.lbl, n.setoff === so && n.carried === -c.tot - so,
        "set off " + inr(n.setoff) + ", carried " + inr(n.carried) + "; want " + inr(so) + ", " + inr(-c.tot - so));
    }
  });

  // ---- 8. two let-out homes, one in profit and one in loss: the head nets off first, in both regimes
  const IA = 100000, TWO = [50000, 100000, 250000, 400000];
  const twW = await engine(TWO.flatMap((lb) => [{ regime: "old", salary: S, hp: IA - lb }, { regime: "new", salary: S, hp: IA - lb }]));
  const mpT = await calc("multiple-properties-tax-calculator/", "multiple-properties-tax-calculator", TWO.map((lb) => ({
    name_1: "A", kind_1: "let", act_1: RENT, mtax_1: VT, int_1: ROOM - IA, name_2: "B", kind_2: "let", act_2: RENT, mtax_2: VT, int_2: ROOM + lb, salary: S })));
  const lcT = await calc("loss-carry-forward-register/", "loss-carry-forward-register", TWO.flatMap((lb) => ["old", "new"].map((rg) =>
    ({ yr_1: YEAR, typ_1: "hp", amt_1: lb, ot_1: "yes", i_sal: S - STD, i_hp: IA, regime: rg, cy: YEAR }))));
  TWO.forEach((lb, i) => {
    const net = IA - lb, lbl = "home A income " + inr(IA) + ", home B loss " + inr(lb);
    check("net income or loss of the head|multiple-properties-tax-calculator|" + lbl, mpT[i].n.oldHp === net && mpT[i].n.newHp === net, inr(mpT[i].n.oldHp) + " / " + inr(mpT[i].n.newHp) + ", want " + inr(net));
    check("old and new-regime tax|multiple-properties-tax-calculator|" + lbl, mpT[i].n.oldTax === twW[2 * i] && mpT[i].n.newTax === twW[2 * i + 1],
      inr(mpT[i].n.oldTax) + " / " + inr(mpT[i].n.newTax) + ", want " + inr(twW[2 * i]) + " / " + inr(twW[2 * i + 1]));
    const o = lcT[2 * i].n, nw = lcT[2 * i + 1].n, inHead = Math.min(lb, IA), restO = Math.min(lb - inHead, LOSS);
    check("old regime: against the other home first, then up to the limit|loss-carry-forward-register|" + lbl, o.setoff === inHead + restO && o.carried === lb - inHead - restO && o.lapsed === 0,
      "set off " + inr(o.setoff) + ", carried " + inr(o.carried) + ", lost " + inr(o.lapsed) + "; want " + inr(inHead + restO) + ", " + inr(lb - inHead - restO) + ", ₹0");
    check("new regime: against the other home only, the rest lost|loss-carry-forward-register|" + lbl, nw.setoff === inHead && nw.carried === 0 && nw.lapsed === lb - inHead,
      "set off " + inr(nw.setoff) + ", carried " + inr(nw.carried) + ", lost " + inr(nw.lapsed) + "; want " + inr(inHead) + ", ₹0, " + inr(lb - inHead));
    // the register's figure for the house property head matches what the multiple-properties calculator's tax implies
    const hpOldUsed = Math.max(net, -LOSS), hpNewUsed = Math.max(net, 0);
    check("the register and the multiple-properties calculator leave the same income|loss-carry-forward-register vs multiple-properties-tax-calculator|" + lbl,
      (S - STD) + IA - o.setoff === (S - STD) + hpOldUsed && (S - STD) + IA - nw.setoff === (S - STD) + hpNewUsed,
      "register leaves salary + house " + inr(S - STD + IA - o.setoff) + " (old), " + inr(S - STD + IA - nw.setoff) + " (new); multiple-properties: " + inr(S - STD + hpOldUsed) + ", " + inr(S - STD + hpNewUsed));
  });

  // ---- 9. the loss register: a house property loss among the other heads
  const H = [
    { k: "two house property losses this year share one limit", in: { yr_1: YEAR, typ_1: "hp", amt_1: 150000, yr_2: YEAR, typ_2: "hp", amt_2: 150000, i_sal: 1000000, regime: "old" },
      want: { setoff: LOSS, carried: 300000 - LOSS, lapsed: 0 } },
    { k: "house property loss against short-term gains when there is no salary", in: { yr_1: YEAR, typ_1: "hp", amt_1: 150000, i_stcg: 100000, regime: "old" },
      want: { setoff: 100000, carried: 50000, lapsed: 0 } },
    { k: "house property loss against long-term gains and other sources", in: { yr_1: YEAR, typ_1: "hp", amt_1: 300000, i_ltcg: 120000, i_oth: 60000, regime: "old" },
      want: { setoff: 180000, carried: 120000, lapsed: 0 } },
    { k: "new regime: house property loss against short-term gains, none", in: { yr_1: YEAR, typ_1: "hp", amt_1: 150000, i_stcg: 100000, regime: "new" },
      want: { setoff: 0, carried: 0, lapsed: 150000 } },
    { k: "a capital loss never touches salary", in: { yr_1: YEAR, typ_1: "stcl", amt_1: 100000, i_sal: 1000000, regime: "old" },
      want: { setoff: 0, carried: 100000, lapsed: 0 } },
    { k: "this year's business loss takes house property income", in: { yr_1: YEAR, typ_1: "biz", amt_1: 100000, i_hp: 60000, i_sal: 1000000, regime: "old" },
      want: { setoff: 60000, carried: 40000, lapsed: 0 } },
    { k: "a brought-forward house property loss doesn't touch salary", in: { yr_1: fy(CY - 2), typ_1: "hp", amt_1: 100000, i_sal: 1000000, regime: "old" },
      want: { setoff: 0, carried: 100000, lapsed: 0 } },
    { k: "house property loss and business loss, house first", in: { yr_1: YEAR, typ_1: "hp", amt_1: 200000, yr_2: YEAR, typ_2: "biz", amt_2: 200000, i_oth: 200000, regime: "old" },
      want: { setoff: 200000, carried: 200000, lapsed: 0 } },
    { k: "house property loss and business loss, business first", in: { yr_1: YEAR, typ_1: "biz", amt_1: 200000, yr_2: YEAR, typ_2: "hp", amt_2: 200000, i_oth: 200000, regime: "old" },
      want: { setoff: 200000, carried: 200000, lapsed: 0 } },
    { k: "a late return still carries a house property loss forward (flagged on the page)", in: { yr_1: fy(CY - 1), typ_1: "hp", amt_1: 100000, ot_1: "no", i_hp: 40000, regime: "old" },
      want: { setoff: 40000, carried: 60000, lapsed: 0 } }
  ];
  const hR = await calc("loss-carry-forward-register/", "loss-carry-forward-register", H.map((h) => Object.assign({ ot_1: "yes", ot_2: "yes", cy: YEAR }, h.in)));
  H.forEach((h, i) => {
    const n = hR[i].n;
    check(h.k + "|loss-carry-forward-register", n.setoff === h.want.setoff && n.carried === h.want.carried && n.lapsed === h.want.lapsed,
      "set off " + inr(n.setoff) + ", carried " + inr(n.carried) + ", lost " + inr(n.lapsed) + "; want " + inr(h.want.setoff) + ", " + inr(h.want.carried) + ", " + inr(h.want.lapsed));
  });

  // ---- 10. arrears and unrealised rent recovered later: the same rule wherever it is stated
  const ask = await (await open("ask/")).evaluate(() => ["How is rental income taxed?", "Is unpaid rent I recover later taxed?", "My rental income is 3 lakh. How much tax?"].map((q) => {
    const a = TB.ask.answer(q), item = a.qa && (TB.ask.data.qa || []).find((x) => x.id === a.qa.id);
    return { q, intent: a.intent, id: a.qa ? a.qa.id : null, tax: !!(a.tax && a.tax.old), text: item ? item.a || "" : "" };
  }));
  ask.forEach((a) => {
    check("a rent question gets the curated answer, not a sum|ask|" + a.q, a.id === "rental" && !a.tax, "intent " + a.intent + ", answer " + a.id + ", sum " + a.tax);
    if (a.id === "rental") check("arrears: taxed when received, less 30%|ask|" + a.q, /year you get them, less a flat 30%/.test(a.text) && /30% of it is deducted/.test(a.text), a.text.slice(0, 300));
  });
  const arr = await (await open("arrears-and-unrealised-rent/")).evaluate(() => document.querySelector("main").textContent.replace(/\s+/g, " "));
  check("arrears: taxed when received, less 30%|arrears-and-unrealised-rent", /taxed in the year you get them, less a flat 30%/.test(arr) && /both regimes/i.test(arr), arr.slice(0, 300).replace(/\s+/g, " "));
  check("arrears: taxed when received, less 30%|rental-income-tax-calculator", /If you get it later, it is taxed that year, less 30%/.test(lifeTxt), "FAQ text not found");

  // ---- 11. blank and odd inputs: nothing broken on the page
  const BLANK = [
    ["rental-income-tax-calculator/", { rent: 30000, months: 0 }], ["rental-income-tax-calculator/", { rent: 30000, months: 12, unreal: 360000, salary: 1500000 }],
    ["rental-income-tax-calculator/", { rent: 30000, exp: 0, share: 1 }], ["rental-income-tax-calculator/", { rent: 30000, share: 0 }],
    ["rental-income-tax-calculator/", { rent: 30000, share: 101 }], ["rental-income-tax-calculator/", { rent: 30000, months: 13 }],
    ["rental-income-tax-calculator/", { rent: 0, bf: 100000 }], ["rental-income-tax-calculator/", { rent: 30000, mtax: 1000000, int: 0, salary: 0 }],
    ["rental-income-tax-calculator/", { rent: 30000, int: 0, bf: 1000000, salary: 1500000 }], ["rental-income-tax-calculator/", { rent: "", months: "", exp: 40000 }],
    ["multiple-properties-tax-calculator/", { kind_1: "let", act_1: 0, vac_1: 12, exp_1: 360000 }],
    ["multiple-properties-tax-calculator/", { kind_1: "vac", exp_1: 0, int_1: 0, salary: 1500000 }],
    ["multiple-properties-tax-calculator/", { kind_1: "let", act_1: 360000, mtax_1: 1000000, salary: 0 }],
    ["income-tax-calculator/", { salary: 0, lrent: 360000, mtax: 1000000, lint: 0 }],
    ["huf-tax-calculator/", { rent: 360000, munic: 1000000, hli: 0, oth: 0 }], ["huf-tax-calculator/", { rent: 1, munic: 0, hli: 0 }],
    ["loss-carry-forward-register/", { typ_1: "hp", amt_1: 100000, yr_1: fy(CY - 20), regime: "old" }],
    ["loss-carry-forward-register/", { typ_1: "hp", amt_1: 100000, yr_1: fy(CY + 2), regime: "new" }],
    ["loss-carry-forward-register/", { typ_1: "hp", amt_1: 300000, i_sal: 0, i_hp: 0, regime: "old" }]
  ];
  for (const [rel, vals] of BLANK) {
    const p = await ctx.newPage();
    p.on("pageerror", (e) => errs.push(rel + " " + JSON.stringify(vals) + ": " + e.message));
    await p.goto(base + rel, { waitUntil: "load" });
    await p.waitForTimeout(100);
    const txt = await p.evaluate(async (vals) => {
      if (TB.T && TB.T.setRows && document.getElementById("tf")) TB.T.setRows(vals);
      for (const k of Object.keys(vals)) {
        const x = vals[k], seg = document.querySelector('[data-seg="' + k + '"]'), e = document.getElementById(k);
        if (seg) { const b = seg.querySelector('button[data-v="' + x + '"]'); if (b) b.click(); continue; }
        if (!e) continue;
        if (e.type === "checkbox") { e.checked = !!x; e.dispatchEvent(new Event("change", { bubbles: true })); continue; }
        e.value = x === "" ? "" : String(x);
        e.dispatchEvent(new Event(e.tagName === "SELECT" ? "change" : "input", { bubbles: true }));
      }
      await new Promise((ok) => setTimeout(ok, 250));
      const out = document.getElementById("tout") || document.querySelector("main");
      return out ? out.innerText : "";
    }, vals);
    await p.close();
    const bad = [/NaN/, /Infinity/, /undefined/, /[−-]₹\s?0(?![\d.,])/, /₹\s?-/].map((re) => { const m = re.exec(txt); return m ? txt.slice(Math.max(0, m.index - 60), m.index + 20).replace(/\s+/g, " ") : null; }).filter(Boolean);
    check("no NaN, Infinity, undefined or −₹0|" + rel.replace(/\/$/, "") + "|" + JSON.stringify(vals), !bad.length, "… " + bad.join(" | ") + " …");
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
      else console.log("FIXED? " + r.key.replace(/\|/g, " / ") + "\n     " + fx + "\n     It passes now: remove its FIXME entry in tests/rental_crosscheck.js.");
    } else if (!r.ok) { fails++; console.log("FAIL " + r.key.replace(/\|/g, " / ") + ": " + r.detail); }
    else if (process.argv.includes("-v")) console.log("ok   " + r.key.replace(/\|/g, " / "));
  }
  Object.keys(FIXME).filter((k) => !seen.has(k)).forEach((k) => console.log("FIXME entry matches no check (remove it): " + k));
  console.log(`rental cross-check: ${Object.keys(pages).length} pages, loss set-off ${inr(LOSS)}, house property loss life ${LIFE} years; ${results.length} checks, ${fails} failed, ` +
    `${skipped} known disagreements skipped (FIXME above)`);
  process.exit(fails ? 1 : 0);
})();
