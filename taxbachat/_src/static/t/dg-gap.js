/* Tax gap score: 0 to 100 from eleven answers, the rupees you may be leaving on the table (an estimate), and what to do.
   Tax comes from TB.tax; this file only decides which of your answers count and by how much. */
(function () {
  var T = TB.T, L = TB.tax.L, DATA = T.data(), RUB = DATA.rub, OLD = DATA.old;
  var KEYS = ["band", "regime", "rent", "loan", "d80", "d80p", "nps", "c80", "f16", "adv"];
  var MEAL = 52800;                                  // ₹200 a meal, 22 working days a month, 12 months
  var base = function (slug) { return TB.base + slug + "/"; };
  var link = function (slug, text) { return '<a href="' + base(slug) + '">' + text + "</a>"; };

  // What to do for each check, and where to read more.
  var ACT = {
    regime: ["Check which regime costs you less", link("choose-the-cheaper-regime", "Choosing the cheaper regime") + " and the " + link("regime-breakeven-finder", "regime breakeven finder")],
    rent: ["Give HR your rent receipts", "Part of your HRA can be tax-free: " + link("hra-exemption", "HRA exemption") + ", " + link("hra-calculator", "HRA calculator")],
    loan: ["Claim your home-loan interest", "Up to " + T.lakh(L.home24b) + " comes off in the old regime: " + link("home-loan-interest-24b", "home-loan interest") + ", " + link("home-loan-tax-calculator", "home loan calculator")],
    d80: ["Buy or claim health cover for your family", link("health-insurance-80d", "Health insurance, 80D") + ", " + link("health-insurance-80d-calculator", "80D calculator")],
    d80p: ["Pay a health premium for your parents", link("parents-health-insurance-80d", "Parents’ health insurance, 80D")],
    nps: ["Put " + T.money(L.nps1b) + " into your own NPS", link("nps-extra-50000", "The extra ₹50,000 for NPS") + ", " + link("nps-calculator", "NPS calculator")],
    c80: ["Use the full " + T.lakh(L.c80) + " under 80C", link("section-80c", "Section 80C") + ", " + link("elss-calculator", "ELSS calculator")],
    meal: ["Ask HR for a meal card", link("meal-vouchers", "Meal vouchers up to ₹200 a meal")],
    enps: ["Ask HR to pay part of your pay into NPS", link("employer-nps-contribution", "Employer NPS") + ", " + link("employer-nps-calculator", "employer NPS calculator")],
    lta: ["Claim your leave travel allowance", link("leave-travel-allowance", "Leave travel allowance")],
    f16: ["Check Form 130 against your AIS", link("check-ais-and-form-26as", "Check the AIS and Form 26AS") + ", " + link("form-16-reader", "Form 16 reader")],
    adv: ["Pay advance tax on your other income", link("advance-tax", "Advance tax") + ", " + link("advance-tax-calculator", "advance tax calculator")]
  };

  var wordFor = function (s) {
    return s >= 85 ? "Little left to find" : s >= 65 ? "A few gaps" : s >= 40 ? "Real gaps" : "Big gaps";
  };

  function calc(v) {
    var left = KEYS.filter(function (k) { return !v[k]; });
    if (left.length) return { empty: true, emptySub: "Pick an answer to " + left.length + (left.length === 1 ? " more question" : " more questions") + " to see your score." };
    var S = +v.band, basic = S * 0.5;
    var enpsN = Math.round(basic * L.enpsNew), enpsO = Math.round(basic * L.enpsOld);
    var both = function (oldOnly, shared) {
      return TB.tax.both({ salary: S, age: 0, dedOld: oldOnly + shared.o, dedNew: shared.n });
    };
    // What you claim now (round figures for each answer), and what you could claim.
    var cur = {
      old: (v.c80 === "full" ? L.c80 : v.c80 === "part" ? L.c80 / 2 : 0) + (v.nps === "yes" ? L.nps1b : 0) +
        (v.d80 === "full" ? L.d80 : v.d80 === "small" ? 10000 : 0) + (v.d80p === "paid" ? L.d80 : 0) +
        (v.loan === "claimed" ? 100000 : 0) + (v.rent === "claimed" ? Math.round(S * 0.1) : 0),
      sh: { o: (v.meal ? MEAL : 0) + (v.enps ? enpsO : 0), n: (v.meal ? MEAL : 0) + (v.enps ? enpsN : 0) }
    };
    var pot = {
      old: L.c80 + L.nps1b + L.d80 + (v.d80p === "na" ? 0 : L.d80) + (v.loan === "none" ? 0 : 100000) + (v.rent === "none" ? 0 : Math.round(S * 0.1)),
      sh: { o: MEAL + enpsO, n: MEAL + enpsN }
    };
    // The most the old regime could ever deduct for you (80D: a senior parent's limit on top of yours): could it beat the new regime at all?
    var top = both(Math.round(S * 0.25) + L.home24b + L.c80 + L.nps1b + L.d80 + L.d80Senior, { o: MEAL + enpsO, n: MEAL + enpsN });
    var oldCan = top.old.total < top.new.total;
    var free = both(0, { o: 0, n: 0 }).new.total === 0;
    var now = both(cur.old, cur.sh), best = both(pot.old, pot.sh);
    var chosen = v.regime === "old" ? "old" : "new";
    var paying = now[chosen].total;
    var cheaper = Math.min(now.old.total, now.new.total);

    var items = [], score = 0;
    var add = function (id, pts, note) {
      var max = RUB[id][1], na = false;
      if (free && id !== "regime" && id !== "f16" && id !== "adv") { pts = max; na = true; note = "Not counted: your tax is nil in the new regime at this pay, so this changes nothing."; }
      if (!na && OLD.indexOf(id) >= 0 && !oldCan) { pts = max; na = true; note = "Not counted: the old regime can’t beat the new one for you, even with every deduction."; }
      items.push({ id: id, label: RUB[id][0], pts: pts, max: max, note: note, na: na });
      score += pts;
    };
    var inr = T.money;
    // regime
    if (v.regime === "unsure") add("regime", 5, "You aren’t sure which regime is in use: ask HR. The default is the new regime.");
    else if (paying - cheaper <= 1000) add("regime", 15, "The " + chosen + " regime is the cheaper one for what you claim now.");
    else add("regime", 0, "The " + (chosen === "old" ? "new" : "old") + " regime would cost you about " + inr(paying - cheaper) + " less on what you claim now.");
    add("rent", v.rent === "notclaimed" ? 0 : 10, v.rent === "none" ? "No rent, nothing to claim." : v.rent === "claimed" ? "Rent receipts with HR." : "You pay rent but haven’t declared it.");
    add("loan", v.loan === "notclaimed" ? 0 : 10, v.loan === "none" ? "No loan, nothing to claim." : v.loan === "claimed" ? "You claim the interest." : "You have a loan and don’t claim the interest.");
    add("d80", { full: 10, small: 5, none: 0 }[v.d80], { full: "Premium of " + inr(L.d80) + " or more.", small: "Cover under " + inr(L.d80) + " a year.", none: "No cover you claim." }[v.d80]);
    add("d80p", v.d80p === "none" ? 0 : 5, { paid: "You pay it.", na: "Doesn’t apply to you.", none: "Your parents’ cover isn’t claimed." }[v.d80p]);
    add("nps", { yes: 10, unsure: 3, no: 0 }[v.nps], { yes: inr(L.nps1b) + " in your own NPS.", unsure: "Not sure: check your NPS statement.", no: "Nothing in your own NPS." }[v.nps]);
    add("c80", { full: 10, part: 5, none: 0 }[v.c80], { full: "The full " + T.lakh(L.c80) + ".", part: "Part of the limit.", none: "None, or unknown." }[v.c80]);
    add("meal", v.meal ? 3 : 0, v.meal ? "You use a meal card." : "No meal card yet.");
    add("enps", v.enps ? 4 : 0, v.enps ? "Your employer pays into your NPS." : "No employer NPS yet.");
    add("lta", v.lta ? 3 : 0, v.lta ? "You claim LTA." : "LTA not claimed.");
    add("f16", v.f16 === "yes" ? 10 : 0, v.f16 === "yes" ? "You check them each year." : "Mismatches lead to notices and lost refunds.");
    add("adv", v.adv === "notpaying" ? 0 : 10, { noother: "No other income.", paying: "You pay when due.", notpaying: "Interest under sections 234B and 234C can follow." }[v.adv]);

    // The gap counts a switch of regime too: an old-regime user whose tax is nil (or lower) in the new regime has that to gain.
    var gap = Math.max(0, Math.round((paying - Math.min(best.old.total, best.new.total)) / 100) * 100);
    // A big gap should never sit beside a high score: hold the score down by the size of the gap.
    var cap = gap >= 100000 ? 60 : gap >= 50000 ? 70 : gap >= 10000 ? 79 : gap > 0 ? 84 : 100, held = 0;
    if (score > cap) { held = score - cap; score = cap; }
    var word = wordFor(score);
    var missed = items.filter(function (x) { return !x.na && x.pts < x.max; }).sort(function (a, b) { return (b.max - b.pts) - (a.max - a.pts); });
    var plan = missed.length ? '<h3 class="dg-h">Your action plan</h3><ol class="dg-plan">' + missed.map(function (x) {
      return "<li><b>" + ACT[x.id][0] + "</b> (" + (x.max - x.pts) + " points). " + ACT[x.id][1] + "</li>";
    }).join("") + "</ol>" : '<p><b>Nothing to fix.</b> Every check scored full marks.</p>';
    var card = TB.dg.gapCard(score, word);
    var rows = items.map(function (x) {
      return { cls: x.na ? "mu" : "", cells: [x.label + ". " + x.note, String(x.pts), String(x.max)] };
    });
    if (held) rows.push({ cls: "", cells: ["Held down because the estimated gap below is large (" + T.money(gap) + " a year)", "−" + held, "0"] });

    return {
      verdict: "Your tax gap score: <em>" + score + " out of 100</em>",
      sub: word + ". " + (gap ? "You may be leaving about <b>" + T.money(gap) + "</b> a year on the table (an estimate)." : "On these answers, the estimate of tax left on the table is ₹0."),
      table: { head: ["What we checked, and why", "Points", "Out of"], rows: rows, foot: ["Your score", String(score), "100"] },
      html: plan + TB.dg.cardHtml(),
      notes: ["The rupee figure is an estimate from round figures, not a promise. It is the tax you pay now less the tax in the cheaper regime if you claimed what you left out. It assumes " +
        T.money(MEAL) + " of meal vouchers, employer NPS at 14% (new) or 10% (old) of basic pay with basic at half of pay, 80C " + T.lakh(L.c80) + ", own NPS " + T.money(L.nps1b) + ", 80D " + T.money(L.d80) + " for you and for your parents, home-loan interest of ₹1 lakh and HRA of 10% of pay where they apply."],
      n: { score: score, gap: gap, free: free ? 1 : 0, oldCan: oldCan ? 1 : 0, regime: items[0].pts, rent: items[1].pts, loan: items[2].pts, d80: items[3].pts, d80p: items[4].pts, nps: items[5].pts, c80: items[6].pts, meal: items[7].pts, enps: items[8].pts, lta: items[9].pts, f16: items[10].pts, adv: items[11].pts },
      card: card,
      text: "My tax gap score: " + score + " out of 100 (" + word + "). Worked out on TaxBachat, free and private.",
      share: card.text + ". Check yours:"
    };
  }

  TB.tool({ calc: calc, init: TB.dg.wire });
})();
