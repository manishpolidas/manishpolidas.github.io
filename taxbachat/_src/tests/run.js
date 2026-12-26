// Checks calculators against hand-worked cases.   node taxbachat/_src/tests/run.js [part-of-a-file-name] [-v]
// Build first (python3 taxbachat/_src/build.py). Each tests/*.json is:
//   { "page": "income-tax-slab-calculator/",       the page that loads the code
//     "fn": "income-tax-slab-calculator",          TB.calc.<slug>, or "tax.compute", "tax.both", "tax.total" ...
//     "tol": 1,                                    how far a number may be off (default 1 rupee)
//     "cases": [ { "name": "what it checks, and how you worked out the answer",
//                  "in": { field: value },         for TB.calc: the form's defaults overlaid with these
//                  "args": [ ... ],                for tax.* functions that take several arguments
//                  "eval": "JS that returns true, or a message saying what's wrong",
//                  "expect": { "n.total": 97500, "verdict": "~₹97,500", "empty": true } } ] }
// A string that starts with ~ must appear in the value (HTML tags removed).
// "today": "YYYY-MM-DD" on the file pins the page's clock (noon IST) before it loads; on a case, while that case runs.
// Otherwise the clock is TB_TODAY if set (tests/all.py --date), else the real one.
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");
const clock = require("./clock");

const strip = (s) => String(s).replace(/<[^>]+>/g, "").replace(/&nbsp;/g, " ").replace(/&amp;/g, "&").replace(/\s+/g, " ").trim();
const at = (o, p) => p.split(".").reduce((x, k) => (x == null ? undefined : x[k]), o);

(async () => {
  const args = process.argv.slice(2), verbose = args.includes("-v"), filter = args.find((a) => a !== "-v") || "";
  // Allowlists, budgets and language input sets are not test-case files: page_budgets.json, *_known.json, *_ok.json,
  // i18n_cases*.json (read by tests/i18n_lib.js for the language tests).
  const files = fs.readdirSync(__dirname).filter((f) => f.endsWith(".json") && f !== "page_budgets.json" && !/_(known|ok)\.json$/.test(f) && !/^i18n_cases/.test(f) && f.includes(filter)).sort();
  if (!files.length) { console.log("No test files match " + filter); process.exit(1); }
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  let pass = 0, fail = 0;
  for (const f of files) {
    let spec;
    try { spec = JSON.parse(fs.readFileSync(path.join(__dirname, f), "utf8")); }
    catch (e) { console.log("FAIL " + f + ": not valid JSON: " + e.message); fail++; continue; }
    const page = await (await browser.newContext({ serviceWorkers: "block" })).newPage();
    const errs = [];
    page.on("pageerror", (e) => errs.push(e.message));
    page.on("console", (m) => { if (m.type() === "error") errs.push(m.text()); });
    if (spec.today) await page.clock.setFixedTime(clock.at(spec.today));
    const r0 = await page.goto(base + spec.page, { waitUntil: "load" });
    if (!r0 || r0.status() !== 200) { console.log("FAIL " + f + ": " + spec.page + " didn't load"); fail++; await page.close(); continue; }
    await page.waitForTimeout(100);
    // The Ask page fetches its calculator list (tools.json) after load: wait for it, so answers can link calculators.
    await page.waitForFunction(() => !(window.TB && TB.ask) || TB.ask.toolsReady, null, { timeout: 5000 }).catch(() => {});
    // seo-perf PX9: the share card's drawing, the look picker and the notices are in assets/site-extra.js, loaded when idle.
    await page.waitForFunction(() => !(window.TB && TB.extra) || TB.x, null, { timeout: 5000 }).catch(() => {});
    for (const c of spec.cases) {
      if (c.today) await page.clock.setFixedTime(clock.at(c.today));
      const out = await page.evaluate(async ([fn, c]) => {
        try {
          if (c.eval) return { r: await (0, eval)(c.eval) };
          let r;
          if (fn.indexOf("tax.") === 0) {
            const g = TB.tax[fn.slice(4)];
            if (!g) return { err: "TB." + fn + " doesn't exist" };
            r = g.apply(null, c.args || [c.in]);
          } else {
            const g = TB.calc[fn];
            if (!g) return { err: "TB.calc[\"" + fn + "\"] isn't on this page" };
            const form = document.getElementById("tf");
            if (form && TB.T.setRows) TB.T.setRows(c.in || {});
            const v = form ? TB.T.read(form) : { _given: {} };
            Object.keys(c.in || {}).forEach((k) => { v[k] = c.in[k]; v._given[k] = c.in[k] !== "" && c.in[k] != null; });
            r = g(v);
          }
          return { r: JSON.parse(JSON.stringify(r === undefined ? null : r, (k, x) => (x === Infinity ? "Infinity" : x))) };
        } catch (e) { return { err: String((e && e.stack) || e) }; }
      }, [spec.fn || "", c]);
      if (c.today) await page.clock.setFixedTime(spec.today || clock.today ? clock.at(spec.today || clock.today) : new Date());
      const bad = [];
      if (out.err) bad.push(out.err);
      else if (c.eval) { if (out.r !== true) bad.push(typeof out.r === "string" ? out.r : "returned " + JSON.stringify(out.r)); }
      else {
        for (const [p, want] of Object.entries(c.expect || {})) {
          const got = at(out.r, p), tol = c.tol != null ? c.tol : spec.tol != null ? spec.tol : 1;
          let ok;
          if (typeof want === "number") ok = typeof got === "number" && Math.abs(got - want) <= tol;
          else if (typeof want === "string" && want[0] === "~") ok = got != null && strip(typeof got === "string" ? got : JSON.stringify(got)).includes(want.slice(1));
          else ok = JSON.stringify(got) === JSON.stringify(want);
          if (!ok) bad.push(p + ": wanted " + JSON.stringify(want) + ", got " + JSON.stringify(typeof got === "string" ? strip(got) : got));
        }
      }
      if (bad.length) { fail++; console.log("FAIL " + f + " / " + c.name + "\n     " + bad.join("\n     ")); }
      else { pass++; if (verbose) console.log("ok   " + f + " / " + c.name); }
    }
    if (errs.length) { fail++; console.log("FAIL " + f + ": errors on the page\n     " + errs.join("\n     ")); }
    await page.close();
  }
  await browser.close();
  srv.close();
  console.log(pass + " passed, " + fail + " failed");
  process.exit(fail ? 1 : 0);
})();
