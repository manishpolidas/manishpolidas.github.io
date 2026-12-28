// The desk: papers you open or drop, tools you pick up. A tool and a paper together open the tool with the files in it.
import { $, $$, el, L, openJs, render, size, plural, uid } from "./lib/core.js";
import { handTo, toast } from "./lib/ui.js";
const base = document.documentElement.dataset.base, desk = $("#desk"), paper = $("#paper"), pick = $("#pick"), say = $("#hand"), fine = matchMedia("(hover:hover) and (pointer:fine)").matches, calm = matchMedia("(prefers-reduced-motion:reduce)").matches;
let papers = [], held = null, ghost = null;

/* What each tool can open, by kind of file. Kinds not named here go to any tool in ANY. */
const EXT = { pdf: "pdf", jpg: "pic", jpeg: "pic", png: "pic", webp: "pic", gif: "pic", bmp: "pic", svg: "pic", heic: "pic", avif: "pic", docx: "word", xlsx: "excel", pptx: "slides", csv: "csv", tsv: "csv", html: "html", htm: "html", md: "md", txt: "txt", epub: "epub", mp3: "sound", m4a: "sound", wav: "sound", ogg: "sound", webm: "sound" };
const NAME = { pdf: "PDFs", pic: "photos", word: "Word files", excel: "Excel files", slides: "PowerPoint files", csv: "CSV files", html: "HTML files", md: "Markdown files", txt: "text files", epub: "e-books", sound: "recordings", other: "that kind of file" };
const FITS = { pic: ["image-to-pdf", "merge-pdf", "compress-image", "convert-image", "scan-to-pdf", "handwriting-to-pdf", "thumbmark-generator", "organize-pdf", "gst-filing-prep"], word: ["word-to-pdf"], excel: ["excel-to-pdf"], slides: ["powerpoint-to-pdf"], csv: ["csv-to-pdf"], html: ["html-to-pdf"], md: ["markdown-to-pdf"], txt: ["text-to-pdf"], epub: ["epub-to-pdf"], sound: ["transcribe-audio"], other: [] };
const ANY = ["pdf-to-zip", "pdf-fingerprint", "p2p-share"];
/* Tools that start from nothing, or from something other than a PDF. */
const NOPDF = /^(image|word|excel|powerpoint|html|markdown|text|csv|epub)-to-pdf$|^(scan-to-pdf|create-pdf|text-to-handwriting|compress-image|convert-image|thumbmark-generator|transcribe-audio|gst-invoice|pos-billing|resume-builder|whiteboard)$/;
const kind = (f) => EXT[f.name.split(".").pop().toLowerCase()] || (f.type.startsWith("image/") ? "pic" : f.type.startsWith("audio/") ? "sound" : f.type === "application/pdf" ? "pdf" : "other");
const takes = (id, k) => ANY.includes(id) || (k === "pdf" ? !NOPDF.test(id) : FITS[k].includes(id));
const names = () => tools.p ||= fetch(base + "tools.json").then((r) => r.json()); const tools = {};

/* ---------- Papers ---------- */
function put(list) {
  const fs = [...list].filter((f) => f.size); if (!fs.length) return;
  for (const f of fs) papers.push({ id: uid(), f, k: kind(f) });
  if (held) return use(held);
  draw(); if (innerWidth < 760) paper.scrollIntoView({ block: "center", behavior: calm ? "auto" : "smooth" });
}
function draw() {
  const n = papers.length;
  document.body.classList.toggle("has", !!n); paper.classList.toggle("full", !!n);
  $("#papers").hidden = !n; $("#open span").textContent = n ? "Add more" : "Open";
    $("#papers").replaceChildren(...papers.map((p) => {
    p.pic ||= el("em", {}, (p.f.name.split(".").pop() || "").slice(0, 4).toUpperCase()); if (!p.asked) { p.asked = 1; peek(p); }
    return el("li", {}, p.pic, el("span", {}, p.f.name, el("small", {}, size(p.f.size))), el("button.ib", { type: "button", "aria-label": "Remove " + p.f.name, onclick: () => { papers = papers.filter((x) => x !== p); draw(); } }, "×"));
  }));
  for (const a of $$(".tools9 a")) a.classList.toggle("no", !!n && !papers.some((p) => takes(a.dataset.t, p.k)));
  fits(); hint();
}
/** For papers that are not PDFs: the tools made for them, right on the paper. */
async function fits() {
  const ids = [...new Set(papers.flatMap((p) => FITS[p.k] || []))].slice(0, 4), box = $("#fits");
  box.hidden = !ids.length; if (!ids.length) return;
  const ts = await names(); box.replaceChildren(el("b", {}, "Made for these"), ...ids.map((i) => el("a", { href: base + i + "/", "data-t": i }, ts.find((t) => t.id === i).name)));
}
/** A small picture of the first page. Skipped for big or locked files. */
async function peek(p) {
  try {
    let src;
    if (p.k === "pic") src = URL.createObjectURL(p.f);
    else if (p.k === "pdf" && p.f.size < 4e7) { const d = await openJs(new Uint8Array(await p.f.arrayBuffer())), pg = await d.getPage(1), v = pg.getViewport({ scale: 1 }); src = (await render(pg, { scale: 104 / Math.max(v.width, v.height) })).toDataURL("image/jpeg", 0.8); d.destroy?.(); }
    if (!src) return;
    const im = el("img", { alt: "", src }); await im.decode(); p.pic.replaceWith(im); p.pic = im;
  } catch { /* the letters stay */ }
}

