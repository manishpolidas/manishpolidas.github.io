/* Translated pages: puts the words of the page, and of what the calculator writes, into the page's language. Any
   language: the table comes from the language's own asset, assets/i18n/<code>.js (written by build.py from
   tools/i18n/<code>, site.runtime_tables()), loaded before this file with the page's own chunk
   (assets/i18n/<code>/<page>.js, which adds its entries to the table); it sets window.TB_I18N = {code, dir, table}.
   A page may add its own entries in <script type="application/json" id="tb-i18n"> (or id="tb-hi", the older name).
   The calculation code is not touched, so the figures are the English page's (Latin digits, Indian grouping, in every
   language). Text with no entry stays in English.
   Gives: TB.lang (the page's language code), TB.t(s) (s in that language, or s unchanged) and TB.msg(s) (a block of
   result text, line by line, or the label before a line's colon: what "Copy result" copies). TB.hi / TB.hiText are
   the same functions under the names the Hindi pages used before this file (tools.js and the tests read them).
   The lookup is tools/i18n/engine.py's, line for line; keep the two the same. */
(function () {
  var TB = window.TB, L = window.TB_I18N, D = L && L.table, node = document.getElementById("tb-i18n") || document.getElementById("tb-hi");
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
  // A piece of text or inline HTML in the page's language, or the same string when there is nothing for it.
  function tr(s) {
    var t = s.trim();
    if (!t || !/[A-Za-z]{2}/.test(t)) return s;
    if (t.indexOf("&") >= 0 && !own.call(E, t)) t = t.replace(/&(?:amp|lt|gt|nbsp|#39|quot);/g, function (x) { return ENT[x]; });
    var r = tr0(t, 0);
    return r === null ? s : s.slice(0, s.length - s.replace(/^\s+/, "").length) + r + s.slice(s.replace(/\s+$/, "").length);
  }
  // For "Copy result": each line, or the label before its colon.
  function msg(s) {
    return String(s).split("\n").map(function (l) {
      var r = tr(l);
      if (r !== l) return r;
      var i = l.indexOf(": ");
      return i > 0 ? tr(l.slice(0, i)) + l.slice(i) : l;
    }).join("\n");
  }
  TB.lang = L.code;
  TB.t = tr;
  TB.msg = msg;
  TB.hi = { tr: tr };   // older names, read by tools.js (TB.hiText) and the Hindi tests (TB.hi.tr)
  TB.hiText = msg;

  var SKIP = { NOSCRIPT: 1, SCRIPT: 1, STYLE: 1, TEXTAREA: 1, INPUT: 1, CODE: 1, SVG: 1, svg: 1 };
  var ATTRS = ["placeholder", "aria-label", "title", "data-label"];
  // Inside a chart (<svg>), only the plain text of its <text>/<tspan> labels is translated: never markup or attributes.
  function svgText(svg) {
    var ts = svg.querySelectorAll("text, tspan");
    for (var i = 0; i < ts.length; i++) {
      for (var n = ts[i].firstChild; n; n = n.nextSibling) {
        if (n.nodeType !== 3) continue;
        var v = n.nodeValue, x = tr(v);
        if (x !== v && x.indexOf("<") < 0) n.nodeValue = x;
      }
    }
  }
  function walk(el) {
    if (el && el.nodeType === 1 && (el.tagName === "svg" || el.tagName === "SVG") && el.getAttribute("lang") !== "en-IN") { svgText(el); return; }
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

  // The element's whole inner HTML in one go, if the table has it (true when it did).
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
    // When a script sets an element's innerHTML, its new children arrive one by one; walking them alone would translate
    // "<b>Heading.</b>" first, and the sentence around it (a table entry for the whole innerHTML, as the first walk of
    // the page uses) would then never match. So the element whose children changed is tried whole first.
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
  // Scripts that wrote a label before this file ran (site.js: the year picker's "(file now)") write it again now.
  try { document.dispatchEvent(new CustomEvent("tb-i18n", { detail: { lang: L.code } })); } catch (e) {}
})();
