// One result experience on every calculator (round 62). For each calculator in tools.json (the tools.js pages) and the
// quick calculators (old-vs-new, the salary simulator, a salary page), checks:
//  (a) order: the result panel goes headline (#tv, #tsub) -> key figures (#tcmp, #trows, #ttable, #tx, #thint) ->
//      working ("How we worked it out", #tworkw) -> assumptions (#tnotes) -> next steps (r.next in #tnx, "What next"
//      #tnext). A block of next steps ("Next steps", "What next", "Next:" with links) inside the headline or the
//      figures fails: return it as r.next (tools.js puts it after the working). Unknown blocks in #tout fail too.
//  (b) empty state: with fresh storage and no query, a page that shows no result says what to enter, in the words
//      tests/empty_states.js expects (HINT below), with no NaN, undefined or ₹0 figure; so does every tools.json
//      "empty" text. With every amount field blanked, a page that goes empty does the same.
//  (c) error wording: text that can't be read as a number in an amount field gets the shared tools.js note
//      ("Not understood: type a number like 12,00,000 or 12 lakh"); no script writes its own "invalid" or "not a
//      number" message for a typed field (static scan).
//  (d) rupees: ₹ with Indian grouping (TB.money / T.lakh, as the amount-in-words readout): no "Rs" or "INR" before a
//      figure, no Western grouping (1,000,000) except after a foreign currency sign, no "lakhs", "crores" or "lacs";
//      in the static scan, no toLocaleString() without "en-IN" on a rupee figure.
//  (e) Copy result, Share on WhatsApp, Copy link and Print or save as PDF are there and work after a result (the
//      shared buttons from tools.js; the quick calculators' own, which use the same TB.copyText / TB.whatsapp /
//      TB.printWire).
// Justified exceptions are in ALLOW (slug -> check -> reason). An ALLOW entry that no longer matches prints "UNUSED".
//   node taxbachat/_src/tests/result_consistency.js [slug ...]      (build first; about 3 to 6 minutes for all)
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");
const SRC = path.resolve(__dirname, ".."), SITE = path.resolve(SRC, "..");
const WORKERS = 6;

// The empty-state words tests/empty_states.js accepts.
const HINT = /\b(Enter|Fill|Choose|Add|Start|Search|Pick|Select)\b/;
const BADNOTE = "Not understood: type a number like 12,00,000 or 12 lakh";

const ALLOW = {
  "tax-health-card": { custom: "the share-card builder (.eg-host) is the result itself, so it sits under the headline" },
  "rent-agreement-draft-maker": { custom: "the draft to copy (.ra-copy) is the result, shown with the figures" },   // round-86
  "family-loan-note-generator": { custom: "the note to copy (.fl-copy) is the result, shown with the figures" },
  // ---- BEGIN round-78 returning-nri-continue-concession, nri-treaty-paper-pack
  "returning-nri-continue-concession": { custom: "the button that copies the draft, outside the result HTML so a repaint can't replace it mid-click" },
  "nri-treaty-paper-pack": { custom: "the button that copies the summary, outside the result HTML so a repaint can't replace it mid-click" },
  // ---- END round-78 returning-nri-continue-concession, nri-treaty-paper-pack
  // ---- BEGIN round-80 scrutiny-notice-first-response
  "scrutiny-notice-first-response": { custom: "the button that copies the draft, outside the result HTML so a repaint can't replace it mid-click" },
  // ---- END round-80 scrutiny-notice-first-response
  // ---- BEGIN round-81 reopening-show-cause-reply
  "reopening-show-cause-reply": { custom: "the button that copies the draft, outside the result HTML so a repaint can't replace it mid-click" },
  // ---- END round-81 reopening-show-cause-reply
  // ---- BEGIN round-81 authorised-representative-chooser
  "authorised-representative-chooser": { custom: "the button that copies the draft, outside the result HTML so a repaint can't replace it mid-click" },
  // ---- END round-81 authorised-representative-chooser
  // ---- BEGIN round-81 appeal-additional-evidence-checker, appeal-grounds-organiser
  "appeal-additional-evidence-checker": { custom: "the button that copies the outline, outside the result HTML so a repaint can't replace it mid-click" },
  "appeal-grounds-organiser": { custom: "the buttons that copy and download the notes, outside the result HTML so a repaint can't replace them mid-click" },
  // ---- END round-81 appeal-additional-evidence-checker, appeal-grounds-organiser
  // ---- BEGIN round-94 late-filing-fee-calculator, advance-tax-calculator
  "late-filing-fee-calculator": { custom: "the amount to pay in all (.retnow) is the key figure, so it sits right under the headline" },
  "advance-tax-calculator": { custom: "after 15 March, the tax with interest (.lgout) is the key figure, so it sits right under the headline" },
  // ---- END round-94 late-filing-fee-calculator, advance-tax-calculator
  "it-employee-tax-planner": { next: "the plan's steps, biggest saving first, are the result itself, not links onward" },
  "tax-notice-risk-checker": { next: "each finding carries its own next step (\"Next: …\"); they are the result, not links onward" },
  "income-tax-on-15-lakh-salary": { buttons: "a salary page's small calculator: the full comparison, with Copy result, WhatsApp and Copy link, is one click away on old-vs-new (the page links to it with the salary filled in); Print is here" },
  "ctc-offer-optimiser": { custom: "the email to HR (p.co-copy) is part of the result, shown with the figures" },
  "payslip-xray": { custom: "the email to payroll (p.px-copy) is part of the result, shown with the figures" },
  "defective-return-checker": { empty: "the form is yes/no questions with no amounts; \"Answer the questions\" is the instruction, and the text is translated into 22 languages" }
};
const used = new Set();
const allowed = (slug, check) => { const a = ALLOW[slug] && ALLOW[slug][check]; if (a) used.add(slug + "|" + check); return !!a; };

