// Chain runner-style tools. Recipes stay in this browser, see steps.js, or are saved as a file by hand, see below. Opened from the desk as workflow/#run=name, it takes the papers and starts by itself.
import { $, el, L, openLib, savePdf, intake, out, stem, UserError, plural, download } from "./core.js";
import { dropzone, fields, results, meter, dialog, toast, askPassword, busy, asWords, trackLate } from "./ui.js";
import { load } from "../tool.js";
import { ACCEPT, OWN, forget, maker, needs, recipes as read, save, show, shown, used } from "./steps.js";
const own = {
  rotate: { name: OWN.rotate, opts: [{ id: "deg", label: "Turn", type: "select", options: [["90", "Right"], ["180", "Upside down"], ["270", "Left"]] }], each: true, async run({ file, opts }) { const { degrees } = await L.lib(), d = await openLib(file.bytes); for (const p of d.getPages()) p.setRotation(degrees((p.getRotation().angle + +opts.deg) % 360)); return [out(file.name, await savePdf(d))]; } },
  merge: { name: OWN.merge, opts: [], async run({ files }) { const { PDFDocument } = await L.lib(), { carry } = await import("./ops-pages.js"), d = await PDFDocument.create({ updateMetadata: false }); for (const f of files) { const s = await openLib(f.bytes); for (const p of await carry(d, s, s.getPageIndices())) d.addPage(p); } return [out(stem(files[0].name) + "-merged.pdf", await savePdf(d))]; } },
};
const mid = ["compress-pdf", "ocr-pdf", "watermark-pdf", "page-numbers", "header-footer", "bates-numbering", "overlay-pdf", "qr-on-pdf", "resize-pdf", "n-up-pdf", "booklet-pdf", "extract-pages", "remove-blank-pages", "reverse-pdf", "split-pdf", "grayscale-pdf", "dark-mode-pdf", "flatten-pdf", "sanitize-pdf"];
const end = ["protect-pdf", "pdf-to-jpg", "pdf-to-png", "pdf-to-word", "pdf-to-excel", "pdf-to-text", "pdf-to-markdown"];
const recipes = { "Ready to email": [["sanitize-pdf"], ["compress-pdf"]], "Marked and locked copy": [["watermark-pdf"], ["compress-pdf"], ["protect-pdf"]], "Clean up a scan": [["remove-blank-pages"], ["ocr-pdf"], ["compress-pdf"]], "Court bundle": [["merge"], ["page-numbers"], ["sanitize-pdf"]],
  "One file under 1 MB": [["merge"], ["compress-pdf", { mode: "target", size: 1, unit: "MB" }]], "Scan to Word": [["ocr-pdf"], ["pdf-to-word"]], "Print for less": [["merge"], ["remove-blank-pages"], ["grayscale-pdf"], ["n-up-pdf"]], "Final copy": [["flatten-pdf"], ["sanitize-pdf"], ["protect-pdf"]] };
/** What comes out at the end, in words. */
const GIVES = { "pdf-to-word": "Word file", "pdf-to-excel": "Excel file", "pdf-to-text": "text file", "pdf-to-markdown": "Markdown file" };
function gives(steps) {
  const ids = steps.map((s) => s.id), at = ids.lastIndexOf("merge"), cut = steps.findLastIndex((s) => s.id === "split-pdf" || (s.id === "extract-pages" && s.f.val.each === "many")), end = ids.at(-1); if (/^pdf-to-(jpg|png)$/.test(end)) return `a ${end.slice(-3).toUpperCase()} picture of every page`; if (cut > at) return `several ${GIVES[end] ? GIVES[end] + "s" : "PDFs"}, cut as you choose`;
  const w = GIVES[end] || (end === "protect-pdf" ? "locked PDF" : "PDF"); return at >= 0 ? `one ${w} from all your files` : `one ${w} for each file`;
}

