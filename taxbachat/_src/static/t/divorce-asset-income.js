/* Income from assets moved between spouses around a separation or divorce (tools/divorce_asset_income.py). Income-tax
   Act, 2025, section 99(1)(a)(ii) (Gazette page 143): income "to the spouse" from assets transferred otherwise than for
   adequate consideration "or in connection with an agreement to live apart" is the giver's. Section 25(a) (page 48)
   does the same for a house. After the divorce the receiver is no longer the spouse (a reading: the Act has no words on
   it), so the year is split at the divorce date. Tax by TB.tax.compute, with and without the income. */
(function () {
  var T = TB.T, M = T.money, SLUG = "divorce-separation-asset-income-checker";
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  function pos(x) { return +x > 0 ? +x : 0; }
  // Day number of a YYYY-MM-DD date, or null.
  function day(s) {
    var m = /^(\d{4})-(\d\d)-(\d\d)$/.exec(s || "");
    if (!m) return null;
    var d = new Date(Date.UTC(+m[1], m[2] - 1, +m[3]));
    return d.getUTCMonth() === m[2] - 1 && d.getUTCDate() === +m[3] ? Math.round(d.getTime() / 864e5) : null;
  }

  function calc(v) {
    var inc = pos(v.inc), td = day(v.tdate), div = v.st === "divorced", dd = div ? day(v.ddate) : null;
    var yr = TB.year(), y0 = +yr.slice(0, 4), ys = day(y0 + "-04-01"), ye = day(y0 + 1 + "-04-01"); // ye: first day after the year
    var none = { giver: 0, receiver: 0, gTax: 0, rTax: 0 };
    function ask(s) { return { empty: true, emptySub: s, n: none }; }
    if (!inc) return ask("Enter what the asset earned this tax year.");
    if (td === null) return ask("Enter the date the asset was transferred.");
    if (div && dd === null) return ask("Enter the date of the divorce.");
    if (td >= ye) return ask("Enter a transfer date before the end of tax year " + yr + ".");

    var why = v.why || "gift", house = v.asset === "house", rule = house ? "Section 25(a)" : "Section 99(1)(a)(ii)";
    var from = Math.max(ys, td), days = ye - from, mine = 0, reason, split = false, preDays = 0;
    if (div && dd <= td) reason = "The asset was transferred on or after the divorce, so it did not go to a spouse.";
    else if (why === "full") reason = "It was transferred for adequate consideration, so the income is the receiver's.";
    else if (why === "agree") reason = "It was transferred in connection with an agreement to live apart, which the rule leaves out.";
    else if (div && dd <= from) reason = "The marriage ended before this year's income arose, so the receiver is no longer a spouse.";
    else if (div && dd < ye) {
      split = true; preDays = dd - from;
      mine = v.exact ? Math.min(inc, pos(v.preinc)) : Math.round(inc * preDays / days);
      reason = "Until the divorce the receiver was your spouse, so that part is yours; the rest is theirs.";
    } else { mine = inc; reason = (v.st === "apart" ? "Living apart without an agreement does not change the rule: the" : "The") + " receiver is still your spouse and " + (why === "part" ? "paid less than the asset was worth." : "paid nothing for the asset."); }
    var theirs = inc - mine;

    function add(base, reg, x) {
      var b = { regime: reg === "old" ? "old" : "new", year: yr };
      return TB.tax.compute(Object.assign({}, b, { other: base + x })).total - TB.tax.compute(Object.assign({}, b, { other: base })).total;
    }
    var gi = pos(v.g_inc), ri = pos(v.r_inc);
    var gTax = add(gi, v.g_reg, mine), rTax = add(ri, v.r_reg, theirs), alt = add(ri, v.r_reg, inc);

    var work = [["The rule", rule + ". " + reason, ""], ["Income for the year", house ? "Rent after the 30% deduction" : "", inc]];
    if (split) work.push(["Before the divorce", v.exact ? "The amount you typed" : M(inc) + " × " + preDays + " ÷ " + days + " days", mine], ["From the divorce date", "The receiver's own", theirs]);
    work.push(["Tax it adds for you", "On " + M(mine) + ", with cess", gTax], ["Tax it adds for the receiver", "On " + M(theirs) + ", with cess", rTax]);
    if (mine) work.push(["If it were all the receiver's", "For comparison", alt]);

    var notes = [];
    if (div && why !== "full" && why !== "agree" && dd > td) notes.push("The Act does not say in words what happens after a divorce. The page reads “spouse” as a person who is still married to you" + (house ? "; for a house, section 25(a) looks at a transfer “to the spouse”, which makes this less certain" : "") + ". Check it with a chartered accountant.");
    if (split && !v.exact) notes.push("The year is split by days. Interest or rent that did not come evenly should be split by when it arose: tick the box and type the amount.");
    if (why === "agree") notes.push("Keep the agreement and papers that tie this asset to it. The Act does not define “an agreement to live apart”.");
    if (why === "part" && mine) notes.push("Paid less than its worth: the page treats all the income as yours. Whether only the unpaid share counts is not settled.");
    if (mine) notes.push("The person holding the asset can be asked to pay the part of your tax that comes from this income (section 100).");

    var nx = [];
    if (mine) nx.push(["tds-credit-in-other-name-helper", "TDS cut on the receiver's PAN? Move the credit to you"]);
    nx.push(["minor-disabled-or-talent-income-checker", "Children's income: which parent after a separation?"],
      ["inherited-gifted-asset-cost-finder", "Selling the asset later: whose cost and date count?"]);
    return {
      verdict: !mine ? "The receiver's income: <em>" + M(theirs) + "</em>, none of it is yours"
        : theirs ? "<em>" + M(mine) + "</em> is taxed as yours, <em>" + M(theirs) + "</em> as the receiver's"
          : "Still yours: <em>" + M(mine) + "</em> goes in your return, <em>" + M(gTax) + "</em> more tax",
      sub: reason,
      rows: [["Goes in your return", mine], ["Goes in the receiver's return", theirs], ["Tax it adds for you", gTax], ["Tax it adds for the receiver", rTax]],
      work: work, notes: notes,
      next: "<div class=\"nx\"><p><b>Next steps</b></p><ul>" + nx.map(function (x) { return "<li>" + a(x[0], x[1]) + "</li>"; }).join("") + "</ul></div>",
      n: { giver: mine, receiver: theirs, gTax: gTax, rTax: rTax, alt: alt, days: days, preDays: preDays },
      text: "Income from the transferred asset, " + yr + ": " + M(mine) + " taxed as the giver's, " + M(theirs) + " as the receiver's.",
      csv: [["Item", "Amount"], ["Giver's income", mine], ["Receiver's income", theirs], ["Tax added, giver", gTax], ["Tax added, receiver", rTax]]
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
