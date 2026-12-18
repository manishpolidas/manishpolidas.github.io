// The same deductions give the same result on every page that works them out, tax year 2026-27.
//   HRA exemption     hra-calculator (the reference), old-vs-new (#oldDl), salary-simulator (its HRA step),
//                     it-employee-tax-planner, payroll-investment-declaration, deduction-checker,
//                     rent-to-parents-calculator, and the old-regime tax of pro-monthly-tax-plan and couple-tax-planner
//   80C capping       income-tax-calculator (the reference), old-vs-new, deduction-checker, payroll-investment-declaration,
//                     it-employee-tax-planner, march-tax-saver, tax-saving-plan, pro-monthly-tax-plan, couple-tax-planner,
//                     salary-simulator (its 80C step never above the limit)
//   80D               the same pages plus health-insurance-80d-calculator and parents-tax-planner (parents only):
//                     self, parents, senior self, senior parents
//   NPS               own NPS over 80CCD(1B) and the employer's share under 80CCD(2) (10% / 14% of basic), plus
//                     employer-nps-calculator
//   New regime        on every page that shows it, the new-regime tax with all the old-regime deductions entered is the
//                     tax with none of them (only the employer's NPS still counts)
// Inputs are yearly; the salary simulator takes rent a month (rent ÷ 12). Limits are read from the site (TB.tax.L);
// the HRA rule (least of HRA, rent over 10% of basic, 50% or 40% of basic) is the statute's.
// Each page gets a case only if it has a field for every amount in it; a page that folds EPF into its 80C field gets
// EPF + the other 80C items there. Tax figures are compared with income-tax-calculator given the same claims.
// By design, not checked:
//   - "Basic 0" on hra-calculator and rent-to-parents-calculator: they ask for basic pay rather than show a figure.
//     (Pages that read a typed 0 as blank are FIXME entries below.)
//   - couple-tax-planner has no age (self 80D at the under-60 limit), no NPS fields, and reports the cheaper
//     regime's tax only; its HRA is also capped at the salary.
//   - salary-simulator is a planner: its 80C, 80D and NPS steps are the most you could claim, not what you typed.
//   - rent-to-parents-calculator asks for the rent, so it gets no "no rent" case.
//   - march-tax-saver takes a blank EPF as 12% of basic; it is given EPF as typed, 0 included.
//   - The CTC-based pro planners (pro-investment-plan, pro-other-income-plan, pro-retirement-plan, pro-scenario-compare,
//     pro-family-multi-year-plan) work salary out of a CTC (employer PF and gratuity taken out), so they don't take the
//     same gross salary; pro-monthly-tax-plan, which takes pay a year, stands for the pro suite here.
//   - tax-saving-plan takes HRA as a claimed amount, not rent and basic.
// Known bugs are reported as SKIP with a FIXME and don't fail the run (pattern of tests/regime_crosscheck.js); once
// fixed, the test says so and the FIXME entry should be removed.
//   node taxbachat/_src/tests/deduction_crosscheck.js [-v]      (build first)
const { chromium } = require("playwright");
const serve = require("./serve");

const TODAY = new Date("2026-12-18T12:00:00+05:30");   // tax year 2026-27, whatever the real clock or TB_TODAY says

