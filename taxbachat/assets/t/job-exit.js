/* Job exit tax desk: what to collect, what the full and final settlement may tax, PF, and Form No. 122 for the new
   employer. Wear-and-tear rates come from tools/job_exit_desk.py (rule 15 Table Sl. No. 8) through TB.T.data(). */
(function () {
  var T = TB.T, D = T.data(), BY = {};
  D.assets.forEach(function (a) { BY[a.k] = a; });
  var tool = function (slug, label) { return '<a href="../' + slug + '/">' + label + "</a>"; };
  var ul = function (a) { return '<ul class="je-l">' + a.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>"; };
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var parse = function (s) { var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s || ""); return m ? { y: +m[1], m: +m[2], d: +m[3], t: Date.UTC(+m[1], +m[2] - 1, +m[3]) } : null; };
  var words = function (p) { return p.d + " " + MON[p.m - 1] + " " + p.y; };
  var ty = function (p) { return p.m >= 4 ? p.y : p.y - 1; };   // section 3(1): the tax year starts on 1 April
  var tyl = function (y) { return y + "-" + String((y + 1) % 100).padStart(2, "0"); };

  var cfg = {
    calc: function (v) {
      var ex = parse(v.exit), nx = parse(v.next), jn = parse(v.joined);
      if (!ex) return { empty: true, emptySub: "Enter your last working day." };
      var n = { gap: -1, same: 0, svc: -1, grat: 0, perk: 0, pftax: 0, loan: v.loan || 0, collect: 0, taxed: 0 };
      var o = { n: n, rows: [], notes: [] }, h = "", Y = ty(ex);
      if (nx) { n.gap = Math.round((nx.t - ex.t) / 864e5); n.same = ty(nx) === Y && n.gap > 0 ? 1 : 0; }
      if (jn && jn.t < ex.t) n.svc = Math.floor((ex.t - jn.t) / (365.25 * 864e5) * 100) / 100;
      n.grat = n.svc >= 5 ? 1 : 0;

      // 1. Collect before access goes
      var col = ["Your payslips for this tax year (" + tyl(Y) + ") and the last one, and the leave balance on the HR portal.",
        "The resignation acceptance, relieving letter and experience letter, with your last working day on them.",
        "The investment proofs and rent receipts you gave payroll this year (Form No. 124), and what payroll accepted.",
        "The full and final settlement statement, line by line.",
        "Form No. 130 (the old Form 16), Part A and B, for the months you worked here: it is due by <b>15 June " + (Y + 1) + "</b> (rule 215). Note the HR contact who will send it, and keep a personal email on file.",
        "Your UAN and PF passbook; check that the employer marks your exit date on the EPFO portal."];
      if (n.loan) col.push("A letter showing the employer loan of " + T.money(n.loan) + " as repaid or recovered from the settlement, or the repayment terms if it stays open.");
      if (v.asset !== "none") col.push("The invoice or letter for the asset you buy, with the price you paid.");
      n.collect = col.length;
      h += "<p><b>1. Collect before " + words(ex) + "</b>, while you still have access:</p>" + ul(col);

      // 2. What may be taxed
      var tx = ["Salary for the days worked in the last month, and any bonus or variable pay: taxed as salary."];
      tx.push("Leave encashment: taxed except the exempt part. " + tool("leave-encashment-calculator", "Leave encashment calculator") + ".");
      tx.push(n.grat ? "Gratuity: you have about " + Math.floor(n.svc) + " years of service, so it is likely due; it is tax-free up to the limits. " + tool("gratuity-calculator", "Gratuity calculator") + "."
        : n.svc >= 0 ? "Gratuity: with about " + n.svc.toFixed(1) + " years of service it is usually not due yet (five years for most staff, one year for fixed-term staff). " + tool("gratuity-calculator", "Check on the gratuity calculator") + "."
        : "Gratuity: enter the date you joined to see whether it is likely due. " + tool("gratuity-calculator", "Gratuity calculator") + ".");
      if (v.notice === "paid") tx.push("<b>Notice pay</b> the employer pays you instead of notice: taxed as salary.");
      else if (v.notice === "short") tx.push("<b>Notice shortfall</b> you pay or the employer recovers: it comes off your dues. Check how Form No. 130 shows it.");
      var a = BY[v.asset];
      if (a && a.rate) {
        var yrs = Math.max(0, Math.floor(v.used || 0)), cost = v.cost || 0;
        var wdv = a.rb ? cost * Math.pow(1 - a.rate, yrs) : Math.max(0, cost * (1 - a.rate * yrs));
        n.perk = Math.max(0, Math.round(wdv - (v.paid || 0)));
        tx.push("<b>" + TB.esc(a.label) + " you buy:</b> " + (n.perk ? "a perquisite of " + T.money(n.perk) : "no perquisite") + " (cost " + T.money(cost) + " less " + T.pct(a.rate) +
          " wear and tear " + (a.rb ? "on the reducing balance" : "of cost") + " for " + yrs + " completed year" + (yrs === 1 ? "" : "s") + ", less the " + T.money(v.paid || 0) + " you pay; rule 15 Table Sl. No. 8).");
        o.rows.push(["Perquisite on the asset you buy", n.perk]);
      }
      if (n.loan) tx.push("<b>Employer loan of " + T.money(n.loan) + ":</b> usually recovered from the settlement, which cuts what you receive but not your taxable pay. If the employer waives it, the waiver may be taxed as a benefit of the job (not worked out here).");
      n.taxed = tx.length;
      h += "<p><b>2. What the full and final settlement may tax</b></p>" + ul(tx) + "<p>" + tool("full-and-final-settlement-calculator", "Work out the settlement and its tax") + ".</p>";

      // 3. PF
      var pf;
      if (v.pf === "draw") { n.pftax = (v.pfyrs || 0) < 5 ? 1 : 0; pf = n.pftax ? "With less than five years of continuous service, a withdrawal is <b>taxed</b>, and the EPFO may deduct TDS. Transferring it to the new job keeps the service continuous. " : "With five or more years of continuous service, a withdrawal is generally tax-free. "; pf += tool("epf-withdrawal-tax-calculator", "EPF withdrawal tax calculator") + "."; }
      else pf = "Transfer it through the EPFO portal once the new employer links your UAN: your service stays continuous, which counts for the five years after which a withdrawal is tax-free. " + (v.pf === "wait" ? "Withdrawing before five years of continuous service is taxed: " + tool("epf-withdrawal-tax-calculator", "see the EPF withdrawal tax calculator") + "." : "");
      h += "<p><b>3. PF.</b> " + pf + "</p>";

      // 4. New employer
      var ne;
      if (!nx) ne = "When you join, if it is still tax year " + tyl(Y) + " (up to 31 March " + (Y + 1) + "), give the new employer <b>Form No. 122</b> with this employer’s salary and TDS (section 392(4)(a), rule 204).";
      else if (n.gap <= 0) ne = "The next job date is not after your last day: check the dates.";
      else if (n.same) ne = "You join on " + words(nx) + ", in the same tax year (" + tyl(Y) + "). Give the new employer <b>Form No. 122</b> with this employer’s salary and TDS so it deducts tax on your whole year’s pay (section 392(4)(a), rule 204). Without it, you may owe tax when you file.";
      else ne = "You join on " + words(nx) + ", in tax year " + tyl(ty(nx)) + ": a new tax year, so the new employer needs no figures from this job. Use both employers’ Form No. 130 when you file for " + tyl(Y) + ".";
      if (nx && n.gap > 0) o.rows.push(["Days between jobs", String(n.gap)]);
      h += "<p><b>4. The new employer.</b> " + ne + " " + tool("two-employers-tax-calculator", "Two employers tax calculator") + ".</p>";
      o.rows.push(["Papers to collect", String(n.collect)], ["Items that may be taxed", String(n.taxed)]);

      o.verdict = "Collect <em>" + n.collect + " papers</em> before " + words(ex);
      o.sub = n.same ? "Then give the new employer Form No. 122 for tax year " + tyl(Y) + "." : nx && n.gap > 0 ? "Your next job starts in a new tax year: no Form No. 122 needed." : "Form No. 130 from this employer is due by 15 June " + (Y + 1) + ".";
      if (n.pftax) o.sub += " Withdrawing your PF now would be taxed.";
      o.html = h;
      if (n.gap > 60) o.notes.push("A long gap between jobs: keep paying any insurance or loan EMIs that ran through payroll.");
      return o;
    },
    render: function (r, v, ctx) {
      if (!ctx.form) return;
      ctx.form.querySelectorAll(".je-k").forEach(function (el) { el.hidden = !v.asset || v.asset === "none"; });
    }
  };
  TB.calc["job-exit-tax-desk"] = cfg.calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "job-exit-tax-desk") TB.tool(cfg);
})();
