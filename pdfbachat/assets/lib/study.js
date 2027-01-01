// Read aloud, count words, and a plain reader.
import { langSelect, glue, el, $, $$, out, download, openJs, render, items, readPage, pages, plural, stem, esc, uid, UserError } from "./core.js";
import { fields, toast } from "./ui.js";
import { shell, button, readDoc, plainText, sentences, job, meter, WORD, isStop, viewRect, reader, ocrOpts, ocrNote, keepLang, COUNTED } from "./kit.js";
import { reading } from "./reflow.js";
import { join, forms, wantedIn, seek, parts, meet, counted } from "./find.js";
import { share, hidden, whole, lettersOf, latin } from "./indic.js";

/* ---------- Read aloud ---------- */
const mem = { get(k) { try { return JSON.parse(localStorage.getItem(k)); } catch { return null; } }, set(k, v) { try { v == null ? localStorage.removeItem(k) : localStorage.setItem(k, JSON.stringify(v)); } catch {} } };
const SCRIPT = [[/[\u0980-\u09ff]/g, "bn"], [/[\u0a80-\u0aff]/g, "gu"], [/[\u0b80-\u0bff]/g, "ta"], [/[\u0c00-\u0c7f]/g, "te"], [/[\u0c80-\u0cff]/g, "kn"], [/[\u0d00-\u0d7f]/g, "ml"], [/[\u0a00-\u0a7f]/g, "pa"], [/[\u0900-\u097f]/g, "hi"], [/[\u0600-\u06ff]/g, "ar"], [/[\u0400-\u04ff]/g, "ru"], [/[\u3040-\u30ff]/g, "ja"], [/[\uac00-\ud7af]/g, "ko"], [/[\u4e00-\u9fff]/g, "zh"]];
export function guessLang(t) {
  const s = t.slice(0, 20000), n = (s.match(/\p{L}/gu) || []).length || 1;
  for (const [r, l] of SCRIPT) if ((s.match(r) || []).length > n * 0.25) return l;
  const w = {}; for (const x of s.toLowerCase().match(/\p{L}+/gu) || []) w[x] = (w[x] || 0) + 1;
  return Object.entries({ en: ["the", "and", "of", "to"], fr: ["les", "des", "est", "une"], de: ["der", "und", "die", "das"], es: ["los", "del", "una", "por"], pt: ["não", "uma", "dos", "para"], it: ["che", "della", "sono", "gli"] }).map(([l, k]) => [l, k.reduce((a, x) => a + (w[x] || 0), 0)]).sort((a, b) => b[1] - a[1])[0][0];
}
const langName = (c) => { try { return new Intl.DisplayNames(["en"], { type: "language" }).of(c.replace("_", "-")); } catch { return c; } };
/** Long sentences are cut at commas or spaces: some browsers stop speaking after about 15 seconds. */
export function speakable(t, max = 220) {
  const r = [];
  while (t.length > max) { let k = Math.max(...[", ", "; ", ": ", " – "].map((x) => t.lastIndexOf(x, max - 1))); if (k < max * 0.4) k = t.lastIndexOf(" ", max); if (k < 20) k = max; r.push(t.slice(0, k + 1)); t = t.slice(k + 1).trimStart(); }
  if (t.trim()) r.push(t); return r;
}
const read = { mount(root) {
  const S = window.speechSynthesis;
  let parts = [], at = 0, on = false, run = 0, key = "", voices = [], keep;
  const rd = reader((x, o, p) => { halt(); parts = []; text.replaceChildren(); body.hidden = foot.hidden = true; return readDoc(x, p, o); }), said = el("p.note", { hidden: true }), text = el("div.rdtext", { tabindex: "0", role: "region", "aria-label": "Text of the file" }), pos = el("span.small", { role: "status" });
  const sh = shell(root, { onfile: (x) => { said.hidden = true; rd.open(x); } });
  rd.done = async (f, t) => {
    rd.scans = t.scanned.length > 0; said.textContent = ocrNote(t, rd.langs); said.hidden = !said.textContent;
    const hash = new Uint8Array(await crypto.subtle.digest("SHA-256", f.bytes)); key = "pb-read-" + [...hash.slice(0, 8)].map((b) => b.toString(16).padStart(2, "0")).join("");
    draw(t); fill(guessLang(t.join(" "))); body.hidden = foot.hidden = false;
    at = Math.min(mem.get(key) || 0, parts.length - 1); show(false);
    if (at) toast(`Picking up where you stopped, on page ${parts[at].n}.`);
  };
  const lang = el("select", { "aria-label": "Language", onchange: () => fillVoices() }), voice = el("select", { "aria-label": "Voice", onchange: () => { note(); again(); } });
  const f = fields([{ id: "rate", label: "Speed", type: "range", min: 0.5, max: 3, step: 0.1, def: 1, unit: "×" }, { id: "online", label: "Also list online voices", type: "check", hint: "These send the text to the company that made your browser or device." }], (v, id) => { if (id === "online") fill(lang.value); else { clearTimeout(keep); keep = setTimeout(again, 300); } });
  const vn = el("p.note"), play = button("Read aloud", () => (on ? halt() : start()), "");
  const jump = el("select", { "aria-label": "Go to page", onchange: () => { const k = parts.findIndex((p) => p.n >= +jump.value); if (k >= 0) go(k); } });
  const row = (l, i) => { i.id = "r" + uid(); return el("div.fld.wide", {}, el("label", { for: i.id }, l), i); };
  const body = el("div", { hidden: true }, row("Language", lang), row("Voice", voice), f.box, vn);
  sh.step("Reading the file", rd.box, rd.meter, said);
  sh.step("Voice", body);
  const bar = el("div.tools.rdbar", {}, button("Back", () => go(at - 1), ".ghost.small", { "aria-label": "Previous sentence" }), button("Forward", () => go(at + 1), ".ghost.small", { "aria-label": "Next sentence" }), jump, button("From the start", () => { mem.set(key, null); go(0); }), pos);
  sh.step("Listen", bar, text, el("p.small", {}, "Press any sentence to read from there. Your place is kept in this browser, without the text."));
  const foot = el("section.step.run", { hidden: true }, el("p.acts", {}, play)); sh.plate.append(foot);
  function draw(t) {
    t.forEach((x, i) => {
      if (!x.trim()) return;
      text.append(el("h3", {}, `Page ${i + 1}`));
      for (const b of x.split(/\n{2,}/)) { const p = el("p", { dir: "auto" }); for (const s of b.includes("\t") ? b.split("\n").map((r) => r.replace(/\t/g, ", ")) : sentences(b)) { const k = parts.length, n = el("span", { onclick: () => { if (!getSelection().toString()) go(k, true); } }, s); parts.push({ s, n: i + 1, el: n }); p.append(n, " "); } text.append(p); }
    });
    jump.replaceChildren(...[...new Set(parts.map((p) => p.n))].map((n) => el("option", { value: String(n) }, `Page ${n}`)));
  }
  function fill(want) {
    voices = S ? S.getVoices().filter((v) => f.val.online || v.localService) : [];
    const ls = [...new Set(voices.map((v) => v.lang.split(/[-_]/)[0]))].sort((a, b) => langName(a).localeCompare(langName(b)));
    lang.replaceChildren(...ls.map((l) => el("option", { value: l, selected: l === want }, langName(l)))); lang.want = want; fillVoices();
  }
  function fillVoices() {
    const vs = voices.filter((v) => v.lang.split(/[-_]/)[0] === lang.value).sort((a, b) => b.localService - a.localService || b.default - a.default || (/IN$/.test(b.lang) - /IN$/.test(a.lang)));
    voice.replaceChildren(...vs.map((v) => el("option", { value: v.voiceURI }, `${v.name} (${v.lang}, ${v.localService ? "on this device" : "online"})`))); note(); again();
  }
  const chosen = () => voices.find((v) => v.voiceURI === voice.value);
  function note() {
    const v = chosen(); play.disabled = !v;
    const need = lang.want && ![...lang.options].some((o) => o.value === lang.want) ? ` The text looks like ${langName(lang.want)}, and no voice for it is listed.` : "";
    vn.textContent = !S ? "This browser cannot speak. Try Chrome, Edge or Safari." : !v ? "No voice is installed on this device. Add one in the system's speech or text-to-speech settings, or tick “Also list online voices”." : (v.localService ? "This voice runs on your device. The text is not sent anywhere." : "This is an online voice: your browser sends each sentence to the company that provides it. Pick a voice marked “on this device” to avoid that.") + need + " Voices come from your device and browser, so the list differs from one to the next.";
  }
  function show(scroll = true) {
    $$(".on", text).forEach((x) => x.classList.remove("on")); const p = parts[at]; if (!p) return;
    p.el.classList.add("on"); jump.value = String(p.n); pos.textContent = `Page ${p.n}, sentence ${at + 1} of ${parts.length}`; mem.set(key, at || null);
    if (scroll || !text.scrollTop) { const a = p.el.getBoundingClientRect(), b = text.getBoundingClientRect(); if (a.top < b.top + 20 || a.bottom > b.bottom - 40) text.scrollTop += a.top - b.top - b.height / 3; }
  }
  function halt() { on = false; run++; S?.cancel(); play.textContent = at ? "Continue" : "Read aloud"; }
  function start() { on = true; play.textContent = "Pause"; speak(); }
  const again = () => { if (on) { S.cancel(); speak(); } };
  function go(k, begin) { if (!parts.length) return; at = Math.max(0, Math.min(parts.length - 1, k)); show(); if (on) again(); else if (begin && !play.disabled) start(); }
  function speak() {
    const me = ++run, v = chosen(); if (!v) return halt();
    show(); const q = speakable(parts[at].s); let i = 0;
    const next = () => {
      if (me !== run) return;
      if (i >= q.length) { if (at < parts.length - 1) { at++; return speak(); } at = 0; mem.set(key, null); halt(); pos.textContent = "Finished"; return; }
      const u = new SpeechSynthesisUtterance(q[i++]); u.voice = v; u.lang = v.lang; u.rate = f.val.rate || 1; u.onend = next;
      u.onerror = (e) => { if (me !== run || /interrupted|canceled/.test(e.error)) return; halt(); toast(e.error === "not-allowed" ? "The browser blocked the sound. Press Read aloud again." : "This voice stopped with an error. Try another voice."); };
      speak.u = u; S.speak(u);
    };
    next();
  }
  S?.addEventListener?.("voiceschanged", () => { if (parts.length && !on) fill(lang.want); });
  addEventListener("pagehide", () => S?.cancel());
  note();
  return sh.dz;
} };

