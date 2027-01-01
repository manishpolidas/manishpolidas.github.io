// The parts every tool page is made of. Look: assets/site.css.
import { work, stop } from "./awake.js";
import { stopper, Stopped } from "./stop.js";
import { $, $$, el, intake, tryKey, size, download, zipAll, plural, UserError, stem, uid, shape, coming, trouble, wrongInside, cutOff, cutWords, choices as optionsOf } from "./core.js";

/** Set when this page is a tool inside a ZIP: the host object of zip-room.js. Files then come and go as objects, not through storage. */
export const room = (() => { try { return (typeof window !== "undefined" && window.frameElement?.dataset.room && window.frameElement.room) || null; } catch { return null; } })();

/* ---------- The theme Simple ---------- */
/** simple.js folds what can be left alone. It comes only with that theme, and before a tool is drawn (tool.js waits for it). It hears of three things: "pb-flds" options are there, "pb-fail" something did not work, "pb-out" a result is there. */
const isSimple = () => document.documentElement.dataset.skin === "simple", heard = (n, detail) => typeof document !== "undefined" && document.dispatchEvent(new CustomEvent(n, { detail })); let S1 = null;
export const simple = async () => { if (!S1 && !isSimple()) return; try { S1 ||= await import("./simple.js"); S1.dress(isSimple()); } catch (e) { console.warn(e?.message || e); } };
if (typeof document !== "undefined") { addEventListener("pb-skin", simple); simple(); }

/* ---------- Words for a screen reader ---------- */
const ear = typeof document === "undefined" ? null : el("p.vh", { role: "status" }); if (ear) document.body.append(ear);
export function hear(t) { ear.textContent = ""; setTimeout(() => (ear.textContent = t), 80); }
const adrift = () => !document.activeElement || document.activeElement === document.body;
/** Where the focus goes when what had it is gone: to the next heading or result that can be seen, so that Tab goes on from there. */
export function land(host, want = "h2,h3,.verdict") { if (!adrift()) return; const on = (q) => [...(host?.querySelectorAll(q) || [])].find((x) => x.offsetParent && !x.classList.contains("vh")), n = on(want) || on("[tabindex='0'],button:enabled,input:enabled,select,textarea"); if (!n) return; if (n.matches("h2,h3,div") && !n.hasAttribute("tabindex")) n.tabIndex = -1; n.focus({ preventScroll: true }); }
/** A result is there. The main button was switched off meanwhile and lost the focus, so it goes to the first line of the result, which is then read. Otherwise that line is only said. */
export function tellDone(box) { const v = box.querySelector(".verdict"); if (!v) return; if (adrift()) { v.tabIndex = -1; v.focus({ preventScroll: true }); } else if (v.getAttribute("role") !== "alert") hear([...v.querySelectorAll("b,span:not(.vh)")].map((n) => n.textContent).join(". ")); }

