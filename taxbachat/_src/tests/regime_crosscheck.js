// The same gross salary gives the same new-regime tax on every page that works out tax on a salary, tax year 2026-27.
//   income-tax-calculator      TB.calc (salary only)
//   old-vs-new                 the rendered result (#newTax, #oldTax, #verdict), typed into #gross
//   salary-simulator           the rendered "No planning" new-regime tax, typed into #salary
//   in-hand-salary-calculator  TB.calc with CTC = gross (employer PF and gratuity outside the CTC, PF on the wage
//                              ceiling so no employer PF over ₹7.5 lakh is added to income)
//   advance-tax-calculator     TB.calc, "work it out from my income", salary only, no TDS
//   income-tax-slab-calculator TB.calc on taxable income = gross − the new-regime standard deduction
//   income-tax-on-salary       the hub's salary calculator (spg-calc.js), typed in
//   income-tax-on-*-salary     the static table (data-spg) and the prefilled calculator of each salary page whose
//                              salary is one of the gross values below
// The gross values around the nil-tax line are worked out from static/tax.js as the page loads it (rebateFor().upto +
// TB.tax.L.stdNew, reliefEnd()), so after a Budget they still sit on the line, just over it, inside the marginal-relief
// zone and above it; the surcharge points (₹50 lakh and up) are fixed.
// Checks, for each gross value: every page agrees; absolute values only where they follow from the site's own limits
// (TB.tax.L: stdNew, rebateNew, cess). Then: new-regime tax never falls as gross rises in ₹1,000 steps from ₹5 lakh
// to ₹30 lakh (every page above, all 2,501 steps), take-home on the in-hand calculator never falls over the same
// sweep, and with the full 80C limit (TB.tax.L.c80), old-vs-new names the same cheaper regime (and old-regime tax) as
// the income tax calculator and the salary pages.
// Known bugs are reported as SKIP with a FIXME and don't fail the run (pattern of tests/date_edges.js); once fixed,
// the test says so and the FIXME entry should be removed.
//   node taxbachat/_src/tests/regime_crosscheck.js      (build first)
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");

const SITE = path.join(__dirname, "..", "..");
const TODAY = new Date("2026-12-18T12:00:00+05:30");   // tax year 2026-27, whatever the real clock or TB_TODAY says
// The gross values: set from the site's figures once the first page is open (see grossPoints()).
let GROSS, C80;
const SURCHARGE_POINTS = [5000000, 6000000, 10000000, 25000000, 60000000];   // ₹50 lakh line and above
// From tax.js: nil = the largest gross with nil tax (rebate limit + standard deduction, ₹12,75,000 in 2026-27);
// end = the gross where the rebate's marginal relief runs out (₹13,45,588). Points: well below the line (₹7,75,000),
// on it, ₹1,000 over it, inside the relief zone (₹13,00,000) and in the slabs above it (₹15,00,000).
function grossPoints(F) {
  const nil = F.rebateUpto + F.L.stdNew, end = F.reliefEnd + F.L.stdNew;
  const above = Math.ceil(end / 100000) * 100000 + 100000;
  if (!(nil + 25000 < end)) throw new Error("the marginal-relief zone is under ₹25,000 wide: pick a new point inside it");
  return [nil - 500000, nil, nil + 1000, nil + 25000, above, ...SURCHARGE_POINTS];
}
const SWEEP = []; for (let g = 500000; g <= 3000000; g += 1000) SWEEP.push(g);
const SAL_PAGE = (g) => "income-tax-on-" + (g >= 1e7 ? +(g / 1e7).toFixed(2) + "-crore" : String(+(g / 1e5).toFixed(2)).replace(".", "-") + "-lakh") + "-salary/";

// Known bugs: check key -> note. The check still runs; a pass prints "FIXED?" so the entry can go.
const FIXME = {
  "take-home never falls|in-hand-salary-calculator/": "FIXME: just above ₹12.75 lakh gross the in-hand calculator's yearly take-home falls by about ₹100 for each ₹1,000 more gross (₹12,76,000 to ₹13,45,000, 70 steps). Marginal relief caps the new-regime tax at the income over ₹12 lakh, then 4% cess goes on top (₹1,000 over → ₹1,040 tax), and own PF (6% of gross) rises too. Reviewed 18 Dec 2026: expected, not a bug. Cess applies on top of the marginal-relief tax, and the rising PF is the employee's own saving, so the dip is real; keep this entry so a change in that zone is noticed"
};

