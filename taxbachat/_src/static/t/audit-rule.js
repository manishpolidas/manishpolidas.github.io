/* The tax-audit rule for 2026-27, shared by the tax audit checker (biz-audit.js) and the intraday and F&O calculators
   (trade-lib.js), so the three pages give one answer for the same facts. Income-tax Act, 2025:
   - Section 63(1), Table Sl. No. 1: an audit when business turnover is over ₹1 crore, or ₹10 crore when cash is 5% or
     less of receipts and of payments; for a profession, gross receipts over ₹50 lakh.
   - Section 63(2): no audit when the profit declared is as per section 58(2), the presumptive scheme.
   - Section 58(2): the scheme's own limits (₹2 crore of business turnover, ₹3 crore with cash receipts at 5% or less;
     ₹50 lakh, ₹75 lakh for a listed profession) and its profit (6% of receipts by bank, 8% of cash; 50%).
   - Section 58(3), and section 63(1) Table Sl. No. 2: an assessee in the scheme's column C who declares less than
     that profit, with total income above the basic exemption, keeps books and gets an audit. Unlike the 1961 Act's
     44AD(5), the text doesn't ask whether the scheme was used before, so this is "probably" (level 1): the plain text
     says audit, but whether it reaches someone who never used the scheme (and, for traders, whether the scheme covers
     trading at all) is read both ways until CBDT or ICAI clarifies.
   - Section 58(7) and (8): someone who used the business scheme in any of the five years before and now declares less
     is out of it for five years and needs books and an audit if income is above the basic exemption: level 2.
   Read only within the scheme's turnover limits (section 63's Table Sl. No. 2 refers to a business "referred to in
   section 58(2)"); above them, only the section 63(1) turnover limits apply.

   TB.auditRule(o) -> { level 0 not needed | 1 probably | 2 needed, why "turnover" | "lower" | "lock-in" | "", ... }
   o: kind "biz" | "prof" | "veh"; turnover; cash (amount received in cash, default 0); lowR, lowP (cash at 5% or less
   of receipts, of payments; lowR defaults from cash); profit; deemed (optional, else worked out); used (the business
   scheme in any of the last five years); listed (a profession on the 50% list); ti (total income); basic (exemption). */
(function () {
  var pos = function (x) { return Math.max(0, +x || 0); };
  TB.auditRule = function (o) {
    var kind = o.kind === "prof" || o.kind === "veh" ? o.kind : "biz", prof = kind === "prof", biz = kind === "biz";
    var turn = pos(o.turnover), cash = Math.min(turn, pos(o.cash));
    var lowR = o.lowR != null ? !!o.lowR : (turn ? cash / turn : 0) <= 0.05, lowP = prof || o.lowP == null || !!o.lowP;
    var lim = prof ? 5e6 : lowR && lowP ? 1e8 : 1e7, overT = turn > lim;
    var plim = 0, scope, deemed;
    if (prof) { plim = lowR ? 75e5 : 5e6; scope = !!o.listed && turn <= plim; deemed = Math.round(turn * 0.5); }
    else if (biz) { plim = lowR ? 3e7 : 2e7; scope = turn <= plim; deemed = Math.round(0.06 * (turn - cash) + 0.08 * cash); }
    else { scope = true; deemed = 0; }
    if (o.deemed != null) deemed = pos(o.deemed);
    var profit = +o.profit || 0, lower = scope && profit < deemed, aboveEx = (+o.ti || 0) > pos(o.basic);
    var turnLevel = overT && !(scope && !lower) ? 2 : 0;
    var lockIn = biz && !!o.used, lowLevel = lower && aboveEx ? (prof || kind === "veh" || lockIn ? 2 : 1) : 0;
    var level = Math.max(turnLevel, lowLevel);
    return {
      level: level, why: turnLevel ? "turnover" : lowLevel ? (lockIn ? "lock-in" : "lower") : "",
      lim: lim, limWords: lim === 1e8 ? "₹10 crore" : lim === 1e7 ? "₹1 crore" : "₹50 lakh", overT: overT,
      plim: plim, scope: scope, deemed: deemed, lower: lower, aboveEx: aboveEx, lowR: lowR, lowP: lowP, t: turn,
      near: !overT && turn > 0.8 * lim
    };
  };
  // The caveat for level 1, the same words on every page. what: "turnover" or "gross receipts"; deemedText: the
  // scheme's profit in words; trader: add that the scheme's use for trading is itself disputed.
  TB.auditRule.caveat = function (what, deemedText, trader) {
    return "<b>The law is read two ways here.</b> Section 58(3) and the table in section 63 of the Income-tax Act, 2025 say " +
      "that if your " + what + " fits the presumptive scheme and you declare less than its profit, with income above the " +
      "basic exemption, you keep books and get an audit. Unlike the 1961 Act, the text doesn’t limit this to people who " +
      "used the scheme in the last five years, but some read it that way" +
      (trader ? ", and whether the scheme covers trading at all is also disputed" : "") + ". Until it is clarified, the safe course is an audit, or declaring at least " + deemedText + ". Check with your CA.";
  };
})();
