// The ITR form a person must use is the same on every page that names one, tax year 2026-27.
// The reference is which-itr-form (TB.fguide.itr in static/t/fguide-lib.js). For each profile below (salary only,
// houses, share gains under and over the exemption, crypto, F&O, presumptive, NRI and RNOR, assets abroad, farming
// income over ₹5,000, director, unlisted shares, HUF, firm partner, income over ₹50 lakh and so on):
//   1. sources    which-itr-form's answer matches the form worked out from the bars the site recorded from its cited
//                 sources (the ITR-1 FAQ, ITR-4 FAQ, the business and profession page's Note 1 and the ITR-2 help page,
//                 quoted in VERIFY.md); each quoted bar must still be in VERIFY.md. Bars no VERIFY.md row quotes are
//                 taken from which-itr-form's own "It can’t be used if you have" table and listed with -v.
//   2. live       pages that work a form out are run with the same facts, where their questions can say them:
//                   itr-filing-guide            TB.calc (n.form; a business, presumptive or on books, points to ITR-4 or ITR-3)
//                   form-16-reader              TB.calc (r.itr, e.g. "ITR-2", "ITR-3 or ITR-4")
//                   income-heads-finder         TB.fguide.heads (n.form; 4 means "ITR-4 or ITR-3")
//                   capital-gains-statement-analyser   a broker CSV, the "Form:" line of the result
//                   pro-other-income-plan       TB.pro.income (formNow, the form as entered; skipped where the plan
//                                               moves share gains into next year, as its form is then for the plan)
//   3. text       pages that name a form in words: each sentence is quoted below (it must still be on the page or in
//                 the script that writes it) with the profiles it speaks to and the forms it allows. A sentence that
//                 names two forms for a case only one fits ("strict") must not offer a form which-itr-form rules out.
//                 Ask: every curated answer that names ITR-1 to ITR-4 must be listed here.
//   4. due dates  which-itr-form's due date, the pre-filing checklist's "File by" step and the calendar's split
//                 (ITR-1 and ITR-2 by 31 July, ITR-3 and ITR-4 by 31 August) agree.
//   5. no form    pages on these topics that name no form (rental, multiple properties, partner, foreign shares,
//                 return routes, old-to-new form finder...) still name none outside links; once one does, add its
//                 sentence to TEXT.
// Genuine disagreements are reported as SKIP with a FIXME and don't fail the run (pattern of tests/regime_crosscheck.js);
// once fixed, the test says so and the FIXME entry should be removed.
//   node taxbachat/_src/tests/itr_form_crosscheck.js [-v]      (build first)
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");

const SRC = path.join(__dirname, "..");
const SITE = path.join(SRC, "..");
const TODAY = new Date("2026-12-18T12:00:00+05:30");   // tax year 2026-27, before any due date switches

// ---- the profiles. Facts: rs res/nr/rnor, huf, sal, hp (0-3 houses), lt "s" (112A gains up to ₹1.25 lakh) / "b"
// (above), st short-term gains, oth gains on property/gold/bonds, vda crypto, fo F&O or intraday, biz none/pres/books/
// firm, fa assets or income abroad, dir director, unl unlisted shares, agri farming over ₹5,000, loss to carry forward,
// esop deferred ESOP tax, lot lottery, cash 194N TDS, gv more than ten goods vehicles, big total income over ₹50 lakh.
const P = (id, name, f) => ({ id, name, f: Object.assign({ rs: "res", hp: 0, biz: "none" }, f) });
const PROFILES = [
  P("sal", "Salary only", { sal: 1 }),
  P("sal-1h", "Salary and one let-out house", { sal: 1, hp: 1 }),
  P("sal-2h", "Salary and two houses", { sal: 1, hp: 2 }),
  P("sal-3h", "Salary and three houses", { sal: 1, hp: 3 }),
  P("ltcg-s", "Salary and ₹90,000 of long-term gains on listed shares (under the ₹1.25 lakh exemption)", { sal: 1, lt: "s" }),
  P("priya", "Salary, one let-out flat and long-term gains on equity funds under ₹1.25 lakh (which-itr-form's Priya)", { sal: 1, hp: 1, lt: "s" }),
  P("ltcg-b", "Salary and ₹2 lakh of long-term gains on listed shares (over the exemption)", { sal: 1, lt: "b" }),
  P("stcg", "Salary and short-term gains on shares (which-itr-form's Arjun)", { sal: 1, st: 1 }),
  P("prop", "Salary and a gain on selling a flat or gold", { sal: 1, oth: 1 }),
  P("crypto", "Salary and crypto gains", { sal: 1, vda: 1 }),
  P("fo", "Salary and F&O or intraday trading", { sal: 1, fo: 1 }),
  P("pres", "Presumptive professional income only (which-itr-form's Meera)", { biz: "pres" }),
  P("pres-st", "Presumptive income and short-term gains on shares", { biz: "pres", st: 1 }),
  P("pres-3h", "Presumptive income and three houses", { biz: "pres", hp: 3 }),
  P("pres-agri", "Presumptive income and farming income over ₹5,000", { biz: "pres", agri: 1 }),
  P("pres-big", "Presumptive income, total income over ₹50 lakh", { biz: "pres", big: 1 }),
  P("pres-cash", "Presumptive income, TDS on cash withdrawals (194N)", { biz: "pres", cash: 1 }),
  P("pres-gv", "Presumptive income and more than ten goods vehicles", { biz: "pres", gv: 1 }),
  P("books", "Business or profession with regular books", { biz: "books" }),
  P("firm", "Salary, interest or commission from a firm as a partner", { biz: "firm" }),
  P("nri", "Non-resident with salary and Indian rent", { rs: "nr", sal: 1, hp: 1 }),
  P("nri-biz", "Non-resident with a business in India on books", { rs: "nr", biz: "books" }),
  P("rnor", "Resident but not ordinarily resident, with salary", { rs: "rnor", sal: 1 }),
  P("fa", "Resident with salary and foreign shares or RSUs", { sal: 1, fa: 1 }),
  P("agri", "Salary and farming income over ₹5,000", { sal: 1, agri: 1 }),
  P("dir", "Salaried director of a company", { sal: 1, dir: 1 }),
  P("unl", "Salary and unlisted equity shares held", { sal: 1, unl: 1 }),
  P("huf", "HUF with rent and interest, no business", { huf: 1, hp: 1 }),
  P("huf-pres", "HUF with presumptive business income", { huf: 1, biz: "pres" }),
  P("big", "Salary, total income over ₹50 lakh", { sal: 1, big: 1 }),
  P("loss", "Salary and a loss to carry forward", { sal: 1, loss: 1 }),
  P("lot", "Salary and lottery or online game winnings", { sal: 1, lot: 1 }),
  P("esop", "Salary and startup ESOP tax deferred", { sal: 1, esop: 1 }),
  P("cash", "Salary and TDS on cash withdrawals (194N)", { sal: 1, cash: 1 })
];
const bizAny = (f) => f.biz !== "none" || !!f.fo;
// which-itr-form's inputs for a profile
const itrIn = (f) => ({ rs: f.rs, who: f.huf ? "huf" : "ind", sal: f.sal ? "yes" : "", hp: String(f.hp), lt: f.lt || "",
  st: f.st ? "yes" : "", oth: f.oth ? "yes" : "", vda: f.vda ? "yes" : "", fo: f.fo ? "yes" : "", biz: f.biz,
  fa: f.fa ? "yes" : "", dir: f.dir || f.unl ? "yes" : "", agri: f.agri ? "yes" : "", loss: f.loss ? "yes" : "",
  esop: f.esop ? "yes" : "", lot: f.lot ? "yes" : "", cash: f.cash ? "yes" : "", gv: f.gv ? "yes" : "", big: f.big ? "yes" : "" });

