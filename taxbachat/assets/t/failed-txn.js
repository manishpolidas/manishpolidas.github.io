/* Failed payment compensation (tools/failed_txn.py). Days and rupees come from the page's data (TAT, RBI Table 1).
     due  = payment date + 1 or 5 calendar days;  late = date back (or today) − due;  compensation = late × ₹100
   The letter goes into a textarea, escaped; name, bank and reference are never saved, linked or shared. */
(function () {
  var TB = window.TB, T = TB.T, Q = TB.eq, D = T.data() || {}, money = T.money, SLUG = "failed-transaction-compensation-calculator";
  function days(n) { return n + (n === 1 ? " day" : " days"); }
  function plus(s, n) { return Q.iso(Q.day(s) + n); }

  function calc(v) {
    function stop(s) { return { empty: true, emptySub: s }; }
    var k = D.kinds[v.kind] || D.kinds.upi, today = Q.today(), paid = v.paid || "", back = v.back || "", cd = v.cd || "";
    if (!k[0]) return stop("Choose another type. NEFT and RTGS are not in this RBI table, so ask your bank what applies.");
    if (!paid) return stop("Enter the date of the payment that failed.");
    if ([paid, back, cd].some(function (s) { return s && !Q.valid(s); })) return stop("Enter the dates again: one of them does not exist.");
    if (Q.before(today, paid)) return stop("Enter a payment date that is not in the future.");
    if (Q.before(paid, D.start)) return stop("Enter a payment date from " + Q.words(D.start) + " on. The rule began that day.");
    if (back && Q.before(back, paid)) return stop("Enter a return date on or after the payment date.");
    if (back && Q.before(today, back)) return stop("Enter a return date that is not in the future, or leave it blank.");
    if (cd && (Q.before(cd, paid) || Q.before(today, cd))) return stop("Enter a complaint date between the payment date and today.");

    var due = plus(paid, k[0]), end = back || today, late = Math.max(0, Q.day(end) - Q.day(due)), comp = late * D.perDay;
    var got = Math.max(0, +v.got || 0), bal = Math.max(0, comp - got), amt = Math.max(0, +v.amt || 0);
    var verdict, sub;
    if (late && got && !bal) {
      verdict = "You have been paid <em>all the compensation</em> due" + (back ? "" : " so far");
      sub = money(comp) + " was due for " + days(late) + ".";
    } else if (late) {
      verdict = "<em>" + money(bal) + "</em> compensation is due" + (back ? "" : " so far");
      sub = "The money should have been back by " + Q.words(due) + ". " + (back ? "It came " + days(late) + " late." : "It is " + days(late) + " late, and " + money(D.perDay) + " more is due for each day it stays unpaid.");
    } else if (back) {
      verdict = "The money came back in time. <em>No compensation</em> is due";
      sub = "The last day was " + Q.words(due) + ".";
    } else {
      verdict = "The money should be back by <em>" + Q.words(due) + "</em>";
      sub = "If it is not, " + money(D.perDay) + " is due for each day after that.";
    }

    var rows = [["Last day to return it", Q.words(due)], [back ? "Came back on" : "Checked on", Q.words(end) + (back ? "" : " (today)")], ["Days late", late ? days(late) : "None"]];
    if (late) rows.push(["Compensation", money(comp)]);
    if (late && got) rows.push(["Already paid to you", money(got)], ["Still due", money(bal)]);
    var ev = [], n = { due: due, late: late, comp: comp, bal: bal, from: "", till: "" };
    if (!back && !Q.before(due, today)) ev.push({ iso: due, slug: SLUG, name: "bank to return the failed payment", line: "If it is not back, complain to the bank. Compensation is due for each day after this." });
    var open = !back || bal > 0;   // something is still owed or not yet back
    if (cd && open) {
      n.from = plus(cd, D.wait); n.till = plus(cd, D.wait + D.window);
      rows.push(["RBI Ombudsman, if the bank has not replied", "After " + Q.words(n.from)], ["Go to the Ombudsman by", Q.words(n.till)]);
      if (!Q.before(n.till, today)) ev.push({ iso: n.till, slug: SLUG, name: "complain to the RBI Ombudsman", line: "This is if the bank never replied. A later reply from the bank can move the date." });
    }

    var html = "";
    if (late && (bal > 0 || !back)) {
      var bank = String(v.bank || "").trim(), ref = String(v.ref || "").trim(), me = String(v.me || "").trim();
      var law = Q.before(paid, D.now) ? "RBI’s circular of 20 September 2019 on turn around time (now paragraph 4 of the RBI Digital Payments – Customer Protection Directions, 2026)"
        : "paragraph 4 of the RBI Digital Payments – Customer Protection Directions, 2026";
      var txt = "To " + (bank || "[bank or app]") + ",\n\nSubject: Failed " + k[2] + " on " + Q.words(paid) + "\n\n" +
        (amt ? money(amt) : "[amount]") + " was debited from my account on " + Q.words(paid) + ", but the payment failed. Transaction number: " + (ref || "[number]") + ".\n\n" +
        "Under " + law + ", this had to be put right by " + Q.words(due) + ". " +
        (back ? "It was put right only on " + Q.words(back) + ", " + days(late) + " late." : "It is still not put right today, " + Q.words(today) + ", " + days(late) + " late.") + "\n\nPlease:\n" +
        (back ? "" : "- return the money now;\n") +
        "- pay the compensation of " + money(D.perDay) + " for each day of delay, " + money(bal) + (back ? "" : " so far") + (got ? " after the " + money(got) + " already paid" : "") + ";\n" +
        "- give me a complaint number and a written reply.\n\nIf this is not settled, I will take it to the RBI Ombudsman.\n\n" + (me || "[your name]") + "\n" + Q.words(today);
      html = '<p><b>Complaint you can copy</b></p><textarea id="fx-letter" class="fx-m" readonly aria-label="Complaint you can copy">' + TB.esc(txt) +
        '</textarea><p><button type="button" class="btn ghost small" data-copy-from="fx-letter">Copy</button></p>';
      n.letter = txt;
    }
    if (ev.length) html += "<p>" + ev.map(function (e) {
      return '<button type="button" class="btn ghost small" data-ics-one="' + TB.esc(JSON.stringify(e)) + '" data-file="failed-payment-' + e.iso + '.ics">Add ' + Q.words(e.iso) + " to my calendar</button>";
    }).join(" ") + "</p>";

    var notes = [];
    if (k[1]) notes.push("For a transfer, the compensation may go to the person who should have got the money. Ask the bank whose account it will credit.");
    if (late && bal) notes.push("The bank should pay this on its own. If it is not in your statement, ask for it.");
    if (!back && !late) notes.push("Do not pay again until you have checked whether the first payment went through.");
    n.events = ev.length;
    return {
      verdict: verdict, sub: sub, rows: rows, html: html, notes: notes,
      work: [["Last day", Q.words(paid) + " + " + days(k[0]), Q.words(due)], ["Days late", Q.words(due) + " to " + Q.words(end), days(late)], ["Compensation", days(late) + " × " + money(D.perDay), comp]],
      csv: [["Item", "Value"]].concat(rows), n: n
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
