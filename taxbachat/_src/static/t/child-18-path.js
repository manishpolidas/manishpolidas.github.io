/* Hook of child-turns-18-checklist (tools/child_18_path.py quotes the rules). Income arising before the 18th birthday is a parent's (section 99(1)(c) of the
   2025 Act, "to the minor child"); from the birthday it is the child's own. The tax year split here is the one that holds the day before the birthday. */
(function () {
  (TB.path = TB.path || {})["child-turns-18-checklist"] = function (v, U, D, today) {
    var b = v.b18, d = U.num(b) - U.num(today), no = function (s) { return { empty: true, emptySub: s }; };
    if (d < -10 * 365) return no("Enter the 18th birthday, not the date of birth.");
    if (d < -1096) return no("Check the date: this list is for a birthday in the last three years, or one to come.");
    if (d > 1096) return no("Check the date: it is more than three years away.");
    var W = U.words, eve = U.add(b, -1), y = U.taxYear(eve), start = y + "-04-01", end = (y + 1) + "-03-31";
    var par = U.num(b) - U.num(start), kid = U.num(end) - U.num(b) + 1, r = U.returnBy(y, false, today), ty = U.tyWords(y);
    var o = {
      vals: { eveW: W(eve), ty: ty, ret: r ? "yes" : "no", retIso: r ? r.iso : "",
        retWords: kid ? "Income up to " + W(eve) + " goes in the parent’s return. Income from " + W(b) + " goes in the child’s own, if one is needed." : "The birthday is the first day of a tax year. So all of the child’s income for " + ty + " still goes in the parent’s return.",
        retNote: r && r.late ? " The usual date has passed; this is the last date for a late return." : "" },
      n: { par: v.inc ? par : 0, kid: v.inc ? kid : 0, ret: r ? r.iso : "" }
    };
    if (!v.inc) return o;
    o.verdict = "From <em>" + W(b) + "</em>, the income is your child’s own";
    o.sub = "What the child’s savings earn up to " + W(eve) + " is added to the income of the parent who earns more.";
    o.rows = [["Parent’s part", par + (par === 1 ? " day" : " days") + ", to " + W(eve)],
      ["Child’s part", kid ? kid + (kid === 1 ? " day" : " days") + ", to " + W(end) : "Starts " + W(b)]];
    o.notes = ["The Act does not spell out the year a child turns 18. This split follows its words, “income arising … to the minor child”. For one interest payment that covers both parts, sharing it by days is a fair way.",
      "If the parents are divorced, the part before the birthday goes to the parent who maintains the child."];
    if (y < 2026) o.notes.push("Tax year " + ty + " is under the 1961 Act, where this rule was section 64(1A). It is now section 99(1)(c) of the 2025 Act.");
    return o;
  };
})();
