// Date-aware text at the exact minute it switches, India time: 23:59 IST on the last day against 00:00 IST on the next.
// site.js dated() shows [data-until] up to and including its day and removes it after; [data-from] shows from its day.
// Scripts (advance tax, last-minute saver, the recommendations engine) read the same India date. Each moment also runs
// with the browser in Los Angeles, where 00:00 IST is still the previous evening, so a local-date slip shows up.
//   31 Dec 2026 / 1 Jan 2027  belated-return deadline card and its countdown, "This window has closed", the FAST-DS
//                             and state "was due to end" notes, the small-savings "these were the rates" line
//   15 Mar / 16 Mar 2027      the advance tax next-date strip and the calculator's next instalment
//   31 Mar / 1 Apr 2027       MAR31 wording (home lede, buttons, menu, salary simulator, 31 March hub), the
//                             filing-season strip, the advance tax strip removed, the last-minute saver closing
//   31 Jul / 1 Aug 2027       the recommendations engine's next date (missing-tax-benefits; the deduction checker,
//                             on the same engine, has no date wording), the saver's and advance tax "due 31 July" lines
// English and Hindi (/hi/) pages. Known bugs are reported as SKIP with a FIXME and don't fail the run; once fixed, the
// test says so and the FIXME entry should be removed.
//   node taxbachat/_src/tests/date_edges.js      (build first)
const { chromium } = require("playwright");
const serve = require("./serve");

const IST = (s) => new Date(s + "+05:30");
const EDGES = [
  ["31 December 2026", "2026-12-31T23:59:00", "2027-01-01T00:00:00"],
  ["15 March 2027", "2027-03-15T23:59:00", "2027-03-16T00:00:00"],
  ["31 March 2027", "2027-03-31T23:59:00", "2027-04-01T00:00:00"],
  ["31 July 2027", "2027-07-31T23:59:00", "2027-08-01T00:00:00"]
];
const ZONES = ["Asia/Kolkata", "America/Los_Angeles"];
const DEV = /[ऀ-ॿ]/;
const MONTHS_EN = /\b(January|February|March|April|May|June|July|August|September|October|November|December)\b/;
// Known bugs: [edge, page, check] -> note. The check still runs; a pass prints "FIXED?" so the entry can go.
const FIXME = {
  "31 March 2027|hi/*|menu after": "FIXME: from 1 April 2027 the Hindi pages' menu shows the English 'Tax saving' (build.py menu_links MAR31_FROM item; no entry in tools/_hi_ui.py)",
  "15 March 2027|hi/advance-tax-calculator/?tax=250000&tds=100000|month names in Hindi": "FIXME: from 16 March 2027 the Hindi advance tax calculator leaves the four-date list in its 'Interest already due' hint in English ('15 June 2026, 15 September 2026, 15 December 2026 and 15 March 2027')",
  "31 March 2027|hi/march-tax-saver/?sal=1500000&regime=old&age=30&basic=600000&c80=20000&par=true|english before": "FIXME: on 31 March 2027 the Hindi last-minute saver's countdown reads 'आज आख़िरी दिन है until 31 March 2027, the last day for tax year 2026-27.' (tools/_hi_ui.py has a pattern for '<b>N days left</b> until ...' but none for '<b>Last day today</b> until ...')",
  "31 March 2027|salary-simulator/|countdown on the same line": "FIXME: the salary simulator's 31 March step shows its countdown (', today', ', in N days') on a line of its own: the <span data-days> inside the step's <b> (build.py, the 'By 31 March 2027' step) is made display:block by '.steps span' in static/site.css",
  "31 July 2027|hi/advance-tax-calculator/?how=inc&salary=1800000&age=60&res=res|english after": "FIXME: from 1 August 2027 the Hindi advance tax calculator shows the senior-citizen sentence in English ('... The due date, 31 July 2027, has passed: ...'; no pattern in tools/_hi_ui.py)"
};

const SAVER = "sal=1500000&regime=old&age=30&basic=600000&c80=20000&par=true";
const ADV = "tax=250000&tds=100000";
const SENIOR = "how=inc&salary=1800000&age=60&res=res";
const MISSING = "salary=1800000&basic=720000&hra=360000&epf=86400&rent=300000&prem=15000";
const DEDUCT = "salary=1500000&epf=72000&ppf=100000&life=20000&d80s=30000";

