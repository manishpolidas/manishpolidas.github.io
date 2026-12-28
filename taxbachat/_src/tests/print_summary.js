// Print summary on calculators: at print time the page shows the date, the inputs as a list, the result and an
// "information, not advice" footer, on white, with the header and menus hidden; then a PDF is made (headless Chromium).
//   node taxbachat/_src/tests/print_summary.js      (build first)
const { chromium } = require("playwright");
const serve = require("./serve");
const PAGES = [["income-tax-calculator/", "#salary", "1800000", "18,00,000"], ["hra-calculator/", "#basic", "720000", "7,20,000", { "#hra": "300000", "#rent": "25000" }],
  ["hi/income-tax-calculator/", "#salary", "1800000", "18,00,000"]];
const SKINS = ["classic"];  // Ledger: one look only

(async () => {
  const { srv, base } = await serve();
  const origin = base.replace(/taxbachat\/$/, "");
  const browser = await chromium.launch();
  let fail = 0, n = 0;
  const bad = (m) => { fail++; console.log("FAIL " + m); };
  for (const skin of SKINS) {
    const ctx = await browser.newContext({ serviceWorkers: "block", colorScheme: "dark" });
    await ctx.addInitScript((k) => { try { localStorage.clear(); if (k !== "classic") localStorage.setItem("tb-skin", k); } catch (e) {} }, skin);
    for (const [rel, sel, val, shown, more] of PAGES) {
      const page = await ctx.newPage(), errs = [], tag = `${skin}/${rel}`;
      page.on("pageerror", (e) => errs.push(e.message));
      page.on("request", (r) => { if (!r.url().startsWith(origin) && !r.url().startsWith("data:")) errs.push("calls out to " + r.url()); });
      await page.goto(base + rel, { waitUntil: "load" });
      n++;
      if (await page.isVisible("#tprint")) bad(tag + ": print button shown with no answer");
      await page.fill(sel, val);
      for (const k in more || {}) await page.fill(k, more[k]);
      await page.waitForTimeout(300);
      if (!(await page.isVisible("#tprint")) || await page.isDisabled("#tprint")) bad(tag + ": print button hidden or disabled after a result");
      await page.evaluate(() => window.dispatchEvent(new Event("beforeprint")));
      await page.emulateMedia({ media: "print" });
      const r = await page.evaluate(() => {
        const vis = (q) => { const e = document.querySelector(q); return !!e && e.getClientRects().length > 0 && getComputedStyle(e).visibility !== "hidden"; };
        const list = document.querySelector(".tps-in");
        return {
          list: list ? list.innerText : "", listVis: vis(".tps-in"), date: vis(".tps-h"), out: vis("#tout") && vis("#tv"),
          header: vis("body>header"), nav: vis("nav.links"), foot: vis("body>footer"), acts: vis(".tacts"),
          disc: (document.querySelector(".tps-f") || {}).innerText || "", discVis: vis(".tps-f"),
          bg: getComputedStyle(document.body).backgroundColor, outBg: getComputedStyle(document.querySelector("#tout")).backgroundColor,
          ink: getComputedStyle(document.querySelector("#tv")).color,
        };
      });
      if (!r.listVis || r.list.indexOf(shown) < 0) bad(tag + ": inputs list lacks " + shown + " (" + r.list.slice(0, 120) + ")");
      if (!r.date) bad(tag + ": date printed not shown");
      if (!r.out) bad(tag + ": result not visible");
      if (r.header || r.nav || r.foot || r.acts) bad(tag + ": header/nav/footer/actions visible in print");
      const en = !rel.startsWith("hi/");
      if (!r.discVis || !(en ? /Information, not advice\. Not an official computation or form\. Made with TaxBachat on .+; figures for tax year 20\d\d-\d\d\./ : /जानकारी, सलाह नहीं।.*कर वर्ष 20\d\d-\d\d/).test(r.disc)) bad(tag + ": footer disclaimer missing (" + r.disc + ")");
      for (const c of [r.bg, r.outBg]) if (!/^rgba?\(255, 255, 255/.test(c)) bad(tag + ": background not white (" + c + ")");
      if (!/^rgb\((\d{1,2}), \1, \1\)$/.test(r.ink) && !/^rgb\(0, 0, 0\)$/.test(r.ink)) bad(tag + ": text not dark (" + r.ink + ")");
      try { const pdf = await page.pdf({ format: "A4" }); if (!pdf || pdf.length < 1000) bad(tag + ": pdf empty"); } catch (e) { bad(tag + ": pdf failed " + e.message); }
      await page.emulateMedia({ media: "screen" });
      await page.evaluate(() => window.dispatchEvent(new Event("afterprint")));
      if (await page.evaluate(() => document.querySelectorAll(".tps").length)) bad(tag + ": print blocks left after printing");
      if (errs.length) bad(tag + ": " + errs.join(" | "));
      await page.close();
    }
    await ctx.close();
  }
  // The quick calculators (calc.js, the salary pages and the salary simulator) share the same summary through TB.printSummary.
  const QUICK = [["old-vs-new/", "#cprint", "#verdict", { "#gross": "1500000", "#oth": "200000" }, ["15,00,000", "2,00,000"]],
    ["hi/old-vs-new/", "#cprint", "#verdict", { "#gross": "1500000", "#oth": "200000" }, ["15,00,000", "2,00,000"]],
    ["income-tax-on-15-lakh-salary/", "#spg-print", "#spg-res .verdict", { "#spg-sal": "1800000", "#spg-oth": "200000" }, ["18,00,000", "2,00,000"]],
    ["salary-simulator/", "#sprint", "#sv", { "#salary": "1800000", "#rent": "25000" }, ["18,00,000", "25,000"]]];
  for (const skin of ["classic"]) {
    const ctx = await browser.newContext({ serviceWorkers: "block", colorScheme: "dark" });
    await ctx.addInitScript((k) => { try { localStorage.clear(); localStorage.setItem("tb-skin", k); } catch (e) {} }, skin);
    for (const [rel, btn, res, fill, want] of QUICK) {
      for (const empty of [false, true]) {
        const page = await ctx.newPage(), errs = [], tag = `${skin}/${rel}${empty ? " (nothing entered)" : ""}`;
        page.on("pageerror", (e) => errs.push(e.message));
        page.on("request", (r) => { if (!r.url().startsWith(origin) && !r.url().startsWith("data:")) errs.push("calls out to " + r.url()); });
        await page.goto(base + rel, { waitUntil: "load" });
        n++;
        await page.evaluate(() => document.querySelectorAll("#cf details").forEach((d) => { d.hidden = false; d.open = true; }));   // round 96: deductions sit in a closed row, asked only when they matter
        if (empty) { for (const k in fill) await page.fill(k, ""); }
        else for (const k in fill) await page.fill(k, fill[k]);
        await page.waitForTimeout(250);
        // the calculators' result card shows its buttons only once there is an answer (the salary pages always have one)
        const hide = empty && btn !== "#spg-print";
        if ((await page.isVisible(btn)) === hide) bad(tag + ": print button " + (hide ? "shown with no answer" : "not shown"));
        await page.evaluate(() => window.dispatchEvent(new Event("beforeprint")));
        await page.emulateMedia({ media: "print" });
        const r = await page.evaluate((res) => {
          const vis = (q) => { const e = document.querySelector(q); return !!e && e.getClientRects().length > 0 && getComputedStyle(e).visibility !== "hidden"; };
          const out = document.querySelector(".plate.out");
          return { list: (document.querySelector(".tps-in") || {}).innerText || "", date: vis(".tps-h"), res: vis(res),
            disc: (document.querySelector(".tps-f") || {}).innerText || "", discVis: vis(".tps-f"), header: vis("body>header"),
            bg: getComputedStyle(document.body).backgroundColor, outBg: getComputedStyle(out).backgroundColor };
        }, res);
        if (!empty) for (const w of want) if (r.list.indexOf(w) < 0) bad(tag + ": inputs list lacks " + w + " (" + r.list.slice(0, 160) + ")");
        if (!r.date) bad(tag + ": date printed not shown");
        if (!empty && !r.res) bad(tag + ": result not visible");
        if (r.header) bad(tag + ": header visible in print");
        const en = !rel.startsWith("hi/");
        if (!r.discVis || !(en ? /Information, not advice\. Not an official computation or form\. Made with TaxBachat on .+; figures for tax year 20\d\d-\d\d\./ : /जानकारी, सलाह नहीं।.*कर वर्ष 20\d\d-\d\d/).test(r.disc)) bad(tag + ": footer disclaimer missing (" + r.disc + ")");
        for (const c of [r.bg, r.outBg]) if (!/^rgba?\(255, 255, 255/.test(c)) bad(tag + ": background not white (" + c + ")");
        await page.emulateMedia({ media: "screen" });
        await page.evaluate(() => window.dispatchEvent(new Event("afterprint")));
        if (await page.evaluate(() => document.querySelectorAll(".tps").length + document.querySelectorAll("form.tps-on").length)) bad(tag + ": print blocks left after printing");
        if (errs.length) bad(tag + ": " + errs.join(" | "));
        await page.close();
      }
    }
    await ctx.close();
  }
  // Without the script the button stays hidden.
  {
    const ctx = await browser.newContext({ javaScriptEnabled: false, serviceWorkers: "block" }), page = await ctx.newPage();
    for (const [rel, btn] of [["income-tax-calculator/", "#tprint"], ["old-vs-new/", "#cprint"], ["hi/old-vs-new/", "#cprint"], ["income-tax-on-15-lakh-salary/", "#spg-print"], ["salary-simulator/", "#sprint"]]) {
      await page.goto(base + rel, { waitUntil: "load" });
      n++;
      if (await page.isVisible(btn)) bad("no-JS: print button shown on " + rel);
    }
    await ctx.close();
  }
  await browser.close(); srv.close();
  console.log(fail ? `print summary: ${fail} failed of ${n} pages` : `print summary: ${n} pages pass`);
  process.exit(fail ? 1 : 0);
})();
