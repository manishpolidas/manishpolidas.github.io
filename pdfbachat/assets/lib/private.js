// Finds private details in a text by their form: used by redact.js and privacy.js. No page and no other file is needed, so _src/test-private.mjs can test it alone.
const D = [[0,1,2,3,4,5,6,7,8,9],[1,2,3,4,0,6,7,8,9,5],[2,3,4,0,1,7,8,9,5,6],[3,4,0,1,2,8,9,5,6,7],[4,0,1,2,3,9,5,6,7,8],[5,9,8,7,6,0,4,3,2,1],[6,5,9,8,7,1,0,4,3,2],[7,6,5,9,8,2,1,0,4,3],[8,7,6,5,9,3,2,1,0,4],[9,8,7,6,5,4,3,2,1,0]];
const PM = [[0,1,2,3,4,5,6,7,8,9],[1,5,7,6,2,8,3,0,9,4],[5,8,0,3,7,9,6,1,4,2],[8,9,1,6,0,4,3,5,2,7],[9,4,5,3,1,2,6,8,7,0],[4,2,8,6,5,7,3,9,0,1],[2,7,9,3,8,0,6,4,1,5],[7,0,4,6,9,1,3,2,5,8]];
const digits = (s) => s.replace(/\D/g, ""), bare = (s) => s.replace(/[^A-Za-z0-9]/g, "").toUpperCase(), sum = (s, w) => [...s].reduce((a, c, i) => a + c * (w[i] ?? 0), 0);
const verhoeff = (s) => { let c = 0; [...digits(s)].reverse().forEach((d, i) => (c = D[c][PM[i % 8][+d]])); return c === 0; };
const luhn = (s) => { let t = 0; [...digits(s)].reverse().forEach((d, i) => { let n = +d; if (i % 2 && (n *= 2) > 9) n -= 9; t += n; }); return t % 10 === 0; };
const mod97 = (s) => { const v = s.slice(4) + s.slice(0, 4); let r = 0; for (const ch of v) r = +(String(r) + parseInt(ch, 36)) % 97; return r === 1; };

/* ---------- Numbers with a check digit ---------- */
/** How long an IBAN is, by country. */
const IBAN = Object.fromEntries("AD24 AE23 AL28 AT20 AZ28 BA20 BE16 BG22 BH22 BI27 BR29 BY28 CH21 CR22 CY28 CZ24 DE22 DJ27 DK18 DO28 EE20 EG29 ES24 FI18 FK18 FO18 FR27 GB22 GE22 GI23 GL18 GR27 GT28 HN28 HR21 HU28 IE22 IL23 IQ23 IS26 IT27 JO30 KW30 KZ20 LB28 LC32 LI21 LT20 LU20 LV21 LY25 MC27 MD24 ME22 MK19 MN20 MR27 MT31 MU30 NI28 NL18 NO15 OM23 PK24 PL28 PS29 PT25 QA29 RO24 RS22 RU33 SA24 SC31 SD18 SE24 SI19 SK24 SM27 SO23 ST25 SV28 TL23 TN24 TR26 UA29 VA22 VG24 XK20 YE30".split(" ").map((s) => [s.slice(0, 2), +s.slice(2)]));
function iban(v) {
  const n = IBAN[v.slice(0, 2).toUpperCase()]; let k = 0, i = 0; if (!n) return;
  for (; i < v.length && k < n; i++) if (/[A-Za-z0-9]/.test(v[i])) k++;
  return k === n && !/[A-Za-z0-9]/.test(v[i] || "") && mod97(bare(v.slice(0, i))) ? v.slice(0, i) : undefined;
}
const DNI = "TRWAGMYFPDXBNJZSQVHLCKE", dni = (v) => { const s = bare(v).replace(/^[XYZ]/, (c) => "XYZ".indexOf(c)); return DNI[parseInt(s, 10) % 23] === s.at(-1); };
const ODD = [1, 0, 5, 7, 9, 13, 15, 17, 19, 21, 2, 4, 18, 20, 11, 3, 6, 8, 12, 14, 16, 10, 22, 25, 24, 23];
const fiscale = (v) => { const s = bare(v); let t = 0; for (let i = 0; i < 15; i++) { const n = /\d/.test(s[i]) ? +s[i] : s.charCodeAt(i) - 65; t += i % 2 ? n : ODD[n]; } return String.fromCharCode(65 + (t % 26)) === s[15]; };
const nir = (v) => { const s = bare(v).replace("2A", "19").replace("2B", "18"); return s.length < 15 || 97 - Number(BigInt(s.slice(0, 13)) % 97n) === +s.slice(13); };
/** German tax ID: one digit stands two or three times in the first ten, and the last one checks the rest. */
const idnr = (v) => { const s = digits(v), n = [..."0123456789"].map((d) => s.slice(0, 10).split(d).length - 1).filter((k) => k > 1); if (n.length !== 1 || n[0] > 3 || s.length !== 11) return false; let p = 10; for (const c of s.slice(0, 10)) { let q = (+c + p) % 10; if (!q) q = 10; p = (q * 2) % 11; } return (11 - p) % 10 === +s[10]; };
const rente = (v) => { const s = bare(v), t = s.slice(0, 8) + String(s.charCodeAt(8) - 64).padStart(2, "0") + s.slice(9, 11); return [...t].reduce((a, c, i) => { const n = c * [2, 1, 2, 5, 7, 1, 2, 1, 2, 1, 2, 1][i]; return a + Math.floor(n / 10) + (n % 10); }, 0) % 10 === +s[11]; };
const cpf = (v) => { const s = digits(v), d = (n) => ((sum(s.slice(0, n), [...s].map((_, i) => n + 1 - i)) * 10) % 11) % 10; return s.length === 11 && !/^(\d)\1+$/.test(s) && d(9) === +s[9] && d(10) === +s[10]; };
const nhs = (v) => { const s = digits(v), c = 11 - (sum(s.slice(0, 9), [10, 9, 8, 7, 6, 5, 4, 3, 2]) % 11); return (c === 11 ? 0 : c) === +s[9]; };
const tfn = (v) => { const s = digits(v); return sum(s, s.length === 8 ? [10, 7, 8, 4, 6, 3, 5, 1] : [1, 4, 3, 7, 5, 8, 6, 9, 10]) % 11 === 0; };
const resident = (v) => { const s = bare(v); return "10X98765432"[sum(s.slice(0, 17), [7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2]) % 11] === s[17]; };

