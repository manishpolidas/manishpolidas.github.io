// My papers: files a person uses again and again, kept in this browser. Off until they start it. Look: mine.css. What a paper is and when it ends is read by mine-read.js.
// IndexedDB pdfbachat-mine, store kv. "meta": {v, lock: null or {n, salt, iv, test}, at}. "d:<id>": {id, name, kind, end, note, size, type, hash, text, at, sug}. "f:<id>": the file.
// With a password both are locked with AES-GCM, as {iv, b}. The key is never stored, so without the password only the number of papers and their size can be seen.
import { $, el, size, plural, uid, stem, zipAll, download, UserError } from "./core.js";
import { dropzone, field, meter, dialog, toast, handTo, busy } from "./ui.js";
import { button, put } from "./kit.js";

const DB = "pdfbachat-mine", ROUNDS = 6e5, MOST = 1e8, IDLE = 6e5, SOON = 90, LIST = "my-papers.json", enc = new TextEncoder(), dec = new TextDecoder();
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
const write = (fn) => inDb("readwrite", (s, stop) => { s.get("meta").onsuccess = (e) => { if (e.target.result?.at !== M?.at) stop(new Changed()); else fn(s); }; });
const keyFor = async (pw, l) => crypto.subtle.deriveKey({ name: "PBKDF2", hash: "SHA-256", salt: l.salt, iterations: l.n }, await crypto.subtle.importKey("raw", enc.encode(pw.normalize("NFC")), "PBKDF2", false, ["deriveKey"]), { name: "AES-GCM", length: 256 }, false, ["encrypt", "decrypt"]);
const shut = async (k, b) => { const iv = rnd(12); return { iv, b: await crypto.subtle.encrypt({ name: "AES-GCM", iv }, k, b) }; }, unshut = (k, x, b) => crypto.subtle.decrypt({ name: "AES-GCM", iv: x.iv }, k, b);
const lockD = async (k, d) => (k ? shut(k, enc.encode(JSON.stringify(d))) : d), lockF = async (k, f) => { if (!k) return new Blob([f], { type: f.type }); const x = await shut(k, await f.arrayBuffer()); return { iv: x.iv, b: new Blob([x.b]) }; };
const readD = async (k, x) => tidy(k ? JSON.parse(dec.decode(await unshut(k, x, x.b))) : x), fileOf = async (d, k = KEY) => { const x = await get("f:" + d.id); if (!x) throw new UserError(`“${d.name}” is not in this browser any more.`); const type = opens(d.name) || d.type; return new File([k ? await unshut(k, x, await x.b.arrayBuffer()) : x], d.name, { type }); };
/** A record as the page needs it, whatever a file from another device brought along. */
function tidy(d) { const t = (v, n) => (typeof v === "string" ? v.slice(0, n) : ""), day = (v) => (/^\d{4}-\d\d-\d\d$/.test(v) ? v : ""); return { id: t(d.id, 60), name: t(d.name, 300) || "Paper", kind: Object.hasOwn(KINDS, d.kind) ? d.kind : "other", end: day(d.end), note: t(d.note, 300), size: +d.size || 0, type: t(d.type, 100), hash: t(d.hash, 64), text: t(d.text, 4e4), at: +d.at || 0, sug: d.sug && day(d.sug.v) ? { v: d.sug.v, say: t(d.sug.say, 60) } : null }; }
/** A new password, or none: every record is written anew, and all of it in one go, so a stop half way changes nothing. */
async function relock(pw, said) {
  const lock = pw ? { n: ROUNDS, salt: rnd(16) } : null, k = pw ? await keyFor(pw, lock) : null, ds = await all("d:", "d;"), out = []; if (k) Object.assign(lock, await shut(k, enc.encode("ok")).then((x) => ({ iv: x.iv, test: x.b })));
  for (const [i, [id, x]] of ds.entries()) { said((i + 0.5) / (ds.length + 1), pw ? "Locking your papers…" : "Taking the lock off…"); const d = await readD(KEY, x); out.push([id, await lockD(k, d)], ["f:" + d.id, await lockF(k, await fileOf(d))]); }
  const meta = { v: 1, lock, at: Date.now() }; await write((s) => { for (const [i, v] of out) s.put(v, i); s.put(meta, "meta"); }); M = meta; KEY = k;
}
async function wipe() { await inDb("readwrite", (s) => s.clear()); M = KEY = null; await new Promise((r) => { const q = indexedDB.deleteDatabase(DB); q.onsuccess = q.onerror = q.onblocked = () => r(); }); }
const full = (e) => (/quota/i.test(e?.name || "") || e?.inner?.name === "QuotaExceededError" ? new UserError("This browser has no room for it. Remove something, or keep fewer large files here.") : e);

