/* TDS reconciliation: your plan, Form 26AS and the AIS, one line per deductor, matched by TAN or name.
   The matching is TB.doc.reconcile (doc-parse.js). Everything typed or pasted stays on this device. */
(function () {
  var T = TB.T, D = TB.doc, money = T.money;
  var esc = TB.esc || function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  var DATA = null;
  var data = function () { return DATA || (DATA = T.data() || { links: {}, brk: {} }); };
  var blink = function (slug) { var b = data().brk[slug]; return b ? '<a href="' + b.url + '">' + esc(b.name) + "</a>" : ""; };
  var TAGS = { claim: ["claim", "Claim"], "claim-more": ["claim", "Claim"], undeclared: ["fix", "Declare"], "tds-missing": ["fix", "Chase"],
    "ais-gains": ["note", "Check"], "ais-26as": ["fix", "Check"], info: ["note", "Note"] };

  TB.tool({
    calc: function (v) {
      var plan = D.parseRows(v.plan), as26 = D.parseRows(v.as26), ais = D.parseRows(v.ais);
      if (!plan.length && !as26.length && !ais.length) return { empty: true, emptySub: "Add a line to your list and a line to Form 26AS or the AIS." };
      if (!as26.length && !ais.length) return { empty: true, emptySub: "Add at least one line to Form 26AS or the AIS to compare with your list." };
      var r = D.reconcile(plan, as26, ais), t = r.totals;
      var fix = r.rows.filter(function (x) { return x.issues.some(function (i) { return i.code !== "info"; }); }).length;
      var verdict = !r.issues ? "The three lists <em>agree</em>"
        : fix ? "<em>" + fix + " deductor" + (fix === 1 ? "" : "s") + "</em> to sort out before you file"
        : "Nothing to fix; <em>" + r.issues + " note" + (r.issues === 1 ? "" : "s") + "</em> to read";
      var sub = "You can claim " + money(t.claimable) + " of TDS now" +
        (t.extraCredit > 0 ? ", and Form 26AS has " + money(t.extraCredit) + " more than your list" : "") +
        (t.undeclared > 0 ? ". The AIS shows " + money(t.undeclared) + " of income that your list doesn’t" : "") + ".";
      var rows = [["TDS you can claim now (the lower of your list and Form 26AS, by deductor)", t.claimable],
        t.extraCredit > 0 ? ["More TDS in Form 26AS than in your list: claim it", t.extraCredit] : null,
        t.missingCredit > 0 ? ["TDS in your list that Form 26AS doesn’t show: ask the deductor", t.missingCredit] : null,
        t.undeclared > 0 ? ["Income in the AIS that your list doesn’t have", t.undeclared] : null,
        ["Total TDS in your list", t.planTds], ["Total TDS in Form 26AS", t.as26Tds], ["Total TDS in the AIS", t.aisTds]];
      var cell = function (s) { return s ? s : "—"; };
      var tableRows = r.rows.map(function (x) {
        return { cls: x.issues.some(function (i) { return i.code !== "info"; }) ? "hi" : "", cells: [esc(x.name || x.tan || "(no name)") + (x.tan && x.name ? " " + esc(x.tan) : ""),
          x.plan ? x.plan.paid : "—", x.plan ? x.plan.tds : "—", x.as26 ? x.as26.tds : "—", x.ais ? x.ais.paid : "—", x.ais ? x.ais.tds : "—"] };
      });
      var acts = r.rows.filter(function (x) { return x.issues.length; }).map(function (x) {
        return '<div class="doc-act"><b>' + esc(x.name || "Unnamed deductor") + (x.tan ? " (" + esc(x.tan) + ")" : "") + "</b><ul>" +
          x.issues.map(function (i) { var g = TAGS[i.code] || TAGS.info; return '<li><span class="doc-tag ' + g[0] + '">' + g[1] + "</span>" + esc(i.text) + "</li>"; }).join("") + "</ul></div>";
      }).join("") || '<div class="doc-act good"><b>Everything matches.</b></div>';
      var skipped = [];
      ["plan", "as26", "ais"].forEach(function (k, i) {
        var lines = String(v[k] || "").split(/\r?\n/).filter(function (l) { return /\d/.test(l); }).length, got = [plan, as26, ais][i].length;
        if (lines > got) skipped.push((k === "plan" ? "your list" : k === "as26" ? "Form 26AS" : "the AIS") + ": " + (lines - got) + " line" + (lines - got === 1 ? "" : "s") + " with no amount");
      });
      var html = "<h3 class=\"small\">What to do, deductor by deductor</h3>" + acts +
        '<div class="doc-box"><b>Next</b><ul class="doc-next"><li>' + blink("check-ais-and-form-26as") + "</li><li>" + blink("claim-a-tds-refund") +
        "</li><li>If the department already sent you a notice: " + blink("reply-to-a-mismatch-notice") + "</li></ul></div>";
      return {
        verdict: verdict, sub: sub,
        cmp: [{ label: "Your list", value: t.planTds, rows: [["Income", t.planPaid]] }, { label: "Form 26AS", value: t.as26Tds, rows: [["Income", t.as26Paid]] },
          { label: "AIS", value: t.aisTds, rows: [["Income", t.aisPaid]] }],
        rows: rows,
        table: { head: ["Deductor", "Your list: paid", "Your list: TDS", "26AS: TDS", "AIS: paid", "AIS: TDS"], rows: tableRows },
        html: html,
        notes: ["TDS columns above compare totals by deductor. ₹1 is treated as no difference.",
          "Salary in the AIS is before exempt allowances and the standard deduction, so it is higher than the taxable salary on your Form 16.",
          skipped.length ? "Lines left out because no amount was found: " + skipped.join("; ") + "." : ""].filter(Boolean),
        n: { deductors: r.rows.length, issues: r.issues, toFix: fix, claimable: t.claimable, extraCredit: t.extraCredit, missingCredit: t.missingCredit, undeclared: t.undeclared,
          planTds: t.planTds, as26Tds: t.as26Tds, aisTds: t.aisTds },
        share: "Match your Form 16, Form 26AS and AIS to find missed TDS and undeclared income, without uploading anything.",
        csv: [["Deductor", "TAN", "Your list: paid", "Your list: TDS", "26AS: paid", "26AS: TDS", "AIS: paid", "AIS: TDS", "To do"]].concat(r.rows.map(function (x) {
          return [x.name, x.tan, x.plan ? x.plan.paid : "", x.plan ? x.plan.tds : "", x.as26 ? x.as26.paid : "", x.as26 ? x.as26.tds : "", x.ais ? x.ais.paid : "", x.ais ? x.ais.tds : "",
            x.issues.map(function (i) { return i.text; }).join(" | ")];
        }))
      };
    },
    init: function (ctx) {
      var form = ctx.form, btn = form.querySelector(".doc-try");
      if (btn) btn.addEventListener("click", function () {
        var set = function (id, val) { var el = form.querySelector("#" + id); if (el) el.value = val; };
        set("plan", "BLRS12345A  Sample Technologies Pvt Ltd  192  1800000  205170\nSample Bank Ltd  194A  42000  0\nMUMS12345B  Sample Mutual Fund  194  8000  0");
        set("as26", "BLRS12345A  Sample Technologies Pvt Ltd  192  1800000  205170\nDELS12345C  Sample Bank Ltd  194A  42000  4200");
        set("ais", "BLRS12345A  Sample Technologies Pvt Ltd  192  1800000  205170\nDELS12345C  Sample Bank Ltd  194A  42000  4200\nMUMS12345B  Sample Mutual Fund  194  8000  0\nSample Landlord Housing Co  194I  96000  9600");
        form.dispatchEvent(new Event("input", { bubbles: true }));
      });
    }
  });
})();
