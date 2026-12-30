// Open a ZIP: a zipped bag. Pull it open, fix the papers inside, zip it up again. The ZIP is read by own/unzip.js, what is open lives in zip-work.js, what can be done in zip-acts.js, a tool inside the ZIP in zip-room.js.
import { $, $$, el, L, plural, stem, size, download, canvasOf, toBlob } from "./core.js";
import { dialog, fields, errorText, handTo } from "./ui.js";
import { catalogue } from "../tool.js";
import { openZip, packZip } from "./own/unzip.js";
import { startWork, restoreWork } from "./zip-work.js";
import { actsFor, actsForMany, runMany, look, letGo, stopLooks, sealed, fileFor } from "./zip-acts.js";
import { art, hasArt, paper } from "./zipdesk-art.js";

const BIG = 5e8, FIND = 21, FOLD = 40, wideQ = matchMedia("(min-width:900px)"), calmQ = matchMedia("(prefers-reduced-motion:reduce)"), touch = matchMedia("(hover:none)").matches, wide = () => wideQ.matches;
const wait = (t) => new Promise((r) => setTimeout(r, calmQ.matches ? 0 : t)), mb = size, files = (n) => plural(n, "file");
const svg = (s) => { const t = document.createElement("template"); t.innerHTML = s; return t.content.firstChild; }, ico = (d, w = 3) => svg(`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="${w}" aria-hidden="true"><path d="${d}"/></svg>`);
const X = () => ico("M5 5l14 14M19 5L5 19"), PLUS = () => ico("M12 3v18M3 12h18", 3.4), TICK = () => ico("M4 12.500l5 5L20 6.500", 3.6), ZIP = () => svg(`<svg viewBox="0 0 26 26" aria-hidden="true"><path d="M2 5h5v7H2zM10 5h5v7h-5zM6 14h5v7H6zM14 14h5v7h-5z" fill="#0D1B5E"/><path d="M19 8h5v10h-5z" fill="#FF6B35"/></svg>`);
const btn = (cls, label, onclick, at = {}) => el("button" + cls, { type: "button", onclick, ...at }, label), lnk = (label, fn, at) => btn(".zd-lnk", label, fn, at), ib = (label, icon, fn, at) => btn(".zd-ib", icon, fn, { "aria-label": label, ...at });
const KIND = { pdf: "PDF", pic: "Photo", doc: "Word", sheet: "Excel", slides: "Slides", text: "Text", zip: "ZIP", other: "Other file" }, ext = (n) => /\.[^.\s]{1,8}$/.exec(n)?.[0] || "";

