// node pdfbachat/_src/check-keys.mjs : fails if a page keeps something under a name that "Clear this browser" (assets/lib/clean.js) does not know.
// 1. Every text in the code that looks like one of our names (pb-..., pdfbachat...) has to be in clean.js, or in NOT below with its reason.
// 2. Every place that writes to storage, or opens a database or a cache, has to use such a name, a constant that holds one, or a helper that is given one.
// 3. A key that clean.js names has to be in one of its lists too, or it would be shown nowhere.
import fs from "node:fs";
import path from "node:path";
const root = path.join(path.dirname(new URL(import.meta.url).pathname), ".."), clean = fs.readFileSync(root + "/assets/lib/clean.js", "utf8"), bad = [];

// Our kind of name, but nothing is kept under it.
const NOT = { "pb-busy": "event", "pb-result": "event", "pb-tidy": "event", "pb-flds": "event", "pb-fail": "event", "pb-out": "event", "pb-tab": "lock", "pdfbachat-clear": "channel between tabs", "pb-read": "start of pb-read-<file>, see PLACE", "pb-view": "start of pb-view-<file>, see PLACE", "pb-probe": "written and deleted at once", "pb-acting-move": "for one change of page, deleted on arrival", "pb-acting-seen": "set once in a tab, so the opening show does not repeat", "pb-ink-seen": "set once in a tab, so the opening show does not repeat", "pb-ink": "for one change of page, deleted on arrival", "pb-kite": "for one change of page, deleted on arrival", "pb-table": "for one change of page, deleted on arrival", "pb-works": "for one change of page, deleted on arrival" };
const FILES = { "lib/clean.js": 1, "lib/stored.js": 1 }, SKIP = /[\\/](vendor|fonts)[\\/]|all\.css$/;
const walk = (d) => fs.readdirSync(d, { withFileTypes: true }).flatMap((e) => (e.isDirectory() ? walk(d + "/" + e.name) : /\.(js|mjs)$/.test(e.name) ? [d + "/" + e.name] : []));
const files = [...walk(root + "/assets").filter((f) => !SKIP.test(f) && !FILES[path.relative(root + "/assets", f)]), root + "/_src/build.mjs"];

const between = (a, b) => { const i = clean.indexOf(a), j = clean.indexOf(b, i); if (i < 0 || j < 0) { console.error(`check-keys: "${a}" was not found in clean.js. If it was renamed, change this check too.`); process.exit(1); } return clean.slice(i, j); };
const code = (t) => t.replace(/(^|\s)\/\/.*$/gm, "$1"), texts = (t) => [...t.matchAll(/(["'`])((?:pb-|pdfbachat)[\w.-]*)\1/g)].map((m) => m[2]);
const NAMES = new Set([...between("const NAMES = {", "\n};").matchAll(/"((?:pb-|pdfbachat)[\w.-]*)":\s*\[/g)].map((m) => m[1])), listed = code(clean.replace(between("const NAMES = {", "\n};"), "")).replace(between("function mount(", "export default"), "");
const inLists = new Set(texts(listed)), books = new Set([...listed.matchAll(/book\("([\w.-]+)"/g)].map((m) => m[1])), knows = (k) => (NAMES.has(k) && inLists.has(k)) || books.has(k) || (k.startsWith("pdfbachat") && !NAMES.has(k) && inLists.has(k));
for (const k of NAMES) if (!inLists.has(k)) bad.push(`clean.js: "${k}" has a name but is in no list, so it is never shown`);

const seen = new Set(), at = (t, i) => t.slice(0, i).split("\n").length, isPlace = (k) => /^pb-(read|view)-/.test(k);
for (const f of files) {
  const t = code(fs.readFileSync(f, "utf8")), name = path.relative(root, f), say = (i, m) => bad.push(`${name}:${at(t, i)}  ${m}`);
  for (const m of t.matchAll(/["'`]((?:pb-|pdfbachat)[\w.-]*)/g)) {
    const k = m[1].replace(/-$/, ""), rest = t.slice(m.index + 1), made = isPlace(m[1]); if (/^pdfbachat-?$|^pdfbachat-engines-\d+$/.test(m[1]) && /^_src\/build\.mjs$|\/offline\.js$/.test(name)) continue; // the offline copy, see COPY
    if (/editor\.js$/.test(name) && /NM: P\.PDFString\.of\($/.test(t.slice(m.index - 20, m.index))) continue; // the name of a mark inside a PDF
    if (/^pb-?$/.test(m[1])) { say(m.index, `a key is put together from parts: "${rest.slice(0, 30)}". Write it out`); continue; }
    if (made || knows(k)) { seen.add(k); continue; } if (NOT[k]) continue; if (/rtc\.js$/.test(name) && k === "pdfbachat") continue;
    if (/\.(css|js|html|json|zip|pdf|svg|png)$/.test(k) || /^(pb-o|pdfbachat\.)$/.test(k)) continue;
    say(m.index, `"${k}" is not in clean.js. Give it a line in NAMES and put it in a list, or name the reason in NOT here`);
  }
  // What a constant or a first argument holds
  const holds = (x) => { const m = new RegExp(`\\b${x.replace(/[^\w]/g, "\\$&")}\\s*=\\s*(["'\`])([^"'\`]*)\\1`).exec(t); return m ? m[2] : null; };
  const writes = [...t.matchAll(/\b(?:localStorage|sessionStorage)\s*(?:\.setItem\(\s*|\[)([^\],)]+)|\bindexedDB\.open\(\s*([^,)]+)|\bcaches\.open\(\s*((?:[^,()]|\([^()]*\))+)|\)\.setItem\(\s*([^,)]+)/g)];
  for (const m of writes) for (const x of (m[1] || m[2] || m[3] || m[4]).trim().replace(/^[^?]*\? /, "").split(" : ")) { // "a ? B : C" is two names
    const lit = /^(["'`])([^"'`$]*)/.exec(x), v = lit ? lit[2] : /^[a-z]$/.test(x) ? null : holds(x); if (/^(C|VEN)$/.test(x) && name === "_src/build.mjs") continue;
    if (v == null) { if (/^[a-z]$|^(key|name)$/.test(x)) continue; // a helper: its key is a text elsewhere, and rule 1 finds it
      const from = new RegExp(`import\\s*\\{[^}]*\\b${x}\\b`).test(t); if (x === "KEY" && /window\.pbMotion\("\w+", "pb-[\w-]+"/.test(t)) continue; /* move.js: the name is in the call, and the first check above reads it there */ if (!from) say(m.index, `writes under ${x}, and this check cannot tell which name that is`); continue; }
    if (!/^(pb-|pdfbachat)/.test(v)) say(m.index, `writes under "${v}". Names of this site start with pb- or pdfbachat, so that other sites on this address are left alone`);
  }
}
if (/document\.cookie\s*=/.test(files.map((f) => fs.readFileSync(f, "utf8")).join("\n"))) bad.push("a page writes a cookie, which clean.js does not know");
if (bad.length) { console.error(`Kept, but not named in clean.js:\n  ${bad.join("\n  ")}`); process.exit(1); }
console.log(`check-keys: ${seen.size} names used in ${files.length} files, all of them known to clean.js`);
const idle = [...NAMES, ...books].filter((k) => !seen.has(k)); if (idle.length) console.log(`Known, but not used any more: ${idle.join(", ")}`);
