// Cover sheets for exhibits: a list of files or titles, a counted label for each (Exhibit A, B, C), and a white sheet put in front of the right file.
// Sheets and the list are drawn by the same code as certificates (cert.js), so the picture on the screen and the paper agree. The files go in as they are: text, links, forms and bookmarks stay.
// Files are read one by one and let go again. Only the word, the count and the size of the sheets are kept.
import { L, el, out, intake, tryKey, openLib, loadImage, embedPic, visualSize, measure, seen, stem, uid, tick, UserError } from "./core.js";
import { dropzone, fields, meter, results, busy, dialog, toast, askPassword, errorText } from "./ui.js";
import { button, choice } from "./kit.js";
import { FONT, TALL, RTL, HINDI, clean, cut, start, needHindi, plain, wide, lacks, paint, makePdf, safe } from "./cert.js";
import { SIZES, carry, readOutline, writeOutline, onPage, stamper, saveBare } from "./ops-pages.js";
import { join } from "./front.js";
import { jpegTurn, turnMatrix } from "./html2pdf.js";
import { paperHere } from "./office-letters.js";

const KEY = "pb-covers", { min, max, round } = Math, INK = "#000000", PALE = "#6B6B6B", num = (n) => n.toLocaleString(), many = (n, w) => `${num(n)} ${w}${n === 1 ? "" : "s"}`;
/** Word -> how a list of them is headed. */
const WORDS = { Exhibit: "List of exhibits", Annex: "List of annexes", Annexure: "List of annexures", Appendix: "List of appendices", Schedule: "List of schedules" };

/* ---------- Counting ---------- */
const ROMAN = [[1000, "M"], [900, "CM"], [500, "D"], [400, "CD"], [100, "C"], [90, "XC"], [50, "L"], [40, "XL"], [10, "X"], [9, "IX"], [5, "V"], [4, "IV"], [1, "I"]];
/** 1 -> A, 27 -> AA, or 1, or I. */
export function label(n, how) {
  if (how === "1") return String(n); let s = ""; if (how === "I") { for (const [v, r] of ROMAN) while (n >= v) { s += r; n -= v; } return s; }
  for (; n > 0; n = Math.floor((n - 1) / 26)) s = String.fromCharCode(65 + ((n - 1) % 26)) + s; return s;
}
/** The other way: what was typed -> a number, or 0. A plain number is always understood. */
export function countOf(t, how) {
  t = clean(t).toUpperCase(); if (/^\d{1,5}$/.test(t)) return +t; if (!/^[A-Z]+$/.test(t)) return 0;
  if (how === "I") { let n = 0, s = t; for (const [v, r] of ROMAN) while (s.startsWith(r)) { n += v; s = s.slice(r.length); } return !s && label(n, "I") === t ? n : 0; }
  return t.length > 3 ? 0 : [...t].reduce((n, c) => n * 26 + c.charCodeAt(0) - 64, 0);
}
/** "rent_contract-final" -> "rent contract final". A dash inside a date stays. */
const tidy = (s) => { try { s = decodeURIComponent(s); } catch { /* a real percent sign */ } return clean(s.replace(/_+/g, " ").replace(/(\D|^)-+|-+(?=\D|$)/g, "$1 ")).slice(0, 600); };
const esc = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
/** "Exhibit C - Lease" -> its own label and the title, when the paper was named before. */
function named(t, word) { const m = word && t.match(new RegExp(`^${esc(word)}\\s+([A-Z]{1,3}|\\d{1,4}|[IVXLC]{1,7})(?:\\s*[-–—:.,]\\s*|\\s+|$)(.*)$`, "i")); return m && /^(\d+|[A-Z]+)$/.test(m[1]) && !/^(OF|TO|FOR|AND|THE|IN|ON|BY|NO|AT|OR|AS)$/.test(m[1]) ? { keep: m[1], title: clean(m[2]) } : null; }

