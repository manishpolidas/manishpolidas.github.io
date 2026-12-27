/* Family trust or take-back transfer checker (tools/take_back_transfer.py): Income-tax Act, 2025, section 96 (income without the
   asset), 97 (revocable transfers, the lifetime exception, the date the power arises) and 98 (what is revocable). The
   extra tax is TB.tax.compute with the income less without it. */
(function () {
  var T = TB.T, P = TB.prop, M = P.M, CAP = 1e13;
  var ANS = { yes: "Yes", no: "No", unsure: "Not sure" };

  P.add("family-trust-or-take-back-transfer-checker", {
    calc: function (v) {
      var D = T.data(), inc = P.pos(v.inc), own = P.pos(v.g_inc), reg = v.g_reg === "old" ? "old" : "new";
      var ask = [v.c_asset || "unsure", v.c_inc || "unsure", v.c_pow || "unsure"], incOnly = v.gave === "income", trust = v.kind !== "person";
      var yes = ask.indexOf("yes") >= 0, open = ask.indexOf("unsure") >= 0, blank = ask.join() === "unsure,unsure,unsure";
      var no = function (s) { return { empty: true, emptySub: s }; };
      if (inc > CAP || own > CAP) return no("Enter smaller amounts. One of these is too large to work with.");
      if (!inc && !incOnly && blank) return no("Choose what the deed says, or enter the income it earned.");
      var td = P.valid(v.tdate) ? v.tdate : "", pd = P.valid(v.pdate) ? v.pdate : "";
      if (td > D.end) return no("Choose a handover date on or before " + P.day(D.end) + ".");
      if (td && pd && pd < td) return no("Choose a date for the power that is after the handover. Check both dates.");

      var who = trust ? "the beneficiary" : "the person who received it", them = trust ? "the trust or its beneficiary" : "the person who received it";
      var hint = [], notes = [], todo = [], code, mine = 0, rule, sub, from;
      var since = td ? P.day(td) : "The date you handed it over";
      var death = v.life === "death", ben = v.ben || "unsure", exc = death && ben === "no";

      if (incOnly) {
        code = "s96"; mine = inc; rule = "Section 96"; from = td ? P.day(td) : "The start";
        sub = "You kept the asset and gave away only its income.";
      } else if (yes && !exc) {
        code = "rev"; mine = inc; rule = "Sections 97(1) and 98"; from = since;
        sub = "You can take back the asset, its income or control of it" + (death ? ", and the exception needs you to get no benefit from the income." : ".");
        if (death && ben === "unsure") hint.push("<b>Check whether you get any benefit.</b> If you get none, the income is not yours until the power arises.");
      } else if (yes) {
        rule = "Section 97(2)";
        if (pd && pd <= D.end) {
          rule = "Section 97(3)"; from = P.day(pd);
          sub = "The power to take it back arose on " + P.day(pd) + ".";
          code = "arose"; mine = inc;
          if (pd > D.start) {
            if (v.aft > 0) {
              mine = Math.min(inc, v.aft);
              if (v.aft > inc) hint.push("<b>Check the income after that date.</b> It is more than the year’s income, so the year’s figure is used.");
            } else if (inc) hint.push("<b>Enter the income from " + P.day(pd) + ".</b> Without it, the whole year’s income is counted, which may be too much.");
            notes.push("The Act does not say how to split the year in which the power arises. This page counts the income from that date.");
          }
        } else {
          code = "wait"; from = "The date the power arises";
          sub = "It can’t be taken back while " + who + " is alive, and you get no benefit from the income.";
        }
      } else if (open) {
        code = "open"; rule = "Not decided"; from = "Depends on the deed";
        sub = "One yes would normally make the income yours.";
        hint.push("<b>Read the deed for the answers marked “Not sure”.</b>");
      } else {
        code = "none"; rule = "Sections 97 and 98 don’t apply"; from = "Not under this rule";
        sub = "Neither the asset, the income nor control can come back to you.";
        if (ben === "yes") hint.push("<b>You said you get a benefit from the income.</b> That may mean some income does come back to you. Check that answer.");
      }

      var tax = function (x) { return x ? TB.tax.compute({ regime: reg, year: D.year, other: own + x }).total - TB.tax.compute({ regime: reg, year: D.year, other: own }).total : 0; };
      var extra = tax(mine), risk = code === "open" ? tax(inc) : 0, yours = code === "s96" || code === "rev" || code === "arose";
      var OTHER = { spouse: ["your spouse", "99(1)"], sonwife: ["your son’s wife", "99(1)"], minor: ["your minor child", "99(1)(c)"] }[v.rec];
      var club = !yours && OTHER;
      if (club) hint.push("<b>Another rule may still tax you.</b> Income that benefits " + OTHER[0] + " can be yours under section " + OTHER[1] + ", even if you can’t take anything back.");

      var verdict = yours ? (inc ? "<em>" + M(mine) + "</em> is taxed as yours: <em>" + M(extra) + "</em> more tax" : "The income is taxed as <em>yours</em>")
        : code === "open" ? "Can’t say yet: <em>check the deed</em>"
          : club ? "The take-back rule <em>does not apply</em>" + (code === "wait" ? " for now" : "")
            : "The income is <em>not yours</em>" + (code === "wait" ? " for now" : " under this rule");
      if (risk) sub += " If so, you would pay " + M(risk) + " more tax.";

      var rows = [["Taxed on it", yours ? "You" : code === "open" ? "Not decided" : club ? "Depends on the clubbing rule" : them.charAt(0).toUpperCase() + them.slice(1)],
        ["Taxed as yours from", from], ["Rule", rule]];
      if (inc) {
        if (code !== "open" && !club) rows.push(["Income taxed as yours", mine], ["Income not yours", inc - mine]);
        if (yours) rows.push(["Your extra tax", extra]);
      }

      var t = [["Only the income was given (section 96)", incOnly ? "Yes" : "No", incOnly ? "Income is yours" : "Go on"]];
      if (!incOnly) {
        ["The asset can come back", "The income can come back", "You can take back control"].forEach(function (s, i) {
          t.push([s + " (section 98(b))", ANS[ask[i]], ask[i] === "yes" ? "Revocable" : ask[i] === "no" ? "Not revocable on this" : "Check the deed"]);
        });
        if (yes) {
          t.push(["Can’t be used while " + who + " is alive (section 97(2)(a))", death ? "Yes" : "No", death ? "First condition met" : "No exception"]);
          t.push(["You get no benefit from the income (section 97(2)(b))", ben === "no" ? "Yes" : ben === "yes" ? "No" : "Not sure", ben === "no" ? "Second condition met" : "No exception"]);
        }
      }

      var work = [];
      if (yours && inc) work = [["Income counted as yours", rule, mine],
        ["Your tax without it", "On " + M(own) + ", " + reg + " regime", TB.tax.compute({ regime: reg, year: D.year, other: own }).total],
        ["Your tax with it", "On " + M(own + mine), TB.tax.compute({ regime: reg, year: D.year, other: own + mine }).total], ["Extra tax", "The difference", extra]];
      if (td && td > D.start && inc) notes.push("You handed it over during this tax year. Enter only the income earned since then; what it earned before was yours anyway.");
      if (yours) {
        notes.push("The holder of the asset can be asked to pay the part of your tax that comes from this income (section 100).");
        todo.push("Show this income in your own return, under the head it belongs to.", "Ask for any TDS on it to be credited to you.");
        if (code === "rev") todo.push("Before you change the deed, ask a lawyer and a chartered accountant what giving up the power would do.");
      } else if (code === "wait") todo.push("Note the clause and the date the power would arise. The income is yours from then.");
      else if (code === "open") todo.push("Look for clauses on revoking, cancelling, returning the property or changing who benefits.");
      if (code === "none") todo.push("Keep the deed, in case you are asked to show that nothing can come back to you.");
      return {
        verdict: verdict, sub: sub, hint: hint.join("<br>"), rows: rows, table: { head: ["Test", "Your answer", "What it means"], rows: t }, work: work, notes: notes,
        next: "<p><b>What to do</b></p><ul><li>" + todo.join("</li><li>") + "</li></ul>",
        n: { code: code, mine: mine, extra: extra, risk: risk, club: club ? 1 : 0 },
        text: T.strip(verdict) + ". " + T.strip(sub), csv: [["Item", "Value"]].concat(rows, [["Test", "Your answer", "What it means"]], t)
      };
    }
  });
})();
