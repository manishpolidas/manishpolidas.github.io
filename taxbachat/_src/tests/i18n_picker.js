// The language picker in the header (tools/i18n/picker.py, site.js, static/i18n.css) on an English and a Hindi page.
//   node taxbachat/_src/tests/i18n_picker.js        (build first)
// Checks: it is there only on pages with versions (and lists the same ones as data-langs); the summary shows the
// current native name (with its lang) and a hidden "Language" label in the page's language; each native name has its
// lang; keyboard (Enter opens, Tab reaches the links, Escape closes and gives focus back); with JS off it is plain links
// that work; the ?query (a calculator's inputs) is kept when switching and the figures come back; the choice goes to
// localStorage "tb-lang"; on an English page a saved language that the page has is offered in a banner (fixed, so the
// page does not move), which can be dismissed for good; nothing redirects; 44px targets at phone width; the header
// fits (no sideways scroll, picker and its list on screen) in all four looks, light and dark, 320 to 1280px; and an rtl
// smoke test on a fixture (the English page served with <html lang="ur" dir="rtl">): the bar mirrors, nothing spills.
const { chromium } = require("playwright");
const serve = require("./serve");

const EN = "hra-calculator/", HI = "hi/hra-calculator/", ONE = "calendar/";
const Q = "basic=600000&hra=300000&rent=360000";
const SKINS = ["classic", "calm", "editorial", "soft"];
const WIDTHS = [320, 360, 390, 640, 768, 1024, 1280];

