// Round 101: the block opens with the button "I have already filed", or a link to #waiting.
// The "already filed and waiting" block on the refund estimator: before the form, near the top on a phone, links that
// resolve, and the TDS refund guide pointing to it. Build first. Run: node taxbachat/_src/tests/refund_waiting.js
const { chromium } = require("playwright");
const serve = require("./serve");

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, serviceWorkers: "block" });
  const page = await ctx.newPage();
  const bad = [];
  await page.goto(base + "refund-estimator/", { waitUntil: "load" });
  if (await page.isVisible("#waiting")) bad.push("#waiting in view before it is asked for");
  await page.click('.ret-ask [data-ret="filed"]');
  await page.evaluate(() => scrollTo(0, 0));
  const info = await page.evaluate(() => {
    const w = document.getElementById("waiting"), inp = document.querySelector("main input, main select");
    if (!w) return null;
    const r = w.getBoundingClientRect();
    return { top: r.top, visible: r.height > 0 && getComputedStyle(w).visibility !== "hidden",
      before: !!inp && !!(w.compareDocumentPosition(inp) & Node.DOCUMENT_POSITION_FOLLOWING),
      heading: (w.querySelector("h2") || {}).textContent || "", n: w.querySelectorAll("li").length,
      links: [...w.querySelectorAll("a")].map((a) => a.getAttribute("href")) };
  });
  if (!info) bad.push("no #waiting");
  else {
    if (!info.visible) bad.push("#waiting not visible");
    if (!(info.top < 700)) bad.push("#waiting top " + Math.round(info.top));
    if (!info.before) bad.push("#waiting not before the first form field");
    if (info.heading !== "Already filed and waiting for your refund?") bad.push("heading: " + info.heading);
    if (info.n < 3 || info.n > 5) bad.push(info.n + " bullets");
    for (const href of info.links) {
      if (href.startsWith("#")) {
        if (!(await page.$(href))) bad.push("no anchor " + href);
      } else {
        const res = await page.request.get(new URL(href, base).href);
        if (res.status() !== 200) bad.push(href + " " + res.status());
      }
    }
  }
  await page.goto(base + "claim-a-tds-refund/", { waitUntil: "load" });
  const a = await page.$('a[href$="refund-estimator/#waiting"]');
  if (!a) bad.push("claim-a-tds-refund: no link to #waiting");
  else {
    await a.click();
    await page.waitForLoadState("load");
    if (!page.url().endsWith("refund-estimator/#waiting")) bad.push("link went to " + page.url());
    if (!(await page.isVisible("#waiting"))) bad.push("#waiting link: block not open");
    await page.click('.ret-ask [data-ret="est"]');
    if (await page.isVisible("#waiting")) bad.push("Estimate: block still open");
  }
  await browser.close();
  srv.close();
  console.log(bad.length ? "FAIL\n  " + bad.join("\n  ") : "refund_waiting: ok (" + (info ? info.links.length : 0) + " links)");
  process.exit(bad.length ? 1 : 0);
})();
