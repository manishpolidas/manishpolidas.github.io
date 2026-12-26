/* Money arrived note: is a large sum taxed (gift rule of section 92 with TB.tax.L.giftFree and TB.tax.compute, as on
   the gift tax calculator), does the way it came break a cash rule (limits from tools/cash_rules.py LAW), what to record
   now, and a printable note with blank lines for names. No names are typed; only numbers and fixed words go into the
   result. Data from tools/money_arrived.py. */
(function () {
  var T = TB.T, D = T.data(), LAW = D.law, LK = D.links, LIM = TB.tax.L.giftFree;

  function day(s) { var m = /^(\d{4})-(\d\d)-(\d\d)$/.exec(s || ""); return m ? m[3] + "-" + m[2] + "-" + m[1] : "____________"; }
  function li(a) { return '<ul class="ma-l">' + a.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>"; }

  var cfg = {
    calc: function (v) {
      var amt = v.amt || 0, kind = v.kind || "gift", rel = v.rel || "parent", cash = v.mode === "cash";
      if (!amt) return { empty: true, emptySub: "Enter the amount you received." };
      var relative = D.relok.indexOf(rel) >= 0, gift = kind === "gift", loan = kind === "loan";
      var n = { taxable: 0, extra: 0, cashbad: 0, exempt: 0, review: 0 };
      var why, rec = [], notes = [];

      if (gift && !relative) {
        var tot = (v.prior || 0) + amt;
        n.taxable = tot > LIM ? tot : 0;
        if (n.taxable) {
          var reg = v.regime === "old" ? "old" : "new", inc = v.inc || 0;
          var earlier = (v.prior || 0) > LIM ? v.prior : 0;   // already taxable before this gift
          n.extra = TB.tax.compute({ regime: reg, other: inc + n.taxable }).total - TB.tax.compute({ regime: reg, other: inc + earlier }).total;
        }
        why = n.taxable ? "Money gifts from non-relatives come to " + T.money(tot) + " this year, over " + T.money(LIM) +
          ": the whole " + T.money(tot) + " is your income (section 92(2)(m))."
          : "Money gifts from non-relatives come to " + T.money(tot) + " this year, not over " + T.money(LIM) + ": not taxed. Count any later ones too.";
      } else if (gift || kind === "wedding" || kind === "will") {
        n.exempt = 1;
        why = gift ? "A gift from a relative is not taxed, whatever its size (section 92(3)(a))."
          : kind === "wedding" ? "Gifts received on your own marriage are not taxed, from anyone (section 92(3)(b))."
          : "Money under a will or by inheritance is not taxed (section 92(3)(c)). India has no inheritance tax.";
      } else if (loan) {
        why = "A loan is not income: you have to pay it back. Interest you pay on it is the lender’s income.";
      } else {
        n.review = 1;
        why = kind === "claim" ? "Whether a claim is taxed depends on what it is for. This page does not work it out: see the " +
          LK["life-insurance-maturity-tax-calculator"] + " or the " + LK["damaged-property-insurance-gain-calculator"] + "."
          : "The money from a sale is not itself income, but a gain on what you sold may be. See the " +
          LK["capital-gain-type-finder"] + " or the " + LK["personal-asset-sale-checker"] + ".";
      }

      // Cash rules: a loan of LAW.take or more (section 185); anything else of LAW.recv or more from one person (section 186).
      if (cash) {
        var lim = loan ? LAW.take : LAW.recv;
        if (amt >= lim) {
          n.cashbad = 1;
          notes.push("Taking " + T.money(amt) + " in cash breaks section " + (loan ? "185 (loans of " : "186 (") + T.money(lim) +
            " or more" + (loan ? ")" : " from one person in a day, for one transaction or one event)") +
            ". The penalty can equal the amount and falls on you as the receiver, unless there was reasonable cause. See the " + LK["cash-rules-checker"] + ".");
        }
      }

      if (gift || kind === "wedding") rec.push("A note signed by the giver: print the one below.", "Your bank statement showing the credit, and if you can, the giver’s statement showing it leave their account.");
      if (kind === "wedding") rec.push("A list of who gave what at the wedding (name, amount, how), made while you still remember.");
      if (kind === "will") rec.push("A copy of the will, probate or succession certificate, the death certificate and the bank’s letter moving the money to you.", "If you inherited things as well as money, their cost for a later sale is worked out on the " + LK["inherited-gifted-asset-cost-finder"] + ".");
      if (loan) rec.push("A loan note with the repayment dates, signed by both: make it on the " + LK["family-loan-note-generator"] + ".", "Repay through a bank, so each payment shows.");
      if (kind === "claim") rec.push("The claim settlement letter and the policy or award it was paid under.");
      if (kind === "sale") rec.push("The sale agreement or invoice, and the proof of what you paid for the thing sold.");
      if (n.taxable) rec.push("Show " + T.money(n.taxable) + " in your return as income from other sources.");
      if ((gift || kind === "wedding") && rel === "spouse") notes.push("Money from your spouse is not taxed when received, but what you earn on it can be taxed in their hands: see the " + LK["whose-income-is-it-clubbing-checker"] + ".");

      var verdict = n.taxable ? "<em>" + T.money(n.taxable) + "</em> is taxable as your income" + (n.extra ? ", adding about <em>" + T.money(n.extra) + "</em> of tax" : "")
        : n.review ? "It <em>depends</em> on what the money is for"
        : loan ? "A loan is <em>not taxed</em> as income" : "<em>Not taxed</em> when received";
      if (n.cashbad) verdict += "; the <em>cash</em> breaks a rule";

      var title = gift || kind === "wedding" ? "Gift letter" : loan ? "" : "Record of money received";
      var h = '<div class="ma-scr"><p>' + why + "</p><p><b>Record to make now</b></p>" + li(rec) + "</div>";
      if (title) {
        var how = cash ? "in cash" : "through a bank (cheque, draft or electronic transfer)";
        var body = gift || kind === "wedding"
          ? "I, ______________________________ (giver), give ______________________________ (receiver)" +
            (gift ? ", who is my " + (D.rels[rel] || "______________") + "," : "") + " the sum of " + T.money(amt) + " on " + day(v.on) + ", " + how +
            (kind === "wedding" ? ", as a gift on the occasion of their marriage" : "") +
            ", out of love and affection and without anything in return. It is a gift and is not to be repaid."
          : "I, ______________________________, received " + T.money(amt) + " on " + day(v.on) + ", " + how + ", from ______________________________ as " +
            (kind === "will" ? "my share under a will or an inheritance" : kind === "claim" ? "a claim or compensation" : "the price of something I sold") + ".";
        h += '<div class="ma-note"><h3>' + title + "</h3><p>" + body + "</p><p>Giver’s PAN (optional): ______________ &nbsp; Place: ______________</p>" +
          '<div class="ma-sig"><div>' + (title === "Gift letter" ? "Giver’s signature and date" : "Signature and date") + "</div><div>" +
          (title === "Gift letter" ? "Receiver’s signature" : "Witness") + "</div></div>" +
          '<p class="ma-legal">A plain record, not a legal document. Keep it with the bank statement. Print this page to print only the note.</p></div>';
      }

      var rows = [["Amount", T.money(amt)], ["What it is", D.kinds[kind]], ["Taxable now", T.money(n.taxable)], ["Cash rule broken", n.cashbad ? "Yes" : "No"]];
      if (n.extra) rows.push(["Extra tax, about", T.money(n.extra)]);
      return { verdict: verdict, sub: why.replace(/<[^>]+>/g, ""), rows: rows, html: h, notes: notes, n: n,
        share: "Money received " + T.money(amt) + ": taxable " + T.money(n.taxable) + "." };
    },
    init: function () { document.body.classList.add("ma-pg"); }
  };
  TB.calc["money-arrived-note"] = cfg.calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "money-arrived-note") TB.tool(cfg);
})();