const DATE = "(?:\\d{1,2}[-/. ]\\d{1,2}[-/. ](?:19|20)?\\d{2}|(?:19|20)\\d{2}[-/.]\\d{1,2}[-/.]\\d{1,2}|\\d{1,2}(?:st|nd|rd|th)?[-/. ,]{1,2}[A-Za-z]{3,9}[-/. ,]{1,2}(?:19|20)\\d{2}|[A-Za-z]{3,9} \\d{1,2},? (?:19|20)\\d{2})";
const A = "(?<![A-Za-z0-9])", Z = "(?![A-Za-z0-9])", N = "(?<!\\d)(?<!\\d[-.])", M = "(?![-.]?\\d)", U = "(?<![\\p{L}\\p{M}\\d])", V = "(?![\\p{L}\\p{M}])";
/** A number that is only known by the word before it. */
const named = (words, form) => new RegExp(`${U}(?:${words})${V}[^\\d\\n]{0,34}?\\n?[^\\d\\n]{0,12}?(?<![\\p{L}\\d+.,-])(${form})(?![\\p{L}\\d]|[-.,]\\d)`, "giu");
/* Order matters: where two overlap, the earlier one is kept. g = capture group holding the value. "phones" is where phone numbers with a country code or a word such as Phone before them are taken. */
const RULES = [
  { type: "email", label: "Email", re: /[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}/g },
  { type: "upi", label: "UPI ID", re: /(?<![A-Za-z0-9._-])[A-Za-z0-9][A-Za-z0-9._-]{1,63}@[A-Za-z][A-Za-z0-9]{1,30}(?![A-Za-z0-9]|\.[A-Za-z])/g },
  { type: "gstin", label: "GSTIN", re: new RegExp(A + "(?:[0-3]\\d|9[79])[A-Z]{5}\\d{4}[A-Z][1-9A-Z]Z[0-9A-Z]" + Z, "gi") },
  { type: "pan", label: "PAN", re: new RegExp(A + "[A-Z]{3}[ABCFGHLJPTK][A-Z]\\d{4}[A-Z]" + Z, "gi") },
  { type: "iban", label: "IBAN", re: new RegExp(A + "[A-Z]{2}\\d{2}(?:[ -]?[A-Z0-9]){11,30}", "gi"), fit: iban },
  { type: "iban", label: "IBAN", g: 1, re: /(?<![A-Za-z])iban(?:[ -](?:no|nr|number|code))?(?![A-Za-z])[^A-Za-z0-9\n]{0,12}\n?([A-Z0-9]{4,6}(?: ?[A-Z0-9]{2,5})(?: ?(?=[A-Z]{0,4}\d)[A-Z0-9]{1,5}){1,8})(?![A-Za-z0-9])/gi, ok: (v) => digits(v).length > 9 }, // after the word IBAN also with a slip, as in a scan
  { type: "ifsc", label: "IFSC", re: new RegExp(A + "[A-Z]{4}0[A-Z0-9]{6}" + Z, "gi"), ok: (v) => /\d/.test(v.slice(5)) || v === v.toUpperCase() },
  { type: "voter", label: "Voter ID", re: new RegExp(A + "[A-Z]{3}\\d{7}" + Z, "g") },
  { type: "passport", label: "Passport", re: new RegExp(A + "[A-PR-WY][1-9]\\d ?\\d{4}[1-9]" + Z, "g") },
  { type: "nino", label: "UK National Insurance number", re: new RegExp(A + "(?!BG|GB|KN|NK|NT|TN|ZZ)[A-CEGHJ-PR-TW-Z][A-CEGHJ-NPR-TW-Z] ?\\d{2} ?\\d{2} ?\\d{2} ?[A-D]" + Z, "g") },
  { type: "cf", label: "Italian tax code", re: new RegExp(A + "[A-Z]{6} ?[0-9LMNP-V]{2} ?[ABCDEHLMPRST] ?[0-9LMNP-V]{2} ?[A-Z][0-9LMNP-V]{3} ?[A-Z]" + Z, "gi"), ok: fiscale },
  { type: "dni", label: "Spanish DNI or NIE", re: new RegExp(A + "(?:[XYZ][-. ]?\\d{7}|\\d{8}|\\d{2}\\.\\d{3}\\.\\d{3})[-. ]?[A-Z]" + Z, "gi"), ok: dni },
  { type: "dni", label: "Spanish DNI or NIE", g: 1, re: named("dni|nie|nif", "[XYZ]?[-. ]?\\d(?:[. ]?\\d){6,8}(?:[-. ]?[A-Z])?") },
  { type: "cf", label: "Italian tax code", g: 1, re: /codice\s+fiscale[^A-Za-z0-9\n]{0,12}\n?([A-Z0-9]{16})(?![A-Za-z0-9])/gi },
  { type: "rente", label: "German social security number", re: new RegExp(A + "\\d{2} ?(?:[0-2]\\d|3[01]|[5-7]\\d|8[01])(?:0[1-9]|1[0-2])\\d{2} ?[A-Z] ?\\d{2} ?\\d" + Z, "g"), ok: rente },
  { type: "nhs", label: "NHS number", g: 1, re: named("nhs", "\\d{3}[ -]?\\d{3}[ -]?\\d{4}"), ok: nhs },
  { type: "ssn", label: "US SSN", g: 1, re: named("ssn|social security(?: (?:no|number|num))?", "(?!000|666)\\d{3}[ -]?(?!00)\\d{2}[ -]?(?!0000)\\d{4}") },
  { type: "ein", label: "US employer number (EIN)", g: 1, re: named("f?ein|employer id(?:entification)?(?: (?:no|number))?|federal tax id", "\\d{2}-?\\d{7}") },
  { type: "sin", label: "Canadian SIN", g: 1, re: named("sin|social insurance(?: (?:no|number))?|nas|num[ée]ro d.assurance sociale", "\\d{3}[ -]?\\d{3}[ -]?\\d{3}"), ok: luhn },
  { type: "tfn", label: "Australian TFN", g: 1, re: named("tfn|tax file (?:no|number)", "\\d{2,3}[ -]?\\d{3}[ -]?\\d{3}"), ok: tfn },
  { type: "cpf", label: "Brazilian CPF", re: new RegExp(N + "\\d{3}\\.\\d{3}\\.\\d{3}-\\d{2}" + M, "g"), ok: cpf },
  { type: "cpf", label: "Brazilian CPF", g: 1, re: named("cpf", "\\d{3}[. ]?\\d{3}[. ]?\\d{3}[- ]?\\d{2}"), ok: cpf },
  { type: "phones" },
  { type: "account", label: "Bank account", g: 1, re: /(?:a\/c|a\.c\.|acct?|account|acc|खाता|खाते)(?![A-Za-z])[^\d\n]{0,40}\n?[^\d\n]{0,25}(?<![A-Za-z0-9])(\d(?:[ -]?\d){8,17}|(?!(?:0[1-9]|[12]\d|3[01])(?:0[1-9]|1[0-2])(?:19|20)\d\d|(?:19|20)\d\d(?:0[1-9]|1[0-2])(?:0[1-9]|[12]\d|3[01]))\d{8}(?![.,]\d))(?![A-Za-z0-9])/gi },
  { type: "nir", label: "French social security number", re: new RegExp(N + "[12] ?\\d{2} ?(?:0[1-9]|1[0-2]|[2-9]\\d) ?(?:\\d{2}|2[AB]) ?\\d{3} ?\\d{3} ?(?:0[1-9]|[1-8]\\d|9[0-7])" + M, "g"), ok: nir },
  { type: "resident", label: "Chinese ID number", re: new RegExp(N + "[1-8]\\d{5}(?:19|20)\\d{2}(?:0[1-9]|1[0-2])(?:0[1-9]|[12]\\d|3[01])\\d{3}[\\dX]" + M + Z, "gi"), ok: resident },
  { type: "cnic", label: "Pakistani CNIC", re: new RegExp(N + "[1-8]\\d{4}-\\d{7}-\\d" + M, "g") },
  { type: "cnic", label: "Pakistani CNIC", g: 1, re: named("cnic|nicop", "\\d{5}[- ]?\\d{7}[- ]?\\d") },
  { type: "card", label: "Card number", re: new RegExp(N + "[2-6]\\d(?:[ -]?\\d){11,17}" + M, "g"), fit(v) { for (let s = v; digits(s).length > 12; s = s.replace(/(^|[ -])\d+$/, "")) if (luhn(s)) return s; }, ok: (v) => luhn(v) && !/^(\d)\1+$/.test(digits(v)) },
  { type: "aadhaar", label: "Aadhaar", re: new RegExp(N + "(?!20\\d\\d[01]\\d[0-3]\\d-\\d{4})[2-9]\\d{3}[ -]?\\d{4}[ -]?\\d{4}" + M, "g"), ok: verhoeff },
  { type: "ssn", label: "US SSN", re: new RegExp(N + "(?!000|666|9)\\d{3}-(?!00)\\d{2}-(?!0000)\\d{4}" + M, "g") },
  { type: "ssn", label: "US SSN", re: new RegExp(N + "9\\d{2}-(?:5\\d|6[0-5]|7\\d|8[0-8]|9[0-24-9])-\\d{4}" + M, "g") }, // the tax number of people who have no SSN
  { type: "idnr", label: "German tax ID", re: new RegExp(N + "[1-9]\\d(?: ?\\d{3}){3}" + M + "(?! ?\\d)", "g"), ok: idnr },
  { type: "phones", rest: true },
  { type: "dob", label: "Date of birth", g: 1, re: new RegExp("(?:d\\.?\\s?o\\.?\\s?b\\.?|date\\s+of\\s+birth|birth\\s*date|born(?:\\s+on)?|जन्म)[^\\d\\n]{0,30}?\\n?[^\\d\\n]{0,15}?(?<![A-Za-z0-9])(" + DATE + ")(?!\\d)", "gi") },
];

