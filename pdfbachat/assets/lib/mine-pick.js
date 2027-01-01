// My papers in other tools: a window to take papers out, and "Keep in My papers" for what was made. Look: mine-pick.css. The store and its lock are in mine.js.
// All of it is shown only when this browser keeps papers. A locked store asks for the password each time: neither the password nor the key stays after the window has done its work.
import { el, size, plural, uid } from "./core.js";
import { dialog, toast, takesKind, errorText } from "./ui.js";
import { dayWay } from "./langs.js";

const DB = "pdfbachat-mine", today = () => { const d = new Date(); return [d.getFullYear(), d.getMonth() + 1, d.getDate()].map((x) => String(x).padStart(2, "0")).join("-"); }, nice = (s) => new Date(s + "T00:00").toLocaleDateString(dayWay, { day: "numeric", month: "short", year: "numeric" });
const flat = (s) => String(s).normalize("NFKD").replace(/\p{M}/gu, "").toLowerCase();

/** {n: papers, lock} when My papers is in use, else null. Looking never makes the store. */
export async function look() {
  const d = await new Promise((r) => { let q, late = 0; try { q = indexedDB.open(DB); } catch { return r(null); } const t = setTimeout(() => { late = 1; r(null); }, 4000); q.onupgradeneeded = () => q.transaction.abort(); q.onerror = () => { clearTimeout(t); r(null); }; q.onsuccess = () => { clearTimeout(t); late ? q.result.close() : r(q.result); }; }); if (!d) return null;
  try { return await new Promise((r) => { const s = d.transaction("kv").objectStore("kv"), m = s.get("meta"), n = s.count(IDBKeyRange.bound("d:", "d;")); n.onsuccess = () => r(m.result ? { n: n.result, lock: m.result.lock || null } : null); m.onerror = n.onerror = () => r(null); }); } catch { return null; } finally { d.close(); }
}
/** fn(number of papers) now, and again when it is another number after the person was in another tab. */
export function onMine(fn) { let was = 0; const go = async () => { const n = (await look())?.n || 0; if (n !== was) fn((was = n)); }; go(); document.addEventListener("visibilitychange", () => document.hidden || go()); }

/** Opens the store: {B, meta, key, list}. null when the person turned back. device: also offers the files of the device beside the password, then the answer may be "device". */
async function open(why, title = "My papers are locked", device) {
  const { kept: B, KINDS } = await import("./mine.js"), meta = await B.get("meta"); let key = null; if (!meta) return null;
  if (meta.lock) {
    const i = el("input", { type: "password", autocomplete: "current-password", autocapitalize: "off", spellcheck: "false" }), no = el("p.bad", { role: "alert" }), see = el("input", { type: "checkbox", onchange: () => (i.type = see.checked ? "text" : "password") });
    key = await dialog(title, el("div.fm", {}, el("p", {}, why), el("label.fm-pw", {}, "Password", i), el("label.fm-see", {}, see, "Show the password"), no, el("p.small", {}, "It is asked each time and not kept.")), [{ label: "Unlock", async value() { no.textContent = "Opening…"; try { const k = await B.keyFor(i.value, meta.lock); await B.unshut(k, meta.lock, meta.lock.test); return k; } catch { no.textContent = "That is not the password. Check capital letters and try again."; i.select(); return false; } } }, device && { label: device, ghost: true, value: () => "device" }, { label: "Cancel", ghost: true, value: () => null }].filter(Boolean)); i.value = "";
    if (!key || key === "device") return key;
  }
  const list = []; for (const [, x] of await B.all("d:", "d;")) try { list.push(await B.readD(key, x)); } catch { /* said by My papers */ } return { B, KINDS, meta, key, list };
}

