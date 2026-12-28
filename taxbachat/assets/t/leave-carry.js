/* Unused leave: carry forward, cash or lapse (tools/leave_carry.py quotes section 32 and holds LAW).
   Covered: refused days carry with no limit, up to 30 of the rest carry, the rest can be paid in cash.
   Not covered: only the company's own limit is applied, if typed. Not sure: the law's answer is shown as "if". */
(function () {
  var TB = window.TB, T = TB.T, m2 = TB.gstb.m2, D = T.data() || {}, SLUG = "leave-carry-forward-checker";
  var r2 = function (x) { return Math.round(x * 100) / 100; };
  var d = function (x) { x = r2(x); return x + (x === 1 ? " day" : " days"); };

  function calc(v) {
    var stop = function (s) { return { empty: true, emptySub: s }; };
    var N = function (k) { return Math.max(0, +v[k] || 0); };
    var bal = N("bal"), ref = N("ref"), cap = N("cap"), pay = N("pay"), worked = N("worked"), told = !!(v._given ? v._given.cap : v.cap != null && v.cap !== "");
    if (!bal) return stop("Enter your unused earned leave in days.");
    if (bal > 1000) return stop("Enter your unused leave in days, up to 1,000.");
    if (ref > bal) return stop("Enter refused days that are part of your unused leave, so not more than " + d(bal) + ".");
    if (worked > 366) return stop("Enter the days you worked this year, up to 366.");

    var out = v.place === "gov" ? "gov" : v.job === "m" ? "mgr" : v.job === "s2" ? "sup" : v.place === "few" ? "few" : "";
    var state = out ? "policy" : v.place === "dk" || v.job === "dk" ? "maybe" : "law";
    var rest = bal - ref, keep = r2(Math.min(rest, D.cap) + ref), cash = r2(bal - keep);
    var pKeep = told ? r2(Math.min(bal, cap)) : bal, lapse = r2(bal - pKeep), gap = told ? r2(Math.max(0, keep - pKeep)) : 0;
    var verdict, sub, rows, notes = [], steps = [], asks;

    if (state === "policy") {
      verdict = told ? (lapse ? "<em>" + d(lapse) + "</em> may lapse under your company’s rule" : "Your company’s rule lets you <em>keep all " + d(bal) + "</em>") : "Your <em>company’s policy</em> decides";
      sub = { gov: "The labour code’s leave rule does not cover government offices. Your service rules apply.",
        mgr: "The labour code’s leave rule does not cover people who are mainly managers.",
        sup: "The labour code’s leave rule does not cover supervisors paid more than ₹18,000 a month.",
        few: "The labour code’s leave rule is for places with 10 or more workers." }[out] + (out === "gov" ? "" : " Your contract and your state’s shop law may still protect you.");
      rows = told ? [["Carries forward", d(pKeep)], ["May lapse", d(lapse)]] : [["Unused leave", d(bal)]];
      if (told && lapse && pay) rows.push(["Worth of those days", m2(lapse * pay)]);
      if (out === "few") notes.push("Work the government has marked as dangerous can be covered even with fewer than 10 workers.");
      steps.push("Read the leave part of your contract and the company policy. Look for “carry forward”, “encash” and “lapse”.");
      if (out !== "gov") steps.push("Ask the labour office if your state’s shop law has a leave rule for you.");
      steps.push(lapse || !told ? "Send the message below. Ask to take the days, carry them or be paid for them." : "Get your new leave balance in writing in January.");
      asks = ["how many days I can carry to next year;", "if I can be paid for the days that cannot be carried, and at what rate for a day;", "the last date to take or claim them."];
    } else {
      var law = state === "law";
      verdict = (law ? "" : "If the law covers you: ") + (law ? "Your leave <em>should not just lapse</em>" : "your leave <em>should not just lapse</em>");
      sub = d(keep) + " can carry forward" + (cash ? ", and you can ask to be paid for the other " + d(cash) + "." : ". You can also ask for cash at the end of the year.");
      rows = [["Carries forward to next year", d(keep)], ["You can ask to be paid for", cash ? d(cash) + (pay ? " = " + m2(cash * pay) : "") : "Any of the " + d(bal) + (pay ? ", up to " + m2(bal * pay) : "")]];
      if (told) rows.push(["Your company’s limit", d(cap)]);
      if (gap) notes.push("Your company’s limit is " + d(gap) + " less than the law seems to let you carry. Ask HR to look at it again.");
      if (told && cap > keep) notes.push("Your company lets you carry more than the law’s limit. Ask HR to confirm that in writing.");
      if (worked) {
        var earn = worked >= D.minDays ? r2(Math.floor(worked / D.per)) : 0;
        rows.push(["The law gives you for this year", earn ? "About " + d(earn) : "Nothing yet: it needs " + D.minDays + " days of work"]);
        if (bal > earn) notes.push("Some of your days may be from earlier years, or extra leave from your company. For extra leave its own policy may decide. Ask HR.");
      } else notes.push("If your company gives more leave than the law asks, its own policy may decide what happens to the extra days.");
      if (!law) notes.push("The law covers places with 10 or more workers. It leaves out managers, and supervisors paid more than ₹18,000 a month.");
      if (ref) notes.push("Keep proof that you asked for the " + d(ref) + " and did not get it, such as emails or the leave app.");
      steps.push("Save a copy of your leave record before the year ends.", "Send the message below to HR. Do it before the end of December: the cash is paid when you ask.", "No answer or a no? Ask for the policy line in writing, then go to the labour office.");
      asks = ["carry forward " + d(keep) + " to next year;", cash ? "pay me for the other " + d(cash) + ", and tell me the rate for a day;" : "tell me how I can ask for cash instead, and the rate for a day;", "confirm my new leave balance."];
    }
    var L = ["Subject: My unused earned leave", "", "Dear [name],", "", "I have " + d(bal) + " of unused earned leave as on [date]." + (ref ? " I had asked for " + d(ref) + " of this but it was not given." : ""), "",
      state === "policy" ? "Please tell me in writing:" : "Please:"].concat(asks.map(function (a, i) { return (i + 1) + ". " + a; }));
    L[L.length - 1] = L[L.length - 1].replace(/;$/, ".");
    if (state === "law") L.push("", "I understand that section 32 of the Occupational Safety, Health and Working Conditions Code, 2020 lets a worker carry forward up to " + D.cap + " days, and ask for cash at the end of the year." + (ref ? " It lets refused leave carry forward without a limit." : ""));
    if (state === "maybe") L.push("", "Please also tell me if section 32 of the Occupational Safety, Health and Working Conditions Code, 2020 covers my job. If you think it does not, please say why.");
    if (state !== "policy") L.push("", "If a different rule applies to me, please send me that rule.");
    L.push("", "Thank you,", "[Your name]");
    var letter = L.join("\n");

    return {
      verdict: verdict, sub: sub, rows: rows, notes: notes,
      html: '<p><b>A message you can send to HR</b></p><p>Fill the blanks and keep only what is true.</p><textarea id="lcf-letter" class="lcf-m" readonly aria-label="Message you can copy">' + TB.esc(letter) +
        '</textarea><p><button type="button" class="btn ghost small" data-copy-from="lcf-letter">Copy the message</button></p>',
      next: '<p><b>What to do</b></p><ul class="lcf-l"><li>' + steps.join("</li><li>") + "</li></ul>",
      csv: [["Item", "Value"]].concat(rows), text: T.strip(verdict) + ". " + sub,
      n: { state: state, why: out, keep: state === "policy" ? pKeep : keep, cash: state === "policy" ? 0 : cash, lapse: state === "policy" ? lapse : 0, gap: state === "policy" ? 0 : gap, value: r2((state === "policy" ? lapse : cash) * pay), letter: letter }
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
