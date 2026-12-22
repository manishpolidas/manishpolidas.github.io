// Odd input in every numeric field of every Hindi calculator page (each folder under hi/ with an index.html, which are
// the PAGES of tools/calc_hi.py). Like tests/input_fuzz.js, and with its in-page helpers: each page opens with the
// English page's example values; then each numeric field in turn, and then all of them at once, is set to blank, 0, -1,
// 9999999999999, "abc" and, in whole-number fields, 1.5. After every change the result panel must not show NaN,
// Infinity, undefined, "₹-5,000", "−₹0" or "e+" notation, no page error or console.error may fire, and the panel must
// not show English left untranslated: a run of 4 or more Latin-letter words in a row (terms in KEEP don't count and
// break a run, Devanagari and line ends break a run, figures and punctuation don't).
// A page with no numeric field (tax-year-converter: a date and a financial year) gets its date and text fields instead,
// each with values of its own kind (TEXT_VALUES, DATE_VALUES). A page in VARIANTS is also opened with each extra link
// there, so fields that matter only after a choice (the financial-year box) are fuzzed too. Messages that change with
// the date: run it with TB_TODAY=YYYY-MM-DD (tests/clock.js).
// Known gaps are in tests/hindi_fuzz_known.json, keyed "slug|field|value|check" ("*" matches any part; field "*all" is
// the all-fields pass, "*none" the example values). They print as SKIP; an entry that no longer matches prints "FIXED?".
//   node taxbachat/_src/tests/hindi_fuzz.js [slug ...]      (build first)   --list: print every failure
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");
const F = require("./input_fuzz");
const SITE = path.resolve(__dirname, "../..");
const KNOWN_FILE = path.join(__dirname, "hindi_fuzz_known.json");
const HANG_MS = 20000;

const VALUES = F.VALUES.filter((v) => v[0] !== "1,00,000");   // the lakh-comma check is input_fuzz.js's job
const TEXT_VALUES = [["blank", ""], ["abc", "abc"], ["-1", "-1"], ["huge", "9999999999999"], ["fy", "2021-22"], ["fy-old", "1995-96"],
  ["fy-future", "2030-31"], ["fy-long", "FY 2024-2025"], ["fy-gap", "2021-23"]];
const DATE_VALUES = [["blank", ""], ["31-mar-2026", "2026-03-31"], ["1-apr-2026", "2026-04-01"], ["2022", "2022-07-15"],
  ["1999", "1999-12-31"], ["2030", "2030-06-01"], ["2025", "2025-11-30"]];
const VARIANTS = { "tax-year-converter": ["by=fy&fy=2021-22"] };
// Like input_fuzz.js setup(), for a page with no numeric field: its text and date fields.
function setupText() {
  const form = document.querySelector("#tf");
  if (!form) return null;
  const els = [...form.querySelectorAll("input[id]")].filter((el) => !el.disabled && !el.readOnly &&
    (el.type === "date" || el.type === "text" && el.getAttribute("data-kind") === "text"));
  window.__fzF = els;
  window.__fzBase = els.map((e) => e.value);
  return els.map((e) => ({ id: e.id, kind: e.type === "date" ? "date" : "text" }));
}
// Latin words a Hindi page may keep: acronyms, form and section names, brands, units.
const KEEP = /\b(?:80[A-Z]{1,6}|10\([0-9A-Za-z]+\)|1[0-9]{2}[A-Z]{0,3}|234[ABC]|87A|TDS|TCS|HRA|PF|NPS|CTC|DA|EPF|EPFO|VPF|PPF|ELSS|LTA|PAN|EMI|GST|ITR(?:-\d)?|Form|FD|RD|UPI|AIS|TIS|CSV|PDF|Excel|WhatsApp|TaxBachat|SIP|ULIP|NSC|SCSS|STCG|LTCG|CG|AY|FY|ESOP|RSU|NRI|HUF|CA|SBI|RBI|lakh|crore|rebate|surcharge|cess)\b/g;
const RUN = /[A-Za-z][A-Za-z'’]*(?:[^A-Za-z\u0900-\u097F§\n]+[A-Za-z][A-Za-z'’]*){3,}/g;
const english = (txt) => (txt.replace(KEEP, "§").match(RUN) || []).map((s) => s.trim());

const known = fs.existsSync(KNOWN_FILE) ? JSON.parse(fs.readFileSync(KNOWN_FILE, "utf8")) : {};
const knownKeys = Object.keys(known).filter((k) => !k.startsWith("_"));
const knownFor = (key) => { const p = key.split("|"); return knownKeys.find((k) => { const q = k.split("|"); return q.length === 4 && q.every((x, i) => x === "*" || x === p[i]); }); };