/* ---------- Phone numbers ---------- */
/** Country codes, with how many digits may follow. Without a number: 7 to 10. */
const CC = new Map("1:10 7:10 20:8-10 27:9 30:10 31:9 32:8-9 33:9 34:9 36:8-9 39:6-11 40:9 41:9 43:6-13 44:9-10 45:8 46:7-10 47:8 48:9 49:6-12 51:8-9 52:10-11 53:6-8 54:10-11 55:10-11 56:9 57:8-10 58:10 60:8-10 61:9 62:8-12 63:8-10 64:8-10 65:8 66:8-9 81:9-10 82:8-11 84:9-10 86:10-11 90:10 91:10 92:9-10 93:9 94:9 95:7-10 98:10 211 212 213 216 218 220-269 290 291 297-299 350-357 358:5-12 359 370-383 385-387 389 420:9 421:9 423 500-509 590-599 670-692 800:8 850 852:8 853:8 855 856 870 880:8-10 886 960-968 970-977 992-998".split(" ").flatMap((s) => {
  const [c, l] = s.split(":"), [a, b = a] = c.split("-"), [lo, hi = lo] = (l || "7-10").split("-"); return Array.from({ length: b - a + 1 }, (_, i) => [String(+a + i), [+lo, +hi]]);
}));
const WORD = "phones?|tele?|telephones?|t[eé]l[eé]f\\p{L}*|t[eé]l[eé]ph\\p{L}*|phonenumber|ph|mob|mobiles?|mobil|mobilni\\p{L}*|mobilnummer|mobilfunk\\p{L}*|m[oó]vil|m[oó]viles|celular\\p{L}*|cell|cells|cellphone|cellulare|cellulaire|cel|portable|gsm|handy\\p{L}*|smartphone|rufnummer|landline|hotline|helpline|toll[- ]?free|festnetz\\p{L}*|fixe|fax|faxnummer|telefax|fax-nr|whats ?app|viber|signal|sms|call|ring|text|dial|contact|contacto|contato|kontakt|t[eé]l|puhelin\\p{L}*|matkapuhelin|tlf|tfno|tln|telp|hp|no hp|điện thoại|đt|sđt|cep tel\\p{L}*|тел|телефон\\p{L}*|моб\\p{L}*|факс|τηλ\\p{L}*|κιν\\p{L}*|φαξ|फ़ोन|फोन|दूरभाष|मोबाइल|मोबाईल|व्हाट्सएप|व्हाट्सऐप|फैक्स|ফোন|মোবাইল|ফ্যাক্স|ਫ਼ੋਨ|ਫੋਨ|ਮੋਬਾਈਲ|ફોન|મોબાઇલ|போன்|மொபைல்|தொலைபேசி|ఫోన్|మొబైల్|ಫೋನ್|ಮೊಬೈಲ್|ഫോൺ|മൊബൈൽ|(?:ال)?هاتف|(?:ال)?تليفون|(?:ال)?تلفون|(?:ال)?جوال|(?:ال)?موبايل|(?:ال)?محمول|(?:ال)?فاكس|واتساب|واتس|فون|موبائل|تلفن|موبایل|همراه|فکس|טלפון|נייד|פקס|电话(?:号码)?|電話(?:番号)?|手机(?:号码?)?|手機|携帯(?:電話)?|传真|傳真|전화(?:번호)?|휴대폰|휴대전화|핸드폰|팩스|โทร|โทรศัพท์|มือถือ";
const NOT = "cep|postcode|zip|pin code|meeting|passcode|id|invoices?|inv|bill|order|orders|po|p\\.o|ref|refs|references?|accounts?|acct|a\\/c|receipt|serial|s\\/n|sn|version|ver|build|isbn|issn|ean|upc|gtin|barcode|sku|item|part|model|policy|claim|case|ticket|tracking|awb|consignment|parcel|docket|transaction|txn|trans|utr|batch|lot|pages?|pp|fig|figure|table|date|dated|amount|total|subtotal|sum|price|balance|qty|quantity|latitude|longitude|lat|lon|lng|coordinates|ip|vat|gst|tax|registration|reg|licen[cs]e|patent|certificate|roll|member(?:ship)?|customer|client|user|employee|staff|student|meter|plot|survey|khasra|section|article|population|rechnung\\p{L}*|kunden\\p{L}*|bestell\\p{L}*|auftrag\\p{L}*|konto\\p{L}*|steuer\\p{L}*|vertrag\\p{L}*|seriennummer|betrag|seite|facture|commande|compte|dossier|montant|siret|siren|factura|pedido|cuenta|expediente|importe|fattura|ordine|conto|pratica|importo|nota fiscal|fatura|conta|processo|protocolo|valor|factuur|bestelling|rekening|zamówien\\p{L}*|faktur\\p{L}*|konta|счет|счёт|заказ|договор|инн|огрн|बिल|चालान|खाता|खाते|राशि|रसीद|فاتورة|طلب|حساب|مبلغ|订单|訂單|发票|發票|账号|帳號|注文番号|請求書|口座";
const KEYS = new RegExp(`${U}(?:(${WORD})|(${NOT}))${V}|(☎|☏|✆|📞|📱|📲|📠|🖷)|(?<=^|[\\s(\\[|])([tpmfhwc])(?=[.:]|\\)?:)`, "giu");
/** Small words that may stand between "Phone" and the number. */
const SMALL = /^(?:[\s.:;,#*=>|/\\()\[\]_°ºª№'’"“”+&-]|(?<!\p{L})(?:\d{1,2}|hours|hrs|h|no|nos|nr|num|number|numbers|numero|número|n|and|or|of|the|at|us|me|my|our|on|is|are|to|for|home|house|work|office|business|day|daytime|night|evening|direct|main|private|personal|primary|secondary|alternate|alternative|other|new|old|emergency|mr|mrs|ms|dr|applicant|father|mother|parent|guardian|reception|und|oder|privat|dienstlich|fest|et|ou|de|do|da|del|di|la|le|du|y|o|e|casa|oficina|trabajo|ufficio|bureau|domicile|नंबर|नम्बर|न|संख्या|क्रमांक|নম্বর|নং|رقم|نمبر|شماره|מספר|号码|號碼|番号|번호|номер|số|toll|free|line|ext|telephone|only|mobile|phone|fax)(?!\p{L}))*$/iu;
const MONEY0 = /(?:[€$£₹¥₩₽₦₺₫฿₨₱₪৳]|(?<!\p{L})(?:rs|inr|usd|eur|gbp|aud|cad|chf|jpy|aed|sar|pkr|bdt|ngn|kes|zar|brl|cny|rmb|sgd|rub|try|idr|php|egp|r\$|rp|kr|dh|dhs|mk))\.?\s{0,2}[-+]?$/iu;
const MONEY1 = /^(?:[.,]\d|:\d|\s{0,2}(?:[€$£₹¥₩₽₦₺₫฿%°]|\/-|(?:rs|inr|usd|eur|euro?s?|gbp|aud|cad|chf|jpy|aed|sar|pkr|bdt|ngn|kes|zar|brl|cny|rmb|sgd|rub|try|idr|php|egp|kr|sek|nok|dkk|pln|zł|kč|ft|lei|dollars?|pounds?|rupees?|yen|yuan|won|kg|g|km|m|cm|mm|sq|kwh|mb|gb|kb|bytes|units?|pcs|people|persons|shares|tonnes?|tons|years?|crores?|lakhs?|millions?|руб\p{L}*)(?![\p{L}\d])))/iu;
/** What stands before a number: 2 a word such as Phone right before it, 1 the same a little further off, 0 nothing, -1 a word such as Invoice. */
function before(t, at) {
  const from = t.lastIndexOf("\n", at - 1) + 1; let s = t.slice(Math.max(from, at - 90), at); const cut = [...s.matchAll(/\d{3,}/g)].at(-1); if (cut) s = s.slice(cut.index + cut[0].length);
  let far = false; if (!s.trim() && !cut && from) { const b = t.lastIndexOf("\n", from - 2) + 1, up = t.slice(b, from - 1); if (up.length > 60 || /\d{3}/.test(up)) return 0; s = up; far = (up.match(/\t/g) || []).length > 0; }
  const m = [...s.matchAll(KEYS)].at(-1); if (!m) return 0; const gap = s.slice(m.index + m[0].length);
  if (m[2]) return gap.length < 26 || far ? -1 : 0;
  if (!far && SMALL.test(gap)) return /^(?:text|signal|contact|call|ring|hp|cel|ph|portable|fixe)$/i.test(m[1] || "") && !/[:.\t]/.test(gap) && gap.length > 24 ? 1 : 2; return gap.length < 40 ? 1 : 0;
}
const BACK = new RegExp(`^[ \\t]?[([](?:${WORD}|[mohwrf])\\.?[)\\]]`, "iu");
const us = (d) => /^[2-9]\d\d[2-9]\d{6}$/.test(d);
/** Length and country of a number that names its country. 2 right, 1 near, 0 no. */
function abroad(d) {
  for (const n of [1, 2, 3]) { const l = CC.get(d.slice(0, n)); if (!l) continue; let r = d.slice(n); if (r[0] === "0" && r.length > l[0] && n > 1 && d.slice(0, 2) !== "39") r = r.slice(1); if (d[0] === "1" ? us(r) : r.length >= l[0] && r.length <= l[1] && !/^0{3}/.test(r)) return 2; return r.length >= 7 && r.length <= 12 ? 1 : 0; }
  return 0;
}
/** Forms of one country, without its code. c: the number with plain gaps: "(030) 123456". */
const SURE = [
  /^(?:1[- .]?)?\([2-9]\d\d\)[- .]?[2-9]\d\d[- .]?\d{4}$/, /^(?:1[-. ])?[2-9]\d\d([-.])[2-9]\d\d\1\d{4}$/, /^1 [2-9]\d\d [2-9]\d\d \d{4}$/, /^(?:1[- ])?[2-9]\d\d[ \/][2-9]\d\d-\d{4}$/, // US, Canada
  /^0 ?\([1-9]\d{1,4}\) ?\d{2,5}(?:[- ]\d{2,5}){0,3}$/,
  /^1[389]00[ -]\d{2,3}[ -]\d{3,4}$/, /^1[389]00[ -]\d{6,7}$/, /^1-[389]\d\d-\d{3}-\d{4}$/, // free lines
  /^(?:91[- ]?)?[6-9](?:\d{4}[- ]?\d{5}|\d\d[ -]\d{3}[ -]\d{4}|\d{3}[ -]\d{3}[ -]\d{3})$/, // India
  /^\([1-9]\d\) ?9?[ -]?\d{4}[- ]?\d{4}$/, /^[1-9]\d 9 ?\d{4}[- ]\d{4}$/, /^[1-9]\d [2-5]\d{3}-\d{4}$/, // Brazil
  /^[78][- ]?\(\d{3,4}\) ?\d{2,3}[- ]?\d\d[- ]?\d\d$/, /^8[- ]\d{3}[- ]\d{3}[- ]\d\d[- ]\d\d$/, // Russia
  /^[1-9]\d{1,2}([- ])\d{3}[- ]\d\d[- ]\d\d$/, /^[6-9]\d\d \d\d \d\d \d\d$/, /^3\d\d[-\/ ]\d{6,7}$/, /^1[3-9]\d[- ]\d{4}[- ]\d{4}$/, // Spain, Poland, Turkey, Italy, China
];
const PERHAPS = [/^[2-9]\d\d [2-9]\d\d \d{4}$/, /^[2-9]\d\d[2-9]\d{6}$/, /^[2-9]\d\d \d{3} \d{3}$/, /^[679]\d{8}$/, /^[2-9]\d \d{4}[- ]\d{4}$/, /^[2-9]\d{3}[- ]\d{4}$/, /^[1-9]\d(?:[ .]\d\d){3}$/, /^[2-9]\d\d \d\d \d{3}$/, /^1[3-9]\d{9}$/, /^89\d{9}$/, /^3\d{9}$/, /^[6-9]\d{3}[- ]\d{5}$/];
function form(c, d) {
  const n = d.length, g = c.split(/[^\d]+/).filter(Boolean), L = g.map((x) => x.length);
  if (/^(?:19|20)\d\d(?:[- \/](?:19|20)\d\d)+$/.test(c) || /^(\d)\1+$/.test(d) || /^\d{1,3}(?:\.\d{1,3}){3}$/.test(c) || /^0?123456789\d?$/.test(c)) return 0;
  if (L.length > 2 && g.every((x) => /^(?:[01]\d|2[0-3])[0-5]\d$/.test(x))) return 0; // times
  if (/^00[1-9]/.test(c) || /^011[- ][1-9]/.test(c)) { const a = abroad(d.replace(/^0(?:11|0)/, "")); if (a === 2) return L.length > 1 ? 2 : c[2] === "1" ? 0 : 1; if (/^00/.test(c)) return 0; }
  if (SURE.some((r) => r.test(c))) return 2;
  if (/^\(0[1-9]\d{0,4}\)/.test(c)) return n > 7 && n < 14 && L.slice(1).every((x, i, a) => x < 9 && (x > 1 || i === a.length - 1)) ? 2 : 0;
  if (/^\([1-9]\d{1,3}\)/.test(c)) return n > 7 && n < 12 && L.length < 6 && !/^\((?:19|20)\d\d\)/.test(c) ? (L.length > 2 && L.slice(1).every((x) => x > 1 && x < 5) ? 2 : 1) : 0;
  if (/[()]/.test(c)) return 0;
  if (/^0[1-9]/.test(c)) {
    if (L.length === 1) return n < 10 || n > 12 ? (n === 9 ? 1 : 0) : /^0(?:[4-9]|1[0-9]|3[0-6]|2[0-9])/.test(d) && n < 12 ? (/^0(?:[2])/.test(d) ? 1 : 2) : 1;
    if (n < 9 || n > 13 || /\.\d+[-\/ ]|[-\/ ]\d+\./.test(c)) return 0; if (/^\d{5}-\d{4}$/.test(c)) return 0;
    if (/^0[1-9]([ .\-\/])\d\d(?:\1\d\d){3}$/.test(c)) return 2; // France
    if (L[0] > 6 || L.slice(1, -1).some((x) => x < 2 || x > 5) || L.length > 5 || (L.at(-1) < 2 && !/-\d$/.test(c))) return 0; if (/\./.test(c) && L.length === 2) return 0;
    if (L.length === 2) return L[1] > 3 && L[1] < 9 ? 2 : 0; if (n > 12 || (L[0] === 4 && L[1] === 4 && L[2] === 4 && !/^08/.test(c))) return 1; return 2;
  }
  if (PERHAPS.some((r) => r.test(c))) return 1;
  return L.length > 1 && L[0] > 1 && L[0] < 4 && n > 9 && n < 14 && !/[.\/]/.test(c) && L.slice(1).every((x) => x > 1 && x < 7) && L.slice(1).some((x) => x !== 3) && abroad(d) === 2 ? 1 : 0;
}
const DAY = "(?:0?[1-9]|[12]\\d|3[01])", MON = "(?:0?[1-9]|1[0-2])";
const DAYS = new RegExp(`(?<!\\d)(?<!\\d[-/. ])(?:(?:${DAY}([-/.])${MON}\\1|${MON}([-/.])${DAY}\\2)(?:(?:19|20)\\d\\d|\\d\\d)|${DAY} ${MON} (?:19|20)\\d\\d|(?:19|20)\\d\\d([-/. ])${MON}\\3${DAY})(?!\\d|[/.]\\d|-\\d\\d(?!\\d*[/.]))`, "g");
const RUN = /(?:[+(][+( ]{0,2})?\d(?:(?:[ ]{0,2}[-.\/][ ]?|[ ]{1,2}|[ ]?[-\/]?[ ]?\([ ]?|[ ]?\)[ ]?[-.\/]?[ ]?|[ ]?-?\n)?\d)+/g, SPACED = /\s|^[ ]?[\/][ ]?$/;
const TAIL = /^(?:[ ,;]{0,2}\(?(?:ext(?:n|ension)?|x|int|poste|durchwahl|dw|доб)[. :]{0,3}\d{1,6}(?!\d)\)?|(?<=\d)[ ]?#\d{1,5}(?!\d)|\/\d{1,4}(?![\d\/-]))/i;
/** Phone numbers in t that do not touch what is taken. strong: only those that name their country or have a word such as Phone before them. */
function phones(t, taken, strong, pre) {
  const res = [], days = [...t.matchAll(DAYS)].map((m) => [m.index, m.index + m[0].length]), hit = (l, a, b) => l.some(([x, y]) => a < y && x < b), used = taken.map((h) => [h.index, h.index + h.value.length]); let last = -1, kept = 0;
  for (const m of t.matchAll(RUN)) {
    const g = [...m[0].matchAll(/\d+/g)].map((x) => ({ a: m.index + x.index, b: m.index + x.index + x[0].length })), n = g.length, picks = []; if (digits(m[0]).length < 6) continue;
    const link = last >= 0 && m.index - last < 8 && m.index >= last && /^[ \t]*(?:[,;\/|&]|or|and|und|oder|et|ou|y|o|e)?[ \t]*$/i.test(t.slice(last, m.index)) ? kept : 0, memo = new Map();
    const word = (at) => { if (!memo.has(at)) memo.set(at, before(pre + t, at + pre.length)); return memo.get(at); };
    for (let i = 0; i < n; i++) {
      let a = g[i].a, plus = false; const lead = t.slice(i ? g[i - 1].b : m.index, a);
      if (i) { if (/^\(/.test(lead) || (!/[\s(]/.test(lead) && !/^[ ]?\/[ ]?$/.test(lead))) continue; if (/\(/.test(lead)) a = g[i].a - 1 - (lead.match(/\(([ ]?)$/)?.[1].length || 0); }
      else { plus = lead.includes("+"); a = m.index; const p = t[a - 1] || "", q = t[a - 2] || ""; if (/[\d]/.test(p) || (/[.,:\-\/]/.test(p) && /\d/.test(q)) || /[#_=@]/.test(p)) { if (!plus) continue; } if (!plus && /[A-Za-z]/.test(p) && word(a) < 2) { const w = t.slice(Math.max(0, a - 12), a).match(/(?<![A-Za-z])(?:tel|ph|phone|mob|mobile|fax|cell|m|t|p)$/i); if (!w) continue; memo.set(a, 2); } }
      for (let j = i, len = 0; j < n && j < i + 9; j++) {
        len += g[j].b - g[j].a; if (len > 17) break; if (len < 6) continue; let b = g[j].b; const next = t.slice(b, b + 14), sep = j < n - 1 ? t.slice(b, g[j + 1].a) : ""; if (sep && !SPACED.test(sep)) continue; if (/^[A-Za-z]/.test(next) && !TAIL.test(next)) continue;
        let v = t.slice(a, b); const wrap = v.includes("\n"); if ((v.match(/\(/g) || []).length > (v.match(/\)/g) || []).length) { if (/^\(/.test(v) && /^[(][ ]?\+?[ ]?\d[^()]*$/.test(v)) { v = v.replace(/^\([ ]?/, ""); } else if (t[b] === ")") b++; }
        const s0 = b - (b > g[j].b ? 1 : 0) - v.length, d = digits(v), c = v.replace(/^[+(][+( ]*(?=\d)/, (x) => (/\(/.test(x) && !/\+/.test(x) ? "(" : "")).replace(/\n/g, " ").replace(/[ ]*([-\/])[ ]*(?=\d)/g, "$1").replace(/[ ]*\([ ]?/g, "(").replace(/[ ]?\)[ ]*[-\/.]?[ ]*/g, ") ").replace(/ {2,}/g, " ").replace(/^(\(\d+\)) (?=\d)/, "$1 "), out = g[j].b;
        if (hit(used, s0, out) || (!plus && hit(days, s0, out))) continue; if (MONEY0.test(t.slice(Math.max(0, s0 - 6), s0)) || (!sep && MONEY1.test(t.slice(out, out + 12))) || (sep && MONEY1.test(t.slice(out, out + 4)))) continue;
        const w = i && !link ? (word(a) === 2 && i > 0 && !/\d/.test(t.slice(m.index, a)) ? 2 : i ? Math.min(word(m.index), 0) || (word(m.index) > 0 ? 1 : 0) : 0) : (link || word(i ? a : m.index)), told = w === 2 || BACK.test(t.slice(b, b + 26)); let k;
        if (plus) { k = abroad(d.replace(/^(\d{1,3})0(?=[1-9])/, (x, y) => (/\(0\)/.test(v) && CC.has(y) ? y : x))); if (k === 1 && L3(c)) k = 0; if (k < 2 && told && len > 7) k = 1.5; if (k === 1 && /[ .]/.test(c)) k = len > 9 && !/^\d{1,3}(?: \d{3})+$/.test(c) ? 1 : 0; }
        else if (/^\d+$/.test(c) && t[out] === "+" && !/\d/.test(t[out + 1] || "")) { k = abroad(d); b = out + 1; } // "+" printed at the end in a right-to-left line
        else {
          k = form(c, d); const L = c.split(/\D+/).filter(Boolean).map((x) => x.length); if (L.filter((x) => x === 1).length > 2 && !told) k = 0;
          const by = (i > 0 && !/\n/.test(t.slice(g[i - 1].b, g[i].a)) && g[i - 1].b - g[i - 1].a) || 0, af = (j < n - 1 && !sep.includes("\n") && g[j + 1].b - g[j + 1].a) || 0; if (!told && / /.test(c) && !/[(]/.test(c) && (/^0/.test(c) ? by > 1 || af > 2 || (af === 2 && /^\d\d( \d\d){4}$/.test(c)) : by || af)) k = Math.max(0, k - 1);
          if (w < 0) k = L.length === 1 ? (/^[6-9]\d{9}$/.test(d) ? 1 : 0) : k - 1; else if (w === 1 && k === 1) k = 2;
          if (told) k = k ? 2 : i === 0 && len < 16 && !(L.length === 1 && /^(?:19|20)\d{6}$/.test(d)) ? 1.5 : 0;
        }
        if (wrap && !(plus && k === 2) && !(told && k === 2)) continue; if (wrap && picks.some((p) => p.i === i && p.k === 2 && p.j < j)) continue;
        if (k > 0) picks.push({ i, j, k, len, a: s0, b, sure: k > 1, told, plus });
      }
    }
    picks.sort((x, y) => y.k - x.k || y.len - x.len || x.i - y.i); const mine = [];
    for (const p of picks) { if (mine.some((q) => p.a < q.b && q.a < p.b)) continue; mine.push(p); }
    for (const p of mine.sort((x, y) => x.a - y.a)) {
      if (p.sure) { const x = TAIL.exec(t.slice(p.b, p.b + 24)); if (x && !hit(used, p.b, p.b + x[0].length)) p.b += x[0].length; last = p.b; kept = p.told ? 2 : 0; }
      if (strong && !(p.sure && (p.told || p.plus))) continue; res.push({ type: p.sure ? "phone" : "perhaps", label: p.sure ? "Phone number" : "Maybe a phone number", value: t.slice(p.a, p.b), index: p.a });
    }
  }
  return res;
}
const L3 = (c) => /^\d{1,3}(?:[ .]\d{3}){2,}$/.test(c);

/* ---------- Reading a text ---------- */
/** Digits of every script as 0 to 9, odd gaps and dashes as plain ones. Every letter keeps its place. */
const ZERO = [0x660, 0x6f0, 0x7c0, 0x966, 0x9e6, 0xa66, 0xae6, 0xb66, 0xbe6, 0xc66, 0xce6, 0xd66, 0xe50, 0xed0, 0xf20, 0x1040, 0x17e0, 0xff10];
const same = (t) => t.replace(/[\u0660-\u1040\u17e0-\u17e9\uff10-\uff19]/g, (c) => { const n = c.charCodeAt(0), z = ZERO.find((k) => n >= k && n < k + 10); return z ? String(n - z) : c; }).replace(/[\u00a0\u2000-\u200a\u202f\u205f\u3000]/g, " ").replace(/[\u2010-\u2015\u2212\uff0d\u30fc]/g, "-").replace(/\uff0b/g, "+").replace(/\uff08/g, "(").replace(/\uff09/g, ")").replace(/\u2044|\uff0f/g, "/").replace(/\uff1a/g, ":");
function scan(t, hits, pre = "") {
  for (const r of RULES) {
    if (r.type === "phones") { if (/\d{2}/.test(t) || pre) for (const h of phones(t, hits, !r.rest, pre)) hits.push(h); continue; }
    r.re.lastIndex = 0; for (let m; (m = r.re.exec(t)); ) {
      let v = r.g ? m[r.g] : m[0]; const at = m.index + (r.g ? m[0].lastIndexOf(v) : 0);
      if (r.fit) { v = r.fit(v); if (!v) { r.re.lastIndex = m.index + 1; continue; } }
      if (r.ok && !r.ok(v)) { r.re.lastIndex = m.index + 1; continue; }
      if (r.fit) r.re.lastIndex = at + v.length;
      if (!hits.some((h) => at < h.index + h.value.length && h.index < at + v.length)) hits.push({ type: r.type, label: r.label, value: v, index: at });
    }
  }
  return hits;
}
/** Marks that only steer the direction of writing are not seen by the rules. */
const MARKS = /[\u00ad\u200b-\u200f\u202a-\u202e\u2060-\u2069\ufeff]/;
/** Private details in a text: [{type, label, value, index}], in reading order. */
export function detect(text) {
  const all = String(text || ""); let src = all, back = null;
  if (MARKS.test(all)) { back = []; src = ""; for (let i = 0; i < all.length; i++) if (!MARKS.test(all[i])) { back.push(i); src += all[i]; } }
  const t = same(src), hits = scan(t, []);
  // Forms print one letter per box: "A B C D E 1 2 3 4 F". Close the gaps and look again.
  for (const m of t.matchAll(/(?<!\S)\S(?:[ \t]{1,3}\S){7,40}(?!\S)/g)) {
    const at = [], s = [...m[0].matchAll(/\S/g)].map((x) => (at.push(m.index + x.index), x[0])).join("");
    for (const h of scan(s, [], t.slice(Math.max(0, m.index - 60), m.index))) { const a = at[h.index], b = at[h.index + h.value.length - 1] + 1, old = hits.findIndex((x) => a < x.index + x.value.length && x.index < b); if (old >= 0 && hits[old].type === "perhaps" && h.type !== "perhaps") hits.splice(old, 1); else if (old >= 0) continue; hits.push({ ...h, index: a, value: "x".repeat(b - a) }); }
  }
  return hits.map((h) => { const a = back ? back[h.index] : h.index, b = back ? back[h.index + h.value.length - 1] + 1 : h.index + h.value.length; return { ...h, index: a, value: all.slice(a, b) }; }).sort((a, b) => a.index - b.index);
}
/** Finds that may be something else. They are offered, and never marked together with the sure ones. */
export const DOUBT = "perhaps";
/** For the page: what is looked for, in words. Keep it in step with RULES and with the answer in _src/tools.mjs. */
export const LOOKED = [
  ["Contact:", "phone numbers of all countries in their usual forms, short ones only after a word such as Phone, and emails."],
  ["Money:", "card numbers, IBANs, UPI IDs, IFSC, and account numbers that stand after the word account."],
  ["Date of birth:", "only after a word such as born."],
  ["ID and tax numbers:", "US SSN and EIN. UK National Insurance and NHS. Canada SIN. Australia TFN. Brazil CPF. Spain DNI and NIE. Italy codice fiscale. France social security. Germany tax ID and social security. Pakistan CNIC. China resident ID. India PAN, Aadhaar, GSTIN, voter ID and passport. EIN, NHS, SIN and TFN only where their name stands before them."],
  ["Not found by itself:", "names, addresses and numbers in an unusual form. Type them above, or draw a box."],
];
