// One script for every tool page: loads the tool's module and any file handed over by another tool.
import { $, el } from "./lib/core.js";
import { runner, handed, room } from "./lib/ui.js";
let list; export const catalogue = () => (list ||= fetch(document.documentElement.dataset.base + "tools.json").then((r) => r.json()));
export async function load(id) { const t = (await catalogue()).find((x) => x.id === id); const m = await import(`./lib/${t.mod}.js`); return m.default[id]; }
const root = $("#tool");
if (root) (async () => {
  const id = root.dataset.tool, inside = room && (await import("./lib/zip-room.js")).inside(root, room); // a tool opened on a file of a ZIP
  try {
    const all = await catalogue(), tool = all.find((t) => t.id === id), def = await load(id);
    root.replaceChildren();
    const ui = def.mount ? await def.mount(root, tool, all) : runner(root, def, tool);
    root.dataset.ready = "1";
    const fs = await handed(); const going = fs.length && ui?.take ? ui.take(fs) : null; inside?.start(going, fs.length > 0);
  } catch (e) { inside?.start(); console.error(e); root.replaceChildren(el("p.plate.work", { role: "alert" }, "This tool did not load. Reload the page; if that does not help, check your connection or update your browser.")); }
})();
