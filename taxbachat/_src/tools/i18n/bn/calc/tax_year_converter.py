"""Bengali page bn/tax-year-converter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/year-labels.js."""
import config as C

from tools.i18n.bn.ui import SHORT
from tools.i18n.rx import D, LNK as _LNK

Y = C.TAX_YEAR

PAGE = dict(
    name="কোন বছর? কর বছর আর মূল্যায়ন বছর",
    title=f"কোন বছর? কর বছর, আর্থিক বছর আর মূল্যায়ন বছর (AY), বাংলায় | {C.SITE_NAME}",
    desc="কোনো তারিখ বা আর্থিক বছর লিখুন: সেই আয় কোন বছরের, তার পুরনো মূল্যায়ন বছর (AY) কী, আর কোন আয়কর আইন প্রযোজ্য।",
    blurb="তারিখ থেকে আর্থিক বছর, পুরনো মূল্যায়ন বছর (AY) আর প্রযোজ্য আইন।",
    h1="কোন বছর? কর বছর আর মূল্যায়ন বছর",
    lede="যে তারিখে আয় হয়েছে তা লিখুন, বা কোনো আর্থিক বছর। আপনি দেখবেন আয় কোন বছরের, তার পুরনো মূল্যায়ন বছর (assessment year) "
         "কী যদি থাকে, আর কোন আইন প্রযোজ্য। 1 এপ্রিল 2026 থেকে আয়কর আইন, 2025 শুধু কর বছরের (tax year) কথা বলে: "
         "তাতে মূল্যায়ন বছর নেই।",
    small=f"আর্থিক বছর 1 এপ্রিল থেকে 31 মার্চ পর্যন্ত চলে। এই পাতা 2000-01 থেকে {Y} পর্যন্ত বছর জানায়। বছরের মাঝখানে শুরু হওয়া ব্যবসার প্রথম "
          "কর বছর ছোট হয়, কিন্তু নাম একই থাকে। " + SHORT,
    secs=[("নিয়ম", [
        "1 এপ্রিল 2025 থেকে 31 মার্চ 2026 পর্যন্ত আয়: আর্থিক বছর 2025-26 (পূর্ববর্তী বছর, previous year), মূল্যায়ন বছর 2026-27, আয়কর আইন, 1961।",
        "1 এপ্রিল 2026 থেকে 31 মার্চ 2027 পর্যন্ত আয়: কর বছর 2026-27, কোনো মূল্যায়ন বছর নেই, আয়কর আইন, 2025।",
        "1961-র আইনে এক আর্থিক বছরের (পূর্ববর্তী বছর) আয়ে পরের বছরে, মানে মূল্যায়ন বছরে, কর লাগত: 2025-26-এর আয়ের মূল্যায়ন বছর 2026-27।",
        "2025-এর আইন এই দুই শব্দের জায়গায় কর বছর রাখে: সেই আর্থিক বছরই যাতে আয় হয়েছে। আয়কর বিভাগের FAQ অনুযায়ী "
        "1 এপ্রিল 2026-এর আগে শুরু হওয়া সব কর বছরে 1961-র আইনের বিধান প্রযোজ্য থাকবে।"]),
          ("মনে রাখুন", [
        "2026-এ 2025-26-এর আয়ের রিটার্ন জমা দিলে 1961-র আইন প্রযোজ্য: আর্থিক বছর 2025-26, মূল্যায়ন বছর 2026-27।",
        "“কর বছর 2026-27” আর “AY 2026-27” এক নয়। AY 2026-27 আর্থিক বছর 2025-26-এর আয়ের পুরনো নাম; কর বছর 2026-27 "
        "1 এপ্রিল 2026 থেকে 31 মার্চ 2027 পর্যন্ত আয়।",
        "প্রতি বছরের রিটার্নের সময়সীমা আছে: প্রথমে বিলম্বিত (belated) আর সংশোধিত (revised) রিটার্ন, তারপর আপডেটেড রিটার্ন (ITR-U)। "
        "সেগুলি পেরিয়ে গেলে সেই বছর শুধু নোটিস বা দেরি মকুবের (condonation) মাধ্যমে খোলে।"])])

W = {}

