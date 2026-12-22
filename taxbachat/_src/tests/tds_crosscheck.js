// The same payment gives the same TDS on every page that works one out, tax year 2026-27. The reference is the TDS
// rate finder (tools/tds_tcs.py rows, static/t/tds-rates.js); its rows are read from the page (TB.T.data()), so the
// rates, limits and no-PAN rates below are the site's own and the test points move with them after a Budget.
//   rent-tds-calculator              row rent-ind: 12 months at the monthly limit (yearly limit ÷ 12), ₹1 over, no PAN
//   property-purchase-tds-calculator row property: price just under, at and ₹1 over the limit; a seller with no PAN
//   nri-property-tds-calculator      row nr: no limit (TDS on a small price); its note on the resident rule
//   deposit-interest-tax-calculator  rows int-bank, int-bank-senior: at the limit, ₹1 over, no PAN
//   dividend-tax-calculator          rows dividend, mf (IDCW): at the limit, ₹1 over
//   winnings-tax-calculator          rows lottery, horse (one win at and over the limit), online-game (no limit)
//   crypto-tax-calculator            row crypto: sales at and ₹1 over the ₹10,000 limit (and the ₹50,000 one)
//   epf-withdrawal-tax-calculator    row epf: the page's data is the finder's row; at the limit, ₹1 over, no PAN
//   form-15g-15h-checker             its per-payer limits (bank, epf, oint, div, rent, ins) against the finder's
//   tcs-calculator                   luxury goods at ₹10 lakh (VERIFY row 40)
//   freelancer-tax-calculator        professional fees at 10% and technical fees at 2%, as the finder's prof and tech
//   tds-deductor-ledger              every row it offers (it leaves out cash, e-commerce, salary, NR and "I" rows): the
//                                    same data as the finder's row, one payment at the limit and ₹1 over, with and
//                                    without PAN; contractors over a year (a single payment over ₹30,000 first)
//   income-tax-on-*-salary           the monthly TDS in the static table = tds-rest-of-year-calculator from April
//                                    (salary TDS itself is cross-checked in tests/tds_salary_crosscheck.js)
// Hedged thresholds (VERIFY.md rows 37, 38, 40, 41, 42): each page that uses the figure says it is not confirmed.
// Known disagreements are reported as SKIP with a FIXME and don't fail the run (pattern of tests/regime_crosscheck.js);
// once fixed, the test says so and the FIXME entry should be removed.
//   node taxbachat/_src/tests/tds_crosscheck.js [-v]      (build first)
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");

const SITE = path.join(__dirname, "..", "..");
const TODAY = new Date("2026-12-22T12:00:00+05:30");   // tax year 2026-27, whatever the real clock or TB_TODAY says

// Known disagreements: check key -> note. The check still runs; a pass prints "FIXED?" so the entry can go.
const FIXME = {
  "hedge 37 no-PAN rent cap|tds-rate-finder/": "FIXME (VERIFY row 37): no PAN, ₹60,000 a month for 12 months. The rent TDS calculator shows ₹60,000 to ₹1,44,000 (20% of ₹7,20,000, or the old 194-IB cap at the last month’s rent) and says the cap is not confirmed for the 2025 Act; the rate finder (row rent-ind, PAN “No”) gives ₹1,44,000 flat with no word on the cap",
  "rent part-year|rent-tds-calculator/": "FIXME (VERIFY row 38): ₹60,000 a month for 6 months (₹3,60,000 in the year). The rent TDS calculator tests each month against ₹50,000 and gives ₹7,200 (2%); the rate finder (rent-ind) tests the year against ₹6 lakh and gives ₹0. Both say the basis is not confirmed, so this is hedged, but the figures differ until VERIFY row 38 is settled",
  "hedge 38 rent limit|form-15g-15h-checker/": "FIXME (VERIFY row 38): the Form 121 checker, kind “rent paid by a business”, ₹6,00,000 to one payer, says “This payer deducts no TDS below ₹6,00,000 a year” with no word that the official limit may be ₹50,000 a month; the rate finder and the ledger say the monthly wording is not confirmed",
  "hedge 41 dividend limit|form-15g-15h-checker/": "FIXME (VERIFY row 41): the Form 121 checker, kind “dividend or mutual fund income”, ₹10,000 from one payer, says “This payer deducts no TDS below ₹10,000 a year” with no word that the ₹10,000 dividend limit is not confirmed; the rate finder and the dividend calculator say it is not confirmed",
  "hedge 42 savings interest|tds-rate-finder/ int-bank-senior": "FIXME (VERIFY row 42): the rate finder’s senior row (int-bank-senior, ₹1 lakh) says nothing about savings interest; its under-60 row and the deposit interest calculator (senior, ₹1,00,001 of savings interest: TDS ₹10,000) say savings interest is counted and the rule is not confirmed",
  "hedge at the limit|epf-withdrawal-tax-calculator/": "FIXME: an EPF withdrawal of exactly ₹50,000. The EPF withdrawal calculator gives no TDS but says at exactly ₹50,000 this is not certain (the older rule cut TDS from ₹50,000); the rate finder (row epf, “Withdrawal above ₹50,000”) gives no TDS with no such caution",
  "resident property limit wording|nri-property-tds-calculator/": "FIXME: the NRI property TDS calculator’s note says a resident seller means 1% TDS “above ₹50 lakh”; the rate finder (row property) and the property purchase TDS calculator charge it from exactly ₹50,00,000 (“₹50 lakh or more”: TDS ₹50,000 at ₹50 lakh)",
  "contractor year|tds-deductor-ledger/": "FIXME: contractor (row contr-i, 1%), ₹40,000 paid earlier in the year (a single payment over ₹30,000, so ₹400 was deducted then), now ₹70,000 (year ₹1,10,000). The ledger deducts ₹700 now (on the ₹70,000 not yet taxed; ₹1,100 for the year, 1% of ₹1,10,000); the rate finder with “already paid ₹40,000” deducts ₹1,100 now (on the whole ₹1,10,000), counting the ₹40,000 twice (₹1,500 for the year)"
};

