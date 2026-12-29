// Chain runner-style tools. Recipes stay in this browser.
import { el, L, openLib, savePdf, subset, intake, out, stem, UserError, plural } from "./core.js";
import { dropzone, fields, results, meter, dialog, toast, askPassword } from "./ui.js";
import { load } from "../tool.js";
const KEY = "pb-recipes";
const own = {
  rotate: { name: "Rotate all pages", opts: [{ id: "deg", label: "Turn", type: "select", options: [["90", "Right"], ["180", "Upside down"], ["270", "Left"]] }], each: true, async run({ file, opts }) { const { degrees } = await L.lib(), d = await openLib(file.bytes); for (const p of d.getPages()) p.setRotation(degrees((p.getRotation().angle + +opts.deg) % 360)); return [out(file.name, await savePdf(d))]; } },
  merge: { name: "Merge into one", opts: [], async run({ files }) { const { PDFDocument } = await L.lib(), d = await PDFDocument.create({ updateMetadata: false }); for (const f of files) { const s = await openLib(f.bytes); for (const p of await d.copyPages(s, s.getPageIndices())) d.addPage(p); } return [out(stem(files[0].name) + "-merged.pdf", await savePdf(d))]; } },
};
const mid = ["compress-pdf", "ocr-pdf", "watermark-pdf", "page-numbers", "header-footer", "bates-numbering", "overlay-pdf", "qr-on-pdf", "resize-pdf", "n-up-pdf", "booklet-pdf", "extract-pages", "remove-blank-pages", "reverse-pdf", "split-pdf", "grayscale-pdf", "dark-mode-pdf", "flatten-pdf", "sanitize-pdf"];
const end = ["protect-pdf", "pdf-to-jpg", "pdf-to-png", "pdf-to-word", "pdf-to-excel", "pdf-to-text", "pdf-to-markdown"];
const toPdf = { docx: "word-to-pdf", xlsx: "excel-to-pdf", pptx: "powerpoint-to-pdf", html: "html-to-pdf", htm: "html-to-pdf", md: "markdown-to-pdf", txt: "text-to-pdf", csv: "csv-to-pdf", epub: "epub-to-pdf", jpg: "image-to-pdf", jpeg: "image-to-pdf", png: "image-to-pdf", webp: "image-to-pdf", tif: "image-to-pdf", tiff: "image-to-pdf" };
const recipes = { "Ready to email": [["sanitize-pdf"], ["compress-pdf"]], "KYC copy": [["watermark-pdf"], ["compress-pdf"], ["protect-pdf"]], "Clean up a scan": [["remove-blank-pages"], ["ocr-pdf"], ["compress-pdf"]], "Court bundle": [["merge"], ["page-numbers"], ["sanitize-pdf"]] };
const read = () => { try { return JSON.parse(localStorage[KEY] || "{}"); } catch { return {}; } };

