// Every break can be found through Ask, and Ask's curated answer for it states the break's own figures.
//   node taxbachat/_src/tests/ask_break_audit.js [-v]      (build first)
// For every break in data/*.py (read with python3) Ask (TB.ask.answer) is asked two questions:
//   title     the break's name, as typed ("Section 54EC bonds")
//   meta      the first sentence of its meta (or its line when it has none), as a question
// Each must find the break: it is in the top 3 of the answer's linked breaks (r.breaks), or the curated answer Ask is
// sure of (r.qa.sure) links it in its br list.
// Then, when a curated answer matched, every ₹ figure in that answer's text (₹1.5 lakh, ₹1,50,000, ₹10 crore) must be
// in the text of the break (every prose field, as tests/break_figures.py reads them), or of another break that answer
// links, or be one of the figures in static/tax.js (TB.tax.L, the slabs, the rebate and standard deduction for each
// year, the rebate limit plus the standard deduction, where marginal relief ends). A figure in neither is a curated
// answer that has drifted from the break it is about: fix the answer in tools/assistant.py (breaks are the reference).
// Misses that are genuinely ambiguous are listed in tests/ask_break_audit_ok.json:
//   [{ "break": slug, "q": "title" | "meta" | "figure", "figure": "₹… (for q=figure)", "reason": "why it is fine" }]
// An allowlist entry that no longer matches a miss is reported so it can be removed.
const fs = require("fs"), path = require("path");
const { execFileSync } = require("child_process");
const { chromium } = require("playwright");
const serve = require("./serve");

const SRC = path.join(__dirname, "..");
const OK_FILE = path.join(__dirname, "ask_break_audit_ok.json");
const FIELDS = ["name", "short", "line", "lede", "meta", "basis", "changed", "ended_text"];

// ₹1.5 lakh, ₹12.75 lakh, ₹10 crore, ₹1,50,000, ₹50,000 (the MONEY pattern in tests/break_figures.py)
const MONEY = /₹\s?(\d+(?:,\d+)*(?:\.\d+)?)(?:\s*(lakh|crore)\b)?/g;
const money = (s) => [...String(s).matchAll(MONEY)].map((m) => ({ v: Math.round(parseFloat(m[1].replace(/,/g, "")) * ({ lakh: 1e5, crore: 1e7 }[m[2]] || 1)), t: m[0].trim() }));

function breakText(b) {
  const out = FIELDS.map((f) => b[f] || "");
  (b.steps || []).forEach((s) => out.push(...s));
  ["need", "watch"].forEach((k) => (b[k] || []).forEach((s) => out.push(s)));
  return out.join(" \n ");
}

function metaQuestion(b) {
  const t = String(b.meta || b.line || "").replace(/\s+/g, " ").trim();
  let s = (t.match(/^.*?[.!?](?=\s|$)/) || [t])[0].replace(/[.!?]$/, "");
  if (s.length > 160) s = s.slice(0, 160).replace(/\s+\S*$/, "");
  return s + "?";
}

