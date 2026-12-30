// Currencies for the receipt book, the dues book and the expense claim: names, signs, how an amount is typed, shown and said in words.
// Amounts are whole numbers of the smallest part: cents, fils (a thousandth), or whole yen. Rupees keep their own rules in dues.js and claim.js. Nothing is ever converted.
import { inIndia } from "./langs.js";

/* code, name of one, of many, its part, of many parts, sign, digits after the point, countries, last part of the time zones, how it is written at home */
const LIST = `INR|Indian rupee|Indian rupees|paisa|paise|₹|2|IN|Kolkata Calcutta|en-IN
AED|UAE dirham|UAE dirhams|fils|fils|AED|2|AE|Dubai|en-AE
ARS|Argentine peso|Argentine pesos|centavo|centavos|$|2|AR|Buenos_Aires Cordoba Mendoza Salta Tucuman Ushuaia|es-AR
AUD|Australian dollar|Australian dollars|cent|cents|$|2|AU|Sydney Melbourne Brisbane Perth Adelaide Hobart Darwin Canberra|en-AU
BDT|Bangladeshi taka|Bangladeshi taka|poisha|poisha|Tk|2|BD|Dhaka|en-US
BHD|Bahraini dinar|Bahraini dinars|fils|fils|BD|3|BH|Bahrain|en-US
BRL|Brazilian real|Brazilian reais|centavo|centavos|R$|2|BR|Sao_Paulo Bahia Fortaleza Recife Manaus Belem Cuiaba Maceio Campo_Grande Porto_Velho|pt-BR
CAD|Canadian dollar|Canadian dollars|cent|cents|$|2|CA|Toronto Vancouver Winnipeg Edmonton Halifax Regina St_Johns Montreal Moncton Whitehorse|en-CA
CHF|Swiss franc|Swiss francs|rappen|rappen|CHF|2|CH LI|Zurich Vaduz|de-CH
CLP|Chilean peso|Chilean pesos|||$|0|CL|Santiago Punta_Arenas|es-CL
CNY|Chinese yuan|Chinese yuan|fen|fen|¥|2|CN|Shanghai Urumqi|zh-CN
COP|Colombian peso|Colombian pesos|centavo|centavos|$|2|CO|Bogota|es-CO
CZK|Czech koruna|Czech koruna|haler|haler|Kč|2|CZ|Prague|cs-CZ
DKK|Danish krone|Danish kroner|øre|øre|kr.|2|DK GL FO|Copenhagen Nuuk Faroe|da-DK
DZD|Algerian dinar|Algerian dinars|centime|centimes|DA|2|DZ|Algiers|fr-DZ
EGP|Egyptian pound|Egyptian pounds|piastre|piastres|E£|2|EG|Cairo|en-US
ETB|Ethiopian birr|Ethiopian birr|santim|santim|Br|2|ET|Addis_Ababa|en-US
EUR|euro|euros|cent|cents|€|2|AT BE BG HR CY EE FI FR DE GR IE IT LV LT LU MT NL PT SK SI ES MC SM VA AD ME XK|Berlin Paris Madrid Rome Amsterdam Brussels Vienna Lisbon Dublin Helsinki Athens Luxembourg Malta Nicosia Bratislava Ljubljana Tallinn Riga Vilnius Zagreb Sofia Monaco Andorra San_Marino Vatican Podgorica Canary Ceuta Madeira Azores Mariehamn|de-DE
GBP|British pound|British pounds|penny|pence|£|2|GB GG JE IM|London Belfast Jersey Guernsey Isle_of_Man|en-GB
GHS|Ghanaian cedi|Ghanaian cedis|pesewa|pesewas|GH₵|2|GH|Accra|en-GH
HKD|Hong Kong dollar|Hong Kong dollars|cent|cents|HK$|2|HK|Hong_Kong|en-HK
HUF|Hungarian forint|Hungarian forint|filler|filler|Ft|2|HU|Budapest|hu-HU
IDR|Indonesian rupiah|Indonesian rupiah|sen|sen|Rp|2|ID|Jakarta Makassar Jayapura Pontianak|id-ID
ILS|Israeli shekel|Israeli shekels|agora|agorot|₪|2|IL PS|Jerusalem Tel_Aviv Gaza Hebron|en-US
ISK|Icelandic krona|Icelandic kronur|||kr.|0|IS|Reykjavik|is-IS
JMD|Jamaican dollar|Jamaican dollars|cent|cents|$|2|JM|Jamaica|en-JM
JOD|Jordanian dinar|Jordanian dinars|fils|fils|JD|3|JO|Amman|en-US
JPY|Japanese yen|Japanese yen|||¥|0|JP|Tokyo|ja-JP
KES|Kenyan shilling|Kenyan shillings|cent|cents|KSh|2|KE|Nairobi|en-KE
KRW|South Korean won|South Korean won|||₩|0|KR|Seoul|ko-KR
KWD|Kuwaiti dinar|Kuwaiti dinars|fils|fils|KD|3|KW|Kuwait|en-US
LKR|Sri Lankan rupee|Sri Lankan rupees|cent|cents|Rs|2|LK|Colombo|en-US
MAD|Moroccan dirham|Moroccan dirhams|centime|centimes|DH|2|MA EH|Casablanca El_Aaiun|fr-MA
MUR|Mauritian rupee|Mauritian rupees|cent|cents|Rs|2|MU|Mauritius|en-MU
MXN|Mexican peso|Mexican pesos|centavo|centavos|$|2|MX|Mexico_City Monterrey Tijuana Cancun Merida Chihuahua Hermosillo Mazatlan Ciudad_Juarez|es-MX
MYR|Malaysian ringgit|Malaysian ringgit|sen|sen|RM|2|MY|Kuala_Lumpur Kuching|en-MY
NGN|Nigerian naira|Nigerian naira|kobo|kobo|₦|2|NG|Lagos|en-NG
NOK|Norwegian krone|Norwegian kroner|øre|øre|kr|2|NO SJ|Oslo Longyearbyen|nb-NO
NPR|Nepalese rupee|Nepalese rupees|paisa|paisa|Rs|2|NP|Kathmandu Katmandu|en-US
NZD|New Zealand dollar|New Zealand dollars|cent|cents|$|2|NZ|Auckland Chatham|en-NZ
OMR|Omani rial|Omani rials|baisa|baisa|RO|3|OM|Muscat|en-US
PEN|Peruvian sol|Peruvian soles|centimo|centimos|S/|2|PE|Lima|es-PE
PHP|Philippine peso|Philippine pesos|centavo|centavos|₱|2|PH|Manila|en-PH
PKR|Pakistani rupee|Pakistani rupees|paisa|paisa|Rs|2|PK|Karachi|en-US
PLN|Polish zloty|Polish zloty|grosz|groszy|zł|2|PL|Warsaw|pl-PL
QAR|Qatari riyal|Qatari riyals|dirham|dirhams|QR|2|QA|Qatar|en-US
RON|Romanian leu|Romanian lei|ban|bani|lei|2|RO|Bucharest|ro-RO
RSD|Serbian dinar|Serbian dinars|para|para|RSD|2|RS|Belgrade|sr-Latn-RS
RUB|Russian ruble|Russian rubles|kopeck|kopecks|₽|2|RU|Moscow Kaliningrad Samara Yekaterinburg Omsk Novosibirsk Krasnoyarsk Irkutsk Yakutsk Vladivostok|ru-RU
RWF|Rwandan franc|Rwandan francs|||FRw|0|RW|Kigali|en-US
SAR|Saudi riyal|Saudi riyals|halala|halalas|SAR|2|SA|Riyadh|en-US
SEK|Swedish krona|Swedish kronor|öre|öre|kr|2|SE|Stockholm|sv-SE
SGD|Singapore dollar|Singapore dollars|cent|cents|$|2|SG|Singapore|en-SG
THB|Thai baht|Thai baht|satang|satang|฿|2|TH|Bangkok|en-US
TND|Tunisian dinar|Tunisian dinars|millime|millimes|DT|3|TN|Tunis|fr-TN
TRY|Turkish lira|Turkish lira|kurus|kurus|₺|2|TR|Istanbul|tr-TR
TTD|Trinidad and Tobago dollar|Trinidad and Tobago dollars|cent|cents|$|2|TT|Port_of_Spain|en-TT
TWD|Taiwan dollar|Taiwan dollars|cent|cents|NT$|2|TW|Taipei|zh-TW
TZS|Tanzanian shilling|Tanzanian shillings|cent|cents|TSh|2|TZ|Dar_es_Salaam|en-TZ
UAH|Ukrainian hryvnia|Ukrainian hryvnias|kopiyka|kopiykas|₴|2|UA|Kyiv Kiev|uk-UA
UGX|Ugandan shilling|Ugandan shillings|||USh|0|UG|Kampala|en-UG
USD|US dollar|US dollars|cent|cents|$|2|US PR VI GU EC SV PA TL|New_York Detroit Chicago Denver Boise Phoenix Los_Angeles Anchorage Juneau Honolulu Indianapolis Louisville Puerto_Rico Guayaquil El_Salvador Panama Guam|en-US
UYU|Uruguayan peso|Uruguayan pesos|centesimo|centesimos|$|2|UY|Montevideo|es-UY
VND|Vietnamese dong|Vietnamese dong|||₫|0|VN|Ho_Chi_Minh Saigon|vi-VN
XAF|Central African franc|Central African francs|||FCFA|0|CM CF CG GA GQ TD|Douala Libreville Brazzaville Ndjamena Bangui Malabo|fr-CM
XOF|West African franc|West African francs|||F CFA|0|BJ BF CI GW ML NE SN TG|Abidjan Dakar Bamako Lome Porto-Novo Niamey Ouagadougou Bissau|fr-SN
ZAR|South African rand|South African rand|cent|cents|R|2|ZA LS|Johannesburg Maseru|en-ZA
ZMW|Zambian kwacha|Zambian kwacha|ngwee|ngwee|K|2|ZM|Lusaka|en-US`;
const ALL = new Map(LIST.split("\n").map((l) => { const [code, one, name, part, parts, sign, dec, land, zone, home] = l.split("|"); return [code, { code, one, name, part, parts, sign, dec: +dec, land: land.split(" "), zone: zone.split(" "), home }]; }));
export const known = (c) => ALL.has(c), decimals = (c) => ALL.get(c).dec;
const zoneHere = () => { try { return Intl.DateTimeFormat().resolvedOptions().timeZone.split("/").at(-1); } catch { return ""; } }, landOf = (l) => { try { return new Intl.Locale(l).region; } catch {} };
/** The currency usual where this browser is: by its clock first, as many browsers outside the United States still say en-US. */
export const usual = () => { if (inIndia()) return "INR"; const z = zoneHere(), r = landOf(navigator.language), v = [...ALL.values()]; return (v.find((c) => c.zone.includes(z)) || v.find((c) => c.land.includes(r)) || ALL.get("USD")).code; };
/** [code, name], the usual one first. */
export const currencies = () => { const u = usual(), cap = (s) => s[0].toUpperCase() + s.slice(1); return [...ALL.values()].map((c) => [c.code, `${cap(c.name)} (${c.code})`]).sort((a, b) => (b[0] === u) - (a[0] === u) || a[1].localeCompare(b[1])); };