// ---- static checks
function stripComments(js) {
  return js.replace(/\/\*[\s\S]*?\*\//g, "").replace(/(^|[^:"'\\])\/\/[^\n]*/g, "$1");
}
function staticChecks(fails, tools) {
  // (b) every tools.json empty text
  for (const t of tools) if (t.empty && !HINT.test(t.empty) && !allowed(t.slug, "empty")) fails.push([t.slug, "b", "empty text doesn't say what to enter: " + JSON.stringify(t.empty)]);
  // (c), (d) the calculator scripts
  const dir = path.join(SRC, "static", "t");
  const files = fs.readdirSync(dir).filter((f) => f.endsWith(".js")).map((f) => path.join("t", f)).concat(["calc.js", "sim.js", "tools.js"]);
  const SCRIPT_ALLOW = {
    "t/gle-core.js": "G.usd writes dollars, so en-US grouping is right", "t/nrt-core.js": "N.usd writes dollars, so en-US grouping is right",
    "t/pt-bulk.js": "bulk rows: a bad CSV cell is named with its row and column",
    "t/ask-core.js": "the question parser's vocabulary (it reads \"lakhs\", \"lacs\", \"Rs\" as people type them)",
    "t/doc-parse.js": "sample Form 16 text, as the form prints it, for the reader to parse"
  };
  for (const rel of files) {
    const code = stripComments(fs.readFileSync(path.join(SRC, "static", rel), "utf8"));
    const strs = code.match(/"(?:[^"\\\n]|\\.)*"|'(?:[^'\\\n]|\\.)*'/g) || [];
    const say = (k, m) => { if (!SCRIPT_ALLOW[rel]) fails.push([rel, k, m]); else used.add(rel); };
    for (const s of strs) {
      if (/\bRs\.?\s*\d|\bINR\s?\d|₹\s*"?\s*\+?\s*Rs/.test(s)) say("d", "writes Rs or INR before a figure: " + s.slice(0, 80));
      if (/\b(lakhs|crores|lacs?)\b/.test(s) && !/\[|\(\?|\\b|\|/.test(s)) say("d", "writes a plural or old spelling (lakhs, crores, lacs): " + s.slice(0, 80));
      if (/\bnot a (valid )?number\b|\binvalid (number|amount|input|value|figure)\b|\bplease enter\b|\benter a valid\b/i.test(s)) say("c", "a message of its own for bad input: " + s.slice(0, 90));
    }
    const lines = code.split("\n");
    lines.forEach((ln, i) => {
      if (/toLocaleString\(\s*(\)|"en-US"|'en-US'|undefined)/.test(ln) && /₹/.test(ln)) say("d", "groups a rupee figure without en-IN (line " + (i + 1) + "): " + ln.trim().slice(0, 100));
    });
  }
  // (e) every tool page carries the shared buttons
  for (const t of tools) {
    const f = path.join(SITE, t.slug, "index.html");
    if (!fs.existsSync(f)) { fails.push([t.slug, "e", "no page built"]); continue; }
    const html = fs.readFileSync(f, "utf8");
    if (!/id="tout"/.test(html)) continue;   // quick calculators: checked in the browser
    for (const id of ["tcopy", "twa", "tlink", "tprint"]) if (!html.includes('id="' + id + '"') && !allowed(t.slug, "buttons")) fails.push([t.slug, "e", "no #" + id + " in the page"]);
  }
}

// ---- in the page
function look(BADNOTE_) {
  const out = document.querySelector("#tout");
  if (!out) return null;
  const vis = (e) => !!e && e.getClientRects().length > 0 && getComputedStyle(e).visibility !== "hidden" && !e.closest("[hidden]");
  const CAT = { tv: "H", tsub: "H", tyl: "H", tcmp: "F", trows: "F", ttable: "F", tx: "F", thint: "F", tworkw: "W", tnotes: "A", tnx: "N", tnext: "N" };
  const seq = [], custom = [];
  [...out.children].forEach((c) => {
    if (!vis(c) || !c.innerText.trim()) return;
    if (CAT[c.id]) return seq.push([CAT[c.id], c.id]);
    if (c.matches("h2, .acts2, .tacts, p.small, form, .tscen, #tscenf") || c.closest(".tps")) return;
    custom.push(c.tagName.toLowerCase() + (c.className ? "." + String(c.className).split(" ")[0] : ""));
  });
  // next steps inside the headline or the figures
  const nextIn = [];
  ["tv", "tsub", "tcmp", "trows", "ttable", "tx", "thint"].forEach((id) => {
    const b = document.getElementById(id);
    if (!vis(b)) return;
    b.querySelectorAll("p, div, h3, h4, h5, span, li").forEach((e) => {
      const t = e.textContent.trim();
      const lead = /^(Next steps|What next|What to do next)\b/i.test(t) || (/^Next\s*:/.test(t) && e.querySelector("a[href]"));
      if (lead && vis(e) && !nextIn.some((x) => x.el.contains(e))) nextIn.push({ el: e, where: id, t: t.slice(0, 60) });
    });
  });
  const btn = (id) => { const b = document.getElementById(id); return !b ? "missing" : !vis(b) ? "hidden" : b.disabled ? "disabled" : "ok"; };
  const res = ["tv", "tsub", "tcmp", "trows", "ttable", "tx", "thint", "tworkw", "tnotes", "tnx"].map((id) => document.getElementById(id)).filter(vis)
    .map((e) => e.innerText).join("\n");
  return {
    seq, custom, nextIn: nextIn.map((x) => x.where + ": " + x.t), res,
    head: ["tv", "tsub"].map((id) => document.getElementById(id)).filter(vis).map((e) => e.innerText).join(" ").replace(/\s+/g, " ").trim(),
    empty: !!document.getElementById("tcopy") && document.getElementById("tcopy").disabled,
    btns: { copy: btn("tcopy"), wa: btn("twa"), link: btn("tlink"), print: btn("tprint") }
  };
}
// Amount fields of the form, as tools.js reads them (not text, dates, rates kept as decimals are fine too).
function amountFields(sel) {
  const form = document.querySelector(sel);
  if (!form) return [];
  return [...form.querySelectorAll("input[id]")].filter((el) => (el.type === "text" || el.type === "" || el.type === "tel") && !el.disabled && !el.readOnly &&
    (!el.getAttribute("data-kind") || el.getAttribute("data-kind") === "num") && el.getClientRects().length > 0).map((e) => "#" + e.id);
}
async function noteFor(page, sel) {
  return page.evaluate((s) => {
    const el = document.querySelector(s), h = el && el.parentNode && el.parentNode.querySelector(".fhint");
    return { note: h && !h.hidden ? h.textContent : "", invalid: el && el.getAttribute("aria-invalid"), described: !!(h && h.id && (el.getAttribute("aria-describedby") || "").split(/\s+/).includes(h.id)) };
  }, sel);
}
async function typeInto(page, sel, v) {
  await page.evaluate(([s, val]) => { const el = document.querySelector(s); el.value = val; el.dispatchEvent(new Event("input", { bubbles: true })); el.dispatchEvent(new Event("change", { bubbles: true })); }, [sel, v]);
  await page.waitForTimeout(120);
}

function formatChecks(slug, txt, add) {
  const rs = txt.match(/\bRs\.?\s?\d[\d,.]*|\bINR\s?\d[\d,.]*/);
  if (rs) add("d", "Rs or INR before a figure: " + rs[0]);
  const west = [...txt.matchAll(/(\S{0,4})(?<![\d,])(\d{1,3}(?:,\d{3}){2,})(?![\d,])/g)].filter((m) => !/(US\$|\$|USD|€|£|AED|SGD)\s?$/.test(m[1]));
  if (west.length && !allowed(slug, "format")) add("d", "Western grouping: " + west[0][1]);
  const pl = txt.match(/\b\d[\d.,]*\s?(lakhs|crores|lacs?)\b/i);
  if (pl) add("d", "plural or old spelling: " + pl[0]);
}

async function toolPage(browser, base, t, fails) {
  const add = (k, m) => fails.push([t.slug, k, m]);
  const ctx = await browser.newContext({ serviceWorkers: "block" });
  const page = await ctx.newPage();
  const errs = [];
  page.on("pageerror", (e) => errs.push(e.message));
  try {
    // (b) fresh, nothing typed
    await page.goto(base + t.slug + "/", { waitUntil: "load" });
    await page.waitForTimeout(250);
    const e0 = await page.evaluate(look);
    if (!e0) { add("a", "no #tout result panel"); return; }
    if (e0.empty) {
      if (!HINT.test(e0.head) && !allowed(t.slug, "empty")) add("b", "empty state doesn't say what to enter: " + JSON.stringify(e0.head.slice(0, 100)));
      if (/NaN|undefined|Infinity/.test(e0.res)) add("b", "empty state shows NaN, undefined or Infinity");
      if (/₹\s?0(?![\d,.])/.test(e0.head)) add("b", "empty state shows a ₹0 figure: " + e0.head.slice(0, 100));
    }
    // the example
    const q = t.example && Object.keys(t.example).length ? "?" + new URLSearchParams(t.example).toString() : "";
    await page.goto(base + t.slug + "/" + q, { waitUntil: "load" });
    await page.waitForTimeout(350);
    const r = await page.evaluate(look);
    if (!r.empty) {
      // (a)
      const ORDER = "HFWAN";
      let last = -1, prev = "";
      for (const [c, id] of r.seq) {
        const i = ORDER.indexOf(c);
        if (i < last && !allowed(t.slug, "order")) { add("a", "#" + id + " comes after #" + prev + ": " + r.seq.map((x) => x[1]).join(" ")); break; }
        if (i >= last) { last = i; prev = id; }
      }
      if (r.custom.length && !allowed(t.slug, "custom")) add("a", "blocks in #tout outside the standard panel: " + r.custom.join(", "));
      if (r.nextIn.length && !allowed(t.slug, "next")) add("a", "next steps inside the headline or figures (return them as r.next): " + r.nextIn[0]);
      // (d)
      formatChecks(t.slug, r.res, add);
      // (e)
      for (const [k, v] of Object.entries(r.btns)) if (v !== "ok" && !allowed(t.slug, "buttons")) add("e", k + " button " + v + " after a result");
    }
    // (c) unreadable text in the first amount field
    const flds = await page.evaluate(amountFields, "#tf");
    if (flds.length) {
      const f = flds[0];
      const was = await page.$eval(f, (e) => e.value);
      await typeInto(page, f, "abc");
      const n = await noteFor(page, f);
      if (!n.note.startsWith(BADNOTE) && !allowed(t.slug, "error")) add("c", f + ' = "abc": no shared note (' + JSON.stringify(n.note.slice(0, 80)) + ")");
      else if (n.invalid !== "true" || !n.described) add("c", f + ' = "abc": note not tied to the field (aria-invalid / aria-describedby)');
      const p = await page.evaluate(() => (document.getElementById("tout") || {}).innerText || "");
      if (/\binvalid\b|\bnot a (valid )?number\b/i.test(p) && !allowed(t.slug, "error")) add("c", 'result panel words its own error for "abc"');
      await typeInto(page, f, was);
      // (b) every amount field blank
      for (const s of flds) await typeInto(page, s, "");
      const eb = await page.evaluate(look);
      if (eb.empty && !HINT.test(eb.head) && !allowed(t.slug, "blank")) add("b", "all amounts blank: the empty state doesn't say what to enter: " + JSON.stringify(eb.head.slice(0, 100)));
      if (eb.empty && /₹\s?0(?![\d,.])/.test(eb.head)) add("b", "all amounts blank: empty state shows a ₹0 figure");
    }
    errs.forEach((e) => add("-", "page error " + e.split("\n")[0]));
  } catch (e) {
    add("-", "test could not run the page: " + e.message.split("\n")[0]);
  } finally {
    await ctx.close().catch(() => {});
  }
}

// Quick calculators: their own panels, the same rules.
const QUICK = [
  { slug: "old-vs-new", rel: "old-vs-new/", fill: { "#gross": "1500000" }, verdict: "#verdict", sub: "#sub", panel: ".plate.out", form: "#cf",
    btns: { copy: "#egcopy", wa: "#egwa", link: "#clink", print: "#cprint" }, work: "#cworkw", after: [".acts2", "section.wi"] },
  { slug: "hi/old-vs-new", rel: "hi/old-vs-new/", fill: { "#gross": "1500000" }, verdict: "#verdict", sub: "#sub", panel: ".plate.out", form: "#cf", hindi: true,
    btns: { copy: "#egcopy", wa: "#egwa", link: "#clink", print: "#cprint" }, work: "#cworkw", after: [".acts2", "section.wi"] },
  { slug: "salary-simulator", rel: "salary-simulator/", fill: { "#salary": "1800000" }, verdict: "#sv", sub: "#ssub", panel: ".plate.out", form: "#sf",
    btns: { copy: "#scp", wa: "#swa", link: "#slink", print: "#sprint" } },
  { slug: "income-tax-on-15-lakh-salary", rel: "income-tax-on-15-lakh-salary/", clear: ["#spg-sal"], fill: { "#spg-sal": "1800000" }, verdict: "#spg-res .verdict, #spg-res p", sub: null, panel: "#spg-out", form: "#spg-f",
    btns: { print: "#spg-print" }, need: ["copy", "wa", "link", "print"] }
];
async function quickPage(browser, base, q, fails) {
  const add = (k, m) => fails.push([q.slug, k, m]);
  const ctx = await browser.newContext({ serviceWorkers: "block" });
  const page = await ctx.newPage();
  const errs = [];
  page.on("pageerror", (e) => errs.push(e.message));
  const head = () => page.evaluate(([v, s, p]) => {
    const vis = (e) => !!e && e.getClientRects().length > 0;
    const a = document.querySelector(v), b = s && document.querySelector(s), out = document.querySelector(p);
    return { head: [a, b].filter(vis).map((e) => e.innerText).join(" ").replace(/\s+/g, " ").trim(), panel: out ? out.innerText : "" };
  }, [q.verdict, q.sub, q.panel]);
  try {
    await page.goto(base + q.rel, { waitUntil: "load" });
    await page.waitForTimeout(400);
    for (const s of q.clear || []) await typeInto(page, s, "");
    // (b)
    const e0 = await head();
    if (!q.hindi && !HINT.test(e0.head)) add("b", "empty state doesn't say what to enter: " + e0.head.slice(0, 100));
    if (/₹\s?0(?![\d,.])/.test(e0.panel)) add("b", "empty state shows a ₹0 figure: " + JSON.stringify(e0.panel.match(/.{0,40}₹\s?0(?![\d,.])/)[0]));
    if (/NaN|undefined|Infinity/.test(e0.panel)) add("b", "empty state shows NaN, undefined or Infinity");
    // (c)
    const f = Object.keys(q.fill)[0];
    await typeInto(page, f, "abc");
    const n = await noteFor(page, f);
    if (!q.hindi && !n.note.startsWith(BADNOTE)) add("c", f + ' = "abc": no shared note (' + JSON.stringify(n.note.slice(0, 80)) + ")");
    if (q.hindi && !n.note) add("c", f + ' = "abc": no note');
    if (n.note && (n.invalid !== "true" || !n.described)) add("c", f + ' = "abc": note not tied to the field');
    for (const [s, v] of Object.entries(q.fill)) await typeInto(page, s, v);
    await page.waitForTimeout(700);   // the what-if panel loads its script
    const n2 = await noteFor(page, f);
    if (n2.note) add("c", f + ": the note stays after a number is typed");
    const e1 = await head();
    formatChecks(q.slug, e1.panel, add);
    // (e)
    const st = await page.evaluate((b) => {
      const o = {};
      for (const [k, s] of Object.entries(b)) { const e = document.querySelector(s); o[k] = !e ? "missing" : e.getClientRects().length === 0 ? "hidden" : e.disabled ? "disabled" : "ok"; }
      return o;
    }, q.btns);
    for (const k of q.need || ["copy", "wa", "link", "print"]) {
      const v = st[k] || "missing";
      if (v !== "ok" && !allowed(q.slug, "buttons")) add("e", k + " button " + v + " after a result");
    }
    // (a) working before the actions and the what-if panel
    if (q.work) {
      const bad = await page.evaluate(([w, after]) => {
        const W = document.querySelector(w);
        if (!W || W.hidden) return "no working shown";
        for (const s of after) { const e = document.querySelector(s); if (e && (W.compareDocumentPosition(e) & Node.DOCUMENT_POSITION_PRECEDING)) return s + " comes before the working"; }
        return "";
      }, [q.work, q.after]);
      if (bad) add("a", bad);
    }
    errs.forEach((e) => add("-", "page error " + e.split("\n")[0]));
  } catch (e) {
    add("-", "test could not run the page: " + e.message.split("\n")[0]);
  } finally {
    await ctx.close().catch(() => {});
  }
}

(async () => {
  const only = process.argv.slice(2).filter((a) => !a.startsWith("--"));
  const t0 = Date.now();
  const all = JSON.parse(fs.readFileSync(path.join(SITE, "tools.json"), "utf8")).tools;
  const fails = [];
  if (!only.length) staticChecks(fails, all);
  const tools = all.filter((t) => fs.existsSync(path.join(SITE, t.slug, "index.html")) && /id="tout"/.test(fs.readFileSync(path.join(SITE, t.slug, "index.html"), "utf8")))
    .filter((t) => !only.length || only.includes(t.slug));
  const quick = QUICK.filter((q) => !only.length || only.includes(q.slug));
  const { srv, base } = await serve();
  const browser = await chromium.launch({ args: ["--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1"] });
  const queue = tools.map((t) => () => toolPage(browser, base, t, fails)).concat(quick.map((q) => () => quickPage(browser, base, q, fails)));
  const n = queue.length;
  await Promise.all(Array.from({ length: WORKERS }, async () => { while (queue.length) await queue.shift()(); }));
  await browser.close(); srv.close();
  if (!only.length) for (const s of Object.keys(ALLOW)) for (const c of Object.keys(ALLOW[s])) if (!used.has(s + "|" + c)) console.log("UNUSED allow " + s + "|" + c + ": nothing needs it now; remove it");
  fails.sort((a, b) => (a[0] + a[1]).localeCompare(b[0] + b[1]));
  fails.forEach(([s, k, m]) => console.log("FAIL " + s + " (" + k + ") " + m));
  console.log("result consistency: " + n + " pages, " + fails.length + " failure(s), " + ((Date.now() - t0) / 1000).toFixed(0) + "s");
  process.exit(fails.length ? 1 : 0);
})();
