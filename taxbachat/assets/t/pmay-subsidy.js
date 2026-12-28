/* PMAY-U 2.0 interest subsidy (tools/pmay_subsidy.py quotes the press notes). K = RULE.
     each limit is checked on its own: ok, no (over the published limit) or ask (not known, or a rule we could not open)
     state: no if any is no, else ask if any is ask, else yes. The amount is the published ceiling, never a promise. */
(function () {
  var TB = window.TB, T = TB.T, M = T.money, K = T.data() || {}, SLUG = "pmay-interest-subsidy-checker";

  function calc(v) {
    var g = v._given || {}, n = { state: "", bad: 0, ask: 0, sqm: null, counts: null, most: null, draft: "" };
    var no = function (s) { return { empty: true, emptySub: s, n: n }; };
    if (!g.faminc) return no("Enter the family income for a year. Enter 0 if there is none.");
    if (["yes", "no"].indexOf(v.own) < 0) return no("Choose whether anyone in the family owns a pucca house.");
    if (!(v.price > 0)) return no("Enter the value of the home.");
    if (!(v.area > 0)) return no("Enter the carpet area.");
    if (!(v.loan > 0)) return no("Enter the home loan.");
    if (v.loan > v.price) return no("Enter a loan that is not more than the value of the home.");
    if (!(v.ten > 0) || v.ten > 40) return no("Enter the years to repay, from 1 to 40.");

    var sqm = v.unit === "m" ? v.area : v.area / K.ft, bad = [], ask = [], rows = [];
    n.sqm = Math.round(sqm * 10) / 10; n.counts = Math.min(v.loan, K.first);
    var test = function (label, ok, good, why, q) {      // ok: true, false or "ask"
      if (ok === false) bad.push(why); else if (ok === "ask") ask.push(q);
      rows.push([label, (ok === true ? "Fits" : ok === false ? "Does not fit" : "Ask") + ": " + good]);
    };
    test("Family income", v.faminc <= K.inc, "limit " + M(K.inc), "the family income is over " + M(K.inc));
    test("Other house", v.own === "no", v.own === "no" ? "none owned" : "the family owns one", "someone in the family already owns a pucca house");
    test("Place", v.town === "no" ? false : v.town === "ns" ? "ask" : true, "towns and cities only", "the home is not in a town", "Is this place inside the scheme’s area?");
    test("Value of the home", v.price <= K.price, "limit " + M(K.price), "the home costs more than " + M(K.price));
    test("Carpet area", sqm <= K.sqm + 1e-9, "yours is " + n.sqm + " sq m, limit " + K.sqm, "the carpet area is over " + K.sqm + " square metres");
    test("Loan amount", v.loan <= K.loan, "limit " + M(K.loan), "the loan is over " + M(K.loan));
    test("Years to repay", v.ten > K.least, "must be more than " + K.least, "the loan is not for more than " + K.least + " years");
    test("Loan date", v.when !== "no", K.start + " or later", "the loan is from before " + K.start);
    if (v.past === "yes") test("Earlier housing help", "ask", "it may rule you out", "", "We may have had government help for a house before. Does that rule us out?");
    n.bad = bad.length; n.ask = ask.length; n.state = bad.length ? "no" : ask.length ? "ask" : "yes";

    var verdict, sub, notes = [], next = [];
    if (n.state === "no") {
      verdict = "The subsidy <em>does not seem to fit</em>";
      sub = "Reason: " + bad.join("; ") + ".";
    } else {
      n.most = K.most;
      verdict = (n.state === "ask" ? "It may fit, but <em>ask the lender first</em>: up to " + M(K.most) : "You may get <em>up to " + M(K.most) + "</em>");
      sub = (n.state === "ask" ? "The limits fit, but something here is not clear. " : "Every published limit fits. ") + "The money comes in " + K.parts + " yearly parts, into the loan account. The lender and the scheme authority decide.";
      rows.push(["Part of the loan that counts", n.counts], ["Most you can get in all", K.most], ["One yearly part, if equal", Math.round(K.most / K.parts)]);
      if (v.loan < K.first) notes.push("Your loan is under " + M(K.first) + ", so the subsidy can be less than the full " + M(K.most) + ".");
      if (v.ten < K.yrs) notes.push("The subsidy counts up to " + K.yrs + " years of the loan. Yours is shorter, so it can be less than the full " + M(K.most) + ".");
      notes.push("At each yearly part, the loan must be running and more than half of it unpaid. Ask before you prepay.");
      notes.push("Ask if a woman of the family must be an owner or co-owner. We could not confirm this for the loan subsidy.");
    }
    notes.push("This page only compares your answers with the published limits. It is not an approval.");

    if (n.state === "no") {
      if (v.own === "no" && v.town === "no") next.push("Ask the village council about the PM Awas scheme for villages.");
      if (v.when === "no") next.push("The older subsidy is closed to new requests. If you applied then, ask the lender what happened to it.");
      next.push("Think the answers are close? Ask the lender. Do not change the price, area or income on any paper to fit.");
      next.push("Plan the purchase without this money.");
    } else {
      next.push("Give the letter above to the lender" + (v.when === "yes" ? "" : " before you sign the loan") + ". Get the answer in writing.");
      next.push("Apply through the lender or the scheme’s portal. Type pmay-urban.gov.in yourself; do not use a link from a message.");
      next.push("Plan your EMI without this money. Treat it as a bonus if it comes.");
      var q = ["Is this lender part of the PM Awas Yojana - Urban 2.0 Interest Subsidy Scheme?", "Do we qualify, and what is the most we can get?"].concat(ask,
        ["Must a woman of the family be an owner or co-owner?", "Which papers do you need, and by what date?", "Who sends the request to the scheme, you or us, and how will we know its status?", "Will a part payment or moving the loan stop the subsidy?"]);
      n.draft = ["To: The Manager, [name of lender and branch]", "Date: [date]", "", "Subject: Interest subsidy under PM Awas Yojana - Urban 2.0", "",
        (v.when === "yes" ? "I have a home loan of " : "I plan to take a home loan of ") + M(v.loan) + " for " + v.ten + " years, for a home worth " + M(v.price) + " with a carpet area of " + n.sqm + " square metres.",
        "Our family income is " + M(v.faminc) + " a year. No one in our family owns a pucca house in India.", "", "Please tell me in writing:"].concat(q.map(function (x) { return "- " + x; }),
        ["", "[Your name]", "[Address]", "[Signature]"]).join("\n");
    }

    return {
      verdict: verdict, sub: sub, rows: rows, notes: notes,
      html: n.draft ? '<h3>A letter to the lender</h3><p>Copy it, fill the blanks, and keep only what is true.</p><textarea id="pms-draft" class="pms-m" readonly aria-label="A letter to the lender">' + TB.esc(n.draft) +
        '</textarea><p><button type="button" class="btn ghost small" data-copy-from="pms-draft">Copy</button></p>' : "",
      next: '<p><b>What to do</b></p><ul class="pms-l"><li>' + next.join("</li><li>") + "</li></ul>",
      n: n, text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
