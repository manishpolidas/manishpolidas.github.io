/* Pay a demand or ask for time (tools/demand_plan.py): sections 411 to 416 of the Income-tax Act, 2025. The last date to pay and
   every interest figure come from the demand interest calculator (demand-interest.js), called once for each amount and date. The
   last date to appeal comes from appeal-deadline.js. The letter is the person's own draft: it is built from fixed sentences,
   amounts and dates only, with [brackets] to fill in, and is never set out as an official form. */
(function () {
  var T = TB.T, M = T.money, SLUG = "pay-demand-or-stay-planner", MAXN = 24;
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var p2 = function (n) { return (n < 10 ? "0" : "") + n; };
  var ok = function (s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || "")); if (!m || +m[1] < 1990 || +m[1] > 2200) return false;
    var d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
    return d.getUTCMonth() === +m[2] - 1 && d.getUTCDate() === +m[3];
  };
  var words = function (s) { return +s.slice(8) + " " + MON[+s.slice(5, 7) - 1] + " " + s.slice(0, 4); };
  var addDays = function (s, n) { return new Date(Date.parse(s + "T00:00:00Z") + n * 864e5).toISOString().slice(0, 10); };
  function addMonths(s, n) {
    var m = +s.slice(5, 7) - 1 + n, y = +s.slice(0, 4) + Math.floor(m / 12); m = m % 12 + 1;
    return y + "-" + p2(m) + "-" + p2(Math.min(+s.slice(8), new Date(Date.UTC(y, m, 0)).getUTCDate()));
  }
  var num = function (s) { return +s.replace(/-/g, ""); };
  var iso = function (n) { n = String(n); return n.slice(0, 4) + "-" + n.slice(4, 6) + "-" + n.slice(6); };
  var gap = function (a, b) { return Math.round((Date.parse(b) - Date.parse(a)) / 864e5); };
  var days = function (n) { return n + (n === 1 ? " day" : " days"); };

  var WHY = {
    cash: "I can’t pay the full amount at once from the money I have. My bank statements are attached.",
    drop: "My income has fallen since the year this demand is for. Proof of my present income is attached.",
    ill: "I have had to meet medical costs for myself or my family. The bills are attached.",
    other: "[Write your reason here, in your own words, and attach proof.]"
  };

  function calc(v) {
    var G = v._given, DI = TB.calc["tax-demand-interest-calculator"];
    if (!G.amt || !v.amt || !ok(v.served)) return { empty: true, emptySub: "Enter the amount in the notice and the date it was served on you." };
    var eng = function (amt, on) { return DI({ amt: amt, served: v.served, days: v.days, upto: on, appeal: "no", mc: "date", _given: { amt: true, days: G.days } }); };
    var first = eng(v.amt, v.served);
    if (first.empty) return first;
    var due = addDays(v.served, first.n.days), now = ok(v.when) ? v.when : TB.todayIST();
    if (now < v.served) return { empty: true, emptySub: "Enter a check date on or after the day the notice was served." };
    var paid = G.paid ? v.paid : 0;
    if (paid < 0 || v.now < 0 || v.disp < 0) return { empty: true, emptySub: "Enter amounts without a minus sign." };
    if (paid >= v.amt) return { empty: true, emptySub: "Enter less than the amount in the notice as already paid. If it is all paid, there is nothing to plan." };
    var bal = v.amt - paid, late = now > due, ap = v.ap === "plan" || v.ap === "filed" ? v.ap : "no";
    var ask = v.ask === "stay" || v.ask === "time" || v.ask === "pay" ? v.ask : "inst";
    var pen = v.kind === "pen", held = pen && ap !== "no";     // 411(3)(b): no interest on a penalty demand up to the appeal order
    var INT = function (amt, on) { return held || !(amt > 0) ? 0 : eng(amt, on).n.total; };
    var disp = ap === "no" ? 0 : G.disp ? v.disp : bal;
    if (disp > bal) return { empty: true, emptySub: "Enter an amount in dispute that is not more than what is still unpaid (" + M(bal) + ")." };
    var und = bal - disp;

    var A = null;
    if (ap !== "filed") {
      var r = TB.calc["appeal-deadline-and-fee-calculator"]({ fo: "cit", ot: pen ? "pen" : "asmt", sd: v.served, when: now, ai: 0, rf: "yes", tr: 0, tp: 0, _given: {} });
      if (!r.empty) A = { last: iso(r.n.last), left: r.n.daysLeft };
    }

    // The plan: what is paid when, with the interest on each part.
    var pays = [], n = 0, put = function (what, on, amt) { if (amt > 0) pays.push({ what: what, on: on, amt: amt, int: INT(amt, on) }); };
    var start = ok(v.first) ? v.first : late ? addMonths(now, 1) : addMonths(due, ask === "inst" ? 0 : 1);
    if (start < now) return { empty: true, emptySub: "Enter a payment date that is not before the check date." };
    var down = G.now && (ask === "inst" || ask === "time") ? v.now : 0;
    if (down >= bal) return { empty: true, emptySub: "Enter a payment now that is less than the " + M(bal) + " still unpaid, or choose to pay in full." };
    if (ask === "inst") {
      n = G.n ? Math.round(v.n) : 6;
      if (n < 2 || n > MAXN) return { empty: true, emptySub: "Enter between 2 and " + MAXN + " instalments." };
      put("Now", now, down);
      var rest = bal - down, one = Math.floor(rest / n);
      if (!one) return { empty: true, emptySub: "Enter fewer instalments. The amount left is too small to split this way." };
      for (var i = 0; i < n; i++) put("Instalment " + (i + 1), addMonths(start, i), i < n - 1 ? one : rest - one * (n - 1));
    } else if (ask === "time") { put("Now", now, down); put("The rest", start, bal - down); }
    else if (ask === "stay" && ap !== "no") put("Not in dispute", late ? now : due, und);
    else put("In full", late ? now : due, bal);
    var total = pays.reduce(function (a, p) { return a + p.int; }, 0), today = INT(bal, now);

    // Verdict.
    var verdict, sub, hint = "", noAppeal = ask === "stay" && ap === "no";
    if (noAppeal) {
      verdict = "File an appeal first: <em>a stay request needs one</em>";
      sub = "Section 411(12) covers only the amount in dispute in an appeal you have already presented. Without one, ask for time or instalments.";
    } else if (ask === "stay") {
      verdict = und ? "Pay <em>" + M(und) + "</em> and ask to hold <em>" + M(disp) + "</em>" : "Ask to hold <em>" + M(disp) + "</em> until the appeal is decided";
      sub = ap === "plan" ? "File the appeal first" + (A && A.left >= 0 ? ", by " + words(A.last) : "") + ". The officer may then treat you as not in default on the amount in dispute." : "The officer may treat you as not in default on the amount in dispute, with conditions. It is not automatic.";
    } else if (ask === "pay") {
      verdict = late ? "Pay <em>" + M(bal + today) + "</em> now, with interest" : "Pay <em>" + M(bal) + "</em> by " + words(due);
      sub = late ? M(bal) + " and interest of " + M(today) + " up to " + words(now) + "." : "Paid by then, there is no interest and you are not in default.";
    } else {
      verdict = late ? "The last date to ask for " + (ask === "inst" ? "instalments" : "more time") + " <em>has passed</em>" : "Ask before <em>" + words(due) + "</em> is over";
      sub = late ? "Section 411(5) needs the request before " + words(due) + " ends. You can still write, but the officer need not treat it under that rule."
        : "The officer may allow it on conditions. Interest still runs: about " + M(total) + " on this plan.";
    }
    if (late) hint = "<b>You are treated as in default since " + words(addDays(due, 1)) + ".</b> " + (held ? "No interest runs on this penalty demand up to the appeal order." : "Interest so far on " + M(bal) + ": " + M(today) + ".");
    else hint = "<b>" + (due === now ? "Today is the last day to pay or to ask for time." : days(gap(now, due)) + " left to pay or to ask for time.") + "</b>";

    // Dates in order.
    var when = function (d) { return d < now ? "Passed" : d === now ? "Today" : "In " + days(gap(now, d)); };
    var tl = [[words(v.served), "Notice served", "The days to pay run from here"]];
    if (A && ap === "plan") tl.push([words(A.last), "Last date to appeal", when(A.last)]);
    tl.push([words(due), "Last date to pay, or to ask for time or instalments", when(due)]);
    tl.push([words(addDays(due, 1)), "In default if unpaid" + (held ? "" : "; interest starts"), when(addDays(due, 1))]);
    tl.push(["Any time after that", "Penalty, up to the tax in arrears", "After a hearing"]);
    tl.push(["Any time after that", "Recovery from your salary, bank or people who owe you", "By notice to them"]);
    tl.push(["Any time after that", "Recovery certificate; property can be attached", "Usually 15 days after its notice"]);

    var tab = function (h, rs) { return "<div class=\"tscroll\"><table class=\"tt\"><thead><tr>" + h.map(function (x) { return "<th>" + x + "</th>"; }).join("") + "</tr></thead><tbody>" + rs.map(function (r) { return "<tr>" + r.map(function (x) { return "<td>" + x + "</td>"; }).join("") + "</tr>"; }).join("") + "</tbody></table></div>"; };
    var html = "";
    if (pays.length && !noAppeal) html += "<h3>Your payments</h3>" + tab(["Payment", "Date", "Amount", "Interest on it"], pays.map(function (p) { return [p.what, words(p.on), M(p.amt), M(p.int)]; }));
    var wait = ask === "stay" && ap !== "no" ? disp : bal, IFS = [3, 6, 12].map(function (m) { var d = addMonths(late ? now : due, m); return { m: m, on: d, int: INT(wait, d) }; });
    html += held ? "<p><b>Interest while you wait.</b> None is charged on a section 439 penalty demand up to the date of the appeal order.</p>"
      : "<h3>If " + M(wait) + " stays unpaid</h3>" + tab(["Paid on", "Interest by then"], IFS.map(function (x) { return [words(x.on), M(x.int)]; }));

    // The letter, unless the plan is to pay in full or there is no appeal to rest a stay on.
    var letter = "";
    if (ask !== "pay" && !noAppeal) {
      var why = WHY[v.why] || WHY.cash, L = [];
      L.push("[Your name]", "[Your address]", "PAN: [your PAN]", "Date: [date]", "", "To the Assessing Officer", "[Name and office shown on your notice]", "");
      L.push("Subject: My request " + (ask === "inst" ? "to pay a demand by instalments" : ask === "time" ? "for more time to pay a demand" : "not to be treated as in default while my appeal is pending"), "");
      L.push("I received a notice of demand for " + M(v.amt) + " on " + words(v.served) + ", for tax year [year], reference [number on the notice]." + (paid ? " I have paid " + M(paid) + " of it. " + M(bal) + " is unpaid." : ""), "");
      if (ask === "stay") {
        L.push((ap === "filed" ? "I have filed an appeal against the order" : "[Send only after filing] I have filed an appeal against the order") + ", acknowledgement number [number], dated [date]. The amount in dispute in the appeal is " + M(disp) + ".", "");
        L.push("I request you to treat me as not in default on " + M(disp) + " until the appeal is decided, under section 411(12) of the Income-tax Act, 2025 (section 220(6) of the 1961 Act for years up to 2025-26)." + (und ? " I " + (late ? "am paying" : "will pay") + " the remaining " + M(und) + ", which I do not dispute, " + (late ? "now" : "by " + words(due)) + "." : ""), "");
        L.push("My main grounds are: [one or two lines on why the demand is wrong].", "", "Why paying now would be hard: " + why);
      } else {
        L.push(ask === "inst" ? "I request you to allow me to pay in instalments, under section 411(5) of the Income-tax Act, 2025 (section 220(3) of the 1961 Act for years up to 2025-26), as follows:" : "I request more time to pay, under section 411(5) of the Income-tax Act, 2025 (section 220(3) of the 1961 Act for years up to 2025-26), as follows:");
        pays.forEach(function (p) { L.push("- " + M(p.amt) + (p.what === "Now" ? " with this request, on " : " on ") + words(p.on)); });
        if (late) L.push("", "I know this request comes after the last date of " + words(due) + ". The reason for the delay is: [your reason].");
        L.push("", "My reason: " + why, "", "I understand that interest may run on the unpaid amount" + (ask === "inst" ? ", and that missing one instalment puts the whole balance in default." : "."));
      }
      L.push("", "Attached: copy of the notice of demand; " + (ask === "stay" ? "appeal acknowledgement and grounds; " : "") + (paid || down ? "challan for the amount paid; " : "") + "proof of the reason above.", "", "[Your signature]", "[Your name, phone and email]");
      letter = L.join("\n");
      html += "<h3>Your own letter, to edit</h3><p>A plain draft in your name, not an official form. Fill in the [brackets], check every line, and remove what is not true for you.</p>" +
        "<textarea id=\"ps-msg\" class=\"ps-m\" aria-label=\"Your draft letter\" spellcheck=\"false\"></textarea>" +
        "<p><button type=\"button\" class=\"btn ghost small\" data-copy-from=\"ps-msg\">Copy the letter</button> Edits here are not saved, and are lost if you change an answer above.</p>";
    }

    var todo = [];
    if (ap === "plan") todo.push("File the appeal" + (A ? (A.left >= 0 ? " by " + words(A.last) : ". Its last date, " + words(A.last) + ", has passed, so ask for the delay to be excused") : "") + ", and keep the acknowledgement.");
    if (ask === "stay" && und) todo.push("Pay the " + M(und) + " you don’t dispute" + (late ? " now." : " by " + words(due) + "."));
    if (letter) todo.push("Send the letter to your Assessing Officer" + (late ? " without delay" : " by " + words(due)) + ", and keep proof of the date.");
    todo.push("Also answer the demand on the e-filing portal: Pending Actions, then Response to Outstanding Demand.");
    if (letter) todo.push("Until you have a written yes, treat the original last date as still running.");

    var notes = [];
    if (!held) notes.push("Interest is counted in months from the day after the last date to pay. More time or a stay holds off recovery; as we read section 411(3), it does not stop interest.");
    if (pen && !held) notes.push("If this penalty is under section 439 and you appeal, no interest is charged up to the date of the appeal order (section 411(3)(b)). The page shows interest because you chose no appeal.");
    if (held) notes.push("The no-interest rule covers a penalty under section 439 only. For any other penalty, choose “Tax or interest” to see the interest.");
    if (ask === "stay" && !noAppeal) notes.push("The officer can set conditions, such as paying part of the disputed amount now. The Act fixes no share.");
    if (ask === "inst") notes.push("If you miss one instalment, the whole amount left is in default from that date (section 411(11)).");
    if (late) notes.push("If a Tax Recovery Officer has taken over the case, that officer can also give time to pay and stay the recovery until then (section 415(1)).");

    var rows = [["Last date to pay", words(due)], ["Still unpaid", bal]];
    if (ap !== "no") rows.push(["In dispute", disp], ["Not in dispute", und]);
    if (ask === "inst" || ask === "time") rows.push(["Interest on this plan", total], ["Total you would pay", bal + total]);
    else rows.push(["Interest up to " + words(now), today]);
    return {
      verdict: verdict, sub: sub, hint: hint, rows: rows, html: html, notes: notes,
      table: { cls: "ps-t", head: ["Date", "What happens", "Status"], rows: tl.map(function (r) { return { cls: "", cells: r }; }) },
      next: "<p><b>What to do</b></p><ul><li>" + todo.join("</li><li>") + "</li></ul>",
      n: { due: num(due), late: late ? 1 : 0, bal: bal, disp: disp, und: und, int: total, today: today, appeal: A ? num(A.last) : 0, count: pays.length, lastPay: pays.length ? num(pays[pays.length - 1].on) : 0, wait12: IFS[2].int, letter: letter ? 1 : 0 },
      letter: letter,
      text: T.strip(verdict) + ". " + T.strip(sub),
      csv: [["Payment", "Date", "Amount", "Interest"]].concat(pays.map(function (p) { return [p.what, p.on, p.amt, p.int]; }))
    };
  }

  TB.calc[SLUG] = calc;
  // The letter goes in as the box's value, never as page code.
  TB.tool({ calc: calc, render: function (r) { var e = document.getElementById("ps-msg"); if (e) e.value = r.letter || ""; } });
})();
