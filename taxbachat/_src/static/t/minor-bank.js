/* A child's bank account (tools/minor_bank.py quotes the RBI paragraphs). K = AGE: self (10), major (18).
     stage: young (under K.self), teen (K.self up to K.major), adult. Adult from the start of the 18th birthday (Majority Act, section 3). */
(function () {
  var TB = window.TB, T = TB.T, Q = TB.eq, K = T.data() || {}, SLUG = "minor-bank-account-rules";
  // The birthday in the year they turn n. Born 29 February: 1 March when that year has none.
  function bday(dob, n) { var s = (+dob.slice(0, 4) + n) + dob.slice(4); return Q.valid(s) ? s : s.slice(0, 4) + "-03-01"; }

  function calc(v) {
    var n = { stage: "", who: "", ten: "", adult: "", draft: "" }, no = function (s) { return { empty: true, emptySub: s, n: n }; };
    var dob = v.dob || "", today = Q.today(), w = Q.words, stage = { u10: "young", teen: "teen", adult: "adult" }[v.age] || "", d10 = "", d18 = "";
    if (dob) {
      if (!Q.valid(dob) || Q.before(dob, "1920-01-01")) return no("Check the date of birth.");
      if (Q.before(today, dob)) return no("Check the date of birth: it is after today.");
      d10 = bday(dob, K.self); d18 = bday(dob, K.major);
      stage = Q.before(today, d10) ? "young" : Q.before(today, d18) ? "teen" : "adult";
    }
    if (!stage) return no("Choose the child’s age.");
    var acc = v.acc || "new", kid = v.run === "kid", grd = v.grd || "fa", use = v.use || "gift", have = acc !== "new";
    var who = stage === "adult" ? "self" : stage === "young" ? "guardian" : kid ? "maybe" : "guardian";
    n = { stage: stage, who: who, ten: d10, adult: d18, draft: "" };

    var verdict, sub, notes = [], steps = [], qs = [];
    if (stage === "adult") {
      verdict = have ? "Now an adult: <em>update the account</em>" : "An adult can open an account <em>alone</em>";
      sub = have ? "The bank needs a new signature, a new photo and KYC papers from the account holder." : "The rules for children no longer apply. Take identity and address proof, a photo, and PAN.";
      if (have) {
        steps.push("Go to the bank with Aadhaar or other identity and address proof, PAN and a photo.");
        steps.push("Give a new signature, and say how the account will be run from now on.");
        if (acc === "par") steps.push("Check the balance together. The account holder confirms it to the bank.");
        steps.push("Ask if the card, net banking and mobile number need to change.");
        qs = ["which form and papers you need to update the account, now that I am an adult;", "if any payment, card or net banking will stop until this is done;", "the date by which it will be finished."];
      } else steps.push("Ask for a Basic Savings Bank Deposit account if you do not want a minimum balance.");
    } else {
      if (who === "guardian") {
        verdict = have && acc === "par" ? "A parent or guardian <em>keeps running it</em>" : "Yes. A <em>parent or guardian</em> runs it";
        sub = stage === "young" ? (kid || acc === "kid" ? "Under " + K.self + ", a child can’t run an account alone. The account is in the child’s name, and the adult signs." : "The account is in the child’s name, and the adult signs. There is no lowest age.")
          : "This is allowed until the child is " + K.major + ".";
        if (stage === "young" && acc === "kid") notes.push("You said the child runs it. Below " + K.self + " that is not allowed, so ask the bank who is named as guardian.");
      } else {
        verdict = have && acc === "kid" ? "The child can <em>keep running it</em> on the bank’s terms" : "Yes, <em>if the bank agrees</em>";
        sub = "From age " + K.self + ", a bank may let a child run an account alone. Each bank sets its own age and money limit.";
        qs = ["the age from which a child can run an account alone;", "the most money it can hold, and any limit on taking money out;", "if a card, cheque book or net banking is given, and the daily limits;", "if there is a minimum balance or yearly charge."];
        if (acc !== "kid") steps.push("Ask the bank for its age and money limits in writing. It must tell you its terms.");
        if (acc !== "kid") steps.push("If it says no, a parent can run the account for now.");
      }
      if (who === "guardian") {
        if (grd === "mo") notes.push("The mother can sign as guardian for a savings account or fixed deposit, even when the father is alive.");
        if (grd === "rel") notes.push("RBI’s rule speaks of a natural or legal guardian. A grandparent or other relative may need proof of being the legal guardian. It is easier if a parent signs.");
        if (grd === "law") steps.push("Take the court order or other proof that you are the guardian.");
        if (!have) qs = ["the papers you need for the child and for me as guardian;", "if there is a minimum balance or yearly charge, and if you can open a Basic Savings Bank Deposit account instead;", "if a card is given, and who can use it;", "what happens when the child turns " + K.major + "."];
      }
      if (!have) steps.push("Take the child’s birth certificate, Aadhaar if there is one, photos, and the adult’s identity proof. Ask the bank what else it needs.");
      steps.push(d18 ? "Mark " + w(d18) + ". The child is an adult that day, and the account must be updated." : "At " + K.major + ", go to the bank with a new signature, photo and KYC papers.");
    }

    if (stage !== "adult") {
      notes.push(use === "work" ? "Pay for the child’s own work or talent is usually the child’s own income. Interest it earns in the bank can still count as a parent’s." :
        use === "sch" ? "Check the scholarship or scheme letter. It may say which kind of account is needed. Bank interest is still usually added to a parent’s income." :
        "Interest is usually added to the income of the parent who earns more, whoever gave the money.");
    } else notes.push("From the " + K.major + "th birthday, interest is the account holder’s own income.");
    if (dob && v.age && v.age !== "pick" && { u10: "young", teen: "teen", adult: "adult" }[v.age] !== stage) notes.push("We used the date of birth, which gives a different age from the one you chose.");
    if (dob && dob.slice(5) === "02-29") notes.push("Born on 29 February: we use 1 March in years that have no such day. Check it with the bank.");

    var rows = [["Who can run it", who === "self" ? "The account holder" : who === "guardian" ? "A parent or guardian" : "The child, if the bank agrees"]];
    if (stage !== "adult") rows.push(["Going below zero", "Never allowed"], ["Card, cheque book, net banking", "The bank decides"]);
    if (stage === "young" && d10) rows.push(["Can ask to run it alone from", w(d10)]);
    if (d18) rows.push([stage === "adult" ? "Became an adult on" : "Becomes an adult on", w(d18)]);

    if (qs.length) {
      n.draft = ["To: The Branch Manager, [name of bank and branch]", "", "Subject: " + (stage === "adult" ? "My account was opened when I was a child" : "Account for a child"), "",
        stage === "adult" ? "I have turned " + K.major + ". My account was opened when I was a child." : who === "maybe" ? "My child is " + K.self + " or older and would like to run a savings account alone." : "I would like to open an account for my child and run it as guardian.",
        "Please tell me:"].concat(qs.map(function (q) { return "- " + q; }), ["", "I have not put any account or Aadhaar number here.", "", "[Your name]"]).join("\n");
      if (have && who === "maybe") n.draft = n.draft.replace("would like to run a savings account alone", "runs a savings account alone");
    }
    return {
      verdict: verdict, sub: sub, rows: rows, notes: notes,
      html: n.draft ? '<h3>Questions for the bank</h3><p>Fill the blanks, or just ask these at the counter.</p><textarea id="mb-draft" class="mb-m" readonly aria-label="Questions for the bank">' + TB.esc(n.draft) +
        '</textarea><p><button type="button" class="btn ghost small" data-copy-from="mb-draft">Copy</button></p>' : "",
      next: '<p><b>What to do</b></p><ul class="mb-l"><li>' + steps.join("</li><li>") + "</li></ul>",
      n: n, text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
