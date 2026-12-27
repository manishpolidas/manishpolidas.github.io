/* LRS TCS tracker (tools/lrs_tcs_tracker.py). Expected TCS on each remittance from TB.TCS.calc (static/t/tds-tcs.js,
   loaded first: section 394(1) Table Sl. No. 7 rates and the ₹10 lakh limit, as amended by the Finance Act, 2026), fed
   the running total of earlier remittances in date order: across all banks (the headline, as the TCS calculator counts
   it) and per bank (what a bank that knew only its own payments would charge). Loan-funded education is nil and left
   out of the running total. The list is the calculator's own autosave (this browser only); "Clear my remittances" runs
   Start again. */
(function () {
  var T = TB.T, M = T.money, D = T.data() || {}, K = D.kind || {}, P = D.purposes || {};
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
  var n0 = function (x) { return Math.max(0, +x || 0); };
  function expect(kind, amt, prior, pan) { var r = TB.TCS.calc({ kind: kind, amt: amt, prior: prior, pan: pan }); return (r && r.n && r.n.tcs) || 0; }

  TB.tool({
    calc: function (v) {
      var pan = v.pan === "n" ? "n" : "y", rows = [], skipped = 0, outYear = 0, given = v._given || {};
      T.list(v, "rm").forEach(function (x) {
        var amt = n0(x.amt);
        if (!amt) return;
        if (!valid(x.dt)) { skipped++; return; }
        if (x.dt < START || x.dt > END) { outYear++; return; }
        var bk = String(x.bk || "").trim(), pu = K[x.pu] ? x.pu : "edu";
        rows.push({ i: x._i, dt: x.dt, pu: pu, kind: K[pu], bank: bk || "Bank not named", key: bk.toLowerCase() || "?", amt: amt,
          known: !!given["tcs_" + x._i], tcs: n0(x.tcs) });
      });
      if (!rows.length) return { empty: true, emptySub: skipped ? "Enter the date each remittance was sent." :
        outYear ? "Enter remittances dated in tax year " + FY + " (1 April to 31 March)." : "Enter a remittance: the date, the bank and the amount sent.",
        n: { total: 0, expected: 0, charged: 0 } };
      rows.sort(function (p, q) { return p.dt < q.dt ? -1 : p.dt > q.dt ? 1 : p.i - q.i; });

      var run = 0, byBank = {}, banks = [], total = 0, lrsTotal = 0, exp = 0, expBank = 0, chg = 0, chgKnown = 0, expKnown = 0, unknown = 0;
      var table = [], csv = [["Date", "Purpose", "Bank", "Amount", "Running LRS total", "TCS expected", "TCS expected if the bank counts only its own", "TCS charged"]];
      rows.forEach(function (r) {
        var b = byBank[r.key];
        if (!b) { b = byBank[r.key] = { name: r.bank, run: 0, amt: 0, exp: 0, expOwn: 0, chg: 0, expKnown: 0, unknown: 0, n: 0 }; banks.push(b); }
        b.n++;
        var e = expect(r.kind, r.amt, run, pan), eOwn = expect(r.kind, r.amt, b.run, pan);
        if (r.kind !== "loan") { run += r.amt; b.run += r.amt; lrsTotal += r.amt; }
        total += r.amt; exp += e; expBank += eOwn; b.amt += r.amt; b.exp += e; b.expOwn += eOwn;
        if (r.known) { chg += r.tcs; b.chg += r.tcs; chgKnown++; expKnown += e; b.expKnown += e; } else { unknown++; b.unknown++; }
        table.push([fmt(r.dt), TB.esc(P[r.pu] || r.pu), TB.esc(r.bank), M(r.amt), M(run), M(e), r.known ? M(r.tcs) : "Not entered"]);
        csv.push([r.dt, P[r.pu] || r.pu, r.bank, r.amt, run, e, eOwn, r.known ? r.tcs : ""]);
      });
      var limit = TB.TCS.LRS_LIMIT, left = Math.max(0, limit - lrsTotal), diff = chg - expKnown;

      var bt = "<table class=\"lt-t\"><thead><tr><th scope=\"col\">Bank</th><th scope=\"col\">Sent</th><th scope=\"col\">Expected</th>"
        + "<th scope=\"col\">If it counts only its own</th><th scope=\"col\">Charged</th><th scope=\"col\">Difference</th></tr></thead><tbody>"
        + banks.map(function (b) {
          var d = b.chg - b.expKnown;
          return "<tr><th scope=\"row\">" + TB.esc(b.name) + "</th><td>" + M(b.amt) + "</td><td>" + M(b.exp) + "</td><td>" + M(b.expOwn) + "</td><td>"
            + (b.unknown === b.n ? "Not entered" : M(b.chg)) + "</td><td>"
            + (b.unknown === b.n ? "" : d === 0 ? "None" : (d > 0 ? "Charged " + M(d) + " more" : "Charged " + M(-d) + " less")) + "</td></tr>";
        }).join("") + "</tbody></table>";

      var tips = [];
      if (diff > 0) tips.push("A bank charged " + M(diff) + " more than expected. Ask it to check the purpose code and your earlier remittances; what it collected is still yours to claim in your return.");
      if (diff < 0) tips.push("A bank charged " + M(-diff) + " less than expected. You owe nothing extra for it: TCS is collected in advance, and your tax is settled in your return.");
      if (expBank !== exp) tips.push("Counted across all your banks the expected TCS is " + M(exp) + "; if each bank counted only its own payments it would be " + M(expBank) + ". We have not confirmed which way the Act counts it.");
      if (rows.some(function (r) { return r.kind === "loan"; })) tips.push("Loan-funded education: keep the loan sanction letter for the bank. Section 394(4)(b) says no TCS is collected on it.");
      if (unknown) tips.push(unknown + (unknown === 1 ? " remittance has" : " remittances have") + " no TCS entered: add it from the bank’s advice or TCS certificate.");
      if (outYear) tips.push(outYear + (outYear === 1 ? " remittance is" : " remittances are") + " dated outside tax year " + FY + " and not counted.");
      if (skipped) tips.push(skipped + (skipped === 1 ? " remittance has" : " remittances have") + " no valid date and " + (skipped === 1 ? "is" : "are") + " not counted.");

      var html = bt + (tips.length ? "<ul class=\"lt-l\">" + tips.map(function (t) { return "<li>" + t + "</li>"; }).join("") + "</ul>" : "")
        + "<p>Claim the TCS actually collected: check it in Form 26AS and your AIS, then claim it in your return. Salaried? Ask your employer whether they can count it against your salary TDS. "
        + "One payment worked out: " + a("tcs-calculator", "TCS calculator") + ".</p>";

      return {
        verdict: "TCS to claim in your return: <em>" + M(chg) + "</em>",
        sub: lrsTotal > limit ? "Your LRS total of " + M(lrsTotal) + " is past the ₹10 lakh limit; TCS expected on it: " + M(exp) + "."
          : M(left) + " left before the ₹10 lakh limit. TCS expected so far: " + M(exp) + ".",
        rows: [
          ["Remittances listed", rows.length],
          ["Total sent", total],
          ["Counted towards the ₹10 lakh limit", lrsTotal],
          ["Left before the limit", left],
          ["TCS expected", exp],
          ["TCS charged (entered)", chg],
          ["TCS credit to claim in your return", chg]
        ],
        table: { head: ["Date", "Purpose", "Bank", "Amount", "Running total", "TCS expected", "TCS charged"], rows: table, cls: "lt-t" },
        html: html,
        notes: ["Rates and the ₹10 lakh limit are the TCS calculator's, section 394 of the Income-tax Act, 2025, as amended by the Finance Act, 2026.",
          pan === "n" ? "No valid PAN: the higher rate is used for every remittance." : ""].filter(Boolean),
        hint: "Information, not advice. Your list is kept only in this browser; nothing you enter leaves it.",
        csv: csv,
        n: { count: rows.length, total: total, lrs: lrsTotal, left: left, expected: exp, expectedPerBank: expBank, charged: chg,
          diff: diff, banks: banks.length, unknown: unknown, outYear: outYear }
      };
    },
    init: function () {
      var b = document.getElementById("lt-clear"), r = document.getElementById("treset"), m = document.getElementById("lt-msg");
      if (b && r) b.addEventListener("click", function () { r.click(); if (m) m.textContent = "Your remittances are cleared from this browser."; });
    }
  });
})();
