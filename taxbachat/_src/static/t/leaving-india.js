/* Leaving India: tax clearance checker. Section 420 of the Income-tax Act, 2025 (old 230), Gazette pages 441 to 442,
   and rules 227 to 229 of the Income-tax Rules, 2026 (Forms No. 154 to 159). A checker: it works out no tax.
   n.code: 0 nothing under section 420; 1 undertaking and no-objection certificate (420(1)); 2 information in Form
   No. 156 (420(3)); 3 certificate in Form No. 157 (420(4)); 4 tax clearance certificate (420(5)) on top of 2 or 3. */
(function () {
  var T = TB.T;
  function a(s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; }
  var EXC = "Section 420(1) and (3) apply “subject to such exceptions as the Central Government may, by notification, specify”: we have not checked whether any notified exception covers you.";

  TB.tool({
    render: function (r, v, ctx) {
      if (!ctx.form) return;
      var d = v.dom === "no" ? "no" : "yes";
      ctx.form.querySelectorAll(".lic-k").forEach(function (el) { el.hidden = el.getAttribute("data-k") !== d; });
    },
    calc: function (v) {
      var dom = v.dom === "no" ? "no" : "yes", f = { 154: 0, 155: 0, 156: 0, 157: 0, 158: 0, 159: 0 };
      var code = 0, tcc = 0, verdict, sub = [], rows = [], work = [], notes = [], steps = [], whom = "";

      if (dom === "no") {
        var why = { emp: 1, biz: 1, tour: 1, other: 1 }[v.why] ? v.why : "emp", work4 = why === "emp" || why === "biz";
        var inc = v.inc !== "no", payer = v.payer === "other" ? "other" : "emp";
        work.push(["Domicile", "Not domiciled in India: section 420(1)(a) is met", ""]);
        work.push(["Purpose of your stay", work4 ? "Came in connection with " + (why === "emp" ? "employment" : "business or a profession") + ": section 420(1)(b) is met"
          : "Came " + (why === "tour" ? "as a tourist" : "for a purpose not connected with business, profession or employment") + ": section 420(2) takes you out of section 420(1)", ""]);
        if (work4) work.push(["Income from India", inc ? "Income from a source in India: section 420(1)(c) is met" : "No income from a source in India: section 420(1)(c) is not met", ""]);
        if (work4 && inc) {
          code = 1; f[154] = 1; f[155] = 1;
          var who = payer === "emp" ? "your employer" : "the person through whom you receive the income";
          verdict = "<em>Undertaking and no-objection certificate</em> before you leave";
          sub.push("Under section 420(1), " + who + " furnishes an undertaking in Form No. 154 that your tax will be paid. On receiving it, the authority gives you a no-objection certificate for leaving India in Form No. 155.");
          rows = [["What applies", "Section 420(1)"], ["Undertaking", "Form No. 154"], ["Certificate you get", "Form No. 155"]];
          whom = "The Chief Commissioner or Director-General of Income-tax with jurisdiction over persons not domiciled in India, or an authority they authorise (rule 227(1)). The undertaking comes from " + who + "; the certificate is valid for the period it states.";
          steps = ["Ask " + who + " for the undertaking in Form No. 154 well before you travel.",
            "Furnish it to the authority in rule 227(1); the no-objection certificate (Form No. 155) is to be given on receipt.",
            "Carry the certificate: a Customs Officer may ask for it (rule 229), and the airline or shipping line can be made liable for your tax if it carries you without it (section 420(7))."];
          notes.push("A copy of the undertaking and of the certificate goes to the Chief Commissioner or Director-General with jurisdiction over persons not domiciled in India (rule 228(7)).");
        } else {
          verdict = "<em>Nothing to do under section 420</em> before you leave";
          sub.push(work4 ? "Section 420(1) applies only to someone who also has income from a source in India (section 420(1)(c)). With none, it does not catch you."
            : "Section 420(2): section 420(1) does not apply to a person not domiciled in India who visits as a foreign tourist or for any other purpose not connected with business, profession or employment.");
          rows = [["What applies", work4 ? "Not 420(1): no Indian income" : "Section 420(2)"], ["Form", "None"]];
          if (work4) notes.push("If you do earn income in India before you leave, section 420(1) applies: see the undertaking in Form No. 154.");
        }
        notes.push(EXC);
      } else {
        var nopan = v.pan === "no", nochg = v.chg === "no", dir = v.dir === "yes", dues = v.dues || "none";
        var cert = nopan || nochg;
        code = cert ? 3 : 2; f[cert ? 157 : 156] = 1;
        work.push(["Domicile", "Domiciled in India at the time of departure: section 420(3) applies", ""]);
        work.push(["PAN and income", cert ? (nopan ? "No PAN allotted" : "Total income not chargeable to tax") + ": section 420(4), a certificate in Form No. 157 instead" : "PAN allotted and income chargeable: the information in section 420(3), Form No. 156", ""]);
        work.push(["Direction from an income-tax authority", dir ? "Told you need a certificate: section 420(5)" : "None: section 420(5) does not apply", ""]);
        var info = cert ? "Form No. 157 (the certificate under section 420(4); rule 228(4) calls it an application)"
          : "Form No. 156: your PAN, the purpose of your visit abroad and the estimated period of your stay (section 420(3))";
        if (dir) {
          code = 4; tcc = 1; f[158] = 1; f[159] = 1;
          verdict = "<em>Tax clearance certificate</em> needed before you leave";
          sub.push("An income-tax authority has required it, so under section 420(5) you may leave only once you have a certificate that you have no liability under the income-tax and related Acts, or that satisfactory arrangements have been made to pay. Apply to your Assessing Officer in Form No. 158; the certificate is Form No. 159.");
          sub.push("You also furnish " + (cert ? "Form No. 157" : "Form No. 156") + ".");
          rows = [["What applies", "Section 420(5) and " + (cert ? "420(4)" : "420(3)")], ["Application", "Form No. 158"],
            ["Certificate you get", "Form No. 159"], ["Also furnish", cert ? "Form No. 157" : "Form No. 156"]];
          whom = "Form No. 158 goes to your Assessing Officer (rule 227(3)); the certificate is valid for the period it states. Also furnish " + info + ", to " + (cert ? "the authority in rule 227(2): the Rules name no separate one for Form No. 157, so this is our reading" : "the Chief Commissioner with jurisdiction over persons domiciled in India, or an authority he authorises (rule 227(2))") + ".";
          steps = ["Apply to your Assessing Officer in Form No. 158.",
            dues === "none" ? "If you have no liability, the certificate says so." : "Pay what is due, or agree satisfactory arrangements for paying it: the certificate says one or the other.",
            "Carry the certificate (Form No. 159): a Customs Officer may ask for it (rule 229), and the airline or shipping line can be made liable for your tax if it carries you without it (section 420(7))."];
          notes.push("Section 420(6): the authority must record its reasons and have the prior approval of the Principal Chief Commissioner or Chief Commissioner before requiring the certificate.");
          if (dues === "unpaid" || dues === "unsure") notes.push("With tax unpaid or uncertain, expect the certificate to wait until it is paid or arrangements are agreed: section 420(5) names only those two grounds.");
        } else {
          verdict = cert ? "<em>Furnish a certificate in Form No. 157</em>: no tax clearance certificate needed" : "<em>Furnish information in Form No. 156</em>: no tax clearance certificate needed";
          sub.push(cert ? "Section 420(4): with " + (nopan ? "no PAN allotted" : "no income chargeable to tax") + ", you furnish a certificate in Form No. 157 instead of the section 420(3) information."
            : "Section 420(3): you furnish your PAN, the purpose of your visit abroad and the estimated period of your stay.");
          sub.push("A tax clearance certificate is needed only if an income-tax authority requires one (section 420(5)).");
          rows = [["What applies", "Section " + (cert ? "420(4)" : "420(3)")], ["Form", cert ? "Form No. 157" : "Form No. 156"], ["Tax clearance certificate", "Not needed"]];
          whom = "The Chief Commissioner with jurisdiction over persons domiciled in India, or an authority he authorises (rule 227(2))" + (cert ? ". The Rules name no separate authority for Form No. 157: this is our reading." : ".");
          steps = ["Furnish " + (cert ? "Form No. 157" : "Form No. 156") + " to the authority in rule 227(2). How it is filed in practice is not confirmed here: check the e-filing portal or the income-tax office.",
            "Keep a copy with your travel papers."];
          if (dues === "unpaid" || dues === "unsure") notes.push("Unpaid tax does not by itself bring in a tax clearance certificate under section 420, as we read it: it is needed only where an income-tax authority, recording its reasons and with a Chief Commissioner’s approval, requires one (section 420(5) and (6)). Paying what is due before you leave avoids the question.");
        }
        notes.push(EXC);
      }
      notes.push("Section 420 of the Income-tax Act, 2025 (old 230) and rules 227 to 229 of the Income-tax Rules, 2026. The Act does not define “domiciled”.");

      var nx = "<p class=\"nx\"><b>Next:</b> " + a("india-days-tracker", "count your days in India") + " and check " +
        a("residential-status-calculator", "your residential status") + " for the year you leave; " +
        a("repatriation-calculator", "move money abroad from NRO") + "; keep " + a("documents-checklist", "your documents") + " for your last return.</p>";
      return {
        verdict: verdict, sub: sub.join(" "),
        rows: rows,
        html: (whom ? "<p><b>Who to approach:</b> " + whom + "</p>" : "") + (steps.length ? "<ol class=\"lic-s\">" + steps.map(function (s) { return "<li>" + s + "</li>"; }).join("") + "</ol>" : ""),
        work: work, notes: notes, next: nx,
        n: { code: code, tcc: tcc, dom: dom === "yes" ? 1 : 0, f154: f[154], f155: f[155], f156: f[156], f157: f[157], f158: f[158], f159: f[159] },
        share: "Leaving India: " + verdict.replace(/<[^>]+>/g, "") + "."
      };
    }
  });
})();
