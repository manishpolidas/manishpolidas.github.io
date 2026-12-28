// Home page: "Pick up where you left off" shows only for returning visitors, from the calculators saved in this browser.
//   node taxbachat/_src/tests/home_continue.js      (build first)
const { chromium } = require("playwright");
const serve = require("./serve");

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  let fail = 0;
  const bad = (m) => { fail++; console.log("FAIL " + m); };
  const HRA = { v: {}, at: Date.now(), name: "HRA exemption calculator", summary: "₹1,20,000 exempt" };
  const run = async (tag, seed, width = 390) => {
    const ctx = await browser.newContext({ serviceWorkers: "block", viewport: { width, height: 844 } });
    if (seed) await ctx.addInitScript((kv) => { if (!sessionStorage.getItem("seeded")) { for (const k in kv) localStorage.setItem(k, kv[k]); sessionStorage.setItem("seeded", "1"); } }, seed);
    const page = await ctx.newPage(), errs = [];
    page.on("pageerror", (e) => errs.push(e.message));
    await page.goto(base, { waitUntil: "load" });
    await page.waitForTimeout(150);
    const r = await page.evaluate(() => {
      const box = document.getElementById("hcont"), cs = [...document.querySelectorAll("#hcontl a")];
      const btn = document.querySelector('.hctas a[href="/taxbachat/tax-saving-plan/"]');
      return { shown: !!box && !box.hidden && box.getBoundingClientRect().height > 0,
        cards: cs.map((a) => ({ href: a.getAttribute("href"), text: a.textContent })),
        all: (box && box.querySelector('a[href="/taxbachat/my/"]')) ? 1 : 0,
        btnTop: btn ? btn.getBoundingClientRect().top + scrollY : 9999,
        hscroll: document.documentElement.scrollWidth > innerWidth };
    });
    if (errs.length) bad(`${tag}: page error ${errs.join("; ")}`);
    await ctx.close();
    return r;
  };
  let r = await run("fresh");
  if (r.shown || r.cards.length) bad("fresh: strip shown");

  r = await run("one", { "tb-t-index": '["hra-calculator"]', "tb-t-hra-calculator": JSON.stringify(HRA) });
  if (!r.shown || r.cards.length !== 1) bad(`one: shown=${r.shown} cards=${r.cards.length}`);
  else {
    if (r.cards[0].href !== "/taxbachat/hra-calculator/") bad("one: href " + r.cards[0].href);
    if (!r.cards[0].text.includes("HRA exemption calculator") || !r.cards[0].text.includes("Last time: ₹1,20,000 exempt")) bad("one: text " + r.cards[0].text);
    if (!r.all) bad("one: no link to saved calculators");
    if (r.btnTop > 2532) bad(`one: planner button at ${Math.round(r.btnTop)}px (want within three phone screens)`);
  }
  const junk = [
    ["malformed index", { "tb-t-index": "[oops" }],
    ["non-array index", { "tb-t-index": '{"a":1}' }],
    ["malformed entry", { "tb-t-index": '["hra-calculator"]', "tb-t-hra-calculator": "{oops" }],
    ["no name", { "tb-t-index": '["hra-calculator"]', "tb-t-hra-calculator": '{"summary":"x"}' }],
    ["unknown slug", { "tb-t-index": '["no-such-tool"]', "tb-t-no-such-tool": JSON.stringify(HRA) }],
  ];
  for (const [tag, seed] of junk) {
    r = await run(tag, seed);
    if (r.shown || r.cards.length) bad(`${tag}: ${r.cards.length} cards shown`);
  }
  const four = ["hra-calculator", "ppf-calculator", "missing-tax-benefits", "deduction-checker"], seed4 = { "tb-t-index": JSON.stringify(four) };
  four.forEach((s, i) => { seed4["tb-t-" + s] = JSON.stringify({ v: {}, at: Date.now() - i, name: "Tool " + i, summary: "S" + i }); });
  r = await run("four", seed4, 360);
  if (r.cards.length !== 3) bad(`four: ${r.cards.length} cards, want 3`);
  else if (r.cards[0].href !== "/taxbachat/hra-calculator/" || r.cards[2].href !== "/taxbachat/missing-tax-benefits/") bad("four: order " + r.cards.map((c) => c.href).join(","));
  if (r.hscroll) bad("four: horizontal scroll at 360px");

  await browser.close();
  srv.close();
  console.log(fail ? `home_continue: ${fail} failed` : "home_continue: ok");
  process.exit(fail ? 1 : 0);
})();
