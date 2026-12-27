/* Inactive bank account (tools/inoperative_account.py quotes the RBI paragraphs).
     inactive  = from the day after 24 months without use ("over two years"); savings and current accounts only
     unclaimed = from the day 120 months are complete ("ten years or more")
     due       = the 3rd working day after the complete request
   The months and days are page data (INACT in the module). */
(function () {
  var T = TB.T, Q = TB.eq, K = T.data() || {}, SLUG = "inoperative-account-reactivation";
  var plus = function (s, n) { return Q.iso(Q.day(s) + n); };
  function work(n) {   // not a Sunday, nor the second or fourth Saturday
    var w = (((n + 4) % 7) + 7) % 7, k = Math.ceil(new Date(n * 864e5).getUTCDate() / 7);
    return w !== 0 && !(w === 6 && (k === 2 || k === 4));
  }
  function workDay(s, k) { var i = Q.day(s); while (k > 0) { i++; if (work(i)) k--; } return Q.iso(i); }

  function calc(v) {
    var no = function (s) { return { empty: true, emptySub: s, n: { state: "" } }; };
    var last = v.last || "", asked = v.asked || "", today = Q.today(), w = Q.words, typ = v.typ || "sav", said = v.said || "ns", fd = typ === "fd";
    if (!last) return no("Enter the date you last used the account.");
    if (!Q.valid(last) || Q.before(last, "1950-01-01")) return no("Check the date you last used the account.");
    if (Q.before(today, last)) return no("Check the date: it is after today.");
    if (asked && (!Q.valid(asked) || Q.before(today, asked) || Q.before(asked, last))) return no("Check the date you gave the papers. It must be after you last used the account, and not after today.");

    var off = Q.addMonths(last, K.offMonths), from = plus(off, 1), unc = Q.addMonths(last, K.unclaimedMonths), warn = Q.addMonths(last, K.warnMonths);
    var old = !Q.before(today, unc), state = old ? "unclaimed" : fd ? "fd" : typ === "sch" ? "scheme" : Q.before(off, today) ? "inactive" : "active";
    // The charge ban is for an account the bank has classed as inactive: by the dates, or because the bank says so.
    var stopped = !fd && (state === "inactive" || state === "unclaimed" || said === "inop");
    var pen = Math.max(0, v.pen || 0), fee = Math.max(0, v.fee || 0), back = stopped ? pen + fee : 0;
    var hol = Math.min(20, Math.max(0, Math.round(v.hol || 0))), due = asked ? workDay(asked, K.workDays + hol) : "", late = !!due && Q.before(due, today);
    var verdict, sub, rows = [[fd ? "The deposit matured on" : "You last used it on", w(last)]], notes = [], ev = [], hint = "";

    if (state === "active") {
      verdict = "It should still be <em>active</em>";
      sub = "It can become inactive after " + w(off) + ". One small payment or a KYC update before then keeps it going.";
      if (Q.before(warn, today)) notes.push("It is over a year since you used it, so the bank should have written to warn you.");
      if (said === "inop") hint = "<b>The dates do not match.</b> By your date it is too early to call it inactive. Ask the bank which date it has as your last use.";
      ev.push({ iso: off, slug: SLUG, name: "Use the bank account before it becomes inactive", line: "A small payment, a cash deposit or a KYC update counts." });
    } else if (state === "inactive") {
      verdict = "It is likely <em>inactive</em> since " + w(from);
      sub = "Your money is safe and still yours. Update your KYC, and the bank must restart the account free.";
    } else if (state === "scheme") {
      verdict = "It <em>should not be made inactive</em> just because you did not use it";
      sub = "Banks must keep scheme and scholarship accounts out of the two-year rule. If it is blocked, ask for the reason in writing.";
    } else if (state === "fd") {
      verdict = "Your deposit is <em>not unclaimed</em> yet";
      sub = "The two-year rule is for savings and current accounts. Ask the bank to pay or renew the deposit now, and what interest it adds after the maturity date.";
    } else {
      verdict = "It is likely <em>unclaimed</em>, but it is still yours";
      sub = "After 10 years the bank moves the money to a fund kept by the RBI. Claim it from your bank, not from the RBI. There is no fixed last date.";
    }
    if (!fd && typ !== "sch") rows.push(["Two years end on", w(off)]);
    rows.push(["Ten years end on", w(unc)]);
    if (due) rows.push(["You gave all the papers on", w(asked)], ["The bank should restart it by", w(due)]);
    if (back) {
      if (pen) rows.push(["Low-balance penalty to ask back", pen]);
      if (fee) rows.push(["Restart fee to ask back", fee]);
      rows.push(["Total to ask back", back]);
      notes.push("Charges count only from the day the account became inactive, and from " + w(K.start) + ", when the rule we read began. Leave out any before that.");
    } else if (pen + fee > 0) notes.push("We have not added the charges you typed. The ban on them is for an account the bank treats as inactive.");
    if (late) hint = (hint ? hint + " " : "") + "<b>The bank is late.</b> If your papers were complete, it should have finished by " + w(due) + ". Complain in writing now.";
    else if (due) ev.push({ iso: due, slug: SLUG, name: "Bank should have restarted my account", line: "If it has not, complain in writing and keep the date." });
    if (said === "ord") notes.push("A freeze by an order is a separate block. Restarting the account may not lift it. Ask the bank which office gave the order.");
    if (said === "kyc") notes.push("A KYC update restarts the clock too: it counts as using the account.");

    var steps;
    if (state === "active" && said !== "inop") steps = ["Make one small payment or deposit yourself. Interest from the bank does not count.", "Going to use another bank? Tell this bank why, or close the account."];
    else {
      steps = [fd ? "Take your deposit receipt, ID and address papers to the bank." : "Take your ID and address papers to any branch of the bank. Ask if it can be done by video call.",
        "Give the letter, and get a receipt with the date.", "Check your passbook for charges and missing interest.",
        "No answer? Complain to the bank first, then to the RBI Ombudsman."];
    }

    var ask = fd ? "pay or renew my deposit" : "restart my account";
    var L = ["To: The Branch Manager, [name of bank and branch]", "Date: [date]", "", "Subject: Please " + ask, "", "Dear Sir or Madam,", "",
      fd ? "1. I have a fixed deposit with your bank that matured on " + w(last) + "." : "1. I have a " + (typ === "cur" ? "current" : typ === "sch" ? "zero balance" : "savings") + " account with your bank. I last used it on " + w(last) + "."];
    if (asked) L.push("2. I gave my request and KYC papers on " + w(asked) + "." + (late ? " It is still not done." : ""));
    else L.push("2. My KYC papers are with this letter.");
    L.push("", "Please:");
    var P = [ask + (fd ? "" : ", and tell me in writing if any paper is missing"), "give me a dated receipt for this letter"];
    if (!fd) P.push("add any savings interest that is due, if this account earns it");
    if (state === "unclaimed") P.push("if the money has gone to the RBI’s fund, pay it to me and make the claim from the fund yourself");
    if (state === "scheme") P.push("tell me why the account was stopped, as it was opened for a government scheme or scholarship");
    if (back) P.push("return " + T.money(back) + ": " + [pen ? "low-balance penalty of " + T.money(pen) : "", fee ? "restart fee of " + T.money(fee) : ""].filter(Boolean).join(" and "));
    P.forEach(function (s, i) { L.push("(" + "abcdefg".charAt(i) + ") " + s + (i === P.length - 1 ? "." : ";")); });
    if (!fd) L.push("", "I understand that the Reserve Bank of India’s Responsible Business Conduct Directions, 2025 ask banks to deal with a complete request within three working days, with no charge for restarting the account" +
      (back && pen ? " and no low-balance penalty while it is inactive" : "") + ".");
    L.push("", "I have not written the account number here. I will give it at the branch.", "", "Yours faithfully,", "[Your name]");

    ev = ev.filter(function (e) { return !Q.before(e.iso, today); });
    return {
      verdict: verdict, sub: sub, rows: rows, hint: hint, notes: notes,
      html: (ev.length ? "<p>" + ev.map(function (e) {
        return '<button type="button" class="btn ghost small" data-ics-one="' + TB.esc(JSON.stringify(e)) + '" data-file="bank-account-' + e.iso + '.ics">Add ' + w(e.iso) + " to my calendar</button>";
      }).join(" ") + "</p>" : "") + (state === "active" && said !== "inop" && !asked ? "" : "<h3>A letter to edit</h3><p>Your own words to the bank. Fill the blanks, and keep only what is true.</p>" +
        '<div class="ia-s" id="ia-msg">' + TB.esc(L.join("\n")) + '</div><p><button type="button" class="btn ghost small" data-copy-from="ia-msg">Copy the letter</button></p>'),
      next: '<p><b>What to do</b></p><ul class="ia-l"><li>' + steps.join("</li><li>") + "</li></ul>",
      n: { state: state, off: off, unc: unc, due: due, late: late ? 1 : 0, back: back, events: ev.length },
      text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
