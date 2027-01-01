// "Pick pages": tap pictures of the pages, and the numbers are written into the field beside it. Loaded when the button is first pressed. Look: pick.css.
// The field stays the only place the choice is kept: opening reads it, "Use these pages" writes it, and Cancel leaves it as it was.
import { el, openJs, pages, plural, render } from "./core.js";

const KEEP = 96, AT_ONCE = 2; // pictures held in memory, pages drawn side by side
let now = null; // one picker at a time

/** Zero-based pages -> "1-3, 7, 9", in the order given, in the words core.js pages() reads. */
export function textOf(ix) {
  const r = [];
  for (let i = 0; i < ix.length; ) { let a = i, b = i; while (ix[a + 1] === ix[a] + 1) a++; while (ix[b + 1] === ix[b] - 1) b++; const j = a > i ? a : b > i + 1 ? b : i; r.push(j > i ? `${ix[i] + 1}-${ix[j] + 1}` : `${ix[i] + 1}`); i = j + 1; }
  return r.join(", ");
}
/** What is typed -> {ix, bad: what is wrong with it}. The parts that make sense are kept. */
function read(s, n) {
  if (!s.trim()) return { ix: [], bad: "" };
  try { return { ix: pages(s, n), bad: "" }; } catch (e) {
    const ix = []; let far = false, bad = "";
    for (const p of s.toLowerCase().replace(/\s*([-–])\s*/g, "$1").split(/[,;\s]+/).filter(Boolean)) {
      const m = p.match(/^(\d+)[-–](\d+)$/); if (/^[\d–-]+$/.test(p) && (p.match(/\d+/g) || []).some((x) => +x > n)) far = true;
      try { ix.push(...pages(m && +m[1] <= n && +m[2] > n ? `${m[1]}-${n}` : p, n)); } catch (x) { bad ||= x.message; }
    }
    return { ix, bad: far ? `This PDF has ${plural(n, "page")}.` : bad || e.message };
  }
}
const sorted = (l) => [...new Set(l)].sort((a, b) => a - b), same = (a, b) => a.length === b.length && a.every((x, i) => x === b[i]);

/** at: {b: the button, i: the field, box: where to open, how: true for a set of pages, "order" where their order counts, "groups" for one set for each new file}. files: PDFs from intake(), or {name, pages, js: an open pdf.js file}. */
export function pick(at, files) { const was = now; was?.close(); if (was?.b !== at.b && files.length) now = open(at, files); }
/** The files of the page behind this button are others now. */
export function changed(b, files) { if (now?.b === b) now.files(files); }

