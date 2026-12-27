/* Scrutiny or inquiry notice, first response (tools/scrutiny_reply.py). Section 270(9) of the Income-tax Act, 2025: no scrutiny notice
   served after three months from the end of the financial year in which the return is furnished. Section 268 sets no last date for an
   inquiry notice, but bars accounts older than three years before the tax year. Section 286(1), Sl. No. 1: the assessment order. The draft
   is a plain letter in the user's own name, never a copy of an official form; it reaches the page through TB.esc. */
(function () {
  var T = TB.T, Q = TB.eq, SLUG = "scrutiny-notice-first-response";
  var TOPIC = {
    q_sal: ["Salary", ["Form 16 (Form 130 from tax year 2026-27) from each employer", "Salary slips and the bank statement showing the credits"]],
    q_hp: ["House property or rent", ["Rent agreement and rent receipts", "Home loan interest certificate and municipal tax receipts"]],
    q_cg: ["Sale of shares, funds or property", ["Broker or fund capital gains statement, or the sale deed", "Proof of the purchase date, cost and expenses"]],
    q_biz: ["Business or profession", ["Books, profit and loss account and balance sheet", "Sales and expense bills, GST returns and any audit report"]],
    q_int: ["Interest, dividends or other income", ["Bank interest certificates and dividend statements"]],
    q_ded: ["Deductions and exemptions", ["Receipts and certificates for each claim"]],
    q_cash: ["Cash deposits or large credits", ["Bank statements for the year with each large entry marked", "Proof of where each amount came from"]],
    q_loan: ["Loans or gifts received", ["Loan agreement or gift deed, and proof of the bank transfer", "Name, PAN and proof of income of the person who gave it"]],
    q_for: ["Foreign income or assets", ["Foreign account and holding statements", "Proof of tax paid abroad"]]
  };
  var KEYS = Object.keys(TOPIC), BLANK = "____________________";
  var draft = "", box = null;
  var fyEnd = function (s) { return +s.slice(0, 4) + (+s.slice(5, 7) >= 4 ? 1 : 0); };   // calendar year in which its financial year ends

  function calc(v) {
    var none = { state: "", lim: "", order: "", papers: 0, left: 0 };
    var no = function (s) { return { empty: true, emptySub: s, n: none }; };
    if (!v.ty) return no("Choose the tax year in the notice.");
    if (["fd", "sv", "rb"].some(function (k) { return v[k] && !Q.valid(v[k]); })) return no("Check the dates.");
    var kind = v.kind || "scr", scr = kind === "scr", old = v.ty === "old", Y = old ? 0 : +v.ty, fd = v.fd || "", sv = v.sv || "", rb = v.rb || "";
    var tyEnd = old ? "" : (Y + 1) + "-03-31", today = Q.today();
    if (fd && !old && !Q.before(tyEnd, fd)) return no("Check the filing date: a return is filed after its tax year ends.");
    if (scr && fd && sv && Q.before(sv, fd)) return no("Check the dates: a scrutiny notice comes after the return.");
    if (rb && sv && Q.before(rb, sv)) return no("Check the dates: the reply date is before the notice was served.");

    var sec = scr ? (old ? "143(2) of the Income-tax Act, 1961" : "270(8) of the Income-tax Act, 2025") : old ? "142(1) of the Income-tax Act, 1961" : "268(1) of the Income-tax Act, 2025";
    var notes = [], state, lim = "", verdict, sub, order = old ? "" : (Y + 3) + "-03-31";
    if (scr) {
      if (fd && !(old && Q.before(fd, "2021-04-01"))) lim = fyEnd(fd) + "-06-30";
      if (!lim || !sv) {
        state = "need";
        verdict = lim ? "It had to be served by <em>" + Q.words(lim) + "</em>" : "Time limit <em>not worked out</em>";
        sub = lim ? "Add the date it was served on you to compare." : fd ? "Different limits applied to returns filed before April 2021. Ask a chartered accountant." : "Add the date you filed the return and the date the notice was served.";
      } else {
        state = Q.before(lim, sv) ? "late" : "in";
        verdict = state === "in" ? "The notice <em>came in time</em>" : "The notice <em>looks late</em>";
        sub = "The last date to serve it was " + Q.words(lim) + ". It was served on " + Q.words(sv) + ".";
      }
      if (state === "late") notes.push("Raise the delay in your first reply, as the draft does, and still answer the questions. Check the service date with care first: an electronic notice likely counts from the day it was sent.");
    } else {
      state = "nolimit";
      verdict = "This inquiry notice has <em>no last date of its own</em>";
      sub = "The section sets none" + (order ? ", but the assessment order itself is normally due by " + Q.words(order) : "") + ".";
      if (sv && !old && !Q.before(tyEnd, sv)) notes.push("The notice came before the tax year ended. An inquiry notice needs a return, or a filing date that has passed. Check the year on it.");
      if (kind === "ret" && fd) notes.push("You have already filed. Reply with the acknowledgement, and ask whether a fresh return is still needed.");
      if (kind === "info" || kind === "doc") notes.push("If it asks for assets and liabilities that are not in your accounts, the officer needs a senior officer’s approval first. You can politely ask whether it was given.");
    }
    if (old) notes.push("Notices for 2025-26 and earlier years usually come under the 1961 Act. This page uses the limits as they stood at the end of that Act and has not re-read its text. Confirm with a chartered accountant.");
    if (order && sv && Q.before(order, sv)) notes.push("The notice came after the usual last date for the assessment order. Some periods extend it. Ask a chartered accountant.");

    var CAN = {
      scr: ["Ask you to attend, or to give evidence that supports your return.", "Ask more questions later, each with its own reply date."],
      doc: ["Ask for accounts or documents it needs for the assessment.", old ? "Not reach back without limit: accounts older than three years before the year are normally out." : "Not ask for accounts of a period before 1 April " + (Y - 3) + "."],
      info: ["Ask for written information on the points it names, verified by you.", "Ask for a statement of what you own and owe."],
      ret: ["Ask you to file a return for the year, for yourself or for someone you answer for.", "Lead to an assessment without your figures if you do not file."]
    };
    var left = rb ? Q.day(rb) - Q.day(today) : 0, rows = [["Notice under", "Section " + sec]];
    if (lim) rows.push(["Last date to serve it", Q.words(lim)]);
    if (order) rows.push(["Assessment order normally due by", Q.words(order)]);
    if (rb) rows.push(["Your reply is due", Q.words(rb)], left < 0 ? ["Days past the reply date", String(-left)] : ["Days left to reply", left ? String(left) : "Today is the last day"]);
    if (rb && left < 0) notes.push("The reply date has passed. Reply now, explain the delay and ask for it to be accepted.");

    var papers = [], add = function (what, why) { papers.push(["A" + (papers.length + 1), what, why]); };
    add("Copy of the notice", "All points");
    if (kind === "ret" && !fd) add("Acknowledgement of the return, once filed", "All points");
    else add("Return, acknowledgement and tax computation", "All points");
    add("Form 26AS and AIS for the year", "All points");
    var picked = KEYS.filter(function (k) { return v[k]; }), points = picked.map(function (k) {
      var from = papers.length;
      TOPIC[k][1].forEach(function (p) { add(p, TOPIC[k][0]); });
      return [TOPIC[k][0], papers.slice(from).map(function (p) { return p[0]; }).join(", ")];
    });
    if (!picked.length) notes.push("Tick what the notice asks about to add papers for each topic.");

    var tx = function (k) { return String(v[k] || "").trim() || BLANK; };
    var L = ["MY DRAFT REPLY (my own letter, not an official form)", "", "To: the officer or unit named in the notice", "From: " + tx("nm"), "PAN: " + BLANK, "",
      "My reply to notice number " + tx("ref") + ", under section " + sec,
      "Tax year: " + (old ? BLANK : Y + "-" + String(Y + 1).slice(2)) + (sv ? ". It reached me on " + Q.words(sv) + "." : ""), ""];
    if (state === "late") L.push("About the date of the notice", "I filed my return on " + Q.words(fd) + ". By my reading, the last date to serve this notice was " + Q.words(lim)
      + ". I object that it was not served in time. I give my answers below without giving up this objection.", "");
    if (kind === "ret") L.push("About the return", fd ? "I filed the return on " + Q.words(fd) + ". The acknowledgement is attached as A2." : "I have filed / will file the return on " + BLANK + " (keep one).", "");
    L.push("My answers");
    (points.length ? points : [[BLANK, BLANK]]).forEach(function (p, i) {
      L.push((i + 1) + ". " + p[0], "   What you asked: " + BLANK, "   My answer: " + BLANK, "   Papers: " + p[1]);
    });
    L.push("", "More time (delete if not needed)", "I do not yet have " + BLANK + ". Please allow me until " + BLANK + " to send it.", "", "Papers with this letter");
    papers.forEach(function (p) { L.push(p[0] + ". " + p[1]); });
    L.push("", "Name: " + tx("nm"), "Date: " + BLANK);
    draft = L.join("\n");

    return {
      verdict: verdict, sub: sub, rows: rows,
      table: { head: ["No.", "Paper to gather", "For"], rows: papers.map(function (p) { return { cells: p }; }) },
      html: '<h3>What this notice can do</h3><ul class="sr-l"><li>' + CAN[kind].join("</li><li>") + "</li></ul><h3>A draft to edit</h3><p>A plain letter in your own name. Fill the blanks and check every fact.</p>"
        + '<div class="sr-s">' + TB.esc(draft) + "</div>",
      notes: notes, sheet: draft,
      next: '<p><b>What to do</b></p><ul class="sr-l"><li>' + ["Check the notice is on the portal, under e-Proceedings.", "Gather the papers and number them as in the list.",
        "Finish the draft, reply on the portal before the date and save the receipt."].join("</li><li>") + "</li></ul>",
      n: { state: state, lim: lim, order: order, papers: papers.length, left: left },
      text: T.strip(verdict) + ". " + sub + " " + papers.length + " papers to gather.",
      csv: [["No.", "Paper to gather", "For"]].concat(papers)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({
    calc: calc,
    render: function (r) { draft = r && !r.empty ? r.sheet || "" : ""; if (box) box.hidden = !draft; },
    init: function () {
      var slot = document.getElementById("tx");
      if (!slot) return;
      box = document.createElement("p"); box.hidden = true;
      var b = document.createElement("button"); b.type = "button"; b.className = "btn ghost"; b.id = "sr-copy"; b.textContent = "Copy the draft";
      b.addEventListener("click", function () { TB.copyText(draft, b); });
      box.appendChild(b); slot.parentNode.insertBefore(box, slot.nextSibling);
    }
  });
})();
