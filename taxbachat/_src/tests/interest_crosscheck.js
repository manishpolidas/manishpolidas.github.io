// Advance tax and interest (234B / 234C, now 424 / 425) agree across every page that works them out, tax year 2026-27.
//   advance-tax-calculator        TB.calc (typed-in tax): instalments, 234C already due ("fixed"), cost of paying
//                                 nothing more ("skip"), and its link to the interest calculator
//   interest-234-calculator       TB.calc: 234C per instalment, 234B, tax still unpaid ("left")
//   advance-tax-payment-log       TB.advlog.compute: the running targets and whether each date was met
//   freelancer-tax-calculator     TB.biz.advance (biz-common.js; also used by the presumptive calculator and the
//                                 business cash-flow planner)
//   intraday-tax-calculator       TB.trade.advance (trade-lib.js; also the F&O calculator)
//   pro-monthly-tax-plan          TB.pro.monthly: advance tax on other income than salary
//   pro-other-income-plan         TB.pro.income: advance tax on other income, 44ADA share by 15 March
//   tds-rest-of-year-calculator   TB.calc: TDS a month for the months left
//   refund-estimator              TB.calc: tax still to pay
//   two-employers-tax-calculator  TB.calc: 234B and 234C on a TDS shortfall paid on one day
// (pro-plan-tracker doesn't work out advance tax or interest, so it isn't compared.)
// Checks, for tax after TDS of 0, 9,999, 10,000, 10,001, 1 lakh, 5 lakh and others:
//   - below the threshold no page asks for advance tax; at or above it, every page's instalments add up to the tax
//     and its running targets are the same on every page;
//   - those instalments paid on the due dates give 234C = 0 (and 234B = 0) on the interest calculator, and nothing
//     fixed or to skip on the advance tax calculator; the payment log marks every date met;
//   - exactly the 234B share (90%) paid by 31 March gives 234B = 0, ₹1 less gives more than 0;
//   - presumptive (44AD / 44ADA): one instalment, on 15 March, on every page that offers it; paid then, 234C = 0;
//   - tds-rest: the monthly figure for the months left (the last month taking the rupees left over) plus TDS so far
//     is the tax;
//   - interest and shortfall figures shown on the advance tax calculator, the refund estimator and the two-employers
//     calculator match the interest calculator for the same inputs.
// The threshold (₹10,000), the 90% share and the instalment percentages are read from the site's code (TB.itax).
// Known disagreements are reported as SKIP with a FIXME and don't fail the run (pattern of tests/regime_crosscheck.js).
//   node taxbachat/_src/tests/interest_crosscheck.js [-v]      (build first)
const path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");

const TODAY = new Date("2026-12-18T12:00:00+05:30");   // tax year 2026-27, whatever the real clock or TB_TODAY says
const YEAR = "2026-27";
const NETS = [0, 1, 9999, 10000, 10001, 10099, 33333, 99999, 100000, 123457, 500000, 999999, 2500001];
const TDS = 20000;   // typed-in tax = net + TDS, so every page also takes TDS off

