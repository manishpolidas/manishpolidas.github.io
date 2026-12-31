// Clear this browser: what this site kept here, what to remove, and what really went. Other sites share this address, so only our own names are ever read or deleted.
import { el, $, size, plural, download, UserError } from "./core.js";
import { dialog, dropzone, meter, busy, toast } from "./ui.js";
import { fits as duesFit } from "./dues.js";
import { stored, inKb, paperIds } from "./stored.js";

/* ---------- Reading storage. A part the browser will not open is BLOCKED; a database another tab holds is HELD. Neither may pass for empty. ---------- */
const BLOCKED = "blocked", HELD = "held", base = () => document.documentElement.dataset.base, wait = (ms) => new Promise((r) => setTimeout(r, ms));
const local = () => { try { return window.localStorage; } catch { return null; } }, session = () => { try { return window.sessionStorage; } catch { return null; } };
const box = () => { const s = local(); if (!s) throw BLOCKED; return s; };
const parse = (raw) => { try { return JSON.parse(raw); } catch { return undefined; } }, many = (v) => (v && typeof v === "object" ? Object.keys(v).length : 0);
/** Opens a database only if it is there: a new one is given up before it is made. */
const openDb = (name) => new Promise((ok, no) => {
  let q, fresh = false, late = false; try { q = window.indexedDB.open(name); } catch { return no(BLOCKED); }
  const t = setTimeout(() => { late = true; no(HELD); }, 3000);
  q.onupgradeneeded = () => { fresh = true; q.transaction.abort(); };
  q.onsuccess = () => { clearTimeout(t); if (late) q.result.close(); else ok(q.result); };
  q.onerror = (e) => { e.preventDefault(); clearTimeout(t); if (fresh) ok(null); else no(BLOCKED); };
});
async function inDb([name, store], mode, fn) {
  const d = await openDb(name); if (!d) return null;
  try { if (!d.objectStoreNames.contains(store)) return null; return await new Promise((ok, no) => { const t = d.transaction(store, mode), q = fn(t.objectStore(store)), late = setTimeout(() => no(HELD), 5000); t.oncomplete = () => { clearTimeout(late); ok(q.result); }; t.onabort = t.onerror = () => { clearTimeout(late); no(BLOCKED); }; }); } finally { d.close(); }
}
const rows = async (db) => { const v = []; await inDb(db, "readonly", (s) => { const q = s.openCursor(); q.onsuccess = () => { const c = q.result; if (c) { v.push([c.key, c.value]); c.continue(); } }; return q; }); return v; };
/** Empties the store, then deletes the database. HELD when another tab keeps it open. */
async function dropDb(db) {
  await inDb(db, "readwrite", (s) => s.clear());
  await new Promise((ok, no) => { const q = window.indexedDB.deleteDatabase(db[0]), t = setTimeout(() => no("emptied"), 3000); q.onsuccess = () => { clearTimeout(t); ok(); }; q.onerror = () => { clearTimeout(t); no(BLOCKED); }; });
}
const weigh = async (r) => { const n = +r.headers.get("content-length"); return n && !r.headers.get("content-encoding") ? n : (await r.blob()).size; };
/** [[address, bytes]] of our entries in one cache, which is never made by asking. */
async function cached(name, ours = () => true) {
  try { if (!(await caches.has(name))) return []; const c = await caches.open(name); return await Promise.all((await c.keys()).filter((r) => ours(r.url)).map(async (r) => { const x = await c.match(r, { ignoreVary: true }); return [r, x ? await weigh(x) : 0]; })); } catch { throw BLOCKED; }
}
const sum = (l) => l.reduce((a, x) => a + x[1], 0);

