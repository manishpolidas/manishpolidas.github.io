// Every calculator, every Hindi page and the pages added in rounds 45-58 work offline after one online visit.
// Each page gets a fresh browser profile (so the visit is a true first visit, before the service worker is in charge):
// open it online with its example values, wait for the "Available offline" note, go offline and open it again.
// Offline it must load from the saved copy (not the offline page), run its scripts without errors, make no failed
// requests, and show a result for the example values; an address never opened shows the offline page (Hindi under hi/).
// It also checks the files a page loads by script or from site.css (not named in its HTML) are in the worker's shell list.
//   node taxbachat/_src/tests/offline_new.js [part-of-a-path ...]     (build first)
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");
const SITE = path.resolve(__dirname, "../..");
const SRC = path.resolve(__dirname, "..");

// Pages (not calculators) added in rounds 45-58, plus the pages that load the shared Ask/what-if files.
const EXTRA = ["ask/", "hi/", "calculators/", "before-31-march-checklist/", "cash-payment-limits/", "rent-without-hra-80gg/",
  "tax-on-perks-paid-by-your-employer/", "partner-salary-and-interest-from-a-firm/", "partners-share-of-firm-profit/",
  "pay-taxes-bonus-and-loan-interest-before-filing/", "money-from-your-huf/", "laptop-from-your-employer/", "remote-area-allowance/",
  "helper-allowance/", "underground-allowance-for-miners/", "running-allowance-for-transport-staff/", "academic-and-research-allowance/",
  "armed-forces-field-and-high-altitude-allowances/", "allowances-for-government-service-abroad/", "mp-and-mla-allowances/",
  "employer-paid-hospital-treatment/", "free-education-for-employees-children/", "government-awards-and-rewards/",
  "superannuation-fund-payouts/", "unified-pension-scheme-lump-sums/", "additional-depreciation-on-new-machinery/",
  "biodegradable-waste-business/", "business-donations-for-research/", "capital-spending-of-specified-businesses/",
  "co-operative-society-deduction/", "factory-land-taken-by-the-government/", "in-house-scientific-research/",
  "plantation-replanting-subsidy/", "preliminary-expenses-over-five-years/", "shift-a-factory-out-of-a-city/",
  "tea-coffee-and-rubber-development-account/", "tea-coffee-and-rubber-growers/", "write-off-bad-debts/",
  "income-tax-on-12-lakh-salary/", "nsc-calculator/"];
// Files a page loads from a script rather than a tag in its HTML: a first visit cannot see them, so the shell must hold them.
const DYNAMIC = ["t/dg-whatif.js"];

