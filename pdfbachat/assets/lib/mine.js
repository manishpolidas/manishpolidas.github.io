// My papers: files a person uses again and again, kept in this browser. Off until they start it. Look: mine.css. What a paper is and when it ends is read by mine-read.js.
// IndexedDB pdfbachat-mine, store kv. "meta": {v, lock: null or {n, salt, iv, test}, at}. "d:<id>": {id, name, kind, end, note, size, type, hash, text, at, sug}. "f:<id>": the file.
// With a password both are locked with AES-GCM, as {iv, b}. The key is never stored, so without the password only the number of papers and their size can be seen.
import { $, el, size, plural, uid, stem, zipAll, download, UserError } from "./core.js";
import { dropzone, field, meter, dialog, toast, errorText, handTo } from "./ui.js";
import { button, put } from "./kit.js";

const DB = "pdfbachat-mine", ROUNDS = 6e5, MOST = 1e8, IDLE = 6e5, SOON = 90, LIST = "my-papers.json", enc = new TextEncoder(), dec = new TextDecoder();
export const KINDS = { id: "Identity", study: "Education", work: "Work", money: "Money", cover: "Insurance", health: "Health", travel: "Travel", home: "Home and family", other: "Other" };
/** Only these are opened in a tab, always as this type: a web page or a drawing with a program in it would run as part of this site. */
const OPENS = { pdf: "application/pdf", jpg: "image/jpeg", jpeg: "image/jpeg", png: "image/png", webp: "image/webp", gif: "image/gif", txt: "text/plain" }, extOf = (n) => (/\.([^.]+)$/.exec(n)?.[1] || "").toLowerCase();
const rnd = (n) => crypto.getRandomValues(new Uint8Array(n)), hex = (b) => [...new Uint8Array(b)].map((x) => x.toString(16).padStart(2, "0")).join(""), flat = (s) => String(s).normalize("NFKD").replace(/\p{M}/gu, "").toLowerCase();
class Changed extends UserError { constructor() { super("My papers was changed in another tab. The list was read again, so please repeat this."); } }

/* ---------- The store ---------- */
let M = null, KEY = null; // meta, and the key while it is open
async function inDb(mode, fn) {
  const d = await new Promise((r, j) => { const q = indexedDB.open(DB, 1), late = setTimeout(() => j(new Error("storage did not answer")), 5000); q.onupgradeneeded = () => q.result.createObjectStore("kv"); q.onsuccess = () => { clearTimeout(late); r(q.result); }; q.onerror = () => { clearTimeout(late); j(q.error); }; });
  try { return await new Promise((r, j) => { const t = d.transaction("kv", mode); let q, why; try { q = fn(t.objectStore("kv"), (e) => { why = e; t.abort(); }); } catch (e) { return j(e); } t.oncomplete = () => r(q?.result); t.onabort = t.onerror = () => j(why || t.error || new Error("storage is full or blocked")); }); } finally { d.close(); }
}
const get = (k) => inDb("readonly", (s) => s.get(k)), all = async (from, to) => { const r = IDBKeyRange.bound(from, to), [k, v] = await Promise.all([inDb("readonly", (s) => s.getAllKeys(r)), inDb("readonly", (s) => s.getAll(r))]); return k.map((x, i) => [x, v[i]]); };
/** Writes only when nobody changed the password or cleared the store since it was read. */
const write = (fn) => inDb("readwrite", (s, stop) => { s.get("meta").onsuccess = (e) => { if (e.target.result?.at !== M?.at) stop(new Changed()); else fn(s); }; });
const keyFor = async (pw, l) => crypto.subtle.deriveKey({ name: "PBKDF2", hash: "SHA-256", salt: l.salt, iterations: l.n }, await crypto.subtle.importKey("raw", enc.encode(pw.normalize("NFC")), "PBKDF2", false, ["deriveKey"]), { name: "AES-GCM", length: 256 }, false, ["encrypt", "decrypt"]);
const shut = async (k, b) => { const iv = rnd(12); return { iv, b: await crypto.subtle.encrypt({ name: "AES-GCM", iv }, k, b) }; }, unshut = (k, x, b) => crypto.subtle.decrypt({ name: "AES-GCM", iv: x.iv }, k, b);
const lockD = async (k, d) => (k ? shut(k, enc.encode(JSON.stringify(d))) : d), lockF = async (k, f) => { if (!k) return new Blob([f], { type: f.type }); const x = await shut(k, await f.arrayBuffer()); return { iv: x.iv, b: new Blob([x.b]) }; };
const readD = async (k, x) => tidy(k ? JSON.parse(dec.decode(await unshut(k, x, x.b))) : x), fileOf = async (d, k = KEY) => { const x = await get("f:" + d.id); if (!x) throw new UserError(`“${d.name}” is not in this browser any more.`); const type = OPENS[extOf(d.name)] || d.type; return new File([k ? await unshut(k, x, await x.b.arrayBuffer()) : x], d.name, { type }); };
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
const now = () => { const n = new Date(); return [n.getFullYear(), n.getMonth() + 1, n.getDate()].map((x) => String(x).padStart(2, "0")).join("-"); }, nice = (s) => new Date(s + "T00:00").toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric" }), days = (a, b) => Math.round((Date.parse(b) - Date.parse(a)) / 864e5);
const ends = (e) => { const n = days(now(), e); return n < 0 ? `Ended on ${nice(e)}` : n === 0 ? "Ends today" : n <= SOON ? `Ends in ${plural(n, "day")}, on ${nice(e)}` : `Ends on ${nice(e)}`; };
const secret = (label, hint) => { const i = el("input", { type: "password", autocomplete: "off", autocapitalize: "off", spellcheck: "false" }); return { i, box: field(label, i, hint) }; };

