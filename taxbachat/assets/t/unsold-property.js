/* Unsold property rent value calculator: section 21(5) of the Income-tax Act, 2025 (old 23(5)), as the Finance Act,
   2026, section 37 amended it ("nil up to"). A unit held as stock-in-trade and not let at any time in a tax year has
   nil annual value up to two years from the end of the financial year in which the completion certificate is
   obtained: read here as the certificate year and the next two, so the first year taxed is the certificate year + 3.
   After that, or in a year it is let, its annual value is the rent it could fetch (21(1)), less municipal tax paid
   (21(3)), less 30% (22(1)(a)). Tax: the extra tax on that income over the owner's other income, at the 2026-27 rates:
   TB.tax.ENTITY for a company or firm (surcharge with marginal relief, then cess, as startup-holiday.js), TB.tax.compute
   for an individual or HUF. */
(function () {
  var T = TB.T, M = T.money, R = Math.round;
  var NOW = 2026, LAST = 2030;
  var yr = function (y) { return y + "-" + String(y + 1).slice(2); };
  var span = function (a, b) { return a === b ? yr(a) : yr(a) + " to " + yr(b); };

  function withSur(x, rate, sur) {
    if (!(x > 0)) return 0;
    var base = function (z) { return z * rate; };
    var surAt = function (y) { var s = 0; sur.forEach(function (l) { if (y > l[0]) s = l[1]; }); return s; };
    var tot = base(x) * (1 + surAt(x));
    sur.forEach(function (l) { if (l[0] > 0 && x > l[0]) tot = Math.min(tot, base(l[0]) * (1 + surAt(l[0])) + (x - l[0])); });
    return Math.round(tot * (1 + TB.tax.L.cess));
  }

  TB.tool({
    calc: function (v) {
      var E = TB.tax.ENTITY, g = v._given || {};
      if (!g.rent || !(v.rent > 0)) return { empty: true, emptySub: "Enter the rent each unit could fetch a month." };
      var stock = v.hold !== "inv";
      var cy = v.cy === "none" ? 0 : (+v.cy || 0);
      var units = g.units ? Math.floor(+v.units || 0) : 1;
      if (units < 1) return { empty: true, emptySub: "Enter how many unsold units there are, at least 1." };
      var letN = Math.max(0, Math.floor(+v.letN || 0)), letFrom = +v.letFrom || NOW;
      if (letN > units) return { empty: true, emptySub: "The units let can’t be more than the units you entered." };
      var other = Math.max(0, +v.other || 0), ent = v.ent || "co";

      var tax = function (x) {
        if (ent === "ind") return TB.tax.compute({ regime: v.reg === "old" ? "old" : "new", other: other, hp: x }).total;
        var e = ent === "firm" ? E.firm : ent === "co200" ? E.company200 : E.company;
        return withSur(other + x, e.rate, e.sur);
      };
      var base = tax(0);
      var extra = function (x) { return x > 0 ? tax(x) - base : 0; };

      var rentYr = R(v.rent * 12), mt = Math.min(Math.max(0, +v.mtax || 0), rentYr);
      var nilLast = stock && cy ? cy + 2 : 0;          // last tax year at nil value
      var first = stock && cy ? cy + 3 : NOW;           // first tax year taxed, while unlet
      var top = Math.max(LAST, Math.min(first, NOW + 6));
      var years = [];
      for (var y = NOW; y <= top; y++) {
        var nLet = letN && y >= letFrom ? letN : 0, nUn = units - nLet, nTax, status;
        if (!stock) { nTax = units; status = "Taxed: not stock-in-trade"; }
        else if (!cy) { nTax = nLet; status = nUn ? "No certificate yet: not worked out" : "Let: taxed"; }
        else if (y < cy) { nTax = nLet; status = nUn ? "Before the certificate: not worked out" : "Let: taxed"; }
        else if (y <= nilLast) { nTax = nLet; status = nLet ? "Nil for " + nUn + " unlet, " + nLet + " let taxed" : "Nil value"; }
        else { nTax = units; status = nLet ? "Taxed (" + nLet + " let)" : "Taxed: nil period over"; }
        var av = rentYr * nTax, m = mt * nTax, nav = av - m, std = R(nav * 0.3), inc = nav - std;
        years.push({ y: y, status: status, av: av, mt: m, std: std, inc: inc, tax: extra(inc) });
      }
      var y0 = years[0], firstRow = null;
      years.forEach(function (r) { if (!firstRow && r.y >= first && r.inc > 0) firstRow = r; });

      var verdict, sub, hints = [], notes = [];
      if (!stock) {
        verdict = "No nil period: each unit is <em>taxed on the rent it could fetch</em>";
        sub = "Section 21(5) covers only property held as stock-in-trade. In 2026-27 the units’ income from house property is " +
          M(y0.inc) + ", adding about " + M(y0.tax) + " to your tax.";
        hints.push("<b>Held as an investment.</b> Up to two homes you live in, or can’t live in, can be taken at nil value (section 21(6)); the rest are taxed on the rent they could fetch. The multiple properties calculator works out the choice.");
      } else if (!cy) {
        verdict = "The two years <em>haven’t started</em>";
        sub = "The nil value runs up to two years from the end of the tax year in which you get the completion certificate. Get it in 2026-27 and it runs up to 31 March 2029; the units are taxed from 2029-30 if still unsold and unlet.";
        hints.push("<b>Before the certificate.</b> Whether a finished building without a completion certificate has a rent value depends on the facts, such as whether it can be let. This calculator doesn’t work out those years; ask your chartered accountant.");
      } else if (nilLast >= NOW) {
        verdict = "Nil annual value up to <em>31 March " + (cy + 3) + "</em>";
        sub = "Unlet units carry no house property income for " + span(Math.max(cy, NOW), nilLast) + (cy < NOW ? " (and from " + yr(cy) + " before that)" : "") + ". " +
          (firstRow ? "From " + yr(firstRow.y) + ", while unsold and unlet, they bring income of " + M(firstRow.inc) + " a year, adding about " + M(firstRow.tax) + " of tax at 2026-27 rates." : "");
      } else {
        verdict = "The nil period ended on <em>31 March " + (cy + 3) + "</em>";
        sub = "In 2026-27 the unsold units bring income from house property of " + M(y0.inc) + ", adding about " + M(y0.tax) + " to your tax.";
      }
      if (letN) hints.push("<b>Let units.</b> A unit let at any time in a tax year loses the nil value for that year and is taxed on the higher of the rent it could fetch and the rent received. Here the " + letN + " let unit" + (letN > 1 ? "s are" : " is") + " taken at the rent you entered from " + yr(letFrom) + "; the rental income tax calculator handles vacancy and actual rent.");
      if (stock && cy && cy > NOW) notes.push("Certificate expected in " + yr(cy) + ": the years before it are not worked out here.");
      notes.push("“Nil up to two years from the end of the financial year” is read as the certificate year and the next two, as under the old section 23(5). The Finance Act, 2026 changed “nil for” to “nil up to” without explaining the effect: confirm with your chartered accountant.");
      notes.push("Tax is the extra tax on this income over your other income of " + M(other) + ", at the 2026-27 rates" + (ent === "ind" ? " in the " + (v.reg === "old" ? "old" : "new") + " regime" : "") + ". Later years’ rates may differ.");
      notes.push("Interest on project loans is left out: a builder usually adds it to the cost of the units.");

      var table = { head: ["Tax year", "Status", "Annual value", "Less municipal tax", "Less 30%", "Income", "Extra tax"],
        rows: years.map(function (r) {
          return { cls: firstRow && r === firstRow ? "hi" : "", cells: [yr(r.y), r.status, r.av, -r.mt, -r.std, r.inc, r.tax] };
        }) };
      var csv = [["Tax year", "Status", "Annual value", "Municipal tax", "30%", "Income", "Extra tax"]];
      years.forEach(function (r) { csv.push([yr(r.y), r.status, r.av, r.mt, r.std, r.inc, r.tax]); });

      var rows = [];
      if (stock && cy) rows.push(["Nil annual value up to", "31 March " + (cy + 3)], ["First tax year taxed, if unlet", yr(cy + 3)]);
      rows.push(["Income from house property, 2026-27", y0.inc], ["Extra tax, 2026-27", y0.tax]);
      if (firstRow && firstRow !== y0) rows.push(["Income a year from " + yr(firstRow.y), firstRow.inc], ["Extra tax a year from " + yr(firstRow.y), firstRow.tax]);

      var work = [["Rent it could fetch, a unit", M(v.rent) + " × 12", rentYr]];
      if (mt) work.push(["Less municipal tax, a unit", "Paid by you in the year (21(3))", -mt]);
      work.push(["Less 30%", "Of what is left (22(1)(a))", -R((rentYr - mt) * 0.3)]);
      work.push(["Income a unit in a taxed year", "", (rentYr - mt) - R((rentYr - mt) * 0.3)]);

      return {
        verdict: verdict, sub: sub, rows: rows, table: table, work: work, hint: hints.join(" "), notes: notes,
        n: { nilTo: stock && cy ? cy + 3 : 0, first: firstRow ? firstRow.y : 0, inc: y0.inc, tax: y0.tax,
          incFirst: firstRow ? firstRow.inc : 0, taxFirst: firstRow ? firstRow.tax : 0, years: years.length },
        share: T.strip(verdict) + ". " + T.strip(sub),
        csv: csv
      };
    }
  });
})();
