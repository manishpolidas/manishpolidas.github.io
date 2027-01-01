// Saves files straight into a folder of this computer: "Save to a folder" beside a result (ui.js), and the folder button of rename.js. Look: to-folder.css.
// Nothing that is in the folder is written over or taken away: each name is looked up right before it is used, and names that are taken go into a new folder after a yes.
import { $, el, uid } from "./core.js";
import { dialog, meter, room, tag, toast } from "./ui.js";

/** Only computers whose browser can do it. Phones have Share, and a tool inside a ZIP gives its files back there. */
export const canFolder = () => !room && "showDirectoryPicker" in window && !matchMedia("(pointer:coarse)").matches;
const num = (n) => n.toLocaleString(), many = (n) => `${num(n)} file${n === 1 ? "" : "s"}`, are = (n) => (n === 1 ? "is" : "are"), two = (n) => String(n).padStart(2, "0");
const today = (d = new Date()) => `${d.getFullYear()}-${two(d.getMonth() + 1)}-${two(d.getDate())}`;

/* ---------- Names ---------- */
const HIDDEN = /[\x00-\x1f\x7f-\x9f\u200e\u200f\u202a-\u202e\u2066-\u2069\ufeff]/g, KEPT = /^(con|prn|aux|nul|com[\d¹²³]|lpt[\d¹²³])(?=\s*(\.|$))/i, weigh = (s) => new TextEncoder().encode(s).length;
const cut = (n) => { const m = /^(.+?)((?:\.tar)?\.[\w+~-]{1,12})$/i.exec(n); return m ? [m[1], m[2]] : [n, ""]; };
/** A name every computer takes: without the signs Windows does not allow, and not longer than max bytes. */
export function fit(name, max = 240) {
  const s = name.normalize("NFC").replace(HIDDEN, "").replace(/[\\/:*?"<>|]/g, "-").replace(/\s+/g, " ").trim().replace(/[. ]+$/, "").replace(KEPT, "_$1") || "file"; if (weigh(s) <= max) return s;
  const [a, end] = cut(s), l = [...a]; while (l.length > 1 && weigh(l.join("") + end) > max) l.pop(); return l.join("").trim() + end;
}
/** Results as {path, name, blob, o}. A "/" in a name is a folder, as it is in the ZIP. Two names that a computer takes for the same get a number. */
export function listOf(outs) {
  const used = new Set(), low = (s) => s.normalize("NFC").toLowerCase();
  return outs.map((o) => { const l = o.name.split("/").filter((s) => /[^. ]/.test(s)).map((s) => fit(s)), first = l.pop() || "file", path = l.join("/"), [a, end] = cut(first); let name = first; for (let i = 2; used.has(low(`${path}/${name}`)); i++) name = `${a} (${i})${end}`; used.add(low(`${path}/${name}`)); return { path, name, blob: o.blob, o }; });
}

/* ---------- The folder ---------- */
const sub = async (to, path, create) => { let h = to; for (const s of path.split("/").filter(Boolean)) h = await h.getDirectoryHandle(s, { create }); return h; };
/** Is this name taken? A browser that may not look throws, because "free" would be a guess. */
async function there(h, kind, name) { try { await h[kind === "dir" ? "getDirectoryHandle" : "getFileHandle"](name); return true; } catch (e) { if (e?.name === "NotFoundError" || e?.name === "TypeError") return false; if (e?.name === "NotAllowedError") throw e; return true; } }
/** Can the folder still be opened? One that was renamed or pulled out cannot, though its files only look "not there". */
const alive = async (to) => { try { await to.keys().next(); return true; } catch { return false; } };
/** How many names of the list are taken in the folder. */
export async function taken(to, list) { let hit = 0; for (const x of list) { let h; try { h = await sub(to, x.path); } catch { continue; } if (await there(h, "file", x.name)) hit++; } return hit; }
/** Asks once for all: a new folder inside, or nothing at all. Gives the new folder, or null. */
export async function askNew(to, hit, base) {
  let name = base; for (let k = 2; await there(to, "dir", name) || await there(to, "file", name); k++) name = `${base} (${k})`;
  const yes = await dialog("Some names are already there", el("p", {}, `“${to.name}” already has ${hit === 1 ? "a file" : `${num(hit)} files`} with ${hit === 1 ? "one of these names" : "these names"}. Nothing will be written over. The files can go into a new folder inside it, “${name}”.`), [{ label: "Use a new folder", value: () => true }, { label: "Cancel", ghost: true, value: () => null }]);
  return yes ? to.getDirectoryHandle(name, { create: true }) : null;
}
/** Writes the list into the folder, one after the other. step(i) before each, signal stops it. -> {done, left: not saved, end: "" | stopped | full | denied | gone, at: where it ended}. A file is counted when it is written and closed. */
export async function writeAll(to, list, { signal, step } = {}) {
  const done = [], left = [], over = (end, i) => ({ done, left: [...left, ...list.slice(i)], end, at: list[i] });
  for (const [i, x] of list.entries()) {
    let h, f = null; if (signal?.aborted) return over("stopped", i);
    try {
      step?.(i); h = await sub(to, x.path, true); if (await there(h, "file", x.name)) { left.push(x); continue; } // came there after the question
      const g = await h.getFileHandle(x.name, { create: true }); if ((await g.getFile()).size) { left.push(x); continue; } f = g;
      await x.blob.stream().pipeTo(await f.createWritable(), { signal }); done.push(x);
    } catch (e) {
      if (f) try { if (!(await f.getFile()).size) await h.removeEntry(x.name); } catch { /* the empty file made above stays */ }
      if (signal?.aborted) return over("stopped", i); if (/Quota/.test(e?.name)) return over("full", i); if (e?.name === "NotAllowedError") return over("denied", i); if (!(await alive(to))) return over("gone", i); console.warn(e); left.push(x);
    }
  }
  return { done, left, end: "" };
}

/* ---------- The folder of the last time: only a pointer to it, no files ---------- */
const DB = "pdfbachat-folder"; let mem = null; // mem: where the browser keeps nothing
const inDb = async (make, fn) => {
  const d = await new Promise((r, j) => { let none = false; const q = indexedDB.open(DB, 1), late = setTimeout(() => j(new Error("storage did not answer")), make ? 5000 : 800); q.onupgradeneeded = () => { if (make) q.result.createObjectStore("kv"); else { none = true; q.transaction.abort(); } }; q.onsuccess = () => { clearTimeout(late); r(q.result); }; q.onerror = (e) => { e.preventDefault(); clearTimeout(late); none ? r(null) : j(q.error); }; });
  if (!d) return null; try { return await new Promise((r, j) => { const t = d.transaction("kv", make ? "readwrite" : "readonly"), q = fn(t.objectStore("kv")); t.oncomplete = () => r(q.result); t.onabort = t.onerror = () => j(t.error); }); } finally { d.close(); }
};
const last = async () => { try { return (await inDb(false, (s) => s.get("folder"))) || mem; } catch { return mem; } };
const keep = async (h) => { try { await inDb(true, (s) => (h ? s.put(h, "folder") : s.delete("folder"))); mem = null; } catch { mem = h; } };

/* ---------- The button beside "Download all" ---------- */
/** A name for a new folder: "Split bill 2026-12-29", from the tool and the file it was made of. */
function baseOf(outs) {
  const from = [...new Set(outs.flatMap((o) => tag.get(o.blob)?.from || []))], what = ($("h1")?.dataset.n || $("h1")?.textContent || "Files").replace(/ PDF$/, ""); return fit(`${what}${from.length === 1 && from[0].name ? " " + fit(from[0].name.replace(/\.[^.]+$/, ""), 90) : ""} ${today()}`, 200);
}
/** dl: the download button, outs: the results, which a tool may change in place. saved(list): told of what was written. */
export async function beside(dl, outs, saved) {
  let kept = await last(), state = "idle", old = "", rest = null, to = null, shot = null, ctrl = null, watch = 0; const acts = dl.parentNode; if (!dl.isConnected || !acts) return;
  const lead = el("span"), name = el("bdi"), group = el("span.tf-g"), main = el("button.btn.ghost.tf-b", { type: "button", onclick: press }, el("span", {}, lead, group)), other = el("button.lnk.tf-o", { type: "button", onclick: () => idle(pick) }, "Save to another folder"); // both begin with "Save": tools that hold a save back until the last correction is in the file go by that word
  const m = meter(), halt = el("button.btn.ghost.small", { type: "button", hidden: true, onclick: () => ctrl?.abort() }, "Stop"), say = el("p.tf-say", { role: "status", id: "tf-" + uid() });
  const tell = (t = "", bad) => { say.textContent = t; say.classList.toggle("bad", !!bad); };
  const label = (t, h) => { lead.textContent = h ? t + " " : t; name.textContent = h ? h.name : ""; group.replaceChildren(...(h ? ["“", name, "”"] : [])); };
  function draw() {
    const s = state === "ask" ? old : state, shut = state === "busy" || state === "done"; main.setAttribute("aria-disabled", String(shut)); main.classList.toggle("tf-done", s === "done"); // ask: a window is open, so the buttons keep their words
    if (s === "busy") { if (document.activeElement === other) main.focus({ preventScroll: true }); label("Saving…"); } else if (s === "done") label("Saved in", to); else if (rest) label(`Save the other ${num(rest.length)}`); else kept ? label("Save to", kept) : label("Save to a folder");
    other.hidden = state === "busy" || !(kept || to);
  }
  const set = (s, more = null) => { state = s; rest = more; clearInterval(watch); if (s === "done" || more) watch = setInterval(look, 400); draw(); };
  /** A tool can put a corrected file in the place of one that was saved. Then "Saved" is no longer true. */
  const differ = () => outs.length !== shot.length || outs.some((o, i) => o.blob !== shot[i]);
  function look() { if (!main.isConnected) return clearInterval(watch); if (!differ()) return; set("idle"); tell(`The files were changed after they were saved. The ones in “${to.name}” are the earlier ones.`); }
  const idle = async (fn) => { if (state === "busy" || state === "ask") return; const was = [state, rest]; old = state; state = "ask"; clearInterval(watch); if (was[0] !== "done") tell(); try { await fn(); } catch (e) { console.warn(e); tell(e?.name === "NotAllowedError" ? NO : "That did not work. Save a ZIP, or choose the folder again.", true); } if (state === "busy" || state === "ask") set(...was); };
  const NO = "The browser did not allow it. Save a ZIP, or choose the folder again.", late = (e) => e?.name === "SecurityError" && navigator.userActivation && !navigator.userActivation.isActive, ONCE = "The files are ready now. Press the button once more.";
  function press() { if (state === "done") return; idle(async () => (rest && !differ() ? go(to, rest, true) : kept ? use(kept) : pick())); }
  async function pick() {
    let h; try { h = await window.showDirectoryPicker({ id: "results", mode: "readwrite", startIn: "documents" }); } catch (e) { if (e?.name !== "AbortError") tell(late(e) ? ONCE : "The browser cannot save into that folder. Choose a folder of your own, such as one in Documents.", true); return; }
    await use(h);
  }
  async function use(h) {
    const mode = { mode: "readwrite" }; try { let p = await h.queryPermission?.(mode); if (p && p !== "granted") p = await h.requestPermission(mode); if (p && p !== "granted") return tell(NO, true); } catch (e) { return tell(late(e) ? ONCE : NO, true); }
    if (!(await alive(h))) { kept = null; to = null; await keep(null); set("idle"); return tell(`“${h.name}” is not there any more. It may have been moved or renamed. Choose the folder again.`, true); }
    kept = h; keep(h); await go(h, null);
  }
  async function go(h, part, more) {
    const blobs = outs.map((o) => o.blob), list = part || listOf(outs); let into = h;
    const hit = await taken(h, list); if (hit) { into = await askNew(h, hit, baseOf(outs)); if (!into) return; }
    shot = blobs; to = into; tell(); state = "busy"; draw(); ctrl = new AbortController(); let gone = false; const show = setTimeout(() => (halt.hidden = false), 700), stay = (e) => e.preventDefault(), esc = (e) => { if (e.key === "Escape" && !e.defaultPrevented && !e.isComposing && !halt.hidden && !$("dialog[open]")) { e.preventDefault(); ctrl.abort(); } };
    addEventListener("beforeunload", stay); document.addEventListener("keydown", esc); let r;
    try { r = await writeAll(into, list, { signal: ctrl.signal, step(i) { if (!main.isConnected) { gone = true; ctrl.abort(); } else m.set(i / list.length, `Saving file ${num(i + 1)} of ${num(list.length)}`); } }); }
    finally { clearTimeout(show); removeEventListener("beforeunload", stay); document.removeEventListener("keydown", esc); if (document.activeElement === halt) main.focus({ preventScroll: true }); halt.hidden = true; m.done(); }
    const n = r.done.length, of = `${num(n)} of ${many(list.length)} ${are(n)} saved in “${into.name}”`, at = r.at && `“${r.at.name}” was not saved.`; saved(r.done);
    if (r.end === "gone") { kept = to = null; keep(null); set("idle"); tell(`“${into.name}” cannot be reached any more. ${n ? `${many(n)} ${n === 1 ? "was" : "were"} saved there before that.` : "Nothing was saved."} ${at} Download the ZIP, or choose a folder again.`, true); }
    else if (r.left.length) {
      set("idle", r.left); const l = r.left.map((x) => x.name);
      tell(r.end === "stopped" ? `Stopped. ${of}.` : r.end === "full" ? `The disk is full. ${of}. ${at} Make some room, or download the ZIP to another place.` : r.end === "denied" ? `The browser may not write into “${into.name}”. ${of}. ${at} Download the ZIP, or choose the folder again.` : `${of}. ${l.length === 1 ? "1 was" : `${num(l.length)} were`} not: ${l.slice(0, 3).join(", ")}${l.length > 3 ? " and more" : ""}. Try again, or download the ZIP to get ${l.length === 1 ? "it" : "them"}.`, r.end !== "stopped");
    } else { set("done"); tell(`${more ? `The other ${many(n)} ${are(n)}` : many(n)} saved in “${into.name}”${into === h ? "" : `, a new folder inside “${h.name}”`}. Files are written on this computer. Nothing is sent.`); }
    if (gone) toast(`Saving stopped, because the result was changed. ${of}.`); else if (!main.isConnected || !main.offsetParent) toast(say.textContent);
  }
  draw(); dl.after(main, other); acts.after(el("div.tf", {}, el("div.tf-m", {}, m.box, halt), say)); main.setAttribute("aria-describedby", say.id);
}
