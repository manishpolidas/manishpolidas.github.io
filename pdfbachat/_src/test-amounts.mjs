// node pdfbachat/_src/test-amounts.mjs : is every amount read as what was typed, and is everything else asked about? For assets/lib/amount.js and all that reads money with it.
// It needs no browser. It exits with 1 when something is wrong.
import fs from "node:fs";
// The modules touch the page when they are loaded, so a page that takes everything stands in for it.
const any = new Proxy(function () {}, { get: (_, k) => (k === Symbol.toPrimitive ? () => "" : k === Symbol.iterator ? function* () {} : k === "then" ? undefined : any), apply: () => any, construct: () => any, set: () => true, has: () => true });
Object.assign(globalThis, { window: globalThis, top: globalThis, document: any, localStorage: { getItem: () => null }, addEventListener() {}, matchMedia: () => any, MutationObserver: any, location: { pathname: "/", href: "http://localhost/", origin: "http://localhost", search: "" } });
const lib = (f) => import(`../assets/lib/${f}.js`), { amount, numberOf, SAY } = await lib("amount"), bad = []; let count = 0;
const is = (what, got, want) => { count++; if (!Object.is(got, want)) bad.push(`${what}: ${got}, and should be ${want}`); };
const read = (s, how) => { const a = amount(s, how); return a.empty ? null : a.bad ? "asks" : a.n; }, all = (rows, how, name = "") => { for (const [s, want] of rows) is(`${name}"${s}"`, read(s, how), want); };

// 1. Read as typed
const SAME = [["410", 410], [" 410 ", 410], ["₹410", 410], ["₹ 410", 410], ["Rs. 410", 410], ["Rs 410", 410], ["Rs.410", 410], ["rs410", 410], ["RS. 1,200.50", 1200.5], ["INR 410", 410], ["410 INR", 410], ["410 Rs", 410], ["410₹", 410], ["₹.50", 0.5], ["Rs.50", 50], ["410/-", 410], ["₹410/-", 410], ["Rs. 410/- only", 410], ["410 only", 410], ["410/=", 410], ["410.-", 410], ["410,-", 410],
  ["1,200.50", 1200.5], ["1.200,50", 1200.5], ["1 200", 1200], ["1\u00a0200", 1200], ["1\u202f200,50", 1200.5], ["1 200.50", 1200.5], ["1'200.50", 1200.5], ["1’200", 1200], ["1,20,000", 120000], ["1,20,000.75", 120000.75], ["1 20 000", 120000], ["12,34,567", 1234567], ["1,234,567", 1234567], ["1.234.567", 1234567], ["1.234.567,89", 1234567.89], ["1,234,567.891", 1234567.891], ["1.200,500", 1200.5], ["1,00,00,000", 10000000],
  ["0", 0], ["0.00", 0], ["007", 7], ["5.", 5], ["5,", 5], [".5", 0.5], [",5", 0.5], ["0,5", 0.5], ["0,125", 0.125], ["12,5", 12.5], ["12,50", 12.5], ["1,20", 1.2], ["2.125", 2.125], ["0.005", 0.005], ["१२०", 120], ["१,२०,०००", 120000], ["১২০", 120], ["١٢٠", 120], ["١٬٢٠٠٫٥", 1200.5], ["１２０", 120], ["\u200e410", 410], ["9999999999999", 9999999999999], ["", null], ["   ", null]];
all(SAME, { cur: "INR" });
// 2. Two ways to read it: the page says which mark it writes
all([["1,200", 1200], ["1.200", 1.2]], { dec: "." }); all([["1,200", 1.2], ["1.200", 1200], ["12.50", 12.5], ["1.234,5", 1234.5], ["0.125", 0.125]], { dec: "," });
// 3. Asked about, never 0 and never a part of it
const ASK = ["abc", "1,2O0", "4l0", "O", "12 boxes", "2 kg", "410 per kg", "410/kg", "10-20", "-5", "−5", "+5", "(410)", "1e5", "0x10", "1,2,3", "1,2345", "1,20,00", "12,3456", "1200,500", "1.2.3", "1.200.50", "63.437,", "1,200.50.5", "1.200,50,5", "1 2", "4 10", "1  2 3", "1'20", "10²", "①", "½", "5½", "₹", "Rs.", "-", ".", ",", "₹₹410", "410 Rs 20", "410=", "=410", "#410", "$410", "€ 410", "USD 410", "410%", "1,20,000,00", "٫", "12345678901234", "NaN", "Infinity", "null"];
for (const s of ASK) is(`"${s}"`, read(s, { cur: "INR" }), "asks"); is("words", amount("abc").bad, SAY); is("a box says", SAY.startsWith("Type only the number, such as 410"), true);
all([["₹5", "asks"], ["5", 5]], { cur: "" }, "a quantity "); all([["5%", 5], ["5 %", 5], ["12,5%", 12.5], ["%", "asks"], ["5%%", "asks"]], { cur: "", unit: "%" }, "a percentage ");
all([["$410", 410], ["€ 1.200,50", 1200.5], ["USD 410", 410], ["410 kr", 410], ["CHF 1'200.50", 1200.5], ["R$ 5", 5], ["zł 5", 5], ["abc 410", "asks"]], { cur: "any" });
is("nothing", numberOf(""), null); is("no number", Number.isNaN(numberOf("abc")), true);