function open({ b, i: field, box, how }, files) {
  const order = how === "order", many = how === "groups", sheet = matchMedia("(max-width:760px)").matches || !!b.closest("dialog"), btn = (t, on, more = "") => el("button.btn.ghost.small" + more, { type: "button", onclick: on }, t);
  // sets: the picked pages, one list for each new file with "groups". word: all, odd or even, pressed as a whole, so it also fits files of another length.
  const every = !many && /^all\b/i.test(field.placeholder || ""); // an empty field means the whole file here
  let f = null, n = 0, sets = [[]], g = 0, word = "", dirty = false, last = -1, run = false, cur = 0, tiles = [], done = false, mine = false, shift = false;
  const title = el("h3", { role: "status" }), about = el("p.small"), bad = el("p.bad", { role: "alert" }), say = el("p.pk-say", { role: "status" }), short = el("p.pk-short", { role: "status" });
  const chips = el("div.pk-sets", { role: "group", "aria-label": "New files", hidden: !many }), grid = el("div.pk-grid", { role: "group", "aria-label": "Pages" });
  const upTo = btn("Pick up to here", () => { run = !run; show(); }), sortB = btn("Use page order", () => { sets[g] = sorted(sets[g]); touch(); });
  const go = el("button.btn", { type: "button", onclick: () => use() }), tools = el("div.pk-tools", {}, btn("All", () => all("all", () => true)), btn("None", () => all("", () => false)), btn("Odd", () => all("odd", (x) => x % 2 === 0)), btn("Even", () => all("even", (x) => x % 2 === 1)), upTo, order && sortB);
  // Long files: a way to a page far away. It only goes there, and the first page of "Pick up to here" stays.
  const to = el("input", { type: "text", inputmode: "numeric", id: "pk-to", autocomplete: "off", maxlength: "6" }), miss = el("span.pk-miss", { role: "status" }), jump = el("form.pk-to", { hidden: true, onsubmit: (e) => { e.preventDefault(); e.stopPropagation(); hop(); } }, el("label", { for: "pk-to" }, "Go to page"), to, el("button.btn.ghost.small", { type: "submit" }, "Go"), miss);
  function hop() { const p = parseInt(to.value, 10); miss.textContent = !/^\s*\d+\s*$/.test(to.value) || p < 1 ? "Type a page number." : p > n ? `This PDF has ${plural(n, "page")}.` : ""; if (miss.textContent) return to.focus(); tiles[p - 1].scrollIntoView({ block: "center" }); aim(p - 1, true); to.value = ""; }
  const inner = [el("div.pk-head", {}, title, about, bad, short), jump, chips, grid, say, tools, el("p.acts.pk-end", {}, go, btn("Cancel", () => close(true)))];
  const panel = sheet ? el("dialog.pk.pk-sheet", { "aria-label": "Pick pages", onclose: () => close(true) }, inner) : el("div.pk", { role: "group", "aria-label": "Pick pages" }, inner);

  /* ---------- Choosing ---------- */
  const text = () => (!dirty && !bad.textContent ? field.value : word || sets.filter((s) => s.length).map(textOf).join("; "));
  const touch = (w = "") => { word = many ? "" : w; dirty = true; bad.textContent = ""; show(); };
  const all = (w, fits) => { sets[g] = tiles.map((_, i) => i).filter(fits); last = -1; run = false; touch(w); };
  function tap(i, through) {
    const s = sets[g];
    if ((through || run) && last >= 0) { const d = last <= i ? 1 : -1; for (let k = last; k !== i + d; k += d) if (!s.includes(k)) s.push(k); }
    else if (s.includes(i)) sets[g] = s.filter((x) => x !== i); else s.push(i);
    if (!order) sets[g].sort((a, b) => a - b);
    last = sets[g].includes(i) ? i : -1; run = false; aim(i); touch();
  }
  /** Everything on screen that follows from the choice. */
  function show() {
    const s = sets[g], full = sets.filter((x) => x.length), k = new Set(s).size, c = many ? full.length : k, t = text().trim(), where = new Map();
    if (many) sets.forEach((x, j) => new Set(x).forEach((p) => where.set(p, [...(where.get(p) || []), j + 1]))); else if (order) s.forEach((p, j) => where.set(p, [...(where.get(p) || []), j + 1])); else s.forEach((p) => where.set(p, []));
    title.textContent = c ? `${plural(c, many ? "file" : "page")}: ${t}` : every ? "Every page, until you pick some" : "No pages picked yet"; go.disabled = !c && !every; go.textContent = !c ? (every ? "Use every page" : "Pick a page first") : many ? (c === 1 ? "Use this file" : `Use these ${c} files`) : c === 1 ? "Use this page" : `Use these ${c} pages`;
    const on = new Set(s); tiles.forEach((x, i) => { const no = where.get(i)?.join(", ") || "", is = String(on.has(i)); if (x.no === no && x.getAttribute("aria-checked") === is) return; x.no = no; x.setAttribute("aria-checked", is); x.lastChild.textContent = no; x.lastChild.hidden = !no; x.setAttribute("aria-label", `Page ${i + 1}${!no ? "" : many ? `, in file ${no}` : `, place ${no}`}`); });
    upTo.disabled = last < 0; upTo.setAttribute("aria-pressed", String(run)); sortB.disabled = same(s, sorted(s)); say.textContent = run ? `From page ${last + 1}. Now tap the last page you want.` : "";
    if (many) chips.replaceChildren(...sets.map((x, j) => { const y = btn(`File ${j + 1}: ${textOf(x) || "no pages yet"}`, () => { g = j; last = -1; run = false; show(); chips.children[j].focus(); }, ".pk-set"); y.setAttribute("aria-pressed", String(j === g)); return y; }), el("button.lnk", { type: "button", disabled: sets.some((x) => !x.length), onclick: () => { sets.push([]); g = sets.length - 1; last = -1; run = false; show(); tiles[cur]?.focus({ preventScroll: true }); } }, "Start another file"));
    // Files that are shorter than what was picked. The tool would refuse them, so say it now.
    const low = c ? files.filter((x) => x !== f && t.split(";").some((q) => { try { pages(q, x.pages); return false; } catch { return true; } })) : [], name = (x) => `“${x.name}” has only ${plural(x.pages, "page")}`;
    short.textContent = !low.length || bad.textContent ? "" : low.length === 1 ? `${name(low[0])}, so it does not have every page you picked. This tool cannot use these numbers on it.` : `${low.length} files do not have every page you picked: ${low.slice(0, 3).map((x) => name(x)).join(", ")}${low.length > 3 ? ` and ${low.length - 3} more` : ""}. This tool cannot use these numbers on them.`;
  }
  /** What is typed, onto the pictures. */
  function load() {
    const l = (many ? field.value.split(";").filter((x) => x.trim()) : [field.value]).map((x) => read(x, n)); if (!l.length) l.push({ ix: [], bad: "" });
    sets = l.map((x) => (order ? x.ix : sorted(x.ix))); bad.textContent = l.find((x) => x.bad)?.bad || ""; g = Math.min(g, sets.length - 1); word = ""; dirty = false; last = -1; run = false; show();
  }
  function use(back = true) { if (dirty || bad.textContent) { const t = text(); mine = true; field.value = t; for (const x of ["input", "change"]) field.dispatchEvent(new Event(x, { bubbles: true })); mine = false; } close(back); }

  /* ---------- Pictures, only for the pages in view ---------- */
  let doc = null, era = 0, busy = 0; const want = new Set(), drawn = new Map(), tries = new Map();
  const eye = new IntersectionObserver((es) => { for (const e of es) { const i = +e.target.dataset.i; e.isIntersecting ? !drawn.has(i) && want.add(i) : want.delete(i); e.target.near = e.isIntersecting; } pump(); }, { root: grid, rootMargin: "160px" });
  function pump() { while (!done && busy < AT_ONCE && want.size) { const [i] = want; want.delete(i); busy++; draw(i).finally(() => { busy--; pump(); }); } }
  async function draw(i) {
    const me = era; let d, from;
    try {
      d = f.js || (await (from = doc ||= openJs(f.bytes))); const pg = await d.getPage(i + 1), v = pg.getViewport({ scale: 1 }), pic = tiles[i].firstChild, k = Math.min(2, devicePixelRatio || 1); if (me !== era) return;
      const c = await render(pg, { scale: Math.min((pic.clientWidth || 90) / v.width, (pic.clientHeight || 120) / v.height) * k }); if (!f.js) pg.cleanup(); if (me !== era) return void (c.width = 0);
      c.setAttribute("aria-hidden", "true"); pic.replaceChildren(c); drawn.set(i, c);
      if (drawn.size > KEEP) for (const [j, x] of drawn) { if (tiles[j].near) continue; x.width = x.height = 0; x.remove(); drawn.delete(j); if (drawn.size <= KEEP) break; }
    } catch (e) {
      if (me !== era || done) return; const t = (tries.get(i) || 0) + 1; tries.set(i, t);
      // A job on the page that was stopped takes the drawing with it, and the file too when it was opened during the job. Then it is opened again.
      if (t < 4 && (e?.name === "Stopped" || d?.loadingTask.destroyed)) { if (from && doc === from) drop(); setTimeout(() => { if (me === era && tiles[i].near) { want.add(i); pump(); } }, 300); } else { console.warn(e); tiles[i].firstChild.textContent = "No picture"; }
    }
  }
  function drop() { const d = doc; doc = null; d?.then((x) => x.loadingTask.destroy()).catch(() => {}); }
  function start(list) {
    files = list; const x = list[0], other = x !== f; f = x;
    about.replaceChildren(...(list.length > 1 ? [`These are the pages of “${f.name}”. The numbers you pick are used for ${list.length === 2 ? "both" : `all ${list.length}`} files.${list.some((y) => y.pages > f.pages) ? ` For pages after ${f.pages} in a longer file, type the numbers in the field.` : ""}`] : []));
    if (!other) return show(); era++; drop(); want.clear(); drawn.clear(); tries.clear(); eye.disconnect(); n = f.pages; cur = 0; jump.hidden = n <= 30; miss.textContent = "";
    tiles = Array.from({ length: n }, (_, i) => el("button.pk-p", { type: "button", role: "checkbox", "aria-checked": "false", "aria-label": `Page ${i + 1}`, "data-i": i, tabindex: "-1" }, el("span.pk-pic"), el("b", {}, String(i + 1)), el("i.pk-no", { hidden: true })));
    grid.replaceChildren(...tiles); load(); cur = sets[g].length ? Math.min(...sets[g]) : 0; tiles[cur].tabIndex = 0; for (const t of tiles) eye.observe(t);
  }

  /* ---------- Hands and keys ---------- */
  function aim(i, focus) { tiles[cur].tabIndex = -1; cur = i; tiles[i].tabIndex = 0; if (focus) { tiles[i].focus({ preventScroll: true }); tiles[i].scrollIntoView({ block: "nearest" }); } }
  grid.addEventListener("click", (e) => { const t = e.target.closest(".pk-p"); if (t) tap(+t.dataset.i, e.shiftKey || shift); shift = false; });
  grid.addEventListener("keydown", (e) => {
    shift = e.shiftKey && (e.key === " " || e.key === "Enter"); const across = Math.max(1, tiles.findIndex((t) => t.offsetTop > tiles[0].offsetTop)), r = getComputedStyle(grid).direction === "rtl" ? -1 : 1, d = { ArrowLeft: -r, ArrowRight: r, ArrowUp: -across, ArrowDown: across, PageUp: -across * 3, PageDown: across * 3, Home: -n, End: n }[e.key]; if (!d) return;
    e.preventDefault(); const to = cur + d; if (Math.abs(d) === across && across > 1 && (to < 0 || to >= n)) return; aim(Math.min(n - 1, Math.max(0, to)), true);
  });
  panel.addEventListener("keydown", (e) => { if (e.key === "Escape" && !sheet) { e.preventDefault(); e.stopPropagation(); close(true); } });
  const typed = () => { if (!mine) load(); };
  // The main button of the tool, pressed while this is still open, takes what is picked here.
  const main = (e) => {
    if (sheet || !e.target.closest?.(".run .btn:not(.ghost)") || !e.target.closest(".plate")?.contains(panel)) return; if (!panel.offsetParent || !dirty) return close();
    if (!go.disabled) return use(false); e.preventDefault(); e.stopImmediatePropagation(); bad.textContent = "Pick at least one page, or press Cancel to keep what is in the field."; panel.scrollIntoView({ block: "center" });
  };
  field.addEventListener("input", typed); document.addEventListener("click", main, true);
  function close(back) {
    if (done) return; done = true; era++; eye.disconnect(); drop(); for (const c of drawn.values()) c.width = c.height = 0; field.removeEventListener("input", typed); document.removeEventListener("click", main, true);
    if (panel.open) panel.close(); panel.remove(); if (!sheet) b.setAttribute("aria-expanded", "false"); if (now === me) now = null; if (back && b.isConnected) b.focus({ preventScroll: true });
  }
  const me = { b, close, files: (l) => (l.length ? start(l) : close()) };
  if (sheet) { document.body.append(panel); panel.showModal(); } else { box.closest(".fld").append(panel); b.setAttribute("aria-expanded", "true"); }
  start(files); if (!sheet) panel.scrollIntoView({ block: "nearest" }); aim(cur, true);
  return me;
}
