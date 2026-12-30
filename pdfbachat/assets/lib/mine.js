// My papers: files a person uses again and again, kept in this browser. Off until they start it. Look: mine.css. What a paper is and when it ends is read by mine-read.js.
// IndexedDB pdfbachat-mine, store kv. "meta": {v, lock: null or {n, salt, iv, test}, at}. "d:<id>": {id, name, kind, end, note, size, type, hash, text, at, sug}. "f:<id>": the file.
// "t:<id>": the words of every page for the search, {v, h: hash of the file, n, p: [text of each page], sc: [pages without words], oc: language they were read in}. It is made again when it is missing. "e:<id>:<ms>": an earlier version, {d: its details, f: the file}. meta.saved: when a copy of all was saved last.
// With a password all are locked with AES-GCM, as {iv, b}. The key is never stored, so without the password only the number of papers and their size can be seen.
import { $, el, size, plural, uid, stem, zipAll, download, langSelect, keepLang, UserError } from "./core.js";
import { dropzone, field, meter, dialog, toast, handTo, busy } from "./ui.js";
import { button, put } from "./kit.js";

const DB = "pdfbachat-mine", ROUNDS = 6e5, MOST = 1e8, IDLE = 6e5, SOON = 90, OLDS = 3, OLDMOST = 1.5e8, enc = new TextEncoder(), dec = new TextDecoder();
export const KINDS = { id: "Identity", study: "Education", work: "Work", money: "Money", cover: "Insurance", health: "Health", travel: "Travel", home: "Home and family", other: "Other" };
/** Only these are opened in a tab, always as this type: a web page or a drawing with a program in it would run as part of this site. */
const OPENS = { pdf: "application/pdf", jpg: "image/jpeg", jpeg: "image/jpeg", png: "image/png", webp: "image/webp", gif: "image/gif", txt: "text/plain" }, extOf = (n) => (/\.([^.]+)$/.exec(n)?.[1] || "").toLowerCase(), opens = (n) => (Object.hasOwn(OPENS, extOf(n)) ? OPENS[extOf(n)] : undefined);
const rnd = (n) => crypto.getRandomValues(new Uint8Array(n)), hex = (b) => [...new Uint8Array(b)].map((x) => x.toString(16).padStart(2, "0")).join(""), flat = (s) => String(s).normalize("NFKD").replace(/\p{M}/gu, "").toLowerCase();
class Changed extends UserError { constructor() { super("My papers was changed in another tab. The list was read again, so please repeat this."); } }

/* ---------- The store ---------- */
let M = null, KEY = null; // meta, and the key while it is open
async function inDb(mode, fn) {
  const d = await new Promise((r, j) => { const q = indexedDB.open(DB, 1), late = setTimeout(() => j(new Error("storage did not answer")), 5000); q.onupgradeneeded = () => q.result.createObjectStore("kv"); q.onsuccess = () => { clearTimeout(late); r(q.result); }; q.onerror = () => { clearTimeout(late); j(q.error); }; });
  try { return await new Promise((r, j) => { const t = d.transaction("kv", mode); let q, why; try { q = fn(t.objectStore("kv"), (e) => { why = e; t.abort(); }); } catch (e) { return j(e); } t.oncomplete = () => r(q?.result); t.onabort = t.onerror = (e) => j(why || t.error || e.target.error || new Error("storage is full or blocked")); }); } finally { d.close(); }
}
const get = (k) => inDb("readonly", (s) => s.get(k)), all = async (from, to) => { const r = IDBKeyRange.bound(from, to), [k, v] = await Promise.all([inDb("readonly", (s) => s.getAllKeys(r)), inDb("readonly", (s) => s.getAll(r))]); return k.map((x, i) => [x, v[i]]); };
/** Writes only when nobody changed the password or cleared the store since it was read. */
const write = (fn) => inDb("readwrite", (s, stop) => { s.get("meta").onsuccess = (e) => { if (e.target.result?.at !== M?.at) stop(new Changed()); else fn(s, stop); }; });
const keyFor = async (pw, l) => crypto.subtle.deriveKey({ name: "PBKDF2", hash: "SHA-256", salt: l.salt, iterations: l.n }, await crypto.subtle.importKey("raw", enc.encode(pw.normalize("NFC")), "PBKDF2", false, ["deriveKey"]), { name: "AES-GCM", length: 256 }, false, ["encrypt", "decrypt"]);
const shut = async (k, b) => { const iv = rnd(12); return { iv, b: await crypto.subtle.encrypt({ name: "AES-GCM", iv }, k, b) }; }, unshut = (k, x, b) => crypto.subtle.decrypt({ name: "AES-GCM", iv: x.iv }, k, b);
const lockD = async (k, d) => (k ? shut(k, enc.encode(JSON.stringify(d))) : d), lockF = async (k, f) => { if (!k) return new Blob([f], { type: f.type }); const x = await shut(k, await f.arrayBuffer()); return { iv: x.iv, b: new Blob([x.b]) }; };
const readD = async (k, x) => tidy(k ? JSON.parse(dec.decode(await unshut(k, x, x.b))) : x), fileOf = async (d, k = KEY) => { const x = await get("f:" + d.id); if (!x) throw new UserError(`“${d.name}” is not in this browser any more.`); const type = opens(d.name) || d.type; return new File([k ? await unshut(k, x, await x.b.arrayBuffer()) : x], d.name, { type }); };
const rawD = async (k, x) => (k ? JSON.parse(dec.decode(await unshut(k, x, x.b))) : x), rawF = async (k, x) => (k ? new Blob([await unshut(k, x, await x.b.arrayBuffer())]) : x);
/** A record as the page needs it, whatever a file from another device brought along. */
function tidy(d) { const t = (v, n) => (typeof v === "string" ? v.slice(0, n) : ""), day = (v) => (/^\d{4}-\d\d-\d\d$/.test(v) ? v : ""); return { id: t(d.id, 60), name: t(d.name, 300) || "Paper", kind: Object.hasOwn(KINDS, d.kind) ? d.kind : "other", end: day(d.end), note: t(d.note, 300), size: +d.size || 0, type: t(d.type, 100), hash: t(d.hash, 64), text: t(d.text, 4e4), at: +d.at || 0, ch: +d.ch || 0, sug: d.sug && day(d.sug.v) ? { v: d.sug.v, say: t(d.sug.say, 60) } : null }; }
/** A new password, or none: every record is written anew, and all of it in one go, so a stop half way changes nothing. */
async function relock(pw, said) {
  const lock = pw ? { n: ROUNDS, salt: rnd(16) } : null, k = pw ? await keyFor(pw, lock) : null, ds = await all("d:", "d;"), out = []; if (k) Object.assign(lock, await shut(k, enc.encode("ok")).then((x) => ({ iv: x.iv, test: x.b })));
  for (const [i, [id, x]] of ds.entries()) { said((i + 0.5) / (ds.length + 1), pw ? "Locking your papers…" : "Taking the lock off…"); const d = await readD(KEY, x); out.push([id, await lockD(k, d)], ["f:" + d.id, await lockF(k, await fileOf(d))]); }
  for (const [id, x] of await all("e:", "e;")) out.push([id, { d: await lockD(k, await rawD(KEY, x.d)), f: await lockF(k, await rawF(KEY, x.f)) }]); for (const [id, x] of await all("t:", "t;")) out.push([id, await rawD(KEY, x).then((t) => lockD(k, t), () => undefined)]);
  const meta = { v: 1, lock, at: Date.now(), ...(M?.saved && { saved: M.saved }) }, had = new Set(out.map(([i]) => i)); // a paper that came in from another tab meanwhile would stay under the old lock, so then all is left as it was
  await write((s, stop) => { s.getAllKeys().onsuccess = (e) => { if (e.target.result.some((i) => /^[de]:/.test(i) && !had.has(i))) return stop(new Changed()); for (const [i, v] of out) v === undefined ? s.delete(i) : s.put(v, i); s.put(meta, "meta"); }; }); M = meta; KEY = k;
}
async function wipe() { await inDb("readwrite", (s) => s.clear()); M = KEY = null; await new Promise((r) => { const q = indexedDB.deleteDatabase(DB); q.onsuccess = q.onerror = q.onblocked = () => r(); }); }
const full = (e) => (/quota/i.test(e?.name || "") || e?.inner?.name === "QuotaExceededError" ? new UserError("This browser has no room for it. Remove something, or keep fewer large files here.") : e);
/** For mine-pick.js: the papers in other tools. */
export const kept = { all, get, inDb, keyFor, unshut, readD, fileOf, lockD, lockF, full, MOST };