/* ---------- Which paper fits a line ---------- */
const VAIN = new Set("proof of the a an and or your my with from for in on to if is not that where you will copy scan new first page filled one all pdf jpg jpeg png img".split(" ")), COMMON = new Set("certificate card letter document form number no paper old last class statement front back".split(" ")), one = (w) => (/^[a-z]{4,}[^s]s$/.test(w) ? w.slice(0, -1) : w);
const wordsOf = (s) => [...new Set((flat(String(s).replace(/(\p{Ll})(?=\p{Lu})/gu, "$1 ")).match(/[\p{L}\p{N}]+/gu) || []).map(one))].filter((w) => !VAIN.has(w));
const MORE = [[/address|where you (now )?live/i, ["home"]], [/identity|\bid\b/i, ["id"]], [/income|salary/i, ["work", "money"]], [/\btax\b/i, ["money", "id"]], [/booking|stay\b|trip/i, ["travel"]]];
/** [[paper, points, why]], the best first. A name in common says most, then the kind. Too little in common is no suggestion. */
function rank(name, type, list, kindOf) {
  const lead = wordsOf(String(name).split(/[,(]/)[0]), pic = /photo|signature|thumb|finger/i.test(name), k = [...(MORE.find(([r]) => r.test(name))?.[1] || []), kindOf(name, "")].filter((x) => x !== "other"), now = today();
  return list.map((d) => {
    const has = wordsOf(`${d.name.replace(/\.\w+$/, "")} ${d.note}`), hit = lead.filter((w) => has.includes(w)), by = hit.reduce((a, w) => a + (COMMON.has(w) || /^\d+$/.test(w) ? 1 : 3), 0), same = !pic && k.includes(d.kind) ? 2 : 0, isPic = /\.(jpe?g|png|webp|hei[cf])$/i.test(d.name); let p = by + same; if (!p) return null;
    if (pic && !isPic) p -= 2; else if ((type === "pdf") !== isPic) p += 0.5; if (d.end && d.end < now) p -= 1; return p >= 1.5 ? [d, p, by >= 3 ? "name" : "kind"] : null;
  }).filter(Boolean).sort((a, b) => b[1] - a[1] || b[0].at - a[0].at);
}
/** Whether the first of these is so much the best that it may be chosen beforehand. */
const sure = (r) => r[0] && r[0][2] === "name" && r[0][1] > (r[1]?.[1] || 0) && !(r[0][0].end && r[0][0].end < today());
/** Does My papers hold a paper for this line? true also when it is locked, as then nobody knows. Never asks anything. */
export async function suits({ line, type = "", takes = "*" }) {
  try { const s = await look(); if (!s?.n || !line) return false; if (s.lock) return true; const { kept: B } = await import("./mine.js"), { kindOf } = await import("./mine-read.js"), l = []; for (const [, x] of await B.all("d:", "d;")) l.push(await B.readD(null, x)); return rank(line, type, l.filter((d) => takesKind(takes, d)), kindOf).length > 0; } catch { return false; }
}
const byName = (a, b) => a.name.localeCompare(b.name, undefined, { numeric: true });
const says = (d, KINDS) => { const gone = d.end && d.end < today(); return [`${KINDS[d.kind] || "Other"}, ${size(d.size)}`, d.end && el(gone ? "b.bad" : "span", {}, `${gone ? "Ended" : "Ends"} ${nice(d.end)}`), d.note && el("bdi", {}, d.note)].filter(Boolean).flatMap((x, i) => (i ? [", ", x] : [x])); };
const ENTER = (e) => { if (e.key === "Enter" && !e.isComposing) e.preventDefault(); };
/** Runs one of the windows below. What goes wrong is said, and nothing is lost by it. */
const safely = async (fn) => { try { return await fn(); } catch (e) { toast(errorText(e)); return null; } };
const others = (n) => n > 0 && el("p.small", {}, `${plural(n, "paper")} of a type that this tool does not take ${n === 1 ? "is" : "are"} not shown.`), NONE = "None of your papers is of a type that this tool takes.";

/** The window for one place. On a phone the list has the focus, so that no keyboard covers it. line: the name of the paper wanted. note: said at the foot when the store is locked. device: name of a button for the files of the device, then the answer may be "device". -> Files, or null. */
export const pick = ({ line = "", type = "", multi = true, takes = "*", note = "", title = "From My papers", device } = {}) => safely(async () => {
  const s = await open(line ? device ? "They may hold this paper. Type the password to look, or take a file from this device." : `Type the password to choose a paper for “${line}”.` : "Type the password to choose papers.", device && title, device); if (!s || s === "device") return s;
  const all = s.list.filter((d) => takesKind(takes, d)), R = line && (await import("./mine-read.js")), best = R ? rank(line, type, all, R.kindOf).slice(0, 3) : [], on = new Set(), out = el("div.fm-l", { tabindex: "-1", autofocus: matchMedia("(pointer:coarse)").matches }), said = el("p.vh", { role: "status" }), n = el("p.small.fm-n", { "aria-live": "polite" });
  const row = (d) => el("li", {}, el("label", {}, el("input", { type: multi ? "checkbox" : "radio", name: "fm", checked: on.has(d.id), onkeydown: ENTER, onchange: (e) => { if (!multi) on.clear(); e.target.checked ? on.add(d.id) : on.delete(d.id); count(); } }), el("span", {}, el("b", {}, el("bdi", {}, d.name)), el("small", {}, says(d, s.KINDS))))), group = (t, l) => (l.length ? [...(t ? [el("h3", {}, t)] : []), el("ul", {}, l.map(row))] : []);
  const count = () => { n.textContent = on.size ? `${on.size} ticked` : multi ? "Nothing is ticked yet." : "Nothing is chosen yet."; }, q = el("input", { type: "search", placeholder: "Find a paper", "aria-label": "Find a paper", autocomplete: "off", onkeydown: ENTER, oninput: () => draw() });
  function draw() {
    const w = flat(q.value).split(/\s+/).filter(Boolean), v = w.length ? all.filter((d) => { const t = flat(`${d.name} ${s.KINDS[d.kind] || ""} ${d.note} ${d.text}`); return w.every((x) => t.includes(x)); }) : all, top = w.length ? [] : best.map((x) => x[0]), rest = v.filter((d) => !top.includes(d)).sort(byName);
    out.replaceChildren(...group(top.length && `May fit “${line}”`, top), ...group(top.length && "All other papers", rest), ...(v.length ? [] : [el("p", {}, all.length ? `No paper matches “${q.value.trim()}”.` : NONE)])); said.textContent = w.length ? `${plural(v.length, "paper")} found` : "";
  }
  if (device && sure(best)) on.add(best[0][0].id); draw(); count(); const ids = await dialog(title, el("div.fm", {}, line && el("p", {}, "For: ", el("b", { dir: "auto" }, line)), all.length > 5 && q, said, out, others(s.list.length - all.length), n, s.key && note && el("p.small", {}, note)), all.length ? [{ label: "Use it", value: () => (on.size ? [...on] : ((n.textContent = multi ? "Tick a paper first." : "Choose a paper first."), false)) }, device && { label: device, ghost: true, value: () => "device" }, { label: "Cancel", ghost: true, value: () => null }].filter(Boolean) : [device && { label: device, value: () => "device" }, { label: "Close", ghost: !!device, value: () => null }].filter(Boolean));
  if (!ids || ids === "device") return ids; const fs = []; for (const id of ids) fs.push(await s.B.fileOf(all.find((d) => d.id === id), s.key)); return fs;
});

/** One window for many lines. lines: [{id, name, type}] -> [[id, File]], or null. A paper with the same name is chosen beforehand, one of the same kind is only named: the person sees it all before anything is added. */
export const pickAll = ({ lines, takes = "*", note = "" }) => safely(async () => {
  const s = await open("Type the password to choose papers for your list."); if (!s) return null; const all = s.list.filter((d) => takesKind(takes, d)).sort(byName), { kindOf } = await import("./mine-read.js"), sel = [], n = el("p.small.fm-n", { "aria-live": "polite" }), short = (d) => d.name + (d.end && d.end < today() ? `, ended ${nice(d.end)}` : "");
  const count = () => { const k = sel.filter((x) => x.value).length; n.textContent = k ? `${plural(k, "paper")} chosen. Look at each line before you add them.` : "Nothing is chosen yet."; };
  const rows = lines.map((l) => { const r = rank(l.name, l.type, all, kindOf), top = r.slice(0, 3), first = sure(r) ? r[0][0].id : "", rest = all.filter((d) => !top.some((x) => x[0] === d)), op = (d) => el("option", { value: d.id }, short(d)), i = el("select", { onchange: count }, el("option", { value: "" }, top.length && !first ? "Choose, some may fit" : "Leave it empty"), top.length ? [el("optgroup", { label: "May fit" }, top.map((x) => op(x[0]))), rest.length > 0 && el("optgroup", { label: "All other papers" }, rest.map(op))] : rest.map(op)); i.value = first; sel.push(i); return el("label.fm-s", {}, el("b", { dir: "auto" }, l.name), i); });
  count(); const got = await dialog("From My papers", el("div.fm", {}, all.length ? el("p", {}, "Choose a paper for each line. Where the name is the same, it is chosen already.") : el("p", {}, NONE), el("div.fm-l", {}, all.length ? rows : []), others(s.list.length - all.length), all.length > 0 && n, s.key && note && el("p.small", {}, note)), all.length ? [{ label: "Add them", value: () => (sel.some((x) => x.value) ? sel.map((x) => x.value) : ((n.textContent = "Choose a paper first."), false)) }, { label: "Cancel", ghost: true, value: () => null }] : [{ label: "Close", value: () => null }]);
  if (!got) return null; const v = []; for (const [k, id] of got.entries()) if (id) v.push([lines[k].id, await s.B.fileOf(all.find((d) => d.id === id), s.key)]); return v;
});

/* ---------- The way back ---------- */
/** Puts files into My papers as they are. True when at least one is there now. */
const keep = (outs) => safely(async () => {
  const s = await open(`Type the password to keep ${outs.length === 1 ? `“${outs[0].name}”` : plural(outs.length, "file")}.`); if (!s) return false; const { B, key, meta } = s, R = await import("./mine-read.js"), put = [], twice = [], big = [];
  for (const o of outs) {
    if (o.blob.size > B.MOST) { big.push(o.name); continue; } const f = new File([o.blob], o.name, { type: o.blob.type }), hash = [...new Uint8Array(await crypto.subtle.digest("SHA-256", await f.arrayBuffer()))].map((x) => x.toString(16).padStart(2, "0")).join(""), was = s.list.find((d) => d.hash === hash) || put.find((x) => x[0].hash === hash)?.[0]; if (was) { twice.push(was.name); continue; }
    const text = await Promise.resolve(R.textOf(f)).catch(() => ""), sug = R.endDate(text, today()); put.push([{ id: uid() + uid(), name: f.name, kind: R.kindOf(f.name, text), end: "", note: "", size: f.size, type: f.type, hash, text, at: Date.now() + put.length, sug: sug && { v: sug.v, say: sug.say } }, f]);
  }
  const rows = []; for (const [d, f] of put) rows.push(["d:" + d.id, await B.lockD(key, d)], ["f:" + d.id, await B.lockF(key, f)]);
  if (rows.length) try { await B.inDb("readwrite", (st, stop) => { st.get("meta").onsuccess = (e) => { if (e.target.result?.at !== meta.at) return stop(Object.assign(new Error(), { name: "Changed" })); for (const [k, v] of rows) st.put(v, k); }; }); } catch (e) { if (e?.name !== "Changed") throw B.full(e); toast("My papers was changed in another tab. Nothing was kept, so please press again."); return false; }
  const w = (l) => (l.length === 1 ? `“${l[0]}” is` : `${plural(l.length, "file")} are`); toast([put.length && `${w(put.map((x) => x[0].name))} in My papers now.`, twice.length && `${w(twice)} there already.`, big.length && `${w(big)} over 100 MB, too large to keep there.`].filter(Boolean).join(" ")); return put.length + twice.length > 0;
});
/** The button. get() gives [{name, blob}] when it is pressed. done: told what was kept. It shows itself when My papers is in use. */
export function keepButton(get, done, cls = ".ghost") {
  const b = el("button.btn" + cls, { type: "button", hidden: true, onclick: async () => { if (b.disabled) return; const l = get(); b.disabled = true; b.textContent = "Keeping…"; const ok = await keep(l); b.disabled = false; b.textContent = "Keep in My papers"; if (ok) done?.(l); b.focus({ preventScroll: true }); } }, "Keep in My papers");
  look().then((s) => (b.hidden = !s)); return b;
}
/** Beside the Download button of a result (ui.js). */
export function beside(dl, outs, done) { if (outs.length <= 30) { const b = keepButton(() => outs, (l) => { if (outs.length === 1) b.textContent = "Kept in My papers"; done?.(l); }); dl.parentNode?.append(b); } }
