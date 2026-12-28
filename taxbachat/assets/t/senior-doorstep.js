/* Bank services at home (tools/senior_doorstep.py quotes the RBI paragraphs). K = RULE: age (70), reply (30), b: what was read for each kind of bank.
     fit: yes, near (exactly 70), paper (no certificate yet), no. duty: 1 asked by RBI, 2 asked but no age or services named, 0 the bank's choice.
   No names or numbers are asked for: the letter leaves [blanks]. */
(function () {
  var TB = window.TB, T = TB.T, K = T.data() || {}, SLUG = "senior-doorstep-banking";
  var WANT = [["cout", "cash brought home from my account"], ["cin", "cash picked up and put in my account"], ["chq", "cheques picked up"], ["dd", "a demand draft brought home"],
    ["kyc", "my KYC papers picked up"], ["life", "my life certificate taken at home"]];

  function calc(v) {
    var n = { fit: "", duty: 0, want: 0, state: "", draft: "" }, age = v.age || "pick", ill = v.ill || "none", st = v.st || "new";
    if (["over", "at", "under"].indexOf(age) < 0) return { empty: true, emptySub: "Choose the person’s age.", n: n };
    var ns = v.bank === "ns" || !K.b[v.bank || "com"], B = K.b[ns ? "com" : v.bank || "com"], cert = ill === "cert" || ill === "eye";
    var fit = age === "over" || cert ? "yes" : ill === "nocert" ? "paper" : age === "at" ? "near" : "no";
    var L = WANT.filter(function (w) { return v[w[0]]; }).map(function (w) { return w[1]; });
    var state = B.duty === 0 ? "choice" : B.duty === 2 ? "local" : fit;
    n = { fit: fit, duty: B.duty, want: L.length, state: state, draft: "" };

    var S = {
      yes: ["Yes, they are in the group RBI asks banks to <em>serve at home</em>", "RBI tells the bank to make “concerted efforts” to do this. It is not a must at every branch, so ask if yours is on the bank’s list."],
      near: ["At " + K.age + ", <em>ask the bank</em>", "RBI’s rule is for people “more than " + K.age + " years of age”. It does not say if someone who is " + K.age + " now counts."],
      paper: ["Likely yes, <em>once a doctor certifies it</em>", "RBI’s rule covers a long illness or a disability at any age, if it is medically certified. Get the certificate first."],
      no: ["RBI’s rule <em>does not name them</em>, but you can still ask", "It is for people over " + K.age + ", or with a certified illness or disability. A bank may offer home visits to others too."],
      local: ["Yes, this bank should <em>have home visits for seniors</em>", "RBI tells local area banks to offer them to seniors and people with a disability. It gives no age and no list of services, so ask the bank for both."],
      choice: ["Home visits are <em>this bank’s choice</em>", "RBI lets co-operative banks offer them, but does not tell them to. Ask if yours does."]
    }[state];

    var who = [];
    if (age === "over") who.push("over " + K.age); else if (age === "at") who.push("age " + K.age);
    if (ill === "cert") who.push("certified illness or disability"); if (ill === "eye") who.push("cannot see well"); if (ill === "nocert") who.push("illness or disability, not yet certified");
    var rows = [["Why they can ask", who.length ? who.join(", ") : "No reason in RBI’s rule"], ["RBI asks this bank to", B.duty ? "Offer it, publish charges" : "Nothing: its choice"],
      ["Charge for a visit", "Ask the bank"], ["Days to wait", "Ask the bank"]];

    var notes = ["We found no charge and no time limit for a visit in RBI’s rules. Each bank sets its own."], steps = [];
    if (ns) notes.push("You were not sure of the kind of bank, so this uses the rule for government and private banks. A co-operative bank is different. The passbook or website will say.");
    if (B.soft && age !== "under") notes.push("RBI tells banks to go easier on seniors and pensioners when they charge for basic services. It does not say if a home visit is one, so ask for a lower charge.");
    if (B.gen && v.cout) notes.push("Cash is not brought on a phone call alone. Ask which secure way to use, such as a cheque or net banking.");
    if (B.gen && v.cin) notes.push("Get a receipt for cash picked up. It must reach the account the same day or the next working day.");
    if (B.gen && v.dd) notes.push("A draft is paid for from the account, by a written request or cheque. It can’t be paid for with cash given at the door.");
    if (B.gen) notes.push("Home visits are only for customers whose KYC is in order." + (v.kyc ? " If KYC is what you need done, say so when you ask." : ""));
    if (B.sign && (cert || ill === "nocert")) notes.push("If the person can’t sign or go to the bank, a thumb impression or mark with two witnesses can be used, and someone else can collect the cash. Ask the branch.");

    if (ill === "nocert") steps.push("Get a certificate from a doctor that names the illness or disability.");
    if (st === "new") {
      steps.push(B.duty ? "Find the bank’s home visit page. Look for your branch and the charges." : "Ask the branch if it has a home visit scheme, and what it costs.");
      steps.push("Give the letter above to the branch, or email it. Keep a stamped copy or the request number.");
      steps.push("Ask for the day, the visitor’s name and the charge before anyone comes.");
    } else {
      steps.push("Send the letter above as a complaint. Note the complaint number and the date.");
      if (st === "no" && B.duty) steps.push("If your branch is not on the list, ask for the nearest one that is.");
      steps.push("No reply in " + K.reply + " days, or an answer that does not solve it? <a href=\"" + TB.base + "bank-complaint-escalation/?about=" + (st === "chg" ? "chg" : "oth") + "\">See when you can go to the RBI Ombudsman</a>. It is free.");
    }

    // The letter: only what the rule for this kind of bank says.
    var why = age === "over" ? "I am more than " + K.age + " years old" + (cert ? ", and " + (ill === "eye" ? "I cannot see well" : "I have an illness or disability certified by a doctor") : "") + "."
      : ill === "eye" ? "I cannot see well, and it is hard for me to come to the branch." : ill === "cert" ? "I have an illness or disability certified by a doctor. A copy is attached." : ill === "nocert" ? "I have an illness or disability. [Attach the doctor’s certificate when you have it.]"
      : age === "at" ? "I am " + K.age + " years old, and it is hard for me to come to the branch." : "It is hard for me to come to the branch because [reason].";
    var rule = state === "yes" ? "RBI’s Responsible Business Conduct Directions, 2025 ask banks to make concerted efforts to give basic services at home to people like me, and to publish the branches and the charges."
      : B.duty ? "RBI’s Responsible Business Conduct Directions, 2025 ask banks to have a policy on services at home for seniors and people with a disability, and to publish the branches and the charges." : "";
    var bad = { none: "I asked for this on [date] and have had no clear answer.", no: "I asked for this on [date]. I was told no, because [reason given].", chg: "I was charged ₹[amount] on [date]. I had been told ₹[amount]." }[st];
    var ask = st === "chg" ? ["show me the published charge for this service;", "return anything taken above it;"] : ["tell me if this branch gives this service, and if not, the nearest one that does;", "tell me the charge for each visit, with GST, and if it is lower for a senior or a person with a disability;",
      "tell me the least and most cash for one visit, and how I should make each request;", "tell me the day you will come, and how I can check the visitor’s identity;"];
    n.draft = ["To: The Branch Manager, [name of bank and branch]", "Date: [date]", "", "Subject: " + (st === "new" ? "Request for bank services at home" : "Complaint about bank services at home"), "", "I have an account at your branch. " + why, "",
      "I need these at home:"].concat(L.length ? L.map(function (x) { return "- " + x; }) : ["- [say what you need]"], [""], bad ? [bad, ""] : [], rule ? [rule, ""] : [], ["Please:"], ask.map(function (x) { return "- " + x; }),
      ["- give me a " + (st === "new" ? "request" : "complaint") + " number and a written answer.", ""], bad ? ["If this is not settled in " + K.reply + " days, I will take it to the RBI Ombudsman.", ""] : [],
      ["[Name of the account holder]", "[Address and phone number]", "[Signature]"]).join("\n");

    var head = st === "new" ? "Your letter to the bank" : "Your complaint to the bank";
    return {
      verdict: S[0], sub: S[1], rows: rows, notes: notes,
      html: "<h3>" + head + '</h3><p>Copy it, fill the blanks, and keep only what is true.</p><textarea id="sd-draft" class="sd-m" readonly aria-label="' + head + '">' + TB.esc(n.draft) +
        '</textarea><p><button type="button" class="btn ghost small" data-copy-from="sd-draft">Copy</button></p>',
      next: '<p><b>What to do</b></p><ul class="sd-l"><li>' + steps.join("</li><li>") + "</li></ul>",
      n: n, text: T.strip(S[0]) + ". " + S[1], csv: [["Item", "Value"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
