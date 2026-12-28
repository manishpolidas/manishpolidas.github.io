// Round 101: the Form 16 / Form 130 reader shows a few boxes first, finds the year on the form, opens the folds that hold a
// figure and starts on 2026-27 from 1 April 2027; the refund estimator keeps saved and shared figures in view.
// Made-up text only: no real Form 130 has been seen. Build first. Run: node taxbachat/_src/tests/reader_refund_easy.js
const { chromium } = require("playwright");
const serve = require("./serve");
const { at } = require("./clock");

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  const bad = [];
  let n = 0;
  const ok = (name, c, got) => { n++; if (!c) bad.push(name + (got === undefined ? "" : ": " + JSON.stringify(got))); };
  const open = async (url, day) => {
    const c = await browser.newContext({ serviceWorkers: "block" });
    await c.clock.setFixedTime(at(day || "2026-12-28"));
    const p = await c.newPage();
    p.on("pageerror", (e) => bad.push(url + ": " + e.message));
    await p.goto(base + url, { waitUntil: "load" });
    return p;
  };
  const read = async (p, text) => {
    await p.evaluate((t) => { document.querySelector(".doc-paste").open = true; document.querySelector(".doc-text").value = t; }, text);
    await p.click(".doc-read");
    return { yr: await p.inputValue("#yr"), said: await p.textContent(".doc-yr"), note: await p.isVisible(".doc-130") };
  };
  for (const lang of ["", "hi/"]) {
    const p = await open(lang + "form-16-reader/");
    ok(lang + "starts on 2025-26", (await p.inputValue("#yr")) === "2025-26");
    ok(lang + "folded to start", !(await p.isVisible("#c80")) && !(await p.isVisible("#tan")) && (await p.isVisible("#s171")));
    const S = await p.evaluate(() => TB.doc.SAMPLE);
    let r = await read(p, S);
    ok(lang + "Form 16: year from assessment year", r.yr === "2025-26" && /read from Form 16\./.test(r.said) && !r.note, r);
    ok(lang + "after a read every figure is in view", (await p.isVisible("#c80")) && (await p.isVisible("#tan")) && (await p.isVisible("#net")));
    const F = S.replace(/Form (No\.? ?)?16\b/gi, "Form No. 130");
    r = await read(p, F.replace(/assessment year/gi, "Tax year"));
    ok(lang + "Form 130: printed tax year", r.yr === "2026-27" && /read from Form 130\./.test(r.said) && r.note, r);
    const N = F.replace(/assessment year[^\n]*/gi, "");
    r = await read(p, N.replace(/01-Apr-2025/g, "01-Jan-2027").replace(/31-Mar-2026/g, "31-Mar-2027"));
    ok(lang + "Form 130: year from January dates", r.yr === "2026-27" && /dates of your job/.test(r.said), r);
    r = await read(p, N.replace(/01-Apr-2025/g, "").replace(/31-Mar-2026/g, ""));
    ok(lang + "Form 130: no year at all", r.yr === "2026-27" && /first year of this form/.test(r.said), r);
    r = await read(p, F.replace(/assessment year[^\n]*/gi, "Tax year 2027-28"));
    ok(lang + "a year the page does not have is said", /2027-28, which this page does not cover/.test(r.said), r);
    r = await read(p, S.replace(/assessment year[^\n]*/gi, ""));
    ok(lang + "Form 16 with no year: asked, not guessed", /could not find the year on Form 16/.test(r.said), r);
    await p.context().close();
  }
  for (const [day, q, want] of [["2027-03-31", "", "2025-26"], ["2027-04-01", "", "2026-27"], ["2027-06-15", "?s171=900000", "2025-26"],
    ["2027-06-15", "?s171=900000&yr=2024-25", "2024-25"]]) {
    const p = await open("form-16-reader/" + q, day), y = await p.inputValue("#yr");
    ok(day + " " + q, y === want && (await p.isVisible(".doc-130")) === (want === "2026-27"), y);
    await p.context().close();
  }
  for (const lang of ["", "hi/"]) {
    let p = await open(lang + "form-16-reader/?s171=900000&c80=150000&cgains=1");
    ok(lang + "a link's figures are in view", (await p.isVisible("#c80")) && (await p.isVisible("#cgains")) && !(await p.isVisible("#tan")));
    await p.context().close();
    p = await open(lang + "refund-estimator/?tax=85000&tds=90000&adv=5000");
    ok(lang + "refund: advance tax from a link is in view", await p.isVisible("#adv"));
    await p.context().close();
    p = await open(lang + "refund-estimator/");
    ok(lang + "refund: other tax folded to start", !(await p.isVisible("#adv")));
    await p.evaluate(() => { document.querySelector("#adv").closest("details").open = true; });
    await p.fill("#tax", "85000"); await p.fill("#adv", "90000");
    await p.waitForTimeout(700);
    await p.reload({ waitUntil: "load" });
    ok(lang + "refund: a saved figure is in view", (await p.isVisible("#adv")) && /90,?000/.test(await p.inputValue("#adv")), await p.inputValue("#adv"));
    await p.context().close();
  }
  await browser.close();
  srv.close();
  console.log(bad.length ? "FAIL\n  " + bad.join("\n  ") : "reader_refund_easy: ok (" + n + " checks)");
  process.exit(bad.length ? 1 : 0);
})();