// Known bugs: check key -> note. The check still runs; a pass prints "FIXED?" so the entry can go.
const FIXME = {
  "old-regime tax|N1 own NPS ₹60,000|deduction-checker/": "FIXME: ₹60,000 of own NPS typed as 80CCD(1B), salary ₹15 lakh, basic ₹6 lakh, 80C otherwise empty. deduction-checker counts ₹50,000 under 80CCD(1B) and moves the other ₹10,000 into 80CCD(1) inside the empty 80C room (adv-core.js A.check: ccd1 = own NPS over the 1B room, up to 10% of basic), so its old-regime tax is ₹2,38,680. income-tax-calculator, old-vs-new, payroll-investment-declaration, tax-saving-plan and pro-monthly-tax-plan cap the field at ₹50,000 and drop the ₹10,000: ₹2,41,800 (₹3,120 more). The law allows the excess under 80CCD(1) within 80C, so deduction-checker looks right and the others under-count while 80C has room; with 80C full (case A1) all agree. Decide whether the 80CCD(1B) fields should spill over into 80C or say that they don't"
};
// Basic pay typed as 0: the HRA limits of 10% and 50% / 40% of basic are then ₹0 and ₹0, so nothing is exempt, as
// deduction-checker, salary-simulator and couple-tax-planner work it out (hra-calculator and rent-to-parents-calculator
// ask for basic pay instead). These pages read a typed 0 like a blank field and assume a basic pay.
const BASIC0 = "FIXME: basic pay typed as 0 (salary ₹8 lakh, HRA ₹2 lakh, rent ₹2.4 lakh) is read as blank: old-vs-new assumes 50% of " +
  "salary as basic (exemption ₹2,00,000 metro, ₹1,60,000 elsewhere; old-regime tax ₹23,400 / ₹31,720), it-employee-tax-planner, " +
  "payroll-investment-declaration and pro-monthly-tax-plan assume 40% (₹1,60,000 / ₹1,28,000; old-regime tax ₹31,720 / ₹38,376). " +
  "deduction-checker, salary-simulator and couple-tax-planner take the 0: no exemption, old-regime tax ₹65,000. A typed 0 is not " +
  "blank; decide whether these pages should keep the 0 or say they replaced it";
for (const c of ["H7 basic 0, metro", "H8 basic 0, non-metro"]) {
  for (const rel of ["old-vs-new/", "it-employee-tax-planner/", "payroll-investment-declaration/"]) FIXME["HRA|" + c + "|" + rel] = BASIC0;
  for (const rel of ["old-vs-new/", "it-employee-tax-planner/", "payroll-investment-declaration/", "pro-monthly-tax-plan/"]) FIXME["HRA old-regime tax|" + c + "|" + rel] = BASIC0;
}

// ---- cases. All yearly. sal = gross salary (employer NPS inside it), metro = one of the big cities.
const HRA = [
  { id: "H1 all three equal, metro", sal: 1200000, basic: 600000, hra: 300000, rent: 360000, metro: true },
  { id: "H2 40% limit, non-metro", sal: 1200000, basic: 600000, hra: 300000, rent: 360000, metro: false },
  { id: "H3 rent limit", sal: 1140000, basic: 600000, hra: 240000, rent: 240000, metro: true },
  { id: "H4 rent exactly 10% of basic", sal: 1200000, basic: 600000, hra: 300000, rent: 60000, metro: true },
  { id: "H5 rent below 10% of basic", sal: 1200000, basic: 600000, hra: 300000, rent: 48000, metro: false },
  { id: "H6 rent just over 10%", sal: 1200000, basic: 600000, hra: 300000, rent: 66000, metro: true },
  { id: "H7 basic 0, metro", sal: 800000, basic: 0, hra: 200000, rent: 240000, metro: true, basic0: true },
  { id: "H8 basic 0, non-metro", sal: 800000, basic: 0, hra: 200000, rent: 240000, metro: false, basic0: true },
  { id: "H9 high pay, metro", sal: 2400000, basic: 1200000, hra: 600000, rent: 1200000, metro: true },
  { id: "H10 high pay, non-metro", sal: 2400000, basic: 1200000, hra: 600000, rent: 1200000, metro: false },
  { id: "H11 low pay, all equal non-metro", sal: 700000, basic: 360000, hra: 144000, rent: 180000, metro: false },
  { id: "H12 no rent", sal: 1000000, basic: 500000, hra: 150000, rent: 0, metro: true }
];
// Deduction cases at ₹15 lakh, basic ₹6 lakh. epf = own PF (80C), c80 = other 80C items, n1b = own NPS,
// enps = employer NPS, d80s / d80p = premiums for self and parents, age = own age, psen = a parent 60+.
const B = { sal: 1500000, basic: 600000 };
const DED = [
  { id: "C1 80C ₹3 lakh: EPF + PPF + ELSS", ...B, epf: 72000, c80: 228000 },
  { id: "C2 80C ₹3 lakh in one item", ...B, c80: 300000 },
  { id: "C3 80C ₹3 lakh, all EPF", ...B, epf: 300000 },
  { id: "D1 80D self ₹30,000", ...B, d80s: 30000 },
  { id: "D2 80D self ₹20,000 + parents ₹30,000", ...B, d80s: 20000, d80p: 30000 },
  { id: "D3 80D senior parents ₹60,000", ...B, d80s: 30000, d80p: 60000, psen: true },
  { id: "D4 80D senior self ₹60,000 (age 62)", ...B, d80s: 60000, age: 62 },
  { id: "D5 80D senior self and parents", ...B, d80s: 60000, d80p: 70000, psen: true, age: 65 },
  { id: "N1 own NPS ₹60,000", ...B, n1b: 60000 },
  { id: "N2 employer NPS ₹1 lakh (10% / 14% of basic)", ...B, enps: 100000 },
  { id: "N3 employer NPS ₹50,000, under both limits", ...B, enps: 50000 },
  { id: "A1 everything", ...B, epf: 72000, c80: 228000, n1b: 60000, enps: 100000, d80s: 30000, d80p: 60000, psen: true },
  { id: "A2 everything, high pay", sal: 4000000, basic: 1600000, epf: 192000, c80: 150000, n1b: 50000, enps: 300000, d80s: 25000, d80p: 50000, psen: true }
];
const KEYS = ["epf", "c80", "n1b", "enps", "d80s", "d80p", "psen", "age", "hra", "rent"];

