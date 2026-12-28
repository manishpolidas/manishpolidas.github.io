/* Consumer complaint route (sources: tools/consumer_route.py). K = RULE: dist, state, free (rupees paid), months 24, near (days), reply (our suggestion).
     last day = the problem's date + 24 months (section 69(1));  the commission goes by the price paid, not the claim */
(function () {
  var TB = window.TB, T = TB.T, Q = TB.eq, K = T.data() || {}, SLUG = "consumer-complaint-route";
  var days = function (n) { return n + (n === 1 ? " day" : " days"); };
  var link = function (slug, s) { return '<a href="' + TB.base + slug + '/">' + s + "</a>"; };
  var WHAT = { goods: "The product is faulty or not as shown: [say what is wrong].", svc: "The service was poor or was not given: [say what was promised and what happened].", refund: "I paid, but [the item was not delivered / the refund has not come].",
    price: "I was charged ₹[amount]. The printed or agreed price was ₹[amount].", bank: "[Say what the bank or lender did.]", ins: "[Say what the insurer did.]", inv: "[Say what the broker or fund did.]", home: "[Say what the builder did.]" };
  var KEEP = { goods: "Bill, photos or video, warranty card, service centre papers. Keep the product.", svc: "Booking or contract, what was promised, dates, names, payment proof.", refund: "Order page, delivery status, refund rules, bank statement line.",
    price: "Photo of the printed price or price list, and the bill.", bank: "Statement, your complaint and its number, their reply.", ins: "Policy, claim papers, the insurer’s letter.", inv: "Statement, contract note, your complaint and their reply.", home: "Agreement, payment receipts, letters from the builder." };
  var ELSE = { bank: ["bank-complaint-escalation", "The RBI Ombudsman is free and made for this. See it first."], inv: ["investment-complaint-route", "SEBI has its own free route for this. See it first."],
    home: ["builder-delay-interest-calculator", "Flat late? The RERA law gives interest. See what is due."], ins: ["health-claim-shortfall-calculator", "Health claim cut? See why before you complain."] };

  function calc(v) {
    var n = { state: "", where: "", fee: null, last: "", left: null, draft: "" }, today = Q.today(), w = Q.words;
    var no = function (s) { return { empty: true, emptySub: s, n: n }; };
    var paid = v.paid || 0, d = v.d || "", kind = WHAT[v.kind] ? v.kind : "goods", use = v.use || "me", stage = v.stage || "new", rows = [], notes = [], steps = [];
    if (!paid) return no(v._given && v._given.paid ? "Enter a price above zero. A service that was fully free does not count." : "Enter the price you paid.");
    if (!d) return no("Enter the date the problem began.");
    if (!Q.valid(d)) return no("Enter the date again: it does not exist.");
    if (Q.before(today, d)) return no("Enter a date that is not in the future.");

    n.where = paid <= K.dist ? "District" : paid <= K.state ? "State" : "National";
    n.fee = paid > K.free;
    n.last = Q.addMonths(d, K.months); n.left = Q.day(n.last) - Q.day(today);
    var com = n.where + " Commission", late = n.left < 0, near = !late && n.left <= K.near;
    rows.push(["Commission", com], ["Fee", n.fee ? "Yes, shown when you file" : "None"], [late ? "Last day was" : "Last day to file", w(n.last)]);
    if (n.where !== "National") rows.push(["You can file where", "You live or work"]);

    var verdict, sub, state;
    if (use === "biz") {
      state = "biz"; verdict = "This may <em>not be a consumer case</em>"; sub = "The Act leaves out things bought to sell again or for a business. Ask a lawyer about other routes.";
    } else if (late) {
      state = "late"; verdict = "The <em>two years are over</em>"; sub = "They ended on " + w(n.last) + ". A commission can still take it if you show a good reason for the delay.";
    } else if (near) {
      state = "near"; verdict = "File now: <em>" + (n.left ? days(n.left) + " left" : "today is the last day") + "</em>"; sub = "Do not wait for the seller or the helpline. File in the " + com + " by " + w(n.last) + ".";
    } else if (stage === "new") {
      state = "seller"; verdict = "First, <em>write to the seller</em>"; sub = "Send the note below. If " + K.reply + " days pass with no answer, call 1915. You have until " + w(n.last) + " to go to a commission.";
    } else if (stage === "told") {
      state = "helpline"; verdict = "Next, <em>call 1915</em>"; sub = "It is the free government helpline. It asks the company to settle. If that fails, go to the " + com + ".";
    } else {
      state = "file"; verdict = "You can file in the <em>" + com + "</em>"; sub = "File online on e-Jagriti, or on paper, by " + w(n.last) + ".";
    }
    n.state = state;

    if (use === "self") notes.push("Goods you use yourself to earn your living count. The Act says this for goods, not for services. Keep proof that you do the work yourself.");
    if (ELSE[kind]) notes.push(link(ELSE[kind][0], ELSE[kind][1]) + " A consumer commission is also open to you, but do not start both without checking.");
    if (use !== "biz") notes.push("The two years run from the day the problem began. If you are unsure of the day, use the earliest one.");

    if (state === "seller") steps.push("Copy the note, fill the blanks and email it. Keep a copy.", "No answer, or a no? Dial 1915, or use the National Consumer Helpline app.");
    if (state === "helpline") steps.push("Dial 1915, or use the National Consumer Helpline app. Save the complaint number.", "Give it the summary on this page, and say what you want.", "Not settled? File in the " + com + " well before " + w(n.last) + ".");
    if (state === "file" || state === "near" || state === "late") {
      if (state === "late") steps.push("Write down why you could not file in time, with proof.", "Think of asking a lawyer first.");
      steps.push("Go to e-jagriti.gov.in. Type the address yourself. Register and choose the " + com + ".", "Add your complaint, what you want, and copies of your papers." + (n.fee ? " Pay the fee it shows." : " There is no fee at this price."), "Save the filing number. Watch for the hearing date.");
    }
    if (state === "biz") steps.push("If you use the item yourself to earn your living, change the answer above.", "Look at your contract for how disputes are settled.");
    steps.push("Papers: " + KEEP[kind]);

    var seller = state === "seller" || state === "biz", head = seller ? "A note to the seller" : "A summary of your complaint";
    n.draft = (seller ? ["To: [seller or company]", "Date: [date]", "", "Subject: Problem with [item or service], order or bill dated [date]", ""] : ["My complaint: [item or service] from [seller or company]", ""]).concat([
      "I paid " + T.money(paid) + " for [item or service] on [date].", "The problem began on " + w(d) + ". " + WHAT[kind]],
      !seller && stage !== "new" ? ["I wrote to the seller on [date]. The reply was: [no reply / what they said]."] : [], !seller && stage === "nch" ? ["I complained to the consumer helpline on [date]. Result: [what happened]."] : [],
      state === "late" ? ["I could not file within two years because [reason]. Proof: [paper]."] : [],
      ["", "What I want: [repair / a new one / ₹[amount] back / correction of the bill]."],
      seller ? ["Please reply in writing within " + K.reply + " days.", "If this is not settled, I may go to the consumer helpline and a consumer commission.", "", "[Name and contact]"] : ["", "Papers I have: [bill, payment proof, photos, messages]."]).join("\n");
    return {
      verdict: verdict, sub: sub, rows: rows, notes: notes,
      html: "<h3>" + head + "</h3><p>Your own words, not a legal notice. Fill the blanks, and keep only what is true.</p>" +
        '<textarea id="cc-draft" class="cc-m" readonly aria-label="' + head + '">' + TB.esc(n.draft) + '</textarea><p><button type="button" class="btn ghost small" data-copy-from="cc-draft">Copy</button></p>',
      next: '<p><b>What to do</b></p><ul class="cc-l"><li>' + steps.join("</li><li>") + "</li></ul>",
      n: n, text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
