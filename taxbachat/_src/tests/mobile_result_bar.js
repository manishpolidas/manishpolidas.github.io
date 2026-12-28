// Phone result bar (static/rbar.js, the "Phone result bar" block in site.css, every calculator) at 390px:
// hidden with no result and while the headline is on screen; shown once the headline is below the screen, with the
// headline's text after every edit; "See result" scrolls to it; nothing on the page moves when it shows; a focused field
// is not left under it; no live region of its own; text and link 4.5:1 or better in every look, light and dark;
// hidden when printing; no slide under reduced motion; never on a wide screen; Hindi pages; every
// calculator has it, with the figure large when the answer is an amount and words alone when it is not.
//   node taxbachat/_src/tests/mobile_result_bar.js   (build first)
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");
const SITE = path.resolve(__dirname, "../..");
const TOOLS = JSON.parse(fs.readFileSync(path.join(SITE, "tools.json"), "utf8")).tools;
const EX = Object.fromEntries(TOOLS.map((t) => [t.slug, t.example || {}]));
const SKINS = ["classic", "calm", "editorial", "soft"];
// [page, field to type a figure into, figure, a second figure]
const PAGES = [
  ["income-tax-calculator", "#salary", null, "2400000"],
  ["old-vs-new", "#gross", "1500000", "2600000"],
  ["salary-simulator", "#salary", "1500000", "2200000"],
  ["hra-calculator", "#rent", null, "480000"],
  ["hi/income-tax-calculator", "#salary", null, "2400000"],
  ["hi/old-vs-new", "#gross", "1500000", "2600000"],
];
const norm = (s) => String(s || "").replace(/\s+/g, " ").trim();

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  let fail = 0, checks = 0;
  const ok = (c, m) => { checks++; if (!c) { fail++; console.log("FAIL " + m); } };
  const state = (page) => page.evaluate(() => {
    const b = document.getElementById("rbar"), v = document.querySelector(".calc[data-rbar] .out .verdict");
    if (!b) return null;
    const cs = getComputedStyle(b), r = b.getBoundingClientRect();
    return { on: b.classList.contains("on") && cs.visibility === "visible" && cs.display !== "none" && r.top < innerHeight,
      text: norm(b.querySelector(".rbar-t").textContent), head: norm(v.textContent), link: norm(b.querySelector(".rbar-a").textContent),
      top: r.top, html: document.documentElement.classList.contains("rbar-on") };
    function norm(s) { return String(s || "").replace(/\s+/g, " ").trim(); }
  });
  const open = async (ctx, rel, val, field) => {
    const page = await ctx.newPage(), errs = [];
    page.on("pageerror", (e) => errs.push(e.message));
    const slug = rel.replace(/^hi\//, ""), q = val ? "" : "?" + new URLSearchParams(EX[slug]).toString();
    await page.goto(base + rel + "/" + q, { waitUntil: "load" });
    if (val) await page.fill(field, val);
    await page.waitForTimeout(300);
    await page.evaluate(() => scrollTo(0, 0));
    await page.waitForTimeout(250);
    return { page, errs };
  };

  // 1. Behaviour on each page, classic light.
  for (const [rel, field, val, val2] of PAGES) {
    const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, serviceWorkers: "block" });
    // empty form: no bar
    {
      const page = await ctx.newPage();
      await page.goto(base + rel + "/", { waitUntil: "load" });
      await page.evaluate(() => localStorage.clear());
      await page.reload({ waitUntil: "load" });
      await page.waitForTimeout(300);
      const s = await state(page);
      ok(s && !s.on, rel + ": bar shown with no result");
      await page.close();
    }
    const { page, errs } = await open(ctx, rel, val, field);
    let s = await state(page);
    ok(s && s.on, rel + ": bar not shown with the result below the screen");
    ok(s && s.text === s.head && s.text.length > 3, rel + ": bar text '" + (s && s.text) + "' is not the headline '" + (s && s.head) + "'");
    ok(s && s.link === (rel.startsWith("hi/") ? "नतीजा देखें" : "See result"), rel + ": link text " + (s && s.link));
    ok(s && s.html, rel + ": html.rbar-on not set");
    // no live region of its own, and not inside one
    const live = await page.evaluate(() => {
      const b = document.getElementById("rbar");
      return [b, ...b.querySelectorAll("*")].some((e) => e.hasAttribute("aria-live") || ["status", "alert", "log"].includes(e.getAttribute("role")))
        || !!b.parentElement.closest("[aria-live],[role=status]");
    });
    ok(!live, rel + ": the bar is a live region (the result panel already is)");
    // after each edit the text is the headline's
    await page.fill(field, val2);
    await page.waitForTimeout(350);
    s = await state(page);
    ok(s && s.text === s.head, rel + ": after an edit, bar '" + (s && s.text) + "' vs headline '" + (s && s.head) + "'");
    await page.fill(field, "1234567");
    await page.waitForTimeout(350);
    s = await state(page);
    ok(s && s.text === s.head, rel + ": after a second edit, bar '" + (s && s.text) + "' vs headline '" + (s && s.head) + "'");
    // nothing on the page moves when the bar shows or hides: the page height and the form's place are unchanged
    // Back to a figure whose headline is below the screen from the top of the page: with 12,34,567 old-vs-new hides its
    // deductions row, so its headline is already on screen there and the bar is rightly off.
    await page.fill(field, val2);
    await page.waitForTimeout(350);
    await page.evaluate(() => scrollTo(0, 0)); await page.waitForTimeout(250);
    ok((await state(page)).on, rel + ": bar not shown at the top of the page");
    const lay = await page.evaluate(async () => {
      const f = document.querySelector(".calc[data-rbar] form"), m = () => [document.documentElement.scrollHeight, Math.round(f.getBoundingClientRect().top + scrollY)];
      const a = m(), b = document.getElementById("rbar");
      b.classList.remove("on"); document.documentElement.classList.remove("rbar-on");
      await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r)));
      const c = m(); b.classList.add("on"); document.documentElement.classList.add("rbar-on");
      let cls = 0;
      try { cls = performance.getEntriesByType("layout-shift").reduce((t, e) => t + (e.hadRecentInput ? 0 : e.value), 0); } catch (e) {}
      return { a, c, pos: getComputedStyle(b).position, cls };
    });
    ok(lay.pos === "fixed" && lay.a.join() === lay.c.join(), rel + ": layout moves with the bar " + JSON.stringify(lay));
    ok(lay.cls < 0.01, rel + ": layout shift " + lay.cls);
    // a focused field is not left under the bar
    const cover = await page.evaluate(async (sel) => {
      const el = document.querySelector(sel), b = document.getElementById("rbar");
      const r0 = el.getBoundingClientRect(), bt = b.getBoundingClientRect().top;
      scrollBy(0, r0.bottom - bt + 4 - (r0.height / 2));   // the field's lower half under the bar
      document.activeElement && document.activeElement.blur();
      await new Promise((r) => setTimeout(r, 50));
      el.focus();
      await new Promise((r) => setTimeout(r, 200));
      const r = el.getBoundingClientRect();
      return { bottom: r.bottom, top: b.getBoundingClientRect().top, on: b.classList.contains("on") };
    }, field);
    ok(!cover.on || cover.bottom <= cover.top, rel + ": focused field under the bar " + JSON.stringify(cover));
    const sp = await page.evaluate(() => getComputedStyle(document.documentElement).scrollPaddingBottom);
    ok(parseFloat(sp) > 40, rel + ": scroll-padding-bottom " + sp);
    // See result scrolls to the result; the bar goes once the headline is on screen
    await page.evaluate(() => { document.activeElement && document.activeElement.blur(); scrollTo(0, 0); });
    await page.waitForTimeout(250);
    await page.click("#rbar .rbar-a");
    await page.waitForTimeout(900);
    const seen = await page.evaluate(() => {
      const v = document.querySelector(".calc[data-rbar] .out .verdict").getBoundingClientRect();
      return { inView: v.top >= 0 && v.bottom <= innerHeight, focus: !!document.activeElement.closest(".out"), hash: location.hash };
    });
    s = await state(page);
    ok(seen.inView, rel + ": See result did not bring the headline on screen");
    ok(seen.focus, rel + ": focus did not move to the result");
    ok(seen.hash === "", rel + ": See result changed the address " + seen.hash);
    ok(s && !s.on && !s.html, rel + ": bar still shown with the headline on screen");
    // scrolled past the result (reading the page below): no bar over the footer
    await page.evaluate(() => scrollTo(0, document.documentElement.scrollHeight));
    await page.waitForTimeout(300);
    s = await state(page);
    ok(s && !s.on, rel + ": bar shown with the result above the screen");
    // printing
    await page.evaluate(() => scrollTo(0, 0)); await page.waitForTimeout(250);
    await page.emulateMedia({ media: "print" });
    ok(await page.evaluate(() => getComputedStyle(document.getElementById("rbar")).display) === "none", rel + ": bar prints");
    await page.emulateMedia({ media: "screen" });
    ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), rel + ": horizontal scroll at 390px");
    ok(errs.length === 0, rel + ": " + errs.join("; "));
    await ctx.close();
  }

  // 2. Contrast and motion in every look, light and dark (two pages each, one Hindi).
  const lum = (c) => { const [r, g, b] = c.map((x) => { x /= 255; return x <= 0.03928 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4); }); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
  const ratio = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
  for (const scheme of ["light", "dark"]) {
    for (const skin of SKINS) {
      for (const motion of ["no-preference", "reduce"]) {
        if (motion === "reduce" && scheme === "dark") continue;
        const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, colorScheme: scheme, reducedMotion: motion, serviceWorkers: "block" });
        await ctx.addInitScript((k) => { try { if (k !== "classic") localStorage.setItem("tb-skin", k); } catch (e) {} }, skin);
        for (const [rel, field, val] of [PAGES[0], PAGES[5]]) {
          const tag = `${skin}/${scheme}/${motion}/${rel}`;
          const { page, errs } = await open(ctx, rel, val, field);
          const c = await page.evaluate(() => {
            const rgb = (s) => (s.match(/[\d.]+/g) || []).slice(0, 3).map(Number);
            const b = document.getElementById("rbar"), bs = getComputedStyle(b);
            return { on: b.classList.contains("on"), bg: rgb(bs.backgroundColor), t: rgb(getComputedStyle(b.querySelector(".rbar-t")).color),
              a: rgb(getComputedStyle(b.querySelector(".rbar-a")).color), dur: bs.transitionDuration, skin: document.documentElement.getAttribute("data-skin") };
          });
          ok(c.on, tag + ": bar not shown");
          ok((c.skin || "classic") === skin, tag + ": look is " + c.skin);
          const rt = ratio(c.t, c.bg), ra = ratio(c.a, c.bg);
          ok(rt >= 4.5 && ra >= 4.5, tag + ": contrast text " + rt.toFixed(2) + ", link " + ra.toFixed(2));
          const moves = c.dur.split(",").some((d) => parseFloat(d) > 0);
          ok(motion === "reduce" ? !moves : moves, tag + ": transition-duration " + c.dur);
          ok(errs.length === 0, tag + ": " + errs.join("; "));
          await page.close();
        }
        await ctx.close();
      }
    }
  }

  // 3. Wide screens never get the bar; a tool that doesn't opt in has none.
  {
    const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 }, serviceWorkers: "block" });
    const { page } = await open(ctx, "income-tax-calculator", null, "#salary");
    await page.setViewportSize({ width: 1280, height: 500 });
    await page.evaluate(() => scrollTo(0, 0));
    await page.waitForTimeout(250);
    ok(await page.evaluate(() => getComputedStyle(document.getElementById("rbar")).display) === "none", "1280px: bar shown");
    // narrowing the window brings it back without a reload
    await page.setViewportSize({ width: 390, height: 600 });
    await page.evaluate(() => scrollTo(0, 0));
    await page.waitForTimeout(350);
    const s = await state(page);
    ok(s && s.on, "1280px to 390px: bar not shown after narrowing");
    // every calculator has the bar: money answers show the figure large, word answers only the headline's words
    for (const [slug, money] of [["gratuity-calculator", true], ["train-ticket-refund-calculator", true], ["residential-status-calculator", false], ["which-itr-form", false]]) {
      await page.goto(base + slug + "/?" + new URLSearchParams(EX[slug]), { waitUntil: "load" });
      await page.evaluate(() => scrollTo(0, 0)); await page.waitForTimeout(350);
      const b = await state(page), f = await page.evaluate(() => { const x = document.querySelector("#rbar .rbar-f"); return x.hidden ? "" : x.textContent; });
      ok(b && b.on && b.text === b.head, slug + ": bar '" + (b && b.text) + "' vs headline '" + (b && b.head) + "'");
      ok(money ? /^₹/.test(f) && b.head.includes(f) : f === "", slug + ": large figure '" + f + "'");
    }
    await ctx.close();
  }
  await browser.close(); srv.close();
  console.log(fail ? fail + " of " + checks + " checks failed" : "mobile result bar: " + checks + " checks passed");
  process.exit(fail ? 1 : 0);
})();
