// Odd input in every numeric field of every calculator in tools.json. Each page opens with its example values; then
// each numeric field in turn (the others kept at the example) is set to: blank, 0, -1, 9999999999999, "abc",
// "1,00,000" and, in whole-number fields, 1.5. Then all numeric fields at once get each value. After every change the
// result panel (#tout, or the .out panel on old-vs-new and the salary simulator) must not show NaN, Infinity,
// undefined, "₹-5,000", "−₹0", a negative figure where a minus makes no sense (see NEG_OK) or "e+" notation, and no
// page error or console.error may fire (tools.js catches a calc() that throws and logs it). "1,00,000" must give the
// same panel as "100000" (TB.tax.parse drops commas). A change with no answer in HANG_MS is a hang. Pages run
// WORKERS at a time; no request leaves the machine. About 1.5 minutes alone, longer inside tests/all.py.
// Known bugs are in tests/input_fuzz_known.json, keyed "slug|field|value|check" ("*" matches any part; field "*all"
// is the all-fields pass). They print as SKIP and don't fail the run; an entry that no longer matches prints "FIXED?"
// so it can go.
//   node taxbachat/_src/tests/input_fuzz.js [slug ...]      (build first)   --list: print every failure, not just the first few
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");
const SITE = path.resolve(__dirname, "../..");
const KNOWN_FILE = path.join(__dirname, "input_fuzz_known.json");
const WORKERS = 6, HANG_MS = 20000;

const VALUES = [["blank", ""], ["0", "0"], ["-1", "-1"], ["huge", "9999999999999"], ["abc", "abc"], ["1,00,000", "1,00,000"], ["1.5", "1.5"]];
const CHECKS = [
  ["NaN", /\bNaN\b/], ["Infinity", /Infinity|∞/], ["undefined", /\bundefined\b/],
  ["₹- (sign after the ₹)", /₹\s?[-−]\s?\d/], ["−₹0 (minus zero)", /[-−]₹\s?0(?![\d,])/], ["e+ notation", /\d[eE][+-]?\d/]
];
// "−₹5,000" is how the site writes a deduction, a loss or a shortfall, so a minus before ₹ fails only when (1) its
// line's label (the text with the figures taken out) never shows a minus with the example values, and (2) the text just
// before it isn't in NEG_OK below: places where a negative figure means something (a loss, a deduction row, a
// difference, a shortfall). "Tax payable −₹2" fails; "Exempt −₹50,00,000", shown with the example too, does not.
const NEG_OK = [
  [/./, /\b(loss|gain or loss|Gain|Profit|Capital gain|Your actual profit|Profit you declare|Net amount|net|Family, net|Both)\s*$/i],
  [/./, /(Less|TDS|TDS and advance tax paid|TDS by [a-z ]+|Tax \(TDS\) now|Bonus repaid|PF|Professional tax|Notice shortfall|Taken as employer NPS|Tax on the bonus, with cess|What these shares cost you|Taken out at \d+|Loan left|Tax on the sale|Charges and GST on them|Credit reversed[^₹]*|Net saving|Monthly saving[^₹]*)\s*$/],
  [/./, /(\bLess [^₹]*|\bgain[^₹]{0,15}|show less:)\s*$/i],
  [/./, /(vs|less|left to spend|total wealth|together they add|minus is less tax\)[^₹]*|\(most\)|₹[\d,]+|—|crore 0|Rent and invest|New regime|Old regime)\s*$/i],
  [/^(pro-scenario-compare|salary-hike-calculator|freelancer-tax-calculator|parents-tax-planner|vehicle-loan-balance-transfer-calculator)$/, /./]   // differences and plans: any sign
];
function negatives(txt) {
  const out = [], re = /[-−]₹\s?(?!0(?![\d,]))\d/g;   // −₹0 has a check of its own
  let m;
  while ((m = re.exec(txt))) {
    const lineStart = txt.lastIndexOf("\n", m.index - 1) + 1;
    let lab = txt.slice(lineStart, m.index).trim();
    if (!lab) { const prev = txt.slice(0, Math.max(0, lineStart - 1)); lab = prev.slice(prev.lastIndexOf("\n") + 1).trim(); }
    out.push([lab.replace(/[₹\d,.]+/g, "#").replace(/\s+/g, " ").slice(-60), m.index, txt.slice(Math.max(0, m.index - 80), m.index).replace(/\s+/g, " ")]);
  }
  return out;
}
const negOk = (slug, before) => NEG_OK.some(([s, b]) => s.test(slug) && b.test(before));