/* ---------- A recipe as a file ---------- */
// {made: "PDFBachat", kind: "recipe", v: 1, name, steps: [{step, set: {choice: value}, left: [choices that were filled in but do not go along]}]}
// Typed text never goes in. A file that comes in may be from anyone, so every value has to be one that this page could have written itself.
const STEPS = [...Object.keys(own), ...mid, ...end], MOST = 50, ROOM = 1e5, NEVER = /^(file|password|head|more)$/;
/** Whether this value may stand in a recipe file. Of text only what is there from the start, page numbers, and marks such as {n}. */
function fits(o, v) {
  if (NEVER.test(o.type)) return false;
  if (o.type === "select") return typeof v === "string" && o.options.some(([x]) => String(x) === v);
  if (o.type === "check") return typeof v === "boolean";
  if (o.type === "number" || o.type === "range") return (v === null && o.type === "number") || (Number.isFinite(v) && v >= (o.min ?? -1e9) && v <= (o.max ?? 1e9) && (o.step !== 1 || Number.isInteger(v)));
  if (typeof v !== "string" || v.length > 200) return false;
  if (o.type === "color") return /^#[0-9a-f]{6}$/i.test(v);
  return v === (o.def ?? "") || !(o.pick ? v.replace(/\b(last|end|odd|even|all)\b/gi, "").replace(/[\d\s,;–-]/g, "") : v.replace(/\{(n|N|r|R|page|pages|date|file|title)\}/g, "").replace(/[\s|/.,:()–-]/g, ""));
}
/** A name from a file: one short line, without signs that turn the text around it. */
const tidy = (n) => [...(typeof n === "string" ? n.slice(0, 400) : "").replace(/[\p{Cc}\p{Cs}\p{Zl}\p{Zp}\u200e\u200f\u202a-\u202e\u2066-\u2069]+/gu, " ").replace(/\s+/g, " ").trim()].slice(0, 40).join("").trim() || "Recipe";