/* ---------- Everything this site keeps ---------- */
const DESK = ["pdfbachat", "hand"], BOARD = ["pdfbachat-board", "kv"], PLACE = /^pb-(?:read|view)-[0-9a-f]{16}$/;
/** key: [what to call it, the pages that hold it in memory and could write it back] */
const NAMES = {
  "pb-opened": [() => "tools you used on PDFs, and if you want to install this site"], "pb-order": [() => "the order of the desk papers"],
  "pb-zip": [() => "a note that a ZIP is kept"], "pb-zip-tab": [() => "which ZIP belongs to this tab"],
  "pb-desk": [() => "small notes about the desk"], "pb-versions": [() => "a list of earlier versions"], "pb-tabs": [() => "small notes about the desk"], "pb-off": [() => "which desk papers were ticked"],
  "pb-cv": [() => (many(parse(local()?.getItem("pb-cvs"))?.list) ? "" : "resume"), ["resume-builder"]], "pb-cvs": [(v) => (many(v?.list) ? plural(many(v.list), "resume") : "list of resumes"), ["resume-builder"]], "pdfbachat-doc": [() => "document draft", ["create-pdf"]], "pb-hand": [(v) => (many(v) ? plural(many(v), "letter") + " in your handwriting" : "an empty list of handwritten letters"), ["text-to-handwriting", "pdf-to-handwriting"]],
  "pdfbachat.signature": [(v) => [v?.sign && "signature", Object.keys(v || {}).some((k) => k !== "sign") && "initials"].filter(Boolean).join(" and ") || "signature", ["sign-pdf", "edit-pdf"]],
  "pb-moves": [() => "that the move buttons stay open"],
  "pb-flag-words": [() => "your words for Sign here marks", ["annotate-pdf", "edit-pdf"]],
  "pb-scan": [() => "camera choice for scans", ["scan-to-pdf"]],
  "pb-upi": [() => "UPI ID and name for a counter card", ["upi-card"]],
  "pb-office-letters": [() => "letters to offices, with your name and address", ["create-pdf"]],
  "pb-bio": [(v) => "biodata" + (v?.photo ? " with a photo" : ""), ["biodata"]],
  "pb-sos": [() => "emergency card with health facts", ["emergency-card"]],
  "pb-timed": [() => "a timed paper with your answers, its end time and the result", ["timed-practice"]],
  "pb-bubble": [() => "answer sheet draft with its key", ["answer-sheet"]],
  "pb-questions": [() => "question paper draft with its answers", ["question-paper"]],
  "pb-paper": [() => "your last practice paper", ["practice-paper"]],
  "pb-travel": [(v) => "travel list: what you entered for " + plural((v?.list || []).filter((x) => x.k || x.d || x.whole || x.b || x.place).length, "paper"), ["travel-folder"]],
  "pb-front": [(v) => "front page details" + (many(v?.subjects) ? " and " + plural(many(v.subjects), "subject") : ""), ["front-page"]],
  "pb-limits": [(v) => plural(many(v), "set") + " of form limits", ["compress-image", "photo-fitter", "signature-cleaner"]],
  "pb-rules": [(v) => plural(many(v), "set") + " of page rules", ["create-pdf"]],
  "pb-print-shop": [() => "paper and sides for the print shop", ["print-shop"]],
  "pb-rates": [() => "printing prices you typed", ["print-shop"]],
  "pb-letterhead": [() => "how your letterhead is placed", ["overlay-pdf"]],
  "pb-slides": [() => "choices for notes beside slides", ["slide-notes"]],
  "pb-cover": [() => "cover letter draft", ["resume-builder"]],
  "pb-covers": [() => "word and count for exhibit cover sheets", ["exhibit-covers"]],
  "pb-labels": [() => "label papers and last printed prices", ["price-labels", "address-labels"]],
  "pb-addresses": [(v) => (v?.list ? "list of addresses for labels" : "choices for address labels"), ["address-labels"]],
  "pb-visiting": [(v) => "visiting card" + (v?.logo ? " with a logo" : ""), ["visiting-cards"]],
  "pb-letters": [(v) => (v?.list ? "form letter draft with its list" : "form letter draft"), ["form-letters"]],
  "pb-cert": [() => "certificate draft with its names", ["certificates"]],
  "pb-details": [(v) => { const n = many(v?.list); return n ? "your details, for " + plural(n, "person").replace("persons", "people") : "your details"; }, ["my-details"]],
  "pb-apply": [(v) => "ticks and changes for " + plural(Object.keys(v || {}).length, "application"), ["application-papers"]],
  "pb-packs": [(v) => plural(many(v), "upload list"), ["upload-pack"]], "pb-pack-draft": [() => "the upload list you are working on", ["upload-pack"]], "pb-invoice-draft": [() => "the invoice you are working on", ["gst-invoice"]], "pb-recipes": [(v) => plural(many(v), "workflow recipe"), ["workflow"]], "pb-steps": [() => "which steps are on your desk or pinned", ["workflow"]], "pb-gemini-key": [() => "Google Gemini key", ["summarize-pdf", "chat-with-pdf", "translate-pdf", "flashcards-from-pdf"]],
  "pb-fav": [(v) => plural(many(v), "favourite")], "pb-rec": [(v) => plural(many(v), "recent tool")], "pb-task": [() => "the task you last started from"], "pb-last": [(v) => many(v) > 0 && "last settings of " + plural(many(v), "tool")], "pb-ocr-lang": [() => "language of your scans"], "pb-marks": [() => "what your highlight colours mean"], "pb-theme": [() => "light or dark choice"], "pb-skin": [() => "theme you chose"], "pb-look": [() => "normal or stronger colours"], "pb-say": [() => "words or numbers for suggested passwords", ["protect-pdf"]], "pb-size": [() => "text size choice"], "pb-zooms": [() => "a count of zooms on this visit"], "pb-note-name": [() => "your name for notes, on this visit", ["annotate-pdf", "edit-pdf"]], "pb-ease": [() => "how you like to read", ["view-pdf"]],
};
const keysOf = (list, more) => { const s = box(), v = []; for (let i = 0; i < s.length; i++) if (list.includes(s.key(i)) || more?.test(s.key(i))) v.push(s.key(i)); return v; };
const saidOf = (keys) => [...new Set(keys.filter((k) => NAMES[k]).map((k) => { let raw = null; try { raw = local()?.getItem(k) ?? session()?.getItem(k); } catch {} return NAMES[k][0](parse(raw)); }))].filter(Boolean);
/** Kept under a name: in this browser, and for some also in this tab only. */
const named = (list, tab = [], more) => ({
  list, tab, more,
  read() { const got = keysOf(list, more), here = tab.filter((k) => { try { return session()?.getItem(k) != null; } catch { return false; } }), n = more ? got.filter((k) => more.test(k)).length : 0; return [...saidOf([...new Set([...got, ...here])]), ...(n ? ["your place in " + plural(n, "file")] : [])]; },
  wipe() { for (const k of keysOf(list, more)) box().removeItem(k); for (const k of tab) try { session()?.removeItem(k); } catch {} },
});
const desk = named(["pb-desk", "pb-tabs", "pb-order"], ["pb-off", "pb-versions"]), drafts = named(["pb-bio", "pb-questions", "pb-cv", "pb-cvs", "pdfbachat-doc", "pb-hand", "pb-cert", "pb-letters", "pb-addresses", "pb-visiting", "pb-bubble", "pb-timed", "pb-travel", "pb-front", "pb-apply", "pb-cover", "pb-office-letters", "pb-pack-draft", "pb-invoice-draft"]), sign = named(["pdfbachat.signature"]), sos = named(["pb-sos"]), details = named(["pb-details"]), prefs = named(["pb-rates", "pb-flag-words", "pb-moves", "pb-covers", "pb-print-shop", "pb-say", "pb-upi", "pb-scan", "pb-packs", "pb-paper", "pb-limits", "pb-rules", "pb-steps", "pb-slides", "pb-labels", "pb-recipes", "pb-gemini-key", "pb-fav", "pb-rec", "pb-opened", "pb-task", "pb-last", "pb-ocr-lang", "pb-marks", "pb-theme", "pb-skin", "pb-look", "pb-ease", "pb-size"], ["pb-gemini-key", "pb-zooms", "pb-note-name"], PLACE);
/** Bills and invoices: count is what has to be typed to remove them without a backup. */
const book = (key, file, screen, what, fits) => ({
  key, file, screen, fits, keep: true, named: { list: [key], tab: [] },
  raw: () => box().getItem(key),
  about(raw) { const v = parse(raw); if (!fits(v)) return { n: 1, parts: ["1 list that could not be read"] }; const p = what(v); return { n: p.find((x) => x[0])?.[0] || 0, parts: p.filter((x) => x[0]).map((x) => plural(...x)) }; },
  async read() { const raw = this.raw(); if (raw == null) return []; const { parts } = this.about(raw); return parts.length ? parts : ["no " + what({ bills: [], items: [], reg: [], buyers: [] })[0][1] + "s, only your details"]; },
  async wipe() { box().removeItem(key); },
});
const list = (...v) => v.every(Array.isArray), row = (x) => x && typeof x === "object";
const MODELS = [["Xenova/whisper-tiny", "speech to text (Tiny)"], ["Xenova/whisper-base", "speech to text (Base)"], ["Xenova/whisper-small", "speech to text (Small)"], ["onnx-community/Kokoro-82M-v1.0-ONNX", "voices of an earlier tool"]];
const AI = ["transformers-cache", "kokoro-voices"], engine = (u) => u.startsWith(location.origin + base() + "assets/vendor/speech/"), modelOf = (u) => (u.startsWith("https://huggingface.co/") ? MODELS.find(([id]) => u.includes("/" + id + "/")) : null);
const aiFiles = async () => (await Promise.all(AI.map(async (n) => (await cached(n, (u) => engine(u) || modelOf(u))).map((x) => [...x, n])))).flat();
const COPY = /^pdfbachat-([0-9a-f]{8}|engines-\d+)$/, copies = async () => { if (!window.caches) return []; try { return (await caches.keys()).filter((k) => COPY.test(k)); } catch { throw BLOCKED; } };
/** In the installed app the small program stays, empty: without it a file from the share menu would go to the web server. */
const asApp = () => matchMedia("(display-mode:standalone),(display-mode:window-controls-overlay),(display-mode:minimal-ui)").matches;
const helper = async () => { try { return (await navigator.serviceWorker?.getRegistrations())?.filter((r) => r.scope === location.origin + base()) || []; } catch { return []; } };
const GROUPS = [
  { id: "desk", name: "Desk papers and earlier versions", on: true, named: desk, async read() {
    const v = await rows(DESK), p = v.filter(([k]) => String(k).startsWith("desk:")), sent = v.filter(([k]) => String(k).startsWith("share:")).flatMap(([, x]) => x.files || []), next = v.filter(([k]) => k === "next").flatMap(([, x]) => x.files || []), old = v.filter(([k]) => String(k).startsWith("ver:")), odd = v.filter(([k]) => !String(k).startsWith("share:")).length - p.length - old.length - (v.some(([k]) => k === "next") ? 1 : 0);
    return [p.length && `${plural(p.length, "paper")} (${size(p.reduce((a, [, x]) => a + (x.blob?.size || 0), 0))})`, old.length && `${plural(old.length, "file")} of earlier versions (${size(old.reduce((a, [, x]) => a + (x.blob?.size || 0), 0))})`, next.length && `${plural(next.length, "file")} on the way to another tool`, sent.length && `${plural(sent.length, "file")} from the share menu`, odd && plural(odd, "other record"), ...desk.read()].filter(Boolean);
  }, async wipe() { await dropDb(DESK); try { box().setItem("pb-desk", Date.now()); } catch {} desk.wipe(); } }, // the write tells a desk in another tab to look again
  { id: "drafts", name: "Drafts and drawings", on: true, named: drafts, dbs: [BOARD[0]], pages: ["whiteboard"], async read() {
    const v = await rows(BOARD), n = (k) => (v.find((x) => x[0] === k)?.[1]?.o || []).filter((o) => o && !o.del).length;
    return [...drafts.read(), ...v.map(([k]) => `${k === "shared" ? "shared whiteboard" : "whiteboard"} with ${n(k) ? plural(n(k), "drawn thing") : "nothing on it"}`)];
  }, async wipe() { drafts.wipe(); await dropDb(BOARD); } },
  { id: "zip", name: "A ZIP you were working on", on: true, wait: "Not ticked, because there is a ZIP you were working on. To keep it, open it in Open a ZIP and press Zip it up first.", named: { list: ["pb-zip"], tab: ["pb-zip-tab"] }, dbs: ["pdfbachat-zip"], pages: ["open-zip"], async read() {
    const z = await (await import("./zip-work.js")).countZip(); return z.zips ? [`${z.zips === 1 && z.names[0] ? `“${z.names[0]}”` : plural(z.zips, "ZIP")}${z.files ? ` with ${plural(z.files, "changed file")}` : ""} (${size(z.size)})`] : [];
  }, wipe: async () => (await import("./zip-work.js")).wipeZip() },
  { id: "claim", name: "Unfinished expense claim", on: true, wait: "Not ticked, because the claim is not finished. To keep a copy first, open Bills to expense claim and save the unfinished claim.", named: { list: [], tab: [] }, dbs: ["pdfbachat-claim"], pages: ["expense-claim"], async read() {
    const v = await rows(["pdfbachat-claim", "kv"]), c = parse(v.find(([k]) => k === "claim")?.[1]), f = v.filter(([k]) => String(k).startsWith("file:")); return v.length ? [`${plural(c?.bills?.length || 0, "bill")} with ${plural(f.length, "file")} (${size(f.reduce((a, [, x]) => a + (x?.size || 0), 0))})`] : [];
  }, wipe: () => dropDb(["pdfbachat-claim", "kv"]) },
  { id: "mine", name: "My papers", on: true, wait: "Not ticked, because these files are kept only here. Once removed, they are gone for good, unless you also saved them somewhere else.", named: { list: [], tab: [] }, dbs: ["pdfbachat-mine"], pages: ["my-papers"], async read() {
    const v = await rows(["pdfbachat-mine", "kv"]), n = paperIds(v).length, lock = v.find(([k]) => k === "meta")?.[1]?.lock; this.lock = !!lock; return v.length ? [n ? plural(n, lock ? "locked paper" : "kept paper") : "no papers yet"] : [];
  }, wipe: () => dropDb(["pdfbachat-mine", "kv"]) },
  { id: "details", name: "Your details", on: true, named: details, read: async () => details.read(), wipe: async () => details.wipe() },
  { id: "sign", name: "Signature", on: true, named: sign, read: async () => sign.read(), wipe: async () => sign.wipe() },
  { id: "letterhead", name: "Your letterhead", on: true, named: { list: ["pb-letterhead"], tab: [] }, dbs: ["pdfbachat-letterhead"], pages: ["overlay-pdf"], async read() {
    const v = (await rows(["pdfbachat-letterhead", "kv"])).flatMap(([, x]) => (Array.isArray(x) ? x : [])), k = keysOf(["pb-letterhead"]); return v.length ? v.map((x) => `“${String(x.name || "letterhead").replace(/\.[^.]+$/, "")}” (${size(x.blob?.size || 0)})`) : k.length ? ["how your letterhead is placed"] : [];
  }, async wipe() { for (const k of keysOf(["pb-letterhead"])) box().removeItem(k); await dropDb(["pdfbachat-letterhead", "kv"]); } },
  { id: "folder", name: "The folder you save to", on: true, named: { list: [], tab: [] }, dbs: ["pdfbachat-folder"], async read() {
    const v = (await rows(["pdfbachat-folder", "kv"])).filter(([k]) => k === "folder"); return v.length ? [`“${v[0][1]?.name || "a folder"}”, only where it is. The files in it stay`] : [];
  }, wipe: () => dropDb(["pdfbachat-folder", "kv"]) },
  { id: "sos", name: "Emergency card", on: true, named: sos, read: async () => sos.read(), wipe: async () => sos.wipe() },
  { id: "prefs", name: "Saved lists, settings and keys", on: true, named: prefs, read: async () => prefs.read(), wipe: async () => prefs.wipe() },
  { id: "bills", name: "Shop bills", pages: ["pos-billing"], ...book("pb-pos", "shop-backup.json", "Shop billing", (v) => [[v.bills.length, "bill"], [v.items.length, "item"]], (v) => row(v) && list(v.items, v.bills) && [...v.items, ...v.bills].every(row)) },
  { id: "invoices", name: "Invoices, challans and orders", pages: ["gst-invoice"], ...book("pb-inv", "invoice-backup.json", "this page", (v) => [[v.reg.length, "invoice"], [v.chal?.length || 0, "delivery challan"], [v.ord?.length || 0, "purchase order"], [v.rem?.length || 0, "reminder note"], [v.buyers.length, "saved customer"]], (v) => row(v) && row(v.seller) && list(v.reg, v.buyers, v.chal || [], v.ord || []) && [...v.buyers, ...(v.chal || []), ...(v.ord || [])].every(row) && v.reg.every((r) => row(r) && typeof r.no === "string" && Array.isArray(r.rates))) },
  { id: "dues", name: "Dues and receipt book", pages: ["dues-book", "receipt-book"], ...book("pb-dues", "dues-backup.json", "Customer dues book", (v) => [[v.people?.length || 0, "customer"], [v.log?.length || 0, "record"], [v.rec?.length || 0, "receipt"], [v.rem?.length || 0, "reminder note"]], duesFit) },
  { id: "menu", name: "Shop price list", pages: ["price-list"], ...book("pb-menu", "price-list-backup.json", "Price list and menu maker", (v) => [[(v.rows || []).filter((r) => r.p).length, "price"]], (v) => row(v) && v.app === "pb-menu" && list(v.rows) && v.rows.every((r) => row(r) && typeof r.t === "string" && typeof r.p === "string")) },
  { id: "meds", name: "Medicine chart", pages: ["medicine-chart"], ...book("pb-meds", "medicine-chart-backup.json", "Medicine chart", (v) => [[v.rows?.length || 0, "medicine"]], (v) => row(v) && v.app === "pb-meds" && list(v.rows) && v.rows.every((r) => row(r) && typeof r.t === "string" && typeof r.q === "string" && row(r.w) && row(r.qs))) },
  { id: "papers", name: "Household papers list", pages: ["household-papers"], ...book("pb-papers", "papers-list-backup.json", "Household papers index", (v) => [[v.papers?.length || 0, "paper"]], (v) => row(v) && v.app === "pb-papers" && v.v === 1 && list(v.papers) && v.papers.every(row)) },
  { id: "revise", name: "Card sets you are learning", pages: ["flashcards-from-pdf"], ...book("pb-revise", "card-sets-backup.json", "Flashcards from PDF", (v) => [[v.sets?.length || 0, "card set"], [(v.sets || []).reduce((n, s) => n + s.cards.length, 0), "card"]], (v) => row(v) && v.app === "pb-revise" && list(v.sets) && v.sets.every((s) => row(s) && list(s.cards) && s.cards.every(row))) },
  { id: "ai", name: "Downloaded speech files", big: "Big files from huggingface.co that turn speech into text. Nothing of yours is in them. Without them, Audio to text downloads them again.", async read() {
    if (!window.caches) return []; const by = {}; this.n = 0; for (const [r, n] of await aiFiles()) { this.n += n; const k = modelOf(r.url)?.[1] || "the program that runs them"; by[k] = (by[k] || 0) + n; } return Object.entries(by).map(([k, n]) => `${k} ${size(n)}`);
  }, async wipe() { for (const [r, , n] of await aiFiles()) await (await caches.open(n)).delete(r, { ignoreVary: true }); } },
  { id: "copy", name: "Offline copy of this site", big: "The site’s own pages and tools, so they open without internet. Nothing of yours is in it. Opening the site again saves a new copy.", async read() {
    const all = (await Promise.all((await copies()).map((k) => cached(k)))).flat(); this.n = sum(all); return all.length ? [`${plural(all.length, "file")}, ${size(sum(all))}`] : (await helper()).length && !asApp() ? ["the small program that saves the copy"] : [];
  }, async wipe() { if (!asApp()) for (const r of await helper()) await r.unregister(); for (const k of await copies()) await caches.delete(k); } },
];
/** Sizes, the single things of each kind, and what an older version left: stored.js. Last in the list, so that it knows all the others. */
let KIT; const shelf = () => { if (!KIT) { KIT = stored({ local, session, parse, rows, inDb, keysOf, PLACE, NAMES, GROUPS, aiFiles, modelOf, base }); GROUPS.push(KIT.old); KIT.groups = GROUPS; } return KIT; };

