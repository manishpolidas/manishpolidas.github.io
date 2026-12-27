/* TCS calculator, tax year 2026-27 (section 394 of the Income-tax Act, 2025; old 206C): money sent abroad under the LRS,
   overseas tour packages, motor vehicles, luxury goods and trade items; and how the TCS comes back. */
(function () {
  var T = TB.T;
  var LRS_LIMIT = 1000000;
  var pc = function (r) { return T.pct(r, 2).replace(/\.00%/, "%").replace(/(\.\d)0%/, "$1%"); };

  // [rate, plain name, limit rule]
  var KINDS = {
    edu: [0.02, "education or medical treatment abroad", "lrs"],
    loan: [0, "education abroad paid from a loan by a bank or financial institution", "nil"],
    tour: [0.02, "an overseas tour package", "all"],
    oth: [0.20, "other purposes under the LRS", "lrs"],
    car: [0.01, "a motor vehicle over ₹10 lakh", "car"],
    lux: [0.01, "luxury goods over ₹10 lakh", "lux"],
    min: [0.02, "liquor, scrap, timber, tendu leaves, minerals, parking, toll or mining", "all"]
  };

  // Download CSV / Excel: the result's own figures, one row each.
  function addCsv(r) {
    if (!r || r.empty || r.csv) return r;
    var T = TB.T, out = [["Item", "Value"]], add = function (x) { if (x) out.push([T.strip(String(x[0])), typeof x[1] === "number" ? x[1] : T.strip(String(x[1] == null ? "" : x[1]))]); };
    (r.rows || []).forEach(add);
    if (!(r.rows || []).length && r.table && r.table.rows) { out = [r.table.head.map(function (h) { return T.strip(String(h)); })]; r.table.rows.forEach(function (row) { out.push(row.map(function (c) { return typeof c === "number" ? c : T.strip(String(c == null ? "" : c)); })); }); }
    if (out.length > 1) r.csv = out;
    return r;
  }
  var cfg = {
    calc: function (v) {
      var k = KINDS[v.kind] || KINDS.edu;
      var amt = v.amt || 0, prior = v.prior || 0;
      if (!amt) return { empty: true, emptySub: "Enter the amount you are paying." };
      var rate = k[0], base = 0, why = "";
      if (k[2] === "nil") { base = 0; why = "TCS is nil when a bank or specified financial institution funds the education with a loan"; }
      else if (k[2] === "lrs") {
        var total = prior + amt;
        base = Math.max(0, total - LRS_LIMIT) - Math.max(0, prior - LRS_LIMIT);
        why = base ? "only the part of this year’s LRS payments above ₹10 lakh is taxed" : "your LRS payments this year are within ₹10 lakh";
      } else if (k[2] === "car") {
        if (amt > LRS_LIMIT) { base = amt; why = "the price is above ₹10 lakh, so TCS is on the whole price"; } else why = "the price is ₹10 lakh or less";
      } else if (k[2] === "lux") { // settled-tds: "exceeding ten lakh rupees" (394(1) Table Sl. 6, Gazette page 417), so exactly 10 lakh is nil
        if (amt > LRS_LIMIT) { base = amt; why = "the price is above ₹10 lakh, so TCS is on the whole price"; } else why = "the price is ₹10 lakh or less";
      } else { base = amt; why = "no limit: TCS from the first rupee"; }
      var noPan = v.pan === "n", eff = rate;
      if (noPan && rate > 0) eff = Math.min(0.2, Math.max(2 * rate, 0.05));
      var tcs = Math.round(base * eff);
      var tax = v.tax || 0;
      var used = Math.min(tcs, tax), refund = tcs - used;
      var n = { tcs: tcs, base: base, rate: eff, used: used, refund: refund, total: amt + tcs };
      var steps = [["Payment", "", amt]];
      if (prior && k[2] === "lrs") steps.push(["Sent earlier this year", "Counts towards the ₹10 lakh limit", prior]);
      steps.push(["Amount TCS is worked on", why, base]);
      steps.push(["Rate", noPan && rate > 0 ? "Higher rate, no valid PAN: twice the rate or 5%, at most 20%" : "Section 394", pc(eff)]);
      steps.push(["TCS", "", tcs]);
      var rows = [["You pay in all", amt + tcs]];
      if (tax) { rows.push(["TCS set against your tax", used]); rows.push(["Refund of the rest", refund]); }
      var how = v.sal === "s"
        ? "Salaried: ask your employer to count the TCS against your salary TDS, using the claims statement (Form 124, which replaced Form 12BB), with the bank’s certificate. Otherwise claim it when you file your return."
        : "Claim it in your return: it is set against your tax, and any excess is refunded after the return is processed. Check it in Form 26AS first.";
      return {
        verdict: tcs ? "TCS to pay: <em>" + T.money(tcs) + "</em>" : "No TCS on this payment",
        sub: (tcs ? "At " + pc(eff) + " on " + T.money(base) + ", for " + k[1] + ". " : "Because " + why + ". ") +
          "TCS is not an extra tax: you get it back against your tax or as a refund.",
        rows: rows, work: steps,
        hint: "<b>Getting it back.</b> " + how,
        notes: ["TCS is under section 394 of the Income-tax Act, 2025 (old section 206C), rates for tax year 2026-27.",
          noPan ? "With no valid PAN, or an inoperative one, the higher rate applies: see the PAN-Aadhaar link guide." : "",
          k[2] === "lux" ? "TCS applies to notified luxury goods priced above ₹10 lakh; at exactly ₹10 lakh there is none. Check with the seller that the item is on the notified list." : ""].filter(Boolean),
        n: n,
        text: "TCS on " + k[1] + ": " + T.money(tcs) + " on " + T.money(amt) + "."
      };
    }
  };
  var calc0 = cfg.calc;
  cfg.calc = function (v) { return addCsv(calc0(v)); };
  // ---- BEGIN round-66 before-you-pay-checker: share the rates; run the form only on the TCS page
  TB.TCS = { KINDS: KINDS, LRS_LIMIT: LRS_LIMIT, calc: cfg.calc };
  var f66 = document.getElementById("tf");
  if (f66 && f66.getAttribute("data-tool") && f66.getAttribute("data-tool") !== "tcs-calculator") return;
  // ---- END round-66 before-you-pay-checker
  TB.tool(cfg);
})();
