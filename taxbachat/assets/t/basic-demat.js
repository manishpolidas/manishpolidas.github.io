/* Basic Services Demat Account (tools/basic_demat.py quotes the SEBI circulars).
     counted = value - suspended or delisted;  counted <= K.nil: 0;  <= K.cap: K.fee a year;  above: not a basic account
   One demat account as sole or first holder, held by a person. The letter leaves [blanks]: no account number is asked for. */
(function () {
  var TB = window.TB, T = TB.T, M = T.money, K = T.data(), SLUG = "basic-demat-charge-checker";

  function calc(v) {
    var n = { state: "", max: null, over: 0, letter: "" }, no = function (s) { return { empty: true, emptySub: s, n: n }; };
    var has = function (k) { var e = document.getElementById(k); return !!(v._given || {})[k] && !(e && e.getAttribute("aria-invalid") === "true"); };   // a typed 0 counts; a blank or unreadable box does not
    var num = function (k) { var x = +v[k]; return isFinite(x) && x > 0 ? x : 0; };
    var rows = [], notes = [], steps = [], hint = "", verdict, sub, asks = [], who = v.bdw || "me";
    var pack = function () {
      if (asks.length) {
        var X = ["To: Customer service, [name of demat account provider]", "Date: [date]", "", "Subject: Basic demat account and yearly charge, account [account number]", "", "Dear Sir or Madam,", "",
          "This is my only demat account as sole or first holder. Its value today is about " + M(num("bdv")) + "." + (num("bdc") ? " I am charged " + M(num("bdc")) + " a year for maintenance." : "")];
        X.push("As I understand SEBI’s circulars of 28 June 2024 and 24 December 2025, an account like this should be a Basic Services Demat Account" + (n.max === 0 ? ", with no yearly maintenance charge." : ", with a yearly maintenance charge of at most " + M(K.fee) + "."), "", "Please:");
        asks.forEach(function (a, i) { X.push("(" + "abcdef".charAt(i) + ") " + a + (i === asks.length - 1 ? "." : ";")); });
        X.push("", "Please reply in writing.", "", "Yours faithfully,", "[Your name]", "[Phone or email]");
        n.letter = X.join("\n");
      }
      return {
        verdict: verdict, sub: sub, rows: rows, notes: notes, hint: hint,
        html: n.letter ? '<h3>A letter to edit</h3><p>Your own words to the provider. Fill the blanks, and keep only what is true.</p><div class="bd-s" id="bd-msg">' + TB.esc(n.letter) +
          '</div><p><button type="button" class="btn ghost small" data-copy-from="bd-msg">Copy the letter</button></p>' : "",
        next: '<p><b>What to do</b></p><ul class="bd-l"><li>' + steps.join("</li><li>") + "</li></ul>",
        n: n, text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows)
      };
    };
    if (who === "org") {
      n.state = "org"; verdict = "The basic account is <em>only for people</em>"; sub = "SEBI’s rule is for an individual. A company, firm, HUF or trust pays the normal charge.";
      steps.push("Ask the provider for its list of charges.", "Compare it with other providers before you renew.");
      return pack();
    }
    if (who === "second") {
      n.state = "second"; verdict = "This one depends on <em>the first holder</em>"; sub = "The rule looks at how many demat accounts the first holder has. It does not count against your own.";
      steps.push("Ask the first holder to do this check with their own number of accounts.", "Do you have an account in your own name? Check that one separately.");
      return pack();
    }
    var acc = +v.bdn;
    if (!has("bdn") || !(acc >= 1) || acc % 1) return no("Enter how many demat accounts you have as the only or first holder. This one counts, so 1 or more.");
    if (!has("bdv")) return no("Enter the value of everything in this account. Type 0 if it is empty.");
    var val = num("bdv"), out = num("bdx"), high = num("bdh"), paid = num("bdc"), known = has("bdc");
    if (out > val) return no("Check the suspended or delisted part. It is more than the whole value.");
    var use = val - out, bsda = v.bdk === "bsda", agreed = v.bdr === "yes";
    rows.push(["Value that counts", use || "₹0"]);

    if (acc > 1) {
      n.state = "many"; verdict = "Not with <em>" + acc + " demat accounts</em>";
      sub = "The rule needs just one demat account where you are the only or first holder.";
      rows.push(["Your accounts", String(acc)], ["Accounts allowed", "1"]);
      steps.push("Check each account. An old one you forgot, or an empty one, still counts.", "Do not need one? Ask what it costs to move the shares and close it.");
      if (use <= K.cap) steps.push("When only this account is left, come back. At today’s value the most would be " + (use > K.nil ? M(K.fee) : "₹0") + " a year.");
      if (bsda) notes.push("Yours is called basic now. The provider can move it to the normal charge when it finds the second account.");
      return pack();
    }
    if (use > K.cap) {
      n.state = "over"; verdict = "Over the limit: <em>the normal charge can apply</em>"; sub = "A basic account can hold up to " + M(K.cap) + ". Yours counts as " + M(use) + ".";
      steps.push("Ask the provider for its yearly charge, and compare it with others.", "If the value falls later, check again. Providers look at this every quarter.");
      return pack();
    }
    var max = n.max = use > K.nil ? K.fee : 0, more = known ? Math.max(0, paid - max) : 0;
    n.over = more;
    rows.push(["Most they can charge a year", max || "₹0"]);
    if (known) rows.push(["You pay now", paid || "₹0"]);
    if (more) rows.push(["More than the rule allows", more]);
    var peak = high > K.cap, limit = max ? "<em>at most " + M(max) + "</em> a year" : "<em>zero</em>";
    if (peak) {
      n.state = "peak"; verdict = "Maybe: the value <em>went over " + M(K.cap) + "</em>";
      sub = "The normal charge can start from the day it goes over. Today you are back under, where the charge would be " + (max ? "at most " + M(max) : "zero") + ".";
      if (more) rows[rows.length - 1][0] = "More than a basic account’s charge";
      steps.push("Ask which days they counted, and when the account becomes basic again. The circulars set a check every quarter, but no clear answer for this.");
      asks.push("tell me on which dates the value was above " + M(K.cap) + ", and what was charged for them", "make this a Basic Services Demat Account from the next check, and tell me the date");
    } else if (agreed && !bsda) {
      n.state = "agreed"; verdict = "You qualify, but <em>you agreed to a regular account</em>"; sub = "So the normal charge can stand. With a basic account it would be " + (max ? "at most " + M(max) : "zero") + ".";
      if (more) rows[rows.length - 1][0] = "You could save in a year";
      steps.push("Compare what the regular account gives you with what it costs.", "Want the basic one? Send the letter.");
      notes.push("SEBI’s circulars do not say how to take back this consent. The letter asks for it in plain words.");
      asks.push("note that I no longer agree to a regular account", "change this account to a Basic Services Demat Account, and tell me the date");
    } else if (more) {
      n.state = "high"; verdict = "Your charge should be " + limit; sub = "You pay " + M(paid) + ". That is " + M(more) + " more in a year.";
      steps.push("Look at the bill. Is it the yearly maintenance charge, before tax? Trading and transfer charges are separate.", "Send the letter to the provider.", "No fix? See the SEBI complaint link below.");
      asks.push("change this account to a Basic Services Demat Account, if it is not one", "tell me why I was charged more, and show me my consent if you say I chose a regular account", "return the extra charge, and tell me the date");
      if (v.bdr === "ns") notes.push("If you did agree to a regular account, even in an app, the normal charge can stand. The letter asks them to show it.");
    } else if (known) {
      n.state = "fine"; verdict = "Your charge is <em>within the rule</em>"; sub = "For this value the most is " + (max ? M(max) : "₹0") + " a year. You pay " + (paid ? M(paid) : "nothing") + ".";
      steps.push("Nothing to do now. Check the next bill.", "Before you open another demat account, remember that a second one ends this benefit.");
      if (!bsda) notes.push("It may be a free offer that ends later, not a basic account. Ask which one it is.");
    } else {
      n.state = "fits"; verdict = "Your charge should be " + limit; sub = "You qualify for the basic account. Enter what you pay, to compare.";
      steps.push("Find “AMC” or “maintenance” in your charges or statement.", bsda ? "It is already basic, so this is only a check." : "Send the letter if you are not sure the account is basic.");
      if (!bsda) asks.push("tell me if this is a Basic Services Demat Account", "if it is not, change it to one, and tell me the date", "tell me the yearly maintenance charge");
    }
    if (use > K.nil * 0.9 && use <= K.nil) notes.push("You are close to " + M(K.nil) + ". Above it, the most is " + M(K.fee) + " a year. The circular does not say how the charge is worked out if the value crosses this line during the year.");
    if (use > K.cap * 0.9) notes.push("You are close to " + M(K.cap) + ". If the value goes over it on any day, the normal charge can start from that day.");
    if (max && paid > K.fee && paid <= K.fee * 1.3) notes.push("Is tax included in the figure you typed? Compare the charge before tax.");
    return pack();
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
