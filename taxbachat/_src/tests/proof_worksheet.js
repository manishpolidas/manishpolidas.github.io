// Round 90: the proof worksheet on payroll-investment-declaration keeps typed names, addresses and PANs on the page only.
// node taxbachat/_src/tests/proof_worksheet.js (build first)
const { chromium } = require("playwright");
const serve = require("./serve");
(async () => {
  const { srv, base } = await serve(), browser = await chromium.launch(), bad = [];
  const ok = (c, m) => { if (!c) bad.push(m); };
  for (const rel of ["payroll-investment-declaration/", "hi/payroll-investment-declaration/"]) {
    const page = await browser.newPage({ viewport: { width: 390, height: 800 } }), reqs = [];
    page.on("pageerror", (e) => bad.push(rel + " " + e));
    page.on("request", (r) => reqs.push(r.url() + (r.postData() || "")));
    await page.addInitScript(() => { window.print = () => { window.__printed = document.body.className + "|" + document.getElementById("pd-print").textContent; window.dispatchEvent(new Event("afterprint")); }; });
    await page.goto(base + rel, { waitUntil: "load" });
    await page.evaluate(() => document.querySelectorAll("#tf details").forEach((d) => { d.open = true; }));
    await page.fill("#salary", "1800000"); await page.click('[data-seg="regime"] [data-v="old"]');
    await page.fill("#hra", "300000"); await page.fill("#rent", "360000"); await page.waitForTimeout(400);
    ok(!(await page.$(".pd-ws")), rel + " worksheet shown before it was asked for");
    await page.check("#ws");
    await page.fill("#w_ln", "Zed <img src=x> Owner"); await page.fill("#w_la", "Zed Road"); await page.fill("#w_lp", "zzzzz1234z"); await page.selectOption("#w_lr", "Parent");
    await page.waitForTimeout(900);
    const o = await page.evaluate(() => ({ t: document.querySelector(".pd-ws").textContent, img: document.querySelectorAll(".pd-ws img").length,
      store: JSON.stringify(localStorage) + JSON.stringify(sessionStorage), q: TB.pageQuery(), url: location.href, sw: document.documentElement.scrollWidth, W: innerWidth }));
    ok(o.t.includes("Zed <img src=x> Owner") && o.t.includes("ZZZZZ1234Z"), rel + " typed details not on the worksheet");
    ok(!o.img, rel + " typed text became HTML");
    ok(/salary/.test(o.q), rel + " link has no figures: check is not working");
    ok(!/zed|zzzz|Parent/i.test(o.q + o.url), rel + " personal text in the link: " + o.q);
    ok(!/zed |zzzz|"Parent"/i.test(o.store), rel + " personal text saved");
    ok(!reqs.some((u) => /zed|zzzz1/i.test(u)), rel + " personal text in a request");
    ok(o.sw <= o.W + 1, rel + " scrolls sideways");
    await page.click("#pd-go");
    const p = await page.evaluate(() => [window.__printed, !!document.getElementById("pd-print"), document.body.className]);
    ok(/pd-one/.test(p[0]) && /My own notes, not Form 124/.test(p[0]) && !p[1] && !/pd-one/.test(p[2]), rel + " print: " + p.join(" / ").slice(0, 200));
    await page.reload({ waitUntil: "load" });
    ok(await page.evaluate(() => document.getElementById("w_ln").value === "" && document.getElementById("w_lp").value === ""), rel + " typed details came back after a reload");
    if (process.env.SHOT && !rel.startsWith("hi")) { await page.evaluate(() => document.querySelectorAll("#tf details").forEach((d) => { d.open = true; })); await page.check("#ws"); await page.waitForTimeout(400); await (await page.$(".pd-ws")).screenshot({ path: process.env.SHOT }); }
    await page.close();
  }
  await browser.close(); srv.close();
  console.log(bad.length ? "FAIL\n  " + bad.join("\n  ") : "proof worksheet: 2 pages passed");
  process.exit(bad.length ? 1 : 0);
})();
