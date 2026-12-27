/* Online fraud: who bears the loss under the RBI directions (tools/fraud_refund.py quotes the paragraphs).
   A transaction before RULE_NEW is under paragraphs 64 to 76 of the 2025 directions (working days from the bank's message);
   from RULE_NEW it is under paragraphs 76A to 76V (calendar days from the transaction, and a small-loss payment).
   Counts leave out the first day. The bank, not this page, decides which kind of case it is. */
(function () {
  var T = TB.T, Q = TB.eq, K = T.data(), SLUG = "online-fraud-money-back-checker";
  var days = function (n) { return n + (n === 1 ? " day" : " days"); };
  var plus = function (s, n) { return Q.iso(Q.day(s) + n); };
  // Bank working day: not a Sunday, nor the second or fourth Saturday. Local holidays are the visitor's to add.
  function work(n) {
    var w = (((n + 4) % 7) + 7) % 7, d = new Date(n * 864e5).getUTCDate(), k = Math.ceil(d / 7);
    return w !== 0 && !(w === 6 && (k === 2 || k === 4));
  }
  function workDays(a, b) { var n = 0, i = Q.day(a) + 1, e = Q.day(b); for (; i <= e; i++) if (work(i)) n++; return n; }
  function plusWork(a, k) { var i = Q.day(a); while (k > 0) { i++; if (work(i)) k--; } return Q.iso(i); }

  var HOW = {
    none: "I did not make or approve this payment, and I did not share any code, PIN or password.",
    cred: "The payment was made by someone else, after my details were taken from me by deception.",
    duress: "I approved this payment under threat and pressure from the person who cheated me.",
    paid: "I was deceived into making this payment.",
    bank: "I believe a failure on the bank’s side led to this loss: [say what happened]."
  };
  var CH = { upi: "UPI", card: "debit or credit card", net: "net banking or mobile banking", atm: "cash machine (ATM)", oth: "[how it was paid]" };

  function calc(v) {
    var none = { rule: "", state: "", back: null, comp: null, win: "", reply: "" };
    var no = function (s) { return { empty: true, emptySub: s, n: none }; };
    var td = v.td || "", ad = v.ad || "", rd = v.rd || "", cd = v.cd || "", today = Q.today();
    if ([td, ad, rd, cd].some(function (s) { return s && !Q.valid(s); })) return no("Check the dates.");
    if (!td) return no("Enter the date the money was taken.");
    var amt = v.amt || 0, aft = v.aft || 0, rec = v.rec || 0;
    if (!(amt > 0)) return no("Enter the amount that was taken.");
    if (aft < 0 || rec < 0 || rec > amt + aft) return no("Check the amounts: more has come back than was taken.");
    if (ad && Q.before(ad, td)) return no("Check the dates: the bank’s message can’t come before the money was taken.");
    if ((rd && Q.before(rd, td)) || (cd && Q.before(cd, td))) return no("Check the dates: a report can’t come before the money was taken.");
    if (aft && !rd) return no("Enter the date you told the bank, or clear the amount taken after that.");

    var how = v.how || "none", nw = !Q.before(td, K.newFrom), notes = [], rows = [], ev = [], hint = "";
    var from = Q.before(today, td) ? td : today, told = rd || from, cyber = cd || from;
    var got = Math.min(rec, amt), net = amt - got, aftNet = aft - (rec - got), card = v.acct === "c1" || v.acct === "c2";
    var state, yours = null, back = null, comp = null, compNow = false, win = "", why = "", used, compWhy = "";

    if (nw) {
      win = plus(td, K.report);
      var both = !Q.before(win, told) && !Q.before(win, cyber);
      if (v.who === "co") compWhy = "It is only for individuals and sole proprietors.";
      else if (v.prev === "yes") compWhy = "It is paid once in a lifetime, and you have had it.";
      else if (Q.before(K.compEnd, td)) compWhy = "It covers fraud up to one year from " + Q.words(K.newFrom) + ".";
      else if (amt > K.compLoss) compWhy = "It is only for a loss of up to " + T.money(K.compLoss) + ".";
      else if (!both) compWhy = "Both reports, to the bank and to the cybercrime helpline or portal, had to be made by " + Q.words(win) + ".";
      else { comp = Math.min(Math.round(net * K.compPct / 100), K.compMax); compNow = !!(rd && cd); }
    } else win = plusWork(ad || td, K.oldFree);

    if (how === "bank") { state = "zero"; why = "When the bank is at fault, you bear nothing, whether or not you reported it."; }
    else if (how === "none") {
      if (nw) {
        if (Q.before(win, told)) { state = "policy"; why = "You told the bank after " + days(K.report) + ". Your share then depends on the bank’s own policy."; }
        else { state = "zero"; why = "If neither you nor the bank was at fault, and you tell the bank within " + days(K.report) + ", you bear nothing."; }
      } else {
        used = workDays(ad || td, told) - (v.hol || 0);
        if (used < 0) used = 0;
        rows.push(["Working days taken to tell the bank", String(used)]);
        var cap = K.caps[v.acct] || K.caps.sb;
        if (used <= K.oldFree) { state = "zero"; why = "If neither you nor the bank was at fault, and you tell the bank within " + K.oldFree + " working days, you bear nothing."; }
        else if (used <= K.oldCap) { state = "capped"; yours = Math.min(net, cap); why = "You took " + used + " working days. Your share of each payment is limited to " + T.money(cap) + " for this kind of account."; }
        else { state = "policy"; why = "You took more than " + K.oldCap + " working days. Your share then depends on the bank’s own policy."; }
        if (!ad) notes.push("The days count from the bank’s message about the payment. You left that blank, so this counts from the payment itself.");
        notes.push("Working days here leave out Sundays and the second and fourth Saturdays. Your home branch’s other holidays also do not count, so add them if any fell in between.");
      }
    } else if (how === "paid" || (how === "duress" && !nw)) {
      state = "unclear";
      why = nw ? "The rule covers payments made by others with your details, or approved under pressure. A payment you made yourself, believing a lie, may fall outside it."
        : "The rule for this date is about payments you did not authorise. The bank may say this one was yours.";
    } else {
      state = "yours";
      why = "When the loss comes from sharing a code or not taking care, it is yours until you tell the bank. The bank must prove this.";
      if (comp) why += " But the rule from 2027 can pay back part of a small loss, once in your life.";
    }
    if (state === "zero") { yours = 0; back = net + aftNet; }
    else if (state === "capped") back = net - yours + aftNet;
    else if (state === "yours") { yours = net; back = aftNet; if (comp) { back += comp; yours -= comp; } }

    var verdict, sub;
    if (state === "zero") verdict = "The bank should return <em>" + T.money(back) + "</em>";
    else if (state === "capped") verdict = back > 0 ? "You may get back <em>" + T.money(back) + "</em>" : "The loss is <em>likely yours</em>";
    else if (state === "yours") verdict = comp ? "You may get up to <em>" + T.money(back) + "</em>" : back > 0 ? "The bank should return <em>" + T.money(back) + "</em>" : "The loss is <em>likely yours</em>";
    else if (state === "policy") verdict = "It depends on <em>your bank’s policy</em>";
    else verdict = "<em>Not clear</em> under the rule";
    sub = why;

    rows.unshift(["RBI rule used", nw ? "Payments on or after " + Q.words(K.newFrom) : "Payments before " + Q.words(K.newFrom)], ["Money taken", T.money(amt + aft)]);
    if (rec) rows.push(["Already back with you", T.money(rec)]);
    if (aft) rows.push(["Taken after you told the bank", T.money(aft) + ". The bank bears this"]);
    if (yours !== null) rows.push(["Loss that may stay with you", T.money(yours)]);
    if (nw && how !== "bank") {
      rows.push(["Small-loss payment", comp ? T.money(comp) + (how === "cred" || how === "duress" ? "" : how === "paid" ? ", only if the bank accepts it under this rule" : ", only if the bank treats it as your carelessness") : "Not on these facts"]);
      if (!comp) notes.push("Small-loss payment: " + (compWhy || "nothing is left to pay for."));
      if (comp && !compNow) hint = "To keep this open, tell the bank and also call 1930 or use the portal. Do both by " + Q.words(win) + ", and today if you can.";
      if (comp && (how === "cred" || how === "duress")) notes.push("The bank must first accept that the loss is genuine. You then fill in its form for the payment, which can be claimed once in a lifetime.");
    }
    if (how === "none" && !hint) notes.push("This assumes the bank agrees you were not careless. If it says you were, ask for its proof in writing: the burden is on the bank.");
    if (state === "capped") notes.push("The limit is for each payment. If there were several, check them one at a time.");
    if (state === "unclear") notes.push("Report it all the same, right away. Quick reports are how money gets stopped on the way, and the bank can choose to bear a loss.");
    if (nw && card) rows.push(["Card: temporary credit", rd ? "By " + Q.words(plus(rd, K.cardCredit)) : "Within " + days(K.cardCredit) + " of telling the bank"]);
    if (!nw && how !== "cred" && how !== "duress" && how !== "paid") rows.push(["Temporary credit by the bank", rd ? "By about " + Q.words(plusWork(rd, K.oldCredit)) : "Within " + K.oldCredit + " working days of telling it"]);

    var lim = nw ? (v.abroad === "yes" ? K.replyAbroad : K.reply) : K.oldReply, reply = rd ? plus(rd, lim) : "", omb = rd ? plus(reply, K.ombud) : "";
    rows.push(["Bank’s final answer", rd ? "By " + Q.words(reply) + " (" + lim + " days)" : "Within " + lim + " days of your complaint"]);
    if (rd) rows.push(["No answer? RBI Ombudsman", "From " + Q.words(plus(reply, 1)) + " to " + Q.words(omb)]);
    var evt = function (iso, name, line) { if (!Q.before(iso, today)) ev.push({ iso: iso, slug: SLUG, name: name, line: line }); };
    if (!rd || (nw && !cd)) evt(win, "Last day to report the fraud", "Bank, helpline 1930 and the cybercrime portal. Do it today if you can.");
    if (rd) { evt(reply, "Bank’s answer on the fraud complaint is due", "No answer, or not happy with it? You can go to the RBI Ombudsman."); }

    var steps = [];
    if (!rd) steps.push("Tell your bank now, on the number printed on your card or in its own app. Note the complaint number, date and time.");
    if (!cd) steps.push("Call 1930 or file at cybercrime.gov.in now. Save the complaint number.");
    steps.push("Save screenshots, messages, numbers and the bank’s alert. Do not delete the chat.", "Copy the draft and send it to the bank in writing.");
    if (rd) steps.push("No answer by " + Q.words(reply) + ", or not happy with it? Complain to the RBI Ombudsman at cms.rbi.org.in.");

    var L = ["To: The Branch Manager, [name of bank and branch]", "Date: [date]", "",
      "Subject: Fraudulent electronic payment on " + Q.words(td), "", "Dear Sir or Madam,", "",
      "1. On " + Q.words(td) + ", " + T.money(amt + aft) + " was taken from me by " + (CH[v.ch] || CH.oth) + ". " + HOW[how],
      "2. " + (rd ? "I told the bank on " + Q.words(rd) + ". Bank complaint number: [number]." : "I am telling the bank by this letter. Please give me a complaint number with the date and time."),
      "3. " + (cd ? "I reported it to the cybercrime helpline or portal on " + Q.words(cd) + ". Complaint number: [number]." : "Cybercrime helpline or portal complaint number: [number, once you have filed]."),
      "", "Please:", "(a) block further payments of this kind and try to stop or recover the money;",
      "(b) tell me how you have classified this case under the Reserve Bank of India’s directions on electronic payments, with your reasons and proof;",
      "(c) return the money, or the part that is due to me under those directions" + (comp ? ", and send me the form for the small-value fraud payment if it applies" : "") + ";",
      "(d) send me your final answer within " + lim + " days of my complaint.", ""];
    if (rec) L.push(T.money(rec) + " has already come back to me.", "");
    L.push("I have not written my full account or card number here. I will never share an OTP, PIN or password.", "", "Yours faithfully,", "[Your name]");
    var draft = L.join("\n");

    return {
      verdict: verdict, sub: sub, rows: rows, hint: hint, notes: notes,
      html: (ev.length ? "<p>" + ev.map(function (e) {
        return '<button type="button" class="btn ghost small" data-ics-one="' + TB.esc(JSON.stringify(e)) + '" data-file="fraud-' + e.iso + '.ics">Add ' + Q.words(e.iso) + " to my calendar</button>";
      }).join(" ") + "</p>" : "") + "<h3>A draft complaint to edit</h3><p>Your own letter to the bank. Fill the blanks, and keep only what is true.</p>" + '<div class="fr-s" id="fr-msg">' + TB.esc(draft) + '</div><p><button type="button" class="btn ghost small" data-copy-from="fr-msg">Copy the draft</button></p>',
      next: '<p><b>What to do</b></p><ul class="fr-l"><li>' + steps.join("</li><li>") + "</li></ul>",
      n: { rule: nw ? "new" : "old", state: state, back: back, yours: yours, comp: comp, win: win, used: used === undefined ? null : used, reply: reply, omb: omb, events: ev.length },
      text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
