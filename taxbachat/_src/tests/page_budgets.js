// Page-weight guard: raw and gzip size of the 12 largest built index.html pages and of every assets/**/*.js and *.css
// over 50 KB (vendor/ is third-party and left out). Fails if any is over its budget in page_budgets.json
// (size when the budget was set x 1.10, rounded up to the next KB). Also lists pages that load a site script nothing on
// the page uses (report only, never fails).
//   node taxbachat/_src/tests/page_budgets.js            (build first)
//   node taxbachat/_src/tests/page_budgets.js --update   rewrite page_budgets.json from the current build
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
const assets = walk(path.join(SITE, "assets"), (n) => /\.(js|css)$/.test(n)).filter((p) => fs.statSync(p).size > 50 * KB);
const cur = {};
for (const p of [...top, ...assets]) cur[rel(p)] = measure(p);

const update = process.argv.includes("--update") || !fs.existsSync(JSONF);
let B = update ? {} : JSON.parse(fs.readFileSync(JSONF, "utf8"));
if (update) {
  for (const [k, v] of Object.entries(cur)) B[k] = { raw: budget(v.raw), gz: budget(v.gz) };
  fs.writeFileSync(JSONF, JSON.stringify(B, null, 1) + "\n");
  console.log("wrote " + path.relative(process.cwd(), JSONF));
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
    if (!used) (unused[u] = unused[u] || []).push(rel(path.dirname(p)) || "(home)");
  }
}
const ul = Object.entries(unused);
console.log(ul.length ? "\nScripts loaded but apparently unused (report only):" : "\nNo page loads a site script it does not use.");
for (const [u, ps] of ul) console.log("  " + u + " on " + ps.length + " page(s): " + ps.slice(0, 8).join(", ") + (ps.length > 8 ? ", ..." : ""));

if (bad.length) { console.log("\nFAIL\n  " + bad.join("\n  ")); process.exit(1); }
console.log("\nOK: " + names.length + " files within budget");
