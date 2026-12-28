// Markdown reader: text to a tree (lexer) and to HTML (parse). Covers the common rules plus tables, tasks, strike-through and bare links.
const esc = (s) => String(s).replace(/&(?!#?\w+;)/g, "&amp;").replace(/[<>"']/g, (c) => ({ "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]), escAll = (s) => String(s).replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);
const HR = /^ {0,3}([-*_])[ \t]*(?:\1[ \t]*){2,}$/, HEAD = /^ {0,3}(#{1,6})(?:[ \t]+(.*?))?(?:[ \t]+#+)?[ \t]*$/, FENCE = /^( {0,3})(`{3,}|~{3,})[ \t]*([^`]*)$/, ITEM = /^( {0,3})([-+*]|\d{1,9}[.)])(?:([ \t]+)(.*)|[ \t]*)$/, QUOTE = /^ {0,3}>[ \t]?/, DEF = /^ {0,3}\[([^\]]+)\]:[ \t]*(?:<([^>]*)>|(\S+))(?:[ \t]+(?:"([^"]*)"|'([^']*)'|\(([^)]*)\)))?[ \t]*$/;
const BLOCKTAG = /^ {0,3}<(?:\/?(?:address|article|aside|blockquote|body|center|details|dialog|dd|div|dl|dt|fieldset|figcaption|figure|footer|form|h[1-6]|head|header|hr|html|iframe|li|link|main|menu|meta|nav|ol|p|pre|script|section|style|summary|table|tbody|td|tfoot|th|thead|title|tr|ul)(?=[\s/>]|$)|!--|\?|![A-Z])/i, RULE = /^ {0,3}\|?[ \t]*:?-+:?[ \t]*(\|[ \t]*:?-+:?[ \t]*)*\|?[ \t]*$/;
const cells = (s) => { s = s.trim().replace(/^\|/, ""); if (/(^|[^\\])\|$/.test(s)) s = s.slice(0, -1); const r = [""]; for (let i = 0; i < s.length; i++) { if (s[i] === "\\" && s[i + 1] === "|") { r[r.length - 1] += "|"; i++; } else if (s[i] === "|") r.push(""); else r[r.length - 1] += s[i]; } return r.map((x) => x.trim()); };
const blank = (s) => !s || !s.trim(), key = (s) => s.trim().replace(/\s+/g, " ").toLowerCase(), tabs = (s) => s.replace(/^[ \t]+/, (w) => { let r = ""; for (const c of w) r += c === "\t" ? " ".repeat(4 - (r.length % 4)) : " "; return r; });
const interrupts = (s) => HR.test(s) || HEAD.test(s) || FENCE.test(s) || QUOTE.test(s) || BLOCKTAG.test(s) || (/^ {0,3}(?:[-+*]|1[.)])[ \t]+\S/.test(s));

function blocks(L, cx, deep = 0) {
  const out = []; let i = 0;
  const inl = (t) => { const k = { t, r: [] }; cx.todo.push(k); return k.r; };
  while (i < L.length) {
    const s = L[i]; let m;
    if (blank(s)) { let n = i; while (n < L.length && blank(L[n])) n++; if (out.length) out.push({ type: "space", raw: "\n" }); i = n; continue; }
    if (/^ {4}/.test(s)) { const b = []; while (i < L.length && (/^ {4}/.test(L[i]) || blank(L[i]))) b.push(L[i++].slice(4)); while (blank(b[b.length - 1])) b.pop(); out.push({ type: "code", lang: "", text: b.join("\n") }); continue; }
    if ((m = FENCE.exec(s))) { const end = new RegExp(`^ {0,3}${m[2][0] === "`" ? "`" : "~"}{${m[2].length},}[ \\t]*$`), pad = new RegExp(`^ {0,${m[1].length}}`), b = []; i++; while (i < L.length && !end.test(L[i])) b.push(L[i++].replace(pad, "")); i++; out.push({ type: "code", lang: m[3].trim(), text: b.join("\n") }); continue; }
    if ((m = HEAD.exec(s))) { const t = (m[2] || "").replace(/^#+$/, ""); out.push({ type: "heading", depth: m[1].length, text: t, tokens: inl(t) }); i++; continue; }
    if (HR.test(s)) { out.push({ type: "hr" }); i++; continue; }
    if (QUOTE.test(s)) { const b = []; while (i < L.length && !blank(L[i]) && (QUOTE.test(L[i]) || !interrupts(L[i]))) b.push(tabs(L[i++].replace(QUOTE, ""))); out.push({ type: "blockquote", text: b.join("\n"), tokens: deep > 40 ? [] : blocks(b, cx, deep + 1) }); continue; }
    if ((m = ITEM.exec(s)) && deep < 40) {
      const kind = (x) => (/\d/.test(x) ? x.slice(-1) : x), k = kind(m[2]), ord = /\d/.test(m[2]), list = { type: "list", ordered: ord, start: ord ? parseInt(m[2]) : "", loose: false, items: [] };
      while (i < L.length && (m = ITEM.exec(L[i])) && kind(m[2]) === k && !HR.test(L[i])) {
        const gap = (m[3] || " ").length, ind = m[1].length + m[2].length + (gap > 4 || blank(m[4]) ? 1 : gap), b = [m[4] === undefined ? "" : " ".repeat(gap > 4 ? gap - 1 : 0) + m[4]]; let empty = false; i++;
        while (i < L.length) {
          const t = L[i];
          if (blank(t)) { let n = i; while (n < L.length && blank(L[n])) n++; const nx = L[n]; if (nx === undefined) { i = n; break; } if (nx.search(/\S/) >= ind && !(b.length === 1 && blank(b[0]))) { for (; i < n; i++) b.push(""); empty = true; continue; } const same = ITEM.exec(nx); if (same && kind(same[2]) === k) list.loose = true; i = n; if (!same || kind(same[2]) !== k) L.splice(i, 0, ""); break; }
          if (t.search(/\S/) >= ind) { b.push(t.slice(ind)); i++; continue; }
          if (ITEM.test(t) || interrupts(t) || empty || b[b.length - 1] === "") break;
          b.push(t.trimStart()); i++; // the paragraph runs on without its indent
        }
        const it = { type: "list_item", task: false, checked: undefined, text: b.join("\n") }; let q;
        if ((q = /^\[([ xX])\][ \t]+(?=\S)/.exec(b[0]))) { it.task = true; it.checked = q[1] !== " "; b[0] = b[0].slice(q[0].length); it.text = b.join("\n"); }
        it.tokens = blocks(b, cx, deep + 1); if (it.tokens.some((x, n) => x.type === "space" && n < it.tokens.length - 1)) list.loose = true; list.items.push(it);
      }
      for (const it of list.items) { it.loose = list.loose; if (!list.loose) it.tokens = it.tokens.map((x) => (x.type === "paragraph" ? { ...x, type: "text" } : x)); }
      out.push(list); continue;
    }
    if (BLOCKTAG.test(s)) { const b = [], end = /^ {0,3}<!--/.test(s) ? /-->/ : (m = /^ {0,3}<(script|style|pre)\b/i.exec(s)) ? new RegExp(`</${m[1]}>`, "i") : null; while (i < L.length && (end || !blank(L[i]))) { b.push(L[i++]); if (end?.test(b[b.length - 1])) break; } out.push({ type: "html", text: b.join("\n"), raw: b.join("\n") }); continue; }
    if ((m = DEF.exec(s))) { cx.refs[key(m[1])] ??= { href: m[2] ?? m[3], title: m[4] ?? m[5] ?? m[6] }; i++; continue; }
    if (s.includes("|") && L[i + 1] !== undefined && RULE.test(L[i + 1]) && cells(s).length === cells(L[i + 1]).length && (L[i + 1].includes("|") || s.trim().startsWith("|"))) {
      const align = cells(L[i + 1]).map((c) => (/^:.*:$/.test(c) ? "center" : /:$/.test(c) ? "right" : /^:/.test(c) ? "left" : null)), row = (t, h) => { const c = cells(t); return align.map((a, n) => ({ text: c[n] || "", tokens: inl(c[n] || ""), header: h, align: a })); }, t = { type: "table", align, header: row(s, true), rows: [] };
      i += 2; while (i < L.length && !blank(L[i]) && !interrupts(L[i])) t.rows.push(row(L[i++], false)); out.push(t); continue;
    }
    const b = [s]; i++; let h = 0;
    while (i < L.length && !blank(L[i])) { if ((m = /^ {0,3}(=+|-+)[ \t]*$/.exec(L[i]))) { h = m[1][0] === "=" ? 1 : 2; i++; break; } if (interrupts(L[i])) break; b.push(L[i++]); }
    const t = b.map((x) => x.trimStart()).join("\n").trimEnd(); out.push(h ? { type: "heading", depth: h, text: t, tokens: inl(t) } : { type: "paragraph", text: t, tokens: inl(t) });
  }
  return out;
}
const PUNCT = /[\p{P}\p{S}]/u, URLISH = /^(?:https?:\/\/|www\.)[^\s<]+/i, MAIL = /^[\w.+-]+@[\w-]+(?:\.[\w-]+)+/;
/** Where the link's address and title are, from the "(" on. */
function target(s, i) {
  let p = i + 1, href = "", title; while (/\s/.test(s[p] || "")) p++;
  if (s[p] === "<") { const e = s.indexOf(">", p); if (e < 0) return null; href = s.slice(p + 1, e); p = e + 1; } else { let d = 0; for (; p < s.length && !/\s/.test(s[p]); p++) { if (s[p] === "\\" && s[p + 1]) { href += s[++p]; continue; } if (s[p] === "(") d++; if (s[p] === ")" && d-- === 0) break; href += s[p]; } }
  while (/\s/.test(s[p] || "")) p++; const q = { '"': '"', "'": "'", "(": ")" }[s[p]];
  if (q) { let e = p + 1; while (e < s.length && s[e] !== q) e += s[e] === "\\" ? 2 : 1; title = s.slice(p + 1, e); p = e + 1; while (/\s/.test(s[p] || "")) p++; }
  return s[p] === ")" ? { href, title, end: p + 1 } : null;
}
function inline(s, cx, deep = 0, inLink = false) {
  const N = [], text = (t) => { const z = N[N.length - 1]; if (z?.type === "text") { z.text += t; z.raw += t; } else N.push({ type: "text", text: t, raw: t }); };
  let i = 0;
  while (i < s.length) {
    const c = s[i], r = s.slice(i, i + 2048); let m;
    if (c === "\\") { if (s[i + 1] === "\n") { N.push({ type: "br" }); i += 2; continue; } if (s[i + 1] && /[!-/:-@[-`{-~]/.test(s[i + 1])) { N.push({ type: "escape", text: s[i + 1], raw: s.slice(i, i + 2) }); i += 2; continue; } }
    if (c === "`") { const n = /^`+/.exec(s.slice(i))[0].length; let e = i + n, z = -1; while ((e = s.indexOf("`", e)) >= 0) { const k = /^`+/.exec(s.slice(e))[0].length; if (k === n) { z = e; break; } e += k; } if (z >= 0) { let t = s.slice(i + n, z).replace(/\n/g, " "); if (/^ .*[^ ].* $/.test(t)) t = t.slice(1, -1); N.push({ type: "codespan", text: t }); i = z + n; } else { text("`".repeat(n)); i += n; } continue; }
    if (c === "\n") { const z = N[N.length - 1], hard = z?.type === "text" && / {2,}$/.test(z.text); if (z?.type === "text") z.text = z.raw = z.text.trimEnd(); if (hard || cx.o.breaks) N.push({ type: "br" }); else text("\n"); i++; continue; }
    if (c === "<") {
      if ((m = /^<([a-z][a-z0-9+.-]{1,31}:[^\s<>]*)>/i.exec(r))) { N.push({ type: "link", href: m[1], text: m[1], tokens: [{ type: "text", text: m[1], raw: m[1] }] }); i += m[0].length; continue; }
      if ((m = /^<([\w.+-]+@[\w-]+(?:\.[\w-]+)+)>/.exec(r))) { N.push({ type: "link", href: "mailto:" + m[1], text: m[1], tokens: [{ type: "text", text: m[1], raw: m[1] }] }); i += m[0].length; continue; }
      if ((m = /^(?:<!--[\s\S]*?-->|<\/[a-z][\w-]*\s*>|<[a-z][\w-]*(?:\s+[\w:@.-]+(?:\s*=\s*(?:"[^"]*"|'[^']*'|[^\s"'=<>`]+))?)*\s*\/?>)/i.exec(r))) { N.push({ type: "html", text: m[0], raw: m[0] }); i += m[0].length; continue; }
    }
    if ((c === "[" || (c === "!" && s[i + 1] === "[")) && deep < 20) {
      const pic = c === "!", a = i + (pic ? 2 : 1); let e = a, d = 1; for (; e < s.length; e++) { if (s[e] === "\\") e++; else if (s[e] === "`") { const n = /^`+/.exec(s.slice(e))[0], z = s.indexOf(n, e + n.length); if (z > 0) e = z + n.length - 1; } else if (s[e] === "[") d++; else if (s[e] === "]" && --d === 0) break; }
      if (e < s.length && (pic || !inLink)) {
        const label = s.slice(a, e); let t = s[e + 1] === "(" ? target(s, e + 1) : null;
        if (!t) { m = /^\[([^\]]*)\]/.exec(s.slice(e + 1, e + 1000)); const R = cx.refs[key(m?.[1] || label)]; if (R) t = { ...R, end: e + 1 + (m ? m[0].length : 0) }; }
        if (t) { N.push(pic ? { type: "image", href: t.href, title: t.title, text: label, raw: s.slice(i, t.end) } : { type: "link", href: t.href, title: t.title, text: label, raw: s.slice(i, t.end), tokens: inline(label, cx, deep + 1, true) }); i = t.end; continue; }
      }
    }
    if (!inLink && cx.o.gfm !== false && /[hw\w]/i.test(c) && (i === 0 || /[\s*_~(]/.test(s[i - 1]))) {
      if ((m = URLISH.exec(r))) { let u = m[0].replace(/[?!.,:*_~'";]+$/, ""); while (u.endsWith(")") && u.split(")").length > u.split("(").length) u = u.slice(0, -1); N.push({ type: "link", href: /^www/i.test(u) ? "http://" + u : u, text: u, tokens: [{ type: "text", text: u, raw: u }] }); i += u.length; continue; }
      if ((m = MAIL.exec(r))) { N.push({ type: "link", href: "mailto:" + m[0], text: m[0], tokens: [{ type: "text", text: m[0], raw: m[0] }] }); i += m[0].length; continue; }
    }
    if (c === "*" || c === "_" || c === "~") {
      let n = 1; while (s[i + n] === c) n++; const a = i ? s[i - 1] : " ", b = s[i + n] || " ", wa = /\s/.test(a), wb = /\s/.test(b), pa = PUNCT.test(a), pb = PUNCT.test(b), left = !wb && (!pb || wa || pa), right = !wa && (!pa || wb || pb);
      if (c === "~" && n > 2) text(c.repeat(n)); else N.push({ mark: c, n, full: n, open: c === "_" ? left && (!right || pa) : left, close: c === "_" ? right && (!left || pb) : right }); i += n; continue;
    }
    const p = r.slice(1).search(/[\\`\n<[!*_~]|[\s(](?=[\w])/); const n = /^[ (]\w/.test(r) ? 1 : p < 0 ? r.length : p + 1 + (/[\s(]/.test(r[p + 1]) && r[p + 1] !== "\n" ? 1 : 0); text(s.slice(i, i + n)); i += n;
  }
  // pair the star, underscore and tilde runs
  for (let k = 0; k < N.length; k++) {
    const B = N[k]; if (!B.mark || !B.close) continue;
    while (B.n > 0) {
      let j = k - 1; for (; j >= 0; j--) { const A = N[j]; if (A.mark === B.mark && A.open && A.n > 0 && (B.mark !== "~" || A.n === B.n) && !((A.close || B.open) && (A.full + B.full) % 3 === 0 && (A.full % 3 || B.full % 3))) break; }
      if (j < 0) break;
      const A = N[j], w = B.mark === "~" ? B.n : A.n > 1 && B.n > 1 ? 2 : 1, kids = N.splice(j + 1, k - j - 1).map(plain); A.n -= w; B.n -= w;
      N.splice(j + 1, 0, { type: B.mark === "~" ? "del" : w === 2 ? "strong" : "em", tokens: join(kids), text: kids.map((x) => x.text || "").join("") }); k = j + 2;
    }
  }
  return join(N.map(plain));
}
const plain = (x) => (x.mark ? { type: "text", text: x.mark.repeat(x.n), raw: x.mark.repeat(x.n) } : x), join = (a) => { const r = []; for (const x of a) { const z = r[r.length - 1]; if (x.type === "text" && !x.text) continue; if (x.type === "text" && z?.type === "text") r[r.length - 1] = { type: "text", text: z.text + x.text, raw: z.raw + x.raw }; else r.push(x); } return r; };
export function lexer(src, o = {}) {
  const cx = { refs: Object.create(null), todo: [], o }, t = blocks(String(src).replace(/^\ufeff/, "").replace(/\r\n?/g, "\n").split("\n").map(tabs), cx);
  for (const k of cx.todo) k.r.push(...inline(k.t, cx)); return t;
}
/** Override html, image or link to change how those come out. */
export class Renderer {
  html(t) { return t.text; }
  image(t) { return `<img src="${esc(t.href)}" alt="${esc(t.text)}"${t.title ? ` title="${esc(t.title)}"` : ""}>`; }
  link(t, inner) { return `<a href="${esc(t.href)}"${t.title ? ` title="${esc(t.title)}"` : ""}>${inner}</a>`; }
}
export function parse(src, o = {}) {
  const R = o.renderer || new Renderer();
  const inl = (ts) => ts.map((t) => (t.type === "text" ? esc(t.text) : t.type === "escape" ? escAll(t.text) : t.type === "br" ? "<br>\n" : t.type === "codespan" ? `<code>${escAll(t.text)}</code>` : t.type === "html" ? R.html(t) : t.type === "image" ? R.image(t) : t.type === "link" ? R.link(t, inl(t.tokens)) : `<${t.type}>${inl(t.tokens)}</${t.type}>`)).join("");
  const row = (r, k) => `<tr>${r.map((c) => `<${k}${c.align ? ` align="${c.align}"` : ""}>${inl(c.tokens)}</${k}>`).join("")}</tr>\n`;
  const blk = (ts) => ts.map((t) => {
    switch (t.type) {
      case "heading": return `<h${t.depth}>${inl(t.tokens)}</h${t.depth}>\n`; case "paragraph": return `<p>${inl(t.tokens)}</p>\n`; case "text": return inl(t.tokens) + "\n"; case "hr": return "<hr>\n"; case "html": return R.html(t) + "\n";
      case "code": return `<pre><code${t.lang ? ` class="language-${esc(t.lang.split(/\s/)[0])}"` : ""}>${escAll(t.text)}\n</code></pre>\n`; case "blockquote": return `<blockquote>\n${blk(t.tokens)}</blockquote>\n`;
      case "list": { const g = t.ordered ? "ol" : "ul"; return `<${g}${t.ordered && t.start !== 1 ? ` start="${t.start}"` : ""}>\n${t.items.map((i) => `<li>${i.task ? `<input type="checkbox" disabled${i.checked ? " checked" : ""}> ` : ""}${blk(i.tokens).trimEnd()}</li>\n`).join("")}</${g}>\n`; }
      case "table": return `<table>\n<thead>\n${row(t.header, "th")}</thead>\n${t.rows.length ? `<tbody>\n${t.rows.map((r) => row(r, "td")).join("")}</tbody>\n` : ""}</table>\n`;
    } return "";
  }).join("");
  return blk(lexer(src, o));
}
export const marked = { parse, lexer, Renderer };
