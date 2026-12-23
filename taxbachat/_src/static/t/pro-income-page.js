/* Other income and capital gains plan: the form, the report, and the link with the other planning pages (localStorage "tb-pro" in,
   "tb-pro-income" out). The sums are in pro-income.js (TB.pro.income). */
(function () {
  var T = TB.T, M = T.money, P = TB.pro, F = P.income;
  var NUM = ["ctc", "basic", "hra", "epfEr", "enps", "gratuity", "epf", "rent", "age", "d80self", "d80par", "c80", "nps1b", "homeInt", "homePrin",
    "oiSav", "oiFd", "oiFdTds", "oiDiv", "oiDivTds", "oiRent", "oiMuni", "oiRentInt", "oiEqSt", "oiEqLt", "oiEqUnreal", "oiHoldGain", "oiOtherSt", "oiOtherLt", "oiOtherLtIdx",
    "oiStLoss", "oiLtLoss", "oiLossBook", "oiEsopPerq", "oiEsopGain", "oiFee", "oiFeeCost", "oiFeeTds", "oiVda", "oiVdaLoss", "oiVdaTds"];
  var STR = ["city", "regime", "oiEsopKind", "oiFeeProf", "oiLossKind", "oiHoldBuy", "oiHoldSell"], BOOL = ["parSenior", "oiEsopIn"];
  var SHARED = NUM.concat(STR, BOOL);
  var DEF = { city: "metro", regime: "best", oiEsopKind: "ltl", oiFeeProf: "yes", oiLossKind: "st" };   // a choice left on its default is not saved, so opening the page stores nothing
  var LINK = location.search.length > 1;   // opened from a shared link: its values win this visit and nothing is saved until you edit
  var li = function (a) { return "<li>" + a + "</li>"; };
  var days = function (iso) { return iso ? new Date(iso + "T00:00:00Z").toLocaleDateString("en-IN", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" }) : ""; };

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
      if (+ch.ctc > 0) ch.gross = undefined;   // a pay figure typed on step 2 is dropped once a CTC is the source of pay
      P.store.patch(ch);
      if (r && !r.empty) localStorage.setItem("tb-pro-income", JSON.stringify({ v: 1, at: r.pro.at, year: r.pro.year, regime: r.pro.regime, saving: r.pro.saving, headline: r.pro.headline, actions: r.pro.actions }));
    } catch (e) { /* storage full or off: the page still works */ }
  }

  // Capital gains rates and the LTCG exemption, from tax.js.
  var SP = {}; TB.tax.SPECIAL.forEach(function (s) { SP[s.key] = s.rate; });
  var EX = TB.tax.L.ltcgExempt, EXL = T.lakh(EX), pc = function (r) { return T.pct(r, 1); };
  var HOW = {
    interest: "Slab rates. 80TTA or 80TTB comes off in the old regime only.",
    dividend: "Slab rates, on top of your salary.",
    rent: "Rent less municipal tax, less 30%, less loan interest, at slab rates.",
    eq: "Short-term " + pc(SP.stcg111a) + "; long-term " + pc(SP.ltcg112a) + " above " + EXL + " a year.",
    othg: "Long-term " + pc(SP.ltcg112) + ", or " + pc(SP.ltcg112idx) + " with indexation on land or buildings bought before 23 July 2024; short-term and debt funds bought after 1 April 2023 at slab rates.",
    loss: "Short-term loss sets off any gain; long-term loss only long-term gains.",
    perq: "Salary: slab rates, usually already in Form 16.",
    esop: "A capital gain: the bucket depends on listed or foreign and how long held.",
    fee: "Profit at slab rates; 50% of receipts if you use the presumptive scheme.",
    vda: "30% flat on the gain after cost, no set-off, 1% TDS."
  };

  TB.tool({
    reset: function () { P.store.clearStep(SHARED, "income"); },
    init: function (ctx) {
      prefill(ctx.form);
      var go = function (e) { if (e.isTrusted && LINK) { LINK = false; ctx.update(); } };
      ctx.form.addEventListener("input", go); ctx.form.addEventListener("change", go);
    },
    calc: function (v) {
      var inp = Object.assign({}, v), g = v._given || {};
      if (!LINK) P.withAllow(inp);   // LTA, meal card and phone from step 1 (TB.pro.allow reads them)
      ["basic", "hra", "epfEr", "epf"].forEach(function (k) { if (!g[k]) inp[k] = ""; });   // blank parts are filled from the CTC, as on step 1
      var p = F(inp, TB.year());
      if (p.empty) return { empty: true, emptySub: "Enter your pay, or at least one other income, to start." };
      var b = p.base, pl = p.plan, regName = function (x) { return x === "old" ? "old regime" : "new regime"; };

      var tbl = T.table({ head: ["Tax a year", "Today, as entered", "With the moves"],
        rows: [{ cls: "hi", cells: ["Total income tax (" + regName(pl.rg) + ")", M(b.total), M(pl.total)] },
          ["New regime", M(b.nw), M(pl.nw)], ["Old regime", M(b.od), M(pl.od)]] });
      var withWithout = T.table({ head: ["Income", "Tax with it", "Tax without it", "It adds"],
        rows: p.rows.map(function (r) { return [r.label + "<br><small>" + HOW[r.id] + "</small>", M(r.with), M(r.without), r.extra < 0 ? "Saves " + M(-r.extra) : M(r.extra)]; }) });

      var mv = p.acts.filter(function (a) { return a.rupees > 0 || a.docs; }).map(function (m) {
        return "<div class=\"pi-mv\"><h4>" + m.title + "</h4><p class=\"pi-s\">" + (m.rupees > 0 ? "Worth " + M(m.rupees) + (m.when === "later" ? " in later years" : " this year") : "No change in tax; it keeps your position safe") +
          (m.by ? ". Do it by " + days(m.by) : "") + "</p><p>" + m.how + "</p>" +
          "<p><b>Keep:</b> " + m.docs.join("; ") + ".</p></div>";
      }).join("");
      if (!mv) mv = "<p>No move cuts tax under the figures entered. Either the limits are used, or the new regime is cheaper and these moves work only in the old one.</p>";

      var ex = p.ex, bk = pl.b, ltCg = bk.ltEq;
      var exLine = ltCg > 0 || ex.room > 0 ? "<p>Long-term gains on listed shares and equity funds after losses: " + M(ltCg) + ". Tax-free limit for the year " + M(EX) + ": " + M(Math.min(ltCg, EX)) + " used, " + M(ex.room) + " left. Only the part above the limit is taxed, at " + pc(SP.ltcg112a) + ".</p>" : "";

      var adv;
      if (p.adv.needed) {
        adv = "<p>Tax on these incomes after " + M(p.adv.tds) + " of TDS is <b>" + M(p.adv.net) + "</b>, so advance tax is due." + (p.adv.presumptiveShare ? " " + M(p.adv.presumptiveShare) + " of it is on freelance profit under the 50% scheme, which can all be paid by 15 March." : "") + "</p>" +
          T.table({ head: ["By", "Total paid by then", "Pay in this instalment"], rows: p.adv.rows.map(function (r) { return [days(r.iso) + (r.past ? " (passed)" : ""), M(r.cum), M(r.pay)]; }) }) +
          "<p class=\"pi-n\">If an instalment date has passed, pay the shortfall now; interest under sections 234B and 234C may apply, so check it with the Income Tax Department’s portal. Gains that arise after a date are counted in the next instalment.</p>";
      } else adv = "<p>" + p.adv.reason + "</p>";

      var itr = "<p><b>" + p.form + ".</b> " + p.formNote + (p.formNow !== p.form ? " Today as entered: " + p.formNow + "." : "") + "</p>" +
        (p.formWhy.length ? "<ul>" + p.formWhy.map(li).join("") + "</ul>" : "") +
        "<p class=\"pi-n\">Form rules change and have exceptions. Check the form’s own instructions on the Income Tax Department’s portal, or see this site’s <a href=\"" + (document.documentElement.getAttribute("data-base") || "/taxbachat/") + "which-itr-form/\">ITR form guide</a>.</p>";

      var warn = p.inputs.oiEsopPerq > 0 ? "<div class=\"pi-warn\"><b>ESOP and RSU: do not count it twice.</b> " + (p.inputs.oiEsopIn ?
        "You said the " + M(p.inputs.oiEsopPerq) + " value is already in the pay entered, so it is taxed once, as salary." :
        "The " + M(p.inputs.oiEsopPerq) + " value at vest or exercise is added to your salary here. If your Form 16 already shows it, tick the box in the form so it is not added again.") +
        " Your later sale is only the gain over the value at vest.</div>" : "";

      var notes = p.notes.length ? "<h3>Also note</h3><ul>" + p.notes.map(li).join("") + "</ul>" : "";
      var html = "<h3>Tax, today and with the moves</h3>" + tbl + warn + "<h3>Tax with and without each income</h3>" + withWithout + exLine +
        "<h3>Moves, ranked by rupees</h3>" + mv + notes + "<h3>Advance tax</h3>" + adv + "<h3>Which ITR form</h3>" + itr;

      var work = [["Total income tax today, " + regName(b.rg), "Salary, each income in its own bucket, losses set off, then slab, special rates and cess", b.total]];
      (b.res.lines || []).forEach(function (x) { work.push([x[0], "", x[1]]); });
      work.push(["Total income tax with the moves", "", pl.total], ["This year’s moves save", "", p.thisYear]);
      if (p.later) work.push(["Later-year saving from booking gains tax-free now", "At " + pc(SP.ltcg112a) + " plus " + pc(TB.tax.L.cess) + " cess on the gain booked", p.later]);
      var verdict = p.saving > 0 ? "Your other-income moves are worth <em>" + M(p.saving) + "</em>" : "No move cuts the tax on your other income this year";
      var sub = "Tax " + M(b.total) + " today, " + M(pl.total) + " with this year’s moves" + (p.later ? "; " + M(p.later) + " more comes in later years" : "") + ".";
      var csv = [["Move", "Rupees", "By"]].concat(p.acts.map(function (a) { return [a.title, a.rupees, a.by]; }));
      csv.push([], ["Income", "Tax with", "Tax without", "Adds"]);
      p.rows.forEach(function (r) { csv.push([r.label, r.with, r.without, r.extra]); });
      return { verdict: verdict, sub: sub, html: html, work: work, csv: csv, pro: p,
        notes: ["Information, not advice. Rates apply to sales from 23 July 2024."],
        share: "My other-income tax plan: " + p.headline,
        n: { base: b.total, plan: pl.total, saving: p.saving, later: p.later, thisYear: p.thisYear, moves: p.actions.length, adv: p.adv.net, form: p.form } };
    },
    render: function (r, v) { save(v, r); }
  });
})();
