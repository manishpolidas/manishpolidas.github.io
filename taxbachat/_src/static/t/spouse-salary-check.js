/* Spouse's pay from a family business (tools/spouse_salary_check.py). Income-tax Act, 2025, section 99(1)(a)(i): pay
   from a concern in which the individual has a substantial interest is clubbed, except pay solely attributable to
   technical or professional knowledge, experience and qualification; 99(5)(a)(iii): substantial interest is 20%, alone
   or with relatives, at any time in the year; 99(5)(a)(i) and (ii): it goes to the spouse with the greater income
   before it, and stays there in later years. Tax is TB.tax.compute for both, clubbed less not clubbed. */
(function () {
  var T = TB.T, M = T.money, SLUG = "spouse-salary-from-family-business-checker", LINE = 20; // per cent, 99(5)(a)(iii)
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  var pos = function (x) { return Math.max(0, +x || 0); };
  var r2 = function (x) { return Math.round(x * 100) / 100; };

  function calc(v) {
    var g = v._given || {}, pay = pos(v.pay), none = { clubbed: 0, amt: 0, extra: 0 };
    if (!pay) return { empty: true, emptySub: "Enter your spouse’s pay from the business.", n: none };
    if (!g.myshare && !g.rel) return { empty: true, emptySub: "Enter your share of the business, and your relatives’ share.", n: none };
    var co = v.kind !== "firm", mine = Math.min(100, pos(v.myshare)), rel = Math.min(100, pos(v.rel));
    var over = mine + rel > 100.001, joint = r2(Math.min(100, mine + rel));
    var subst = mine > 0 && joint >= LINE;
    var skill = v.skill === "yes" || v.skill === "part" || v.skill === "exp" ? v.skill : "no";
    if (subst && skill === "part" && !g.skamt) return { empty: true, emptySub: "Enter the part of the pay that is for the qualified work.", n: none };
    var out = skill === "yes" ? pay : skill === "part" ? Math.min(pay, pos(v.skamt)) : 0;
    var gross = subst ? pay - out : 0;

    var yr = TB.year(), rm = v.merg === "old" ? "old" : "new", rs = v.sprg === "old" ? "old" : "new";
    var std = v.ptype === "fee" ? 0 : Math.min(pay, rs === "old" ? TB.tax.L.stdOld : TB.tax.stdFor(yr));
    var net = pay - std, club = Math.round(net * gross / pay);
    var me = pos(v.me), sp = pos(v.sp), clubbed = gross > 0;
    var prev = v.prev === "me" || v.prev === "sp" ? v.prev : "", hand = !clubbed ? "" : prev || (sp > me ? "sp" : "me");
    var tie = clubbed && !prev && me === sp;
    var tax = function (rg, age, inc) { return TB.tax.compute({ regime: rg, year: yr, age: pos(age), other: inc, std: 0 }).total; };
    var m0 = tax(rm, v.age, me), s0 = tax(rs, v.spage, sp + net), move = hand === "me" ? club : 0;
    var m1 = tax(rm, v.age, me + move), s1 = tax(rs, v.spage, sp + net - move), extra = m1 + s1 - m0 - s0;

    var what = co ? "voting power" : "profits", verdict, sub;
    if (!subst) {
      verdict = "<em>Not clubbed</em>: the pay stays your spouse’s";
      sub = mine > 0 ? "You and your relatives have " + joint + "% of the " + what + ", below the " + LINE + "% line for a substantial interest."
        : "You hold no share yourself, so this page takes it that you have no substantial interest.";
    } else if (!clubbed) {
      verdict = "<em>Not clubbed</em>: the pay stays your spouse’s";
      sub = "You have a substantial interest (" + joint + "%), but the pay is for your spouse’s own qualified work, so the exception in section 99(1)(a)(i) covers it.";
    } else {
      verdict = "Clubbed: <em>" + M(club) + "</em> goes in " + (hand === "me" ? "your" : "your spouse’s own") + " income";
      sub = (prev ? "It was put in " + (hand === "me" ? "your" : "your spouse’s") + " income in an earlier year, so it stays there."
        : tie ? "Your incomes are equal, and the Act does not say who takes it then. This page puts it in yours."
          : (hand === "me" ? "Your" : "Your spouse’s") + " income before the pay is the greater.") + " " +
        (hand === "sp" ? "So the tax does not change." : extra > 0 ? "Tax for the two of you goes up by " + M(extra) + "."
          : extra < 0 ? "Tax for the two of you goes down by " + M(-extra) + "." : "Tax for the two of you does not change.");
    }

    var notes = [];
    if (over) notes.push("<b>The two shares add up to more than 100%.</b> Check them; the page used 100%.");
    if (!mine && joint >= LINE) notes.push("<b>Your relatives hold " + joint + "%.</b> The Act speaks of shares owned by you “or jointly with” relatives. How that reads when you hold nothing yourself is not settled; ask a chartered accountant.");
    if (!subst && mine && joint >= LINE - 5) notes.push("The test looks at any time in the year. If the joint share touched " + LINE + "% even briefly, it is met.");
    if (subst && skill === "yes") notes.push("The pay must be “solely attributable” to the qualified work. Keep the degree or licence, the appointment letter and proof of the work.");
    if (clubbed && skill === "exp") notes.push("The Act asks for knowledge, experience and qualification together, so skill without a qualification is treated as clubbed here. What counts as a qualification can be argued.");
    if (clubbed && skill === "part") notes.push("Splitting the pay is this page’s reading of “solely attributable”. Keep papers that show how much is for the qualified work.");
    if (prev && (prev === "me" ? sp > me : me > sp)) notes.push("The other spouse now has the greater income, but only the assessing officer can move the pay, after hearing that spouse (section 99(5)(a)(ii)).");
    if (hand === "me") notes.push("Any TDS on the clubbed pay is in your spouse’s name. See how to move the credit in the next steps.");
    notes.push("The business can lose its deduction for any part of the pay found excessive or unreasonable (section 36(2)).");

    var work = [["1. Substantial interest", mine + "% yours + " + rel + "% relatives’ = " + joint + "% of the " + what + "; the line is " + LINE + "%", subst ? "Met" : "Not met"],
      ["2. Qualification exception", { no: "No qualified work", exp: "Experience without a qualification", part: M(out) + " of " + M(pay) + " is for qualified work", yes: "All the pay is for qualified work" }[skill], out >= pay ? "Applies" : out ? "Applies in part" : "Does not apply"],
      ["3. Whose hands", "Your income " + M(me) + ", your spouse’s " + M(sp) + ", before the pay", !clubbed ? "Not needed" : hand === "me" ? "Yours" : "Your spouse’s"]];
    if (clubbed) work.push(["Pay clubbed", M(gross) + (std ? ", less its share of the standard deduction" : ""), club]);

    var nx = hand === "me" ? [["tds-credit-in-other-name-helper", "Move the TDS credit to your name"], ["advance-tax-calculator", "Check your advance tax with the pay added"]] : [];
    nx.push(["whose-income-is-it-clubbing-checker", "Gave your spouse money, shares or property? Check that income too"]);
    var tbl = [["You", m0, m1, m1 - m0], ["Your spouse", s0, s1, s1 - s0]], head = ["Tax", "If not clubbed", "As it applies", "Change"];
    return {
      verdict: verdict, sub: sub,
      table: { head: head, rows: tbl, foot: ["Both", m0 + s0, m1 + s1, extra] },
      rows: [["Pay clubbed", club], ["Pay not clubbed", net - club], ["Change in tax for both", extra]],
      work: work, notes: notes,
      next: "<div class=\"nx\"><p><b>Next steps</b></p><ul>" + nx.map(function (x) { return "<li>" + a(x[0], x[1]) + "</li>"; }).join("") + "</ul></div>",
      n: { subst: subst ? 1 : 0, joint: joint, clubbed: clubbed ? 1 : 0, hand: hand, amt: club, extra: extra, meTax: m1, spTax: s1 },
      text: "Spouse’s pay of " + M(pay) + " from the family business: " + (clubbed ? M(club) + " clubbed in " + (hand === "me" ? "my" : "my spouse’s") + " income, tax change " + M(extra) + "." : "not clubbed."),
      csv: [head].concat(tbl, [["Both", m0 + s0, m1 + s1, extra], [], ["Pay clubbed", club]])
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
