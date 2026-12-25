// Opens built pages on a phone-sized and a desktop screen and checks for script errors and sideways scrolling.
// Calculators open with their example values and must show a result.
//   node taxbachat/_src/tests/smoke.js [part-of-a-path ...]     no argument: every page in the sitemaps
// Build first (python3 taxbachat/_src/build.py).
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");
const SITE = path.resolve(__dirname, "../..");
// a page of a built language is at <code>/<English rel>: its calculator's example values are the English page's
const LANG_RX = new RegExp("^(?:" + require("./i18n_lib").langs().map((l) => l.code).join("|") + ")/");

(async () => {
  const filters = process.argv.slice(2);
  const tools = JSON.parse(fs.readFileSync(path.join(SITE, "tools.json"), "utf8")).tools;
  const bySlug = {};
  tools.forEach((t) => (bySlug[t.slug] = t));
  // sitemap.xml is an index of one sitemap per language (sitemap-en.xml, sitemap-<code>.xml)
  const idx = fs.readFileSync(path.join(SITE, "sitemap.xml"), "utf8");
  const sm = /<sitemapindex/.test(idx) ? [...idx.matchAll(/<sitemap><loc>[^<]*\/([^\/<]+)<\/loc>/g)]
    .map((m) => fs.readFileSync(path.join(SITE, m[1]), "utf8")).join("\n") : idx;
  let rels = [...sm.matchAll(/<loc>[^<]*?\/taxbachat\/([^<]*)<\/loc>/g)].map((m) => m[1]);
  if (filters.length) rels = rels.filter((r) => filters.some((f) => r.includes(f)));
  if (!rels.length) { console.log("No pages match " + filters.join(" ")); process.exit(1); }
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  const phone = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 1, isMobile: true, hasTouch: true, serviceWorkers: "block" });
  const desk = await browser.newContext({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1, serviceWorkers: "block" });
  let fail = 0, n = 0;
  for (const rel of rels) {
    const t = bySlug[rel.replace(/\/$/, "").replace(LANG_RX, "")];
    const q = t && t.example && Object.keys(t.example).length
      ? "?" + Object.entries(t.example).map(([k, v]) => encodeURIComponent(k) + "=" + encodeURIComponent(v)).join("&") : "";
    for (const [name, ctx] of [["phone", phone], ["desktop", desk]]) {
      const page = await ctx.newPage();
      const errs = [];
      page.on("pageerror", (e) => errs.push(e.message));
      page.on("console", (m) => { if (m.type() === "error") errs.push(m.text()); });
      page.on("requestfailed", (r) => errs.push("request failed: " + r.url()));
      page.on("request", (r) => { if (!r.url().startsWith(base.replace(/taxbachat\/$/, "")) && !r.url().startsWith("data:")) errs.push("calls out to " + r.url()); });
      const res = await page.goto(base + rel + q, { waitUntil: "load" });
      await page.waitForTimeout(250);
      const bad = errs.slice();
      if (!res || res.status() !== 200) bad.push("status " + (res && res.status()));
      const info = await page.evaluate(() => {
        const W = document.documentElement.clientWidth, wide = [];
        if (document.documentElement.scrollWidth > W + 1) {
          document.querySelectorAll("body *").forEach((el) => {
            const r = el.getBoundingClientRect();
            if (r.right > W + 1 && r.width && getComputedStyle(el).position !== "fixed" && !el.closest(".tscroll,.code,pre,.topics,.rail,.who"))
              wide.push(el.tagName.toLowerCase() + (el.id ? "#" + el.id : "") + (el.className && typeof el.className === "string" ? "." + el.className.trim().split(/\s+/).join(".") : "") + " (" + Math.round(r.right) + "px)");
          });
        }
        if (document.documentElement.scrollWidth > W + 1 && !wide.length) {
          // Text running out of its box doesn't widen the box itself: name the innermost such element.
          document.querySelectorAll("body *").forEach((el) => {
            if (el.scrollWidth > el.clientWidth + 1 && getComputedStyle(el).overflowX === "visible" &&
                ![...el.children].some((c) => c.scrollWidth > c.clientWidth + 1))
              wide.push(el.tagName.toLowerCase() + (el.className && typeof el.className === "string" ? "." + el.className.trim().split(/\s+/).join(".") : "") +
                ' "' + (el.textContent || "").trim().slice(0, 40) + '"');
          });
        }
        const copy = document.getElementById("tcopy");
        return { sw: document.documentElement.scrollWidth, W, wide: wide.slice(0, 4), h1: !!document.querySelector("h1"),
          shown: copy ? !copy.disabled : null, v: (document.getElementById("tv") || {}).textContent || "" };
      });
      if (info.sw > info.W + 1) bad.push("scrolls sideways (" + info.sw + "px > " + info.W + "px): " + info.wide.join(", "));
      if (!info.h1) bad.push("no h1");
      if (q && info.shown === false) bad.push("example values show no result: " + info.v.trim().slice(0, 80));
      if (rel === "payroll-investment-declaration/" && name === "desktop") {
        // A proof tick survives a reload; Reset clears it.
        const sel = "#tx input[data-pf]";
        if (!(await page.$(sel))) bad.push("no proof checkboxes");
        else {
          const k = await page.getAttribute(sel, "data-pf");
          if (await page.$("#tlinkkeep")) await page.click("#tlinkkeep");   // keep the example figures so the sheet is there after the reload
          await page.click("#tx input[data-pf=\"" + k + "\"]"); await page.waitForTimeout(100);
          await page.reload({ waitUntil: "load" }); await page.waitForTimeout(250);
          if (!(await page.isChecked('#tx input[data-pf="' + k + '"]'))) bad.push("proof tick lost on reload");
          { const tx = await page.textContent("#tx"); if (!/Proofs ready: 1 of/.test(tx)) bad.push("proof count not shown after reload: " + tx.slice(0, 120)); }
          await page.click("#treset"); await page.waitForTimeout(100);
          if (await page.evaluate(() => localStorage.getItem(TB.payroll.PKEY))) bad.push("Reset left the proof ticks");
        }
      }
      if (bad.length) { fail++; console.log("FAIL " + rel + " (" + name + ")\n     " + bad.join("\n     ")); }
      n++;
      await page.close();
    }
  }
  await browser.close();
  srv.close();
  console.log(rels.length + " pages, " + n + " loads, " + fail + " failed");
  process.exit(fail ? 1 : 0);
})();
