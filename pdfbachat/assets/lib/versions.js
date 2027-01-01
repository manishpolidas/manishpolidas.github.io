// "Earlier versions": the last few versions of a file, kept while the tab is open, and a way back to each. Look: versions.css.
// Loaded only when a result goes on to another tool, when the list is opened, or when this tab already has versions. One tool used once writes nothing.
// The list itself (names, times, what was done) is in sessionStorage under pb-versions, so two tabs never see each other's. The files are in the store of handTo(), key "ver:<tab>:<id>:<bytes>".
// A tab that is alive holds the lock "pb-tab:<tab>". Files of a tab without it are deleted by the next page of this site that opens. pb-tabs in localStorage says when each tab was last left, because a tab going from page to page has no lock for a moment.
import { el, $, openBlob, render, size, plural, uid, download, zipAll } from "./core.js";
import { tag, tx, handTo, toast } from "./ui.js";
import { dayWay } from "./langs.js";

const KEY = "pb-versions", TABS = "pb-tabs", CAP = 2e8, MAX = 5, SET = 30, GRACE = 6e4, BIG = 4e7, base = document.documentElement.dataset.base, span = (id = "") => (id ? IDBKeyRange.bound(`ver:${id}:`, `ver:${id};`) : IDBKeyRange.bound("ver:", "ver;"));
const parse = (raw) => { try { return JSON.parse(raw) || null; } catch { return null; } }, here = () => $("#tool") ? location.pathname : "";
// s: {id, seen, t: {trail: {v: [version], low, more, old: [trails that were joined into it]}}, papers: {desk key: ref}, at: {page: [refs open there]}, made: {page: [refs of the result that went on from there]}}
// version: {id, at, what, n: changes since the start, f: [{k, name, type, size, pages, gone}], root, born: the start was made here, not opened, of: the version it went back to, saved}. ref: {t, id, i: which file of it}
const load = () => { try { const s = parse(sessionStorage[KEY]); return s?.id && s.t ? s : null; } catch { return null; } };
const save = (s) => { try { sessionStorage[KEY] = JSON.stringify(s); return true; } catch { return false; } };
const NEW = uid() + uid(), fresh = () => ({ id: NEW, seen: Date.now(), t: {}, papers: {}, at: {} });
const row = (s, r) => (r && s?.t[r.t]?.v.find((v) => v.id === r.id)) || null, live = (s, r) => (row(s, r) ? r : null);

/* ---------- One tab, one owner ---------- */
let free = null, owned = "", ready;
/** Takes the lock of this tab. A copied tab starts with a copy of the list while the first one still holds the lock: the copy then starts with nothing. */
async function claim() {
  const s = load(); if (!s) return; const nav = performance.getEntriesByType("navigation")[0]?.type;
  // Away for over a minute, and not a page the browser itself put back: that tab was closed or left.
  if (!owned && Date.now() - s.seen > GRACE && !document.wasDiscarded && nav !== "reload") return drop(s.id);
  if (!(await lock(s.id))) try { sessionStorage.removeItem(KEY); } catch { /* blocked */ }
}
const lock = (id) => new Promise((ok) => {
  if (!navigator.locks) return ok(false); const c = new AbortController(), t = setTimeout(() => c.abort(), 2500);
  navigator.locks.request("pb-tab:" + id, { signal: c.signal }, () => { clearTimeout(t); owned = id; ok(true); return new Promise((r) => { free = r; }); }).catch(() => ok(false));
});
const left = (id) => { const t = parse(localStorage[TABS]) || {}; t[id] = Date.now(); localStorage[TABS] = JSON.stringify(t); };
addEventListener("pagehide", () => { const s = load(); if (s && owned === s.id) { s.seen = Date.now(); save(s); try { left(s.id); } catch { /* blocked */ } } free?.(); });
addEventListener("pageshow", (e) => { if (e.persisted) ready = claim(); });
async function drop(id) { try { sessionStorage.removeItem(KEY); } catch { /* blocked */ } await tx("readwrite", (s) => s.delete(span(id))).catch(() => {}); }
const keys = async (id) => (await tx("readonly", (s) => s.getAllKeys(span(id)))).map(String), bytes = (k) => +k.split(":")[3] || 0;
ready = claim();
/** Deletes what closed tabs left behind. A tab left less than a minute ago may be on its way to its next page, so it is looked at again. */
export async function sweep() {
  clearTimeout(sweep.t); if (!navigator.locks) return;
  try {
    const me = load()?.id, ids = new Set((await keys()).map((k) => k.split(":")[1])), held = new Set((await navigator.locks.query()).held.map((x) => x.name)), tabs = parse(localStorage[TABS]) || {}, now = Date.now(); let due = 0;
    for (const id of ids) if (id !== me && !held.has("pb-tab:" + id)) { const w = (tabs[id] || 0) + GRACE - now; if (w > 0 && w <= GRACE) due = Math.max(due, w); else { await tx("readwrite", (s) => s.delete(span(id))); ids.delete(id); } }
    const keep = Object.fromEntries(Object.entries(tabs).filter(([id]) => ids.has(id))); Object.keys(keep).length ? (localStorage[TABS] = JSON.stringify(keep)) : localStorage.removeItem(TABS);
    if (due) sweep.t = setTimeout(sweep, due + 500);
  } catch (e) { console.warn(e?.message || e); }
}

