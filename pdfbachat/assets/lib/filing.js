// GST filing prep: number and label annexures, index page, merge, stay under the portal's size cap.
import { el, L, openLib, savePdf, visual, drawLine, measure, out, stem, plural, size, esc, embedPic, UserError } from "./core.js";
import { runner } from "./ui.js";
const roman = (n) => [[100, "C"], [90, "XC"], [50, "L"], [40, "XL"], [10, "X"], [9, "IX"], [5, "V"], [4, "IV"], [1, "I"]].reduce((s, [v, r]) => { while (n >= v) { s += r; n -= v; } return s; }, "");
const def = {
  accept: ".pdf,image/*", multi: true, order: true, action: "Prepare the files",
  opts: [
    { id: "kind", label: "What are you filing?", type: "select", options: [["Reply to show cause notice", "Reply to a show cause notice"], ["First appeal", "First appeal"], ["Refund application", "Refund application"], ["Submission", "Something else"]], wide: true },
    { id: "ref", label: "Notice or order number", type: "text" }, { id: "name", label: "Taxpayer name and GSTIN", type: "text" },
    { id: "first", label: "The first file is the main reply", hint: "It comes first and is not labelled as an annexure", type: "check", def: true },
    { id: "style", label: "Annexure numbers", type: "select", options: [["A", "A, B, C"], ["1", "1, 2, 3"], ["I", "I, II, III"]] },
    { id: "titles", label: "Annexure titles, one on each line", hint: "Leave empty to use file names", type: "area", rows: 3 },
    { id: "index", label: "Add an index page", type: "check", def: true }, { id: "num", label: "Number the pages", type: "check", def: true },
    { id: "join", label: "Join into one PDF", hint: "Otherwise each annexure is its own file", type: "check", def: true },
    { id: "mb", label: "Largest file the portal takes, MB", hint: "Check the limit shown on the upload page", type: "number", def: 5, min: 0.1, max: 100, step: 0.1 },
  ],
  async run({ files, opts: o, progress }) {
    if (!o.mb) throw new UserError("Type the largest file the portal takes, in MB.");
    const { PDFDocument } = await L.lib(), list = [], ann = (i) => (o.style === "A" ? (i > 25 ? String.fromCharCode(64 + Math.floor(i / 26)) : "") + String.fromCharCode(65 + (i % 26)) : o.style === "I" ? roman(i + 1) : i + 1), ts = o.titles.split("\n").map((x) => x.trim());
    let k = 0;
    for (const f of files) {
      let d; if (f.pdf) { d = await openLib(f.bytes); try { if (d.getForm().getFields().length) d.getForm().flatten(); } catch {} } else { d = await PDFDocument.create({ updateMetadata: false }); const { jpegTurn, turnMatrix } = await import("./html2pdf.js"), P = L.pdf, im = await embedPic(d, f.bytes), t = jpegTurn(f.bytes), w0 = t > 4 ? im.height : im.width, h0 = t > 4 ? im.width : im.height, z = Math.min(523 / w0, 740 / h0, 1), p = d.addPage([595.28, 841.89]); p.pushOperators(P.pushGraphicsState(), P.concatTransformationMatrix(...turnMatrix(t, (595.28 - w0 * z) / 2, 780 - h0 * z, w0 * z, h0 * z)), P.drawObject(p.node.newXObject("Im", im.ref)), P.popGraphicsState()); await d.flush(); }
      const main = o.first && !list.length; list.push({ d, n: d.getPageCount(), main, tag: main ? "" : "Annexure " + ann(k), title: main ? o.kind : ts[k] || stem(f.name) }); if (!main) k++;
    }
    const stamp = async (d, pg, t, top) => visual(pg, async ({ w, h }) => { const s = 10, m = await measure(d, t, { size: s, bold: true }); const x = w - m - 24, y = top ? h - 22 : 14; const { rgb } = await L.lib(); pg.drawRectangle({ x: x - 5, y: y - 4, width: m + 10, height: s + 7, color: rgb(1, 1, 1), opacity: 0.85 }); await drawLine(d, pg, t, { x, y, size: s, bold: true }); });
    const { htmlToPdf } = await import("./html2pdf.js");
    const indexOf = async (at) => openLib(await htmlToPdf(`<h1>Index</h1><p><b>${esc(o.kind)}</b>${o.ref ? `<br>Reference: ${esc(o.ref)}` : ""}${o.name ? `<br>${esc(o.name)}` : ""}</p><table><thead><tr><th>No.</th><th>Document</th><th>Annexure</th><th>Pages</th></tr></thead><tbody>${list.map((x, i) => `<tr><td>${i + 1}</td><td>${esc(x.title)}</td><td>${x.main ? "-" : x.tag.replace("Annexure ", "")}</td><td>${o.join && o.num ? x.n > 1 ? `${at[i]} to ${at[i] + x.n - 1}` : at[i] : x.n}</td></tr>`).join("")}</tbody></table>`, { size: [595.28, 841.89], margin: 54, labels: "en", title: "Index", css: "body{font:14px/1.5 Arial}table{width:100%;border-collapse:collapse}td,th{border:1px solid #333;padding:7px;text-align:left}" }));
    let pre = 0, ix; if (o.index) { ix = await indexOf(list.map(() => 1)); pre = ix.getPageCount(); let a = pre + 1; ix = await indexOf(list.map((x) => { const r = a; a += x.n; return r; })); }
    const made = []; let no = pre;
    for (const x of list) { for (const p of x.d.getPages()) { no++; if (x.tag) await stamp(x.d, p, x.tag, true); if (o.num && o.join) await stamp(x.d, p, `${no}`, false); } }
    if (o.join) { const d = await PDFDocument.create({ updateMetadata: false }); for (const s of [...(ix ? [ix] : []), ...list.map((x) => x.d)]) for (const p of await d.copyPages(s, s.getPageIndices())) d.addPage(p); d.setTitle(o.kind + (o.ref ? " " + o.ref : "")); made.push(["Filing.pdf", await savePdf(d)]); }
    else { if (ix) made.push(["00 Index.pdf", await savePdf(ix)]); let i = 1; for (const x of list) made.push([`${String(i++).padStart(2, "0")} ${(x.main ? x.title : x.tag + " " + x.title).replace(/[^\w\u0900-\u0dff .-]+/g, " ").trim().slice(0, 60)}.pdf`, await savePdf(x.d)]); }
    const cap = o.mb * 1048576, outs = []; let over = 0;
    for (const [n, b] of made) {
      let y = b, note = "";
      if (b.length > cap) { progress(0.6, `Making ${n} smaller`); const { load } = await import("../tool.js"), c = await load("compress-pdf"), { fields } = await import("./ui.js"), v = fields(c.opts).val; const r = await def.shrink(c, v, n, b, cap, progress); y = r.bytes; if (y.length > cap) { over++; note = "still over the limit"; } else note = `reduced from ${size(b.length)}`; if (r.flat) note += ". Its pages are now pictures, so text cannot be selected"; }
      outs.push(out(n, y, { note }));
    }
    return { outs, note: over ? `${plural(over, "file")} could not be brought under ${o.mb} MB. Split it, or scan again in grey at 150 dpi.` : `Everything is under ${o.mb} MB. File names, limits and the number of files allowed differ between forms, so check the portal before you upload.` };
  },
  async shrink(c, v, name, bytes, cap, progress) {
    const { intake } = await import("./core.js"), f = await intake(new File([bytes], name, { type: "application/pdf" })), r = await c.run({ files: [f], file: f, opts: { ...v, ...c.target(cap) }, progress });
    return { bytes: new Uint8Array(await (r.outs || r)[0].blob.arrayBuffer()), flat: !!r.fact?.how?.flat };
  },
};
export default { "gst-filing-prep": { ...def, mount: (root, tool) => { const u = runner(root, def, tool); root.querySelector(".step").append(el("p.small", {}, el("a", { href: document.documentElement.dataset.base + "exhibit-covers/" }, "Make a cover sheet for each exhibit"))); return u; } } };
