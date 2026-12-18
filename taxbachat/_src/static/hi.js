/* Hindi pages: puts the words of the page and of what the calculator writes into Hindi. The table is written into
   this file by build.py (from tools/_hi_ui.py), so every Hindi page shares one cached copy; a page may add its own
   entries in <script type="application/json" id="tb-hi">. The calculation code is not touched, so the figures are the
   English page's. Text with no entry stays in English. */
(function () {
  var TB = window.TB, D = /*HI_DICT*/null, node = document.getElementById("tb-hi");
  if (!TB || !D) return;
  if (node) try {
    var x = JSON.parse(node.textContent), k;
    for (k in x.e || {}) D.e[k] = x.e[k];
    for (k in x.w || {}) D.w[k] = x.w[k];
    D.p = (x.p || []).concat(D.p);
  } catch (e) {}
  var E = D.e, W = D.w, own = Object.prototype.hasOwnProperty;
  var P = D.p.map(function (x) { return [new RegExp(x[0]), x[1]]; });
  var ENT = { "&amp;": "&", "&lt;": "<", "&gt;": ">", "&nbsp;": " ", "&#39;": "'", "&quot;": '"' };

  function grp(g, d) {
    if (own.call(W, g)) return W[g];
    var s = g.trim();
    if (own.call(W, s)) return W[s];
    if (d < 8) { var r = tr0(s, d + 1); if (r !== null) return r; }
    return g;
  }
  function tr0(t, d) {
    if (own.call(E, t)) return E[t];
    for (var i = 0; i < P.length; i++) {
      var m = P[i][0].exec(t);
      if (m) return P[i][1].replace(/\$(\d)/g, function (_, k) { return grp(m[+k] || "", d); });
    }
    return null;
  }
  // Hindi for a piece of text or inline HTML, or the same string when there is nothing for it.
  function tr(s) {
    var t = s.trim();
    if (!t || !/[A-Za-z]{2}/.test(t)) return s;
    if (t.indexOf("&") >= 0 && !own.call(E, t)) t = t.replace(/&(?:amp|lt|gt|nbsp|#39|quot);/g, function (x) { return ENT[x]; });
    var r = tr0(t, 0);
    return r === null ? s : s.slice(0, s.length - s.replace(/^\s+/, "").length) + r + s.slice(s.replace(/\s+$/, "").length);
  }
  TB.hi = { tr: tr };
  // For "Copy result": each line, or the label before its colon.
  TB.hiText = function (s) {
    return String(s).split("\n").map(function (l) {
      var r = tr(l);
      if (r !== l) return r;
      var i = l.indexOf(": ");
      return i > 0 ? tr(l.slice(0, i)) + l.slice(i) : l;
    }).join("\n");
  };

  var SKIP = { NOSCRIPT: 1, SCRIPT: 1, STYLE: 1, TEXTAREA: 1, INPUT: 1, CODE: 1, SVG: 1, svg: 1 };
  var ATTRS = ["placeholder", "aria-label", "title", "data-label"];
  function walk(el) {
    if (!el || el.nodeType !== 1 || SKIP[el.tagName] || el.getAttribute("lang") === "en-IN") return;
    ATTRS.forEach(function (a) {
      var v = el.getAttribute(a);
      if (v) { var r = tr(v); if (r !== v) el.setAttribute(a, r); }
    });
    if (!el.firstChild) return;
    var h = el.innerHTML;
    if (h.length < 1500) {
      var r = tr(h);
      if (r !== h) { el.innerHTML = r; return; }
    }
    for (var n = el.firstChild; n; n = n.nextSibling) {
      if (n.nodeType === 3) {
        var v = n.nodeValue, x = tr(v);
        if (x !== v && x.indexOf("<") < 0) n.nodeValue = x;
      } else walk(n);
    }
  }

  // The element's whole inner HTML into Hindi in one go, if the table has it (true when it did).
  function whole(el) {
    if (!el || el.nodeType !== 1 || SKIP[el.tagName] || el.getAttribute("lang") === "en-IN" || !el.firstChild) return false;
    var h = el.innerHTML;
    if (h.length >= 1500) return false;
    var r = tr(h);
    if (r === h) return false;
    el.innerHTML = r;
    walk(el);   // its attributes, and any part the whole entry left in English
    return true;
  }

  var main = document.body;
  walk(main);
  var busy = false;
  var obs = new MutationObserver(function (recs) {
    if (busy) return;
    busy = true;
    // When a script sets an element's innerHTML, its new children arrive one by one; walking them alone would put
    // "<b>Heading.</b>" into Hindi first, and the sentence around it (a table entry for the whole innerHTML, as the first
    // walk of the page uses) would then never match. So the element whose children changed is tried whole first.
    var done = [];
    recs.forEach(function (m) {
      if (m.type === "characterData") return walk(m.target.parentElement);
      var t = m.target;
      if (done.indexOf(t) >= 0) return;
      if (whole(t)) { done.push(t); return; }
      m.addedNodes.forEach(function (n) { walk(n.nodeType === 1 ? n : n.parentElement); });
    });
    obs.takeRecords();
    busy = false;
  });
  obs.observe(main, { childList: true, subtree: true, characterData: true });
})();
