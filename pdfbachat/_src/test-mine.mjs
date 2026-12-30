// node pdfbachat/_src/test-mine.mjs : does My papers sort a file rightly and read the day it ends? Tests assets/lib/mine-read.js with papers of many countries, and above all with dates it must not take.
// Every person, number and paper here is made up. It exits with 1 when a case fails.
// readDate lives with Household papers, whose module makes a few elements when it loads. Here they are nothing at all.
const none = new Proxy(function () {}, { get: (t, k) => (k === Symbol.toPrimitive ? () => "" : k === Symbol.iterator ? function* () {} : none), apply: () => none, construct: () => none, set: () => true });
Object.assign(globalThis, { document: none, window: none, top: none, addEventListener() {} });
const { kindOf, endDate, textOf } = await import("../assets/lib/mine-read.js");
let n = 0, bad = 0; const same = (a, b, what) => { n++; if (JSON.stringify(a) === JSON.stringify(b)) return; bad++; console.error(`FAIL ${what}\n  wanted ${JSON.stringify(b)}\n  got    ${JSON.stringify(a)}`); };
const NOW = "2026-12-30", t0 = performance.now();

/* ---------- 1. Kinds from the file name ---------- */
for (const row of `id: passport.pdf|Asha_Passport_front.jpg|AadhaarCard.pdf|aadhar-2024.pdf|PAN card.pdf|pan.jpg|voter id.pdf|Driving Licence Ravi.pdf|drivers_license.png|birth-certificate.pdf|BirthCertificate(1).pdf|caste certificate.pdf|Personalausweis.pdf|Führerschein.jpg|Reisepass Lena.pdf|carte d'identité.pdf|Carte_nationale_d’identité.pdf|passeport.pdf|acte de naissance.pdf|DNI.pdf|pasaporte Luis.pdf|licencia de conducir.jpg|आधार कार्ड.pdf|पासपोर्ट.pdf|जन्म प्रमाण पत्र.pdf|जाति प्रमाण पत्र.pdf|جواز السفر.pdf|بطاقة الهوية.pdf|رخصة القيادة.jpg|Emirates ID.pdf|green card.pdf|marriage certificate.pdf
study: marksheet.pdf|10th_Marksheet.pdf|Class 12 mark sheet.pdf|DegreeCertificate.pdf|transcript.pdf|admit card.pdf|hall-ticket.pdf|TC transfer certificate.pdf|IELTS.pdf|I-20.pdf|Abiturzeugnis.pdf|Zeugnis 2020.pdf|relevé de notes.pdf|certificat de scolarité.pdf|expediente académico.pdf|अंकपत्र.pdf|अंक तालिका.pdf|شهادة التخرج.pdf|كشف درجات.pdf|school fee receipt.pdf
work: resume.pdf|Asha CV 2026.pdf|payslip-march.pdf|SalarySlip_Mar2026.pdf|offer letter.pdf|experience certificate.pdf|relieving_letter.pdf|Lebenslauf.pdf|Arbeitsvertrag.pdf|Gehaltsabrechnung 03.pdf|contrat de travail.pdf|bulletin de paie.pdf|contrato de trabajo.pdf|nómina marzo.pdf|वेतन पर्ची.pdf|नियुक्ति पत्र.pdf|عقد عمل.pdf|P45.pdf|biodata.pdf
money: bank statement.pdf|BankStatement_2026.pdf|passbook.jpg|Form16.pdf|form 16 2025.pdf|ITR-V.pdf|W2.pdf|1099.pdf|invoice 114.pdf|home loan.pdf|fixed deposit.pdf|credit_card_statement.pdf|Kontoauszug.pdf|Steuerbescheid 2025.pdf|Rechnung.pdf|relevé de compte.pdf|avis d'imposition.pdf|RIB.pdf|extracto bancario.pdf|factura 12.pdf|बैंक स्टेटमेंट.pdf|आयकर रिटर्न.pdf|كشف حساب.pdf|فاتورة.pdf|Visa card.pdf|bill.pdf
cover: insurance.pdf|car insurance 2026.pdf|health-insurance.pdf|Travel Insurance.pdf|LIC.pdf|policy_document.pdf|Krankenversicherung.pdf|Versicherungsschein.pdf|attestation d'assurance.pdf|assurance auto.pdf|póliza de seguro.pdf|बीमा.pdf|जीवन बीमा.pdf|وثيقة التأمين.pdf|تأمين صحي.pdf
health: prescription.pdf|blood test.pdf|BloodReport.pdf|x-ray.jpg|vaccination certificate.pdf|discharge_summary.pdf|medical certificate.pdf|hospital bill.pdf|Rezept.pdf|Impfpass.pdf|ordonnance.pdf|receta médica.pdf|टीकाकरण प्रमाण पत्र.pdf|जाँच रिपोर्ट.pdf|تقرير طبي.pdf|وصفة طبية.pdf|MRI.pdf
travel: visa.pdf|e-visa.pdf|eTicket.pdf|boarding pass.pdf|train tickets.pdf|hotel booking.pdf|itinerary.pdf|student visa.pdf|Bordkarte.pdf|Visum.pdf|carte d'embarquement.pdf|billet d'avion.pdf|tarjeta de embarque.pdf|visado.pdf|रेल टिकट.pdf|वीज़ा.pdf|تأشيرة.pdf|تذكرة طيران.pdf
home: rent agreement.pdf|RentAgreement2026.pdf|lease.pdf|sale-deed.pdf|electricity bill.pdf|water_bill.pdf|property tax.pdf|Mietvertrag.pdf|Stromrechnung.pdf|quittance de loyer.pdf|contrat de location.pdf|contrato de alquiler.pdf|recibo de luz.pdf|किरायानामा.pdf|बिजली बिल.pdf|عقد الإيجار.pdf|فاتورة الكهرباء.pdf
other: scan0001.pdf|IMG_2043.jpg|document.pdf|notes.txt|company plan.pdf|panorama.jpg|japan.pdf|cvs.pdf|landscape.png|ribbon.pdf|holiday.jpg|passport insurance.pdf||certificate.pdf|leasehold ideas.pdf`.split("\n")) { const [k, l] = row.split(/: (.*)/s); for (const f of l.split("|")) same(kindOf(f, ""), k, `kind of "${f}"`); }

