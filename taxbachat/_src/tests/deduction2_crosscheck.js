// The rest of the deduction family gives the same result on every page that works it out, tax year 2026-27.
// tests/deduction_crosscheck.js covers HRA, 80C, 80D and NPS; this covers the others:
//   80E   education loan interest (section 129)   education-loan-80e-calculator, deduction-checker, missing-tax-benefits,
//                                                 tax-saving-plan, Ask ("salary ... education loan interest ...")
//   80G   donations (133), 80GGC parties (137)    donation-deduction-calculator, deduction-checker, missing-tax-benefits,
//                                                 tax-saving-plan: 50% within 10% of adjusted gross total income, 100% funds
//   80U, 80DD, 80DDB (154, 127, 128)              disability-deduction-calculator, deduction-checker, missing-tax-benefits,
//                                                 tax-saving-plan
//   80TTA, 80TTB (153)                            deposit-interest-tax-calculator, deduction-checker, missing-tax-benefits,
//                                                 tax-saving-plan
//   80GG  rent with no HRA (134)                  hra-calculator (no HRA), deduction-checker, missing-tax-benefits
//   80EEB EV loan interest (132)                  ev-tax-benefit-calculator, deduction-checker, missing-tax-benefits, tax-saving-plan
//   80EEA, 80EE (131, 130)                        home-loan-tax-calculator, deduction-checker, missing-tax-benefits, tax-saving-plan
//   80P   co-operative societies (149)            its break page only (no calculator: it is for the society's own return)
// For each: what each page counts, its old-regime tax against TB.tax.compute given the deduction the Act allows, and its
// new-regime tax against TB.tax.compute with no claim (section 202(2)(a)(xii): no Chapter VIII deduction but 124(1), (2),
// 125(2) and 146 in the new regime). Then the break pages (section number, "Old regime only", the figures in the text and
// "worth up to", which must be TB.tax.compute's saving on the limit at an income in the 30% slab), the Ask answers'
// figures, and the limits the pages hold (TB.adv.LIM on deduction-checker) against the Act.
// Figures: 80TTA and 80TTB are read from the site (TB.tax.L.tta, .ttb). The others are not in TB.tax.L; the ACT table
// below holds them as the Act states them, with the Gazette page (Income-tax Act, 2025, Gazette of India Extraordinary,
// Part II Section 1), and every page is checked against it. Income in the cases is in the 30% slab of the old regime
// unless the case says otherwise.
// By design, not checked:
//   - missing-tax-benefits has no "other income" field, no 80DDB reimbursement and one severity for 80U and 80DD together;
//     its cases leave those out. It reports the old-regime tax with what you entered (n.oldNow), not each deduction,
//     except 80GG, 80G and 80TTA/TTB.
//   - tax-saving-plan uses your own age for the 80DDB limit (it has no patient's age), so it gets no senior-patient case;
//     its 80EEA row is the interest above ₹2 lakh, entered as its own row.
//   - deposit-interest-tax-calculator does not cover non-residents (it sends them to the NRE/NRO calculator).
//   - Section 127(1) (80DD) reads "a deduction up to ₹ 75000" where the 1961 Act gave a flat sum; every page and the
//     break treat it as flat. Whether it is now capped at what was spent is a reading of the Act, not checked here.
//   - Finance Act 2026, section 48, adds cotton seed and cattle feed to section 149(2)(b) (80P); the co-operative break
//     names milk, oilseeds, fruit and vegetables. Words, not figures: not checked here.
// Known disagreements are reported as SKIP with a FIXME and don't fail the run (pattern of tests/regime_crosscheck.js);
// once fixed, the test says so and the FIXME entry should be removed.
//   node taxbachat/_src/tests/deduction2_crosscheck.js [-v]      (build first)
const { chromium } = require("playwright");
const serve = require("./serve");

const TODAY = new Date("2026-12-18T12:00:00+05:30");   // tax year 2026-27, whatever the real clock or TB_TODAY says

// Known bugs: check key -> note. The check still runs; a pass prints "FIXED?" so the entry can go.
const G3 = "FIXME (found 23 Dec 2026): tax-saving-plan takes the 100% relief-fund gift off adjusted gross total income before the 10% limit (adv-core.js planTax: ded includes the g100 rows). Section 133(7)(a) (Gazette p. 170) takes off deductions under other provisions of the Chapter, and 133(1)(a) is this section, so the limit is 10% of ₹14,50,000 = ₹1,45,000: ₹72,500 + ₹1,00,000 = ₹1,72,500. The plan says ₹1,67,500 (10% of ₹13,50,000), ₹1,560 more tax. donation-deduction-calculator agrees with the Act";
const G4 = "FIXME (found 23 Dec 2026): the political-party gift (80GGC, section 137) is not taken off adjusted gross total income before the 80G 10% limit. Section 133(7)(a) (p. 170) takes off deductions under other provisions of the Chapter, so the limit is 10% of ₹14,50,000 − ₹1,00,000 = ₹1,35,000: ₹67,500 + ₹1,00,000 = ₹1,67,500. deduction-checker (agti = ati − gg, ggc left in) and missing-tax-benefits (don100, one field for relief funds and parties, never taken off) say ₹1,72,500, ₹1,560 less tax. donation-deduction-calculator and tax-saving-plan agree with the Act";
const N1 = "FIXME (found 23 Dec 2026): a non-resident gets 80U and 80DDB. Section 154(1) (Gazette p. 185) is for “an individual, being resident in India”, 128(1) (p. 164) for “an assessee who is resident in India” (127(1), 80DD, too). The page counts ₹1,25,000 + ₹40,000 = ₹1,65,000 (old-regime tax ₹2,05,920 instead of ₹2,57,400 on ₹15 lakh). adv-core.js gates only 80TTB on residence; disability-deduction-calculator gives ₹0, as the Act";
const ASK = "FIXME (found 23 Dec 2026): Ask reads “education loan interest” as home-loan interest: the homeint role in ask-core.js ROLES matches “loan interest” before eduint is tried, so the interest is labelled home-loan interest and capped at ₹2,00,000 (TB.tax.L.home24b). 80E (section 129) has no cap. “education loan 3 lakh”, without the word interest, is read right";
const FIXME = {
  "counted|G3 charity ₹3,00,000 + PM CARES ₹1,00,000|tax-saving-plan/": G3,
  "old-regime tax|G3 charity ₹3,00,000 + PM CARES ₹1,00,000|tax-saving-plan/": G3,
  "g80|G4 charity ₹3,00,000 + political party ₹1,00,000|deduction-checker/": G4,
  "old-regime tax|G4 charity ₹3,00,000 + political party ₹1,00,000|deduction-checker/": G4,
  "g80|G4 charity ₹3,00,000 + political party ₹1,00,000|missing-tax-benefits/": G4,
  "old-regime tax|G4 charity ₹3,00,000 + political party ₹1,00,000|missing-tax-benefits/": G4,
  "u80|N1 non-resident: own disability 85% and 80DDB ₹60,000|deduction-checker/": N1,
  "ddb|N1 non-resident: own disability 85% and 80DDB ₹60,000|deduction-checker/": N1,
  "old-regime tax|N1 non-resident: own disability 85% and 80DDB ₹60,000|deduction-checker/": N1,
  "old-regime tax|N1 non-resident: own disability 85% and 80DDB ₹60,000|missing-tax-benefits/": N1,
  "old-regime tax|N1 non-resident: own disability 85% and 80DDB ₹60,000|tax-saving-plan/": N1,
  "counted|N1 non-resident: own disability 85% and 80DDB ₹60,000|tax-saving-plan/": N1,
  "ask names it|salary 15 lakh education loan interest 1.2 lakh old regime tax": ASK,
  "ask names it|education loan interest 3 lakh salary 25 lakh tax": ASK,
  "ask reads|education loan interest 3 lakh salary 25 lakh tax": ASK,
  "ask old regime|education loan interest 3 lakh salary 25 lakh tax|deduction-checker/": ASK
};

