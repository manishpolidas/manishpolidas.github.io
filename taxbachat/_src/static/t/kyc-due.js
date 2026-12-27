/* KYC update due dates under paragraph 42 of the RBI KYC directions (tools/kyc_due.py quotes it).
   Gap from the last KYC: 2, 8 or 10 years. A low-risk person has one more year, or up to 30 June 2026 if later.
   The bank keeps the risk group secret, so "I don't know" shows all three dates. */
(function () {
  var T = TB.T, Q = TB.eq, K = T.data(), SLUG = "kyc-update-due-checker";
  var NAME = { high: "High risk", med: "Medium risk", low: "Low risk" };

  function calc(v) {
    var no = function (s) { return { empty: true, emptySub: s, n: { state: "" } }; };
    var kd = v.kd || "", today = Q.today(), w = Q.words;
    if (!kd) return no("Enter the date you last did KYC.");
    if (!Q.valid(kd) || Q.before(kd, "1950-01-01")) return no("Check the date you last did KYC.");
    if (Q.before(today, kd)) return no("Check the date: it is after today.");
    var me = v.who !== "biz", risk = NAME[v.risk] ? v.risk : "un", chg = v.chg || "no", lim = v.lim === "yes";
    var due = {}, late = function (d) { return Q.before(d, today); };
    ["high", "med", "low"].forEach(function (k) { due[k] = Q.addMonths(kd, 12 * K[k]); });
    var extra = "";
    if (me) { extra = Q.addMonths(due.low, K.extraMonths); if (Q.before(extra, K.extraMin)) extra = K.extraMin; }
    var state, verdict, sub, rows = [["Last KYC", w(kd)]], notes = [], ev = [], hint = "", inExtra = me && late(due.low) && !late(extra);

    if (risk === "un") {
      if (!late(due.high)) {
        state = "none";
        verdict = "Not due before <em>" + w(due.high) + "</em>";
        sub = "That is the earliest date in RBI’s rule, for the high-risk group. Your bank can still ask sooner.";
      } else if (!late(due.low)) {
        state = "maybe";
        verdict = "It <em>may be due</em>. Ask your bank";
        sub = "It depends on your risk group, which the bank keeps to itself. It is due by " + w(due.low) + " at the latest.";
      } else {
        state = "due";
        verdict = "Your KYC update is <em>due</em>";
        sub = "Even for the lowest risk group, it fell due on " + w(due.low) + "." + (inExtra ? " A low-risk person has extra time up to " + w(extra) + "." : "");
      }
      ["high", "med", "low"].forEach(function (k) { rows.push(["If " + NAME[k].toLowerCase() + ": every " + K[k] + " years", w(due[k])]); });
      if (me) rows.push(["Extra time, if low risk", "Up to " + w(extra)]);
    } else {
      var d = due[risk], g = risk === "low" ? extra : "";
      rows.push([NAME[risk] + ": every " + K[risk] + " years", w(d)]);
      if (g) rows.push(["Extra time", "Up to " + w(g)]);
      if (!late(d)) {
        state = "none";
        verdict = "Next due by <em>" + w(d) + "</em>";
        sub = "Your bank’s own policy can ask sooner. If it writes to you, go by its date.";
      } else if (g && !late(g)) {
        state = "extra";
        verdict = "Due now. You have until <em>" + w(g) + "</em>";
        sub = "It fell due on " + w(d) + ". In the extra time the bank must let a low-risk person use the account as normal.";
      } else {
        state = "due";
        verdict = "It has been due since <em>" + w(d) + "</em>";
        sub = g ? "The extra time ended on " + w(g) + ". Update it now." : "The rule gives no extra time here. Update it now.";
      }
    }
    if (lim) {
      if (me && inExtra && (risk === "low" || risk === "un")) hint = (risk === "un" ? "If the bank has you as low risk, it" : "The bank") + " should not stop the account only because KYC is late, up to " + w(extra) + ". Ask for the reason in writing.";
      else hint = "Ask the bank for the reason in writing, and do the update at the branch. If it is about a suspicious payment and not KYC, the steps are different.";
    }
    var evt = function (iso, name, line) { if (!Q.before(iso, today)) ev.push({ iso: iso, slug: SLUG, name: name, line: line }); };
    var SAFE = "Go to the branch or open the bank’s own app. Never use a link from a message.";
    if (risk === "un") { if (state === "none") evt(due.high, "Ask the bank if a KYC update is due", SAFE); else evt(due.low, "Bank KYC update due at the latest", SAFE); }
    else { evt(due[risk], "Bank KYC update due", SAFE); }
    if (inExtra && (risk === "un" || risk === "low")) evt(extra, "Extra time for the bank KYC update ends", SAFE);

    var steps = [];
    if (state === "maybe" || state === "none") steps.push("Ask the bank for your KYC due date, at the branch or on the number printed on your card.");
    if (chg === "no") steps.push(me ? "Tell the bank nothing has changed. A declaration is enough, unless its papers for you are old or expired."
      : "An authorised person can declare that nothing has changed. The bank will also check who owns or controls the business.");
    else if (chg === "addr" && me) steps.push("Declare your new address to the bank. It must check it within two months, and may ask for proof.");
    else steps.push(me ? "Show the bank your new documents. It may do full KYC again. Changed papers should reach it within 30 days of the change." : "Expect full KYC again, as for a new customer.");
    steps.push("Use the branch, the bank’s own app or net banking, an ATM or a letter. Never a link from a message.", "Ask for a receipt with the date, and keep it.");
    if (lim) steps.push("Not solved in 30 days? You can go to the RBI Ombudsman.");

    var our = me ? "my" : "our", I = me ? "I" : "We", my = me ? "My" : "Our";
    var L = ["To: The Branch Manager, [name of bank and branch]", "Date: [date]", "", "Subject: KYC update for " + our + " account", "", "Dear Sir or Madam,", "",
      "1. " + my + " KYC was last done on " + w(kd) + ".",
      "2. " + (chg === "no" ? "Nothing in " + our + " KYC details has changed. Please tell me if this letter is enough as " + our + " declaration."
        : chg === "addr" ? "Only " + our + " address has changed. The new address is: [address]." : our.charAt(0).toUpperCase() + our.slice(1) + " documents or details have changed. " + I + " will show the new ones at the branch.")];
    if (lim) L.push("3. The account has been stopped or limited since [date].");
    L.push("", "Please:", "(a) tell me in writing the date by which " + our + " KYC update is due;", "(b) give me a dated receipt for this letter and any papers with it;",
      "(c) tell me when your records have been updated" + (lim ? ";" : "."));
    if (lim) {
      L.push("(d) tell me in writing why the account was stopped or limited, and what will restore it" + (me ? ";" : "."));
      if (me) L.push("(e) if the only reason is a late KYC update, apply the extra time that the Reserve Bank of India’s KYC directions give to low-risk individual customers, if it covers me.");
    }
    L.push("", "I have not written the account number or any ID number here. I will give what is needed at the branch.", "", "Yours faithfully,", "[Your name]");

    return {
      verdict: verdict, sub: sub, rows: rows, hint: hint, notes: notes,
      html: (ev.length ? "<p>" + ev.map(function (e) {
        return '<button type="button" class="btn ghost small" data-ics-one="' + TB.esc(JSON.stringify(e)) + '" data-file="kyc-' + e.iso + '.ics">Add ' + w(e.iso) + " to my calendar</button>";
      }).join(" ") + "</p>" : "") + "<h3>A letter to edit</h3><p>Your own words to the bank. Fill the blanks, and keep only what is true.</p>" +
        '<div class="ky-s" id="ky-msg">' + TB.esc(L.join("\n")) + '</div><p><button type="button" class="btn ghost small" data-copy-from="ky-msg">Copy the letter</button></p>',
      next: '<p><b>What to do</b></p><ul class="ky-l"><li>' + steps.join("</li><li>") + "</li></ul>",
      n: { state: state, high: due.high, med: due.med, low: due.low, extra: extra, events: ev.length, letter: L.length },
      text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
