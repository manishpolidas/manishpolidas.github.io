/* Life certificate: when it is due, how to give it, and a note (sources: tools/life_cert.py). K = RULE.
     central: a window every year, 1 November (1 October from 80) to 30 November;  EPS: last date + 12 months, less a day
     others: the month the visitor picks, or "ask" */
(function () {
  var TB = window.TB, T = TB.T, Q = TB.eq, K = T.data() || {}, SLUG = "life-certificate-due-checker";
  var days = function (n) { return n + (n === 1 ? " day" : " days"); };
  var two = function (n) { return (n < 10 ? "0" : "") + n; };

  function calc(v) {
    var n = { state: "", from: "", to: "", left: null, draft: "" }, today = Q.today(), w = Q.words, D = Q.day;
    var no = function (s) { return { empty: true, emptySub: s, n: n }; };
    var kind = v.kind || "cen", old = v.a80 === "yes", last = v.last || "", om = +(v.om || 0), how = v.how || "ph", stop = v.stop === "yes";
    if (!last) return no("Enter the date of the last life certificate.");
    if (!Q.valid(last)) return no("Enter the date again: it does not exist.");
    if (Q.before(today, last)) return no("Enter a date that is not in the future.");

    var rows = [["Last given", w(last)]], notes = [], ev = [], steps = [], verdict, sub, state, from = "", to = "";
    if (kind === "eps") {
      to = Q.iso(D(Q.addMonths(last, K.valid)) - 1);
      var left = D(to) - D(today);
      state = left < 0 ? "late" : left <= K.soon ? "soon" : "done";
      n.left = left;
      rows.push(["Good up to", w(to)]);
      verdict = state === "late" ? "It <em>ran out on " + w(to) + "</em>" : state === "soon" ? "Give a new one by <em>" + w(to) + "</em>" : "Not due yet: good up to <em>" + w(to) + "</em>";
      sub = state === "late" ? "Give a new one now. You need not wait for November." : (left ? days(left) + " left. " : "That is today. ") + "An EPS certificate lasts one year, and you can give it in any month.";
      notes.push("EPFO announced the one-year rule in November 2020. We found nothing newer that changes it.");
    } else if (kind === "cen" || om) {
      var a = kind === "cen" ? (old ? K.start80 : K.start) : om, b = kind === "cen" ? K.end : om;
      var win = function (y) { return [y + "-" + two(a) + "-01", Q.iso(D(Q.addMonths(y + "-" + two(b) + "-01", 1)) - 1)]; };
      var y = +today.slice(0, 4), c = win(y);
      if (Q.before(today, c[0])) { y -= 1; c = win(y); }        // the latest window that has started
      var nx = win(y + 1), open = !Q.before(c[1], today);
      if (!Q.before(last, c[0])) {
        state = "done"; from = nx[0]; to = nx[1];
        verdict = "Done. The next is due from <em>" + w(from) + "</em>"; sub = "You have until " + w(to) + " that year.";
      } else {
        from = c[0]; to = c[1]; n.left = D(to) - D(today);
        var early = D(c[0]) - D(last) <= K.early;
        if (open) {
          state = "now"; verdict = "Give it now: the last day is <em>" + w(to) + "</em>"; sub = n.left ? days(n.left) + " left." : "That is today.";
        } else if (early) {
          state = "early"; verdict = "<em>Ask if it counted</em>: you gave it before the dates"; sub = "The dates were " + w(from) + " to " + w(to) + ". If the office did not take it, give a new one now.";
        } else {
          state = "late"; verdict = "It is late: <em>give it now</em>"; sub = "The last day was " + w(to) + ". Do not wait for next year.";
        }
        if (early && open) notes.push("You gave one shortly before the dates began. Ask if it counts. If you are not sure, give it again.");
      }
      rows.push([state === "done" ? "Next dates" : "Dates", w(from) + " to " + w(to)]);
      if (kind !== "cen") notes.push("This uses the month you picked. Check it with your pension office.");
      else if (old) notes.push("The October start is for pensioners who are 80 or older.");
    } else {
      state = "ask"; verdict = "<em>Ask your pension office</em> for its dates";
      sub = "We could not confirm the dates for this pension. Many offices ask in November or December. Pick the month above once you know it.";
      if (D(today) - D(last) >= 365) notes.push("Your last certificate is about a year old or more. Give a new one now if the office will take it.");
    }
    n.from = from; n.to = to;
    var due = state === "late" || state === "early" || state === "now" || state === "soon";
    if (stop) {
      if (due || state === "ask") { verdict = "Give the certificate now, then <em>ask for the pension back</em>"; sub = "The missing certificate may be the reason, but ask. Send the letter with your proof."; }
      else { verdict = "Your certificate looks fine: <em>ask why the pension stopped</em>"; sub = "Show the receipt or SMS for " + w(last) + ". It may not have reached the office, or the reason may be different."; }
      rows.push(["Pension", "Stopped"]);
    }
    n.state = state;

    var way = { ph: ["Phone at home", "Use the Jeevan Pramaan and Aadhaar Face RD apps, from the phone’s own app store. A family member can hold the phone."],
      out: ["Bank or post office", "Go to the bank branch or a post office. Take the Aadhaar card, the linked phone, the pension order number and the passbook."],
      bed: ["Someone comes home", "Ask the post office to send a postman, or use its Post Info app. The charge is " + T.money(K.fee) + ". Your bank may also send someone."] }[how];
    rows.push(["Easiest way", way[0]]);
    if (stop || due || state === "ask") {
      if (state === "early") steps.push("Ask the bank or pension office if the certificate of " + w(last) + " was accepted.");
      if (state === "ask") steps.push("Ask the pension office which month it wants, and if it takes the digital certificate.");
      if (due || state === "ask") steps.push(way[1]);
    } else steps.push("Nothing to do now. Add the date to your calendar.", "When it is time: " + way[1].charAt(0).toLowerCase() + way[1].slice(1));
    steps.push("Keep the SMS or the signed receipt. Banks must give one.");
    if (stop) steps.push("Send the letter to " + (kind === "eps" ? "the EPFO office, with a copy to the bank" : "the bank or pension office") + ". Ask for a dated copy.",
      'Bank not acting in 30 days? <a href="' + TB.base + 'bank-complaint-escalation/">See your next step</a>.');
    steps.push("Never do this through a link or a caller. Never read out an OTP.");

    // Reminder: the day the next dates open (or a month before an EPS certificate runs out), while that day is ahead.
    var evAdd = function (iso, name) { if (Q.before(today, iso)) ev.push({ iso: iso, slug: SLUG, name: name, line: "Use the bank, the post office or the Jeevan Pramaan app. Never a link from a message." }); };
    if (kind === "eps") { evAdd(Q.iso(D(to) - K.soon), "Give the EPS life certificate this month"); evAdd(to, "Last day of the EPS life certificate"); }
    else if (from) { evAdd(from, "Give the life certificate this month"); evAdd(Q.iso(D(to) - 5), "Life certificate: last days"); }

    var head, L;
    if (stop) {
      head = "A letter to edit";
      L = ["To: " + (kind === "eps" ? "The Officer in charge, [EPFO office]" : "The Branch Manager, [bank and branch, or pension office]"), "Date: [date]", "", "Subject: My pension has stopped", "",
        "My pension has not come since [month and year].",
        due || state === "ask" ? "I gave my life certificate on [date], by [phone / post office / bank]. A copy of the proof is attached." : "I gave my life certificate on " + w(last) + ". A copy of the proof is attached.", "",
        "Please:", "- restart my pension;", "- pay the months that were held back, and tell me the date;", "- tell me in writing if there is any other reason it stopped;", "- give me a dated receipt for this letter.", "",
        "I will show my pension order at the counter.", "", "[Name and signature]"];
    } else {
      head = "A note for the family";
      L = ["Life certificate reminder", "", "Pensioner: [name]", "Last given: " + w(last),
        kind === "eps" ? "Give the next one by: " + w(to) : state === "ask" ? "Next dates: ask the pension office" : (state === "late" || state === "early" ? "It was due by " + w(to) + ". Do it now." : "Give the next one: " + w(from) + " to " + w(to)),
        "How: " + way[0].toLowerCase(), "Who will help: [name]", "Backup person: [name]", "Where the receipt is kept: [place]", "",
        "Take: Aadhaar card, linked phone, pension order, passbook.", "Do not write those numbers on this note.",
        "If anyone calls about this and wants an OTP, a link or money: hang up, and call me."];
    }
    n.draft = L.join("\n"); n.events = ev.length;
    return {
      verdict: verdict, sub: sub, rows: rows, notes: notes,
      html: (ev.length ? "<p>" + ev.map(function (e) {
        return '<button type="button" class="btn ghost small" data-ics-one="' + TB.esc(JSON.stringify(e)) + '" data-file="life-certificate-' + e.iso + '.ics">Add ' + w(e.iso) + " to my calendar</button>";
      }).join(" ") + "</p>" : "") + "<h3>" + head + "</h3><p>Your own words. Fill the blanks, and keep only what is true.</p>" +
        '<textarea id="lc-draft" class="lc-m" readonly aria-label="' + head + '">' + TB.esc(n.draft) + '</textarea><p><button type="button" class="btn ghost small" data-copy-from="lc-draft">Copy</button></p>',
      next: '<p><b>What to do</b></p><ul class="lc-l"><li>' + steps.join("</li><li>") + "</li></ul>",
      n: n, text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
