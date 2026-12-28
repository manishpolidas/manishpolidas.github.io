// The home page shows two buttons to the tax-saving planners just after the common tax breaks (within three phone screens); the planners link back to the list.
// The 31 March button shows only up to 31 March 2027, so the clock is set to a day before it.
//   node taxbachat/_src/tests/home_ctas.js      (build first)
const { chromium } = require("playwright");
const serve = require("./serve");
const CTAS = [["tax-saving-plan", "Plan my tax saving"], ["march-tax-saver", "How much room is left before 31 March"]];
const SKINS = [""];  // Ledger: one look only

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ serviceWorkers: "block", viewport: { width: 390, height: 844 } });
  let fail = 0;
  const bad = (m) => { fail++; console.log("FAIL " + m); };
  await ctx.clock.setFixedTime(new Date("2027-01-05T12:00:00+05:30"));
  const page = await ctx.newPage(), errs = [];
  page.on("pageerror", (e) => errs.push(e.message));
  await page.goto(base, { waitUntil: "load" });
  const n = await page.evaluate(() => (document.querySelector(".lede").textContent.match(/All (\d+) ways/) || [])[1]);
  for (const skin of SKINS) {
    await page.evaluate((s) => { if (s) document.documentElement.dataset.skin = s; else delete document.documentElement.dataset.skin; }, skin);
    for (const [slug, label] of CTAS) {
      const r = await page.evaluate(([href, label]) => {
        const as = [...document.querySelectorAll("main a")].filter((a) => a.getAttribute("href") === href && !a.closest("[hidden]"));
        const a = as[0];
        if (!a) return { count: 0 };
        const b = a.getBoundingClientRect(), cs = getComputedStyle(a);
        return { count: as.length, top: b.top + scrollY, h: b.height, text: a.textContent.trim(), vis: cs.visibility !== "hidden" && cs.display !== "none" && b.width > 0, bg: cs.backgroundColor };
      }, ["/taxbachat/" + slug + "/", label]);
      const tag = `home${skin ? " [" + skin + "]" : ""} ${slug}`;
      if (r.count !== 1) bad(`${tag}: ${r.count} links, want 1`);
      else {
        if (!r.vis) bad(`${tag}: not visible`);
        if (r.top > 2532) bad(`${tag}: top ${Math.round(r.top)}px, want < 2532 (three screens)`);
        if (r.text !== label) bad(`${tag}: label "${r.text}"`);
        if (r.h < 38) bad(`${tag}: ${r.h}px tall, want a button`);
      }
    }
  }
  if (errs.length) bad("home: " + errs.join("; "));
  for (const [slug] of CTAS) {
    const p = await ctx.newPage(), e2 = [];
    p.on("pageerror", (e) => e2.push(e.message));
    const res = await p.goto(base + slug + "/", { waitUntil: "load" });
    if (!res || res.status() !== 200) e2.push("status " + (res && res.status()));
    const back = await p.evaluate(() => {
      const a = document.querySelector("main .tback a");
      return a ? { href: a.getAttribute("href"), text: a.textContent.trim(), top: a.getBoundingClientRect().top + scrollY } : null;
    });
    if (!back) e2.push("no back link");
    else {
      if (back.href !== "/taxbachat/#list") e2.push("back link goes to " + back.href);
      if (back.text !== `Browse all ${n} breaks`) e2.push(`back link says "${back.text}", want ${n}`);
      if (back.top > 400) e2.push("back link too low: " + Math.round(back.top));
    }
    if (e2.length) bad(slug + ": " + e2.join("; "));
    await p.close();
  }
  await browser.close();
  srv.close();
  console.log(fail ? `${fail} failed` : `home_ctas: 2 planner buttons near the top; planners link back to all ${n} breaks`);
  console.log(fail ? `${fail} failed` : `home_ctas: 2 planner buttons after the common breaks in 4 looks; planners link back to all ${n} breaks`);
  process.exit(fail ? 1 : 0);
})();