E = {
    # tax-year-converter (static/t/year-labels.js)
    "When was the income earned?": "আয় কবে হয়েছে?",
    "Look up by": "কী দিয়ে খুঁজবেন", "A date": "একটি তারিখ", "A financial year": "একটি আর্থিক বছর",
    "Date the income was earned": "যে তারিখে আয় হয়েছে",
    "A salary month, a sale date, the day interest was credited": "বেতনের মাস, বিক্রির তারিখ, বা যেদিন সুদ অ্যাকাউন্টে এসেছে",
    "Or a financial year": "বা কোনো আর্থিক বছর",
    "Like 2021-22; used when you pick “A financial year”": "যেমন 2021-22; তখন কাজে লাগে যখন আপনি “একটি আর্থিক বছর” বাছেন",
    "Your year": "আপনার বছর",
    "Enter a date or a financial year.": "কোনো তারিখ বা আর্থিক বছর লিখুন।",
    "Enter a financial year, like 2021-22.": "কোনো আর্থিক বছর লিখুন, যেমন 2021-22।",
    "That isn’t a financial year. Type it like 2021-22: two years in a row.": "এটা আর্থিক বছর নয়। এটা 2021-22-এর মতো লিখুন: পরপর দুটি বছর।",
    "Enter the date the income was earned.": "যে তারিখে আয় হয়েছে তা লিখুন।",
    "That isn’t a real date. Pick it from the calendar.": "এটা আসল তারিখ নয়। ক্যালেন্ডার থেকে বেছে নিন।",
    "Date or year": "তারিখ বা বছর", "Year": "বছর", "Law": "আইন", "Assessment year": "মূল্যায়ন বছর",
    "Financial year (previous year)": "আর্থিক বছর (পূর্ববর্তী বছর)",
    "Income-tax Act, 2025": "আয়কর আইন, 2025", "Income-tax Act, 1961": "আয়কর আইন, 1961",
    "None: the 2025 Act dropped the term": "কোনোটাই নয়: 2025-এর আইন এই শব্দটা তুলে দিয়েছে",
    "The belated and revised windows have closed; an updated return may still be open.":
        "বিলম্বিত (belated) আর সংশোধিত (revised) রিটার্নের সময়সীমা পেরিয়ে গেছে; আপডেটেড রিটার্ন (updated return) এখনও খোলা থাকতে পারে।",
}

