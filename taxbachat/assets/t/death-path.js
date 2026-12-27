/* Hook of death-in-family-path (tools/death_path.py): the tax year of the death, the dates its returns are open to, and what
   the relationship tells the linked pages. No rule is worked out here. */
(function () {
  (TB.path = TB.path || {})["death-in-family-path"] = function (v, U, D, today) {
    if (v.dod > today) return { empty: true, emptySub: "Check the date: it is still to come." };
    var y = U.taxYear(v.dod), r = U.returnBy(y, v.biz, today), p = U.returnBy(y - 1, v.biz, today);
    return {
      vals: {
        day: U.words(v.dod), ty: U.tyWords(y), pty: U.tyWords(y - 1),
        retIso: r ? r.iso : "", ret: r ? "yes" : "no", retNote: r && r.late ? " The usual date has passed; this is the last date for a late return." : "",
        prevIso: p ? p.iso : "", prev: p ? "yes" : "no",
        inRange: y === 2026 ? v.dod : "",   // tax-after-a-death takes deaths in 2026-27 only
        died: v.rel === "wife" ? "man" : v.rel === "hus" ? "woman" : "",
        gets: v.rel === "wife" ? "wid" : v.rel === "child" ? "ch" : "",
        wq: v.will === "ns" ? "" : v.will, bw: v.will === "yes" ? "yes" : ""
      },
      n: { y: y, ret: r ? r.iso : "", prev: p ? p.iso : "" }
    };
  };
})();
