// node pdfbachat/_src/test-search.mjs : does the search find the right tool, near the top? It needs no browser. --list shows every answer. It exits with 1 when something got worse than the marks at the end.
import fs from "node:fs"; import { tools, aliases } from "./tools.mjs"; import { search, page } from "../assets/lib/search.js";
const L = fs.readFileSync(new URL("./search-queries.tsv", import.meta.url), "utf8").split("\n"), jobs = aliases.filter((a) => !a.same), sets = []; for (const l of L) { if (l[0] === "#") sets.push([l.slice(2), []]); else if (l.trim()) { const [q, w] = l.split("\t"); sets.at(-1)[1].push([q, w.split("|")]); } }
let bad = 0; const ids = new Set([...tools, ...jobs].map((t) => t.id)), show = process.argv.includes("--list"), t0 = performance.now(); let n = 0;
for (const [name, qs] of sets) {
  let first = 0, three = 0, any = 0; const miss = [];
  for (const [q, want] of qs) { n++; for (const w of want) if (!ids.has(w)) { bad++; console.error(`${q}: there is no tool ${w}`); } const r = search(tools, q, jobs), l = r.hits.map((h) => h.t.id), at = l.findIndex((x) => want.includes(x)) + 1; if (!l.length) { bad++; console.error(`${q}: nothing at all`); } first += at === 1; three += at > 0 && at < 4; any += at > 0; const row = `${q} [${want.join(" or ")}]: ${at || "not listed"}. ${l.slice(0, 3).join(", ")}${r.sure === null ? " (only the most used)" : r.sure ? "" : " (closest)"}`; if (show || at !== 1) miss.push(row); }
  console.log(`${name}: ${qs.length} searches, right tool first ${first}, in the first three ${three}, listed ${any}`); if (miss.length) console.log("  " + miss.join("\n  ")); if (three < qs.length * 0.95) { bad++; console.error(`${name}: fewer than 95 of 100 in the first three`); }
}
// The name of every tool finds that tool first, and so does the name it had before.
for (const t of tools) { const l = search(tools, t.name, jobs).hits.map((h) => h.t.id); if (l[0] !== t.id) { bad++; console.error(`${t.name}: finds ${l.slice(0, 3).join(", ")} first`); } }
// "Use it like an app" is no tool: found by its words, and only when nothing else is meant.
for (const q of ["install", "app", "desktop", "desktop app", "open with", "add to home screen", "install on iphone", "android app", "double click", "instalar", "インストール", "uninstall app"]) if (!page(q)) { bad++; console.error(`${q}: does not find “Use it like an app”`); }
for (const q of ["merge", "expense app", "share pdf", "open", "open pdf", "home", "apply for passport", "job application", "photo of screen", "remove password", "download", "phone photo", "share", "share menu"]) if (page(q)) { bad++; console.error(`${q}: finds “Use it like an app”`); }
const ms = (performance.now() - t0) / (n + tools.length); console.log(`${ms.toFixed(1)} ms for each search`); if (bad) process.exit(1);
