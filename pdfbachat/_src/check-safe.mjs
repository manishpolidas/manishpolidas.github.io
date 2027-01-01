// node pdfbachat/_src/check-safe.mjs : fails when the site could call an address nobody agreed to, when text of a person could run as code, or when a file of an engine is not the one we know.
// It reads the sources as text, so it finds what is written, not everything that can happen. What a check cannot judge is in a list below with its reason. A new line of that kind stops here until someone has looked at it.
// After an engine was changed on purpose: change its version in engines.json, then run this with --engines to take the new fingerprints.
import fs from "node:fs"; import path from "node:path"; import crypto from "node:crypto"; import { fileURLToPath } from "node:url"; import { execFile } from "node:child_process"; import os from "node:os";
const R = path.resolve(path.dirname(fileURLToPath(import.meta.url)), ".."), bad = [], rel = (f) => path.relative(R, f).split(path.sep).join("/"), at = (t, i) => t.slice(0, i).split("\n").length;
const walk = (d) => fs.readdirSync(d, { withFileTypes: true }).flatMap((x) => (x.isDirectory() ? walk(path.join(d, x.name)) : [path.join(d, x.name)])), own = walk(path.join(R, "assets")).filter((f) => !/[\\/]vendor[\\/]/.test(f) && /\.(js|css|svg)$/.test(f) && !/all\.css$/.test(f)), src = new Map(own.map((f) => [rel(f), fs.readFileSync(f, "utf8")]));

/* ---------- 0. Can every file be read? ---------- */
// A name given twice or a bracket too few stops a whole file, and only the browser says so. One process per file at a time would be slow, so a few run side by side.
const js = own.filter((f) => f.endsWith(".js")), one = (f) => new Promise((ok) => execFile(process.execPath, ["--experimental-default-type=module", "--check", f], (e, _, err) => { if (e) bad.push(`${rel(f)}  cannot be read: ${(/^\w*Error: .*$/m.exec(err)?.[0] || String(e)).slice(0, 160)}`); ok(); }));
await Promise.all(Array.from({ length: Math.max(2, os.availableParallelism()) }, async () => { while (js.length) await one(js.pop()); }));

