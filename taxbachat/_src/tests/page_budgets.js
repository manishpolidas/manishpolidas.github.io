// Page-weight guard, three parts (build first):
// 1. Files: raw and gzip size of the 12 largest built index.html pages, of every assets/**/*.js and *.css over 50 KB
//    (vendor/ is third-party and left out) and of every assets/fonts/*.woff2. Fails if any is over its budget in page_budgets.json "files" (size when the
//    budget was set x 1.10, rounded up to the next KB).
// 2. Every page by class: a page's weight is its HTML plus every site script it loads (raw, and gzip of each file
//    summed, as served). Each page is a calculator (WebApplication JSON-LD or a data-tool form), a break (Article
//    JSON-LD: breaks and other articles), a language page (under a tools/i18n language code other than en) or a hub
//    (everything else). Fails if a page is over its class budget ("classes") unless it has its own budget ("pages",
//    with a "why"), and then over that. Prints the 10 heaviest pages.
// 3. Lists pages that load a site script nothing on the page uses (report only, never fails; "keep" lists the ones
//    loaded on purpose, with the reason).
//   node taxbachat/_src/tests/page_budgets.js            (build first)
//   node taxbachat/_src/tests/page_budgets.js --update   rewrite the file budgets and the budgets of pages over their
//                                                        class budget from the current build (class budgets, reasons
//                                                        and "keep" stay as they are)
const fs = require("fs"), path = require("path"), zlib = require("zlib");
const SITE = path.resolve(__dirname, "../.."), JSONF = path.join(__dirname, "page_budgets.json");
const KB = 1024, budget = (n) => Math.ceil((n * 1.1) / KB) * KB;

function walk(dir, keep, out = []) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) { if (e.name !== "_src" && e.name !== "vendor" && !e.name.startsWith(".")) walk(p, keep, out); }
    else if (keep(e.name)) out.push(p);
  }
  return out;
}
const rel = (p) => path.relative(SITE, p).split(path.sep).join("/");
const measure = (p) => { const b = fs.readFileSync(p); return { raw: b.length, gz: zlib.gzipSync(b, { level: 9 }).length }; };

const pages = walk(SITE, (n) => n === "index.html").map((p) => [p, fs.statSync(p).size]);
const top = pages.sort((a, b) => b[1] - a[1]).slice(0, 12).map((x) => x[0]);
const assets = walk(path.join(SITE, "assets"), (n) => /\.(js|css)$/.test(n)).filter((p) => fs.statSync(p).size > 50 * KB)
  // seo-perf PX8: every web font too (whatever its size): a page fetches up to four of them before its text settles
  .concat(walk(path.join(SITE, "assets/fonts"), (n) => n.endsWith(".woff2")));
const cur = {};
for (const p of [...top, ...assets]) cur[rel(p)] = measure(p);

const update = process.argv.includes("--update") || !fs.existsSync(JSONF);
const J = fs.existsSync(JSONF) ? JSON.parse(fs.readFileSync(JSONF, "utf8")) : {};
// Older files kept the file budgets at the top level: any key that is not a section is a file budget.
const SECTIONS = ["files", "classes", "pages", "keep"];
let B = Object.assign({}, J.files || {});
for (const [k, v] of Object.entries(J)) if (!SECTIONS.includes(k)) B[k] = v;
const CLS = J.classes || {}, PB = J.pages || {}, KEEP = J.keep || {};
if (update) {
  B = {};
  for (const [k, v] of Object.entries(cur)) B[k] = { raw: budget(v.raw), gz: budget(v.gz) };
}

const bad = [], kb = (n) => (n / KB).toFixed(1).padStart(7);
console.log("file".padEnd(44) + "   raw KB  budget    gz KB  budget");
const names = [...new Set([...Object.keys(cur), ...Object.keys(B)])];
for (const k of names) {
  const f = path.join(SITE, k);
  if (!fs.existsSync(f)) { bad.push(k + " has a budget but no longer exists (run with --update)"); continue; }
  const v = cur[k] || measure(f), b = B[k];
  if (!b) { bad.push(k + " is among the largest files but has no budget (run with --update)"); continue; }
  console.log(k.padEnd(44) + kb(v.raw) + " " + kb(b.raw) + "  " + kb(v.gz) + " " + kb(b.gz));
  if (v.raw > b.raw) bad.push(k + " is " + v.raw + " bytes, budget " + b.raw);
  if (v.gz > b.gz) bad.push(k + " is " + v.gz + " bytes gzipped, budget " + b.gz);
}

