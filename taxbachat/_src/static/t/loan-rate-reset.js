/* Floating loan rate changed: EMI or months? (tools/loan_rate_reset.py quotes RBI's paragraphs and holds RESET.)
   At the new rate: A keep the EMI (months change), B keep the months (EMI changes), C on a rise, the part payment that keeps both.
   When the EMI is not more than one month's interest the loan never ends: state "never". */
(function () {
  var TB = window.TB, T = TB.T, Q = TB.eq, L = TB.loan, D = T.data() || {}, SLUG = "loan-rate-reset-checker";
  var LONG = 1200;                                    // beyond this many months only "more than 100 years" is shown

  function months(P, pct, e) {                        // EMIs to finish; a last bit under 5% of an EMI (rounding) joins the last one
    var i = pct / 1200, k = i ? (e <= P * i ? Infinity : -Math.log(1 - P * i / e) / Math.log(1 + i)) : P / e;
    return isFinite(k) ? Math.max(1, Math.ceil(k - 0.05)) : Infinity;
  }
  function interest(P, pct, e, n) {                   // n - 1 full EMIs, then what is left with its interest
    var i = pct / 1200, f = Math.pow(1 + i, n - 1), left = i ? P * f - e * (f - 1) / i : P - e * (n - 1);
    return e * (n - 1) + left * (1 + i) - P;
  }
  function span(n) {
    if (!isFinite(n)) return "Never ends";
    if (n > LONG) return "More than 100 years";
    var y = Math.floor(n / 12), m = n % 12, s = [];
    if (y) s.push(y + (y === 1 ? " year" : " years"));
    if (m) s.push(m + (m === 1 ? " month" : " months"));
    return n + (y ? " (" + s.join(" ") + ")" : "");
  }
  function pl(n, w) { return n + " " + w + (n === 1 ? "" : "s"); }

  function calc(v) {
    function stop(s) { return { empty: true, emptySub: s }; }
    var N = function (k) { return Math.max(0, +v[k] || 0); };
    var P = N("bal"), r0 = N("r0"), r1 = N("r1"), n0 = Math.round(N("mon")), typed = N("emi"), temi = N("temi"), tmon = Math.round(N("tmon")), ld = v.ld || "";
    if (!P) return stop("Enter what you still owe.");
    if (!r0 || r0 > 60) return stop("Enter the old yearly rate, such as 8.5.");
    if (!r1 || r1 > 60) return stop("Enter the new yearly rate, such as 9.");
    if (!n0 || n0 > 600) return stop("Enter the EMIs left in months, up to 600. For 15 years, enter 180.");
    if (Math.abs(r0 - r1) < 1e-9) return stop("Enter a new rate that is different from the old one.");
    if (ld && (!Q.valid(ld) || Q.before(Q.today(), ld))) return stop("Enter a last change date that is real and not in the future.");

    var up = r1 > r0, E = typed || L.emi(P, r0, n0), int1 = P * r1 / 1200, never = E <= int1 + 0.005, B = L.emi(P, r1, n0);
    var nA = never ? Infinity : months(P, r1, E), iA = never ? NaN : interest(P, r1, E, nA), iB = B * n0 - P, short_ = never ? Math.max(0, int1 - E) : 0;
    var diff = never ? NaN : nA - n0, dE = Math.round(B) - Math.round(E), lump = up ? Math.max(0, P - L.pv(E, r1, n0)) : 0;
    var len = D.lenders[v.co], fix = v.ty === "fix", biz = v.use === "biz", rule = !!(len && len.p) && !fix && !biz, notes = [], money = T.money;
    var not = v.chg === "no", state = never ? "never" : up ? "up" : "down";

    // typed EMI against the old rate and months
    var m0 = typed ? months(P, r0, typed) : n0, odd = typed > 0 && !(Math.abs(m0 - n0) <= 2);
    if (odd) notes.push(isFinite(m0) ? "Check your numbers. At the old rate, an EMI of " + money(typed) + " would take " + pl(m0, "month") + ", not " + n0 + "."
      : "Check your numbers. Even at the old rate, an EMI of " + money(typed) + " does not cover the interest.");

    var verdict, sub;
    if (never) {
      verdict = "Your EMI <em>does not cover the interest</em> at " + r1 + "%";
      sub = "One month’s interest is " + money(int1) + ". Your EMI is " + money(E) + ". " + (short_ >= 0.5 ? "What you owe would grow by " + money(short_) + " in the first month." : "What you owe would never fall.") +
        " To finish in " + pl(n0, "month") + ", the EMI must be about " + money(B) + ".";
    } else {
      var big = nA > LONG;
      verdict = big ? "Same EMI: the loan would take <em>more than 100 years</em>" : diff ? "Same EMI: the loan ends <em>" + pl(Math.abs(diff), "month") + (diff > 0 ? " later" : " sooner") + "</em>" : "Same EMI: <em>about the same</em> number of months";
      sub = !dE ? "The EMI need not change to keep the end date." : "Or keep the end date, and the EMI goes " + (dE > 0 ? "up" : "down") + " by " + money(Math.abs(dE)) + " to " + money(B) + ".";
    }
    if (not) sub = "This is once the new rate reaches your loan. " + sub;

    var tab = [["Keep the EMI", money(E), never ? "Never ends" : span(nA), never ? "No end" : nA > LONG ? "Too long to show" : money(iA)], ["Keep the end date", money(B), span(n0), money(iB)]];
    if (lump >= 0.5) tab.push(["Pay " + money(lump) + " now, keep both", money(E), span(n0), money(E * n0 - (P - lump))]);

    var rows = [["One month’s interest at the new rate", money(int1)]];
    if (!never && nA <= LONG) rows.push(["Extra interest with the smaller EMI", money(Math.abs(iA - iB))]);

    // what the lender said
    var told = "";
    if (temi || tmon) {
      var tn = temi ? months(P, r1, temi) : L.emi(P, r1, tmon);
      if (temi && !isFinite(tn)) { told = "low"; rows.push(["The lender’s new EMI", "Does not cover the interest"]); }
      else if (temi && tmon) {
        told = Math.abs(tn - tmon) <= 2 ? "ok" : "diff";
        rows.push(["The lender’s figures", told === "ok" ? "Fit together at " + r1 + "%" : "Do not fit. " + money(temi) + " a month needs about " + pl(tn, "EMI")]);
        if (told === "diff") notes.push("The lender’s EMI and months do not match at the new rate. A fee, unpaid dues or a different balance could explain it. Ask for the working.");
      } else if (temi) { told = "info"; rows.push(["With the lender’s new EMI", "About " + pl(tn, "EMI") + " left"]); }
      else { told = "info"; rows.push(["With the lender’s number of EMIs", "The EMI should be about " + money(tn)]); }
    }

    // when the next change was due
    var gap = len && len.gap && !biz && (v.ty === "ext" || v.ty === "mclr") ? D[v.ty] : 0, due = "", late = false;
    if (gap) {
      rows.push(["Your bank must reset the rate", v.ty === "ext" ? "At least once in " + gap + " months" : "At least once in " + gap + " months. See your agreement"]);
      if (ld) {
        due = Q.addMonths(ld, gap); late = v.chg !== "yes" && Q.before(due, Q.today());
        rows.push(["Next reset, at the latest", "About " + Q.words(due)]);
        if (late) notes.push("That day has passed. A reset may leave the rate the same if the outside rate had not moved. Ask what was done.");
      }
    }
    if (fix) notes.push("A fixed rate should not move with the repo rate. Check your agreement for a line that lets the lender change it.");
    else if (biz) notes.push("The RBI rule on EMI or months is for loans to people for personal use. For a business loan, look in your agreement.");
    else if (!len) notes.push("RBI’s rule covers banks, finance companies and housing finance companies. Find the lender’s name in your loan papers.");
    else if (!len.p) notes.push("We did not find RBI’s rule on EMI or months in its text for local area banks. You can still ask.");
    if (!never && diff > 0) notes.push("The lender may not allow a very long loan. It can have its own limit on age or years.");
    if (!up && !never) notes.push("RBI’s text does not promise a smaller EMI after a cut. Ask for it in writing.");

    var steps = [];
    if (never) steps.push("Ask the lender today for a new EMI, or pay part of the loan. " + (rule ? "RBI says a longer loan must not make the debt grow." : "Do not let the debt grow."));
    if (not) steps.push("Ask when your rate resets, and what it is linked to.");
    steps.push("Open your latest statement. Check the rate, the EMI and the EMIs left against the table.");
    steps.push(up ? "Pick what you can pay: a higher EMI costs less in the end." : "Can you manage today’s EMI? Keeping it ends the loan sooner and costs less.");
    steps.push("Send the letter. Note the complaint or request number.");
    if (len) steps.push(v.co === "hfc" ? "No good answer? Housing finance companies are outside the RBI Ombudsman scheme. The bank complaint page tells you where to go." : "No good answer in " + D.wait + " days? You may be able to go to the RBI Ombudsman, free.");

    var A = ["To: The Loan Department, [name of lender]", "Date: [date]", "", "Subject: Interest rate change on my loan", "", "Dear Sir or Madam,", "",
      "My loan reference is [last few digits only]. I owe about " + money(P) + ". The rate on my loan was " + r0 + "% a year. " + (not ? "I expected it to change to about " + r1 + "%, but I do not see this on my loan." : v.chg === "dk" ? "I believe it is now " + r1 + "%. Please confirm this." : "It is now " + r1 + "%.")];
    if (never) A.push("", "By my working, one month’s interest is now " + money(int1) + ", which my EMI of " + money(E) + " does not cover. I do not want my debt to grow.");
    A.push("", "Please tell me in writing:", "- what my rate is linked to, your margin over it, and the dates of the last and next reset;", "- my EMI and the number of EMIs left, before and after the change;");
    A.push("- the principal and interest I have paid so far, and the yearly rate;", "- if you offer a fixed rate, what it is and what the switch would cost.", "");
    A.push("I would like to: [keep my EMI / keep my end date with an EMI of about " + money(B) + " / pay part of the loan now]. Please confirm before you change anything.");
    if (rule) A.push("", "I have read the Reserve Bank of India’s Responsible Business Conduct Directions, 2025, for " + len.n + " (" + len.p + ")." + (up ? " They give borrowers a choice between a higher EMI, more months or both." : "") +
      " They also ask for a statement every quarter showing these figures." + (never ? " They say a longer loan must not lead to negative amortisation." : ""));
    A.push("", "Please give me a request number and a written reply.", "", "Yours faithfully,", "[Your name]");
    var letter = A.join("\n");

    return {
      verdict: verdict, sub: sub, rows: rows, notes: notes,
      table: { cls: "lr-t", head: ["Your choice at " + r1 + "%", "EMI", "EMIs left", "Interest from now"], rows: tab },
      html: '<p><b>A letter you can copy</b></p><p>Fill the blanks and keep only what is true.</p><textarea id="lr-letter" class="lr-m" readonly aria-label="Letter you can copy">' + TB.esc(letter) +
        '</textarea><p><button type="button" class="btn ghost small" data-copy-from="lr-letter">Copy the letter</button></p>',
      next: '<p><b>What to do</b></p><ul class="lr-l"><li>' + steps.join("</li><li>") + "</li></ul>",
      csv: [["Choice", "EMI", "EMIs left", "Interest from now"]].concat(tab), text: T.strip(verdict) + ". " + sub,
      n: { state: state, emi: Math.round(E), nA: isFinite(nA) ? nA : -1, diff: isFinite(diff) ? diff : -1, emiB: Math.round(B), dE: Math.round(dE), iA: isFinite(iA) ? Math.round(iA) : -1, iB: Math.round(iB),
        int1: Math.round(int1), short: Math.round(short_), lump: Math.round(lump), odd: odd ? 1 : 0, told: told, due: due, late: late ? 1 : 0, rule: rule ? 1 : 0, letter: letter }
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
