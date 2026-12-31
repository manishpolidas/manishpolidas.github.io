// The letterhead row of "Letterhead and overlay": one letterhead kept in this browser with its choices, and a look at whether the text of a letter runs into it. Look: letterhead.css.
// The work itself is overlay in ops-pages.js. The hidden file field of that page stays the only place that holds the letterhead.
import { $, el, openJs, render, stem, size, visualSize, openLib, loadImage, drawn, pages, uid, UserError } from "./core.js";
import { toast, errorText, dialog } from "./ui.js";
import { button, choice } from "./kit.js";
import { openLay, layPage, layAt, ink, MM } from "./ops-pages.js";
import { paper, pageWords } from "./facts.js";

/* ---------- What is kept ---------- */
// The file lies in a list, so that a second letterhead can come later. pb-letterhead holds the choices, and tells other pages that one is there.
const DB = "pdfbachat-letterhead", KEY = "pb-letterhead", SET = ["layer", "rest", "fit", "op", "room", "pages"];
const inDb = async (mode, fn) => {
  const d = await new Promise((r, j) => { const q = indexedDB.open(DB, 1), late = setTimeout(() => j(new Error("storage did not answer")), 5000); q.onupgradeneeded = () => q.result.createObjectStore("kv"); q.onsuccess = () => { clearTimeout(late); r(q.result); }; q.onerror = () => { clearTimeout(late); j(q.error); }; });
  try { return await new Promise((r, j) => { const t = d.transaction("kv", mode), q = fn(t.objectStore("kv")); t.oncomplete = () => r(q?.result); t.onabort = t.onerror = () => j(t.error || new Error("storage is full or blocked")); }); } finally { d.close(); }
};
const store = {
  set() { try { return JSON.parse(localStorage.getItem(KEY)); } catch { return null; } },
  /** {name, type, blob, set}, or null. */
  async get() { const set = this.set(); if (!set) return null; try { const v = (await inDb("readonly", (s) => s.get("list")))?.[0]; return v ? { ...v, set } : null; } catch { return null; } },
  async put({ name, type, blob, set }) { await inDb("readwrite", (s) => s.put([{ name, type, blob }], "list")); try { localStorage.setItem(KEY, JSON.stringify(set)); } catch (e) { await this.drop(); throw e; } },
  /** Only the choices, and only while a letterhead is there. */
  note(set) { try { if (localStorage.getItem(KEY)) localStorage.setItem(KEY, JSON.stringify(set)); } catch { /* not remembered */ } },
  async drop() { try { localStorage.removeItem(KEY); } catch {} await inDb("readwrite", (s) => s.clear()); await new Promise((r) => { const q = indexedDB.deleteDatabase(DB); q.onsuccess = q.onerror = q.onblocked = () => r(); }); },
};

