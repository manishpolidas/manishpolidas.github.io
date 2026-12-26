/* Freelancer tax set-aside ledger. The year's profit and tax both ways come from TB.biz.freelance (biz-common.js, with
   TB.auditRule: the 50% scheme of section 58(2) Table Sl. No. 3 and its limit), as on the freelancer tax calculator; the
   instalments from TB.biz.advance (section 408; all by 15 March under the scheme, 408(2)); the GST registration limit
   from TB.gstb.regLimit (gstb-lib.js, CGST Act section 22), as on the business limits meter. The share to set aside is
   the extra tax the fees add for the year, spread evenly over the year's fees, less each fee's TDS. GST set aside is the
   GST charged in full (no input tax credit). See tools/freelancer_set_aside.py. The ledger is the calculator's own
   autosave (this browser only); "Clear my ledger" runs Start again. */
(function () {
  var T = TB.T, B = TB.biz, G = TB.gstb, M = T.money, D = T.data() || {};
  var R = Math.round;
  var FY = String(D.fy || "2026-27"), Y = +FY.slice(0, 4);
  var START = Y + "-04-01", END = (Y + 1) + "-03-31";
  var MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  var valid = function (s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || "")); if (!m) return false;
    var d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
    return d.getUTCFullYear() === +m[1] && d.getUTCMonth() === +m[2] - 1 && d.getUTCDate() === +m[3];
  };
  var fmt = function (iso) { var m = iso.split("-"); return +m[2] + " " + MON[+m[1] - 1] + " " + m[0]; };
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  var pc = function (x) { return (Math.round(x * 1000) / 10).toLocaleString("en-IN", { maximumFractionDigits: 1 }) + "%"; };
  var n0 = function (x) { return Math.max(0, +x || 0); };

  TB.tool({
    calc: function (v) {
      var all = T.list(v, "lg"), rows = [], skipped = 0, outYear = 0;
      all.forEach(function (x) {
        var amt = n0(x.amt);
        if (!amt) return;
        if (!valid(x.dt)) { skipped++; return; }
        if (x.dt < START || x.dt > END) { outYear++; return; }
        rows.push({ i: x._i, dt: x.dt, amt: amt, ab: x.cl === "ab", gst: n0(x.gst), tds: n0(x.tds) });
      });
      if (!rows.length) return { empty: true, emptySub: skipped ? "Give each fee the date it was received." :
        outYear ? "Those dates are outside the tax year " + FY + " (1 April " + Y + " to 31 March " + (Y + 1) + ")." :
        "Add a fee you received, with its date, to see what to set aside." };
      rows.sort(function (p, q) { return p.dt < q.dt ? -1 : p.dt > q.dt ? 1 : p.i - q.i; });

      var got = 0, tdsSum = 0, gstSum = 0;
      rows.forEach(function (r) { got += r.amt; tdsSum += r.tds; gstSum += r.gst; });
      var year = Math.max(got, n0(v.year)), listed = v.prof !== "no", wantPres = v.route !== "act";
      var costs = Math.min(100, n0(v.costs)), exp = R(year * costs / 100), age = +v.age || 0, sal = n0(v.sal);
      var F = B.freelance({ fees: year, exp: wantPres ? 0 : exp, listed: wantPres && listed, age: age, sal: sal, other: 0, ded: 0 });
      var pres = F.route === "pres", extra = Math.max(0, F.extra), rate = year ? extra / year : 0;
      var notes = [], warn = [];
      if (wantPres && !listed) notes.push("The 50% scheme is for a profession on the section 62(4) list (or one the Board notifies), so your fees less the costs you enter are taxed. Enter your costs above.");
      if (!wantPres && !costs) notes.push("Actual profit with no costs entered: all your fees are taxed. Enter your costs as a % of fees.");

      var itSum = 0, setSum = 0, table = [], csv = [["Date", "Client", "Fee", "Income tax share", "TDS cut", "Income tax to set aside", "GST to set aside", "Total to set aside"]];
      var reg = !!v.gstreg, noGstIn = 0, gstAb = 0;
      rows.forEach(function (r) {
        var share = R(r.amt * rate), it = Math.max(0, share - r.tds), g = reg ? r.gst : 0, tot = it + g;
        itSum += it; setSum += tot;
        if (reg && !r.ab && !r.gst) noGstIn++;
        if (reg && r.ab && r.gst) gstAb++;
        table.push([fmt(r.dt), r.ab ? "Abroad" : "India", M(r.amt), M(it), M(g), M(tot)]);
        csv.push([r.dt, r.ab ? "Abroad" : "India", r.amt, share, r.tds, it, g, tot]);
      });

      // Advance tax on the fees: the year's extra tax less TDS, spread at the year's rate (TDS so far scaled to the year).
      var tdsYear = got ? R(tdsSum * year / got) : 0, due = Math.max(0, extra - tdsYear);
      var plan = B.advance(due, pres);

      // Limits: the 50% scheme (TB.auditRule via B.freelance) and GST registration (services).
      var GL = G.regLimit("services", v.state), glim = GL.limit;
      if (listed && wantPres) {
        if (year > F.plim) warn.push("<b>Over the 50% scheme’s limit.</b> Fees of " + B.near(year, F.plim) + " are over " + B.lim(F.plim) + " for the year, so your actual profit is taxed for the whole year, with books, and an audit if fees pass the section 63 limit. Check with the " + a("tax-audit-checker", "tax audit checker") + ".");
        else if (year > 0.9 * F.plim) warn.push("<b>Close to the 50% scheme’s limit.</b> Fees of " + B.near(year, F.plim) + " against " + B.lim(F.plim) + ": over it, your actual profit is taxed for the whole year.");
      }
      if (!reg) {
        if (year > glim) warn.push("<b>Over the GST registration limit.</b> Your fees of " + B.near(year, glim) + " for the year are over " + B.lim(glim) + (v.state ? "" : " (pick your state: some have a lower limit)") + ". Fees from clients abroad count too. Registration is required once you cross it (CGST Act section 22): see the " + a("gst-registration-checker", "GST registration checker") + ".");
        else if (year > 0.9 * glim) warn.push("<b>Close to the GST registration limit</b> of " + B.lim(glim) + (v.state ? "" : " (pick your state: some have a lower limit)") + ": fees of " + B.near(year, glim) + " for the year, counting clients abroad. " + a("gst-registration-checker", "GST registration checker") + ".");
      }
      if (noGstIn) notes.push(noGstIn + " fee" + (noGstIn > 1 ? "s" : "") + " from Indian clients " + (noGstIn > 1 ? "have" : "has") + " no GST entered. If you charged GST, enter it so it is set aside.");
      if (gstAb) notes.push("GST entered on a fee from abroad. A supply that meets the export conditions of the IGST Act is usually made under a letter of undertaking (LUT) with no GST; check with a GST practitioner.");
      if (skipped) notes.push(skipped + " receipt" + (skipped > 1 ? "s" : "") + " without a valid date left out.");
      if (outYear) notes.push(outYear + " receipt" + (outYear > 1 ? "s" : "") + " dated outside " + FY + " left out.");

      var n = { got: got, year: year, extra: extra, rate: Math.round(rate * 10000) / 10000, it: itSum, gst: reg ? gstSum : 0,
        set: setSum, tds: tdsSum, due: due, pres: pres ? 1 : 0, plim: F.plim, glim: glim, inst: plan.length };
      var verdict = "Set aside <em>" + M(setSum) + "</em>";
      var sub = "From " + M(got) + " of fees so far: " + M(itSum) + " for income tax (" + pc(rate) + " of each fee, less its TDS)" +
        (reg ? " and " + M(gstSum) + " of GST you charged" : "") + ". Your fees add about " + M(extra) + " of tax for the year, " +
        (pres ? "on 50% of " + M(year) + " under the presumptive scheme" : "on your actual profit") + ", in the " + (F.rb === "old" ? "old" : "new") + " regime.";
      var html = "";
      if (warn.length) html += "<ul class=\"fsa-l\">" + warn.map(function (w) { return "<li>" + w + "</li>"; }).join("") + "</ul>";
      html += "<p><b>Advance tax on your fees</b></p>" + (plan.length ?
        "<ul class=\"fsa-l\">" + plan.map(function (p) { return "<li>" + p[0] + ": " + p[1] + ", " + M(p[2]) + "</li>"; }).join("") + "</ul>" +
        "<p class=\"small\">Running totals on " + M(due) + " (the year’s tax on your fees less TDS)" + (pres ? "; under the presumptive scheme all of it can be paid by 15 March (section 408(2))" : "") + ". Log payments on the " + a("advance-tax-payment-log", "advance tax payment log") + ".</p>" :
        "<p class=\"small\">None: the tax on your fees less TDS, " + M(due) + ", is under the ₹10,000 at which advance tax starts.</p>");
      return {
        verdict: verdict,
        sub: sub,
        rows: [
          ["Fees in the ledger", got],
          ["Fees expected for the year", year],
          ["Profit taxed for the year", pres ? F.pres : Math.max(0, F.actual)],
          ["Extra tax your fees add for the year", extra],
          ["TDS cut so far", tdsSum],
          ["Income tax to set aside so far", itSum],
          reg ? ["GST to set aside so far", gstSum] : null,
          ["Total to set aside so far", setSum]
        ],
        table: { head: ["Date", "Client", "Fee", "Income tax", "GST", "Set aside"], rows: table, cls: "fsa-t" },
        html: html,
        work: [
          ["Profit", pres ? "50% of the year's fees (section 58(2), Sl. No. 3)" : "Fees less costs of " + costs + "%", pres ? F.pres : Math.max(0, F.actual)],
          ["Extra tax", "Tax with the fees less tax without them, regime that costs less", extra],
          ["Share of each fee", "Extra tax ÷ fees for the year (" + M(year) + ")", pc(rate)],
          ["Advance tax", "Extra tax less TDS for the year (" + M(tdsYear) + ")", due]
        ],
        notes: notes,
        hint: "Information, not advice. Your ledger is kept only in this browser; nothing you enter leaves it.",
        csv: csv,
        n: n
      };
    },
    init: function (ctx) {
      var b = document.getElementById("fsa-clear"), r = document.getElementById("treset"), m = document.getElementById("fsa-msg");
      if (b && r) b.addEventListener("click", function () { r.click(); if (m) m.textContent = "Your ledger is cleared from this browser."; });
    }
  });
})();
