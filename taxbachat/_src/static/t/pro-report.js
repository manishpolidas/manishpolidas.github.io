/* Professional tax planning: the hub and full report. Reads only what the seven steps saved in this browser:
   tb-pro (shared inputs), tb-pro-restructure, -monthly, -family, -invest, -income, -events, -retire, and its own ticks in tb-pro-ticks.
   Nothing here works out a tax: every figure comes from the saved results. Not advice. */
(function () {
  var T = TB.T, M = T.money, E = function (s) { return TB.esc ? TB.esc(s) : String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", "\"": "&quot;" }[c]; }); };
  var PARTS = [
    ["restructure", "Restructure salary", "pro-salary-restructuring"],
    ["monthly", "Month by month", "pro-monthly-tax-plan"],
    ["family", "Family and 3 years", "pro-family-multi-year-plan"],
    ["invest", "Where to invest", "pro-investment-plan"],
    ["income", "Other income", "pro-other-income-plan"],
    ["events", "Life events", "pro-life-events-plan"],
    ["retire", "Retirement", "pro-retirement-plan"]
  ];
  // Limits the score measures use are the ones the steps use, read from TB.tax.L: 80C, 80CCD(1B), 80D (more for a senior).
  var LT = TB.tax.L, L80C = LT.c80, L1B = LT.nps1b;
  var d80Lim = function (senior) { return senior ? LT.d80Senior : LT.d80; };
  // Your own NPS: TB.tax.npsOwn, the rule every page shares. Over the 80CCD(1B) limit it counts under 80CCD(1), up to 10% of
  // basic, inside the 80C limit. basic: the step-1 basic pay (TB.pro.fill), 0 if it can't be worked out.
  function npsSplit(inp, items) {
    var b = num(inp.basic); try { b = TB.pro.fill(inp).basic; } catch (x) {}
    return TB.tax.npsOwn(num(inp.nps1b), LT.enpsOld * b, items);
  }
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

  // build(): the whole report from the saved pieces. Pure: pass { inputs, parts: {restructure, monthly, family, invest, income, events, retire}, ticks, today, have }.
  function build(S) {
    S = S || {};
    var ticks = S.ticks || {}, today = S.today || new Date().toISOString().slice(0, 10), acts = [], parts = [], total = 0;
    PARTS.forEach(function (p, pi) {
      var d = S.parts && S.parts[p[0]];
      var ex = !S.have || S.have.indexOf(p[2]) >= 0;
      if (!okPart(d)) { parts.push({ id: p[0], name: p[1], slug: p[2], exists: ex, done: false, saving: 0, headline: "", at: "", year: "", count: 0 }); return; }
      var sv = num(d.saving);
      var rgm = d.regime === "old" || d.regime === "new" ? d.regime : "";
      parts.push({ id: p[0], name: p[1], slug: p[2], exists: ex, done: true, regime: rgm, saving: sv, headline: String(d.headline || ""), at: String(d.at || ""), year: String(d.year || ""), count: d.actions.length });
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
    var inp = S.inputs || {};
    var top3 = acts.filter(function (a) { return !a.excluded && a.rupees > 0 && !a.done; }).slice(0, 3);
    var ev = acts.filter(function (a) { return a.by && !a.done && !a.excluded; }).map(function (a) {
      return { slug: partSlug(a.part), name: a.title, line: (a.how || a.partName) + (a.rupees > 0 ? " Saves about " + M(a.rupees) + " a year." : ""), iso: a.by };
    });
    return {
      score: score(inp, parts, acts, ref, today), top3: top3, events: ev,
      total: total, otherTotal: other, refRegime: ref, mixedRegimes: other !== 0 || acts.some(function (a) { return a.excluded; }), parts: parts, actions: acts, docs: docs, doneCount: dn.length, doneRupees: dn.reduce(function (s, a) { return s + a.rupees; }, 0),
      partsDone: parts.filter(function (p) { return p.done; }).length, year: years[0] || "", mixedYears: years.some(function (y) { return y !== years[0]; })
    };
  }

  function partSlug(id) { var r = ""; PARTS.forEach(function (p) { if (p[0] === id) r = p[2]; }); return r; }

  // Tax health score, 0 to 100: five measures of 20 points. Each carries what it measured and how to raise it.
  function score(inp, parts, acts, ref, today) {
    var c = [], done = parts.filter(function (p) { return p.done; }), n = acts.length;
    // 1. Regime chosen by comparison.
    var rg = done.filter(function (p) { return p.regime; }).map(function (p) { return p.regime; }), same = rg.every(function (r) { return r === rg[0]; });
    var p1 = 0, w1, r1 = "Set your regime to “Cheaper of the two” in step 1 so the plan follows whichever regime costs you less.";
    if (inp.regime === "best") { p1 = 20; w1 = "Your regime is set to the cheaper of the two, so it was chosen by comparison."; r1 = ""; }
    else if (inp.regime === "old" || inp.regime === "new") { p1 = !rg.length ? 8 : same ? 12 : 6; w1 = "You fixed the " + inp.regime + " regime" + (rg.length && !same ? ", and the steps worked in different regimes" : "") + ", so it was not chosen by comparison."; }
    else if (rg.length) { p1 = 14; w1 = "No regime fixed; the steps worked their own comparison" + (same ? "." : ", but in different regimes."); if (!same) p1 = 8; }
    else w1 = "No regime has been compared yet.";
    c.push({ id: "regime", label: "Regime chosen by comparison", points: p1, max: 20, why: w1, raise: r1 });
    // 2. Main deductions used against their room (old regime), or employer NPS (new regime).
    var p2 = 0, w2, r2, have = num(inp.ctc) > 0 || num(inp.gross) > 0 || num(inp.basic) > 0;
    if (!have || !ref) { w2 = "Needs your pay and a regime from step 1."; r2 = "Fill step 1 so the report can see what you use."; }
    else if (ref === "new") {
      p2 = num(inp.enps) > 0 ? 20 : 8;
      w2 = num(inp.enps) > 0 ? "In the new regime the main one open to salaried people is employer NPS, and you have it." : "In the new regime the main deduction open to salaried people is employer NPS, and none is set.";
      r2 = p2 < 20 ? "Ask whether your employer can pay part of your CTC as employer NPS (step 1 works the amount)." : "";
    } else {
      var e = num(inp.epf); try { e = TB.pro.fill(inp).epf; } catch (x) {}
      var ns = npsSplit(inp, e + num(inp.c80) + num(inp.homePrin));
      var rows = [["80C", ns.c80, L80C], ["80CCD(1B)", ns.b1, L1B],
        ["80D self", Math.min(num(inp.d80self), d80Lim(num(inp.age) >= 60)), d80Lim(num(inp.age) >= 60)]];
      if (num(inp.d80par) > 0 || inp.parSenior === true) rows.push(["80D parents", Math.min(num(inp.d80par), d80Lim(inp.parSenior === true)), d80Lim(inp.parSenior === true)]);
      var ratio = rows.reduce(function (t, x) { return t + x[1] / x[2]; }, 0) / rows.length;
      p2 = Math.round(20 * ratio);
      w2 = "Old regime: " + rows.map(function (x) { return x[0] + " " + M(x[1]) + " of " + M(x[2]); }).join(", ") + ". Points are the average share of room used.";
      var low = rows.filter(function (x) { return x[1] < x[2]; }).map(function (x) { return x[0]; });
      r2 = low.length ? "Room left in " + low.join(", ") + ". Steps 3 and 4 show where it is worth using." : "";
    }
    c.push({ id: "deductions", label: "Main deductions used against their room", points: p2, max: 20, why: w2, raise: r2 });
    // 3. Deadlines on track.
    var dated = acts.filter(function (a) { return a.by; }), late = dated.filter(function (a) { return a.late; }).length, p3 = 10, w3 = "No dated actions yet, so nothing is late; half marks.", r3 = "Finish steps 1 and 2 to get dated actions.";
    if (dated.length) { p3 = Math.round(20 * (1 - late / dated.length)); w3 = (dated.length - late) + " of " + dated.length + " dated actions are done or still ahead of their date."; r3 = late ? late + (late === 1 ? " date has" : " dates have") + " passed without a tick. Do them if still possible, or tick them if done." : ""; }
    c.push({ id: "deadlines", label: "Deadlines on track", points: p3, max: 20, why: w3, raise: r3 });
    // 4. Risky moves flagged: each action says how, and none that costs money is counted as a saving.
    var p4 = 0, w4 = "No actions yet.", r4 = "Finish a step to get actions with their conditions.";
    if (n) {
      var noted = acts.filter(function (a) { return a.how; }).length, neg = acts.filter(function (a) { return a.rupees < 0 && !a.excluded; }).length;
      p4 = Math.max(0, Math.round(20 * noted / n) - 5 * neg);
      w4 = noted + " of " + n + " actions explain how and on what conditions" + (neg ? "; " + neg + " cost" + (neg === 1 ? "s" : "") + " money on its own (5 points off each)" : "") + ".";
      r4 = noted < n ? "Open the steps behind the actions with no note and read their conditions." : neg ? "Check the moves that cost money and keep only those a bigger saving needs." : "";
    }
    c.push({ id: "risks", label: "Risky moves flagged", points: p4, max: 20, why: w4, raise: r4 });
    // 5. Steps done.
    var p5 = Math.round(20 * done.length / PARTS.length), missing = parts.filter(function (p) { return !p.done; }).map(function (p) { return p.name; });
    c.push({ id: "steps", label: "Steps done", points: p5, max: 20, why: done.length + " of " + PARTS.length + " steps have a saved result.", raise: missing.length ? "Not done yet: " + missing.join(", ") + "." : "" });
    return { total: c.reduce(function (t, x) { return t + x.points; }, 0), parts: c };
  }

  // The calendar file: one event per dated action. TB.icsText names each event by slug and date, so the slug stays the step's page
  // and the event number is added to the id, which keeps two actions on one day from sharing an id.
  function icsText(R) {
    var ev = R.events || [], blocks = [];
    ev.forEach(function (e, i) {
      var t = TB.icsText([e]), m = t.match(/BEGIN:VEVENT[\s\S]*?END:VEVENT\r\n/);
      if (m) blocks.push(m[0].replace("UID:" + e.slug + "-", "UID:" + e.slug + "-" + (i + 1) + "-"));
    });
    return ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//TaxBachat//EN", "CALSCALE:GREGORIAN"].join("\r\n") + "\r\n" + blocks.join("") + "END:VCALENDAR\r\n";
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
    rows.push(["Total saving a year", R.total, "Tax year " + (TB.year ? TB.year() : R.year)], ["Tax health score (out of 100)", R.score.total], []);
    rows.push(["Rank", "Step", "Action", "Saves a year (rupees)", "Do by", "Documents", "How", "Done"]);
    R.actions.forEach(function (a) { rows.push([a.rank, a.partName, a.title, a.rupees, a.by, a.docs.join("; "), a.how, a.done ? "Yes" : "No"]); });
    if (!priv && inp) { rows.push([], ["Your inputs", "Value"]); inputRows(inp, false).forEach(function (r) { rows.push(r); }); }
    return rows;
  }

  function html(R, inp, priv, S) {
    var h = "";
    var rows = inputRows(inp, priv);
    if (R.top3.length) {
      h += "<section class=\"pr-sec pr-top\"><h3>If you do only three things</h3><ol>" + R.top3.map(function (a) {
        return "<li><b>" + E(a.title) + "</b>: about " + M(a.rupees) + " a year" + (a.by ? ", by " + E(fmtD(a.by)) : "") + "</li>"; }).join("") + "</ol>" +
        "<p class=\"pr-note\">The three biggest actions not yet ticked, in the regime the total uses. Information, not advice.</p></section>";
    }
    h += "<section class=\"pr-sec\"><h3>Tax health score</h3><p><span class=\"pr-score\">" + R.score.total + "</span> out of 100. A guide to what to look at next, not a verdict on your tax.</p>" +
      R.score.parts.map(function (c) {
        return "<div class=\"pr-sc\"><b>" + E(c.label) + ": " + c.points + " of " + c.max + "</b><p>" + E(c.why) + "</p>" + (c.raise ? "<p><i>To raise it:</i> " + E(c.raise) + "</p>" : "") + "</div>"; }).join("") + "</section>";
    h += "<section class=\"pr-sec\"><h3>Your inputs</h3>";
    if (priv) h += "<p class=\"pr-note\">Personal details are hidden in this view. Untick “Remove personal details” to show them.</p>";
    else if (rows.length) h += "<dl class=\"pr-in\">" + rows.map(function (r) { return "<div><dt>" + E(r[0]) + "</dt><dd>" + E(r[1]) + "</dd></div>"; }).join("") + "</dl>";
    else h += "<p class=\"pr-note\">Nothing saved yet. Your inputs are kept in this browser only.</p>";
    h += "<p class=\"pr-edit\"><a href=\"../pro-salary-restructuring/\">Edit your inputs in step 1</a></p></section>";

    h += "<section class=\"pr-sec\"><h3>The seven steps</h3><ol class=\"pr-parts\">" + R.parts.map(function (p) {
      return "<li><b>" + E(p.name) + "</b>: " + (p.done
        ? "saves " + M(p.saving) + " a year" + (p.regime ? " in the " + p.regime + " regime" : "") + (p.at ? " (worked " + E(fmtD(p.at)) + ")" : "") + (p.headline ? ". " + E(p.headline) : "") + " <a class=\"pr-noprint\" href=\"../" + p.slug + "/\">Open</a>"
        : "Not done yet." + (p.exists === false ? " This step is not available on the site yet." : " <a class=\"pr-noprint\" href=\"../" + p.slug + "/\">Do this step</a>")) + "</li>";
    }).join("") + "</ol>";
    if (R.partsDone > 1) h += "<p class=\"pr-note\">The total is the sum of the actions listed below. A lever that two steps both list is counted once, at the larger figure. The steps still start from their own assumptions, so other overlap is possible: check the total against each step’s working.</p>";
    if (R.mixedRegimes) h += "<p class=\"pr-note\">The steps worked in different regimes. The total adds only the savings worked in the " + E(R.refRegime) + " regime; actions worked in the other regime are listed but not added (together " + M(R.otherTotal) + "). Set the same regime on each step to compare like with like.</p>";
    if (R.mixedYears) h += "<p class=\"pr-note\">The steps were saved for different tax years. Open each and recheck before you act.</p>";
    h += "</section>";

    h += "<section class=\"pr-sec\"><h3>Every action, biggest saving first</h3>";
    if (R.events.length) h += "<p class=\"pr-noprint\"><button type=\"button\" class=\"btn\" data-ics=\"1\">Add " + R.events.length + (R.events.length === 1 ? " dated action" : " dated actions") + " to my calendar (.ics)</button> <span class=\"pr-note\">A file made in your browser; nothing is uploaded.</span></p>";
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
    h += hrHtml(S || { inputs: inp, parts: {}, today: "" }, R);
    h += "<section class=\"pr-sec\"><h3>Check the figures</h3><p class=\"pr-note\">These pages give information, not advice. Each saving is an estimate from what you entered under the rules built into this site; your employer’s payroll, your actual claims and the law on the day can differ. Confirm with your employer’s payroll team or a chartered accountant before you act, and check limits on the e-filing portal.</p></section>";
    return h;
  }

  function gather() {
    var o = { inputs: load("tb-pro") || {}, parts: {}, ticks: load("tb-pro-ticks") || {} };
    var nav = document.querySelector(".pro-steps[data-have]");
    if (nav) o.have = nav.getAttribute("data-have").split(",");
    PARTS.forEach(function (p) { o.parts[p[0]] = load("tb-pro-" + p[0]); });
    o.track = load("tb-pro-track"); o.scen = load("tb-pro-scenarios");
    return o;
  }


  /* ---------- Send to HR: a plain-text pack from what the steps saved. Pure: hrPack(S, R). Information, not an official form. ---------- */
  var Rs = function (n) { return "Rs " + Math.round(num(n)).toLocaleString("en-IN"); };
  // Tracker (tb-pro-track) and scenarios (tb-pro-scenarios) are optional and written by other pages; read only what is plainly there.
  function trackLine(t) {
    if (!t || typeof t !== "object") return "";
    var so = t.status && typeof t.status === "object" ? t.status : null;
    if (so && typeof so.onTrack === "boolean") {
      var bb = num(so.behindBy);
      return so.onTrack ? "Year tracker: on track." : bb > 0 ? "Year tracker: behind plan by about " + M(bb) + "." : "Year tracker: investments on track; check the tax deducted from pay.";
    }
    var st = so ? "" : String(t.status || (t.summary && t.summary.status) || "").toLowerCase();
    var b = num(t.behind != null ? t.behind : t.summary && t.summary.behind);
    if (/behind|late|short/.test(st) || b > 0) return "Year tracker: behind plan" + (b > 0 ? " by about " + M(b) : "") + ".";
    if (/^(on[ -]?track|ahead|ok|done)/.test(st)) return "Year tracker: on track.";
    return "Year tracker: saved on this device; open it for the current status.";
  }
  function scenLine(c) {
    if (!c || typeof c !== "object") return "";
    var ch = c.chosen != null ? c.chosen : c.choice != null ? c.choice : c.pick;
    if (typeof ch === "number" && Array.isArray(c.list)) ch = ch >= 1 ? c.list[ch] : null; // list[0] is Today
    else if (typeof ch === "string" && Array.isArray(c.list)) { for (var i = 0; i < c.list.length; i++) if (c.list[i] && (c.list[i].id === ch || c.list[i].name === ch)) { ch = c.list[i]; break; } }
    var nm = ch && typeof ch === "object" ? (ch.name || ch.title || ch.label) : ch;
    return nm ? "Scenario chosen: " + String(nm).slice(0, 120) + "." : "";
  }
  // Declaration amounts by section, from the inputs, held to the limits the steps cite. Old regime only, except employer NPS.
  function declRows(inp, regime) {
    inp = inp || {};
    var L = (TB.tax && TB.tax.L) || {}, age = num(inp.age), ep = num(inp.epf), c80 = num(inp.c80), pr = num(inp.homePrin);
    var rows = [];
    var enps = num(inp.enps);
    if (enps > 0) rows.push(["80CCD(2) employer NPS, through salary", enps, "Both regimes; a limit applies to the share of basic."]);
    if (regime === "new") return { rows: rows, note: "In the new regime the other deductions below generally do not apply, so only the line above is a declaration. Check with payroll." };
    var s80 = Math.min(L80C, ep + c80 + pr), ns = npsSplit(inp, ep + c80 + pr);
    if (s80 > 0) rows.push(["80C (PF, other 80C and home-loan principal together)", s80, "Combined limit " + Rs(L80C) + "."]);
    var b1 = ns.b1;
    if (b1 > 0) rows.push(["80CCD(1B) your own NPS", b1, "Limit " + Rs(L1B) + "."]);
    if (ns.ccd1In > 0) rows.push(["80CCD(1) your own NPS above " + Rs(L1B), ns.ccd1In, "Up to 10% of basic pay, inside the combined 80C limit of " + Rs(L80C) + "."]);
    var ds = Math.min(num(inp.d80self), d80Lim(age >= 60));
    if (ds > 0) rows.push(["80D health cover: you and family", ds, "Limit " + Rs(d80Lim(age >= 60)) + " at your age."]);
    var dp = Math.min(num(inp.d80par), d80Lim(inp.parSenior));
    if (dp > 0) rows.push(["80D health cover: parents", dp, "Limit " + Rs(d80Lim(inp.parSenior)) + "."]);
    var hi = Math.min(num(inp.homeInt), num(L.home24b) || 200000);
    if (hi > 0) rows.push(["Section 24(b) home-loan interest", hi, "Self-occupied limit " + Rs(num(L.home24b) || 200000) + "."]);
    if (num(inp.rent) > 0) rows.push(["HRA: rent paid a year", num(inp.rent), "Your landlord’s PAN is needed if rent is above Rs 1,00,000 a year."]);
    return { rows: rows, note: regime === "old" ? "" : "These apply if you choose the old regime. Your plan has not fixed one yet." };
  }
  function hrPack(S, R) {
    S = S || {}; R = R || build(S);
    var inp = S.inputs || {}, regime = inp.regime === "old" || inp.regime === "new" ? inp.regime : (R.refRegime || "");
    var out = [], d = fmtD, today = S.today || new Date().toISOString().slice(0, 10);
    out.push("Tax planning notes for payroll", "Prepared " + d(today) + " from a free planning tool that runs in my browser. Figures are my own estimates, not an official form.", "");
    out.push("1. Tax regime I wish to choose", regime ? "   " + (regime === "old" ? "Old regime" : "New regime") + (R.year ? " for " + R.year : "") : "   Not decided yet (my plan has not fixed one).", "");
    var rs = (S.parts && okPart(S.parts.restructure)) ? S.parts.restructure.actions.filter(function (a) { return a && a.how && !(a.regime && regime && a.regime !== regime); }) : [];
    out.push("2. Salary structure change requests");
    if (rs.length) rs.forEach(function (a, i) { out.push("   " + (i + 1) + ". " + String(a.title || "") + (num(a.rupees) ? " (about " + Rs(Math.abs(num(a.rupees))) + " a year of tax effect)" : "") + ". " + String(a.how)); });
    else out.push("   None saved. Step 1 of my plan has no change to ask for.");
    out.push("");
    var dr = declRows(inp, regime);
    out.push("3. Investment declaration by section (a year)");
    if (dr.rows.length) dr.rows.forEach(function (r) { out.push("   " + r[0] + ": " + Rs(r[1]) + (r[2] ? " (" + r[2] + ")" : "")); });
    else out.push("   No amounts saved yet.");
    if (dr.note) out.push("   Note: " + dr.note);
    out.push("");
    out.push("4. Proofs I will submit, with dates");
    var dl = {}, order = [];
    R.actions.forEach(function (a) { if (a.excluded) return; a.docs.forEach(function (x) { if (!(x in dl)) { dl[x] = ""; order.push(x); } if (a.by && (!dl[x] || a.by < dl[x])) dl[x] = a.by; }); });
    order.sort(function (a, b) { return (dl[a] || "9999") < (dl[b] || "9999") ? -1 : (dl[a] || "9999") > (dl[b] || "9999") ? 1 : 0; });
    if (order.length) order.forEach(function (x) { out.push("   - " + x + (dl[x] ? ", by " + d(dl[x]) : ", date to be confirmed with payroll")); });
    else out.push("   None listed yet.");
    out.push("   The date is the earliest in my plan; please tell me if payroll’s own cut-off is earlier.", "");
    var tl = trackLine(S.track), sl = scenLine(S.scen);
    if (tl || sl) { out.push("For my own record"); if (sl) out.push("   " + sl); if (tl) out.push("   " + tl); out.push(""); }
    out.push("Request", "Hello, I am planning my tax for the year. Could you please update my regime choice and investment declaration as above, tell me whether any of the salary-structure changes can be made and from which month, and confirm the last date for proofs? If anything above does not fit your payroll rules, please let me know and I will adjust. Thank you.");
    return out.join("\n");
  }
  function statusHtml(S) {
    var l = [trackLine(S.track), scenLine(S.scen)].filter(Boolean);
    return l.length ? "<p class=\"pr-note\">" + l.map(E).join("<br>") + "</p>" : "";
  }
  function hrHtml(S, R) {
    var t = hrPack(S, R);
    return "<section class=\"pr-sec pr-hr\"><h3>Send to HR</h3><p class=\"pr-note\">A plain note for your payroll team: regime, salary-structure requests, declaration amounts by section, proofs with dates and a polite request. " +
      "It is made here from your saved steps and is not an official form. Edit it before you send.</p>" + statusHtml(S) +
      "<p class=\"pr-noprint\"><button type=\"button\" class=\"btn\" data-hr=\"copy\">Copy the note</button> <button type=\"button\" class=\"btn ghost\" data-hr=\"txt\">Download .txt</button> <span class=\"pr-note\" data-hr-msg></span></p>" +
      "<pre class=\"pr-pre\" data-hr-text>" + E(t) + "</pre></section>";
  }

  TB.proReport = { hrPack: hrPack, declRows: declRows, trackLine: trackLine, scenLine: scenLine, build: build, score: score, icsText: icsText, inputRows: inputRows, csvRows: csvRows, html: html };

  TB.tool({
    calc: function (v) {
      var S = gather(), R = build(S), priv = !!v.priv;
      var big = R.partsDone ? "Saves about <em>" + M(R.total) + "</em> a year" : "<em>No steps done yet</em>";
      return {
        verdict: big,
        sub: R.partsDone ? R.partsDone + " of " + PARTS.length + " steps done, score " + R.score.total + " of 100, " + R.actions.length + " actions" + (" for tax year " + E(TB.year ? TB.year() : R.year)) + ". Information, not advice." : "Start with step 1. Each step saves its result in this browser, and this page joins them.",
        html: html(R, S.inputs, priv, S),
        n: { total: R.total, steps: R.partsDone, actions: R.actions.length },
        text: "Professional tax plan (health score " + R.score.total + "/100): about " + M(R.total) + " a year across " + R.actions.length + " actions.\n" + R.actions.slice(0, 5).map(function (a) { return a.rank + ". " + a.title + (a.rupees ? " (" + M(a.rupees) + ")" : ""); }).join("\n"),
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
      out.addEventListener("click", function (e) {
        var b = e.target && e.target.closest ? e.target.closest("[data-ics]") : null;
        if (!b) return;
        var a = document.createElement("a");
        a.href = URL.createObjectURL(new Blob([icsText(build(gather()))], { type: "text/calendar" }));
        a.download = "tax-plan-dates.ics";
        document.body.appendChild(a); a.click(); a.remove();
      });
      out.addEventListener("click", function (e) {
        var b = e.target && e.target.closest ? e.target.closest("[data-hr]") : null;
        if (!b) return;
        // [data-hr-msg] sits inside the result, which is already a polite live region: it reads "Copied." out once
        var S = gather(), txt = hrPack(S, build(S)), msg = out.querySelector("[data-hr-msg]"), say = function (m) { if (msg) msg.textContent = m; };
        if (b.getAttribute("data-hr") === "txt") {
          var a = document.createElement("a");
          a.href = URL.createObjectURL(new Blob([txt], { type: "text/plain;charset=utf-8" }));
          a.download = "tax-note-for-payroll.txt";
          document.body.appendChild(a); a.click(); a.remove(); say("Downloaded.");
          return;
        }
        var fallback = function () { var t = document.createElement("textarea"); t.value = txt; document.body.appendChild(t); t.select(); var ok = false; try { ok = document.execCommand("copy"); } catch (x) {} t.remove(); say(ok ? "Copied." : "Could not copy; select the note and copy it by hand."); };
        if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(txt).then(function () { say("Copied."); }, fallback); else fallback();
      });
      if (TB.pro.importPanel && ctx.form && ctx.form.parentNode) {
        var host = document.createElement("div");
        ctx.form.parentNode.insertBefore(host, ctx.form.nextSibling);
        TB.pro.importPanel(host, function () { ctx.update(); });
      }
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
