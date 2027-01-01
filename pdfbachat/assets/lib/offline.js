// Offline ready check: the line under "Choose a file". It says whether every part of this tool is stored on the device, gets the missing ones on a tap, and greys the place for files when a part is missing and there is no internet.
// offline.json comes from the build and names the parts of each tool with size and fingerprint. sw.js keeps the same two stores: one for each version of the site, one for engines. Look: offline.css.
import { L, LANGS, RELAXED, coming, fetchPart as early, el, $, $$ } from "./core.js";
import { startLangs } from "./langs.js";
import { parts, room } from "./ui.js";

const D = document, BASE = D.documentElement.dataset.base, V = new URL($('script[src*="app.js?v="]')?.src || location.href).searchParams.get("v");
const CODE = "pdfbachat-" + V, ENG = "pdfbachat-engines-1", NOTE = "pdfbachat-engines-0", SW = navigator.serviceWorker, isEngine = (p) => /^assets\/(vendor|fonts)\//.test(p);
const mb = (n) => (n / 1048576).toFixed(1) + " MB", names = (l) => { l = l.map((k) => LANGS[k]); return l.length > 1 ? l.slice(0, -1).join(", ") + " and " + l.at(-1) : l[0]; };
const wait = (ms) => new Promise((r) => setTimeout(r, ms));

/* ---------- Is there internet? Only an answer of the site counts, not what the browser believes. A HEAD request goes past the saved copy. ---------- */
export async function online() {
  const a = new AbortController(), t = setTimeout(() => a.abort(), 6000);
  try { await fetch(BASE + "tools.json?" + Date.now(), { method: "HEAD", cache: "no-store", signal: a.signal }); return true; } catch { return false; } finally { clearTimeout(t); }
}
parts.online = online;

/* ---------- An engine is fetched before core.js asks for it: a load that failed once would be remembered there, and "Try again" could never work. ---------- */
const OF = { lib: ["vendor/pdf-lib.js"], js: ["vendor/pdfjs/pdf.min.mjs", "vendor/pdfjs/pdf.worker.min.mjs"], zip: ["lib/own/zip.js"], marked: ["lib/own/md.js"], qr: ["lib/own/qr.js"], diff: ["lib/own/diff.js"] };
for (const k in OF) {
  const get = L[k]; let sure = null, what = /^(lib|js)$/.test(k) ? "the PDF parts" : "a part of this tool";
  L[k] = () => (sure ||= Promise.all(OF[k].map((f) => early(BASE + "assets/" + f, what))).catch((e) => { sure = null; throw e; })).then(get);
}
/** The PDF engine, fetched but not started while nothing else is going on, for pages that take a PDF. Not where data is saved or the line is very slow: there it waits for the first file. */
export function warm() {
  const c = navigator.connection; if (room || c?.saveData || /2g/.test(c?.effectiveType || "") || !$$('#tool input[type="file"]').some((i) => /pdf/i.test(i.accept))) return;
  const calm = window.requestIdleCallback ? (f) => requestIdleCallback(f, { timeout: 8000 }) : (f) => setTimeout(f, 800), get = async () => { try { for (const k of ["js", "lib"]) for (const f of OF[k]) await early(BASE + "assets/" + f, "the PDF parts", { priority: "low" }); } catch { /* it is asked for again with the first file */ } };
  const go = () => setTimeout(() => calm(get), 1200); D.readyState === "complete" ? go() : addEventListener("load", go, { once: true });
}

