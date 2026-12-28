/* Account on hold: who asked, the next step, and the dates in paragraph 68 of RBI's KYC directions (tools/debit_hold.py quotes them).
     explain by = hold + 7;  bank decides by = explanation + 7;  report to the police + 30 ends the wait, day 31 the hold comes off if the bank's check is clear
   These steps bind a bank from 1 July 2027, or sooner if it chose to. No account number is asked for: the letter leaves [blanks]. */
(function () {
  var TB = window.TB, T = TB.T, Q = TB.eq, K = T.data(), SLUG = "bank-debit-hold-helper";
  var plus = function (s, n) { return Q.iso(Q.day(s) + n); };
  var GO = {
    pol: ["Only the police or a court can <em>lift it</em>. Get the details first", "The bank must follow a valid order. Find out which police office asked, and why.", "the police or cyber crime office",
      ["Ask the bank in writing for the police office, the complaint or case number, the date and the law it used.", "Ask if the order names the whole account or only one amount.",
        "Write to that police office with your papers for the payment. Keep proof that they got it.", "Ask the bank how to raise a grievance about the hold in the cyber fraud system.",
        "See a lawyer soon. A magistrate or court can be asked to release the money. We have not confirmed any fixed time limit, so do not wait for one."]],
    it: ["Go to the <em>tax officer</em> who sent the notice", "The bank cannot lift this on its own. It is either for tax you owe, or to protect tax in a running case.", "the Income Tax Department",
      ["Ask the bank for a copy of the notice or order. It names the officer, the year and the amount.", "Log in to the e-filing portal. Look for a demand and for notices.",
        "Tax already paid, wrong, or under appeal? Send proof to the officer and ask for the notice to be withdrawn.", "Tax is due? Pay it, or ask for time. Then ask the officer to write to the bank.",
        "Joint account? The law treats the shares as equal unless someone proves otherwise. The other holder should write too."]],
    gst: ["Go to the <em>GST office</em> that made the order", "The bank cannot lift this on its own. The order must be in writing, and it ends after one year.", "the GST department",
      ["Ask the bank for a copy of the order, with its date and the officer’s name.", "Send that office your objection and papers. Ask it which rule and time limit apply.", "See your GST adviser or a lawyer soon."]],
    ed: ["Get a copy of the order and <em>see a lawyer</em> now", "This is about a money-laundering case. The bank cannot lift it.", "the Enforcement Directorate",
      ["Ask the bank for a copy of the order, its date and the office that made it.", "Take it to a lawyer at once, and ask about time limits.", "Get advice before you write an explanation."]],
    court: ["Get a copy of the <em>order</em>. Only that court or office can lift it", "The bank must follow it.", "a court or other authority",
      ["Ask the bank for the name of the court or office, the case number and the date.", "Not a party to the case, or not your debt? Tell a lawyer. You may have to tell the court so.", "Ask if the order covers the whole account or only one amount."]],
    kyc: ["Give your <em>KYC papers</em> at the branch", "This is the easiest kind. The bank itself can lift it.", "",
      ["Take your ID and address papers to the branch, or use the bank’s own app. Never use a link from a message.", "Ask for a receipt with the date.", "Ask if KYC is the only reason for the hold."]],
    dorm: ["Ask the bank to <em>restart</em> the account", "An account not used for more than two years is stopped. Restarting it is free.", "",
      ["Go to any branch with your ID and address papers.", "Ask in writing, and get a receipt.", "Ask if there is any other hold on the account."]],
    ns: ["First, ask the bank <em>why</em>, in writing", "Who can lift the hold depends on who asked for it. The letter below asks the right questions.", "",
      ["Send the letter below, by email or at the branch. Get a receipt.", "Ask for the nodal officer’s name if the branch does not know.", "When you have the answer, come back and pick it here."]]
  };

  function calc(v) {
    var n = { state: "", steps: "", reply: "", decide: "", wait: "", off: "", events: 0 }, w = Q.words, today = Q.today();
    var no = function (s) { return { empty: true, emptySub: s, n: n }; };
    var why = v.why || "", hd = v.hd || "", own = why === "bank", ed = own ? v.ed || "" : "", pd = own ? v.pd || "" : "";
    if (!why || (!own && !GO[why])) return no("Choose what the bank said.");
    var bad = [[hd, "the date the hold began"], [ed, "the date you gave your explanation"], [pd, "the date it was reported to the police"]].filter(function (x) { return x[0] && !Q.valid(x[0]); })[0];
    if (bad) return no("Check " + bad[1] + ".");
    if (hd && ((ed && Q.before(ed, hd)) || (pd && Q.before(pd, hd)))) return no("Check the dates: the hold must come first.");
    var rows = [], notes = [], ev = [], hint = "", verdict, sub, steps, who = "";
    if (hd) rows.push(["Hold began", w(hd)]);

    if (own) {
      var co = v.co || "bank", sop = v.sop || "ns";
      var must = !!hd && !Q.before(hd, K.start), rule = co !== "bank" ? "none" : must || sop === "yes" ? "on" : sop === "no" ? "off" : "maybe";
      n.steps = rule;
      var show = rule === "on" || rule === "maybe", late = function (d) { return !!d && Q.before(d, today); };
      if (show) {
        if (hd) n.reply = plus(hd, K.reply);
        if (ed) n.decide = plus(ed, K.decide);
        if (pd) { n.wait = plus(pd, K.police); n.off = plus(pd, K.police + 1); }
        if (n.reply) rows.push(["Explain by", w(n.reply)]);
        if (ed) rows.push(["You explained on", w(ed)], ["Bank should decide by", w(n.decide)]);
        if (pd) rows.push(["Reported to the police", w(pd)], ["Wait for a police or court order ends", w(n.wait)], ["Hold comes off, if the bank’s check is clear and no order came", w(n.off)]);
      }
      steps = [];
      if (pd) {
        n.state = show && !late(n.wait) ? "police" : "ask";
        verdict = n.state === "police" ? "The police have until <em>" + w(n.wait) + "</em> to send an order" : "Ask the bank in writing to <em>remove the hold</em>, or give its reason";
        sub = show ? "With no order by then, the bank must lift the hold on " + w(n.off) + ", if its own check of your account is clear. If not, the hold stays."
          : "The bank has told the police. Ask if any order came back.";
        steps.push("Ask the bank for the police station and the reference number.", "Give that police station your papers for the payment. Keep proof.", "Ask the bank if it needs more papers for its own check.");
      } else if (ed) {
        n.state = show && !late(n.decide) ? "wait" : "ask";
        verdict = n.state === "wait" ? "The bank should decide by <em>" + w(n.decide) + "</em>" : "Ask the bank for its <em>decision</em> in writing";
        sub = n.state === "wait" ? "It must lift the hold, or keep it and report to the police with reasons. It must tell you which." : show ? "Its seven days ended on " + w(n.decide) + "." : "You have explained. Now ask what it decided, and why.";
        steps.push("Keep the receipt for your explanation.", "If the hold stays, ask for the reason and the police reference.");
      } else {
        n.state = "reply";
        verdict = n.reply && !late(n.reply) ? "Explain the payment to the bank by <em>" + w(n.reply) + "</em>" : "Explain the payment to the bank <em>now</em>";
        sub = n.reply && late(n.reply) ? "The seven days ended on " + w(n.reply) + ". Send it today all the same." : "Say who paid you, for what, and attach proof. With no reply, the bank can keep the hold and tell the police.";
        steps.push("Read the bank’s message. It should say why, how the hold is removed, and which officer to contact.", "Send a short, true explanation with papers. Get a receipt with the date.");
      }
      steps.push("Not solved? Complain to the bank’s nodal officer." + (show ? " The bank must answer in " + K.complaint + " days." : "") + " After that you can go to the RBI Ombudsman, free.");
      if (rule === "maybe") hint = "These dates come from RBI’s new steps. A bank must follow them from " + w(K.start) + ", or sooner if it chooses. Ask your bank if it already does.";
      if (rule === "off") hint = "RBI’s new steps, with fixed dates, must start by " + w(K.start) + ". Until then ask the bank for its own time limit in writing.";
      if (rule === "none") hint = "We did not find fixed dates for a hold in the RBI rules we read for this kind of company. Ask for its time limit in writing.";
      if (show && !hd && !ed && !pd) notes.push("Add the date the hold began to see your dates.");
      var evt = function (iso, name) { if (iso && !Q.before(iso, today)) ev.push({ iso: iso, slug: SLUG, name: name, line: "Go to the branch or use the number on your card. Keep a receipt." }); };
      if (n.state === "reply") evt(n.reply, "Explain the payment to the bank");
      if (n.state === "wait") evt(n.decide, "Bank should decide on the hold");
      if (n.state === "police") evt(n.off, "Ask the bank if the hold is off");
    } else {
      var g = GO[why];
      n.state = why; verdict = g[0]; sub = g[1]; who = g[2]; steps = g[3].slice();
      if (why === "it") hint = "Not sure the notice is real? Check it on the e-filing portal yourself. Do not use a link from a message.";
    }
    if (v.scope === "all" && own) notes.push("RBI’s steps say a bank should avoid holding a whole account without real reason. You can ask if only the doubtful amount can be held.");
    n.events = ev.length;

    var L = ["To: The Branch Manager, [name of bank and branch]", "Date: [date]", "", "Subject: Hold on my account", "", "Dear Sir or Madam,", "",
      (v.scope === "amt" ? "An amount in my account has been on hold" : v.scope === "all" ? "My account has been on hold" : "My account, or some money in it, has been on hold") + " since " + (hd ? w(hd) : "[date]") + "." +
        (own ? " I was told this is because of the bank’s own check." : who ? " I was told this was asked for by " + who + "." : why === "kyc" ? " I was told my KYC is pending." : why === "dorm" ? " I was told the account was not used for long." : " I have not been told why."), ""];
    if (own) L.push(ed ? "I gave my explanation on " + w(ed) + "." : "About the payment of [amount] on [date]: it came from [who], for [what it was for]. I attach [papers].", "");
    if (why === "kyc" || why === "dorm") L.push("I attach my ID and address papers: [list].", "");
    var asks = ["the reason for the hold, and whether it covers the whole account or only an amount"];
    if (own) asks.push("your decision on my explanation, and the date of it", "if you have reported this to the police: the police station, the reference number and the date", "whether you follow the steps on debit holds in RBI’s Know Your Customer directions, and from which date");
    else if (why === "kyc" || why === "dorm") asks.push("whether this is the only reason for the hold", "the date by which it will be removed");
    else asks.push("who asked for it: the office, the officer, the reference number, the date and the law used", "a copy of the notice or order, or the reason you cannot give it");
    asks.push("what I must do to have it removed", "whether money can still come in, and what happens to my EMIs and standing instructions", "the name and contact details of your nodal officer");
    L.push("Please tell me in writing:");
    asks.forEach(function (a, i) { L.push("(" + "abcdefgh".charAt(i) + ") " + a + (i === asks.length - 1 ? "." : ";")); });
    L.push("", "Please give me a dated receipt for this letter. I have not written the account number here. I will give it at the branch.", "", "Yours faithfully,", "[Your name]");
    n.letter = L.join("\n");

    return {
      verdict: verdict, sub: sub, rows: rows, hint: hint, notes: notes,
      html: (ev.length ? "<p>" + ev.map(function (e) {
        return '<button type="button" class="btn ghost small" data-ics-one="' + TB.esc(JSON.stringify(e)) + '" data-file="bank-hold-' + e.iso + '.ics">Add ' + w(e.iso) + " to my calendar</button>";
      }).join(" ") + "</p>" : "") + "<h3>A letter to edit</h3><p>Your own words to the bank. Fill the blanks, and keep only what is true.</p>" +
        '<div class="dh-s" id="dh-msg">' + TB.esc(n.letter) + '</div><p><button type="button" class="btn ghost small" data-copy-from="dh-msg">Copy the letter</button></p>',
      next: '<p><b>What to do</b></p><ul class="dh-l"><li>' + steps.join("</li><li>") + "</li></ul>",
      n: n, text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
