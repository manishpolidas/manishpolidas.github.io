// Amount in words under rupee fields (round 60): static/site.js TB.amtWords and TB.awPaint, site.css .fwords.
//   1. Unit cases for TB.amtWords: 0, 999, 1000, 99999, 100000, 1250000, 10000000, 123456789, decimals, negatives.
//   2. A sample of 20 calculators (and old-vs-new and a salary page, which don't load tools.js), at 1280px and 320px:
//      typing 15,00,000 into the first rupee field shows "₹15 lakh" under it, linked by aria-describedby and not a live
//      region; nothing on the page moves (every row and the form keep their box); the readout overlaps no other text
//      and is not cut off; blank, 0 and text it can't read show nothing; count fields (days, months, ages) get none.
//   3. Three Hindi pages: "₹15 लाख", "लगभग ₹12.35 करोड़", "₹5 हज़ार".
//   4. Every look, light and dark: the readout's text is 4.5:1 or better on its background, and its background is the
//      row's (so it reads as a gap in the rule, not a patch).
//   node taxbachat/_src/tests/amount_words.js      (build first)
const { chromium } = require("playwright");
const serve = require("./serve");

const UNIT = [
  [0, ""], [999, "₹999"], [1000, "₹1 thousand"], [1500, "₹1.5 thousand"], [99999, "about ₹1 lakh"],
  [100000, "₹1 lakh"], [125000, "₹1.25 lakh"], [1250000, "₹12.5 lakh"], [1500000, "₹15 lakh"],
  [9999999, "about ₹1 crore"], [10000000, "₹1 crore"], [23000000, "₹2.3 crore"], [123456789, "about ₹12.35 crore"],
  [1e10, "₹1,000 crore"], [999.5, "₹999.5"], [1500.75, "about ₹1.5 thousand"], [12.345, "about ₹12.35"],
  [0.004, ""], [-1500000, "−₹15 lakh"], [-999, "−₹999"], [-123456789, "about −₹12.35 crore"], [NaN, ""], [Infinity, ""]
];
const PAGES = [
  ["hra-calculator", "basic"], ["income-tax-calculator"], ["in-hand-salary-calculator"], ["advance-tax-calculator"],
  ["gratuity-calculator"], ["home-loan-tax-calculator"], ["crypto-tax-calculator"], ["emi-calculator"],
  ["capital-gains-exemption-calculator"], ["gift-tax-calculator"], ["gold-tax-calculator"], ["bonus-tax-calculator"],
  ["donation-deduction-calculator"], ["deposit-interest-tax-calculator"], ["freelancer-tax-calculator"],
  ["employer-nps-calculator"], ["dividend-tax-calculator"], ["education-loan-80e-calculator"],
  ["health-insurance-80d-calculator"], ["agricultural-income-tax-calculator"],
  ["old-vs-new"], ["income-tax-on-15-lakh-salary"]
];
const HINDI = ["hi/income-tax-calculator", "hi/hra-calculator", "hi/gratuity-calculator"];
const LOOKS = ["classic", "calm", "editorial", "soft"];

let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log("FAIL " + m); } };