/* ---------- Drawing: plain items in points, y down ---------- */
/** A text that starts from the right keeps its signs and numbers in the right order. */
const turned = (t, all = t) => (RTL.test(all) && RTL.test((all.match(/\p{L}/u) || [""])[0]) ? "\u202B" + t + "\u202C" : t);
function lines(f, t, w) {
  const r = []; let l = ""; for (let x of clean(t).split(" ")) {
    while (wide(f, x) > w) { const c = cut(x); let n = c.length - 1; while (n > 1 && wide(f, c.slice(0, n).join("")) > w) n--; if (n < 1) break; if (l) r.push(l); l = ""; r.push(c.slice(0, n).join("")); x = c.slice(n).join(""); }
    const j = l ? l + " " + x : x; if (l && wide(f, j) > w) { r.push(l); l = x; } else l = j; } if (l) r.push(l); return r;
}
/** A piece of text at one size: {h, put(items, x, y)}. al: c, "<" left, ">" right, s where its own script starts. most: lines before the letters get smaller. */
function block(t, z, w, { f = FONT.helv, al = "c", most = 99, c = INK, least = 0.3 } = {}) {
  if (!clean(t)) return null; let ls = lines(f, t, w / z); for (const z0 = z; ls.length > most && z > z0 * least; ) ls = lines(f, t, w / (z *= 0.94));
  const tall = TALL.test(t), up = tall ? 1.02 : 0.76, dn = tall ? 0.45 : 0.25, lh = tall ? 1.5 : 1.22, rt = turned("x", t) !== "x", right = al === ">" || (al === "s" && rt);
  return { z, h: z * (up + dn + lh * (ls.length - 1)), first: z * up, put(items, x, y) { ls.forEach((s, i) => { const v = turned(s, t), tw = wide(f, v) * z; items.push({ t: v, x: al === "c" ? x + (w - tw) / 2 : right ? x + w - tw : x, y: y + z * (up + lh * i), z, c, f, ls: 0 }); }); } };
}
/** One cover sheet on W by H points. s: {label, title, matter, by, pages, plain, pale} */
export function sheet(s, W, H) {
  const k0 = min(W, H * 1.2) / 595.28; for (let k = k0; ; k *= 0.93) {
    const w = W - 128 * k, big = !s.plain, c = s.pale ? PALE : INK, f = big ? FONT.helvB : FONT.helv, one = (big ? 66 : 38) * k, l0 = block(s.label, one, w, { f, most: 1, least: 0.45 }), l = l0;
    const b = [[0, l], [(big ? 26 : 20) * k, block(s.title, (big ? 25 : 19) * k, w, { most: 4, c })], [30 * k, (s.matter || s.by) && { h: 0.8 * k, put: (o, x, y) => { const a = min(w, 200 * k); o.push({ d: [["M", W / 2 - a / 2, y], ["L", W / 2 + a / 2, y]], s: INK, w: 0.8 * k }); } }], [20 * k, block(s.matter, 14 * k, w, { most: 4 })], [(s.matter ? 8 : 20) * k, block(s.by, 14 * k, w, { most: 3 })], [28 * k, block(s.pages, 13 * k, w)]].filter((x) => x[1]);
    const h = b.reduce((a, [g, x], i) => a + x.h + (i ? g : 0), 0), room = H - 96 * k; if (h > room && k > k0 * 0.2) continue;
    const items = []; let y = max(48 * k, (H - h) * 0.42); b.forEach(([g, x], i) => { if (i) y += g; x.put(items, 64 * k, y); y += x.h; }); return items;
  }
}
/** The list in front, over as many pages as it needs: [{items, at: [{row, x, y, w, h}]}]. rows: {label, title, page} */
export function listPages(rows, { heading, matter, by, word, last }, W, H) {
  const m = 60, w = W - m * 2, back = RTL.test((heading || word).match(/\p{L}/u)?.[0] || ""), z = 12, gap = 16, pw = last ? min(80, max(44, ...[last, ...rows.map((r) => String(r.page))].map((t) => wide(FONT.helvB, t) * z)) ) : 0, lw = min(w * 0.34, max(...[word, ...rows.map((r) => r.label)].map((t) => wide(FONT.helvB, turned(t)) * z)) + 2), tw = w - lw - gap - (last ? pw + gap : 0), pages = []; let p, y;
  const X = (x, cw) => (back ? W - x - cw : x), near = back ? ">" : "<", far = back ? "<" : ">", cell = (t, cw, al, f) => block(t, z, cw, { al, f }), put = (b, x, cw, y) => b && b.put(p.items, X(x, cw), y);
  const rule = (y, t) => p.items.push({ d: [["M", m, y], ["L", W - m, y]], s: INK, w: t });
  const head = () => { const h = [cell(word, lw, near, FONT.helvB), last && cell(last, pw, far, FONT.helvB)]; put(h[0], m, lw, y); put(h[1], m + w - pw, pw, y); y += max(...h.filter(Boolean).map((b) => b.h)) + 7; rule(y, 1.2); };
  const next = () => { pages.push((p = { items: [], at: [] })); y = m; if (pages.length === 1) for (const [t, s, f, g] of [[heading, 24, FONT.helvB, 12], [matter, 13, FONT.helv, 5], [by, 13, FONT.helv, 5]]) { const b = block(t, s, w, { f, al: near }); if (b) { b.put(p.items, m, y); y += b.h + g; } } if (y > m) y += 14; head(); };
  next(); for (const [i, r] of rows.entries()) {
    const a = cell(r.label, lw, near, FONT.helvB), b = cell(r.title, tw, clean(r.title) && back ? ">" : "s"), c = last && cell(String(r.page), pw, far), l = [a, b, c].filter(Boolean), top = max(...l.map((x) => x.first)), h = max(...l.map((x) => x.h + top - x.first)) + 15, at = (x) => y + 8 + top - (x?.first || 0); if (y + h > H - m && p.at.length) next();
    put(a, m, lw, at(a)); put(b, m + lw + gap, tw, at(b)); put(c, m + w - pw, pw, at(c)); p.at.push({ row: i, x: m, y, w, h }); y += h; rule(y, 0.5);
  } return pages;
}

/* ---------- Files ---------- */
/** Looks at a file once: pages, the size of page 1, a digital signature. What is kept is only its place on the disk. */
async function look(r, f) {
  if (f.pdf) {
    let doc; try { doc = await openLib(f.bytes); r.pages = doc.getPageCount(); const p = doc.getPage(0), P = L.pdf, s = visualSize(p); r.W = s.w; r.H = s.h; r.unit = p.node.get(P.PDFName.of("UserUnit"))?.asNumber?.() || 1; r.signed = doc.context.enumerateIndirectObjects().some(([, x]) => x instanceof P.PDFDict && x.has(P.PDFName.of("ByteRange"))); } catch (e) { console.warn(e); throw new UserError(`“${f.name}” is damaged and could not be opened. The Repair tool may be able to recover it.`); }
    if (!(r.pages > 0) || !(r.W > 0 && r.H > 0)) throw new UserError(`“${f.name}” has no pages.`); r.pdf = true; r.blob = f.wasLocked ? new Blob([f.bytes]) : r.file; r.wasLocked = f.wasLocked;
  } else { if (!f.bytes.length) throw new UserError(`“${f.name}” is empty. Save or download it again, then add it.`); try { await loadImage(new Blob([f.bytes], { type: f.type })); } catch { throw new UserError(`This browser cannot read “${f.name}”. Save it as JPG or PDF and add it again.`); } r.pages = 1; r.blob = r.file; }
  r.state = "ok";
}
const read = async (r) => { try { return new Uint8Array(await r.blob.arrayBuffer()); } catch { throw new UserError(`“${r.name}” could not be read. If it was moved or changed, add it again.`); } };
/** The file as an open document. A picture is put on a page, the right way up. */
async function docOf(r, [W, H]) {
  const b = await read(r); if (r.pdf) { const d = await openLib(b); if (d.getPageCount() !== r.pages) throw new UserError(`“${r.name}” was changed. Remove it and add it again.`); return d; }
  const P = await L.lib(), d = await P.PDFDocument.create({ updateMetadata: false }), im = await embedPic(d, b), t = jpegTurn(b), flip = t >= 5, w0 = flip ? im.height : im.width, h0 = flip ? im.width : im.height, z = min((W - 72) / w0, (H - 100) / h0, 1), w = w0 * z, h = h0 * z, p = d.addPage([W, H]);
  p.pushOperators(P.pushGraphicsState(), P.concatTransformationMatrix(...turnMatrix(t, (W - w) / 2, H - 60 - h < 20 ? (H - h) / 2 : H - 60 - h, w, h)), P.drawObject(p.node.newXObject("Im", im.ref)), P.popGraphicsState()); await d.flush(); return d;
}
/** Bookmarks of a file, moved to where its pages are now. */
const shift = (list, by) => list.flatMap((b) => { const kids = shift(b.kids, by); return b.page < 0 ? kids : [{ ...b, page: b.page + by, act: null, open: false, kids }]; });