/* ---------- Adding versions ---------- */
const mem = new Map(), keyed = new WeakMap(), roots = new WeakMap(); // files of this page: key -> blob, blob -> key, opened file -> its first version
/** What was done, in the tool's own words where it gave them, otherwise the tool's name. */
function words(g) {
  if (g.did) return g.did; const p = g.pages?.trim();
  if (g.id === "extract-pages" && /^\d[\d\s,-]*$/.test(p || "")) return `Kept only ${/^\d+$/.test(p) ? "page" : "pages"} ${p.replace(/\s*-\s*/g, " to ").replace(/\s*,\s*/g, ", ")}`;
  if (g.id === "remove-blank-pages") { const m = g.note?.match(/^Removed [\d,]+ blank pages?/); if (m) return m[0]; }
  return g.tool || "Changed";
}
const clock = (at) => { const d = new Date(at), t = d.toLocaleTimeString("en-IN", { hour: "numeric", minute: "2-digit" }); return d.toDateString() === new Date().toDateString() ? t : d.toLocaleDateString(dayWay, { day: "numeric", month: "short" }) + ", " + t; };
function meta(s, blob, name = blob.name) { let k = keyed.get(blob); if (k?.split(":")[1] !== s.id) keyed.set(blob, (k = `ver:${s.id}:${uid()}:${blob.size}`)); mem.set(k, blob); return { k, name, type: blob.type, size: blob.size }; }
function first(s, f) { let v = roots.get(f); if (!v) roots.set(f, (v = { id: uid(), at: Date.now(), what: "The file you opened", n: 0, root: 1 })); return { ...v, f: [meta(s, f)] }; }
/** Notes what a tool made as the newest version. alone: nothing else came out with it, so it goes on top of the list its file already has. Gives the list it is in. */
function add(s, g, outs, alone) {
  const ins = g.from.map((f) => [f, live(s, tag.get(f)?.ref)]), v = { id: uid(), at: g.at, what: words(g), n: 1, f: outs.map((o) => meta(s, o.blob, o.name)) }, say = (f, r) => { const x = tag.get(f) || {}; x.ref ||= r; if (!live(s, x.ref)) x.ref = r; tag.set(f, x); };
  for (const [f, r] of ins) { const w = row(s, r)?.f[r.i || 0]; if (w?.gone) { mem.set(w.k, f); delete w.gone; } } // let go earlier, but it is open here
  let t = uid(), T = { v: [] };
  if (ins.length === 1) {
    const [f, r] = ins[0], was = row(s, r);
    if (!r) { T.v = [first(s, f)]; say(f, { t, id: T.v[0].id }); }
    else if (was.f.length > 1) { const a = s.t[r.t].v; T.v = [...a.slice(0, a.indexOf(was)), { ...was, id: uid(), what: was.root ? "The file you opened" : was.what, f: [was.f[r.i || 0]] }]; v.n = was.n + 1; }
    else { v.n = was.n + 1; if (alone) { t = r.t; T = s.t[t]; } else T = { ...s.t[r.t], v: [...s.t[r.t].v] }; }
  } else if (ins.length > 1) {
    // Files that came from one file, such as the parts of a split, keep what they share.
    const lists = ins.map(([, r]) => (r ? s.t[r.t].v : [])); let k = 0; while (lists.every((l) => l[k] && l[k].id === lists[0][k].id && l[k].f.length === 1 && l.length > k + 1)) k++;
    T.v = lists[0].slice(0, k); v.n = Math.max(...ins.map(([, r]) => row(s, r)?.n || 0)) + 1; if (!k) T.old = [...new Set(ins.filter(([, r]) => r && s.t[r.t].v.length > 1).map(([, r]) => r.t))];
    if (ins.length <= SET) { const set = { id: uid(), at: g.at, what: `The ${ins.length} files before “${g.tool}”`, n: v.n - 1, root: k ? undefined : 1, f: ins.map(([f, r]) => { const o = row(s, r)?.f[r.i || 0]; return o && !o.gone ? { ...o } : meta(s, f); }) }; T.v.push(set); ins.forEach(([f], i) => say(f, { t, id: set.id, i })); }
  }
  if (g.saved) { T.v = T.v.map((x) => ({ ...x, saved: undefined })); v.saved = 1; }
  T.v = [...T.v, v]; s.t[t] = T; outs.forEach((o, i) => { const x = tag.get(o.blob) || {}; x.ref = { t, id: v.id, i }; tag.set(o.blob, x); });
  const at = g.from.map((f) => tag.get(f)?.ref).filter((r) => row(s, r)); if (here() && at.length && g.path === here()) s.at[here()] = at;
  return t;
}
/** A result that was made from typed words, not from a file: it starts a list of its own, so that the next tool can lead back to it. */
function born(s, g, o) { const t = uid(), v = { id: uid(), at: g.at, what: `The one from ${g.tool || "the last tool"}`, n: 0, root: 1, born: 1, f: [meta(s, o.blob, o.name)], ...(g.saved && { saved: 1 }) }; s.t[t] = { v: [v] }; g.ref = { t, id: v.id, i: 0 }; return t; }
/** Keeps the start and the last five different versions of each list, and forgets lists nothing points to any more. */
function trim(s) {
  const out = new Set(Object.values(s.papers).map((r) => r.id)); // a paper on the desk still finds its list, though its own version is no longer kept
  for (const [t, T] of Object.entries(s.t)) {
    const last = new Map(); T.v.forEach((v, i) => { if (!v.root && !v.f.every((f) => f.gone) && !T.v.find((x) => x.id === v.of)?.root) last.set(v.of || v.id, i); });
    const over = [...last].sort((a, b) => a[1] - b[1]).slice(0, Math.max(0, last.size - MAX)).map((x) => x[0]); if (over.length) { const old = (v) => over.includes(v.of || v.id); T.v = T.v.filter((v) => !old(v) || out.has(v.id)); T.v.filter(old).forEach((v) => (v.f = v.f.map((f) => ({ ...f, gone: 1 })))); T.more = 1; }
    if (!T.v.length) delete s.t[t];
  }
}
const used = (s) => new Set(Object.values(s.t).flatMap((T) => T.v.flatMap((v) => v.f.filter((f) => !f.gone).map((f) => f.k))));
const lose = (s, k) => { for (const T of Object.values(s.t)) for (const v of T.v) for (const f of v.f) if (f.k === k && !f.gone) { f.gone = 1; T.low = 1; } };
/** Writes the files that are new, and says if the list was kept: first the ones that were opened. When room runs out, other lists go first, then the oldest versions of this one, never its start. now: lists being worked on. */
async function write(s, now) {
  trim(s); const old = new Set(await keys(s.id)), want = used(s), drop = [...old].filter((k) => !want.has(k));
  const start = new Set(now.flatMap((t) => (s.t[t]?.v || []).filter((v) => v.root).flatMap((v) => v.f.map((f) => f.k)))), todo = [...want].filter((k) => !old.has(k)).sort((a, b) => start.has(b) - start.has(a));
  const e = await navigator.storage?.estimate?.().catch(() => null), sum = (l) => l.reduce((a, k) => a + bytes(k), 0), most = Math.max(0, ...todo.map(bytes)), all = await keys();
  // The next handover needs room for a copy of its own, so three times the largest file stays free.
  let room = Math.min(CAP - sum(all), e?.quota ? e.quota - e.usage - 3 * most : Infinity) + sum(drop);
  const mine = new Set(now.flatMap((t) => (s.t[t]?.v || []).flatMap((v) => v.f.map((f) => f.k)))), top = new Set(now.flatMap((t) => (s.t[t]?.v.at(-1).f || []).map((f) => f.k)));
  const spare = [...new Set(Object.values(s.t).flatMap((T) => T.v).sort((a, b) => a.at - b.at).flatMap((v) => v.f.map((f) => f.k)))].filter((k) => old.has(k) && want.has(k) && !start.has(k) && !top.has(k)).sort((a, b) => mine.has(a) - mine.has(b));
  for (const k of todo) while (bytes(k) > room && spare.length && sum(spare) + room >= bytes(k)) { const x = spare.shift(); lose(s, x); drop.push(x); room += bytes(x); if (bytes(k) <= room) break; }
  if (drop.length) await tx("readwrite", (d) => { for (const k of drop) d.delete(k); });
  for (const k of todo) {
    const b = mem.get(k); if (!b || bytes(k) > room) { lose(s, k); continue; }
    try { await tx("readwrite", (d) => d.put({ blob: b }, k)); room -= bytes(k); } catch { lose(s, k); room = 0; }
  }
  if (!save(s)) { await tx("readwrite", (d) => d.delete(span(s.id))); return false; } if (owned !== s.id && !(await lock(s.id))) { await drop(s.id); return false; } return true;
}
/** Called by handTo(): put(refs) writes the handover. It comes first, and takes the room of the versions when there is not enough for both. */
export async function send(outs, put) {
  await ready; const s = load() || fresh(), one = outs.length === 1, now = [];
  const refs = outs.map((o) => { const g = tag.get(o.blob); if (!g) return null; if (live(s, g.ref)) return g.ref; now.push(g.from?.length ? add(s, g, [o], one) : born(s, g, o)); return g.ref; });
  if (!navigator.locks || !refs.some(Boolean)) return put([]); if (here()) (s.made ||= {})[here()] = refs.filter(Boolean);
  try { await put(refs); } catch (e) { const n = await keys(s.id).catch(() => []); if (!n.length) throw e; await tx("readwrite", (d) => d.delete(span(s.id))); n.forEach((k) => lose(s, k)); await put(refs); }
  try { await write(s, now.length ? now : refs.filter(Boolean).map((r) => r.t)); } catch (e) { console.warn(e?.message || e); }
}
/** A result was downloaded: only the last one is marked. */
export async function saved(ref) { await ready; const s = load(), v = row(s, ref); if (!v) return; s.t[ref.t].v.forEach((x) => delete x.saved); v.saved = 1; save(s); }