// ---- 1. the bars from the cited sources. Each: [form it rules out, facts test, quote, where the quote is]. "V:<start>"
// is the VERIFY.md line that starts with <start>; "own" is which-itr-form's own table (no VERIFY.md row quotes it).
const V1 = "V:- ITR-1 takes up to two house properties (ITR-1 FAQ 2). ITR-1 exclusions (FAQ 1)";
const V4 = "V:- ITR-4 exclusions (ITR-4 FAQ 2";
const VN1 = "V:- ITR-4 bars, AY 2026-27";
const OWN = "own";
const BARS = [
  [1, (f) => bizAny(f), "business income", V1],
  [1, (f) => f.st, "short-term gains", V1],
  [1, (f) => f.lt === "b", "112A long-term gains above ₹1.25 lakh", V1],
  [1, (f) => f.hp > 2, "more than two houses", V1],
  [1, (f) => f.lot, "lottery", V1],
  [1, (f) => f.agri, "farming above ₹5,000", V1],
  [1, (f) => f.dir, "director", V1],
  [1, (f) => f.unl, "unlisted shares", V1],
  [1, (f) => f.fa, "foreign assets, signing authority or income", V1],
  [1, (f) => f.cash, "194N TDS", V1],
  [1, (f) => f.esop, "deferred ESOP tax", V1],
  [1, (f) => f.loss, "losses", V1],
  [1, (f) => f.big, "income above ₹50 lakh", V1],
  [1, (f) => f.rs !== "res", "A resident individual", OWN],
  [1, (f) => f.huf, "or you are an HUF", OWN],
  [1, (f) => f.oth, "other capital gains", OWN],
  [1, (f) => f.vda, "crypto", OWN],
  [4, (f) => f.rs !== "res", "RNOR or non-resident", V4],
  [4, (f) => f.big, "income above ₹50 lakh", V4],
  [4, (f) => f.st, "short-term gains", V4],
  [4, (f) => f.lt === "b", "112A gains above ₹1.25 lakh", V4],
  [4, (f) => f.agri, "farming above ₹5,000", V4],
  [4, (f) => f.dir, "director", V4],
  [4, (f) => f.hp > 2, "more than two houses", V4],
  [4, (f) => f.lot || f.vda || f.oth, "lottery/racehorses/special-rate income", V4],
  [4, (f) => f.unl, "unlisted shares", V4],
  [4, (f) => f.esop, "deferred tax on ESOPs", V4],
  [4, (f) => f.fa, "income from any source outside India", VN1],
  [4, (f) => f.loss, "any loss or loss to be carried forward", VN1],
  [4, (f) => f.gv, "not more than ten goods carriages", V4],
  [4, (f) => f.biz === "books" || f.biz === "firm" || f.fo, "whose business or professional income is presumptive (44AD, 44ADA, 44AE)", OWN]
];
// ITR-2: individuals and HUFs with no business income (the ITR-2 help page, quoted in VERIFY.md); ITR-3 takes the rest.
const ITR2_QUOTE = ["applicable for Individual and Hindu Undivided Family (HUF)", "V:- ITR-2 is "];
const srcForm = (f) => {
  const out = (n) => BARS.filter((b) => b[0] === n && b[1](f)).map((b) => b[2]);
  return bizAny(f) ? (f.biz === "pres" && !f.fo && !out(4).length ? 4 : 3) : (out(1).length ? 2 : 1);
};

// ---- 3. what pages say in words. pages: where the quote must be ("slug/" = the built page's text, "file:<path>" =
// a source file, "ask:<id>" = a curated Ask answer). when: the profiles it speaks to; forms: the forms it allows.
const noBiz = (f) => !bizAny(f);
const presOnly = (f) => f.biz === "pres" && !f.fo && !f.gv;   // more than ten vehicles isn't presumptive under 44AE (the goods-vehicles page says so)
const PRESUMPTIVE = ["presumptive-tax-calculator/", "presumptive-tax-for-professionals/", "presumptive-tax-for-small-business/",
  "presumptive-tax-for-goods-vehicles/", "freelancer-tax-calculator/"];
