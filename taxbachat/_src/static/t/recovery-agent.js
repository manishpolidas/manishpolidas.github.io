/* Loan recovery call or visit: does it go against the RBI directions? (tools/recovery_agent.py quotes the paragraphs.)
   The date of the event picks the rule: before K.newFrom the 2025 directions, from it the 2026 amendments.
   Each ticked item is "yes" (the text names it) or "may" (the text for that date and lender does not name it clearly). */
(function () {
  var TB = window.TB, T = TB.T, Q = TB.eq, K = T.data() || {}, SLUG = "loan-recovery-agent-checker";
  var KIND = { call: "phone call", msg: "message", visit: "visit" };
  var SLOT = { b8: "before 8 in the morning", b9: "between 8 and 9 in the morning", day: "between 9 in the morning and 6 in the evening", a6: "after 6 and by 7 in the evening", a7: "after 7 in the evening" };
  // name in the result, words in the letter
  var ITEM = {
    harm: ["Force, or a threat of it", "Force was used, or harm was threatened: [what was done or said]."],
    abuse: ["Threats or insults", "I was threatened or insulted. The words were: [words used]."],
    shame: ["Shaming you in public or online", "I was shamed in public or online: [where and how]."],
    rel: ["Bothering family, friends or workplace", "My family, friends or workplace were contacted about it: [who and when]."],
    many: ["Calling or messaging again and again", "I was contacted again and again: [number of times and dates]."],
    anon: ["Not saying who they were", "The person would not say who they were. The number was [number]."],
    lie: ["False statements about the debt", "I was told something false: [what was said, and what is true]."],
    bad: ["Coming at a time of death, illness or a wedding", "It was at a time of [bereavement, medical emergency or wedding]."],
    noid: ["No identity card or letter", "The person showed no identity card or letter of authority."],
    norec: ["No receipt for money paid", "I paid [amount] on [date] and got no receipt."]
  };

  function old(key, co, mic) {     // what the text before 2027 said, by lender and loan
    if (key === "norec") return "may";
    if (key === "bad") return co === "hfc" ? "yes" : "may";
    if (key === "noid") return co === "hfc" || mic ? "yes" : "may";
    if (key === "anon") return co === "bank" && mic ? "may" : "yes";
    if (key === "many" || key === "lie") return co === "hfc" && !mic ? "may" : "yes";
    return "yes";
  }

  function calc(v) {
    var n = { rule: "", state: "", time: "", yes: 0, may: 0, keep: "" };
    var no = function (s) { return { empty: true, emptySub: s, n: n }; };
    var ed = v.ed || "", kind = KIND[v.kind] ? v.kind : "call", co = v.co || "bank", mic = v.mic === "yes", slot = SLOT[v.slot] ? v.slot : "";
    var keys = Object.keys(ITEM).filter(function (k) { return v[k] === true; });
    if (ed && !Q.valid(ed)) return no("Check the date.");
    if (!ed) return no("Enter the date of the call or visit.");
    if (!slot && !keys.length) return no("Choose the time, or tick what happened.");
    if (keys.indexOf("noid") >= 0 && kind !== "visit") return no("Choose “They came in person”, or clear the tick about the identity card.");

    var nw = !Q.before(ed, K.newFrom), rows = [], notes = [], bad = [], own = v.own !== "no", asked = v.ask === "yes";
    n.rule = nw ? "new" : "old";
    var narrow = !nw && mic;       // before 2027 microfinance loans had shorter hours
    var hours = narrow ? "9 in the morning to 6 in the evening" : "8 in the morning to 7 in the evening";
    rows.push(["Rule used", nw ? "RBI’s rule from " + Q.words(K.newFrom) : "RBI’s rule before " + Q.words(K.newFrom)]);

    if (slot) {
      var out = slot === "b8" || slot === "a7" || (narrow && (slot === "b9" || slot === "a6"));
      if (!out) n.time = "ok";
      else if (asked) n.time = "asked";
      else if (!own) n.time = "may";
      else if (nw || kind === "call" || (co === "hfc" && !mic)) n.time = "yes";
      else n.time = "may";
      rows.push(["Allowed hours", hours]);
      rows.push(["The time", { ok: "Within the allowed hours", asked: "Outside the hours, but you had asked for it", yes: "Goes against the rule", may: "May go against the rule" }[n.time]]);
      if (n.time === "may") notes.push(!own ? "The hours rule speaks of the borrower and the guarantor. If the loan is not yours, say that first in your complaint." : "The rule before 2027 gave hours for calls. It did not name messages or visits, so call it unfair pressure at an odd hour.");
      if (n.time === "yes" || n.time === "may") bad.push([n.time, "It was " + SLOT[slot] + ", outside the hours of " + hours + ". I had not asked for contact at that time."]);
    }
    keys.forEach(function (k) {
      var s = nw ? "yes" : old(k, co, mic);
      rows.push([ITEM[k][0], s === "yes" ? "Goes against the rule" : "May go against the rule"]);
      bad.push([s, ITEM[k][1]]);
    });
    n.yes = bad.filter(function (b) { return b[0] === "yes"; }).length;
    n.may = bad.length - n.yes;
    if (bad.some(function (b) { return b[0] === "may"; }) && keys.length && !nw) notes.push("“May” means the text for that date and lender does not name this clearly. You can still complain about it.");

    var harm = v.harm === true, verdict, sub, other = co === "oth";
    if (other) {
      n.state = "other";
      verdict = "It depends on <em>who the lender is</em>";
      sub = "These rules bind banks, finance companies and housing finance companies. Find the lender’s name in your loan papers. If it is one of those, choose it here. Threats and force can be a police matter whoever the lender is.";
    } else if (n.yes) {
      n.state = "yes";
      verdict = "This <em>goes against</em> RBI’s rule";
      sub = (n.yes === 1 ? "One thing" : n.yes + " things") + " you told us about " + (n.yes === 1 ? "is" : "are") + " not allowed. " + (own ? "You can complain, but the loan is still owed." : "You can complain.");
    } else if (n.may) {
      n.state = "may";
      verdict = "This <em>may go against</em> RBI’s rule";
      sub = "The rule for that date does not name it clearly, but it does bar harassment. " + (own ? "You can complain, but the loan is still owed." : "You can complain.");
    } else {
      n.state = "ok";
      verdict = "The time was <em>allowed</em>";
      sub = (n.time === "asked" ? "You had asked for contact at that time." : "The rule allows contact from " + hours + ".") + " Tick anything else that happened." + (own ? " The loan is still owed." : "");
    }
    if (other) rows = rows.filter(function (r) { return r[0] === "Allowed hours"; }).map(function (r) { return ["Hours, if it is one of those lenders", r[1]]; });

    if (nw && kind === "call" && !other) {
      n.keep = Q.addMonths(ed, K.keepMonths);
      rows.push(["Lender must keep the call recording", "For " + K.keepMonths + " months, to about " + Q.words(n.keep)]);
    }
    if (own) rows.push(["Your loan", "Still owed. A complaint does not cancel it"]);
    if (Q.before(ed, K.textFrom)) notes.push("The older text we read is dated " + Q.words(K.textFrom) + ". Your date is earlier, under circulars we have not read, so take this as a guide.");
    if (Q.before(Q.today(), ed)) notes.push("That date has not come yet. Check it.");

    var steps = [];
    if (harm || v.abuse === true) steps.push("If you feel unsafe now, call 112. A threat or an attack can also be reported at your police station.");
    if (!own) steps.push("Tell the lender in writing that you do not owe this, and why. Attach the closure letter if you have one.");
    steps.push("Write down the date, time, number, name and words used. Save call logs, messages and photos.");
    if (other) steps.push("Find out who gave the loan before you pay anyone. The agreement or the first credit in your bank account will show it.");
    else if (bad.length) steps.push("Send the letter below to the lender’s grievance officer. Note the complaint number and the date.",
      "No answer in " + K.wait + " days, or a poor one? You may be able to go to the RBI Ombudsman, free.");
    if (own) steps.push("Keep paying what you can, to the loan account only. If you can’t pay in full, ask the lender in writing for a plan.");

    var draft = "";
    if (bad.length && !other) {
      var L = ["To: The Grievance Redressal Officer, [name of lender]", "Date: [date]", "", "Subject: Complaint about a recovery " + KIND[kind] + " on " + Q.words(ed), "", "Dear Sir or Madam,", "",
        "My loan reference is [last few digits only]. On " + Q.words(ed) + ", at [time], I had a " + KIND[kind] + " about this loan from [name or number, if known]."];
      bad.forEach(function (b, i) { L.push((i + 1) + ". " + b[1]); });
      L.push("", "I believe this goes against the Reserve Bank of India’s directions on " + (nw ? "conduct in the recovery of loan dues, in force from " + Q.words(K.newFrom) + "." : "recovery agents and harassment of borrowers."), "", "Please:",
        "- stop this, and tell me in writing what you have done;", "- tell me the name of the recovery agency and the person who contacted me;");
      if (n.keep) L.push("- keep the recording of this call safe while my complaint is open;");
      if (nw) L.push("- send me your policy on recovery and on compensation for loss;");
      L.push("- contact me only between [time] and [time], at [phone or address];", "- give me a complaint number and a written answer.", "",
        own ? "I am not refusing to pay. Please send me a statement of what is due, and tell me what choices I have to pay it: [your request]." : "I do not owe this loan because [reason]. Please correct your records and confirm this in writing.",
        "", "Yours faithfully,", "[Your name]");
      draft = L.join("\n");
    }
    n.letter = draft;
    return {
      verdict: verdict, sub: sub, rows: rows, notes: notes, hint: harm ? "If you are in danger, or someone is hurt, call 112 first." : "",
      html: draft ? '<h3>A letter to edit</h3><p>Your own words to the lender. Fill the blanks and keep only what is true.</p><div class="ra-s" id="ra-msg">' + TB.esc(draft) +
        '</div><p><button type="button" class="btn ghost small" data-copy-from="ra-msg">Copy the letter</button></p>' : "",
      next: '<p><b>What to do</b></p><ul class="ra-l"><li>' + steps.join("</li><li>") + "</li></ul>",
      n: n, text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
