/* Motor insurance renewal (tools/motor_renewal.py). Every figure is typed.
   Bonus lost in the first year = own-damage premium x (bonus now - bonus after a claim). Over Y years it closes by equal steps: total = first x (Y + 1) / 2.
   A claim is worth (bill - part you pay) - bonus lost. */
(function () {
  var TB = window.TB, T = TB.T, G = TB.gstb, m2 = G.m2, r2 = G.r2, SLUG = "motor-insurance-renewal-check";

  function calc(v) {
    var stop = function (s) { return { empty: true, emptySub: s }; };
    var N = function (k) { return Math.max(0, +v[k] || 0); };
    var given = function (k) { return v._given ? !!v._given[k] : v[k] != null && v[k] !== ""; };
    var od = N("od"), ncb = N("ncb"), aft = N("after"), bill = N("bill"), own = N("own"), yrs = Math.max(1, Math.round(N("yrs"))), qncb = N("qncb"), i0 = N("idv0"), i1 = N("idv1"), prem = N("prem"), add = N("add");
    if (!od || !given("ncb")) return stop(od ? "Enter your bonus. Type 0 if you have none." : "Enter the own-damage premium and your bonus.");
    if (ncb > 100 || qncb > 100) return stop("Enter the bonus as a percentage, up to 100.");
    if (aft > ncb) return stop("Enter a bonus after a claim that is not more than the bonus without one.");
    if (yrs > 10) return stop("Enter the years to win the bonus back, up to 10.");
    if (own > bill) return stop(bill ? "Enter a part you pay that is not more than the repair bill." : "Enter the repair bill.");
    if (add > prem) return stop(prem ? "Enter an add-on price that is less than the total premium." : "Enter the total premium in the new quote.");

    var worth = r2(od * ncb / 100), first = r2(od * (ncb - aft) / 100), lost = r2(first * (yrs + 1) / 2), gets = r2(bill - own), net = r2(gets - lost);
    var pick = !bill ? "none" : net > 0 ? "claim" : net < 0 ? "pay" : "same";
    var verdict = { none: "Your bonus is worth <em>" + m2(worth) + " a year</em>", claim: "Claiming leaves you <em>" + m2(net) + " better off</em>",
      pay: "Pay for the repair yourself: <em>" + m2(-net) + " better</em>", same: "It comes to <em>the same</em> either way" }[pick];
    var sub = pick === "none" ? (first ? "One claim may cost you " + m2(lost) + (yrs > 1 ? " over " + yrs + " years." : " at the next renewal.") : "No bonus is lost on these figures.")
      : "The insurer would pay " + m2(gets) + ". You would lose " + m2(lost) + " of bonus" + (yrs > 1 ? " over " + yrs + " years." : ".");

    var rows = [["Your bonus is worth", m2(worth) + " a year"], ["Bonus lost if you claim", m2(lost)]];
    if (bill) rows.push(["The insurer would pay", m2(gets)]);
    rows.push(["Claiming starts to pay above a bill of", m2(own + lost)]);
    if (given("qncb") && qncb < ncb) rows.push(["Bonus missing in the quote", m2(od * (ncb - qncb) / 100)]);
    if (i0 && i1) rows.push(["Vehicle value in the new quote", i1 === i0 ? "The same" : m2(Math.abs(i1 - i0)) + (i1 < i0 ? " lower" : " higher") + " (" + G.pc(Math.abs(i1 - i0) / i0 * 100) + ")"]);
    if (add) rows.push(["Add-ons in the premium", m2(add) + ", or " + G.pc(add / prem * 100)]);

    var W = [["Bonus lost at the next renewal", m2(od) + " × " + G.pc(ncb - aft), m2(first)]], k;
    for (k = 2; k <= yrs; k++) W.push(["Bonus lost, year " + k, "The gap closes by equal steps", m2(first * (yrs - k + 1) / yrs)]);
    W.push(["Bonus lost in all", "", m2(lost)]);
    if (bill) W.push(["The insurer would pay", m2(bill) + " − " + m2(own), m2(gets)], ["Gain or loss from claiming", m2(gets) + " − " + m2(lost), m2(net)]);

    var notes = [], steps = [];
    if (v.st === "end") notes.push("<b>The policy has ended: do not drive until you renew.</b> Third-party insurance is a must by law. Ask today if your bonus is still safe.");
    if (v.st === "dk") notes.push("Check the end date on your policy today. Driving without third-party insurance is an offence.");
    if (given("qncb") && qncb < ncb) notes.push("The quote shows a lower bonus than you typed. Ask why before you pay.");
    if (given("qncb") && qncb > ncb) notes.push("The quote shows a higher bonus than you earned. Get it corrected. A wrong bonus can put a later claim at risk.");
    if (i0 && i1 && i1 < i0) notes.push("Some fall in value is normal as a vehicle ages. Ask how it was set, and compare it with what your vehicle would sell for.");
    if (pick === "pay" || pick === "claim") {
      if (Math.abs(net) < 0.1 * bill) notes.push("The gap is small. A second claim in the same year could change the answer.");
      if (!given("after") || !given("yrs")) notes.push("We counted " + (given("after") ? "" : "a bonus of 0 after a claim") + (given("after") || given("yrs") ? "" : " and ") + (given("yrs") ? "" : "1 year to win it back") + ". Ask your insurer for the real figures.");
    }
    if (bill) notes.push("This is only for damage to your own vehicle. If anyone else was hurt or their property was hit, tell your insurer at once.");

    if (bill) steps.push("Get a written repair estimate from the garage.", "Ask the insurer: what will my bonus be if I claim, and how much of this bill will you pay?");
    if (pick === "pay") steps.push("Keep the repair bill. If more damage shows up, ask the insurer how late you can still claim.");
    if (pick === "claim") steps.push("Tell the insurer before the repair starts.");
    steps.push("Get quotes from two or three insurers for the same vehicle value and add-ons.", "Renew before the old policy ends.");

    return {
      verdict: verdict, sub: sub, rows: rows, work: W, notes: notes,
      next: '<p><b>What to do</b></p><ul class="mir-l"><li>' + steps.join("</li><li>") + "</li></ul>",
      csv: [["Step", "How", "Amount"]].concat(W, [[], ["Item", "", "Value"]], rows.map(function (r) { return [r[0], "", r[1]]; })), text: T.strip(verdict) + ". " + sub,
      n: { pick: pick, worth: worth, first: first, lost: lost, gets: gets, net: net, even: r2(own + lost) }
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
