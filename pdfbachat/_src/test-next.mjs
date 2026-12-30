// node pdfbachat/_src/test-next.mjs : does every tool have its line "Next:" in assets/lib/next.js, or a reason to have none, and does every step lead to a tool that takes the file?
// It looks at the tables only and needs no browser. It exits with 1 when something is wrong.
import fs from "node:fs";
import { tools } from "./tools.mjs";
globalThis.document = { addEventListener() {} }; // core.js listens for clicks
const { NEXT, NONE, STEP, nextFor } = await import("../assets/lib/next.js");
const ids = new Set(tools.map((t) => t.id)), bad = [], say = (t) => bad.push(t), KINDS = ["pdf", "pdfs", "img", "imgs", "other"], TAKES = new Set("pdf pdfs img imgs txt sheet any".split(" "));
for (const id of ids) { if (!NEXT[id] && !NONE[id]) say(`${id}: not in NEXT and not in NONE`); if (NEXT[id] && NONE[id]) say(`${id}: in NEXT and in NONE`); }
for (const id of [...Object.keys(NEXT), ...Object.keys(NONE)]) if (!ids.has(id.split(" ")[0])) say(`${id}: there is no such tool`);
// In the source, a tool named twice would quietly keep only the last line.
const src = fs.readFileSync(new URL("../assets/lib/next.js", import.meta.url), "utf8"), named = [...src.matchAll(/\badd\("([^"]+)"/g)].flatMap((m) => m[1].split(" ")); for (const id of new Set(named)) if (named.filter((x) => x === id).length > 1) say(`${id}: named twice in NEXT`);
const used = new Set(), title = new Map(tools.map((t) => [t.id, t.name]));
for (const [k, [to, words, takes]] of Object.entries(STEP)) { if (!ids.has(to)) say(`step ${k}: there is no tool ${to}`); if (!words || /[:!—]/.test(words)) say(`step ${k}: look at its words`); for (const t of takes.split(" ")) if (!TAKES.has(t)) say(`step ${k}: ${t} is no kind of file`); }
const FILE = { pdf: ["a.pdf", "application/pdf"], pdfs: ["a.pdf", "application/pdf"], img: ["a.jpg", "image/jpeg"], imgs: ["a.jpg", "image/jpeg"] };
for (const [id, row] of Object.entries(NEXT)) for (const kind of Object.keys(row)) {
  if (kind === "only") continue; if (!KINDS.includes(kind)) { say(`${id}: ${kind} is no kind of result`); continue; }
  const l = row[kind].split(" ").filter(Boolean); if (new Set(l).size < l.length) say(`${id}, ${kind}: a step is there twice`); if (l[0] === "lock") say(`${id}, ${kind}: a password is never the first step`);
  for (const k of l) { if (!STEP[k]) { say(`${id}, ${kind}: no step ${k}`); continue; } used.add(k); if (STEP[k][0] === id.split(" ")[0]) say(`${id}, ${kind}: leads to itself`); }
  const to = l.map((k) => STEP[k]?.[0]); if (new Set(to).size < to.length) say(`${id}, ${kind}: two steps lead to the same tool`);
  const [name, type] = FILE[kind] || []; if (!type) continue; const n = nextFor(id, Array.from({ length: kind.endsWith("s") ? 2 : 1 }, () => ({ name, blob: new Blob(["x"], { type }) }))).steps;
  if (!row.only && n.length !== Math.min(4, l.length)) say(`${id}, ${kind}: ${l.join(" ")} gives only ${n.map((x) => x[0]).join(", ") || "nothing"}, the rest does not take these files`);
}
for (const k of Object.keys(STEP)) if (!used.has(k)) say(`step ${k}: no tool uses it`);
if (process.argv.includes("--list")) for (const [id] of title) console.log(id.padEnd(24), NONE[id] ? "none: " + NONE[id] : KINDS.filter((k) => NEXT[id][k]).map((k) => `${k}: ${NEXT[id][k].split(" ").map((s) => STEP[s][1]).join(", ")}`).join(" | "));
if (bad.length) { console.error(bad.join("\n")); process.exit(1); } console.log(`Next: ${Object.keys(NONE).length} tools without the line, ${[...ids].filter((i) => NEXT[i]).length} with it, ${Object.keys(STEP).length} steps. All fine.`);
