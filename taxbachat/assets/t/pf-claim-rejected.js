/* PF claim rejected: what to compare, who can fix it, a draft (tools/pf_claim_rejected.py quotes the press notes).
   who: me (correct it online), emp (employer), epfo (PF office), look (find out first). Nothing typed: only choices. */
(function () {
  var TB = window.TB, T = TB.T, SLUG = "pf-claim-rejected";
  var WHY = {
    name: ["my name", "Compare your name in the PF profile, on Aadhaar, on PAN and at the bank. Check every letter, space and initial."],
    dob: ["my date of birth", "Compare your birth date in the PF profile with the one on Aadhaar. Look for the day and month swapped."],
    exit: ["my date of leaving", "Compare the leaving date in the PF profile with your relieving letter and last payslip."],
    bank: ["my bank account", "Check that the account is open and in your name. Compare the account number and IFSC with your passbook."],
    aad: ["my Aadhaar", "Compare your name, birth date and gender in the PF profile with your Aadhaar."],
    img: ["the cheque or passbook image", "See if the site still asks for an image. A press note of April 2025 says online claims no longer need one."],
    amt: ["the amount or my service", "Compare the amount you asked for, and your months as a member, with the current limits."],
    oth: ["a reason I do not understand", "Open the claim status on the PF member site and copy the exact words of the rejection."]
  };

  function calc(v) {
    var w = v.why || "", n = { who: "", draft: "" };
    if (!WHY[w]) return { empty: true, emptySub: "Choose the reason closest to yours.", n: n };
    var YOUR = WHY[w][0].replace(/^my /, "your "), kyc = v.kyc || "ns", old = v.old || "ns", gone = v.emp === "no", prof = w === "name" || w === "dob" || w === "exit", who, verdict, sub, steps = [WHY[w][1]], notes = [];
    if (prof) {
      if (kyc === "yes" && old !== "yes") who = "me";
      else if (kyc === "ns") who = "look";
      else who = gone ? "epfo" : "emp";
    } else if (w === "aad") who = gone ? "epfo" : "emp";
    else if (w === "oth") who = "epfo";
    else who = "me";

    if (w === "amt") {
      verdict = "Check <em>how much you can ask for</em>"; sub = "Nothing may be wrong with your records. The claim may be over the limit, or too early.";
      steps.push('Use the <a href="' + TB.base + 'pf-withdrawal-eligibility-checker/">PF withdrawal checker</a> for your reason.', "Claim again for an amount within the limit.", "Still rejected? Send the complaint below.");
    } else if (w === "oth") {
      verdict = "First, <em>get the exact reason</em>"; sub = "You can’t fix it until you know which record or rule it is about.";
      steps.push("Not clear? Ask the PF office’s help desk, or send the complaint below.", "Then come back and pick the reason.");
    } else if (w === "img") {
      verdict = "The image <em>should not be needed</em>"; sub = "A government note of April 2025 says online PF claims no longer need a cheque or passbook image.";
      steps.push("Check that your bank account shows as verified in your PF profile.", "Claim again online, without the image if the site allows it.", "Rejected for the same reason? Send the complaint below.");
      notes.push("The note is about online claims. We did not find the rule for claims on paper.");
    } else if (w === "bank") {
      verdict = "<em>You</em> can fix this"; sub = "Link the right bank account in your PF profile. Your employer’s approval is no longer needed.";
      steps.push("Add the account number and IFSC on the PF member site, and confirm with an Aadhaar OTP.", "Wait until it shows as verified by the bank.", "Then claim again.");
    } else if (who === "me") {
      verdict = "<em>You</em> can fix this online"; sub = "Your Aadhaar is verified, so you can correct " + YOUR + " yourself. No papers to upload.";
      steps.push("Correct it in your profile on the PF member site.", "Wait until the new detail shows.", "Then claim again.");
      notes.push(old === "ns" ? "If your PF number is from before October 2017, the site may ask for your employer’s confirmation." : "If the site still asks for your employer’s confirmation, follow what it says.");
    } else if (who === "look") {
      verdict = "First, see if <em>your Aadhaar is verified</em>"; sub = "If it is, you can usually correct " + YOUR + " yourself. If not, your employer has to help.";
      steps.push("Log in to the PF member site and look under KYC.", "Then change your answer above to see who can fix it.");
    } else if (who === "emp") {
      verdict = "Ask <em>your employer</em> to approve it"; sub = w === "aad" ? "The employer can approve it if your Aadhaar and PF profile match. If they don’t, it sends the request to EPFO."
        : kyc === "no" ? "Without a verified Aadhaar, the correction goes through your employer. Some requests then go to EPFO." : "For some PF numbers from before October 2017, the employer must confirm the change.";
      steps.push("Start the correction on the PF member site.", "Send your employer the message below, with proof.", "When the new detail shows, claim again.");
      if (w !== "aad" && kyc === "no") notes.push("Link and verify your Aadhaar too. After that you can make most corrections yourself.");
    } else {
      verdict = "Go to <em>the PF office</em>"; sub = "Your employer can’t help, so ask the public relations officer at the PF office that holds your account.";
      steps.push("Take your ID, and proof of the job such as payslips, an appointment letter or a relieving letter.", "Send the complaint below as well, so there is a record.", "When the new detail shows, claim again.");
      if (w !== "aad") notes.push("The press note names this officer for Aadhaar requests when the employer is not available. For other corrections, ask the office what it needs.");
    }
    n.who = who;

    var emp = who === "emp", head = emp ? "A message to your employer" : "A complaint to EPFO, if it is not solved";
    var d = emp ? ["Subject: Please approve a correction in my PF record", "", "Dear [name or HR team],", "", "My PF claim was rejected on [date]. The reason given was: [exact words].",
      "It is about " + WHY[w][0] + ". My PF record shows [what it shows]. It should be [correct detail]. Proof is attached: [list].", "", "I worked with you from [date] to [date].",
      "Please approve my correction request, or tell me in writing what stops you.", "", "Thank you,", "[Your name, employee number]"]
      : ["Subject: PF claim rejected, please help", "", "My PF claim made on [date] was rejected on [date]. The reason shown was: [exact words].", "It is about " + WHY[w][0] + ".",
        "What I have done: [what you checked or corrected, and when].", gone ? "My employer [has closed / does not reply]. I wrote to it on [date]." : "", "", "Please tell me:", "1. which record or rule stopped the claim;",
        "2. what I must correct, and who must approve it;", "3. by which date it will be settled.", "", "Attached: [rejection message, proof]", "[Your name]"].filter(function (l, i) { return l || i !== 5; });
    n.draft = d.join("\n");
    var F = { me: "You", emp: "Your employer", epfo: "The PF office (EPFO)", look: "Depends on your Aadhaar" };
    return {
      verdict: verdict, sub: sub, rows: [["The problem", WHY[w][0].charAt(0).toUpperCase() + WHY[w][0].slice(1)], ["Who acts first", F[who]]], notes: notes,
      html: "<h3>" + head + '</h3><p>Copy it, fill the blanks, and keep only what is true. Never put in a password or OTP.</p><textarea id="pcr-draft" class="pcr-t" readonly aria-label="' + head + '">' + TB.esc(n.draft) +
        '</textarea><p><button type="button" class="btn ghost small" data-copy-from="pcr-draft">Copy</button></p>',
      next: '<p><b>What to do, in order</b></p><ol class="pcr-l"><li>' + steps.join("</li><li>") + "</li></ol>",
      n: n, text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"], ["Who acts first", F[who]]]
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
