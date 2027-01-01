// How many are left, for a till (business.js). An item is counted only when it has a number: {left, low, unit, at} at the item itself, so it goes into the shop's own backup.
// No money and no tax in here. "left" may fall below nought: more was sold than was counted, and a sale is never stopped for that.
import { el } from "./core.js";
import { dialog, field, toast } from "./ui.js";
import { button, choice } from "./kit.js";
import { numberOf, SAY } from "./amount.js";

const LOW = 5, SPAN = 30, OFTEN = 5, ROWS = 100, PICKS = 6, KEYS = ["left", "low", "unit", "at"];
export const UNITS = [["", "Pieces"], ["kg", "kg"], ["g", "g"], ["litre", "Litre"], ["ml", "ml"], ["metre", "Metre"]];
const r3 = (n) => Math.round(n * 1000) / 1000, num = (n) => n.toLocaleString("en-IN", { maximumFractionDigits: 3 }), real = (n) => typeof n === "number" && isFinite(n), low = (x) => (real(x.low) ? x.low : LOW), much = (n, x) => num(n) + (x.unit ? " " + x.unit : "");
export const counted = (x) => real(x?.left);
export const isLow = (x) => counted(x) && (x.left <= 0 || x.left <= low(x));
/** "12 left", "2 left, low", "None left" */
export const leftText = (x) => (x.left <= 0 ? "None left" : `${much(x.left, x)} left${isLow(x) ? ", low" : ""}`);
/** For the window where an item is changed: "3 left, low at 5." */
export const countText = (x) => (counted(x) ? `${x.left <= 0 ? "None left" : much(x.left, x) + " left"}, low at ${num(low(x))}.${x.left < 0 ? " " + over(x) : ""}` : "This item is not counted.");
const over = (x) => (x.left < 0 ? `Sold ${much(-x.left, x)} more than counted.` : ""), sign = (x) => isLow(x) && el("i.stk-sign", { "aria-hidden": "true" }, "!");
export const leftTag = (x) => counted(x) && el("small.stk-tag" + (isLow(x) ? ".low" : ""), {}, sign(x), leftText(x));
/** Fields for a new item. Only the first is seen until a number is typed. */
const on = (o) => String(o.left ?? "").trim() !== "";
export const askCount = [{ id: "left", label: "How many do you have?", type: "text", keys: "decimal", wide: false, hint: "Leave empty if you do not count this" }, { id: "unit", label: "Counted in", type: "select", options: UNITS, show: on }, { id: "low", label: "Low at", type: "text", keys: "decimal", wide: false, def: LOW, show: on, hint: "The page tells you at this number" }];
export const startCount = (v, day) => (on(v) ? { left: r3(numberOf(v.left)), low: numberOf(v.low) ?? LOW, unit: v.unit, at: day } : {});
export const clearCount = (f) => { f.set("left", ""); f.set("unit", ""); f.set("low", LOW); };
/** Takes what was billed off the counted items. Goes by the id, not by the name. */
export function sell(items, lines) { for (const l of lines) { const x = items.find((y) => y.id === l.id); if (counted(x)) x.left = r3(x.left - (+l.qty || 0)); } }

