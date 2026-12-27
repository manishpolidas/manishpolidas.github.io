/* Which lower or nil TDS or TCS certificate to ask for (tools/tds_cert_route.py). Income-tax Act, 2025, section 395(1), (2), (3) and (6); rules 209,
   213 and 214. The only arithmetic is the amount times the rate the visitor enters; the tax estimate is on lower-tds-certificate-calculator. */
(function () {
  var T = TB.T, M = T.money, SLUG = "lower-or-nil-tds-on-business-receipts", CAP = 1e13;
  var pc = function (x) { return Math.round(x * 100) / 100 + "%"; };
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  function pd(s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || "")); if (!m) return null;
    var t = Date.UTC(+m[1], +m[2] - 1, +m[3]); return new Date(t).toISOString().slice(0, 10) === m[0] ? t : null;
  }
  function words(t) { var d = new Date(t); return d.getUTCDate() + " " + MON[d.getUTCMonth()] + " " + d.getUTCFullYear(); }
  // Three calendar months before a date, held to the month's last day.
  function threeBefore(t) { var d = new Date(t), y = d.getUTCFullYear(), m = d.getUTCMonth() - 3; return Date.UTC(y, m, Math.min(d.getUTCDate(), new Date(Date.UTC(y, m + 1, 0)).getUTCDate())); }
  var OFFICER = "The officer decides. This page does not predict the rate you will get.";

  function calc(v) {
    var who = v.who === "payer" || v.who === "buyer" ? v.who : v.who === "payee" ? "payee" : "", nr = v.nres === "yes", kind = v.kind || "fee";
    if (!who) return { empty: true, emptySub: "Choose who you are in this payment." };
    var amt = v.amt > 0 && v.amt <= CAP ? Math.round(v.amt) : 0, rate = v.rate > 0 && v.rate <= 100 ? v.rate : 0, given = v._given || {};
    var form = 0, verdict = "", sub = "", hint = [], notes = [], gather = [], valid = [], todo = [], by = "", rule = "", ask = "", low = null;

    if (who === "buyer") {
      if (v.make && !nr) {
        form = 127; verdict = "Give the seller <em>Form 127</em>, not a certificate application"; by = "You, the buyer"; rule = "Section 394(2), rule 212"; ask = "No TCS";
        sub = "A resident who buys goods such as scrap, timber or coal to make something can declare it, and no TCS is collected.";
        gather = ["Two copies of the declaration, one for the seller and one for the tax office", "What you will make from the goods, and proof if asked"];
        valid = ["It does not cover goods you will resell."];
      } else {
        form = 128; verdict = "Apply in <em>Form 128</em> for a lower TCS rate"; by = "You, the buyer"; rule = "Section 395(3), rule 213"; ask = "A lower TCS rate";
        sub = "The officer must be satisfied that your total income justifies it. For TCS the law speaks of a lower rate, not of nil.";
        if (v.make) notes.push("The Form 127 declaration is only for a buyer resident in India, so it is not open to you.");
      }
      by = "You, the buyer";
    } else if (who === "payer" && !nr) {
      form = 128; by = "The person you pay"; rule = "Section 395(1), rule 213"; ask = "A lower rate, or nil";
      verdict = "<em>You can’t apply</em>. Ask the person you pay to use Form 128";
      sub = "The payer’s own application is only for payments to a non-resident. For a resident, only the payee can ask for a certificate.";
      hint.push("<b>Until you have the certificate, deduct at the normal rate.</b> A promise that one is coming does not protect you.");
    } else if (who === "payer") {
      by = "You, the payer"; rule = "Section 395(2), rule 214"; ask = "The share of the payment that is taxable";
      if (kind === "sal" || kind === "own") {
        form = 128; by = "The person you pay"; rule = "Section 395(1), rule 213"; ask = "A lower rate, or nil";
        verdict = "<em>Your route does not cover this payment</em>. The payee can use Form 128";
        sub = kind === "sal" ? "The payer’s application leaves out salary." : "It is only for payments under the general line for non-residents, not for income that has its own TDS line.";
      } else if (v.part === "all") {
        form = 128; by = "The person you pay"; rule = "Section 395(1), rule 213"; ask = "A lower rate, or nil";
        verdict = "The whole payment is taxable, so the <em>payee</em> should apply, in Form 128";
        sub = "Your own route is for when you think only part of the payment is taxable. The payee can ask for a lower rate based on their income.";
      } else if (v.part === "none") {
        form = 0; rule = "Section 393(2) Table Sl. No. 17"; ask = "Nothing, if you are right";
        verdict = "<em>No certificate is needed</em> if none of it is taxable in India";
        sub = "This TDS is only on a sum that is taxable in India. If you are not sure, apply in Form 129 before you pay.";
        hint.push("<b>If you are wrong, you can be asked for the TDS with interest.</b> Get the view of a chartered accountant in writing. Some notified payers must apply even when they think nothing is taxable.");
        todo.push("Keep the reason: the contract, the treaty article and the payee’s papers.", "Check which remittance forms the bank needs.");
      } else {
        form = 129; verdict = "Apply yourself in <em>Form 129</em>, before you pay";
        sub = v.part === "part" ? "The officer decides what share of the payment is taxable in India. You then deduct TDS only on that share." :
          "You are not sure how much is taxable. The officer can decide the share, and you deduct TDS only on it.";
      }
    } else {
      by = "You, the payee"; rule = "Section 395(1), rule 213"; ask = "A lower rate, or nil"; form = 128;
      var branch = nr && (v.br === "bank" || v.br === "oth"), kindOk = v.br === "bank" ? kind !== "div" : kind !== "div" && kind !== "int";
      if (branch && kindOk && v.brok && kind !== "sal" && kind !== "own") {
        form = 126; rule = "Section 395(1), rule 209"; ask = "Nil TDS";
        verdict = "Apply in <em>Form 126</em> for nil TDS";
        sub = "This is the route for a foreign " + (v.br === "bank" ? "bank or insurer" : "business") + " with a branch in India that meets the conditions.";
      } else {
        verdict = "Apply yourself in <em>Form 128</em>";
        sub = "Ask for a lower rate, or nil. The officer must be satisfied that your total income for the year justifies it.";
        if (branch) notes.push(kindOk && kind !== "sal" && kind !== "own" ? "The nil-TDS route for branches (Form 126) opens only if every condition below is met. Until then, Form 128 is your route." : "The branch route (Form 126) does not cover this kind of payment, so Form 128 is shown.");
      }
    }

    var r213 = form === 128, payee = by === "The person you pay" ? "The payee’s" : "Your";
    if (r213) {
      gather = [payee + " estimated income for the year, and the tax on it", "Income and tax for the last four tax years", "Any tax still owed under the 2025 or the 1961 Act",
        "Advance tax, TDS and TCS already paid this year", who === "buyer" ? "Each seller’s name and TAN, and the amount expected" : "Each payer’s name and TAN, and the amount expected"];
      if (v.npo) gather.push("Proof of the tax exemption, and returns filed for the last four tax years");
      if (kind === "div" && who !== "buyer") gather.push("Proof that the shares are in a public company, in the applicant’s name, and beneficially owned by the applicant");
      valid = ["It lasts for the period of the tax year written in it, unless the officer cancels it.",
        who === "buyer" ? "It covers only the seller and the amount named in it." : "It covers only the payer and the amount named in it. Anything above that has normal TDS."];
      if (kind === "div" && who !== "buyer") valid.push("For dividends, it stops for any shares that are transferred.");
      if (v.many && who !== "buyer") valid.push("With more than 100 payers whose details are not yet known, the certificate may be issued in the applicant’s name. The applicant then generates one for each payer on the portal.");
    } else if (form === 129) {
      gather = ["The contract and invoice, and what the payment is for", "Your working of the share taxable in India", "The treaty article, and the payee’s tax residency certificate",
        "The payee’s estimated income and tax in India for this year", "The payee’s income and tax for the last four tax years", "Any tax the payee owes, and advance tax, TDS and TCS so far"];
      valid = ["It covers only payments to the non-resident named in it.", "It lasts for the period of the tax year written in it, unless the officer cancels it.",
        "A fresh one can be asked for after it ends, or in the three months before."];
    } else if (form === 126) {
      gather = ["Returns filed for the last five tax years", "Proof that no tax, interest or penalty is in default", v.br === "bank" ? "Proof that the money is the branch’s own, not received for the head office or anyone else" :
        "Proof of five years of continuous business in India, and the books showing fixed assets above ₹50 lakh"];
      valid = ["It lasts for the tax year named in it, unless it is cancelled.", "A fresh one can be asked for after it ends, or in the three months before."];
    }

    // Cash: the visitor's own rate, on the whole payment, against the share or the rate they will ask for.
    var n = { form: form, self: by.indexOf("You") === 0 ? 1 : 0 }, rows = [["Form", form ? "Form " + form : "None"], ["Who applies", form ? by : "No one"], ["What to ask for", ask], ["Rule", rule]], work = [];
    if (amt && rate && form && form !== 127) {
      var full = Math.round(amt * rate / 100), word = who === "buyer" ? "TCS" : "TDS"; n.full = full;
      rows.push([word + " with no certificate", full]); work.push(["Amount × rate", M(amt) + " × " + pc(rate), full]);
      if (form === 129) {
        if (given.share && v.share >= 0 && v.share <= 100) low = Math.round(Math.round(amt * v.share / 100) * rate / 100);
        if (low !== null) work.push(["Taxable share × rate", pc(v.share) + " of " + M(amt) + ", × " + pc(rate), low]);
      } else if (form === 126) { low = 0; }
      else if (given.want && v.want >= 0 && v.want < rate) {
        if (who === "buyer" && v.want === 0) notes.push("For TCS the certificate is for a lower rate, not nil, so the saving is not worked out at 0%.");
        else { low = Math.round(amt * v.want / 100); work.push(["Amount × the rate you ask for", M(amt) + " × " + pc(v.want), low]); }
      }
      if (low !== null) { n.low = low; n.freed = full - low; rows.push([word + " if the officer agrees", low], ["Cash not held back", full - low]); work.push(["Difference", "", full - low]); }
    }

    if (v.nopan && (r213 || form === 126 || form === 129)) {
      n.nopan = 1;
      if (form === 129) notes.push("The payee has no valid PAN. A higher rate may apply to the taxable share.");
      else hint.push("<b>Get a valid PAN first.</b> No lower or nil certificate is granted on an application without one.");
    }
    var pay = pd(v.pdate), now = pd(v._today || TB.todayIST()), end = pd(v.cend);
    if (pay !== null && now !== null && form && form !== 127) {
      if (pay <= now) { n.late = 1; hint.push("<b>The payment date is not ahead.</b> A certificate works for payments made while it is valid, so tax already " + (who === "buyer" ? "collected" : "deducted") + " is claimed in the return."); }
      else { n.days = Math.round((pay - now) / 864e5); rows.push(["Days until the payment", String(n.days)]); }
    }
    if (end !== null && form) {
      if (form === 129 || form === 126) {
        var open = threeBefore(end); n.open = +new Date(open).toISOString().slice(0, 10).replace(/-/g, "");
        rows.push(["Apply again from", words(open)]);
      } else if (r213) notes.push("Your certificate ends on " + words(end) + ". The rule for Form 128 gives no set time to apply again, so apply well before.");
    }
    if (r213 && who !== "buyer") notes.push("The Finance Act, 2026 also allows the payee’s application to go to another authority that checks it electronically. We could not confirm that this is open yet.");
    if (who === "payee" && !nr && kind === "int") notes.push("If your tax for the year is nil, a Form 121 declaration to the bank may be simpler.");
    if (form) notes.push(OFFICER);

    if (form === 127) todo.push("Give the declaration to the seller before you buy.");
    else if (form) {
      todo.push((by === "The person you pay" ? "Send this list to the payee, and ask them to apply" : "Gather the papers and apply") + " well before the payment. The rules set no time for the officer to decide.");
      todo.push(who === "payer" && by === "You, the payer" ? "Deduct on the full payment unless you have the certificate in hand." : who === "buyer" ? "Give the certificate to the seller, and check the rate on the next bill." : "Check that the certificate names the right payer, amount and period.");
      if (form !== 129) todo.push("Pay any balance as advance tax. The certificate changes what is held back, not the tax.");
    }
    var li = function (a) { return "<ul><li>" + a.join("</li><li>") + "</li></ul>"; };
    var html = (gather.length ? "<h3>What to gather</h3>" + li(gather) : "") + (valid.length ? "<h3>What the " + (form === 127 ? "declaration" : "certificate") + " covers</h3>" + li(valid) : "");
    return { verdict: verdict, sub: sub, hint: hint.join("<br>"), rows: rows, work: work.length ? work : null, html: html, notes: notes, n: n,
      next: "<p><b>What to do</b></p>" + li(todo), text: T.strip(verdict) + ". " + sub,
      csv: [["Item", "Detail"]].concat(rows, gather.map(function (x) { return ["To gather", x]; }), valid.map(function (x) { return ["Validity", x]; })) };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
