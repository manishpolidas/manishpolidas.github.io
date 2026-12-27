/* Two RBI delay clocks (tools/bank_delay.py): loan papers not returned, and a credit report error not fixed. The page's data
   says which one it is, with its days and rupees.
     last day = start date + 30 (60 when papers are lost) calendar days;  late = end (or today) − last day;  due = late × rate
   Letters go into a textarea, escaped; names are never saved, linked or shared. */
(function () {
  var TB = window.TB, T = TB.T, Q = TB.eq, D = T.data() || {}, money = T.money, SLUG = D.page;
  function days(n) { return n + (n === 1 ? " day" : " days"); }
  function plus(s, n) { return Q.iso(Q.day(s) + n); }
  function later(a, b) { return !b || Q.before(b, a) ? a : b; }
  function stop(s) { return { empty: true, emptySub: s }; }
  function txt(s) { return String(s || "").trim(); }
  function num(s) { return Math.max(0, +s || 0); }
  function badDate(list) { return list.some(function (s) { return s && !Q.valid(s); }); }

  // Ombudsman window: from 30 days after the complaint, or at once after a reply; for 90 days after the later of the two.
  function ombudsman(cd, reply, rows, ev, n) {
    n.from = reply && Q.before(reply, plus(cd, D.wait)) ? reply : plus(cd, D.wait);
    n.till = plus(later(plus(cd, D.wait), reply), D.window);
    rows.push(["RBI Ombudsman opens to you", reply ? "From " + Q.words(n.from) + ", if the reply does not satisfy you" : "After " + Q.words(n.from) + ", if there is no reply"], ["Go to the Ombudsman by", Q.words(n.till)]);
    if (!Q.before(n.till, Q.today())) ev.push({ iso: n.till, slug: SLUG, name: "complain to the RBI Ombudsman", line: "A later reply can move this date." });
  }
  function extras(letter, title, ev) {
    var h = letter ? "<p><b>" + title + '</b></p><textarea id="bd-letter" class="bd-m" readonly aria-label="' + title + '">' + TB.esc(letter) +
      '</textarea><p><button type="button" class="btn ghost small" data-copy-from="bd-letter">Copy</button></p>' : "";
    if (ev.length) h += "<p>" + ev.map(function (e) {
      return '<button type="button" class="btn ghost small" data-ics-one="' + TB.esc(JSON.stringify(e)) + '" data-file="' + SLUG + "-" + e.iso + '.ics">Add ' + Q.words(e.iso) + " to my calendar</button>";
    }).join(" ") + "</p>";
    return h;
  }
  function moneyRows(rows, n) {
    if (n.late) rows.push(["Compensation", money(n.comp)]);
    if (n.late && n.got) rows.push(["Already paid to you", money(n.got)], ["Still due", money(n.bal)]);
  }
  function done(r, n, rows, start, add, end) {
    r.rows = rows; r.n = n; r.csv = [["Item", "Value"]].concat(rows);
    r.work = [["Last day", Q.words(start) + " + " + days(add), Q.words(n.due)], ["Days late", Q.words(n.due) + " to " + Q.words(end), days(n.late)]];
    if (!n.none) r.work.push(["Compensation", days(n.late) + " × " + money(D.perDay), n.comp]);
    return r;
  }
  function count(start, add, end, got) {
    var due = plus(start, add), late = Math.max(0, Q.day(end) - Q.day(due)), comp = late * D.perDay;
    return { due: due, late: late, comp: comp, got: num(got), bal: Math.max(0, comp - num(got)), from: "", till: "", letter: "" };
  }

  function papers(v) {
    var today = Q.today(), paid = v.paid || "", back = v.back || "", chd = v.ch === "yes" ? v.chd || "" : "", cd = v.cd || "", rp = v.rp || "";
    if (v.use === "biz") return stop("Choose personal use to see an amount. This RBI rule is for loans to individuals, not business loans. You can still ask for your papers in writing.");
    if (v.len === "other") return stop("Choose a bank or a finance company to see an amount. We have not found this rule for other lenders.");
    if (!paid) return stop("Enter the date the loan was fully paid.");
    if (badDate([paid, back, chd, cd, rp])) return stop("Enter the dates again: one of them does not exist.");
    if (Q.before(today, paid)) return stop("Enter a payment date that is not in the future.");
    if (Q.before(plus(paid, D.days), D.start)) return stop("Enter a later date. The rule covers papers that were due back on or after " + Q.words(D.start) + ".");
    if ([back, chd].some(function (s) { return s && (Q.before(s, paid) || Q.before(today, s)); })) return stop("Enter dates between the day the loan was paid and today, or leave them blank.");
    if (v.ch === "yes" && !chd) return stop("Enter the date the charge was removed, or choose Not sure.");
    if (cd && (Q.before(cd, paid) || Q.before(today, cd))) return stop("Enter a complaint date between the day the loan was paid and today.");
    if (rp && !cd) return stop("Enter the date you complained as well.");
    if (rp && (Q.before(rp, cd) || Q.before(today, rp))) return stop("Enter a reply date between your complaint and today.");

    var lost = v.lost === "yes", add = lost ? D.lost : D.days, chOpen = v.ch === "no", open = !back || chOpen;
    var end = open ? today : later(back, chd), n = count(paid, add, end, v.got), mine = v.why === "me";
    var what = !back ? (lost ? "The copies are" : "The papers are") + " still not back" : chOpen ? "The charge is still not removed" : "", so = open ? " so far" : "";
    var r = {}, notes = [], ev = [];
    if (n.late && mine) {
      n.none = 1; n.comp = n.bal = 0;
      r.verdict = "The delay was yours, so <em>compensation may not be due</em>";
      r.sub = "The last day was " + Q.words(n.due) + ". RBI’s " + money(D.perDay) + " a day is only for a delay caused by the lender.";
    } else if (n.late && n.got && !n.bal) {
      r.verdict = "You have been paid <em>all the compensation</em> due" + so;
      r.sub = money(n.comp) + " was due for " + days(n.late) + ".";
    } else if (n.late) {
      r.verdict = "<em>" + money(n.bal) + "</em> compensation is due" + so;
      r.sub = "The last day was " + Q.words(n.due) + ". " + (open ? what + ", " + days(n.late) + " late. " + money(D.perDay) + " more is due for each extra day." : "It was all done " + days(n.late) + " late.");
    } else if (open) {
      r.verdict = "The lender has until <em>" + Q.words(n.due) + "</em>";
      r.sub = "If it is late after that, " + money(D.perDay) + " is due for each day.";
    } else {
      r.verdict = "It was done in time. <em>No compensation</em> is due";
      r.sub = "The last day was " + Q.words(n.due) + ".";
    }

    var rows = [["Loan fully paid", Q.words(paid)], ["Last day for the lender", Q.words(n.due)], [open ? "Checked on" : "Everything done on", Q.words(end) + (open ? " (today)" : "")], ["Days late", n.late ? days(n.late) : "None"]];
    if (!n.none) moneyRows(rows, n);
    if (open && !Q.before(n.due, today)) ev.push({ iso: n.due, slug: SLUG, name: "last day for the lender to return the loan papers", line: "If they are not back, write to the lender. Compensation may be due for each day after this." });
    var claim = open || n.bal > 0;
    if (cd && claim && v.len !== "hfc") ombudsman(cd, rp, rows, ev, n);
    if (claim && v.len === "hfc") notes.push("RBI’s Ombudsman scheme leaves out housing finance companies. Complain to the company first, then ask RBI which office takes it.");
    if (claim && v.len === "coop") notes.push("Some small co-operative banks are outside the RBI Ombudsman scheme.");
    if (claim && v.len === "nbfc") notes.push("Some finance companies are outside the RBI Ombudsman scheme.");
    if (n.late && !n.none && n.bal) notes.push("The lender must tell you why it is late. If it says the delay was not its fault, ask for proof in writing.");
    if (lost) notes.push("The lender must also pay the cost of getting duplicate or certified copies.");

    if (claim && !mine && n.late) {
      var law = Q.before(n.due, D.now) ? "RBI’s circular of 13 September 2023 on release of property documents (since moved into its Responsible Business Conduct Directions, 2025)"
        : "RBI’s Responsible Business Conduct Directions, 2025 (the part on release of property documents)";
      n.letter = "To " + (txt(v.bank) || "[lender]") + ",\n\nSubject: Original papers for my closed loan [loan number]\n\nI fully repaid this loan on " + Q.words(paid) + ". Under " + law + ", " +
        (lost ? "lost or damaged papers had to be replaced and your charge removed within " + D.lost + " days" : "all my original papers had to be returned and your charge removed within " + D.days + " days") + ", that is, by " + Q.words(n.due) + ". " +
        (open ? what + " today, " + Q.words(today) + ", " + days(n.late) + " late." : "This was done only on " + Q.words(end) + ", " + days(n.late) + " late.") + "\n\nPlease:\n" +
        (back ? "" : lost ? "- get me duplicate or certified copies at your cost;\n" : "- return all my original papers at [branch];\n") + (chOpen ? "- remove your charge and send me proof;\n" : "") +
        (n.bal ? "- pay the compensation of " + money(D.perDay) + " for each day of delay, " + money(n.bal) + so + (n.got ? " after the " + money(n.got) + " already paid" : "") + ";\n" : "") +
        "- tell me in writing the reason for the delay;\n- give me a complaint number.\n\nIf this is not settled, I will take the complaint further.\n\n" + (txt(v.me) || "[your name]") + "\n" + Q.words(today);
    }
    r.html = extras(n.letter, "Letter you can copy", ev); r.notes = notes; n.events = ev.length;
    return done(r, n, rows, paid, add, end);
  }

  function credit(v) {
    var today = Q.today(), cd = v.cd || "", fix = v.fix || "", wait = v.out !== "fixed" && v.out !== "no", no = v.out === "no";
    if (v.kind === "score") return stop("Choose the entry that is wrong. If every entry is right and only the score looks low, RBI’s ₹" + D.perDay + " a day does not apply.");
    if (!cd) return stop("Enter the date you first complained. Not yet? Enter today’s date to get the complaint text.");
    if (badDate([cd, fix])) return stop("Enter the dates again: one of them does not exist.");
    if (Q.before(today, cd)) return stop("Enter a complaint date that is not in the future.");
    if (Q.before(cd, D.start)) return stop("Enter a complaint date from " + Q.words(D.start) + " on. The rule began that day.");
    if (wait && fix) return stop("Choose what happened: corrected or rejected. If you are still waiting, clear the second date.");
    if (!wait && !fix) return stop("Enter the date the corrected report or the rejection was sent to you.");
    if (fix && (Q.before(fix, cd) || Q.before(today, fix))) return stop("Enter a date between your complaint and today.");

    var end = fix || today, n = count(cd, D.days, end, v.got), so = wait ? " so far" : "", r = {}, notes = [], ev = [];
    if (no) {
      n.none = 1; n.comp = n.bal = 0;
      r.verdict = "Your complaint was rejected. <em>Ask for the reason in writing</em>";
      r.sub = (n.late ? "The reply came " + days(n.late) + " late. " : "") + "RBI’s rule does not say clearly that money is due when a complaint is rejected.";
    } else if (n.late && n.got && !n.bal) {
      r.verdict = "You have been paid <em>all the compensation</em> due" + so;
      r.sub = money(n.comp) + " was due for " + days(n.late) + ".";
    } else if (n.late) {
      r.verdict = "<em>" + money(n.bal) + "</em> compensation is due" + so;
      r.sub = "The last day was " + Q.words(n.due) + ". " + (wait ? "It is " + days(n.late) + " late, and " + money(D.perDay) + " more is due for each extra day." : "The corrected report came " + days(n.late) + " late.");
    } else if (wait) {
      r.verdict = "It must be settled by <em>" + Q.words(n.due) + "</em>";
      r.sub = "If it is not, " + money(D.perDay) + " is due for each day after that.";
    } else {
      r.verdict = "It was corrected in time. <em>No compensation</em> is due";
      r.sub = "The last day was " + Q.words(n.due) + ".";
    }

    var rows = [["First complaint", Q.words(cd)]];
    if (wait && v.to !== "bureau") rows.push(["Lender should send the correction by", Q.words(plus(cd, D.lender))]);
    rows.push(["Last day to settle it", Q.words(n.due)], [wait ? "Checked on" : no ? "Rejected on" : "Corrected on", Q.words(end) + (wait ? " (today)" : "")], ["Days late", n.late ? days(n.late) : "None"]);
    if (!n.none) moneyRows(rows, n);
    if (wait && !Q.before(n.due, today)) ev.push({ iso: n.due, slug: SLUG, name: "last day to settle my credit report complaint", line: "If it is not settled, write again. Compensation is due for each day after this." });
    if (wait || no || n.bal > 0) ombudsman(cd, fix, rows, ev, n);

    if (v.kind === "notmine") notes.push("A loan you never took may be fraud. Tell the lender at once and report it at cybercrime.gov.in or on 1930.");
    if (v.to === "lender" && wait) notes.push("Is more than one lender’s entry wrong? RBI says to complain to the credit report company, which must deal with them all.");
    if (n.late && n.bal) notes.push("The lender and the credit report company share this between them. It should reach your bank account within 5 working days after the complaint is settled.");

    if (wait || no || n.bal > 0) {
      var law = Q.before(cd, D.now) ? "RBI’s circular of 26 October 2023 on compensation for delayed correction of credit information (since moved into its 2025 Directions)" : "RBI’s 2025 Directions on credit information";
      var first = wait && !n.late, was = D.errors[v.kind] || "The report has a mistake.";
      n.letter = "To " + (txt(v.bank) || "[lender or credit report company]") + ",\n\nSubject: Mistake in my credit report\n\n" + was + " The entry is: [lender’s name and what is wrong].\n\n" +
        (first ? "Please correct it and send me the corrected report. Under " + law + ", a complaint must be settled within " + D.days + " days, that is, by " + Q.words(n.due) + ". After that, " + money(D.perDay) + " is due to me for each day.\n\nI attach: [proof].\n\nPlease give me a complaint number. If you reject this, please tell me why in writing."
          : no ? "I complained on " + Q.words(cd) + ". You rejected it on " + Q.words(fix) + ". Please send me the reason in writing, and look at it again with this proof: [proof]."
            : "I complained on " + Q.words(cd) + ", complaint number [number]. Under " + law + ", it had to be settled by " + Q.words(n.due) + ". " + (wait ? "It is still not settled today, " : "The corrected report was sent only on ") + Q.words(end) + ", " + days(n.late) + " late.\n\nPlease:\n" + (wait ? "- correct the entry and send me the corrected report;\n" : "") +
              (n.bal ? "- pay the compensation of " + money(D.perDay) + " for each day of delay, " + money(n.bal) + so + (n.got ? " after the " + money(n.got) + " already paid" : "") + ";\n" : "") + "- reply in writing.") +
        "\n\nIf this is not settled, I will take it to the RBI Ombudsman.\n\n" + (txt(v.me) || "[your name]") + "\n" + Q.words(today);
    }
    r.html = extras(n.letter, "Complaint you can copy", ev); r.notes = notes; n.events = ev.length;
    return done(r, n, rows, cd, D.days, end);
  }

  var calc = D.errors ? credit : papers;
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
