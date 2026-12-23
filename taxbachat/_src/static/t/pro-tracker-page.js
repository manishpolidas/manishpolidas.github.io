/* Track your tax plan through the year: the form, the report, and the link with the other planning pages (localStorage "tb-pro" and each
   "tb-pro-<part>" in, "tb-pro-track" out). The sums are in pro-tracker.js (TB.pro.track). Nothing is saved until you edit. */
(function () {
  var T = TB.T, M = T.money, P = TB.pro, K = P.track;
  var SHARED = ["ctc", "basic", "hra", "epfEr", "enps", "gratuity", "epf", "rent", "city", "age", "regime", "d80self", "d80par", "parSenior", "c80", "nps1b", "homeInt", "homePrin"];
  var OWN = ["trkMonths", "trkTds", "trkRescue", "trkDone"];
  P.trackRows.forEach(function (r) { var c = r.key.charAt(0).toUpperCase() + r.key.slice(1); OWN.push("trkPaid" + c, "trkProof" + c); });
  var DEF = { city: "metro", regime: "best" };
  var LINK = location.search.length > 1, edited = false;
  var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", "\"": "&quot;" }[c]; }); };
  var li = function (a) { return "<li>" + a + "</li>"; };
  var STAT = { "done": "Done", "ahead": "Ahead", "on track": "On track", "behind": "Behind", "not due yet": "Not due yet", "no tax effect": "Short, but no tax effect in the new regime" };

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
  function parts() {
    var o = {};
    ["restructure", "monthly", "family", "invest", "income", "events", "retire"].forEach(function (p) {
      try { var r = JSON.parse(localStorage.getItem("tb-pro-" + p) || "null"); if (r && typeof r === "object" && Array.isArray(r.actions)) o[p] = r; } catch (e) {}
    });
    return o;
  }
  function save(v, r) {
    if (LINK || !edited) return;
    try {
      var s = P.store.read(), ch = {};
      SHARED.forEach(function (k) {
        if (typeof v[k] === "boolean") ch[k] = v[k];
        else if (typeof v[k] === "string") ch[k] = v[k] === DEF[k] && !(k in s) ? "" : v[k];
        else ch[k] = v._given && v._given[k] ? v[k] : undefined;
      });
      OWN.forEach(function (k) {
        if (k === "trkDone") return;
        if (typeof v[k] === "boolean") ch[k] = v[k];
        else ch[k] = v._given && v._given[k] ? v[k] : undefined;
      });
      if (+ch.ctc > 0) ch.gross = undefined;
      P.store.patch(ch);
      if (r && !r.empty && r.pro) localStorage.setItem("tb-pro-track", JSON.stringify({ v: 1, at: r.pro.at, year: r.pro.year, regime: r.pro.regime, saving: r.pro.saving, headline: r.pro.headline, actions: r.pro.actions, status: r.pro.status }));
    } catch (e) { /* storage full or off: the page still works */ }
  }

  function tdsHtml(td, r) {
    var rows = [["TDS deducted so far", td.given ? M(td.so) : "not entered"]];
    if (td.given && td.months > 0) rows.push(["Average a month so far (" + td.months + " months)", M(td.run)], ["Tax you are on course to owe this year", M(td.projected)],
      ["Tax payroll should collect (counting only items with proofs given)", M(td.employer)], ["Still to deduct", M(Math.max(0, td.left))],
      ["Expected TDS a month for the last " + td.rem + " months", td.rem ? M(td.perMonth) : "—"], ["Year’s TDS if the monthly cut stays as it is", M(td.atPace)]);
    return "<div class=\"tk-box tk-" + td.level + "\"><h4>TDS check</h4>" + T.table({ head: ["", "₹"], rows: rows }) + "<ul>" + td.msgs.map(li).join("") + "</ul>" +
      "<p class=\"tk-n\">TDS is the employer’s estimate. Bonus, a change of job, other income and the proofs payroll has seen can all move it. The final tax is settled when you file.</p></div>";
  }

  TB.tool({
    reset: function () { P.store.clearStep(SHARED.slice(0, 0).concat(OWN), "track"); edited = false; },
    init: function (ctx) {
      prefill(ctx.form);
      var go = function (e) { if (e.isTrusted) { edited = true; if (LINK) { LINK = false; ctx.update(); } } };
      ctx.form.addEventListener("input", go); ctx.form.addEventListener("change", go);
      document.addEventListener("change", function (e) {
        var t = e.target;
        if (!t || !t.getAttribute || t.getAttribute("data-trk-done") == null || !e.isTrusted) return;
        var s = P.store.read(), a = String(s.trkDone || "").split(",").filter(Boolean), id = t.getAttribute("data-trk-done"), i = a.indexOf(id);
        if (t.checked && i < 0) a.push(id); else if (!t.checked && i >= 0) a.splice(i, 1);
        P.store.patch({ trkDone: a.join(",") }); edited = true; ctx.update();
      });
    },
    calc: function (v) {
      var inp = Object.assign({}, v), g = v._given || {};
      if (!LINK) P.withAllow(inp);   // LTA, meal card and phone from step 1 (TB.pro.allow reads them)
      ["basic", "hra", "epfEr", "epf"].forEach(function (k) { if (!g[k]) inp[k] = ""; });
      inp.parts = parts(); inp.trkDone = P.store.read().trkDone || "";
      if (!g.trkMonths) inp.trkMonths = "";
      var r = K(inp);
      if (r.empty) return { empty: true, emptySub: "Enter your yearly pay package (CTC) to start, or finish your plan on the other planning pages first." };
      var rows = r.rows.map(function (x) {
        return [x.label, x.planned, x.paid, x.expected, STAT[x.status] + (x.proof || !x.paid ? "" : " (no proof yet)"), x.yearGap ? x.yearGap : "0", r.regime === "old" ? x.taxIfNone : "0",
          x.need ? (r.months < 12 ? M(x.perMonth) + " a month" : M(x.need) + " now") : "—"];
      });
      var tbl = rows.length ? T.table({ head: ["Item", "Planned for the year", "Paid so far", "Expected by now", "Status", "Gap by year end at this pace", "Tax the gap costs", "To catch up"], rows: rows }) : "";
      var work = rows.length ? "<details><summary>How this is worked out</summary><ul>" + r.rows.map(function (x) {
        return li("<b>" + esc(x.label) + ".</b> Planned " + M(x.planned) + " = " + M(x.declared) + " declared" + (x.fromPlan ? " + " + M(x.fromPlan) + " added by your saved plan" : "") + (x.kind === "monthly" ? ". Expected by now = " + M(x.planned) + " × " + r.months + "/12 = " + M(x.expected) + "; you are " + (x.status === "behind" || x.noTax ? "more than 10% under it" : x.status === "ahead" ? "more than 10% over it" : "within 10% of it") + "." : ". A lump-sum item is called late only from January (month 9 on); before that it shows as not due yet.") +
          (r.regime === "old" ? " Tax the gap costs = tax with everything else at plan and this item at " + M(x.paid) + ", less tax at plan (" + M(r.taxPlan) + ")." : ""));
      }).join("") + li("Tax at plan " + M(r.taxPlan) + " in the " + r.regime + " regime (new " + M(r.taxNewPlan) + ", old " + M(r.taxOldPlan) + "). Tax at the pace you are on " + M(r.taxProj) + ". The difference is " + M(r.taxRecovered) + ".") + "</ul></details>" : "";
      var proof = r.proofRows.length ? "<div class=\"tk-box tk-short\"><h4>Proofs not given yet</h4><p>Payroll counts only what it holds. Without proofs for " + r.proofRows.map(esc).join("; ") + ", it may deduct about " + M(r.proofExtraTds) +
        " more TDS than your true tax. You get that back as a refund when you file, but your cash is tied up until then. Proof dates vary by employer; ask HR for yours.</p></div>" : "";
      var tasks = r.tasks.length ? "<h3>Dated steps from your saved plan</h3><ul class=\"tk-t\">" + r.tasks.map(function (t) {
        return "<li><label><input type=\"checkbox\" data-trk-done=\"" + esc(t.id) + "\"" + (t.done ? " checked" : "") + "> " + esc(t.title) + "</label> <span class=\"tk-n\">by " + esc(t.by) + (t.overdue ? " — date has passed" : "") + "</span></li>";
      }).join("") + "</ul>" : "";
      var resc = "";
      if (r.rescueOn) {
        resc = "<h3>Year-end rescue" + (r.rescueAuto ? " (shown automatically from January)" : "") + "</h3>" + (r.rescue.length ? T.table({ head: ["Option", "Most you can add", "Tax saved", "Per ₹100", "Lock-in", "Your money"],
          rows: r.rescue.map(function (o) { return [o.name, o.room, o.saves, "₹" + o.per100, o.lock, o.keeps]; }) }) +
          "<ul>" + r.rescue.map(function (o) { return li("<b>" + esc(o.name) + ":</b> " + esc(o.note)); }).join("") + "</ul>" : "<p>No last-minute option cuts your tax under these figures: the limits are used, or the " + r.regime + " regime does not allow them.</p>") +
          "<p>" + esc(r.rescueNote || "") + "</p>" + (r.rescueFlipTo ? "<p><b>Worth a look:</b> with the old-regime limits filled, the old regime would be about " + M(r.rescueFlipTo) + " cheaper than the new one. You can choose it when you file.</p>" : "") +
          "<p class=\"tk-n\">Ranked by tax saved per rupee, then by the shorter lock-in. Do not lock up money you may need just for tax. Only payments made on or before 31 March count for this year. Your employer’s proof cut-off is often earlier and varies, so ask HR; payments after it can still be claimed when you file.</p>";
      } else resc = "<p class=\"tk-n\">Year-end rescue switches on by itself from January. Tick the box above to see it now.</p>";
      var gapTxt = r.behind.length ? "<p><b>" + r.behind.length + " item" + (r.behind.length > 1 ? "s" : "") + " behind</b>, " + M(r.behindBy) + " short of the plan in all. Catching up recovers about " + M(Math.max(0, r.taxRecovered)) + " in tax.</p>" :
        "<p><b>Nothing is behind.</b> " + (r.taxRecovered < 0 ? "At this pace you are ahead of the plan: tax would be " + M(-r.taxRecovered) + " lower than planned." : "") + "</p>";
      var html = (r.noPlan ? "<p class=\"tk-n\">No saved plan was found in this browser, so only what you entered here is tracked. Build your plan on <a href=\"" + (document.documentElement.getAttribute("data-base") || "/taxbachat/") + "pro-salary-restructuring/\">step 1</a> and the other planning pages.</p>" : "") +
        "<h3>Item by item</h3>" + gapTxt + tbl + work + (r.regimeNote ? "<p class=\"tk-n\">" + esc(r.regimeNote) + "</p>" : "") + proof + tdsHtml(r.tds, r) + resc + tasks;
      var csv = [["Item", "Planned", "Paid so far", "Expected by now", "Status", "Year-end gap", "Tax the gap costs", "Catch-up a month", "Proof given"]];
      r.rows.forEach(function (x) { csv.push([x.label, x.planned, x.paid, x.expected, x.status, x.yearGap, x.taxIfNone, x.need && r.months < 12 ? x.perMonth : x.need, x.proof ? "yes" : "no"]); });
      csv.push([], ["TDS so far", r.tds.so, "Tax at plan", r.taxPlan, "Tax at pace", r.taxProj, "Expected TDS a month", r.tds.perMonth || ""]);
      var work2 = [["Tax at plan (" + r.regime + " regime)", "", r.taxPlan], ["Tax at the pace you are on", "", r.taxProj], ["Difference", "", r.taxRecovered]];
      var verdict = !r.behind.length && r.status && !r.status.onTrack ? "Your investments are <em>on track</em>; check the TDS warning below" : r.behind.length ? "<em>" + r.behind.length + " item" + (r.behind.length > 1 ? "s" : "") + " behind</em>: " + M(r.behindBy) + " short of your plan" : "You are <em>on track</em> with your plan";
      var pro = { at: new Date().toISOString(), year: r.year, regime: r.regime, saving: r.saving, headline: r.headline, actions: r.actions, status: r.status };
      return { verdict: verdict, sub: "Month " + r.months + " of 12 paid. Tax at plan " + M(r.taxPlan) + ", at your pace " + M(r.taxProj) + ".", html: html, work: work2, csv: csv, pro: pro,
        notes: ["Information, not advice. Check dates with your employer’s payroll."], share: "Tracking my tax plan: " + r.headline,
        n: { behind: r.behind.length, behindBy: r.behindBy, planTax: r.taxPlan, paceTax: r.taxProj, rescue: r.rescueOn ? 1 : 0 } };
    },
    render: function (r, v) { save(v, r); }
  });
})();
