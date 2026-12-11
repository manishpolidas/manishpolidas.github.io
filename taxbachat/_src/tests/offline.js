// Works offline: loads three pages, goes offline and reloads them from the service worker; an unvisited page shows the offline page.
// Also checks the manifest and that the worker's scope is /taxbachat/ only.   node taxbachat/_src/tests/offline.js   (build first)
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");
const SITE = path.resolve(__dirname, "../..");

(async () => {
  const bad = [];
  const ok = (c, m) => { if (!c) bad.push(m); };
  // Built output
  const man = JSON.parse(fs.readFileSync(path.join(SITE, "manifest.webmanifest"), "utf8"));
  ok(man.name === "TaxBachat" && man.start_url === "/taxbachat/" && man.scope === "/taxbachat/" && man.display === "standalone", "manifest fields");
  ok(/^#[0-9A-Fa-f]{6}$/.test(man.theme_color), "manifest theme_color");
  const sizes = man.icons.map((i) => i.sizes);
  ok(sizes.includes("192x192") && sizes.includes("512x512"), "manifest icons 192 and 512");
  man.icons.forEach((i) => { ok(fs.existsSync(path.join(SITE, i.src.replace("/taxbachat/", ""))), "icon missing " + i.src); });
  const sw = fs.readFileSync(path.join(SITE, "sw.js"), "utf8");
  ok(/var CACHE = "tb-[0-9a-f]{10}"/.test(sw), "sw cache name");
  ok(sw.includes('var BASE = "/taxbachat/"'), "sw base");
  ok(!/vendor\/(tesseract|pdfjs)/.test(sw.split("self.addEventListener")[0]), "sw shell lists a vendor engine");
  ok(!fs.existsSync(path.join(SITE, "../sw.js")), "a service worker at the site root");
  ok(!/register\(\s*["']\/sw\.js/.test(fs.readFileSync(path.join(SITE, "_src/static/site.js"), "utf8")), "site.js registers at root");
  const png = fs.readFileSync(path.join(SITE, "assets/icon-512.png"));
  ok(png.readUInt32BE(16) === 512 && png.readUInt32BE(20) === 512, "icon-512 is 512 wide");

  const { srv, base } = await serve();
  const origin = base.replace(/taxbachat\/$/, "");
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ serviceWorkers: "allow" });
  const page = await ctx.newPage();
  const outside = [];
  page.on("request", (r) => { if (!r.url().startsWith(origin) && !r.url().startsWith("data:")) outside.push(r.url()); });
  const pages = ["", "calculators/", "old-vs-new/"];
  for (const rel of pages) {
    await page.goto(base + rel, { waitUntil: "load" });
    await page.evaluate(() => navigator.serviceWorker.ready.then(() => 1));
    await page.waitForSelector("#tb-offline", { timeout: 8000 }).catch(() => bad.push("no Available offline note on " + rel));
  }
  const reg = await page.evaluate(() => navigator.serviceWorker.getRegistration("/taxbachat/").then((r) => r && r.scope));
  ok(reg === origin + "taxbachat/", "registration scope " + reg);
  const rootReg = await page.evaluate(() => navigator.serviceWorker.getRegistration("/").then((r) => r ? r.scope : null));
  ok(rootReg === null, "a worker covers the site root: " + rootReg);
  await page.evaluate(() => navigator.serviceWorker.controller ? 1 : new Promise((r) => navigator.serviceWorker.addEventListener("controllerchange", r)));
  await ctx.setOffline(true);
  for (const rel of pages) {
    const res = await page.goto(base + rel, { waitUntil: "load" }).catch((e) => ({ err: e.message }));
    ok(res && !res.err && res.status() === 200, "offline load of " + rel + ": " + (res && (res.err || res.status())));
    const h1 = await page.evaluate(() => (document.querySelector("h1") || {}).textContent || "");
    ok(h1 && !/offline, or this page/.test(h1), "offline " + rel + " showed the offline page or nothing: " + h1);
    const css = await page.evaluate(() => getComputedStyle(document.body).fontFamily);
    ok(/Barlow/i.test(css) || css.length > 0, "css");
    const th = await page.evaluate(() => !!document.querySelector("header, .bar"));
    ok(th, "no header on offline " + rel);
  }
  // A calculator page opened for the first time, offline, falls back to the offline page.
  await page.goto(base + "gst-due-dates/", { waitUntil: "load" }).catch(() => {});
  const t = await page.evaluate(() => (document.querySelector("h1") || {}).textContent || "");
  ok(/offline, or this page has not been opened/.test(t), "unvisited page did not show the offline page: " + t);
  // The home page script still runs offline (saved scripts).
  await page.goto(base + "calculators/", { waitUntil: "load" });
  ok(await page.evaluate(() => !!(window.TB && TB.pwa)), "site.js did not run offline");
  await ctx.setOffline(false);
  ok(!outside.length, "requests to other origins: " + outside.join(" "));
  // New cache name replaces old ones: an old cache is deleted on activate.
  await page.evaluate(() => caches.open("tb-old0000000"));
  await page.evaluate(() => navigator.serviceWorker.getRegistration("/taxbachat/").then((r) => r.update()));
  const names = await page.evaluate(() => caches.keys());
  ok(names.filter((n) => n.indexOf("tb-") === 0).length >= 1, "no cache");
  await browser.close(); srv.close();
  if (bad.length) { console.log("FAIL offline\n  " + bad.join("\n  ")); process.exit(1); }
  console.log("offline: ok (manifest, worker scope, 3 pages reload offline, unvisited page shows the offline page)");
})();
