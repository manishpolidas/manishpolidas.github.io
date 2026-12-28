// Calculators hub polish (Round 62): "New" chips that show for 30 days and go by themselves (data-new, by India time),
// group counts, the "Recently added" row, the "/" shortcut to the search, and the result count read out politely.
//   node taxbachat/_src/tests/calc_hub.js      (build first; TB_TODAY=YYYY-MM-DD pins the build day and the browser clock)
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");
const { at } = require("./clock");
const SITE = path.resolve(__dirname, "../..");
const addDays = (d, n) => new Date(Date.parse(d + "T00:00:00Z") + n * 864e5).toISOString().slice(0, 10);

(async () => {
  const bad = [], ok = (c, m) => { if (!c) bad.push(m); };
  const html = fs.readFileSync(path.join(SITE, "calculators/index.html"), "utf8");
  const untils = [...html.matchAll(/data-new="(\d{4}-\d{2}-\d{2})"/g)].map((m) => m[1]);
  const uniq = [...new Set(untils)].sort();
  ok(!/class="tn"/.test(html), "the New chip should be drawn by hub.js, not built into the page");
  if (process.env.TB_TODAY) ok(uniq.every((u) => u >= process.env.TB_TODAY), "a chip built that had already ended on the build day: " + uniq[0]);
  ok(/<section id="tnew">/.test(html), "no Recently added row");

  const { srv, base } = await serve();
  const browser = await chromium.launch();
  const errs = [];
  const open = async (day, opts) => {
    const ctx = await browser.newContext(Object.assign({ serviceWorkers: "block" }, opts || {}));
    if (day) await ctx.clock.setFixedTime(at(day));
    const p = await ctx.newPage();
    p.on("pageerror", (e) => errs.push(e.message));
    await p.goto(base + "calculators/", { waitUntil: "load" });
    return p;
  };
  const chips = (p) => p.evaluate(() => [...document.querySelectorAll(".tgrp .tcards a[data-s]")].map((a) => ({
    until: a.getAttribute("data-new"), chip: !!a.querySelector("b i.tn"), text: a.querySelector("b").textContent })));

  // New chips: shown on and before their last day, gone the day after, never on a card without data-new.
  let checkedDates = 0;
  if (uniq.length) {
    for (const day of [uniq[0], uniq[uniq.length - 1], addDays(uniq[uniq.length - 1], 1), addDays(uniq[0], -29)]) {
      const p = await open(day), cs = await chips(p);
      const wrong = cs.filter((c) => c.chip !== !!(c.until && c.until >= day));
      ok(!wrong.length, "on " + day + ": " + wrong.length + " cards with the wrong New chip, e.g. " + JSON.stringify(wrong[0]));
      ok(cs.filter((c) => c.chip).every((c) => / New$/.test(c.text)), "chip text on " + day);
      checkedDates++;
      await p.context().close();
    }
    // The day after the last chip ends, no chip at all.
    const p = await open(addDays(uniq[uniq.length - 1], 1));
    ok((await p.locator("i.tn").count()) === 0, "chips left after the last one ended");
    await p.context().close();
  } else {
    console.log("calc_hub: no calculator was added in the 30 days before the build; chip dates not checked");
  }

  const p = await open(null);
  // Favourites take the name without the chip.
  if (uniq.length) {
    const slug = await p.evaluate(() => { const a = document.querySelector(".tgrp a[data-new]"); return a && a.getAttribute("data-s"); });
    await p.evaluate((s) => localStorage.setItem("tb-fav", JSON.stringify([s])), slug);
    await p.reload({ waitUntil: "load" });
    const fav = await p.evaluate(() => document.querySelector("#tfavl a b").textContent);
    ok(!/New$/.test(fav), "favourite card carries the chip text: " + fav);
    await p.evaluate(() => localStorage.clear());
    await p.reload({ waitUntil: "load" });
  }

  // Group headings: the count is in the heading (for screen readers) and beside it.
  const groups = await p.evaluate(() => [...document.querySelectorAll(".tgrp")].map((g) => ({
    n: g.querySelectorAll(".tcards a").length, vis: g.querySelector(".sec span[data-n]").textContent, h2: g.querySelector("h2").textContent })));
  ok(groups.length > 5 && groups.every((g) => g.vis === g.n + (g.n === 1 ? " calculator" : " calculators") && g.h2.includes("(" + g.vis + ")")),
    "group counts: " + JSON.stringify(groups.slice(0, 2)));

  // Recently added: up to 6, newest first, each with its date.
  const rec = await p.evaluate(() => [...document.querySelectorAll("#tnew .tcards a")].map((a) => a.querySelector("time").getAttribute("datetime")));
  ok(rec.length >= 1 && rec.length <= 6 && rec.every((d, i) => !i || rec[i - 1] >= d), "Recently added: " + JSON.stringify(rec));

  // "/" focuses the search, without typing a slash into it; not when typing in another box, nor with Ctrl.
  const hint = await p.evaluate(() => !document.getElementById("tkh").hidden);
  ok(hint, "the / hint is not shown with a mouse and keyboard");
  await p.evaluate(() => document.activeElement && document.activeElement.blur());
  await p.keyboard.press("/");
  ok(await p.evaluate(() => document.activeElement.id === "tq" && document.getElementById("tq").value === ""), "/ did not focus the search");
  await p.evaluate(() => { const t = document.createElement("textarea"); t.id = "other"; document.querySelector("main").appendChild(t); t.focus(); });
  await p.keyboard.press("/");
  ok(await p.evaluate(() => document.activeElement.id === "other" && document.getElementById("other").value === "/"), "/ in another box was taken by the shortcut");
  await p.evaluate(() => { document.getElementById("other").remove(); document.activeElement && document.activeElement.blur(); });
  await p.keyboard.press("Control+/");
  ok(await p.evaluate(() => document.activeElement.id !== "tq"), "Ctrl+/ focused the search");

  // The result count: shown under the box, in a polite status region, counting each calculator once.
  const live = await p.evaluate(() => { const c = document.getElementById("tcount"); return [c.getAttribute("role"), c.getAttribute("aria-live")]; });
  ok(live[0] === "status" && live[1] === "polite", "count region: " + live);
  await p.fill("#tq", "gratuity");
  await p.waitForFunction(() => document.getElementById("tcount").textContent !== "", null, { timeout: 3000 }).catch(() => {});
  const found = await p.evaluate(() => ({
    text: document.getElementById("tcount").textContent,
    uniq: new Set([...document.querySelectorAll(".tgrp:not([hidden]) .tcards a[data-s]:not([hidden])")].map((a) => a.dataset.s)).size,
    grp: [...document.querySelectorAll(".tgrp:not([hidden]) .sec span[data-n]")].map((s) => s.textContent),
    tnew: document.getElementById("tnew").hidden }));
  ok(found.text === found.uniq + " calculators match", "count after 'gratuity': " + JSON.stringify(found));
  ok(found.grp.length && found.grp.every((t) => / of \d+ calculators?$/.test(t) || /^\d+ calculators?$/.test(t)) && found.grp.some((t) => / of /.test(t)),
    "group counts while searching: " + found.grp);
  ok(found.tnew, "Recently added still shown while searching");
  await p.fill("#tq", "zzqqxx");
  await p.waitForFunction(() => document.getElementById("tcount").textContent === "No calculators match", null, { timeout: 3000 })
    .catch(() => bad.push("no-match count not shown"));
  await p.fill("#tq", "");
  const cleared = await p.evaluate(() => ({ t: document.getElementById("tcount").textContent, tnew: document.getElementById("tnew").hidden,
    grp: [...document.querySelectorAll(".tgrp .sec span[data-n]")].every((s) => !/ of /.test(s.textContent)) }));
  ok(cleared.t === "" && !cleared.tnew && cleared.grp, "after clearing the search: " + JSON.stringify(cleared));
  await p.context().close();

  // Categories (ledger P3): closed at first, one open at a time, opened by a search and by a link to them, with or
  // without JavaScript; every calculator's link is in the HTML; a closed page is short on a phone.
  const tools = JSON.parse(fs.readFileSync(path.join(SITE, "tools.json"), "utf8")).tools;
  const gone = tools.filter((t) => !html.includes('data-s="' + t.slug + '"'));
  ok(!gone.length, "calculators with no link on the list: " + gone.map((t) => t.slug));
  const openIds = (p) => p.evaluate(() => [...document.querySelectorAll("details.tgrp[open] .tin")].map((x) => x.id).join());
  for (const js of [true, false]) {
    const tag = js ? "" : " (no JavaScript)";
    const c = await open(null, { viewport: { width: 390, height: 844 }, javaScriptEnabled: js });
    ok((await openIds(c)) === "", "a category is open at first" + tag);
    const h = await c.evaluate(() => document.documentElement.scrollHeight / innerHeight);
    ok(h < 6, "the closed list is " + h.toFixed(1) + " phone screens long" + tag);
    const sums = c.locator("details.tgrp > summary");
    await sums.nth(1).click();
    await sums.nth(4).click();
    ok((await openIds(c)) === "filing", "one category open at a time: " + (await openIds(c)) + tag);
    if (js) {
      await c.waitForTimeout(100);
      const top = await sums.nth(4).evaluate((s) => s.getBoundingClientRect().top);
      ok(top >= -1 && top < 844, "the tapped heading left the screen: " + top);
      await c.fill("#tq", "crypto tax");
      ok(await c.evaluate(() => [...document.querySelectorAll("details.tgrp:not([hidden])")].every((d) => d.open)), "a match is inside a closed category");
      await c.fill("#tq", "");
      ok((await openIds(c)) === "filing", "clearing the search did not put back the open category: " + (await openIds(c)));
    }
    await c.goto(base + "calculators/?x#nri", { waitUntil: "load" });
    await c.waitForTimeout(100);
    ok((await openIds(c)) === "nri", "a link to #nri did not open it" + tag);
    await c.context().close();
  }
  const cp = await open(null);
  await cp.goto(base + "calculators/salary/", { waitUntil: "load" });
  await cp.fill("#tq", "gratuity");
  const cn = await cp.evaluate(() => [document.querySelectorAll(".tcards a:not([hidden])").length, document.querySelectorAll(".tcards a").length]);
  ok(cn[0] > 0 && cn[0] < cn[1], "search on a category page: " + cn);
  await cp.context().close();

  // On a touch phone the hint stays hidden.
  const ph = await open(null, { viewport: { width: 390, height: 800 }, hasTouch: true, isMobile: true });
  ok(await ph.evaluate(() => document.getElementById("tkh").hidden), "the / hint shows on a touch phone");
  await ph.context().close();

  ok(!errs.length, "page errors: " + errs.join(" | "));
  await browser.close(); srv.close();
  if (bad.length) { console.log("FAIL calc_hub\n  " + bad.join("\n  ")); process.exit(1); }
  console.log("calc_hub: ok (" + untils.length + " New chips over " + uniq.length + " end days, checked on " + checkedDates +
    " dates; group counts; Recently added " + rec.length + "; / shortcut; polite result count)");
})();
