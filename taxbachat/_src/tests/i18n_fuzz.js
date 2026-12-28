// Odd input in every numeric field of every translated calculator page, for every built language (tests/i18n_lib.js
// built(); --lang <code> for one): the generic form of tests/hindi_fuzz.js, with its values and in-page helpers
// (tests/input_fuzz.js). Each page opens with the English page's example values; then each numeric field in turn, and
// then all of them at once, is set to blank, 0, -1, 9999999999999, "abc" and, in whole-number fields, 1.5. After every
// change the result panel must not show NaN, Infinity, undefined, "₹-5,000", "−₹0" or "e+" notation, no page error or
// console.error may fire, and the panel must not show English left untranslated: a run of 4 or more Latin-letter
// words in a row (terms in tests/i18n_lib.js KEEP don't count and break a run, letters of any other script and line
// ends break a run). A page with no numeric field gets its date and text fields instead.
// Known gaps: tests/i18n_known/<code>.json, keys "fuzz|slug|field|value|check" ("*" matches any part; field "*all" is
// the all-fields pass, "*none" the example values). They print as SKIP; an entry that no longer matches prints FIXED?.
//   node taxbachat/_src/tests/i18n_fuzz.js [--lang <code>] [slug ...] [--list]      (build first)
// With no --lang, Hindi is left to tests/hindi_fuzz.js (which runs this file with --lang hi).
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");
const F = require("./input_fuzz");
const L = require("./i18n_lib");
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
const english = L.englishRuns;

(async () => {
  const { langs, only, flags } = L.args(process.argv, ["hi"]), listAll = flags.includes("--list");
  const t0 = Date.now();
  const tools = L.TOOLS;
  const jobs = [];
  for (const lg of langs) {
    let slugs = L.calcPages(lg.code);
    if (only.length) slugs = slugs.filter((s) => only.includes(s));
    for (const sl of slugs) { jobs.push([lg.code, sl, null]); (VARIANTS[sl] || []).forEach((v) => jobs.push([lg.code, sl, v])); }
  }
  const { srv, base } = await serve();
  const browser = await chromium.launch({ args: ["--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1"] });
  const fails = [];   // [code, slug, field, value, check, detail]
  let fieldsDone = 0, trials = 0;
  const noFields = [];

  async function onePage([code, slug, extra]) {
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
    const add = (field, value, check, detail) => fails.push([code, slug, tag + field, value, check, detail]);
    try {
      await page.goto(base + code + "/" + slug + "/" + q, { waitUntil: "load" });
      await page.waitForTimeout(150);
      let fields = await page.evaluate(F.setup), textOnly = false;
      if (!fields || !fields.length) { fields = await page.evaluate(setupText); textOnly = true; }
      loading = false;
      loadErrs.splice(0).forEach((e) => add("*load", "example", "error", e));
      if (!fields || !fields.length) { noFields.push(code + "/" + slug); return; }
      const valsFor = (f) => !textOnly ? VALUES.filter((x) => !(x[0] === "1.5" && f.dec)) : f.kind === "date" ? DATE_VALUES : TEXT_VALUES;
      const run = async (idx, field, vals) => {
        const timer = new Promise((res) => setTimeout(() => res("hang"), HANG_MS));
        const rs = await Promise.race([page.evaluate(F.trial, [idx, vals.map((x) => x[1]), true]), timer]);
        if (rs === "hang") { add(field, vals.map((x) => x[0]).join(","), "hang", "no answer in " + HANG_MS / 1000 + "s"); throw new Error("hang"); }
        trials += rs.length;
        rs.forEach((r, j) => {
          const vname = vals[j][0];
          r.errs.forEach((e) => add(field, vname, "error", e.split("\n")[0]));
          F.CHECKS.forEach(([name, re]) => { const m = r.txt.match(re); if (m) add(field, vname, name, F.ctxOf(r.txt, m.index)); });
          const en = english((r.en || []).reduce((s, x) => s.split(x).join("§"), r.txt));
          if (en.length) add(field, vname, "english", en.map((x) => JSON.stringify(x.slice(0, 100))).join(" | "));
        });
      };
      await run(-1, "*none", [["example", ""]]);
      for (let i = 0; i < fields.length; i++) { await run(i, fields[i].id, valsFor(fields[i])); fieldsDone++; }
      if (!textOnly) for (const x of VALUES) await run("all", "*all", [x]);
    } catch (e) {
      if (e.message !== "hang") add("*load", "-", "error", "test could not run the page: " + e.message.split("\n")[0]);
    } finally {
      await ctx.close().catch(() => {});
    }
  }
  const queue = jobs.slice();
  await Promise.all(Array.from({ length: 6 }, async () => { while (queue.length) await onePage(queue.shift()); }));
  await browser.close(); srv.close();

  // one line per distinct (code, slug, field, value, check)
  const known = {}, keys = {};
  for (const lg of langs) { known[lg.code] = L.known(lg.code); keys[lg.code] = Object.keys(known[lg.code]).filter((k) => k.startsWith("fuzz|")); }
  const knownFor = (code, key) => { const p = key.split("|"); return keys[code].find((k) => { const q = k.split("|").slice(1); return q.length === 4 && q.every((x, i) => x === "*" || x === p[i]); }); };
  const seen = new Map();
  fails.forEach((f) => { const k = f.slice(0, 5).join("|"); if (!seen.has(k)) seen.set(k, f[5]); });
  const real = [], skipped = new Map(), hit = {};
  for (const [k, detail] of seen) {
    const code = k.split("|")[0], rest = k.split("|").slice(1).join("|");
    const kk = knownFor(code, rest);
    if (kk) { const h = code + " " + kk; hit[h] = (hit[h] || 0) + 1; if (!skipped.has(h)) skipped.set(h, rest + "  " + detail); }
    else real.push(code + "/" + rest + "  " + detail);
  }
  for (const [h, ex] of skipped) console.log("SKIP " + h + " (" + hit[h] + " hit" + (hit[h] > 1 ? "s" : "") + "): " + known[h.split(" ")[0]][h.slice(h.indexOf(" ") + 1)] + "\n     e.g. " + ex);
  for (const lg of langs) keys[lg.code].filter((k) => !hit[lg.code + " " + k] && (!only.length || only.includes(k.split("|")[1])))
    .forEach((k) => console.log("FIXED? " + lg.code + " " + k + " no longer reproduces: " + known[lg.code][k] + " (remove it from tests/i18n_known/" + lg.code + ".json)"));
  real.slice(0, listAll ? real.length : 60).forEach((l) => console.log("FAIL " + l));
  if (real.length > 60 && !listAll) console.log("... and " + (real.length - 60) + " more (--list for all)");
  console.log("i18n fuzz: " + langs.map((l) => l.code).join(", ") + ": " + jobs.length + " page loads, " + fieldsDone + " fields, " + trials + " trials, " +
    ((Date.now() - t0) / 1000).toFixed(0) + "s" + (noFields.length ? "; no field to fuzz on " + noFields.join(", ") : "") +
    "; " + real.length + " failure(s), " + skipped.size + " known");
  process.exit(real.length || noFields.length ? 1 : 0);
})();
