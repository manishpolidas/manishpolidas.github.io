/* Foreign retirement account relief (tools/foreign_retirement.py). Section 158 of the Income-tax Act, 2025 (old 89A)
   and rule 74 of the Income-tax Rules, 2026: a resident who opened a retirement account in a notified country while
   non-resident in India and resident there can opt (Form 40) to be taxed on its growth in the year it is taxed on
   withdrawal there. The tax deferred is the extra tax on the year's growth on top of other income (TB.tax.compute).
   The notified list is not in the Act or Rules: the US, UK and Canada as the site's notes say, hedged. */
(function () {
  var T = TB.T, M = T.money, SLUG = "foreign-retirement-account-relief";
  var NAME = { us: "the US", uk: "the UK", ca: "Canada", other: "that country" };

  function calc(v) {
    var acc = v.acc || 0;
    if (!(acc > 0)) return { empty: true, emptySub: "Enter the growth in the account this year to see the tax." };
    var st = v.st === "rnor" || v.st === "nr" ? v.st : "ror", reg = v.reg === "old" ? "old" : "new", c = NAME[v.ctry] ? v.ctry : "us";
    var o = { regime: reg, resident: true, other: v.oinc || 0 };
    var extra = st === "ror" ? TB.tax.compute(Object.assign({}, o, { other: (v.oinc || 0) + acc })).total - TB.tax.compute(o).total : 0;
    var known = c !== "other", ok = known && !!v.opened && !!v.wtax;
    var r = { n: { extra: extra, ok: ok ? 1 : 0, rate: acc ? Math.round(extra / acc * 1000) / 10 : 0 } };

    if (st !== "ror") {
      r.verdict = "No Indian tax on this growth this year";
      r.sub = (st === "nr" ? "As a non-resident" : "While you are RNOR") + ", India doesn't tax income that arises abroad. Rule 74 also keeps these years out if you choose the option later.";
    } else if (ok) {
      r.verdict = "You can defer <em>" + M(extra) + "</em> this year";
      r.sub = "Without the option, the growth adds " + M(extra) + " to your Indian tax this year. With it, the growth is taxed in the year you withdraw.";
    } else {
      r.verdict = "Indian tax on the growth: <em>" + M(extra) + "</em> this year";
      r.sub = !v.opened ? "The relief needs an account opened while you were non-resident in India and resident in " + NAME[c] + "."
        : !v.wtax ? "The relief is for accounts taxed there on withdrawal, not as they grow."
        : "The relief covers only notified countries. Check whether " + NAME[c] + " has been notified before you rely on it.";
    }
    r.rows = [["Growth this tax year", acc], ["Status", st === "ror" ? "Resident (ordinarily)" : st === "rnor" ? "RNOR" : "Non-resident"],
      ["Extra Indian tax on it this year", extra], ["Can use section 158", ok ? "Likely: check the notified list" : "No"]];
    var h = "";
    if (st === "ror" && ok) h += "<p>Choose it in <b>Form 40</b> by the due date of your return for the first year you need it. It then covers all your accounts of this kind and every later year, and you can't withdraw it.</p>" +
      "<p>Weigh it: deferring means Indian tax at your rates in the withdrawal year, when the other country also taxes it and the foreign tax credit can match the two. Paying now means Indian tax every year with no foreign tax to credit against it.</p>";
    if (known) h += "<p>This site's notes list " + NAME[c] + " as notified; the notification is not in the Act or Rules text, so check the current list.</p>";
    r.html = h;
    r.work = [["Tax on other income", "Slab rates, " + reg + " regime", TB.tax.compute(o).total],
      ["Tax with the growth added", "The same, with " + M(acc) + " more income", TB.tax.compute(o).total + extra],
      ["Extra tax", st === "ror" ? "What the option defers" : "None while non-resident or RNOR", extra]];
    var nx = ["See your status year by year on the <a href=\"" + TB.base + "returning-nri-planner/\">returning NRI planner</a>."];
    if (st === "rnor") nx.push("Find out when you become an ordinary resident on the <a href=\"" + TB.base + "rnor-calculator/\">RNOR calculator</a>.");
    nx.push("When you withdraw, work out the credit on the <a href=\"" + TB.base + "foreign-tax-credit-calculator/\">foreign tax credit calculator</a>.");
    r.next = "<div class=\"nx\"><p><b>Next steps</b></p><ul class=\"fr-n\">" + nx.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul></div>";
    r.notes = ["Information, not advice. Section 158 of the Income-tax Act, 2025 and rule 74 of the Income-tax Rules, 2026. No tax treaty applied."];
    r.share = "I checked the Indian tax on my foreign retirement account.";
    r.csv = [["Item", "Amount"]].concat(r.rows);
    return r;
  }

  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