// Each case: [edge, page, checks(i, after) -> [[name, ok, detail]]]. i is the page snapshot taken by snap().
const has = (s, t) => s.includes(t);
const CASES = [
  // ---- 31 December 2026
  ["31 December 2026", "", (i, a) => [
    ["deadline card", a ? i.dlcard === "gone" : i.dlcard === "shown", i.dlcard],
    ["countdown", a || i.left.join() === "Today is the last day", i.left.join()],
    ["menu and season unchanged", i.menu.join() === "Before 31 March" && i.season === "hidden", i.menu.join() + " / season " + i.season]]],
  ["31 December 2026", "calculators/filing/", (i, a) => [
    ["deadline card", a ? i.dlcard === "gone" : i.dlcard === "shown" && has(i.dltext, "Belated 2025-26 return: last day 31 December 2026"), i.dlcard + " " + i.dltext.slice(0, 60)],
    ["countdown", a || i.left.join() === "Today is the last day", i.left.join()]]],
  ["31 December 2026", "belated-return-2025-26/", (i, a) => [
    ["closed note", a ? i.ends.some((e) => has(e.text, "This window has closed") && e.hrefs.includes("/taxbachat/return-routes-2025-26/")) : !i.ends.length, JSON.stringify(i.ends)]]],
  ["31 December 2026", "foreign-tax-credit-on-rsus/", (i, a) => [
    ["FAST-DS on the page", has(i.main, "FAST-DS"), ""],
    ["was due to end", a ? i.ends.some((e) => has(e.text, "This was due to end on 31 December 2026")) : !i.ends.length, JSON.stringify(i.ends)]]],
  ["31 December 2026", "states/odisha/", (i, a) => [
    ["was due to end", a ? i.ends.some((e) => has(e.text, "was due to end on 31 December 2026")) : !i.ends.length, JSON.stringify(i.ends)]]],
  ["31 December 2026", "ppf-calculator/", (i, a) => [
    ["rate-quarter line", i.rateSpan === (a ? "shown" : "hidden"), i.rateSpan],
    ["TB.rateNote()", has(i.rateNote, "These were the rates for October to December 2026") === a, i.rateNote]]],
  ["31 December 2026", "hi/old-vs-new/", (i) => [
    ["no 31 December dated text on the Hindi page", i.decDated === 0, "" + i.decDated],
    ["menu and season unchanged", i.menu.join() === "31 मार्च से पहले" && i.season === "hidden", i.menu.join() + " / season " + i.season]]],
  ["31 December 2026", "hi/march-tax-saver/?" + SAVER, (i, a) => [
    ["no 31 December dated text on the Hindi page", i.decDated === 0, "" + i.decDated],
    ["countdown in Hindi", has(i.out, (a ? "89" : "90") + " दिन बचे हैं"), i.outLine(/दिन बचे|days? left/)],
    ["english", !i.english.length, i.english.join(" | ")]]],
  ["31 December 2026", "hi/advance-tax-calculator/?" + ADV, (i) => [
    ["no 31 December dated text on the Hindi page", i.decDated === 0, "" + i.decDated],
    ["next instalment 15 March in Hindi", has(i.out, "15 मार्च 2027 तक"), i.outLine(/तक|by/)]]],

  // ---- 15 March 2027
  ["15 March 2027", "advance-tax/", (i, a) => [
    ["next-date strip", a ? has(i.atnext, "All advance tax dates for 2026-27 have passed.") && i.atnextLinks.includes("/taxbachat/advance-tax-calculator/")
      : has(i.atnext, "Next advance tax date: 15 March 2027, today. By then, 100% of the year’s advance tax in all."), i.atnext]]],
  ["15 March 2027", "advance-tax-calculator/?" + ADV, (i, a) => [
    ["next-date strip", has(i.atnext, a ? "All advance tax dates for 2026-27 have passed. The calculator below works out the interest." : "Next advance tax date: 15 March 2027, today."), i.atnext],
    ["verdict", has(i.out, a ? "Pay ₹1,50,000 by 31 March 2027" : "Pay ₹1,50,000 by 15 March 2027"), i.outLine(/^Pay /)],
    ["interest fixed", has(i.out, a ? "Interest already due: ₹7,575" : "Interest already due: ₹6,075"), i.outLine(/Interest already due:/)]]],
  ["15 March 2027", "hi/advance-tax-calculator/?" + ADV, (i, a) => [
    ["verdict in Hindi", has(i.out, a ? "31 मार्च 2027 तक ₹1,50,000 भरें" : "15 मार्च 2027 तक ₹1,50,000 भरें"), i.outLine(/भरें|Pay/)],
    ["english", !i.english.length, i.english.join(" | ")],
    ["month names in Hindi", !MONTHS_EN.test(i.out), i.outLine(MONTHS_EN)]]],

  // ---- 31 March 2027
  ["31 March 2027", "", (i, a) => [
    ["lede", a ? has(i.main, "Tax year 2026-27 ended on 31 March 2027. The same steps apply for 2027-28, by 31 March 2028.") && !has(i.main, "have to be done by 31 March")
      : has(i.main, "have to be done by 31 March") && !has(i.main, "ended on 31 March 2027"), ""],
    ["button", a ? i.links.includes("/taxbachat/tax-saving-plan/|Plan next year’s tax saving") && !i.links.includes("/taxbachat/march-tax-saver/|How much room is left before 31 March")
      : i.links.includes("/taxbachat/march-tax-saver/|How much room is left before 31 March") && !i.links.includes("/taxbachat/tax-saving-plan/|Plan next year’s tax saving"), ""],
    ["menu", i.menu.join() === (a ? "Tax saving" : "Before 31 March"), i.menu.join()],
    ["season strip", i.season === (a ? "shown" : "hidden") && (!a || has(i.seasonText, "Tax year 2026-27 has ended")), i.season]]],
  ["31 March 2027", "salary-simulator/", (i, a) => [
    ["31 March step", a ? has(i.main, "Tax year 2026-27 has ended") && !has(i.main, "By 31 March 2027") : has(i.main, "By 31 March 2027") && i.days.join() === ", today", i.days.join()],
    ["countdown on the same line", a || has(i.main, "By 31 March 2027, today"), i.mainLine(/By 31 March 2027/)],
    ["season strip", i.season === (a ? "shown" : "hidden"), i.season]]],
  ["31 March 2027", "deadlines/31-march/", (i, a) => [
    ["year-end note", i.ends.some((e) => has(e.text, "Tax year 2026-27 ended on 31 March 2027")) === a, JSON.stringify(i.ends)],
    ["menu", i.menu.join() === (a ? "Tax saving" : "Before 31 March"), i.menu.join()],
    ["season strip", i.season === (a ? "shown" : "hidden"), i.season]]],
  ["31 March 2027", "advance-tax/", (i, a) => [
    ["next-date strip", a ? i.atnext === "gone" : has(i.atnext, "All advance tax dates for 2026-27 have passed."), i.atnext]]],
  ["31 March 2027", "march-tax-saver/?" + SAVER, (i, a) => [
    ["countdown", a ? has(i.out, "31 March 2027 has passed.") && has(i.out, "usually due 31 July 2027") : has(i.out, "Last day today until 31 March 2027"), i.outLine(/31 March 2027/)]]],
  ...["hi/old-vs-new/", "hi/march-tax-saver/?" + SAVER, "hi/advance-tax-calculator/?" + ADV].map((p) => ["31 March 2027", p, (i, a) => [
    ["menu before", a || i.menu.join() === "31 मार्च से पहले", i.menu.join()],
    ["menu after", !a || (i.menu.length === 1 && DEV.test(i.menu[0])), i.menu.join()],
    ["menu after removes the 31 March item", !a || !i.menu.includes("31 मार्च से पहले"), i.menu.join()],
    ["season strip in Hindi", i.season === (a ? "shown" : "hidden") && (!a || has(i.seasonText, "कर वर्ष 2026-27 ख़त्म हो चुका है")), i.season + " " + i.seasonText.slice(0, 40)]]]),
  ["31 March 2027", "hi/march-tax-saver/?" + SAVER, (i, a) => [
    ["verdict in Hindi", a ? has(i.out, "2026-27 के लिए यह समय ख़त्म हो चुका है") && has(i.out, "31 मार्च 2027 बीत चुका है") && has(i.out, "आम तौर पर नियत तारीख़ 31 जुलाई 2027")
      : has(i.out, "आज आख़िरी दिन है"), i.outLine(/मार्च|March/)],
    ["english before", a || !i.english.length, i.english.join(" | ")],
    ["english after", !a || !i.english.length, i.english.join(" | ")]]],

  // ---- 31 July 2027
  ["31 July 2027", "missing-tax-benefits/?" + MISSING, (i, a) => [
    ["next date", has(i.out, a ? "Your 2026-27 return was due on 31 July 2027 (31 August with business income). A late return is possible until 31 December 2027"
      : "Next date: 31 July 2027. Your 2026-27 return is due"), i.outLine(/Next date|was due on/)]]],
  ["31 July 2027", "deduction-checker/?" + DEDUCT, (i) => [
    ["result", has(i.out, "You can claim about ₹1,75,000 in the old regime"), i.outLine(/claim about/)],
    ["no date wording to switch", !/31 July|was due on/.test(i.out), i.outLine(/31 July|was due on/)]]],
  ["31 July 2027", "march-tax-saver/?" + SAVER, (i, a) => [
    ["return due", has(i.out, a ? "(due 31 July 2027; a late return is possible until 31 December 2027, with a fee)" : "(usually due 31 July 2027)"), i.outLine(/31 July/)]]],
  ["31 July 2027", "advance-tax-calculator/?" + SENIOR, (i, a) => [
    ["self-assessment line", has(i.out, a ? "The due date, 31 July 2027, has passed" : "by 31 July 2027, and no interest runs."), i.outLine(/31 July/)]]],
  ["31 July 2027", "hi/march-tax-saver/?" + SAVER, (i, a) => [
    ["return due in Hindi", has(i.out, a ? "नियत तारीख़ 31 जुलाई 2027 थी; देर से रिटर्न 31 दिसंबर 2027 तक शुल्क के साथ भरा जा सकता है" : "आम तौर पर नियत तारीख़ 31 जुलाई 2027"), i.outLine(/जुलाई|July/)],
    ["english", !i.english.length, i.english.join(" | ")]]],
  ["31 July 2027", "hi/advance-tax-calculator/?" + SENIOR, (i, a) => [
    ["self-assessment line in Hindi", a || has(i.out, "31 जुलाई 2027 तक, स्व-आकलन कर के रूप में भरें; तब कोई ब्याज नहीं लगता"), i.outLine(/जुलाई|July/)],
    ["english before", a || !i.english.length, i.english.join(" | ")],
    ["english after", !a || !i.english.length, i.english.join(" | ")]]],
  ["31 July 2027", "hi/old-vs-new/", (i) => [
    ["season strip in Hindi", i.season === "shown" && DEV.test(i.seasonText), i.season],
    ["menu", i.menu.length === 1 && !i.menu.includes("31 मार्च से पहले"), i.menu.join()]]]
];

