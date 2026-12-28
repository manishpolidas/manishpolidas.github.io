/* Scrap or sell an old vehicle (tools/vehicle_scrap.py quotes the rules; RULE holds the central limits, used only for a note).
   scrap way = offer + dues waived + (buying: road tax x concession + registration fee + maker's discount; not buying: the certificate's price).
   sell way = price + (buying: exchange bonus) - cost to make it fit to sell. */
(function () {
  var TB = window.TB, T = TB.T, G = TB.gstb, m2 = G.m2, r2 = G.r2, D = T.data() || {}, SLUG = "vehicle-scrappage-benefit-checker";

  function calc(v) {
    var stop = function (s) { return { empty: true, emptySub: s }; };
    var N = function (k) { return Math.max(0, +v[k] || 0); };
    var given = function (k) { return v._given ? !!v._given[k] : v[k] != null && v[k] !== ""; };
    var tr = v.kind === "t", buy = v.buy !== "no", age = N("vyrs"), scrap = N("scrap"), sell = N("sell"), conc = N("conc"), fix = N("fix"), dues = N("dues");
    if (!scrap) return stop("Enter the scrap centre’s offer.");
    if (conc > 100) return stop("Enter the state’s cut as a percentage, up to 100.");
    if (age > 100) return stop("Enter the vehicle’s age in years.");

    var taxCut = buy ? r2(N("tax") * conc / 100) : 0, fee = buy ? N("fee") : 0, disc = buy ? N("disc") : 0, cert = buy ? 0 : N("cert"), exch = buy ? N("exch") : 0;
    var A = r2(scrap + taxCut + fee + disc + cert + dues), hasSell = given("sell"), B = r2(sell + exch - fix), diff = r2(A - B), even = r2(Math.max(0, A - exch + fix));
    var pick = !hasSell ? "none" : diff > 0 ? "scrap" : diff < 0 ? "sell" : "same";
    var verdict = { none: "Scrapping is worth <em>" + m2(A) + "</em>", scrap: "Scrapping leaves you <em>" + m2(diff) + " better off</em>", sell: "Selling leaves you <em>" + m2(-diff) + " better off</em>", same: "Both ways give you <em>the same</em>" }[pick];
    var sub = pick === "none" ? "Sell only if a buyer pays more than " + m2(even) + "." : "Scrapping is worth " + m2(A) + " in all. Selling is worth " + m2(B) + ".";

    var tab = [["Cash for the old vehicle", m2(scrap), hasSell ? m2(sell) : "Not entered"]];
    if (taxCut) tab.push(["Road tax saved, " + G.pc(conc), m2(taxCut), m2(0)]);
    if (fee) tab.push(["Registration fee saved", m2(fee), m2(0)]);
    if (disc || exch) tab.push(["Discount or exchange bonus", m2(disc), m2(exch)]);
    if (cert) tab.push(["Certificate sold", m2(cert), m2(0)]);
    if (dues) tab.push(["Old dues waived", m2(dues), m2(0)]);
    if (fix) tab.push(["Cost to make it fit to sell", m2(0), m2(-fix)]);
    tab.push(["In all", m2(A), hasSell ? m2(B) : "Not entered"]);

    var rows = [["Scrapping is worth", m2(A)]];
    if (hasSell) rows.push(["Selling is worth", m2(B)]);
    rows.push(["Selling wins above a price of", m2(even)]);
    if (buy) rows.push(["Benefits on the new vehicle", m2(taxCut + fee + disc)]);

    var notes = [], lim = tr ? D.t : D.nt;
    if (buy && N("tax") && !conc) notes.push("No road tax cut is counted. Many states give one. Ask your transport office, then enter it.");
    if (buy && conc && !N("tax")) notes.push("Enter the road tax on the new vehicle to count the state’s cut.");
    if (buy && conc > lim) notes.push("The central rule we read allows up to " + lim + "% for this kind of vehicle. A later notice allows more in some cases. Ask to see your state’s order.");
    if (disc && exch) notes.push("Dealers may give a scrapping discount or an exchange bonus, not both. We count each on its own side.");
    if (disc) notes.push("The makers’ discounts we read about were for a limited time. Get yours in writing.");
    if (B < 0) notes.push("Getting it ready costs more than the sale brings.");
    if (!tr && age >= D.ntYears) notes.push("At this age, check the end date on the registration certificate. A buyer will pay less if it must be renewed.");
    if (tr) notes.push("Old truck or bus in Delhi-NCR? Check the PARIVARTAN scheme before you decide.");
    if (pick === "sell") notes.push("If you sell, get the registration moved to the buyer’s name. Until then fines and claims can come to you.");

    var steps = pick === "sell" ? ["Get the buyer’s offer in writing.", "Close any loan on the vehicle first.", "Move the registration and the insurance to the buyer."]
      : ["Ask the transport office for the state’s order: how much, which vehicles and by what date.", "Get offers from two registered centres.", "Close any loan and old dues.", "Take the Certificate of Deposit and give it to the dealer before the new vehicle is registered."];

    return {
      verdict: verdict, sub: sub, rows: rows, notes: notes,
      html: "<p><b>The two ways side by side</b></p>" + T.table({ head: ["", "Scrap", "Sell"], rows: tab }),
      next: '<p><b>What to do</b></p><ul class="vsb-l"><li>' + steps.join("</li><li>") + "</li></ul>",
      csv: [["Item", "Scrap", "Sell"]].concat(tab), text: T.strip(verdict) + ". " + sub,
      n: { pick: pick, scrap: A, sell: B, diff: diff, even: even, taxCut: taxCut }
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
