/* Late EMI penalty checker (tools/loan_charges.py PENAL: RBI's start dates). Each charge is looked at on its own:
   normal interest = late amount x rate x days / 365 (allowed up to the same with daily compounding, + 1 rupee);
   penalty: as extra interest or on the whole loan -> not allowed; interest on it, or a fresh one on an old one -> not allowed. */
(function () {
  var TB = window.TB, T = TB.T, Q = TB.eq, D = T.data() || {}, money = T.money, SLUG = "loan-penal-charge-checker";
  var STATE = { bad: "Looks not allowed", ok: "Looks allowed", dk: "Not clear" };

  function calc(v) {
    function stop(s) { return { empty: true, emptySub: s }; }
    var N = function (k) { return Math.max(0, +v[k] || 0); };
    var due = N("due"), days = Math.round(N("days")), rate = N("rate"), pen = N("pen"), nint = N("nint"), iop = N("iop"), pop = N("pop"), cd = v.cd || "", ld = v.ld || "", today = Q.today();
    if (v.lt === "card") return stop("Choose an ordinary loan. Credit cards have their own rules, which this page does not check.");
    if (v.lt === "fx") return stop("Choose an ordinary loan. This RBI rule leaves out foreign currency loans and export credit.");
    if (!due) return stop("Enter the amount that was late.");
    if (!days) return stop("Enter how many days late it was.");
    if (!rate || rate > 100) return stop("Enter your loan’s yearly interest rate, such as 12.");
    if (!(pen || nint || iop || pop)) return stop("Enter the penalty or other charge the lender added.");
    if (!cd) return stop("Enter the date the penalty was charged.");
    if (!Q.valid(cd) || (ld && !Q.valid(ld))) return stop("Enter the dates again: one of them does not exist.");
    if (Q.before(today, cd)) return stop("Enter a penalty date that is not in the future.");
    if (ld && Q.before(cd, ld)) return stop("Enter a loan date on or before the penalty date.");

    // Does the rule apply?
    var gate = "";
    if (!D.names[v.lender]) gate = "This RBI rule covers banks and finance companies. Find out who gave the loan.";
    else if (D.noRule.indexOf(v.lender) >= 0) gate = "We did not find this rule in RBI’s text for state and central co-operative banks.";
    else if (Q.before(cd, D.allFrom) && !(ld && !Q.before(ld, D.newLoans)))
      gate = "RBI’s rule covers loans taken from " + Q.words(D.newLoans) + ", and older loans from " + Q.words(D.allFrom) + ". This penalty is from before that" + (ld ? "." : ", so the loan date matters.");

    var normal = due * rate / 100 * days / D.year, top = due * (Math.pow(1 + rate / 100 / D.year, days) - 1), items = [];
    function add(name, amt, st, why, q) { items.push({ name: name, amt: amt, st: gate ? "dk" : st, why: why, q: gate || st !== "bad" ? 0 : (q === undefined ? amt : q) }); }
    if (pen) {
      if (v.how === "rate") add("Penalty", pen, "bad", "A penalty can’t be added as extra interest");
      else if (v.base === "all") add("Penalty", pen, "bad", "It can be worked out only on the late amount");
      else if (v.how === "dk" || v.base === "dk") add("Penalty", pen, "dk", "Ask how it was worked out, and on what");
      else if (v.disc !== "yes") add("Penalty", pen, "dk", v.disc === "no" ? "RBI says it must be stated in the agreement" : "Check that your agreement states it");
      else add("Penalty", pen, "ok", "A separate charge on the late amount");
    }
    if (iop) add("Interest on the penalty", iop, "bad", "No interest can be charged on a penalty");
    if (pop) add("Fresh penalty on an old one", pop, "bad", "No new penalty on an unpaid penalty");
    if (nint) {
      if (nint > top + 1) add("Interest on the late EMI", nint, "bad", "More than your loan’s own rate gives, about " + money(normal), Math.round(nint - normal));
      else add("Interest on the late EMI", nint, "ok", "Within your loan’s own rate");
    }
    var bad = items.filter(function (i) { return i.st === "bad"; }), dk = items.filter(function (i) { return i.st === "dk"; });
    var q = bad.reduce(function (s, i) { return s + i.q; }, 0), all = pen + iop + pop + nint, st = bad.length ? "bad" : dk.length ? "dk" : "ok";

    var verdict, sub;
    if (st === "bad") {
      verdict = "<em>Looks not allowed</em>: " + money(q) + " of the " + money(all) + " added";
      sub = bad[0].why + "." + (bad.length > 1 ? " There " + (bad.length === 2 ? "is 1 more point" : "are " + (bad.length - 1) + " more points") + " below." : "");
    } else if (st === "dk") {
      verdict = "<em>Not clear</em> if the charges are allowed";
      sub = gate || dk[0].why + ".";
    } else {
      verdict = "<em>Looks allowed</em>: the " + money(all) + " added";
      sub = "Nothing here breaks RBI’s rule on late payment penalties.";
    }
    var rows = [["Amount to question", st === "bad" ? money(q) : st === "ok" ? "None" : "Ask first"], ["Normal interest for " + days + (days === 1 ? " day" : " days"), money(normal)]];
    if (pen) rows.push(["Penalty as a share of the late amount", T.pct(pen / due, 2)]);

    var notes = [], steps = ["Pay the late EMI if you have not. Interest runs until you do."];
    if (!gate && pen && v.how === "rate") notes.push("The lender may say a separate penalty was due instead. Ask to see its written policy and the line in your agreement.");
    if (!gate && pen && v.how !== "rate" && v.disc === "yes") notes.push("RBI sets no upper limit on a penalty, but says it must be reasonable. If yours seems too high for the delay, ask for the lender’s policy.");
    if (!gate && bad.length && pen && v.disc !== "yes") notes.push("Check your agreement too: RBI says the penalty must be stated there.");
    if (st !== "bad" && !nint) notes.push("Normal interest on the late EMI, about " + money(normal) + ", can be added on top.");
    if (st !== "ok") steps.push("Copy the letter and send it to the lender’s grievance officer. Note the complaint number.");
    if (st === "bad") steps.push("No reply in 30 days, or a bad one? See the RBI Ombudsman’s site, cms.rbi.org.in.");
    if (st === "ok") steps.push("Set a reminder or auto-debit a day or two before the next EMI.");

    var html = "", letter = "";
    if (st !== "ok") {
      var L = ["To: The Grievance Officer, [name of lender]", "Date: [date]", "", "Subject: Charges added for a late payment", "", "Dear Sir or Madam,", "",
        "A payment of " + money(due) + " on my loan was " + days + (days === 1 ? " day" : " days") + " late. Loan reference: [number]. On or around " + Q.words(cd) + " you added these charges:"];
      items.forEach(function (i) { L.push("- " + i.name + ": " + money(i.amt) + (i.st === "bad" ? ". " + i.why.replace(/your loan/g, "my loan") + "." : "")); });
      L.push("");
      if (st === "bad") L.push("From what I have read of the Reserve Bank of India’s Responsible Business Conduct Directions, 2025, for your type of lender (" + D.para[v.lender] + "), " + money(q) + " of this does not look allowed.", "");
      L.push("Please:", "- show how each charge was worked out, with its dates, and the line in my agreement that states it;",
        "- " + (st === "bad" ? "return what is not allowed, " + money(q) + " by my count, or give me your reason in writing;" : "return anything that the Reserve Bank’s directions do not allow;"),
        "- give me a complaint number and a written reply.", "", "Yours faithfully,", "[Your name]");
      letter = L.join("\n");
      html = '<p><b>A letter you can copy</b></p><p>Fill the blanks and keep only what is true.</p><textarea id="lc-letter" class="lc-m" readonly aria-label="Letter you can copy">' + TB.esc(letter) +
        '</textarea><p><button type="button" class="btn ghost small" data-copy-from="lc-letter">Copy the letter</button></p>';
    }
    return {
      verdict: verdict, sub: sub, rows: rows, notes: notes, html: html,
      table: { cls: "lc-t", head: ["What was added", "Amount", "How it looks", "Why"], rows: items.map(function (i) { return [i.name, i.amt, STATE[i.st], gate ? "See the note above" : i.why]; }) },
      next: '<p><b>What to do</b></p><ul class="lc-l"><li>' + steps.join("</li><li>") + "</li></ul>",
      work: [["Normal interest on the late amount", money(due) + " × " + T.pct(rate / 100, 2) + " × " + days + " ÷ " + D.year, Math.round(normal)]].concat(bad.map(function (i) { return ["To question: " + i.name.toLowerCase(), i.why, i.q]; })),
      csv: [["Charge", "Amount", "How it looks", "Why"]].concat(items.map(function (i) { return [i.name, i.amt, STATE[i.st], i.why]; })),
      text: T.strip(verdict) + ". " + sub,
      n: { state: st, q: q, normal: Math.round(normal), gate: gate ? 1 : 0, all: all, letter: letter }
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
