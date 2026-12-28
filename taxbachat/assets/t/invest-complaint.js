/* Broker or mutual fund complaint: SCORES, a review, or ODR (tools/invest_complaint.py quotes the SEBI circulars).
     SCORES last day = problem date + 12 months - 1 day;  company's answer = filed + 21;  review = answer + 15;  first reviewer = asked + 10
   No names or numbers are asked for: the draft leaves [blanks]. */
(function () {
  var TB = window.TB, T = TB.T, Q = TB.eq, K = T.data() || {}, SLUG = "investment-complaint-route";
  var days = function (n) { return n + (n === 1 ? " day" : " days"); };
  var plus = function (s, n) { return Q.iso(Q.day(s) + n); };
  var SITE = "File at scores.sebi.gov.in. It is free. Type the address yourself.";
  var OUT = {
    un: ["SEBI’s complaint site <em>does not cover this</em>", "SCORES is for listed companies and firms registered with SEBI.",
      ["Check the name in the list of registered firms on www.sebi.gov.in. If it is there, choose that kind of firm above.", "Lost money? Call 1930 or report it at cybercrime.gov.in at once.", "Pay nothing more, even if they say it will release your money."]],
    bank: ["This goes to <em>the RBI Ombudsman</em>, not SEBI", "Banks, wallets and loan companies come under RBI.",
      ['<a href="' + TB.base + 'bank-complaint-escalation/">See when you can go to the RBI Ombudsman</a>.']],
    ins: ["SEBI <em>does not cover this</em>", "Insurance comes under IRDAI, and NPS under PFRDA. Each has its own complaint system.",
      ["Complain to the company in writing first.", "Then use the regulator’s own website. We have not checked its time limits."]]
  };
  var BAR = {
    court: "SCORES and ODR do not take a matter that a court or tribunal already has.",
    odr: "SCORES does not take a matter that is already in online dispute resolution. Follow it there.",
    ins: "SCORES does not take complaints against a company in insolvency or being wound up."
  };

  function calc(v) {
    var n = { state: "", limit: "", due: "", last: "", events: 0, draft: "" };
    var no = function (s) { return { empty: true, emptySub: s, n: n }; };
    var today = Q.today(), w = Q.words, co = v.co || "brk", st = v.st || "none", wd = v.wd || "", rows = [], notes = [], ev = [], hint = "";
    var evt = function (iso, name, line) { if (!Q.before(iso, today)) ev.push({ iso: iso, slug: SLUG, name: name, line: line }); };
    var done = function (state, verdict, sub, steps, draft, head) {
      n.state = state; n.events = ev.length; n.draft = draft || "";
      var html = ev.length ? "<p>" + ev.map(function (e) {
        return '<button type="button" class="btn ghost small" data-ics-one="' + TB.esc(JSON.stringify(e)) + '" data-file="complaint-' + e.iso + '.ics">Add ' + w(e.iso) + " to my calendar</button>";
      }).join(" ") + "</p>" : "";
      if (draft) html += "<h3>" + head + '</h3><p>Your own words. Fill the blanks, and keep only what is true.</p><textarea id="ic-draft" class="ic-m" readonly aria-label="' + head + '">' + TB.esc(draft) +
        '</textarea><p><button type="button" class="btn ghost small" data-copy-from="ic-draft">Copy</button></p>';
      return {
        verdict: verdict, sub: sub, rows: rows, hint: hint, notes: notes, html: html,
        next: '<p><b>What to do</b></p><ul class="ic-l"><li>' + steps.join("</li><li>") + "</li></ul>",
        n: n, text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows)
      };
    };
    if (OUT[co]) return done("out", OUT[co][0], OUT[co][1], OUT[co][2]);
    if (BAR[v.bar]) return done("barred", "SCORES is <em>likely to turn this away</em>", BAR[v.bar], ["Not sure it fits? Call SEBI’s free helpline: 1800 266 7575 or 1800 22 7575.", "For another way forward, ask a lawyer."]);

    var k = K.kinds[co] || K.kinds.brk, body = k[1], own = body === "SEBI";
    var useC = st === "none" || st === "rep" || st === "sc" || st === "rev", useR = st === "rep" || st === "atr" || st === "atr2";
    var cd = useC ? v.cd || "" : "", rd = useR ? v.rd || "" : "";
    if (useC && !cd) return no(st === "sc" ? "Enter the date you filed on SCORES." : st === "rev" ? "Enter the date you asked for the review." : "Enter the date you sent your complaint.");
    if (useR && !rd) return no("Enter the date of the answer.");
    if ((wd && !Q.valid(wd)) || (cd && !Q.valid(cd)) || (rd && !Q.valid(rd))) return no("Enter the dates again: one of them does not exist.");
    if ([wd, cd, rd].some(function (d) { return d && Q.before(today, d); })) return no("Enter dates that are not in the future.");
    if (wd && ((cd && Q.before(cd, wd)) || (rd && Q.before(rd, wd)))) return no("Enter a complaint date on or after the day the problem happened.");
    if (cd && rd && Q.before(rd, cd)) return no("Enter an answer date on or after the day you complained.");

    var ODR = k[3] ? "Or use online dispute resolution (ODR), through the link on the company’s own website. Registering is free. It closes a complaint still open on SCORES." : "";
    var add = function (a) { return a.filter(Boolean); };
    if (!k[3]) notes.push("SEBI’s list for online dispute resolution does not name KYC registration agencies, so this page shows only the SCORES route.");
    var limit = wd ? plus(Q.addMonths(wd, K.months), -1) : "", late = limit && Q.before(limit, today), pre = st === "not" || st === "none" || st === "rep";
    n.limit = limit;
    if (wd) rows.push(["The problem happened", w(wd)]);

    if (pre) {
      if (cd) rows.push(["You wrote to them", w(cd)]);
      if (rd) rows.push(["They answered", w(rd)]);
      if (limit) rows.push(["Last day to file on SCORES", w(limit)]);
      else notes.push("SCORES takes a complaint within one year of the problem. Enter that date to see your last day.");
      var fair = cd ? plus(cd, K.first) : "";
      n.due = fair;
      if (cd && !rd) rows.push([k[2] ? "Their " + K.first + " days end" : "A fair time to allow: " + K.first + " days", w(fair)]);
      if (!late && limit) evt(limit, "Last day to file on SEBI SCORES", SITE);

      var about = ["1. What happened: " + (wd ? "on " + w(wd) + ", " : "") + "[facts and amounts, in order]", "2. Why it is wrong: [reason]", "3. What I want: [what they should do, and any amount]"];
      if (st === "not") {
        if (late) hint = "The one-year limit for SCORES has passed, so SEBI may turn it away. Still write to them now.";
        return done("first", "Write to <em>the company first</em>", "SEBI expects this before you go to SCORES. Keep proof of the date.", add([
          "Send it to the complaint email on their own website, or use the form in their app.", "Note the complaint number and the date.",
          "No answer, or a bad one? Come back here with that date.", late ? ODR : ""]),
          ["To: [complaint team, name of the " + k[0] + "]", "Date: [date]", "", "Subject: Complaint"].concat("", about, "", "Please give me a complaint number and a written answer. If this is not solved, I will go to SEBI’s SCORES site.", "",
            "[Your name]").join("\n"), "A complaint to the company");
      }
      var draft = ["Complaint on SCORES: my summary", "", "Against: [name], a " + k[0]].concat(about, "4. I wrote to them on " + w(cd) + ". Complaint number: [number].",
        "5. Their answer: " + (rd ? "came on " + w(rd) + ". It does not solve this because [reason]." : "none so far."), "", "Attached: [my complaint, their reply, statements]").join("\n");
      var head = "A summary for SCORES", proof = "Keep ready: your complaint with its date, any reply, and papers that prove the facts. Hide numbers they do not need.";
      if (late) return done("late", "The one year for SCORES <em>ended on " + w(limit) + "</em>", "SEBI may turn away a complaint filed after that." + (k[3] ? " Online dispute resolution has a different time limit, set by law." : ""), add([
        k[3] ? "Look at online dispute resolution (ODR), through the link on the company’s own website. Registering is free." : "", "Ask SEBI’s free helpline what you can still do: 1800 266 7575 or 1800 22 7575.",
        "If much money is involved, ask a lawyer about the legal time limit."]));
      if (!rd && !Q.before(fair, today)) {
        if (limit && Q.before(limit, plus(fair, 1))) hint = "Your SCORES year ends on " + w(limit) + ". Do not wait: file now.";
        else evt(plus(fair, 1), "No reply? File on SEBI SCORES", SITE);
        return hint ? done("now", "File on <em>SCORES now</em>", "They have not answered, and your one year is almost over.", add([SITE, proof, ODR]), draft, head)
          : done("wait", "Give them until <em>" + w(fair) + "</em>", (k[2] ? "SEBI’s investor charter gives them up to " + K.first + " days to solve it." : "SEBI has set no waiting time here. " + K.first + " days is what it allows them on SCORES.") + " No reply by then? File on SCORES.",
            add(["Remind them once, in writing.", proof, "If they say no before that date, file on SCORES at once."]), draft, head);
      }
      return done("now", "File on <em>SCORES now</em>", (rd ? "They answered, and it does not solve the problem." : "They have had " + days(Q.day(today) - Q.day(cd)) + " and have not replied.") + (limit ? " The last day is " + w(limit) + "." : ""),
        add([SITE, proof, "They then have " + K.reply + " days to answer there.", ODR]), draft, head);
    }

    if (limit) notes.push("The one-year limit is for filing on SCORES. You have already done that.");
    var why = function (a) { return ["Why I want a review", "", "1. My SCORES complaint number: [number]", "2. " + a, "3. It does not solve the problem because: [reason, point by point]", "4. What I still want: [action or amount]", "", "Attached: [papers]"].join("\n"); };
    if (st === "sc") {
      n.due = plus(cd, K.reply);
      rows.push(["You filed on SCORES", w(cd)], ["They must answer by", w(n.due)]);
      if (Q.before(n.due, today)) return done("auto", "Their time <em>ended on " + w(n.due) + "</em>", "The first review, by " + body + ", should start without you asking. SEBI’s rule gives " + K.body + " days for a review.", add([
        "Log in to SCORES and check the status.", "If nothing has moved, call SEBI’s free helpline: 1800 266 7575 or 1800 22 7575.", ODR]));
      evt(n.due, "Answer due on SEBI SCORES", "Then you have " + K.review + " days to ask for a review.");
      return done("waitsc", "Wait for their answer until <em>" + w(n.due) + "</em>", "If it does not solve the problem, you get " + K.review + " days from the date of the answer to ask for a review.", add(["Check SCORES and your email. Look in spam too.", "Do not close the complaint because of a promise on the phone.", ODR]));
    }
    if (st === "rev") {
      n.due = plus(cd, K.body);
      rows.push(["You asked for the review", w(cd)], ["The answer should come by", w(n.due)]);
      if (Q.before(n.due, today)) return done("over", "The first review was due by <em>" + w(n.due) + "</em>", "When it is late, SEBI may take the complaint up itself.", add(["Log in to SCORES and check the status.", "If nothing has moved, call SEBI’s free helpline: 1800 266 7575 or 1800 22 7575.", ODR]));
      evt(n.due, "First review answer due on SEBI SCORES", "Then you have " + K.review + " days to ask SEBI for a second review.");
      return done("waitrev", "Wait until <em>" + w(n.due) + "</em>", "The first reviewer has " + K.body + " days. After its answer you get " + K.review + " days to ask SEBI for a second review.", add(["Check SCORES and your email.", ODR]));
    }
    if (st === "atr" || st === "atr2") {
      var two = st === "atr2";
      n.last = plus(rd, K.review);
      rows.push([two ? "The first reviewer answered" : "The company answered", w(rd)], ["Last day to ask for a review", w(n.last)]);
      if (Q.before(n.last, today)) return done("closed", "The time to ask for a review <em>ended on " + w(n.last) + "</em>", "SCORES closes a complaint when no review is asked for in time.", add([
        "Check the date of the answer once more on SCORES.", k[3] ? "Not solved? Online dispute resolution (ODR) may still be open, through the link on the company’s own website. Registering is free." : "Ask SEBI’s free helpline what you can still do: 1800 266 7575 or 1800 22 7575."]));
      var left = Q.day(n.last) - Q.day(today);
      if (left <= 3) hint = "Not much time is left. Do it today.";
      evt(n.last, "Last day to ask for a review on SEBI SCORES", "Log in to SCORES and give your reasons.");
      return done(two ? "second" : "review", "Ask for the <em>" + (two ? "second" : "first") + " review</em> by " + w(n.last), (left ? "That is " + days(left) + " from today. " : "That is today. ") + (two || own ? "SEBI" : "This one is done by " + body) + (two || own ? " looks at it." : "."),
        add(["Log in to SCORES, open the complaint and ask for a review. Give clear reasons.", ODR]), why((two ? "The first reviewer" : "The company") + " answered on " + w(rd) + "."), "Your reasons for the review");
    }
    return done("odr", k[3] ? "Next is <em>online dispute resolution</em>" : "SCORES is <em>finished</em>", k[3] ? "SCORES can’t do more once SEBI has closed it. In ODR a neutral person tries to settle it, and an arbitrator can decide." : "SEBI’s circular also leaves civil and consumer courts open.", add([
      k[3] ? "Start from the ODR link on the company’s own website. The site is smartodr.in." : "", k[3] ? "Registering is free, and the company pays for conciliation. Ask about the fee before you choose arbitration." : "",
      "Keep every paper from SCORES.", "A civil or consumer court is another way. Ask a lawyer about the time limit."]));
  }
  TB.calc[SLUG] = calc;
  function show(id, on) { var e = document.getElementById(id); if (e) e.hidden = !on; }
  TB.tool({ calc: calc, render: function (r, v) {
    var s = v.st || "none";
    show("ic-c", s === "none" || s === "rep" || s === "sc" || s === "rev");
    show("ic-r", s === "rep" || s === "atr" || s === "atr2");
  } });
})();
