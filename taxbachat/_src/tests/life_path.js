// Every life-path page (tools/life_path.py): each linked page exists and has the fields a step carries to it; ticks are kept,
// counted and cleared; the calendar file leaves out ticked, passed and undated steps and words a suggestion as one.
//   node taxbachat/_src/tests/life_path.js      (build first)
const fs = require("fs"), path = require("path"), { chromium } = require("playwright"), serve = require("./serve");
const clock = require("./clock");
const ROOT = path.resolve(__dirname, "..", ".."), TODAY = "2026-12-28";
let pass = 0, fail = 0;
const ok = (c, m) => { if (c) pass++; else { fail++; console.log("FAIL " + m); } };

(async () => {
  const pages = fs.readdirSync(ROOT).filter((d) => { const f = path.join(ROOT, d, "index.html"); return fs.existsSync(f) && fs.readFileSync(f, "utf8").includes("t/life-path"); });
  ok(pages.length >= 2, "path pages found: " + pages.join(", "));
  const { srv, base } = await serve(), browser = await chromium.launch();
  for (const slug of pages) {
    const ctx = await browser.newContext({ serviceWorkers: "block" }), p = await ctx.newPage(), errs = [];
    p.on("pageerror", (e) => errs.push(e.message));
    await p.clock.setFixedTime(clock.at(TODAY));
    await p.goto(base + slug + "/", { waitUntil: "load" });
    const D = await p.evaluate(() => TB.T.data());
    ok(await p.locator("#tf .fld:not(.ck)").count() <= 6, slug + ": more than 6 questions");
    for (const s of D.steps) {
      if (!s.to) continue;
      const f = path.join(ROOT, s.to[0], "index.html");
      if (!fs.existsSync(f)) { ok(false, slug + "/" + s.id + ": no page " + s.to[0]); continue; }
      const h = fs.readFileSync(f, "utf8");
      for (const k of Object.keys(s.q || {})) {
        ok(h.includes(` id="${k}"`) || h.includes(` data-seg="${k}"`), `${slug}/${s.id}: ${s.to[0]} has no field ${k}`);
        const v = String(s.q[k]), sel = new RegExp(`<select id="${k}"[^>]*>(.*?)</select>|data-seg="${k}"[^>]*>(.*?)</div>`, "s").exec(h);
        if (sel && v[0] !== "$") ok(sel[0].includes(`="${v}"`), `${slug}/${s.id}: ${s.to[0]} field ${k} has no choice ${v}`);
      }
    }
    // the date today, every box ticked
    await p.fill("#" + D.base, TODAY);
    await p.evaluate(() => { document.querySelectorAll("#tf input[type=checkbox]").forEach((c) => { if (!c.checked) c.click(); }); });
    for (const id of await p.$$eval("#tf .fld:not(.ck) input[type=text]", (a) => a.map((x) => x.id))) await p.fill("#" + id, /%/.test(await p.locator(`label[for="${id}"]`).innerText()) ? "5" : "100000");
    await p.waitForFunction(() => document.querySelectorAll("#tx li[data-lp]").length > 3);
    const n = await p.locator("#tx li[data-lp]").count(), dated = p.locator("#tx li[data-lp]", { has: p.locator(".lp-d", { hasText: /^Around/ }) }).first(), id0 = await dated.getAttribute("data-lp");
    const events = async () => p.evaluate(() => { const t = TB.lifePath.ics(); return { t: t.replace(/\r\n /g, ""), n: (t.match(/BEGIN:VEVENT/g) || []).length }; });
    const a = await events(), uid = a.t.match(/^UID:.*$/gm) || [];
    ok(a.n > 0 && new Set(uid).size === a.n, slug + ": calendar ids repeat or none (" + a.n + ")");
    ok((a.t.match(/SUMMARY:Last day: /g) || []).length === (await p.locator("#tx .lp-d", { hasText: "a fixed date" }).count()), slug + ": only fixed dates are called a last day");
    ok(!/undefined|NaN|\{\w+\}/.test(a.t + (await p.locator("#tx").innerText())), slug + ": undefined, NaN or an unfilled {name}");
    await p.locator(`#tx li[data-lp="${id0}"] input`).check();
    ok((await p.locator("#lp-n").innerText()) === `1 of ${n} done.`, slug + ": count after one tick");
    ok((await events()).n === a.n - 1, slug + ": a ticked step stays in the calendar file");
    await p.waitForTimeout(600); await p.reload({ waitUntil: "load" });
    ok(await p.locator(`#tx li[data-lp="${id0}"] input`).isChecked(), slug + ": tick lost on reload");
    await p.click("#lp-clear");
    ok(await p.evaluate((k) => localStorage.getItem(k) === null, "tb-path-" + slug) && !(await p.locator(`#tx li[data-lp="${id0}"] input`).isChecked()), slug + ": Clear my ticks");
    ok(!errs.length, slug + ": " + errs.join("; "));
    await ctx.close();
  }
  await browser.close(); srv.close();
  console.log(`life_path: ${pages.length} pages, ${pass} passed, ${fail} failed`);
  process.exit(fail ? 1 : 0);
})();
