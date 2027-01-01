// Doubtful words marked: after a scan is read, shows each word the reader was not sure of beside its picture and lets the person correct it.
// A corrected word goes into the invisible text of the PDF, in the box of the old word, and into the text file. Nothing else in either is touched.
import { el, openJs, turned, render, savePdf, plural, uid, unspace } from "./core.js";
import { toast } from "./ui.js";
import { unsure, letters } from "./words.js";

export const clamp = (v, a, b) => Math.min(b, Math.max(a, v)); const FEW = 30, MANY = 100, bare = (s) => s.replace(/^[("'[₹]+|[)\]"',;:!?।|]+$/g, "");
export const button = (label, fn, cls = ".ghost", at = {}) => el("button.btn" + cls, { type: "button", onclick: fn, ...at }, label);

/* ---------- Pictures of a place, shared with numcheck.js ---------- */
/** The mark around the place that is looked at: yellow on dark blue. */
export function ring(g, x, y, w, h, r) { for (const [c, l] of [["#0D1B5E", 6], ["#FFD23F", 3]]) { g.strokeStyle = c; g.lineWidth = l * r; g.strokeRect(x, y, w, h); } }
/** Draws the part of page picture c around at: [x0, y0, x1, y1] in line, large, with a ring. r: dots for each pixel. */
export function closeUp(line, c, at, r) {
  const W = line.parentNode.clientWidth, [x0, y0, x1, y1] = at, lh = Math.max(y1 - y0, 8), k = Math.min(clamp(W / c.width, 38 / lh, 38 / lh), (W * 0.86) / (x1 - x0)), H = clamp(lh * k * 2.9, 84, 130);
  line.width = W * r; line.height = H * r; line.style.height = H + "px"; const g = line.getContext("2d"), cx = c.width * k <= W ? c.width / 2 : clamp((x0 + x1) / 2, W / 2 / k, c.width - W / 2 / k), cy = (y0 + y1) / 2;
  g.fillStyle = "#fff"; g.fillRect(0, 0, line.width, line.height); g.setTransform(r * k, 0, 0, r * k, (r * W) / 2 - cx * k * r, (r * H) / 2 - cy * k * r); g.imageSmoothingQuality = "high"; g.drawImage(c, 0, 0); g.resetTransform();
  ring(g, (r * W) / 2 + (x0 - cx) * k * r - 6 * r, (r * H) / 2 + (y0 - cy) * k * r - 6 * r, (x1 - x0) * k * r + 12 * r, (y1 - y0) * k * r + 12 * r, r);
}

/* ---------- Which words to ask about ---------- */
/** A number whose own shape says that a sign was misread: 93.825 for 93,825, 1,23,45, O5/12, %1,200, or a day that does not exist. */
export function oddNumber(s) {
  s = bare(s); if ((s.match(/\d/g) || []).length < 2) return false;
  if (/^[\dOolI|SB.,/-]+$/.test(s) && /[OolI|SB]/.test(s)) return true;
  if (/^[%=*#&?~<>«»°$€£¥©®{}\\]+\d/.test(s) || /^[A-Za-z]{1,2}\d{1,3}(,\d{2,3})+/.test(s)) return true;
  const d = s.match(/^(\d{1,2})([-/.])(\d{1,2})\2(\d{4})$/); if (d) return !((+d[1] <= 31 && +d[3] <= 12) || (+d[1] <= 12 && +d[3] <= 31)) || +d[1] < 1 || +d[3] < 1;
  if (!/^[\d.,]+$/.test(s) || /^\d{1,2}(\.\d{1,2}){1,4}\.?$/.test(s)) return false;
  return !/^(\d+|\d{1,2}(,\d{2})*,\d{3}|\d{1,3}(,\d{3})+)(\.\d{1,2})?\.?$/.test(s) && !/^0\.\d+$/.test(s);
}
/** Marks words: w.num for amounts, dates and ID numbers, w.doubt for those to be checked. A lone sign or letter before an amount is often a misread ₹. Other lone signs are left alone. */
export function mark(words) {
  words.forEach((w, i) => {
    const s = w.s.trim(), next = words[i + 1], n = letters(s), money = n < 2 && !/\d/.test(s) && !w.last && !!next && /^\d[\d,]*[.,]\d+$/.test(bare(next.s)) && !/^[₹(:;\-–—+/.,|।&]+$/.test(s); w.num = money || /\d/.test(s);
    if (money || !n) w.doubt = money; else w.doubt = unsure(w) || (w.num && (w.conf < 90 || oddNumber(s)));
  }); return words;
}
const worst = (a, b) => rate(a) - rate(b), rate = (w) => w.conf - (w.num ? 25 : 0);

/* ---------- Putting changes into the files ---------- */
/** Text of one page with the changed words in it. Word k of the page is the k-th word of its text. */
export function retype(text, words) {
  const at = [...text.matchAll(/\S+/g)], edits = [];
  for (const w of words) if (w.s !== w.was) {
    let k = w.k; for (let d = 1; at[k]?.[0] !== w.was && d < at.length; d++) k = at[w.k - d]?.[0] === w.was ? w.k - d : at[w.k + d]?.[0] === w.was ? w.k + d : k;
    if (at[k]?.[0] === w.was) edits.push([at[k].index, w]);
  }
  for (const [i, w] of edits.sort((a, b) => b[0] - a[0])) { let to = i + w.was.length, from = i; if (!w.s) { if (/[ \t]/.test(text[to] || "")) to++; else if (/[ \t]/.test(text[from - 1] || "")) from--; } text = text.slice(0, from) + w.s + text.slice(to); }
  return text;
}
async function rebuild(j) {
  while (j.saved !== j.now) {
    const v = j.now; for (const p of j.pages) if (p.dirty) { p.dirty = false; p.put(p.words.filter((w) => w.s)); }
    const pdf = await savePdf(j.doc), [a, b] = j.outs; a.blob = new Blob([pdf], { type: a.blob.type });
    if (b) { const t = [...j.texts]; for (const p of j.pages) t[p.at] = retype(t[p.at], p.words); b.blob = new Blob(["\uFEFF" + unspace(t.join("\n\n"))], { type: b.blob.type }); } j.saved = v;
  }
}

/* ---------- The panel in the result ---------- */
let panel = null;
/** One panel for all files of a run. job: {file, doc, pages: [{i, words, scale, put, at}], texts, outs: [pdf, text]} -> its element */
export function check(job) {
  if (!panel || panel.box.isConnected) { panel?.close(); panel = make(); }
  panel.add(job); return panel.box;
}
function make() {
  const jobs = [], box = el("section.dw"), id = "dw-" + uid(); let all = [], todo = [], cur = null, view = null, said = "", busy = null, idle, out, left, most = Infinity, off = false, wide = null;
  const words = () => jobs.flatMap((j) => j.pages.flatMap((p) => p.words)), open = () => todo.filter((w) => !w.done), dirty = () => jobs.some((j) => j.saved !== j.now), changed = () => all.filter((w) => w.s !== w.was).length;
  const where = (w) => (jobs.length > 1 ? `${w.job.file.name}, page ${w.page.i + 1}` : `Page ${w.page.i + 1}`);

  function add(job) {
    Object.assign(job, { now: 0, saved: 0 }); jobs.push(job); for (const p of job.pages) { mark(p.words); for (const w of p.words) { w.was = w.s = w.s.trim(); w.page = p; w.job = job; } }
    all = words(); const d = all.filter((w) => w.doubt), hard = d.length > MANY, lost = all.length > 5 && d.length > all.length / 2, bad = !lost && hard && d.length > all.length * 0.3;  most = hard ? FEW : Infinity; pickFirst(d);
    box.replaceChildren(...[el("h3", { id }, d.length ? `${plural(d.length, "word")} to check` : "No word stood out as doubtful"),
      el("p.small", {}, d.length ? "The reader was not sure of these. Other words can be wrong too, so read names and figures through." : "The reader can still be wrong without knowing it. Read names and figures through."),
      lost && el("div.note", {}, el("p", {}, el("b", {}, "Most words were not read well. Is the page in another language?")), el("p", {}, "If the language is right, a sharper photo will help more than checking.")),
      bad && el("p.note", {}, "This scan is hard to read. A sharper photo will help more than checking."),
      el("p.acts", {}, lost && button("Choose the language", () => { const t = document.querySelector('#tool .work input[id^="o-l_"]'); if (!t) return; t.focus({ preventScroll: true }); t.scrollIntoView({ block: "center" }); }, ".small"), button(lost ? "Check the words anyway" : !d.length ? "Correct a word" : hard ? `Check the ${FEW} most doubtful` : "Check them now", start))].filter(Boolean)); box.setAttribute("aria-labelledby", id);
  }
  /** Numbers first, then words, each in the order of the pages. When there are many, only the most doubtful. */
  function pickFirst(d) { const place = new Map(all.map((w, i) => [w, i])); todo = (d.length > most ? [...d].sort(worst).slice(0, most) : d).sort((a, b) => b.num - a.num || place.get(a) - place.get(b)); }

  /* Checking, one word at a time */
  const pos = el("p.dw-pos", { role: "status" }), line = el("canvas", { role: "img" }), read = el("p.dw-read"), inp = el("input", { type: "text", id: id + "w", autocomplete: "off", autocapitalize: "none", autocorrect: "off", spellcheck: "false", enterkeyhint: "next", oninput: face, onkeydown: (e) => { if (e.key === "Enter" && !e.isComposing) { e.preventDefault(); use(); } } });
  const yes = button("It is right", use), next = button("Next", () => step(1)), prev = button("Back", () => step(-1)), undo = el("button.lnk", { type: "button", onclick: putBack }, ""), same = el("div.dw-same", { role: "status" });
  const card = el("div.dw-card", {}, pos, el("div.dw-line", {}, line), read, el("label", { for: inp.id }, "This word", el("small", {}, "No word in the picture? Clear the box.")), inp, el("p.acts", {}, yes, next, prev), undo), endT = el("h3", { tabindex: "-1" }), endP = el("p.small"), more = button("", () => { most += FEW; pickFirst(all.filter((w) => w.doubt)); go(open()[0]); }), end = el("div.dw-end", { hidden: true }, endT, endP, el("p.acts", {}, more));
  const list = el("div"), lists = el("details.plus", {}, el("summary", {}, "All words to check"), list), find = el("input", { type: "search", id: id + "f", autocomplete: "off", spellcheck: "false", oninput: search }), hits = el("div.wd-words"), any = el("details.plus", {}, el("summary", {}, "Correct another word"), el("label", { for: find.id }, "Find it as it was read"), find, hits);
  const page = el("canvas", { role: "img", onclick: tap }), pageT = el("b"), pb = (s, l, d) => button(s, () => turn(d), ".ghost.small", { "aria-label": l }), bk = pb("‹", "Page before", -1), fw = pb("›", "Next page", 1), side = el("details.dw-page", {}, el("summary", {}, "See the whole page"), el("div.dw-bar", {}, bk, pageT, fw), el("div.dw-sheet", {}, page), el("p.small", {}, "A yellow mark means not checked yet. Tap any word to correct it."));

  function start() {
    wide = matchMedia("(min-width:761px)"); const fit = () => { lists.open = side.open = wide.matches; }; fit(); wide.addEventListener("change", fit); side.addEventListener("toggle", () => side.open && draw());
    lists.hidden = !todo.length; if (!todo.length) { any.open = true; side.open = true; }
    box.replaceChildren(el("h3", { id, tabindex: "-1" }, todo.length ? "Check these words" : "Correct a word"), el("p.small", {}, "Compare each word with its picture. Other words can be wrong too, so read names and figures through."), el("div.dw-two", {}, el("div.dw-left", {}, card, end, same, lists, any), side)); box.classList.add("on");
    out = box.closest(".out"); left = el("p.small.dw-left", { role: "status" }); out?.querySelector(":scope > .acts")?.after(left); out?.addEventListener("click", hold, true);
    // When the keyboard of a phone comes up, the buttons stay above it.
    visualViewport?.addEventListener("resize", () => { if (off || document.activeElement !== inp) return; const v = visualViewport, low = yes.getBoundingClientRect().bottom + 12 - v.offsetTop - v.height; if (low > 0) scrollBy(0, low); });
    new ResizeObserver(() => draw()).observe(box); if (todo.length) go(todo[0]); else { card.hidden = true; show(jobs[0].pages[0]); tell(); }
    box.querySelector("h3").focus({ preventScroll: true }); box.scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" });
  }
  function go(w) {
    if (!w) return finish(); cur = w; card.hidden = false; end.hidden = true; inp.value = w.s; const n = todo.indexOf(w);
    pos.textContent = `${n < 0 ? "Another word" : `Word ${n + 1} of ${todo.length}`} · ${where(w)}`; line.setAttribute("aria-label", `Picture of the line on page ${w.page.i + 1}, with the word outlined`);
    const near = w.page.words.filter((x) => x.line === w.line); read.replaceChildren("The line as read: ", ...near.flatMap((x) => [x === w ? el("mark", {}, x.s || "(left out)") : x.doubt && !x.done && todo.includes(x) ? el("u", {}, x.s) : x.s, " "]));
    face(); show(w.page); tell();
  }
  /** The words on the buttons follow what is typed. */
  function face() { const v = clean(inp.value), was = cur.s; yes.textContent = v === was ? (cur.s ? "It is right" : "Leave it out") : v ? "Use this" : "Leave it out"; const o = open().filter((w) => w !== cur); next.hidden = !o.length; prev.hidden = todo.length < 2; undo.hidden = cur.s === cur.was; undo.textContent = `Put back “${cur.was}”`; }
  const clean = (v) => v.replace(/\s+/g, " ").trim();
  function set(w, v) { if (w.s === v) return; w.s = v; w.page.dirty = true; w.job.now++; clearTimeout(idle); if (!off) idle = setTimeout(() => save().catch(() => {}), 1200); }
  /** The left button, or Enter: what stands in the box is right. */
  function use() {
    const w = cur, v = clean(inp.value), was = w.s; set(w, v); w.done = true; same.replaceChildren();
    if (v !== was && !w.num) { const o = all.filter((x) => x !== w && x.doubt && !x.done && x.was === w.was && !x.num); if (o.length) offer(w, v, o); }
    step(1, w);
  }
  function offer(w, v, o) {
    same.replaceChildren(el("p.note", {}, `“${w.was}” is also marked in ${plural(o.length, "other place")}. `, el("button.lnk", { type: "button", onclick: () => {
      for (const x of o) { set(x, v); x.done = true; } same.replaceChildren(); go(cur && !cur.done ? cur : after(1, cur)); yes.focus({ preventScroll: true });
      toast(`${plural(o.length, "word")} changed.`, { label: "Undo", run: () => { for (const x of o) { set(x, x.was); x.done = false; } go(o[0]); } });
    } }, v ? `Change ${o.length === 1 ? "it" : `the other ${o.length}`} too?` : `Leave ${o.length === 1 ? "it" : `the other ${o.length}`} out too?`)));
  }
  function putBack() { set(cur, cur.was); cur.done = false; go(cur); inp.focus({ preventScroll: true }); }
  /** The next word that is not checked, round and round. Back goes to the one before, checked or not. */
  function after(d, from) { const n = todo.length, i = todo.indexOf(from); if (d < 0) return todo[(i < 0 ? n : i) - 1] || todo[n - 1]; for (let k = 1; k <= n; k++) { const w = todo[(Math.max(i, -1) + k) % n]; if (!w.done && w !== from) return w; } return from?.done || i < 0 ? open()[0] : from; }
  function step(d, from = cur) { const had = card.contains(document.activeElement), field = document.activeElement === inp; go(after(d, from)); if (had && !card.hidden && (field || document.activeElement === document.body)) { (field ? inp : yes).focus({ preventScroll: true }); if (field) inp.select(); } }
  function finish() {
    cur = null; card.hidden = true; end.hidden = false; const n = changed(), rest = all.filter((w) => w.doubt && !w.done).length;
    endT.textContent = todo.length ? `${plural(todo.length, "word")} checked` : "Done"; endP.textContent = `${n ? `You changed ${plural(n, "word")}.` : "Nothing was changed."} Words that were not marked can still be wrong.`; more.hidden = !rest; more.textContent = `Check ${Math.min(FEW, rest)} more`; tell(); draw(); endT.focus({ preventScroll: true });
  }
  /** The list and the line under the download button. */
  function tell() {
    const o = open().length, n = changed(), part = (name, l) => (l.length ? [el("h4", {}, name), el("div.wd-words", {}, l.map((w) => { const b = button(w.s || w.was, () => { go(w); if (!wide.matches) card.scrollIntoView({ block: "nearest" }); }, ".ghost.small" + (w.done ? ".dw-ok" : ""), { "aria-pressed": String(w === cur) }); if (w.done) b.append(el("span.vh", {}, w.s ? ", checked" : ", left out")); return b; }))] : []);
    list.replaceChildren(...part("Amounts, dates and numbers", todo.filter((w) => w.num)), ...part("Words", todo.filter((w) => !w.num)));
    if (left) left.textContent = [o && (todo.length < all.filter((w) => w.doubt).length ? `${o.toLocaleString("en-IN")} of these not checked yet. ${(all.filter((w) => w.doubt && !w.done).length - o).toLocaleString("en-IN")} more were doubtful.` : `${plural(o, "word")} not checked yet.`), n && `${plural(n, "changed word")} will be in the file you download.`].filter(Boolean).join(" ");
  }
  function search() { const v = find.value.trim().toLowerCase(), l = v ? all.filter((w) => w.s.toLowerCase().includes(v)) : []; hits.replaceChildren(...(v && !l.length ? [el("p.small", {}, "No word was read like that. Try a part of it, or tap the word on the page.")] : l.slice(0, 12).map((w) => button(`${w.s} · ${where(w)}`, () => { go(w); card.scrollIntoView({ block: "nearest" }); inp.focus({ preventScroll: true }); }, ".ghost.small"))), ...(l.length > 12 ? [el("p.small", {}, `${l.length - 12} more. Type more of the word.`)] : [])); }

  /* The pictures */
  async function show(p) {
    view = p; const j = jobs.find((x) => x.pages.includes(p)), ps = jobs.flatMap((x) => x.pages); pageT.textContent = where({ job: j, page: p }); bk.disabled = ps[0] === p; fw.disabled = ps.at(-1) === p;
    if (show.p !== p) { const pic = await picture(j, p).catch((e) => { console.warn(e); return null; }); if (view !== p) return; show.p = p; show.c = pic; } draw();
  }
  const turn = (d) => { const ps = jobs.flatMap((x) => x.pages), p = ps[ps.indexOf(view) + d]; if (p) show(p); };
  async function picture(j, p) { j.js ||= openJs(j.file.bytes); const pg = turned(await (await j.js).getPage(p.i + 1), p.by || 0), c = await render(pg, { scale: Math.min(p.scale, 2.8), max: 6e6 }); pg.cleanup(); c.k = c.scale / p.scale; return c; }
  const edge = (w) => [w.x0, w.y0, w.x1, w.y1];
  function draw() {
    const c = show.p === view ? show.c : null, r = Math.min(3, devicePixelRatio || 1); if (!c || off) return;
    if (cur && cur.page === view && !card.hidden) {
      closeUp(line, c, edge(cur).map((v) => v * c.k), r);
    }
    const W = page.parentNode.clientWidth; if (!side.open || !W) return; const k = W / c.width; page.width = W * r; page.height = c.height * k * r; page.style.height = c.height * k + "px"; page.setAttribute("aria-label", `Page ${view.i + 1} of the scan`);
    const g = page.getContext("2d"), q = k * c.k * r; g.imageSmoothingQuality = "high"; g.drawImage(c, 0, 0, page.width, page.height);
    for (const w of view.words) if (w.doubt && !w.done && w !== cur) { const [x0, y0, x1, y1] = edge(w).map((v) => v * q); g.globalCompositeOperation = "multiply"; g.fillStyle = "#FFE37A"; g.fillRect(x0 - r, y0 - r, x1 - x0 + 2 * r, y1 - y0 + 3 * r); g.globalCompositeOperation = "source-over"; g.strokeStyle = "#0D1B5E"; g.lineWidth = 1.5 * r; g.setLineDash([1.5 * r, 2.5 * r]); g.beginPath(); g.moveTo(x0, y1 + 2.5 * r); g.lineTo(x1, y1 + 2.5 * r); g.stroke(); g.setLineDash([]); }
    if (cur && cur.page === view) { const [x0, y0, x1, y1] = edge(cur).map((v) => v * q); ring(g, x0 - 4 * r, y0 - 4 * r, x1 - x0 + 8 * r, y1 - y0 + 8 * r, r * 0.8); const s = page.parentNode, t = y0 / r; if (draw.w !== cur && (t < s.scrollTop + 40 || t > s.scrollTop + s.clientHeight - 60)) s.scrollTop = t - s.clientHeight / 2; draw.w = cur; }
  }
  function tap(e) {
    const b = page.getBoundingClientRect(), k = show.c.width / show.c.k / b.width, x = (e.clientX - b.left) * k, y = (e.clientY - b.top) * k, far = (w) => Math.hypot(Math.max(w.x0 - x, 0, x - w.x1), Math.max(w.y0 - y, 0, y - w.y1)), w = view.words.reduce((a, w) => (far(w) < far(a) ? w : a), view.words[0]);
    if (w && far(w) < 14 * k) { same.replaceChildren(); go(w); if (!wide.matches) card.scrollIntoView({ block: "center" }); else inp.focus({ preventScroll: true }); }
  }

  /* Saving */
  const save = () => (busy ||= (async () => { clearTimeout(idle); try { for (const j of jobs) await rebuild(j); } finally { busy = null; } })());
  /** Download, Preview, Share and the rest wait here until the changes are in the file. Words typed but not yet used go in as well. */
  async function hold(e) {
    const b = e.target.closest("button,a"); if (!b || !box.isConnected || box.contains(b) || off) return;
    if (cur && !card.hidden && clean(inp.value) !== cur.s) { set(cur, clean(inp.value)); cur.done = true; go(cur); } if (!dirty()) return;
    e.preventDefault(); e.stopPropagation(); if (hold.on) return; hold.on = true; const t = left?.textContent; if (left) left.textContent = "Putting your changes in the file…";
    try { await save(); if (left) left.textContent = t; hold.on = false; b.click(); } catch (x) { console.error(x); hold.on = false; if (left) left.textContent = "Your changes could not be put in the file. Try once more. If it fails again, make the file again."; }
  }
  function close() { off = true; clearTimeout(idle); out?.removeEventListener("click", hold, true); for (const j of jobs) j.js?.then((d) => d.loadingTask.destroy(), () => {}); show.c = null; }
  return { box, add, close };
}
