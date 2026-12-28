/* Freelancer tax calculator: fees from Indian and foreign clients, with or without a salary. Profit under the 50%
   presumptive scheme (section 44ADA, now section 58) and from actual costs, tax in both regimes through TB.tax, TDS
   credit, advance tax, the GST registration limit, and what is left after tax. Profit and tax: TB.biz.freelance
   (biz-common.js, with TB.auditRule from audit-rule.js), shared with the freelancer rate calculator (biz-rate.js). */
(function () {
  var T = TB.T, B = TB.biz;
  var LOW_GST = { MN: 1, MZ: 1, NL: 1, TR: 1 };  // Manipur, Mizoram, Nagaland, Tripura: ₹10 lakh for services
  var regName = function (rg) { return rg === "new" ? "new regime" : "old regime"; };

  TB.tool({
    calc: function (v) {
      var n0 = function (x) { return Math.max(0, +x || 0); };
      var ind = n0(v.ind), abr = n0(v.abr), fees = ind + abr;
      if (!fees) return { empty: true, emptySub: "Enter your fees for " + TB.year() + " from clients in India, abroad, or both." };
      var age = +v.age || 0, sal = n0(v.sal), intr = n0(v.intr), ded = n0(v.ded);
      var rate = { "10": 0.1, "2": 0.02, "0": 0 }[v.tdsr] != null ? { "10": 0.1, "2": 0.02, "0": 0 }[v.tdsr] : 0.1;
      var tdsC = Math.round(ind * rate), tdsS = n0(v.saltds), paid = n0(v.paid);

      // Expenses for the actual-profit route.
      var sh = Math.min(100, n0(v.share)), rentW = Math.round(n0(v.rent) * sh / 100);
      var dRate = v.lapd === "late" ? 0.2 : 0.4, dep = Math.round(n0(v.lap) * dRate);
      var exp = rentW + n0(v.net) + dep + n0(v.soft) + n0(v.trav) + n0(v.othx);
      // Profit both ways and the tax on each: B.freelance in biz-common.js, shared with the freelancer rate calculator.
      var listed = v.prof !== "no", F = B.freelance({ fees: fees, exp: exp, listed: listed, cash: n0(v.cashr), age: age, sal: sal, other: intr, ded: ded });
      var actual = F.actual, share = F.share, plim = F.plim, ok = F.ok, pres = F.pres;
      var P = F.P, A = F.A, route = F.route, rb = F.rb, t = F.t;
      var taxP = F.taxP, taxA = F.taxA, tiA = F.tiA, exA = F.exA, auditA = F.auditA;

      var tds = tdsC + tdsS, due = t.total - tds - paid;
      var plan = B.advance(due, route === "pres");
      var keep = F.keep, extra = F.extra;

      var thr = LOW_GST[v.state] ? 1e6 : 2e6, gst = fees > thr;

      // Headline and the comparison.
      var hints = [], notes = [], work = [];
      var verdict = "You keep <em>" + T.money(keep) + "</em>";
      var sub = "Of " + T.money(fees + sal + intr) + " earned in " + TB.year() + ", after " + (exp ? T.money(exp) + " of costs and " : "") + T.money(t.total) +
        " of income tax " + (route === "pres" ? "on the 50% scheme" : "on your actual profit") + " in the " + regName(rb) + "." + (exp ? "" : " Your costs are not counted yet.");   // round-108 H19: the costs are in a fold
      var cmp;
      if (ok) {
        cmp = [
          { label: "50% scheme: tax", value: taxP, win: taxP <= taxA, rows: [["Profit taxed", pres], ["New regime", P["new"].total], ["Old regime", P.old.total], ["Books and audit", "Not needed"]] },
          { label: "Actual profit: tax", value: taxA, win: taxA < taxP, rows: [["Profit taxed", Math.max(0, actual)], ["New regime", A["new"].total], ["Old regime", A.old.total],
            ["Books and audit", actual < pres ? (tiA > exA ? "Both needed" : "Books needed") : "Books needed"]] }
        ];
      } else {
        cmp = ["new", "old"].map(function (rg) {
          return { label: regName(rg).replace(/^./, function (c) { return c.toUpperCase(); }), value: A[rg].total, win: A.best === rg && A.diff > 0,
            rows: [["Profit taxed", Math.max(0, actual)], ["Total income", A[rg].ti]] };
        });
      }

      if (!listed) hints.push("<b>Not a listed profession.</b> The 50% scheme is for listed professions, so your actual profit is taxed. Whether you must keep books depends on your profit and fees (section 62(2)): see the <a href=\"" + TB.base + "books-of-account-checker/\">books of account checker</a>. Ask a CA whether the 6% or 8% business scheme fits your work.");
      else if (!ok) hints.push("<b>Over the 50% scheme’s limit.</b> Your fees of " + B.near(fees, plim) + " are over " + T.lakh(plim) + (share > 0.05 ? ", the limit when more than 5% comes in cash" : "") + ", so your actual profit is taxed.");
      if (!exp && !ok) hints.push("<b>Add your costs.</b> The tax above is on all your fees. Open “Your costs” and fill them in to bring it down to your actual profit.");
      if (fees > 5e6) hints.push("<b>Tax audit.</b> Fees over ₹50 lakh need a tax audit unless you declare at least 50% under the scheme with cash at 5% or less; check with the <a href=\"" + TB.base + "tax-audit-checker/\">tax audit checker</a>.");
      if (ok && taxA < taxP) hints.push("<b>Your costs are high.</b> Declaring your actual profit of " + T.money(actual) + " would save " + T.money(taxP - taxA) + " of tax, but " +
        (tiA > exA ? "needs books and a tax audit, since your income is above the basic exemption; weigh the saving against a CA’s fee." : "needs books."));
      else if (ok && !exp) hints.push("<b>The 50% scheme needs no cost figures.</b> It taxes half your fees. If your costs are more than half your fees, open “Your costs” and fill them in to compare with your actual profit.");
      else if (ok && taxA > taxP) hints.push("<b>The 50% scheme suits you.</b> Your costs are " + T.pct(exp / fees, 0) + " of your fees, so taxing half of them costs " + T.money(taxA - taxP) + " less than your actual profit, with no books.");
      if (rb === "old") hints.push("<b>The old regime costs less.</b> With freelance income you are in the new regime unless you choose the old regime in a return filed by its due date (Form 10-IEA under the old rules; the choice is now made in the return itself), and you can come back to the new regime only once.");
      if (gst) hints.push("<b>GST registration needed.</b> Your fees of " + B.near(fees, thr) + " are over the " + T.lakh(thr) + " limit" + (abr ? "; foreign fees count too. Exports can be billed without GST under a Letter of Undertaking: see the <a href=\"" + TB.base + "gst-export-checker/\">GST export checker</a>." : ". Indian clients then pay 18% GST on top of your fee."));
      if (sh && n0(v.rent) && sal) notes.push("If your employer gives you HRA for the same rent, claim it only once.");
      if (n0(v.lap)) notes.push("Laptop and equipment: 40% a year on the written-down value, 20% in the first year if first used after 3 October 2026. On the 50% scheme there is no separate claim.");
      notes.push("Clients who pay you ₹50,000 or less in a year, and people paying for personal work, don’t cut TDS. Use the TDS in your AIS if it differs.");
      notes.push(route === "pres" ? "File ITR-4 (Sugam) if your total income is up to ₹50 lakh and you have no short-term capital gains, no more than two house properties " +
        "and no farming income over ₹5,000 (the <a href=\"" + TB.base + "which-itr-form/\">ITR form finder</a> checks the other bars); otherwise ITR-3, " + B.fileBy(false) + "." : "File ITR-3 with a profit and loss account, " + B.fileBy(true) + ".");

      work.push(["Fees from clients in India", rate ? "Before TDS of " + T.pct(rate) : "No TDS", ind]);
      if (abr) work.push(["Fees from clients abroad", "No Indian TDS", abr]);
      work.push(["Total fees", "", fees]);
      if (rentW) work.push(["Work share of rent", T.pct(sh / 100) + " of " + T.money(n0(v.rent)), rentW]);
      if (n0(v.net)) work.push(["Internet and phone", "", n0(v.net)]);
      if (dep) work.push(["Depreciation on equipment", T.pct(dRate) + " of " + T.money(n0(v.lap)), dep]);
      if (n0(v.soft)) work.push(["Software and tools", "", n0(v.soft)]);
      if (n0(v.trav)) work.push(["Travel for work", "", n0(v.trav)]);
      if (n0(v.othx)) work.push(["Other expenses", "", n0(v.othx)]);
      work.push(["Actual profit", "Fees less " + T.money(exp) + " of costs", actual]);
      if (ok) work.push(["Profit on the 50% scheme", "Half of " + T.money(fees) + "; costs are treated as allowed", pres]);
      work.push(["Tax: " + (route === "pres" ? "50% scheme" : "actual profit") + ", " + regName(rb), "With " + (sal ? "your salary and " : "") + "other income, at slab rates", ""]);
      t.lines.forEach(function (l) { work.push([l[0], "", l[1]]); });
      if (tdsC) work.push(["Less TDS by clients", "A credit against your tax", -tdsC]);
      if (tdsS) work.push(["Less TDS by your employer", "", -tdsS]);
      if (paid) work.push(["Less advance tax paid", "", -paid]);
      work.push([due > 0 ? "Left to pay" : due < 0 ? "Refund due" : "Nothing left to pay", due >= 10000 ? (B.gone("2027-03-15") ? "Advance tax for 2026-27 was due by 15 March 2027; a shortfall can cost interest" : route === "pres" ? "Advance tax, all by 15 March 2027" : "Advance tax in four instalments") : due > 0 ? "Under ₹10,000: no advance tax, pay with your return" : "", Math.abs(due)]);
      work.push(["What you keep", "Fees, salary and other income, less costs and tax", keep]);

      var rows = [
        ["Fees", fees],
        ["Costs", -exp],
        [route === "pres" ? "Profit taxed (50% scheme)" : "Profit taxed", route === "pres" ? pres : Math.max(0, actual)],
        ["Income tax, " + regName(rb), t.total],
        sal ? ["Of which, the extra tax your freelancing adds", extra] : null,
        tdsC ? ["TDS by clients", -tdsC] : null,
        tdsS ? ["TDS by your employer", -tdsS] : null,
        paid ? ["Advance tax paid", -paid] : null,
        due > 0 ? [due >= 10000 ? "Advance tax to pay" : "Left to pay with your return", due] : due < 0 ? ["Refund due", -due] : null,
        ["GST registration", gst ? "Needed: over " + T.lakh(thr) : "Not yet: limit " + T.lakh(thr)]
      ].filter(Boolean);

      return {
        verdict: verdict,
        sub: sub,
        cmp: cmp,
        rows: rows,
        table: plan.length ? { head: ["Advance tax", "Share", "Paid by then"], rows: plan } : null,
        hint: hints.join(" "),
        work: work,
        notes: notes,
        n: { fees: fees, exp: exp, actual: actual, pres: ok ? pres : 0, eligible: ok ? 1 : 0, taxPres: taxP == null ? -1 : taxP, taxBooks: taxA,
          tax: t.total, tds: tds, due: Math.max(0, due), adv: due >= 10000 ? due : 0, refund: Math.max(0, -due), keep: keep, extra: extra,
          gst: gst ? 1 : 0, audit: auditA ? 1 : 0, old: rb === "old" ? 1 : 0 },
        share: "Freelancing in " + TB.year() + ": I keep " + T.money(keep) + " after " + T.money(t.total) + " of income tax.",
        csv: [["Step", "How", "Amount"]].concat(work.map(function (w) { return [T.strip(w[0]), T.strip(w[1]), w[2]]; }))
      };
    }
  });
})();
