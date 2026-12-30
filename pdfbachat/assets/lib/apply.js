// Papers for an application: pick what you apply for, tick the papers you have, and send the lines to Upload pack or one picture to the photo fitter.
// The rules are in apply-rules.js. A size stands there only when the official page or notice gives it. Every line can be changed. Only ticks and changes are kept (pb-apply), never a file.
import { el, plural, uid } from "./core.js";
import { toast, dialog } from "./ui.js";
import { BASE, button, copy, put, tool } from "./kit.js";
import { FORMS } from "./apply-rules.js";

const KEY = "pb-apply", KINDS = ["pdf", "jpg", "png"], UP = (t) => t.toUpperCase(), n = (v) => { v = String(v ?? "").trim(); if (/^\d{1,3}(,\d{2,3})*,\d{3}(\.\d+)?$/.test(v)) v = v.replace(/,/g, ""); return /^(\d+\.?\d*|\.\d+)$/.test(v) && +v > 0 ? +v : null; };
const read = () => { try { const v = JSON.parse(localStorage.getItem(KEY) || "{}"); return v && typeof v === "object" && !Array.isArray(v) ? v : {}; } catch { return {}; } };
const day = (s) => new Date(s + "T12:00").toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric" }), OLD = 183 * 864e5;
const OWN = { id: "other", name: "Another application", sub: "Any form, any country", how: "upload", papers: [] };
const kb = (r) => (n(r.min) && n(r.max) ? `${n(r.min)} to ${n(r.max)}\u00a0${r.unit}` : n(r.max) ? `up to ${n(r.max)}\u00a0${r.unit}` : ""), px = (r) => (n(r.w) && n(r.h) ? `${n(r.w)}\u00a0×\u00a0${n(r.h)}\u00a0pixels` : "");
/** What a file has to be, in words. */
const spec = (r) => [UP(r.type), kb(r), px(r)].filter(Boolean).join(", ");