async function mount(root) {
  const work = el("div.plate.work.mq"), m = meter({ stop: true }); let list = [], kind = "", find = "", busyNow = false, asleep, zone = null; const on = new Set(); root.append(work);
  const show = (...n) => { put(work, ...n, el("section.step", {}, m.box)); m.box.hidden = true; }, h2 = (t) => el("h2", { tabindex: "-1" }, t), first = () => $("h2", work)?.focus({ preventScroll: true });
  /** Runs one job at a time and says what went wrong. */
  async function job(fn, again = true) {
    if (busyNow) return; busyNow = true; work.classList.add("mq-busy"); let r;
    try { r = await fn(); m.done(); } catch (e) { const x = full(e); if (x instanceof Changed) { await open(); toast(x.message); } else await m.fail(x); } busyNow = false; work.classList.remove("mq-busy"); if (again && zone) draw(); return r;
  }
  const rest = () => { clearTimeout(asleep); if (KEY) asleep = setTimeout(() => { if (busyNow) return rest(); lockNow("Locked, because nothing was done here for 10 minutes."); }, IDLE); };
  for (const n of ["pointerdown", "keydown"]) root.addEventListener(n, rest);
  function lockNow(say) { KEY = null; list = []; on.clear(); zone = null; find = kind = ""; document.querySelector("dialog.mq-d")?.close(); open().then(() => toast(say)); }

  /** Looks what is there and shows the page for it. */
  async function open() {
    let meta; try { meta = await get("meta"); } catch (e) { zone = null; return show(el("section.step", {}, h2("Your papers cannot be kept here"), el("p", {}, "This browser does not let the site store files. That happens in private windows, and when storage is switched off."))); }
    if (meta?.at !== M?.at) KEY = null; M = meta || null; if (!M) return begin(); if (M.lock && !KEY) return locked();
    list = []; let bad = 0; for (const [, x] of await all("d:", "d;")) try { list.push(await readD(KEY, x)); } catch { bad++; } list.sort((a, b) => b.at - a.at); shelf(bad); rest();
  }

  function begin() {
    zone = null; const a = secret("Password", "At least 6 letters or numbers. Leave it empty to keep papers without a lock."), b = secret("The same again"); b.box.hidden = true; a.i.oninput = () => { b.box.hidden = !a.i.value; go.textContent = a.i.value ? "Start with this password" : "Start without a password"; };
    const go = button("Start without a password", () => job(async () => {
      const pw = a.i.value; if (pw && [...pw].length < 6) { a.i.focus(); throw new UserError("Use at least 6 letters or numbers."); } if (pw !== b.i.value) { b.i.focus(); throw new UserError("The two passwords are not the same."); }
      M = null; const lock = pw ? { n: ROUNDS, salt: rnd(16) } : null, k = pw ? await keyFor(pw, lock) : null; if (k) { const x = await shut(k, enc.encode("ok")); lock.iv = x.iv; lock.test = x.b; } const meta = { v: 1, lock, at: Date.now() };
      await write((s) => s.put(meta, "meta")); M = meta; KEY = k; navigator.storage?.persist?.().catch(() => {}); await open(); first();
    }, false), "");
    for (const x of [a, b]) x.i.onkeydown = (e) => { if (e.key === "Enter" && !e.isComposing) { e.preventDefault(); go.click(); } };
    show(el("section.step", {}, h2("Keep the papers you use again"), el("p", {}, "ID copies, certificates, policies. Find one in a moment, and use it with any tool here."), el("ul.mq-say", {}, ["They stay in this browser on this device. Nothing is uploaded.", "Keep your originals too. A browser can delete what a site has stored, and clearing browser data removes it.", "A lost password cannot be got back, not even by us."].map((t) => el("li", {}, t)))),
      el("section.step", {}, h2("Lock them?"), el("p.small", {}, "Good on a computer that others use too."), el("div.flds", {}, a.box, b.box), el("p.acts", {}, go)));
  }

  async function locked() {
    zone = null; const fs = await all("f:", "f;"), n = fs.length, p = secret("Password"), go = button("Open my papers", () => job(async () => {
      m.set(0.3, "Opening…"); const k = await keyFor(p.i.value, M.lock); try { await unshut(k, M.lock, M.lock.test); } catch { p.i.select(); throw new UserError("That is not the password. Check capitals and spaces."); } KEY = k; await open(); first();
    }, false), ""); p.i.onkeydown = (e) => { if (e.key === "Enter" && !e.isComposing) { e.preventDefault(); go.click(); } };
    show(el("section.step", {}, h2("Your papers are locked"), el("p", {}, `${plural(n, "paper")}, ${size(fs.reduce((a, [, x]) => a + (x.b?.size || x.size || 0), 0))}. Their names can only be seen with your password.`), el("div.flds", {}, p.box), el("p.acts", {}, go, button("I forgot it", forgot))));
  }
  async function forgot() { if (await dialog("Forgot the password?", el("p", {}, "Nobody can open these papers without it. You can only delete them and start again. Your originals elsewhere are not touched."), [{ label: "Keep them", value: () => null }, { label: "Delete them all", ghost: true, value: () => 1 }])) { await wipe(); await open(); first(); } }

  /* ---------- The list ---------- */
  function shelf(bad) {
    const q = el("input", { type: "search", placeholder: "Name, note or words inside", "aria-label": "Search my papers", value: find, oninput: () => { find = q.value; draw(); } });
    zone = { soon: el("div"), kinds: el("div.tools.mq-kinds", { role: "group", "aria-label": "Kinds" }), rows: el("ul.mq-rows"), bar: el("div.mq-bar", { role: "group", "aria-label": "Papers that are ticked", hidden: true }), said: el("p.small", { role: "status" }), q, foot: el("div") };
    const dz = dropzone({ accept: "*", multi: true, raw: true, label: list.length ? "Add papers" : "Add your first papers", onfiles: (x) => bring(x.map((y) => y.file)) });
    show(el("section.step", {}, h2("Your papers"), bad > 0 && el("p.note", {}, `${plural(bad, "paper")} could not be read.`), zone.soon, dz.box, el("div.mq-find", {}, q), zone.kinds, zone.said, zone.rows, zone.bar), zone.foot); draw(); zone.take = (fs) => dz.take(fs);
  }
  const hits = () => { const w = flat(find).split(/\s+/).filter(Boolean); return list.filter((d) => (!kind || d.kind === kind)).map((d) => { if (!w.length) return [d, 0]; const near = flat(`${d.name} ${KINDS[d.kind]} ${d.note}`), deep = near + " " + flat(d.text); return w.every((x) => near.includes(x)) ? [d, 0] : w.every((x) => deep.includes(x)) ? [d, 1] : null; }).filter(Boolean); };
  function draw() {
    if (!zone) return; const has = document.activeElement?.closest?.("[data-f]")?.dataset.f, v = hits(), by = {}; for (const d of list) by[d.kind] = (by[d.kind] || 0) + 1; if (kind && !by[kind]) kind = "";
    const near = list.filter((d) => d.end && days(now(), d.end) <= SOON).sort((a, b) => (a.end < b.end ? -1 : 1));
    put(zone.soon, near.length > 0 && el("div.pp-soon", {}, near.slice(0, 5).map((d) => el("p" + (d.end < now() ? ".pp-g" : ""), {}, el("b", { dir: "auto" }, stem(d.name)), ends(d.end) + ".")), near.length > 5 && el("p", {}, `And ${near.length - 5} more.`)));
    const many = Object.keys(by).length > 1; zone.q.parentNode.hidden = list.length < 4 && !find; put(zone.kinds, many && [["", `All ${list.length}`], ...Object.keys(KINDS).filter((k) => by[k]).map((k) => [k, `${KINDS[k]} ${by[k]}`])].map(([k, t]) => button(t, () => { kind = k; draw(); }, ".ghost.small", { "aria-pressed": String(kind === k), "data-f": "k" + k })));
    const seen = new Set(list.map((d) => d.id)); for (const i of on) if (!seen.has(i)) on.delete(i);
    zone.said.textContent = find ? (v.length ? `${plural(v.length, "paper")} found` : "Nothing found. Words in photos and scans cannot be searched, only the name and note of the paper.") : ""; zone.said.hidden = !find;
    put(zone.rows, ...v.map(([d, deep]) => row(d, deep))); bar(); foot();
    if (has && !zone.q.matches(":focus")) $(`[data-f="${CSS.escape(has)}"]`, work)?.focus({ preventScroll: true });
  }
  function row(d, deep) {
    const c = el("input", { type: "checkbox", checked: on.has(d.id), "aria-label": `Tick ${d.name}`, "data-f": "c" + d.id, onchange: () => { c.checked ? on.add(d.id) : on.delete(d.id); bar(); } }), sug = d.sug && !d.end && d.sug;
    return el("li", {}, el("label", {}, c, el("span", {}, el("b", { dir: "auto" }, d.name), el("i", {}, [KINDS[d.kind], size(d.size), d.end && ends(d.end), deep && "found in its text"].filter(Boolean).join(" · ")), d.note && el("i", { dir: "auto" }, d.note))),
      el("div.mq-do", {}, button(OPENS[extOf(d.name)] ? "Open" : "Download", () => look(d), ".ghost.small", { "aria-label": `Open ${d.name}`, "data-f": "o" + d.id }), button("Change", () => change(d), ".ghost.small", { "aria-label": `Change ${d.name}`, "data-f": "e" + d.id })),
      sug && el("p.mq-sug", {}, `The paper says it ends on ${nice(sug.v)}. `, el("button.lnk", { type: "button", "data-f": "e" + d.id, onclick: () => job(() => keep({ ...d, end: sug.v, sug: null })) }, "Yes, remember it"), el("button.lnk", { type: "button", onclick: () => job(() => keep({ ...d, sug: null })) }, "No")));
  }
  function bar() {
    const v = list.filter((d) => on.has(d.id)); zone.bar.hidden = !v.length; if (!v.length) return put(zone.bar);
    put(zone.bar, el("b", {}, `${v.length} ticked`), button("Put on the desk", () => job(async () => { const fs = []; for (const d of v) fs.push(await fileOf(d)); await handTo(document.documentElement.dataset.base, fs.map((f) => ({ name: f.name, blob: f }))); }), ""), button("Download", () => job(async () => { if (v.length === 1) return download(await fileOf(v[0]), v[0].name); const o = []; for (const d of v) o.push({ name: d.name, blob: await fileOf(d) }); download((await zipAll(o, "my-papers.zip")).blob, "my-papers.zip"); })), button("Remove", () => drop(v)), el("button.lnk", { type: "button", onclick: () => { on.clear(); draw(); } }, "Untick"), KEY && el("p.small", {}, "Copies on the desk are not locked. They are deleted after about an hour."));
  }
  function foot() {
    put(zone.foot, list.length > 0 && el("section.step", {}, h2("Keep them safe"), el("p.small", {}, `${plural(list.length, "paper")}, ${size(list.reduce((a, d) => a + d.size, 0))} in this browser. Save a copy of all of them now and then, and keep it somewhere else.`), el("p.acts", {}, button("Save a copy of all", backup), list.some((d) => d.end >= now()) && button("End dates to my calendar", dates))),
      el("section.step", {}, h2("Settings"), el("p.acts", {}, KEY && button("Lock now", () => lockNow("Locked.")), button(KEY ? "Change the password" : "Lock with a password", () => passw(true)), KEY && button("Take the lock off", () => passw(false)), button("Delete everything", clearAll))));
  }

  /* ---------- What can be done ---------- */
  async function look(d) { const t = OPENS[extOf(d.name)], w = t && window.open("", "_blank"); await job(async () => { try { const f = await fileOf(d); if (!w) return download(f, d.name); w.opener = null; w.location.href = URL.createObjectURL(new Blob([f], { type: t })); } catch (e) { w?.close(); throw e; } }, false); }
  async function keep(d) { const x = await lockD(KEY, d); await write((s) => s.put(x, "d:" + d.id)); const i = list.findIndex((y) => y.id === d.id); if (i < 0) list.unshift(d); else list[i] = d; }
  async function bring(fs) {
    if (fs.length === 1 && extOf(fs[0].name) === "zip") { const z = await copyIn(fs[0]).catch(() => null); if (z) return z.go && job(z.go); }
    await job(async () => {
      const R = await import("./mine-read.js"), twice = [], big = [], odd = []; let n = 0; if (!list.length) navigator.storage?.persist?.().catch(() => {});
      for (const [i, f] of fs.entries()) {
        m.set((i + 0.3) / fs.length, `Reading ${f.name}`); if (f.size > MOST) { big.push(f.name); continue; } let b; try { b = await f.arrayBuffer(); } catch { odd.push(f.name); continue; }
        const hash = hex(await crypto.subtle.digest("SHA-256", b)), was = list.find((d) => d.hash === hash); if (was) { twice.push(was.name); continue; }
        const text = await Promise.resolve(R.textOf(f)).catch(() => ""), sug = R.endDate(text, now()); await add({ id: uid() + uid(), name: f.name, kind: R.kindOf(f.name, text), end: "", note: "", size: f.size, type: f.type, hash, text, at: Date.now() + i, sug: sug && { v: sug.v, say: sug.say } }, f); n++;
      }
      const w = (l) => (l.length === 1 ? `“${l[0]}”` : plural(l.length, "file")), t = [n && `${plural(n, "paper")} added.`, twice.length && `${w(twice)} ${twice.length === 1 ? "is" : "are"} here already.`, big.length && `${w(big)} ${big.length === 1 ? "is" : "are"} over 100 MB, too large to keep here.`, odd.length && `${w(odd)} could not be read.`].filter(Boolean).join(" "); toast(t); $(".drop .btn", work).textContent = "Add papers";
    });
  }
  async function add(d, f) { const x = await lockD(KEY, d), y = await lockF(KEY, f); try { await write((s) => { s.put(x, "d:" + d.id); s.put(y, "f:" + d.id); }); } catch (e) { throw full(e); } list.unshift(d); }
  async function change(d) {
    const e = extOf(d.name), n = el("input", { type: "text", dir: "auto", maxlength: "200", value: e ? d.name.slice(0, -e.length - 1) : d.name }), k = el("select", {}, Object.entries(KINDS).map(([v, t]) => el("option", { value: v }, t))), t = el("input", { type: "date", value: d.end || d.sug?.v || "" }), o = el("input", { type: "text", dir: "auto", maxlength: "300", value: d.note }); k.value = d.kind;
    const p = dialog("Change this paper", el("div.flds", {}, field("Name", n), field("Kind", k), field("Ends on", t, d.sug && !d.end ? "Read in the paper. Check it." : "Leave it empty when it does not end."), field("Note", o)), [{ label: "Save", value: () => ({ name: n.value.trim() ? n.value.trim() + (e ? "." + e : "") : d.name, kind: k.value, end: t.value, note: o.value.trim() }) }, { label: "Remove it", ghost: true, value: () => "no" }, { label: "Cancel", ghost: true, value: () => null }]);
    document.querySelector("dialog.dlg:last-of-type")?.classList.add("mq-d"); const v = await p; if (!v || (M?.lock && !KEY)) return; if (v === "no") return drop([d]); await job(() => keep({ ...d, ...v, sug: null }));
  }
  /** Removed papers can be brought back while the message stands. */
  const drop = (v) => job(async () => {
    const was = await Promise.all(v.map(async (d) => [d, await get("d:" + d.id), await get("f:" + d.id)])), at = M.at; await write((s) => { for (const d of v) { s.delete("d:" + d.id); s.delete("f:" + d.id); } }); list = list.filter((d) => !v.includes(d));
    toast(v.length === 1 ? `“${v[0].name}” is removed.` : `${plural(v.length, "paper")} removed.`, { label: "Undo", run: () => job(async () => { if (M?.at !== at) throw new Changed(); await write((s) => { for (const [d, x, y] of was) { s.put(x, "d:" + d.id); s.put(y, "f:" + d.id); } }); list.push(...v); list.sort((a, b) => b.at - a.at); }) });
  });
  async function passw(set) {
    if (!set) { if (await dialog("Take the lock off?", el("p", {}, "Everyone who uses this browser can then open your papers."), [{ label: "Take it off", value: () => 1 }, { label: "Cancel", ghost: true, value: () => null }])) await job(async () => { await relock("", (p, t) => m.set(p, t)); toast("Your papers have no lock now."); }); return; }
    const a = secret("New password", "At least 6 letters or numbers."), b = secret("The same again"), no = el("p.bad", { role: "alert" }), pw = await dialog(KEY ? "Change the password" : "Lock with a password", el("div", {}, el("div.flds", {}, a.box, b.box), no, el("p.small", {}, "A lost password cannot be got back.")), [{ label: "Lock", value: () => { no.textContent = [...a.i.value].length < 6 ? "Use at least 6 letters or numbers." : a.i.value !== b.i.value ? "The two passwords are not the same." : ""; return no.textContent ? false : a.i.value; } }, { label: "Cancel", ghost: true, value: () => null }]);
    if (pw) await job(async () => { await relock(pw, (p, t) => m.set(p, t)); rest(); toast("Your papers are locked with the new password."); });
  }
  async function clearAll() {
    if (!(await dialog("Delete everything?", el("p", {}, list.length ? `${plural(list.length, "paper")} will be gone from this browser for good. Files you have elsewhere are not touched.` : "My papers will be switched off in this browser."), [{ label: "Keep them", value: () => null }, { label: "Delete everything", ghost: true, value: () => 1 }]))) return;
    await job(async () => { await wipe(); list = []; on.clear(); zone = null; await open(); first(); toast("Everything is deleted."); }, false);
  }

  /* ---------- A copy of everything, and back ---------- */
  const backup = async () => { if (KEY && !(await dialog("Save a copy of all", el("p", {}, "The files in the ZIP are not locked, so that you can open them anywhere. Keep the ZIP in a safe place."), [{ label: "Save it", value: () => 1 }, { label: "Cancel", ghost: true, value: () => null }]))) return; await job(async () => {
    const { packZip } = await import("./own/unzip.js"), parts = [], l = [], names = new Set(); for (const [i, d] of list.entries()) { m.set(i / list.length, "Packing…"); let p, n = 1; do { const e = extOf(d.name), s = e ? d.name.slice(0, -e.length - 1) : d.name; p = `${KINDS[d.kind]}/${s.replace(/[\\/:*?"<>|\u0000-\u001f]/g, "-")}${n > 1 ? ` (${n})` : ""}${e ? "." + e : ""}`; n++; } while (names.has(p.toLowerCase())); names.add(p.toLowerCase()); parts.push({ path: p, blob: await fileOf(d) }); l.push({ path: p, name: d.name, kind: d.kind, end: d.end, note: d.note, at: d.at }); }
    parts.push({ path: LIST, blob: new Blob([JSON.stringify({ app: DB, v: 1, papers: l }, null, 1)], { type: "application/json" }) }); download(await packZip(parts, { progress: (p) => m.set(0.5 + p / 2, "Packing…") }), `my-papers-${now()}.zip`); toast("Saved. Add this ZIP here again to put the papers back.");
  }, false); };
  /** Is this ZIP such a copy? null when it is not: then it is a file like any other. */
  async function copyIn(f) {
    const z = await (await import("./own/unzip.js")).openZip(f), at = z.list.find((x) => x.path === LIST); if (!at || at.size > 5e6) return null; const v = JSON.parse(await (await blobOf(z, at)).text()); if (v?.app !== DB || !Array.isArray(v.papers)) return null; const l = v.papers.slice(0, 5000).filter((p) => p && typeof p === "object" && typeof p.path === "string");
    if (!(await dialog("Put these papers back?", el("p", {}, `This is a saved copy with ${plural(l.length, "paper")}. What is here stays, and papers that are here already are left out.`), [{ label: "Put them back", value: () => 1 }, { label: "Cancel", ghost: true, value: () => null }]))) return {};
    return { async go() {
      const R = await import("./mine-read.js"); let n = 0, twice = 0, lost = 0; for (const [i, p] of l.entries()) {
        m.set(i / l.length, "Putting them back…"); const it = z.list.find((x) => x.path === p.path); if (!it || it.size > MOST) { lost++; continue; } let b; try { b = await blobOf(z, it); } catch { lost++; continue; } const d = tidy({ ...p, id: uid() + uid(), size: b.size, type: OPENS[extOf(String(p.name))] || "", hash: hex(await crypto.subtle.digest("SHA-256", await b.arrayBuffer())), at: +p.at || Date.now() });
        if (list.some((x) => x.hash === d.hash)) { twice++; continue; } const file = new File([b], d.name, { type: d.type }); d.text = await Promise.resolve(R.textOf(file)).catch(() => ""); await add(d, file); n++;
      } list.sort((a, b) => b.at - a.at); toast([`${plural(n, "paper")} put back.`, twice && `${twice} ${twice === 1 ? "was" : "were"} here already.`, lost && `${plural(lost, "paper")} could not be read from the ZIP.`].filter(Boolean).join(" "));
    } };
  }
  const blobOf = async (z, it) => { const r = await z.read(it); return r instanceof Blob ? r : r.blob || new Blob([r.data || r]); };
  const dates = () => job(async () => {
    const { makeIcs } = await import("./calendar.js"), l = list.filter((d) => d.end >= now()).map((d) => ({ id: "mine-" + d.id, n: stem(d.name), w: "", p: "", l: "", e: d.end, c: "" })); download(new Blob([makeIcs(l, { rem: [30, 7, 0], days: true, lang: "en" }, now()).text], { type: "text/calendar" }), "my-papers-dates.ics");
    toast("Open the file to add the dates to your calendar. The names of the papers are in it.");
  }, false);

  await open(); document.addEventListener("visibilitychange", async () => { if (document.hidden || busyNow || document.querySelector("dialog[open]")) return; const x = await get("meta").catch(() => null), n = zone && (await inDb("readonly", (s) => s.count(IDBKeyRange.bound("d:", "d;"))).catch(() => list.length)); if (!busyNow && ((x?.at ?? 0) !== (M?.at ?? 0) || (zone && n !== list.length))) open(); });
  return { take: (fs) => zone ? bring(fs.map((x) => x.file || x)) : toast("Open My papers first, then add the file again.") };
}
export default { "my-papers": { mount } };