/** Reads every kind once: {id: {parts, n: bytes}} or {parts: [], err}. */
async function look(K) { const v = {}; await Promise.all(GROUPS.map(async (g) => { try { const parts = await g.read(); v[g.id] = { parts, n: parts.length ? await K.weigh(g) : 0 }; } catch (e) { if (typeof e !== "string") console.error(e); v[g.id] = { parts: [], err: e === HELD ? HELD : BLOCKED }; } })); return v; }
const INUSE = "In use by another open tab, so it could not be counted", low = (g) => g.name.replace(/^[A-Z](?=[a-z])/, (c) => c.toLowerCase()), cap = (t) => t.replace(/^\p{L}/u, (c) => c.toUpperCase());
const total = (n, bytes, some) => `${n === 1 ? "1 kind of thing" : `${n} kinds of things`}, ${!bytes ? "size not known" : (some ? "at least " : "") + inKb(bytes)}.`, noLook = (shut, none) => (none ? "This browser does not let this page look at what is kept, so nothing can be shown or removed here. A private window or a setting that blocks site data can cause this. You can clear site data in the browser’s own settings." : `This browser did not let this page look at: ${shut.map(low).join(", ")}. Something may still be there.`);
/** The same for the Privacy page (privacy-page.js), which only looks: {kinds: [{name, size, what, stays: [words], site: belongs to the site, lock: has a password, null when not known}], sum, bad}. */
export async function kept() {
  const K = shelf(), s = await look(K), kinds = [], shut = GROUPS.filter((g) => s[g.id].err === BLOCKED); let bytes = 0, some = shut.length;
  for (const g of GROUPS) { const x = s[g.id]; if (x.err === HELD) some = 1; if (!x.parts.length && x.err !== HELD) continue; bytes += x.n || 0;
    const l = g.keep || g.big || x.err ? [] : await K.thingsOf(g).catch(() => []); kinds.push({ name: g.name, size: x.n ? inKb(x.n) : "", what: x.err ? INUSE : cap(x.parts.join(", ")), stays: x.err ? [] : l.length ? [...new Set(l.map((t) => t.stay))] : ["Until you remove it"], site: !!g.big, lock: x.err ? null : !!g.lock }); }
  return { kinds, sum: kinds.length ? total(kinds.length, bytes, some) : "", bad: shut.length ? noLook(shut, shut.length === GROUPS.length || !kinds.length) : "" };
}

