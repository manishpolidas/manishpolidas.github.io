/* Serious illness prescription checker: section 128 of the Income-tax Act, 2025 (old 80DDB) and rule 62 of the
   Income-tax Rules, 2026. Is the illness listed, can this specialist prescribe, and what is left after insurance and
   the employer. Section 128(3) takes the money received off the deduction, that is after the limit. Lists and limits
   from tools/illness_rx.py through TB.T.data(); tax saved from TB.care.save. */
(function () {
  var T = TB.T, M = T.money, D = T.data(), R = Math.round, SLUG = "serious-illness-prescription-checker";
  var amt = function (x) { return Math.max(0, R(TB.tax.parse(x, {}) || 0)); };
  var by = function (a, k) { return a.filter(function (x) { return x.k === k; })[0]; };
  var ul = function (a) { return '<ul class="rx-l"><li>' + a.join("</li><li>") + "</li></ul>"; };

  function calc(v) {
    var ill = by(D.ills, v.ill);
    if (v.ill !== "other" && !ill) return { empty: true, emptySub: "Choose the illness to see who must write the prescription.", n: { ded: 0, valid: 0, could: 0, saved: 0 } };
    if (!ill) return {
      n: { ded: 0, valid: 0, could: 0, saved: 0, listed: 0 },
      verdict: "Not a listed illness: <em>no deduction here</em>",
      sub: "Section 128 (old 80DDB) covers only the illnesses in rule 62, whoever writes the prescription.",
      notes: ["If the patient is 60 or older and has no health insurance, the bills may count under section 126 (old 80D) instead. Use the health deduction proof checker.",
        "Information, not advice. If you are unsure how the illness is described, ask the specialist."],
      next: "<p><b>Next steps</b></p>" + ul(["Ask the doctor whether the diagnosis falls under an illness on the list below.", "Keep the bills: another deduction may use them."])
    };

    var sp = amt(v.spend), ins = amt(v.ins), emp = amt(v.emp), age = +v.page || 0, pct = +v.pct || 0, got = ins + emp;
    var govt = v.hosp === "govt", neuro = ill.g === "neuro", need = D.groups[ill.g], deg = v.deg || "none";
    var bad = [], checks = [], ask = [];
    var who = need.who + (govt ? ", or a full-time specialist at the government hospital with a post-graduate degree in general or internal medicine" : "");

    // 1. the patient and the claimant
    var resOk = String(v.res) !== "0", relOk = v.rel === "me" || (v.rel !== "oth" && String(v.dep) !== "0");
    checks.push(["You are resident in India", resOk, resOk ? "Section 128(1)" : "Section 128 is only for residents"]);
    checks.push(["The patient is you or your dependant", relOk, relOk ? "Section 128(1)(a)" : v.rel === "oth" ? "Only your spouse, children, parents, brothers and sisters can be dependants" : "The relative must depend wholly or mainly on you (section 127(9)(b))"]);
    // 2. the illness
    checks.push(["The illness is listed", true, "Rule 62(1), serial " + need.sl]);
    if (neuro) {
      var pOk = pct >= D.pct;
      checks.push(["Disability certified at " + D.pct + "% or more", pOk, pOk ? "Certified at " + pct + "%" : pct ? "Certified at " + pct + "%, below the rule's level" : "Enter the certified level; the rule needs it for neurological illnesses"]);
    }
    // 3. the specialist
    var dOk = false, dWhy;
    if (deg === "none") dWhy = "No prescription yet";
    else if (need.deg.indexOf(deg) >= 0) { dOk = true; dWhy = "On the list for this illness (rule 62(1))"; }
    else if (deg === "eq") { dOk = true; dWhy = "An equal degree counts if it is recognised (rule 62(2))"; ask.push("Ask the specialist to confirm that the degree is recognised as equal to the one in the rule. The rule still names the Medical Council of India."); }
    else if (govt && deg === "med") {
      if (v.full) { dOk = true; dWhy = "Full-time at a government hospital (rule 62(3))"; }
      else dWhy = "At a government hospital this degree works only for a full-time specialist (rule 62(3))";
    }
    else dWhy = "This degree is not on the list for this illness" + (deg === "med" ? " outside a government hospital" : "");
    checks.push(["The right specialist wrote the prescription", dOk, dWhy]);
    checks.forEach(function (c) { if (!c[1]) bad.push(c[0]); });

    // 4. the money: the lower of paid and the limit, less what came back (section 128(1), (3), (4))
    var senior = age >= 60, lim = senior ? D.rule.senior : D.rule.lim, base = Math.min(sp, lim), could = Math.max(0, base - got);
    var other = Math.min(lim, Math.max(0, sp - got)), docOnly = bad.length === 1 && !dOk;
    var valid = !bad.length, ded = valid ? could : 0, use = valid || docOnly ? could : 0;
    var inc = amt(v.inc), tax = inc && use ? TB.care.save(inc, Math.min(use, inc), +v.age || 0) : null;

    var work = [["Paid for the treatment this year", "", sp], ["Limit", senior ? "Patient is 60 or older (section 128(4))" : "Patient under 60" + (age ? "" : ", as no age is entered") + " (section 128(1))", lim],
      ["The lower of the two", "", base], ["Less: insurance", "Section 128(3)", -ins], ["Less: employer", "Section 128(3)", -emp], ["Deduction the money supports", "Not below zero", could]];
    if (!valid) work.push(["Allowed as things stand", "Not met: " + bad.join("; "), ded]);
    if (tax) work.push(["Tax without it", "Old regime on " + M(inc), tax.before], ["Tax with it", "", tax.after], ["Tax saved", "", tax.saved]);

    var notes = [];
    if (sp && !age) notes.push("Enter the patient's age: the limit is higher from 60.");
    if (senior) notes.push("The higher limit is for a senior citizen: 60 or older at any time in the tax year and resident in India.");
    if (got && other !== could) notes.push("Section 128(3) reduces the deduction itself, so the money you got back comes off after the limit. If it came off the bills first, the figure would be " + M(other) + ", which is how our disability and serious illness calculator works it out. This page uses the lower figure; ask a tax adviser before claiming the higher one.");
    notes.push("Enter insurance or employer money still to come as well. The Act does not say what happens if it arrives in a later year.");
    notes.push("Do not count the same bill here and under section 126 (old 80D).");
    notes.push("Old regime only. Information, not advice.");

    var verdict, sub, money = sp ? M(could) : "";
    if (valid) {
      verdict = sp ? "Prescription fits. Deduction: <em>" + M(ded) + "</em>" : "The prescription fits the rule";
      sub = !sp ? "Enter what you paid to see the deduction." : !could ? "Insurance or your employer paid back as much as the limit allows, so nothing is left to claim." : tax ? "It saves about " + M(tax.saved) + " in the old regime." : "Enter your income to see the tax it saves in the old regime.";
    } else if (docOnly) {
      verdict = deg === "none" ? "Get the prescription from: <em>" + need.short + "</em>" : "This prescription does not fit. See: <em>" + need.short + "</em>";
      sub = sp ? "With the right prescription, the deduction would be " + money + (tax ? ", saving about " + M(tax.saved) + " in the old regime." : ".") : "Enter what you paid to see what the deduction could be.";
    } else {
      verdict = "Not allowed as things stand: <em>" + M(0) + "</em>";
      sub = "Not met: " + bad.join("; ") + ".";
    }

    var form = [["Name of the patient", ""], ["Age of the patient", age ? String(age) : ""], ["Description of disease or ailment", ill.t + (neuro && pct ? ", disability certified at " + pct + "%" : "")],
      ["Certified by: signature of the specialist", ""], ["Name of the specialist", ""], ["Qualification", "Needed: " + need.short + (govt ? ", or as rule 62(3) allows" : "")], ["Address", ""], ["Registration number", ""],
      ["Name and address of the hospital", govt ? "Needed: a government hospital" : "Only for a government hospital"]];
    var html = "<h3>Who can write it</h3><p>" + who + ". A degree recognised as equal also counts.</p>" +
      T.table({ head: ["Check", "Met?", "Why"], rows: checks.map(function (c) { return { cls: c[1] ? "" : "hi", cells: [c[0], c[1] ? "Yes" : "No", c[2]] }; }) }) +
      "<h3>What the prescription must show</h3><p>Print this list and take it to the specialist.</p>" +
      T.table({ cls: "rx-f", head: ["Field in rule 62(4)", "To fill in"], rows: form });
    var steps = [];
    if (!dOk) steps.push("Get a prescription from " + need.who.charAt(0).toLowerCase() + need.who.slice(1) + ".");
    if (neuro && pct < D.pct) steps.push("Ask for a certificate of the disability level.");
    steps = steps.concat(ask, ["Check every field in the list is on the prescription.", "Keep the bills, payment records and any claim settlement letter."]);

    return {
      n: { ded: ded, could: could, valid: valid ? 1 : 0, saved: valid && tax ? tax.saved : 0, lim: lim, other: other, listed: 1 },
      verdict: verdict, sub: sub,
      rows: sp ? [["Paid", sp], ["Insurance and employer", got], [valid ? "Deduction" : "Deduction if every check is met", could]] : null,
      html: html, work: sp ? work : [], notes: notes,
      next: "<p><b>Next steps</b></p>" + ul(steps),
      share: "Serious illness deduction check (section 128, old 80DDB): " + (valid ? "prescription fits" : "not met yet") + (sp ? ", " + T.strip(M(ded)) + " allowed." : "."),
      csv: [["Check", "Met", "Why"]].concat(checks.map(function (c) { return [c[0], c[1] ? "Yes" : "No", c[2]]; }), [["Paid", sp, ""], ["Limit", lim, ""], ["Insurance", ins, ""], ["Employer", emp, ""], ["Allowed", ded, ""]], form.map(function (r) { return [r[0], r[1], ""]; }))
    };
  }

  TB.calc[SLUG] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === SLUG) TB.tool({ calc: calc });
})();
