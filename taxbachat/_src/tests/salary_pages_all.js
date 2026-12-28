// Every salary page: the numbers in its static HTML equal the engine (static/tax.js) at run time, the pages
// say different things, and every link resolves.   node taxbachat/_src/tests/salary_pages_all.js   (build first)
const fs = require("fs"), path = require("path"), vm = require("vm");
const SRC = path.join(__dirname, ".."), SITE = path.join(SRC, ".."), BASE = "/taxbachat/";
const ctx = { window: { TB: {} } }; ctx.window.window = ctx.window;
vm.runInNewContext(fs.readFileSync(path.join(SRC, "static", "tax.js"), "utf8"), ctx);
const tax = ctx.window.TB.tax;
const planned = new Set((fs.readFileSync(path.join(SRC, "TOOLS.md"), "utf8").match(/`[a-z0-9-]+`/g) || []).map((s) => s.slice(1, -1)));
const dirs = fs.readdirSync(SITE).filter((d) => /^income-tax-on-.*-salary$/.test(d)).sort();
let fail = 0, checks = 0;
const bad = (m) => { fail++; console.log("FAIL " + m); };
const ok = (c, m) => { checks++; if (!c) bad(m); };
const inr = (n) => (n < 0 ? "−" : "") + "₹" + Math.abs(Math.round(n)).toLocaleString("en-IN");
const strip = (h) => h.replace(/<style[\s\S]*?<\/style>/g, "").replace(/<script[\s\S]*?<\/script>/g, "").replace(/<[^>]+>/g, " ").replace(/&amp;/g, "&").replace(/&#39;|&#x27;/g, "’").replace(/\s+/g, " ").trim();
const SETS = { none: {}, c80: { dedOld: 150000 }, c80dn: { dedOld: 225000 }, loan: { dedOld: 225000, hp: -200000 } };
const sal = (d) => (d.includes("crore") ? 1e7 : Math.round(parseFloat(d.match(/on-(.*)-lakh/)[1].replace("-", ".")) * 1e5));
const docs = {};

ok(dirs.length === 24, "expected 24 salary pages, found " + dirs.length);
for (const d of dirs) {
  const html = fs.readFileSync(path.join(SITE, d, "index.html"), "utf8");
  docs[d] = html;
  const s = sal(d), n = tax.compute({ salary: s, regime: "new", year: "2026-27" });
  const want = { gross: s, ti: n.ti, slab: n.slabTax, rebate: -n.rebate, surcharge: n.surcharge, relief: -n.relief, cess: n.cess, tax: n.total,
    tds: Math.round(n.total / 12), pfm: Math.round(Math.round(s * 0.06) / 12), take: Math.round((s - n.total - Math.round(s * 0.06)) / 12) };
  for (const k in SETS) { const b = tax.both(Object.assign({ salary: s, year: "2026-27", age: 30 }, SETS[k])); want[k + ".new"] = b["new"].total; want[k + ".old"] = b.old.total; }
  const seen = {};
  for (const m of html.matchAll(/<td[^>]*data-spg="([^"]+)" data-n="(-?\d+)"[^>]*>([^<]*)<\/td>/g)) {
    const [, k, v, text] = m; seen[k] = 1;
    ok(want[k] !== undefined, d + ": unknown key " + k);
    ok(+v === want[k], d + ": " + k + " is " + v + " in the HTML, engine says " + want[k]);
    ok(text === (s >= 1e7 && k === "gross" ? "₹1 crore" : inr(+v)), d + ": " + k + " shows " + text + " for " + v);
  }
  for (const k of ["gross", "ti", "slab", "cess", "tax", "tds", "pfm", "take", "none.new", "none.old", "c80.old", "c80dn.old", "loan.old"]) ok(seen[k], d + ": missing " + k);
  ok(!!seen.rebate === (n.rebate > 0) && !!seen.surcharge === (n.surcharge > 0), d + ": rebate/surcharge rows do not match the engine");
  const title = (html.match(/<title>([^<]*)<\/title>/) || [])[1];
  ok(title && title.length < 60 && /salary (FY )?2026-27/.test(title), d + ": title " + title);
  const desc = (html.match(/name="description" content="([^"]*)"/) || [])[1];
  ok(desc && desc.length <= 160, d + ": description length " + (desc || "").length);
  const faq = (html.match(/<details>/g) || []).length;
  ok(faq >= 6 && faq <= 8, d + ": " + faq + " FAQs");
  ok((html.match(/<h1>/g) || []).length === 1, d + ": one h1");
  ok(!/\{[a-zA-Z0-9_]+\}|None|undefined|NaN/.test(strip(html.replace(/<script[\s\S]*?<\/script>/g, ""))), d + ": stray placeholder in text");
  ok(/id="spg-sal"[^>]*value="[\d,]+"/.test(html), d + ": calculator is not prefilled");
}

