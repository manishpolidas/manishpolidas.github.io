/* Home loan balance transfer (tools/home_loan_transfer.py). Each choice is compared by interest from now plus its costs.
   Ahead from month m: the first month after which the interest saved so far stays above the costs, so closing the loan then still gains. */
(function () {
  var TB = window.TB, T = TB.T, L = TB.loan, SLUG = "home-loan-balance-transfer-calculator";
  var pc = function (r) { return String(+(+r).toFixed(2)) + "%"; };

  function calc(v) {
    var stop = function (s) { return { empty: true, emptySub: s }; };
    var N = function (k) { return Math.max(0, +v[k] || 0); }, money = T.money;
    var P = N("bal"), r0 = N("r0"), r1 = N("r1"), r2 = N("r2"), n = Math.round(N("yrs") * 12), n1 = v.yrs1 ? Math.round(N("yrs1") * 12) : n;
    var fore = N("fore"), cost = N("cost") + fore, fee2 = N("fee2");
    if (!P) return stop("Enter what you still owe.");
    if (!n || n > 480) return stop("Enter the years left, up to 40.");
    if (!r0 || r0 > 30) return stop("Enter your rate now, such as 9.");
    if (!r1 || r1 > 30) return stop("Enter the new lender’s rate, such as 8.25.");
    if (r2 > 30) return stop("Enter your present lender’s offer as a yearly rate, such as 8.5.");
    if (!n1 || n1 > 480) return stop("Enter the years on the new loan, up to 40.");

    var plan = function (r, k) { var e = L.emi(P, r, k); return { e: e, i: e * k - P }; };
    var A = plan(r0, n), B = plan(r1, n1), C = r2 ? plan(r2, n) : null;
    var save = A.i - B.i - cost, save2 = C ? A.i - C.i - fee2 : 0;

    // from which month the interest saved stays above the costs
    var b0 = P, b1 = P, cum = -cost, last = 0, ever = false, end = Math.max(n, n1);
    for (var m = 1; m <= end; m++) {
      var x0 = m <= n ? b0 * r0 / 1200 : 0, x1 = m <= n1 ? b1 * r1 / 1200 : 0;
      cum += x0 - x1;
      b0 = m < n ? b0 + x0 - A.e : 0; b1 = m < n1 ? b1 + x1 - B.e : 0;
      if (cum <= 0.005) last = m; else ever = true;
    }
    var win = save >= 1, be = win ? last + 1 : 0;

    // the rate at which staying equals moving (same months, with the lender's own fee)
    var match = 0;
    if (win && A.i - fee2 > B.i + cost) {
      var lo = 0, hi = r0;
      for (var k = 0; k < 60; k++) { var mid = (lo + hi) / 2; if (plan(mid, n).i + fee2 > B.i + cost) hi = mid; else lo = mid; }
      match = Math.floor(lo * 100 + 1e-6) / 100;
    }
    // the old EMI kept on the new loan
    var keepN = 0, keepSave = 0;
    if (r1 < r0) {
      var paid = 0, bal = P;
      for (var j = 1; j <= 480; j++) { var due = bal * (1 + r1 / 1200), pay = Math.min(A.e, due); bal = due - pay; paid += pay; if (bal < 0.005) { keepN = j; break; } }
      if (keepN) keepSave = A.i - (paid - P) - cost;
    }

    var state = C && save2 >= 1 && save2 >= save ? "reprice" : win ? "move" : "stay", verdict, sub;
    var from = be === 1 ? "from the first month" : "from month " + be;
    if (state === "reprice") {
      verdict = "Stay at your lender’s new rate: it saves <em>" + money(save2) + "</em>";
      sub = win ? "Moving would save " + money(save) + ", which is no better, and it is more work." : "Moving does not save anything after its costs.";
    } else if (state === "move") {
      verdict = "Moving saves <em>" + money(save) + "</em> after all costs";
      sub = "You are ahead " + from + "." + (C ? " Your present lender’s offer saves " + money(Math.max(0, save2)) + "." : " First ask your present lender to match it.");
    } else {
      verdict = save <= -1 ? "Moving costs you <em>" + money(-save) + " more</em>" : "Moving makes <em>no difference</em>";
      sub = r1 >= r0 ? "The new rate is not lower than yours." : n1 > n ? "The new loan runs longer, so you pay interest for more months." : "The lower rate does not make up for the costs.";
    }

    var tab = [["Stay at " + pc(r0), money(A.e), L.span(n), money(A.i), "Nil"], ["Move at " + pc(r1), money(B.e), L.span(n1), money(B.i), money(cost)]];
    if (C) tab.push(["Stay at " + pc(r2), money(C.e), L.span(n), money(C.i), money(fee2)]);
    var rows = [["Ahead from", win ? "Month " + be : "Never"], [B.e <= A.e ? "EMI falls by" : "EMI rises by", money(Math.abs(A.e - B.e))]];
    if (match) rows.push(["Staying is as good at", "About " + pc(match) + " or lower"]);
    if (keepN && keepN < n1 && keepSave >= 1) rows.push(["Move, but keep paying " + money(A.e), "Ends in " + L.span(keepN) + ". Saves " + money(keepSave)]);

    var notes = [];
    if (n1 > n) notes.push("The new loan runs " + L.span(n1 - n) + " longer. A smaller EMI is not the same as a saving." + (!win && ever ? " You are ahead for a while, but lose it if you keep the loan to the end." : ""));
    if (!v.cost) notes.push("You left the costs blank, so they count as nil. Ask the new lender for a full list.");
    if (fore) notes.push(v.ty === "fix" ? "A fixed-rate loan can have a closing charge if your loan papers say so." : "For a floating-rate home loan in your own name, RBI’s rules mostly bar a closing charge. Check before you pay it.");

    var steps = state === "stay" ? ["Stay for now. Ask your lender to lower your rate: use the words below."]
      : ["Send the message below to your present lender. Give it a few days to reply."];
    if (state === "reprice") steps.push("Get the new rate, the fee and the start date in writing before you pay.");
    if (state === "move") steps.push("No good reply? Get the new lender’s offer letter with the rate, every fee and the margin over the repo rate.", "Ask your present lender for a closing statement and the list of house papers it holds.", "Check that the old loan is closed and get a “no dues” letter.");

    var ask = match || (C ? Math.min(r1, r2) : Math.min(r1, r0)), better = r1 < r0;
    var letter = ["Subject: Please lower the interest rate on my home loan", "", "Dear Sir or Madam,", "",
      "My home loan reference is [last few digits only]. I owe about " + money(P) + " at " + pc(r0) + ", with " + L.span(n) + " left. I have paid my EMIs [on time].", "",
      (better ? "Another lender has offered me " + pc(r1) + ". I would like to stay with you. " : "I would like a lower rate. ") + "Please tell me in writing:", "",
      "1. the lowest rate you can give me" + (better ? ", and if you can offer " + pc(ask) + " or lower" : "") + ";", "2. the full fee for the change, with GST, and the date it starts;",
      "3. what my rate is linked to, and your margin over it;", "4. the amount to close the loan today, and any charge you would add, with the line in my loan papers that allows it.", "",
      "Please reply by [date].", "", "Yours faithfully,", "[Your name]"].join("\n");

    return {
      verdict: verdict, sub: sub, rows: rows, notes: notes,
      table: { cls: "hbt-t", head: ["Choice", "EMI", "Time left", "Interest from now", "Costs"], rows: tab },
      html: '<p><b>What to say to your present lender</b></p><p>Fill the blanks and keep only what is true.</p><textarea id="hbt-letter" class="hbt-m" readonly aria-label="Message you can copy">' + TB.esc(letter) +
        '</textarea><p><button type="button" class="btn ghost small" data-copy-from="hbt-letter">Copy the message</button></p>',
      next: '<p><b>What to do</b></p><ul class="hbt-l"><li>' + steps.join("</li><li>") + "</li></ul>",
      csv: [["Choice", "EMI", "Time left", "Interest from now", "Costs"]].concat(tab), text: T.strip(verdict) + ". " + sub,
      n: { state: state, emi0: Math.round(A.e), emi1: Math.round(B.e), i0: Math.round(A.i), i1: Math.round(B.i), save: Math.round(save), save2: Math.round(save2), be: be, match: match, keepN: keepN, keepSave: Math.round(keepSave), letter: letter }
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