// In the page: boxes of everything that could move, and checks on one field's readout.
function boxes() {
  const f = document.querySelector("main form") || document.querySelector("main");
  const els = [f, ...f.querySelectorAll(".fld, fieldset, button, h2, p")];
  return els.filter((e) => { const r = e.getBoundingClientRect(); return r.width || r.height; }).map((e) => { const r = e.getBoundingClientRect(); return e.tagName.toLowerCase() + (e.id ? "#" + e.id : "") + " " + [Math.round(r.top + scrollY), Math.round(r.left), Math.round(r.width), Math.round(r.height)].join(","); })
    .concat([String(document.documentElement.scrollHeight)]);
}
function probe(id) {
  const el = document.getElementById(id), w = document.getElementById(id + "-w");
  if (!w) return { none: true };
  const r = w.getBoundingClientRect(), s = getComputedStyle(w);
  const out = { text: w.textContent, shown: !w.hidden && s.display !== "none" && r.width > 0, describ: (el.getAttribute("aria-describedby") || "").split(/\s+/).includes(w.id),
    live: !!w.closest("[aria-live]:not([aria-live=off]),[role=status],[role=alert]"), hits: [], cut: false };
  if (!out.shown) return out;
  out.cut = w.scrollWidth > w.clientWidth + 1 || r.right > document.documentElement.clientWidth + 0.5 || r.left < -0.5;
  // other visible text or controls the readout sits on (its own row's border is fine)
  const cand = document.querySelectorAll("main label, main input, main select, main textarea, main button, main p, main small, main legend, main summary, main a, main h2, main h3, main li, main .fwords");
  cand.forEach((e) => {
    if (e === w || w.contains(e) || e.contains(w)) return;
    const b = e.getBoundingClientRect(), es = getComputedStyle(e);
    if (!b.width || !b.height || es.visibility === "hidden" || e.closest("[hidden]")) return;
    // a label's box spans its grid cell; use its text lines instead
    let rects = [b];
    if (/^(LABEL|P|SMALL|LI|LEGEND|SUMMARY|A|H2|H3)$/.test(e.tagName)) { const rg = document.createRange(); rg.selectNodeContents(e); rects = [...rg.getClientRects()]; }
    if (rects.some((q) => q.width > 0 && q.left < r.right - 1 && q.right > r.left + 1 && q.top < r.bottom - 1 && q.bottom > r.top + 1))
      out.hits.push(e.tagName.toLowerCase() + (e.id ? "#" + e.id : "") + " '" + (e.textContent || e.value || "").trim().slice(0, 30) + "'");
  });
  return out;
}
function colours(id) {
  const w = document.getElementById(id + "-w");
  const rgba = (s) => { const m = (s.match(/[\d.]+/g) || []).map(Number); return m.length < 3 ? null : [m[0], m[1], m[2], m.length > 3 ? m[3] : 1]; };
  const over = (t, b) => [0, 1, 2].map((i) => t[i] * t[3] + b[i] * (1 - t[3])).concat(1);
  const lum = (c) => { const [r, g, b] = c.slice(0, 3).map((x) => { x /= 255; return x <= 0.03928 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4); }); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
  const ratio = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
  const bgOf = (e) => {
    const chain = [];
    for (let n = e; n && n.nodeType === 1; n = n.parentElement) { const c = rgba(getComputedStyle(n).backgroundColor); if (c && c[3] > 0) chain.push(c); if (c && c[3] === 1) break; }
    let col = getComputedStyle(document.documentElement).colorScheme.includes("dark") ? [18, 20, 23, 1] : [255, 255, 255, 1];
    for (let i = chain.length - 1; i >= 0; i--) col = over(chain[i], col);
    return col;
  };
  const bg = bgOf(w), row = bgOf(w.parentElement), fg = over(rgba(getComputedStyle(w).color), bg);
  return { ratio: ratio(fg, bg), same: bg.every((x, i) => Math.abs(x - row[i]) < 2), bg: bg.join(","), row: row.join(",") };
}

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  const ctxOf = (width, o = {}) => browser.newContext(Object.assign({ viewport: { width, height: 900 }, serviceWorkers: "block", isMobile: width <= 600 }, o));
  const open = async (ctx, rel) => {
    const page = await ctx.newPage(), errs = [];
    page.on("pageerror", (e) => errs.push(String(e)));
    await page.goto(base + (rel.includes("?") ? rel : rel + "/"), { waitUntil: "load" });
    await page.waitForTimeout(150);
    return { page, errs };
  };
  // the first visible rupee field: one with a readout slot
  const firstField = (page, want) => page.evaluate((want) => {
    const ok = (e) => e && document.getElementById(e.id + "-w") && e.getBoundingClientRect().width > 0 && !e.closest("[hidden],details:not([open])");
    if (want && ok(document.getElementById(want))) return want;
    const e = [...document.querySelectorAll(".fld > input[type=text]")].find(ok);
    return e ? e.id : null;
  }, want);
  const typeIn = async (page, id, s) => { await page.fill("#" + CSS_ESC(id), ""); if (s) await page.type("#" + CSS_ESC(id), s); await page.waitForTimeout(60); };
  const CSS_ESC = (s) => s.replace(/([^\w-])/g, "\\$1");

  // 1. unit cases
  {
    const ctx = await ctxOf(1280), { page } = await open(ctx, "hra-calculator");
    for (const [n, want] of UNIT) {
      const got = await page.evaluate((n) => TB.amtWords(n), n);
      ok(got === want, `amtWords(${n}) = "${got}", want "${want}"`);
    }
    await ctx.close();
  }

  // 2. calculators, wide and narrow
  for (const width of [1280, 320]) {
    const ctx = await ctxOf(width);
    for (const [rel, want] of PAGES) {
      const tag = `${rel} @${width}`, { page, errs } = await open(ctx, rel);
      const id = await firstField(page, want);
      ok(!!id, tag + ": no rupee field with a readout");
      if (!id) { await page.close(); continue; }
      await page.click("#" + CSS_ESC(id));
      await typeIn(page, id, "");
      await page.waitForTimeout(100);
      // values the page fills in from the empty field (results, defaults) settle first; then measure, type, measure
      await page.evaluate(() => window.scrollTo(0, 0));
      let p = await page.evaluate(probe, id);
      ok(!p.shown && p.text === "", `${tag}: #${id} empty shows "${p.text}"`);
      const before = await page.evaluate(boxes);
      await typeIn(page, id, "1500000");
      p = await page.evaluate(probe, id);
      ok(p.shown && p.text === "₹15 lakh", `${tag}: #${id} 1500000 shows "${p.text}" (shown ${p.shown})`);
      ok(p.describ, `${tag}: #${id} readout is not in aria-describedby`);
      ok(!p.live, `${tag}: #${id} readout is inside a live region`);
      ok(!p.cut, `${tag}: #${id} readout is cut off or off-screen`);
      ok(!p.hits.length, `${tag}: #${id} readout overlaps ${p.hits.join("; ")}`);
      // the result panel may change size with the answer, so compare the form's boxes only
      const after = await page.evaluate(boxes);
      const moved = before.slice(0, -1).map((b, i) => [b, after[i]]).filter((x) => x[0] !== x[1]);
      ok(moved.length === 0, `${tag}: typing moved ${moved.length} boxes in the form, first ${moved.length ? moved[0].join(" -> ") : ""}`);
      await typeIn(page, id, "15 lakh");
      p = await page.evaluate(probe, id);
      ok(p.text === "₹15 lakh", `${tag}: "15 lakh" shows "${p.text}"`);
      await typeIn(page, id, "1.2cr");
      p = await page.evaluate(probe, id);
      ok(p.text === "₹1.2 crore", `${tag}: "1.2cr" shows "${p.text}"`);
      for (const bad of ["0", "abc", ""]) {
        await typeIn(page, id, bad);
        p = await page.evaluate(probe, id);
        ok(!p.shown && p.text === "", `${tag}: "${bad}" shows "${p.text}"`);
      }
      // blur formats the value (15,00,000) and the readout stays
      await typeIn(page, id, "1500000");
      await page.keyboard.press("Tab");
      await page.waitForTimeout(80);
      p = await page.evaluate(probe, id);
      ok(p.text === "₹15 lakh" && p.shown, `${tag}: after leaving the field shows "${p.text}"`);
      ok(!errs.length, `${tag}: page errors ${errs.join(" | ")}`);
      await page.close();
    }
    await ctx.close();
  }

  // count fields have no readout; a shared link's values get theirs on load
  {
    const ctx = await ctxOf(1280);
    let { page } = await open(ctx, "residential-status-calculator");
    const c = await page.evaluate(() => [...document.querySelectorAll(".fld > input[type=text]")].filter((e) => /^Days/.test(e.labels[0] && e.labels[0].textContent)).map((e) => [e.id, !!document.getElementById(e.id + "-w")]));
    ok(c.length > 0, "residential-status-calculator: no Days field found to check");
    c.forEach(([id, has]) => ok(!has, `residential-status-calculator: count field #${id} has a readout`));
    await page.close();
    ({ page } = await open(ctx, "hra-calculator/?basic=1250000"));
    const t = await page.evaluate(() => (document.getElementById("basic-w") || {}).textContent);
    ok(t === "₹12.5 lakh", `hra-calculator shared link: basic shows "${t}"`);
    await page.close();
    await ctx.close();
  }

  // 3. Hindi pages
  {
    const ctx = await ctxOf(1280);
    for (const rel of HINDI) {
      const { page, errs } = await open(ctx, rel), id = await firstField(page);
      ok(!!id, rel + ": no rupee field with a readout");
      if (!id) { await page.close(); continue; }
      for (const [v, want] of [["1500000", "₹15 लाख"], ["123456789", "लगभग ₹12.35 करोड़"], ["5000", "₹5 हज़ार"]]) {
        await typeIn(page, id, v);
        await page.waitForTimeout(60);
        const p = await page.evaluate(probe, id);
        ok(p.shown && p.text === want, `${rel}: #${id} ${v} shows "${p.text}", want "${want}"`);
      }
      ok(!errs.length, `${rel}: page errors ${errs.join(" | ")}`);
      await page.close();
    }
    await ctx.close();
  }

  // 4. looks, light and dark, wide and narrow
  for (const scheme of ["light", "dark"]) for (const skin of LOOKS) for (const width of [1280, 320]) {
    const ctx = await ctxOf(width, { colorScheme: scheme });
    await ctx.addInitScript((k) => { try { if (k !== "classic") localStorage.setItem("tb-skin", k); } catch (e) {} }, skin);
    for (const rel of ["income-tax-calculator", "old-vs-new", "hi/hra-calculator"]) {
      const tag = `${rel} ${skin}/${scheme} @${width}`, { page } = await open(ctx, rel), id = await firstField(page);
      if (!id) { ok(false, tag + ": no rupee field"); await page.close(); continue; }
      const before = await page.evaluate(boxes);
      await typeIn(page, id, "2500000");
      const p = await page.evaluate(probe, id), c = await page.evaluate(colours, id), after = await page.evaluate(boxes);
      ok(p.shown, `${tag}: readout not shown`);
      ok(c.ratio >= 4.5, `${tag}: contrast ${c.ratio.toFixed(2)}`);
      ok(c.same, `${tag}: readout background ${c.bg} differs from the row's ${c.row}`);
      ok(!p.hits.length && !p.cut, `${tag}: overlaps ${p.hits.join("; ")} cut ${p.cut}`);
      ok(before.slice(0, -1).every((b, i) => b === after[i]), `${tag}: typing moved the form`);
      if (process.env.SHOTS) await page.locator("#" + CSS_ESC(id)).evaluate((e) => e.closest(".fld").scrollIntoView({ block: "center" })).then(() =>
        page.screenshot({ path: `${process.env.SHOTS}/${rel.replace(/\//g, "_")}-${skin}-${scheme}-${width}.png` }));
      await page.close();
    }
    await ctx.close();
  }

  await browser.close();
  srv.close();
  console.log(`${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
