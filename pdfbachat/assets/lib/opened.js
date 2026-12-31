// Files opened from the computer, with "Open with" on the installed site. The browser hands them to the page itself, nothing is sent. home.js puts them on the desk. Here: taking them over, the line on the paper with three tools, and the line that says the site can be installed. Look: opened.css.
// Everything in here is used only by browsers that can do this (window.launchQueue).
import { $, el, plural } from "./core.js";
import * as ui from "./ui.js";
import { plain } from "./arrive.js";

const KEY = "pb-opened", base = document.documentElement.dataset.base, app = matchMedia("(display-mode:standalone),(display-mode:window-controls-overlay),(display-mode:minimal-ui)");
/* {n: visits with a PDF, at: the last of them, no: the line is not wanted, t: tools used last on PDFs} */
const read = () => { try { const v = JSON.parse(localStorage[KEY] || "{}"); return v && typeof v === "object" && !Array.isArray(v) ? v : {}; } catch { return {}; } }, write = (v) => { try { localStorage[KEY] = JSON.stringify({ ...read(), ...v }); } catch { /* not remembered */ } };

/* ---------- Taking files over ---------- */
/** What came: {files, lost: names of files that are gone, empty: names, sig: to know the same opening again}. null when the site was started without a file. */
async function got(l) {
  const files = [], lost = [], empty = [];
  for (const h of l) try { let f = await h.getFile(); const n = plain(f.name); if (n !== f.name) f = new File([f], n, { type: f.type, lastModified: f.lastModified }); (f.size ? files : empty).push(f.size ? f : f.name); } catch { lost.push(plain(h.name || "")); }
  return l.length ? { files, lost, empty, sig: JSON.stringify([...files.map((f) => [f.name, f.size, f.lastModified]), lost, empty]) } : null;
}
/** Runs fn for each opening. When a page is loaded again, the browser hands the same files over once more: then it says again. Windows may start the app once for each file: what comes within a moment counts as one opening.
 *  go: a start without files that wants another page, such as a shortcut on the icon while a window is open. The browser then only brings this window to the front and leaves the rest to it. */
export function listen(fn, go) {
  const nav = performance.getEntriesByType?.("navigation")[0]?.type; let first = true, wait = [], t;
  launchQueue.setConsumer((p) => {
    const l = [...(p?.files || [])].filter((h) => h.kind !== "directory"); if (l.length) { wait.push(...l); clearTimeout(t); t = setTimeout(() => { const all = wait; wait = []; take(all); }, 300); return; }
    let u; try { u = new URL(p?.targetURL); } catch { return; } const old = first && !!nav && nav !== "navigate"; first = false; if (old || u.origin !== location.origin || !u.pathname.startsWith(base) || u.pathname === base || u.pathname === location.pathname) return;
    go?.(u.pathname + u.search + u.hash);
  });
  const take = async (l) => { const o = await got(l); if (!o) return; const again = first && !!nav && nav !== "navigate" && history.state?.opened === o.sig; first = false; try { history.replaceState({ ...history.state, opened: o.sig }, ""); } catch { /* only for a reload */ } fn(o, again); };
}
/** The very same content. Large files are compared at their ends only, which home.js has done before. */
export async function equal(a, b) { if (a.size > 4e7) return true; try { const [x, y] = (await Promise.all([a.arrayBuffer(), b.arrayBuffer()])).map((v) => new Uint8Array(v)); return x.length === y.length && x.every((v, i) => v === y[i]); } catch { return false; } }

