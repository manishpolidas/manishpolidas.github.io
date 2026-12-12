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
