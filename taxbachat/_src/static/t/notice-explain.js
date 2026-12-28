/* Income tax notice explainer: finds a notice in the catalogue (TB.T.data().notices) by words or section, and shows it. */
(function () {
  var T = TB.T;
  var norm = function (s) { return String(s || "").toLowerCase().replace(/[^a-z0-9()]+/g, " ").trim(); };
  var squash = function (s) { return String(s || "").toLowerCase().replace(/[\s.]/g, "").replace(/^(section|sec|u\/s|us)/, ""); };

  function score(n, q) {
    var words = norm(q).split(" ").filter(Boolean), s = 0;
    // "no demand" in a name must not match a search for "demand", unless the search itself says "no".
    var name = words.indexOf("no") >= 0 ? norm(n.name) : norm(n.name).replace(/\bno \S+/g, " "), hay = norm(name + " " + n.kw + " " + n.old + " " + n.new);
    var sq = squash(q);
    var secs = (n.old + "," + n.new).toLowerCase().replace(/\s/g, "").split(",");
    if (sq && secs.some(function (x) { return x === sq; })) s += 10;
    else if (sq.length > 2 && secs.some(function (x) { return x.indexOf(sq) === 0; })) s += 4;
    words.forEach(function (w) { if (w.length > 1 && hay.indexOf(w) >= 0) s += name.indexOf(w) >= 0 ? 3 : 2; });
    return s;
  }
  function find(v, list) {
    if (v.n) return { best: list.filter(function (n) { return n.id === v.n; })[0], others: [] };
    if (!norm(v.q)) return { best: null, others: [] };
    var sc = list.map(function (n) { return { n: n, s: score(n, v.q) }; }).filter(function (x) { return x.s > 0; })
      .sort(function (a, b) { return b.s - a.s; });
    return { best: sc.length ? sc[0].n : null, others: sc.slice(1, 4).map(function (x) { return x.n; }) };
  }
  var ol = function (a) { return '<ol class="steps">' + a.map(function (x) { return "<li><div><span>" + x + "</span></div></li>"; }).join("") + "</ol>"; };
  var ul = function (a) { return '<ul class="bullets">' + a.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>"; };
  var LV = { 1: ["Low", "notice-l1"], 2: ["Act soon", "notice-l2"], 3: ["Act now", "notice-l3"] };

  // ---- round-94 F12: the front door. For each notice: the English page's plain choice, the days to reply (0: the date
  // printed in the notice, -1: no reply asked for) and one next page. Days: 2025 Act sections 270(2)(b) "within thirty
  // days of the issue of such communication" (Gazette p. 304), 263(7)(a) "within fifteen days from the date of such
  // intimation" (p. 294), 411(1)(a) "thirty days of the service of the notice" (p. 435). Years up to 2025-26 follow the
  // 1961 Act (section 536(2)(c), p. 491): the portal's help gives the same 30 and 15 days. Counted from the date on the
  // message, the earliest start, so the date is never late. Section 438(2) (old 245) gives no number of days.
  var FRONT = {
    "int-nil": ["Return processed, nothing to pay", -1, "intimation-143-1-checker", "compare it with your return"],
    "int-refund": ["Return processed, refund coming", -1, "intimation-143-1-checker", "check the refund amount"],
    "int-demand": ["Return processed, and I must pay", 30, "intimation-143-1-checker", "find out why you are asked to pay"],
    "adj-143-1-a": ["They plan to change my return (mismatch)", 30, "reply-to-a-mismatch-notice", "see how to agree or disagree"],
    "defective": ["My return is defective", 15, "defective-return-checker", "find the defect and fix it"],
    "inquiry-142-1": ["They ask for papers or a missing return", 0, "scrutiny-notice-first-response", "list your papers and draft a reply"],
    "scrutiny-143-2": ["My return is picked for scrutiny", 0, "scrutiny-notice-first-response", "list your papers and draft a reply"],
    "reassess-148a": ["Asks why an old year should not be reopened", 0, "reopening-show-cause-reply", "check it and draft a reply"],
    "reassess-148": ["An old year is reopened", 0, "tax-time-limits-checker", "check if the notice came in time"],
    "demand-156": ["A bill for tax (notice of demand)", 30, "pay-demand-or-stay-planner", "pay it or ask for time"],
    "setoff-245": ["My refund will go towards an old demand", 0, "refund-adjusted-against-demand", "agree or object"],
    "penalty-270a": ["A penalty for income not reported", 0, "penalty-and-waiver-calculator", "see the penalty and the waiver"],
    "info-133-6": ["They want information about a deal", 0, "", ""],
    "ais-campaign": ["SMS or e-mail about a big transaction or AIS", -2, "ais-matcher", "compare your AIS with your return"],
    "rect-154": ["They will correct a mistake in an order", 0, "wrong-order-remedy-chooser", "see your choices if they are wrong"],
    "best-judgment-144": ["They will decide my tax without me", 0, "scrutiny-notice-first-response", "draft a reply now"]
  };
  var PORTAL = '<a href="https://www.incometax.gov.in/iec/foportal/" rel="noopener">e-filing portal</a>';
  var en = function (s) { return '<span lang="en-IN">' + s + "</span>"; };
  var words = function (ms) { return new Date(ms).toLocaleDateString("en-IN", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" }); };
  function front(r, n, nd, both) {
    var f = FRONT[n.id], day = 864e5, t0 = Date.parse(nd + "T00:00:00Z"), now = Date.parse(TB.todayIST() + "T00:00:00Z");
    if (!f || !(t0 > 0)) return r;
    if (t0 > now) { r.hint = en("<b>Check the date.</b> The date on the message is after today, so no last date is shown."); return r; }
    var d = f[1], last = d > 0 ? t0 + d * day : 0, left = last ? Math.round((last - now) / day) : 0, late = last && left < 0;
    var go = f[2] ? "Then " + '<a href="/taxbachat/' + f[2] + '/">' + f[3] + "</a>." : "Then send what it asks for, with proof.";
    r.verdict = en(d === -1 ? "<em>No reply needed</em>" : d === -2 ? "No fixed date: <em>reply soon</em>" : !d ? "Reply by <em>the date printed in it</em>" :
      late ? "The last date was <em>" + words(last) + "</em>" : (n.id === "defective" || n.id === "adj-143-1-a" ? "Reply by <em>" : "Pay or reply by <em>") + words(last) + "</em>");
    r.sub = en("<b>Next step:</b> " + (late ? "act today. " : "") + "Open the " + PORTAL + " yourself, not from a link in the message. Look for this under Pending Actions. " + go);
    r.rows = [[en("Notice"), n.name]];
    if (last) r.rows.push([en(late ? "Days past" : "Days left"), en(late ? String(-left) : left ? String(left) : "Today is the last day")],
      [en("How it is counted"), en(d + " days after " + words(t0))]);
    if (n.old !== "e-campaign") {
      r.rows.push([en("Year up to 2025-26"), en("1961 Act, section " + n.old + (both ? " (now " + n.new + ")" : ""))]);
      if (both) r.rows.push([en("Year 2026-27 or later"), en("2025 Act, section " + n.new)]);
    }
    r.hint = en("<b>Not on the portal?</b> Do not pay, tap or call. " + '<a href="/taxbachat/tax-message-scam-checker/">Check the message for scam signs</a>.' +
      (last ? " If the notice prints another last date, go by that one." : ""));
    r.n.last = last ? new Date(last).toISOString().slice(0, 10) : ""; r.n.left = left; r.n.days = d;
    r.text = T.strip(r.verdict) + "\n" + r.text;
    r.share = n.name + ": " + T.strip(r.verdict) + ".";
    return r;
  }
  if (/^en/i.test(document.documentElement.lang || "en")) document.querySelectorAll("#n option").forEach(function (o) {
    o.textContent = o.value ? FRONT[o.value] ? FRONT[o.value][0] : o.textContent : "Choose what it says";
  });
  // ---- end round-94 F12

  TB.tool({
    calc: function (v) {
      var d = T.data(), list = d.notices || [];
      var f = find(v, list), n = f.best;
      if (!n) return norm(v.q) ? { empty: true, emptySub: "No notice matches those words. Try the section number or a word like demand, scrutiny or refund." } : { empty: true, emptySub: "Pick a notice or type a few words from it." };
      var both = v.act !== "old";
      var sec = both && n.new !== n.old ? n.old + " (1961 Act), now " + n.new + " (2025 Act)" : n.old;
      var html = '<div class="notice-card">' +
        '<p><span class="notice-lvl ' + LV[n.level][1] + '">' + LV[n.level][0] + "</span> " + n.why + "</p>" +
        "<h3>What it means</h3><p>" + n.what + "</p>" +
        "<h3>Deadline</h3><p>" + n.deadline + "</p>" +
        "<h3>What to do on the e-filing portal</h3>" + ol(n.steps) +
        "<h3>Keep ready</h3>" + ul(n.docs) +
        "<h3>When to get a chartered accountant</h3><p>" + n.ca + "</p>" +
        "<h3>If you ignore it</h3><p>" + n.ignore + "</p>";
      var links = (n.tools || []).map(function (t) { return '<a href="../' + t[0] + '/">' + t[1] + "</a>"; })
        .concat((n.brk || []).map(function (b) { return '<a href="../' + b + '/">Related tax break</a>'; }));
      if (links.length) html += "<h3>Related</h3><p>" + links.join(" · ") + "</p>";
      html += '<h3>Is it genuine?</h3><p>Check the Document Identification Number on the notice using Authenticate notice/order issued by ITD on the <a href="https://www.incometax.gov.in/iec/foportal/" rel="noopener">e-filing portal</a>. Never pay through a link in a message.</p></div>';
      var more = f.others.length ? ["Other possible matches: " + f.others.map(function (o) { return TB.esc(o.name); }).join("; ") + ". Pick one above to see it."] : [];
      var r = {
        verdict: "<em>" + n.name + "</em>",
        sub: "Section " + sec + ".",
        html: html,
        notes: more,
        n: { level: n.level, matched: list.indexOf(n) },
        text: n.name + " (section " + sec + ")\nDeadline: " + T.strip(n.deadline) + "\nMeans: " + T.strip(n.what),
        share: "Income tax notice: " + n.name + ". Deadline: " + T.strip(n.deadline)
      };
      return v.nd ? front(r, n, v.nd, both) : r;   // round-94 F12
    }
  });
})();