const TEXT = [
  { id: "itr4-or-3", pages: PRESUMPTIVE,
    quote: "ITR-4, if you are resident (not RNOR), your total income is up to ₹50 lakh and none of these apply: you are a company director, held unlisted shares, have foreign assets or income, short-term capital gains (or 112A gains above ₹1.25 lakh), more than two house properties, farming income over ₹5,000, a loss to carry forward, deferred ESOP tax, or special-rate income; otherwise ITR-3",
    when: presOnly,
    forms: (f) => (f.rs !== "res" || f.big || f.dir || f.unl || f.fa || f.st || f.lt === "b" || f.hp > 2 || f.agri || f.loss || f.esop || f.vda || f.lot || f.oth ? [3] : [4]) },
  { id: "biz-calc-note", pages: ["file:static/t/biz-presumptive.js", "file:static/t/biz-freelancer.js"],
    // the calculators ask for none of these bars: the note names three and sends the reader to which-itr-form for the rest
    quote: "File ITR-4 (Sugam) if your total income is up to ₹50 lakh and you have no short-term capital gains, no more than two house properties ",
    when: presOnly, forms: (f) => (f.big || f.st || f.hp > 2 || f.agri ? [3] : [4]) },
  { id: "trading", pages: ["fo-tax-calculator/"], quote: "F&O on a recognised exchange is business income, reported in ITR-3", when: (f) => f.fo, forms: () => [3] },
  { id: "trading-intraday", pages: ["intraday-tax-calculator/"], quote: "Business income goes in ITR-3", when: (f) => f.fo, forms: () => [3] },
  { id: "trading-setoff", pages: ["set-off-fo-losses/"], quote: "File ITR-3 by its due date", when: (f) => f.fo, forms: () => [3] },
  { id: "trading-expenses", pages: ["traders-business-expenses/"], quote: "Claim them in ITR-3", when: (f) => f.fo, forms: () => [3] },
  { id: "trading-lib", pages: ["file:static/t/trade-lib.js"], quote: "\"ITR-3, by \" + due", when: (f) => f.fo, forms: () => [3] },
  { id: "crypto", pages: ["crypto-tax-calculator/"], quote: "Use ITR-2 or ITR-3. Schedule VDA asks", when: (f) => f.vda, forms: () => [2, 3] },
  { id: "crypto-not14", pages: ["crypto-tax-calculator/"], quote: "ITR-1 and ITR-4 can’t be used", when: (f) => f.vda, forms: () => [2, 3] },
  { id: "share-calc", pages: ["share-capital-gains-calculator/"], quote: "Where do I report share sales? ITR-1 can take long-term gains on listed shares and equity funds up to ₹1.25 lakh if nothing else rules it out (ITR-4 too, with presumptive business income). Otherwise use the capital gains schedule of ITR-2, or ITR-3 if you have business income",
    when: (f) => f.lt || f.st, forms: (f) => (f.lt === "s" && !f.st ? [1, 2, 3, 4] : bizAny(f) ? [3] : [2]) },
  { id: "equity-link", pages: ["file:static/t/eq-common.js"], quote: "usually mean ITR-2)",
    when: (f) => (f.st || f.lt === "b") && noBiz(f), forms: () => [2] },
  { id: "rnor-guide", pages: ["rnor-status-on-return/", "file:static/t/nri-return.js"], quote: "RNOR status in ", when: (f) => f.rs === "rnor", forms: () => [2, 3] },
  { id: "rnor-guide-forms", pages: ["rnor-status-on-return/"], quote: "Pick RNOR status in ITR-2 or ITR-3 each year it applies", when: (f) => f.rs === "rnor", forms: () => [2, 3] },
  // nri-return.js writes this into returning-nri-planner's RNOR checklist
  { id: "nri-return-forms", pages: ["file:static/t/nri-return.js"], quote: "File ITR-2 or ITR-3 and pick RNOR status", when: (f) => f.rs === "rnor", forms: () => [2, 3] },
  { id: "huf-calc", pages: ["huf-tax-calculator/"], quote: "its own return (ITR-2 if it has no business income; ITR-3 if it has, or ITR-4 for presumptive business income; the forms are on the e-filing portal)",
    when: (f) => f.huf, forms: (f) => (noBiz(f) ? [2] : f.biz === "pres" ? [3, 4] : [3]), strict: true },
  { id: "agri-guide", pages: ["agricultural-income/"], quote: "Up to ₹5,000 can go in ITR-1; above that, use ITR-2 or ITR-3", when: (f) => f.agri, forms: () => [2, 3] },
  { id: "must-file", pages: ["file:static/t/must-file.js"], quote: "You cannot use ITR-1 (the simplest form)", when: (f) => f.dir || f.unl, forms: () => [2, 3] },
  { id: "must-file-4", pages: ["file:static/t/must-file.js"], quote: "It also rules out ITR-4.", when: (f) => f.dir || f.unl, forms: () => [2, 3] },
  { id: "heads-intro", pages: ["income-heads-finder/"], quote: "business income needs ITR-3 or ITR-4", when: bizAny, forms: () => [3, 4] },
  { id: "dividends", pages: ["dividend-tax-calculator/"], quote: "Under income from other sources in ITR-1 or ITR-2", when: noBiz, forms: () => [1, 2] },
  { id: "filing-guide-scope", pages: ["itr-filing-guide/"], quote: "ITR-3 and ITR-4 (business and professional income) are not covered", when: bizAny, forms: () => [3, 4] },
  // which-itr-form's own words: examples and questions, against its own answer
  { id: "wif-priya", pages: ["which-itr-form/"], quote: "she lets out: ITR-1 . The gains are under ₹1.25 lakh and she has one house", when: (f, p) => p === "priya", forms: () => [1] },
  { id: "wif-arjun", pages: ["which-itr-form/"], quote: "sold shares after eight months at a profit: ITR-2 . Any short-term gain rules out ITR-1", when: (f, p) => p === "stcg", forms: () => [2] },
  { id: "wif-meera", pages: ["which-itr-form/"], quote: "no other income: ITR-4 . Add short-term gains from shares and she needs ITR-3", when: (f, p) => p === "pres" || p === "pres-st", forms: (f) => (f.st ? [3] : [4]) },
  { id: "wif-two-houses", pages: ["which-itr-form/"], quote: "allow up to two house properties in ITR-1 and ITR-4. With three or more you need ITR-2 or ITR-3",
    when: (f, p) => ["sal-2h", "sal-3h"].includes(p), forms: (f) => (f.hp > 2 ? [2, 3] : [1]) },
  { id: "wif-nri", pages: ["which-itr-form/"], quote: "ITR-2 if you have no business income, ITR-3 if you do. A non-resident can’t use ITR-1 or ITR-4. A resident but not ordinarily resident (RNOR) can’t either",
    when: (f) => f.rs !== "res", forms: (f) => (bizAny(f) ? [3] : [2]) },
  { id: "wif-freelance", pages: ["which-itr-form/"], quote: "If you use the presumptive scheme and nothing else in the table above applies, ITR-4 is enough. You need ITR-3 if you keep books, or have capital gains, a loss to carry forward or income abroad as well",
    when: (f) => f.biz === "books" || (f.biz === "pres" && (f.st || f.oth || f.lt === "b" || f.loss || f.fa)), forms: () => [3] },
  // Ask: the curated answer to "Which ITR form should I file?"
  { id: "ask-itr1-two-houses", pages: ["ask:which-itr"], quote: "ITR-1 is for residents with salary or pension, up to two house properties",
    when: (f, p) => p === "sal-2h" || p === "sal-3h", forms: (f) => (f.hp > 2 ? [2, 3] : [1]) },
  { id: "ask-itr1-residents", pages: ["ask:which-itr"], quote: "ITR-1 is for residents", when: (f) => noBiz(f) && f.rs === "nr", forms: () => [2, 3] },
  { id: "ask-itr2", pages: ["ask:which-itr"], quote: "ITR-2 covers capital gains beyond the simple case, foreign assets and larger incomes",
    when: (f) => noBiz(f) && (f.fa || f.big || f.st || f.oth || f.lt === "b"), forms: () => [2] },
  { id: "ask-itr34", pages: ["ask:which-itr"], quote: "ITR-3 is for business or profession with books, ITR-4 for presumptive tax",
    when: (f, p) => f.biz === "books" || p === "pres", forms: (f) => (f.biz === "books" ? [3] : [4]) }
];
// Due dates in words: which-itr-form's date for the form must match.
const DUE = { 1: "31 July 2027", 2: "31 July 2027", 3: "31 August 2027", 4: "31 August 2027" };
const DUE_TEXT = [
  { pages: ["calendar/", "tips/"], quote: "The Finance Act, 2026 made 31 August the date for ITR-3 and ITR-4 filers who need no audit" },
  { pages: ["calendar/", "tips/"], quote: "date for ITR-1 and ITR-2 filers stays 31 July" },
  { pages: ["which-itr-form/"], quote: "Individuals and HUFs with no business income (ITR-1, ITR-2) 31 July 2027" },
  { pages: ["which-itr-form/"], quote: "Business or profession with accounts that need no audit, and partners of such firms (ITR-3, ITR-4) 31 August 2027" }
];
// ---- 5. pages on these topics that name no form outside links (nav cards, sources)
const NO_FORM = ["return-routes-2025-26/", "old-to-new-form-finder/", "partner-salary-and-interest-from-a-firm/", "partners-share-of-firm-profit/",
  "partner-remuneration-calculator/", "rental-income-tax-calculator/", "multiple-properties-tax-calculator/", "foreign-shares-tax-calculator/",
  "huf-as-a-separate-taxpayer/", "co-own-a-rental/", "form-16-reader/"];

