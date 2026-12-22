// Home page: "Coming up in the next 30 days". The tax calendar rows (tools/tax_calendar.py, through DATA.soon) due
// from today to 30 days on, India time, with "today" / "in N days"; hidden when none is due and with scripts off; the
// 31 December belated return stays on its own card (deadline_card()) and is not repeated. Also: no layout shift, every
// look in light and dark, 390px, reduced motion.
//   node taxbachat/_src/tests/home_soon.js      (build first)
const path = require("path"), fs = require("fs");
const { chromium } = require("playwright");
const serve = require("./serve");
const SITE = path.resolve(__dirname, "../..");

// [India time, rows wanted as "date label|countdown|title starts with"], or [] for a hidden strip.
const CASES = [
  ["2026-12-22T10:00:00+05:30", ["31 Dec|in 9 days|Last day to declare foreign assets",
    "15 Jan|in 24 days, roughly|Employer asks for investment proofs"]],
  ["2027-03-01T10:00:00+05:30", ["15 Mar|in 14 days|Last advance tax instalment", "31 Mar|in 30 days|Last day to invest for 80C",
    "31 Mar|in 30 days|Last day to book gains", "31 Mar|in 30 days|Pay small suppliers", "31 Mar|in 30 days|Last day to correct your 2025-26 return"]],
  ["2027-03-15T23:30:00+05:30", ["15 Mar|today|Last advance tax instalment", "31 Mar|in 16 days|Last day to invest for 80C",
    "31 Mar|in 16 days|Last day to book gains", "31 Mar|in 16 days|Pay small suppliers", "31 Mar|in 16 days|Last day to correct your 2025-26 return",
    "1 Apr|in 17 days|New tax year 2027-28"]],
  ["2027-07-15T10:00:00+05:30", ["31 Jul|in 16 days|Foreign tax credit form", "31 Jul|in 16 days|File your return for tax year 2026-27",
    "31 Jul|in 16 days|Quarterly TDS return for April to June"]],
  ["2027-02-05T10:00:00+05:30", []],
  // 18:31 UTC on 4 Feb is 5 Feb in India: still nothing; 14 Feb in India brings 15 March in.
  ["2027-02-04T18:31:00Z", []],
  ["2027-02-13T18:31:00Z", ["15 Mar|in 29 days|Last advance tax instalment"]],
];

