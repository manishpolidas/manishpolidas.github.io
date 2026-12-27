/* Why did the bank take this money? Matches the amount, month and words on the statement (tools/bank_debit_decoder.py has the sources).
   Levels: 4 words and amount, 3 words only, 2 amount and month, 1 amount only. A match without words is never called certain.
   The typed words are never put in the page or the letter: they may hold account numbers. */
(function () {
  var TB = window.TB, T = TB.T, D = T.data() || {}, SLUG = "bank-debit-decoder";
  var MN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var CH = /\b(CHG|CHGS|CHRG|CHRGS|CHARGE|CHARGES|FEE|FEES|PENAL|PENALTY)\b/;
  var link = function (slug, s) { return '<a href="' + TB.base + slug + '/">' + s + "</a>"; };
  var ul = function (a) { return '<ul class="dd-l"><li>' + a.join("</li><li>") + "</li></ul>"; };
  var span = function (m) { return MN[m[0] - 1] + " to " + MN[m[m.length - 1] - 1]; };

  // Words banks commonly print. Common usage, not a rule: the page says so.
  var WORDS = [
    ["ret", function (s) { return /\b(RTN|RETURN|RETURNED|BOUNCE|BOUNCED|DISHONOUR|DISHONOR|UNPAID)\b/.test(s) && CH.test(s); }, "Charge for a failed payment",
      "A cheque, EMI or autopay failed, often because the balance was low.", "Find the payment that failed, and pay it another way. Ask the bank to show the charge in its list.", ["bank-complaint-escalation", "Charge looks wrong? How to complain"]],
    ["min", function (s) { return /\bMIN(IMUM)? ?BAL|\b(AMB|MAB|QAB|AQB)\b|\bNON ?MAINT/.test(s); }, "Low balance charge",
      "The account held less than the bank’s minimum balance.", "Keep the minimum, or ask for a basic account with no minimum.", ["atm-and-balance-charge-checker", "Check if the charge is allowed"]],
    ["card", function (s) { return /\bCARD\b/.test(s) && /\b(AMC|ANNUAL|ANN|YEARLY|ISSUE|FEE|FEES|CHG|CHGS|CHARGES)\b/.test(s); }, "Card fee",
      "Banks often charge a yearly fee for a debit or credit card.", "If you do not use the card, ask the bank to close it.", ["bank-complaint-escalation", "Charge looks wrong? How to complain"]],
    ["atm", function (s) { return /\bATM\b/.test(s) && CH.test(s) && !/\bCARD\b/.test(s); }, "ATM charge",
      "You may have gone past the free ATM uses for the month.", "Balance checks can count too. Count your uses for the month.", ["atm-and-balance-charge-checker", "Count your free uses"]],
    ["sms", function (s) { return /\bSMS\b/.test(s); }, "SMS alert charge", "Some banks charge for text alerts.", "Ask the bank which alerts are free, before you turn any off. Alerts help you spot fraud.",
      ["bank-complaint-escalation", "Charge looks wrong? How to complain"]],
    ["tds", function (s) { return /\bTDS\b|\bTAX DED/.test(s); }, "Income tax cut at source (TDS)", "Banks cut tax on deposit interest above a limit.", "It is not lost. It counts towards your tax for the year.",
      ["deposit-interest-tax-calculator", "Work out the tax on your interest"]],
    ["emi", function (s) { return /\b(EMI|LOAN)\b/.test(s); }, "Loan payment", "It looks like an EMI or another payment on a loan.", "Match it with your loan statement. A loan you never took may be fraud.",
      ["loan-penal-charge-checker", "Penalty added? Check it"]],
    ["auto", function (s) { return /\b(E ?MANDATE|MANDATE|AUTOPAY|AUTO PAY|RECURRING|STANDING INST\w*|SI)\b/.test(s); }, "Autopay", "A payment you or someone with your phone or card set to repeat.",
      "Open the UPI, card or bank app and look under “Autopay” or “Mandates”. You can cancel there.", ["autopay-mandate-checker", "Check this autopay"]],
    ["nach", function (s) { return /\b(NACH|ACH|ECS)\b/.test(s); }, "Money collected by a company (NACH or ECS)", "A lender, insurer or fund collects this under a mandate on your account.",
      "Ask the bank for the company’s name and a copy of the mandate.", ["autopay-mandate-checker", "Check this mandate"]],
    ["gst", function (s) { return /\b[CSI]?GST\b/.test(s) && !/\bGST ?(PMT|PAYMENT)\b/.test(s); }, "GST on a bank charge", "Banks usually add GST to their own charges.", "Look for a bank charge on the same day.", ["atm-and-balance-charge-checker", "Check ATM and balance charges"]]
  ];

  function calc(v) {
    var n = { state: "", ids: "", level: 0 }, amt = v.amt || 0, mon = +v.mon || 0;
    if (!(amt > 0)) return { empty: true, emptySub: "Enter the amount taken from your account.", n: n };
    var s = " " + String(v.nar || "").toUpperCase().replace(/[^A-Z0-9]+/g, " ") + " ", hits = [], amtW = T.money(amt), no = v.know === "no";
    var add = function (id, lv, name, what, stop, why, l) { hits.push({ id: id, lv: lv, name: name, what: what, stop: stop, why: why, l: l }); };

    // PMJJBY: the premium depends on the month of joining
    var said = /\bPM ?JJBY\b|JEEVAN ?JYOTI/.test(s), row = (D.jjby || []).filter(function (r) { return r[0] === amt; })[0], fit = row && row[1].indexOf(mon) >= 0;
    if (said || row) add("pmjjby", said ? (row ? 4 : 3) : fit ? 2 : 1, "PMJJBY, a government life cover",
      "It pays " + D.cover + " to your nominee if you die in the cover year, from any cause. The year runs from 1 June to 31 May. A waiting period of " + D.lien + " days applies from the day you join.",
      "To keep it, leave money in the account in late May. To stop it, write to the bank before then. A family that has to claim should start at the same bank.",
      !row ? "The words name it, but " + amtW + " is not one of its usual premiums. Ask the bank why."
        : fit ? amtW + " is the premium " + (amt === D.jjby[0][0] ? "for a full year" : "for joining in " + span(row[1])) + ", and the month fits."
          : amtW + " is one of its premiums, but it fits " + span(row[1]) + (mon ? ", not " + MN[mon - 1] + "." : ". Choose the month to check."), null);

    said = /\bPMSBY\b|SURAKSHA ?BIMA/.test(s); row = amt === D.sby; fit = row && D.sbyMonths.indexOf(mon) >= 0;
    if (said || row) add("pmsby", said ? (row ? 4 : 3) : fit ? 2 : 1, "PMSBY, a government accident cover",
      "It pays " + D.cover + " for death in an accident or the loss of both eyes, hands or feet, and " + D.part + " for the loss of one. The year runs from 1 June to 31 May.",
      "To keep it, leave money in the account in late May. To stop it, write to the bank before then.",
      !row ? "The words name it, but its yearly premium is " + T.money(D.sby) + ", not " + amtW + ". Ask the bank why."
        : fit ? amtW + " is its yearly premium, and the month fits." : amtW + " is its yearly premium. " + (mon ? "Renewals are for a year from 1 June, so " + MN[mon - 1] + " would suit someone who had just joined." : "Choose the month to check."), null);

    said = /\bAPY\b|ATAL ?PENSION/.test(s);
    var ages = [];
    (D.chart || []).forEach(function (r) { D.pensions.forEach(function (p, i) { if (r[2 + i] === amt) ages.push("a " + T.money(p) + " pension if you joined at " + r[0]); }); });
    if (said || ages.length) add("apy", said ? (ages.length ? 4 : 3) : 1, "Atal Pension Yojana (APY)",
      "You pay until 60, then get a pension of ₹1,000 to ₹5,000 a month for life.",
      "You can leave before 60 at the bank. You get back what you paid and what it earned, less charges, and lose the pension.",
      ages.length ? amtW + " a month buys " + ages.join(", or ") + ". It would come out every month."
        : "The words name it, but " + amtW + " is not a monthly amount in the pension chart. You may pay every three or six months, or this may include missed months with interest.",
      ["atal-pension-yojana-calculator", "See what the pension pays"]);

    var scheme = hits.some(function (h) { return h.lv >= 3; });
    WORDS.forEach(function (w) {
      if (!w[1](s)) return;
      if ((w[0] === "nach" || w[0] === "auto") && (scheme || hits.some(function (h) { return h.id === "ret" || h.id === "emi" || h.id === "auto"; }))) return;
      add(w[0], 3, w[2], w[3], w[4], "The words on the statement point to this.", w[5]);
    });
    if (amt === D.atm && !hits.length) add("atm", 1, WORDS[3][2], WORDS[3][3], WORDS[3][4], amtW + " is the most a bank may charge, before tax, for one ATM use beyond the free ones.", WORDS[3][5]);
    hits.sort(function (a, b) { return b.lv - a.lv; });

    var top = hits[0], verdict, sub, best = top ? hits.filter(function (h) { return h.lv === top.lv; }) : [];
    if (top && top.lv >= 3) hits = hits.filter(function (h) { return h.lv >= 3; });   // the words settle it: drop amount-only guesses
    n.ids = hits.map(function (h) { return h.id; }).join(","); n.level = top ? top.lv : 0; n.combos = ages.length;
    if (!top) { n.state = "none"; verdict = "We <em>can’t tell</em> from this"; sub = "The amount fits none of the plans on this page. Your bank can tell you who took it."; }
    else if (top.lv === 4) { n.state = "strong"; verdict = "Very likely <em>" + top.name + "</em>"; sub = "The words and the amount both fit. Your bank can confirm it."; }
    else if (top.lv === 3) { n.state = "words"; verdict = "It looks like <em>" + top.name + "</em>"; sub = "This goes by the words on your statement. Banks word things differently, so check with yours."; }
    else if (top.lv === 2) { n.state = "likely"; verdict = "Likely <em>" + top.name + "</em>"; sub = "The amount and month fit. That is only a likely match, not proof. Your bank can confirm it."; }
    else { n.state = "maybe"; verdict = "It <em>may be</em> " + best.map(function (h) { return h.name; }).join(", or "); sub = "Only the amount matches, so this is a guess. Add the words from the statement, or ask your bank."; }

    var L = ["To: The Branch Manager, [name of bank and branch]", "Date: [date]", "", "Subject: Please explain a debit of " + amtW, "",
      amtW + " was taken from my account on [date]. The statement says: [copy the words].", "", no ? "I do not remember agreeing to this. Please:" : "Please:",
      "- tell me what it was for and who received it;", "- send me a copy of the form or record that shows I agreed to it;"]
      .concat(no ? ["- stop any further debit of this kind, and return the money if I had not agreed;"] : ["- tell me how to stop it, and by when I must ask;"],
        ["- give me a written answer and a complaint or request number.", "", "I have not written my full account number here.", "", "[Your name]"]);

    var steps = [];
    if (no) steps.push("Tell your bank today, on the number printed on your card or in its own app. Ask it to block further debits.",
      link("online-fraud-money-back-checker", "See what the bank must return") + ". The time to report is short.", link("autopay-mandate-checker", "Check if it was an autopay") + " set up in your name.");
    else steps.push("Look for the same amount in earlier months and last year. A pension or loan repeats monthly, an insurance premium yearly.", "Ask the bank who took it. Never call a number from a message about the debit.");
    if (!no && (!top || v.know !== "yes")) steps.push("Nobody in the family knows it? " + link("online-fraud-money-back-checker", "See what the bank must return") + ", and " + link("autopay-mandate-checker", "check for an autopay") + ".");
    if (hits.some(function (h) { return h.id === "pmjjby" || h.id === "pmsby"; })) steps.push("Check your nominee’s name with the bank, and tell your family about the cover.");

    return {
      verdict: verdict, sub: sub,
      hint: no ? "A match here does not mean you agreed. These plans need your consent, so ask for proof of it." : "",
      rows: [["Amount taken", amtW]].concat(mon ? [["Month", MN[mon - 1]]] : [], hits.map(function (h) { return [h.name, { 4: "Very likely", 3: "The words fit", 2: "Likely", 1: "Possible" }[h.lv]]; })),
      html: hits.map(function (h) {
        return '<div class="dd-c"><h3>' + h.name + "</h3><p>" + h.why + "</p><p><b>What it is:</b> " + h.what + "</p><p><b>Keep or stop:</b> " + h.stop + "</p>" + (h.l ? "<p>" + link(h.l[0], h.l[1]) + "</p>" : "") + "</div>";
      }).join("") + '<h3>A letter to edit</h3><p>Fill the blanks, and keep only what is true.</p><textarea id="dd-draft" class="dd-m" readonly aria-label="A letter to edit">' + TB.esc(L.join("\n")) +
        '</textarea><p><button type="button" class="btn ghost small" data-copy-from="dd-draft">Copy the letter</button></p>',
      next: "<p><b>What to do</b></p>" + ul(steps),
      n: n, text: T.strip(verdict) + ". " + sub, csv: [["Possible match", "How sure"]].concat(hits.map(function (h) { return [h.name, h.lv]; }))
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
