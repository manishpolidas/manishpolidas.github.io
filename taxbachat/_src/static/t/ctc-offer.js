/* CTC offer optimiser. Gross pay = CTC less employer PF and gratuity. Each tax-efficient part is moved out of the
   special allowance (CTC unchanged) and the tax is worked out again through TB.tax.compute in both regimes:
   employer NPS up to TB.tax.L.enpsOld / enpsNew of basic (section 124(1)-(2) of the Income-tax Act, 2025; 14% for
   government employers in both), meal card up to TB.tax.L.meal a meal and phone bills (rule 15 of the Income-tax Rules,
   2026; both regimes, this site's reading), LTA up to the travel cost (Schedule III Sl. No. 8, rule 278) and HRA
   (Sl. No. 11, TB.allow.hra) in the old regime only (section 202(2)(a)(i)). See tools/ctc_offer.py. */
(function () {
  var T = TB.T, M = T.money, L = TB.tax.L, R = Math.round, D = T.data() || { year: "" };
  var mailText = "", copyBox = null, copyMsg = null;
  var pc = function (x) { return R(x * 100) + "%"; };

  // s: the structure { enps, meal, phone, lta, hra }; the rest of gross pay is taxable salary.
  function tax(o, s, rg) {
    var rate = o.gov || rg === "new" ? L.enpsNew : L.enpsOld;
    var nps = Math.min(s.enps, rate * o.basic), sal = o.gross - s.meal - s.phone;
    if (rg === "new") return TB.tax.compute({ regime: "new", year: D.year, age: o.age, salary: sal, dedNew: nps }).total;
    var hraEx = o.rentY > 0 && s.hra > 0 ? TB.allow.hra(o.basic, s.hra, o.rentY, o.city).ex : 0;
    var ltaEx = Math.min(s.lta, o.travel);
    return TB.tax.compute({ regime: "old", year: D.year, age: o.age, salary: Math.max(0, sal - hraEx - ltaEx - o.pt),
      dedOld: Math.min(L.c80, o.c80) + o.dedx + nps }).total;
  }

  TB.tool({
    calc: function (v) {
      if (!(v.ctc > 0)) return { empty: true, emptySub: "Enter the CTC from your offer letter." };
      var basic = v.basic > 0 ? v.basic : R(v.ctc / 2), gross = v.ctc - (v.epf || 0);
      var o = { basic: basic, gross: gross, gov: v.employer === "gov", age: v.age || 0, rentY: 12 * (v.rent || 0),
        city: v.city === "other" ? "other" : "metro", travel: v.travel || 0, pt: v.pt || 0, c80: v.c80 || 0, dedx: v.dedx || 0 };
      var base = { enps: v.enps || 0, meal: v.meal || 0, phone: v.phone || 0, lta: v.lta || 0, hra: v.hra || 0 };
      var fixed = base.enps + base.meal + base.phone + base.lta + base.hra + basic;
      var special = gross - fixed;
      if (special < 0) return { empty: true, emptySub: "Basic, HRA and the parts you entered come to more than CTC less employer PF. Check the figures." };
      var days = v._given && v._given.days ? v.days : 240;
      var caps = {
        enps: R(L.enpsNew * basic),
        meal: R(L.meal * days),
        phone: 12 * (v.bills || 0),
        lta: o.travel,
        hra: o.rentY > 0 ? R(TB.allow.hra(basic, Infinity, o.rentY, o.city).ex) : 0 // the most HRA the rent and city can exempt
      };
      var t0 = { new: tax(o, base, "new"), old: tax(o, base, "old") };
      var items = [
        ["enps", "Employer NPS", "section 124", "Locked in NPS, not paid to you"],
        ["meal", "Meal card", "rule 15", "Spent on food"],
        ["phone", "Phone and internet reimbursement", "rule 15", "Against bills"],
        ["lta", "Leave travel allowance (LTA)", "Schedule III Sl. No. 8", "Against fares, old regime"],
        ["hra", "House rent allowance (HRA)", "Schedule III Sl. No. 11", "Old regime, with rent"]
      ];
      var left = special, all = Object.assign({}, base), rows = [], asks = [], n = { taxNew: t0.new, taxOld: t0.old, special: special };
      items.forEach(function (it) {
        var k = it[0], room = Math.max(0, caps[k] - base[k]);
        room = Math.min(room, left);
        if (k === "enps" && !o.gov) room = Math.min(room, Math.max(0, L.retireCap - (v.epf || 0) - base.enps));
        n[k] = room;
        if (room <= 0) return;
        var s = Object.assign({}, base); s[k] += room;
        var sNew = t0.new - tax(o, s, "new"), sOld = t0.old - tax(o, s, "old");
        n[k + "New"] = sNew; n[k + "Old"] = sOld;
        left -= room; all[k] += room;
        var cash = k === "enps" ? "−" + M(room) + " to NPS" : "Same";
        rows.push([it[1] + " (" + it[2] + ")", M(room), M(sNew), M(sOld), cash]);
        asks.push(it[1] + ": " + M(room) + " a year" + (k === "enps" ? " (within " + pc(L.enpsNew) + " of basic, section 124 of the Income-tax Act, 2025)" : k === "meal" ? " (meal card or vouchers)" : k === "phone" ? " (reimbursed against bills)" : k === "lta" ? " (claimed against travel bills)" : ""));
      });
      var t1 = { new: tax(o, all, "new"), old: tax(o, all, "old") };
      n.allNew = t0.new - t1.new; n.allOld = t0.old - t1.old;
      var best0 = Math.min(t0.new, t0.old), best1 = Math.min(t1.new, t1.old), bestRg = t1.new <= t1.old ? "new" : "old";
      n.best = best0 - best1;
      if (!rows.length) return { verdict: "Nothing more to ask for", sub: "The offer already uses the parts this page looks at, or there is no special allowance left to move.", n: n, rows: [["Tax, new regime", t0.new], ["Tax, old regime", t0.old]] };
      var verdict = "Ask HR to restructure: save about <em>" + M(n.best) + "</em> a year";
      var sub = "In the cheaper regime (" + bestRg + "), tax falls from " + M(best0) + " to " + M(best1) + " with the same CTC. New regime saves " + M(n.allNew) + "; old regime " + M(n.allOld) + ".";
      var table = { head: ["Part to ask for", "Room a year", "Tax saved, new", "Tax saved, old", "Take-home"], rows: rows };
      var notes = ["Each figure is one part on its own; together they save " + M(n.allNew) + " (new) or " + M(n.allOld) + " (old), not the sum."];
      if (!o.gov) notes.push("Government employers get " + pc(L.enpsNew) + " in both regimes; private employers " + pc(L.enpsOld) + " in the old regime. Employer PF, NPS and superannuation above " + M(L.retireCap) + " a year are a taxable perk (section 17(1)(h)).");
      notes.push("LTA covers two journeys in a block of four calendar years (rule 278); a year with no trip gives no exemption.");
      notes.push("A company car or fuel can help too: see the <a href=\"../company-car-perquisite-calculator/\">company car calculator</a>.");
      mailText = ["Subject: Salary structure for my offer", "", "Dear HR team,", "",
        "Thank you for the offer. Keeping the CTC of " + M(v.ctc) + " the same, could the special allowance be restructured to include the following, if company policy allows:", ""]
        .concat(asks.map(function (a, i) { return (i + 1) + ". " + a; }))
        .concat(["", "I understand each depends on your policy and payroll. I would be grateful if you could let me know what is possible.", "", "Regards,", "[Your name]"]).join("\n");
      return {
        verdict: verdict, sub: sub, table: table, n: n, notes: notes,
        rows: [["Tax now, new regime", t0.new], ["Tax now, old regime", t0.old], ["Tax with all parts, new regime", t1.new], ["Tax with all parts, old regime", t1.old], ["Special allowance left", left]],
        html: "<p><b>A polite email to HR</b></p><pre class=\"co-mail\">" + TB.esc(mailText) + "</pre>",
        hint: "Information, not advice. Whether a part is offered is your employer's policy. Nothing you enter leaves this browser.",
        csv: [table.head].concat(rows),
        mailText: mailText
      };
    },
    render: function (r) {
      mailText = r && !r.empty ? r.mailText || "" : "";
      if (copyBox) { copyBox.hidden = !mailText; copyMsg.textContent = ""; }
    },
    init: function () {
      var slot = document.getElementById("tx");
      if (!slot) return;
      copyBox = document.createElement("p"); copyBox.className = "co-copy"; copyBox.hidden = true;
      var b = document.createElement("button"); b.type = "button"; b.className = "btn ghost"; b.textContent = "Copy the email";
      copyMsg = document.createElement("span");
      copyBox.appendChild(b); copyBox.appendChild(document.createTextNode(" ")); copyBox.appendChild(copyMsg);
      slot.parentNode.insertBefore(copyBox, slot.nextSibling);
      b.addEventListener("click", function () {
        var done = function (ok) { copyMsg.textContent = ok ? "Copied." : "Could not copy: select the email and copy it."; };
        try { navigator.clipboard.writeText(mailText).then(function () { done(true); }, function () { done(false); }); }
        catch (e) { done(false); }
      });
    }
  });
})();
