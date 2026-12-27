/* Commuted pension calculator (tools/commuted_pension.py). Income-tax Act, 2025, section 19(1) Table (Gazette pages
   41 to 43): Sl. No. 7, Government and similar: entire amount; Sl. No. 8, any other employer: the commuted value of
   one-third of the pension where gratuity was received, else one-half; Sl. No. 9, an insurer's fund in Schedule VII
   Sl. No. 3: entire amount. The full pension's commuted value is taken as lump / share commuted. Tax by
   TB.tax.compute on the income typed (already after the standard deduction), with and without the taxable part. */
(function () {
  var T = TB.T, M = T.money, SLUG = "commuted-pension-calculator";
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  var WHO = { govt: "Government or similar (Sl. No. 7)", other: "Any other employer (Sl. No. 8)", fund: "An insurer's pension fund (Sl. No. 9)" };

  function calc(v) {
    var who = WHO[v.who] ? v.who : "govt", lump = +v.lump > 0 ? +v.lump : 0, pct = v.pct > 0 ? Math.min(100, +v.pct) : 0;
    if (!lump) return { empty: true, emptySub: "Enter the lump sum you received for commuting.", n: { exempt: 0, taxable: 0, tax: 0 } };
    if (who === "other" && !pct) return { empty: true, emptySub: "Enter the share of the pension you commuted, in %.", n: { exempt: 0, taxable: 0, tax: 0 } };
    var grat = v.grat !== "no", full = 0, frac = 0, cap = lump;
    if (who === "other") {
      full = Math.round(lump * 100 / pct);
      frac = grat ? 1 / 3 : 1 / 2;
      cap = Math.round(full * frac);
    }
    var exempt = Math.min(lump, cap), taxable = lump - exempt;
    var yr = TB.year(), rg = v.rg === "old" ? "old" : "new", age = +v.age > 0 ? +v.age : 60, inc = +v.inc > 0 ? +v.inc : 0;
    var base = { regime: rg, year: yr, age: age, std: 0 };
    var t0 = TB.tax.compute(Object.assign({}, base, { other: inc }));
    var t1 = TB.tax.compute(Object.assign({}, base, { other: inc + taxable }));
    var tax = t1.total - t0.total;

    var work = [["Who pays", WHO[who], ""], ["Lump sum", "Received in " + yr, lump]];
    if (who === "other") {
      work.push(["Full pension's commuted value", M(lump) + " ÷ " + pct + "%", full],
        ["Tax-free limit", (grat ? "One third (gratuity received), Sl. No. 8(a)" : "One half (no gratuity), Sl. No. 8(b)"), cap]);
    } else work.push(["Tax-free limit", "Entire amount, " + (who === "govt" ? "Sl. No. 7" : "Sl. No. 9"), lump]);
    work.push(["Tax-free part", "Section 19(1), both regimes", exempt], ["Taxable part", "Salary, section 16(b)", taxable],
      ["Tax on your income without it", rg + " regime, with cess", t0.total], ["Tax with it", "", t1.total],
      ["Tax the lump sum adds", "", tax]);

    var notes = [];
    if (who === "other" && taxable) notes.push("Commuting up to " + (grat ? "a third" : "a half") + " of the pension would have been all tax-free; you commuted " + pct + "%.");
    if (who === "fund") notes.push("Sl. No. 9 needs a fund set up by LIC on or after 1 August 1996, or by another insurer, under a pension scheme approved by the insurance regulator (Schedule VII Sl. No. 3). Check with the insurer.");
    if (who === "govt") notes.push("Sl. No. 7 covers the Civil Pensions (Commutation) Rules and similar schemes for Union, State, defence and all-India services, local authorities and corporations set up by a Central, State or Provincial Act.");
    notes.push("The monthly pension left after commuting is taxed as salary each year.");
    if (taxable) notes.push("Your employer or bank may deduct tax on the taxable part with the pension (section 392). Check Form 130 and your Annual Information Statement.");

    var nx = [];
    if (taxable) nx.push(["retirement-lumpsum-relief-calculator", "Relief on the taxable part under section 157, with Form 39"]);
    nx.push(["superannuation-payout-checker", "Money from a superannuation fund too? Check if it is taxed"]);
    if (who === "other" && grat) nx.push(["gratuity-calculator", "The tax-free part of your gratuity"]);
    return {
      verdict: taxable ? "Taxable: <em>" + M(taxable) + "</em> of " + M(lump) : "All <em>" + M(lump) + "</em> is tax-free",
      sub: taxable ? "Tax-free " + M(exempt) + ". The taxable part adds about " + M(tax) + " to your tax for " + yr + " in the " + rg + " regime."
        : "Section 19(1) Table " + (who === "other" ? "Sl. No. 8" : who === "govt" ? "Sl. No. 7" : "Sl. No. 9") + ", in both regimes.",
      rows: [["Lump sum", lump], ["Tax-free", exempt], ["Taxable", taxable], ["Extra tax", tax]],
      work: work, notes: notes,
      next: "<div class=\"nx\"><p><b>Next steps</b></p><ul>" + nx.map(function (x) { return "<li>" + a(x[0], x[1]) + "</li>"; }).join("") + "</ul></div>",
      n: { exempt: exempt, taxable: taxable, tax: tax, full: full, cap: cap },
      text: "Commuted pension, " + yr + ": lump sum " + M(lump) + ", tax-free " + M(exempt) + ", taxable " + M(taxable) + ", extra tax " + M(tax) + ".",
      csv: [["Item", "Amount"], ["Lump sum", lump], ["Tax-free", exempt], ["Taxable", taxable], ["Extra tax", tax]]
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
