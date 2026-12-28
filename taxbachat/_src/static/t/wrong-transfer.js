/* Sent money to the wrong person (tools/wrong_transfer.py quotes the texts read).
     still out = sent − returned;  Ombudsman, no answer: from complaint date + 30 days + 1, to complaint date + 30 + 90
   A failed payment and a fraud are sent to their own pages. No UPI ID, account number, PIN or name is asked for: the drafts leave [blanks]. */
(function () {
  var TB = window.TB, T = TB.T, Q = TB.eq, K = T.data() || {}, SLUG = "upi-wrong-transfer-help";
  var days = function (n) { return n + (n === 1 ? " day" : " days"); };
  var plus = function (s, n) { return Q.iso(Q.day(s) + n); };
  var HOW = { upi: "UPI", imps: "IMPS", neft: "NEFT or RTGS", oth: "[wallet or other way]" };

  function calc(v) {
    var n = { state: "", out: 0, from: "", till: "", events: 0 };
    var no = function (s) { return { empty: true, emptySub: s, n: n }; };
    var today = Q.today(), what = v.what || "wrong", pd = v.pd || "", amt = Math.max(0, v.amt || 0), back = Math.max(0, v.back || 0), st = v.st || "not", td = st === "not" ? "" : v.td || "", know = v.know || "no";
    var link = function (s, t) { return '<a href="' + TB.base + s + '/">' + t + "</a>"; };
    var rows = [], notes = [], html = "", ev = [];
    var done = function (state, verdict, sub, steps) {
      n.state = state; n.events = ev.length;
      return { verdict: verdict, sub: sub, rows: rows, notes: notes, html: html, n: n, text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows),
        next: '<p><b>Do these in order</b></p><ol class="wt-l"><li>' + steps.join("</li><li>") + "</li></ol>" };
    };

    // Fraud first: it needs no date and cannot wait.
    if (what === "trick" || what === "notme") {
      return done("fraud", "This is <em>fraud</em>, not a wrong transfer", "Different rules apply, and hours matter. Do not wait to fill in a form.", [
        "Call your bank now. Use the number on your card or in its own app, and ask it to block further payments.",
        'Call <a href="tel:1930">1930</a>, the National Cyber Crime Helpline, or report it at <a href="https://cybercrime.gov.in/" rel="noopener">cybercrime.gov.in</a>.',
        link("online-fraud-money-back-checker", "See what the bank may have to return") + ", and copy a complaint."]);
    }
    if (what === "fail") {
      return done("failed", "This is a <em>failed payment</em>", "RBI sets a day by which the money must come back, and ₹100 for each day after it. The same goes for an ID or number that nobody has.", [
        "Do not pay again until you have checked your statement.", link("failed-transaction-compensation-calculator", "See the day it must come back, and what is due") + ".", "If your statement or app says the other person did get it, choose the first line here instead."]);
    }

    if (!pd) return no("Enter the date you paid.");
    if (!Q.valid(pd) || (td && !Q.valid(td))) return no("Enter the dates again: one of them does not exist.");
    if (Q.before(today, pd) || (td && Q.before(today, td))) return no("Enter dates that are not in the future.");
    if (st !== "not" && !td) return no("Enter the date you told your bank or app.");
    if (td && Q.before(td, pd)) return no("Enter a complaint date on or after the day you paid.");
    if (amt && back > amt) return no("Enter a returned amount that is not more than what you sent.");
    if (back && !amt) return no("Enter the amount sent by mistake.");

    var out = amt - back, extra = what === "extra", how = v.how || "upi", sum = amt ? T.money(amt) : "[amount]", rest = amt ? T.money(out) : "[amount]";
    n.out = out;
    rows.push(["Paid on", Q.words(pd)]);
    if (amt) rows.push([extra ? "Extra sent" : "Sent by mistake", T.money(amt)]);
    if (back) rows.push(["Returned", T.money(back)], ["Still out", T.money(out)]);
    if (amt && back === amt) return done("done", "You have it <em>all back</em>", "Nothing more is due.", ["Tell your bank or app, so that it can close your complaint.", "Keep the messages and the entry in your statement."]);

    if (st === "none") {
      n.from = plus(td, K.wait + 1); n.till = plus(td, K.wait + K.window);
      rows.push(["You told the bank or app", Q.words(td)], ["RBI Ombudsman, if it does not answer", "From " + Q.words(n.from)], ["Last day for that", Q.words(n.till)]);
      if (!Q.before(n.from, today)) ev.push({ iso: n.from, slug: SLUG, name: "First day to go to the RBI Ombudsman", line: "Only if the bank has still not answered. This does not mean the money will come back." });
    } else if (st === "said") rows.push(["You told the bank or app", Q.words(td)]);

    var steps = [], bank = "Write to your bank with the complaint below. Ask it to contact the other bank and request a return. Get a complaint number.";
    if (know === "yes") steps.push("Message or call the person now. Use the words below, and ask them to send it back the same way it came.");
    if (know === "shop") steps.push("Contact the shop or company now with your proof of payment, and ask for a refund to the same account.");
    if (st === "not") {
      steps.push(how === "neft" ? "Call your bank now and say it was a mistake." : "Open that payment in the app. Use its help or dispute option, say it was a mistake, and save the reference number.", bank);
    } else if (st === "none") {
      steps.push("Remind your bank in writing. Ask what the other bank replied.",
        Q.before(today, n.from) ? "No answer by " + Q.words(plus(td, K.wait)) + "? You can then go to the RBI Ombudsman." :
          Q.before(n.till, today) ? "The usual time for the RBI Ombudsman ended on " + Q.words(n.till) + ". A later message from the bank can change that. " + link("bank-complaint-escalation", "Check your dates") + "." :
            "You can go to the RBI Ombudsman now. " + link("bank-complaint-escalation", "See how, and by when") + ".");
    } else {
      steps.push("Ask the bank to give its refusal in writing, and to say whether it contacted the other bank.",
        "You can take a refusal to the RBI Ombudsman. It may not help if the bank did nothing wrong. " + link("bank-complaint-escalation", "See your dates") + ".");
    }
    steps.push("Still not returned? Ask a lawyer about a written demand or a court claim. Compare the cost with the amount. Claims have time limits, so do not leave it for long.");

    notes.push("The person who got it by mistake must repay it under section 72 of the Indian Contract Act. The bank cannot promise that they will.");
    if (how === "neft") notes.push("For NEFT, RBI says money is credited by account number alone, and a correct number is the sender’s duty.");
    notes.push("RBI’s ₹100 a day is for failed payments. It is not due here.");
    notes.push("Never share a PIN or OTP, or pay a fee, to get this back.");

    var msg = "Hello. On " + Q.words(pd) + " I sent you " + sum + " by " + HOW[how] + " by mistake. " + (extra ? "It was more than I owed you. " : "It was meant for someone else. ") + (back ? "Thank you for returning " + T.money(back) + ". " : "") +
      "Please send back " + rest + " to the same account it came from. You can check with your own bank first. I will never ask you for a PIN or OTP. Thank you.";
    var draft = ["To: [bank or app]", "Date: [date]", "", "Subject: " + (extra ? "Extra money sent by mistake" : "Money sent to the wrong person by mistake"), "", "On " + Q.words(pd) + " at [time], I sent " + sum + " by " + HOW[how] + ". Transaction number: [number].",
      extra ? "It went to the right person, but it was " + (amt ? T.money(amt) : "[amount]") + " more than I meant to pay." : "I meant to pay [who], but it went to someone else. This was my mistake. It is not a fraud and not a failed payment.",
      (back ? T.money(back) + " has come back. " + rest + " is still out." : "None of it has come back."), ""].concat(
      td ? ["I first told you on " + Q.words(td) + ". " + (st === "said" ? "You said you could not help." : "I have had no answer."), ""] : [],
      ["Please:", "- contact the bank of the person who got it, today, and ask for " + rest + " to be returned;", "- pass on my request to that person, as you may not share their details with me;",
        "- tell me in writing what that bank answered;", "- give me a complaint number.", "", "[Your name]"]).join("\n");
    n.msg = msg; n.draft = draft;
    html += ev.map(function (e) {
      return '<p><button type="button" class="btn ghost small" data-ics-one="' + TB.esc(JSON.stringify(e)) + '" data-file="wrong-transfer-' + e.iso + '.ics">Add ' + Q.words(e.iso) + " to my calendar</button></p>";
    }).join("");
    var box = function (id, title, txt, c) {
      return "<h3>" + title + '</h3><textarea id="' + id + '" class="wt-m' + c + '" readonly aria-label="' + title + '">' + TB.esc(txt) + '</textarea><p><button type="button" class="btn ghost small" data-copy-from="' + id + '">Copy</button></p>';
    };
    if (know !== "no") html += box("wt-msg", know === "shop" ? "Message to the shop or company" : "Message to the person", msg, " wt-s");
    html += box("wt-draft", "Complaint to your bank or app", draft, "") + "<p>Fill the blanks and keep only what is true. Never write a PIN or OTP.</p>";

    return done("mistake", st === "not" ? "Ask for it back <em>today</em>. A refund is not certain" : "Keep asking. A refund is <em>not certain</em>",
      (amt ? T.money(out) + " is still out. " : "") + "The person should return it by law, but we found no RBI rule that makes the bank take it back.", steps);
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc, render: function (r, v) { var e = document.getElementById("wt-td"); if (e) e.hidden = v.st === "not"; } });
})();
