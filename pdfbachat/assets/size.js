// Larger text on every page. With "Normal" this file is not loaded at all, but for the theme Simple, where no words are under 18px and no button is lower than 56px. With "Large" or "Very large" the page head loads it before the page is drawn, so nothing jumps.
// It goes once through the rules of all.css (and of stamps.css or simple.css, when that theme is on) and makes words, buttons and fields larger, and lets the phone layout start earlier. Pictures, papers and anything a tool sets itself stay as they are.
(() => {
  const h = document.documentElement, done = new Set(), LV = [1, 1.25, 1.5], ops = [], n2 = (n) => Math.round(n * 100) / 100, real = window.matchMedia.bind(window);
  let z = 1, low = 0; // low: the smallest words of the theme Simple, 0 elsewhere
  const t = (s) => Math.max(low, s <= 18 ? s * z : s + 18 * (z - 1)), high = (s) => Math.max(low && s >= 40 ? 56 : 0, t(s)), same = () => z === 1 && !low; // big headings grow by the same steps as the text, not by the same share
  const px = (f) => (v) => v.replace(/([\d.]+)px/g, (_, n) => n2(f(+n)) + "px"), wide = (v) => (z === 1 ? v : v.replace(/((?:min|max)-width:\s*)([\d.]+)px/g, (_, a, n) => a + n2(n * z) + "px"));
  const words = (v) => { const m = Math.max(...(v.match(/[\d.]+(?=px)/g) || [18]).map(Number)), k = t(m) / m; return v.replace(/([\d.]+)(px|vw|svh)/g, (_, n, u) => n2(n * k) + u); };
  const PAPER = /\.(ol-paper|lk|nc-cov|nc-maybe)\b/, PIC = /(img|canvas|i|em|s|\.art|\.zd-art|:before|:after|\.pg)$/, still = /\/open-zip\//.test(location.pathname); // Open a ZIP picks its layout by itself
  const add = (st, p, f) => { const v = st.getPropertyValue(p); if (v) ops.push(() => st.setProperty(p, same() ? v : f(v), st.getPropertyPriority(p))); };
  const near = (st, p, a, b) => { const v = st.getPropertyValue(p), n = parseFloat(v); return /^[\d.]+px$/.test(v) && n >= a && n <= b; };
  function walk(rules) {
    for (const r of rules) {
      if (r.type === 4) { const m = r.media.mediaText; if (!still && /-width/.test(m)) ops.push(() => { r.media.mediaText = wide(m); }); }
      if (r.type === 4 || r.type === 12) { walk(r.cssRules); continue; }
      if (r.type !== 1 || PAPER.test(r.selectorText) || r.selectorText.startsWith("html[data-size")) continue;
      const st = r.style, sel = r.selectorText;
      if (/^:root(\[data-skin="?simple"?\])?$/.test(sel)) for (const p of ["--t1", "--t2", "--t3", "--t4", "--t5", "--t6", "--h1", "--h2", "--h3"]) add(st, p, px(p[2] === "h" ? high : t)); // the scale in site.css
      if (/px/.test(st.getPropertyValue("font-size"))) add(st, "font-size", words); else if (/px.*var\(/.test(st.getPropertyValue("font"))) add(st, "font", px(t));
      if (near(st, "line-height", 16, 60)) add(st, "line-height", px((s) => Math.max(low * 1.3, t(s))));
      if (near(st, "min-height", 22, 100)) add(st, "min-height", px(high));
      if (/svg$/.test(sel)) { for (const p of ["width", "height"]) if (near(st, p, 12, 30)) add(st, p, px(t)); } else if (near(st, "height", 34, 100) && !/px/.test(st.width) && !PIC.test(sel)) add(st, "height", px(high));
      const g = st.getPropertyValue("grid-template-columns"); if (/auto-fi/.test(g) && !/thumbs|pages|zd-/.test(sel)) ops.push(() => st.setProperty("grid-template-columns", z === 1 ? g : g.replace(/minmax\(([\d.]+)px/g, (_, n) => `minmax(min(100%, ${n2(n * z)}px)`)));
    }
  }
  window.matchMedia = (q) => real(still ? q : wide(q)); // a tool that asks "is this a wide screen?" gets the same answer as the styles
  window.pbSize = (i) => {
    low = h.dataset.skin === "simple" ? 18 : 0; if (!ops.length && !i && !low) return; for (const s of document.styleSheets) if (/\/(all|stamps|simple|kite|ink|works|acting|table)\.css/.test(s.href) && !done.has(s)) { done.add(s); walk(s.cssRules); } // the file of a theme may come later, see app.js
    const own = Math.max(1, parseFloat(getComputedStyle(h).fontSize) / 16 || 1); z = i ? Math.min(2, LV[i] * own) : 1; // larger text set in the browser itself is added to
    for (const f of ops) f(); h.style.setProperty("--z", z); if (i) h.dataset.size = i; else { delete h.dataset.size; h.style.removeProperty("--z"); }
  };
  try { pbSize(+localStorage["pb-size"] || 0); } catch {}
})();
