// Chain runner-style tools. Recipes stay in this browser, see steps.js, or are saved as a file by hand, see below. Opened from the desk as workflow/#run=name, it takes the papers and starts by itself.
import { $, $$, el, L, openLib, savePdf, out, stem, UserError, plural, download } from "./core.js";
import { dropzone, fields, results, meter, dialog, toast, busy, hear, asWords, trackLate, errorText, saveAs, took } from "./ui.js";
import { load } from "../tool.js";
import { onMine, pick as fromMine } from "./mine-pick.js";
import { ACCEPT, OWN, forget, maker, needs, pin, pinned, pinsFirst, recipes as read, save, show, shown, used } from "./steps.js";
import { ASKS, hint, lacks, phrase, read as onlyOf, skipped, tidy as tidyOnly, values, withOnly } from "./only.js";
import { JOINS, awake, board, naming, rest, through, trial } from "./pile.js";
import { until } from "./stop.js";
const own = {
  rotate: { name: OWN.rotate, opts: [{ id: "deg", label: "Turn", type: "select", options: [["90", "Right"], ["180", "Upside down"], ["270", "Left"]] }], each: true, async run({ file, opts }) { const { degrees } = await L.lib(), d = await openLib(file.bytes); for (const p of d.getPages()) p.setRotation(degrees((p.getRotation().angle + +opts.deg) % 360)); return [out(file.name, await savePdf(d))]; } },
  merge: { name: OWN.merge, opts: [], async run({ files }) { const { PDFDocument } = await L.lib(), { carry } = await import("./ops-pages.js"), d = await PDFDocument.create({ updateMetadata: false }); for (const f of files) { const s = await openLib(f.bytes); for (const p of await carry(d, s, s.getPageIndices())) d.addPage(p); } return [out(stem(files[0].name) + "-merged.pdf", await savePdf(d))]; } },
  name: { name: OWN.name, ...naming },
};
const mid = ["compress-pdf", "ocr-pdf", "watermark-pdf", "page-numbers", "header-footer", "bates-numbering", "overlay-pdf", "qr-on-pdf", "resize-pdf", "n-up-pdf", "booklet-pdf", "extract-pages", "remove-blank-pages", "reverse-pdf", "split-pdf", "grayscale-pdf", "dark-mode-pdf", "flatten-pdf", "sanitize-pdf"];
const end = ["protect-pdf", "pdf-to-jpg", "pdf-to-png", "pdf-to-word", "pdf-to-excel", "pdf-to-text", "pdf-to-markdown"];
const recipes = { "Ready to email": [["sanitize-pdf"], ["compress-pdf"]], "Marked and locked copy": [["watermark-pdf"], ["compress-pdf"], ["protect-pdf"]], "Clean up a scan": [["remove-blank-pages"], ["ocr-pdf"], ["compress-pdf"]], "Court bundle": [["merge"], ["page-numbers"], ["sanitize-pdf"]],
  "One file under 1 MB": [["merge"], ["compress-pdf", { mode: "target", size: 1, unit: "MB" }]], "Scan to Word": [["ocr-pdf"], ["pdf-to-word"]], "Print for less": [["merge"], ["remove-blank-pages"], ["grayscale-pdf"], ["n-up-pdf"]], "Scans with good names": [["ocr-pdf"], ["name"]], "Final copy": [["flatten-pdf"], ["sanitize-pdf"], ["protect-pdf"]] };
/** What comes out at the end, in words. */
const GIVES = { "pdf-to-word": "Word file", "pdf-to-excel": "Excel file", "pdf-to-text": "text file", "pdf-to-markdown": "Markdown file" };
function gives(steps) {
  const ids = steps.map((s) => s.id), at = ids.lastIndexOf("merge"), cut = steps.findLastIndex((s) => s.id === "split-pdf" || (s.id === "extract-pages" && s.f.val.each === "many")), end = ids.at(-1), or = steps.at(-1).only() ? ", or the PDF where that step is skipped" : ""; if (/^pdf-to-(jpg|png)$/.test(end)) return `a ${end.slice(-3).toUpperCase()} picture of every page${or}`; if (cut > at) return `several ${GIVES[end] ? GIVES[end] + "s" : "PDFs"}, cut as you choose${steps[cut].only() ? ", or one where that step is skipped" : ""}${GIVES[end] ? or : ""}`;
  const w = GIVES[end] || (end === "protect-pdf" && !steps.at(-1).only() ? "locked PDF" : "PDF"); return at >= 0 ? (steps[at].only() ? `one ${w} from the files that fit “${own.merge.name}”, and each other file by itself` : `one ${w} from all your files${GIVES[end] ? or : ""}`) : `one ${w} for each file${GIVES[end] ? or : ""}`;
}

