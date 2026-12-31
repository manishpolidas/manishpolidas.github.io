// One reader for every box in which a person types an amount, a quantity or a percentage. Checked by _src/test-amounts.mjs.
// Nothing is guessed and nothing is left out in silence: a text is either one whole number, or nothing, or it is marked and asked about.
import { el, uid } from "./core.js";

/** What stands under a box whose text is not one number. */
export const SAY = "Type only the number, such as 410.";
/** Signs and codes of money, as they are written before or after an amount. */
const RUPEE = "₹|₨|inr|rupees?|rs|re|रुपये|रुपए|रु|रू";
const MONEY = `\\p{Sc}|${RUPEE}|(?:US|A|C|S|HK|NZ|NT|R|Z)\\$|E£|AED|ARS|AUD|BDT|Tk|BHD|BD|BRL|CAD|CHF|Fr|CLP|CNY|COP|CZK|Kč|DKK|kr|DZD|DA|EGP|ETB|Br|EUR|GBP|GHS|GH₵|HKD|HUF|Ft|IDR|Rp|ILS|JOD|JD|JPY|KES|KSh|KRW|KWD|KD|LKR|MAD|DH|MXN|MYR|RM|NGN|NOK|NPR|NZD|OMR|RO|ISK|JMD|MUR|PEN|S/|PHP|PKR|PLN|zł|QAR|QR|RON|lei|RSD|RUB|RWF|FRw|SAR|SR|SEK|SGD|THB|TND|DT|TRY|TTD|TWD|TZS|TSh|UAH|UGX|USh|USD|UYU|VND|XAF|F ?CFA|XOF|CFA|ZAR|R|ZMW|ZK`;
const edges = (s) => [new RegExp(`^(?:${s})(?:(?<=\\p{L})\\.)?\\s*(?=[\\d.,])`, "iu"), new RegExp(`(?<=[\\d.,/=-])\\s*(?:${s})\\.?$`, "iu")], OF = { any: edges(MONEY), INR: edges(RUPEE) };
const own = new Map(), signs = (cur) => OF[cur] || own.get(cur) || own.set(cur, edges(cur)).get(cur);

