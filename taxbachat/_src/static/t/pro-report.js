/* Professional tax planning: the hub and full report. Reads only what the three steps saved in this browser:
   tb-pro (shared inputs), tb-pro-restructure, tb-pro-monthly, tb-pro-family, and its own ticks in tb-pro-ticks.
   Nothing here works out a tax: every figure comes from the saved results. Not advice. */
(function () {
  var T = TB.T, M = T.money, E = function (s) { return TB.esc ? TB.esc(s) : String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", "\"": "&quot;" }[c]; }); };
  var PARTS = [
    ["restructure", "Restructure salary", "pro-salary-restructuring"],
    ["monthly", "Month by month", "pro-monthly-tax-plan"],
    ["family", "Family and 3 years", "pro-family-multi-year-plan"]
  ];
  var LABELS = [["ctc", "Cost to company"], ["basic", "Basic with DA"], ["hra", "HRA"], ["special", "Special allowance"], ["lta", "LTA"],
    ["food", "Food coupons"], ["phone", "Phone and internet"], ["car", "Employer car lease"], ["enps", "Employer NPS"], ["epfEr", "Employer PF"],
    ["gratuity", "Gratuity"], ["bonus", "Bonus"], ["epf", "Your PF and VPF"], ["rent", "Rent you pay"], ["homeInt", "Home loan interest"],
    ["homePrin", "Home loan principal"], ["c80", "Other 80C"], ["d80self", "Health cover: self and family"], ["d80par", "Health cover: parents"],
    ["nps1b", "Your extra NPS"], ["spouseIncome", "Spouse income"], ["parentsIncome", "Parents income"]];
  var PLAIN = [["city", "City", { metro: "Metro", other: "Other" }], ["age", "Age"], ["regime", "Regime", { new: "New", old: "Old", best: "Cheaper of the two" }],
    ["spouseAge", "Spouse age"], ["payRise", "Pay rise a year (%)"], ["monthsLeft", "Months left in the year"]];

  function load(k, store) {
    try { var x = JSON.parse((store || localStorage).getItem(k) || "null"); return x && typeof x === "object" && !Array.isArray(x) ? x : null; } catch (e) { return null; }
  }
  // A saved part counts only if it has the agreed shape: v 1 and a list of actions.
  function okPart(p) { return !!p && p.v === 1 && Array.isArray(p.actions); }
  function num(x) { x = Number(x); return isFinite(x) ? x : 0; }
  function key(part, a) { return part + "|" + String(a.title || ""); }

  // build(): the whole report from the saved pieces. Pure: pass { inputs, parts: {restructure, monthly, family}, ticks, today }.
  function build(S) {
    S = S || {};
    var ticks = S.ticks || {}, today = S.today || new Date().toISOString().slice(0, 10), acts = [], parts = [], total = 0;
    PARTS.forEach(function (p, pi) {
      var d = S.parts && S.parts[p[0]];
      if (!okPart(d)) { parts.push({ id: p[0], name: p[1], slug: p[2], done: false, saving: 0, headline: "", at: "", year: "", count: 0 }); return; }
      var sv = Math.max(0, num(d.saving));
      total += sv;
      parts.push({ id: p[0], name: p[1], slug: p[2], done: true, saving: sv, headline: String(d.headline || ""), at: String(d.at || ""), year: String(d.year || ""), count: d.actions.length });
      d.actions.forEach(function (a, i) {
        if (!a || typeof a !== "object") return;
        var by = /^\d{4}-\d{2}-\d{2}$/.test(a.by || "") ? a.by : "";
        var A = { part: p[0], partName: p[1], title: String(a.title || "Step"), rupees: Math.max(0, num(a.rupees)), by: by, docs: (Array.isArray(a.docs) ? a.docs : []).map(String),
          how: String(a.how || ""), ord: pi * 1000 + i };
        A.id = key(p[0], A);
        A.done = !!ticks[A.id];
        A.late = !!by && by < today && !A.done;
        acts.push(A);
      });
    });
    // Biggest rupees first; ties go to the earlier date (none last), then to the order the step gave.
    acts.sort(function (x, y) {
      if (y.rupees !== x.rupees) return y.rupees - x.rupees;
      if (x.by !== y.by) return !x.by ? 1 : !y.by ? -1 : x.by < y.by ? -1 : 1;
      return x.ord - y.ord;
    });
    acts.forEach(function (a, i) { a.rank = i + 1; });
    var dn = acts.filter(function (a) { return a.done; });
    var docs = [], seen = {};
    acts.forEach(function (a) { a.docs.forEach(function (d) { if (!seen[d]) { seen[d] = 1; docs.push(d); } }); });
    var years = parts.filter(function (p) { return p.done && p.year; }).map(function (p) { return p.year; });
    return {
      total: total, parts: parts, actions: acts, docs: docs, doneCount: dn.length, doneRupees: dn.reduce(function (s, a) { return s + a.rupees; }, 0),
      partsDone: parts.filter(function (p) { return p.done; }).length, year: years[0] || "", mixedYears: years.some(function (y) { return y !== years[0]; })
    };
  }

  function inputRows(inp, priv) {
    var r = [];
    if (!inp) return r;
    LABELS.forEach(function (l) { if (num(inp[l[0]]) > 0) r.push([l[1], priv ? "Hidden" : M(num(inp[l[0]]))]); });
    PLAIN.forEach(function (l) {
      var x = inp[l[0]];
      if (x == null || x === "") return;
      r.push([l[1], priv ? "Hidden" : (l[2] ? (l[2][x] || String(x)) : String(x))]);
    });
    if (inp.parSenior) r.push(["A parent is 60 or over", priv ? "Hidden" : "Yes"]);
    if (inp.homeJoint) r.push(["Home loan is joint", priv ? "Hidden" : "Yes"]);
    return r;
  }

  var fmtD = function (iso) { var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(iso || ""); return m ? (+m[3]) + " " + ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"][+m[2] - 1] + " " + m[1] : ""; };
  var base = function () { return "../"; };

  function csvRows(R, inp, priv) {
    var rows = [["Professional tax plan", "Information, not advice. Figures come from the steps you saved in this browser."]];
    rows.push(["Total saving a year", R.total, R.year ? "Tax year " + R.year : ""], []);
    rows.push(["Rank", "Step", "Action", "Saves a year (rupees)", "Do by", "Documents", "How", "Done"]);
    R.actions.forEach(function (a) { rows.push([a.rank, a.partName, a.title, a.rupees, a.by, a.docs.join("; "), a.how, a.done ? "Yes" : "No"]); });
    if (!priv && inp) { rows.push([], ["Your inputs", "Value"]); inputRows(inp, false).forEach(function (r) { rows.push(r); }); }
    return rows;
  }

  function steps() {
    return "<nav class=\"pr-steps\" aria-label=\"Professional tax planning steps\"><strong>Professional tax planning:</strong> " +
      "<a href=\"../pro-salary-restructuring/\">1 Restructure salary</a> · <a href=\"../pro-monthly-tax-plan/\">2 Month by month</a> · " +
      "<a href=\"../pro-family-multi-year-plan/\">3 Family and 3 years</a> · <a href=\"../professional-tax-planning/\" aria-current=\"page\">4 Your full report</a></nav>";
  }

  function html(R, inp, priv) {
    var h = "";
    var rows = inputRows(inp, priv);
    h += "<section class=\"pr-sec\"><h3>Your inputs</h3>";
    if (priv) h += "<p class=\"pr-note\">Personal details are hidden in this view. Untick “Remove personal details” to show them.</p>";
    else if (rows.length) h += "<dl class=\"pr-in\">" + rows.map(function (r) { return "<div><dt>" + E(r[0]) + "</dt><dd>" + E(r[1]) + "</dd></div>"; }).join("") + "</dl>";
    else h += "<p class=\"pr-note\">Nothing saved yet. Your inputs are kept in this browser only.</p>";
    h += "<p class=\"pr-edit\"><a href=\"../pro-salary-restructuring/\">Edit your inputs in step 1</a></p></section>";

    h += "<section class=\"pr-sec\"><h3>The three steps</h3><ol class=\"pr-parts\">" + R.parts.map(function (p) {
      return "<li><b>" + E(p.name) + "</b>: " + (p.done
        ? "saves " + M(p.saving) + " a year" + (p.at ? " (worked " + E(fmtD(p.at)) + ")" : "") + (p.headline ? ". " + E(p.headline) : "") + " <a class=\"pr-noprint\" href=\"../" + p.slug + "/\">Open</a>"
        : "Not done yet. <a class=\"pr-noprint\" href=\"../" + p.slug + "/\">Do this step</a>") + "</li>";
    }).join("") + "</ol>";
    if (R.partsDone > 1) h += "<p class=\"pr-note\">Each step is worked on its own, so some of the saving can overlap. The total is the sum of the steps; treat it as an upper figure and check it against the steps’ own working.</p>";
    if (R.mixedYears) h += "<p class=\"pr-note\">The steps were saved for different tax years. Open each and recheck before you act.</p>";
    h += "</section>";

    h += "<section class=\"pr-sec\"><h3>Every action, biggest saving first</h3>";
    if (!R.actions.length) h += "<p class=\"pr-note\">No actions yet. Finish a step above and they will appear here.</p>";
    else {
      h += "<p class=\"pr-note\">Tick an action when it is done. Ticks are kept in this browser. " + R.doneCount + " of " + R.actions.length + " done" + (R.doneRupees ? ", " + M(R.doneRupees) + " a year secured" : "") + ".</p><ol class=\"pr-acts\">";
      R.actions.forEach(function (a) {
        h += "<li class=\"pr-a" + (a.done ? " pr-done" : "") + (a.late ? " pr-late" : "") + "\"><label class=\"pr-tick\"><input type=\"checkbox\" data-tick=\"" + E(a.id) + "\"" + (a.done ? " checked" : "") + "><span class=\"pr-t\">" + E(a.title) + "</span></label>" +
          "<div class=\"pr-meta\"><span class=\"pr-r\">" + (a.rupees ? "Saves about " + M(a.rupees) + " a year" : "Saving not counted") + "</span> · <span>" + E(a.partName) + "</span>" +
          (a.by ? " · <span class=\"pr-by\">Do by " + E(fmtD(a.by)) + (a.late ? " (date has passed)" : "") + "</span>" : "") + "</div>" +
          (a.how ? "<p>" + E(a.how) + "</p>" : "") +
          (a.docs.length ? "<p class=\"pr-docs\"><b>Documents:</b> " + a.docs.map(E).join("; ") + "</p>" : "") + "</li>";
      });
      h += "</ol>";
    }
    h += "</section>";

    if (R.docs.length) h += "<section class=\"pr-sec\"><h3>Documents to gather</h3><ul class=\"pr-doclist\">" + R.docs.map(function (d) { return "<li>" + E(d) + "</li>"; }).join("") + "</ul></section>";
    h += "<section class=\"pr-sec\"><h3>Check the figures</h3><p class=\"pr-note\">These pages give information, not advice. Each saving is an estimate from what you entered under the rules built into this site; your employer’s payroll, your actual claims and the law on the day can differ. Confirm with your employer’s payroll team or a chartered accountant before you act, and check limits on the e-filing portal.</p></section>";
    return h;
  }

  function gather() {
    var o = { inputs: load("tb-pro") || {}, parts: {}, ticks: load("tb-pro-ticks") || {} };
    PARTS.forEach(function (p) { o.parts[p[0]] = load("tb-pro-" + p[0]); });
    return o;
  }

  TB.proReport = { build: build, inputRows: inputRows, csvRows: csvRows, html: html };

  TB.tool({
    calc: function (v) {
      var S = gather(), R = build(S), priv = !!v.priv;
      var big = R.partsDone ? "Saves about <em>" + M(R.total) + "</em> a year" : "<em>No steps done yet</em>";
      return {
        verdict: big,
        sub: R.partsDone ? R.partsDone + " of 3 steps done, " + R.actions.length + " actions" + (R.year ? " for tax year " + E(R.year) : "") + ". Information, not advice." : "Start with step 1. Each step saves its result in this browser, and this page joins them.",
        html: steps() + html(R, S.inputs, priv),
        n: { total: R.total, steps: R.partsDone, actions: R.actions.length },
        text: "Professional tax plan: about " + M(R.total) + " a year across " + R.actions.length + " actions.\n" + R.actions.slice(0, 5).map(function (a) { return a.rank + ". " + a.title + (a.rupees ? " (" + M(a.rupees) + ")" : ""); }).join("\n"),
        csv: priv ? csvRows(R, null, true) : csvRows(R, S.inputs, false)
      };
    },
    init: function (ctx) {
      var out = document.getElementById("tx");
      if (!out) return;
      out.addEventListener("change", function (e) {
        var t = e.target;
        if (!t || !t.getAttribute || t.getAttribute("data-tick") == null) return;
        var k = load("tb-pro-ticks") || {}, id = t.getAttribute("data-tick");
        if (t.checked) k[id] = 1; else delete k[id];
        try { localStorage.setItem("tb-pro-ticks", JSON.stringify(k)); } catch (x) { if (TB.fullNotice) TB.fullNotice(); }
        ctx.update();
      });
      window.addEventListener("storage", function () { ctx.update(); });
      window.addEventListener("beforeprint", function () { document.body.classList.toggle("pr-priv", !!(document.getElementById("priv") || {}).checked); });
    }
  });
})();
