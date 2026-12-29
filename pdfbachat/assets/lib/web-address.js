// Reads a web address as a browser would, without opening or looking up anything: the site it leads to, and what is odd about the address itself. Used by link-list.js. No page parts here.

const set = (s) => new Set(s.split(" "));
/** Endings of two parts, by country: under these the name of a site is one part longer. */
const TWO = Object.fromEntries(`uk ac co gov ltd me mod net nhs org plc police sch|au asn com edu gov id net org|nz ac co cri geek gen govt health iwi kiwi maori mil net org parliament school|za ac co edu gov law mil net nom org school web|in ac co edu firm gen gov ind mil net nic org res|jp ac ad co ed go gr lg ne or|kr ac co es go hs kg mil ms ne or pe re sc|cn ac com edu gov mil net org|hk com edu gov idv net org|tw club com ebiz edu game gov idv mil net org|sg com edu gov net org per|my com edu gov mil name net org|th ac co go in mi net or|id ac biz co desa go mil my net or ponpes sch web|ph com edu gov i mil net ngo org|vn ac biz com edu gov health info int name net org pro|pk com edu fam gob gok gon gop gos gov net org web|bd ac com edu gov info mil net org|lk ac com edu gov int net org sch web|np com edu gov mil net org|mm com edu gov net org|kh com edu gov mil net org per|tr av bbs bel biz com dr edu gen gov info k12 mil name net org pol tel tv web|il ac co gov idf k12 muni net org|eg com edu eun gov mil name net org sci|sa com edu gov med net org pub sch|ae ac co gov mil net org sch|qa com edu gov mil name net org sch|kw com edu emb gov ind net org|om co com edu gov med museum net org pro|bh com edu gov net org|jo com edu gov mil name net org sch|lb com edu gov net org|ng com edu gov i mil mobi name net org sch|ke ac co go info me mobi ne or sc|gh com edu gov mil org|tz ac co go hotel info me mil mobi ne or sc tv|ug ac co com go ne or org sc|zm ac biz co com edu gov info mil net org sch|zw ac co gov mil org|bw ac co gov net org|na co com org|et biz com edu gov info name net org|ma ac co gov net org press|tn com ens fin gov ind info intl mincom nat net org perso tourism|ar com edu gob gov int mil net org tur|br adm adv agr app art blog com coop dev eco edu emp eng etc fm gov imb ind inf jus leg med mil mus net nom not odo org pro psc psi rec srv tur tv vet vlog wiki|mx com edu gob net org|co com edu gov mil net nom org|pe com edu gob mil net nom org|ve co com edu gob info mil net org web|uy com edu gub mil net org|py com coop edu gov mil net org|bo com edu gob gov int mil net org tv web|ec com edu fin gob gov info k12 med mil net org pro|gt com edu gob ind mil net org|cr ac co ed fi go or sa|pa com edu gob net org|do art com edu gob gov mil net org sld web|sv com edu gob org red|hn com edu gob mil net org|ni ac co com edu gob net nom org|cu com edu gob gov inf net org|pr com edu gov net org|jm com edu gov mil net org|tt ac co com edu gov info net org|ua com edu gov in kiev kyiv lviv net odessa org|ru ac com edu gov int mil msk net org pp spb|kz com edu gov mil net org|pl com edu gmina gov info mil net org|hu co info org|at ac co gv or|fr asso com gouv nom prd tm|es com edu gob nom org|pt com edu gov int nome org publ|it edu gov|gr com edu gov net org|cy ac biz com gov ltd net org press pro|mt com edu net org|ro arts com firm info nom nt org rec store www|rs ac co edu gov in org|bg a b c|al com edu gov mil net org|mk com edu gov net org|by com gov mil of|ge com edu gov mil net org|az com edu gov info int mil name net org pp|uz co com net org|ir ac co gov id net org sch|iq com edu gov mil net org|af com edu gov net org|fj ac biz com gov info mil name net org pro|pg ac com gov mil net org|mu ac co com gov net or org|mv biz com coop edu gov info mil name net org pro|bn com edu gov net org|mo com edu gov net org|bz com edu gov net org|im ac co com ltd net org|je co net org|gg co net org`.split("|").map((x) => { const [c, ...l] = x.split(" "); return [c, new Set(l)]; }));
/** Second parts that often belong to the ending. Where the country list does not name them, the whole address is shown. */
const MAYBE = set("ac co com edu gob gouv gov go gub info law ltd me mil name ne net nom or org plc pro sch school web tokyo osaka kyoto hokkaido aichi akita aomori chiba ehime fukui fukuoka fukushima gifu gunma hiroshima hyogo ibaraki ishikawa iwate kagawa kagoshima kanagawa kochi kumamoto mie miyagi miyazaki nagano nagasaki nara niigata oita okayama okinawa saga saitama shiga shimane shizuoka tochigi tokushima tottori toyama wakayama yamagata yamaguchi yamanashi");
/** Places where anyone can make a name of their own. The name in front is then part of the site. */
const HOSTS = set("github.io gitlab.io blogspot.com web.app firebaseapp.com pages.dev workers.dev r2.dev vercel.app netlify.app herokuapp.com onrender.com fly.dev azurewebsites.net azureedge.net cloudapp.net windows.net cloudfront.net amazonaws.com awsapprunner.com appspot.com run.app translate.goog wixsite.com wixstudio.io weebly.com wordpress.com tumblr.com myshopify.com webflow.io framer.website framer.app square.site godaddysites.com glitch.me repl.co replit.app surge.sh ngrok.io ngrok.app ngrok-free.app ngrok-free.dev trycloudflare.com duckdns.org ddns.net hopto.org sharepoint.com notion.site carrd.co strikingly.com jimdosite.com typeform.com zendesk.com eu.org uk.com us.com co.com eu.com de.com br.com cn.com ru.com za.com gb.net uk.net in.net");
const SHORT = set("bit.ly bitly.com t.co tinyurl.com goo.gl ow.ly is.gd v.gd buff.ly lnkd.in cutt.ly rebrand.ly rb.gy t.ly shorturl.at tiny.cc tiny.one bl.ink s.id shorte.st adf.ly soo.gd qrco.de qr.ae amzn.to youtu.be fb.me wa.me g.co goo.su clck.ru vk.cc u.to surl.li urlz.fr l.ead.me lc.chat dub.sh short.io kutt.it n9.cl acortar.link b.link x.gd reurl.cc han.gl me2.do dwz.cn t.cn url.cn suo.im hyperurl.co trib.al dlvr.it ift.tt spr.ly tr.ee tny.im bit.do mcaf.ee snip.ly urlr.me zpr.io tinyurl.es chilp.it");
/** Endings that make a word without www. or https:// a web address. A word that starts with www. always is one. "report.docx" and "Node.js" are none. */
const GEN = set("com org net edu gov mil int info biz name pro mobi asia coop museum aero jobs travel tel post cat app dev web page site website online store shop blog tech space cloud digital agency email live life news media world today group company business finance bank insurance money credit loan pay center centre club team work works zone wiki xyz top icu vip win bid download link click help support services solutions systems network global city health care law legal tax fund capital school university academy education london paris berlin tokyo africa amsterdam art design photo photos video music games game fun run one plus social chat host hosting press review reviews studio style fashion food restaurant hotel tours cafe bar farm garden house homes property estate gmbh ltd llc inc foundation charity church events tickets");
const CC = set("ac ad ae af ag ai al am ao ar as at au aw ax az ba bb bd be bf bg bh bi bj bm bn bo br bs bt bw by bz ca cc cd cf cg ch ci ck cl cm cn co cr cu cv cw cx cy cz de dj dk dm do dz ec ee eg er es et eu fi fj fk fm fo fr ga gb gd ge gf gg gh gi gl gm gn gp gq gr gs gt gu gw gy hk hm hn hr ht hu id ie il im in io iq ir is it je jm jo jp ke kg kh ki km kn kp kr kw ky kz la lb lc li lk lr ls lt lu lv ly ma mc me mg mh mk ml mm mn mo mp mq mr ms mt mu mv mw mx my mz na nc ne nf ng ni nl no np nr nu nz om pa pe pf pg ph pk pl pm pn pr pt pw qa re ro ru rw sa sb sc sd se sg si sk sl sm sn sr ss st su sv sx sy sz tc td tf tg th tj tk tl tm tn to tr tt tv tw tz ua ug uk us uy uz va vc ve vg vi vn vu wf ws ye yt za zm zw");
const OWN = set("рф рус укр бел срб мкд бг қаз мон москва сайт онлайн орг ком ελ ευ հայ გე ישראל السعودية امارات مصر المغرب الجزائر الاردن قطر عمان سوريا فلسطين تونس العراق ایران پاکستان بھارت भारत ভারত বাংলা ਭਾਰਤ ભારત இந்தியா இலங்கை சிங்கப்பூர் భారత్ ಭಾರತ ഭാരതം ලංකා ไทย 中国 中國 香港 台灣 台湾 新加坡 澳門 公司 网络 網路 在线 商城 한국");
const known = (t) => GEN.has(t) || CC.has(t) || OWN.has(t), NOTSITE = /^(?:asp|vb|ado|c#)\.net$/i;

/** The part after xn-- in its real letters (RFC 3492). Null when it is not valid. */
export function unpuny(s) {
  const cut = s.lastIndexOf("-"), res = cut > 0 ? [...s.slice(0, cut)] : []; let n = 128, i = 0, bias = 72;
  for (let p = cut > 0 ? cut + 1 : 0; p < s.length; ) {
    const was = i; let w = 1;
    for (let k = 36; ; k += 36) { const c = s.charCodeAt(p++) | 32, d = c >= 97 && c <= 122 ? c - 97 : c >= 48 && c <= 57 ? c - 22 : 99; if (d > 35 || i > 1e9) return null; i += d * w; const t = Math.min(26, Math.max(1, k - bias)); if (d < t) break; w *= 36 - t; }
    const len = res.length + 1; let delta = Math.floor(was ? (i - was) / 2 : i / 700), k = 0; delta += Math.floor(delta / len); while (delta > 455) { delta = Math.floor(delta / 35); k += 36; } bias = k + Math.floor((36 * delta) / (delta + 38));
    n += Math.floor(i / len); i %= len; if (n > 0x10ffff) return null; res.splice(i++, 0, String.fromCodePoint(n));
  }
  return res.join("");
}

const SCRIPTS = ["Latin", "Cyrillic", "Greek", "Armenian", "Georgian", "Hebrew", "Arabic", "Devanagari", "Bengali", "Gurmukhi", "Gujarati", "Oriya", "Tamil", "Telugu", "Kannada", "Malayalam", "Sinhala", "Thai", "Lao", "Tibetan", "Myanmar", "Khmer", "Ethiopic", "Cherokee"].map((n) => [n, new RegExp(`\\p{Script=${n}}`, "u")]).concat([["East Asian", /[\p{Script=Han}\p{Script=Hiragana}\p{Script=Katakana}\p{Script=Hangul}\p{Script=Bopomofo}]/u]]);
const alphabet = (c) => (/\p{L}/u.test(c) ? SCRIPTS.find(([, r]) => r.test(c))?.[0] || "another" : "");
const TWINS = /^[аеорсухіјѕԁӏһԛԝүкмтвнαορυνικτμ\d-]+$/u; // letters that have a twin in the Latin alphabet
/** Letters that look like others: [{c, of: "Cyrillic"}]. A name wholly in one alphabet is normal. labels: a host in its real letters. */
export function odd(labels) {
  const res = new Map();
  labels.forEach((l, i) => {
    const of = [...l].map((c) => [c, alphabet(c)]).filter((x) => x[1]), kinds = new Set(of.map((x) => x[1])); if (kinds.has("Latin") && kinds.has("East Asian") && kinds.size === 2) return;
    // All letters have a Latin twin and the ending is Latin: made to look like a Latin name
    if (kinds.size < 2 && !(/^(Cyrillic|Greek)$/.test([...kinds][0]) && TWINS.test(l) && i < labels.length - 1 && /^[a-z]+$/.test(labels.at(-1)))) return;
    const count = (k) => of.filter((x) => x[1] === k).length, main = kinds.has("Latin") ? "Latin" : [...kinds].sort((a, b) => count(b) - count(a))[0];
    for (const [c, k] of of) if (kinds.size < 2 || k !== main) res.set(c, { c, of: k });
  });
  return [...res.values()];
}

/** Host as the browser has it -> {host, labels in real letters, at: where the site begins, site: its plain form, sure}. The site is the part that counts: "example.co.uk" of "login.example.co.uk". */
export function siteOf(host) {
  host = host.replace(/\.$/, "").toLowerCase(); if (/^\[|^[\d.]+$/.test(host)) return { host, labels: [host], at: 0, site: host, sure: true, num: true };
  const l = host.split("."), n = l.length, tld = l[n - 1], two = l[n - 2]; let take = 2, sure = true;
  if (n > 2) { const c = TWO[tld]; if (c?.has(two)) take = 3; else if (tld.length === 2 && (MAYBE.has(two) || two.length < 3) && !SHORT.has(l.slice(-2).join("."))) { take = n; sure = n < 3; } }
  if (HOSTS.has(l.slice(-2).join("."))) take = /^(amazonaws|windows|sharepoint)\./.test(l.slice(-2).join(".")) ? n : 3;
  const at = Math.max(0, n - take); return { host, labels: l.map((x) => (x.startsWith("xn--") ? unpuny(x.slice(4)) ?? x : x)), at, site: l.slice(at).join("."), sure };
}
/** Is one of the two the site of the other? */
export const same = (a, b) => a.site === b.site || a.host.endsWith("." + b.host) || b.host.endsWith("." + a.host);

const CALLS = /^(tel|sms|smsto|callto|facetime|facetime-audio|sip|sips|xmpp)$/, FILES = /^(file|data|blob|smb|afp|nfs)$/, DOMAIN = /^(?:[\p{L}\p{N}](?:[\p{L}\p{M}\p{N}-]{0,62})\.)+[\p{L}][\p{L}\p{M}\p{N}-]{1,23}(?=[:/?#]|$)/u;
/** Text of a link -> {raw, kind: "web" | "mail" | "tel" | "file" | "app" | "script" | "part", ...}. base: the address the file gives for short ones. */
export function readAddress(raw, base) {
  const s = raw.replace(/[\u0000-\u0020\u007f]+$|^[\u0000-\u0020\u007f]+/g, ""), sch = (/^([a-z][a-z\d+.-]*):/i.exec(s)?.[1] || "").toLowerCase(), scheme = sch.includes(".") || (sch && /^[^:]+:\d+(\/|$)/.test(s) && !CALLS.test(sch)) ? "" : sch, r = { raw, kind: "part" };
  if (/^(https?|ftp)$/.test(scheme)) return web(s, r);
  if (scheme === "mailto") { const [to, q = ""] = s.slice(7).split(/\?(.*)/s), dec = (x) => { try { return decodeURIComponent(x); } catch { return x; } }, P = new URLSearchParams(q), all = [to, ...P.getAll("to")].filter(Boolean).map(dec); return { ...r, kind: "mail", to: all.join(", "), also: [...new Set([...P.keys()].map((k) => k.toLowerCase()))].filter((k) => /^(cc|bcc|subject|body|attach(ment)?)$/.test(k)) }; }
  if (CALLS.test(scheme)) return { ...r, kind: "tel", scheme, to: decodeURIComponent(s.slice(scheme.length + 1).replace(/%(?![\da-f]{2})/gi, "%25").replace(/%[89a-f][\da-f]/gi, "")).replace(/^\/\//, "") };
  if (/^(javascript|vbscript)$/.test(scheme)) return { ...r, kind: "script" };
  if (FILES.test(scheme) || /^\\\\/.test(s) || /^[a-z]:\\/i.test(s)) return { ...r, kind: "file" };
  if (scheme) return { ...r, kind: "app", scheme };
  if (base) try { const u = new URL(s, base); if (/^https?:$/.test(u.protocol)) return { ...web(u.href, r), base }; } catch { /* shown as it is */ }
  if (/^[^\s@/?#]+@[^\s@/?#]+\.[^\s@/?#]+$/.test(s)) return { ...r, kind: "mail", to: s, also: [] };
  return DOMAIN.test(s) && (/^www\d?\.[^.]+\.[^.]/i.test(s) || known(DOMAIN.exec(s)[0].split(".").at(-1).toLowerCase())) ? { ...web("http://" + s, r), bare: true } : r;
}
function web(s, r) {
  let u; try { u = new URL(s); } catch { return r; } if (!u.hostname) return r;
  let user = u.username; try { user = decodeURIComponent(user); } catch { /* as it is */ }
  const w = siteOf(u.hostname);
  return { ...r, kind: "web", href: u.href, ...w, port: u.port, plain: u.protocol !== "https:", user, short: SHORT.has(w.host.replace(/^www\./, "")), odd: w.num ? [] : odd(w.labels), foreign: /(^|\.)xn--/.test(w.host) };
}

/** Web addresses that stand in a text: [{text, a: readAddress()}]. With mail, also the sites of email addresses: {mail}. */
export function written(s, mail) {
  s = s.slice(0, 4000); const res = [], put = (m, t) => { const a = readAddress(t); if (a.kind === "web") res.push({ text: t, at: m.index, a }); }, trim = (t) => { t = t.replace(/[.,;:!?'’”"»…।。，、]+$/, ""); for (const [a, b] of ["()", "[]", "{}"]) while (t.endsWith(b) && t.split(a).length < t.split(b).length) t = t.slice(0, -1).replace(/[.,;:!?]+$/, ""); return t; };
  let rest = s.replace(/https?:\/\/[^\s<>"“”«»]+/giu, (t, i) => { put({ index: i }, trim(t)); return " ".repeat(t.length); });
  rest = rest.replace(/[^\s<>()[\],;:"]{1,64}@([\p{L}\p{N}-]+(?:\.[\p{L}\p{M}\p{N}-]+)+)/gu, (t, h, i) => { if (mail) { const a = readAddress(h.replace(/\.$/, "")); if (a.kind === "web") res.push({ text: t, at: i, a, mail: t.toLowerCase() }); } return " ".repeat(t.length); });
  for (const m of rest.matchAll(/(?<![\p{L}\p{N}@._/\\-])(?:[\p{L}\p{N}][\p{L}\p{M}\p{N}-]{0,62}\.)+(\p{L}[\p{L}\p{M}\p{N}-]{1,23})(?![\p{L}\p{N}@-])(?::\d{2,5}(?!\d))?(?:[/?#][^\s<>"“”]*)?/gu)) {
    const t = trim(m[0]), h = m[0].split(/[:/?#]/)[0], tld = m[1], low = tld.toLowerCase(), www = /^www\d?\./i.test(h); if ((!known(low) && !/^www\d?\.[^.]+\.[^.]/i.test(h)) || NOTSITE.test(h) || (!www && tld !== low && h !== h.toUpperCase())) continue;
    if (!www && (h.split(".").at(-2).length < 2 && !SHORT.has(h.toLowerCase()) || !/\p{L}/u.test(h.slice(0, -tld.length)) && low !== "com")) continue; put(m, t);
  }
  return res.sort((a, b) => a.at - b.at);
}
/** Do the words name another site than the one the link goes to? Then the written place, else null. */
export function mismatch(words, a) {
  if (a.kind !== "web") return null; const l = written(words, true); if (!l.length || l.some((w) => same(w.a, a))) return null;
  // An address broken over two or more lines is still the same one.
  const bits = words.split(/\s+/); for (let i = 0; i < Math.min(bits.length - 1, 40); i++) for (let n = 2; n < 5; n++) if (written(bits.slice(i, i + n).join(""), true).some((w) => same(w.a, a))) return null;
  // Cut short with dots: "example.co…"
  return l.find((w) => !(/^\s*(…|\.\.)/.test(words.slice(w.at + w.text.length)) && a.host.replace(/^www\./, "").startsWith(w.a.host.replace(/^www\./, "")))) || null;
}
/** Long numbers in a text, digits only. */
export const numbers = (s) => (s.normalize("NFKC").match(/\+?\d[\d\s().\-\u2010-\u2015\u00a0]{5,}\d/g) || []).map((x) => x.replace(/\D/g, "")).filter((x) => x.length > 6);
/** An address that nothing can turn into a link: example[.]com. */
export const tame = (s) => s.replace(/:\/\//g, "[:]//").replace(/@/g, "[@]").replace(/\.(?=[^\s.])/g, "[.]");
/** Signs that cannot be seen, or that turn the direction of the text, as %-codes. Without this an address could show another order than it has. */
export const visible = (s) => s.replace(/[\u0000-\u0020\u007f-\u00a0\u00ad\u034f\u061c\u115f\u1160\u17b4\u17b5\u180b-\u180f\u2000-\u200f\u2028-\u202f\u205f-\u206f\u3000\ufeff\ufff0-\uffff]/g, (c) => (c === " " ? c : [...new TextEncoder().encode(c)].map((b) => "%" + b.toString(16).toUpperCase().padStart(2, "0")).join("")));