// 2. Every page, by class: HTML plus the site scripts it loads.
const LANGS = new Set([...fs.readFileSync(path.join(__dirname, "../tools/i18n/__init__.py"), "utf8").matchAll(/\bcode="([\w-]+)"/g)]
  .map((m) => m[1]).filter((c) => c !== "en"));
const sized = {}, sizeOf = (u) => sized[u] || (sized[u] = fs.existsSync(path.join(SITE, u)) ? measure(path.join(SITE, u)) : { raw: 0, gz: 0 });
const ldTypes = (html) => new Set([...html.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g)]
  .flatMap((m) => [...m[1].matchAll(/"@type":\s*"(\w+)"/g)].map((t) => t[1])));
function classOf(key, html) {
  if (LANGS.has(key.split("/")[0])) return "language";
  const t = ldTypes(html);
  if (t.has("WebApplication") || html.includes('data-tool="')) return "calculator";
  if (t.has("Article")) return "break";
  return "hub";
}
const weights = [];
for (const [p] of pages) {
  const html = fs.readFileSync(p, "utf8"), key = (rel(path.dirname(p)) || ".") + "/";
  const urls = [...new Set([...html.matchAll(/<script[^>]*\ssrc="\/taxbachat\/([^"?]+)/g)].map((m) => m[1]))];
  const h = measure(p), w = { key, cls: classOf(key, html), raw: h.raw, gz: h.gz, n: urls.length };
  for (const u of urls) { const s = sizeOf(u); w.raw += s.raw; w.gz += s.gz; }
  weights.push(w);
}
const over = (w, b) => b && (w.raw > b.raw || w.gz > b.gz);
if (update) {
  for (const w of weights) {
    if (!over(w, CLS[w.cls])) { delete PB[w.key]; continue; }
    PB[w.key] = { raw: budget(w.raw), gz: budget(w.gz), why: (PB[w.key] && PB[w.key].why) || "set by --update: say why this page is heavier than its class" };
  }
  const out = { files: B, classes: CLS, pages: Object.fromEntries(Object.entries(PB).sort()), keep: KEEP };
  fs.writeFileSync(JSONF, JSON.stringify(out, null, 1) + "\n");
  console.log("wrote " + path.relative(process.cwd(), JSONF));
}
const byCls = {};
for (const w of weights) {
  (byCls[w.cls] = byCls[w.cls] || []).push(w);
  const c = CLS[w.cls];
  if (!c) { bad.push(w.key + ": no budget for page class " + w.cls); continue; }
  if (!over(w, c)) continue;
  const b = PB[w.key];
  if (!b) bad.push(w.key + " (" + w.cls + ") weighs " + w.raw + " bytes, " + w.gz + " gzipped: over the " + w.cls + " budget " + c.raw + " / " + c.gz +
    " (slim it, or give it its own budget with a reason in page_budgets.json \"pages\")");
  else if (over(w, b)) bad.push(w.key + " weighs " + w.raw + " bytes, " + w.gz + " gzipped: over its own budget " + b.raw + " / " + b.gz);
}
for (const k of Object.keys(PB)) if (!weights.some((w) => w.key === k)) bad.push("pages: " + k + " has a budget but is not built (run with --update)");
console.log("\npage class".padEnd(14) + " pages  budget raw KB / gz KB   heaviest raw KB / gz KB");
for (const [c, ws] of Object.entries(byCls).sort()) {
  const b = CLS[c] || { raw: 0, gz: 0 }, mr = Math.max(...ws.map((w) => w.raw)), mg = Math.max(...ws.map((w) => w.gz));
  console.log(c.padEnd(13) + String(ws.length).padStart(6) + "  " + kb(b.raw) + " / " + kb(b.gz).trim().padStart(6) + "      " + kb(mr) + " / " + kb(mg).trim().padStart(6));
}
const own = Object.keys(PB).length;
if (own) console.log(own + " page(s) have their own budget: " + Object.keys(PB).join(", "));
console.log("\nHeaviest 10 pages (HTML + its scripts):\n" + "page".padEnd(44) + " class        raw KB    gz KB  scripts");
for (const w of [...weights].sort((a, b) => b.raw - a.raw).slice(0, 10))
  console.log(w.key.padEnd(44) + " " + w.cls.padEnd(10) + kb(w.raw) + "  " + kb(w.gz) + String(w.n).padStart(9));

