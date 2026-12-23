// The language-neutral runtime (assets/i18n.js with assets/i18n/hi.js) must leave every Hindi calculator page exactly as
// the Hindi-only runtime it replaced (assets/hi.js, still built from static/hi.js for this test) did: same DOM after
// the page has drawn, for every input set in tests/hindi.js (CASES), then again after a typed change to the first
// number field, and the same "Copy result" text (TB.msg / TB.hiText) and TB.lang. Each page is opened twice, once as
// built and once with its two i18n script tags swapped for the old assets/hi.js tag.
//   node taxbachat/_src/tests/i18n_runtime.js [slug ...]      (build first)
// When assets/hi.js and static/hi.js are deleted, delete this test too.
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");
const SITE = path.resolve(__dirname, "../..");
const WORKERS = 4;

// The input sets of tests/hindi.js: its CASES object, read from the file (it runs on load, so it is not required).
function cases() {
  const src = fs.readFileSync(path.join(__dirname, "hindi.js"), "utf8");
  const i = src.indexOf("const CASES = {"), j = src.indexOf("\n};\n", i);
  if (i < 0 || j < 0) throw new Error("tests/hindi.js: no CASES block");
  const tools = JSON.parse(fs.readFileSync(path.join(SITE, "tools.json"), "utf8")).tools;
  const ex = (s) => { const t = tools.find((x) => x.slug === s); return Object.entries((t && t.example) || {}).map(([k, v]) => k + "=" + encodeURIComponent(v)).join("&"); };
  return new Function("ex", "tools", src.slice(i, j + 3).replace("const CASES =", "return"))(ex, tools);
}

function oldRuntime(html) {
  const hi = fs.readdirSync(path.join(SITE, "assets")).includes("hi.js");
  if (!hi) throw new Error("assets/hi.js is not built");
  const re = /<script src="([^"]*)assets\/i18n\/hi\.js\?v=[0-9a-f]+" defer><\/script><script src="[^"]*assets\/i18n\.js\?v=[0-9a-f]+" defer><\/script>/;
  if (!re.test(html)) throw new Error("page does not load assets/i18n/hi.js + assets/i18n.js");
  return html.replace(re, (_, b) => `<script src="${b}assets/hi.js?v=old" defer></script>`);
}

// The page once it has settled: the same snapshot twice, 250 ms apart (scripts that label tables and the like run a
// little after a result is drawn, later on a busy machine), up to 4 s.
async function snap(page) {
  let a = await snap1(page);
  for (let i = 0; i < 16; i++) {
    await page.waitForTimeout(250);
    const b = await snap1(page);
    if (b.html === a.html && b.msg === a.msg) return b;
    a = b;
  }
  return a;
}

async function snap1(page) {
  return page.evaluate(() => {
    const c = document.body.cloneNode(true);
    c.querySelectorAll("script").forEach((s) => s.remove());
    const out = document.querySelector(".calc .out, #tout, .out");
    const sample = out ? out.innerText : "";
    // site.js numbers repeated scroll-table labels by how many it has seen ("Table: X 3 (scrollable)"), which counts
    // re-renders and so depends on timing, not on the runtime.
    const html = c.innerHTML.replace(/( aria-label="[^"]*?) \d+ \(scrollable\)"/g, '$1 (scrollable)"');
    return { html, lang: window.TB && TB.lang, msg: window.TB && TB.hiText ? TB.hiText(sample + "\nTax calendar: x") : null };
  });
}

(async () => {
  const only = process.argv.slice(2);
  const all = cases();
  const jobs = [];
  for (const [slug, qs] of Object.entries(all)) {
    if (only.length && !only.includes(slug)) continue;
    if (!fs.existsSync(path.join(SITE, "hi", slug, "index.html"))) continue;
    for (const q of new Set(qs)) jobs.push({ slug, q });
  }
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  let fail = 0, n = 0;
  await Promise.all(Array.from({ length: WORKERS }, async () => {
    for (let job; (job = jobs.shift());) {
      const res = [];
      for (const old of [false, true]) {
        // A fresh profile for each load: a calculator saves what was typed, and the next load would start from it.
        const ctx = await browser.newContext({ serviceWorkers: "block" });
        const p = await ctx.newPage();
        const errs = [];
        p.on("pageerror", (e) => errs.push(e.message));
        if (old) await p.route(/\/hi\/[^/?]+\/(\?.*)?$/, async (r) => {
          const f = await r.fetch();
          r.fulfill({ response: f, body: oldRuntime(await f.text()) });
        });
        await p.goto(base + "hi/" + job.slug + "/" + (job.q ? "?" + job.q : ""), { waitUntil: "load" });
        await p.waitForTimeout(400);
        const a = await snap(p);
        const num = await p.$("form input[inputmode=numeric]:not([type=hidden]), form input[inputmode=decimal]");
        let b = null;
        if (num && await num.isVisible()) {
          await num.fill("1234567");
          await num.dispatchEvent("input");
          await p.waitForTimeout(300);
          b = await snap(p);
        }
        res.push({ a, b, errs });
        await ctx.close();
      }
      n++;
      const [nw, od] = res, bad = [];
      if (nw.errs.length !== od.errs.length) bad.push("page errors: new " + JSON.stringify(nw.errs) + " old " + JSON.stringify(od.errs));
      if (nw.a.html !== od.a.html) bad.push("DOM differs after load");
      if (JSON.stringify(nw.b && nw.b.html) !== JSON.stringify(od.b && od.b.html)) bad.push("DOM differs after typing");
      if (nw.a.msg !== od.a.msg) bad.push("copied text differs:\n    new " + nw.a.msg.slice(0, 200) + "\n    old " + String(od.a.msg).slice(0, 200));
      if (nw.a.lang !== "hi") bad.push("TB.lang is " + nw.a.lang);
      if (bad.length) {
        fail++;
        console.log("FAIL hi/" + job.slug + "/?" + job.q + "\n  " + bad.join("\n  "));
        if (bad.some((x) => /DOM differs/.test(x))) {
          const after = nw.a.html === od.a.html, x = after ? nw.b.html : nw.a.html, y = after ? od.b.html : od.a.html;
          let k = 0; while (k < x.length && x[k] === y[k]) k++;
          console.log("    first difference: new …" + x.slice(Math.max(0, k - 80), k + 120) + "\n                      old …" + y.slice(Math.max(0, k - 80), k + 120));
        }
      }
    }
  }));
  console.log(`i18n runtime: ${n} Hindi page loads compared (new runtime vs assets/hi.js), ${fail} differ`);
  await browser.close(); srv.close();
  process.exit(fail || !n ? 1 : 0);
})();