/* ---------- The line on the paper ---------- */
const FIRST = { "view-pdf": "Read", "sign-pdf": "Sign", "compress-pdf": "Make smaller" }, MANY = { "merge-pdf": "Join them", "compress-pdf": "Make them smaller", "quick-facts": "Pages and sizes" }, NOT = /^(unlock-pdf|repair-pdf|merge-pdf|workflow)$/;
export function used(id) { if (!NOT.test(id)) write({ t: [id, ...(read().t || []).filter((x) => x !== id)].slice(0, 3) }); }
export const box = el("div.op-box", { hidden: true }), say = el("p.op-say", { role: "status" }), row = el("div.op-row"), also = el("p.small.op-also");
let now = null; // {ps, note}: the papers that were opened, and what went wrong
export const set = (o) => { now = o; };
/** Opened papers are ticked and wait for a tool: what another tab adds meanwhile is not ticked with them. */
export const busy = () => !!now?.ps.length;
/** ps: ticked papers, all: papers on the desk. The line stays as long as the opened papers, and only these, are ticked. */
export async function show(ps, all, takes, names) {
  const mine = now?.ps || [], on = mine.length > 0 && mine.length === ps.length && mine.every((p) => ps.includes(p)); if (now && !on) now = now.note ? { ps: [], note: now.note } : null;
  box.hidden = !now; box.parentNode?.classList.toggle("op-on", on); const n = all.length - mine.length; also.textContent = on && n ? `Also on the desk: ${plural(n, "paper")}, not ticked.` : ""; if (!now) { say.replaceChildren(); return row.replaceChildren(); }
  const it = now, note = it.note && el("span.bad", {}, it.note + " ");
  const ids = mine.some((p) => p.k !== "pdf") ? [] : mine.length > 1 ? Object.keys(MANY) : [...(read().t || []).filter((id) => takes(id, "pdf") && !NOT.test(id)), ...Object.keys(FIRST)].filter((x, i, l) => l.indexOf(x) === i).slice(0, 3);
  const ts = on && ids.some((id) => !FIRST[id] && !MANY[id]) ? await names().catch(() => []) : []; if (now !== it) return;
  const name = mine[0] && el("bdi", {}, mine[0].f.name), text = !on ? [note] : [note, el("b", {}, mine.length > 1 ? `${plural(mine.length, "paper")} are open here.` : [name, " is open here."]), " What do you want to do?"];
  if (say.key !== it) { say.key = it; say.replaceChildren(...text.flat().filter(Boolean)); }
  row.replaceChildren(...(on ? [...ids.map((id, i) => { const n = (mine.length > 1 ? MANY : FIRST)[id] || ts.find((t) => t.id === id)?.name || id, a = el("a.btn" + (i ? ".ghost" : ""), { href: base + id + "/", "data-t": id, "data-n": ts.find((t) => t.id === id)?.name || n }, n); a.only = mine; return a; }), el("p.small", {}, `Tools make a new file. ${mine.length > 1 ? "Your files stay" : "Your file stays"} as ${mine.length > 1 ? "they are" : "it is"}.`)] : []));
}
box.append(say, row, also);
/** In words, what did not come. */
export function wrong({ lost, empty }) {
  return [lost.length && (lost.length > 1 ? `${plural(lost.length, "file")} could not be opened. Were they moved?` : `${lost[0] ? `“${lost[0]}”` : "The file"} could not be opened. Was it moved?`), empty.length && `${empty.map((n) => `“${n}”`).join(", ")} ${empty.length > 1 ? "are" : "is"} empty.`].filter(Boolean).join(" ");
}

