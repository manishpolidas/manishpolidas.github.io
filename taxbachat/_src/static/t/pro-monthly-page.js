/* Month-by-month salary tax plan: the page. The engine is TB.pro.monthly in pro-monthly.js. The shared plan sits in localStorage "tb-pro";
   this page's result is saved to "tb-pro-monthly" for the full report. */
(function () {
  var T = TB.T, M = T.money, esc = TB.esc || function (s) { return String(s); };
  var NUM = ["basic", "hra", "rent", "age", "epf", "enps", "lta", "bonus", "c80", "nps1b", "d80self", "d80par", "homeInt", "homePrin", "monthsPaid"];
  var DEF = { city: "metro", regime: "best" };   // a choice left on its default is not saved

  var P = TB.pro;
  var LINK = location.search.length > 1;   // opened from a shared link: its values win this visit and nothing is saved until you edit
  function readShared() { return P.store.read(); }
  var loc = function (n) { return (+n).toLocaleString("en-IN"); };

  // Every field comes from the current "tb-pro", so a CTC changed on step 1 reaches this page. With a CTC, pay is worked out from it
  // (the gross box is left blank and shows it as its placeholder); the framework's own saved copy of a field never outranks tb-pro.
  function prefill(ctx) {
    var strip = document.getElementById("pro-strip");
    if (strip) strip.innerHTML = TB.pro.stripHtml("pro-monthly-tax-plan");
    if (LINK) { var go = function (e) { if (e.isTrusted) LINK = false; }; ctx.form.addEventListener("input", go, true); ctx.form.addEventListener("click", go, true); return; }
    var s = readShared(), changed = false, form = ctx.form, hasCtc = +s.ctc > 0;
    var setNum = function (id, n) {
      var el = document.getElementById(id);
      if (!el) return;
      var want = n > 0 ? (el.hasAttribute("data-dec") ? String(n) : loc(n)) : "";
      if (n > 0 ? el.value !== want : hasCtc && id !== "monthsPaid" && el.value.trim()) { el.value = want; changed = true; }
    };
    var gel = document.getElementById("gross");
    if (gel) {
      if (hasCtc) {
        var f = P.fill(s, TB.year());
        if (gel.value.trim()) { gel.value = ""; changed = true; }
        gel.placeholder = loc(f.gross);
        gel.setAttribute("data-from-ctc", "1");
      } else if (+s.gross > 0 && !gel.value.trim()) { gel.value = loc(s.gross); changed = true; }
    }
    NUM.forEach(function (k) { setNum(k, +s[k]); });
    ["city", "regime"].forEach(function (k) {
      var b = null;   // match by comparing, never by building a selector from a saved value
      [].forEach.call(form.querySelectorAll('[data-seg="' + k + '"] [data-v]'), function (x) { if (typeof s[k] === "string" && x.getAttribute("data-v") === s[k]) b = x; });
      if (b && b.getAttribute("aria-pressed") !== "true") { b.click(); changed = true; }
    });
    var c = document.getElementById("parSenior");
    if (c && (s.parSenior === true || hasCtc) && c.checked !== (s.parSenior === true)) { c.checked = s.parSenior === true; changed = true; }
    if (changed) ctx.update();
  }

  function table(r, c) {
    var rows = r.rows.map(function (x) {
      if (!x.joined) return { cls: "mu", cells: [x.label, "Before you joined", "", "", "", x.cum, ""] };
      var cells = [x.label, x.gross, x.pf, x.tds, x.inhand, x.cum, x.how + (x.declare ? ". " + x.declare : "")];
      return x.bonus || x.declare ? { cls: "hi", cells: cells } : cells;
    });
    var g = 0, p = 0, t = 0, h = 0;
    r.rows.forEach(function (x) { g += x.gross; p += x.pf; t += x.tds; h += x.inhand; });
    return { head: ["Month", "Gross pay", "PF and NPS", "TDS", "In hand", "TDS so far", "How the TDS is worked out"], rows: rows, foot: ["Year", g, p, t, h, t, ""] };
  }

  function investHtml(r) {
    if (!r.invest.length) return "<p>No room left under the limits we can see: 80C, 80CCD(1B) and 80D are filled on these figures.</p>";
    var th = r.invest.map(function (x) {
      return [x.name, x.room, x.monthly || "", x.saving, x.cite + ". " + x.risk];
    });
    return T.table({ head: ["Where", "Room left", "Monthly to 31 March", "Tax saved", "Limit and conditions"], rows: th }) +
      (r.regime === "new" ? '<p class="mu">You are in the new regime, so 80C, 80CCD(1B) and 80D save nothing. Employer NPS works in both. Switch the regime above to see the old-regime figures.</p>' : "");
  }

  function sipHtml(r) {
    if (!r.sip.applies) return "<p>In the new regime almost nothing is declared (only employer NPS), so there is no difference between investing monthly and in one lump sum.</p>";
    var rows = r.sip.rows.map(function (x) { return [x.label, x.sip, x.lump, x.extra]; });
    return "<p>Two ways to reach the same limits. <b>Declare in April and invest monthly:</b> payroll cuts TDS from the first month. <b>Invest one lump sum in March and show proofs in January:</b> payroll cannot count what is not yet declared, so you pay more TDS through the year and get it back in the last months, or as a refund. The tax for the year is the same; only when you pay it moves. Peak extra TDS carried by the lump-sum route: <b>" + M(r.sip.peakExtra) + "</b>" + (r.sip.peakMonth ? " (after " + r.sip.peakMonth + ")" : "") + ".</p>" +
      T.table({ head: ["Month", "TDS, monthly route", "TDS, lump-sum route", "Extra TDS so far"], rows: rows });
  }

  function advHtml(r) {
    var a = r.advance;
    if (!a.rows.length) return a.reason ? "<p>" + esc(a.reason) + "</p>" : "<p>No other income entered. Payroll’s TDS covers your salary; if you have interest, rent or freelance income, add it above to see if advance tax is due.</p>";
    var rows = a.rows.map(function (x) { return [x.iso, Math.round(x.pct * 100) + "%", x.cum, x.pay, x.daysLeft >= 0 ? x.daysLeft + " days" : "Past"]; });
    return "<p>Your other income adds about " + M(a.extra) + " of tax; after TDS on it, " + M(a.net) + " is due as advance tax in four instalments (15%, 45%, 75% and 100% in all). Interest under section 234C (now 425) is charged on a short instalment.</p>" +
      T.table({ head: ["Due", "In all by then", "Cumulative", "Pay now", "Time left"], rows: rows });
  }

  function datesHtml(r) {
    var items = r.events.map(function (e) {
      var d = e.days;
      return "<li><b>" + esc(e.iso) + "</b> " + esc(e.name) + ' <span class="mu">(' + (d > 0 ? "in " + d + " day" + (d > 1 ? "s" : "") : d === 0 ? "today" : "past") + ")</span></li>";
    }).join("");
    return "<ul class=\"pd-dl\">" + items + "</ul>" +
      '<p><button class="btn ghost" type="button" data-pro-ics>Add these dates to my calendar</button></p>';
  }

  function calc(v) {
    var g = v._given || {}, sh = readShared(), pick = function (k) { return g[k] ? v[k] : ""; };
    var input = { ctc: sh.ctc, epfEr: sh.epfEr, gratuity: sh.gratuity, gross: pick("gross"), bonus: v.bonus, bmonth: +v.bmonth || 12, bonusKnown: !!v.bknown, declMonth: +v.declMonth || 1,
      basic: pick("basic"), hra: pick("hra"), rent: v.rent, city: v.city, age: v.age, regime: v.regime, epf: pick("epf"), enps: v.enps, lta: v.lta, food: +sh.ctc > 0 ? sh.food : "", phone: +sh.ctc > 0 ? sh.phone : "", c80: v.c80, nps1b: v.nps1b,
      d80self: v.d80self, d80par: v.d80par, parSenior: !!v.parSenior, homeInt: v.homeInt, homePrin: v.homePrin, other: v.other, otherTds: v.otherTds, monthsPaid: v.monthsPaid,
      prevSalary: v.prevSalary, prevTds: v.prevTds };
    var r = TB.pro.monthly(input);
    if (r.empty) return { empty: true, emptySub: "Enter your yearly salary to see the 12 months, or do step 1 first and it is taken from your CTC." };
    // Save for the full report, and keep the shared plan in step with what this page collected. A pay figure is kept only when there is no CTC behind it.
    var ch = {};
    NUM.forEach(function (k) { ch[k] = g[k] ? v[k] : undefined; });
    ch.gross = !(+sh.ctc > 0) && g.gross ? v.gross : undefined;
    ["city", "regime"].forEach(function (k) { ch[k] = v[k] && (v[k] !== DEF[k] || k in sh) ? v[k] : undefined; });
    ch.parSenior = !!v.parSenior;
    if (!LINK) P.store.patch(ch);
    try { localStorage.setItem("tb-pro-monthly", JSON.stringify({ v: 1, at: r.at, year: r.year, saving: r.saving, regime: r.regime, headline: r.headline, actions: r.actions })); } catch (e) {}

    var first = r.rows.filter(function (x) { return x.joined; })[0], last = r.rows[11];
    var nextLine = r.next ? "Next date: <b>" + esc(r.next.name) + "</b>, " + esc(r.next.iso) + (r.next.days === 0 ? " (today)" : " (in " + r.next.days + " day" + (r.next.days === 1 ? "" : "s") + ")") + "." : "All the dates for this tax year are past.";
    var hint = "";
    if (r.over > 0) hint += "<b>Over-deducted:</b> payroll takes " + M(r.over) + " more than the year’s tax on these figures; it comes back as a refund when you file. ";
    if (r.regime === "old" && r.sip.peakExtra > 0) hint += "<b>Declare early:</b> declaring in April instead of January avoids up to " + M(r.sip.peakExtra) + " of extra TDS. ";
    if (r.bonusMoved) hint += "<b>Bonus month moved:</b> you set the bonus before the month you joined, so it is counted in your joining month. ";
    if (+sh.ctc > 0 && !g.gross) hint += "<b>Pay is taken from your CTC on step 1</b> (CTC less employer PF, gratuity and bonus). Basic pay, HRA and your own PF you leave blank are filled the same way step 1 does. ";
    if (r.togo === 0) hint += "<b>No months left to invest this year:</b> anything paid after 31 March counts for the next tax year. ";
    return {
      verdict: "Tax for " + r.year + ": about <em>" + M(r.tax) + "</em>, " + M(r.totalTds) + " of it deducted from pay",
      sub: esc(r.headline) + " " + nextLine,
      cmp: [{ label: "TDS in " + first.label, value: first.tds, bar: 1 }, { label: "TDS in " + last.label, value: last.tds, bar: first.tds ? Math.min(1, last.tds / first.tds) : 0 }],
      table: table(r),
      rows: [["Regime used", r.regime === "old" ? "Old" : "New"], ["Tax for the year", r.tax], ["Old regime", r.taxOld], ["New regime", r.taxNew], ["Tax before any declaration", r.taxUndeclared], ["TDS over the year", r.totalTds]].map(function (x) { return x; }),
      html: "<h3>Investment calendar: what to put in, and when</h3>" + investHtml(r) +
        "<h3>Monthly SIP or one lump sum</h3>" + sipHtml(r) +
        "<h3>Advance tax</h3>" + advHtml(r) +
        "<h3>Key dates</h3><p>Declaration in April, proofs in January and February, investments by 31 March, Form 16 in June, return by 31 July. Payroll dates differ; ask yours.</p>" + datesHtml(r),
      hint: hint,
      work: r.work,
      notes: ["Information, not advice. Your employer’s payroll may round, treat a bonus differently or work out HRA month by month; its figures win.",
        "Salary only plus the other income you enter. Form 16 and your AIS carry the final figures.",
        "Limits are the site’s figures for the year shown (80C, 80CCD(1B), 80D, employer NPS); see the sources below."],
      n: { tax: r.tax, taxOld: r.taxOld, taxNew: r.taxNew, totalTds: r.totalTds, saving: r.saving, over: r.over, tdsFirst: first.tds, tdsLast: last.tds,
        regimeOld: r.regime === "old" ? 1 : 0, peakExtra: r.sip.peakExtra, advNeeded: r.advance.needed ? 1 : 0, advNet: r.advance.net },
      csv: [["Month", "Gross pay", "PF and NPS", "TDS", "In hand", "TDS so far"]].concat(r.rows.map(function (x) { return [x.label, x.gross, x.pf, x.tds, x.inhand, x.cum]; })),
      share: "I planned my salary tax month by month for the tax year.",
      ics: r.events
    };
  }

  TB.tool({
    calc: calc,
    reset: function () { P.store.clearStep(NUM.concat(["gross", "city", "regime", "parSenior"]), "monthly"); },
    init: function (ctx) {
      prefill(ctx);
      document.addEventListener("click", function (e) {
        var b = e.target.closest && e.target.closest("[data-pro-ics]");
        if (b && ctx.last && ctx.last.ics) TB.ics(ctx.last.ics, "salary-tax-plan.ics");
      });
    }
  });
})();
