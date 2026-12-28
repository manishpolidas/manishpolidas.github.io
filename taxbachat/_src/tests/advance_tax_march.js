// Advance tax calculator, round 100 G9: the first question picks the boxes, a box that holds a figure always shows, and the
// wording moves on by itself on 16 March and 1 April 2027 (India time). Figures worked by hand for tax 2,50,000, TDS 1,00,000,
// 22,500 paid in June: 1,27,500 left; interest 45,000 x 3% + 90,000 x 3% = 4,050; March 1,27,500 x 1% = 1,275 more = 5,325;
// April to July 1,27,500 x 1% x 4 = 5,100 more = 10,425.
//   node taxbachat/_src/tests/advance_tax_march.js      (build first)
const { chromium } = require("playwright");
const serve = require("./serve");
const Q = "#?tax=250000&tds=100000&p1=22500";
const DAYS = [
  ["2027-03-14T12:00", "due by 15 March 2027", "what to pay by 15 March", "Pay ₹1,27,500 by 15 March 2027", ["₹4,050", "₹5,325", "₹10,425"]],
  ["2027-03-15T23:59", "due by 15 March 2027", "what to pay by 15 March", "Pay ₹1,27,500 by 15 March 2027", ["₹4,050", "₹5,325", "₹10,425"]],
  ["2027-03-16T00:00", "15 March has passed. Tax paid by 31 March 2027 still counts", "what to pay by 31 March", "Pay ₹1,27,500 by 31 March 2027", null],
  ["2027-03-31T23:59", "15 March has passed. Tax paid by 31 March 2027 still counts", "what to pay by 31 March", "Pay ₹1,27,500 by 31 March 2027", null],
  ["2027-04-01T00:00", "Tax year 2026-27 has ended", "Optional", "Pay ₹1,27,500 now, as self-assessment tax", null]
];
(async () => {
  const { srv, base } = await serve(), browser = await chromium.launch();
  let n = 0, fail = 0;
  const ok = (c, m) => { n++; if (!c) { fail++; console.log("FAIL " + m); } };
  const read = (p) => p.evaluate(() => {
    const vis = (e) => !!e && e.getClientRects().length > 0, w = document.getElementById("itax-wait");
    return { q: vis(document.querySelector("[data-aim-q]")), small: (document.querySelector("[data-aim-q] small") || {}).innerText || "",
      gain: document.querySelector('[data-aim="gain"] summary').innerText.replace(/\s+/g, " "), out: document.getElementById("tout").innerText,
      wait: vis(w) ? w.innerText : null, box: ["tax", "tds", "paid", "p1", "lg_amt"].filter((i) => vis(document.getElementById(i))).join() };
  });
  for (const [day, small, gain, verdict, wait] of DAYS) {
    const ctx = await browser.newContext({ serviceWorkers: "block" });
    await ctx.clock.setFixedTime(new Date(day + ":00+05:30"));
    const p = await ctx.newPage(), errs = [];
    p.on("pageerror", (e) => errs.push(e.message));
    await p.goto(base + "advance-tax-calculator/" + Q);
    let i = await read(p);
    ok(i.small.includes(small), `${day}: line under the question: ${i.small}`);
    ok(i.out.includes(verdict), `${day}: verdict`);
    ok(wait ? i.wait && wait.every((x) => i.wait.includes(x)) : i.wait === null, `${day}: what waiting costs: ${i.wait}`);
    ok(i.box === "tax,tds,paid,p1", `${day}: the June box holds a figure, so it shows: ${i.box}`);
    await p.click('[data-seg="aim"] [data-v="gain"]');
    i = await read(p);
    ok(i.gain.includes(gain) && !(gain === "Optional" && /March/.test(i.gain)), `${day}: late-gain fold: ${i.gain}`);
    ok(i.box === "tax,tds,paid,p1,lg_amt", `${day}: late gain picked: ${i.box}`);
    ok(!errs.length, day + ": " + errs.join());
    await p.close();
    const h = await ctx.newPage();
    await h.goto(base + "hi/advance-tax-calculator/");
    ok(!(await read(h)).q && await h.$$eval("[data-aim]", (a) => a.every((d) => !d.hidden)), `${day}: Hindi page: no question, every block shows`);
    await ctx.close();
  }
  const ctx = await browser.newContext({ serviceWorkers: "block" }), p = await ctx.newPage();
  await p.goto(base + "advance-tax-calculator/");
  ok((await read(p)).box === "tax,tds,paid", "plain visit: three boxes");
  await p.click('[data-seg="aim"] [data-v="late"]');
  ok((await read(p)).box === "tax,tds,p1", "missed a date: dated boxes in place of the total");
  await p.fill("#p1", "5000");
  await p.click('[data-seg="aim"] [data-v="pay"]');
  ok((await read(p)).box === "tax,tds,paid,p1", "a filled dated box stays when the answer changes");
  await p.fill("#p1", "");
  ok((await read(p)).box === "tax,tds,paid,p1", "an emptied box does not vanish while it is being typed in");
  await browser.close(); srv.close();
  console.log(`advance tax, March wording: ${n} checks, ${fail} failed`);
  process.exit(fail ? 1 : 0);
})();
