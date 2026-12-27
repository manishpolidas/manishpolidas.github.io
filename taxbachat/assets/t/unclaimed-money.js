/* Unclaimed money checklist: where to start for each kind of old money (deposits, PF, shares and dividends, life
   insurance), the papers to gather and the tax when it is received. Routes outside the Income Tax Department are
   named as plain text and hedged ("check the official site"); see tools/unclaimed_money.py for what was read.
   No figures, no network calls; inputs are not saved (data-nosave). */
(function () {
  var T = TB.T, D = T.data(), esc = TB.esc;
  var on = function (x) { return x === true || x === "1" || x === 1 || x === "on"; };
  var ul = function (a) { return '<ul class="um-l">' + a.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>"; };
  var CHECK = " Check the official site first: forms and papers change.";

  function calc(v) {
    var keys = ["dep", "pf", "sh", "ins"].filter(function (k) { return on(v["a_" + k]); });
    if (!keys.length) return { empty: true, emptySub: "Choose at least one kind of money you think is there." };
    var dead = v.alive === "dead", help = v.alive === "help", me = v.who === "me";
    if (me) { dead = false; help = false; }
    var pap = v.pap || "some", nom = dead ? (v.nom || "ns") : "", will = dead ? (v.will || "ns") : "";
    var whose = me ? "your" : "their";
    var claimant = me ? "You claim it yourself" : !dead ? (help ? "They claim it; you can help with the forms (a bank may ask for a power of attorney or its own form for this)" : "They claim it themselves; you can help")
      : nom === "me" ? "You, as the nominee" : nom === "other" ? "The nominee named on the account" : "The legal heirs, usually with proof of who they are";

    var rows = [], start = [];
    var routes = {
      dep: ["Bank or post-office deposits", pap === "all" ? "The bank or post office branch that holds the account, with the account number"
        : "The bank first. Unclaimed deposits move to a Reserve Bank of India fund, but the bank still pays them; the RBI has a search portal for unclaimed deposits by name"],
      pf: ["Provident fund", "EPF: the EPFO office of the employer’s area, or the EPFO member portal with the UAN. PPF: the bank or post office that holds it"],
      sh: ["Shares or dividends", "The company’s registrar (share transfer agent) first. Shares and dividends unclaimed for years move to the Investor Education and Protection Fund (IEPF) Authority, which has its own claim process"],
      ins: ["Life insurance", "The insurer: most show unclaimed amounts on their own site, searched by policy number or the policyholder’s details"]
    };
    keys.forEach(function (k) {
      rows.push([routes[k][0], routes[k][1] + "." + CHECK]);
    });

    if (pap === "none") start.push("Find the accounts first: old statements, cheque books and email; the AIS on " + whose + " PAN at incometax.gov.in (interest and dividends with the payer’s name); old returns and Form 26AS.");
    if (dead && !me) start.push("Get several copies of the death certificate.");
    if (dead && nom !== "me" && !me) start.push(will === "yes" ? "Find the will; the body may ask for probate or letters of administration, depending on the amount and the state." : "Agree among the legal heirs who claims; for larger sums the body may ask for a succession or legal heir certificate.");
    keys.forEach(function (k) { start.push("Write to " + (k === "dep" ? "the bank" : k === "pf" ? "the PF office or bank" : k === "sh" ? "the registrar" : "the insurer") + " for " + routes[k][0].toLowerCase() + ": ask what they hold and which claim form they want."); });
    start.push("Keep a copy of everything you send, and the reference number each body gives.");

    var docs = [];
    docs.push(me ? "Your PAN and Aadhaar (or other ID and address proof)" : "The claimant’s PAN and Aadhaar (or other ID and address proof)");
    if (!me) docs.push("The account holder’s PAN, and any old ID with the name as the account shows it");
    if (dead && !me) {
      docs.push("Death certificate");
      if (nom === "me" || nom === "other") docs.push("Proof of the nominee’s identity, matching the nomination");
      if (nom === "none" || nom === "ns") docs.push("Proof of being a legal heir: as the body asks (a succession or legal heir certificate, or an indemnity and a no-objection from the other heirs for smaller sums)");
      if (will === "yes") docs.push("The will, and probate if the body asks for it");
    }
    if (help) docs.push("A power of attorney, or the body’s own form for a person who cannot manage the account");
    if (pap !== "none") docs.push(pap === "all" ? "The account, folio, UAN or policy numbers" : "Old passbooks, letters, share certificates or policy papers, even partial ones");
    if (keys.indexOf("sh") >= 0) docs.push("A demat account in the claimant’s name: shares are usually returned to one");
    docs.push("A cancelled cheque or bank details for the payment");

    var tax = [];
    if (dead && !me) {
      tax.push("What you receive as heir or nominee is not your income: money or property received “under a will or by way of inheritance” is outside the gifts rule (section 92(3)(c)).");
      tax.push("Interest and dividends earned before the death were the person’s income, for their returns; after the death, the estate’s or the heirs’. A late interest payment may cover both periods: ask the payer for the split.");
      if (keys.indexOf("ins") >= 0) tax.push("A life insurance claim paid on the death is not included in income (Schedule II, Table: Sl. No. 2).");
      if (keys.indexOf("sh") >= 0) tax.push("Inherited shares keep the previous owner’s cost and holding date when you sell them.");
    } else {
      tax.push("The money stays " + (me ? "yours" : "theirs") + ": the interest or dividend paid with it is " + (me ? "your" : "their") + " income, not " + (me ? "a gift" : "yours") + ", even if you help with the claim.");
      tax.push("Interest is usually taxed in the year it is earned; a late payment covering many years may need a word with a chartered accountant.");
      if (keys.indexOf("ins") >= 0) tax.push("A maturity or survival payment under a life policy is taxed under its own conditions: check the insurer’s statement.");
    }
    tax.push("Check the TDS on any payment in Form 26AS or the AIS of the PAN it was paid to.");

    var n = { routes: keys.length, dead: dead, docs: docs.length };
    var o = { n: n };
    o.verdict = keys.length + " place" + (keys.length > 1 ? "s" : "") + " to start" + (dead && !me ? ", claimed by " + (nom === "me" ? "you as nominee" : nom === "other" ? "the nominee" : "the legal heirs") : "");
    o.sub = pap === "none" ? "Find the accounts first, then write to each body." : "Write to each body with the papers below.";
    o.rows = [["Whose money", esc(D.who[v.who] || "My parent")], ["Who claims", esc(claimant)]];
    o.table = { head: ["Money", "Where to start (plain names; check the official site)"], rows: rows.map(function (r) { return [esc(r[0]), esc(r[1])]; }), cls: "um-t" };
    o.html = "<p><b>Papers to gather</b></p>" + ul(docs.map(esc)) + "<p><b>Tax when the money comes</b></p>" + ul(tax.map(esc));
    o.next = '<div class="nx"><p><b>Next steps</b></p>' + ul(start.map(esc)) + "</div>";
    o.notes = ["The routes are named as plain text, not links: type the body’s own address yourself and check it before you share documents.",
      "Information, not advice. Each body sets its own forms, papers and limits."];
    o.share = "Unclaimed money: " + keys.length + " place" + (keys.length > 1 ? "s" : "") + " to start.";
    return o;
  }

  TB.calc["unclaimed-money-checklist"] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "unclaimed-money-checklist") TB.tool({ calc: calc });
})();