// ---- in the page
function init() {
  window.__fz = [];
  const ce = console.error.bind(console);
  console.error = (...a) => { window.__fz.push("console.error: " + a.map((x) => (x && x.stack) || String(x)).join(" ").slice(0, 300)); ce(...a); };
  window.addEventListener("error", (e) => window.__fz.push("page error: " + (e.message || e)));
  window.addEventListener("unhandledrejection", (e) => window.__fz.push("unhandled rejection: " + ((e.reason && e.reason.message) || e.reason)));
}
function setup() {
  const form = document.querySelector("#tf") || document.querySelector("#cf") || document.querySelector("#sf");
  if (!form) return null;
  const SKIP = ["checkbox", "radio", "date", "hidden", "file", "search", "button", "submit", "range", "color", "month", "time", "email", "url", "tel"];
  const els = [...form.querySelectorAll("input[id]")].filter((el) => !SKIP.includes(el.type) && !el.disabled && !el.readOnly &&
    (!el.getAttribute("data-kind") || el.getAttribute("data-kind") === "num"));
  window.__fzF = els;
  window.__fzBase = els.map((e) => e.value);
  return els.map((e) => ({ id: e.id, dec: e.hasAttribute("data-dec") || e.type === "number" && e.step !== "" && e.step !== "1" }));
}
async function trial(arg) {
  // one field (or "all", or -1 for none) through a list of values; the example values are put back at the end
  const [idx, vals, settle] = arg, els = window.__fzF, base = window.__fzBase;
  const wait = (ms) => new Promise((r) => setTimeout(r, ms));
  const tick = settle ? () => new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r))).then(() => wait(100)) : () => wait(0);
  const set = (el, v) => { el.value = v; el.dispatchEvent(new Event("input", { bubbles: true })); };
  const panel = () => {
    const out = document.querySelector("#tout") || document.querySelector(".plate.out") || document.querySelector(".out");
    const parts = [out, document.getElementById("plans")].filter((e) => e && !e.hidden);
    return parts.map((e) => e.innerText).join("\n").replace(/[ \t]+/g, " ").trim();
  };
  const res = [];
  for (const val of vals) {
    window.__fz = [];
    if (idx === "all") els.forEach((el) => set(el, val)); else if (idx !== -1) set(els[idx], val);
    await tick();
    res.push({ txt: panel(), errs: window.__fz.slice(),
      // text a translated page marks as English on purpose (i18n_fuzz.js leaves it out of its language check)
      en: [...document.querySelectorAll("#tout [lang^=en],.out [lang^=en],#plans [lang^=en]")].map((e) => (e.innerText || "").replace(/[ \t]+/g, " ").trim()).filter(Boolean) });
  }
  if (idx === "all") els.forEach((el, i) => set(el, base[i])); else if (idx !== -1) set(els[idx], base[idx]);
  await tick();
  window.__fz = [];
  return res;
}

// ---- driver
const known = fs.existsSync(KNOWN_FILE) ? JSON.parse(fs.readFileSync(KNOWN_FILE, "utf8")) : {};
const knownKeys = Object.keys(known).filter((k) => !k.startsWith("_"));
const knownHit = {};
function knownFor(key) {
  const p = key.split("|");
  return knownKeys.find((k) => { const q = k.split("|"); return q.length === 4 && q.every((x, i) => x === "*" || x === p[i]); });
}