/* ---------- The page ---------- */
const dayOf = (n) => [n.getFullYear(), n.getMonth() + 1, n.getDate()].map((x) => String(x).padStart(2, "0")).join("-"), now = () => dayOf(new Date()), nice = (s) => new Date(s + "T00:00").toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric" }), days = (a, b) => Math.round((Date.parse(b) - Date.parse(a)) / 864e5);

async function mount(root) {
  const work = el("div.plate.work.mq-work"), m = meter({ stop: true }); let list = [], kind = "", find = "", busyNow = false, asleep, zone = null, edit = null, had = "", word = null, order = "end", only = ""; const on = new Set(), olds = new Map(), words = new Map(), flats = new WeakMap(); root.append(work); // edit: the paper being changed. had: what the screen reader heard last. word: the message for when the job is over. olds: id -> earlier versions, the newest first. words: id -> what the search looks in. order, only: how the list is shown
  const dz = dropzone({ accept: "*", multi: true, raw: true, label: "Add papers", onfiles: (x) => bring(x.map((y) => y.file)) });
  const h2 = (t) => el("h2", { tabindex: "-1" }, t), seen = () => { const y = work.getBoundingClientRect().top; if (y < 0 || y > innerHeight / 2) work.scrollIntoView(); }, first = () => { $("h2", work)?.focus({ preventScroll: true }); seen(); }, show = (...n) => put(work, ...n), run = (...n) => el("section.step.run", {}, ...n);
  /** A message of a job waits until the page is drawn again: only then is it known how high the bar is, and the message must not lie on its button. focusOn: the page moves only for someone who uses the keys. */
  const tell = (...a) => { if (busyNow) return void (word = a); toast(...a); }, focusOn = (n) => { n?.focus({ preventScroll: true }); if (n?.matches(":focus-visible")) n.scrollIntoView({ block: "nearest" }); }, row = (id) => $(`[data-f="o${id}"]`, work), goTo = (id) => { const b = row(id); if (!b) return first(); b.focus({ preventScroll: true }); b.closest("li").scrollIntoView({ block: "nearest" }); };
  /** Runs one job at a time and says what went wrong. */
  async function job(fn, again = true) {
    if (busyNow) return; busyNow = true; word = null; work.classList.add("mq-busy"); let r;
    try { r = await fn(); m.done(); } catch (e) { const x = full(e); if (x instanceof Changed) { await open(); tell(x.message); } else await m.fail(x); } busyNow = false; work.classList.remove("mq-busy"); busy(false); if (again && zone) draw(); if (word) tell(...word); return r;
  }
  let last = 0; const rest = () => { last = Date.now(); clearTimeout(asleep); if (KEY) asleep = setTimeout(() => { if (busyNow) return rest(); lockNow("Locked, because nothing was done here for 10 minutes."); }, IDLE); };
  for (const n of ["pointerdown", "keydown"]) root.addEventListener(n, rest);
  function lockNow(say) { KEY = null; list = []; on.clear(); olds.clear(); words.clear(); zone = edit = null; find = kind = only = ""; document.querySelector("dialog.dlg[open]")?.close(); open().then(() => { first(); tell(say); }); }

  /** Looks what is there and shows the page for it. */
  async function open() {
    let meta; try { meta = await get("meta"); } catch (e) { zone = null; return show(el("section.step", {}, h2("Your papers cannot be kept here"), el("p", {}, "This browser does not let the site store files. That happens in private windows, and when storage is switched off."))); }
    if (meta?.at !== M?.at) KEY = null; M = meta || null; if (!M) return begin(); if (M.lock && !KEY) return locked();
    list = []; edit = null; let bad = 0; for (const [, x] of await all("d:", "d;")) try { list.push(await readD(KEY, x)); } catch { bad++; }
    olds.clear(); for (const [k, x] of await all("e:", "e;")) try { const id = k.slice(2, k.lastIndexOf(":")), o = tidy(await rawD(KEY, x.d)); if (!olds.has(id)) olds.set(id, []); olds.get(id).unshift({ ...o, id, k, off: +k.slice(k.lastIndexOf(":") + 1) }); } catch { /* it is left where it is */ }
    shelf(bad); rest(); catchUp();
  }
  /** Fields for a password, with one tick that shows what is typed. */
  function pwBox(...is) { const c = el("input", { type: "checkbox", onchange: () => is.forEach((x) => (x.i.type = c.checked ? "text" : "password")) }); return el("div.mq-pw", {}, is.map((x) => el("label", {}, x.t, x.hint && el("small", {}, x.hint), x.i)), el("label.mq-see", {}, c, "Show the password")); }
  const pwIn = (t, hint, how = "new-password") => ({ t, hint, i: el("input", { type: "password", autocomplete: how, autocapitalize: "off", spellcheck: "false" }) }), enter = (is, go) => is.forEach((x) => (x.i.onkeydown = (e) => { if (e.key === "Enter" && !e.isComposing) { e.preventDefault(); go.click(); } }));

  function begin() {
    zone = null; let lock = true; const a = pwIn("Password", "At least 6 letters or numbers"), b = pwIn("The same password again"), pw = pwBox(a, b), know = el("ul.mq-know"), way = (v, t, s) => el("label.mq-way", {}, el("input", { type: "radio", name: "mq-w", checked: v, onchange: () => { lock = v; face(); } }), el("span", {}, el("b", {}, t), el("small", {}, s)));
    const go = button("", () => job(async () => {
      const w = lock ? a.i.value : ""; if (lock && [...w].length < 6) { a.i.focus(); throw new UserError("Use at least 6 letters or numbers for the password."); } if (lock && w !== b.i.value) { b.i.focus(); throw new UserError("The two passwords are not the same."); }
      M = null; const l = w ? { n: ROUNDS, salt: rnd(16) } : null, k = w ? await keyFor(w, l) : null; if (k) { const x = await shut(k, enc.encode("ok")); l.iv = x.iv; l.test = x.b; } const meta = { v: 1, lock: l, at: Date.now() };
      await Promise.race([inDb("readwrite", (s) => s.put(new Blob(["a"]), "try")).then(() => inDb("readwrite", (s) => s.delete("try"))), new Promise((_, j) => setTimeout(j, 5000))]).catch((e) => { throw e?.name === "QuotaExceededError" ? e : new UserError("This browser does not let the site store files. That happens in private windows."); }); await write((s) => s.put(meta, "meta")); M = meta; KEY = k; navigator.storage?.persist?.().catch(() => {}); await open(); first();
    }, false), ""), li = (t, s, hard) => el("li" + (hard ? ".mq-hard" : ""), {}, el("b", {}, t), s);
    const face = () => { pw.hidden = !lock; go.textContent = lock ? "Start with a password" : "Start without a password"; put(know, lock && li("A lost password cannot be got back", "We do not have it and cannot reset it. Without it, your papers stay shut.", true), li("Keep your own copy too", "A browser can delete what it keeps: when space is short, when you clear browsing data, or after a long time without a visit."), !lock && li("On a shared computer, use a password", "You can add one later.")); };
    enter([a, b], go); face(); show(el("section.step", {}, h2("Keep the papers you use often"), el("p.mq-lead", {}, "Identity card, certificates, photos: add them once and pick them the next time a form asks. They stay in this browser."), el("p.small", {}, "Do you have a saved copy of My papers? Start first, then add that file here."), el("div.mq-two", {}, el("div", {}, el("fieldset.mq-ways", { style: { gridTemplateColumns: "none" } }, el("legend", {}, "Do you want a password?"), way(true, "With a password", "Asked each time you open this page. Even the names are hidden."), way(false, "Without a password", "Opens at once. Anyone who uses this browser can see your papers.")), pw, m.box), know)), run(el("p.acts", {}, go)));
  }

  async function locked() {
    zone = null; const fs = await all("f:", "f;"), old = (await all("e:", "e;")).reduce((a, [, x]) => a + (x.f?.b?.size || 0), 0), n = fs.length, p = pwIn("Password", "", "current-password"), go = button("Unlock", () => job(async () => {
      m.set(0.3, "Opening…"); const k = await keyFor(p.i.value, M.lock); try { await unshut(k, M.lock, M.lock.test); } catch { p.i.select(); throw new UserError("That is not the password. Check capital letters and try again."); } KEY = k; await open(); first();
    }, false), ""); enter([p], go);
    show(el("section.step", {}, h2("My papers are locked"), el("div.mq-shut", {}, el("div", {}, el("p.mq-n", {}, `${plural(n, "paper")}, ${size(fs.reduce((a, [, x]) => a + (x.b?.size || x.size || 0), old))}`), el("p.small", {}, "The names are hidden until you unlock."), n > 0 && el("div.mq-pile", { "aria-hidden": "true" }, Array.from({ length: Math.min(n, 40) }, () => el("i")))),
      el("div", {}, pwBox(p), m.box, el("details.mq-lost.plus", {}, el("summary", {}, "I forgot the password"), el("p", {}, "We cannot open your papers without it. You can only remove them from this browser and start again with your own copies."), button("Remove all and start again", clearAll))))), run(el("p.acts", {}, go)));
  }

  /* ---------- The list ---------- */
  const GLASS = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M10.500 4a6.500 6.500 0 1 0 0 13 6.500 6.500 0 0 0 0-13zM15.500 15.500L20 20"/></svg>';
  function shelf(bad) {
    const q = el("input", { type: "search", placeholder: "Find a paper", "aria-label": "Find a paper", value: find, oninput: () => { find = q.value; draw(); } }), x = el("button.ib.mq-x", { type: "button", "aria-label": "Clear the search", onclick: () => { find = q.value = ""; draw(); q.focus(); } }, "×"), box = el("div.mq-find", {}, q, x); box.insertAdjacentHTML("afterbegin", GLASS);
    zone = { q, x, box, main: el("div"), copy: el("p.small.mq-copy"), ask: el("p.mq-asks", { hidden: true }), how: el("div.mq-how"), read: el("p.small.mq-read", { hidden: true }), said: el("p.vh", { role: "status" }), foot: el("section.step.mq-foot"), bar: el("div.mq-line"), run: null }; zone.run = run(zone.bar); zone.run.classList.add("mq-bar"); zone.run.prepend(el("h2", {}, "What to do"));
    show(el("section.step", {}, h2("Your papers"), bad > 0 && el("p.note", {}, `${plural(bad, "paper")} could not be read.`), zone.copy, el("div.mq-tools", {}, box, zone.how), zone.ask, zone.said, zone.read, dz.box, zone.main), zone.foot, zone.run); draw();
  }
  /** The papers that fit the search: [paper, null, or {on: the pages the words are on} when they are only in its text]. */
  const flatOf = (d) => { let t = flats.get(d); if (t == null) flats.set(d, (t = [flat(d.text)])); return t; };
  const hits = () => {
    const w = flat(find).split(/\s+/).filter(Boolean); return list.map((d) => {
      if (!w.length) return [d, null]; const near = flat(`${d.name} ${KINDS[d.kind]} ${d.note}`), rest = w.filter((x) => !near.includes(x)), t = words.get(d.id), p = t?.h === d.hash && t.p.length ? t.p : flatOf(d); if (!rest.length) return [d, null]; if (!rest.every((x) => p.some((s) => s.includes(x)))) return null;
      let on = []; p.forEach((s, i) => rest.every((x) => s.includes(x)) && on.push(i + 1)); if (!on.length) on = [...new Set(rest.map((x) => p.findIndex((s) => s.includes(x)) + 1))].sort((a, b) => a - b); return [d, { on: t?.h === d.hash && t.n > 1 ? on : [] }];
    }).filter(Boolean);
  };
  const fits = (d, t) => !only || (only === "soon" ? d.end >= t && days(t, d.end) <= SOON : only === "gone" ? !!d.end && d.end < t : !d.end), monthOf = (s) => new Date(s.slice(0, 7) + "-01T00:00").toLocaleDateString("en-GB", { month: "long", year: "numeric" });
  /** Which papers, and in what order. */
  function how() {
    const sel = (label, l, v, on, f) => el("label", {}, el("span", {}, label), el("select", { "data-f": f, onchange: (e) => { on(e.target.value); draw(); } }, l.map(([k, t]) => el("option", { value: k, selected: k === v }, t)))); zone.how.hidden = list.length < 2 || (list.length < 6 && !only && order === "end"); // a few papers are seen at once
    put(zone.how, sel("Show", [["", "All papers"], ["soon", "Ends in the next 90 days"], ["gone", "Has ended"], ["none", "No end date"]], only, (v) => { only = v; edit = null; }, "w1"), sel("Order", [["end", "What ends first"], ["month", "By month it ends"], ["new", "Newest first"], ["name", "By name"]], order, (v) => (order = v), "w2"));
  }
  function draw() {
    if (!zone) return; const act = document.activeElement?.closest?.("[data-f]")?.dataset.f, t = now(), all = hits().filter(([d]) => fits(d, t)), by = {}; for (const [d] of all) by[d.kind] = (by[d.kind] || 0) + 1; if (kind && !by[kind] && !find) kind = "";
    const v = all.filter(([d]) => !kind || d.kind === kind), end = ([a], [b]) => (a.end < b.end ? -1 : 1), is = ([d]) => (!d.end ? 2 : d.end < t ? 0 : days(t, d.end) <= SOON ? 1 : 2), g = [0, 1, 2].map((n) => v.filter((x) => is(x) === n)); g[0].sort(end); g[1].sort(end); const abc = ([a], [b]) => a.name.localeCompare(b.name, undefined, { numeric: true }); g[2].sort(abc);
    const ids = new Set(list.map((d) => d.id)); for (const i of on) if (!ids.has(i)) on.delete(i); if (edit && !ids.has(edit)) edit = null;
    const group = (l, name, c) => l.length > 0 && el("section.mq-g" + c, {}, el("h3", {}, name, el("span", {}, l.length)), el("ul.mq-list", {}, l.map(([d, deep]) => item(d, deep, t)))), parts = () => {
      if (order === "new") return [group([...v].sort(([a], [b]) => b.at - a.at), "Newest first", "")]; if (order === "name") return [group([...v].sort(abc), "By name", "")];
      if (order === "month") { const m = new Map(); for (const x of v.filter(([d]) => d.end >= t).sort(end)) { const k = x[0].end.slice(0, 7); m.set(k, [...(m.get(k) || []), x]); } return [group(g[0], "Ended", ".mq-gone"), ...[...m].map(([k, l]) => group(l, monthOf(k), ".mq-soon")), group(v.filter(([d]) => !d.end).sort(abc), "No end date", "")]; }
      return [group(g[0], "Ended", ".mq-gone"), group(g[1], "Ends in the next 90 days", ".mq-soon"), group(g[2], g[0].length + g[1].length ? "All other papers" : find.trim() ? "Found" : "All papers", "")];
    }, ks = Object.keys(KINDS).filter((k) => by[k] || k === kind), one = (k, name, n) => el("button.btn.ghost.small", { type: "button", "aria-pressed": String(k === kind), "data-f": "k" + k, onclick: () => { kind = k; draw(); } }, name + " ", el("span", {}, n));
    dz.box.classList.toggle("mq-away", list.length > 0); zone.box.hidden = !list.length; zone.x.hidden = !find; const side = zone.main.querySelector(".mq-kinds")?.scrollLeft || 0;
    how(); put(zone.main, !list.length ? el("p.small", {}, "To put back a saved copy, add its file here, the ZIP or the locked one.") : v.length ? el("div.mq-main" + (ks.length < 2 && !kind ? ".mq-one" : ""), {}, (ks.length > 1 || !!kind) && el("div.mq-kinds", { role: "group", "aria-label": "Kind" }, one("", "All", all.length), ks.map((k) => one(k, KINDS[k], by[k] || 0))), el("div", {}, parts()))
      : el("div.mq-none", {}, el("b", {}, find ? `No paper matches “${find}”` : "No paper here fits"), find && el("p", {}, "The search looks at names, notes and the words inside PDFs, Word files and text files. A photo or scan is found by its name and note, until its words have been read."), el("p.acts", {}, find && scans().length > 0 && button(`Read the words of ${plural(scans().length, "scan")}`, () => readWords(scans()), ".small"), button(`Show all ${plural(list.length, "paper")}`, () => { find = zone.q.value = kind = only = ""; draw(); zone.q.focus(); }, ".small"))));
    const k = zone.main.querySelector(".mq-kinds"); if (k) k.scrollLeft = side; const say = find ? (v.length ? `${plural(v.length, "paper")} found` : `No paper matches ${find}`) : ""; if (say !== had) zone.said.textContent = had = say; bar(); foot(); copyLine(); askLine();
    if (act) focusOn($(`[data-f="${CSS.escape(act)}"]`, work));
  }
  /** Papers whose end date was read and not confirmed. One is asked about in its own row, more of them in one line at the top. */
  const asked = () => list.filter((d) => d.sug && !d.end);
  function askLine() { const n = asked().length; zone.ask.hidden = n < 2; put(zone.ask, n > 1 && el("button.lnk", { type: "button", "data-f": "ask", onclick: ask }, `Check ${n} end dates`), n > 1 && el("span", {}, "Read from your papers.")); }
  /** The dates one after the other. What is answered is kept at once, so it can be left at any time. */
  async function ask() {
    const ids = asked().map((d) => d.id), at = M.at; let n = 0; for (const [i, id] of ids.entries()) {
      const d = list.find((x) => x.id === id); if (!d?.sug || d.end) continue; let own = false; const t = el("input", { type: "date", value: d.sug.v }), f = field("Ends on", t), no = el("p.bad", { role: "alert" }), say = el("p", {}, "The paper says it ends on ", el("b", {}, nice(d.sug.v)), ". Is that right?"); f.hidden = true;
      const v = await dialog(`End date ${i + 1} of ${ids.length}`, el("div.mq-askd", {}, el("p.mq-askn", {}, el("bdi", {}, d.name)), say, f, no, opens(d.name) && el("p", {}, el("button.lnk", { type: "button", onclick: () => look(d) }, "Open the paper"))), [{ label: "Yes, remember it", value: () => (own && !t.value ? ((no.textContent = "Choose a date first."), t.focus(), false) : { end: t.value }) }, { label: "Change it", ghost: true, value: () => { own = true; f.hidden = false; say.hidden = true; const b = [...f.closest("form").querySelectorAll(".acts .btn")]; b[0].textContent = "Remember this date"; b[1].hidden = true; t.focus(); return false; } }, { label: "No end date", ghost: true, value: () => ({ end: "" }) }, { label: "Later", ghost: true, value: () => null }]);
      if (!v || !zone || M?.at !== at) break; const now1 = list.find((x) => x.id === id); if (!now1) continue; let ok = false; await job(async () => { await keep({ ...now1, end: v.end, sug: null }); ok = true; }); if (!ok) break; if (v.end) n++;
    }
    if (!zone) return; if (n) tell(`${plural(n, "end date")} remembered.`); const b = $('[data-f="ask"]', work); focusOn(b || $("h2", work));
  }
  /** A word that was searched for, marked in the name. */
  function marked(s) { const w = find.trim(), i = w ? s.toLowerCase().indexOf(w.toLowerCase()) : -1; return i < 0 ? s : [s.slice(0, i), el("mark", {}, s.slice(i, i + w.length)), s.slice(i + w.length)]; }
  function item(d, deep, t) {
    const n = d.end && days(t, d.end), c = el("input", { type: "checkbox", checked: on.has(d.id), "aria-label": `Tick ${d.name}`, "data-f": "c" + d.id, onchange: () => { toast.off?.(); c.checked ? on.add(d.id) : on.delete(d.id); bar(); } }), sug = d.sug && !d.end && (edit === d.id || asked().length < 2) && d.sug;
    return el("li", {}, el("div.mq-row", {}, el("label.mq-tick", {}, c), el("button.mq-open", { type: "button", "aria-expanded": String(edit === d.id), "data-f": "o" + d.id, onclick: () => { toast.off?.(); edit = edit === d.id ? null : d.id; draw(); if (edit) $(".mq-ed input", work)?.focus({ preventScroll: true }); $(".mq-ed", work)?.scrollIntoView({ block: "nearest" }); } }, el("span", {}, el("b", {}, el("bdi", {}, marked(d.name))), el("small", {}, [KINDS[d.kind], size(d.size), deep && !deep.on.length && "found in its text"].filter(Boolean).join(", ")), d.note && el("small", {}, el("bdi", {}, d.note))), el("span.mq-end", {}, d.end && [el("bdi", {}, nice(d.end)), n < 0 ? el("small.mq-late", {}, "Ended") : n <= SOON ? el("small.mq-in", {}, n ? `in ${plural(n, "day")}` : "today") : null]))),
      deep?.on.length > 0 && el("p.mq-hit", {}, el("span", {}, "In its text:"), deep.on.slice(0, 4).map((n) => el("button.lnk", { type: "button", "data-f": `p${n}-${d.id}`, "aria-label": `Open page ${n} of ${d.name}`, onclick: () => look(d, n) }, `Page ${n}`)), deep.on.length > 4 && el("span", {}, `and ${plural(deep.on.length - 4, "more page")}`)),
      sug && el("p.mq-sug", {}, el("span", {}, `The paper says it ends on ${nice(sug.v)}. Is that right?`), el("button.lnk", { type: "button", "data-f": "o" + d.id, onclick: () => job(() => keep({ ...d, end: sug.v, sug: null })) }, "Yes, remember it"), el("button.lnk", { type: "button", "data-f": "o" + d.id, onclick: () => job(() => keep({ ...d, sug: null })) }, "No")), edit === d.id && editor(d));
  }
  /** Everything is kept as soon as a field is left. The list is drawn again on Done, so what is being typed stays. */
  function editor(d) {
    const e = extOf(d.name), n = el("input", { type: "text", dir: "auto", maxlength: "200", value: e ? d.name.slice(0, -e.length - 1) : d.name, "data-f": "n" }), k = el("select", { "data-f": "s" }, Object.entries(KINDS).map(([v, t]) => el("option", { value: v }, t))), t = el("input", { type: "date", value: d.end, "data-f": "d" }), o = el("input", { type: "text", dir: "auto", maxlength: "300", value: d.note, "data-f": "t" }), up = el("input.vh", { type: "file", tabindex: "-1", "aria-label": "A newer file", onchange: () => up.files[0] && newer(d, up.files[0]) }); k.value = d.kind;
    const save = async () => { const v = list.find((x) => x.id === d.id); if (!v) return; const w = { ...v, name: n.value.trim() ? n.value.trim() + (e ? "." + e : "") : v.name, kind: k.value, end: t.value, note: o.value.trim() }; if (w.end) w.sug = null; if (["name", "kind", "end", "note"].some((x) => w[x] !== v[x])) await keep(w); }, late = () => (zone.line = (zone.line || Promise.resolve()).then(save).catch(async (e) => { const x = full(e); if (x instanceof Changed) { await open(); toast(x.message); } else await m.fail(x); })); for (const x of [n, k, o]) x.onchange = late; t.onblur = late; zone.save = save;
    return el("div.mq-ed", { role: "group", "aria-label": `Change ${d.name}`, onkeydown: (x) => { if ((x.key === "Escape" || (x.key === "Enter" && x.target.matches("input"))) && !x.isComposing) { x.preventDefault(); done(); } } }, el("div.mq-ed-in", {}, field("Name", n), field("Kind", k), field("Ends on", t, "Leave it empty if it does not end"), field("Note", o, "For you, such as which form it was for"), el("div.mq-file.mq-wide", {}, el("span", {}, `${e.toUpperCase() || "File"}, ${size(d.size)}, added on ${nice(dayOf(new Date(d.at)))}`), el("button.lnk", { type: "button", "data-f": "u", onclick: () => up.click() }, "Put a newer file in its place"), up), scanLine(d), before(d)),
      el("p.acts", {}, opens(d.name) && button("Open", () => look(d)), button("Put on the desk", () => toDesk([d])), button("Download", () => take([d])), button("Remove", () => drop([d]))));
  }
  /** Pages the search cannot see into. */
  const scans = () => list.filter((d) => words.get(d.id)?.h === d.hash && words.get(d.id).sc.length), scanLine = (d) => { const t = words.get(d.id), n = t?.h === d.hash ? t.sc.length : 0; if (t?.cut && !n) return el("div.mq-file.mq-wide", {}, el("span", {}, `The search looks at the first ${t.p.length} of ${t.n} pages.`)); return n > 0 && el("div.mq-file.mq-wide", {}, el("span", {}, t.n === 1 ? "The search does not see the words in this picture yet." : `${plural(n, "page")} of ${t.n} ${n === 1 ? "has" : "have"} no words that the search can see.`), el("button.lnk", { type: "button", "data-f": "sc", onclick: () => readWords([d]) }, "Read the words")); };
  function before(d) {
    const l = olds.get(d.id); if (!l?.length) return null; const b = (o, t, fn) => el("button.lnk", { type: "button", "aria-label": `${t}: the version until ${nice(dayOf(new Date(o.off)))}`, onclick: fn }, t);
    return el("div.mq-old.mq-wide", {}, el("h4", {}, `Earlier versions, ${size(l.reduce((a, o) => a + o.size, 0))}`), el("ul", {}, l.map((o) => el("li", {}, el("span", {}, `In use until ${nice(dayOf(new Date(o.off)))}`, el("small", {}, el("bdi", {}, o.name), `, ${size(o.size)}${o.end ? `, ${o.end < now() ? "ended" : "ends"} on ${nice(o.end)}` : ""}`)), el("span.mq-olda", {}, b(o, "Open", () => look(o)), b(o, "Use this again", () => takeBack(d, o)), b(o, "Remove", () => forget(d, o)))))), el("p.small", {}, `The last ${OLDS} are kept.`));
  }
  const done = () => { const id = edit; return job(async () => { await zone?.line; await zone?.save?.(); edit = null; if (zone) zone.save = null; }).then(() => $(`[data-f="o${id}"]`, work)?.focus()); };
  function bar() {
    const v = list.filter((d) => on.has(d.id)), pick = !edit && v.length > 0; zone.run.classList.toggle("mq-picked", pick); zone.run.hidden = !list.length; if (list.length) zone.run.prepend(m.box); else zone.main.before(m.box); // the bar is not there yet for the first papers
    put(zone.bar, pick && el("p.mq-said", { role: "status" }, el("span", {}, `${v.length} ticked, ${size(v.reduce((a, d) => a + d.size, 0))}`), el("button.lnk", { type: "button", "data-f": "bar", onclick: () => { on.clear(); draw(); } }, "Clear")), el("p.acts", { style: pick ? {} : { flex: "1" } }, edit ? button("Done", done, "") : pick ? [button("Put on the desk", () => toDesk(v), ""), button("Download", () => take(v), ".ghost"), button("Remove", () => drop(v), ".ghost")] : button("Add papers", () => dz.inp.click(), "", { "data-f": "bar" })));
  }
  function foot() {
    const n = list.length, o = [...olds.values()].flat(), s = scans().length, room = el("span"), mark = zone.foot; put(mark, h2("In this browser"), el("p.small", {}, `${n ? `${plural(n, "paper")}, ${size([...list, ...o].reduce((a, d) => a + d.size, 0))}${o.length ? `, with ${plural(o.length, "earlier version")}` : ""}. ` : ""}`, room), el("p.small", {}, `Kept only here. A browser can delete what it keeps, so keep your own copy too.${KEY ? " Copies you put on the desk are not locked. They are deleted after about an hour." : ""}`), n > 0 && el("p", {}, saidCopy()), el("p.acts", {}, n > 0 && button("Save a copy of all", () => backup(), undefined, { "data-f": "copy" }), list.some((d) => d.end >= now()) && button("End dates to my calendar", dates), s > 0 && button(`Read the words of ${plural(s, "scan")}`, () => readWords(scans())), KEY && button("Lock now", () => lockNow("Locked.")), button(KEY ? "Change the password" : "Add a password", () => passw(true), undefined, { "data-f": "pw" }), KEY && button("Take the password off", () => passw(false), undefined, { "data-f": "pw" }), button(n ? "Remove all papers" : "Switch My papers off", clearAll, ".ghost.small.mq-all")));
    navigator.storage?.estimate?.().then((e) => { if (!e?.quota || !room.isConnected) return; const left = Math.max(0, e.quota - e.usage), big = (x) => (x < 1e9 ? size(x) : `${(x / 1e9).toFixed(x < 1e10 ? 1 : 0)} GB`); room.textContent = `There is room for about ${big(left)} more.`; }).catch(() => {});
  }
  /* ---------- How old the last copy is ---------- */
  const changed = () => list.filter((d) => Math.max(d.at, d.ch || 0) > (M?.saved || 0)).length, savedOn = () => nice(dayOf(new Date(M.saved)));
  const saidCopy = () => { const n = changed(); return M?.saved ? `Copy last saved on ${savedOn()}.${n ? ` ${plural(n, "paper")} new or changed since then.` : " No paper is new or changed since then."}` : "No copy of your papers was saved yet."; };
  /** One quiet line at the top, only when a copy is worth making. */
  function copyLine() { const n = changed(), old = M?.saved && Date.now() - M.saved > 60 * 864e5, due = list.length > 0 && (M?.saved ? n >= 5 || (n > 0 && old) || n * 2 > list.length : n >= 3); zone.copy.hidden = !due; if (due) put(zone.copy, saidCopy() + " ", el("button.lnk", { type: "button", "data-f": "copy1", onclick: () => backup() }, "Save a copy")); }

  /* ---------- The words of every page ---------- */
  let reading = 0; const keepWords = async (d, t, k = KEY) => { const x = await lockD(k, t); await write((s) => { s.getKey("d:" + d.id).onsuccess = (e) => { if (e.target.result) s.put(x, "t:" + d.id); }; }); words.set(d.id, { h: t.h, n: t.n, sc: t.sc, oc: t.oc, cut: t.cut, p: t.p.map(flat) }); };
  /** Reads what the search needs, one paper after the other, while nothing else is going on: also for papers that were added before the search saw every page. */
  async function catchUp() {
    const me = ++reading, k = KEY, at = M?.at, odd = new Set(), gone = () => me !== reading || !zone || KEY !== k || M?.at !== at, calm = async () => { while (busyNow && !gone()) await new Promise((r) => setTimeout(r, 200)); return !gone(); }, line = zone.read; let R, n = 0, slow = 0;
    for (;;) {
      if (!(await calm())) return; const todo = list.filter((d) => !odd.has(d.id) && words.get(d.id)?.h !== d.hash), d = todo[0]; if (!d) break;
      try {
        const x = await get("t:" + d.id); let t = null; if (x) try { t = await rawD(k, x); } catch { /* under an old lock: it is made again */ }
        if (t?.v === 1 && t.h === d.hash && Array.isArray(t.p) && Array.isArray(t.sc)) { if (!gone()) words.set(d.id, { ...t, p: t.p.map((s) => flat(s)) }); continue; }
        slow ||= Date.now(); R ||= await import("./mine-read.js"); const f = await fileOf(d, k), r = await R.pagesOf(f, (i, of) => { if (gone() || busyNow) return false; if (Date.now() - slow > 1200) { line.hidden = false; line.textContent = `Reading the words of ${plural(todo.length, "paper")}, so that the search finds every page.${of > 60 ? ` Page ${i} of ${of}.` : ""}`; } return true; });
        if (!r) { if (gone()) return; continue; } if (!(await calm())) return; if (list.some((y) => y.id === d.id && y.hash === d.hash)) await keepWords(d, { v: 1, h: d.hash, ...r }, k); n++; if (find && !edit) draw();
      } catch (e) { console.warn(e?.message || e); if (e instanceof Changed) return; odd.add(d.id); }
    }
    line.hidden = true; if (!edit) { if (find) draw(); else foot(); } if (gone()) return; const ids = new Set(list.map((d) => d.id)), lost = (await inDb("readonly", (s) => s.getAllKeys(IDBKeyRange.bound("t:", "t;"))).catch(() => [])).filter((i) => !ids.has(i.slice(2))); if (lost.length) await write((s) => { for (const i of lost) s.getKey("d:" + i.slice(2)).onsuccess = (e) => { if (!e.target.result) s.delete(i); }; }).catch(() => {});
  }
  /** Scans and photos: only when the person asks for it, because it takes a while and needs a language. */
  async function readWords(v) {
    const pages = v.reduce((a, d) => a + (words.get(d.id)?.sc.length || 0), 0), s = langSelect(); if (!(await dialog("Read the words in pictures", el("div", {}, el("p", {}, `${plural(pages, "page")} in ${plural(v.length, "paper")}. This is done on your device and takes a few seconds a page. The search then finds the words. The papers themselves stay as they are.`), field("Language of the papers", s)), [{ label: "Read them", value: () => 1 }, { label: "Cancel", ghost: true, value: () => null }]))) return; const lang = s.value; keepLang(lang);
    await job(async () => {
      const R = await import("./mine-read.js"), empty = [], hurt = []; let n = 0; for (const [i, d] of v.entries()) {
        m.set(i / v.length, `Reading ${d.name}`); let t = await get("t:" + d.id).then((x) => x && rawD(KEY, x)).catch(() => null); if (t?.h !== d.hash) continue; let got = 0; const f = await fileOf(d);
        try { await R.readScan(f, [...t.sc], lang, async (p, s) => { const has = /[\p{L}\p{N}]{2}/u.test(s); if (has) { got++; t = { ...t, oc: lang, p: t.p.map((x, j) => (j === p - 1 ? s : x)), sc: t.sc.filter((x) => x !== p) }; await keepWords(d, t); } }, (a, p) => m.set((i + a) / v.length, `Reading ${d.name}${t.n > 1 ? `, page ${p}` : ""}`)); }
        catch (e) { if (e?.name === "Stopped" || e instanceof Changed || /did not load/.test(e?.message)) throw e; console.warn(e); hurt.push(d.name); continue; }
        if (!got) { empty.push(d.name); continue; } n++; const now1 = list.find((x) => x.id === d.id), all = t.p.join("\n\n").slice(0, 4e4).trim(), g = !now1.end && !now1.sug && R.endDate(all, now()); await keep({ ...now1, text: all, ...(g && { sug: { v: g.v, say: g.say } }) }, false);
      }
      tell([n && `The words of ${plural(n, "paper")} are read. The search finds them now.`, empty.length && `No words were found in ${empty.length === 1 ? `“${empty[0]}”` : plural(empty.length, "paper")}.`, hurt.length && `${hurt.length === 1 ? `“${hurt[0]}”` : plural(hurt.length, "paper")} could not be read.`].filter(Boolean).join(" "));
    });
  }

  /* ---------- What can be done ---------- */
  async function look(d, page = 0) { const t = opens(d.name), w = t && window.open("", "_blank"); await job(async () => { try { const f = d.k ? await oldFile(d) : await fileOf(d); if (!w) return download(f, d.name); w.opener = null; w.location.href = URL.createObjectURL(new Blob([f], { type: t })) + (page > 1 && t === OPENS.pdf ? "#page=" + page : ""); } catch (e) { w?.close(); throw e; } }, false); }
  async function keep(d, mark = true) { if (mark) d = { ...d, ch: Date.now() }; const x = await lockD(KEY, d); await write((s) => s.put(x, "d:" + d.id)); const i = list.findIndex((y) => y.id === d.id); if (i < 0) list.unshift(d); else list[i] = d; }
  /** Is a file with this mark here, as a paper or as an earlier version of one? -> its name, or "" */
  const isHere = (h) => list.find((d) => d.hash === h)?.name || list.find((d) => olds.get(d.id)?.some((o) => o.hash === h))?.name || "";
  async function bring(fs) {
    if (fs.length === 1 && /^(zip|mypapers)$/.test(extOf(fs[0].name))) { const z = await copyIn(fs[0]); if (z) return z.go && added(z.go); }
    await added(async () => {
      edit = null; const R = await import("./mine-read.js"), twice = [], big = [], odd = []; let n = 0, copies = 0; if (!list.length) navigator.storage?.persist?.().catch(() => {});
      for (const [i, f] of fs.entries()) {
        if (extOf(f.name) === "mypapers") { copies++; continue; } m.set((i + 0.3) / fs.length, `Reading ${f.name}`); if (f.size > MOST) { big.push(f.name); continue; } let b; try { b = await f.arrayBuffer(); } catch { odd.push(f.name); continue; }
        const hash = hex(await crypto.subtle.digest("SHA-256", b)), was = isHere(hash); if (was) { twice.push(was); continue; }
        const text = await Promise.resolve(R.textOf(f)).catch(() => ""), sug = R.endDate(text, now()); await add({ id: uid() + uid(), name: f.name, kind: R.kindOf(f.name, text), end: "", note: "", size: f.size, type: f.type, hash, text, at: Date.now() + i, sug: sug && { v: sug.v, say: sug.say } }, f); n++;
      }
      const w = (l) => (l.length === 1 ? `“${l[0]}”` : plural(l.length, "file")), t = [n && `${plural(n, "paper")} added.`, twice.length && `${w(twice)} ${twice.length === 1 ? "is" : "are"} here already.`, big.length && `${w(big)} ${big.length === 1 ? "is" : "are"} over 100 MB, too large to keep here.`, odd.length && `${w(odd)} could not be read.`, copies > 0 && "Add a saved copy of My papers by itself."].filter(Boolean).join(" "); tell(t);
    });
  }
  /** After the first papers the page starts at its top. Later the new paper is shown, wherever its name puts it in the list. */
  async function added(fn) { const was = new Set(list.map((d) => d.id)); await job(fn); if (!zone) return; catchUp(); if (!list.some((d) => !was.has(d.id))) return; if (!was.size) return first(); goTo([...work.querySelectorAll(".mq-open")].map((b) => b.dataset.f.slice(1)).find((i) => !was.has(i))); }
  async function add(d, f, more = []) { const x = await lockD(KEY, d), y = await lockF(KEY, f); try { await write((s) => { s.put(x, "d:" + d.id); s.put(y, "f:" + d.id); for (const [k, v] of more) s.put(v, k); }); } catch (e) { throw full(e); } list.unshift(d); find = zone.q.value = kind = only = ""; }
  const toDesk = (v) => job(async () => { const fs = []; for (const d of v) fs.push(await fileOf(d)); await handTo(document.documentElement.dataset.base, fs.map((f) => ({ name: f.name, blob: f }))); }, false);
  const take = (v) => job(async () => { if (v.length === 1) return download(await fileOf(v[0]), v[0].name); const o = []; for (const d of v) o.push({ name: d.name, blob: await fileOf(d) }); download((await zipAll(o, "my-papers.zip")).blob, "my-papers.zip"); }, false);
  /** The next passport in the place of the old one: name, kind and note stay, the end date is asked anew. */
  const newer = (d, f) => job(async () => {
    if (f.size > MOST) throw new UserError("That file is over 100 MB, too large to keep here."); const v = list.find((x) => x.id === d.id), e = extOf(f.name), old = extOf(v.name), hash = hex(await crypto.subtle.digest("SHA-256", await f.arrayBuffer())), was = list.find((x) => x.hash === hash); if (was) throw new UserError(`“${was.name}” is that same file.`); if (olds.get(d.id)?.some((o) => o.hash === hash)) throw new UserError("That file is one of the earlier versions below. Press Use this again there.");
    const R = await import("./mine-read.js"), text = await Promise.resolve(R.textOf(f)).catch(() => ""), sug = R.endDate(text, now()), w = { ...v, name: (old ? v.name.slice(0, -old.length - 1) : v.name) + (e ? "." + e : ""), size: f.size, type: f.type, hash, text, end: "", at: Date.now(), ch: 0, sug: sug && { v: sug.v, say: sug.say } };
    await swap(v, w, f); tell("The newer file is in its place, and the one before is kept below. Look at the end date.");
  }).then(() => zone && catchUp());
  const oldFile = async (o, k = KEY) => { const x = await get(o.k); if (!x) throw new UserError("That version is not in this browser any more."); return new File([await rawF(k, x.f)], o.name, { type: opens(o.name) || o.type }); };
  /** Puts file f with the details w in the place of paper v, which becomes an earlier version. back: the earlier version that f comes from. The oldest go when they are too many or too large. All in one go. */
  async function swap(v, w, f, back) {
    const off = Math.max(Date.now(), ...(olds.get(v.id) || []).map((o) => o.off + 1)), o = { ...v, text: "", sug: null, id: v.id, k: `e:${v.id}:${off}`, off }, { k, ...od } = o, x = await lockD(KEY, w), y = await lockF(KEY, f), z = { d: await lockD(KEY, od), f: await lockF(KEY, await fileOf(v)) }; let n = 0;
    const l = [o, ...(olds.get(v.id) || []).filter((e) => e !== back)], stay = l.filter((e, i) => (n += e.size) <= OLDMOST && i < OLDS), go = [...l.filter((e) => !stay.includes(e)), back].filter((e) => e && e !== o);
    await write((s) => { s.put(x, "d:" + v.id); s.put(y, "f:" + v.id); s.delete("t:" + v.id); if (stay.includes(o)) s.put(z, k); for (const e of go) s.delete(e.k); }); list[list.indexOf(v)] = w; olds.set(v.id, stay); words.delete(v.id);
  }
  const takeBack = (d, o) => job(async () => {
    const v = list.find((x) => x.id === d.id), f = await oldFile(o), R = await import("./mine-read.js"), text = await Promise.resolve(R.textOf(f)).catch(() => ""); const g = !o.end && R.endDate(text, now()); await swap(v, { ...v, name: o.name, size: f.size, type: o.type, hash: o.hash, text, end: o.end, at: o.at, ch: Date.now(), sug: g ? { v: g.v, say: g.say } : null }, f, o); tell("The earlier version is in use again. The other one is kept below.");
  }).then(() => zone && catchUp());
  const forget = (d, o) => job(async () => {
    const was = await get(o.k), at = M.at; await write((s) => s.delete(o.k)); olds.set(d.id, olds.get(d.id).filter((e) => e !== o)); tell("The earlier version is removed.", { label: "Undo", run: () => job(async () => { if (M?.at !== at) throw new Changed(); await write((s) => s.put(was, o.k)); olds.set(d.id, [...(olds.get(d.id) || []), o].sort((a, b) => b.off - a.off)); }) });
  });
  /** Removed papers can be brought back while the message stands. */
  const drop = async (v) => { const ids = v.map((d) => d.id), l = [...work.querySelectorAll(".mq-open")].map((b) => b.dataset.f.slice(1)), at = l.findIndex((i) => ids.includes(i)), next = [...l.slice(at), ...l.slice(0, at).reverse()].find((i) => !ids.includes(i)), goOn = () => focusOn(row(next) || $("h2", work)); await job(async () => {
    const was = await Promise.all(v.map(async (d) => [d, [["d:" + d.id, await get("d:" + d.id)], ["f:" + d.id, await get("f:" + d.id)], ...(await all("t:" + d.id, "t:" + d.id)), ...(await all(`e:${d.id}:`, `e:${d.id};`))]])), at = M.at; await write((s) => { for (const [, l] of was) for (const [k] of l) s.delete(k); }); { list = list.filter((d) => !ids.includes(d.id)); if (ids.includes(edit)) edit = null; }
    tell(v.length === 1 ? `“${v[0].name}” is removed.` : `${plural(v.length, "paper")} removed.`, { label: "Undo", run: () => job(async () => { if (M?.at !== at) throw new Changed(); await write((s) => { for (const [, l] of was) for (const [k, x] of l) s.put(x, k); }); list.push(...v); }).then(() => goTo(ids[0])) });
  });
    // The message is at the very end of the page, too far for the Tab key in eight seconds: so the focus goes to Undo, and from there to the paper that came after
    const u = word && $("#toast .lnk"); if (!u) return; if (!list.length) seen(); u.focus({ preventScroll: true }); u.onkeydown = (e) => { if (e.key !== "Tab" && e.key !== "Escape") return; e.preventDefault(); if (e.key === "Escape") toast.off(); goOn(); }; setTimeout(() => { const a = document.activeElement; if (a === u || !a || a === document.body) goOn(); }, 8300);
  };
  async function passw(set) {
    if (!set) { if (await dialog("Take the password off?", el("p", {}, "Everyone who uses this browser can then open your papers."), [{ label: "Take it off", value: () => 1 }, { label: "Cancel", ghost: true, value: () => null }])) await job(async () => { await relock("", (p, t) => m.set(p, t)); tell("Your papers have no lock now."); }); return; }
    const a = pwIn("New password", "At least 6 letters or numbers"), b = pwIn("The same password again"), no = el("p.bad", { role: "alert" }), pw = await dialog(KEY ? "Change the password" : "Add a password", el("div", {}, pwBox(a, b), no, el("p.small", {}, "A lost password cannot be got back.")), [{ label: "Save", value: () => { no.textContent = [...a.i.value].length < 6 ? "Use at least 6 letters or numbers." : a.i.value !== b.i.value ? "The two passwords are not the same." : ""; return no.textContent ? false : a.i.value; } }, { label: "Cancel", ghost: true, value: () => null }]);
    if (pw) await job(async () => { await relock(pw, (p, t) => m.set(p, t)); rest(); tell("Your papers are locked with the new password."); });
  }
  async function clearAll() {
    const n = list.length, shutUp = M?.lock && !KEY; if (!n && !shutUp) { if (!(await dialog("Switch My papers off?", el("p", {}, "My papers will be switched off in this browser."), [{ label: "Keep it", value: () => null }, { label: "Switch it off", ghost: true, value: () => 1 }]))) return; } else {
      const c = el("input", { type: "checkbox" }), no = el("p.bad", { role: "alert" }), o = [...olds.values()].flat().length, r = await dialog(n ? `Remove ${n === 1 ? "your paper" : `all ${n} papers`} for good?` : "Remove all papers for good?", el("div", {}, el("p.mq-warn", {}, el("b", {}, "This cannot be undone. "), `${n ? plural(n, "paper") : "All your papers"}${o ? `, ${plural(o, "earlier version")}` : ""} and what you wrote about them will be gone from this browser. Files you have elsewhere are not touched.`), n > 0 && el("p", {}, saidCopy()), el("label.mq-see", {}, c, n === 1 ? "Yes, remove it for good" : "Yes, remove them all for good"), no), [{ label: n === 1 ? "Keep it" : "Keep them", value: () => null }, n > 0 && { label: "Save a copy first", ghost: true, value: () => "copy" }, { label: "Remove for good", ghost: true, value: () => (c.checked ? 1 : ((no.textContent = "Tick the box first, if you are sure."), c.focus(), false)) }].filter(Boolean));
      if (r === "copy") return void ((await backup()) && clearAll()); if (r !== 1) return;
    }
    await job(async () => { await wipe(); list = []; on.clear(); olds.clear(); words.clear(); zone = edit = null; await open(); first(); tell("All papers are removed."); }, false);
  }

  /* ---------- A copy of everything, and back ---------- */
  /** Asks which kind, packs, and remembers the day. -> true when it was saved */
  async function backup() {
    let lock = true; const a = pwIn("Password for the copy", "At least 6 letters or numbers"), b = pwIn("The same password again"), box = pwBox(a, b), no = el("p.bad", { role: "alert" }), face = () => { box.hidden = !lock || !!KEY; no.textContent = ""; }, way = (v, t, s) => el("label.mq-way", {}, el("input", { type: "radio", name: "mq-c", checked: v, onchange: () => { lock = v; face(); } }), el("span", {}, el("b", {}, t), el("small", {}, s))); face();
    const r = await dialog("Save a copy of all", el("div", {}, el("fieldset.mq-ways", { style: { gridTemplateColumns: "none" } }, el("legend.vh", {}, "What kind of copy?"), way(true, "Locked with a password", KEY ? "Opens only on this page, with the password you use here today." : "Opens only on this page, with the password you choose now."), way(false, "Plain ZIP", "Opens anywhere. Anyone who gets the file can read your papers.")), box, no, el("p.small", {}, "One file with every paper, its kind, end date, note and earlier versions. Keep it on another device or a USB stick. To put it back, add it here.")), [{ label: "Save it", value: () => { if (lock && !KEY) { const w = a.i.value; no.textContent = [...w].length < 6 ? "Use at least 6 letters or numbers." : w !== b.i.value ? "The two passwords are not the same." : ""; if (no.textContent) return false; } return { lock, pw: a.i.value }; } }, { label: "Cancel", ghost: true, value: () => null }]); if (!r) return false;
    return !!(await job(async () => {
      m.set(0.01, "Packing…"); const C = await import("./mine-copy.js"), when = Date.now(), names = new Set(), l = [], lost = [], put1 = (dir, name, add = "") => { let p, n = 1; const e = extOf(name), s = (e ? name.slice(0, -e.length - 1) : name).replace(/[\\/:*?"<>|\u0000-\u001f]/g, "-"); do { p = `${dir}/${s}${add}${n > 1 ? ` (${n})` : ""}${e ? "." + e : ""}`; n++; } while (names.has(p.toLowerCase())); names.add(p.toLowerCase()); return p; };
      const plain = ({ name, kind, end, note, at, size, type, hash }) => ({ name, kind, end, note, at, size, type, hash }), whole = async (fn) => { try { await (await fn()).slice(-1).arrayBuffer(); return fn; } catch { return null; } };
      for (const d of [...list].sort((a, b) => a.size - b.size)) { // the small ones first, so that a copy that is cut off still has most of them
        const f = await whole(() => fileOf(d)); if (!f) { lost.push(d.name); continue; } const t = words.get(d.id)?.oc ? await get("t:" + d.id).then((x) => x && rawD(KEY, x)).catch(() => null) : null, old = [];
        for (const o of olds.get(d.id) || []) { const g = await whole(() => oldFile(o)); if (g) old.push({ ...plain(o), off: o.off, ...(!r.lock && { path: put1("Earlier versions", o.name, `, until ${nice(dayOf(new Date(o.off)))}`) }), blob: g }); else lost.push(`${o.name} (earlier version)`); } l.push({ ...plain(d), ...(!r.lock && { path: put1(KINDS[d.kind], d.name) }), blob: f, old, words: t });
      } if (!l.length) throw new UserError("None of the papers could be read, so there is nothing to save.");
      const said = (p) => m.set(p, "Packing…"); let file; if (r.lock) { let k = KEY, lk = M.lock; if (!k) { lk = { n: ROUNDS, salt: rnd(16) }; k = await keyFor(r.pw, lk); const x = await shut(k, enc.encode("ok")); lk.iv = x.iv; lk.test = x.b; } file = await C.lockedCopy(l, k, lk, said); } else file = await C.zipCopy(l, said);
      download(file, `my-papers-${now()}${r.lock ? C.END : ".zip"}`); const meta = { ...M, saved: when }; try { await write((s) => s.put(meta, "meta")); M = meta; } catch (e) { if (e instanceof Changed) throw e; }
      tell(`Saved, ${size(file.size)}. Add this file here again to put the papers back.${lost.length ? ` Not in it, because the browser could not read ${lost.length === 1 ? "it" : "them"}: ${lost.join(", ")}.` : ""}`); return true;
    }));
  }
  /** Is this file such a copy? null when it is not: then it is a file like any other. {}: it is one, and nothing is to be done. */
  async function copyIn(f) {
    let C, c; const is = await job(async () => { C = await import("./mine-copy.js"); const x = await C.openLocked(f); if (x) return { x }; c = await C.openZipCopy(f, KINDS); return c ? { c } : { no: 1 }; }, false); if (!is) return {}; if (is.no) return null;
    if (is.x) { const p = pwIn("Password of the copy", "", "current-password"), no = el("p.bad", { role: "alert" }); c = await dialog("This copy is locked", el("div", {}, el("p", {}, "It opens with the password it was saved with."), pwBox(p), no), [{ label: "Open it", value: async () => { no.textContent = ""; try { const r = await is.x.open(keyFor, p.i.value); if (r) return r; no.textContent = "That is not the password of this copy. Check capital letters and try again."; } catch (e) { no.textContent = e instanceof UserError ? e.message : "This copy could not be opened."; } p.i.select(); return false; } }, { label: "Cancel", ghost: true, value: () => null }]); if (!c) return {}; }
    const r = await job(() => C.check(c, (h) => !!isHere(h), (p) => m.set(p, "Looking at every file…")), false); if (!r) return {}; const n = r.fine.length, names = (l) => `${l.slice(0, 8).join(", ")}${l.length > 8 ? ` and ${l.length - 8} more` : ""}`, w = r.twice.length, h = r.hurt.length;
    const go = await dialog(n ? "Put these papers back?" : "Nothing to put back", el("div", {}, el("p", {}, `${c.made ? `This copy was saved on ${nice(dayOf(new Date(c.made)))}. It has` : "This copy has"} ${plural(c.papers.length, "paper")}.${c.cut ? " The file is cut off or damaged, so not everything in it can be read." : ""}${c.bare ? " Its list is missing, so end dates and notes do not come back." : ""}`), el("ul.mq-sum", {}, n > 0 && el("li", {}, el("b", {}, `${n} to put back`), n === 1 ? "It will be added." : "They will be added."), w > 0 && el("li", {}, el("b", {}, `${w} here already`), w === 1 ? "It stays as it is here." : "They stay as they are here."), h > 0 && el("li.mq-hard", {}, el("b", {}, `${h} damaged`), h === 1 ? "It cannot be put back: " : "They cannot be put back: ", el("bdi", {}, names(r.hurt))), r.old > 0 && el("li.mq-hard", {}, el("b", {}, `${plural(r.old, "earlier version")} damaged`), "Left out."))), n ? [{ label: `Put ${n === 1 ? "it" : `${n} papers`} back`, value: () => 1 }, { label: "Cancel", ghost: true, value: () => null }] : [{ label: "Close", value: () => null }]); if (!go) return {};
    return { async go() {
      const R = await import("./mine-read.js"), blank = !list.length; let done = 0, lost = 0; for (const [i, p] of r.fine.entries()) {
        m.set(i / n, "Putting them back…"); try {
          const b = await c.read(p), d = tidy({ ...p, id: uid() + uid(), size: b.size, type: opens(String(p.name)) || "", text: "", sug: null, ch: 0, at: +p.at || Date.now() }), file = new File([b], d.name, { type: d.type }), more = []; d.text = await Promise.resolve(R.textOf(file)).catch(() => ""); const w = await c.words(p).catch(() => null), o = [];
          if (w?.h === d.hash && w.v === 1 && Array.isArray(w.p) && Array.isArray(w.sc) && w.p.every((x) => typeof x === "string")) { d.text ||= w.p.join("\n\n").slice(0, 4e4).trim(); more.push(["t:" + d.id, await lockD(KEY, w)]); }
          for (const [j, e] of p.old.slice(0, OLDS).entries()) { const eb = await c.read(e), off = Number.isInteger(e.off) && e.off > 0 ? e.off - (p.old.slice(0, j).some((y) => y.off === e.off) ? j : 0) : Date.now() - j, x = { ...tidy({ ...e, id: d.id, size: eb.size, type: opens(String(e.name)) || "", text: "", sug: null }), off }; more.push([`e:${d.id}:${off}`, { d: await lockD(KEY, x), f: await lockF(KEY, eb) }]); o.push({ ...x, k: `e:${d.id}:${off}` }); }
          await add(d, file, more).catch((e) => { throw e instanceof Changed ? e : Object.assign(new Error("store"), { store: true }); }); if (o.length) olds.set(d.id, o); done++;
        } catch (e) { if (e?.name === "Stopped" || e instanceof Changed) throw e; if (e.store) { tell(`${plural(done, "paper")} put back. This browser has no room for the other ${n - done - lost}. The copy is unchanged.`); return; } console.warn(e); lost++; }
      }
      if (blank && c.made && !h && !lost && !M.saved) { const meta = { ...M, saved: c.made }; await write((s) => s.put(meta, "meta")).then(() => (M = meta), () => {}); }
      tell(`${plural(done, "paper")} put back.${lost ? ` ${plural(lost, "paper")} could not be read.` : ""}`);
    } };
  }
  const dates = () => job(async () => {
    const { makeIcs } = await import("./calendar.js"), l = list.filter((d) => d.end >= now()).map((d) => ({ id: "mine-" + d.id, n: stem(d.name), w: "", p: "", l: "", e: d.end, c: "" })); download(new Blob([makeIcs(l, { rem: [30, 7, 0], days: true, lang: "en" }, now()).text], { type: "text/calendar" }), "my-papers-dates.ics");
    tell("Open the file to add the dates to your calendar. The names of the papers are in it.");
  }, false);

  await open(); document.addEventListener("visibilitychange", async () => { if (!document.hidden && KEY && !busyNow && Date.now() - last > IDLE) return lockNow("Locked, because nothing was done here for 10 minutes."); if (document.hidden || busyNow || edit || document.querySelector("dialog[open]")) return; const x = await get("meta").catch(() => null), n = zone && (await inDb("readonly", (s) => s.count(IDBKeyRange.bound("d:", "d;"))).catch(() => list.length)); if (!busyNow && ((x?.at ?? 0) !== (M?.at ?? 0) || (zone && n !== list.length))) open(); });
  return { take: (fs) => zone ? bring(fs.map((x) => x.file || x)) : toast("Open My papers first, then add the file again.") };
}
export default { "my-papers": { mount } };
