// Joins the parts of a look (_src/looks/<name>/*.css, in the order of their names) into assets/lib/<name>.css. node _src/looks/join.mjs [name ...]; build.mjs does it for all.
import fs from "node:fs"; import path from "node:path"; import { fileURLToPath } from "node:url";
const H = path.dirname(fileURLToPath(import.meta.url)), A = path.join(H, "..", "..", "assets", "lib");
export function join(...names) {
  for (const k of names.length ? names : fs.readdirSync(H).filter((d) => fs.statSync(path.join(H, d)).isDirectory()))
    fs.writeFileSync(path.join(A, k + ".css"), fs.readdirSync(path.join(H, k)).filter((f) => f.endsWith(".css")).sort().map((f) => fs.readFileSync(path.join(H, k, f), "utf8").trim()).join("\n") + "\n");
}
if (process.argv[1] === fileURLToPath(import.meta.url)) join(...process.argv.slice(2));