/* ---------- Tools ---------- */
const nameOf = (a) => a.dataset.n || a.querySelector("b")?.textContent || a.textContent;
async function use(a) {
  const id = a.dataset.t, n = nameOf(a);
  if (!papers.some((p) => takes(id, p.k))) {
    drop(); draw(); const k = [...new Set(papers.map((p) => NAME[p.k]))].join(" or ");
    return toast(NOPDF.test(id) ? `${n} does not start from ${k}.` : `${n} works on PDFs, not on ${k}. Turn them into a PDF first.`);
  }
  try { await handTo(a.href, papers.map((p) => ({ name: p.f.name, blob: p.f }))); } catch { location.href = a.href; }
}
function hold(a, e) {
  drop(); held = a; a.setAttribute("aria-pressed", "true"); document.body.classList.add("held");
  if (fine && !calm && e?.clientX) { ghost = el("div.fly"); const s = a.querySelector(".art").cloneNode(true); s.style.setProperty("--t", a.style.getPropertyValue("--t")); ghost.append(s); document.body.append(ghost); document.body.classList.add("float"); follow(e); }
  hint();
}
function drop() { held?.removeAttribute("aria-pressed"); held = null; ghost?.remove(); ghost = null; document.body.classList.remove("held", "float"); paper.classList.remove("over"); hint(); }
const follow = (e) => { if (ghost) ghost.style.transform = `translate(${e.clientX}px,${e.clientY}px)`; };
function hint() {
  const n = papers.length;
  $("#pt").textContent = held ? "Now touch this paper" : n ? `${plural(n, "paper")} on the desk` : "Put your papers here";
  $("#ps").textContent = held ? `${nameOf(held)} is in your hand. Choose the files for it.` : n ? "Now pick a tool below." : "PDFs, photos, Word, Excel. They stay on this device.";
  if (held) say.replaceChildren(`${nameOf(held)} is in your hand. Touch the paper to choose files. `, el("a", { href: held.href }, `Or just open ${nameOf(held)}`));
  else say.textContent = papers.length ? "Pick a tool to use it on your papers." : "";
}
// Links work as plain links with Ctrl, middle click or no script. A plain click picks the tool up, or uses it when papers are out.
document.addEventListener("click", (e) => {
  const a = e.target.closest("a[data-t]"); if (!a || e.ctrlKey || e.metaKey || e.shiftKey || e.button) return;
  if (swallow) { swallow = false; e.preventDefault(); return; }
  if (papers.length) { e.preventDefault(); use(a); }
  else if (a.closest(".tools9") && a !== held) { e.preventDefault(); hold(a, e); if (!fine) paper.scrollIntoView({ block: "center", behavior: calm ? "auto" : "smooth" }); }
});
document.addEventListener("keydown", (e) => { if (e.key === "Escape" && held) { const a = held; drop(); a.focus(); } });
document.addEventListener("pointermove", (e) => { follow(e); if (drag) move(e); });
paper.addEventListener("click", (e) => { if (held && !e.target.closest("a,button,input")) pick.click(); });
$("#open").onclick = () => pick.click();
pick.onchange = () => { put(pick.files); pick.value = ""; };