/* ---------- 1. Addresses ---------- */
// Called from the page. Each belongs to one feature, and the Privacy page (privacy.mjs) names it.
const CALLS = [["https://generativelanguage.googleapis.com/v1beta/models/", /^assets\/lib\/ai\.js$/, "AI with the person's own key"], ["stun:stun.l.google.com", /^assets\/lib\/rtc\.js$/, "the connection helper, when it is switched on"], ["https://huggingface.co/", /^assets\/lib\/clean\.js$/, "only a name: which stored speech model to delete. The engine itself fetches the model from there"]];
// Links that a person taps, and names of file formats that are never fetched.
const LINKS = [["https://aistudio.google.com/apikey", /^assets\/lib\/ai\.js$/], ["https://", /^assets\/lib\/apply-rules\.js$/]], NAMES = /^http:\/\/(ns\.adobe\.com|purl\.org\/dc|schemas\.microsoft\.com\/office|schemas\.openxmlformats\.org|www\.daisy\.org\/z3986|www\.idpf\.org\/2007|www\.w3\.org)\//, WORDS = [["https://example.com", /^assets\/lib\/ops-pages\.js$/]];
for (const [f, t] of src) for (const m of t.matchAll(/\b(?:https?:\/\/|wss?:\/\/|ftp:\/\/|stuns?:|turns?:)[a-z0-9][^\s"'`<>)\\]*/gi)) if (!NAMES.test(m[0]) && ![...CALLS, ...LINKS, ...WORDS].some(([a, re]) => m[0].startsWith(a) && re.test(f))) bad.push(`${f}:${at(t, m.index)}  the address ${m[0].slice(0, 80)} is in no list. If the page calls it, the Privacy page has to say so too`);
for (const [f, t] of src) for (const m of t.matchAll(/["'`]\/\/[a-z0-9-]+\.[a-z]{2,}/gi)) bad.push(`${f}:${at(t, m.index)}  an address without https in front: ${m[0]}`);
// Every way to ask for something, and what it asks for. "ours": a file of this site or something made in the page.
const ASKS = { "assets/app.js": ['base + "tools.json"', 'base + "jobs.json"'], "assets/home.js": ['base + "tools.json"'], "assets/tool.js": ['document.documentElement.dataset.base + "tools.json"'], "assets/lib/stored.js": ['kit.base() + "tools.json"'], "assets/lib/offline.js": ['BASE + "tools.json?" + Date.now(), {', "u", 'BASE + "offline.json"', "BASE + f.path, {"], "assets/lib/core.js": ["url, init), coming.size"], "assets/lib/cert.js": ['here + "casual.ttf"'], "assets/lib/hand.js": ['F + (o.hand === "own" ? "casual" : o.hand) + ".ttf"'], "assets/lib/html2pdf.js": ["u"], "assets/lib/editor.js": ["s.png"], "assets/lib/ai.js": ['API + model + (onText ? ":streamGenerateContent?alt=sse" : ":generateContent"), {'] };
for (const [f, t] of src) if (/\.js$/.test(f)) {
  for (const m of t.matchAll(/(?<![\w.$])(?:window\.|self\.|globalThis\.)?fetch\(/g)) { const a = t.slice(m.index + m[0].length, m.index + m[0].length + 120); if (!(ASKS[f] || []).some((x) => a.startsWith(x))) bad.push(`${f}:${at(t, m.index)}  fetch(${a.slice(0, 50).split("\n")[0]} is in no list. Write down in ASKS what it asks for`); }
  for (const m of t.matchAll(/\b(XMLHttpRequest|WebSocket|EventSource|WebTransport|sendBeacon|importScripts)\b/g)) bad.push(`${f}:${at(t, m.index)}  ${m[1]} is not used on this site`);
  for (const m of t.matchAll(/\bnew (?:Shared)?Worker\((?!new URL\("\.{1,2}\/)/g)) bad.push(`${f}:${at(t, m.index)}  a worker from an address that is not written out`);
  for (const m of t.matchAll(/\bRTCPeerConnection\(/g)) if (f !== "assets/lib/rtc.js") bad.push(`${f}:${at(t, m.index)}  only rtc.js connects to another browser`);
  for (const m of t.matchAll(/\bimport\(\s*(?!["'`]\.{1,2}\/)([^)]{1,60})/g)) if (!/^(base \+ "assets\/|`\.{1,2}\/|D \+ "speech\.js")/.test(m[1])) bad.push(`${f}:${at(t, m.index)}  import(${m[1]}: only parts of this site are loaded`);
} else for (const m of t.matchAll(/@import|url\(\s*["']?(?!data:|%23|["']?(?:fonts|\.\.?)\/|#|["'])/g)) bad.push(`${f}:${at(t, m.index)}  a style that loads from elsewhere`);
// Two engines would go to a public store for their own parts when nobody tells them where these are.
for (const [f, l] of Object.entries({ "assets/lib/core.js": ['workerPath: V + "', 'corePath: V + "', 'langPath: V + "', "isEvalSupported: false", "enableXfa: false"], "assets/lib/transcribe.js": ["wasmPaths = { mjs: D + ", "allowLocalModels = false"] })) for (const x of l) if (!src.get(f).includes(x)) bad.push(`${f}  "${x}" is gone. Without it the engine takes its own way`);

/* ---------- 2. Text that could run as code ---------- */
// Each place that turns text into a page, by its first words, with the reason why it is safe.
const SAFE = {
  "assets/lib/business.js": { "sheet.innerHTML = html;": "paperOf() puts every typed value through esc()" }, "assets/lib/challan.js": { "sheet.innerHTML = page(A, v, use,": "page() puts every typed value through esc()", "sh.innerHTML = `<style>:host": "our own styles" }, "assets/lib/order.js": { "sheet.innerHTML = page(A, v, use, picUrl": "page() puts every typed value through esc()" },
  "assets/lib/create.js": { '"insertHTML", h)': "insert() is given clean(), esc() or fixed marks", "page.innerHTML = html; load.last": "load() is given text from clean() or our own letters, esc() for plain text", "page.innerHTML = was?.html ? clean(": "clean() keeps only safe marks" },
  "assets/lib/paper-rules.js": { "page.innerHTML = undo.was": "what stood on the same page a moment ago" }, "assets/lib/copyable.js": { "a.innerHTML = x; return a.value": "x is one mark such as &amp;, cut out by the pattern in front, and it lands in a text box" },
  "assets/lib/acting.js": { "p.innerHTML = SIGN": "our own drawing, written in this file" },
  "assets/lib/large.js": { "c.lastChild.innerHTML = html([{ s: short }]": "html() uses esc()" }, "assets/lib/html2pdf.js": { "f.srcdoc = html; document": "given by sealed(): no scripts, no network, and a rule that forbids both" }, "assets/lib/ops-to.js": { "view.srcdoc = sealed(": "sealed()" },
  "assets/lib/resume.js": { "f.srcdoc = `<!DOCTYPE html><meta http-equiv=": "a rule that forbids scripts and network stands first" }, "assets/lib/zipdesk.js": { "t.innerHTML = s; return": "only drawings written in this file" }, "assets/lib/grid.js": { "b.innerHTML = `<svg": "our own drawings" }, "assets/lib/biodata.js": { "i.innerHTML = `<svg": "our own drawings" }, "assets/lib/practice.js": { "i.innerHTML = `<svg": "our own drawings" }, "assets/lib/colour-split.js": { "s.innerHTML = `<svg": "our own drawings" }, "assets/lib/print-shop.js": { "s.innerHTML = `<svg": "our own drawings" }, "assets/lib/upright.js": { 'tag.innerHTML = st === "turned" ? ARROW : ""': "our own drawing", 't.innerHTML = st === "turned" ? ARROW : ""': "our own drawing" }, "assets/lib/zip-room.js": { "arrow.innerHTML = back": "our own drawing" }, "assets/lib/mine.js": { 'box.insertAdjacentHTML("afterbegin", GLASS)': "our own drawing" },
};
const used = new Set();
for (const [f, t] of src) if (/\.js$/.test(f)) {
  for (const m of t.matchAll(/[\w.$?!()[\]]*\.(?:innerHTML|outerHTML|srcdoc)\s*\+?=(?!=)|[\w.$]*\.insertAdjacentHTML\(|\bcreateContextualFragment\(|\bsetHTMLUnsafe\(|\bdocument\.write(?:ln)?\(|"insertHTML",/g)) {
    const full = t.slice(m.index, m.index + 400), value = full.slice(m[0].length).replace(/^\s*"[a-z]+",\s*/, "").trimStart(), text = /^(["'])(?:(?!\1)[^\\]|\\.)*\1|^`[^`]*`/.exec(t.slice(m.index + m[0].length).replace(/^\s*"[a-z]+",\s*/, "").trimStart())?.[0];
    if (text && !text.includes("${")) continue; // a fixed text
    const why = Object.keys(SAFE[f] || {}).find((k) => full.includes(k) && full.indexOf(k) < 12); if (why) { used.add(f + why); continue; }
    if (text && [...text.matchAll(/\$\{([^}]*)\}/g)].every(([, x]) => /^(esc\([^()]*\)|[A-Z]{2,}|css)$/.test(x))) continue;
    bad.push(`${f}:${at(t, m.index)}  ${(m[0] + " " + value).slice(0, 90).split("\n")[0]}  may turn text into a page. Use textContent or el(), or give the reason in SAFE`);
  }
  for (const m of t.matchAll(/\beval\(|\bnew Function\(|\bset(?:Timeout|Interval)\(\s*["'`]|["'`]javascript:/g)) bad.push(`${f}:${at(t, m.index)}  ${m[0]} runs text as code`);
  for (const m of t.matchAll(/<[a-z][^<>]{0,200}?\son[a-z]{3,}\s*=/gi)) bad.push(`${f}:${at(t, m.index)}  a handler inside a text of a page: ${m[0].slice(-40)}`);
  for (const m of t.matchAll(/setAttribute\(\s*["'`]on/g)) bad.push(`${f}:${at(t, m.index)}  a handler set as text`);
}
for (const f in SAFE) for (const k in SAFE[f]) if (!used.has(f + k)) bad.push(`check-safe.mjs: ${f} has no “${k}” any more. Take it out of SAFE`);
// The built pages: no handlers in the tags, and nothing loaded from elsewhere. A link to another site is only a link.
for (const f of [path.join(R, "index.html"), ...fs.readdirSync(R).map((d) => path.join(R, d, "index.html")).filter((f) => fs.existsSync(f))]) {
  const t = fs.readFileSync(f, "utf8").replace(/<script[\s\S]*?<\/script>/g, (x) => x.slice(0, x.indexOf(">") + 1)); for (const m of t.matchAll(/<[a-z][^>]*?\son[a-z]{3,}\s*=/g)) bad.push(`${rel(f)}  a handler in a tag: ${m[0].slice(-40)}`);
  for (const m of t.matchAll(/<(?:script|img|iframe|source|video|audio|embed|object)\b[^>]*?\b(?:src|data)="(?!\/pdfbachat\/|data:)[^"]*"|<link\b[^>]*>/g)) if (!m[0].startsWith("<link") || (!/rel="canonical"/.test(m[0]) && !/href="\/pdfbachat\//.test(m[0]))) bad.push(`${rel(f)}  loads from elsewhere: ${m[0].slice(0, 100)}`);
}

/* ---------- 3. Engines ---------- */
const E = path.join(R, "_src/engines.json"), list = JSON.parse(fs.readFileSync(E, "utf8")), V = path.join(R, "assets/vendor"), sum = (f) => crypto.createHash("sha256").update(fs.readFileSync(f)).digest("hex"), files = walk(V).filter((f) => !/LICENSE/.test(path.basename(f))), is = new Map(files.map((f) => [path.relative(V, f).split(path.sep).join("/"), f])), of = (p) => list.find((e) => e.at.some((a) => p === a || (a.endsWith("/") && p.startsWith(a))));
if (process.argv.includes("--engines")) { for (const e of list) e.files = Object.fromEntries([...is].filter(([p]) => of(p) === e).map(([p, f]) => [p, sum(f)]).sort()); fs.writeFileSync(E, JSON.stringify(list, null, 1) + "\n"); console.log("engines.json has the fingerprints of " + is.size + " files"); }
for (const [p, f] of is) { const e = of(p); if (!e) bad.push(`assets/vendor/${p}  belongs to no engine in engines.json`); else if (e.files[p] !== sum(f)) bad.push(`assets/vendor/${p}  is not the file we know from ${e.name} ${e.version}. Was it changed on purpose? See the first lines of this check`); }
for (const e of list) { for (const p in e.files) if (!is.has(p)) bad.push(`assets/vendor/${p}  is gone`); if (e.says && !fs.readFileSync(path.join(V, e.says[0]), "utf8").includes(e.says[1])) bad.push(`${e.name}: the file itself does not say ${e.says[1]}`); }

if (bad.length) { console.error(`check-safe: ${bad.length} to look at\n  ${bad.join("\n  ")}`); process.exit(1); }
console.log(`check-safe: ${src.size} files, ${CALLS.length} known addresses, ${used.size} reviewed places that write HTML, ${is.size} engine files unchanged (${list.map((e) => `${e.name} ${e.version}`).join(", ")})`);