/* ---------- Free room ---------- */
const W = 500, PAD = 5 * MM, EDGE = 10 * MM;
/** A letterhead as it lies on a page of w by h points -> {top, bottom, head, foot}: the free part in points from the top, and the boxes of what is above and below. Null when it has no clear head or foot, such as a pattern over the whole page. */
function free(c) {
  const { m, w, h } = ink(c, 100), k = c.pt, col = new Uint32Array(w), rows = new Uint8Array(h); // pale marks behind the text do not count
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) col[x] += m[y * w + x]; const line = (x) => col[x] > h * 0.5; // a line down the side
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) if (m[y * w + x] && !line(x)) { rows[y] = 1; break; }
  let a = 0, b = 0, from = 0; for (let y = 0; y <= h; y++) if (y === h || rows[y]) { if (y - from > b - a) { a = from; b = y; } from = y + 1; }
  if (b - a < h * 0.35) return null;
  const box = (y0, y1) => { let l = w, r = -1; for (let y = y0; y < y1; y++) for (let x = 0; x < w; x++) if (m[y * w + x] && !line(x)) { if (x < l) l = x; if (x > r) r = x; } return r < 0 ? null : { l, r, y0, y1 }; };
  return { a, b, head: box(0, a), foot: box(b, h), top: a * k, bottom: b * k };
}
/** The text of a page (canvas) against that room: null, or {head, foot, s, dy} with the move that clears it. */
function clash(c, f, H) {
  const { m, w, h } = ink(c, 60), k = c.pt; let t = -1, b = -1; for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) if (m[y * w + x]) { if (t < 0) t = y; b = y + 1; break; } if (t < 0) return null;
  const hit = (q) => { if (!q) return false; let n = 0; for (let y = Math.max(0, q.y0 - 1); y < Math.min(h, q.y1 + 1); y++) for (let x = Math.max(0, q.l - 3); x <= Math.min(w - 1, q.r + 3); x++) n += m[y * w + x]; return n > 3; }, head = hit(f.head), foot = hit(f.foot); if (!head && !foot) return null;
  const y0 = t * k, y1 = b * k, T = f.head ? f.top + PAD : Math.min(y0, EDGE), B = f.foot ? f.bottom - PAD : Math.max(y1, H - EDGE), s = Math.min(1, (B - T) / (y1 - y0)), to = s < 1 ? T : Math.min(Math.max(y0, T), B - (y1 - y0));
  return { head, foot, s, dy: H - to - s * (H - y0) };
}
/** Page numbers (from 0) of file -> clash, for the pages that get the letterhead. */
export async function room(file, lay, o, ix, on = () => {}) {
  const res = new Map(), list = [...new Set(pages(String(o.pages || "").replace(/\s*([-–])\s*/g, "$1"), file.pages))], L = await openJs(lay.bytes), D = await openJs(file.bytes), kept = new Map(); let cv, lh;
  try {
    for (const [n, i] of ix.entries()) {
      const k = list.indexOf(i), p = k < 0 ? -1 : layPage(o, L.numPages, k); if (p < 0) continue; on(n);
      const pg = await D.getPage(i + 1), v = pg.getViewport({ scale: 1 }), key = [p, v.width, v.height].join(); cv = await render(pg, { width: W, canvas: cv }); cv.pt = v.width / cv.width;
      if (!kept.has(key)) {
        const lp = await L.getPage(p + 1), z = lp.getViewport({ scale: 1 }), q = layAt(o, { w: z.width, h: z.height }, v.width, v.height, lay.pic), u = 1 / cv.pt; lh = await render(lp, { scale: Math.max(0.05, q.s * u), canvas: lh });
        const c = el("canvas"); c.width = cv.width; c.height = cv.height; const g = c.getContext("2d"); g.fillStyle = "#fff"; g.fillRect(0, 0, c.width, c.height); g.drawImage(lh, q.x * u, (v.height - q.y - z.height * q.s) * u, z.width * q.s * u, z.height * q.s * u); c.pt = cv.pt; kept.set(key, free(c)); c.width = 0;
      }
      const f = kept.get(key), x = f && clash(cv, f, v.height); if (x) res.set(i, x); pg.cleanup();
    }
  } finally { await D.loadingTask.destroy(); await L.loadingTask.destroy(); }
  return res;
}

/** What the finished files have to say: in which of them text runs into the letterhead, with a way to move it. l: [{d, pages, down, small}], run(d): makes that file again with its text moved. */
export function ranInto(l, one, run) {
  return el("div", {}, l.map(({ d, pages: ix, down }) => {
    const b = button(one ? (down ? "Move the text down" : "Move the text up") : "Move the text in this file", async () => { b.disabled = true; b.textContent = "Moving the text"; try { await run(d); } catch (e) { b.disabled = false; b.textContent = "Try again"; say.textContent = errorText(e); } }, ".ghost"), say = el("p.small", { role: "status" });
    return el("div.lh-hit", {}, el("p.note", {}, ...(one ? ["The"] : ["In ", el("bdi", {}, d.file.name), " the"]), ` text on ${pageWords(ix.map((i) => i + 1), 6)} runs into the letterhead.`), el("div.acts", {}, b), say);
  }));
}

/** Is the letterhead a full page of paper, such as a scan or a picture, that would hide what is under it? */
async function solid(lay) {
  const d = await openJs(lay.bytes); try { const c = await render(await d.getPage(1), { width: 120, bg: "rgba(0,0,0,0)" }), a = c.getContext("2d").getImageData(0, 0, c.width, c.height).data; let n = 0; for (let i = 3; i < a.length; i += 4) if (a[i] > 200) n++; return !(lay.pic && c.width > c.height * 0.9) && n > (a.length / 4) * 0.6; } finally { await d.loadingTask.destroy(); }
}