/* Dragging a tool with the mouse. On touch screens a drag scrolls the page, so there it is tap and tap. */
let drag = null, swallow = false;
for (const a of $$(".tools9 a")) {
  a.draggable = false;
  a.addEventListener("pointerdown", (e) => { swallow = false; if (e.pointerType === "mouse" && !e.button) drag = { a, x: e.clientX, y: e.clientY, on: false }; });
}
const onPaper = (e) => { const r = paper.getBoundingClientRect(); return e.clientX > r.left - 20 && e.clientX < r.right + 20 && e.clientY > r.top - 20 && e.clientY < r.bottom + 20; };
function move(e) { if (!drag.on) { if (Math.hypot(e.clientX - drag.x, e.clientY - drag.y) < 8) return; drag.on = true; hold(drag.a, e); } paper.classList.toggle("over", onPaper(e)); }
document.addEventListener("pointerup", (e) => {
  const d = drag; drag = null; if (!d?.on) return;
  swallow = true; setTimeout(() => (swallow = false), 50); paper.classList.remove("over");
  if (!onPaper(e)) return drop();
  papers.length ? use(d.a) : pick.click();
});
document.addEventListener("pointercancel", () => { if (drag?.on) drop(); drag = null; });

/* Dropping and pasting papers anywhere */
document.addEventListener("dragover", (e) => { if ([...e.dataTransfer.types].includes("Files")) { e.preventDefault(); paper.classList.add("over"); } });
document.addEventListener("dragleave", (e) => { if (!e.relatedTarget) paper.classList.remove("over"); });
document.addEventListener("drop", (e) => { paper.classList.remove("over"); if (e.dataTransfer.files.length) { e.preventDefault(); put(e.dataTransfer.files); } });
document.addEventListener("paste", (e) => { if (e.clipboardData.files.length) put(e.clipboardData.files); });

/* A made-up bill, so that anyone can try a tool without a file of their own */
$("#sample").onclick = async (e) => {
  e.target.disabled = true;
  try {
    const { PDFDocument, StandardFonts, rgb } = await L.lib(), d = await PDFDocument.create(), pg = d.addPage([595.28, 841.89]), f = await d.embedFont(StandardFonts.Helvetica), b = await d.embedFont(StandardFonts.HelveticaBold), ink = rgb(0.05, 0.1, 0.37), t = (s, x, y, z = 12, w = f) => pg.drawText(s, { x, y, size: z, font: w, color: ink });
    pg.drawRectangle({ x: 0, y: 730, width: 595.28, height: 112, color: rgb(1, 0.42, 0.21) }); pg.drawText("Sample bill", { x: 48, y: 770, size: 34, font: b, color: rgb(1, 1, 1) });
    t("This is a made-up bill for trying the tools.", 48, 690); t("Bill to: Asha Example, 12 Sample Road, Pune", 48, 670); t("Phone: 90000 00000    PAN: ABCDE1234F", 48, 652);
    t("Item", 48, 610, 12, b); t("Amount (Rs)", 450, 610, 12, b); pg.drawLine({ start: { x: 48, y: 600 }, end: { x: 547, y: 600 }, thickness: 1.5, color: ink });
    [["Notebook, 5 pieces", "250.00"], ["Blue pens, pack of 10", "120.00"], ["Desk lamp", "899.00"], ["Stapler", "175.00"]].forEach(([a, c], i) => { t(a, 48, 575 - i * 28); t(c, 450, 575 - i * 28); });
    pg.drawLine({ start: { x: 48, y: 470 }, end: { x: 547, y: 470 }, thickness: 1.5, color: ink }); t("Total", 48, 446, 15, b); t("1,444.00", 450, 446, 15, b);
    put([new File([await d.save()], "sample-bill.pdf", { type: "application/pdf" })]);
  } catch (x) { console.error(x); toast("The sample did not open. Check your connection and try again."); }
  e.target.disabled = false;
};

/* Drawers open from links such as #organise */
const open = () => { const d = location.hash.length > 1 && document.getElementById(location.hash.slice(1)); if (d?.matches?.(".drawers details")) { d.open = true; d.scrollIntoView(); } };
addEventListener("hashchange", open); open();
addEventListener("pageshow", (e) => { if (e.persisted) { drop(); papers = []; draw(); } });
