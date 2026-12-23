/* Professional tax planning: what the eight pages share (seven steps and the report).
   WHAT A SHARED FIELD MEANS (kept in the browser's "tb-pro"; every page reads the same meaning):
     ctc              yearly cost to company. The source of truth for pay: every page works pay out from it.
     basic, hra, lta, food, phone, car, enps, epfEr, gratuity, bonus
                      parts OF CTC, a year. Parts entered without the rest mean the remainder of CTC is special allowance.
                      bonus is variable pay inside CTC. Blank basic: half of CTC. Blank HRA: 50% (big 8 cities) or 40% of basic.
                      Blank employer PF: 12% of basic, or of the wage ceiling if lower.
     special          optional check only; never used as pay. gross (step 2 alone, when there is no CTC) is the cash pay before tax.
     epf              your own PF and VPF a year (blank: same as employer PF).
     rent, city, age, regime, d80self, d80par, parSenior, c80, nps1b   the same on every page.
     homeInt, homePrin, homeJoint   YOUR share of the home-loan interest and principal, a year, and whether the loan is joint.
     STEP-PREFIX RULE: a field only one step uses carries that step's prefix (inv* step 4 invest, oi* step 5 other income, ev* step 6 life
     events, ret* step 7 retirement), so a name never means two things. A step never reuses another step's prefix or a shared name for
     something else; it reads shared fields via TB.pro.fill and the names above. Each step saves its result as "tb-pro-<part>" with part
     restructure, monthly, family, invest, income, events or retire (see the report for the agreed shape), and passes its part key
     and its own field names to TB.pro.store.clearStep.
     Planner tools: the year tracker keeps its own data in "tb-pro-track" and its fields carry the prefix trk*; the scenario comparer keeps
     "tb-pro-scenarios" and its fields carry sc*. Both are cleared by clearAll. "Fill from your documents" (pro-import.js) writes only shared names.
     Step-only names, so meanings never mix: monthsPaid (step 2, months paid by this employer), famRentMonths (step 3, months of
     rent still to pay to parents), famLoanInt and famLoanPrin (step 3, the WHOLE joint loan, both names).
   Each page recomputes from the current tb-pro; nothing here keeps a stale pay figure. */