(async () => {
  const filters = process.argv.slice(2);
  const bad = [];
  const tools = JSON.parse(fs.readFileSync(path.join(SITE, "tools.json"), "utf8")).tools;
  const bySlug = Object.fromEntries(tools.map((t) => [t.slug, t]));
  // every built language's pages (tests/i18n_lib.js built()): its calculators and its home, when it has one
  const LG = require("./i18n_lib").built().map((l) => l.code), LANG_RX = new RegExp("^(" + LG.join("|") + ")/");
  const hi = LG.flatMap((c) => fs.readdirSync(path.join(SITE, c)).filter((d) => fs.existsSync(path.join(SITE, c, d, "index.html"))).map((d) => c + "/" + d + "/")
    .concat(fs.existsSync(path.join(SITE, c, "index.html")) ? [c + "/"] : []));
  let rels = [...new Set([...tools.map((t) => t.slug + "/"), ...hi, ...EXTRA])].filter((r) => fs.existsSync(path.join(SITE, r, "index.html")));
  if (filters.length) rels = rels.filter((r) => filters.some((f) => r.includes(f)));

  // Static: dynamically loaded files are in the shell, and each shell asset exists.
  const sw = fs.readFileSync(path.join(SITE, "sw.js"), "utf8");
  const shell = JSON.parse(sw.match(/var SHELL = (\[[\s\S]*?\]);/)[1]);
  DYNAMIC.forEach((f) => { if (!shell.some((u) => u.split("?")[0].endsWith("/assets/" + f))) bad.push("sw.js shell lacks " + f + " (loaded by script, so a first visit does not save it)"); });
  const css = fs.readFileSync(path.join(SITE, "assets/site.css"), "utf8");
  for (const m of css.matchAll(/url\((fonts\/[^)]+)\)/g)) if (!shell.includes("/taxbachat/assets/" + m[1])) bad.push("sw.js shell lacks " + m[1] + " (named only in site.css, so a first visit does not save it)");
  shell.filter((u) => u.includes("/assets/")).forEach((u) => { if (!fs.existsSync(path.join(SITE, u.replace("/taxbachat/", "").split("?")[0]))) bad.push("shell file missing: " + u); });
  // Any other script-loaded asset in the sources that the list above does not know about.
  const walk = (d) => fs.readdirSync(d, { withFileTypes: true }).flatMap((e) => e.isDirectory() ? (e.name === "vendor" ? [] : walk(path.join(d, e.name))) : [path.join(d, e.name)]);
  walk(path.join(SRC, "static")).filter((f) => f.endsWith(".js")).forEach((f) => {
    const js = fs.readFileSync(f, "utf8");
    for (const m of js.matchAll(/\.src\s*=\s*[^;]*?"(t\/[\w.-]+\.js)"/g)) if (!DYNAMIC.includes(m[1])) bad.push(path.basename(f) + " loads " + m[1] + " by script; add it to DYNAMIC and the sw.js shell");
  });

  const { srv, base } = await serve();
  const origin = base.replace(/taxbachat\/$/, "");
  const browser = await chromium.launch();
  const q = (rel) => {
    const t = bySlug[rel.replace(/\/$/, "").replace(LANG_RX, "")];
    return t && t.example && Object.keys(t.example).length ? "?" + Object.entries(t.example).map(([k, v]) => encodeURIComponent(k) + "=" + encodeURIComponent(v)).join("&") : "";
  };
  let n = 0, results = 0, fallbacks = 0;
  const one = async (rel) => {
    const errs = [];
    const ctx = await browser.newContext({ serviceWorkers: "allow" });
    try {
      const page = await ctx.newPage();
      let off = false;
      page.on("pageerror", (e) => errs.push((off ? "offline " : "") + "script error: " + e.message));
      page.on("requestfailed", (r) => { if (off) errs.push("offline request failed: " + r.url().replace(origin, "/")); });
      page.on("request", (r) => { if (!r.url().startsWith(origin) && !r.url().startsWith("data:")) errs.push("calls out to " + r.url()); });
      const url = base + rel + q(rel);
      await page.goto(url, { waitUntil: "load" });
      const saved = await page.waitForFunction(() => window.TB && TB.pwa && TB.pwa.saved, null, { timeout: 10000 }).then(() => true).catch(() => false);
      if (!saved) errs.push("never told it was saved for offline");
      await page.waitForTimeout(300);   // script-loaded files finish
      const online = await page.evaluate(() => { const c = document.getElementById("tcopy"); return c ? !c.disabled : null; });
      off = true;
      await ctx.setOffline(true);
      const res = await page.goto(url, { waitUntil: "load" }).catch((e) => ({ err: e.message }));
      if (!res || res.err || res.status() !== 200) errs.push("offline load: " + (res && (res.err || res.status())));
      await page.waitForTimeout(300);
      const info = await page.evaluate(() => {
        const c = document.getElementById("tcopy");
        return { h1: ((document.querySelector("h1") || {}).textContent || "").trim(), shown: c ? !c.disabled : null,
          css: !!document.querySelector("header, .bar") && getComputedStyle(document.body).fontFamily.length > 0, tb: !!(window.TB && TB.pwa),
          offlinePage: /\/offline\/([a-z]{2,3}\/)?$/.test((document.querySelector('link[rel="canonical"]') || {}).href || "") };
      }).catch((e) => ({ err: e.message }));
      if (info.err) errs.push("offline page did not run: " + info.err);
      else {
        if (!info.h1 || /offline, or this page|ऑफ़लाइन|ऑफलाइन/.test(info.h1) || info.offlinePage) errs.push("offline showed the offline page or nothing: " + info.h1);
        if (!info.tb) errs.push("site.js did not run offline");
        if (!info.css) errs.push("no header/styles offline");
        if (q(rel) && online && info.shown === false) errs.push("example values show no result offline");
        if (q(rel) && info.shown === true) results++;
      }
      // An address never opened falls back to the offline page (a language's own one under <code>/).
      const lm = rel.match(LANG_RX), lc = lm && lm[1];
      const un = (lc ? lc + "/" : "") + "never-opened-" + n + "/";
      await page.goto(base + un, { waitUntil: "load" }).catch(() => {});
      const fb = await page.evaluate(() => ({ h1: ((document.querySelector("h1") || {}).textContent || "").trim(), lang: document.documentElement.lang })).catch(() => ({ h1: "" }));
      const okFb = lc ? fb.lang.split("-")[0] === lc && /(?![\u0000-\u02FF])\p{L}/u.test(fb.h1) : /offline, or this page has not been opened/.test(fb.h1);
      if (!okFb) errs.push("unopened address did not show the offline page: " + fb.h1);
      else fallbacks++;
      // The fallback's own requests that fail (for the never-opened address itself) are expected; drop them.
      for (let i = errs.length - 1; i >= 0; i--) if (errs[i].includes("never-opened-")) errs.splice(i, 1);
    } finally { await ctx.close(); }
    n++;
    if (errs.length) bad.push(rel + "\n     " + [...new Set(errs)].join("\n     "));
  };
  const queue = rels.slice();
  const W = Math.min(6, queue.length);
  await Promise.all(Array.from({ length: W }, async () => { while (queue.length) await one(queue.shift()); }));
  await browser.close(); srv.close();
  if (bad.length) { console.log("FAIL offline_new (" + bad.length + ")\n  " + bad.join("\n  ")); process.exit(1); }
  console.log("offline_new: ok (" + n + " pages: " + tools.length + " calculators, " + hi.length + " Hindi pages, new pages; " + results + " results shown offline, " + fallbacks + " offline fallbacks)");
})();