/* ---------- On the page ---------- */
const MOST = 40, isPdf = (f) => /pdf$/i.test(f.type || f.name);
export function letterhead(root, sec) {
  const at = (id) => $(`[id^="o-${id}-"]`, root), row = (id) => at(id).closest(".fld"), box = $(".flds", root), inp = at("pdf"); row("pdf").classList.add("lh-off"); sec.classList.add("lh-pv");
  // cur: {file, lay, name, kept}. was: the kept one while another is in use.
  let cur = null, was = null, files = [], turn = 0, timer, self = false, auto = null, passed = new Set(); // auto: where the letterhead was put before a scan moved it on top
  const read = () => Object.fromEntries(SET.map((id) => [id, at(id).type === "checkbox" ? at(id).checked : at(id).value])),
    mine = () => { const v = read(); if (auto && v.layer === auto.to) v.layer = auto.from; return v; }, write = (v) => { self = true; for (const id of SET) if (v && id in v) { const i = at(id), b = i.type === "checkbox"; if (b ? i.checked !== v[id] : i.value !== String(v[id])) { b ? (i.checked = v[id]) : (i.value = v[id]); if (!i.value && i.tagName === "SELECT") i.selectedIndex = 0; i.dispatchEvent(new Event(i.tagName === "SELECT" || b ? "change" : "input", { bubbles: true })); } } self = false; };
  const pick = el("input.vh", { type: "file", accept: ".pdf,application/pdf,image/*", tabindex: "-1", "aria-label": "Choose your letterhead", onchange: () => { const f = pick.files[0]; pick.value = ""; if (f) choose(f); } });
  const line = el("div.lh"), bad = el("p.bad", { role: "alert", hidden: true }), weak = el("p.small", { hidden: true }), say = el("div.lh-say", { role: "status" });
  const how = choice("Letterhead on", [["one", "First page only"], ["two", "First page, then a plain one"], ["all", "All pages"]], null, (v) => { write(v === "one" ? { pages: "1" } : { pages: "", rest: v === "two" ? "last" : (cur?.lay.pages || 1) > 1 ? "first" : "last" }); }), which = el("div.lh-how", {}, el("b", {}, "Which pages"), how.box, el("p.small", {}));
  const more = el("details.plus", {}, el("summary", {}, "More ways to adjust"), el("div.flds", {}, ["rest", "fit", "op", "room", "pages"].map(row)));
  box.prepend(el("div.lh-top", {}, line, pick, bad, weak, say), which); box.append(more);

  /** Hands the file to the field the page reads. A locked one goes on opened. */
  function hand(f) { const d = new DataTransfer(); if (f) d.items.add(f); inp.files = d.files; inp.dispatchEvent(new Event("change", { bubbles: true })); }
  async function choose(f, set, kept = false) {
    const me = ++turn; bad.hidden = true; let lay;
    try { lay = await openLay(f); if (lay.wasLocked) { f = new File([lay.bytes], f.name, { type: "application/pdf" }); lay = { ...(await openLay(f)), wasLocked: true }; } } catch (e) { if (me === turn) { bad.textContent = errorText(e); bad.hidden = false; if (cur) await openLay(cur.file).catch(() => {}); } return false; }
    if (me !== turn) return false; if (cur?.kept && !kept) was = cur; cur = { file: f, lay, name: stem(f.name), kept, at: 0 }; passed = new Set();
    if (set) write(set); else if (lay.pages > 1) write({ rest: "last", pages: "" }); hand(f); await face(); return true;
  }
  async function face() {
    const c = cur, L = c?.lay; which.hidden = !c; weak.hidden = true;
    if (!c) return line.replaceChildren(button("Choose your letterhead", () => pick.click(), ".ghost"), el("p.small", {}, "A PDF or a picture."), ...(was ? [button(`Use ${was.name}`, again, ".ghost")] : []));
    const i = el("input", { type: "checkbox", id: "lh-" + uid(), checked: c.kept, onchange: () => (i.checked ? keep(c) : forget()) }), pic = el("span.lh-pic", { "aria-hidden": "true" }), had = was && was !== c ? was.name : "";
    line.replaceChildren(pic, el("div.lh-txt", {}, el("b", { dir: "auto" }, c.name), el("span.small", {}, [L.pic ? "Picture" : `${L.pages} ${L.pages === 1 ? "page" : "pages"}`, size(c.file.size), c.kept && "kept in this browser"].filter(Boolean).join(" · "), L.wasLocked && !c.kept && ". If you keep it, it is kept without its password."),
      el("div.acts", {}, button("Use another one", () => pick.click(), ".ghost"), c.kept && button("Forget it", forget, ".ghost"), had && button(`Use ${had}`, again, ".ghost"))),
      ...(c.kept ? [] : [el("div.lh-keep", {}, i, el("label", { for: i.id }, had ? ["Keep it in this browser, in place of ", el("bdi", {}, `“${had}”`)] : "Keep it in this browser for next time", el("small", {}, "Kept here only. Anyone who uses this browser can use it.")))]));
    const d = await openJs(L.bytes); try { const p = await render(await d.getPage(1), { width: 144 }); pic.replaceChildren(p); } finally { await d.loadingTask.destroy(); }
    if (c === cur) mark();
  }
  const again = () => { const k = was; was = null; choose(k.file, k.set || store.set() || {}, true); };
  /** Which of the three words fits the fields below. */
  function mark() {
    if (!cur) return; const v = read(), n = cur.lay.pages, p = v.pages.trim(), [one, two, all] = how.box.children; two.hidden = n < 2; const is = p === "1" ? "one" : p ? "" : n > 1 && v.rest === "last" ? "two" : v.rest === "first" || (n === 1 && v.rest !== "stop") ? "all" : ""; how.set(is, true);
    which.lastChild.textContent = is === "two" ? "Page 2 of your letterhead goes on the other pages." : !is ? "Set by hand below." : ""; which.lastChild.hidden = !which.lastChild.textContent;
  }
  async function keep(c) {
    const old = await store.get(), set = mine();
    try { await store.put({ name: c.file.name, type: c.file.type, blob: new Blob([await c.file.arrayBuffer()], { type: c.file.type }), set }); } catch (e) { console.warn(e); await face(); weak.textContent = "This browser would not keep it. It works for this time."; weak.hidden = false; return; }
    c.kept = true; was = null; if (cur === c) { await face(); line.querySelector("button")?.focus(); }
    toast(old ? `It took the place of ${stem(old.name)}.` : "Your letterhead is kept in this browser.", { label: "Undo", run: async () => { if (old) { await store.put(old).catch(() => {}); was = { name: stem(old.name), file: new File([old.blob], old.name, { type: old.type }), set: old.set, kept: true }; } else await store.drop().catch(() => {}); c.kept = false; if (cur === c) await face(); } });
  }
  async function forget() {
    const c = cur, set = mine(); await store.drop().catch(() => {}); if (await store.get()) { bad.textContent = "This browser did not let it go. Try again, or use “Clear what this site saved”."; bad.hidden = false; return; }
    turn++; cur = was = null; hand(null); say.replaceChildren(); await face(); line.querySelector("button")?.focus();
    toast("Your letterhead is forgotten.", { label: "Undo", run: async () => { await choose(c.file, set, false); if (cur) await keep(cur); } });
  }
  // Forgotten or changed in another tab
  addEventListener("storage", async (e) => { if ((e.key !== KEY && e.key !== null) || localStorage.getItem(KEY)) return; was = null; if (cur?.kept) { turn++; cur = null; hand(null); say.replaceChildren(); } face(); });

  /* ---------- A look at the letters that are open ---------- */
  async function look() {
    const me = ++look.n, c = cur; if (!c || !files.length) return say.replaceChildren(); const v = { ...read(), op: +at("op").value }, notes = [], old = () => me !== look.n || c !== cur, f = files[0], ix = [...Array(Math.min(f.pages || 0, MOST)).keys()]; if (!f.pdf) return;
    try {
      const doc = await openLib(f.bytes), p0 = visualSize(doc.getPage(0)), l0 = visualSize((await openLib(c.lay.bytes)).getPage(0)); if (old()) return;
      if (v.layer === "under") { const d = await openJs(f.bytes); let scan = false; try { const g = await drawn(await d.getPage(1)), A = g.w * g.h_; scan = g.pics.some((p) => (p.x2 - p.x) * (p.y2 - p.y) > A * 0.8); } finally { await d.loadingTask.destroy(); } if (old()) return; if (scan && !passed.has(f)) { passed.add(f); const to = (await solid(c.lay)) ? "clear" : "over"; if (old()) return; auto = { from: "under", to }; write({ layer: to }); return; } if (scan) notes.push(el("p", {}, "This letter is a scan. It covers a letterhead that is under it.")); }
      else if (auto) notes.push(el("p", {}, `This letter is a scan, so the letterhead goes over it.${v.layer === "clear" ? " White parts of the letterhead are see-through, white letters too. Look at the preview." : ""}`));
      if (!c.lay.pic && v.fit === "fit" && (Math.abs(p0.w - l0.w) > 6 || Math.abs(p0.h - l0.h) > 6)) notes.push(el("p", {}, `The letter is ${paper(p0.w, p0.h)} and the letterhead is ${paper(l0.w, l0.h)}, so the letterhead is made to fit.`));
      if (c.lay.pic) { const w = await loadImage(c.file).then((i) => i.naturalWidth, () => 0), on = layAt(v, l0, p0.w, p0.h, true).s * l0.w; if (w && w / (on / 72) < 150) notes.push(el("p", {}, "This picture is small. It may look soft on paper.")); }
      const { sealed } = await import("./zip-acts.js"); for (const x of files) if (x.file && (await sealed(x.file))) { notes.push(el("p", {}, el("bdi", {}, `“${x.name}”`), " has a digital signature. It ends when a letterhead is added.")); break; }
      if (old()) return; const hit = await room(f, c.lay, v, ix); if (old()) return;
      if (hit.size) {
        const l = [...hit.keys()].map((i) => i + 1), pg = pageWords(l, 6), down = [...hit.values()].some((x) => x.head), small = Math.min(...[...hit.values()].map((x) => x.s)), b = (t, on) => button(t, () => { write({ room: on }); clearTimeout(timer); look(); }, on ? "" : ".ghost");
        notes.push(v.room ? el("p.lh-warn", {}, `The text on ${pg} keeps clear of the letterhead now${small < 0.995 ? `, at ${Math.round(small * 100)} percent of its size` : ""}.`) : el("p.lh-warn", {}, el("b", {}, `The text on ${pg} runs into the letterhead.`)), v.room ? el("div.acts", {}, b("Put the text back", false)) : passed.has("leave") ? el("p", {}, "You left it so.", " ", el("button.lnk", { type: "button", onclick: () => { passed.delete("leave"); look(); } }, "Ask me again")) : el("div.acts", {}, b(down ? "Move the text down" : "Move the text up", true), button("Leave it", () => { passed.add("leave"); look(); }, ".ghost")));
      }
      if (f.pages > MOST) notes.push(el("p.small", {}, `The first ${MOST} pages were looked at.`)); if (files.length > 1) notes.push(el("p.small", {}, "Only the first file is shown and looked at here.", v.room ? "" : " To clear the text in all files, tick “Move text that runs into it” below “More ways to adjust”."));
    } catch (e) { if (old()) return; if (!(e instanceof UserError)) console.warn(e); }
    const had = say.contains(document.activeElement); say.replaceChildren(...notes.filter(Boolean)); if (had) (say.querySelector("button") || (say.tabIndex = -1, say)).focus({ preventScroll: true });
  }
  look.n = 0; const later = () => { clearTimeout(timer); timer = setTimeout(look, 450); };
  const heard = (e) => { if (e.target === inp) return later(); if (e.target !== box && !SET.some((id) => e.target === at(id))) return; if (e.target === at("layer") && !self) auto = null; mark(); later(); if (cur?.kept) store.note(mine()); };
  root.addEventListener("input", heard); root.addEventListener("change", heard);
  /** Before the letterhead is added: text that runs into it and was not decided on is asked about, because the notice can be out of sight. False: the person went back. */
  async function ask() {
    const c = cur, v = { ...read(), op: +at("op").value }, f = files[0]; if (!c || !f?.pdf || v.room || passed.has("leave")) return true; bar(true); let hit; try { hit = await room(f, c.lay, v, [...Array(Math.min(f.pages, MOST)).keys()]); } finally { bar(false); } if (!hit.size) return true;
    const down = [...hit.values()].some((x) => x.head), act = await dialog(`The text on ${pageWords([...hit.keys()].map((i) => i + 1), 6)} runs into the letterhead`, el("p", {}, files.length > 1 ? "This is the first file. If you move the text, it is moved in the other files too, where it runs into the letterhead." : "Move it, or leave it as it is."), [{ label: down ? "Move the text down" : "Move the text up", value: () => "move" }, { label: "Leave it", ghost: true, value: () => "leave" }]);
    if (!act) return false; if (act === "move") write({ room: true }); else passed.add("leave"); clearTimeout(timer); look(); return true;
  }
  const bar = (on) => { const b = $(".step.run .btn", root); if (b) b.disabled = on; };
  const api = { ask, open(fs) { if (auto && fs[0] !== files[0]) { const back = auto; auto = null; if (at("layer").value === back.to) write({ layer: back.from }); } files = [...fs]; if (!fs.length) { look.n++; say.replaceChildren(); return; } passed.delete("leave"); later(); } };
  face(); store.get().then((k) => { if (k && !cur) choose(new File([k.blob], k.name, { type: k.type }), k.set, true); });
  return api;
}