/* ---------- What the tool needs, as its choices stand ---------- */
const known = (v) => String(v).replace("both", "hin+eng").split("+").filter((k) => LANGS[k]);
/** Languages to read, from the choices on the page. Empty: reading is switched off. */
function langsOf(how) {
  if (how !== "pick" && how !== "turn") return known(how);
  const ticks = $$('#tool input[id^="o-l_"]'); if (ticks.length) return ticks.filter((i) => i.checked).flatMap((i) => known(i.id.slice(4).replace(/-[^-]*$/, "")));
  const sel = $$("#tool select").filter((s) => [...s.options].some((o) => o.value === "eng")); if (sel.length) return [...new Set(sel.filter((s) => !s.closest(".fld[hidden]")).flatMap((s) => known(s.value)))];
  return [...new Set([...(how === "turn" ? ["hin", "eng"] : []), ...startLangs()])];
}
let list = null; // offline.json of this version
const manifest = async () => { if (list) return list; const m = await (await fetch(BASE + "offline.json")).json(); return m.v === V ? (list = m) : null; };
coming.size = async (url) => { const p = new URL(url, location.href).pathname.slice(BASE.length), f = (await manifest())?.files.find((x) => x[0] === p); return f && { gz: f[2], raw: f[3] }; };
const TOOL = $("#tool")?.dataset.tool, PAGE = location.pathname.slice(BASE.length).replace(/index\.html$/, "");
function needs(m) {
  const t = m.tools[TOOL], langs = t.ocr ? langsOf(t.ocr) : [], ix = new Set([...m.base, ...m.pdf, ...t.parts]);
  if (langs.length) [...m.ocr.all, ...m.ocr[RELAXED ? "relaxed" : "simd"], ...langs.map((l) => m.ocr.lang[l])].forEach((i) => ix.add(i));
  const files = [...ix].map((i) => { const [path, hash, gz, raw] = m.files[i]; return { path, hash, gz, raw, lang: langs.find((l) => m.ocr.lang[l] === i) }; });
  files.push({ path: PAGE, hash: "", gz: 9000, raw: 40000 }); return { files, langs };
}
const stored = async (name) => (await caches.has(name)) ? new Set((await (await caches.open(name)).keys()).map((r) => new URL(r.url).pathname.slice(BASE.length))) : new Set();
/** The version of the program that answers without internet, or "" when none does. It also takes this page over if it does not have it yet. */
async function guard() {
  const w = (await SW.getRegistration(BASE))?.active; if (!w) return "";
  const c = new MessageChannel(), got = new Promise((r) => { c.port1.onmessage = (e) => r(e.data); }); w.postMessage({ ask: 1, take: !SW.controller }, [c.port2]); return Promise.race([got, wait(1500).then(() => "")]);
}

/* ---------- Getting the parts ---------- */
const hex = async (b) => [...new Uint8Array(await crypto.subtle.digest("SHA-256", b))].slice(0, 6).map((x) => x.toString(16).padStart(2, "0")).join("");
class Newer extends Error {}
async function fetchPart(f, seen) {
  for (const cache of ["default", "reload"]) {
    const a = new AbortController(); let t = setTimeout(() => a.abort(), 20000); const r = await fetch(BASE + f.path, { cache, headers: { "x-part": "1" }, signal: a.signal }); if (!r.ok) throw r.status > 499 || r.status === 429 ? new Error(f.path + " " + r.status) : new Newer(f.path);
    const bits = []; let n = 0; for (const rd = r.body.getReader(); ; ) { const { done, value } = await rd.read(); clearTimeout(t); if (done) break; t = setTimeout(() => a.abort(), 20000); bits.push(value); n += value.length; seen(Math.min(1, n / f.raw) * f.gz); }
    const b = await new Blob(bits).arrayBuffer(); if (f.hash ? (await hex(b)) !== f.hash : !new TextDecoder().decode(b).includes("app.js?v=" + V)) continue;
    await (await caches.open(isEngine(f.path) ? ENG : CODE)).put(BASE + f.path, new Response(b, { headers: { "content-type": r.headers.get("content-type") || "", "content-length": String(b.byteLength) } })); return seen(f.gz);
  }
  throw new Newer(f.path);
}