// Unused scripts (report only). A site script counts as used on a page when another script on the page (inline or loaded)
// mentions a TB.<name> it defines, or when an id, class or data attribute it looks up (getElementById, querySelector,
// closest) appears in the page. A script that calls TB.tool( (a page's own calculator) or has neither counts as used.
// site.js is the core and always counts.
const src = {}, info = (u) => {
  if (src[u]) return src[u];
  const f = path.join(SITE, u);
  if (!fs.existsSync(f)) return (src[u] = null);
  const t = fs.readFileSync(f, "utf8");
  const defs = [...new Set([...t.matchAll(/\bTB\.([A-Za-z_]+)\s*=[^=]/g)].map((m) => m[1]))];
  // hooks: ids from getElementById, and #id / .class / [data-x] tokens from querySelector(All) and closest literals
  const hooks = new Set([...t.matchAll(/getElementById\(\s*["']([\w-]+)["']\s*\)/g)].map((m) => 'id="' + m[1] + '"'));
  for (const m of t.matchAll(/(?:querySelector(?:All)?|closest)\(\s*["']([^"']+)["']/g))
    for (const k of m[1].matchAll(/([#.])([\w-]+)|\[([\w-]+)/g))
      hooks.add(k[3] ? k[3] : k[1] === "#" ? 'id="' + k[2] + '"' : k[2]);
  // ids passed to a page's own lookup helper: el("x"), byId("x"), $("x") or $("#x")
  for (const m of t.matchAll(/(?:\bel|\bbyId|\$)\(\s*["']#?([\w-]+)["']\s*\)/g)) hooks.add('id="' + m[1] + '"');
  const ids = [...hooks];
  return (src[u] = { t, defs, ids });
};
const unused = {};
for (const [p] of pages) {
  const html = fs.readFileSync(p, "utf8");
  const urls = [...html.matchAll(/<script[^>]*\ssrc="\/taxbachat\/([^"?]+)/g)].map((m) => m[1]).filter((u) => !u.includes("/vendor/"));
  const inline = [...html.matchAll(/<script(?![^>]*\ssrc=)[^>]*>([\s\S]*?)<\/script>/g)].map((m) => m[1]).join("\n");
  for (const u of urls) {
    if (u === "assets/site.js") continue;
    const s = info(u);
    if (!s) continue;
    const others = inline + "\n" + urls.filter((x) => x !== u).map((x) => (info(x) || { t: "" }).t).join("\n");
    const used = (!s.defs.length && !s.ids.length) || /\bTB\.tool\(/.test(s.t) || s.defs.some((d) => new RegExp("\\bTB\\." + d + "\\b").test(others)) ||
      s.ids.some((h) => html.includes(h));
    const where = rel(path.dirname(p)) || "(home)";
    if (!used && !(KEEP[u] && (KEEP[u].pages || []).some((k) => k === "*" || k === where))) (unused[u] = unused[u] || []).push(where);
  }
}
const ul = Object.entries(unused);
console.log(ul.length ? "\nScripts loaded but apparently unused (report only):" : "\nNo page loads a site script it does not use.");
for (const [u, ps] of ul) console.log("  " + u + " on " + ps.length + " page(s): " + ps.slice(0, 8).join(", ") + (ps.length > 8 ? ", ..." : ""));

if (bad.length) { console.log("\nFAIL\n  " + bad.join("\n  ")); process.exit(1); }
console.log("\nOK: " + names.length + " files within budget");
