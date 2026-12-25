/* Is my farmland a capital asset? A checker: it works out no tax. Income-tax Act, 2025, section 2(22)(iii) (the old
   2(14)(iii)), Gazette pages 5 to 6: agricultural land in India is not a capital asset unless it is
   (A) inside a municipality or cantonment board with a population of not less than ten thousand, or
   (B) within the distance in the Table, "measured aerially" from the local limits of such a municipality or board,
       "not being more than": population more than 10000 and up to 100000, two kilometres; more than 100000 and up to
       1000000, six kilometres; more than 1000000, eight kilometres.
   Explanation (C): population is from the last preceding census published before the first day of the tax year.
   So a town of exactly 10,000 counts for land inside it (not less than ten thousand) but has no distance band (more
   than 10000), and land exactly on the band's edge (2, 6 or 8 km) is within it, so a capital asset. */
(function () {
  var T = TB.T;
  var BANDS = [[100000, 2], [1000000, 6], [Infinity, 8]];   // [population up to, km]; the bands start above 10,000
  var MIN_IN = 10000, MIN_BAND = 10000;

  // Distance band for a town of population p, in km; 0 when the town has no band (10,000 people or fewer).
  function band(p) {
    if (!(p > MIN_BAND)) return 0;
    for (var i = 0; i < BANDS.length; i++) if (p <= BANDS[i][0]) return BANDS[i][1];
    return 0;
  }
  function num(n) { return Math.round(n).toLocaleString("en-IN"); }
  function km(d) { return (Math.round(d * 100) / 100) + " km"; }

  // v: { inside: "yes"|"no", rows: [{ pop, dist, popGiven, distGiven }] }. The first row is the town the land is in when inside is "yes".
  function check(v) {
    var inside = v.inside === "yes", rows = v.rows || [], used = [], hit = null, why = [];
    for (var i = 0; i < rows.length; i++) {
      var r = rows[i], first = inside && i === 0;
      if (!r.popGiven && !r.distGiven) continue;
      if (!r.popGiven) return { empty: true, sub: "Enter the population of town " + (i + 1) + "." };
      if (!first && !r.distGiven) return { empty: true, sub: "Enter the distance from the limits of town " + (i + 1) + ", in kilometres." };
      if (r.pop < 0 || (!first && r.dist < 0)) return { error: "Population and distance can’t be negative." };
      var d = first ? 0 : r.dist, b = band(r.pop), t = { i: i + 1, pop: r.pop, dist: d, inside: first, band: b, cap: false, line: "" };
      if (first) {
        t.cap = r.pop >= MIN_IN;
        t.line = "The land is inside a municipality or cantonment board of " + num(r.pop) + " people: " +
          (t.cap ? "10,000 or more, so the land is a capital asset." : "fewer than 10,000, so being inside it does not make the land a capital asset.");
      } else if (!b) {
        t.line = "Town of " + num(r.pop) + " people: 10,000 or fewer, so it has no distance band.";
      } else {
        t.cap = d <= b;
        t.line = "Town of " + num(r.pop) + " people: the band is " + b + " km. The land is " + km(d) + " away, " +
          (t.cap ? (d === b ? "exactly on the edge, which counts as within it" : "within it") : "beyond it") + ".";
      }
      if (t.cap && !hit) hit = t;
      used.push(t);
    }
    if (!used.length) return { empty: true, sub: inside ? "Enter the population of the town the land is in." : "Enter the population of the nearest town and the distance from its limits." };
    if (inside && !(rows[0] && rows[0].popGiven)) return { empty: true, sub: "Enter the population of the town the land is in, as town 1." };
    used.forEach(function (t) { why.push(t.line); });
    return { cap: !!hit, hit: hit, towns: used, inside: inside, why: why };
  }
  TB.farmlandCheck = check;

  TB.tool({
    calc: function (v) {
      var rows = T.list(v, "town").map(function (o) {
        var g = v._given || {};
        return { pop: +o.pop || 0, dist: +o.dist || 0, popGiven: !!g["pop_" + o._i], distGiven: !!g["dist_" + o._i] };
      });
      var r = check({ inside: v.inside, rows: rows });
      if (r.empty) return { empty: true, emptySub: r.sub };
      if (r.error) return { empty: true, emptySub: r.error, error: r.error, n: { error: 1 } };
      var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; }, vd, sub, nx;
      if (r.cap) {
        vd = "<em>A capital asset</em>: the gain on selling it is taxed";
        sub = r.hit.inside ? "The land is inside a municipality or cantonment board of 10,000 or more people."
          : "The land is within " + r.hit.band + " km of the limits of a town of " + num(r.hit.pop) + " people.";
        nx = "<p class=\"nx\"><b>Next:</b> work out the gain with the " + a("property-capital-gains-calculator", "property capital gains calculator") +
          ". If you or your parents farmed the land for the 2 years before the sale, buying other farmland can save the tax: " +
          a("section-54b-agricultural-land", "farmland into farmland (54B, now section 83)") + ". See also the " + a("capital-gains-exemption-calculator", "capital gains exemption calculator") + ".</p>";
      } else {
        vd = "<em>Not a capital asset</em>: no capital gains tax on the sale";
        sub = "On what you entered, no town of more than 10,000 people is close enough, so the land is rural agricultural land.";
        nx = "<p class=\"nx\"><b>Next:</b> read the guide " + a("rural-agricultural-land", "Selling rural farmland is not taxed at all") +
          " for the papers to keep. Income from farming the land is a separate question: " + a("agricultural-income-tax-calculator", "agricultural income tax calculator") + ".</p>";
      }
      var table = { head: ["Town", "Population", "Distance from its limits", "Band", "Makes it a capital asset?"],
        rows: r.towns.map(function (t) {
          return { cls: t.cap ? "hi" : "", cells: ["Town " + t.i + (t.inside ? " (land inside it)" : ""), num(t.pop), t.inside ? "Inside" : km(t.dist),
            t.inside ? (t.pop >= MIN_IN ? "Inside, 10,000 or more" : "Inside, under 10,000") : t.band ? "Up to " + t.band + " km" : "None", t.cap ? "Yes" : "No"] };
        }) };
      var text = (r.cap ? "Farmland: a capital asset, the sale is taxed. " : "Farmland: not a capital asset, no capital gains tax. ") + r.why.join(" ");
      return {
        verdict: vd, sub: sub,
        table: table,
        work: [["Inside a town?", r.inside ? "Land inside a municipality or cantonment board is a capital asset if it has 10,000 people or more" : "Outside every municipality and cantonment board", ""],
          ["Distance bands", "Within 2 km of a town of more than 10,000 and up to 1 lakh people, 6 km of one up to 10 lakh, 8 km of a bigger one, measured as the crow flies from its limits", ""]]
          .concat(r.towns.map(function (t) { return ["Town " + t.i, t.line, ""]; })),
        hint: "Information, not advice. The answer is only as good as the population and distance you enter: check every municipality and cantonment board within 8 km, not just the nearest, and keep a distance certificate from the revenue office if you can get one.",
        notes: ["Population is from the last census whose figures were published before the tax year began (1 April 2026 for a sale in tax year 2026-27).",
          "This covers agricultural land in India. Land that is not agricultural land is a capital asset wherever it is; whether land is agricultural depends on its records and use, which this page does not check."],
        next: nx,
        n: { cap: r.cap ? 1 : 0, towns: r.towns.length, band: r.hit ? r.hit.band : 0, inside: r.hit && r.hit.inside ? 1 : 0 },
        text: text,
        csv: [["Town", "Population", "Distance (km)", "Band (km)", "Capital asset?"]].concat(r.towns.map(function (t) {
          return ["Town " + t.i + (t.inside ? " (inside)" : ""), t.pop, t.inside ? 0 : t.dist, t.band, t.cap ? "Yes" : "No"];
        })).concat([[], ["Result", r.cap ? "Capital asset: taxed" : "Not a capital asset"]])
      };
    }
  });
})();