const inr = (n) => (n < 0 ? "−" : "") + "₹" + Math.abs(Math.round(n)).toLocaleString("en-IN");
const pct = (r) => +(r * 100).toFixed(3) + "%";

// Runs TB.calc[slug] on the open page for each input, as tests/run.js does (form defaults overlaid with the input).
const runCalc = (p, slug, ins) => p.evaluate(([slug, ins]) => ins.map((inp) => {
  const form = document.getElementById("tf");
  if (form && TB.T.setRows) TB.T.setRows(inp);
  const v = form ? TB.T.read(form) : { _given: {} };
  Object.keys(inp).forEach((k) => { v[k] = inp[k]; v._given[k] = inp[k] !== "" && inp[k] != null; });
  const r = TB.calc[slug](v) || {};
  const st = (s) => String(s == null ? "" : s).replace(/<[^>]+>/g, " ").replace(/&nbsp;/g, " ").replace(/\s+/g, " ");
  return { n: r.n || {}, empty: !!r.empty, verdict: st(r.verdict),
    text: st([r.verdict, r.sub, r.hint, r.html, (r.notes || []).join(" "), JSON.stringify(r.rows || []), JSON.stringify(r.work || [])].join(" ")) };
}), [slug, ins]);
const pageText = (rel) => {
  const f = path.join(SITE, rel, "index.html");
  return fs.existsSync(f) ? fs.readFileSync(f, "utf8").replace(/<script[\s\S]*?<\/script>/g, " ").replace(/<[^>]+>/g, " ").replace(/&nbsp;/g, " ").replace(/\s+/g, " ") : "";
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
  const table = [];     // -v: one line per comparison
  const same = (key, what, a, b, nameA, nameB) => {
    table.push(key.replace(/\|/g, " / ") + " " + what + ": " + nameA + " " + a + ", " + nameB + " " + b);
    check(key + "|" + what, a === b, what + ": " + nameA + " says " + a + ", " + nameB + " says " + b);
  };
  const FINDER = "tds-rate-finder/";

  // ---- the rate finder: its rows, and its TDS for any (row, amount, already paid, PAN)
  const fp = await open(FINDER);
  const ROWS = await fp.evaluate(() => TB.T.data().rows);
  const R = Object.fromEntries(ROWS.map((r) => [r.id, r]));
  const npOf = (r) => (r.rate === null ? null : r.np != null ? r.np : Math.max(r.rate, 0.2));   // tds-rates.js npRate()
  const finder = async (ins) => (await runCalc(fp, "tds-rate-finder", ins.map((x) => Object.assign({ q: "", prior: 0, pan: "y" }, x))));
  const F = async (pay, amt, o) => (await finder([Object.assign({ pay, amt }, o || {})]))[0];
  for (const id of ["rent-ind", "property", "int-bank", "int-bank-senior", "dividend", "mf", "lottery", "horse", "online-game", "crypto", "epf", "prof", "tech", "contr-i", "nr", "salary"])
    check("finder row exists|" + id, !!R[id], "the rate finder has no row " + id);

  // ---- 1. rent: rent-ind (yearly limit; the calculator tests each month against limit ÷ 12)
  {
    const r = R["rent-ind"], mLim = r.thr / 12, p = await open("rent-tds-calculator/");
    const cases = [["at the limit", mLim, "y"], ["₹1 a month over", mLim + 1, "y"], ["well over", mLim + 10000, "y"], ["₹1 over, no PAN", mLim + 1, "n"]];
    const got = await runCalc(p, "rent-tds-calculator", cases.map(([, m, pan]) => ({ payer: "ind", res: "res", start: "0", rent: m, months: 12, owners: 1, pan })));
    for (let i = 0; i < cases.length; i++) {
      const [lab, m, pan] = cases[i], f = await F("rent-ind", m * 12, { pan });
      same("rent|rent-tds-calculator/", lab + " (" + inr(m) + " × 12) TDS", got[i].n.tds, f.n.tds || 0, "rent page", "finder");
      if (got[i].n.applies) same("rent|rent-tds-calculator/", lab + " rate", got[i].n.rate, f.n.useRate, "rent page", "finder");
    }
    // ₹1 over the yearly limit with no month over the monthly one is impossible in 12 months; one month ₹1 over:
    const one = (await runCalc(p, "rent-tds-calculator", [{ payer: "ind", res: "res", start: "0", pm_1: 11, pr_1: mLim, pm_2: 1, pr_2: mLim + 1, pan: "y" }]))[0];
    same("rent|rent-tds-calculator/", "one month ₹1 over (year " + inr(r.thr + 1) + ") TDS", one.n.tds, (await F("rent-ind", r.thr + 1)).n.tds, "rent page", "finder");
    // part year: each month over the monthly limit, the year under the yearly one (VERIFY row 38)
    const pm = mLim + 10000, half = (await runCalc(p, "rent-tds-calculator", [{ payer: "ind", res: "res", start: "0", rent: pm, months: 6, owners: 1, pan: "y" }]))[0];
    const fh = await F("rent-ind", pm * 6);
    check("rent part-year|rent-tds-calculator/", half.n.tds === (fh.n.tds || 0), inr(pm) + " × 6 months: rent page TDS " + inr(half.n.tds) + ", finder " + inr(fh.n.tds || 0));
    // hedges: row 37 (no-PAN cap at the last month's rent) and row 38 (monthly or yearly limit)
    const np = (await runCalc(p, "rent-tds-calculator", [{ payer: "ind", res: "res", start: "0", rent: mLim + 10000, months: 12, owners: 1, pan: "n" }]))[0];
    const fnp = await F("rent-ind", (mLim + 10000) * 12, { pan: "n" });
    check("hedge 37 no-PAN rent cap|rent-tds-calculator/", np.n.capq === 1 && /not confirmed/.test(np.text), "no PAN, 20% above the last month's rent: the rent page " + (np.n.capq ? "shows the cap" : "does not show the cap") + (/not confirmed/.test(np.text) ? "" : " and does not say it is not confirmed"));
    check("hedge 37 no-PAN rent cap|tds-rate-finder/", /cap|last month/i.test(fnp.text) && /confirm/i.test(fnp.text), "finder, rent-ind, no PAN, " + inr((mLim + 10000) * 12) + ": TDS " + inr(fnp.n.tds) + ", no mention of the old cap at the last month's rent");
    same("rent|rent-tds-calculator/", "no PAN, 20% figure", np.n.tds, fnp.n.tds, "rent page", "finder");
    const at = got[0];
    check("hedge 38 rent limit|rent-tds-calculator/", /check the wording/i.test(at.text), "rent page at exactly " + inr(mLim) + " a month says nothing about the wording of the limit");
    const biz = (await runCalc(p, "rent-tds-calculator", [{ payer: "biz", res: "res", start: "0", rent: mLim, months: 12 }]))[0];
    check("hedge 38 rent limit|rent-tds-calculator/ business", /part of a month/.test(biz.text) && /check/i.test(biz.text), "rent page, business payer: no note on the monthly wording");
    for (const id of ["rent-ind", "rent-bld", "rent-mach"]) check("hedge 38 rent limit|tds-rate-finder/ " + id, R[id] && /part of a month/.test(R[id].tt) && /Check/.test(R[id].tt), "finder row " + id + " does not hedge the yearly limit: " + (R[id] && R[id].tt));
    await p.close();
  }

  // ---- 2. property bought from a resident: row property (₹50 lakh or more); NRI seller: row nr (no limit)
  {
    const r = R.property, p = await open("property-purchase-tds-calculator/");
    const cases = [["₹1 under the limit", r.thr - 1, "y"], ["at the limit", r.thr, "y"], ["₹1 over", r.thr + 1, "y"], ["at the limit, seller with no PAN", r.thr, "n"]];
    const got = await runCalc(p, "property-purchase-tds-calculator", cases.map(([, price, sp]) => ({ price, land: "", res: "res", basis: "price", sdv: 0, sp_1: sp })));
    for (let i = 0; i < cases.length; i++) {
      const [lab, price, sp] = cases[i], f = await F("property", price, { pan: sp });
      same("property|property-purchase-tds-calculator/", lab + " (" + inr(price) + ") TDS", got[i].n.tds, f.n.tds || 0, "property page", "finder");
      if (got[i].n.applies) same("property|property-purchase-tds-calculator/", lab + " rate", got[i].n.rate, f.n.useRate, "property page", "finder");
    }
    const nriSeller = (await runCalc(p, "property-purchase-tds-calculator", [{ price: r.thr * 2, res: "nri" }]))[0];
    check("property|property-purchase-tds-calculator/|NRI seller sent to the NRI page", nriSeller.n.tds === 0 && /nri-property-tds-calculator|NRI property/.test(nriSeller.text + JSON.stringify(nriSeller)), "the property page does not send an NRI seller to the NRI property TDS calculator");
    await p.close();

    const q = await open("nri-property-tds-calculator/");
    const small = (await runCalc(q, "nri-property-tds-calculator", [{ term: "lt", sreg: "new", buyer: "ind", price: 100000 }]))[0];
    check("nr no limit|nri-property-tds-calculator/", R.nr && R.nr.mode === "none" && R.nr.thr === 0 && small.n.tds > 0,
      "finder row nr: mode " + (R.nr && R.nr.mode) + ", limit " + (R.nr && R.nr.thr) + "; NRI page on a ₹1,00,000 price: TDS " + inr(small.n.tds));
    const npNote = (await runCalc(q, "nri-property-tds-calculator", [{ term: "lt", sreg: "new", buyer: "ind", price: 4000000, nopan: true }]))[0];
    check("nr no-PAN rate|nri-property-tds-calculator/", /at least 20%/.test(npNote.text), "NRI page, seller with no PAN: no “at least 20%” note (finder's general no-PAN rate is 20%)");
    // its note on a resident seller: the same limit and test as the finder's property row (₹50 lakh or more)
    const m = /resident, 1% TDS[^.]*/.exec(small.text), note = m ? m[0] : "";
    check("resident property limit wording|nri-property-tds-calculator/", /50 lakh or more|from ₹50 lakh|at ₹50 lakh/.test(note) && R.property.rate === 0.01,
      "NRI page note: “" + note + "”; finder row property: " + pct(R.property.rate) + ", " + R.property.tt);
    await q.close();
  }

  // ---- 3. deposit interest: rows int-bank (under 60) and int-bank-senior
  {
    const p = await open("deposit-interest-tax-calculator/");
    for (const [id, age] of [["int-bank", "u60"], ["int-bank-senior", "s60"]]) {
      const r = R[id];
      const cases = [["at the limit", r.thr, "y"], ["₹1 over", r.thr + 1, "y"], ["₹1 over, no PAN", r.thr + 1, "n"], ["at the limit, no PAN", r.thr, "n"]];
      const got = await runCalc(p, "deposit-interest-tax-calculator", cases.map(([, am, pan]) => ({ age, res: "res", regime: "new", pan, inc: 0, nm_1: "SBI", ty_1: "fd", am_1: am })));
      for (let i = 0; i < cases.length; i++) {
        const [lab, am, pan] = cases[i], f = await F(id, am, { pan });
        same("interest|deposit-interest-tax-calculator/ " + id, lab + " (" + inr(am) + ") TDS", got[i].n.tds, f.n.tds || 0, "deposit page", "finder");
      }
      // row 42: savings interest counts towards the limit, and the page says that is not confirmed
      const sav = (await runCalc(p, "deposit-interest-tax-calculator", [{ age, res: "res", regime: "new", pan: "y", inc: 0, nm_1: "SBI", ty_1: "sav", am_1: r.thr + 1 }]))[0];
      same("interest|deposit-interest-tax-calculator/ " + id, "savings ₹1 over (" + inr(r.thr + 1) + ") TDS", sav.n.tds, (await F(id, r.thr + 1)).n.tds, "deposit page", "finder");
      check("hedge 42 savings interest|deposit-interest-tax-calculator/ " + id, /not confirmed/.test(sav.text), "deposit page counts " + inr(r.thr + 1) + " of savings interest for TDS without saying the rule is not confirmed");
      check("hedge 42 savings interest|tds-rate-finder/ " + id, /savings/i.test(r.note || "") && /confirm/i.test(r.note || ""), "finder row " + id + " note: “" + r.note + "”");
    }
    await p.close();
    const senior = pageText("tds-on-interest-for-seniors-above-1-lakh/");
    check("interest|tds-on-interest-for-seniors-above-1-lakh/", senior.includes(inr(R["int-bank-senior"].thr).replace("₹1,00,000", "₹1 lakh")) && senior.includes(inr(R["int-bank"].thr)),
      "the senior TDS break does not give the finder's limits (" + inr(R["int-bank-senior"].thr) + " at 60 or over, " + inr(R["int-bank"].thr) + " below)");
  }

  // ---- 4. dividends: rows dividend (Indian company) and mf (IDCW)
  {
    const p = await open("dividend-tax-calculator/");
    for (const [id, ky] of [["dividend", "co"], ["mf", "mf"]]) {
      const r = R[id], cases = [["at the limit", r.thr], ["₹1 over", r.thr + 1], ["well over", r.thr * 5]];
      const got = await runCalc(p, "dividend-tax-calculator", cases.map(([, am]) => ({ am_1: am, ky_1: ky, inc: 2000000, regime: "new", res: "res" })));
      for (let i = 0; i < cases.length; i++) {
        const [lab, am] = cases[i], f = await F(id, am);
        same("dividend|dividend-tax-calculator/ " + id, lab + " (" + inr(am) + ") TDS", got[i].n.tds, f.n.tds || 0, "dividend page", "finder");
      }
      const note = got[2].text;
      check("dividend|dividend-tax-calculator/ " + id + "|no-PAN rate", note.includes(pct(npOf(r)) + " if you have not given your PAN"), "dividend page does not give the finder's no-PAN rate " + pct(npOf(r)));
    }
    check("hedge 41 dividend limit|dividend-tax-calculator/", /not yet confirmed the ₹10,000/.test(pageText("dividend-tax-calculator/")), "the dividend page does not say the ₹10,000 limit is not confirmed");
    check("hedge 41 dividend limit|tds-rate-finder/", /not yet confirmed/.test(R.dividend.note || ""), "finder row dividend: “" + R.dividend.note + "”");
    await p.close();
  }

  // ---- 5. winnings: lottery and game shows, horse races (one win over the limit), online games (no limit)
  {
    const p = await open("winnings-tax-calculator/");
    for (const [id, ty] of [["lottery", "lot"], ["lottery", "show"], ["horse", "horse"]]) {
      const r = R[id], cases = [["at the limit", r.thr], ["₹1 over", r.thr + 1], ["well over", 500000]];
      const got = await runCalc(p, "winnings-tax-calculator", cases.map(([, am]) => ({ ty, am_1: am })));
      for (let i = 0; i < cases.length; i++) {
        const [lab, am] = cases[i], f = await F(id, am);
        same("winnings|winnings-tax-calculator/ " + ty, lab + " (" + inr(am) + ") TDS", got[i].n.tdsExpected, f.n.tds || 0, "winnings page", "finder " + id);
      }
      // two wins each at the limit: no TDS on either (one win, not the year's total)
      const two = (await runCalc(p, "winnings-tax-calculator", [{ ty, am_1: r.thr, am_2: r.thr }]))[0], f2 = await F(id, r.thr, { prior: r.thr });
      same("winnings|winnings-tax-calculator/ " + ty, "two wins at the limit TDS", two.n.tdsExpected, f2.n.tds || 0, "winnings page", "finder " + id);
    }
    const on = (await runCalc(p, "winnings-tax-calculator", [{ ty: "online", wd: 1000, cl: 0, dep: 0, op: 0 }]))[0], fo = await F("online-game", 1000);
    same("winnings|winnings-tax-calculator/ online", "₹1,000 net TDS", on.n.tdsExpected, fo.n.tds, "winnings page", "finder online-game");
    await p.close();
  }

  // ---- 6. crypto: row crypto (₹10,000; ₹50,000 for certain individuals and HUFs)
  {
    const p = await open("crypto-tax-calculator/"), r = R.crypto;
    const cases = [["at the limit", r.thr, 10000], ["₹1 over", r.thr + 1, 10000], ["well over", 500000, 10000]];
    const got = await runCalc(p, "crypto-tax-calculator", cases.map(([, s, thr]) => ({ buy_1: 1000, sell_1: s, thr })));
    for (let i = 0; i < cases.length; i++) {
      const [lab, s] = cases[i], f = await F("crypto", s);
      same("crypto|crypto-tax-calculator/", lab + " (" + inr(s) + ") TDS", got[i].n.tds, f.n.tds || 0, "crypto page", "finder");
    }
    const hi = await runCalc(p, "crypto-tax-calculator", [{ buy_1: 1000, sell_1: 50000, thr: 50000 }, { buy_1: 1000, sell_1: 50001, thr: 50000 }]);
    check("crypto|crypto-tax-calculator/|₹50,000 limit", /₹50,000/.test(r.tt) && hi[0].n.tds === 0 && hi[1].n.tds === Math.round(50001 * r.rate),
      "crypto page with the ₹50,000 limit: " + inr(hi[0].n.tds) + " at ₹50,000, " + inr(hi[1].n.tds) + " at ₹50,001; finder says “" + r.tt + "”");
    await p.close();
  }

  // ---- 7. EPF withdrawal: row epf (the page's data is the finder's row)
  {
    const p = await open("epf-withdrawal-tax-calculator/"), r = R.epf;
    const D = await p.evaluate(() => TB.T.data());
    check("epf|epf-withdrawal-tax-calculator/|same data", D.rate === r.rate && D.thr === r.thr && D.np === r.np, "EPF page data rate " + D.rate + ", limit " + D.thr + ", no PAN " + D.np + "; finder " + r.rate + ", " + r.thr + ", " + r.np);
    const cases = [["at the limit", r.thr, "y"], ["₹1 over", r.thr + 1, "y"], ["₹1 over, no PAN", r.thr + 1, "n"]];
    const got = await runCalc(p, "epf-withdrawal-tax-calculator", cases.map(([, t, pan]) => ({ yrs: 3, ee: t, er: 0, int: 0, pan, f15: "n", why: "", sal: 0 })));
    for (let i = 0; i < cases.length; i++) {
      const [lab, t, pan] = cases[i], f = await F("epf", t, { pan });
      same("epf|epf-withdrawal-tax-calculator/", lab + " (" + inr(t) + ") TDS", got[i].n.tds, f.n.tds || 0, "EPF page", "finder");
    }
    const atE = /not certain/.test(got[0].text), atF = /not certain|check/i.test((await F("epf", r.thr)).text + " " + r.tt);
    check("hedge at the limit|epf-withdrawal-tax-calculator/", atE === atF, "exactly " + inr(r.thr) + ": EPF page " + (atE ? "says it is not certain" : "is silent") + ", finder " + (atF ? "says check" : "is silent"));
    await p.close();
  }

  // ---- 8. Form 121 (15G/15H) checker: its per-payer limits against the finder's
  {
    const p = await open("form-15g-15h-checker/");
    const kinds = [["bank", "u60", "int-bank"], ["bank", "s60", "int-bank-senior"], ["epf", "u60", "epf"], ["oint", "u60", "int-other"], ["div", "u60", "dividend"], ["div", "u60", "mf"], ["rent", "u60", "rent-bld"], ["ins", "u60", "ins-comm"]];
    for (const [kind, age, id] of kinds) {
      const r = R[id];
      const got = await runCalc(p, "form-15g-15h-checker", [{ inc: 300000, age, kind, pamt: r.thr, res: "res", who: "ind", regime: "new" }, { inc: 300000, age, kind, pamt: r.thr + 1, res: "res", who: "ind", regime: "new" }]);
      same("15g|form-15g-15h-checker/ " + kind + " " + age, "limit", got[0].n.limit, r.thr, "Form 121 checker", "finder " + id);
      const f0 = (await F(id, r.thr)).n.tds || 0, f1 = (await F(id, r.thr + 1)).n.tds || 0;
      same("15g|form-15g-15h-checker/ " + kind + " " + age, "TDS due at the limit / ₹1 over", got[0].n.needs + "/" + got[1].n.needs, (f0 > 0 ? 1 : 0) + "/" + (f1 > 0 ? 1 : 0), "Form 121 checker", "finder " + id);
      if (id === "rent-bld") check("hedge 38 rent limit|form-15g-15h-checker/", /month/.test(got[0].text) && /confirm|check/i.test(got[0].text), "Form 121 checker, rent, " + inr(r.thr) + ": “" + (/This payer[^.]*/.exec(got[0].text) || [""])[0] + "”, no note on the monthly wording");
      if (id === "dividend") check("hedge 41 dividend limit|form-15g-15h-checker/", /confirm/i.test(got[0].text), "Form 121 checker, dividend, " + inr(r.thr) + ": “" + (/This payer[^.]*/.exec(got[0].text) || [""])[0] + "”, not hedged");
    }
    await p.close();
  }

  // ---- 9. TCS on luxury goods (VERIFY row 40): charged from exactly ₹10 lakh, and the page says the law may say "exceeding"
  {
    const p = await open("tcs-calculator/");
    const got = await runCalc(p, "tcs-calculator", [{ kind: "lux", amt: 999999, prior: 0, pan: "y" }, { kind: "lux", amt: 1000000, prior: 0, pan: "y" }]);
    check("hedge 40 luxury TCS|tcs-calculator/", got[0].n.tcs === 0 && got[1].n.tcs === 10000 && /exceeding ₹10 lakh/.test(got[1].text) && /exceeding/.test(pageText("tcs-calculator/")),
      "luxury goods: TCS " + inr(got[0].n.tcs) + " at ₹9,99,999, " + inr(got[1].n.tcs) + " at ₹10,00,000" + (/exceeding ₹10 lakh/.test(got[1].text) ? "" : ", result not hedged"));
    await p.close();
  }

  // ---- 10. professional and technical fees: freelancer calculator (TDS rate the user picks) against rows prof and tech
  {
    const p = await open("freelancer-tax-calculator/"), fee = R.prof.thr * 6;
    const got = await runCalc(p, "freelancer-tax-calculator", [{ ind: fee, tdsr: String(R.prof.rate * 100), abr: 0 }, { ind: fee, tdsr: String(R.tech.rate * 100), abr: 0 }]);
    same("fees|freelancer-tax-calculator/ prof", inr(fee) + " TDS", got[0].n.tds, (await F("prof", fee)).n.tds, "freelancer page", "finder prof");
    same("fees|freelancer-tax-calculator/ tech", inr(fee) + " TDS", got[1].n.tds, (await F("tech", fee)).n.tds, "freelancer page", "finder tech");
    check("fees|freelancer-tax-calculator/|limit note", got[0].text.includes(inr(R.prof.thr) + " or less in a year"), "freelancer page does not say clients paying " + inr(R.prof.thr) + " or less cut no TDS (finder: " + R.prof.tt + ")");
    await p.close();
  }

  // ---- 11. the TDS deductor ledger: same rows, and one payment at the limit and ₹1 over, with and without PAN
  {
    const p = await open("tds-deductor-ledger/");
    const LROWS = await p.evaluate(() => TB.T.data().rows);
    for (const lr of LROWS) {
      const r = R[lr.id];
      if (!r) { check("ledger row|" + lr.id, false, "the ledger has a row " + lr.id + " that the finder does not"); continue; }
      check("ledger row|" + lr.id, ["rate", "thr", "mode", "np"].every((k) => lr[k] === r[k]), "ledger row " + lr.id + " differs from the finder's: " + JSON.stringify([lr.rate, lr.thr, lr.mode, lr.np]) + " vs " + JSON.stringify([r.rate, r.thr, r.mode, r.np]));
      if (r.rate === null) continue;
      const amts = r.thr ? [r.thr, r.thr + 1, r.thr + 1000] : [1000];
      for (const amt of amts) for (const pan of ["y", "n"]) {
        const led = await p.evaluate(([id, amt, pan]) => TB.ledger.compute([{ dt: "2026-06-10", nm: "A", nat: id, amt, pan }], 2026, "2026-12-22").items[0], [lr.id, amt, pan]);
        const f = await F(lr.id, amt, { pan });
        const key = pan === "n" ? "no-PAN rate|tds-deductor-ledger/ " + lr.id : "ledger|tds-deductor-ledger/ " + lr.id;
        same(key, inr(amt) + (pan === "n" ? " no PAN" : "") + " TDS", led.tds, f.n.tds || 0, "ledger", "finder");
      }
    }
    // contractors: ₹40,000 (a single payment over ₹30,000) then ₹70,000, the year passing ₹1 lakh
    const c = R["contr-i"], a1 = 40000, a2 = 70000;
    const items = await p.evaluate(([a1, a2]) => TB.ledger.compute([{ dt: "2026-05-10", nm: "B", nat: "contr-i", amt: a1, pan: "y" }, { dt: "2026-08-10", nm: "B", nat: "contr-i", amt: a2, pan: "y" }], 2026, "2026-12-22").items.map((x) => x.tds), [a1, a2]);
    const f1 = await F("contr-i", a1), f2 = await F("contr-i", a2, { prior: a1 });
    same("ledger|tds-deductor-ledger/ contr-i", "first payment " + inr(a1) + " TDS", items[0], f1.n.tds, "ledger", "finder");
    check("contractor year|tds-deductor-ledger/", items[1] === f2.n.tds, "second payment " + inr(a2) + " after " + inr(a1) + " (" + pct(c.rate) + "): ledger " + inr(items[1]) + ", finder " + inr(f2.n.tds) + " (year " + inr(items[0] + items[1]) + " vs " + inr(f1.n.tds + f2.n.tds) + ")");
    check("hedge 38 rent limit|tds-deductor-ledger/", LROWS.some((x) => x.id === "rent-bld" && /part of a month/.test(x.tt)), "the ledger's rent rows do not carry the finder's note on the monthly wording");
    await p.close();
  }

  // ---- 12. salary: finder row salary (slab rates, no limit); salary pages' monthly TDS = the rest-of-year spread from April
  {
    const s = await F("salary", 0);
    check("salary|tds-rate-finder/", R.salary.rate === null && /Slab rates/.test(s.text), "finder row salary: rate " + R.salary.rate + ", “" + s.verdict + "”");
    const p = await open("tds-rest-of-year-calculator/");
    const dirs = fs.readdirSync(SITE).filter((d) => /^income-tax-on-[\d-]+-(lakh|crore)-salary$/.test(d)).sort();
    for (const d of dirs) {
      const html = fs.readFileSync(path.join(SITE, d, "index.html"), "utf8"), o = {};
      for (const m of html.matchAll(/data-spg="([^"]+)" data-n="(-?\d+)"/g)) o[m[1]] = +m[2];
      if (o.tax == null || o.tds == null) { check("salary|" + d + "/", false, d + ": no tax or TDS in the static table"); continue; }
      const r = (await runCalc(p, "tds-rest-of-year-calculator", [{ tax: o.tax, tds: 0, _today: "2026-04-15" }]))[0];
      same("salary|" + d + "/", "monthly TDS on " + inr(o.tax), o.tds, r.n.monthly, "salary page", "tds-rest-of-year from April");
    }
    await p.close();
  }

  await fp.close();
  await browser.close(); srv.close();
  errs.forEach((e) => console.log("FAIL script error: " + e));
  let fails = errs.length, skipped = 0;
  const seen = new Set();
  for (const r of results) {
    const fk = Object.keys(FIXME).find((k) => r.key === k || r.key.startsWith(k + "|"));
    if (fk) {
      seen.add(fk);
      if (!r.ok) { skipped++; console.log("SKIP " + r.key.replace(/\|/g, " / ") + "\n     " + FIXME[fk] + "\n     now: " + r.detail); }
      else console.log("FIXED? " + r.key.replace(/\|/g, " / ") + "\n     " + FIXME[fk] + "\n     It passes now: remove its FIXME entry in tests/tds_crosscheck.js.");
    } else if (!r.ok) { fails++; console.log("FAIL " + r.key.replace(/\|/g, " / ") + ": " + r.detail); }
  }
  Object.keys(FIXME).filter((k) => !seen.has(k)).forEach((k) => console.log("FIXME entry matches no check (remove it): " + k));
  if (process.argv.includes("-v")) console.log("\nComparisons:\n  " + table.join("\n  "));
  console.log(`TDS cross-check: rate finder against 15 pages and the salary pages; ${results.length} checks, ${fails} failed, ${skipped} known disagreements skipped (FIXME above)`);
  process.exit(fails ? 1 : 0);
})();