/** Digits of every script as 0 to 9. They stand ten in a row, so the value is how far the row goes back. */
const latin = (s) => s.replace(/\p{Nd}/gu, (c) => { let v = 0; const at = c.codePointAt(0); while (v < 9 && /\p{Nd}/u.test(String.fromCodePoint(at - v - 1))) v++; return at < 128 ? c : String(v); });
const GROUPS = { ",": /^\d{1,3}(?:,\d{2,3})*,\d{3}$/, " ": /^(?:\d{1,3}(?: \d{3})+|\d{1,2}(?: \d{2})* \d{3})$/, ".": /^\d{1,3}(?:\.\d{3})+$/, "'": /^\d{1,3}(?:'\d{3})+$/ };

/** What was typed -> {empty: true}, {n: the number, text: the same as "1200.50"} or {bad: words for the person}.
    dec: the mark of the part below one that this page writes, "." or ",". It only decides about "1.200" and "1,200", which can be read in two ways: with "." they are 1.2 and 1200, with "," the other way round.
    cur: whose signs may stand beside the number: "INR", "any", "" for none, or a pattern of its own. unit: another sign that may stand behind it, such as "%". */
export function amount(typed, { dec = ".", cur = "INR", unit = "" } = {}) {
  const bad = { bad: SAY }; let s = String(typed ?? "").replace(/[\u00ad\u061c\u200b-\u200f\u202a-\u202e\u2060\u2066-\u2069\ufeff]/g, ""); if (!s.trim()) return { empty: true };
  if (/\p{No}|\p{Nl}/u.test(s)) return bad; // a raised 2 or a circled 1 must not become a digit of the number
  s = latin(s.normalize("NFKC")).replace(/\s+/g, " ").trim(); if (unit && s.endsWith(unit)) s = s.slice(0, -unit.length).trim();
  if (cur) { const [front, back] = signs(cur); s = s.replace(front, "").replace(/(?<=\d)\s*(?:\/\s*[-–—=])?\s*only\.?$/i, "").replace(/(?<=[\d.])\s*\/\s*[-–—=]?$|(?<=\d[.,])[-–—]{1,2}$/, "").replace(back, "").replace(/(?<=\d)\s*\/\s*[-–—=]$/, "").trim(); }
  s = s.replace(/[’‘ʼ´`]/g, "'").replace(/٬/g, "'"); if (s.includes("٫")) { if (/[.,]/.test(s)) return bad; s = s.replace("٫", "."); dec = "."; }
  if (!/\d/.test(s) || /[^\d., ']/.test(s) || (s.includes(" ") && s.includes("'"))) return bad;
  const n = (c) => s.split(c).length - 1, dots = n("."), commas = n(","); let mark = "";
  if (dots && commas) { mark = s.lastIndexOf(".") > s.lastIndexOf(",") ? "." : ","; if (n(mark) > 1 || s.endsWith(mark)) return bad; }
  else if (dots + commas === 1) {
    const c = dots ? "." : ",", [a, z] = s.split(c); mark = c;
    if (c !== dec && z.length > 2 && !/^0?$/.test(a)) { if (z.length > 3 || !/^[1-9]\d{0,2}$/.test(a)) return bad; mark = ""; }
  }
  const at = mark ? s.lastIndexOf(mark) : s.length, whole = s.slice(0, at), part = s.slice(at + 1), seps = [...new Set(whole.replace(/\d/g, ""))];
  if (/\D/.test(part) || seps.length > 1 || (seps.length && !GROUPS[seps[0]].test(whole)) || (!whole && !part)) return bad;
  const w = whole.replace(/\D/g, "").replace(/^0+(?=\d)/, "") || "0"; if (w.length > 13) return { bad: "That number is too large. Check it." };
  const text = part ? `${w}.${part}` : w; return { n: +text, text };
}
/** Only the number: null when the box is empty, NaN when it cannot be read. */
export const numberOf = (typed, how) => { const a = amount(typed, how); return a.empty ? null : a.bad ? NaN : a.n; };

/** The words under one box. row: where they stand, input: the box they are about. Gives say(text): "" takes them away. */
export function under(row, input) {
  const p = el("p.bad.amt-bad", { id: "bad-" + uid(), role: "alert", hidden: true }), had = input.getAttribute("aria-describedby"); row.append(p);
  return (text) => { text ||= ""; if (p.textContent !== text) p.textContent = text; p.hidden = !text; if (text) { input.setAttribute("aria-invalid", "true"); input.setAttribute("aria-describedby", [had, p.id].filter(Boolean).join(" ")); } else { input.removeAttribute("aria-invalid"); had ? input.setAttribute("aria-describedby", had) : input.removeAttribute("aria-describedby"); } };
}
/** Watches one box: a text that cannot be read is marked at once, and the words come when the person stops or leaves. ok(n): more to ask of a number, words or "". Gives {look(now): is it wrong, clear()}. */
export function watch(row, input, how, ok) {
  const say = under(row, input); let t = 0, mine = false;
  const why = () => { const a = amount(input.value, how); return a.bad || (a.empty ? "" : ok?.(a.n) || ""); }, look = (now) => { clearTimeout(t); const w = why(); if (!w) { if (mine) say(""); mine = false; } else if (now || mine) { say(w); mine = true; } else { input.setAttribute("aria-invalid", "true"); mine = true; t = setTimeout(() => say(why()), 700); } return w; };
  input.addEventListener("input", () => look()); input.addEventListener("blur", () => look(true)); return { look, say: (w) => { mine = !!w; say(w); }, clear: () => { clearTimeout(t); mine = false; say(""); } };
}
