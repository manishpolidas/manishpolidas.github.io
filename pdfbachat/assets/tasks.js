// Start from a task: plain starting points under the drop area. The rows are in the page itself; this fits them to the papers on the desk and remembers the last one used.
import { $, $$, el } from "./lib/core.js";
const KEY = "pb-task"; // the id of the last task used, such as "email"
const last = () => { try { return localStorage[KEY]; } catch { return ""; } };
/** takes(tool, kind) comes from the desk. Gives back a function to call with the kinds of the papers in use. */
export function start(takes) {
  const box = $("#task"), rows = $$("details", box), list = rows[0].parentNode, tag = el("small", { hidden: true }, "Used last time");
  /* The last used task goes first, but never moves under someone's finger. */
  function first() {
    const id = last(), r = rows.find((x) => x.dataset.task === id); tag.hidden = !r; if (!r) return;
    r.querySelector("summary").append(tag); if (!box.open) list.prepend(r, ...rows.filter((x) => x !== r));
  }
  first();
  addEventListener("storage", (e) => { if (e.key === KEY || e.key === null) first(); });
  addEventListener("pageshow", (e) => { if (e.persisted) first(); });
  box.addEventListener("click", (e) => {
    if (e.target.closest(".task-q")) { e.preventDefault(); $("#q").focus({ preventScroll: true }); $("#find").scrollIntoView({ block: "start" }); return; }
    const r = e.target.closest("a[data-t]")?.closest("details"); if (r) try { localStorage[KEY] = r.dataset.task; } catch {}
  });
  return (kinds) => {
    const pics = kinds.includes("pic") && !kinds.includes("pdf");
    for (const r of rows) {
      const ways = $$("li", r); for (const li of ways) li.hidden = ("pic" in li.dataset && !pics) || (kinds.length > 0 && !kinds.some((k) => takes(li.firstChild.dataset.t, k)));
      r.hidden = ways.every((li) => li.hidden);
    }
  };
}