export default { "open-zip": { mount } };
async function mount(root) {
  const R = el("div.zd"), say = el("div.zd-say", { role: "status" }), tray = el("dialog.zd-sheet"), pick = el("input.vh", { type: "file", multiple: true, tabindex: "-1", "aria-hidden": "true" });
  root.append(pick, R, say, tray); pick.onchange = () => { const l = [...pick.files], at = pick.into; pick.value = ""; if (l.length) (W && !shutNow ? add(l, at) : take(l)); };
  let W = null, off = null, shutNow = true, sel = new Set(), at = null, all = false, job = null, q = "", more = new Set(), nodes = new Map(), locked = false, turn = 0, eye = null, zipped = false, sayT, cur = new Map(), S = {};
  const get = (id) => W?.items.find((f) => f.id === id), picked = () => W.items.filter((f) => sel.has(f.id)), changed = () => W.changes();
  const choose = (accept, into) => { pick.accept = accept; pick.into = into; pick.click(); };

  /* ---------- Messages ---------- */
  function tell(text, act) {
    clearTimeout(sayT); say.replaceChildren(el("span", {}, text), ...(act ? [lnk(act.label, () => { hush(); act.run(); })] : [])); say.classList.add("on"); sayT = setTimeout(hush, act ? 9000 : 5000);
  }
  const hush = () => { clearTimeout(sayT); say.classList.remove("on"); say.replaceChildren(); };
  const undoIt = async () => { const what = await W.undo(); if (what) tell("Undone."); draw(); if (document.activeElement === document.body) $(".zd-open[tabindex='0']", S.list)?.focus({ preventScroll: true }); }, undo = () => (W.canUndo ? { label: "Undo", run: undoIt } : undefined);

  /* ---------- The shut bag ---------- */
  /** kids: a white card in the middle instead of the heading and the tag. */
  function shut(kids, { closing = false, name = "" } = {}) {
    turn++; stopLooks(); eye?.disconnect(); shutNow = true; hush(); if (tray.open) tray.close();
    document.body.classList.remove("zd-out"); document.body.classList.toggle("zd-on", !!W);
    const foot = el("span", { role: "status" }, W || kids ? "" : "Or drop it anywhere. Your files stay on this device."), sample = lnk("Try a sample ZIP", async () => take([await makeSample()], true), { hidden: !!W || closing });
    const tag = kids || closing ? null : btn(".zd-tag", "Open a ZIP", () => choose(".zip,application/zip,application/x-zip-compressed,.pdf,image/*"));
    const slider = el("div.zd-pull", {}, svg(`<svg viewBox="0 0 62 62" aria-hidden="true"><path fill="#FF6B35" d="M6 14l22-8h22l6 12v26l-6 12H28L6 48z"/><path fill="#B93A0C" d="M22 26h26v10H22z"/></svg>`), tag);
    const card = kids && el("div.zd-card.plate", { tabindex: "-1" }, kids), peek = kids || closing ? null : el("div.zd-peek", { "aria-hidden": "true" }, ["pdf", "pic", "form", "sheet"].map((k) => el("i", {}, svg(paper(k)))));
    const bag = el("section.zd-bag" + (closing ? ".parted" : ""), { "aria-label": "Open a ZIP" }, el("div.zd-half.t", {}, el("div.zd-in", {}, kids || closing ? el("h1.vh", {}, name || "Open a ZIP") : [el("h1", {}, "Fix what’s inside a ZIP."), el("p.zd-sub", {}, "Sign, fill in, shrink or rename the files. Then zip it up again.")]), el("i.zd-teeth")), peek, el("div.zd-half.b", {}, el("i.zd-teeth.up")), slider, card, el("div.zd-after", {}, el("div.zd-in", {}, foot, sample)));
    R.replaceChildren(bag); if (card) card.focus({ preventScroll: true }); if (kids || closing) scrollTo(0, 0);
    const to = (p) => (slider.style.left = `calc(${p * 100}% - ${p * 62}px)`);
    return (S = { bag, foot, slider, tag, peek, to, part: async () => { peek?.classList.add("gone"); bag.classList.add("parted"); await wait(420); }, stop: (fn) => { const b = lnk("Stop", fn); S.t = setTimeout(() => foot.after(b), 2000); return () => { clearTimeout(S.t); b.remove(); }; } });
  }
  const card = (title, body, ...acts) => [el("h2", {}, title), ...body.map((b) => (typeof b === "string" ? el("p", {}, b) : b)), el("div.zd-row", {}, acts)];
  const again = (label = "Choose another ZIP") => btn(".btn", label, () => { shut(); choose(".zip,application/zip"); });
  const quiet = (t) => el("p.zd-quiet", {}, t);

  /* ---------- Opening ---------- */
  const isZip = (f) => /\.zip$/i.test(f.name) || /zip-compressed$|^application\/zip$/.test(f.type);
  /** Anything dropped, chosen, pasted or sent here while no ZIP is open. */
  async function take(list, sample) {
    list = [...list]; if (!list.length) return;
    if (W) { if (!(await leave())) return; }
    const z = list.find(isZip), rest = list.filter((f) => f !== z);
    if (!z) { const odd = await kindOf(list[0]); if (list.length === 1 && odd) return shut(card(`This is a ${odd} file.`, ["We open only ZIP. Unpack it on your device first, then drop the files here."], again())); return fill(list); }
    await open(z, rest, sample);
  }
  async function kindOf(f) { const b = new Uint8Array(await f.slice(0, 8).arrayBuffer()), s = String.fromCharCode(...b); return s.startsWith("Rar!") ? "RAR" : s.startsWith("7z\xBC\xAF") ? "7Z" : /\.(rar|7z)$/i.test(f.name) ? ext(f.name).slice(1).toUpperCase() : ""; }
  /** Papers without a ZIP start a new, empty one. */
  async function fill(list) {
    const z = new File([await packZip([])], "My papers.zip", { type: "application/zip" });
    await begin(z, await openZip(z), {}); await into(list); enter(true);
  }
  async function open(file, rest, sample) {
    const ctrl = new AbortController(), s = shut(undefined, {}); s.tag.remove(); s.bag.classList.add("busy"); $(".zd-after .zd-lnk", s.bag).hidden = true; s.foot.textContent = "Reading the list."; const mine = turn; s.to(0.12);
    const un = s.stop(() => { ctrl.abort(); shut(); });
    let zip, password; const stay = () => turn === mine;
    try {
      zip = await openZip(file, { signal: ctrl.signal }); if (!stay()) return; s.foot.textContent = `Reading the list. ${files(zip.count)}.`; s.to(0.4);
      if (file.size > BIG || zip.total > BIG) { un(); if (!(await ask((ok) => card(`That is a big one. ${mb(Math.max(file.size, zip.total))}.`, ["We can open it, but this tab cannot remember it. If the tab closes, your changes are lost. Zip it up often."], btn(".btn.zd-sun", "Open it", () => ok(true)), btn(".btn.ghost", "Choose another", () => ok(false)))))) return again().click(); }
      const doc = file.size < BIG && zip.list.some((i) => i.path === "[Content_Types].xml") && [["word/", "Word", "word-to-pdf", ".docx"], ["xl/", "Excel", "excel-to-pdf", ".xlsx"], ["ppt/", "PowerPoint", "powerpoint-to-pdf", ".pptx"]].find(([d]) => zip.list.some((i) => i.path.startsWith(d)));
      if (doc) { un(); const name = (/^[AEIOU]/.test(doc[1]) ? "an " : "a ") + doc[1] + " file"; if (!(await ask((ok) => card(`This is ${name}, not a ZIP.`, ["Its name ends in .zip, but there is a document inside."], btn(".btn.zd-sun", `Open it as ${name}`, async (e) => { e.currentTarget.disabled = true; try { await handTo(`${document.documentElement.dataset.base}${doc[2]}/`, [{ name: stem(file.name).replace(/\.(docx|xlsx|pptx)$/i, "") + doc[3], blob: file }]); } catch { ok(true); } }), btn(".btn.ghost", "Open it as a ZIP", () => ok(true)))))) return; }
      if (zip.locked) { un(); password = await askKey(zip); if (password === null) return shut(); }
      if (shutNow && S !== s) { const p = shut(null, {}); p.tag?.remove(); p.peek?.remove(); p.bag.classList.add("busy"); p.foot.textContent = "Drawing the first pages."; p.to(0.5); }
      const now = turn; await begin(file, zip, { password: password || undefined });
      if (rest.length) await into(rest);
      // The first pages are drawn before the bag opens, so that it opens on real papers. It never waits long for them.
      const first = W.items.filter((f) => /pdf|pic/.test(f.kind) && f.state === "ok").slice(0, wide() ? 8 : 4); let n = 0; S.foot.textContent = "Drawing the first pages."; S.to(0.6);
      await Promise.race([Promise.all(first.map((f) => seen(f).then((r) => letGo(r?.thumb)).then(() => S.to(0.6 + 0.36 * (++n / first.length))))), new Promise((r) => setTimeout(r, 2500))]);
      un(); if (turn !== now || !W) return; S.to(1); S.foot.textContent = ""; await S.part(); enter(true);
      if (sample) tell("A made-up ZIP to try things on."); else if (rest.length) tell(`${files(rest.length)} added to it.`, undo());
    } catch (e) { un(); if (e?.name === "AbortError" || ctrl.signal.aborted) return; W = null; trouble(e); }
  }
  /** Shows a card in the shut bag and waits for its answer. */
  const ask = (make) => new Promise((r) => shut(make(r)));
  function askKey(zip) {
    const some = zip.list.some((i) => !i.dir && !i.locked && i.ok !== false), n = zip.list.filter((i) => i.locked).length, all = zip.list.filter((i) => !i.dir).length;
    return ask((ok) => {
      const i = el("input", { type: "password", id: "zd-pw", autocomplete: "off", autocapitalize: "none", spellcheck: "false" }), bad = el("p.bad", { role: "alert", hidden: true }), go = el("button.btn.zd-sun", { type: "submit" }, "Open it");
      const form = el("form", { onsubmit: async (e) => { e.preventDefault(); const no = (t) => { bad.textContent = t; bad.hidden = false; i.focus(); i.select(); }; if (!i.value) return no("Type the password first."); go.disabled = true; try { if (await zip.check(i.value)) return ok(i.value); no("That password did not open it. Check capitals and spaces."); } catch (e) { no(errorText(e)); } finally { go.disabled = false; } } },
        el("h2", {}, some && n < all ? `${n} of ${all} files have a password.` : "This ZIP has a password."), el("label.zd-lab", { for: i.id }, "Password"), i, bad, quiet("Used on this device only, and forgotten when you close the page. The new ZIP has no password."), el("div.zd-row", {}, go, some ? btn(".btn.ghost", "Open the rest", () => ok("")) : btn(".btn.ghost", "Choose another ZIP", () => { ok(null); choose(".zip,application/zip"); })));
      setTimeout(() => i.focus(), 0); return form;
    });
  }
  function trouble(e) {
    const k = e?.kind, T = {
      notzip: [e?.what ? `This is a ${e.what}.` : "This is not a ZIP.", /PDF/.test(e?.what) ? "Only its name says ZIP. Rename it so it ends in .pdf, then it opens in all our tools." : e?.what ? "We open only ZIP. Unpack it on your device first, then drop the files here." : "Its name ends in .zip, but there is no ZIP inside. Ask for the file again."], damaged: ["This ZIP is damaged.", "Its list of files cannot be read. Often the download stopped half way. Download it again, then try once more."],
      huge: [e?.total ? `This ZIP opens to ${mb(e.total)}.` : "This ZIP opens to far too much.", "That is too much for a browser, and it can be a trick. Nothing was opened."], many: ["This ZIP holds too many files.", "That is too much for a browser. Nothing was opened."],
      method: ["This ZIP is packed in a way we cannot read.", "Unzip it on your device, then drop the files here."], encrypted: ["This ZIP is locked in a way we cannot read.", "Unzip it on your device with the password, then drop the files here."], password: ["That password did not open it.", "Check capitals and spaces, then open the ZIP again."],
    }[k] || ["This ZIP did not open.", errorText(e)];
    shut(card(T[0], [T[1]], again()));
  }
  async function begin(file, zip, o) { off?.(); W = await startWork(file, zip, o); zipped = false; locked = !!o.password; hold(); }
  function hold() { reset(); let due = 0; off = W.onchange(() => { if (due || shutNow || job) return; due = 1; queueMicrotask(() => { due = 0; if (W && !shutNow) draw(); }); }) || null; }
  const reset = () => { sel.clear(); at = null; all = false; q = ""; more.clear(); nodes.clear(); cur.clear(); };
  async function into(list, folder) { const ids = await W.add(list, { folder }); return ids; }
  async function add(list, folder) {
    try { const ids = await into(list, folder); draw(); tell(ids.length === 1 ? `${get(ids[0])?.name || "The file"} added.` : `${files(ids.length)} added.`, undo()); show(ids[0]); } catch (e) { tell(errorText(e)); }
  }

  /* ---------- The open bag ---------- */
  function enter(fall) {
    turn++; shutNow = false; document.body.classList.add("zd-out", "zd-on"); const main = el("div.zd-main" + (fall && !calmQ.matches ? ".fall" : ""));
    S = { bar: el("header.zd-bar"), main, moves: el("div"), find: el("div"), list: el("div.zd-lay"), foot: el("div.zd-foot"), dock: el("aside.zd-dock.zd-panel", { "aria-label": "What you can do" }), hint: el("p.vh", { id: "zd-hint" }, "Arrow keys move between files. Enter shows what it can do. Space picks it. Delete removes it.") };
    main.append(S.hint, S.moves, S.find, S.list); R.replaceChildren(S.bar, el("div.zd-room", {}, main, S.dock), S.foot);
    eye?.disconnect(); eye = new IntersectionObserver((l) => { for (const e of l) { const n = e.target.node; n.near = e.isIntersecting; if (n.near) thumb(n); else drop(n); } }, { rootMargin: "500px 0px" });
    nodes.clear(); scrollTo(0, 0); draw(); if (fall) setTimeout(() => main.classList.remove("fall"), 1200); $(".zd-open", S.list)?.focus({ preventScroll: true }); readAhead(turn);
  }
  const EMPTY = "Empty file", what = (f) => (f.state === "bad" ? (f.size ? "Will not open" : EMPTY) : f.kind === "pdf" && f.form ? "PDF form" : /^\.[ct]sv$/i.test(ext(f.name)) ? "Table" : f.kind === "other" ? (ext(f.name).slice(1).toUpperCase() || "Other") + " file" : KIND[f.kind] || "File");
  const face = (f) => (f.state === "bad" ? "bad" : f.state === "locked" ? "locked" : f.kind === "pdf" && f.form ? "form" : f.kind);
  const stickers = (f) => (f.state === "bad" ? [f.size ? "Will not open" : EMPTY] : f.state === "locked" ? [f.sealed ? "Locked in the ZIP" : "Locked"] : f.did.length ? f.did.slice(-2) : f.added ? ["New"] : []);

  function draw() {
    if (!W || shutNow) return; for (const id of [...sel]) if (!get(id)) sel.delete(id); if (at != null && !get(at)) at = null;
    const bar = [el("div.zd-in", {}, el("div.zd-t", {}, el("h1", {}, W.name), el("p", {}, `${files(W.items.length)}, ${mb(W.items.reduce((a, f) => a + f.size, 0))}`)), ib("Add files to this ZIP", PLUS(), () => choose("", lastFolder())), ib("Close this ZIP", X(), close)), el("i.zd-teeth")];
    const had = document.activeElement?.getAttribute?.("aria-label"); S.bar.replaceChildren(...bar); if (had && S.bar.contains(document.activeElement) === false && /this ZIP$/.test(had)) $(`[aria-label="${had}"]`, S.bar)?.focus();
    S.moves.replaceChildren(...(wide() || q ? [] : moves()));
    if (W.items.length >= FIND || q) { if (!S.find.firstChild) S.find.append(el("label.zd-find", {}, el("span.vh", {}, "Find a file by name"), el("input", { type: "search", id: "zd-q", placeholder: "Find a file by name", autocomplete: "off", value: q, oninput: (e) => { q = e.target.value.trim(); groups(); } }))); } else S.find.replaceChildren();
    groups(); if (!($("#zd-ren", S.dock)?.of === at && at != null && !sel.size) && !(all && sel.size === 0 && $(".zd-allt", S.dock)?.of === at)) dock(); foot(); if (!wide() && tray.open && tray.of === "file" && !$("#zd-ren, .zd-allt", tray)) at == null ? tray.close() : sheet("file", one(get(at)));
  }
  const lastFolder = () => get(at)?.folder;
  function groups() {
    const y = document.activeElement, w = q.toLowerCase(), out = [], live = new Set(); let i = 0;
    for (const g of W.groups()) {
      const l = g.ids.map(get).filter((f) => f && (!w || f.name.toLowerCase().includes(w))); if (!l.length) continue; const key = g.name, cut = l.length > FOLD && !more.has(key) && !w, vis = cut ? l.slice(0, FOLD) : l, every = l.every((f) => sel.has(f.id));
      let box = S.boxes?.get(key); if (!box) { box = { h: el("h2"), n: el("span"), pick: lnk("", () => { const ids = box.ids, on = !ids.every((x) => sel.has(x)); for (const x of ids) on ? sel.add(x) : sel.delete(x); hush(); draw(); }), ul: el("ul.zd-grid"), more: lnk("", () => { const k = box.shown; more.add(key); groups(); $$(".zd-open", box.ul)[k]?.focus(); }) }; box.root = el("section", { "data-folder": key }, el("div.zd-fold", {}, box.h, box.n, box.pick), box.ul, el("div", {}, box.more)); (S.boxes ||= new Map()).set(key, box); }
      box.root.className = "zd-group" + (l.length < 4 ? " n" + l.length : ""); box.ids = l.map((f) => f.id); box.folder = g.folder; box.shown = vis.length; box.h.textContent = g.name || "Loose files"; box.n.textContent = l.length; box.pick.textContent = every ? "Pick none" : "Pick all"; box.pick.setAttribute("aria-label", `${every ? "Pick none" : "Pick all"} in ${g.name || "Loose files"}`); box.more.hidden = !cut; box.more.textContent = `Show all ${l.length}`;
      const lis = vis.map((f) => { live.add(f.id); return node(f, i++).li; }); if (box.ul.children.length !== lis.length || lis.some((n, k) => box.ul.children[k] !== n)) box.ul.replaceChildren(...lis);
      // One stop for the Tab key in each folder. Arrow keys do the rest.
      const c = vis.some((f) => f.id === cur.get(key)) ? cur.get(key) : vis[0].id; for (const f of vis) nodes.get(f.id).open.tabIndex = f.id === c ? 0 : -1; out.push(box.root);
    }
    for (const [id, n] of nodes) if (!live.has(id)) { eye.unobserve(n.li); drop(n); nodes.delete(id); }
    if (!w && W.items.length && W.items.every((f) => f.state === "bad")) out.unshift(el("p.zd-hid.zd-trick", {}, "These files are damaged, or this ZIP is a trick. Nothing was opened."));
    const hidden = W.hidden.length, twin = W.renamed;
    if (twin.length && !w && out.length) out.unshift(el("p.zd-hid", {}, `${twin.length === 1 ? `“${twin[0].was}” is now` : `${plural(twin.length, "file")} have a new name, such as`} “${twin[0].name}”. Another file in the folder has the same name, and capital letters make no difference on Windows and Mac.`));
    if (!out.length) out.push(w ? el("p.zd-none", {}, `No file here has “${q}” in its name.`) : el("div.zd-none", {}, el("p", {}, W.items.length || changed().length ? "Nothing is left in this ZIP. Add files to fill it." : "This ZIP is empty. Add files to fill it."), btn(".btn.zd-sun", "Add files", () => choose(""))));
    if (hidden && !w) out.push(el("p.zd-hid", {}, `${plural(hidden, "hidden system file")} ${hidden === 1 ? "is" : "are"} left out. `, lnk(hidden === 1 ? "Keep it" : "Keep them", () => { W.keepHidden(); draw(); tell("They go into the new ZIP too.", { label: "Undo", run: () => { W.keepHidden(false); draw(); } }); })));
    if (S.list.children.length !== out.length || out.some((n, k) => S.list.children[k] !== n)) S.list.replaceChildren(...out); if (y?.isConnected && y !== document.activeElement && S.list.contains(y)) y.focus({ preventScroll: true });
  }
  function node(f, i) {
    let n = nodes.get(f.id);
    if (!n) {
      const pic = el("span.zd-pic"), stk = el("span.zd-stk"), cap = el("span.zd-cap"), sm = el("span.zd-sm"), open = el("button.zd-open", { type: "button", "aria-describedby": "zd-hint", onclick: (e) => { if (n.held) { n.held = false; return e.preventDefault(); } if (e.shiftKey || e.ctrlKey || e.metaKey) return flip(f.id); openFile(f.id, !e.detail); }, onfocus: () => { const g = open.closest(".zd-group"); if (!g) return; cur.set(g.dataset.folder, f.id); for (const x of $$(".zd-open", g)) x.tabIndex = x === open ? 0 : -1; } }, el("span.zd-leaf", {}, pic, stk), cap, sm), tick = el("button.zd-tick", { type: "button", tabindex: "-1", onclick: () => flip(f.id) }, el("i", {}, TICK()));
      n = { id: f.id, li: el("li.zd-pap", {}, open, tick), open, tick, pic, stk, cap, sm, sig: "", near: false }; n.li.node = n; open.dataset.f = f.id;
      hold_(n); nodes.set(f.id, n); eye.observe(n.li);
    }
    f = get(f.id); const on = sel.has(f.id), st = stickers(f), sig = [f.name, f.size, f.state, f.form, f.pages, st.join(), f.kind, on, at === f.id && wide()].join("|"); if (sig === n.sig) return n; n.sig = sig;
    n.li.style.setProperty("--i", Math.min(i, 14)); n.li.classList.toggle("on", on); n.li.classList.toggle("here", at === f.id && wide() && !sel.size); n.tick.setAttribute("aria-pressed", String(on)); n.tick.setAttribute("aria-label", "Pick " + f.name);
    n.cap.textContent = f.name; n.sm.textContent = `${what(f)}, ${mb(f.size)}`;
    const now = st.join(); if (now !== n.st) { n.stk.replaceChildren(...st.map((t, k) => el("b" + (f.state === "bad" ? ".bad" : "") + (n.st != null && k === st.length - 1 ? ".new" : ""), {}, t))); n.st = now; }
    const fc = face(f); if (fc !== n.fc || n.of !== f.size + f.name) { n.fc = fc; n.of = f.size + f.name; n.shown = false; if (!n.pic.querySelector("canvas") || fc === "bad" || fc === "locked") n.pic.replaceChildren(svg(paper(fc))); if (n.near) thumb(n); }
    n.li.classList.toggle("photo", f.kind === "pic");
    return n;
  }
  /** A long press picks, on a touch screen. */
  function hold_(n) {
    let t, x, y; const no = () => clearTimeout(t); n.open.addEventListener("pointerdown", (e) => { n.held = false; if (e.pointerType === "mouse") return; [x, y] = [e.clientX, e.clientY]; t = setTimeout(() => { n.held = true; navigator.vibrate?.(12); flip(n.id); }, 480); });
    for (const k of ["pointerup", "pointercancel", "pointerleave"]) n.open.addEventListener(k, no); n.open.addEventListener("pointermove", (e) => { if (Math.hypot(e.clientX - x, e.clientY - y) > 9) no(); }); n.open.addEventListener("contextmenu", (e) => { if (touch) e.preventDefault(); });
  }
  /** Looks at a file once: its picture, and how many pages and boxes it has. */
  async function seen(f, o) {
    if (!/pdf|pic/.test(f.kind) || f.state !== "ok") return null; const r = await look(W, f.id, o).catch(() => null); return W && get(f.id) ? r : null;
  }
  async function thumb(n) {
    const f = get(n.id); if (!f || n.shown || n.wait) return; n.wait = true; const of = n.of, r = await seen(f, { order: () => { const b = n.li.getBoundingClientRect(); return b.bottom < 0 ? -b.bottom : Math.max(0, b.top); } }); n.wait = false; if (!n.near || !nodes.has(n.id)) return letGo(r?.thumb); if (of !== n.of) return thumb(n);
    if (r?.thumb) { n.pic.replaceChildren(r.thumb); n.shown = true; for (const m of document.querySelectorAll(".zd-mini")) if (m.dataset.id === String(n.id)) m.replaceChildren(canvasOf(r.thumb)); }
  }
  /** A picture far from the screen gives its memory back. */
  function drop(n) { if (!n.shown) return; n.shown = false; letGo($("canvas", n.pic)); const f = get(n.id); if (f) n.pic.replaceChildren(svg(paper(face(f)))); }
  /** Forms further down are found quietly, so that "Fill in 2 forms" is true. */
  async function readAhead(me) { for (const f of W.items.filter((f) => f.kind === "pdf" && f.state === "ok" && f.pages == null && f.size < 8e6).slice(0, 60)) { await new Promise((r) => (self.requestIdleCallback || setTimeout)(r)); if (me !== turn || !W || shutNow) return; if (get(f.id)?.pages == null) letGo((await seen(f, { order: 1e6 }))?.thumb); } }
  const show = (id) => { const n = nodes.get(id); if (!n) return; n.open.focus({ preventScroll: true }); n.li.scrollIntoView({ block: "center", behavior: "instant" }); };

  function flip(id, on = !sel.has(id)) { on ? sel.add(id) : sel.delete(id); if (tray.open) tray.close(); hush(); draw(); }
  const moves = () => { const l = W.ideas().sort((a, b) => (b.act === "sign") - (a.act === "sign")).slice(0, 3); return l.length ? [el("div.zd-moves", { role: "group", "aria-label": "Good next moves" }, l.map((m) => btn(".zd-move", [svg(art(m.icon)), el("span", {}, m.title, el("small", {}, m.sub))], () => idea(m))))] : []; };
  function idea(m) { const l = m.ids.map(get).filter(Boolean); if (!l.length) return; const own = actsFor(l[0]), a = (l.length > 1 && actsForMany(l).find((x) => x.id === m.act)) || [own.main, ...own.more].find((x) => x?.id === m.act); if (a) go(a, a.ids || [l[0].id]); }
  /** keys: opened by keyboard, so the focus goes on to what the file can do. */
  function openFile(id, keys) {
    at = id; all = false; if (sel.size && wide()) sel.clear(); hush();
    if (wide()) { draw(); if (keys) ($(".zd-big1", S.dock) || $(".zd-links button", S.dock) || $("button", S.dock))?.focus({ preventScroll: true }); return; } sheet("file", one(get(id)));
  }
  function sheet(of, kids, cls = "zd-panel") { tray.of = of; tray.className = "zd-sheet " + cls; const was = tray.open; tray.replaceChildren(el("div.zd-pad", {}, kids)); tray.setAttribute("aria-label", of === "file" ? get(at).name : of); if (!was) { tray.showModal(); } if (!was || !tray.contains(document.activeElement)) ($(".zd-big1", tray) || $("button,input", tray))?.focus({ preventScroll: true }); }
  tray.addEventListener("click", (e) => { if (e.target === tray) tray.close(); });
  tray.addEventListener("close", () => { const id = at; if (tray.of === "file" && !wide()) at = null; tray.replaceChildren(); if (!job && id != null) nodes.get(id)?.open.focus({ preventScroll: true }); });
  function dock() {
    if (!wide()) return S.dock.replaceChildren(); const l = picked(), f = at != null && get(at), y = S.dock.contains(document.activeElement) && document.activeElement.textContent;
    S.dock.replaceChildren(...[l.length ? many(l) : f ? one(f) : [el("h2", {}, changed().length ? "Good next moves" : "Start here"), el("p.zd-meta", {}, "Or click any file to see what it needs."), ...(moves().length ? moves() : [el("p.zd-note", {}, W.items.some((f) => f.state === "bad") ? "Click any file to work on it." : W.items.length ? "All good. Click any file to work on it." : "Add some files first.")])]].flat().filter(Boolean));
    if (y) ($$("button", S.dock).find((b) => b.textContent === y) || $("button", S.dock))?.focus({ preventScroll: true });
  }

  /* ---------- What one file can do ---------- */
  function mini(f) { const m = el("div.zd-mini", { "data-id": String(f.id) }, svg(paper(face(f)))), c = $("canvas", nodes.get(f.id)?.pic || m); if (c && c.width) m.replaceChildren(canvasOf(c)); return m; }
  const shutIt = () => { if (tray.open) return tray.close(); const id = at; at = null; all = false; draw(); nodes.get(id)?.open.focus({ preventScroll: true }); };
  function one(f) {
    const A = actsFor(f), c = changed().find((x) => x.id === f.id), inner = f.kind === "zip" && f.state === "ok", facts = [what(f), mb(f.size), f.pages && f.kind === "pdf" && plural(f.pages, "page"), f.kind === "pic" && f.w && `${f.w} by ${f.h}`].filter(Boolean).join(", ");
    const top = el("div.zd-top", {}, all ? ib("Back", ico("M15 4l-8 8 8 8"), () => { all = false; draw(); if (!wide()) sheet("file", one(get(at))); }) : mini(f), el("div", {}, el("h2", {}, all ? "All tools" : f.name), el("p.zd-meta", {}, all ? f.name : facts)), ib("Close", X(), shutIt));
    if (all) return allTools(f, A.all, top);
    const note = f.unread ? "Its name could not be read. You can rename it." : f.state === "bad" ? (W.blocked().some((b) => b.id === f.id) ? "This file is damaged in the old ZIP, so it cannot go into the new one." : !f.size ? "There is nothing in this file. Get it again from where it came. If you do nothing, it stays in the ZIP as it is." : f.kind === "pdf" ? "This file is damaged. You can try to repair it. If you do nothing, it stays in the ZIP as it is." : "This file is damaged, so nobody can work on it here.") : f.state === "locked" && f.sealed ? "This file is locked in the ZIP. It needs the password of the ZIP." : inner ? "A ZIP inside your ZIP. Take its files out to work on them." : !A.main && !f.sealed ? "There is no tool for this kind of file here. It stays in the ZIP as it is." : "";
    const big = f.sealed ? { name: "Enter the password", icon: "unlock", run: () => unlock() } : inner ? { name: "Take its files out", icon: "bag", run: () => unpack(f) } : A.main && { name: A.main.name, icon: A.main.icon || A.main.tool, run: () => go(A.main, [f.id]) };
    return [top, note && el("p.zd-note", {}, note), big && btn(".btn.zd-sun.zd-big1", [svg(art(big.icon)), big.name], big.run),
      !f.sealed && (A.more.length || A.all.length > 1) && el("ul.zd-tools", {}, A.more.map((a) => el("li", {}, btn("", [svg(art(a.icon || a.tool)), a.name], () => go(a, [f.id])))), A.all.length > A.more.length + 1 && el("li", {}, btn("", [svg(art("more")), "All tools"], () => { all = true; if (wide()) { dock(); $("button", S.dock)?.focus(); } else { sheet("file", one(get(at))); $("button", tray)?.focus(); } }))),
      el("div.zd-links", {}, c && !c.added && (c.what?.length || c.was) && lnk("Back to the original", () => orig(f.id)), lnk("Rename", (e) => rename(f, e.target.closest(".zd-panel"))), !(f.state === "locked" && f.sealed) && lnk("Save this file", () => save([f.id])), lnk("Remove", () => remove([f.id])))].filter(Boolean);
  }
  /** Every tool for a file: a field on top, and groups that open and close. */
  function allTools(f, l, top) {
    const names = [...new Set(l.map((a) => a.groupName))], flat = l.length < 9, box = el("div"), i = el("input", { type: "search", "aria-label": "Find a tool", placeholder: "Find a tool", autocomplete: "off", oninput: () => fill(), onkeydown: (e) => { if (e.key !== "Escape") return; e.preventDefault(); e.stopPropagation(); if (i.value) { i.value = ""; fill(); } else shutIt(); } }), word = new Map(); let mine = 0;
    catalogue().then((c) => { for (const t of c) word.set(t.id, `${t.name} ${t.desc} ${t.kw}`.toLowerCase()); }).catch(() => {});
    const row = (a) => el("li", {}, btn("", [hasArt(a.icon || a.tool) ? svg(art(a.icon || a.tool)) : el("i"), a.name], () => go(a, [f.id]))), list = (x) => el("ul.zd-all", {}, x.map(row));
    const fill = async () => { const me = ++mine; if (i.value.trim()) await catalogue().catch(() => {}); if (me !== mine) return; const q = i.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
      if (q.length) { const at = (a) => a.name.toLowerCase(), hit = l.filter((a) => q.every((w) => (at(a) + " " + (word.get(a.tool) || "")).includes(w))).sort((a, b) => q.every((w) => at(b).includes(w)) - q.every((w) => at(a).includes(w))); box.replaceChildren(el("p.vh", { role: "status" }, plural(hit.length, "tool")), hit.length ? list(hit) : el("p.zd-note", { role: "status" }, "No tool by that name for this file.")); }
      else box.replaceChildren(...(flat ? [list(l)] : names.map((g, k) => { const x = l.filter((a) => a.groupName === g); return el("details.zd-gr", { open: !k }, el("summary", {}, g, " ", el("span", {}, x.length)), list(x)); }))); };
    fill(); const h = el("div.zd-allt", {}, top, !flat && i); h.of = f.id; return [h, box];
  }
  async function unlock() {
    const i = el("input", { type: "password", autocomplete: "off", autocapitalize: "none", "aria-label": "Password of the ZIP" }), bad = el("p.bad", { role: "alert", hidden: true });
    if (tray.open) tray.close(); const ok = await dialog("Locked in the ZIP", el("div", {}, el("p", {}, "Enter the password of the ZIP. It is used on this device only."), i, bad), [{ label: "Open", value: async () => { if (i.value && (await W.unlock(i.value))) return true; bad.textContent = "That password did not open it. Check capitals and spaces."; bad.hidden = false; i.select(); return false; } }, { label: "Not now", ghost: true, value: () => null }]); if (ok) { locked = true; draw(); tell("Open now."); }
  }
  async function orig(id) { try { await W.original(id); if (tray.open) tray.close(); draw(); tell("Back to the original.", undo()); show(id); } catch (e) { tell(errorText(e)); } }
  function rename(f, box) {
    const h = $("h2", box), e = ext(f.name), i = el("input.zd-ren", { id: "zd-ren", value: f.name.slice(0, f.name.length - e.length), autocomplete: "off", spellcheck: "false" }), bad = el("p.zd-bad", { role: "alert", hidden: true }), keep = async () => { const why = await W.rename(f.id, i.value.trim() + e); if (why) { bad.textContent = why; bad.hidden = false; return i.focus(); } done(); if (get(f.id)?.name !== f.name0) tell("Renamed.", undo()); }, done = () => { if (tray.open) tray.close(); S.dock.replaceChildren(); draw(); show(f.id); };
    i.of = f.id; $(".zd-top", box).classList.add("ren"); f = { ...f, name0: f.name }; h.replaceChildren(el("label.vh", { for: "zd-ren" }, "New name"), i); const m = $(".zd-meta", box); m.replaceChildren(`Enter to keep.${e ? ` ${e} stays.` : ""}`); m.after(bad, el("div.zd-row", {}, btn(".btn.zd-sun", "Keep", keep), btn(".btn.zd-line", "Leave it", done)));
    i.onkeydown = (ev) => { if (ev.key === "Enter") { ev.preventDefault(); keep(); } else if (ev.key === "Escape") { ev.preventDefault(); ev.stopPropagation(); done(); } }; i.focus(); i.select();
  }
  async function remove(ids) { const n = ids.length, name = get(ids[0])?.name, l = $$(".zd-open", S.list).map((b) => b.dataset.f), k = l.indexOf(String(ids[0])); await W.remove(ids); at = null; sel.clear(); if (tray.open) tray.close(); draw(); tell(n > 1 ? `${files(n)} removed.` : `${name} removed.`, undo()); const b = $$(".zd-open", S.list); b[Math.min(Math.max(k, 0), b.length - 1)]?.focus({ preventScroll: true }); }
  async function save(ids) { for (const [i, id] of ids.entries()) { try { const f = await W.file(id); if (i) await new Promise((r) => setTimeout(r, 350)); download(f, get(id).name); } catch (e) { return tell(errorText(e)); } } tell(ids.length > 1 ? `${files(ids.length)} saved.` : "Saved."); }
  async function unpack(f) {
    try { const ids = await W.unpackInner(f.id); at = null; if (tray.open) tray.close(); draw(); tell(`${files(ids.length)} taken out, into a folder of the same name.`, undo()); show(ids[0]); } catch (e) { if (tray.open) tray.close(); tell(errorText(e)); }
  }

  /* ---------- Many files ---------- */
  function many(l) {
    const acts = actsForMany(l), n = l.length;
    return [el("div.zd-top", {}, el("div", {}, el("h2", {}, `${files(n)} picked`), !acts.length ? el("p.zd-meta", {}, "No tool here works on these together.") : acts[0].note ? el("p.zd-meta", {}, acts[0].note) : null), ib("Pick none", X(), () => { sel.clear(); draw(); $(".zd-open[tabindex='0']", S.list)?.focus({ preventScroll: true }); })),
      acts.length ? el("ul.zd-tools", {}, acts.map((a) => el("li", {}, btn("", [svg(art(a.icon || a.tool)), a.name], () => go(a, a.ids))))) : null, el("div.zd-links", {}, lnk(n > 1 ? `Remove ${n}` : "Remove", () => remove(l.map((f) => f.id))), lnk(n > 1 ? `Save ${n} as files` : "Save this file", () => save(l.map((f) => f.id))))].filter(Boolean);
  }
  function foot() {
    const l = picked(), c = changed().length, teeth = el("i.zd-teeth.up"), had = S.foot.contains(document.activeElement) && document.activeElement.textContent; S.foot.classList.toggle("many", !!l.length && !wide() && !job); let kids;
    if (job) kids = el("div.zd-in", {}, el("p", { role: "status" }, el("b", {}, job.text), el("span.zd-prog", {}, job.bar)), btn(".btn.zd-line", job.off ? "Stopping" : "Stop", job.stop, { disabled: job.off }));
    else if (l.length && !wide()) kids = el("div.zd-in.zd-panel", { role: "region", "aria-label": "Picked files" }, many(l));
    else kids = el("div.zd-in", {}, el("p", {}, c ? [el("b", {}, plural(c, "change")), lnk("See what changed", changes)] : l.length ? [el("b", {}, `${files(l.length)} picked`), el("small", {}, "Choose what to do on the right")] : !W.items.length ? [] : [el("b", {}, wide() ? "Click a file" : "Tap a file"), el("small", {}, "to see what it needs")]), c ? btn(".btn.zd-sun.zd-zip", [ZIP(), "Zip it up"], () => zipUp()) : l.length || !W.items.length ? null : btn(".btn.zd-line", "Pick all", () => { for (const f of W.items) sel.add(f.id); hush(); draw(); $(".zd-ib, button", wide() ? S.dock : S.foot)?.focus({ preventScroll: true }); }));
    S.foot.replaceChildren(teeth, kids); document.body.style.setProperty("--zd-foot", S.foot.offsetHeight + "px"); if (had) ($$("button", S.foot).find((b) => b.textContent === had) || $("button", S.foot))?.focus({ preventScroll: true });
  }

  /* ---------- Doing something ---------- */
  /** A certificate signature breaks with any change, so ask once. */
  async function certified(ids) { const out = []; for (const id of ids) { const f = get(id); if (f?.kind === "pdf" && f.state === "ok" && !f.did.length && !agreed.has(id) && (await sealed(await W.file(id)))) out.push(id); } return out; }
  const agreed = new Set();
  async function go(a, ids) {
    if (job) return; if (tray.open) { const k = at; tray.close(); at = k; }
    try {
      const cert = a.room || a.adds || a.one ? [] : await certified(ids);
      if (cert.length) { const n = cert.length, one = ids.length === 1; if (!(await dialog(one ? "This PDF is signed with a certificate" : `${n} of these ${n === 1 ? "is" : "are"} signed with a certificate`, el("p", {}, "Any change breaks that signature."), [{ label: "Leave it as it is", value: () => "" }, { label: "Change it anyway", ghost: true, value: () => true }]))) return back(ids[0]); for (const i of cert) agreed.add(i); }
      const f0 = get(ids[0]);
      if (a.room && ids.length === 1 && /^(sign|edit)-pdf$/.test(a.tool) && f0.kind === "pdf" && f0.form > 0 && !f0.did.includes("Filled")) {
        const sign = a.tool === "sign-pdf", pic = a.start === "image", r = await dialog("Fill in the form first?", el("p", {}, `After you ${sign ? "sign" : pic ? "add a picture" : "change the page"}, the boxes cannot be filled in any more.`), [{ label: "Fill it in first", value: () => "fill" }, { label: sign ? "Sign now" : pic ? "Add the picture now" : "Go on now", ghost: true, value: () => "now" }]); if (!r) return back(ids[0]);
        if (r === "fill") { const A = actsFor(f0), fill = [A.main, ...A.more].find((x) => x?.id === "fill"); if (fill) return await inRoom(fill, ids); }
      }
      if (a.room) return await inRoom(a, ids);
      let opts; if (a.opts?.length) {
        const F = fields(a.opts), bad = el("p.bad", { role: "alert", hidden: true }), ok = () => { const v = F.val, no = a.opts.some((o) => o.id === "pw2") && (!v.pw ? "Type a password first." : v.pw !== v.pw2 && "The two passwords are not the same.") || (a.opts.some((o) => o.id === "text") && !String(v.text).trim() && "Type what it should say."); bad.textContent = no || ""; bad.hidden = !no; return !no; };
        if (!(await dialog(a.name, el("div.zd-opts", {}, ids.length > 1 && el("p.small", {}, `The same for all ${ids.length}.`), F.box, bad), [{ label: a.name, value: ok }, { label: "Not now", ghost: true, value: () => null }]))) return back(ids[0]); opts = F.val;
      }
      await run(a, ids, opts);
    } catch (e) { job = null; draw(); if (e?.name !== "AbortError") tell(errorText(e)); }
  }
  const back = (id) => { if (!wide()) at = null; draw(); nodes.get(id)?.open.focus({ preventScroll: true }); };
  async function run(a, ids, opts) {
    const n = ids.length, ctrl = new AbortController(), word = (t) => (n > 1 ? t || `${a.doing || "Working on"} 1 of ${n}` : `${a.doing || "Working on"} ${get(ids[0]).name}`), bar = el("i"); job = { text: word(), bar, off: false, stop: () => { job.off = true; ctrl.abort(); foot(); } }; hush(); foot(); S.main.inert = S.dock.inert = S.bar.inert = true; $("button", S.foot)?.focus();
    let r; try { r = await runMany(W, a, ids, { opts, signal: ctrl.signal, anyway: ids.some((i) => agreed.has(i)), progress: (p, _, w) => { if (!job) return; bar.style.width = Math.round(p * 100) + "%"; const t = w && word(w); if (t && t !== job.text) { job.text = t; const b = $("b", S.foot); if (b) b.textContent = t; } } }); } finally { job = null; S.main.inert = S.dock.inert = S.bar.inert = false; }
    const done = r.done || [], added = r.added || [], left = r.left || [], stopped = ctrl.signal.aborted; sel.clear(); at = wide() && n === 1 && get(ids[0]) ? ids[0] : null; draw();
    const good = added.length ? (added.length === 1 ? "The new PDF is in the ZIP." : `${files(added.length)} are new in the ZIP.`) : done.length ? doneSay(a, done, n, r.saved) : "";
    const bad = left.length === 1 ? `${left[0].name} is as it was. ${left[0].why || ""}` : left.length ? `${files(left.length)} are as they were.${left[0].why ? ` ${left[0].name}: ${left[0].why}` : ""}` : "";
    tell([stopped && "Stopped.", good, stopped ? left.length && `${files(left.length)} could not be changed and stay as they were.`.replace("1 file could not be changed and stay as they were", "1 file could not be changed and is as it was") : bad].filter(Boolean).join(" ") || "Nothing was changed.", good ? undo() : undefined); const id = added[0] ?? done[0] ?? ids[0]; if (n === 1 || added.length) show(id); else $(".zd-zip", S.foot)?.focus({ preventScroll: true });
  }
  /** "4 photos are smaller. Saved 1.3 MB." */
  function doneSay(a, done, n, saved) {
    const k = done.length, l = done.map(get), noun = l.every((f) => f?.kind === "pic") ? "photo" : l.every((f) => f?.kind === "pdf") && a.id !== "topdf" ? "PDF" : "file", less = saved > 0 ? ` Saved ${mb(saved)}.` : ""; if (n === 1) return `${a.did || "Done"} and back in its place.${less}`;
    const did = { stamp: "stamped", lock: "locked", nums: "numbered", turnpic: "turned" }[a.id]; return did ? `${plural(k, noun)} ${did}.` : `${plural(k, noun)} ${k === 1 ? "is" : "are"} ${a.id === "small" ? "smaller." + less : a.id === "topdf" ? (k === 1 ? "now a PDF." : "now PDFs.") : "back."}`;
  }
  async function inRoom(a, ids) {
    const l = ids.map(get), list = await Promise.all(ids.map((i) => fileFor(W, a, i))), { openRoom } = await import("./zip-room.js"), y = scrollY;
    const others = async () => { const o = []; for (const f of W.items) if (!ids.includes(f.id) && f.state === "ok" && /pdf|pic/.test(f.kind) && f.size < 5e7 && o.length < 60) o.push(await W.file(f.id)); return o; };
    stopLooks(); const r = await openRoom({ tool: a.tool, files: list, name: l.length > 1 ? files(l.length) : l[0].name, from: W.name, others, start: a.start, title: a.title }); scrollTo(0, y);
    for (const n of nodes.values()) if (n.near && !n.shown) thumb(n);
    if (!r?.outs?.length) return back(ids[0]);
    if (a.id === "rename") { W.renameAll(r.outs.map((o, i) => [ids[o.at ?? i], o.name]).filter(([id]) => id != null)); sel.clear(); at = null; draw(); tell(`${files(ids.length)} renamed.`, undo()); return show(ids[0]); }
    const asFile = (o) => (o.blob instanceof File && o.blob.name === o.name ? o.blob : new File([o.blob], o.name, { type: o.blob.type })), did = (r.did?.length > 1 ? r.what : a.did) || r.what || "Changed"; let id = ids[0], said;
    if (r.outs.length === 1 && ids.length === 1 && !a.adds) { await W.replace(id, asFile(r.outs[0]), did); said = `${did} and back in its place.${r.flat ? " The boxes are now part of the page." : ""}`; }
    else if (r.outs.length === ids.length && !a.adds) { await W.step(async () => { for (const [i, o] of r.outs.entries()) await W.replace(ids[i], asFile(o), did); }, did); said = `${files(ids.length)} are back.`; }
    else { const got = await W.add(r.outs.map(asFile), { folder: l[0].folder, after: ids.at(-1) }); id = got[0]; said = got.length === 1 ? "The new file is in the ZIP." : `${files(got.length)} are new in the ZIP.`; }
    sel.clear(); at = wide() && ids.length === 1 && get(id) ? id : null; draw(); tell(said, undo()); show(id);
  }

  /* ---------- What changed ---------- */
  function changes() {
    const l = changed(); if (!l.length) { if (tray.open) tray.close(); return; }
    const act = (c) => async () => { try { if (c.added) await W.remove([c.id]); else await (c.removed ? W.putBack(c.id) : W.original(c.id)); draw(); tell(c.removed ? `${c.name} is back.` : c.added ? `${c.name} taken out.` : "Back to the original.", undo()); changes(); } catch (e) { tell(errorText(e)); } };
    sheet("What changed", [el("div.zd-top", {}, el("div", {}, el("h2", {}, "What changed"), el("p.zd-quiet", {}, "The old ZIP on your device is not touched.")), ib("Close", X(), () => tray.close())), el("ul.zd-changes", {}, l.map((c) => el("li", {}, el("span", {}, el("b", {}, c.name), el("small", {}, [c.removed && "Removed", c.added && "New", c.was && !c.added && `Was ${c.was}`, ...(c.what || []).filter((w) => w !== "New")].filter(Boolean).join(", "))), lnk(c.removed ? "Put back" : c.added ? "Take out" : "Back to the original", act(c), { "aria-label": `${c.removed ? "Put back" : c.added ? "Take out" : "Back to the original:"} ${c.name}` }))))], "plate");
  }

  /* ---------- Zip it up, and close ---------- */
  async function zipUp() {
    const no = W.blocked(), lock = no.filter((f) => /^Locked/.test(f.why)), out = no.filter((f) => !lock.includes(f)), said = [];
    if (lock.length) said.push(el("p", {}, `${plural(lock.length, "locked file")} cannot come along. Tap one to enter the password, or leave ${lock.length === 1 ? "it" : "them"} in the old ZIP.`)); if (out.length) said.push(el("p", {}, `${out.slice(0, 3).map((f) => f.name).join(", ")}${out.length > 3 ? ` and ${out.length - 3} more` : ""}: damaged in the old ZIP, so it cannot be copied.`));
    if (no.length && !(await dialog(`${files(no.length)} will be left out`, el("div", {}, said), [{ label: "Zip up the rest", value: () => true }, { label: "Keep working", ghost: true, value: () => null }]))) return;
    const c = changed(), ctrl = new AbortController(), y = scrollY, s = shut(null, { closing: true, name: "Zip it up" }), me = turn; s.slider.style.transition = "none"; s.to(0); await wait(60); s.bag.classList.remove("parted"); await wait(480); s.slider.style.transition = "";
    s.foot.textContent = "Zipping it up."; const un = s.stop(() => ctrl.abort()), name = W.newName; let f;
    const again = () => { enter(false); scrollTo(0, y); };
    try { f = await W.pack({ name, leave: true, signal: ctrl.signal, progress: (p) => { s.to(p); } }); } catch (e) { un(); again(); return tell(e?.name === "AbortError" || ctrl.signal.aborted ? "Stopped. Nothing was lost." : e?.kind === "huge" || /memory|allocation/i.test(e?.message) ? "A ZIP this large cannot be made here. Remove some files, or make two." : errorText(e)); }
    un(); if (turn !== me) return; zipped = true; const n = W.items.length - W.blocked().length; s.to(1); await wait(260);
    const g = c.filter((x) => x.removed).length, a = c.filter((x) => x.added).length, m = c.length - g - a, i = el("input", { type: "text", id: "zd-name", value: f.name || name, autocomplete: "off", spellcheck: "false" }), named = () => { let v = i.value.trim().replace(/[\\/:*?"<>|]/g, "-").replace(/\.zip$/i, "") || stem(name); return v + ".zip"; }, saved = el("p.zd-quiet", { role: "status" });
    const share = navigator.canShare?.({ files: [new File([f.slice(0, 1)], name, { type: "application/zip" })] }) && btn(".btn.ghost", "Share", () => navigator.share({ files: [new File([f], named(), { type: "application/zip" })] }).then(() => { zipped = false; saved.textContent = "Shared."; }).catch(() => {}));
    const dl = btn(".btn.zd-sun.zd-zip", "Save the ZIP", () => { download(f, named()); zipped = false; saved.textContent = "Saved to your downloads."; }), t = shut([el("h2", {}, "Zipped up."), el("label.zd-lab", { for: i.id }, "Name of the new ZIP"), i, el("p", {}, `${files(n)}, ${mb(f.size)}. ${[m && `${m} changed`, a && `${a} new`, g && `${g} removed`].filter(Boolean).join(", ")}${c.length ? "." : ""}`), locked && el("p", {}, "The new ZIP has no password."), quiet("Your old ZIP is still as it was."), el("div.zd-row", {}, dl, share, btn(".btn.ghost", "Keep working", again), lnk("Close it", close)), saved].filter(Boolean), { name: "Zipped up" }); t.slider.style.transition = "none"; t.to(1); dl.focus({ preventScroll: true });
  }
  async function leave() {
    const n = W.unsaved || (zipped ? changed().length : 0); if (!n) return true;
    const r = await dialog("Close without zipping it up?", el("p", {}, `${plural(n, "change")} will be lost. Your old ZIP stays as it was.`), [{ label: "Zip it up first", value: () => "zip" }, { label: "Close it", ghost: true, value: () => "close" }]);
    if (r === "zip") { if (!off) hold(); zipUp(); } return r === "close";
  }
  async function close() { if (!(await leave())) return; await drop_(); shut(); S.tag?.focus({ preventScroll: true }); }
  async function drop_() { off?.(); off = null; const w = W; W = null; stopLooks(); eye?.disconnect(); nodes.clear(); S.boxes = null; await w?.close(); }

  /* ---------- Keys, drops, pastes ---------- */
  const typing = (t) => t.closest?.("input,textarea,select,[contenteditable]"), ours = () => W && !shutNow && !job && !document.querySelector("dialog[open]");
  function near(b, key) {
    const l = $$(".zd-open", S.list), i = l.indexOf(b); if (key === "ArrowRight" || key === "ArrowLeft") return l[i + (key === "ArrowRight" ? 1 : -1)]; if (key === "Home") return l[0]; if (key === "End") return l.at(-1);
    // Small folders stand side by side, so the next row is found by where the papers are.
    const r = b.getBoundingClientRect(), dn = key === "ArrowDown", o = l.map((x) => [x, x.getBoundingClientRect()]).filter(([, a]) => (dn ? a.top - r.top : r.top - a.top) > 60); if (!o.length) return;
    const row = dn ? Math.min(...o.map(([, a]) => a.top)) : Math.max(...o.map(([, a]) => a.top)); return o.filter(([, a]) => Math.abs(a.top - row) < 60).sort((a, c) => Math.abs(a[1].left - r.left) - Math.abs(c[1].left - r.left))[0][0];
  }
  addEventListener("keydown", (e) => {
    if (!ours() || typing(e.target)) return; const b = e.target.closest?.(".zd-open"), k = e.key, ctl = e.ctrlKey || e.metaKey;
    if (ctl && k.toLowerCase() === "z" && !e.shiftKey) { e.preventDefault(); if (W.canUndo) undoIt(); return; }
    if (ctl && k.toLowerCase() === "a") { e.preventDefault(); for (const f of W.items) sel.add(f.id); return draw(); }
    if (k === "/" && !ctl) { const i = $("#zd-q"); if (i) { e.preventDefault(); i.focus(); } return; }
    if (k === "Escape") { if (sel.size) { sel.clear(); draw(); } else if (at != null) shutIt(); return; }
    if (!b) return;
    if (/^(Arrow|Home|End)/.test(k)) { const t = near(b, k); if (!t) return; e.preventDefault(); if (e.shiftKey) { sel.add(key(b)); sel.add(key(t)); draw(); } t.focus({ preventScroll: true }); t.closest("li").scrollIntoView({ block: "nearest" }); }
    else if (k === " ") { e.preventDefault(); flip(key(b)); } else if (k === "Delete") { e.preventDefault(); remove(sel.size > 1 && sel.has(key(b)) ? [...sel] : [key(b)]); }
  });
  addEventListener("keyup", (e) => { if (e.key === " " && ours() && e.target.closest?.(".zd-open")) e.preventDefault(); });
  const key = (b) => b.closest("li").node.id;
  let hot = null; const warm = (n) => { if (hot === n) return; hot?.classList.remove("over"); hot = n; n?.classList.add("over"); if (shutNow && S.tag?.isConnected) S.tag.textContent = n ? "Drop it" : "Open a ZIP"; }, hasFiles = (e) => [...(e.dataTransfer?.types || [])].includes("Files");
  addEventListener("dragover", (e) => { if (!hasFiles(e)) return; e.preventDefault(); if (document.querySelector("dialog[open]") || job) return; warm(shutNow ? S.bag : e.target.closest?.(".zd-group") || S.main); });
  addEventListener("dragleave", (e) => { if (!e.relatedTarget) warm(null); });
  addEventListener("drop", (e) => { if (!hasFiles(e)) return; e.preventDefault(); const g = e.target.closest?.(".zd-group"); warm(null); if (document.querySelector("dialog[open]") || job) return; const l = [...e.dataTransfer.files]; W && !shutNow ? add(l, g ? S.boxes.get(g.dataset.folder)?.folder : undefined) : take(l); });
  document.addEventListener("paste", (e) => { const l = [...(e.clipboardData?.files || [])]; if (!l.length || typing(e.target) || document.querySelector("dialog[open]") || job) return; e.preventDefault(); W && !shutNow ? add(l, lastFolder()) : take(l); });
  addEventListener("beforeunload", (e) => { if (W && !W.kept && W.unsaved) e.preventDefault(); });
  wideQ.addEventListener("change", () => { if (tray.open) tray.close(); for (const n of nodes.values()) n.sig = ""; draw(); });

  /* ---------- Start ---------- */
  shut();
  const old = await Promise.resolve(restoreWork()).catch(() => null);
  if (old) {
    W = old; const n = changed().length, ago = Math.round((Date.now() - (old.at || Date.now())) / 6e4), when = old.at ? `, from ${ago < 1 ? "just now" : plural(ago, "minute") + " ago"}` : "";
    shut(card("Your ZIP is still here.", [el("p", {}, el("b", {}, old.name), `, ${n ? plural(n, "change") : "no changes"}${when}.`)], btn(".btn.zd-sun", "Carry on", () => { hold(); enter(true); }), lnk("Throw it away", async () => { await drop_(); shut(); }), quiet("Kept in this browser for up to an hour.")));
  }
  return { take: (l) => take(l) };
}

/* ---------- A ZIP to try things on, drawn here ---------- */
async function makeSample() {
  const { PDFDocument, StandardFonts, rgb } = await L.lib(), ink = rgb(0.05, 0.11, 0.37), now = new Date(), pdf = async (title, lines, more) => { const d = await PDFDocument.create(), p = d.addPage([595, 842]), b = await d.embedFont(StandardFonts.HelveticaBold), r = await d.embedFont(StandardFonts.Helvetica); d.setTitle(title); p.drawText(title, { x: 56, y: 760, size: 26, font: b, color: ink }); p.drawText("Sample Housing Society", { x: 56, y: 734, size: 13, font: r, color: ink }); lines.forEach((t, i) => p.drawText(t, { x: 56, y: 694 - i * 24, size: 13, font: r, color: ink })); await more?.(d, p, r, b); return new Blob([await d.save()], { type: "application/pdf" }); };
  const form = await pdf("Parking form", ["Please fill in and sign. This is a made-up form."], (d, p, r) => { const f = d.getForm(); [["Name", "name"], ["Flat number", "flat"], ["Vehicle number", "vehicle"]].forEach(([t, k], i) => { p.drawText(t, { x: 56, y: 640 - i * 74, size: 13, font: r, color: ink }); f.createTextField(k).addToPage(p, { x: 56, y: 598 - i * 74, width: 480, height: 32, borderColor: ink, borderWidth: 1 }); }); const c = f.createCheckBox("agree"); c.addToPage(p, { x: 56, y: 406, width: 20, height: 20, borderColor: ink, borderWidth: 1 }); p.drawText("I have read the parking rules", { x: 86, y: 411, size: 13, font: r, color: ink }); p.drawLine({ start: { x: 340, y: 240 }, end: { x: 536, y: 240 }, color: ink }); p.drawText("Signature", { x: 340, y: 222, size: 12, font: r, color: ink }); });
  const bill = await pdf("Water bill", ["Flat 12          Units used 84          Rate 6.50"], (d, p, r, b) => { [["Water", "546.00"], ["Meter rent", "40.00"], ["Total", "586.00"]].forEach(([t, v], i) => { const y = 630 - i * 34, f = i === 2 ? b : r; p.drawLine({ start: { x: 56, y: y + 22 }, end: { x: 536, y: y + 22 }, thickness: 0.7, color: ink }); p.drawText(t, { x: 56, y, size: 14, font: f, color: ink }); p.drawText(v, { x: 536 - f.widthOfTextAtSize(v, 14), y, size: 14, font: f, color: ink }); }); });
  const note = await pdf("Notice to members", ["The yearly meeting is on Sunday at 10 in the morning.", "Place: the hall on the ground floor.", "Please bring this notice with you.", "", "The secretary"]);
  const photo = (n) => { const c = document.createElement("canvas"); c.width = 1200; c.height = 900; const g = c.getContext("2d"), box = (f, ...r) => { g.fillStyle = f; g.fillRect(...r); }, dot = (f, x, y, r) => { g.fillStyle = f; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); }; const s = g.createLinearGradient(0, 0, 0, 900); s.addColorStop(0, n ? "#FFC9A3" : "#8FD0FF"); s.addColorStop(1, "#F4FAFF"); g.fillStyle = s; g.fillRect(0, 0, 1200, 900); dot("#FFD23F", n ? 260 : 930, 190, 80);
    if (n) { box("#C7CEE8", 180, 330, 840, 570); for (let i = 0; i < 12; i++) box("#0D1B5E", 250 + (i % 4) * 190, 400 + ((i / 4) | 0) * 150, 110, 90); } else { dot("#3FAE85", 250, 900, 380); dot("#2E8F6C", 900, 980, 420); for (let i = 0; i < 8; i++) box("#0D1B5E", 330 + i * 76, 480, 22, 420); box("#0D1B5E", 330, 540, 554, 24); }
    return toBlob(c, "image/jpeg", 0.9); };
  const parts = [["Forms/Parking form.pdf", form], ["Bills/Water bill.pdf", bill], ["Letters/Notice to members.pdf", note], ["Photos/Garden gate.jpg", await photo(0)], ["Photos/Building.jpg", await photo(1)], ["Read me.txt", new Blob(["A sample ZIP, made in your browser. Nothing in it is real.\n"], { type: "text/plain" })]];
  return new File([await packZip(parts.map(([path, blob]) => ({ path, blob, date: now })))], "Sample papers.zip", { type: "application/zip" });
}