/* ---------- Other open tabs ---------- */
const LINE = "pdfbachat-clear", used = (g) => [...(g.pages || []), ...g.named.list.flatMap((k) => NAMES[k]?.[1] || [])];
const phone = () => { try { return new BroadcastChannel(LINE); } catch { return null; } };
let off;
/** Runs in another tab that is told of a removal: it can no longer write what was removed, so an old draft cannot come back. assets/app.js calls it. */
export function stop({ keys = [], tab = [], dbs = [], pages = [], ask, here, moved } = {}) {
  if (here) return; if (ask) { const p = phone(), t = $("#tool")?.dataset.tool; if (p && t) p.postMessage({ here: t }); return p?.close(); } // only asked which tool is open here, nothing was removed
  for (const k of tab) try { session()?.removeItem(k); } catch {}
  if (/^(clear-browser|move-device)$/.test($("#tool")?.dataset.tool)) return; // these two hear themselves, and have to be able to put things back
  if (!off) {
    off = { keys: new Set(), dbs: new Set() }; const no = () => { throw new DOMException("Cleared from another tab", "QuotaExceededError"); }, shut = (k) => off.keys.has(k) || (PLACE.test(k) && off.keys.has("pb-read"));
    const real = local(), set = (k, v) => (shut(String(k)) ? no() : real.setItem(k, v));
    if (real) Object.defineProperty(window, "localStorage", { configurable: true, value: new Proxy(real, { get: (t, k) => (k === "setItem" ? set : typeof t[k] === "function" ? t[k].bind(t) : t[k]), set: (t, k, v) => { set(k, v); return true; }, deleteProperty: (t, k) => { t.removeItem(k); return true; } }) });
    if (window.IDBFactory) { const o = IDBFactory.prototype.open; IDBFactory.prototype.open = function (n, ...a) { return off.dbs.has(n) ? no() : o.call(this, n, ...a); }; }
  }
  // My details needs no stopping: it empties itself when they go, and what is typed there afterwards is new.
  if ($("#tool")?.dataset.tool === "my-details") { keys = keys.filter((k) => k !== "pb-details"); pages = pages.filter((k) => k !== "my-details"); }
  keys.forEach((k) => off.keys.add(k)); dbs.forEach((k) => off.dbs.add(k));
  if (pages.includes($("#tool")?.dataset.tool) && !$(".cl-bar")) document.body.append(el("div.cl-bar", { role: "alert" }, el("p", {}, moved ? "What this page kept was changed from another tab, so it has stopped saving. Reload to see what is kept now." : "What this page kept was cleared from another tab, so it has stopped saving. Finish here, then reload to start fresh."), el("button.btn.ghost.small", { type: "button", onclick: () => location.reload() }, "Reload")));
}
/** Tells the other tabs, and gives them a moment to stop. */
async function hush(gs, moved) {
  const p = phone(), ns = gs.filter((g) => g.named); if (!p || !ns.length) return;
  // The desk needs no stopping: it reads again by itself, and new papers put there are new work.
  const keys = ns.filter((g) => g.id !== "desk").flatMap((g) => g.named.list.filter((k) => NAMES[k]?.[1] || g.keep).concat(g.named.more ? "pb-read" : []));
  p.postMessage({ keys, tab: ns.flatMap((g) => g.named.tab), dbs: ns.flatMap((g) => g.dbs || []), pages: ns.flatMap(used), moved }); await wait(500); p.close();
}

