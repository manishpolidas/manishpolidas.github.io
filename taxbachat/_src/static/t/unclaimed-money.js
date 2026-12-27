/* Unclaimed money checklist: where to start for each kind of old money (deposits, PF, shares and dividends, life
   insurance), the papers to gather and the tax when it is received. Routes outside the Income Tax Department are
   named as plain text and hedged ("check the official site"); see tools/unclaimed_money.py for what was read.
   No network calls; inputs are not saved (data-nosave). Round 92 (E25): "Search step by step" (steps(), figures in data um),
   papers that prove the relationship, the bank-claim-after-death link, and the line on agents. */
(function () {
  var T = TB.T, D = T.data(), esc = TB.esc;
  var on = function (x) { return x === true || x === "1" || x === 1 || x === "on"; };
  var ul = function (a) { return '<ul class="um-l">' + a.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>"; };
  var CHECK = " Check the official site first: forms and papers change.";

  // ---- BEGIN round-92 E25: search steps for each kind of money (trusted text only, no user input)
  var U = D.um || {};
  var site = function (u, t) { return '<a href="' + u + '" rel="noopener">' + t + "</a>"; };
  var page = function (s, t) { return '<a href="' + TB.base + s + '/">' + t + "</a>"; };
  function steps(k, dead) {
    if (k === "dep") return [
      "Sign up on the Reserve Bank’s search site, " + site("https://udgam.rbi.org.in/", "udgam.rbi.org.in") + ", with your own name and mobile number.",
      "Type the account holder’s name and choose one or more banks. Add one of these: PAN, driving licence, voter ID, passport number or date of birth.",
      "No match? The site covers only money unused for " + U.dea + " years, and not every bank. Search the bank’s own website too, by name and address, or ask at a branch.",
      "Found it? Note the reference number and go to the bank. Only the bank pays, and there is no last date to claim from the fund.",
      dead ? page("bank-claim-after-death", "See the papers the bank can ask for after a death") + "." : "Take fresh ID papers. A commercial bank should act on a complete request within " + U.act + " working days, and may not charge for restarting the account.",
      "A post-office account is not on that site. Ask at the post office that held it."];
    if (k === "pf") return [
      "Look for the UAN or PF number on old payslips, or ask the old employer.",
      "For EPF, use the EPFO website or the UMANG app, or visit the EPFO office. All EPFO services are free.",
      "For PPF, ask the bank or post office that holds the account. It has its own claim form."];
    if (k === "sh") return [
      "Find the company’s name on old certificates, dividend letters or bank entries. It may have a new name now.",
      "Ask the company’s registrar if it still holds the shares or dividends.",
      "After " + U.iepf + " years unclaimed, they move to the IEPF Authority. Search on " + site("https://www.iepf.gov.in/", "iepf.gov.in") + " by PAN, name, or company and folio number.",
      "Claim from the Authority. It charges nothing and there is no last date."];
    if (k === "ins") return [
      "Start at " + site("https://bimabharosa.irdai.gov.in/", "bimabharosa.irdai.gov.in") + ". It links to each insurer’s own search page.",
      "Search with the insurer you remember. If you are not sure, look for premium payments in old bank statements.",
      "Claim from the insurer. There is no fee.",
      "After " + U.scwf + " years unclaimed, the money moves to a government fund. You can still claim it through the insurer, for up to " + U.scwfClaim + " years after it moves."];
    return [
      "Use MITRA, the search tool for old mutual funds, on the MF Central website.",
      "It shows which fund house may hold the money. Look for the PAN, a folio number or an old statement first.",
      "Then ask that fund house or its registrar for the claim form."];
  }
  var KIN = {
    parent: "Papers that show you are their child, such as your birth or school certificate with their name",
    grand: "Papers for each link in the family: that your parent is their child, and that you are your parent’s child",
    spouse: "Your marriage certificate, or other proof of the marriage",
    rel: "Papers that show how you are related, such as a family tree with birth or marriage certificates"
  };
  // ---- END round-92 E25

  function calc(v) {
    var keys = ["dep", "pf", "sh", "ins", "mf"].filter(function (k) { return on(v["a_" + k]); });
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
      ins: ["Life insurance", "The insurer: most show unclaimed amounts on their own site, searched by policy number or the policyholder’s details"],
      mf: ["Mutual funds", "The fund house or its registrar. A search tool called MITRA helps you find which one"] // round-92
    };
    keys.forEach(function (k) {
      rows.push([routes[k][0], routes[k][1] + "." + CHECK]);
    });

    if (pap === "none") start.push("Find the accounts first: old statements, cheque books and email; the AIS on " + whose + " PAN at incometax.gov.in (interest and dividends with the payer’s name); old returns and Form 26AS.");
    if (dead && !me) start.push("Get several copies of the death certificate.");
    if (dead && nom !== "me" && !me) start.push(will === "yes" ? "Find the will; the body may ask for probate or letters of administration, depending on the amount and the state." : "Agree among the legal heirs who claims; for larger sums the body may ask for a succession or legal heir certificate.");
    keys.forEach(function (k) { start.push("Write to " + (k === "dep" ? "the bank" : k === "pf" ? "the PF office or bank" : k === "sh" ? "the registrar" : k === "mf" ? "the fund house" : "the insurer") + " for " + routes[k][0].toLowerCase() + ": ask what they hold and which claim form they want."); });
    start.push("Keep a copy of everything you send, and the reference number each body gives.");

    var docs = [];
    docs.push(me ? "Your PAN and Aadhaar (or other ID and address proof)" : "The claimant’s PAN and Aadhaar (or other ID and address proof)");
    if (!me) docs.push("The account holder’s PAN, and any old ID with the name as the account shows it");
    if (dead && !me) {
      docs.push("Death certificate");
      if (nom === "me" || nom === "other") docs.push("Proof of the nominee’s identity, matching the nomination");
      if (nom === "none" || nom === "ns") docs.push("Proof of being a legal heir: as the body asks (a succession or legal heir certificate, or an indemnity and a no-objection from the other heirs for smaller sums)");
      if (nom !== "me" && nom !== "other" && KIN[v.who || "parent"]) docs.push(KIN[v.who || "parent"]); // round-92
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

    // ---- BEGIN round-92 E25
    if (dead && keys.indexOf("dep") >= 0) start.push("Bank account found? " + page("bank-claim-after-death", "Get the bank’s list of papers and a letter") + ".");
    if (dead && nom !== "me" && nom !== "other" && v.who === "grand") start.push("A grandparent’s own children often come before grandchildren, so your parent may be the one to claim. The family’s law decides: " + page("legal-heir-share-calculator", "see who gets how much") + ".");
    if (keys.indexOf("mf") >= 0 && dead) tax.push("Mutual fund units you inherit keep the previous owner’s cost and holding date when you sell them.");
    var find = keys.map(function (k) { return "<p><b>" + esc(routes[k][0]) + "</b></p><ol class=\"um-l\"><li>" + steps(k, dead).join("</li><li>") + "</li></ol>"; }).join("");
    // ---- END round-92 E25

    var n = { routes: keys.length, dead: dead, docs: docs.length };
    var o = { n: n };
    o.verdict = keys.length + " place" + (keys.length > 1 ? "s" : "") + " to start" + (dead && !me ? ", claimed by " + (nom === "me" ? "you as nominee" : nom === "other" ? "the nominee" : "the legal heirs") : "");
    o.sub = pap === "none" ? "Find the accounts first, then write to each body." : "Write to each body with the papers below.";
    o.rows = [["Whose money", esc(D.who[v.who] || "My parent")], ["Who claims", esc(claimant)]];
    o.table = { head: ["Money", "Where to start (plain names; check the official site)"], rows: rows.map(function (r) { return [esc(r[0]), esc(r[1])]; }), cls: "um-t" };
    o.html = "<h3>Search step by step</h3>" + find + "<p><b>Papers to gather</b></p>" + ul(docs.map(esc)) + "<p><b>Tax when the money comes</b></p>" + ul(tax.map(esc));
    o.next = '<div class="nx"><p><b>Next steps</b></p>' + ul(start.map(function (s) { return /<a href="/.test(s) ? s : esc(s); })) + "</div>";
    o.hint = "<b>Nobody needs to pay an agent to search.</b> You can do every search here yourself. Never share an OTP or password, or pay someone to “release” the money."; // round-92
    o.notes = ["The links go to official sites. Check the address in your browser before you type anything or share documents.",
      "Information, not advice. Each body sets its own forms, papers and limits."];
    o.share = "Unclaimed money: " + keys.length + " place" + (keys.length > 1 ? "s" : "") + " to start.";
    return o;
  }

  TB.calc["unclaimed-money-checklist"] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "unclaimed-money-checklist") TB.tool({ calc: calc });
})();
