/* Gold not returned after a gold loan is paid (tools/gold_release.py quotes the RBI paragraphs).
     due  = the 7th working day after full payment (plus any holidays the visitor adds)
     late = date returned (or today) − due, in calendar days;  × ₹5,000 */
(function () {
  var TB = window.TB, T = TB.T, Q = TB.eq, K = T.data() || {}, money = T.money, SLUG = "gold-loan-release-checker";
  var days = function (n) { return n + (n === 1 ? " day" : " days"); };
  var plus = function (s, n) { return Q.iso(Q.day(s) + n); };
  var WRONG = { dam: ["Some of it is damaged.", "- pay the cost of repairing the damage: [what is damaged];\n"],
    less: ["Its weight or purity is less than on the certificate I was given.", "- compensate me for the shortfall: [weight or purity on the certificate, and now];\n"],
    lost: ["You have told me that some or all of it is lost.", "- compensate me for the lost gold: [items and weight on the certificate];\n"] };
  // Not a Sunday, nor the second or fourth Saturday. Other holidays are the visitor's to add.
  function work(n) {
    var w = (((n + 4) % 7) + 7) % 7, k = Math.ceil(new Date(n * 864e5).getUTCDate() / 7);
    return w !== 0 && !(w === 6 && (k === 2 || k === 4));
  }
  function dueDay(a, k) {
    var i = Q.day(a);
    while (k > 0) { i++; if (work(i)) k--; }
    return Q.iso(i);
  }

  function calc(v) {
    var n = { state: "", due: "", late: null, comp: null, bal: null, from: "", till: "", letter: "", events: 0 };
    var no = function (s) { return { empty: true, emptySub: s, n: n }; };
    var today = Q.today(), paid = v.paid || "", back = v.back || "", cp = v.cp || "", bad = WRONG[v.st], mine = v.why === "me", old = v.old === "old";
    if (v.len === "other") return no("Choose a bank or a finance company to see an amount. We did not find this RBI rule for jewellers or moneylenders.");
    if (!paid) return no("Enter the date you paid the loan in full.");
    var all = [paid, back, cp].filter(Boolean);
    if (all.some(function (s) { return !Q.valid(s); })) return no("Enter the dates again: one of them does not exist.");
    if (all.some(function (s) { return Q.before(today, s); })) return no("Enter dates that are not in the future.");
    if (Q.before(paid, K.start)) return no("Enter a payment date from " + Q.words(K.start) + " on. The rule applies from that day. Paid earlier? You can still ask for your gold in writing.");
    if (all.some(function (s) { return Q.before(s, paid); })) return no("Enter dates on or after the day you paid the loan.");

    var hol = Math.min(20, Math.max(0, Math.round(v.hol || 0))), got = Math.max(0, v.got || 0), due = dueDay(paid, K.work + hol), end = back || today;
    var late = Math.max(0, Q.day(end) - Q.day(due)), comp = mine ? 0 : late * K.perDay, bal = Math.max(0, comp - got);
    var rows = [["Loan paid in full", Q.words(paid)], ["Last day to return the gold", Q.words(due)], [back ? "Gold returned" : "Checked on", Q.words(end) + (back ? "" : " (today)")], ["Days late", late ? days(late) : "None"]];
    var notes = [], ev = [], html = "", verdict, sub;
    n.due = due; n.late = late; n.comp = comp; n.bal = bal;
    if (late && mine) {
      n.state = "mine"; verdict = "The delay was yours, so <em>compensation may not be due</em>";
      sub = back ? "The " + money(K.perDay) + " a day is only for a delay that is the lender’s fault." : "Go and collect your gold. The " + money(K.perDay) + " a day is only for a delay that is the lender’s fault.";
    } else if (late && !bal) {
      n.state = "paid"; verdict = "You have been paid <em>all that is due</em> for the delay" + (back ? "" : " so far");
      sub = money(comp) + " was due for " + days(late) + ".";
    } else if (late) {
      n.state = "late"; verdict = "<em>" + money(bal) + "</em> " + (old ? "may be" : "is") + " due to you" + (back ? "" : " so far");
      sub = "The last day to return your gold was " + Q.words(due) + ". " + (back ? "It came back " + days(late) + " late." : "It is " + days(late) + " late, and " + money(K.perDay) + " is added each day.");
    } else if (back) {
      n.state = "ok"; verdict = "Your gold came back in time. <em>Nothing is due</em> for delay"; sub = "The last day was " + Q.words(due) + ".";
    } else {
      n.state = "wait"; verdict = "They have until <em>" + Q.words(due) + "</em> at most";
      sub = "Your gold should come back the day you pay. After the last day, " + money(K.perDay) + " is due for each day if the lender is at fault.";
    }
    if (comp) rows.push([days(late) + " × " + money(K.perDay), money(comp)]);
    if (comp && got) rows.push(["Already paid to you", money(got)], ["Still due", money(bal)]);

    var open = !back || bal > 0 || !!bad;
    if (!back && !Q.before(due, today)) ev.push({ iso: due, slug: SLUG, name: "Last day for the lender to return my gold", line: "Not back after this? Write to the lender. Compensation may be due for each day." });
    if (cp && open && v.len !== "hfc") {
      n.from = plus(cp, K.wait + 1); n.till = plus(cp, K.wait + K.window);
      rows.push(["No reply? RBI Ombudsman", Q.words(n.from) + " to " + Q.words(n.till)]);
      if (!Q.before(n.till, today)) ev.push({ iso: n.till, slug: SLUG, name: "Last day to go to the RBI Ombudsman about my gold", line: "This is if they never replied. A later reply can move the date." });
    }
    n.events = ev.length;

    if (bad) notes.push(v.st === "dam" ? "The lender must also pay to repair damage done while it held your gold." : "The lender must also compensate you for gold that is lost, or less in weight or purity. RBI sets no fixed amount. It is separate from the money for delay.");
    if (old && late && !mine) notes.push("Your loan is from before April 2026. RBI first left such loans under the earlier rules, so the lender may not agree. Ask it which rule it follows.");
    if (late && bal) notes.push("If the lender says the delay was not its fault, ask for the reason in writing.");
    if (open && v.len === "hfc") notes.push("RBI’s Ombudsman scheme leaves out housing finance companies. Complain to the company first, then ask RBI which office takes it.");
    if (open && (v.len === "coop" || v.len === "nbfc")) notes.push("Some small " + (v.len === "coop" ? "co-operative banks" : "finance companies") + " are outside the RBI Ombudsman scheme.");

    if (late && !mine && open || bad) {
      n.letter = "To: [name and branch of the lender]\nDate: [date]\n\nSubject: Gold pledged for my loan [loan number]\n\n" +
        "I paid this gold loan in full on " + Q.words(paid) + ". " + (back ? "You returned my gold on " + Q.words(back) + "." : "As of " + Q.words(today) + ", I have not got my gold back.") + (bad ? " " + bad[0] : "") + "\n\n" +
        "RBI’s Responsible Business Conduct Directions, 2025, in the part on lending against gold and silver, " +
        (late && !mine ? "say the gold must be returned the same day, and in any case within seven working days. By my count these ended on " + Q.words(due) + ", so it " + (back ? "came " : "is ") + days(late) + " late. For a delay that is the lender’s fault, they set " + money(K.perDay) + " for each day." + (bad ? " They also make the lender pay for damage, loss or shortfall." : "")
          : "make the lender pay for damage, loss or shortfall in the gold it held.") + "\n\nPlease:\n" +
        (back ? "" : v.st === "lost" ? "- return at once whatever you still hold;\n" : "- return all my gold now, and tell me the day and time to collect it;\n") + (bad ? bad[1] : "") +
        (bal ? "- pay me for the delay: " + money(bal) + (back ? "" : " so far") + (got ? ", after the " + money(got) + " already paid" : "") + ";\n" : "") +
        (late && !mine ? "- tell me in writing the reason for the delay;\n" : "") + "- give me a complaint number and a written reply.\n\nIf this is not settled, I will take the complaint further.\n\n[Your name]";
      html = '<h3>A letter you can copy</h3><p>Copy it, fill the blanks, and keep only what is true.</p><textarea id="gr-letter" class="gr-m" readonly aria-label="A letter you can copy">' + TB.esc(n.letter) +
        '</textarea><p><button type="button" class="btn ghost small" data-copy-from="gr-letter">Copy</button></p>';
    }
    if (ev.length) html += "<p>" + ev.map(function (e) {
      return '<button type="button" class="btn ghost small" data-ics-one="' + TB.esc(JSON.stringify(e)) + '" data-file="gold-loan-' + e.iso + '.ics">Add ' + Q.words(e.iso) + " to my calendar</button>";
    }).join(" ") + "</p>";
    var steps = [["Last day", Q.words(paid) + " + " + (K.work + hol) + " working days", Q.words(due)], ["Days late", Q.words(due) + " to " + Q.words(end), days(late)]];
    if (!mine) steps.push(["Due for the delay", days(late) + " × " + money(K.perDay), comp]);
    return { verdict: verdict, sub: sub, rows: rows, html: html, notes: notes, n: n, text: T.strip(verdict) + ". " + sub, work: steps, csv: [["Item", "Value"]].concat(rows) };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