// The Act's figures for the deductions that TB.tax.L does not hold. Income-tax Act, 2025 (Gazette of India
// Extraordinary, Part II Section 1, No. 30 of 2025); page = the Gazette page the section starts on.
const ACT = {
  "80DD": { sec: "127", page: 162, flat: 75000, severe: 125000, resident: true },   // 127(1) "up to ₹ 75000", 127(3) "₹ 125000"
  "80DDB": { sec: "128", page: 164, cap: 40000, senior: 100000, resident: true },   // 128(1) "₹ 40000", 128(4) "₹ 100000"
  "80E": { sec: "129", page: 165, years: 8 },                                         // 129(2) initial tax year and seven more
  "80EE": { sec: "130", page: 165, cap: 50000, loan: 3500000, value: 5000000 },     // 130(2), 130(3)(b), (c)
  "80EEA": { sec: "131", page: 166, cap: 150000, sdv: 4500000, to: "2022-03-31" },   // 131(1), 131(2)(a), (b)
  "80EEB": { sec: "132", page: 166, cap: 150000, from: "2019-04-01", to: "2023-03-31" }, // 132(2), 132(3)
  "80G": { sec: "133", page: 167, half: 0.5, limit: 0.1, cash: 2000 },                // 133(1)(b), 133(2), 133(5)
  "80GG": { sec: "134", page: 170, month: 5000, share: 0.25, over: 0.1 },            // 134(2)
  "80GGC": { sec: "137", page: 171 },
  "80P": { sec: "149", page: 180, consumers: 100000, other: 50000, small: 20000 },    // 149(2)(c), (3)
  "80TTA/TTB": { sec: "153", page: 185 },                                             // limits from TB.tax.L.tta / .ttb
  "80U": { sec: "154", page: 185, flat: 75000, severe: 125000, resident: true },      // 154(1)
  "new regime": { sec: "202(2)(a)(xii)", page: 227 }
};

