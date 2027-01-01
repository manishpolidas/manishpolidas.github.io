// Joins the parts of a look (_src/looks/<name>/*.css, in the order of their names) into assets/lib/<name>.css. node _src/looks/join.mjs [name ...]; build.mjs does it for all.
import fs from "node:fs"; import path from "node:path"; import { fileURLToPath } from "node:url";
const H = path.dirname(fileURLToPath(import.meta.url)), A = path.join(H, "..", "..", "assets", "lib");
const A0 = "/* move.js: start */", Z0 = "/* move.js: end */", LOOKS = ["kite", "ink", "works", "acting", "table"];
export function join(...names) {
  for (const k of names.length ? names : fs.readdirSync(H).filter((d) => fs.statSync(path.join(H, d)).isDirectory()))
    fs.writeFileSync(path.join(A, k + ".css"), fs.readdirSync(path.join(H, k)).filter((f) => f.endsWith(".css")).sort().map((f) => fs.readFileSync(path.join(H, k, f), "utf8").trim()).join("\n") + "\n" + fs.readFileSync(path.join(H, "move.css"), "utf8").replaceAll("@@", k));
  // The engine for movement (move.js) stands at the top of the script of every look.
  const M = `${A0}\n${fs.readFileSync(path.join(H, "move.js"), "utf8").trim()}\n${Z0}\n`;
  for (const k of LOOKS) { const f = path.join(A, k + ".js"), t = fs.readFileSync(f, "utf8"), i = t.indexOf(A0), z = t.indexOf(Z0), rest = i < 0 ? t : t.slice(0, i) + t.slice(z + Z0.length + 1), n = M + rest; if (n !== t) fs.writeFileSync(f, n); }
}
if (process.argv[1] === fileURLToPath(import.meta.url)) join(...process.argv.slice(2));
