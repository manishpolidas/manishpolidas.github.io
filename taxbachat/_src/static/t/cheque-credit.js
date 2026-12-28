/* Cheque credit time (tools/cheque_credit.py quotes the RBI texts).
     day it goes for clearing = the deposit day, or the next day if after hours, in a drop box or not sure; then the next working day, then any holidays added
     money due = that day, by 8 pm;  days late = credited (or today) − that day;  interest = amount × the visitor's rate × days ÷ 365
   No account number, cheque number or name is asked for: the letter leaves [blanks]. */
(function () {
  var TB = window.TB, T = TB.T, Q = TB.eq, K = T.data() || {}, SLUG = "cheque-credit-time-checker";
  var days = function (n) { return n + (n === 1 ? " day" : " days"); };
  // Bank working day: not a Sunday, nor the second or fourth Saturday.
  function work(n) {
    var d = new Date(n * 864e5), w = d.getUTCDay(), k = Math.ceil(d.getUTCDate() / 7);
    return !(w === 0 || (w === 6 && (k === 2 || k === 4)));
  }
  function roll(n) { while (!work(n)) n++; return n; }

  function calc(v) {
    var n = { state: "", send: "", due: "", late: 0, interest: 0, events: 0 };
    var no = function (s) { return { empty: true, emptySub: s, n: n }; };
    var today = Q.today(), dd = v.dd || "", st = v.st || "no", cr = st === "yes" ? v.cr || "" : "", tm = v.tm || "early", amt = Math.max(0, v.amt || 0), rate = Math.max(0, v.rate || 0);
    var hol = Math.min(15, Math.max(0, Math.round(v.hol || 0)));
    if (!dd) return no("Enter the date you gave the cheque to the bank.");
    if (!Q.valid(dd) || (cr && !Q.valid(cr))) return no("Enter the dates again: one of them does not exist.");
    if (Q.before(today, dd) || (cr && Q.before(today, cr))) return no("Enter dates that are not in the future.");
    if (Q.before(dd, K.start)) return no("Enter a deposit date from " + Q.words(K.start) + " on. The new clearing hours began that day.");
    if (st === "yes" && !cr) return no("Enter the date the money was credited.");
    if (cr && Q.before(cr, dd)) return no("Enter a credit date on or after the day you gave the cheque.");
    if (rate > 36) return no("Enter the yearly interest rate, such as 4. Yours looks too high.");

    var money = amt ? T.money(amt) : "[amount]", rows = [["Given to the bank", Q.words(dd)]], notes = [], html = "", ev = [];
    var done = function (state, verdict, sub, steps, letter) {
      n.state = state; n.events = ev.length; n.letter = letter || "";
      html += ev.map(function (e) {
        return '<p><button type="button" class="btn ghost small" data-ics-one="' + TB.esc(JSON.stringify(e)) + '" data-file="cheque-credit-' + e.iso + '.ics">Add ' + Q.words(e.iso) + " to my calendar</button></p>";
      }).join("");
      if (letter) html += '<h3>A letter to your bank</h3><p>Copy it, fill the blanks, and keep only what is true.</p><textarea id="cq-letter" class="cq-m" readonly aria-label="A letter to your bank">' + TB.esc(letter) +
        '</textarea><p><button type="button" class="btn ghost small" data-copy-from="cq-letter">Copy</button></p>';
      return {
        verdict: verdict, sub: sub, rows: rows, notes: notes, html: html, n: n, text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows),
        next: '<p><b>What to do</b></p><ul class="cq-l"><li>' + steps.join("</li><li>") + "</li></ul>"
      };
    };
    var link = function (s, t) { return '<a href="' + TB.base + s + '/">' + t + "</a>"; };
    var omb = "No answer in " + days(K.wait) + ", or a bad one? " + link("bank-complaint-escalation", "See when you can go to the RBI Ombudsman") + ".";
    var head = ["To: The Branch Manager, [bank and branch]", "Date: [date]", ""];

    if (st === "ret") {
      return done("returned", "The cheque came back <em>unpaid</em>", "No money is due from the bank. Strict dates now run for getting it from the person who wrote the cheque.", [
        "Ask the bank for the cheque and the return slip with the reason.", link("cheque-bounce-timeline", "See the last date for the written notice") + ".",
        "Do this soon. The time runs from the day the bank told you."]);
    }
    if (v.own === "same") {
      if (cr) rows.push(["Credited", Q.words(cr)]);
      return done("same", "Your <em>bank’s own policy</em> sets the time", "A cheque from the same bank need not go through the clearing house, so RBI’s clearing hours do not cover it.", [
        "Look for “cheque collection policy” on the bank’s website.", "Ask the branch for the time it promises, and for interest if it missed that.", omb],
        cr ? "" : head.concat(["Subject: Cheque given on " + Q.words(dd) + ", not credited", "", "I gave a cheque for " + money + ", drawn on your own bank, on " + Q.words(dd) + ". It is not in my account yet.", "", "Please:",
          "- credit it now, or tell me in writing why not;", "- tell me the time your cheque collection policy allows, and pay any interest it gives for delay;", "- give me a complaint number.", "", "[Your name]"]).join("\n"));
    }

    var slow = tm !== "early", s = roll(Q.day(dd) + (slow ? 1 : 0)), i;
    for (i = 0; i < hol; i++) s = roll(s + 1);
    var due = Q.iso(s), end = cr || today, late = Math.max(0, Q.day(end) - s), old = Q.before(dd, K.newHours);
    n.send = n.due = due; n.late = late;
    rows.push(["Should go for clearing", Q.words(due)], ["Other bank must answer", Q.words(due) + ", by " + K.answerBy], ["Money should come", Q.words(due) + ", by " + K.creditBy]);
    if (cr) rows.push(["Credited", Q.words(cr)]);
    if (cr || late) rows.push(["Days late", late ? days(late) : "None"]);
    if (late && amt && rate) {
      n.interest = amt * rate / 100 * late / 365;
      rows.push(["Interest at " + rate + "% a year", T.money(n.interest)]);
    }
    if (tm === "box" || tm === "dk") notes.push("The time is not certain, so this uses the next working day. If your bank took it the same day, the money could come sooner.");
    if (old) notes.push("Until " + Q.words(K.newHours) + " the clearing house took cheques until " + K.inByOld + ". If yours went in between " + K.inBy + " and then, choose “before " + K.inBy + "”.");
    if (hol) notes.push("Each holiday you entered moves the day one working day later.");
    else notes.push("A local bank holiday can move this by a day. Add any under the optional part.");
    if (!cr) notes.push("RBI says banks must send cheques “as soon as possible”. It gives no exact hour, so ask your branch when it sent yours.");
    if (late && !rate) notes.push("Your bank’s policy sets the interest for delay. Enter its rate to see the amount.");

    var ask = "- pay the interest your cheque collection policy gives for this delay" + (n.interest ? ", about " + T.money(n.interest) + (cr ? "" : " so far") + " at " + rate + "% a year" : "") + ";";
    var why = "Under RBI’s continuous clearing rules (circular of 13 August 2025, changed on 24 December 2025), the paying bank must answer by " + K.answerBy + " and my bank must pay within one hour of settlement. ";
    if (cr) {
      if (!late) return done("ontime", "It came <em>in time</em>", "The money was due by " + K.creditBy + " on " + Q.words(due) + ".", ["Nothing more to do. Keep the slip until the entry shows in your statement."]);
      return done("came", "It came <em>" + days(late) + " late</em>", n.interest ? "Interest at the rate you entered is about " + T.money(n.interest) + "." : "Your bank may owe you interest under its own policy.", [
        "Check your statement: the bank should pay any interest without being asked.", "Not there? Send the letter below.", omb],
        head.concat(["Subject: Cheque credited late", "", "I gave a cheque for " + money + " on " + Q.words(dd) + ". It was credited only on " + Q.words(cr) + ".", "",
          why + "If you sent it for clearing on time, the money should have come by " + Q.words(due) + ".", "", "Please:", ask, "- tell me the date you sent the cheque for clearing;", "- give me a complaint number and a written answer.", "", "[Your name]"]).join("\n"));
    }
    if (!late) {
      ev.push({ iso: due, slug: SLUG, name: "Cheque money due by " + K.creditBy, line: "If it is not in the account, ask the branch when it was sent for clearing." });
      return done("wait", "The money should come by <em>" + K.creditBy + " on " + Q.words(due) + "</em>", "That is if your bank sends the cheque for clearing that day and the other bank does not refuse it.", [
        "Keep the stamped slip.", "Do not spend the money until you see it in the account.", "Not there after that? Come back here for a letter."]);
    }
    return done("late", "It is <em>" + days(late) + " late</em>", "The money should have come by " + K.creditBy + " on " + Q.words(due) + ", if your bank sent it on time. If the other bank gave no answer by " + K.answerBy + ", the cheque counts as approved.", [
      "Check that it was not returned unpaid. If it was, " + link("cheque-bounce-timeline", "other dates apply") + ".", "Ask the branch when it sent the cheque, and what answer came.", "Send the letter below and note the complaint number.", omb],
      head.concat(["Subject: Cheque not credited", "", "I gave a cheque for " + money + " on " + Q.words(dd) + ". It is still not in my account.", "",
        why + "If the paying bank does not answer in time, the cheque is treated as approved. If you sent it for clearing on time, the money should have come by " + Q.words(due) + ".", "", "Please:",
        "- tell me the date and time you sent the cheque for clearing, and the answer you got;", "- credit the money now. If the cheque was returned, give me the cheque and the return slip. If it is lost, tell me today;",
        ask, "- give me a complaint number and a written answer.", "", "[Your name]"]).join("\n"));
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc, render: function (r, v) { var e = document.getElementById("cq-cr"); if (e) e.hidden = v.st !== "yes"; } });
})();
