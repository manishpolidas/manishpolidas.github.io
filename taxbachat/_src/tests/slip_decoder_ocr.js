// OCR check for the salary slip decoder.   node taxbachat/_src/tests/slip_decoder_ocr.js
// Clicks the opt-in button, records every request (none may leave 127.0.0.1), draws payslip lines on a canvas,
// reads them with the vendored Tesseract worker and checks the parsed Basic and HRA.
const { chromium } = require("playwright");
const serve = require("./serve");

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  const page = await (await browser.newContext({ serviceWorkers: "block" })).newPage();
  const reqs = [], errs = [];
  page.on("request", (r) => reqs.push(r.url()));
  page.on("pageerror", (e) => errs.push(e.message));
  let fail = 0;
  const ok = (c, msg) => { console.log((c ? "PASS " : "FAIL ") + msg); if (!c) fail++; };
  await page.goto(base + "salary-slip-decoder/", { waitUntil: "load" });
  await page.waitForTimeout(300);
  const before = reqs.length;
  ok(await page.evaluate(() => !window.Tesseract), "Tesseract is not loaded before the click");
  ok(!reqs.some((u) => /tesseract|traineddata/.test(u)), "no reader file requested before the click");
  const t0 = Date.now();
  await page.click(".sd-ocrbox summary");
  await page.click(".sd-ocr-go");
  await page.waitForSelector(".sd-ocr-pick[data-ready]", { timeout: 120000 });
  const tLoad = Date.now() - t0;
  const loaded = reqs.slice(before).filter((u) => /vendor\/tesseract/.test(u)).map((u) => u.replace(base, ""));
  console.log("reader files fetched:", loaded.join(", "));
  ok(loaded.some((u) => /worker\.min\.js/.test(u)), "the vendored worker was fetched");
  ok(loaded.some((u) => /tesseract-core-simd-lstm\.wasm\.js/.test(u)), "the vendored core was fetched");
  ok(loaded.some((u) => /eng\.traineddata\.gz/.test(u)), "the vendored English data was fetched");

  const dataUrl = await page.evaluate(() => {
    const c = document.createElement("canvas"); c.width = 900; c.height = 300;
    const x = c.getContext("2d"); x.fillStyle = "#fff"; x.fillRect(0, 0, 900, 300); x.fillStyle = "#000"; x.font = "34px Arial";
    x.fillText("Basic Salary   50,000", 30, 70); x.fillText("House Rent Allowance   20,000", 30, 140);
    x.fillText("Special Allowance   30,000", 30, 210); x.fillText("Gross Earnings   1,00,000", 30, 280);
    return c.toDataURL("image/png");
  });
  const t1 = Date.now();
  const text = await page.evaluate((u) => TB.sd.ocr(u), dataUrl);
  const tOcr = Date.now() - t1;
  console.log("OCR text:", JSON.stringify(text));
  const res = await page.evaluate((t) => { const r = TB.sd.parse(t); return { basic: r.fields.basic && r.fields.basic.v, hra: r.fields.hra && r.fields.hra.v, gross: r.fields.gross && r.fields.gross.v }; }, text);
  ok(res.basic === 50000, "parsed Basic is 50,000 (got " + res.basic + ")");
  ok(res.hra === 20000, "parsed HRA is 20,000 (got " + res.hra + ")");
  const external = reqs.filter((u) => !u.startsWith(base) && !/^(data|blob):/.test(u));
  ok(external.length === 0, "no request left localhost (" + external.join(", ") + ")");
  console.log("timings: reader load " + tLoad + " ms, OCR of 4 lines " + tOcr + " ms");
  ok(!errs.length, "no page errors " + errs.join("|"));
  await browser.close(); srv.close();
  process.exit(fail ? 1 : 0);
})();