const dayBefore = (day, n) => { const [y, m, d] = day.split("-").map(Number); return new Date(Date.UTC(y, m - 1, d - n)).toISOString().slice(0, 10); }, between = (a, b) => Math.round((Date.parse(b) - Date.parse(a)) / 864e5);
/** What the bills of the last 30 days say: {of: item id -> {q, days, first}, bare: bills without a list of items}. A bill line is [name, how many, price, amount, id]; without an id it goes by name and price, also by those the item had before ("was": [[name, price]]). */
export function soldLately(items, bills, day) {
  const from = dayBefore(day, SPAN - 1), of = new Map(), ids = new Set(items.map((x) => x.id)), names = new Map(), key = (n, p) => `${n}\n${+p}`; let bare = 0; for (const x of items) { const k = key(x.name, x.price), h = names.get(k); if (!h || (!counted(h) && counted(x))) names.set(k, x); }
  for (const x of items) for (const [n, p] of Array.isArray(x.was) ? x.was : []) if (!names.has(key(n, p))) names.set(key(n, p), x);
  for (const b of bills) {
    if (!b || typeof b.date !== "string" || b.date < from || b.date > day) continue; if (!Array.isArray(b.its)) { bare++; continue; }
    for (const l of b.its) { if (!Array.isArray(l) || !isFinite(+l[1])) continue; const id = ids.has(l[4]) ? l[4] : names.get(key(l[0], l[2]))?.id; if (id == null) continue; let v = of.get(id); if (!v) of.set(id, (v = { q: 0, days: new Set(), first: b.date })); v.q += +l[1]; v.days.add(b.date); if (b.date < v.first) v.first = b.date; }
  }
  return { of, bare };
}
/** "Lasts about 6 days", only for what was sold on five days or more. */
export function lasts(x, v, day) { if (!v || v.days.size < OFTEN || !(v.q > 0) || !(x.left > 0)) return ""; const n = Math.round(x.left / (v.q / (between(v.first, day) + 1))); return n < 1 ? "Lasts less than a day" : `Lasts about ${num(n)} day${n === 1 ? "" : "s"}`; }

