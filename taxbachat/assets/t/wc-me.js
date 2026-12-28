/* What changed for me in 2026-27: your tax in both years, the new section numbers that apply to you, forms, deadlines, actions. */
(function () {
  var T = TB.T, M = T.money, D = T.data() || { sec: {}, dl: [] };
  var ul = function (a) { return "<ul class=\"wc-d\">" + a.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>"; };
  var tbl = function (h, r) {
    return "<table class=\"tbl\"><thead><tr>" + h.map(function (x) { return "<th>" + x + "</th>"; }).join("") + "</tr></thead><tbody>" +
      r.map(function (x) { return "<tr>" + x.map(function (c) { return "<td>" + c + "</td>"; }).join("") + "</tr>"; }).join("") + "</tbody></table>";
  };
  var MN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var fmtD = function (iso) { var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(iso || ""); return m ? (+m[3]) + " " + MN[+m[2] - 1] + " " + m[1] : iso; };
  var link = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };

  // Which saved-or-typed facts bring which sections in. regime: where the section works (both, old, new).
  function pick(v) {
    var old = v.regime === "old", L = [], add = function (slug, why) { if (D.sec[slug]) L.push({ slug: slug, why: why }); };
    var ded = v.d80c + v.d80d + v.nps1b + v.d80g + v.d80e + v.home + v.hra;
    if (v.salary > 0) add("standard-deduction", "You have salary.");
    if (v.salary > 0 || v.other > 0) add(old ? "choose-the-cheaper-regime" : "rebate-87a-new-regime", old ? "You are on the old regime; the new one may now cost less." : "Your rebate comes from this section.");
    if (v.rent > 0 || v.hra > 0) add("hra-exemption", "You pay rent or claim HRA.");
    if (v.d80c > 0) add("section-80c", "You invest under 80C.");
    if (v.d80d > 0) add("health-insurance-80d", "You pay for health insurance.");
    if (v.nps2 > 0) add("employer-nps-contribution", "Your employer pays into NPS.");
    if (v.nps1b > 0) add("nps-extra-50000", "You add to NPS yourself.");
    if (v.home > 0) add("home-loan-interest-24b", "You pay home-loan interest.");
    if (v.d80g > 0) add("donations-80g", "You give to charity.");
    if (v.d80e > 0) add("education-loan-interest-80e", "You pay education-loan interest.");
    if (v.other > 0) add(v.age >= 60 ? "deposit-interest-for-seniors-80ttb" : "savings-interest-80tta", "You have interest income.");
    if (v.biz > 0) add(v.bt === "prof" ? "presumptive-tax-for-professionals" : "presumptive-tax-for-small-business", "You declare business or professional profit.");
    if (v.ltcg > 0 || v.stcg > 0) { add("ltcg-exemption-on-shares", "You have gains on listed shares or funds."); add("long-term-holding-periods", "Holding periods decide the rate."); }
    if (v.kids) add("childrens-education-allowance", "You get this allowance.");
    if (v.perq) add("meal-vouchers", "Your employer gives you benefits in kind.");
    return { list: L, ded: ded };
  }

  TB.tool({
    calc: function (v) {
      var typed = v.salary + v.other + v.ltcg + v.stcg + v.biz;
      if (!(typed > 0)) return { empty: true, emptySub: "Enter your salary or other income to start." };
      var old = v.regime === "old", reg = old ? "old" : "new", F = [];
      var p = pick(v);

      // Presumptive profit: 50% for a profession, 6% or 8% of receipts for a business.
      var bizProfit = Math.round(v.biz * (v.bt === "prof" ? 0.5 : v.bt === "c" ? 0.08 : 0.06));
      var other = v.other + bizProfit;
      var L = TB.tax.L, senior = v.age >= 60;
      // 80D: one box, so the cap is the self limit plus the parents' highest limit (25,000/50,000 and 50,000).
      var d80dCap = (senior ? L.d80Senior : L.d80) + L.d80Senior, d80d = Math.min(v.d80d, d80dCap);
      // Employer NPS: 10% (old) or 14% (new) of basic pay and DA; basic is taken as 40% of salary, and the shared 7.5 lakh cap on employer contributions applies.
      var basic = v.salary * 0.4;
      var empFor = function (rg) { return Math.min(v.nps2, Math.round(basic * (rg === "old" ? L.enpsOld : L.enpsNew)), L.retireCap); };
      var emp = empFor(reg), empAlt = empFor(old ? "new" : "old");
      // Your own NPS: TB.tax.npsOwn, the rule every page shares. Over ₹50,000 it counts under 80CCD(1), up to 10% of basic
      // (20% of income without a salary), inside the 80C limit.
      var own = TB.tax.npsOwn(v.nps1b, v.salary > 0 ? L.enpsOld * basic : 0.2 * other, v.d80c);
      var dedOldNo80g = own.c80 + d80d + own.b1 + v.d80e + v.hra;
      // 80G: category unknown here, so it is capped at the 10% qualifying limit of adjusted gross total income (50% and 100% categories are not told apart).
      var hpLoss = v.home ? Math.min(v.home, L.hpLoss) : 0;
      var agti = Math.max(0, v.salary - L.stdOld + other + v.ltcg + v.stcg - dedOldNo80g - empFor("old") - hpLoss);
      var d80g = Math.min(v.d80g, Math.round(agti * 0.1)), d80gCut = v.d80g > d80g;
      var dedOld = dedOldNo80g + d80g;
      var base = { salary: v.salary, other: other, age: v.age, ltcg112a: v.ltcg, stcg111a: v.stcg, hp: old && v.home ? -Math.min(v.home, L.hpLoss) : 0,
        dedOld: dedOld + emp, dedNew: emp };
      var altBase = Object.assign({}, base, { dedOld: dedOld + empAlt, dedNew: empAlt, hp: old ? 0 : (v.home ? -Math.min(v.home, L.hpLoss) : 0) });
      var cmp = function (y, r, bs) { return TB.tax.compute(Object.assign({}, bs || base, { year: y, regime: r })); };
      var a = cmp("2025-26", reg), b = cmp("2026-27", reg), a2 = cmp("2025-26", old ? "new" : "old", altBase), b2 = cmp("2026-27", old ? "new" : "old", altBase);
      var d = a.total - b.total;
      // Budget day: once static/tax.js holds next year's figures, the same income on them, as a third column. The 2026-27
      // answer above it, the card and the headline do not change.
      var X = TB.tax.NEXT, c1 = 0, c2 = 0;
      if (X) {
        var NL = TB.tax.limitsFor("next"), nOwn = TB.tax.npsOwn(v.nps1b, v.salary > 0 ? NL.enpsOld * basic : 0.2 * other, v.d80c, null, NL);
        var nHp = v.home ? -Math.min(v.home, NL.home24b, NL.hpLoss) : 0, nDed = nOwn.c80 + nOwn.b1 + v.d80e + v.hra + Math.min(v.d80d, (senior ? NL.d80Senior : NL.d80) + NL.d80Senior);
        nDed += Math.min(v.d80g, Math.round(Math.max(0, v.salary - NL.stdOld + other + v.ltcg + v.stcg - nDed - empFor("old") + nHp) * 0.1));
        var nx = function (r) {
          return TB.tax.compute({ year: "next", regime: r, salary: v.salary, other: other, age: v.age, ltcg112a: v.ltcg, stcg111a: v.stcg,
            hp: r === "old" ? nHp : 0, dedOld: nDed + empFor("old"), dedNew: empFor("new") }).total;
        };
        c1 = nx(reg); c2 = nx(old ? "new" : "old");
      }
      var oth = old ? "new" : "old", cheaper = b2.total < b.total ? oth : reg;

      // (1) the two years
      var why = d === 0 ? "The slabs, the " + M(TB.tax.stdFor("2026-27")) + " standard deduction (" + M(TB.tax.L.stdOld) + " in the old regime) and the rebate are the same in both years, so this income is taxed alike. What changed is the law and its numbering."
        : d > 0 ? "You pay " + M(d) + " less in 2026-27 on this income." : "You pay " + M(-d) + " more in 2026-27 on this income.";
      var s1 = "<h3>1. Your tax, same income, both years</h3>" + tbl(["", "2025-26", "2026-27"].concat(X ? [X.label] : []), [
        [(old ? "Old" : "New") + " regime (yours)", M(a.total), M(b.total)].concat(X ? [M(c1)] : []), [(old ? "New" : "Old") + " regime", M(a2.total), M(b2.total)].concat(X ? [M(c2)] : [])]) +
        (X ? "<p>" + X.note + " On the same income, your regime would cost " + (c1 === b.total ? "the same as" : M(Math.abs(c1 - b.total)) + (c1 < b.total ? " less than" : " more than")) + " in 2026-27" +
          (c2 < c1 ? ", and the " + (old ? "new" : "old") + " regime " + M(c1 - c2) + " less than that" : "") + ".</p>" : "") +
        "<p>" + why + (b2.total < b.total ? " For 2026-27 the " + oth + " regime would cost " + M(b.total - b2.total) + " less on these figures." : "") + "</p>" +
        (v.d80d > d80dCap ? "<p class=\"small\">80D is counted up to " + M(d80dCap) + " here (self and parents together); your entry was higher.</p>" : "") +
        (d80gCut ? "<p class=\"small\">Donations are counted up to 10% of your adjusted income (" + M(d80g) + "). Some gifts qualify for only half, so check the category with your tax adviser.</p>" : "") +
        (v.nps2 > emp ? "<p class=\"small\">Employer NPS is counted up to " + (old ? "10%" : "14%") + " of basic pay and DA (basic taken as 40% of salary).</p>" : "") +
        (v.perq || v.kids ? "<p>Some tax-free limits for employer benefits rose under the Income-tax Rules, 2026 (for example the children’s education allowance and meal value). See the " + link("changes", "changes page") + ".</p>" : "");

      // (2) sections that apply
      var rows = p.list.map(function (x) {
        var s = D.sec[x.slug], no = s[3] === "old" && !old, nw = s[3] === "new" && old;
        return "<div class=\"wc-s" + (no || nw ? " wc-no" : "") + "\"><p><b>" + link(x.slug, s[0]) + "</b>: " + (s[1] ? "section " + s[1] + " becomes " : "now ") + "<b>" + (s[2] ? "section " + s[2] : "(no new number listed)") + "</b></p>" +
          "<p>" + x.why + (no ? " It works only in the old regime, so it does nothing for you while you use the new one." : nw ? " It works only in the new regime." : "") + "</p></div>";
      });
      var s2 = "<h3>2. Your claims, with their new section numbers (Income-tax Act, 2025)</h3>" + (rows.length ? rows.join("") : "<p>Nothing you entered carries a new number.</p>") +
        "<p class=\"small\">Numbers are from this site’s section finder. Confirm on the e-filing portal before you quote one.</p>";

      // (3) forms
      var forms = [];
      if (v.salary > 0) forms.push("<b>Form 16 is now Form 130</b> from 2026-27. Your employer issues it after the year ends. For 2025-26 you still get Form 16.");
      if (v.salary > 0) forms.push("<b>Form 12BB is now Form 124</b>, your declaration to your employer for rent, 80C and similar claims.");
      if (v.other > 0 || v.ltcg > 0) forms.push("<b>Forms 15G and 15H are now Form 121</b> if you ask a bank to stop TDS on interest.");
      forms.push("Form 26AS and the AIS are still how you check your TDS. ITR form names and numbers for 2026-27 are not confirmed here: use what the e-filing portal shows.");
      var s3 = "<h3>3. Forms you will see</h3>" + ul(forms);

      // (4) deadlines for you
      var who = ["all"];
      if (v.salary > 0) who.push("sal");
      if (v.age >= 60) who.push("senior");
      if (v.biz > 0 || v.bt === "x") who.push("biz");
      if (v.ltcg > 0 || v.stcg > 0 || v.other > 0) who.push("inv");
      var dls = D.dl.filter(function (x) { return x[3].some(function (w) { return who.indexOf(w) >= 0; }) && TB.daysLeft(x[0]) >= 0; }).slice(0, 6);
      var s4 = "<h3>4. Dates that apply to you</h3>" + (dls.length ? "<ul class=\"wc-d\">" + dls.map(function (x) {
        var n = TB.daysLeft(x[0]);
        return "<li><b>" + x[2] + "</b>: " + fmtD(x[0]) + ", " + (n === 0 ? "today" : n + (n === 1 ? " day" : " days") + " left") + (x[4] !== "set" ? " (usual date: confirm)" : "") + (x[6] ? " " + link(x[6], x[7] || "More") : "") + "</li>";
      }).join("") + "</ul>" : "<p>No dated item left for you this year. See the " + link("calendar", "tax calendar") + ".</p>");

      // (5) actions
      var act = [];
      if (v.salary > 0) act.push("When you get Form 130, check it against your AIS and Form 26AS (" + link("check-ais-and-form-26as", "how") + ").");
      if (b2.total < b.total) act.push("Compare regimes: the " + oth + " regime is " + M(b.total - b2.total) + " cheaper on these figures (" + link("choose-the-cheaper-regime", "choose the cheaper regime") + ").");
      if (old && ded0(v)) act.push("Hand your proofs to your employer on Form 124 so TDS is not too high in the last months.");
      if (!old && p.ded > 0) act.push("You entered old-regime claims; they do nothing in the new regime, so do not rely on them.");
      if (v.biz > 0) act.push("With presumptive tax you pay advance tax once, by 15 March (" + link("advance-tax-by-15-march", "advance tax") + ").");
      if (v.ltcg > 0) act.push("Listed-share gains: the ₹1.25 lakh exemption resets each tax year (" + link("harvest-long-term-gains", "harvest gains") + ").");
      act.push("Read the full " + link("changes", "list of changes in the law") + " for anything not covered here.");
      var s5 = "<h3>5. What to do</h3>" + ul(act);

      var n = { n2025: a.total, n2026: b.total, diff: d, sections: p.list.length, deadlines: dls.length, cheaper: cheaper === reg ? 0 : 1 };
      if (X) n.n2027 = c1, n.n2027b = c2;
      p.list.forEach(function (x) { n["s_" + x.slug] = 1; });
      var big = v.showfig ? M(b.total) : p.list.length + (p.list.length === 1 ? " change" : " changes");
      var card = { title: "What changed for me in 2026-27", big: big, sub: v.showfig ? "my tax for 2026-27, same slabs as last year" : "touch my tax return this year. Checked free and private.",
        regime: reg, text: "I checked what changed for me in 2026-27 under the new Income-tax Act" + (v.showfig ? ": my tax is " + M(b.total) : ".") };
      var btns = "<div class=\"dg-btns\"><button type=\"button\" class=\"btn\" data-dgcard=\"1\">Make a share card</button>" +
        "<button type=\"button\" class=\"btn ghost\" data-dgwa=\"1\">Share on WhatsApp</button></div><p class=\"small\">" +
        (v.showfig ? "The card shows your 2026-27 tax figure and nothing else." : "The card shows only how many changes apply to you, no rupee figure.") + "</p>";
      return {
        verdict: d === 0 ? "Your tax is <em>the same</em> in 2026-27: " + M(b.total) : d > 0 ? "<em>" + M(d) + " less</em> tax in 2026-27: " + M(b.total) : "<em>" + M(-d) + " more</em> tax in 2026-27: " + M(b.total),
        sub: p.list.length + " of your claims or sources carry a new section number. " + why,
        html: s1 + s2 + s3 + s4 + s5 + btns,
        hint: "Information, not advice. Section and form names come from this site’s data; check them on the e-filing portal.",
        n: n, card: card,
        text: "What changed for me in 2026-27: tax " + M(a.total) + " in 2025-26, " + M(b.total) + " in 2026-27; " + (X ? M(c1) + " in " + X.label + "; " : "") + p.list.length + " section numbers apply.",
        csv: [["Item", "Old law", "Income-tax Act, 2025"]].concat(p.list.map(function (x) { var s = D.sec[x.slug]; return [s[0], s[1], s[2]]; }))
      };
    },
    init: function (ctx) { if (TB.dg && TB.dg.wire) TB.dg.wire(ctx); }
  });
  function ded0(v) { return v.d80c + v.d80d + v.nps1b + v.hra + v.home + v.d80g + v.d80e > 0; }
})();