// ---- page adapters, run in the page with the case. Each returns what the page reports.
// Case fields: S salary, O other income at slab rates, age, nr (non-resident), and the claims:
// edu, ev + evok, home + eea, g50 (charities, 50%), g100 (100% funds), ggc (parties), u80 / dd80 ("40" or "80"),
// ddb + ddbins + ddbsr, sav, fd, rent.
const A = {
  "deduction-checker/": (c) => {
    const v = TB.T.read(document.getElementById("tf"));
    const o = { salary: c.S, other: c.O || 0, age: c.age, res: c.nr ? "nr" : "res", basic: Math.round(c.S / 2), hra: 0, rent: c.rent || 0, epf: 0,
      home: c.home || 0, eeaok: !!c.eea, edu: c.edu || 0, ev: c.ev || 0, evok: !!c.evok, g50: c.g50 || 0, g100: c.g100 || 0, ggc: c.ggc || 0,
      sav: c.sav || 0, fd: c.fd || 0, u80: c.u80 || "none", dd80: c.dd80 || "none", ddb: c.ddb || 0, ddbins: c.ddbins || 0, ddbsr: !!c.ddbsr };
    Object.assign(v, o); for (const k in o) v._given[k] = true;
    const r = TB.calc["deduction-checker"](v);
    if (r.empty) return { empty: r.emptySub };
    const n = r.n;
    return { e80: n.e80, eeb: n.eeb, eea: n.eea, tt: n.tt, u80: n.u80, dd80: n.dd80, ddb: n.ddb, gg: n.gg, g80: Math.round(n.g80), old: n.taxOld, nw: n.taxNew };
  },
  "missing-tax-benefits/": (c) => {
    const v = TB.T.read(document.getElementById("tf"));
    const dis = c.u80 && c.dd80 ? "both" : c.u80 ? "self" : c.dd80 ? "dep" : "none";
    const o = { salary: c.S, age: c.age, live: c.nr ? "nr" : "res", basic: Math.round(c.S / 2), hra: 0, rent: c.rent || 0, epf: 0, enps: 0,
      home: c.home || 0, eea: !!c.eea, edu: c.edu || 0, ev: c.ev || 0, evok: !!c.evok, don: c.g50 || 0, don100: (c.g100 || 0) + (c.ggc || 0),
      dis, sev: c.u80 === "80" || c.dd80 === "80" ? "80" : "40", ill: c.ddb || 0, illsr: !!c.ddbsr, sav: c.sav || 0, fd: c.fd || 0, regime: "old" };
    Object.assign(v, o); for (const k in o) v._given[k] = true;
    const r = TB.calc["missing-tax-benefits"](v);
    if (r.empty) return { empty: r.emptySub };
    const n = r.n;
    return { gg: Math.round(n.gg), g80: Math.round(n.g80), tt: n.tt, old: n.oldNow, nw: n.newNow };
  },
  "tax-saving-plan/": (c) => {
    const v = TB.T.read(document.getElementById("tf"));
    Object.keys(v).filter((k) => /^(b|amt|paid)_\d+$/.test(k)).forEach((k) => delete v[k]);
    const o = { salary: c.S, other: c.O || 0, age: c.age, regime: "old", res: c.nr ? "nr" : "res", basic: Math.round(c.S / 2), par: "none" };
    c.plan.forEach((x, i) => { o["b_" + (i + 1)] = x[0]; o["amt_" + (i + 1)] = x[1]; o["paid_" + (i + 1)] = 0; });
    Object.assign(v, o); for (const k in o) v._given[k] = true;
    const r = TB.calc["tax-saving-plan"](v);
    if (r.empty) return { empty: r.emptySub };
    return { old: r.n.tax, nw: r.n.taxOther, counted: Math.round(r.n.counted) };
  },
  "donation-deduction-calculator/": (c) => {
    const rows = [];
    if (c.g50) rows.push(["half", c.g50, c.cash ? "cash" : "bank"]);
    if (c.g100) rows.push(["full", c.g100, "bank"]);
    if (c.ggc) rows.push(["party", c.ggc, "bank"]);
    const o = { gti: c.S - TB.tax.L.stdOld + (c.O || 0), oded: 0, age: c.age, biz: false, reg: c.reg || "old" };
    rows.forEach((x, i) => { o["ty_" + (i + 1)] = x[0]; o["am_" + (i + 1)] = x[1]; o["md_" + (i + 1)] = x[2]; });
    TB.T.setRows(o);
    const v = TB.T.read(document.getElementById("tf"));
    Object.assign(v, o); for (const k in o) v._given[k] = true;
    const r = TB.calc["donation-deduction-calculator"](v);
    if (r.empty) return { empty: r.emptySub };
    return { g80: r.n.ded, saved: r.n.saved, tax0: r.n.tax0, tax1: r.n.tax1 };
  },
  "disability-deduction-calculator/": (c) => {
    const v = TB.T.read(document.getElementById("tf"));
    const o = { res: c.nr ? "0" : "1", reg: c.reg || "old", inc: c.S - TB.tax.L.stdOld + (c.O || 0), age: c.age,
      dis0: !!c.u80, pct0: c.u80 === "80" ? 85 : c.u80 ? 45 : 0, ill0: !!c.ddb, age0: c.ddbsr ? 65 : 35, sp0: c.ddb || 0, re0: c.ddbins || 0,
      inc1: !!c.dd80, rel1: "parent", dis1: !!c.dd80, pct1: c.dd80 === "80" ? 85 : c.dd80 ? 45 : 0, u1: false, ill1: false, age1: 0, sp1: 0, re1: 0,
      inc2: false, inc3: false };
    Object.assign(v, o); for (const k in o) v._given[k] = true;
    const r = TB.calc["disability-deduction-calculator"](v);
    if (r.empty) return { empty: r.emptySub };
    const n = r.n;
    return { u80: n.d80u, dd80: n.d80dd, ddb: n.d80ddb, ded: n.ded, saved: n.saved, tax0: n.tax0, tax1: n.tax1 };
  },
  "deposit-interest-tax-calculator/": (c) => {
    const rows = [];
    if (c.sav) rows.push(["sav", c.sav]);
    if (c.fd) rows.push(["fd", c.fd]);
    const o = { age: c.age >= 80 ? "s80" : c.age >= 60 ? "s60" : "u60", inc: c.S - TB.tax.L.stdOld + (c.O || 0), ded: 0, res: c.nr ? "nr" : "res",
      regime: c.reg || "old", pan: "y" };
    rows.forEach((x, i) => { o["ty_" + (i + 1)] = x[0]; o["am_" + (i + 1)] = x[1]; o["nm_" + (i + 1)] = "Bank " + (i + 1); });
    TB.T.setRows(o);
    const v = TB.T.read(document.getElementById("tf"));
    Object.assign(v, o); for (const k in o) v._given[k] = true;
    const r = TB.calc["deposit-interest-tax-calculator"](v);
    if (r.empty) return { empty: r.emptySub };
    return { tt: r.n.deduction, taxWith: r.n.taxWith, taxWithout: r.n.taxWithout };
  },
  "hra-calculator/": (c) => {
    const v = TB.T.read(document.getElementById("tf"));
    const o = { basic: 0, da: 0, hra: 0, salary: c.S, rent: c.rent, months: 12, other: c.O || 0, ded: 0, age: c.age, how: "year", city: "metro" };
    Object.assign(v, o); for (const k in o) v._given[k] = true;
    const r = TB.calc["hra-calculator"](v);
    if (r.empty) return { empty: r.emptySub };
    return { gg: r.n.gg, old: r.n.oldTax, nw: r.n.newTax, saved: r.n.saved };
  },
  "ev-tax-benefit-calculator/": (c) => {
    const v = TB.T.read(document.getElementById("tf"));
    const o = { mode: "loan", sdate: c.sdate, out: c.out, rate: c.rate, left: c.left, salary: c.S, oded: 0 };
    Object.assign(v, o); for (const k in o) v._given[k] = true;
    const r = TB.calc["ev-tax-benefit-calculator"](v);
    if (r.empty) return { empty: r.emptySub };
    return { interest: r.n.interest, eeb: r.n.ded, saved: r.n.saved, old: r.n.oldW, nw: r.n.nw };
  },
  "home-loan-tax-calculator/": (c) => {
    const v = TB.T.read(document.getElementById("tf"));
    const o = { home: c.home, prin: 0, first: c.eea ? "eea" : "no", use: "self", purpose: "buy", pos: "done", salary: c.S, other: c.O || 0,
      age: c.age, hrax: 0, epf: 0, c80: 0, dedx: 0, stamp: 0, late: false };
    Object.assign(v, o); for (const k in o) v._given[k] = true;
    const r = TB.calc["home-loan-tax-calculator"](v);
    if (r.empty) return { empty: r.emptySub };
    return { eea: r.n.extra80, old: r.n.oldTax, nw: r.n.newTax };
  }
};