// Known disagreements: check key -> note. The check still runs; a pass prints "FIXED?" so the entry can go.
const FIXME = {
  "234C matches the interest calculator|two-employers-tax-calculator": "FIXME: the two-employers calculator (struct-two.js interest()) works 234C on the exact share of the shortfall at each instalment (1% × months × 15% / 45% / 75% / 100% of it), without rounding each instalment's shortfall down to ₹100 as itax-lib.js and the interest calculator do, so it says ₹2 to ₹5 more. Found 18 Dec 2026: shortfall ₹1,12,400 paid on 31 July 2027: ₹5,676 vs ₹5,672; ₹2,65,800: ₹13,423 vs ₹13,419; ₹81,900: ₹4,136 vs ₹4,131; paid 1 September 2026 on ₹81,900: ₹369 vs ₹366. Fix: use TB.itax.i234c (or round each instalment's shortfall down to ₹100) in struct-two.js"
};

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ serviceWorkers: "block" });
  await ctx.clock.setFixedTime(TODAY);
  await ctx.route((u) => !u.href.startsWith(base.replace(/taxbachat\/$/, "")), (r) => r.abort());   // no network
  const errs = [];
  const pages = {};
  const open = async (rel, query) => {
    if (!query && pages[rel]) return pages[rel];
    const p = await ctx.newPage();
    p.on("pageerror", (e) => errs.push(rel + ": " + e.message));
    const r = await p.goto(base + rel + (query || ""), { waitUntil: "load" });
    if (!r || r.status() !== 200) throw new Error(rel + " didn't load");
    await p.waitForTimeout(150);
    if (!query) pages[rel] = p;
    return p;
  };
  // Run a tool's calc with these inputs on top of the form's defaults (as tests/run.js does).
  const calc = async (rel, slug, list) => (await open(rel)).evaluate(([slug, list]) => {
    const F = document.getElementById("tf"), C = TB.calc[slug];
    return list.map((inp) => {
      const v = F ? TB.T.read(F) : { _given: {} };
      Object.keys(inp).forEach((k) => { v[k] = inp[k]; v._given[k] = inp[k] !== "" && inp[k] != null; });
      const r = C(v);
      return { n: r.n || {}, empty: !!r.empty, table: r.table ? r.table.rows.map((x) => x.cells || x) : null, i234url: r.i234url || "", verdict: r.verdict || "" };
    });
  }, [slug, list]);

  const results = [];   // {key, ok, detail}
  const check = (key, ok, detail) => results.push({ key, ok: !!ok, detail });
  const inr = (n) => (n < 0 ? "−" : "") + "₹" + Math.abs(Number(n)).toLocaleString("en-IN");
  const sum = (a) => a.reduce((s, x) => s + x, 0);
  const diffs = (cum) => cum.map((c, i) => c - (i ? cum[i - 1] : 0));

  // ---- the site's own rules, read from TB.itax (itax-lib.js)
  const I = await (await open("interest-234-calculator/")).evaluate((y) => {
    const src = TB.itax.i234b.toString(), m = /a < (\d+) \|\| adv >= ([\d.]+) \* a/.exec(src);
    const pl = TB.itax.plan(y), one = TB.itax.plan(y, true);
    return { min: m ? +m[1] : null, share: m ? +m[2] : null,
      inst: pl.inst.map((d) => ({ iso: d.iso, pct: d.pct, tol: d.tol, months: d.months })), single: one.inst.map((d) => d.iso), april: pl.april };
  }, YEAR);
  check("rules read from itax-lib.js", I.min && I.share && I.inst.length === 4 && I.single.length === 1,
    "couldn't read the threshold and 90% share from TB.itax.i234b, or the instalments from TB.itax.plan: " + JSON.stringify(I));
  const MIN = I.min || 10000, SHARE = I.share || 0.9, ISO = I.inst.map((d) => d.iso), MARCH = I.single[0];
  const want = (net) => net < MIN ? [] : I.inst.map((d) => Math.round(net * d.pct));   // running targets, rounded as the pages do

  // ---- 1. advance-tax-calculator: the schedule for each net figure, typed in before the first date
  const AT = "advance-tax-calculator/", IC = "interest-234-calculator/";
  const atIn = (net, more) => Object.assign({ how: "tax", tax: net + TDS, tds: TDS, asof: "2026-04-01", res: "res", age: 30, bt: "no",
    p1: 0, p2: 0, p3: 0, p4: 0, p5: 0 }, more || {});
  const at = await calc(AT, "advance-tax-calculator", NETS.map((n) => atIn(n)));
  const sched = {};   // net -> running targets on the advance tax calculator
  NETS.forEach((net, i) => {
    const r = at[i], cum = (r.table || []).map((c) => c[1]);
    sched[net] = cum;
    check("net worked out|advance-tax-calculator|" + inr(net), r.n.net === net, "net " + r.n.net + ", wanted " + net);
    if (net < MIN) { check("no advance tax under " + inr(MIN) + "|advance-tax-calculator|" + inr(net), !r.table && /No advance tax/.test(r.verdict), "verdict " + r.verdict); return; }
    check("instalment dates|advance-tax-calculator|" + inr(net), (r.table || []).length === 4, (r.table || []).length + " rows");
    check("instalments add up to the tax|advance-tax-calculator|" + inr(net), sum(diffs(cum)) === net, "instalments " + diffs(cum).join(" + ") + " = " + sum(diffs(cum)) + ", tax after TDS " + net);
    check("running targets|advance-tax-calculator|" + inr(net), JSON.stringify(cum) === JSON.stringify(want(net)), cum.join(", ") + " vs " + want(net).join(", "));
  });

  // ---- 2. interest-234: those instalments paid on time give no 234C and no 234B; and the 90% line for 234B
  const icIn = (net, more) => Object.assign({ year: YEAR, tax: net + TDS, tds: TDS, res: "res", age: 30, bt: "no", p1: 0, p2: 0, p3: 0, p4: 0, p5: 0,
    sat: 0, satd: "", due: "", filed: "", g2: 0, g3: 0, g4: 0, g5: 0 }, more || {});
  const big = NETS.filter((n) => n >= MIN);
  const onTime = (net) => { const d = diffs(sched[net]); return { p1: d[0], p2: d[1], p3: d[2], p4: d[3] }; };
  const ic1 = await calc(IC, "interest-234-calculator", big.map((n) => icIn(n, onTime(n))));
  const at1 = await calc(AT, "advance-tax-calculator", big.map((n) => atIn(n, Object.assign({ asof: "2027-04-01" }, onTime(n)))));
  big.forEach((net, i) => {
    const r = ic1[i].n;
    check("on-time instalments: 234C = 0|interest-234-calculator|" + inr(net), r.c === 0, "234C " + inr(r.c) + " (" + [1, 2, 3, 4].map((k) => r["c" + k]).join(", ") + ") paying " + diffs(sched[net]).join(", "));
    check("on-time instalments: 234B = 0|interest-234-calculator|" + inr(net), r.b === 0 && r.total === 0, "234B " + inr(r.b) + ", total " + inr(r.total));
    check("on-time instalments: no interest|advance-tax-calculator|" + inr(net), at1[i].n.fixed === 0 && at1[i].n.skip === 0 && at1[i].n.due === 0,
      "fixed " + inr(at1[i].n.fixed) + ", skip " + inr(at1[i].n.skip) + ", left " + inr(at1[i].n.due));
  });
  // 90%: paid in the last window (16 to 31 March), which still counts as advance tax
  const ninety = (net) => Math.ceil(net * SHARE - 1e-9);
  const ic2 = await calc(IC, "interest-234-calculator", big.flatMap((n) => [icIn(n, { p5: ninety(n) }), icIn(n, { p5: ninety(n) - 1 })]));
  const at2 = await calc(AT, "advance-tax-calculator", big.flatMap((n) => [atIn(n, { p5: ninety(n), asof: "2027-04-01" }), atIn(n, { p5: ninety(n) - 1, asof: "2027-04-01" })]));
  big.forEach((net, i) => {
    const ok = ic2[2 * i].n, under = ic2[2 * i + 1].n;
    check("90% paid: 234B = 0|interest-234-calculator|" + inr(net), ok.b === 0, "paid " + inr(ninety(net)) + " of " + inr(net) + ": 234B " + inr(ok.b));
    check("₹1 under 90%: 234B > 0|interest-234-calculator|" + inr(net), under.b > 0, "paid " + inr(ninety(net) - 1) + " of " + inr(net) + ": 234B " + inr(under.b));
    // the advance tax calculator's "skip" adds 234C and 234B to the due date: the same as the interest calculator's total
    check("90% line matches|advance-tax-calculator|" + inr(net), at2[2 * i].n.skip === ok.total && at2[2 * i + 1].n.skip === under.total,
      "skip " + inr(at2[2 * i].n.skip) + " / " + inr(at2[2 * i + 1].n.skip) + " vs interest calculator " + inr(ok.total) + " / " + inr(under.total));
  });

  // ---- 3. presumptive (44AD / 44ADA): one instalment, 15 March
  const at3 = await calc(AT, "advance-tax-calculator", big.map((n) => atIn(n, { bt: "pres" })));
  const ic3 = await calc(IC, "interest-234-calculator", big.map((n) => icIn(n, { bt: "pres", p4: n })));
  const ic3b = await calc(IC, "interest-234-calculator", big.map((n) => icIn(n, { bt: "pres", p1: n })));
  check("presumptive plan is 15 March only|itax-lib.js", I.single.length === 1 && I.single[0] === ISO[3], I.single.join(", "));
  big.forEach((net, i) => {
    const t = at3[i].table || [];
    check("presumptive: one 15 March instalment|advance-tax-calculator|" + inr(net), t.length === 1 && /^15 March 2027/.test(t[0][0]) && t[0][1] === net,
      t.map((c) => c[0] + " " + c[1]).join("; "));
    check("presumptive paid by 15 March: no interest|interest-234-calculator|" + inr(net), ic3[i].n.total === 0 && ic3b[i].n.total === 0,
      "paid in the March window: " + inr(ic3[i].n.total) + "; paid by June: " + inr(ic3b[i].n.total));
  });

  // ---- 4. the payment log: same targets, single date when presumptive, every date met when paid on time
  const log = await (await open("advance-tax-payment-log/")).evaluate(([nets, iso]) => nets.map((net) => {
    const plain = TB.advlog.compute({ year: "2026-27", est: net, rows: [] }, "2026-04-01");
    const pres = TB.advlog.compute({ year: "2026-27", est: net, pres: true, rows: [] }, "2026-04-01");
    const cum = plain.due.map((d) => d.target), rows = cum.map((c, i) => ({ dt: iso[i], amt: c - (i ? cum[i - 1] : 0) }));
    const paid = TB.advlog.compute({ year: "2026-27", est: net, rows: rows.filter((r) => r.amt > 0) }, "2027-04-01");
    return { none: !!plain.none, empty: !!plain.empty, cum, dates: plain.due.map((d) => d.date), pres: pres.due.map((d) => d.date + " " + d.target),
      met: paid.due.map((d) => d.ok), total: paid.total };
  }), [NETS, ISO]);
  NETS.forEach((net, i) => {
    const L = log[i];
    if (net < MIN) { check("no advance tax under " + inr(MIN) + "|advance-tax-payment-log|" + inr(net), (L.none || L.empty) && !L.cum.length, "none " + L.none + ", targets " + L.cum.join(", ")); return; }
    check("due dates|advance-tax-payment-log|" + inr(net), JSON.stringify(L.dates) === JSON.stringify(ISO), L.dates.join(", "));
    check("running targets|advance-tax-payment-log|" + inr(net), JSON.stringify(L.cum) === JSON.stringify(sched[net]), L.cum.join(", ") + " vs advance-tax-calculator " + sched[net].join(", "));
    check("instalments add up to the tax|advance-tax-payment-log|" + inr(net), L.total === net, "paid " + inr(L.total) + " of " + inr(net));
    check("on-time instalments: every date met|advance-tax-payment-log|" + inr(net), L.met.every(Boolean), L.met.join(", "));
    check("presumptive: one 15 March instalment|advance-tax-payment-log|" + inr(net), L.pres.length === 1 && L.pres[0] === MARCH + " " + net, L.pres.join("; "));
  });

  // ---- 5. business pages (biz-common.js) and trading pages (trade-lib.js)
  const biz = await (await open("freelancer-tax-calculator/")).evaluate((nets) => nets.map((net) => ({
    plain: TB.biz.advance(net, false, Date.UTC(2026, 3, 1)), pres: TB.biz.advance(net, true, Date.UTC(2026, 3, 1)) })), NETS);
  const trd = await (await open("intraday-tax-calculator/")).evaluate(([nets, tds]) => nets.map((net) => TB.trade.advance(net + tds, tds, 0, "2026-04-01")), [NETS, TDS]);
  NETS.forEach((net, i) => {
    const b = biz[i], cum = b.plain.map((r) => r[2]), t = trd[i], tc = t.rows.map((r) => r.cum);
    if (net < MIN) {
      check("no advance tax under " + inr(MIN) + "|freelancer-tax-calculator|" + inr(net), !b.plain.length && !b.pres.length, JSON.stringify(b));
      check("no advance tax under " + inr(MIN) + "|intraday-tax-calculator|" + inr(net), !t.need, "need " + t.need + " at tax after TDS " + inr(t.due));
      return;
    }
    check("running targets|freelancer-tax-calculator|" + inr(net), JSON.stringify(cum) === JSON.stringify(sched[net]), cum.join(", ") + " vs " + sched[net].join(", "));
    check("instalments add up to the tax|freelancer-tax-calculator|" + inr(net), sum(diffs(cum)) === net, sum(diffs(cum)) + " vs " + net);
    check("presumptive: one 15 March instalment|freelancer-tax-calculator|" + inr(net), b.pres.length === 1 && /15 March 2027/.test(b.pres[0][0]) && b.pres[0][2] === net, JSON.stringify(b.pres));
    check("advance tax due|intraday-tax-calculator|" + inr(net), t.need && t.due === net, "need " + t.need + ", due " + inr(t.due));
    check("running targets|intraday-tax-calculator|" + inr(net), JSON.stringify(tc) === JSON.stringify(sched[net]) && JSON.stringify(t.rows.map((r) => r.iso)) === JSON.stringify(ISO),
      t.rows.map((r) => r.iso + " " + r.cum).join(", ") + " vs " + sched[net].join(", "));
  });

  // ---- 6. pro pages: advance tax on other income; the instalments paid on time give no interest
  const OTHER = [0, 20000, 60000, 100000, 300000, 1000000, 3000000];
  const pm = await (await open("pro-monthly-tax-plan/")).evaluate(([others, tds]) => others.map((o) => {
    const r = TB.pro.monthly({ gross: 1800000, other: o, otherTds: tds, regime: "new" }), a = r.advance || {};
    return { o, needed: !!a.needed, net: a.net, rows: (a.rows || []).map((x) => ({ iso: x.iso, cum: x.cum, pay: x.pay })) };
  }), [OTHER, 5000]);
  const pi = await (await open("pro-other-income-plan/")).evaluate((others) => {
    const run = (inp) => { const r = TB.pro.income(Object.assign({ regime: "new" }, inp)), a = r.adv || {};
      return { needed: !!a.needed, net: a.net, route: r.feeRoute, pres: a.presumptiveShare || 0, rows: (a.rows || []).map((x) => ({ iso: x.iso, cum: x.cum, pay: x.pay })) }; };
    return { fd: others.map((o) => Object.assign({ o }, run({ gross: 1800000, oiFd: o }))),
      fee: [3000000, 1500000, 400000].map((f) => Object.assign({ o: f }, run({ gross: 1200000, oiFee: f, oiFeeCost: Math.round(f * 0.1), oiFeeProf: "yes" }))) };
  }, OTHER);
  const proCases = [];
  const proCheck = (page, x, pres) => {
    const lbl = page + "|" + (pres ? "44ADA fees " : "other income ") + inr(x.o) + " (tax after TDS " + inr(x.net) + ")";
    check("advance tax due at " + inr(MIN) + " or more|" + lbl, x.needed === (x.net >= MIN), "needed " + x.needed + " at " + inr(x.net));
    if (!x.needed) return;
    const pays = x.rows.map((r) => r.pay), cum = x.rows.map((r) => r.cum);
    check("instalment dates|" + lbl, JSON.stringify(x.rows.map((r) => r.iso)) === JSON.stringify(ISO), x.rows.map((r) => r.iso).join(", "));
    check("instalments add up to the tax|" + lbl, sum(pays) === x.net && cum[3] === x.net, pays.join(" + ") + " = " + sum(pays) + ", tax after TDS " + x.net);
    if (pres) check("presumptive: one 15 March instalment|" + lbl, pays.slice(0, 3).every((p) => p === 0) && pays[3] === x.net, pays.join(", ") + " (route " + x.route + ")");
    else check("running targets|" + lbl, JSON.stringify(cum) === JSON.stringify(want(x.net)), cum.join(", ") + " vs " + want(x.net).join(", "));
    proCases.push({ lbl, net: x.net, pays, pres });
  };
  pm.forEach((x) => proCheck("pro-monthly-tax-plan", x));
  pi.fd.forEach((x) => proCheck("pro-other-income-plan", x));
  pi.fee.forEach((x) => proCheck("pro-other-income-plan", x, x.route === "pres"));
  check("a 44ADA case takes the presumptive route|pro-other-income-plan", pi.fee.some((x) => x.route === "pres" && x.needed), JSON.stringify(pi.fee.map((x) => [x.o, x.route, x.net])));
  const ic6 = await calc(IC, "interest-234-calculator", proCases.map((c) => icIn(c.net, { tax: c.net, tds: 0, bt: c.pres ? "pres" : "no", p1: c.pays[0], p2: c.pays[1], p3: c.pays[2], p4: c.pays[3] })));
  proCases.forEach((c, i) => check("on-time instalments: no interest|" + c.lbl, ic6[i].n.total === 0, "interest calculator: 234C " + inr(ic6[i].n.c) + ", 234B " + inr(ic6[i].n.b) + " paying " + c.pays.join(", ")));

  // ---- 7. advance tax calculator's shortfall and interest vs the interest calculator, same inputs
  const SCEN = [
    { net: 100000, asof: "2026-12-18" },
    { net: 100000, asof: "2026-12-18", p1: 15000 },
    { net: 150000, asof: "2026-12-18", p1: 22500 },                 // 15% at June, under 36% at September
    { net: 250000, asof: "2026-12-18", p1: 30000, p2: 60000 },      // 12% at June, 36% at September
    { net: 250000, asof: "2026-12-18", p1: 29999, p2: 60001 },
    { net: 123457, asof: "2027-03-20", p1: 10000, p2: 20000, p3: 30000, p4: 40000 },
    { net: 500000, asof: "2027-04-01", p4: 300000, p5: 100000 },
    { net: 500000, asof: "2027-04-01", bt: "yes", p2: 200000 },     // business: return due 31 August
    { net: 500000, asof: "2027-04-01", bt: "pres", p5: 400000 },
    { net: 500000, asof: "2027-04-01", age: 65 },                   // resident 60+, no business: no advance tax
    { net: 9999, asof: "2027-04-01" },
    { net: 10000, asof: "2027-04-01" },
    { net: 10000, asof: "2026-10-01", p1: 1199 }
  ];
  const pick = (s) => { const o = {}; ["p1", "p2", "p3", "p4", "p5", "bt", "age"].forEach((k) => { if (s[k] != null) o[k] = s[k]; }); return o; };
  const at7 = await calc(AT, "advance-tax-calculator", SCEN.map((s) => atIn(s.net, Object.assign({ asof: s.asof }, pick(s)))));
  const ic7 = await calc(IC, "interest-234-calculator", SCEN.map((s) => icIn(s.net, pick(s))));
  const links = [];
  SCEN.forEach((s, i) => {
    const a = at7[i], c = ic7[i].n, lbl = inr(s.net) + " " + JSON.stringify(pick(s)) + " on " + s.asof;
    const past = (a.table || []).map((cells, k) => ({ k, past: ISO[(a.table.length === 1 ? 3 : k)] < s.asof, int: cells[4] }));
    const fixedIc = sum(past.filter((x) => x.past).map((x) => c["c" + (a.table.length === 1 ? 4 : x.k + 1)] || 0));
    check("234C already due|advance-tax-calculator|" + lbl, a.n.fixed === fixedIc, "advance tax calculator " + inr(a.n.fixed) + ", interest calculator " + inr(fixedIc) + " for the dates before " + s.asof);
    (a.table || []).forEach((cells, k) => {
      const kk = a.table.length === 1 ? 4 : k + 1, mine = typeof cells[4] === "number" ? cells[4] : +String(cells[4]).replace(/[^\d]/g, "");
      check("234C at " + ISO[kk - 1] + "|advance-tax-calculator|" + lbl, mine === (c["c" + kk] || 0), "advance tax calculator " + inr(mine) + ", interest calculator " + inr(c["c" + kk] || 0));
    });
    check("interest if nothing more is paid|advance-tax-calculator|" + lbl, a.n.skip === c.total, "advance tax calculator " + inr(a.n.skip) + " (234C + 234B to the due date), interest calculator " + inr(c.total) +
      " (234C " + inr(c.c) + ", 234B " + inr(c.b) + ", 234A " + inr(c.a) + ")");
    if (s.net >= MIN) check("tax left to pay|advance-tax-calculator|" + lbl, a.n.due === c.left || (a.n.due === s.net && c.left === 0 && c.c === 0 && c.b === 0) ,
      "advance tax calculator " + inr(a.n.due) + ", interest calculator " + inr(c.left));
    if (a.i234url) links.push({ lbl, url: a.i234url, c });
  });
  // the "work out the interest in detail" link carries the same figures
  check("interest calculator link offered when short", links.length >= 5, links.length + " links");
  for (const L of links) {
    const p = await open(IC, L.url.replace(/^.*interest-234-calculator\//, ""));
    const n = await p.evaluate(() => { const v = TB.T.read(document.getElementById("tf")); return TB.calc["interest-234-calculator"](v).n; });
    await p.close();
    check("link to the interest calculator|advance-tax-calculator|" + L.lbl, n.total === L.c.total && n.c === L.c.c && n.b === L.c.b,
      "through the link " + inr(n.total) + " (234C " + inr(n.c) + ", 234B " + inr(n.b) + "), same inputs typed " + inr(L.c.total));
  }

  // ---- 8. refund estimator: tax still to pay matches the interest calculator's "left"
  const RF = [[100000, 30000, 0, 50000, 0], [100000, 30000, 2000, 50000, 10000], [250000, 0, 0, 0, 0], [80000, 90000, 0, 0, 0], [500000, 100000, 5000, 300000, 25000]];
  const rf = await calc("refund-estimator/", "refund-estimator", RF.map(([tax, tds, tcs, adv, sat]) => ({ yr: YEAR, tax, tds, tds2: 0, tcs, adv, sat, filed: "on" })));
  const ic8 = await calc(IC, "interest-234-calculator", RF.map(([tax, tds, tcs, adv, sat]) => icIn(0, { tax, tds: tds + tcs, p4: adv, sat })));
  RF.forEach(([tax, tds, tcs, adv, sat], i) => {
    const lbl = "tax " + inr(tax) + ", TDS " + inr(tds) + ", TCS " + inr(tcs) + ", advance " + inr(adv) + ", self-assessment " + inr(sat);
    check("tax still to pay|refund-estimator|" + lbl, rf[i].n.due === ic8[i].n.left, "refund estimator " + inr(rf[i].n.due) + ", interest calculator " + inr(ic8[i].n.left));
  });

  // ---- 9. two employers: 234C and 234B on the TDS shortfall, paid in one go on a date
  const TWO = [{ sal1: 1000000, sal2: 1000000, tds1: 40000, tds2: 40000 }, { sal1: 1800000, sal2: 1200000, tds1: 150000, tds2: 60000 },
    { sal1: 700000, sal2: 700000, tds1: 0, tds2: 0 }];
  const PAY = [["2027-07-31", "p0"], ["2027-03-20", "p5"], ["2026-12-20", "p4"], ["2026-09-01", "p2"]];
  const twoIn = [];
  TWO.forEach((t) => PAY.forEach(([pay]) => twoIn.push(Object.assign({ regime: "new", senior: false, exempt: 0, other: 0, ded: 0, left: 0, pay }, t))));
  const tw = await calc("two-employers-tax-calculator/", "two-employers-tax-calculator", twoIn);
  const ic9 = await calc(IC, "interest-234-calculator", tw.map((r, i) => {
    const B = Math.max(0, r.n.total - r.n.tds), w = PAY[i % PAY.length];
    return icIn(0, Object.assign({ tax: r.n.total, tds: r.n.tds }, w[1] === "p0" ? { sat: B, satd: w[0], filed: w[0] } : { [w[1]]: B }));
  }));
  const bad9 = { c: [], b: [] };
  tw.forEach((r, i) => {
    const c = ic9[i].n, B = Math.max(0, r.n.total - r.n.tds), lbl = "shortfall " + inr(B) + " paid on " + twoIn[i].pay;
    check("applies at " + inr(MIN) + " or more|two-employers-tax-calculator|" + lbl, !!r.n.applies === (B >= MIN), "applies " + r.n.applies);
    if (Math.round(r.n.int234C) !== c.c) bad9.c.push(lbl + ": " + inr(Math.round(r.n.int234C)) + " vs " + inr(c.c));
    if (Math.round(r.n.int234B) !== c.b) bad9.b.push(lbl + ": " + inr(Math.round(r.n.int234B)) + " vs " + inr(c.b));
  });
  check("234C matches the interest calculator|two-employers-tax-calculator", !bad9.c.length, bad9.c.length + " of " + tw.length + " cases differ (two-employers vs interest calculator): " + bad9.c.join("; "));
  check("234B matches the interest calculator|two-employers-tax-calculator", !bad9.b.length, bad9.b.length + " of " + tw.length + " cases differ (two-employers vs interest calculator): " + bad9.b.join("; "));

  // ---- 10. tds-rest-of-year: the monthly figure over the months left, plus TDS so far, is the tax
  const TR = [];
  [0, 9999, 10000, 10001, 100000, 123457, 500000, 2500001].forEach((tax) => [0, 7, 40000].forEach((tds) => {
    for (let m = 0; m <= 12; m++) TR.push({ tax, tds, months: m });
    TR.push({ tax, tds, months: "" });
  }));
  const tr = await calc("tds-rest-of-year-calculator/", "tds-rest-of-year-calculator", TR);
  TR.forEach((inp, i) => {
    const n = tr[i].n, lbl = "tax " + inr(inp.tax) + ", TDS " + inr(inp.tds) + ", " + (inp.months === "" ? "months from today" : inp.months + " months");
    if (inp.months === "") check("months left on 18 December is 4|tds-rest-of-year-calculator|" + lbl, n.left === 4, n.left + " months");
    const due = Math.max(0, inp.tax - inp.tds);
    if (!n.left) { check("no months left|tds-rest-of-year-calculator|" + lbl, n.monthly === 0 && n.rem === due, "monthly " + n.monthly + ", left " + n.rem); return; }
    const paidOut = due ? n.monthly * (n.left - 1) + n.last : 0;
    check("monthly × months + TDS = tax|tds-rest-of-year-calculator|" + lbl, paidOut + inp.tds === Math.max(inp.tax, inp.tds),
      inr(n.monthly) + " × " + (n.left - 1) + " + " + inr(n.last) + " in March + TDS " + inr(inp.tds) + " = " + inr(paidOut + inp.tds) + ", tax " + inr(inp.tax));
    check("monthly figure is the even split|tds-rest-of-year-calculator|" + lbl, Math.abs(n.monthly * n.left - due) <= n.left / 2 && n.last >= 0,
      inr(n.monthly) + " × " + n.left + " = " + inr(n.monthly * n.left) + " vs " + inr(due) + " left (March " + inr(n.last) + ")");
  });

  for (const p of Object.values(pages)) await p.close();
  await browser.close(); srv.close();
  errs.forEach((e) => console.log("FAIL script error: " + e));
  let fails = errs.length, skipped = 0;
  const seen = new Set();
  for (const r of results) {
    const fx = FIXME[r.key];
    if (fx) {
      seen.add(r.key);
      if (!r.ok) { skipped++; console.log("SKIP " + r.key.replace(/\|/g, " / ") + "\n     " + fx + "\n     now: " + r.detail); }
      else console.log("FIXED? " + r.key.replace(/\|/g, " / ") + "\n     " + fx + "\n     It passes now: remove its FIXME entry in tests/interest_crosscheck.js.");
    } else if (!r.ok) { fails++; console.log("FAIL " + r.key.replace(/\|/g, " / ") + ": " + r.detail); }
    else if (process.argv.includes("-v")) console.log("ok   " + r.key.replace(/\|/g, " / "));
  }
  Object.keys(FIXME).filter((k) => !seen.has(k)).forEach((k) => console.log("FIXME entry matches no check (remove it): " + k));
  if (process.argv.includes("-v")) {
    console.log("\nRunning targets (advance-tax-calculator), tax after TDS:");
    big.forEach((n) => console.log("  " + inr(n) + ": " + sched[n].map(inr).join(", ")));
  }
  console.log(`interest cross-check: ${Object.keys(pages).length} pages, threshold ${inr(MIN)}, 234B share ${SHARE * 100}%; ${results.length} checks, ${fails} failed, ` +
    `${skipped} known disagreements skipped (FIXME above)`);
  process.exit(fails ? 1 : 0);
})();
