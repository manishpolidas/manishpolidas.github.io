// My details: name, address, birth date and more, typed once and used in any form. Kept in this browser only (pb-details), never sent. This file holds the data; the page is details-page.js.
import { uid } from "./core.js";

const KEY = "pb-details";
export const GROUPS = [["name", "Name"], ["about", "About you"], ["reach", "Phone and email"], ["home", "Address"], ["perm", "Permanent address"], ["family", "Family"], ["work", "Work and study"], ["bank", "Bank"], ["ids", "ID numbers"]];
/** k: key, t: label, g: group, type of the box, ac: autocomplete word, hide: shown as dots until asked, hint */
export const FIELDS = [
  { k: "name", t: "Full name", g: "name", ac: "name", hint: "As it is on your ID" }, { k: "first", t: "First name", g: "name", ac: "given-name" }, { k: "middle", t: "Middle name", g: "name", ac: "additional-name" }, { k: "last", t: "Last name or surname", g: "name", ac: "family-name" },
  { k: "dob", t: "Date of birth", g: "about", type: "date", ac: "bday" }, { k: "gender", t: "Gender", g: "about", opts: ["Female", "Male", "Other"] }, { k: "birthplace", t: "Place of birth", g: "about" }, { k: "nation", t: "Nationality", g: "about" }, { k: "marital", t: "Marital status", g: "about", opts: ["Single", "Married", "Divorced", "Widowed"] }, { k: "blood", t: "Blood group", g: "about" },
  { k: "phone", t: "Mobile number", g: "reach", type: "tel", ac: "tel" }, { k: "phone2", t: "Other phone number", g: "reach", type: "tel" }, { k: "email", t: "Email", g: "reach", type: "email", ac: "email" },
  ...["", "p"].flatMap((p) => [["line1", "House, building, street", "address-line1"], ["line2", "Area or landmark", "address-line2"], ["city", "City, town or village", "address-level2"], ["district", "District", ""], ["state", "State or region", "address-level1"], ["pin", "PIN or postcode", "postal-code"], ["country", "Country", "country-name"]].map(([k, t, ac]) => ({ k: p + k, t, g: p ? "perm" : "home", ...(ac && !p && { ac }) }))),
  { k: "father", t: "Father's name", g: "family" }, { k: "mother", t: "Mother's name", g: "family" }, { k: "spouse", t: "Husband's or wife's name", g: "family" }, { k: "guardian", t: "Guardian's name", g: "family" }, { k: "sosname", t: "Emergency contact", g: "family" }, { k: "sosphone", t: "Emergency contact's phone", g: "family", type: "tel" },
  { k: "job", t: "Occupation or job title", g: "work" }, { k: "company", t: "Employer, school or college", g: "work" }, { k: "degree", t: "Highest qualification", g: "work" }, { k: "income", t: "Yearly income", g: "work", hide: true },
  { k: "bankname", t: "Bank name", g: "bank" }, { k: "branch", t: "Branch", g: "bank" }, { k: "account", t: "Account number", g: "bank", hide: true }, { k: "ifsc", t: "IFSC, sort or routing code", g: "bank" },
  { k: "pan", t: "PAN or tax number", g: "ids", hide: true }, { k: "aadhaar", t: "Aadhaar or national ID number", g: "ids", hide: true }, { k: "passport", t: "Passport number", g: "ids", hide: true }, { k: "licence", t: "Driving licence number", g: "ids", hide: true }, { k: "voter", t: "Voter ID number", g: "ids", hide: true },
];
const KEYS = new Set(FIELDS.map((f) => f.k)), str = (v) => (typeof v === "string" ? v.slice(0, 400) : "");
/** A person: {id, who: what this set is called, f: {key: text}, own: [{k, t, v}] lines the person named, same: permanent address is the same} */
const tidy = (p) => ({ id: str(p.id) || uid(), who: str(p.who) || "Me", same: !!p.same, f: Object.fromEntries(Object.entries(p.f || {}).filter(([k, v]) => KEYS.has(k) && str(v).trim()).map(([k, v]) => [k, str(v)])), own: (Array.isArray(p.own) ? p.own : []).filter((x) => x && str(x.t).trim()).slice(0, 40).map((x) => ({ k: str(x.k) || uid(), t: str(x.t), v: str(x.v) })) });
const load = () => { try { const v = JSON.parse(localStorage.getItem(KEY) || "null"); return v && Array.isArray(v.list) ? { on: str(v.on), list: v.list.filter((p) => p && typeof p === "object").map(tidy) } : { on: "", list: [] }; } catch { return { on: "", list: [] }; } };
const store = (v) => { try { if (v.list.length) localStorage.setItem(KEY, JSON.stringify(v)); else localStorage.removeItem(KEY); } catch { return false; } document.dispatchEvent(new Event("pb-details")); return true; };
/** All people. */
export const people = () => load().list;
/** The person used last, or the first. null when nothing is kept. */
export const active = () => { const v = load(); return v.list.find((p) => p.id === v.on) || v.list[0] || null; };
export const use = (id) => store({ ...load(), on: id });
/** Saves one person (new or changed). False when the browser refused. */
export function keep(p) { const v = load(), i = v.list.findIndex((x) => x.id === p.id), q = tidy(p); if (i < 0) v.list.push(q); else v.list[i] = q; return store({ ...v, on: q.id }); }
export function drop(id) { const v = load(); return store({ on: v.on === id ? "" : v.on, list: v.list.filter((p) => p.id !== id) }); }
/** Runs fn whenever the details change, in this tab or another. */
export function onDetails(fn) { document.addEventListener("pb-details", fn); addEventListener("storage", (e) => { if (e.key === KEY || e.key === null) fn(); }); }

