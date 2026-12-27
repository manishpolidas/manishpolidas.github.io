/* UPS retirement payout checker (tools/ups_retirement.py). Income-tax Act, 2025: section 124(11), a payment to a
   Unified Pension Scheme subscriber on retirement is income; Schedule II Sl. No. 15, exempt up to 60% of the
   individual corpus at superannuation, voluntary retirement or non-penal retirement under rule 56(j); Sl. No. 16, the
   lump sum amount exempt; section 124(12), money moved to the pool corpus not received. Lump sum amount: a tenth of
   last basic pay and DA for each completed six months. Tax: TB.tax. */
(function () {
  var T = TB.T, M = T.money, SLUG = "ups-retirement-payout-checker";
  var CAP = 0.6, TENTH = 0.1;   // Schedule II Sl. No. 15; the scheme's lump sum (para 2(vi) of the notification)
  var pos = function (x) { return Math.max(0, +x || 0); };
  var a = function (s, t) { return "<li><a href=\"../" + s + "/\">" + t + "</a></li>"; };
  var HOW = { sup: "Superannuation", vol: "Voluntary retirement", fr: "Retirement under rule 56(j), not a penalty", oth: "Resignation, removal or another exit" };

  function calc(v) {
    var g = v._given || {}, how = HOW[v.how] ? v.how : "sup", ok = how !== "oth";
    var corp = pos(v.corp), wd = pos(v.wd), back = pos(v.back), nd = Math.min(pos(v.nd), corp), emol = pos(v.emol), pay = pos(v.pay);
    var halves = Math.floor((pos(v.yrs) * 12 + pos(v.mon)) / 6 + 1e-9), typed = !!g.upsl || pos(v.upsl) > 0;
    var lump = typed ? pos(v.upsl) : ok ? Math.round(emol * TENTH * halves) : 0;
    var none = { exempt: 0, taxable: 0, tax: 0, lump: 0, pool: 0, payout: 0 };
    if ((wd || back) && !corp) return { empty: true, emptySub: "Enter your individual corpus: the tax-free part of the withdrawal is a share of it.", n: none };
    if (!corp && !lump) return { empty: true, emptySub: "Enter your individual corpus, or your last pay and service, to see what is tax-free.", n: none };

    var got = wd + back, over = got > corp, cap = Math.round(corp * CAP), free = ok ? Math.min(got, cap) : 0;
    var taxable = got - free, low = ok ? (corp ? Math.round(taxable * (1 - nd / corp)) : 0) : Math.max(0, got - cap);
    var exempt = free + lump, pool = ok ? Math.max(0, corp - got) : 0;
    var yr = TB.year(), rg = v.rg === "old" ? "old" : "new", age = pos(v.age) || 60, ti = pos(v.ti), oi = pos(v.oi);
    var tax = taxable ? TB.tax.total(ti + taxable, rg, age, yr) - TB.tax.total(ti, rg, age, yr) : 0;
    var share = corp ? Math.min(1, wd / corp) : 0, payout = Math.round(pay * (1 - share)), lost = pay - payout;
    var ptax = payout && ok ? TB.tax.compute({ regime: rg, year: yr, age: age, salary: payout * 12, other: oi }).total : 0;

    var work = [["How you are leaving", HOW[how], ""]], notes = [];
    if (lump) work.push(["Lump sum amount", typed ? "As typed from your payment order" : M(emol) + " × 10% × " + halves + " completed half-years", lump],
      ["Lump sum tax-free", "In full (Schedule II, Sl. No. 16)", lump]);
    if (corp) {
      work.push(["Individual corpus", "", corp], ["Withdrawn", "", wd]);
      if (back) work.push(["Extra corpus paid back to you", "Counted with the withdrawal", back]);
      work.push(["Tax-free limit", ok ? "60% of the individual corpus (Sl. No. 15)" : "Sl. No. 15 does not list this kind of exit", ok ? cap : 0],
        ["Corpus money tax-free", "", free], ["Corpus money taxed", "Section 124(11)", taxable]);
      if (ok) work.push(["Moved to the pool corpus", "Not counted as received (section 124(12))", pool]);
    }
    if (taxable) work.push(["Extra tax this year", (rg === "new" ? "New" : "Old") + " regime, on " + M(ti) + " + " + M(taxable) + ", with surcharge and cess", tax]);
    if (pay && ok) {
      work.push(["Monthly payout before any withdrawal", "As typed", pay]);
      if (wd) work.push(["Monthly payout after it", "Cut by " + (Math.round(share * 1000) / 10) + "%, the share of the corpus withdrawn", payout]);
      work.push(["Tax on a full year's payout", M(payout * 12) + " as pension" + (oi ? " with " + M(oi) + " other income" : "") + ", after the standard deduction", ptax]);
    }

    if (ok) notes.push(taxable ? "Corpus money above 60% of the individual corpus is outside the exemption." : got ? "What you take from the corpus is within 60% of it, so none of it is taxed." : "Nothing is withdrawn from the corpus, so it stays behind your monthly payout.");
    else notes.push("The exemption for a corpus withdrawal names superannuation, voluntary retirement and non-penal retirement under rule 56(j) only, so this page counts all of it as taxed. If your office closes the account as an ordinary NPS exit instead, up to 60% of the total may be exempt and about " + M(low) + " taxed. Ask your pay office which applies.");
    if (over) notes.push("The money taken is more than the corpus; check the figures.");
    if (ok && corp && got < cap) notes.push("You could take " + M(cap - got) + " more from the corpus tax-free, but the monthly payout would fall with it.");
    if (ok && taxable && nd) notes.push("Section 124(11) taxes amounts for which a deduction was allowed, with their growth. If the part that never got one is left out in proportion, the taxed amount would be about " + M(low) + ". The Act does not say how to split it; keep your old returns and ask your adviser.");
    if (back) notes.push("The Act does not name corpus money paid back above the scheme's benchmark. This page adds it to the withdrawal for the 60% test.");
    if (pay && wd && lost && ok) notes.push("The withdrawal equals about " + (Math.round(wd / (lost * 12) * 10) / 10) + " years of the payout given up, before tax and dearness relief.");
    if (!typed && lump && how === "vol") notes.push("The lump sum is worked out from the pay and service you typed. For voluntary retirement, check the scheme's minimum service and when the payout starts.");
    if (!ok && lump) notes.push("Sl. No. 16 exempts only the lump sum amount paid under para 2(vi) of the scheme's notification. Check your order says so.");
    if (!ok && !typed && emol) notes.push("No lump sum amount is worked out for this kind of exit. Type it if your payment order shows one.");
    notes.push("Gratuity and leave encashment are separate from these payments and have their own rules.");

    var nx = [];
    if (!ok) nx.push(a("pension-scheme-exit-tax-checker", "Closed as an ordinary NPS exit? Check that rule"));
    nx.push(a("gratuity-calculator", "The tax-free part of your gratuity"), a("leave-encashment-calculator", "Leave encashment at retirement"));
    if (taxable) nx.push(a("advance-tax-calculator", "Extra tax to pay? Your advance tax dates"));
    return {
      verdict: taxable ? "Taxed: <em>" + M(taxable) + "</em>, tax-free: " + M(exempt) : exempt ? "All <em>" + M(exempt) + "</em> is tax-free" : "Nothing taken out, <em>nothing taxed</em>",
      sub: (lump ? "Lump sum amount " + M(lump) + (corp ? ", corpus money " + M(got) : "") + ". " : corp ? "Corpus money " + M(got) + ". " : "") +
        (taxable ? "About " + M(tax) + " extra tax for " + yr + "." : "No tax on the money paid at retirement.") + (pay && ok ? " Monthly payout " + M(payout) + ", taxed as pension." : ""),
      rows: [["Tax-free", exempt], ["Taxed", taxable], ["Extra tax", tax]].concat(pay && ok ? [["Monthly payout", payout]] : []),
      work: work, notes: notes,
      next: "<div class=\"nx\"><p><b>Next steps</b></p><ul>" + nx.join("") + "</ul></div>",
      n: { exempt: exempt, taxable: taxable, tax: tax, lump: lump, pool: pool, payout: payout, low: low, ptax: ptax, halves: halves },
      text: "UPS retirement, " + yr + ": tax-free " + M(exempt) + ", taxed " + M(taxable) + ", extra tax " + M(tax) + ".",
      csv: [["Item", "Amount"], ["Lump sum amount", lump], ["Corpus money", got], ["Tax-free", exempt], ["Taxed", taxable], ["Extra tax", tax], ["Moved to pool corpus", pool], ["Monthly payout", payout]]
    };
  }
  TB.calc[SLUG] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === SLUG) TB.tool({ calc: calc });
})();