// Different words on each page: sentences of the three context paragraphs and the questions, digits masked.
const sentences = (h) => {
  const body = h.slice(h.indexOf("What a "), h.indexOf("Nearby salaries"));
  return new Set(strip(body).replace(/[₹\d][\d,.]*( lakh| crore)?/g, "#").split(/(?<=[.?])\s+/).map((x) => x.trim()).filter((x) => x.length > 25));
};
const S = dirs.map((d) => sentences(docs[d]));
let worst = 0, pair = "";
for (let i = 0; i < S.length; i++) for (let j = i + 1; j < S.length; j++) {
  let inter = 0; for (const x of S[i]) if (S[j].has(x)) inter++;
  const jac = inter / (S[i].size + S[j].size - inter);
  if (jac > worst) { worst = jac; pair = dirs[i] + " / " + dirs[j]; }
}
// The shared questions (tax, TDS, take-home) are templates that differ only in their numbers, so with digits masked they
// overlap; the limit allows for that. Each page must also keep many sentences that appear on no other page.
ok(worst < 0.5, "two pages share too many sentences: " + pair + " Jaccard " + worst.toFixed(2));
console.log("worst sentence overlap between two pages (digits masked): " + worst.toFixed(3) + " (" + pair + ")");
let fewest = 1e9, fewestPage = "";
S.forEach((a, i) => {
  let uniq = 0;
  for (const x of a) if (!S.some((b, j) => j !== i && b.has(x))) uniq++;
  if (uniq < fewest) { fewest = uniq; fewestPage = dirs[i]; }
});
ok(fewest >= 8, "a page has only " + fewest + " sentences of its own: " + fewestPage);
console.log("fewest sentences found on one page only: " + fewest + " (" + fewestPage + ")");

// The hub.
const hub = fs.readFileSync(path.join(SITE, "income-tax-on-salary", "index.html"), "utf8");
docs["income-tax-on-salary"] = hub;
const hubCells = [...hub.matchAll(/data-spg="(\d+)\.(new|old0|oldloan)" data-n="(\d+)"/g)];
ok(hubCells.length === 72, "hub cells: " + hubCells.length);
for (const [, s, k, v] of hubCells) {
  const b = k === "new" ? tax.compute({ salary: +s, regime: "new", year: "2026-27" }).total
    : tax.compute(Object.assign({ salary: +s, regime: "old", year: "2026-27", age: 30 }, k === "oldloan" ? SETS.loan : {})).total;
  ok(+v === b, "hub " + s + " " + k + " is " + v + ", engine " + b);
}
for (const d of dirs) ok(hub.includes(BASE + d + "/"), "hub does not link to " + d);

// Links.
for (const [d, html] of Object.entries(docs)) {
  for (const m of html.matchAll(/href="(\/taxbachat\/[^"#?]*)(?:[?#][^"]*)?"/g)) {
    const rel = m[1].slice(BASE.length), p = path.join(SITE, rel);
    const exists = rel === "" || fs.existsSync(path.join(p, "index.html")) || (fs.existsSync(p) && fs.statSync(p).isFile());
    ok(exists || planned.has(rel.split("/")[0]), d + ": broken link " + m[1]);
    if (!exists && planned.has(rel.split("/")[0])) console.log("note: " + d + " links to " + m[1] + ", not built here but planned");
  }
}
console.log((fail ? fail + " failed of " : "all ") + checks + " checks " + (fail ? "" : "passed"));
process.exit(fail ? 1 : 0);
