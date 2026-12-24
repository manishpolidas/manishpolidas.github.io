// Shared helpers for the language tests (tests/i18n_parity.js, tests/i18n_fuzz.js, tests/i18n_runtime.js): which
// languages are built, their translated calculator pages, the input sets, and the checks for English left in a page.
// Not a test itself (no "test" in tests/all.py picks it up: it has no top-level run).
const fs = require("fs"), path = require("path");
const SITE = path.resolve(__dirname, "../..");
const TOOLS = JSON.parse(fs.readFileSync(path.join(SITE, "tools.json"), "utf8")).tools;

// LANGS of tools/i18n/__init__.py, read from the file: [{code, tag, dir, iso15924}], English left out.
function langs() {
  const src = fs.readFileSync(path.join(__dirname, "../tools/i18n/__init__.py"), "utf8");
  return [...src.matchAll(/dict\(code="([\w-]+)", tag="([^"]+)",[^\n]*?iso15924="(\w+)", dir="(\w+)"/g)]
    .map((m) => ({ code: m[1], tag: m[2], iso15924: m[3], dir: m[4] })).filter((x) => x.code !== "en");
}

// The built languages: a code from LANGS with a folder in the built site that has at least one calculator page.
function built() {
  return langs().filter((l) => calcPages(l.code).length);
}

// The calculator slugs a language has a page for (folders <code>/<slug>/ with an index.html whose slug is a
// calculator: in tools.json, or old-vs-new).
const CALC = new Set(TOOLS.map((t) => t.slug).concat(["old-vs-new"]));
function calcPages(code) {
  const dir = path.join(SITE, code);
  if (!fs.existsSync(dir)) return [];
  return fs.readdirSync(dir).filter((d) => CALC.has(d) && fs.existsSync(path.join(dir, d, "index.html"))).sort();
}

// --lang <code> (repeatable, or comma-separated) and the other arguments (slugs). With no --lang: every built
// language but those in `own` (a language with its own runner, such as Hindi's tests/hindi.js, which tests/all.py
// already runs: so the same pages are not opened twice in a full run; --lang hi still runs them here).
function args(argv, own) {
  const a = argv.slice(2), lang = [], rest = [];
  for (let i = 0; i < a.length; i++) {
    if (a[i] === "--lang") lang.push(...String(a[++i] || "").split(",").filter(Boolean));
    else if (a[i].startsWith("--lang=")) lang.push(...a[i].slice(7).split(",").filter(Boolean));
    else rest.push(a[i]);
  }
  const all = built();
  const bad = lang.filter((c) => !all.some((l) => l.code === c));
  if (bad.length) { console.log("Not a built language: " + bad.join(", ") + " (built: " + all.map((l) => l.code).join(", ") + ")"); process.exit(1); }
  const dflt = all.filter((l) => !(own || []).includes(l.code));
  if (!lang.length && dflt.length < all.length) console.log("(" + all.filter((l) => !dflt.includes(l)).map((l) => l.code).join(", ") + " left to its own test; --lang to include)");
  return { langs: lang.length ? all.filter((l) => lang.includes(l.code)) : dflt, only: rest.filter((x) => !x.startsWith("--")), flags: rest.filter((x) => x.startsWith("--")) };
}

// The example values of a calculator (tools.json), as a query string.
const ex = (s) => { const t = TOOLS.find((x) => x.slug === s); return Object.entries((t && t.example) || {}).map(([k, v]) => k + "=" + encodeURIComponent(v)).join("&"); };

// A `const CASES = {...};` block in a test file (they run on load, so they are read, not required).
function casesBlock(file) {
  const src = fs.readFileSync(file, "utf8");
  const i = src.search(/(?:const|let|var)\s+CASES\s*=\s*\{/);
  if (i < 0) return null;
  const j = src.indexOf("\n};", i);
  if (j < 0) return null;
  try { return new Function("ex", "tools", "TOOLS", src.slice(i, j + 3).replace(/^(?:const|let|var)\s+CASES\s*=/, "return"))(ex, TOOLS, TOOLS); }
  catch (e) { console.log("WARN " + path.basename(file) + ": its CASES block could not be read (" + e.message + ")"); return null; }
}
// A data file of cases: module.exports = {slug: [...]} with no browser in it.
function casesModule(file) {
  const src = fs.readFileSync(file, "utf8");
  if (!/module\.exports/.test(src) || /chromium|playwright/.test(src)) return null;
  try { return require(file); } catch (e) { return null; }
}

// Every input set: slug -> [query, ...] (unique, in order). tests/i18n_cases.json ("@example" = the example values),
// then the CASES of tests/hindi.js and tests/hindi_*.js (input sets added there by the Hindi agents count for every
// language), then tests/i18n_cases_<anything>.json (more sets, add-only, one file per contributor if wanted).
function cases() {
  const out = {};
  const add = (o) => {
    for (const [k, v] of Object.entries(o || {})) {
      if (k.startsWith("_") || !Array.isArray(v)) continue;
      const list = out[k] || (out[k] = []);
      for (const q of v) { const x = q === "@example" ? ex(k) : String(q); if (!list.includes(x)) list.push(x); }
    }
  };
  add(JSON.parse(fs.readFileSync(path.join(__dirname, "i18n_cases.json"), "utf8")));
  for (const f of fs.readdirSync(__dirname).sort()) {
    const p = path.join(__dirname, f);
    if (/^hindi(_[\w-]+)?\.js$/.test(f) && !/fuzz/.test(f)) add(casesModule(p) || casesBlock(p));
    else if (/^i18n_cases_[\w-]+\.json$/.test(f)) add(JSON.parse(fs.readFileSync(p, "utf8")));
  }
  return out;
}

// Known gaps of a test for a language: tests/i18n_known/<code>.json, {"<test>|slug|...": "why"} (keys starting "_"
// are notes). Hindi's fuzz gaps may also be in tests/hindi_fuzz_known.json (keys without the "fuzz|").
function known(code) {
  const f = path.join(__dirname, "i18n_known", code + ".json"), out = {};
  if (fs.existsSync(f)) Object.assign(out, JSON.parse(fs.readFileSync(f, "utf8")));
  const h = path.join(__dirname, "hindi_fuzz_known.json");
  if (code === "hi" && fs.existsSync(h)) for (const [k, v] of Object.entries(JSON.parse(fs.readFileSync(h, "utf8")))) if (!k.startsWith("_")) out["fuzz|" + k] = v;
  return out;
}

// Latin words a translated page may keep: section numbers, acronyms, form names, brands, units (as tests/hindi.js and
// tests/hindi_fuzz.js allow for Hindi). Text in brackets is allowed too (the English term after the local one).
const KEEP = /\b(?:80[A-Z]{1,6}|10\([0-9A-Za-z]+\)|1[0-9]{2}[A-Z]{0,3}|234[ABC]|87A|TDS|TCS|HRA|PF|NPS|CTC|DA|EPF|EPFO|VPF|PPF|ELSS|LTA|PAN|EMI|GST|ITR(?:-\d)?|Form|FD|RD|UPI|AIS|TIS|CSV|PDF|Excel|WhatsApp|TaxBachat|SIP|ULIP|NSC|SCSS|STCG|LTCG|CG|AY|FY|ESOP|RSU|NRI|HUF|CA|SBI|RBI|lakh|crore|rebate|surcharge|cess)\b/g;
// A letter of a script other than Latin (as tools/i18n/engine.py native()).
const NATIVE = /(?![\u0000-\u02FF])\p{L}/u;
const native = (s) => NATIVE.test(s);
// A text node left in English: 4+ Latin letters once the kept words and bracketed terms are out, and no native letter.
const englishNode = (t) => /[A-Za-z]{4,}/.test(t.replace(KEEP, "").replace(/\([^)]*\)/g, "")) && !native(t);
// Runs of 4 or more Latin words in a row in a block of text (native letters and line ends break a run).
const RUN = /[A-Za-z][A-Za-z'’]*(?:[^A-Za-z\n\u0300-\uFFFF§]+[A-Za-z][A-Za-z'’]*){3,}/g;
const englishRuns = (txt) => (txt.replace(/https?:\/\/\S+/g, "§").replace(KEEP, "§").match(RUN) || []).map((s) => s.trim());
// The figures in a text: amounts, numbers and percentages, sorted (years like 2026-27 left out by the caller).
const nums = (s) => (s.match(/[−-]?₹\d(?:[\d,]*\d)?(?:\.\d+)?|\d+(?:\.\d+)?%?/g) || []).sort().join(" ");

module.exports = { SITE, TOOLS, langs, built, calcPages, args, ex, cases, known, KEEP, native, englishNode, englishRuns, nums };
