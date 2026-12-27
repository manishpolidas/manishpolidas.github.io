/* Credit card not closed (tools/card_closure.py quotes paragraph 19 of the RBI directions).
     due  = the 7th working day after the request, skipping the days the cardholder took to clear the dues
     late = date closed (or today) − the later of due and the day the dues were cleared, in calendar days;  × ₹500 */
(function () {
  var TB = window.TB, T = TB.T, Q = TB.eq, K = T.data() || {}, money = T.money, SLUG = "credit-card-closure-compensation";
  var days = function (n) { return n + (n === 1 ? " day" : " days"); };
  var plus = function (s, n) { return Q.iso(Q.day(s) + n); };
  // Bank working day: not a Sunday, nor the second or fourth Saturday. Other holidays are the visitor's to add.
  function work(n) {
    var w = (((n + 4) % 7) + 7) % 7, k = Math.ceil(new Date(n * 864e5).getUTCDate() / 7);
    return w !== 0 && !(w === 6 && (k === 2 || k === 4));
  }
  // The k-th working day after a, leaving out the days after s up to e (the cardholder's own time to pay).
  function dueDay(a, k, s, e) {
    var i = Q.day(a), from = s ? Q.day(s) : 0, to = s ? Q.day(e) : 0;
    while (k > 0) { i++; if (work(i) && !(s && i > from && i <= to)) k--; }
    return Q.iso(i);
  }

  function calc(v) {
    var n = { state: "", due: "", late: null, comp: null, bal: null, from: "", till: "", events: 0 };
    var no = function (s) { return { empty: true, emptySub: s, n: n }; };
    var today = Q.today(), rq = v.rq || "", owed = v.du === "yes", pd = owed ? v.pd || "" : "", told = owed ? v.told || "" : "", cl = v.cl || "", cp = v.cp || "";
    if (!rq) return no("Enter the date you asked to close the card.");
    var all = [rq, pd, told, cl, cp].filter(Boolean);
    if (all.some(function (s) { return !Q.valid(s); })) return no("Enter the dates again: one of them does not exist.");
    if (all.some(function (s) { return Q.before(today, s); })) return no("Enter dates that are not in the future.");
    if (Q.before(rq, K.start)) return no("Enter a request date from " + Q.words(K.start) + " on. The rule began that day.");
    if (all.some(function (s) { return Q.before(s, rq); })) return no("Enter dates on or after the day you asked. If you had paid everything before that, choose No.");
    if (pd && told && Q.before(pd, told)) return no("Enter a payment date on or after the day they told you the amount.");
    if (cl && owed && (!pd || Q.before(cl, pd))) return no("Enter the date you paid it all, on or before the day the card was closed.");

    var hol = Math.min(20, Math.max(0, Math.round(v.hol || 0))), got = Math.max(0, v.got || 0), rows = [["You asked on", Q.words(rq)]], notes = [], ev = [], verdict, sub, html = "";
    if (owed && !pd) {
      n.state = "dues";
      rows.push(["Amount due", "Not all paid yet"]);
      return {
        verdict: "Pay what you owe first. <em>Nothing is due to you yet</em>",
        sub: "The time you take to pay does not count against them, and the " + money(K.perDay) + " a day needs a card with nothing owed on it.",
        rows: rows, n: n, notes: ["They must tell you the exact amount when you ask, without waiting for the next bill. If they have not, ask in writing and keep the date.",
          "Think a charge is wrong? Dispute it in writing now. An unpaid charge can hold up the closing."], csv: [["Item", "Value"]].concat(rows)
      };
    }

    var due = dueDay(rq, K.work + hol, pd ? told || rq : "", pd), start = pd && Q.before(due, pd) ? pd : due, end = cl || today;
    var late = Math.max(0, Q.day(end) - Q.day(start)), comp = late * K.perDay, bal = Math.max(0, comp - got);
    n.due = due; n.late = late; n.comp = comp; n.bal = bal;
    if (late && got >= comp) {
      n.state = "paid"; verdict = "You have been paid <em>all that is due</em>" + (cl ? "" : " so far");
      sub = money(comp) + " was due for " + days(late) + ".";
    } else if (late) {
      n.state = "late"; verdict = "<em>" + money(bal) + "</em> is due to you" + (cl ? "" : " so far");
      sub = "The last day to close it was " + Q.words(due) + ". " + (cl ? "It was closed late: " + days(late) + " of delay count." : "So far " + days(late) + " of delay count, and " + money(K.perDay) + " is added each day until it is closed.");
    } else if (cl) {
      n.state = "ok"; verdict = "It was closed in time. <em>Nothing is due</em>"; sub = "The last day was " + Q.words(due) + ".";
    } else {
      n.state = "wait"; verdict = "They have until <em>" + Q.words(due) + "</em>"; sub = "If it is still open after that, " + money(K.perDay) + " is due for each day.";
    }

    if (pd) rows.push(["You paid it all on", Q.words(pd)]);
    rows.push(["Last day to close it", Q.words(due)], [cl ? "Closed on" : "Checked on", Q.words(end) + (cl ? "" : " (today)")], ["Days that count", late ? days(late) : "None"]);
    if (late) rows.push([days(late) + " × " + money(K.perDay), money(comp)]);
    if (late && got) rows.push(["Already paid to you", money(got)], ["Still due", money(bal)]);
    var open = !cl || bal > 0;
    if (!cl && !Q.before(due, today)) ev.push({ iso: due, slug: SLUG, name: "Last day for the bank to close my credit card", line: "Still open after this? Compensation is due for each day." });
    if (cp && open) {
      n.from = plus(cp, K.wait + 1); n.till = plus(cp, K.wait + K.window);
      rows.push(["No reply? RBI Ombudsman", Q.words(n.from) + " to " + Q.words(n.till)]);
      if (!Q.before(n.till, today)) ev.push({ iso: n.till, slug: SLUG, name: "Last day to go to the RBI Ombudsman about my card", line: "This is if they never replied. A later reply can move the date." });
    }
    n.events = ev.length;

    if (start !== due) notes.push("Days when you still owed something are left out of the delay.");
    if (pd && !told) notes.push("All the days from your request until you paid are taken as your own time. If they were slow to tell you the amount, add that date: their part then counts against them.");
    if (!cl) notes.push("A blocked card is not a closed one. Ask for a message that says the account is closed.");
    if (late && bal) notes.push("This holds only if nothing was owed on the card during these days. Check for any new fee or charge.");

    if (late && bal) {
      var law = Q.before(rq, K.now) ? "paragraph 8 of the RBI Master Direction on credit cards of 21 April 2022 (now paragraph 19 of the RBI directions of 28 November 2025)"
        : "paragraph 19 of the RBI directions on issue and conduct of credit cards of 28 November 2025";
      n.letter = "To: [name of the bank or card company]\nDate: [date]\n\nSubject: My credit card was not closed in time\n\n" +
        "I asked you to close my credit card on " + Q.words(rq) + ". Request number: [number]. " + (pd ? "I paid all that was due on " + Q.words(pd) + "." : "Nothing was due on it.") + "\n\n" +
        "Under " + law + ", you had seven working days, which by my count ended on " + Q.words(due) + ". " +
        (cl ? "The card was closed only on " + Q.words(cl) + "." : "The card is still open today, " + Q.words(today) + ".") + "\n\nPlease:\n" +
        (cl ? "" : "- close the card now and confirm it in writing;\n") +
        "- pay me " + money(K.perDay) + " for each day of delay: " + money(bal) + (cl ? "" : " so far") + (got ? ", after the " + money(got) + " already paid" : "") + ";\n" +
        "- report the card as closed to the credit information companies;\n- give me a complaint number and a written reply.\n\n" +
        "If this is not settled, I will take it to the RBI Ombudsman. I have not written my full card number here.\n\n[Your name]";
      html = '<h3>A letter you can copy</h3><p>Copy it, fill the blanks, and keep only what is true.</p><textarea id="cc-letter" class="cc-m" readonly aria-label="A letter you can copy">' + TB.esc(n.letter) +
        '</textarea><p><button type="button" class="btn ghost small" data-copy-from="cc-letter">Copy</button></p>';
    }
    if (ev.length) html += "<p>" + ev.map(function (e) {
      return '<button type="button" class="btn ghost small" data-ics-one="' + TB.esc(JSON.stringify(e)) + '" data-file="credit-card-' + e.iso + '.ics">Add ' + Q.words(e.iso) + " to my calendar</button>";
    }).join(" ") + "</p>";
    return {
      verdict: verdict, sub: sub, rows: rows, html: html, notes: notes, n: n, text: T.strip(verdict) + ". " + sub,
      work: [["Last day", Q.words(rq) + " + " + (K.work + hol) + " working days" + (pd ? ", leaving out your days to pay" : ""), Q.words(due)], ["Days that count", Q.words(start) + " to " + Q.words(end), days(late)], ["Due", days(late) + " × " + money(K.perDay), comp]],
      csv: [["Item", "Value"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  // Show the date boxes only when they apply.
  function show(id, on) { var e = document.getElementById(id); if (e) e.hidden = !on; }
  TB.tool({ calc: calc, render: function (r, v) { show("cc-owed", v.du === "yes"); } });
})();
