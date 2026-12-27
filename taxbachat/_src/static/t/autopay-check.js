/* Autopay taken without an OTP or a warning: each fact against RBI's e-mandate rules (tools/bank_debits.py quotes them).
   No names or account numbers are asked for: the letter leaves [blanks]. */
(function () {
  var TB = window.TB, T = TB.T, Q = TB.eq, K = T.data() || {}, SLUG = "autopay-mandate-checker";

  function calc(v) {
    var n = { state: "", points: [], limit: null };
    var no = function (s) { return { empty: true, emptySub: s, n: n }; };
    var dt = v.dt || "", amt = v.amt || 0, set = v.set || "yes", nach = v.via === "nach", kind = v.kind || "ord", today = Q.today();
    if (!dt && !amt) return no("Enter the date and the amount taken.");
    if (!dt || !Q.valid(dt)) return no("Enter the date the money went.");
    if (Q.before(today, dt)) return no("Enter a date that is not in the future.");
    if (!(amt > 0)) return no("Enter the amount taken.");
    var rows = [["Money taken", T.money(amt) + " on " + Q.words(dt)]], notes = [], steps = [], pts = [], hint = "";
    var add = function (id, short, line) { n.points.push(id); pts.push([short, line]); };
    var link = function (slug, s) { return '<a href="' + TB.base + slug + '/">' + s + "</a>"; };
    var fraud = link("online-fraud-money-back-checker", "See what the bank must return") + ". The time to report is short.";
    var stop = "Cancel the autopay in your " + (nach ? "bank’s app, or in writing at the branch" : "UPI app, card or bank app") + ". Save a screenshot with the date.";
    var owe = "Tell the company too. Cancelling autopay does not end a loan, policy or plan.";

    function done(state, verdict, sub, asks) {
      n.state = state;
      pts.forEach(function (p) { rows.push([p[0], "Looks wrong"]); });
      var html = pts.length ? "<h3>What looks wrong</h3><ul class=\"bd-l\"><li>" + pts.map(function (p) { return TB.esc(p[1]); }).join("</li><li>") + "</li></ul>" : "";
      if (asks) {
        var L = ["To: The Branch Manager or Customer Care, [name of bank or card company]", "Date: [date]", "", "Subject: Automatic payment of " + T.money(amt) + " on " + Q.words(dt), "",
          "On " + Q.words(dt) + ", " + T.money(amt) + " was taken by automatic payment to [name of company]. Reference number: [number].", ""];
        if (pts.length) L = L.concat(["My concern:"], pts.map(function (p, i) { return (i + 1) + ". " + p[1]; }), [""]);
        L = L.concat(["Please:"], asks.map(function (a) { return "- " + a; }), ["- give me a complaint number and a written answer.", "",
          "I have not written my full account or card number here.", "", "[Your name]"]);
        n.letter = L.join("\n");
        html += '<h3>A letter to edit</h3><p>Fill the blanks, and keep only what is true.</p><textarea id="bd-draft" class="bd-m" readonly aria-label="A letter to edit">' + TB.esc(n.letter) +
          '</textarea><p><button type="button" class="btn ghost small" data-copy-from="bd-draft">Copy</button></p>';
        steps.push("Send the letter and note the complaint number. " + link("bank-complaint-escalation", "No answer? See when to go to the RBI Ombudsman") + ".");
      }
      return {
        verdict: verdict, sub: sub, rows: rows, notes: notes, hint: hint, html: html,
        next: '<p><b>What to do</b></p><ul class="bd-l"><li>' + steps.join("</li><li>") + "</li></ul>",
        n: n, text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows)
      };
    }
    var proof = "send me a copy of the record that shows I agreed to this autopay, and when;", refund = "return the money if it was taken without my authority;";

    if (set === "no") {
      add("never", "You never set it up", "I did not set up this automatic payment or agree to it.");
      steps.push("Tell your bank today, on the number printed on your card or in its own app. Ask it to block further payments.", fraud);
      return done("fraud", "Treat it as an <em>unauthorised payment</em>", "An autopay can start only after you approve it with an extra check, such as an OTP or PIN. Tell the bank now.",
        ["stop this autopay at once;", proof, refund]);
    }
    if (nach) {
      if (set === "bank") {
        add("cancelled", "You had cancelled it", "I had cancelled this mandate with the bank on [date], before the money was taken.");
        rows.push(["Bank should settle it by", Q.words(Q.iso(Q.day(dt) + 1))]);
        steps.push("Find your proof of cancelling: a screenshot, email or stamped copy.", link("failed-transaction-compensation-calculator", "Work out the money due for delay") + ". Choose the auto-debit line.");
        return done("breach", "Your bank is <em>responsible</em> for this debit", "You cancelled with the bank, so it has to settle this by the next day. After that, " + T.money(K.perDay) + " is due for each day of delay.",
          ["return " + T.money(amt) + ";", "pay the compensation due for each day of delay beyond the next day;", "confirm that the mandate is cancelled;"]);
      }
      steps.push(stop, owe);
      notes.push("The OTP limit and the day-before warning on this page are RBI’s rules for cards, UPI and wallets. We have not found an RBI rule on advance warning for bank account mandates.");
      if (set === "co") hint = "You told only the company. Cancel it with your bank too, and keep proof.";
      return done("ask", "The card and UPI rules <em>do not cover this one</em>", "It is set up on your bank account. Ask the bank for a copy of what you agreed to, and check the amount and dates against it.",
        [proof, "tell me the most that can be taken and the last date;", set === "skip" ? "tell me why this payment went after I asked to skip it;" : "tell me how to cancel it;"]);
    }
    if (Q.before(dt, K.from)) return no("Enter a date from " + Q.words(K.from) + ". The limits before that are not on this page.");

    var top = (kind === "ins" || kind === "mf" || kind === "cc") && !Q.before(dt, K.highFrom) ? K.high : K.limit, tag = kind === "tag" && !Q.before(dt, K.tagFrom);
    n.limit = top;
    if (!tag && !v.note) return no("Choose whether you were warned before the payment.");
    rows.push(["No OTP needed up to", T.money(top)]);
    rows.push(["Warning before the payment", tag ? "Not needed for this" : "At least " + K.hours + " hours before"]);
    var otp = v.otp === "yes", old = Q.before(dt, K.now), warned = v.note === "ok" || v.note === "late", auth = false;
    if (set === "bank" || set === "skip") {
      if (old && warned && set === "bank") notes.push("You had cancelled, but a warning had gone out. The rules before " + Q.words(K.now) + " let that one payment go if the warning was sent before you cancelled. Check which came first.");
      else {
        auth = true;
        add(set === "bank" ? "cancelled" : "skipped", set === "bank" ? "You had cancelled it" : "You had opted out", set === "bank" ? "I had cancelled this autopay on [date], before the money was taken." : "I had opted out of this payment on [date], before the money was taken.");
      }
    }
    if (amt > top && !otp) { auth = true; add("limit", "Above the limit, no OTP", "The amount is above " + T.money(top) + ", so it needed my approval by OTP, PIN or a similar check. I gave none."); }
    if (v.first === "yes" && !otp) { auth = true; add("first", "First payment, no OTP", "It was the first payment under this autopay, which needs my approval by OTP, PIN or a similar check. I gave none."); }
    if (v.end && Q.valid(v.end) && Q.before(v.end, dt)) { auth = true; add("ended", "After the last date", "The autopay was to end on " + Q.words(v.end) + ", but the money was taken after that."); }
    if (v.max > 0 && amt > v.max) { auth = true; add("max", "More than you allowed", "I had set " + T.money(v.max) + " as the most for one payment. " + T.money(amt - v.max) + " more was taken."); }
    if (!tag) {
      if (v.note === "none") add("notice", "No warning", "I was not told about it at least " + K.hours + " hours before.");
      if (v.note === "late") add("notice", "Warning came late", "I was told less than " + K.hours + " hours before.");
      if (v.note === "ns") notes.push("Look in your SMS, email and app messages for the day before. No warning at least " + K.hours + " hours before is a point to raise.");
      if (warned && v.said > 0 && v.said !== amt) add("amount", "Amount did not match", "The message before the payment said " + T.money(v.said) + ", but " + T.money(amt) + " was taken.");
    }
    if (v.fee > 0) add("fee", "Fee for autopay", "I was charged " + T.money(v.fee) + " for using autopay. No fee is allowed for this.");
    if (set === "co") hint = "You told only the company. Cancel it with your bank, card or UPI app too, and keep proof.";
    if (set !== "bank") steps.push(stop, owe);
    if (auth) steps.unshift("Tell your bank today that you did not authorise this payment. " + fraud);

    if (pts.length) {
      notes.push(auth ? "How much comes back depends on RBI’s rules for unauthorised payments and on how soon you report." : "RBI’s autopay rules do not promise a refund or a fixed sum for this. The bank should still explain it.");
      return done("breach", "<em>" + pts.length + (pts.length === 1 ? " thing" : " things") + "</em> here " + (pts.length === 1 ? "looks" : "look") + " wrong", "Raise " + (pts.length === 1 ? "it" : "them") + " with your bank or card company in writing.",
        (set === "yes" || set === "co" ? ["stop this autopay;"] : ["confirm that this autopay is cancelled;"]).concat([proof], !tag ? ["send me the date and time of the message sent before the payment;"] : [],
          auth ? [refund] : [], v.fee > 0 ? ["return the fee of " + T.money(v.fee) + ";"] : []));
    }
    return done("fits", "Nothing here <em>looks against the rules</em>", otp ? "You approved it with an OTP or PIN." : "No OTP was needed for this amount. You can still cancel the autopay at any time.", null);
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
