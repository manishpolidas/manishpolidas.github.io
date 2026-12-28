// Saving breaks: Save on home rows, the "Saved only" and "Has a calculator" filters (counts with other filters on),
// the "My saved breaks" link, My list after a reload, its printed table and Clear. Nothing may leave the page's origin.
//   node taxbachat/_src/tests/saved_breaks.js      (build first)
const { chromium } = require("playwright");
const serve = require("./serve");
const SKINS = ["classic", "calm", "editorial", "soft"];

(async () => {
  const { srv, base } = await serve();
  const origin = new URL(base).origin;
  const browser = await chromium.launch();
  let fail = 0;
  const bad = (m) => { fail++; console.log("FAIL " + m); };
  const ok = (c, m) => { if (!c) bad(m); };

  const ctx = await browser.newContext({ serviceWorkers: "block", viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
  const page = await ctx.newPage(), errs = [], outside = [];
  page.on("pageerror", (e) => errs.push(e.message));
  page.on("request", (r) => { if (!r.url().startsWith(origin) && !r.url().startsWith("data:")) outside.push(r.url()); });

  await page.goto(base, { waitUntil: "load" });
  const slugs = await page.evaluate(() => [...document.querySelectorAll("#fed .ir")]
    .filter((r) => !r.querySelector(".it.ended")).slice(0, 3).map((r) => r.querySelector(".sv").getAttribute("data-s")));
  ok(slugs.length === 3, "fewer than 3 open rows");
  ok((await page.textContent("#mylk")).includes("(0)"), "My saved breaks link should start at 0");
  await page.click("#all220 > summary");   // the full list starts folded under "See all"
  for (const s of slugs) await page.click(`#fed .sv[data-s="${s}"]`);
  ok((await page.textContent("#mylk b")) === "3", "link count after 3 saves: " + (await page.textContent("#mylk b")));

  // Reload: the three stay saved.
  await page.reload({ waitUntil: "load" });
  const pressed = await page.$$eval('#fed .sv[aria-pressed="true"]', (b) => b.map((x) => x.getAttribute("data-s")));
  ok(pressed.length === 3 && slugs.every((s) => pressed.includes(s)), "after reload saved rows: " + pressed.join(","));

  // Filters. counts() works the numbers out from the rows' data, independently of home.js.
  const counts = () => page.evaluate(() => {
    const vis = [...document.querySelectorAll("#fed .ir")].filter((r) => !r.hidden && !r.querySelector(".it.ended"));
    const tc = (k) => +document.querySelector(`.tog[data-t="${k}"] .tc`).textContent;
    return { vis: vis.length, all: +document.querySelector('#topics [data-cat="all"] sup').textContent, c: tc("c"), m: tc("m"),
      visCalc: vis.filter((r) => r.querySelector(".it").hasAttribute("data-cl")).length,
      visSaved: vis.filter((r) => r.querySelector(".sv").getAttribute("aria-pressed") === "true").length };
  });
  await page.click("#all220 > summary");   // the full list starts folded under "See all"
  await page.click("#more");
  let c = await counts();
  ok(c.m === 3, "Saved only count " + c.m);
  ok(c.c === c.visCalc && c.c > 0, `Has a calculator count ${c.c}, rows with one ${c.visCalc}`);
  await page.click('.tog[data-t="m"]');
  c = await counts();
  ok(c.vis === 3 && c.all === 3, `Saved only shows ${c.vis}, All count ${c.all}`);
  ok(await page.getAttribute('.tog[data-t="m"]', "aria-pressed") === "true", "Saved only not pressed");
  await page.click('.tog[data-t="m"]');

  // With the new regime picked: each switch's count is the rows it would leave.
  await page.selectOption("#rg", "new");
  c = await counts();
  const newSaved = c.visSaved, newCalc = c.visCalc;
  ok(c.m === newSaved, `new regime: Saved only says ${c.m}, ${newSaved} saved rows shown`);
  ok(c.c === newCalc, `new regime: Has a calculator says ${c.c}, ${newCalc} rows`);
  await page.click('.tog[data-t="c"]');
  c = await counts();
  ok(c.vis === newCalc && c.all === newCalc, `new + calculator: ${c.vis} shown, All ${c.all}, want ${newCalc}`);
  ok(new URL(page.url()).searchParams.get("c") === "1", "c=1 not in the URL");
  ok((await page.textContent("#nf")) === "1", "More filters badge " + (await page.textContent("#nf")));
  const both = await page.evaluate(() => [...document.querySelectorAll("#fed .ir")].filter((r) => !r.querySelector(".it.ended") &&
    r.querySelector(".it").hasAttribute("data-cl") && r.querySelector(".it").dataset.r !== "old" &&
    r.querySelector(".sv").getAttribute("aria-pressed") === "true").length);
  ok(c.m === both, `new + calculator: Saved only says ${c.m}, want ${both}`);
  await page.click("#clear");
  c = await counts();
  ok(!c.vis || c.vis === c.all, "clear filters");

  // Un-saving with Saved only on keeps the row in view until the next filter change.
  await page.click('.tog[data-t="m"]');
  await page.click(`#fed .sv[data-s="${slugs[0]}"]`);
  c = await counts();
  ok(c.vis === 3 && c.m === 2, `after un-save: ${c.vis} shown, count ${c.m}`);
  await page.click('.tog[data-t="m"]');
  await page.click('.tog[data-t="m"]');
  c = await counts();
  ok(c.vis === 2, `after refilter: ${c.vis} shown`);
  await page.click('.tog[data-t="m"]');
  await page.click(`#fed .sv[data-s="${slugs[0]}"]`);
  ok(!(await page.evaluate(() => document.documentElement.scrollWidth > innerWidth)), "home: sideways scroll at 390px");

  // My list after a reload: three rows, the printed table, then Clear.
  await page.goto(base + "my-list/", { waitUntil: "load" });
  await page.reload({ waitUntil: "load" });
  const hr = await page.$$eval("#mylist .hl .hr", (r) => r.length);
  ok(hr === 3, "My list rows " + hr);
  const tbl = await page.$$eval("#mylist .mlp tbody tr", (r) => r.map((x) => [...x.cells].map((c) => c.textContent)));
  ok(tbl.length === 3 && tbl.every((r) => r.length === 4 && r[1] && r[2]), "print table " + JSON.stringify(tbl));
  ok(!(await page.isVisible("#mylist .mlp")), "print table visible on screen");
  await page.emulateMedia({ media: "print" });
  ok(await page.isVisible("#mylist .mlp") && !(await page.isVisible("#mylist .hl")) && !(await page.isVisible("#clr")), "print view");
  await page.emulateMedia({ media: "screen" });
  ok(await page.isVisible("#pr"), "no Print button");
  page.once("dialog", (d) => d.dismiss());
  await page.click("#clr");
  ok((await page.$$eval("#mylist .hl .hr", (r) => r.length)) === 3, "Clear dismissed should keep the list");
  page.once("dialog", (d) => d.accept());
  await page.click("#clr");
  ok((await page.$$eval("#mylist .hl .hr", (r) => r.length)) === 0, "Clear left rows");
  ok((await page.evaluate(() => localStorage.getItem("tb-list"))) === "[]", "Clear left storage");
  ok((await page.evaluate(() => document.activeElement && document.activeElement.tagName)) === "H1", "focus after Clear");
  await page.goto(base, { waitUntil: "load" });
  ok((await page.textContent("#mylk b")) === "0", "home link count after Clear");
  if (!(await page.$eval("#all220", (d) => d.open))) await page.click("#all220 > summary");
  await page.click("#more");
  await page.click('.tog[data-t="m"]');
  ok((await page.textContent("#nothing")).includes("Nothing saved yet"), "empty Saved only message");

  if (errs.length) bad("page errors: " + errs.join("; "));
  if (outside.length) bad("outside requests: " + outside.join(", "));
  await ctx.close();

  // Every look at 390px: no sideways scroll with the filters open, nor on My list with a saved row.
  for (const skin of SKINS) {
    for (const scheme of ["light", "dark"]) {
      const cx = await browser.newContext({ serviceWorkers: "block", viewport: { width: 390, height: 844 }, isMobile: true, colorScheme: scheme });
      await cx.addInitScript((k) => { localStorage.setItem("tb-skin", k); localStorage.setItem("tb-list", JSON.stringify(["hra-exemption"])); }, skin);
      const p = await cx.newPage();
      await p.goto(base, { waitUntil: "load" });
      await p.click("#all220 > summary");   // the full list starts folded under "See all"
      await p.click("#more");
      const r = await p.evaluate(() => {
        const t = document.querySelector('.tog[data-t="m"] .tc'), b = t.getBoundingClientRect();
        return { hs: document.documentElement.scrollWidth > innerWidth, w: b.width, col: getComputedStyle(t).color };
      });
      ok(!r.hs && r.w > 0, `${skin}/${scheme}: home ${JSON.stringify(r)}`);
      await p.goto(base + "my-list/", { waitUntil: "load" });
      ok(!(await p.evaluate(() => document.documentElement.scrollWidth > innerWidth)), `${skin}/${scheme}: my-list sideways scroll`);
      await cx.close();
    }
  }

  await browser.close();
  srv.close();
  console.log(fail ? fail + " failed" : "saved_breaks: all passed");
  process.exit(fail ? 1 : 0);
})();