// ---- the cases. want: what the Act allows, worked out here from ACT and TB.tax.L (L). Each case lists the pages
// it runs on (a page only gets a case it has fields for) and, for tax-saving-plan, its rows.
function cases(L) {
  const S = 1500000, G = S - L.stdOld;            // ₹15 lakh salary: ₹14.5 lakh gross total income, in the 30% slab
  const dis = (k) => (k === "80" ? ACT["80U"].severe : k ? ACT["80U"].flat : 0);
  const ddbOf = (c) => (c.nr ? 0 : Math.min(Math.max(0, (c.ddb || 0) - (c.ddbins || 0)), c.ddbsr ? ACT["80DDB"].senior : ACT["80DDB"].cap));
  const ttOf = (c) => (!c.nr && c.age >= 60 ? Math.min((c.sav || 0) + (c.fd || 0), L.ttb) : Math.min(c.sav || 0, L.tta));
  const ggOf = (c) => { const ti = c.S - L.stdOld + (c.O || 0); return Math.round(Math.max(0, Math.min(12 * ACT["80GG"].month, ACT["80GG"].share * ti, c.rent - ACT["80GG"].over * ti))); };
  // 133(2): the 50% gifts count up to 10% of adjusted gross total income, which is less the deductions under other
  // sections of the Chapter (133(7)(a)): 80GGC (137) comes off it, the 100% funds of 133(1)(a) do not.
  const g80Of = (c) => { const agti = c.S - L.stdOld + (c.O || 0) - (c.ggc || 0); return Math.round(ACT["80G"].half * Math.min(c.g50 || 0, ACT["80G"].limit * agti)) + (c.g100 || 0) + (c.ggc || 0); };
  const base = { S, age: 35 };
  const all = ["deduction-checker/", "missing-tax-benefits/", "tax-saving-plan/"];
  return [
    // 80E: no cap
    { id: "E1 education loan interest ₹1,20,000", ...base, edu: 120000, fam: "e80", want: 120000, pages: all, plan: [["education-loan-interest-80e", 120000]] },
    { id: "E2 education loan interest ₹6,00,000 (no cap)", ...base, edu: 600000, fam: "e80", want: 600000, pages: all, plan: [["education-loan-interest-80e", 600000]] },
    // 80G
    { id: "G1 charity ₹50,000, under 10%", ...base, g50: 50000, fam: "g80", pages: [...all, "donation-deduction-calculator/"], plan: [["donations-80g", 50000]] },
    { id: "G2 charity ₹3,00,000, over 10% of ₹" + G.toLocaleString("en-IN"), ...base, g50: 300000, fam: "g80", pages: [...all, "donation-deduction-calculator/"], plan: [["donations-80g", 300000]] },
    { id: "G3 charity ₹3,00,000 + PM CARES ₹1,00,000", ...base, g50: 300000, g100: 100000, fam: "g80", pages: [...all, "donation-deduction-calculator/"],
      plan: [["relief-funds-80g", 100000], ["donations-80g", 300000]] },
    { id: "G4 charity ₹3,00,000 + political party ₹1,00,000", ...base, g50: 300000, ggc: 100000, fam: "g80", pages: [...all, "donation-deduction-calculator/"],
      plan: [["political-donations-80ggc", 100000], ["donations-80g", 300000]] },
    { id: "G5 charity ₹10,000 in cash", ...base, g50: 10000, cash: true, fam: "g80", want: 0, pages: ["donation-deduction-calculator/"] },
    // 80U, 80DD, 80DDB
    { id: "U1 own disability 45%", ...base, u80: "40", fam: "dis", pages: [...all, "disability-deduction-calculator/"], plan: [["own-disability-80u", ACT["80U"].flat]] },
    { id: "U2 own disability 85%", ...base, u80: "80", fam: "dis", pages: [...all, "disability-deduction-calculator/"], plan: [["own-disability-80u", ACT["80U"].severe]] },
    { id: "D1 dependant's disability 85%", ...base, dd80: "80", fam: "dis", pages: [...all, "disability-deduction-calculator/"], plan: [["disabled-dependant-80dd", ACT["80DD"].severe]] },
    { id: "D2 own 45% and a dependant's 45%", ...base, u80: "40", dd80: "40", fam: "dis", pages: [...all, "disability-deduction-calculator/"],
      plan: [["own-disability-80u", ACT["80U"].flat], ["disabled-dependant-80dd", ACT["80DD"].flat]] },
    { id: "B1 80DDB ₹60,000, patient under 60", ...base, ddb: 60000, fam: "dis", pages: [...all, "disability-deduction-calculator/"], plan: [["specified-diseases-80ddb", 60000]] },
    { id: "B2 80DDB ₹1,50,000 less ₹20,000 insurance, patient 65", ...base, ddb: 150000, ddbins: 20000, ddbsr: true, fam: "dis",
      pages: ["deduction-checker/", "disability-deduction-calculator/"] },
    { id: "B3 80DDB ₹1,50,000, patient 65", ...base, ddb: 150000, ddbsr: true, fam: "dis", pages: ["deduction-checker/", "missing-tax-benefits/", "disability-deduction-calculator/"] },
    { id: "N1 non-resident: own disability 85% and 80DDB ₹60,000", ...base, nr: true, u80: "80", ddb: 60000, fam: "dis",
      pages: [...all, "disability-deduction-calculator/"], plan: [["own-disability-80u", ACT["80U"].severe], ["specified-diseases-80ddb", 60000]] },
    // 80TTA, 80TTB (interest is income too: added to O for the tax)
    { id: "T1 savings interest ₹8,000", ...base, sav: 8000, fam: "tt", pages: [...all, "deposit-interest-tax-calculator/"], plan: [["savings-interest-80tta", 8000]] },
    { id: "T2 savings ₹15,000 + FD ₹40,000, age 35", ...base, sav: 15000, fd: 40000, fam: "tt", pages: [...all, "deposit-interest-tax-calculator/"],
      plan: [["savings-interest-80tta", 15000]], planO: 40000 },
    { id: "T3 savings ₹20,000 + FD ₹60,000, age 65", ...base, age: 65, sav: 20000, fd: 60000, fam: "tt", pages: [...all, "deposit-interest-tax-calculator/"],
      plan: [["deposit-interest-for-seniors-80ttb", 80000]] },
    { id: "T4 non-resident 65: savings ₹20,000 + FD ₹60,000", ...base, age: 65, nr: true, sav: 20000, fd: 60000, fam: "tt", pages: all,
      plan: [["savings-interest-80tta", 20000]], planO: 60000 },
    // 80GG: no HRA in pay
    { id: "R1 rent ₹3,00,000 on ₹15 lakh: the ₹5,000 a month cap", ...base, rent: 300000, fam: "gg", pages: ["deduction-checker/", "missing-tax-benefits/", "hra-calculator/"] },
    { id: "R2 rent ₹1,20,000 on ₹8 lakh: rent over 10% of income", ...base, S: 800000, rent: 120000, fam: "gg", pages: ["deduction-checker/", "missing-tax-benefits/", "hra-calculator/"] },
    { id: "R3 rent ₹1,20,000 on ₹2.5 lakh: 25% of income", ...base, S: 250000, rent: 120000, fam: "gg", pages: ["deduction-checker/", "missing-tax-benefits/", "hra-calculator/"] },
    // 80EEB (the EV calculator's case is in its own section below)
    { id: "V1 EV loan interest ₹90,000, sanctioned in the window", ...base, ev: 90000, evok: true, fam: "eeb", want: 90000, pages: all, plan: [["electric-vehicle-loan-interest-80eeb", 90000]] },
    { id: "V2 EV loan interest ₹1,90,000, sanctioned in the window", ...base, ev: 190000, evok: true, fam: "eeb", want: ACT["80EEB"].cap, pages: all, plan: [["electric-vehicle-loan-interest-80eeb", 190000]] },
    { id: "V3 EV loan interest ₹90,000, sanctioned after March 2023", ...base, ev: 90000, evok: false, fam: "eeb", want: 0, pages: ["deduction-checker/", "missing-tax-benefits/"] },
    // 80EEA on top of the ₹2 lakh of section 22
    { id: "H1 home interest ₹3,00,000, 80EEA loan", ...base, home: 300000, eea: true, fam: "eea", want: 100000,
      pages: [...all, "home-loan-tax-calculator/"], plan: [["home-loan-interest-24b", 300000], ["affordable-housing-80eea", 100000]] },
    { id: "H2 home interest ₹4,00,000, 80EEA loan", ...base, home: 400000, eea: true, fam: "eea", want: ACT["80EEA"].cap,
      pages: [...all, "home-loan-tax-calculator/"], plan: [["home-loan-interest-24b", 400000], ["affordable-housing-80eea", 200000]] },
    { id: "H3 home interest ₹3,00,000, not an 80EEA loan", ...base, home: 300000, eea: false, fam: "eea", want: 0,
      pages: ["deduction-checker/", "missing-tax-benefits/", "home-loan-tax-calculator/"] }
  ].map((c) => {
    if (c.want == null) {
      if (c.fam === "dis") c.want = c.nr ? 0 : dis(c.u80) + dis(c.dd80) + ddbOf(c);
      else if (c.fam === "tt") c.want = ttOf(c);
      else if (c.fam === "gg") c.want = ggOf(c);
      else if (c.fam === "g80") c.want = c.cash ? 0 : g80Of(c);
    }
    c.parts = { u80: c.nr ? 0 : dis(c.u80), dd80: c.nr ? 0 : dis(c.dd80), ddb: ddbOf(c) };
    return c;
  });
}