function mount(root) {
  let F = null, rows = [], told = false, wide = null;
  const pick = el("div.plate.work.ap"), list = el("div.plate.work.ap", { hidden: true }); root.append(pick, list);
  const all = [...FORMS, OWN];

  function keep() {
    const v = read(), d = rows.map((r) => ({ k: r.k, ...(r.have && { have: 1 }), ...(r.gone && { gone: 1 }), ...(r.on && { on: 1 }), ...(r.pick && { pick: r.pick }), ...((r.own || r.ed) && { ed: { name: r.name, type: r.type, min: r.min, max: r.max, unit: r.unit, w: r.w, h: r.h } }), ...(r.own && { own: 1 }) })).filter((x) => Object.keys(x).length > 1);
    if (d.length) v[F.id] = d; else delete v[F.id];
    try { if (Object.keys(v).length) localStorage.setItem(KEY, JSON.stringify(v)); else localStorage.removeItem(KEY); } catch { if (!told) toast("This browser did not let your ticks be saved. They stay while this page is open."); told = true; }
  }
  const line = (p) => ({ k: p.k, name: p.name || "", why: p.why || "", one: p.one, opt: !!p.opt, type: KINDS.includes(p.type) ? p.type : "pdf", min: p.min ?? "", max: p.max ?? "", unit: p.unit === "MB" ? "MB" : "KB", w: p.w ?? "", h: p.h ?? "", take: F.how === "carry" || !!p.take });
  function load() {
    const had = read()[F.id], got = Array.isArray(had) ? had.filter((x) => x && typeof x.k === "string") : [];
    rows = F.papers.map(line); for (const r of rows) { const g = got.find((x) => x.k === r.k); if (!g) continue; r.have = !!g.have; r.gone = !!g.gone; r.on = !!g.on; if (r.one?.includes(g.pick)) r.pick = g.pick; if (g.ed) Object.assign(r, line({ ...r, ...g.ed, k: r.k }), { ed: true, on: r.on, have: r.have, gone: r.gone, pick: r.pick }); }
    for (const g of got.filter((x) => x.own && x.ed)) rows.push({ ...line({ ...g.ed, k: g.k }), take: false, own: true, have: !!g.have });
  }

  /* What do you apply for? */
  function choose(back) {
    F = null; list.hidden = true; pick.hidden = false; const v = read();
    const b = (f) => { const c = v[f.id]?.filter?.((x) => x.have).length; return el("li", {}, el("button.ap-b", { type: "button", "data-ap": f.id, onclick: () => open(f, true) }, el("b", {}, f.name), el("span", {}, f.sub), c > 0 && el("em", {}, `${c} ticked`))); };
    put(pick, el("section.step", {}, el("h2", {}, "What are you applying for?"), el("p.small", {}, "The ready lists are for India. ", el("button.lnk", { type: "button", onclick: () => open(OWN, true) }, "Make my own list")), el("div.ap-gs", {}, [...[...new Set(FORMS.map((f) => f.group))].map((g) => [g, FORMS.filter((f) => f.group === g)]), ["Not in the list", [OWN]]].map(([g, l]) => el("div", {}, el("h3.ap-g", {}, g), el("ul.ap-p", {}, l.map(b)))))));
    if (back) pick.querySelector(`[data-ap="${back}"]`)?.focus();
  }
  function open(f, go) {
    F = f; wide = null; load(); if (!rows.length) rows.push(fresh()); draw(); pick.hidden = true; list.hidden = false;
    if (go) { history.pushState(null, "", "#" + f.id); const h = list.querySelector("h2"); h.focus({ preventScroll: true }); list.scrollIntoView({ block: "start" }); }
  }
  const fresh = () => { const r = { ...line({ k: uid(), type: "pdf" }), take: false, own: true }; wide = r; return r; };

  /* The list */
  const label = (r) => r.pick || r.name.trim() || "this paper", waits = (r) => r.opt && !r.on, kept = () => rows.filter((r) => !r.gone && !waits(r)), files = () => kept().filter((r) => !r.take && r.name.trim());
  const fitWord = (r) => (/^photo$/i.test(r.name.trim()) ? "Fit my photo" : /^signature$/i.test(r.name.trim()) ? "Fit my signature" : "Fit this picture");
  let sum, acts, top;
  function card(r) {
    const box = el("li", { "data-k": r.k }), t = el("input", { type: "checkbox", checked: !!r.have, onchange: () => { r.have = t.checked; box.classList.toggle("on", r.have); keep(); foot(); } }), nm = el("b"), sp = el("span.ap-s"), body = el("div.ap-e", { id: "ap-" + r.k });
    const say = () => { nm.textContent = r.name.trim() || "New paper"; sp.textContent = r.take || (r.own && !r.name.trim()) ? "" : kb(r) || px(r) ? spec(r) : `${UP(r.type)}, size not set. Read it on the form.`; sp.classList.toggle("no", !r.take && !n(r.max)); }; say();
    const set = (k) => (e) => { r[k] = e.target.value; r.ed = true; const i = e.target; if (/^(min|max|w|h)$/.test(k)) i.setAttribute("aria-invalid", String(!!i.value.trim() && !n(i.value))); say(); keep(); foot(); };
    const num = (k, name, ph) => { const id = `ap-${r.k}-${k}`; return el("div.ap-f", {}, el("label", { for: id }, name), el("input", { id, type: "text", inputmode: "decimal", autocomplete: "off", value: String(r[k]), placeholder: ph || "", oninput: set(k) })); }, sel = (k, name, l) => { const id = `ap-${r.k}-${k}`; return el("div.ap-f", {}, el("label", { for: id }, name), el("select", { id, onchange: (e) => { set(k)(e); if (k === "type") pxs.hidden = r.type === "pdf"; } }, l.map(([v, s]) => el("option", { value: v, selected: v === r[k] }, s)))); };
    const pxs = el("div.ap-r", { hidden: r.type === "pdf" }, num("w", "Width in pixels", "If given"), num("h", "Height in pixels", "If given"));
    const edit = !r.take && el("button.lnk", { type: "button", "aria-expanded": String(wide === r), "aria-controls": body.id, "aria-label": `Change size, ${label(r)}`, onclick: () => { wide = wide === r ? null : r; body.hidden = wide !== r; edit.setAttribute("aria-expanded", String(!body.hidden)); edit.textContent = body.hidden ? "Change size" : "Done"; if (!body.hidden) body.querySelector("input").focus(); } }, wide === r ? "Done" : "Change size");
    body.hidden = wide !== r;
    if (!r.take) put(body, el("div.ap-f", {}, el("label", { for: `ap-${r.k}-name` }, "Name"), el("input", { id: `ap-${r.k}-name`, type: "text", maxlength: "80", autocomplete: "off", value: r.name, placeholder: "For example: marksheet", oninput: set("name") })), el("div.ap-r", {}, sel("type", "Type", KINDS.map((k) => [k, UP(k)])), num("min", "Smallest size", "None"), num("max", "Largest size", "Not set"), sel("unit", "KB or MB", [["KB", "KB"], ["MB", "MB"]])), pxs,
      el("button.lnk", { type: "button", onclick: () => { const own = r.own; if (own) rows.splice(rows.indexOf(r), 1); else if (r.opt) r.on = false; else r.gone = true; wide = null; keep(); draw(); list.querySelector(".ap-add")?.focus(); toast(`${label(r)} is off the list.`, { label: "Undo", run: () => { if (own) rows.push(r); else if (r.opt) r.on = true; else r.gone = false; keep(); draw(); } }); } }, "Take it off the list"));
    put(box, el("label.ap-t", {}, t, el("span", {}, nm, sp)), edit, el("div.ap-w", {}, r.why && el("p", {}, r.why), r.one && el("div.ap-f.ap-one", {}, el("label", { for: `ap-${r.k}-one` }, "Which one will you use?"), el("select", { id: `ap-${r.k}-one`, onchange: (e) => { r.pick = e.target.value; keep(); } }, [["", "Not decided yet"], ...r.one.map((o) => [o, o])].map(([v, s]) => el("option", { value: v, selected: v === (r.pick || "") }, s)))),
      !r.take && r.type !== "pdf" && n(r.max) && el("p", {}, el("button.lnk", { type: "button", "aria-label": `${fitWord(r)}: ${label(r)}`, onclick: () => fitter(r) }, fitWord(r)))), body);
    box.classList.toggle("on", !!r.have); return box;
  }
  function foot() {
    const k = kept().filter((r) => r.name.trim()), have = k.filter((r) => r.have).length, up = files(), bare = up.filter((r) => !n(r.max)).length;
    sum.textContent = !k.length ? "Give your papers a name first." : have === k.length ? "All of them are ready." : `${have} of ${k.length} ready`; top.textContent = k.length ? sum.textContent : "";
    put(acts, up.length > 0 && el("button.btn", { type: "button", onclick: () => pack(up, bare) }, `Next: add your ${up.length === 1 ? "file" : `${up.length} files`}`), k.length > 0 && button("Copy the list", async () => toast(await copy(words()) ? "The list is copied." : "This browser did not allow copying."), up.length ? ".ghost" : ""), up.length > 0 && el("p.ap-next", {}, `Each file gets the right type and size. You can leave some empty.${up.some((r) => px(r)) ? " Pictures with pixels in the list: use the Fit button beside them first, then add the result on the next page." : ""}`));
  }
  const words = () => [F === OWN ? "Papers for my application" : `Papers for: ${F.name}`, "", ...kept().filter((r) => r.name.trim()).map((r) => `${r.have ? "[x]" : "[ ]"} ${r.name.trim()}${r.pick ? `: ${r.pick}` : ""}${r.take ? "" : ` (${kb(r) || px(r) ? spec(r) : UP(r.type)})`}`), ...(F.url ? ["", `Official site: ${F.url}`, `Rules read on ${day(F.checked)}`] : [])].join("\n");
  /** The lines travel in the part of the address that is never sent to a server. */
  const send = (id, v) => { location.href = `${BASE()}${id}/#form=${encodeURIComponent(JSON.stringify(v))}`; };
  async function pack(up, bare) {
    if (bare && !(await dialog(`${plural(bare, "paper")} without a size`, el("p", {}, "Look on the form for the largest size. You can also type it on the next page. Without one, a file is changed to the right type and nothing more."), [{ label: "Go on without sizes", value: () => true }, { label: "Add the sizes", ghost: true, value: () => null }]))) return;
    send("upload-pack", { name: F === OWN ? "My application" : F.name, lines: up.map((r) => ({ name: r.pick || r.name.trim(), type: r.type, size: n(r.max) ? String(n(r.max)) : "", unit: r.unit, low: n(r.min) ? n(r.min) * (r.unit === "MB" ? 1e6 : 1e3) : 0 })) });
  }
  const fitter = (r) => { const k = r.unit === "MB" ? 1000 : 1; send("photo-fitter", { name: r.name.trim(), of: F === OWN ? "" : F.name, w: n(r.w), h: n(r.h), unit: "px", min: n(r.min) && n(r.min) * k, max: n(r.max) && n(r.max) * k, type: r.type }); };
  function draw() {
    sum = el("p.ap-sum", { role: "status" }); acts = el("div.acts"); top = el("span"); const gone = rows.filter((r) => r.gone).length;
    put(list, ...[el("section.step", {}, el("p.ap-back", {}, el("button.lnk", { type: "button", onclick: () => { const id = F.id; history.pushState(null, "", location.pathname + location.search); choose(id); } }, "Choose another application")), el("h2", { tabindex: "-1" }, F.name),
      F.url ? el("p", {}, el("b", {}, F.how === "carry" ? "You take these papers with you." : "You upload these files."), ` Rules read on ${day(F.checked)}. `, el("a", { href: "#", onclick: (e) => { e.preventDefault(); const x = list.querySelector(".ap-src"); x.scrollIntoView({ block: "center" }); x.focus({ preventScroll: true }); } }, "Official rules")) : el("p", {}, "Add each paper the form asks for, with its type and size."),
      ...(F.top || []).map((t) => el("p.note", {}, t)), el("p.ap-how", {}, el("b", {}, "Tick each paper you have ready."), top), el("ul.ap-l", {}, kept().map(card)),
      rows.some(waits) && el("div.ap-o", {}, el("h3", {}, "Do any of these apply to you?"), el("ul", {}, rows.filter(waits).map((r) => el("li", {}, el("div", {}, el("b", {}, r.name), el("p", {}, r.why)), button("Add it", () => { r.on = true; keep(); draw(); list.querySelector(`[data-k="${r.k}"] input`).focus(); }, ".ghost.small", { "aria-label": `Add ${r.name} to my list` }))))),
      el("p.acts", {}, el("button.btn.ghost.small.ap-add", { type: "button", onclick: () => { rows.push(fresh()); draw(); list.querySelector(".ap-l>li:last-child .ap-e input").focus(); } }, "Add a paper"), gone > 0 && button(`Bring back ${gone === 1 ? "the paper" : `${gone} papers`} you took off`, () => { for (const r of rows) r.gone = false; keep(); draw(); })),
      F.url && el("div.ap-src", { tabindex: "-1" }, el("h3", {}, "Where the rules come from"), el("p", {}, `${F.from}, read on ${day(F.checked)}. ${Date.now() - new Date(F.checked) > OLD ? "That is a while ago. " : ""}Rules change, so look at the official page before you apply.`), ...(F.notes || []).map((t) => el("p", {}, t)), el("p.acts", {}, el("a.btn.ghost.small", { href: F.doc, target: "_blank", rel: "noopener noreferrer" }, "Read the rules"), el("a.btn.ghost.small", { href: F.url, target: "_blank", rel: "noopener noreferrer" }, "Open the official site"))),
      el("p.small", {}, "Your ticks and changes stay in this browser. This list cannot tell if an office will accept a paper.")), el("section.step.run", {}, sum, acts)]); foot();
  }

  const byHash = () => { const f = all.find((x) => x.id === decodeURIComponent(location.hash.slice(1))); f ? open(f) : choose(); };
  addEventListener("popstate", () => root.isConnected && byHash()); byHash();
}
export default { "application-papers": { mount } };