// Known disagreements: check key -> note. The check still runs; a pass prints "FIXED?" so the entry can go.
const FIXME = {
<<<<<<< HEAD
  // a single "business" tick on the filing guide is sent to which-itr-form as books of account
  "live|itr-filing-guide/|pres": "FIXME: itr-filing-guide has one “I have business or professional income” tick and asks which-itr-form with biz \"books\" (static/t/itrg-core.js G.form), so a presumptive filer with nothing else is told “What you entered points to ITR-3”; which-itr-form gives ITR-4. Ask whether the income is presumptive, or say “ITR-3 or ITR-4”.",
  // form-16-reader: one tick for every capital gain
  "live|form-16-reader/|ltcg-s": "FIXME: form-16-reader has one tick, “I sold shares, funds, property or crypto”, and any tick gives ITR-2 (static/t/doc-form16.js itrForm), though its own reason says ITR-1 takes long-term gains on listed shares up to ₹1.25 lakh. which-itr-form gives ITR-1 for ₹90,000 of such gains.",
  "live|form-16-reader/|priya": "FIXME: as for ltcg-s: form-16-reader's single capital-gains tick gives ITR-2 for Priya (salary, one let-out flat, equity-fund gains under ₹1.25 lakh), whom which-itr-form's own example puts on ITR-1.",
  // capital-gains-statement-analyser: the exemption figure is shadowed
  "live|capital-gains-statement-analyser/|ltcg-s": "FIXME: capital-gains-statement-analyser never says ITR-1. In static/t/cgi-ui.js `var EX` is declared twice in the same scope (line 13, the ₹1.25 lakh exemption; line 44, the object of “Left out” reasons), so `S.net.lt125 <= EX` compares a number with an object and is always false: ₹90,000 of long-term share gains gets “ITR-2, or ITR-3 if you also have business income”. The same shadowing hides its “No tax on your long-term gains” hint (line 198). which-itr-form gives ITR-1.",
  "live|capital-gains-statement-analyser/|priya": "FIXME: as for ltcg-s (the shadowed EX in static/t/cgi-ui.js): ITR-2 for gains under ₹1.25 lakh; which-itr-form gives ITR-1.",
=======
  // the presumptive pages' one phrase (ITR4_OR_3 in data/business.py) lists Note 1's bars, not the ITR-4 FAQ's
  "text|itr4-or-3|pres-3h": "FIXME: ITR4_OR_3 (data/business.py, on the three presumptive breaks, presumptive-tax-calculator and freelancer-tax-calculator) lists the bars of Note 1 of the business and profession page, which leave out more than two houses; the ITR-4 FAQ (VERIFY.md) and which-itr-form bar ITR-4 for three houses. With presumptive income and three houses the phrase says ITR-4, which-itr-form ITR-3.",
  "text|itr4-or-3|pres-agri": "FIXME: as for pres-3h: ITR4_OR_3 leaves out farming income over ₹5,000, which the ITR-4 FAQ (VERIFY.md) and which-itr-form bar. With presumptive income and ₹5,000+ of farming income the phrase says ITR-4, which-itr-form ITR-3.",
  // the presumptive and freelancer calculators' result note names only the ₹50 lakh bar
  "text|biz-calc-note|pres-st": "FIXME: the result note of presumptive-tax-calculator and freelancer-tax-calculator (static/t/biz-presumptive.js, biz-freelancer.js) says “File ITR-4 (Sugam) if your total income is up to ₹50 lakh, otherwise ITR-3”: the ₹50 lakh bar only. With short-term gains which-itr-form (and the same pages' ITR4_OR_3 text) gives ITR-3.",
  "text|biz-calc-note|pres-3h": "FIXME: as for pres-st: the calculators' result note gives ITR-4 with three houses; which-itr-form gives ITR-3.",
  "text|biz-calc-note|pres-agri": "FIXME: as for pres-st: the calculators' result note gives ITR-4 with farming income over ₹5,000; which-itr-form gives ITR-3.",
  // share-capital-gains-calculator's question
  "text|share-calc|ltcg-s": "FIXME: share-capital-gains-calculator's “Where do I report share sales?” answer says ITR-2 or ITR-3 (tools/equity.py). ITR-1 and ITR-4 take long-term gains on listed shares up to ₹1.25 lakh (ITR-1 FAQ, in VERIFY.md), and which-itr-form gives ITR-1 for ₹90,000 of them.",
  "text|share-calc|priya": "FIXME: as for ltcg-s: share-capital-gains-calculator says ITR-2 or ITR-3 for Priya, whom which-itr-form's own example puts on ITR-1.",
  // huf-tax-calculator
  "text|huf-calc|huf": "FIXME: huf-tax-calculator (tools/family_plan.py) says an HUF files “ITR-2 or ITR-3 if it has no business”. which-itr-form gives ITR-2 and marks ITR-3 “Not needed: only for business or professional income”; ITR-2 is for individuals and HUFs without business income (VERIFY.md). Likely meant “ITR-2, or ITR-3 if it has a business” (and ITR-4 for presumptive income).",
  // Ask
  "text|ask-itr1-one-house|sal-2h": "FIXME: Ask's answer “Which ITR form should I file?” (tools/assistant.py, id which-itr) says ITR-1 is for “one simple house property”. The ITR-1 FAQ 2 (VERIFY.md) and which-itr-form allow two houses in ITR-1; VERIFY.md notes the portal's individuals help page still says one, and that the site follows the FAQ."
>>>>>>> worktree-agent-aa80609315ecb6171
};