// 4. Every currency of the site, with its own sign and code
const { purse, currencies } = await lib("currency"), D = await lib("dues");
for (const [code] of currencies()) { const { sign, dec } = purse(code, "en-US"); for (const s of [`${sign}410`, `${sign} 410`, `410 ${sign}`, `${code} 410`, `410 ${code}`]) { if (sign !== "K" || !s.includes("K")) is(`any "${s}"`, read(s, { cur: "any" }), 410); /* 410 K can be 410 thousand */ if (code !== "INR") is(`${code} "${s}"`, purse(code, "en-US").money(s).n, 410 * 10 ** dec); } }
// 5. The books that count in whole paise or cents. They read one comma or dot with one or two digits after it as the invoice does. What can be read in two ways, they ask about
const rs = (s) => { const a = D.money(s); return a.bad ? "asks" : a.n; };
for (const [s, want] of [["₹410", 41000], ["Rs. 410", 41000], ["410/-", 41000], ["1,200.50", 120050], ["1.200,50", 120050], ["1 200", 120000], ["1,20,000", 12000000], ["99.5", 9950], [".5", 50], ["२५०", 25000], ["99,50", 9950], ["1,5", 150], ["1 234,56", 123456], ["1,20", 120], ["0,50", 50], ["1,234", 123400], ["1,2O0", "asks"], ["abc", "asks"], ["0", "asks"], ["", "asks"], ["1.234", "asks"], ["-5", "asks"], ["$5", "asks"], ["12345678901", "asks"], ["1.200", "asks"]]) is(`dues "${s}"`, rs(s), want);
const cents = (code, way, s) => { const a = purse(code, way).money(s); return a.bad ? "asks" : a.n; };
for (const [c, w, s, want] of [["EUR", "de-DE", "1.200,50", 120050], ["EUR", "de-DE", "1.200", 120000], ["EUR", "de-DE", "€ 12,5", 1250], ["EUR", "de-DE", "12.50", 1250], ["EUR", "de-DE", "1.5", 150], ["EUR", "de-DE", "1,200.50", 120050], ["USD", "en-US", "$1,200.50", 120050], ["USD", "en-US", "1,200", 120000], ["USD", "en-US", "12,50", 1250], ["USD", "en-US", "1 234,56", 123456], ["USD", "en-US", "1,2345", "asks"], ["INR", "en-IN", "1,5", 150], ["INR", "en-IN", "1 234,56", 123456], ["INR", "en-IN", "1,234", 123400], ["INR", "en-IN", "1,20,00", "asks"], ["JPY", "ja-JP", "1,5", "asks"], ["USD", "en-US", "1.234", "asks"], ["JPY", "ja-JP", "¥1,200", 1200], ["JPY", "ja-JP", "1200.5", "asks"], ["KWD", "en-US", "1.234", 1234], ["CHF", "de-CH", "1’200.50", 120050], ["SEK", "sv-SE", "1 200,50 kr", 120050], ["USD", "en-US", "₹5", "asks"]]) is(`${c} ${w} "${s}"`, cents(c, w, s), want);
const { paise } = await lib("claim"); for (const [s, want] of [["1,5", 150], ["1 234,56", 123456], ["99,50", 9950], ["1,234", 123400], ["1,23,456.50", 12345650], ["Rs 340/-", 34000], ["1,2O0", NaN], ["1,20,00", NaN], ["1.234", NaN], ["12 boxes", NaN], ["", null]]) is(`claim "${s}"`, paise(s), want);
// 6. Readers with rules of their own, for lists and printed papers: the plain cases have to agree, and a mistyped one is never a number
const { price } = await lib("print-cost"), pc = (s) => { const p = price(s); return !p || p.bad ? "asks" : Number(p.n) / 10 ** p.d; };
for (const [s, want] of [["410", 410], ["₹410", 410], ["Rs. 410", 410], ["410/-", 410], ["1,200.50", 1200.5], ["1.200,50", 1200.5], ["1 200", 1200], ["1,20,000", 120000], ["abc", "asks"], ["1,2O0", "asks"]]) is(`print shop "${s}"`, pc(s), want);
const lines = (await lib("lines")).amount, ln = (s) => { const a = lines(s); return !a || a.bad ? "asks" : a.p; }; for (const [s, want] of [["410", 41000], ["₹410", 41000], ["Rs. 410", 41000], ["1,200.50", 120050], ["1,2O0", "asks"], ["abc", "asks"]]) is(`statement "${s}"`, ln(s), want);
// 7. No box goes back to a reader that takes the first digits and drops the rest
for (const f of ["business", "repeat", "challan", "order", "stock", "upicard", "dues", "receipt", "claim", "remind", "menu", "pack"]) { const t = fs.readFileSync(new URL(`../assets/lib/${f}.js`, import.meta.url), "utf8"); count++; if (/parseFloat\(/.test(t.replace(/parseFloat\(st\.\w+\)|parseFloat\(getComputedStyle\([^)]*\)[^)]*\)/g, ""))) bad.push(`${f}.js reads a number with parseFloat, which takes "1,2O0" for 1. Use amount.js`); }

if (bad.length) { console.error("Amounts:\n  " + bad.join("\n  ")); process.exit(1); } console.log(`Amounts: ${count} checks, all right.`); process.exit(0);
