// Compare with a job advert, step 3 of the resume builder: which skills, tools, qualifications and duties of a pasted advert are in the resume, and which are not.
// It only compares words. The advert stays in the page's memory and is never stored. The words it knows are in advert-words.js; names it does not know are taken only where an advert lists them ("knowledge of ...", "Skills: ...").
import { el } from "./core.js";
import { toast } from "./ui.js";
import { WORDS, COVERS, FILLER, PLACES } from "./advert-words.js";

/* ---------- Words ---------- */
const L = "\\p{L}\\p{M}\\p{N}", tidy = (s) => String(s || "").normalize("NFC").replace(/[\u200b-\u200d\ufeff\u2060]/g, "").replace(/\u00a0/g, " ").replace(/[‘’`´]/g, "'").replace(/[‐‑‒]/g, "-"), key = (s) => tidy(s).toLowerCase().replace(/&/g, "and").replace(/[\s.\-/']/g, "");
// Words whose ending is part of the word. Without this, "nursery" would meet "nurse" and "counter" would meet "count".
const WHOLE = new Set("nursery customer customers custom customs letter letters number order paper papers computer server counter ledger water meter station position mention union section session mission commission permission motion nation relation relations matter master chapter power tower shower flower dinner summer winter partner partners other others user member members leader dealer dealers retailer retailers engineer career offer cover river silver corner banner manner bearer wire wired string spring ring thing being king wing ceiling evening morning building during feed need speed seed indeed red bed medium general excellent excellence".split(" "));
const ODD = { taught: "teach", sold: "sell", drove: "drive", driven: "drive", kept: "keep", dealt: "deal", met: "meet", wrote: "write", written: "write", built: "build", led: "lead", sent: "send", took: "take", taken: "take", made: "make", paid: "pay", gave: "give", given: "give", told: "tell", sang: "sing", taking: "take", making: "make", ran: "run", customers: "customer", letters: "letter", papers: "paper", orders: "order", ledgers: "ledger", computers: "computer", partners: "partner", dealers: "dealer", retailers: "retailer", counters: "counter", servers: "server", numbers: "number" };
export function stem(w) {
  w = w.toLowerCase().replace(/'s?$/, ""); w = ODD[w] || w; if (WHOLE.has(w) || w.length < 4 || !/^[a-z]+$/.test(w)) return w;
  w = w.replace(/ies$/, "y").replace(/([^s])s$/, "$1"); if (WHOLE.has(w)) return w; w = w.replace(/y$/, "");
  const t = w.replace(/(?:ations?|ating|ated|ate|ator)$/, "").replace(/(?:ings?|ed|ers?|ors?|ments?|ions?|e)$/, ""); return (t.length >= 3 ? t : w).replace(/([^aeiou])\1$/, "$1");
}
const SMALL = new Set("of the and in to for a an on with by at as or from your our their all any up per".split(" "));
let RE, EXACT, SOFT, BY;
/** The lists as one search for exact names, and as sets of word stems for duties. */
function ready() {
  if (RE) return; EXACT = new Map(); SOFT = new Map(); BY = new Map(); const src = [], q = (s) => s.replace(/[*+?^${}()|[\]\\]/g, "\\$&");
  for (const [k, forms] of WORDS) {
    const name = forms[0].replace(/^[=~^]/, ""), e = { id: name, k, name }; BY.set(name, e);
    for (const f0 of forms) {
      const mark = /^[=~^]/.test(f0) ? f0[0] : "", f = mark ? f0.slice(1) : f0, ws = f.split(/[\s-]+/), id = key(f), old = EXACT.get(id) || []; if (old.some((x) => x.mark === mark)) continue; EXACT.set(id, [...old, { e, mark, n: ws.length }]);
      src.push([f.length, q(tidy(f)).replace(/[\s-]+/g, "[\\s-]{0,2}").replace(/&|\band\b/gi, "(?:and|&)").replace(/\//g, "[/\\s-]?").replace(/\./g, "\\.?\\s?").replace(/([a-z])y$/i, "$1(?:y|ies)") + (/[a-z]$/i.test(f) && f.length > 2 && !mark ? "(?:e?s)?" : "")]);
      const st = ws.map((w) => w.toLowerCase()).filter((w) => !SMALL.has(w)).map(stem); if (k === "d" && !mark && st.length > 1 && /^[a-z\s-]+$/i.test(f)) for (const s of st.slice(0, 1)) SOFT.set(s, [...(SOFT.get(s) || []), { e, st }]);
    }
  }
  RE = new RegExp(`(?<![${L}])(?:${src.sort((a, b) => b[0] - a[0]).map((x) => x[1]).join("|")})(?![${L}#]|\\+)`, "giu");
}
const lookup = (s) => { const k = key(s); for (const x of [k, k.replace(/s$/, ""), k.replace(/es$/, ""), k.replace(/ies$/, "y")]) if (EXACT.has(x)) return EXACT.get(x); return []; };
/** An ordinary use of a word that is also the name of a program or a job. */
const NOT = { "HR work": [null, /^\s*(?:round|desk|team|manager|at\b|on\b|\+?\d)/i], "Office administration": [/\bfrom\s+$/i, /^\s*from\b/i], "Attendance records": [null, /^\s*(?:bonus|award|allowance|incentive)/i], Insurance: [/\b(?:medical|health|group|accident|free)\s+$/i], Recruitment: [/\b(?:cancel|cancel the|this|our)\s+$/i, /^\s*(?:drive|agency|consultancy|notice|is\b|will\b)/i], "Cash handling": [/\bcash\s+$/i, /^\s*(?:incentive|bonus|prize|reward|salary|award|on delivery)/i], "MS Excel": [/(?:\b(?:to|will|can|who|you|must|should|and|always|I|we|they|candidates?|people)\s+)$/i, /^\s+(?:in|at|as)\b/i], Tally: [null, /^\s+(?:the|cash|stock|with|figures|daily|physical|all|goods)\b/], React: [null, /^\s+(?:quick|calm|fast|to|well|prompt)/i], Outlook: [/\b(?:positive|good|right|healthy|the|an?)\s+$/i], Science: [/\b(?:computer|bachelor of|master of)\s+$/i], Commerce: [/\b(?:bachelor of|master of|e-?)\s*$/i], "Stock keeping": [null, /^\s*(?:market|broker|option)/i], Windows: [/\b(?:clean(?:ing)?|doors?(?: and)?|glass)\s+$/i], "Sales promotion": [/\b(?:fast|quick|early|regular)\s+$/i], Hygiene: [/\bpersonal\s+$/i], "Email writing": [/\b(?:your|by|on|via|us|through|an|send|resume|cv|to|valid)\s+$/i, /^\s*(?::|id\b|us\b|your\b|address\b|at\b|to\b)/i], "WhatsApp replies": [/\b(?:on|call|or|via|through|by|us|cv|resume)\s*[/]?\s*$/i, /^\s*(?::|no\b|number\b|at\b|your\b|cv\b|resume\b|us\b|karo\b|kare\b|only\b|\+?\d)/i], "10th pass": [null, /^\s*(?:of\b|jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec|floor|cross|main|road|street)/i], "12th pass": [null, /^\s*(?:of\b|jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec|floor|cross|main|road|street)/i], "8th pass": [null, /^\s*(?:of\b|jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec|floor|cross|main|road|street)/i], };
/** "Report to our CA" speaks of a person. "Must be a CA" and "with CA or CMA" ask for the qualification. */
const person = (b, a) => /^\s*(?:firms?|office)\b/i.test(a) || (!/^\s*(?:or\b|\/|inter|final|qualif|pass|certif|degree)/i.test(a) && !/\b(?:be|is|as|look\w*\s+for|need\w*|hir\w+|want\w*|search\w*\s+for|require[sd]?)\s+(?:an?\s+)?$/i.test(b) && /\b(?:our|the|with|to|an?|for|by|under|from|the\s+CS\s*(?:and|&))\s+$/i.test(b));
const SEP = /^[\s,/&|•()+]*(?:and|or|aur|ya|&)?[\s,/&|•()+]*$/i, mixed = (s) => (s.match(/\p{Ll}/gu) || []).length > (s.match(/\p{Lu}/gu) || []).length * 0.3 || !/\p{Lu}/u.test(s);
/** All known words in one line: [{e, from, to, said, at: the places of its own words}]. all: keep words that lie inside a longer find too. */
function find(t, all) {
  ready(); const v = [], low = mixed(t); let m; RE.lastIndex = 0;
  while ((m = RE.exec(t))) {
    const said = m[0].trimEnd(), from = m.index, to = from + said.length; RE.lastIndex = all ? from + Math.max(1, said.search(/[\s-]/) + 1 || said.length) : to;
    for (const { e, mark, n } of lookup(said)) {
      const before = t.slice(0, from), after = t.slice(to), item = (!before.trim() || /(?:[,:;/(•|+]|&\s|\b(?:and|or))\s*$/i.test(before)) && (!after.trim() || /^(?:\s*[,;/)|+.]|\s+&|\s*(?:and|or|preferred|required|basics?|knowledge|certifi\w+)\b)/i.test(after)); let ok = true;
      if (mark === "=") ok = low && said.replace(/[^A-Z]/g, "").length >= 2; else if (mark === "~") ok = (low && /^\p{Lu}/u.test(said) && /[\p{L}\d,:(&/-]\s*$/u.test(before)) || (item && /^\p{Lu}/u.test(said)) || null; else if (mark === "^") ok = (item && /^\p{Lu}/u.test(said)) || null;
      if (/^[a-z]\.?\s?[a-z]\.?$/i.test(said) && /\./.test(e.name) && !/\./.test(said) && !(/^[A-Z]{2}$/.test(said) && (low || item))) ok = false; // "be" is not B.E
      if (/^net$/i.test(said) && !(said === "NET" && item && low)) ok = false; if (said.length === 1 && (/&\s*$/.test(before) || /^\s*&/.test(after))) ok = false; const no = NOT[e.id]; if (no && mark !== "=" && ((no[0] && no[0].test(before) && (e.id !== "MS Excel" || /^\s+(?:in|at|as)\b/i.test(after))) || (no[1] && e.id !== "MS Excel" && no[1].test(after)))) ok = false;
      if (/^[bm]ed$/i.test(said) && !/^[BM]Ed$/.test(said) && !(/^[BM]ED$/.test(said) && item && low)) ok = false; // a 40 bed hospital is not B.Ed
      if (said === "CA" && person(before, after)) ok = false;
      if (e.id === "Teaching" && /\b(?:we|will|we'll)\s+$/i.test(before)) ok = false;
      if (ok === false) continue; v.push({ e, from, to, said, n, sure: ok, at: [...said.matchAll(/[^\s\-/.&]+/g)].map((x) => from + x.index) }); break;
    }
    // In a resume, "React Native" and "SQL Server" also say React and SQL. "Java Script" does not say Java.
    if (all) for (const sp of said.matchAll(/[\s-]+/g)) { const a = said.slice(0, sp.index), x = lookup(a).find((y) => !y.mark || (y.mark === "~" && /^\p{Lu}/u.test(a))); if (x && key(said) !== "javascript") v.push({ e: x.e, from, to: from + a.length, said: a, n: 1, sure: true, at: [from] }); }
  }
  // "word, excel and powerpoint": an ordinary word counts beside a tool.
  const tool = v.filter((x) => /[tp]/.test(x.e.k)), beside = (x) => tool.some((y) => y !== x && y.sure !== false && (y.to <= x.from ? SEP.test(t.slice(y.to, x.from)) && t.slice(y.to, x.from) : x.to <= y.from && SEP.test(t.slice(x.to, y.from)) && t.slice(x.to, y.from)));
  for (const x of tool) if (x.sure === null) x.sure = !!beside(x);
  const tk = [...t.matchAll(new RegExp(`[${L}+#']+`, "gu"))].map((x) => ({ s: stem(x[0]), a: x.index, b: x.index + x[0].length }));
  for (let i = 0; i < tk.length; i++) for (const { e, st } of SOFT.get(tk[i].s) || []) {
    const got = [i], near = st.length + 2; for (const s of st.slice(1)) { let j = -1; for (let d = 1; d <= near; d++) { if (tk[i + d]?.s === s && !got.includes(i + d)) { j = i + d; break; } if (tk[i - d]?.s === s && !got.includes(i - d)) { j = i - d; break; } } if (j < 0) break; got.push(j); }
    if (got.length < st.length) continue; const a = Math.min(...got), b = Math.max(...got), from = tk[a].a, to = tk[b].b, said = t.slice(from, to); if (b - a > near || /[,;:|•.]/.test(said)) continue; v.push({ e, from, to, said, n: st.length, soft: true, sure: true, at: got.map((g) => tk[g].a) });
  }
  const used = new Set(), out = []; for (const x of v.filter((x) => x.sure).sort((a, b) => b.n - a.n || !!a.soft - !!b.soft || b.to - b.from - (a.to - a.from) || a.from - b.from)) { if (!all && x.at.every((p) => used.has(p))) continue; x.at.forEach((p) => used.add(p)); out.push(x); }
  return out.sort((a, b) => a.from - b.from);
}

/* ---------- The advert ---------- */
const HEAD = "salary|ctc|pay|remuneration|stipend|perks|benefits|what we offer|we offer|you get|what you get|facilities|location|loc|locations|work location|job location|area|place|venue|address|about us|about the company|about company|company profile|company|timings?|work timing|working hours|working days|job timing|shift timing|shifts?|how to apply|to apply|contact|contact us|contact person|interview|interview date|selection|selection process|walk[- ]?in|walk[- ]?in interview|last date|disclaimer|age|age limit|gender|vacanc(?:y|ies)|no\\.? of vacanc(?:y|ies)|openings?|reporting to|joining|bond|notice period|documents|documents required|website|email|e-?mail id|whatsapp|phone|mobile|call|posted|वेतन|सैलरी|स्थान|पता|संपर्क|संपर्क करें|समय|उम्र|आयु", KEEP = "roles? and responsibilities|roles? & responsibilities|responsibilities|key responsibilities|duties|job description|job profile|jd|work|job role|role|post|position|job title|requirements?|key requirements|skills?|skills required|required skills|key skills|technical skills|must have|must know|good to have|nice to have|preferred|qualifications?|education|educational qualification|eligibility|eligibility criteria|essential qualification|experience|exp|desired candidate profile|candidate profile|what you will do|what we look for|who can apply|you bring|your day|subjects?|tools|software|योग्यता|काम|कार्य|अनुभव";
const skipHead = new RegExp(`^(?:${HEAD})\\s*(?:[:|–—]|-\\s|$)`, "iu"), keepHead = new RegExp(`^(?:${KEEP})\\s*(?:[:–—]|-\\s|$)`, "iu"), inline = new RegExp(`(?<=[\\s.,;|])(?=(?:${HEAD}|${KEEP})\\s*:)`, "giu");
const SKIP = /^(?:we offer|we provide|we are an? (?:equal|leading|fast|growing|reputed|well)|we are one of|salary\b.*\d|ctc\b|perks\b|send (?:your|cv|resume|us)|share (?:your )?(?:cv|resume)|mail (?:your|us|cv|resume)|apply (?:now|at|today|online)|interested candidates|call (?:us|now|after|before|\+?\d|[A-Z][a-z]+ \+?\d)|contact\b.*\d|whatsapp\b.*\d|interview\s*(?:on|at|date)|walk.?in interview|earn\b|age\b.*\d|last date|office timing|work(?:ing)? tim|time \S+ \d|free \w+|police verification|संपर्क|वेतन)/iu;
const ABOUT = /\b(?:is|are) (?:an?|one of|the|among)\b.*\b(?:leading|company|firm|manufacturer|provider|brand|start-?up|group|nbfc|chain|organi[sz]ation|largest|fastest|trusted)\b|\b(?:founded|established) in\b|\bpresence in\b/i, ASKS = /\b(?:looking for|require[sd]?|seeking|must|should|need|wanted|hiring|knowledge|experience)\b/i;
const PERK = /\b(?:PF|EPF|ESIC?|gratuity|medical insurance|health insurance|mediclaim|incentives?|bonus|paid leaves?|allowances?|accommodation|petrol|cab|canteen|meals?|overtime|insurance|free \w+|leave encashment)\b/gi, DUE = /\b(?:returns?|challans?|filing|compliance|payroll|working)\b/i;
const NOPE = /(?:^|\s)(?:no|without|not an?|never)\s+(?:\S+\s+){0,2}$/i, NOTASKED = /^[^,;.]{0,25}?\b(?:(?:is |are )?not (?:required|needed|necessary|mandatory|compulsory|a must)|(?:zaroori|jaruri|jaroori|zaruri) nahi|nahi chahiye|nahin chahiye|ज़?रूरी नहीं|नहीं चाहिए)/iu;
const ABBR = /(?:^|[\s(])(?:e\.?g|i\.?e|rs|sc|com|tech|ed|dip|exp|min|max|approx|pvt|ltd|no|nos|dr|mr|mrs|st|dept|govt|std|qual|b|m|d|el|p|बी|एम|डी|एल)$/iu;
/** Lines of the advert that can hold what it asks for. Pay, place, contact and "about us" are left out. */
export function lines(text) {
  const out = []; let off = false, fed = false, list = false;
  const raw = tidy(text).replace(/[*_~]{1,2}(?=\S)|(?<=\S)[*_~]{1,2}(?=\s|$|:)/g, "").replace(/(?:(?![©®™])\p{Extended_Pictographic}[\ufe0f\u200d\u{1F3FB}-\u{1F3FF}]*)+/gu, "\n").replace(/[•●▪◦‣➤➢►✓✔✦·]/g, "\n").replace(inline, "\n").split(/\r?\n/);
  for (let l of raw) {
    if (!l.trim()) { if (off && fed) off = false; list = false; continue; } l = l.trim().replace(/^(?:[-–—>]+|\(?\d{1,2}[.)]|\(?[a-h][.)])\s+/, "").trim(); if (!l) continue;
    for (const s0 of sentences(l)) {
      const s = s0.trim(); if (!s) continue; const skip = skipHead.test(s), keep = keepHead.test(s), bare = /[:–—-]?\s*$/.test(s) && !/[:–—-]\s*\S/.test(s) && s.split(/\s+/).length < 6;
      if (skip) { off = bare; fed = false; continue; } if (keep || (/:$/.test(s) && s.split(/\s+/).length < 7) || (off && ASKS.test(s))) { off = false; list = keep && bare ? s : false; } if (off) { fed = true; continue; }
      if (SKIP.test(s) || (!DUE.test(s) && !ASKS.test(s) && (s.match(PERK) || []).length > 1) || (ABOUT.test(s) && !ASKS.test(s))) continue; out.push({ t: s, list: !!list && !/^(?:roles?|resp|key resp|duties|job d|work|what you will|your day)/i.test(list) });
    }
  }
  return out;
}
function sentences(l) { const v = []; let a = 0; for (const m of l.matchAll(/[.!?।]+\s+|\s+\|\s+/g)) { if (m[0][0] === "." && (ABBR.test(l.slice(0, m.index).replace(/^.*?(\S+)$/, "$1")) || ABBR.test(l.slice(0, m.index).split(/[\s./]/).at(-1)))) continue; v.push(l.slice(a, m.index + m[0].trimEnd().length)); a = m.index + m[0].length; } v.push(l.slice(a)); return v; }
const FIRM = "Pvt|Private|Ltd|Limited|LLP|Inc|Corp|Technologies|Technology|Solutions|Enterprises|Industries|Infotech|Logistics|Finance|Hospitals?|Hotel|Schools?|Academy|Institute|Clinic|Media|Textiles|Appliances|Foods|Motors|Traders|Consultancy|Services|Systems|Labs|Group|Bank|EduTech|Playschool|College|University", CAP = "\\p{Lu}[\\p{L}\\p{N}&.'-]*";
/** Names of employers in the advert, as places in the text. They hold ordinary words too, as in "Sunrise Nursing Home". */
function firms(text) { const v = new Set(); for (const r of [new RegExp(`(?:${CAP}[ \\t]+){1,4}(?:${FIRM})\\b(?:\\.?[ \\t]+(?:${FIRM})\\b)*`, "gu"), new RegExp(`(?:^|\\n|[.!]\\s+)(${CAP}(?:[ \\t]+${CAP}){0,3})\\s+(?:is|are|requires?|needs?|seeks?|invites?)\\b`, "gu"), new RegExp(`\\b(?:at|join|About)\\s+(${CAP}(?:[ \\t]+${CAP}){0,3})`, "gu"), /\bcompany(?: name)?\s*[:-]\s*([^\n|,]+)/gi]) for (const m of text.matchAll(r)) { const n = (m[1] || m[0]).trim(); if (!/^(?:The|We|You|Candidates?|This|He|She|It|Freshers?|Us|Applications?|MS|Microsoft|There|Our|Work|Job|Salary|Experience|Training)$/i.test(n)) v.add(n); } return [...v]; }
const CUE = /\b(?:(?:good |basic |working |sound |strong |prior |hands[- ]on |some )*(?:knowledge|experience|exposure|proficien(?:t|cy)|familiar(?:ity)?|skilled|expertise|hands[- ]on|command|trained|training|certifi(?:ed|cation|cate)|versed|must know|should know|knows|operate|using|use of|tools like|tools such as|such as|software like))\s+(?:(?:of|in|with|on|over|to|using|operating)\s+)?/gi, LIST = /^(?:key |required |must.have |technical |preferred |good to have |nice to have |must have|good to have|nice to have|other )*(?:skills?|tools|software|subjects?|requirements?|)\s*(?:required|needed)?\s*(?::|-\s)\s*/i;
const EDGE = /^(?:the|a|an|any|some|good|basic|basics of|strong|sound|excellent|working|knowledge of|experience in|other|various|relevant|both|own|our|of|in|with|using|on|as|to|like|advanced|modern|minimum|valid)\s+|\s+(?:skills?|knowledge|basics?|preferred|required|mandatory|compulsory|etc\.?|is|are|software|tools?|programming|experience|trained|certified|certification|helps|useful)$/i;
const LOUD = new Set("CTC LPA PF ESI ESIC WFH CV AM PM IST MNC JD NCR ID OTP INR RS HR IT CEO MD NA TA DA PA PM OT CL PL BGV PAN KYC UG PG SC ST OBC EWS PWD UR MIN MAX YRS YR EXP HQ UAE USA UK US EU NBFC CA TV AC FAQ OK VIP LTD LLP PVT INC FMCG NGO SME CBD MIDC GIDC SEZ IIT IIM NIT II III IV VI VII VIII IX XI ASAP EOD TAT KPI KRA ESOP LTA HRA PPO WFO MBA BE BA MA ME CS EC EE ECE GF FF".split(" "));
const VERB = "arrang assembl assist calculat calibrat check clean collect conduct coordinat copy count cut deliver design display download draw edit explain feed fil fold format grad guid handl inspect install issu keep label lay load maintain mak manag measur mix monitor mount observ operat organis organiz pack paint past plan plaster polish post prepar print process punch read receiv record repair replac run scan serv set sew sort steriliz sterilis stitch submit supervis tak test track train updat upload us verif wash weigh writ".split(" "), DOES = new RegExp(`^(?:(?:you|they|he|she|will|be|to|can|should|must|who|also|and|then|work includes|job involves|duties include)\\s+)*((?:${VERB.join("|")})(?:e|es|y|ies|s|ing|ting|ning)?)\\s+(?:the |a |an |all |our |new |daily |basic )*`, "i");
/** The main words of an advert, in its order: [{id, name, k, said, line, at}]. */
export function wordsOf(text) {
  text = tidy(text); const ls = lines(text), fs = firms(text), fw = new Set(fs.flatMap((n) => n.toLowerCase().split(/[\s-]+/))), out = new Map(), add = (x) => { const o = out.get(x.id); if (!o) out.set(x.id, x); };
  for (const { t, list } of ls) {
    const inFirm = (a, b) => fs.some((n) => { const i = t.indexOf(n); return i >= 0 && a >= i && b <= i + n.length; }), gone = (a, b) => NOPE.test(t.slice(0, a)) || NOTASKED.test(t.slice(b));
    const known = find(t); for (const x of known) if (!inFirm(x.from, x.to) && !gone(x.from, x.to)) add({ id: x.e.id, name: / and /.test(x.e.name) && !/\band\b|&/i.test(x.said) ? x.said[0].toUpperCase() + x.said.slice(1) : x.e.name, k: x.e.k, said: x.said, line: t, at: [x.from, x.to] });
    const free = (a, b) => !known.some((x) => x.from < b && x.to > a) && !inFirm(a, b) && !gone(a, b), take = (raw, a, doing = "", b0 = a) => {
      let s = raw, n; while ((n = s.replace(EDGE, (m, i) => (i === 0 && !/^\s/.test(m) ? ((a += m.length), "") : ""))) !== s) s = n; a += s.length - s.trimStart().length; s = s.trim().replace(/[.:!?]+$/, ""); const ws = s.split(/[\s-]+/).filter(Boolean); if (!s || ws.length > 3 || s.length > 32 || s.length < 2 || !free(a, a + s.length)) return; if (doing && ws.length > 2) return;
      if (ws.some((w) => { const l = w.toLowerCase(); return FILLER.has(l) || PLACES.has(l) || fw.has(l) || FILLER.has(l.replace(/s$/, "")) || LOUD.has(w) || !/^[\p{L}][\p{L}\p{M}\p{N}+#.']*$/u.test(w); })) return; if (/[\u0900-\u0dff]/.test(s) || ws.some((w) => /(?:ly|ful|ive|ous|able|ible|ier|est)$/i.test(w)) || (ws.length === 1 && s.length < 3)) return;
      const st = ws.map(stem); if (doing) { st.unshift(stem(doing.trim().split(/\s+/)[0])); s = t.slice(b0, a + s.length); a = b0; } if (st.length > 1 && [...out.values()].some((x) => x.st && x.st.join(" ") === st.slice(1).join(" "))) return;
      add({ id: "~" + st.join(" "), name: /^[a-z]/.test(s) ? s[0].toUpperCase() + s.slice(1) : s, k: "o", said: s, line: t, at: [a, a + s.length], st });
    };
    const cut = (from) => { let end = t.length; const stop = /[.;:!?](?:\s|$)|\s(?:is|are|will|would|must|should|for|at|from|by|who|which|that|as|so|during|before|after|when|per|if|while|than|has|have|can|may|helps|to|with|in|on)\s/gi; stop.lastIndex = from; const m = stop.exec(t); if (m) end = m.index; let a = from; for (const p of t.slice(from, end).split(/([,/•()|&+]\s*|\s+(?:and|or|aur|ya)\s+)/i)) { take(p, a); a += p.length; } };
    for (const m of t.matchAll(CUE)) cut(m.index + m[0].length); const h = LIST.exec(t); if (h && h[0].trim().length > 2) cut(h[0].length); else if (list && t.split(/\s+/).length <= 12) cut(0);
    // Lists of three or more, and duties such as "prepare test papers".
    const bits = []; let at = 0; for (const p of t.split(/((?:[,;•()|&:]|\.$)\s*|\s+(?:and|or|aur|ya)\s+)/i)) { if (p.trim() && !/^(?:[,;•()|&:.]|and|or|aur|ya)$/i.test(p.trim())) bits.push([p, at]); at += p.length; }
    const many = (t.match(/[,;]/g) || []).length > 1; for (const [p, a] of bits) {
      const v = DOES.exec(p), lead = p.length - p.trimStart().length; if (v) { const from = a + v[0].length, rest = p.slice(v[0].length).split(/\s(?:is|are|will|for|at|from|by|who|which|that|as|so|during|before|after|when|per|if|than|to|with|in|on|of|into|using|over|every|while|neatly|properly|daily)\s/i)[0]; take(rest, from, v[1], a + v[0].indexOf(v[1])); }
      else if (many && p.trim().split(/\s+/).length < 4) take(p.trim(), a + lead);
    }
    if (mixed(t)) for (const m of t.matchAll(/(?<![\p{L}\p{N}@./])(?:[A-Z][A-Z0-9]{2,6}|[A-Z][a-z]+(?:[A-Z][a-z]*)+)(?![\p{L}\p{N}@]|\.\p{L})/gu)) if (!/^[IVX]+$/.test(m[0])) take(m[0], m.index);
  }
  return [...out.values()];
}

/* ---------- The two together ---------- */
const same = (a, b) => key(a).replace(/s$/, "") === key(b).replace(/s$/, "");
/** What the resume has: a test for one word of the advert -> the resume's wording, or null. */
export function reader(rows) {
  const have = new Map(), ls = rows.map(tidy).filter((x) => x.trim()); for (const l of ls) for (const p of l.split(/[;•]|\.\s+(?=\p{Lu})/u)) for (const x of find(p, true)) if (!have.has(x.e.id)) have.set(x.e.id, x.said);
  const toks = ls.map((l) => [...l.matchAll(new RegExp(`[${L}+#']+`, "gu"))].map((x) => ({ s: stem(x[0]), a: x.index, b: x.index + x[0].length })));
  const near = (st) => { for (const [n, tk] of toks.entries()) for (let i = 0; i < tk.length; i++) { const g = tk.slice(i, i + st.length + 3), at = st.map((s) => g.findIndex((x) => x.s === s)); if (at.every((x) => x >= 0)) { const a = Math.min(...at), b = Math.max(...at), s = ls[n].slice(g[a].a, g[b].b); if (!/[,;:|]/.test(s)) return s; } } return null; };
  return (w) => { if (w.st) return near(w.st); if (have.has(w.id)) return have.get(w.id); for (const c of COVERS[w.id] || []) if (have.has(c)) return have.get(c); if (w.id === "MS Office") { const o = ["MS Excel", "MS Word", "PowerPoint"].filter((x) => have.has(x)); if (o.length > 1) return o.map((x) => have.get(x)).join(", "); } return null; };
}
export const compare = (text, rows) => { const has = reader(rows); return wordsOf(text).map((w) => ({ ...w, found: has(w) })); };

/* ---------- Skills field ---------- */
/** The skills text with one word more: on the line that holds words of its kind, else on a line of plain words, else on a line of its own. */
export function putSkill(text, w) {
  if (!text.trim()) return w.name; const ls = text.replace(/\s+$/, "").split("\n"), label = (l) => { const i = l.indexOf(":"); return i > 0 && i < 30; }, kinds = (l) => find(l, true).filter((x) => x.e.k === w.k).length;
  let i = -1, top = 0; if (w.k !== "o") ls.forEach((l, n) => { const c = /[tplc]/.test(w.k) || !label(l) ? kinds(l) : 0; if (c > top) { top = c; i = n; } });
  if (i < 0) i = ls.findIndex((l) => /^other skills:/i.test(l)); if (i < 0) i = ls.findLastIndex((l) => l.trim() && !label(l) && l.includes(",")); if (i < 0) return [...ls, "Other skills: " + w.name].join("\n");
  ls[i] = ls[i].replace(/[\s,;.]+$/, "") + (/:$/.test(ls[i].trim()) ? " " : ", ") + w.name; return ls.join("\n");
}
/** Takes that word out again and leaves everything typed since. */
export function dropSkill(text, w, was) {
  if (text === was.after) return was.before; const n = w.name.toLowerCase(); let done = false;
  return text.split("\n").reverse().filter((l) => done || !(l.trim().toLowerCase() === "other skills: " + n || l.trim().toLowerCase() === n) || ((done = true), false)).map((l) => { if (done) return l; const i = l.indexOf(":"), h = i > 0 && i < 30 ? l.slice(0, i + 1) + " " : "", p = l.slice(h ? i + 1 : 0).split(","), k = p.findLastIndex((x) => x.trim().toLowerCase() === n); if (k < 0) return l; done = true; p.splice(k, 1); return (h + p.join(",").trim()).trimEnd(); }).reverse().join("\n");
}

/* ---------- On the page ---------- */
export const MOST = 20000; // letters of an advert that are read
const SHORT = "Paste the whole advert, with its list of skills.", FIRST = 10;
const share = (t, r) => (t.match(r) || []).length / ((t.match(/\p{L}/gu) || []).length || 1);
/** The part of the advert round the word, with the word marked. */
function quote(w) { let [a, b] = w.at, t = w.line; const from = a > 70 ? t.indexOf(" ", a - 60) + 1 : 0, to = t.length > b + 80 ? t.lastIndexOf(" ", b + 70) : t.length; return el("span.av-q", {}, from ? "…" : "", t.slice(from, a), el("mark", {}, t.slice(a, b)), t.slice(b, Math.max(b, to)), to < t.length ? "…" : ""); }
/** cv: {rows() texts of the resume, skills() and set(text) its skills field, show(word) and study() go to a field, example() still the made-up one}. -> {box, update} */
export function advert(cv) {
  const box = el("div.av"), id = "av-text", ta = el("textarea", { id, rows: "7", autocomplete: "off", spellcheck: "false", "aria-describedby": "av-stay" }), res = el("div.av-res", { hidden: true }), say = el("p.av-say", { role: "status" }), more = el("div.av-notes"), miss = el("div.av-miss"), both = el("div.av-both");
  let words = [], gone = new Set(), added = new Map(), all = false, timer, last = "";
  const wipe = el("button.lnk", { type: "button", hidden: true, onclick: () => { const t = ta.value, g = gone, a = added; ta.value = ""; gone = new Set(); added = new Map(); read(); ta.focus(); toast("Advert removed.", { label: "Undo", run() { ta.value = t; gone = g; added = a; read(); ta.focus(); } }); } }, "Remove the advert");
  function read() { clearTimeout(timer); const t = ta.value.slice(0, MOST); if (t !== last) { last = t; all = false; words = t.trim() ? wordsOf(t) : []; } update(); }
  ta.addEventListener("input", () => { clearTimeout(timer); timer = setTimeout(read, 350); });
  function add(w) { const before = cv.skills(), after = putSkill(before, w); added.set(w.id, { before, after }); cv.set(after); update(w.id); }
  function undo(w) { const now = cv.skills(), next = dropSkill(now, w, added.get(w.id)); added.delete(w.id); if (next !== now) cv.set(next); update(w.id); }
  const row = (w) => { const on = w.found && added.has(w.id), b = (cls, label, run, aria) => el(cls, { type: "button", "data-w": w.id, "aria-label": aria, onclick: run }, label);
    return el("li" + (on ? ".on" : ""), {}, el("b", {}, w.name), quote(w), el("div.av-do", {}, on ? [el("span.good", {}, "Added to skills"), b("button.btn.ghost.small", "Undo", () => undo(w), `Undo adding ${w.name}`), b("button.lnk", "See it", () => cv.show(w.name), `See ${w.name} in the skills field`)]
      : [w.k === "q" ? b("button.btn.ghost.small", "Go to education", () => cv.study(), `Go to education, to write ${w.name}`) : b("button.btn.ghost.small", "Add to skills", () => add(w), `Add ${w.name} to skills`), b("button.lnk", "Not true for me", () => drop(w), `${w.name} is not true for me`)])); };
  function drop(w) { const l = left(), n = l.findIndex((x) => x.id === w.id), next = l[n + 1] || l[n - 1]; gone.add(w.id); update(next?.id); if (!next) miss.querySelector("button,h3")?.focus(); toast(`${w.name} removed from this list.`, { label: "Undo", run() { gone.delete(w.id); all = true; update(w.id); } }); }
  const left = () => words.filter((w) => (!w.found || added.has(w.id)) && !gone.has(w.id));
  function update(focus) {
    const t = ta.value.trim(), act = document.activeElement; focus ||= res.contains(act) && act.dataset.w; wipe.hidden = !ta.value; res.hidden = !t; if (!t) { say.textContent = ""; return; }
    const has = reader(cv.rows()); words = words.map((w) => ({ ...w, found: has(w) })); for (const w of words) if (!w.found) added.delete(w.id);
    const notes = [], nw = (t.match(/[\p{L}\p{N}]+/gu) || []).length, hi = share(t, /\p{Script=Devanagari}/gu), other = share(t, /[\u0600-\u06ff\u0980-\u0dff]/g), mix = (t.match(/\b(?:chahiye|chahie|hai|hain|aana|aani|karna|karo|nahi|liye|hona|honi|wala|wale)\b/gi) || []).length;
    const none = !words.length || (nw < 12 && words.length < 3); miss.hidden = both.hidden = none;
    if (other > 0.3) notes.push("This compares adverts in English, and common words in Hindi. It cannot read other scripts."); else if (hi > 0.2 || mix > 1) notes.push("Only common words are known in Hindi, such as टैली, कंप्यूटर and बिल. Read the rest of the advert yourself too.");
    if (ta.value.length > MOST) notes.push("This is a long text. Only the first part was compared.");
    if (none) { say.textContent = nw < 25 ? SHORT : other > 0.3 ? "Nothing here could be compared." : "No skills, tools or qualifications were found in this text. " + SHORT; more.replaceChildren(...notes.map((n) => el("p.small", {}, n))); return; }
    const l = left(), m = l.filter((w) => !w.found), y = words.filter((w) => w.found), pl = (n) => (n === 1 ? "1 word is" : `${n} words are`), out = words.filter((w) => gone.has(w.id) && !w.found);
    const text = `${pl(y.length)} in both, ${m.length} only in the advert.`; if (say.textContent !== text) say.textContent = text;
    if (cv.example()) notes.unshift("Step 2 still holds the made-up example. Write your own details there first."); more.replaceChildren(el("p.small", {}, "This only compares words. It does not tell you if you will be chosen. Add only what is true."), ...notes.map((n) => el("p.small.av-n", {}, n)));
    const at = l.findIndex((w) => w.id === focus); if (at >= FIRST) all = true; const show = all ? l : l.slice(0, FIRST);
    miss.replaceChildren(...[el("h3", { tabindex: "-1" }, "Only in the advert"), l.length ? el("ul.av-l", {}, show.map(row)) : el("p.small", {}, "Nothing left in this list."), show.length < l.length && el("p.acts", {}, el("button.btn.ghost.small", { type: "button", onclick: () => { all = true; update(l[FIRST].id); } }, `Show ${l.length - show.length} more`)), out.length && el("p", {}, el("button.lnk", { type: "button", onclick: () => { const w = out[0]; gone.clear(); update(w.id); } }, `Bring back ${out.length === 1 ? "1 removed word" : `${out.length} removed words`}`))].filter(Boolean));
    both.replaceChildren(el("h3", {}, "In both"), y.length ? el("ul.av-b", {}, y.map((w) => el("li", {}, el("b", {}, w.name), !same(w.found, w.name) && el("span", {}, `Found as “${w.found.length > 60 ? w.found.slice(0, 57) + "…" : w.found}”`)))) : el("p.small", {}, "No words of the advert are in your resume yet."));
    if (focus) [...miss.querySelectorAll("[data-w]")].find((x) => x.dataset.w === focus)?.focus();
  }
  res.append(say, more, el("div.av-two", {}, miss, both)); box.append(el("p.small", { id: "av-stay" }, "If you have one. See which of its words your resume does not mention. The advert stays on this page and is not saved."), el("label", { for: id }, "Paste the advert"), ta, wipe, res);
  return { box, update };
}
