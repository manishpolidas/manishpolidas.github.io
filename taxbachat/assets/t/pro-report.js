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
  var LABELS = [["ctc", "Cost to company"], ["gross", "Pay a year, before tax"], ["basic", "Basic with DA"], ["hra", "HRA"], ["special", "Special allowance"], ["lta", "LTA"],
    ["food", "Food coupons"], ["phone", "Phone and internet"], ["car", "Employer car lease"], ["enps", "Employer NPS"], ["epfEr", "Employer PF"],
    ["gratuity", "Gratuity"], ["bonus", "Bonus"], ["epf", "Your PF and VPF"], ["rent", "Rent you pay"], ["homeInt", "Home loan interest (your share)"],
    ["homePrin", "Home loan principal (your share)"], ["famLoanInt", "Whole loan interest (both names)"], ["famLoanPrin", "Whole loan principal (both names)"], ["c80", "Other 80C"], ["d80self", "Health cover: self and family"], ["d80par", "Health cover: parents"],
    ["nps1b", "Your extra NPS"], ["spouseIncome", "Spouse income"], ["parentsIncome", "Parents income"]];
  var PLAIN = [["city", "City", { metro: "Metro", other: "Other" }], ["age", "Age"], ["regime", "Regime", { new: "New", old: "Old", best: "Cheaper of the two" }],
    ["spouseAge", "Spouse age"], ["payRise", "Pay rise a year (%)"], ["monthsPaid", "Months paid by this employer"], ["famRentMonths", "Months of rent left to pay to parents"]];

  function load(k, store) {
    try { var x = JSON.parse((store || localStorage).getItem(k) || "null"); return x && typeof x === "object" && !Array.isArray(x) ? x : null; } catch (e) { return null; }
  }
  // A saved part counts only if it has the agreed shape: v 1 and a list of actions.
  function okPart(p) { return !!p && p.v === 1 && Array.isArray(p.actions); }
  function num(x) { x = Number(x); return isFinite(x) ? x : 0; }
  // A tick is kept under the action's stable id (the same lever has the same id on every step), not its title, which carries rupee amounts.
  function key(part, a) { return a.id ? String(a.id) : part + "|" + String(a.title || ""); }

  // build(): the whole report from the saved pieces. Pure: pass { inputs, parts: {restructure, monthly, family}, ticks, today }.
  function build(S) {
    S = S || {};
    var ticks = S.ticks || {}, today = S.today || new Date().toISOString().slice(0, 10), acts = [], parts = [], total = 0;
    PARTS.forEach(function (p, pi) {
      var d = S.parts && S.parts[p[0]];
      if (!okPart(d)) { parts.push({ id: p[0], name: p[1], slug: p[2], done: false, saving: 0, headline: "", at: "", year: "", count: 0 }); return; }
      var sv = num(d.saving);
      var rgm = d.regime === "old" || d.regime === "new" ? d.regime : "";
      parts.push({ id: p[0], name: p[1], slug: p[2], done: true, regime: rgm, saving: sv, headline: String(d.headline || ""), at: String(d.at || ""), year: String(d.year || ""), count: d.actions.length });
      d.actions.forEach(function (a, i) {
        if (!a || typeof a !== "object") return;
        var by = /^\d{4}-\d{2}-\d{2}$/.test(a.by || "") ? a.by : "";
        var A = { part: p[0], partName: p[1], title: String(a.title || "Step"), rupees: num(a.rupees), by: by, id: a.id ? String(a.id) : "", docs: (Array.isArray(a.docs) ? a.docs : []).map(String),
          how: String(a.how || ""), ord: pi * 1000 + i, regime: rgm };
        A.id = key(p[0], A);
        A.also = [];
        A.done = !!ticks[A.id];
        A.late = !!by && by < today && !A.done;
        acts.push(A);
      });
    });
    // The same lever in two steps is listed once: the larger figure stays, with a note of the other step. The total is the sum of what is listed.
    var byId = {}, uniq = [];
    acts.forEach(function (a) {
      var o = byId[a.id];
      if (!o) { byId[a.id] = a; uniq.push(a); a.also = []; return; }
      var keep = a.rupees > o.rupees ? a : o, drop = keep === a ? o : a;
      keep.also = o.also.concat(a.also, [drop.partName]);
      keep.ord = Math.min(a.ord, o.ord);
      if (keep === a) { byId[a.id] = a; uniq[uniq.indexOf(o)] = a; }
    });
    acts = uniq;
    // Only savings worked out in the same regime are added: the profile's own regime, else the first step's. The rest are listed apart.
    var ref = S.inputs && (S.inputs.regime === "old" || S.inputs.regime === "new") ? S.inputs.regime : "";
    if (!ref) parts.some(function (p) { if (p.regime) { ref = p.regime; return true; } });
    var other = 0;
    acts.forEach(function (a) { a.excluded = !!(a.regime && ref && a.regime !== ref); if (a.excluded) other += a.rupees; });
    total = acts.reduce(function (t, a) { return t + (a.excluded ? 0 : a.rupees); }, 0);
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
      total: total, otherTotal: other, refRegime: ref, mixedRegimes: other !== 0 || acts.some(function (a) { return a.excluded; }), parts: parts, actions: acts, docs: docs, doneCount: dn.length, doneRupees: dn.reduce(function (s, a) { return s + a.rupees; }, 0),
      partsDone: parts.filter(function (p) { return p.done; }).length, year: years[0] || "", mixedYears: years.some(function (y) { return y !== years[0]; })
    };
  }

  function inputRows(inp, priv) {
    var r = [];
    if (!inp) return r;
    LABELS.forEach(function (l) { if (num(inp[l[0]]) > 0) r.push([l[1], priv ? "Hidden" : M(num(inp[l[0]]))]); });
    PLAIN.forEach(function (l) {
      var x = inp[l[0]], val;
      if (x == null || x === "" || typeof x === "object") return;
      if (l[2]) { if (!Object.prototype.hasOwnProperty.call(l[2], x)) return; val = l[2][x]; }
      else { var nx = Number(x); if (!isFinite(nx) || nx <= 0 || nx > (l[0] === "age" || l[0] === "spouseAge" ? 120 : 1000)) return; val = String(nx); }
      r.push([l[1], priv ? "Hidden" : val]);
    });
    if (inp.parSenior === true) r.push(["A parent is 60 or over", priv ? "Hidden" : "Yes"]);
    if (inp.homeJoint === true) r.push(["Home loan is joint", priv ? "Hidden" : "Yes"]);
    return r;
  }

  var fmtD = function (iso) { var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(iso || ""); return m ? (+m[3]) + " " + ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"][+m[2] - 1] + " " + m[1] : ""; };
  var base = function () { return "../"; };

  function csvRows(R, inp, priv) {
    var rows = [["Professional tax plan", "Information, not advice. Figures come from the steps you saved in this browser."]];
    rows.push(["Total saving a year", R.total, "Tax year " + (TB.year ? TB.year() : R.year)], []);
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
        ? "saves " + M(p.saving) + " a year" + (p.regime ? " in the " + p.regime + " regime" : "") + (p.at ? " (worked " + E(fmtD(p.at)) + ")" : "") + (p.headline ? ". " + E(p.headline) : "") + " <a class=\"pr-noprint\" href=\"../" + p.slug + "/\">Open</a>"
        : "Not done yet. <a class=\"pr-noprint\" href=\"../" + p.slug + "/\">Do this step</a>") + "</li>";
    }).join("") + "</ol>";
    if (R.partsDone > 1) h += "<p class=\"pr-note\">The total is the sum of the actions listed below. A lever that two steps both list is counted once, at the larger figure. The steps still start from their own assumptions, so other overlap is possible: check the total against each step’s working.</p>";
    if (R.mixedRegimes) h += "<p class=\"pr-note\">The steps worked in different regimes. The total adds only the savings worked in the " + E(R.refRegime) + " regime; actions worked in the other regime are listed but not added (together " + M(R.otherTotal) + "). Set the same regime on each step to compare like with like.</p>";
    if (R.mixedYears) h += "<p class=\"pr-note\">The steps were saved for different tax years. Open each and recheck before you act.</p>";
    h += "</section>";

    h += "<section class=\"pr-sec\"><h3>Every action, biggest saving first</h3>";
    if (!R.actions.length) h += "<p class=\"pr-note\">No actions yet. Finish a step above and they will appear here.</p>";
    else {
      h += "<p class=\"pr-note\">Tick an action when it is done. Ticks are kept in this browser. " + R.doneCount + " of " + R.actions.length + " done" + (R.doneRupees ? ", " + M(R.doneRupees) + " a year secured" : "") + ".</p><ol class=\"pr-acts\">";
      R.actions.forEach(function (a) {
        h += "<li class=\"pr-a" + (a.done ? " pr-done" : "") + (a.late ? " pr-late" : "") + "\"><label class=\"pr-tick\"><input type=\"checkbox\" data-tick=\"" + E(a.id) + "\"" + (a.done ? " checked" : "") + "><span class=\"pr-t\">" + E(a.title) + "</span></label>" +
          "<div class=\"pr-meta\"><span class=\"pr-r\">" + (a.excluded ? "Worked in the " + E(a.regime) + " regime, not in the total: " + (a.rupees < 0 ? "costs " : "saves ") + "about " + M(Math.abs(a.rupees)) + " a year" : a.rupees > 0 ? "Saves about " + M(a.rupees) + " a year" : a.rupees < 0 ? "Costs about " + M(-a.rupees) + " on its own, counted in the total" : "Saving not counted") + "</span> · <span>" + E(a.partName) + (a.also && a.also.length ? " (also in " + E(a.also.join(", ")) + "; counted once, the larger figure)" : "") + "</span>" +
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
        sub: R.partsDone ? R.partsDone + " of 3 steps done, " + R.actions.length + " actions" + (" for tax year " + E(TB.year ? TB.year() : R.year)) + ". Information, not advice." : "Start with step 1. Each step saves its result in this browser, and this page joins them.",
        html: steps() + html(R, S.inputs, priv),
        n: { total: R.total, steps: R.partsDone, actions: R.actions.length },
        text: "Professional tax plan: about " + M(R.total) + " a year across " + R.actions.length + " actions.\n" + R.actions.slice(0, 5).map(function (a) { return a.rank + ". " + a.title + (a.rupees ? " (" + M(a.rupees) + ")" : ""); }).join("\n"),
        csv: priv ? csvRows(R, null, true) : csvRows(R, S.inputs, false)
      };
    },
    reset: function () {
      // "Start again" here clears everything the planning steps saved in this browser, after a check.
      var go = true;
      try { go = window.confirm("Clear all your saved planning inputs, step results and ticks from this browser? This cannot be undone."); } catch (e) {}
      if (go) TB.pro.store.clearAll();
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
