// The way through a whole task in "Papers for an application" (apply.js): files on the papers, then one step after another, each in the tool that does it.
// The files wait on the desk of this site (desk in ui.js, an hour at most). pb-apply keeps their desk keys and what is done, never a file or its name.
import { el, plural, size, stem, download } from "./core.js";
import { toast, handTo, desk, errorText } from "./ui.js";
import { BASE, button, put } from "./kit.js";
import { keepButton, onMine, pick as fromMine, pickAll, suits } from "./mine-pick.js";
import { bundle, clean, measured, show as kb } from "./apply-files.js";

const ANY = ".pdf,image/*,.heic,.heif,.tif,.tiff,.doc,.docx,.xls,.xlsx,.ppt,.pptx,.txt", isPdf = (f) => /pdf$/i.test(f.type) || /\.pdf$/i.test(f.name), low = (t) => t[0].toLowerCase() + t.slice(1);
const NAME = { collect: "Collect your papers", fit: "Fit the photo and signature", limit: "Meet the size limits", join: "Join into one file", check: "Check before you send", send: "Save and send", shop: "Get it ready for the print shop" };

/** o: {id: this application, it goes along in the address, name, form: the name of the ready list, end() the last date in words, steps, rows() all papers, kept() those on the list, keep(), draw(), form(row) limits for the photo fitter, hand(rows) lines for Upload pack, ask(rows) sizes missing} */
export function path(o) {
  const all = ["collect", ...o.steps], store = new Map(), P = { did: {}, skip: {}, f: [] }, S = { did: {}, f: [] }, // P: the joined file, S: the ones for the shop
     box = el("section.step.ap-path"), pick = el("input.vh", { type: "file", multiple: true, tabindex: "-1", "aria-hidden": "true" });
  let to = null, said = "", lost = 0, mine = 0; const fillB = button("Fill from My papers", fill), room = "Copies you add here are not locked. They are deleted after about an hour."; fillB.hidden = true; // mine: papers in My papers
  onMine((n) => { mine = n; for (const b of document.querySelectorAll(".ap-mine")) b.hidden = !n; filler(); });
  pick.onchange = () => { const l = [...pick.files]; pick.value = ""; if (l.length) add(to, l); };
  const of = (r) => r.f.map((k) => store.get(k)).filter(Boolean), named = () => o.kept().filter((r) => r.name.trim()), up = () => named().filter((r) => !r.take), withFile = () => up().filter((r) => of(r).length), joined = () => of(P);
  const pics = () => up().filter((r) => r.type !== "pdf" && !(of(r).length && of(r).every(isPdf))), pdfs = () => (joined().length ? [] : withFile().flatMap((r) => of(r).map((f, i) => [r, f, i])).filter((x) => isPdf(x[1])));
  const every = (l, k) => l.length > 0 && l.every((r) => r.did[k]);

  /* ---------- Files ---------- */
  async function swap(r, files, did, seen = []) {
    const old = r.f; r.f = []; r.did = did; r.seen = seen;
    for (const [i, f] of files.entries()) { const k = desk.key(i); store.set(k, f); r.f.push(k); try { await desk.put(k, f); } catch { toast("This browser has no room to keep this file. It stays while this page is open."); } }
    for (const k of old) { store.delete(k); await desk.del(k).catch(() => {}); }
  }
  /** Something changed before the joined file was made, so that file, its check and the sending are out of date. */
  async function stale() { said = ""; for (const x of [P, S]) await swap(x, [], {}); }
  async function add(r, files) {
    const ok = files.filter((f) => f.size); if (ok.length && r.own && !r.name.trim()) { r.name = stem(ok[0].name).slice(0, 80); r.ed = true; } if (ok.length < files.length) toast("An empty file was left out. Save or download it again, then add it."); if (!ok.length) return;
    await swap(r, [...of(r), ...ok], {}); await stale(); r.have = true; lost = 0; o.keep(); o.draw(); document.querySelector(`[data-k="${r.k}"] .ap-in .lnk`)?.focus({ preventScroll: true });
  }
  async function drop(r, i) { const l = of(r); l.splice(i, 1); await swap(r, l, {}); await stale(); o.keep(); o.draw(); document.querySelector(`[data-k="${r.k}"] .ap-in .lnk`)?.focus({ preventScroll: true }); }
  /** The button that chooses for all papers without a file at once. */
  const bare = () => up().filter((r) => !of(r).length), filler = () => (fillB.hidden = !mine || bare().length < 2);
  async function fill() { const got = await pickAll({ lines: bare().map((r) => ({ id: r.k, name: r.pick || r.name.trim(), type: r.type })), takes: takes(), note: room }); if (!got) return; let n = 0; for (const [k, f] of got) { const r = o.rows().find((x) => x.k === k); if (!r || of(r).length || !f.size) continue; await swap(r, [f], {}); r.have = true; n++; } if (!n) return; await stale(); lost = 0; o.keep(); o.draw(); toast(`${plural(n, "paper")} added from My papers.`); }
  /** "Add" in the bar: a paper from My papers that fits is offered first, the device second. It is looked up beforehand, so that the files of the device open at once when there is none. */
  let known = "", fit = Promise.resolve(0), fits = 0; const want = (r) => ({ line: r.pick || r.name.trim(), type: r.type, takes: takes() });
  function ahead(r) { const k = JSON.stringify([mine, r.k, want(r)]); if (k === known) return; known = k; fits = mine ? null : 0; fit = mine ? suits(want(r)).then((n) => (k === known ? (fits = n) : n)) : Promise.resolve(0); }
  async function bring(r) { ahead(r); if (fits ?? (await fit)) { const fs = await fromMine({ ...want(r), note: room, title: `Add: ${low(r.name.trim() || "this paper")}`, device: "From this device" }); if (fs !== "device") return fs?.length && add(r, fs); } to = r; pick.accept = takes(); pick.click(); }
  const takes = () => (o.steps.includes("shop") ? ".pdf,image/*" : ANY), limits = (r) => () => (of(r).length === 1 ? o.form(r) : null);
  /** What a paper shows: its files, and the ways to add one. */
  function card(r) {
    if (r.take) return null; const l = of(r), what = low(r.name.trim() || "this paper");
    return el("div.ap-in", {}, l.length > 0 && el("ul.files", {}, l.map((f, i) => el("li", {}, el("span", {}, el("b", { dir: "auto" }, f.name), measured(f, limits(r))), el("button.ib", { type: "button", "aria-label": `Take ${f.name} off`, onclick: () => drop(r, i) }, "×")))),
      el("p", {}, el("button.lnk", { type: "button", "aria-label": `${l.length ? "Add another file" : "Add the file"}: ${what}`, onclick: () => { to = r; pick.accept = takes(); pick.click(); } }, l.length ? "Add another file" : "Add the file"),
        el("button.lnk.ap-mine", { type: "button", hidden: !mine, "aria-label": `From My papers: ${what}`, onclick: async () => { const fs = await fromMine({ line: r.pick || r.name.trim(), type: r.type, takes: takes(), note: room }); if (fs?.length) await add(r, fs); } }, "From My papers"),
        !l.length && el("button.lnk", { type: "button", "aria-label": `Scan it: ${what}`, onclick: () => go("collect", "scan-to-pdf", [], `add.${r.k}`) }, "Scan it"), !l.length && r.go && el("button.lnk", { type: "button", onclick: () => go("collect", r.go[0], [], `add.${r.k}`) }, r.go[1]),
        l.length === 1 && r.fill && isPdf(l[0]) && el("button.lnk", { type: "button", onclick: () => go("collect", "fill-pdf-form", l, `new.${r.k}`) }, "Fill it in")));
  }

  /* ---------- Going to a tool and coming back ---------- */
  /** mark: what comes back, read by take(). see: the way back without a new file. */
  async function go(step, tool, files, mark, { hash = "", multi = false, see = "back", done = "Back to your list" } = {}) {
    const here = `${location.pathname}#${o.id}!`; try {
      for (const r of [P, S, ...o.rows()]) if (of(r).length) await swap(r, of(r), r.did, r.seen); o.keep(); // another hour for all of them
      await handTo(`${BASE()}${tool}/${hash}`, files.map((f) => ({ name: f.name, blob: f })), { back: { to: here + mark, name: "your list", takes: ".pdf,image/*", multi, at: 0, via: tool, files: [], see: here + see, done, say: `${o.name}, step ${all.indexOf(step) + 1} of ${all.length}: ${low(NAME[step])}.` } });
    } catch { toast("This browser could not pass the files on. Save them, then open the tool and add them there."); }
  }
  /** Files that come back. way: "limit.photo.sign" is the step, then the papers they belong to. */
  async function take(way, fs = []) {
    const [step, ...ks] = way.split("."), row = (k) => o.rows().find((r) => r.k === k), r = row(ks[0]), n = fs.length; said = "";
    if (step === "check" || step === "seen") {
      const t = r || P, i = +ks[1] || 0; if (n) { const l = of(t); l[i] = fs[0]; await swap(t, l, t.did, t.seen); if (r?.did.limit && o.form(r).max && fs[0].size > o.form(r).max * 1e3) { delete r.did.limit; said = "The new file is over its limit, so meet the limit once more. "; } }
      const seen = (t.seen || []).filter((x) => t.f[x]); t.seen = [...new Set([...seen, i])]; if (t.seen.length >= of(t).filter(isPdf).length) t.did.check = 1; said ||= n ? "The checked file is back. " : "That file is checked. ";
    } else if (n && (step === "join" || step === "small")) { await swap(S, [], {}); await swap(P, [fs[0]], { join: 1 }); said = step === "join" ? `Your files are one file now, ${size(fs[0].size)}. ` : `The joined file is ${size(fs[0].size)} now. `; delete P.skip.join; }
    else if (n && step === "shop") { await swap(S, fs, { shop: 1 }); said = "Your file for the shop is ready. "; }
    else if (n && r) {
      for (const [i, k] of ks.entries()) { const x = row(k), f = step === "add" ? fs : fs[i] && [fs[i]]; if (x && f) { await swap(x, step === "add" ? [...of(x), ...f] : f, step === "fit" ? { fit: 1 } : step === "limit" ? { ...(x.did.fit && { fit: 1 }), limit: 1 } : {}); x.have = true; } }
      await stale(); said = step === "add" || step === "new" ? `${r.name} is on your list. ` : step === "fit" ? `${r.name} is back, ${size(fs[0].size)}. ` : `${plural(Math.min(n, ks.length), "file")} ${n > 1 ? "are" : "is"} back in the right type. `;
    } else said = "No new file came back. ";
    o.keep(); o.draw(); show();
  }
  function show() { const h = box.querySelector(".ap-now h4") || box.querySelector("h3"); h.focus({ preventScroll: true }); box.scrollIntoView({ block: "start" }); }

  /* ---------- The steps ---------- */
  const done = { collect: () => named().length > 0 && named().every((r) => r.have), fit: () => !pics().length || every(pics(), "fit"), limit: () => every(withFile().length ? withFile() : up().filter((r) => r.have), "limit"), join: () => !!P.did.join, check: () => (P.did.join ? !!P.did.check : pdfs().length ? pdfs().every(([r]) => r.did.check) : every(up().filter((r) => r.have && r.type === "pdf"), "check")), send: () => !!P.did.send, shop: () => !!S.did.shop };
  const ok = (s) => !!P.skip[s] || done[s](), mark = (s, k, v) => { if (v) P[k][s] = 1; else delete P[k][s]; said = ""; o.keep(); o.draw(); show(); };
  const NO = { fit: "Not needed", limit: "The form gives no limit", join: o.steps.includes("shop") ? "It is one file already" : "The form takes separate files", check: "Skip the check" };
  const big = (t, f, on) => el("button.btn.small" + (on ? "" : ".ghost"), { type: "button", onclick: f }, t);
  /** The words and buttons of one step. on: it is the next one. */
  const body = {
    collect() { const k = named(), n = k.filter((r) => r.have).length, w = withFile().length; return [`${n} of ${k.length} ticked${up().length ? `, ${plural(w, "paper")} with a file` : ""}.`]; },
    fit(on) {
      const l = pics(); if (!l.length) return ["No photo or signature is on your list as a picture."];
      return [l.some((r) => !o.form(r).w) ? "For a photo or signature with a width and height on your notice. Type them with “Change size” above, or in the fitter. Only a KB limit? Then this step is not needed, the next one does it." : "The sizes you typed are filled in there.", ...l.map((r) => big(`${r.did.fit ? "Fit again" : "Fit"}: ${low(r.name.trim())}`, () => go("fit", "photo-fitter", of(r).slice(0, 1), `fit.${r.k}`, { hash: `#form=${encodeURIComponent(JSON.stringify(o.form(r)))}` }), on && !r.did.fit))];
    },
    limit(on) {
      const l = withFile(), no = up().length - l.length, bare = l.filter((r) => !o.form(r).max).length; if (!l.length) return ["Add your files to the papers above first."];
      return [[`Every file gets the type and size on your list.`, bare && `${plural(bare, "paper")} ${bare > 1 ? "have" : "has"} no size yet: type it with “Change size” above.`, no && `${plural(no, "paper")} without a file ${no > 1 ? "are" : "is"} left out.`].filter(Boolean).join(" "),
        big(done.limit() ? "Do it again" : "Make them fit", async () => { if (await o.ask(l)) go("limit", "upload-pack", l.flatMap(of), "limit", { hash: `#form=${encodeURIComponent(JSON.stringify(o.hand(l, (r) => of(r).length)))}`, multi: true }); }, on)];
    },
    join(on) {
      const l = withFile().filter((r) => o.steps.includes("shop") || r.type === "pdf").flatMap(of).filter((f) => isPdf(f) || /^image\//.test(f.type)), j = joined()[0];
      return [j ? `One file: ${j.name}, ${size(j.size)}.` : l.length > 1 ? "Only when one file is wanted. The papers go in the order of your list, and you can move them there." : "Add at least two files to join.", l.length > 1 && big(j ? "Join again" : `Join ${l.length} files`, () => go("join", "merge-pdf", l, "join"), on), j && big("Make it smaller", () => go("join", "compress-pdf", [j], "small"))];
    },
    check(on) {
      const j = joined(), l = j.length ? j.map((f, i) => [P, f, i]) : pdfs(); if (!withFile().length && !j.length) return ["Add your files to the papers above first."]; if (!l.length) return ["There is no PDF to check. Open each picture once and look at it."];
      return ["Looks for empty, sideways or blurred pages and for hidden details.", ...l.map(([r, f, i]) => { const k = `${r === P ? "all" : r.k}.${i}`, was = r.did.check || r.seen?.includes(i); return big(`${was ? "Checked" : "Check"}: ${r === P ? "the joined file" : low(r.name.trim())}`, () => go("check", "check-before-sending", [f], "check." + k, { see: "seen." + k, done: "I have looked, back to your list" }), on && !was); })];
    },
    send(on) {
      const l = last(), warn = el("p.bad", { hidden: true }), tell = () => { const n = l.filter((x) => x.no > 0).length; warn.hidden = !n; warn.textContent = n ? `${plural(n, "file")} ${n > 1 ? "do" : "does"} not fit your list yet. See below.` : ""; }; if (!l.length) return ["Your finished files will be here."];
      const rest = named().filter((r) => !of(r).length).map((r) => (r.pick ? `${r.name.trim()}: ${r.pick}` : r.name.trim()));
      return [el("span", {}, `${plural(l.length, "file")} to send. Look at each one once more, then add them to the form or send them the way the notice says.`, warn), el("ul.ap-fs", {}, l.map((x) => el("li", {}, el("span", {}, el("b", { dir: "auto" }, x.name), measured(x.blob, x.limits, (n) => { x.no = n; tell(); })), el("button.lnk", { type: "button", "aria-label": `Save ${x.name}`, onclick: () => download(x.blob, x.name) }, "Save")))),
        big("Save all with a list (ZIP)", async (e) => { const b = e.currentTarget; b.disabled = true; b.textContent = "Making the ZIP…"; try { const z = await bundle({ title: o.name, form: o.form0, end: o.end(), files: l, rest }); download(z.blob, z.name); toast(`Saved: ${z.name}, ${kb(z.blob.size)}. Its first page lists your papers.`); } catch (x) { toast(errorText(x)); } b.disabled = false; b.textContent = "Save all with a list (ZIP)"; }, on), keepButton(() => l, null, ".ghost.small"), !P.did.send && big("I have sent them", () => mark("send", "did", 1))];
    },
    shop(on) {
      const l = joined().length ? joined() : withFile().flatMap(of), y = S.did.shop, s = of(S); if (!l.length) return ["Add your files above first."];
      return [y ? s.length ? `Ready: ${s.map((f) => `${f.name}, ${size(f.size)}`).join("; ")}.` : "It was made before and is gone from here now." : "Choose the paper, the sides and the copies. You also get a note for the shop.", big(y ? "Do it again" : "Open it for printing", () => go("shop", "print-shop", l, "shop", { multi: true }), on && !y), y && s.length > 0 && big(s.length > 1 ? "Save the files" : "Save the file", () => { for (const f of s) download(f, f.name); }, true)];
    },
  };
  /** The finished files, numbered, under the names of their papers. */
  function last() {
    const j = joined(), w = withFile(), l = [...j.map((f) => ({ title: o.name, blob: f, limits: () => null, has: w.filter((r) => r.type === "pdf").map((r) => r.name.trim()).join(", ") })), ...w.filter((r) => !j.length || r.type !== "pdf").flatMap((r) => of(r).map((f, i, a) => ({ title: r.name.trim() + (a.length > 1 ? `, ${i + 1} of ${a.length}` : ""), blob: f, limits: limits(r) })))];
    return l.map((x, i) => ({ ...x, name: `${String(i + 1).padStart(2, "0")}-${clean(x.title) || "paper"}${/\.\w+$/.exec(x.blob.name)?.[0].toLowerCase() || ""}` }));
  }
  function draw() {
    filler(); const next = all.find((s) => !ok(s)), gone = lost > 0 && el("p.note", {}, "The files you added were kept for an hour and are gone now. Your ticks, sizes and steps are still here. Add the files again if you still need them.");
    put(box, el("h3", { tabindex: "-1" }, "Your steps"), el("p.ap-said", { role: "status" }, next ? `${said}Next: ${low(NAME[next])}.` : `${said}Every step is done.`), gone, el("ol.ap-st", {}, all.map((s) => {
      const y = ok(s), on = s === next, sk = P.skip[s] && !done[s](), [t, ...b] = body[s](on), acts = b.filter(Boolean), bs = acts.filter((x) => x.tagName !== "UL");
      return el("li" + (y ? ".on" : "") + (on ? ".ap-now" : ""), on ? { "aria-current": "step" } : {}, el("i", { "aria-hidden": "true" }, y ? "✓" : String(all.indexOf(s) + 1)), el("div", {}, el("h4", { tabindex: "-1" }, NAME[s], (y || on) && el("span", {}, sk ? "Not needed" : y ? "Done" : "Next")), !sk && el("p", {}, t), !sk && acts.find((x) => x.tagName === "UL"),
        el("p.acts", {}, !sk && bs, NO[s] && (sk || !y) && el("button.lnk", { type: "button", onclick: () => mark(s, "skip", !sk) }, sk ? "Do this step after all" : NO[s]), s === "send" && P.did.send && el("button.lnk", { type: "button", onclick: () => mark("send", "did", 0) }, "Not sent yet"))));
    })), el("p.small", {}, "Files you add stay on this device. They wait on the desk of this site for up to an hour, so you can leave and come back. The hour starts again each time you go from this list to a tool."), pick);
    return box;
  }
  /** For the bar that stays at the bottom: which step is next, and the one button that does it. null: every step is done. */
  function next() {
    const s = all.find((x) => !ok(x)); if (!s) return null; const say = [`Step ${all.indexOf(s) + 1} of ${all.length}`, `: ${low(NAME[s])}`], b = box.querySelector(".ap-now .btn:not(.ghost)"); if (b) return { say, t: b.textContent, run: () => b.click() };
    const r = s === "collect" ? named().find((x) => !x.have) : ["check", "join"].includes(s) && withFile().length ? null : up().find((x) => !of(x).length), at = r && document.querySelector(`[data-k="${r.k}"]`);
    if (!r) return NO[s] ? { say, t: "Go on without this step", run: () => mark(s, "skip", 1) } : { say, t: "Add a paper", run: () => (document.querySelector(".ap-e:not([hidden]) input") || { focus: () => document.querySelector(".ap-add").click() }).focus() };
    if (r.take) return { say, t: "Show what is not ticked", run: () => { at.scrollIntoView({ block: "center" }); at.querySelector("input").focus({ preventScroll: true }); } };
    ahead(r); return { say, t: `Add: ${low(r.name.trim())}`, run: () => { at.scrollIntoView({ block: "center" }); bring(r); } };
  }
  /** From pb-apply and the desk. saved: the entry with k "~". */
  async function load(saved) {
    P.f = keys(saved?.f); P.did = flags(saved?.did); P.skip = flags(saved?.skip); P.seen = saved?.seen; unpack(S, saved?.out); const l = [P, S, ...o.rows()]; if (!l.some((r) => r.f.length)) return;
    try { for (const [k, f] of await desk.all()) store.set(k, f); } catch { /* storage is blocked */ } lost = 0; for (const r of l) { const had = r.f.length; r.f = r.f.filter((k) => store.has(k)); lost += had - r.f.length; }
  }
  return { card, draw, fillB, next, load, take, show, entry: () => { const v = { ...pack(P), ...(Object.keys(P.skip).length && { skip: P.skip }), ...(S.did.shop && { out: pack(S) }) }; return Object.keys(v).length ? { k: "~", ...v } : null; } };
}
const keys = (v) => (Array.isArray(v) ? v.filter((x) => typeof x === "string" && x.startsWith("desk:")) : []), flags = (v) => (v && typeof v === "object" && !Array.isArray(v) ? { ...v } : {});
/** What is kept of the files of one paper: where they wait and what was done to them. */
export const pack = (r) => ({ ...(r.f?.length && { f: r.f }), ...(r.did && Object.keys(r.did).length && { did: r.did }), ...(r.f?.length && r.seen?.length && { seen: r.seen }) });
export const unpack = (r, g) => { r.f = keys(g?.f); r.did = flags(g?.did); r.seen = Array.isArray(g?.seen) ? g.seen : []; };
