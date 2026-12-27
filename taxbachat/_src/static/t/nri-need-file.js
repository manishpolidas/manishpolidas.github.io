/* Must an NRI with only investment income file? (tools/nri_need_file.py). Income-tax Act, 2025: section 216 (income only
   from foreign-exchange assets), section 207(8) (only dividends and the other income of the section 207(1) Table, TDS at
   not less than those rates), else section 263(1)(a)(iii) and rule 163(1)(f). The possible refund is the TDS less the
   lower of two taxes from TB.tax.compute with resident: false: under sections 212 to 216, and with those sections given
   up in the return (section 217(2)). Rates of the two sections and the rule 163 level come from the page data. */
(function () {
  var T = TB.T, M = T.money, SLUG = "nri-need-i-file-on-investments";
  // s: within section 216; d: within section 207(1). b: bucket under the normal rules; x: bucket under sections 212 to 216.
  var K = {
    fdiv: { t: "Dividends, shares bought in foreign exchange", s: "inv", d: 1, b: "stcg111a" },
    fint: { t: "Interest, foreign-exchange assets", s: "inv", b: "other", x: "stcg111a" },
    fltl: { t: "Long-term gain, listed shares bought in foreign exchange", s: "lt", b: "ltcg112a", x: "ltcg112" },
    flto: { t: "Long-term gain, other foreign-exchange assets", s: "lt", b: "ltcg112" },
    div: { t: "Other dividends", d: 1, b: "stcg111a" },
    muf: { t: "Fund income, units bought in foreign currency", d: 1, b: "stcg111a" },
    fcl: { t: "Interest on a foreign-currency loan", d: 1, b: "stcg111a" },
    int: { t: "NRO and other interest", b: "other" },
    stl: { t: "Short-term gain, listed shares and equity funds", b: "stcg111a" },
    ltl: { t: "Long-term gain, listed shares and equity funds", b: "ltcg112a" },
    lto: { t: "Other long-term gain", b: "ltcg112" },
    oth: { t: "Rent, pay or anything else", b: "other" }
  };

  function tax(rows, special, reg) {
    var o = { regime: reg, age: 0, resident: false, std: 0 };
    rows.forEach(function (r) { var b = special && K[r.k].x || K[r.k].b; o[b] = (o[b] || 0) + r.amt; });
    return TB.tax.compute(o).total;
  }

  function calc(v) {
    var D = T.data() || {}, reg = v.reg === "old" ? "old" : "new", rows = [], a = function (s, t) { return "<a href=\"" + TB.base + s + "/\">" + t + "</a>"; };
    T.list(v, "i").forEach(function (r) { if (+r.am > 0 && K[r.kd]) rows.push({ k: r.kd, amt: +r.am, tds: Math.max(0, +r.td || 0) }); });
    if (!rows.length) return { empty: true, emptySub: "Add each kind of Indian income and the TDS cut from it to see if you need to file." };
    if (v.who === "res") return { verdict: "This page is for non-residents", sub: "A resident, including one not ordinarily resident, follows the usual filing rules.",
      next: "<div class=\"nx\"><p>" + a("must-i-file-itr-checker", "Must I file an ITR? checker") + "</p></div>" };

    var cit = v.who !== "for", treaty = !!v.trt, sum = 0, tds = 0, s216 = cit, s207 = true, t216 = true, t207 = true, anyS = false;
    var tb = rows.map(function (r) {
      var k = K[r.k], need = 0, st;
      sum += r.amt; tds += r.tds;
      var in216 = cit && k.s, rate = in216 ? (k.s === "lt" ? D.lt : D.inv) : k.d ? D.d207 : 0;
      need = Math.round(r.amt * rate);
      var full = rate > 0 && r.tds >= need - 1;
      if (in216) { anyS = true; if (!full && !(treaty && r.tds > 0)) t216 = false; } else s216 = false;
      if (k.d) { if (r.tds < Math.round(r.amt * D.d207) - 1) t207 = false; } else s207 = false;
      st = !in216 && !k.d ? "Brings in the usual rules" : full ? "TDS in full" : r.tds ? "TDS below " + rate * 100 + "%" : "No TDS";
      return { cls: st === "TDS in full" ? "" : "hi", cells: [k.t, r.amt, need || "", r.tds, st] };
    });
    var s = TB.tax.slabsFor(reg, 0, false)[0], ex = s.rate === 0 ? s.to : 0;
    var route = s216 && t216 ? 216 : s207 && t207 ? 207 : 0;
    var over = sum > ex, big = tds >= D.tdsLvl, must = !route && (over || big);

    var nm = tax(rows, false, reg), sp = cit && anyS ? tax(rows, true, reg) : nm;
    var best = Math.min(nm, sp), optOut = nm < sp, refund = Math.max(0, Math.round(tds - best)), due = Math.max(0, Math.round(best - tds));
    var n = { sum: sum, tds: tds, route: route, must: must ? 1 : 0, over: over ? 1 : 0, big: big ? 1 : 0, normal: nm, special: sp, refund: refund, due: due, optOut: optOut ? 1 : 0, loss: v.loss ? 1 : 0 };
    var o = { n: n };

    if (must) o.verdict = "<em>File a return</em>" + (refund ? ": about " + M(refund) + " may come back" : "");
    else if (v.loss) o.verdict = "<em>File by the due date</em> to carry the loss forward";
    else o.verdict = (route ? "You need not file" : "Nothing here makes you file") + (refund ? ", but filing could bring back <em>" + M(refund) + "</em>" : "");
    o.sub = route === 216 ? "All your Indian income is from foreign-exchange assets, with TDS cut (section 216)." :
      route === 207 ? "All your Indian income is of the kinds in section 207(1), with TDS at the full rate (section 207(8))." :
      over ? "Your Indian income of " + M(sum) + " is above the " + M(ex) + " basic exemption, and the no-return rules don’t fit." :
      big ? "TDS of " + M(tds) + " reaches the " + M(D.tdsLvl) + " level that calls for a return (rule 163)." :
      "Your income of " + M(sum) + " is within the " + M(ex) + " basic exemption and TDS is below " + M(D.tdsLvl) + ".";
    o.table = { head: ["Income", "Amount", "TDS the rule looks for", "TDS cut", "Result"], rows: tb, foot: ["Total", sum, "", tds, ""] };
    o.rows = [["TDS cut", tds], ["Tax for the year if you file", best], [due ? "Tax still to pay" : "Possible refund", due || refund]];

    var why = [];
    if (!route) {
      if (s216 && !t216) why.push("Your income fits section 216, but the TDS entered is less than the full rate. If the payer cut all that was due, for example on a gain partly free of tax, ask a chartered accountant whether the rule still covers you.");
      if (s207 && !t207) why.push("Your income fits section 207(8), but it needs TDS at not less than " + D.d207 * 100 + "%" + (treaty ? ". A lower treaty rate does not meet those words." : "."));
      if (!s216 && !s207) why.push(rows.some(function (r) { return !K[r.k].s && !K[r.k].d; }) ? "One kind of income outside the two rules is enough to bring back the usual filing test for all of it." :
        cit ? "Each rule covers a year with only its own kinds of income. Yours is a mix of the two." : "Section 216 is only for Indian citizens and people of Indian origin.");
    } else if (treaty && route === 216 && !tb.every(function (r) { return !r.cls; })) why.push("TDS was at a treaty rate. We take that as the tax that had to be deducted; confirm it before you skip the return.");
    if (due) why.push("The tax worked out is " + M(due) + " more than the TDS." + (route ? " The no-return rule lifts the filing, not the tax: check the TDS included cess and any surcharge." : " Pay it before you file."));
    if (refund && optOut) why.push("This refund depends on giving up sections 212 to 216 for the year by saying so in the return (section 217(2)). Tax is " + M(nm) + " that way, against " + M(sp) + ".");
    if (refund) why.push("A refund comes only through a return" + (route || !must ? ", so filing by choice is worth it here." : "."));
    if (v.loss && must) why.push("File by the due date, or the loss can’t be carried forward.");
    o.html = "<ul class=\"nf-n\">" + why.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>";
    if (!why.length) o.html = "";

    var nx = [];
    if (anyS && cit) nx.push("Compare the two sets of rules: " + a("nri-special-regime-compare", "NRI special regime") + ".");
    nx.push("Work out all your Indian tax: " + a("nri-income-tax-calculator", "NRI income tax calculator") + ".");
    if (!must && !route) nx.push("Big deposits, travel or electricity bills can also call for a return: " + a("must-i-file-itr-checker", "check them here") + ".");
    if (must || refund || v.loss) nx.push("Pick the form: " + a("which-itr-form", "which ITR form") + ".");
    o.next = "<div class=\"nx\"><p><b>Next steps</b></p><ul class=\"nf-n\">" + nx.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul></div>";
    o.notes = ["Information, not advice. Tax is in the " + reg + " regime with cess, no deductions and no treaty rate, so a treaty may make the refund larger."];
    o.share = "I checked whether I need to file an Indian return as an NRI.";
    o.csv = [o.table.head].concat(tb.map(function (r) { return r.cells; }), o.rows);
    return o;
  }

  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