/* ---------- Values ---------- */
const iso = (s) => /^(\d{4})-(\d\d)-(\d\d)$/.exec(s || "");
/** "1999-04-07" in the order a form wants: "dmy" 07/04/1999, "mdy", "ymd", "text" 7 April 1999. sep: between the numbers. */
export function dateText(s, how = "dmy", sep = "/") { const m = iso(s); if (!m) return ""; const [, y, mo, d] = m; if (how === "text") return `${+d} ${new Date(+y, mo - 1, 1).toLocaleDateString("en-GB", { month: "long" })} ${y}`; return { dmy: [d, mo, y], mdy: [mo, d, y], ymd: [y, mo, d] }[how].join(sep); }
/** One value of a person as text, or "". Also: day, month, year, age, address, paddress (one line each), and names worked out from the parts that were typed. */
export function valueOf(p, k) {
  if (!p) return ""; const f = p.f, own = p.own.find((x) => x.k === k); if (own) return own.v; if (p.same && /^p(line1|line2|city|district|state|pin|country)$/.test(k)) return f[k.slice(1)] || "";
  if (f[k] && k !== "dob") return f[k]; const d = iso(f.dob), full = (f.name || "").trim().split(/\s+/).filter(Boolean);
  if (k === "dob") return dateText(f.dob); if (k === "year") return d ? d[1] : ""; if (k === "month") return d ? d[2] : ""; if (k === "day") return d ? d[3] : "";
  if (k === "age") { if (!d) return ""; const n = new Date(), a = n.getFullYear() - d[1] - (n.getMonth() + 1 < +d[2] || (n.getMonth() + 1 === +d[2] && n.getDate() < +d[3]) ? 1 : 0); return a >= 0 ? String(a) : ""; }
  if (k === "name") return [f.first, f.middle, f.last].filter(Boolean).join(" ");
  if (!f.first && !f.last && full.length > 1 && full.length < 4) { if (k === "first") return full[0]; if (k === "last") return full.at(-1); if (k === "middle") return full.length === 3 ? full[1] : ""; }
  if (k === "address" || k === "paddress") { const q = k === "address" ? "" : "p", g = (x) => valueOf(p, q + x), end = [g("state"), g("pin")].filter(Boolean).join(" "); return [g("line1"), g("line2"), g("city"), g("district") !== g("city") && g("district"), end, g("country")].filter(Boolean).join(", "); }
  return "";
}
/** Everything a person has, ready to show in a list: [{k, t, v, g, hide}] */
export const filled = (p) => (p ? [...FIELDS.map((x) => ({ k: x.k, t: x.t, v: valueOf(p, x.k), g: x.g, hide: x.hide })), { k: "address", t: "Whole address", v: valueOf(p, "address"), g: "home" }, ...p.own.map((x) => ({ ...x, g: "own" }))].filter((x) => x.v) : []);
