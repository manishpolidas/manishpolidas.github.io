/* Loan foreclosure charge checker (tools/loan_charges.py RULES: RBI's dates, limits and paragraphs per lender).
   bar = "yes" RBI's text says no charge, "no" it leaves it to the lender's policy, "dk" cannot tell. Then: barred, or not in the papers
   (loans from 2026) -> looks not allowed; "dk" -> not clear; else allowed, up to rate x amount paid early (overdraft: x limit). */
(function () {
  var TB = window.TB, T = TB.T, Q = TB.eq, D = T.data() || {}, money = T.money, SLUG = "loan-prepayment-charge-checker";
  var STATE = { bad: "Looks not allowed", ok: "Looks allowed", dk: "Not clear" };

  function sync(v) {
    var el = document.getElementById("lc-size");
    if (el) el.hidden = !(v.who === "mse" || (v.who !== "oth" && v.use === "biz"));
  }

  function calc(v) {
    sync(v);
    function stop(s) { return { empty: true, emptySub: s }; }
    var sd = v.sd || "", chg = +v.chg || 0, amt = +v.amt || 0, lim = +v.lim || 0, pct = +v.pct || 0, today = Q.today();
    if (!sd) return stop("Enter the date the loan was approved, or last renewed.");
    if (!Q.valid(sd)) return stop("Enter the date again: that day does not exist.");
    if (Q.before(today, sd)) return stop("Enter an approval date that is not in the future.");
    if (chg <= 0) return stop("Enter the charge the lender is asking for.");
    if (pct < 0 || pct > 25) return stop("Enter the charge rate as a percentage, such as 2.");

    var L = D.lenders[v.lender], nw = !Q.before(sd, D.newFrom), od = v.kind === "od", term = !v.kind || v.kind === "term";
    var ind = v.who !== "mse" && v.who !== "oth", biz = !ind || v.use === "biz", flo = v.rate === "flo", fix = v.rate === "fix", capW = T.lakh(D.cap);
    var bar = "no", why = "", ask = "", say = "", st, over = 0;
    function set(b, w, a, l) { bar = b; why = w; ask = a || ""; say = l || w; }   // l: the reason in the letter, if it needs its own words

    if (!L) {
      set("dk", "RBI’s rule depends on who gave the loan.", "Find the lender’s name in your agreement and ask it which RBI rules it comes under.");
    } else if (v.mic === "yes" && v.lender !== "aifi") {
      set("yes", "RBI allows no charge for paying a microfinance loan early.");
    } else if (nw) {
      if (v.ask === "yes") set("yes", "RBI allows no charge when the lender itself asked you to close the loan.", "", "You asked me to close the loan.");
      else if (v.wav === "yes") set("yes", "The lender had waived this charge, and RBI says it can’t bring it back when you pay early.", "", "You had waived this charge earlier.");
      else if (od && v.ren === "yes") set("yes", "You told the lender in time that you won’t renew, and the account closes on its due date.", "", "I told you in time that I would not renew, and the account closes on its due date.");
      else if (v.who === "oth") set("no", "RBI’s bar covers people and micro and small businesses, so the lender’s own policy decides.");
      else if (fix) set("no", "RBI’s bar covers floating rates. For a fixed rate, the lender’s own policy decides.");
      else {
        var b = !biz ? "yes" : L.biz === "none" ? "yes" : L.biz === "pol" ? "no" : "", w = "", a = "";
        if (!biz) w = "It is a person’s floating-rate loan, not for business. RBI allows no charge for paying it early.";
        else if (b === "yes") w = "It is a floating-rate business loan of a person or a small business, and RBI allows this lender no charge.";
        else if (b === "no") w = "RBI’s text for local area banks does not bar a charge on business loans, so the bank’s own policy decides.";
        else {
          var small = lim > 0 && lim <= D.cap, big = lim > D.cap, sz = L.biz === "cap" ? "mid" : v.size;
          if (sz === "top") { b = "yes"; w = "It is a floating-rate business loan, and RBI allows a lender of this class no charge."; }
          else if (sz === "low") { b = "no"; w = "RBI’s bar on business loans does not cover a lender of this class, so its own policy decides."; }
          else if (sz === "mid" && small) { b = "yes"; w = "It is a floating-rate business loan of up to " + capW + ". RBI allows this lender no charge on it."; }
          else if (sz === "mid" && big) { b = "no"; w = "For this lender, RBI’s bar on business loans stops at " + capW + ". Above that its own policy decides."; }
          else if (sz === "mid") { b = "dk"; w = "For this lender it depends on whether the approved amount is up to " + capW + "."; a = "Enter the loan amount or limit that was approved."; }
          else { b = "dk"; w = "For a business loan it depends on RBI’s class for this lender."; a = "Ask the lender for its RBI layer or tier" + (lim ? "." : ", and enter the approved amount."); }
        }
        if (!flo && b === "yes") { b = "dk"; w = "If the rate is floating, RBI allows no charge. If it is fixed, the lender’s own policy decides."; a = "Look in your sanction letter: is the rate fixed or floating?"; }
        set(b, w, a);
      }
    } else if (!ind) {
      set("no", "We found no RBI bar for business loans approved before " + Q.words(D.newFrom) + ". Your agreement decides.");
    } else if (biz && L.old !== "any") {
      set("no", "RBI’s bar for loans approved before " + Q.words(D.newFrom) + " leaves out business loans here. Your agreement decides.");
    } else if (fix) {
      set("no", "RBI’s bar covers floating rates. For a fixed rate, your agreement decides.");
    } else if (!L.old) {
      set("dk", "We did not find RBI’s older rule for this lender.", "Ask the lender which rule it follows for loans approved before 2026.");
    } else if (L.gap && sd === D.gapDay) {
      set("dk", "RBI’s text for this lender covers loans before " + Q.words(D.gapDay) + " and from " + Q.words(D.newFrom) + ", but not that one day.", "Ask the lender to treat it like the others.");
    } else if (!term) {
      set("dk", "RBI’s older rule speaks of term loans, those repaid over a fixed time. Yours is a different type.", "Ask the lender which rule it follows for this account.");
    } else if (!flo) {
      set("dk", "If the rate is floating, RBI allows no charge. If it is fixed, your agreement decides.", "Look in your sanction letter: is the rate fixed or floating?");
    } else {
      set("yes", "It is a person’s floating-rate loan" + (biz ? "" : ", not for business") + ". RBI allows no charge for paying it early.");
    }

    var disc = v.disc || "dk", most = null, onW = od ? "the limit" : "the amount paid early";
    if (bar === "yes") st = "bad";
    else if (L && nw && disc === "no") { st = "bad"; why = "RBI says a charge that was not disclosed in your sanction letter and agreement can’t be taken."; ask = ""; say = "I do not find it stated in my sanction letter or agreement."; }
    else if (bar === "dk") st = "dk";
    else if (disc !== "yes") {
      st = "dk";
      why += disc === "no" ? " You say it is not in your papers." : " It must be in your papers.";
      ask = disc === "no" ? "Ask the lender to show you where you agreed to this charge." : "Look for the charge in your sanction letter, agreement and Key Facts Statement.";
    } else {
      st = "ok";
      var on = od ? lim : amt;
      if (pct && on) { most = Math.round(on * pct / 100); if (chg > most + 1) { over = Math.round(chg - most); st = "bad"; } }
    }

    var verdict, sub;
    if (over) {
      verdict = "<em>Looks not allowed</em>: " + money(over) + " of the charge";
      sub = "A charge looks allowed here, but " + T.pct(pct / 100, 2) + " of " + onW + " is " + money(most) + ", not " + money(chg) + ".";
    } else {
      verdict = "<em>" + STATE[st] + "</em>: the " + money(chg) + " charge";
      if (st === "dk") verdict = "<em>Not clear</em> if the " + money(chg) + " charge is allowed";
      sub = why;
    }
    var rows = [["The charge", STATE[st]], ["Charge asked for", money(chg)]];
    if (amt) rows.push(["As a share of the amount paid early", T.pct(chg / amt, 2)]);
    if (most !== null) rows.push(["Most it can be at the agreed rate", money(most)]);
    rows.push(["Amount to question", st === "bad" ? money(over || chg) : st === "ok" ? "None" : "Ask first"]);
    rows.push(["Rule used", !L ? "Not known" : v.mic === "yes" && v.lender !== "aifi" ? "Microfinance loans" : nw ? "Loans from " + Q.words(D.newFrom) : "Loans before " + Q.words(D.newFrom)]);

    var notes = [], steps = [];
    if (over) notes.push(why);
    if (st === "ok" && !pct) notes.push("For a loan with EMIs, the charge must be worked out on the amount you pay early, not on the first loan amount. Add the rate from your agreement to check the sum.");
    if (st === "bad" && !over) notes.push("The lender may have facts this page does not. Ask for its reason in writing.");
    if (L && !nw && st !== "bad") {
      if (disc === "no" && !Q.before(sd, D.kfs)) notes.push("For most personal and small business term loans from " + Q.words(D.kfs) + ", a fee that is not in the Key Facts Statement needs your clear consent.");
      notes.push("If the loan was renewed on or after " + Q.words(D.newFrom) + ", enter that date. The newer rule is wider.");
    }
    if (ask) steps.push(ask);
    if (st === "ok") steps.push("Compare the charge with the interest you save by paying early.");
    else steps.push("Copy the letter and send it to the lender’s grievance officer. Note the complaint number.");
    steps.push("Ask for a written closing statement: loan balance, interest up to the day, charges and tax, each on its own line.");
    if (st === "bad") steps.push("No reply in 30 days, or a bad one? See the RBI Ombudsman’s site, cms.rbi.org.in.");

    var html = "", letter = "";
    if (st !== "ok") {
      var law = L && v.lender === "lab" && !nw && v.mic !== "yes" ? "the Reserve Bank of India’s circular of 2 August 2019 on pre-payment penalty" : L ? "the Reserve Bank of India’s Responsible Business Conduct Directions, 2025, for your type of lender (" + L.p + ")" : "the Reserve Bank of India’s directions on pre-payment charges";
      letter = ["To: The Grievance Officer, [name of lender]", "Date: [date]", "", "Subject: Charge for paying my loan early", "", "Dear Sir or Madam,", "",
        "I want to pay my loan early" + (amt ? ", an amount of " + money(amt) : "") + ". It was approved or last renewed on " + Q.words(sd) + ". Loan reference: [number].",
        "You have asked for a charge of " + money(chg) + " for this.", "",
        over ? "At the agreed rate of " + T.pct(pct / 100, 2) + " on " + onW + ", the charge comes to " + money(most) + ". I question the other " + money(over) + "."
          : st === "bad" ? "From what I have read of " + law + ", this charge does not look allowed. " + say.replace("this lender", "a lender of your type") : "I am not sure this charge is allowed under " + law + ".",
        "", "Please:", "- " + (over ? "correct the charge" : st === "bad" ? "remove the charge" : "remove the charge if it is not allowed") + ", or give me your reason in writing, with the line in my agreement and the rule you rely on;",
        "- send me a closing statement with the balance, interest, charges and tax on separate lines;", "- give me a complaint number and a written reply.", "", "Yours faithfully,", "[Your name]"].join("\n");
      html = '<p><b>A letter you can copy</b></p><p>Fill the blanks and keep only what is true.</p><textarea id="lc-letter" class="lc-m" readonly aria-label="Letter you can copy">' + TB.esc(letter) +
        '</textarea><p><button type="button" class="btn ghost small" data-copy-from="lc-letter">Copy the letter</button></p>';
    }
    return {
      verdict: verdict, sub: sub, rows: rows, notes: notes, html: html,
      next: '<p><b>What to do</b></p><ul class="lc-l"><li>' + steps.join("</li><li>") + "</li></ul>",
      work: most !== null ? [["Charge at the agreed rate", money(od ? lim : amt) + " × " + T.pct(pct / 100, 2), most], ["Asked for", "", chg]] : [],
      csv: [["Item", "Value"]].concat(rows), text: T.strip(verdict) + ". " + sub,
      n: { state: st, bar: bar, over: over, most: most, rule: nw ? "new" : "old", letter: letter }
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
