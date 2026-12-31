// Saved form limits: the size and KB limits of a form, typed once and kept under a name. The same list serves Compress images, Photo and signature fitter and Signature cleaner. Kept in this browser only.
import { el, uid } from "./core.js";
import { runner, dialog, toast, field, handTo } from "./ui.js";

const KEY = "pb-limits", PACKS = "pb-packs", MOST = 60, OLD = 183 * 864e5, KEYS = ["w", "h", "unit", "dpi", "min", "max", "type"], UNITS = { px: "pixels", cm: "cm", mm: "mm", in: "inches" };
const n = (v) => (v !== "" && v != null && +v > 0 && Number.isFinite(+v) ? +v : null), num = (v) => v.toLocaleString("en-IN", { maximumFractionDigits: 3 });
const tidy = (v) => ({ w: n(v.w), h: n(v.h), unit: UNITS[v.unit] ? v.unit : "px", dpi: n(v.dpi), min: n(v.min), max: n(v.max), type: v.type === "png" ? "png" : "jpg" });
const parse = (key) => { try { const v = JSON.parse(localStorage.getItem(key) || "[]"); return Array.isArray(v) ? v : []; } catch { return []; } };
const read = () => parse(KEY).filter((x) => x && typeof x.name === "string" && typeof x.id === "string").map((x) => ({ id: x.id, name: x.name, at: +x.at || 0, ...tidy(x) }));
function write(l) { try { if (l.length) localStorage.setItem(KEY, JSON.stringify(l)); else localStorage.removeItem(KEY); } catch { toast("This browser did not let the limits be saved. Its storage may be full or turned off."); return false; } document.dispatchEvent(new Event("pb-limits")); return true; }
const kb = (v) => (v.min && v.max ? `${num(v.min)} to ${num(v.max)} KB` : v.max ? `up to ${num(v.max)} KB` : v.min ? `at least ${num(v.min)} KB` : ""), shape = (v) => (v.w && v.h ? `${num(v.w)} × ${num(v.h)} ${UNITS[v.unit]}${v.dpi ? ` at ${num(v.dpi)} dpi` : ""}` : "");
export const limitText = (v) => [shape(v), kb(v), v.type === "png" && "PNG"].filter(Boolean).join(", ");
/** Picture lines of the lists saved in Upload pack. They are only read here. */
const packLines = () => parse(PACKS).filter((p) => p && Array.isArray(p.lines)).flatMap((p) => p.lines.filter((r) => r && (r.type === "jpg" || r.type === "png") && n(String(r.size ?? "").replace(/,/g, ""))).map((r) => { const f = r.unit === "MB" ? 1000 : 1; return { name: String(r.name || "Picture"), list: String(p.name || ""), max: +(+String(r.size).replace(/,/g, "") * f).toFixed(3), min: n(r.low) ? +(r.low / 1000).toFixed(3) : null, type: r.type }; })).slice(0, 24);

/** Asks for a name. was: the name to start from. free: the entry that may keep its own name. */
async function askName(title, v, was = "", free) {
  const i = el("input", { type: "text", maxlength: "40", value: was, autocomplete: "off", placeholder: "Bank exam photo" }), bad = el("p.bad", { role: "alert", hidden: true }), no = (t) => { bad.textContent = t; bad.hidden = false; i.focus(); return false; };
  return dialog(title, el("div", {}, el("p.lm-what", {}, limitText(v)), field("Name", i, "Such as Bank exam photo"), bad), [{ label: free ? "Save the name" : "Save limits", value: () => { const s = i.value.replace(/\s+/g, " ").trim(); return !s ? no("Type a name first.") : read().some((x) => x.id !== free && x.name.toLowerCase() === s.toLowerCase()) ? no("You already have limits with this name. Type another.") : s; } }, { label: "Cancel", ghost: true, value: () => null }]);
}

