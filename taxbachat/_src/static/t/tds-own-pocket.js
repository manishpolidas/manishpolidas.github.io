/* Refund of TDS paid from the payer's own pocket (tools/tds_own_pocket.py). Section 434 of the Income-tax Act, 2025: apply within thirty days
   from the date of payment of the tax; the order comes within six months from the end of the month in which the application is received.
   Section 358(3)(b): thirty days to appeal. The outline is the user's own notes for Form No. 160; typed text goes through TB.esc. */
(function () {
  var T = TB.T, Q = TB.eq, SLUG = "wrongly-borne-tds-refund", BLANK = "____________________", START = "2026-04-01", CAP = 1e13;
  var DAYS = 30, MONTHS = 6;
  var plus = function (s, n) { return Q.iso(Q.day(s) + n); };
  var orderBy = function (s) { return plus(Q.addMonths(s.slice(0, 8) + "01", MONTHS + 1), -1); };   // last day of the sixth month after the month of receipt
  var KIND = { fee: "Fee, royalty or other sum to a non-resident", int: "Interest to a non-resident", res: "Payment to a resident" };

  function calc(v) {
    var no = function (s) { return { empty: true, emptySub: s, n: { state: "", last: "", order: "", left: 0 } }; };
    if (!v.pd) return no("Enter the date you deposited the TDS.");
    if (!Q.valid(v.pd) || (v.ad && !Q.valid(v.ad))) return no("Check the dates.");
    var today = Q.today(), pd = v.pd, ad = v.ad || "";
    if (Q.before(today, pd)) return no("Check the deposit date: it is in the future.");
    if (ad && Q.before(ad, pd)) return no("Check the dates: the application comes after the deposit.");
    var kind = KIND[v.kind] ? v.kind : "fee", amt = v.amt > 0 && v.amt <= CAP ? Math.round(v.amt) : 0, old = Q.before(pd, START);
    var last = plus(pd, DAYS), order = ad ? orderBy(ad) : "", left = Q.day(last) - Q.day(today), late = Q.before(last, ad || today), notes = [];

    // each check: [condition, answer, y | n | ?]
    var C = [
      ["You bore the tax yourself", v.bor === "pay" ? "No, it came out of the payee’s money" : "Yes", v.bor === "pay" ? "n" : "y"],
      ["A written agreement says you bear it", v.agr === "yes" ? "Yes" : v.agr === "no" ? "No" : "Not sure", v.agr === "yes" ? "y" : v.agr === "no" ? "n" : "?"],
      ["No tax had to be deducted at all", v.due === "none" ? "Yes, that is your claim" : v.due === "part" ? "No, only part was extra" : v.due === "yes" ? "No, tax was due" : "Not sure",
        v.due === "none" ? "y" : v.due === "part" || v.due === "yes" ? "n" : "?"],
      ["The payment is a kind the section covers", KIND[kind], kind === "fee" ? "y" : kind === "int" ? "n" : "?"],
      ["Applied within " + DAYS + " days of the deposit", ad ? "Applied on " + Q.words(ad) : late ? "Not yet, and the time has ended" : "Not yet", late ? "n" : "y"]
    ];
    var fail = C.slice(0, 4).filter(function (c) { return c[2] === "n"; }).length, ask = C.filter(function (c) { return c[2] === "?"; }).length;
    var state = old ? "old" : fail ? "no" : late ? "late" : ask ? "unsure" : "fit", verdict, sub, rows, ics = "";

    if (old) {
      verdict = "Deposited before 1 April 2026: <em>check the old Act</em>";
      sub = "The 1961 Act had a similar refund (section 239A, now section 434), likely with a similar short limit. This page has not re-read it. Ask a chartered accountant.";
      rows = [["You deposited the TDS on", Q.words(pd)]];
    } else {
      if (state === "no") { verdict = "This special refund <em>does not seem to fit</em>"; sub = "One or more conditions in the table are not met. See the other routes below."; }
      else if (state === "late") { verdict = "The time to apply <em>ended on " + Q.words(last) + "</em>"; sub = "The application had to be filed within " + DAYS + " days from the date you paid the tax."; }
      else {
        verdict = ad ? (state === "fit" ? "You <em>seem to qualify</em>, and applied in time" : "You applied in time, but <em>check the conditions</em>")
          : (state === "fit" ? "You seem to qualify: <em>apply by " + Q.words(last) + "</em>" : "You may qualify: <em>apply by " + Q.words(last) + "</em>");
        sub = state === "fit" ? "On your answers, the conditions in section 434 look met. The Assessing Officer decides." : "Settle the “check” rows in the table quickly. The clock does not wait.";
      }
      rows = [["You deposited the TDS on", Q.words(pd)], ["Last date to apply", Q.words(last)]];
      if (!ad && state !== "no") rows.push(late ? ["Days past the last date", String(-left)] : ["Days left", left ? String(left) : "Today is the last day"]);
      if (amt) rows.push(["Refund to claim", amt]);
      if (ad && state !== "no" && !late) rows.push(["Officer’s order due by", Q.words(order)]);
      if (state === "late") notes.push("Section 434 itself gives no power to accept a late application. Ask a chartered accountant at once whether any other relief is open.");
      if (kind === "int") notes.push("The section leaves out interest covered by section 393(2), Table Sl. No. 17. A few special kinds of interest sit in other rows of that table. Ask a professional if yours is one.");
      if (kind === "res") notes.push("The section says “any income”, so it may cover a payment to a resident. The old section was about payments to non-residents. Get advice before you rely on it.");
      if (v.due === "part") notes.push("Paid too much, not wrongly? A deductor’s claim for refund of excess TDS is made in Form No. 139 (rule 219(6), as first notified).");
      if (v.due === "yes") notes.push("If tax was due, the payee normally gets credit for it, even though you bore the cost.");
      if (v.bor === "pay") notes.push("If the tax came out of the payee’s money, the payee claims it back in their own return.");
      if (v.agr === "no") notes.push("The section needs an agreement or arrangement in writing, and a copy goes with the form. A spoken promise is not enough.");
      if (!ad && !late && state !== "no") {
        var e = { iso: last, slug: SLUG, name: "Last date to apply for the TDS refund", line: "Form No. 160, section 434." };
        ics = '<p><button type="button" class="btn ghost small" data-ics-one="' + TB.esc(JSON.stringify(e)) + '" data-file="tds-refund-' + last + '.ics">Add ' + Q.words(last) + " to my calendar</button></p>";
      }
    }

    var live = state === "fit" || state === "unsure", L = [], tx = function (k) { return String(v[k] || "").trim() || BLANK; };
    if (live) {
      L = ["MY CLAIM OUTLINE (my own notes for Form No. 160, not the form itself)", "", "Claimant (payer): " + tx("me"), "PAN and TAN: " + BLANK, "Payee and country: " + tx("pn"), "",
        "1. The payment: " + KIND[kind] + ". Amount and date: " + BLANK, "2. The agreement: dated " + BLANK + ", clause " + BLANK + " says I bear the tax.",
        "3. The tax: " + (amt ? "₹" + amt.toLocaleString("en-IN") : BLANK) + ", deposited on " + Q.words(pd) + ". Challan number: " + BLANK,
        "4. Why no tax had to be deducted: " + BLANK, "   (name the section, treaty article or fact you rely on)", "5. The payee’s position: credit claimed or not, certificate given or not: " + BLANK,
        "6. Refund asked for: " + (amt ? "₹" + amt.toLocaleString("en-IN") : BLANK), "", "Papers: copy of the written agreement (required), challan, invoice, TDS statement, proof for point 4."];
    }
    var W = { y: "Fits", n: "Does not fit", "?": "Check" };
    return {
      verdict: verdict, sub: sub, rows: rows, table: old ? null : { head: ["Condition", "Your answer", "Result"], rows: C.map(function (c) { return { cells: [c[0], c[1], W[c[2]]] }; }) },
      html: ics + (live ? '<h3>Outline of your claim</h3><p>Fill the blanks, then use it to complete the form.</p><div class="tp-s">' + TB.esc(L.join("\n")) + "</div>" : ""),
      notes: notes, sheet: L.join("\n"),
      next: '<p><b>What to do</b></p><ul class="tp-l"><li>' + (live && ad ? ["Keep proof of the filing date.", "Answer the officer’s questions. The claim cannot be rejected unless you get a chance to be heard.", "If it is rejected, you have " + DAYS + " days from being served with the order to appeal."]
        : live ? ["Find the written agreement and the challan today.", "Have a chartered accountant check why no tax was due.", "File Form No. 160 with a copy of the agreement, and keep proof of the date."]
        : ["Show the agreement, challan and invoice to a chartered accountant.", "Check whether another refund route fits."]).join("</li><li>") + "</li></ul>",
      n: { state: state, last: old ? "" : last, order: order, left: left, fail: fail, ask: ask },
      text: T.strip(verdict) + ". " + sub,
      csv: [["Item", "Value"]].concat(rows, old ? [] : C.map(function (c) { return [c[0], c[1] + " (" + W[c[2]] + ")"]; }))
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
