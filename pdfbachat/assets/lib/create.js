// Write a document in the browser and save it as PDF.
import { $, $$, el, esc, out, loadImage, canvasOf, inIndia, UserError } from "./core.js";
import { fields, dropzone, meter, results, dialog, toast, busy } from "./ui.js";
import { htmlToPdf, DOC_CSS, pageOpts, pageOf } from "./html2pdf.js";
import { LETTERS, letterFor, openLetter, paperHere } from "./office-letters.js";
import { paperRules } from "./paper-rules.js";
import { dayWay } from "./langs.js";

const KEY = "pdfbachat-doc", DAY = () => new Date().toLocaleDateString(dayWay, { day: "numeric", month: "long", year: "numeric" });
const CSS = DOC_CSS + "h1:first-child,h2:first-child,h3:first-child{margin-top:0}td,th{min-width:24px}";
const PB = '<hr class="pb">';
const TEMPLATES = {
  "Blank page": () => "<p><br></p>",
  Letter: () => `<p style="text-align:right">[Your name]<br>[Your address]<br>${inIndia() ? "[City, PIN code]" : "[City, postcode]"}<br>[Phone or email]</p><p>${DAY()}</p><p>[Name of the person]<br>[Position, organisation]<br>[Address]</p><p><b>Subject: [What this letter is about]</b></p><p>Dear Sir or Madam,</p><p>I am writing about [the matter]. [Say what happened, with dates and reference numbers.]</p><p>I request you to [what you want done] by [date]. Copies of [documents] are attached.</p><p>Thank you for your time.</p><p>Yours faithfully,</p><p><br></p><p>[Your name]</p>`,
  "Leave application": () => `<p>${DAY()}</p><p>To,<br>[Manager or Principal]<br>[Office or school name]</p><p><b>Subject: Leave from [start date] to [end date]</b></p><p>Respected Sir or Madam,</p><p>I request leave for [number] days, from [start date] to [end date], because of [reason].</p><p>[Name of colleague] will look after my work while I am away. I can be reached on [phone number] if something is urgent.</p><p>Kindly approve my leave.</p><p>Yours sincerely,</p><p><br></p><p>[Your name]<br>[Employee ID, or class and roll number]</p>`,
  Report: () => `<h1>[Report title]</h1><p>[Your name], ${DAY()}</p><hr><h2>Summary</h2><p>[Two or three sentences with the main result and what should happen next.]</p><h2>Background</h2><p>[Why this work was done.]</p><h2>Findings</h2><ul><li>[First finding]</li><li>[Second finding]</li></ul><table style="width:100%"><tbody><tr><th>Item</th><th>Last year</th><th>This year</th></tr><tr><td>[Item]</td><td>[0]</td><td>[0]</td></tr><tr><td>[Item]</td><td>[0]</td><td>[0]</td></tr></tbody></table><h2>Next steps</h2><ol><li>[Step, person, date]</li><li>[Step, person, date]</li></ol>`,
  "Meeting notes": () => `<h1>[Meeting name]</h1><p><b>Date:</b> ${DAY()}<br><b>Place:</b> [Room or link]<br><b>Present:</b> [Names]</p><h2>Points discussed</h2><ul><li>[Point]</li><li>[Point]</li></ul><h2>Decisions</h2><ul><li>[Decision]</li></ul><h2>Tasks</h2><table style="width:100%"><tbody><tr><th>Task</th><th>Who</th><th>By when</th></tr><tr><td>[Task]</td><td>[Name]</td><td>[Date]</td></tr><tr><td><br></td><td><br></td><td><br></td></tr></tbody></table><p>Next meeting: [date and time]</p>`,
};
const TAGS = /^(p|div|br|b|strong|i|em|u|s|strike|del|sub|sup|h[1-6]|ul|ol|li|table|thead|tbody|tfoot|tr|td|th|colgroup|col|a|img|blockquote|pre|code|hr|span|font|figure|figcaption|center|mark|small|section|article)$/;
const STYLES = ["font-weight", "font-style", "text-decoration", "text-decoration-line", "color", "background-color", "text-align", "font-size", "font-family", "margin-left", "text-indent", "width", "vertical-align", "list-style-type", "line-height"];
/** Keep only safe, useful markup from pasted or opened HTML. */
export function clean(html, { size = false } = {}) {
  const d = new DOMParser().parseFromString(html, "text/html"), o = document.implementation.createHTMLDocument("").createElement("div");
  (function copy(from, to) {
    for (const n of from.childNodes) {
      if (n.nodeType === 3) { to.append(n.data); continue; } if (n.nodeType !== 1) continue; const t = n.localName;
      if (/^(script|style|head|title|meta|link|iframe|object|embed|template|svg|noscript|button|select|textarea|audio|video)$/.test(t)) continue; if (!TAGS.test(t)) { copy(n, to); continue; }
      const e = o.ownerDocument.createElement(t), st = n.style;
      for (const a of ["colspan", "rowspan", "start"]) if (n.hasAttribute(a)) e.setAttribute(a, n.getAttribute(a));
      if (t === "a") { const h = n.getAttribute("href") || ""; if (/^(https?:|mailto:|tel:)/i.test(h)) e.setAttribute("href", h); } if (t === "hr" && n.className === "pb") e.className = "pb";
      if (t === "img") { const s = n.getAttribute("src") || ""; if (!/^data:image\//i.test(s)) continue; e.src = s; e.alt = n.alt; if (n.getAttribute("width")) e.setAttribute("width", n.getAttribute("width")); }
      for (const p of STYLES) { const v = st?.getPropertyValue(p); if (v && !/url\(|expression/i.test(v) && !(p === "font-size" && !size && /^h\d/.test(t)) && !(p === "background-color" && /^(#fff(fff)?|white|rgb\(255, 255, 255\)|transparent)$/i.test(v))) e.style.setProperty(p, v); }
      if (t === "blockquote" && st?.borderLeftStyle === "none") { e.style.border = "none"; e.style.padding = "0"; e.style.margin = `0 0 0 ${st.marginLeft || "0"}`; } // made by More indent, not a quote
      copy(n, e); to.append(e);
    }
  })(d.body, o);
  return o.innerHTML;
}

const createPdf = { mount(root, tool) {
  let timer, warned = false, res = null, R = null, ready = false, busyNow = false; const read = () => { try { return JSON.parse(localStorage.getItem(KEY)); } catch { return null; } }, was = read();
  const page = el("div.doc-page", { contenteditable: "true", role: "textbox", "aria-multiline": "true", "aria-label": "Your document", spellcheck: true }), state = el("span.small", { role: "status" }), words = el("span.small");
  const style = el("style", {}, CSS.replace(/([^{}]+)\{/g, (m, s) => s.split(/,(?![^(]*\))/).map((x) => (x.trim() === "body" ? ".doc-page" : ".doc-page " + x.trim())).join(",") + "{") + ".doc-page h1,.doc-page h2,.doc-page h3{font-family:inherit;font-weight:bold}");
  const f = fields([{ id: "name", label: "File name", type: "text", def: was?.opts?.name || "document" }, ...pageOpts({ numbers: false, size: paperHere() }).map((o) => (/^(margin|numbers)$/.test(o.id) ? { ...o, show: () => !R?.on } : o)), { id: "head", label: "Heading line repeated on each page", type: "text", placeholder: "Nothing" }], (v, id) => { R?.sync(); frame(); later(); });
  for (const k in was?.opts || {}) if (k in f.val && k !== "name") f.set(k, was.opts[k]);
  // The rules of a court or an office, off until something is typed there. The paper stays the one field above.
  R = paperRules({ page, paper: { get: () => ({ size: f.val.size, orient: f.val.orient, pt: pageOf(f.val).size }), set: (size, orient) => { f.set("size", size); f.set("orient", orient); }, focus: () => f.box.querySelector("select").focus() }, head: () => f.val.head?.trim(), changed: () => refresh(), touched: () => later() });
  if (was?.rules) { R.load(was.rules); f.set("orient", f.val.orient); }
  const heed = el("p.pr-run", { role: "status" }), refresh = () => { f.set("orient", f.val.orient); able(); }; // setting a field again shows or hides the ones the rules take over
  const exec = (c, v = null) => { page.focus(); document.execCommand("styleWithCSS", false, true); document.execCommand(c, false, v); marks(); later(); };
  const insert = (h) => exec("insertHTML", h);
  /** A table or a line goes between paragraphs: a browser breaks it inside one. Chrome leaves a list inside a paragraph, so that one is opened up first. */
  function between(h) {
    page.focus(); const s = getSelection(); if (!s.rangeCount || !page.contains(s.anchorNode)) return insert(h);
    const { startContainer, startOffset } = s.getRangeAt(0), keep = { startContainer, startOffset }, before = (n) => n.childNodes[Math.max(0, startOffset - 1)]; let on = startContainer; const put = (n) => { const r = document.createRange(); r.selectNode(n); s.removeAllRanges(); s.addRange(r); };
    if (on === page) on = before(page);
    for (const p of $$("p", page)) if ($("ul,ol,table,hr,p", p)) { if (on === p) on = before(p); p.replaceWith(...p.childNodes); }
    let at = on; while (at?.parentNode && at.parentNode !== page && !/^(TD|TH|BLOCKQUOTE)$/.test(at.parentNode.nodeName)) at = at.parentNode;
    if (!at?.parentNode) return insert(h);
    if (at.localName === "p" && !at.textContent.trim() && !$("img", at)) { put(at); return insert(h); }
    const p = el("p", {}, el("br")); let rest = null;
    if (/^(p|h[1-6]|div)$/.test(at.localName || "") && at.contains(keep.startContainer)) { const cut = document.createRange(); cut.setStart(keep.startContainer, keep.startOffset); cut.setEnd(at, at.childNodes.length); if (cut.toString().trim()) { rest = at.cloneNode(false); rest.append(cut.extractContents()); } }
    at.after(p); if (rest) p.after(rest); put(p); insert(h);
  }
  let kept = null, held = {}, want = null; document.addEventListener("selectionchange", () => { const s = getSelection(); if (s.rangeCount && page.contains(s.anchorNode)) { kept = s.getRangeAt(0).cloneRange(); marks(); } });
  const back = () => { page.focus(); if (kept && page.contains(kept.startContainer)) { const s = getSelection(); const st = { ...held }; s.removeAllRanges(); s.addRange(kept); if (kept.collapsed) for (const c in st) if (document.queryCommandState(c) !== st[c]) document.execCommand(c); } };
  const inside = (q) => { const s = getSelection(), n = s.rangeCount && page.contains(s.anchorNode) ? s.getRangeAt(0).startContainer : kept?.startContainer, e = n && (n.nodeType === 1 ? n : n.parentElement), c = e?.closest(q); return c && page.contains(c) && c !== page ? c : null; };

  const B = (t, label, fn, o = {}) => el("button.ib" + (o.wide ? ".t" : ""), { type: "button", title: label, "aria-label": label, "data-c": o.c, style: o.style, onmousedown: (e) => e.preventDefault(), onclick: fn }, t), S = () => el("span.sep");
  const block = el("select", { "aria-label": "Paragraph style", onchange: () => { back(); exec("formatBlock", block.value); } }, [["p", "Normal"], ["h1", "Heading 1"], ["h2", "Heading 2"], ["h3", "Heading 3"], ["blockquote", "Quote"], ["pre", "Code"]].map(([v, l]) => el("option", { value: v }, l)));
  const font = el("select", { "aria-label": "Font", onchange: () => { back(); if (font.value) exec("fontName", font.value); font.value = ""; } }, [["", "Font"], ["Arial", "Sans"], ["Times New Roman", "Serif"], ["Courier New", "Fixed width"]].map(([v, l]) => el("option", { value: v }, l)));
  const size = el("select", { "aria-label": "Text size", onchange: () => { back(); const v = size.value; size.value = ""; if (!v) return; want = v; exec("fontSize", 7); sized(); } }, [["", "Size"], ...[8, 9, 10, 11, 12, 14, 16, 18, 22, 28, 36, 48].map((v) => [v, v])].map(([v, l]) => el("option", { value: v }, l)));
  const sized = () => { if (want) for (const n of $$("[style*='xxx-large'],font[size='7']", page)) { n.removeAttribute("size"); n.style.fontSize = want + "pt"; } };
  const colour = (t, label, cmd, def) => { const bar = el("i", { style: { background: def } }), i = el("input", { type: "color", value: def, "aria-label": label, oninput: () => { bar.style.background = i.value; back(); exec(cmd, i.value); } }); return el("label.ib", { title: label }, el("span", {}, t, bar), i); };
  const picIn = el("input.vh", { type: "file", accept: "image/*", tabIndex: -1, "aria-hidden": "true", onchange: () => { if (picIn.files[0]) picture(picIn.files[0]); picIn.value = ""; } });
  const bar = el("div.doc-bar", { role: "toolbar", "aria-label": "Formatting" }, B("↶", "Undo", () => exec("undo")), B("↷", "Redo", () => exec("redo")), S(), block, font, size,
    B(el("b", {}, "B"), "Bold", () => exec("bold"), { c: "bold" }), B(el("em", {}, "I"), "Italic", () => exec("italic"), { c: "italic" }), B(el("u", {}, "U"), "Underline", () => exec("underline"), { c: "underline" }), B(el("s", {}, "S"), "Strike out", () => exec("strikeThrough"), { c: "strikeThrough" }), colour("A", "Text colour", "foreColor", "#b42318"), colour("▇", "Highlight", "hiliteColor", "#ffe08a"), S(),
    B("•", "Bulleted list", () => exec("insertUnorderedList"), { c: "insertUnorderedList" }), B("1.", "Numbered list", () => exec("insertOrderedList"), { c: "insertOrderedList" }), B("⇤", "Less indent", () => exec("outdent")), B("⇥", "More indent", () => exec("indent")), S(),
    ...[["Left", "justifyLeft"], ["Centre", "justifyCenter"], ["Right", "justifyRight"], ["Justify", "justifyFull"]].map(([t, c]) => B(t, "Align: " + t.toLowerCase(), () => exec(c), { c, wide: true })), S(),
    B("Link", "Add a link", link, { wide: true }), B("Picture", "Add a picture", () => picIn.click(), { wide: true }), B("Table", "Add or change a table", table, { wide: true }), B("Line", "Add a line", () => between("<hr><p><br></p>"), { wide: true }), B("Page break", "Start a new page here", () => between(PB + "<p><br></p>"), { wide: true }), B("Clear style", "Clear formatting", () => { exec("removeFormat"); exec("formatBlock", "p"); }, { wide: true }), picIn);

  async function link() {
    const cur = inside("a"), i = el("input", { type: "text", inputmode: "url", autocapitalize: "off", placeholder: "https://", value: cur?.getAttribute("href") || "", "aria-label": "Address" }), t = el("input", { type: "text", value: cur?.textContent || String(kept || ""), "aria-label": "Text to show" }), keep = kept;
    const r = await dialog("Link", el("div", {}, el("p", {}, el("b", {}, "Text"), t), el("p", {}, el("b", {}, "Address"), i)), [{ label: cur ? "Change" : "Add", value: () => { let v = i.value.trim(); if (!v) return false; if (/^[\w.+-]+@[\w-]+\.\w/.test(v)) v = "mailto:" + v; if (!/^(https?:|mailto:|tel:)/i.test(v)) v = "https://" + v; return { v, t: t.value.trim() || v }; } }, ...(cur ? [{ label: "Remove link", ghost: true, value: () => "off" }] : []), { label: "Cancel", ghost: true }]);
    if (!r) return; kept = keep; if (cur) { const x = document.createRange(); x.selectNode(cur); kept = x; } back(); insert(r === "off" ? esc(cur.textContent) : `<a href="${esc(r.v)}">${esc(r.t)}</a>${cur ? "" : "&nbsp;"}`);
  }
  async function picture(file) {
    try { const im = await loadImage(file), k = Math.min(1, 1600 / Math.max(im.naturalWidth, im.naturalHeight)), png = /png|gif|webp|svg/.test(file.type), c = canvasOf(im, im.naturalWidth * k, im.naturalHeight * k); back(); insert(`<img src="${c.toDataURL(png ? "image/png" : "image/jpeg", 0.88)}" width="${Math.min(im.naturalWidth, 480)}" alt="">`); toast("Tap the picture to change its width."); } catch (e) { toast(e instanceof UserError ? e.message : "That picture could not be added."); }
  }
  async function table() {
    const cell = inside("td,th"), T = cell?.closest("table"), keep = kept;
    if (!T) {
      const n = (v, l) => el("input", { type: "number", min: "1", max: "50", value: v, "aria-label": l }), r = n("3", "Rows"), c = n("3", "Columns"), h = el("input", { type: "checkbox", checked: true, id: "th-row" });
      const v = await dialog("Table", el("div.flds", {}, el("div.fld", {}, el("label", {}, "Rows"), r), el("div.fld", {}, el("label", {}, "Columns"), c), el("div.fld.ck", {}, el("label", { for: "th-row" }, "First row is a heading"), h)), [{ label: "Add", value: () => ({ r: Math.min(50, Math.max(1, +r.value || 1)), c: Math.min(20, Math.max(1, +c.value || 1)), h: h.checked }) }, { label: "Cancel", ghost: true }]);
      if (!v) return; kept = keep; back(); const row = (t) => "<tr>" + `<${t}><br></${t}>`.repeat(v.c) + "</tr>"; return between(`<table style="width:100%"><tbody>${v.h ? row("th") : ""}${row("td").repeat(v.r - (v.h ? 1 : 0))}</tbody></table><p><br></p>`);
    }
    const act = await dialog("Change this table", el("p.small", {}, "The change is made next to the cell you are in."), [["Add row below", "r+"], ["Add column to the right", "c+"], ["Delete row", "r-"], ["Delete column", "c-"], ["Delete table", "x"]].map(([label, v]) => ({ label, ghost: true, value: () => v })).concat({ label: "Cancel" })); if (!act) return;
    const ri = cell.parentElement, ci = cell.cellIndex;
    if (act === "r+") { const n = ri.cloneNode(true); for (const c of $$("td,th", n)) { const d = el("td", {}, el("br")); d.style.cssText = c.style.cssText; if (c.colSpan > 1) d.colSpan = c.colSpan; c.replaceWith(d); } ri.after(n); }
    if (act === "c+") for (const r of T.rows) (r.cells[ci] || r.lastElementChild).after(el(r.cells[ci]?.localName || "td", {}, el("br")));
    if (act === "r-") ri.remove(); if (act === "c-") for (const r of [...T.rows]) r.cells[ci]?.remove(); if (act === "x" || !T.rows.length || !T.querySelector("td,th")) T.remove(); later();
  }
  page.addEventListener("click", async (e) => {
    if (e.target.localName !== "img") return; const im = e.target, max = page.clientWidth, i = el("input", { type: "range", min: "5", max: "100", value: String(Math.round((im.offsetWidth / max) * 100)), "aria-label": "Width" }), o = el("output", {}, i.value + "%"); i.oninput = () => (o.textContent = i.value + "%");
    const v = await dialog("Picture", el("p", {}, "Width of the page: ", o, i), [{ label: "Set width", value: () => i.value }, { label: "Remove picture", ghost: true, value: () => "x" }, { label: "Cancel", ghost: true }]); if (!v) return; if (v === "x") im.remove(); else { im.removeAttribute("width"); im.style.width = v + "%"; } later();
  });
  page.addEventListener("paste", (e) => { e.stopPropagation(); const d = e.clipboardData, im = [...d.files].find((x) => x.type.startsWith("image/")), h = d.getData("text/html"); e.preventDefault(); if (h) insert(clean(h)); else if (im) picture(im); else document.execCommand("insertText", false, d.getData("text/plain")); if (h) R.brought(); });
  page.addEventListener("drop", (e) => { const im = [...e.dataTransfer.files].find((x) => x.type.startsWith("image/")); if (im) { e.preventDefault(); e.stopPropagation(); picture(im); } });
  page.addEventListener("input", () => { sized(); later(); });
  page.addEventListener("keydown", (e) => { if (e.key === "Tab") { const c = inside("td,th"); if (c) { e.preventDefault(); const all = $$("td,th", c.closest("table")), n = all[all.indexOf(c) + (e.shiftKey ? -1 : 1)]; if (n) { const r = document.createRange(); r.selectNodeContents(n); const s = getSelection(); s.removeAllRanges(); s.addRange(r); } } else if (inside("li")) { e.preventDefault(); exec(e.shiftKey ? "outdent" : "indent"); } } if ((e.ctrlKey || e.metaKey) && e.key === "k") { e.preventDefault(); link(); } });

  function marks() { for (const b of $$("[data-c]", bar)) { let on = false; try { on = document.queryCommandState(b.dataset.c); } catch {} b.setAttribute("aria-pressed", String(on)); if (/^(bold|italic|underline|strikeThrough)$/.test(b.dataset.c)) held[b.dataset.c] = on; } const h = inside("h1,h2,h3,blockquote,pre"); block.value = h?.localName || "p"; }
  function frame() { const p = pageOf(f.val); page.style.width = p.size[0] / 0.75 + "px"; page.style.maxWidth = "100%"; page.style.padding = ((R?.on && R.margin) || p.margin).map((m) => Math.max(8, m / 0.75) + "px").join(" "); }
  function later() { if (res && !res.hidden) res.late?.(true); clearTimeout(timer); state.textContent = ""; timer = setTimeout(store, 600); }
  addEventListener("pagehide", () => { if (timer) store(); });
  function store() {
    clearTimeout(timer); timer = 0;
    const n = page.innerText.trim(); words.textContent = n ? n.split(/\s+/).length.toLocaleString() + " words" : "Nothing written yet"; ready = !!n || !!$("img,table,hr", page); if (n || R.on) R.later(); able(); res.late?.();
    try { localStorage.setItem(KEY, JSON.stringify({ html: page.innerHTML, opts: f.val, rules: R.state() })); state.textContent = "Draft kept in this browser"; warned = false; } catch { state.textContent = "Draft not kept: it is too large"; if (!warned) toast("This document is too large to keep as a draft. Save the PDF before you leave."); warned = true; }
  }
  const used = () => page.innerText.replace(/\s/g, "").length > 0 || !!$("img", page);
  async function load(html, name, size) { if (used() && page.innerHTML !== load.last && !(await dialog("Replace what is on the page?", el("p", {}, "The text you have now will be lost."), [{ label: "Replace", value: () => true }, { label: "Keep it", ghost: true }]))) return; page.innerHTML = html; load.last = page.innerHTML; R.brought(); if (name) f.set("name", name); if (size) { f.set("size", size); frame(); } store(); if (letter) toEditor(); page.focus(); }
  const open = dropzone({ accept: ".docx,.html,.htm,.txt,.md", small: true, label: "Open a document", onfiles: async ([x]) => {
    try {
      const O = await import("./office-in.js"), nm = x.name.replace(/\.[^.]+$/, ""); let h;
      if (/\.docx$/i.test(x.name)) { const d = await O.docx(x.bytes); h = d.sections.map((s) => s.html).join(PB); for (const [, u] of [...h.matchAll(/src="(blob:[^"]+)"/g)]) { const c = canvasOf(await loadImage(u)); h = h.replaceAll(u, c.toDataURL("image/png")); } d.free(); h = clean(h, { size: true }); }
      else { const t = O.decode(x.bytes); h = /\.html?$/i.test(x.name) ? clean(t) : /\.md$/i.test(x.name) ? clean(await (await (await import("./core.js")).L.marked()).parse(t)) : t.split(/\r?\n\r?\n/).map((p) => `<p>${esc(p).replace(/\r?\n/g, "<br>")}</p>`).join(""); }
      load(h, nm);
    } catch (e) { toast(e instanceof UserError ? e.message : "That file could not be opened."); console.warn(e); }
  } });
  res = el("div.plate.out", { hidden: true }); const m = meter({ stop: true }), go = el("button.btn", { type: "button", onclick: run }, "Make PDF"); res.sig = () => JSON.stringify([page.innerHTML, f.val, R.state()]);
  const wipe = el("button.btn.ghost", { type: "button", onclick: async () => { if (!(await dialog("Clear this document?", el("p", {}, "The page and the draft kept in this browser are both removed."), [{ label: "Clear", value: () => true }, { label: "Keep it", ghost: true }]))) return; page.innerHTML = "<p><br></p>"; store(); clearTimeout(timer); timer = 0; localStorage.removeItem(KEY); state.textContent = "Draft removed"; } }, "Clear draft");
  // Letters to offices: a second view of this page, at #letter=street. Search sends its words along as #find=, and the letter that fits them opens.
  let letter = null, sticky = false; const main = el("div"), office = el("div", { hidden: true }), letters = el("div.ol-start", {}, el("h3", {}, "Letters to offices"), el("p.small", {}, "Pick the problem and fill the yellow gaps. In English or Hindi."), el("p.acts", {}, Object.entries(LETTERS).map(([id, l]) => el("a.btn.ghost.small", { href: "#letter=" + id }, l.name))));
  function close() { if (!letter) return false; letter.close(); letter = null; office.hidden = true; main.hidden = false; busy(sticky); return true; }
  function toEditor() { history.pushState(null, "", location.pathname + location.search); close(); }
  function route() {
    let h = ""; try { h = decodeURIComponent(location.hash.slice(1)); } catch { /* not ours */ } const [, how, what] = /^(letter|find)=(.*)$/.exec(h) || [], id = how === "find" ? letterFor(what) : Object.hasOwn(LETTERS, what || "") ? what : ""; if (how === "find") history.replaceState(null, "", id ? "#letter=" + id : location.pathname + location.search);
    if (h === "rules" || (how === "find" && !id && /court|petition|pleading|line number|spacing|margin|filing/i.test(what))) { close(); setTimeout(R.open); return true; }
    if (!id) return close(); if (letter) close(); else if (used()) store(); sticky = document.body.classList.contains("busy"); main.hidden = true; office.hidden = false;
    letter = openLetter(id, { root: office, back: () => { toEditor(); letters.scrollIntoView(); letters.querySelector(`[href="#letter=${id}"]`).focus({ preventScroll: true }); }, edit: load });
  }
  root.append(main, office); main.append(style, el("div.plate.work", {},
    el("section.step", {}, el("h2", {}, "1. Start from"), el("p.acts", {}, Object.entries(TEMPLATES).map(([n, h]) => el("button.btn.ghost.small", { type: "button", onclick: () => load(h(), n === "Blank page" ? "document" : n.toLowerCase()) }, n)), el("a.btn.ghost.small", { href: document.documentElement.dataset.base + "resume-builder/#letter", onclick: () => used() && store() }, "Cover letter from your resume")), letters, open.box),
    el("section.step", {}, el("h2", {}, "2. Write"), bar, el("div.doc-desk", {}, page), el("p.acts", { style: "margin-top:6px;gap:16px" }, words, state)),
    el("section.step", {}, el("h2", {}, "3. Page"), f.box, R.box), el("section.step.run", {}, el("p.acts", {}, go, wipe), heed, m.box)), res);
  document.execCommand("defaultParagraphSeparator", false, "p");
  page.innerHTML = was?.html ? clean(was.html, { size: true }) : "<p><br></p>"; frame(); store(); if (was?.html && used()) state.textContent = "Your last draft was opened"; else if (!was) localStorage.removeItem(KEY);

  /** The button waits while a rule does not fit, and says why. */
  function able() { const b = R.bad[0]; go.disabled = busyNow || !!b || (!ready && !R.blank); heed.textContent = b ? `Rules: ${b[1]}` : R.on ? "Look at the rules and at the finished page before you hand it in." : ""; }
  async function run() {
    if (!(await R.ask())) return; busyNow = true; go.disabled = true; res.hidden = true; res.used = res.sig(); m.set(0.02, "Working…");
    try {
      const o = f.val, pg = pageOf(o), name = (o.name || "document").trim().replace(/[\\/:*?"<>|]+/g, "-").replace(/\.pdf$/i, "") || "document", header = o.head?.trim() ? { all: `<p style="text-align:center;color:#555;font-size:9pt;margin:0">${esc(o.head.trim())}</p>`, at: Math.max(12, pg.margin[0] / 2 - 6) } : null;
      const css = CSS + "hr.pb{break-after:page;border:0;margin:0;height:0}", progress = (p, t) => m.set(p, t);
      if (R.on) { const x = await R.pdf(page.innerHTML, { title: name, css, line: esc(o.head?.trim() || ""), progress }); m.done(); results(res, [out(name + ".pdf", x.bytes)], { note: x.over.length ? "" : x.note, html: x.over.length ? el("div", {}, el("div.note", { role: "alert" }, ...x.over.map((t) => el("p", {}, el("b", {}, t)))), el("p.small", {}, x.note)) : null }); }
      else { const stats = {}, b = await htmlToPdf(page.innerHTML, { ...pg, header, title: name, css, progress, stats }); m.done(); results(res, [out(name + ".pdf", b)], { note: stats.unseen ? "Words in every script can be searched and copied." : "" }); }
    } catch (e) { m.fail(e); }
    busyNow = false; able();
  }
  addEventListener("hashchange", route); route();
  return { take: (fs) => { if (letter) toEditor(); return open.take(fs); } };
} };
export default { "create-pdf": createPdf };
