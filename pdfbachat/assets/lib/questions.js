// Question paper: type or paste questions, or fill them in one by one. The paper beside them is drawn as you type. The typed text is what is kept; the cards are another way to change it.
// Reading, counting, layout and PDF: questions-paper.js.
import { $, el, out, uid, loadImage, canvasOf, toBlob, isRtl, UserError, download, plural } from "./core.js";
import { fields, field, meter, results, busy, toast, dialog, trackLate, asWords } from "./ui.js";
import { button, choice, BASE } from "./kit.js";
import { paperHere } from "./office-letters.js";
import { parse, write, count, mix, pointing, layout, answers, paint, makePdf, missing, start, fmt, typedSigns, sign, PAPER, SIGNS, WORDS } from "./questions-paper.js";

const KEY = "pb-questions", BUB = "pb-bubble", ABC = [..."ABCD"], { min, max, round } = Math, tidy = (s) => String(s ?? "").normalize("NFC").replace(/\s+/g, " ").trim();
const EXAMPLE = `Section A: Choose the right answer (3 x 1 = 3)
1. Which planet is closest to the sun?
a) Venus
*b) Mercury
c) Mars
d) Earth
2. 3^2 + 4^2 =
a) 7   *b) 25   c) 49   d) 14
3. Which of these is a metal?
a) Sulphur  *b) Iron  c) Carbon  d) None of these

Section B
Answer any 2 of 3.
4. Why do we see the moon change its shape? (4)
Answer: The sun lights one half of it, and we see more or less of that half.
5. Write 1/2 and 3/4 as decimal numbers. (4)
6. Name four rivers of Asia. (4)

Section C
> A train leaves at 9:15 and arrives at 11:45.
> It travels 180 km.
7. Answer these:
(i) How long is the journey? (2)
(ii) What is the average speed? (3)
[4 lines]
Or
Draw the journey as a graph. (5)`;
const fresh = () => ({ v: 1, keep: true, text: "", school: "", test: "", subject: "", cls: "", date: "", time: "", want: null, name: true, roll: true, note: "", paper: paperHere(), z: "11", fam: "sans", way: "auto", signs: "auto", own: "", look: "(", space: "none", lines: 4, restart: false, math: true, sets: "1", mq: true, mc: true, seed: 1 + Math.floor(Math.random() * 1e6), words: {}, pics: {} });
/** Kept or opened drafts are read with care: only what has the right kind is taken. */
function clean(v) {
  const d = fresh(); if (!v || typeof v !== "object") return d; for (const k in d) if (!/^(words|pics|want|v)$/.test(k) && typeof v[k] === typeof d[k]) d[k] = typeof v[k] === "string" ? v[k].slice(0, k === "text" ? 4e5 : 4000) : v[k]; const one = (k, l) => { if (!l.includes(d[k])) d[k] = fresh()[k]; };
  one("paper", ["a4", "letter"]); one("z", ["10", "11", "12", "13", "14", "16"]); one("fam", ["sans", "serif"]); one("way", ["auto", "ltr", "rtl"]); one("signs", ["auto", "A", "a", "1", "H", "own"]); one("look", ["(", "[", "word"]); one("space", ["none", "lines", "box"]); one("sets", ["1", "2", "3", "4"]); d.lines = min(40, max(1, round(d.lines) || 4)); if (Number.isFinite(v.want) && v.want > 0) d.want = v.want;
  if (v.words && typeof v.words === "object") for (const k of [...Object.keys(WORDS), "section", "dateText"]) if (typeof v.words[k] === "string") d.words[k] = v.words[k].slice(0, 80); if (v.pics && typeof v.pics === "object") for (const [k, p] of Object.entries(v.pics)) if (/^\d+$/.test(k) && /^data:image\/(png|jpeg);base64,[A-Za-z0-9+/=]+$/.test(p?.d) && p.w > 0 && p.h > 0) d.pics[k] = { d: p.d, w: p.w, h: p.h }; return d;
}
const kept = () => { try { const v = JSON.parse(localStorage.getItem(KEY)); return clean(v?.off ? { keep: false } : v); } catch { return fresh(); } };
const safe = (s) => tidy(s).replace(/[\\/:*?"<>|\u0000-\u001f]/g, " ").replace(/\s+/g, " ").replace(/^[. ]+|[. ]+$/g, "").slice(0, 90).trim();
const phone = () => matchMedia("(max-width:760px)").matches;

async function mount(root) {
  await start(); let d = kept(), items = [], c = null, S = null, view = "p", page = 0, on = null, how = phone() ? "cards" : "text", timer, saver, raf, open = -1, back = null, gone = false, sheets = [], working = false; const pics = new Map(), m = meter(), res = el("div.plate.out", { hidden: true });
  const small = (t, fn, at) => button(t, fn, ".ghost.small", at), put = (n, t) => { n.hidden = !t; if (n.textContent !== (t || "")) n.textContent = t || ""; };

  /* ---------- 1. The questions ---------- */
  const box = el("textarea", { id: "qp-text", rows: "18", dir: "auto", spellcheck: true, autocomplete: "off", placeholder: "Type or paste your questions here.", oninput: () => { d.text = box.value; touch(); }, onkeyup: where, onclick: where, onfocus: where });
  const cards = el("div.qp-cards", { hidden: true }), typing = el("div", {}, el("label.qp-lab", { for: "qp-text" }, "Your questions"), box, el("details.plus", {}, el("summary", {}, "How to type it"), el("ul.small.qp-how", {}, ["Begin each question on a new line with a number. The numbers are counted again for you.", "Choices begin with a), b), c) or a dash. Put a star before the right one: *b) Rome. The star is not printed for the pupils.", "Marks stand in brackets at the end: (5). To keep such a number as part of the question, put a full stop after it.", "A line such as Section A, or one in capital letters, is a heading. A # before a line makes any line a heading.", "Under a heading you can write “Answer any 4 of 6” or “5 x 2 = 10”.", "The word Or on a line of its own joins two questions, and only one of them counts.", "A line that begins with > is a text to read, above the next question.", "“Answer: …” is kept for the teacher's pages.", "[4 lines] or [box 4] under a question leaves space to write.", "x^2 is printed with a raised 2, H_2 with a lowered one."].map((t) => el("li", {}, t)))));
  const tabs = choice("How to fill in the questions", [["text", "Type it all"], ["cards", "One by one"]], how, (v) => turn(v));
  const pick = el("input", { type: "file", accept: "image/*", hidden: true, onchange: async () => { const f = pick.files[0]; pick.value = ""; if (f) await addPic(f); } }), file = el("input", { type: "file", accept: ".json,.txt,.docx", hidden: true, onchange: () => { const f = file.files[0]; file.value = ""; if (f) take([f]); } });
  let forCard = null; const picB = small("Add a picture", () => { forCard = null; pick.click(); });
  const says = el("ul.qp-says", { hidden: true, role: "status", "aria-label": "Worth a look" }), bad = el("p.bad", { hidden: true, role: "alert" });
  const tools = el("p.acts", {}, small("Show me an example", example), picB, small("Open a file", () => file.click(), { title: "Word, text or a saved draft" }), pick, file);

  /* ---------- 2. The top, 3. the look ---------- */
  const T = (id, label, ph, hint) => ({ id, label, hint, type: "text", def: d[id], placeholder: ph }), set = (v, id) => { let x = v[id]; if (id === "lines") x = x || 1; d[id] = x; touch(); };
  let top, look, words; const topBox = el("div"), lookBox = el("div"), wordBox = el("div"), own = el("p.bad", { hidden: true, role: "alert" });
  function forms() {
    top = fields([T("school", "School or class name"), T("test", "Name of the test", "Unit test 2"), T("subject", "Subject", "Maths"), T("cls", "Class", "7"), { id: "date", label: "Date", type: "date", def: d.date }, T("time", "Time allowed", "1 hour"), { id: "want", label: "Marks you want in all", hint: "Only to compare. The sum on the paper is counted.", type: "number", min: 0, step: "0.5", def: d.want ?? "" }, { id: "name", label: "Line for the name", type: "check", def: d.name }, { id: "roll", label: "Line for the roll number", type: "check", def: d.roll }, { id: "note", label: "Instructions", type: "area", rows: 3, def: d.note, placeholder: "All questions are to be answered.\nWrite clearly." }], set);
    look = fields([{ id: "sets", label: "Sets", hint: "The same questions in another order, for neighbours", type: "select", def: d.sets, options: [["1", "One paper"], ["2", "Set A and Set B"], ["3", "Set A, B and C"], ["4", "Set A, B, C and D"]] }, { id: "mq", label: "Mix the questions within a section", type: "check", def: d.mq, show: (o) => o.sets !== "1" }, { id: "mc", label: "Mix the choices", hint: "“All of the above” stays last.", type: "check", def: d.mc, show: (o) => o.sets !== "1" },
      { id: "space", label: "Space to answer", hint: "For questions without choices", type: "select", def: d.space, options: [["none", "None"], ["lines", "Lines"], ["box", "An empty box"]] }, { id: "lines", label: "How many lines high", type: "number", min: 1, max: 40, step: "1", def: d.lines, show: (o) => o.space !== "none" },
      { id: "signs", label: "Letters of the choices", type: "select", def: d.signs, options: [["auto", "As I typed them"], ["A", "A B C D"], ["a", "a b c d"], ["1", "1 2 3 4"], ["H", "क ख ग घ"], ["own", "My own"]] }, { ...T("own", "Your letters", "أ ب ج د", "With a space between them"), show: (o) => o.signs === "own" }, { id: "look", label: "Marks look like", type: "select", def: d.look, options: [["(", "(5)"], ["[", "[5]"], ["word", "5 marks"]] },
      { id: "paper", label: "Paper", type: "select", def: d.paper, options: [["a4", "A4"], ["letter", "Letter"]] }, { id: "z", label: "Size of the letters", type: "select", def: d.z, options: ["10", "11", "12", "13", "14", "16"].map((v) => [v, v + " pt"]) }, { id: "fam", label: "Kind of letters", type: "select", def: d.fam, options: [["sans", "Plain"], ["serif", "Like a book"]] }, { id: "way", label: "The paper reads", type: "select", def: d.way, options: [["auto", "As the questions do"], ["ltr", "From the left"], ["rtl", "From the right"]] }, { id: "restart", label: "Each section begins at 1", type: "check", def: d.restart }, { id: "math", label: "Print x^2 and 1/2 as powers and fractions", type: "check", def: d.math }], set);
    words = fields([...Object.entries({ ...WORDS, section: "Section" }).map(([k, v]) => ({ id: k, label: v, type: "text", def: d.words[k] || "", placeholder: v })), { id: "dateText", label: "The date as it is printed", type: "text", def: d.words.dateText || "", placeholder: dateSays() }], (v, id) => { const t = tidy(v[id]); if (t) d.words[id] = t; else delete d.words[id]; touch(); });
    for (const [n, f] of [[topBox, top], [lookBox, look], [wordBox, words]]) { n.replaceChildren(f.box); f.box.querySelectorAll("input[type=text],textarea").forEach((i) => { i.dir = "auto"; i.maxLength = i.tagName === "TEXTAREA" ? 3000 : 120; }); f.box.querySelectorAll("input[type=number]").forEach((i) => (i.inputMode = "decimal")); }
    lookBox.querySelector(".fld:nth-child(3)")?.after(again); keepT.checked = d.keep;
  }
  const again = small("Mix again", () => { d.seed++; touch(); toast("Mixed again."); });
  function dateSays() { if (!d.date) return ""; const [y, a, b] = d.date.split("-").map(Number); return new Date(y, a - 1, b).toLocaleDateString(undefined, { day: "numeric", month: "long", year: "numeric" }); }

  /* ---------- The draft ---------- */
  const keepT = el("input", { type: "checkbox", id: "qp-keep", onchange: () => { d.keep = keepT.checked; keep(); } }), keepSay = el("p.bad", { hidden: true, role: "status" });
  const keepBox = el("div.qp-keep", {}, el("div.fld.ck", {}, el("label", { for: "qp-keep" }, "Keep this paper in this browser", el("small", {}, "Pupils who use this browser can see it.")), keepT), keepSay, el("p.acts", {}, small("Save the draft as a file", saveDraft), small("Clear", wipe)));
  const used = () => new Set(items.flatMap((x) => x.pics || []).map((p) => String(p.id))), slim = () => { const u = used(); return { ...d, pics: Object.fromEntries(Object.entries(d.pics).filter(([k]) => u.has(k))) }; };
  function keep() { clearTimeout(saver); saver = 0; if (gone) return; try { localStorage.setItem(KEY, JSON.stringify(d.keep ? slim() : { off: 1 })); put(keepSay); } catch { try { localStorage.setItem(KEY, JSON.stringify({ ...d, pics: {} })); put(keepSay, "The pictures are too large to be kept here. The words are kept. Save the draft as a file to keep all of it."); } catch { put(keepSay, "This browser can not keep the paper. Save the draft as a file."); } } }
  addEventListener("pagehide", () => { if (saver) keep(); });
  function saveDraft() { const o = out(`${baseName()} - draft with answers.json`, JSON.stringify({ kind: "question paper", ...slim() })); download(o.blob, o.name); toast("Saved. Open it here again with “Open a file”."); }
  async function wipe() { if (!(await dialog("Clear this paper?", el("p", {}, "The questions, pictures and choices are removed from this browser. Files you saved stay where they are."), [{ label: "Clear it", value: () => true }, { label: "Keep it", ghost: true, value: () => null }]))) return; try { localStorage.removeItem(KEY); } catch { /* blocked */ } load(fresh()); clearTimeout(saver); saver = 0; }
  function load(v) { d = v; box.value = d.text; pics.clear(); open = -1; back = null; view = "p"; page = 0; on = null; forms(); read(); if (how === "cards") deal(); touch(); getPics(); }
  async function getPics() { for (const [k, p] of Object.entries(d.pics)) if (!pics.has(+k)) try { pics.set(+k, await loadImage(p.d)); } catch { delete d.pics[k]; } show(); }
  async function example() { await dialog("An example", el("div", {}, el("p.small", {}, "Your own questions stay as they are. The stars and the line “Answer” go to the teacher's pages only."), el("pre.qp-ex", { tabindex: "0" }, EXAMPLE)), [{ label: "Close" }, { label: "Copy it", ghost: true, value: async () => { try { await navigator.clipboard.writeText(EXAMPLE); toast("Copied. Paste it into the box to try it."); } catch { toast("This browser did not let it be copied. Select the text and copy it."); } } }]); }

  /** A Word or text file, or a saved draft. */
  async function take(fs) {
    const f = fs[0]; if (!f) return; put(bad); try {
      const b = new Uint8Array(await f.arrayBuffer()); let v = null, t = ""; if (/\.json$/i.test(f.name)) { try { v = JSON.parse(new TextDecoder().decode(b)); } catch { /* told below */ } if (v?.kind !== "question paper") throw new UserError(`“${f.name}” is not a draft that was saved on this page.`); }
      else if (/\.docx$/i.test(f.name)) { const w = await (await import("./office-in.js")).docx(b); t = w.sections.map((s) => fromHtml(s.html)).join("\n"); w.free?.(); } else if (/\.txt$/i.test(f.name) || /^text\//.test(f.type)) t = (await import("./office-in.js")).decode(b); else throw new UserError(`“${f.name}” can not be opened here. Take a Word file, a text file or a saved draft.`);
      if (!v && !t.trim()) throw new UserError(`No text was found in “${f.name}”.`); if (d.text.trim() && !(await dialog("Take the place of your questions?", el("p", {}, `The questions in “${f.name}” would take the place of those on this page.`), [{ label: "Open it", value: () => true }, { label: "Stay here", ghost: true, value: () => null }]))) return;
      const was = d; load(v ? clean({ ...v, keep: d.keep }) : { ...d, text: t.replace(/\n{3,}/g, "\n\n").trim() }); toast(`${plural(c.n, "question")} read from “${f.name}”.`, { label: "Undo", run: () => load(was) });
    } catch (e) { console.warn(e); put(bad, e instanceof UserError ? e.message : `“${f.name}” could not be read.`); }
  }
  function fromHtml(h) { const n = new DOMParser().parseFromString(h, "text/html").body, L = []; for (const b of n.querySelectorAll("br")) b.replaceWith("\n"); for (const p of n.querySelectorAll("p,h1,h2,h3,h4,h5,h6,li,td,th,div")) if (!p.querySelector("p,h1,h2,h3,h4,h5,h6,li,td,th,div")) L.push(p.textContent.replace(/\u00a0/g, " ").trim()); return L.length ? L.join("\n") : n.textContent; }

  /* ---------- Pictures ---------- */
  async function addPic(f) {
    try {
      const im = await loadImage(f), w0 = im.naturalWidth, h0 = im.naturalHeight, k = min(1, 1400 / max(w0, h0)), cv = canvasOf(im, w0 * k, h0 * k, "#fff"), png = await toBlob(cv, "image/png"), jpg = await toBlob(cv, "image/jpeg", 0.85), b = png.size < jpg.size ? png : jpg, url = await new Promise((r, j) => { const q = new FileReader(); q.onload = () => r(q.result); q.onerror = j; q.readAsDataURL(b); });
      const id = max(0, ...Object.keys(d.pics).map(Number)) + 1; if (id > 999) throw new UserError("There are too many pictures."); d.pics[id] = { d: url, w: cv.width, h: cv.height }; pics.set(id, await loadImage(url));
      if (how === "cards" && forCard) { forCard.pics.push({ id, size: "" }); store(); deal(); } else { const l = box.value.split("\n"), at = box.value.slice(0, box.selectionStart).split("\n").length - 1, q = items.filter((x) => x.type === "q" || x.type === "read"), x = q.find((x) => at >= x.s && at <= x.e) || q.filter((x) => x.s <= at).at(-1) || q[0]; if (!x) throw new UserError("Type a question first, then add its picture."); l.splice(x.e + 1, 0, `[picture ${id}]`); box.value = d.text = l.join("\n"); touch(); toast("The picture stands under its question."); } put(bad);
    } catch (e) { put(bad, e instanceof UserError ? e.message : "This picture could not be read."); }
  }

  /* ---------- One by one ---------- */
  const W = () => ({ marks: d.words.marks, or: d.words.or, section: d.words.section });
  function read() { items = parse(d.text, W()); c = count(items, { restart: d.restart, words: d.words, want: d.want }); }
  function store() { d.text = write(items, W()); box.value = d.text; touch(); }
  function turn(v) { how = v; typing.hidden = v !== "text"; cards.hidden = v !== "cards"; picB.hidden = v !== "text"; if (v === "cards") { read(); store(); read(); if (!items.length) { items.push(blank()); open = 0; recount(); } deal(); } else on = null; show(); }
  const blank = () => { const p = items.filter((x) => x.type === "q").at(-1); return { type: "q", text: "", items: p && !p.parts ? p.items.map(() => ({ t: "", ok: false, marks: null })) : [], parts: "", marks: p?.given ? null : p?.marks ?? null, pics: [], space: p?.space ? { ...p.space } : null, or: false, ans: "" }; };
  function insert(x) { const at = open >= 0 && open < items.length ? open + 1 : items.length; items.splice(at, 0, x); open = at; changed("first"); }
  /** After a change of order or kind the text is written and the cards are dealt again. The empty question stays, though its text can not be read back. */
  function changed(focus) { store(); recount(); deal(focus); }
  function recount() { c = count(items, { restart: d.restart, words: d.words, want: d.want }); }
  /** A whole paper pasted into one card is read as in "Type it all". */
  cards.addEventListener("paste", (e) => {
    if (e.target.tagName !== "TEXTAREA" || open < 0) return; const t = e.clipboardData?.getData("text/plain") || ""; if (t.split("\n").filter((l) => /^\s*(q(uestion)?\s*)?\p{Nd}{1,3}\s*[.):]/iu.test(l)).length < 2) return;
    const more = parse(t, W()), n = more.filter((x) => x.type === "q").length; if (n < 2) return; e.preventDefault(); const was = [...items], x = items[open], empty = x.type === "q" && !x.text.trim() && !x.items.some((q) => q.t) && !x.pics?.length; items.splice(empty ? open : open + 1, empty ? 1 : 0, ...more); open = -1; changed();
    const s = more.filter((y) => y.type === "head").length; toast(`Read as ${n} questions${s ? ` in ${s} section${s === 1 ? "" : "s"}` : ""}.`, { label: "Undo", run: () => { items = was; open = was.indexOf(x); changed(); } }); cards.querySelector(".qp-top")?.focus();
  });
  function drop(i) { const was = [...items]; items.splice(i, 1); open = -1; changed(); toast("Removed.", { label: "Undo", run: () => { items = was; changed(); } }); (cards.querySelectorAll(".qp-top")[min(i, items.length - 1)] || cards.querySelector(".btn"))?.focus(); }
  function move(i, by) { const j = i + by; if (j < 0 || j >= items.length) return; [items[i], items[j]] = [items[j], items[i]]; if (open === i) open = j; else if (open === j) open = i; changed(); const b = cards.querySelectorAll(".qp-card")[j]; (b?.querySelector(by < 0 ? ".qp-up:not(:disabled)" : ".qp-dn:not(:disabled)") || b?.querySelector(".qp-top"))?.focus(); }
  const title = (x) => (x.type === "q" ? x.text.replace(/\s+/g, " ") || "New question" : x.type === "head" ? x.text || "New section" : x.type === "read" ? x.text || "Text to read" : x.text), tag = (x) => (x.type === "q" ? `${x.or ? "Or, " : ""}${x.no}.` : x.type === "head" ? "Section" : x.type === "read" ? "Text" : "Note");
  function deal(focus) {
    cards.replaceChildren(...items.map((x, i) => {
      const name = el("span.qp-name", { dir: "auto" }), no = el("b"), mk = el("i"), face = () => { no.textContent = tag(x); name.textContent = title(x).slice(0, 90); mk.textContent = x.type === "q" && x.sum != null ? fmt(x.sum) : ""; }; x.face = face; face();
      const head = el("button.qp-top", { type: "button", "aria-expanded": String(open === i), onclick: () => { open = open === i ? -1 : i; deal(); cards.querySelectorAll(".qp-top")[i]?.focus(); on = open < 0 ? null : items[open]; show(); } }, no, name, mk), what = `${tag(x)} ${title(x).slice(0, 30)}`;
      return el("div.qp-card" + (open === i ? ".on" : "") + (x.type === "head" ? ".hd" : ""), {}, el("div.qp-row", {}, head, el("button.ib.qp-up", { type: "button", disabled: !i, "aria-label": `Move up: ${what}`, title: "Move up", onclick: () => move(i, -1) }, "↑"), el("button.ib.qp-dn", { type: "button", disabled: i === items.length - 1, "aria-label": `Move down: ${what}`, title: "Move down", onclick: () => move(i, 1) }, "↓")), open === i && body(x, i));
    }), el("p.acts", {}, button("Next question", () => insert(blank()), ""), small("New section", () => insert({ type: "head", text: `${d.words.section || "Section"} ${"ABCDEFGHIJKLMNOPQRSTUVWXYZ"[items.filter((x) => x.type === "head").length] || ""}`.trim(), sub: [] })), small("Text to read", () => insert({ type: "read", text: "", pics: [] }))));
    if (focus === "first") { const t = cards.querySelector(".qp-card.on textarea,.qp-card.on input"); t?.focus({ preventScroll: true }); cards.querySelector(".qp-card.on")?.scrollIntoView({ block: "nearest" }); }
  }
  function body(x, i) {
    const edit = () => { store(); recount(); for (const y of items) y.face?.(); }, area = (v, fn, rows = "2") => { const t = el("textarea", { rows, dir: "auto", oninput: () => { fn(t.value); edit(); } }); t.value = v; return t; }, ar = (l, n, h) => { const f = field(l, n, h); f.classList.add("ar"); return f; }, del = small("Remove", () => drop(i));
    const pic = () => (x.pics || []).map((p, k) => { const g = d.pics[p.id], s = el("select", { "aria-label": `Size of picture ${k + 1}`, onchange: () => { p.size = s.value; edit(); } }, [["small", "Small"], ["", "Medium"], ["large", "Large"]].map(([v, t]) => el("option", { value: v, selected: v === p.size }, t))); return el("div.qp-pic", {}, g ? el("img", { src: g.d, alt: `Picture ${k + 1}` }) : el("span.small", {}, "Picture is missing"), s, el("button.ib", { type: "button", "aria-label": `Remove picture ${k + 1}`, title: "Remove", onclick: () => { x.pics.splice(k, 1); changed(); } }, "×")); });
    const addP = small("Add a picture", () => { forCard = x; pick.click(); });
    if (x.type === "head") return el("div.qp-in", {}, ar("Heading", area(x.text, (v) => (x.text = tidy(v)), "1")), ar("Lines under it", area(x.sub.join("\n"), (v) => (x.sub = v.split("\n").map(tidy).filter(Boolean))), "Such as: Answer any 4 of 6. Or: Each question has 2 marks."), el("p.acts", {}, del));
    if (x.type !== "q") return el("div.qp-in", {}, ar(x.type === "read" ? "Text to read" : "Text at the start", area(x.text, (v) => (x.text = v), "4"), x.type === "read" ? "It stays with the question after it." : ""), ...pic(), el("p.acts", {}, x.type === "read" && addP, del));
    const mark = (v, fn, label) => { const n = el("input", { type: "number", min: "0", max: "100", step: "0.5", inputmode: "decimal", "aria-label": label, oninput: () => { const k = n.value === "" ? null : +n.value; fn(k > 0 && k <= 100 ? k : null); edit(); } }); n.value = v ?? ""; return n; };
    const rows = x.items.map((q, k) => { const t = el("input", { type: "text", dir: "auto", "aria-label": x.parts ? `Part ${k + 1}` : `Choice ${k + 1}`, oninput: () => { q.t = tidy(t.value); edit(); }, onkeydown: (e) => { if (e.key !== "Enter") return; e.preventDefault(); const next = cards.querySelectorAll(".qp-card.on .qp-ch>input[type=text]"); if (next[k + 1]) next[k + 1].focus(); else more(); } }); t.value = q.t; let r; if (x.parts) r = mark(q.marks, (v) => (q.marks = v), `Marks of part ${k + 1}`); else { r = el("input", { type: "checkbox", "aria-label": `Choice ${k + 1} is right`, onchange: () => { q.ok = r.checked; edit(); } }); r.checked = q.ok; } return el("div.qp-ch", {}, el("b", {}, x.parts ? k + 1 + "." : sign({ signs: signsNow() }, k)), t, r, el("button.ib", { type: "button", "aria-label": `Remove ${x.parts ? "part" : "choice"} ${k + 1}`, title: "Remove", onclick: () => { x.items.splice(k, 1); if (!x.items.length) x.parts = ""; changed(); } }, "×")); });
    const more = () => { if (x.items.length >= 8) return toast("Eight is the most."); x.items.push({ t: "", ok: false, marks: null }); changed(); [...cards.querySelectorAll(".qp-card.on .qp-ch>input[type=text]")].at(-1)?.focus(); };
    const sp = el("select", { onchange: () => { x.space = sp.value ? { k: sp.value, n: sp.value === "none" ? 0 : x.space?.n || d.lines } : null; changed(); } }, [["", "As for all"], ["none", "None"], ["lines", "Lines"], ["box", "An empty box"]].map(([v, t]) => el("option", { value: v, selected: v === (x.space?.k || "") }, t))), high = x.space && x.space.k !== "none" && el("input", { type: "number", min: "1", max: "40", inputmode: "numeric", value: String(x.space.n), oninput: () => { x.space.n = min(40, max(1, round(+high.value) || 1)); edit(); } });
    const orT = i > 0 && items.slice(0, i).some((y) => y.type === "q") && el("input", { type: "checkbox", onchange: () => { x.or = orT.checked; changed(); } }); if (orT) orT.checked = x.or; const orF = orT && field("“Or” with the question before", orT, "The pupil answers one of the two."); orF && orF.classList.add("ck");
    return el("div.qp-in", {}, ar("Question", area(x.text, (v) => (x.text = v), "3")), field("Marks", mark(x.marks, (v) => (x.marks = v), "Marks")), rows.length > 0 && el("p.qp-cap", {}, el("b", {}, x.parts ? "Parts" : "Choices"), el("span", {}, x.parts ? "Marks" : "Right")), ...rows, el("p.acts", {}, small(x.parts ? "Add a part" : "Add a choice", more), !rows.length && small("Add a part (i)", () => { x.parts = "i"; const v = x.marks; x.marks = null; x.items.push({ t: "", ok: false, marks: v }); changed(); [...cards.querySelectorAll(".qp-card.on .qp-ch>input[type=text]")].at(-1)?.focus(); })), (!rows.length || x.parts) && ar("Answer, for the teacher", area(x.ans, (v) => (x.ans = v), "2"), "Not printed on the pupils' paper."), ...pic(), field("Space to answer", sp), high && field("How many lines high", high), orF, el("p.acts", {}, addP, del));
  }

  /* ---------- The paper beside it ---------- */
  const cv = el("canvas", { role: "img" }), stage = el("div.qp-stage", { tabindex: "0", role: "region", "aria-label": "Your paper" }, cv), which = el("select", { "aria-label": "Show", onchange: () => { view = which.value; page = 0; show(); } }), at = el("span", { role: "status" }), prev = small("Back", () => { page--; draw(); }, { "aria-label": "Page before" }), next = small("Next", () => { page++; draw(); }, { "aria-label": "Next page" }), near = small("Look closer", () => { const v = stage.classList.toggle("near"); near.textContent = v ? "Whole page" : "Look closer"; draw(); if (v && S?.rtl) stage.scrollLeft = 9999; });
  const side = el("section.step.qp-side", {}, el("h2", {}, "Your paper"), el("div.qp-bar", {}, which, near), stage, el("div.qp-bar", {}, prev, at, next));
  const sum = el("p.qp-sum", { role: "status" }), go = button("Make the paper", run, ""), see = button("See the paper", () => { side.scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" }); }, ".ghost.small.qp-see"), bub = small("Make bubble sheets for this", bubbles), bubBox = el("p.acts", { hidden: true }, bub);
  const plate = el("div.plate.work.qp", {}, el("div.qp-two", {}, el("div.qp-form", {}, el("section.step", {}, el("h2", {}, "1. Questions"), tabs.box, typing, cards, tools, bad, says, el("p.small", {}, "The marks are added up from what stands behind each question.")), el("section.step", {}, el("h2", {}, "2. Top of the paper"), topBox), el("section.step", {}, el("h2", {}, "3. Sets, space and look"), lookBox, own, el("details.plus", {}, el("summary", {}, "Words on the paper"), el("p.small", {}, "Type another word, also in another language. Empty stays as shown."), wordBox), bubBox), keepBox), side), el("section.step.run", {}, el("div.qp-row", {}, sum, see), el("p.acts", {}, go), m.box)); root.append(plate, res); busy(true);
  const signsNow = () => (d.signs === "own" ? tidy(d.own).split(" ").filter(Boolean) : d.signs === "auto" ? typedSigns(items) : SIGNS[d.signs]);
  function style() {
    const w = d.words, all = d.text + d.school, rtl = d.way === "auto" ? isRtl(all) : d.way === "rtl", lab = (k) => w[k] || WORDS[k];
    return { page: PAPER[d.paper], z: +d.z, fam: d.fam, rtl, math: d.math, own: w, words: { ...WORDS, ...w }, look: d.look, signs: signsNow().length ? signsNow() : SIGNS.A, space: { k: d.space, n: d.lines }, school: tidy(d.school), test: tidy(d.test), info: [[lab("subject"), tidy(d.subject)], [lab("cls"), tidy(d.cls)], [lab("date"), w.dateText || dateSays()], [lab("time"), tidy(d.time)], [lab("max"), c.marked ? fmt(c.total) : ""]], name: d.name, roll: d.roll, note: d.note.trim(), pics: d.pics };
  }
  /** Set k as a counted paper; without sets the paper as typed. */
  const setOf = (k) => count(mix(c, k, d.seed, { qs: d.mq, choices: d.mc }), { restart: d.restart, words: d.words });
  function touch() { clearTimeout(timer); timer = setTimeout(show, 120); clearTimeout(saver); saver = setTimeout(keep, 500); if (!m.box.hidden && !working) m.done(); }
  /** The question at the cursor. */
  function where() { const n = box.value.slice(0, box.selectionStart).split("\n").length - 1, x = items.find((x) => n >= x.s && n <= x.e) || null; if (x?.s !== on?.s) { on = x; mark(); draw(); } }
  function mark() { if (!on) return; const p = sheets.findIndex((p) => p.areas.some((a) => a.src.s === on.s)); if (p >= 0 && !sheets[page]?.areas.some((a) => a.src.s === on.s)) page = p; }
  function show() {
    clearTimeout(timer); const cardNo = how === "cards" && open >= 0 ? open : -1; let from = items; if (how === "cards") from = parse(d.text, W()); else items = from = parse(d.text, W()); c = count(from, { restart: d.restart, words: d.words, want: d.want }); S = style(); if (words) wordBox.querySelector(".fld:last-child input").placeholder = dateSays();
    const n = +d.sets, vs = n > 1 ? ABC.slice(0, n).map((s, i) => [String(i), "Set " + s]) : [["p", "The paper"]]; if (c.keyed) vs.push(...(n > 1 ? ABC.slice(0, n).map((s, i) => ["t" + i, `Answers, set ${s}`]) : [["t", "Answers, for the teacher"]])); if (!vs.some((v) => v[0] === view)) { view = vs[0][0]; page = 0; } const sig = JSON.stringify(vs); if (which.sig !== sig) { which.sig = sig; which.replaceChildren(...vs.map(([v, t]) => el("option", { value: v }, t))); } which.value = view; which.hidden = vs.length < 2;
    const k = n > 1 ? +view.replace("t", "") : null, mine = k == null ? c : setOf(k); sheets = view[0] === "t" ? answers(mine, S, k) : layout(mine, S, k); if (how === "cards") on = cardNo >= 0 ? from[cardNo] : null; else { const n = box.value.slice(0, box.selectionStart).split("\n").length - 1; on = document.activeElement === box ? from.find((x) => n >= x.s && n <= x.e) || null : null; } mark();
    const l = [...c.says], no = missing(d.text + d.school + d.test + d.note + d.subject + d.cls + Object.values(d.words).join("") + S.signs.join("")); if (no.length) l.unshift(`This device can not draw ${no.length > 1 ? "these letters" : "this letter"}: ${no.slice(0, 12).join(" ")}. ${no.length > 1 ? "They come" : "It comes"} out as an empty box.`); if (n > 1) { const p = pointing(c); if (p.length) l.push(`Question${p.length > 1 ? "s" : ""} ${p.join(", ")} ${p.length > 1 ? "speak" : "speaks"} of another question. In the other sets that one may have another number.`); if (d.mq && c.items.some((x) => x.type === "read")) l.push("What follows a text to read keeps its order in all sets, so that it stays with the text."); }
    const lost = c.items.flatMap((x) => x.pics || []).filter((p) => !d.pics[p.id]).map((p) => p.id); if (lost.length) l.push(`Picture ${lost.join(", ")} is not here any more. Add it again.`); const most = max(0, ...c.items.filter((x) => x.type === "q" && !x.parts).map((x) => x.items.length)); if (S.signs.length < most) l.push(`There are ${most} choices, but only ${S.signs.length} letters for them.`); const text = l.join("\n"); if (says.sig !== text) { says.sig = text; says.replaceChildren(...l.map((t) => el("li", {}, t))); says.hidden = !l.length; }
    const line = c.n ? `${plural(c.n, "question")}, ${c.marked ? `${fmt(c.total)} ${c.total === 1 ? "mark" : "marks"}` : "no marks yet"}` : "No questions yet"; if (sum.textContent !== line) sum.textContent = line; go.disabled = working || !c.n; go.textContent = !c.n ? "Type a question first" : n > 1 ? `Make ${n} sets${c.keyed ? " and answers" : ""}` : c.keyed ? "Make paper and answers" : "Make the paper"; bubBox.hidden = !c.items.some((x) => x.items?.length && !x.parts); again.hidden = n < 2; draw(); root.dataset.drawn = String(+(root.dataset.drawn || 0) + 1);
  }
  function draw() { cancelAnimationFrame(raf); raf = requestAnimationFrame(() => {
    page = max(0, min(page, sheets.length - 1)); const p = sheets[page]; if (!p || !stage.clientWidth) return; const w = stage.clientWidth - 20, zoom = stage.classList.contains("near"), k = zoom ? max(w, 780) / p.W : min(w / p.W, max(300, parseFloat(getComputedStyle(stage).maxHeight) - 20 || 900) / p.H), r = min(3, max(2, devicePixelRatio || 1)); cv.style.width = p.W * k + "px"; paint(cv, p, k * r, S, pics, on?.s); if (zoom) { const a = on && p.areas.find((a) => a.src.s === on.s); if (a) stage.scrollTop = a.y * k - 60; }
    at.textContent = `Page ${page + 1} of ${sheets.length}`; prev.disabled = page < 1; next.disabled = page >= sheets.length - 1; cv.setAttribute("aria-label", `Picture of page ${page + 1} of ${sheets.length}. ${sum.textContent}.`);
  }); }
  let was = 0; new ResizeObserver(() => { if (Math.abs(stage.clientWidth - was) > 2) { was = stage.clientWidth; draw(); } }).observe(stage);

  /* ---------- Making it ---------- */
  function baseName() { const cls = tidy(d.cls), t = [/^[\divxIVX]+\p{L}?$/u.test(cls) ? `${d.words.cls || "Class"} ${cls}` : cls, tidy(d.subject), tidy(d.test)].filter(Boolean).join(" "); return safe(`${t || "Question paper"} ${d.date}`); }
  const state = () => asWords({ ...d, keep: 0 });
  async function run() {
    show(); if (working || !c.n) return; working = true; plate.inert = true; go.disabled = true; res.used = state(); const n = +d.sets, base = baseName(), outs = []; let err; m.set(0.05, "Drawing the paper…");
    try { const all = n > 1 ? ABC.slice(0, n).map((_, i) => setOf(i)) : [c], jobs = all.length + (c.keyed ? 1 : 0); for (const [i, x] of all.entries()) { const name = base + (n > 1 ? ` - Set ${ABC[i]}` : ""); outs.push(out(name + ".pdf", await makePdf([layout(x, S, n > 1 ? i : null)], S, name, (p) => m.set((i + p) / jobs, "Drawing the paper…")))); } if (c.keyed) { const name = `${base} - answers, for the teacher`; outs.push(out(name + ".pdf", await makePdf(all.map((x, i) => answers(x, S, n > 1 ? i : null)), S, name, (p) => m.set((all.length + p) / jobs, "Drawing the answers…")))); } } catch (e) { console.error(e); err = e instanceof UserError ? e : new UserError("The paper could not be made on this device. Your questions are still here."); }
    working = false; plate.inert = false; show(); if (err) { m.fail(err, false); go.focus(); return; } m.done();
    results(res, outs, { zip: base, note: `${plural(c.n, "question")}${c.marked ? `, ${fmt(c.total)} marks` : ""}. In the print window choose 100%, not Fit.`, html: el("div", {}, c.keyed && el("p.small", {}, "The answers are what you marked as right. They were not checked. They are in a file of their own, so that the pupils' paper has none of them."), c.says.length > 0 && el("p.small", {}, `Worth a look before you print: ${c.says.join(" ")}`)) }); const h = $(".verdict", res); if (h) { h.tabIndex = -1; h.focus({ preventScroll: true }); }
  }
  trackLate(res, root, state);

  /** Number of questions, choices and key go into the draft of the answer sheet, which this browser keeps. */
  async function bubbles() {
    show(); const n = +d.sets, sets = n > 1 ? ABC.slice(0, n).map((_, i) => setOf(i)) : [c], is = (q) => q.items.length > 1 && !q.parts, qs = (x) => x.items.filter((q) => q.type === "q" && !q.or && is(q)), first = qs(c), most = max(0, ...first.map((q) => q.items.length)); if (!first.length) return toast("There is no question with two or more choices."); if (most > 6) return toast("A bubble sheet can have up to 6 choices. One question has more.");
    if (first.length > 200) return toast("One bubble sheet can have up to 200 questions."); const runs = []; for (const s of c.secs) for (const q of s.qs) { if (q.or || !is(q)) continue; const r = runs.at(-1); if (r && r.first + r.n === q.no && (!d.restart || r.s === s)) r.n++; else runs.push({ first: q.no, n: 1, s, name: tidy(s.head?.show).slice(0, 40) }); } if (runs.length > 8) return toast("The questions with choices stand in more than 8 places. Put them together first.");
    const key = (x) => qs(x).map((q) => { const r = q.items.flatMap((i, k) => (i.ok ? [k] : [])); return r.length === 1 ? ABCDEF(r[0]) : "-"; }).join(""), ABCDEF = (k) => (d.signs === "1" ? String(k + 1) : "ABCDEF"[k]), keys = {}; sets.forEach((x, i) => { const k = key(x); if (/[^-]/.test(k)) keys[n > 1 ? ABC[i] : ""] = k; });
    let old = null; try { old = JSON.parse(localStorage.getItem(BUB)); } catch { /* none */ } const gaps = Object.values(keys)[0]?.split("-").length - 1 || 0;
    if (!(await dialog("Make bubble sheets for this?", el("div", {}, el("p", {}, `${plural(first.length, "question")} with choices, ${n > 1 ? `${n} sets, ` : ""}${Object.keys(keys).length ? "and what you marked as right" : "without a key"}, go to Bubble answer sheets.`), gaps > 0 && el("p.small", {}, `${plural(gaps, "question")} without exactly one right answer ${gaps === 1 ? "stays" : "stay"} open in the key.`), !/^[Aa1क]$/.test(S.signs[0]) && el("p.small", {}, "The sheet has A B C D, not your own letters. The order is the same."), old && el("p", {}, "The answer sheet that is kept there now is replaced.")), [{ label: "Go there", value: () => true }, { label: "Stay here", ghost: true, value: () => null }]))) return;
    const v = { ...(old && typeof old === "object" ? old : {}), school: tidy(d.school).slice(0, 90), test: tidy([d.test, d.subject].filter(Boolean).join(", ")).slice(0, 90), c: most, let: d.signs === "1" ? "1" : S.signs[0] === "क" ? "H" : "A", sets: n > 1 ? n : 0, keys, n: first.length, first: runs[0].first, subs: runs.length > 1 ? runs.map((r) => ({ name: r.name || `${r.first} to ${r.first + r.n - 1}`, n: r.n, first: r.first })) : [] }; try { localStorage.setItem(BUB, JSON.stringify(v)); if (saver) keep(); } catch { return toast("This browser can not hand it over, because it keeps nothing."); } location.href = BASE() + "answer-sheet/";
  }

  box.value = d.text; forms(); read(); turn(how); getPics(); return { take };
}
export default { "question-paper": { mount } };
