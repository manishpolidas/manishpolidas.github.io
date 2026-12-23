/* Where to put your tax savings, page: the form, the report, and the link with the other planning pages (localStorage "tb-pro" in,
   "tb-pro-invest" out). The sums are in pro-invest.js (TB.pro.invest). */
(function () {
  var T = TB.T, M = T.money, R = Math.round, F = TB.pro.invest, P = TB.pro;
  var SHARED = ["ctc", "basic", "hra", "epfEr", "enps", "gratuity", "epf", "rent", "city", "age", "regime", "d80self", "d80par", "parSenior", "c80", "nps1b", "homeInt", "homePrin"];
  var OWN = ["invAmt", "invYears", "invRisk", "invLiq", "invPpf", "invElss", "invFd", "invSsy", "invLife", "invDaughter", "invDaughterAge", "invEnpsOk", "invVpfOk", "invHealthOk",
    "invREpf", "invRPpf", "invRSsy", "invRFd", "invRElss", "invRNps"];
  var DEF = { city: "metro", regime: "best", invRisk: "mid", invLiq: "mid" };   // a choice left on its default is not saved, so opening the page stores nothing
  var LINK = location.search.length > 1;   // opened from a shared link: its values win this visit and nothing is saved until you edit
  var li = function (a) { return "<li>" + a + "</li>"; };
  var pc = function (x) { return (R(x * 1000) / 10) + "%"; };

  function setField(form, k, val) {
    var el = form.querySelector("#" + k), sg = form.querySelector("[data-seg=\"" + k + "\"]");
    if (el && el.type === "checkbox") el.checked = !!val;
    else if (el) el.value = typeof val === "number" && !el.hasAttribute("data-dec") ? val.toLocaleString("en-IN") : val;
    else if (sg) [].forEach.call(sg.querySelectorAll("button"), function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-v") === String(val) ? "true" : "false"); });
  }
  function prefill(form) {
    if (LINK) return;
    var s = P.store.read();
    SHARED.concat(OWN).forEach(function (k) { if (s[k] !== undefined && s[k] !== null && s[k] !== "") setField(form, k, s[k]); });
  }
  function save(v, r) {
    if (LINK) return;
    try {
      var s = P.store.read(), ch = {};
      SHARED.concat(OWN).forEach(function (k) {
        if (typeof v[k] === "boolean") ch[k] = v[k];
        else if (typeof v[k] === "string") ch[k] = v[k] === DEF[k] && !(k in s) ? "" : v[k];
        else ch[k] = v._given && v._given[k] ? v[k] : undefined;
      });
      if (+ch.ctc > 0) ch.gross = undefined;
      P.store.patch(ch);
      if (r && !r.empty) localStorage.setItem("tb-pro-invest", JSON.stringify({ v: 1, at: r.pro.at, year: r.pro.year, regime: r.pro.regime, saving: r.pro.saving, headline: r.pro.headline, actions: r.pro.actions }));
    } catch (e) { /* storage full or off: the page still works */ }
  }
  var lines = function (r) { return r.lines.map(function (x) { return [x[0], "", x[1]]; }); };

  TB.tool({
    reset: function () { P.store.clearStep(OWN, "invest"); },
    init: function (ctx) {
      prefill(ctx.form);
      var go = function (e) { if (e.isTrusted && LINK) { LINK = false; ctx.update(); } };
      ctx.form.addEventListener("input", go); ctx.form.addEventListener("change", go);
    },
    calc: function (v) {
      var inp = Object.assign({}, v), g = v._given || {};
      if (!LINK) P.withAllow(inp);   // LTA, meal card and phone from step 1 (TB.pro.allow reads them)
      ["basic", "hra", "epfEr", "epf"].forEach(function (k) { if (!g[k]) inp[k] = ""; });   // blank parts are filled from the CTC, as on step 1
      ["invYears", "invDaughterAge", "invREpf", "invRPpf", "invRSsy", "invRFd", "invRElss", "invRNps"].forEach(function (k) { if (!g[k]) inp[k] = ""; });
      var p = F(inp);
      if (p.empty) return { empty: true, emptySub: "Enter your yearly pay package (CTC) to start." };
      var o = p.inputs, c = p.chosen, b = p.base, be = p.breakEven, nc = p.newCase, reg = p.regime === "old" ? "old" : "new";
      var regT = function (x) { return x === "old" ? "old regime" : "new regime"; };

      var rowsT = c.rows.map(function (r) {
        return [r.name, r.amount, r.saved > 0 ? r.saved : "None", r.lock, r.liq, r.tax, r.rate + "%", r.post];
      });
      rowsT.push({ cls: "hi", cells: ["Total", o.amt - c.unplaced, p.saving, "", "", "", "", c.rows.reduce(function (t, r) { return t + r.post; }, 0)] });
      var tbl = T.table({ head: ["Where it goes", "Put in a year", "Tax saved this year", "Lock-in", "Reach it", "How the return is taxed", "Assumed return a year", "Worth after " + o.years + " years, after tax"], rows: rowsT });
      var left = c.unplaced > 0 ? "<p class=\"pi-n\">" + M(c.unplaced) + " has no place in this plan: the options that fit your horizon, risk and liquidity are full. Add a deposit or fund of your choice, or lower the amount.</p>" : "";

      var cards = c.rows.map(function (r) {
        var steps = [];
        steps.push(li("Put in " + M(r.amount) + " each year for " + o.years + " years at an assumed " + r.rate + "% a year: " + M(r.fv) + " before tax."));
        steps.push(li("Tax on the return: " + r.valueHow + (r.retTax ? ", " + M(r.retTax) : "") + ". Worth " + M(r.post) + " after tax."));
        if (r.saved > 0 || r.rawSaved > 0) steps.push(li("Tax before this step " + M(r.before) + ", after it " + M(r.after) + " (the " + regT(reg) + "): " + M(r.rawSaved) + (r.rawSaved !== r.saved ? "; its share of the plan’s saving is " + M(r.saved) : "") + "."));
        if (r.lockNote) steps.push(li(r.lockNote));
        return "<div class=\"pi-mv\"><h4>" + r.name + "</h4><p class=\"pi-s\">" + (r.saved > 0 ? "Saves " + M(r.saved) + " this year" : "No tax saved; chosen for the return") + " · put in " + M(r.amount) + " · worth about " + M(r.post) + " after " + o.years + " years</p>" +
          "<p><b>Lock-in:</b> " + r.lock + ". <b>Reach it:</b> " + r.liq + ". <b>Returns:</b> " + r.tax + ".</p><details><summary>How this is worked out</summary><ul>" + steps.join("") + "</ul></details></div>";
      }).join("");
      if (!c.rows.length) cards = "<p>Enter the amount you can invest each year to see where it goes.</p>";
      var healthHtml = p.health ? "<div class=\"pi-mv\"><h4>Health cover top-up (80D)</h4><p class=\"pi-s\">Saves " + M(p.health.saved) + " this year · you pay " + M(p.health.spend) + " of premium</p><p>Cover you buy for your family and parents, not an investment: the premium is on top of the amount above. Old regime only.</p></div>" : "";
      var skipped = c.skipped.length ? "<h3>Left out, and why</h3><ul>" + c.skipped.map(function (s) { return li(s.name + " (room " + M(s.room) + "): " + s.why + "."); }).join("") + "</ul>" : "";

      var cmp = T.table({ head: ["Today, before investing", "Tax", "After your plan", "Tax"], rows: [
        ["New regime", b.nw, "New regime (only employer NPS helps)", p.planNew.after],
        ["Old regime", b.od, "Old regime (" + M(p.planOld.rows.reduce(function (t, r) { return t + r.amount; }, 0)) + " into its tax options)", p.planOld.after]] });
      var beT = T.table({ head: ["If you fill every old-regime limit", "Rupees"], rows: [
        ["Money needed (80C room, NPS 80CCD(1B)" + (o.enpsOk ? ", employer NPS" : "") + ")", be.spend],
        ["Old regime tax after that", be.oldTax], ["New regime tax" + (o.enpsOk ? " (with employer NPS)" : ""), be.newTax],
        { cls: "hi", cells: [be.oldWins ? "Old regime wins by" : "New regime still wins by", Math.abs(be.diff)] }] });
      var need = be.needed === 0 ? "The old regime already costs no more than the new one on today’s claims."
        : "The old regime needs about <b>" + M(be.needed) + "</b> more in deductions than you claim today to match the new regime. Your unused limits add up to " + M(be.room) + (be.reachable ? ", so it can be reached by using them" : ", so it cannot be reached with the limits alone") + ".";
      var newTxt = nc.base === nc.after ? "In the new regime no investment cuts tax except employer NPS" + (nc.ok ? ", and it does not here (the limit is " + M(nc.room) + " or your amount is nil)." : "; if your employer offers it, " + M(nc.possibleAmt) + " through salary would cut tax by " + M(nc.possible) + ". Tick the employer-NPS box to include it.")
        : "In the new regime only employer NPS helps: putting " + M(nc.put) + " through salary cuts tax by " + M(nc.saving) + " (room " + M(nc.room) + " at 14% of basic pay less what you have).";
      var verdictLine = p.regime === "old"
        ? "<p>The old regime leaves you with the lower tax after this plan (" + M(p.planOld.after) + " against " + M(p.planNew.after) + ").</p>"
        : "<p>The new regime leaves you with the lower tax" + (p.planOld.after > p.planNew.after ? " (" + M(p.planNew.after) + " against " + M(p.planOld.after) + " in the old regime even after investing)" : "") + ".</p>";
      var switchNote = p.regimeGap > 0 ? "<p class=\"pi-n\">Moving to the old regime costs " + M(p.regimeGap) + " more than staying put before any of the moves; the saving above is after that.</p>" : "";

      var rmO = p.rooms.old, LT = TB.tax.L;
      var roomT = T.table({ head: ["Tax room, old regime", "Limit", "Left today"], rows: [
        ["80C (with your PF, home-loan principal and other 80C)", LT.c80, rmO.c80], ["NPS, 80CCD(1B)", LT.nps1b, rmO.nps],
        ["Employer NPS, 80CCD(2), 10% of basic", R(0.1 * o.basic), rmO.enps], ["Health cover, you", o.age >= 60 ? LT.d80Senior : LT.d80, rmO.d80s], ["Health cover, parents", o.parSenior ? LT.d80Senior : LT.d80, rmO.d80p]] });
      var asm = T.table({ head: ["Option", "Assumed return a year", "Source"], rows: [["EPF and VPF", o.rate.epf + "%", "8.25% reported for 2025-26"], ["PPF", o.rate.ppf + "%", o.rateGiven.ppf ? "Your figure" : "Government rate for " + TB.rateQ.label],
        ["Sukanya Samriddhi", o.rate.ssy + "%", o.rateGiven.ssy ? "Your figure" : "Government rate for " + TB.rateQ.label], ["Tax-saver FD", o.rate.fd + "%", "Assumed; bank rates vary"],
        ["ELSS and equity funds", o.rate.elss + "%", "Assumed; not a promise"], ["NPS", o.rate.nps + "%", "Assumed; depends on the mix you pick"]] });

      var html = "<h3>Your plan</h3>" + verdictLine + tbl + left + switchNote + "<h3>Each option, with the working</h3>" + cards + healthHtml + skipped +
        "<h3>Both regimes, before and after</h3>" + cmp + "<h3>Does the old regime win if you invest to its limits?</h3>" + beT + "<p>" + need + "</p>" +
        "<h3>The new-regime case</h3><p>" + newTxt + "</p><h3>Room left in each limit</h3>" + roomT +
        "<h3>Returns assumed</h3>" + asm + "<p class=\"pi-n\">These are not forecasts. Change them above to see how the values move. Worth after tax: PPF, Sukanya and EPF are tax-free; FD interest is taxed each year at " + pc(p.marginal) + " (your tax rate on the next rupee, with cess); ELSS and equity gains pay 12.5% plus cess above ₹1.25 lakh; 60% of NPS is tax-free and the rest is treated as taxed at that rate. A later-life tax rate may be lower.</p>";

      var work = [["Tax today, new regime", "Pay less employer PF and gratuity, less standard deduction", b.nw], ["Tax today, old regime", "After HRA, home-loan interest, 80C, 80D and NPS you already claim", b.od],
        ["Tax after the plan, new regime", "", p.planNew.after], ["Tax after the plan, old regime", "", p.planOld.after], ["Saving in the " + regT(reg), "Tax you pay today in the regime you start from, less the plan’s tax", p.saving]];
      var verdict = p.saving > 0 ? "Your plan can save <em>" + M(p.saving) + "</em> of tax this year" : "No tax saved this year; the plan is for returns";
      var csv = [["Where it goes", "Put in a year", "Tax saved this year", "Lock-in", "Reach it", "Return taxed", "Assumed return %", "Worth after tax at horizon"]].concat(c.rows.map(function (r) { return [r.name, r.amount, r.saved, r.lock, r.liq, r.tax, r.rate, r.post]; }));
      return { verdict: verdict, sub: p.headline, html: html, work: work, csv: csv, pro: p,
        notes: ["Information, not advice. Values use assumed returns you can change.", "PPF and Sukanya Samriddhi: " + TB.rateNote()],
        share: "My investment plan for tax: " + p.headline,
        n: { saving: p.saving, rows: c.rows.length, oldWins: be.oldWins ? 1 : 0, needed: be.needed, post: c.rows.reduce(function (t, r) { return t + r.post; }, 0) } };
    },
    render: function (r, v) { save(v, r); }
  });
})();
