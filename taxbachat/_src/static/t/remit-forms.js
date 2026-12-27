/* Paying someone abroad: which part of Form 145, and whether Form 146 or an Assessing Officer's order is needed (tools/remit_forms.py).
   Income-tax Rules, 2026 as first notified, rule 220. The ₹5 lakh line, the natures and the rates are passed in by the page; cess is
   TB.tax.L.cess. */
(function () {
  var T = TB.T, M = T.money, D = T.data() || { line: 0, nat: {}, dom: {} }, SLUG = "foreign-remittance-paperwork-checker", CAP = 1e13;
  var pos = function (x) { return x > 0 && x <= CAP ? Math.round(x) : 0; };
  var pc = function (x) { return Math.round(x * 100000) / 1000 + "%"; };

  function calc(v) {
    var amt = pos(v.ramt), prior = pos(v.rprior), nat = D.nat[v.rnat] ? v.rnat : "fts", N = D.nat[nat], L = D.line;
    if (!amt) return { empty: true, emptySub: "Enter the amount you are sending now, in rupees." };
    if (v.rres === "yes") return {
      verdict: "<em>No Form 145</em>: the payee is resident in India",
      sub: "The form is for payments to a non-resident or a foreign company. TDS for a payment to a resident may still apply.",
      rows: [["This payment", amt]], n: { part: "R", ca: 0 },
      notes: ["If the payee has moved abroad, or is a foreign company, change the answer above."],
      next: "<p><b>What to do</b></p><ul><li>Check the payee’s residence for this tax year, not only the bank account.</li><li>Use the TDS rate finder for the rate and limit.</li></ul>",
      text: "No Form 145: the payee is resident in India." };

    var chg = v.rtax === "yes" || v.rtax === "part" || v.rtax === "no" ? v.rtax : "ns", year = amt + prior, over = year > L;
    var held = v.rheld === "ao" || v.rheld === "ca" ? v.rheld : "none", ind = v.rwho === "ind", ifsc = v.rwho === "ifsc";
    // Rule 220(1): any sum chargeable. Rule 220(2) and (3): not chargeable.
    var taxed = !over ? "A" : held === "ao" ? "B" : "C";
    var why = N.list ? "this kind of payment is on the rule’s list of exempt purposes" : ifsc ? "you are a unit in an International Financial Services Centre"
      : ind && v.rrbi !== "yes" ? "you are an individual and it needs no prior RBI approval" : "";
    var free = why ? "0" : "D", part = chg === "ns" ? "?" : chg === "no" ? free : taxed, ca = part === "C" ? 1 : 0;
    var label = function (p) { return p === "0" ? "no Form 145" : "Part " + p; };

    var verdict, sub, hint = [];
    if (part === "?") {
      verdict = "First settle <em>whether it is taxable in India</em>";
      sub = "If it is, " + label(taxed) + (taxed === "C" ? " with an accountant’s Form 146" : "") + ". If it is not, " + label(free) + ".";
    } else if (part === "0") {
      verdict = "<em>No Form 145</em> is needed for this payment";
      sub = "It is not taxable in India, and " + why + ".";
    } else {
      verdict = "File Form 145, <em>Part " + part + "</em>" + (part === "C" ? ", with an accountant’s <em>Form 146</em>" : "");
      sub = part === "A" ? "It is taxable in India, and your payments this year come to " + M(year) + ", within " + M(L) + ". No accountant’s certificate is needed."
        : part === "B" ? "Your payments this year pass " + M(L) + ", and you have the Assessing Officer’s certificate or order. Form 146 is not needed."
        : part === "C" ? "It is taxable in India, and your payments this year come to " + M(year) + ", above " + M(L) + "."
        : "It is not taxable in India, and it is outside the exemptions. The rule asks for no accountant’s certificate.";
    }

    if (part === "A" && L - year < L / 5) hint.push("<b>Only " + M(L - year) + " is left before the " + M(L) + " line.</b> The payment that crosses it needs Part B or Part C.");
    if (part === "C" && prior && prior <= L) hint.push("<b>This payment crosses the " + M(L) + " line.</b> Earlier ones may have gone under Part A, but this one needs more.");
    if (part === "C" && held === "none") hint.push("<b>Get Form 146 first.</b> The accountant’s certificate comes before Part C. An order from the Assessing Officer is the other way, through Part B.");
    if (chg === "part") hint.push("<b>Only part of it is taxable?</b> Without an Assessing Officer’s order fixing that part (Form 129), be careful about deducting TDS on less than the full amount.");
    if ((chg === "yes" || chg === "part") && N.list) hint.push("<b>This purpose is usually exempt from the form, but not when it is taxable.</b> The list helps only if the sum is not taxable in India.");
    if (part === "?") hint.push("<b>Do not guess.</b> Wrong or missing information can bring a penalty of " + M(D.pen) + " (section 462).");

    // TDS estimate, only when the sum is taxable and a rate is known.
    var tds = null, rate = 0, from = "", part1 = chg === "part" ? Math.min(amt, pos(v.rpart)) : amt;
    if (chg === "yes" || chg === "part") {
      if (v.rrate > 0 && v.rrate <= 100) { rate = v.rrate / 100; from = "the rate you entered"; }
      else if (D.dom[nat]) { rate = D.dom[nat] / 100 * (1 + TB.tax.L.cess); from = D.dom[nat] + "% plus cess, before any treaty rate or surcharge"; }
      if (rate && part1) tds = Math.round(part1 * rate);
    }

    var rows = [["Taxable payments this year, with this one", year], [over ? "Above the " + M(L) + " line by" : "Room before the " + M(L) + " line", Math.abs(L - year)]];
    if (chg === "no") rows = [["This payment", amt]];
    if (tds !== null) rows.push(["TDS estimate, at " + pc(rate), tds], ["Payee receives", amt - tds]);

    var docs = [], add = function (a, b) { docs.push([a, b]); };
    add("Invoice and contract", "They show what is being paid for, and to whom.");
    add("RBI purpose code", "Ask your bank. It must match the invoice" + (N.list ? ", and the exemption depends on it." : "."));
    if (part === "B") add("Assessing Officer’s certificate or order", "Under section 395(1) or 395(2). Check the payee, the amount and the dates.");
    if (part === "C" || (part === "?" && taxed === "C")) add("Form 146", held === "ca" ? "You have it. Check that the amount and payee match this payment." : "A chartered accountant files it on the e-filing portal.");
    if (part !== "0") add("Form 145" + (part === "?" ? "" : ", Part " + part), "File on the e-filing portal before the money goes. Give the bank the signed copy, or file with a digital signature.");
    if (chg !== "no") {
      add("Payee’s PAN", v.rpan === "yes" ? "Quote it in the forms and the TDS statement." : "If there is none, get the details in rule 217: address, tax residency certificate and foreign tax number.");
      if (v.rtreaty) add("Treaty papers", "Tax residency certificate and Form 41 from the payee, if you use a treaty rate.");
      add("TDS challan", "Deposit by the 7th of the next month, or 30 April for March. Then report it in Form 144 for the quarter.");
    }
    if (part === "0" || part === "D" || part === "?") add("Note on why it is not taxable", "Keep your reason and the papers behind it. The bank may ask for a declaration or an accountant’s view.");

    var table = { head: ["Paper", "What to know"], rows: docs };
    var work = [["Is any of it taxable in India?", chg === "ns" ? "Not settled" : chg === "no" ? "You said no" : chg === "part" ? "Part of it" : "You said yes", ""]];
    if (chg !== "no") work.push(["Earlier taxable payments this year", "", prior], ["With this payment", over ? "Above " + M(L) : "Not above " + M(L), year]);
    if (chg !== "no" && over) work.push(["Certificate or order held?", held === "ao" ? "Assessing Officer’s: Part B" : held === "ca" ? "Accountant’s: Part C" : "None yet: Part C, once you have Form 146", ""]);
    if (chg === "no" || chg === "ns") work.push(["Exempt from the form if not taxable?", why ? "Yes: " + why : "No", ""]);
    if (tds !== null) work.push(["TDS estimate", pc(rate) + " of " + M(part1) + ": " + from, tds]);

    var notes = [];
    if (chg === "yes" && tds === null) notes.push("There is no single TDS rate for this kind of payment. Enter the rate your accountant gives you to see the TDS.");
    if (chg === "part" && tds === null) notes.push("Enter the taxable part and a rate to see the TDS.");
    if (tds !== null && !(v.rrate > 0)) notes.push("A tax treaty may give a lower rate. A foreign company or a large payment may add surcharge.");
    if (chg !== "no") notes.push("The rule does not say whether the " + M(L) + " line is for each payee or for all of them together. If you pay several people abroad, ask your bank or accountant how they count it.");
    if (ind) notes.push("If you are resident and send your own money under the LRS, the bank may also collect TCS. That is separate from this form.");
    notes.push("Banks have their own checks and may ask for more than the rule does.");

    var todo = [];
    if (part === "?") todo.push("Ask a chartered accountant if the income arises in India and what the treaty says.");
    if (part === "C" && held !== "ca") todo.push("Give the accountant the contract, the invoice and the treaty papers, and ask for Form 146.");
    if (chg === "part" && held !== "ao") todo.push("Consider Form 129, asking the Assessing Officer to fix the taxable part.");
    if (chg === "yes" || chg === "part") todo.push("Deduct the TDS when you credit or pay the amount, whichever is first.");
    todo.push(part === "0" ? "Tell the bank which exemption you rely on, with the purpose code." : "Submit the form before the bank sends the money.", "Keep every paper with the invoice.");

    return { verdict: verdict, sub: sub, hint: hint.join("<br>"), rows: rows, table: table, work: work, notes: notes,
      n: { part: part, ca: ca, year: year, tds: tds, over: over ? 1 : 0 },
      next: "<p><b>What to do</b></p><ul><li>" + todo.join("</li><li>") + "</li></ul>",
      text: T.strip(verdict) + ". " + sub, csv: [["Item", "Amount"]].concat(rows, [table.head], docs) };
  }
  TB.calc = TB.calc || {}; TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
