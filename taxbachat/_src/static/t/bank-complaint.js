/* Bank complaint: can it go to the RBI Ombudsman, and by when (tools/bank_complaint.py quotes RBI's questions 13 to 32).
     limit = complaint date + 30 days, or the longer time RBI sets;  first day = the reply, or the day after limit
     last day = the later of limit and the last message, + 90 days
   No names or numbers are asked for: the summary leaves [blanks]. */
(function () {
  var TB = window.TB, T = TB.T, Q = TB.eq, K = T.data() || {}, SLUG = "bank-complaint-escalation";
  var days = function (n) { return n + (n === 1 ? " day" : " days"); };
  var plus = function (s, n) { return Q.iso(Q.day(s) + n); };
  var later = function (a, b) { return Q.before(a, b) ? b : a; };

  var ABOUT = {
    oth: "[say what went wrong]", fail: "a payment that failed after my account was debited", fold: "a fraudulent electronic payment", fnew: "a fraudulent electronic payment",
    fabr: "a fraudulent electronic payment that went abroad", card: "a credit card that was not closed when I asked", chg: "a wrong charge or interest",
    loan: "my loan or its papers", score: "wrong details in my credit report"
  };
  var HELP = {
    fail: ["failed-transaction-compensation-calculator", "Work out what is due for a failed payment"], fold: ["online-fraud-money-back-checker", "See what the bank must return after fraud"],
    card: ["credit-card-closure-compensation", "Work out what is due for a card not closed"]
  };
  HELP.fnew = HELP.fabr = HELP.fold;
  var BAR = {
    court: "It does not take a matter that a court, tribunal or arbitrator has, or has decided. A police case alone does not count.",
    omb: "It does not take the same matter twice.",
    biz: "It does not look at a company’s business decisions, such as refusing a loan. If the company broke a rule or its own promise, say that instead.",
    staff: "It does not take job disputes, or complaints against a company’s managers.",
    order: "It does not take complaints about action taken to obey a court, police or other authority. Ask the company for a copy of the order."
  };

  function calc(v) {
    var n = { state: "", limit: "", from: "", last: "", safe: "", events: 0 };
    var no = function (s) { return { empty: true, emptySub: s, n: n }; };
    var today = Q.today(), st = v.st || "none", cd = st === "not" ? "" : v.cd || "", rd = st === "not" ? "" : v.rd || "", co = v.co || "bank", about = v.about || "oth";
    var loss = v.loss || 0, con = v.con || 0, dis = v.dis || 0, rows = [], notes = [], ev = [], hint = "";
    var ask = function () {
      if (loss) rows.push(["Money you want back", T.money(loss) + ". No limit on this"]);
      if (con) rows.push(["Other loss", T.money(con)]);
      if (dis) rows.push(["Time, costs and distress", T.money(dis)]);
      if (con > K.other) notes.push("The Ombudsman can give up to " + T.money(K.other) + " for other loss. Asking for more can get the complaint turned away.");
      if (dis > K.stress) notes.push("The most for time, costs and distress is " + T.money(K.stress) + ".");
    };
    var done = function (state, verdict, sub, draft, head, steps) {
      n.state = state; n.events = ev.length; n.draft = draft || "";
      var html = ev.length ? "<p>" + ev.map(function (e) {
        return '<button type="button" class="btn ghost small" data-ics-one="' + TB.esc(JSON.stringify(e)) + '" data-file="bank-complaint-' + e.iso + '.ics">Add ' + Q.words(e.iso) + " to my calendar</button>";
      }).join(" ") + "</p>" : "";
      if (draft) html += "<h3>" + head + '</h3><p>Copy it, fill the blanks, and keep only what is true.</p><textarea id="bc-draft" class="bc-m" readonly aria-label="' + head + '">' + TB.esc(draft) +
        '</textarea><p><button type="button" class="btn ghost small" data-copy-from="bc-draft">Copy</button></p>';
      if (HELP[about]) steps.push('<a href="' + TB.base + HELP[about][0] + '/">' + HELP[about][1] + "</a>.");
      return {
        verdict: verdict, sub: sub, rows: rows, hint: hint, notes: notes, html: html,
        next: '<p><b>What to do</b></p><ul class="bc-l"><li>' + steps.join("</li><li>") + "</li></ul>",
        n: n, text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows)
      };
    };

    if (co === "hfc" || co === "oth") {
      return done("out", "The RBI Ombudsman <em>does not cover this</em>",
        co === "hfc" ? "Its scheme leaves out housing finance companies." : "It covers banks, some loan companies, wallets and credit score companies.", "", "", [
          "Complain to the company in writing first, and keep the complaint number.",
          co === "hfc" ? "Call RBI on 14448 and ask which office takes complaints about this company." : "Find the regulator for that company, and use its own complaint system.",
          "Keep proof of every message."]);
    }
    if (BAR[v.bar]) {
      return done("barred", "The Ombudsman is <em>likely to turn this away</em>", BAR[v.bar], "", "", [
        "Call RBI on 14448 if you are not sure your case fits this.", "For another way forward, ask a lawyer or a consumer helpline."]);
    }
    if (co === "ucb") notes.push("If the bank is not a “scheduled” one, it is covered only with deposits of ₹50 crore or more. Ask the bank, or call 14448.");
    if (co === "nbfc") notes.push("This holds if the company takes deposits, or deals with customers and has assets of ₹100 crore or more. A few types are left out. Ask the company, or call 14448.");
    if (co === "cic" || about === "score") notes.push("Some credit report disputes have their own route under section 18 of the Credit Information Companies (Regulation) Act, 2005. The Ombudsman does not take those.");
    if (v.bar === "adv") notes.push("A lawyer can’t file it for you, unless it is the lawyer’s own complaint. File it yourself, or authorise someone else in writing.");

    var sums = [];
    if (loss) sums.push("- return " + T.money(loss) + ";");
    if (con) sums.push("- pay " + T.money(con) + " for the other loss this caused me: [say what it was];");
    if (dis) sums.push("- pay " + T.money(dis) + " for my time, expenses and distress;");

    if (st === "not") {
      ask();
      return done("first", "Complain to <em>the company first</em>", "The Ombudsman needs proof that you did. It can step in after " + days(K.wait) + " without a reply, or once you get a reply that does not solve it.",
        ["To: [name of the company and branch]", "Date: [date]", "", "Subject: Complaint about " + ABOUT[about], "", "1. What happened: [dates and facts, in order]", "2. Why it is wrong: [reason]", "",
          "Please:"].concat(sums, ["- put this right: [what you want done];", "- give me a complaint number today and a written answer.", "",
          "If this is not settled in time, I will take it to the RBI Ombudsman.", "", "[Your name]"]).join("\n"), "A complaint to the company", [
          "Send it by the company’s website, app or email, or hand it in and get a stamped copy.", "Note the complaint number and the date.", "Come back here with that date to see when you can go further."]);
    }

    if (!cd) return no("Enter the date they got your complaint.");
    if (!Q.valid(cd) || (rd && !Q.valid(rd))) return no("Enter the dates again: one of them does not exist.");
    if (Q.before(today, cd) || (rd && Q.before(today, rd))) return no("Enter dates that are not in the future.");
    if (rd && Q.before(rd, cd)) return no("Enter a message date on or after the day they got your complaint.");
    if (st === "rep" && !rd) return no("Enter the date of their reply.");
    if (st === "none" && rd) return no("Choose what they said in that message, or clear its date.");

    var wait = Math.max(K.wait, (K.fraud || {})[about] || 0, Math.round(v.days || 0)), limit = plus(cd, wait), rep = st === "rep";
    var from = rep ? rd : plus(limit, 1), last = plus(rd ? later(limit, rd) : limit, K.window), safe = plus(rep ? rd : limit, K.window);
    n.wait = wait; n.limit = limit; n.from = from; n.last = last; n.safe = safe;
    rows.push(["They got your complaint", Q.words(cd)], ["Their time to reply", days(wait) + ", to " + Q.words(limit)]);
    if (rd) rows.push([rep ? "They replied" : "Their last message", Q.words(rd)]);
    rows.push(["Ombudsman: first day", Q.words(from)], ["Ombudsman: last day", Q.words(last)]);
    if (safe !== last) {
      rows.push(["Safer to file by", Q.words(safe)]);
      notes.push("RBI counts the " + K.window + " days from the end of the reply time or the last message, whichever is later. The safer date uses the earlier one, in case yours is read differently.");
    }
    ask();
    if (wait > K.wait && (K.fraud || {})[about] === wait) notes.push("RBI gives " + days(wait) + " to settle this kind of fraud complaint, so the longer time is used.");
    else if (wait > K.wait) notes.push("This uses the " + days(wait) + " you entered. Check that RBI, NPCI or the card network really sets it.");
    if (st === "ack") notes.push("A message that only says “we are looking into it” is not an answer, so the reply time is still counted in full.");
    notes.push("Your complaint to the company must also have been made within the legal time limit for claims. This page does not work that out. If the problem is years old, ask a lawyer.");

    var draft = ["Complaint to the RBI Ombudsman: my summary", "", "1. Against: [company, branch and address]", "2. My complaint to it: number [number], received on " + Q.words(cd) + ". Copy attached.",
      "3. Its answer: " + (rep ? "it replied on " + Q.words(rd) + ". I am not satisfied because [reason]. Copy attached." : st === "ack" ? (rd ? "its last message was on " + Q.words(rd) + ". " : "") + "It has given no final answer." : "none, " + days(Q.day(today) - Q.day(cd)) + " after it got my complaint."),
      "4. About: " + ABOUT[about] + ".", "5. Facts, in order: [dates, amounts and transaction numbers]", "", "I ask the Ombudsman to direct it to:"].concat(sums, [
      "- put this right: [what you want done].", "", "This matter is not before any court, tribunal or arbitrator, and I have not brought it to the Ombudsman before.", "", "Attached: [list of papers]", "[Your name, mobile number, email and full postal address]"]).join("\n");
    var title = "A summary for the Ombudsman", evt = function (iso, name, line) { if (!Q.before(iso, today)) ev.push({ iso: iso, slug: SLUG, name: name, line: line }); };
    var file = "File at cms.rbi.org.in, or by email to crpc@rbi.org.in. It is free. Call 14448 for help.";
    var papers = "Keep ready: your complaint and its number, their reply if any, and papers that prove the loss.";

    if (Q.before(today, from)) {
      evt(from, "First day to go to the RBI Ombudsman", "Go if there is still no answer, or a bad one.");
      evt(last, "Last day to go to the RBI Ombudsman", "A later message from the company can move this date.");
      return done("wait", "Wait until <em>" + Q.words(from) + "</em>", "They have until " + Q.words(limit) + " to answer. If they say no before that, you can go to the RBI Ombudsman at once.", draft, title, [
        "Remind them in writing, and ask for a final answer.", papers, "No answer by " + Q.words(limit) + "? File from " + Q.words(from) + "."]);
    }
    if (!Q.before(last, today)) {
      var left = Q.day(last) - Q.day(today);
      if (Q.before(safe, today)) hint = "The safer date has passed. File today if you can.";
      else if (left <= 15) hint = "Not much time is left. File now.";
      evt(safe, safe === last ? "Last day to go to the RBI Ombudsman" : "Safer last day to go to the RBI Ombudsman", "File at cms.rbi.org.in. It is free.");
      return done("open", "You can go to the RBI Ombudsman <em>now</em>", "File by " + Q.words(last) + ". " + (left ? "That is " + days(left) + " from today." : "That is today."), draft, title, [file, papers, "Save the complaint number. You can track it on the same site."]);
    }
    return done("late", "The time to file <em>ended on " + Q.words(last) + "</em>", "The Ombudsman can turn away a complaint made after that. If the company wrote to you later, enter that date.", "", "", [
      "Check for any later letter, email or message from them.", "Call RBI on 14448 and ask what you can still do.", "Ask a lawyer or a consumer helpline about other ways. Those have time limits too."]);
  }
  TB.calc[SLUG] = calc;
  // Show the date boxes only when they apply.
  function show(id, on) { var e = document.getElementById(id); if (e) e.hidden = !on; }
  TB.tool({ calc: calc, render: function (r, v) { show("bc-dates", v.st !== "not"); } });
})();
