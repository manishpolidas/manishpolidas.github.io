// Which box of a form wants which of the person's details. Pure functions, no page. Built from words on forms, tested by _src/test-details.mjs.
// A wrong value is worse than an empty box, so a label only matches when every word in it is understood. "Name of the bank officer" has a word too many for any key, and stays empty.
import { valueOf, secret } from "./details.js";

/* ---------- Words ---------- */
const low = (s) => String(s ?? "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f\u093c\u064b-\u0655\u0670\u0640]/g, "").normalize("NFC").replace(/ß/g, "ss").replace(/ı/g, "i").replace(/[أإآ]/g, "ا").replace(/ى/g, "ي").replace(/ة/g, "ه").replace(/[’‘`´]/g, "'");
const pack = (s) => s.trim().split(/\s+/), set = (s) => new Set(pack(s));
/** Words of many languages and short forms -> one plain English word. "to: from from from" */
const SAME = new Map(), W = new Set();
for (const row of `number: no num nr nos nbr numbers numero nummer नंबर नम्बर संख्या क्रमांक नं رقم
name: names nam nombre nome naam नाम اسم
nom: noms
mobile: mob mobil mobiles cell cellular cellphone handy handynummer movil celular portable gsm smartphone mobilnummer मोबाइल मोबाईल جوال موبايل محمول
phone: ph phones tel tele telephone telefon telefono telefone telefonnummer telephonenumber rufnummer फोन दूरभाष هاتف تليفون
email: emails mail courriel correo ईमेल इमेल
address: addr adr addrs addresse adresse anschrift wohnanschrift direccion domicilio endereco indirizzo adresa पता عنوان
surname: lname surnames nachname familienname apellido apellidos cognome sobrenome achternaam उपनाम لقب
firstname: fname forename forenames vorname vornamen prenom prenoms voornaam
middle: mname
birth: born naissance nacimiento nascimento nascita जन्म ميلاد
date: datum fecha data dates तिथि तारीख दिनांक تاريخ
place: lieu lugar luogo स्थान مكان
birthdate: geburtsdatum geburtstag birthday bday जन्मतिथि
birthplace: geburtsort जन्मस्थान
gender: sex geschlecht sexe sexo genero लिंग جنس
city: ville ciudad stadt ort wohnort cidade citta शहर नगर مدينه
village: vill गांव गाव गाँव ग्राम
town: towns pueblo commune
district: dist distt landkreis departement जिला
state: st bundesland provincia estado राज्य प्रदेश محافظه ولايه
country: pays pais land paese देश دوله بلد
nationality: citizenship nationalite nacionalidad staatsangehorigkeit staatsangehoerigkeit staatsburgerschaft nacionalidade राष्ट्रीयता नागरिकता جنسيه
marital: वैवाहिक اجتماعيه
status: स्थिति حاله
familienstand: zivilstand
father: fathers vater vaters pere padre पिता اب
mother: mothers mutter mere madre माता मां माँ ام
husband: husbands ehemann mari marido esposo पति زوج
wife: wives ehefrau epouse esposa पत्नी زوجه
spouse: spouses ehegatte ehepartner conjoint conyuge
guardian: guardians vormund tuteur अभिभावक संरक्षक
parent: parents
occupation: occ beruf profession profesion profissao metier व्यवसाय पेशा مهنه
employer: employers arbeitgeber employeur empleador नियोक्ता
company: companies firma entreprise societe empresa कंपनी شركه
organisation: organization organisations organizations org
school: schule ecole escuela विद्यालय स्कूल
university: universitat universite universidad
bank: banks banque banco बैंक بنك مصرف
branch: filiale agence sucursal शाखा فرع
account: acct accts accnt konto compte cuenta खाता حساب
aadhaar: aadhar adhaar adhar uid uidai आधार
pan: पैन
passport: passeport pasaporte reisepass passnummer पासपोर्ट جواز
licence: license licenses
driving: driver drivers
id: आईडी
seal: stamp cachet stempel मुहर
authorised: authorized authority authorities
code: codigo कोड رمز
pin: पिन
postal: بريدي
postcode: plz postleitzahl cap pincode zip zipcode postalcode पिनकोड
street: str strasse rue calle road rd via rua सड़क شارع
house: haus मकान
housenumber: hausnummer
permanent: perm pmt स्थायी
current: present वर्तमान actuel actuelle actual aktuell aktuelle derzeitige
residential: residence residency resi residing
full: complete completo complet vollstandiger पूरा كامل
age: alter edad आयु उम्र عمر
blood: रक्त
group: grp समूह
month: monat mois mes माह महीना شهر
day: tag jour dia दिन يوم
year: jahr annee ano वर्ष साल سنه
qualification: qualifications योग्यता
education: educational शैक्षिक शैक्षणिक
income: आय
annual: yearly वार्षिक
and: et und y e और एवं
or: ou oder o या
first: 1st اول
applicant: applicants appl antragsteller demandeur solicitante आवेदक प्रार्थी candidate candidates अभ्यर्थी उम्मीदवार
student: students छात्र विद्यार्थी pupil
emergency: urgence notfall emergencia आपातकालीन
contact: contacts संपर्क
nominee: nominees नामांकित नॉमिनी nomination
witness: witnesses गवाह साक्षी temoin zeuge testigo
child: children childs kids kid बच्चे
dependent: dependents dependant dependants
reference: references referee referees
line: ln ligne zeile linea
apartment: apt apartments
building: bldg
signature: sign unterschrift हस्ताक्षर توقيع`.split("\n")) { const [to, from] = row.split(/:\s*/); W.add(to); for (const f of pack(from)) if (!SAME.has(low(f))) SAME.set(low(f), to); }
/** The person the form is about. */
const SELF = set("applicant student customer client employee member patient passenger claimant taxpayer participant subscriber guest visitor traveller traveler resident depositor holder policyholder cardholder proposer insured enrollee registrant me self your my own app cust yourself sender consignor");
/** Someone or something else. A box, heading or group with one of these is never about the person. */
const OTHER = set("nominee witness child son daughter dependent guarantor surety coapplicant coborrower coowner joint reference introducer introduced preparer agent officer supervisor manager principal headmaster teacher doctor physician surgeon dentist attorney lawyer advocate landlord seller vendor buyer beneficiary heir sponsor inviting host minor brother sister sibling family relative kin deceased partner friend signatory authorised seal proxy executor trustee director relation relationship kind kinder enfant enfants hijo hijos receiver recipient consignee addressee");
const KIN = { father: "father", mother: "mother", husband: "spouse", wife: "spouse", spouse: "spouse", guardian: "guardian" };
/** Words that change nothing. */
const SMALL = set("the of a an please enter write fill provide give in is are at as here required mandatory optional legal valid personal primary main exact correct active de del della di du des der die das den la le les l d el los las al का की के को में आपका अपना من في do da"), TITLES = set("mr mrs ms miss mx dr shri smt sri kumari km kum sh herr frau monsieur madame mme sr sra");
const PERM = "permanent", HOME = set("current residential home correspondence communication mailing postal local contact");
/** Joined names in form files: dateofbirth, fathersname, mobileno. */
const VOCAB = set("first last middle full given family name names date of birth father fathers mother mothers husband spouse mobile phone number no num email address id pin code zip postal post account acc bank branch street city state country applicant applicants student nominee line permanent current present home passport licence license driving voter pan card aadhaar aadhar ifsc sort dob gender sex marital status blood group nationality occupation employer company annual income district town village 1 2 3");
const cut = (t) => { if (t.length < 6 || !/^[a-z0-9]+$/.test(t)) return null; const best = [[]]; for (let i = 1; i <= t.length; i++) for (let j = Math.max(0, i - 12); j < i; j++) if (best[j] && VOCAB.has(t.slice(j, i)) && (!best[i] || best[j].length + 1 < best[i].length)) best[i] = [...best[j], t.slice(j, i)]; return best[t.length] || null; };

/* ---------- Which words ask for which key ---------- */
const BAG = new Map(), bag = (a) => [...new Set(a)].sort().join(" ");
/** "x y?": y may be left out. | between ways to say it. */
const say = (k, s) => { for (const w of s.split("|")) { const all = pack(w), must = all.filter((x) => !x.endsWith("?")), may = all.filter((x) => x.endsWith("?")).map((x) => x.slice(0, -1)); for (let m = 0; m < 1 << may.length; m++) BAG.set(bag([...must, ...may.filter((_, i) => m & (1 << i))]), k); } };
for (const [k, s] of Object.entries({
  name: "name full? print?|printed name|full firstname surname|name firstname surname|name firstname middle surname|firstname surname|firstname and surname|firstname middle surname|firstname middle and surname|name first last|name first middle last|name first and last|first and surname|first middle and? surname|name and surname|nom full|nom and firstname|nom firstname|name and? firstname|name surname|name surname and? firstname|name middle surname|surname and other name|name initial first last|name first initial middle last",
  first: "firstname|firstname and? middle|firstname and? middle? initial|firstname and other", middle: "middle name?|middle initial|mi", last: "surname nom?|nom|last|surname or family",
  dob: "dob|birth date|birthdate|date dob|dob birth date", day: "birth day|dob day|birth date day|birthdate day", month: "birth month|dob month|birth date month|birthdate month", year: "birth year|dob year|birth date year|birthdate year", age: "age|age year",
  gender: "gender", birthplace: "birthplace|birth place|birth city|birth place city", nation: "nationality", marital: "marital status?|civil status|civil state|etat civil|familienstand|situation famille|situation familiale", blood: "blood group|blood type|blood group and? rh",
  phone: "phone number?|mobile phone? number?|mobile and? or? phone number?|contact number|contact mobile? phone? number|contact mobile|contact phone|whatsapp mobile? number?|daytime phone number?|mobile 1 number?|phone 1 number?",
  phone2: "alternate mobile? phone? contact? number|alternate mobile|alternate phone|alternative mobile? phone? contact? number|alternative mobile|alternative phone|other phone number?|other mobile number?|other contact number|secondary phone number?|secondary mobile number?|phone 2 number?|mobile 2 number?|landline phone? number?|home phone number?|residential phone number?|additional phone number?",
  email: "email address? id?", address: "address full?|address and? postcode|address with postcode|address with pin code?|address and pin code?|address including postcode",
  line1: "address 1|address line 1|line 1|street address|street name? house? number?|street name? and house? number|street and? housenumber|address number? and? street|address house number and? street|house flat? building|house number? name? building|house number? name? street|flat house? number building|flat? house number? building street|building name? street|address number street apartment and? or? suite number?|street number? apartment|address first line|address house building? street",
  line2: "address 2|address line 2|line 2|area or? landmark|locality landmark|area locality landmark?|landmark|locality|area|address second line|apartment number?|apartment suite unit? number?|suite number?|apartment unit number?|apartment suite unit building floor|colony|locality area sector", line3: "address 3|address line 3|line 3|address third line",
  ifsc: "ifsc code? number? bank?|sort code number?|bank sort code|sortcode|routing number|routing code|bank routing number|aba routing? number|blz|bankleitzahl",
  father: "father name?|father full name|name so|so|do", mother: "mother name?|mother full name", spouse: "spouse name?|husband name?|wife name?|husband or? wife name?|spouse full name|wo", guardian: "guardian name?|guardian full name|co|guardian legal name",
  fh: "father or? husband name?|father or? spouse name?|father mother husband name?|do so wo name?|do so|co do so wo", pg: "parent name?|parent or? guardian name?|father or? guardian name?|father mother or? guardian name?|father or? mother name?",
  sosname: "emergency contact name?|emergency name|emergency contact person name?|emergency contact full name", sosphone: "emergency contact? mobile? phone? number|emergency contact? phone|emergency contact? mobile",
  job: "occupation|job title|job|designation|occupation or? designation|occupation or? job title|job role", company: "employer name?|company name?|employer or? company name?|organisation name?|company organisation name?|employer organisation name?|firm name|school name?|college name?|university name?|institution name?|institute name?|school or? college name?|college university name?|employer school name?|school college university name?|school university name?",
  degree: "highest? education? qualification|highest? education|highest degree|degree|education level|highest education level", income: "annual gross? income|annual salary",
  bankname: "bank name?|bank full name", branch: "branch name?|bank branch name?", account: "bank? account number|account|savings bank? account number|iban account? number?",
  pan: "pan card? number?|permanent account number pan?|tax id number?|tin number?|tax number|tax identification number|taxpayer identification number|social security number ssn?|ssn number?|steuernummer|steueridentifikationsnummer|steuer id|nif|numero fiscal|national insurance number|ni number|nino",
  aadhaar: "aadhaar card? number?|national id card? number?|national identity card? number?|identity card number|dni number?|id card number|national identification number", passport: "passport number?|passport document number|passport سفر number?",
  licence: "driving licence number?", voter: "voter id card? number?|epic number?|voter card number?|voter identity card number|election card number",
})) say(k, s);
/** Any mix of these is one key, as long as a main word is there: "Village / Town / City". */
const MIX = [["city", "city town village municipality", "name or and"], ["district", "district county", "name or and"], ["state", "state province", "region ut union territory territories name or and emirate code"], ["pin", "postcode", "code postal pin number or and"], ["country", "country", "name or and region"]].map(([k, a, b]) => [k, set(a), set(a + " " + b)]);
say("pin", "pin|pin code|pin number|postal code|pin or? postal code|post code"); say("city", "city town or? and? post office|city suburb|suburb|suburb town");
const PLACE = set("city district state pin country"), HOMEKEY = (k) => PLACE.has(k) || /^(line[123]|address)$/.test(k);

/** The order of a date, from DD/MM/YYYY, TT.MM.JJJJ, JJ/MM/AAAA, day/month/year: {o: "dmy", sep, y: 2 or 4, mon: month as word, at: the words}, or {one: "d", at} for a box that wants one part. */
const DAYWORDS = [["d", "day|dia|jour|tag|दिन|يوم"], ["m", "month|mois|mes|monat|माह|महीना|شهر"], ["y", "year|annee|ano|jahr|वर्ष|साल|سنه"]], spelled = new RegExp(`(?<![\\p{L}\\p{M}])(${DAYWORDS.map((x) => x[1]).join("|")})([\\s/.,|-]+)(${DAYWORDS.map((x) => x[1]).join("|")})[\\s/.,|-]+(${DAYWORDS.map((x) => x[1]).join("|")})(?![\\p{L}\\p{M}])`, "u");
function dateShape(s) {
  const sp = spelled.exec(s); if (sp) { const o = [sp[1], sp[3], sp[4]].map((x) => DAYWORDS.find(([, w]) => w.split("|").includes(x))[0]).join(""); if (/^(dmy|mdy|ymd)$/.test(o)) return { o, sep: sp[2].trim()[0]?.replace(/[|,]/, "/") || " ", y: 4, at: sp[0] }; }
  const m = /(?<![\p{L}\p{M}])([dtjmya])\1{0,3}([\s/.,|_:-]*)(?!\1)([dtjmya])\3{0,3}(?:on)?([\s/.,|_:-]*)(?!\3)([dtjmya])\5{0,3}(?![\p{L}\p{M}])/u.exec(s);
  if (m) {
    const a = m[0].replace(/mon/, "mmm").match(/([a-z])\1*/g), fr = /a/.test(m[0]) && /j/.test(m[0]), o = a.map((x) => (x[0] === "m" ? "m" : /[dt]/.test(x[0]) || (x[0] === "j" && fr) ? "d" : "y")).join("");
    if (/^(dmy|mdy|ymd|ydm)$/.test(o) && a.every((x) => x.length > 1)) { const sep = m[2].replace(/\s/g, "") || (m[2] ? " " : ""); return { o, sep: (sep[0] || "").replace(/[|_:]/, "/"), y: a[o.indexOf("y")].length === 2 ? 2 : 4, mon: a[o.indexOf("m")].length === 3, at: m[0] }; }
  }
  const one = /(?<![\p{L}\p{M}])(dd|tt|mm|yyyy|yy|jjjj|aaaa)(?![\p{L}\p{M}])/u.exec(s); return one ? { one: { d: "d", t: "d", m: "m" }[one[1][0]] || "y", at: one[1] } : null;
}
const CAPS = /block\s*(letter|capital)|capital\s*letter|\bcapitals\b|in caps\b|upper\s?case|druckbuchstaben|grossbuchstaben|majuscule|mayusculas/, OFFICE = /\b(for|by) (the )?(office|official|bank|internal|branch|admin\w*|department\w*)( use| only)|(office|official) use|leave (this )?blank|nur fur (den )?dienst|dienstgebrauch|reserve a l|cadre reserve|uso (oficial|interno)|कार्यालय.*(उपयोग|प्रयोग)|للاستعمال الرسمي/;
const HINT = /\((?:[^()]*(?<![\p{L}\p{M}])(?:block|capitals?|letters?|as (?:per|in|on|shown|it|mentioned)|if (?:any|applicable|available|known)|optional|required|mandatory|digits?|compulsory|e\.?g|tick|select|choose|in full|write|please|print|see|note|max|characters?)(?![\p{L}\p{M}])[^()]*)\)/gu;
const words = (s) => s.match(/[\p{L}\p{M}]+|\p{N}+/gu) || [], split = (s) => s.replace(/([a-z])([A-Z])/g, "$1 $2").replace(/([A-Z])([A-Z][a-z])/g, "$1 $2").replace(/_+/g, " ");
const STEP = /^(txt|tb|tbx|txtbx|ddl|cbo|cmb|chk|cb|rb|rbl|lbl|fld|field|input|str|frm|textfield|textbox|dropdown|combobox|checkbox|radio|value|val|text|fill|box)$/, OUTER = /^(form\d*|#?subform\d*|topmost\w*|page\d*|#.*|body|main|root)$/i;
/** Text -> plain words. A name from inside the file, such as form1[0].txtFName[0], is taken apart first. */
function plain(raw) {
  let s = raw.trim(), path = []; const machine = (!/\s/.test(s) && /[a-z][A-Z]|[_[\]]|[A-Za-z]\d|^[a-z]+$|\w\w\.\w\w/.test(s)) || /^(Txt|Ddl|Cbo|Chk|Rb|Tb|Lbl|Fld) /.test(s);
  if (machine && !/\s/.test(s)) { path = s.split(/\.(?=[#\w])/).map((x) => x.replace(/\[\d+\]/g, "")); s = path.pop(); path = path.filter((x) => !OUTER.test(x)); }
  s = low(split(s.replace(/whatsapp/gi, "whatsapp").replace(/&/g, " and ").replace(/\b[nN][°º]/g, " number "))); const all = s, fmt = dateShape(s), caps = CAPS.test(s), ten = /\b(\d\d?)[ -]?digits?\b/.exec(s); if (fmt?.o) s = s.replace(fmt.at, " ");
  s = s.replace(/^\s*(please )?type (your|the|in)\b/, " ").replace(/\((?:male|female|others?|transgender|m|f|o|t|w|d|h|[\s/,|])+\)|\((?:rs|inr|usd|eur|gbp|₹|\$|€|£)\.?\)/g, " ").replace(HINT, " ").replace(/\b(in|with|en) (block|capital|druckbuchstaben|grossbuchstaben|lettres majuscules|majuscules|mayusculas)\b.*$/, " ").replace(/\b(block|capital) letters?\b|\b(block )?capitals\b|\bin caps\b/g, " ").replace(/[,\s]*\bas (per|in|on|shown|mentioned|given|it appears|printed|appearing)\b.*$/, " ").replace(/\bif (any|applicable|available|known)\b/g, " ").replace(/\b\d\d?[ -]digits?\b/g, " ").replace(/\((s|e|en|er)\)/g, "").replace(/\bin full\b/, " full ");
  s = s.replace(/^\s*(?:\(?(?:\d{1,2}|[a-z]|[ivx]{1,4})[.)](?![a-z])|\(\d{1,2}\)|\d{1,2}(?=\s+\p{L}))\s*/u, " ");
  s = s.replace(/\bs\s*\/\s*d\s*\/\s*w\s*\/?\s*of?\b/g, " so do wo ").replace(/\b([sdwc])\s*\/\s*o\b/g, " $1o ").replace(/\b(son|daughter)(\s*\/\s*daughter)? of\b/g, " so ").replace(/\bwife of\b/g, " wo ").replace(/\bcare of\b/g, " co ").replace(/\ba\s*\/\s*c\b/g, " account ").replace(/\be[\s-]?mails?\b/g, " email ").replace(/ई[\s-]*मेल/g, " email ").replace(/(ال)?بريد\s+(ال)?[ا]?لكتروني/g, " email ").replace(/correo electronico/g, " email ").replace(/\bco[\s-]?(applicant|borrower|owner)s?\b/g, " co$1 ").replace(/\b(second|2nd|third|3rd|other|additional) (applicant|holder|passenger|member|person)\b/g, " coapplicant ").replace(/\b([a-z])\.\s?([a-z])\.?(?:\s?([a-z])\.)?(?=\s|$)/g, "$1$2$3").replace(/'s\b/g, "").replace(/'/g, " ");
  s = s.replace(/\b(first|given|fore|christian)[\s-]?names?\b/g, " firstname ").replace(/\b(last|family|sur)[\s-]?names?\b/g, " surname ").replace(/(ال)?اسم العا[ئي]له/g, " surname ").replace(/(ال)?اسم الاول/g, " firstname ").replace(/nom de famille/g, " surname ").replace(/\bf name\b/g, " firstname ").replace(/\bl name\b/g, " surname ").replace(/\bm name\b/g, " middle name ").replace(/\bnext of kin\b/g, " kin ").replace(/\bvor-? ?und (nachname|zuname)n?\b/g, " firstname and surname ").replace(/\bkontonummer\b/g, " account number ").replace(/\bdl\b/g, " driving licence ").replace(/\bfor (all )?(letters?|correspondence|communications?|mailing|contact|post)\b/g, " mailing ");
  return { s, all, machine, path, fmt, caps, digits: ten ? +ten[1] : 0 };
}
const norm = (t) => {
  if (SAME.has(t)) return [SAME.get(t)]; if (W.has(t)) return [t]; if (/^\d+$/.test(t)) return [String(+t)]; if (/^[\u0600-\u06ff]/.test(t)) { const b = t.replace(/^(وال|ال|لل)/, ""); return [SAME.get(b) || b]; }
  const one = t.length > 4 && t.endsWith("s") ? t.slice(0, -1) : t; if (SAME.has(one)) return [SAME.get(one)]; if (W.has(one) || OTHER.has(one) || SELF.has(one)) return [one];
  const c = cut(t); return c && c.length > 1 ? c.filter((x) => x !== "of").map((x) => (x === "acc" ? "account" : SAME.get(x) || x)) : [t];
};

const seen = new Map();
/** Everything a label says: {k: key or "", w: words, self, other, kin, sos, perm, home, n, fmt, caps, soft, combo ...}. Kept, as forms ask the same again and again. */
function ask(raw) { const key = String(raw ?? ""); let r = seen.get(key); if (!r) { if (seen.size > 4000) seen.clear(); seen.set(key, (r = key.length > 220 ? { k: "", w: [], far: true } : read(key))); } return r; }
const keyOf = (a) => { if (!a.length) return ""; const h = BAG.get(bag(a)); if (h) return h; const m = MIX.find(([, core, may]) => a.some((t) => core.has(t)) && a.every((t) => may.has(t))); return m ? m[0] : ""; };
/** A plain key below the heading of someone else: Name under "Father" is the father's name. */
const under = (who, k) => (who === "sos" ? { name: "sosname", phone: "sosphone" }[k] || "" : KIN[who] && k === "name" ? KIN[who] : "");
function read(raw, deep) {
  const p = plain(raw), flatName = (x, i, w) => (x === "name" && /^(first|given|last|family)$/.test(w[i - 1]) ? [] : /^(first|given)$/.test(x) && w[i + 1] === "name" ? ["firstname"] : /^(last|family)$/.test(x) && w[i + 1] === "name" ? ["surname"] : [x]); let w = words(p.s).flatMap(norm).flatMap(flatName);
  if (p.machine) { while (w.length > 1 && STEP.test(w[0])) w.shift(); while (w.length > 1 && STEP.test(w.at(-1))) w.pop(); } if (p.fmt?.one) w = w.map((x) => (x === p.fmt.at ? { d: "day", m: "month", y: "year" }[p.fmt.one] : x));
  const all = new Set(w), out = { k: "", w, fmt: p.fmt, caps: p.caps, digits: p.digits, office: OFFICE.test(p.all), odd: /\bif (different|not)\b|\bother than\b|\bprevious\b|\bformer\b/.test(p.s) }, low1 = p.all;
  for (const x of p.path) for (const t of words(low(split(x))).flatMap(norm)) { if (OTHER.has(t) || t === "emergency") out.up = t; if (KIN[t]) out.up = KIN[t]; if (t === PERM) out.perm = true; if (SELF.has(t)) out.self = true; }
  for (const t of w) { if (OTHER.has(t)) out.other = true; if (KIN[t]) out.kin = KIN[t]; } if (all.has("so") || (all.has("do") && w.length < 4)) out.kin = "father"; if (all.has("wo")) out.kin = "spouse"; if (all.has("emergency")) out.sos = true; if (all.has("number") && w.length < 5 && (all.has("house") || all.has("flat") || all.has("door")) || all.has("housenumber")) out.houseNo = !all.has("street");
  if (out.office || out.odd) return out;
  let b = w.filter((t) => { if (SELF.has(t) && w.length > 1) { out.self = true; return false; } return !SMALL.has(t) || (t === "do" && out.kin); }); const conf = /^(confirm|retype|reenter|repeat|verify|re)$/;
  if (b.length > 1 && b.some((t) => conf.test(t))) { out.confirm = true; b = b.filter((t) => !conf.test(t)); } if (all.has("holder") && all.has("account")) { out.soft = true; b = b.filter((t) => t !== "account" && t !== "bank"); if (!b.length) b = ["name"]; } if (all.has("name") || all.has("firstname") || all.has("surname")) b = b.filter((t) => !TITLES.has(t));
  out.k = keyOf(b); if (!out.k && b.length > 1 && b.includes("nom")) { b = b.map((t) => (t === "nom" ? "name" : t)); out.k = keyOf(b); } // nom du père
  if (!out.k) { const perm = b.includes(PERM), c = b.filter((t) => t !== PERM && !HOME.has(t)), k = keyOf(c); if (c.length < b.length && (HOMEKEY(k) || (!perm && b.includes("current") && /^(job|company|name|email|nation|phone)$/.test(k)))) { out.k = k; if (perm) out.perm = true; else out.home = true; } } // which address, or the current job
  if (!out.k && b.length > 1) for (const [t, c] of [[b.at(-1), b.slice(0, -1)], [b[0], b.slice(1)]]) { const k = /^\d$/.test(t) && keyOf(c); if (k && !out.k) { out.k = k; out.n = +t; } } // Employer 1, Passenger 2
  if (!out.k && b.length < 10) { // City, State, ZIP in one box
    const c = b.filter((t) => t !== "and" && t !== "or"), run = []; let i = 0; while (i < c.length) { let hit = 0; for (let j = Math.min(c.length, i + 3); j > i && !hit; j--) { const k = keyOf(c.slice(i, j)); if (PLACE.has(k)) { hit = j; if (!run.includes(k)) run.push(k); } } if (!hit) break; i = hit; }
    if (i >= c.length && run.length > 1) { out.k = run[0]; out.combo = run; }
  }
  if (!out.k && !deep && !out.other) { // The same thing in two languages: "Name / नाम". All known parts have to agree.
    const two = /\p{Script=Latin}{2}/u.test(raw) && /[^\p{Script=Latin}\p{Script=Common}\p{Script=Inherited}]/u.test(raw), parts = two ? [raw.replace(/[^\p{Script=Latin}\d\s/()'.,:-]+/gu, " "), raw.replace(/\p{Script=Latin}+/gu, " ")] : raw.split(/[/|()\n:\u2013\u2014]| - /).filter((x) => /\p{L}/u.test(x)), got = parts.length > 1 ? parts.map((x) => read(x.trim(), true)) : [], g = got.find((x) => x.k);
    if (g && got.every((x) => (x.k ? x.k === g.k : two)) && !got.some((x) => x.other || x.office || (x.kin && x.kin !== g.kin))) return { ...g, caps: p.caps, fmt: out.fmt || g.fmt, self: out.self || g.self };
  }
  const have = (t) => b.includes(t), at = (...t) => Math.min(...t.map((x) => (have(x) ? b.indexOf(x) : 99)));
  if (out.k === "name") { const l = at("surname", "last", "nom"), f = at("firstname", "first"); if (l < f && f < 99) out.lastFirst = have("and") || (have("nom") && !low1.includes(",")) ? " " : ", "; if (b.length < 4 && have("name") && have("firstname") && !have("surname") && b[0] === "name") out.lastFirst = ", "; if (b.length === 1) out.bare = true; if (have("print") || have("printed")) out.self = true; }
  if (out.k === "last" && b.includes("nom")) { if (out.self) { out.k = "name"; out.soft = true; } else out.nom = true; }
  if (out.k === "first") { out.withInitial = have("initial"); out.withMiddle = !out.withInitial && (have("middle") || /names|\(s\)|prenoms|vornamen/.test(low1)); } if (out.k === "middle") out.initial = have("initial") || have("mi");
  if (out.k === "age" && /\bas (on|at|of)\b/.test(low1)) out.k = ""; if (!out.k && have("gender") && b.length > 2 && b.every((t) => t === "gender" || t === "or" || Object.values(GEN).some((g) => g.has(t)))) out.k = "gender"; // age on another day, "Gender: male / female"
  if (out.k === "company") out.school = b.some((t) => /^(school|college|university|institut)/.test(t)) && !have("employer");
  if (out.k === "pan") out.id = have("pan") || have(PERM) ? "pan" : have("ssn") || have("social") ? "ssn" : have("insurance") || have("ni") || have("nino") ? "nino" : "tax"; if (out.k === "aadhaar") out.id = have("aadhaar") ? "aadhaar" : "nid";
  if (out.k === "ifsc") out.id = have("ifsc") ? "ifsc" : have("sort") || have("sortcode") ? "sort" : have("blz") || have("bankleitzahl") ? "blz" : "aba"; if (out.k === "account" && have("iban")) out.id = "iban";
  if ((out.k === "phone2" && (have("home") || have("landline") || have("residential"))) || (out.k === "degree" && b.length === 1) || (out.k === "line2" && have("apartment"))) out.soft = true;
  if (out.k === "job" && have("designation")) out.rank = true;
  if (out.k === "dob" && p.fmt?.one) out.k = { d: "day", m: "month", y: "year" }[p.fmt.one];
  if (out.up && out.k) out.k = under(out.up === "emergency" ? "sos" : out.up, out.k);
  return out;
}
/** One label -> the key it asks for, or "". "Designation" gives nothing: on real forms it is that of the officer who signs. For labels printed on a page and for boxes typed by hand. Also day, month, year, age, address, paddress and pline1 and so on, which valueOf() knows. */
export function keyFor(label) { const a = ask(label); return !a.k || a.rank || a.n > 1 || a.combo || a.k === "line3" ? "" : a.k === "fh" ? "father" : a.k === "pg" ? "guardian" : a.perm && HOMEKEY(a.k) ? "p" + a.k : a.k; }
/** How one printed label wants its value, for Edit PDF: match() for one box. Returns {k, v, sure} or null. */
export function valueFor(label, person, more) { return match([{ id: 1, name: "", k: "text", ...more, label }], person).get(1) || null; }

/* ---------- Options ---------- */
const sets = (o) => Object.fromEntries(Object.entries(o).map(([k, v]) => [k, set(low(v))])), NEARLY = set("divers d x transgender third nonbinary binary diverse trans");
const GEN = sets({ Female: "female f woman women girl weiblich w femme feminin feminine mujer femenino feminino fem महिला स्त्री انثي", Male: "male m man men boy mannlich maennlich homme h masculin masculine hombre masculino masc पुरुष ذكر", Other: "other others o autre otro अन्य" }), MAR = sets({ Single: "single unmarried s ledig celibataire soltero soltera bachelor spinster अविवाहित اعزب", Married: "married m verheiratet marie mariee casado casada विवाहित متزوج", Divorced: "divorced d geschieden divorce divorcee divorciado divorciada तलाकशुदा مطلق", Widowed: "widowed widow widower w verwitwet veuf veuve viudo viuda विधवा विधुर ارمل" });
const partsOf = (o) => low(o).replace(/\((er|e|r)\)/g, "").replace(/\bnever married\b/g, "single").split(/[/|(),]|\s-\s/).map((x) => x.trim().replace(/\.$/, "")).filter(Boolean), flat = (s) => low(s).replace(/&/g, " and ").replace(/[^\p{L}\p{M}\p{N}]+/gu, " ").trim();
const STATES = { US: "AL Alabama,AK Alaska,AZ Arizona,AR Arkansas,CA California,CO Colorado,CT Connecticut,DE Delaware,DC District of Columbia,FL Florida,GA Georgia,HI Hawaii,ID Idaho,IL Illinois,IN Indiana,IA Iowa,KS Kansas,KY Kentucky,LA Louisiana,ME Maine,MD Maryland,MA Massachusetts,MI Michigan,MN Minnesota,MS Mississippi,MO Missouri,MT Montana,NE Nebraska,NV Nevada,NH New Hampshire,NJ New Jersey,NM New Mexico,NY New York,NC North Carolina,ND North Dakota,OH Ohio,OK Oklahoma,OR Oregon,PA Pennsylvania,PR Puerto Rico,RI Rhode Island,SC South Carolina,SD South Dakota,TN Tennessee,TX Texas,UT Utah,VT Vermont,VA Virginia,WA Washington,WV West Virginia,WI Wisconsin,WY Wyoming", IN: "AN Andaman and Nicobar Islands=Andaman and Nicobar,AP Andhra Pradesh,AR Arunachal Pradesh,AS Assam,BR Bihar,CH Chandigarh,CG Chhattisgarh=Chattisgarh,DD Dadra and Nagar Haveli and Daman and Diu,DL Delhi=New Delhi=NCT of Delhi=Delhi NCT=National Capital Territory of Delhi,GA Goa,GJ Gujarat,HR Haryana,HP Himachal Pradesh,JK Jammu and Kashmir,JH Jharkhand,KA Karnataka,KL Kerala,LA Ladakh,LD Lakshadweep,MP Madhya Pradesh,MH Maharashtra,MN Manipur,ML Meghalaya,MZ Mizoram,NL Nagaland,OD Odisha=Orissa,PY Puducherry=Pondicherry,PB Punjab,RJ Rajasthan,SK Sikkim,TN Tamil Nadu=Tamilnadu,TS Telangana=Telengana,TR Tripura,UP Uttar Pradesh,UK Uttarakhand=Uttaranchal,WB West Bengal", CA: "AB Alberta,BC British Columbia,MB Manitoba,NB New Brunswick,NL Newfoundland and Labrador,NS Nova Scotia,NT Northwest Territories,NU Nunavut,ON Ontario,PE Prince Edward Island,QC Quebec,SK Saskatchewan,YT Yukon", AU: "ACT Australian Capital Territory,NSW New South Wales,NT Northern Territory,QLD Queensland,SA South Australia,TAS Tasmania,VIC Victoria,WA Western Australia" }, byState = new Map();
for (const [c, s] of Object.entries(STATES)) for (const x of s.split(",")) { const [, code, rest] = /^(\S+) (.*)$/.exec(x), names = rest.split("=").map(flat), it = { c, code, names }; for (const n of names) byState.set(n, it); byState.set(c + ":" + code.toLowerCase(), it); }
const stateOf = (v, land) => byState.get(flat(v)) || (land && byState.get(land + ":" + low(v).trim())) || null;
const ISO3 = "USA US,GBR GB,IND IN,ARE AE,DEU DE,FRA FR,ESP ES,ITA IT,CAN CA,AUS AU,NZL NZ,PAK PK,BGD BD,NPL NP,LKA LK,CHN CN,JPN JP,SGP SG,MYS MY,SAU SA,QAT QA,OMN OM,KWT KW,BHR BH,ZAF ZA,NGA NG,KEN KE,BRA BR,MEX MX,IRL IE,NLD NL,BEL BE,CHE CH,AUT AT,PRT PT,POL PL,SWE SE,NOR NO,DNK DK,FIN FI,EGY EG,TUR TR,IDN ID,PHL PH,THA TH,VNM VN,KOR KR,RUS RU,UKR UA,GRC GR,ISR IL".split(","), ALSO = "US united states of america,US u s a,US u s,US usa,US america,GB uk,GB u k,GB great britain,GB england,GB britain,GB united kingdom of great britain and northern ireland,AE uae,AE u a e,IN bharat,IN republic of india,IN भारत,RU russian federation,TR turkey,CZ czech republic,KR republic of korea,KR south korea,VN viet nam,NL holland,CI ivory coast,MM burma,AE الامارات".split(",");
const folk = new Map("IN indian,US american,GB british,PK pakistani,BD bangladeshi,NP nepali,NP nepalese,LK sri lankan,CA canadian,AU australian,NZ new zealander,IE irish,DE german,DE deutsch,FR french,FR francaise,FR francais,ES spanish,ES espanola,ES espanol,IT italian,PT portuguese,NL dutch,BE belgian,CH swiss,AT austrian,PL polish,SE swedish,NO norwegian,DK danish,FI finnish,RU russian,UA ukrainian,TR turkish,GR greek,CN chinese,JP japanese,KR south korean,SG singaporean,MY malaysian,ID indonesian,PH filipino,TH thai,VN vietnamese,AE emirati,SA saudi,EG egyptian,IL israeli,ZA south african,NG nigerian,KE kenyan,GH ghanaian,BR brazilian,MX mexican,AR argentine,CO colombian".split(",").map((x) => [x.slice(3), x.slice(0, 2)]));
let lands = null; const OLD = set("EU EZ UN XA XB QO ZZ UK AN YU SU TP DD FX BU CS NT VD YD ZR RH HV NH CT FQ JT MI NQ PC PU PZ WK");
/** Country name, in four languages, or three letters -> two letters. The list is built when first needed. */
function flag(x) {
  if (!lands) { lands = new Map(); const A = [..."ABCDEFGHIJKLMNOPQRSTUVWXYZ"]; for (const l of ["en", "de", "fr", "es"]) try { const d = new Intl.DisplayNames([l], { type: "region", fallback: "none" }); for (const a of A) for (const b of A) { const n = !OLD.has(a + b) && d.of(a + b); if (n && !lands.has(flat(n))) lands.set(flat(n), a + b); } } catch {} for (const x of ALSO) lands.set(flat(x.slice(3)), x.slice(0, 2)); for (const x of ISO3) lands.set(x.slice(0, 3).toLowerCase(), x.slice(4)); }
  return lands.get(flat(x)) || "";
}
const BLOOD = (s) => { const m = /^(ab|a|b|o|0)\s*\(?\s*(?:rh)?\s*d?\s*(\+|-|–|−|pos|neg)/.exec(low(s).trim()); return m ? m[1].replace("0", "o") + (/^[+p]/.test(m[2]) ? "+" : "-") : ""; };
const MONTHS = pack("january february march april may june july august september october november december");
/** The option that means v: {v, sure} or null. When two could be it, none is. */
function pick(k, v, opts, land) {
  const one = (fn, sure = true) => { const h = opts.filter(fn); return h.length === 1 ? { v: h[0], sure } : null; }, kind = k.replace(/^p(?=(state|country|city|district|pin)$)/, "");
  if (kind === "gender" || kind === "marital") {
    const T = kind === "gender" ? GEN : MAR, mine = T[v], short = opts.filter((o) => o.trim().length === 1).map(low); if (!mine) return null; const hit = (o) => partsOf(o).some((x) => mine.has(x) && (x.length > 1 || o.trim().length === 1 || partsOf(o).length > 1));
    if (kind === "gender" && short.includes("h") && short.includes("m")) return one((o) => low(o).trim() === { Male: "h", Female: "m" }[v], false); // homme, or hombre and mujer
    if (kind === "gender" && v === "Other") return one(hit) || one((o) => words(low(o)).some((x) => NEARLY.has(x)), false);
    return one(hit, opts.filter((o) => partsOf(o).some((x) => Object.values(T).some((t) => t.has(x)))).length > 1);
  }
  if (kind === "blood") { const b = BLOOD(v); return b ? one((o) => BLOOD(o) === b) : null; }
  const same = opts.includes(v) ? { v, sure: true } : one((o) => flat(o) && flat(o) === flat(v)); if (same) return same;
  if (kind === "country" || kind === "nation") { const c = flag(v) || folk.get(flat(v)); if (!c) return null; const of = (o) => (/^[A-Z]{2}$/.test(o.trim()) ? o.trim().replace("UK", "GB") : flag(o) || flag(o.replace(/\(.*\)|\s[-–].*$/g, "")) || folk.get(flat(o)) || ""); return one((o) => of(o) === c); }
  if (kind === "state") { const s = stateOf(v, land); if (!s) return null; const codes = opts.filter((o) => /^[A-Z]{2,3}$/.test(o.trim())), ours = codes.length > 3 && codes.every((o) => byState.has(s.c + ":" + o.trim().toLowerCase())); return one((o) => s.names.includes(flat(o))) || one((o) => o.split(/[/|(),]|\s[-–]\s/).some((x) => s.names.includes(flat(x)))) || (ours ? one((o) => o.trim() === s.code, s.c === land) : null); }
  if (kind === "month") return one((o) => /^\s*\d+\s*$/.test(o) && +o === +v) || one((o) => { const x = flat(o).replace(/^\d+ /, ""); return x.length > 2 && MONTHS[v - 1].startsWith(x); });
  return kind === "day" || kind === "age" ? one((o) => /^\s*\d+\s*$/.test(o) && +o === +v) : null;
}

/* ---------- Values that fit ---------- */
const CC = /^(1|7|2[07]|3[0-469]|4[013-9]|5[1-8]|6[0-6]|8[1246]|9[0-58]|\d{3})/, ZERO = set("44 49 33 61 31 32 41 43 46 27 81 82 971 966 92 880"), tight = (s) => s.replace(/[\s-]/g, "");
/** Phone: as typed, +919876543210, without the country code, the code. */
function phoneParts(t, land) {
  let d = t.replace(/\D/g, ""), code = "", nat = d; const plus = /^\s*(\+|00)/.test(t);
  if (plus) { d = d.replace(/^00/, ""); code = CC.exec(d)?.[0] || ""; nat = d.slice(code.length); if (code !== "39") nat = nat.replace(/^0/, ""); } else if (land === "IN" && d.length === 12 && d.startsWith("91")) { code = "91"; nat = d.slice(2); } else if ((land === "IN" && d.length === 11 && d[0] === "0") || (land === "US" && d.length === 11 && d[0] === "1")) nat = d.slice(1);
  return { typed: t.trim(), plus: plus ? "+" + code + nat : d, nat, code, long: code + nat };
}
function dateValue(m, f, b, max) {
  const mon = f.mon ? MONTHS[m[2] - 1].slice(0, 3).replace(/^./, (c) => c.toUpperCase()) : m[2], make = (y, sep) => [...f.o].map((c) => (c === "y" ? m[1].slice(-y) : c === "m" ? mon : m[3])).join(sep), tries = [];
  if (b.comb && max === 8 && f.y === 4) tries.push(make(4, "")); tries.push(make(f.y, f.sep), make(4, "")); if (max === 6 || f.y === 2) tries.push(make(2, "")); return tries.find((s) => !max || s.length <= max) || "";
}
const SHAPE = { pan: /^[A-Z]{5}\d{4}[A-Z]$/i, ssn: /^\d{9}$/, nino: /^[A-Z]{2}\d{6}[A-Z]$/i, aadhaar: /^\d{12}$/, ifsc: /^[A-Z]{4}0[A-Z0-9]{6}$/i, sort: /^\d{6}$/, aba: /^\d{9}$/, blz: /^\d{8}$/, iban: /^[A-Z]{2}\d\d[A-Z0-9]{10,30}$/i };
/** A number of the right kind, or "": a PAN never goes in a box for a social security number. */
function idValue(p, k, a) { const own = valueOf(p, k), like = SHAPE[a.id]; if (!like || like.test(tight(own))) return own; const v = a.id === "ssn" || a.id === "nino" ? valueOf(p, "aadhaar") : ""; return like.test(tight(v)) ? v : ""; }

/* ---------- The whole form ---------- */
const BODY = set("name first middle last dob day month year age gender birthplace nation marital blood phone phone2 email father mother spouse guardian fh pg pan aadhaar passport licence voter job company degree income"), REACH = /^(phone2?|email)$/, VAGUE = /^(text|textfield|field|box|undefined|untitled|f\d*|fill|input|t|tf|topmost|page|c\d*|\d+)$/, NAMES = /^(name|first|last|dob|day|month|year|phone2?|fh|pg|father|spouse)$/;
const HEAD = /\b(details?|particulars?|informations?|section|part|declaration|angaben|daten|coordonnees|renseignements|datos)\b|विवरण|जानकारी/, TITLE = /\b(form|application|formular|formulaire|formulario|antrag|agreement|certificate)\b/;
/** What a heading, or the label of the box before, says about the boxes after it. who: self, other, office, sos, bank, work, a relative, or wed (after a box about the husband or wife). soft: only a guess from a label. */
function heading(st, text, isBox) {
  const a = ask(text), w = a.w, t = low(text); if (!w.length && !a.office) return; if (!isBox && !a.k && CAPS.test(t)) st.caps = true;
  if (a.office) { Object.assign(st, { who: "office", soft: false, addr: "", stale: false }); return; }
  if (isBox && w.includes("signature") && w.length < 5) st.sign = 4; if (/^(dob|day|month|year)$/.test(a.k)) st.dob = 3; else if (a.k || a.other) st.dob = 0; else if (st.dob) st.dob--;
  const is = (...x) => x.some((y) => w.includes(y)), hard = !isBox && (HEAD.test(t) || w.length < 4), go = (who, soft) => isBox && soft && st.who === who && !st.stale ? 0 : Object.assign(st, { who, soft: !!soft, addr: "", stale: false });
  if (w.length > 7 || TITLE.test(t) || is("relationship", "relation")) return; if (a.sos) return void go("sos", isBox); if (a.other && a.kin !== "spouse") return void go("other", isBox);
  if (a.kin) { if (isBox) { if (a.kin === "spouse" && !a.k) go("wed", true); else st.kin = a.k || is("name") ? 2 : 4; } else if (!is("name", "so", "do", "wo", "co")) go(a.kin, false); return; }
  if (HOMEKEY(a.k) || is("address")) {
    if (is("office", "work", "business", "company", "employer", "bank", "branch", "school", "college", "billing", "previous")) { st.addr = "x"; return; } if (a.perm || is(PERM)) st.addr = "p"; else if (a.home || (is("address") && !(isBox && st.addr === "p"))) st.addr = "h";
    if (!isBox && is("address") && (/details/.test(t) || text === text.toUpperCase())) { st.who = "self"; st.soft = false; } return;
  }
  if (is("employer", "company", "organisation", "employment", "school", "college", "university", "education", "experience") && (!isBox || a.k === "company")) return void go("work", isBox); if (is("bank", "debit") && !/^(account|ifsc)$/.test(a.k) && (!isBox || a.k === "bankname")) return void go("bank", isBox || !hard);
  if (a.self || is("personal", "general", "basic", "about", "you") || SELF.has(w[0])) { if (!isBox || a.self) go("self"); return; }
  if (!isBox && !a.k && (HEAD.test(t) || (text === text.toUpperCase() && /\p{Lu}/u.test(text)))) go("self");
}

/** boxes: [{id, label, name, k: "text"|"check"|"radio"|"drop"|"list", opts, max, comb, multi, page, near}] in reading order -> Map(id -> {k: key in details.js, v: the value ready to type, or true for a tick, sure: true|false})
 *  near: {here: [words printed for this box, nearest first], head: "the section heading above"}. A list works too: labels of boxes before it are found and left out, the last of the rest is the heading.
 *  tip: false when label was only made from the name inside the file, which the person does not see.
 *  k can also be day, month, year, age, address, paddress, or the k of a line the person named (own). */
export function match(boxes, person) {
  const out = new Map(); if (!person || !Array.isArray(boxes) || !boxes.length) return out;
  const p = { ...person, f: person.f || {}, own: person.own || [] }, list = [], st = { who: "self", soft: false, addr: "", dob: 0, kin: 0, stale: false, caps: false }, own = new Map(p.own.filter((x) => x.v && /\p{L}/u.test(x.t)).map((x) => [bag(words(low(x.t))), x])); let head = null, page = null, order = null, clash = false, wants = false, names = 0;
  const nearOf = (b, i) => { const n = b.near; if (n && typeof n === "object" && !Array.isArray(n)) return { here: [].concat(n.here || []).map(String), head: String(n.head || "") }; const old = new Set(boxes.slice(Math.max(0, i - 8), i).map((x) => String(x.label))), l = [].concat(n || []).map(String).filter((x) => x && !old.has(x)), h = l.length && (HEAD.test(low(l.at(-1))) || !ask(l.at(-1)).k || HOMEKEY(ask(l.at(-1)).k) || /^(sosname|bankname|company)$/.test(ask(l.at(-1)).k)) ? l.pop() : ""; return { here: l, head: h }; };
  const near = boxes.map(nearOf), main = (b) => ask(b.label || b.name), w0 = (s) => ask(s).w.length;
  // A name with a "Relationship" box close after it belongs to someone else.
  const kinAt = new Set(); boxes.forEach((b, i) => { if (main(b).w.some((t) => t === "relationship" || t === "relation")) for (let j = i - 1; j >= Math.max(0, i - 4) && boxes[j].page === b.page; j--) if (main(boxes[j]).k === "name") { kinAt.add(j); break; } });
  // Signature, name, designation, seal: the block of whoever signs for an office. The boxes around are theirs.
  const signs = (s) => ask(s).w.some((t) => t === "signature" || t === "seal" || t === "signed" || t === "authorised" || t === "principal" || t === "officer"), signAt = new Set(), rankAt = new Set();
  boxes.forEach((b, i) => { if (!main(b).rank) return; const by = []; for (let j = Math.max(0, i - 4); j <= i + 4; j++) if (boxes[j]?.page === b.page) by.push(j); const hot = by.some((j) => signs(boxes[j].label || boxes[j].name)) || signs(near[i].head); for (const j of by) if (near[j].head === near[i].head) { if (hot) signAt.add(j); else if (j > i - 3 && j < i + 3 && (j > i || main(boxes[j]).k === "name")) rankAt.add(j); } });
  boxes.forEach((b, i) => {
    if (b.page !== page) { if (page !== null) { st.stale = st.who !== "self"; st.addr = ""; } page = b.page; } const { here, head: h } = near[i]; if (h && h !== head) { heading(st, h, false); head = h; }
    const label = String(b.label || ""), name = String(b.name || ""), first = ask(label), c = name && name !== label ? ask(name) : first, made = c === first || (!c.up && bag(first.w) === bag(c.w)), vague = !first.k && first.w.every((t) => VAGUE.test(t)), beside = here[0] && here[0] !== label && (i === 0 || (here[0] !== boxes[i - 1].label && here[0] !== near[i - 1].here[0])) ? ask(here[0]) : null;
    let a = first, sure = true, k; const it = { i, b, a, self: first.self || c.self || !!beside?.self };
    // The label comes first. The name inside the file helps when the label says nothing, and warns when it speaks of something else.
    if (c.up) a = c; else if (!a.k && c.k && !a.other && !a.office && !a.odd && !a.kin) { a = { ...c, caps: a.caps || c.caps, fmt: a.fmt || c.fmt }; if (!vague && !made) sure = false; }
    else if (a.k && c.k && c.k !== a.k && !made && !(HOMEKEY(a.k) && HOMEKEY(c.k)) && !(NAMES.test(a.k) && NAMES.test(c.k))) sure = false; if (a.k && c.perm && HOMEKEY(a.k)) a = { ...a, perm: true };
    if (!a.k && vague && beside?.k && b.k !== "check") { a = beside; sure = false; } k = a.k; it.a = a;
    const whole = /^(sos|father|mother|spouse|guardian|bankname|branch|account|ifsc|company|fh|pg)/.test(k); for (const o of [!made && c, beside]) if (o && k && !whole && !a.up) { if (o.other || o.office) k = o.sos ? under("sos", k) : ""; else if (o.sos) k = under("sos", k) || ""; else if (o.kin) k = under(o.kin, k); } if (/^(off|office)_/i.test(name)) k = "";
    if (k && !it.self && (signAt.has(i) || (signs(h) && w0(h) < 4) || here.some(signs)) && (BODY.has(k) || HOMEKEY(k))) k = ""; else if (k && a.rank) sure = false; else if (rankAt.has(i) && !it.self && /^(name|phone2?|email)$/.test(k)) { if (names && k === "name") k = ""; else sure = false; }
    if (kinAt.has(i) && k === "name" && !it.self && st.who !== "sos" && !KIN[st.who]) { if (names) { k = ""; st.who = "other"; st.soft = true; } else sure = false; }
    if (!k && st.dob && a.w.length === 1 && /^(day|month|year)$/.test(a.w[0])) k = a.w[0]; // Day, Month, Year alone count only beside a birth date
    if (st.addr === "x" && HOMEKEY(k) && k !== "address" && !a.perm && !a.home) k = "";
    if (st.sign > 0 && !it.self && BODY.has(k)) sure = false; if (st.sign) st.sign--; // after a signature: whose name is it
    if (st.who !== "self" && k && !it.self && !a.up && !a.sos && (!a.kin || (st.who === "other" && !st.soft))) {
      const w = st.who, still = st.stale, reach = REACH.test(k) || HOMEKEY(k), was = k;
      if (w === "office") k = ""; else if (KIN[w]) k = under(w, k); else if (w === "sos") { const u = under("sos", k); if (u) { k = u; if (st.soft) sure = false; } else if (!st.soft || HOMEKEY(k)) k = ""; } else if (w === "wed") { if (HOMEKEY(k)) st.who = "self"; else if (BODY.has(k)) sure = false; } else if (w === "other") { if (BODY.has(k) || HOMEKEY(k)) k = ""; } else if (k === "name") { k = w === "bank" ? "bankname" : "company"; sure = false; } else if (reach) { if (st.soft) sure = false; else k = ""; }
      if (still && (k || w !== "office")) { k = k || was; sure = false; } // a new page may have begun something else
    }
    if (st.kin > 0 && /^(job|income|degree|company|age|dob|phone|email)$/.test(k) && !it.self) it.after = true; if (st.kin) st.kin--;
    if (HOMEKEY(k)) it.q = a.perm || (st.addr === "p" && !a.home) ? "p" : ""; else if (k && !/^(day|month|year)$/.test(k) && st.addr !== "x") st.addr = "";
    if (k === "name") names++; it.k = k; it.sure = sure; it.caps = first.caps || c.caps || !!beside?.caps || st.caps; it.whose = st.who === "self" || (st.who === "sos" && st.soft) || /^(work|bank|wed)$/.test(st.who) ? "yes" : st.stale ? "maybe" : "no";
    const f = [first, c, ...here.map(ask)].find((x) => x.fmt?.o)?.fmt; if (f) { it.fmt = f; if (order && order !== f.o) clash = true; order = f.o; }
    if (!k && a.w.join(" ") === "country code") wants = it.code = true;
    if (!k && own.size && !a.other && !a.kin && !a.office && it.whose === "yes") it.own = own.get(bag(words(low(label)))) || own.get(bag(words(low(split(name)))));
    list.push(it); heading(st, label || name, true);
  });

  const land = flag(valueOf(p, "country")) || byState.get(flat(valueOf(p, "state")))?.c || "", keys = new Set(list.map((x) => x.k)), us = list.some((x) => x.a.id === "ssn" || /\bzip/.test(low(x.b.label)) || /zip/i.test(x.b.name || "")), bd = /^(\d{4})-(\d\d)-(\d\d)$/.exec(p.f.dob || ""), done = new Set(), used = {}, count = {}; for (const x of list) if (x.k) count[x.k] = (count[x.k] || 0) + 1;
  // ID and bank numbers go only where words that the person can see ask for them: the tooltip or what is printed. The name inside the file is not seen, and printed words that say something else count against the tooltip.
  const open = (it, k) => { const o = it.own && !it.k ? it.own : null; if (!secret(o || k)) return true; const says = (t) => (o ? bag(words(low(t))) === bag(words(low(o.t))) : ask(t).k === it.k), here = near[it.i].here.filter((t) => /\p{L}[\p{L}\p{M}]{2}/u.test(t) && t !== it.b.name), tip = it.b.tip !== false && it.b.label && says(it.b.label); return here.length ? here.some(says) && (tip || it.b.tip === false || ask(it.b.label).w.every((t) => VAGUE.test(t))) : !!tip; };
  const give = (it, k, v, sure, by = it) => { if (v && open(by, k)) out.set(it.b.id, { k, v, sure: !!sure }); }, guess = () => (order && !clash ? order : us ? "mdy" : "dmy"), known = order && !clash, close = (it, k, n = 3) => list.find((x) => x.k === k && x !== it && Math.abs(x.i - it.i) < n);
  // Boxes in a row for one value: dd|mm|yyyy, 4+4+4, or one letter each.
  for (let i = 0; i < list.length; i++) {
    const x = list[i], small = (y) => y && y.k === x.k && y.q === x.q && y.b.k === "text" && y.b.max > 0 && y.b.page === x.b.page; if (!x.k || !small(x)) continue; let j = i; while (small(list[j + 1])) j++; const g = list.slice(i, j + 1); i = j; if (g.length < 2) continue;
    const k = (x.q || "") + x.k, lens = g.map((y) => y.b.max), sum = lens.reduce((a, b) => a + b, 0); let v = "", sure = g.every((y) => y.sure);
    if (k === "dob") { if (!bd || (sum !== 8 && sum !== 6) || lens.some((n) => n > 4)) continue; const o = g.find((y) => y.fmt)?.fmt.o || (lens.join() === "4,2,2" ? "ymd" : "") || guess(); if (!g.some((y) => y.fmt) && lens[0] !== 4 && !known) sure = false; v = [...o].map((c) => (c === "y" ? bd[1].slice(sum === 8 ? 0 : 2) : bd[c === "m" ? 2 : 3])).join(""); }
    else if (/^(aadhaar|pan|account|ifsc|p?pin|passport|phone)$/.test(k)) { const raw = k === "phone" ? phoneParts(valueOf(p, k), land).nat : tight(x.a.id ? idValue(p, k, x.a) : valueOf(p, k)); if (raw.length !== sum) continue; v = raw.toUpperCase(); }
    else if (lens.every((n) => n === 1) && g.length > 4 && /^(name|first|last|middle|father|mother|spouse|email|p?city|p?state)$/.test(k)) { v = valueOf(p, k); if (v.length > g.length) { for (const y of g) done.add(y); continue; } if (k !== "email") v = v.toUpperCase(); }
    else continue;
    let at = 0; for (const y of g) { const s = v.slice(at, at + y.b.max); at += y.b.max; if (s.trim()) give(y, k, s, sure, x); done.add(y); } if (v) used[k] = 1;
  }
  // Gender or marital status as single tick boxes: "Male" beside "Female".
  const ticks = []; for (const x of list) {
    if (x.b.k !== "check" || x.whose === "no") continue; const from = [x.b.label, x.b.name, ...near[x.i].here].map(ask); if (from.some((a) => a.other || a.kin || a.sos)) continue;
    for (const [k, T, core] of [["gender", GEN, ["gender"]], ["marital", MAR, ["marital", "status", "civil"]]]) { const said = from.some((a) => a.w.includes(core[0])), hits = new Set(); let odd = false; for (const a of from.slice(0, 3)) { const w = a.w.filter((t) => !core.includes(t) && !SMALL.has(t) && !SELF.has(t) && !STEP.test(t) && !VAGUE.test(t)); if (!w.length) continue; const h = Object.keys(T).filter((v) => w.every((t) => T[v].has(t) && (t.length > 1 || said))); if (h.length === 1) hits.add(h[0]); else if (a === from[0]) odd = true; } if (hits.size === 1 && !odd) ticks.push({ x, k, v: [...hits][0], said }); }
  }
  for (const t of ticks) { if (valueOf(p, t.k) !== t.v) continue; const row = ticks.filter((u) => u.k === t.k && u.x.b.page === t.x.b.page && Math.abs(u.x.i - t.x.i) < 6), both = new Set(row.map((u) => u.v)).size > 1; if (both || t.said) give(t.x, t.k, true, both && t.x.whose === "yes" && row.filter((u) => u.v === t.v).length === 1); }

  for (const it of list) {
    if (done.has(it) || it.b.k === "check") continue; const { b, a } = it, max = b.max > 0 ? b.max : 0, q = it.q || "", opts = (b.opts || []).filter((o) => typeof o === "string"), text = b.k === "text", fits = (l) => l.find((x) => x && (!max || x.length <= max)) || ""; let { k, sure } = it, key, v = "", l = [];
    if (it.own && !k) { const x = it.own.v; if (text ? !max || x.length <= max : opts.includes(x)) give(it, it.own.k, b.multi ? x : x.replace(/\s*\n\s*/g, ", "), true); continue; }
    if (it.code) { const t = phoneParts(valueOf(p, "phone"), land); if (t.code && [1, -1, 2].some((d) => list[it.i + d]?.k === "phone")) { if (text) give(it, "phone", fits(["+" + t.code, t.code]), false); else { const h = opts.filter((o) => new RegExp(`(^|\\D)${t.code}(\\D|$)`).test(o)); if (h.length === 1) give(it, "phone", h[0], true); } } continue; }
    if (!k || a.n > 1) continue; if (a.n === 1 || a.soft) sure = false;
    if (k === "name" && a.bare && !it.self) { const f = close(it, "first"), s = close(it, "last"); if (f && !s) { k = "last"; if (!/vorname|voornaam/i.test(f.b.label + f.b.name)) sure = false; } else if (s && !f) { k = "first"; if (!/nombre|nome/i.test(b.label + b.name)) sure = false; } else if (keys.has("first") && keys.has("last")) sure = false; } if (a.nom && !close(it, "first")) sure = false;
    if (k === "fh") { const f = valueOf(p, "father"), wed = p.f.gender === "Female" && p.f.marital !== "Single"; k = f || !valueOf(p, "spouse") ? "father" : "spouse"; if (!f || wed) sure = false; } else if (k === "pg") { k = valueOf(p, "guardian") || !a.w.includes("father") ? "guardian" : "father"; sure = false; }
    if ((k === "father" && ((a.w.includes("so") && p.f.gender === "Female") || (a.w.includes("do") && p.f.gender === "Male"))) || (k === "guardian" && a.w.includes("co"))) sure = false;
    key = q + k; const again = key, mate = k === "address" ? alike(it) : [it]; if (used[again] && !it.self && !a.confirm && mate[0] === it) sure = false; if (it.after && (count[k] > 1 || /^(job|income|degree|company|age)$/.test(k))) sure = false; // asked again, or right after the father: likely someone else
    if (!text) { const x = valueOf(p, key); if (!opts.length || !x || k === "dob" || a.combo) continue; const h = pick(key, x, opts, land); if (h) { give(it, key, h.v, sure && h.sure && !(b.k === "radio" && opts.length < 2)); used[again] = 1; } continue; }

    if (k === "dob") { if (!bd) continue; const f = it.fmt || { o: guess(), sep: /geburt/i.test(b.label) ? "." : "/", y: 4 }; if (!it.fmt && !known && bd[2] !== bd[3]) sure = false; v = dateValue(bd, f, b, max); }
    else if (/^(day|month|year)$/.test(k)) { if (bd) v = fits([k === "year" && (max === 2 || a.fmt?.at === "yy") ? bd[1].slice(2) : valueOf(p, k)]); }
    else if (a.combo) { const s = a.combo.includes("state") && stateOf(valueOf(p, q + "state"), land), line = (code) => a.combo.reduce((r, c, i) => { const x = c === "state" && code ? s.code : valueOf(p, q + c); return x ? r + (r ? (c === "pin" && a.combo[i - 1] === "state" ? " " : ", ") : "") + x : r; }, ""); if (a.combo.some((c) => !valueOf(p, q + c))) sure = false; v = fits([line(false), s && line(true)]); }
    else if (/^(address|line[13])$/.test(k)) {
      const has = around(it, mate); if (k !== "line3" && (has.has("city") || has.has("pin"))) for (const x of ["district", "state", "country"]) has.add(x); const g = (x) => (has.has(x) ? "" : valueOf(p, q + x)), l1 = valueOf(p, q + "line1"), l2 = g("line2"), city = g("city"), dist = g("district"), town = [city, dist !== city && dist].filter(Boolean).join(", "), end = [g("state"), g("pin")].filter(Boolean).join(" "), rest = [town, end, g("country")].filter(Boolean).join(", ");
      if (k === "line3") { if (!has.has("city") && !has.has("pin")) v = fits([rest]); key = q + "address"; } else if (!l1) { if (k !== "address" || mate.length > 1 || has.size) continue; const w = valueOf(p, key); v = fits([b.multi ? w : w.replace(/,?\s*\n\s*/g, ", ")]); if (!p.own.some((x) => x.k === key)) sure = false; } // kept as one line
      else if (mate.length > 1) { const n = mate.indexOf(it); v = fits([(mate.length === 2 ? [l1, [l2, rest].filter(Boolean).join(", ")] : [l1, l2, rest])[n]]); }
      else if (k === "line1" || has.has("line2")) { key = q + "line1"; v = fits(has.has("line2") ? [l1] : [[l1, l2].filter(Boolean).join(", ")]); if (list.some((x) => x !== it && main(x.b).houseNo && Math.abs(x.i - it.i) < 4)) sure = false; }
      else { const lines = [l1, l2, town, end, g("country")].filter(Boolean), short = [l1, l2, town, end].filter(Boolean), sep = b.multi ? "\n" : ", "; v = fits([lines.join(sep), lines.join(", "), short.join(sep), short.join(", ")]); if (!has.size && !town) sure = false; }
    } else if (/^(phone2?|sosphone)$/.test(k)) {
      const t = phoneParts(valueOf(p, k), land), lim = Math.min(a.digits || 99, max || 99), local = wants && t.code; if (t.nat.length < 5) continue; const zero = ZERO.has(t.code) ? "0" + t.nat : "";
      v = (b.comb ? [t.long.length === max && !local && t.long, zero, t.nat] : lim < 99 ? [!local && !a.digits && t.typed, !local && !a.digits && t.plus, zero, t.nat] : [local ? t.nat : t.typed]).find((x) => x && x.length <= lim) || ""; if (v === t.nat && t.code && !/^(1|91)$/.test(t.code)) sure = false;
    } else {
      const raw = a.id ? idValue(p, k, a) : valueOf(p, key); l = [raw]; if (a.id === "nid" || a.id === "tax") sure = false;
      if (!raw) { if (k !== "district" || !a.w.includes("county") || keys.has("state")) continue; key = q + "state"; l = [valueOf(p, key)]; sure = false; } // a UK county may have been typed as the region
      else if (k === "name") { const [f, m, s] = ["first", "middle", "last"].map((x) => valueOf(p, x)); if (a.lastFirst) { if (!f || !s) sure = false; else l = [f + " " + m, m && f + " " + m[0], !m && f].filter((x) => x && x.trim()).map((x) => s + a.lastFirst + x.trim()); } else if (f && m && s && flat(raw) === flat(`${f} ${m} ${s}`)) l.push(`${f} ${m[0]}. ${s}`, `${f} ${m[0]} ${s}`); }
      else if (k === "first") { const m = keys.has("middle") ? "" : valueOf(p, "middle"); if (m && a.withInitial) l = [`${raw} ${m[0]}`]; else if (m && a.withMiddle) l = [`${raw} ${m}`]; }
      else if (k === "middle") { if (a.initial || max === 1) l = [raw[0].toUpperCase()]; } else if (k === "gender") l = [raw, raw[0]];
      else if (k === "state") { const s = stateOf(raw, land), code = s && (s.c === land || s.names.includes(flat(raw))) ? s.code : ""; if (max && max < 4) l = [code]; else if (a.w.includes("code")) l = [code]; else if (code && s.c !== "IN") l.push(code); }
      else if (k === "country") { const c = max && max < 4 ? flag(raw) : ""; if (c) l = [max === 2 ? c : max === 3 && ISO3.find((x) => x.slice(4) === c)?.slice(0, 3)]; }
      else if (k === "pin") l = [!(b.comb && raw.length !== max) && raw, raw.replace(/\s/g, ""), /^\d{5}-\d{4}$/.test(raw) && raw.slice(0, 5)];
      else if (/^(pan|aadhaar|account|ifsc|passport|licence|voter)$/.test(k)) { l = b.comb ? [tight(raw)] : [raw, tight(raw)]; if (/^(pan|ifsc|passport)$/.test(k)) l = l.map((x) => x.toUpperCase()); if (b.comb && /^(aadhaar|pan|ifsc)$/.test(k) && l[0].length < max) sure = false; }
      else if (k === "blood") l = [raw, BLOOD(raw).toUpperCase()]; else if (k === "income" && b.comb) l = [raw.replace(/[^\d.]/g, "")]; else if (k === "company" && !!a.school !== /student|pupil|scholar/i.test(p.f.job || "")) sure = false;
      v = fits(l);
    }
    if (!v) continue; if (!b.multi) v = v.replace(/\s*\r?\n\s*/g, ", "); if (it.caps && k !== "email") v = v.toUpperCase(); if (!max || v.length <= max) { give(it, key, v, sure); used[again] = 1; }
  }
  return out;

  /** "Address" two or three times in a row is one address on lines. */
  function alike(it) { const ok = (x) => x && x.k === "address" && x.b.k === "text" && !x.b.multi && x.q === it.q && x.b.page === it.b.page && flat(x.b.label).replace(/\d/g, "") === flat(it.b.label).replace(/\d/g, ""); let a = it.i, b = it.i; if (it.b.multi) return [it]; while (ok(list[a - 1])) a--; while (ok(list[b + 1])) b++; return b - a < 3 ? list.slice(a, b + 1) : [it]; }
  /** Which parts of this address have boxes of their own close by. */
  function around(it, mate) { const has = new Set(); for (const d of [1, -1]) for (let j = it.i + d, n = 0; list[j] && n < 9; j += d, n++) { const x = list[j]; if (mate.includes(x)) continue; if (x.b.page !== it.b.page || (x.k && !HOMEKEY(x.k) && d < 0)) break; if (!HOMEKEY(x.k)) continue; if (x.q !== it.q || x.k === "address" || x.k === "line1") break; for (const c of x.a.combo || [x.k]) has.add(c); } return has; }
}