/* ---------- 2. Kinds from the text, and the name before the text ---------- */
for (const [k, f, t] of [
  ["id", "scan1.pdf", "REPUBLIC OF EXAMPLE\nPASSPORT\nNationality EXAMPLIAN\nDate of birth 17/04/1999"],
  ["id", "scan.pdf", "Republic of Example\n\nPassport\n\nDate of issue"], ["money", "a.pdf", "Lake Tea Works\nINVOICE\nNo. 7"], ["home", "a.pdf", "LEASE\nmade between two people"], ["other", "a.pdf", "The invoice is in the post"],
  ["money", "doc.pdf", "Account Statement\nOpening balance 100.00\nClosing balance 90.00\nIFSC EXAM0000001"],
  ["work", "doc.pdf", "Lake Tea Works\nPayslip for March 2026\nEmployee code 12\nNet pay 20,000\nBank account ending 1111\nPAN ABCDE0000F"],
  ["cover", "doc.pdf", "Motor Insurance Certificate\nPolicy no 1\nSum insured 1,00,000\nPremium 900"],
  ["home", "bill.pdf", "Electricity bill\nMeter number 55\nConsumer number 77"],
  ["home", "a.pdf", "RENT AGREEMENT between the landlord Asha Rao and the tenant Ravi Sen"],
  ["health", "a.pdf", "Sunrise Clinic\nPatient name Ravi Sen\nBlood test\nHaemoglobin 13.1"],
  ["travel", "a.pdf", "Boarding pass\nPassenger RAO ASHA\nFlight EX 101"],
  ["study", "a.pdf", "Statement of marks\nSemester 3\nRoll number 9"],
  ["home", "a.pdf", "Mietvertrag zwischen Lena Muster und Jan Beispiel"],
  ["cover", "a.pdf", "Attestation d’assurance habitation"],
  ["work", "a.pdf", "عقد عمل بين الطرفين"],
  ["home", "a.pdf", "किरायानामा\nमकान मालिक और किरायेदार"],
  ["id", "passport.pdf", "Hotel booking Flight ticket Boarding pass Passenger PNR"], ["cover", "Insurance.pdf", "Hospital Patient Blood test"],
  ["other", "a.pdf", "Dear Sir, please find the plan for the garden. Thank you."], ["other", "a.pdf", "A letter about my school and my doctor and the bank."],
  ["other", "a.pdf", "Travel insurance for the boarding pass"], ["other", "a.pdf", ""], ["other", null, undefined], ["other", "a.pdf", "The pandemic plan of the company in Spain"],
]) same(kindOf(f, t), k, `kind of the text "${String(t).slice(0, 50)}"`);