/** A picture, a Word file and so on -> PDFs. Text, Markdown and web pages have no run(): their page is a box to type in, so the ZIP desk's way of making them is used. */
async function asPdf(f, progress) {
  const d = await load(maker(f)); if (d.run) return d.run({ files: [f], file: f, opts: fields(d.opts || []).val, progress });
  const { fileFor } = await import("./zip-acts.js"), b = await fileFor({ file: () => f.file }, { asPdf: true }), far = /<img[^>]+src\s*=\s*["']?(?!data:|["'])|!\[[^\]]*\]\((?!data:)/i.test(/\.(html?|md)$/i.test(f.name) ? new TextDecoder().decode(f.bytes) : "");
  return { outs: [{ name: b.name, blob: b }], note: far ? "Only pictures stored inside the file are in the PDF." : "" };
}

async function mount(root, tool, all) {
  let steps = [], files = [], name = "", auto = false, folded = false, running = false, turn = 0; const held = []; // name: the saved recipe these steps came from
  const nm = (id) => own[id]?.name || all.find((t) => t.id === id)?.name || id;
  const def = async (id) => own[id] || load(id);
  const ol = el("ol.files"), fl = el("ol.files"), m = meter({ stop: true }), res = el("div.plate.out.ys-res", { hidden: true, tabindex: "-1", role: "group", "aria-label": "Result" }), rec = el("div.tools"), mineL = el("ul.ys-own");
  const add = el("select", { "aria-label": "Add a step" }, el("option", { value: "" }, "Add a step…"), el("optgroup", { label: "Change the PDF" }, [...Object.keys(own), ...mid].map((i) => el("option", { value: i }, nm(i)))), el("optgroup", { label: "Finish with" }, end.map((i) => el("option", { value: i }, nm(i)))));
  add.onchange = async () => { const v = add.value; add.value = ""; if (!v) return; const s = await make(v); if (s) { steps.push(s); draw(); } else toast(`${nm(v)} cannot run in a workflow.`); };
  const dz = dropzone({ accept: ACCEPT, multi: true, onfiles: (f) => { files.push(...f); draw(); } });
  const go = el("button.btn", { type: "button", onclick: run }, "Run workflow");
  const saveB = el("button.lnk", { type: "button", onclick: keep }, "Save this recipe");
  const pick = el("input.vh", { type: "file", accept: ".json,application/json", tabindex: "-1", "aria-hidden": "true", onchange: () => { const f = pick.files[0]; pick.value = ""; if (f) look(f); } }), openB = el("button.lnk", { type: "button", onclick: () => pick.click() }, "Open a recipe file");
  const gone = el("p.note", { role: "status", hidden: true }), got = el("summary.small"), how = el("div"), end1 = el("details.ys-how", { hidden: true }, got, how), h1 = el("h2", { tabindex: "-1" }, "1. Steps"), full = el("div", {}, el("p.small", {}, "Start from a recipe, or add your own steps."), rec, mineL, gone, ol, end1, el("p.acts", {}, add), el("p.acts", {}, saveB, openB, pick)), line = el("div", { hidden: true });
  const first = el("section.step", {}, h1, line, full); trackLate(res, first, () => asWords(steps.map((s) => [s.id, s.f.val])));
  root.append(el("div.plate.work", {}, first, el("section.step", {}, el("h2", {}, "2. Your files"), el("p.small", {}, "Word, Excel, pictures and text files are turned into PDF first."), dz.box, fl), el("section.step.run", {}, el("p.acts", {}, go), m.box)), res);
  ol.addEventListener("change", tell);
  /** One step with its choices. Null when there is no such tool any more. */
  async function make(id, val) {
    let d; try { d = await def(id); } catch { d = null; } if (!d?.run) return null;
    const os = (d.opts || []).filter((o) => o.id !== "files"), f = fields(os);
    for (const [k, v] of Object.entries(val || {})) { const o = os.find((x) => x.id === k); if (o && !/^(password|file|head)$/.test(o.type) && (o.type !== "select" || o.options.some(([x]) => String(x) === String(v)))) f.set(k, v); }
    if (val && "l_eng" in val) for (const o of os) if (/^l_/.test(o.id) && !(o.id in val)) f.set(o.id, false); // languages that came later stay off in an old workflow
    const at = {}; return { id, d, f, at: (k) => (at[k] ||= f.box.querySelector(`[id^="o-${k}-"]`)) };
  }
  const late = () => { const i = steps.findIndex((s) => end.includes(s.id)); return i >= 0 && i < steps.length - 1 ? i : -1; };
  function draw() {
    const at = late();
    ol.replaceChildren(...steps.map((s, i) => el("li", { style: { display: "block" } }, el("div.tools", {}, el("b", { style: { flex: "1" } }, `${i + 1}. ${nm(s.id)}`), el("button.ib", { type: "button", "aria-label": "Move up", disabled: !i, onclick: () => { steps.splice(i - 1, 0, steps.splice(i, 1)[0]); draw(); } }, "↑"), el("button.ib", { type: "button", "aria-label": "Move down", disabled: i === steps.length - 1, onclick: () => { steps.splice(i + 1, 0, steps.splice(i, 1)[0]); draw(); } }, "↓"), el("button.ib", { type: "button", "aria-label": "Remove step", onclick: () => { steps.splice(i, 1); draw(); } }, "×")), at >= 0 && at < i && el("p.bad", {}, `Move this above “${nm(steps[at].id)}”, which must be last.`), (s.d.opts || []).length ? el("details", {}, el("summary.small", {}, "Options"), s.f.box) : null)));
    fl.replaceChildren(...files.map((f, i) => el("li", {}, el("span", {}, el("b", {}, f.name), el("i", {}, f.pages ? plural(f.pages, "page") : "turned into PDF first")), el("button.ib", { type: "button", "aria-label": "Remove " + f.name, onclick: () => { files.splice(i, 1); draw(); } }, "×"))));
    face(); saveB.hidden = !steps.length; end1.hidden = !steps.length || at >= 0; tell(); res.hidden = true; busy(files.length > 0);
  }
  function tell() {
    if (!steps.length) return; const g = gives(steps); got.textContent = `You get: ${g}.`;
    how.replaceChildren(...[["Files it takes", "PDF, Word, Excel, PowerPoint, pictures, text, CSV, web pages, Markdown and EPUB. All but PDF are turned into PDF first."], ["What is done, in this order", steps.map((s) => nm(s.id)).join(", then ") + "."], ["What comes out", `${g[0].toUpperCase() + g.slice(1)}.${steps.some((s) => (s.id === "ocr-pdf" && s.f.val.txt) || (s.id === "pdf-to-markdown" && s.f.val.pics)) ? " The extra files you ticked in a step come with it." : ""} More than one file can be saved together as a ZIP.`], ["Your own files", "They stay as they are. You get new copies."], ["If a step fails", "The work stops there and you see why. What the steps before it made, if anything, can still be saved."]].map(([h, p]) => el("p.small", {}, el("b", {}, h + ": "), p)));
  }
  const face = () => { go.disabled = running || !steps.length || !files.length || late() >= 0; };
  /** Puts a whole recipe in place. Steps whose tool is gone are left out, and that is said. */
  async function use(list, from = "") {
    const me = ++turn, l = await Promise.all(list.map(([id, v]) => make(id, v))); if (me !== turn) return 0;
    const n = l.filter((s) => !s).length; name = from; steps = l.filter(Boolean); gone.hidden = !n; gone.textContent = `${n === 1 ? "One step is" : `${n} steps are`} not here any more. Look at the steps, then run them.`; unfold(); draw(); return n;
  }
  /** Steps that came from the desk stand in one line. Only what still has to be typed or chosen is open below it. */
  function fold() {
    folded = true; full.hidden = true; line.hidden = false;
    const asks = steps.map((s) => [s, needs(s.id, s.f.val, nm(s.id))]).filter((x) => x[1]);
    line.replaceChildren(el("div.ys-line", {}, el("div", {}, el("b", { dir: "auto" }, name), el("p.small", {}, steps.map((s) => nm(s.id)).join(", "))), el("button.btn.ghost.small", { type: "button", onclick: () => { unfold(); h1.focus(); } }, "Change the steps")),
      ...asks.map(([s, n]) => el("div.ys-ask", { onkeydown: (e) => { if (e.key === "Enter" && e.target.matches("input:not([type=file])") && !e.isComposing) { e.preventDefault(); go.click(); } } }, el("h3", {}, n.say), n.note && el("p.small", {}, n.note), el("div.flds", {}, n.ids.map((id) => { const r = s.at(id).closest(".fld"), hold = document.createComment(""); r.before(hold); held.push(() => hold.replaceWith(r)); return r; })))));
  }
  function unfold() { if (!folded) return; folded = false; for (const back of held.splice(0)) back(); line.hidden = true; line.replaceChildren(); full.hidden = false; }
  /** The first thing that is still missing gets the focus. Gives what to say about it. */
  function missing() {
    for (const s of steps) { const n = needs(s.id, s.f.val, nm(s.id)); if (!n) continue; const i = s.at(n.first || n.ids[0]), d = i.closest("details"); if (d) d.open = true; i.focus(); return n.say; }
    return "";
  }
  function recs() {
    rec.replaceChildren(...Object.entries(recipes).map(([n, l]) => el("button.btn.ghost.small", { type: "button", onclick: () => use(l) }, n)));
    const mine = Object.entries(read()); mineL.hidden = !mine.length;
    mineL.replaceChildren(...mine.map(([n, l]) => el("li", {}, el("button.btn.ghost.small", { type: "button", onclick: () => use(l, n) }, "★ ", el("span", { dir: "auto" }, n)), el("label", {}, el("input", { type: "checkbox", checked: shown(n), "aria-label": `Show ${n} on the desk`, onchange: (e) => show(n, e.target.checked) }), "Show on the desk"), el("button.btn.ghost.small", { type: "button", "aria-label": `Copy ${n}`, onclick: () => copy(n, l) }, "Copy"), el("button.btn.ghost.small", { type: "button", "aria-label": `Save ${n} as a file`, onclick: () => give(n, l) }, "Save as a file"), el("button.ib", { type: "button", "aria-label": `Forget recipe ${n}`, onclick: () => { const back = forget(n); recs(); ($("button", mineL) || $("button", rec)).focus(); toast("Removed.", { label: "Undo", run: () => { back(); recs(); } }); } }, "×"))));
  }
  /** This name with "copy" behind it, one that no saved recipe has. */
  function free(n) { const all = read(); let to = "", i = 1; do { const end = i > 1 ? ` copy ${i}` : " copy"; to = [...n].slice(0, 40 - end.length).join("") + end; i++; } while (to in all); return to; }
  /** A saved recipe as a small file, for another device or another person. What goes along is said first. */
  async function give(n, l) {
    const got = (await Promise.all(l.map(([id, v]) => (STEPS.includes(id) ? make(id, v) : null)))).filter(Boolean), left = [];
    if (!got.length) return toast("The steps of this recipe are not here any more."); if (got.length > MOST) return toast(`A recipe file holds up to ${MOST} steps.`);
    const list = got.map((s) => { const x = { step: s.id, set: {}, left: [] }; for (const o of s.d.opts || []) { const v = s.f.val[o.id]; if (fits(o, v)) x.set[o.id] = v; else if (o.id !== "files" && !NEVER.test(o.type) && (!o.show || o.show(s.f.val))) { x.left.push(o.id); left.push(`${o.label} (${nm(s.id)})`); } } return x; });
    const i = el("input", { type: "text", "aria-label": "Name", maxlength: "40", dir: "auto", value: n });
    const to = await dialog("Save as a file", el("div", {}, i, el("p.small", {}, "In the file: this name, the steps, their choices and page numbers. Passwords, chosen files and text you typed are not in it."), left.length > 0 && el("p.small", {}, `Left out, to be typed again after opening: ${[...new Set(left)].join(", ")}.`)), [{ label: "Save", value: () => i.value.trim() || false }, { label: "Cancel", ghost: true, value: () => null }]);
    if (to) download(new Blob([JSON.stringify({ made: "PDFBachat", kind: "recipe", v: 1, name: tidy(to), steps: list }, null, 1)], { type: "application/json" }), `${tidy(to).replace(/[\\/:*?"<>|]+/g, " ").replace(/^[.\s]+/, "").trim() || "Recipe"} recipe.json`);
  }
  /** Opens a recipe file to be looked at. It does not run and is not saved by itself. */
  async function look(f) {
    const me = ++turn, say = (t) => { gone.hidden = false; gone.textContent = t; }, left = []; let v = null, n = 0, odd = 0; const list = [];
    if (f.size <= ROOM) try { v = JSON.parse(await f.text()); } catch { /* said below */ } if (me !== turn) return;
    if (v?.made !== "PDFBachat" || v.kind !== "recipe" || !Array.isArray(v.steps) || !v.steps.length || v.steps.length > MOST) return say("This is not a recipe file from this page, or it is damaged. Nothing was changed.");
    if (v.v !== 1) return say("This recipe file is from a newer version of this page. Load the page again, then open the file. Nothing was changed.");
    for (const s of v.steps) {
      const id = STEPS.find((x) => x === s?.step), d = id && (await def(id).catch(() => null)); if (!d?.run) { n++; continue; }
      const set = s.set && typeof s.set === "object" ? s.set : {}, ok = {};
      for (const o of d.opts || []) { if (o.id === "files") continue; if (Object.hasOwn(set, o.id) && fits(o, set[o.id])) ok[o.id] = set[o.id]; else if (!NEVER.test(o.type) && Array.isArray(s.left) && s.left.includes(o.id)) left.push(`${o.label} (${nm(id)})`); }
      odd += Object.keys(set).filter((k) => !Object.hasOwn(ok, k)).length; list.push([id, ok]);
    }
    if (me !== turn) return; if (!list.length) return say("None of the steps in this file are known here. Nothing was changed.");
    const was = tidy(v.name), to = Object.hasOwn(read(), was) ? free(was) : was; auto = false; if (await use(list, to)) return; h1.focus();
    say([`“${to}” is open and not saved yet. Look at the steps before you run them.`, n && `${n === 1 ? "One step is" : `${n} steps are`} not known here and left out.`, odd && `${odd === 1 ? "One choice does" : `${odd} choices do`} not fit and stay as usual.`, left.length && `Not in the file, so fill in yourself: ${[...new Set(left)].join(", ")}.`].filter(Boolean).join(" "));
  }
  /** A second recipe with the same steps, opened to be changed. */
  async function copy(n, l) {
    const to = free(n);
    if (!save(to, l)) return toast("This browser did not keep the recipe. It has no room for it or does not allow it."); show(to, false); recs(); await use(l, to); h1.focus(); toast(`“${to}” is open. Change the steps, then save it.`);
  }
  async function keep() {
    const i = el("input", { type: "text", "aria-label": "Name", maxlength: "40", placeholder: "Name", dir: "auto", value: name });
    const n = await dialog("Save this recipe", el("div", {}, i, el("p.small", {}, "Kept in this browser. Passwords and chosen files are not saved.")), [{ label: "Save", value: () => i.value.trim() || false }, { label: "Cancel", ghost: true, value: () => null }]);
    if (!n) return;
    if (!save(n, steps.map((s) => [s.id, Object.fromEntries(Object.entries(s.f.val).filter(([k]) => { const o = (s.d.opts || []).find((x) => x.id === k); return o && o.type !== "password" && o.type !== "file"; }))]))) return toast("This browser did not keep the recipe. It has no room for it or does not allow it.");
    name = n; gone.hidden = true; recs(); if (shown(n)) toast("Saved. It is on your desk now.", { label: "Do not show it there", run: () => { show(n, false); recs(); } }); else toast("Saved.");
  }
  async function run() {
    if (running) return; const need = missing(); if (need) return m.fail(new UserError(need + "."), false);
    running = true; face(); res.hidden = true; res.used = res.sig(); if (name) used(name); const list = [...steps], from = [...files], notes = []; let safe = null; const before = from.reduce((a, f) => a + f.size, 0);
    try {
      let cur = [], n = 0; const side = []; // side: a text file or a picture that a step made besides its PDF. The next steps cannot use it, so it waits for the end
      const total = list.length + 1;
      m.set(0.02, "Working…");
      for (const f of from) { if (f.pdf) { cur.push(f); continue; } const say = `Turning ${f.name} into PDF`; m.set(0.05, say); const r = await asPdf(f, () => m.set(0.05, say)); if (r.note) notes.push(`${f.name}: ${r.note}`); for (const o of r.outs || r) cur.push(await intake(new File([o.blob], o.name, { type: o.blob.type }))); }
      for (const s of list) {
        n++; const name = nm(s.id), groups = s.d.each ? cur.map((c) => [c]) : [cur]; let outs = [];
        for (let g = 0; g < groups.length; g++) { if (s.id !== "bates-numbering" && !s.d.each && s.id !== "merge" && groups[g].length > 1) { for (const c of groups[g]) outs.push(...await one(s, [c])); } else outs.push(...await one(s, groups[g])); }
        async function one(s, fs) { let r; try { r = await s.d.run({ files: fs, file: fs[0], taken: outs, opts: s.f.val, progress: (p, t) => m.set((n + (p || 0)) / total, `Step ${n}, ${name}: ${t || ""}`) }); } catch (e) { throw e instanceof UserError ? new UserError(`${name}: ${e.message}`) : e; } if (r.note) notes.push(`${name}: ${r.note}`); return r.outs || r; }
        if (n === list.length) { cur = [...outs, ...side]; break; }
        const next = outs.filter((o) => /\.pdf$/i.test(o.name)); side.push(...outs.filter((o) => !next.includes(o))); safe = { outs: [...next, ...side], name, n }; cur = []; for (const o of next) cur.push(await intake(new File([o.blob], o.name, { type: o.blob.type }), askPassword));
        if (!cur.length) throw new UserError(`${name} left nothing to work on.`);
      }
      m.done(); const a = document.activeElement; results(res, cur, { before: from.length === 1 ? before : 0, note: [...new Set(notes)].join(" "), zip: "workflow" });
      if (!a || a === document.body || a === go || line.contains(a)) res.focus({ preventScroll: true });
    } catch (e) {
      m.fail(e); // what the steps before made is not lost
      if (safe?.outs.length) results(res, safe.outs, { warn: `Finished up to step ${safe.n}, ${safe.name}`, note: "The steps after it are missing in this copy. Your own files are not changed.", zip: "workflow" });
    }
    running = false; face();
  }
  recs(); draw();
  const want = /^#run=(.+)/.exec(location.hash)?.[1];
  if (want) {
    history.replaceState(history.state, "", location.pathname + location.search); // a second visit starts with an empty page
    let n = ""; try { n = decodeURIComponent(want); } catch { /* not one of ours */ } const all = read(), l = Object.hasOwn(all, n) && all[n];
    if (!l) { gone.hidden = false; gone.textContent = "These steps are not saved in this browser any more. Choose others."; } else if (!(await use(l, n)) && late() < 0) { fold(); auto = true; }
  }
  return { async take(fs) { await dz.take(fs); const start = auto; auto = false; if (!start || !files.length || !folded) return; if (!missing()) await run(); } };
}
export default { workflow: { mount } };