/** o: {get() what the page holds now, set(limits), keys: which of the numbers this page has, said(limits) more words after a tap, more(limits) a button that goes with them} */
export function limitsBar({ get, set, keys = KEYS, said, more }) {
  let on = null, managing = false; const me = {}, now = () => tidy({ ...get() }), has = (v) => keys.some((k) => /^(w|h|min|max)$/.test(k) && v[k]) && (!keys.includes("w") || !v.w === !v.h), mine = (l) => l.find((x) => x.id === on);
  const same = (a, b) => keys.every((k) => a[k] === b[k] || (k === "unit" && !a.w && !b.w)), part = (v) => Object.fromEntries(keys.map((k) => [k, v[k]]));
  const row = el("div.lm-row", { role: "group", "aria-label": "Your limits" }), say = el("p.lm-say", { role: "status" }), extra = el("p.acts.lm-acts", { hidden: true }), edit = el("p.acts.lm-acts", { hidden: true }), list = el("ul.lm-list", { hidden: true }), packs = el("div.lm-row", { role: "group", "aria-label": "From your upload lists" }), packBox = el("details.plus", { hidden: true }, el("summary", {}, "From your upload lists"), packs);
  const manage = el("button.lnk", { type: "button", "aria-expanded": "false", onclick: () => { managing = !managing; draw(); } }, "Manage"), kept = el("div", {}, el("div.lm-head", {}, el("h3", {}, "Your limits"), manage), row), foot = el("p.small", {}, "You typed these. Check them against the form each year.");
  const small = (t, f, c = "") => el("button.btn.ghost.small" + c, { type: "button", onclick: f }, t);
  function use(l, id) { on = id || null; set(l); say.textContent = `Set for ${l.name}. ${said?.(l) || ""}`.trim(); const b = more?.(l); extra.replaceChildren(...(b ? [b] : [])); extra.hidden = !b; me.sync(); }
  async function add(v = now()) {
    if (read().length >= MOST) return toast(`${MOST} sets of limits is the most that can be kept. Delete one under Manage first.`), false;
    const name = await askName("Save these limits", v); if (!name) return false; const x = { ...v, id: uid(), name, at: Date.now() }; if (!write([...read(), x])) return false; on = x.id; say.textContent = `Saved as ${name}. Next time, tap it here.`; extra.hidden = true; me.sync(); return name;
  }
  function draw() {
    const l = read(), p = packLines(), had = document.activeElement?.dataset?.lm; me.box.hidden = !l.length && !p.length; kept.hidden = foot.hidden = !l.length; if (!l.length) managing = false;
    const b = (x, id, press, f, third) => el("button.lm-b", { type: "button", "data-lm": id, "aria-pressed": press, onclick: f }, el("b", {}, x.name), shape(x) && el("span", {}, shape(x)), el("span", {}, limitText({ ...x, w: null })), third && el("i", {}, third));
    row.replaceChildren(...l.map((x) => b(x, x.id, String(x.id === on), () => use(x, x.id), x.at && Date.now() - x.at > OLD ? "Saved " + new Date(x.at).toLocaleDateString("en-IN", { day: "numeric", month: "short", year: "numeric" }) : "")));
    packBox.hidden = !p.length; packs.replaceChildren(...p.map((x, i) => b({ ...tidy(x), name: x.name }, "p" + i, null, () => { const v = now(); use({ ...v, ...Object.fromEntries(Object.entries({ min: x.min, max: x.max, type: x.type })), name: x.name }); }, x.list)));
    manage.setAttribute("aria-expanded", String(managing)); manage.textContent = managing ? "Done" : "Manage"; list.hidden = !managing;
    list.replaceChildren(...(managing ? l : []).map((x) => el("li", {}, el("span", {}, el("b", {}, x.name), el("i", {}, limitText(x))), el("button.btn.ghost.small", { type: "button", "data-lm": "r" + x.id, "aria-label": "Rename " + x.name, onclick: async () => { const name = await askName("Rename these limits", x, x.name, x.id); if (name) write(read().map((y) => (y.id === x.id ? { ...y, name } : y))); } }, "Rename"),
      el("button.btn.ghost.small", { type: "button", "aria-label": "Delete " + x.name, onclick: () => { const at = read().findIndex((y) => y.id === x.id), was = on; if (at < 0 || !write(read().filter((y) => y.id !== x.id))) return; if (on === x.id) { on = null; say.textContent = ""; extra.hidden = true; } me.sync(); (list.querySelector("button") || manage).focus?.(); toast(`${x.name} deleted.`, { label: "Undo", run: () => { const l2 = read(); if (l2.some((y) => y.id === x.id)) return; l2.splice(at, 0, x); if (write(l2)) { on = was; me.sync(); } } }); } }, "Delete"))));
    if (had) [...me.box.querySelectorAll("[data-lm]")].find((e) => e.dataset.lm === had)?.focus({ preventScroll: true });
  }
  /** Call after any change of the numbers. */
  me.sync = () => {
    const x = mine(read()); if (on && !x) on = null; const v = now(), diff = x && !same(v, x); edit.hidden = !diff; for (const b of row.children) b.setAttribute("aria-pressed", String(b.dataset.lm === on && !diff)); if (!diff) return;
    if (edit.dataset.of === on && edit.children.length) { edit.children[1].disabled = edit.children[2].disabled = !has(v); return; } edit.dataset.of = on; extra.hidden = true; say.textContent = "";
    edit.replaceChildren(el("span", {}, `Changed from ${x.name}.`), small("Save the change", () => { const y = mine(read()), name = y?.name; if (y && write(read().map((z) => (z.id === y.id ? { ...z, ...part(now()), at: Date.now() } : z)))) { say.textContent = `${name} is changed.`; me.sync(); } }), small("Save as new", () => add({ ...x, ...part(now()) })), small("Put back", () => { const y = mine(read()); if (y) use(y, y.id); }));
    edit.children[1].disabled = edit.children[2].disabled = !has(v);
  };
  const seen = me.sync; me.sync = () => { seen(); if (edit.hidden) delete edit.dataset.of; };
  /** For the result: keep the limits just used. Nothing when there are none, or when they are kept already. */
  me.offer = () => { const v = { ...tidy({}), ...part(now()) }; if (!has(v) || read().some((x) => same(v, x))) return false; const p = el("p.lm-offer", {}, el("span", {}, "Need this again?"), small("Save these limits", async () => { const name = await add(v); if (name) p.replaceChildren(el("span", { role: "status" }, `Saved as ${name}. It is one tap next time.`)); })); return p; };
  me.active = () => { const x = mine(read()); return x && same(now(), x) ? x : null; };
  me.box = el("div.lm", {}, kept, packBox, say, extra, edit, list, foot); draw();
  const again = () => { if (!me.box.isConnected && me.was) return; me.was = me.box.isConnected; draw(); me.sync(); }; document.addEventListener("pb-limits", again); addEventListener("storage", (e) => { if (e.key === KEY || e.key === PACKS || e.key === null) again(); });
  // Another page can send a file here together with the limits to use.
  const sent = /^#limits=(\w+)$/.exec(location.hash)?.[1], x = sent && read().find((y) => y.id === sent); if (x && keys.includes("w")) { history.replaceState(null, "", location.pathname + location.search); setTimeout(() => use(x, x.id)); }
  // Limits that were not saved, from "Papers for an application".
  const form = /^#form=(.+)$/.exec(location.hash)?.[1]; if (form && keys.includes("w")) { history.replaceState(null, "", location.pathname + location.search); try { const v = JSON.parse(decodeURIComponent(form)); if (limitText({ ...tidy(v), type: "jpg" })) setTimeout(() => { me.box.hidden = false; use({ ...tidy(v), name: String(v.name || "your form").slice(0, 80) }); const h = document.querySelector("#tool .step h2"), t = `For ${v.of ? String(v.of).slice(0, 60) + ": " : ""}${String(v.name || "your form").slice(0, 80)}, ${limitText(tidy(v))}. These sizes are filled in already.`; h?.after(el("p.note", { role: "status" }, t)); }); } catch { /* it opens without them */ } }
  return me;
}