/* ---------- The amount in words ---------- */
const ONES = " One Two Three Four Five Six Seven Eight Nine Ten Eleven Twelve Thirteen Fourteen Fifteen Sixteen Seventeen Eighteen Nineteen".split(" "), TENS = "  Twenty Thirty Forty Fifty Sixty Seventy Eighty Ninety".split(" ");
function count(n) {
  const v = [], under = (x) => { if (x > 99) v.push(ONES[Math.floor(x / 100)], "Hundred"); x %= 100; if (x > 19) { v.push(TENS[Math.floor(x / 10)]); x %= 10; } if (x) v.push(ONES[x]); };
  for (const [size, name] of [[1e9, "Billion"], [1e6, "Million"], [1e3, "Thousand"]]) if (n >= size) { under(Math.floor(n / size)); v.push(name); n %= size; } under(n); return v.join(" ") || "Zero";
}

/* ---------- How it is written ---------- */
/** The person's own way of writing numbers. In a country with this currency it is that country's way, whatever language the browser speaks. */
function wayOf(c) { const l = navigator.language || "en-US"; return c.land.includes(landOf(l)) || !c.zone.includes(zoneHere()) ? l : c.code === "EUR" && /Dublin|Malta|Nicosia/.test(zoneHere()) ? "en-IE" : c.home; }
const LATN = { numberingSystem: "latn" }, NB = "\u00a0", esc = (s) => s.replace(/[.*+?^${}()|[\]\\/]/g, "\\$&"), made = new Map();
/** Everything about amounts in one currency. way: the language tag whose commas are used, kept with a claim because its amounts are kept as they were typed. */
export function purse(code, way) {
  const c = ALL.get(code); way ||= wayOf(c); const id = code + way; if (made.has(id)) return made.get(id);
  const base = (l) => { const p = new Intl.NumberFormat(l, { ...LATN, style: "currency", currency: "USD" }).formatToParts(1234567.5), at = (t) => p.findIndex((x) => x.type === t); return { dec: p[at("decimal")].value, grp: p[at("group")]?.value || "", three: p[at("integer")].value.length < 2 && p.filter((x) => x.type === "integer")[1]?.value.length === 3, after: at("currency") > at("integer"), gap: p[at("currency") + (at("currency") > at("integer") ? -1 : 1)].type === "literal" }; };
  let f; try { f = base(way); } catch {} if (!f || !f.three || /^(ar|he|fa|ur|ps|ckb)\b/.test(way)) f = base((way = "en-US")); // lakh commas are only for rupees, and signs around right-to-left letters would move about
  const { dec, name, one, sign } = c, D = f.dec, unit = 10 ** dec, num = (p, some) => { const w = Math.floor(p / unit), q = p % unit; return w.toLocaleString(way, LATN).replace(/[\u202f\s]/g, NB) + (dec && (some || q) ? D + String(q).padStart(dec, "0") : ""); };
  const mark = (s, t) => (f.after ? t + NB + s : s + (f.gap || /[\p{L}.]$/u.test(s) ? NB : "") + t), own = [...new Set([sign, code])].map(esc).join("|"), edge = new RegExp(`^(?:${own})\\.?\\s*(?=\\d)|(?<=\\d)\\s*(?:${own})\\.?$`, "gi"), G = D === "," ? "[.'’ ]" : "[,'’ ]", shape = new RegExp(`^(\\d+|\\d{1,3}(?:${G}\\d{3})+)(?:${esc(D)}(\\d*))?$`), such = (n) => (dec ? `${n} or ${n}${D}${"5".padEnd(dec, "0")}` : String(n)), most = 11 - dec;
  /** -> {n} or {bad: why}. Nothing is guessed: a comma or a dot in an odd place is asked about. */
  const money = (s) => {
    s = String(s ?? "").normalize("NFKC").replace(/[०-९٠-٩۰-۹]/g, (x) => (x.charCodeAt(0) & 15) - (x > "ॐ" && x < "॰" ? 6 : 0)).replace(/٫/g, D).replace(/٬/g, D === "," ? "." : ",").replace(/\s+/g, " ").trim().replace(edge, "");
    if (!s) return { bad: "Type the amount." }; if (/^[-−–]/.test(s)) return { bad: "Type the amount without a minus sign." };
    const m = shape.exec(s), q = m?.[2] || ""; if (!m) return { bad: `Type the amount in numbers, such as ${such(250)}.` }; if (/[^0]/.test(q.slice(dec))) return { bad: dec ? `Write at most ${dec} digits after the ${D === "," ? "comma" : "dot"}.` : `Type a whole number. ${name[0].toUpperCase() + name.slice(1)} have no smaller part.` };
    const w = m[1].replace(/\D/g, "").replace(/^0+(?=\d)/, ""); if (w.length > most) return { bad: "That amount is too large for one entry." };
    const n = +w * unit + +q.slice(0, dec).padEnd(dec, "0"); return n > 0 ? { n } : { bad: "The amount should be more than zero.", zero: true };
  };
  const plain = (p) => (p < 0 ? "-" : "") + num(Math.abs(p), true), me = {
    code, name, sign, dec, way, tag: code, such, money, plain, show: (p) => mark(sign, num(Math.abs(p))), full: (p) => mark(sign, num(Math.abs(p), true)), typed: (p) => String(Math.floor(p / unit)) + (p % unit ? D + String(p % unit).padStart(dec, "0") : ""),
    /** For the typed PDF letters: signs those do not have give way to the code. */
    paper: (p) => mark(/^[\x20-\x7e£¥€]+$/.test(sign) ? sign : code, num(Math.abs(p), true)),
    /** For Excel, which shows it in its own way. */
    cell: (p) => (p < 0 ? "-" : "") + Math.floor(Math.abs(p) / unit).toLocaleString("en-US") + (dec ? "." + String(Math.abs(p) % unit).padStart(dec, "0") : ""),
    read: (s) => { if (!String(s ?? "").trim()) return null; const a = money(s); return a.n || (a.zero ? 0 : NaN); },
    words: (p) => { p = Math.abs(p); const w = Math.floor(p / unit), q = p % unit, cap = (s) => s.replace(/(^|\s)(?!and )\p{L}/gu, (x) => x.toUpperCase()); return [(w || !q) && `${count(w)} ${cap(w === 1 ? one : name)}`, q && `${count(q)} ${cap(q === 1 ? c.part : c.parts)}`].filter(Boolean).join(" and ") + " Only"; },
  };
  made.set(id, me); return me;
}
/** An amount in the smallest part of one currency as the same number of another: 250.00 stays 250. null when it cannot be written there. */
export const recount = (p, from, to) => { const n = p * 10 ** (decimals(to) - decimals(from)), r = Math.round(n); return Math.abs(n - r) < 1e-6 && r < 1e11 ? r : null; };