/* ---------- "Install this site" ---------- */
let ask = null; // the browser's own way to install, which it offers only where the site can be installed and is not yet
const tip = el("div.op-tip", { hidden: true });
/** offer: a promise of that event. after: the tip goes behind this. */
export function start(offer, after) { after.after(tip); offer.then((e) => { ask = e; tipNow(); }); }
/** A visit counts once, when a PDF is on the desk. */
export function visit() { const v = read(), t = Date.now(); if (!(t - v.at < 18e5)) write({ n: Math.min(99, (+v.n || 0) + 1), at: t }); tipNow(); }
function tipNow() {
  const v = read(); if (!ask || app.matches || v.no || !(v.n >= 3) || !tip.hidden) return; tip.hidden = false;
  const more = el("div", { id: "op-how", hidden: true }), how = el("button.lnk", { type: "button", "aria-expanded": "false", "aria-controls": "op-how", onclick: () => { more.hidden = !more.hidden; how.setAttribute("aria-expanded", String(!more.hidden)); } }, "How?");
  const go = el("button.btn.ghost", { type: "button", onclick: async () => { const e = ask; try { await e.prompt(); if ((await e.userChoice)?.outcome === "accepted") { tip.hidden = true; $("#open").focus(); write({ no: 1 }); return; } } catch (x) { console.warn(x?.message || x); } how.focus(); last.textContent = "It was not installed. You can do it later from the menu of your browser."; go.remove(); } }, "Install"), last = el("p", { role: "status" });
  more.append(el("ol", {}, el("li", {}, "Press Install and agree."), el("li", {}, "Right click on a file, choose “Open with”, then PDFBachat.")), el("p", {}, "The program that opens your files now stays as it is, unless you change it yourself. Opening a file here does not send it anywhere. ", el("a", { href: base + "about/#app" }, "More about the app"), "."), go, last);
  tip.replaceChildren(el("p", {}, "Install this site to open PDFs and other files from your computer. "), how, el("button.lnk", { type: "button", onclick: () => { write({ no: 1 }); tip.hidden = true; $("#open").focus(); } }, "No, thanks"), more);
}

/* ---------- On every other page ---------- */
/** One line in app.js starts this on tool pages, and is needed only when the manifest sends files to the window that is open. A page nobody has touched makes room for the desk. Any other page stays, and the file waits on the desk in a new window. */
const untouched = () => navigator.userActivation?.hasBeenActive === false && !ui.filesOpen().length && !document.querySelector("dialog[open]");
/** A line at the foot of the page. to: where its button leads, in a new window. */
function foot(t, to, words) { $(".op-came")?.remove(); const n = el("div.op-came", {}, el("p", { role: "status" }, ""), to && el("a.btn", { href: to, target: "_blank", rel: "opener", onclick: () => setTimeout(() => n.remove(), 0) }, words), el("button.btn.ghost", { type: "button", onclick: () => n.remove() }, "Close")); document.body.append(n); setTimeout(() => { n.firstChild.textContent = t; }, 50); }
/** A shortcut on the icon was used while this window is open. ok: nothing here would be lost. */
export function onward(to, ok = untouched()) { if (ok) location.assign(to); else foot("This page stays as it is, so that nothing is lost.", to, "Open the other tool in a new window"); }
export function elsewhere() {
  listen(async (o, again) => {
    if (again) return; const kept = [], big = []; let sum = 0, have = []; const store = ui.desk;
    try { have = await store.all(); sum = have.reduce((a, [, f]) => a + f.size, 0); } catch { /* put says it too */ }
    for (const [i, f] of o.files.entries()) try {
      let q; for (const [k, x] of have) if (x.name === f.name && x.size === f.size && f.size <= 4e7 && (await equal(x, f))) q = k; if (q) { kept.push(q); continue; } // there already
      if (sum + f.size > store.cap) throw 0; const k = store.key(i); await store.put(k, f); sum += f.size; kept.push(k); } catch { big.push(f.name); }
    try { localStorage["pb-desk"] = Date.now() + Math.random(); } catch { /* an open desk looks again later */ }
    const to = base + "?opened=" + kept.map(encodeURIComponent).join(","), fresh = untouched();
    if (kept.length && !big.length && !o.lost.length && !o.empty.length && fresh) return location.assign(to);
    const names = o.files.filter((f) => !big.includes(f.name)).map((f) => f.name), t = [wrong(o), big.length && `${big.map((n) => `“${n}”`).join(", ")} ${big.length > 1 ? "are" : "is"} too large to keep for the desk. Finish here first, then open ${big.length > 1 ? "them" : "it"} again.`, kept.length && `${names.length > 1 ? plural(names.length, "paper") + " are" : `“${names[0]}” is`} on the desk. This page stays as it is.`].filter(Boolean).join(" ");
    foot(t, kept.length && to, "Open the desk in a new window");
  }, (to) => onward(to));
}
