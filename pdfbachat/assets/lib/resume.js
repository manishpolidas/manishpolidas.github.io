// Resume builder: one form, four templates, PDF with real text, and its LaTeX source for who asks. The paper stands beside the form and the main button in a bar, both in the style of the question paper (questions.css). The same page has a second view, #letter: a cover letter that starts from this resume (cover-letter.js).
// Several resumes can be kept (resumes.js). This page holds one of them, writes only that one, and never over a newer one from another tab.
import { L, download, el, esc, inIndia, openLib, out, plural, UserError } from "./core.js";
import { fields, results, meter, dialog, busy, toast } from "./ui.js";
import { advert } from "./advert.js";
import { paperHere } from "./office-letters.js";
import { valueOf } from "./details.js";
import { offer, fromContact } from "./details-offer.js";
import { FIRST, MINE, add, against, askName, blank, body, commit, example, fileOf, free, full, inWords, leftOver, load, q, rowsOf, shelf } from "./resumes.js";
export const KEY = "pb-cv";
const INDIAN = { name: "Asha Verma", role: "Data Analyst", contact: "asha.verma@example.com | +91 90000 00000 | Pune | linkedin.com/in/example", summary: "Analyst with 4 years of experience turning sales and supply data into decisions. Strong in SQL, Python and clear writing.",
  jobs: [{ a: "Data Analyst", b: "Northwind Retail", c: "Pune", d: "Jun 2023 - Present", p: "Built a stock forecast used by 40 stores, cutting out-of-stock days by 18%\nMoved 12 weekly reports to one dashboard, saving 9 hours a week" }, { a: "Junior Analyst", b: "Blue River Logistics", c: "Mumbai", d: "Jul 2021 - May 2023", p: "Cleaned 3 years of delivery data and found routes that cost 11% too much\nTrained 6 colleagues in SQL" }],
  edu: [{ a: "B.Sc. Statistics", b: "Savitribai Phule Pune University", c: "Pune", d: "2018 - 2021", p: "CGPA 8.6 of 10" }], proj: [{ a: "Monsoon and vegetable prices", b: "Personal project", c: "", d: "2024", p: "Studied 10 years of mandi prices for 5 crops and published the method" }], skills: "Languages: SQL, Python, R\nTools: Power BI, Excel, Git\nSpoken: English, Hindi, Marathi", extra: "Google Data Analytics Certificate, 2022" };
const WORLD = { name: "Maria Lopez", role: "Customer Support Lead", contact: "maria.lopez@example.com | +1 202 555 0142 | Lakeside | linkedin.com/in/maria-example", summary: "Support lead with 5 years in busy service teams. Clear writer, calm on the phone, and quick to see what goes wrong twice.",
  jobs: [{ a: "Customer Support Lead", b: "Bright Harbour Travel", c: "Lakeside", d: "Mar 2022 - Present", p: "Led a team of 8 that answers 300 messages a day\nCut the waiting time from 9 hours to 2 with a set of ready answers" }, { a: "Support Assistant", b: "Green Lane Books", c: "Riverton", d: "Jun 2019 - Feb 2022", p: "Took 60 calls a day, with 94% of callers satisfied\nWrote the guide that new staff start with" }],
  edu: [{ a: "B.A. Communication", b: "Lakeside University", c: "Lakeside", d: "2016 - 2019", p: "Final project on clear letters to customers" }], proj: [{ a: "Neighbourhood repair day", b: "Volunteer", c: "", d: "2023", p: "Planned 4 events where 120 broken things were mended" }], skills: "Tools: Help desk software, Excel, Word\nWork: Training, planning, reports\nSpoken: English, Spanish", extra: "First aid certificate, 2023" };
