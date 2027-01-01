// A tool on a file of a ZIP, in the same page: the tool's real page in a frame, between two zipper edges. Look: zip-room.css.
// openRoom() is the outer side. inside() runs in the frame, called by tool.js. Both are the same site, so files pass as objects through frame.room.
import { $, $$, el, plural, download } from "./core.js";
import { dialog, takesKind, toast } from "./ui.js";

/* ---------- What the bar says for a tool ---------- */
// id: [short name, the sticker afterwards]. Every other tool goes by its own name.
const ACT = {
  "sign-pdf": ["Sign", "Signed"], "fill-pdf-form": ["Fill in the form", "Filled"], "edit-pdf": ["Edit", "Edited"], "annotate-pdf": ["Mark up", "Marked up"], "create-pdf-form": ["Make a form", "Form boxes added"], "redact-pdf": ["Hide parts", "Parts hidden"], "number-cover": ["Hide parts", "Parts hidden"],
  "rename-files": ["Rename", "Renamed"], "rotate-pdf": ["Turn", "Turned"], "delete-pages": ["Remove pages", "Pages removed"], "organize-pdf": ["Arrange pages", "Pages arranged"], "merge-pdf": ["Join", "Joined"], "split-pdf": ["Split", "Split"], "crop-pdf": ["Crop", "Cropped"],
  "compress-pdf": ["Make smaller", "Smaller"], "compress-image": ["Make smaller", "Smaller"], "watermark-pdf": ["Stamp", "Stamped"], "page-numbers": ["Page numbers", "Numbered"], "protect-pdf": ["Lock", "Locked"], "unlock-pdf": ["Unlock", "Unlocked"], "ocr-pdf": ["Read words", "Words added"], "photo-fitter": ["Fit the photo", "Fitted"], "convert-image": ["Change the format", "New format"], "repair-pdf": ["Repair", "Repaired"],
};
const didOf = (id) => ACT[id]?.[1] || (/-to-pdf$/.test(id) ? "Now a PDF" : /^pdf-to-/.test(id) ? "Converted" : "Changed");
// One press saves and returns. All other tools show their result first.
const ONE = new Set("sign-pdf edit-pdf annotate-pdf fill-pdf-form create-pdf-form redact-pdf rotate-pdf delete-pages organize-pdf merge-pdf".split(" "));
// Tools that work on two or more files keep their box for files.
const MANY = new Set("mix-pdf compare-pdf overlay-pdf".split(" "));
// These leave the file as it is, so a certificate signature in it is not broken.
const READS = /^(rename-|pdf-to-|view-|read-|extract-|split-|compare-|search-|pdf-(word|size|finger|privacy)|redaction-|summarize|chat-|flashcards|highlights|translate-|words-|statement-)/;
const SIGNED = /\/ByteRange\s*\[\s*\d/;
/** Is this PDF signed with a certificate? Looks at the bytes, a piece at a time. */
async function signed(f) {
  const d = new TextDecoder("latin1"), step = 4e6; if (!/\.pdf$/i.test(f.name) && f.type !== "application/pdf") return false;
  for (let a = 0; a < f.size; a += step) if (SIGNED.test(d.decode(await f.slice(a, a + step + 40).arrayBuffer()))) return true; return false;
}
const back = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>';

/* ---------- The outer side ---------- */
/** Opens a tool on files. {tool, files, name: shown at the top, from: name of the ZIP, others: () => [File], title: words for the lower bar, such as "Add a picture", start: "sign" or "image" opens that at once, "" does not}
    -> {outs: [{name, blob}], what: "Signed", did: every step, flat: true when form boxes became part of the page} or null when they went back.
    Without start: sign-pdf starts with the signature, and the title "Add a picture" with the picture.
    It adds one step to the browser's history while it is open, and takes it away again before the promise ends. */
export function openRoom({ tool, files = [], name = files[0]?.name || "", from = "", others, title: words = "", start = tool === "sign-pdf" ? "sign" : words === "Add a picture" ? "image" : "" }) {
  return new Promise((resolve) => {
    const h = document.documentElement, was = document.activeElement, scroll = h.style.overflow, did = [];
    let api = null, st = { off: true }, next = files.length ? { at: Date.now(), files: files.map((f) => ({ name: f.name, blob: f })) } : null, carry = false, asking = false, over = false, undoing = null, late = 0, flat = false, sure; const agreed = new Promise((r) => (sure = r)); // agreed: no certificate in the way, or "Change it anyway"
   
    const arrow = el("button.zr-b", { type: "button", "aria-label": "Back to the ZIP", onclick: () => leave() }), title = el("h2", { id: "zr-t" }, name), act = el("b"), sub = el("span", { role: "status" }), main = el("button.zr-go", { type: "button", disabled: true, onclick: () => press() }, "Put it back"), cover = el("p.zr-wait", { role: "status" }, "Opening…");
    arrow.innerHTML = back;
    const frame = el("iframe", { title: `${words || ACT[tool]?.[0] || "Tool"}: ${name}`, allow: "fullscreen; camera; clipboard-write", src: `${h.dataset.base}${tool}/`, "data-room": "1" });
    const d = el("dialog.zr", { "aria-labelledby": "zr-t", closedby: "none" }, el("div.zr-top", {}, arrow, el("div", {}, title, from && el("span", {}, "From " + from)), el("i.zr-teeth")), el("div.zr-in", {}, frame, cover), el("div.zr-bot", {}, el("i.zr-teeth"), el("div", {}, act, sub), main));
    act.textContent = words || ACT[tool]?.[0] || "";
    const wait = (t) => { frame.classList.remove("on"); cover.hidden = false; cover.textContent = t; clearTimeout(late); late = setTimeout(() => { cover.textContent = "This tool did not open. Go back, check your connection and try again."; }, 25000); };
    const show = (s) => { if (sub.hold && (s.sub !== st.sub || s.label !== st.label)) { clearTimeout(sub.hold); sub.hold = 0; sub.classList.remove("hot"); } st = s; if (s.act) act.textContent = s.act; if (main.textContent !== s.label) main.textContent = s.label; main.disabled = !!s.off; main.classList.toggle("quiet", !!(s.view || s.quiet)); if (!sub.hold && sub.textContent !== (s.sub || "")) sub.textContent = s.sub || ""; };
    const dirty = () => { try { return carry || !!api?.dirty(); } catch { return carry; } };
    const press = () => { if (st.off || over) return; st.view ? leave() : api?.press(); };
    async function leave() {
      if (asking || over) return; if (!dirty()) return close(null); asking = true; const go = !st.off && !st.view && st.label;
      const r = await dialog("Leave without putting it back?", el("p", {}, `What you did to “${name}” is not in the ZIP yet.`), [...(go ? [{ label: go, value: () => "put" }] : []), { label: "Leave it", ghost: !!go, value: () => "go" }, { label: "Stay here", ghost: true, value: () => null }]);
      asking = false; if (r === "go") close(null); else if (r === "put") press(); else frame.contentWindow?.focus();
    }
    function close(v) {
      if (over) return; over = true; clearTimeout(late); removeEventListener("popstate", pop, true); vv?.removeEventListener("resize", fit); vv?.removeEventListener("scroll", fit);
      frame.room = null; frame.remove(); api = next = null; if (d.open) d.close(); d.remove(); h.style.overflow = scroll; if (was?.isConnected) was.focus({ preventScroll: true });
      const end = () => { clearTimeout(undoing); removeEventListener("popstate", end); resolve(v); };
      if (history.state?.zipRoom) { addEventListener("popstate", end); undoing = setTimeout(end, 800); history.back(); } else resolve(v);
    }
    const mark = () => history.pushState({ ...history.state, zipRoom: 1 }, "");
    // The browser's Back button and the back gesture close the room, not the page.
    const pop = (e) => { e.stopImmediatePropagation(); if (asking) return mark(); if (dirty()) { mark(); leave(); } else close(null); };
    // With the phone's keyboard up, the room takes the part that can be seen, and the lower bar steps aside.
    const vv = window.visualViewport, fit = () => { if (!vv || Math.abs(vv.scale - 1) > 0.02) return; const up = innerHeight - vv.height > 120; d.classList.toggle("keys", up); d.style.height = up ? vv.height + "px" : ""; d.style.top = up ? vv.offsetTop + "px" : ""; };
    frame.room = {
      theme: h.dataset.theme, skin: h.dataset.skin, others, title: words, begin: () => agreed.then(() => { const s = start; start = ""; return s; }), show, back: leave, give: (o) => next || o,
      take() { const v = next; next = null; return v; },
      /** The tool hands over to another one by itself. Everything is copied, because its page is about to go. */
      pass(v, said) { const c = (l) => (l || []).map((f) => ({ name: String(f.name), blob: new File([f.blob], f.name, { type: f.blob.type }) })); next = { at: Date.now(), files: c(v.files), ...(v.back && { back: { ...v.back, files: c(v.back.files) } }), ...(v.mended && { mended: { by: v.mended.by, names: [...v.mended.names] } }) }; carry ||= !!api?.dirty(); if (said || api?.said()) did.push(said || api.said()); api?.leaving(); api = null; this.title = start = ""; wait("Opening…"); show({ label: "Put it back", off: true }); },
      ready(a) { api = a; clearTimeout(late); cover.hidden = true; frame.classList.add("on"); if (!d.contains(document.activeElement) || document.activeElement === arrow) { frame.focus({ preventScroll: true }); a.focus(); } },
      tell(t) { clearTimeout(sub.hold); sub.textContent = t; sub.classList.add("hot"); sub.hold = setTimeout(() => { sub.hold = 0; sub.classList.remove("hot"); show(st); }, 5000); },
      done(outs, what, boxes) { flat ||= !!boxes; const l = outs.map((x) => ({ name: String(x.name), blob: new Blob([x.blob], { type: x.blob.type }), at: x.at })), all = [...did, String(what)]; setTimeout(() => close({ outs: l, what: all.at(-1), did: all, ...(flat && { flat }) })); },
    };
    d.addEventListener("cancel", (e) => { if (e.target === d) { e.preventDefault(); leave(); } });
    d.addEventListener("close", (e) => { if (e.target === d && !over) { d.showModal(); leave(); } }); // some browsers close it without asking
    d.addEventListener("keydown", (e) => { if (e.key === "Escape" && !e.defaultPrevented) { e.preventDefault(); leave(); } });
    document.body.append(d); h.style.overflow = "hidden"; wait("Opening…"); show({ label: "Put it back", off: true }); d.showModal(); mark(); addEventListener("popstate", pop, true); vv?.addEventListener("resize", fit); vv?.addEventListener("scroll", fit);
    if (READS.test(tool)) sure(); else Promise.all(files.map(signed)).then(async (l) => {
      if (over) return; if (!l.includes(true)) return sure(); asking = true;
      const go = await dialog("This PDF is signed with a certificate", el("p", {}, "Any change breaks that signature."), [{ label: "Leave it as it is", value: () => null }, { label: "Change it anyway", ghost: true, value: () => true }]); asking = false; go ? sure() : close(null);
    }).catch(() => sure());
  });
}

/* ---------- Inside the frame ---------- */
const FLAT = "The form boxes in this file were made part of the page, so that your additions sit on top of them."; // editor.js. The page of the ZIP says it, so it does not stop anyone
const PLAIN = /^[\d,.]+ pages? in one file\.$/; // says no more than that it was made
/** root: where the tool mounts. host: frame.room. Gives start(): called when the tool stands and its file is on the way. */
export function inside(root, host) {
  const h = document.documentElement, id = root.dataset.tool, one = ONE.has(id), files = host.give()?.files || [], own = $("h1")?.textContent || "";
  h.dataset.room = "1"; if (host.theme) { h.dataset.theme = host.theme; if (/^(stamps|simple|kite|ink|works|acting|table)$/.test(host.skin)) window.pbDress?.(host.skin).then(() => (h.dataset.skin = host.skin), () => {}); else if (host.skin) h.dataset.skin = host.skin; else delete h.dataset.skin; }
  let R = null, stale = false, touched = false, asked = false, going = false, open = false, got = null, catching = null, timer = 0, moved = Date.now(), meterOn = null, through = false, hot = false, began = false, base = "", auto = false, told = false;
  const seen = (n) => n && !n.closest("[hidden]"), ask = () => $("dialog[open]"), text = (n) => n.textContent.trim();

  /* The button that does the tool's work */
  const goOf = () => (id === "words-from-picture" && $$(".run .btn", root).find((n) => seen(n) && /^Save/.test(text(n)))) || $$(".run .btn:not(.ghost), .dock .go", root).find((n) => seen(n) && !n.closest(".meter")) || (!one && $$(".work .step .acts > .btn:not(.ghost):not(.small)", root).filter((n) => seen(n) && !n.closest(".drop,.out,.meter,.fx")).at(-1)) || null;
  const saves = () => $$(".out .btn", root).filter((n) => seen(n) && /^Download/.test(text(n)) && !n.closest(".outs"));
  /** What can go back now: {outs or buttons to press for it, warn}. */
  const result = () => {
    if (R && R.box.isConnected && !R.box.hidden && !stale && !R.box.querySelector(".verdict.old")) return R;
    if (got) return got; const l = saves().filter((n) => !R?.box.contains(n)); return l.length ? { press: l, n: l.length } : null;
  };
  /** The papers of the page tools: which, in what order, how they lie. The same again after Undo. */
  const pages = () => $$(".pages .thumbs li", root).map((n) => n.dataset.id + n.style.getPropertyValue("--sx") + n.style.getPropertyValue("--sy")).join();
  const dirty = () => { const e = new Event("beforeunload", { cancelable: true }); dispatchEvent(e); return e.defaultPrevented || touched || !!(R && !R.box.hidden) || !!result() || (began && pages() !== base) || !!goOf()?.disabled && !!$(".meter:not([hidden]):not(.bad)", root); };
  const give = (r) => { let outs = r.outs; if (r.press) { catching = []; for (const b of r.press) b.click(); outs = catching; catching = null; } if (outs?.length) host.done(outs, didOf(id), r.flat); };
  function press() {
    if (ask()) return; const r = result(); if (r) return Date.now() - (r.at || 0) > 700 && give(r); // a double press must not skip a note
    const go = goOf(); if (!go || go.disabled) return; if (one && id !== "merge-pdf" && !dirty()) return host.tell("Nothing is changed yet.");
    document.activeElement?.blur?.(); asked = one; go.click(); look();
  }

  /* Tidy: what the bar does already, and the step for choosing a file, are put away */
  function tidy() {
    const box = $(".drop", root), step = box?.closest(".step"), first = !MANY.has(id) && box && (step ? step === $(".step", root) : box.closest(".start"));
    if (first) {
      const bad = $$(".bad, .fx", box).some((n) => !n.closest("[hidden]") && text(n)), on = open && document.body.classList.contains("busy") && !bad;
      if (on && !box.hidden) { box.hidden = true; box.rm = 1; } else if (!on && box.rm) { box.hidden = false; box.rm = 0; }
      if (step) { const rest = [...step.children].some((n) => n.tagName !== "H2" && n !== box && !n.hidden && text(n) && !n.matches(".ed-file,p.small,p.acts,.files:not(:has(li + li))")); step.classList.toggle("rm-off", on && !rest);
        if (on && id !== "protect-pdf" && !$(".rm-key", root) && /opened with its password/.test(step.textContent)) step.after(el("p.note.rm-key", {}, "This PDF was opened with its password. The copy that goes back has none.")); }
    }
    for (const n of $$(".step > h2", root)) { const t = n.firstChild; if (t?.nodeType === 3 && /^\d+\. /.test(t.data)) t.data = t.data.replace(/^\d+\. /, ""); }
    const go = goOf(); for (const n of $$(".rm-go", root)) if (n !== go) n.classList.remove("rm-go"); go?.classList.add("rm-go");
    for (const n of $$(".out .btn, .out .outs .btn", root)) if (/^(Download|Put on the desk|Earlier versions|Share$)/.test(text(n))) n.classList.add("rm-off");
    for (const n of $$(".run", root)) n.classList.toggle("rm-off", !n.querySelector(".meter:not([hidden])") && ![...n.children].some((c) => !c.hidden && !c.matches("h2,.meter") && (c.matches(".acts") ? [...c.children].some((x) => !x.hidden && !x.matches(".rm-go,.rm-off")) : text(c))));
    // The honest line, always beside a signature
    if ((id === "sign-pdf" || $('.ob[aria-label^="Signature"],.ob[aria-label^="Initials"]', root)) && !$(".rm-sign", root)) { const n = $(".ed", root)?.closest(".step"), old = id === "sign-pdf" && $(".sv > .note", root); if (n) { n.append(el("p.rm-sign", {}, "This is a picture of your signature. It is not a digital certificate, which some offices ask for.")); old && old.classList.add("rm-off"); } }
    if (!told && $('.ob[aria-label^="Signature"],.ob[aria-label^="Initials"]', root)) { told = true; host.tell("Drag it to where you sign."); }
    if (!told && $('.ob[aria-label^="Picture"]', root)) { told = true; host.tell("Drag it to its place. Pull a corner to resize it."); }
    if (id === "redact-pdf") for (const n of $$(".rd-side > p.small", root)) if (n.textContent.includes("Remove for good”")) n.textContent = n.textContent.replace("Remove for good", "Put it back");
    const m = $$(".meter", root).find((n) => seen(n)); if (m !== meterOn) { meterOn = m; m?.scrollIntoView({ block: "nearest" }); }
  }
  function look() {
    timer = 0; if (going) return; tidy(); const go = goOf(), r = result(), s = { act: host.title || ACT[id]?.[0] || own, off: !!ask() };
    if (go && open && !began) { began = true; base = pages(); scrollTo(0, 0); first(); }
    if (r) { const n = r.press ? r.n : r.outs.length; Object.assign(s, { label: "Put it back", sub: r.warn ? "Read the note first" : n > 1 ? `${plural(n, "file")} go into the ZIP` : /^(pdf-to-|extract-|split-|words-|pdf-word|pdf-size)/.test(id) ? "Goes into the ZIP" : "Goes back to its place" }); }
    else if (go) { const busy = go.disabled && meterOn && !meterOn.classList.contains("bad"); s.off ||= go.disabled; if (id === "words-from-picture" && !$("textarea", root)?.value.trim()) { s.off = true; clearTimeout(timer); timer = setTimeout(look, 500); } s.label = one ? (busy ? "Saving…" : "Put it back") : busy ? "Working…" : text(go).replace(/^\+ /, "") || "Start"; s.quiet = one && id !== "merge-pdf" && !busy && !dirty(); s.sub = one || id === "rename-files" ? "Goes back to its place" : "You see the result first"; }
    else if (one ? open && Date.now() - moved > 1500 && !$(".step:not([hidden]) .muted", root) : Date.now() - moved > 1200) { Object.assign(s, { label: "Back", view: true, sub: "Nothing in the ZIP changes" }); }
    else { Object.assign(s, { label: "Put it back", off: true, sub: "Opening…" }); timer = setTimeout(look, 400); }
    host.show(s);
  }
  /** The job they came for starts by itself: the signature, or the picture. */
  async function first() {
    const b = { sign: "Signature", image: "Picture" }[await host.begin()], n = b && $$(".ed-bar .tb", root).find((x) => text(x) === b); if (!n || going || ask()) return;
    auto = true; try { n.click(); } finally { auto = false; }
  }
  const later = () => { moved = Date.now(); if (!timer) timer = setTimeout(look, 40); };

  document.addEventListener("pb-result", ({ detail: { box, outs, o } }) => {
    const flat = o.note === FLAT, warn = !!((o.note && !flat && !PLAIN.test(o.note)) || o.html || o.left?.length); R = { box, outs, warn, flat, at: Date.now() }; got = null; stale = false;
    if (asked && !warn) { asked = false; return give(R); } asked = false; look();
    box.scrollIntoView({ block: "start" }); const v = $(".verdict", box); if (v) { v.tabIndex = -1; v.focus({ preventScroll: true }); }
  });
  // A page that saves without the usual result: what it would download can go back. Extra downloads of the editing tools stay downloads.
  download.room = (blob, name) => { if (catching) return catching.push({ blob, name }); if (one || result()?.press) return false; got = { outs: [{ blob, name }], at: Date.now() }; toast("Ready. Press “Put it back” to keep it in the ZIP."); look(); return true; };
  root.addEventListener("input", (e) => { if (e.isTrusted && open) touched = true; got = null; later(); }, true);
  for (const k of ["click", "change", "keyup"]) root.addEventListener(k, (e) => {
    if (!e.isTrusted) return; if (k !== "change" && e.target.closest?.(".cr-stage")) touched = true;
    if (R && !R.box.sig && !stale && !R.box.contains(e.target) && !/^(Tab|Shift|Escape)$/.test(e.key || "") && !e.target.closest?.(".meter")) { stale = true; R.box.late?.(true); later(); }
  }, true);

  /* Leaving: Escape goes to what is open in the tool first */
  addEventListener("keydown", (e) => { hot = e.key === "Escape" && !!(ask() || document.fullscreenElement || $(".thumbs .on, .vw.fill, .vw.auon, .vw.rfon, .st-on", root) || (e.target.type === "search" && e.target.value)); }, true);
  addEventListener("keydown", (e) => { if (e.key === "Escape" && !e.defaultPrevented && !e.isComposing && !hot && !going) { e.preventDefault(); host.back(); } });
  addEventListener("beforeunload", (e) => { if (going) e.stopImmediatePropagation(); });
  document.addEventListener("click", (e) => {
    const i = e.target; if (i.matches?.("input[type=file]")) return pick(e, i);
    const a = i.closest?.("a[href]"); if (!a || a.hasAttribute("download") || a.target === "_blank" || a.origin !== location.origin || a.pathname === location.pathname || a.protocol === "blob:") return;
    if (new RegExp(`^${h.dataset.base}(?!about/|privacy/|clear-browser/|assets/)[\\w-]+/$`).test(a.pathname)) { e.preventDefault(); host.pass({ files }); location.replace(a.href); } else a.target = "_blank";
  }, true);

  /* A picture from the same ZIP, or from the device */
  function pick(e, i) {
    const self = auto; if (through || (!host.others && !self)) return; e.preventDefault(); e.stopPropagation();
    const phone = matchMedia("(pointer:coarse)").matches ? "From this phone" : "From this computer", raw = () => { through = true; try { i.click(); } finally { through = false; } };
    const go = async (l) => {
      l = [...l].filter((f) => takesKind(i.accept || "*", f)); if (!l.length && !self && (navigator.userActivation?.isActive ?? true)) return raw(); // without a fresh tap the browser would not open its chooser
      const urls = [], pics = /image/.test(i.accept);
      const list = el("ul.rm-pick", {}, l.slice(0, 200).map((f) => { const p = f.type.startsWith("image/") && l.length < 61; let u; if (p) urls.push((u = URL.createObjectURL(f))); const b = el("button", { type: "submit" }, p ? el("img", { src: u, alt: "", loading: "lazy" }) : el("i"), el("span", {}, f.name)); b.b = { value: () => f }; return el("li", {}, b); }));
      const r = await dialog(pics ? "Which picture?" : "Which file?", el("div", {}, l.length ? [el("h3", {}, "From this ZIP"), list] : el("p", {}, pics ? "There is no picture in this ZIP." : "There is no such file in this ZIP.")), [{ label: phone, value: () => "raw" }, { label: "Cancel", ghost: true, value: () => null }]); urls.forEach((u) => URL.revokeObjectURL(u));
      if (r === "raw") return raw(); if (!r) return; const t = new DataTransfer(); t.items.add(new File([r], r.name, { type: r.type })); i.files = t.files; i.dispatchEvent(new Event("change", { bubbles: true }));
    };
    let l; try { l = host.others?.(); } catch { l = []; } l?.then ? l.then(go, () => go([])) : go(l || []);
  }
  // A file dropped or pasted beside the tool would take the place of the one from the ZIP.
  for (const k of ["drop", "dragover"]) document.body.addEventListener(k, (e) => { if ($(".drop", root)?.rm && [...(e.dataTransfer?.types || [])].includes("Files")) { e.preventDefault(); e.stopPropagation(); } });
  addEventListener("resize", () => { const a = document.activeElement; if (a?.matches?.("input,textarea,select,[contenteditable]") && innerWidth < 900) setTimeout(() => a.scrollIntoView({ block: "nearest" }), 60); });

  return { async start(work, had) {
    new MutationObserver(later).observe(document.body, { subtree: true, childList: true, characterData: true, attributes: true, attributeFilter: ["hidden", "disabled", "class", "open"] });
    host.ready({ press, dirty, said: () => (R ? didOf(id) : ""), leaving: () => { going = true; }, focus: () => { const m = $("#main"); window.focus(); m?.focus({ preventScroll: true }); } }); look();
    try { await work; } catch (e) { console.error(e); } open = true; scrollTo(0, 0); later();
  } };
}
