// Family pages agree with each other and with the main tax engine (static/tax.js), tax year 2026-27.
//   gift-tax-calculator              TB.calc: gifts from relatives and from others, gifts to a spouse or son's wife
//   child-income-clubbing-calculator TB.calc: a minor child's income added to a parent, the per-child exemption
//   couple-tax-planner               TB.calc: income from money a partner gave, moved to the partner who gave it
//   huf-tax-calculator               TB.calc: the HUF's own tax (no rebate) and the karta's tax on the same income
//   rent-to-parents-calculator       TB.calc: the parent's tax on rent (after property tax and the 30% deduction)
//   parents-tax-planner              TB.calc: money invested in a parent's name (not clubbed), TB.care.save
//   education-loan-80e-calculator    TB.calc: the yearly tax saved by the interest deduction
//   ask                              the curated answers (and break summaries) on gifts, clubbing, HUF and adult children
// The figures are read from the code, not typed in here: the gift threshold is TB.tax.L.giftFree, the per-child
// exemption is read out of static/t/fam-child.js (the number in "Math.min(clubbable, N * kids)"), the basic exemption
// and rebate limit come from TB.tax. Checks, for the same inputs:
//   - gifts: a gift from others of exactly the threshold is free and one rupee more makes the whole amount taxable, for
//     money, land and other property alike, in both regimes; gifts from relatives are exempt whatever the size; the
//     extra tax is the engine's; the Ask answer and the break summary state the same threshold and the same rule;
//     no page or page script on gifts makes ₹50,000 one limit for all kinds together (money, each house or plot
//     and other property each have their own, section 92(2)(m));
//   - minor child: the exemption is the per-child figure times the number of children (up to the income), old regime
//     only; the income goes to the parent who earns more; the extra tax is the engine's; Ask and the break agree;
//   - spouse: income from money given to a spouse costs the giver the same extra tax on the gift calculator and the
//     couple planner, and the son's wife is treated like the spouse;
//   - HUF: its tax is the engine's tax for the same income with no rebate (as a non-resident individual's, which
//     also gets none), and above the rebate zone the same as a resident individual's; the karta's extra tax is the
//     engine's; rent through the HUF and rent to a parent go through the same 30% deduction and cost the same tax;
//   - parents: a gift to a parent is exempt and not clubbed, the parent's extra tax is the engine's;
//   - education loan: each year's tax saved is TB.care.save on the same income and the same interest;
//   - blank and zero inputs on every page: no "NaN", "Infinity", "undefined" or "−₹0" in what the page shows.
// Known disagreements are reported as SKIP with a FIXME and don't fail the run (pattern of tests/regime_crosscheck.js);
// once fixed, the test says so and the FIXME entry should be removed.
//   node taxbachat/_src/tests/family_crosscheck.js      (build first; -v prints the figures)
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");

const SITE = path.join(__dirname, "..", "..");
const TODAY = new Date("2026-12-22T12:00:00+05:30");   // tax year 2026-27, whatever the real clock or TB_TODAY says

