/* Home sale net proceeds calculator: the cash after selling a house, flat or plot, the tax still due after the buyer's
   TDS, the set-aside for an exemption, and a timeline. No tax or TDS sums of its own: it calls the calculators of four
   other pages, whose scripts this page loads (see tools/home_sale.py):
     TB.calc["property-capital-gains-calculator"]   the gain and the tax, with the 23 July 2024 indexation choice
     TB.calc["capital-gains-exemption-calculator"]  the tax left after a new house, 54EC bonds or a deposit
     TB.calc["property-purchase-tds-calculator"]    the buyer's TDS for a resident seller
     TB.calc["nri-property-tds-calculator"]         the buyer's TDS for a non-resident seller, and its deposit date
   Dates come from the page data (tools/home_sale.py, from the site's deadline data); none are typed here. */
(function () {
  var T = TB.T, P = TB.prop, M = T.money;
  var SALE = "property-capital-gains-calculator", EX = "capital-gains-exemption-calculator",
    TDSR = "property-purchase-tds-calculator", TDSN = "nri-property-tds-calculator";
  var pos = function (x) { return Math.max(0, +x || 0); };
  var link = function (slug, text) { return P.link(slug, text); };

  function copy(v, extra) {
    var o = {}, k;
    for (k in v) o[k] = v[k];
    o._given = {};
    for (k in (v._given || {})) o._given[k] = v._given[k];
    for (k in extra) { o[k] = extra[k]; o._given[k] = extra[k] !== "" && extra[k] != null; }
    return o;
  }
  // The exemption page's answer for one way of taxing the gain ("flat" or "idx").
  function exempt(v, gain, rate, net) {
    return TB.calc[EX](copy(v, { gain: gain, rate: rate, asset: v.asset === "land" ? "land" : "house", net: net,
      newhouse: pos(v.newhouse), bonds: pos(v.bonds), cgas: pos(v.cgas), owned: v.owned || "0", two: !!v.two }));
  }

  function calc(v) {
    var D = T.data() || {};
    var cost = pos(v.brok) + pos(v.ocost);
    var s = TB.calc[SALE](copy(v, { tcost: cost, tds: 0 }));
    if (!s || s.empty) {
      return { empty: true, emptySub: s && s.emptySub ? s.emptySub.replace(/ to see the tax\.$/, " to see what you keep.") : "Enter the purchase and sale details to see what you keep." };
    }
    if (v.sdate < D.start || v.sdate > D.end)
      return { empty: true, emptySub: "This page works out sales in tax year " + D.year + ", from " + P.day(D.start) + " to " + P.day(D.end) + ". For another year, use the " + link(SALE, "property capital gains calculator") + "." };

    var res = v.res !== "nr", price = pos(v.sprice), stamp = pos(v.stamp), loan = pos(v.loan);
    var lt = s.n.lt === 1, regime = v.regime === "old" ? "old" : "new";
    var notes = [], hint = "";

    // ---- The buyer's TDS, from the TDS pages.
    var tds, tdsNote = "", tdsDue = "", tdsFull = 0;
    if (res) {
      var t = TB.calc[TDSR]({ price: price, sdv: stamp, land: "bld", res: "res", basis: "high", _given: {} });
      tds = t && !t.empty ? pos(t.n.tds) : 0;
      if (tds) {
        var y = +v.sdate.slice(0, 4), mo = +v.sdate.slice(5, 7) - 1;
        tdsDue = TB.tdsp.due(y, mo).toISOString().slice(0, 10);
        tdsNote = "1% of the " + (stamp > price ? "stamp duty value" : "price") + " (section 194-IA, now 393(1) Table item 3(i)).";
      } else tdsNote = "No TDS: the price and the stamp duty value are both under ₹50 lakh.";
    } else {
      var tn = TB.calc[TDSN]({ price: price, term: lt ? "lt" : "st", sreg: regime, sdv: stamp, pd: v.sdate, buyer: "ind", _given: {} });
      tdsFull = tn && !tn.empty ? pos(tn.n.tds) : 0;
      tds = tdsFull;
      tdsDue = tn && tn.n.deposit ? tn.n.deposit : "";
      tdsNote = "The capital gains rate with surcharge and cess, on the whole price (section 195, now 393(2)): " + link(TDSN, "see how") + ".";
    }

    // ---- Tax on the gain, and what an exemption leaves.
    var taxNoEx = pos(s.n.tax), tax = taxNoEx, ex = null;
    var setAside = pos(v.newhouse) + pos(v.bonds) + pos(v.cgas);
    var net0 = pos(s.n.consideration) - cost;
    if (setAside && lt && s.n.gain > 0) {
      ex = exempt(v, s.n.gain, "flat", net0);
      if (s.n.taxIdx != null && s.n.gainIdx > 0) {
        var ei = exempt(v, s.n.gainIdx, "idx", net0);
        if (!ei.empty && (ex.empty || ei.n.tax < ex.n.tax)) ex = ei;
      }
      if (ex.empty) ex = null;
      else tax = Math.min(taxNoEx, pos(ex.n.tax));
    } else if (setAside && !lt) {
      notes.push("<b>The set-aside doesn’t cut this tax.</b> The gain is short-term (held 24 months or less), and a new house or bonds only exempt a long-term gain.");
    } else if (setAside && lt && !(s.n.gain > 0)) {
      notes.push("There is no gain to exempt, so the money set aside doesn’t change the tax.");
    }

    // A non-resident with a lower deduction certificate: about the tax on the gain, never more than the full TDS.
    if (!res && v.lowcert) {
      tds = Math.min(tdsFull, tax);
      notes.push("With a lower deduction certificate the TDS shown is our estimate, your tax on the gain; the certificate itself says the rate. Without one the buyer would deduct " + M(tdsFull) + ".");
    }

    var cash = price - loan - cost - tds;
    var due = tax - tds;
    var net = price - loan - cost - tax;
    var free = net - setAside;

    // ---- Stamp duty value gap.
    if (s.n.consideration > price) {
      hint = "<b>The stamp duty value counts as your price.</b> It is " + M(stamp) + ", more than 110% of the " + M(price) + " in the deed, so your gain is worked out on " + M(stamp) + " (section 50C, now 78), though you receive only " + M(price) + ". The buyer may also be taxed on the gap: check both sides with the " + link("property-deal-value-gap-checker", "property deal value gap checker") + ".";
    } else if (stamp > price) {
      hint = "<b>The stamp duty value is above your price, within 10%.</b> Your price is used for the gain. The buyer’s TDS is on the higher figure. The " + link("property-deal-value-gap-checker", "property deal value gap checker") + " shows where the line falls.";
    }

    // ---- Rows.
    var rows = [["Sale price", price]];
    if (loan) rows.push(["Less the home loan closed", -loan]);
    if (cost) rows.push(["Less brokerage and other costs", -cost]);
    if (tds) rows.push(["Less TDS the buyer deducts", -tds]);
    rows.push(cash >= 0 ? ["Cash in hand at the sale", cash] : ["Short at the sale: you pay in", -cash]);
    rows.push(["Tax on the gain" + (ex && tax < taxNoEx ? ", after the exemption" : ""), tax]);
    if (tds) rows.push(["Less TDS credit", -tds]);
    rows.push(due >= 0 ? ["Tax due later", due] : ["Refund due after you file", -due]);
    rows.push(net >= 0 ? ["Net after tax", net] : ["Net after tax: a shortfall of", -net]);
    if (setAside) {
      rows.push(["Money to set aside", setAside]);
      rows.push(free >= 0 ? ["Free to spend", free] : ["Short of the set-aside by", -free]);
    }

    // ---- How it was worked out: the property page's steps (without its TDS lines), then the cash.
    var work = (s.work || []).filter(function (w) { return !/^(Less the buyer|Tax left to pay|Refund)/.test(String(w[0])); });
    if (ex && tax < taxNoEx) {
      work.push(["Exemption", (ex.n.e54 ? "Section 54 (now 82), a new house" : ex.n.e54f ? "Section 54F (now 86), a new house" : "") + (ex.n.e54ec ? ((ex.n.e54 || ex.n.e54f) ? ", and " : "") + "54EC (now 85) bonds" : ""), -pos(ex.n.exempt)]);
      work.push(["Tax on the gain left", "From the capital gains exemption calculator, with cess", tax]);
    }
    work.push(["Cash at the sale", "Price " + M(price) + (loan ? ", less the loan " + M(loan) : "") + (cost ? ", less costs " + M(cost) : "") + (tds ? ", less TDS " + M(tds) : ""), cash]);
    work.push([due >= 0 ? "Tax due later" : "Refund", "Tax " + M(tax) + " less the TDS credit " + M(tds), Math.abs(due)]);
    work.push(["Net after tax", "Price, less the loan, the costs and the tax", net]);
    if (setAside) work.push(["Free to spend", "Net after tax less " + M(setAside) + " set aside", free]);

    // ---- Timeline.
    var tl = [];
    var add = function (iso, what, amt) { tl.push({ iso: iso, cells: [iso ? P.day(iso) : "", what, amt] }); };
    add(v.sdate, "Sale day: the buyer pays the price less TDS" + (loan ? "; the bank is paid to close the loan" : "") + (cost ? "; brokerage and costs are paid" : ""), cash >= 0 ? cash : "You pay in " + M(-cash));
    if (tds && tdsDue) add(tdsDue, "The buyer deposits your TDS. Check it in Form 26AS or the AIS a few days later", tds);
    if (due > 0) {
      var nxt = (D.adv || []).filter(function (d) { return d >= v.sdate; })[0];
      if (nxt) add(nxt, "Advance tax: pay the tax on the gain less TDS with this instalment (or the ones after it) to avoid interest", due);
      else add(D.end, "Advance tax: the sale came after the last instalment, so pay the tax on the gain by the end of the tax year", due);
    }
    if (lt && pos(v.bonds)) add(P.addMonths(v.sdate, 6), "Last day to buy section 54EC (now 85) bonds", pos(v.bonds));
    if (pos(v.cgas)) add(D.itr, "Deposit in a Capital Gains Account, before you file", pos(v.cgas));
    add(D.itr, "Return due: report the gain" + (setAside && lt ? " and the exemption" : "") + ", claim the TDS" + (due < 0 ? "; the refund follows processing" : due > 0 ? "; pay any tax not yet paid, with interest" : ""), due < 0 ? "Refund " + M(-due) : due > 0 ? due : "Nil");
    if (lt && pos(v.newhouse)) add(P.addMonths(v.sdate, 24), "Last day to buy the new house (" + P.day(P.addMonths(v.sdate, 36)) + " to finish building one)", pos(v.newhouse));
    if (lt && pos(v.cgas)) add(P.addMonths(v.sdate, 36), "Capital Gains Account money not used for the house by now is taxed", pos(v.cgas));
    tl.sort(function (a, b) { return a.iso < b.iso ? -1 : a.iso > b.iso ? 1 : 0; });

    // A list, not a table: three columns of dates and sentences don't fit a phone.
    var html = '<p class="hs-h"><b>What is due when</b></p><ul class="bullets hs-tl">' + tl.map(function (r) {
      var c = r.cells;
      return "<li><b>" + c[0] + "</b>: " + c[1] + ": <b>" + (typeof c[2] === "number" ? M(c[2]) : c[2]) + "</b></li>";
    }).join("") + "</ul>";

    notes.unshift("Buyer’s TDS: " + tdsNote);
    if (!res) notes.push("Non-residents get no indexation choice and no basic exemption against the gain.");
    if (due > 0) notes.push("Advance tax is due only if your tax for the year, after TDS, is ₹10,000 or more. The " + link("advance-tax-calculator", "advance tax calculator") + " works out the whole year.");
    if (!setAside && lt && s.n.gain > 0) notes.push("A new house or 54EC bonds bought in time can cut this tax: add them under “Money you will set aside”.");
    notes.push("Every tax figure is from the " + link(SALE, "property capital gains calculator") + (ex ? " and the " + link(EX, "capital gains exemption calculator") : "") + ". Information, not advice.");

    var verdict = net >= 0 ? "You keep <em>" + M(net) + "</em> after tax" : "After tax you are short by <em>" + M(-net) + "</em>";
    var sub = (cash >= 0 ? "Cash in hand at the sale " + M(cash) : "You pay in " + M(-cash) + " at the sale") +
      (due > 0 ? ", then " + M(due) + " more tax to pay." : due < 0 ? ", plus a refund of " + M(-due) + " after you file." : "; no more tax to pay.") +
      (setAside ? " " + M(Math.max(0, free)) + " is free to spend after the " + M(setAside) + " you set aside." : "");

    var csv = [["Item", "Amount"]].concat(rows.map(function (r) { return [r[0], r[1]]; }))
      .concat([[""], ["When", "What is due", "Amount"]]).concat(tl.map(function (r) { return r.cells.map(function (c) { return typeof c === "number" ? c : T.strip(String(c)); }); }));

    return {
      verdict: verdict,
      sub: sub,
      rows: rows,
      html: html,
      hint: hint,
      work: work,
      notes: notes,
      csv: csv,
      n: { price: price, loan: loan, costs: cost, tds: tds, tax: tax, taxNoEx: taxNoEx, exempt: ex ? pos(ex.n.exempt) : 0,
        cash: cash, due: due, net: net, setAside: setAside, free: free, lt: lt ? 1 : 0, method: s.n.method,
        gain: s.n.gain, gap: s.n.consideration > price ? 1 : 0, tdsDue: tdsDue },
      share: "Selling my home: " + M(net) + " left after tax.",
      text: "Home sale: cash at the sale " + M(cash) + ", tax " + M(tax) + ", TDS " + M(tds) + ", net after tax " + M(net) + "."
    };
  }

  TB.tool({ calc: calc });
})();
