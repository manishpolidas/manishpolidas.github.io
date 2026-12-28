/* Paid by 31 March: does it count? (tools/paid_by_march.py quotes the texts A to F).
     both days on or before 31 March -> in;  tax by cheque -> the day the cheque is handed to the bank (B);  PPF and post office by cheque -> the day it clears (A)
     anything else that lands after 31 March -> not confirmed, treat as at risk.  No "latest safe day" is given: no official source read sets one. */
(function () {
  var TB = window.TB, T = TB.T, Q = TB.eq, D = T.data() || {}, SLUG = "paid-by-31-march-checker";
  var W = {
    ppf: ["the account", "the passbook or statement entry"], elss: ["the fund", "the fund’s account statement"], nps: ["the NPS account", "the NPS transaction statement"],
    fd: ["the bank", "the deposit receipt"], life: ["the insurer", "the premium receipt"], health: ["the insurer", "the premium receipt"],
    don: ["the charity", "the donation receipt and certificate"], tax: ["the tax department", "the challan receipt"]
  };
  var H = { chq: "a copy of the cheque and the stamped slip", upi: "the UPI reference number", card: "the card slip or statement", net: "the bank’s reference number", auto: "the bank statement showing the debit" };
  function fy(s) { var p = s.split("-"); return +p[1] >= 4 ? +p[0] : +p[0] - 1; }
  function lab(y) { return y + "-" + String((y + 1) % 100).padStart(2, "0"); }
  function link(s, t) { return '<a href="' + TB.base + s + '/">' + t + "</a>"; }

  function calc(v) {
    var n = { state: "", fy: 0, left: 0 }, what = v.what || "ppf", how = v.how || "chq", pd = v.pd || "", got = v.got || "", today = Q.today();
    var no = function (s) { return { empty: true, emptySub: s, n: n }; };
    if (!pd) return no("Enter the date you pay.");
    if (!Q.valid(pd) || (got && !Q.valid(got))) return no("Enter the dates again: one of them does not exist.");
    if (fy(pd) < 2020 || fy(pd) > 2029) return no("Enter a payment date from April 2020 to March 2030.");
    if (got && Q.before(got, pd)) return no("Enter a date it reached them on or after the day you paid.");
    if (got && Q.day(got) - Q.day(pd) > 366) return no("Enter the date it reached them again: it is over a year after you paid.");

    var y = fy(pd), Y = lab(y), end = (y + 1) + "-03-31", E = Q.words(end), late = got && Q.before(end, got), chq = how === "chq", taxq = what === "tax" && chq, ppfq = what === "ppf" && chq;
    var gap = Q.day(end) - Q.day(pd), who = W[what][0], rows = [["You pay", Q.words(pd)]], notes = [], st = [], verdict, sub;
    n.left = gap; n.fy = y;
    if (got) rows.push([chq ? "Cleared or credited" : "Reached them", Q.words(got)]);
    rows.push(["Last day of the tax year", E]);

    if (got && !late) {
      n.state = "in"; verdict = "Yes, it is <em>in time for " + Y + "</em>"; sub = "You paid, and the money reached " + who + ", by " + E + ".";
    } else if (taxq) {
      n.state = "tender"; verdict = "It should count for <em>" + Y + "</em>"; sub = "For tax paid by cheque at a bank, the day you hand the cheque in is the payment date, says the Income Tax Department.";
      notes.push("This works only if the cheque is not returned. A cheque in a drop box or the post has no proof of the day.");
    } else if (late && ppfq) {
      n.state = "next"; n.fy = fy(got); verdict = "It likely counts for <em>" + lab(n.fy) + "</em>, not " + Y; sub = "The cheque cleared after " + E + ". RBI told banks in 2010 to date such deposits by the day the cheque clears.";
      notes.push("That RBI circular was for the older PPF scheme. We could not open today’s scheme rules, so ask your bank or post office for the date it recorded.");
    } else if (late) {
      n.state = "risk"; verdict = "<em>Not certain</em> for " + Y; sub = "You paid by " + E + ", but the money reached " + who + " later. We found no official line that says which day counts here.";
      st.push("Look at the date on " + W[what][1] + ". If it is after " + E + ", do not assume it counts for " + Y + ".", "Ask " + who.replace("the NPS account", "NPS") + " which year its tax statement or receipt will show.", "Ask a chartered accountant before you claim it.");
    } else if (Q.before(end, today)) {
      n.state = "find"; verdict = "Find the day it <em>reached " + who + "</em>"; sub = "You paid by " + E + ". It is safe for " + Y + " only if it also got there by then.";
      st.push("Look at " + W[what][1] + ", then enter that date above.");
    } else {
      n.state = "wait"; verdict = "Only sure if it <em>reaches " + who + " by " + E + "</em>";
      sub = gap === 0 ? "You are paying on the last day, so there is no time to put a failed payment right." : "That leaves " + gap + (gap === 1 ? " day" : " days") + " after you pay, weekends and holidays included.";
      st.push("Pay earlier if you still can. We give no “last safe day”, as no official page we read sets one.", "Check that it got there before " + E + ". If not, there may be time to pay another way.");
      if (chq) st.push("A cheque needs time to clear. " + link("cheque-credit-time-checker", "See when yours should") + ".");
    }

    if (n.state !== "in") {
      if (ppfq && n.state !== "next") notes.push("For a cheque, RBI told banks in 2010 to use the day it clears as the deposit date, not the day you hand it in.");
      if (what === "elss") notes.push("Units get the price of the day the fund has your money by " + D.mf + ". After that, it is the next working day’s price. This is SEBI’s rule for the price, not for tax.");
      if (what === "nps") notes.push("NPS invests the same day only if its bank gets your money by " + D.nps + " on a working day. This is PFRDA’s rule for investing, not for tax.");
      if (what === "tax" && !chq) notes.push("The challan receipt prints a “Date of Payment”. Rely on that date, not on the day you pressed pay.");
      if (how === "auto") notes.push("An auto-debit can be taken a day or more after its set date, or fail. Check your bank account that day.");
      if (how === "card" || how === "upi") notes.push("Being charged is not the same as reaching them. Wait for " + W[what][1] + ".");
    }
    if (what === "health") notes.push("Never pay a health premium in cash: it gives no deduction.");
    if (what === "tax") notes.push("Advance tax has its own earlier dates. Paying after them can add interest, even inside the year.");
    else notes.push("Paying in time is one test. The deduction has its own limits, and most need the old regime.");
    if (end === D.end && n.state === "wait") notes.push("31 March 2027 is a Wednesday and not on RBI’s bank holiday list. 26 March is a holiday in many places, and 1 April is the banks’ closing day in most.");

    st.push("Keep " + H[how] + ", and " + W[what][1] + ".");
    if (n.state === "next" || n.state === "risk") st.push(what === "tax" ? link("interest-234-calculator", "See if interest is due on late tax") + "." : link("march-tax-saver", "See what this gap costs you") + " for the year.");
    if (n.state === "in") st.push(what === "tax" ? link("advance-tax-payment-log", "Log the payment") + " for your return." : "Give the proof to your employer, or keep it for your return.");
    var S = { in: "In time", tender: "Should count", next: "Likely next year", risk: "Not confirmed", find: "Date needed", wait: "Depends on the day it lands" };
    rows.push(["Counts for", (n.state === "in" || n.state === "tender" || n.state === "next" ? lab(n.fy) + " (" + S[n.state].toLowerCase() + ")" : S[n.state])]);
    return { verdict: verdict, sub: sub, rows: rows, notes: notes, n: n, text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows),
      next: '<p><b>What to do</b></p><ul class="pm-l"><li>' + st.join("</li><li>") + "</li></ul>" };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
