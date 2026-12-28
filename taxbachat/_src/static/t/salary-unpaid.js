/* Salary not paid on time (tools/salary_unpaid.py quotes the Code on Wages, 2019).
     due = 7th of the next month | period end + 2 days | period end;  after leaving: the earlier of that and 2 working days after the last day
     days late = today − due;  owed = sum of the amounts;  claim by = due + 36 months
   The letter leaves [blanks] for names. */
(function () {
  var TB = window.TB, T = TB.T, Q = TB.eq, K = T.data() || {}, SLUG = "salary-not-paid-on-time";
  var days = function (n) { return n + (n === 1 ? " day" : " days"); };
  var link = function (s, t) { return '<a href="' + TB.base + s + '/">' + t + "</a>"; };
  function workDays(s, n) {   // n working days after s; Saturdays and Sundays are skipped
    var d = Q.day(s), w;
    while (n > 0) { d++; w = new Date(d * 864e5).getUTCDay(); if (w !== 0 && w !== 6) n--; }
    return Q.iso(d);
  }
  function dueOf(cyc, end) {
    if (cyc === "month") return Q.addMonths(end.slice(0, 8) + "01", 1).slice(0, 8) + "0" + K.month;
    return cyc === "fort" ? Q.iso(Q.day(end) + K.fort) : end;
  }

  function calc(v) {
    var no = function (s) { return { empty: true, emptySub: s, n: { state: "" } }; };
    var today = Q.today(), cyc = v.cyc || "month", ld = v.left === "yes" ? v.ld || "" : "", who = v.who || "emp", list = [], i, r;
    if (who !== "emp") {
      var why = who === "free" ? "The wage rule is for employees. If you send invoices and are not on the payroll, your contract decides when you are paid."
        : who === "app" ? "The Code leaves out apprentices under the Apprentices Act. Your apprenticeship contract and that Act apply." : "The Code leaves out members of the armed forces. Your service’s own pay office deals with this.";
      return { verdict: "This rule may <em>not cover you</em>", sub: why, rows: [["Covered by section 17", "It seems not"]], n: { state: "out" },
        next: who === "free" ? "On paper a freelancer, but you work like staff? Ask the labour office: what the job is really like can matter." : "The labour office can tell you who handles your case." };
    }
    var raw = T.list(v, "pays").filter(function (x) { return x.m || +x.a; });
    if (!raw.length) return no("Enter the last day of the month you worked.");
    if (v.left === "yes" && !ld) return no("Enter your last working day.");
    if (ld && (!Q.valid(ld) || Q.before(today, ld))) return no("Enter a leaving date that is not in the future.");
    for (i = 0; i < raw.length; i++) {
      r = raw[i];
      if (!r.m) return no("Enter the last day of the period for each amount.");
      if (!Q.valid(r.m)) return no("Enter the dates again: one of them does not exist.");
      if (ld && Q.before(ld, r.m)) r.m = ld;   // the last month ends on the day you left
      if (Q.before(today, r.m)) return no("Enter a period that has ended. Pay for days not yet worked is not late.");
      var due = dueOf(cyc, r.m);
      if (ld) { var q = workDays(ld, K.left); if (Q.before(q, due)) due = q; }
      if (Q.before(due, K.start)) return no("Enter only pay that was due on or after " + Q.words(K.start) + ". An older law covers earlier pay.");
      list.push({ end: r.m, due: due, amt: Math.max(0, +r.a || 0), late: Math.max(0, Q.day(today) - Q.day(due)) });
    }
    list.sort(function (a, b) { return Q.day(a.due) - Q.day(b.due) || Q.day(a.end) - Q.day(b.end); });
    if (list.some(function (x, k) { return k && x.end === list[k - 1].end; })) return no("Enter each month or period once. Two rows have the same date.");
    var L = list.filter(function (x) { return x.late; }), sum = function (a) { return a.reduce(function (s, x) { return s + x.amt; }, 0); };
    var owed = sum(L), first = L[0] || list[0], known = L.length && L.every(function (x) { return x.amt; }), claim = Q.addMonths(first.due, K.claimMonths);
    var notes = [], rows = [], html = "", ev = [], n = { state: L.length ? "late" : "wait", owed: owed, late: L.length ? first.late : 0, due: first.due, claim: claim, count: L.length, letter: "" };
    var table = { head: ["Pay up to", "Last day to pay", "Days late", "Unpaid"], rows: list.map(function (x) { return [Q.words(x.end), Q.words(x.due), x.late ? String(x.late) : "Not late yet", x.amt ? T.money(x.amt) : "Not entered"]; }) };
    var office = v.sec === "ce" ? "The central government’s labour office" : v.sec === "dk" ? "Your area’s labour office; it will say if yours is a central case" : "Your state’s labour office";

    if (ld) notes.push("Pay after leaving is counted as 2 working days from your last working day, leaving out Saturdays and Sundays. A holiday can move it. Gratuity has its own time limit.");
    if (cyc === "month" && !ld) notes.push("Your state may have set a different last day. Your offer letter may promise an earlier one.");
    rows.push(["Last day to pay" + (L.length > 1 ? ", oldest" : ""), Q.words(first.due)]);
    if (!L.length) {
      ev.push({ iso: first.due, slug: SLUG, name: "Last day for your salary", line: "If it has not come, send the letter from this page the next day." });
      return end("Not late yet: it is due by <em>" + Q.words(first.due) + "</em>", first.due === today ? "Today is the last day." : "Come back the day after if it has not come.",
        ["Ask payroll now if pay is on its way.", "Keep your payslips and attendance record."]);
    }
    if (owed) rows.push(["Overdue now", T.money(owed) + (known ? "" : ", for the amounts you entered")]);
    rows.push(["Late by", days(first.late)], ["Where a claim goes", office], ["Make a claim by about", Q.words(claim)]);
    if (Q.before(claim, today)) notes.push("Three years have passed for the oldest pay. A late claim is allowed only for a good reason, so act now.");
    if (!known) notes.push("Enter every unpaid amount to see the full total and put it in the letter.");
    n.letter = ["To: [name], [HR head or owner], [company]", "Date: [date]", "", "Subject: Unpaid salary", "",
      "I " + (ld ? "worked for you as [job] until " + Q.words(ld) : "work for you as [job]") + ". This pay has not reached me:", ""]
      .concat(L.map(function (x) { return "- Period up to " + Q.words(x.end) + ": " + (x.amt ? T.money(x.amt) : "[amount]") + ", due by " + Q.words(x.due); }),
        known && L.length > 1 ? ["", "Total: " + T.money(owed)] : [],
        ["", ld ? "As I read section 17 of the Code on Wages, 2019, pay due to a person who leaves must be paid within two working days." : "As I read section 17 of the Code on Wages, 2019, " + ({ month: "monthly pay must be paid by the 7th of the next month.", fort: "fortnightly pay must be paid by the second day after the fortnight.", week: "weekly pay must be paid on the last working day of the week.", day: "daily pay must be paid at the end of the shift." })[cyc],
          "", "Please pay this by [date], or tell me in writing why not and when you will pay.", "", "If it is not settled, I may take it to the labour authority.", "", "[Your name]", "[Employee number, if any]"]).join("\n");
    return end((owed ? "<em>" + T.money(owed) + "</em> is overdue" : "Your pay is <em>" + days(first.late) + " late</em>"),
      (owed ? (L.length > 1 ? "The oldest part is " : "It is ") + days(first.late) + " late. " : "") + "It should have reached you by " + Q.words(first.due) + ".",
      ["Save your payslips, attendance and bank statement today.", "Send the letter above and keep a copy.", "No payment or reply? Go to the labour office with both. " + (v.sec === "ce" ? "Yours looks like a central case." : ""),
        "Check that your PF was paid in too: " + link("epf-passbook-reconciler", "compare your PF passbook") + "."]);

    function end(verdict, sub, steps) {
      if (n.letter) html = '<h3>A letter to edit</h3><p>Your own words to your employer. Fill the blanks, and keep only what is true.</p><textarea id="su-letter" class="su-m" readonly aria-label="A letter to your employer">' +
        TB.esc(n.letter) + '</textarea><p><button type="button" class="btn ghost small" data-copy-from="su-letter">Copy the letter</button></p>';
      html += ev.map(function (e) { return '<p><button type="button" class="btn ghost small" data-ics-one="' + TB.esc(JSON.stringify(e)) + '" data-file="salary-' + e.iso + '.ics">Add ' + Q.words(e.iso) + " to my calendar</button></p>"; }).join("");
      return { verdict: verdict, sub: sub, rows: rows, table: table, notes: notes, html: html, n: n, csv: [table.head].concat(table.rows),
        next: '<p><b>What to do</b></p><ul class="su-l"><li>' + steps.join("</li><li>") + "</li></ul>" };
    }
  }
  TB.tool({ calc: calc, render: function (r, v) { var e = document.getElementById("su-left"); if (e) e.hidden = v.left !== "yes"; } });
})();
