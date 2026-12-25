/* Retirement and long-term tax plan: the form, the report, and the link with the other planning pages (localStorage "tb-pro" in,
   "tb-pro-retire" out). The sums are in pro-retire.js (TB.pro.retire). */
(function () {
  var T = TB.T, M = T.money, R = Math.round, F = TB.pro.retire, P = TB.pro;
  var SHARED = ["ctc", "basic", "hra", "epfEr", "enps", "gratuity", "epf", "rent", "city", "age", "regime", "d80self", "d80par", "parSenior", "c80", "nps1b",
    "homeInt", "homePrin", "payRise", "retAge", "retGov", "retSuper", "retPpf", "retEpfBal", "retNpsBal", "retPpfBal", "retRateEpf", "retRateNps", "retRatePpf", "retRateAnn",
    "retInfl", "retAnnuity", "retService", "retGrat", "retLeaveDays", "retPension", "retCommuteLump", "retCommutePct"];
  var OWN = SHARED.filter(function (k) { return /^ret/.test(k); });
  var DEF = { city: "metro", regime: "best", retGov: "private" };   // a choice left on its default is not saved, so opening the page stores nothing
  var LINK = location.search.length > 1;   // opened from a shared link: its values win this visit and nothing is saved until you edit
  var li = function (a) { return "<li>" + a + "</li>"; };

  function setField(form, k, val) {
    var el = form.querySelector("#" + k), sg = form.querySelector("[data-seg=\"" + k + "\"]");
    if (el && el.type === "checkbox") el.checked = !!val;
    else if (el) el.value = typeof val === "number" && !el.hasAttribute("data-dec") ? val.toLocaleString("en-IN") : val;
    else if (sg) [].forEach.call(sg.querySelectorAll("button"), function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-v") === String(val) ? "true" : "false"); });
  }
  function prefill(form) {
    if (LINK) return;
    var s = P.store.read();
    SHARED.forEach(function (k) { if (s[k] !== undefined && s[k] !== null && s[k] !== "") setField(form, k, s[k]); });
  }
  function save(v, r) {
    if (LINK) return;
    try {
      var s = P.store.read(), ch = {};
      SHARED.forEach(function (k) {
        if (typeof v[k] === "boolean") ch[k] = v[k];
        else if (typeof v[k] === "string") ch[k] = v[k] === DEF[k] && !(k in s) ? "" : v[k];
        else ch[k] = v._given && v._given[k] ? v[k] : undefined;
      });
      if (+ch.ctc > 0) ch.gross = undefined;
      P.store.patch(ch);
      if (r && !r.empty) localStorage.setItem("tb-pro-retire", JSON.stringify({ v: 1, at: r.pro.at, year: r.pro.year, regime: r.pro.regime, saving: r.pro.saving, headline: r.pro.headline, actions: r.pro.actions.map(function (a) { return { id: a.id, title: a.title, rupees: a.rupees, by: a.by, docs: a.docs, how: a.how }; }) }));
    } catch (e) { /* storage full or off: the page still works */ }
  }

  TB.tool({
    reset: function () { P.store.clearStep(OWN, "retire"); },
    init: function (ctx) {
      prefill(ctx.form);
      var go = function (e) { if (e.isTrusted && LINK) { LINK = false; ctx.update(); } };
      ctx.form.addEventListener("input", go); ctx.form.addEventListener("change", go);
    },
    calc: function (v) {
      var inp = Object.assign({}, v), g = v._given || {};
      if (!LINK) P.withAllow(inp);   // LTA, meal card and phone from step 1 (TB.pro.allow reads them)
      ["basic", "hra", "epfEr", "epf"].forEach(function (k) { if (!g[k]) inp[k] = ""; });   // blank parts are filled from the CTC, as on step 1
      ["retAge", "retRateEpf", "retRateNps", "retRatePpf", "retRateAnn", "retInfl", "retAnnuity", "retGrat"].forEach(function (k) { if (!g[k]) inp[k] = ""; });
      var p = F(inp, TB.year ? TB.year() : "");
      if (p.empty) return { empty: true, emptySub: "Enter your age, and a retirement age above it, to start." };
      var o = p.inputs, x = p.exit, N = p.years, rg = function (k) { return k === "old" ? "old regime" : "new regime"; };

      var proj = T.table({ head: ["Year", "Age", "EPF and VPF in", "EPF and VPF at year end", "NPS in", "NPS at year end", "PPF in", "PPF at year end"],
        rows: p.rows.map(function (a) { return [a.year, a.age, a.epfContrib, a.epfClose, a.npsContrib, a.npsClose, a.ppfDep, a.ppfClose]; }).concat([{ cls: "hi", cells: ["At " + o.retAge, "", "", p.epfEnd, "", p.npsEnd, "", p.ppfEnd] }]) });
      var lead = "<h3>Projected corpus at " + o.retAge + "</h3><p>EPF and VPF <b>" + M(p.epfEnd) + "</b>, NPS <b>" + M(p.npsEnd) + "</b>, PPF <b>" + M(p.ppfEnd) + "</b>: together <b>" + M(p.total) +
        "</b>, about " + M(p.totalToday) + " in today’s money at " + o.infl + "% inflation. Returns assumed: EPF and VPF " + o.rEpf + "%, NPS " + o.rNps + "%, PPF " + o.rPpf + "% a year. These are your assumptions, not forecasts.</p>" + proj +
        "<p class=\"rt-n\">Each year: balance × (1 + return) plus the year’s contributions earning half a year of interest on average; PPF deposits are assumed to reach the account by 5 April. Pay, EPF and employer NPS grow " + o.payRise + "% a year.</p>";

      var way = "<h3>Tax on the way</h3><ul>" +
        li("<b>EPF and VPF interest.</b> Own contributions above " + M(p.epfLimit) + " a year earn taxable interest. " +
          (p.firstOver ? "Yours cross the limit from " + p.firstOver + "; over " + N + " years the taxable interest adds up to " + M(p.taxableInt) + (p.hasPay ? " and costs about " + M(p.intTax) + " in tax" : "") + "." : "Under the figures entered, your own contributions stay within the limit, so the interest stays tax-free.")) +
        li("<b>Employer cap.</b> Employer EPF, NPS and superannuation together stay within ₹7.5 lakh " + (p.firstErCap ? "until " + p.firstErCap + ", when they cross it; the excess is taxed as salary." : "in every year shown.")) +
        li("<b>NPS.</b> Contributions are locked in until exit. Employer NPS is deductible in both regimes within 14% (new) or 10% (old) of basic; your own extra ₹50,000 is old regime only.") + "</ul>";

      var exit = "<h3>At exit</h3>" + T.table({ head: ["Item", "Amount", "Tax-free", "Taxed as income"], rows: [
        ["NPS lump sum (" + (100 - x.nps.annPct) + "% cash)", x.nps.cash, x.nps.free, x.nps.taxableCash],
        ["NPS annuity (" + x.nps.annPct + "% of corpus buys a pension of about " + M(x.nps.pension) + " a year at " + o.rAnn + "%)", x.nps.annuity, "Taxed as pension, year by year", M(x.nps.pension) + " a year"],
        ["Gratuity (" + x.grat.service + " years counted" + (x.grat.service !== x.grat.completed ? ", a part year over six months counts as a full year" : "") + (x.grat.eligible ? "" : "; under 5 completed years: usually not payable") + ")", x.grat.received, x.grat.exempt, x.grat.taxable],
        ["Leave encashment (" + x.leave.days + " days)", x.leave.cash, x.leave.exempt, x.leave.taxable],
        ["Commuted pension lump sum" + (x.commute.lump && !o.gov ? (x.commute.pctAssumed ? " (share commuted not entered: 100% assumed, which gives the smallest tax-free part; enter your share for the exact figure)" : " (" + x.commute.pct + "% of the pension commuted)") : ""), x.commute.lump, x.commute.exempt, x.commute.taxable],
        ["EPF and VPF withdrawal", p.epfEnd, x.epf.taxFreeNow ? "Tax-free (5 years of service)" : "Check: under 5 years of service", x.epf.taxableAcct > 0 ? "Interest on the taxed account was taxed as it was earned" : 0]] }) +
        "<p>In a year whose only income is your pension (about " + M(x.tax.pensionIncome) + " a year), tax is about <b>" + M(x.tax.pension) + "</b> in the " + rg(x.tax.reg) + ". Taking the taxable exit amounts in that year adds about <b>" + M(x.tax.lumpExtra) +
        "</b>. If they fall in a year when you still draw salary, the tax is higher; spreading them over years can lower it.</p>" +
        "<p class=\"rt-n\">Gratuity formula uses your basic and DA at retirement of about " + M(p.basicLast) + " a year, " + M(R(p.basicLast / 12)) + " a month, and assumes the payment of gratuity law applies. The exempt limits are for your whole career: deduct any amount already exempted earlier. " +
        (o.gov ? "Government employee: gratuity, leave encashment and commuted pension are fully exempt." : "") + "</p>";

      var reg = "";
      if (p.regimeCareer) {
        var rc = p.regimeCareer, rows = rc.rows;
        var flipTxt = rc.flip ? "<b>Your cheaper regime changes in " + rc.flip.year + " (age " + rc.flip.age + ").</b> You start on the " + (rc.first === "old" ? "old" : "new") + " regime and it flips to the " + (rc.first === "old" ? "new" : "old") + " as pay grows and the fixed deductions cover less of it."
          : "<b>No change of regime over the career.</b> The " + (rc.first === "old" ? "old" : "new") + " regime stays cheaper each year with today’s claims.";
        var pick = rc.cumBest;
        reg = "<h3>Regime choice over your career</h3><p>" + flipTxt + " Total tax to retirement: new regime every year " + M(rc.cumNew) + ", old regime every year " + M(rc.cumOld) + ", the cheaper regime each year " + M(pick) +
          ". Staying on the old regime throughout costs " + M(rc.stayOldCost) + " more than choosing each year; staying on the new costs " + M(rc.stayNewCost) + " more.</p>" +
          T.table({ head: ["Year", "Age", "Pay", "New regime", "Old regime", "Cheaper", "Your old-regime claims"], rows: rows.map(function (a) { return [a.year, a.age, a.pay, a.taxNew, a.taxOld, a.best === "old" ? "Old" : "New", a.claims]; }) }) +
          "<p class=\"rt-n\">Deductions are fixed in rupees (80C ₹1.5 lakh, 80D, NPS ₹50,000, interest ₹2 lakh), and slabs are not raised in these years, so as pay grows they matter less. Later years assume today’s law.</p>";
      }

      var cmp = "";
      if (p.compare) {
        cmp = "<h3>Where the next rupee goes: ₹1,00,000 now</h3>" + T.table({ head: ["Route", "Room this year", "Tax cut now", "Grows to at " + N + " years", "After tax at exit", "Lock-in"],
          rows: p.compare.map(function (c) { return [c.name + " (" + c.rate + "% assumed)", c.room, c.cut, c.fv, c.after, c.lock]; }) }) +
          "<ul>" + p.compare.map(function (c) { return li("<b>" + c.name + ".</b> " + c.note + " Limit: " + c.limit + "."); }).join("") + "</ul>" +
          "<p class=\"rt-n\">Tax cut now counts only the part that fits in the room, in the regime you use. In the new regime only employer NPS cuts tax; VPF, PPF and your own NPS then compete on return, access and exit tax. After tax at exit for NPS takes the annuity share at about " + T.pct(R(p.compare.mpen * 100), 0) + " tax on pension.</p>";
      }

      var mv = p.actions.map(function (a) {
        return "<div class=\"rt-mv\"><h4>" + a.title + "</h4><p class=\"rt-s\">" + (a.rupees > 0 ? "Cuts about " + M(a.rupees) + " of tax this year" : "Keeps your tax down; no saving counted") + (a.by ? ". By " + a.by : "") + "</p><p>" + a.how + "</p>" +
          "<p><b>Keep:</b> " + a.docs.join("; ") + ".</p>" + (a.risk ? "<p class=\"rt-n\"><b>Watch:</b> " + a.risk + "</p>" : "") + "</div>";
      }).join("");
      if (!p.actions.length) mv = "<p>" + (p.hasPay ? "No retirement move lowers this year’s tax under the figures entered. Either the new regime is cheaper for you or the limits are used." : "Enter your pay package to see tax moves.") + "</p>";
      var sk = p.skipped.length ? "<p class=\"rt-n\">Left out because " + p.skipped.map(function (s) { return s.title; }).join("; ") + " would not lower your tax under these figures.</p>" : "";
      var moves = "<h3>Actions now, ranked by rupees</h3>" + mv + sk;

      var html = lead + way + exit + reg + cmp + moves + "<p class=\"rt-n\">Information, not advice. Returns are assumptions; later years assume today’s law. Nothing here is from the Income Tax Department.</p>";
      var work = [["Projection", "Balance × (1 + return) + contributions × (1 + return × 5.5 ÷ 12) each year", ""],
        ["EPF and VPF at " + o.retAge, N + " years at " + o.rEpf + "%", p.epfEnd], ["NPS at " + o.retAge, N + " years at " + o.rNps + "%", p.npsEnd], ["PPF at " + o.retAge, N + " years at " + o.rPpf + "%", p.ppfEnd],
        ["Total", "", p.total], ["Gratuity exempt", x.grat.service + " yrs: 15 ÷ 26 × " + M(R(p.basicLast / 12)) + " × years = " + M(x.grat.formula) + "; cap ₹20 lakh", x.grat.exempt],
        ["Leave exempt", "least of cash " + M(x.leave.cash) + ", ₹25 lakh, " + M(x.leave.tenMonths) + " (10 months), " + M(x.leave.entitle) + " (30 days a year)", x.leave.exempt],
        ["NPS tax-free", "60% of " + M(x.nps.corpus), R(0.6 * x.nps.corpus)]];
      if (p.base) work.push(["Tax now (" + rg(p.base.reg) + ")", "", p.base.total], ["Tax with the plan", "", p.planTax], ["Saved", "", p.saving]);
      var csv = [["Year", "Age", "EPF and VPF", "NPS", "PPF"]].concat(p.rows.map(function (a) { return [a.year, a.age, a.epfClose, a.npsClose, a.ppfClose]; }));
      var verdict = "Projected corpus <em>" + M(p.total) + "</em> at " + o.retAge;
      var sub = p.hasPay ? (p.saving > 0 ? "Moves worth " + M(p.saving) + " of tax a year now." : "No move lowers this year’s tax.") : "Add your pay package to see the tax moves.";
      return { verdict: verdict, sub: sub, html: html, work: work, csv: csv, pro: p, notes: ["Information, not advice. Returns are assumptions. Later years assume today’s law.",
        "PPF is assumed at " + o.rPpf + "% a year; left blank, that is the government rate for " + TB.rateQ.label + ". " + TB.rateNote()],
        share: "My retirement projection: " + M(p.total) + " at " + o.retAge + ". " + p.headline, n: { total: p.total, epf: p.epfEnd, nps: p.npsEnd, ppf: p.ppfEnd, saving: p.saving, acts: p.actions.length } };
    },
    render: function (r, v) { save(v, r); }
  });
})();
