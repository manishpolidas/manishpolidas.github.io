/* NRO repatriation: how much of the US$1 million a financial year (RBI's Master Direction on Remittance of Assets) is
   left, which part of Form 145 applies (Rule 220 of the Income-tax Rules, 2026, old Rule 37BB) and whether a CA's
   Form 146 is needed. NRE and FCNR money has no limit. */
(function () {
  var TB = window.TB, T = TB.T, N = TB.nrt;
  var LIMIT = 1e6;       // US dollars a financial year
  var FIVE_LAKH = 5e5;   // Rule 220(1): payments in the tax year

  function calc(v) {
    var nro = N.amt(v.nro), nre = N.amt(v.nre), fx = N.amt(v.fx), sent = N.amt(v.sent);
    if (!nro && !nre) return { empty: true, emptySub: "Enter the rupees you want to send from NRO, or from NRE or FCNR." };
    if (nro && !fx) return { empty: true, emptySub: "Enter the rupees you get for one US dollar, to turn your NRO amount into dollars." };
    var left = Math.max(0, LIMIT - sent);
    var wantUsd = nro && fx ? nro / fx : 0;
    var sendUsd = Math.min(wantUsd, left);
    var sendInr = Math.round(sendUsd * fx);
    var overUsd = Math.max(0, wantUsd - left);
    var overInr = Math.round(nro - sendInr);
    var leftAfter = left - sendUsd;
    var fine = overUsd < 0.5;
    var allInh = !!v.inh, taxPaid = v.tax !== "n", prop = !!v.prop;

    // Rule 220(1): the five lakh line counts everything paid to a non-resident in the tax year.
    var agg = sent * fx + nro;
    var part, ca = false, partWhy;
    if (!nro) { part = ""; }
    else if (allInh) {
      part = "D";
      partWhy = "None of it is taxable in India, so Part D applies (Rule 220(2)). No Form 145 is needed at all if the " +
        "remittance is for family maintenance and savings (purpose code S1301) and the bank files it that way (Rule 220(3)).";
    } else if (agg <= FIVE_LAKH) {
      part = "A";
      partWhy = "The money is taxable in India and your payments this tax year come to ₹5 lakh or less.";
    } else {
      part = "C";
      ca = true;
      partWhy = "The money is taxable in India and payments this tax year are over ₹5 lakh. Part C needs a chartered " +
        "accountant’s Form 146. If you hold an order or certificate from the Assessing Officer under section 395, Part B " +
        "replaces it and no Form 146 is needed.";
    }

    if (nro && sendUsd < 0.5) { part = ""; ca = false; }
    var verdict, sub;
    if (!nro) {
      verdict = "No limit on <em>NRE or FCNR</em> money";
      sub = "You can send " + T.money(nre) + " from NRE or FCNR accounts abroad, together with its interest, as often as you like.";
    } else if (fine) {
      verdict = "You can send <em>" + N.usd(sendUsd) + "</em> (" + T.money(sendInr) + ") from NRO";
      sub = "That uses " + N.usd(sendUsd) + " of this year’s US$1,000,000. " + N.usd(leftAfter) + " is left for the rest of the financial year.";
    } else if (left <= 0) {
      verdict = "You’ve used the <em>US$1 million</em> for this year";
      sub = "Anything more from NRO needs RBI’s approval through your bank, or has to wait until 1 April 2027.";
    } else {
      verdict = "You can send <em>" + N.usd(sendUsd) + "</em> now, not all " + N.usd(wantUsd);
      sub = T.money(overInr) + " (" + N.usd(overUsd) + ") is over this year’s limit. It needs RBI’s approval through your bank, or " +
        "can go from 1 April 2027.";
    }

    var hint = "";
    if (nro && v.tax === "n") hint = "<b>Settle the tax first.</b> The bank and the chartered accountant need proof that the tax on " +
      "this money has been paid, through TDS or your return. Work out what you owe before you ask for Form 146.";
    else if (nro && sendUsd < 0.5) hint = "<b>Nothing can go under this route now.</b> The US$1 million is used up, so there is no amount to put on Form 145 or Form 146 yet. " +
      "Ask your bank about RBI’s approval, or file for the new year’s amount from 1 April 2027.";
    else if (nro && ca && !fine) hint = "<b>Part of this is over the limit.</b> Send " + N.usd(sendUsd) + " now with Form 145 and Form 146 for that " +
      "amount, and ask your bank about RBI’s approval for the rest.";
    else if (nro && ca) hint = "<b>A chartered accountant has to certify this.</b> Above ₹5 lakh a year, Form 145 Part C comes with " +
      "the CA’s Form 146. Ask the CA early: they check the source of funds and the tax paid.";

    var docs = ["Your passport and visa or OCI card, and the bank’s own remittance request form.",
      "An undertaking to the bank that the money is from your NRO balances, not from borrowing or another NRO account."];
    if (part === "A" || part === "C") docs.push("Form 145 acknowledgement from the e-filing portal" + (ca ? ", and the CA’s Form 146." : "."));
    if (part === "D") docs.push("Form 145 Part D acknowledgement, if your bank asks for it.");
    if (prop) docs.push("For a property sale: the sale deed and purchase deed, the buyer’s TDS certificate (Form 131 or 132; an older form for a sale before 1 April 2026) and " +
      "proof of the tax on the gain.");
    if (allInh) docs.push("For an inheritance or gift: the will, succession certificate or gift deed, and proof that it’s now in your NRO account.");
    if (taxPaid && nro) docs.push("Proof of tax: your return acknowledgement and challans, or the lower deduction certificate if you had one.");

    var notes = ["The US$1 million is for the financial year, 1 April to 31 March, and covers money from NRO balances, sale of assets and " +
      "inheritance together, including transfers from NRO to NRE or SNRR accounts. Send it all through one bank (RBI’s direction asks for that when you send in instalments).",
      "RBI can change these limits and banks apply their own checks: confirm with your bank before you send.",
      "Dollar amounts here use the rate you entered. Your bank converts at its own rate on the day."];
    if (sent > LIMIT) notes.unshift("You entered more than US$1 million already sent this year. Check that figure: the limit is US$1 million for the whole financial year.");
    if (nre) notes.unshift("NRE and FCNR: " + T.money(nre) + " can be sent abroad with no yearly limit, with the interest on it. " +
      "Ask your bank which forms it wants.");

    var steps = [
      ["Check the room under the limit", N.usd(left) + " left this year after the " + N.usd(sent) + " you’ve already sent."],
      ["Make sure the tax is paid", "TDS covers most interest and rent. For a property sale, the buyer’s TDS may be more or less than your tax."]
    ];
    if (part === "C") steps.push(["Get Form 146 from a CA", "They check the source and the tax, then file it on the e-filing portal."]);
    if (part) steps.push(["File Form 145", "Part " + part + " on the e-filing portal. Download the acknowledgement."]);
    steps.push(["Give the bank your papers", "The bank sends the money, or moves it to your NRE account."]);

    var work = [
      ["Limit for the financial year", "RBI: up to US$1 million for NRIs and PIOs from NRO balances, sale proceeds and inheritance", N.usd(LIMIT)],
      ["Already sent from NRO this year", "From 1 April 2026", N.usd(sent)],
      ["Left this year", N.usd(LIMIT) + " − " + N.usd(sent), N.usd(left)]
    ];
    if (nro) work.push(["What you want to send", T.money(nro) + " ÷ ₹" + fx + " a dollar", N.usd(wantUsd)],
      ["You can send now", "The lower of what you want and what’s left", N.usd(sendUsd)]);
    if (part) work.push(["Form 145", "Payments this tax year: " + T.money(agg) + " (what you’ve sent at today’s rate plus this).", "Part " + part]);

    return {
      verdict: verdict,
      sub: sub,
      cmp: nro ? [
        { label: "Limit left before", value: N.usd(left) },
        { label: "You send now", value: N.usd(sendUsd), win: true },
        { label: "Left after", value: N.usd(leftAfter) }
      ] : null,
      rows: [nro ? ["Sendable now from NRO", T.money(sendInr)] : null,
        nro && !fine ? ["Over this year’s limit", T.money(overInr)] : null,
        nre ? ["From NRE or FCNR, no limit", T.money(nre)] : null,
        part ? ["Form 145", "Part " + part] : null,
        part ? ["CA’s Form 146", ca ? "Needed" : "Not needed"] : null],
      hint: hint,
      html: (partWhy ? "<p>" + partWhy + "</p>" : "") + "<p class=\"nrt-sub\">Steps</p><ol class=\"nrt-list\">" +
        steps.map(function (x) { return "<li><b>" + x[0] + ".</b> " + x[1] + "</li>"; }).join("") + "</ol><p class=\"nrt-sub\">What your bank will ask for</p>" +
        '<ul class="nrt-list">' + docs.map(function (d) { return "<li>" + d + "</li>"; }).join("") + "</ul>",
      work: work,
      notes: notes,
      n: { left: Math.round(left), wantUsd: Math.round(wantUsd * 100) / 100, sendUsd: Math.round(sendUsd * 100) / 100, sendInr: sendInr,
        overUsd: Math.round(overUsd * 100) / 100, overInr: overInr, leftAfter: Math.round(leftAfter), part: part, ca: ca ? 1 : 0,
        agg: Math.round(agg), nre: nre },
      share: nro ? "I can send " + N.usd(sendUsd) + " from my NRO account this year; " + N.usd(leftAfter) + " is left under the US$1 million limit." :
        "NRE and FCNR money can be sent abroad with no limit.",
      csv: [["Item", "Value"], ["Yearly limit (US$)", LIMIT], ["Already sent (US$)", sent], ["Left (US$)", left],
        ["Wanted (US$)", Math.round(wantUsd)], ["Can send now (US$)", Math.round(sendUsd)], ["Can send now (₹)", sendInr],
        ["Form 145 part", part], ["CA's Form 146", ca ? "Needed" : "Not needed"]]
    };
  }

  N.add("repatriation-calculator", { calc: calc });
})();