// ---- per-page sums, run in the page. Each takes a list of gross values and returns [{g, nw, old?, win?, take?}].
const PAGES = {
  "income-tax-calculator/": (gs, c80) => {
    const C = TB.calc["income-tax-calculator"], F = document.getElementById("tf");
    if (TB.T.setRows) TB.T.setRows({});
    return gs.map((g) => {
      const v = TB.T.read(F);
      v.salary = g; v._given.salary = true;
      if (c80) { v.c80 = c80; v._given.c80 = true; }
      const n = C(v).n;
      return { g, nw: n.newTax, old: n.oldTax, win: n.newTax < n.oldTax ? "new" : n.oldTax < n.newTax ? "old" : "same" };
    });
  },
  "old-vs-new/": (gs, c80) => {
    const rs = (id) => { const t = document.getElementById(id).textContent; return (/[−-]/.test(t) ? -1 : 1) * +(t.replace(/[^\d]/g, "") || 0); };
    const set = (id, x) => { const e = document.getElementById(id); e.value = x; e.dispatchEvent(new Event("input")); };
    document.querySelectorAll("main input").forEach((e) => { if (!/checkbox|radio|hidden/.test(e.type) && e.value) set(e.id, ""); });
    if (c80) set("c80", String(c80));
    return gs.map((g) => {
      set("gross", String(g));
      const vt = document.getElementById("verdict").textContent;
      return { g, nw: rs("newTax"), old: rs("oldTax"), win: /new regime/.test(vt) ? "new" : /old regime/.test(vt) ? "old" : /same/.test(vt) ? "same" : "? " + vt };
    });
  },
  "salary-simulator/": (gs) => {
    const set = (id, x) => { const e = document.getElementById(id); e.value = x; e.dispatchEvent(new Event("input")); };
    document.querySelectorAll("main input").forEach((e) => { if (!/checkbox|radio|hidden/.test(e.type) && e.value) set(e.id, ""); });
    const rs = (t) => +(t.replace(/[^\d]/g, "") || 0);
    return gs.map((g) => {
      set("salary", String(g));
      // "No planning" in the new-regime box; with no tax at all the box shows only the tax (₹0)
      const dl = [...document.querySelectorAll("#nDl dt")].find((d) => d.textContent.trim() === "No planning");
      return { g, nw: rs(dl ? dl.nextElementSibling.textContent : document.getElementById("nTax").textContent) };
    });
  },
  "in-hand-salary-calculator/": (gs) => {
    const C = TB.calc["in-hand-salary-calculator"], F = document.getElementById("tf");
    if (TB.T.setRows) TB.T.setRows({});
    const run = (g, pf) => {
      const v = TB.T.read(F);
      Object.assign(v, { ctc: g, pfIn: false, gratIn: false, pf, regime: "new", state: "" });
      v._given.ctc = true;
      return C(v).n;
    };
    // tax with PF on the wage ceiling (no employer PF over 7.5 lakh to add to income); take-home with PF on full basic
    return gs.map((g) => { const a = run(g, "cap"), b = run(g, "full"); return { g, nw: a.taxNew, take: b.inhandYear, takeTax: b.taxNew, gross: b.gross }; });
  },
  "advance-tax-calculator/": (gs) => {
    const C = TB.calc["advance-tax-calculator"], F = document.getElementById("tf");
    if (TB.T.setRows) TB.T.setRows({});
    return gs.map((g) => {
      const v = TB.T.read(F);
      Object.assign(v, { how: "inc", salary: g, regime: "new", res: "res", tds: 0 });
      v._given.salary = true;
      return { g, nw: C(v).n.net };
    });
  },
  "income-tax-slab-calculator/": (gs) => {
    const C = TB.calc["income-tax-slab-calculator"], F = document.getElementById("tf");
    if (TB.T.setRows) TB.T.setRows({});
    return gs.map((g) => {
      const v = TB.T.read(F);
      Object.assign(v, { inc: g - TB.tax.L.stdNew, regime: "new", res: "res" });
      v._given.inc = true;
      return { g, nw: C(v).n.total };
    });
  },
  "income-tax-on-salary/": (gs, c80) => {
    const set = (id, x) => { const e = document.getElementById(id); e.value = x; e.dispatchEvent(new Event("input")); };
    const s = document.getElementById("spg-set"); s.value = c80 ? "c80" : "none"; s.dispatchEvent(new Event("change"));
    set("spg-oth", "");
    return gs.map((g) => {
      set("spg-sal", String(g));
      const tr = [...document.querySelectorAll("#spg-res tr")].find((r) => /Income tax with/.test(r.textContent));
      const td = tr.querySelectorAll("td"), rs = (t) => +(t.replace(/[^\d]/g, "") || 0);
      const nw = rs(td[0].textContent), old = rs(td[1].textContent);
      return { g, nw, old, win: nw < old ? "new" : old < nw ? "old" : "same" };
    });
  }
};

