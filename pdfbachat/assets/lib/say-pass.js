// "Suggest one": a password that can be read out on the phone, five plain words or 16 digits, chosen by the browser's safe random numbers. Used by Protect PDF. Look: say-pass.css.
// The password is only in the fields and in memory. The one thing kept is the choice between words and numbers.
import { el, plural } from "./core.js";
import { dialog, toast } from "./ui.js";

const KEY = "pb-say", COUNT = 16, safe = () => typeof crypto !== "undefined" && !!crypto.getRandomValues;
/** Every password made here since the page was opened, so that a meter can judge it by how it was made. */
export const made = new Set();
export const CHANCE = "Strong. Chosen by chance, not by a person.";
/** A whole number from 0 to n - 1, each as likely as the next: a draw from the uneven end of the range is thrown away. */
export function below(n) { const end = Math.floor(4294967296 / n) * n, v = new Uint32Array(1); do crypto.getRandomValues(v); while (v[0] >= end); return v[0] % n; }
/** The parts of a new password. words: the list, or nothing for digits. */
export function parts(words) {
  if (!words) return Array.from({ length: COUNT / 4 }, () => Array.from({ length: 4 }, () => below(10)).join(""));
  const got = new Set(); while (got.size < (words.length >= 2048 ? 5 : 6)) got.add(words[below(words.length)]); return [...got];
}
const isNum = (p) => /^\d+$/.test(p), cut = (p) => (isNum(p) ? p.match(/.{4}/g) : p.split("-"));
/** The password for the eye. It breaks only after a hyphen, or between groups of four digits, and what is selected has no spaces that are not in it. */
const shown = (p) => el("span.sp-pw", { dir: "ltr", translate: "no" }, isNum(p) ? cut(p).map((x) => el("span.sp-n", {}, x)).flatMap((x) => [x, el("wbr")]) : cut(p).flatMap((x, i, a) => [el("span", {}, x + (i < a.length - 1 ? "-" : "")), el("wbr")]));
const HOW = (p) => (isNum(p) ? `${COUNT} digits, no spaces.` : "All small letters. A hyphen between the words.");
const readOut = (p) => dialog("Read it out", el("div.sp-read", {}, el("ol", { dir: "ltr", translate: "no" }, cut(p).map((x) => el("li", {}, isNum(p) ? [...x].join(" ") : x))), el("p", {}, HOW(p))), [{ label: "Close", value: () => null }]).then(() => {});

/** The button and its panel. o: {fields: inputs to fill, not(): passwords it may not be, files(): how many files it is for, show(): turns the fields into readable text and gives a way back, next(): where to go after}. Nothing where there are no safe random numbers. */
export async function suggest({ fields, not = () => [], files = () => 1, show, next }) {
  if (!safe()) return null; const [{ choice, button }, { default: words }] = await Promise.all([import("./kit.js"), import("./say-words.js")]);
  let kind = "words", pw = ""; try { if (localStorage.getItem(KEY) === "numbers") kind = "numbers"; } catch { /* starts with words */ }
  const face = el("div.sp-face", { role: "status" }), how = el("p.small"), all = el("p.sp-all"), both = fields.length > 1;
  const fresh = () => { do pw = parts(kind === "words" && words).join(kind === "words" ? "-" : ""); while (pw.length > 32 || not().includes(pw) || made.has(pw)); face.replaceChildren(shown(pw)); how.textContent = kind === "words" ? `Words are in English. ${HOW(pw)}` : HOW(pw); count(); };
  const count = () => { const n = files(); all.textContent = n > 1 ? `The same password for ${plural(n, "file")}.` : ""; all.hidden = n < 2; };
  const sort = choice("Kind of password", [["words", "Words"], ["numbers", "Numbers"]], kind, (v) => { kind = v; try { localStorage.setItem(KEY, v); } catch { /* not remembered */ } fresh(); });
  const put = (vals) => fields.forEach((i, k) => { i.value = vals[k]; i.dispatchEvent(new Event("input", { bubbles: true })); });
  function use() {
    const was = fields.map((i) => i.value), back = show(); made.add(pw); put(fields.map(() => pw)); open(false); const say = both ? "Both fields are filled." : "The field is filled.";
    toast(say, was.some(Boolean) ? { label: "Undo", run: () => { put(was); back(); fields[0].focus(); } } : null); next();
  }
  const panel = el("div.sp", { hidden: true, id: "sp-" + fields[0].id }, sort.box, face, how, el("p.sp-ok", {}, "✓ " + CHANCE), all, el("div.acts", {}, button("Use this", use, ""), button("Another one", fresh, ".ghost"), button("Read it out", () => readOut(pw), ".ghost")), el("p.note", {}, "Write it down now. Nobody can open the file without it, and this site does not keep it. Do not send it in the same message as the file."));
  const b = button("Suggest one", () => open(panel.hidden), ".ghost.small", { "aria-expanded": "false", "aria-controls": panel.id });
  const open = (on) => { panel.hidden = !on; b.setAttribute("aria-expanded", String(on)); b.textContent = on ? "Close the suggestion" : "Suggest one"; if (on) { fresh(); b.scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" }); } };
  return { box: el("div.sp-box", {}, b, panel), count };
}

/** For the result: the suggested passwords once more, as long as the page is open. list: [[what it is for, password]]. */
export function keepsake(list, n = 1) {
  return el("div.sp-keep", {}, list.map(([label, p]) => {
    const spot = el("div.sp-face", { hidden: true }, shown(p)), say = el("p.small", { role: "status" });
    const open = (on) => { spot.hidden = !on; see.textContent = on ? "Hide the password" : "Show the password"; see.setAttribute("aria-expanded", String(on)); };
    const see = el("button.btn.ghost.small", { type: "button", "aria-expanded": "false", onclick: () => open(spot.hidden) }, "Show the password");
    const copy = el("button.btn.ghost.small", { type: "button", onclick: async () => {
      const ok = await import("./kit.js").then((k) => k.copy(p)).catch(() => false); if (!ok) { open(true); getSelection().selectAllChildren(spot.firstChild); }
      say.textContent = ok ? "Copied. Other apps on this device may see what is copied." : "This browser did not let us copy. The password is selected, so you can copy it yourself.";
    } }, "Copy");
    return el("div", {}, el("b", {}, label), spot, el("div.acts", {}, see, copy), say);
  }), el("p.small", {}, `${n > 1 ? `The same password for ${plural(n, "file")}. ` : ""}It stays here only until this page is closed. Do not send it in the same message as the file.`));
}