// ---- text helpers
const decode = (s) => s.replace(/&nbsp;/g, " ").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&quot;/g, "\"").replace(/&#39;|&#x27;/g, "'")
  .replace(/&#(\d+);/g, (m, n) => String.fromCodePoint(+n)).replace(/&#x([0-9a-f]+);/gi, (m, n) => String.fromCodePoint(parseInt(n, 16))).replace(/&amp;/g, "&");
const flat = (html) => decode(html.replace(/<script[\s\S]*?<\/script>/g, " ").replace(/<style[\s\S]*?<\/style>/g, " ").replace(/<[^>]+>/g, " ")).replace(/\s+/g, " ");
const pageHtml = (rel) => { const f = path.join(SITE, rel, "index.html"); return fs.existsSync(f) ? fs.readFileSync(f, "utf8") : null; };
const mainOf = (html) => { const m = html.match(/<main[\s\S]*?<\/main>/); return m ? m[0] : html; };
const formsIn = (s) => [...new Set([...String(s).matchAll(/ITR-([1-4])/g)].map((m) => +m[1]))].sort();
const verifyLine = (start) => fs.readFileSync(path.join(SRC, "VERIFY.md"), "utf8").split("\n").find((l) => l.startsWith(start)) || "";

// ---- 2. the pages that work a form out, run in the page. Each takes a list of [id, facts] and returns
// {id: {forms:[...], said}} or {id: null} where its questions can't say the profile's facts.
const LIVE = {
  "itr-filing-guide/": (list) => {
    const C = TB.calc["itr-filing-guide"], F = document.getElementById("tf");
    const o = {};
    for (const [id, f] of list) {
      if (f.rs === "rnor" || f.huf || f.agri || f.dir || f.unl || f.loss || f.esop || f.cash || f.gv) { o[id] = null; continue; }
      const v = TB.T.read(F);
      Object.assign(v, { year: "2026-27", res: f.rs, regime: "new", age: 35, hp: String(f.hp), fa: !!f.fa, biz: f.biz !== "none" || !!f.fo, bizkind: f.biz === "pres" && !f.fo ? "pres" : "books",
        salary: f.big ? 6000000 : f.sal ? 1500000 : 0, fd: 50000, lrent: f.hp ? 300000 : 0, ltcg112a: f.lt === "b" ? 200000 : f.lt === "s" ? 90000 : 0,
        stcg111a: f.st ? 50000 : 0, ltcg112: f.oth ? 300000 : 0, vda: f.vda ? 100000 : 0, lottery: f.lot ? 100000 : 0 });
      if (v._given) Object.keys(v).forEach((k) => { v._given[k] = true; });
      const r = C(v);
      o[id] = { forms: r.n && r.n.form ? [r.n.form] : [], said: TB.T.strip(r.verdict || "") + " " + TB.T.strip(r.sub || "") };
    }
    return o;
  },
  "form-16-reader/": (list) => {
    const C = TB.calc["form-16-reader"], F = document.getElementById("tf");
    const o = {};
    for (const [id, f] of list) {
      if (!f.sal || f.rs === "rnor" || f.huf || f.lot || f.esop || f.cash || f.gv) { o[id] = null; continue; }
      const v = TB.T.read(F);
      Object.assign(v, { s171: f.big ? 6000000 : 1500000, res: f.rs, cgains: !!(f.lt || f.st || f.oth || f.vda),
        cgkind: f.lt === "s" && !f.st && !f.oth && !f.vda ? "lt" : "other", hp2: f.hp > 2, foreign: !!f.fa,
        biz: f.biz !== "none" || !!f.fo, dirsh: !!(f.dir || f.unl), loss: !!f.loss, agri: !!f.agri, tds: 100000 });
      const r = C(v);
      o[id] = { forms: [...new Set([...String(r.itr || "").matchAll(/ITR-([1-4])/g)].map((m) => +m[1]))], said: "Return form: " + r.itr };
    }
    return o;
  },
  "income-heads-finder/": (list) => {
    const o = {};
    for (const [id, f] of list) {
      // only income it lists; where you live, income above ₹50 lakh, a directorship, losses and the like it leaves to which-itr-form
      if (f.rs !== "res" || f.huf || f.big || f.dir || f.loss || f.esop || f.cash || f.gv || f.agri || f.lt === "b") { o[id] = null; continue; }
      const v = { q: "" }, pick = (k) => { v["i_" + k] = true; };
      if (f.sal) pick("salary");
      if (f.hp === 1 || f.hp === 2) pick("letout");
      if (f.hp > 2) { pick("letout"); pick("thirdhouse"); }
      if (f.lt === "s") pick("ltcgshares");
      if (f.st) pick("stcgshares");
      if (f.oth) pick("propsale");
      if (f.vda) pick("crypto");
      if (f.fo) pick("fo");
      if (f.biz === "pres" || f.biz === "books") pick("freelance");
      if (f.biz === "firm") pick("firmpay");
      if (f.fa) pick("foreignasset");
      if (f.unl) pick("unlisted");
      if (f.lot) pick("lottery");
      if (Object.keys(v).length < 2) pick("savings");
      const r = TB.fguide.heads(v);
      o[id] = { forms: r.n.form === 4 ? [3, 4] : [r.n.form], said: TB.T.strip(r.hint || "").split(".")[0] };
    }
    return o;
  },
  "capital-gains-statement-analyser/": (list) => {
    const C = TB.calc["capital-gains-statement-analyser"], F = document.getElementById("tf");
    const head = "Scrip Name,ISIN,Qty,Buy Date,Buy Rate,Buy Value,Sell Date,Sell Rate,Sell Value,Charges,Term";
    const row = (name, isin, buy, bd, sell, sd, term) => [name, isin, 1, bd, buy, buy, sd, sell, sell, 0, term].join(",");
    const o = {};
    for (const [id, f] of list) {
      // a broker statement: share sales and intraday; the rest of the profile must not decide the form by itself
      const cg = f.lt || f.st || f.oth || f.fo;
      if (!cg || f.rs !== "res" || f.huf || f.big || f.dir || f.unl || f.fa || f.agri || f.loss || f.esop || f.lot || f.cash || f.vda || f.hp > 2 || (f.biz !== "none")) { o[id] = null; continue; }
      const rows = [head];
      if (f.lt) rows.push(row("Kaveri Cement Ltd", "INEK12A01013", 100000, "10-Jun-2024", 100000 + (f.lt === "b" ? 200000 : 90000), "20-Oct-2026", "Long Term"));
      if (f.st) rows.push(row("Malabar Spices Ltd", "INEM88C01017", 100000, "10-Apr-2026", 150000, "20-Oct-2026", "Short Term"));
      if (f.oth) rows.push(row("Sample Gold ETF", "INF0XA102GD5", 100000, "11-Apr-2024", 150000, "16-Jun-2026", "Long Term"));
      if (f.fo) rows.push(row("Narmada Chemicals Ltd", "INEN21G01014", 65500, "15-Jul-2026", 75500, "15-Jul-2026", "Intraday"));
      const v = TB.T.read(F);
      v.cgi_csv = rows.join("\r\n") + "\r\n";
      const r = C(v), m = JSON.stringify(r).match(/Form: <b>(ITR-\d)<\/b>([^<]*)/);
      if (!m) { o[id] = { forms: [], said: "no Form line: " + (r.emptySub || "") }; continue; }
      const one = +m[1].slice(4);
      o[id] = { forms: one === 2 && /or ITR-3 if you also have business income/.test(m[2]) ? (f.biz !== "none" || f.fo ? [2, 3] : [2]) : [one], said: "Form: " + m[1] + m[2] };
    }
    return o;
  },
  "pro-other-income-plan/": (list) => {
    const o = {};
    for (const [id, f] of list) {
      if (f.rs !== "res" || f.huf || f.hp > 2 || f.fa || f.dir || f.unl || f.agri || f.loss || f.esop || f.lot || f.cash || f.gv || f.fo || f.biz === "firm") { o[id] = null; continue; }
      const x = { ctc: f.big ? 6000000 : f.sal ? 1500000 : 0, regime: "new", age: 35 };
      if (f.hp) x.oiRent = 300000;
      if (f.lt) x.oiEqLt = f.lt === "b" ? 200000 : 90000;
      if (f.st) x.oiEqSt = 50000;
      if (f.oth) x.oiOtherLt = 300000;
      if (f.vda) x.oiVda = 100000;
      if (f.biz === "pres") Object.assign(x, { oiFee: 800000, oiFeeCost: 100000, oiFeeProf: "yes" });
      if (f.biz === "books") Object.assign(x, { oiFee: 800000, oiFeeCost: 600000 });
      if (f.big && !f.sal) x.oiFee = 12000000;
      const r = TB.pro.income(x, "2026-27"), said = r.formNow;
      // the plan's form is for after its moves: once it moves share gains into next year, it is not the form for these facts
      if ((r.actions || []).some((a) => a.id === "income-defer-ltcg")) { o[id] = null; continue; }
      o[id] = { forms: [...new Set([...String(said).matchAll(/ITR-([1-4])/g)].map((m) => +m[1]))], said: "Form: " + said + (r.formNow !== r.form ? " (as entered: " + r.formNow + ")" : "") };
    }
    return o;
  }
};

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
  const list = PROFILES.map((p) => [p.id, p.f]);
  const byId = {}; PROFILES.forEach((p) => { byId[p.id] = p; });

  // ---- the reference: which-itr-form, with each form's tag (Your form / Also possible / Not for you / Not needed)
  const ref = {};
  {
    const p = await open("which-itr-form/");
    const got = await p.evaluate((xs) => xs.map(([id, v]) => {
      const r = TB.fguide.itr(v), tags = {};
      (r.html.match(/<li[^>]*><b>[^<]*<\/b> <span>[^<]*<\/span>/g) || []).forEach((li) => { const m = li.match(/<b>ITR-(\d)[^<]*<\/b> <span>([^<]*)</); tags[m[1]] = m[2]; });
      return [id, { form: r.n.form, tags, sub: TB.T.strip(r.sub), verdict: TB.T.strip(r.verdict) }];
    }), list.map(([id, f]) => [id, itrIn(f)]));
    got.forEach(([id, r]) => { ref[id] = r; });
    await p.close();
  }
  const fit = (id, n) => ["Your form", "Also possible"].includes(ref[id].tags[n]);

  // ---- 1. sources
  const unquoted = [];
  {
    const seen = new Set();
    for (const [n, , quote, where] of BARS.concat([[2, null, ITR2_QUOTE[0], ITR2_QUOTE[1]]])) {
      const k = where + "|" + quote;
      if (seen.has(k)) continue; seen.add(k);
      if (where === OWN) {
        const t = flat(pageHtml("which-itr-form/"));
        check("source quote|" + quote, t.includes(quote), "which-itr-form's own table no longer says “" + quote + "”: re-read it and update BARS");
        unquoted.push("ITR-" + n + ": " + quote);
      } else {
        const line = verifyLine(where.slice(2));
        check("source quote|" + quote, line && line.includes(quote), line ? "VERIFY.md's row “" + where.slice(2) + "…” no longer has “" + quote + "”" : "VERIFY.md has no row starting “" + where.slice(2) + "”");
      }
    }
    const t = pageHtml("which-itr-form/");
    for (const u of ["ITR1-FAQ", "itr%204-faqs", "individual-business-profession", "return-applicable-2"])
      check("source cited|" + u, t.includes(u), "which-itr-form no longer cites the source " + u + " the bars above are read from");
    for (const p of PROFILES) {
      const want = srcForm(p.f);
      check("sources|" + p.id, ref[p.id].form === want, p.name + ": which-itr-form says ITR-" + ref[p.id].form + ", the cited sources' bars give ITR-" + want);
    }
  }

  // ---- 2. live pages
  const live = {};
  for (const [rel, fn] of Object.entries(LIVE)) {
    const p = await open(rel);
    live[rel] = await p.evaluate(`(${fn})(${JSON.stringify(list)})`);
    await p.close();
    let n = 0;
    for (const pr of PROFILES) {
      const r = live[rel][pr.id];
      if (!r) continue;
      n++;
      check("live|" + rel + "|" + pr.id, r.forms.includes(ref[pr.id].form),
        pr.name + ": " + rel + " says “" + r.said + "”, which-itr-form says ITR-" + ref[pr.id].form);
    }
    check("live coverage|" + rel, n > 0, rel + " could be run for none of the profiles");
  }

  // ---- 3. pages in words; and Ask
  const askQa = {};
  {
    const p = await open("ask/");
    Object.assign(askQa, await p.evaluate(() => {
      const o = {};
      (TB.ask.data && TB.ask.data.qa || []).forEach((q) => { o[q.id] = q.a; });
      if (!Object.keys(o).length) { const q = TB.ask.qa("which-itr"); if (q) o["which-itr"] = q.a; }
      return o;
    }));
    await p.close();
  }
  if (Object.keys(askQa).length > 1) {
    const named = Object.keys(askQa).filter((id) => /ITR-[1-4]\b/.test(askQa[id]));
    const listed = new Set(TEXT.flatMap((c) => c.pages).filter((x) => x.startsWith("ask:")).map((x) => x.slice(4)));
    for (const id of named) check("ask answer listed|" + id, listed.has(id), "Ask's answer “" + id + "” names a form but isn't checked here: add its sentences to TEXT");
  }
  const textOf = {};
  const where = (src) => {
    if (src in textOf) return textOf[src];
    let t = null;
    if (src.startsWith("file:")) { const f = path.join(SRC, src.slice(5)); t = fs.existsSync(f) ? fs.readFileSync(f, "utf8") : null; }
    else if (src.startsWith("ask:")) t = askQa[src.slice(4)] || null;
    else { const h = pageHtml(src); t = h ? flat(mainOf(h)) : null; }
    return (textOf[src] = t);
  };
  const textRows = [];
  for (const c of TEXT) {
    for (const src of c.pages) {
      const t = where(src);
      check("quote|" + c.id + "|" + src, t && t.includes(c.quote), t ? src + " no longer says “" + c.quote + "”: re-read it and update TEXT (and any FIXME for " + c.id + ")" : src + " not found");
    }
    for (const pr of PROFILES) {
      if (!c.when(pr.f, pr.id)) continue;
      const fs_ = c.forms(pr.f), w = ref[pr.id].form;
      const ok = fs_.includes(w) && (!c.strict || fs_.every((x) => fit(pr.id, x)));
      textRows.push(c.id + " / " + pr.id + ": says " + fs_.map((x) => "ITR-" + x).join(" or ") + ", which-itr-form ITR-" + w);
      check("text|" + c.id + "|" + pr.id, ok, pr.name + ": " + c.pages.join(", ") + " say “" + c.quote + "” (" + fs_.map((x) => "ITR-" + x).join(" or ") +
        "), which-itr-form says ITR-" + w + (fs_.includes(w) ? " and marks " + fs_.filter((x) => !fit(pr.id, x)).map((x) => "ITR-" + x + " “" + ref[pr.id].tags[x] + "”").join(", ") : ""));
    }
  }

  // ---- 4. due dates
  {
    for (const d of DUE_TEXT) for (const src of d.pages) {
      const t = where(src);
      check("due quote|" + src + "|" + d.quote, t && t.includes(d.quote), src + " no longer says “" + d.quote + "”");
    }
    const p = await open("pre-filing-checklist/");
    const steps = await p.evaluate((xs) => xs.map(([id, biz]) => {
      const r = TB.fguide.list({ sal: "yes", biz: biz ? "yes" : "" }), m = String(r.text || "").match(/File by [^:\n]*/);
      return [id, m ? m[0] : "no “File by” step in: " + String(r.text || "").slice(0, 80)];
    }), list.map(([id, f]) => [id, bizAny(f)]));
    await p.close();
    for (const [id, title] of steps) {
      const due = DUE[ref[id].form];
      check("due|which-itr-form|" + id, ref[id].sub.includes("Due " + due), byId[id].name + ": which-itr-form says “" + ref[id].sub.slice(0, 60) + "”, ITR-" + ref[id].form + " is due " + due);
      check("due|pre-filing-checklist/|" + id, String(title).includes(due), byId[id].name + ": pre-filing-checklist's step is “" + title + "”, which-itr-form's ITR-" + ref[id].form + " is due " + due);
    }
  }

  // ---- 5. pages that name no form
  for (const rel of NO_FORM) {
    const h = pageHtml(rel);
    if (!h) { check("no form|" + rel, false, rel + " not found"); continue; }
    const body = flat(mainOf(h).replace(/<a [^>]*>[\s\S]*?<\/a>/g, " "));
    const scripts = [...h.matchAll(/<script[^>]+src="[^"]*\/t\/([\w-]+\.js)/g)].map((m) => m[1])
      .filter((s) => !/^(fguide-lib|itrg-|doc-form16)/.test(s) || rel === "form-16-reader/");
    const inJs = scripts.filter((s) => { const f = path.join(SRC, "static", "t", s); return fs.existsSync(f) && /ITR-[1-4]\b/.test(fs.readFileSync(f, "utf8")); });
    const hits = (body.match(/[^.]{0,60}ITR-[1-4][^.]{0,40}/g) || []);
    if (rel === "form-16-reader/") { check("no form|" + rel, !hits.length, rel + " names a form in its text: " + hits.slice(0, 2).join(" | ")); continue; }   // its script is checked live
    check("no form|" + rel, !hits.length && !inJs.length, rel + " now names a form (" + (hits.slice(0, 2).join(" | ") || "in " + inJs.join(", ")) + "): add its sentence to TEXT or its logic to LIVE");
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
      else console.log("FIXED? " + r.key.replace(/\|/g, " / ") + "\n     " + fx + "\n     It passes now: remove its FIXME entry in tests/itr_form_crosscheck.js.");
    } else if (!r.ok) { fails++; console.log("FAIL " + r.key.replace(/\|/g, " / ") + ": " + r.detail); }
  }
  Object.keys(FIXME).filter((k) => !seen.has(k)).forEach((k) => console.log("FIXME entry matches no check (remove it): " + k));
  if (process.argv.includes("-v")) {
    console.log("\nwhich-itr-form, by profile:");
    PROFILES.forEach((p) => console.log("  " + p.id.padEnd(10) + " ITR-" + ref[p.id].form + "  " + p.name));
    console.log("\nLive pages (— = can't be asked):");
    PROFILES.forEach((p) => console.log("  " + p.id.padEnd(10) + Object.keys(LIVE).map((rel) => rel.replace(/\/$/, "") + "=" + (live[rel][p.id] ? live[rel][p.id].forms.join("/") : "—")).join("  ")));
    console.log("\nSentences checked:\n  " + textRows.join("\n  "));
    console.log("\nBars no VERIFY.md row quotes (taken from which-itr-form's own table):\n  " + unquoted.join("\n  "));
  }
  console.log(`itr form cross-check: ${PROFILES.length} profiles, ${Object.keys(LIVE).length} live pages, ${TEXT.length} sentences, ${NO_FORM.length} pages naming no form; ` +
    `${results.length} checks, ${fails} failed, ${skipped} known disagreements skipped (FIXME above)`);
  process.exit(fails ? 1 : 0);
})();
