// One script for every tool page: loads the tool's module and any file handed over by another tool.
import { $, el } from "./lib/core.js";
import { runner, guardTyped, busy, handed, parts, room, simple } from "./lib/ui.js";
import { online, start, warm } from "./lib/offline.js";
let list; export const catalogue = () => (list ||= fetch(document.documentElement.dataset.base + "tools.json").then((r) => r.json()).catch((e) => { list = null; throw e; }));
export async function load(id) { const t = (await catalogue()).find((x) => x.id === id); const m = await import(`./lib/${t.mod}.js`); return m.default[id]; }
const root = $("#tool"), up = () => { window.pbUp = 1; $("#late")?.remove(); root.hidden = false; root.dataset.up = "1"; }; // ends the watch of build.mjs over a page that does not load, and lets go of the height kept in site.css
if (root) (async () => {
  const id = root.dataset.tool, inside = room && (await import("./lib/zip-room.js")).inside(root, room); // a tool opened on a file of a ZIP
  try {
    const all = await catalogue(), tool = all.find((t) => t.id === id), def = await load(id); await simple();
    const wait = root.firstElementChild; if (wait) { root.before(wait); new MutationObserver((_, o) => { o.disconnect(); wait.remove(); }).observe(root, { childList: true }); } // some tools read letter shapes or drafts first: the line stays until they show something
    const ui = def.mount ? await def.mount(root, tool, all) : runner(root, def, tool);
    if (/^(biodata|emergency-card|receipt-book|visiting-cards|upi-card|exhibit-covers|copy-per-name)$/.test(tool.id)) guardTyped(root);
    up(); root.dataset.ready = "1"; start().catch(console.warn); warm();
    const fs = await handed(); const going = fs.length && ui?.take ? ui.take(fs) : null; inside?.start(going, fs.length > 0);
  } catch (e) { up(); busy(false); inside?.start(); console.error(e); const off = !(await online()), say = el("p", { role: "alert" }, off ? parts.text.replace("Your file is fine. ", "") : "This tool did not load. Try again. If that does not help, update your browser."); root.replaceChildren(el("div.plate.work", {}, say, el("p.acts", {}, el("button.btn", { type: "button", onclick: async () => { if (await online()) location.reload(); else say.textContent = "Still no internet. Connect and try again."; } }, "Try again")))); if (!off) import("./lib/fault.js").then((m) => root.firstChild.append(m.box({ e, said: say.textContent }))).catch(() => {}); }
})();
