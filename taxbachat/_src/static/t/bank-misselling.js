/* Was a product mis-sold by a bank or lender? (tools/bank_misselling.py quotes the RBI paragraphs.)
   The sale date picks the rule. From K.newFrom: five kinds of mis-selling, full refund if established, and a complaint
   within the product regulator's time, or K.days from the day after the signed copy came where there is none. */
(function () {
  var TB = window.TB, T = TB.T, Q = TB.eq, K = T.data() || {}, SLUG = "bank-mis-selling-refund";
  var plus = function (s, n) { return Q.iso(Q.day(s) + n); };
  var PROD = { ins: "an insurance policy", mf: "a mutual fund", pen: "a pension product", card: "a credit card", own: "[name of the product]" };
  var REG = { ins: "insurance", mf: "mutual funds", pen: "pensions" };

  function calc(v) {
    var n = { rule: "", state: "", grounds: 0, last: "", refund: null, events: 0 };
    var no = function (s) { return { empty: true, emptySub: s, n: n }; };
    var sd = v.sd || "", rd = v.rd || "", cd = v.cd || "", paid = v.paid || 0, loss = v.loss || 0, reg = Math.round(v.reg || 0), today = Q.today();
    if ([sd, rd, cd].some(function (s) { return s && !Q.valid(s); })) return no("Check the dates.");
    if (!(paid > 0)) return no("Enter how much you have paid for it.");
    if (!sd) return no("Enter the date it was sold.");
    if (rd && Q.before(rd, sd)) return no("Check the dates: the signed copy can’t come before the sale.");
    if (cd && Q.before(cd, sd)) return no("Check the dates: the complaint can’t come before the sale.");

    var prod = PROD[v.prod] ? v.prod : "ins", co = v.co || "bank", nw = !Q.before(sd, K.newFrom), who = co === "bank" ? "bank" : "lender";
    var g = [], notes = [], rows = [], ev = [];
    n.rule = nw ? "new" : "old";
    if (co === "dir") {
      n.state = "dir";
      return {
        verdict: "This RBI rule <em>does not cover</em> that seller", sub: "It binds banks and lenders, and the agents who sell for them. Complain to the company whose product it is, and then to its regulator.",
        rows: [["Amount paid", T.money(paid)]], notes: ["If the agent sat in a bank branch or came through your bank or lender, choose that bank or lender instead."],
        next: '<p><b>What to do</b></p><ul class="ms-l"><li>Look for a “free look” or cancellation time in your papers, and use it if it is still open.</li><li>Write to the company that issued the product and ask for a complaint number.</li></ul>',
        n: n, text: "This RBI rule does not cover that seller.", csv: [["Item", "Value"], ["Amount paid", paid]]
      };
    }

    if (v.tie === "must") g.push(["You had to buy it", "I was told I had to buy this, or I would not get [the loan, account or locker]. I had no free choice."]);
    if (v.con === "no") g.push(["You did not agree", "I never agreed to buy this."]);
    if (v.con === "hid") g.push(["You were not told it was in the papers", "It was among the papers I signed. No one told me, and I did not clearly agree to it."]);
    if (v.info === "yes") g.push(["Facts were hidden or wrong", "I was not told, or was told wrongly: [what was said, and what is true]."]);
    if (v.fit === "no") g.push(["It did not suit you", "It did not suit my age, income or needs, because [reason]."]);
    if (v.loan === "yes") g.push(["Price added to the loan without asking", "Its price was added to my loan without my clear consent."]);
    n.grounds = g.length;
    if (v.tie === "pick") notes.push("A lender may ask for cover that protects the loan, if you are free to pick the company. So this alone is not counted.");
    if (v.tie === "free") notes.push("A free extra is not compulsory bundling. If a charge for it shows up later, come back and change your answer.");

    var verdict, sub;
    rows.push(["Rule used", nw ? "Sales from " + Q.words(K.newFrom) : "Sales before " + Q.words(K.newFrom)]);
    g.forEach(function (x) { rows.push([x[0], nw ? "Fits the rule" : "Say this in your complaint"]); });
    rows.push(["Amount paid", T.money(paid)]);
    if (nw && g.length) {
      n.state = "fits"; n.refund = paid;
      verdict = "This <em>may be mis-selling</em>";
      sub = "If that is proved, the " + who + " must refund all you paid: " + T.money(paid) + ".";
      rows.push(["Refund if mis-selling is proved", T.money(paid)]);
      rows.push(["Other loss", (loss > 0 ? T.money(loss) + ". " : "") + "The " + who + "’s own policy decides"]);
    } else if (nw) {
      n.state = "none";
      verdict = "Your answers <em>do not show</em> mis-selling";
      sub = "None of the kinds named by RBI fits what you entered. You can still ask how to cancel, and what that would cost.";
    } else {
      n.state = "old";
      verdict = "The full-refund rule <em>may not cover</em> this sale";
      var oldBar = prod === "ins" && v.tie === "must";
      n.oldBar = oldBar;
      sub = "It starts with sales from " + Q.words(K.newFrom) + ". " + (oldBar ? "But older RBI directions also spoke against forcing insurance on customers, so you still have a ground to complain." : g.length ? "You can still complain and ask for your money back." : "Nothing you entered points to a wrong sale either.");
      if (oldBar) notes.push(co === "nbfc" ? "For finance companies, the older text barred forcing you to use one insurance company for something the loan paid for." : "The older texts barred forcing one insurance company on you. For most banks acting as an insurance agent, and for housing finance companies, they also barred tying insurance to another product.");
      if (Q.before(sd, K.textFrom)) notes.push("The older directions we read are dated " + Q.words(K.textFrom) + ". Your sale is earlier, under circulars we have not read.");
      if (rd && !Q.before(rd, K.newFrom)) notes.push("Your signed copy came after the new rule began, but the sale was before it. The rule does not say how such a case is treated. Ask the " + who + " to apply it.");
    }

    if (nw && g.length) {
      if (rd) {
        var days = reg > 0 ? reg : K.days;
        n.last = plus(rd, days);
        n.late = Q.before(n.last, cd || today);
        rows.push([reg > 0 ? "Last day, by the " + days + " days you entered" : REG[prod] ? "Complain by, to be safe" : "Last day to complain", Q.words(n.last)]);
        if (reg > 0) notes.push("This counts the " + days + " days from your signed copy. Your papers may count from another day, so check.");
        else if (REG[prod]) notes.push("The regulator for " + REG[prod] + " may have set its own time to complain, longer or shorter, and that one would count. We have not confirmed it. Read your papers. The date here uses RBI’s " + K.days + " days, which apply where no other time is set.");
        if (n.late) notes.push(cd ? "You complained after that date. The " + who + " may say it is late. Ask it to look at the facts anyway." : "That date has passed. Complain today all the same, and say why it took longer.");
        else if (!cd) ev.push({ iso: n.last, slug: SLUG, name: "Last day to complain about the sale", line: "Send the complaint to the " + who + " in writing and note its number. Do it earlier if you can." });
      } else {
        rows.push(["Date to complain by", "As soon as you can. The " + K.days + " days start when you get the signed copy"]);
        notes.push("You should have been given a signed copy. Ask for it in the same letter.");
      }
    }
    if (Q.before(today, sd)) notes.push("That sale date has not come yet. If you have not bought it, you can still say no.");
    n.events = ev.length;

    var steps = [];
    if (g.length) {
      steps.push("Check your papers for a “free look” or cancellation time. If it is still open, cancel in writing now.", "Collect proof: messages, the form you signed, the account entry, and the name of the person who sold it.");
      if (!cd) steps.push("Send the letter below to the " + who + ". Send a copy to the company whose product it is. Note the complaint number.");
      steps.push("No answer in " + K.wait + " days, or a poor one? You may be able to go to the RBI Ombudsman, free.");
    } else steps.push("Read the cancellation part of your papers before you decide.", "Think something was not explained? Ask the " + who + " for it in writing.");

    var draft = "";
    if (g.length) {
      var L = ["To: [Branch Manager or Grievance Officer, name of " + who + "]", "Date: [date]", "", "Subject: Product sold to me wrongly on " + Q.words(sd) + ": please cancel it and refund " + T.money(paid), "", "Dear Sir or Madam,", "",
        "On " + Q.words(sd) + ", [name of the person] of your " + who + " sold me " + PROD[prod] + ". I have paid " + T.money(paid) + " for it. My complaint is this:"];
      g.forEach(function (x, i) { L.push((i + 1) + ". " + x[1]); });
      L.push("", nw ? "I believe this is mis-selling under the Reserve Bank of India’s directions on the sale of financial products, in force from " + Q.words(K.newFrom) + "." :
        n.oldBar ? "I believe this goes against the Reserve Bank of India’s directions on selling insurance to customers." : "I believe this was not a fair sale.", "", "Please:",
        "- cancel the sale and refund the full " + T.money(paid) + ";");
      if (v.loan === "yes") L.push("- take the amount off my loan and correct the EMI and the interest;");
      if (loss > 0) L.push("- pay " + T.money(loss) + " for the other loss this caused me: [say what it was];");
      L.push("- send me " + (rd ? "" : "my signed copy of the terms, and ") + "the record of my consent to this product;", "- give me a complaint number and a written answer with reasons.", "", "Yours faithfully,", "[Your name]");
      draft = L.join("\n");
    }
    n.letter = draft;
    return {
      verdict: verdict, sub: sub, rows: rows, notes: notes,
      html: ev.map(function (e) {
        return '<p><button type="button" class="btn ghost small" data-ics-one="' + TB.esc(JSON.stringify(e)) + '" data-file="complain-by-' + e.iso + '.ics">Add ' + Q.words(e.iso) + " to my calendar</button></p>";
      }).join("") + (draft ? '<h3>A letter to edit</h3><p>Your own words. Fill the blanks and keep only what is true.</p><div class="ms-s" id="ms-msg">' + TB.esc(draft) +
        '</div><p><button type="button" class="btn ghost small" data-copy-from="ms-msg">Copy the letter</button></p>' : ""),
      next: '<p><b>What to do</b></p><ul class="ms-l"><li>' + steps.join("</li><li>") + "</li></ul>",
      n: n, text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