/* ---------- The page ---------- */
function mount(root) {
  const K = shelf();
  try { const s = local(), r = parse(s?.getItem("pb-rec")); if (Array.isArray(r) && r.includes("clear-browser")) { const k = r.filter((x) => x !== "clear-browser"); k.length ? s.setItem("pb-rec", JSON.stringify(k)) : s.removeItem("pb-rec"); } } catch {} // looking here is not something to keep
  const ticks = Object.fromEntries(GROUPS.map((g) => [g.id, !!g.on && !g.wait])), okd = {}, gone = new Map(); let state = {}, working = false, turn = 0, open = null, all = false; const near = new Set(), bin = {};
  const h = el("h2", { tabindex: "-1" }, "What this site kept here"), sumP = el("p.cl-sum", { role: "status" }, "Looking…"), body = el("div"), m = meter(), res = el("div.plate.out", { hidden: true }), warn = el("p.cl-undo", {}, "There is no undo."), go = el("button.btn", { type: "button", disabled: true, onclick: run }, "Remove");
  const runBox = el("section.step.run", { hidden: true }, warn, el("p.acts", {}, go), m.box);
  const dz = dropzone({ accept: ".json", raw: true, small: true, label: "Choose a backup file", onfiles: ([x]) => restore(x.file) }), said = el("p.note", { role: "status", hidden: true });
  const back = el("details.cl-back", {}, el("summary", {}, "Put back a backup of bills, invoices, dues, prices, papers or medicines"), dz.box, said);
  root.append(el("div.plate.work.cl", {}, el("section.step", {}, h, sumP, body), el("section.step", {}, back), runBox), res);

  const has = (id) => state[id]?.parts.length || state[id]?.err === HELD, chosen = () => GROUPS.filter((g) => ticks[g.id] && has(g.id));
  const count = () => {
    const l = chosen(), n = l.length, kb = l.reduce((a, g) => a + (state[g.id].n || 0), 0), work = l.flatMap((g) => state[g.id].parts).filter((x) => /^([\d,]+ )?(resume|biodata|question paper|document draft|kept paper|locked paper)/.test(x)); // hours of work are named before they go
    warn.replaceChildren(...(n ? [`${plural(n, "kind")}${kb ? `, ${inKb(kb)}` : ""}. `, work.length && el("b", {}, `With ${work.length > 1 ? work.slice(0, -1).join(", ") + " and " : ""}${work.at(-1)}. `), "There is no undo."].filter(Boolean) : ["Nothing is ticked."]));
    go.textContent = n ? "Remove what is ticked" : "Tick what to remove"; go.disabled = !n || working;
  };
  /** Reads everything again and draws the list. Ticks stay, except on bills that changed since they were backed up. */
  async function refresh() {
    const me = ++turn, v = await look(K); if (me !== turn) return; const g0 = GROUPS.find((g) => g.id === open), in0 = g0 && (v[open].parts.length ? await K.thingsOf(g0).catch((e) => { console.error(e); return null; }) : []); if (me !== turn) return; state = v;
    for (const g of GROUPS) if (g.keep && okd[g.id] && !same(g)) { delete okd[g.id]; ticks[g.id] = false; }
    const on = document.activeElement?.dataset || {}, any = GROUPS.some((g) => has(g.id)), shut = GROUPS.filter((g) => state[g.id].err === BLOCKED), part = (f) => GROUPS.filter((g) => f(g) && (has(g.id) || bin[g.id]?.length)).map((g) => line(g, in0)), mine = part((g) => g.on), keep = part((g) => g.keep), big = part((g) => g.big);
    const kinds = GROUPS.filter((g) => has(g.id)), some = kinds.some((g) => state[g.id].err) || shut.length, sumN = kinds.reduce((a, g) => a + (state[g.id].n || 0), 0); sumP.hidden = !any;
    if (any) sumP.replaceChildren(el("b", {}, total(kinds.length, sumN, some)), " Only in this browser. Nobody else can see it from another device.");
    body.replaceChildren(...[
      shut.length && el("p.bad", { role: "alert" }, noLook(shut, shut.length === GROUPS.length || !any)),
      !any && !shut.length && el("p.cl-none", {}, "This site has kept nothing here."),
      mine.length && el("p.small", {}, "Untick what you want to keep."), mine.length && el("ul.cl-list", {}, mine),
      keep.length && el("h3", {}, "Bills, books and lists"), keep.length && el("p.small", {}, "Not ticked, because this browser may have the only copy. Ticking one offers a backup first."), keep.length && el("ul.cl-list", {}, keep),
      big.length && el("h3", {}, "Downloads that belong to the site"), big.length && el("ul.cl-list", {}, big),
      any && el("p.small.cl-not", {}, "This is what this site kept. Files in Downloads and the history of the browser are not in this list."),
    ].filter(Boolean));
    if (on.g) body.querySelector(`[data-g="${on.g}"]`)?.focus(); else if (on.f) to(on.f);
    runBox.hidden = !any; busy(any); count();
  }
  /* Look: one row open at a time. Taking one thing away has an Undo for as long as this page is open. */
  const to = (...fs) => fs.some((f) => { const n = body.querySelector(`[data-f="${CSS.escape(f)}"]`); n?.focus(); return n; });
  /** Which tools are open in other tabs. They answer through stop(). */
  async function ring() { const p = phone(); if (!p) return; const got = new Set(); p.onmessage = (e) => e.data?.here && got.add(e.data.here); p.postMessage({ ask: 1 }); await wait(400); p.close(); near.clear(); for (const t of got) near.add(t); }
  async function see(g) { all = false; open = open === g.id ? null : g.id; if (open) await ring(); await refresh(); }
  async function drop(g, t, i) {
    if (working) return; working = true; count(); let r; const say = (x) => { toast(x); };
    try { await ring(); r = t.pages?.some((p) => near.has(p)) ? 0 : await t.drop(); } catch (e) { if (typeof e !== "string") console.error(e); r = false; }
    if (typeof r === "function") (bin[g.id] ||= []).push([t.name, r]); working = false; await refresh(); // the tick of the row stays as it was
    if (r === 0) say("It is open in another tab. Close that tab first."); else if (r === false) say("This browser did not let it be removed. Close other tabs of this site and try again."); else if (r == null) say("It was already gone."); else if (typeof r === "string") say(`${t.name} removed. ${r}`);
    if (typeof r === "function") to(`undo:${g.id}:${bin[g.id].length - 1}`); else to(`rm:${g.id}:${i}`, "look:" + g.id) || h.focus();
  }
  async function undo(g, i) {
    if (working) return; working = true; const [name, back] = bin[g.id][i]; let ok = false; try { ok = await back(); } catch (e) { console.error(e); } if (ok) bin[g.id].splice(i, 1); working = false; await refresh();
    toast(ok ? `${name} is back.` : "It could not be put back. There may be no room, or something newer has its place."); to(ok ? "look:" + g.id : `undo:${g.id}:${i}`);
  }
  const same = (g) => { try { return g.raw() === okd[g.id].raw; } catch { return false; } };
  function line(g, inside) {
    const s = state[g.id], note = el("small.cl-note", { hidden: true }), tell = () => { const o = okd[g.id]; note.hidden = !o; note.textContent = o ? (o.file ? `Backup saved as ${o.file}. Check that it is in your Downloads before you remove.` : "No backup was saved.") : ""; };
    const i = el("input", { type: "checkbox", checked: ticks[g.id] && !!has(g.id), disabled: !has(g.id), "data-g": g.id, onchange: async () => { if (i.checked && g.keep && !(okd[g.id] && same(g))) { i.checked = false; const ok = await ask(g); tell(); i.checked = ok; i.focus(); } ticks[g.id] = i.checked; count(); } });
    const mine = open === g.id, kb = s.parts.length ? inKb(s.n) : "", lookB = (s.parts.length || bin[g.id]?.length) && el("button.btn.ghost.small", { type: "button", "aria-expanded": String(mine), "aria-controls": mine && "cl-in-" + g.id, "aria-label": [mine ? "Close" : "Look", g.name, kb].filter(Boolean).join(", "), "data-f": "look:" + g.id, onclick: () => see(g) }, mine ? "Close" : "Look");
    tell(); return el("li" + (mine ? ".on" : ""), {}, el("label", {}, i, el("b", {}, g.name), kb && el("em", {}, kb), el("i", {}, s.err === HELD ? INUSE : cap(s.parts.join(", ")) || "Nothing left"), (g.big || g.wait) && el("small", {}, g.big || g.wait), note), lookB,
      mine && (inside ? K.panel(g, { things: inside, bin: bin[g.id] || [], all, near, showAll: async () => { all = true; await refresh(); to(`rm:${g.id}:10`); }, drop: (t, i) => drop(g, t, i), undo: (i) => undo(g, i) }) : el("p.bad", {}, "Could not be read.")));
  }
  /** Before bills are ticked: a backup, or the count typed by hand. */
  async function ask(g) {
    let raw; try { raw = g.raw(); } catch { return false; } if (raw == null) { refresh(); return false; }
    const { n, parts } = g.about(raw), err = el("p.bad", { hidden: true, role: "alert" }), i = el("input", { type: "text", inputmode: "numeric", autocomplete: "off", id: "cl-n", onkeydown: (e) => { if (e.key === "Enter") { e.preventDefault(); i.closest("form").querySelectorAll(".acts button")[1].click(); } } });
    const how = await dialog("Save a backup first?", el("div", {}, el("p", {}, `${g.name}: ${parts.join(", ") || "only your details"}. ${g.screen === "this page" ? "The backup is a file you can put back at the bottom of this page." : `The backup is a file you can put back with Restore in ${g.screen}, or at the bottom of this page.`} Nothing is removed until you press the Remove button.`), n > 0 && el("div.fld", {}, el("label", { for: "cl-n" }, `To go on without a backup, type ${n}`), i), err), [
      { label: "Save backup", value: () => "file" },
      { label: "Tick without a backup", ghost: true, value: () => { if (!n || i.value.replace(/[\s,]/g, "") === String(n)) return "none"; err.textContent = `Type ${n} in the box to go on without a backup.`; err.hidden = false; i.focus(); return false; } },
      { label: "Keep them", ghost: true, value: () => null }]);
    if (!how) return false;
    if (how === "file") { try { raw = g.raw(); } catch { return false; } download(new Blob([raw], { type: "application/json" }), g.file); }
    okd[g.id] = { raw, file: how === "file" && g.file }; return true;
  }
  /** A backup made here or by Shop billing, put back where its page looks for it. */
  async function restore(f) {
    const say = (t, bad) => { said.textContent = t; said.hidden = false; said.classList.toggle("bad", !!bad); };
    try {
      const v = parse((await f.text()).replace(/^\ufeff/, "")), g = GROUPS.find((x) => x.keep && x.fits(v)); if (!g) throw new UserError("That is not a backup of bills, invoices, dues, a price list, a papers list or a medicine chart from this site.");
      const old = g.raw(); if (old != null && g.about(old).parts.length && !(await dialog("Replace what is here?", el("p", {}, `${g.name} in this browser: ${g.about(old).parts.join(", ")}. The backup has ${g.about(JSON.stringify(v)).parts.join(", ") || "only your details"}, and takes their place.`), [{ label: "Replace", value: () => true }, { label: "Cancel", ghost: true, value: () => null }]))) return;
      const raw = JSON.stringify(v); try { box().setItem(g.key, raw); } catch { throw new UserError("This browser did not let the backup be saved. Its storage may be full or turned off."); }
      if (g.raw() !== raw) throw new UserError("The backup could not be put back."); gone.delete(g.id); await refresh(); say(`${g.name} put back: ${g.about(raw).parts.join(", ") || "your details"}.`);
    } catch (e) { say(e instanceof UserError ? e.message : "This browser does not let this page save here, so the backup was not put back.", true); }
  }
  async function run() {
    const gs = chosen(); if (!gs.length || working) return;
    working = true; open = null; count(); res.hidden = true; body.inert = true; const had = state, why = {};
    m.set(0.1, "Asking other tabs to stop saving…"); await hush(gs.filter((g) => !g.keep || (okd[g.id] && same(g))));
    for (const [i, g] of gs.entries()) {
      m.set(0.2 + (0.6 * i) / gs.length, `Removing: ${g.name}`);
      if (g.keep && !(okd[g.id] && same(g))) { why[g.id] = "changed"; continue; } // a bill made since the backup is not in the backup
      try { await g.wipe(); } catch (e) { why[g.id] = typeof e === "string" ? e : BLOCKED; if (typeof e !== "string") console.error(e); }
    }
    m.set(0.9, "Reading again…"); await wait(400); await refresh();
    const went = [], left = [];
    for (const g of gs) { const s = state[g.id]; if (!why[g.id] && !s.err && !s.parts.length) { went.push(g); delete bin[g.id]; gone.set(g.id, 1); ticks[g.id] = !!g.on && !g.wait; delete okd[g.id]; } else left.push(el("li", {}, el("b", {}, g.name), el("i", {}, trouble(g, why[g.id] || s.err, s)))); }
    const rest = GROUPS.filter((g) => !gs.includes(g) && has(g.id)), blind = GROUPS.filter((g) => !gs.includes(g) && state[g.id].err === BLOCKED), hd = el("b", { tabindex: "-1", role: "heading", "aria-level": "2" }, !left.length ? "Removed" : went.length ? "Not everything was removed" : "Nothing was fully removed");
    res.replaceChildren(...[
      el("div.verdict" + (left.length ? ".cl-no" : ""), {}, hd, !left.length && el("span", {}, "Checked by reading this browser again")),
      left.length && el("h3", {}, "Could not be removed"), left.length && el("ul.cl-res.cl-bad", {}, left),
      went.length && left.length && el("h3", {}, "Removed"), went.length && el("ul.cl-res", {}, went.map((g) => el("li", {}, el("b", {}, g.name), el("i", {}, cap(had[g.id].parts.join(", ")) || "What was left of it")))),
      rest.length && el("h3", {}, "Still here"), rest.length && el("ul.cl-res", {}, rest.map((g) => el("li", {}, el("b", {}, g.name), el("i", {}, cap(state[g.id].parts.join(", ")) || "In use by another open tab")))),
      blind.length && el("p.bad", {}, `Not checked, because this browser did not allow it: ${blind.map(low).join(", ")}.`),
      el("p.note", {}, "Files in Downloads and your browser history are not touched. If this site is open in other tabs, close them too: they can still show what was open there."),
    ].filter(Boolean));
    m.done(); working = false; body.inert = false; count(); res.hidden = false; hd.focus({ preventScroll: true }); res.scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" });
  }
  function trouble(g, why, s) {
    if (why === "changed") return "Something was added after you ticked this, so nothing was removed. Tick it again to back up the new list.";
    if (why === "emptied") return `${g.name} were emptied, but another tab still holds their storage open. Close other tabs of this site and try again.`;
    if (why === HELD) return `${g.name} could not be removed. Close other tabs of this site and try again.`;
    if (why === BLOCKED) return "This browser did not allow it. Try again, or clear site data in the browser’s own settings.";
    return `Still here: ${s.parts.join(", ")}. Close other tabs of this site and try again.`;
  }
  /* Something of ours changed in another tab: show it, and say so if it is a thing that had just been removed. */
  let soon; const wrote = new Set(), again = () => { clearTimeout(soon); soon = setTimeout(async () => { if (working) return again(); await refresh(); const b = GROUPS.filter((g) => gone.has(g.id) && has(g.id) && g.named?.list.some((k) => wrote.has(k))); wrote.clear(); if (!b.length) return; b.forEach((g) => gone.delete(g.id)); toast(`${b.map((g) => g.name).join(", ")}: saved again by another open tab. Close that tab, then remove again.`); res.hidden = true; }, 300); };
  const KEEP = new Set(GROUPS.filter((g) => g.keep).map((g) => g.key)), OURS = new Set(GROUPS.flatMap((g) => g.named?.list || []));
  addEventListener("storage", (e) => { if (e.newValue != null && (NAMES[e.key]?.[1] || KEEP.has(e.key))) wrote.add(e.key); if (OURS.has(e.key) || PLACE.test(e.key) || e.key === null) again(); }); // a visit to any page notes a recent tool, which is not worth a warning
   document.addEventListener("visibilitychange", () => { if (!document.hidden) again(); });
  ring(); return refresh();
}
// Move to another device (move.js) works from the same list of what is kept.
export { BLOCKED, NAMES, PLACE, hush, rows, shelf };
export default { "clear-browser": { mount } };