/* ---------- Reading versions ---------- */
async function blobOf(f) { const b = mem.get(f.k) || (await tx("readonly", (s) => s.get(f.k)).catch(() => null))?.blob; if (b) mem.set(f.k, b); return b; }
async function filesOf(v) { const l = []; for (const f of v.f) { const b = !f.gone && (await blobOf(f)); if (!b) return null; const x = new File([b], f.name, { type: f.type }); keyed.set(x, f.k); mem.set(f.k, x); l.push(x); } return l; }
/** What the list shows: {t, v: newest first, now: the version in use}. */
const viewOf = (s, t, id, name) => { const T = s.t[t]; return { t, now: id, name, low: T.low, more: T.more, root: T.v.some((v) => v.root && !v.f.some((f) => f.gone)), v: T.v.filter((v) => v.id === id || !v.f.some((f) => f.gone)).reverse() }; };
const views = (s, refs) => { const l = [], put = (t, id, name) => { if (s.t[t] && !l.some((x) => x.t === t && x.now === id)) l.push(viewOf(s, t, id, name)); }; for (const r of refs) { put(r.t, r.id, row(s, r).f[r.i || 0].name); for (const t of s.t[r.t].old || []) put(t, null, s.t[t]?.v.at(-1).f[0].name + ", before it was joined"); } return l.filter((x) => x.v.some((v) => v.id !== x.now)); };
/** The file goes back to version v. Newer ones stay, and this is added on top. Gives the files, ready to be handed on. */
async function goTo(s, t, v) {
  const fs = await filesOf(v); if (!fs) return null; const T = s.t[t], o = T.v.find((x) => x.id === v.of) || v, twin = T.v.some((x) => x !== o && !x.of && !x.root && clock(x.at) === clock(o.at));
  const n = { id: uid(), at: Date.now(), of: o.id, n: o.n, what: o.root ? "Went back to " + o.what.replace(/^T/, "t") : `Went back to ${clock(o.at)}${twin ? ", " + o.what : ""}`, f: v.f.map((f) => ({ ...f })) };
  if (T.v.at(-1).of) T.v.pop(); T.v.push(n); fs.forEach((f, i) => tag.set(f, { ref: { t, id: n.id, i } })); return fs;
}