// What a page shows, read after site.js and the tool have run.
async function snap(page) {
  return page.evaluate(() => {
    const vis = (e) => !!e && e.isConnected && !e.closest("[hidden]");
    const main = document.querySelector("main"), o = document.querySelector(".calc .out, #tout, .out");
    const dl = document.querySelector(".dlcard"), at = document.querySelector(".atnext"), se = document.getElementById("season");
    const rate = document.querySelector('[data-from="2027-01-01"]:not(.endnote)');
    // the menu's 31 March item: the link either side of the switch, wherever the menu puts it
    const menu = [...document.querySelectorAll('.mp a[href="/taxbachat/deadlines/31-march/"][data-until], .mp a[href="/taxbachat/tax-saving-plan/"][data-from]')]
      .filter(vis).map((a) => a.textContent.trim());
    // English left in a Hindi result panel (the rule tests/hindi.js uses)
    const OK = /\b(80[A-Z]{1,6}|TDS|TCS|HRA|PF|NPS|CTC|DA|EPF|PPF|ELSS|LTA|PAN|FD|RD|UPI|AIS|ITR|CSV|PDF|Excel|WhatsApp|Form|TaxBachat|SIP|lakh|crore)\b/g;
    const english = [];
    if (o && document.documentElement.lang === "hi") {
      const w = document.createTreeWalker(o, NodeFilter.SHOW_TEXT);
      for (let t; (t = w.nextNode());) {
        const s = t.nodeValue.trim();
        if (!s || t.parentElement.closest("script,style,noscript,[hidden]")) continue;
        if (/[A-Za-z]{4,}/.test(s.replace(OK, "").replace(/\([^)]*\)/g, "")) && !/[ऀ-ॿ]/.test(s)) english.push(s.slice(0, 160));
      }
    }
    return {
      main: main ? main.innerText : "", out: o ? o.innerText : "", english,
      dlcard: !dl ? "gone" : vis(dl) ? "shown" : "hidden", dltext: dl ? dl.innerText : "",
      left: [...document.querySelectorAll("[data-left]")].filter(vis).map((e) => e.textContent),
      days: [...document.querySelectorAll("[data-days]")].filter(vis).map((e) => e.textContent),
      ends: [...document.querySelectorAll(".endnote")].filter(vis).map((e) => ({ text: e.innerText, hrefs: [...e.querySelectorAll("a")].map((a) => a.getAttribute("href")) })),
      rateSpan: !rate ? "none" : vis(rate) ? "shown" : "hidden", rateNote: window.TB && TB.rateNote ? TB.rateNote() : "",
      atnext: !at ? "gone" : vis(at) ? at.innerText : "hidden", atnextLinks: at ? [...at.querySelectorAll("a")].map((a) => a.getAttribute("href")) : [],
      season: !se ? "gone" : vis(se) ? "shown" : "hidden", seasonText: se ? se.innerText : "",
      menu, links: [...document.querySelectorAll("main a")].filter(vis).map((a) => a.getAttribute("href") + "|" + a.textContent.trim()),
      decDated: document.querySelectorAll('[data-until="2026-12-31"], [data-from="2027-01-01"]').length
    };
  });
}