(async () => {
  const verbose = process.argv.includes("-v");
  const BR = JSON.parse(execFileSync("python3", ["-c",
    "import json,sys; sys.path.insert(0,'.'); import importlib\n" +
    "out=[]\n" +
    "for m in ['basics','business','extra','health_family','home_invest','more','salary','savings']:\n" +
    "    out += [dict(b, _m=m) for b in importlib.import_module('data.'+m).B]\n" +
    "print(json.dumps(out, ensure_ascii=False, default=str))"], { cwd: SRC, encoding: "utf8", maxBuffer: 64 << 20 }));
  const BY = {}; BR.forEach((b) => (BY[b.slug] = b));
  const ok = fs.existsSync(OK_FILE) ? JSON.parse(fs.readFileSync(OK_FILE, "utf8")) : [];
  const okKey = (e) => e.break + "|" + e.q + (e.q === "figure" ? "|" + e.figure : "");

  const { srv, base } = await serve();
  const browser = await chromium.launch();
  const p = await (await browser.newContext({ serviceWorkers: "block" })).newPage();
  const errs = [];
  p.on("pageerror", (e) => errs.push(e.message));
  const r = await p.goto(base + "ask/", { waitUntil: "load" });
  if (!r || r.status() !== 200) throw new Error("ask/ didn't load");
  await p.waitForFunction(() => window.TB && TB.ask && TB.ask.toolsReady, null, { timeout: 5000 }).catch(() => {});

  const qs = [];
  BR.forEach((b) => { qs.push({ b: b.slug, kind: "title", q: b.name }); qs.push({ b: b.slug, kind: "meta", q: metaQuestion(b) }); });
  const got = await p.evaluate((qs) => {
    const qa = {}; TB.ask.data.qa.forEach((x) => (qa[x.id] = x));
    // every rupee figure static/tax.js holds, for the figure check
    const nums = new Set(), walk = (o, d) => {
      if (typeof o === "number" && isFinite(o)) nums.add(Math.round(o));
      else if (o && typeof o === "object" && d < 4) Object.keys(o).forEach((k) => walk(o[k], d + 1));
    };
    walk(TB.tax.L, 0);
    TB.tax.YEARS.forEach((y) => {
      const rb = TB.tax.rebateFor(y), sd = TB.tax.stdFor(y);
      nums.add(rb.upto); nums.add(rb.max); nums.add(sd); nums.add(rb.upto + sd);
      const re = TB.tax.reliefEnd && TB.tax.reliefEnd(y); if (re) nums.add(Math.round(re));
      TB.tax.slabsFor("new", 30, true, y).forEach((s) => { nums.add(s.from); if (isFinite(s.to)) nums.add(s.to); });
    });
    [30, 60, 80].forEach((a) => TB.tax.slabsFor("old", a, true).forEach((s) => { nums.add(s.from); if (isFinite(s.to)) nums.add(s.to); }));
    return { taxNums: [...nums], res: qs.map((x) => {
      const r = TB.ask.answer(x.q), c = r.qa && r.qa.sure ? qa[r.qa.id] : null;
      return { intent: r.intent, top: r.breaks.slice(0, 3).map((b) => b.slug), qa: c ? { id: c.id, br: c.br || [], a: c.a } : null, unsure: r.qa && !r.qa.sure ? r.qa.id : null };
    }) };
  }, qs);
  await browser.close(); srv.close();
  const taxNums = new Set(got.taxNums);

  const misses = [];   // {key, msg}
  const figSeen = new Set();
  qs.forEach((x, i) => {
    const g = got.res[i], b = BY[x.b];
    const found = g.top.includes(x.b) || (g.qa && g.qa.br.includes(x.b));
    if (!found) misses.push({ key: x.b + "|" + x.kind, msg: x.b + " (" + x.kind + "): “" + x.q + "” → " + (g.qa ? "answer " + g.qa.id + " (links " + g.qa.br.join(", ") + ")" : g.unsure ? "unsure " + g.unsure : "no answer") + "; top breaks " + (g.top.join(", ") || "none") });
    if (g.qa) {
      const allowed = new Set();
      [b].concat(g.qa.br.map((s) => BY[s]).filter(Boolean)).forEach((bb) => money(breakText(bb)).forEach((f) => allowed.add(f.v)));
      money(g.qa.a).forEach((f) => {
        if (allowed.has(f.v) || taxNums.has(f.v)) return;
        const k = x.b + "|figure|" + f.t;
        if (figSeen.has(k)) return;
        figSeen.add(k);
        misses.push({ key: k, msg: x.b + ": answer " + g.qa.id + " says " + f.t + ", which is not in the break (or the breaks it links) or static/tax.js" });
      });
    }
    if (verbose) console.log((found ? "  ok  " : "  --  ") + x.b + " (" + x.kind + ") → " + (g.qa ? g.qa.id : "-") + " | " + g.top.join(", "));
  });

  const okSet = new Map(ok.map((e) => [okKey(e), e]));
  let fails = 0, skipped = 0;
  const used = new Set();
  misses.forEach((m) => {
    const e = okSet.get(m.key);
    if (e) { used.add(m.key); skipped++; if (verbose) console.log("SKIP " + m.msg + "\n     " + e.reason); }
    else { fails++; console.log("FAIL " + m.msg); }
  });
  for (const [k] of okSet) if (!used.has(k)) console.log("Allowlist entry matches no miss (remove it from tests/ask_break_audit_ok.json): " + k);
  errs.forEach((e) => { fails++; console.log("FAIL script error: " + e); });
  console.log(`ask break audit: ${BR.length} breaks, ${qs.length} questions; ${misses.length} misses, ${fails} failed, ${skipped} allowed (tests/ask_break_audit_ok.json)`);
  process.exit(fails ? 1 : 0);
})();