// tests/hindi_fuzz.js reuses the page-side helpers and checks; the run below starts only when this file is run itself
module.exports = { VALUES, CHECKS, init, setup, trial, ctxOf };
if (require.main === module) (async () => {
  const args = process.argv.slice(2), listAll = args.includes("--list"), only = args.filter((a) => !a.startsWith("--"));
  const t0 = Date.now();
  let tools = JSON.parse(fs.readFileSync(path.join(SITE, "tools.json"), "utf8")).tools;
  if (only.length) tools = tools.filter((t) => only.includes(t.slug));
  const { srv, base } = await serve();
  // no request leaves the machine: every host but the local server fails to resolve
  const browser = await chromium.launch({ args: ["--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1"] });
  const fails = [];   // [slug, field, value, check, detail]
  let pagesDone = 0, fieldsDone = 0, trials = 0, noFields = [];
  const queue = tools.slice();

  async function onePage(t) {
    const ctx = await browser.newContext({ serviceWorkers: "block" });
    await ctx.addInitScript(init);
    const page = await ctx.newPage();
    const loadErrs = [];
    let loading = true;   // after load, the page's own hooks (init) catch errors and tie them to the input that caused them
    page.on("pageerror", (e) => { if (loading) loadErrs.push("page error: " + e.message); });
    page.on("console", (m) => { if (loading && m.type() === "error" && !/Failed to load resource|ERR_NAME_NOT_RESOLVED/.test(m.text())) loadErrs.push("console: " + m.text().slice(0, 200)); });
    const q = t.example && Object.keys(t.example).length ? "?" + new URLSearchParams(t.example).toString() : "";
    const add = (field, value, check, detail) => fails.push([t.slug, field, value, check, detail]);
    try {
      await page.goto(base + t.slug + "/" + q, { waitUntil: "load" });
      await page.waitForTimeout(150);
      const F = await page.evaluate(setup);
      loading = false;
      loadErrs.splice(0).forEach((e) => add("*load", "example", "error", e));
      if (!F || !F.length) { noFields.push(t.slug); return; }
      let baseNeg = null;
      // vals: [[name, value]]; returns the panel text for each
      const run = async (idx, field, vals, settle) => {
        const timer = new Promise((res) => setTimeout(() => res("hang"), HANG_MS));
        const rs = await Promise.race([page.evaluate(trial, [idx, vals.map((x) => x[1]), settle]), timer]);
        if (rs === "hang") { add(field, vals.map((x) => x[0]).join(","), "hang", "no answer in " + HANG_MS / 1000 + "s"); throw new Error("hang"); }
        trials += rs.length;
        rs.forEach((r, j) => {
          const vname = vals[j][0];
          r.errs.concat(loadErrs.splice(0)).forEach((e) => add(field, vname, "error", e.split("\n")[0]));
          CHECKS.forEach(([name, re]) => { const m = r.txt.match(re); if (m) add(field, vname, name, ctxOf(r.txt, m.index)); });
          const neg = negatives(r.txt);
          if (baseNeg) for (const [lab, i, before] of neg) if (!baseNeg.has(lab) && !negOk(t.slug, before)) { add(field, vname, "negative ₹", ctxOf(r.txt, i)); break; }
          if (!baseNeg) baseNeg = new Set(neg.map((x) => x[0]));
        });
        return rs.map((r) => r.txt);
      };
      await run(-1, "*none", [["example", ""]]);
      for (let i = 0; i < F.length; i++) {
        const f = F[i], vals = VALUES.filter((x) => !(x[0] === "1.5" && f.dec)).concat([["100000", "100000"]]);
        const txt = await run(i, f.id, vals);
        let lakh = txt[vals.findIndex((x) => x[0] === "1,00,000")], plain = txt[txt.length - 1];
        // the two must match; text a page fills in a frame later can differ between quick reads, so read again slowly first
        if (lakh !== plain) [lakh, plain] = await run(i, f.id, [["1,00,000", "1,00,000"], ["100000", "100000"]], true);
        if (lakh !== plain) add(f.id, "1,00,000", "lakh commas", "panel differs from 100000: " + diffOf(lakh, plain));
        fieldsDone++;
      }
      for (const x of VALUES) await run("all", "*all", [x]);   // one call each, so a hang names its value
    } catch (e) {
      if (e.message !== "hang") add("*load", "-", "error", "test could not run the page: " + e.message.split("\n")[0]);
    } finally {
      pagesDone++;
      await ctx.close().catch(() => {});
    }
  }
  await Promise.all(Array.from({ length: WORKERS }, async () => { while (queue.length) await onePage(queue.shift()); }));
  await browser.close(); srv.close();

  // one line per distinct (slug, field, value, check); keep the first detail
  const seen = new Map();
  fails.forEach((f) => { const k = f.slice(0, 4).join("|"); if (!seen.has(k)) seen.set(k, f[4]); });
  const real = [], skipped = new Map();
  for (const [k, detail] of seen) {
    const kk = knownFor(k);
    if (kk) { knownHit[kk] = (knownHit[kk] || 0) + 1; if (!skipped.has(kk)) skipped.set(kk, k + "  " + detail); }
    else real.push(k + "  " + detail);
  }
  for (const [kk, ex] of skipped) console.log("SKIP " + kk + " (" + knownHit[kk] + " hit" + (knownHit[kk] > 1 ? "s" : "") + "): " + known[kk] + "\n     e.g. " + ex);
  const ranAll = !only.length;
  knownKeys.filter((k) => !knownHit[k] && (ranAll || only.includes(k.split("|")[0]))).forEach((k) => console.log("FIXED? " + k + " no longer reproduces: " + known[k] + " (remove it from input_fuzz_known.json)"));
  real.slice(0, listAll ? real.length : 60).forEach((l) => console.log("FAIL " + l));
  if (real.length > 60 && !listAll) console.log("... and " + (real.length - 60) + " more (--list for all)");
  const secs = ((Date.now() - t0) / 1000).toFixed(0);
  console.log("input fuzz: " + pagesDone + " pages, " + fieldsDone + " numeric fields, " + trials + " trials, " + secs + "s" +
    (noFields.length ? "; no numeric field on " + noFields.join(", ") : "") + "; " + real.length + " failure(s), " + skipped.size + " known");
  process.exit(real.length ? 1 : 0);
})();

function ctxOf(s, i) { return JSON.stringify(s.slice(Math.max(0, i - 50), i + 40).replace(/\s+/g, " ")); }
function diffOf(a, b) {
  a = a || ""; b = b || "";
  let i = 0; while (i < a.length && a[i] === b[i]) i++;
  return JSON.stringify(a.slice(Math.max(0, i - 30), i + 40).replace(/\s+/g, " ")) + " vs " + JSON.stringify(b.slice(Math.max(0, i - 30), i + 40).replace(/\s+/g, " "));
}
