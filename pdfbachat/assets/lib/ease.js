// Easier to read: letter and line spacing, a coloured background and one line at a time, for the reading view in reflow.js. The choices belong to the person and are kept as pb-ease.
import { el, UserError, download, out, pages, plural, shape, size, stem, uid } from "./core.js";
import { dialog, meter, toDesk } from "./ui.js";
import { button } from "./kit.js";

const KEY = "pb-ease", LETTERS = [0, 0.03, 0.06, 0.09, 0.12, 0.16], LINES = [1.4, 1.6, 1.8, 2, 2.3, 2.6], PLAIN = { l: 0, h: 1, bg: "", one: false, short: false, font: false };
/** Backgrounds: name, paper, ink, quieter ink. The same colours go into the PDF. */
export const TINTS = { white: ["White", "#FFFFFF", "#1B1B1B", "#595959"], cream: ["Cream", "#FBF3DC", "#211C10", "#5C543F"], blue: ["Pale blue", "#E1EDFA", "#101E2C", "#46566A"], green: ["Pale green", "#E1F1E3", "#122217", "#48594C"], night: ["Night", "#14120F", "#DDD6C8", "#ADA594"] };
/** Writing whose letters touch or stack. A gap inside a word would break it, so only the space between words grows. */
const JOIN = "\\p{sc=Arab}\\p{sc=Syrc}\\p{sc=Mong}\\p{sc=Nkoo}\\p{sc=Adlm}\\p{sc=Rohg}\\p{sc=Mand}\\p{sc=Deva}\\p{sc=Beng}\\p{sc=Guru}\\p{sc=Gujr}\\p{sc=Orya}\\p{sc=Taml}\\p{sc=Telu}\\p{sc=Knda}\\p{sc=Mlym}\\p{sc=Sinh}\\p{sc=Tibt}\\p{sc=Khmr}\\p{sc=Mymr}";
const JOINED = new RegExp(`([${JOIN}](?:[${JOIN}\\p{M}\\p{P}\\p{Nd}\\s\\u200c\\u200d]*[${JOIN}\\p{M}\\u200c\\u200d])?\\s*)`, "u");
/** Text as a node, with joined writing marked. */
export function spaced(t) {
  const l = t.split(JOINED); if (l.length < 2) return document.createTextNode(t);
  const f = document.createDocumentFragment(); l.forEach((s, i) => s && f.append(i % 2 ? el("span.ezj", {}, s) : s)); return f;
}
const paper = () => { try { return /^(US|CA)$/.test(new Intl.Locale(navigator.language).region || "") && /^America\/|^Pacific\/Honolulu/.test(Intl.DateTimeFormat().resolvedOptions().timeZone) ? "letter" : "a4"; } catch { return "a4"; } };
const TEXT = "h2,h3,h4,p";

/**
 * o: {box, wrap, sc, bar, said, night(), secs(), make(section), note(), hold(), save(), still(y): scroll without it counting as the reader's own, resize(-1|1), canSize(-1|1), size(), file(), sheet(i): one page as html}
 */
