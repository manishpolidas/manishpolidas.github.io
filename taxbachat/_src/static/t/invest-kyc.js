/* Investor KYC on hold (tools/invest_kyc.py quotes the SEBI circulars). Answers: sell, add (same fund), other (new fund or broker).
   Values: yes | check (should be allowed, after checks) | ask | no. No names or numbers are asked for. */
(function () {
  var TB = window.TB, T = TB.T, K = T.data() || {}, SLUG = "investor-kyc-on-hold";
  var WORD = { yes: "Yes", check: "Yes, after checks", ask: "Ask in writing", papers: "With more papers", no: "Not until fixed" };
  var link = function (s, w) { return '<a href="' + TB.base + s + '/">' + w + "</a>"; };

  function calc(v) {
    var ks = v.ks || "pick", n = { state: "", sell: "", add: "", other: "", fixes: 0, draft: "" };
    if (["hold", "rej", "reg", "val", "none", "un"].indexOf(ks) < 0) return { empty: true, emptySub: "Choose the KYC status you see.", n: n };
    var old = v.old || "yes", out = v.nri === "out", stop = ks === "hold" || ks === "rej", notes = [], fix = [], hint = "", verdict, sub;
    n.state = ks;
    if (ks === "val") { n.sell = n.add = n.other = "yes"; }
    else if (ks === "reg") { n.sell = "yes"; n.add = "yes"; n.other = "papers"; }
    else if (stop) { n.sell = old === "yes" ? "check" : old === "no" ? "no" : "ask"; n.add = n.other = "no"; }
    else if (ks === "none") { n.sell = old === "yes" ? "check" : "ask"; n.add = "ask"; n.other = "papers"; }

    // what to fix, the likeliest first
    var what = [];
    if (v.lnk === "no") { fix.push(link("pan-aadhaar-link-guide", "Link your PAN to Aadhaar") + ", then tell the fund or broker. They do not always find out on their own."); what.push("PAN not linked to Aadhaar"); }
    else if (v.lnk === "un") fix.push(link("pan-aadhaar-link-guide", "Check if your PAN is linked to Aadhaar") + " on the income tax website.");
    if (v.nam === "no") { fix.push("Make the name the same on PAN and Aadhaar. " + link("name-mismatch-checker", "See what to correct") + ". Then give copies of both."); what.push("name not the same on my papers"); }
    if (v.adr === "no") { fix.push("Give a fresh address proof. One address, current or permanent, is enough."); what.push("address proof out of date"); }
    if (v.mob === "no") { fix.push("Update your mobile number, and confirm it by OTP only inside the fund’s or broker’s own site or app."); what.push("mobile number not checked"); }
    if (v.em === "no") {
      if (old === "yes") notes.push("Your email is not checked. For people investing on or before " + K.old + ", SEBI treats the email as optional, so it should not be the only reason for a hold.");
      else { fix.push("Confirm your email too, from the fund’s or broker’s own site."); what.push("email not checked"); }
    }
    if (["nam", "adr", "mob", "em"].some(function (k) { return v[k] === "un"; })) fix.push("Ask which of your name, address, mobile and email is not checked.");
    n.fixes = fix.length; n.what = what.join("; ");

    if (ks === "val") {
      verdict = "Your KYC is <em>fine</em>";
      sub = "Nothing should be blocked because of KYC. If the company still says so, ask for the reason in writing.";
      if (what.length) notes.push("You marked a problem in your details. It may not matter today, but it is easier to fix now.");
    } else if (ks === "reg") {
      verdict = "You can <em>go on where you are</em>";
      sub = "Your present fund or broker can usually keep serving you. A new one will ask for more papers until your KYC is “Validated”.";
      if (v.lnk === "no") notes.push("If your PAN has stopped working because it is not linked, the company may treat it as not valid. Then more can be blocked. Link it first.");
      notes.push("This is SEBI’s answer for a missing PAN and Aadhaar link. If something else is not checked, the fund’s website should say what you can do.");
    } else if (stop) {
      verdict = n.sell === "check" ? "New money is blocked. <em>Selling should be allowed</em>" : n.sell === "no" ? "All transactions are <em>blocked for now</em>" : "New money is blocked. <em>Ask about selling</em>";
      sub = n.sell === "check" ? "You were investing on or before " + K.old + ", so SEBI says you can still sell or redeem, after the company’s own checks."
        : n.sell === "no" ? "You can’t buy or sell until the detail that failed is fixed. Your units stay yours." : "If you were investing on or before " + K.old + ", SEBI says you can still sell. Look for an old statement.";
      hint = "Need this money soon? Start today. Do not wait for the day you want to sell.";
      if (n.sell === "check") notes.push("SEBI also told funds in April 2024 to say that all transactions are on hold for this status. If you are refused, ask for the reason in writing and mention question 45 of SEBI’s KYC questions of May 2024.");
      if (ks === "rej") fix.unshift("Ask why the papers were rejected, and give them again.");
    } else if (ks === "none") {
      verdict = "First find out <em>if you have a record</em>";
      sub = "It may be with another KYC agency. If there is none, you need to do KYC once, through a fund or broker.";
      fix.unshift("Ask your fund or broker which KRA has your record.");
      if (old === "yes") notes.push("If you already hold units, SEBI says an investor from on or before " + K.old + " whose details can’t be checked must still be allowed to sell, after the company’s checks.");
    } else {
      verdict = "First <em>check your status</em>";
      sub = "Use the link on your fund’s or broker’s own website. Then come back and choose what it shows.";
      fix.unshift("Type the fund’s or broker’s address yourself and look for “KYC status”.");
    }
    if (ks !== "val" && ks !== "un" && !what.length) fix.push("Ask exactly which detail failed. From " + K.now + " the KYC agency must tell the company this, detail by detail.");
    if (out) notes.push("You live outside India. SEBI has separate KYC steps for you since 4 November 2026, and a record can be used with a new company even if not every detail is checked. So ask your fund or broker what applies to you.");
    if (v.lnk === "ex") notes.push("If you do not have to link PAN and Aadhaar, tell the company why. Its record may not show it.");
    fix.push("Never use a link from a message. Never share an OTP or your screen.");

    var rows = n.sell ? [["Sell or redeem", WORD[n.sell]], ["Put more money in", WORD[n.add]], ["Use a new fund or broker", WORD[n.other]]] : [];
    var L = [];
    if (ks !== "val" && ks !== "un") {
      var shown = { hold: "On hold", rej: "Rejected", reg: "Registered, not validated", none: "No record found" }[ks];
      L = ["To: [customer care of the fund or broker]", "Date: [date]", "", "Subject: My KYC status", "", "My KYC status shows: " + shown + ".", ""];
      if (what.length) L.push("What I think needs fixing: " + what.join("; ") + ".", "");
      L.push("Please tell me in writing:", "- which detail is not verified (PAN, name, address, mobile or email);", "- which paper you need, and where on your own website I can give it;",
        "- the date you will send it to the KYC registration agency;");
      if (n.sell === "check") L.push("- that I can sell or redeem in the meantime. I have been investing since on or before " + K.old + ". SEBI’s KYC questions of May 2024 (question 45) say such clients shall be allowed to exit, subject to your checks.");
      else L.push("- what I can and cannot do until then.");
      L.push("", "I have not put my PAN, Aadhaar or folio number here. Please do not send me a link by SMS or WhatsApp.", "", "[Your name]");
    }
    n.draft = L.join("\n");
    return {
      verdict: verdict, sub: sub, rows: rows, hint: hint, notes: notes,
      html: L.length ? '<h3>A message to edit</h3><p>Your own words. Fill the blanks, and keep only what is true.</p><textarea id="ik-draft" class="ik-m" readonly aria-label="A message to the fund or broker">' + TB.esc(n.draft) +
        '</textarea><p><button type="button" class="btn ghost small" data-copy-from="ik-draft">Copy</button></p>' : "",
      next: '<p><b>What to fix</b></p><ul class="ik-l"><li>' + fix.join("</li><li>") + "</li></ul>",
      n: n, text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
