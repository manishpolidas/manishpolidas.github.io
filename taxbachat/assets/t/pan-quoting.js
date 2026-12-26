/* PAN quoting checker: rules 159, 160 and 161 of the Income-tax Rules, 2026 (section 262 of the Income-tax Act,
   2025). The table, the limits and the penalty come from tools/pan_quoting.py through TB.T.data(). */
(function () {
  var T = TB.T, D = T.data(), L = D.law, NRFREE = D.nrfree, BY = {};
  D.txn.forEach(function (t) { BY[t.k] = t; });

  function doList(items) {
    return '<p><b>What to do</b></p><ul class="pq-do">' + items.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>";
  }

  /* Is the transaction inside rule 159(1)? Returns { hit, lim, val, why, words } */
  function test159(t, v) {
    var amt = v.amt || 0;
    switch (t.thr) {
      case "all": return { hit: true, lim: 0, val: 0, words: "Every such transaction" };
      case "gt": return { hit: amt > t.lim, lim: t.lim, val: amt, words: "More than " + T.money(t.lim) };
      case "hotel":
        if (v.mode === "other") return { hit: false, lim: t.lim, val: amt, words: "More than " + T.money(t.lim) + " in cash", other: true };
        return { hit: amt > t.lim, lim: t.lim, val: amt, words: "More than " + T.money(t.lim) + " in cash" };
      case "cash": return { hit: (v.ytd || 0) >= L.cash159, lim: L.cash159, val: v.ytd || 0,
        words: T.money(L.cash159) + " or more in the financial year" };
      case "td":
        var one = v.tdone || 0, yr = Math.max(v.tdyear || 0, one);
        return { hit: one > L.td_one || yr > L.td_year, lim: L.td_one, val: one, yr: yr,
          words: "More than " + T.money(L.td_one) + " at a time, or more than " + T.money(L.td_year) + " in the financial year" };
      case "prop":
        var p = v.price || 0, s = v.sdv || 0;
        return { hit: p > L.prop || s > L.prop, lim: L.prop, val: Math.max(p, s),
          words: "Price or stamp duty value more than " + T.money(L.prop) };
      case "acct": return { hit: v.acct !== "bsbd", lim: 0, val: 0,
        words: "Every account except a basic savings bank deposit account" };
    }
    return { hit: false, lim: 0, val: 0, words: "" };
  }

  function needsInput(t, v) {
    if (t.thr === "gt" || t.thr === "hotel") return v._given && v._given.amt ? "" : "Enter the amount of this transaction.";
    if (t.thr === "cash") return v._given && v._given.ytd ? "" : "Enter the cash for the financial year, including this one.";
    if (t.thr === "td") return (v.tdone || v.tdyear) ? "" : "Enter this deposit.";
    if (t.thr === "prop") return (v.price || v.sdv) ? "" : "Enter the price or the stamp duty value.";
    return "";
  }

  var cfg = {
    calc: function (v) {
      var t = BY[v.txn] || BY.goods, who = ["ind", "cof", "nr", "gov"].indexOf(v.who) >= 0 ? v.who : "ind";
      var miss = needsInput(t, v);
      if (miss) return { empty: true, emptySub: miss };
      var hasPan = v.pan !== "n", r = test159(t, v);
      var r161 = (t.thr === "cash" && r.val >= L.cash161) || (t.k === "acct" && v.acct === "cur");
      var o = { n: { item: t.sl, hit: r.hit ? 1 : 0, r161: r161 ? 1 : 0, need: 0, f97: 0, apply: 0, parent: 0 },
        rows: [["Rule 159 item", String(t.sl)]], notes: [] };
      var info = "<p><b>When PAN is needed:</b> " + r.words + ".</p><p><b>Who checks it:</b> " + t.who + ".</p>";
      if (r.lim && t.thr !== "td") o.rows.push([t.thr === "cash" ? "Cash in the year" : t.thr === "prop" ? "Higher of price and stamp value" : "This transaction", r.val]);
      if (t.thr === "td") { o.rows.push(["This deposit", r.val]); o.rows.push(["Time deposits in the year", r.yr]); }
      if (t.thr === "cash") o.rows.push(["Rule 161 level", L.cash161]);

      if (who === "gov") {
        o.verdict = "PAN rule does <em>not apply</em>";
        o.sub = "Rule 159(1) does not apply to the Central Government, a State Government or a consular office (rule 159(6)(a)), nor does rule 161 (rule 161(2)).";
        o.html = info;
        return o;
      }
      if (who === "nr" && NRFREE.indexOf(t.sl) >= 0) {
        o.verdict = "PAN is <em>not needed</em>";
        o.sub = "Rule 159(1) does not apply to a non-resident for item " + t.sl + " (rule 159(6)(b)).";
        o.html = info;
        return o;
      }
      if (!r.hit && !r161) {
        o.verdict = "PAN is <em>not needed</em> under rule 159";
        o.sub = t.thr === "acct" ? "A basic savings bank deposit account is left out of item 12."
          : r.other ? "Item 15 covers only a cash payment. Paid by card, UPI or cheque, this bill is not caught by item 15; whether item 16 (other goods or services, more than " + T.money(BY.goods.lim) + ") then applies is not clear from the rule’s words, so the hotel may still ask."
          : "The amount is not above the rule’s level: " + r.words.charAt(0).toLowerCase() + r.words.slice(1) + ".";
        if (t.thr === "cash") o.notes.push("Keep a running total: once cash in all your bank and post office accounts reaches " + T.money(L.cash159) + " in the financial year, PAN is needed, and at " + T.money(L.cash161) + " rule 161 applies too.");
        if (t.thr === "td") o.notes.push("Once your time deposits in the financial year go above " + T.money(L.td_year) + ", PAN is needed for the next one too.");
        o.notes.push("A bank, registrar or seller can still ask for PAN under its own rules (KYC, for example).");
        o.html = info;
        return o;
      }

      o.n.need = 1;
      var items = [], basis = r161 && !r.hit ? "Rule 161(1)" : "Rule 159(1)";
      if (r161 && r.hit) basis += " and 161(1)";
      o.rows.unshift(["Rule", basis]);

      if (v.minor && who !== "cof") {
        o.n.parent = 1;
        o.verdict = "Quote the <em>parent’s or guardian’s PAN</em>";
        o.sub = "A minor with no income chargeable to tax quotes the PAN of the father, mother or guardian (rule 159(2)(a)).";
        if (r161) o.notes.push("Rule 161 (cash of " + T.money(L.cash161) + " or more, or a current account) has no such provision for minors: the bank may ask for the minor’s own PAN or Aadhaar number.");
        o.html = info + doList(["Give the parent’s or guardian’s PAN on the form or bill.", "Once the child has taxable income, the child needs a PAN of its own."]);
        return o;
      }

      if (hasPan) {
        o.verdict = "Quote your <em>PAN</em>";
        o.sub = r161 ? "You quote your PAN (or Aadhaar number) and it is authenticated (section 262(9)(a), rule 161)." : "Rule 159(1) needs your PAN on the documents for this transaction.";
        items.push("Write your PAN on the form, deed or bill. " + (r161 ? "The bank or post office authenticates it." : "The person who checks it verifies it."));
        items.push("Check that your PAN is linked to Aadhaar: an inoperative PAN causes trouble with refunds and TDS.");
      } else if (who === "cof") {
        o.n.apply = 1;
        o.verdict = "Get a <em>PAN</em> first";
        o.sub = "Form No. 97 is not open to a company or firm (rule 159(2)(b)); it must quote its PAN.";
        items.push("Apply for a PAN for the company or firm before the transaction.");
      } else if (r161) {
        o.n.apply = 1;
        o.verdict = "Quote a <em>PAN or Aadhaar number</em>";
        o.sub = "Rule 161 has no Form No. 97 route: you quote a PAN, or your Aadhaar number, and it is authenticated (section 262(9)(a))." +
          (r.hit && t.sl <= 10 ? " Rule 159(3)(a) also says to apply for a PAN for item " + t.sl + "." : "");
        items.push(v.aadh ? "Quote your Aadhaar number; a PAN is then allotted to you (section 262(7)(a))." : "Apply for a PAN before the transaction.");
      } else if (t.sl <= 10) {
        o.n.apply = 1;
        o.verdict = "Apply for a <em>PAN</em>";
        o.sub = "Item " + t.sl + " is one of items 1 to 10: with no PAN, you must apply for one (rule 159(3)(a)). Form No. 97 is not an option.";
        items.push(v.aadh ? "You have an Aadhaar number: you may quote it instead of a PAN, and a PAN is then allotted to you (section 262(7)(a))." : "Apply for a PAN before the transaction.");
      } else if (t.thr === "prop" && ((v.price || 0) >= L.prop_apply || (v.sdv || 0) > L.prop_apply)) {
        o.n.apply = 1; o.n.f97 = 1;
        o.verdict = "Apply for a <em>PAN</em>";
        o.sub = "Property above " + T.money(L.prop_apply) + ": with no PAN you must apply for one (rule 159(3)(b)). Form No. 97 alone is not enough.";
        items.push("Apply for a PAN. Rule 159(2)(b) still lists Form No. 97 for property deals, so the registrar may also want it.");
        if (v.aadh) items.push("You have an Aadhaar number: you may quote it instead of a PAN, and a PAN is then allotted to you (section 262(7)(a)).");
        if ((v.price || 0) === L.prop_apply) o.notes.push("At exactly " + T.money(L.prop_apply) + " the rule’s words (“exceeds forty-five lakh rupees or more”) are unclear; this page takes the safer reading that you apply.");
      } else {
        o.n.f97 = 1;
        o.verdict = "No PAN: give <em>Form No. 97</em>";
        o.sub = "Item " + t.sl + " is one of items 11 to 16: a person with no PAN, not a company or firm, makes a declaration in Form No. 97 (rule 159(2)(b)).";
        items.push("Fill in Form No. 97 with the details of the transaction and give it to " + t.who + ".");
        items.push("Form No. 97 says your estimated total income for the year is below the level that is not taxed. If it is not, apply for a PAN instead (section 262(1)(a)).");
        if (v.aadh) items.push("You have an Aadhaar number: you may quote it instead of a PAN (section 262(7)(a)).");
        o.notes.push(t.sl <= 14 ? "The receiver sends the details of your Form No. 97 to the Income Tax Department in Form No. 98 and keeps it for six years (rule 160)."
          : "If the seller’s accounts are audited, it sends the details of your Form No. 97 in Form No. 98 (rule 160).");
      }
      items.push("Quoting a false number, or not quoting it when you must, can draw a penalty of " + T.money(L.penalty) + " for each default (section 467), unless you show reasonable cause (section 470).");
      o.html = info + doList(items);
      if (who === "nr") o.notes.push("Non-residents dealing with an IFSC banking unit, with no income taxable in India, have further exceptions (rules 159(4) and 161(3)) not checked here.");
      return o;
    },
    render: function (r, v, ctx) {
      var form = ctx.form;
      if (!form) return;
      var k = BY[v.txn] ? v.txn : "goods";
      form.querySelectorAll(".pq-k").forEach(function (el) {
        el.hidden = (" " + el.getAttribute("data-k") + " ").indexOf(" " + k + " ") < 0;
      });
      var m = form.querySelector(".pq-m");
      if (m) m.hidden = v.pan !== "n";
    }
  };
  TB.calc["pan-quoting-checker"] = cfg.calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "pan-quoting-checker") TB.tool(cfg);
})();