/* ---------- The line ---------- */
const NET = {
  gemini: "This tool needs the internet. When you press the button, the text of the pages goes to Google’s Gemini service with your own key. The file itself is not sent.",
  peer: "This tool needs a connection to the other device. Your files go straight to it and are stored nowhere in between.",
};
const ALSO = { "read-pdf-aloud": "Some voices of a browser need the internet.", whiteboard: "Inviting someone needs the internet." };
const said = el("span", { role: "status", tabindex: "-1" }), prog = el("span.ofl-n", { "aria-hidden": "true" }), btn = el("button.lnk", { type: "button", onclick: () => tap() }), how = el("details", { hidden: true }, el("summary", {}, "How can I check this myself?"), el("ol", {}, ["Wait for Ready.", "Switch off the internet, or use airplane mode.", "Choose your file and save the result. Then close the page before you connect again."].map((x) => el("li", {}, x))));
const line = el("div.ofl", {}, el("p", {}, said, prog, btn), how);
let off = false, job = null, last = "", tapped = null, grey = null;
function draw({ text = "", label = "", steps = false, wall = false, tone = "" }) {
  if (said.textContent !== text) said.textContent = text; prog.textContent = ""; line.dataset.tone = tone; const had = line.contains(D.activeElement) && D.activeElement !== $("summary", how); btn.textContent = label; btn.hidden = !label; how.hidden = !steps; if (!steps) how.open = false;
  if (had) (label ? btn : steps ? $("summary", how) : said).focus(); // the keyboard keeps its place when the button goes
  line.classList.toggle("ofl-on", !!text && tone !== "ok"); wallOf(wall); place();
}
/** The place for files, grey and shut. Files that are open already stay as they are. */
function wallOf(on) {
  on = on && !D.body.classList.contains("busy"); grey = on; for (const b of $$("#tool .drop")) { b.classList.toggle("ofl-shut", on); for (const c of b.children) if (c !== line) c.inert = on; }
}
const shut = (e) => { if (!grey) return; const drop = e.type === "click" ? e.target.closest?.(".drop") && !line.contains(e.target) : e.dataTransfer?.types?.includes("Files") || e.clipboardData?.files.length; if (drop) { e.preventDefault(); e.stopImmediatePropagation(); } };
for (const n of ["click", "drop", "paste"]) addEventListener(n, shut, true);
function place() {
  const root = $("#tool"), d = $$(".drop", root).find((x) => !x.classList.contains("small") && !x.parentNode.closest("[hidden]"));
  if (d) { if (line.parentNode !== d) { const p = $$(":scope > p", d).find((x) => !x.classList.contains("bad")); p ? p.after(line) : d.append(line); } } else if (line.nextSibling !== root) root.before(line);
  line.classList.toggle("ofl-top", !d);
}

