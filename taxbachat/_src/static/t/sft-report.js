/* High-value transaction report checker: which of the year's transactions a reporter puts in its statement of
   financial transaction (section 508(1) of the Income-tax Act, 2025; rule 237 of the Income-tax Rules, 2026,
   Form No. 165). The levels come from tools/sft_report.py through TB.T.data(). */
(function () {
  var T = TB.T, D = T.data(), ITEMS = D.items;
  var KEEP = {
    sav: "Where the cash came from: salary withdrawals, sale receipts, a gift letter from a relative, your cash book.",
    curd: "The business’s cash book and sales register, matching the deposits.",
    curw: "What the cash was used for: wages, purchases, the cash book.",
    dd: "Where the cash for the drafts came from.",
    td: "Where the money for the deposits came from. The interest goes in your return every year.",
    ccc: "Where the cash for the card bills came from, and your card statements.",
    cco: "Your card statements, and income in your return that supports the spending.",
    bond: "Allotment or contract notes, and where the money came from.",
    shr: "Allotment letters, and where the money came from.",
    bb: "The buy-back offer letter and what you paid for the shares.",
    fx: "Why you bought it (travel, study, a gift abroad) and receipts for any tax collected at source, which you can claim in your return.",
    prem: "Policy documents, and where the money came from.",
    prop: "The deed and the stamp duty value. Selling: work out the capital gain. Buying: check TDS on the price.",
    stp: "The stamp paper receipt and what it was for.",
    cash: "The bill. The seller should not take ₹2 lakh or more in cash from one person (section 186); pay through a bank next time."
  };

  var SHORT = {
    sav: "Savings account cash deposits", curd: "Current account cash deposits", curw: "Current account cash withdrawals",
    dd: "Cash for drafts or pay orders", td: "New fixed deposits", ccc: "Card bills paid in cash", cco: "Card bills paid other ways",
    bond: "Bonds or debentures from the issuer", shr: "Shares from the issuing company", bb: "Shares sold in a buy-back",
    fx: "Foreign currency bought", prem: "Insurance premium", prop: "Property deal", stp: "Stamp paper, one purchase",
    cash: "Cash purchase from an audited business"
  };
  function lv(it, pan) { return !pan && it.np ? it.np : it.lim; }
  function hit(it, amt, pan) { var l = lv(it, pan); return it.gt ? amt > l : amt >= l; }

  TB.tool({
    calc: function (v) {
      var pan = v.pan !== "n", rows = [], rep = [], near = [], flags = {}, any = false;
      ITEMS.forEach(function (it) {
        var amt = v[it.id] || 0;
        if (it.id === "prop") amt = Math.max(v.prop || 0, v.sdv || 0);
        if (!(amt > 0)) return;
        any = true;
        var l = lv(it, pan), h = hit(it, amt, pan);
        flags[it.id] = h ? 1 : 0;
        if (h) rep.push(it);
        else if (amt >= 0.8 * l) near.push(it);
        var at = (it.gt ? "more than " : "") + T.money(l) + (it.gt ? "" : " or more");
        rows.push({ cls: h ? "hi" : "", cells: [SHORT[it.id] + " (reported at " + at + ")", amt, h ? "Reported" : "Not reported"] });
      });
      if (!any) return { empty: true, emptySub: "Enter a year’s total to see whether it is reported." };
      var r = {
        n: { count: rep.length, near: near.length },
        table: { head: ["Transaction", "Your amount", "Result"], rows: rows },
        notes: []
      };
      Object.keys(flags).forEach(function (k) { r.n[k] = flags[k]; });
      if (rep.length) {
        r.verdict = rep.length === 1 ? "<em>1</em> of these is likely to be reported"
          : "<em>" + rep.length + "</em> of these are likely to be reported";
        r.sub = "In Form No. 165, filed by " + (rep.length === 1 ? "the reporter" : "each reporter") +
          " by 31 May after the year ends (rule 237). Being reported is not a tax.";
        r.html = '<p><b>What to keep ready</b></p><ul class="sf-do">' + rep.map(function (it) {
          return "<li><b>" + SHORT[it.id] + "</b>, reported by " + it.who.replace(/^The /, "the ") + ". " + KEEP[it.id] + "</li>";
        }).join("") + "</ul>";
      } else {
        r.verdict = "<em>None</em> of these reaches a reporting level";
        r.sub = "On what you entered, no reporter has to include them in its statement of financial transaction.";
      }
      if (near.length) r.hint = "Close to the level: " + near.map(function (it) { return SHORT[it.id].toLowerCase(); }).join("; ") +
        ". The reporter adds up the whole financial year, so later amounts can take it over.";
      if (v.prop > 0 || v.sdv > 0) r.notes.push("Property is checked on the higher of the price (" + T.money(v.prop || 0) +
        ") and the stamp duty value (" + T.money(v.sdv || 0) + "): either at the level is enough.");
      if (v.joint) r.notes.push("Joint accounts and transactions: the reporter shows the whole amount against each holder (rule 237(3)(c)), so each of you may see it in your AIS.");
      if (!pan) r.notes.push("Without a PAN, the levels are lower for cash deposits, drafts, foreign currency, stamp paper and insurance premium.");
      r.notes.push("Each reporter adds up only what it holds for you. Check each bank, card issuer and insurer separately; two banks with amounts under the level each are not reported, even if together they are over it.");
      r.notes.push("How an entry shows in your AIS is not set out in rule 237. Check the AIS on the e-filing portal.");
      r.csv = [["Transaction", "Your amount", "Result"]].concat(rows.map(function (x) { return x.cells; }));
      return r;
    }
  });
})();
