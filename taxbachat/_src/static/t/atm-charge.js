/* ATM and low balance charges against RBI's rules (tools/bank_debits.py quotes them).
     other banks' free uses = the lower of 5 and (metro uses, up to 3, + uses elsewhere)
     most for ATM = uses over the free ones x 23, plus GST if the visitor's figures include it
   The letter leaves [blanks]: no names or account numbers are asked for. */
(function () {
  var TB = window.TB, T = TB.T, K = T.data() || {}, SLUG = "atm-and-balance-charge-checker";
  var r2 = function (x) { return Math.round(x * 100 + 1e-7) / 100; };
  var money = function (x) { return x % 1 ? "₹" + x.toLocaleString("en-IN", { minimumFractionDigits: 2, maximumFractionDigits: 2 }) : T.money(x); };
  var times = function (c) { return c + (c === 1 ? " use" : " uses"); };

  function calc(v) {
    var n = { state: "", free: null, over: null, atmMost: null, atmExtra: 0, minMost: null, minExtra: 0, total: 0, why: [] };
    var has = function (k) { return !!(v._given && v._given[k]); };   // a blank box reads as 0, so ask if it was filled
    var c = function (k) { return Math.max(0, Math.round(v[k] || 0)); };
    var own = c("own"), ownq = c("ownq"), met = c("met"), non = c("non"), oth = c("other"), atmc = v.atmc || 0, minc = v.minc || 0;
    var acct = v.acct || "sb", uses = own + ownq + met + non, tax = 1 + (v.gst || 0) / 100;
    if (!uses && !atmc && !minc) return { empty: true, emptySub: "Enter how often you used ATMs, or the low balance charge.", n: n };
    if (atmc && !uses) return { empty: true, emptySub: "Enter how many times you used ATMs that month.", n: n };
    if ((v.gst || 0) > 100 || (v.pct || 0) > 100) return { empty: true, emptySub: "Enter a rate between 0 and 100.", n: n };
    var rows = [], notes = [], pts = [], hint = "", covered = false;
    var why = function (id, line) { n.why.push(id); pts.push(line); };

    if (uses && acct === "oth") notes.push("RBI’s free ATM uses are for savings accounts. For a current or other account, check your bank’s own list of charges.");
    else if (uses) {
      covered = true;
      if (acct === "bsbd") {
        var cash = own + met + non;
        n.free = Math.min(cash + oth, K.basic);
        n.over = Math.min(cash, Math.max(0, cash + oth - K.basic));
        rows.push(["Withdrawals counted", String(cash + oth) + ", of which " + n.free + " free"]);
        if (ownq) notes.push("The basic account rule counts withdrawals. Balance checks and the like at your own bank’s ATM are left out here.");
        if (met + non) notes.push("Uses of other banks’ ATMs are counted as withdrawals. If some were only balance checks, take them out.");
      } else {
        var mine = v.when === "old" ? own : own + ownq, freeOwn = Math.min(mine, K.own), freeOth = Math.min(K.most, Math.min(met, K.metro) + Math.min(non, K.non));
        n.free = freeOwn + freeOth; n.over = mine - freeOwn + met + non - freeOth;
        if (mine || ownq) rows.push(["Your own bank’s ATMs", times(mine) + " counted, " + freeOwn + " free"]);
        if (met + non) rows.push(["Other banks’ ATMs", times(met + non) + ", " + freeOth + " free"]);
        if (v.when === "old" && ownq) notes.push("Before 27 November 2026, balance checks at your own bank’s ATM did not use up the free ones.");
      }
      n.atmMost = r2(n.over * K.cap * tax);
      rows.push(["Uses the bank may charge for", String(n.over)], ["Most it may charge for them", money(n.atmMost)]);
      if (atmc) {
        rows.push(["ATM charges cut", money(atmc)]);
        n.atmExtra = Math.max(0, r2(atmc - n.atmMost));
        if (n.atmExtra < 0.5) n.atmExtra = 0;                                         // rounding of tax
        if (n.atmExtra) why("atm", "ATM charges of " + money(atmc) + " were cut. " + (n.over ? "Only " + times(n.over) + " went over the free number, so the most was " + money(n.atmMost) + "." : "I had not gone over the free number of uses."));
        if (n.atmExtra && !(v.gst > 0)) hint = "If the ATM charge you typed has GST in it, add the GST rate under More details. The extra will be less.";
      }
    }

    if (minc && acct === "oth") notes.push("The low balance rules here are for savings accounts. For a current or other account, check your bank’s own list of charges.");
    else if (minc) {
      covered = true;
      var known = has("need") && has("had"), gap = known ? (v.need || 0) - (v.had || 0) : null, all = "", part = 0;
      rows.push(["Low balance charge cut", money(minc)]);
      if (acct === "bsbd") { all = "basic"; why(all, "Mine is a basic savings account, which needs no minimum balance."); }
      if (v.spec === "inop") { all = "inop"; why(all, "The bank treats my account as inoperative. It can’t levy a low balance charge on such an account."); }
      if (v.spec === "schol") { all = "schol"; why(all, "It is a student’s account for a government scholarship, which must be free from a minimum balance."); }
      if (!all) {
        if (known && gap <= 0) { all = "noshort"; why(all, "I had to keep " + money(v.need || 0) + " and kept " + money(v.had || 0) + ", so there was no shortfall."); }
        if (v.warn === "none") { all = "nowarn"; why(all, "I got no message giving me a month to bring the balance back up."); }
        if (v.warn === "late") { all = "late"; why(all, "The charge came less than a month after the bank’s message about the low balance."); }
        if (v.fixed === "yes" && v.warn !== "none") { all = "fixed"; why(all, "I brought the balance back up within a month of the bank’s message."); }
        if (known && gap > 0) {
          rows.push(["You were short by", money(gap)]);
          if (v.pct > 0) {
            n.minMost = r2(gap * v.pct / 100 * tax);
            rows.push(["Charge at your bank’s rate", money(n.minMost)]);
            var ex = r2(minc - n.minMost);
            if (ex >= 0.5) { part = ex; why("rate", "At the listed rate of " + v.pct + "% of the shortfall, the charge comes to " + money(n.minMost) + ", not " + money(minc) + "."); }
          } else if (!all) notes.push("The charge must be a fixed percent of what you were short by. Find that rate in your bank’s list and add it under More details to check the sum.");
        }
      }
      if (has("left") && r2((v.left || 0) - minc) < 0) {
        var below = Math.min(minc, r2(minc - (v.left || 0)));
        part = Math.max(part, below);
        why("below", "The charge took the balance below zero, by " + money(below) + ". That must not happen because of this charge alone.");
      }
      n.minExtra = all ? minc : part;
      if (!all && v.warn === "ns") notes.push("Look for a message about the low balance. The bank must send one and give you a month before it charges.");
    }

    n.total = r2(n.atmExtra + n.minExtra);
    var verdict, sub, steps = [], html = "";
    if (!covered) {
      n.state = "out"; verdict = "These rules <em>do not cover this account</em>"; sub = "RBI’s free ATM uses and low balance rules are for savings accounts.";
      steps.push("Open your bank’s list of charges on its website, and match each charge to it.", "Ask the bank to explain in writing any charge that is not on the list.");
    } else if (n.total > 0) {
      n.state = "extra"; verdict = "You can question <em>" + money(n.total) + "</em>";
      sub = n.atmExtra && n.minExtra ? money(n.atmExtra) + " of ATM charges and " + money(n.minExtra) + " of low balance charge." : n.atmExtra ? "The ATM charge is more than RBI’s limit allows for these uses." : "The low balance charge does not fit RBI’s rules on what you entered.";
      rows.push(["To question in all", money(n.total)]);
      n.letter = ["To: The Branch Manager, [name of bank and branch]", "Date: [date]", "", "Subject: Charges cut from my account in [month]", "", "I ask you to look again at these charges:"].concat(
        pts.map(function (p, i) { return (i + 1) + ". " + p; }), ["", "Please:", "- return " + money(n.total) + ", with any tax taken on it, or tell me in writing why it was due;",
          "- show me the entry in your list of charges, and the dates of any messages you sent me;", "- give me a complaint number.", "", "I have not written my full account number here.", "", "[Your name]"]).join("\n");
      html = "<h3>Why</h3><ul class=\"bd-l\"><li>" + pts.map(TB.esc).join("</li><li>") + '</li></ul><h3>A letter to edit</h3><p>Fill the blanks, and keep only what is true.</p><textarea id="bd-draft" class="bd-m" readonly aria-label="A letter to edit">' +
        TB.esc(n.letter) + '</textarea><p><button type="button" class="btn ghost small" data-copy-from="bd-draft">Copy</button></p>';
      steps.push("Match the charges with your statement and your bank’s list. It may give more free uses than this.", "Send the letter and note the complaint number.",
        '<a href="' + TB.base + 'bank-complaint-escalation/">No answer? See when to go to the RBI Ombudsman</a>.');
    } else if (atmc || minc) {
      n.state = "fits"; verdict = "Nothing here <em>looks too high</em>"; sub = "On what you entered, the charges fit RBI’s rules. Your bank’s own list may still be kinder.";
      steps.push("Check your bank’s list of charges. It may give more free uses, or a lower charge.");
    } else {
      n.state = "most"; verdict = n.atmMost ? "The bank may charge up to <em>" + money(n.atmMost) + "</em>" : "<em>No ATM charge</em> should apply";
      sub = n.atmMost ? "For " + times(n.over) + " over the free number" + (v.gst > 0 ? ", tax included." : ", plus tax.") : "You are within the free number of uses.";
      steps.push("See a higher charge on your statement? Type it above.");
    }
    if (n.state !== "out" && acct === "sb" && minc) steps.push("Find it hard to keep the balance? Ask to change to a basic savings account, which needs none.");
    return {
      verdict: verdict, sub: sub, rows: rows, notes: notes, hint: hint, html: html,
      next: '<p><b>What to do</b></p><ul class="bd-l"><li>' + steps.join("</li><li>") + "</li></ul>",
      n: n, text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