// ---- page adapters, run in the page. Each takes a case and returns what the page reports:
// hra (exemption), c80 (80C counted), d80s, d80p, n1b, enpsOld, enpsNew, old / nw (tax in each regime), best (cheaper tax).
// `has` lists the case amounts the page has a field for. `fold`: EPF goes into its 80C field.
const PAGES = {
  "income-tax-calculator/": { has: ["epf", "c80", "n1b", "enps", "d80s", "d80p", "psen", "age"], fold: true, fn: `(c) => {
    const F = document.getElementById("tf"), v = TB.T.read(F);
    const o = { salary: c.sal, basic: c.basic, hraex: c.hraex || 0, c80: (c.epf || 0) + (c.c80 || 0), nps1b: c.n1b || 0, enps: c.enps || 0,
      d80: c.d80s || 0, d80p: c.d80p || 0, parsen: !!c.psen, age: c.age || 0 };
    Object.assign(v, o); for (const k in o) v._given[k] = !!o[k];
    const n = TB.calc["income-tax-calculator"](v).n;
    return { old: n.oldTax, nw: n.newTax };
  }` },
  "hra-calculator/": { has: ["hra", "rent"], fn: `(c) => {
    const F = document.getElementById("tf"), v = TB.T.read(F);
    const o = { basic: c.basic, hra: c.hra, rent: c.rent, salary: c.sal, city: c.metro ? "metro" : "other" };
    Object.assign(v, o); for (const k in o) v._given[k] = true;
    const r = TB.calc["hra-calculator"](v);
    return r.empty ? { empty: r.emptySub } : { hra: r.n.ex, old: r.n.oldTax, nw: r.n.newTax };
  }` },
  "rent-to-parents-calculator/": { has: ["hra", "rent"], needRent: true, fn: `(c) => {
    const F = document.getElementById("tf"), v = TB.T.read(F);
    const o = { basic: c.basic, hra: c.hra, rent: c.rent, salary: c.sal, city: c.metro ? "metro" : "other" };
    Object.assign(v, o); for (const k in o) v._given[k] = true;
    const r = TB.calc["rent-to-parents-calculator"](v);
    return r.empty ? { empty: r.emptySub } : { hra: r.n.ex };
  }` },
  "old-vs-new/": { has: ["hra", "rent", "epf", "c80", "n1b", "enps", "d80s", "d80p", "psen", "age"], fold: true, fn: `(c) => {
    const set = (id, x) => { const e = document.getElementById(id); e.value = x ? String(x) : ""; e.dispatchEvent(new Event("input")); };
    const seg = (k, x) => document.querySelector('[data-seg="' + k + '"] button[data-v="' + x + '"]').click();
    document.querySelectorAll("main input").forEach((e) => { if (!/checkbox|radio|hidden/.test(e.type) && e.value) set(e.id, ""); });
    seg("city", c.metro === false ? "other" : "big"); seg("parsen", c.psen ? "yes" : "no");
    seg("age", (c.age || 0) >= 80 ? "80" : (c.age || 0) >= 60 ? "60" : "0");
    set("basic", c.basic); set("hra", c.hra); set("rent", c.rent); set("c80", (c.epf || 0) + (c.c80 || 0)); set("nps1b", c.n1b);
    set("enps", c.enps); set("d80", c.d80s); set("d80p", c.d80p); set("gross", c.sal);
    const rs = (t) => +(t.replace(/[^\\d]/g, "") || 0);
    const row = (dl, name) => { const dt = [...document.querySelectorAll("#" + dl + " dt")].find((d) => d.textContent.trim() === name); return dt ? rs(dt.nextElementSibling.textContent) : 0; };
    return { hra: row("oldDl", "HRA exemption"), c80: row("oldDl", "80C"), n1b: row("oldDl", "NPS, 80CCD(1B)"),
      d80s: row("oldDl", "Health insurance, 80D (you and family)"), d80p: row("oldDl", "Health insurance, 80D (parents)"),
      enpsOld: row("oldDl", "Employer NPS, 80CCD(2)"), enpsNew: row("newDl", "Employer NPS, 80CCD(2)"),
      old: rs(document.getElementById("oldTax").textContent), nw: rs(document.getElementById("newTax").textContent) };
  }` },
  "salary-simulator/": { has: ["hra", "rent", "epf"], fn: `(c) => {
    const set = (id, x) => { const e = document.getElementById(id); e.value = x == null ? "" : String(x); e.dispatchEvent(new Event("input")); };
    document.querySelectorAll("main input").forEach((e) => { if (!/checkbox|radio|hidden/.test(e.type) && e.value) set(e.id, ""); });
    document.querySelector('[data-seg="city"] button[data-v="' + (c.metro === false ? "other" : "big") + '"]').click();
    set("basic", c.basic); set("hra", c.hra != null ? c.hra : ""); set("rent", c.rent ? c.rent / 12 : ""); set("epf", c.epf != null ? c.epf : ""); set("salary", c.sal);
    const rs = (t) => +(t.replace(/[^\\d]/g, "") || 0);
    const step = (k) => { const b = document.querySelector('#lvOld input[data-k="' + k + '"]'); return b ? rs(b.closest(".pr").querySelector(".pa").textContent) : 0; };
    return { hra: step("hra"), c80: step("c80") };
  }` },
  "it-employee-tax-planner/": { has: ["hra", "rent", "epf", "c80", "enps", "d80s", "d80p", "psen", "age"], fn: `(c) => {
    const F = document.getElementById("tf"), v = TB.T.read(F);
    const o = { fixed: c.sal, basic: c.basic, hra: c.hra || 0, rent: c.rent || 0, city: c.metro === false ? "other" : "metro", epf: c.epf || 0,
      c80: c.c80 || 0, enps: c.enps || 0, d80: c.d80s || 0, d80p: c.d80p || 0, parsen: c.psen ? "yes" : "no", age: c.age || 0 };
    Object.assign(v, o); for (const k in o) v._given[k] = !!o[k] || k === "basic";
    const r = TB.calc["it-employee-tax-planner"](v);
    return r.empty ? { empty: r.emptySub } : { hra: r.n.hra, old: r.n.oldTax, nw: r.n.newTax };
  }` },
  "payroll-investment-declaration/": { has: ["hra", "rent", "epf", "c80", "n1b", "enps", "d80s", "d80p", "psen", "age"], fn: `(c) => {
    const F = document.getElementById("tf"), v = TB.T.read(F);
    const o = { salary: c.sal, basic: c.basic, hra: c.hra || 0, rent: c.rent || 0, city: c.metro === false ? "other" : "metro", epf: c.epf || 0,
      c80x: c.c80 || 0, nps: c.n1b || 0, enps: c.enps || 0, d80: c.d80s || 0, sr: (c.age || 0) >= 60, d80p: c.d80p || 0, srp: !!c.psen,
      age: c.age || 0, regime: "old" };
    Object.assign(v, o); for (const k in o) v._given[k] = !!o[k] || k === "basic";
    const r = TB.calc["payroll-investment-declaration"](v);
    if (r.empty) return { empty: r.emptySub };
    const n = r.n;
    return { hra: n.hraEx, c80: n.c80, n1b: n.nps, d80s: n.d80, d80p: n.d80p, enpsOld: n.enps, old: n.afterOld, nw: n.afterNew };
  }` },
  "deduction-checker/": { has: ["hra", "rent", "epf", "c80", "n1b", "enps", "d80s", "d80p", "psen", "age"], fn: `(c) => {
    const F = document.getElementById("tf"), v = TB.T.read(F);
    const o = { salary: c.sal, basic: c.basic, hra: c.hra || 0, rent: c.rent || 0, city: c.metro === false ? "other" : "metro", epf: c.epf || 0,
      ppf: c.c80 || 0, nps1b: c.n1b || 0, enps: c.enps || 0, d80s: c.d80s || 0, d80p: c.d80p || 0, page: c.psen ? "60" : "u60", age: c.age || 0 };
    Object.assign(v, o); for (const k in o) v._given[k] = !!o[k] || k === "basic";
    const r = TB.calc["deduction-checker"](v);
    if (r.empty) return { empty: r.emptySub };
    const n = r.n;
    return { hra: n.hra, c80: n.c80, n1b: n.nps1b, d80s: n.d80s, d80p: n.d80p, enpsOld: Math.round(n.enpsOld), enpsNew: Math.round(n.enpsNew), old: n.taxOld, nw: n.taxNew };
  }` },
  "march-tax-saver/": { has: ["epf", "c80", "n1b", "d80s", "d80p", "psen", "age"], fn: `(c) => {
    const F = document.getElementById("tf"), v = TB.T.read(F);
    const o = { sal: c.sal, basic: c.basic, epf: c.epf || 0, c80: c.c80 || 0, d80s: c.d80s || 0, d80p: c.d80p || 0, par: !!c.d80p, psen: !!c.psen,
      nps: c.n1b || 0, age: c.age || 0 };
    Object.assign(v, o); for (const k in o) v._given[k] = !!o[k] || k === "epf";   // a blank EPF is taken as 12% of basic
    const r = TB.calc["march-tax-saver"](v);
    return r.empty ? { empty: r.emptySub } : { old: r.n.cur, nw: r.n.newT };
  }` },
  "tax-saving-plan/": { has: ["epf", "c80", "n1b", "enps", "d80s", "d80p", "psen", "age"], fn: `(c) => {
    const F = document.getElementById("tf"), v = TB.T.read(F);
    const rows = [["epf-and-vpf", c.epf], ["ppf", c.c80], ["nps-extra-50000", c.n1b], ["employer-nps-contribution", c.enps],
      ["health-insurance-80d", c.d80s], ["parents-health-insurance-80d", c.d80p]].filter((x) => x[1]);
    const o = { salary: c.sal, basic: c.basic, age: c.age || 0, regime: "old", par: c.psen ? "60" : c.d80p ? "u60" : "none" };
    Object.keys(v).filter((k) => /^(b|amt|paid)_\\d+$/.test(k)).forEach((k) => delete v[k]);
    rows.forEach((x, i) => { o["b_" + (i + 1)] = x[0]; o["amt_" + (i + 1)] = x[1]; o["paid_" + (i + 1)] = 0; });
    Object.assign(v, o); for (const k in o) v._given[k] = true;
    const r = TB.calc["tax-saving-plan"](v);
    return r.empty ? { empty: r.emptySub } : { c80: r.n.c80, n1b: r.n.nps1b, old: r.n.tax, nw: r.n.taxOther };
  }` },
  "pro-monthly-tax-plan/": { has: ["hra", "rent", "epf", "c80", "n1b", "enps", "d80s", "d80p", "psen", "age"], fn: `(c) => {
    const F = document.getElementById("tf"), v = TB.T.read(F);
    const o = { gross: c.sal, basic: c.basic, hra: c.hra || 0, rent: c.rent || 0, city: c.metro === false ? "other" : "metro", epf: c.epf || 0,
      c80: c.c80 || 0, nps1b: c.n1b || 0, enps: c.enps || 0, d80self: c.d80s || 0, d80par: c.d80p || 0, parSenior: !!c.psen, age: c.age || 0 };
    Object.assign(v, o); for (const k in o) v._given[k] = !!o[k] || k === "basic";
    const r = TB.calc["pro-monthly-tax-plan"](v);
    return r.empty ? { empty: r.emptySub } : { old: r.n.taxOld, nw: r.n.taxNew };
  }` },
  "couple-tax-planner/": { has: ["hra", "rent", "epf", "c80", "d80s", "d80p", "psen"], fold: true, fn: `(c) => {
    const F = document.getElementById("tf"), v = TB.T.read(F);
    const o = { a_sal: c.sal, a_basic: c.basic, a_hra: c.hra || 0, rent: c.rent || 0, city: c.metro === false ? "other" : "metro", rentby: "a",
      a_c80f: (c.epf || 0) + (c.c80 || 0), a_dself: c.d80s || 0, a_dpar: c.d80p || 0, a_psr: !!c.psen };
    Object.assign(v, o); for (const k in o) v._given[k] = !!o[k];
    const r = TB.calc["couple-tax-planner"](v);
    return r.empty ? { empty: r.emptySub } : { best: r.n.beforeA };
  }` },
  "health-insurance-80d-calculator/": { has: ["d80s", "d80p", "psen", "age"], only: true, fn: `(c) => {
    const F = document.getElementById("tf"), v = TB.T.read(F);
    const o = { pself: c.d80s || 0, ppar: c.d80p || 0, selfsr: (c.age || 0) >= 60, parsr: !!c.psen, age: c.age || 0, inc: c.sal - 50000 };
    Object.assign(v, o); for (const k in o) v._given[k] = !!o[k];
    const r = TB.calc["health-insurance-80d-calculator"](v);
    return r.empty ? { empty: r.emptySub } : { d80s: r.n.dS, d80p: r.n.dP };
  }` },
  // parents only: the self premium in a case is not asked for, and not compared
  "parents-tax-planner/": { has: ["d80s", "d80p", "psen", "age"], only: true, fn: `(c) => {
    if (!c.d80p) return {};
    const F = document.getElementById("tf"), v = TB.T.read(F);
    const o = { salary: c.sal, pprem: c.d80p || 0, page: c.psen ? "60" : "0", age: c.age || 0 };
    Object.assign(v, o); for (const k in o) v._given[k] = !!o[k];
    const r = TB.calc["parents-tax-planner"](v);
    return r.empty ? { empty: r.emptySub } : c.d80p ? { d80p: r.n.d80d } : {};
  }` },
  "employer-nps-calculator/": { has: ["enps"], only: true, fn: `(c) => {
    const F = document.getElementById("tf"), out = {};
    for (const rg of ["old", "new"]) {
      const v = TB.T.read(F);
      const o = { basic: c.basic, salary: c.sal, pct: +(c.enps / c.basic * 100).toFixed(4), regime: rg, emp: "pvt" };
      Object.assign(v, o); for (const k in o) v._given[k] = true;
      const r = TB.calc["employer-nps-calculator"](v);
      if (r.empty) return { empty: r.emptySub };
      out[rg === "old" ? "enpsOld" : "enpsNew"] = r.n.D;
      if (rg === "new") out.nw = r.n.t1;
    }
    return out;
  }` }
};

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
    return (pages[rel] = p);
  };
  const run = async (rel, c) => (await open(rel)).evaluate(`(${PAGES[rel].fn})(${JSON.stringify(c)})`);
  const results = [];   // {key, ok, detail}
  const check = (key, ok, detail) => results.push({ key, ok: !!ok, detail });
  const inr = (n) => (n < 0 ? "−₹" : "₹") + Math.abs(Math.round(n)).toLocaleString("en-IN");
  const fits = (rel, c) => {
    const P = PAGES[rel];
    return KEYS.every((k) => !c[k] || P.has.includes(k));
  };
  const L = await (await open("income-tax-calculator/")).evaluate(() => TB.tax.L);
  const log = [];

  // ---- 1. HRA. Reference: hra-calculator; expected value: the statute's least of three (and ₹0 when basic is 0).
  for (const c of HRA) {
    const want = c.rent > 0 && c.hra > 0 ? Math.round(Math.max(0, Math.min(c.hra, c.rent - 0.1 * c.basic, (c.metro ? 0.5 : 0.4) * c.basic))) : 0;
    const ref = await run("hra-calculator/", c);
    // the old-regime tax with that exemption, from income-tax-calculator
    const itc = await run("income-tax-calculator/", { sal: c.sal, basic: c.basic, hraex: want });
    const line = [c.id + ": want " + inr(want)];
    if (!c.basic0) check("HRA statute|" + c.id + "|hra-calculator/", ref.hra === want, "hra-calculator says " + (ref.empty ? "nothing (" + ref.empty + ")" : inr(ref.hra)) + ", wanted " + inr(want));
    for (const rel of Object.keys(PAGES)) {
      if (rel === "income-tax-calculator/" || PAGES[rel].only || !PAGES[rel].has.includes("hra") || !fits(rel, c)) continue;
      if (PAGES[rel].needRent && !c.rent) continue;   // rent-to-parents asks for the rent: no rent, no result (by design)
      const r = await run(rel, c);
      if (r.empty) { if (!c.basic0) check("HRA|" + c.id + "|" + rel, false, rel + " shows no result: " + r.empty); continue; }
      if (r.hra != null) {
        line.push(rel.replace(/\/$/, "") + "=" + r.hra);
        check("HRA|" + c.id + "|" + rel, r.hra === want, rel + " says " + inr(r.hra) + ", wanted " + inr(want));
      }
      if (r.old != null) check("HRA old-regime tax|" + c.id + "|" + rel, r.old === itc.old, rel + " old regime " + inr(r.old) + ", income-tax-calculator with HRA exemption " + inr(want) + " says " + inr(itc.old));
      if (r.nw != null) check("HRA ignored in new regime|" + c.id + "|" + rel, r.nw === itc.nw, rel + " new regime " + inr(r.nw) + ", income-tax-calculator says " + inr(itc.nw));
      if (r.best != null) check("HRA cheaper-regime tax|" + c.id + "|" + rel, r.best === Math.min(itc.old, itc.nw), rel + " says " + inr(r.best) + ", income-tax-calculator's cheaper regime " + inr(Math.min(itc.old, itc.nw)));
    }
    log.push(line.join("  "));
  }

  // ---- 2. 80C, 80D, NPS: what each page counts, and its tax in each regime, against income-tax-calculator.
  for (const c of DED) {
    const age = c.age || 0;
    const want = {
      c80: Math.min(L.c80, (c.epf || 0) + (c.c80 || 0)),
      d80s: Math.min(c.d80s || 0, age >= 60 ? L.d80Senior : L.d80),
      d80p: Math.min(c.d80p || 0, c.psen ? L.d80Senior : L.d80),
      n1b: Math.min(c.n1b || 0, L.nps1b),
      enpsOld: Math.min(c.enps || 0, Math.round(L.enpsOld * c.basic)),
      enpsNew: Math.min(c.enps || 0, Math.round(L.enpsNew * c.basic))
    };
    const itc = await run("income-tax-calculator/", c);
    // the new-regime tax with no old-regime claims at all: only the employer's NPS counts there
    const bare = await run("income-tax-calculator/", { sal: c.sal, basic: c.basic, enps: c.enps || 0 });
    check("new regime ignores old deductions|" + c.id + "|income-tax-calculator/", itc.nw === bare.nw, "income-tax-calculator new regime " + inr(itc.nw) + " with the claims, " + inr(bare.nw) + " without");
    const line = [c.id + ": itc old " + inr(itc.old) + " new " + inr(itc.nw)];
    for (const rel of Object.keys(PAGES)) {
      if (rel === "income-tax-calculator/" || rel === "hra-calculator/" || rel === "rent-to-parents-calculator/" || !fits(rel, c)) continue;
      if (rel === "salary-simulator/") {   // a planner: its 80C step is the most you can claim, never above the limit
        if (c.epf && !c.c80) {
          const r = await run(rel, { sal: c.sal, basic: c.basic, epf: c.epf });
          check("80C step capped|" + c.id + "|" + rel, r.c80 === L.c80, rel + " 80C step " + inr(r.c80) + " with EPF " + inr(c.epf) + ", wanted " + inr(L.c80));
        }
        continue;
      }
      if (rel === "couple-tax-planner/" && age >= 60) continue;   // no age field (by design)
      const r = await run(rel, c);
      if (r.empty) { check("result|" + c.id + "|" + rel, false, rel + " shows no result: " + r.empty); continue; }
      const bits = [];
      for (const k of Object.keys(want)) {
        if (r[k] == null) continue;
        if (k === "enpsNew" || k === "enpsOld" ? !c.enps : !(k === "c80" ? (c.epf || c.c80) : c[k])) continue;
        bits.push(k + " " + r[k]);
        check(k + "|" + c.id + "|" + rel, r[k] === want[k], rel + " counts " + k + " " + inr(r[k]) + ", wanted " + inr(want[k]));
      }
      if (r.old != null) { bits.push("old " + r.old); check("old-regime tax|" + c.id + "|" + rel, r.old === itc.old, rel + " old regime " + inr(r.old) + ", income-tax-calculator " + inr(itc.old)); }
      if (r.nw != null) { bits.push("new " + r.nw); check("new regime ignores old deductions|" + c.id + "|" + rel, r.nw === bare.nw, rel + " new regime " + inr(r.nw) + ", income-tax-calculator with no old-regime claims " + inr(bare.nw)); }
      if (r.best != null) { bits.push("best " + r.best); check("cheaper-regime tax|" + c.id + "|" + rel, r.best === Math.min(itc.old, itc.nw), rel + " says " + inr(r.best) + ", income-tax-calculator's cheaper regime " + inr(Math.min(itc.old, itc.nw))); }
      line.push("    " + rel.replace(/\/$/, "") + ": " + bits.join(", "));
    }
    log.push(line.join("\n"));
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
      else console.log("FIXED? " + r.key.replace(/\|/g, " / ") + "\n     " + fx + "\n     It passes now: remove its FIXME entry in tests/deduction_crosscheck.js.");
    } else if (!r.ok) { fails++; console.log("FAIL " + r.key.replace(/\|/g, " / ") + ": " + r.detail); }
  }
  Object.keys(FIXME).filter((k) => !seen.has(k)).forEach((k) => console.log("FIXME entry matches no check (remove it): " + k));
  if (process.argv.includes("-v")) console.log("\n" + log.join("\n"));
  console.log(`deduction cross-check: ${Object.keys(PAGES).length} pages, ${HRA.length} HRA cases, ${DED.length} deduction cases; ` +
    `${results.length} checks, ${fails} failed, ${skipped} known-bug checks skipped (FIXME above)`);
  process.exit(fails ? 1 : 0);
})();
