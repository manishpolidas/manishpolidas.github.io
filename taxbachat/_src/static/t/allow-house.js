/* Rent-free accommodation perquisite: the taxable value of a house, flat or hotel your employer gives you under
   rule 15(2) of the Income-tax Rules, 2026 (Table I; the cap in 15(2)(d) and (g); furniture in 15(2)(e)), and the
   extra tax it costs in each regime. Uses TB.allow from allow-common.js and the Cost Inflation Index from cii.js. */
(function () {
  var T = TB.T, A = TB.allow, R = Math.round, M = T.money;
  var TY = 2026; // tax year 2026-27, the year this page values
  var PCT = { "40": 0.1, "15": 0.075, oth: 0.05 };
  var BAND = { "40": "a city of over 40 lakh people (2011 census)", "15": "a city of 15 to 40 lakh people (2011 census)", oth: "a smaller city or elsewhere" };
  var LEASE = 0.1, HOTEL = 0.24, FURN = 0.1;
  var fyName = function (y) { return y + "-" + String(y + 1).slice(2); };

  TB.tool({
    render: function (r, v) { A.toggle(v); },
    calc: function (v) {
      var mo = v._given.months ? v.months : 12;
      if (!(mo > 0) || mo > 12) return { empty: true, emptySub: "Months you lived in it should be from 1 to 12." };
      var govt = v.emp === "govt", kind = v.kind === "lease" || v.kind === "hotel" ? v.kind : "own";
      var pop = PCT[v.pop] ? v.pop : "40", fr = mo / 12, salP = R(v.sal * fr), part = mo < 12 ? " for " + (+mo.toFixed(1)) + " months" : "";
      var how = [], base = 0, raw = 0, why = "", capNote = "", cap = 0;

      if (kind === "hotel" && v.t15) {
        why = "A hotel stay of 15 days or less in all, on a transfer to a new posting, isn’t valued as a perk (rule 15(2), Table I, serial 3).";
      } else if (govt && kind !== "hotel") {
        if (!v.lic) return { empty: true, emptySub: "Enter the licence fee your government sets for the house. Your office or the estate department can tell you." };
        raw = v.lic;
        how.push(["Licence fee", "Set by the government for the house", v.lic]);
      } else {
        if (!v.sal) return { empty: true, emptySub: "Enter your salary a year, as rule 15 counts it." };
        if (mo < 12) how.push(["Salary for the months you lived there", M(v.sal) + " × " + (+mo.toFixed(1)) + " ÷ 12", salP]);
        if (kind === "own") {
          raw = R(PCT[pop] * salP);
          how.push([T.pct(PCT[pop], 1) + " of salary", "A house the employer owns, in " + BAND[pop], raw]);
        } else if (kind === "lease") {
          if (!v.lease) return { empty: true, emptySub: "Enter the rent your employer pays for the house." };
          var tenL = R(LEASE * salP);
          raw = Math.min(v.lease, tenL);
          how.push(["Rent the employer pays", "", v.lease], [T.pct(LEASE, 1) + " of salary", "", tenL],
            ["The lower of the two", "A house the employer leases", raw]);
        } else {
          var h24 = R(HOTEL * salP);
          raw = v.hotel ? Math.min(v.hotel, h24) : h24;
          if (v.hotel) how.push(["Hotel charges", "", v.hotel]);
          how.push([T.pct(HOTEL, 1) + " of salary", "", h24]);
          if (v.hotel) how.push(["The lower of the two", "", raw]);
        }
      }
      if (!why) {
        base = Math.max(0, raw - v.rent);
        if (v.rent) how.push(["Less the rent you pay", "", -Math.min(v.rent, raw)]);
        // the cap: a house a non-government employer owns or leases, given to you for more than one year
        if (!govt && kind !== "hotel") {
          var fy0 = +v.fy || TY, fy = Math.max(2023, Math.min(TY, fy0));
          if (fy < TY && TB.CII[fy] && TB.CII[TY]) {
            if (v.v1) {
              cap = R(v.v1 * TB.CII[TY] / TB.CII[fy]);
              how.push(["Cap: first-year value × index", M(v.v1) + " in " + fyName(fy) + " × " + TB.CII[TY] + " ÷ " + TB.CII[fy], cap]);
              if (base > cap) { how.push(["The house, capped", "", cap]); base = cap; }
              else capNote = "The cap of " + M(cap) + " doesn’t bite: your value is under it.";
            } else capNote = "You have had the house since " + fyName(fy) + ": enter its value in that year to apply the cap, which can lower the value.";
          }
        }
        if (how.length) how.push(["The house", "", base]);
      }

      var furn = 0, fRaw = 0;
      if (!why && kind !== "hotel") {
        if (v.fhow === "hire") { fRaw = v.fhire; if (fRaw) how.push(["Furniture hire charges", "", fRaw]); }
        else { fRaw = R(FURN * v.fcost * fr); if (fRaw) how.push(["Furniture", T.pct(FURN, 1) + " a year of its cost " + M(v.fcost) + part, fRaw]); }
        furn = Math.max(0, fRaw - v.fpaid);
        if (fRaw && v.fpaid) how.push(["Less what you pay for the furniture", "", -Math.min(v.fpaid, fRaw)]);
      }
      var V = base + furn;
      if (how.length && !why) how.push(["Taxable value", "Added to your salary", V]);

      var t = null, gross = v.gross || v.sal;
      if (gross) {
        var o = { salary: gross, other: v.other, age: v.age };
        var b0 = A.both(o, v.ded), b1 = A.both(Object.assign({}, o, { salary: gross + V }), v.ded);
        t = { n0: b0["new"].total, n1: b1["new"].total, o0: b0.old.total, o1: b1.old.total };
        t.n = t.n1 - t.n0; t.o = t.o1 - t.o0;
      }

      var verdict = V ? "The house adds <em>" + M(V) + "</em> to your taxable salary" : "<em>" + M(0) + "</em>: the house isn’t taxed as a perk";
      var sub = why || (V ? (t ? "Extra tax: " + M(t.n) + " in the new regime, " + M(t.o) + " in the old." : "Add your salary to see the tax it costs.") :
        "The rent you pay covers the value, so nothing is added.");
      var hint = capNote;
      if (V && v.rent < raw && !why) hint += (hint ? " " : "") + "Each rupee of rent you pay your employer, up to the value, takes a rupee off it.";

      return {
        verdict: verdict, sub: sub,
        cmp: t && V ? [
          { label: "New regime: extra tax", value: t.n, win: t.n <= t.o, rows: [["Tax without the house", t.n0], ["With it", t.n1]] },
          { label: "Old regime: extra tax", value: t.o, win: t.o < t.n, rows: [["Tax without the house", t.o0], ["With it", t.o1]] }
        ] : null,
        rows: [["Taxable value for the year", V], base !== V ? ["The house", base] : null, furn ? ["Furniture", furn] : null,
          t ? ["Extra tax, new regime", t.n] : null, t ? ["Extra tax, old regime", t.o] : null],
        hint: hint,
        work: how.concat(t ? [["Tax without the house, new regime", "", t.n0], ["With it", "", t.n1], ["Tax without the house, old regime", "", t.o0], ["With it", "", t.o1]] : []),
        notes: ["The house is valued the same way in both regimes; only the tax on it differs.",
          why || "These are the values in rule 15(2) of the Income-tax Rules, 2026. The city bands use the 2011 census; salary is the salary rule 15(8)(k) counts, for the months you lived there."],
        n: { value: V, house: base, furn: furn, cap: cap, extraNew: t ? t.n : 0, extraOld: t ? t.o : 0 },
        share: V ? "The house from my employer adds " + M(V) + " a year to my taxable salary." : "The house from my employer isn’t taxed as a perk.",
        csv: [["Item", "How", "Amount"]].concat(how.map(function (h) { return [h[0], T.strip(h[1]), h[2]]; }),
          t ? [["Extra tax, new regime", "", t.n], ["Extra tax, old regime", "", t.o]] : [])
      };
    }
  });
})();
