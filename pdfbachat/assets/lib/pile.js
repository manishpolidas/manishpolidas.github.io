// The work of the Workflow page: one file through its steps, a list that tells how each file stands, and a try on one file before all of them run. workflow.js puts them together. Look: steps.css.
import { L, drawn, el, intake, openBlob, openJs, plural, render, savePdf, size, UserError, items, rows } from "./core.js";
import { askPassword, errorText, meter } from "./ui.js";
import { LOTS, count as letterCount, pageIs, pages, skipped, unmet } from "./only.js";

/** Steps that take all files at once. Every other step takes one file after the other. */
export const JOINS = /^(merge|bates-numbering)$/;
const PDF = (o) => /\.pdf$/i.test(o.name), ending = (n) => /(\.[^.]+)?$/.exec(n)[0].toLowerCase();

/* ---------- Files that wait ---------- */
// A large pile does not wait in memory. Its files are read again from the device when their turn comes.
const ROOM = 60 * 1048576;
export function rest(files) { let n = 0; for (const f of files) if (f.bytes && f.file && !f.wasLocked && (n += f.bytes.length) > ROOM) f.bytes = null; }
export async function awake(f) {
  if (f.bytes) return f;
  try { return { ...f, bytes: new Uint8Array(await f.file.arrayBuffer()) }; } catch { throw new UserError(`“${f.name}” could not be read again. If it was moved or changed, remove it here and add it once more.`); }
}
/** A file, or what a step made, ready for the next step. */
async function ready(x) { if (x.keep) return { ...(await awake(x.keep)), named: x.named }; if (!x.blob) return awake(x); const f = await intake(new File([x.blob], x.name, { type: x.blob.type }), askPassword); f.named = x.named; return f; }

/* ---------- Conditions ---------- */
/** Which pages of a PDF are pictures. See pages() in only.js. */
async function lookAt(f, say) {
  const d = await openJs(f.bytes); let no = 0;
  try {
    return await pages(d.numPages, async (i) => {
      no = i; if (i % 5 === 0) say?.(`Looking at page ${i} of ${d.numPages}`); const pg = await d.getPage(i), n = letterCount((await pg.getTextContent()).items.map((x) => x.str || "")); if (n >= LOTS) { pg.cleanup(); return "text"; }
      const w = await drawn(pg), k = pageIs(n, { cover: w.pics.reduce((a, p) => a + (p.x2 - p.x) * (p.y2 - p.y), 0) / (w.w * w.h_), shapes: w.shapes.length, ghost: letterCount(w.ink.filter((x) => x.hidden).map((x) => x.s)) }); pg.cleanup(); return k;
    });
  } catch (e) { if (e?.name === "Stopped" || e instanceof UserError || /memory|allocation/i.test(e?.message)) throw e; console.warn(e); throw new UserError(`Page ${no || 1} of “${f.name}” could not be read`); } finally { await d.loadingTask.destroy().catch(() => {}); }
}
/** Holds a file against the condition of a step, as it is now. Gives {why: why it skips the step, or "", f: the file, when it was opened for that}. What cannot be told is an error, never a guess. */
async function fits(s, x, step, say) {
  const o = s.only; if (!o) return { why: "" }; let f = null;
  try { const it = { name: x.name, size: x.blob ? x.blob.size : x.file?.size ?? x.size }; if (/^(more|fewer|scan|text)$/.test(o.if)) { f = await ready(x); it.pages = f.pages; if (!(it.pages > 0)) throw new UserError(`The pages of “${x.name}” could not be counted`); if (/^(scan|text)$/.test(o.if)) it.look = await lookAt(f, say); } return { why: unmet(o, it), f }; } catch (e) {
    if (!(e instanceof UserError)) throw e; const plain = `${e.message.replace(/\.$/, "")}, so “Only if” could not be checked and the step was not run.`; throw Object.assign(new UserError(`${s.name}: ${plain}`), { kind: e.kind, step, only: true, choice: true, plain });
  }
}
/** A file that skipped a step. One that no step has touched yet is given back as it came, byte for byte. */
async function kept(x, s) {
  let o = x; if (!x.blob) { let b; try { b = x.wasLocked && x.file ? await x.file.arrayBuffer() : (await awake(x)).bytes; } catch (e) { throw e instanceof UserError ? e : new UserError(`“${x.name}” could not be read again. If it was moved or changed, remove it here and add it once more.`); } o = { name: x.name, named: x.named, keep: x, blob: new Blob([b], { type: "application/pdf" }) }; }
  o = { ...o, miss: (x.miss || 0) + 1 }; // miss: how many steps it has skipped, as long as none was done
  return s.id !== "protect-pdf" ? o : { ...o, bare: !o.keep?.wasLocked, note: [o.note, o.keep?.wasLocked ? "still has the lock it came with" : "not locked"].filter(Boolean).join(" · ") };
}

