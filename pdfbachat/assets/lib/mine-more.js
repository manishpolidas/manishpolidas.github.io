// My papers: what stands beside the papers, which are groups and how long before its end a paper is said to end soon. No page and no storage here.
// It is kept in one record, "e:more:0" {d: what tidy() gives, f: an empty file}. The key is that of an earlier version on purpose: a tab with an older page of this site writes papers without what it does not know, but it carries these records along, and locks them, when the password is changed there. So a group names its papers, and a paper does not name its groups.
// "Move to another device" may put a second one beside it, "e:more:1". The page joins them.
export const PERIODS = [30, 60, 90, 180, 365], SOON = 90, NAMED = 80, GROUPS = 200, BESIDE = /^e:more:\d+$/;
const row = (x) => !!x && typeof x === "object" && !Array.isArray(x), list = (v) => (Array.isArray(v) ? v : []), okId = (i) => typeof i === "string" && i.length > 0 && i.length <= 64, period = (n) => (PERIODS.includes(n) ? n : 0);
/** The name of a group as it is kept, or "" when there is nothing in it that can be seen. */
export const nameOf = (s) => { const t = typeof s === "string" ? [...s.replace(/[\s\p{Cc}]+/gu, " ").trim()].slice(0, NAMED).join("").trim() : ""; return /[\p{L}\p{N}\p{P}\p{S}]/u.test(t) ? t : ""; };
/** Two names with the same key are one group. */
export const keyOf = (s) => nameOf(s).normalize("NFC").toLowerCase();
/** soon: days for all papers, 0 when nothing was chosen. own: id -> days. groups: [{id, name, papers: [ids]}]. ch: when groups or own periods were changed last. */
export function tidy(v) {
  v = row(v) ? v : {}; const groups = []; for (const g of list(v.groups).filter(row)) { const name = nameOf(g.name), at = name && groups.find((x) => keyOf(x.name) === keyOf(name)), p = list(g.papers).filter(okId); if (at) at.papers = [...new Set([...at.papers, ...p])]; else if (name && groups.length < GROUPS) groups.push({ id: okId(g.id) && !groups.some((x) => x.id === g.id) ? g.id : newId(), name, papers: [...new Set(p)] }); }
  return { v: 1, soon: period(v.soon), own: Object.fromEntries(Object.entries(row(v.own) ? v.own : {}).filter(([i, n]) => okId(i) && period(n))), groups, ch: Number.isFinite(v.ch) ? v.ch : 0 };
}
const newId = () => [...crypto.getRandomValues(new Uint8Array(8))].map((x) => x.toString(16).padStart(2, "0")).join("");
/** Several of these as one. Nothing is taken away. Where two say different things, the first is right. */
export const join = (l) => tidy({ soon: l.find((x) => x.soon)?.soon, own: Object.assign({}, ...l.map((x) => x.own).reverse()), groups: l.flatMap((x) => x.groups), ch: Math.max(0, ...l.map((x) => x.ch)) });
export const isNone = (x) => !x.soon && !x.groups.length && !Object.keys(x.own).length;
export const find = (x, g) => x.groups.find((y) => y.id === g.id) || x.groups.find((y) => keyOf(y.name) === keyOf(g.name));
/** Puts papers into group g, {id, name} or {name}. It is made when it is not there. -> the group, or null when there are too many */
export function putIn(x, g, ids) { let y = find(x, g); if (!y) { const name = nameOf(g.name); if (!name || x.groups.length >= GROUPS) return null; x.groups.push((y = { id: newId(), name, papers: [] })); } y.papers = [...new Set([...y.papers, ...ids])]; return y; }
export function takeOut(x, g, ids) { const y = find(x, g); if (y) y.papers = y.papers.filter((i) => !ids.includes(i)); }

/* ---------- Soon ---------- */
export const periodOf = (x, id) => (Object.hasOwn(x.own, id) && x.own[id]) || x.soon || SOON;
/** Whole days from one date to another, both as 2027-03-14. Counted without a clock, so no time zone and no summer time can move them. */
export const days = (a, b) => Math.round((Date.parse(b) - Date.parse(a)) / 864e5);
/** "" without an end, or "gone", "soon", "far" */
export const stage = (end, today, n) => (!end ? "" : end < today ? "gone" : days(today, end) <= n ? "soon" : "far");
/** The days before the end on which a calendar says something: when it is soon, and then as before. */
export const alarms = (n) => [...new Set([n, 30, 7, 0])].filter((x) => x <= n);
export const next = (n) => (n === 365 ? "year" : `${n} days`), before = (n) => (n === 365 ? "A year before" : `${n} days before`);