/* ---------- 3. The day it ends: text => date | words beside it ---------- */
for (const [t, v, say] of [
  ["Date of expiry: 14/03/2027", "2027-03-14", "Date of expiry"], ["Date of Expiry 14-03-2027", "2027-03-14", "Date of Expiry"], ["DATE OF EXPIRY\n14.03.2027", "2027-03-14", "DATE OF EXPIRY"],
  ["Expiry date: 03/14/2027", "2027-03-14", "Expiry date"], ["Expires: March 14, 2027", "2027-03-14", "Expires"], ["Expires on 14 March 2027", "2027-03-14", "Expires on"], ["This card expires on the 14th of March, 2027.", "2027-03-14", "expires on"],
  ["Valid until 14 Mar 2027", "2027-03-14", "Valid until"], ["valid till 14-Mar-2027", "2027-03-14", "valid till"], ["Valid upto: 14-Mar-27", "2027-03-14", "Valid upto"], ["Valid up to midnight of 14 March 2027", "2027-03-14", "Valid up to"], ["VALID THRU 2027-03-14", "2027-03-14", "VALID THRU"], ["Validity : 14/03/2027", "2027-03-14", "Validity"],
  ["Renew before 14 March 2027", "2027-03-14", "Renew before"], ["Renewal date 2027/03/14", "2027-03-14", "Renewal date"], ["To be renewed by 14 March 2027", "2027-03-14", "To be renewed by"], ["Not valid after 14 March 2027", "2027-03-14", "Not valid after"], ["EXP 03/14/2027", "2027-03-14", "EXP"], ["Expiration Date\t03/14/2027", "2027-03-14", "Expiration Date"],
  ["Policy end date: 14 March 2027 23:59", "2027-03-14", "Policy end date"], ["Insurance Upto : 14-Mar-2027", "2027-03-14", "Insurance Upto"], ["Date of expiry 14 MAR/MARS 2027", "2027-03-14", "Date of expiry"], ["Valid until Sunday, 14 March 2027", "2027-03-14", "Valid until"], ["Expiry date 14 / 03 / 2027", "2027-03-14", "Expiry date"], ["Date of expiry 14 03 2027", "2027-03-14", "Date of expiry"],
  ["Date of expiry of passport: 14/03/2027", "2027-03-14", "Date of expiry"], ["Expiry date 03/03/2027", "2027-03-03", "Expiry date"], ["Admit Until Date: 2027 March 14", "2027-03-14", "Admit Until Date"], ["Expiry: 29/02/2028", "2028-02-29", "Expiry"], ["Expiry: 14/03/28", "2028-03-14", "Expiry"], ["4a. 15.03.2017 4b. 14.03.2027", "2027-03-14", "4b"],
  // Which way round is printed beside it
  ["Date of expiry (DD/MM/YYYY): 03/04/2027", "2027-04-03", "Date of expiry"], ["Expiration date (MM/DD/YYYY) 03/04/2027", "2027-03-04", "Expiration date"], ["Expiry date 03/04/2027 (dd/mm/yyyy)", "2027-04-03", "Expiry date"], ["Gültig bis (TT.MM.JJJJ): 03.04.2027", "2027-04-03", "Gültig bis"], ["Date d’expiration (JJ/MM/AAAA) 03/04/2027", "2027-04-03", "Date d’expiration"],
  // From one day to another
  ["Period of insurance: 15/03/2026 to 14/03/2027", "2027-03-14", "Period of insurance"], ["Period of Insurance From 00:01 hrs on 15 March 2026 To midnight on 14 March 2027", "2027-03-14", "Period of Insurance"], ["Valid from 15-03-2026 to 14-03-2027", "2027-03-14", "Valid from"], ["Valid from 15-03-2026 Valid to 14-03-2027", "2027-03-14", "Valid to"], ["Validity 15/03/2026 - 14/03/2027", "2027-03-14", "Validity"], ["Gültig vom 15.03.2026 bis 14.03.2027", "2027-03-14", "Gültig vom"], ["Valable du 15/03/2026 au 14/03/2027", "2027-03-14", "Valable du"], ["the lease starting on 1 April 2026 and ending on 28 February 2027", "2027-02-28", "ending on"],
  // Words in a row, dates in a row
  ["Date of Issue  Date of Expiry\n15/03/2017  14/03/2027", "2027-03-14", "Date of Expiry"], ["Date of Expiry\tDate of Issue\n14/03/2027\t15/03/2017", "2027-03-14", "Date of Expiry"], ["Date of issue / Date of expiry: 15/03/2017 / 14/03/2027", "2027-03-14", "Date of expiry"], ["Date of birth\nDate of issue\nDate of expiry\n17/04/1999\n15/03/2017\n14/03/2027", "2027-03-14", "Date of expiry"],
  ["Number\tExpiry date\tPlace\nA1\t14/03/2027\tPune", "2027-03-14", "Expiry date"], ["Start\tExpiry date\n15/03/2026\t14/03/2027", "2027-03-14", "Expiry date"], ["Date of issue: 15/03/2017\nDate of expiry: 14/03/2027\nDate of birth: 17/04/1999", "2027-03-14", "Date of expiry"], ["Date of issue:\nDate of expiry: 14/03/2027", "2027-03-14", "Date of expiry"],
  ["जारी करने की तिथि / Date of Issue\tसमाप्ति की तिथि / Date of Expiry\n15/03/2017\t14/03/2027", "2027-03-14", "समाप्ति की तिथि"],
  // Other languages
  ["समाप्ति की तिथि: 14/03/2027", "2027-03-14", "समाप्ति की तिथि"], ["वैधता तिथि १४/०३/२०२७", "2027-03-14", "वैधता तिथि"], ["14 मार्च 2027 तक वैध", "2027-03-14", "तक वैध"], ["यह कार्ड वैध 14-03-2027 तक", "2027-03-14", "वैध"], ["नवीनीकरण की तारीख 14 फ़रवरी 2027", "2027-02-14", "नवीनीकरण की तारीख"],
  ["Fecha de vencimiento: 14 de marzo de 2027", "2027-03-14", "Fecha de vencimiento"], ["Fecha de caducidad 14/03/2027", "2027-03-14", "Fecha de caducidad"], ["Válido hasta el 14-mar-2027", "2027-03-14", "Válido hasta el"], ["VÁLIDO HASTA 14 03 2027", "2027-03-14", "VÁLIDO HASTA"], ["Vigencia hasta 14 septiembre 2027", "2027-09-14", "Vigencia hasta"],
  ["Date d'expiration : 14/03/2027", "2027-03-14", "Date d'expiration"], ["Valable jusqu’au 1er août 2027", "2027-08-01", "Valable jusqu’au"], ["Fin de validité 14 février 2027", "2027-02-14", "Fin de validité"], ["Expire le 14 déc. 2027", "2027-12-14", "Expire le"],
  ["Gültig bis: 14.03.2027", "2027-03-14", "Gültig bis"], ["gültig bis zum 14. März 2027", "2027-03-14", "gültig bis zum"], ["Ablaufdatum 14. Mai 2027", "2027-05-14", "Ablaufdatum"], ["Gueltig bis 31.12.2027", "2027-12-31", "Gueltig bis"],
  ["تاريخ الانتهاء: 14/03/2027", "2027-03-14", "تاريخ الانتهاء"], ["تاريخ انتهاء الصلاحية ١٤/٠٣/٢٠٢٧", "2027-03-14", "تاريخ انتهاء الصلاحية"], ["صالح حتى 14 مارس 2027", "2027-03-14", "صالح حتى"], ["ساري المفعول حتى 2027-03-14", "2027-03-14", "ساري المفعول حتى"], ["ينتهي في 14 آذار 2027", "2027-03-14", "ينتهي في"],
  ["Expiry date 14/03/2027 - 15/03/2026", "2027-03-14", "Expiry date"], ["Validade: 14/03/2027", "2027-03-14", "Validade"], ["Data di scadenza 14 maggio 2027", "2027-05-14", "Data di scadenza"], ["Geldig tot 14 maart 2027", "2027-03-14", "Geldig tot"], ["有效期至 2027年3月14日", "2027-03-14", "有效期至"],
  // Several ends: the next to come, else the last
  ["Fitness upto 14-Mar-2030\nPUCC upto 20-Jan-2027\nInsurance upto 14-Mar-2027", "2027-01-20", "PUCC upto"], ["Valid until 14/03/2020. Valid until 14/03/2024.", "2024-03-14", "Valid until"], ["Expiry 03/04/2027. This card expires on 3 April 2027.", "2027-04-03", "expires on"], ["Previous policy expiry date: 14 January 2027\nExpiry date: 14 March 2027", "2027-03-14", "Expiry date"],
  // Two ways round, or not an end
  ["Date of expiry: 03/04/2027", null], ["Valid until 3.4.2027", null], ["Expiry 03-04-27", null], ["Valid from 15/03/2026 to 04/03/2027", null], ["Expiry: 25/12/31", null], ["Expiry: 31/12/28", null], ["Last renewal date: 14/03/2027", null], ["Date of renewal 14/03/2024", null], ["Renewed on 14/03/2024", null], ["Last renewed on 14 March 2024", null], ["Expiry date 03/04/2027\nRenew before 14 March 2027", null],
  ["Date of birth: 14/03/1999", null], ["DOB 14 March 1999", null], ["Date of issue: 14/03/2027", null], ["Issued on 14 March 2026", null], ["14 March 2027", null], ["", null], ["Geburtsdatum 14.03.1999", null], ["जन्म तिथि: 14/03/1999", null], ["تاريخ الميلاد 14/03/1999", null], ["Date de naissance : 14/03/1999", null], ["जारी करने की तिथि 14/03/2020", null],
  ["Date of issue Date of expiry\n14/03/2027", null], ["Start Expiry date\n15/03/2026 14/03/2027", null], ["Date of expiry\nPlace of issue\nPune 14/03/2027", null], ["Expiry: see the back. Printed 14/03/2027", null], ["Valid for 10 years from 14/03/2027", null], ["Valid from 14/03/2027", null], ["Validity 3 years from 14/03/2024", null], ["for the year ending on 31 March 2027", null], ["Statement for the period ended 31/03/2026", null],
  ["Previous policy expiry date: 14 January 2027", null], ["Offer valid until 14 January 2027", null], ["Exp: 14/03/2019 to 20/05/2024", null], ["invalid until 14/03/2027", null], ["Expiry: 31/02/2027", null], ["Expiry: 32/13/2027", null], ["Valid until 14/03/2099", null], ["समाप्ति तिथि २०८३-११-३०", null], ["تاريخ الانتهاء 1448/09/05", null], ["Valid until further notice", null], ["Validity 14/03/2027/55", null], ["Due date 14/03/2027", null], ["Expiry 03/2027", null], ["Number\tExpiry date\nA1\tnone\nA2\t14/03/2027", null], ["4b. 14.03.2027", null], ["Expires 14 Foo 2027", null], ["Valid 14/03/2027", null], ["वैध 14/03/2027 से", null],
]) same(endDate(t, NOW), v ? { v, say } : null, `end in ${JSON.stringify(t)}`);

