/* Retirement lump sum relief: section 157(1) of the Income-tax Act, 2025 (old section 89) by rule 73(1) of the
   Income-tax Rules, 2026, Table Sl. No. 2 to 5: Relief = lump sum x (R1 - RAvg), if R1 exceeds RAvg. R1 is this year's
   average rate of tax with the lump sum; RAvg the average of the earlier years' rates, each year's income increased by
   one half (gratuity, 5 to under 15 years: two years) or one third (gratuity 15 years or more, compensation, commuted
   pension: three years) of the lump sum. Section 157(2): none where the VRS deduction (s.19(1) Table Sl. No. 12) was
   claimed. Tax is TB.tax.compute for each year, before the 4% cess. See tools/lumpsum_relief.py for the quotes. */
(function () {
  var T = TB.T, M = T.money;
  var YRS = ["2026-27", "2025-26", "2024-25", "2023-24"];
  var KIND = { grat: "gratuity", comp: "compensation", comm: "commuted pension" };

  // Tax before cess, on total income as typed (no standard deduction: the income is already after it).
  function pre(year, rg, age, inc) {
    inc = Math.max(0, inc);
    var r = TB.tax.compute({ regime: rg, year: year, age: Math.max(0, age), other: inc, std: 0 });
    return r.total - r.cess;
  }
  function pct(x) { return (Math.round(x * 100000) / 1000).toFixed(3) + "%"; }

  TB.tool({
    calc: function (v) {
      var g = v._given || {}, kind = KIND[v.kind] ? v.kind : "grat", G = v.amt || 0, yrs = v.yrs || 0, unex = v.unex || 0;
      if (!G) return { empty: true, emptySub: "Enter the taxable part of the lump sum." };
      if (kind !== "comm" && !g.yrs) return { empty: true, emptySub: "Enter your years of service." };
      var what = KIND[kind], n = { relief: 0, saving: 0, ok: 0 }, no = [];

      if (v.vrs) no.push(["vrs", "Voluntary retirement deduction claimed", "Section 157(2): no relief on income on which the deduction " +
        "under section 19(1) Table Sl. No. 12 (old 10(10C)) has been claimed, for such or any other tax year."]);
      if (kind === "grat" && yrs < 5) no.push(["svc", "Under five years of service", "Rule 73 covers gratuity for past service of five " +
        "years or more (Table Sl. No. 2 and 3). For other receipts, rule 73(2) says the Board may allow relief as it deems fit."]);
      if (kind === "comp" && yrs < 3) no.push(["svc", "Under three years of continuous service", "Rule 73 Table Sl. No. 4 needs " +
        "continuous service for not less than three years."]);
      if (kind === "comp" && unex < 3) no.push(["unex", "Under three years of the term left", "Rule 73 Table Sl. No. 4 needs the " +
        "unexpired portion of the term of employment to be not less than three years."]);

      var item = kind === "grat" ? (yrs >= 15 ? 3 : 2) : kind === "comp" ? 4 : 5;
      var back = item === 2 ? 2 : 3, share = G / back, age = v.age || 0;
      var rg = function (k) { return v["rg" + k] === "old" ? "old" : "new"; };
      var inc1 = v.inc1 || 0, ti1 = inc1 + G;
      var t1 = pre(YRS[0], rg(1), age, ti1), r1 = ti1 > 0 ? t1 / ti1 : 0;
      var rows = [], sum = 0, blank = [];
      for (var k = 2; k <= back + 1; k++) {
        var inc = v["inc" + k] || 0, ti = inc + share, t = pre(YRS[k - 1], rg(k), age - (k - 1), ti), r = ti > 0 ? t / ti : 0;
        if (!g["inc" + k]) blank.push(YRS[k - 1]);
        sum += r;
        rows.push({ cells: [YRS[k - 1] + (rg(k) === "old" ? " (old)" : ""), inc, Math.round(share), ti, Math.round(t), pct(r)] });
      }
      var ravg = sum / back, diff = r1 - ravg;
      var relief = no.length ? 0 : Math.max(0, G * diff);
      relief = Math.round(relief);
      var saving = Math.round(relief * 1.04);
      n.relief = relief; n.saving = saving; n.item = item; n.back = back; n.ok = no.length ? 0 : 1;
      n.r1 = Math.round(r1 * 1e6) / 1e6; n.ravg = Math.round(ravg * 1e6) / 1e6; n.tax1 = Math.round(t1);
      no.forEach(function (x) { n["no_" + x[0]] = 1; });

      var tableRows = [{ cells: [YRS[0] + (rg(1) === "old" ? " (old)" : "") + ", this year", inc1, G, ti1, Math.round(t1), pct(r1)] }].concat(rows);
      var work = [
        ["Rule 73 Table item", what + (item === 2 ? ", 5 to under 15 years: two earlier years, half each" : item === 3 ? ", 15 years or more: three earlier years, a third each" : ": three earlier years, a third each"), "Sl. No. " + item],
        ["R1: average rate in 2026-27", "Tax " + M(Math.round(t1)) + " ÷ income " + M(ti1), pct(r1)]];
      rows.forEach(function (r, i) {
        work.push(["R" + (i + 2) + ": average rate in " + r.cells[0], "Income " + M(r.cells[1]) + " + " + (back === 2 ? "half" : "a third") +
          " of the lump sum " + M(r.cells[2]) + "; tax " + M(r.cells[4]), r.cells[5]]);
      });
      work.push(["RAvg", "Average of the " + back + " earlier rates", pct(ravg)],
        ["R1 − RAvg", diff > 0 ? "R1 is higher" : "R1 is not higher: no relief", pct(diff)],
        ["Relief", no.length ? "Not eligible" : M(G) + " × (R1 − RAvg), never below nil", relief],
        ["Saving with cess", "Relief plus 4% cess on it", saving]);

      function list(xs) { return "<ul class=\"lsr-r\">" + xs.map(function (x) { return "<li><b>" + x[1] + "</b>: " + x[2] + "</li>"; }).join("") + "</ul>"; }
      var html = "";
      if (no.length) html += "<p><b>Why not eligible</b></p>" + list(no) + "<p><small>The average-rate working below is shown for reference only.</small></p>";
      else if (relief > 0) html += "<p><b>Form 39 first.</b> Rule 73(3): furnish Form 39 on or before the due date of your return " +
        "(section 263(1)(c)), then claim the relief in the return. Rule 73(4): an employee of the Government, a company, a co-operative " +
        "society, a local authority, a university or a similar body may give Form 39 to the employer, who can then allow for the relief " +
        "when deducting tax on salary (section 392(1)).</p>";
      else html += "<p>This year's average rate is not higher than the earlier years' average, so rule 73 gives no relief and Form 39 will not help.</p>";
      if (blank.length) html += "<p><small>No income entered for " + blank.join(", ") + ": taken as nil. Enter the total income you filed for each year.</small></p>";

      var verdict = no.length ? "<em>Not eligible</em> for rule 73 relief" :
        relief > 0 ? "Your relief: <em>" + M(relief) + "</em>" : "No relief: <em>nil</em>";
      var sub = no.length ? (no.length === 1 ? "One condition is" : no.length + " conditions are") + " not met for relief on the " + what + "." :
        relief > 0 ? "About " + M(saving) + " less tax with cess, if you file Form 39 before your return. R1 " + pct(r1) + " against RAvg " + pct(ravg) + "." :
        "R1 " + pct(r1) + " is not above RAvg " + pct(ravg) + ".";
      return {
        verdict: verdict,
        sub: sub,
        html: html,
        table: { head: ["Year", "Income", "Lump sum added", "Total income", "Tax before cess", "Average rate"], rows: tableRows },
        work: work,
        hint: "Information, not advice. Method from rule 73 of the Income-tax Rules, 2026 under section 157 of the Income-tax Act, 2025. " +
          "Average rates use tax before cess from this site's slab data; your age is taken one year lower for each earlier year. Nothing you enter leaves this browser.",
        notes: ["Enter only the taxable part of the lump sum; the tax-free part under section 19 is not part of total income.",
          "Rule 73 does not say how a part year of service counts, or whether the average rate includes cess: check Form 39 before filing."],
        n: n,
        csv: [["Year", "Income", "Lump sum added", "Total income", "Tax before cess", "Average rate"]].concat(tableRows.map(function (r) { return r.cells; }))
      };
    }
  });
})();
