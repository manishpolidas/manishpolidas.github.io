/* Advance ruling eligibility checker (tools/advance_ruling.py). Income-tax Act, 2025: section 380(a) and (b) pick the route, 384(3) the
   grounds of rejection, rule 200 (as first notified) the fee. Where the Act's own cross-references leave a doubt the result is "ask first". */
(function () {
  var T = TB.T, M = T.money, Q = TB.eq, SLUG = "advance-ruling-eligibility-checker";
  var ROUTE = { i: "Your own transaction, as a non-resident", ii: "The tax of the non-resident you deal with", iii: "Your own tax, as a resident", iv: "An issue already pending, as a resident", v: "Whether a planned arrangement is tax avoidance" };

  function calc(v) {
    var D = T.data() || {}, no = function (s) { return { empty: true, emptySub: s, n: { state: "" } }; };
    if (!v.ar) return no("Choose whether you are resident in India for tax.");
    var a = function (s, t) { return "<a href=\"" + TB.base + s + "/\">" + t + "</a>"; }, li = function (x) { return "<p><b>Next steps</b></p><ul><li>" + x.join("</li><li>") + "</li></ul>"; };
    if (v.ar === "ns") return { verdict: "Settle your <em>residential status</em> first", sub: "Who can apply depends on it.", rows: [],
      next: li(["Work it out with the " + a("residential-status-calculator", "residential status calculator") + ", then come back.", "For a company, ask your adviser: the test is different."]), n: { state: "status" }, csv: [["Check", "Result"], ["Residential status", "Not known"]] };
    if (!v.aq) return no("Choose what you want to know.");
    if (["aa", "au"].some(function (k) { return v[k] && !Q.valid(v[k]); })) return no("Check the dates.");
    if (v.aa && v.au && Q.before(v.au, v.aa)) return no("Check the dates: the ruling is before the application.");
    var res = v.ar === "re", q = v.aq, val = Math.max(0, +v.av || 0), pend = v.ap || "no", done = v.ag === "dn";
    var rt = q === "gar" ? "v" : q === "own" ? (res ? "iii" : "i") : q === "oth" ? (res ? "ii" : "") : res ? "iv" : "";
    if (rt === "iii" && !val) return no("Enter the value of the transaction.");

    var tests = [], worst = 0;   // 0 fine, 1 ask first, 2 stops it
    var add = function (name, lev, why) { tests.push([name, ["Fine", "Ask first", "Stops it"][lev], why]); worst = Math.max(worst, lev); };
    if (!rt) add("Who can ask", 2, q === "oth" ? "This route is for a resident dealing with a non-resident. As a non-resident, ask about your own transaction, or let the resident side apply"
      : "This route is only for some residents. A non-resident can ask about their own transaction, if the question is not pending");
    else if (rt === "iii") {
      if (val < D.lo) add("Who can ask", 2, "Residents need to be in a notified class. The fee table has no row for your own tax below " + M(D.lo) + ", so this looks too small");
      else add("Who can ask", 1, "Only a notified class of residents can ask about their own tax. The value fits the fee table. Confirm that the class covers you");
    } else if (rt === "iv") add("Who can ask", 1, "Only a notified class of residents can use this route. Confirm that it covers you");
    else add("Who can ask", 0, rt === "v" ? "Residents and non-residents can both ask" : res ? "A resident can ask about a non-resident’s tax on their transaction" : "A non-resident can ask about their own transaction");

    if (rt === "v") add("Timing", done ? 2 : 0, done ? "This question is only for an arrangement you have not carried out yet" : "It is still planned");
    else if (rt) add("Timing", 0, "Planned and completed transactions both qualify");

    if (pend === "ct") add("Pending elsewhere", 2, "A question before a court is rejected, whoever asks");
    else if (rt === "iv") add("Pending elsewhere", 1, pend === "tax" ? "This route is about pending issues, but the Act’s list of exceptions does not name it. Ask the Board how it reads this" : "This route is for an issue already before a tax authority or the Tribunal. You say it is not");
    else if (pend === "tax") add("Pending elsewhere", rt === "iii" ? 0 : 2, rt === "iii" ? "The Act excepts residents asking about their own tax" : "A question already before a tax authority or the Tribunal is rejected");
    else add("Pending elsewhere", 0, "Nothing is pending");

    add("Market value", v.af === "yes" ? 2 : 0, v.af === "yes" ? "The Board does not fix the fair market value of property. Reword the question if the value is not the real issue" : "No property has to be valued");
    if (v.ad !== "yes") add("Tax avoidance", 0, "You say it has a real purpose");
    else if (rt === "iii" || rt === "iv") add("Tax avoidance", 0, "The Act does not reject this route on that ground, but be ready to explain the purpose");
    else if (rt === "v") add("Tax avoidance", 1, "Avoidance is the question itself, but the Act’s list of exceptions does not name this route. Ask the Board how it reads this");
    else add("Tax avoidance", 2, "The Board rejects a transaction that at first sight is designed to avoid tax. If yours has a business reason, show it");

    var fee = 0, band = "";
    if (rt === "iv" || rt === "v") fee = D.rest;
    else if (rt && val && !(rt === "iii" && val < D.lo)) fee = val < D.lo ? D.fee[0] : val <= D.hi ? D.fee[1] : D.fee[2];
    else if (rt && !val) band = M(D.fee[0]) + " to " + M(D.fee[2]);

    var state = ["yes", "ask", "no"][worst], stop = tests.filter(function (t) { return t[1] === "Stops it"; }).length, old = v.ay === "old";
    var verdict = state === "yes" ? "You <em>can apply</em> for an advance ruling" : state === "ask" ? "You <em>may be able to apply</em>: check first" : "On these answers, you <em>can’t get</em> an advance ruling";
    var sub = state === "yes" ? "Your answers fit the Act, and nothing you entered calls for rejection. The Board still decides." : state === "ask" ? "One or more points depend on something this page can’t confirm."
      : stop === 1 ? "One point below stops it. See if it can be put right." : stop + " points below stop it.";
    var rows = [];
    if (rt) rows.push(["Route", ROUTE[rt]]);
    if (state !== "no") rows.push(fee ? ["Fee", fee] : ["Fee, by value", band]);
    if (state !== "no" && v.aa) rows.push(["Last day to withdraw", Q.words(Q.iso(Q.day(v.aa) + 30))], ["Ruling due by, if received that day", Q.words(Q.addMonths(v.aa, 6))]);
    if (v.au) rows.push(["Last day to appeal to the High Court", Q.words(Q.iso(Q.day(v.au) + 60))]);

    var notes = [];
    if (old) notes.push("For tax year 2025-26 or earlier, the 1961 Act’s procedure, forms and fee apply. The tests here are from the 2025 Act, so treat this result as a guide only.");
    if (fee && fee !== D.rest && val === D.lo) notes.push("At exactly " + M(D.lo) + " we use the second fee band, as the first is for less than that.");
    if (res && state !== "no") notes.push("Once a resident applies, tax authorities and the Tribunal can’t decide that issue while the application is with the Board.");
    if (v.au) notes.push("The appeal date counts 60 days from the day the ruling reached you. The High Court can add 30 days for good reason.");

    var nx;
    if (state === "no") {
      nx = ["Ask a chartered accountant for a written opinion on the tax."];
      if (rt === "iii" || !rt) nx.push("If the other side is in a different country, see whether they, or you about their tax, can apply.");
      if (pend !== "no") nx.push("Put your point in the case that is already running.");
      nx.push("If the worry is TDS, look at " + a("lower-or-nil-tds-on-business-receipts", "a lower TDS certificate") + ".");
    } else {
      nx = [];
      if (state === "ask") nx.push("Clear the “Ask first” points with the Board’s office or a tax professional before you pay the fee.");
      nx.push("Write down the full facts: who, what, where, when and how much.", "Write the exact question, and your own view with the sections you rely on.",
        "Collect the draft or signed contract, a chart of who owns whom, and the payment flow.",
        rt === "ii" ? "Get the other side’s residence certificate and tax details." : res ? "Collect your PAN and past returns on the same point." : "Collect your residence certificate, treaty papers and PAN if you have one.");
      if (rt === "v") nx.push("Set out the business reason, and what you would do if tax were not a factor.");
      nx.push("List any similar case of yours before a tax authority, the Tribunal or a court.", old ? "Confirm the form and fee under the 1961 Act." : "Open Form 120 on the e-filing portal for its exact list of papers, then pay the fee and file.");
    }
    return {
      verdict: verdict, sub: sub, rows: rows, notes: notes, next: li(nx),
      table: { cls: "ar-t", head: ["Check", "Result", "Why"], rows: tests.map(function (t) { return { cls: t[1] === "Fine" ? "" : "hi", cells: t }; }) },
      text: T.strip(verdict) + ". " + sub, csv: [["Check", "Result", "Why"]].concat(tests),
      n: { state: state, route: rt, fee: fee, stop: stop }
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
