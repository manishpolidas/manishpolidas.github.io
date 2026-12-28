/* Ways back into the e-filing portal (tools/login_recovery.py quotes the portal's help pages).
   Reads one list, tick boxes and nothing typed. Order of routes: portal OTP (the default one), Aadhaar OTP, bank, demat, net banking, DSC. */
(function () {
  var TB = window.TB, T = TB.T, K = T.data() || {}, SLUG = "efiling-login-recovery";
  var CALL = "Call the portal’s helpdesk: " + K.help + " or " + K.help2 + ". They should not ask for your password or OTP.";
  var OPEN = "Type www.incometax.gov.in yourself. Click Login, enter your user ID and continue.";
  var ROUTES = [
    ["ef", "OTP to the mobile and email on the portal", "Choose “Use e-filing OTP”. Enter your date of birth, then the two OTPs: one from the mobile, one from the email."],
    ["aad", "OTP to your Aadhaar mobile", "Choose “OTP on mobile number registered with Aadhaar”. Enter the OTP."],
    ["bnk", "Code from your bank account", "Choose “Bank Account EVC”. Enter the code sent to the mobile and email your bank has."],
    ["dem", "Code from your demat account", "Choose “Demat Account EVC”. Enter the code sent to the mobile and email the demat account has."],
    ["net", "Net banking", "On the Forgot Password page choose net banking, or go in from your bank’s own site. Then use Change Password in your profile."],
    ["dsc", "Digital signature", "Plug in the token, choose “Upload Digital Signature Certificate” and sign."]
  ];

  function calc(v) {
    var n = { state: "", route: "", count: 0 };
    var p = v.prob || "pick";
    if (p === "pick") return { empty: true, emptySub: "Choose what went wrong.", n: n };
    var rows = [], notes = [], steps = [], verdict, sub;
    var ok = ROUTES.filter(function (r) { return v[r[0]] && !(r[0] === "ef" && p === "oldnum"); }), first = ok[0];
    n.count = ok.length; n.route = first ? first[0] : "help";

    var reset = function () {
      if (!first) { steps.push(CALL); return; }
      steps.push(OPEN, "Check the secure access message is the one you set. Tick it, then click Forgot Password.", first[2], "Set a new password and note the Transaction ID.");
      ok.forEach(function (r, i) { rows.push([i ? "Else try" : "Try first", r[1]]); });
      if (v.hs === "yes") notes.push("You turned on higher security, so the portal shows only the ways you chose. If the first one is missing, try the next.");
      else if (first[0] !== "ef") notes.push("The portal may show only the ways you turned on earlier. If yours is missing, call the helpdesk on " + K.help + ".");
      if (v.net) notes.push("Net banking works only if your bank offers it and your PAN is linked to the account. It may also need to have been turned on in the portal earlier.");
    };

    if (p === "link") {
      n.state = "link";
      verdict = "<em>Don’t open the link</em>";
      sub = "Go to the portal by typing the address yourself. A real problem will show there after you log in.";
      steps.push("Type www.incometax.gov.in and log in there. Look for the message or notice inside.", "Already typed your password on a page from the link? Use Forgot Password on the real portal now.",
        "Then check the mobile, email and bank account in My Profile.", "Gave bank details or an OTP? Call your bank at once.");
      if (first) rows.push(["If you must reset, try", first[1]]);
    } else if (p === "locked") {
      n.state = "locked";
      verdict = "It opens again in <em>" + K.unlock + " minutes</em>";
      sub = "The portal locks after " + K.tries + " wrong tries. You can wait, or use “Unlock your account” on the portal.";
      steps.push("Wait " + K.unlock + " minutes, or use “Unlock your account”.", "Know the password? Log in slowly. Not sure? Reset it as below, so you don’t lock it again.");
      reset();
      notes.push("Did not make those tries yourself? Someone may be guessing. Reset the password.");
    } else if (p === "notreg") {
      n.state = "notreg";
      verdict = "You may need to <em>register first</em>";
      sub = "The portal says this when a PAN has no account. If you had one, it may have been turned off.";
      steps.push("Check that you typed the PAN correctly.", "Never had an account? Type www.incometax.gov.in and click Register. Use your own mobile and email.", "Had one before? " + CALL);
    } else if (p === "nouser") {
      n.state = "nouser";
      verdict = "Your user ID is <em>your PAN</em>";
      sub = "Your Aadhaar number also works if it is linked to your PAN. For a firm or company, it is that firm’s own PAN.";
      steps.push("Look for the PAN on your card, Form 16 or an old return.", "Forgot the password too? Choose “I forgot the password” above.");
    } else {
      n.state = !first ? "help" : p;
      verdict = first ? "Reset it with <em>" + { ef: "an OTP", aad: "your Aadhaar mobile", bnk: "your bank account", dem: "your demat account", net: "net banking", dsc: "your digital signature" }[first[0]] + "</em>"
        : "Call the <em>helpdesk</em>";
      sub = first ? "Try this first: " + first[1].charAt(0).toLowerCase() + first[1].slice(1) + "."
        : "Without any of these, you can’t reset the password yourself. Open “Other ways in” above to check first.";
      if (p === "oldnum") {
        n.state = first ? "oldnum" : "help";
        steps.push("Still know the password? Just log in. The portal’s help says the old number is not needed. Then change it in My Profile.");
        if (v.ef) notes.push("You ticked the portal’s mobile and email, but said they are old. We left that way out.");
      }
      reset();
      if (p === "oldnum") steps.push("Once in, open My Profile and put in your new mobile and email. OTPs go to them to confirm.");
      if (!first) notes.push("Is your PAN linked to Aadhaar, but the Aadhaar mobile is old? Update it at an Aadhaar centre. Then you can use the Aadhaar way.");
    }
    return {
      verdict: verdict, sub: sub, rows: rows, notes: notes,
      next: '<p><b>What to do</b></p><ul class="er-l"><li>' + steps.join("</li><li>") + "</li></ul>",
      n: n, text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