// A salary page: its static table, and its prefilled calculator as the page shows it on load.
function staticPage(rel) {
  const f = path.join(SITE, rel, "index.html");
  if (!fs.existsSync(f)) return null;
  const html = fs.readFileSync(f, "utf8"), o = {};
  for (const m of html.matchAll(/data-spg="([^"]+)" data-n="(-?\d+)"/g)) o[m[1]] = +m[2];
  return o;
}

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

  // ---- 1. every page, every gross value and the sweep, salary only; and with 80C where a page takes it
  const got = {}, got80 = {}, sweep = {};
  let L;
  {
    const p = await open("income-tax-calculator/");
    const F = await p.evaluate(() => ({ L: TB.tax.L, rebateUpto: TB.tax.rebateFor(TB.tax.YEAR).upto, reliefEnd: TB.tax.reliefEnd(TB.tax.YEAR) }));
    await p.close();
    L = F.L; C80 = L.c80; GROSS = grossPoints(F);
  }
  for (const [rel, fn] of Object.entries(PAGES)) {
    const p = await open(rel);
    got[rel] = await p.evaluate(`(${fn})(${JSON.stringify(GROSS)}, 0)`);
    sweep[rel] = await p.evaluate(`(${fn})(${JSON.stringify(SWEEP)}, 0)`);
    if (["income-tax-calculator/", "old-vs-new/", "income-tax-on-salary/"].includes(rel))
      got80[rel] = await p.evaluate(`(${fn})(${JSON.stringify(GROSS)}, ${C80})`);
    await p.close();
  }
  // salary pages for the gross values that have one: static table and the calculator prefilled on load
  const salPages = [];
  for (const g of GROSS) {
    const rel = SAL_PAGE(g), st = staticPage(rel);
    if (!st) continue;
    salPages.push(rel);
    const p = await open(rel);
    const live = await p.evaluate(() => {
      const rs = (t) => +(t.replace(/[^\d]/g, "") || 0);
      const tr = [...document.querySelectorAll("#spg-res tr")].find((r) => /Income tax with/.test(r.textContent));
      return tr ? rs(tr.querySelectorAll("td")[0].textContent) : null;
    });
    await p.close();
    got[rel + " (table)"] = [{ g, nw: st.tax }];
    got[rel + " (calculator)"] = [{ g, nw: live }];
    got80[rel + " (table)"] = [{ g, old: st["c80.old"], nw: st["c80.new"] != null ? st["c80.new"] : st.tax }];
  }

  const ref = "income-tax-calculator/";
  const at = (rows, g) => (rows || []).find((r) => r.g === g);
  const inr = (n) => "₹" + Number(n).toLocaleString("en-IN");
  const table = [];
  for (const g of GROSS) {
    const want = at(got[ref], g).nw, line = [inr(g)];
    for (const rel of Object.keys(got)) {
      const r = at(got[rel], g);
      if (!r) continue;
      line.push(rel.replace(/\/$/, "").replace("-salary/", "") + "=" + r.nw);
      check("new-regime tax|" + inr(g) + "|" + rel, r.nw === want, rel + " says " + inr(r.nw) + ", " + ref + " says " + inr(want));
    }
    table.push(line.join("  "));
  }

  // ---- 2. absolute values that follow from the site's own limits (TB.tax.L)
  const zeroUpTo = L.stdNew + L.rebateNew;   // 75,000 standard deduction + ₹12 lakh rebate limit = 12,75,000
  for (const g of GROSS.filter((x) => x <= zeroUpTo)) {
    check("nil up to std + rebate|" + inr(g), at(got[ref], g).nw === 0, inr(g) + " gross: " + inr(at(got[ref], g).nw) + ", wanted ₹0 (up to " + inr(zeroUpTo) + ")");
  }
  const g1 = zeroUpTo + 1000, over = g1 - zeroUpTo;    // marginal relief: tax is the income over the rebate limit, plus cess
  check("marginal relief|" + inr(g1), at(got[ref], g1).nw === Math.round(over * (1 + L.cess)),
    inr(g1) + " gross: " + inr(at(got[ref], g1).nw) + ", wanted " + inr(Math.round(over * (1 + L.cess))) + " (" + inr(over) + " over the line plus " + L.cess * 100 + "% cess)");

  // ---- 3. monotonic: new-regime tax on every page; and pages agree at every step of the sweep
  for (const rel of Object.keys(sweep)) {
    const rows = sweep[rel], drops = [], diffs = [];
    for (let i = 1; i < rows.length; i++) if (rows[i].nw < rows[i - 1].nw) drops.push(inr(rows[i - 1].g) + " " + inr(rows[i - 1].nw) + " → " + inr(rows[i].g) + " " + inr(rows[i].nw));
    check("tax never falls|" + rel, !drops.length, rel + ": " + drops.length + " drops, first " + drops.slice(0, 3).join("; "));
    if (rel !== ref) {
      rows.forEach((r, i) => { if (r.nw !== sweep[ref][i].nw) diffs.push(inr(r.g) + ": " + inr(r.nw) + " vs " + inr(sweep[ref][i].nw)); });
      check("sweep agrees|" + rel, !diffs.length, rel + " differs from " + ref + " at " + diffs.length + " of " + rows.length + " steps, first " + diffs.slice(0, 3).join("; "));
    }
  }
  // take-home on the in-hand calculator never falls as gross rises
  {
    const rows = sweep["in-hand-salary-calculator/"], drops = [];
    for (let i = 1; i < rows.length; i++) if (rows[i].take < rows[i - 1].take) drops.push(rows[i]);
    const first = drops[0], prev = first && rows[rows.indexOf(first) - 1], last = drops[drops.length - 1];
    check("take-home never falls|in-hand-salary-calculator/", !drops.length, !drops.length ? "" :
      drops.length + " of " + (rows.length - 1) + " ₹1,000 steps lower the yearly take-home, from " + inr(first.g) + " to " + inr(last.g) +
      " gross; e.g. " + inr(prev.g) + " → " + inr(first.g) + ": take-home " + inr(prev.take) + " → " + inr(first.take) +
      " (tax " + inr(prev.takeTax) + " → " + inr(first.takeTax) + ")");
  }

  // ---- 4. the full 80C limit (₹1.5 lakh), old regime: old-vs-new's verdict (and old-regime tax) matches the income tax calculator
  const t80 = [];
  for (const g of GROSS) {
    const a = at(got80[ref], g);
    t80.push(inr(g) + "  new " + inr(a.nw) + "  old " + inr(a.old) + "  cheaper: " + a.win);
    for (const rel of Object.keys(got80)) {
      if (rel === ref) continue;
      const b = at(got80[rel], g);
      if (!b) continue;
      if (b.win) check("80C verdict|" + inr(g) + "|" + rel, b.win === a.win, rel + " says " + b.win + ", " + ref + " says " + a.win + " (old " + inr(b.old) + " vs " + inr(a.old) + ", new " + inr(b.nw) + " vs " + inr(a.nw) + ")");
      check("80C old-regime tax|" + inr(g) + "|" + rel, b.old === a.old, rel + " old regime " + inr(b.old) + ", " + ref + " " + inr(a.old));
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
      else console.log("FIXED? " + r.key.replace(/\|/g, " / ") + "\n     " + fx + "\n     It passes now: remove its FIXME entry in tests/regime_crosscheck.js.");
    } else if (!r.ok) { fails++; console.log("FAIL " + r.key.replace(/\|/g, " / ") + ": " + r.detail); }
  }
  Object.keys(FIXME).filter((k) => !seen.has(k)).forEach((k) => console.log("FIXME entry matches no check (remove it): " + k));
  if (process.argv.includes("-v")) {
    console.log("\nNew-regime tax, salary only:\n  " + table.join("\n  "));
    console.log("\nWith " + inr(C80) + " 80C (income-tax-calculator):\n  " + t80.join("\n  "));
    console.log("\nSalary pages compared: " + salPages.join(", "));
  }
  console.log(`regime cross-check: ${Object.keys(PAGES).length} pages + ${salPages.length} salary pages, ${GROSS.length} gross values, ` +
    `${SWEEP.length}-step sweep; ${results.length} checks, ${fails} failed, ${skipped} known-bug checks skipped (FIXME above)`);
  process.exit(fails ? 1 : 0);
})();
