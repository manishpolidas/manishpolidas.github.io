"""Assamese page as/tax-year-converter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/year-labels.js."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import D, LNK as _LNK

Y = C.TAX_YEAR

PAGE = dict(
    name="কোনটো বছৰ? কৰ বৰ্ষ আৰু মূল্যায়ন বৰ্ষ",
    title=f"কোনটো বছৰ? কৰ বৰ্ষ, বিত্তীয় বৰ্ষ আৰু মূল্যায়ন বৰ্ষ (AY), অসমীয়াত | {C.SITE_NAME}",
    desc="এটা তাৰিখ বা বিত্তীয় বৰ্ষ দিয়ক: সেই আয় কোন বছৰৰ, তাৰ পুৰণি মূল্যায়ন বৰ্ষ (AY) কি, আৰু কোনখন আয়কৰ আইন প্ৰযোজ্য।",
    blurb="তাৰিখৰ পৰা বিত্তীয় বৰ্ষ, পুৰণি মূল্যায়ন বৰ্ষ (AY) আৰু প্ৰযোজ্য আইন।",
    h1="কোনটো বছৰ? কৰ বৰ্ষ আৰু মূল্যায়ন বৰ্ষ",
    lede="যি তাৰিখত আয় হৈছিল সেয়া দিয়ক, বা এটা বিত্তীয় বৰ্ষ। আপুনি দেখিব আয় কোন বছৰৰ, তাৰ পুৰণি মূল্যায়ন বৰ্ষ (assessment year) কি যদি আছে, আৰু কোনখন আইন প্ৰযোজ্য। 1 এপ্ৰিল 2026 ৰ পৰা আয়কৰ আইন, 2025 এ কেৱল কৰ বৰ্ষ (tax year) ৰ কথা কয়: তাত মূল্যায়ন বৰ্ষ নাই।",
    small=f"বিত্তীয় বৰ্ষ 1 এপ্ৰিলৰ পৰা 31 মাৰ্চলৈকে চলে। এই পৃষ্ঠাই 2000-01 ৰ পৰা {Y} লৈকে বছৰবোৰ দেখুৱায়। বছৰৰ মাজত আৰম্ভ হোৱা ব্যৱসায়ৰ প্ৰথম কৰ বৰ্ষ চুটি হয়, কিন্তু নাম একেই থাকে। " + SHORT,
    secs=[("নিয়ম", [
        "1 এপ্ৰিল 2025 ৰ পৰা 31 মাৰ্চ 2026 লৈকে আয়: বিত্তীয় বৰ্ষ 2025-26 (পূৰ্ববৰ্তী বৰ্ষ, previous year), মূল্যায়ন বৰ্ষ 2026-27, আয়কৰ আইন, 1961।",
        "1 এপ্ৰিল 2026 ৰ পৰা 31 মাৰ্চ 2027 লৈকে আয়: কৰ বৰ্ষ 2026-27, কোনো মূল্যায়ন বৰ্ষ নাই, আয়কৰ আইন, 2025।",
        "1961 ৰ আইনত এটা বিত্তীয় বৰ্ষ (পূৰ্ববৰ্তী বৰ্ষ) ৰ আয়ত পিছৰ বছৰত, অৰ্থাৎ মূল্যায়ন বৰ্ষত কৰ লাগিছিল: 2025-26 ৰ আয়ৰ মূল্যায়ন বৰ্ষ 2026-27।",
        "2025 ৰ আইনে এই দুয়োটা শব্দৰ ঠাইত কৰ বৰ্ষ ৰাখিছে: একেটা বিত্তীয় বৰ্ষ যাত আয় হৈছিল। আয়কৰ বিভাগৰ FAQ অনুসৰি 1 এপ্ৰিল 2026 ৰ আগতে আৰম্ভ হোৱা সকলো কৰ বৰ্ষত 1961 ৰ আইনৰ বিধান প্ৰযোজ্য হৈ থাকিব।"]),
          ("মনত ৰাখক", [
        "2026 ত 2025-26 ৰ আয়ৰ ৰিটাৰ্ণ দাখিল কৰিছে যদি 1961 ৰ আইন প্ৰযোজ্য: বিত্তীয় বৰ্ষ 2025-26, মূল্যায়ন বৰ্ষ 2026-27।",
        "“কৰ বৰ্ষ 2026-27” আৰু “AY 2026-27” একে নহয়। AY 2026-27 বিত্তীয় বৰ্ষ 2025-26 ৰ আয়ৰ পুৰণি নাম; কৰ বৰ্ষ 2026-27 হৈছে 1 এপ্ৰিল 2026 ৰ পৰা 31 মাৰ্চ 2027 লৈকে আয়।",
        "প্ৰতি বছৰৰ ৰিটাৰ্ণৰ সময়সীমা থাকে: প্ৰথমে পলমকৈ (belated) আৰু সংশোধিত (revised) ৰিটাৰ্ণ, তাৰ পিছত আপডেট কৰা ৰিটাৰ্ণ (ITR-U)। এইবোৰ পাৰ হ’লে সেই বছৰ কেৱল জাননী বা পলম ক্ষমা (condonation) ৰ যোগেদিহে খোল খায়।"])])

W = {}

E = {
    # tax-year-converter (static/t/year-labels.js)
    "When was the income earned?": "আয় কেতিয়া হৈছিল?",
    "Look up by": "কিহৰ দ্বাৰা বিচাৰিব", "A date": "এটা তাৰিখ", "A financial year": "এটা বিত্তীয় বৰ্ষ",
    "Date the income was earned": "যি তাৰিখত আয় হৈছিল",
    "A salary month, a sale date, the day interest was credited": "দৰমহাৰ মাহ, বিক্ৰীৰ তাৰিখ, বা যিদিনা সুত একাউণ্টত আহিছিল",
    "Or a financial year": "বা এটা বিত্তীয় বৰ্ষ",
    "Like 2021-22; used when you pick “A financial year”": "যেনে 2021-22; আপুনি “এটা বিত্তীয় বৰ্ষ” বাছিলে ব্যৱহাৰ হয়",
    "Your year": "আপোনাৰ বছৰ",
    "Enter a date or a financial year.": "এটা তাৰিখ বা বিত্তীয় বৰ্ষ দিয়ক।",
    "Enter a financial year, like 2021-22.": "এটা বিত্তীয় বৰ্ষ দিয়ক, যেনে 2021-22।",
    "That isn’t a financial year. Type it like 2021-22: two years in a row.": "এইটো বিত্তীয় বৰ্ষ নহয়। ইয়াক 2021-22 ৰ দৰে লিখক: লগালগি দুটা বছৰ।",
    "Enter the date the income was earned.": "যি তাৰিখত আয় হৈছিল সেয়া দিয়ক।",
    "That isn’t a real date. Pick it from the calendar.": "এইটো প্ৰকৃত তাৰিখ নহয়। কেলেণ্ডাৰৰ পৰা বাছক।",
    "Date or year": "তাৰিখ বা বছৰ", "Year": "বছৰ", "Law": "আইন", "Assessment year": "মূল্যায়ন বৰ্ষ (assessment year)",
    "Financial year (previous year)": "বিত্তীয় বৰ্ষ (পূৰ্ববৰ্তী বৰ্ষ, previous year)",
    "Income-tax Act, 2025": "আয়কৰ আইন, 2025", "Income-tax Act, 1961": "আয়কৰ আইন, 1961",
    "None: the 2025 Act dropped the term": "নাই: 2025 ৰ আইনে এই শব্দটো বাদ দিছে",
    "The belated and revised windows have closed; an updated return may still be open.":
        "পলমকৈ (belated) আৰু সংশোধিত (revised) ৰিটাৰ্ণৰ সময়সীমা পাৰ হৈছে; আপডেট কৰা ৰিটাৰ্ণ (updated return) এতিয়াও খোলা থাকিব পাৰে।",
}

P = [
    # tax-year-converter
    (r"^Financial year (\d{4}-\d{2})$", "বিত্তীয় বৰ্ষ $1"),
    (r"^Earned on " + D + r"$", "আয়ৰ তাৰিখ: $1"),
    (r"^Tax year (\d{4}-\d{2}): <em>not added yet</em>$", "কৰ বৰ্ষ $1: <em>এতিয়াও যোগ কৰা হোৱা নাই</em>"),
    (r"^This site covers income up to tax year (\d{4}-\d{2}) \(to " + D + r"\)\. Rates and dates for (\d{4}-\d{2}) will be added once they are announced\.$",
     "এই ছাইটে কৰ বৰ্ষ $1 ($2 লৈকে) লৈকে আয় সামৰে। $3 ৰ হাৰ আৰু তাৰিখ ঘোষণা হ’লে যোগ কৰা হ’ব।"),
    (r"^Financial year (\d{4}-\d{2}): <em>older than this page covers</em>$", "বিত্তীয় বৰ্ষ $1: <em>এই পৃষ্ঠাৰ পৰিসৰতকৈ পুৰণি</em>"),
    (r"^This page goes back to (\d{4}-\d{2})\. Under the 1961 Act the assessment year is the next year: (\d{4}-\d{2})\.$",
     "এই পৃষ্ঠা $1 লৈকে পিছলৈ যায়। 1961 ৰ আইনত মূল্যায়ন বৰ্ষ পিছৰ বছৰটো: $2।"),
    (r"^Tax year <em>(\d{4}-\d{2})</em>, under the Income-tax Act, 2025$", "কৰ বৰ্ষ <em>$1</em>, আয়কৰ আইন, 2025 অনুসৰি"),
    (r"^The 2025 Act has no assessment year: income earned from " + D + r" to " + D + r" is tax year (\d{4}-\d{2}), and that is the label on its return\.$",
     "2025 ৰ আইনত মূল্যায়ন বৰ্ষ নাই: $1 ৰ পৰা $2 লৈকে আয় কৰ বৰ্ষ $3 ৰ, আৰু তাৰ ৰিটাৰ্ণত এই নামেই থাকে।"),
    (r"^Tax year (\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "কৰ বৰ্ষ $1 ($2 ৰ পৰা $3)"),
    (r"^(\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "$1 ($2 ৰ পৰা $3)"),
    (r"^The return for (\d{4}-\d{2}) is due by " + D + r" for most people\.$", "বেছিভাগ লোকৰ বাবে $1 ৰ ৰিটাৰ্ণ $2 ৰ ভিতৰত দাখিল কৰিব লাগে।"),
    (r"^Work out the tax: the " + _LNK + r"income tax calculator(</a>), " + _LNK + r"old or new regime(</a>) and the " + _LNK + r"advance tax calculator(</a>)\.$",
     "কৰ উলিয়াওক: $1আয়কৰ কেলকুলেটৰ$2, $3পুৰণি বা নতুন ব্যৱস্থা$4 আৰু $5অগ্ৰিম কৰ কেলকুলেটৰ$6।"),
    (r"^Financial year (\d{4}-\d{2}): <em>assessment year (\d{4}-\d{2})</em>, under the Income-tax Act, 1961$",
     "বিত্তীয় বৰ্ষ $1: <em>মূল্যায়ন বৰ্ষ $2</em>, আয়কৰ আইন, 1961 অনুসৰি"),
    (r"^Income of a financial year before 2026-27 is taxed under the 1961 Act, in the next year, the assessment year\. Returns and notices for it say AY (\d{4}-\d{2}), even when they are filed or sent after 1 April 2026\.$",
     "2026-27 ৰ আগৰ বিত্তীয় বৰ্ষৰ আয়ত 1961 ৰ আইন অনুসৰি পিছৰ বছৰত, অৰ্থাৎ মূল্যায়ন বৰ্ষত কৰ লাগে। তাৰ ৰিটাৰ্ণ আৰু জাননীত AY $1 লিখা থাকে, 1 এপ্ৰিল 2026 ৰ পিছত দাখিল কৰিলেও বা পঠিয়ালেও।"),
    (r"^A belated 2025-26 return is open until " + D + r"; a filed one can be revised until " + D + r"\.$",
     "2025-26 ৰ পলমকৈ (belated) ৰিটাৰ্ণ $1 লৈকে দাখিল কৰিব পাৰি; দাখিল কৰা ৰিটাৰ্ণ $2 লৈকে সংশোধন (revise) কৰিব পাৰি।"),
    (r"^The belated window closed on " + D + r"; a filed return can be revised until " + D + r"\.$",
     "পলমকৈ (belated) ৰিটাৰ্ণৰ সময়সীমা $1 ত পাৰ হ’ল; দাখিল কৰা ৰিটাৰ্ণ $2 লৈকে সংশোধন (revise) কৰিব পাৰি।"),
    (r"^See " + _LNK + r"your 2025-26 options today(</a>)\.$", "চাওক: $1আজি 2025-26 ৰ বাবে আপোনাৰ বিকল্প$2।"),
    (r"^Belated and revised returns for (\d{4}-\d{2}) have closed\. An updated return \(ITR-U\) is open until " + D + r", at extra tax\.$",
     "$1 ৰ পলমকৈ (belated) আৰু সংশোধিত (revised) ৰিটাৰ্ণৰ সময়সীমা পাৰ হৈছে। আপডেট কৰা ৰিটাৰ্ণ (ITR-U) $2 লৈকে খোলা, অতিৰিক্ত কৰসহ।"),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated \(ITR-U, which ran until " + D + r"\)\.$",
     "$1 ৰ ৰিটাৰ্ণ দাখিল বা সলনি কৰাৰ সকলো সময়সীমা পাৰ হৈছে: পলমকৈ, সংশোধিত আৰু আপডেট কৰা (ITR-U, যিটো $2 লৈকে খোলা আছিল)।"),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated return\.$",
     "$1 ৰ ৰিটাৰ্ণ দাখিল বা সলনি কৰাৰ সকলো সময়সীমা পাৰ হৈছে: পলমকৈ, সংশোধিত আৰু আপডেট কৰা ৰিটাৰ্ণ।"),
    (r"^See the " + _LNK + r"revised return checker(</a>) and the " + _LNK + r"updated return calculator(</a>)\.$",
     "চাওক: $1সংশোধিত ৰিটাৰ্ণ পৰীক্ষক$2 আৰু $3আপডেট কৰা ৰিটাৰ্ণ কেলকুলেটৰ$4।"),
    (r"^For a notice about this year, see the " + _LNK + r"notice explainer(</a>)\.$", "এই বছৰৰ কোনো জাননীৰ বাবে $1জাননীৰ ব্যাখ্যা$2 চাওক।"),
    (r"^Checked as on " + D + r"\. Information, not advice\.$", "$1 ৰ স্থিতি অনুসৰি। এয়া তথ্য, পৰামৰ্শ নহয়।"),
    (r"^Financial year (\d{4}-\d{2}) is assessment year (\d{4}-\d{2}) \(Income-tax Act, 1961\)\.$", "বিত্তীয় বৰ্ষ $1 ৰ মূল্যায়ন বৰ্ষ $2 (আয়কৰ আইন, 1961)।"),
    (r"^Income from " + D + r" is tax year (\d{4}-\d{2}) \(Income-tax Act, 2025, no assessment year\)\.$",
     "$1 ৰ পৰা হোৱা আয় কৰ বৰ্ষ $2 ৰ (আয়কৰ আইন, 2025, কোনো মূল্যায়ন বৰ্ষ নাই)।"),
]
