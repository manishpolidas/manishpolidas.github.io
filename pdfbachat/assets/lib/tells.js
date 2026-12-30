// What does this photo tell? Shows the place, day, phone and other hidden facts of a photo, saves a copy without them and reads that copy again as proof. The reading and cutting is in own/photofacts.js.
import { el, out, stem, size, plural, loadImage, canvasOf, toBlob, tick, UserError } from "./core.js";
import { dropzone, meter, busy, results, toast, handTo, trackLate, fields } from "./ui.js";
import { open, has, dayOf, dayText, NAMES, MIME } from "./own/photofacts.js";

const BASE = () => document.documentElement.dataset.base;
const ROWS = [["place", "Place"], ["dates", "Date and time"], ["device", "Phone or camera"], ["names", "Name"], ["words", "Words and tags"], ["thumbs", "Small old picture inside"], ["video", "Short film inside"], ["other", "Other notes"]], CORE = ["place", "dates", "device", "names", "thumbs"], WORD = { place: "place", dates: "date", device: "phone model", names: "name", words: "words", thumbs: "small old picture", video: "short film", other: "other notes" };
const list = (l) => (l.length > 1 ? `${l.slice(0, -1).join(", ")} and ${l.at(-1)}` : l[0] || ""), Cap = (s) => s[0].toUpperCase() + s.slice(1), px = (w, h) => `${w} × ${h}`;
/** Rows of a photo that have something. A day in the file name counts too. */
const told = (p) => ROWS.map((r) => r[0]).filter((k) => has(p.f).includes(k) || (k === "dates" && p.f.name));
const kindName = (p) => NAMES[p.f.kind] || p.file.name.split(".").pop().toUpperCase().slice(0, 8);

/* ---------- One file ---------- */
async function look(file) {
  const r = await open(new Uint8Array(await file.arrayBuffer()), file.name), p = { file, f: r.f, only: !!r.only, blind: !!r.blind, damaged: r.damaged || "", shut: "" };
  for (const t of p.f.thumbs) if (t.bytes) { t.size = t.bytes.length; t.blob = new Blob([t.bytes], { type: "image/jpeg" }); t.bytes = null; } // off the page's own memory
  if (p.only) try { const d = await drawable(p); p.f.W = d.w; p.f.H = d.h; } catch (e) { p.shut = e instanceof UserError ? e.message : "This browser cannot open it."; }
  return p;
}
const no = (p) => new UserError(p.f.kind === "heic" ? `This browser cannot open the HEIC photo “${p.file.name}”, so it cannot save a copy. Open this page in Safari, or save the photo as JPG on your phone first.` : p.damaged ? `“${p.file.name}” is too damaged to open.` : `This browser cannot open “${p.file.name}”, so it cannot save a copy.`);
/** A browser can say yes to a broken file and then draw nothing at all. */
const empty = (im) => { const c = canvasOf(im, 64, 64), d = c.getContext("2d").getImageData(0, 0, 64, 64).data; for (let i = 3; i < d.length; i += 4) if (d[i]) return false; return true; };
/** The picture as it is seen, for kinds that have to be drawn again: {im, w, h, more: further pages} */
async function drawable(p) {
  if (p.f.kind !== "tif") { let im; try { im = await loadImage(p.file); } catch { throw no(p); } if (p.damaged && empty(im)) throw no(p); const w = im.naturalWidth || 1000; return { im, w, h: im.naturalHeight || Math.round((w * im.height) / (im.width || w)) }; }
  let l; try { l = await (await import("./tiff.js")).decodeTiff(new Uint8Array(await p.file.arrayBuffer()), p.file.name); } catch { throw no(p); }
  const { canvas: s, turn = 1 } = l[0], W = s.width || s.naturalWidth, H = s.height || s.naturalHeight, side = turn > 4, c = el("canvas"); c.width = side ? H : W; c.height = side ? W : H;
  const g = c.getContext("2d"), m = { 2: [-1, 0, 0, 1, W, 0], 3: [-1, 0, 0, -1, W, H], 4: [1, 0, 0, -1, 0, H], 5: [0, 1, 1, 0, 0, 0], 6: [0, 1, -1, 0, H, 0], 7: [0, -1, -1, 0, H, W], 8: [0, -1, 1, 0, 0, W] }[turn]; if (m) g.setTransform(...m); g.drawImage(s, 0, 0); return { im: c, w: c.width, h: c.height, more: l.length - 1 };
}
/** The clean copy, read again before anyone gets it. */
async function clean(p, keep, i, many) {
  const b = new Uint8Array(await p.file.arrayBuffer()), r = await open(b, p.file.name), day = keep ? dayOf(r.f) : null, notes = [], ext = p.file.name.split(".").pop().toLowerCase(); let blob, kind = r.f.kind, drawn = false;
  if (!r.only) { blob = new Blob(r.make(day), { type: MIME[kind] }); try { await loadImage(blob); } catch { drawn = true; } } else drawn = true;
  if (drawn) {
    const d = await drawable(p); let k = 1, c; for (; ; k *= 0.7) { c = canvasOf(d.im, d.w * k, d.h * k, "#fff"); try { blob = await toBlob(c, "image/jpeg", 0.95); break; } catch (e) { if (k < 0.3) throw e; } finally { if (blob) c.width = c.height = 0; } }
    const j = await open(new Uint8Array(await blob.arrayBuffer())); blob = new Blob(j.make(day), { type: "image/jpeg" }); kind = "jpg";
    notes.push(p.damaged || !r.only ? "The file was damaged, so the picture was drawn again and saved as a new JPG. Parts that are missing in it stay missing." : "The picture was drawn again and saved as JPG at high quality."); if (k < 1) notes.push("It was too large for this browser, so it was made smaller."); if (d.more > 0) notes.push(`Only the first of its ${d.more + 1} pages was saved.`);
  } else { if (r.f.turn > 1) notes.push("One mark stays: which way up the photo is held."); if (r.f.gain) notes.push("The extra brightness for HDR screens was a second picture inside. It is gone too."); }
  const z = await open(new Uint8Array(await blob.arrayBuffer())); if (z.only || has(z.f, day).length) throw new UserError(`Something hidden was still found in the copy of “${p.file.name}”, so it was not kept.`);
  if (keep && !day && told(p).length) notes.push("No date was found to keep."); if (day && !z.f.dates.length) notes.push("A GIF cannot hold the date, so it is gone.");
  // Phones write the day into the name of the file as well.
  const named = p.f.name && !keep, name = `${named ? "photo" + (many ? "-" + (i + 1) : "") : stem(p.file.name)}-clean.${{ jpg: /^(jpe?g|jfif)$/, png: /^png$/, webp: /^webp$/, gif: /^gif$/ }[kind].test(ext) ? ext : kind}`; if (named) notes.push("The old file name held a date, so the copy has a new name.");
  return { ...out(name, blob, { note: NAMES[kind] }), of: [p.file], notes, drawn, dated: r.f.dates.length > 0, day: z.f.dates[0]?.at, before: told(p), after: has(z.f) };
}