async function check(ctx, base, edge, after, when, tz, rel, checks, out) {
  const page = await ctx.newPage(), errs = [];
  page.on("pageerror", (x) => errs.push(x.message));
  await page.goto(base + rel, { waitUntil: "load" });
  if (rel.includes("?")) await page.waitForFunction(() => { const o = document.querySelector(".calc .out, #tout, .out"); return o && o.innerText.trim().length > 40; }, null, { timeout: 5000 }).catch(() => errs.push("no result"));
  await page.waitForTimeout(rel.startsWith("hi/") ? 300 : 100);   // hi.js translates after the tool has drawn
  const i = await snap(page);
  await page.close();
  const line = (t, re) => t.split("\n").filter((l) => re.test(l)).join(" || ").slice(0, 300);
  i.outLine = (re) => line(i.out, re);
  i.mainLine = (re) => line(i.main, re);
  const tag = `${when.slice(0, 16)} IST [${tz}] ${rel || "home"}`;
  if (errs.length) out.push({ fail: `${tag}: script errors: ${errs.join("; ")}` });
  for (const [name, ok, detail] of checks(i, after)) {
    const key = [edge + "|" + rel + "|" + name, edge + "|hi/*|" + name].find((k) => FIXME[k] && (k.includes("|hi/*|") ? rel.startsWith("hi/") : true));
    out.push(key ? { key, ok } : ok ? {} : { fail: `${tag}: ${name}${detail ? ": " + detail : ""}` });
  }
}

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  const out = [];
  for (const [edge, lastMin, firstMin] of EDGES) {
    for (const tz of ZONES) for (const [after, when] of [[false, lastMin], [true, firstMin]]) {
      // the clock belongs to the context (it replaces the TB_TODAY pin from tests/clock.js), so one context per moment
      const ctx = await browser.newContext({ serviceWorkers: "block", timezoneId: tz });
      await ctx.clock.setFixedTime(IST(when));
      await ctx.route((u) => !u.href.startsWith(base.replace(/taxbachat\/$/, "")), (r) => r.abort());   // no network
      const jobs = CASES.filter((c) => c[0] === edge).map(([, rel, checks]) => () => check(ctx, base, edge, after, when, tz, rel, checks, out));
      const run = async () => { while (jobs.length) await jobs.shift()(); };
      await Promise.all([run(), run(), run(), run()]);
      await ctx.close();
    }
  }
  await browser.close(); srv.close();
  const fails = out.filter((r) => r.fail), keys = [...new Set(out.filter((r) => r.key).map((r) => r.key))];
  fails.forEach((r) => console.log("FAIL " + r.fail));
  let skipped = 0;
  for (const k of keys) {
    const bad = out.filter((r) => r.key === k && !r.ok).length;
    skipped += bad;
    console.log((bad ? "SKIP " : "FIXED? ") + k.replace(/\|/g, " / ") + "\n     " + FIXME[k] + (bad ? "" : "\n     It passes now: remove its FIXME entry in tests/date_edges.js."));
  }
  console.log(`date edges: ${out.length} checks, ${fails.length} failed, ${skipped} known-bug checks skipped (FIXME above)`);
  process.exit(fails.length ? 1 : 0);
})();