(async () => {
  const { srv, base } = await serve();
  const origin = base.replace(/taxbachat\/$/, "");
  const browser = await chromium.launch();
  const fails = [];
  let n = 0;
  const ok = (cond, msg) => { n++; if (!cond) { fails.push(msg); console.log("FAIL " + msg); } };
  const ctxOf = async (opt = {}, init) => {
    const ctx = await browser.newContext(Object.assign({ serviceWorkers: "block" }, opt));
    const ext = [];
    await ctx.route((u) => !u.href.startsWith(origin), (r) => { ext.push(r.request().url()); r.abort(); });
    if (init) await ctx.addInitScript(init.fn, init.arg);
    ctx.ext = ext;
    return ctx;
  };

  // ---- markup, on the English and the Hindi page, and none on a page in English only
  {
    const ctx = await ctxOf();
    const p = await ctx.newPage();
    for (const [rel, cur, label] of [[EN, "en", "Language"], [HI, "hi", "भाषा"]]) {
      await p.goto(base + rel);
      const m = await p.evaluate(() => {
        const d = document.getElementById("tb-lang");
        if (!d) return null;
        const lj = document.getElementById("tb-langs"), data = JSON.parse((lj && lj.textContent) || "[]");
        return {
          tag: d.tagName, sum: d.querySelector("summary .lgc").textContent, sumLang: d.querySelector("summary .lgc").getAttribute("lang"),
          vh: d.querySelector("summary .vh").textContent, cur: d.querySelector("a[aria-current=page]").getAttribute("data-lang"),
          links: [...d.querySelectorAll("a[data-lang]")].map((a) => [a.getAttribute("data-lang"), a.getAttribute("href"), a.getAttribute("hreflang"), a.querySelector("span").getAttribute("lang")]),
          data: data.map((x) => [x.code, x.url]), barMarked: !!document.querySelector(".bar.has-lng"),
          ownLang: [...d.querySelectorAll("a[data-lang] > span:first-child")].every((s) => s.hasAttribute("lang"))
        };
      });
      ok(m, rel + ": no #tb-lang");
      if (!m) continue;
      ok(m.tag === "DETAILS", rel + ": picker is not <details>");
      ok(m.cur === cur, rel + ": current is " + m.cur);
      ok(m.sum === (cur === "en" ? "English" : "हिन्दी") && m.sumLang === (cur === "en" ? "en-IN" : "hi"), rel + ": summary shows " + m.sum + " lang=" + m.sumLang);
      ok(m.vh.indexOf(label) === 0, rel + ": hidden label is " + m.vh);
      ok(m.ownLang, rel + ": a native name without lang");
      ok(JSON.stringify(m.links.map((x) => [x[0], x[1]])) === JSON.stringify(m.data), rel + ": links differ from data-langs " + JSON.stringify(m.links) + " vs " + JSON.stringify(m.data));
      ok(m.links.some((x) => x[0] === "en" && x[1] === "/taxbachat/" + EN && x[2] === "en-IN") && m.links.some((x) => x[0] === "hi" && x[1] === "/taxbachat/" + HI && x[2] === "hi"), rel + ": links " + JSON.stringify(m.links));
      ok(m.barMarked, rel + ": bar not marked has-lng");
      ok(!(await p.$(".tlang")), rel + ": the old switch link is still on the page");
      ok(p.url() === base + rel, rel + ": redirected to " + p.url());
    }
    await p.goto(base + ONE);
    ok(!(await p.$("#tb-lang")) && !(await p.$(".has-lng")), ONE + ": picker on a page in one language");
    ok(!ctx.ext.length, "requests to other hosts: " + ctx.ext.join(" "));
    await ctx.close();
  }

  // ---- keyboard
  {
    const ctx = await ctxOf();
    const p = await ctx.newPage();
    await p.goto(base + EN);
    await p.focus("#tb-lang summary");
    await p.keyboard.press("Enter");
    ok(await p.evaluate(() => document.getElementById("tb-lang").open), "keyboard: Enter does not open the picker");
    await p.keyboard.press("Tab");
    ok(await p.evaluate(() => !!(document.activeElement && document.activeElement.matches("#tb-lang a[data-lang]"))), "keyboard: Tab does not reach the first language");
    await p.keyboard.press("Tab");
    ok(await p.evaluate(() => document.activeElement.getAttribute("data-lang")) === "hi", "keyboard: second Tab is not on हिन्दी");
    ok((await p.evaluate(() => document.activeElement.getAttribute("href"))) === "/taxbachat/" + HI, "keyboard: focused link lost its path");
    await p.keyboard.press("Escape");
    ok(await p.evaluate(() => !document.getElementById("tb-lang").open && document.activeElement.matches("#tb-lang summary")), "keyboard: Escape does not close and return focus to the summary");
    await p.keyboard.press("Enter");
    await p.keyboard.press("Tab"); await p.keyboard.press("Tab");
    await Promise.all([p.waitForNavigation(), p.keyboard.press("Enter")]);
    ok(p.url() === base + HI, "keyboard: Enter on हिन्दी went to " + p.url());
    // a click outside closes it
    await p.click("#tb-lang summary");
    await p.mouse.click(5, 400);
    ok(await p.evaluate(() => !document.getElementById("tb-lang").open), "a click outside does not close the picker");
    await ctx.close();
  }

  // ---- JS off: plain links
  {
    const ctx = await ctxOf({ javaScriptEnabled: false });
    const p = await ctx.newPage();
    await p.goto(base + EN);
    await p.click("#tb-lang summary");
    await Promise.all([p.waitForNavigation(), p.click('#tb-lang a[data-lang="hi"]')]);
    ok(p.url() === base + HI, "JS off: the हिन्दी link went to " + p.url());
    await Promise.all([p.waitForNavigation(), p.click("#tb-lang summary").then(() => p.click('#tb-lang a[data-lang="en"]'))]);
    ok(p.url() === base + EN, "JS off: the English link went to " + p.url());
    await ctx.close();
  }

  // ---- the query is kept, the choice is saved, the figures come back; then the offer on the English page
  {
    const ctx = await ctxOf();
    const p = await ctx.newPage();
    await p.goto(base + EN + "?" + Q);
    await p.waitForTimeout(300);
    const before = await p.evaluate(() => (document.querySelector("#tv") || {}).textContent || "");
    await p.click("#tb-lang summary");
    const [nav] = await Promise.all([p.waitForNavigation(), p.click('#tb-lang a[data-lang="hi"]')]);
    ok(nav.url().split("#")[0] === base + HI, "figures sent to the web host, or wrong page: " + nav.url());   // the figures go after "#?"; the checks below show they arrived
    await p.waitForTimeout(400);
    const after = await p.evaluate(() => ({ v: (document.querySelector("#tv") || {}).textContent || "", saved: localStorage.getItem("tb-lang"), basic: (document.getElementById("basic") || {}).value }));
    ok(after.saved === "hi", "localStorage tb-lang is " + after.saved);
    ok(/6,00,000|600000/.test(after.basic || ""), "Hindi page lost the input: basic=" + after.basic);
    const figs = (s) => (s.match(/₹[\d,]+/g) || []).join(" ");
    ok(figs(before) && figs(before) === figs(after.v), "figures differ after switching: " + figs(before) + " / " + figs(after.v));
    ok(!(await p.$("#tb-lang-offer")), "the offer shows on the Hindi page");
    // a figure changed after opening a link goes along too (TB.pageQuery)
    await p.fill("#basic", "700000");
    await p.dispatchEvent("#basic", "input");
    await p.waitForTimeout(200);
    await p.click("#tb-lang summary");
    const [nav2] = await Promise.all([p.waitForNavigation(), p.click('#tb-lang a[data-lang="en"]')]);
    await p.waitForLoadState("load");
    const v2 = await p.evaluate(() => ["basic", "hra"].map((k) => document.getElementById(k).value.replace(/\D/g, "")).join());
    ok(v2 === "700000,300000", "an edited figure is not kept: " + v2);
    ok(!nav2.url().includes("?") || nav2.url().includes("#?"), "figures sent to the web host: " + nav2.url());
    await p.evaluate(() => localStorage.setItem("tb-lang", "hi"));   // that click saved English; the offer test below needs हिन्दी

    // English page with हिन्दी saved: the offer, keeping the query; no redirect; the page does not move
    const p2 = await ctx.newPage();
    await p2.goto(base + EN + "?" + Q);
    await p2.waitForTimeout(200);
    ok(p2.url().split("?")[0] === base + EN, "redirected to " + p2.url());
    const off = await p2.evaluate(() => {
      const b = document.getElementById("tb-lang-offer");
      if (!b) return null;
      const a = b.querySelector("a"), r = b.getBoundingClientRect();
      return { pos: getComputedStyle(b).position, href: a.getAttribute("href"), lang: a.querySelector("[lang]").getAttribute("lang"), role: b.getAttribute("role"),
        inView: r.left >= 0 && r.right <= innerWidth && r.bottom <= innerHeight, mainTop: document.getElementById("main").getBoundingClientRect().top, afterHeader: b.previousElementSibling && b.previousElementSibling.tagName };
    });
    ok(off, "no offer on the English page with हिन्दी saved");
    if (off) {
      ok(off.pos === "fixed", "offer is not fixed (it would move the page): " + off.pos);
      ok(off.href === "/taxbachat/" + HI + "?" + Q, "offer link is " + off.href);
      ok(off.lang === "hi" && off.role === "region" && off.inView && off.afterHeader === "HEADER", "offer: lang " + off.lang + ", role " + off.role + ", on screen " + off.inView + ", after " + off.afterHeader);
      const ctx0 = await ctxOf();
      const p0 = await ctx0.newPage();
      await p0.goto(base + EN + "?" + Q);
      await p0.waitForTimeout(200);
      const top0 = await p0.evaluate(() => document.getElementById("main").getBoundingClientRect().top);
      ok(Math.abs(top0 - off.mainTop) < 0.5, "the offer moved the page: main at " + off.mainTop + " (without: " + top0 + ")");
      await ctx0.close();
      await p2.click("#tb-lang-offer .lgx");
      const d = await p2.evaluate(() => ({ gone: !document.getElementById("tb-lang-offer"), off: localStorage.getItem("tb-lang-off"), focus: document.activeElement.matches("#tb-lang summary") }));
      ok(d.gone && d.off === "hi" && d.focus, "dismiss: " + JSON.stringify(d));
      await p2.reload();
      await p2.waitForTimeout(200);
      ok(!(await p2.$("#tb-lang-offer")), "the offer is back after dismissing it");
    }
    // a page in English only gets no offer
    await p2.evaluate(() => localStorage.removeItem("tb-lang-off"));
    await p2.goto(base + ONE);
    await p2.waitForTimeout(200);
    ok(!(await p2.$("#tb-lang-offer")), "offer on a page with no Hindi version");
    // picking English from the Hindi page saves "en": no offer after that
    await p2.goto(base + HI);
    await p2.click("#tb-lang summary");
    await Promise.all([p2.waitForNavigation(), p2.click('#tb-lang a[data-lang="en"]')]);
    await p2.waitForTimeout(200);
    ok((await p2.evaluate(() => localStorage.getItem("tb-lang"))) === "en" && !(await p2.$("#tb-lang-offer")), "picking English: tb-lang not en, or offer shown");
    await ctx.close();
  }

  // ---- phone targets
  {
    const ctx = await ctxOf({ viewport: { width: 390, height: 844 }, hasTouch: true }, { fn: () => { localStorage.setItem("tb-lang", "hi"); }, arg: null });
    const p = await ctx.newPage();
    for (const rel of [EN, HI]) {
      await p.goto(base + rel);
      await p.click("#tb-lang summary");
      const s = await p.evaluate(() => ({
        sum: document.querySelector("#tb-lang summary").getBoundingClientRect().height,
        links: [...document.querySelectorAll("#tb-lang a")].map((a) => a.getBoundingClientRect().height),
        x: (document.querySelector("#tb-lang-offer .lgx") || { getBoundingClientRect: () => ({ height: 44, width: 44 }) }).getBoundingClientRect()
      }));
      ok(s.sum >= 44 && s.links.every((h) => h >= 44) && s.x.height >= 44 && s.x.width >= 44, rel + ": targets under 44px " + JSON.stringify(s));
    }
    await ctx.close();
  }

  // ---- the header fits: four looks, light and dark, 320-1280px, closed and open
  for (const skin of SKINS) for (const theme of ["light", "dark"]) {
    const ctx = await ctxOf({ viewport: { width: 1280, height: 800 } }, { fn: ([k, t]) => { localStorage.setItem("tb-skin", k); localStorage.setItem("tb-theme", t); }, arg: [skin, theme] });
    const p = await ctx.newPage();
    for (const rel of [EN, HI]) {
      await p.goto(base + rel);
      await p.evaluate(() => document.fonts.ready);
      for (const w of WIDTHS) {
        await p.setViewportSize({ width: w, height: 800 });
        const r = await p.evaluate(() => {
          const d = document.getElementById("tb-lang"), s = d.querySelector("summary").getBoundingClientRect();
          const out = { sw: document.documentElement.scrollWidth, s: [s.left, s.right], h: document.querySelector("header").getBoundingClientRect().height };
          d.open = true;
          const l = d.querySelector(".lgp").getBoundingClientRect();
          out.l = [l.left, l.right, l.width];
          d.open = false;
          return out;
        });
        const tag = `${skin}/${theme}/${rel}/${w}`;
        ok(r.sw <= w, tag + ": sideways scroll " + r.sw);
        ok(r.s[0] >= 0 && r.s[1] <= w, tag + ": picker off screen " + r.s);
        ok(r.l[0] >= -1 && r.l[1] <= w + 1 && r.l[2] >= 150, tag + ": list off screen or narrow " + r.l.map(Math.round));
        ok(r.h <= (w <= 640 ? 140 : 110), tag + ": header " + Math.round(r.h) + "px tall");
      }
    }
    await ctx.close();
  }

  // ---- rtl smoke: the English page served as an Urdu-tagged, right-to-left page
  for (const skin of SKINS) {
    const ctx = await ctxOf({ viewport: { width: 360, height: 800 } }, { fn: (k) => { localStorage.setItem("tb-skin", k); }, arg: skin });
    await ctx.route(base + EN, async (r) => {
      const f = await r.fetch();
      r.fulfill({ response: f, body: (await f.text()).replace('<html lang="en-IN"', '<html lang="ur" dir="rtl"') });
    });
    const p = await ctx.newPage();
    const errs = [];
    p.on("pageerror", (e) => errs.push(e.message));
    await p.goto(base + EN);
    for (const w of [360, 1280]) {
      await p.setViewportSize({ width: w, height: 800 });
      const r = await p.evaluate(() => {
        const logo = document.querySelector(".logo").getBoundingClientRect(), links = document.querySelector(".links").getBoundingClientRect();
        const d = document.getElementById("tb-lang");
        d.open = true;
        const l = d.querySelector(".lgp").getBoundingClientRect(), s = d.querySelector("summary").getBoundingClientRect();
        d.open = false;
        return { dir: getComputedStyle(document.body).direction, sw: document.documentElement.scrollWidth, logoR: logo.right, linksL: links.left, l: [l.left, l.right], s: [s.left, s.right] };
      });
      const tag = `rtl ${skin}/${w}`;
      ok(r.dir === "rtl", tag + ": body direction " + r.dir);
      ok(r.sw <= w, tag + ": sideways scroll " + r.sw);
      ok(r.logoR > w / 2 && r.linksL < r.logoR, tag + ": the bar is not mirrored (logo right edge " + r.logoR + ")");
      ok(r.l[0] >= -1 && r.l[1] <= w + 1, tag + ": list off screen " + r.l);
      if (w > 640) ok(Math.abs(r.l[0] - r.s[0]) < 2, tag + ": list not aligned to the picker's start edge " + r.l + " / " + r.s);
    }
    ok(!errs.length, `rtl ${skin}: page errors ${errs.join("; ")}`);
    await ctx.close();
  }

  console.log(`i18n picker: ${n} checks, ${fails.length} failed`);
  await browser.close(); srv.close();
  process.exit(fails.length ? 1 : 0);
})();
