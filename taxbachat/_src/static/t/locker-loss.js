/* Bank locker loss: liability under RBI's 2025 directions (tools/locker_loss.py quotes the paragraphs).
     theft, fire, building collapse, staff fraud: times x yearly rent (paragraph 258)
     natural calamity or only the customer's fault: not liable (257);  bank's other negligence: its own policy (256)
   No locker number or name is asked for: the letter leaves [blanks]. */
(function () {
  var TB = window.TB, T = TB.T, Q = TB.eq, K = T.data() || {}, SLUG = "bank-locker-loss-compensation";
  var PAY = { theft: "a theft, burglary or robbery at the bank", fire: "a fire at the bank", fall: "the collapse of the bank’s building", staff: "fraud by bank staff" };
  var OTHER = { unk: "a cause that I do not know. Things are missing from it", leak: "a water leak, damp or insects at the bank", nat: "a natural event: [flood, earthquake, lightning or storm]" };

  function calc(v) {
    var n = { state: "", amt: null, gap: null };
    var no = function (s) { return { empty: true, emptySub: s, n: n }; };
    var rent = v.rent || 0, val = v.val || 0, why = v.why || "theft", dt = v.dt || "", rows = [], notes = [], steps = [], hint = "";
    if (dt && !Q.valid(dt)) return no("Check the date.");
    if (dt && Q.before(Q.today(), dt)) return no("Check the date: it is in the future.");
    if (!(rent > 0)) return no("Enter the yearly rent of your locker.");
    var amt = rent * K.times, state = v.run === "pvt" ? "pvt" : dt && Q.before(dt, K.start) ? "old" : PAY[why] ? "pay" : why === "unk" ? "unk" : why === "leak" ? "policy" : "none";
    var gap = state === "pay" && val ? Math.max(0, val - amt) : null, verdict, sub;
    n = { state: state, amt: state === "pay" || state === "unk" ? amt : null, gap: gap };

    rows.push(["Yearly rent", T.money(rent)]);
    if (state === "pay" || state === "unk") rows.push([K.times + " times the yearly rent", T.money(amt)]);
    if (val) rows.push(["Value you typed", T.money(val)]);
    if (gap !== null) rows.push(["Loss above the rule’s amount", T.money(gap)]);

    if (state === "pay") {
      verdict = "The bank’s liability is <em>" + T.money(amt) + "</em>";
      sub = "RBI’s rule sets it at " + K.times + " times the yearly rent, whatever was inside.";
      if (gap) notes.push(T.money(gap) + " of your loss is above this amount. If you have insurance for jewellery or valuables, tell that insurer too.");
      else if (val && val < amt) notes.push("Your loss is less than this amount. The rule does not say what happens then. The bank may offer only the value you can show.");
      if (why === "theft" || why === "fire" || why === "fall") notes.push("The rule expects the bank to stop such events. If the bank says it was not careless, point to paragraph 258 and ask for its reasons in writing.");
      if (why === "staff") notes.push("The bank may want its own inquiry or the police to confirm the fraud first.");
    } else if (state === "unk") {
      verdict = "It could be <em>" + T.money(amt) + "</em>, if theft or staff fraud is shown";
      sub = "The amount is fixed only when the loss is traced to one of the causes in the rule.";
      hint = "Ask the bank today, in writing, to keep the camera recording and to show you the record of each time the locker was opened.";
    } else if (state === "policy") {
      verdict = "It depends on <em>the bank’s own policy</em>";
      sub = "RBI’s rule sets no amount for this. The bank must have a policy for loss caused by its own carelessness.";
      notes.push("The rule says the locker room must be safe from rain and flood water. Ask what the bank did about it.");
    } else if (state === "none") {
      verdict = "The bank is <em>not liable</em> under this rule";
      sub = why === "me" ? "It does not cover a loss that is only the customer’s fault." : "It does not cover natural events such as a flood, earthquake, lightning or storm.";
      if (why === "nat") notes.push("The bank must still take proper care of its lockers and building. If it ignored a known risk, say so in your letter. The rule sets no amount for that.");
      else notes.push("If the bank also did something wrong, it was not only your fault. Say what it did, in writing.");
    } else if (state === "old") {
      verdict = "This rule <em>may not apply</em>";
      sub = "It runs from " + Q.words(K.start) + ". We have not checked the rule for an earlier loss.";
    } else {
      verdict = "RBI’s locker rule <em>does not cover this</em>";
      sub = "It is for lockers run by banks. A private company’s own agreement decides.";
    }

    if (v.pol !== "yes" && why !== "me") steps.push("Tell the police and keep a copy of the complaint.");
    if (state === "pvt") steps.push("Read your agreement for what the company pays, and for how to complain.");
    else {
      steps.push("Tell the branch in writing and get a stamped copy or a complaint number.");
      steps.push("List what is missing or damaged, with bills, photos or valuation papers.");
      if (state !== "old") steps.push('No good answer in ' + K.wait + ' days? <a href="' + TB.base + 'bank-complaint-escalation/">See if you can go to the RBI Ombudsman</a>.');
    }

    var html = "", draft = "";
    if (state !== "pvt" && state !== "old" && why !== "me") {
      var asks = [];
      if (state === "pay") asks.push("pay me " + T.money(amt) + ", which is " + K.times + " times the yearly rent of " + T.money(rent) + ", under paragraph [258] of the Reserve Bank of India’s Responsible Business Conduct Directions, 2025");
      if (state === "unk") asks.push("find out how the loss happened. If it was theft or staff fraud, pay me " + T.money(amt) + ", which is " + K.times + " times the yearly rent of " + T.money(rent));
      if (state === "policy") asks.push("send me your policy on loss or damage in lockers caused by the bank’s negligence, and tell me what you will pay under it");
      if (why === "nat") asks.push("tell me what care the bank took to protect the locker room, and what help you can give");
      asks.push("keep the camera recordings and the locker register safe until this is settled", "give me a copy of the record of each time my locker was opened", "send me your decision, with reasons, in writing by [date]");
      draft = ["To: The Branch Manager, [name of bank and branch]", "Date: [date]", "", "Subject: Loss from my locker number [locker number]", "", "Dear Sir or Madam,", "",
        "1. I rent the above locker at your branch. " + (dt ? "On " + Q.words(dt) : "On [date]") + ", I [found out / was told] that its contents were lost or damaged.",
        "2. As far as I know, this was because of " + (PAY[why] || OTHER[why]) + ".",
        "3. " + (v.pol === "yes" ? "I have told the police. Complaint or FIR number: [number]." : "Police complaint or FIR number: [number, once you have it]."),
        "4. A list of what was lost or damaged is attached" + (val ? ". I value it at about " + T.money(val) : "") + ".",
        "", "Please:"].concat(asks.map(function (a, i) { return "(" + "abcdef".charAt(i) + ") " + a + (i === asks.length - 1 ? "." : ";"); }), ["", "Yours faithfully,", "[Your name]", "[Phone number]"]).join("\n");
      html = "<h3>A draft letter to the bank</h3><p>Copy it, fill the blanks, and keep only what is true." + (state === "pay" ? " Paragraph 258 is for commercial and small finance banks. Other banks have the same rule under another number. See the sources on this page." : "") +
        '</p><textarea id="ll-draft" class="ll-m" readonly aria-label="A draft letter to the bank">' + TB.esc(draft) + '</textarea><p><button type="button" class="btn ghost small" data-copy-from="ll-draft">Copy</button></p>';
    }
    n.draft = draft;
    return {
      verdict: verdict, sub: sub, rows: rows, hint: hint, notes: notes, html: html,
      next: '<p><b>What to do</b></p><ul class="ll-l"><li>' + steps.join("</li><li>") + "</li></ul>",
      n: n, text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
