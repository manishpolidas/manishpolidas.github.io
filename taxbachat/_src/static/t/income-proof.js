/* Income proof pack: the user's own figures from their returns, year by year, with the change each year, the papers
   to attach and a cover letter marked as prepared by the taxpayer. Year labels from tools/income_proof_pack.py. */
(function () {
  var T = TB.T, D = T.data(), esc = TB.esc;
  var ul = function (a) { return '<ul class="ip-l">' + a.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>"; };
  var pctTxt = function (x) { return (x > 0 ? "+" : "") + (x * 100).toFixed(1).replace(/\.0$/, "") + "%"; };

  var cfg = {
    calc: function (v) {
      var seen = {}, dup = 0, list = [];
      T.list(v, "yr").forEach(function (r) {
        if (!r.inc || !D.labels[r.yr]) return;
        if (seen[r.yr]) { dup = 1; return; }
        seen[r.yr] = 1; list.push({ yr: r.yr, inc: r.inc, tax: r.tax || 0 });
      });
      if (!list.length) return { empty: true, emptySub: "Add the gross total income from at least one return you filed." };
      list.sort(function (a, b) { return a.yr < b.yr ? -1 : 1; });
      var n = { years: list.length, total: 0, avg: 0, last: list[list.length - 1].inc, first: list[0].inc, yoy: 0, cagr: 0, gaps: 0 };
      var trows = [], csv = [["Year", "Gross total income", "Tax paid", "Change from the year before"]];
      list.forEach(function (x, i) {
        n.total += x.inc;
        var p = list[i - 1], ch = "", y0 = +x.yr.slice(0, 4);
        if (p) {
          if (+p.yr.slice(0, 4) !== y0 - 1) n.gaps++;
          x.ch = (x.inc - p.inc) / p.inc; ch = pctTxt(x.ch);
        }
        trows.push([esc(D.labels[x.yr]), x.inc, x.tax, ch || "First year shown"]);
        csv.push([D.labels[x.yr], x.inc, x.tax, ch]);
      });
      n.avg = Math.round(n.total / list.length);
      if (list.length > 1) {
        n.yoy = Math.round(list[list.length - 1].ch * 1000) / 10;
        var span = +list[list.length - 1].yr.slice(0, 4) - +list[0].yr.slice(0, 4);
        n.cagr = span > 0 && n.first > 0 ? Math.round((Math.pow(n.last / n.first, 1 / span) - 1) * 1000) / 10 : 0;
      }
      var why = D.purposes[v.why] ? v.why : "visa", whyTxt = D.purposes[why].toLowerCase();
      var o = { n: n, csv: csv, notes: [] };
      o.table = { head: ["Year", "Gross total income", "Tax paid", "Change"], rows: trows, foot: ["Average", n.avg, "", ""] };
      o.rows = [["Years shown", String(n.years)], ["Latest year", n.last], ["Average a year", n.avg]];
      if (list.length > 1) o.rows.push(["Change in the latest year", pctTxt(n.yoy / 100)], ["Average yearly growth over the period", pctTxt(n.cagr / 100)]);

      // Papers to attach
      var docs = ["For each year: the return you filed and its acknowledgement (the ITR-V for returns under the 1961 Act), downloaded from the e-filing portal.",
        "For each year: Form 26AS or the AIS, which back up your TDS and the income reported about you.",
        "If salaried: Form 16 from each employer (Form No. 130 from tax year " + esc(D.cur) + "), and recent payslips."];
      if (why === "visa") docs.push("Bank statements for the period the embassy asks for, and proof of your job or business.", "Check the embassy’s own checklist for the number of years and whether it wants originals or copies.");
      if (why === "loan") docs.push("Bank statements for the period the lender asks for; if self-employed, the balance sheet and profit and loss account filed with the return.", "Ask the lender how many years of returns it needs and whether it wants a chartered accountant’s certificate.");
      if (why === "rent") docs.push("Recent payslips or the latest return, and an employer letter if the landlord asks. Share only what is needed: cover your PAN digits and account numbers where you can.");
      if (n.gaps) o.notes.push("A year is missing between the years you entered: the change shown for the year after the gap covers more than one year.");
      if (dup) o.notes.push("The same year was entered twice; only the first row for it is used.");
      var html = "<p><b>Papers to attach</b></p>" + ul(docs);

      // Cover letter, marked as the taxpayer's own statement
      var who = String(v.name || "").trim(), to = String(v.to || "").trim();
      var lines = ["PREPARED BY THE TAXPAYER. NOT A CERTIFICATE.", "", "To: " + (to || "[the embassy, bank or landlord]"), "",
        "Subject: Summary of my income as shown in my income-tax returns, for " + whyTxt, "",
        "I give below the gross total income and tax for each year, as shown in the returns I filed. Copies of the returns and their acknowledgements are attached.", ""];
      list.forEach(function (x) { lines.push(D.labels[x.yr] + ": gross total income " + T.money(x.inc) + ", tax " + T.money(x.tax) + (x.ch != null ? " (" + pctTxt(x.ch) + " on the year before)" : "")); });
      lines.push("", "This summary is my own statement and is not issued or verified by the Income Tax Department or a chartered accountant. The attached returns are the record.", "",
        "Signed: ______________________", (who || "[your name]"), "Date: ______________");
      var letter = lines.join("\n");
      html += '<p><b>Cover letter</b> <span class="ip-mark">(prepared by the taxpayer, not a certificate)</span>. Check every figure against your returns, then print, sign and date it.</p>' +
        '<div class="ip-letter" role="document">' + esc(letter) + "</div>";
      o.html = html;
      o.text = letter;
      o.verdict = "Average income of <em>" + T.money(n.avg) + "</em> over " + n.years + " year" + (n.years > 1 ? "s" : "");
      o.sub = list.length > 1 ? "Latest year " + T.money(n.last) + ", " + pctTxt(n.yoy / 100) + " on the year before." : "Add more years to show the change from year to year.";
      return o;
    }
  };
  TB.calc["income-proof-pack"] = cfg.calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "income-proof-pack") TB.tool(cfg);
})();
