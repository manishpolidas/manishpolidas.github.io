/* Return filed: verify it by when (tools/itr_verify.py quotes the portal's questions).
     last day = filing date + 30 days (+ 120 if filed on or before 31 July 2022)
     verified in time: counts from the filing date;  late: counts from the day it is verified. */
(function () {
  var TB = window.TB, T = TB.T, Q = TB.eq, K = T.data() || {}, SLUG = "itr-e-verification-checker";
  var days = function (n) { return n + (n === 1 ? " day" : " days"); };

  function calc(v) {
    var n = { state: "", by: "", left: null, counts: "", late: "" };
    var no = function (s) { return { empty: true, emptySub: s, n: n }; };
    var today = Q.today(), fd = v.fd || "", yes = v.st === "yes", vd = yes ? v.vd || "" : "", yr = v.yr || "2025", typ = v.typ || "";
    if (!fd) return no("Enter the date you filed your return.");
    if (!Q.valid(fd) || (vd && !Q.valid(vd))) return no("Enter the date again: it does not exist.");
    if (Q.before(today, fd)) return no("Enter a filing date that is not in the future.");
    if (yes && !vd) return no("Enter the date it was verified.");
    if (vd && Q.before(vd, fd)) return no("Enter a verified date on or after the day you filed.");
    if (vd && Q.before(today, vd)) return no("Enter a verified date that is not in the future.");
    var Y = (K.years || {})[yr];
    if (Y && Q.before(fd, Y.open)) {
      if (yr === "2026") return no("Choose an earlier year: a return for 2026-27 can be filed only after the year ends on 31 March 2027.");
      Y = null;     // an older return while the first choice was left as it is: give the date, not the effect
    }

    var lim = Q.before(fd, K.frm) ? K.old : K.days, by = Q.iso(Q.day(fd) + lim), left = Q.day(by) - Q.day(today), on = yes ? vd : today, inTime = !Q.before(by, on);
    var rows = [["You filed on", Q.words(fd)], ["Time to verify", days(lim)], ["Last day to verify", Q.words(by)]], notes = [], hint = "", ev = null, verdict, sub, next;
    var counts = inTime ? fd : on, due = Y && typ && typ !== "fix" ? Y[typ] : "";
    n.by = by; n.left = left; n.counts = counts;

    // What the date that counts does to the return. Only when the year and the kind are known.
    var effect = "";
    if (due) {
      n.late = Q.before(Y.late, counts) ? "gone" : Q.before(due, counts) ? "late" : "ontime";
      n.was = Q.before(Y.late, fd) ? "gone" : Q.before(due, fd) ? "late" : "ontime";
      rows.push(["Your return was due by", Q.words(due)]);
      if (n.late === "gone" && n.was !== "gone") effect = "That is after " + Q.words(Y.late) + ", the last day for a late return. The pages we read do not say what happens then. Ask the helpline, 1800 103 0025, before you rely on this return.";
      else if (n.late === "late" && n.was === "ontime") effect = "You filed on time, but it would now be a late return. That can mean a late fee, more interest, losses you cannot carry forward, and losing the old regime.";
      else if (n.late === "late") effect = "It was already a late return when you filed it.";
      else if (n.late === "ontime") effect = "That is still within the due date, so it is not a late return.";
      else effect = "It was filed after " + Q.words(Y.late) + ", the last day for a late return. Check on the portal which kind of return it was.";
    }

    if (yes) {
      rows.push(["You verified on", Q.words(vd)]);
      if (inTime) {
        n.state = "ok"; verdict = "Verified <em>in time</em>"; sub = "Your return counts as filed on " + Q.words(fd) + ", the day you uploaded it.";
        next = ["Keep the acknowledgement and the email that says it is verified.", "Watch for the department’s message once the return is processed."];
      } else {
        n.state = "oklate"; verdict = "Verified <em>" + days(Q.day(vd) - Q.day(by)) + " late</em>"; sub = "Your return counts as filed on " + Q.words(vd) + ", not " + Q.words(fd) + ".";
        hint = effect;
        next = ["Look on the portal for your condonation request, the request to accept the delay. See if it is approved.", "Not approved yet? Do not treat the return as settled.", "Check if a late fee or more interest is now due."];
      }
      rows.push(["Counts as filed on", Q.words(counts)]);
    } else if (inTime) {
      n.state = "open"; verdict = "Verify by <em>" + Q.words(by) + "</em>";
      sub = (left ? "You have " + days(left) + " left." : "That is today.") + " Do it in time and the return counts as filed on " + Q.words(fd) + ".";
      if (left <= 7) hint = "Do it online today. Posting the form is risky now: it must reach the Bengaluru office by the last day, not just be sent.";
      ev = { iso: by, slug: SLUG, name: "Verify your income tax return", line: "Filed on " + Q.words(fd) + ". An unverified return does not count." };
      next = ["Go to the income tax portal and choose e-Verify Return.", "The quickest way is an Aadhaar OTP, if your mobile number is linked to Aadhaar.", "Wait for the success message and the email. Keep both."];
      if (due && n.was === "ontime" && Q.before(due, Q.iso(Q.day(by) + 1))) notes.push("If you miss the last day, a return filed on time can turn into a late one.");
    } else {
      n.state = "missed"; verdict = "The time ended on <em>" + Q.words(by) + "</em>"; sub = "Right now the return is treated as not filed. You can still verify it, with a request to accept the delay.";
      hint = "If you verify today and the delay is accepted, it counts as filed on " + Q.words(today) + ", not " + Q.words(fd) + "." + (effect ? " " + effect : "");
      rows.push(["Late by", days(-left)], ["If you verify today, counts as filed on", Q.words(today)]);
      next = ["Log in to the income tax portal and start e-Verify Return. It asks why you are late.", "Give a true, short reason, then verify.", "Come back to check that the request is approved. One portal page says the return is valid only then."];
    }
    if (inTime && effect && (yes || n.was !== "ontime")) notes.push(effect);
    if (lim === K.old) notes.push("Returns filed on or before 31 July 2022 had " + days(K.old) + ". Since then it is " + days(K.days) + ".");
    if (yr === "2026") notes.push("Returns for 2026-27 come under the new Income-tax Act, 2025. We found no time limit published for them, so this uses the " + days(K.days) + " that apply now. Check the portal.");
    if (typ === "fix") notes.push("For a revised or updated return, this page gives the last day only. A late verification can matter more there, because those have their own last dates.");

    return {
      verdict: verdict, sub: sub, rows: rows, hint: hint, notes: notes,
      html: ev ? '<p><button type="button" class="btn ghost small" data-ics-one="' + TB.esc(JSON.stringify(ev)) + '" data-file="verify-return-' + by + '.ics">Add ' + Q.words(by) + " to my calendar</button></p>" : "",
      next: '<p><b>What to do</b></p><ul class="iv-l"><li>' + next.join("</li><li>") + "</li></ul>",
      n: n, text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc, render: function (r, v) { var e = document.getElementById("iv-done"); if (e) e.hidden = v.st !== "yes"; } });
})();
