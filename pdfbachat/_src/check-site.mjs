// node pdfbachat/_src/check-site.mjs : fails if two pages disagree about the tools, or a link leads nowhere. build.mjs runs it at its end.
// tools.mjs is the only list. The count, the menu, the drawers, the search (tools.json), the site map and the version at the foot of every page are held against it here, in the files as they were written.
import fs from "node:fs"; import path from "node:path"; import { fileURLToPath } from "node:url"; import { cats, tools, aliases } from "./tools.mjs";
const R = path.resolve(path.dirname(fileURLToPath(import.meta.url)), ".."), B = "/pdfbachat/", N = tools.length, bad = [], read = (f) => fs.readFileSync(path.join(R, f), "utf8"), say = (f, m) => bad.push(`${f}: ${m}`);
const ids = tools.map((t) => t.id), every = new Set(ids), short = new Set(aliases.map((a) => a.id)), known = new Set([...every, ...short, "about", "privacy"]), twice = [...ids, ...short].filter((x, i, l) => l.indexOf(x) !== i); if (twice.length) say("tools.mjs", `named twice: ${twice.join(", ")}`);
const differ = (f, what, got) => { const l = new Set(got), gone = ids.filter((x) => !l.has(x)), more = [...l].filter((x) => !every.has(x)); if (gone.length || more.length || got.length !== N) say(f, `${what} has ${got.length} of ${N} tools${gone.length ? `, without ${gone.slice(0, 5).join(", ")}` : ""}${more.length ? `, and knows ${more.slice(0, 5).join(", ")}, which are no tools` : ""}`); };
const links = (html) => [...html.matchAll(/<a [^>]*?href="\/pdfbachat\/([a-z0-9-]+)\/"/g)].map((m) => m[1]);
differ("tools.json", "the search", JSON.parse(read("tools.json")).map((t) => t.id)); differ("offline.json", "the list for use without internet", Object.keys(JSON.parse(read("offline.json")).tools));
if (!read("manifest.webmanifest").includes(`"${N} PDF tools`)) say("manifest.webmanifest", "another count");
// The app: its address must never change (it would be another app for those who have it), shortcuts lead to pages with a picture, and only sw.js tells of the share menu, because only a worker can take such files without a server.
{ const m = JSON.parse(read("manifest.webmanifest")), bad = (t) => say("manifest.webmanifest", t); if (m.id !== B || m.start_url !== B || m.scope !== B) bad("the app got another address"); if (m.share_target) bad("tells of the share menu without the worker"); if (!read("sw.js").includes(`"action":"${B}share/"`)) say("sw.js", "does not tell of the share menu");
  for (const s of m.shortcuts) { if (!every.has(s.url.slice(B.length, -1))) bad(`the shortcut ${s.name} leads to ${s.url}`); for (const i of s.icons) if (!fs.existsSync(path.join(R, i.src.slice(B.length)))) bad(`has no picture ${i.src}`); } }
const pages = ["index.html", ...fs.readdirSync(R).filter((d) => fs.existsSync(path.join(R, d, "index.html"))).map((d) => d + "/index.html")], foot = /<p id="ver" data-no="\d+">[^<]*<\/p>/, first = foot.exec(read("index.html"))?.[0], v = /const V="(\w+)"/.exec(read("sw.js"))?.[1], marks = new Map(), there = new Map(), later = [];
for (const f of pages) {
  const t = read(f); if (/http-equiv="refresh"/.test(t)) { const to = /url=\/pdfbachat\/([a-z0-9-]*)\/?"/.exec(t)?.[1]; if (!known.has(to)) say(f, `sends people on to ${to}, which is no page`); continue; }
  const id = path.dirname(f); if (id !== "." && !known.has(id)) say(f, "belongs to no tool. Delete the folder, or send its old links on, as pdf-to-audio does");
  for (const m of t.matchAll(/\b(?:All )?(\d+) (?:free )?(?:PDF )?tools\b(?!:)/g)) if (+m[1] !== N) say(f, `says “${m[0]}”, there are ${N}`);
  const cut = (a, b) => { const i = t.indexOf(a); return i < 0 ? "" : t.slice(i, t.indexOf(b, i)); };
  differ(f, "the menu", links(cut('<details class="menu">', "</details></nav>").replace(/<div class="mnu-top">.*?<details class="mnu-look">/s, "")));
  if (id === ".") { const d = cut('<div class="drawers">', '<details id="jobs"'); differ(f, "the drawers", links(d)); for (const c of cats) { const n = +new RegExp(`<details id="${c.id}".*?<small>(\\d+) tools`, "s").exec(d)?.[1], is = tools.filter((x) => x.cat === c.id).length; if (n !== is) say(f, `the drawer “${c.name}” says ${n}, it holds ${is}`); } }
  else differ(f, "the list at the foot", links(cut('<nav class="sitemap"', "</nav>")));
  if (foot.exec(t)?.[0] !== first || !first) say(f, "shows another version at its foot"); if ([...t.matchAll(/\?v=(\w+)/g)].some((m) => m[1] !== v)) say(f, "asks for files of another version");
  marks.set(f, new Set([...t.matchAll(/\sid="([^"]+)"/g)].map((m) => m[1])));
  for (const m of t.matchAll(/\s(?:href|src)="(\/pdfbachat\/[^"]*|#[^"]*)"/g)) { const [p, mark] = m[1].split("#"), q = p.split("?")[0]; if (q) { if (!there.has(q)) { const x = path.join(R, q.slice(B.length)); there.set(q, fs.existsSync(x) && (!fs.statSync(x).isDirectory() || fs.existsSync(path.join(x, "index.html")))); } if (!there.get(q)) { say(f, `links to ${m[1]}, which is not there`); continue; } } if (mark && (!q || /\/$/.test(q))) later.push([f, q ? q.slice(B.length) + "index.html" : f, mark]); }
}
for (const [f, to, mark] of later) if (!marks.get(to)?.has(mark)) say(f, `links to #${mark} on ${to}, where nothing has that name`);
for (const id of known) if (!pages.includes(id + "/index.html")) say(id, "has no page");
for (const m of read("sitemap.xml").matchAll(/<loc>[^<]*\/pdfbachat\/([^<]*)<\/loc>/g)) if (m[1] && !known.has(m[1].slice(0, -1))) say("sitemap.xml", `names ${m[1]}, which is no page`);
if (bad.length) { console.error(`check-site: the pages do not agree\n  ${[...new Set(bad)].slice(0, 40).join("\n  ")}${bad.length > 40 ? `\n  and ${bad.length - 40} more` : ""}`); process.exit(1); }
console.log(`check-site: ${pages.length} pages agree on ${N} tools, ${there.size} links lead somewhere`);
