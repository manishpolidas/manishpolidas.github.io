// The files of an application (apply-path.js): what each one is, whether it fits the list, and the ZIP at the end with a first page that lists them.
// 1 KB is 1,000 bytes here, as in Upload pack, so a file that fits passes whichever way a form counts.
import { dayWay } from "./langs.js";
import { bitmapOf, cutOff, el, esc, openJs, plural, zipAll } from "./core.js";

const trim = (n, d) => String(+n.toFixed(d)), KIND = { jpg: "JPG", jpeg: "JPG", jfif: "JPG", png: "PNG", pdf: "PDF" };
/** Bytes in words, rounded up so that a file never looks smaller than it is. */
export const show = (n) => (n < 1000 ? `${n} bytes` : n < 1e6 ? `${trim(Math.ceil(n / 100) / 10, 1)} KB` : `${trim(Math.ceil(n / 1e4) / 100, 2)} MB`);
const seen = new WeakMap(), kbs = (k) => (k >= 1000 ? `${trim(k / 1000, 3)} MB` : `${trim(k, 3)} KB`);
/** File -> {kind, w, h, pages, shut: it needs a password, bad: it does not open, cut: its end is missing}. Read from the file itself, once. */
export function facts(f) {
  if (!seen.has(f)) seen.set(f, (async () => {
    const b = new Uint8Array(await f.slice(0, 1024).arrayBuffer()), ext = (/\.([^.]+)$/.exec(f.name)?.[1] || "").toLowerCase(), kind = b[0] === 0xff && b[1] === 0xd8 ? "JPG" : b[0] === 0x89 && b[1] === 0x50 ? "PNG" : new TextDecoder("latin1").decode(b).includes("%PDF-") ? "PDF" : "", x = { kind: kind || (KIND[ext] ? "" : ext.toUpperCase()) || "File" };
    if (kind === "PDF") try { const d = await openJs(new Uint8Array(await f.arrayBuffer())); x.pages = d.numPages; await d.loadingTask.destroy(); } catch (e) { x[e?.name === "PasswordException" || /password|locked/i.test(e?.message || "") ? "shut" : "bad"] = true; }
    else if (kind || /^image\/(webp|gif|bmp|avif)/.test(f.type)) try { const m = await bitmapOf(f); x.w = m.width; x.h = m.height; m.close(); } catch { x.bad = true; }
    else if (KIND[ext]) x.bad = true;
    if (/^(JPG|PNG)$/.test(kind)) x.cut = await cutOff(f); return x;
  })());
  return seen.get(f);
}
const told = (f, x) => [x.kind, x.pages && plural(x.pages, "page"), show(f.size), x.w && `${x.w} × ${x.h} pixels`].filter(Boolean).join(", ");
/** What does not fit. l: {type, min, max in KB, w, h} as typed on the list, empty where nothing was typed. */
export function misfits(f, x, l) {
  const no = []; if (x.shut) no.push("It is locked with a password."); if (x.cut) no.push("It seems to be cut off, as after a download that stopped. Get it again if you can."); if (x.bad) no.push("It could not be opened here, so look at it yourself."); if (!l) return no;
  if (x.kind !== l.type.toUpperCase()) no.push(`The list says ${l.type.toUpperCase()}.`); if (l.max && f.size > l.max * 1e3) no.push(`Over the limit of ${kbs(l.max)}.`); if (l.min && f.size < l.min * 1024) no.push(`Under the smallest size, ${kbs(l.min)}.`);
  if (x.w && l.type !== "pdf" && ((l.w && x.w !== l.w) || (l.h && x.h !== l.h))) no.push(l.w && l.h ? `The list says ${l.w} × ${l.h} pixels.` : l.w ? `The list says ${l.w} pixels wide.` : `The list says ${l.h} pixels high.`); return no;
}
/** The line under a file. limits(): null when several files share one place, because they are joined first. on(n): how many things do not fit. */
export function measured(f, limits, on) {
  const n = el("i.ap-m", {}, show(f.size)); n.again = () => facts(f).then((x) => { const l = limits(), no = misfits(f, x, l), known = l && (l.max || l.min || l.w || l.h); n.replaceChildren(told(f, x), " ", ...(no.length ? [el("b.bad", {}, no.join(" "))] : known ? [el("b.good", {}, "Fits your list.")] : [])); on?.(no.length); }); n.again(); return n;
}
export const clean = (s) => String(s).normalize("NFC").replace(/[^\p{L}\p{M}\p{N}]+/gu, "-").replace(/^-+|-+$/g, "").slice(0, 60).replace(/-+$/, "");
/** The first page. files: [{name, title, blob, has}], rest: names of papers without a file. */
async function page({ title, form, end, files, rest }) {
  const { htmlToPdf, SIZES, DOC_CSS } = await import("./html2pdf.js"), td = (t, c) => `<td${c ? ` class="${c}"` : ""}>${t}</td>`, b = (s) => `<bdi>${esc(s)}</bdi>`, day = new Date().toLocaleDateString(dayWay, { day: "numeric", month: "long", year: "numeric" }), rows = []; let pages = 0, sum = 0;
  for (const [i, x] of files.entries()) { const f = await facts(x.blob); pages += f.pages || (f.w ? 1 : 0); sum += x.blob.size; rows.push(`<tr>${td(i + 1)}${td(`<b>${b(x.title)}</b>${x.has ? `<br><small>In it: ${b(x.has)}</small>` : ""}<br><small>${b(x.name)}</small>`)}${td(f.kind)}${td(f.pages || (f.w ? `${f.w} × ${f.h} pixels` : f.shut ? "locked" : ""))}${td(show(x.blob.size), "r")}</tr>`); }
  const us = /^en-(US|CA|PH)|^es-(MX|US|CO|CL)/.test(navigator.language);
  return new Blob([await htmlToPdf(`<h1>${b(title)}</h1><p>List of papers${form && form !== title ? `, ${b(form)}` : ""}<br>Made on ${day}${end ? `<br>Last date: ${end}` : ""}</p><table><thead><tr><th>No.</th><th>Paper</th><th>Type</th><th>Pages</th><th class="r">Size</th></tr></thead><tbody>${rows.join("")}</tbody></table><p><b>${plural(files.length, "file")}, ${plural(pages, "page")}, ${show(sum)}</b></p>${rest.length ? `<h2>On the list, without a file here</h2><ul>${rest.map((s) => `<li>${b(s)}</li>`).join("")}</ul>` : ""}<p class="s">This page was made from a list of your own. The office decides which papers it takes. 1 KB is 1,000 bytes.</p>`,
    { size: us ? SIZES.letter : SIZES.a4, margin: 50, title: `${title}, list of papers`, footer: "{page} / {pages}", css: DOC_CSS + "h1{font-size:20pt;margin:0 0 4pt;overflow-wrap:anywhere}h2{font-size:13pt}table{width:100%;border-collapse:collapse;margin:14pt 0}td,th{border:1px solid #555;padding:6pt;text-align:left;vertical-align:top;overflow-wrap:anywhere}.r{text-align:right;white-space:nowrap}th,td:first-child,td:nth-child(3){white-space:nowrap;overflow-wrap:normal}small{font-size:9pt;color:#444}.s{font-size:9pt;color:#444;margin-top:16pt}" })], { type: "application/pdf" });
}
/** One ZIP: the first page, then the files, as they are numbered. */
export async function bundle(o) { return zipAll([{ name: "00-List-of-papers.pdf", blob: await page(o) }, ...o.files.map((x) => ({ name: x.name, blob: x.blob }))], `${clean(o.title) || "application"}.zip`); }