/* ---------- The page ---------- */
const kept = () => { const o = { word: "Exhibit", own: "", count: "A", size: "like" }; try { const v = JSON.parse(localStorage.getItem(KEY)) || {}; if (WORDS[v.word] || v.word === "own") o.word = v.word; if (typeof v.own === "string") o.own = v.own.slice(0, 60); if (/^[A1I]$/.test(v.count)) o.count = v.count; if (/^(like|a4|letter)$/.test(v.size)) o.size = v.size; } catch { /* nothing kept, or blocked */ } return o; };

function mount(root) {
  const o = { ...kept(), start: "", matter: "", by: "", list: false, corner: false, mode: "one", look: "large", follow: false, heading: "", byWord: "Put in by", onePage: "1 page follows", morePages: "pages follow", pageWord: "Page" };
  let rows = [], cur = null, ready = false, working = false, opening = 0, raf, drag = null, okBad = "";
  const m = meter({ stop: true }), res = el("div.plate.out", { hidden: true }), wordNow = () => (o.word === "own" ? clean(o.own) : o.word), paper = () => SIZES[(o.size === "like" ? paperHere() : o.size) === "letter" ? "Letter" : "A4"], good = () => rows.filter((r) => r.state !== "bad"), withFiles = () => rows.some((r) => r.file && r.state !== "bad"), mode = () => (withFiles() ? o.mode : "sheets");
  const isApart = (r) => r.signed && r.apart && mode() !== "sheets", sizeOf = (r) => (o.size === "like" && r?.W ? [r.W, r.H] : paper()), full = (r) => clean(`${wordNow()} ${r.label}`), heading = () => clean(o.heading) || WORDS[o.word] || (wordNow() ? wordNow() : "List");
  const facts = (r) => ({ label: full(r), title: clean(r.title), matter: clean(o.matter), by: clean(o.by) && clean(`${o.byWord} ${o.by}`), pages: o.follow && r.pages ? (r.pages === 1 ? o.onePage : `${num(r.pages)} ${o.morePages}`) : "", plain: o.look === "plain" });

  /* 1. Files and titles */
  const dz = dropzone({ accept: ".pdf,image/*", multi: true, raw: true, onfiles: (l) => take(l) }); dz.others = () => rows.filter((r) => r.file).map((r) => r.file);
  const ol = el("ol.xc-list", { "aria-label": "Exhibits, in order" }), typed = el("textarea", { rows: "4", id: "xc-typed", oninput: () => changed() }), addB = button("Add these titles", () => { const n = addTyped(); if (n) { toast(`${many(n, "title")} added.`); rows[rows.length - n].i.focus(); } else typed.focus(); }), typedBox = el("details.plus", {}, el("summary", {}, "No files? Type or paste titles"), el("label.xc-lab", { for: "xc-typed" }, "Titles, one on each line", el("small", {}, "Each line gets a cover sheet. Print them and put them between the papers.")), typed, el("p.acts", {}, addB));
  const s1 = el("section.step", {}, el("h2", {}, "1. Your files"), dz.box, ol, typedBox);
  function fill(r, t) { const n = named(t, wordNow()); if (n) { r.keep = n.keep.toUpperCase(); r.title = n.title; } else r.title = t; }
  function addTyped() { const l = typed.value.split(/\r?\n/).map((x) => clean(x).slice(0, 600)).filter(Boolean); typed.value = ""; for (const t of l) { const r = { id: uid(), state: "ok" }; fill(r, t); rows.push(r); } if (l.length) { cur = rows[rows.length - l.length]; draw(); } return l.length; }
  async function take(list) {
    const fresh = list.map((x) => { const r = { id: uid(), file: x.file, name: x.name, state: "wait" }; fill(r, tidy(stem(x.name))); return r; }); rows.push(...fresh); cur ||= fresh[0]; opening++; draw(); const locked = [];
    for (const r of fresh) { if (!rows.includes(r)) continue; try { await look(r, await intake(r.file)); } catch (e) { bad(r, e); if (e.kind === "locked") locked.push(r); } upd(); show(); await new Promise((f) => setTimeout(f)); }
    await unlock(locked); opening--; if (cur && cur.state === "bad") cur = good()[0] || cur; changed();
  }
  function bad(r, e) { r.state = "bad"; r.lock = e.kind === "locked" && e.locked; r.why = r.lock ? `“${r.name}” is locked.` : errorText(e); }
  /** One password is tried on all that are locked. */
  async function unlock(l) {
    for (let no = false; (l = l.filter((r) => r.lock && rows.includes(r))).length; ) {
      const pw = await askPassword(l[0].name, no); if (pw == null) return; no = true;
      for (const r of l) try { if (await tryKey(r.lock, pw)) { const f = r.lock; r.lock = null; await look(r, f); if (r === l[0]) no = false; } } catch (e) { r.lock = null; bad(r, e); if (r === l[0]) no = false; } upd();
    }
  }
  /** Labels: a kept one stays, the others count on and step over it. */
  function count() {
    const how = o.count, fixed = new Set(good().filter((r) => r.keep != null).map((r) => clean(r.keep).toUpperCase())), used = new Map(); let n = countOf(o.start, how) || 1;
    for (const r of rows) { if (r.state === "bad") { r.label = ""; continue; } if (r.keep != null) r.label = clean(r.keep); else { while (fixed.has(label(n, how))) n++; r.label = label(n++, how); } const k = r.label.toUpperCase(); used.set(k, (used.get(k) || 0) + 1); }
    for (const r of rows) r.times = r.state === "bad" ? 0 : used.get(r.label.toUpperCase());
  }
  const swap = (r, d) => { const i = rows.indexOf(r), j = i + d; if (j < 0 || j >= rows.length) return; rows.splice(i, 1); rows.splice(j, 0, r); cur = r; draw(); };
  function make(r) {
    const go = (d) => button(d < 0 ? "↑" : "↓", () => { swap(r, d); const b = d < 0 ? r.up : r.down; (b.disabled ? (d < 0 ? r.down : r.up) : b).focus(); r.li.scrollIntoView({ block: "nearest" }); }, "", {});
    r.i = el("input.xc-title", { type: "text", dir: "auto", value: r.title, maxLength: 600, enterkeyhint: "next", autocomplete: "off", oninput: () => { r.title = r.i.value; changed(); }, onkeydown: (e) => { if (e.key !== "Enter" || e.isComposing) return; e.preventDefault(); const n = rows[rows.indexOf(r) + 1]; if (n) { n.i.focus(); n.i.select(); } else r.i.blur(); } });
    r.up = go(-1); r.down = go(1); for (const b of [r.up, r.down]) b.className = "ib"; r.x = el("button.ib", { type: "button", onclick: () => remove(r) }, "×");
    r.big = el("b.xc-name", { dir: "auto" }); r.sub = el("span.xc-sub"); r.file && r.sub.append(el("bdi", {}, r.name)); r.info = el("span"); r.sub.append(r.info);
    r.ki = el("input", { type: "text", maxLength: 20, autocomplete: "off", dir: "auto", oninput: () => { r.keep = r.ki.value; changed(); } }); r.kc = el("input", { type: "checkbox", onchange: () => { r.keep = r.kc.checked ? r.label : null; r.ki.value = r.keep || ""; changed(); if (r.kc.checked) r.ki.focus(); } }); r.kb = el("label.xc-as", {}, el("span"), r.ki); r.kl = el("label.xc-keep", {}, r.kc, "Keep this label");
    r.twice = el("p.xc-warn", { role: "status" }); r.ac = el("input", { type: "checkbox", onchange: () => { r.apart = r.ac.checked; changed(); } }); r.sigT = el("p"); r.sig = el("div.xc-sig", {}, r.sigT, el("label.xc-keep", {}, r.ac, "Keep that one apart"), el("p.small", {}, "Its cover sheet is made as usual. The file itself is saved beside it, not changed."));
    r.no = el("p.bad", { role: "alert" }); r.pw = button("Enter the password", async () => { opening++; changed(); await unlock([r]); opening--; changed(); });
    r.grip = el("span.xc-grip", { draggable: "true", "aria-hidden": "true", title: "Drag to move" }, "⠿"); r.grip.ondragstart = (e) => { drag = r; e.dataTransfer.effectAllowed = "move"; e.dataTransfer.setData("text/x-i", r.id); e.dataTransfer.setDragImage(r.li, 20, 20); r.li.classList.add("go"); }; r.grip.ondragend = () => { drag = null; for (const x of rows) x.li.classList.remove("go", "over"); };
    r.see = el("button.lnk.xc-see", { type: "button", onclick: () => { cur = r; upd(); show(); jump(side, back); } }, "See its sheet");
    r.li = el("li", { onfocusin: () => { if (cur !== r) { cur = r; upd(); show(); } } }, el("div.xc-top", {}, r.grip, r.big, r.sub), r.i, el("div.xc-acts", {}, r.kl, r.kb, r.see, el("span.xc-btns", {}, r.up, r.down, r.x)), r.twice, r.sig, r.no, r.pw);
    r.li.ondragover = (e) => { if (!drag) return; e.preventDefault(); for (const x of rows) x.li.classList.toggle("over", x === r && x !== drag); }; r.li.ondrop = (e) => { if (!drag) return; e.preventDefault(); e.stopPropagation(); swap(drag, rows.indexOf(r) - rows.indexOf(drag)); };
  }
  function remove(r) {
    const i = rows.indexOf(r), was = cur; rows.splice(i, 1); if (cur === r) cur = rows[min(i, rows.length - 1)] || null; draw(); (rows[min(i, rows.length - 1)]?.x || dz.box.querySelector("button")).focus({ preventScroll: true });
    toast(`${r.label ? full(r) : r.name} removed.`, { label: "Undo", run: () => { rows.splice(min(i, rows.length), 0, r); cur = was; draw(); r.i.focus(); } });
  }
  function draw() { for (const r of rows) if (!r.li) make(r); ol.replaceChildren(...rows.map((r) => r.li)); ol.hidden = !rows.length; changed(); }
  /** Puts what is known now in every row, without touching the field that is being typed in. */
  function upd() {
    count(); const s0 = shown(); back.hidden = !s0; back.textContent = s0 ? `Back to ${full(s0) || "its row"} in the list` : ""; rows.forEach((r, i) => {
      const no = r.state === "bad", nm = no ? "Not added" : full(r) || "No label"; r.big.textContent = nm; r.li.classList.toggle("on", r === cur && rows.length > 1); r.li.classList.toggle("no", no); r.info.hidden = no; r.info.textContent = r.state === "wait" ? "opening…" : no ? "" : r.file ? many(r.pages, "page") + (r.wasLocked ? ", opened with its password" : "") : "no file, only a sheet";
      r.i.hidden = no; if (document.activeElement !== r.i && r.i.value !== r.title) r.i.value = r.title; r.i.setAttribute("aria-label", `Title of ${nm}`); r.up.setAttribute("aria-label", `Move ${nm} up`); r.down.setAttribute("aria-label", `Move ${nm} down`); r.x.setAttribute("aria-label", `Remove ${no ? r.name : nm}`); r.up.disabled = !i; r.down.disabled = i === rows.length - 1; r.up.parentNode.hidden = false;
      r.kl.hidden = no; r.kc.checked = r.keep != null; r.kb.hidden = no || r.keep == null; r.kb.firstChild.textContent = wordNow() || "Label"; if (document.activeElement !== r.ki) r.ki.value = r.keep ?? "";
      const tw = r.times > 1 ? `${nm} is used ${r.times === 2 ? "twice" : `${r.times} times`}` : r.keep != null && !clean(r.keep) && !no ? "Type the label, or take the tick away" : ""; r.twice.hidden = !tw; if (r.twice.textContent !== tw) r.twice.textContent = tw;
      r.sig.hidden = !r.signed || no || mode() === "sheets"; r.sigT.textContent = `Putting a sheet in front ends the digital signature in ${nm}.`; r.ac.checked = !!r.apart; r.see.hidden = r !== s0; r.no.hidden = !no; if (r.no.textContent !== (r.why || "")) r.no.textContent = no ? r.why : ""; r.pw.hidden = !r.lock || !no;
    });
  }

  /* 2. The word */
  const keepNow = () => { try { localStorage.setItem(KEY, JSON.stringify({ word: o.word, own: clean(o.own), count: o.count, size: o.size })); } catch { /* blocked */ } };
  const hold = (keys) => (v, k) => { if (k === "count" && o.start && countOf(o.start, o.count)) { const n = countOf(o.start, o.count); o.count = v.count; f2.val.start = label(n, v.count); f2.set("start", f2.val.start); } for (const x of keys) o[x] = v[x]; if (keys.includes("word") || keys.includes("size")) keepNow(); changed(); };
  const f2 = fields([{ id: "word", label: "The word", type: "select", def: o.word, options: [...Object.keys(WORDS).map((w) => [w, w]), ["own", "My own word"]] }, { id: "own", label: "Your word", hint: "In any language, such as Anlage, Pièce or ملحق", type: "text", def: o.own, show: (v) => v.word === "own" }, { id: "count", label: "The count", type: "select", def: o.count, options: [["A", "A, B, C"], ["1", "1, 2, 3"], ["I", "I, II, III"]] }, { id: "start", label: "Start at", type: "text", placeholder: "A" }], (...a) => hold(["word", "own", "count", "start"])(...a));
  const startI = f2.box.querySelectorAll("input")[1], startNo = el("p.bad", { role: "alert", hidden: true }); startI.maxLength = 6; f2.box.querySelectorAll("input")[0].maxLength = 60; f2.box.querySelectorAll("input")[0].dir = "auto"; const wordNo = el("p.xc-warn.xc-noword", { role: "status", hidden: true }), NOWORD = "No word yet. The sheets will show only the letter or number."; f2.box.querySelectorAll(".fld")[1].after(wordNo); const s2 = el("section.step", {}, el("h2", {}, "2. The word"), f2.box, startNo);

  /* 3. The picture */
  const back = el("button.lnk.xc-back", { type: "button", onclick: () => { const r = shown(); if (r) jump(r.li, r.see); } }), c = el("canvas", { role: "img" }), stage = el("div.ct-paper.xc-paper", {}, c), cap = el("p.xc-cap", { role: "status" }), prev = el("button.ib", { type: "button", "aria-label": "Sheet before", onclick: () => step(-1) }, "‹"), next = el("button.ib", { type: "button", "aria-label": "Next sheet", onclick: () => step(1) }, "›"), odd = el("p.note", { hidden: true }, "This device has no letters for some of your words, so they would print as empty boxes. Try another phone or computer."), side = el("section.step.ct-side", {}, el("h2", {}, "3. The cover sheet"), el("div.xc-nav", {}, prev, cap, next), back, stage, odd);
  const jump = (to, focus) => { focus.focus({ preventScroll: true }); to.scrollIntoView({ block: to === side ? "start" : "center", behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" }); };
  function step(d) { const g = good(), i = g.indexOf(cur); cur = g[min(g.length - 1, max(0, i + d))] || cur; upd(); show(); if (d < 0 ? prev.disabled : next.disabled) (d < 0 ? next : prev).focus(); }
  const shown = () => { const g = good(); return g.includes(cur) ? cur : g[0]; };
  /** The first line that was typed, before it is a row. */
  const firstTyped = () => { const t = typed.value.split("\n").map(clean).find(Boolean); if (!t) return null; const r = { state: "ok" }; fill(r, t); r.label = r.keep || label(countOf(o.start, o.count) || 1, o.count); return r; };
  function show() {
    const g = good(), r = shown() || firstTyped(), n = g.indexOf(r); prev.hidden = next.hidden = g.length < 2; prev.disabled = n < 1; next.disabled = n >= g.length - 1; const say = r ? `${full(r)}${g.length > 1 ? `, sheet ${num(n + 1)} of ${num(g.length)}` : ""}` : "A sample. Add files or titles."; if (cap.textContent !== say) cap.textContent = say; if (!ready) return;
    const [W, H] = sizeOf(r), s = r ? facts(r) : { ...facts({ label: label(countOf(o.start, o.count) || 1, o.count), title: "Title of your first paper" }), pale: true }, w = min(stage.clientWidth - 24, ((innerWidth >= 900 ? max(340, innerHeight - 300) : 440) * W) / H, 520); if (!(w > 0)) return;
    const q = (min(3, max(1.5, devicePixelRatio || 1)) * w) / W; c.width = round(W * q); c.height = round(H * q); c.style.width = w + "px"; const x = c.getContext("2d"); x.setTransform(1, 0, 0, 1, 0, 0); x.fillStyle = "#fff"; x.fillRect(0, 0, c.width, c.height); paint(x, sheet(s, W, H), {}, q);
    c.setAttribute("aria-label", `Cover sheet: ${[s.label, s.title, s.matter, s.by, s.pages].filter(Boolean).join(", ")}`); odd.hidden = !lacks(words()).length;
  }
  const words = () => [wordNow(), o.matter, o.by, o.byWord, o.onePage, o.morePages, o.pageWord, o.heading, ...rows.map((r) => r.title + (r.keep || ""))].join(" ");
  let w0 = 0; new ResizeObserver(() => { if (Math.abs(stage.clientWidth - w0) > 2) { w0 = stage.clientWidth; show(); } }).observe(stage);

  /* 4. What you get */
  const get = choice("What you get", [["one", "One PDF"], ["each", "One PDF for each exhibit"], ["sheets", "Only the cover sheets"]], o.mode, (v) => { o.mode = v; changed(); }), getSay = el("p.small");
  const f4 = fields([{ id: "matter", label: "Case or matter name", hint: "Under the thin line. Leave it empty to print nothing.", type: "text" }, { id: "by", label: "Put in by", type: "text" }, { id: "list", label: "Add a list of exhibits in front", type: "check" }, { id: "corner", label: "Add the label to the corner of each page", type: "check" }], hold(["matter", "by", "list", "corner"])); f4.box.querySelectorAll("input[type=text]").forEach((i) => { i.maxLength = 200; i.dir = "auto"; }); const cornerRow = f4.box.querySelectorAll(".fld")[3];
  const f5 = fields([{ id: "size", label: "Size of the sheets", type: "select", def: o.size, options: [["like", "Like each file"], ["a4", "All A4"], ["letter", "All Letter"]] }, { id: "look", label: "Letters", type: "select", options: [["large", "Large"], ["plain", "Plain"]] }, { id: "follow", label: "Say how many pages follow", type: "check" }, { type: "head", label: "Printed words, for another language" }, { id: "heading", label: "Heading of the list", type: "text", placeholder: "List of exhibits" }, { id: "byWord", label: "Before the name", type: "text", def: o.byWord }, { id: "onePage", label: "For one page", type: "text", def: o.onePage }, { id: "morePages", label: "After the number of pages", type: "text", def: o.morePages }, { id: "pageWord", label: "Over the page numbers", type: "text", def: o.pageWord }], hold(["size", "look", "follow", "heading", "byWord", "onePage", "morePages", "pageWord"])); f5.box.querySelectorAll("input[type=text]").forEach((i) => { i.maxLength = 60; i.dir = "auto"; }); const headI = f5.box.querySelector("input[type=text]");
  const s4 = el("section.step.ct-words", {}, el("h2", {}, "4. What you get"), get.box, getSay, f4.box, el("details.plus", {}, el("summary", {}, "More ways to adjust"), f5.box), el("p.note", {}, "Courts and offices have own rules for exhibits. Check yours."));
  const go = el("button.btn", { type: "button", disabled: true, onclick: () => run() }, "Make the cover sheets"), warn = el("p.xc-run", { role: "status", hidden: true }), plate = el("div.plate.work.ct-work.xc", {}, el("div.ct-two", {}, el("div.ct-a", {}, s1, s2), side, s4), el("section.step.run", {}, warn, el("p.acts", {}, go), m.box)); root.append(plate, res);

  function changed() {
    if (!res.hidden) { res.hidden = true; res.replaceChildren(); } if (!m.box.hidden && !working) m.done(); upd(); const g = good(), n = g.length + typed.value.split("\n").filter((x) => clean(x)).length, md = mode(), any = withFiles(), dead = g.filter((r) => r.signed && !r.apart);
    go.disabled = !ready || working || opening > 0 || !n; go.textContent = opening ? "Opening the files…" : n === 1 ? "Make 1 cover sheet" : n ? `Make ${num(n)} cover sheets` : "Make the cover sheets"; busy(rows.length || clean(typed.value));
    get.box.hidden = !any; cornerRow.hidden = md === "sheets"; getSay.textContent = !any ? "You get one PDF with only the cover sheets. Add files in step 1 to have the sheets put in front of them." : md === "one" ? "All files in this order, each behind its sheet, with a bookmark for each." : md === "each" ? "A ZIP with one PDF for each, the sheet as its first page." : "For printing, to put between the papers. Your files are not in it.";
    const st = clean(o.start), no = st && !countOf(st, o.count); startNo.hidden = !no; startNo.textContent = no ? `“${st}” does not fit this count, so it starts at ${label(1, o.count)}.` : ""; startI.placeholder = label(1, o.count); headI.placeholder = WORDS[o.word] || wordNow() || "List";
    const none = o.word === "own" && !wordNow(); wordNo.hidden = !none; if (wordNo.textContent !== (none ? NOWORD : "")) wordNo.textContent = none ? NOWORD : "";
    const t = [none && n ? `${NOWORD} Type it in step 2.` : "", md !== "sheets" && dead.length ? `This ends the digital signature in ${dead.length > 3 ? many(dead.length, "file") : dead.map(full).join(", ")}.` : ""].filter(Boolean).join(" "); warn.hidden = !t; if (warn.textContent !== t) warn.textContent = t;
    cancelAnimationFrame(raf); raf = requestAnimationFrame(async () => { if (ready && HINDI.test(words())) await needHindi(false).catch(() => {}); show(); });
  }

  /* ---------- Making it ---------- */
  /** Cover sheets for these rows as pages of dst, in order. Sheets of one size are drawn together. */
  async function coversInto(dst, list) {
    const by = new Map(), res = new Map(); for (const r of list) { const s = sizeOf(r), k = s.map(round).join(); if (!by.has(k)) by.set(k, { s, l: [] }); by.get(k).l.push(r); }
    for (const { s: [W, H], l } of by.values()) { const src = await openLib(await makePdf({}, { W, H, fixed: [], each: (r) => sheet(facts(r), W, H), title: " " }, l, new Map())), ps = await dst.copyPages(src, src.getPageIndices()); ps.forEach((p, i) => { if (o.size === "like" && l[i].unit > 1) p.node.set(L.pdf.PDFName.of("UserUnit"), L.pdf.PDFNumber.of(l[i].unit)); res.set(l[i], p); }); }
    return res;
  }
  const newDoc = async () => (await L.lib()).PDFDocument.create({ updateMetadata: false });
  /** The list as pages of dst. page: row -> what stands in the last column. links: row -> page to jump to. */
  async function listInto(dst, list, page, last) {
    const [a, b] = sizeOf(list[0]), std = Object.values(SIZES).slice(0, 2).some(([w, h]) => Math.abs(w - a) < 3 && Math.abs(h - b) < 3), [W, H] = std ? [a, b] : paper(), pl = listPages(list.map((r) => ({ label: full(r), title: clean(r.title), page: last ? page(r) : "" })), { heading: heading(), matter: clean(o.matter), by: facts(list[0]).by, word: wordNow() || " ", last }, W, H);
    const src = await openLib(await makePdf({}, { W, H, fixed: [], each: (p) => p.items, title: " " }, pl, new Map())), ps = await dst.copyPages(src, src.getPageIndices()); return ps.map((p, i) => ({ p, at: pl[i].at, H }));
  }
  async function corners(d, r, from) {
    const st = await stamper(d), t = turned(full(r)), look = { size: 10, bold: true, color: INK }, w = await measure(d, t, look), { rgb } = await L.lib(), ps = d.getPages().slice(from, from + r.pages);
    for (const p of ps) await onPage(p, async ({ w: W, h: H }) => { const x = max(6, W - w - 24), y = H - 22; p.drawRectangle({ x: x - 5, y: y - 4, width: w + 10, height: 17, color: rgb(1, 1, 1), opacity: 0.85 }); await st.line(p, t, look, x, y); });
  }
  const mark = (r) => [full(r), clean(r.title)].filter(Boolean).join(": "), fileName = (r, i, n, more = "") => `${String(i + 1).padStart(max(2, String(n).length), "0")} ${safe([full(r), clean(r.title)].filter(Boolean).join(" - ") + more, "sheet")}.pdf`;
  async function run() {
    if (working || opening) return; addTyped(); upd(); const list = good(), out0 = rows.filter((r) => r.state === "bad"), md = mode(); if (!list.length) return;
    const dup = list.find((r) => r.times > 1), blank = list.find((r) => !r.label); if (blank) { blank.ki.focus(); return toast("Type a label first, or take the tick away."); }
    if (dup) { const a = await dialog(`${full(dup)} is used ${dup.times === 2 ? "twice" : `${dup.times} times`}`, el("p", {}, "Two papers with one label are easy to mix up."), [{ label: "Change it", value: () => "fix" }, { label: "Make them anyway", ghost: true, value: () => "go" }]); if (a !== "go") { if (a) { const r = list.find((x) => x.times > 1 && x.keep != null) || dup; r.li.scrollIntoView({ block: "center" }); (r.keep != null ? r.ki : r.kc).focus({ preventScroll: true }); } return; } }
    const gone = out0.map((r) => r.id).join(); if (out0.length && okBad !== gone) { const a = await dialog(`${many(out0.length, "file")} could not be opened`, el("div", {}, el("ul", {}, out0.slice(0, 12).map((r) => el("li", {}, el("bdi", {}, r.name)))), out0.length > 12 && el("p", {}, `and ${num(out0.length - 12)} more`), el("p", {}, `${out0.length === 1 ? "It gets" : "They get"} no cover sheet and no label. Go on with the others?`)), [{ label: "Go back", value: () => null }, { label: "Go on with the others", ghost: true, value: () => "go" }]); if (a !== "go") return; okBad = gone; }
    working = true; plate.querySelector(".ct-two").inert = true; go.disabled = true; let at = null, made, e0, pagesAll = 0, listed = 0;
    try {
      m.set(0.03, "Drawing the cover sheets"); await start(); if (HINDI.test(words())) await needHindi(false).catch(() => {}); await tick(); const outs = [], N = list.length, ends = list.some((x) => x.keep != null) ? "" : ` ${list[0].label}${N > 1 ? "-" + list.at(-1).label : ""}`, name = safe([clean(o.matter), wordNow() ? wordNow() + ends : "cover sheets"].filter(Boolean).join(" - "), "sheets");
      if (md === "each") {
        if (o.list) { const d = await newDoc(); for (const { p } of await listInto(d, list, () => "", "")) d.addPage(p); d.setTitle(heading()); outs.push(out(`${"0".repeat(max(2, String(N).length))} ${safe(heading(), "list")}.pdf`, await saveBare(d))); }
        for (const [i, r] of list.entries()) {
          at = r; m.set(0.05 + (0.9 * i) / N, `${full(r)}, ${num(i + 1)} of ${num(N)}`); await tick(); const cd = await newDoc(); cd.addPage((await coversInto(cd, [r])).get(r));
          if (!r.file || isApart(r)) { cd.setTitle(mark(r)); outs.push(out(fileName(r, i, N, r.file ? " - cover sheet" : ""), await saveBare(cd), r.file && { of: [r.file] })); if (r.file) outs.push(original(r, i, N)); continue; }
          const src = r.pdf ? await read(r) : await saveBare(await docOf(r, paper())), d = await openLib(await join(src, await saveBare(cd), false)); if (d.getPageCount() !== r.pages + 1) throw new UserError(`“${r.name}” was changed. Remove it and add it again.`); d.getInfoDict().delete(L.pdf.PDFName.of("Producer")); if (o.corner) await corners(d, r, 1); if (!d.getTitle()) d.setTitle(mark(r)); outs.push(out(fileName(r, i, N), await saveBare(d), { of: [r.file], seen: seen([{ p: 0 }]) }));
        }
      } else {
        const d = await newDoc(), tree = [], covers = await coversInto(d, list), inside = (r) => (md === "one" && r.file && !isApart(r) ? r.pages : 0), where = new Map(); let ls = [];
        if (o.list) { const place = (n) => { for (const r of list) { where.set(r, n + 1); n += 1 + inside(r); } }; place(1); const col = md === "one" ? o.pageWord || "#" : ""; ls = await listInto(d, list, () => "", col); place(ls.length); ls = await listInto(d, list, (r) => num(where.get(r)), col); for (const { p } of ls) d.addPage(p); tree.push({ title: heading(), page: 0, kids: [] }); } listed = ls.length;
        for (const [i, r] of list.entries()) {
          at = r; m.set(0.08 + (0.8 * i) / N, `${full(r)}, ${num(i + 1)} of ${num(N)}`); await tick(); d.addPage(covers.get(r)); const n = d.getPageCount(), b = { title: mark(r), page: n - 1, open: false, kids: [] }; tree.push(b); if (where.has(r) && where.get(r) !== n) throw new Error("The page numbers do not agree."); where.set(r, n); if (!inside(r)) { if (isApart(r)) outs.push(original(r, i, N)); continue; }
          const src = await docOf(r, paper()); for (const p of await carry(d, src, src.getPageIndices())) d.addPage(p); try { b.kids = shift(readOutline(src), n); } catch { /* damaged bookmarks stay behind */ } if (o.corner) await corners(d, r, n);
        }
        at = null; m.set(0.92, "Saving"); await tick(); const P = L.pdf, NM = P.PDFName.of; for (const { p, at: spots, H } of ls) p.node.set(NM("Annots"), d.context.obj(spots.map((s) => d.context.register(d.context.obj({ Type: "Annot", Subtype: "Link", Border: [0, 0, 0], Rect: [s.x, H - s.y - s.h, s.x + s.w, H - s.y], Dest: [covers.get(list[s.row]).ref, NM("Fit")] })))));
        writeOutline(d, tree); d.setTitle([clean(o.matter), heading()].filter(Boolean).join(" - ")); pagesAll = d.getPageCount(); outs.unshift(out(`${name}.pdf`, await saveBare(d), { of: list.filter((r) => r.file && inside(r)).map((r) => r.file), seen: seen([...ls.map((_, i) => ({ p: i })), ...list.map((r) => ({ p: where.get(r) - 1 }))]) }));
      }
      made = { outs, name }; m.done();
    } catch (e) { e0 = e; }
    working = false; plate.querySelector(".ct-two").inert = false; go.disabled = false;
    if (e0) { console.warn(e0); if (at && e0.name !== "Stopped" && !(e0 instanceof UserError)) e0 = new UserError(`${full(at)} could not be put in${at.name ? `: “${at.name}”` : ""}. Take it off the list and make the others, or save that file again as a PDF first.`); m.fail(e0, false); return go.focus(); }
    const N = list.length, apart = list.filter(isApart), dead = md === "sheets" ? [] : list.filter((r) => r.signed && !r.apart), shut = md === "sheets" ? [] : list.filter((r) => r.wasLocked && !isApart(r));
    const note = [md === "each" ? `${many(N, "exhibit")}, each with its cover sheet as page 1${o.list ? ", and the list in a file of its own" : ""}.` : md === "one" ? `${many(N, "exhibit")} on ${many(pagesAll, "page")}${listed ? `. The list comes first, and its page numbers count every page in this file` : ""}.` : `${many(N, "cover sheet")}${listed ? " and the list" : ""}.`, "Your own files are not changed."].join(" ");
    const more = [apart.length && `Saved beside it, as ${apart.length === 1 ? "it was" : "they were"}: ${apart.map(full).join(", ")}.`, dead.length && `The digital signature is no longer valid in this copy of ${dead.map(full).join(", ")}.`, shut.length && `Opened with a password, and the new copy opens without one: ${shut.map(full).join(", ")}.`, out0.length && `Not in it, because ${out0.length === 1 ? "it" : "they"} could not be opened: ${out0.map((r) => `“${r.name}”`).join(", ")}.`].filter(Boolean);
    results(res, made.outs, { note, zip: made.name, did: "Put cover sheets in front", html: el("div", {}, more.map((t) => el("p.note", {}, t)), el("p.note", {}, "Courts and offices have own rules for exhibits. Check yours.")) }); res.scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" }); const h = res.querySelector(".verdict"); if (h) { h.tabIndex = -1; h.focus({ preventScroll: true }); }
  }
  const original = (r, i, n) => out(fileName(r, i, n, " - original"), r.file, { note: "not changed" });

  draw(); start().then(() => { ready = true; changed(); root.dataset.covers = "1"; }).catch((e) => { console.error(e); m.fail(new UserError("The letter shapes did not load. Check your connection and reload the page."), false); });
  return { take: dz.take };
}
export default { "exhibit-covers": { mount } };