(async () => {
  const { srv, base } = await serve();
  const origin = base.replace(/taxbachat\/$/, "");
  const browser = await chromium.launch();
  let fail = 0;
  const bad = (m) => { fail++; console.log("FAIL " + m); };
  const open = async (when, opts = {}) => {
    const ctx = await browser.newContext({ serviceWorkers: "block", viewport: { width: opts.w || 390, height: 844 },
      reducedMotion: opts.rm || "no-preference", colorScheme: opts.scheme || "light", javaScriptEnabled: opts.js !== false });
    if (opts.skin && opts.skin !== "classic") await ctx.addInitScript((k) => { try { localStorage.setItem("tb-skin", k); } catch (e) {} }, opts.skin);
    await ctx.addInitScript(() => {
      // Layout shifts the strip causes: shifted nodes at or after it in the page (other dated parts above it, such
      // as the season strip and the deadline card, are theirs to check).
      window.__shift = [];
      try { new PerformanceObserver((l) => { for (const e of l.getEntries()) if (!e.hadRecentInput) window.__shift.push(e); })
        .observe({ type: "layout-shift", buffered: true }); } catch (e) {}
    });
    const page = await ctx.newPage(), errs = [];
    if (when) await page.clock.setFixedTime(new Date(when));
    page.on("pageerror", (e) => errs.push(e.message));
    page.on("request", (r) => { if (!r.url().startsWith(origin) && !r.url().startsWith("data:")) errs.push("calls out to " + r.url()); });
    await page.goto(base, { waitUntil: "load" });
    await page.waitForTimeout(200);
    return { ctx, page, errs };
  };
  const read = (page) => page.evaluate(() => {
    const box = document.getElementById("soon");
    const rows = [...document.querySelectorAll("#soonl li:not(.more)")].map((li) => ({
      d: li.querySelector("time b").textContent, n: li.querySelector("time i").textContent,
      t: li.querySelector(":scope > div > b").textContent, a: li.querySelector(":scope > div > a").getAttribute("href"),
      aH: li.querySelector(":scope > div > a").getBoundingClientRect().height }));
    const card = document.querySelector(".dlcard");
    return { shown: !!box && !box.hidden && box.offsetHeight > 0, rows, text: box ? box.textContent : "",
      card: !!card && !card.hidden && card.offsetHeight > 0, hscroll: document.documentElement.scrollWidth > innerWidth,
      top: box ? box.getBoundingClientRect().top + scrollY : 0,
      cls: window.__shift.reduce((t, e) => t + (e.sources.some((x) => x.node && (x.node === box ||
        (box.compareDocumentPosition(x.node) & (Node.DOCUMENT_POSITION_FOLLOWING | Node.DOCUMENT_POSITION_CONTAINED_BY)))) ? e.value : 0), 0) };
  });

  for (const [when, want] of CASES) {
    for (const w of [390, 1280]) {
      const { ctx, page, errs } = await open(when, { w }), r = await read(page), tag = `${when} @${w}`;
      if (errs.length) bad(`${tag}: ${errs.join("; ")}`);
      if (!want.length) { if (r.shown || r.rows.length) bad(`${tag}: shown with ${r.rows.length} rows`); }
      else {
        if (!r.shown) bad(`${tag}: not shown`);
        const got = r.rows.map((x) => `${x.d}|${x.n}|${x.t}`);
        if (got.length !== want.length || want.some((s, i) => !got[i] || !got[i].startsWith(s))) bad(`${tag}: rows\n  got  ${got.join("\n       ")}\n  want ${want.join("\n       ")}`);
        for (const x of r.rows) {
          const f = path.join(SITE, x.a.replace(/^\/taxbachat\//, ""), "index.html");
          if (!fs.existsSync(f)) bad(`${tag}: broken link ${x.a}`);
          if (w === 390 && x.aH < 44) bad(`${tag}: link ${x.a} is ${x.aH}px tall at 390px`);
        }
      }
      // The card's own deadline (the 2025-26 belated return) is never repeated in the strip.
      if (/late return for 2025-26/i.test(r.text)) bad(`${tag}: strip repeats the 31 December card`);
      if (r.hscroll) bad(`${tag}: sideways scroll`);
      if (r.cls > 0) bad(`${tag}: layout shift ${r.cls.toFixed(3)} from the strip`);
      // Below the first screen, so showing it moves nothing in view.
      if (r.shown && r.top < 844) bad(`${tag}: strip starts at ${Math.round(r.top)}px, inside the first screen`);
      await ctx.close();
    }
  }
  // On 22 December the card (belated return) and the strip show together.
  {
    const { ctx, page } = await open("2026-12-22T10:00:00+05:30"), r = await read(page);
    if (!r.card || !r.shown) bad(`22 Dec: card ${r.card}, strip ${r.shown}`);
    await ctx.close();
  }
  // Scripts off: hidden.
  {
    const { ctx, page } = await open(null, { js: false });
    if (!(await page.$eval("#soon", (b) => b.hidden && b.offsetHeight === 0))) bad("no-JS: strip visible");
    await ctx.close();
  }
  // Every look, light and dark, at 390px and with reduced motion: shown, readable (contrast 4.5:1), no sideways scroll.
  const lum = (c) => {
    const m = c.match(/[\d.]+/g).map(Number).slice(0, 3).map((v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); });
    return 0.2126 * m[0] + 0.7152 * m[1] + 0.0722 * m[2];
  };
  for (const skin of ["classic", "calm", "editorial", "soft"]) {
    for (const scheme of ["light", "dark"]) {
      const { ctx, page, errs } = await open("2027-03-01T10:00:00+05:30", { skin, scheme, rm: "reduce" }), tag = `${skin}/${scheme}`;
      const r = await read(page);
      const cols = await page.evaluate(() => {
        const bgOf = (el) => { for (; el; el = el.parentElement) { const b = getComputedStyle(el).backgroundColor; if (b && !/rgba\(.*,\s*0\)$|transparent/.test(b)) return b; } return "rgb(255,255,255)"; };
        return ["#soonl time b", "#soonl time i", "#soonl li > div > b", "#soonl li > div > span", "#soonl li > div > a", ".soon h2"].map((s) => {
          const el = document.querySelector(s); return [s, getComputedStyle(el).color, bgOf(el)];
        });
      });
      if (errs.length) bad(`${tag}: ${errs.join("; ")}`);
      if (!r.shown || r.rows.length !== 5) bad(`${tag}: shown ${r.shown}, ${r.rows.length} rows`);
      if (r.hscroll) bad(`${tag}: sideways scroll`);
      for (const [s, fg, bg] of cols) {
        const a = lum(fg), b = lum(bg), ratio = (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05);
        if (ratio < 4.5) bad(`${tag}: ${s} contrast ${ratio.toFixed(2)} (${fg} on ${bg})`);
      }
      await ctx.close();
    }
  }
  await browser.close(); srv.close();
  console.log(fail ? fail + " failures" : "home soon strip: all checks passed");
  process.exit(fail ? 1 : 0);
})();
