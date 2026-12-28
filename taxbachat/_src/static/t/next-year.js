/* An answer for the tax year after TB.tax.YEAR (round 107: salary arrears relief, senior citizen tax). No figure of that year is
   typed here. Three states, by themselves, as in pay-bonus.js: before the February Budget; after it, while the BUDGET block of
   static/tax.js is empty (both worked at this year's rates, and labelled so); and with the block filled, on its rates.
   TB.nextYear.at(start)       year for TB.tax.compute, label, limits, tag and note; `start` is the note's first sentence
   TB.nextYear.paint(r, L)     from render(): the year in the result's heading, and the note above the summary; L null: as usual */
(function () {
  var T = TB.tax, YR = T.YEAR, NY = T.BUDGET.year, y1 = NY.slice(0, 4);
  function mark(s) { return '<span lang="en-IN">' + s + "</span>"; }
  var N = TB.nextYear = { YR: YR, NY: NY, mark: mark };
  N.at = function (start) {
    var X = T.NEXT, prop = !!X && X.status === "proposed", o = { label: NY, final: !!X && !prop };
    o.year = X ? "next" : YR;
    o.L = T.limitsFor(o.year);
    o.tag = !X ? "worked at " + YR + " rates" : prop ? "worked at the proposed " + NY + " rates, not law" : "";
    // the headline in its own element, so a translated page still finds its words; then the tag
    o.wrap = function (s) { return o.tag ? "<span>" + s + "</span> " + mark("(" + o.tag + ")") : s; };
    o.plain = o.tag ? " (" + o.tag + ")" : "";
    o.note = start + " " + (X ? prop ? "This uses the proposed " + NY + " rates. They are not law yet: Parliament can change them, and your tax with them." : "This uses the " + NY + " rates." :
      TB.daysLeft(y1 + "-02-01") > 0 ? "Its rates are not settled until the Budget of 1 February " + y1 + ", so this is worked at " + YR + " rates. Your real figure can differ." :
      "This page does not have those rates yet, so this is worked at " + YR + " rates. If the February " + y1 + " Budget changed them, your real figure will differ.");
    return o;
  };
  var was = "";
  N.paint = function (r, L) {
    var h = document.querySelector("#tout h2"), n = document.getElementById("ny27"), sub = document.getElementById("tsub");
    if (h) {
      if (h.getAttribute("data-ny")) { if (!L) { h.innerHTML = was; h.removeAttribute("data-ny"); } }
      else if (L) { was = h.innerHTML; h.setAttribute("data-ny", "1"); }
      if (L) {
        h.textContent = h.textContent.replace(/20\d\d-\d\d.*$/, function (m) { return NY + m.slice(7).replace(/ \(estimate\)$/, ""); });
        if (!L.final) { var e = document.createElement("span"); e.lang = "en-IN"; e.textContent = " (estimate)"; h.appendChild(e); }
      }
    }
    if (!n && L && sub) { n = document.createElement("p"); n.id = "ny27"; n.lang = "en-IN"; n.className = "small"; sub.parentNode.insertBefore(n, sub); }
    if (!n) return;
    n.hidden = !L || !!r.empty; n.textContent = "";
    if (n.hidden) return;
    if (!L.final) { var b = document.createElement("b"); b.textContent = "Estimate. "; n.appendChild(b); }
    n.appendChild(document.createTextNode(L.note));
  };
})();
