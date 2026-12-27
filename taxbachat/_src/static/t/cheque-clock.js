/* Cheque bounce dates (tools/cheque_bounce.py quotes sections 138 and 142 of the Negotiable Instruments Act, 1881).
   Every count leaves out its first day; the "safer date" is one day earlier, in case the first day is counted.
   Notice: 30 days from the bank's information. Payment: 15 days from receipt of the notice. The right to complain
   starts the day after those 15 days, and the complaint is due within one month of that day. */
(function () {
  var T = TB.T, Q = TB.eq, K = T.data(), SLUG = "cheque-bounce-timeline";
  var WD = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];
  var full = function (s) { return Q.words(s) + " (" + WD[(((Q.day(s) + 4) % 7) + 7) % 7] + ")"; };
  var plus = function (s, n) { return Q.iso(Q.day(s) + n); };
  var days = function (n) { return n + (n === 1 ? " day" : " days"); };

  function calc(v) {
    var none = { stage: "", notice: "", pay: "", cause: "", file: "", valid: "" };
    var no = function (s) { return { empty: true, emptySub: s, n: none }; };
    var cd = v.cd || "", pd = v.pd || "", md = v.md || "", ns = v.ns || "", nr = v.nr || "", fp = v.fp || "", today = Q.today();
    if ([cd, pd, md, ns, nr, fp].some(function (s) { return s && !Q.valid(s); })) return no("Check the dates.");
    if (!md) return no("Enter the date the bank told you the cheque was returned.");
    if (cd && Q.before(md, cd)) return no("Check the dates: a cheque can’t bounce before the date written on it.");
    if (pd && ((cd && Q.before(pd, cd)) || Q.before(md, pd))) return no("Check the date the cheque was given to the bank.");
    if (ns && Q.before(ns, md)) return no("Check the dates: the notice can’t go before the bank’s news.");
    if (nr && Q.before(nr, ns || md)) return no("Check the dates: the notice can’t arrive before it was sent.");
    if (nr && !ns) return no("Enter the date the notice was sent.");
    if (fp && Q.before(fp, md)) return no("Check the dates: full payment can’t come before the cheque bounced.");

    var give = v.side === "give", last = plus(md, K.notice), pay = "", cause = "", file = "", rows = [], notes = [], ev = [], stage, verdict, sub, hint = "", steps = [];
    var left = function (s) { return Q.day(s) - Q.day(today); };
    var late = !!ns && Q.before(last, ns), valid = cd ? Q.addMonths(cd, K.valid) : "", stale = !!(cd && Q.before(valid, pd || cd));
    if (nr) { pay = plus(nr, K.pay); cause = plus(pay, 1); file = Q.addMonths(cause, K.file); }
    var fsafe = file ? plus(file, -1) : "", paidOk = !!fp && (!pay || !Q.before(pay, fp));

    if (cd) rows.push(["Cheque could be given to the bank until", full(valid)]);
    rows.push(["Bank’s news of the bounce", full(md)], ["Last date for the written notice", full(last)]);
    if (!ns) rows.push(["Safer date for the notice", full(plus(last, -1))]);
    if (ns) rows.push(["Notice sent", full(ns) + (late ? ", late" : ", in time")]);
    if (nr) rows.push(["Notice received", full(nr)], ["Last date to pay", full(pay)], ["Complaint can be made from", full(cause)],
      ["Last date for the complaint", full(file)], ["Safer date for the complaint", full(fsafe)]);

    if (paidOk) {
      stage = "paid"; verdict = "<em>Paid in time</em>";
      sub = "The full amount was paid" + (pay ? " by " + Q.words(pay) : " before the time to pay ran out") + ", so section 138 should not apply.";
      steps.push(give ? "Get a signed receipt, and ask for the cheque back." : "Give a signed receipt, and return the cheque.");
    } else if (late) {
      stage = "late"; verdict = "The notice looks <em>late</em>";
      sub = "It had to be given by " + Q.words(last) + ". The Act lets a court excuse a late complaint, but says nothing like that about a late notice.";
      steps.push(give ? "Show the dates to a lawyer before you reply." : "Ask a lawyer if the cheque can be given to the bank again while it is still valid, and about a civil claim for the money.");
    } else if (!ns) {
      stage = left(last) < 0 ? "missed" : "notice";
      if (stage === "missed") {
        verdict = "The notice date was <em>" + Q.words(last) + "</em>"; sub = "The " + K.notice + " days to give a written notice have passed.";
        steps.push(give ? "Even so, the money may still be owed. Talk to a lawyer." : "See a lawyer now. Ask if the cheque can go to the bank again while it is still valid, or if a civil claim is better.");
      } else {
        verdict = (give ? "A notice may come until <em>" : "Send the notice by <em>") + Q.words(last) + "</em>";
        sub = give ? "Pay the full amount now if you can. It is the simplest way to end this." : "You have " + (left(last) === 0 ? "today only" : days(left(last)) + " left") + " to demand the money in writing.";
        if (!give) { hint = "Do not wait for the last day. Aim to have the notice delivered, not only posted, by " + Q.words(plus(last, -1)) + "."; }
        steps.push(give ? "Pay by bank transfer, so there is proof, and tell the other person in writing." : "See a lawyer this week. The notice must ask for the cheque amount, in writing.",
          give ? "If a notice comes, write down the day you got it. You then have " + K.pay + " days to pay." : "Send it by registered or speed post and keep the receipt and tracking page.");
        ev.push([give ? last : plus(last, -1), give ? "Last day a cheque bounce notice can be given" : "Cheque bounce notice: safer last date"], [last, "Cheque bounce notice: last date"]);
      }
    } else if (!nr) {
      stage = "wait"; verdict = "Find the <em>delivery date</em>";
      sub = "The notice was sent in time. The " + K.pay + " days to pay start when it is received, so the later dates need that day.";
      steps.push(give ? "Write down the day the notice reached you, and enter it above." : "Look up the tracking page and save a copy. Enter the delivery date above.");
    } else if (left(pay) >= 0) {
      stage = "pay"; verdict = (give ? "Pay by <em>" : "Wait for payment until <em>") + Q.words(pay) + "</em>";
      sub = give ? "If you pay the full cheque amount by then, section 138 should not apply." : "The other person has " + K.pay + " days from getting the notice. A complaint before " + Q.words(cause) + " is too early.";
      steps.push(give ? "Pay in full by bank transfer and keep proof. Part payment may not be enough." : "Use this time to get the complaint and papers ready with your lawyer.");
      if (give) steps.push("Think you do not owe the money? See a lawyer now, and reply to the notice in writing.");
      ev.push([pay, "Cheque bounce: last date to pay"]);
      if (!give) ev.push([cause, "Cheque bounce: complaint can be made from today"], [fsafe, "Cheque bounce complaint: safer last date"]);
    } else if (left(file) >= 0) {
      stage = "file"; verdict = (give ? "A complaint can come until <em>" : "File the complaint by <em>") + Q.words(file) + "</em>";
      sub = give ? "The time to pay without a case ended on " + Q.words(pay) + ". You can still settle, but both sides must agree." : "The time to pay ended on " + Q.words(pay) + ". " + (left(file) === 0 ? "Today is the last day." : days(left(file)) + " left.");
      if (!give) hint = left(fsafe) >= 0 ? "Aim for " + Q.words(fsafe) + " or before, in case the first day is counted." : "Go to a lawyer today.";
      steps.push(give ? "See a lawyer now, before a court paper comes." : "See a lawyer now. The complaint must be in writing, to a Magistrate’s court.");
      ev.push([give ? file : fsafe, give ? "Cheque bounce: last date for a complaint" : "Cheque bounce complaint: safer last date"], [file, "Cheque bounce complaint: last date"]);
    } else {
      stage = "over"; verdict = "The complaint date was <em>" + Q.words(file) + "</em>";
      sub = "A court may still accept a late complaint if there was a good enough reason for the delay.";
      steps.push(give ? "Do not take it that the matter is over. If a court paper comes, see a lawyer at once." : "See a lawyer today, with proof of why it is late. Ask about a civil claim too.");
    }
    if (fp && !paidOk) notes.push("Payment on " + Q.words(fp) + " came after the last date. It does not undo the bounce by itself, but the two sides can settle, even in court.");
    if (stale) notes.push("The cheque went to the bank after " + Q.words(valid) + ". Banks do not pay a cheque older than " + K.valid + " months, and section 138 needs it to be given in while valid. Ask a lawyer about this first.");
    if (v.why === "oth") notes.push("The Act names two reasons: not enough money, or more than the limit agreed with the bank. For a closed account, stopped payment or a signature mismatch, ask a lawyer how courts treat it.");
    if (v.debt === "no") notes.push("Section 138 is for a cheque that pays a debt or something else legally owed. A gift or donation cheque may not count.");
    if (v.del === "ret" && nr) notes.push("The notice came back or was refused. Delivery is then something a court decides, and the dates here use the day the post tried to deliver it. Show the envelope to a lawyer.");
    if (file && /^(Sat|Sun)/.test(WD[(((Q.day(file) + 4) % 7) + 7) % 7])) notes.push("The last date for the complaint is a weekend. Do not count on an extra day.");
    steps.push("Keep the cheque, the bank’s return slip, the notice and the postal proof together.");

    var seen = {}, html = ev.filter(function (e) { var ok = e[0] && left(e[0]) >= 0 && !seen[e[0]]; seen[e[0]] = 1; return ok; }).map(function (e) {
      var o = { iso: e[0], slug: SLUG, name: e[1], line: "Check the date with your lawyer." };
      return '<button type="button" class="btn ghost small" data-ics-one="' + TB.esc(JSON.stringify(o)) + '" data-file="cheque-' + e[0] + '.ics">Add ' + Q.words(e[0]) + " to my calendar</button>";
    });
    return {
      verdict: verdict, sub: sub, rows: rows, hint: hint, notes: notes,
      html: html.length ? "<p>" + html.join(" ") + "</p>" : "",
      next: '<p><b>What to do</b></p><ul class="cb-l"><li>' + steps.join("</li><li>") + "</li></ul>",
      n: { stage: stage, notice: last, pay: pay, cause: cause, file: file, valid: valid, events: html.length },
      text: T.strip(verdict) + ". " + sub, csv: [["Step", "Date"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