/* ---------- Word count ---------- */
const CJK = /[\u3040-\u30ff\u4e00-\u9fff\u0e00-\u0e7f]/;
export function wordsOf(t) {
  if (CJK.test(t) && Intl.Segmenter) { const whole = /(?:https?:\/\/|www\.)[!-~]+|[\w.+-]+@[\w.-]+|\d+(?:[/:-]\d+)+/g; return [...(t.match(whole) || []), ...new Intl.Segmenter(undefined, { granularity: "word" }).segment(t.replace(whole, " "))].flatMap((x) => (typeof x === "string" ? x : x.isWordLike ? x.segment : [])); }
  return t.match(COUNTED) || [];
}
const mins = (m) => { if (m < 1) return "under a minute"; m = Math.round(m); return m < 60 ? plural(m, "minute") : `${plural(Math.floor(m / 60), "hour")}${m % 60 ? " " + plural(m % 60, "minute") : ""}`; };
const count = { accept: ".pdf", action: "Count words",
  opts: [{ id: "range", label: "Pages", type: "text", placeholder: "All pages", hint: "Example: 1-5, 8, 12-last", pick: true }, ...ocrOpts(), { id: "wpm", label: "Reading speed", type: "number", def: 230, min: 50, max: 1000, hint: "Words a minute" }, { id: "spm", label: "Speaking speed", type: "number", def: 140, min: 50, max: 400, hint: "Words a minute" }, { id: "common", label: "Leave common words out of the top list", type: "check", def: true, hint: "Works for English and Hindi." }],
  async run({ files, opts, progress }) {
    keepLang(opts.langs); const rows = [], per = [], scan = [], left = []; const top = new Map();
    for (const [k, f] of files.entries()) {
      const t = await plainText(f, (p, s) => progress((k + p) / files.length, s), { ocr: opts.ocr, langs: opts.langs }); scan.push(...t.scanned); left.push(...t.needs); let w = 0, c = 0, cs = 0, sn = 0, pa = 0;
      const ix = [...new Set(pages(opts.range, t.length))];
      for (const i of ix) {
        const x = t[i].replace(/\s+/g, " ").trim(), ws = wordsOf(t[i]), chars = [...x].length, ns = [...x.replace(/ /g, "")].length;
        for (const y of ws) { const l = y.toLowerCase(); if (/^[\d.,\-]+$/.test(l) || (opts.common && isStop(l))) continue; top.set(l, (top.get(l) || 0) + 1); }
        w += ws.length; c += chars; cs += ns; sn += sentences(t[i]).length; pa += t[i].split(/\n{2,}/).filter((b) => b.trim()).length;
        per.push({ f: f.name, n: i + 1, w: ws.length, c: chars, ns });
      }
      rows.push({ f: f.name, p: ix.length, w, c, cs, sn, pa });
    }
    const s = (k) => rows.reduce((a, r) => a + r[k], 0), n = (x) => x.toLocaleString("en-IN"), W = s("w");
    if (!W) throw new UserError(opts.ocr === "off" ? "No text was found. If this is a scan, turn on OCR." : "No text was found, not even with OCR.");
    const tops = [...top.entries()].sort((a, b) => b[1] - a[1]).slice(0, 20), empty = per.filter((p) => !p.w).length;
    const table = (h, b) => el("table.t", {}, el("thead", {}, el("tr", {}, h.map((x) => el("th", { scope: "col" }, x)))), el("tbody", {}, b.map((r) => el("tr", {}, r.map((x) => el("td", {}, String(x)))))));
    const html = el("div", {}, el("dl.stnums", {}, [["Words", n(W)], ["Characters", n(s("c"))], ["Characters without spaces", n(s("cs"))], ["Pages", n(s("p"))], ["Sentences", n(s("sn"))], ["Paragraphs", n(s("pa"))], ["Reading time", mins(W / (opts.wpm || 230))], ["Speaking time", mins(W / (opts.spm || 140))]].map(([a, b]) => el("div", {}, el("dt", {}, a), el("dd", {}, b)))),
      files.length > 1 && table(["File", "Pages", "Words", "Characters"], rows.map((r) => [r.f, n(r.p), n(r.w), n(r.c)])),
      el("h3", {}, "Most used words"), el("ol.sttop", {}, tops.map(([a, b]) => el("li", {}, el("b", {}, a), el("i", { style: { width: Math.max(2, (b / tops[0][1]) * 100) + "%" } }), el("span", {}, n(b))))),
      el("details", {}, el("summary", {}, "Every page"), table(files.length > 1 ? ["File", "Page", "Words", "Characters"] : ["Page", "Words", "Characters"], per.slice(0, 2000).map((p) => [...(files.length > 1 ? [p.f] : []), p.n, n(p.w), n(p.c)]))));
    const q = (x) => `"${String(x).replace(/^(?=\s*[=+@-])/, "'").replace(/"/g, '""')}"`;
    return { html, note: [scan.length && `${plural(scan.length, "scanned page")} read with OCR, so the count there is close but not exact.`, left.length && `${plural(left.length, "scanned page")} left out: turn on OCR to count them.`, !left.length && empty && `${plural(empty, "page")} had no text.`, "Headers, footers and page numbers are counted too."].filter(Boolean).join(" "),
      outs: [out((files.length > 1 ? "word-count" : stem(files[0].name) + "-word-count") + ".csv", "\ufeff" + ["File,Page,Words,Characters,Characters without spaces", ...per.map((p) => [q(p.f), p.n, p.w, p.c, p.ns].join(",")), ...rows.map((r) => [q(r.f), "Total", r.w, r.c, r.cs].join(",")), "", "Word,Count", ...[...top.entries()].sort((a, b) => b[1] - a[1]).slice(0, 500).map(([a, b]) => `${q(a)},${b}`)].join("\r\n"))] };
  } };

