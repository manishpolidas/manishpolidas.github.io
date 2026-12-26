/* Inherited or gifted asset cost finder. Income-tax Act, 2025 (Gazette text):
   section 73(1) Table item 1: an asset received under a gift or will, by succession, inheritance or devolution, under a
   transfer to a trust, by an HUF under section 99(3) after 31 December 1969, or on an HUF partition (70(1)(a)) costs
   "The cost for which the previous owner of the property acquired it, as increased by the cost of any improvement
   incurred or borne by the previous owner or the assessee"; item 17: a gift taxed under 92(2)(m) costs the value taxed.
   73(2)(a): the previous owner is "the last previous owner ... who acquired it by a mode of acquisition other than"
   those. 2(101)(a)/(b): long-term after more than 24 months (12 for listed securities and equity fund units);
   2(101)(c)(B)(I): the previous owner's period is included. 90(9)(b): previous owner got it before 1 April 2001: their
   cost or the fair market value on that date, at your option; 90(10): for land or a building that value is capped at
   the stamp duty value on 1 April 2001; 90(11): cost not ascertainable: the fair market value on the day the previous
   owner got it; 90(1)(b): improvements before 1 April 2001 do not count for such an asset.
   No gain or tax is worked out here. Needs cii.js and prop-lib.js (dates). See tools/inherited_asset_cost.py. */
