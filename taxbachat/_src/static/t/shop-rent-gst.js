/* GST on rent (tools/shop_rent_gst.py quotes the rules). K = its RULE; registration limit = TB.gstb.regLimit.
     payer: "none", "landlord" (forward charge), "tenant" (reverse charge), "ask" (two entries can be read either way) */
(function () {
  var TB = window.TB, T = TB.T, K = T.data() || {}, G = TB.gstb, SLUG = "shop-rent-gst-checker";

  function decide(v, over) {
    var land = v.land || "no", ten = v.ten || "no", use = v.use || "shop", tr = ten !== "no";
    if (use === "live") return !tr ? ["none", "home"] : v.self === "biz" ? ["tenant", "home"] : ["none", "own"];
    if (use === "shrine" && v.rent < K.shrine) return ["none", "shrine"];
    if (use === "mix" && tr && !(land === "no" && ten === "reg")) return ["ask", "mix"];
    if (land === "reg") return ["landlord", "reg"];
    if (land === "comp") return ["none", "comp"];
    if (ten === "reg") return ["tenant", "shop"];
    return ["none", over ? "mustreg" : ten === "comp" ? "tcomp" : "noreg"];
  }

  function calc(v) {
    var n = { payer: "", why: "", gst: null, toLandlord: null, limit: 0, over: false, bad: 0 };
    var m = G.m2, rent = v.rent || 0, bill = v.gst || 0;
    if (!(rent > 0)) return { empty: true, emptySub: "Enter the monthly rent.", n: n };
    var L = G.regLimit("services", v.state), lim = L.limit, yr = G.r2(rent * 12), turn = Math.max(v.turn || 0, yr), over = turn > lim, lk = T.lakh(lim);
    var d = decide({ rent: rent, use: v.use, land: v.land, ten: v.ten, self: v.self }, over), payer = d[0], why = d[1];
    var tax = G.r2(rent * K.rate / 100), gst = payer === "none" ? 0 : tax, add = payer === "landlord" ? tax : 0;
    var bad = payer === "ask" ? 0 : Math.max(0, G.r2(bill - add)); if (bad <= K.tol) bad = 0;
    n = { payer: payer, why: why, gst: payer === "ask" ? null : gst, toLandlord: payer === "ask" ? null : G.r2(rent + add), limit: lim, over: over, bad: bad };

    var verdict, sub, notes = [], steps = [];
    if (payer === "landlord") {
      verdict = "The <em>landlord</em> adds " + m(tax) + " GST";
      sub = "The tenant pays " + m(rent + tax) + " a month to the landlord, who pays the GST to the government.";
      steps.push("Tenant: ask for a tax invoice with the landlord’s GST number.");
      if (v.ten === "reg") steps.push("Tenant: you can usually claim this GST as credit if the place is for your taxable business.");
    } else if (payer === "tenant") {
      verdict = "The <em>tenant</em> pays " + m(tax) + " GST to the government";
      sub = "The landlord gets only the rent of " + m(rent) + ". This is called reverse charge.";
      steps.push("Tenant: pay the GST in cash with your GST return, not from credit.");
      steps.push("Tenant: make your own invoice and payment voucher if the landlord is not registered.");
      if (v.ten === "reg") steps.push("Tenant: you can usually claim it as credit after paying, if it is for your taxable business.");
      if (v.ten === "comp") notes.push("The rule for homes says “any registered person”, so it covers a composition dealer too. The relief for composition dealers is only for business property.");
    } else if (payer === "ask") {
      verdict = "GST is likely, but <em>ask who pays</em>";
      sub = "A house used for business can fall under two rules. " + (v.land === "no" ? "One makes the tenant pay " + m(tax) + ". The other lets a composition dealer off." :
        v.land === "comp" ? "One makes the tenant pay " + m(tax) + ". Under the other, no GST is added to the bill." : "The GST is " + m(tax) + " a month under both. One makes the tenant pay it, the other the landlord.");
      notes.push("From 18 July 2022 a registered tenant pays GST on a “residential dwelling”. The rule for other property is different. The texts we read do not say which one covers a house used as an office or shop.");
      steps.push("Agree in writing who pays, after asking a GST professional. Do not pay it twice.");
    } else {
      verdict = "<em>No GST</em> is added to this rent" + (why === "mustreg" ? " yet" : "");
      sub = why === "home" ? "A home let to someone who is not registered, to live in, has no GST." :
        why === "own" ? "The tenant is registered but rents the home personally, to live in." :
        why === "shrine" ? "A shop on the grounds of a religious place has no GST below " + T.money(K.shrine) + " a month, if a registered trust owns the place." :
        why === "comp" ? "A landlord in the composition scheme cannot add GST to the bill." :
        why === "mustreg" ? "But the landlord is over the " + lk + " limit and should register. Then GST would be " + m(tax) + " a month." :
        why === "tcomp" ? "The landlord is not registered, and a composition dealer does not pay it in their place." : "Neither side is registered for GST.";
      steps.push(why === "mustreg" ? "Landlord: apply on the GST portal within 30 days of crossing the limit." : "Check again if either side registers for GST or the use changes.");
      if (why === "own") notes.push("This holds only if the rent is on the tenant’s own account. If the business pays the rent or claims it as a cost, choose “The tenant’s business”.");
      if (why === "comp") notes.push("The landlord may owe tax under the scheme from their own pocket. There is also a cap on services a composition dealer can supply, so the landlord should check that they can still use it.");
      if (why === "tcomp") notes.push("This has been so since 16 January 2025. For 10 October 2024 to 15 January 2025, the government settled what had been done.");
      if (why === "shrine") notes.push("The place must be open to the public and owned by a trust registered as religious or charitable. If not, choose “Shop, office, godown”.");
    }
    if (payer === "tenant" && over && (v.land || "no") === "no" && v.use !== "live") notes.push("The landlord is over the " + lk + " limit. If they must register, they will add the GST from then on, and the tenant stops paying it. A landlord whose tenants all pay the GST may not have to register. We could not confirm that.");
    if ((why === "noreg" || why === "tcomp") && turn >= lim * 0.9) notes.push("The landlord is close to the " + lk + " limit. Keep a running total.");
    if (over && !(v.turn > lim) && (v.land || "no") === "no" && v.use !== "live") notes.push("This rent alone is " + T.money(yr) + " a year, above the limit.");
    if (why === "mustreg" && L.grp === "ne4") notes.push("The limit in your state is lower than in most states. Check it with the state GST office.");
    if (bad) {
      notes.push(payer === "landlord" ? "The landlord added " + m(bill) + ", which is " + m(bad) + " too much." : "The landlord added " + m(bill) + ". GST should not be on the landlord’s bill here.");
      steps.unshift("Ask the landlord to correct the bill and return " + m(bad) + " a month.");
    } else if (payer === "landlord" && bill && bill < tax - K.tol) notes.push("The landlord added " + m(bill) + ", which is less than " + K.rate + "%. Ask how it was worked out.");

    var rows = [["Rent a month", m(rent)]];
    if (payer !== "ask") rows.push(["GST at " + K.rate + "%", gst ? m(gst) : "None"], ["Who pays it to the government", payer === "none" ? "No one" : payer === "tenant" ? "The tenant" : "The landlord"], ["Tenant gives the landlord", m(n.toLandlord)]);
    else rows.push(["GST at " + K.rate + "%, if due", m(tax)]);
    if (gst) rows.push(["GST in a year", m(tax * 12)]);
    return {
      verdict: verdict, sub: sub, rows: rows, notes: notes,
      next: '<p><b>What to do</b></p><ul class="sr-l"><li>' + steps.join("</li><li>") + "</li></ul>",
      n: n, text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