/* ---------- Reader ---------- */
const view = { mount(root) {
  let f, d, k = 1, rot = 0, fit = "width", cur = 1, pgs = [], hits = [], hit = -1, gen = 0, texts = [], night = false;
  const sh = shell(root, { onfile: open }), scr = el("div.vwscr", { tabindex: "0", role: "region", "aria-label": "Pages" }), side = el("div.vwside", { hidden: true });
  const num = el("input", { type: "number", min: "1", value: "1", "aria-label": "Page number", onchange: () => goto(+num.value) }), of = el("span"), pct = el("span.vwpct", { role: "status" });
  const find = el("input", { type: "search", placeholder: "Search", "aria-label": "Search in the file", onkeydown: (e) => { if (e.key === "Enter") { e.preventDefault(); find.last === find.value.trim() && hits.length ? step(e.shiftKey ? -1 : 1) : search(); } if (e.key === "Escape") { find.value = ""; search(); } } }), fnote = el("span.small", { role: "status" });
  const ib = (t, label, on, at) => el("button.ib", { type: "button", "aria-label": label, title: label, onclick: on, ...at }, t);
  const press = (b, v) => b.setAttribute("aria-pressed", String(v));
  const thumbs = button("Pages", () => { side.hidden = !side.hidden; press(thumbs, !side.hidden); if (fit) layout(); drawSide(); }, ".ghost.small", { "aria-pressed": "false" });
  const nb = button("Night", () => { night = !night; press(nb, night); box.classList.toggle("night", night); }, ".ghost.small", { "aria-pressed": "false" });
  const fs = button("Full screen", async () => { try { if (document.fullscreenElement) await document.exitFullscreen(); else await box.requestFullscreen(); } catch { box.classList.toggle("fill"); layout(); } });
  const ab = button("Add up numbers", () => sum(!adding), ".ghost.small.aubtn", { "aria-pressed": "false" });
  const bar = el("div.tools", {}, thumbs, ib("‹", "Previous page", () => goto(cur - 1)), num, of, ib("›", "Next page", () => goto(cur + 1)), el("span.sep"), ib("−", "Zoom out", () => zoom(1 / 1.2)), pct, ib("+", "Zoom in", () => zoom(1.2)), button("Fit width", () => { fit = "width"; layout(); }), button("Fit page", () => { fit = "page"; layout(); }), ib("↻", "Turn pages", () => { rot = (rot + 90) % 360; layout(); if (!side.hidden) drawSide(true); }), el("span.sep"), ab, nb, fs, button("Print", print));
  const bar2 = el("div.tools.vwfind", {}, find, button("Find", () => search()), ib("↑", "Previous match", () => step(-1)), ib("↓", "Next match", () => step(1)), fnote);
  const lg = langSelect({ "aria-label": "Language of the scan", style: { minHeight: "44px" }, onchange: () => { lg.used = true; keepLang(lg.value); } }), ocrSay = el("span.small"), ocrBox = el("div.tools.vwfind", { hidden: true }, ocrSay, lg, button("Read them with OCR and search", () => { scans = true; texts = []; ocrBox.hidden = true; gen2++; search(); }));
  const box = el("div.vw", { hidden: true }, bar, bar2, ocrBox, el("div.vwbody", {}, side, scr)), m = meter();
  sh.plate.append(m.box, box);
  const rf = reading({ box, langs: lg, night: () => nb.click(), start: () => (adding ? "no" : easy() ? "easy" : ""), at: () => { const p = pgs[cur - 1]; return [cur, Math.max(0, (scr.scrollTop - p.el.offsetTop) / (p.el.offsetHeight || 1))]; }, go: (n, y) => { layout(); goto(n); scr.scrollTop += y * pgs[cur - 1].el.offsetHeight; } });
  bar.prepend(rf.button, rf.more);
  /* Add up numbers: its code comes only when asked for. /view-pdf/#sum asks for it at once. */
  let adding = false, add, coming;
  async function sum(on) {
    adding = on; press(ab, on); if (!on) return add?.stop(); if (!d) return;
    try { add = await (coming ||= import("./addup.js").then((m) => m.addup({ box, scr, langs: lg, textOf, goto, layout, at: () => ({ d, pgs, rot, cur, scans }), leave: () => { sum(false); ab.focus(); } }))); } catch (e) { console.warn(e); coming = null; if (adding) sum(false); return m.fail(new UserError("Add up numbers did not load. Check your connection and press it again.")); }
    if (adding) add.start();
  }
  /* /view-pdf/#easy opens the file in the reading view with the easy settings. */
  const easy = () => location.hash === "#easy" || $("#tool")?.dataset.preset === "easy"; if (easy()) sh.info.textContent = "Open the PDF. Its text then comes with more space and a calm background.";
  const page = $("#tool")?.dataset.preset === "sum", asked = (e) => { if ((location.hash === "#sum" || (page && !e)) && !adding) { if (!d) sh.info.textContent = "Open the PDF, then draw a box round the numbers to add."; sum(true); } }; asked(); addEventListener("hashchange", asked);
  const fill = (p, ...l) => { for (const n of [...p.el.children]) if (!n.matches(".aulay")) n.remove(); p.el.prepend(...l); };
  const seen = new IntersectionObserver((es) => { for (const e of es) { const p = pgs[e.target.i]; if (p) { p.near = e.isIntersecting; e.isIntersecting ? paint(p) : drop(p); } } }, { root: scr, rootMargin: "120% 0px" });
  const seenT = new IntersectionObserver((es) => { for (const e of es) if (e.isIntersecting && !e.target.done) { e.target.done = true; thumb(e.target); } }, { root: side, rootMargin: "300px" });
  async function open(x) {
    const g = ++gen; m.set(0.2, "Opening…"); const old = d;
    try { const nd = await openJs(x.bytes); if (g !== gen) return; f = x; d = nd; old?.loadingTask.destroy(); } catch (e) { return m.fail(e); }
    add?.reset(); pgs = []; texts = []; scans = false; odd.clear(); ocrBox.hidden = true; hits = []; hit = -1; rot = 0; cur = 1; fit = "width"; fnote.textContent = ""; find.value = ""; scr.replaceChildren(); side.replaceChildren(); seen.disconnect(); seenT.disconnect();
    const one = await d.getPage(1); of.textContent = `of ${d.numPages}`; num.max = String(d.numPages);
    const base = one.view, vis = one.rotate % 180;
    for (let i = 0; i < d.numPages; i++) { const n = el("div.vwpg", { "aria-label": `Page ${i + 1}` }); n.i = i; pgs.push({ i, el: n, w: vis ? base[3] - base[1] : base[2] - base[0], h: vis ? base[2] - base[0] : base[3] - base[1], r: 0 }); scr.append(n); }
    rf.open(d, x); box.hidden = false; m.done(); layout(); pgs.forEach((p) => seen.observe(p.el)); num.value = "1"; scr.scrollTop = 0; if (adding) sum(true);
    for (const p of pgs) { if (g !== gen) return; if (p.pg) continue; const pg = p.pg = await d.getPage(p.i + 1).catch(() => null); if (!pg) continue; const v = pg.getViewport({ scale: 1 }); if (Math.abs(v.width - p.w) > 1 || Math.abs(v.height - p.h) > 1) { p.w = v.width; p.h = v.height; place(p); } if (p.i % 40 === 39) await new Promise((r) => setTimeout(r)); }
    if (!side.hidden) drawSide(true);
  }
  const dims = (p) => (rot % 180 ? [p.h, p.w] : [p.w, p.h]);
  const place = (p) => { const [w, h] = dims(p); p.el.style.width = w * k + "px"; p.el.style.height = h * k + "px"; };
  function layout() {
    if (!pgs.length) return;
    const p0 = pgs[cur - 1], top = p0.el.offsetTop, frac = (scr.scrollTop - top) / (p0.el.offsetHeight || 1);
    const [w, h] = dims(p0); if (fit) k = Math.max(0.1, fit === "width" ? Math.min(3, (scr.clientWidth - 24) / w) : Math.min((scr.clientWidth - 24) / w, (scr.clientHeight - 24) / h));
    pct.textContent = Math.round(k * 100) + "%"; pgs.forEach(place); gen2++;
    scr.scrollTop = p0.el.offsetTop + frac * p0.el.offsetHeight;
    for (const p of pgs) { if (p.near) paint(p); }
    add?.draw();
  }
  let gen2 = 0, wait, scans = false; const odd = new Map(); // pages whose letters are not what they look like
  const zoom = (x) => { fit = null; k = Math.min(6, Math.max(0.15, k * x)); layout(); };
  function drop(p) { const c = p.el.querySelector("canvas"); if (c) c.width = 0; p.g = -1; fill(p); p.tl = null; p.pg?.cleanup(); }
  async function paint(p) {
    if (p.g === gen2 && p.el.firstChild && !p.el.firstChild.matches(".aulay")) return; const g = (p.g = gen2);
    await new Promise((r) => setTimeout(r, 60)); if (p.g !== g || !p.near) return;
    try {
      const pg = (p.pg ||= await d.getPage(p.i + 1)), R = (pg.rotate + rot) % 360, vp = pg.getViewport({ scale: k, rotation: R });
      const c = await render(pg, { scale: k * Math.min(2.5, devicePixelRatio || 1), rotation: R, max: 12e6 }); if (p.g !== g || !p.near) return;
      const t = await textOf(p.i); if (p.g !== g) return;
      const tl = el("div.vwtl"); for (const [j, x] of t.its.entries()) { if (!x.s.trim()) continue; const q = spot(t, x, vp), n = el("span", { style: { fontSize: q.size + "px", fontFamily: FF[x.fam] || FF.sans, transform: `translate(${q.x}px,${q.y}px) rotate(${q.a}deg) translateY(-.86em) scaleX(${q.w / (wide(x.s, x.fam) * q.size) || 1})` } }, x.s + (t.scanned && !x.eol ? glue(x.s, t.its[j + 1]?.s || "") : "")); tl.append(n); if (x.eol) tl.append(el("br")); }
      p.vp = vp; p.tl = tl; const links = el("div.vwlinks");
      for (const a of await pg.getAnnotations().catch(() => [])) if (a.subtype === "Link" && (a.url || a.dest)) { const r = viewRect(vp, a.rect), st = { left: r[0] + "px", top: r[1] + "px", width: r[2] + "px", height: r[3] + "px" }; links.append(a.url ? el("a", { href: a.url, target: "_blank", rel: "noopener noreferrer", title: a.url, "aria-label": a.url, style: st }) : el("a", { href: "#", "aria-label": "Link inside the file", style: st, onclick: async (e) => { e.preventDefault(); const ds = typeof a.dest === "string" ? await d.getDestination(a.dest) : a.dest; if (ds?.[0]) goto((await d.getPageIndex(ds[0]).catch(() => ds[0])) + 1); } })); }
      if (p.g !== g) return;
      fill(p, c, el("div.vwhl"), tl, links); mark(p);
    } catch (e) { if (p.g === g) { console.warn(e); fill(p, el("p.bad", {}, `Page ${p.i + 1} could not be drawn.`)); } }
  }
  scr.addEventListener("scroll", () => { clearTimeout(wait); wait = setTimeout(() => { const y = scr.scrollTop + scr.clientHeight / 3; let n = 1; for (const p of pgs) { if (p.el.offsetTop <= y) n = p.i + 1; else break; } setCur(n); }, 60); });
  function setCur(n) { cur = n; if (document.activeElement !== num) num.value = String(n); for (const x of side.children) x.setAttribute("aria-current", x.i === n - 1 ? "page" : "false"); if (!side.hidden) { const t = side.children[n - 1]; if (t && (t.offsetTop < side.scrollTop || t.offsetTop + t.offsetHeight > side.scrollTop + side.clientHeight)) side.scrollTop = t.offsetTop - 40; } }
  function goto(n) { if (!pgs.length) return; n = Math.max(1, Math.min(pgs.length, Math.round(n) || 1)); scr.scrollTop = pgs[n - 1].el.offsetTop - 8; setCur(n); num.value = String(n); }
  function drawSide(force) {
    if (side.hidden || (!force && side.childNodes.length)) return; seenT.disconnect();
    side.replaceChildren(...pgs.map((p) => { const [w, h] = dims(p), b = el("button", { type: "button", "aria-label": `Go to page ${p.i + 1}`, "aria-current": p.i === cur - 1 ? "page" : "false", onclick: () => goto(p.i + 1) }, el("span", { style: { aspectRatio: `${w}/${h}` } }), el("small", {}, String(p.i + 1))); b.i = p.i; seenT.observe(b); return b; }));
  }
  async function thumb(b) { const pg = await d.getPage(b.i + 1), c = await render(pg, { width: 180, rotation: (pg.rotate + rot) % 360 }); b.firstChild.replaceChildren(c); }
  /* text of a page: for the invisible layer that makes words selectable, and for search. A match maps back to the pieces it runs through. */
  const FF = { sans: "Arial, sans-serif", serif: "'Times New Roman', serif", mono: "'Courier New', monospace" }, ruler = document.createElement("canvas").getContext("2d"), wide = (s, fam) => { ruler.font = `100px ${FF[fam] || FF.sans}`; return ruler.measureText(s).width / 100; };
  function textOf(i) {
    return (texts[i] ||= (async () => {
      const r = scans ? await readPage(await d.getPage(i + 1), { ocr: odd.has(i) ? "always" : "auto", langs: lg.value, onProgress: (x) => (fnote.textContent = `Reading page ${i + 1} with OCR, ${Math.round(x * 100)}%`) }) : await d.getPage(i + 1).then(async (pg) => ({ ...(await items(pg)), page: pg }));
      let s = ""; const at = []; r.items.forEach((x, k) => { at.push(s.length); s += x.s + (x.eol || r.scanned ? glue(x.s, r.items[k + 1]?.s || "") : ""); });
      const j = join(r.items, r.scanned); return { its: r.items, s: s.toLowerCase(), at, j, fs: forms(j.s, r.items, j.at), vp: r.page.getViewport({ scale: 1 }), scanned: r.scanned, page: r.page };
    })());
  }
  /** Where a piece of text sits in the current view, which may be zoomed or turned. */
  function spot(t, x, vp) { const p = vp.convertToViewportPoint(...t.vp.convertToPdfPoint(x.x, x.y)); return { x: p[0], y: p[1], a: x.ang + vp.rotation - t.vp.rotation, size: x.size * vp.scale, w: x.w * vp.scale }; }
  /** [1, 3, 4, 5] -> "Pages 1 and 3 to 5" */
  function named(l) {
    const r = []; for (let i = 0, j; i < l.length; i = j + 1) { j = i; while (l[j + 1] === l[j] + 1) j++; r.push(j > i + 1 ? `${l[i]} to ${l[j]}` : l.slice(i, j + 1).join(" and ")); }
    return (l.length === 1 ? "Page " : "Pages ") + (r.length > 6 ? r.slice(0, 5).join(", ") + ` and ${r.length - 5} more groups` : r.length > 1 ? r.slice(0, -1).join(", ") + (/and/.test(r.at(-1)) ? ", " : " and ") + r.at(-1) : r[0]);
  }
  async function search() {
    const q = find.value.trim().toLowerCase(), g = gen; find.last = find.value.trim(); hits = []; hit = -1; ocrBox.hidden = true;
    if (!q || !d) { fnote.textContent = ""; return pgs.forEach(mark); }
    // The letters just as they were typed, and then every form that find.js knows. Where only the first finds something it counts as well.
    const re = new RegExp(q.split(/\s+/).map((x) => x.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")).join("\\s+"), "g"), want = wantedIn(find.last), sc = scans, like = [], shut = []; let any = 0, blank = 0, some = "", late = performance.now();
    for (let i = 0; i < pgs.length; i++) {
      const t = await textOf(i); if (g !== gen || find.last.toLowerCase() !== q || sc !== scans) return;
      if (t.odd == null) { t.odd = t.scanned ? "" : await hidden(t.page, t.its).catch(() => ""); if (g !== gen || find.last.toLowerCase() !== q || sc !== scans) return; if (t.odd) odd.set(i, t.odd); }
      any += t.s.trim().length; if (!t.s.trim()) blank++; if (!t.s.trim() || t.odd) shut.push(i + 1); if (some.length < 20000) some += t.j.s + "\n";
      const got = want ? seek(t.fs, want) : [], plain = [...t.s.matchAll(re)], sure = got.filter((h) => !h.like).length;
      const old = plain.map((x) => { const to = (p, end) => { let k = 0; while (k + 1 < t.at.length && t.at[k + 1] < p + (end ? 0 : 1)) k++; return t.j.at[k] + Math.min(p - t.at[k], t.its[k].s.length); }, a = to(x.index), b = to(x.index + x[0].length, true); return { p: [[a, Math.max(b, a + 1)]] }; }).filter((h) => !got.some((x) => !x.like && meet(x, h)));
      const here = !old.length ? got : got.filter((x) => !x.like || !old.some((h) => meet(x, h))).concat(old).sort((x, y) => parts(x)[0][0] - parts(y)[0][0]);
      for (const h of here) (h.like ? like : hits).push({ i, h, like: h.like });
      if (i % 20 === 19) fnote.textContent = `Searching page ${i + 1}…`; if (performance.now() - late > 40) { await new Promise((r) => setTimeout(r)); late = performance.now(); if (g !== gen || find.last.toLowerCase() !== q || sc !== scans) return; }
    }
    hits.like = like.length; hits.push(...like); pgs.forEach(mark);
    if (!scans && shut.length) {
      ocrSay.textContent = !odd.size ? "Some pages are scans." : `The words ${odd.size === pgs.length ? "in this file" : `on ${named([...odd.keys()].map((i) => i + 1)).replace("P", "p")}`} are stored in a way that cannot be searched.${blank ? " Some pages are scans." : ""} Read the pages from their picture?`;
      if (!lg.used && ([...odd.values()].includes("old") || (odd.size && /[\u0900-\u097F]/.test(some))) && !/\bhin\b/.test(lg.value)) { const o = [...lg.options].find((x) => /\bhin\b/.test(x.value)); if (o) lg.value = o.value; }
      ocrBox.hidden = false;
    }
    if (!hits.length) {
      const far = latin(find.last) && lettersOf(some);
      return void (fnote.textContent = !any ? (scans ? "OCR found no text either." : "This file has no text to search. It may be a scan.") : (shut.length === pgs.length ? "Nothing could be searched." : shut.length ? `No match in the pages that can be read. ${named(shut)} cannot be searched.` : "No match") + (far ? `${shut.length ? "" : "."} This file is in ${far}. Try the word in ${far} letters.` : ""));
    }
    hit = Math.max(0, hits.findIndex((h) => !h.like && h.i >= cur - 1)); show();
  }
  const step = (n) => { if (!hits.length) return search(); hit = (hit + n + hits.length) % hits.length; show(); };
  async function show() {
    const h = hits[hit]; fnote.textContent = `${hit + 1} of ${hits.like ? hits.length : plural(hits.length, "match").replace("matchs", "matches")}, page ${h.i + 1}${h.like ? ", a little different" : ""}${hits.like ? `. ${counted(hits.length - hits.like, hits.like)}` : ""}`;
    const p = pgs[h.i]; if (!p.tl) goto(h.i + 1);
    for (let t = 0; t < 60 && !p.tl; t++) await new Promise((r) => setTimeout(r, 50));
    await Promise.all(pgs.map(mark)); const b = p.el.querySelector(".vwhl .now"); if (!b) return;
    // On a phone the keyboard covers the lower half: the match goes into the upper third of what is left to see.
    const v = window.visualViewport, low = v ? v.offsetTop + v.height : innerHeight, top = () => scr.getBoundingClientRect().top;
    if (innerWidth <= 640 && !document.fullscreenElement && low - top() < (v?.height || innerHeight) * 0.45) scrollBy(0, bar2.getBoundingClientRect().top - (v?.offsetTop || 0) - 8);
    const y = top(), end = innerWidth <= 640 ? low : Infinity; scr.scrollTop += b.getBoundingClientRect().top - y - Math.max(20, Math.min(scr.clientHeight, end - y) / 3);
  }
  async function mark(p) {
    const lay = p.el.querySelector(".vwhl"); if (!lay || !p.tl) return; const mine = hits.map((h, n) => [h, n]).filter(([h]) => h.i === p.i); if (!mine.length) return lay.replaceChildren();
    const t = await textOf(p.i), l = [];
    for (const [{ h }, n] of mine) for (const [from, to] of parts(h).map(([a, b]) => whole(t.j.s, a, b))) for (let j = 0; j < t.j.at.length && t.j.at[j] < to; j++) {
      const x = t.its[j], a = Math.max(0, from - t.j.at[j]), b = Math.min(to - t.j.at[j], x.s.length); if (b <= a) continue;
      const q = spot(t, x, p.vp), [x0, x1] = share(x.s, a, b, (s) => wide(s, x.fam)).map((v) => v * q.w);
      l.push(el("i" + (n === hit ? ".now" : ""), { style: { width: x1 - x0 + "px", height: q.size * 1.15 + "px", transform: `translate(${q.x}px,${q.y}px) rotate(${q.a}deg) translate(${x0}px,${-q.size * 0.9}px)` } }));
    }
    lay.replaceChildren(...l);
  }
  function print() {
    const u = URL.createObjectURL(new Blob([f.bytes], { type: "application/pdf" })), fr = el("iframe", { src: u, title: "Print", style: { position: "fixed", right: 0, bottom: 0, width: "1px", height: "1px", border: 0, opacity: 0 } });
    if (navigator.pdfViewerEnabled === false || /Android|iPhone|iPad/i.test(navigator.userAgent) || (navigator.maxTouchPoints > 1 && /Macintosh/.test(navigator.userAgent))) { window.open(u, "_blank"); return toast("The file is open in a new tab. Print it from there."); }
    fr.onload = () => setTimeout(() => { try { fr.contentWindow.focus(); fr.contentWindow.print(); } catch { window.open(u, "_blank"); } }, 300);
    document.body.append(fr); setTimeout(() => { fr.remove(); URL.revokeObjectURL(u); }, 600000);
  }
  document.addEventListener("fullscreenchange", () => { fs.textContent = document.fullscreenElement === box ? "Leave full screen" : "Full screen"; if (!rf.on) layout(); });
  let rz; new ResizeObserver(() => { clearTimeout(rz); rz = setTimeout(() => fit && !rf.on && layout(), 150); }).observe(box);
  scr.addEventListener("keydown", (e) => { const a = { ArrowRight: () => goto(cur + 1), ArrowLeft: () => goto(cur - 1), Home: () => goto(1), End: () => goto(pgs.length), "+": () => zoom(1.2), "=": () => zoom(1.2), "-": () => zoom(1 / 1.2) }[e.key]; if (a && !e.ctrlKey && !e.metaKey) { e.preventDefault(); a(); } });
  scr.addEventListener("wheel", (e) => { if (e.ctrlKey) { e.preventDefault(); zoom(e.deltaY < 0 ? 1.1 : 1 / 1.1); } }, { passive: false });
  return sh.dz;
} };
export default { "read-pdf-aloud": read, "pdf-word-count": count, "view-pdf": view };
