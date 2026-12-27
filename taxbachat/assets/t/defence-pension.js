/* Defence gallantry and operational pension checker (tools/family_dues.py, with the text read). Schedule III of the
   Income-tax Act, 2025: Sl. No. 14 (gallantry awardee's pension), 15 (the awardee's family), 16 (family pension after a
   death on operational duty, with rule 281), 38A (disability pension, Finance Act, 2026). If none fits, the pension is
   salary (own) or other income less the section 93(1)(d) deduction (family). Tax by TB.tax.compute. */
(function () {
  var T = TB.T, M = T.money, D = T.data(), R = Math.round, SLUG = "defence-gallantry-and-operational-pension-checker";
  var amt = function (x) { return +x > 0 ? R(+x) : 0; };
  var ul = function (a) { return '<ul class="fdu-l"><li>' + a.join("</li><li>") + "</li></ul>"; };

  // Each test returns { ref, name, checks: [[check, 1 met | 0.5 to confirm | 0 not met, why]], proof: [] }.
  function award(v) {
    var fam = v.side !== "own", c = [];
    c.push(["Central or State Government service", v.svc === "no" ? 0 : 1, "Armed and paramilitary forces count"]);
    c.push(["A gallantry award the entry covers", v.award === "none" ? 0 : v.award === "oth" ? 0.5 : 1, v.award === "none" ? "No award entered" : v.award === "oth" ? "Counts only if the Central Government has notified it" : "Named in the Act"]);
    if (fam) c.push(["You are family of the awardee", v.rel === "oth" ? 0 : 1, v.rel === "oth" ? "Family is the spouse, children, and dependent parents, brothers and sisters (Note 2)" : "Note 2 to Schedule III"]);
    return { ref: fam ? "Sl. No. 15" : "Sl. No. 14", name: fam ? "Family pension of a gallantry awardee" : "Gallantry awardee's pension", checks: c,
      proof: ["The award citation or gazette entry", "The pension payment order naming the award"].concat(v.award === "oth" ? ["The notification that covers the award"] : [], fam ? ["Proof that you are the awardee's family"] : []) };
  }
  function duty(v) {
    var listed = !!D.circ[v.how], heir = v.rel === "wid" || v.rel === "ch" || !!v.nom;
    return { ref: "Sl. No. 16", name: "Family pension after a death on operational duty", checks: [
      ["Armed or paramilitary forces of the Union", v.svc === "mil" || v.svc === "para" ? 1 : 0, "Other government service is not covered"],
      ["You are the widow, a child or a nominated heir", heir ? 1 : 0, heir ? "Named in the entry" : v.rel === "hus" ? "The entry says widow; a husband fits as the nominated heir" : "Others need to be the nominated heir"],
      ["The death was in a listed circumstance", listed ? 1 : 0, listed ? "Rule 281(1)(" + v.how + "): " + D.circ[v.how].charAt(0).toLowerCase() + D.circ[v.how].slice(1) : v.how ? "Not one of the circumstances in rule 281(1)" : "Choose how the member died"],
      ["Certified by the department or service headquarters", String(v.cert) === "1" ? 1 : listed ? 0.5 : 0, String(v.cert) === "1" ? "Rule 281(2)" : "Rule 281(2) needs it"]],
      proof: ["The certificate of death on operational duty, from the head of department or service headquarters", "The family pension payment order", "Proof that you are the widow, child or nominated heir"] };
  }
  function disab(v) {
    var inv = v.left === "inv";
    return { ref: "Sl. No. 38A", name: "Disability pension", checks: [
      ["Armed or paramilitary forces of the Union", v.svc === "mil" ? 1 : v.svc === "para" ? 0.5 : 0, v.svc === "para" ? "Covered once the start date is notified; the interim rule names only the Indian armed forces" : "Other government service is not covered"],
      ["Invalided out for a disability from service", inv ? 1 : 0, inv ? "Not retired on superannuation or otherwise" : "Pension after retirement is not covered"]],
      proof: ["The invaliding medical board's papers", "The pension payment order showing the service and disability elements"] };
  }

  function calc(v) {
    var pen = amt(v.pen);
    if (!pen) return { empty: true, emptySub: "Enter the pension for the year.", n: { status: 0, exempt: 0, taxable: 0, tax: 0 } };
    var fam = v.side !== "own", tests = [award(v), fam ? duty(v) : disab(v)];
    tests.forEach(function (t) { t.s = Math.min.apply(null, t.checks.map(function (c) { return c[1]; })); });
    var best = tests[1].s > tests[0].s ? tests[1] : tests[0], s = best.s, rg = v.rg === "old" ? "old" : "new";

    // the tax if the pension is not exempt
    var inc = amt(v.inc), base = { regime: rg, year: TB.year(), age: amt(v.age) || 45 }, cap = D.cap[rg];
    var ded = fam ? R(Math.min(pen / 3, cap)) : Math.min(pen, rg === "old" ? TB.tax.L.stdOld : TB.tax.stdFor(TB.year()));
    var t0 = TB.tax.compute(Object.assign({}, base, { std: 0, other: inc })).total;
    var tax = TB.tax.compute(Object.assign({}, base, { std: 0, other: inc + pen - ded })).total - t0;

    var exempt = s === 1 ? pen : 0, taxable = pen - ded, notes = [], steps = [];
    var open = s === 0.5 ? best.checks.filter(function (c) { return c[1] === 0.5; }).map(function (c) { return c[0]; }) : [];
    var html = "<h3>The checks</h3>" + tests.filter(function (t) { return t === best || !s; }).map(function (t) {
      return "<h4>" + t.name + " (Schedule III " + t.ref + ")</h4>" + T.table({ head: ["Check", "Met?", "Why"], rows: t.checks.map(function (c) {
        return { cls: c[1] === 1 ? "" : "hi", cells: [c[0], c[1] === 1 ? "Yes" : c[1] ? "To confirm" : "No", c[2]] }; }) });
    }).join("");
    if (s) html += "<h3>Proof to keep</h3>" + ul(best.proof);

    if (best.ref === "Sl. No. 38A" && s) notes.push("The Finance Act, 2026 added this entry from a date the government will notify. Until then, its Note 12 keeps the entire disability pension of \"a disabled officer of the Indian armed forces\" exempt. Confirm how it applies to your rank and force.");
    if (v.award === "oth") notes.push("We could not open the list of notified awards. Ask your record office for the notification.");
    if (s !== 1 && fam) notes.push("An ordinary family pension is other income, not salary, so the standard deduction does not apply.");
    notes.push("The tax-free pension is exempt in both regimes. Information, not advice.");

    if (s === 1) steps.push("Give the pension office a copy of the proof so that it does not deduct TDS.", "Show the pension as exempt income in your return.", "If TDS was deducted, claim it back in the return.");
    else if (s) steps.push("Settle what is open: " + open.join("; ").toLowerCase() + ".", "Until then, plan for the tax shown here.");
    else steps.push(fam ? "Show the pension as other income, less the deduction." : "Show the pension as salary, less the standard deduction.", "If a fact here is wrong, ask the record office for a corrected pension order.");

    return {
      n: { status: s, exempt: exempt, taxable: s === 1 ? 0 : taxable, tax: s === 1 ? 0 : tax, saved: s === 1 ? tax : 0, ded: ded },
      verdict: s === 1 ? "Tax-free: <em>" + M(pen) + "</em>" : s ? "Tax-free <em>once confirmed</em>" : "Taxable: <em>" + M(taxable) + "</em>",
      sub: s === 1 ? best.name + ", Schedule III " + best.ref + ". " + (tax ? "Taxed, it would have cost about " + M(tax) + "." : "It would add no tax at your income anyway.")
        : s ? "Still open: " + open.join("; ").toLowerCase() + ". Without it, " + M(taxable) + " is taxed, adding about " + M(tax) + "."
        : "No exemption fits these answers. The pension adds about " + M(tax) + " to your tax.",
      rows: [["Pension", pen], ["Tax-free", exempt], ["Taxable", s === 1 ? 0 : taxable], [s === 1 ? "Tax saved" : "Tax it adds", tax]],
      html: html,
      work: [["Pension for the year", "", pen], ["Less: deduction if taxed", fam ? "A third or " + M(cap) + ", whichever is less (section 93(1)(d))" : "Standard deduction, up to the pension", -ded],
        ["Taxable if not exempt", "", taxable], ["Tax it would add", rg + " regime, on top of " + M(inc) + ", with cess", tax]],
      notes: notes, next: "<p><b>Next steps</b></p>" + ul(steps),
      share: "Defence pension check, " + TB.year() + ": " + (s === 1 ? "tax-free" : s ? "tax-free once confirmed" : "taxable") + ".",
      csv: [["Check", "Met", "Why"]].concat(best.checks.map(function (c) { return [c[0], c[1] === 1 ? "Yes" : c[1] ? "To confirm" : "No", c[2]]; }), [["Pension", pen, ""], ["Taxable if not exempt", taxable, ""], ["Tax it would add", tax, ""]])
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