/** Gives versions of files to the browser to save, several as one ZIP. False, with a word to the person, when they are gone. */
async function fetchOut(fs) {
  const l = []; for (const f of fs) { const b = !f.gone && (await blobOf(f)); if (!b) return toast("That version is no longer here."), false; l.push({ name: f.name, blob: b }); }
  if (l.length === 1) download(l[0].blob, l[0].name); else { const z = await zipAll(l, "earlier-files.zip"); download(z.blob, z.name); } return true;
}
/** "Download it", for a result that went on to another tool without being saved. */
const fetchB = (fs) => el("button.lnk", { type: "button", onclick: async (e) => { const b = e.currentTarget; b.disabled = true; try { if (await fetchOut(fs)) b.textContent = "Download again"; } catch { toast("It could not be saved here."); } b.disabled = false; } }, fs.length > 1 ? "Download them" : "Download it");

/* ---------- The list ---------- */
/** Shows the lists and waits. use(view, version) is called for "Use this one". */
function sheet(vs, { use, note, fits = () => true }) {
  let cur = vs[0], shown = null, on = true, job = 0; const urls = [], s0 = load();
  const list = el("ol.vr-list"), big = el("section.vr-big", { "aria-label": "Preview" }), say = el("p.small.vr-say"), x = el("button.ib", { type: "button", "aria-label": "Close", onclick: () => d.close() }, "×");
  const which = vs.length > 1 && el("select", { id: "vr-f", onchange: () => { cur = vs[which.value]; d.classList.remove("look"); draw(); } }, vs.map((v, i) => el("option", { value: String(i) }, v.name)));
  const d = el("dialog.plate.vr", { "aria-labelledby": "vr-h", onclick: (e) => { if (e.target === d) d.close(); }, onclose: () => { on = false; job++; urls.forEach((u) => URL.revokeObjectURL(u)); d.remove(); } }, el("div.vr-top", {}, el("h2", { id: "vr-h" }, "Earlier versions"), x), which && el("div.fld.vr-which", {}, el("label", { for: "vr-f" }, "File"), which), el("div.vr-in", {}, list, big), el("div.vr-foot", {}, say, el("p.small", {}, (note ? note + " " : "") + "Closing the tab does not delete these. They go the next time this site is open.")));
  const wide = () => matchMedia("(min-width:900px)").matches, url = (b) => { const u = URL.createObjectURL(b); urls.push(u); return u; };
  const go = (v) => { const b = el("button.btn.small", { type: "button", "aria-label": `Use this one: ${v.what}, ${clock(v.at)}`, onclick: async () => { d.inert = true; await use(cur, v); d.close(); } }, fits(v) ? "Use this one" : "Put on the desk"); return b; };
  const about = (v) => [clock(v.at), v.f.length > 1 ? plural(v.f.length, "file") : v.f[0].pages && plural(v.f[0].pages, "page"), size(v.f.reduce((a, f) => a + f.size, 0))].filter(Boolean).map((t) => t.replace(/ /g, "\u00a0")).join(" · ");
  function draw() {
    const me = ++job; let line = Promise.resolve(); shown = null; big.replaceChildren(); say.hidden = !(cur.low || cur.more); say.textContent = (cur.low ? "Older versions were let go to save memory." : "Only the last five versions are kept.") + (cur.root ? (cur.v.find((v) => v.root)?.f.length > 1 ? " The files you opened are kept." : cur.v.find((v) => v.root)?.born ? " The first one is kept." : " The file you opened is kept.") : "");
    list.replaceChildren(...cur.v.map((v) => {
      const pic = el("em", {}, (v.f[0].name.split(".").pop() || "").slice(0, 4).toUpperCase()), sub = el("i", {}, about(v)), is = v.id === cur.now;
      line = line.then(() => me === job && small(v, pic, sub)).catch((e) => console.warn(e?.message || e));
      return el("li" + (is ? ".now" : "") + (v.saved ? ".saved" : ""), { "data-v": v.id }, el("button.vr-see", { type: "button", "aria-pressed": "false", onclick: () => look(v) }, pic, el("span", {}, el("b", {}, v.what), sub, v.saved && el("strong", {}, "You saved this one"), el("u", {}, "Preview"))), is ? el("small", {}, "In use now") : go(v));
    }));
    if (wide()) look(cur.v.find((v) => v.id !== cur.now) || cur.v[0], true);
  }
  /** First page, small, and how many pages there are. Large files are not opened for it. */
  async function small(v, pic, sub) {
    const f = v.f[0], b = await blobOf(f); if (!b || !on) return; let src;
    if (f.type.startsWith("image/") && f.type !== "image/tiff") src = url(b);
    else if (f.type === "application/pdf" && f.size < BIG) {
      let doc; try { doc = await (await openBlob(b)).promise; } catch { return; }
      try { f.pages = doc.numPages; sub.textContent = about(v); const s = load(), r = row(s, { t: cur.t, id: v.id }); if (r) { r.f[0].pages = f.pages; save(s); } const pg = await doc.getPage(1), q = pg.getViewport({ scale: 1 }); src = (await render(pg, { scale: 120 / Math.max(q.width, q.height) })).toDataURL("image/jpeg", 0.8); } finally { doc.loadingTask.destroy(); }
    }
    if (src && on) { const im = el("img", { alt: "", src }); await im.decode(); pic.replaceWith(im); }
  }
  /** One version, page by page. */
  async function look(v, quiet) {
    const me = (shown = {}); let doc, n = 1, busy = null, turn = null; if (!quiet) d.classList.add("look"); list.querySelectorAll("li").forEach((li) => li.firstChild.setAttribute("aria-pressed", String(li.dataset.v === v.id)));
    const hold = el("div.vr-page", { tabindex: "0", role: "group", "aria-label": "Page picture" }, el("p.muted", {}, "Opening…")), at = el("span", { role: "status" }), prev = el("button.btn.ghost.small", { type: "button", onclick: () => page(n - 1) }, "Previous"), next = el("button.btn.ghost.small", { type: "button", onclick: () => page(n + 1) }, "Next"), nav = el("p.vr-nav", { hidden: true }, prev, at, next);
    const one = v.f.length > 1 && el("select", { "aria-label": "Which file to preview", onchange: () => file(v.f[one.value]) }, v.f.map((f, i) => el("option", { value: String(i) }, f.name))), back = el("button.lnk.vr-back", { type: "button", onclick: () => { d.classList.remove("look"); list.querySelector(`[data-v="${v.id}"] button`)?.focus(); } }, "Back to the list");
    big.replaceChildren(...[back, el("h3", {}, v.what), one, hold, nav, el("p.acts.vr-use", {}, v.id !== cur.now && go(v), el("button.btn.ghost.small", { type: "button", "aria-label": `Download ${v.what}`, onclick: async (e) => { const b = e.currentTarget; if (await fetchOut(v.f)) b.textContent = "Downloaded"; } }, "Download"))].filter(Boolean)); if (!quiet && !wide()) back.focus();
    const word = (t) => { nav.hidden = true; hold.replaceChildren(el("p.muted", {}, t)); };
    async function page(k) { const own = turn; if (busy === own || k < 1 || k > doc.numPages) return; busy = own; n = k; try { const pg = await doc.getPage(n), q = pg.getViewport({ scale: 1 }), c = await render(pg, { scale: Math.min(3, (Math.min(600, hold.clientWidth || 320) * Math.min(2, devicePixelRatio || 1)) / q.width) }); if (shown !== me || own !== turn) return; c.setAttribute("role", "img"); c.setAttribute("aria-label", "Page " + n); hold.replaceChildren(c); hold.scrollTop = 0; at.textContent = `Page ${n} of ${doc.numPages}`; const f = document.activeElement; prev.disabled = n < 2; next.disabled = n === doc.numPages; if (f?.disabled) (prev.disabled ? next : prev).focus(); nav.hidden = doc.numPages < 2; } catch { if (own === turn) word("This page could not be drawn."); } finally { if (busy === own) busy = null; } }
    async function file(f) {
      const own = (turn = {}), b = await blobOf(f); if (shown !== me || own !== turn) return; if (!b) return word("This version is no longer here.");
      if (f.type.startsWith("image/") && f.type !== "image/tiff") return hold.replaceChildren(el("img", { alt: f.name, src: url(b) })), (nav.hidden = true);
      if (f.type !== "application/pdf") return word("There is no picture for this kind of file.");
      try { const got = await (await openBlob(b)).promise; if (own !== turn) return got.loadingTask.destroy(); doc?.loadingTask.destroy(); doc = got; } catch (e) { return shown === me && own === turn && word(e?.name === "PasswordException" ? "This one is locked with a password, so its pages are not shown." : "This one could not be shown."); }
      if (shown !== me || !on) return doc.loadingTask.destroy(); await page(1);
    }
    await file(v.f[0]); const wait = setInterval(() => { if (shown !== me || !on) { clearInterval(wait); doc?.loadingTask.destroy(); } }, 1000);
  }
  document.body.append(d); d.showModal(); draw(); x.focus();
  return new Promise((r) => d.addEventListener("close", r));
}
const takes = (accept, v) => v.f.every((f) => accept === "*" || !accept || accept.split(",").some((a) => ((a = a.trim()), a.startsWith(".") ? f.name.toLowerCase().endsWith(a) : a.endsWith("/*") ? f.type.startsWith(a.slice(0, -1)) : f.type === a)));
/** On a tool page: opens the version in this tool again, or puts it on the desk when the tool does not take it. made: results that are not a version yet. */
async function useHere(view, v, made, accept) {
  const was = (() => { try { return sessionStorage[KEY]; } catch { return null; } })(); let fs = null, s;
  try {
    s = load() || fresh(); let t = view.t;
    if (made) { const g = whole(made); if (!live(s, g.ref)) { const k = add(s, g, made, true); if (view.made) { t = k; v = s.t[k].v.find((x) => x.id === v.id || (x.root && v.root) || (x.what === v.what && x.n === v.n)) || v; } } else if (view.made) t = g.ref.t; }
    if (!s.t[t]) throw new Error("gone"); fs = await goTo(s, t, v); if (!fs) throw new Error("gone"); if (!(await write(s, [t])) || (made && row(s, tag.get(made[0].blob).ref)?.f.some((f) => f.gone))) throw new Error("the result here could not be kept");
    await handTo(takes(accept, v) ? location.pathname + location.search : base, fs.map((f) => ({ name: f.name, blob: f })));
  } catch (e) {
    console.warn(e?.message || e); try { was == null ? sessionStorage.removeItem(KEY) : (sessionStorage[KEY] = was); } catch { /* blocked */ }
    fs ||= await filesOf(v).catch(() => null); setTimeout(() => toast(fs ? "This browser has no room to go back here without losing newer work. You can download that version." : "That version is no longer here.", fs && { label: "Download", run: () => fs.forEach((f) => download(f, f.name)) }));
  }
}
/** What a whole result was made of: the files of all its parts. */
const whole = (outs) => ({ ...tag.get(outs[0].blob), from: [...new Set(outs.flatMap((o) => tag.get(o.blob)?.from || []))] });
/** "Earlier versions" on a result. Nothing is written until one is used. */
export async function ofResult(outs, accept) {
  await ready; const s = load() || fresh(), g = whole(outs); let vs;
  if (live(s, g.ref)) vs = views(s, [g.ref]);
  else { const c = structuredClone(s), keep = outs.map((o) => tag.get(o.blob)?.ref), ins = g.from.map((f) => [tag.get(f), tag.get(f)?.ref]); const t = add(c, g, outs, true); trim(c); vs = views(c, [{ t, id: c.t[t].v.at(-1).id }]); if (vs[0]) vs[0].made = 1; outs.forEach((o, i) => { tag.get(o.blob).ref = keep[i]; }); ins.forEach(([x, r], i) => (x ? (x.ref = r) : tag.delete(g.from[i]))); }
  if (!vs.length) return toast("There is no earlier version of this one any more."); await sheet(vs, { fits: (v) => takes(accept, v), use: (view, v) => useHere(view, v, outs, accept) });
}
const one0 = (s, refs) => { const w = [...new Set(refs.map((r) => row(s, r).what.replace(/^The one from /, "")))]; return w.length > 1 ? "other tools" : w[0]; };
/** Under a file that was changed before: "2 changes made. Go back". */
export async function line(api, files, accept) {
  await ready; const s = load(), refs = files.map((f) => tag.get(f)?.ref).filter((r) => live(s, r)), vs = s ? views(s, refs) : [], l = refs.filter((r) => row(s, r).n || row(s, r).of), kept = refs.filter((r) => { const v = row(s, r); return !v.saved && !v.of && (v.born || (v.n && v.f.length === 1)) && !v.f[r.i || 0].gone; }).map((r) => row(s, r).f[r.i || 0]); api.trail?.remove(); files.forEach((f) => { const g = tag.get(f)?.ref, w = row(s, g)?.f[g.i || 0]; if (w) mem.set(w.k, f); }); if (!l.length || !vs.length) { if (kept.length) show(`${kept.length > 1 ? plural(kept.length, "file") : `“${kept[0].name}”`} ${kept.length > 1 ? "are" : "is"} from ${one0(s, refs)}.`, fetchB(kept)); return; }
  const v = row(s, l[0]), one = l.length === 1, text = !one ? `${l.length} of these files were changed before.` : v.of ? `${v.what}. Newer versions are kept.` : `${files.length > 1 ? `“${v.f[l[0].i || 0].name}”: ` : ""}${plural(v.n, "change")} made.`;
  show(text, el("button.lnk", { type: "button", onclick: () => sheet(vs, { note: "Using one opens it here again. What you did on this page and did not save is lost.", fits: (x) => takes(accept, x), use: (view, x) => useHere(view, x, null, accept) }) }, one && v.of ? "See all versions" : "Go back"), kept.length > 0 && fetchB(kept));
  function show(...kids) { const box = (api.trail = el("p.vr-line", {}, el("span", {}, kids.shift()), kids)), by = api.box.nextElementSibling; if (api.box.offsetParent) (by?.matches(".files") ? by : api.box).after(box); else { const p = [...$("#tool").children].find((n) => n.offsetParent); box.classList.add("vr-out"); p?.before(box); } }
}
/** After a reload or the Back button the page is empty. The file that was open here can be opened again. */
export async function offer() {
  await ready; const s = load(), nav = performance.getEntriesByType("navigation")[0]?.type, there = (l) => (l || []).filter((r) => row(s, r) && !row(s, r).f[r.i || 0].gone), of = (r) => row(s, r).f[r.i || 0], busyNow = () => document.body.classList.contains("busy"), refs = busyNow() ? [] : there(s?.at[here()]), made = there(s?.made?.[here()]).map(of); if ((!refs.length && !made.length) || !/^(reload|back_forward)$/.test(nav)) return;
  const f = refs.map(of), again = () => el("button.lnk", { type: "button", onclick: async (e) => {
    const b = e.currentTarget; b.disabled = true; try { const fs = []; for (const [i, x] of f.entries()) { const y = new File([await blobOf(x)], x.name, { type: x.type }); keyed.set(y, x.k); tag.set(y, { ref: refs[i] }); fs.push({ name: x.name, blob: y }); } await handTo(location.pathname + location.search, fs); } catch { toast("It could not be opened again. Choose the file again."); box.remove(); } } }, "Open it again");
  const opened = f.length > 0 && el("p.vr-line.vr-out", {}, el("span", {}, f.length > 1 ? `You had ${f.length} files open here.` : `You had “${f[0].name}” open here.`), again()), box = el("div", {}, opened, made.length > 0 && el("p.vr-line.vr-out", {}, el("span", {}, made.length > 1 ? `You made ${made.length} files here.` : `You made “${made[0].name}” here.`), fetchB(made)));
  $("#tool").prepend(box); if (opened) document.addEventListener("pb-busy", () => busyNow() && opened.remove()); // another file is open now
}
/** handed() got files: note which ones this page has, for offer(). */
export async function arrived(refs) { await ready; const s = load(), l = refs.filter((r) => live(s, r)); if (!s || !here() || !l.length) return; s.at[here()] = l; save(s); }