(function () {
  var T = TB.T, P = TB.prop, M = T.money, D = T.data() || { assets: [] };
  var A = {};
  D.assets.forEach(function (x) { A[x.id] = x; });
  var Y2001 = "2001-04-01", Y1970 = "1970-01-01";
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  var ROUTE = {
    gift: "a gift", will: "a will", inh: "inheritance", part: "an HUF partition", huf: "a member putting it into the HUF",
    trust: "a transfer to a trust"
  };
  var NTH = ["", "the person who gave it to you", "the owner before them", "the owner before that"];

  // Whole months from a to b (ISO dates), counting a month only once its day is reached.
  function months(a0, b0) {
    var n = (+b0.slice(0, 4) - +a0.slice(0, 4)) * 12 + (+b0.slice(5, 7) - +a0.slice(5, 7));
    if (b0 < P.addMonths(a0, n)) n--;
    return Math.max(0, n);
  }
  function held(m) {
    var y = Math.floor(m / 12), r = m % 12;
    return (y ? y + (y === 1 ? " year" : " years") : "") + (y && r ? " " : "") + (r || !y ? r + (r === 1 ? " month" : " months") : "");
  }
  function nextDay(iso) {
    var t = new Date(Date.UTC(+iso.slice(0, 4), +iso.slice(5, 7) - 1, +iso.slice(8, 10) + 1));
    return t.toISOString().slice(0, 10);
  }
  function owner(v, k) {
    return { k: k, how: v["h" + k] || "buy", d: v["d" + k] || "", c: P.pos(v["c" + k]), i: P.pos(v["i" + k]),
      given: P.valid(v["d" + k]) || P.pos(v["c" + k]) > 0 || P.pos(v["i" + k]) > 0 };
  }
  function docs(route, asset, pre01, unknown) {
    var d = [];
    d.push(route === "taxed" ? "Your return for the year you received it, showing the value taxed, and the valuation behind it."
      : "The previous owner’s purchase deed, invoice or contract note, and proof of what they paid.");
    if (route === "gift" || route === "taxed") d.push("The gift deed or letter, registered where the law requires it (it does for a house or land).");
    if (route === "will") d.push("The will, with probate where it was needed, and the death certificate.");
    if (route === "inh") d.push("A legal heir or succession certificate, or the family settlement, and the death certificate.");
    if (route === "part") d.push("The partition deed or memorandum showing what each member got.");
    if (route === "huf") d.push("The declaration putting the property into the HUF’s common stock.");
    if (route === "trust") d.push("The trust deed and the deed transferring the asset to the trust.");
    d.push("Bills for improvements, with their dates, by the previous owner and by you.");
    if (pre01) d.push("A registered valuer’s report of the value on 1 April 2001" + (asset === "land" ? ", and the stamp duty value on that date" : "") + ".");
    if (unknown) d.push("A registered valuer’s report of the value on the day the previous owner got it.");
    d.push(asset === "land" ? "The mutation of land records or society share certificate in your name."
      : asset === "list" || asset === "unl" ? "The transmission or transfer letter and your demat or share statement."
      : "Anything that shows when the asset came to you.");
    return d;
  }

  TB.tool({
    calc: function (v) {
      var as = A[v.asset] || A.oth || { id: "oth", name: "the asset", lt: 24 }, route = v.route || "inh", LT = as.lt || 24;
      var notes = [], work = [];
      if (as.id === "car") notes.push("A car, furniture or other things used at home are personal effects, not capital assets: selling them is not taxed at all. See the " + a("personal-asset-sale-checker", "personal asset sale checker") + ". The cost below matters only if you held it as an investment.");
      if (route === "ben") {
        return {
          verdict: "<em>Not a route the Act’s cost table names</em>",
          sub: "Section 73(1) Table item 1 covers an asset received under a gift or will, by inheritance, on an HUF partition, by an HUF from a member, or by a trust when the asset is transferred to it. Receiving an asset from a trust as its beneficiary is not on that list.",
          n: { ok: 0, cost: 0 },
          notes: ["Ask a chartered accountant how the cost and holding period work for your trust: it may depend on the trust deed and how the trust got the asset."],
          text: "An asset received from a trust as a beneficiary: not a route named in section 73(1) Table item 1."
        };
      }

      // A gift from a non-relative, taxed as income: Table item 17.
      if (route === "taxed") {
        var need0 = [];
        if (!P.valid(v.rdate)) need0.push("the date it came to you");
        if (!(v.tval > 0)) need0.push("the value that was taxed");
        if (need0.length) return { empty: true, emptySub: "A gift taxed as your income: your cost is the value taxed (section 73(1), Table item 17). Enter " + need0.join(" and ") + "." };
        var imp0 = P.pos(v.imp), cost0 = v.tval + imp0, start0 = v.rdate;
        work.push(["Value taxed when you got it", "Section 73(1), Table item 17", v.tval]);
        if (imp0) work.push(["Your improvements", "Spending on additions or alterations", imp0]);
        work.push(["Your cost", "", cost0]);
        return finish(v, as, LT, { cost: cost0, start: start0, startWhy: "the day you received it", route: route, work: work,
          notes: notes.concat(["The previous owner’s cost and dates do not apply to a gift taxed as your income. This page counts the holding period from the day you received it: section 2(101)(c) adds the previous owner’s time only for Table item 1, so check with a chartered accountant if it matters."]),
          pre01: false, unknown: false, used01: false });
      }

      // Walk back to the last owner who did not get it by one of the Table item 1 routes (section 73(2)(a)).
      var os = [owner(v, 1), owner(v, 2), owner(v, 3)], prev = null, k;
      for (k = 0; k < 3; k++) {
        if (os[k].how !== "chain") { prev = os[k]; break; }
        if (k < 2 && !os[k + 1].given) {
          return { empty: true, emptySub: "You said " + NTH[k + 1] + " also got it by gift, will, inheritance, partition or trust. The cost is that of the last owner who bought or built it (section 73(2)(a)): add the owner before them." };
        }
      }
      if (!prev) return { empty: true, emptySub: "Three owners got it by gift, will or inheritance. Enter the earliest three owners, ending with the one who bought or built it." };

      var need = [];
      if (!P.valid(prev.d)) need.push("the date " + NTH[prev.k] + " got it");
      if (!(prev.c > 0) && !(v.fmvp > 0) && !(v.fmv01 > 0)) need.push("what it cost them (or, if nobody knows, its value on the day they got it)");
      if (need.length) return { empty: true, emptySub: "The previous owner is " + NTH[prev.k] + ". Enter " + need.join(" and ") + "." };

      // Dates must run forward along the chain.
      var chain = os.slice(0, prev.k).reverse(), last = "", order = true;
      chain.forEach(function (o) { if (P.valid(o.d)) { if (last && o.d < last) order = false; last = o.d; } });
      if (P.valid(v.rdate)) { if (last && v.rdate < last) order = false; last = v.rdate; }
      if (!order) return { empty: true, emptySub: "The dates go backwards: each owner should have got it after the one before. Check the dates." };
      if (P.valid(v.sdate) && v.sdate < prev.d) return { empty: true, emptySub: "The sale date is before the previous owner got it. Check both dates." };
      if (P.valid(v.sdate) && P.valid(v.rdate) && v.sdate < v.rdate) return { empty: true, emptySub: "The sale date is before it came to you. Check both dates." };

      var pre01 = prev.d < Y2001, unknown = !(prev.c > 0), base = prev.c, baseWhy = "What " + NTH[prev.k] + " paid (section 73(1), Table item 1)", used01 = false;
      if (unknown && v.fmvp > 0) { base = v.fmvp; baseWhy = "Their cost isn’t known: the value on the day they got it (section 90(11))"; }
      else if (unknown) { base = 0; }
      if (prev.how === "built") baseWhy = unknown ? baseWhy : "What " + NTH[prev.k] + " spent building or making it";
      var f01 = 0;
      if (pre01 && v.fmv01 > 0) {
        f01 = v.fmv01;
        if (as.id === "land" && v.sdv01 > 0 && v.sdv01 < f01) f01 = v.sdv01;
        if (f01 > base) used01 = true;
      }
      if (!pre01 && v.fmv01 > 0) notes.push("The 1 April 2001 value applies only if the previous owner got it before that date; it is left out.");
      if (!(base > 0) && !used01) return { empty: true, emptySub: "Enter what it cost " + NTH[prev.k] + ", or its value on the day they got it if nobody knows." };
      var cost = used01 ? f01 : base;
      work.push(["The previous owner", "The last owner who " + (prev.how === "built" ? "built or made it" : prev.how === "other" ? "got it another way" : "bought it") + " (section 73(2)(a)): " + NTH[prev.k] + ", on " + P.day(prev.d), ""]);
      if (base > 0) work.push([used01 ? "Their cost (not used)" : "Their cost", baseWhy, base]);
      if (used01) work.push(["Value on 1 April 2001", "Used instead, at your option, as it is higher (section 90(9)(b))" + (as.id === "land" && v.sdv01 > 0 && v.sdv01 < v.fmv01 ? "; capped at the stamp duty value of " + M(v.sdv01) + " (section 90(10))" : ""), f01]);
      else if (pre01 && f01 > 0) notes.push("The 1 April 2001 value (" + M(f01) + ") is not higher than the cost, so the cost is used.");
      var impP = prev.i, impY = P.pos(v.imp), mid = 0;
      os.slice(0, prev.k - 1).forEach(function (o) { mid += o.i; });
      if (impP) work.push(["Improvements by the previous owner", pre01 ? "Only spending from 1 April 2001 counts (section 90(1)(b))" : "Section 73(1), Table item 1", impP]);
      if (impY) work.push(["Your improvements", pre01 ? "Only spending from 1 April 2001 counts" : "Additions or alterations", impY]);
      cost += impP + impY;
      work.push(["Your cost", "What you set against the sale price", cost]);
      if (mid) notes.push("Improvements of " + M(mid) + " by owners in between are left out: the Act names improvements by the previous owner and by you only. Ask a chartered accountant if they are large.");
      if (pre01 && !(v.fmv01 > 0)) notes.push("The previous owner got it before 1 April 2001, so you can use its fair market value on that date instead of their cost if that is higher (section 90(9)(b))" + (as.id === "land" ? ", capped at the stamp duty value on that date (section 90(10))" : "") + ". Enter it to see the effect.");
      if (pre01 && (impP || impY)) notes.push("Improvements made before 1 April 2001 do not count. Enter only spending from that date.");
      if (prev.how === "other") notes.push("The previous owner got it another way (an allotment, an exchange or similar). Their cost depends on how they got it; check it with a chartered accountant.");
      if (route === "huf" && P.valid(v.rdate) && v.rdate < Y1970) notes.push("Section 73(1) Table item 1(e) covers property put into an HUF after 31 December 1969. This date is earlier; check with a chartered accountant.");
      if (route === "huf") notes.push("Income from property a member puts into the HUF stays the member’s income (section 99(3)).");
      if (route === "trust") notes.push("This is the trust’s cost, for the trustees selling the asset.");
      if (prev.k > 1) notes.push("The holding period is counted from the day " + NTH[prev.k] + " got it, through the owners in between, which is how section 2(101)(c) is usually read.");
      return finish(v, as, LT, { cost: cost, start: prev.d, startWhy: "the day " + NTH[prev.k] + " got it", route: route, work: work, notes: notes,
        pre01: pre01, unknown: unknown && v.fmvp > 0, used01: used01, k: prev.k });
    }
  });

  function finish(v, as, LT, r) {
    var ltFrom = nextDay(P.addMonths(r.start, LT)), out = { n: { ok: 1, cost: Math.round(r.cost), lt: 0, months: 0, prev: r.k || 0, used01: r.used01 ? 1 : 0 } };
    var name = as.name.charAt(0).toLowerCase() + as.name.slice(1);
    out.verdict = "Your cost: <em>" + M(r.cost) + "</em>, holding from " + P.day(r.start);
    var hold = "It counts as long-term once held more than " + LT + " months: a sale from " + P.day(ltFrom) + " is long-term (section 2(101)).";
    if (P.valid(v.sdate)) {
      var m = months(r.start, v.sdate), lt = P.longer(r.start, v.sdate, LT);
      out.n.months = m; out.n.lt = lt ? 1 : 0;
      hold = "Held " + held(m) + " by " + P.day(v.sdate) + ", counted from " + r.startWhy + ": " + (lt ? "more than " + LT + " months, so the gain is long-term" : LT + " months or less, so the gain is short-term") + " (section 2(101)).";
      r.work.push(["Holding period", "From " + P.day(r.start) + " to " + P.day(v.sdate), held(m)]);
    } else {
      out.n.lt = -1;
      r.work.push(["Long-term from", "More than " + LT + " months after " + P.day(r.start), P.day(ltFrom)]);
    }
    out.sub = hold;
    out.rows = [["Your cost", r.cost], ["Holding starts", P.day(r.start)], P.valid(v.sdate) ? ["Gain on the sale date", out.n.lt ? "Long-term" : "Short-term"] : ["Long-term from", P.day(ltFrom)]];
    out.work = r.work;
    out.html = "<h3>Papers to keep</h3><ul class=\"iac-docs\">" + docs(r.route, as.id, r.pre01, r.unknown).map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>";
    out.notes = r.notes.concat(["Receiving it was not a transfer, so no gain arose then (section 70(1)). The gain arises when you sell: the sale price less this cost and your selling costs. No indexation is applied here."]);
    out.hint = "Information, not advice. The cost and dates come from your answers; keep the papers listed to show them.";
    var calc = as.id === "land" ? ["property-capital-gains-calculator", "property capital gains calculator"]
      : as.id === "gold" ? ["gold-tax-calculator", "gold tax calculator"]
      : as.id === "list" || as.id === "unl" ? ["share-capital-gains-calculator", "share capital gains calculator"]
      : as.id === "car" || as.id === "art" ? ["personal-asset-sale-checker", "personal asset sale checker"]
      : ["capital-gain-type-finder", "gain type finder"];
    if (as.id === "list") out.notes.push("Listed shares or equity fund units the previous owner bought before 1 February 2018 can have their cost stepped up to the 31 January 2018 price (section 90(7)): the " + a("share-capital-gains-calculator", "share capital gains calculator") + " works it out.");
    if (as.id === "land") out.notes.push("For land or a building acquired before 23 July 2024 a resident may have a choice of rates with indexation; which year indexation starts from for inherited property has been argued. The " + a("property-capital-gains-calculator", "property capital gains calculator") + " shows both.");
    out.next = "<p class=\"nx\"><b>Next:</b> work out the gain and tax with the " + a(calc[0], calc[1]) + ", using this cost and the date " + P.day(r.start) + ".</p>";
    out.text = "Cost of " + name + ": " + M(r.cost) + ". Holding from " + P.day(r.start) + ". " + hold;
    out.share = "Cost of my inherited or gifted " + name + ": " + M(r.cost) + ", holding from " + P.day(r.start) + ".";
    out.csv = [["Item", "Value"], ["Cost", r.cost], ["Holding starts", r.start], ["Long-term from", ltFrom]];
    return out;
  }
})();
