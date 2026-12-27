/* Names the visitor typed, shown in the result panel only (round 84: flat-area-price-comparer,
   rent-split-and-shared-expense-calculator).
   A calculator writes neutral labels ("Person 2", "Flat 1") in everything it returns, so what tools.js saves, links,
   copies or downloads never holds a name. After the result is drawn, TB.labelSwap(word, names) puts the names on the
   page by changing text nodes (never HTML). names[0] is number 1; a blank keeps the neutral label, and a name typed
   twice keeps its number too. */
(function () {
  TB.labelSwap = function (word, names) {
    var root = document.getElementById("tout");
    if (!root) return;
    names = names.map(function (s) { return String(s == null ? "" : s).replace(/\s+/g, " ").trim().slice(0, 40); });
    var low = names.map(function (s) { return s.toLowerCase(); });
    var re = new RegExp("\\b" + word + " (\\d+)\\b", "g");
    var walk = document.createTreeWalker(root, NodeFilter.SHOW_TEXT), node;
    while ((node = walk.nextNode())) {
      var was = node.nodeValue, now = was.replace(re, function (all, n) {
        var s = names[n - 1];
        if (!s) return all;
        return low.indexOf(low[n - 1]) === low.lastIndexOf(low[n - 1]) ? s : s + " (" + all + ")";
      });
      if (now !== was) node.nodeValue = now;
    }
  };
})();