/** k: {data() -> {items, bills}, change(fn(data)): reads again, changes and saves, today, date(day), about(item): words that tell two items of one name apart}. */
export function stock(k) {
  let late = [], open = false, all = false, whole = false; const id = "stk-list", items = () => k.data().items, find = (n, d = k.data()) => d.items.find((x) => x.id === n);
  const more = button("", () => { open = !open; whole = false; refresh(); }), came = button("Goods came in", () => goods()), pick = choice("Which items", [["low", "Running low"], ["all", "All counted"]], "low", (v) => { all = v === "all"; whole = false; refresh(); });
  const head = el("p.stk-head", { role: "status" }), list = el("div", { id }), notice = el("div.stk-over", { role: "status", hidden: true }), box = el("div.stk", { hidden: true }, el("h3", {}, "Stock"), head, el("p.acts", {}, more, came), list); more.setAttribute("aria-controls", id);

  function refresh() {
    tell();
    const c = items().filter(counted), l = c.filter(isLow); box.hidden = !c.length; if (!c.length) { open = false; list.replaceChildren(); return; }
    const say = l.length ? `${num(l.length)} item${l.length === 1 ? " is" : "s are"} running low` : "Nothing is running low"; if (head.textContent !== say) head.replaceChildren(el("b", {}, say)); head.classList.toggle("low", l.length > 0);
    more.textContent = open ? "Close the list" : "See the list"; more.setAttribute("aria-expanded", String(open)); box.classList.toggle("open", open); if (!open) { list.replaceChildren(); return; }
    const full = [...(all ? c : l)].sort((a, b) => isLow(b) - isLow(a) || a.name.localeCompare(b.name, "en", { numeric: true })), show = whole ? full : full.slice(0, ROWS), s = soldLately(c, k.data().bills, k.today());
    list.replaceChildren(...[pick.box, el("ul.stk-rows", {}, show.map((x) => row(x, s.of.get(x.id)))), !full.length && el("p", {}, "No counted item is at its low number."), full.length > show.length && button(`Show all ${num(full.length)} items`, () => { whole = true; refresh(); const n = list.querySelectorAll("li")[ROWS]; if (n) { n.tabIndex = -1; n.focus({ preventScroll: true }); } }),
      s.bare > 0 && el("p.small", {}, `${num(s.bare)} bill${s.bare === 1 ? "" : "s"} of the last 30 days ${s.bare === 1 ? "has" : "have"} no item list, so more may have been sold.`), el("p.small", {}, "The count is only on this device, and only as good as what is typed in. Goods that were lost, broken or not billed are not in it. It is not a stock register for the tax office.")].filter(Boolean));
  }
  const row = (x, v) => el("li", {}, el("div", {}, el("b", {}, x.name), " ", el("small", {}, k.about(x)), el("span.stk-left" + (isLow(x) ? ".low" : ""), {}, sign(x), leftText(x)), el("small", {}, [over(x), `Sold in the last 30 days: ${much(r3(v?.q || 0), x)}.`, lasts(x, v, k.today()) && lasts(x, v, k.today()) + ".", x.at && `Counted on ${k.date(x.at)}.`].filter(Boolean).join(" "))),
    el("p.acts", {}, act("Add", x, () => goods(x)), act("Count again", x, () => count(x))));
  const act = (t, x, run) => { const b = button(t, run); b.setAttribute("aria-label", `${t}: ${x.name}`); b.dataset.at = t + x.id; return b; };
  const back = (at) => { if (document.activeElement && document.activeElement !== document.body) return; const n = [...list.querySelectorAll("[data-at]")].find((b) => b.dataset.at === at) || (box.hidden ? null : came); n?.focus({ preventScroll: true }); };
  const keep = (x) => Object.fromEntries(KEYS.map((q) => [q, x[q]])), put = (x, v) => { for (const q of KEYS) if (v[q] === undefined) delete x[q]; else x[q] = v[q]; };
  const change = (n, fn) => k.change((d) => { const x = find(n, d); if (x) fn(x); }), number = (i) => { const n = numberOf(i.value); return n == null || isNaN(n) ? null : r3(n); }, odd = (i) => Number.isNaN(numberOf(i.value)), entry = (v = "") => el("input", { type: "text", inputmode: "decimal", autocomplete: "off", value: v });

  const units = (v) => el("select", {}, UNITS.map(([u, t]) => el("option", { value: u, selected: u === v }, t)));

  /** Search box for one item: by name, or by a scanned code and Enter. */
  function chooser(got) {
    const q = el("input", { type: "search", autocomplete: "off", placeholder: "Type a name or scan" }), l = el("div.stk-picks"), hits = () => { const v = q.value.trim().toLowerCase(); return items().filter((x) => !v || `${x.name} ${x.code || ""}`.toLowerCase().includes(v)); };
    const draw = () => { const h = hits(); l.replaceChildren(...h.slice(0, PICKS).map((x) => el("button.btn.ghost.small", { type: "button", onclick: () => got(x) }, el("span", {}, x.name, " ", el("small", {}, [k.about(x), counted(x) && leftText(x)].filter(Boolean).join(", "))))), h.length > PICKS ? el("p.small", {}, `${num(h.length - PICKS)} more. Type more of the name.`) : h.length ? "" : el("p.small", {}, "No item matches that.")); };
    q.oninput = draw; q.onkeydown = (e) => { if (e.key !== "Enter") return; e.preventDefault(); const v = q.value.trim().toLowerCase(), h = v && (items().find((x) => x.code && x.code.toLowerCase() === v) || hits()[0]); if (h) got(h); }; draw();
    return el("div", {}, field("Item", q), l);
  }
  /** "Goods came in" for one item, or for one still to be chosen. An item without a number starts its count here. */
  async function goods(x, title = "Goods came in") {
    const at = x && "Add" + x.id, n = entry(), from = el("select", {}, el("option", { value: "" }, "New goods"), el("option", { value: "back" }, "Returned by a customer")), bad = el("p.bad", { role: "alert", hidden: true }), who = el("p.stk-who"), ask = field("How many came in?", n), why = field("Where from", from), unit = units(""), kind = field("Counted in", unit), note = el("p.small", { hidden: true }, "The bill and the sales total stay as they are. Only the count changes."), form = el("div", { hidden: true }, who, ask, kind, why, note, bad), body = el("div.stk-dlg", {}, form); let b;
    const wrong = (t) => { bad.textContent = t; bad.hidden = !t; }, face = () => { const v = number(n); if (b) { b.hidden = !x; b.textContent = !x || !counted(x) ? "Start the count" : v ? `Add ${much(v, x)}` : "Add"; } note.hidden = from.value !== "back"; }; why.classList.add("wide");
    const use = (y) => { x = y; pick?.remove(); form.hidden = false; who.replaceChildren(el("b", {}, x.name), ` ${counted(x) ? `${leftText(x)}. ${over(x)}` : "This item is not counted yet."}`); ask.firstChild.textContent = counted(x) ? "How many came in?" : title === "Count an item" ? "How many do you have now?" : "How many do you have now, with the new ones?"; kind.hidden = counted(x); why.hidden = !counted(x); face(); n.focus(); };
    n.oninput = () => { wrong(""); face(); }; from.onchange = face; const pick = x ? null : chooser(use); if (pick) body.prepend(pick);
    const done = dialog(title, body, [{ label: "Add", value: () => { const v = number(n); if (!v) { wrong(odd(n) ? SAY : "Type how many, more than 0."); n.focus(); return false; } return v; } }, { label: "Cancel", ghost: true, value: () => null }]);
    b = body.closest("dialog").querySelector(".acts .btn"); if (x) use(x); else face(); const v = await done;
    if (v) {
      const was = counted(find(x.id)) ? find(x.id).left : null, old = keep(x); change(x.id, (y) => { if (counted(y)) y.left = r3(y.left + v); else Object.assign(y, { left: v, low: low(y), unit: unit.value, at: k.today() }); }); const y = find(x.id);
      if (y) toast(was == null ? `${x.name}: the count starts at ${much(v, y)}.` : `${much(v, y)} added to ${x.name}. ${leftText(y)}.${was < 0 ? ` ${much(-was, y)} sold before ${was === -1 ? "was" : "were"} taken off.` : ""}`, { label: "Undo", run: () => change(x.id, (z) => { if (was == null) put(z, old); else if (counted(z)) z.left = r3(z.left - v); }) });
      // What was sold too much may have been there all along, so the count is one press away
      if (y && was < 0) document.querySelector("#toast").append(el("button.lnk", { type: "button", onclick: () => { toast.off(); count(find(x.id) || x); } }, "Count again"));
    }
    back(at);
  }
  /** "Count again": the number is replaced. The low number and the unit are changed here too. */
  async function count(x) {
    const at = "Count again" + x.id, n = entry(), lim = entry(low(x)), unit = units(x.unit || ""), bad = el("p.bad", { role: "alert", hidden: true }), STOP = {};
    n.oninput = lim.oninput = () => (bad.hidden = true);
    const body = el("div.stk-dlg", {}, el("p.stk-who", {}, el("b", {}, x.name), ` ${leftText(x)}. ${over(x)}`), field("How many are there now?", n, "Leave empty to keep the number and change only what is below"), field("Counted in", unit), field("Low at", lim), bad);
    const done = dialog("Count again", body, [{ label: "Save", value: () => { const no = [n, lim].find(odd); if (no) { bad.textContent = SAY; bad.hidden = false; no.focus(); return false; } return { left: number(n), low: number(lim) ?? LOW, unit: unit.value }; } }, { label: "Cancel", ghost: true, value: () => null }, { label: "Stop counting", ghost: true, value: () => STOP }]); n.focus(); const v = await done;
    if (v) {
      const old = keep(find(x.id) || x); change(x.id, (y) => (v === STOP ? put(y, {}) : Object.assign(y, { low: v.low, unit: v.unit }, v.left != null && { left: v.left, at: k.today() }))); const y = find(x.id);
      if (y) toast(v === STOP ? `${x.name} is not counted any more.` : `${x.name}: ${leftText(y)}.`, { label: "Undo", run: () => change(x.id, (z) => put(z, old)) });
    }
    back(at);
  }
  /** After a bill: what was sold although the count had less. Nothing was stopped. It goes away once the count is right again. */
  function tell() {
    const l = late.map((n) => find(n)).filter((x) => counted(x) && x.left < 0); notice.hidden = !l.length;
    notice.replaceChildren(...l.map((x) => el("p", {}, el("b", {}, x.name), ` The count says none left. Billed anyway. ${over(x)} `, act("Count again", x, () => count(find(x.id) || x)))));
  }
  return { box, notice, refresh, goods, count, billed(lines) { late = [...new Set(lines.map((y) => y.id))]; tell(); } };
}
