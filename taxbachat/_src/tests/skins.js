// Colours: the one look (Ledger), light and dark.
// Checks the contrast of every text/background pair of site.css variables (4.5:1) and of borders and focus (3:1), that a
// colour theme saved in the past (tb-skin) is dropped quietly with the dark or light choice kept, that no theme button is
// left, the dark switch, the browser-bar colour and manifest, and key pages for errors, outside calls and sideways scroll.
//   node taxbachat/_src/tests/skins.js      (build first)
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");
const SITE = path.resolve(__dirname, "../..");
const PAGES = ["", "calculators/", "income-tax-calculator/", "hi/income-tax-calculator/", "ur/", "calendar/", "my/", "family-return-tracker/", "tds-deductor-ledger/"];
const BG = { light: "#F5F0E6", dark: "#14120F" };
const TEXT = [], LINE = [];
for (const b of ["bg", "face", "paper"]) {
  for (const f of ["ink", "muted", "accText", "accent", "green", "save", "red", "warn", "bad", "ok", "amber", "mut"]) TEXT.push([f, b]);
  for (const f of ["rule", "fld", "edge", "acc", "focus"]) LINE.push([f, b]);
}
TEXT.push(["ink", "hair"], ["muted", "hair"], ["ink", "tint"], ["muted", "tint"], ["ink", "mark"], ["onInk", "ink"], ["onAcc", "acc"], ["accent-ink", "accent"], ["save-ink", "save"], ["onGreen", "green"],
  ["band-ink", "band"], ["band-muted", "band"], ["band-acc", "band"], ["save-band-ink", "save-band"]);
LINE.push(["band-rule", "band"], ["band-acc", "band"]);

(async () => {
  const { srv, base } = await serve();
  const origin = base.replace(/taxbachat\/$/, "");
  const browser = await chromium.launch();
  let fail = 0, n = 0;
  const ok = (c, m) => { n++; if (!c) { fail++; console.log("FAIL " + m); } };
  const lum = (h) => { const v = [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16) / 255).map((x) => (x <= 0.03928 ? x / 12.92 : ((x + 0.055) / 1.055) ** 2.4)); return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]; };
  const ratio = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
  // how: the device's setting alone, or the opposite device setting with the visitor's saved choice
  for (const [mode, device, saved] of [["light", "light", null], ["dark", "dark", null], ["dark", "light", "dark"], ["light", "dark", "light"]]) {
    const tag = mode + (saved ? " (saved)" : "");
    const ctx = await browser.newContext({ colorScheme: device, serviceWorkers: "block" });
    await ctx.addInitScript((t) => { if (!sessionStorage.s) { sessionStorage.s = 1; localStorage.setItem("tb-skin", "calm"); if (t) localStorage.setItem("tb-theme", t); } }, saved);
    const page = await ctx.newPage();
    await page.goto(base, { waitUntil: "load" });
    const names = [...new Set(TEXT.concat(LINE).flat())];
    const r = await page.evaluate((names) => {
      const c = document.createElement("canvas").getContext("2d"), s = getComputedStyle(document.documentElement), v = {};
      names.forEach((k) => { const x = s.getPropertyValue("--" + k).trim(); c.fillStyle = "#010203"; c.fillStyle = x; v[k] = c.fillStyle; });
      return { v, skin: document.documentElement.getAttribute("data-skin"), old: localStorage.getItem("tb-skin"), theme: localStorage.getItem("tb-theme"),
        meta: [...document.querySelectorAll('meta[name="theme-color"]')].map((m) => m.content), body: getComputedStyle(document.body).backgroundColor,
        picker: !!document.querySelector('#look,#my-look,[name^="tb-look"]') };
    }, names);
    for (const k of names) ok(r.v[k] !== "#010203", `${tag}: --${k} is not a colour`);
    for (const [f, b] of TEXT) ok(ratio(r.v[f], r.v[b]) >= 4.5, `${tag}: --${f} on --${b} ${ratio(r.v[f], r.v[b]).toFixed(2)} < 4.5`);
    for (const [f, b] of LINE) ok(ratio(r.v[f], r.v[b]) >= 3, `${tag}: --${f} line on --${b} ${ratio(r.v[f], r.v[b]).toFixed(2)} < 3`);
    ok(r.v.bg.toUpperCase() === BG[mode], `${tag}: page colour ${r.v.bg}`);
    ok(r.meta.length === 2 && r.meta.every((m) => m.toUpperCase() === BG[mode]), `${tag}: browser bar ${r.meta}`);
    ok(r.skin === null && r.old === null, `${tag}: old colour theme still kept (${r.skin}, ${r.old})`);
    ok(r.theme === saved, `${tag}: dark or light choice changed to ${r.theme}`);
    ok(!r.picker, `${tag}: a colour-theme picker is on the page`);
    await ctx.close();
  }
  // The dark switch still works and is remembered.
  {
    const ctx = await browser.newContext({ colorScheme: "light", serviceWorkers: "block" }), page = await ctx.newPage();
    await page.goto(base, { waitUntil: "load" });
    await page.click("#theme");
    await page.waitForFunction(() => document.documentElement.getAttribute("data-theme") === "dark");
    await page.reload({ waitUntil: "load" });
    ok(await page.evaluate(() => document.documentElement.getAttribute("data-theme") === "dark" && document.getElementById("theme").getAttribute("aria-pressed") === "true"), "dark choice not kept after a reload");
    await ctx.close();
  }
  const man = JSON.parse(fs.readFileSync(path.join(SITE, "manifest.webmanifest"), "utf8")), home = fs.readFileSync(path.join(SITE, "index.html"), "utf8");
  ok(man.theme_color === BG.light && man.background_color === BG.light, "manifest colours " + man.theme_color);
  ok(home.includes(`content="${BG.light}" media`) && home.includes(`content="${BG.dark}" media`), "theme-color tags in the HTML");
  for (const [vw, mobile] of [[1280, false], [390, true]]) for (const scheme of ["light", "dark"]) {
    const ctx = await browser.newContext({ viewport: { width: vw, height: 844 }, isMobile: mobile, hasTouch: mobile, colorScheme: scheme, serviceWorkers: "block" });
    for (const rel of PAGES.filter((p) => !p || fs.existsSync(path.join(SITE, p, "index.html")))) {
      const page = await ctx.newPage(), errs = [];
      page.on("pageerror", (e) => errs.push(e.message));
      page.on("console", (m) => { if (m.type() === "error") errs.push(m.text()); });
      page.on("request", (q) => { if (!q.url().startsWith(origin) && !q.url().startsWith("data:")) errs.push("calls out to " + q.url()); });
      await page.goto(base + rel, { waitUntil: "load" });
      await page.waitForFunction(() => window.TB && TB.x, null, { timeout: 5000 }).catch(() => errs.push("site-extra.js never loaded"));
      const w = await page.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.clientWidth]);
      if (w[0] > w[1] + 1) errs.push(`sideways scroll ${w}`);
      ok(!errs.length, `${scheme}/${vw}/${rel || "home"}: ${errs.slice(0, 3).join("; ")}`);
      await page.close();
    }
    await ctx.close();
  }
  await browser.close(); srv.close();
  console.log(fail ? `skins: ${fail} failed of ${n} checks` : `skins: ${n} checks pass`);
  process.exit(fail ? 1 : 0);
})();