/* ---------- The page ---------- */
const dayOf = (n) => [n.getFullYear(), n.getMonth() + 1, n.getDate()].map((x) => String(x).padStart(2, "0")).join("-"), now = () => dayOf(new Date()), nice = (s) => new Date(s + "T00:00").toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric" }), days = (a, b) => Math.round((Date.parse(b) - Date.parse(a)) / 864e5);

async function mount(root) {
  const work = el("div.plate.work.mq-work"), m = meter({ stop: true }); let list = [], kind = "", find = "", busyNow = false, asleep, zone = null, edit = null, had = "", word = null; const on = new Set(); root.append(work); // edit: the paper being changed. had: what the screen reader heard last. word: the message for when the job is over
  const dz = dropzone({ accept: "*", multi: true, raw: true, label: "Add papers", onfiles: (x) => bring(x.map((y) => y.file)) });
  const h2 = (t) => el("h2", { tabindex: "-1" }, t), seen = () => { const y = work.getBoundingClientRect().top; if (y < 0 || y > innerHeight / 2) work.scrollIntoView(); }, first = () => { $("h2", work)?.focus({ preventScroll: true }); seen(); }, show = (...n) => put(work, ...n), run = (...n) => el("section.step.run", {}, ...n);
  /** A message of a job waits until the page is drawn again: only then is it known how high the bar is, and the message must not lie on its button. focusOn: the page moves only for someone who uses the keys. */
  const tell = (...a) => { if (busyNow) return void (word = a); toast(...a); const t = $("#toast"), r = $(".run", work)?.getBoundingClientRect(), y = innerHeight - ($(".botbar")?.offsetHeight || 0); t.style.bottom = r?.height && r.top < y && r.bottom > y - t.offsetHeight - 24 ? `${Math.round(innerHeight - r.top) + 8}px` : ""; }, focusOn = (n) => { n?.focus({ preventScroll: true }); if (n?.matches(":focus-visible")) n.scrollIntoView({ block: "nearest" }); }, row = (id) => $(`[data-f="o${id}"]`, work), goTo = (id) => { const b = row(id); if (!b) return first(); b.focus({ preventScroll: true }); b.closest("li").scrollIntoView({ block: "nearest" }); };
  /** Runs one job at a time and says what went wrong. */
  async function job(fn, again = true) {
    if (busyNow) return; busyNow = true; word = null; work.classList.add("mq-busy"); let r;
    try { r = await fn(); m.done(); } catch (e) { const x = full(e); if (x instanceof Changed) { await open(); tell(x.message); } else await m.fail(x); } busyNow = false; work.classList.remove("mq-busy"); busy(false); if (again && zone) draw(); if (word) tell(...word); return r;
  }
  let last = 0; const rest = () => { last = Date.now(); clearTimeout(asleep); if (KEY) asleep = setTimeout(() => { if (busyNow) return rest(); lockNow("Locked, because nothing was done here for 10 minutes."); }, IDLE); };
  for (const n of ["pointerdown", "keydown"]) root.addEventListener(n, rest);
  function lockNow(say) { KEY = null; list = []; on.clear(); zone = edit = null; find = kind = ""; document.querySelector("dialog.dlg[open]")?.close(); open().then(() => { first(); tell(say); }); }

  /** Looks what is there and shows the page for it. */
  async function open() {
    let meta; try { meta = await get("meta"); } catch (e) { zone = null; return show(el("section.step", {}, h2("Your papers cannot be kept here"), el("p", {}, "This browser does not let the site store files. That happens in private windows, and when storage is switched off."))); }
    if (meta?.at !== M?.at) KEY = null; M = meta || null; if (!M) return begin(); if (M.lock && !KEY) return locked();
    list = []; edit = null; let bad = 0; for (const [, x] of await all("d:", "d;")) try { list.push(await readD(KEY, x)); } catch { bad++; } shelf(bad); rest();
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
    enter([a, b], go); face(); show(el("section.step", {}, h2("Keep the papers you use often"), el("p.mq-lead", {}, "Identity card, certificates, photos: add them once and pick them the next time a form asks. They stay in this browser."), el("div.mq-two", {}, el("div", {}, el("fieldset.mq-ways", { style: { gridTemplateColumns: "none" } }, el("legend", {}, "Do you want a password?"), way(true, "With a password", "Asked each time you open this page. Even the names are hidden."), way(false, "Without a password", "Opens at once. Anyone who uses this browser can see your papers.")), pw, m.box), know)), run(el("p.acts", {}, go)));
  }

  async function locked() {
    zone = null; const fs = await all("f:", "f;"), n = fs.length, p = pwIn("Password", "", "current-password"), go = button("Unlock", () => job(async () => {
      m.set(0.3, "Opening…"); const k = await keyFor(p.i.value, M.lock); try { await unshut(k, M.lock, M.lock.test); } catch { p.i.select(); throw new UserError("That is not the password. Check capital letters and try again."); } KEY = k; await open(); first();
    }, false), ""); enter([p], go);
    show(el("section.step", {}, h2("My papers are locked"), el("div.mq-shut", {}, el("div", {}, el("p.mq-n", {}, `${plural(n, "paper")}, ${size(fs.reduce((a, [, x]) => a + (x.b?.size || x.size || 0), 0))}`), el("p.small", {}, "The names are hidden until you unlock."), n > 0 && el("div.mq-pile", { "aria-hidden": "true" }, Array.from({ length: Math.min(n, 40) }, () => el("i")))),
      el("div", {}, pwBox(p), m.box, el("details.mq-lost.plus", {}, el("summary", {}, "I forgot the password"), el("p", {}, "We cannot open your papers without it. You can only remove them from this browser and start again with your own copies."), button("Remove all and start again", clearAll))))), run(el("p.acts", {}, go)));
  }

  /* ---------- The list ---------- */
  const GLASS = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M10.500 4a6.500 6.500 0 1 0 0 13 6.500 6.500 0 0 0 0-13zM15.500 15.500L20 20"/></svg>';
  function shelf(bad) {
    const q = el("input", { type: "search", placeholder: "Find a paper", "aria-label": "Find a paper", value: find, oninput: () => { find = q.value; draw(); } }), x = el("button.ib.mq-x", { type: "button", "aria-label": "Clear the search", onclick: () => { find = q.value = ""; draw(); q.focus(); } }, "×"), box = el("div.mq-find", {}, q, x); box.insertAdjacentHTML("afterbegin", GLASS);
    zone = { q, x, box, main: el("div"), said: el("p.vh", { role: "status" }), foot: el("section.step.mq-foot"), bar: el("div.mq-line"), run: null }; zone.run = run(zone.bar); zone.run.classList.add("mq-bar"); zone.run.prepend(el("h2", {}, "What to do"));
    show(el("section.step", {}, h2("Your papers"), bad > 0 && el("p.note", {}, `${plural(bad, "paper")} could not be read.`), box, zone.said, dz.box, zone.main), zone.foot, zone.run); draw();
  }
  const hits = () => { const w = flat(find).split(/\s+/).filter(Boolean); return list.map((d) => { if (!w.length) return [d, 0]; const near = flat(`${d.name} ${KINDS[d.kind]} ${d.note}`), deep = near + " " + flat(d.text); return w.every((x) => near.includes(x)) ? [d, 0] : w.every((x) => deep.includes(x)) ? [d, 1] : null; }).filter(Boolean); };
  function draw() {
    if (!zone) return; const act = document.activeElement?.closest?.("[data-f]")?.dataset.f, all = hits(), by = {}; for (const [d] of all) by[d.kind] = (by[d.kind] || 0) + 1; if (kind && !by[kind] && !find) kind = "";
    const v = all.filter(([d]) => !kind || d.kind === kind), t = now(), end = ([a], [b]) => (a.end < b.end ? -1 : 1), is = ([d]) => (!d.end ? 2 : d.end < t ? 0 : days(t, d.end) <= SOON ? 1 : 2), g = [0, 1, 2].map((n) => v.filter((x) => is(x) === n)); g[0].sort(end); g[1].sort(end); g[2].sort(([a], [b]) => a.name.localeCompare(b.name, undefined, { numeric: true }));
    const ids = new Set(list.map((d) => d.id)); for (const i of on) if (!ids.has(i)) on.delete(i); if (edit && !ids.has(edit)) edit = null;
    const group = (l, name, c) => l.length > 0 && el("section.mq-g" + c, {}, el("h3", {}, name, el("span", {}, l.length)), el("ul.mq-list", {}, l.map(([d, deep]) => item(d, deep, t)))), ks = Object.keys(KINDS).filter((k) => by[k] || k === kind), one = (k, name, n) => el("button.btn.ghost.small", { type: "button", "aria-pressed": String(k === kind), "data-f": "k" + k, onclick: () => { kind = k; draw(); } }, name + " ", el("span", {}, n));
    dz.box.classList.toggle("mq-away", list.length > 0); zone.box.hidden = !list.length; zone.x.hidden = !find; const side = zone.main.querySelector(".mq-kinds")?.scrollLeft || 0;
    put(zone.main, !list.length ? null : v.length ? el("div.mq-main", {}, el("div.mq-kinds", { role: "group", "aria-label": "Kind" }, one("", "All", all.length), ks.map((k) => one(k, KINDS[k], by[k] || 0))), el("div", {}, group(g[0], "Ended", ".mq-gone"), group(g[1], "Ends in the next 90 days", ".mq-soon"), group(g[2], g[0].length + g[1].length ? "All other papers" : "All papers", "")))
      : el("div.mq-none", {}, el("b", {}, `No paper matches “${find}”`), el("p", {}, "The search looks at names, notes and the words inside PDFs. A photo or scan is found by its name and note only."), el("p.acts", {}, button(`Show all ${plural(list.length, "paper")}`, () => { find = zone.q.value = kind = ""; draw(); zone.q.focus(); }, ".small"))));
    const k = zone.main.querySelector(".mq-kinds"); if (k) k.scrollLeft = side; const say = find ? (v.length ? `${plural(v.length, "paper")} found` : `No paper matches ${find}`) : ""; if (say !== had) zone.said.textContent = had = say; bar(); foot();
    if (act) focusOn($(`[data-f="${CSS.escape(act)}"]`, work));
  }
  /** A word that was searched for, marked in the name. */
  function marked(s) { const w = find.trim(), i = w ? s.toLowerCase().indexOf(w.toLowerCase()) : -1; return i < 0 ? s : [s.slice(0, i), el("mark", {}, s.slice(i, i + w.length)), s.slice(i + w.length)]; }
  function item(d, deep, t) {
    const n = d.end && days(t, d.end), c = el("input", { type: "checkbox", checked: on.has(d.id), "aria-label": `Tick ${d.name}`, "data-f": "c" + d.id, onchange: () => { toast.off?.(); c.checked ? on.add(d.id) : on.delete(d.id); bar(); } }), sug = d.sug && !d.end && d.sug;
    return el("li", {}, el("div.mq-row", {}, el("label.mq-tick", {}, c), el("button.mq-open", { type: "button", "aria-expanded": String(edit === d.id), "data-f": "o" + d.id, onclick: () => { toast.off?.(); edit = edit === d.id ? null : d.id; draw(); if (edit) $(".mq-ed input", work)?.focus({ preventScroll: true }); $(".mq-ed", work)?.scrollIntoView({ block: "nearest" }); } }, el("span", {}, el("b", {}, el("bdi", {}, marked(d.name))), el("small", {}, [KINDS[d.kind], size(d.size), deep && "found in its text"].filter(Boolean).join(", ")), d.note && el("small", {}, el("bdi", {}, d.note))), el("span.mq-end", {}, d.end && [el("bdi", {}, nice(d.end)), n < 0 ? el("small.mq-late", {}, "Ended") : n <= SOON ? el("small.mq-in", {}, n ? `in ${plural(n, "day")}` : "today") : null]))),
      sug && el("p.mq-sug", {}, el("span", {}, `The paper says it ends on ${nice(sug.v)}. Is that right?`), el("button.lnk", { type: "button", "data-f": "o" + d.id, onclick: () => job(() => keep({ ...d, end: sug.v, sug: null })) }, "Yes, remember it"), el("button.lnk", { type: "button", "data-f": "o" + d.id, onclick: () => job(() => keep({ ...d, sug: null })) }, "No")), edit === d.id && editor(d));
  }
  /** Everything is kept as soon as a field is left. The list is drawn again on Done, so what is being typed stays. */
  function editor(d) {
    const e = extOf(d.name), n = el("input", { type: "text", dir: "auto", maxlength: "200", value: e ? d.name.slice(0, -e.length - 1) : d.name, "data-f": "n" }), k = el("select", { "data-f": "s" }, Object.entries(KINDS).map(([v, t]) => el("option", { value: v }, t))), t = el("input", { type: "date", value: d.end, "data-f": "d" }), o = el("input", { type: "text", dir: "auto", maxlength: "300", value: d.note, "data-f": "t" }), up = el("input.vh", { type: "file", tabindex: "-1", "aria-label": "A newer file", onchange: () => up.files[0] && newer(d, up.files[0]) }); k.value = d.kind;
    const save = async () => { const v = list.find((x) => x.id === d.id); if (!v) return; const w = { ...v, name: n.value.trim() ? n.value.trim() + (e ? "." + e : "") : v.name, kind: k.value, end: t.value, note: o.value.trim() }; if (w.end) w.sug = null; if (["name", "kind", "end", "note"].some((x) => w[x] !== v[x])) await keep(w); }, late = () => (zone.line = (zone.line || Promise.resolve()).then(save).catch(async (e) => { const x = full(e); if (x instanceof Changed) { await open(); toast(x.message); } else await m.fail(x); })); for (const x of [n, k, o]) x.onchange = late; t.onblur = late; zone.save = save;
    return el("div.mq-ed", { role: "group", "aria-label": `Change ${d.name}`, onkeydown: (x) => { if ((x.key === "Escape" || (x.key === "Enter" && x.target.matches("input"))) && !x.isComposing) { x.preventDefault(); done(); } } }, el("div.mq-ed-in", {}, field("Name", n), field("Kind", k), field("Ends on", t, "Leave it empty if it does not end"), field("Note", o, "For you, such as which form it was for"), el("div.mq-file.mq-wide", {}, el("span", {}, `${e.toUpperCase() || "File"}, ${size(d.size)}, added on ${nice(dayOf(new Date(d.at)))}`), el("button.lnk", { type: "button", "data-f": "u", onclick: () => up.click() }, "Put a newer file in its place"), up)),
      el("p.acts", {}, opens(d.name) && button("Open", () => look(d)), button("Put on the desk", () => toDesk([d])), button("Download", () => take([d])), button("Remove", () => drop([d]))));
  }
  const done = () => { const id = edit; return job(async () => { await zone?.line; await zone?.save?.(); edit = null; if (zone) zone.save = null; }).then(() => $(`[data-f="o${id}"]`, work)?.focus()); };
  function bar() {
    const v = list.filter((d) => on.has(d.id)), pick = !edit && v.length > 0; zone.run.classList.toggle("mq-picked", pick); zone.run.hidden = !list.length; if (list.length) zone.run.prepend(m.box); else zone.main.before(m.box); // the bar is not there yet for the first papers
    put(zone.bar, pick && el("p.mq-said", { role: "status" }, el("span", {}, `${v.length} ticked, ${size(v.reduce((a, d) => a + d.size, 0))}`), el("button.lnk", { type: "button", "data-f": "bar", onclick: () => { on.clear(); draw(); } }, "Clear")), el("p.acts", { style: pick ? {} : { flex: "1" } }, edit ? button("Done", done, "") : pick ? [button("Put on the desk", () => toDesk(v), ""), button("Download", () => take(v), ".ghost"), button("Remove", () => drop(v), ".ghost")] : button("Add papers", () => dz.inp.click(), "", { "data-f": "bar" })));
  }
  function foot() {
    const n = list.length; put(zone.foot, h2("In this browser"), el("p.small", {}, `${n ? `${plural(n, "paper")}, ${size(list.reduce((a, d) => a + d.size, 0))}. ` : ""}Kept only here. A browser can delete what it keeps, so keep your own copy too.${KEY ? " Copies you put on the desk are not locked. They are deleted after about an hour." : ""}`), el("p.acts", {}, n > 0 && button("Save a copy of all (ZIP)", backup), list.some((d) => d.end >= now()) && button("End dates to my calendar", dates), KEY && button("Lock now", () => lockNow("Locked.")), button(KEY ? "Change the password" : "Add a password", () => passw(true), undefined, { "data-f": "pw" }), KEY && button("Take the password off", () => passw(false), undefined, { "data-f": "pw" }), button(n ? "Remove all papers" : "Switch My papers off", clearAll, ".ghost.small.mq-all")));
  }

  /* ---------- What can be done ---------- */
  async function look(d) { const t = opens(d.name), w = t && window.open("", "_blank"); await job(async () => { try { const f = await fileOf(d); if (!w) return download(f, d.name); w.opener = null; w.location.href = URL.createObjectURL(new Blob([f], { type: t })); } catch (e) { w?.close(); throw e; } }, false); }
  async function keep(d) { const x = await lockD(KEY, d); await write((s) => s.put(x, "d:" + d.id)); const i = list.findIndex((y) => y.id === d.id); if (i < 0) list.unshift(d); else list[i] = d; }
  async function bring(fs) {
    if (fs.length === 1 && extOf(fs[0].name) === "zip") { const z = await copyIn(fs[0]).catch(() => null); if (z) return z.go && added(z.go); }
    await added(async () => {
      edit = null; const R = await import("./mine-read.js"), twice = [], big = [], odd = []; let n = 0; if (!list.length) navigator.storage?.persist?.().catch(() => {});
      for (const [i, f] of fs.entries()) {
        m.set((i + 0.3) / fs.length, `Reading ${f.name}`); if (f.size > MOST) { big.push(f.name); continue; } let b; try { b = await f.arrayBuffer(); } catch { odd.push(f.name); continue; }
        const hash = hex(await crypto.subtle.digest("SHA-256", b)), was = list.find((d) => d.hash === hash); if (was) { twice.push(was.name); continue; }
        const text = await Promise.resolve(R.textOf(f)).catch(() => ""), sug = R.endDate(text, now()); await add({ id: uid() + uid(), name: f.name, kind: R.kindOf(f.name, text), end: "", note: "", size: f.size, type: f.type, hash, text, at: Date.now() + i, sug: sug && { v: sug.v, say: sug.say } }, f); n++;
      }
      const w = (l) => (l.length === 1 ? `“${l[0]}”` : plural(l.length, "file")), t = [n && `${plural(n, "paper")} added.`, twice.length && `${w(twice)} ${twice.length === 1 ? "is" : "are"} here already.`, big.length && `${w(big)} ${big.length === 1 ? "is" : "are"} over 100 MB, too large to keep here.`, odd.length && `${w(odd)} could not be read.`].filter(Boolean).join(" "); tell(t);
    });
  }
  /** After the first papers the page starts at its top. Later the new paper is shown, wherever its name puts it in the list. */
  async function added(fn) { const was = new Set(list.map((d) => d.id)); await job(fn); if (!zone || !list.some((d) => !was.has(d.id))) return; if (!was.size) return first(); goTo([...work.querySelectorAll(".mq-open")].map((b) => b.dataset.f.slice(1)).find((i) => !was.has(i))); }
  async function add(d, f) { const x = await lockD(KEY, d), y = await lockF(KEY, f); try { await write((s) => { s.put(x, "d:" + d.id); s.put(y, "f:" + d.id); }); } catch (e) { throw full(e); } list.unshift(d); find = zone.q.value = kind = ""; }
  const toDesk = (v) => job(async () => { const fs = []; for (const d of v) fs.push(await fileOf(d)); await handTo(document.documentElement.dataset.base, fs.map((f) => ({ name: f.name, blob: f }))); }, false);
  const take = (v) => job(async () => { if (v.length === 1) return download(await fileOf(v[0]), v[0].name); const o = []; for (const d of v) o.push({ name: d.name, blob: await fileOf(d) }); download((await zipAll(o, "my-papers.zip")).blob, "my-papers.zip"); }, false);
  /** The next passport in the place of the old one: name, kind and note stay, the end date is asked anew. */
  const newer = (d, f) => job(async () => {
    if (f.size > MOST) throw new UserError("That file is over 100 MB, too large to keep here."); const v = list.find((x) => x.id === d.id), e = extOf(f.name), old = extOf(v.name), hash = hex(await crypto.subtle.digest("SHA-256", await f.arrayBuffer())), was = list.find((x) => x.hash === hash); if (was) throw new UserError(`“${was.name}” is that same file.`);
    const R = await import("./mine-read.js"), text = await Promise.resolve(R.textOf(f)).catch(() => ""), sug = R.endDate(text, now()), w = { ...v, name: (old ? v.name.slice(0, -old.length - 1) : v.name) + (e ? "." + e : ""), size: f.size, type: f.type, hash, text, end: "", at: Date.now(), sug: sug && { v: sug.v, say: sug.say } }, x = await lockD(KEY, w), y = await lockF(KEY, f);
    await write((s) => { s.put(x, "d:" + d.id); s.put(y, "f:" + d.id); }); list[list.indexOf(v)] = w; tell("The newer file is in its place. Look at the end date.");
  });
  /** Removed papers can be brought back while the message stands. */
  const drop = async (v) => { const ids = v.map((d) => d.id), l = [...work.querySelectorAll(".mq-open")].map((b) => b.dataset.f.slice(1)), at = l.findIndex((i) => ids.includes(i)), next = [...l.slice(at), ...l.slice(0, at).reverse()].find((i) => !ids.includes(i)), goOn = () => focusOn(row(next) || $("h2", work)); await job(async () => {
    const was = await Promise.all(v.map(async (d) => [d, await get("d:" + d.id), await get("f:" + d.id)])), at = M.at; await write((s) => { for (const d of v) { s.delete("d:" + d.id); s.delete("f:" + d.id); } }); { list = list.filter((d) => !ids.includes(d.id)); if (ids.includes(edit)) edit = null; }
    tell(v.length === 1 ? `“${v[0].name}” is removed.` : `${plural(v.length, "paper")} removed.`, { label: "Undo", run: () => job(async () => { if (M?.at !== at) throw new Changed(); await write((s) => { for (const [d, x, y] of was) { s.put(x, "d:" + d.id); s.put(y, "f:" + d.id); } }); list.push(...v); }).then(() => goTo(ids[0])) });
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
    if (!(await dialog("Remove all papers?", el("p", {}, list.length || (M?.lock && !KEY) ? `${list.length ? plural(list.length, "paper") : "All your papers"} will be gone from this browser for good. Files you have elsewhere are not touched.` : "My papers will be switched off in this browser."), [{ label: "Keep them", value: () => null }, { label: "Remove all", ghost: true, value: () => 1 }]))) return;
    await job(async () => { await wipe(); list = []; on.clear(); zone = edit = null; await open(); first(); tell("All papers are removed."); }, false);
  }

  /* ---------- A copy of everything, and back ---------- */
  const backup = async () => { if (KEY && !(await dialog("Save a copy of all", el("p", {}, "The files in the ZIP are not locked, so that you can open them anywhere. Keep the ZIP in a safe place."), [{ label: "Save it", value: () => 1 }, { label: "Cancel", ghost: true, value: () => null }]))) return; await job(async () => {
    const { packZip } = await import("./own/unzip.js"), parts = [], l = [], names = new Set(); for (const [i, d] of list.entries()) { m.set(i / list.length, "Packing…"); let p, n = 1; do { const e = extOf(d.name), s = e ? d.name.slice(0, -e.length - 1) : d.name; p = `${KINDS[d.kind]}/${s.replace(/[\\/:*?"<>|\u0000-\u001f]/g, "-")}${n > 1 ? ` (${n})` : ""}${e ? "." + e : ""}`; n++; } while (names.has(p.toLowerCase())); names.add(p.toLowerCase()); parts.push({ path: p, blob: await fileOf(d) }); l.push({ path: p, name: d.name, kind: d.kind, end: d.end, note: d.note, at: d.at }); }
    parts.push({ path: LIST, blob: new Blob([JSON.stringify({ app: DB, v: 1, papers: l }, null, 1)], { type: "application/json" }) }); download(await packZip(parts, { progress: (p) => m.set(0.5 + p / 2, "Packing…") }), `my-papers-${now()}.zip`); tell("Saved. Add this ZIP here again to put the papers back.");
  }, false); };
  /** Is this ZIP such a copy? null when it is not: then it is a file like any other. */
  async function copyIn(f) {
    const z = await (await import("./own/unzip.js")).openZip(f), at = z.list.find((x) => x.path === LIST); if (!at || at.size > 5e6) return null; const v = JSON.parse(await (await blobOf(z, at)).text()); if (v?.app !== DB || !Array.isArray(v.papers)) return null; const l = v.papers.slice(0, 5000).filter((p) => p && typeof p === "object" && typeof p.path === "string");
    if (!(await dialog("Put these papers back?", el("p", {}, `This is a saved copy with ${plural(l.length, "paper")}. What is here stays, and papers that are here already are left out.`), [{ label: "Put them back", value: () => 1 }, { label: "Cancel", ghost: true, value: () => null }]))) return {};
    return { async go() {
      const R = await import("./mine-read.js"); let n = 0, twice = 0, lost = 0; for (const [i, p] of l.entries()) {
        m.set(i / l.length, "Putting them back…"); const it = z.list.find((x) => x.path === p.path); if (!it || it.size > MOST) { lost++; continue; } let b; try { b = await blobOf(z, it); } catch { lost++; continue; } const d = tidy({ ...p, id: uid() + uid(), size: b.size, type: opens(String(p.name)) || "", hash: hex(await crypto.subtle.digest("SHA-256", await b.arrayBuffer())), at: +p.at || Date.now() });
        if (list.some((x) => x.hash === d.hash)) { twice++; continue; } const file = new File([b], d.name, { type: d.type }); d.text = await Promise.resolve(R.textOf(file)).catch(() => ""); await add(d, file); n++;
      } tell([`${plural(n, "paper")} put back.`, twice && `${twice} ${twice === 1 ? "was" : "were"} here already.`, lost && `${plural(lost, "paper")} could not be read from the ZIP.`].filter(Boolean).join(" "));
    } };
  }
  const blobOf = async (z, it) => { const r = await z.read(it); return r instanceof Blob ? r : r.blob || new Blob([r.data || r]); };
  const dates = () => job(async () => {
    const { makeIcs } = await import("./calendar.js"), l = list.filter((d) => d.end >= now()).map((d) => ({ id: "mine-" + d.id, n: stem(d.name), w: "", p: "", l: "", e: d.end, c: "" })); download(new Blob([makeIcs(l, { rem: [30, 7, 0], days: true, lang: "en" }, now()).text], { type: "text/calendar" }), "my-papers-dates.ics");
    tell("Open the file to add the dates to your calendar. The names of the papers are in it.");
  }, false);

  await open(); document.addEventListener("visibilitychange", async () => { if (!document.hidden && KEY && !busyNow && Date.now() - last > IDLE) return lockNow("Locked, because nothing was done here for 10 minutes."); if (document.hidden || busyNow || edit || document.querySelector("dialog[open]")) return; const x = await get("meta").catch(() => null), n = zone && (await inDb("readonly", (s) => s.count(IDBKeyRange.bound("d:", "d;"))).catch(() => list.length)); if (!busyNow && ((x?.at ?? 0) !== (M?.at ?? 0) || (zone && n !== list.length))) open(); });
  return { take: (fs) => zone ? bring(fs.map((x) => x.file || x)) : toast("Open My papers first, then add the file again.") };
}
export default { "my-papers": { mount } };
