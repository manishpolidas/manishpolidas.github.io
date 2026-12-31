// Split PDF: the line above the button that says what comes out, before anything is made. It cuts with the same plan() as the tool (ops-pages.js), so the two never differ. Look: grid.css.
import { $, el, plural, UserError } from "./core.js";
import { runner } from "./ui.js";

/** What a list of page counts comes to: "2 files with 3 and 21 pages". */
export function inWords(c) {
  const k = c.length, lo = Math.min(...c), hi = Math.max(...c), n = (x) => x.toLocaleString("en-IN");
  if (k === 1) return `1 file with ${plural(c[0], "page")}`; if (lo === hi) return `${plural(k, "file")} with ${plural(lo, "page")} each`;
  return k <= 4 ? `${k} files with ${c.slice(0, -1).map(n).join(", ")} and ${plural(c[k - 1], "page")}` : `${plural(k, "file")} with ${n(lo)} to ${plural(hi, "page")} each`;
}
/** "1-3, 4-24; 30" -> "1-3; 4-24; 30", or "" where no comma parts anything. Taken apart as pages() in core.js does. */
export function apart(text) {
  const sets = String(text || "").split(";").map((g) => g.trim().replace(/\s*([-–])\s*/g, "$1").split(/[,\s]+/).filter(Boolean)).filter((g) => g.length); return sets.some((g) => g.length > 1) ? sets.flat().join("; ") : "";
}
const MOST = { blank: 100, text: 400, bytes: 6e7 }; // above that it would keep a phone busy for a line of text

/** how: {plan, blanks, textsOf, tops, weigh, open}, the parts of ops-pages.js. */
export function mount(root, tool, def, how) {
  let file = null, F = null, turn = 0, timer, was = ""; const memo = new Map();
  const say = el("span", { role: "status" }), other = el("button.lnk", { type: "button", hidden: true, onclick: swap }), line = el("p.sp-say", { hidden: true }, say, other);
  const api = runner(root, { ...def, onfiles(fs, f) { if (fs[0] !== file) { file = fs[0] || null; memo.clear(); was = ""; } F = f; later(0); } }, tool); $(".step.run", root).prepend(line);
  /** What has to be looked up in the file, once for each file. A look that is not wanted any more ends at its next page. */
  const once = async (k, fn) => { if (memo.has(k)) return memo.get(k); const v = await fn(); memo.set(k, v); return v; };
  function show(t, to = "") { line.hidden = !t; if (say.textContent !== t) say.textContent = t; other.hidden = !to; if (to) other.textContent = to; }
  const old = () => { throw new DOMException("", "AbortError"); };
  async function draw() {
    const me = ++turn, f = file, o = F && { ...F.val }; if (!f || !o) return show(""); const n = f.pages, live = () => { if (me !== turn || $(".run .meter:not([hidden],.bad)", root)) old(); }, wait = (t) => { live(); show(t); };
    try {
      const got = {}, big = f.size > MOST.bytes; let about = "";
      if (o.mode === "ranges" && !String(o.ranges).replace(/[;\s]/g, "")) return show("Type page ranges to see what comes out.");
      if (o.mode === "text" && !o.text.trim()) return show("Type the text to see what comes out.");
      if (o.mode === "blank") { if (n > MOST.blank) return show("Makes a new file after each blank page. How many is known when it is done."); got.blank = await once("b" + o.level, () => how.blanks(f.bytes, o.level, (p, t) => wait(t))); }
      if (o.mode === "text") { if (n > MOST.text) return show("Makes a new file at each page with the text. How many is known when it is done."); got.texts = await once("t", () => how.textsOf(f.bytes, (p, t) => wait(t))); }
      if (o.mode === "marks") { if (big) return show("Makes a new file at each bookmark. How many is known when it is done."); got.top = await once("m", async () => how.tops(await how.open(f.bytes))); }
      if (o.mode === "size") {
        const lim = (o.mb || 1) * 1048576; if (big) about = `Makes files of up to ${o.mb} MB. How many is known when it is done.`;
        else { const { uses, kg } = await once("s", async () => how.weigh(await how.open(f.bytes))); live(); let k = 0, a = 0; while (a < n) { const seen = new Set(); let w = 1200, b = a; for (; b < n; b++) { let add = 400; for (const t of uses[b]) if (!seen.has(t)) add += kg.get(t) || 0; if (b > a && w + add > lim) break; w += add; uses[b].forEach((t) => seen.add(t)); } a = b; k++; } about = k === 1 ? `Makes ${inWords([n])}.` : `Makes about ${plural(k, "file")} of up to ${o.mb} MB.`; }
      }
      live(); if (about) return show(about); const { sets } = how.plan(n, o, got), c = sets.map((s) => s.ix.length), miss = n - new Set(sets.flatMap((s) => s.ix)).size, many = o.mode === "ranges" ? apart(o.ranges) : "";
      const back = !many && was && apart(was) === apart2(o.ranges) ? was : ""; if (!back && !many) was = "";
      show(`Makes ${inWords(c)}.${miss ? ` ${plural(miss, "page")} ${miss === 1 ? "is" : "are"} left out.` : ""}`, many ? `Make ${many.split(";").length} files instead` : back ? `Back to ${plural(back.split(";").filter((x) => x.trim()).length, "file")}` : "");
    } catch (e) { if (e?.name === "AbortError" || e?.name === "Stopped" || me !== turn) return; if (e instanceof UserError) return show(e.message); console.warn(e); show(""); }
  }
  const apart2 = (t) => String(t).split(";").map((x) => x.trim()).filter(Boolean).join("; ");
  /** A comma keeps pages together, a semicolon starts a file. This turns one into the other, and back. */
  function swap() { const i = $('[id^="o-ranges-"]', root), t = apart(i.value), to = t || was; was = t ? i.value : ""; if (!to) return; i.value = to; for (const e of ["input", "change"]) i.dispatchEvent(new Event(e, { bubbles: true })); later(0); }
  function later(ms = 250) { clearTimeout(timer); turn++; timer = setTimeout(draw, ms); }
  for (const e of ["input", "change"]) root.addEventListener(e, (x) => { if (!x.target.closest?.(".drop")) later(); });
  return api;
}
