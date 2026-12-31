// What this site has stored, for Clear this browser: the bytes of each kind, the single things in it, taking one away and bringing it back. Look: clean.css.
// A thing: {name, more, n: bytes, tools: [ids], stay, busy: open in another tab, show: a picture, or a function that gives one, drop(): takes it away and gives a function that brings it back, or null}. No drop: it is only shown.
import { el, size, plural, stem } from "./core.js";
import { toast } from "./ui.js";
import { BESIDE, join, tidy } from "./mine-more.js";

const STAY = "Until you remove it", TAB = "Until this tab is closed", HOUR = "Up to an hour", OURS = /^(pb-|pdfbachat)/, STORES = { pdfbachat: "hand", "pdfbachat-zip": "keep" }, FEW = 10;
const row = (x) => !!x && typeof x === "object" && !Array.isArray(x), list = (v) => (Array.isArray(v) ? v : []), enc = new TextEncoder(), cap = (t) => t.replace(/^\p{L}/u, (c) => c.toUpperCase()), q = (t) => `“\u2068${t}\u2069”`;
/** Bytes, counted: text as it is written out, files as they are. */
const text = (s) => enc.encode(s).length;
export function bulk(v) { return v == null ? 0 : typeof v === "string" ? text(v) : v instanceof Blob ? v.size : typeof v !== "object" ? 8 : v instanceof ArrayBuffer || ArrayBuffer.isView(v) ? v.byteLength : typeof v.kind === "string" && typeof v.name === "string" && !Object.keys(v).length ? text(v.name) : Object.entries(v).reduce((a, [k, x]) => a + (Array.isArray(v) ? 0 : text(k)) + bulk(x), 0); }
/** Is the record k one of paper id: its details, file, words for the search, or an earlier version? */
export const ofPaper = (k, id) => /^[dft]:/.test(k) ? k.slice(2) === id : k.startsWith(`e:${id}:`);
/** My papers: the names under which its records stand. With a password this is all that can be known. */
export const paperIds = (v) => [...new Set(v.map(([k]) => /^[df]:(.+)$/.exec(k)?.[1]).filter(Boolean))];
export const inKb = (n) => (n < 1024 ? "under 1 KB" : size(n));
const MON = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(" "), day = (at) => { const d = new Date(typeof at === "string" && at.includes("-") ? at + "T00:00" : +at); return at && !isNaN(d) ? `${d.getDate()} ${MON[d.getMonth()]} ${d.getFullYear()}` : ""; }, ago = (at) => { const m = Math.floor((Date.now() - at) / 6e4); return m < 1 ? "put here just now" : `put here ${plural(m, "minute")} ago`; };
/** Files of the browser's database may go with their record, so their bytes are taken along. */
async function solid(v) {
  if (v instanceof Blob) { if (v.size > 2e8) return v; try { const b = await v.arrayBuffer(); return v instanceof File ? new File([b], v.name, { type: v.type, lastModified: v.lastModified }) : new Blob([b], { type: v.type }); } catch { return v; } }
  if (Array.isArray(v)) return Promise.all(v.map(solid)); if (!v || Object.getPrototypeOf(v) !== Object.prototype) return v;
  return Object.fromEntries(await Promise.all(Object.entries(v).map(async ([k, x]) => [k, await solid(x)])));
}

