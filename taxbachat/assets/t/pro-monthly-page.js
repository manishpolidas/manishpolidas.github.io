/* Month-by-month salary tax plan: the page. The engine is TB.pro.monthly in pro-monthly.js. The shared plan sits in localStorage "tb-pro";
   this page's result is saved to "tb-pro-monthly" for the full report. */
(function () {
  var T = TB.T, M = T.money, esc = TB.esc || function (s) { return String(s); };
  var NUM = ["basic", "hra", "rent", "age", "epf", "enps", "lta", "bonus", "c80", "nps1b", "d80self", "d80par", "homeInt", "homePrin", "monthsLeft"];

  function readShared() { try { var o = JSON.parse(localStorage.getItem("tb-pro") || "{}"); return o && typeof o === "object" && !Array.isArray(o) ? o : {}; } catch (e) { return {}; } }
  function writeShared(o) {
    var cur = readShared();
    Object.keys(o).forEach(function (k) { cur[k] = o[k]; });
    try { localStorage.setItem("tb-pro", JSON.stringify(cur)); } catch (e) {}
  }

  // Pay a year from the shared plan: the pay parts when the salary page filled them, else the CTC less what never reaches you.
  function grossFrom(s) {
    var n = function (k) { return +s[k] > 0 ? +s[k] : 0; };
    var parts = n("basic") + n("hra") + n("special") + n("lta") + n("food") + n("phone") + n("car");
    if (parts) return Math.round(parts + n("enps"));
    if (n("ctc")) return Math.max(0, Math.round(n("ctc") - n("epfEr") - n("gratuity") - n("bonus")));
    return 0;
  }

  function prefill(ctx) {
    var strip = document.getElementById("pro-strip");
    if (strip) strip.innerHTML = TB.pro.stripHtml("pro-monthly-tax-plan");
    var s = readShared(), changed = false, form = ctx.form;
    var setNum = function (id, n) {
      var el = document.getElementById(id);
      if (!el || !(n > 0) || el.value.trim()) return;
      el.value = el.hasAttribute("data-dec") ? String(n) : (+n).toLocaleString("en-IN");
      changed = true;
    };
    setNum("gross", s.gross || grossFrom(s));
    NUM.forEach(function (k) { setNum(k, +s[k]); });
    ["city", "regime"].forEach(function (k) {
      var b = s[k] && form.querySelector('[data-seg="' + k + '"] [data-v="' + s[k] + '"]');
      if (b && b.getAttribute("aria-pressed") !== "true") { b.click(); changed = true; }
    });
    if (s.parSenior === true) { var c = document.getElementById("parSenior"); if (c && !c.checked) { c.checked = true; changed = true; } }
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
    var g = v._given || {};
    var input = { gross: v.gross, bonus: v.bonus, bmonth: +v.bmonth || 12, bonusKnown: !!v.bknown, declMonth: +v.declMonth || 1, basic: v.basic, hra: v.hra, rent: v.rent,
      city: v.city, age: v.age, regime: v.regime, epf: v.epf, enps: v.enps, lta: v.lta, c80: v.c80, nps1b: v.nps1b, d80self: v.d80self, d80par: v.d80par,
      parSenior: !!v.parSenior, homeInt: v.homeInt, homePrin: v.homePrin, other: v.other, otherTds: v.otherTds, monthsLeft: v.monthsLeft,
      prevSalary: v.prevSalary, prevTds: v.prevTds };
    var r = TB.pro.monthly(input);
    if (r.empty) return { empty: true, emptySub: "Enter your yearly salary to see the 12 months." };
    // Save for the full report, and keep the shared plan in step with what this page collected.
    var shared = { gross: v.gross };
    NUM.forEach(function (k) { if (g[k]) shared[k] = v[k]; });
    if (g.regime !== false && v.regime) shared.regime = v.regime;
    shared.city = v.city; shared.parSenior = !!v.parSenior;
    writeShared(shared);
    try { localStorage.setItem("tb-pro-monthly", JSON.stringify({ v: 1, at: r.at, year: r.year, saving: r.saving, headline: r.headline, actions: r.actions })); } catch (e) {}

    var first = r.rows.filter(function (x) { return x.joined; })[0], last = r.rows[11];
    var nextLine = r.next ? "Next date: <b>" + esc(r.next.name) + "</b>, " + esc(r.next.iso) + (r.next.days === 0 ? " (today)" : " (in " + r.next.days + " day" + (r.next.days === 1 ? "" : "s") + ")") + "." : "All the dates for this tax year are past.";
    var hint = "";
    if (r.over > 0) hint += "<b>Over-deducted:</b> payroll takes " + M(r.over) + " more than the year’s tax on these figures; it comes back as a refund when you file. ";
    if (r.regime === "old" && r.sip.peakExtra > 0) hint += "<b>Declare early:</b> declaring in April instead of January avoids up to " + M(r.sip.peakExtra) + " of extra TDS. ";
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
    init: function (ctx) {
      prefill(ctx);
      document.addEventListener("click", function (e) {
        var b = e.target.closest && e.target.closest("[data-pro-ics]");
        if (b && ctx.last && ctx.last.ics) TB.ics(ctx.last.ics, "salary-tax-plan.ics");
      });
    }
  });
})();
