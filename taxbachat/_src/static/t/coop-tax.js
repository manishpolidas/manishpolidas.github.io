/* Co-operative society tax: Income-tax Act, 2025, section 149 (as amended by the Finance Act, 2026) deduction by
   activity; normal rates (Finance Act, 2026, First Schedule, Part I-B, Paragraph B) with surcharge and marginal
   relief, and alternate minimum tax under section 206(2) (15% of total income + Chapter VIII-C deductions other than
   149 + the section 46 excess; only when such a deduction is claimed); against the section 203 option (22%, no
   Chapter VIII deduction but 146 and co-operative dividends up to those passed on, 203(7); 10% surcharge) and the
   section 204 option (15%) for an eligible new manufacturing society. Rates and limits: TB.tax.AMT, TB.tax.COOP,
   TB.tax.L.cess (static/tax.js). */
(function () {
  var T = TB.T, M = T.money, esc = TB.esc;
  var amt = function (x) { return Math.max(0, Math.round(TB.tax.parse(x, {}) || 0)); };
  var pc = function (x) { return String(Math.round(x * 1000) / 10) + "%"; };
  var ul = function (a) { return '<ul class="cq-l">' + a.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>"; };

  function slab(x, s) {
    var t = 0, prev = 0;
    s.forEach(function (b) { if (x > prev) t += (Math.min(x, b[0]) - prev) * b[1]; prev = b[0]; });
    return t;
  }
  function withSur(x, base, sur) {
    if (!(x > 0)) return 0;
    var at = function (y) { var s = 0; sur.forEach(function (l) { if (y > l[0]) s = l[1]; }); return s; };
    var tot = base(x) * (1 + at(x));
    sur.forEach(function (l) { if (l[0] > 0 && x > l[0]) tot = Math.min(tot, base(l[0]) * (1 + at(l[0])) + (x - l[0])); });
    return Math.round(tot * (1 + TB.tax.L.cess));
  }

  function calc(v) {
    var A = TB.tax.AMT, C = TB.tax.COOP;
    var kd = ({ cons: 1, ucons: 1, hous: 1, bank: 1 })[v.kd] ? v.kd : "gen", gti = amt(v.gti);
    if (!gti) return { empty: true, emptySub: "Enter the society's gross total income to see the deduction and the tax each way.", n: { ded149: 0, best: 0 } };
    var a = amt(v.a), b = amt(v.b), c = amt(v.c), di = amt(v.di), dv = amt(v.dv), e = amt(v.e), f = amt(v.f);
    var s146 = amt(v.s146), oth = amt(v.oth), s46 = amt(v.s46), divpaid = amt(v.divpaid), cr = amt(v.cr), m204 = !!v.m204;
    var work = [], notes = [], bank = kd === "bank";

    // Section 149.
    var cLim = kd === "cons" || kd === "ucons" ? C.c149Cons : C.c149Oth;
    var fOk = gti <= C.f149Gti && kd !== "ucons" && kd !== "hous";
    var parts = bank ? [] : [["Clause (a) activities, in full", a], ["Clause (b) supply by a primary society, in full", b],
      ["Clause (c) other activities, up to " + M(cLim), Math.min(c, cLim)], ["Clause (d) interest from other co-operatives", di],
      ["Clause (d) dividends from other co-operatives", dv], ["Clause (e) godown or warehouse rent", e],
      ["Clause (f) interest on securities and house property", fOk ? f : 0]];
    var d149 = 0;
    parts.forEach(function (p) { if (p[1]) { work.push(["Section 149: " + p[0], "", p[1]]); d149 += p[1]; } });
    d149 = Math.min(d149, gti);
    var other = Math.min(s146 + oth, gti - d149), ti = gti - d149 - other;
    work.push(["Section 149 deduction", "", d149], ["Other Chapter VIII deductions", "Section 146 and others", other], ["Total income, normal rates", "", ti]);

    var reg = withSur(ti, function (x) { return slab(x, A.coopSlabs); }, A.coopSur);
    var amtApplies = s146 + oth + s46 > 0, ati = ti + other + s46;
    var amtTax = amtApplies ? withSur(ati, function (x) { return x * A.coop; }, A.coopSur) : 0;
    var normal = Math.max(reg, amtTax), credit = Math.max(0, amtTax - reg), used = 0;
    if (amtTax <= reg && cr) { used = Math.min(cr, reg - amtTax); normal = reg - used; }
    work.push(["Tax at normal rates", "Slab rates, surcharge, cess", reg]);
    if (amtApplies) work.push(["Adjusted total income", "Total income + Chapter VIII-C deductions other than 149 + section 46 excess", ati],
      ["Alternate minimum tax", pc(A.coop) + " with surcharge and cess", amtTax]);
    if (used) work.push(["Less AMT credit used", "", -used]);

    // Section 203: no Chapter VIII deduction but 146 (and 150), co-operative dividends up to those passed on (203(7)).
    var keep = Math.min(dv, divpaid), ti203 = Math.max(0, gti - Math.min(s146, gti) - keep);
    var flat = function (x, r) { return Math.round(x * r * (1 + C.optSur) * (1 + TB.tax.L.cess)); };
    var t203 = flat(ti203, C.opt203), t204 = m204 ? flat(ti203, C.opt204) : null;
    work.push(["Total income under section 203", "Gross total income − section 146" + (keep ? " − co-operative dividends passed on" : ""), ti203],
      ["Tax under section 203", pc(C.opt203) + " + " + pc(C.optSur) + " surcharge + cess", t203]);
    if (m204) work.push(["Tax under section 204", pc(C.opt204) + " + " + pc(C.optSur) + " surcharge + cess", t204]);

    var opts = [["Normal rates" + (amtTax > reg ? " (alternate minimum tax)" : ""), ti, normal, "normal"], ["Section 203 option", ti203, t203, "203"]];
    if (m204) opts.push(["Section 204 option", ti203, t204, "204"]);
    var best = opts.reduce(function (x, o) { return o[2] < x[2] ? o : x; }, opts[0]);
    var rows = opts.map(function (o) { return { cls: o === best ? "hi" : "", cells: [o[0], o[1], o[2], o === best ? "Lowest" : M(o[2] - best[2]) + " more"] }; });

    if (bank) notes.push("A co-operative bank other than a primary agricultural credit society or a primary co-operative agricultural and rural development bank gets no section 149 deduction (section 149(5)).");
    if (c > cLim && !bank) notes.push("Other-activity profit above " + M(cLim) + " is taxed (section 149(2)(c)).");
    if (f && !fOk && !bank) notes.push("Interest on securities and house property income are deducted only when the gross total income is at most " + M(C.f149Gti) + ", and not for a housing, urban consumers', transport or manufacturing-with-power society (section 149(2)(f)).");
    if (dv > divpaid) notes.push("Under section 203, co-operative dividends are allowed only up to the dividend you pass to your members at least a month before the return due date (section 203(7)).");
    if (credit) notes.push("Alternate minimum tax is " + M(credit) + " more than regular tax: that is a credit you can set off in a later year when regular tax is higher, for up to " + A.carryYears + " years.");
    if (best[3] !== "normal") notes.push("The option must be made by the return due date and cannot be withdrawn (section 203(5), (6)); losses and depreciation tied to the deductions given up are lost. Weigh later years too, not just this one.");
    if (m204) notes.push("Section 204 is worked as if all income is from manufacturing; other income is taxed at " + pc(C.opt203) + ".");
    notes.push("The section 138 overlap (section 149(4)) and a federal co-operative's section 150 deduction are left out. Information, not advice.");

    var steps = ["Split the society's profit by activity in its accounts, so each clause of section 149 can be shown.",
      "Compare the options over several years before choosing one: section 203 is for good."];
    if (amtApplies) steps.push("Get the accountant's report on adjusted total income for alternate minimum tax.");

    return {
      n: { ded149: d149, ti: ti, reg: reg, amt: amtTax, normal: normal, credit: credit, ti203: ti203, t203: t203, t204: t204 || 0, best: best[2] },
      verdict: "Lowest tax: <em>" + M(best[2]) + "</em> (" + esc(best[0]) + ")",
      sub: "Section 149 deduction " + M(d149) + "; normal rates " + M(normal) + ", section 203 " + M(t203) + (m204 ? ", section 204 " + M(t204) : "") + ".",
      table: { head: ["Option", "Total income", "Tax", "Against the lowest"], rows: rows },
      rows: [["Section 149 deduction", d149], ["Tax at normal rates", normal], ["Tax under section 203", t203]],
      work: work, notes: notes,
      next: '<div class="nx"><p><b>Next steps</b></p>' + ul(steps) + "</div>",
      share: "Co-operative society tax: lowest " + T.strip(M(best[2])) + " (" + best[0] + ").",
      csv: [["Option", "Total income", "Tax"]].concat(opts.map(function (o) { return [o[0], o[1], o[2]]; }))
    };
  }

  TB.calc["co-operative-society-tax-calculator"] = calc;
  var fm = document.getElementById("tf");
  if (fm && fm.getAttribute("data-tool") === "co-operative-society-tax-calculator") TB.tool({ calc: calc });
})();