P = [
    # copied result lines, "label: value", where the value is itself a pattern (TB.msg would translate only the label)
    (r"^(Financial year \(previous year\)|Assessment year|Tax year|Year|Date or year|Law): (.+)$", "$1: $2"),
    # tax-year-converter
    (r"^Financial year (\d{4}-\d{2})$", "আর্থিক বছর $1"),
    (r"^Earned on " + D + r"$", "আয়ের তারিখ: $1"),
    (r"^Tax year (\d{4}-\d{2}): <em>not added yet</em>$", "কর বছর $1: <em>এখনও যোগ করা হয়নি</em>"),
    (r"^This site covers income up to tax year (\d{4}-\d{2}) \(to " + D + r"\)\. Rates and dates for (\d{4}-\d{2}) will be added once they are announced\.$",
     "এই সাইট কর বছর $1 ($2 পর্যন্ত) পর্যন্ত আয় জানায়। $3-এর হার আর তারিখ ঘোষণা হলে যোগ করা হবে।"),
    (r"^Financial year (\d{4}-\d{2}): <em>older than this page covers</em>$", "আর্থিক বছর $1: <em>এই পাতার সীমার চেয়ে পুরনো</em>"),
    (r"^This page goes back to (\d{4}-\d{2})\. Under the 1961 Act the assessment year is the next year: (\d{4}-\d{2})\.$",
     "এই পাতা $1 পর্যন্ত পেছনে যায়। 1961-র আইনে মূল্যায়ন বছর হল পরের বছর: $2।"),
    (r"^Tax year <em>(\d{4}-\d{2})</em>, under the Income-tax Act, 2025$", "কর বছর <em>$1</em>, আয়কর আইন, 2025 অনুযায়ী"),
    (r"^The 2025 Act has no assessment year: income earned from " + D + r" to " + D + r" is tax year (\d{4}-\d{2}), and that is the label on its return\.$",
     "2025-এর আইনে মূল্যায়ন বছর নেই: $1 থেকে $2 পর্যন্ত আয় কর বছর $3-এর, আর তার রিটার্নে এই নামই থাকে।"),
    (r"^Tax year (\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "কর বছর $1 ($2 থেকে $3)"),
    (r"^(\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "$1 ($2 থেকে $3)"),
    (r"^The return for (\d{4}-\d{2}) is due by " + D + r" for most people\.$", "বেশিরভাগ মানুষের জন্য $1-এর রিটার্ন $2-এর মধ্যে জমা দিতে হবে।"),
    (r"^Work out the tax: the " + _LNK + r"income tax calculator(</a>), " + _LNK + r"old or new regime(</a>) and the " + _LNK + r"advance tax calculator(</a>)\.$",
     "কর বের করুন: $1আয়কর ক্যালকুলেটর$2, $3পুরনো না নতুন ব্যবস্থা$4 আর $5অগ্রিম কর ক্যালকুলেটর$6।"),
    (r"^Financial year (\d{4}-\d{2}): <em>assessment year (\d{4}-\d{2})</em>, under the Income-tax Act, 1961$",
     "আর্থিক বছর $1: <em>মূল্যায়ন বছর $2</em>, আয়কর আইন, 1961 অনুযায়ী"),
    (r"^Income of a financial year before 2026-27 is taxed under the 1961 Act, in the next year, the assessment year\. Returns and notices for it say AY (\d{4}-\d{2}), even when they are filed or sent after 1 April 2026\.$",
     "2026-27-এর আগের আর্থিক বছরের আয়ে 1961-র আইন অনুযায়ী পরের বছরে, মানে মূল্যায়ন বছরে, কর লাগে। তার রিটার্ন আর নোটিসে AY $1 লেখা থাকে, সেগুলি 1 এপ্রিল 2026-এর পরে জমা বা পাঠানো হলেও।"),
    (r"^A belated 2025-26 return is open until " + D + r"; a filed one can be revised until " + D + r"\.$",
     "2025-26-এর বিলম্বিত (belated) রিটার্ন $1 পর্যন্ত জমা দেওয়া যায়; জমা দেওয়া রিটার্ন $2 পর্যন্ত সংশোধন (revise) করা যায়।"),
    (r"^The belated window closed on " + D + r"; a filed return can be revised until " + D + r"\.$",
     "বিলম্বিত (belated) রিটার্নের সময়সীমা $1-এ পেরিয়ে গেছে; জমা দেওয়া রিটার্ন $2 পর্যন্ত সংশোধন (revise) করা যায়।"),
    (r"^See " + _LNK + r"your 2025-26 options today(</a>)\.$", "দেখুন: $1আজ 2025-26-এর জন্য আপনার বিকল্প$2।"),
    (r"^Belated and revised returns for (\d{4}-\d{2}) have closed\. An updated return \(ITR-U\) is open until " + D + r", at extra tax\.$",
     "$1-এর বিলম্বিত (belated) আর সংশোধিত (revised) রিটার্নের সময়সীমা পেরিয়ে গেছে। আপডেটেড রিটার্ন (ITR-U) $2 পর্যন্ত খোলা, বাড়তি করসহ।"),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated \(ITR-U, which ran until " + D + r"\)\.$",
     "$1-এর রিটার্ন জমা বা বদলের সব সময়সীমা পেরিয়ে গেছে: বিলম্বিত, সংশোধিত আর আপডেটেড (ITR-U, যা $2 পর্যন্ত খোলা ছিল)।"),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated return\.$",
     "$1-এর রিটার্ন জমা বা বদলের সব সময়সীমা পেরিয়ে গেছে: বিলম্বিত, সংশোধিত আর আপডেটেড রিটার্ন।"),
    (r"^See the " + _LNK + r"revised return checker(</a>) and the " + _LNK + r"updated return calculator(</a>)\.$",
     "দেখুন: $1সংশোধিত রিটার্ন যাচাই$2 আর $3আপডেটেড রিটার্ন ক্যালকুলেটর$4।"),
    (r"^For a notice about this year, see the " + _LNK + r"notice explainer(</a>)\.$", "এই বছরের কোনো নোটিসের জন্য $1নোটিসের ব্যাখ্যা$2 দেখুন।"),
    (r"^Checked as on " + D + r"\. Information, not advice\.$", "$1-এর অবস্থা অনুযায়ী। এটি তথ্য, পরামর্শ নয়।"),
    (r"^Financial year (\d{4}-\d{2}) is assessment year (\d{4}-\d{2}) \(Income-tax Act, 1961\)\.$", "আর্থিক বছর $1-এর মূল্যায়ন বছর $2 (আয়কর আইন, 1961)।"),
    (r"^Income from " + D + r" is tax year (\d{4}-\d{2}) \(Income-tax Act, 2025, no assessment year\)\.$",
     "$1 থেকে হওয়া আয় কর বছর $2-এর (আয়কর আইন, 2025, কোনো মূল্যায়ন বছর নেই)।"),
]