/** Looks at what is really stored, and says so. */
async function look() {
  if (job || btn.dataset.go) return; // "Reload the page first" stays until that is done
  const me = (look.n = (look.n || 0) + 1), late = () => me !== look.n || job;
  if (TOOL === "p2p-share" || TOOL === "translate-pdf" || $$('#tool input[type="password"]').some((i) => i.offsetParent && /^AIza|key/i.test(i.placeholder))) return draw({ text: NET[TOOL === "p2p-share" ? "peer" : "gemini"], tone: off ? "no" : "" });
  let m = null; try { m = await manifest(); } catch { /* neither saved nor reached */ } if (late()) return; const gone = off ? "No internet, and this tool is not ready." : "";
  if (!m) return draw(off ? { text: gone, label: "Connect once and tap here", wall: true, tone: "no" } : { label: "Use it without internet" });
  const { files, langs } = needs(m), [code, eng, ver] = await Promise.all([stored(CODE), stored(ENG), guard()]); if (late()) return;
  const miss = files.filter((f) => !(isEngine(f.path) ? eng : code).has(f.path)), left = miss.reduce((a, f) => a + f.gz, 0), have = langs.filter((l) => !miss.some((f) => f.lang === l)), lack = langs.filter((l) => !have.includes(l)), also = ALSO[TOOL] ? " " + ALSO[TOOL] : "", mine = !!ver && SW.controller;
  look.miss = miss; look.left = left; look.files = files;
  if (mine && !miss.length) {
    keep(files); const model = m.tools[TOOL].model;
    if (model) return draw({ text: `${off ? "No internet. " : ""}The parts of this page are stored here. The ${model} comes from huggingface.co when it is first used, and is needed too.`, tone: off ? "no" : "" });
    return draw({ text: (off ? `No internet. This tool is ready${langs.length ? " for " + names(langs) : ""}.` : `Ready${langs.length ? " for " + names(langs) : ""}. You can switch off the internet now.`) + also, steps: true, tone: "ok" });
  }
  if (mine && have.length && miss.every((f) => f.lang)) return draw(off ? { text: `No internet. This tool is ready for ${names(have)}, not for ${names(lack)}.`, tone: "no" } : { text: `Ready for ${names(have)}. ${names(lack)} ${lack.length > 1 ? "need" : "needs"} ${mb(left)} more.`, label: "Get it too", tone: "ok" });
  draw(off ? { text: gone, label: "Connect once and tap here", wall: true, tone: "no" } : { label: tapped && miss.length ? `Go on (${mb(left)} left)` : "Use it without internet" + (left > 1048576 ? ` (${mb(left)})` : ""), text: tapped || "" });
}
/** Remembered for sw.js, which gets these parts again when the site has a new version. */
async function keep(files) {
  const more = files.map((f) => f.path).filter(isEngine), v = JSON.stringify({ id: TOOL, page: PAGE, more }); if (last === v) return; last = v;
  try { await (await caches.open(NOTE)).put(BASE + "offline-ready/" + PAGE, new Response(v, { headers: { "content-type": "application/json" } })); } catch { last = ""; }
}
async function tap() {
  if (job) return; if (btn.dataset.go) return location.reload();
  draw({ text: off ? "Looking for the internet" : "Getting ready", steps: !off }); const turn = (job = {}), end = async () => { if (job === turn) job = null; await look(); };
  if (!(await online())) { off = true; await end(); const t = said.textContent; if (off && t.startsWith("No internet")) said.textContent = t.replace("No internet", "Still no internet"); return; } off = false; wallOf(false); if (said.textContent !== "Getting ready") said.textContent = "Getting ready"; how.hidden = false;
  try {
    // "Clear this browser" may have taken the helper away.
    if (!(await SW.getRegistration(BASE))) await SW.register(BASE + "sw.js", { scope: BASE });
    const m = await manifest(); if (!m) throw new Newer(); const { files } = needs(m), [code, eng] = await Promise.all([stored(CODE), stored(ENG)]), todo = files.filter((f) => !(isEngine(f.path) ? eng : code).has(f.path)), all = todo.reduce((a, f) => a + f.gz, 0), raw = todo.reduce((a, f) => a + f.raw, 0), got = new Map(); turn.raw = raw;
    const tell = () => { prog.textContent = all > 104858 ? `, ${(([...got.values()].reduce((a, b) => a + b, 0)) / 1048576).toFixed(1)} of ${mb(all)}` : ""; }; tell();
    const q = [...todo]; let bad = null; await Promise.all(Array.from({ length: 6 }, async () => { while (q.length && !bad) { const f = q.shift(); try { await fetchPart(f, (n) => { got.set(f, n); tell(); }); } catch (e) { bad ||= e; } } })); if (bad) throw bad;
    // The helper of this very version has to be at work before anything is called ready.
    for (let i = 0; i < 40 && (await guard()) !== V; i++) { if (i % 10 === 0) await (await SW.getRegistration(BASE))?.update().catch(() => {}); await wait(500); }
    if ((await guard()) !== V) throw new Error("no helper"); tapped = null; return end();
  } catch (e) {
    console.warn(e); job = null;
    if (e?.name === "QuotaExceededError" || (await full(turn.raw))) { tapped = `There is no room for it on this device. ${mb(turn.raw)} are needed.`; return look(); }
    if (e instanceof Newer) { draw({ text: "This site was just updated. Reload the page first.", label: "Reload", tone: "no" }); btn.dataset.go = "1"; return; }
    off = !(await online()); tapped = "It is not ready yet."; return look();
  }
}
const full = async (n) => { try { const e = await navigator.storage.estimate(); return !!n && e.quota - e.usage < n; } catch { return false; } };

/* ---------- When to look again ---------- */
let asked = 0;
async function ask() { asked = Date.now(); const was = off; off = !(await online()); if (was !== off || !look.done) look.done = true, await look(); }
export async function start() {
  if (!TOOL || room || !SW || !window.caches || !window.isSecureContext || !crypto.subtle) return;
  await SW.ready; if (navigator.onLine === false) off = true; await look(); ask();
  const soon = () => { clearTimeout(soon.t); soon.t = setTimeout(look, 250); };
  $("#tool").addEventListener("change", soon); $("#tool").addEventListener("click", soon); D.addEventListener("pb-busy", soon); SW.addEventListener("controllerchange", soon);
  addEventListener("online", ask); addEventListener("offline", () => { off = true; ask(); look(); });
  const back = () => { if (!D.hidden && Date.now() - asked > 5000) { soon(); ask(); } }; addEventListener("focus", back); D.addEventListener("visibilitychange", back); setInterval(() => off && !D.hidden && ask(), 15000);
  if ("BroadcastChannel" in window) new BroadcastChannel("pdfbachat-clear").addEventListener("message", () => { last = ""; setTimeout(look, 1500); });
}