/* ---------- 4. The lines of code ---------- */
const val = (s) => [...s].reduce((a, c, i) => a + (c === "<" ? 0 : parseInt(c, 36)) * [7, 3, 1][i % 3], 0) % 10, ck = (s) => s + val(s), pad = (s, z) => s.padEnd(z, "<");
const book = (e, dob = "990417", no = "Z0000001<") => `${pad("P<UTORAO<<ASHA<DEVI", 44)}\n${pad(ck(no) + "UTO" + ck(dob) + "F" + ck(e), 42)}<8`, card = (e) => `${pad("I<UTO" + ck("D00000001"), 30)}\n${pad(ck("990417") + "F" + ck(e) + "UTO", 29)}4\n${pad("RAO<<ASHA", 30)}`, M = "Machine-readable lines";
same(endDate(book("270403"), NOW), { v: "2027-04-03", say: M }, "passport lines"); same(endDate("Date of expiry 03/04/2027\n" + book("270403"), NOW), { v: "2027-04-03", say: M }, "the lines settle the order"); same(endDate("Date of Expiry 14/03/2027\n" + book("270314"), NOW), { v: "2027-03-14", say: "Date of Expiry" }, "printed and in the lines");
same(endDate(book("270403").replace(/\n/, " ").replace(/<</g, "< <"), NOW), { v: "2027-04-03", say: M }, "lines with spaces"); same(endDate(card("270403"), NOW), { v: "2027-04-03", say: M }, "card lines");
same(endDate(book("270403").replace("270403", "270408"), NOW), null, "a misread end"); same(endDate(book("270403").replace("990417", "990411"), NOW), null, "a misread birth"); same(endDate(book("271303"), NOW), null, "month 13"); same(endDate(book("990403"), NOW), null, "an end in 2099");
same(endDate("Expiry 2027-03-14", new Date().getFullYear() ? undefined : ""), { v: "2027-03-14", say: "Expiry" }, "without today");

