/* Letting income head checker. Income-tax Act, 2025 (Gazette text):
   section 20(1): the annual value of buildings "owned by the assessee" is income from house property; 20(2): not the
   portions the owner occupies for his own business or profession.
   section 22(1)(a): 30% of the annual value; 22(1)(b): interest on borrowed capital.
   section 26(4): "Any income from letting out of a residential house or a part of it by the owner ... shall be chargeable
   only under the head 'Income from house property'".
   section 92(2)(f): hire of machinery, plant or furniture belonging to the assessee; 92(2)(g): such letting together with
   buildings "where the letting of the buildings is inseparable from the letting of such machinery, plant or furniture";
   both other sources "if the income is not chargeable ... under the head 'Profits and gains of business or profession'".
   section 92(1): other sources is the residual head (used here for subletting).
   section 93(1)(c): deductions under 28(1)(a), (b), (d) and 33, subject to 28(2); 93(1)(e): other revenue expenditure.
   The page names the head and, with figures, the income under it; it works out no tax. See tools/letting_head.py. */
(function () {
  var T = TB.T, M = T.money, R = Math.round;
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  var pos = function (x) { return x > 0 ? x : 0; };
  var HP30 = 0.3; // section 22(1)(a): 30% of the annual value (the Act's figure, not a Budget figure)
  var NAME = { hp: "Income from house property", os: "Income from other sources", biz: "Business income" };
  var CALC = {
    hp: a("rental-income-tax-calculator", "rental income tax calculator") + " (or the " + a("multiple-properties-tax-calculator", "multiple properties calculator") + " for several homes)",
    os: a("income-tax-calculator", "income tax calculator") + ", entered as other income",
    biz: a("business-expense-calculator", "business expense calculator") + ", then the " + a("income-tax-calculator", "income tax calculator")
  };
  var DED = {
    hp: "30% of the annual value after municipal tax, and the interest on a loan for it (section 22). Not repairs, insurance or depreciation.",
    os: "Insurance, municipal tax, current repairs and depreciation (section 93(1)(c), applying sections 28 and 33), and other running costs spent wholly for it (93(1)(e)). Not the 30%.",
    biz: "All business costs: insurance, municipal tax, repairs, depreciation, staff, interest (sections 28 to 60). Not the 30%."
  };

  // Decide the head of each part. Returns { parts: [{ what, head, sec, why }], unsettled, alt, notes }.
  function decide(v) {
    var what = v.what || "bldg", res = (v.kind || "res") === "res", own = (v.own || "own") === "own",
      sep = (v.sep || "sep") === "sep", biz = v.biz === "yes";
    var r = { parts: [], notes: [], unsettled: false };
    var thing = what === "plant" ? "the furniture, machinery or plant" : res ? "the house or flat" : "the building";

    if (!own) {
      r.parts.push(biz
        ? { what: "Rent from subletting", head: "biz", sec: "section 26(2)(a)", why: "You don’t own " + thing + ", so it is not house property (section 20(1) taxes buildings “owned by the assessee”). You run the letting as a business, so the profit is business income." }
        : { what: "Rent from subletting", head: "os", sec: "section 92(1)", why: "You don’t own " + thing + ", so it is not house property (section 20(1) taxes buildings “owned by the assessee”), and section 92(2)(f) and (g) need the assets to belong to you. Income under no other head is income from other sources (section 92(1)). Deduct the rent you pay and other costs spent wholly for it (93(1)(e))." });
      r.notes.push("Subletting: this page goes by the Act’s words. If the letting is really a business, with staff and services, it is business income.");
      return r;
    }

    if (what === "plant") {
      r.parts.push(biz
        ? { what: "Hire charges for furniture, machinery or plant", head: "biz", sec: "section 26(2)(a)", why: "Hiring out is your business, so the profit is business income; section 92(2)(f) applies only when it is not." }
        : { what: "Hire charges for furniture, machinery or plant", head: "os", sec: "section 92(2)(f)", why: "Income from machinery, plant or furniture you own and let on hire is income from other sources when it is not business income (section 92(2)(f))." });
      return r;
    }

    if (what === "bldg") {
      if (res) {
        r.parts.push({ what: "Rent for the house or flat", head: "hp", sec: "sections 20(1) and 26(4)", why: "Letting a residential house or part of it by its owner is taxed only as house property (section 26(4))" + (biz ? ", even when you run it as a business." : ".") });
        if (biz) r.notes.push("Homestays and service apartments with meals, cleaning and staff: whether section 26(4) covers them is not settled. Ask a chartered accountant.");
      } else if (biz) {
        r.parts.push({ what: "Rent for the building", head: "hp", sec: "section 20(1)", why: "The Act taxes the annual value of a building you own as house property (section 20(1)), even if you let it as a business." });
        r.unsettled = true;
        r.alt = { head: "biz", why: "Under the old Act, courts sometimes treated such rent as business income, for example where letting was the main business of a company and it gave real services. That is a question of fact this page can’t settle." };
      } else {
        r.parts.push({ what: "Rent for the building", head: "hp", sec: "section 20(1)", why: "The annual value of a building you own is income from house property (section 20(1))." });
      }
      return r;
    }

    // a building with furniture, machinery or plant
    if (biz && !res) {
      r.parts.push({ what: "Rent for the building with its furniture, machinery or plant", head: "biz", sec: "section 26(2)(a)", why: "You run the letting as a business, so the profit is business income; section 92(2)(f) and (g) apply only when it is not." });
      r.unsettled = true;
      r.alt = { head: "hp", split: sep, why: "If the letting is not really a business, the building is house property (section 20(1)) " + (sep ? "and the furniture, machinery or plant other sources (92(2)(f))." : "or, as the letting is inseparable, the whole rent is other sources (92(2)(g)).") };
      return r;
    }
    if (sep) {
      r.parts.push({ what: res ? "Rent for the house or flat" : "Rent for the building", head: "hp", sec: res ? "sections 20(1) and 26(4)" : "section 20(1)", why: "The building can be let on its own, so its share of the rent is house property." });
      r.parts.push(biz
        ? { what: "Rent for the furniture, machinery or plant", head: "biz", sec: "section 26(2)(a)", why: "You hire them out as a business, so their share is business income." }
        : { what: "Rent for the furniture, machinery or plant", head: "os", sec: "section 92(2)(f)", why: "Their share is hire of furniture, machinery or plant you own: other sources (section 92(2)(f))." });
      r.notes.push("Split the rent between the building and the rest in your agreement, on a fair basis, so each part can be shown under its own head.");
      return r;
    }
    if (res) {
      r.parts.push({ what: "Rent for the house with its furniture", head: "hp", sec: "section 26(4)", why: "Section 26(4) says letting a residential house by its owner is taxed only as house property." });
      r.unsettled = true;
      r.alt = { head: "os", why: "Section 92(2)(g) puts a building let with furniture that it can’t be let without under other sources. The two rules point different ways for a furnished house; a separate rent for the furniture avoids the question." };
      if (biz) r.notes.push("Homestays and service apartments with meals, cleaning and staff: whether section 26(4) covers them is not settled. Ask a chartered accountant.");
      return r;
    }
    r.parts.push({ what: "Rent for the building with its furniture, machinery or plant", head: "os", sec: "section 92(2)(g)", why: "The building can’t be let without them, so the whole rent is income from other sources (section 92(2)(g)), not house property." });
    return r;
  }

  // Income under a head for a part. b: does this part include the building; f: the furniture/plant.
  function income(head, amt, v, b, f, sublet, plantInt) {
    var rows = [], inc;
    if (head === "hp") {
      var nav = pos(amt - pos(v.mtax)), std = R(nav * HP30);
      rows.push(["Rent (taken as the annual value)", "", amt]);
      if (v.mtax > 0) rows.push(["Less municipal tax paid", "Section 21(3)", -pos(v.mtax)]);
      rows.push(["Less 30%", "Section 22(1)(a), whatever you spend", -std]);
      if (v.int > 0) rows.push(["Less loan interest", "Section 22(1)(b)", -pos(v.int)]);
      inc = amt - pos(v.mtax) - std - pos(v.int);
    } else {
      rows.push(["Rent or hire charges", "", amt]);
      if (sublet && v.paid > 0) rows.push(["Less rent you pay", "Section 93(1)(e)", -pos(v.paid)]);
      if (b && v.mtax > 0) rows.push(["Less municipal tax paid", head === "os" ? "Section 93(1)(c), via 28(1)(b)" : "Section 28(1)(b)", -pos(v.mtax)]);
      if (b && v.int > 0) rows.push(["Less loan interest", head === "os" ? "Section 93(1)(e), see the notes" : "Business cost", -pos(v.int)]);
      if (b && !sublet && v.bdep > 0) rows.push(["Less depreciation on the building", "Section 33", -pos(v.bdep)]);
      if (f && v.fdep > 0) rows.push(["Less depreciation on furniture, machinery or plant", "Section 33", -pos(v.fdep)]);
      if (v.rep > 0) rows.push(["Less insurance and current repairs", head === "os" ? "Section 93(1)(c), via 28(1)(a) and (d)" : "Section 28(1)", -pos(v.rep)]);
      inc = amt - (sublet ? pos(v.paid) : 0) - (b ? pos(v.mtax) + pos(v.int) + (sublet ? 0 : pos(v.bdep)) : 0) - (f ? pos(v.fdep) : 0) - pos(v.rep);
      if (plantInt && v.int > 0) { rows.push(["Less loan interest", head === "os" ? "Section 93(1)(e), see the notes" : "Business cost", -pos(v.int)]); inc -= pos(v.int); }
    }
    rows.push([inc < 0 ? "Loss" : "Income", NAME[head], R(inc)]);
    return { inc: R(inc), rows: rows };
  }

  TB.tool({
    calc: function (v) {
      var d = decide(v), parts = d.parts, what = v.what || "bldg", own = (v.own || "own") === "own";
      var heads = {};
      parts.forEach(function (p) { heads[p.head] = 1; });
      var n = { hp: heads.hp ? 1 : 0, os: heads.os ? 1 : 0, biz: heads.biz ? 1 : 0, parts: parts.length, unsettled: d.unsettled ? 1 : 0 };
      var hl = parts.map(function (p) { return NAME[p.head].charAt(0).toLowerCase() + NAME[p.head].slice(1); });
      var verdict = parts.length > 1
        ? "Split: <em>" + NAME[parts[0].head] + "</em> and <em>" + hl[1] + "</em>"
        : (d.unsettled ? "Most likely <em>" + hl[0] + "</em>, but unsettled" : "<em>" + NAME[parts[0].head] + "</em>");
      var sub = parts.map(function (p) { return p.why; }).join(" ");
      var notes = d.notes.slice(), work = [];
      parts.forEach(function (p) { work.push([p.what, NAME[p.head] + ": " + p.sec, ""]); });
      if (d.unsettled) {
        work.push(["The other view", NAME[d.alt.head] + ". " + d.alt.why, ""]);
        notes.unshift("Unsettled: " + d.alt.why + " Ask a chartered accountant before you file.");
      }
      if (v.ownuse && what !== "plant") notes.push(own
        ? "The part you use for your own business or profession has no house property income (section 20(2)), as long as that business’s profits are taxed. Claim its municipal tax, insurance, repairs and depreciation in the business, a fair share if only part is used (section 28(2))."
        : "The part you use for your own business: the rent you pay for it is a business cost (section 28(1)(c)).");

      // deductions and the calculator, head by head
      var seen = {}, dlist = [];
      parts.concat(d.unsettled ? [{ head: d.alt.head }] : []).forEach(function (p) {
        if (seen[p.head]) return; seen[p.head] = 1;
        dlist.push("<li><b>" + NAME[p.head] + ".</b> " + DED[p.head] + " Use the " + CALC[p.head] + ".</li>");
      });
      var html = "<h3>What you can deduct, and where to work out the tax</h3><ul>" + dlist.join("") + "</ul>";

      var out = { verdict: verdict, sub: sub, n: n, work: work, html: html, notes: notes };
      var rent = pos(v.rent);
      if (rent > 0) {
        var sublet = !own, b = what !== "plant", f = what !== "bldg";
        if (parts.length > 1) {
          var fr = Math.min(pos(v.frent), rent), br = rent - fr;
          if (!(v.frent > 0)) notes.push("Enter the part of the rent for the furniture, machinery or plant to split it; until then the whole rent is shown under house property.");
          var p1 = income("hp", br, v, true, false, false), p2 = income(parts[1].head, fr, v, false, true, false, false);
          out.rows = [["Building’s share of the rent", br], [NAME.hp, p1.inc], ["Share for the furniture, machinery or plant", fr], [NAME[parts[1].head], p2.inc]];
          n.hpInc = p1.inc; n[parts[1].head + "Inc"] = p2.inc;
          work = work.concat(p1.rows, p2.rows);
        } else {
          var main = income(parts[0].head, rent, v, b, f, sublet, !b);
          n[parts[0].head + "Inc"] = main.inc;
          out.rows = [["Rent or hire charges", rent], [NAME[parts[0].head], main.inc]];
          work = work.concat(main.rows);
          if (d.unsettled && !d.alt.split) {
            var alt = income(d.alt.head, rent, v, b, f, false, !b);
            n.altInc = alt.inc;
            out.cmp = [{ label: NAME[parts[0].head] + " (this page’s answer)", value: main.inc, rows: main.rows.slice(1, -1).map(function (x) { return [x[0], x[2]]; }) },
              { label: NAME[d.alt.head] + " (the other view)", value: alt.inc, rows: alt.rows.slice(1, -1).map(function (x) { return [x[0], x[2]]; }) }];
          }
        }
        if (heads.os && v.int > 0) notes.push("Interest on a loan for an asset let under other sources is shown as a cost spent wholly to earn the income (section 93(1)(e)); section 93(1)(c) names only insurance, municipal tax, repairs and depreciation. Keep the loan papers.");
        if (heads.hp || (d.unsettled && d.alt.head === "hp")) notes.push("House property: the annual value is the higher of the rent and what the building could reasonably fetch (section 21); this page takes the rent you entered.");
        out.hint = "These are incomes under each head, not tax. Add them to your other income in the calculator named above.";
      } else {
        out.hint = "Add your figures for the year to see the income under " + (parts.length > 1 || d.unsettled ? "each head." : "this head.");
      }
      out.work = work;
      out.next = "<p class=\"nx\"><b>Next:</b> " + parts.map(function (p) { return CALC[p.head]; }).filter(function (x, i, s) { return s.indexOf(x) === i; }).join(" · ") + " · " + a("income-heads-finder", "income heads finder") + "</p>";
      out.text = T.strip(verdict) + ". " + T.strip(sub);
      out.share = "My letting income is " + T.strip(verdict).toLowerCase() + ".";
      return out;
    }
  });
})();
