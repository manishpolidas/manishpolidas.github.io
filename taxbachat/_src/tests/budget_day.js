/* Budget day: next year's figures (the BUDGET block of static/tax.js) on the three pages that offer the year.

       node taxbachat/_src/tests/budget_day.js        (run by tests/all.py; build first)

   1. As shipped: while the block is empty, none of the three pages (nor the translated ones) offers the year; once it is
      filled, all of them do, with this year still picked.
   2. Switched on, with the made-up figures of tests/budget_day_fill.txt: the served pages get a tax.js with those figures
      in memory only (nothing is written), and hand-worked answers are checked. This year's answers must not move.
   tests/budget_day.py checks the built HTML; its --build does a whole trial build in a temporary folder. */
const fs = require("fs"), path = require("path"), vm = require("vm");
const { chromium } = require("playwright");
const serve = require("./serve");
const SRC = path.resolve(__dirname, ".."), OUT = path.dirname(SRC);
const PAGES = ["income-tax-calculator", "income-tax-slab-calculator", "what-changed-for-me"];
let pass = 0, fail = 0;
const ok = (c, m) => { if (c) pass++; else { fail++; console.log("FAIL " + m); } };
const is = (got, want, m) => ok(got === want, m + ": wanted " + want + ", got " + got);
const shipped = fs.readFileSync(path.join(SRC, "static/tax.js"), "utf8"), BLOCK = /  var BUDGET = \{[\s\S]*?\n  \};\n/;
const fill = fs.readFileSync(path.join(__dirname, "budget_day_fill.txt"), "utf8");
if (!BLOCK.test(shipped)) { console.log("FAIL no BUDGET block in static/tax.js"); process.exit(1); }
const load = (s) => { const c = { window: { TB: {} } }; vm.runInNewContext(s, c); return c.window.TB.tax; };
const on = shipped.replace(BLOCK, () => fill), enacted = on.replace('status: "proposed"', 'status: "enacted"');
const half = on.replace("cess: 0.05", "cess: null"), same = on.replace(/slabs: \[\[5e5[\s\S]*?limits: \{.*?\}/, () =>
  ["slabs", "std", "rebateUpto", "rebateMax", "oldSlabs", "surcharge", "cess", "special", "limits"].map((k) => k + ': "same"').join(", "));
const A = load(shipped), B = load(on);

// ---- the engine
const LIVE = !!A.NEXT;
is(B.NEXT.label, "2027-28 (proposed)", "label"); is(load(enacted).NEXT.label, "2027-28", "enacted label"); is(load(enacted).NEXT.mark, "", "enacted mark");
is(load(half).NEXT, null, "a half-filled block switches nothing on");
ok(B.YEARS.indexOf("next") < 0 && B.YEARS.indexOf("2027-28") < 0, "other pages must not see next year in TB.tax.YEARS");
is(B.compute({ year: "2027-28", salary: 2e6 }).total, B.compute({ year: "2026-27", salary: 2e6 }).total, "a page that does not ask for yearKey() never gets proposed rates");
// this year is untouched whatever the block holds, and "same" everywhere gives this year's tax
const S = load(same);
for (const rg of ["new", "old"]) for (const age of [30, 65, 82]) for (const inc of [0, 499999, 700000, 1210000, 2400000, 5100000, 10100000, 20500000, 50500000]) {
  const o = { regime: rg, age, salary: inc, stcg111a: 2e5, ltcg112a: 3e5, hp: -3e5, ded: 5e4 };
  for (const y of A.YEARS) is(JSON.stringify(B.compute({ ...o, year: y })), JSON.stringify(A.compute({ ...o, year: y })), y + " " + rg + " " + age + " " + inc);
  is(S.compute({ ...o, year: "next" }).total, A.compute({ ...o, year: "2026-27" }).total, "all same " + rg + " " + age + " " + inc);
  is(B.total(inc, rg, age, "next"), B.compute({ regime: rg, age, year: "next", other: inc }).total, "total() and compute() agree " + rg + " " + age + " " + inc);
}
const t = (o) => B.compute({ year: "next", ...o }).total;
is(t({ other: 1000000 }), 0, "rebate edge: 7% of 5 lakh = 35,000, all rebated");
is(t({ other: 1010000 }), 10500, "just over: tax capped at the 10,000 over the limit, + 5% cess");
is(t({ salary: 2090000 }), 383250, "20,90,000 - 90,000 = 20 lakh: 35,000 + 33% of 10 lakh = 3,65,000; × 1.05");
is(t({ regime: "old", other: 1000000 }), 176400, "old: 21% of 8 lakh = 1,68,000; × 1.05");
is(t({ regime: "old", other: 1000000, age: 65 }), 132300, "old at 65: 21% of 6 lakh = 1,26,000; × 1.05");
is(t({ regime: "old", other: 1000000, age: 82 }), 88200, "old at 82: 21% of 4 lakh = 84,000; × 1.05");
is(t({ regime: "old", salary: 1060000 }), 176400, "old standard deduction 60,000");
is(t({ other: 6000000 }), 1769250, "on the surcharge line: 35,000 + 33% of 50 lakh = 16,85,000; no surcharge");
is(t({ other: 10000000 }), 3502328, "1 crore: 35,000 + 29,70,000 = 30,05,000; × 1.11 × 1.05 = 35,02,327.5");
is(t({ other: 6050000 }), 1821750, "50,000 over the line: relief caps tax at 16,85,000 + 50,000; × 1.05");
is(t({ other: 2000000, stcg111a: 100000, ltcg112a: 250000 }), 383250 + 23100 + 13650, "gains: 22% of 1 lakh, 13% of (2.5 - 1.5) lakh; × 1.05");
is(t({ other: 10000000, stcg111a: 1000000 }), Math.round((3005000 * 1.11 + 220000 * 1.09) * 1.05), "surcharge on gains capped at 9%");
const lab = B.compute({ year: "next", other: 1e7, stcg111a: 1e6, ltcg112a: 3e5 }).lines.map((l) => l[0]).join("|");
ok(/funds, 22%/.test(lab) && /13% over ₹1\.5 lakh/.test(lab) && /cess, 5%/.test(lab) && /\(9% on gains/.test(lab), "labels follow the figures: " + lab);

(async () => {
  // ---- the pages as built
  const langs = fs.readdirSync(OUT).filter((d) => fs.existsSync(path.join(OUT, d, "income-tax-calculator/index.html")));
  for (const rel of PAGES.concat(...langs.map((l) => PAGES.map((p) => l + "/" + p)))) {
    const f = path.join(OUT, rel, "index.html");
    if (!fs.existsSync(f)) continue;
    const h = fs.readFileSync(f, "utf8"), opt = (h.match(/<option[^>]*value="2027-28"[^>]*>([^<]*)/) || [])[1];
    if (!LIVE) ok(!opt && !/data-budget/.test(h), rel + ": offers 2027-28 while the BUDGET block is empty");
    else { // a translated page gets the year and the marked answer; the table is on the English page only
      if (!rel.includes("/")) ok(/data-budget/.test(h), rel + ": no table of next year's figures");
      if (!/what-changed/.test(rel)) { is(opt, A.NEXT.label, rel + " option"); ok(/value="2026-27" selected/.test(h) && !/value="2027-28"[^>]*selected/.test(h), rel + ": 2026-27 must stay the default"); }
    }
  }
  // ---- the pages with the made-up figures
  const { srv, base } = await serve(), br = await chromium.launch();
  const open = async (rel, js) => {
    const p = await (await br.newContext({ serviceWorkers: "block" })).newPage();
    p.errs = []; p.on("pageerror", (e) => p.errs.push(e.message));
    if (js) await p.route(/assets\/tax\.js/, (r) => r.fulfill({ contentType: "text/javascript", body: js }));
    await p.goto(base + rel, { waitUntil: "load" });
    // the built page has no option for the year until the block is filled: put in the one tools/_next_year.py would
    if (js) await p.evaluate((l) => { const s = document.getElementById("year"); if (s && ![...s.options].some((o) => o.value === "2027-28")) { const o = new Option(l, "2027-28"); o.lang = "en-IN"; s.add(o, 0); } }, load(js).NEXT.label);
    return p;
  };
  const calc = (p, slug, v) => p.evaluate(([slug, v]) => { const d = TB.T.read(document.getElementById("tf")); d._given = {}; for (const k in v) { d[k] = v[k]; d._given[k] = true; } return JSON.parse(JSON.stringify(TB.calc[slug](d))); }, [slug, v]);
  const text = (x) => String(x).replace(/<[^>]+>/g, "");
  const MARK = /proposed 2027-28 rates, not law/, NOTE = /Proposed, not law\./;
  const cases = { "income-tax-calculator": { salary: 2090000, c80: 200000 }, "income-tax-slab-calculator": { inc: 2000000, regime: "new" }, "what-changed-for-me": { salary: 2090000, regime: "old", age: 35, d80c: 200000 } };
  for (const slug of PAGES) {
    const p0 = await open(slug + "/", null), p1 = await open(slug + "/", on), v = cases[slug];
    const now0 = await calc(p0, slug, v), now1 = await calc(p1, slug, v);
    if (slug !== "what-changed-for-me") {
      if (!LIVE) is(JSON.stringify(now1), JSON.stringify(now0), slug + ": this year's answer moved");
      is(await p1.evaluate(() => document.getElementById("year").value), "2026-27", slug + ": default year");
      const r = await calc(p1, slug, { ...v, year: "2027-28" });
      ok(MARK.test(text(r.verdict)) && NOTE.test(text(r.sub)), slug + ": answer not marked as proposed: " + text(r.verdict));
      ok(/2027-28 \(proposed\)/.test(r.share) && JSON.stringify(r.csv[0]).includes("2027-28 (proposed)"), slug + ": share text or CSV not marked");
      if (slug === "income-tax-slab-calculator") {
        is(r.n.total, 383250, "slab page total"); is(r.table.rows.length, 3, "slab page bands"); ok(/Cess, 5%/.test(JSON.stringify(r.rows)), "slab page cess label");
      } else {
        is(r.n.newTax, 383250, "income tax page, new regime");
        is(r.n.oldTax, Math.round((2090000 - 60000 - 160000 - 200000) * 0.21 * 1.05), "income tax page, old regime: 60,000 standard deduction, 80C at 1,60,000");
      }
      const e = await (async () => { const q = await open(slug + "/", enacted), x = await calc(q, slug, { ...v, year: "2027-28" }); await q.close(); return x; })();
      ok(!/proposed/i.test(JSON.stringify(e)) && /enacted rates/.test(e.sub), slug + ": wording once enacted");
      // a visitor who picks the year, and a link that carries it
      const q = await open(slug + "/", on);
      await q.evaluate((v) => { for (const k in v) { const el = document.getElementById(k); if (el) { el.value = v[k]; el.dispatchEvent(new Event("input", { bubbles: true })); } } const s = document.getElementById("year"); s.value = "2027-28"; s.dispatchEvent(new Event("change", { bubbles: true })); s.dispatchEvent(new Event("input", { bubbles: true })); }, v);
      await q.waitForTimeout(500);
      const seen = await q.evaluate(() => document.getElementById("tout").innerText);
      ok(MARK.test(seen) && NOTE.test(seen) && /3,83,250/.test(seen), slug + ": the page after picking 2027-28: " + seen.slice(0, 200));
      ok(/^Tax year 2027-28/.test(seen), slug + ": heading: " + seen.slice(0, 30));
      ok(!q.errs.length, slug + ": " + q.errs.join("; ")); await q.close();
    } else {
      if (!LIVE) ok(!/2027-28/.test(JSON.stringify(now0)), slug + ": 2027-28 in the answer while the block is empty");
      is(now1.verdict, now0.verdict, slug + ": headline moved"); is(now1.n.n2026, now0.n.n2026, slug + ": 2026-27 tax moved");
      ok(/<th>2027-28 \(proposed\)<\/th>/.test(now1.html) && NOTE.test(text(now1.html)) && /2027-28 \(proposed\)/.test(now1.text), slug + ": no marked third column");
      is(now1.n.n2027, Math.round((2090000 - 60000 - 160000 - 200000) * 0.21 * 1.05), slug + ": old regime"); is(now1.n.n2027b, 383250, slug + ": new regime");
    }
    ok(!p1.errs.length && !p0.errs.length, slug + ": errors: " + p1.errs.concat(p0.errs).join("; "));
    await p0.close(); await p1.close();
  }
  // a translated page: its heading and sentence stay translated, the warning is in English
  if (langs.includes("hi")) {
    const q = await open("hi/income-tax-calculator/", on);
    await q.evaluate(() => { const g = (i, v) => { const e = document.getElementById(i); e.value = v; e.dispatchEvent(new Event("input", { bubbles: true })); e.dispatchEvent(new Event("change", { bubbles: true })); }; g("salary", "2090000"); g("year", "2027-28"); });
    await q.waitForTimeout(700);
    const s = await q.evaluate(() => [document.querySelector("#tout h2").innerText, document.getElementById("tv").innerText, document.getElementById("tsub").innerText]);
    ok(/2027-28/.test(s[0]) && !/Tax year/.test(s[0]), "Hindi heading: " + s[0]);
    ok(/3,83,250/.test(s[1]) && MARK.test(s[1]) && !/Your tax/.test(s[1]) && NOTE.test(s[2]), "Hindi answer: " + s[1] + " / " + s[2]);
    ok(!q.errs.length, "Hindi page: " + q.errs.join("; ")); await q.close();
  }
  // ---- BEGIN round-99 G15: the April lines of the salary hike page, before the Budget, after it with the block empty, and filled
  {
    // 13L to 24L, Delhi. After: basic 12,00,000, PF 1,44,000, gratuity 57,720, fixed pay 21,98,280. Made-up rates: less 90,000
    // = 21,08,280; 35,000 + 33% of 11,08,280 = 4,00,732.4; x 1.05 = 4,20,769, or 35,064 a month.
    // In hand (21,98,280 - 1,44,000 - 4,20,769) / 12 = 1,36,125.92. Now 92,727.92 (tests/pay-hike.json), nil tax: 46.8% more.
    const H = "salary-hike-calculator", v = { ctc: 1300000, mode: "ctc", newCtc: 2400000, state: "DL", regime: "new" };
    const day = async (iso, js) => { const q = await open(H + "/", js); await q.clock.setFixedTime(new Date(iso + "T12:00:00+05:30")); const r = await calc(q, H, v); r.lines = r.april.map((l) => l.join("")); await q.close(); return r; };
    const main = (r) => JSON.stringify({ ...r, april: 0, lines: 0 });
    if (!LIVE) {
      const a = await day("2027-01-31", null), b = await day("2027-02-01", null);
      ok(/not known until the February 2027 Budget/.test(a.lines[2]), H + " on 31 January: " + a.lines[2]);
      ok(/does not have the 2027-28 rates yet/.test(b.lines[2]) && !/not known/.test(b.lines[2]), H + " on 1 February: " + b.lines[2]);
      is(b.lines[1], a.lines[1], H + ": figures must not move on 1 February"); is(main(b), main(a), H + ": answer must not move on 1 February");
    }
    const p = await day("2027-02-02", on), e = await day("2027-04-02", enacted), z = await day("2027-02-02", null);
    ok(/₹1,36,126 a month/.test(p.lines[0]) && /46\.8% more/.test(p.lines[0]), H + " new pay on made-up rates: " + p.lines[0]);
    ok(/about ₹35,064 a month/.test(p.lines[1]) && /it is nil/.test(p.lines[1]), H + " TDS on made-up rates: " + p.lines[1]);
    ok(/proposed 2027-28 rates/.test(p.lines[2]) && /not law yet/.test(p.lines[2]), H + " proposed wording: " + p.lines[2]);
    ok(!/proposed|not law/i.test(e.lines.join()) && /Worked on 2027-28 rates/.test(e.lines[2]), H + " enacted wording: " + e.lines[2]);
    if (!LIVE) is(main(p), main(z), H + ": this year's answer moved");
  }
  // ---- END round-99 G15
  // ---- BEGIN round-103 G23: a bonus paid from April on the bonus tax page, before the Budget, after it with the block empty, and filled
  {
    // 15L + 2L on the made-up rates: 14,10,000 taxable = 35,000 + 33% of 4,10,000 = 1,70,300; x 1.05 = 1,78,815. With the bonus
    // 16,10,000 = 35,000 + 2,01,300 = 2,36,300; x 1.05 = 2,48,115. Tax on the bonus 69,300, kept 1,30,700.
    const H = "bonus-tax-calculator", V = { salary: 1500000, bonus: 200000, regime: "new" };
    const day = async (iso, js, paid, pre) => {
      const q = await open((pre || "") + H + "/", js); await q.clock.setFixedTime(new Date(iso + "T12:00:00+05:30"));
      const r = await calc(q, H, { ...V, paid });
      r.page = await q.evaluate((v) => {
        for (const k of ["salary", "bonus"]) { const e = document.getElementById(k); e.value = v[k]; e.dispatchEvent(new Event("input", { bubbles: true })); }
        document.querySelector('.seg[data-seg=paid] button[data-v="' + v.paid + '"]').click();
        return { h: document.querySelector("#tout h2").textContent, n: (document.getElementById("bx27") || {}).textContent || "" };
      }, { ...V, paid });
      if (paid === "next") {   // and back again: this year's heading, no note
        const b = await q.evaluate(() => { document.querySelector(".seg[data-seg=paid] button").click(); return [document.querySelector("#tout h2").textContent, document.getElementById("bx27").hidden, document.getElementById("bx27t").hidden]; });
        ok(/2026-27/.test(b[0]) && !/estimate/.test(b[0]) && b[1] && b[2], H + ": back to March: " + b);
      }
      ok(!q.errs.length, H + ": " + q.errs.join("; ")); await q.close(); return r;
    };
    if (!LIVE) {
      const a = await day("2027-01-31", null, "next"), b = await day("2027-02-01", null, "next");
      ok(/^Estimate\. .*not known until the Budget is law/.test(a.page.n) && /2027-28 \(estimate\)/.test(a.page.h), H + " on 31 January: " + a.page.n + a.page.h);
      ok(/does not have those rates yet/.test(b.page.n), H + " on 1 February: " + b.page.n);
      is(JSON.stringify(b.n), JSON.stringify(a.n), H + ": figures must not move on 1 February");
    }
    const p = await day("2027-02-02", on, "next"), e = await day("2027-04-02", enacted, "next"), z = await day("2027-02-02", on, "now"), y = await day("2027-02-02", null, "now"), hi = await day("2027-02-02", on, "next", "hi/");
    is(p.n.extra, 69300, H + " on made-up rates"); is(p.n.inHand, 130700, H + " kept, on made-up rates"); is(e.n.extra, 69300, H + " once enacted"); is(hi.n.extra, 69300, H + " Hindi");
    ok(/proposed 2027-28 rates/.test(p.page.n) && /not law yet/.test(p.page.n) && /estimate on the proposed/.test(JSON.stringify(p.rows)), H + " proposed wording: " + p.page.n);
    ok(!/proposed|not law|estimate/i.test(e.page.n + e.page.h + JSON.stringify(e.rows) + e.verdict) && /2027-28/.test(e.page.h), H + " enacted wording: " + e.page.n + e.page.h);
    ok(/2027-28/.test(hi.page.h) && /not law yet/.test(hi.page.n), H + " Hindi page: " + hi.page.h + hi.page.n);
    delete z.page; delete y.page; is(JSON.stringify(z), JSON.stringify(y), H + ": this year's answer moved");
  }
  // ---- END round-103 G23
  // ---- BEGIN round-107 H20, H24: arrears received from April, and a senior's pension from April (static/t/next-year.js)
  {
    // Made-up rates. Arrears: 20,90,000 - 90,000 = 20L; 2L more at 33% = 66,000, x 1.05 = 69,300; in 2026-27, 10L to 12L is nil.
    // Senior: 18,90,000 + 2,00,000 - 90,000 = 20L: 35,000 + 33% of 10L = 3,65,000; x 1.05 = 3,83,250. Old at 65: 20,90,000 - 60,000
    // - 80TTB 50,000 (not in the made-up limits) = 19,80,000; 21% of (19,80,000 - 4,00,000) = 3,31,800; x 1.05 = 3,48,390.
    const W = {
      "salary-arrears-relief-calculator": { v: { sal: 2090000, regime: "new", age: 35, yr_1: "2026-27", arr_1: 200000, inc_1: 1000000, rg_1: "new" }, base: { yr_1: "2025-26" }, on: { recv: "2027-04-20" }, want: { relief: 66000, saving: 69300 } },
      "senior-citizen-tax-calculator": { v: { age: 65, pen: 1890000, bint: 200000, res: "res" }, base: {}, on: { nyr: "next" }, want: { nw: 383250, od: 348390, exOld: 400000 } }
    };
    for (const H of Object.keys(W)) {
      const c = W[H];
      const day = async (iso, js, extra, pre) => {
        const q = await open((pre || "") + H + "/", js); await q.clock.setFixedTime(new Date(iso + "T12:00:00+05:30"));
        const v = { ...c.v, ...extra }, r = await calc(q, H, v);
        r.page = await q.evaluate((v) => {
          for (const k in v) {
            const e = document.getElementById(k);
            if (e) { e.value = v[k]; e.dispatchEvent(new Event("input", { bubbles: true })); }
            else { const b = document.querySelector('.seg[data-seg="' + k + '"] button[data-v="' + v[k] + '"]'); if (b) b.click(); }
          }
          return { h: document.querySelector("#tout h2").textContent, n: (document.getElementById("ny27") || {}).textContent || "" };
        }, v);
        ok(!q.errs.length, H + ": " + q.errs.join("; ")); await q.close(); return r;
      };
      const text = (r) => r.verdict.replace(/<[^>]+>/g, "");
      if (!LIVE) {
        const a = await day("2027-01-31", null, c.on), b = await day("2027-02-01", null, c.on);
        ok(/not settled until the Budget/.test(a.page.n) && /2027-28 \(estimate\)/.test(a.page.h) && /worked at 2026-27 rates/.test(text(a)), H + " on 31 January: " + a.page.n + a.page.h);
        ok(/does not have those rates yet/.test(b.page.n), H + " on 1 February: " + b.page.n); is(JSON.stringify(b.n), JSON.stringify(a.n), H + ": figures must not move on 1 February");
      }
      const p = await day("2027-02-02", on, c.on), e = await day("2027-04-02", enacted, c.on), hi = await day("2027-02-02", on, c.on, "hi/");
      const z = await day("2027-02-02", on, c.base), y = await day("2027-02-02", null, c.base);
      for (const k in c.want) { is(p.n[k], c.want[k], H + " " + k + " on made-up rates"); is(hi.n[k], c.want[k], H + " Hindi " + k); is(e.n[k], c.want[k], H + " " + k + " once enacted"); }
      ok(/not law yet/.test(p.page.n) && /proposed 2027-28 rates, not law/.test(text(p)), H + " proposed wording: " + p.page.n);
      ok(!/proposed|not law|estimate/i.test(e.page.n + e.page.h + JSON.stringify(e)) && /2027-28/.test(e.page.h), H + " enacted wording: " + e.page.n + e.page.h + text(e));
      ok(/2026-27/.test(z.page.h) && !z.page.n, H + ": this year's heading: " + z.page.h + z.page.n); delete z.page; delete y.page; is(JSON.stringify(z), JSON.stringify(y), H + ": this year's answer moved");
    }
  }
  // ---- END round-107 H20, H24
  await br.close(); srv.close();
  console.log("budget_day.js: " + pass + " checks passed, " + fail + " failed (BUDGET block " + (LIVE ? "filled: " + A.NEXT.label : "empty") + ")");
  process.exit(fail ? 1 : 0);
})();
