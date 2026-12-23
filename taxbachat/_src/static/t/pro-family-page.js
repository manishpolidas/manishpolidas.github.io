/* Family and 3-year tax plan: the form, the report, and the link with the other planning pages (localStorage "tb-pro" in,
   "tb-pro-family" out). The sums are in pro-family.js (TB.pro.family). */
(function () {
  var T = TB.T, M = T.money, R = Math.round, F = TB.pro.family;
  var SHARED = ["ctc", "basic", "hra", "epfEr", "enps", "gratuity", "epf", "rent", "city", "age", "regime", "d80self", "d80par", "parSenior", "c80", "nps1b",
    "homeInt", "homePrin", "homeJoint", "spouseIncome", "spouseAge", "parentsIncome", "payRise", "famRentMonths", "famLoanInt", "famLoanPrin", "famMarried", "famSpC80", "famSpBasic", "famSpHra", "famSpRent", "famParHome"];
  var DEF = { city: "metro", regime: "best", famMarried: "no" };   // a choice left on its default is not saved, so opening the page stores nothing
  var P = TB.pro;
  var LINK = location.search.length > 1, ty = function () { return TB.year ? TB.year() : ""; };   // opened from a shared link: its values win this visit and nothing is saved until you edit
  var li = function (a) { return "<li>" + a + "</li>"; };

  function readPro() { return P.store.read(); }
  function setField(form, k, val) {
    var el = form.querySelector("#" + k), sg = form.querySelector("[data-seg=\"" + k + "\"]");
    if (el && el.type === "checkbox") el.checked = !!val;
    else if (el) el.value = typeof val === "number" && !el.hasAttribute("data-dec") ? val.toLocaleString("en-IN") : val;
    else if (sg) [].forEach.call(sg.querySelectorAll("button"), function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-v") === String(val) ? "true" : "false"); });
  }
  function prefill(form) {
    if (LINK) return;
    var s = readPro();
    SHARED.forEach(function (k) { if (s[k] !== undefined && s[k] !== null && s[k] !== "") setField(form, k, s[k]); });
  }
  function save(v, r) {
    if (LINK) return;
    try {
      var s = readPro(), ch = {};
      SHARED.forEach(function (k) {
        if (typeof v[k] === "boolean") ch[k] = v[k];
        else if (typeof v[k] === "string") ch[k] = v[k] === DEF[k] && !(k in s) ? "" : v[k];
        else ch[k] = v._given && v._given[k] ? v[k] : undefined;
      });
      if (+ch.ctc > 0) ch.gross = undefined;   // a pay figure typed on step 2 is dropped once a CTC is the source of pay
      P.store.patch(ch);
      if (r && !r.empty) {
        localStorage.setItem("tb-pro-family", JSON.stringify({ v: 1, at: r.pro.at, year: r.pro.year, saving: r.pro.saving, regime: r.pro.plan.a.reg, headline: r.pro.headline, actions: r.pro.actions }));
      }
    } catch (e) { /* storage full or off: the page still works */ }
  }

  function lines(r) { return r.lines.map(function (x) { return [x[0], "", x[1]]; }); }

  TB.tool({
    reset: function () { P.store.clearStep(SHARED, "family"); },
    init: function (ctx) {
      prefill(ctx.form);
      var go = function (e) { if (e.isTrusted && LINK) { LINK = false; ctx.update(); } };
      ctx.form.addEventListener("input", go); ctx.form.addEventListener("change", go);
    },
    calc: function (v) {
      var inp = Object.assign({}, v), g = v._given || {};
      if (!LINK) P.withAllow(inp);   // LTA, meal card and phone from step 1 (TB.pro.allow reads them)
      ["basic", "hra", "epfEr", "epf"].forEach(function (k) { if (!g[k]) inp[k] = ""; });   // blank parts are filled from the CTC, as on step 1
      var p = F(inp);
      if (p.empty) return { empty: true, emptySub: "Enter your yearly pay package (CTC) to start." };
      var b = p.base, pl = p.plan, o = p.inputs;
      var regOf = function (t) { return t ? (t.reg === "old" ? "old regime" : "new regime") : ""; };
      var cell = function (t) { return t ? M(t.total) + " (" + regOf(t) + ")" : "—"; };
      var rows = [["You", cell(b.a), cell(pl.a), M(b.a.total - pl.a.total)]];
      if (b.b) rows.push(["Your spouse", cell(b.b), cell(pl.b), M(b.b.total - pl.b.total)]);
      if (pl.par > 0) rows.push(["Your parents: extra tax on the rent", "—", M(R(pl.par)), M(-R(pl.par))]);
      rows.push({ cls: "hi", cells: ["Household", M(b.total), M(pl.total), M(p.saving)] });
      var tbl = T.table({ head: ["Tax a year", "Today, as entered", "With the plan", "Saved"], rows: rows });

      var mv = p.moves.map(function (m) {
        return "<div class=\"pf-mv\"><h4>" + m.title + "</h4><p class=\"pf-s\">Adds " + M(m.saving) + " a year to the plan" + (m.solo < m.saving ? " (" + M(Math.max(0, m.solo)) + " on its own: it pays with the other moves)" : "") + (m.spend ? "; you spend or invest " + M(m.spend) : "") + "</p>" +
          "<p>" + m.how + "</p>" +
          (m.steps.length ? "<details><summary>How this is worked out</summary><ul>" + m.steps.map(function (s) {
            return li(s[0] + (s[1] ? ": " + s[1] : "") + (typeof s[2] === "number" && (s[2] || !s[1]) ? ": " + M(s[2]) : ""));
          }).join("") + "<li>Household tax in the plan " + M(m.after) + "; with every other move but this one, " + M(m.without) + ". Where moves pay only together, the plan’s saving is shared between them. On its own, from today’s " + M(b.total) + ", this move saves " + M(Math.max(0, m.solo)) + ".</li></ul></details>" :
            "<details><summary>How this is worked out</summary><ul><li>Household tax in the plan " + M(m.after) + "; with every other move but this one, " + M(m.without) + ". Where moves pay only together, the plan’s saving is shared between them. On its own, from today’s " + M(b.total) + ", this move saves " + M(Math.max(0, m.solo)) + ".</li></ul></details>") +
          "<p><b>Keep:</b> " + m.docs.join("; ") + ".</p><p class=\"pf-n\"><b>Watch:</b> " + m.risks.join(" ") + "</p></div>";
      }).join("");
      if (!p.moves.length) mv = "<p>No family move cuts tax under the figures entered. Either the new regime is cheaper for the person each move would help, or the limits are already used.</p>";
      var skip = p.skipped.length ? "<p class=\"pf-n\">Left out of the plan, because they do not lower the household’s tax under these figures: " + p.skipped.map(function (m) { return m.title; }).join("; ") +
        ". The cheaper regime for that person is the new one, or there is no tax left to cut.</p>" : "";
      if (o.homeJoint && p.spouseOn && !o.famLoanInt && !o.famLoanPrin) skip += "<p class=\"pf-n\">Your home loan is joint, but only your own share is entered. Enter the whole loan (both names) under “Whole loan” to see the best split between you and your spouse.</p>";
      var club = "<div class=\"pf-mv\"><h4>Investing in your spouse’s name: clubbing</h4><p>Money you give your spouse and invest in their name does not move the tax: the income on it is taxed as yours " +
        "(section 99, old section 64). Only your spouse’s own earnings, a genuine loan to them at interest that is actually paid, and income earned on already-clubbed income count as theirs. " +
        "Example: a gift of ₹10 lakh at 7% earns ₹70,000 a year, all taxed to you.</p>" +
        "<p class=\"pf-n\">Confirm with a chartered accountant before relying on a loan. See " + "<a href=\"" + (document.documentElement.getAttribute("data-base") || "/taxbachat/") + "avoid-clubbing-with-your-spouse/\">this site’s clubbing page</a>.</p></div>";

      var y = p.years, flipTxt;
      if (p.flipYear) flipTxt = "<b>Your cheaper regime changes in " + p.flipYear + ".</b> You start on the " + (p.firstRegime === "old" ? "old" : "new") + " regime and it flips to the " +
        (p.firstRegime === "old" ? "new" : "old") + " regime as your pay grows.";
      else flipTxt = "<b>No change of regime in the three years.</b> The " + (p.firstRegime === "old" ? "old" : "new") + " regime stays cheaper for you each year, with today’s claims.";
      var yr = T.table({ head: ["Year", "Gross pay", "New regime", "Old regime", "Cheaper", "Household today", "With plan", "Plan saves"],
        rows: y.map(function (a) { return [a.year, a.income, a.taxNew, a.taxOld, a.best === "old" ? "Old" : "New", a.household, a.householdPlan, a.saving < 0 ? "Costs " + M(-a.saving) + " more: do not use" : a.saving]; }) });
      var be = T.table({ head: ["Year", "Your claims (old regime)", "Needed for old to match new", "Gap"],
        rows: y.map(function (a) { return [a.year, a.breakEven.have, a.breakEven.need == null ? "Not reachable" : a.breakEven.need,
          a.breakEven.ok ? "Old already cheaper" : a.breakEven.need == null ? "—" : M(a.breakEven.need - a.breakEven.have) + " short"]; }) });
      var dv = T.table({ head: ["Deduction, tax it cuts in the old regime", y[0].year, y[1].year, y[2].year],
        rows: y[0].values.map(function (x, i) { return [x[0], x[1], y[1].values[i][1], y[2].values[i][1]]; }) });
      var share = y.map(function (a) { return o.ctc ? T.pct(a.claims / Math.max(1, a.income), 0) : ""; });
      var html = "<h3>Household tax, before and after</h3>" + tbl + "<h3>Family moves, ranked by rupees saved</h3>" + mv + skip + club +
        "<h3>This year and the next two</h3><p>" + flipTxt + " Cumulative saving from the plan over three years: <b>" + M(p.cumulative) + "</b>" + (y.some(function (a) { return a.saving < 0; }) ? " (a year where the year-1 plan would cost more is left out; check it again that year)" : "") + ". Choosing the cheaper regime each year, instead of staying on the dearer one, is worth another <b>" + M(p.cumulativePick) + "</b> over the three years.</p>" + yr +
        "<p class=\"pf-n\">Later years assume today’s slabs, rebate and limits, the same claims, a pay rise of " + (o.payRise ? o.payRise + "%" : "0%") + " a year on your and your spouse’s pay, and fixed rent, parents’ income and loan. Budgets can change any of these.</p>" +
        "<h3>Where the old regime stands</h3>" + be +
        "<h3>Which deductions lose value as pay grows</h3>" + dv +
        "<p class=\"pf-n\">The limits are fixed in rupees (80C ₹1.5 lakh, 80D ₹25,000 or ₹50,000, NPS ₹50,000, interest ₹2 lakh), so as pay grows they cover a smaller share of it: " +
        y[0].year + " " + share[0] + ", " + y[1].year + " " + share[1] + ", " + y[2].year + " " + share[2] + " of gross pay. They count only while the old regime is the cheaper one.</p>";

      var work = [["You: tax in the " + regOf(b.a), "Gross pay less employer PF, gratuity and employer NPS within its limit", ""]].concat(lines(b.a.reg === "old" ? b.a.odr : b.a.nwr));
      if (b.b) work = work.concat([["Your spouse: tax in the " + regOf(b.b), "", ""]], lines(b.b.reg === "old" ? b.b.odr : b.b.nwr));
      work.push(["Household tax today", "", b.total], ["Household tax with the plan", "", pl.total], ["Saved", "", p.saving]);

      var verdict = p.saving > 0 ? "Your household can save <em>" + M(p.saving) + "</em> a year" : "No family move cuts your household’s tax this year";
      var sub = "Household tax " + M(b.total) + " today, " + M(pl.total) + " with the plan.";
      var csv = [["Move", "Tax saved a year", "Spend or invest"]].concat(p.moves.map(function (m) { return [m.title, m.saving, m.spend]; }));
      csv.push([], ["Year", "New regime", "Old regime", "Household today", "With plan"]);
      y.forEach(function (a) { csv.push([a.year, a.taxNew, a.taxOld, a.household, a.householdPlan]); });
      return { verdict: verdict, sub: sub, html: html, work: work, csv: csv, pro: p,
        notes: ["Information, not advice. Later years assume today’s slabs and limits."],
        share: "My household tax plan: " + M(p.saving) + " a year in family moves. " + p.headline,
        n: { base: b.total, plan: pl.total, saving: p.saving, moves: p.moves.length, flip: p.flipYear ? 1 : 0, cum: p.cumulative } };
    },
    render: function (r, v) { save(v, r); }
  });
})();
