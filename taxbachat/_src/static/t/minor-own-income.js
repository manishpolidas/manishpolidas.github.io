/* Minor's own income or a parent's (tools/minor_own_income.py). Income-tax Act, 2025, section 99(1)(c) (Gazette pages
   143 and 144): a minor child's income is the parent's, except from the child's own work (i), from activities where the
   child's skill, talent, specialised knowledge or experience is applied (ii), or where the child has a disability of the
   section 154 kind (iii). Which parent: section 99(5)(b) (page 145). ₹1,500 per child: Schedule III Sl. No. 17 (page
   507), not in the new regime (section 202(2)(a)(i)). A house given by a parent: section 25(a) (page 48).
   Tax by TB.tax.compute, with and without the added income. */
(function () {
  var T = TB.T, M = T.money, SLUG = "minor-disabled-or-talent-income-checker", EXCL = 1500;
  var NAME = { p1: "Parent 1", p2: "Parent 2", none: "No parent" };
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  function pos(x) { return +x > 0 ? +x : 0; }

  // Section 99(5)(b), after any earlier year's choice. Returns [parent, why].
  function pick(par, t1, t2, keep, prev) {
    if (par === "none") return ["none", "No parent is living, so there is no parent to add it to. This is a reading; the Act does not deal with it in words."];
    if (par === "one") return ["p1", "Only one parent is living, so it goes to that parent (enter them as Parent 1)."];
    var auto = par === "divorced"
      ? [keep, NAME[keep] + " maintains the child, and the parents' marriage has ended (section 99(5)(b)(ii))."]
      : [t2 > t1 ? "p2" : "p1", t1 === t2 ? "The parents' incomes are equal, which the Act does not deal with; Parent 1 is used."
        : NAME[t2 > t1 ? "p2" : "p1"] + " has the higher total income before adding it (section 99(5)(b)(i))."];
    if (prev !== "p1" && prev !== "p2" || prev === auto[0]) return auto;
    return [prev, "It was added to " + NAME[prev] + " in an earlier year, so it stays there unless the Assessing Officer decides otherwise (section 99(5)(b)). On this year's facts alone it would be " + NAME[auto[0]] + "."];
  }

  function calc(v) {
    var work = pos(v.c_work), skill = pos(v.c_skill), own = pos(v.c_ownint), int = pos(v.c_int), dv = pos(v.c_div),
      st = pos(v.c_st), lt = pos(v.c_lt), rent = pos(v.c_rent);
    var total = work + skill + own + int + dv + st + lt + rent;
    if (!total) return { empty: true, emptySub: "Enter at least one kind of income the child has.", n: { clubbed: 0, exempt: 0, extra: 0, own: 0 } };

    var adult = v.age === "adult", disab = v.dis === "cert", par = v.par || "together";
    var keep = v.keep === "p2" ? "p2" : "p1", two = par !== "one" && par !== "none";
    var inc = { p1: par === "none" ? 0 : pos(v.p1inc), p2: two ? pos(v.p2inc) : 0 };
    var reg = { p1: v.p1reg === "old" ? "old" : "new", p2: v.p2reg === "old" ? "old" : "new" };

    // A house a parent gave a minor child (not a married daughter): the giver is the owner, section 25(a).
    var giver = (v.rentby === "p1" && par !== "none") || (v.rentby === "p2" && two) ? v.rentby : "";
    var deemed = rent && giver && !adult && !v.wed ? rent : 0;

    var all = adult || disab;           // nothing is added under section 99(1)(c)
    var p = all ? ["none", ""] : pick(par, inc.p1 + (giver === "p1" ? deemed : 0), inc.p2 + (giver === "p2" ? deemed : 0), keep, v.prev);
    var who = p[0], club = !all && who !== "none";
    var CH = "Child", table = [], mine = { slab: 0, st: 0, lt: 0 }, c = { slab: 0, div: 0, st: 0, lt: 0 };
    var free = adult ? "18 or older: the child's own" : disab ? "Disability, section 99(1)(c)(iii)" : "No parent to add it to";
    function line(label, amt, key, except) {
      if (!amt) return;
      if (club && !except) { c[key] += amt; table.push([label, amt, NAME[who], "Section 99(1)(c)"]); }
      else { mine[key === "div" ? "slab" : key] += amt; table.push([label, amt, CH, all || !except ? free : except]); }
    }
    line("Work done by the child", work, "slab", "Own work, section 99(1)(c)(i)");
    line("Skill, talent or special knowledge", skill, "slab", "Own skill, section 99(1)(c)(ii)");
    line("Interest on the child's saved earnings", own, "slab");
    line("Interest on other deposits", int, "slab");
    line("Dividends", dv, "div");
    line("Short-term gains on shares and equity funds", st, "st");
    line("Long-term gains on shares and equity funds", lt, "lt");
    if (deemed) table.push(["Rent from a house given by a parent", deemed, NAME[giver], "Section 25(a): the giver is the owner"]);
    else line("Rent", rent, "slab");

    var gross = c.slab + c.div + c.st + c.lt;
    var exempt = club && reg[who] === "old" ? Math.min(EXCL, gross) : 0, left = exempt;
    ["slab", "div", "st", "lt"].forEach(function (k) { var u = Math.min(c[k], left); c[k] -= u; left -= u; });
    var clubbed = gross - exempt, yr = TB.year(), work2 = [], extra = 0;

    ["p1", "p2"].forEach(function (k) {
      var ded = giver === k ? deemed : 0, got = club && who === k;
      if (!ded && !(got && clubbed)) return;
      var b = { regime: reg[k], year: yr };
      var t0 = TB.tax.compute(Object.assign({}, b, { other: inc[k] })).total;
      var t1 = TB.tax.compute(Object.assign({}, b, { other: inc[k] + ded + (got ? c.slab : 0), div: got ? c.div : 0, stcg111a: got ? c.st : 0, ltcg112a: got ? c.lt : 0 })).total;
      extra += t1 - t0;
      work2.push([NAME[k] + "'s tax without it", M(inc[k]) + ", " + reg[k] + " regime", t0],
        [NAME[k] + "'s tax with it", "Adding " + M(ded + (got ? clubbed : 0)), t1]);
    });
    var childOwn = mine.slab + mine.st + mine.lt;
    var childTax = childOwn ? TB.tax.compute({ regime: "new", year: yr, other: mine.slab, stcg111a: mine.st, ltcg112a: mine.lt }).total : 0;

    if (exempt) work2.unshift(["Less the exclusion", "Schedule III Sl. No. 17, old regime, one child", -exempt]);
    if (club && gross) work2.unshift(["Added to " + NAME[who], p[1], gross]);
    work2.push(["Extra tax for the parents", "With it, less without", extra]);
    if (childOwn) work2.push(["Child's own tax", M(childOwn) + ", new regime, resident", childTax]);

    var toPar = clubbed + deemed, verdict, sub;
    if (!toPar) {
      verdict = gross ? "The ₹1,500 exclusion covers it: <em>₹0</em> to add to a parent" : "The child's own: <em>" + M(childOwn) + "</em>, nothing added to a parent";
      sub = adult ? "At 18 or older the income is the child's own." : disab ? "A minor with a disability of the kind in section 154 is outside the clubbing rule."
        : who === "none" ? p[1] : gross ? p[1] : "It all comes from the child's own work or skill.";
    } else {
      var to = clubbed && deemed && giver !== who ? "the parents'" : NAME[clubbed ? who : giver] + "'s";
      verdict = "<em>" + M(toPar) + "</em> goes in " + to + " return" + (to === "the parents'" ? "s" : "") + ": <em>" + M(extra) + "</em> more tax";
      sub = (clubbed ? p[1] : "A parent who gives a house to a minor child is treated as its owner (section 25(a)).") + (childOwn ? " " + M(childOwn) + " is the child's own." : "");
    }

    var notes = [];
    if (own && club) notes.push("Interest on money the child earned: the Act leaves out income from the work or skill, and does not mention what those savings earn later. The page adds it to the parent, the cautious reading.");
    if (v.dis === "uncert" && !adult) notes.push("No certificate yet: the page does not apply the disability exception. Section 154 itself works on a medical authority's certificate.");
    if (deemed && disab) notes.push("Section 25(a) has no exception for a child with a disability, so rent from a house a parent gave is shown as that parent's. Not confirmed: check it with a chartered accountant.");
    if (par === "apart" && !all) notes.push("Living apart does not end the marriage, so the higher-income test still applies until a divorce.");
    if (v.age === "turned") notes.push("Turned 18 this year: enter only what arose before the 18th birthday. The rest is the child's own.");
    if (club && gross && reg[who] === "new") notes.push("New regime: the ₹1,500 exclusion is not allowed (section 202(2)(a)(i)).");
    if (club && gross) notes.push("The Assessing Officer can ask the child, as holder of the asset, for the part of the parent's tax that comes from this income (section 100).");

    var nx = [];
    if (club && gross) nx.push(["tds-credit-in-other-name-helper", "TDS cut on the child's PAN? Move the credit to the parent"]);
    if (v.dis === "cert" || v.dis === "uncert") nx.push(["disability-deduction-calculator", "Disability deduction for the child or the parent"]);
    if (par === "divorced" || par === "apart") nx.push(["divorce-separation-asset-income-checker", "Assets moved between the parents: whose income?"]);
    nx.push(["child-income-clubbing-calculator", "Several children? Child income clubbing calculator"]);

    return {
      verdict: verdict, sub: sub,
      table: { head: ["Income", "Amount", "Whose", "Why"], rows: table },
      rows: [["Added to a parent", toPar], exempt ? ["Excluded, ₹1,500 a child", exempt] : null, ["Child's own", childOwn], ["Extra tax for the parents", extra], ["Child's own tax", childTax]],
      work: work2, notes: notes,
      next: "<div class=\"nx\"><p><b>Next steps</b></p><ul>" + nx.map(function (x) { return "<li>" + a(x[0], x[1]) + "</li>"; }).join("") + "</ul></div>",
      n: { gross: gross, clubbed: clubbed, exempt: exempt, parent: club && gross ? who : "none", deemed: deemed, extra: extra, own: childOwn, childTax: childTax },
      text: "Child's income, " + yr + ": " + M(toPar) + " added to a parent, " + M(extra) + " more tax; " + M(childOwn) + " the child's own.",
      csv: [["Income", "Amount", "Whose", "Why"]].concat(table)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