/** Sends files through steps. A step with nothing to do in a file, see idle() in core.js, passes it on as it is and says so: [{id, d, val, name, only}]. c: {from: steps before these, nth, of: which file it is, say(i, share, words), notes, gate(): waits while paused, taken(i): what other files got from step i, made(i, outs, skips: [{x, name, why}], files before the step), who: a Map that remembers which files each one came from}.
    c.safe is what stands so far when a step fails: {outs, n, name}. Gives the files at the end. What a step made besides PDFs waits for the end. */
export async function through(cur, steps, c) {
  if (!steps.length) return cur; const side = [];
  for (const [i, s] of steps.entries()) {
    await c.gate?.(); c.say?.(i, 0, ""); const join = JOINS.test(s.id), most = join ? 1 : cur.length, spot = cur.map(() => []), skips = [], who = c.who, open = new Map(); let outs = [];
    const skip = async (x, why) => { const o = await kept(x, s); who?.set(o, who.get(x)); spot[cur.indexOf(x)] = [o]; skips.push({ x, name: x.name, as: s.only.if === "name" && x.blob && !x.keep ? x.name : "", why: s.id === "protect-pdf" && o.keep?.wasLocked ? why + ", and it still has the lock it came with" : why }); }, fit = async (x) => { const { why, f } = await fits(s, x, c.from + i, (t) => c.say?.(i, 0, t)); if (f && !why) open.set(x, f); return why; };
    for (let g = 0; g < most; g++) {
      let use = join ? cur : [cur[g]]; if (s.only) { const no = []; for (const x of use) { const why = await fit(x); if (why) { await skip(x, why); no.push(x); } } use = use.filter((x) => !no.includes(x)); if (s.id === "merge" && use.length === 1 && no.length) { await skip(use[0], "no other file fits the condition"); use = []; } outs = spot.flat(); if (!use.length) continue; }
      const fs = []; for (const x of use) fs.push(open.get(x) || (await ready(x))); open.clear(); let r;
      try { r = await s.d.run({ files: fs, file: fs[0], nth: c.nth, of: c.of, taken: [...(c.taken?.(i) || []), ...outs], opts: s.val, progress: (p, t) => c.say?.(i, (g + (p || 0)) / most, t || "") }); } catch (e) { if (e?.idle) r = { outs: [use[0].blob ? { ...use[0] } : { name: fs[0].name, named: fs[0].named, blob: new Blob([fs[0].bytes], { type: "application/pdf" }) }], note: `${e.message} The file goes on as it is.` }; else throw e instanceof UserError ? Object.assign(new UserError(`${s.name}: ${e.message}`), { kind: e.kind, step: c.from + i, choice: !e.kind && s.d.opts?.length > 0 && !/did(?: not|n’t|n't) (?:load|start)|connection/i.test(e.message), plain: e.message }) : e; }
      if (r.note) c.notes?.push(`${s.name}: ${r.note}`); const l = r.outs || r;
      // A name that was made from the paper stays through the steps after it.
      if (fs.length === 1 && fs[0].named && new Set(l.map((o) => ending(o.name))).size === l.length) for (const o of l) if (!o.named) { o.name = fs[0].named + ending(o.name); o.named = fs[0].named; }
      if (who) { const by = [...new Set(use.flatMap((x) => who.get(x) || []))]; l.forEach((o, k) => who.set(o, join && l.length === use.length ? who.get(use[k]) : by)); }
      if (join && s.only && l.length === use.length) l.forEach((o, k) => (spot[cur.indexOf(use[k])] = [o])); else spot[cur.indexOf(use[0])] = l; outs = spot.flat();
    }
    await c.made?.(i, outs, skips, cur); if (i === steps.length - 1) return [...outs, ...side];
    cur = outs.filter(PDF); side.push(...outs.filter((o) => !PDF(o))); c.safe = { outs: [...cur, ...side], n: c.from + i + 1, name: s.name };
    if (!cur.length) throw new UserError(`${s.name} left nothing to work on.`);
  }
}

/* ---------- The step that names a file by what is in it ---------- */
const letters = (s) => (s.match(/\p{L}/gu) || []).length;
export const naming = {
  each: true, opts: [
    { id: "start", label: "The name starts with", type: "select", options: [["date", "The date in the paper"], ["num", "A number: 01, 02, 03"], ["none", "Nothing"]] },
    { id: "main", label: "The name goes on with", type: "select", options: [["line", "The first line of the paper"], ["old", "The old name"], ["words", "Words you type"]] },
    { id: "words", label: "Your words", type: "text", placeholder: "Invoice", show: (o) => o.main === "words" },
    { id: "form", label: "The date looks like", type: "select", options: [["words", "31 Mar 2026"], ["iso", "2026-03-31, sorts by date"]], show: (o) => o.start === "date" },
    { id: "order", label: "Dates such as 03/04/2026", type: "select", options: [["", "Leave out when not clear"], ["dmy", "Day first"], ["mdy", "Month first"]], show: (o) => o.start === "date" },
  ],
  async run({ file, opts: o, nth = 1, of = 1, taken = [] }) {
    const [{ namesOf, lineText }, { dayOf, secret }] = await Promise.all([import("./rename.js"), import("./spot.js")]), notes = []; let its = [];
    if (o.start === "date" || o.main === "line") { const d = await openJs(file.bytes); try { its = (await items(await d.getPage(1))).items; } finally { await d.loadingTask.destroy(); } }
    const text = its.length ? rows(its).map(lineText) : [], blocks = [], doc = { name: file.name, path: "", date: Date.now(), hand: null, got: {} };
    if (!text.length && (o.start === "date" || o.main === "line")) notes.push("No text was found in it. If it is a scan, put “OCR PDF” before this step");
    else if (o.start === "date") { const r = dayOf(its, o.order); if (r.date) { doc.got.d = { s: "", date: r.date, why: [] }; blocks.push({ type: "spot", id: "d", form: o.form }); } else notes.push(r.unclear ? `The date ${r.unclear} can be read in two ways, so it is left out` : "No date was found on the first page"); }
    if (o.start === "num") blocks.push({ type: "words", text: String(nth).padStart(Math.max(2, String(of).length), "0") });
    if (o.main === "line") { // not a page number, and no number that belongs to a person
      const l = text.find((s) => letters(s) > 1 && !secret(s) && !/^(page|seite|página|pagina|पृष्ठ|صفحة)\s*\p{N}/iu.test(s)); if (l) { const g = [...l], t = g.slice(0, 70).join(""); doc.line = { s: g.length > 70 ? t.replace(/\s+\S*$/, "") || t : l }; blocks.push({ type: "line" }); } else if (text.length) notes.push("No first line was found");
    }
    if (o.main === "words" && o.words.trim()) blocks.push({ type: "words", text: o.words.trim() });
    if (o.main === "old" || !blocks.some((b) => b.type !== "spot")) blocks.push({ type: "old", how: "all" });
    const [r] = namesOf([doc], { blocks, sep: " ", short: true }), low = (s) => s.normalize("NFC").toLowerCase(), used = new Set(taken.map((x) => low(x.name))); notes.push(...r.notes.filter((x) => x[1] == null).map((x) => x[0]));
    let named = r.stem, n = 2; while (used.has(low(named + ".pdf"))) named = `${r.stem} (${n++})`; if (n > 2) notes.push(`Another file has this name, so “(${n - 1})” was added`);
    return { outs: [{ name: named + ".pdf", named, blob: new Blob([file.bytes], { type: "application/pdf" }) }], note: notes.length ? [...new Set(notes)].join(". ") + "." : "" };
  },
};

/* ---------- The list of files ---------- */
/** How each file stands. o: {list: the <ol>, remove(file), save(outs, button), change(error, file)}. A lane: {f, st: wait | work | done | fail, say, outs, why, safe, note, notes: the same one by one, skips and late: the steps it skipped, alone and after the files were put together, apart: it was not put together} */
export function board(o) {
  const lanes = new Map(), sum = el("p.ys-sum", { role: "status", hidden: true }); let files = [], joins = false, was = "";
  const laneOf = (f) => { let l = lanes.get(f); if (!l) lanes.set(f, (l = { f, st: "wait" })); return l; };
  const what = (l) => (l.outs.length === 1 ? `${l.outs[0].name}, ${size(l.outs[0].blob.size)}` : `${plural(l.outs.length, "file")}, ${size(l.outs.reduce((a, x) => a + x.blob.size, 0))}`), made = (l) => !!l.outs?.length && l.outs.every((x) => x.blob);
  const words = (l) => l.st === "work" ? l.say || "Working" : l.st === "done" ? [(joins ? (api.tail === "done" ? (l.apart ? "Done by itself" : "Put together") : "Ready to be put together") : (l.outs.every((x) => x.keep) ? "Unchanged: " : "Done: ") + what(l)), ...left(l).map((t) => t + "."), ...own(l)].map((t, i, a) => (i || a.length < 2 ? t : t + ".")).join("\n") : l.st === "fail" ? "Failed. " + l.why : api.on ? "Waiting" : l.held ? "Not done yet" : l.f.pages ? plural(l.f.pages, "page") : "Turned into PDF first";
  const left = (l) => [...(l.skips || []), ...((api.tail === "done" && l.late) || [])].filter((t) => !open(l).includes(t)), open = (l) => [l.bare, api.tail === "done" && l.bareLate].filter(Boolean); // open: the words about a lock that was not put on
  const less = (s) => s.replace(/: \d[\d,]* (\p{L}+?)s? (?=\p{L})/u, ": $1s "), own = (l) => (l.notes || []).filter((s) => !api.same.has(less(s)));
  function row(l) {
    const li = el("li"), say = el("i"), warn = el("i.ys-open", { hidden: true }), acts = el("span.ys-acts"), x = el("button.ib", { type: "button", "aria-label": "Remove " + l.f.name, onclick: () => o.remove(l.f) }, "×"); li.append(el("span", {}, el("b", { dir: "auto" }, l.f.name), say, warn), acts, x); let st = "";
    l.paint = () => {
      const t = words(l); if (say.textContent !== t) say.textContent = t; const no = l.st === "done" && open(l).length ? `Not locked. ${open(l).join(".\n")}.` : ""; if (warn.textContent !== no) { warn.textContent = no; warn.hidden = !no; } x.disabled = l.st === "work" || (api.on && l.st !== "wait"); if (st === l.st) return; st = l.st; li.className = "ys-" + l.st; say.className = l.st === "fail" ? "bad" : "";
      const get = l.st === "done" && made(l) ? [joins ? "Download this part" : "Download", l.outs] : l.st === "fail" && l.safe?.outs.length ? [`Download up to step ${l.safe.n}`, l.safe.outs] : null;
      acts.replaceChildren(...(l.st === "fail" && l.e?.choice ? [el("button.btn.ghost.small", { type: "button", "aria-label": `Change this step, for ${l.f.name}`, onclick: () => o.change(l.e, l.f) }, "Change this step")] : []), ...(get ? [el("button.btn.ghost.small", { type: "button", "aria-label": `${get[0]}: ${l.f.name}`, onclick: (e) => o.save(get[1], e.currentTarget) }, get[0])] : []));
    }; l.paint(); return li;
  }
  const count = (st) => files.filter((f) => laneOf(f).st === st).length;
  const api = {
    sum, once: el("p.small.ys-once", { hidden: true }), same: new Set(), on: false, tail: "", sig: null, laneOf, count, words, get lanes() { return files.map(laneOf); }, get skipped() { return files.map(laneOf).filter((l) => l.st === "done" && (l.skips?.length || (api.tail === "done" && l.late?.length))).length; },
    /** Nothing is left to do with these files and steps. */
    get whole() { return files.length > 0 && count("done") === files.length && (!joins || api.tail === "done"); }, get begun() { return files.some((f) => laneOf(f).st !== "wait" || laneOf(f).held); },
    set(l, join) { files = l; joins = join; for (const f of [...lanes.keys()]) if (!l.includes(f)) lanes.delete(f); o.list.classList.toggle("ys-long", l.length > 8); o.list.replaceChildren(...api.lanes.map(row)); api.tell(); },
    clear() { lanes.clear(); api.tail = ""; api.sig = api.bad = null; },
    paint(l) { l.paint?.(); api.tell(); },
    /** Notes that every finished file has are said once, below the count. Where only the first number in one differs, it is said without it. */
    share() {
      const l = files.map(laneOf).filter((x) => x.st === "done"), [first = [], ...rest] = l.map((x) => x.notes || []), t = rest.length ? first.filter((s) => rest.every((n) => n.some((x) => less(x) === less(s)))) : [], k = t.map(less), say = t.map((s) => (rest.every((n) => n.includes(s)) ? s : less(s))).join(" "), text = say && `${l.length === files.length ? "All files" : "All finished files"}: ${say}`; if (text === api.once.textContent) return;
      api.same = new Set(k); api.once.hidden = !say; api.once.textContent = text; for (const x of l) x.paint?.();
    },
    tell() { api.share(); const n = files.length, d = count("done"), b = count("fail"), t = n > 1 && (api.on || api.begun) ? [`${d} of ${n} ${joins ? "ready" : "done"}`, b && `${b} failed`, api.skipped && `${api.skipped} skipped a step`, n - d - b && `${n - d - b} to go`].filter(Boolean).join(", ") : ""; if (t !== was) sum.textContent = was = t; sum.hidden = !t; },
  };
  return api;
}

/* ---------- Try it on one file ---------- */
/** Three pages of our own, one of them empty. */
async function sample() {
  const { PDFDocument, StandardFonts, rgb } = await L.lib(), d = await PDFDocument.create({ updateMetadata: false }), f = await d.embedFont(StandardFonts.Helvetica), b = await d.embedFont(StandardFonts.HelveticaBold), ink = rgb(0.1, 0.12, 0.2), page = (l) => { const p = d.addPage([595, 842]); let y = 770; for (const [t, s, x] of l) { p.drawText(t, { x: 60, y, size: s, font: x ? b : f, color: ink }); y -= s * 2; } return p; };
  const p = page([["Sample bill", 26, 1], ["Date: 12 March 2026", 13], ["To: Green Street Library", 13], ["Paper, 5 packs    40.00", 13], ["Pens, 20 pieces    18.00", 13], ["Total    58.00", 15, 1]]); p.drawRectangle({ x: 60, y: 420, width: 475, height: 70, color: rgb(1, 0.8, 0.2) }); p.drawText("A sample page, made on your device.", { x: 76, y: 450, size: 13, font: f, color: ink });
  d.addPage([595, 842]); page([["Notes", 20, 1], ["The page before this one is empty.", 13], ["Thank you for your order.", 13]]);
  return intake(new File([await savePdf(d)], "Sample.pdf", { type: "application/pdf" }));
}
/** A small picture of the first page, and how many pages there are. */
async function look(o) {
  if (o.blob.type.startsWith("image/") && o.blob.type !== "image/tiff") { const u = URL.createObjectURL(o.blob); return { pic: el("img", { src: u, alt: "", onload: () => URL.revokeObjectURL(u) }) }; }
  if (!PDF(o)) return {}; const t = await openBlob(o.blob);
  try { const d = await Promise.race([t.promise, new Promise((_, no) => { t.onPassword = () => no(new DOMException("", "PasswordException")); })]), c = await render(await d.getPage(1), { width: 260 }); return { pic: el("img", { src: c.toDataURL("image/jpeg", 0.8), alt: "" }), n: d.numPages }; } catch (e) { return { lock: e?.name === "PasswordException" }; } finally { t.destroy().catch(() => {}); }
}
/** The part of the page with the try. o: {files(), steps(): as for through() or a reason why not, toPdf(f, say), on(busy), change(error, file)}. Gives {box, draw()}. */
export function trial(o) {
  const pick = el("select", { "aria-label": "File to try" }), m = meter({ stop: true }), list = el("ol.files.ys-try", { "aria-label": "What each step made" }), end = el("p.small", { role: "status" }), b = el("button.btn.ghost", { type: "button", onclick: run }, "Try the steps");
  const box = el("section.step", { hidden: true }, el("h2", {}, "Try it on one file"), el("p.small", {}, "See what each step makes before all files run. Your files stay as they are."), el("p.acts.ys-pick", {}, pick, b), m.box, list, end); let files = [], sig = "", trying = false, late = null; // late: what changed while a try runs, drawn after it
  const wipe = () => { list.replaceChildren(); end.textContent = ""; }; pick.onchange = wipe;
  async function show(name, outs, before) {
    const l = outs.filter(PDF), o = l[0] || outs[0], s = await look(o), all = outs.reduce((a, x) => a + x.blob.size, 0), many = outs.length > 1;
    list.append(el("li", {}, el("div.ys-pic", {}, s.pic || el("span", { "aria-hidden": "true" }, s.lock ? "Locked" : ending(o.name).slice(1).toUpperCase())), el("span", {}, el("b", {}, name), el("i", {}, [many ? `${plural(outs.length, "file")}, the first is ${o.name}` : o.name, s.n && plural(s.n, "page"), s.lock && "opens with your password", before && before !== all ? `${size(before)} → ${size(all)}` : size(all)].filter(Boolean).join(" · "))))); return all;
  }
  async function run() {
    const steps = o.steps(); wipe(); if (typeof steps === "string") return m.fail(new UserError(steps), false); if (!steps) return;
    const f = files[+pick.value]; trying = true; o.on(true); b.disabled = pick.disabled = true; let was = 0, at = 0; const notes = [], total = steps.length + 1;
    try {
      m.set(0.02, "Working…"); const file = f ? await awake(f) : await sample(); let cur = [file];
      if (!file.pdf) { const r = await o.toPdf(file, (t) => m.set(0.05, t)); if (r.note) notes.push(r.note); cur = r.outs || r; }
      was = await show(file.pdf ? "Before the steps" : "As a PDF, before the steps", file.pdf ? [{ name: file.name, blob: new Blob([file.bytes], { type: "application/pdf" }) }] : cur);
      await through(cur, steps, { from: 0, nth: 1, of: 1, notes, say: (i, p, t) => { at = i; m.set((i + 1 + p) / total, `Step ${i + 1}, ${steps[i].name}: ${t}`.replace(/: $/, "")); }, async made(i, outs, skips, cur) {
        const t = `${i + 1}. ${steps[i].name}`, no = skips.length && skipped("This step was", skips, cur.length), bare = outs.some((o) => o.bare); if (skips.length < cur.length) was = await show(t, outs, was); else list.append(el("li", {}, el("div.ys-pic", {}, el("span", { "aria-hidden": "true" }, "Skipped")), el("span", {}, el("b", {}, t))));
        if (no) list.lastChild.lastChild.append(el("i" + (bare ? ".ys-open" : ""), {}, `${bare ? "Not locked. " : ""}${no}.`));
      } });
      m.done(); end.textContent = [files.length > 1 || (files.length && !f) ? "That worked. Nothing was saved, and your files have not run yet." : "That worked. Nothing was saved.", steps.some((s) => s.id === "merge") && "With one file there is nothing to put together, so that step changes nothing here.", ...new Set(notes)].filter(Boolean).join(" ");
    } catch (e) { const off = m.stopping || e?.name === "Stopped"; if (!off) list.append(el("li", {}, el("div.ys-pic", {}, el("span", { "aria-hidden": "true" }, "×")), el("span", {}, el("b", {}, `${at + 1}. ${steps[at].name}`), el("i.bad", {}, errorText(e)), e.choice && el("button.btn.ghost.small", { type: "button", onclick: () => o.change(e, f) }, "Change this step")))); off ? m.fail(e, false) : m.fail(new UserError("The try ended at the step below."), false); }
    b.disabled = pick.disabled = trying = false; o.on(false); if (late) draw(...late);
  }
  function draw(show2, now) {
    if (trying) return void (late = [show2, now]); late = null; const l = o.files(); box.hidden = !show2; if (l.length !== files.length || l.some((f, i) => f !== files[i])) { const was = files[+pick.value], k = l.indexOf(was); files = [...l]; pick.replaceChildren(...files.map((f, i) => el("option", { value: String(i) }, f.name)), el("option", { value: "-1" }, "A sample page")); const kept = !was && list.childElementCount; pick.value = k >= 0 ? String(k) : files.length && !kept ? "0" : "-1"; if (k < 0 && !kept) wipe(); } else if (!pick.options.length) pick.append(el("option", { value: "-1" }, "A sample page"));
    if (now !== sig) { sig = now; if (!b.disabled) { wipe(); m.box.hidden = true; } }
  }
  return { box, busy(on) { b.disabled = on; }, draw };
}
