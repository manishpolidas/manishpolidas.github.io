/* Life events tax plan: the form, the report, and the link with the other planning pages (localStorage "tb-pro" in,
   "tb-pro-events" out). The sums are in pro-events.js (TB.pro.events). */
(function () {
  var T = TB.T, M = T.money, R = Math.round, P = TB.pro, F = P.events;
  var PAY = ["ctc", "basic", "hra", "epfEr", "enps", "gratuity", "epf", "rent", "city", "age", "regime", "d80self", "d80par", "parSenior", "c80", "nps1b", "homeInt", "homePrin"];
  var OWN = ["evJob", "evJobMonths", "evJobPrev", "evJobDecl", "evJobSign", "evJobClaw", "evJobNotice", "evBonus", "evBonusAmt", "evBonusFlex", "evBonusRise", "evBonusMonth",
    "evMove", "evMoveMonths", "evMoveRent", "evMoveCity", "evMarry", "evMarryInc", "evMarryAge", "evChild", "evChildGirl", "evChildSsy",
    "evHome", "evHomeLoan", "evHomeRate", "evHomeTenure", "evHomeMonths", "evHomeDone", "evHomeRentMonths", "evHomeStamp", "evPar", "evParPrem", "evParDdb", "evParRecv",
    "evLeave", "evLeaveMonths", "evLeaveGrat", "evLeaveYears", "evLeaveBasic", "evLeaveCovered", "evLeaveLeave", "evLeaveEpf", "evLeaveEpfTax", "evLeaveEpfYears", "evLeaveArr", "evLeaveArrInc",
    "evAbroad", "evAbroadMonths", "evAbroadDays", "evAbroadPrior", "evAbroadCit", "evAbroadFor"];
  var SHARED = PAY.concat(OWN);
  var DEF = { city: "metro", regime: "best", evMoveCity: "metro" };   // a choice left on its default is not saved, so opening the page stores nothing
  var LINK = location.search.length > 1;   // opened from a shared link: its values win this visit and nothing is saved until you edit
  var BASE = document.documentElement.getAttribute("data-base") || "/taxbachat/";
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
      if (r && !r.empty && r.pro.events.length)
        localStorage.setItem("tb-pro-events", JSON.stringify({ v: 1, at: r.pro.at, year: r.pro.year, regime: r.pro.regime, saving: r.pro.saving, headline: r.pro.headline, actions: r.pro.actions }));
    } catch (e) { /* storage full or off: the page still works */ }
  }
  var sgn = function (x) { return x > 0 ? "+" + M(x) + " more tax" : x < 0 ? M(-x) + " less tax" : "no change"; };

  function card(e, pro) {
    var lv = pro.levers.filter(function (d) { return d.ev === e.id; });
    var h = "<div class=\"pe-mv\"><h4>" + e.title + "</h4><p class=\"pe-s\">Tax change this year: " + sgn(e.change || 0) + "</p>";
    if (e.cash) h += "<p>Extra to pay when you file: <b>" + M(e.cash) + "</b></p>";
    if (e.notes && e.notes.length) h += e.notes.map(function (x) { return "<p>" + x + "</p>"; }).join("");
    if (e.steps && e.steps.length) h += "<details><summary>How this is worked out</summary><ul>" + e.steps.map(function (s) {
      return li(s[0] + (s[1] ? " (" + s[1] + ")" : "") + (typeof s[2] === "number" ? ": " + M(s[2]) : (s[2] ? ": " + s[2] : "")));
    }).join("") + "</ul></details>";
    if (e.docs) h += "<p><b>Keep:</b> " + e.docs.join("; ") + ".</p>";
    if (e.dates) h += "<p><b>Dates:</b></p><ul>" + e.dates.map(li).join("") + "</ul>";
    if (e.risks) h += "<p class=\"pe-n\"><b>Watch:</b> " + e.risks.join(" ") + "</p>";
    if (e.links) h += "<p>" + e.links.map(function (l) { return "<a href=\"" + BASE + l[0] + "/\">" + l[1] + "</a>"; }).join(" · ") + "</p>";
    return h + "</div>";
  }

  TB.tool({
    reset: function () { P.store.clearStep(SHARED, "events"); },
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
      if (!p.events.length) return { empty: true, emptySub: "Choose at least one life event." };
      var regOf = function (t) { return t.reg === "old" ? "old regime" : "new regime"; };
      var rows = [["Your tax today, with no event", M(p.base.total) + " (" + regOf(p.base) + ")", "", ""]];
      p.events.forEach(function (e) { rows.push([e.title, "", sgn(e.change || 0), M(e.after || 0)]); });
      rows.push({ cls: "hi", cells: ["All events together", M(p.state.total) + " (" + regOf(p.state) + ")", sgn(p.eventChange), "With the actions: " + M(p.plan.total)] });
      var tbl = T.table({ head: ["", "Tax", "Change", "Tax with it"], rows: rows });
      var acts = p.actions.map(function (a) {
        var d = p.levers.filter(function (x) { return (x.id === "d80s" ? "d80self" : x.id === "d80p" ? "d80par" : "events-" + x.id) === a.id; })[0] || {};
        return "<div class=\"pe-mv\"><h4>" + a.title + "</h4><p class=\"pe-s\">Saves " + M(a.rupees) + " a year" + (d.spend ? "; you spend or invest " + M(d.spend) : "") + (d.solo != null && d.solo < a.rupees ? "" : "") + "</p><p>" + a.how + "</p>" +
          (d.steps && d.steps.length ? "<details><summary>How this is worked out</summary><ul>" + d.steps.map(function (s) {
            return li(s[0] + (s[1] ? " (" + s[1] + ")" : "") + (typeof s[2] === "number" ? ": " + M(s[2]) : ""));
          }).join("") + li("Tax with every other action but this one " + M(d.without) + "; with all of them " + M(p.plan.total) + ". On its own, from the state after the events, it saves " + M(d.solo) + ".") + "</ul></details>" : "") +
          "<p><b>Keep:</b> " + a.docs.join("; ") + (a.by ? ". <b>By:</b> " + a.by : "") + ".</p>" + (d.risks ? "<p class=\"pe-n\"><b>Watch:</b> " + d.risks.join(" ") + "</p>" : "") + "</div>";
      }).join("") || "<p>No action cuts your tax under the figures entered. Either the new regime is cheaper for you after the events, or the limits are already used.</p>";
      var skip = p.skipped.length ? "<p class=\"pe-n\">Left out, because they do not lower your tax under these figures: " + p.skipped.map(function (d) { return d.title; }).join("; ") + ".</p>" : "";
      var html = "<h3>Tax change by event</h3>" + tbl + "<h3>Actions, ranked by rupees saved</h3>" + acts + skip +
        "<p class=\"pe-n\">Moves overlap, so the savings are scaled to add up to what all of them save together (" + M(p.saving) + ").</p><h3>Each event</h3>" + p.events.map(function (e) { return card(e, p); }).join("");
      var work = [["Gross pay used for tax", "CTC less employer PF and gratuity", p.state.total ? R(p.inputs.ctc - p.inputs.epfEr - p.inputs.gratuity) : 0],
        ["Tax today (" + regOf(p.base) + ")", "", p.base.total], ["Tax after the events (" + regOf(p.state) + ")", "", p.state.total], ["Tax after the events and the actions", "", p.plan.total]];
      var verdict = p.saving > 0 ? "These actions can save you <em>" + M(p.saving) + "</em> this year" : "No action cuts your tax this year";
      var sub = "Tax " + M(p.base.total) + " today, " + M(p.state.total) + " after the events, " + M(p.plan.total) + " with the actions.";
      var csv = [["Action", "Tax saved this year", "By"]].concat(p.actions.map(function (a) { return [a.title, a.rupees, a.by]; }));
      csv.push([], ["Event", "Tax change this year"]);
      p.events.forEach(function (e) { csv.push([e.title, e.change || 0]); });
      return { verdict: verdict, sub: sub, html: html, work: work, csv: csv, pro: p,
        notes: ["Information, not advice. Assumes today’s slabs and limits."],
        share: "My life events tax plan: " + M(p.saving) + " a year. " + p.headline,
        n: { base: p.base.total, state: p.state.total, plan: p.plan.total, saving: p.saving, events: p.events.length, actions: p.actions.length } };
    },
    render: function (r, v) { save(v, r); }
  });
})();
