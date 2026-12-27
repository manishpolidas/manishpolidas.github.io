/* Claiming a bank account or locker after a death (tools/bank_claim_after_death.py quotes the RBI paragraphs).
   Route: court order, then nominee or survivor, then dispute, will, and the limit. The 15 days leave out the day the papers were given. */
(function () {
  var T = TB.T, Q = TB.eq, K = T.data(), SLUG = "bank-claim-after-death";
  var days = function (n) { return n + (n === 1 ? " day" : " days"); };
  var ul = function (a) { return '<ul class="bc-l"><li>' + a.join("</li><li>") + "</li></ul>"; };
  var BASE = ["The bank’s claim form, signed", "Death certificate", "ID and address proof of each person claiming"];
  var NOOBJ = "A no-objection letter from any heir who is not claiming";
  var BOND = "A bond of indemnity, signed by those claiming";
  var AFF = "A legal heir certificate. Or a sworn affidavit about the heirs, by someone who knows the family, is not claiming, and is acceptable to the bank";

  function calc(v) {
    var no = function (s) { return { empty: true, emptySub: s, n: { route: "", due: "", late: null, pay: null } }; };
    var kind = v.bc_kind || "dep", how = v.bc_how || "", lock = kind === "lock", gd = v.bc_gd || "", sd = v.bc_sd || "", today = Q.today();
    if ([gd, sd].some(function (s) { return s && !Q.valid(s); })) return no("Check the dates.");
    if (kind === "gov") return {
      verdict: "This scheme has <em>its own rules</em>",
      sub: "The bank claim rules on this page do not cover PPF, the senior citizen scheme and other government savings schemes, even when a bank holds the account.",
      next: "<p><b>What to do</b></p>" + ul(["Ask the bank or post office that holds the account for the scheme’s death claim form.", "Take the death certificate, the passbook and your ID.",
        "If a nominee was named, the nominee applies. If not, ask what papers the heirs need for that amount."]),
      n: { route: "gov", due: "", late: null, pay: null }
    };
    if (!how) return no("Choose who is named on the account.");
    var bal = v.bc_bal || 0;
    if (bal < 0) return no("Check the total in the accounts.");
    if (sd && !gd) return no("Enter the date the bank had every paper.");
    if (sd && Q.before(sd, gd)) return no("Check the dates: the bank can’t have paid before it had the papers.");
    var named = how === "nom" || how === "sur", will = v.bc_will === "yes", disp = v.bc_disp === "yes", ord = v.bc_ord === "yes";
    var base = v.bc_bank === "coop" ? K.limCoop : K.lim, lim = Math.max(base, v.bc_lim || 0), route, verdict, sub, papers, alt = null, notNeed = "", notes = [], rows = [];
    if (!named && !lock && !will && !disp && !ord && !(bal > 0)) return no("Enter the total in the accounts.");

    if (ord) {
      route = "hold"; verdict = "The bank must <em>wait for the court</em>";
      sub = "While a court order stops the payment, the bank cannot " + (lock ? "open the locker for you" : "pay") + ". Speak to a lawyer about the order first.";
      papers = BASE.concat(["The later court order that lets the bank go ahead"]);
    } else if (named) {
      route = "named"; verdict = "You should need <em>only three papers</em>";
      sub = how === "nom" ? "A nominee is named, so the bank follows the short route" + (lock ? "." : ", whatever the amount.") : "A survivor clause lets the bank " + (lock ? "follow that instruction" : "pay the joint holder, whatever the amount") + ".";
      papers = BASE.slice(0, 2).concat(["Your own ID and address proof"]);
      notNeed = "The bank should not ask for a succession certificate, probate" + (lock ? " or a bond of indemnity, unless something is wrong with the nomination." : ", a bond of indemnity or a guarantor.");
      notes.push("The bank " + (lock ? "gives access" : "pays") + " to you as a trustee for the legal heirs. It does not settle who owns the " + (lock ? "contents" : "money") + " in the end.");
      if (how === "nom") notes.push(lock ? "If the locker was a joint one, a living holder may have to be present too." : "In a joint account, the nominee can claim only after all the holders have died.");
      if (disp) notes.push("A disagreement in the family does not by itself take away the short route. A court order would. Think about seeing a lawyer before you " + (lock ? "remove" : "spend") + " anything.");
      if (will) notes.push("A will does not change these papers, but it can decide who the " + (lock ? "contents" : "money") + " should go to.");
    } else if (disp) {
      route = "dispute"; verdict = "A <em>court paper</em> is needed first";
      sub = "When heirs or people in a will disagree, the bank acts on a court paper.";
      papers = BASE.concat(["One of these, as fits the case: probate of the will, letter of administration, succession certificate, or a court order"]);
      if (!lock) notNeed = "The bank should not insist on a guarantor.";
      notes.push("If the family can agree in writing, the simpler route may open again.");
    } else if (will) {
      route = "will"; verdict = "The bank can ask for <em>probate</em>";
      sub = "Probate is a court’s confirmation of the will. Ask the bank first: it may accept a will nobody disputes without it.";
      papers = BASE.concat(["Probate of the will, or a letter of administration"]);
      alt = BASE.concat(["The will", NOOBJ], lock ? [AFF, "A bond of indemnity with a valuation of the contents, before you take them"] : [BOND]);
      notes.push("The bank must be satisfied that the will is genuine and that nobody disputes it. Accepting it without probate is the bank’s choice.");
      notes.push("Someone in the will who is not an heir must give papers too.");
      if (!lock) notNeed = "The bank should not insist on a guarantor.";
    } else if (lock) {
      route = "simple"; verdict = "You should <em>not need a court paper</em>";
      sub = "No nominee, no will and no dispute: the bank follows its simpler route for lockers.";
      papers = BASE.concat([NOOBJ, AFF]);
      notNeed = "The bank should not ask for a succession certificate or letter of administration.";
      notes.push("The contents are listed and valued in front of everyone claiming and two independent witnesses. You sign a bond of indemnity before you take them.");
    } else if (bal <= lim) {
      route = "simple"; verdict = "You should <em>not need a court paper</em>";
      sub = "The total is within " + T.money(lim) + ", with no will and no dispute. The bank follows its simpler route.";
      papers = BASE.concat([BOND, NOOBJ, "A legal heir certificate. Or a declaration about the heirs, by someone who knows the family, is not claiming, and is acceptable to the bank"]);
      notNeed = "The bank should not ask for a guarantor.";
      if (bal === lim) notes.push("Your total is exactly at the limit. The rule says “less than” in one place and “up to” in another, so ask the bank how it reads this.");
    } else {
      route = "above"; verdict = "There are <em>two ways</em> to claim";
      sub = "The total is above " + T.money(lim) + ". You can use a succession certificate from a court, or a longer set of papers without one.";
      papers = BASE.concat(["A succession certificate from a court"]);
      alt = BASE.concat([BOND, NOOBJ, AFF, "A guarantor, if the bank asks for one"]);
      notes.push("Some banks set a higher limit. Ask yours, and enter it under More details.");
    }
    if (!lock && !named) notes.push("The limit is for the total the bank owes, with interest. Add up all the deposits there that have no nominee.");
    if (how === "jnt") notes.push("Without a survivor clause, a joint " + (lock ? "locker" : "account") + " is treated as having nobody named. Any nominee’s turn comes only after all the holders have died.");

    // ---- the bank's 15 days, and what a delay costs it
    var due = "", late = null, pay = null, ev = null, hint = "";
    if (gd && route !== "hold") {
      due = Q.iso(Q.day(gd) + K.days);
      var end = sd || (Q.before(due, today) ? today : "");
      late = end ? Math.max(0, Q.day(end) - Q.day(due)) : 0;
      rows.push(["Every paper given on", Q.words(gd)], [Q.before(gd, K.start) ? K.days + " days from then" : lock ? "Bank must write to fix a visit by" : "Bank should pay by", Q.words(due)]);
      if (sd) rows.push([lock ? "Bank wrote on" : "Bank paid on", Q.words(sd)]);
      if (late) {
        rows.push([sd ? "Late by" : "Late so far, up to today", days(late)]);
        if (Q.before(gd, K.start)) notes.push("Payment for delay is not worked out here. Banks had until 31 March 2026 to start these rules, and your papers were given before that ended.");
        else if (lock) { pay = K.locker * late; rows.push(["Due to you for the delay", T.money(pay)]); notes.push("For lockers and safe custody the rule sets " + T.money(K.locker) + " for each day of delay."); }
        else {
          var br = v.bc_br || (Q.before(gd, K.rateFrom) ? 0 : K.rate);
          if (!(br > 0)) notes.push("To see the interest for the delay, enter the RBI Bank Rate for the day the papers were given, under More details. It was changed on " + Q.words(K.rateFrom) + ".");
          else if (!(bal > 0)) notes.push("Enter the total in the accounts to see the interest for the delay.");
          else {
            pay = Math.round(bal * (br + K.over) / 100 * late / 365);
            rows.push(["Interest rate for the delay, at least", Math.round((br + K.over) * 100) / 100 + "% a year"], ["Due to you for the delay, about", T.money(pay)]);
            notes.push("The rate is the Bank Rate of " + br + "% plus " + K.over + "%, on the amount due the day the papers were complete.");
          }
        }
        if (pay) hint = "This is due when the bank caused the delay. The bank must tell you its reasons in writing.";
      } else if (!sd) ev = { iso: due, slug: SLUG, name: lock ? "Bank should have written about the locker" : "Bank should have paid the claim", line: "15 days from the date it had every paper. If not, ask for the reason in writing." };
    } else if (route !== "hold") rows.push([lock ? "Bank must write to fix a visit within" : "Bank should pay within", days(K.days) + " of getting every paper"]);

    var what = lock ? "locker or safe custody items" : "account", L = ["To: The Branch Manager, [name of bank and branch]", "Date: [date]", "",
      "Subject: Claim for the " + what + " of the late [name]", "", "Dear Sir or Madam,", "",
      "[Name] died on [date]. I am their [relation]" + (how === "nom" ? " and the nominee" : how === "sur" ? " and the joint holder" : "") + ". I am claiming their " + what + " with your bank. I will give the number at the branch.", ""];
    if (gd && late && Q.before(gd, K.start)) L.push("You had all the papers on " + Q.words(gd) + ". " + (sd ? "You acted only on " + Q.words(sd) + "." : "I have not had a result yet."), "",
        "Please tell me in writing the reason for the delay, and what your policy pays for it.");
    else if (gd && late) L.push("You had all the papers on " + Q.words(gd) + ". The Reserve Bank of India’s directions give " + K.days + " days, up to " + Q.words(due) + ". " +
        (sd ? "You acted only on " + Q.words(sd) + ", " + days(late) + " late." : "I have not had " + (lock ? "a date for the visit." : "the payment.")), "",
        "Please:", "(a) tell me in writing the reason for the delay;", "(b) " + (sd ? "pay" : (lock ? "fix the date for the visit now" : "make the payment now") + ", and pay") +
        " what those directions set for a delay caused by the bank.");
    else if (gd) L.push("I gave the last of the papers on " + Q.words(gd) + ".", "", "Please confirm in writing that you have everything, and " + (lock ? "write to me to fix a date for the visit" : "make the payment") + " by " + Q.words(due) + ".");
    else L.push("Please:", "(a) give me a dated acknowledgment of this claim;", "(b) tell me in writing now if any paper is missing;",
      "(c) once you have everything, confirm it in writing" + (route === "hold" ? "." : " and " + (lock ? "write to me to fix a visit" : "make the payment") + " within " + K.days + " days, as the Reserve Bank of India’s directions say."));
    if (notNeed && !gd) L.push("", "If you need any paper beyond the standard list for this kind of claim, please tell me which rule asks for it.");
    L.push("", "Thank you.", "", "Yours faithfully,", "[Your name and phone number]");

    var steps = [];
    if (!gd) steps.push("Ask the branch, or look on the bank’s website, for its death claim form.", "Get a few certified copies of the death certificate. Other offices will ask for one too.", "Hand in the claim at any branch. Ask for a dated acknowledgment.");
    else if (late) steps.push("Ask the bank in writing for the reason for the delay" + (pay ? " and the payment due for it." : "."));
    else steps.push("Ask for a written note that the bank has every paper. The " + K.days + " days start from there.");
    steps.push("Complained to the bank and heard nothing for 30 days, or not happy with its reply? The RBI Ombudsman takes complaints free at cms.rbi.org.in.");
    return {
      verdict: verdict, sub: sub, rows: rows, hint: hint, notes: notes,
      html: "<h3>" + (alt ? (route === "will" ? "The usual papers" : "Way 1: with a succession certificate") : "Papers to take") + "</h3>" + ul(papers)
        + (alt ? "<h3>" + (route === "will" ? "If the bank accepts the will without probate" : "Way 2: without one") + "</h3>" + ul(alt) : "")
        + (notNeed ? "<p>" + notNeed + "</p>" : "")
        + (ev ? '<p><button type="button" class="btn ghost small" data-ics-one="' + TB.esc(JSON.stringify(ev)) + '" data-file="bank-claim-' + ev.iso + '.ics">Add ' + Q.words(ev.iso) + " to my calendar</button></p>" : "")
        + '<h3>A letter you can use</h3><p>In your own words. Fill the blanks, and keep only what is true.</p><div class="bc-s" id="bc-msg">' + TB.esc(L.join("\n"))
        + '</div><p><button type="button" class="btn ghost small" data-copy-from="bc-msg">Copy the letter</button></p>',
      next: "<p><b>What to do</b></p>" + ul(steps),
      n: { route: route, due: due, late: late, pay: pay, papers: papers.length, alt: alt ? alt.length : 0, lim: lim },
      text: T.strip(verdict) + ". " + sub + "\nPapers: " + papers.join("; ") + ".", csv: [["Item", "Value"]].concat(rows, papers.map(function (p) { return ["Paper", p]; }))
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
