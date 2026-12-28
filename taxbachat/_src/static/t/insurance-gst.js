/* GST on an insurance premium. Individual health and life policies are exempt from K.start (tools/insurance_gst.py quotes the sources).
   Around the change, section 14 of the CGST Act: bill, payment and supply. Two of the three on one side of K.start decide. The start of cover stands for the supply,
   and only matters when the bill and the payment are on different sides. The letter leaves [blanks]: no policy number is asked for. */
(function () {
  var TB = window.TB, T = TB.T, Q = TB.eq, M = T.money, K = T.data(), SLUG = "insurance-premium-gst-checker";
  var NAME = { health: "health insurance", life: "life insurance", group: "group insurance", loan: "insurance that came with my loan or card", pa: "insurance", other: "insurance", ns: "insurance" };

  function calc(v) {
    var w = Q.words, S = w(K.start), n = { state: "", gst: "", letter: "", after: "" }, kind = v.igk || "";
    var no = function (s) { return { empty: true, emptySub: s, n: n }; };
    if (!kind) return no("Choose the kind of policy.");
    var pay = v.igp || "", bill = v.igi || "", start = v.igs || "";
    var bad = [[pay, "the date you paid"], [bill, "the date on the bill"], [start, "the date the cover started"]].filter(function (x) { return x[0] && (!Q.valid(x[0]) || Q.before(x[0], K.gst)); })[0];
    if (bad) return no("Check " + bad[1] + ". GST began on " + w(K.gst) + ".");
    var amt = Math.max(0, +v.iga || 0), shown = amt > 0 || v.igb === "yes" ? "yes" : v.igb === "no" ? "no" : "ns";
    var money = amt ? "<em>" + M(amt) + "</em>" : "<em>GST</em>";
    var rows = [], notes = [], hint = "", verdict, sub, steps = [], letter = true, asks = [];
    var indiv = kind === "health" || kind === "life";
    var after = function (d) { return !Q.before(d, K.start); };

    if (indiv) {
      if (!pay && !bill) {
        n.after = "assumed";
        notes.push("No bill or payment date was given, so both are taken as on or after " + S + ".");
      } else {
        var p = pay || bill, b = bill || pay;
        if (!pay || !bill) notes.push("Only one of the two dates was given. The bill and the payment are taken as the same day.");
        if (after(p) && after(b)) n.after = "yes";
        else if (!after(p) && !after(b)) n.after = "no";
        else if (!start) return no("Enter the date this cover started. The bill and the payment are on different sides of " + S + ".");
        else n.after = after(start) ? "maybe-yes" : "maybe-no";
        if (n.after.indexOf("maybe") === 0) {
          hint = "<b>Your dates are mixed.</b> The bill and the payment are on different sides of " + S + ". The law then looks at the day the insurance was given. It does not say which day that is, so this uses the start of cover. Ask the insurer to confirm.";
          if (!after(p)) notes.push("A government answer of September 2025 says an advance paid before that day has the old rate. It does not deal with a bill and cover that both come later. The Act looks at all three dates.",
            "If your money reached the insurer’s bank more than four working days after the change, the later date counts as the payment date.");
        }
      }
      if (n.after === "no" || n.after === "maybe-no") {
        n.state = "old"; n.gst = "yes";
        verdict = n.after === "no" ? "The <em>old rate</em> stands: GST was due on this premium" : "The <em>old rate</em> likely stands on this premium";
        sub = "The rate was " + K.old + "%. The exemption began on " + S + ", and it is not for earlier premiums.";
        if (kind === "life") notes.push("On policies that also save or invest, GST was often charged on only part of the premium, so the bill can show less than " + K.old + "%.");
        letter = n.after === "maybe-no";
        steps.push("Keep the bill with your papers.", "Check your next renewal. It should have no GST.");
      } else {
        n.gst = "no";
        var likely = n.after === "maybe-yes" ? " likely" : "";
        n.state = shown === "yes" ? "wrong" : shown === "no" ? "right" : "none";
        verdict = shown === "yes" ? money + " should" + likely + " not be on this bill" : shown === "no" ? "Your bill is right: <em>no GST</em>" : "This bill should" + likely + " have <em>no GST</em>";
        sub = (kind === "health" ? "Health cover" : "Life cover") + " you buy for yourself or your family is free of GST from " + S + ".";
        letter = shown !== "no";
        if (shown === "yes") steps.push("Not paid yet? Ask for a corrected bill before you pay. Do not let the cover lapse while you wait.", "Already paid? Send the letter and ask for the GST back.", "Check that it is not a group policy. The bill or policy paper should say.");
        else if (shown === "no") steps.push("Compare the premium with last year’s premium before GST. If it rose, ask why.");
        else steps.push("Look for a line called GST, CGST, SGST or IGST on the bill.", "If you find one, come back and enter the amount.");
      }
    } else if (kind === "group" || kind === "other") {
      n.state = kind; n.gst = "can";
      verdict = "GST <em>can be charged</em> on this policy";
      sub = kind === "group" ? "The exemption is for policies where the insured is not a group." : "The exemption is only for individual health and life policies.";
      if (shown === "no") notes.push("Your bill shows no GST. It may be inside the total, or this policy may be free under another rule. Ask if you want to be sure.");
      if (kind === "group") {
        steps.push("Check the policy paper: who holds the policy, and does it say “group”?", "If you bought it yourself for your own family, choose Health or Life above.", "Ask your employer or association who pays the GST.");
        notes.push("Some government schemes and the armed forces’ group funds are free of GST under other rules.");
      } else steps.push("Check the GST rate on the bill, and that the insurer’s GST number is printed.");
      letter = kind === "group";
    } else {
      n.state = "ask"; n.gst = "ask";
      verdict = "<em>Ask the insurer</em>: is this an individual or a group policy?";
      sub = kind === "pa" ? "We found no official answer for this kind of cover. If the insurer treats it as individual health insurance, it should have no GST from " + S + "."
        : "An individual health or life policy has no GST from " + S + ". Group cover can have it.";
      if (kind === "loan") steps.push("Look at who holds the policy. If it is the bank or lender, and you are a member, it is likely a group policy.", "If you did not agree to this cover, see the page on forced insurance below.");
      steps.push("Send the letter below.", "When you have the answer, come back and pick the right kind above.");
    }

    if (amt) rows.push(["GST on the bill", amt]);
    if (n.state === "wrong") rows.push(["GST to ask back, if you paid it", amt || "The GST on the bill"]);
    if (bill) rows.push(["Bill", w(bill)]);
    if (pay) rows.push(["Payment", w(pay)]);
    if (start) rows.push(["Cover started", w(start)]);
    if (indiv) rows.push(["No GST from", S]);

    if (letter) {
      var X = ["To: Customer service / Grievance officer, [name of insurer]", "Date: [date]", "", "Subject: GST on my premium, policy no. [policy number]", "", "Dear Sir or Madam,", "",
        "I have " + (NAME[kind] || "insurance") + " with you. " + (bill ? "The bill is dated " + w(bill) + "." : "The bill is dated [date].") + (pay ? " The payment date is " + w(pay) + "." : "") + (start ? " This cover started on " + w(start) + "." : "") +
          (shown === "yes" ? " It shows GST of " + (amt ? M(amt) : "[amount]") + "." : ""), ""];
      if (indiv) X.push("I bought this policy for myself or my family. As I understand it, individual " + kind + " insurance is free of GST from " + S + ".", "");
      if (n.state === "ask" || kind === "group") asks.push("is this an individual policy or a group policy, and who is the policyholder");
      if (n.state === "wrong") asks.push("tell me why GST was charged, and under which rule", "send me a corrected bill without GST", "return the GST if I have already paid it, and tell me the date");
      else asks.push("does this bill have any GST in it, and how much", "at what rate, on what amount and under which rule");
      if (n.after.indexOf("maybe") === 0) asks.push("which date did you treat as the date of supply, and why");
      X.push(n.state === "wrong" ? "Please do these things and reply in writing:" : "Please tell me in writing:");
      asks.forEach(function (a, i) { X.push("(" + "abcdef".charAt(i) + ") " + a + (i === asks.length - 1 ? "." : ";")); });
      X.push("", "I attach a copy of the bill.", "", "Yours faithfully,", "[Your name]", "[Phone or email]");
      n.letter = X.join("\n");
    }
    return {
      verdict: verdict, sub: sub, rows: rows, hint: hint, notes: notes,
      html: n.letter ? "<h3>A letter to edit</h3><p>Your own words to the insurer. Fill the blanks, and keep only what is true.</p>" +
        '<div class="ig-s" id="ig-msg">' + TB.esc(n.letter) + '</div><p><button type="button" class="btn ghost small" data-copy-from="ig-msg">Copy the letter</button></p>' : "",
      next: '<p><b>What to do</b></p><ul class="ig-l"><li>' + steps.join("</li><li>") + "</li></ul>",
      n: n, text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