/* ---------- A recipe as a file ---------- */
// {made: "PDFBachat", kind: "recipe", v: 1, or 2 when a step has a condition, so that an older copy of the page refuses the file and does not run the step on every file, name, steps: [{step, set: {choice: value}, left: [choices that were filled in but do not go along], only: the condition, see only.js, without typed words}]}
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
/** A choice as the page shows it. */
const inWords = (o, v) => (o.type === "select" ? String(o.options.find(([x]) => String(x) === String(v))?.[1] ?? v) : v === true ? "yes" : v === false ? "no" : v == null || v === "" ? "empty" : v + (o.unit || ""));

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
  const ol = el("ol.files.ys-set"), fl = el("ol.files.ys-pile"), m = meter({ stop: true }), res = el("div.plate.out.ys-res", { hidden: true, tabindex: "-1", role: "group", "aria-label": "Result" }), rec = el("div.tools"), mineL = el("ul.ys-own"), mineH = el("h3.ys-kind", {}, "Your recipes");
  const add = el("select", { "aria-label": "Add a step" }, el("option", { value: "" }, "Add a step…"), el("optgroup", { label: "Change the PDF" }, [...Object.keys(own), ...mid].map((i) => el("option", { value: i }, nm(i)))), el("optgroup", { label: "Finish with" }, end.map((i) => el("option", { value: i }, nm(i)))));
  add.onchange = async () => { const v = add.value; add.value = ""; if (!v) return; const s = await make(v); if (s) { steps.push(s); draw(); } else toast(`${nm(v)} cannot run in a workflow.`); };
  const dz = dropzone({ accept: ACCEPT, multi: true, onfiles: (f) => { files.push(...f); rest(files); drawFiles(); } });
  const mineB = el("button.btn.ghost.small", { type: "button", onclick: async () => { const fs = await fromMine({ takes: ACCEPT }); if (fs) await dz.take(fs); } }, "From My papers"), mineP = el("p.acts", { hidden: true }, mineB); onMine((n) => (mineP.hidden = !n));
  const go = el("button.btn", { type: "button", onclick: () => run() }, "Run workflow"), hold = el("button.btn.ghost", { type: "button", hidden: true, onclick: () => pause() }, "Pause"), more = el("button.btn.ghost", { type: "button", hidden: true, onclick: () => { const w = wrong(); w ? change(w.e, w.f) : run({ only: true }); } }, "Try again");
  const P = board({ list: fl, remove(f) { const i = files.indexOf(f); if (i < 0) return; files.splice(i, 1); drawFiles(); ($("button:not(:disabled)", fl.children[Math.min(i, files.length - 1)]) || $("button", dz.box)).focus({ preventScroll: true }); }, save(outs, b) { for (const o of outs) saveAs(o); outs.forEach((o) => took.add(o.blob)); took.say?.(b); }, change: (e, f) => change(e, f) });
  let paused = false, goOn = null, share = 0.02; const SOON = "Pauses after the step it is doing now."; // goOn: ends the wait of a pause. share: how far the run is
  const saveB = el("button.lnk", { type: "button", onclick: keep }, "Save this recipe");
  const pick = el("input.vh", { type: "file", accept: ".json,application/json", tabindex: "-1", "aria-hidden": "true", onchange: () => { const f = pick.files[0]; pick.value = ""; if (f) look(f); } }), openB = el("button.lnk", { type: "button", onclick: () => pick.click() }, "Open a recipe file");
  const gone = el("p.note", { role: "status", hidden: true }), got = el("summary.small"), how = el("div"), end1 = el("details.ys-how", { hidden: true }, got, how), h1 = el("h2", { tabindex: "-1" }, "1. Steps"), full = el("div", {}, el("p.small", {}, "Start from a recipe, or add your own steps."), mineH, mineL, el("h3.ys-kind", {}, "Ready-made"), rec, gone, ol, end1, el("p.acts", {}, add), el("p.acts", {}, saveB, openB, pick)), line = el("div", { hidden: true });
  const first = el("section.step", {}, h1, line, full); trackLate(res, first, () => asWords(steps.map((s) => [s.id, s.f.val, s.only()])));
  const T = trial({ files: () => files, steps: () => { const n = missing(); return n ? n + "." : ready(); }, toPdf: (f, say) => { say(`Turning ${f.name} into PDF`); return asPdf(f, () => say(`Turning ${f.name} into PDF`)); }, on(x) { running = x; face(); }, change: (e, f) => change(e, f) });
  root.append(el("div.plate.work", {}, first, el("section.step", {}, el("h2", {}, "2. Your files"), el("p.small", {}, "Word, Excel, pictures and text files are turned into PDF first."), dz.box, mineP, P.sum, P.once, fl), T.box, el("section.step.run", {}, el("p.acts", {}, go, more, hold), m.box)), res);
  for (const e of ["input", "change", "click"]) first.addEventListener(e, () => setTimeout(fresh));
  ol.addEventListener("change", tell);
  /** One step with its choices. Null when there is no such tool any more. */
  async function make(id, val, only) {
    let d; try { d = await def(id); } catch { d = null; } if (!d?.run) return null;
    const os = (d.opts || []).filter((o) => o.id !== "files"), f = fields(os);
    for (const [k, v] of Object.entries(val || {})) { const o = os.find((x) => x.id === k); if (o && !/^(password|file|head)$/.test(o.type) && (o.type !== "select" || o.options.some(([x]) => String(x) === String(v)))) f.set(k, v); }
    if (val && "l_eng" in val) for (const o of os) if (/^l_/.test(o.id) && !(o.id in val)) f.set(o.id, false); // languages that came later stay off in an old workflow
    const at = {}, q = fields(ASKS, () => mark()), when = el("p.small.ys-only", { hidden: true }), tip = el("p.small", { hidden: true }), s = { id, d, f, q, when, tip, only: () => onlyOf(q.val), at: (k) => (at[k] ||= (k.startsWith("only") ? q : f).box.querySelector(`[id^="o-${k}-"]`)) };
    const mark = () => { const o = s.only(), t = phrase(o); when.hidden = tip.hidden = !o; when.textContent = t && `${t[0].toUpperCase()}${t.slice(1)}.${id === "protect-pdf" ? " All other files will not be locked." : ""}`; tip.textContent = hint(o); }; for (const [k, v] of Object.entries(values(only))) q.set(k, v); return s;
  }
  const late = () => { const i = steps.findIndex((s) => end.includes(s.id)); return i >= 0 && i < steps.length - 1 ? i : -1; };
  /** The keyboard stays on the button that was pressed, now at the step in its new place. The other one of the pair where that is at an end. */
  const keepOn = (i, k) => { const b = $$(".ib", ol.children[i]); (b[k].disabled ? b[1 - k] : b[k]).focus(); }, shift = (i, d) => { const s = steps.splice(i, 1)[0]; steps.splice(i + d, 0, s); draw(); keepOn(i + d, d > 0 ? 1 : 0); hear(`${nm(s.id)} is step ${i + d + 1} of ${steps.length} now.`); };
  const takeOut = (i) => { const [s] = steps.splice(i, 1); draw(); (ol.children[Math.min(i, steps.length - 1)]?.querySelector(".ib:last-of-type") || add).focus(); hear(`${nm(s.id)} was removed. ${plural(steps.length, "step")} left.`); };
  /** "Compress PDF", with its number where two steps have the same name. */
  const called = (i) => nm(steps[i].id) + (steps.filter((s) => s.id === steps[i].id).length > 1 ? `, step ${i + 1},` : "");
  function draw() {
    const at = late();
    ol.replaceChildren(...steps.map((s, i) => el("li", { style: { display: "block" } }, el("div.tools", {}, el("b", { style: { flex: "1" } }, `${i + 1}. ${nm(s.id)}`), el("button.ib", { type: "button", "aria-label": `Move ${called(i)} up`, disabled: !i, onclick: () => shift(i, -1) }, "↑"), el("button.ib", { type: "button", "aria-label": `Move ${called(i)} down`, disabled: i === steps.length - 1, onclick: () => shift(i, 1) }, "↓"), el("button.ib", { type: "button", "aria-label": `Remove ${called(i).replace(/,$/, "")}`, onclick: () => takeOut(i) }, "×")), at >= 0 && at < i && el("p.bad", {}, `Move this above “${nm(steps[at].id)}”, which must be last.`), s.when, el("details", {}, el("summary.small", {}, "Options"), s.q.box, s.tip, (s.d.opts || []).length > 0 && s.f.box))));
    saveB.hidden = !steps.length; end1.hidden = !steps.length || at >= 0; tell(); drawFiles();
  }
  const ready = () => steps.map((s) => ({ id: s.id, d: s.d, name: nm(s.id), val: { ...s.f.val }, only: s.only() })), joins = () => steps.some((s) => JOINS.test(s.id));
  function drawFiles() { P.set(files, joins()); fresh(); face(); busy(files.length > 0); }
  /** Other steps or choices than those of the last run: what each file stood at counts no more. Results that are there stay, and say so. */
  function fresh() { const s = res.sig(); if (!running && P.sig && P.sig !== s) { P.clear(); P.set(files, joins()); m.box.hidden = true; face(); } T.draw(steps.length > 0 && late() < 0 && !P.on && !P.begun, s); } // a try is for before the run
  function tell() {
    if (!steps.length) return; const g = gives(steps); const cond = steps.some((s) => s.only()); got.textContent = `You get: ${g}.`;
    how.replaceChildren(...[["Files it takes", "PDF, Word, Excel, PowerPoint, pictures, text, CSV, web pages, Markdown and EPUB. All but PDF are turned into PDF first."], ["What is done, in this order", steps.map((s) => withOnly(nm(s.id), s.only())).join(", then ") + "."], ["What comes out", `${g[0].toUpperCase() + g.slice(1)}.${steps.some((s) => (s.id === "ocr-pdf" && s.f.val.txt) || (s.id === "pdf-to-markdown" && s.f.val.pics)) ? " The extra files you ticked in a step come with it." : ""}${cond ? " A file that skips a step comes out without it." : ""} More than one file can be saved together as a ZIP.`], ...(cond ? [["If a file does not fit an “Only if”", `It skips that step and goes on as it is. The list says which step and why.${steps.some((s) => s.id === "protect-pdf" && s.only()) ? " A file that skips the lock is not locked, and that is said in bold." : ""}`]] : []), ["Your own files", "They stay as they are. You get new copies."], ["If a step fails", "The other files go on, and you see why it failed. What the steps before it made can still be saved."]].map(([h, p]) => el("p.small", {}, el("b", {}, h + ": "), p)));
  }
  const face = () => {
    const bad = P.count("fail"), todo = P.count("wait"), cont = !P.whole && P.begun && P.sig === res.sig(); go.disabled = running || !steps.length || !files.length || late() >= 0; go.hidden = P.on; hold.hidden = !P.on; hold.textContent = paused ? "Go on" : "Pause"; hold.classList.toggle("ys-main", paused);
    go.textContent = !cont ? (P.whole ? "Run again" : "Run workflow") : todo ? `Go on with ${plural(todo, "file")}` : bad && bad < files.length ? "Go on without the failed" : bad ? "Run again" : "Go on"; more.hidden = running || !cont || !bad || bad === files.length; more.textContent = bad > 1 ? `Try again: ${bad} failed` : "Try again: 1 failed"; { const w = cont && wrong(); if (w) { more.hidden = running; more.textContent = `Change step ${w.e.step + 1}`; } } if (cont && !todo && bad && bad < files.length && !joins()) go.textContent = "Run all again"; const again = !more.hidden && (go.textContent === "Run all again" || (cont && !!wrong())); more.classList.toggle("ys-main", again); go.classList.toggle("ys-side", again); T.busy(running);
  };
  /** When all that failed, failed at a choice of one step: trying again changes nothing, the step has to. -> {e, f}, or null */
  function wrong() { if (P.bad?.choice) return { e: P.bad }; const l = P.lanes.filter((x) => x.st === "fail"); return l.length && l.every((x) => x.e?.choice && x.e.step === l[0].e.step) ? { e: l[0].e, f: l[0].f } : null; }
  /** Leads to the step that failed: opens its choices, says there what was wrong, and puts the focus on the likely field. */
  function change(e, f) {
    const s = steps[e.step], li = ol.children[e.step]; if (!s || !li) return; unfold(); ol.querySelector(".ys-wrong")?.remove(); const os = (s.d.opts || []).filter((o) => s.at(o.id) && !s.at(o.id).closest("[hidden]")), o = os.find((x) => x.pick) || os.find((x) => /^(text|number|password|file)$/.test(x.type)) || os[0], i = e.only ? s.at("only") : o && s.at(o.id), d = li.querySelector("details"); if (d) d.open = true; const more = i?.closest("details"); if (more) more.open = true;
    const no = el("p.bad.ys-wrong", { id: "ys-wrong" }, f && el("bdi", {}, f.name), f && ": ", e.plain || errorText(e)); (d?.querySelector("summary") || li.firstChild).after(no); (i || li.querySelector("button")).focus({ preventScroll: true }); i?.setAttribute("aria-describedby", "ys-wrong"); (d || li).addEventListener("input", () => { no.remove(); i?.removeAttribute("aria-describedby"); }, { once: true }); li.scrollIntoView({ block: "center" });
  }
  function pause() {
    if (paused) { paused = false; goOn?.(); goOn = null; return face(); }
    paused = true; face(); m.set(share, SOON); // not as a toast: on a phone that lies on this very button
  }
  /** Puts a whole recipe in place. Steps whose tool is gone are left out, and that is said. */
  async function use(list, from = "") {
    const me = ++turn, l = await Promise.all(list.map(([id, v, o]) => make(id, v, o))); if (me !== turn) return 0;
    const n = l.filter((s) => !s).length; name = from; steps = l.filter(Boolean); gone.hidden = !n; gone.textContent = `${n === 1 ? "One step is" : `${n} steps are`} not here any more. Look at the steps, then run them.`; unfold(); draw(); return n;
  }
  /** Steps that came from the desk stand in one line. Only what still has to be typed or chosen is open below it. */
  function fold() {
    folded = true; full.hidden = true; line.hidden = false;
    const asks = steps.flatMap((s) => asksOf(s).map((n) => [s, n]));
    line.replaceChildren(el("div.ys-line", {}, el("div", {}, el("b", { dir: "auto" }, name), el("p.small", {}, steps.map((s) => withOnly(nm(s.id), s.only())).join(", "))), el("button.btn.ghost.small", { type: "button", onclick: () => { unfold(); h1.focus(); } }, "Change the steps")),
      ...asks.map(([s, n]) => el("div.ys-ask", { onkeydown: (e) => { if (e.key === "Enter" && e.target.matches("input:not([type=file])") && !e.isComposing) { e.preventDefault(); go.click(); } } }, el("h3", {}, n.say), n.note && el("p.small", {}, n.note), el("div.flds", {}, n.ids.map((id) => { const r = s.at(id).closest(".fld"), hold = document.createComment(""); r.before(hold); held.push(() => hold.replaceWith(r)); return r; })))));
  }
  function unfold() { if (!folded) return; folded = false; for (const back of held.splice(0)) back(); line.hidden = true; line.replaceChildren(); full.hidden = false; }
  const asksOf = (s) => [needs(s.id, s.f.val, nm(s.id)), lacks(s.only(), nm(s.id))].filter(Boolean);
  /** The first thing that is still missing gets the focus. Gives what to say about it. */
  function missing() {
    for (const s of steps) { const [n] = asksOf(s); if (!n) continue; const i = s.at(n.first || n.ids[0]), d = i.closest("details"); if (d) d.open = true; i.focus(); return n.say; }
    return "";
  }
  function recs() {
    rec.replaceChildren(...Object.entries(recipes).map(([n, l]) => el("button.btn.ghost.small", { type: "button", onclick: () => use(l) }, n)));
    const all = read(), mine = pinsFirst(Object.keys(all)).map((n) => [n, all[n]]); mineL.hidden = mineH.hidden = !mine.length;
    mineL.replaceChildren(...mine.map(([n, l]) => el("li", {}, el("button.btn.ghost.small", { type: "button", onclick: () => use(l, n) }, el("span", { dir: "auto" }, n)), el("label", {}, el("input", { type: "checkbox", checked: shown(n), "aria-label": `Show ${n} on the desk`, onchange: (e) => show(n, e.target.checked) }), "Show on the desk"), el("button.btn.ghost.small", { type: "button", "aria-label": `Copy ${n}`, onclick: () => copy(n, l) }, "Copy"), el("button.btn.ghost.small", { type: "button", "aria-label": `Save ${n} as a file`, onclick: () => give(n, l) }, "Save as a file"), el("button.ib.ys-pin", { type: "button", "aria-pressed": String(pinned(n)), "aria-label": `Pin ${n}`, title: "Pinned recipes come first, here and on the desk", onclick: () => { if (!pin(n, !pinned(n))) return toast("This browser did not keep that."); recs(); [...mineL.querySelectorAll(".ys-pin")].find((b) => b.getAttribute("aria-label") === `Pin ${n}`)?.focus(); } }, pinned(n) ? "★" : "☆"), el("button.ib", { type: "button", "aria-label": `Forget recipe ${n}`, onclick: () => { const back = forget(n); recs(); ($("button", mineL) || $("button", rec)).focus(); toast("Removed.", { label: "Undo", run: () => { back(); recs(); } }); } }, "×"))));
  }
  /** This name with "copy" behind it, one that no saved recipe has. */
  function free(n) { const all = read(); let to = "", i = 1; do { const end = i > 1 ? ` copy ${i}` : " copy"; to = [...n].slice(0, 40 - end.length).join("") + end; i++; } while (to in all); return to; }
  /** A saved recipe as a small file, for another device or another person. What goes along is said first. */
  async function give(n, l) {
    const got = (await Promise.all(l.map(([id, v, o]) => (STEPS.includes(id) ? make(id, v, o) : null)))).filter(Boolean), left = [];
    if (!got.length) return toast("The steps of this recipe are not here any more."); if (got.length > MOST) return toast(`A recipe file holds up to ${MOST} steps.`);
    const list = got.map((s) => { const x = { step: s.id, set: {}, left: [] }; for (const o of s.d.opts || []) { const v = s.f.val[o.id]; if (fits(o, v)) x.set[o.id] = v; else if (o.id !== "files" && !NEVER.test(o.type) && (!o.show || o.show(s.f.val))) { x.left.push(o.id); left.push(`${o.label} (${nm(s.id)})`); } } const c = s.only(); if (c) { x.only = c.if === "name" ? { if: "name" } : c; if (c.words) left.push(`Words in the name (${nm(s.id)})`); } return x; }), cond = list.some((x) => x.only);
    const i = el("input", { type: "text", "aria-label": "Name", maxlength: "40", dir: "auto", value: n });
    const to = await dialog("Save as a file", el("div", {}, i, el("p.small", {}, `In the file: this name, the steps, ${cond ? "when they run, " : ""}their choices and page numbers. Passwords, chosen files and text you typed are not in it.`), left.length > 0 && el("p.small", {}, `Left out, to be typed again after opening: ${[...new Set(left)].join(", ")}.`)), [{ label: "Save", value: () => i.value.trim() || false }, { label: "Cancel", ghost: true, value: () => null }]);
    if (to) download(new Blob([JSON.stringify({ made: "PDFBachat", kind: "recipe", v: cond ? 2 : 1, name: tidy(to), steps: list }, null, 1)], { type: "application/json" }), `${tidy(to).replace(/[\\/:*?"<>|]+/g, " ").replace(/^[.\s]+/, "").trim() || "Recipe"} recipe.json`);
  }
  /** Opens a recipe file to be looked at. It does not run and is not saved by itself. */
  async function look(f) {
    const me = ++turn, say = (t) => { gone.hidden = false; gone.textContent = t; }, left = [], tells = [], list = []; let v = null, n = 0, odd = 0, pass = 0;
    if (f.size > ROOM) return say("This file is too large for a recipe file. Nothing was changed."); try { v = JSON.parse(await f.text()); } catch { /* said below */ } if (me !== turn) return;
    if (v?.made !== "PDFBachat" || v.kind !== "recipe" || !Array.isArray(v.steps) || !v.steps.length || v.steps.length > MOST) return say("This is not a recipe file from this page, or it is damaged. Nothing was changed.");
    if (v.v !== 1 && v.v !== 2) return say("This recipe file is from a newer version of this page. Load the page again, then open the file. Nothing was changed.");
    // A condition that cannot be read is never taken for "always": then the whole file stays closed.
    if (v.steps.some((s) => s && typeof s === "object" && s.only !== undefined && (v.v !== 2 || !tidyOnly(s.only)))) return say("The condition of a step in this file is damaged, so the file was not opened. Nothing was changed.");
    for (const s of v.steps) {
      const id = STEPS.find((x) => x === s?.step), d = id && (await def(id).catch(() => null)); if (!d?.run) { n++; tells.push(el("li", {}, el("p.bad", {}, "A step that is not known here. It is left out."))); continue; }
      const set = s.set && typeof s.set === "object" ? s.set : {}, ok = {};
      for (const o of d.opts || []) { if (o.id === "files") continue; if (Object.hasOwn(set, o.id) && fits(o, set[o.id])) ok[o.id] = set[o.id]; else if (!NEVER.test(o.type) && Array.isArray(s.left) && s.left.includes(o.id)) left.push(`${o.label} (${nm(id)})`); }
      odd += Object.keys(set).filter((k) => !Object.hasOwn(ok, k)).length; pass += (d.opts || []).filter((o) => o.type === "password" && Object.hasOwn(set, o.id)).length; const cond = s.only && tidyOnly(s.only); if (cond?.if === "name") { if (cond.words) odd++; cond.words = ""; left.push(`Words in the name (${nm(id)})`); } list.push([id, ok, cond]);
      const vals = fields((d.opts || []).filter((o) => o.id !== "files")).val, full = { ...vals, ...ok }, other = (d.opts || []).filter((o) => Object.hasOwn(ok, o.id) && String(ok[o.id] ?? "") !== String(vals[o.id] ?? "") && (!o.show || o.show(full)));
      tells.push(el("li", {}, el("b", {}, nm(id)), el("p.small", {}, other.length ? other.map((o) => `${o.label}: ${inWords(o, ok[o.id])}`).join(". ") + "." : "The usual choices."), cond && el("p.small.ys-only", {}, `${phrase(cond).replace(/^o/, "O")}.${id === "protect-pdf" ? " All other files will not be locked." : ""}`)));
    }
    if (me !== turn) return; if (!list.length) return say("None of the steps in this file are known here. Nothing was changed.");
    const was = tidy(v.name), to = Object.hasOwn(read(), was) ? free(was) : was, odds = [pass && "There was a password in the file. It was not taken.", odd > pass && `${odd - pass === 1 ? "One value does" : `${odd - pass} values do`} not fit and ${odd - pass === 1 ? "stays" : "stay"} as usual.`, left.length && `Not in the file, so fill in yourself: ${[...new Set(left)].join(", ")}.`].filter(Boolean);
    const yes = await dialog("Use this recipe?", el("div", {}, el("p", {}, el("b", { dir: "auto" }, to)), el("p.small", {}, "The file does not say who made it. These steps would run, in this order:"), el("ol.ys-look", {}, tells), odds.map((t) => el("p.small", {}, t)), steps.length > 0 && el("p.small", {}, "They take the place of the steps on this page.")), [{ label: "Use these steps", value: () => true }, { label: "Cancel", ghost: true, value: () => null }]);
    if (!yes || me !== turn) return; auto = false; await use(list, to); h1.focus();
    say([`“${to}” is open and not saved yet.`, n && `${n === 1 ? "One step is" : `${n} steps are`} not known here and left out.`, ...odds].filter(Boolean).join(" "));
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
    if (!save(n, steps.map((s) => [s.id, Object.fromEntries(Object.entries(s.f.val).filter(([k]) => { const o = (s.d.opts || []).find((x) => x.id === k); return o && o.type !== "password" && o.type !== "file"; })), s.only()]))) return toast("This browser did not keep the recipe. It has no room for it or does not allow it.");
    name = n; gone.hidden = true; recs(); if (shown(n)) toast("Saved. It is on your desk now.", { label: "Do not show it there", run: () => { show(n, false); recs(); } }); else toast("Saved.");
  }
  /** Steps that were skipped after the files were put together: said at the file, or below the result for one made of several. */
  function leftOut(step, outs, no, all, who, notes) {
    const lanes = new Map(); for (const x of no) { const l = who.get(x.x) || [], k = l.length === 1 ? l[0] : null; lanes.has(k) ? lanes.get(k).push(x) : lanes.set(k, [x]); }
    for (const [l, xs] of lanes) { if (!l) { for (const x of xs) notes.push(`${x.name}: ${skipped(step.name, [{ ...x, as: "" }], 1)}.`); continue; } const t = skipped(step.name, xs, all.filter((x) => who.get(x)?.length === 1 && who.get(x)[0] === l).length); l.late.push(t); if (step.id === "compress-pdf") l.fat = true; if (JOINS.test(step.id)) l.apart = true; if (step.id === "protect-pdf" && outs.some((o) => o.bare && who.get(o)?.[0] === l)) l.bareLate = t; }
  }
  /** What the head of the result has to say when a lock was not put on or nothing was done: {warn}, or nothing. steps: how many there were. */
  function open(outs, steps) {
    const n = outs.some((o) => o.bare) ? outs.filter((o) => o.bare || !/\.pdf$/i.test(o.name)).length : 0, m = outs.length; if (n) return { warn: m === 1 ? "This file is not locked" : n === m ? `None of these ${m} files are locked` : `${n} of ${m} files ${n === 1 ? "is" : "are"} not locked` };
    return m && outs.every((o) => o.keep) ? { warn: "Nothing was changed: every step was skipped" } : m && outs.every((o) => o.miss === steps) ? { warn: "Every step was skipped", before: 0 } : {};
  }
  /** Runs what is not done yet. only: the files that failed. */
  async function run({ only } = {}) {
    if (running) return; const need = missing(); if (need) return m.fail(new UserError(need + "."), false);
    const list = ready(), sig = res.sig(), at = list.findIndex((s) => JOINS.test(s.id)), first = at < 0 ? list : list.slice(0, at), last = at < 0 ? [] : list.slice(at), idle = () => P.lanes.some((l) => l.st === "wait");
    if (P.sig !== sig || P.whole || (!only && P.count("fail") === files.length) || (!only && at < 0 && !idle())) P.clear(); P.sig = sig; const skip = !only && at >= 0 && P.begun && !idle(); // skip: the failed ones are left out on purpose
    if (only) for (const l of P.lanes) if (l.st === "fail") l.st = "wait"; const some = only && new Set(P.lanes.filter((l) => l.st === "wait" && l.why)); for (const l of P.lanes) { l.held = false; if (l.st !== "fail") l.why = ""; }
    running = P.on = true; P.bad = null; paused = false; ol.querySelector(".ys-wrong")?.remove(); P.set(files, at >= 0); fresh(); const hot = document.activeElement; face(); if (hot === go || hot === more) hold.focus({ preventScroll: true }); res.hidden = true; res.used = sig; if (name) used(name);
    const got = first.map(() => new Map()), size0 = files.length === 1 ? files[0].size : 0, notes = []; share = 0.02; let k = 0, safe = null, cur = null;
    const next = () => P.lanes.find((l) => l.st === "wait" && (!some || some.has(l))), total = () => k + P.lanes.filter((l) => l.st === "work" || (l.st === "wait" && (!some || some.has(l)))).length + last.length;
    const gate = async () => { if (!paused) return; const l = cur; if (l) { l.say = "Paused"; P.paint(l); } m.set(share, P.count("done") && at < 0 ? "Paused. What is done can be saved from the list." : "Paused."); await until(new Promise((r) => (goOn = r))); };
    const set = (p, t, end) => m.set((share = Math.max(0.02, p)), paused ? SOON : t, end);
    try {
      set(0, "Working…");
      for (let l; (l = next()); k++) {
        const i = files.indexOf(l.f), many = files.length > 1, mine = [], c = { from: 0, nth: i + 1, of: files.length, notes: mine, gate, taken: (s) => [...got[s]].filter(([x]) => x !== l).flatMap(([, o]) => o), made: (s, o, no, all) => { got[s].set(l, o.map((x) => ({ name: x.name }))); if (!no.length) return; const t = skipped(list[s].name, no, all.length); l.skips.push(t); if (list[s].id === "compress-pdf") l.fat = true; if (o.some((x) => x.bare)) l.bare = t; },
          say(s, p, t) { if (l.st !== "work") return; const all = total(), what = `${list[s].name}${t ? ": " + t : ""}`; l.say = `Working: step ${s + 1} of ${list.length}, ${list[s].name}`; P.paint(l); set((k + (s + p) / first.length) / all, many ? `File ${i + 1} of ${files.length}: ${what}` : `Step ${s + 1}, ${what}`, many ? (k + 1) / all : undefined); } };
        l.st = "work"; l.say = "Working"; l.safe = null; l.skips = []; l.bare = ""; l.fat = false; P.paint(l); cur = l;
        try {
          await gate(); let fs = [l.f]; if (!l.f.pdf) { const say = `Turning ${l.f.name} into PDF`; l.say = "Turning it into PDF"; P.paint(l); set(k / total(), say); const r = await asPdf(await awake(l.f), () => set(share, say)); if (r.note) mine.push(r.note); fs = r.outs || r; }
          l.outs = await through(fs, first, c); if (!l.outs.length || (at >= 0 && !l.outs.some((x) => x.pdf || /\.pdf$/i.test(x.name)))) throw new UserError("Nothing was left to work on.");
          l.notes = [...new Set(mine)]; l.note = l.notes.join(" "); l.st = "done";
        } catch (e) { if (m.stopping || e?.name === "Stopped") throw e; l.st = "fail"; l.e = e; l.why = errorText(e); l.safe = c.safe; for (const g of got) g.delete(l); }
        cur = null; P.paint(l);
      }
      const L0 = P.lanes, good = L0.filter((l) => l.st === "done"), bad = L0.filter((l) => l.st === "fail");
      if (!good.length) { const same = new Set(bad.map((l) => l.why)).size === 1; m.fail(same ? bad[0].e : new UserError("None of these files could be done. The reasons are in the list."), files.length > 1 ? false : undefined); if (files.length === 1 && bad[0].safe) safe = bad[0].safe; }
      else if (last.length && bad.length && !skip) m.fail(new UserError(`${plural(bad.length, "file")} failed, so nothing is put together yet. Try again, remove ${bad.length === 1 ? "it" : "them"}, or go on without.`), false);
      else {
        let outs = good.flatMap((l) => l.outs); const word = good.flatMap((l) => (l.note ? [l.note] : []));
        if (last.length) {
          P.tail = ""; for (const l of good) { l.late = []; l.apart = false; l.bareLate = ""; } const isPdf = (x) => x.pdf || /\.pdf$/i.test(x.name), side = outs.filter((x) => !isPdf(x)), pdfs = outs.filter(isPdf), who = new Map(good.flatMap((l) => l.outs.map((o) => [o, [l]]))), c = { from: at, nth: 1, of: 1, notes, gate, who, made: (s, o, no, all) => leftOut(last[s], o, no, all, who, notes), say(s, p, t) { set((k + s + p) / (k + last.length), `Step ${at + s + 1}, ${last[s].name}${t ? ": " + t : ""}`); } };
          try { outs = [...(await through(pdfs, last, c)), ...side]; } catch (e) { safe = c.safe ? { ...c.safe, outs: [...c.safe.outs, ...side] } : first.length ? { outs, n: at, name: list[at - 1].name } : null; throw e; } for (const l of good) l.apart &&= outs.some((o) => !side.includes(o) && who.get(o)?.length === 1 && who.get(o)[0] === l); P.tail = "done"; // a later step may have put it together after all
          if (bad.length) notes.push(`Left out: ${bad.map((l) => l.f.name).join(", ")}.`);
        }
        m.done(); const no = P.skipped, a = document.activeElement, one = new Set(word).size === 1 && word.length === good.length; if (word.length && !(files.length > 1 && (one || no))) notes.unshift(files.length === 1 ? word[0] : "Some files have a note in the list above.");
        if (no) notes.push(files.length === 1 ? `${[...(good[0].skips || []), ...(good[0].late || [])].join(". ")}.` : `${plural(no, "file")} skipped a step: see the list above.`);
        results(res, outs, { before: good[0].fat ? 0 : size0, ...open(outs, list.length), note: [...new Set(notes)].join(" "), zip: "workflow", ...(!last.length && bad.length && { left: bad.map((l) => ({ name: l.f.name, text: l.why })) }) });
        if (!a || a === document.body || a === go || a === hold || line.contains(a)) res.focus({ preventScroll: true });
      }
    } catch (e) {
      const off = m.stopping || e?.name === "Stopped"; if (!off && !cur && e?.choice) P.bad = e; const done = P.lanes.filter((l) => l.st === "done" && l.outs.every((o) => o.blob)); if (cur) cur.st = "wait"; for (const l of P.lanes) if (l.st === "wait") l.held = true;
      m.fail(e, off ? false : undefined, { say: files.length > 1 ? `Stopped after ${P.count("done") + P.count("fail")} of ${files.length} files. What is done is kept.` : "Stopped. Your files and choices are still here." });
      if (off && !safe && !last.length && done.length) results(res, done.flatMap((l) => l.outs), { warn: `Stopped: ${done.length} of ${plural(files.length, "file")} done`, note: `The other files can go on from where it stopped.${done.some((l) => l.bare) ? " Some of these files are not locked: see the list above." : ""}`, zip: "workflow" });
    } // what the steps before made is not lost
    if (safe?.outs.length) results(res, safe.outs, { warn: `Finished up to step ${safe.n}, ${safe.name}`, note: "The steps after it are missing in this copy. Your own files are not changed.", zip: "workflow" });
    const inBar = document.activeElement === hold; running = P.on = paused = false; goOn = null; P.set(files, at >= 0); fresh(); face(); if (inBar) (go.disabled || go.hidden ? res : go).focus({ preventScroll: true });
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