/** The made-up examples. The page starts with the one for this region, and knows both when it looks for what is still made up. */
export const SAMPLES = [INDIAN, WORLD], sample = inIndia() ? INDIAN : WORLD;
const T = [["classic", "Classic"], ["modern", "Modern"], ["sidebar", "Sidebar"], ["academic", "Academic CV"]];
const SEC = { jobs: ["Experience", "Job title", "Employer"], edu: ["Education", "Degree", "College"], proj: ["Projects", "Project", "Role or link"] };
const lines = (s) => (s || "").split("\n").map((x) => x.trim()).filter(Boolean);
const kv = (s) => lines(s).map((l) => { const i = l.indexOf(":"); return i > 0 && i < 30 ? `<p class="k"><b>${esc(l.slice(0, i))}:</b>${esc(l.slice(i + 1))}</p>` : `<p class="k">${esc(l)}</p>`; }).join("");
function html(d, t) {
  const sec = (h, b) => (b ? `<h2>${h}</h2>${b}` : ""), ent = (k) => d[k].filter((x) => x.a || x.b).map((x) => `<div class="e"><table><tr><td><b>${esc(x.a)}</b>${x.b ? `, ${esc(x.b)}` : ""}</td><td class="r">${esc([x.c, x.d].filter(Boolean).join(" · "))}</td></tr></table>${lines(x.p).length ? `<ul>${lines(x.p).map((l) => `<li>${esc(l)}</li>`).join("")}</ul>` : ""}</div>`).join("");
  const con = d.contact.split("|").map((x) => esc(x.trim())), sum = d.summary ? `<p>${esc(d.summary)}</p>` : "", ex = lines(d.extra).map((l) => `<p class="k">${esc(l)}</p>`).join("");
  if (t === "sidebar") return `<table class="sb"><tr><td class="m"><h1>${esc(d.name)}</h1><p class="role">${esc(d.role)}</p>${sec("Profile", sum)}${sec("Experience", ent("jobs"))}${sec("Projects", ent("proj"))}</td><td class="s">${sec("Contact", con.map((x) => `<p class="k">${x}</p>`).join(""))}${sec("Skills", kv(d.skills))}${sec("Education", ent("edu"))}${sec("Also", ex)}</td></tr></table>`;
  const head = `<div class="h"><h1>${esc(d.name)}</h1><p class="role">${esc(d.role)}</p><p class="con">${con.join("  |  ")}</p></div>`, a = { p: sec(t === "academic" ? "Research interests and profile" : "Summary", sum), j: sec("Experience", ent("jobs")), e: sec("Education", ent("edu")), r: sec("Projects", ent("proj")), s: sec("Skills", kv(d.skills)), x: sec("Certificates and awards", ex) };
  return head + (t === "academic" ? a.e + a.p + a.r + a.j + a.x + a.s : a.p + a.j + a.r + a.e + a.s + a.x);
}
const base = "body{font:13px/1.4 Arial,Helvetica,sans-serif;color:#17130F;margin:0}h1{font-size:26px;line-height:1.15;margin:0}h2{font-size:14px;margin:13px 0 5px}p{margin:0 0 4px}.k{margin:0 0 2px}ul{margin:3px 0 7px;padding-left:17px}li{margin:1px 0}table{width:100%;border-collapse:collapse}td{padding:0;vertical-align:top}.r{text-align:right;color:#444;width:36%}.e{margin-bottom:5px}.role{font-size:15px}";
const css = { classic: base + "body{font-family:'Times New Roman',Times,serif;font-size:14px}.h{text-align:center}h2{text-transform:uppercase;border-bottom:1px solid #17130F;letter-spacing:.5px}", modern: base + "h1{color:#A93B00}h2{color:#A93B00;border-bottom:2px solid #A93B00;padding-bottom:2px}.con{color:#444}", sidebar: base + ".m{width:66%;padding-right:20px}.s{width:34%;padding:12px;background:#F5F0E6}.s .r{display:block;width:auto;text-align:left}.s td{display:block}h2{border-bottom:1px solid #A93B00;color:#A93B00}.s h2:first-child{margin-top:0}", academic: base + "body{font-family:'Times New Roman',Times,serif;font-size:14px}h1{font-size:23px}h2{font-variant:normal;border-top:1px solid #17130F;padding-top:5px}" };
const tx = (s) => String(s || "").replace(/\\/g, "\\textbackslash{}").replace(/([&%$#_{}])/g, "\\$1").replace(/\\textbackslash\\\{\\\}/g, "\\textbackslash{}").replace(/~/g, "\\textasciitilde{}").replace(/\^/g, "\\textasciicircum{}");
function tex(d, paper) {
  const ent = (k) => d[k].filter((x) => x.a || x.b).map((x) => `\\textbf{${tx(x.a)}}${x.b ? ", " + tx(x.b) : ""} \\hfill ${tx([x.c, x.d].filter(Boolean).join(", "))}\n` + (lines(x.p).length ? `\\begin{itemize}\n${lines(x.p).map((l) => "  \\item " + tx(l)).join("\n")}\n\\end{itemize}\n` : "\n")).join("\n"), sec = (h, b) => (b.trim() ? `\\section*{${h}}\n${b}\n` : "");
  return `% Compile with pdflatex, or with xelatex if some words are not in Latin letters.\n\\documentclass[11pt,${paper}paper]{article}\n\\usepackage[margin=2cm]{geometry}\n\\usepackage{enumitem,titlesec}\n\\usepackage[hidelinks]{hyperref}\n\\setlist{nosep,leftmargin=1.2em}\n\\titleformat*{\\section}{\\large\\bfseries}\n\\titlespacing*{\\section}{0pt}{10pt}{4pt}\n\\setlength{\\parindent}{0pt}\n\\pagestyle{empty}\n\\begin{document}\n\\begin{center}\n{\\LARGE\\bfseries ${tx(d.name)}}\\\\[2pt]\n${tx(d.role)}\\\\\n${d.contact.split("|").map((x) => tx(x.trim())).join(" \\textbar{} ")}\n\\end{center}\n${sec("Summary", tx(d.summary))}${sec("Experience", ent("jobs"))}${sec("Projects", ent("proj"))}${sec("Education", ent("edu"))}${sec("Skills", lines(d.skills).map(tx).join("\\\\\n"))}${sec("Certificates and awards", lines(d.extra).map(tx).join("\\\\\n"))}\\end{document}\n`;
}
function checks(d, t) {
  const w = [];
  if (!/@/.test(d.contact)) w.push("There is no email address."); if (!/\d{5,}/.test(d.contact.replace(/[\s-]/g, ""))) w.push("There is no phone number.");
  for (const x of d.jobs) { if (x.a && !x.d) w.push(`“${x.a}” has no dates.`); if (x.a && !lines(x.p).length) w.push(`“${x.a}” says nothing about what you did.`); }
  const b = d.jobs.flatMap((x) => lines(x.p)); if (b.length && b.filter((x) => /\d/.test(x)).length < b.length / 3) w.push("Few of your points have a number in them. Say how many, how much or how fast.");
  for (const x of b) if (x.length > 200) w.push(`This point is long: “${x.slice(0, 50)}…”`); if (b.some((x) => /^(responsible for|worked on|helped)/i.test(x))) w.push("Start points with what you did, such as Built or Cut, not “Responsible for”.");
  if (t === "sidebar") w.push("Some screening software reads two columns badly. Classic is safer for online portals."); if (d.summary.length > 450) w.push("The summary is long. Two or three sentences are enough.");
  return w;
}
function resume(root) {
  // typed: this is the person's own, not the untouched example. last: the open resume as this tab last read or wrote it; if the browser now holds another one, a different tab wrote it (clash) and nothing is written over it.
  let id, d, typed, last, base = {}, timer = 0, low, mute = false, clash = "", stuck = false, unsaved = false; const style = () => (css[d.t] ? d.t : "classic"), paper = () => (/^(a4|letter)$/.test(d.paper) ? d.paper : paperHere());
  const take = (s) => { const it = s.list.find((x) => x.id === s.open); id = it?.id || FIRST; d = full(it?.d || {}); typed = !!it; last = it ? body(it.d) : null; base = {}; clash = ""; stuck = unsaved = false; };
  const leaf = el("div.rs-leaf"), stage = el("div.qp-stage", { tabindex: "0", role: "region", "aria-label": "Your resume" }, leaf); let fr = null, frW = 794, frH = 1123; const warn = el("ul.small"), m = meter(), res = el("div.plate.out", { hidden: true }), form = el("div"), about = el("p.small"), bar = el("div.rs-bar", { role: "alert", hidden: true }), others = el("div.note.rs-too", { role: "status", hidden: true }), seen = el("h2", {}, "Your resume");
  // The job advert reads the resume from here and writes only to the skills field, when asked.
  const go2 = (i, a = i.value.length, b = a) => { i.focus({ preventScroll: true }); i.setSelectionRange(a, b); i.scrollIntoView({ block: "center" }); }, sk = () => low.box.querySelector("textarea");
  const ad = advert({ rows: () => (mute ? [] : rowsOf(d)), skills: () => d.skills, set: (v) => low.set("skills", v), example: () => SAMPLES.some((x) => d.name === x.name && d.contact === x.contact), show(w) { const i = sk(), a = i.value.toLowerCase().lastIndexOf(w.toLowerCase()); go2(i, a < 0 ? undefined : a, a < 0 ? undefined : a + w.length); }, study() { if (!d.edu.length) { d.edu.push({ a: "", b: "", c: "", d: "", p: "" }); draw(); save(); } go2([...form.querySelectorAll(".rz-edu")].at(-1).querySelector("input")); } });
  const each = against(ad.box, () => ({ id, d }), (x) => open(x));

  /* Keeping */
  const nameOf = (s = load()) => s.list.find((x) => x.id === id)?.name || MINE;
  /** Is what the browser holds still what this tab knows? */
  function look() {
    if (document.querySelector(".cl-bar")) return; // cleared from another tab: that page says so itself
    const s = load(), it = s.list.find((x) => x.id === id), now = it ? body(it.d) : null; if (now !== null && (now === last || (typed && now === body(d)))) { last = now; clash = ""; } else clash = now === last ? "" : now === null ? "gone" : "new"; face(s);
  }
  function put() {
    clearTimeout(timer); timer = 0; if (!typed) return; unsaved = true; look(); if (clash) return; const s = load(); let it = s.list.find((x) => x.id === id); if (!it) s.list.push((it = { id, name: free(s.list, MINE) }));
    it.d = structuredClone(d); it.at = Date.now(); s.open = id; stuck = !commit(s); if (!stuck) { last = body(d); unsaved = false; } face();
  }
  const late = () => { if (!m.box.hidden && !go.disabled) m.done(); clearTimeout(timer); timer = setTimeout(() => { put(); show(); }, 250); }, save = () => { typed = true; late(); }, flush = () => { if (timer || unsaved) { put(); show(); } return !unsaved; };
  const fromTab = (n) => n.replace(/, other tab( \d+)?$/, "") + ", other tab";
  /** What is typed here and in another tab are both kept: this one goes on as a resume of its own. */
  function both() { const s = load(), it = add(s, free(s.list, fromTab(called || nameOf(s))), d, id), was = s.open; s.open = id === was || !s.list.some((x) => x.id === was) ? it.id : was; if (!commit(s)) return false; id = it.id; last = body(d); clash = ""; unsaved = false; return true; }
  let called = ""; // its name, while it is known
  /** Goes to another resume. The one on the screen is written first; if that fails, nothing moves. */
  function open(to, then) {
    if (!flush() && !(clash && both())) { stuck = true; face(); toast(`This browser could not keep the last changes in ${q(nameOf())}, so it stays open.`); return false; }
    const s = load(); if (!s.list.some((x) => x.id === to)) { face(s); return false; } s.open = to; if (!commit(s)) { toast("This browser could not open that one now. Its storage may be full. Nothing was changed."); return false; } fresh(s); toast(then || `${q(nameOf(s))} is open.`); return true;
  }
  /** Shows what was read, as if the page had just been opened. */
  function fresh(s = load()) { clearTimeout(timer); timer = 0; mute = true; ad.update(); mute = false; take(s); mine0 = into = null; also = {}; mo.reset(); res.hidden = true; if (!m.box.hidden) m.done(); draw(); face(s); }
  function showOther() { const s = load(), had = unsaved || timer ? { d, name: called || MINE } : null; if (clash === "new") s.open = id; fresh(s); if (had) toast("The other one is shown.", { label: "Undo", run() { const s = load(), it = add(s, free(s.list, fromTab(had.name)), had.d, id); s.open = it.id; if (commit(s)) fresh(s); else toast("This browser could not keep it."); } }); }

  /* The papers above the form */
  const theirs = () => full(load().list.find((x) => x.id === id)?.d || d), hint = () => { const h = theirs().role.replace(/\s+/g, " ").trim().slice(0, 70); return h ? free(load().list, h) : ""; };
  async function another(title, go, isNew) {
    if (!flush()) { if (!clash) toast("This browser could not keep the last changes, so there is no room for one more."); return face(); } const turn = id, n = await askName(title, go, isNew ? "" : hint(), load().list); if (n == null) return papers.box.querySelector(isNew ? "[data-f=new]" : "[data-f=copy]")?.focus(); if (turn !== id) return;
    const s = load(), it = add(s, n, isNew ? blank() : typed ? d : s.list.find((x) => x.id === id).d, id); s.open = it.id; papers.shut(); if (!commit(s)) { toast(s.bad ? "The other resumes in this browser could not be read, so nothing was changed." : isNew ? "This browser could not keep a new resume. Its storage may be full." : "This browser could not keep the copy. Its storage may be full."); return papers.box.querySelector("[data-f=copy],[data-f=more]")?.focus(); }
    fresh(s); papers.draw(load(), id, s.list.length > 1 ? "more" : "copy"); toast(`${q(n)} is open.`);
  }
  const papers = shelf({
    open(x) { papers.shut(); if (open(x)) papers.draw(load(), id, "more"); }, copy: () => another("Make a copy", "Make the copy"), fresh: () => another("A new resume", "Start it", true),
    async rename() { const s0 = load(), n = await askName("Rename this resume", "Rename", nameOf(s0), s0.list.filter((x) => x.id !== id)); if (n) { flush(); const s = load(), it = s.list.find((x) => x.id === id); if (it) { it.name = n; s.set = true; if (!commit(s)) toast("This browser could not keep the new name."); } } face(); papers.draw(load(), id, "rename"); },
    remove() {
      const had = !flush() && { ...d }, s = load(), i = s.list.findIndex((x) => x.id === id); if (i < 0) return look(); const it = { ...s.list[i], ...(had && { d: had }) }; s.list.splice(i, 1); s.open = s.list[Math.min(i, s.list.length - 1)].id; papers.shut(); if (!commit(s)) return toast("This browser could not delete it."); fresh(s); papers.draw(load(), id, s.list.length > 1 ? "more" : "copy");
      bin.push([it, i]); lost(); toast.off?.();
    },
  });
  /** What was deleted stays at hand until the page is closed. */
  const bin = [], trash = el("div.rs-bin", { role: "status", hidden: true });
  function lost() {
    trash.hidden = !bin.length; trash.replaceChildren(...bin.map((x) => el("p", {}, el("span", {}, `${q(x[0].name)} is deleted.`), " ", el("button.lnk", { type: "button", "aria-label": `Bring ${x[0].name} back`, onclick() {
      if (!flush()) return toast("This browser could not keep the last changes, so there is no room to bring it back."); const [it, i] = x, s = load(); s.list.splice(i, 0, { ...it, name: free(s.list, it.name) }); s.set = true; s.open = it.id; if (!commit(s)) return toast("This browser could not bring it back. Its storage may be full."); bin.splice(bin.indexOf(x), 1); lost(); fresh(s); papers.draw(load(), id, s.list.length > 1 ? "more" : "copy"); toast(`${q(nameOf())} is back.`);
    } }, "Bring it back"))));
  }
  /** Everything on the page that says which one this is, and if it is kept. */
  function face(s = load()) {
    const many = s.list.length > 1, name = nameOf(s), b = (t, run) => el("button.btn.ghost.small", { type: "button", onclick: run }, t); if (s.list.some((x) => x.id === id)) called = name; papers.draw(s, id); each.draw(); from(s);
    seen.replaceChildren("Your resume", ...(many ? [": ", el("bdi", {}, name)] : [])); about.textContent = typed ? "Kept in this browser only. Save the PDF, or it is gone when the browser is cleared." : "This is a made-up example to edit. It is not kept until you change something.";
    const v = clash === "new" ? [`This resume was changed in another tab.${unsaved ? " What you typed here is not kept yet." : ""}`, b("Show that one", showOther), unsaved && b("Keep both", () => { if (both()) { face(); toast(`This one is now ${q(nameOf())}.`); } else toast("This browser could not keep both. Its storage may be full."); })]
      : clash === "gone" ? ["This resume was deleted in another tab.", b("Keep it", () => { last = null; clash = ""; typed = true; const s = load(); s.list.push({ id, name: free(s.list, called || MINE), at: Date.now(), d: structuredClone(d) }); s.set ||= s.list.length > 1; s.open = id; if (commit(s)) { last = body(d); unsaved = false; } else stuck = true; face(); }), b(s.list.length ? "Show the others" : "Let it go", showOther)]
      : stuck ? ["This browser could not keep your last changes. Its storage may be full or turned off. Make the resume and save it before you close this page.", b("Try again", put)] : null;
    const key = v ? v[0] + v.length : ""; if (bar.dataset.k !== key) { bar.dataset.k = key; bar.hidden = !v; bar.replaceChildren(...(v ? [el("p", {}, v[0]), el("p.acts", {}, v.slice(1))] : [])); }
  }
  /** A new phone number is new on every resume. */
  function too() {
    const ks = ["name", "contact"].filter((k) => base[k]?.trim() && base[k] !== d[k] && d[k].trim()), of = (s) => s.list.filter((x) => x.id !== id && ks.some((k) => full(x.d)[k].trim() === base[k].trim())), n = ks.length && typed ? of(load()).length : 0; others.hidden = !n; if (!n) return others.replaceChildren();
    const two = ks.length > 1; others.replaceChildren(el("p", {}, `The old ${two ? "name and contact are" : ks[0] + " is"} also in ${n === 1 ? "1 other resume" : `${n.toLocaleString()} other resumes`}. Put the new ${two ? "ones" : "one"} there too?`), el("p.acts", {}, el("button.btn.ghost.small", { type: "button", onclick() {
      flush(); const s = load(), done = []; for (const x of of(s)) for (const k of ks) if (full(x.d)[k].trim() === base[k].trim()) { done.push([x.id, k, x.d[k], d[k]]); x.d = { ...x.d, [k]: d[k] }; } if (!commit(s)) return toast("This browser could not change them."); const old = { ...base }; for (const k of ks) base[k] = d[k]; too(); face(); form.querySelector(".flds input").focus();
      toast(`Changed in ${n === 1 ? "1 other resume" : `${n.toLocaleString()} other resumes`}.`, { label: "Undo", run() { const s = load(); for (const [i, k, was, now] of done) { const x = s.list.find((y) => y.id === i); if (x && x.d[k] === now) x.d = { ...x.d, [k]: was }; } if (!commit(s)) return toast("This browser could not change them back."); base = old; too(); face(); } });
    } }, "Change there too"), el("button.lnk", { type: "button", onclick() { for (const k of ks) base[k] = d[k]; too(); form.querySelector(".flds input").focus(); } }, "No, only here")));
  }

  /* My details. What still stands from the made-up example counts as empty, and Undo puts it back. */
  let mine0 = null, also = {}, into = null, fakeOn = false; const hers = (k) => SAMPLES.some((x) => d[k].trim() === x[k]) && (!typed || leftOver(d).contact), row1 = (id, t, of) => ({ id, t, of, get: () => (hers(id) ? "" : d[id]), was: () => d[id] });
  const mo = offer({ lines: () => [row1("name", "Name", (p) => valueOf(p, "name")), row1("role", "Headline", (p) => valueOf(p, "job")), row1("contact", "Contact", (p) => ["email", "phone", "city"].map((k) => valueOf(p, k)).filter(Boolean).join(" | "))],
    put(o, undo) {
      // A made-up name or headline must not stay beside a real contact, where nobody would notice it.
      if (undo) for (const k in also) o[k] ??= d[k] ? d[k] : also[k]; else for (const k of ["name", "role"]) if (o.contact && !(k in o) && hers(k)) { also[k] = d[k]; o[k] = ""; } if (undo) also = {}; else { if (!typed) mine0 = d; into ??= d; }
      if (undo) { if (into !== d) for (const k in o) if (SAMPLES.some((x) => o[k] === x[k])) o[k] = ""; into = null; } // the example was emptied in between, so nothing of it comes back
      Object.assign(d, o); const was = undo && mine0 === d && example(d); if (undo) mine0 = null; typed = true; draw(); put(); if (was) { typed = false; last = null; clash = ""; face(); fakes(); } }, at: (id) => form.querySelectorAll(".flds input")[["name", "role", "contact"].indexOf(id)],
    typed: () => (typed ? [{ k: "name", v: hers("name") ? "" : d.name }, { k: "job", v: hers("role") ? "" : d.role }, ...(leftOver(d).contact ? [] : fromContact(d.contact))] : []) });

  /** With a real name on top, what is still made up below is easy to miss. It comes only with a new form, never while someone types. */
  const fake = el("div.note.rs-fake", { role: "status", hidden: true });
  function fakes(fresh) {
    const l = typed ? leftOver(d).parts.map((x) => x.replace(/^\d+ /, "")) : []; if (fresh) fakeOn = l.length > 0; fake.hidden = !fakeOn || !l.length; const t = l.length ? `The ${inWords(l)} below ${l.length > 1 || /s$/.test(l[0]) ? "are" : "is"} still made up.` : ""; if (fake.dataset.k === t) return; fake.dataset.k = t;
    fake.replaceChildren(...(t ? [el("p", {}, t), el("p.acts", {}, el("button.btn.ghost.small", { type: "button", onclick() { strip(); go2(form.querySelector(".flds input")); } }, "Empty those"))] : []));
  }

  /* The form */
  /** The paper at its real size, made smaller to fit. The frame runs no scripts; allow-same-origin only lets this page ask how high it is. */
  function fit() { const w = stage.clientWidth - 20; if (!fr || w < 20) return; const k = stage.classList.contains("near") ? Math.max(1, w / frW) : Math.min(1, w / frW); leaf.style.width = frW * k + "px"; leaf.style.height = frH * k + "px"; for (const f of leaf.children) f.style.transform = `scale(${k})`; }
  let was = 0; new ResizeObserver(() => { if (Math.abs(stage.clientWidth - was) > 2) { was = stage.clientWidth; fit(); } }).observe(stage);
  function show() { const f = el("iframe", { title: "Resume preview", sandbox: "allow-same-origin", tabindex: "-1" }), [pw, ph] = paper() === "letter" ? [816, 1056] : [794, 1123]; f.style.width = pw + "px"; f.style.height = ph + "px"; f.onload = () => { if (fr !== f) return f.remove(); let h = 0; try { h = f.contentDocument.documentElement.scrollHeight; } catch { /* the paper keeps its usual height */ } frW = pw; frH = Math.max(ph, h); f.style.height = frH + "px"; f.classList.add("on"); for (const x of [...leaf.children]) if (x !== f) x.remove(); fit(); }; f.srcdoc = `<!DOCTYPE html><meta http-equiv="Content-Security-Policy" content="default-src 'none';style-src 'unsafe-inline'"><style>${css[style()]}body{padding:56px!important}</style>${html(d, style())}`; leaf.append(f); fr = f; /* a new frame: a changed one would add a step to the Back button at each word */ const w = checks(d, style()), l = leftOver(d);
    warn.replaceChildren(...[l.parts.length && el("li.rs-ex", {}, el("b", {}, `Still from the example: ${inWords(l.parts)}.`), " ", el("button.btn.ghost.small", { type: "button", onclick: strip }, "Empty those")), ...(w.length || l.parts.length ? w : ["Nothing obvious to fix."]).map((x) => el("li", {}, x))].filter(Boolean)); ad.update(); each.draw(); from(); mo.draw(); fakes();
    const t = !d.name.trim() ? "No name yet" : l.parts.length ? (typed ? "Partly still the example" : "This is the example") : w.length ? `${plural(w.length, "thing")} to look at` : "Ready to make"; if (sum.textContent !== t) sum.textContent = t; }
  /** Puts another text in the open resume, with a way back. */
  function swap(v, say) { flush(); const was = d, own = typed, turn = id, set = (x) => { base = {}; d = x; typed = true; draw(); put(); }; set(v); toast(say, { label: "Undo", run() { if (turn !== id) return; set(was); if (!own) { typed = false; last = null; clash = ""; face(); } } }); }
  function strip() { swap(leftOver(d).rest, "What was from the example is out."); go.focus({ preventScroll: true }); }
  /** On the result, only on this screen: which resume it was made from, who else has that file name, and that it is old by now. */
  const made = el("div.rs-made"); let file = "", used, sig, dl;
  function from(s = load()) {
    if (res.hidden || !used) return; const many = s.list.length > 1, twin = s.list.filter((x) => x.id !== id && fileOf(full(x.d)).toLowerCase() === file.toLowerCase()).map((x) => q(x.name)), old = sig() !== used, key = JSON.stringify([nameOf(s), many, twin, old]); if (made.dataset.k === key && made.firstChild) return; made.dataset.k = key;
    const v = res.querySelector(".verdict"); v.classList.toggle("old", old); v.querySelector("b").textContent = old ? "Made before your last change" : res.says(); dl.textContent = old ? "Download the earlier one" : dl.again || "Download"; dl.classList.toggle("ghost", old); res.classList.toggle("late", old);
    made.replaceChildren(...[many && el("p", {}, "Made from ", el("b", {}, q(nameOf(s))), "."), twin.length && el("p.note", {}, `${inWords(twin)} ${twin.length > 1 ? "give" : "gives"} the same file name. Another headline makes them differ.`), old && el("div.note", {}, el("p", {}, "You changed something since."), el("p.acts", {}, el("button.btn.ghost.small", { type: "button", onclick: () => go.click() }, "Make it again")))].filter(Boolean));
  }
  const now = (o, t, p) => body({ ...o, t, paper: p }); sig = () => now(d, style(), paper());
  function draw() {
    const top = fields([{ id: "name", label: "Name", type: "text", def: d.name }, { id: "role", label: "Headline", type: "text", def: d.role }, { id: "contact", label: "Contact", hint: "Separate with |", type: "text", def: d.contact }, { id: "summary", label: "Summary", type: "area", rows: 3, def: d.summary }], (v) => { Object.assign(d, v); save(); });
    base = { name: base.name ?? (typed ? d.name : ""), contact: base.contact ?? (typed ? d.contact : "") }; const mine = d; top.box.addEventListener("change", () => { if (mine === d) too(); }); top.box.append(others); too();
    low = fields([{ id: "skills", label: "Skills, one group on each line", type: "area", rows: 4, def: d.skills }, { id: "extra", label: "Certificates and awards, one on each line", type: "area", rows: 3, def: d.extra }], (v) => { Object.assign(d, v); save(); });
    const again = () => { draw(); save(); };
    form.replaceChildren(mo.box, fake, top.box, mo.after, ...Object.entries(SEC).flatMap(([k, [h, a, b]]) => [el("h3", { style: { marginTop: "18px" } }, h), ...d[k].map((x, i) => { const f = fields([{ id: "a", label: a, type: "text", def: x.a }, { id: "b", label: b, type: "text", def: x.b }, { id: "c", label: "Place", type: "text", def: x.c }, { id: "d", label: "Dates", type: "text", def: x.d }, { id: "p", label: "Points, one on each line", type: "area", rows: 3, def: x.p }], (v) => { Object.assign(x, v); save(); }); const mv = (n) => { d[k].splice(i + n, 0, d[k].splice(i, 1)[0]); again(); }; return el("div.rz.rz-" + k, {}, el("div.tools", {}, el("b", {}, `${i + 1}`), el("span", {}, el("button.ib", { type: "button", "aria-label": `Move ${h} ${i + 1} up`, disabled: !i, onclick: () => mv(-1) }, "↑"), " ", el("button.ib", { type: "button", "aria-label": `Move ${h} ${i + 1} down`, disabled: i === d[k].length - 1, onclick: () => mv(1) }, "↓"), " ", el("button.ib", { type: "button", "aria-label": `Remove ${h} ${i + 1}`, onclick: () => { d[k].splice(i, 1); again(); } }, "×"))), f.box); }), el("p.acts", {}, el("button.btn.ghost.small", { type: "button", onclick: () => { d[k].push({ a: "", b: "", c: "", d: "", p: "" }); again(); } }, `Add to ${h.toLowerCase()}`))]), low.box);
    form.querySelectorAll(".flds input,.flds textarea").forEach((i) => (i.dir = "auto")); tabs(); fakes(true); show();
  }
  const dress = (k, v) => { d[k] = v; tabs(); if (typed) save(); else show(); }; // a template chosen for the example is not yet a resume of one's own
  const tb = el("div.tools", { role: "group", "aria-label": "Template" }), sheet = fields([{ id: "paper", label: "Paper", type: "select", options: [["a4", "A4"], ["letter", "US Letter"]] }], (v) => dress("paper", v.paper)), tabs = () => { tb.replaceChildren(...T.map(([v, l]) => el("button.btn.ghost.small", { type: "button", "aria-pressed": String(v === style()), onclick: (e) => { const at = [...tb.children].indexOf(e.currentTarget); dress("t", v); tb.children[at].focus(); } }, l))); sheet.box.querySelector("select").value = paper(); };
  let agreed = ""; const go = el("button.btn.main", { type: "button", onclick: async () => { const l = leftOver(d); if (l.parts.length && l.parts.join() !== agreed) { const a = await dialog("Some of this is still the example", el("div", {}, el("p", {}, `Still from the example: ${inWords(l.parts)}.`), l.contact && el("p", {}, "The contact is made up too. An employer could not reach you.")), [{ label: "Empty those", value: () => 1 }, { label: "Make it anyway", ghost: true, value: () => 2 }]); if (a === 1) { strip(); if (l.contact) go2(form.querySelectorAll(".flds input")[2]); return; } if (a !== 2) return go.focus(); agreed = l.parts.join(); }
    go.disabled = true; const turn = id, c = structuredClone(d), t = style(), pp = paper(); try { if (!c.name.trim()) { go2(form.querySelector(".flds input")); throw new UserError("Enter your name."); } m.set(0.3, "Making the PDF…"); const { htmlToPdf, SIZES } = await import("./html2pdf.js"), n = fileOf(c), draft = await htmlToPdf(html(c, t), { size: SIZES[pp], margin: 42, title: c.name + ", resume", css: css[t] }); const doc = await openLib(draft), pages = doc.getPageCount(), info = doc.getInfoDict(), { PDFName } = await L.lib(); for (const k of ["Producer", "Creator"]) info.delete(PDFName.of(k)); const pdf = await doc.save({ addDefaultPage: false }); // an employer reads this file: it says nothing about where it was made
    if (turn === id) { m.done(); file = n; used = now(c, t, pp); made.replaceChildren(); results(res, [out(n + ".pdf", pdf)], { done: true, note: pages > 2 ? `This is ${pages} pages. Most employers want one or two.` : "", html: made }); dl = [...res.querySelectorAll(".acts .btn")].find((b) => /^Download/.test(b.textContent)); from(); const acts = dl.closest(".acts"); acts.append(el("a.btn.ghost", { href: "#letter" }, "Write a letter for it")); acts.after(el("p.small.rs-tex", {}, el("button.lnk", { type: "button", onclick: () => { const o = out(n + ".tex", tex(c, pp)); download(o.blob, o.name); } }, "Also get the LaTeX source"))); } } catch (e) { if (turn === id) m.fail(e); } go.disabled = false; } }, "Make the PDF"), sum = el("p.qp-sum", { role: "status" }), see = el("button.btn.ghost.small.qp-see", { type: "button", onclick: () => side.scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" }) }, "See the resume"), near = el("button.btn.ghost.small.rs-near", { type: "button", onclick() { const v = stage.classList.toggle("near"); near.textContent = v ? "Whole page" : "Look closer"; fit(); if (v) stage.scrollLeft = 46; } }, "Look closer");
  const side = el("section.step.qp-side", {}, el("div.qp-bar.rs-seen", {}, seen, near), stage);
  async function clear() { const turn = id, name = typed ? q(nameOf()) : "the form"; if ((await dialog(`Empty ${name}?`, el("p", {}, `This takes everything out of ${name}.${load().list.length > 1 ? " Your other resumes stay as they are." : ""}`), [{ label: "Empty it", value: () => true }, { label: "Cancel", ghost: true, value: () => null }])) && turn === id) swap(blank(), "The form is empty."); }
  /** The example never takes the place of the person's own: it opens as one more. */
  function sampleOne() {
    if (!typed) { d = full({}); base = {}; draw(); return toast("The example is here as it was."); } if (!flush()) return face(); const s = load(), was = nameOf(s), there = s.list.find((x) => example(x.d)); papers.shut();
    if (there?.id === id) return toast("This is the example."); const it = there || add(s, free(s.list, "Example"), full({}), id); s.open = it.id; if (!commit(s)) return toast("This browser could not keep one more resume. Its storage may be full."); fresh(s); toast(`${q(it.name)} is open. ${q(was)} stays as it was.`);
  }
  root.append(el("div.plate.work.rs-work", {}, bar, papers.box, trash, el("div.qp-two", {}, el("div.qp-form", {}, el("section.step", {}, el("h2", {}, "1. Template"), tb, sheet.box), el("section.step", {}, el("h2", {}, "2. Your details"), about, el("p.acts", {}, el("button.lnk", { type: "button", onclick: clear }, "Empty the form"), el("button.lnk", { type: "button", onclick: sampleOne }, "Load the example")), form), el("section.step", {}, el("h2", {}, "3. Compare with a job advert"), ad.box, each.box), el("section.step", {}, el("h2", {}, "4. Check"), warn, el("p.acts", {}, el("a.btn.ghost.small", { href: "#letter" }, "Write a letter for it")))), side), el("section.step.run", {}, el("div.qp-row", {}, sum, see), el("p.acts", {}, go), m.box)), res);
  const s = load(); if (s.set && s.stale) commit(s); take(s); draw(); face(s);
  addEventListener("storage", (e) => { if (e.key === null || /^pb-cvs?$/.test(e.key)) look(); }); document.addEventListener("visibilitychange", () => { if (!document.hidden) look(); }); addEventListener("pageshow", (e) => { if (e.persisted) look(); });
  addEventListener("beforeunload", (e) => { flush(); if (stuck && unsaved) e.preventDefault(); });
  return { look,
    /** toLetter: the letter reads the open one, so the one on this screen has to be it. */
    keep(toLetter) { const ok = flush(); if (toLetter) { const s = load(); if (ok && !clash && typed && s.open !== id && s.list.some((x) => x.id === id)) { s.open = id; commit(s); } } else if (clash && unsaved) { both(); face(); } } };
}
/** Two views on one page. The resume is not opened for #letter alone, so the letter never writes to it. */
async function mount(root) {
  const a = (h, t) => el("a", { href: h }, t), nav = el("nav.cl-tabs", { "aria-label": "Resume or letter" }, a("#resume", "Resume"), a("#letter", "Cover letter")), cv = el("div", { hidden: true }), lt = el("div", { hidden: true }), uses = el("p.rs-uses", { hidden: true }), h1 = document.querySelector("h1"), sub = h1?.parentElement.querySelector("p"), how = [...document.querySelectorAll("h2")].find((x) => x.textContent === "How to use it")?.parentElement.querySelector("ol"), old = how && [...how.children], title = document.title, was = [h1?.textContent, sub?.textContent]; let mine, letter, now;
  async function show(first) {
    const h = location.hash, L = h === "#letter"; if (!first && (L === now || !/^(|#letter|#resume)$/.test(h))) return; now = L; mine?.keep(L); letter?.keep(); letter = null; const all = L ? load() : { list: [] }; uses.hidden = all.list.length < 2; if (!uses.hidden) uses.replaceChildren("Uses: ", el("bdi", {}, all.list.find((x) => x.id === all.open).name), " ", el("a", { href: "#resume" }, "Choose another"));
    [...nav.children].forEach((x, i) => (!!i === L ? x.setAttribute("aria-current", "page") : x.removeAttribute("aria-current"))); if (h1) h1.textContent = L ? "Cover letter from resume" : was[0]; if (sub) sub.textContent = L ? "One page for each company, in your own words." : was[1]; document.title = L ? "Cover letter from resume - PDFBachat" : title;
    how?.replaceChildren(...(L ? ["Type the job, the company and why you want it.", "Tick up to three points from your resume.", "Finish the words, then make the letter."].map((x) => el("li", {}, x)) : old));
    cv.hidden = L; lt.hidden = !L; lt.replaceChildren(); busy(false); if (L) { const m = await import("./cover-letter.js"); if (now) letter = m.default(lt); } else { busy(true); if (mine) mine.look(); else mine = resume(cv); }
    if (!first) { nav.scrollIntoView({ block: "start" }); nav.children[+L].focus({ preventScroll: true }); }
  }
  root.append(nav, cv, uses, lt); addEventListener("hashchange", () => show()); addEventListener("pagehide", () => { mine?.keep(); letter?.keep(); }); await show(true);
}
export default { "resume-builder": { mount } };