(async () => {
  const args = process.argv.slice(2), listAll = args.includes("--list"), only = args.filter((a) => !a.startsWith("--"));
  const t0 = Date.now();
  const hiDir = path.join(SITE, "hi"), tools = JSON.parse(fs.readFileSync(path.join(SITE, "tools.json"), "utf8")).tools;
  let slugs = fs.readdirSync(hiDir).filter((d) => fs.existsSync(path.join(hiDir, d, "index.html")));
  if (only.length) slugs = slugs.filter((s) => only.includes(s));
  const { srv, base } = await serve();
  const browser = await chromium.launch({ args: ["--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1"] });
  const fails = [];   // [slug, field, value, check, detail]
  let fieldsDone = 0, trials = 0;
  const noFields = [];

  async function onePage(job) {
    const [slug, extra] = Array.isArray(job) ? job : [job, null];
    const ctx = await browser.newContext({ serviceWorkers: "block" });
    await ctx.addInitScript(F.init);
    const page = await ctx.newPage();
    const loadErrs = [];
    let loading = true;
    page.on("pageerror", (e) => { if (loading) loadErrs.push("page error: " + e.message); });
    page.on("console", (m) => { if (loading && m.type() === "error" && !/Failed to load resource|ERR_NAME_NOT_RESOLVED/.test(m.text())) loadErrs.push("console: " + m.text().slice(0, 200)); });
    const t = tools.find((x) => x.slug === slug) || {};
    const q = extra ? "?" + extra : t.example && Object.keys(t.example).length ? "?" + new URLSearchParams(t.example).toString() : "";
    const tag = extra ? "?" + extra + " " : "";
    const add = (field, value, check, detail) => fails.push([slug, tag + field, value, check, detail]);
    try {
      await page.goto(base + "hi/" + slug + "/" + q, { waitUntil: "load" });
      await page.waitForTimeout(150);
      let fields = await page.evaluate(F.setup), textOnly = false;
      if (!fields || !fields.length) { fields = await page.evaluate(setupText); textOnly = true; }
      loading = false;
      loadErrs.splice(0).forEach((e) => add("*load", "example", "error", e));
      if (!fields || !fields.length) { noFields.push(slug); return; }
      const valsFor = (f) => !textOnly ? VALUES.filter((x) => !(x[0] === "1.5" && f.dec)) : f.kind === "date" ? DATE_VALUES : TEXT_VALUES;
      // settle: the Hindi table translates new text in a MutationObserver; wait two frames so slower panels are in too
      const run = async (idx, field, vals) => {
        const timer = new Promise((res) => setTimeout(() => res("hang"), HANG_MS));
        const rs = await Promise.race([page.evaluate(F.trial, [idx, vals.map((x) => x[1]), true]), timer]);
        if (rs === "hang") { add(field, vals.map((x) => x[0]).join(","), "hang", "no answer in " + HANG_MS / 1000 + "s"); throw new Error("hang"); }
        trials += rs.length;
        rs.forEach((r, j) => {
          const vname = vals[j][0];
          r.errs.forEach((e) => add(field, vname, "error", e.split("\n")[0]));
          F.CHECKS.forEach(([name, re]) => { const m = r.txt.match(re); if (m) add(field, vname, name, F.ctxOf(r.txt, m.index)); });
          const en = english(r.txt);
          if (en.length) add(field, vname, "english", en.map((x) => JSON.stringify(x.slice(0, 100))).join(" | "));
        });
      };
      await run(-1, "*none", [["example", ""]]);
      for (let i = 0; i < fields.length; i++) {
        const f = fields[i];
        await run(i, f.id, valsFor(f));
        fieldsDone++;
      }
      if (!textOnly) for (const x of VALUES) await run("all", "*all", [x]);
    } catch (e) {
      if (e.message !== "hang") add("*load", "-", "error", "test could not run the page: " + e.message.split("\n")[0]);
    } finally {
      await ctx.close().catch(() => {});
    }
  }
  const queue = slugs.concat(...slugs.map((sl) => (VARIANTS[sl] || []).map((v) => [sl, v])));
  await Promise.all(Array.from({ length: 6 }, async () => { while (queue.length) await onePage(queue.shift()); }));
  await browser.close(); srv.close();

  // one line per distinct (slug, field, value, check), and for English one per distinct string on a page
  const seen = new Map();
  fails.forEach((f) => { const k = f.slice(0, 4).join("|"); if (!seen.has(k)) seen.set(k, f[4]); });
  const real = [], skipped = new Map(), hit = {};
  for (const [k, detail] of seen) {
    const kk = knownFor(k);
    if (kk) { hit[kk] = (hit[kk] || 0) + 1; if (!skipped.has(kk)) skipped.set(kk, k + "  " + detail); }
    else real.push(k + "  " + detail);
  }
  for (const [kk, ex] of skipped) console.log("SKIP " + kk + " (" + hit[kk] + " hit" + (hit[kk] > 1 ? "s" : "") + "): " + known[kk] + "\n     e.g. " + ex);
  knownKeys.filter((k) => !hit[k] && (!only.length || only.includes(k.split("|")[0]))).forEach((k) => console.log("FIXED? " + k + " no longer reproduces: " + known[k] + " (remove it from hindi_fuzz_known.json)"));
  real.slice(0, listAll ? real.length : 60).forEach((l) => console.log("FAIL " + l));
  if (real.length > 60 && !listAll) console.log("... and " + (real.length - 60) + " more (--list for all)");
  console.log("hindi fuzz: " + slugs.length + " pages (" + slugs.join(", ") + "), " + fieldsDone + " fields, " + trials + " trials, " +
    ((Date.now() - t0) / 1000).toFixed(0) + "s" + (noFields.length ? "; no field to fuzz on " + noFields.join(", ") : "") +
    "; " + real.length + " failure(s), " + skipped.size + " known");
  process.exit(real.length || noFields.length ? 1 : 0);
})();
