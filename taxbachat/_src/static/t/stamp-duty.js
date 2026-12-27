/* Stamp duty and registration charges, and the cash a home buyer needs (tools/stamp_duty.py). Every state rate is typed
   by the visitor: none is shipped. The TDS line is the property purchase TDS calculator's own sum (t/tdsp-prop.js), on
   the price plus the parking, club and similar charges (section 402(9) of the Income-tax Act, 2025). The TDS is part of
   the price, never an extra cost. */
(function () {
  var T = TB.T, M = T.money, SLUG = "stamp-duty-registration-calculator";
  var pos = function (x) { return Math.max(0, +x || 0); };
  var pc = function (x) { return String(Math.round(x * 1000) / 1000) + "%"; };
  var a = function (s, t) { return '<a href="../' + s + '/">' + t + "</a>"; };

  function calc(v) {
    var none = { base: 0, rate: 0, duty: 0, sur: 0, reg: 0, charges: 0, tds: 0, seller: 0, total: 0, own: 0, save: 0 };
    var no = function (s) { return { empty: true, emptySub: s, n: none }; };
    var price = pos(v.price), sdv = pos(v.sdv), rate = pos(v.duty), wr = pos(v.dutyw), jr = pos(v.dutyj);
    var rp = pos(v.regp), cap = pos(v.regcap), rf = pos(v.regf), sp = pos(v.sur);
    var extra = pos(v.chg), gst = pos(v.gst), oth = pos(v.oth), loan = pos(v.loan);
    if (!price) return no("Enter the price of the home.");
    if (!rate && !wr && !jr && !rp && !rf) return no("Enter the stamp duty and registration rates from your state’s website.");
    if ([rate, wr, jr, rp].some(function (x) { return x > 100; }) || sp > 100) return no("Check the rates: each is a percentage, 100 or less.");

    var notes = [], w = v.who, used = rate, base = v.base === "price" ? price : v.base === "sdv" && sdv ? sdv : Math.max(price, sdv);
    if (w === "w" && wr) used = wr;
    else if (w === "j" && jr) used = jr;
    else if (w === "w") notes.push("No woman’s rate was entered, so the normal rate is used. Check if your state has a lower one.");
    else if (w === "j") notes.push("No joint rate was entered, so the normal rate is used. Check what your state charges a man and a woman buying together.");
    if (!used) return no("Enter the stamp duty rate for this buyer.");

    var dutyAt = function (r) { var d = Math.round(base * r / 100); return { d: d, s: Math.round((v.surb === "val" ? base : d) * sp / 100) }; };
    var x = dutyAt(used), reg = Math.round(base * rp / 100), capped = cap > 0 && reg > cap;
    if (capped) reg = cap;
    reg += rf;
    var charges = x.d + x.s + reg + oth;

    var nri = v.res === "nri", deal = price + extra, tds = 0;
    if (!nri) {
      var t = TB.calc["property-purchase-tds-calculator"]({ price: deal, sdv: sdv, land: "bld", res: "res", sp: v.nopan ? "n" : "", _given: {} });
      tds = t && !t.empty && t.n ? pos(t.n.tds) : 0;
    }
    var total = deal + gst + charges, own = total - loan;
    if (loan > total) return no("Check the loan: it is more than the total cost.");

    var save = 0;
    if (w !== "w" && wr && wr < used) {
      var y = dutyAt(wr); save = x.d + x.s - y.d - y.s;
    }
    if (!rp && !rf) notes.push("Registration was left blank, so it counts as zero. Most buyers will have a fee to pay: check your state’s website.");
    if (!sdv) notes.push("No circle value was entered. If it is above the price, the duty and the TDS can both be higher.");
    else if (sdv > price) notes.push("The circle value is " + M(sdv - price) + " above the price. That gap can be taxed as your income: see the " + a("property-deal-value-gap-checker", "deal value gap checker") + ".");
    if (nri) notes.push("The seller is a non-resident, so the TDS follows different rules and is not worked out here. It comes out of the price, so the total stays the same. See the " + a("nri-property-tds-calculator", "NRI property TDS calculator") + ".");
    notes.push("State rates, limits and rounding are as you entered them. Confirm the final amount with the sub-registrar’s office or your state’s own calculator.");

    var rows = [["Value the duty is worked on", base], ["Stamp duty at " + pc(used), x.d]];
    if (sp) rows.push(["Surcharge or cess on it", x.s]);
    rows.push(["Registration charges" + (capped ? " (at the highest fee)" : ""), reg]);
    if (oth) rows.push(["Lawyer, papers and other costs", oth]);
    rows.push({ cls: "hi", cells: ["Charges on top of the price", charges] }, ["Price" + (extra ? " with parking, club and similar charges" : ""), deal]);
    if (gst) rows.push(["GST to the builder", gst]);
    rows.push({ cls: "hi", cells: ["Total cash needed", total] });
    if (loan) rows.push(["Home loan", -loan], ["From your own pocket", own]);
    if (!nri) rows.push(["TDS you hold back from the price", tds], ["Seller gets", deal + gst - tds]);

    var hint = [];
    if (save > 0) hint.push("With a woman as the only buyer, at the rate you entered, the duty would be " + M(save) + " less. Who owns the home matters for more than the duty, so think before you change names.");
    if (tds) hint.push("Pay " + M(deal + gst - tds) + " to the seller and " + M(tds) + " to the government as TDS. Do not add the TDS on top.");
    return {
      verdict: "Registry charges: <em>" + M(charges) + "</em>",
      sub: "With the price, you need " + M(total) + " in all" + (loan ? ": " + M(loan) + " from the loan and " + M(own) + " from your own pocket." : "."),
      rows: rows, hint: hint.length ? hint.join(" ") : null, notes: notes,
      work: [["Stamp duty", M(base) + " × " + pc(used), x.d]].concat(sp ? [["Surcharge or cess", (v.surb === "val" ? M(base) : M(x.d)) + " × " + pc(sp), x.s]] : [])
        .concat([["Registration", (rp ? M(base) + " × " + pc(rp) + (capped ? ", held to " + M(cap) : "") : "No percentage entered") + (rf ? " + " + M(rf) + " fixed" : ""), reg],
          ["Total cash", M(deal + gst) + " + " + M(charges), total]])
        .concat(tds ? [["TDS", "From the property purchase TDS calculator", tds]] : []),
      n: { base: base, rate: used, duty: x.d, sur: x.s, reg: reg, charges: charges, tds: tds, seller: nri ? 0 : deal + gst - tds, total: total, own: own, save: save },
      text: "Stamp duty, registration and other charges: " + M(charges) + ". Total cash needed: " + M(total) + ".",
      csv: [["Item", "Amount"]].concat(rows.map(function (r) { return r.cells || r; }))
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
