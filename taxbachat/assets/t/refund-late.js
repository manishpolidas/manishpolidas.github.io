/* Income tax refund not received: is it late yet, the next step, a grievance note (sources: tools/refund_late.py).
     usual wait = e-verified + 35 days;  last day for the processing notice = 31 December after the financial year of filing ends
     interest = TB.ret.refund (0.5% a month, ret-core.js), with the tax left out, so the 10% test is only a note */
(function () {
  var TB = window.TB, T = TB.T, Q = TB.eq, K = T.data() || {}, SLUG = "refund-not-received";
  var days = function (n) { return n + (n === 1 ? " day" : " days"); };
  var link = function (slug, s) { return '<a href="' + TB.base + slug + '/">' + s + "</a>"; };

  function calc(v) {
    var n = { state: "", usual: "", last: "", interest: 0, months: 0 };
    var no = function (s) { return { empty: true, emptySub: s, n: n }; };
    var today = Q.today(), st = v.st || "proc", fd = v.fd || "", ev = v.ev || "", yr = v.yr || "2025-26", amt = v.amt || 0, rows = [], notes = [], hint = "";
    if (!fd) return no("Enter the date you filed the return.");
    if (!Q.valid(fd) || (ev && !Q.valid(ev))) return no("Enter the dates again: one of them does not exist.");
    if (Q.before(today, fd) || (ev && Q.before(today, ev))) return no("Enter dates that are not in the future.");
    if (ev && Q.before(ev, fd)) return no("Enter an e-verified date on or after the day you filed.");
    if (yr !== "old" && Q.before(fd, (+yr.slice(0, 4) + 1) + "-04-01")) return no("Enter a filing date after the year ended, or change the year of the income.");
    if (st === "nov") ev = "";
    else if (!ev) ev = fd;

    var fyEnd = +fd.slice(0, 4) + (+fd.slice(5, 7) >= 4 ? 1 : 0);
    n.last = fyEnd + "-12-31";
    var act = yr === "2026-27" ? "Income-tax Act, 2025" : "Income-tax Act, 1961";
    var yrW = yr === "old" ? "[year]" : yr, claimed = amt ? T.money(amt) : "[amount]";
    rows.push(["Filed", Q.words(fd)]);
    if (ev) {
      n.usual = Q.iso(Q.day(ev) + K.weeks * 7); n.waited = Q.day(today) - Q.day(ev);
      rows.push(["E-verified", Q.words(ev)], ["Usual wait ends", Q.words(n.usual)]);
      if (Q.day(ev) - Q.day(fd) > K.verify) notes.push("You e-verified more than " + K.verify + " days after filing. The return may count as filed late, which can change the refund and the interest. " + link("itr-e-verification-checker", "Check it") + ".");
    }
    if (st === "proc" || st === "nov") rows.push(["Last day for the processing notice", Q.words(n.last)]);

    // Interest so far, from the shared sum. Not for older years, nor when the refund was cut or is not verified.
    if (amt && yr !== "old" && (st === "proc" || st === "fail" || st === "iss")) {
      var r = TB.ret.refund({ yr: yr, tax: 0, tds: amt, tds2: 0, tcs: 0, adv: 0, sat: 0, sal: 0, oth: 0, filed: v.filed || "on", fdate: fd, rdate: today, _given: { tax: true } });
      if (!r.empty && r.n.interest) {
        n.interest = r.n.interest; n.months = r.n.months;
        rows.push(["Interest so far, about", T.money(n.interest)]);
        notes.push("Interest is 0.5% for each month or part of one, here " + n.months + ". None is due if the refund is under 10% of your tax, and delay you caused can be left out. It counts only for tax paid as TDS, TCS or advance tax here.");
      }
    }

    var note = function (what, ask) {
      n.draft = ["Subject: Income tax refund not received, income of " + yrW, "", "I filed my return for " + yrW + " on " + Q.words(fd) + (ev ? " and e-verified it on " + Q.words(ev) : "") + ". I claimed a refund of " + claimed + ".", what, "",
        "Please:"].concat(ask, ["- tell me if anything is needed from me.", "", "My return’s acknowledgement number is [number]. My bank account for refunds is validated on the portal: [yes / no]."]).join("\n");
      return "<h3>A grievance note</h3><p>Your own words: change them, fill the blanks, keep only what is true. Send it only inside the portal, never by replying to a message.</p>" +
        '<textarea id="rl-draft" class="rl-m" readonly aria-label="A grievance note">' + TB.esc(n.draft) + '</textarea>' +
        '<p><button type="button" class="btn ghost small" data-copy-from="rl-draft">Copy the note</button></p>';
    };
    var how = "Send it on the portal: Grievances, Submit Grievance, department CPC-ITR, category Refund" + ", " + act + ". Save the acknowledgement number.";
    var out = function (state, verdict, sub, html, steps) {
      n.state = state;
      steps.push("Ignore any call, SMS or email that offers to release your refund. Never share an OTP or password.");
      return { verdict: verdict, sub: sub, rows: rows, notes: notes, hint: hint, html: html || "", next: '<p><b>What to do</b></p><ul class="rl-l"><li>' + steps.join("</li><li>") + "</li></ul>", n: n,
        text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows.map(function (x) { return [x[0], T.strip(String(x[1]))]; })) };
    };
    var check = "Check that your bank account is validated and set to “Nominate for Refund”: My Profile, My Bank Account.";

    if (st === "nov") {
      var vl = Q.iso(Q.day(fd) + K.verify), left = Q.day(vl) - Q.day(today);
      n.verify = vl;
      rows.push(["E-verify by", Q.words(vl)]);
      return left >= 0 ? out("verify", "<em>E-verify</em> your return by " + Q.words(vl), "No refund starts before that. You have " + (left ? days(left) + " left." : "only today."), "", ["E-verify now on the portal: e-File, Income Tax Returns, e-Verify Return.", check, "Come back here five weeks after that if nothing comes."])
        : out("verifylate", "The " + K.verify + " days to e-verify <em>are over</em>", "They ended on " + Q.words(vl) + ". The refund can’t start until the return counts.", "", [link("itr-e-verification-checker", "See what you can still do") + ". You may have to ask for the delay to be excused.", check]);
    }
    if (st === "fail") {
      var f = ["Fix the reason first: account not validated, name not the same as on your PAN, wrong IFSC, closed account, or PAN inoperative.", check + " Validation can take 10 to 12 working days.",
        "Then Services, Refund Reissue, Create Refund Reissue Request. Pick the account, e-verify, and keep the Transaction ID."];
      if (v.again) return out("failagain", "You asked again: <em>now send a grievance</em>", "First look under View Refund Reissue Request for its status. If it is stuck, send the note.",
        note("The refund failed. I then asked for it again through Refund Reissue on [date], Transaction ID [number]. It has still not come.", ["- send the refund to my validated account;", "- tell me why it failed;"]), ["Look at the status of your request.", how, "If it failed again, " + f[0].charAt(0).toLowerCase() + f[0].slice(1)]);
      return out("fail", "Fix the cause, then <em>ask for it again</em>", "Your refund is not lost. The bank could not take it.", "", f);
    }
    if (st === "iss") {
      return out("iss", "Look in <em>the account you chose for refunds</em>", "The department has sent it. It may be in another account of yours.",
        note("The portal says the refund was issued, but it is not in my bank account as on " + Q.words(today) + ".", ["- tell me the date, the amount and the bank it was sent to;", "- send it again if it came back;"]), [
          "See which account is set for refunds: My Profile, My Bank Account. Check its statement from the date it was issued.", "Was part of it adjusted? The amount may be smaller than you expect.",
          "Look at the status again in a few days. If it changes to failed, ask again through Refund Reissue.", "Still nothing? " + how]);
    }
    if (st === "adj") {
      return out("adj", "It went to <em>an old tax demand</em>", "Check if that demand was right. If it was not, you can object.", "", [
        link("refund-adjusted-against-demand", "Check the demand and draft a reply") + ".", "Look on the portal under Pending Actions for the demand and its year.", "Paid that demand already? Keep the challan ready."]);
    }
    if (st === "less") {
      return out("less", "The department’s sum <em>differs from yours</em>", "The notice it sent shows both sums side by side. Find the line that changed.", "", [
        link("intimation-143-1-checker", "Find the line that differs") + ".", "Its mistake? Ask for a correction (rectification) on the portal. Yours? See if you can still revise the return.", "The refund may also have gone to an old demand: " + link("refund-adjusted-against-demand", "check that") + "."]);
    }
    if (!Q.before(n.usual, today)) {
      var w = Q.day(n.usual) - Q.day(today);
      return out("wait", "Not late yet: wait until <em>" + Q.words(n.usual) + "</em>", "The portal says 4 to 5 weeks from e-verifying is usual. " + (w ? days(w) + " to go." : "That is today."), "", [check, "Look for an email or a notice on the portal about your return. Reply if there is one.", "Nothing by then? Come back here for a note to send."]);
    }
    var past = Q.before(n.last, today);
    if (past) hint = "The last day for the processing notice has passed. Say so in your note. We found no rule on what happens next, so consider asking a tax adviser.";
    return out(past ? "past" : "late", "It is late: <em>send a grievance</em>", "It has been " + days(n.waited) + " since you e-verified. About five weeks is usual." + (past ? "" : " The department may still have until " + Q.words(n.last) + " to process the return."),
      note("It has been " + days(n.waited) + " since then, and the return is still not processed." + (past ? " The last day to send the processing notice was " + Q.words(n.last) + "." : ""), ["- process my return and send the refund, with any interest due;", "- tell me the reason for the delay;"]), [
        "First look for an email or a notice on the portal. A question left unanswered can hold up a refund.", check, how]);
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
