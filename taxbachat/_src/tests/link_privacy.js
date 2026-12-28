// A visitor's figures must never be in a web request: links keep them after "#?" (top of static/site.js).
//   node taxbachat/_src/tests/link_privacy.js      (build first)
const { chromium } = require("playwright"), serve = require("./serve");
(async () => {
  const { srv, base } = await serve(), U = base.replace(/\/$/, "");
  const b = await chromium.launch(), ctx = await b.newContext(), p = await ctx.newPage();
  let fail = 0, seen = [];
  const ok = (n, c, x) => { if (!c) { fail++; console.log("FAIL " + n + (x === undefined ? "" : ": " + x)); } };
  ctx.on("request", (r) => { const h = r.headers(); if (/4321987|4%2C32/.test(r.url() + " " + (h.referer || ""))) seen.push(r.url() + " ref " + h.referer); });

  const none = (n) => { ok(n + ": figures in a request", !seen.length, seen[0]); seen = []; };

  await p.goto(U + "/hra-calculator/");
  const key = await p.evaluate(() => { const e = document.querySelector("form[data-tool] input[inputmode]"); e.value = "4321987"; e.dispatchEvent(new Event("input", { bubbles: true })); return new URLSearchParams(TB.pageQuery()); }).then(() => p.evaluate(() => TB.pageQuery()));
  ok("the page's link has the figure", /4321987/.test(key), key);
  await p.evaluate(() => localStorage.clear()); await p.goto("about:blank");
  // a new-style link fills the form, and nothing is requested with the figure in it
  await p.goto(U + "/hra-calculator/#" + key); await p.waitForLoadState("load");
  ok("#? link fills the form", await p.evaluate(() => [...document.querySelectorAll("form[data-tool] input")].some((e) => e.value.replace(/\D/g, "") === "4321987")));
  none("#? link");
  // the same page, link changed in the address bar
  await p.evaluate(() => localStorage.clear());
  await p.evaluate((k) => { location.hash = k.replace("4321987", "4321988"); }, key); await p.waitForTimeout(1200);
  ok("a link to the open page reloads it", await p.evaluate(() => [...document.querySelectorAll("form[data-tool] input")].some((e) => e.value.replace(/\D/g, "") === "4321988")));
  seen = [];
  // an ordinary "?" link on a page is moved behind the "#" when clicked, tapped or reached by keyboard
  for (const how of ["click", "enter"]) {
    await p.goto(U + "/privacy/");
    await p.evaluate((h) => { const a = document.createElement("a"); a.id = "zz"; a.textContent = "go"; a.href = h; document.querySelector("main").prepend(a); }, "../hra-calculator/" + key);
    if (how === "click") await p.click("#zz"); else { await p.focus("#zz"); await p.keyboard.press("Enter"); }
    await p.waitForURL(/hra-calculator/); await p.waitForLoadState("load");
    ok(how + ": filled", await p.evaluate(() => [...document.querySelectorAll("form[data-tool] input")].some((e) => e.value.replace(/\D/g, "") === "4321987")));
    none(how);
  }
  // the language picker carries the figures the same way
  await p.evaluate(() => { const d = document.getElementById("tb-lang"); if (d) d.open = true; });
  const hi = p.locator('#tb-lang a[data-lang="hi"]').first();
  if (await hi.count()) {
    await hi.click(); await p.waitForURL(/\/hi\//); await p.waitForLoadState("load");
    ok("picker: filled", await p.evaluate(() => [...document.querySelectorAll("form[data-tool] input")].some((e) => e.value.replace(/\D/g, "") === "4321987")));
    none("language picker");
  } else ok("picker present", false);
  // old "?" links still work
  await p.evaluate(() => localStorage.clear()); await p.goto(U + "/hra-calculator/" + key); await p.waitForLoadState("load");
  ok("old ? link still fills", await p.evaluate(() => [...document.querySelectorAll("form[data-tool] input")].some((e) => e.value.replace(/\D/g, "") === "4321987")));
  await b.close(); srv.close();
  console.log(fail ? fail + " failed" : "link privacy: all checks passed"); process.exit(fail ? 1 : 0);
})();