/* ---------- The desk ---------- */
/** Ties a paper to its list, so that it is found again after a reload. */
export function know(key, f) { const s = load(); if (!s) return; const r = tag.get(f)?.ref; if (live(s, r)) { s.papers[key] = r; save(s); } else if (live(s, s.papers[key])) tag.set(f, { ref: s.papers[key] }); }
export const has = (f) => { const s = load(), r = live(s, tag.get(f)?.ref); return !!r && views(s, [r]).length > 0; };
/** Opens the list of a paper. Gives {files, more: they come beside the paper, not in its place, say} or null. */
export async function choose(f) {
  await ready; const s = load(), r = live(s, tag.get(f)?.ref), vs = r ? views(s, [r]) : []; let got = null; if (r) mem.set(row(s, r).f[r.i || 0].k, f); if (!vs.length) { toast("There is no earlier version of this one any more."); return null; }
  await sheet(vs, { use: async (view, v) => { const files = await goTo(s, view.t, v).catch(() => null); if (!files) return setTimeout(() => toast("That version is no longer here.")); await write(s, [view.t]).catch(() => {}); got = { files, more: view.t !== r.t, say: s.t[view.t].v.at(-1).what + "." }; } }); return got;
}
/** Papers were taken off the desk: their versions go too, unless another paper still has them. all: the desk was cleared, so every version of this tab goes. Gives a function that puts them back. */
export async function forget(ps, all) {
  await ready; const s = load(); if (!s) return null; const gone = {}; if (all) { Object.assign(gone, s.t); s.t = {}; } for (const p of ps) delete s.papers[p.key]; const still = new Set(Object.values(s.papers).map((r) => r.t));
  for (const p of ps) { const t = tag.get(p.f)?.ref?.t, its = [t, ...(s.t[t]?.old || [])]; if (t && !still.has(t)) for (const x of its) if (s.t[x] && !still.has(x)) { gone[x] = s.t[x]; delete s.t[x]; } }
  const l = new Set(Object.values(gone).flatMap((T) => T.v.flatMap((v) => v.f))); for (const f of l) await blobOf(f); await write(s, []);
  return async () => { const n = load() || fresh(); if (n.id !== s.id) return; Object.assign(n.t, gone); await write(n, Object.keys(gone)); for (const p of ps) know(p.key, p.f); };
}