/* ---------- Messages and progress ---------- */
/** Where to say how far a large part of the site is that is just being fetched (coming in core.js): the bar of the job that waits for it, or the place for files. The size goes on without being read out each time. */
const waits = new Set(); let unsay = null;
coming.tell = (what, size, p) => {
  if (!what) { unsay?.(); unsay = null; return; } const w = [...waits].reverse().find((x) => x.txt.isConnected && !x.txt.closest("[hidden]")); if (!w) return; if (unsay && unsay.w !== w) { unsay(); unsay = null; } let n = unsay?.n;
  if (!n?.isConnected) { const t = w.txt.textContent, wide = w.bar?.style.width; n = el("span", { "aria-hidden": "true" }); w.txt.replaceChildren(`Getting ${what}`, n, ". Only this first time."); unsay = () => { if (!n.isConnected) return; w.txt.textContent = t; if (w.bar) w.bar.style.width = wide; }; unsay.w = w; unsay.n = n; }
  n.textContent = ", " + size; if (w.bar) w.bar.style.width = Math.max(2, Math.round(p * 100)) + "%";
};
/** act: {label, run} adds one button, and the message then stays for eight seconds. */
export function toast(msg, act) {
  let t = $("#toast"); if (!t) document.body.append((t = el("div", { id: "toast", role: "status" })));
  const off = () => { t.classList.remove("on"); t.style.bottom = ""; }; t.replaceChildren(...[msg, act && el("button.lnk", { type: "button", onclick: () => { off(); act.run(); } }, act.label)].filter(Boolean));
  // Above the bar with the main button, however high that bar is now, and wherever the phone menu ends
  const y = innerHeight - ($(".botbar")?.offsetHeight || 0), h = t.offsetHeight, b = [...document.querySelectorAll("#tool :is(.run,.dock)")].map((n) => n.getBoundingClientRect()).find((r) => r.height && r.top < y && r.bottom > y - h - 108 && r.top > h + 8); t.style.bottom = b ? `${Math.round(innerHeight - b.top) + 8}px` : "";
  if (act && !toast.once) { toast.once = true; for (const n of ["click", "input", "change"]) document.addEventListener(n, (e) => { if (e.isTrusted && toast.act && !t.contains(e.target) && (n !== "click" || e.target.closest("a,button,label,summary,[role=button]"))) toast.off(); }, true); } // its button would undo a later change, so the message goes at the next one
  toast.act = !!act; toast.off = off; t.classList.add("on"); clearTimeout(toast.t); toast.t = setTimeout(off, act ? 8000 : 4000);
}
/** A file from a page without a result plate: hands it over and says its name and size. */
export const saveAs = (o) => { download(o.blob, o.name); if (!room) toast(`Saved: ${o.name}, ${size(o.blob.size)}`); };
export function dialog(title, body, buttons = [{ label: "Close" }]) {
  toast.off?.(); // it would lie over the question
  return new Promise((done) => {
    let val = null;
    const d = el("dialog.plate.dlg", { "aria-label": title, onclose: () => { d.remove(); done(val); } }, el("form", { method: "dialog", onsubmit: async (e) => { e.preventDefault(); const b = e.submitter?.b || buttons[0]; let v = b.value ? b.value() : null; if (v?.then) v = await v; if (v === false || !d.open) return; val = v; d.close(); } }, el("h2", {}, title), body, el("p.acts", {}, buttons.map((b) => { const n = el("button.btn" + (b.ghost ? ".ghost" : ""), { type: "submit" }, b.label); n.b = b; return n; }))));
    document.body.append(d); d.showModal();
  });
}
export async function askPassword(name, bad) {
  const i = el("input", { type: "password", autocomplete: "off", "aria-label": "Password", placeholder: "Password" });
  return dialog("This PDF is locked", el("div", {}, el("p", {}, `Enter the password for “${name}”. It is used on this device only.`), bad && el("p.bad", {}, "That password did not work."), i), [{ label: "Open", value: () => i.value }, { label: "Leave it out", ghost: true, value: () => null }]);
}
/** A part of the site did not load: the file is not to blame. parts.online: set by offline.js, says whether the site answers. */
export const parts = { text: "A part of this tool could not be loaded. Your file is fine. Connect to the internet and try again.", online: null, last: null };
const OWNNET = /did(?: not|n’t|n't) (?:load|start)\b.*connection/i, lost = (e) => (e instanceof UserError ? OWNNET.test(e.message) : /dynamically imported module|importing a module script|module script failed|fake worker failed|^Failed to fetch|^NetworkError when|^Load failed$|^network error$|^network connection was lost|error in input stream|^Error in body stream/i.test(e?.message || ""));
const OLDER = /does not provide an export|importing binding name|ambiguous indirect export|doesn.t provide an export/i;
addEventListener("click", (e) => { const b = e.isTrusted && e.target.closest?.("#tool button"); if (b && !b.closest(".fx,.ofl")) parts.last = b; }, true);
/** "Try again" for a part that did not load. again: what to do, else the last button of the tool is pressed once more. */
function retry(again, before) {
  if (before) { const n = retry(again); parts.online?.().then((on) => on && n.replaceChildren(el("span.small", { role: "status" }, "There is internet now, but the part is still missing. Reload the page and choose your file again."), el("button.btn.ghost.small.fx-b", { type: "button", onclick: () => location.reload() }, "Reload the page"))); return n; } // the browser remembers that the part was missing, and only a fresh page helps
  const say = el("span.small", { role: "status" }), b = el("button.btn.ghost.small.fx-b", { type: "button", onclick: async () => {
    b.disabled = true; say.textContent = "Looking for the internet"; const on = !parts.online || (await parts.online()); b.disabled = false;
    if (!on) { say.textContent = "Still no internet."; return b.focus(); }
    if (again?.isConnected === false || again?.disabled) { say.textContent = "There is internet now. Do the last step again."; return; }
    retry.at = Date.now(); again?.click ? again.click() : again ? again() : (say.textContent = "There is internet now. Do the last step again.");
  } }, "Try again"); return el("div.fx", {}, b, say);
}
const again2 = () => Date.now() - (retry.at || 0) < 90000;
export function errorText(e) {
  if (lost(e) && !(e instanceof UserError)) { console.warn(e); return parts.text; }
  if (e instanceof UserError || e?.name === "UserError") return e.message;
  console.error(e);
  if (OLDER.test(e?.message)) return "This page is older than the site, which was changed meanwhile. Your file is fine. Reload the page, then choose the file again.";
  if (/memory|allocation|too large/i.test(e?.message)) return "This device ran out of memory. Try fewer pages or a lower quality.";
  return "That did not work on this file. " + (e?.message ? `(${String(e.message).slice(0, 160)})` : "");
}
/** One question for all locked files of a batch. test(item, password) says if it opened. It ends when all are open or the rest is left out. */
async function askMany(locked, test) {
  const all = locked.length, i = el("input", { type: "password", id: "pw-" + uid(), autocomplete: "off", autocapitalize: "none", spellcheck: "false" }), files = el("ul.pw-names", { "aria-label": "Locked files" }), say = el("p.pw-say", { role: "status" });
  const eye = el("button.btn.ghost.small", { type: "button", "aria-pressed": "false", onclick: () => { const on = i.type === "password"; i.type = on ? "text" : "password"; eye.setAttribute("aria-pressed", String(on)); } }, "Show password");
  const more = el("button.lnk.pw-more", { type: "button", onclick: () => { files.classList.add("on"); more.hidden = true; } });
  const body = el("div.pw", {}, el("p.small", {}, "Used on this device only, and forgotten when you close the page."), say, el("div.pw-two", {}, el("div", {}, el("label", { for: i.id }, "Password"), i, eye), el("div", {}, files, more)));
  let left = locked, trying = false;
  const draw = () => {
    const n = left.length, d = body.closest("dialog"), [go, no] = d.querySelectorAll(".acts .btn"), t = all === n ? `${n} files are locked` : n === 1 ? "1 file is still locked" : `${n} files are still locked`;
    d.setAttribute("aria-label", t); d.querySelector("h2").textContent = t; go.textContent = n === 1 ? "Try on this file" : n === all ? `Try on all ${n}` : `Try on these ${n}`; no.textContent = n === 1 ? "Skip this file" : "Leave them out";
    files.replaceChildren(...left.map((x) => el("li", {}, x.f.name))); more.textContent = `Show all ${n} names`; more.hidden = n < 4 || files.classList.contains("on");
  };
  const tell = (t, bad) => { say.textContent = t; say.classList.toggle("bad", !!bad); };
  async function go() {
    if (trying) return false; const pw = i.value; if (!pw) { tell("Type the password first.", true); i.focus(); return false; }
    trying = true; const d = body.closest("dialog"), was = left.length, rest = []; let k = 0, odd = 0; i.readOnly = true;
    for (const x of left) { if (!d.open) { rest.push(x); continue; } tell(`Trying file ${++k} of ${was}. Opened ${all - was + k - 1 - rest.length - odd} of ${all}.`); const r = await test(x, pw); if (r === false) rest.push(x); else if (r === null) odd++; }
    const got = was - rest.length - odd; left = rest; trying = false; i.readOnly = false; if (!left.length || !d.open) return true;
    draw(); tell([got ? `${got} opened. ${left.length === 1 ? "1 needs" : left.length + " need"} another password.` : left.length === 1 ? "That password did not open it. Check capitals and spaces." : "That password opened none of them. Check capitals and spaces.", odd && `${odd} could not be opened at all.`].filter(Boolean).join(" "), !got); if (got) i.value = ""; i.focus(); i.select(); return false;
  }
  const p = dialog("Locked files", body, [{ label: "Try", value: go }, { label: "Leave them out", ghost: true, value: () => null }]); body.closest("dialog").classList.add("pw-dlg"); draw(); i.focus(); await p; i.value = "";
}

/* ---------- Earlier versions of a file: versions.js, loaded only when there is something to keep or show ---------- */
/** File or result -> {ref: its place in a list} or {from: the files it was made of, tool, did, saved}. Only in memory. */
export const tag = new WeakMap(); const opens = new Map(); let known = false;
export const vers = (go) => { try { if (!go && !sessionStorage["pb-versions"]) return Promise.resolve(null); } catch { return Promise.resolve(null); } return import("./versions.js").catch(() => null); };
/** Notes what results were made of. With several boxes for files on a page, the one that holds PDFs counts. outs: [{of: files, when each came from its own}], o: {did: "Deleted pages 4 to 6", note, pages} */
function made(outs, o = {}) {
  const ls = [...opens.values()].filter((l) => l.length), pdf = ls.filter((l) => l.some((x) => x.pdf)), all = (pdf.length === 1 ? pdf : ls).flat().map((x) => x.file), at = Date.now();
  for (const x of outs) if (!tag.has(x.blob)) tag.set(x.blob, { from: x.of || all, at, id: HERE(), path: location.pathname, tool: $("h1")?.dataset.n || $("h1")?.textContent || "", did: x.did || o.did, note: o.note, pages: o.pages });
}
/** Blobs that were handed over: downloaded, shared, written to a folder or passed on. unsaved.js comes with the first result and adds watch, gone and say. */
export const took = new WeakSet(); if (!room) download.room = (blob) => { took.add(blob); tell2([{ blob }]); };
/** The results on the page, and how each file left it. Their first line says "Ready" until the files are taken, then "Downloaded", "Shared" and so on. */
const shown = new Set(), tell2 = (outs, word = "Downloaded") => { for (const b of shown) b.isConnected ? b.taken?.(outs, word) : shown.delete(b); };
export const filesOpen = () => [...opens.values()].flat().map((x) => x.file);
export const wasSaved = (outs, word) => { tell2(outs, word); for (const x of outs) { took.add(x.blob); const g = tag.get(x.blob); if (!g) continue; g.saved = 1; if (g.ref) vers().then((V) => V?.saved(g.ref)); } };

/* ---------- A way out of an error ---------- */
const HERE = () => $("#tool")?.dataset.tool || "", BASE = () => document.documentElement.dataset.base || "/", help = () => import("./fix.js").catch(() => null);
export const takesKind = (accept, f) => accept === "*" || accept.split(",").some((a) => { a = a.trim(); return a.startsWith(".") ? f.name.toLowerCase().endsWith(a) : a.endsWith("/*") ? !!f.type?.startsWith(a.slice(0, -1)) : f.type === a; });
// open: what the page holds now, for messages that name no file. from: the tool that sent a file here to be mended. mended: file name -> tools that already worked on it.
let open = null, from = null; const mended = {};
/** The button of an answer from fix.js. x: {others() Files that go along, at: place among them, multi, takes, unsaved: text to agree to first, set(id, value)} */
function wayOut(r, x) { return el("button.btn.ghost.small.fx-b", { type: "button", onclick: (e) => follow(r, x, e.currentTarget) }, r.label); }
async function follow(r, x, b) {
  if (r.run) return r.run(); if (r.set) return x.set(...r.set);
  if (x.unsaved && !(await dialog("Leave this page?", el("p", {}, x.unsaved), [{ label: r.label, value: () => true }, { label: "Stay here", ghost: true }]))) return;
  const rest = r.back ? x.others?.() || [] : [], back = r.back && { to: location.pathname, name: $("h1")?.dataset.n || $("h1")?.textContent || "the last tool", takes: x.accept || ".pdf", multi: !!x.multi, at: x.at ?? rest.length, via: r.to, files: rest.map((f) => ({ name: f.name, blob: f })) };
  const files = r.files.map((f) => ({ name: f.name, blob: f })), href = BASE() + r.to + "/"; b.disabled = true;
  try { await handTo(href, files, { back }); } catch {
    // Not enough room for all of them: say so before leaving.
    try {
      if (rest.length) { if (!(await dialog("Not enough room", el("p", {}, `This browser cannot keep your ${plural(rest.length, "other file")} for later. You can go on with this file and add ${rest.length === 1 ? "the other one" : "the others"} again afterwards.`), [{ label: "Go on", value: () => true }, { label: "Stay here", ghost: true }]))) return (b.disabled = false); back.files = []; await handTo(href, files, { back }); } else throw 0;
    } catch { toast("This browser could not pass the file on. Open the other tool and add it there."); }
  }
  b.disabled = false;
}
/** "Back to Extract pages", with the mended files and the ones that waited. Without outs: only the ones that waited. mark: added to the address they go to. */
export function wayBack(outs = [], mark = "") {
  if (!from) return null; const good = outs.filter((o) => takesKind(from.takes, { name: o.name, type: o.blob.type })); if (outs.length ? !good.length || (!from.multi && good.length > 1) : !from.files.length) return null;
  const n = from.files.length, l = [...from.files]; l.splice(from.at, 0, ...good);
  return { note: n && good.length ? `Takes ${good.length === 1 ? "this file" : "these files"} and your ${plural(n, "other file")} back.` : "", btn: el("button.btn" + (good.length ? ".main" : ".ghost.small.fx-b"), { type: "button", "data-home": good.length ? "1" : null, onclick: async (e) => { const b = e.currentTarget; b.disabled = true; try { await handTo(from.to + mark, l, { mended: { by: from.via, names: good.map((o) => o.name) } }); } catch { toast("This browser could not pass the files on. Download this one, then open it there."); } b.disabled = false; } }, "Back to " + from.name) };
}
/** Files that were not done, each with its reason and, where there is one, its way out. */
const leftOut = (rows) => el("div.fx-left", { role: "alert" }, el("h3", {}, `${plural(rows.length, "file")} not changed`), el("ul", {}, rows.map((r) => el("li", {}, el("span" + (r.calm ? "" : ".bad"), {}, r.text.includes(r.name) ? r.text : `“${r.name}”: ${r.text}`), r.fix && wayOut(r.fix, r.x)))));

const STILL = "Stopped. Your files and choices are still here.";
/** Progress line. set(0..1, "text", where the file being done ends when they are not all alike), done(), fail(err, what helps to find a way out).
    stop: true gives long jobs a Stop button (or the words for a step that cannot be cut short). Once it is pressed, set() and done() throw Stopped, which has to reach fail(): that says so calmly and shows no error. Words of its own: fail(e, x, {say, acts}). */
export function meter({ stop: can = false } = {}) {
  const bar = el("i"), txt = el("span"), box = el("div.meter", { hidden: true, role: "status", "aria-live": "polite" }, txt, el("s", {}, bar)), st = can ? stopper(box, txt, can === true ? undefined : can) : null; let n = 0, log = null, wait = 0, left = null;
  const clear = () => { n++; box.classList.remove("st-end"); txt.nextSibling.matches?.(".fx") && txt.nextSibling.remove(); };
  // How long is left (time-left.js): it is fetched when a job has lasted three seconds, and hears of the steps before. Without it, or when it fails, the job goes on as ever.
  const over = () => { clearTimeout(wait); left?.end(); log = left = null; }, note = (p, t, end) => {
    const x = [performance.now(), p, t, end]; if (left) try { left.step(...x); } catch (e) { console.warn(e); over(); log = []; } else if (log) log.push(x);
    else { const mine = (log = [x]); wait = setTimeout(() => import("./time-left.js").then((m) => { if (log === mine) { left = m.line(box, txt, log); log = []; } }).catch(() => {}), 3000); }
  };
  if (st) st.pressed = () => left?.off(); const line = { txt, bar };
  return { box, get stopping() { return !!st?.off; }, set(p, t, end) { if (st?.off) throw new Stopped(); st?.start(); clear(); work(box); waits.add(line); if (box.hidden) over(); note(p, t, end); box.hidden = false; box.classList.remove("bad"); bar.style.width = Math.round(Math.min(1, Math.max(0.02, p || 0)) * 100) + "%"; if (t) txt.textContent = t; }, done() { if (st?.off) throw new Stopped(); st?.end(); over(); clear(); stop(box); waits.delete(line); box.hidden = true; }, async fail(e, x, o = {}) {
    const off = st?.end(); over(); clear(); stop(box); waits.delete(line); if (off || e?.name === "Stopped") { box.hidden = false; box.classList.remove("bad"); box.classList.add("st-end"); txt.textContent = o.say || STILL; if (o.acts) txt.after(el("div.fx.st-more", {}, o.acts)); st?.focus(); return; } const me = n; box.hidden = false; box.classList.add("bad"); bar.style.width = "0"; txt.textContent = errorText(e); st?.focus(); heard("pb-fail", e); if (lost(e)) { txt.after(retry(parts.last, again2())); return; }
    const odd = /^That did not work/.test(txt.textContent), here = x === false ? null : x || pageNow(e), h = await help(); if (me !== n) return;
    const r = here && (await h?.remedy(e, here).catch(() => null)), F = odd && (await import("./fault.js").catch(() => null)); if (me !== n) return;
    const bk = !r?.label && wayBack(); if (r) txt.textContent = r.say; else if (odd) txt.textContent = "That did not work on this file. Try it on another device or browser.";
    const kids = [r?.label && wayOut(r, here), bk && bk.btn, F && F.box({ e, said: txt.textContent, file: here?.file })].filter(Boolean); if (kids.length) txt.after(el("div.fx", {}, kids));
  } };
}
/** What is open on a page that keeps its own files, when it is clear which file the message is about. */
function pageNow(e) {
  if (!open) return null; const l = open.list, f = e?.file ? l.find((x) => x.file === e.file) : l.length === 1 ? l[0] : l.find((x) => String(e?.message).includes(`“${x.name}”`)); if (!f) return null;
  return { id: HERE(), file: f, mended: mended[f.name], ...along(() => l.filter((x) => x !== f).map((x) => x.file), l.indexOf(f), open), unsaved: "What you did on this page is not kept. Your files are, and you can come back with them." };
}
const along = (others, at, d) => ({ others, at, multi: d.multi, accept: d.accept, takes: (f) => takesKind(d.accept, f) });

/* ---------- Files ---------- */
/** While a file is open the action bar sticks to the bottom and the phone menu steps aside. */
/** For tools that keep nothing by themselves: the browser asks before words that were typed are lost. Not when the person ticked "Keep this in this browser", and not once the result was saved. */
export function guardTyped(root) {
  let typed = false; const kept = () => $$("label", root).some((l) => /^(Keep|Remember)\b.*\b(browser|device)\b/.test(l.textContent.trim()) && (l.control || $("input[type=checkbox]", l.parentElement))?.checked);
  root.addEventListener("input", (e) => { if (e.isTrusted && e.target.matches("textarea,input:not([type=file],[type=checkbox],[type=radio],[type=range],[type=color],[type=search],[type=password])")) typed = true; }, true);
  root.addEventListener("click", (e) => { const b = e.target.closest("button,a"); if (!b) return; const t = b.textContent.trim(); if (/^(Download|Save(?! these for)|Print|Share)\b/.test(t)) typed = false; else if (/^Make\b/.test(t)) setTimeout(() => { if ($$(".out", root).some((o) => !o.hidden && o.childElementCount)) typed = false; }, 2500); }, true);
  addEventListener("beforeunload", (e) => { if (typed && root.isConnected && !kept() && $$("textarea,input", root).some((i) => i.value && i.value !== i.defaultValue && !/^(checkbox|radio|file)$/.test(i.type))) e.preventDefault(); });
}
export const busy = (on) => { document.body.classList.toggle("busy", !!on); document.dispatchEvent(new Event("pb-busy")); };
// How high the bar at the bottom is now, for scroll-padding in site.css: what gets the focus by a key is never behind it.
if (typeof document !== "undefined") addEventListener("keydown", (e) => {
  if (!/^(Tab|Arrow|Home|End|Page)/.test(e.key)) return; const h = Math.max(0, ...[...document.querySelectorAll("#tool :is(.run,.dock,[class$=-bar])")].map((n) => { const s = n.offsetHeight && getComputedStyle(n); return s && s.position === "sticky" && s.bottom !== "auto" ? n.offsetHeight : 0; }));
  const to = h ? Math.min(h, Math.round(innerHeight * 0.6)) + "px" : "", r = document.documentElement.style; if (r.getPropertyValue("--bar") !== to) r.setProperty("--bar", to);
}, true);
/** ".jpg,.heic,image/*" in plain words. */
const KINDS = [[/^(image\/|\.(jpe?g|jfif|png|webp|gif|bmp|svg|hei[cf]|avif|tiff?)$)/, "pictures"], [/^(audio\/|\.(mp3|m4a|wav|ogg|webm|opus|flac|aac)$|video\/)/, "sound files"], [/pdf$/, "PDFs"], [/^\.do(cx?|cm|tx)$/, "Word files"], [/^\.xl(s[xm]?|tx)$/, "Excel files"], [/^\.(pp(t[xm]?|sx)|potx)$/, "PowerPoint files"], [/^\.x?html?$/, "HTML files"], [/^\.(md|markdown|mdown)$/, "Markdown files"], [/^(\.txt|text\/)/, "text files"], [/^\.([ct]sv|tab)$/, "CSV files"], [/^\.epub$/, "e-books"], [/json/, "backup files"]];
const words = (accept) => { const l = [...new Set(accept.split(",").map((a) => { a = a.trim().toLowerCase(); return KINDS.find(([r]) => r.test(a))?.[1] || a; }))]; return l.length > 1 ? l.slice(0, -1).join(", ") + " and " + l.at(-1) : l[0]; };
/** Drop zone. onfiles gets intake()'d files; locked PDFs have been asked about and opened. */
export function dropzone({ accept = ".pdf", multi = false, label, onfiles, small = false, raw = false }) {
  const inp = el("input.vh", { type: "file", accept, multiple: multi, "aria-label": label || "Choose files", tabindex: "-1" });
  const err = el("p.bad", { hidden: true, role: "alert" }), fixes = el("div.fx-list", { role: "alert" }), slow = el("div.small", { role: "status" }), strip = el("div.fx-strip"), here = { txt: slow };
  const lab = label || (multi ? "Choose files" : "Choose a file");
  const btn = el("button.btn", { type: "button", onclick: () => inp.click() }, lab);
  const box = el("div.drop" + (small ? ".small" : ""), { onclick: (e) => { if (e.target === box) inp.click(); } }, inp, btn, el("p", {}, small ? "or drop them here" : [el("span.sm-x", {}, `or drop ${multi ? "them" : "it"} here, or paste.`), " Files stay on this device."]), slow, err, fixes);
  const ok = (f) => takesKind(accept, f), want = words(accept.replace(/, *\.hei[cf]\b/g, ""));
  const trail = () => { if (known) vers().then((V) => V?.line(api, !document.body.classList.contains("busy") ? [] : api.others ? api.others() : mine.map((x) => x.file), accept)); };
  let mine = []; // the files this page holds, for pages that do not say so themselves
  async function take(list) {
    let fs = [...list]; if (!fs.length) return;
    err.hidden = true; fixes.replaceChildren(); strip.remove();
    const bad = fs.filter((f) => !ok(f)), rows = [], slots = [], locked = [], out = [], away = []; fs = fs.filter(ok);
    if (!multi && fs.length > 1) { toast(`This tool opens one file at a time, so only “${fs[0].name}” was opened.`); fs = fs.slice(0, 1); }
    box.classList.add("busy"); btn.disabled = true; btn.textContent = "Opening…"; const still = () => { clearTimeout(still.t); still.t = setTimeout(() => (slow.textContent = "This is taking longer than usual. The file may be large, or the internet slow or gone. Your file is fine."), 12000); }; still(); waits.add(here);
    const held = () => (api.others ? api.others() : multi ? mine.map((x) => x.file) : []), had = held().length, unsaved = () => api.others || !used || !document.body.classList.contains("busy") ? "" : multi ? "The files that are open here can come back with you. Changes made on this page are not kept." : "What is open on this page is not kept. Save it first if you need it.";
    const fail = async (e, f, i) => { if (lost(e)) return void away.push([e, f]); const r = await (await help())?.remedy(e, { id: HERE(), file: f, mended: mended[f.name], ...along(held, 0, { multi, accept }) }).catch(() => null); out.push([i, r?.say || errorText(e), r?.label && r]); };
    if (bad.length) { const h = await help(); rows.push(...((await h?.wrongKind(bad, { id: HERE(), takes: ok, want }).catch(() => null)) || [{ say: `Left out ${bad.map((f) => "“" + f.name + "”").join(", ")}: this tool takes ${want}.` }])); }
    if (rows[0]?.on && rows.length === 1 && !fs.length && !had) { btn.textContent = "Opening Compress images…"; try { return await handTo(BASE() + rows[0].to + "/", rows[0].files.map((f) => ({ name: f.name, blob: f }))); } catch { /* the button below offers it */ } }
    for (const [i, f] of fs.entries()) try {
      if (fs.length > 2) { btn.textContent = `Opening ${i + 1} of ${fs.length}…`; slow.textContent = ""; still(); }
      const no = accept !== "*" && (await wrongInside(f)); if (no) throw trouble(no, "gone"); slots[i] = raw ? { id: uid(), name: f.name, type: f.type, size: f.size, file: f } : await intake(f);
    } catch (e) { if (e.kind === "locked") locked.push({ i, f: e.locked }); else if (e.kind === "damaged" && api.takeDamaged) slots[i] = e.damaged; else await fail(e, f, i); }
    clearTimeout(still.t); waits.delete(here); slow.textContent = "";
    // The whole batch is read first, so that one question does for all locked files.
    if (locked.length) {
      const test = async (x, pw) => { try { if (!(await tryKey(x.f, pw))) return false; slots[x.i] = x.f; } catch (e) { await fail(e, x.f.file, x.i); x.odd = true; return null; } };
      if (locked.length > 1) await askMany(locked, test); else for (let no = false; ; no = true) { const pw = await askPassword(locked[0].f.name, no); if (pw == null || (await test(locked[0], pw)) !== false) break; }
      const shut = locked.filter((x) => !slots[x.i] && !x.odd).map((x) => x.f.file);
      api.shut = (api.shut || []).filter((f) => !list.includes(f)).concat(shut);
      if (shut.length) rows.push({ say: shut.length === 1 ? `“${shut[0].name}” is locked, so it was left out.` : `${shut.length} files are locked, so they were left out: ${shut.slice(0, 3).map((f) => `“${f.name}”`).join(", ")}${shut.length > 3 ? ` and ${shut.length - 3} more` : ""}.`, label: "Enter the password", run: () => take(shut) });
    }
    const got = slots.filter(Boolean), cut = []; let loading; for (const [i, f] of fs.entries()) if (slots[i] && (await cutOff(f))) cut.push(f.name); if (cut.length) rows.push({ say: cutWords(cut) });
    box.classList.remove("busy"); btn.disabled = false; inp.value = "";
    rows.push(...out.map(([i, say, r]) => ({ ...r, say, at: had + slots.slice(0, i).filter(Boolean).length })));
    const plain = rows.filter((r) => !r.label).map((r) => r.say); if (plain.length) { err.textContent = plain.join(" "); err.hidden = false; }
    const way = (r) => ({ ...along(held, r.at, { multi, accept }), get unsaved() { return unsaved(); } });
    fixes.replaceChildren(...rows.filter((r) => r.label).map((r) => el("div.fx", {}, el("span.bad", {}, r.say), wayOut(r, way(r)))));
    // Nothing is wrong with these files, so they are taken again as they are.
    if (away.length) { const f = away.map((x) => x[1]), n = retry(() => take(f), again2()); n.prepend(el("span.bad", {}, errorText(away[0][0]))); fixes.append(n); }
    if (got.length) { used = true; mine = multi ? mine.concat(got) : got; open = { list: mine, multi, accept }; opens.set(api, mine); busy(true); loading = onfiles(got); }
    face();
    // Some tools put this box away once a file is open. The message then stays at the top of the page's work.
    let told = false; const show = () => {
      if (told || !rows.length || box.offsetParent || !fixes.isConnected) return; told = true; const r = rows.find((x) => x.label), plate = box.closest(".work"), host = plate?.offsetParent ? plate : $("#tool"); if (!host) return;
      strip.replaceChildren(el("div", {}, rows.map((r) => el("div.fx", {}, el("span.bad", {}, r.say), r.label && wayOut(r, way(r))))), el("button.ib", { type: "button", "aria-label": "Close this message", onclick: () => strip.remove() }, "×")); host.prepend(strip); const at = strip.getBoundingClientRect(); if (at.top >= 0 && at.bottom < innerHeight * 0.7) return;
      toast(rows.map((x) => x.say).join(" "), r && { label: r.label, run: () => follow(r, way(r), btn) });
    };
    if (got.length) hear(got.length > 1 ? `${plural(got.length, "file")} added.` : `“${got[0].name}” is open.`); if (adrift() && btn.offsetParent) btn.focus({ preventScroll: true });
    show(); Promise.resolve(loading).then(show, () => {}).then(trail).then(() => setTimeout(() => { if (got.length && !btn.offsetParent) land($("#tool")); }, 120)); // a hidden button gives up the focus only when the page is drawn again
  }
  // Once something is open, the main button of the page is the next step, so this one steps back.
  let used = false; const face = () => { if (btn.disabled) return; const on = used && document.body.classList.contains("busy"); btn.classList.toggle("ghost", on); btn.textContent = !on ? lab : multi ? "Add more" : "Choose another"; };
  document.addEventListener("pb-busy", () => { face(); trail(); });
  inp.onchange = () => take(inp.files);
  for (const e of ["dragenter", "dragover"]) box.addEventListener(e, (x) => { x.preventDefault(); box.classList.add("over"); });
  for (const e of ["dragleave", "drop"]) box.addEventListener(e, (x) => { x.preventDefault(); box.classList.remove("over"); });
  box.addEventListener("drop", (e) => { e.stopPropagation(); take(e.dataTransfer.files); });
  document.addEventListener("dragover", (e) => { if (box.isConnected) e.preventDefault(); });
  document.addEventListener("drop", (e) => { if (box.isConnected && !e.defaultPrevented) { e.preventDefault(); take(e.dataTransfer.files); } });
  document.addEventListener("paste", (e) => { if (box.isConnected && !box.closest("[hidden]") && e.clipboardData.files.length && !/INPUT|TEXTAREA/.test(e.target.tagName)) take(e.clipboardData.files); });
  const api = { box, take, inp, err };
  return api;
}

/* ---------- Options ---------- */
/** opts: [{id,label,hint,type:select|number|text|area|check|color|range|file|date|password,def,options:[[v,label]],min,max,step,unit,placeholder,accept,show:(o)=>bool, keys: which keypad a phone shows for a text,
    options of a select may name a group: [v,label,group]. type "more": a fold with the ticks that follow, up to the next head, pick: page numbers, so "Pick pages" stands beside it: true, "order" or "groups", see pick.js}] */
export function fields(opts, onchange) {
  const val = {}, rows = [], picks = [], box = el("div.flds"); let into = box, fold = null; const folds = [];
  for (const o of opts) {
    if (o.type === "more") { into = el("div"); fold = { o, name: el("summary"), ids: [] }; fold.box = el("details.plus", {}, fold.name, into); folds.push(fold); box.append(fold.box); rows.push([o, fold.box]); continue; }
    if (o.type === "head") { into = box; fold = null; const h = el("h3", {}, o.label); box.append(h); rows.push([o, h]); continue; }
    const id = "o-" + o.id + "-" + uid(); let i;
    val[o.id] = o.def ?? (o.type === "check" ? false : o.type === "select" ? o.options[0][0] : "");
    if (o.type === "select") { i = el("select", { id }, optionsOf(o.options, val[o.id])); }
    else if (o.type === "area") i = el("textarea", { id, rows: String(o.rows || 4), placeholder: o.placeholder });
    else i = el("input", { id, type: o.type === "check" ? "checkbox" : o.type || "text", min: o.min?.toString(), max: o.max?.toString(), step: o.step?.toString(), placeholder: o.placeholder, accept: o.accept, inputmode: o.keys, autocomplete: "off" });
    if (o.type === "check") i.checked = !!val[o.id]; else if (o.type !== "file" && o.type !== "select") i.value = val[o.id];
    const ro = o.type === "range" && el("output", {}, val[o.id] + (o.unit || ""));
    const read = () => { val[o.id] = o.type === "check" ? i.checked : o.type === "file" ? i.files[0] || null : o.type === "number" || o.type === "range" ? (i.value === "" ? null : Math.min(o.max ?? Infinity, Math.max(o.min ?? -Infinity, +i.value))) : i.value; if (ro) ro.textContent = i.value + (o.unit || ""); upd(); onchange?.(val, o.id); };
    i.addEventListener(o.type === "select" || o.type === "check" || o.type === "file" ? "change" : "input", read);
    if (o.type === "number") i.addEventListener("change", () => { if (val[o.id] != null && +i.value !== val[o.id]) i.value = val[o.id]; }); // out of the limits: show the number that is used
    const p = o.pick && pickPages(i, o.pick); if (p) picks.push(p);
    const r = el("div.fld" + (o.type === "check" ? ".ck" : o.type === "area" ? ".ar" : o.wide ?? /^(file|text|password)$/.test(o.type) ? ".wide" : ""), {}, el("label", { for: id }, o.label, ro && " ", ro, o.hint && el("small", {}, o.hint)), p ? p.box : i);
    into.append(r); fold?.ids.push(o); rows.push([o, r, i, ro]);
  }
  const upd = () => { for (const [o, r] of rows) r.hidden = o.show ? !o.show(val) : false; for (const f of folds) { const on = f.ids.filter((o) => val[o.id] === true); f.name.textContent = f.o.label + (on.length ? `: ${on.map((o) => o.label).join(", ")}` : ""); } };
  upd(); box.asks = rows; box.val = val; queueMicrotask(() => heard("pb-flds", box));
  return { box, val, files(list) { for (const p of picks) p.files(list); }, set(id, v) { const r = rows.find((x) => x[0].id === id); val[id] = v; if (r[0].type === "check") r[2].checked = v; else r[2].value = v; if (r[3]) r[3].textContent = v + (r[0].unit || ""); upd(); onchange?.(val, id); } };
}
/** Puts a preview (a .step.pv-at) beside the other parts of a card: at the right on a wide screen, where it stays in view, and before the options on a narrow one. site.css, .pv-two. at: the part it stands before, null for after them all. */
export function beside(work, sec, at) { const run = work.querySelector(":scope>.step.run"), two = el("div.pv-two"); run.before(two); while (two.previousSibling) two.prepend(two.previousSibling); at ? at.before(sec) : two.append(sec); return two; }
export const field = (label, input, hint) => { input.id ||= "f-" + uid(); return el("div.fld", {}, el("label", { for: input.id }, label, hint && el("small", {}, hint)), input); };

/** A field for page numbers with "Pick pages" beside it, once a PDF is open. The field stays the only place the numbers are kept. how: true, "order" or "groups", see pick.js. */
export function pickPages(i, how) {
  let list = [], mod; const no = el("p.bad", { hidden: true, role: "alert" }, "The page pictures did not load. Check your connection, or type the numbers.");
  const b = el("button.btn.ghost.small", { type: "button", hidden: true, onclick: async () => { try { mod = await import("./pick.js"); no.hidden = true; mod.pick({ b, i, box, how }, list); } catch (e) { console.warn(e); no.hidden = false; } } }, "Pick pages"), box = el("div.pk-in", {}, i, b, no);
  return { box, files(l) { list = l.filter((x) => x.pdf && x.pages); b.hidden = !list.length; mod?.changed(b, list); } };
}

/* ---------- Handing a file to the next tool ---------- */
// One store, still version 1, so a tab left open on an older copy of the site keeps working. Key "next" is a handover, "desk:<time>:<id>" is a paper on the home desk.
const db = () => new Promise((r, j) => { const q = indexedDB.open("pdfbachat", 1), late = setTimeout(() => j(new Error("storage did not answer")), 5000); q.onupgradeneeded = () => q.result.createObjectStore("hand"); q.onsuccess = () => { clearTimeout(late); r(q.result); }; q.onerror = () => { clearTimeout(late); j(q.error); }; });
export const tx = async (mode, fn) => { const d = await db(); try { return await new Promise((r, j) => { const t = d.transaction("hand", mode), q = fn(t.objectStore("hand")); t.oncomplete = () => r(q?.result); t.onabort = t.onerror = () => j(t.error || new Error("storage is full or blocked")); }); } finally { d.close(); } };
/** more: {back: where the files came from and what waits there} or {mended: {by, names}} on the way back. */
export async function handTo(href, outs, more = {}) {
  if (room) { room.pass({ at: Date.now(), files: outs.map((o) => ({ name: o.name, blob: o.blob })), ...more }); return location.replace(href); }
  const save = (refs, b) => tx("readwrite", (s) => s.put({ at: Date.now(), to: new URL(href, location.href).pathname, files: outs.map((o, i) => ({ name: o.name, blob: b?.[i] || o.blob, type: o.blob.type, ref: refs[i] })), ...more }, "next"));
  const put = (refs) => save(refs).catch(async (e) => { if (e?.name === "QuotaExceededError") throw e; return save(refs, await Promise.all(outs.map((o) => o.blob.arrayBuffer()))); }); // Safari takes no files in a private window, but it takes their bytes
  for (const o of outs) if (!tag.has(o.blob)) { const x = open?.list.find((x) => x.name === o.name && tag.get(x.file)?.ref); if (x) tag.set(o.blob, tag.get(x.file)); } // the same file, passed on as bytes
  const V = outs.some((o) => tag.has(o.blob)) && (await vers(true)); await (V ? V.send(outs, put) : put([])); took.gone?.(outs); location.href = href;
}
/** Above the tool, while it is one step of a whole task (apply-path.js). It also stands there after a reload. */
const guide = () => $("#tool")?.before(el("p.note.ap-guide", {}, from.say, " ", el("a", { href: from.see, onclick: (e) => { const b = [...document.querySelectorAll("#tool [data-home]")].find((x) => x.offsetParent && !x.disabled); if (b && !(e.ctrlKey || e.metaKey || e.shiftKey)) { e.preventDefault(); b.click(); } } }, from.done))); // a finished file goes along
/** The same way back as a button, for a page whose answer is no file and stands far below that line. */
export const stepBack = () => (from?.say ? el("p.acts", {}, el("a.btn", { href: from.see }, from.done)) : null);
/** Files another page passed to this one, once. Anything older than ten minutes is dropped. */
export async function handed() {
  try { const v = room ? room.take() : await tx("readonly", (s) => s.get("next")); if (room && !v) return []; if (!v || (v.to && v.to !== location.pathname)) { if (!room && history.state?.way) { from = history.state.way; guide(); } vers().then((V) => V?.offer()); return []; } if (!room) await tx("readwrite", (s) => s.delete("next")); if (Date.now() - v.at >= 6e5) return []; if (v.back) { from = v.back; if (from.say) { history.replaceState({ way: from }, ""); guide(); } } for (const n of v.mended?.names || []) (mended[n] ||= []).push(v.mended.by); const refs = v.files.map((f) => f.ref).filter(Boolean); if (refs.length) { known = true; vers().then((V) => V?.arrived(refs)); } return v.files.map((f) => { const x = new File([f.blob], f.name, { type: f.blob.type ?? f.type }); if (f.ref) tag.set(x, { ref: f.ref }); return x; }); } catch { return []; }
}

/* ---------- Papers the home desk remembers ---------- */
const HOUR = 36e5, span = (a = "desk:", b = "desk;") => IDBKeyRange.bound(a, b), oldest = () => "desk:" + (Date.now() - HOUR);
export const desk = {
  life: HOUR, cap: 1e8,
  key: (i = 0) => `desk:${Date.now()}:${String(i).padStart(4, "0")}${uid()}`,
  expired: (key) => key < oldest(),
  /** [[key, File]] of what is still in date, oldest first. */
  async all() { const v = []; await tx("readonly", (s) => { s.openCursor(span(oldest())).onsuccess = (e) => { const c = e.target.result; if (c) { v.push([c.key, new File([c.value.blob], c.value.name, { type: c.value.blob.type })]); c.continue(); } }; }); return v; },
  async put(key, f) {
    // Passing papers to a tool needs a second copy for a moment, so leave room for it.
    const e = await navigator.storage?.estimate?.().catch(() => null); if (e?.quota && e.quota - e.usage < f.size * 3) throw new Error("no room");
    await tx("readwrite", (s) => s.put({ name: f.name, blob: f }, key)); tidy();
  },
  del: (key) => tx("readwrite", (s) => s.delete(key)),
  clear: () => tx("readwrite", (s) => s.delete(span())),
};
/** Deletes papers over an hour old and forgotten handovers. Runs on every page with a tool or the desk, and again when the next paper is due. */
async function tidy() {
  clearTimeout(tidy.t); try { if (localStorage["pb-zip"]) import("./zip-work.js").then((m) => m.tidyZip()).catch(() => {}); } catch { /* blocked */ }
  try {
    const now = Date.now(), keys = await tx("readwrite", (s) => { s.delete(span("desk:", oldest())); s.delete(span("desk:" + (now + 6e4))); const g = s.get("next"); g.onsuccess = () => { if (g.result && now - g.result.at > 6e5) s.delete("next"); }; s.getKey(span("ver:", "ver;")).onsuccess = (e) => { if (e.target.result) vers(true).then((V) => V?.sweep()); }; return s.getAllKeys(span()); });
    if (keys.length) tidy.t = setTimeout(() => tidy().then(() => dispatchEvent(new Event("pb-tidy"))), Math.max(1000, +keys[0].split(":")[1] + HOUR - now + 50));
  } catch { /* storage is blocked, so there is nothing to delete */ }
}
if (typeof document !== "undefined") { vers(); tidy(); document.addEventListener("visibilitychange", () => { if (!document.hidden) tidy(); }); }

/* ---------- Last settings of a standard tool ---------- */
// Only choices, numbers, ticks and colours. Never typed text, dates, passwords or files, and never a tick that says "I may".
const LAST = "pb-last", lasts = () => { try { return JSON.parse(localStorage.getItem(LAST)) || {}; } catch { return {}; } };
const canKeep = (o) => /^(select|number|range|check|color)$/.test(o.type) && !/^I /.test(o.label || "") && o.keep !== false;
function lastSettings(id, opts, f) {
  const os = opts.filter(canKeep), norm = { ...f.val }, same = (a, b) => os.every((o) => !(o.id in a) || String(a[o.id] ?? "") === String(b[o.id] ?? ""));
  const fits = (o, v) => (o.type === "select" ? o.options.some(([x]) => String(x) === String(v)) : o.type === "check" ? typeof v === "boolean" : o.type === "color" ? /^#[0-9a-f]{6}$/i.test(v) : v === null || (typeof v === "number" && v >= (o.min ?? -Infinity) && v <= (o.max ?? Infinity)));
  const read = () => { const v = lasts()[id] || {}; return Object.fromEntries(os.filter((o) => o.id in v && fits(o, v[o.id])).map((o) => [o.id, v[o.id]])); };
  let was = read();
  const put = (v, said, to) => { for (const o of os) if (o.id in v) f.set(o.id, v[o.id]); f.box.dispatchEvent(new Event("change", { bubbles: true })); say.textContent = said; (to.hidden ? f.box.querySelector("select,input,textarea") : to).focus(); };
  const last = el("button.btn.ghost.small", { type: "button", onclick: () => put(was, "Your last settings are in place.", back) }, "Use last settings"), back = el("button.btn.ghost.small", { type: "button", onclick: () => put(norm, "The normal settings are back.", last) }, "Back to normal settings"), say = el("span.vh", { role: "status" });
  const box = el("p.acts.dk-last", {}, last, back, say);
  const show = () => { last.hidden = !Object.keys(was).length || same(was, f.val); back.hidden = same(norm, f.val); box.classList.toggle("dk-none", last.hidden && back.hidden); };
  show();
  return { box, show, keep() { const v = Object.fromEntries(os.map((o) => [o.id, f.val[o.id]])), all = lasts(); if (same(norm, v)) delete all[id]; else all[id] = v; try { localStorage.setItem(LAST, JSON.stringify(all)); was = read(); } catch { /* not remembered */ } show(); } };
}

/* ---------- Page pictures of a result: look.js draws them, after everything else ---------- */
// These show the finished paper beside the form, or the pages as they will be, so the same again in the result would only push Download down.
const OWN = new Set("gst-invoice pos-billing dues-book certificates form-letters price-list price-labels front-page practice-paper answer-sheet slide-notes photo-sheet number-cover both-sides resume-builder".split(" "));
const see = (x, p) => import("./look.js").then((m) => m.see(x, p)).catch(() => tab(x)), tab = (x) => window.open(URL.createObjectURL(x.blob), "_blank");
export const inTab = (x, name = "Open in a new tab") => el("button.btn.ghost", { type: "button", onclick: () => tab(x) }, name);
export const SHUT = "Open it with the password to look.";
/** Which pages to show: the changed ones first, otherwise first, middle and last. n: 0 when it is not known yet. */
function three(n, s) {
  if (!n) return ["First", "Middle", "Last"].map((b) => ({ b })); if (n === 1) return [{ p: 1, b: "1 page" }]; const l = [], put = (p, b) => l.length < 3 && !l.some((x) => x.p === p) && l.push({ p, b });
  if (s && s.pages.length < n) for (const p of s.pages) put(p, s.tag?.[p] || (s.word ? s.word + " here" : "Changed")); const k = l.length; put(1, "First"); put(n, "Last"); put(Math.ceil(n / 2), "Middle"); return [...l.slice(0, k), ...l.slice(k).sort((a, b) => a.p - b.p)];
}
function changed(n, s) { if (!s || !n || (s.pages.length >= n && !s.say)) return ""; if (s.say) return s.say; const l = s.pages, k = l.length > 4 ? 3 : l.length - 1; if (s.word) return l.length < 2 ? `${s.word} on page ${l[0]}` : `${s.word} on pages ${l.length > 4 ? `${l.slice(0, 3).join(", ")} and ${(l.length - 3).toLocaleString("en-IN")} more` : `${l.slice(0, k).join(", ")} and ${l[k]}`}`; return l.length < 2 ? `Page ${l[0]} changed` : `Pages ${l.slice(0, k).join(", ")} and ${l.length > 4 ? `${(l.length - 3).toLocaleString("en-IN")} more` : l[k]} changed`; }
/** The places for the pictures of x, in their final size, so that nothing moves when they come. */
export function places(lk, x, n = shape.get(x.blob)?.n || 0) {
  const s = x.seen, [say, row, all] = lk.lkParts, shut = !!shape.get(x.blob)?.locked; lk.classList.toggle("shut", shut); all.hidden = shut; if (shut) { say.hidden = true; return row.replaceChildren(el("p.lo-no", {}, SHUT), inTab(x)); } lk.dataset.n = n; lk.style.setProperty("--r", Math.min(2.5, Math.max(0.4, shape.get(x.blob)?.r || 0.707)).toFixed(3)); say.textContent = changed(n, s); say.hidden = !say.textContent; all.textContent = n === 1 ? "See it large" : "See every page"; all.onclick = () => see(x, 1);
  row.replaceChildren(...three(n, s).map((t) => el("button.lo-t", { type: "button", "data-p": t.p, "aria-label": `${n === 1 ? "The page" : `${t.b}, page ${t.p || ""}`}. See it large`, onclick: () => see(x, t.p || (t.b === "Last" ? Infinity : 1)) }, el("span.lo-p"), el("b", {}, t.b), n !== 1 && el("i", {}, t.p ? "Page " + t.p.toLocaleString("en-IN") : "\u00a0"))));
}
function pictures(box, pdfs) {
  const lk = el("div.lo", { role: "group", "aria-label": "Page pictures" }), pick = pdfs.length > 1 && el("select", { "aria-label": "File to look at", onchange: () => { lk.style.minHeight = lk.offsetHeight + "px"; places(lk, pdfs[pick.value]); lk.redo?.(pdfs[pick.value]); } }, pdfs.slice(0, 500).map((x, i) => el("option", { value: String(i) }, x.name)));
  lk.lkParts = [el("p.lo-say"), el("div.lo-row"), el("button.lnk", { type: "button" })]; lk.append(...[pick, ...lk.lkParts].filter(Boolean)); places(lk, pdfs[0]); lk.classList.toggle("one", lk.dataset.n === "1");
  import("./look.js").then((m) => m.look(lk, box, pdfs[0])).catch(() => lk.replaceChildren(inTab(pdfs[0], "Preview"))); return lk;
}
/** The part of the page with the choices, when there is one to go back to. */
function choices(box) {
  const c = [...($("#tool")?.querySelectorAll(".work :is(select,input:not([type=file]),textarea,.ed),.desk2 .pages") || [])].find((n) => n.offsetParent && !box.contains(n) && !n.closest(".run,.drop,.files,dialog")); return c && (c.closest(".step,.desk2") || c.closest(".fld,.work"));
}
function goBack(box) { const s = choices(box); if (!s) return; const h = s.querySelector("h2,h3") || s; h.tabIndex = -1; h.focus({ preventScroll: true }); s.scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" }); }

/* ---------- A result from before the last change ---------- */
/** What was chosen, as words to compare. */
export const asWords = (v) => JSON.stringify(v, (k, x) => (x instanceof Blob ? [x.name, x.size, x.lastModified] : x));
/** The page tells what is chosen now: sig(). It notes res.used = that, when a run starts. Any press or key in watch looks again. */
export function trackLate(res, watch, sig) { res.sig = sig; for (const e of ["input", "change", "click", "keyup", "pointerup", "drop"]) watch.addEventListener(e, () => { setTimeout(() => res.late?.()); clearTimeout(res.soon); res.soon = setTimeout(() => res.late?.(), 700); }, true); } // once more a little later, for what a page reads after a pause
/** For pages that do not tell: the fields beside the result, after someone typed or chose. */
function byFields(box) {
  const at = $("#tool"), all = () => [...(at?.querySelectorAll(".work :is(select,input,textarea),.desk2 :is(select,input,textarea)") || [])].filter((n) => !/^(file|search)$/.test(n.type) && !box.contains(n) && !n.closest("dialog")), val = (n) => (/^(checkbox|radio)$/.test(n.type) ? n.checked : n.value), was = new Map(all().map((n) => [n, val(n)])), fresh = new Set();
  const on = (e) => { if (!box.isConnected || box.seenBy !== on) return at.removeEventListener("change", on), at.removeEventListener("input", on); const n = e.target; if (!was.has(n) && all().includes(n)) fresh.add(n); box.late?.([...was].some(([k, v]) => k.isConnected && val(k) !== v) || [...fresh].some((k) => k.isConnected)); };
  box.seenBy = on; if (at) { at.addEventListener("change", on); at.addEventListener("input", on); }
}
/** Marks the result as made before the last change, or as normal again. */
function lateMark(box, dl, name) {
  const v = box.querySelector(".verdict"), h = v.querySelector("b"), was = [0, dl.textContent, dl.classList.contains("ghost")], say = el("span.vh", { role: "status" }); v.append(say); let is = false;
  return (on = box.sig ? box.sig() !== box.used : is) => { if (on === is || box.hidden) return; is = on; if (on) was[2] = dl.classList.contains("ghost"); v.classList.toggle("old", on); box.classList.toggle("late", on); h.textContent = on ? "Made before your last change" + (name ? `: ${name}` : "") : box.says(); dl.textContent = on ? (/\ball\b/.test(was[1]) ? "Download the earlier ones" : "Download the earlier one") : dl.again || was[1]; dl.classList.toggle("ghost", on || was[2]); say.textContent = on ? "The file below was made before your last change." : "The file below has your choices."; };
}

/* ---------- Results ---------- */
/** Tells unsaved.js of files that are ready and not taken yet, so that leaving asks first. x: {box, outs, o, dl: the button that takes them all}. results() does it, a page with a plate of its own does it itself. */
const newest = new WeakMap(); export function watched(x) { if (room) return; newest.set(x.box, x); took.watch ? took.watch(x) : import("./unsaved.js").then(() => newest.get(x.box) === x && took.watch(x)).catch((e) => console.warn(e)); }
/** Those files are gone from the page, and need no question any more. */
export function unwatched(box) { newest.delete(box); took.drop?.(box); }
/** The first line of a result, for results() and for pages with a plate of their own: box.says() gives it, box.taken(files, word) notes what left the page. A line that warns stays. */
export function headOf(box, outs, { name, again, warn, miss }) {
  const how = new Map(outs.filter((x) => took.has(x.blob)).map((x) => [x.blob, "Downloaded"])), many = outs.length > 1 && plural(outs.length, "file"), full = (w) => (name || many ? `${w}: ${name || many}` : w); let said = how.size;
  const now = () => { const n = outs.filter((x) => how.has(x.blob)).length, w = new Set(how.values()), word = w.size > 1 ? "Saved" : [...w][0]; return !n ? full("Ready") : n === outs.length ? full(word) : `${n.toLocaleString("en-IN")} of ${many} ${word[0].toLowerCase()}${word.slice(1)}`; };
  box.says = () => miss?.name || warn || (!said && again) || now(); shown.add(box);
  box.taken = (l, word) => {
    const was = said + now(); for (const x of l) if (outs.some((o) => o.blob === x.blob)) how.set(x.blob, word); said = how.size; if (was === said + now()) return;
    const v = box.querySelector(".verdict"), h = v?.querySelector("b"); if (h && !v.classList.contains("old")) h.textContent = box.says(); if (!box.hidden) hear(outs.length === 1 && !name ? `${now()}: ${outs[0].name}` : now());
  };
}
/** Another button than Download is the one to press first, such as Print: it gets the look of the main button. */
export function lead(box, b) { for (const x of box.querySelectorAll(".btn.main")) x.classList.replace("main", "ghost"); b.classList.remove("ghost"); b.classList.add("main"); }
/** Scrolls to the result. A smooth scroll ends where the result was at the start: when the page above it grew or shrank on the way, as with pictures drawn late, it goes there again. Not once the person took over. */
export function bringUp(box, block = "nearest", again = 2) {
  const calm = matchMedia("(prefers-reduced-motion:reduce)").matches; box.scrollIntoView({ block, behavior: calm ? "auto" : "smooth" }); if (calm || !again) return;
  const top = () => box.getBoundingClientRect().top, at = top() + scrollY, hands = ["wheel", "touchstart", "pointerdown", "keydown"], off = () => { clearInterval(t); for (const h of hands) removeEventListener(h, off, true); }; for (const h of hands) addEventListener(h, off, true);
  let was = -1, still = 0, n = 0; const t = setInterval(() => { // not every browser tells when a scroll has ended
    if (!box.isConnected || box.hidden || n++ > 40) return off(); still = scrollY === was ? still + 1 : 0; was = scrollY; if (still < 3) return; off();
    const y = top(); if (Math.abs(y + scrollY - at) > 40 && (y < 0 || y > innerHeight - 60)) bringUp(box, y < 0 ? "start" : "nearest", again - 1);
  }, 100);
}
const pass = async (href, fs, b) => { b.disabled = true; try { await handTo(href, fs); } catch { toast("This browser could not pass the file on. Download it, then open it from there."); } b.disabled = false; };
/** "Put on the desk", for what the desk has tools for: PDFs and pictures, and not a whole stack of them. */
export function toDesk(outs) { const l = outs.filter((x) => x.blob.size && /^(application\/pdf|image\/(jpeg|png|webp))$/.test(x.blob.type)); made(l); return l.length > 0 && l.length <= 30 && el("button.btn.ghost", { type: "button", onclick: (e) => pass(document.documentElement.dataset.base, l, e.currentTarget) }, "Put on the desk"); }
/** The line "Next:" under a result (next.js), empty until that file is here. outs: what was made. get: the files as they are when a step is pressed, on pages where they can still change. */
export function nextLine(outs, id = HERE(), get) { const p = el("p.next", { hidden: true }); import("./next.js").then((m) => m.line(p, id, outs, (to, fs, b) => pass(BASE() + to + "/", fs, b), get)).catch(() => p.remove()); return p; }
/** Show outputs. outs: [{name, blob, note, said: its size in other words}]; o: {before: bytes in, note, html: Node, left: files not done, did: what was done, in a few words, for the list of earlier versions, miss: {name, say, save} when the wanted end was not reached, warn: a finished result that has to be looked at first, as the head says it, foot: Node after everything else, again: the heading of a result that unsaved.js brings back, done: true when nothing on the page can change what this file should hold, or when the page marks it itself} */
export function results(box, outs, o = {}) {
  toast.off?.(); made(outs, o); box.late = box.seenBy = null; box.classList.remove("late"); headOf(box, outs, o);
  const base = document.documentElement.dataset.base, total = outs.reduce((a, x) => a + x.blob.size, 0), one = outs.length === 1;
  const isPdf = one && outs[0].blob.type === "application/pdf";
  const saved = o.before && one && total < o.before ? Math.round((1 - total / o.before) * 100) : 0;
  const list = el("ul.outs", {}, outs.slice(0, 200).map((x) => {
    const pic = x.blob.type.startsWith("image/") && x.blob.type !== "image/tiff" && outs.length <= 60;
    return el("li", {}, pic && el("img", { src: URL.createObjectURL(x.blob), alt: "", loading: "lazy" }), el("span", {}, el("b", {}, x.name), el("i", {}, (x.said || size(x.blob.size)) + (x.note ? " · " + x.note : ""))), el("button.btn.ghost.small", { type: "button", "aria-label": "Download " + x.name, onclick: (e) => { download(x.blob, x.name); wasSaved([x]); took.say?.(e.currentTarget); } }, "Download"));
  }));
  const share = navigator.canShare?.({ files: [new File([outs[0].blob], outs[0].name, { type: outs[0].blob.type })] }) && el("button.btn.ghost", { type: "button", onclick: () => navigator.share({ files: outs.slice(0, 10).map((x) => new File([x.blob], x.name, { type: x.blob.type })) }).then(() => wasSaved(outs.slice(0, 10), "Shared"), () => {}) }, "Share");
  const older = tag.get(outs[0].blob)?.from?.length > 0 && el("button.btn.ghost", { type: "button", onclick: () => vers(true).then((V) => (V ? V.ofResult(outs, open?.accept) : toast("The list did not load. Check your connection and try again."))) }, "Earlier versions");
  const pdfs = outs.filter((x) => x.blob.type === "application/pdf"), back = wayBack(outs), own = OWN.has(HERE());
  const view = own ? isPdf && inTab(outs[0], "Preview") : pdfs.length > 0 && !o.again && choices(box) && el("button.btn.ghost", { type: "button", onclick: () => goBack(box) }, "Change something");
  const next = !from?.say && nextLine(outs); // in a whole task the list says what is next: these would lead away from it
  const dl = el("button.btn" + (back || o.miss ? ".ghost" : ".main"), { type: "button", onclick: async () => {
    if (one) download(outs[0].blob, outs[0].name); else { const all = outs.map((x) => ({ ...x })), here = document.activeElement === dl; dl.disabled = true; try { const z = await zipAll(all, (o.zip || stem(outs[0].name) + "-files") + ".zip"); download(z.blob, z.name); wasSaved(all); } catch (e) { return toast(errorText(e)); } finally { dl.disabled = false; if (here && adrift()) dl.focus({ preventScroll: true }); } }
    if (one) wasSaved(outs); took.say?.(dl);
  } }, o.miss && !room ? o.miss.save : one ? "Download" : "Download all (ZIP)");
  box.replaceChildren(...[o.miss ? el("div.verdict.ph-no.sb-no", { role: "alert" }, el("b", {}, o.miss.name), el("span", {}, o.miss.say)) : el("div.verdict" + (o.warn ? ".ph-no.sb-no" : ""), o.warn ? { role: "alert" } : {}, el("b", {}, box.says()), el("span", {}, isPdf && el("bdi", {}, outs[0].name), isPdf && " · ", saved > 0 ? `${size(o.before)} → ${size(total)}, ${saved > 99 ? "over 99" : saved}% smaller` : size(total))),
    o.left?.length && leftOut(o.left), o.note && el("p.small", {}, o.note), o.html, ...((a, b) => (o.saveFirst ? [b, o.more, a] : [a, b]))(pdfs.length > 0 && !own && pictures(box, pdfs), el("p.acts", {}, back && back.btn, dl, toDesk(outs), view, older, share)), back?.note && el("p.small", {}, back.note), (!one || !isPdf) && list, next, o.foot].filter(Boolean));
  box.hidden = false; if (!o.done && !o.again && (box.sig || choices(box))) { box.late = lateMark(box, dl, o.name); box.sig ? box.late() : byFields(box); }
  else { box.late = (on = !!box.sig && box.sig() !== box.used) => box.classList.toggle("late", on); box.sig || byFields(box); } // no words change here, only the main button gets its colour back for the next one
  if (!one && !room && "showDirectoryPicker" in window && !matchMedia("(pointer:coarse)").matches) import("./to-folder.js").then((m) => m.beside(dl, outs, (l) => wasSaved(l, "Saved"))).catch((e) => console.warn(e)); // "Save to a folder", where the browser can
  if (!room) import("./mine-pick.js").then((m) => m.beside(dl, outs, (l) => wasSaved(l, "Kept in My papers"))).catch((e) => console.warn(e)); // "Keep in My papers", for who uses it
  watched({ box, outs, o, dl });
  heard("pb-out", box); bringUp(box); tellDone(box);
  if (room) document.dispatchEvent(new CustomEvent("pb-result", { detail: { box, outs, o } }));
}

/* ---------- The standard page: files, options, run, result ---------- */
/** def: {accept, multi, min, opts, action, run({files, file, opts, progress, taken: what the files before this one gave}) -> outs | {outs, note, html}, each: true to run once per file, damaged} */
export function runner(root, def, tool) {
  let files = [], running = false;
  const list = el("ol.files"), m = meter({ stop: def.stop !== false }), res = el("div.plate.out", { hidden: true });
  let last, same, carry = null; // carry: goes on with a stopped batch, on the main button, so that finished files are not lost to a second press
  // same(): the choices or files are no longer those of a stopped batch, so it cannot be carried on
  const f = fields(def.opts || [], () => { last?.show(); same?.(); });
  // Pages with a limit of their own, such as "to 200 KB", always start from that limit.
  if ((def.opts || []).some(canKeep) && !$("#tool")?.dataset.preset) last = lastSettings(tool.id, def.opts, f);
  const go = el("button.btn", { type: "button", disabled: true, onclick: () => (carry || (def.ask ? asked : run))() }, def.action || tool.name), goes = (t, fn) => { carry = fn; go.textContent = t || def.action || tool.name; };
  const dz = dropzone({ accept: def.accept || ".pdf", multi: def.multi !== false, raw: def.raw, onfiles: (x) => { files = def.multi === false ? x : files.concat(x); draw(); } });
  if (def.damaged) dz.takeDamaged = true; dz.others = () => files.map((x) => x.file);
  const s2 = el("section.step", { hidden: !(def.opts || []).length }, el("h2", {}, "2. Options"), last?.box, f.box);
  trackLate(res, s2, () => asWords(f.val));
  const own = def.shelf?.({ get: () => files, set: (l) => { files = l; draw(); }, dz, bar: () => go.closest(".run") }); // files that are shown in a way of their own: {box, draw()}
  root.append(el("div.plate.work", {}, el("section.step", {}, el("h2", {}, "1. " + (def.multi === false ? "Your file" : "Your files")), dz.box, own ? own.box : list), s2, el("section.step.run", {}, el("p.acts", {}, go), m.box)), res);
  const move = (i, d) => { const [x] = files.splice(i, 1); files.splice(i + d, 0, x); draw(); };
  function draw() {
    if (own) own.draw(); else list.replaceChildren(...files.map((x, i) => {
      const li = el("li", { draggable: files.length > 1 }, el("span", {}, el("b", {}, x.name), el("i", {}, [size(x.size), x.pages && plural(x.pages, "page"), x.password && "opened with its password"].filter(Boolean).join(" · "))),
        def.order && files.length > 1 && el("button.ib", { type: "button", "aria-label": "Move up", disabled: !i, onclick: () => move(i, -1) }, "↑"), def.order && files.length > 1 && el("button.ib", { type: "button", "aria-label": "Move down", disabled: i === files.length - 1, onclick: () => move(i, 1) }, "↓"),
        el("button.ib", { type: "button", "aria-label": "Remove " + x.name, onclick: () => { files.splice(i, 1); draw(); } }, "×"));
      li.ondragstart = (e) => { e.dataTransfer.setData("text/x-i", i); e.dataTransfer.effectAllowed = "move"; };
      li.ondragover = (e) => e.preventDefault();
      li.ondrop = (e) => { const a = e.dataTransfer.getData("text/x-i"); if (a !== "") { e.preventDefault(); e.stopPropagation(); move(+a, i - a); } };
      return li;
    }));
    go.disabled = running || files.length < (def.min || 1); res.hidden = true; same?.(); busy(files.length);
    f.files(files); def.onfiles?.(files, f);
  }
  /** on: a batch that was stopped, to be carried on: {at: next file, outs, notes, left, html}. */
  // ask(files): a question a tool has before it starts. False: nothing is done yet.
  async function asked() { if (running || asked.on) return; asked.on = true; let ok = true; try { ok = await def.ask(files); } catch (e) { console.warn(e); } asked.on = false; if (ok !== false && files.length >= (def.min || 1)) run(); }
  async function run(on) {
    if (running) return; running = true; same = null; res.used = res.sig(); goes(); go.disabled = true; res.hidden = true; const todo = [...files]; let about = todo.length === 1 ? todo[0] : null, i = on?.at || 0, html = on?.html; const left = on?.left || [], outs = on?.outs || [], notes = on?.notes || [], did = on?.did || [];
    const end = () => { running = false; go.disabled = files.length < (def.min || 1); };
    const ways = (x, unsaved) => ({ id: tool.id, file: x, opts: def.opts, val: f.val, mended: mended[x.name], ...along(() => (unsaved ? [] : files.filter((y) => y !== x).map((y) => y.file)), unsaved ? 0 : files.indexOf(x), { multi: def.multi !== false, accept: def.accept || ".pdf" }), unsaved, set: (id, v) => { f.set(id, v); run(); } });
    const reasons = async (unsaved) => { const h = await help(); for (const x of left) { const way = ways(x.f, unsaved), r = await h?.remedy(x.e, way).catch(() => null); Object.assign(x, { name: x.f.name, text: r?.say || errorText(x.e), fix: r?.label && !r.set && r, x: way, calm: x.e.kind === "same" }); } };
    // Files that never opened are named beside the result too, because the message about them can be far above.
    const shut = () => (dz.shut || []).map((x) => ({ name: x.name, text: `“${x.name}” is still locked.`, fix: { label: "Enter the password", run: () => dz.take([x]) } }));
    // What the finished files of a batch have to say, and how they are shown.
    const batch = (n) => { const same = notes.length === n - left.length && new Set(notes.map((x) => x[1])).size === 1; return { outs, html, note: todo.length > 1 && !same ? notes.map((x) => x.join(": ")).join(" ") : notes[0]?.[1] || "" }; };
    const show = (r) => results(res, r.outs, { before: def.saves && todo.length === 1 ? todo[0].size : 0, note: r.note, pages: f.val.pages, html: r.html, left: def.each ? [...left, ...shut()] : left, zip: stem(todo[0].name) + "-" + tool.id, ...more(r) });
    // after(done, again): what a tool has to add below its result. It may put another file in the place of one that is done, and then calls again().
    const fill = (d) => { for (const y of d.r.outs || d.r) y.of ||= [d.file.file]; outs.push(...(d.r.outs || d.r)); if (d.r.note) notes.push([d.file.name, d.r.note]); };
    const more = (r) => { const x = def.after?.(did, () => { outs.length = notes.length = 0; did.forEach(fill); show(batch(did.length + left.length)); }) || {}; return { ...x, html: x.html || r.html, note: x.note ?? r.note }; };
    const LOST = "The files made here are not kept. Download them first.";
    // A file counts by its pages, so that the time left is right for files of different length. Where one does not tell them, all count the same.
    const heft = todo.every((x) => x.pages > 0) ? todo.map((x) => x.pages) : todo.map(() => 1), sum = heft.reduce((a, b) => a + b, 0), part = (k, p = 0) => (heft.slice(0, k).reduce((a, b) => a + b, 0) + (p && heft[k] * p)) / sum;
    try {
      m.set(Math.max(0.02, part(i)), "Working…"); let r;
      if (def.each) { for (; i < todo.length; i++) try { const x = await def.run({ files: [todo[i]], file: todo[i], of: todo.length, taken: outs, opts: f.val, progress: (p, t) => m.set(part(i, p || 0), todo.length > 1 ? `File ${i + 1} of ${todo.length}: ${t || todo[i].name}` : t, part(i + 1)) }); if (m.stopping) throw new Stopped(); did.push({ file: todo[i], r: x, opts: { ...f.val } }); fill(did.at(-1)); if (x.html) html = x.html; } catch (e) { if (m.stopping || todo.length === 1) throw e; left.push({ e, f: todo[i] }); }
        // One bad file does not stop the others. When nothing at all came out, a reason they share is said once.
        if (left.length && !outs.length) { if (new Set(left.map((x) => errorText(x.e))).size === 1) { if (left.length === 1) about = left[0].f; throw left[0].e; } await reasons(""); m.fail(new UserError("None of these files could be done. The reasons are below."), false); res.replaceChildren(leftOut([...left, ...shut()])); res.hidden = false; return end(); }
        r = batch(todo.length); if (left.length) await reasons(LOST); }
      else r = await def.run({ files: todo, file: todo[0], opts: f.val, progress: (p, t) => m.set(p, t) });
      m.done(); r.outs ||= r; if (!r.outs.length) throw new UserError(r.note || "There was nothing to save.");
      last?.keep(); show(r);
    } catch (e) {
      const good = i - left.length;
      // Stopped part way through a batch: whole files can be kept, the one that was being made cannot.
      if (m.stopping && def.each && i && outs.length) {
        const keep = el("button.btn.ghost.small", { type: "button", onclick: async () => { goes(); m.done(); if (left.length) await reasons(LOST); const r = batch(i); r.note = [`Stopped after ${i} of ${todo.length}, so ${plural(todo.length - i, "file")} ${todo.length - i === 1 ? "was" : "were"} not done.`, r.note].filter(Boolean).join(" "); show(r); } }, good > 1 ? `Keep these ${good}` : outs.length === 1 && outs[0].name.length < 40 ? `Keep ${outs[0].name}` : "Keep this file");
        const more = el("button.btn.ghost.small", { type: "button", onclick: () => run() }, "Start again"); goes(`Carry on from file ${i + 1}`, () => run({ at: i, outs, notes, left, html, did })); same = () => { goes(); more.remove(); };
        m.fail(e, false, { say: `Stopped after ${i} of ${todo.length}.`, acts: [keep, more] });
      } else if (m.stopping && todo.length === 1 && e.part) {
        // Stopped in the middle of one file, and the tool can hand over what was finished.
        const keep = el("button.btn.ghost.small", { type: "button", onclick: async () => { if (running) return; running = true; go.disabled = true; try { m.set(0.95, "Saving…"); const x = await e.part.make(); m.done(); did.push({ file: todo[0], r: x, opts: { ...f.val } }); fill(did.at(-1)); if (x.html) html = x.html; show(batch(1)); } catch (y) { m.fail(y, false); } end(); } }, e.part.label);
        m.fail(e, false, { say: e.part.say, acts: [keep] }); same = () => keep.remove();
      } else { about ||= todo.find((x) => String(e?.message).includes(`“${x.name}”`)); m.fail(e, about && !(e.file && e.file !== about.file) ? ways(about) : false); }
    }
    end(); if (adrift()) go.focus({ preventScroll: true });
  }
  return { take: dz.take };
}
