/* Cash rules checker: section 185 (taking a loan, deposit or specified sum), section 186 (receiving ₹2 lakh or
   more) and section 188 (repaying a loan, deposit or specified advance) of the Income-tax Act, 2025.
   The limits come from tools/cash_rules.py through TB.T.data(). */
(function () {
  var T = TB.T, D = T.data(), L = D.law, EX = D.ex;
  var NAME = {
    other: "this person", rel: "a relative", bank: "a bank, post office savings bank or co-operative bank",
    govt: "the Government", corp: "a corporation set up by a Central or State Act, or a Government company",
    pacs: "a primary agricultural credit society or rural development bank"
  };
  var BANK = "an account payee cheque or draft, NEFT, RTGS, IMPS, UPI, net banking or a debit or credit card";
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
    "November", "December"];

  function words(s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s || "");
    return m ? +m[3] + " " + MON[+m[2] - 1] + " " + m[1] : "No date";
  }
  function doList(items) {
    return '<p><b>What to do instead</b></p><ul class="cr-do">' + items.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>";
  }
  function out(ok, why, sec, o) {
    o.verdict = ok ? "Cash is <em>allowed</em>" : "Cash is <em>not allowed</em>";
    o.sub = why;
    o.n.ok = ok ? 1 : 0;
    o.rows.unshift(["Rule", sec]);
    return o;
  }

  function take(v, party) {
    var amt = v.amt || 0, unpaid = v.unpaid || 0;
    if (!amt) return { empty: true, emptySub: "Enter the loan you are taking." };
    var pacs = party === "pacs" && v.mem, lim = pacs ? L.pacs : L.take, tot = amt + unpaid;
    var hitI = amt >= lim, hitII = unpaid >= lim, hit = hitI || hitII || tot >= lim;
    var o = { n: { lim: lim, tot: tot, hit: hit ? 1 : 0 }, rows: [
      ["This loan", amt], ["Earlier loans still unpaid", unpaid], ["Together", tot],
      ["Limit", lim]], notes: [] };
    if (v.mode === "bank") return out(true, "It comes through a bank, which section 185 allows at any amount.", "Section 185(1)", o);
    if (EX.indexOf(party) >= 0)
      return out(true, "Loans from " + NAME[party] + " are outside section 185 (section 185(2)).", "Section 185(2)", o);
    if (v.agri)
      return out(true, "Both of you have only agricultural income, so section 185 does not apply (section 185(3)).", "Section 185(3)", o);
    if (!hit) {
      o.notes.push("A later cash loan from the same person while this is unpaid is added to it: once the total reaches " + T.money(lim) + ", cash is not allowed.");
      return out(true, "Under " + T.money(lim) + ", even with earlier unpaid loans added.", pacs ? "Section 185(1) and (4)" : "Section 185(1)", o);
    }
    var why = hitII ? "Earlier loans of " + T.money(unpaid) + " from the same person are still unpaid, which alone reaches " + T.money(lim) + ": no new cash loan is allowed."
      : hitI ? "The loan is " + T.money(amt) + ", which is " + T.money(lim) + " or more."
      : "This loan with the earlier unpaid ones comes to " + T.money(tot) + ", which is " + T.money(lim) + " or more.";
    o.html = doList(["Take it by " + BANK + ".", "A penalty can apply equal to the loan taken (section 450), unless you show reasonable cause (section 470)."]);
    return out(false, why, pacs ? "Section 185(1) and (4)" : "Section 185(1)", o);
  }

  function recv(v, party) {
    var list = T.list(v, "r").filter(function (r) { return (+r.amt || 0) > 0; });
    if (!list.length) return { empty: true, emptySub: "Enter the money you receive." };
    var lim = L.recv, tot = 0, byDay = {}, keys = [], maxDay = 0, maxKey = "";
    list.forEach(function (r, i) {
      var a = +r.amt || 0, k = r.d || ("nodate" + i);
      tot += a;
      if (!(k in byDay)) { byDay[k] = 0; keys.push(k); }
      byDay[k] += a;
    });
    keys.forEach(function (k) { if (byDay[k] > maxDay) { maxDay = byDay[k]; maxKey = k; } });
    var hitA = maxDay >= lim, hitB = !!v.one && tot >= lim, hitC = !!v.event && tot >= lim;
    keys.sort();
    var o = {
      n: { lim: lim, tot: tot, maxDay: maxDay, a: hitA ? 1 : 0, b: hitB ? 1 : 0, c: hitC ? 1 : 0 },
      rows: [["All payments", tot], ["Most on one day", maxDay], ["Limit", lim]],
      table: { head: ["Day", "Received"], rows: keys.map(function (k) {
        return { cls: byDay[k] >= lim ? "hi" : "", cells: [/^nodate/.test(k) ? "No date" : words(k), byDay[k]] };
      }) },
      notes: []
    };
    if (party === "bank")
      o.notes.push("Section 186(2)(a) exempts money a bank receives, not money it pays out. Under the old Act the Government notified that money received from a bank, post office savings bank or co-operative bank was outside the rule; check whether a notification under section 186(2)(c) covers it now.");
    if (party === "rel") o.notes.push("There is no exception for relatives: a gift can be tax-free and still break this rule.");
    if (v.mode === "bank") return out(true, "It comes through a bank, which section 186 allows at any amount.", "Section 186(1)", o);
    if (!(hitA || hitB || hitC)) {
      if (tot >= lim) o.notes.push("Together the payments are " + T.money(tot) + ". If they are for one transaction or one event, tick that box: then they are not allowed.");
      return out(true, "No day, transaction or event reaches " + T.money(lim) + ".", "Section 186(1)", o);
    }
    var why = [];
    if (hitA) why.push(T.money(maxDay) + " on " + (/^nodate/.test(maxKey) ? "one day" : words(maxKey)) + " from one person (section 186(1)(a))");
    if (hitB) why.push(T.money(tot) + " for one transaction (section 186(1)(b))");
    if (hitC) why.push(T.money(tot) + " for one event or occasion (section 186(1)(c))");
    o.html = doList(["Ask for it by " + BANK + ".", "Splitting the cash over days does not help when it is one transaction or one event.",
      "A penalty can apply equal to the amount received (section 451), on you as the one who receives it, unless you show reasonable cause (section 470)."]);
    return out(false, "₹2 lakh or more: " + why.join("; ") + ".", "Section 186(1)", o);
  }

  function repay(v, party) {
    var loan = v.loan || 0, intr = v.intr || 0, others = v.others || 0;
    if (!loan) return { empty: true, emptySub: "Enter the loan you are repaying." };
    var pacs = party === "pacs" && v.mem, lim = pacs ? L.pacs : L.repay, A = loan + intr, B = A + others;
    var hitA = A >= lim, hitB = B >= lim;
    var o = { n: { lim: lim, A: A, B: B, hit: hitA || hitB ? 1 : 0 }, rows: [
      ["Loan with its interest", A], ["All loans from this person with interest", B], ["Limit", lim]], notes: [] };
    if (v.agri) o.notes.push("The farm-income exception in section 185(3) is for taking a loan only; section 188 has none.");
    if (v.mode === "bank") return out(true, "It goes through a bank, which section 188 allows at any amount.", "Section 188(1)", o);
    if (EX.indexOf(party) >= 0)
      return out(true, "Repaying a loan taken from " + NAME[party] + " is outside section 188 (section 188(3)). The lender may have its own cash limits.", "Section 188(3)", o);
    if (!(hitA || hitB))
      return out(true, "The loan with interest, and all loans from this person, are under " + T.money(lim) + ".", pacs ? "Section 188(1) and (4)" : "Section 188(1)", o);
    var why = hitA ? "The loan with interest is " + T.money(A) + ", which is " + T.money(lim) + " or more, whatever the size of this instalment."
      : "All loans from this person with interest come to " + T.money(B) + ", which is " + T.money(lim) + " or more.";
    o.html = doList(["Repay by an account payee cheque or draft in the lender’s name, or by NEFT, RTGS, IMPS, UPI, net banking or a card.",
      "A penalty can apply equal to the amount repaid (section 453), unless you show reasonable cause (section 470)."]);
    return out(false, why, pacs ? "Section 188(1) and (4)" : "Section 188(1)", o);
  }

  function show(form, kind, party) {
    if (!form) return;
    form.querySelectorAll(".cr-k").forEach(function (el) {
      el.hidden = (" " + el.getAttribute("data-k") + " ").indexOf(" " + kind + " ") < 0;
    });
    var m = form.querySelector(".cr-m");
    if (m) m.hidden = party !== "pacs";
  }

  // Registered as TB.calc["cash-rules-checker"]; the form is wired only on its own page, so the property buyer
  // checklist can load this script (with law and ex in its own page data) and use the same tests.
  var cfg = {
    calc: function (v) {
      var kind = ["take", "recv", "repay"].indexOf(v.kind) >= 0 ? v.kind : "take";
      var party = NAME[v.party] ? v.party : "other";
      var r = kind === "take" ? take(v, party) : kind === "recv" ? recv(v, party) : repay(v, party);
      if (r.empty) return r;
      r.notes.push("Penalties are imposed by the Assessing Officer. This checks the Act’s words only; notifications that exempt more people or receipts are not covered.");
      return r;
    },
    render: function (r, v, ctx) {
      show(ctx.form, ["take", "recv", "repay"].indexOf(v.kind) >= 0 ? v.kind : "take", v.party);
    }
  };
  TB.calc["cash-rules-checker"] = cfg.calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "cash-rules-checker") TB.tool(cfg);
})();