/* ---------- 5. The words of a file ---------- */
const file = (b, name, type = "") => new File([b], name, { type });
same(await textOf(file("Valid until\r\n14 March 2027", "a.txt")), "Valid until\n14 March 2027", "a text file"); same(await textOf(file("é".repeat(5e4), "a.txt")), "é".repeat(4e4), "a long text file"); same(await textOf(file(new Uint8Array([0x47, 0xfc, 0x6c, 0x74]), "a.txt")), "Gült", "an old text file");
same(await textOf(file(new Uint8Array([0xff, 0xd8, 0xff, 1]), "a.jpg", "image/jpeg")), "", "a picture"); same(await textOf(file("", "a.txt")), "", "an empty file"); same(await textOf(file("PK\x03\x04 broken", "a.docx")), "", "a broken Word file"); same(await textOf(null), "", "no file");
const Zip = (await import("../assets/lib/own/zip.js")).default, z = new Zip(); z.file("word/document.xml", '<w:document><w:body><w:tbl><w:tr><w:tc><w:p><w:r><w:t>Date of issue</w:t></w:r></w:p></w:tc><w:tc><w:p><w:r><w:t>Expiry &amp; date</w:t></w:r></w:p></w:tc></w:tr></w:tbl><w:p><w:r><w:delText>gone</w:delText><w:t xml:space="preserve">A&#8217;s </w:t></w:r><w:r><w:t>paper</w:t></w:r></w:p></w:body></w:document>');
const made = await z.generateAsync({ type: "uint8array" }); same(await textOf(file(made, "a.docx")), "Date of issue\tExpiry & date\nA’s paper", "a Word file");

/* ---------- 6. Speed, on 40,000 letters ---------- */
const long = "Policy of Asha Rao, valid from the day on 12 rows and 03/04/2020. The insured may, until told so, keep 1.200 in the bank.\n".repeat(400).slice(0, 4e4); let ms = 1e9; for (let i = 0; i < 3; i++) { const t = performance.now(); endDate(long + "", NOW); kindOf("a.pdf", long); ms = Math.min(ms, performance.now() - t); }
n++; if (ms > 400) { bad++; console.error(`FAIL a long text took ${ms.toFixed()} ms`); }
console.log(`test-mine: ${n - bad} of ${n} cases right in ${((performance.now() - t0) / 1000).toFixed(1)} s, a long text in ${ms.toFixed()} ms.`); process.exit(bad ? 1 : 0);