/* ---------- The page ---------- */
function mount(root) {
  let all = [], cur = null, working = false, url = "", urls = [];
  const m = meter({ stop: true }), res = el("div.plate.out", { hidden: true }), bt = (t, f, at = {}) => el("button.btn.ghost.small", { type: "button", onclick: f, ...at }, t);
  const dz = dropzone({ accept: "image/*,.heic,.heif,.avif,.tif,.tiff", multi: true, label: "Choose photos", raw: true, onfiles: add }); dz.others = () => all.map((p) => p.file);
  const pass = async (id, fs, b) => { b.disabled = true; try { await handTo(BASE() + id + "/", fs); } catch { toast("This browser could not pass the photo on. Open the other page and add it there."); } b.disabled = false; };
  const first = el("p.small.te-first", {}, "For a PDF, use the ", el("a", { href: BASE() + "pdf-privacy-scanner/" }, "Privacy scanner"), "."), sumUp = el("p.te-sum", { role: "status" }), prev = bt("Previous", () => go(-1)), next = bt("Next", () => go(1)), count = el("b"), drop = el("button.ib", { type: "button", "aria-label": "Remove this photo", title: "Remove this photo", onclick: () => { const i = all.indexOf(cur); all.splice(i, 1); res.hidden = true; show(all[Math.min(i, all.length - 1)] || null); (all.length ? drop : dz.box.querySelector("button")).focus({ preventScroll: true }); } }, "×");
  const nav = el("div.te-nav", {}, prev, count, next), img = el("img", { alt: "" }), blank = el("p.te-blank", { hidden: true }), name = el("p.te-name"), rows = el("div.te-say", { "aria-live": "polite" }), index = el("ol.te-all"), more = el("details.plus", {}, el("summary", {}), index);
  const opt = fields([{ id: "keep", label: "Keep the date", type: "check", hint: "The day and time it was taken stay in the copy." }], () => draw());
  const seen = el("p.note.te-hide", {}, "What can be seen in the picture stays: faces, street signs, number plates. ", el("button.lnk", { type: "button", onclick: (e) => pass("hide-in-photo", [{ name: cur.file.name, blob: cur.file }], e.currentTarget) }, "Hide parts of this photo"));
  const work = el("section.step", { hidden: true }, el("h2", {}, "2. What is hidden inside"), sumUp, nav, el("div.te-two", {}, el("figure", {}, el("div.te-pic", {}, img, blank), el("figcaption", {}, name, drop)), el("div", {}, rows, opt.box)), more, seen);
  const save = el("button.btn", { type: "button", onclick: run }), end = el("section.step.run", { hidden: true }, el("p.acts", {}, save), m.box);
  root.append(el("div.plate.work", {}, el("section.step", {}, el("h2", {}, "1. Your photos"), dz.box, first), work, end), res);
  trackLate(res, work, () => JSON.stringify([opt.val.keep, all.map((p) => [p.file.name, p.file.size])]));

  const shown = (b) => { const u = URL.createObjectURL(b); urls.push(u); return u; };
  function values(p, k) {
    const f = p.f; if (k === "place") return f.place.slice(0, 6).map((x) => el("div", {}, el("p.te-v", { dir: x.lat == null ? "auto" : "ltr" }, x.text), el("p.small", {}, [x.near, ...(x.more || [])].join(". ") + "."), x.lat != null && bt("Copy the numbers", async () => { try { await navigator.clipboard.writeText(x.text); toast("Copied."); } catch { toast("This browser did not allow copying. Select the numbers and copy them by hand."); } })));
    if (k === "dates") {
      const main = f.dates.find((d) => d.is === "taken") || f.dates[0], rest = f.dates.filter((d) => d !== main).slice(0, 5), zone = (d) => (d.zone && d.zone !== "Z" && d.zone !== "+00:00" ? `, clock of ${d.zone}` : d.zone ? ", world time" : ""), say = { taken: "Taken on ", changed: "Changed on ", gps: "At this place on " };
      return [main && el("p.te-v", {}, say[main.is] + dayText(main.at)), main?.zone && el("p.small", {}, `Time zone: ${/^(Z|\+00:00)$/.test(main.zone) ? "world time" : main.zone}.`), ...rest.map((d) => el("p.small", {}, say[d.is] + dayText(d.at) + zone(d) + ".")), f.name && el(main ? "p.small" : "p.te-v", {}, `In the file name: ${dayText(f.name)}` + (main ? "." : ""))];
    }
    if (k === "thumbs") { const l = f.thumbs.filter((t) => t.blob).slice(0, 3); return [l.length > 0 && el("p.te-th", {}, l.map((t) => el("img", { alt: "The small picture inside this file", src: shown(t.blob), onerror: (e) => e.target.remove() }))), el("p.small", {}, `${f.thumbs.length > 1 ? `${f.thumbs.length} pictures, ` : ""}${size(f.thumbs.reduce((a, t) => a + (t.size || 0), 0))}. It can still show what was cut off or covered later.`)]; }
    if (k === "video") return [el("p.te-v", {}, size(f.video.size)), el("p.small", {}, "The moments around the photo, maybe with sound.")];
    const l = f[k], big = k !== "other"; return [...l.slice(0, 4).map((s, i) => el(big && !i ? "p.te-v" : "p.te-w", { dir: "auto" }, s)), l.length > 4 && el("details.plus", {}, el("summary", {}, `${l.length - 4} more`), l.slice(4, 200).map((s) => el("p.te-w", { dir: "auto" }, s)))];
  }
  function draw() {
    const p = cur; if (!p) return; const n = all.length, i = all.indexOf(p), on = told(p), can = all.filter((x) => !x.shut), some = all.filter((x) => told(x).length || x.blind || x.damaged), noun = (k) => ROWS.find((r) => r[0] === k)[1].toLowerCase(); urls.forEach((u) => URL.revokeObjectURL(u)); urls = [];
    const at = all.filter((x) => x.f.place.length).length, none = n - some.length; sumUp.hidden = n < 2; sumUp.textContent = `${n} photos. ${at ? `${at} ${at === 1 ? "has" : "have"} a place.` : "None has a place."}${none ? ` ${none === n ? "Nothing hidden was found in any of them." : `${none} ${none === 1 ? "has" : "have"} nothing hidden.`}` : ""}`;
    nav.hidden = more.hidden = n < 2; count.textContent = `${i + 1} of ${n}`; prev.disabled = !i; next.disabled = i === n - 1; name.replaceChildren(el("b", {}, p.file.name), el("span.small", {}, [size(p.file.size), p.f.W && px(...(p.f.turn > 4 ? [p.f.H, p.f.W] : [p.f.W, p.f.H]))].filter(Boolean).join(" · ")));
    const miss = CORE.filter((k) => !on.includes(k)).map(noun), keep = opt.val.keep && dayOf(p.f), phone = (/Android|iPhone|iPad/.test(navigator.userAgent) || (navigator.maxTouchPoints > 1 && /Macintosh/.test(navigator.userAgent))) && !p.f.place.length;
    rows.replaceChildren(...[on.length ? el("ul.te-rows", {}, on.map((k) => el("li", {}, el("h3", {}, ROWS.find((r) => r[0] === k)[1], k === "dates" && keep && el("em", {}, "Stays in the copy")), values(p, k).filter(Boolean)))) : el("p.te-none", {}, p.f.kind === "other" ? "This page cannot read this file as a photo." : p.blind ? `This page cannot look inside ${kindName(p)} files.` : p.damaged ? "Nothing hidden was found in the part that can be read." : "Nothing hidden was found in this photo."),
      on.length > 0 && miss.length > 0 && el("p.te-miss", {}, `Not found: ${miss.join(", ")}.`), p.f.place.some((x) => x.lat != null) && el("p.small", {}, "No map is shown, because that would send the place to someone else."), phone && el("p.small", {}, "Some phones leave the place out when they give a photo to a web page. The photo on your phone can still hold one."),
      p.shut ? el("p.bad", {}, p.shut) : p.damaged ? el("p.note", {}, `This file is damaged: ${p.damaged.toLowerCase()}. The copy is drawn again and saved as JPG, which leaves the hidden data behind.`) : p.only && (on.length > 0 || p.blind) && el("p.note", {}, `${kindName(p)} files cannot be cleaned as they are. The copy is saved as JPG, which leaves the hidden data behind.`)].filter(Boolean));
    opt.box.hidden = !all.some((x) => dayOf(x.f)); more.firstChild.textContent = `All ${n} photos`; index.replaceChildren(...(n < 2 ? [] : all.map((x) => el("li", {}, el("button", { type: "button", "aria-current": x === p ? "true" : null, onclick: () => { show(x); nav.scrollIntoView({ block: "nearest" }); } }, el("b", {}, x.file.name), el("span", {}, Cap(told(x).map(noun).join(", ") || (x.blind ? "cannot be read" : "nothing found"))))))));
    save.textContent = can.length > 1 ? `Save ${can.length} clean copies` : some.length && can.every((x) => x.only) ? "Save a clean copy as JPG" : "Save a clean copy"; save.disabled = working || !can.length; end.hidden = !some.length && !working; 
  }
  const lock = (on) => { working = on; work.inert = dz.box.inert = on; save.disabled = on; };
  async function show(p) {
    cur = p; work.hidden = !p; first.hidden = !!p; busy(!!p); if (url) URL.revokeObjectURL(url); url = ""; img.hidden = true; blank.hidden = true; img.removeAttribute("src"); if (!p) { end.hidden = true; return; } draw(); let b = p.file;
    if (!p.shut) try { if (p.f.kind === "tif") b = await toBlob((await drawable(p)).im, "image/jpeg", 0.9); if (p !== cur) return; url = URL.createObjectURL(b); img.src = url; img.alt = `The photo ${p.file.name}`; img.hidden = false; await img.decode(); return; } catch { if (p !== cur) return; }
    img.hidden = true; blank.textContent = "This browser cannot show this photo."; blank.hidden = false;
  }
  function go(d) { const n = all[all.indexOf(cur) + d]; if (!n) return; show(n); const b = d > 0 ? next : prev; if (b.disabled) (d > 0 ? prev : next).focus({ preventScroll: true }); }
  async function add(fs) {
    if (working) return; res.hidden = true; res.replaceChildren(); const had = all.length, start = !cur, bad = []; let one; end.hidden = false; lock(true); if (start) save.textContent = "Save a clean copy";
    try { for (const [i, x] of fs.entries()) { m.set(i / fs.length, fs.length > 1 ? `Reading ${i + 1} of ${fs.length}…` : "Reading the photo…"); await tick(); try { const p = await look(x.file); one ||= p; all.push(p); } catch (e) { if (m.stopping) throw e; console.warn(e); bad.push(x.file.name); } } m.done(); } catch (e) { m.fail(e, false, { say: `Stopped. ${plural(all.length - had, "photo")} read.` }); }
    lock(false); await show(one || cur); if (start && cur) work.scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" }); if (bad.length) { end.hidden = false; m.fail(new UserError(`${bad.slice(0, 3).map((n) => `“${n}”`).join(", ")}${bad.length > 3 ? ` and ${bad.length - 3} more` : ""} could not be read.`), false); }
  }
  async function run() {
    if (working || !cur) return; const todo = all.filter((p) => !p.shut), outs = [], left = all.filter((p) => p.shut).map((p) => ({ name: p.file.name, text: p.shut })), keep = opt.val.keep; if (!todo.length) return; lock(true); res.hidden = true; res.used = res.sig();
    try {
      for (const [i, p] of todo.entries()) { m.set((i + 0.3) / todo.length, todo.length > 1 ? `Cleaning ${i + 1} of ${todo.length}…` : "Cleaning…"); await tick(); try { outs.push(await clean(p, keep, i, todo.length > 1)); } catch (e) { if (m.stopping || todo.length === 1) throw e; if (!(e instanceof UserError)) console.warn(e); left.push({ name: p.file.name, text: e instanceof UserError ? e.message : "It could not be saved on this device." }); } }
      m.done(); if (!outs.length) throw new UserError("None of these photos could be saved. Try fewer at a time.");
      const one = outs.length === 1, ks = ROWS.map((r) => r[0]).filter((k) => outs.some((o) => o.before.includes(k))), days = outs.filter((o) => o.day).length, gone = ks.filter((k) => k !== "dates" || days < outs.filter((o) => o.before.includes("dates") && (o.dated || !keep)).length), drawn = outs.filter((o) => o.drawn).length, few = gone.length === 1 && !/words|other notes/.test(WORD[gone[0]]), marks = new Map(); for (const o of outs) for (const t of o.notes) marks.set(t, (marks.get(t) || 0) + 1);
      const said = [gone.length ? `${Cap(list(gone.map((k) => WORD[k])))} ${few ? "is" : "are"} removed.` : "There was nothing to remove.", days > 0 && (one ? "The date stays, as you asked." : `The date stays in ${days} of ${outs.length}, as you asked.`), drawn === 0 && "The picture looks the same."].filter(Boolean).join(" ");
      const how = [drawn < outs.length && (one ? "The picture part was copied as it is, not pressed again." : drawn ? `In ${outs.length - drawn} photos the picture part was copied as it is, not pressed again.` : "The picture parts were copied as they are, not pressed again."), ...[...marks].map(([t, n]) => (one || n === outs.length && !/^(It|The (file|old))/.test(t) ? t : `${n} of ${outs.length}: ${t}`)), `Your own ${one ? "photo is" : "photos are"} not changed and still ${one ? "holds" : "hold"} everything, so share the new ${one ? "one" : "ones"}.`].filter(Boolean).join(" ");
      // The proof: the new files were read again, and here are the same rows.
      const proof = ks.length > 0 && el("div.te-proof", {}, el("h3", {}, one ? "The new photo, read again" : `The ${outs.length} new photos, read again`), el("ul", {}, ks.map((k) => { const was = outs.filter((o) => o.before.includes(k)).length, now = outs.filter((o) => o.after.includes(k)).length; return el("li" + (now ? ".stays" : ""), {}, el("b", {}, ROWS.find((r) => r[0] === k)[1]), el("span", {}, one ? (now ? `${dayText(outs[0].day)}, kept` : "Not found") : now ? `Kept in ${now}` : `Not found. Before: in ${was}`)); })));
      const go = el("p.next", {}, el("b", {}, "Next: "), one && el("button.lnk", { type: "button", onclick: (e) => pass("hide-in-photo", outs, e.currentTarget) }, "Hide parts of it"), el("button.lnk", { type: "button", onclick: (e) => pass("compress-image", outs, e.currentTarget) }, "Make smaller"), one && el("button.lnk", { type: "button", onclick: (e) => pass("crop-picture", outs, e.currentTarget) }, "Crop"));
      results(res, outs, { html: el("div", {}, el("p.te-said", {}, said), proof, el("p.small", {}, how), go), left, zip: "clean-photos", did: "Took out hidden facts" });
    } catch (e) { m.fail(e, false); }
    lock(false); draw();
  }
  return { take: dz.take };
}
export default { "photo-date-place": { mount } };
