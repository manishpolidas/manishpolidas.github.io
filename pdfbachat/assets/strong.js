// Stronger colours on every page: "Normal colours" never loads this file. With "Stronger colours" the page head loads it before the page is drawn, so nothing flashes.
// lib/strong.css holds the colours. Here thin lines become 2 px, hard shadows become a line and what is chosen gets a thicker one, once through the rules of all.css. A rule without one of the site's colours belongs to a paper and stays as it is.
(() => {
  const h = document.documentElement; let ops = []; const all = {}, LINE = "0 0 0 2px var(--rule)", EDGES = ["", "-top", "-right", "-bottom", "-left", "-inline", "-block", "-inline-start", "-inline-end", "-block-start", "-block-end"].map((x) => "border" + x);
  const thick = (v) => v.replace(/(^|\s)(\d*\.?\d+)px/g, (m, a, n) => (+n > 0 && +n < 2 ? a + "2px" : m));
  /** One shadow of a list: a hard shadow is now a line, a thin ring 2 px, the ring of what is chosen 4 px. */
  const ring = (s) => {
    const own = /var\(--(\w+)/.exec(s)?.[1]; if (/var\(--(sh|hair)\)/.test(s) && !/^0(px)? 0(px)? 0(px)? /.test(s) || /rgba\(8, ?18, ?80/.test(s)) return LINE;
    const at = /^(inset )?(\d*\.?\d+)(?:px)? 0(?:px)? 0(?:px)? (?:(\d*\.?\d+)px )?/.exec(s); if (!own || !at) return s;
    const chosen = /^(acc|sun|ink)$/.test(own), x = +at[2], w = +at[3] || 0; // the bar at the side of a row, or a ring all round
    return `${at[1] || ""}${x ? Math.max(x, 8) + "px" : 0} 0 0 ${w ? (w < 1.5 || !chosen ? Math.max(w, 2) : Math.max(w, 4)) + "px " : ""}` + s.slice(at[0].length);
  };
  const rings = (v) => [...new Set(v.split(/,\s*(?![^(]*\))/).map((s) => ring(s.trim())))].join(",");
  const put = (st, p, f) => { const v = st.getPropertyValue(p); if (!v) return; const n = f(v); if (n !== v) ops.push([st, p, v, n, st.getPropertyPriority(p)]); };
  function walk(rules) {
    for (const r of rules) {
      if (r.type === 4 || r.type === 12) { if (!/print/.test(r.media?.mediaText)) walk(r.cssRules); continue; }
      if (r.type !== 1 || /data-look|\.lkp/.test(r.selectorText)) continue;
      const st = r.style; for (const p of EDGES) if (/var\(|currentcolor|^[\d.]+px [a-z]+$/i.test(st.getPropertyValue(p))) put(st, p, thick);
      if (/\d/.test(st.borderWidth) && !st.borderColor && !st.getPropertyValue("border")) put(st, "border-width", thick);
      if (/var\(/.test(st.boxShadow)) put(st, "box-shadow", rings); else put(st, "box-shadow", (v) => (/rgba\(8, ?18, ?80/.test(v) ? rings(v) : v));
    }
  }
  /** The theme Simple keeps its own layout, words and one colour (data-look "more", the colours are at the end of lib/simple.css). Only its lines get thicker: thin ones 2 px, those of 2 px 3 px. */
  const more = (v) => v.replace(/(^|\s)(\d*\.?\d+)px/g, (m, a, n) => (+n > 0 && +n < 3 ? a + (+n < 2 ? 2 : 3) + "px" : m)), halo = (v) => v.replace(/(\b0(?:px)? 0(?:px)? 0(?:px)? )([12](?:\.\d+)?)px/g, (_, a, n) => a + (+n < 2 ? 2 : 3) + "px");
  function lines(rules) {
    for (const r of rules) {
      if (r.type === 4 || r.type === 12) { if (!/print/.test(r.media?.mediaText)) lines(r.cssRules); continue; }
      if (r.type !== 1 || /data-look|\.lkp/.test(r.selectorText)) continue;
      const st = r.style; for (const p of EDGES) if (/var\(|currentcolor/i.test(st.getPropertyValue(p))) put(st, p, more); if (/var\(/.test(st.boxShadow)) put(st, "box-shadow", halo);
    }
  }
  /** On or off, at once. Windows with its own contrast colours is left alone. */
  window.pbLook = (on) => {
    const plain = h.dataset.skin === "simple";
    if (on) { ops = all[plain] ||= []; if (!ops.length) for (const s of document.styleSheets) if ((plain ? /\/(all|simple)\.css/ : /\/all\.css/).test(s.href)) (plain ? lines : walk)(s.cssRules); }
    for (const [st, p, v, n, imp] of ops) st.setProperty(p, on ? n : v, imp);
    if (on && plain) h.dataset.look = "more"; else if (on) { h.dataset.look = "strong"; delete h.dataset.skin; window.pbTold?.(); } else { delete h.dataset.look; window.pbSkin?.(); }
  };
  try { if (h.dataset.look) pbLook(true); } catch {}
})();