/** kit: what clean.js already has for reading: {local, session, parse, rows, inDb, keysOf, PLACE, NAMES, GROUPS, aiFiles, modelOf, base} */
export function stored(kit) {
  const { local, session, parse, rows, inDb, keysOf, PLACE, NAMES, GROUPS } = kit, get = (k, s = local()) => { try { return s?.getItem(k) ?? null; } catch { return null; } };
  const dbsOf = (g) => (g.id === "desk" ? ["pdfbachat"] : g.dbs || []), storeOf = (d) => STORES[d] || "kv", weight = (k, s) => { const v = get(k, s); return v == null ? 0 : text(k) + text(v); };
  let names = {}; const named = fetch(kit.base() + "tools.json").then((r) => r.json()).then((l) => { names = Object.fromEntries(l.map((t) => [t.id, t.name])); }).catch(() => {}), tool = (id) => names[id] || cap(String(id).replace(/-/g, " "));

  /** All bytes of one kind. ai and copy count theirs while they are read. */
  async function weigh(g) {
    if (g.n != null) return g.n; let n = 0; if (g.named) { for (const k of keysOf(g.named.list, g.named.more)) n += weight(k); for (const k of g.named.tab) n += weight(k, session()); }
    for (const d of dbsOf(g)) for (const [k, v] of await rows([d, storeOf(d)])) n += text(String(k)) + bulk(v); return n;
  }

  /* ---------- Left over from an older version: our kind of name, but nothing here knows it ---------- */
  const known = () => new Set([...Object.keys(NAMES), ...GROUPS.flatMap((g) => [...(g.named?.list || []), ...(g.named?.tab || [])])]), stray = (s) => { const v = [], ok = known(); for (let i = 0; i < (s?.length || 0); i++) { const k = s.key(i); if (OURS.test(k) && !ok.has(k) && !PLACE.test(k)) v.push(k); } return v; };
  const strayDbs = async () => { const ok = new Set(GROUPS.flatMap(dbsOf)); return ((await window.indexedDB?.databases?.().catch(() => [])) || []).map((d) => d.name).filter((n) => OURS.test(n) && !ok.has(n)); };
  const dropDb = (n) => new Promise((ok, no) => { const q = indexedDB.deleteDatabase(n), t = setTimeout(() => no("held"), 3000); q.onsuccess = () => { clearTimeout(t); ok(); }; q.onerror = () => { clearTimeout(t); no("blocked"); }; });
  const old = { id: "old", name: "Left over from an older version", on: true, named: { list: [], tab: [] }, async read() {
    const a = stray(local()), b = stray(session()), d = await strayDbs(); this.n = a.reduce((n, k) => n + weight(k), 0) + b.reduce((n, k) => n + weight(k, session()), 0); return a.length + b.length + d.length ? [`${plural(a.length + b.length + d.length, "thing")} no tool here uses any more`] : [];
  }, async wipe() { for (const s of [local(), session()]) for (const k of stray(s)) s.removeItem(k); for (const n of await strayDbs()) await dropDb(n); } };

  /* ---------- Taking one away, and bringing it back ---------- */
  const put = (k, v, s = local()) => { try { s.setItem(k, v); return true; } catch { return false; } };
  /** A whole key. It comes back only if nothing newer took its place. */
  const key = (k, o = {}, s = local()) => ({ name: cap(NAMES[k]?.[0](parse(get(k, s))) || k), n: weight(k, s), tools: NAMES[k]?.[1] || [], stay: s === session() ? TAB : STAY, drop() { const was = get(k, s); if (was == null) return null; s.removeItem(k); return () => get(k, s) == null && put(k, was, s); }, ...o });
  /** Things in one key: a list, or an object with a name for each. what(value, name) -> the thing, or null for what is not worth a row. */
  function inKey(k, what) {
    const v = parse(get(k)); if (!v || typeof v !== "object" || !Object.keys(v).length) return get(k) == null ? [] : [key(k)]; const arr = Array.isArray(v), pages = NAMES[k]?.[1] || [];
    const l = Object.entries(v).map(([id, x]) => { const w = what(x, id); return w && { n: bulk(x) + (arr ? 0 : text(id)), tools: pages, pages, stay: STAY, ...w, drop() {
      const o = parse(get(k)), sig = JSON.stringify(x), at = arr ? list(o).findIndex((y) => JSON.stringify(y) === sig) : id; if (arr ? at < 0 : !row(o) || !(id in o)) return null; const it = o[at];
      if (arr) o.splice(at, 1); else delete o[id]; if (Object.keys(o).length) { if (!put(k, JSON.stringify(o))) return false; } else local().removeItem(k);
      return () => { const o = parse(get(k)) ?? (arr ? [] : {}); if (arr ? !Array.isArray(o) : !row(o) || id in o) return false; if (arr) o.splice(at, 0, it); else o[id] = it; return put(k, JSON.stringify(o)); };
    } }; }); return l.includes(null) || !l.length ? [key(k)] : l;
  }
  /** Records of a database. after: runs when they went and when they came back. */
  const recs = (d, recs, o, after) => ({ n: recs.reduce((a, [k, v]) => a + text(String(k)) + bulk(v), 0), stay: STAY, ...o, async drop() {
    const kept = await Promise.all(recs.map(async ([k, v]) => [k, await solid(v)])), db = [d, storeOf(d)]; await inDb(db, "readwrite", (s) => { let r; for (const [k] of kept) r = s.delete(k); return r; }); const undone = after?.();
    return async () => { await fill(db, kept); undone?.(); return true; };
  } });
  /** Puts records back, also when the database itself has gone since. */
  const fill = ([d, store], kept) => new Promise((ok, no) => { const q = indexedDB.open(d, 1), late = setTimeout(() => no(new Error("held")), 5000); q.onupgradeneeded = () => q.result.createObjectStore(store); q.onerror = () => { clearTimeout(late); no(q.error); }; q.onsuccess = () => { clearTimeout(late); const b = q.result, t = b.transaction(store, "readwrite"); for (const [k, v] of kept) t.objectStore(store).put(v, k); t.oncomplete = () => { b.close(); ok(); }; t.onabort = t.onerror = () => { b.close(); no(t.error); }; }; });
  const locks = async () => new Set((await navigator.locks?.query().catch(() => null))?.held.map((x) => x.name) || []);

  /* ---------- The things of each kind ---------- */
  const told = () => { const was = get("pb-desk"); put("pb-desk", String(Date.now())); if (was == null) local()?.removeItem("pb-desk"); return told; }; // a desk in another tab looks again
  const byName = (x) => (typeof x?.name === "string" ? { name: x.name || "No name", dir: 1 } : null), byTool = (more) => (x) => (typeof x === "string" ? { name: tool(x), more } : null), last = (v) => String(v).trim().slice(-4);
  const own = {
    "pb-fav": () => inKey("pb-fav", byTool("a favourite")), "pb-rec": () => inKey("pb-rec", byTool("used recently")), "pb-last": () => inKey("pb-last", (x, id) => ({ name: tool(id), more: "its last settings" })),
    "pb-limits": () => inKey("pb-limits", (x) => { const t = byName(x); return t && { ...t, more: "form limits" }; }), "pb-rules": () => inKey("pb-rules", (x) => { const t = byName(x); return t && { ...t, more: "page rules" }; }), "pb-packs": () => inKey("pb-packs", (x) => { const t = byName(x); return t && { ...t, more: "an upload list" }; }),
    // The name of a recipe also stands in pb-steps, and goes there with it.
    "pb-recipes": () => inKey("pb-recipes", (x, id) => ({ name: id, dir: 1, more: "a workflow recipe" })).map((t) => (t.dir ? { ...t, drop() { const back = t.drop(), m = parse(get("pb-steps")); if (back && row(m)) put("pb-steps", JSON.stringify({ ...m, hide: list(m.hide).filter((x) => x !== t.name), last: Object.fromEntries(Object.entries(row(m.last) ? m.last : {}).filter(([k]) => k !== t.name)), ...(m.pin && { pin: list(m.pin).filter((x) => x !== t.name) }) })); return back; } } : t)),
    "pb-gemini-key": () => [local(), session()].filter((s) => get("pb-gemini-key", s)).map((s) => key("pb-gemini-key", { more: get("pb-gemini-key", s).length > 12 && `ends in ${last(get("pb-gemini-key", s))}` }, s)),
    "pdfbachat.signature": () => inKey("pdfbachat.signature", (x, id) => ({ name: id === "sign" ? "Signature" : id === "initials" ? "Initials" : `Initials (${id})`, show: typeof x?.png === "string" && /^data:image\/[\w+.-]+;base64,/.test(x.png) && x.png })),
    async "pb-cvs"() {
      const R = await import("./resumes.js"), s = R.load(); if (s.bad || !s.list.length) return keysOf(["pb-cv", "pb-cvs"]).map((k) => key(k, { name: k === "pb-cvs" ? "List of resumes" : s.bad ? "The open resume" : "The example resume" })); const both = keysOf(["pb-cv", "pb-cvs"]), pages = ["resume-builder"];
      return s.list.map((x) => ({ name: x.name, dir: 1, more: x.at && `changed ${day(x.at)}`, n: x.id === s.open ? weight("pb-cv") + (both.length > 1 ? bulk(x) : 0) : bulk(x), tools: pages, stay: STAY, pages: x.id === s.open ? pages : [], drop() {
        const s = R.load(), i = s.list.findIndex((y) => y.id === x.id), set = s.set, raw = get("pb-cv"); if (i < 0) return null; const [it] = s.list.splice(i, 1), was = s.open === it.id;
        if (!s.list.length) for (const k of ["pb-cv", "pb-cvs"]) local().removeItem(k); else { if (was) s.open = s.list[Math.min(i, s.list.length - 1)].id; if (!R.commit(s)) return false; }
        return () => { const s = R.load(); if (!s.list.length && !set && get("pb-cv") == null) return put("pb-cv", raw); s.list.splice(i, 0, { ...it, name: R.free(s.list, it.name) }); if (set) s.set = true; if (was || s.list.length === 1) s.open = it.id; return R.commit(s); };
      } }));
    },
  };
  own["pb-cv"] = async () => (get("pb-cvs") == null ? own["pb-cvs"]() : []);
  async function ofKeys(g) {
    const v = []; for (const k of keysOf(g.named.list)) v.push(...(own[k] ? await own[k]() : [key(k)]).map((t) => ({ pages: NAMES[k]?.[1] || [], ...t })));
    for (const k of g.named.tab) if (get(k, session()) != null && !(own[k] && get(k) != null)) v.push(...(own[k] ? own[k]() : [key(k, {}, session())]));
    if (g.named.more) for (const k of keysOf([], g.named.more)) { const x = parse(get(k)); v.push(key(k, { name: "Your place in a file", more: x?.p > 0 ? `page ${x.p.toLocaleString()}` : "", tools: [k.startsWith("pb-view") ? "view-pdf" : "read-pdf-aloud"] })); } return v;
  }
  const mine = () => parse(get("pb-versions", session())), title = (x) => String(x.no || x.name || x.t || x.what || x.title || "").trim();
  const books = { bills: [["bills", "bill"], ["items", "item"]], invoices: [["reg", "invoice"], ["chal", "delivery challan"], ["ord", "purchase order"], ["buyers", "saved customer"]], dues: [["people", "customer"]], menu: [["rows", "price"]], meds: [["rows", "medicine"]], papers: [["papers", "paper"]] };
  const things = {
    async desk(g) {
      const v = await rows(["pdfbachat", "hand"]), held = await locks(), me = mine(), fs = Object.values(me?.t || {}).flatMap((T) => list(T.v)).flatMap((x) => list(x.f)), at = (k) => +String(k).split(":")[1], one = (r, o) => recs("pdfbachat", [r], o, told);
      return [...v.filter(([k]) => String(k).startsWith("desk:")).map((r) => one(r, { name: r[1].name || "A paper", dir: 1, more: ago(at(r[0])), stay: HOUR })),
        ...v.filter(([k]) => k === "next").map((r) => one(r, { name: list(r[1].files).map((f) => f.name).join(", ") || "A file", dir: 1, more: "on the way to another tool", stay: "Up to ten minutes" })),
        ...v.filter(([k]) => String(k).startsWith("ver:")).map((r) => { const id = String(r[0]).split(":")[1], f = fs.find((x) => x.k === r[0]), t = one(r, { name: f?.name || "A file from another tab", dir: 1, more: "an earlier version", stay: "Until its tab is closed", busy: id !== me?.id && held.has("pb-tab:" + id) }); return { ...t, async drop() { const back = await t.drop(); lose(r[0], 1); return async () => { lose(r[0], 0); return back(); }; } }; }),
        ...v.filter(([k]) => String(k).startsWith("share:")).map((r) => one(r, { name: list(r[1].files).map((f) => f.name).join(", ") || "A share without files", dir: 1, more: "from the share menu", stay: "Up to ten minutes" })),
        ...v.filter(([k]) => k !== "next" && !/^(desk|ver|share):/.test(k)).map((r) => one(r, { name: "Other record" })), ...(await ofKeys(g))];
    },
    async zip() {
      const by = {}, held = await locks(), l = await rows(["pdfbachat-zip", "keep"]); for (const r of l) (by[String(r[0]).split(":")[0]] ||= []).push(r);
      return Object.entries(by).map(([id, rs]) => { const f = rs.filter(([k, x]) => x instanceof Blob).length; return recs("pdfbachat-zip", rs, { name: rs.find(([k]) => k.endsWith(":zip"))?.[1].name || "A ZIP", dir: 1, more: f ? `with ${plural(f, "changed file")}` : "", tools: ["open-zip"], stay: "While its tab is open, and up to an hour after you last used it", busy: held.has("pb-zip:" + id) }, () => { const was = get("pb-zip"); if (Object.keys(by).length < 2) local()?.removeItem("pb-zip"); return () => was != null && put("pb-zip", was); }); });
    },
    async claim() { const v = await rows(["pdfbachat-claim", "kv"]), c = parse(v.find(([k]) => k === "claim")?.[1]), who = c?.claim?.why || c?.claim?.name; return v.length ? [recs("pdfbachat-claim", v, { name: who ? `Claim ${q(who)}` : "The claim", more: plural(list(c?.bills).length, "bill"), tools: ["expense-claim"], busy: (await locks()).has("pdfbachat-claim") })] : []; },
    // An Undo must not put an open paper among locked ones, so it looks first if a password was set since.
    async mine() {
      const db = ["pdfbachat-mine", "kv"], v = await rows(db), meta = (l) => l.find(([k]) => k === "meta")?.[1], m = meta(v), ids = paperIds(v), o = { tools: ["my-papers"], pages: ["my-papers"], stay: STAY }, more = v.filter(([k]) => BESIDE.test(k)); if (!ids.length && !more.length) return [];
      if (m?.lock) return [{ ...o, name: ids.length ? plural(ids.length, "locked paper") : "Locked groups of My papers", n: v.reduce((a, [k, x]) => a + text(String(k)) + bulk(x), 0), more: "the names cannot be seen here. To remove a single one, open My papers" }];
      const safe = (t) => ({ ...t, async drop() { const back = await t.drop(); return async () => { const now = meta(await rows(db)); if (now?.lock) return false; if (!now && m) await fill(db, [["meta", m]]); return back(); }; } }), g = join(more.map(([, x]) => tidy(x?.d))).groups;
      return [...ids.map((id) => {
        const rs = v.filter(([k]) => ofPaper(k, id)), d = rs.find(([k]) => k[0] === "d")?.[1], f = rs.find(([k]) => k[0] === "f")?.[1], t = recs(db[0], rs, { ...o, name: String(d?.name || "A paper without a name"), dir: 1, more: [d?.end && day(d.end) && `ends ${day(d.end)}`, d?.at && day(d.at) && `added ${day(d.at)}`].filter(Boolean).join(", "), show: f instanceof Blob && /^image\/(png|jpeg|webp|gif)$/.test(f.type) && (() => URL.createObjectURL(f)) });
        return safe(t);
      }), ...(more.length ? [safe(recs(db[0], more, { ...o, name: g.length ? "Groups in My papers" : "When My papers says that a paper ends soon", more: g.map((x) => `\u2068${x.name}\u2069`).join(", ") }))] : [])];
    },
    async letterhead() {
      const v = await rows(["pdfbachat-letterhead", "kv"]); if (!v.length) return keysOf(["pb-letterhead"]).map((k) => key(k)); const f = v.flatMap(([, x]) => list(x));
      const t = recs("pdfbachat-letterhead", v, { name: f.map((x) => stem(x.name || "letterhead")).join(", ") || "Letterhead", dir: 1, tools: ["overlay-pdf"], pages: ["overlay-pdf"] }, () => { const was = get("pb-letterhead"); local()?.removeItem("pb-letterhead"); return () => was != null && put("pb-letterhead", was); }); t.n += weight("pb-letterhead"); return [t];
    },
    async folder() { const v = (await rows(["pdfbachat-folder", "kv"])).filter(([k]) => k === "folder"); return v.map((r) => recs("pdfbachat-folder", [r], { name: r[1]?.name || "A folder", dir: 1, more: "only where it is, not its files" })); },
    async drafts(g) { return [...(await ofKeys(g)), ...(await rows(["pdfbachat-board", "kv"])).map((r) => recs("pdfbachat-board", [r], { name: r[0] === "shared" ? "Shared whiteboard" : "Whiteboard", more: plural(list(r[1]?.o).filter((o) => o && !o.del).length, "drawn thing"), tools: ["whiteboard"], pages: ["whiteboard"] }))]; },
    async ai(g) {
      const by = new Map(); for (const [r, n] of await kit.aiFiles()) { const k = kit.modelOf(r.url)?.[1] || "the program that runs them"; by.set(k, (by.get(k) || 0) + n); } const use = (k) => (/text/.test(k) ? ["transcribe-audio"] : /voice/.test(k) ? [] : ["transcribe-audio"]);
      return [...by].map(([k, n]) => ({ name: cap(k), n, tools: use(k), stay: STAY, async drop() { for (const [r, , c] of await kit.aiFiles()) if ((kit.modelOf(r.url)?.[1] || "the program that runs them") === k) await (await caches.open(c)).delete(r, { ignoreVary: true }); return "The tool downloads it again when it is needed."; } }));
    },
    async copy(g) { return [{ name: "Pages and tools of this site", n: g.n || 0, tools: [], stay: STAY, async drop() { await g.wipe(); return "Opening the site again saves a new copy."; } }]; },
    async old() {
      const one = (s) => stray(s).map((k) => key(k, { name: k }, s)); return [...one(local()), ...one(session()), ...(await strayDbs()).map((d) => ({ name: d, stay: STAY, tools: [], async drop() { await dropDb(d); return "It was a database that no tool here uses."; } }))];
    },
  };
  /** The list of earlier versions of this tab knows that a file is gone, or is back. */
  function lose(k, gone) { const s = mine(); if (!s?.t) return; for (const T of Object.values(s.t)) for (const v of list(T.v)) for (const f of list(v.f)) if (f.k === k) { if (gone) { f.gone = 1; T.low = 1; } else delete f.gone; } put("pb-versions", JSON.stringify(s), session()); }
  /** A book is shown, never thinned out here: a register with a hole in it is worse than none, and the row itself offers a backup. */
  const book = (g) => { const v = parse(g.raw()); return g.fits(v) ? (books[g.id] || []).flatMap(([k, one]) => list(v[k]).filter((x) => row(x) && (title(x) || one !== "price")).map((x) => ({ name: one === "bill" && x.no ? `Bill ${x.no}` : title(x) || "No name", dir: 1, more: [one !== "bill" && one, x.date && (/^\d{4}-\d\d-\d\d$/.test(x.date) ? day(x.date) : x.date)].filter(Boolean).join(", "), n: bulk(x), tools: g.pages, stay: STAY }))) : []; };
  async function thingsOf(g) { await named; return g.keep ? book(g) : (things[g.id] || ofKeys)(g); }

  /* ---------- Look, on the page ---------- */
  /** at: {things, bin: [[name, undo]], all, near: tools open in other tabs, showAll(), drop(thing, i), undo(i), size: bytes of the row} */
  function panel(g, at) {
    const l = at.things, some = at.all ? l : l.slice(0, FEW), same = (f) => l.length > 0 && new Set(l.map(f)).size === 1, oneStay = same((t) => t.stay), oneTool = same((t) => (t.tools || []).join()), b = (t, name, f, fn, cls = ".ghost.small") => el("button.btn" + cls, { type: "button", "aria-label": `${t}, ${name}`, "data-f": f, onclick: fn }, t);
    const used = (ids = []) => ids.length ? ["Used by ", ...ids.flatMap((id, i) => [i ? ", " : "", el("a", { href: `${kit.base()}${id}/` }, tool(id))])] : [];
    const item = (t, i) => {
      const busy = t.busy || t.pages?.some((p) => at.near.has(p)), id = `${g.id}:${i}`, pic = el("div.cl-pic", { hidden: true }), see = t.show && el("button.btn.ghost.small", { type: "button", "aria-expanded": "false", "data-f": "see:" + id, "aria-label": `Show, ${t.name}`, onclick: () => { const on = pic.hidden; pic.hidden = !on; pic.replaceChildren(...(on ? [el("img", { src: typeof t.show === "function" ? t.show() : t.show, alt: t.name, onload: (e) => URL.revokeObjectURL(e.target.src) })] : [])); see.textContent = on ? "Hide" : "Show"; see.setAttribute("aria-label", `${see.textContent}, ${t.name}`); see.setAttribute("aria-expanded", String(on)); } }, "Show");
      return el("li", {}, el("div", {}, el("b", t.dir ? { dir: "auto" } : {}, t.name), el("span", {}, [t.more, t.n != null && inKb(t.n), !oneStay && t.stay !== STAY && t.stay[0].toLowerCase() + t.stay.slice(1)].filter(Boolean).join(", ")), !oneTool && t.tools?.length > 0 && el("span", {}, used(t.tools)), pic), (see || t.drop) && el("p", {}, see, t.drop && (busy ? el("em", {}, "Open in another tab") : b("Remove", t.name, "rm:" + id, () => at.drop(t, i)))));
    };
    return el("div.cl-in", { id: "cl-in-" + g.id, role: "group", "aria-label": g.name },
      at.bin.map(([name], i) => el("p.cl-bin", {}, el("span", {}, "Removed: ", el("bdi", {}, name)), b("Undo", name, `undo:${g.id}:${i}`, () => at.undo(i), ".small"))),
      l.length > 0 && el("p.small", {}, oneTool ? used(l[0].tools) : [], oneTool && l[0].tools?.length ? ". " : "", oneStay ? `Kept: ${l[0].stay[0].toLowerCase()}${l[0].stay.slice(1)}.` : "Kept until you remove it, where it does not say something else."),
      g.keep && el("p.small", {}, l.length ? "To change a single one, open the tool. " : "It cannot be shown one by one. ", "To remove all of it here, tick the row. A backup is offered first."),
      l.length > 0 && el("ul", {}, some.map(item)), l.length > some.length && el("button.lnk", { type: "button", "data-f": "all", onclick: at.showAll }, `Show all ${l.length.toLocaleString()}`),
      !l.length && !g.keep && el("p.small", {}, "Nothing is left of it."));
  }
  return { weigh, old, thingsOf, panel };
}
