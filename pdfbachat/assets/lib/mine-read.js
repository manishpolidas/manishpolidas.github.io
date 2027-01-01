// My papers: what kind of paper a file is, when it ends, and its words. Nothing is guessed: a kind that is not clear is "other", a date that can be read in two ways is null.
// No page and no storage here. Tested by _src/test-mine.mjs.
import { L, openBlob, pageText, hasRtl, items, rows, uprightPic } from "./core.js";
import { readDate } from "./papers.js";

/* ---------- Letters: one letter stays one letter, so that places in the text hold ---------- */
const tidy = (s) => String(s ?? "").normalize("NFKC").replace(/[\u200b-\u200f\u202a-\u202e\u2060-\u2069\ufeff\u064b-\u065f\u0640\u0301-\u0308]/g, "").replace(/[٠-٩۰-۹०-९]/g, (c) => { const n = c.charCodeAt(0); return n - (n >= 0x966 ? 0x966 : n >= 0x6f0 ? 0x6f0 : 0x660); });
const flat = (s) => s.replace(/[\u00c0-\u024f\u1e00-\u1eff\u0620-\u06ff]/g, (c) => c.normalize("NFD")[0]).replace(/[’‘`´]/g, "'").replace(/ى/g, "ي").replace(/ة/g, "ه").replace(/ı/g, "i");

/* ---------- The kind ---------- */
/** Two words or more say more than one. "~" is a word that says little alone, "+" one word that says it all. */
const KINDS = {
  id: `passport|passport card|passport copy|aadhaar|aadhar|adhaar|aadhaar card|aadhar card|e aadhaar|uidai|~pan|pan card|+pancard|permanent account number|voter id|voter card|voter id card|epic card|election commission|election card|identity card|id card|id proof|national id|national identity|+emirates id|driving licence|driving license|driver licence|driver license|driver's licence|driver's license|learner licence|learner license|licence to drive|~dl|birth certificate|death certificate|marriage certificate|caste certificate|domicile certificate|residence certificate|residence permit|resident card|green card|permanent resident|citizenship certificate|certificate of naturalization|social security card|~ssn|national insurance number|ration card|~nationality|~date of birth|~place of birth|proof of identity|+personalausweis|+reisepass|+fuhrerschein|+geburtsurkunde|+heiratsurkunde|+aufenthaltstitel|+meldebescheinigung|carte d'identite|carte nationale d'identite|carte identite|+passeport|permis de conduire|acte de naissance|acte de mariage|extrait de naissance|titre de sejour|livret de famille|+pasaporte|+dni|+nie|documento nacional de identidad|documento de identidad|cedula de identidad|cedula de ciudadania|+curp|licencia de conducir|carnet de conducir|permiso de conducir|acta de nacimiento|partida de nacimiento|acta de matrimonio|+passaporte|+carteira de identidade|carta d'identita|patente di guida|+passaporto|+paspoort|+rijbewijs|आधार|आधार कार्ड|पैन कार्ड|पासपोर्ट|मतदाता पहचान पत्र|मतदाता पहचान|वोटर कार्ड|वोटर आईडी|पहचान पत्र|ड्राइविंग लाइसेंस|जन्म प्रमाण पत्र|मृत्यु प्रमाण पत्र|विवाह प्रमाण पत्र|जाति प्रमाण पत्र|निवास प्रमाण पत्र|राशन कार्ड|+जواز|جواز سفر|جواز السفر|بطاقه الهويه|بطاقه هويه|الهويه الوطنيه|بطاقه شخصيه|رخصه قياده|رخصه القياده|رخصه السياقه|شهاده ميلاد|شهاده الميلاد|عقد زواج`,
  study: `marksheet|mark sheet|marks sheet|marks card|marks memo|statement of marks|grade card|grade sheet|report card|progress report|transcript|academic transcript|degree|degree certificate|provisional certificate|provisional degree|diploma|bachelor of|master of|leaving certificate|school leaving|transfer certificate|migration certificate|character certificate|bonafide|bonafide certificate|admit card|hall ticket|admission letter|letter of admission|offer of admission|admission form|scholarship|~semester|~cgpa|~gpa|~marks obtained|~roll number|~roll no|~examination|~exam|~school|~college|~university|board of secondary education|secondary school certificate|higher secondary|+cbse|+icse|+ssc|+hsc|~class 10|~class 12|~10 th|~12 th|fee receipt|school fee|tuition fee|school fee receipt|college fee|student id|student card|course completion|certificate of completion|thesis|dissertation|+ielts|+toefl|+gre|+gmat|i 20|syllabus|time table|timetable|+zeugnis|+abschlusszeugnis|+abiturzeugnis|+abitur|+schulzeugnis|+studienbescheinigung|+immatrikulationsbescheinigung|+urkunde bachelor|+diplom|+diplome|releve de notes|bulletin scolaire|bulletin de notes|attestation de reussite|certificat de scolarite|attestation de scolarite|+baccalaureat|titulo universitario|expediente academico|certificado de estudios|certificado de notas|boletin de notas|boletin de calificaciones|constancia de estudios|+matricula universitaria|अंकपत्र|अंक पत्र|अंकसूची|अंक सूची|अंक तालिका|मार्कशीट|डिग्री|उपाधि पत्र|प्रवेश पत्र|स्थानांतरण प्रमाण पत्र|चरित्र प्रमाण पत्र|छात्रवृत्ति|~विद्यालय|~विश्वविद्यालय|परीक्षा परिणाम|كشف درجات|كشف الدرجات|كشف علامات|شهاده تخرج|شهاده التخرج|شهاده جامعيه|الشهاده الثانويه|~جامعه|~مدرسه`,
  work: `payslip|pay slip|pay stub|paystub|payroll|salary slip|salary statement|salary certificate|wage slip|offer letter|letter of offer|job offer|appointment letter|letter of appointment|joining letter|relieving letter|experience letter|experience certificate|work experience certificate|service certificate|employment letter|employment contract|contract of employment|employment agreement|employment certificate|promotion letter|increment letter|appraisal letter|resignation letter|reference letter|recommendation letter|letter of recommendation|noc from employer|resume|curriculum vitae|+cv|biodata|bio data|cover letter|work permit|~employee|~employer|~designation|~employee code|~employee id|~net pay|~gross pay|~gross earning|~basic pay|~basic salary|internship certificate|internship letter|p 45|+lebenslauf|+arbeitsvertrag|+gehaltsabrechnung|+lohnabrechnung|+entgeltabrechnung|+arbeitszeugnis|+kundigung|+arbeitsbescheinigung|contrat de travail|bulletin de paie|bulletin de salaire|fiche de paie|certificat de travail|attestation employeur|attestation de travail|lettre de motivation|contrato de trabajo|contrato laboral|+nomina|recibo de nomina|recibo de sueldo|carta de recomendacion|certificado laboral|constancia laboral|vida laboral|+curriculo|वेतन पर्ची|वेतन पत्र|सैलरी स्लिप|नियुक्ति पत्र|अनुभव प्रमाण पत्र|~कर्मचारी|عقد عمل|عقد العمل|كشف راتب|قسيمه راتب|شهاده راتب|شهاده خبره|سيره ذاتيه|السيره الذاتيه`,
  money: `bank statement|account statement|statement of account|passbook|cancelled cheque|~cheque|bank|credit card|credit card statement|debit card|card statement|visa card|loan|loan agreement|loan statement|sanction letter|home loan|car loan|education loan|personal loan|loan sanction letter|repayment schedule|emi schedule|mortgage statement|fixed deposit|term deposit|~fd|fd receipt|mutual fund|demat|demat statement|holding statement|share certificate|dividend|provident fund|pf statement|epf|ppf|pension|pension statement|pension payment order|income tax|income tax return|tax return|+itr|itr v|form 16|form 26|26 as|form 1040|w 2|w 9|1099|p 60|t 4|tax invoice|gst invoice|~gst|gst certificate|gst registration|tax receipt|tax certificate|tax assessment|notice of assessment|income certificate|balance sheet|profit and loss|invoice|~receipt|~bill|payment receipt|money receipt|donation receipt|~ifsc|~iban|~opening balance|~closing balance|~withdrawal|~deposit|+kontoauszug|+steuerbescheid|+steuererklarung|+lohnsteuerbescheinigung|+rechnung|+quittung|+kreditvertrag|+rentenbescheid|releve de compte|releve bancaire|releve d'identite bancaire|+rib|avis d'imposition|avis d'impot|declaration de revenus|declaration d'impot|+facture|+quittance|contrat de pret|extracto bancario|extracto de cuenta|estado de cuenta|declaracion de la renta|declaracion de impuesto|+factura|+recibo|contrato de prestamo|~banco|बैंक स्टेटमेंट|बैंक पासबुक|पासबुक|बैंक विवरण|खाता विवरण|आयकर|आयकर रिटर्न|आय प्रमाण पत्र|~बैंक|~बिल|~रसीद|ऋण|पेंशन|كشف حساب|كشف الحساب|حساب بنكي|كشف بنكي|فاتوره|ايصال|سند قبض|عقد قرض|اقرار ضريبي|~بنك`,
  cover: `insurance|insurance policy|insurance certificate|certificate of insurance|insurance card|insurance schedule|policy schedule|policy document|policy bond|policy wording|health insurance|medical insurance|health insurance card|health card|life insurance|term insurance|car insurance|motor insurance|vehicle insurance|bike insurance|two wheeler insurance|auto insurance|home insurance|house insurance|travel insurance|contents insurance|fire insurance|crop insurance|premium receipt|premium certificate|insurance premium receipt|~policy|~premium|~insured|sum insured|sum assured|~policy number|~policy no|~policyholder|~nominee|+lic|mediclaim|green card insurance|+versicherungsschein|+versicherungspolice|+versicherungsbestatigung|+krankenversicherung|+haftpflichtversicherung|+privathaftpflichtversicherung|+kfzversicherung|+autoversicherung|+hausratversicherung|+lebensversicherung|+reiseversicherung|+unfallversicherung|+rechtsschutzversicherung|+pflegeversicherung|+berufsunfahigkeitsversicherung|+versicherung|contrat d'assurance|attestation d'assurance|assurance|assurance auto|assurance habitation|assurance maladie|assurance vie|assurance voyage|carte vitale|carte verte|poliza|poliza de seguro|~seguro|seguro de coche|seguro de auto|seguro de vida|seguro de hogar|seguro medico|seguro de viaje|certificado de seguro|~apolice|polizza|बीमा|बीमा पॉलिसी|जीवन बीमा|स्वास्थ्य बीमा|वाहन बीमा|بوليصه تامين|وثيقه تامين|وثيقه التامين|تامين|التامين|تامين صحي|بطاقه التامين|شهاده تامين`,
  health: `prescription|medical report|medical record|medical certificate|fitness certificate|medical history|medical bill|hospital bill|hospital|discharge summary|discharge card|lab report|laboratory report|pathology report|blood test|blood report|blood group|test report blood|x ray|xray|ct scan|~mri|mri report|mri scan|ultrasound|ultrasound report|~ecg|ecg report|eye test|vaccination|vaccination certificate|vaccine|vaccine card|vaccine certificate|immunization|immunisation|immunization record|covid certificate|covid vaccine|+cowin|~patient|~patient name|~diagnosis|~dosage|~haemoglobin|~hemoglobin|~doctor|~clinic|disability certificate|dental record|allergy|~health|+rezept|+arztbrief|+befund|+laborbefund|+impfpass|+impfausweis|+krankmeldung|+arbeitsunfahigkeitsbescheinigung|+attest|~arzt|+krankenhaus|+ordonnance|certificat medical|compte rendu medical|analyse de sang|resultat d'analyse|carnet de vaccination|carnet de sante|certificat de vaccination|~hopital|arret de travail|receta|receta medica|informe medico|certificado medico|historia clinica|analisis de sangre|analisis clinico|cartilla de vacunacion|carnet de vacunacion|certificado de vacunacion|~paciente|दवा|दवा का पर्चा|डॉक्टर का पर्चा|जांच रिपोर्ट|खून की जांच|रक्त जांच|टीकाकरण|टीकाकरण प्रमाण पत्र|चिकित्सा प्रमाण पत्र|~अस्पताल|~मरीज|~रोगी|وصفه طبيه|تقرير طبي|تقرير الطبي|شهاده طبيه|شهاده تطعيم|بطاقه تطعيم|نتيجه تحليل|تحليل دم|~مستشفي|~مريض`,
  travel: `ticket|e ticket|eticket|air ticket|flight ticket|train ticket|bus ticket|boarding pass|boarding card|flight|~airline|~passenger|~pnr|itinerary|travel itinerary|visa|e visa|evisa|visa copy|visa grant|visa approval|visa application|tourist visa|student visa|work visa|entry visa|visa on arrival|entry permit|esta|+irctc|hotel|hotel booking|hotel reservation|hotel voucher|hotel bill|hotel invoice|hotel confirmation|booking confirmation|reservation confirmation|tour package|car rental|travel plan|+flugticket|+bordkarte|+fahrkarte|+visum|+hotelbuchung|+buchungsbestatigung|+reiseplan|+reservierung|billet|billet d'avion|billet de train|carte d'embarquement|reservation d'hotel|confirmation de reservation|~vol|billete|billete de avion|boleto de avion|boleto|tarjeta de embarque|pase de abordar|reserva de hotel|confirmacion de reserva|visado|~vuelo|टिकट|रेल टिकट|हवाई टिकट|वीजा|वीज़ा|यात्रा टिकट|होटल बुकिंग|~यात्रा|تذكره|تذكره سفر|تذكره طيران|تاشيره|تاشيره دخول|تاشيره سياحيه|بطاقه صعود|حجز فندق|حجز الفندق`,
  home: `rent agreement|rental agreement|rental contract|lease|lease agreement|lease deed|leave and licence|leave and license|tenancy agreement|tenancy contract|rent receipt|~rent|~landlord|~tenant|~lessor|~lessee|sale deed|title deed|gift deed|property tax|property tax receipt|property card|property paper|property document|~property|house tax|council tax|electricity bill|electric bill|electricity|power bill|light bill|water bill|gas bill|gas connection|gas book|utility bill|phone bill|telephone bill|mobile bill|internet bill|broadband bill|~meter number|~consumer number|~meter reading|encumbrance certificate|possession letter|allotment letter|occupancy certificate|completion certificate building|building plan|house plan|floor plan|society noc|maintenance bill|maintenance receipt|land record|khata|patta|+mietvertrag|+mietbescheinigung|+wohnungsgeberbestatigung|+nebenkostenabrechnung|+stromrechnung|+gasrechnung|+wasserrechnung|+grundbuchauszug|+kaufvertrag haus|+grundsteuerbescheid|contrat de location|contrat de bail|~bail|bail d'habitation|quittance de loyer|facture d'electricite|facture electricite|facture edf|facture d'eau|facture de gaz|facture internet|taxe fonciere|taxe d'habitation|justificatif de domicile|titre de propriete|acte de vente|contrato de alquiler|contrato de arrendamiento|recibo de alquiler|recibo de luz|recibo de agua|factura de luz|factura de agua|factura de gas|factura de electricidad|escritura|escritura de propiedad|+ibi|किरायानामा|किराया समझौता|किराया अनुबंध|किराया रसीद|~किराया|बिजली बिल|बिजली का बिल|पानी का बिल|पानी बिल|गैस बिल|गृह कर|संपत्ति कर|~मकान|बिक्री विलेख|عقد ايجار|عقد الايجار|فاتوره كهرباء|فاتوره الكهرباء|فاتوره ماء|فاتوره المياه|سند ملكيه|صك ملكيه|عقد بيع عقار`,
};
/** The plural and the Arabic article go. */
const stem = (w) => (/^ال[\u0600-\u06ff]{3}/.test(w) ? w.slice(2) : w.length > 3 && /[a-z'][a-rt-z]s$/.test(w) ? w.slice(0, -1) : w);
const wordsOf = (s) => (flat(s).toLowerCase().replace(/़/g, "").replace(/ँ/g, "ं").replace(/(\p{L})(?=\d)|(\d)(?=\p{L})/gu, "$1$2 ").match(/[\p{L}\p{M}\p{N}]+(?:'[\p{L}]+)*/gu) || []).map(stem);
const TERMS = new Map(); let longest = 1;
for (const k in KINDS) for (const t of KINDS[k].split("|")) { const ws = wordsOf(t); longest = Math.max(longest, ws.length); TERMS.set(ws.join(" "), [k, t[0] === "~" ? 1 : t[0] === "+" || ws.length > 1 ? 3 : 2]); }
/** -> {kind: points}. The longest words win, so "travel insurance" is not also travel. Words among the first `head` count double. */
function points(s, head = 0) {
  const ws = wordsOf(s), sum = {}, had = new Set();
  for (let i = 0; i < ws.length; i++) for (let n = Math.min(longest, ws.length - i); n; n--) {
    const t = n > 1 ? ws.slice(i, i + n).join(" ") : ws[i], hit = TERMS.get(t); if (!hit) continue;
    if (!had.has(t)) { had.add(t); sum[hit[0]] = (sum[hit[0]] || 0) + hit[1] * (i < head ? 2 : 1); } i += n - 1; break;
  }
  return sum;
}
const best = (p, least, lead) => { const [a, b] = Object.entries(p).sort((x, y) => y[1] - x[1]); return a && a[1] >= least && a[1] - (b?.[1] || 0) >= lead ? a[0] : ""; };
/** id, study, work, money, cover, health, travel, home or other. The file name counts first, then the text. */
export function kindOf(name, text) {
  const n = points(tidy(name).replace(/\.[a-z]\w{1,4}$/i, "").replace(/(\p{Ll})(?=\p{Lu})/gu, "$1 ").replace(/_/g, " ")), sure = best(n, 2, 1); if (sure) return sure;
  const t = tidy(text).slice(0, 4e4), p = points(t, 25); for (const l of t.slice(0, 600).split("\n").slice(0, 12)) { const hit = TERMS.get(wordsOf(l).join(" ")); if (hit?.[1] > 1) p[hit[0]] = (p[hit[0]] || 0) + 2; } // a line of its own is a title
  for (const k in n) p[k] = (p[k] || 0) + n[k] * 5;
  return best(p, 5, 2) || "other";
}

/* ---------- The day it ends ---------- */
const MONTHS = new Map();
for (const l of ["en", "hi", "es", "fr", "de", "ar", "ar-SY", "pt", "it", "nl", "tr", "id", "pl", "ru"]) for (const month of ["long", "short"]) for (let i = 0; i < 12; i++) {
  const w = new Intl.DateTimeFormat(l, { day: "numeric", month, timeZone: "UTC", calendar: "gregory" }).formatToParts(Date.UTC(2027, i, 14)).find((p) => p.type === "month").value, k = flat(tidy(w)).toLowerCase().replace(/[.॰़]/g, ""); if (!MONTHS.has(k)) MONTHS.set(k, i + 1);
}
const p2 = (n) => String(n).padStart(2, "0"), monthOf = (w) => MONTHS.get(w.toLowerCase().replace(/़/g, "")) || +(readDate(`1 ${w} 2027`).v || "").slice(5, 7);
const whole = (y, m, d) => readDate(`${y.length === 2 ? "20" + y : y}-${p2(m)}-${p2(d)}`).v, FAR = 40;

const B = "(?<![\\p{L}\\p{M}\\p{N}])", E = "(?![\\p{L}\\p{M}\\p{N}])", W = "\\p{L}[\\p{L}\\p{M}]+", rx = (s, f = "giu") => new RegExp(s.replace(/ (\??)/g, (m, q) => (q ? "\\s*" : "\\s+")), f);
const END = rx(`${B}(?:4b\\.?(?=\\s*(?:exp|\\d))(?: exp)?|(?:last )?(?:date|day) of (?:expiry|expiration|validity)|(?:expiry|expiration|expires|expiring|expire)(?: date)?(?: (?:on|le))?|exp\\.?(?: (?:date|dt))?|not valid after|(?:valid|validity)(?: date)? ?(?:up ?to|until|untill|till?|thru|through|to|unto)|validity(?: date)?|good (?:thru|through|until)|(?:(?:to|must|should) be renewed|renew|renewal)(?: (?:is )?due)?(?: date)?(?: (?:before|by|on))?|(?:policy|cover|coverage|contract|lease|tenancy|licen[cs]e|insurance|agreement|registration|membership|warranty|permit|visa) (?:end date|ends?|expires?)(?: on)?|(?:ends|ending) on|(?:fitness|fit|insurance|reg|registration|pucc?|tax|permit|warranty|insured|covered)(?: valid)? (?:up ?to|until|till)|admit until(?: date)?`
  + `|(?:समाप्ति|वैधता)(?: (?:की )?(?:समाप्ति|अवधि))?(?: की)?(?: (?:तिथि|तारीख|दिनांक))?|नवीनीकरण(?: की)?(?: (?:तिथि|तारीख))?|वैध(?: तिथि)?|मान्य`
  + `|(?:fecha de )?(?:vencimiento|caducidad|expiracion)|(?:vence|caduca|expira)(?: el)?|(?:valid[oa]|valable|vigente|vigencia|valedero) hasta(?: el)?|renovar antes del?`
  + `|date (?:d'|d' |de |de fin de )(?:expiration|validite|peremption)|fin de validite|(?:valable|valide)s? jusqu'(?:au|a)|(?:a )?renouveler avant(?: le)?`
  + `|(?:gu|gue)ltig bis(?: zum)?|ablaufdatum|ablauf der gultigkeit|gultigkeit(?:sende)?|befristet bis(?: zum)?|lauft(?: ab)? am|verlangern (?:vor|bis)(?: dem| zum)?|versichert bis`
  + `|تاريخ (?:ال)?انتهاء(?: (?:ال)?(?:صلاحيه|جواز|وثيقه|بطاقه|رخصه|تامين|عقد|اقامه))?|انتهاء الصلاحيه|[يت]نتهي(?: الصلاحيه)?(?: (?:في|بتاريخ))?|(?:صالح|صالحه|ساري|ساريه)(?: المفعول)? (?:حتي|لغايه|الي)|(?:يجدد|التجديد) قبل`
  + `|(?:data de )?validade(?: ate)?|valid[oa] ate|(?:data di )?scadenza|valid[oa] fino al|scade il|geldig tot|vervaldatum|verloopt op)${E}|有効期限|有效期(?:至|限|到)?`);
/** The dates after these are two, and the second is the end. */
const SPAN = rx(`${B}(?:valid(?:ity)?(?: period)?(?: from)?|(?:policy|insurance|cover|coverage|lease|tenancy|licen[cs]e|contract|warranty|membership) (?:period|term)|(?:period|term) of (?:insurance|cover|validity|lease|licen[cs]e|tenancy|stay)|effective(?: from| date)?|(?:gu|gue)ltig (?:von|vom|ab)|versicherungszeitraum|valable du|periode (?:de validite|d'assurance)|valid[oa] (?:desde|del?)|vigencia(?: desde| del)?|periodo de vigencia|वैधता अवधि|बीमा अवधि|(?:صالح|ساري)ه? من|مده (?:التامين|الصلاحيه|العقد))${E}`);
/** Dates that say something else. */
const NOT = rx(`${B}(?:4a\\.?(?=\\s*\\d)|(?:date|day) of (?:issue|issuance|birth|commencement|registration|joining|payment|admission|examination|purchase|inception|renewal|start|visit|application)|(?:date )?(?:issued?|issuing)(?: date)?(?: on)?|d\\.?o\\.?[bi]\\.?|(?:birth|start|commencement|inception|joining|purchase|registration|renewed) date|born(?: on)?|renewed on|(?:year|month|quarter|week|period|day)s?(?: is)? (?:end|ends|ended|ending)(?: on)?|जन्म(?: की)? (?:तिथि|तारीख)|(?:जारी|निर्गम)(?: करने)?(?: की)? (?:तिथि|तारीख|दिनांक)|fecha de (?:nacimiento|expedicion|emision|inicio)|date de (?:naissance|delivrance|debut|emission)|delivre le|ne le|geburtsdatum|geboren am|ausstellungsdatum|ausgestellt am|تاريخ (?:ال)?(?:ميلاد|اصدار|ولاده|بدء)|data de (?:nascimento|emissao)|data di (?:nascita|rilascio))${E}`);
/** Words in front that turn an end into something else. */
const OTHERS = /(?:previous|prior|old|former|earlier|expired|last|offer|coupon|sale|quote|quotation|price|precedente?|anterior|vorherige|alte)(?:'s)?(?: \p{L}+){0,2}[\s:.-]*$/iu;
const TIME = "\\(?\\d{1,2}[:.]\\d\\d(?:[:.]\\d\\d)?(?: ?(?:hrs?|hours|uhr|h|[ap]\\.?m\\.?))?\\)?", FORM = /(?<!\p{L})(dd?|tt?|jj?|mm?m?)\s?[-/. ]\s?(dd?|jj?|mm?m?)\s?[-/. ]\s?(?:yy|aa|jj)/iu;
/** What may stand between the words and their date. Anything else, and the date is not theirs. */
const FILL = rx(`${TIME}|${FORM.source}\\p{L}*|${B}(?:on|the|is|date|dated|day|of|by|at|and|incl|including|inclusive|midnight|noon|hrs|le|la|el|den|dem|am|zum|du|de|del|al|il|em|passport|licen[cs]e|policy|card|visa|document|insurance|certificate|permit|cover|nt|tr|non|transport|mon|tue|wed|thu|fri|sat|sun|(?:mon|tues|wednes|thurs|fri|satur|sun)day|की|के|का|को|है|दिनांक|तिथि|في|يوم|بتاريخ)${E}`), fills = (g) => g.length < 90 && !/[\p{L}\p{N}]/u.test(g.replace(FILL, " "));
const LINK = rx(`^[\\s\\p{P}]*(?:-|–|—|~|${B}(?:to|until|till?|upto|up to|through|thru|bis|au|a|al|hasta|ate|से|إلي|الي|حتي)${E})[\\s\\p{P}]*$`, "iu"), FROM = rx(`${B}(?:from|von|vom|du|desde|de|del|من)${E}`);
const bare = (g) => g.replace(FILL, " ");

const NUM = /(?<![\p{L}\p{N}]|\d[-/.,])(?:(\d{1,4})\s?([-/.])\s?(\d{1,2})\s?\2\s?(\d{1,4})|(\d{1,2}) (\d{1,2}) (\d{4})|(\d{4})\s?年\s?(\d{1,2})\s?月\s?(\d{1,2})\s?日)(?![\p{N}]|[-/.:]\d)/gu;
const DAY1 = rx(`(?<![\\p{L}\\p{N}]|\\d[-/.,])(\\d{1,2})(?:st|nd|rd|th|er|º|ª|o(?= ))?[\\s,./-]*(?:(?:de|of|day of) )?(${W})\\.?(?:\\s?/\\s?${W}\\.?)?[\\s,./'-]*(?:del? )?(\\d{4}|\\d{2})(?![\\p{L}\\p{N}]|[:/.-]\\d)`), MON1 = rx(`${B}(${W})\\.?[\\s/-]*(\\d{1,2})(?:st|nd|rd|th)?[\\s,/-]+(\\d{4})(?![\\p{L}\\p{N}])`), YEAR1 = rx(`(?<![\\p{L}\\p{N}])(\\d{4})[\\s,./-]*(${W})\\.?[\\s,./-]*(\\d{1,2})(?![\\p{L}\\p{N}])`);
/** Every date in t: [{i, n, all: each day it can mean}] */
function datesIn(t, now) {
  const l = [], top = +now.slice(0, 4) + FAR, add = (m, vs) => { const all = [...new Set(vs.filter((v) => v && +v.slice(0, 4) <= top))]; if (all.length) l.push({ i: m.index, n: m[0].length, all }); };
  for (const m of t.matchAll(NUM)) {
    if (m[5]) { add(m, [whole(m[7], m[6], m[5]), whole(m[7], m[5], m[6])]); continue; } if (m[8]) { add(m, [whole(m[8], m[9], m[10])]); continue; }
    const [, a, , b, c] = m; if (a.length === 4) { if (c.length < 3) add(m, [whole(a, b, c)]); continue; } if (a.length === 3 || c.length === 3 || c.length === 1) continue;
    const v = [whole(c, b, a), whole(c, a, b)]; if (c.length === 2 && a.length === 2) v.push(...[whole(a, b, c)].filter((x) => x && x.slice(0, 4) > now.slice(0, 4) - 10)); add(m, v); l.at(-1) && (l.at(-1).dm = v);
  }
  for (const m of t.matchAll(DAY1)) { const k = monthOf(m[2]); if (k) add(m, [whole(m[3], k, m[1])]); }
  for (const m of t.matchAll(MON1)) { const k = monthOf(m[1]); if (k) add(m, [whole(m[3], k, m[2])]); }
  for (const m of t.matchAll(YEAR1)) { const k = monthOf(m[2]); if (k) add(m, [whole(m[1], k, m[3])]); }
  return l;
}
/** The two or three lines of code on a passport, visa or card. Taken only when the check digits of number, birth and end are right. */
const worth = (s) => [...s].reduce((a, c, i) => a + (c === "<" ? 0 : parseInt(c, 36)) * [7, 3, 1][i % 3], 0) % 10;
function codeLines(s, now) {
  const t = s.replace(/[«‹]/g, "<").replace(/\s+/g, ""), out = []; if (!t.includes("<<")) return out;
  const add = (e) => { const v = whole(e.slice(0, 2), e.slice(2, 4), e.slice(4)); if (v && +v.slice(0, 4) <= +now.slice(0, 4) + 20) out.push(v); };
  for (const [, no, c, b, d, e, f] of t.matchAll(/(?=([A-Z0-9<]{9})(\d)[A-Z<]{3}(\d{6})(\d)[MFX<](\d{6})(\d)[A-Z0-9<]{8})/g)) if (/[A-Z0-9]/.test(no) && worth(no) === +c && worth(b) === +d && worth(e) === +f) add(e);
  for (const [, no, c, b, d, e, f] of t.matchAll(/(?=[ACI][A-Z0-9<][A-Z<]{3}([A-Z0-9<]{9})([\d<])[A-Z0-9<]{15}(\d{6})(\d)[MFX<](\d{6})(\d)[A-Z<]{3}[A-Z0-9<]{11}\d)/g)) if ((c === "<" || worth(no) === +c) && worth(b) === +d && worth(e) === +f) add(e);
  return out;
}
const today = () => { const n = new Date(); return `${n.getFullYear()}-${p2(n.getMonth() + 1)}-${p2(n.getDate())}`; };
/** -> {v: "2027-03-14", say: the words the date stood beside} or null. Of several clear ends the next one to come is given, or the last when all have passed. today is "2026-12-30". */
export function endDate(text, now = today()) {
  const s = tidy(text).slice(0, 4e4), t = flat(s), marks = [], got = [];
  const put = (k, i, n, d) => { if (!marks.some((m) => i < m.i + m.n && m.i < i + n)) marks.push({ k, i, n, d }); };
  for (const d of datesIn(t, now)) put("date", d.i, d.n, d);
  const words = [[NOT, "not"], [END, "end"], [SPAN, "span"]].flatMap(([r, k]) => [...t.matchAll(r)].map((m) => ({ k, i: m.index, n: m[0].trimEnd().length, w: m[0] }))).sort((a, b) => b.n - a.n);
  for (const w of words) {
    if (/^exp\.?$/i.test(w.w) && !w.w.startsWith("EXP")) continue; // "Exp" is experience as often
    if (/^4b/i.test(w.w) && !/(?<![\p{L}\p{N}])4a/iu.test(t)) continue;
    put(w.k === "end" && OTHERS.test(t.slice(Math.max(0, w.i - 45), w.i).split("\n").at(-1)) ? "not" : w.k, w.i, w.n);
  }
  marks.sort((a, b) => a.i - b.i); const gap = (a, b) => t.slice(a.i + a.n, b.i), line = (a, b) => !gap(a, b).includes("\n");
  const say = (m) => s.slice(m.i, m.i + m.n).replace(/\s+/g, " ").replace(/^4b\.?$/i, "4b").trim(), take = (m, d) => {
    let all = d.d.all; if (all.length > 1) { const near = gap(m, d), a = FORM.exec(near.length < 90 ? near : "") || FORM.exec(t.slice(d.i + d.n, d.i + d.n + 16).split("\n")[0]); if (a && d.d.dm) all = [d.d.dm[/^m/i.test(a[1]) ? 1 : 0]].filter(Boolean); }
    got.push({ all, say: say(m) });
  };
  for (let x = 0; x < marks.length; x++) {
    if (marks[x].k === "date") continue;
    // A run of words, then a run of dates: "Date of issue  Date of expiry" over two dates.
    let ls = [marks[x]]; while (marks[x + 1] && marks[x + 1].k !== "date" && fills(gap(marks[x], marks[x + 1]))) ls.push(marks[++x]);
    const last = ls.at(-1), ds = [], nx = marks[x + 1]; if (!ls.some((l) => l.k !== "not") || nx?.k !== "date") { column(ls); continue; }
    const g = gap(last, nx);
    // From one day to another
    const to = marks[x + 2]; if (last.k !== "not" && to?.k === "date" && fills(g.replace(FROM, " ")) && LINK.test(bare(gap(nx, to))) && to.d.all.at(-1) > nx.d.all[0]) { take(last, to); continue; }
    if (/(?:वैध|मान्य)$/.test(say(last)) && !/^[\s]*तक/.test(t.slice(nx.i + nx.n))) continue;
    if (!line(last, nx) && column(ls)) continue; if (!fills(g)) continue;
    for (let y = x + 1; marks[y]?.k === "date"; y++) { ds.push(marks[y]); if (marks[y + 1]?.k !== "date" || !/^[\s|,;/]*$/.test(gap(marks[y], marks[y + 1]))) break; }
    if (ls.length !== ds.length) ls = ls.filter((l, i) => !i || l.k !== ls[i - 1].k || gap(ls[i - 1], l).replace(/\bor\b/, "").trim().length > 3 || /[\p{L}\p{N}]/u.test(gap(ls[i - 1], l).replace(/\bor\b/, "")));
    if (ls.length === ds.length) ls.forEach((l, i) => l.k === "end" && take(l, ds[i]));
    else if (last.k === "end" && line(last, nx) && (ls.length === 1 || !line(ls.at(-2), last)) && (ds.length === 1 || !line(ds[0], ds[1]))) take(last, nx);
  }
  /** Words at the head of a column: the date is in the next row, at the same place. True when the words stand in such a row. */
  function column(ls) {
    let hit = false;
    for (const l of ls) {
      const a = t.lastIndexOf("\n", l.i) + 1, z = t.indexOf("\n", l.i), cut = (r) => r.trim().split(/\s*\t\s*| {2,}/); if (z < 0) continue; const row = t.slice(a, z), next = t.slice(z).match(/[^\n]*\S[^\n]*/); if (!next) continue; const b = z + next.index, h = cut(row), c = cut(next[0]);
      if (h.length < 2 || h.length !== c.length) continue; hit = true; if (l.k !== "end") continue;
      const at = cut(row.slice(0, l.i - a) + "\u0001").length - 1, d = marks.find((m) => m.k === "date" && m.i >= b && m.i + m.n <= b + next[0].length && cut(next[0].slice(0, m.i - b) + "\u0001").length - 1 === at); if (d && c[at] === t.slice(d.i, d.i + d.n).trim()) take(l, d);
    }
    return hit;
  }
  // "14 मार्च 2027 तक वैध"
  for (const m of marks) if (m.k === "date") { const a = /^\s*तक\s+(?:ही\s+)?(?:वैध|मान्य)/.exec(t.slice(m.i + m.n)); if (a) take({ i: m.i + m.n, n: a[0].length }, m); }
  for (const v of codeLines(s, now)) got.push({ all: [v], say: "Machine-readable lines" });
  const sure = got.filter((g) => g.all.length === 1).map((g) => ({ v: g.all[0], say: g.say })), open = got.find((g) => g.all.length !== 1 && !g.all.some((v) => sure.some((q) => q.v === v)));
  if (!sure.length || open) return null; sure.sort((a, b) => (a.v < b.v ? -1 : a.v > b.v ? 1 : 0));
  const r = sure.find((q) => q.v >= now) || sure.find((q) => q.v === sure.at(-1).v); return { v: r.v, say: r.say.slice(0, 60) };
}

/* ---------- The words of a file ---------- */
const MOST = 4e4, PAGES = 15, trim = (s) => s.replace(/\r\n?/g, "\n").replace(/^[ \t]+|[ \t]+$/gm, "").replace(/ {2,}/g, "\t").replace(/\n{3,}/g, "\n\n").slice(0, MOST).trim();
async function pdfText(file) {
  const task = await openBlob(file); let s = "";
  try {
    const d = await task.promise;
    for (let i = 1; i <= Math.min(PAGES, d.numPages) && s.length < MOST; i++) try { const p = await d.getPage(i), t = await pageText(p, true); s += trim(hasRtl(t) ? await pageText(p, false) : t) + "\n\n"; p.cleanup(); } catch { /* one broken page: the others are read */ }
  } finally { task.destroy().catch(() => {}); }
  return s;
}
const AMP = { lt: "<", gt: ">", quot: '"', apos: "'", amp: "&" };
async function wordText(file) {
  const z = await (await L.zip()).loadAsync(file), x = await z.file("word/document.xml")?.async("string"); if (!x) return "";
  return x.replace(/<w:(delText|instrText)\b[^>]*>[^<]*<\/w:\1>/g, "").replace(/<\/w:p>\s*<\/w:tc>/g, "\t").replace(/<w:tab\/>/g, "\t").replace(/<\/w:(?:p|tr)>|<w:(?:br|cr)\b[^>]*>/g, "\n").replace(/<[^>]*>/g, "").replace(/&(?:#(\d+)|#x([\da-f]+)|(\w+));/gi, (m, d, h, n) => (n ? AMP[n] ?? m : String.fromCodePoint(d ? +d : parseInt(h, 16))));
}
/** Up to 40,000 letters of a PDF (15 pages), a text file or a Word file. "" for pictures, scans, and what is locked or broken. */
export async function textOf(file) {
  try {
    const h = new TextDecoder("latin1").decode(await file.slice(0, 1024).arrayBuffer()), n = file.name || "";
    if (h.includes("%PDF-")) return trim(await pdfText(file));
    if (h.startsWith("PK\x03\x04")) return file.size < 5e7 && (/\.do[ct][xm]$/i.test(n) || /wordprocessingml/.test(file.type)) ? trim(await wordText(file)) : "";
    if (!/\.(txt|text)$/i.test(n) && file.type !== "text/plain") return "";
    let b = new Uint8Array(await file.slice(0, MOST * 4).arrayBuffer()); if (b.length < file.size && b[0] < 0xfe) while (b.length && b.at(-1) > 127) b = b.subarray(0, -1);
    return trim((await import("./office-in.js")).decode(b));
  } catch { return ""; }
}

/* ---------- Every page, for the search ---------- */
const ALL = 8e6, breath = () => new Promise((r) => setTimeout(r)), few = (s) => (s.match(/[\p{L}\p{N}]/gu) || []).length < 4;
const PIC = /^image\/(png|jpe?g|webp|gif)$/, PICN = /\.(png|jpe?g|webp|gif)$/i;
/** A picture, by its type or its name. */
export const isPic = (f) => PIC.test(f.type) || PICN.test(f.name || "");
/**
 * The words of every page. -> {n: pages (0: a file without pages), p: [text of each page], sc: [pages without words, from 1], cut: true when it holds more than 8 million letters}.
 * step(i, n) runs before each page; when it gives back false the reading ends with null. Something that is not the fault of the file throws, so that it is tried again later.
 */
export async function pagesOf(file, step = () => true) {
  if (isPic(file)) return { n: 1, p: [""], sc: [1] };
  const h = new TextDecoder("latin1").decode(await file.slice(0, 1024).arrayBuffer());
  if (!h.includes("%PDF-")) { if (h.startsWith("PK\x03\x04")) { const t = await textOf(file); return { n: 0, p: t ? [t] : [], sc: [] }; } const t = /\.(txt|text)$/i.test(file.name) || file.type === "text/plain" ? (await import("./office-in.js")).decode(new Uint8Array(await file.slice(0, ALL * 4).arrayBuffer())).slice(0, ALL) : ""; return { n: 0, p: t ? [t] : [], sc: [] }; }
  const task = await openBlob(file), o = { n: 0, p: [], sc: [] }; let sum = 0;
  try {
    let d; try { d = await task.promise; } catch (e) { if (/Password|InvalidPDF|FormatError/.test(e?.name)) return o; throw e; } // locked or broken: there is nothing to read
    o.n = d.numPages;
    for (let i = 1; i <= d.numPages; i++) {
      if (!step(i, d.numPages)) return null; let s = "";
      try { const p = await d.getPage(i), its = (await items(p)).items; s = rows(its).map((r) => r.segs.map((g) => g.text).join("  ")).join("\n"); if (few(s)) s = its.map((x) => x.s).join(" "); if (hasRtl(s)) s = await pageText(p, false); p.cleanup(); } catch { /* one broken page: the others are read */ }
      if (sum + s.length > ALL) { o.cut = true; break; } sum += s.length; o.p.push(s); if (few(s)) o.sc.push(i); await breath();
    }
  } finally { task.destroy().catch(() => {}); }
  return o;
}
/** Reads the pages in `list` from the picture of the page, with the reader on this device. each(page, text) after every page, say(done 0..1, page) while it works. */
export async function readScan(file, list, langs, each, say) {
  let blob = file; if (isPic(file)) { const { PDFDocument } = await L.lib(), d = await PDFDocument.create(), im = await uprightPic(d, new Uint8Array(await file.arrayBuffer())), k = Math.min(1, 842 / Math.max(im.width, im.height)); d.addPage([im.width * k, im.height * k]).drawImage(im, { x: 0, y: 0, width: im.width * k, height: im.height * k }); blob = new Blob([await d.save()], { type: "application/pdf" }); }
  const task = await openBlob(blob);
  try { const d = await task.promise; for (const [i, n] of list.entries()) { say(i / list.length, n); const p = await d.getPage(n), t = await pageText(p, false, { ocr: "always", langs, onProgress: (x) => say((i + x) / list.length, n) }); p.cleanup(); await each(n, t); } } finally { task.destroy().catch(() => {}); }
}
