/* Can you give Form 121 (old Form 15G or 15H), under section 393(6) of the Income-tax Act, 2025 and Rule 211 of the
   Income-tax Rules, 2026? Nil estimated tax is the test; the payer's own TDS limit shows whether you need it at all. */
(function () {
  var T = TB.T;
  // TDS limits a year, per payer: [limit under 60, limit 60 or over, what it is]
  var KINDS = {
    bank: [50000, 100000, "interest from a bank or post office"],
    epf: [50000, 50000, "an EPF withdrawal", true], // TDS at ₹50,000 or more (section 392(7)), not only above it
    oint: [10000, 10000, "interest from a company or other payer"],
    div: [10000, 10000, "dividend or mutual fund income"],
    rent: [600000, 600000, "rent paid by a business"],
    ins: [20000, 20000, "insurance commission"],
    life: [100000, 100000, "a life insurance payout"], // round-94: 393(1) Table Sl. 8(i), "₹1,00,000", Gazette page 402
    other: [0, 0, "this payment"]
  };

  // ---- BEGIN round-94 F15: every payer listed (rows nm_, am_, ty_). Section 393(6) Note (Gazette page 416): except for a
  // resident individual of 60 or more, the form is shut if the listed payments together exceed "the maximum amount not
  // chargeable to tax". Limits are per payer; the same name and kind is one payer. The old one-payer inputs keep their result.
  function payers(v) {
    var idx = {}, out = [];
    T.list(v, "b").forEach(function (r) {
      var a = r.am || 0; if (!(a > 0)) return;
      var nm = (r.nm || "").trim(), ty = KINDS[r.ty] ? r.ty : "bank", key = nm ? ty + ":" + nm.toLowerCase() : "#" + r._i, p = idx[key];
      if (!p) { p = idx[key] = { name: nm || "Payer " + r._i, ty: ty, amt: 0 }; out.push(p); }
      p.amt += a;
    });
    return out;
  }
  function many(v, list, today) {
    var M = T.money, huf = v.who === "huf", ind = v.who !== "huf" && v.who !== "oth", over60 = ind && (v.age === "s60" || v.age === "s80");
    var regime = v.regime === "old" ? "old" : "new", age = !over60 ? 30 : v.age === "s80" ? 80 : 65, cg = Math.min(v.cg || 0, v.inc || 0);
    if (!v._given.inc) return { empty: true, emptySub: "Enter your estimated taxable income for the year." };
    var t = TB.tax.compute({ regime: regime, age: age, resident: v.res !== "nr", other: Math.max(0, (v.inc || 0) - cg), std: 0, ltcg112: cg });
    var exempt = TB.tax.slabsFor(regime, over60 ? age : 0, true, t.year)[0].to;
    var total = list.reduce(function (s, p) { return s + p.amt; }, 0), why = [], hint = [];
    if (v.res === "nr") why.push("Non-residents can’t give Form 121. The payer deducts tax at the rate for non-residents.");
    if (v.who === "oth") why.push("Only individuals and HUFs can give it. Companies and firms can’t.");
    if (!why.length && t.total) why.push("Your estimated tax is " + M(t.total) + ", not nil.");
    if (!why.length && !over60 && total > exempt) why.push("These payments add up to " + M(total) + ", over your basic exemption limit of " + M(exempt)
      + ". " + (huf ? "An HUF" : "Under 60, you") + " can’t give the form then, even with nil tax.");
    var ok = !why.length, give = [], shut = false, items = list.map(function (p) {
      var k = KINDS[p.ty], lim = over60 ? k[1] : k[0], need = k[3] ? p.amt >= lim : p.amt > lim, nm = "<b>" + TB.esc(p.name) + "</b>: ";
      if (p.ty === "rent") need = p.amt > 50000;   // a month's rent above ₹50,000 is enough; the year alone can't rule that out
      if (huf && p.ty === "div") { shut = true; return nm + "an HUF can’t give the form for company dividends, so expect TDS on those. For mutual fund income it can."; }
      if (need) give.push(p.name);
      if (p.ty === "rent") return nm + (need ? "give it if any month’s rent is over ₹50,000. TDS on rent goes by the month." : "not needed. No month can be over ₹50,000.");
      var by = M(p.amt) + " is " + (need ? (p.amt === lim ? "at" : "over") : "within") + " the " + M(lim) + " limit for " + k[2];
      return nm + (need ? "give it. " : "not needed. ") + by + ".";
    });
    if (ok && shut && !give.length) { ok = false; why.push("An HUF can’t give it for company dividends, and no other payer here is over its limit."); }
    var y = +today.slice(0, 4) + (today.slice(5) >= "04-01" ? 1 : 0);
    if (ok && cg > 0) hint.push("Part of your income is taxed at special rates, and the rebate doesn’t cover that. Check your tax with a chartered accountant before you sign.");
    if (ok && total > (v.inc || 0)) hint.push("The payments listed come to more than your total income. Check that your income figure includes them.");
    var names = give.map(TB.esc), who = names.length > 3 ? "these " + names.length + " payers" : names.length > 1 ? names.slice(0, -1).join(", ") + " and " + names[names.length - 1] : names[0];
    var ev = { iso: y + "-04-01", slug: "form-15g-15h-checker", name: "Give Form 121 to your banks", line: "A new tax year starts today. If your tax for the year will be nil, give each bank a fresh Form 121." };
    return {
      verdict: !ok ? "No, you can’t give Form 121" : give.length ? "Yes. Give Form 121 to " + who : "You can give Form 121, but you don’t need to",
      sub: !ok ? why[0] : give.length ? "Your estimated tax is nil. Give it now, before the next amount is credited or paid. Tax already cut comes back only through your return."
        : "Your estimated tax is nil, and each payer below is within its limit, so no TDS is expected.",
      html: ok ? "<ul class=\"bullets\">" + items.map(function (s) { return "<li>" + s + "</li>"; }).join("") + "</ul>"
        + "<p><b>When:</b> once each tax year, to each payer. Give a fresh one from 1 April " + y + ".</p>"
        + "<p><button type=\"button\" class=\"btn ghost small\" data-ics-one=\"" + TB.esc(JSON.stringify(ev)) + "\" data-file=\"form-121-april.ics\">Add an April reminder to my calendar</button></p>" : "",
      hint: hint.join(" "),
      work: [["Estimated taxable income", "", v.inc || 0], ["Tax on it, " + regime + " regime, after rebate", "", t.total]]
        .concat(over60 ? [] : [["All payments listed", "Must not be over " + M(exempt), total]]),
      notes: ["A false declaration can lead to penalty and prosecution. The income is still taxable and must be reported in your return."],
      next: ok ? "" : "<p>Let TDS be cut, and claim it back in your return. If your tax will be lower than the TDS, you can also apply for a lower deduction certificate (Form 128).</p>",
      n: { ok: ok ? 1 : 0, tax: t.total, total: total, exempt: exempt, give: ok ? give.length : 0, payers: list.length }
    };
  }
  // ---- END round-94 F15

  TB.tool({
    render: function (r, v) {   // round-94 F15: the old one-payer boxes, only for figures already in them
      var e = document.getElementById("f121old");
      if (e) e.hidden = !!payers(v).length || !(v.pamt || e.contains(document.activeElement));
    },
    calc: function (v) {
      var list = payers(v);
      if (list.length) return many(v, list, TB.todayIST());
      if (!v.inc && !v.pamt) return { empty: true, emptySub: "Enter your estimated taxable income for the year." };
      var senior = v.age === "s60" || v.age === "s80", k = KINDS[v.kind] || KINDS.other;
      var limit = senior ? k[1] : k[0];
      var reasons = [], cautions = [];
      var ok = true;
      if (v.res === "nr") { ok = false; reasons.push("Non-residents can’t give Form 121. The payer deducts tax at the rate for non-residents."); }
      if (v.who === "oth") { ok = false; reasons.push("Only individuals and HUFs can give it. Companies and firms can’t."); }
      var regime = v.regime === "old" ? "old" : "new";
      var cg = Math.min(v.cg || 0, v.inc || 0);
      var t = TB.tax.compute({ regime: regime, age: v.age === "s80" ? 80 : senior ? 65 : 30, resident: v.res !== "nr", other: Math.max(0, (v.inc || 0) - cg), std: 0, ltcg112: cg });
      var nil = t.total === 0;
      if (ok && !nil) { ok = false; reasons.push("Your estimated tax is " + T.money(t.total) + ", not nil. Form 121 is only for people whose tax for the year will be nil."); }
      if (ok && cg > 0) cautions.push("Part of your income is taxed at special rates, and the rebate doesn’t cover that. Check your tax with a chartered accountant before you sign.");
      var exempt = TB.tax.slabsFor(regime, v.age === "s80" ? 80 : senior ? 60 : 0, true, t.year)[0].to;
      // Section 393(6), Note (Gazette page 416): only a resident individual of 60 or more may go over the basic exemption limit.
      if (ok && !(senior && v.who !== "huf") && v.pamt > exempt) {
        ok = false;
        reasons.push("The payment is " + T.money(v.pamt) + ", over your basic exemption limit of " + T.money(exempt) + ". " + (v.who === "huf" ? "An HUF" : "Under 60, you") + " can’t give the form then, even with nil tax.");
      }
      var needs = !!v.pamt && (k[3] ? v.pamt >= limit : v.pamt > limit);
      if (ok && v.pamt && !needs && limit) {
        cautions.push("This payer deducts no TDS below " + T.money(limit) + " a year, so you may not need the form for this payer at all.");
        // settled-tds: VERIFY rows 38 (rent) and 41 (dividend).
        if (v.kind === "rent") cautions.push("For rent the limit is ₹50,000 for a month or part of a month: a month above ₹50,000 needs TDS even if the year is below " + T.money(limit) + ". Check your monthly rent with the payer.");
        if (v.kind === "div") cautions.push("For dividends from a company, the " + T.money(limit) + " limit is only for an individual paid by a mode other than cash. An HUF, or anyone paid in cash, has TDS from the first rupee.");
      }
      var verdict = ok ? "Yes, you can give Form 121" : "No, you can’t give Form 121";
      var work = [["Estimated taxable income", "", v.inc || 0], ["Tax on it, " + (regime === "new" ? "new" : "old") + " regime, after rebate", "Rebate makes tax nil in the new regime up to " + T.lakh(TB.tax.rebateFor(t.year).upto), t.total],
        ["Test: is the tax nil?", "", nil ? "Yes" : "No"]];
      if (v.pamt) work.push(["TDS limit for " + k[2], senior ? "Senior citizen limit" : "Limit under 60", limit]);
      var html = "";
      if (reasons.length) html += "<p class=\"tds-no\">" + reasons.join(" ") + "</p>";
      var next = ok ? ["Fill Form 121 with your PAN, the estimated income and the payer’s details.", "Give it to each bank or payer before the income is paid or credited. Ask for the acknowledgement.",
        "Do it again every tax year. If your income rises so that tax is due, tell the payer and pay the tax in your return."] :
        ["Let TDS be cut, and claim it in your return: see the TDS rate finder.", "If your tax will be lower than the TDS, you can also apply for a lower deduction certificate (Form 128)."];
      html += "<ol>" + next.map(function (s) { return "<li>" + s + "</li>"; }).join("") + "</ol>";
      return {
        verdict: verdict,
        sub: ok ? "Your estimated tax for the year is nil. Form 121 replaces the old Form 15G (under 60) and Form 15H (60 and over)." : "See why below.",
        html: html,
        hint: cautions.length ? cautions.join(" ") : "",
        work: work,
        notes: ["A false declaration can lead to penalty and prosecution. Interest and income are still taxable and must be reported in your return."],
        n: { ok: ok ? 1 : 0, tax: t.total, limit: limit, needs: needs ? 1 : 0 }
      };
    }
  });
})();