export function ease(o) {
  const { sc, wrap, box, bar } = o; let v = { ...PLAIN }, cur = null, stamp = 1, moving = false, ahead = 0, nightDone = false, from = 0, job = false;
  try { const s = JSON.parse(localStorage.getItem(KEY)); if (s && typeof s === "object") v = { ...PLAIN, ...s, l: LETTERS[s.l] != null ? s.l : 0, h: LINES[s.h] ? s.h : 1, bg: TINTS[s.bg] ? s.bg : "" }; } catch {}
  const keep = () => { try { Object.keys(v).some((k) => v[k] !== PLAIN[k] && v[k]) || v.h !== 1 ? localStorage.setItem(KEY, JSON.stringify(v)) : localStorage.removeItem(KEY); } catch {} };
  const isNight = () => box.classList.contains("night"), wide = () => matchMedia("(min-width:900px)").matches, on = () => !!(v.l || v.h !== 1 || v.bg || v.one || v.short || v.font);

  /* ---------- The panel ---------- */
  const stepper = (label, less, more) => { const val = el("output"), id = "ez-" + uid(), a = el("button.ib", { type: "button", "aria-label": `${label}: less`, onclick: () => less() }, "−"), b = el("button.ib", { type: "button", "aria-label": `${label}: more`, onclick: () => more() }, "+"); return { box: el("div.ezrow", { role: "group", "aria-labelledby": id }, el("span", { id }, label), a, val, b), set(t, low, high) { val.textContent = t; for (const [n, x, other] of [[a, low, b], [b, high, a]]) { if (x && document.activeElement === n) other.focus(); n.disabled = x; } } }; };
  const step = (k, d, l) => { const n = v[k] + d; if (l[n] != null) put({ [k]: n }); };
  const sL = stepper("Space between letters", () => step("l", -1, LETTERS), () => step("l", 1, LETTERS)), sH = stepper("Space between lines", () => step("h", -1, LINES), () => step("h", 1, LINES)), sZ = stepper("Size of the text", () => o.resize(-1), () => o.resize(1));
  const swatch = Object.entries(TINTS).map(([k, [name, bg, ink]]) => { const b = el("button.ezsw", { type: "button", onclick: () => tint(k) }, el("i", { "aria-hidden": "true", style: { background: bg, color: ink } }, "Aa"), name); b.k = k; return b; });
  const tick = (label, k, more) => { const c = el("input", { type: "checkbox", onchange: () => { put({ [k]: c.checked }); more?.(c.checked); } }); return { c, box: el("label.ezck", {}, c, el("span", {}, label)) }; };
  const one = tick("One line at a time", "one", (y) => { if (y) begin(); else { cur = null; mask(); } o.said.textContent = y ? "One line at a time is on" : "All lines are clear"; }), short = tick("Short lines, about 55 letters", "short"), font = tick("Plain letters", "font");
  const how = el("p.small", { hidden: true }, "Tap a line, scroll, or use the arrow keys to go on."), joint = el("p.small", { hidden: true }, "In Hindi, Arabic and other joined writing only the space between words grows."), m = meter({ stop: true }), made = el("div.ezout", { role: "status" });
  const calm = button("Try a calm setting", () => { if (isNight()) o.night(); put({ l: 2, h: 2, bg: "cream", short: true }); o.said.textContent = "Wider letters, more space between lines, cream background, short lines"; }, ""), back = button("Back to normal", () => { if (isNight()) o.night(); cur = null; put({ ...PLAIN }); o.resize(0); o.said.textContent = "The usual look is back"; }, ".ghost");
  const print = button("Print it like this", ask, ".ghost"), shut = el("button.ib", { type: "button", "aria-label": "Close these settings", title: "Close", onclick: () => close(true) }, "×");
  const panel = el("div.ezp", { hidden: true, role: "region", "aria-label": "Easier to read" }, el("div.eztop", {}, el("h2", {}, "Easier to read"), shut), el("div.ezgo", {}, calm, back), sL.box, joint, sH.box, el("div.ezbg", { role: "group", "aria-label": "Background" }, el("span", {}, "Background"), el("div", {}, swatch)), one.box, how, el("details.plus", {}, el("summary", {}, "More ways to adjust"), sZ.box, short.box, font.box, el("p.small", {}, "Plain letters come from the fonts on your device.")), el("div.ezgo", {}, print), m.box, made, el("p.small", {}, "People differ. Try and keep what helps. Your choices stay on this device. The file is not changed."));
  const open = button("Easier to read", () => (panel.hidden ? show() : close(true)), ".ghost.small.ezbtn", { "aria-expanded": "false" });
  const prev = button("Line back", () => go(-1), ".ghost.small"), next = button("Next line", () => go(1), ".ghost.small"), steps = el("div.ezsteps", { role: "group", "aria-label": "One line at a time", hidden: true }, prev, next);
  wrap.append(panel); bar.append(steps);
  function show(quiet) { panel.hidden = false; panel.scrollTop = 0; wrap.classList.add("ezo"); open.setAttribute("aria-expanded", "true"); from = sc.scrollTop; paint(); stamp++; if (!quiet) calm.focus({ preventScroll: true }); if (v.one) settle(); }
  function close(focus) { if (panel.hidden) return; panel.hidden = true; wrap.classList.remove("ezo"); open.setAttribute("aria-expanded", "false"); stamp++; bar.classList.remove("off"); if (focus) open.focus({ preventScroll: true }); if (v.one) settle(); }
  function tint(k) { if (isNight() !== (k === "night")) o.night(); put({ bg: k }); }
  function put(x) { o.note(); Object.assign(v, x); made.replaceChildren(); apply(); o.hold(); keep(); o.save(); }
  /** The look, from the choices. */
  function apply() {
    stamp++; const l = LETTERS[v.l];
    for (const [k, x] of [["--ezl", l + "em"], ["--ezw", (l * 1.4).toFixed(3) + "em"], ["--ezj", (l * 3.2).toFixed(3) + "em"], ["--ezh", LINES[v.h]], ["--ezm", v.short ? `calc(48ch + ${(l * 55).toFixed(2)}em)` : "65ch"]]) sc.style.setProperty(k, x);
    for (const k in TINTS) wrap.classList.toggle("ez-" + k, v.bg === k && k !== "night" && !isNight()); wrap.classList.toggle("ezplain", v.font); wrap.classList.toggle("ez1", v.one); steps.hidden = !v.one; if (!v.one) { cur = null; glass.remove(); } paint();
  }
  function paint() {
    sL.set(v.l ? `${v.l} of ${LETTERS.length - 1}` : "Normal", !v.l, v.l === LETTERS.length - 1); sH.set(String(LINES[v.h]), !v.h, v.h === LINES.length - 1); sZ.set(String(o.size()), !o.canSize(-1), !o.canSize(1));
    const k = isNight() ? "night" : v.bg; swatch.forEach((b) => b.setAttribute("aria-pressed", String(b.k === k))); one.c.checked = v.one; short.c.checked = v.short; font.c.checked = v.font; how.hidden = !v.one; joint.hidden = !v.l || !sc.querySelector(".ezj"); back.disabled = !on() && !isNight() && !v.z;
  }

  /* ---------- Lines as they stand on the screen ---------- */
  const y0 = () => sc.getBoundingClientRect().top + sc.clientTop - sc.scrollTop;
  /** [{o: how many letters stand before it, y, y2}] of one part of the page. A picture or a note is one line. */
  function lines(n) {
    if (n.ezs === stamp && n.ezl.w === n.clientWidth) return n.ezl; const l = [], top = y0(), put = (r, at) => { if (!r.width && !r.height) return; const c = (r.top + r.bottom) / 2, p = l[l.length - 1]; if (p && Math.abs(c - p.c) < 0.6 * Math.max(r.height, p.h)) { if (r.height > p.h) { p.c = c; p.h = r.height; } } else if (!p || c > p.c) l.push({ o: at, c, h: r.height }); };
    if (n.matches(TEXT) && !n.classList.contains("rfnote")) {
      const w = document.createTreeWalker(n, NodeFilter.SHOW_TEXT), r = document.createRange(); let at = 0, t;
      while ((t = w.nextNode())) { for (const k of t.data.matchAll(/\S+/g)) { r.setStart(t, k.index); r.setEnd(t, k.index + k[0].length); const q = r.getClientRects(); if (q.length < 2) { if (q[0]) put(q[0], at + k.index); } else { let c = k.index; for (const ch of k[0]) { r.setStart(t, c); r.setEnd(t, c + ch.length); const b = r.getClientRects()[0]; if (b) put(b, at + c); c += ch.length; } } } at += t.length; }
      const lh = parseFloat(getComputedStyle(n).lineHeight) || 24; for (const x of l) { const h = Math.max(lh, x.h) / 2; x.y = x.c - top - h; x.y2 = x.c - top + h; }
    }
    if (!l.length) { const b = n.getBoundingClientRect(); l.push({ o: 0, y: b.top - top - 4, y2: b.bottom - top + 4 }); }
    // Kept from the top of its own part, so that it stays true when pages above grow.
    const base = n.getBoundingClientRect().top - top; for (const x of l) { x.y -= base; x.y2 -= base; } l.w = n.clientWidth; n.ezl = l; n.ezs = stamp; return l;
  }
  const kids = (i) => o.secs()[i]?.body.children || [], lineAt = (n, k) => { const l = lines(n); let j = l.length - 1; while (j > 0 && l[j].o > k) j--; return j; };
  const glass = el("div.ezglass", { "aria-hidden": "true" });
  /** Puts the clear window over the current line. -> its middle, or null */
  function mask() {
    const n = v.one && cur && kids(cur.i)[cur.b]; if (!n) { glass.remove(); return null; } if (!glass.isConnected) sc.append(glass);
    const l = lines(n)[lineAt(n, cur.o)], top = n.getBoundingClientRect().top - y0(); glass.style.top = top + l.y + "px"; glass.style.height = l.y2 - l.y + "px"; glass.dir = getComputedStyle(n).direction; glass.style.setProperty("--ezx", Math.max(0, o.secs()[cur.i].el.offsetLeft - 16) + "px"); return { mid: top + (l.y + l.y2) / 2, top: top + l.y, h: l.y2 - l.y };
  }
  const free = () => sc.clientHeight - (!wide() && !panel.hidden ? panel.offsetHeight : bar.classList.contains("off") ? 0 : bar.offsetHeight);
  /** The current line in the middle of what can be seen. */
  function settle() { const p = mask(); if (p) o.still(p.h > free() ? p.top - 12 : p.mid - free() / 2); }
  function begin() { if (cur) return settle(); const y = sc.scrollTop; cur = find(y + Math.min(free() / 2, y + 60)); settle(); }
  /** The line at a height. */
  function find(y) {
    const s = o.secs(); if (!s.length) return null; let a = 0, z = s.length - 1; while (a < z) { const k = (a + z + 1) >> 1; if (s[k].el.offsetTop <= y) a = k; else z = k - 1; }
    const l = kids(a); let b = 0; while (b < l.length - 1 && l[b].offsetTop + l[b].offsetHeight <= y) b++; return { i: a, b, o: l[b] ? within(l[b], y) : 0 };
  }
  const within = (n, y) => { const l = lines(n), t = y - n.getBoundingClientRect().top + y0(); return (l.find((x) => x.y2 > t + 1) || l[l.length - 1]).o; };
  async function go(d) {
    if (!cur) return begin(); if (moving) { ahead = d; return; } moving = true;
    try {
      let { i, b } = cur, l = kids(i), j = l[b] ? lineAt(l[b], cur.o) + d : -1; const all = o.secs();
      if (l[b] && lines(l[b])[j]) cur = { i, b, o: lines(l[b])[j].o };
      else for (;;) {
        b += d; if (!l[b]) { i += d; if (!all[i]) { o.said.textContent = d > 0 ? "This is the last line" : "This is the first line"; return; } await o.make(all[i]); if (all !== o.secs() || !v.one) return; l = kids(i); b = d > 0 ? 0 : l.length - 1; if (!l[b]) continue; }
        if (!l[b].offsetHeight) continue; const q = lines(l[b]); cur = { i, b, o: d > 0 ? 0 : q[q.length - 1].o }; break;
      }
      settle(); o.save(true);
    } finally { moving = false; if (ahead) { const n = ahead; ahead = 0; go(n); } }
  }
  sc.addEventListener("click", (e) => {
    if (!v.one || e.target.closest("a,button,select,input,label") || String(getSelection())) return; const y = e.clientY - y0(), p = find(y), n = p && kids(p.i)[p.b]; if (!n) return; cur = p; settle(); o.save(true);
  });
  wrap.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && !panel.hidden) { e.preventDefault(); e.stopImmediatePropagation(); return close(true); }
    if (!v.one || e.ctrlKey || e.metaKey || e.altKey || e.shiftKey || panel.contains(e.target) || e.target.tagName === "SELECT") return;
    const n = cur && kids(cur.i)[cur.b], rtl = n && getComputedStyle(n).direction === "rtl", d = { ArrowDown: 1, ArrowUp: -1, ArrowRight: rtl ? -1 : 1, ArrowLeft: rtl ? 1 : -1 }[e.key]; if (d) { e.preventDefault(); go(d); }
  }, true);

  /* ---------- A PDF that looks like this ---------- */
  async function ask() {
    const f = o.file(), n = o.secs().length, night = isNight(), tinted = !night && v.bg && v.bg !== "white", sel = el("select", {}, [["a4", "A4"], ["letter", "US Letter"]].map(([k, t]) => el("option", { value: k, selected: k === (v.paper || paper()) }, t))), rg = el("input", { type: "text", placeholder: `All ${n}`, autocomplete: "off" }), col = el("input", { type: "checkbox" }); for (const x of [sel, rg]) x.id = "ez-" + uid();
    const bad = el("p.bad", { role: "alert", hidden: true }), got = await dialog("Print it like this", el("div", {}, el("p", {}, "Makes a new PDF with this text size and spacing. Your file is not changed."), el("div.fld", {}, el("label", { for: sel.id }, "Paper"), sel), n > 1 && el("div.fld", {}, el("label", { for: rg.id }, "Pages", el("small", {}, "Example: 1-5, 8")), rg), tinted && el("label.ezck", {}, col, el("span", {}, "Colour the paper too. This uses more ink.")), night && el("p.small", {}, "Night is for the screen. The PDF has dark letters on white."), v.font && el("p.small", {}, "The PDF has a standard plain font, which may differ from the one on the screen."), bad), [{ label: "Make the PDF", value: () => { try { const l = pages(rg.value, n); if (!l.length) throw new UserError("Choose at least one page."); return { l: [...new Set(l)], size: sel.value, col: col.checked }; } catch (e) { bad.textContent = e.message; bad.hidden = false; rg.focus(); return false; } } }, { label: "Cancel", ghost: true }]);
    if (!got || o.file() !== f || job) return; v.paper = got.size; keep(); job = true; print.disabled = true; made.replaceChildren();
    try {
      m.set(0.02, "Reading the pages"); const parts = []; let pics = 0; const none = [];
      for (const [k, i] of got.l.entries()) { m.set(0.5 * (k / got.l.length), `Reading page ${i + 1}, ${k + 1} of ${got.l.length}`); const p = await o.sheet(i); if (o.file() !== f) return m.done(); parts.push(`<section><p class="pg">Page ${i + 1}</p>${p.html}</section>`); if (p.pic) pics++; if (p.none) none.push(i + 1); if (k % 8 === 7) await new Promise((r) => setTimeout(r)); }
      const { htmlToPdf, SIZES } = await import("./html2pdf.js"), [, bg, ink, quiet] = TINTS[tinted && got.col ? v.bg : "white"], l = LETTERS[v.l];
      const css = `html{background:${bg}}body{background:${bg};color:${ink};font:${o.size()}px/${LINES[v.h]} Arial,sans-serif;letter-spacing:${l}em;word-spacing:${l * 1.4}em;overflow-wrap:break-word}.ezj{letter-spacing:0;word-spacing:${l * 3.2}em}section{max-width:${v.short ? `calc(48ch + ${l * 55}em)` : "100%"};margin:0 auto 1.6em}p{margin:0 0 ${LINES[v.h] * 0.53}em}h2,h3,h4{line-height:${Math.max(1.3, LINES[v.h] * 0.8)};margin:1.1em 0 .45em;font-size:1.12em;break-after:avoid}h2{font-size:1.45em}h3{font-size:1.25em}.rfsmall{font-size:.86em}.rfli{padding-inline-start:1.3em;text-indent:-1.3em}.pg,.rfnote{color:${quiet};font-size:12px;letter-spacing:0}.pg{border-bottom:1px solid ${quiet};break-after:avoid}a{color:inherit}sup,sub{font-size:.68em;line-height:0}img{display:block;margin:.6em auto 1.1em;max-width:100%}code{font-family:Courier,monospace;font-size:.92em}`;
      const b = await htmlToPdf(parts.join(""), { size: SIZES[got.size], margin: 50, css, title: stem(f.name), footer: "{page} / {pages}", progress: (p, t) => m.set(0.5 + p * 0.5, t) }); if (o.file() !== f) return m.done(); m.done();
      const x = out(stem(f.name) + "-easy-to-read.pdf", b), num = shape.get(b)?.n, dl = button("Download", () => download(x.blob, x.name), "");
      made.replaceChildren(el("p", {}, el("b", {}, "The PDF is ready. "), [num && plural(num, "page"), size(x.blob.size)].filter(Boolean).join(", ") + "."), ...(pics ? [el("p.small", {}, `${plural(pics, "page")} went in as ${pics === 1 ? "a picture" : "pictures"}, because the words there were not read.`)] : []), ...(none.length ? [el("p.small", {}, `No text was found on page ${none.slice(0, 12).join(", ")}${none.length > 12 ? " and more" : ""}.`)] : []), el("div.ezgo", {}, dl, toDesk([x]))); if (!panel.hidden) { dl.focus({ preventScroll: true }); made.scrollIntoView({ block: "nearest" }); }
    } catch (e) { if (o.file() === f) await m.fail(e); } finally { job = false; print.disabled = false; }
  }
  apply();
  return {
    button: open, get on() { return on(); }, get one() { return v.one; }, get place() { return v.one ? cur : null; }, get size() { return v.z; }, settle, mask, show, calm: () => { if (!on()) calm.click(); },
    /** The text size was changed. */
    sized(z) { v.z = z; stamp++; made.replaceChildren(); keep(); paint(); },
    /** Night was switched in the bar. */
    dark() { v.bg = isNight() ? "night" : v.bg === "night" ? "" : v.bg; apply(); keep(); },
    enter() { if (v.bg === "night" && !nightDone && !isNight()) o.night(); nightDone = true; apply(); },
    /** Puts the current line at a place kept earlier. */
    put(i, b, k) { if (v.one) { cur = { i, b: b || 0, o: k || 0 }; settle(); } }, start() { if (v.one) { cur = null; begin(); } },
    within, top: (n, k) => { const l = lines(n); return n.getBoundingClientRect().top - y0() + (k ? l[lineAt(n, k)].y : 0); },
    follow() { if (v.one && !moving) { const y = sc.scrollTop, p = find(y + Math.min(free() / 2, y + 60)); if (p) { cur = p; mask(); } } if (!panel.hidden && !wide() && !job && sc.scrollTop - from > 70) { const f = panel.contains(document.activeElement); close(); if (f) sc.focus({ preventScroll: true }); } else if (sc.scrollTop < from) from = sc.scrollTop; },
    fresh() { cur = null; made.replaceChildren(); glass.remove(); panel.hidden || close(); }, redraw() { if (v.one) mask(); paint(); }, moved() { stamp++; }
  };
}