// Known disagreements: check key -> note. The check still runs; a pass prints "FIXED?" so the entry can go.
const FIXME = {};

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
  // The page's own calculation on its form as read with every number blank, with `o` on top. Returns r.n plus a few parts.
  const calc = async (rel, o) => (await open(rel)).evaluate(([o]) => {
    const F = document.getElementById("tf"), slug = F.getAttribute("data-tool");
    if (TB.T.setRows) TB.T.setRows({});
    F.querySelectorAll("input").forEach((e) => { if (e.type !== "checkbox" && e.type !== "radio" && e.id !== "kids") e.value = ""; });
    const v = TB.T.read(F);
    Object.keys(o).forEach((k) => { v[k] = o[k]; v._given[k] = true; });
    const r = TB.calc[slug](v) || {};
    return { empty: !!r.empty, n: r.n || {}, table: r.table ? r.table.rows.map((x) => x.cells || x) : null };
  }, [o]);
  // TB.tax.compute on a page, for a list of inputs.
  const eng = async (list) => (await open("income-tax-calculator/")).evaluate((list) => list.map((o) => TB.tax.compute(o).total), list);

  const results = [];   // {key, ok, detail}
  const check = (key, ok, detail) => results.push({ key, ok: !!ok, detail });
  const inr = (n) => (n < 0 ? "−" : "") + "₹" + Math.abs(Math.round(n)).toLocaleString("en-IN");
  const log = [];

  // ---- figures from the code
  const F = await (await open("income-tax-calculator/")).evaluate(() => ({
    L: TB.tax.L, basicNew: TB.tax.slabsFor("new")[0].to, reliefEnd: TB.tax.reliefEnd(TB.tax.YEAR)
  }));
  const LIM = F.L.giftFree;
  const childSrc = fs.readFileSync(path.join(SITE, "assets", "t", "fam-child.js"), "utf8");
  const mPer = /Math\.min\(clubbable,\s*(\d+)\s*\*\s*kids\)/.exec(childSrc);
  if (!mPer) throw new Error("can't find the per-child exemption in assets/t/fam-child.js: update this test");
  const PER_CHILD = +mPer[1];
  const giftSrc = fs.readFileSync(path.join(SITE, "assets", "t", "fam-gift.js"), "utf8");
  check("gift threshold from TB.tax.L|gift-tax-calculator", /LIM\s*=\s*TB\.tax\.L\.giftFree/.test(giftSrc), "fam-gift.js no longer takes its threshold from TB.tax.L.giftFree");
  log.push("Gift threshold " + inr(LIM) + ", per-child exemption " + inr(PER_CHILD) + ", new-regime basic exemption " + inr(F.basicNew) + ", rebate limit " + inr(F.L.rebateNew));

  // ---- 1. gifts
  const G = "gift-tax-calculator/", INC = 600000;
  for (const reg of ["new", "old"]) {
    const [b0] = await eng([{ regime: reg, other: INC }]);
    for (const [k, what] of [["m_oth", "money"], ["i_oth", "land or a house"], ["o_oth", "other property"]]) {
      const at = await calc(G, { inc: INC, regime: reg, [k]: LIM }), over = await calc(G, { inc: INC, regime: reg, [k]: LIM + 1 });
      check("gift at the threshold is free|" + what + "|" + reg, at.n.taxable === 0, what + " of " + inr(LIM) + " from a non-relative: taxable " + inr(at.n.taxable) + ", wanted ₹0");
      check("gift over the threshold is taxed in full|" + what + "|" + reg, over.n.taxable === LIM + 1, what + " of " + inr(LIM + 1) + ": taxable " + inr(over.n.taxable) + ", wanted the whole " + inr(LIM + 1));
      const [w] = await eng([{ regime: reg, other: INC + LIM + 1 }]);
      check("gift extra tax is the engine's|" + what + "|" + reg, over.n.extra === w - b0, "extra tax " + inr(over.n.extra) + ", engine " + inr(w - b0));
    }
    for (const [k, what] of [["m_rel", "money"], ["i_rel", "land or a house"], ["o_rel", "other property"]]) {
      const r = await calc(G, { inc: INC, regime: reg, [k]: 20 * LIM });
      check("gift from a relative is exempt|" + what + "|" + reg, r.n.taxable === 0 && r.n.exempt === 20 * LIM && r.n.extra === 0,
        what + " of " + inr(20 * LIM) + " from a relative: taxable " + inr(r.n.taxable) + ", exempt " + inr(r.n.exempt) + ", extra tax " + inr(r.n.extra));
    }
  }
  // several gifts of money from others in a year are one lot: 3 × 60% of the threshold is taxed in full
  {
    const each = Math.round(LIM * 0.6), r = await calc(G, { inc: INC, m_oth: 3 * each });
    check("money gifts in a year are added up|gift-tax-calculator", r.n.taxable === 3 * each, "3 gifts of " + inr(each) + ": taxable " + inr(r.n.taxable) + ", wanted " + inr(3 * each));
  }
  // money and other property under the line each, over it together: the calculator takes each kind on its own
  const split = Math.round(LIM * 0.6), mixed = await calc(G, { inc: INC, m_oth: split, o_oth: split });
  check("money and other property are separate lots|gift-tax-calculator", mixed.n.taxable === 0, inr(split) + " money + " + inr(split) + " jewellery: taxable " + inr(mixed.n.taxable));

  // Ask answers and break summaries
  const ask = await open("ask/");
  const AD = await ask.evaluate(() => {
    const d = JSON.parse(document.getElementById("tb-data").textContent), qa = {}, br = {};
    d.qa.forEach((q) => { qa[q.id] = q.a; });
    TB.ask.data.breaks.forEach((b) => { br[b.s] = { l: b.l, r: b.r }; });  // the break index is in ask-index.js; ask-core.js restores r
    const route = (q) => { const a = TB.ask.answer(q); return a && a.qa ? a.qa.id : null; };
    return { qa, br, routes: { gifts: route("Are gifts taxable?"), gifts2: route("gift tax rules"), clubbing: route("Does my spouse’s income get added to mine?"),
      clubbing2: route("clubbing of income minor child"), huf: route("What is an HUF and does it save tax?") } };
  });
  const money = (s) => [...String(s || "").matchAll(/₹([\d,]+)(?!\s*(?:lakh|crore))/g)].map((m) => +m[1].replace(/,/g, ""));
  for (const [where, txt] of [["ask answer gifts", AD.qa.gifts], ["break gifts-from-relatives", (AD.br["gifts-from-relatives"] || {}).l]]) {
    check("gift threshold stated|" + where, money(txt).includes(LIM), where + " says " + JSON.stringify(money(txt).map(inr)) + ", code has " + inr(LIM) + ": “" + txt + "”");
    check("relatives exempt whatever the amount|" + where, /relative/.test(txt) && /whatever the amount/.test(txt), "“" + txt + "”");
    // "in total" makes the line one for all kinds of gift together; the calculator has one per kind
    const askTaxable = /in total/.test(txt) ? (2 * split > LIM ? 2 * split : 0) : 0;
    check("gift threshold per kind|" + where.replace(/^ask answer gifts$/, "ask").replace(/^(break .*)$/, "$1") + " vs gift-tax-calculator", askTaxable === mixed.n.taxable,
      inr(split) + " of money and " + inr(split) + " of jewellery from friends: the text (“in total”) makes " + inr(askTaxable) + " taxable, the calculator " + inr(mixed.n.taxable));
  }
  check("whole amount taxed over the line|ask answer gifts", /whole amount/.test(AD.qa.gifts), "the answer should say the whole amount is taxed: “" + AD.qa.gifts + "”");
  // Every page and page script: no sentence on gifts may make the ₹50,000 one limit for all kinds together
  // (section 92(2)(m): money, each house or plot, and other property each have their own). A sentence that names
  // money, or says "each"/"own", is about one kind.
  {
    const bad = [], one = /in total|a total of|total(?:s)? ₹50,000|altogether|combined/i;
    const scan = (file, txt) => {
      txt.replace(/<[^>]+>/g, " ").split(/(?<=[.;?!])\s+/).forEach((s) => {
        if (/gift/i.test(s) && /₹50,000|LIM/.test(s) && one.test(s) && !/money|cash|\beach\b|\bown\b|crypto/i.test(s)) bad.push(file + ": “" + s.trim().slice(0, 160) + "”");
      });
    };
    for (const d of fs.readdirSync(SITE)) {
      const f = path.join(SITE, d, "index.html");
      if (fs.existsSync(f)) scan(d + "/", fs.readFileSync(f, "utf8"));
    }
    const T = path.join(__dirname, "..", "static", "t");
    for (const f of fs.readdirSync(T)) if (f.endsWith(".js")) scan("t/" + f, fs.readFileSync(path.join(T, f), "utf8"));
    check("no single ₹50,000 limit for all gifts together|site", bad.length === 0, bad.slice(0, 8).join("\n      "));
  }
  check("Ask routes gift questions to the gifts answer|ask",AD.routes.gifts === "gifts" && AD.routes.gifts2 === "gifts", "routed to " + AD.routes.gifts + " and " + AD.routes.gifts2);
  {
    const t = (AD.br["gifts-to-adult-children"] || {}).l || "", m = money(t);
    const lakh = [...t.matchAll(/₹([\d.]+) lakh/g)].map((x) => +x[1] * 1e5);
    check("adult child's own basic exemption and rebate|break gifts-to-adult-children", lakh.includes(F.basicNew) && lakh.includes(F.L.rebateNew),
      "summary names " + JSON.stringify(lakh.concat(m).map(inr)) + "; the engine's basic exemption is " + inr(F.basicNew) + " and the rebate limit " + inr(F.L.rebateNew));
  }

  // ---- 2. minor child
  const C = "child-income-clubbing-calculator/", P1 = 1000000;
  {
    const base1 = { p1inc: P1, p2inc: 0, whose: "auto", p1reg: "old", p2reg: "old", kids: 1, c_int: 50000 };
    const r1 = await calc(C, base1), r2 = await calc(C, Object.assign({}, base1, { kids: 2 })), r3 = await calc(C, Object.assign({}, base1, { kids: 2, c_int: PER_CHILD + 500 }));
    const rn = await calc(C, Object.assign({}, base1, { p1reg: "new" }));
    check("per-child exemption, one child|" + C, r1.n.exempt === PER_CHILD && r1.n.clubbed === 50000 - PER_CHILD, "exempt " + inr(r1.n.exempt) + ", clubbed " + inr(r1.n.clubbed) + "; wanted " + inr(PER_CHILD) + " and " + inr(50000 - PER_CHILD));
    check("per-child exemption, two children|" + C, r2.n.exempt === 2 * PER_CHILD, "exempt " + inr(r2.n.exempt) + ", wanted " + inr(2 * PER_CHILD));
    check("exemption no more than the income|" + C, r3.n.exempt === PER_CHILD + 500 && r3.n.clubbed === 0, "income " + inr(PER_CHILD + 500) + ", two children: exempt " + inr(r3.n.exempt) + ", clubbed " + inr(r3.n.clubbed));
    check("no exemption in the new regime|" + C, rn.n.exempt === 0 && rn.n.clubbed === 50000, "new regime: exempt " + inr(rn.n.exempt) + ", clubbed " + inr(rn.n.clubbed));
    const [o0, o1, n0, n1, own] = await eng([{ regime: "old", other: P1 }, { regime: "old", other: P1 + 50000 - PER_CHILD },
      { regime: "new", other: P1 }, { regime: "new", other: P1 + 50000 }, { regime: "new", other: 50000 }]);
    check("child's clubbed income costs the engine's tax, old regime|" + C, r1.n.extra === o1 - o0, "extra " + inr(r1.n.extra) + ", engine " + inr(o1 - o0));
    check("child's clubbed income costs the engine's tax, new regime|" + C, rn.n.extra === n1 - n0, "extra " + inr(rn.n.extra) + ", engine " + inr(n1 - n0));
    check("at 18 the child's own tax is the engine's|" + C, r1.n.childTax === own, "child's own tax " + inr(r1.n.childTax) + ", engine " + inr(own));
    const hi = await calc(C, Object.assign({}, base1, { p1inc: 300000, p2inc: 900000 })), eq = await calc(C, Object.assign({}, base1, { p2inc: P1 }));
    check("goes to the parent who earns more|" + C, hi.n.parent === "p2" && r1.n.parent === "p1" && eq.n.parent === "p1", "picked " + hi.n.parent + " (₹3 lakh vs ₹9 lakh), " + r1.n.parent + " (₹10 lakh vs ₹0), " + eq.n.parent + " (equal)");
    const ad = await calc(C, Object.assign({}, base1, { adult: true })), ds = await calc(C, Object.assign({}, base1, { disab: true }));
    check("nothing clubbed at 18 or with a disability|" + C, ad.n.clubbed === 0 && ad.n.extra === 0 && ds.n.clubbed === 0 && ds.n.extra === 0, "adult: clubbed " + inr(ad.n.clubbed) + "; disability: clubbed " + inr(ds.n.clubbed));
    log.push("Child ₹50,000 interest, parent ₹10 lakh old regime: exempt " + inr(r1.n.exempt) + ", clubbed " + inr(r1.n.clubbed) + ", extra tax " + inr(r1.n.extra) + "; new regime extra " + inr(rn.n.extra));
  }
  for (const [where, txt, reg] of [["ask answer clubbing", AD.qa.clubbing, null], ["break minor-child-income-1500", (AD.br["minor-child-income-1500"] || {}).l, (AD.br["minor-child-income-1500"] || {}).r]]) {
    check("per-child exemption stated|" + where, money(txt).includes(PER_CHILD) && /each child|per child/.test(txt), where + " says " + JSON.stringify(money(txt).map(inr)) + ", fam-child.js has " + inr(PER_CHILD) + " per child: “" + txt + "”");
    check("old regime only and the parent who earns more|" + where, /old regime/.test(txt) && /earns more/.test(txt) && (reg == null || reg === "old"), "“" + txt + "” (regime tag " + reg + ")");
  }
  check("Ask routes clubbing questions to the clubbing answer|ask", AD.routes.clubbing === "clubbing" && AD.routes.clubbing2 === "clubbing", "routed to " + AD.routes.clubbing + " and " + AD.routes.clubbing2);

  // ---- 3. spouse (and son's wife): gift calculator vs couple planner
  for (const [X, GV, RATE] of [[1150000, 1000000, 8], [1500000, 2500000, 7.5], [300000, 500000, 6]]) {
    const clubbed = GV * RATE / 100;
    const g = await calc(G, { inc: X, regime: "new", g_sp: GV, g_sprate: RATE }), d = await calc(G, { inc: X, regime: "new", g_dil: GV, g_dilrate: RATE });
    const c0 = await calc("couple-tax-planner/", { a_oth: X, b_oth: clubbed, b_gift: 0 }), c1 = await calc("couple-tax-planner/", { a_oth: X, b_oth: clubbed, b_gift: clubbed });
    const [e0, e1] = await eng([{ regime: "new", other: X }, { regime: "new", other: X + clubbed }]);
    const cx = c1.n.afterA - c0.n.afterA;
    check("spouse clubbing, gift calc vs couple planner|" + inr(X) + " + " + inr(clubbed), g.n.clubbed === clubbed && g.n.clubTax === cx,
      "gift calc: " + inr(g.n.clubbed) + " clubbed, " + inr(g.n.clubTax) + " extra; couple planner: " + inr(c1.n.clubA) + " moved, " + inr(cx) + " extra");
    check("spouse clubbing is the engine's tax|" + inr(X) + " + " + inr(clubbed), g.n.clubTax === e1 - e0, "gift calc " + inr(g.n.clubTax) + ", engine " + inr(e1 - e0));
    check("son's wife clubbed like a spouse|" + inr(X) + " + " + inr(clubbed), d.n.clubbed === g.n.clubbed && d.n.clubTax === g.n.clubTax, "son's wife " + inr(d.n.clubTax) + ", spouse " + inr(g.n.clubTax));
    check("couple planner moves the gift income back|" + inr(X) + " + " + inr(clubbed), c1.n.clubA === clubbed && c1.n.afterB === 0,
      "moved " + inr(c1.n.clubA) + "; partner's tax " + inr(c0.n.afterB) + " → " + inr(c1.n.afterB));
    log.push("Spouse: " + inr(X) + " income, " + inr(clubbed) + " clubbed: gift calc +" + inr(g.n.clubTax) + ", couple planner +" + inr(cx));
  }
  check("spouse clubbing stated|ask answer clubbing", /gift your spouse is taxed as yours/.test(AD.qa.clubbing), "“" + AD.qa.clubbing + "”");

  // ---- 4. HUF vs the engine
  const H = "huf-tax-calculator/";
  const hufPts = [F.basicNew, F.basicNew + 100000, F.L.rebateNew, F.L.rebateNew + 25000, Math.ceil((F.reliefEnd + 1) / 100000) * 100000 + 100000, 6000000, 12000000];
  const htab = [];
  for (const X of hufPts) {
    const h = await calc(H, { oth: X, c80: F.L.c80, k_inc: 1000000, k_reg: "new", src: "own" });
    const [nr, no, res, k0, k1] = await eng([{ regime: "new", other: X, resident: false }, { regime: "old", other: X, ded: F.L.c80, resident: false },
      { regime: "new", other: X }, { regime: "new", other: 1000000 }, { regime: "new", other: 1000000 + X }]);
    check("HUF new-regime tax is the engine's without the rebate|" + inr(X), h.n.hufNew === nr, "HUF " + inr(h.n.hufNew) + ", engine (no rebate) " + inr(nr));
    check("HUF old-regime tax with 80C is the engine's without the rebate|" + inr(X), h.n.hufOld === no, "HUF " + inr(h.n.hufOld) + ", engine (no rebate) " + inr(no));
    if (X > F.reliefEnd) check("HUF above the rebate zone pays what an individual pays|" + inr(X), h.n.hufNew === res, "HUF " + inr(h.n.hufNew) + ", resident individual " + inr(res));
    if (X > F.basicNew && X <= F.L.rebateNew) check("HUF gets no rebate|" + inr(X), h.n.hufNew > 0 && res === 0, "HUF " + inr(h.n.hufNew) + ", individual " + inr(res));
    check("karta's extra tax is the engine's|" + inr(X), h.n.karta === k1 - k0, "karta " + inr(h.n.karta) + ", engine " + inr(k1 - k0));
    htab.push(inr(X) + ": HUF new " + inr(h.n.hufNew) + " old " + inr(h.n.hufOld) + ", individual " + inr(res) + ", karta +" + inr(h.n.karta));
  }
  {
    const m = await calc(H, { oth: 500000, k_inc: 1000000, k_reg: "new", src: "member" });
    check("member's own property stays the member's|" + H, m.n.huf === 0 && m.n.saving === 0 && m.n.karta > 0, "HUF pays " + inr(m.n.huf) + ", saving " + inr(m.n.saving) + ", member's tax " + inr(m.n.karta));
  }
  check("HUF has no rebate|ask answer huf", /can.t take the (section 156 \(old 87A\)|87A) rebate|no rebate/.test(AD.qa.huf) && AD.routes.huf === "huf", "routed to " + AD.routes.huf + ": “" + AD.qa.huf + "”");
  // rent through the HUF vs rent to a parent: same rent, same property tax, same other income, new regime
  for (const [RENT, PT, OTH] of [[300000, 20000, 1000000], [600000, 0, 1400000], [240000, 12000, 200000]]) {
    const h = await calc(H, { rent: RENT, munic: PT, k_inc: OTH, k_reg: "new", src: "own" });
    const rp = await calc("rent-to-parents-calculator/", { basic: 600000, da: 0, hra: 300000, salary: 1200000, rent: RENT, ptax: PT, ppen: 0, pint: OTH, pded: 0, ded: 0, other: 0, age: 30, page: "0", city: "metro" });
    const hp = (RENT - PT) * 0.7, [e0, e1] = await eng([{ regime: "new", other: OTH }, { regime: "new", other: OTH, hp }]);
    check("rent after the 30% deduction, HUF vs rent to parents|" + inr(RENT), rp.n.hp === hp && h.n.income === Math.round(hp), "rent to parents " + inr(rp.n.hp) + ", HUF " + inr(h.n.income) + ", wanted " + inr(hp));
    check("tax on the rent, HUF karta vs parent|" + inr(RENT) + " on " + inr(OTH), h.n.karta === rp.n.extra && rp.n.extra === e1 - e0,
      "karta +" + inr(h.n.karta) + ", parent +" + inr(rp.n.extra) + ", engine +" + inr(e1 - e0));
  }

  // ---- 5. parents: money invested in a parent's name
  for (const [SAL, GIFT, RATE, PAGE, PINT] of [[1800000, 1000000, 7, "60", 100000], [1200000, 500000, 8, "0", 300000], [3000000, 2000000, 7.5, "80", 0]]) {
    const r = await calc("parents-tax-planner/", { salary: SAL, other: 0, ded: 0, age: 40, ppen: 0, pint: PINT, gift: GIFT, rate: RATE, page: PAGE });
    const pg = await calc(G, { inc: PINT, m_rel: GIFT });
    const intr = GIFT * RATE / 100, age = +PAGE;
    const both = async (o, dOld) => Math.min(...(await eng([Object.assign({ regime: "new" }, o), Object.assign({ regime: "old", dedOld: dOld }, o)])));
    const p0 = await both({ salary: 0, other: PINT, age }, age >= 60 ? Math.min(F.L.ttb, PINT) : 0), p1 = await both({ salary: 0, other: PINT + intr, age }, age >= 60 ? Math.min(F.L.ttb, PINT + intr) : 0);
    const y0 = await both({ salary: SAL, other: intr, age: 40 }, 0), y1 = await both({ salary: SAL, other: 0, age: 40 }, 0);
    check("gift to a parent is exempt for the parent|" + inr(GIFT), pg.n.taxable === 0 && pg.n.exempt === GIFT, "gift calc: taxable " + inr(pg.n.taxable) + ", exempt " + inr(pg.n.exempt));
    check("parent's extra tax on the interest is the engine's|" + inr(GIFT) + " at " + RATE + "%, parent " + PAGE, r.n.pExtra === p1 - p0, "planner " + inr(r.n.pExtra) + ", engine " + inr(p1 - p0));
    check("gift to a parent is not clubbed|" + inr(GIFT) + " at " + RATE + "%", r.n.gift === (y0 - y1) - (p1 - p0), "planner saving " + inr(r.n.gift) + ", wanted your " + inr(y0 - y1) + " less the parent's " + inr(p1 - p0));
  }

  // ---- 6. education loan: each year's saving is TB.care.save on the same income and interest
  for (const [LOAN, RATE, YRS, INC, AGE, SMON] of [[1000000, 10, 10, 1200000, 45, 0], [2500000, 9.5, 12, 2500000, 62, 6], [400000, 11, 5, 600000, 82, 3]]) {
    const r = await calc("education-loan-80e-calculator/", { loan: LOAN, rate: RATE, years: YRS, sfy: "2026", smon: String(SMON), inc: INC, age: AGE });
    // the same schedule worked out here: month by month, grouped by tax year
    const mr = RATE / 1200, n = YRS * 12, emi = LOAN * mr / (1 - Math.pow(1 + mr, -n)), ints = [];
    let bal = LOAN;
    for (let i = 0; i < n; i++) { const k = Math.floor((SMON + i) / 12), it = bal * mr; ints[k] = (ints[k] || 0) + it; bal -= i === n - 1 ? bal : emi - it; }
    const want = await (await open("parents-tax-planner/")).evaluate(([ints, INC, AGE]) => ints.map((d, i) => i < 8 ? TB.care.save(INC, d, AGE).saved : 0), [ints, INC, AGE]);
    const got = (r.table || []).map((c) => c[6]);
    const diff = want.map((w, i) => w !== got[i] ? (2026 + i) + ": " + inr(got[i]) + " vs " + inr(w) : null).filter(Boolean);
    check("80E yearly saving is TB.care.save|" + inr(LOAN) + " at " + RATE + "%, income " + inr(INC) + ", age " + AGE, got.length === ints.length && !diff.length,
      got.length + " years on the page, " + ints.length + " worked out; differs " + diff.slice(0, 3).join("; "));
    check("80E deduction for eight years at most|" + inr(LOAN) + " " + YRS + " years", r.n.yrs === Math.min(8, ints.length), r.n.yrs + " years, wanted " + Math.min(8, ints.length));
    log.push("80E " + inr(LOAN) + " at " + RATE + "% for " + YRS + " years, income " + inr(INC) + ": saved " + inr(r.n.saved) + " over " + r.n.yrs + " years");
  }
  check("80E is old regime only|break education-loan-interest-80e", (AD.br["education-loan-interest-80e"] || {}).r === "old", "regime tag " + (AD.br["education-loan-interest-80e"] || {}).r);

  // ---- 7. blank and zero inputs: nothing broken on the page
  for (const p of Object.values(pages)) await p.close();
  for (const k of Object.keys(pages)) delete pages[k];
  const ZERO = (ids) => Object.fromEntries(ids.map((i) => [i, "0"]));
  const BLANK = [
    ["gift-tax-calculator/", {}], ["gift-tax-calculator/", ZERO(["inc", "m_rel", "m_oth", "i_rel", "i_oth", "i_cons", "i_sdv", "o_rel", "o_oth", "o_cons", "o_fmv", "g_sp", "g_sprate", "g_dil", "g_dilrate"])],
    ["gift-tax-calculator/", { m_rel: "100000" }], ["gift-tax-calculator/", { g_sp: "500000", g_sprate: "0" }], ["gift-tax-calculator/", { i_sdv: "4000000", i_cons: "4000000", inc: "0" }],
    ["child-income-clubbing-calculator/", { kids: "" }], ["child-income-clubbing-calculator/", ZERO(["p1inc", "p2inc", "kids", "c_int", "c_div", "c_stcg", "c_ltcg", "c_work", "c_exempt"])],
    ["child-income-clubbing-calculator/", { c_int: "1000", kids: "0" }], ["child-income-clubbing-calculator/", { c_exempt: "50000" }],
    ["couple-tax-planner/", {}], ["couple-tax-planner/", ZERO(["a_sal", "a_oth", "a_gift", "b_sal", "b_oth", "b_gift", "rent", "hl_int", "hl_prin", "hl_sa"])],
    ["couple-tax-planner/", { a_sal: "1200000", b_gift: "50000" }],
    ["huf-tax-calculator/", {}], ["huf-tax-calculator/", ZERO(["rent", "munic", "hli", "oth", "div", "c80", "d80", "k_inc"])], ["huf-tax-calculator/", { hli: "200000", oth: "0", rent: "0", div: "1" }],
    ["huf-tax-calculator/", { oth: "300000", src: "member" }],
    ["rent-to-parents-calculator/", {}], ["rent-to-parents-calculator/", ZERO(["basic", "da", "hra", "salary", "rent", "ptax", "ppen", "pint", "pded", "ded", "other", "age"])],
    ["rent-to-parents-calculator/", { basic: "600000", hra: "300000", salary: "1200000", rent: "50000" }],
    ["parents-tax-planner/", {}], ["parents-tax-planner/", ZERO(["salary", "other", "ded", "age", "ppen", "pint", "pprem", "pbills", "ddb", "gift", "rate"])],
    ["parents-tax-planner/", { salary: "1000000", gift: "500000", rate: "0" }], ["parents-tax-planner/", { salary: "1000000", gift: "0", rate: "7" }],
    ["education-loan-80e-calculator/", {}], ["education-loan-80e-calculator/", ZERO(["loan", "rate", "years", "inc", "age"])],
    ["education-loan-80e-calculator/", { loan: "500000", rate: "0", years: "5" }], ["education-loan-80e-calculator/", { loan: "500000", rate: "10", years: "5", inc: "0" }]
  ];
  const showBad = (txt) => [/NaN/, /Infinity/, /undefined/, /[−-]₹\s?0(?![\d.,])/, /₹\s?-/].map((re) => { const m = re.exec(txt); return m ? txt.slice(Math.max(0, m.index - 60), m.index + 20).replace(/\s+/g, " ") : null; }).filter(Boolean);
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
        e.value = String(x);
        e.dispatchEvent(new Event(e.tagName === "SELECT" ? "change" : "input", { bubbles: true }));
      }
      await new Promise((ok) => setTimeout(ok, 250));
      const out = document.getElementById("tout") || document.querySelector("main");
      return out ? out.innerText : "";
    }, vals);
    await p.close();
    const bad = showBad(txt);
    check("no NaN, Infinity, undefined or −₹0|" + rel.replace(/\/$/, "") + "|" + (Object.keys(vals).length ? JSON.stringify(vals) : "all blank"), !bad.length, "… " + bad.join(" | ") + " …");
  }
  // Ask: family questions with zero amounts in them
  {
    const p = await ctx.newPage();
    p.on("pageerror", (e) => errs.push("ask/: " + e.message));
    await p.goto(base + "ask/", { waitUntil: "load" });
    await p.waitForTimeout(150);
    for (const q of ["gift tax on ₹0 from a friend", "is a gift of 0 rupees from my uncle taxable", "minor child income 0 clubbing", "huf tax on 0 income", "my wife earns 0, clubbing of 0 gift"]) {
      const txt = await p.evaluate(async (q) => {
        const i = document.getElementById("ask-q"), f = document.getElementById("ask-form");
        i.value = q; f.requestSubmit();
        await new Promise((ok) => setTimeout(ok, 250));
        return (document.getElementById("ask-log") || document.querySelector("main")).innerText;
      }, q);
      const bad = showBad(txt);
      check("no NaN, Infinity, undefined or −₹0|ask|" + q, !bad.length, "… " + bad.join(" | ") + " …");
    }
    await p.close();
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
      else console.log("FIXED? " + r.key.replace(/\|/g, " / ") + "\n     " + fx + "\n     It passes now: remove its FIXME entry in tests/family_crosscheck.js.");
    } else if (!r.ok) { fails++; console.log("FAIL " + r.key.replace(/\|/g, " / ") + ": " + r.detail); }
  }
  Object.keys(FIXME).filter((k) => !seen.has(k)).forEach((k) => console.log("FIXME entry matches no check (remove it): " + k));
  if (process.argv.includes("-v")) console.log("\n" + log.join("\n") + "\n\nHUF vs individual:\n  " + htab.join("\n  ") + "\n");
  console.log(`family cross-check: 7 pages + Ask; ${results.length} checks, ${fails} failed, ${skipped} known-bug checks skipped (FIXME above)`);
  process.exit(fails ? 1 : 0);
})();
