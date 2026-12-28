// The top of the home page: the search over calculators and tax breaks, the six cards, the common breaks, and the full
// list folded under "See all" (open for deep links and saved filters, complete in the HTML); each language's own page:
// its search and cards. Nothing typed reaches the web server.
//   node taxbachat/_src/tests/home_top.js      (build first)
const path = require("path"), fs = require("fs"), { chromium } = require("playwright"), serve = require("./serve");
const SITE = path.resolve(__dirname, "../..");
(async () => {
  const { srv, base } = await serve(), browser = await chromium.launch();
  let fail = 0;
  const ok = (c, m) => { if (!c) { fail++; console.log("FAIL " + m); } };
  const open = async (rel, o = {}) => {
    const ctx = await browser.newContext({ serviceWorkers: "block", viewport: { width: o.w || 390, height: 844 }, javaScriptEnabled: o.js !== false });
    if (o.saved) await ctx.addInitScript((s) => localStorage.setItem("tb-f", s), JSON.stringify(o.saved));
    const page = await ctx.newPage(), reqs = [];
    page.on("pageerror", (e) => ok(false, rel + ": " + e.message));
    page.on("request", (r) => reqs.push(r.url()));
    await page.goto(base + rel, { waitUntil: "load" });
    return { ctx, page, reqs };
  };
  const listOpen = (p) => p.$eval("#all220", (d) => d.open);

  { // the page as it opens
    const { ctx, page, reqs } = await open("");
    ok(!(await listOpen(page)), "the full list should start folded");
    const screens = await page.evaluate(() => document.documentElement.scrollHeight / innerHeight);
    ok(screens <= 12.5, `${screens.toFixed(1)} phone screens, want 12 or so`);
    ok(!reqs.some((u) => /tools\.json|breaks\.json/.test(u)), "the index loads before the search is used");
    ok(/^Every way to save income tax in India, FY /.test(await page.textContent("h1")), "h1 words");
    for (const [sel, n] of [[".hcards a", 6], [".top10 li a", 10]]) {
      const as = await page.$$eval(sel, (x) => x.map((a) => [a.getAttribute("href"), a.offsetHeight]));
      ok(as.length === n, `${sel}: ${as.length}, want ${n}`);
      for (const [h, px] of as) ok(px >= 44 && fs.existsSync(path.join(SITE, h.replace("/taxbachat/", ""), "index.html")), `${sel} ${h} ${px}px`);
    }
    // each common break's figure is the one on its row in the list
    ok(await page.evaluate(() => [...document.querySelectorAll(".top10 a")].every((a) => {
      const t = document.querySelector(`#fed .it[href="${a.getAttribute("href")}"] .upto b`).textContent;
      return t === a.querySelector("strong,em").textContent;
    })), "a common break's figure differs from the list");
    // search: calculators and breaks, then "see all" in the list
    reqs.length = 0;
    await page.fill("#hq", "HRA");
    await page.waitForSelector('#hres a[href="/taxbachat/hra-calculator/"]');
    ok(await page.$('#hres a[href="/taxbachat/hra-exemption/"]'), "HRA: no tax break found");
    await page.keyboard.press("Enter");
    ok(await page.evaluate(() => document.activeElement.closest("#hres li") !== null), "Enter does not reach the first result");
    await page.fill("#hq", "80c");
    await page.click("#hallb");
    ok(await listOpen(page) && (await page.inputValue("#q")) === "80c", "See all tax breaks does not open the filtered list");
    await page.fill("#hq", "zzqqxx <img src=x>");
    ok(/Nothing matches/.test(await page.textContent("#hres")) && !(await page.$("#hres img")), "no-match message");
    ok(!reqs.some((u) => /[?&]q=|zzqq/i.test(u)), "typed words in a request");
    await ctx.close();
  }
  for (const [rel, o, want] of [["#list", {}, true], ["?cat=home", {}, true], ["#?q=80c", {}, true],
    ["", { saved: { state: "KA", who: [], rg: "" } }, true], ["", { saved: { state: "", who: [], rg: "" } }, false], ["#regime", {}, false]]) {
    const { ctx, page } = await open(rel, o);
    ok((await listOpen(page)) === want, `${rel || "home"} ${JSON.stringify(o)}: list open should be ${want}`);
    if (rel === "#list") ok(Math.abs(await page.$eval("#list", (e) => e.getBoundingClientRect().top)) < 200, "#list not in view");
    await ctx.close();
  }
  { // a deadline picked on the rail opens the list with it
    const { ctx, page } = await open("");
    await page.click('.rail [data-when="mar31"]');
    ok(await listOpen(page) && /w=mar31/.test(page.url()), "rail does not open the list");
    await ctx.close();
  }
  { // scripts off: the list opens by itself, every break is linked, the search leads to the calculators
    const { ctx, page } = await open("", { js: false });
    ok((await page.$$("#fed .it[href]")).length >= 220, "rows missing in the HTML");
    await page.click("#all220 > summary");
    ok(await page.isVisible("#fed .it"), "no-JS: See all does not open the list");
    await page.fill("#hq", "HRA");
    await Promise.all([page.waitForURL(/calculators\/\?q=HRA/), page.press("#hq", "Enter")]);
    await ctx.close();
  }
  for (const [rel, word, slug] of [["hi/", "ग्रेच्युटी", "gratuity"], ["ur/", "HRA", "hra"], ["ta/", "HRA", "hra"]]) {
    for (const w of [360, 1280]) {
      const { ctx, page } = await open(rel, { w });
      await page.fill("#hq", word);
      ok((await page.$$(`#hres a[href*="${slug}"]`)).length > 0, `${rel} search "${word}" finds nothing`);
      const r = await page.evaluate(() => ({ hs: document.documentElement.scrollWidth > innerWidth, n: document.querySelectorAll(".hcards a").length,
        miss: [...document.querySelectorAll(".hcards a")].filter((a) => !document.querySelector(a.getAttribute("href"))).length }));
      ok(!r.hs && r.n === 6 && !r.miss, `${rel} @${w}: ${JSON.stringify(r)}`);
      await ctx.close();
    }
  }
  await browser.close(); srv.close();
  console.log(fail ? fail + " failed" : "home_top: all passed");
  process.exit(fail ? 1 : 0);
})();