/** Compress images, with the saved limits above its options. It sets the largest file size only, and says so. */
export function compressPage(root, tool, def) {
  let files = [], bar; const LOW = 5, HIGH = 50000, ok = (l) => l.max >= LOW && l.max <= HIGH;
  const page = runner(root, { ...def, onfiles: (f) => (files = f), async run(x) {
    // KB is counted as 1,000 bytes here, so the file passes whichever way a form counts, like in the other two tools.
    const r = await def.run({ ...x, opts: { ...x.opts, unit: 1000 } }), a = bar.active(), n = r.outs[0].blob.size, low = a?.min && n < a.min * 1024 && `This is under the smallest size of ${a.name}, ${num(a.min)} KB. “Resize photo and signature” can reach a smallest size.`;
    return { ...r, note: [r.note, low].filter(Boolean).join(" "), html: bar.offer() || undefined };
  } }, tool), box = root.querySelector(".flds"), input = (id) => box.children[def.opts.findIndex((o) => o.id === id)].querySelector("input,select");
  const put = (id, v) => { const i = input(id); i.value = v; i.dispatchEvent(new Event(i.tagName === "SELECT" ? "change" : "input", { bubbles: true })); };
  const other = (l) => (l.w && l.h) || l.min;
  bar = limitsBar({ keys: ["max"], get: () => ({ max: input("mode").value === "target" ? input("kb").value : null }), set: (l) => { if (ok(l)) { put("mode", "target"); put("kb", l.max); } },
    said: (l) => (!l.max ? "It has no largest file size, so nothing was filled in here." : !ok(l) ? `This page works from ${LOW} to ${num(HIGH)} KB, so nothing was filled in here.` : other(l) ? `This page sets the largest file size only, ${num(l.max)} KB.` : ""),
    more: (l) => (other(l) || !ok(l)) && l.id && el("button.btn.ghost.small", { type: "button", onclick: async () => { const href = document.documentElement.dataset.base + "photo-fitter/#limits=" + l.id; try { if (files.length) return await handTo(href, [{ name: files[0].name, blob: files[0].file }]); } catch { /* it opens without the file */ } location.href = href; } }, "Set all of it in “Resize photo and signature”") });
  for (const e of ["input", "change"]) box.addEventListener(e, () => setTimeout(bar.sync)); box.before(bar.box); return page;
}