(function () {
  var TB = window.TB, P = (TB.pro = TB.pro || {}), S = TB.struct || {}, K = Math.round;
  var pos = function (x) { x = +x; return isFinite(x) && x > 0 ? x : 0; };
  var given = function (x) { return x !== "" && x != null && isFinite(+x) && String(x).trim() !== ""; };
  var KEYS = ["tb-pro", "tb-pro-restructure", "tb-pro-monthly", "tb-pro-family", "tb-pro-invest", "tb-pro-income", "tb-pro-events", "tb-pro-retire", "tb-pro-ticks", "tb-pro-track", "tb-pro-scenarios"];

  // Fill the blanks from the CTC the same way on every page. Returns the resolved pay parts and what was assumed.
  P.fill = function (i, year) {
    i = i || {};
    var ctc = pos(i.ctc), metro = i.city !== "other", n26 = (year || (TB.year ? TB.year() : "2026-27")) === "2026-27";
    var ceil = 12 * (n26 ? (S.PF_CEIL || 25000) : (S.PF_CEIL_OLD || 15000)), rate = S.PF_RATE || 0.12;
    var basic = pos(i.basic) ? Math.min(pos(i.basic), ctc || pos(i.basic)) : K(ctc * 0.5);
    var hra = given(i.hra) ? pos(i.hra) : K((metro ? 0.5 : 0.4) * basic);
    var epfEr = given(i.epfEr) ? pos(i.epfEr) : K(rate * (i.pfFull ? basic : Math.min(basic, ceil)));
    var epf = given(i.epf) ? pos(i.epf) : epfEr;
    var gratuity = pos(i.gratuity), bonus = pos(i.bonus);
    return { ctc: ctc, basic: basic, hra: hra, epfEr: epfEr, epf: epf, gratuity: gratuity, bonus: bonus,
      gross: Math.max(0, ctc - epfEr - gratuity - bonus),   // cash pay before tax, without the bonus
      assumed: { basic: !pos(i.basic), hra: !given(i.hra), epfEr: !given(i.epfEr), epf: !given(i.epf) } };
  };

  // LTA, meal card and phone reimbursement inside CTC (the shared lta, food and phone): the tax-free part, read the same way on
  // every page. Each page takes `both` off gross salary in both regimes and `lta` off as well in the old regime only.
  //   LTA: Income-tax Act, 2025, Schedule III (Table: Sl. No. 8), within the fare for the journey (Income-tax Rules, 2026,
  //     rule 278(1)); the new regime computes income "without any exemption or deduction under Schedule III (Table: Sl. No.
  //     5 or 6 or 7 or 8 or 11 or 17)" (section 202(2)(a)(i)), so old regime only. Taken here as claimed against tickets of
  //     the same amount (ltaFare, if given, caps it).
  //   Meal card: Rules, 2026, rule 15(5), Table IV, Sl. No. 3: free food "through paid vouchers usable only at eating joints"
  //     is not a perquisite "to the extent the value thereof ... does not exceed ₹200 per meal" (S.MEAL), meals a month
  //     (default 22 working days, at most 31) for 12 months.
  //   Phone: rule 15(5), Table IV, Sl. No. 9 values other benefits "except expenses on telephones, including a mobile
  //     phone"; taken as repaid against bills of the same amount (bills, if given, caps it).
  //   The two rule 15 items are perquisite valuation, which section 202 does not switch off, so the site applies them in both
  //   regimes. That is this site's reading of the Rules, not a confirmed ruling; it depends on the employer's policy.
  //   share (0 to 1, default 1): the part of the year the allowances are paid for, so the meal limit is for those months.
  P.allow = function (i, share) {
    i = i || {};
    var f = share == null ? 1 : Math.max(0, Math.min(1, +share || 0));
    var lta = pos(i.lta), food = pos(i.food), phone = pos(i.phone);
    var meals = Math.min(31, given(i.meals) ? pos(i.meals) : 22);
    var bills = given(i.bills) ? pos(i.bills) : phone, fare = given(i.ltaFare) ? pos(i.ltaFare) : lta;
    var fe = Math.min(food, (S.MEAL || 200) * meals * 12 * f), pe = Math.min(phone, bills), le = Math.min(lta, fare);
    return { lta: le, food: fe, phone: pe, both: fe + pe, free: function (rg) { return rg === "old" ? fe + pe + le : fe + pe; } };
  };

  // Pages with no LTA, meal card or phone field take them from the shared plan (step 1 keeps them), when the CTC on the page is
  // the CTC they are parts of, so the same pay gives the same tax on every step. Not on a shared link (someone else's figures).
  P.withAllow = function (inp) {
    var s = P.store.read();
    if (+s.ctc > 0 && +s.ctc === +(inp.ctc || 0)) ["lta", "food", "phone"].forEach(function (k) { if (!given(inp[k]) && given(s[k])) inp[k] = s[k]; });
    return inp;
  };

  var read = function (k) { try { var o = JSON.parse(localStorage.getItem(k) || "{}"); return o && typeof o === "object" && !Array.isArray(o) ? o : {}; } catch (e) { return {}; } };
  P.store = {
    read: function () { return read("tb-pro"); },
    // Merge changes: a value of undefined, null or "" deletes the key.
    patch: function (ch) {
      var o = read("tb-pro");
      Object.keys(ch).forEach(function (k) { var v = ch[k]; if (v === undefined || v === null || v === "" || v === false) delete o[k]; else o[k] = v; });
      try { localStorage.setItem("tb-pro", JSON.stringify(o)); } catch (e) {}
    },
    // "Start again" on one step: forget that step's inputs and its saved result.
    clearStep: function (keys, part) {
      var o = read("tb-pro");
      keys.forEach(function (k) { delete o[k]; });
      try { localStorage.setItem("tb-pro", JSON.stringify(o)); localStorage.removeItem("tb-pro-" + part); } catch (e) {}
    },
    clearAll: function () { try { KEYS.forEach(function (k) { localStorage.removeItem(k); }); } catch (e) {} }
  };
})();