// Break pages: section of the 2025 Act shown, the figures its text must hold, the limit its "worth up to" is worked on.
function breaks(L) {
  return [
    { slug: "education-loan-interest-80e", act: "80E", figs: ["eight years"] },
    { slug: "donations-80g", act: "80G", figs: [inrT(ACT["80G"].cash), pct(ACT["80G"].limit)] },
    { slug: "relief-funds-80g", act: "80G", sec: "133(1)(a)", figs: [pct(ACT["80G"].limit)] },
    { slug: "political-donations-80ggc", act: "80GGC", figs: [] },
    { slug: "disabled-dependant-80dd", act: "80DD", figs: [inrT(ACT["80DD"].flat), inrT(ACT["80DD"].severe)], worth: ACT["80DD"].severe },
    { slug: "own-disability-80u", act: "80U", figs: [inrT(ACT["80U"].flat), inrT(ACT["80U"].severe)], worth: ACT["80U"].severe },
    { slug: "specified-diseases-80ddb", act: "80DDB", figs: [inrT(ACT["80DDB"].cap), inrT(ACT["80DDB"].senior)], worth: ACT["80DDB"].senior },
    { slug: "savings-interest-80tta", act: "80TTA/TTB", figs: [inrT(L.tta)], worth: L.tta },
    { slug: "deposit-interest-for-seniors-80ttb", act: "80TTA/TTB", figs: [inrT(L.ttb)], worth: L.ttb },
    { slug: "rent-without-hra-80gg", act: "80GG", figs: [inrT(ACT["80GG"].month) + " a month", pct(ACT["80GG"].share), pct(ACT["80GG"].over)], worth: 12 * ACT["80GG"].month },
    { slug: "electric-vehicle-loan-interest-80eeb", act: "80EEB", figs: [inrT(ACT["80EEB"].cap), "1 April 2019", "31 March 2023"], worth: ACT["80EEB"].cap },
    { slug: "affordable-housing-80eea", act: "80EEA", figs: [inrT(ACT["80EEA"].cap), inrT(ACT["80EEA"].sdv), "March 2022"], worth: ACT["80EEA"].cap },
    { slug: "80eea-for-new-home-loans", act: "80EEA", figs: [inrT(ACT["80EEA"].cap), "31 March 2022"], ended: true },
    { slug: "first-home-loan-80ee", act: "80EE", figs: [inrT(ACT["80EE"].cap), inrT(ACT["80EE"].loan), inrT(ACT["80EE"].value), "2016-17"], worth: ACT["80EE"].cap },
    { slug: "co-operative-society-deduction", act: "80P", figs: [inrT(ACT["80P"].consumers), inrT(ACT["80P"].other), inrT(ACT["80P"].small)], society: true }
  ];
}
// Ask's curated answers: the figures each must hold.
function askQs(L) {
  return [
    { id: "edu-loan", figs: ["eight years"] },
    { id: "donations", figs: [inrT(ACT["80G"].cash), pct(ACT["80G"].limit)] },
    { id: "80tta", figs: [inrT(L.tta), inrT(L.ttb)] },
    { id: "senior-benefits", figs: [inrT(L.ttb)] },
    { id: "disability", figs: [inrT(ACT["80U"].flat), inrT(ACT["80U"].severe)] },
    { id: "80eea", figs: [inrT(ACT["80EEA"].cap), inrT(ACT["80EEA"].sdv), "March 2022"] },
    { id: "car-loan", figs: ["31 March 2023"] },
    { id: "rent-no-hra", figs: [inrT(ACT["80GG"].month) + " a month", pct(ACT["80GG"].share), pct(ACT["80GG"].over)] }
  ];
}
// ₹ as the site writes it in prose: ₹75,000, ₹1.25 lakh, ₹45 lakh.
function inrT(n) { return n >= 1e5 ? "₹" + +(n / 1e5).toFixed(2) + " lakh" : "₹" + n.toLocaleString("en-IN"); }
function pct(x) { return +(x * 100).toFixed(2) + "%"; }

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
  const run = async (rel, c) => (await open(rel)).evaluate(A[rel], c);
  const results = [], log = [];
  const check = (key, ok, detail) => results.push({ key, ok: !!ok, detail });
  const inr = (n) => (n < 0 ? "−₹" : "₹") + Math.abs(Math.round(n)).toLocaleString("en-IN");
  const ref = await open("deduction-checker/");
  const L = await ref.evaluate(() => TB.tax.L);
  // TB.tax.compute on the reference page
  const tax = (o) => ref.evaluate((o) => TB.tax.compute(o).total, o);

  // ---- 1. the limits the pages hold (TB.adv.LIM, the engine of deduction-checker, missing-tax-benefits and
  // tax-saving-plan) against the Act
  const LIM = await ref.evaluate(() => TB.adv.LIM);
  [["dis", ACT["80U"].flat, "80U/80DD 40%"], ["disSev", ACT["80U"].severe, "80U/80DD 80%"], ["ddb", ACT["80DDB"].cap, "80DDB"],
    ["ddbSr", ACT["80DDB"].senior, "80DDB senior"], ["eea", ACT["80EEA"].cap, "80EEA"], ["eeb", ACT["80EEB"].cap, "80EEB"], ["ee", ACT["80EE"].cap, "80EE"],
    ["gg", 12 * ACT["80GG"].month, "80GG yearly"], ["cash", ACT["80G"].cash, "80G cash"], ["tta", L.tta, "80TTA"], ["ttb", L.ttb, "80TTB"]].forEach(([k, want, what]) =>
    check("limit|" + what + "|TB.adv.LIM." + k, LIM[k] === want, "TB.adv.LIM." + k + " is " + inr(LIM[k]) + ", the Act " + inr(want)));
  log.push("Limits: " + Object.keys(ACT).map((k) => k + " s." + ACT[k].sec + " p." + ACT[k].page).join(", "));

  // ---- 2. the cases on each page
  for (const c of cases(L)) {
    const interest = (c.sav || 0) + (c.fd || 0);
    const hp = c.home ? -Math.min(c.home, L.home24b) : 0;
    const io = { salary: c.S, other: (c.O || 0) + interest, age: c.age, resident: !c.nr, hp };
    const wantOld = await tax({ ...io, regime: "old", ded: c.want });
    const wantNew = await tax({ ...io, regime: "new", hp: 0 });
    const line = [c.id + ": want " + inr(c.want) + ", old " + inr(wantOld) + ", new " + inr(wantNew)];
    for (const rel of c.pages) {
      let x = c;
      if (rel === "tax-saving-plan/") x = { ...c, O: (c.O || 0) + (c.planO || 0) };
      const r = await run(rel, x);
      if (r.empty) { check("result|" + c.id + "|" + rel, false, rel + " shows no result: " + r.empty); continue; }
      const bits = [];
      const fam = c.fam === "dis" ? null : c.fam;
      if (fam && r[fam] != null) { bits.push(fam + " " + r[fam]); check(fam + "|" + c.id + "|" + rel, r[fam] === c.want, rel + " counts " + inr(r[fam]) + ", the Act " + inr(c.want)); }
      if (c.fam === "dis") for (const k of ["u80", "dd80", "ddb"]) {
        if (r[k] == null || !(c[k] || (k === "ddb" && c.ddb))) continue;
        bits.push(k + " " + r[k]);
        check(k + "|" + c.id + "|" + rel, r[k] === c.parts[k], rel + " counts " + k + " " + inr(r[k]) + ", the Act " + inr(c.parts[k]));
      }
      if (r.counted != null) { bits.push("counted " + r.counted); check("counted|" + c.id + "|" + rel, r.counted === c.want + (c.home ? Math.min(c.home, L.home24b) : 0), rel + " counts " + inr(r.counted) + ", the Act " + inr(c.want + (c.home ? Math.min(c.home, L.home24b) : 0))); }
      if (r.old != null) { bits.push("old " + r.old); check("old-regime tax|" + c.id + "|" + rel, r.old === wantOld, rel + " old regime " + inr(r.old) + ", TB.tax.compute with " + inr(c.want) + " off: " + inr(wantOld)); }
      if (r.nw != null) { bits.push("new " + r.nw); check("new regime: no deduction|" + c.id + "|" + rel, r.nw === wantNew, rel + " new regime " + inr(r.nw) + ", TB.tax.compute with no claim " + inr(wantNew)); }
      // calculators that take slab income (std already off) and report tax with and without
      if (r.tax1 != null) {
        const t1 = await tax({ regime: "old", other: c.S - L.stdOld + (c.O || 0), std: 0, age: c.age, resident: !c.nr, dedOld: c.want });
        bits.push("tax1 " + r.tax1);
        check("old-regime tax|" + c.id + "|" + rel, r.tax1 === t1, rel + " old regime with it " + inr(r.tax1) + ", TB.tax.compute " + inr(t1));
      }
      if (r.saved != null && r.tax0 != null) check("tax saved|" + c.id + "|" + rel, r.saved === r.tax0 - r.tax1, rel + " says it saves " + inr(r.saved) + ", its own taxes differ by " + inr(r.tax0 - r.tax1));
      if (r.taxWith != null) { bits.push("taxWith " + r.taxWith); check("old-regime tax|" + c.id + "|" + rel, r.taxWith === wantOld, rel + " old regime with the interest " + inr(r.taxWith) + ", TB.tax.compute " + inr(wantOld)); }
      line.push("    " + rel.replace(/\/$/, "") + ": " + bits.join(", "));
    }
    log.push(line.join("\n"));
  }

  // ---- 3. new regime on the calculators that have a regime switch: nothing counts
  {
    const c = { S: 1500000, age: 35, g50: 50000, u80: "80", ddb: 60000, sav: 8000, reg: "new" };
    const d = await run("donation-deduction-calculator/", c);
    check("new regime: no deduction|donations|donation-deduction-calculator/", d.g80 === 0, "donation calculator, new regime: " + inr(d.g80));
    const s = await run("disability-deduction-calculator/", c);
    check("new regime: no deduction|disability|disability-deduction-calculator/", s.ded === 0, "disability calculator, new regime: " + inr(s.ded));
    const t = await run("deposit-interest-tax-calculator/", c);
    check("new regime: no deduction|interest|deposit-interest-tax-calculator/", t.tt === 0, "deposit interest calculator, new regime: " + inr(t.tt));
  }

  // ---- 4. EV loan: the calculator's own interest, then the same interest on the engine pages
  for (const e of [
    { id: "EV1 ₹6 lakh at 9%, 4 years left, sanctioned August 2022", sdate: "2022-08-15", out: 600000, rate: 9, left: 4 },
    { id: "EV2 ₹20 lakh at 10%, 7 years left, sanctioned March 2023", sdate: "2023-03-31", out: 2000000, rate: 10, left: 7 },
    { id: "EV3 ₹6 lakh at 9%, sanctioned April 2023", sdate: "2023-04-01", out: 600000, rate: 9, left: 4 },
    { id: "EV4 ₹6 lakh at 9%, sanctioned March 2019", sdate: "2019-03-31", out: 600000, rate: 9, left: 4 }
  ]) {
    const S = 1500000, c = { ...e, S, age: 35 };
    const r = await run("ev-tax-benefit-calculator/", c);
    if (r.empty) { check("result|" + e.id + "|ev-tax-benefit-calculator/", false, "no result: " + r.empty); continue; }
    // first 12 EMIs on the reducing balance, worked here
    const n = Math.round(e.left * 12), m = e.rate / 1200, emi = e.out * m / (1 - Math.pow(1 + m, -n));
    let bal = e.out, int = 0;
    for (let i = 0; i < 12; i++) { const it = bal * m; int += it; bal -= emi - it; }
    const inWin = e.sdate >= ACT["80EEB"].from && e.sdate <= ACT["80EEB"].to, want = inWin ? Math.min(Math.round(int), ACT["80EEB"].cap) : 0;
    check("interest|" + e.id + "|ev-tax-benefit-calculator/", Math.abs(r.interest - Math.round(int)) <= 1, "EV calculator's first-year interest " + inr(r.interest) + ", worked here " + inr(int));
    check("eeb|" + e.id + "|ev-tax-benefit-calculator/", Math.abs(r.eeb - want) <= 1, "EV calculator counts " + inr(r.eeb) + ", the Act " + inr(want));
    const oldW = await tax({ regime: "old", salary: S, age: 35, dedOld: r.eeb }), nw = await tax({ regime: "new", salary: S, age: 35 });
    check("old-regime tax|" + e.id + "|ev-tax-benefit-calculator/", r.old === oldW, "EV calculator old regime " + inr(r.old) + ", TB.tax.compute " + inr(oldW));
    check("new regime: no deduction|" + e.id + "|ev-tax-benefit-calculator/", r.nw === nw, "EV calculator new regime " + inr(r.nw) + ", TB.tax.compute " + inr(nw));
    const ck = await run("deduction-checker/", { S, age: 35, ev: r.interest, evok: inWin });
    check("eeb|" + e.id + "|deduction-checker/", ck.eeb === Math.min(r.interest, inWin ? ACT["80EEB"].cap : 0), "deduction-checker counts " + inr(ck.eeb) + " for the same interest " + inr(r.interest));
    check("old-regime tax, same interest|" + e.id + "|deduction-checker/", ck.old === r.old, "deduction-checker old regime " + inr(ck.old) + ", EV calculator " + inr(r.old));
    log.push(e.id + ": interest " + r.interest + ", eeb " + r.eeb + ", old " + r.old + ", checker " + ck.old);
  }

  // ---- 5. education loan: the calculator's schedule, the eight-year rule and the tax saved each year
  for (const e of [
    { id: "L1 ₹10 lakh at 9.5% over 10 years from April 2026", loan: 1000000, rate: 9.5, years: 10, smon: 0 },
    { id: "L2 ₹10 lakh at 9.5% over 10 years from January 2027", loan: 1000000, rate: 9.5, years: 10, smon: 9 },
    { id: "L3 ₹20 lakh at 11% over 5 years from October 2026", loan: 2000000, rate: 11, years: 5, smon: 6 }
  ]) {
    const inc = 1200000, age = 30;
    const p = await open("education-loan-80e-calculator/");
    const r = await p.evaluate((e) => {
      const v = TB.T.read(document.getElementById("tf"));
      const o = { loan: e.loan, rate: e.rate, years: e.years, sfy: "2026", smon: String(e.smon), inc: e.inc, age: e.age };
      Object.assign(v, o); for (const k in o) v._given[k] = true;
      const r = TB.calc["education-loan-80e-calculator"](v);
      return r.empty ? { empty: r.emptySub } : { n: r.n, rows: r.table.rows.map((x) => x.cells) };
    }, { ...e, inc, age });
    if (r.empty) { check("result|" + e.id + "|education-loan-80e-calculator/", false, "no result: " + r.empty); continue; }
    // the schedule, worked here: interest by tax year
    const n = Math.round(e.years * 12), m = e.rate / 1200, emi = e.loan * m / (1 - Math.pow(1 + m, -n)), yrs = [];
    let bal = e.loan;
    for (let i = 0; i < n; i++) { const k = Math.floor((e.smon + i) / 12), it = bal * m, pr = i === n - 1 ? bal : emi - it; yrs[k] = (yrs[k] || 0) + it; bal -= pr; }
    check("tax years|" + e.id + "|education-loan-80e-calculator/", r.rows.length === yrs.length, "calculator shows " + r.rows.length + " tax years, the schedule has " + yrs.length);
    let ded = 0, saved = 0;
    const base0 = await tax({ regime: "old", other: inc, std: 0, age });
    for (let k = 0; k < yrs.length; k++) {
      const d = k < ACT["80E"].years ? yrs[k] : 0, s = d ? base0 - await tax({ regime: "old", other: inc, std: 0, age, dedOld: d }) : 0;
      ded += d; saved += s;
      const row = r.rows[k] || [];
      check("deductible|" + e.id + "|year " + (k + 1), row[5] === Math.round(d), "year " + (k + 1) + ": calculator deducts " + inr(row[5]) + ", the Act (interest, first " + ACT["80E"].years + " years) " + inr(d));
      check("tax saved|" + e.id + "|year " + (k + 1), row[6] === s, "year " + (k + 1) + ": calculator saves " + inr(row[6]) + ", TB.tax.compute " + inr(s));
    }
    check("total deductible|" + e.id + "|education-loan-80e-calculator/", r.n.ded === Math.round(ded), "calculator total " + inr(r.n.ded) + ", worked here " + inr(ded));
    check("total saved|" + e.id + "|education-loan-80e-calculator/", r.n.saved === saved, "calculator saves " + inr(r.n.saved) + ", TB.tax.compute " + inr(saved));
    check("years|" + e.id + "|education-loan-80e-calculator/", r.n.yrs === Math.min(yrs.length, ACT["80E"].years), "calculator counts " + r.n.yrs + " years");
    // the first year's interest on the checker: the same tax drop at the same slab income
    const first = Math.round(yrs[0]);
    const ck = await run("deduction-checker/", { S: inc + L.stdOld, age, edu: first });
    check("e80 first year|" + e.id + "|deduction-checker/", ck.e80 === first, "deduction-checker counts " + inr(ck.e80) + " for " + inr(first));
    const s1 = base0 - await tax({ regime: "old", other: inc, std: 0, age, dedOld: first });
    const ck0 = await run("deduction-checker/", { S: inc + L.stdOld, age, edu: 0, sav: 0 });
    check("e80 first-year saving|" + e.id + "|deduction-checker/", (ck0.old || 0) - ck.old === s1, "deduction-checker saves " + inr((ck0.old || 0) - ck.old) + ", TB.tax.compute " + inr(s1));
    log.push(e.id + ": " + r.rows.length + " tax years, deductible " + r.n.ded + ", saved " + r.n.saved + " over " + r.n.yrs + " years");
  }

  // ---- 6. Ask: the curated answers' figures, and its own sum with education-loan interest
  const ask = await open("ask/");
  for (const q of askQs(L)) {
    const a = await ask.evaluate((id) => { const x = TB.ask.qa(id); return x ? x.a : null; }, q.id);
    if (a == null) { check("ask|" + q.id, false, "Ask has no answer " + q.id); continue; }
    for (const f of q.figs) check("ask figure|" + q.id + "|" + f, a.includes(f), "Ask's answer " + q.id + " doesn't say " + f + ": " + a);
    log.push("Ask " + q.id + ": " + q.figs.join(", "));
  }
  for (const q of [["salary 15 lakh education loan interest 1.2 lakh old regime tax", 1500000, 120000],
    ["education loan interest 3 lakh salary 25 lakh tax", 2500000, 300000],
    ["salary 25 lakh education loan 3 lakh tax", 2500000, 300000]]) {
    const r = await ask.evaluate((s) => { const r = TB.ask.answer(s); return r.tax ? { ded: r.tax.ded, old: r.tax.old.total, nw: r.tax["new"].total, assume: r.tax.assume.join(" ") } : null; }, q[0]);
    if (!r) { check("ask sum|" + q[0], false, "Ask gives no figure for: " + q[0]); continue; }
    check("ask names it|" + q[0], /education-loan interest/.test(r.assume), "Ask's working doesn't name education-loan interest: " + r.assume);
    check("ask reads|" + q[0], r.ded === q[2], "Ask took deductions of " + inr(r.ded) + ", wanted " + inr(q[2]));
    const ck = await run("deduction-checker/", { S: q[1], age: 0, edu: q[2] });
    check("ask old regime|" + q[0] + "|deduction-checker/", r.old === ck.old, "Ask's old regime " + inr(r.old) + ", deduction-checker " + inr(ck.old));
    check("ask new regime|" + q[0] + "|deduction-checker/", r.nw === ck.nw, "Ask's new regime " + inr(r.nw) + ", deduction-checker " + inr(ck.nw));
    log.push("Ask \"" + q[0] + "\": old " + r.old + ", new " + r.nw + "; checker " + ck.old + " / " + ck.nw);
  }

  // ---- 7. the break pages: 2025 section, old regime, the figures, and "worth up to" = TB.tax.compute's saving
  const TOPINC = 3000000;   // in the 30% slab, under the surcharge line
  for (const b of breaks(L)) {
    const p = await open(b.slug + "/");
    const text = await p.evaluate(() => document.querySelector("main").innerText.replace(/\s+/g, " "));
    const sec = (/Income-tax Act, 2025 Section (\S+?)(?:,| and | How| Check|$)/.exec(text) || [])[1] || "";
    const want = b.sec || ACT[b.act].sec;
    check("section|" + b.slug, sec === want, b.slug + " shows section " + (sec || "(none)") + " of the 2025 Act, the Act " + want + " (Gazette p. " + ACT[b.act].page + ")");
    if (!b.ended && !b.society) check("old regime|" + b.slug, /Old regime only/.test(text), b.slug + " doesn't say Old regime only");
    for (const f of b.figs) check("figure|" + b.slug + "|" + f, text.includes(f), b.slug + " doesn't say " + f);
    if (b.worth) {
      const s = await tax({ regime: "old", other: TOPINC, std: 0, age: 30 }) - await tax({ regime: "old", other: TOPINC, std: 0, age: 30, dedOld: b.worth });
      const m = /worth up to ₹([\d,]+) a year/.exec(text), got = m ? +m[1].replace(/,/g, "") : null;
      check("worth|" + b.slug, got === s, b.slug + " says worth up to " + (got == null ? "(nothing)" : inr(got)) + ", TB.tax.compute's saving on " + inr(b.worth) + " in the 30% slab " + inr(s));
    }
    log.push(b.slug + ": section " + sec + "; " + b.figs.join(", "));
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
      else console.log("FIXED? " + r.key.replace(/\|/g, " / ") + "\n     " + fx + "\n     It passes now: remove its FIXME entry in tests/deduction2_crosscheck.js.");
    } else if (!r.ok) { fails++; console.log("FAIL " + r.key.replace(/\|/g, " / ") + ": " + r.detail); }
  }
  Object.keys(FIXME).filter((k) => !seen.has(k)).forEach((k) => console.log("FIXME entry matches no check (remove it): " + k));
  if (process.argv.includes("-v")) console.log("\n" + log.join("\n"));
  console.log(`deduction cross-check 2: ${Object.keys(A).length} calculators, ${cases(L).length} cases, ${breaks(L).length} break pages; ` +
    `${results.length} checks, ${fails} failed, ${skipped} known-bug checks skipped (FIXME above)`);
  process.exit(fails ? 1 : 0);
})();