function mount(root, tool, all) {
  let steps = [], files = [];
  const nm = (id) => own[id]?.name || all.find((t) => t.id === id)?.name || id;
  const def = async (id) => own[id] || load(id);
  const ol = el("ol.files"), fl = el("ol.files"), m = meter({ stop: true }), res = el("div.plate.out", { hidden: true }), rec = el("div.tools");
  const add = el("select", { "aria-label": "Add a step" }, el("option", { value: "" }, "Add a step…"), el("optgroup", { label: "Change the PDF" }, [...Object.keys(own), ...mid].map((i) => el("option", { value: i }, nm(i)))), el("optgroup", { label: "Finish with" }, end.map((i) => el("option", { value: i }, nm(i)))));
  add.onchange = () => { const v = add.value; add.value = ""; if (v) push(v); };
  const dz = dropzone({ accept: ".pdf," + Object.keys(toPdf).map((x) => "." + x).join(","), multi: true, onfiles: (f) => { files.push(...f); draw(); } });
  const go = el("button.btn", { type: "button", onclick: run }, "Run workflow");
  const saveB = el("button.lnk", { type: "button", onclick: keep }, "Save this recipe");
  root.append(el("div.plate.work", {}, el("section.step", {}, el("h2", {}, "1. Steps"), el("p.small", {}, "Start from a recipe, or add your own steps."), rec, ol, el("p.acts", {}, add), el("p", {}, saveB)), el("section.step", {}, el("h2", {}, "2. Your files"), el("p.small", {}, "Word, Excel, pictures and text files are turned into PDF first."), dz.box, fl), el("section.step.run", {}, el("p.acts", {}, go), m.box)), res);
  async function push(id, val) {
    let d; try { d = await def(id); } catch { d = null; }
    if (!d?.run) return toast(`${nm(id)} cannot run in a workflow.`);
    const f = fields((d.opts || []).filter((o) => o.id !== "files")); for (const k in val || {}) try { f.set(k, val[k]); } catch {} if (val && "l_eng" in val) for (const o of d.opts) if (/^l_/.test(o.id) && !(o.id in val)) f.set(o.id, false); // languages that came later stay off in an old workflow
    steps.push({ id, d, f }); draw();
  }
  function draw() {
    const late = steps.findIndex((s) => end.includes(s.id));
    ol.replaceChildren(...steps.map((s, i) => el("li", { style: { display: "block" } }, el("div.tools", {}, el("b", { style: { flex: "1" } }, `${i + 1}. ${nm(s.id)}`), el("button.ib", { type: "button", "aria-label": "Move up", disabled: !i, onclick: () => { steps.splice(i - 1, 0, steps.splice(i, 1)[0]); draw(); } }, "↑"), el("button.ib", { type: "button", "aria-label": "Move down", disabled: i === steps.length - 1, onclick: () => { steps.splice(i + 1, 0, steps.splice(i, 1)[0]); draw(); } }, "↓"), el("button.ib", { type: "button", "aria-label": "Remove step", onclick: () => { steps.splice(i, 1); draw(); } }, "×")), late >= 0 && late < i && el("p.bad", {}, `Move this above “${nm(steps[late].id)}”, which must be last.`), (s.d.opts || []).length ? el("details", {}, el("summary.small", {}, "Options"), s.f.box) : null)));
    fl.replaceChildren(...files.map((f, i) => el("li", {}, el("span", {}, el("b", {}, f.name), el("i", {}, f.pages ? plural(f.pages, "page") : "turned into PDF first")), el("button.ib", { type: "button", "aria-label": "Remove " + f.name, onclick: () => { files.splice(i, 1); draw(); } }, "×"))));
    go.disabled = !steps.length || !files.length || (late >= 0 && late < steps.length - 1); saveB.hidden = !steps.length; res.hidden = true;
  }
  function recs() {
    const mine = read();
    const use = async (list) => { steps = []; for (const [id, v] of list) await push(id, v); };
    rec.replaceChildren(...Object.entries(recipes).map(([n, l]) => el("button.btn.ghost.small", { type: "button", onclick: () => use(l) }, n)), ...Object.entries(mine).map(([n, l]) => el("span", {}, el("button.btn.ghost.small", { type: "button", onclick: () => use(l) }, "★ " + n), el("button.ib", { type: "button", "aria-label": `Forget recipe ${n}`, onclick: () => { delete mine[n]; localStorage[KEY] = JSON.stringify(mine); recs(); } }, "×"))));
  }
  async function keep() {
    const i = el("input", { type: "text", "aria-label": "Name", maxlength: "40", placeholder: "Name" });
    const n = await dialog("Save this recipe", el("div", {}, i, el("p.small", {}, "Kept in this browser. Passwords and chosen files are not saved.")), [{ label: "Save", value: () => i.value.trim() || false }, { label: "Cancel", ghost: true, value: () => null }]);
    if (!n) return;
    const r = read(); r[n] = steps.map((s) => [s.id, Object.fromEntries(Object.entries(s.f.val).filter(([k]) => { const o = (s.d.opts || []).find((x) => x.id === k); return o && o.type !== "password" && o.type !== "file"; }))]);
    localStorage[KEY] = JSON.stringify(r); recs(); toast("Saved.");
  }
  async function run() {
    go.disabled = true; const notes = [], before = files.reduce((a, f) => a + f.size, 0);
    try {
      let cur = [], n = 0;
      const total = steps.length + 1;
      for (const f of files) { if (f.pdf) { cur.push(f); continue; } const id = toPdf[f.name.split(".").pop().toLowerCase()], d = await load(id), r = await d.run({ files: [f], file: f, opts: fields(d.opts || []).val, progress: () => m.set(0.05, `Turning ${f.name} into PDF`) }); for (const o of r.outs || r) cur.push(await intake(new File([o.blob], o.name, { type: o.blob.type }))); }
      for (const s of steps) {
        n++; const name = nm(s.id), groups = s.d.each ? cur.map((c) => [c]) : [cur]; let outs = [];
        for (let g = 0; g < groups.length; g++) { if (s.id !== "bates-numbering" && !s.d.each && s.id !== "merge" && groups[g].length > 1) { for (const c of groups[g]) outs.push(...await one(s, [c])); } else outs.push(...await one(s, groups[g])); }
        async function one(s, fs) { let r; try { r = await s.d.run({ files: fs, file: fs[0], opts: s.f.val, progress: (p, t) => m.set((n + (p || 0)) / total, `Step ${n}, ${name}: ${t || ""}`) }); } catch (e) { throw e instanceof UserError ? new UserError(`${name}: ${e.message}`) : e; } if (r.note) notes.push(`${name}: ${r.note}`); return r.outs || r; }
        if (n === steps.length) { cur = outs; break; }
        cur = []; for (const o of outs) cur.push(await intake(new File([o.blob], o.name, { type: o.blob.type }), askPassword));
        if (!cur.length) throw new UserError(`${name} left nothing to work on.`);
      }
      m.done(); results(res, cur, { before: files.length === 1 ? before : 0, note: notes.join(" "), zip: "workflow" });
    } catch (e) { m.fail(e); }
    go.disabled = false;
  }
  recs(); draw();
  return { take: dz.take };
}
export default { workflow: { mount } };
