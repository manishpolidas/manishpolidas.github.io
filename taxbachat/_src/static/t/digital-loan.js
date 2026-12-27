/* Loan taken through an app: cost of leaving in the cooling-off period, and warning signs (tools/digital_loan.py quotes RBI's paragraphs, RULE).
   Pay back = loan + loan x APR x days / year + the fee, if it was not already cut and the papers do not leave it out.
   cool state: open, last (the last day we can be sure of), over, dk (days not known and more than the one-day minimum gone), none (money not come). */
(function () {
  var TB = window.TB, T = TB.T, Q = TB.eq, D = T.data() || {}, SLUG = "digital-loan-app-checker";
  function pl(n, w) { return n + " " + w + (n === 1 ? "" : "s"); }

  function calc(v) {
    function stop(s) { return { empty: true, emptySub: s }; }
    var N = function (k) { return Math.max(0, +v[k] || 0); }, has = function (k) { return v[k] !== "" && v[k] != null; };
    var P = N("amt"), apr = N("apr"), fee = N("fee"), dd = v.dd || "", today = Q.today(), xd = v.xd || today, none = v.got === "none", money = T.money;
    if (!P) return stop("Enter the loan amount.");
    if (fee >= P) return stop("Enter a fee that is less than the loan.");
    if (!none) {
      if (!apr || apr > 1000) return stop("Enter the yearly cost (APR), such as 36.");
      if (!dd) return stop("Enter the day the money came.");
      if (!Q.valid(dd) || !Q.valid(xd)) return stop("Enter the dates again: one of them does not exist.");
      if (Q.before(today, dd)) return stop("Enter a day that is not in the future. If the money has not come, choose that under “Where did the money go?”.");
      if (Q.before(xd, dd)) return stop("Enter a pay-back day on or after the day the money came.");
    }
    var notes = [], rows = [], flags = [], days = none ? 0 : Math.round(Q.day(xd) - Q.day(dd)), known = has("cool") && N("cool") >= D.minDays, cool = known ? Math.floor(N("cool")) : D.minDays;
    var low = has("cool") && !known, st = none ? "none" : days < cool ? "open" : days === cool ? "last" : known ? "over" : "dk";
    var part = P * apr / 100 * days / D.year, day1 = P * apr / 100 / D.year, cut = v.cut !== "no", noFee = v.fk === "no" || v.kfs === true;
    var add = fee && !cut && !noFee ? fee : 0, pay = Math.round(P + part + add), cost = Math.round(part) + (noFee ? 0 : Math.round(fee));

    // warning signs: [name, what the rule says, words in the letter]
    function flag(a, b, c) { flags.push([a, b, c]); }
    if (v.name === "no") flag("No lender named", "The papers must show who the lender is", "The papers do not clearly name the bank or finance company that lent the money.");
    if (v.list === "no") flag("App not on RBI’s list", "Lenders must report their apps to RBI", "I could not find the app on the Reserve Bank’s list of digital lending apps.");
    if (v.got === "oth") flag("Money went to another account", "It must go to you, or straight to the place you are paying", "The loan money was sent to an account that is not mine: [account name].");
    if (v.pay === "oth") flag("Repay to the app or a person", "You repay the lender’s own account", "I was told to repay to an account that is not the lender’s: [name on the account].");
    if (v.ph === true) flag("Wants contacts, calls, photos or files", "A loan app must not use these", "The app asked for my contacts, call list, photos or files.");
    if (v.sep === true) flag("Separate fee to the app", "The lender pays the app, not you", "The app asked me for a separate fee of [amount].");
    if (v.kfs === true) flag("No Key Facts Statement", "You must get one before you agree", "I was not given a Key Facts Statement.");
    else if (fee && v.fk === "no") flag("Fee not in the Key Facts Statement", "It must be shown there from the start", "The processing fee of " + money(fee) + " was not shown in the Key Facts Statement.");
    if (v.lim === true) flag("Limit raised without asking", "You must ask for it first", "My loan limit was raised without my request.");
    if (v.off === true) flag("No complaint officer named", "The name must be on the app and in the Key Facts Statement", "I could not find the name of the complaint officer.");
    if (low) flag("No cooling-off time", "It must be at least one day", "The papers do not give a cooling-off period of at least one day.");

    var verdict, sub, F = flags.length, ft = F ? " " + pl(F, "warning sign") + " below." : "";
    if (none) {
      verdict = "No money yet, so <em>nothing to give back</em>";
      sub = "Tell the lender in writing that you do not want the loan. Do not pay anyone to release it." + ft;
    } else {
      verdict = st === "over" ? "Your cooling-off time <em>looks over</em>" : "To give it back, pay about <em>" + money(pay) + "</em>";
      sub = { open: "You look to be inside the cooling-off time. RBI’s rule allows no penalty.", last: known ? "This looks like the last day. Do it now, and ask the lender to confirm the time." : "RBI’s minimum is one day, so this may be the last day. Do it now.",
        over: "You counted " + pl(days, "day") + " and your papers give " + cool + ". You can still repay early, but a charge may apply. The loan and its cost so far come to about " + money(pay) + ".",
        dk: "But we can’t tell if you are in time. RBI’s minimum is one day. Look for “cooling-off” in your papers." }[st] + (v.got === "oth" ? " But the money did not reach you, so ask the lender about that before you pay." : "") + ft;
      rows.push(["Loan to give back", money(P)], ["Cost for " + pl(days, "day"), money(part)]);
      if (add) rows.push(["Processing fee, not paid yet", money(fee)]);
      rows.push(["Pay the lender, about", money(pay)], ["What it costs you in all" + (fee && !noFee ? ", with the fee" : ""), money(cost)], ["Each day you wait adds about", money(day1)]);
      if (st !== "dk") rows.push([known ? "Cooling-off time ends, by our count" : "RBI’s one-day minimum ends, by our count", Q.words(Q.iso(Q.day(dd) + cool))]);
      if (fee && cut) notes.push("The fee was cut first, so less reached you. You still give back the full " + money(P) + ".");
      if (fee && noFee) notes.push("The fee was not in the papers you got, so " + (cut ? "ask for the " + money(fee) + " back." : "we left it out. Ask the lender to drop it."));
      else if (fee && v.fk !== "yes") notes.push("Check that the Key Facts Statement shows the fee. If it does not, ask the lender to return it.");
      if (fee && !noFee) notes.push("The APR counts fees too, so the lender’s figure may be lower. Ask for its working.");
      if (!days) notes.push("Same day: the lender may still count one day, about " + money(day1) + ".");
    }
    if (v.list === "yes") notes.push("Being on the list is not RBI’s approval. Lenders fill it in, and RBI does not check it.");
    if (v.list === "no") notes.push("Not being on the list is a reason to ask, not proof. Search for the lender’s name as well.");

    var steps = [];
    if (v.got === "oth") steps.push("The money did not reach you. Tell the lender and your bank today, and ask where it went.");
    if (v.pay === "oth" || v.sep === true || v.got === "oth" || v.name === "no") steps.push("Before you pay anything, find the lender’s name. Ring it on a number from its own website, and pay only its own account.");
    if (none) steps.push("Send the letter to the lender. Ask it to confirm that the loan is cancelled.");
    else {
      steps.push(st === "over" ? "Ask for the closing amount in writing, with any charge shown apart." : "Use the cancel or exit choice in the app, and send the letter by email on the same day.");
      steps.push("Pay the lender’s own account. Save the receipt and ask for a letter that the loan is closed.");
    }
    if (v.list !== "yes") steps.push("Look for the app on RBI’s list. The steps are lower on this page.");
    if (v.ph === true) steps.push("Take back the app’s access to contacts, photos and files in your phone’s settings.");
    steps.push("No good answer in " + D.wait + " days? You may be able to complain to the RBI Ombudsman, free.");
    if (v.name === "no") steps.push("No lender behind the app that RBI regulates? The Ombudsman may not be able to help. Threats or cheating can be reported to the police.");

    var A = ["To: The Grievance Officer, [name of lender]", "Copy to: [name of app]", "Date: [date]", "",
      "Subject: " + (none ? "I do not want this loan" : st === "over" ? "Please close my loan" : "I want to give back my loan in the cooling-off period"), "", "Dear Sir or Madam,", "",
      none ? "I asked for a loan of " + money(P) + " through [name of app]. My reference is [last few digits only]. The money has not come to me. Please cancel it."
        : "I took a loan of " + money(P) + " through [name of app]. My reference is [last few digits only]. The money was paid out on " + Q.words(dd) + "."];
    if (!none) {
      if (st === "over") A.push("I want to repay it in full on " + Q.words(xd) + ". Please send me the closing amount, with any charge shown separately and the line in my papers that allows it.");
      else A.push("I am using my choice to leave the loan in the cooling-off period, on " + Q.words(xd) + ". By my working, the loan and its cost for " + pl(days, "day") + (add ? ", with the fee," : "") + " come to about " + money(pay) + ". Please confirm the exact amount today, show the working, and give me the lender’s own account to pay.");
      if (fee && noFee) A.push(cut ? "The fee of " + money(fee) + " was not shown to me in a Key Facts Statement. Please return it." : "The fee of " + money(fee) + " was not shown to me in a Key Facts Statement. Please do not charge it.");
    }
    if (F) { A.push("", "I also want to raise " + (F === 1 ? "this point:" : "these points:")); flags.forEach(function (f, i) { A.push((i + 1) + ". " + f[2]); }); }
    A.push("", "I have read the digital lending rules in the Reserve Bank of India’s Credit Facilities Directions, 2025." + (none || st === "over" ? "" : " They let a borrower leave in the cooling-off period without a penalty."), "", "Please:");
    A.push("- confirm in writing that the loan is " + (none ? "cancelled" : "closed, once I have paid") + ";", "- tell me the name of the lender and how it works with the app;", "- delete my personal data that you do not need to keep;", "- give me a complaint number and a written reply.", "", "Yours faithfully,", "[Your name]");
    var letter = A.join("\n"), out = {
      verdict: verdict, sub: sub, rows: rows, notes: notes,
      html: '<p><b>A letter you can copy</b></p><p>Fill the blanks and keep only what is true.</p><textarea id="dl-letter" class="dl-m" readonly aria-label="Letter you can copy">' + TB.esc(letter) +
        '</textarea><p><button type="button" class="btn ghost small" data-copy-from="dl-letter">Copy the letter</button></p>',
      next: '<p><b>What to do</b></p><ul class="dl-l"><li>' + steps.join("</li><li>") + "</li></ul>",
      csv: [["Item", "Value"]].concat(rows, flags.map(function (f) { return ["Warning sign: " + f[0], f[1]]; })), text: T.strip(verdict) + ". " + sub,
      n: { state: st, days: days, part: Math.round(part), pay: none ? 0 : pay, cost: none ? 0 : cost, day1: Math.round(day1), flags: F, letter: letter }
    };
    if (F) out.table = { cls: "dl-t", head: ["Warning sign", "What RBI’s rule says"], rows: flags.map(function (f) { return [f[0], f[1]]; }) };
    return out;
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
