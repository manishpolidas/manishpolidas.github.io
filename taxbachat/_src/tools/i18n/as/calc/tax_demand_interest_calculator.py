"""Assamese page as/tax-demand-interest-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/demand_interest.py (the form; the rate, days and rounding step in RATES, read here too),
static/t/demand-interest.js. The month-counting words are the same as on this language's TDS late interest page."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, RATE
from tools.demand_interest import RATES

_R = f"{RATES['rate'] * 100:g}%"        # 1%
_N = f"{RATES['days']}"                  # 30
_RS = f"₹{RATES['round']:,}"             # ₹100

PAGE = dict(
    name="কৰ দাবীৰ ওপৰত সুত",
    title="কৰ দাবীৰ সুত কেলকুলেটৰ (ধাৰা 411), অসমীয়াত" + " | " + C.SITE_NAME,
    desc=f"দাবীৰ জাননী (demand notice) পাইছে নেকি? পৰিশোধৰ {_N} দিনৰ শেষ তাৰিখ, তাৰ পিছত মাহে {_R} সুত, আৰু কিস্তি বা সুত ৰেহাই কেতিয়া বিচাৰিব, চাওক।",
    blurb=f"দাবীৰ জাননীৰ শেষ তাৰিখ, তাৰ পিছত মাহে {_R} সুত, আৰু কিস্তি আৰু ৰেহাইৰ পথ।",
    h1="কৰ দাবীৰ সুত কেলকুলেটৰ",
    lede="আয়কৰ বিভাগৰ পৰা দাবীৰ জাননী (notice of demand) পালে। পৰিমাণ, জাননী পোৱাৰ তাৰিখ আৰু যি দিছে সেয়া দিয়ক। পৰিশোধৰ শেষ তাৰিখ, তাৰ পিছত প্ৰতি মাহৰ সুত, আৰু কিস্তি, বেছি সময় বা সুত ৰেহাই কেতিয়া বিচাৰিব পাৰে, চাওক।",
    small="1 এপ্ৰিল 2026ৰ পৰা পোৱা দাবীৰ জাননীৰ বাবে, আয়কৰ আইন, 2025 অনুসৰি। প্ৰতিটো পৰিশোধ জাননীৰ পৰিমাণৰ পৰা বাদ যায়, আগৰটো আগতে। এইটো এখন ৱৰ্কশ্বীট (worksheet): দিব লগা পৰিমাণ ই-ফাইলিং পৰ্টেলত দেখুওৱা দাবী।" + " " + SHORT,
    secs=[("আইনে কি কয়", [
        f"জাননী পোৱাৰ দিনৰ পৰা {_N} দিনৰ ভিতৰত দিয়ক, বা জাননীত লিখা কম সময়ৰ ভিতৰত (ধাৰা 411(1), পুৰণি 220(1))।",
        f"তাৰ পিছত শেষ তাৰিখৰ পিছদিনাৰ পৰা পৰিশোধৰ দিনলৈকে, প্ৰতি মাহ বা মাহৰ অংশৰ বাবে {_R} সৰল সুত (ধাৰা 411(3), পুৰণি 220(2))। মাহৰ অংশ গোটেই মাহ বুলি ধৰা হয় (নিয়ম 269(b)), আৰু পৰিমাণ {_RS}ৰ গুণিতকলৈ নমোৱা হয় (নিয়ম 269(c))।",
        "কোনটো মাহ, সেয়া আইনৰ পাঠে স্থিৰ নকৰে: এই পৃষ্ঠাই সময়ৰ আৰম্ভণিৰ পৰা মাহ গণনা কৰে, যদি আপুনি কেলেণ্ডাৰ মাহ বাছি নলয়, আৰু আনটো পদ্ধতিৰ ফলো দেখুৱায়। প্ৰতিটো পৰিশোধ জাননীৰ পৰিমাণৰ পৰা বাদ যায়, আগৰটো আগতে; বিভাগে পৰিশোধ কৰ আৰু সুতত কেনেকৈ ভাগ কৰে, সেয়া ইয়াত নিশ্চিত নহয়।",
    ]), ("কিস্তি, ৰেহাই আৰু আপীল", [
        "বেছি সময় বা কিস্তি: শেষ তাৰিখৰ আগতে মূল্যায়ন বিষয়া (Assessing Officer)ৰ ওচৰত আবেদন কৰক (ধাৰা 411(5))। পিছত কোনো কিস্তি বাদ পৰিলে, বাকী গোটেই পৰিমাণ সেই দিনৰ পৰাই খেলাপী (ধাৰা 411(11))।",
        "সুত ৰেহাই: তিনিওটা চৰ্ত থাকিলে আবেদনত সুত কমাব বা ৰেহাই দিব পাৰি: দিওঁতে প্ৰকৃত কষ্ট, পলম আপোনাৰ হাতৰ বাহিৰত, আৰু আপুনি কৰ নিৰ্ধাৰণ আৰু আদায়ত সহযোগ কৰিছে (ধাৰা 411(7))। আবেদন পোৱা মাহৰ শেষৰ পৰা 12 মাহৰ ভিতৰত আদেশ (ধাৰা 411(8))।",
        "আপীল কৰিলে: আপীল বাকী থাকোঁতে বিতৰ্কিত পৰিমাণৰ বাবে মূল্যায়ন বিষয়াই আপোনাক খেলাপী বুলি নধৰিব পাৰে (ধাৰা 411(12)); ইয়াত আদায় ৰয়, সুত নহয়। আপীলত দাবী কমিলে সুতো কমে, বেছিকৈ দিয়া ঘূৰাই পোৱা যায় (ধাৰা 411(6))। ধাৰা 439ৰ জৰিমনাৰ দাবীত আপীলৰ আদেশৰ তাৰিখলৈকে সুত নাই (ধাৰা 411(3)(b), বিত্ত আইন, 2026)।",
        "1 এপ্ৰিল 2026ৰ আগতে পোৱা জাননী 1961ৰ আইনৰ (ধাৰা 220) অধীনত পৰে; তাৰ হিচাপ ইয়াত নাই।",
    ])])

_HOW = r"(calendar months touched|months from the start date)"

W = {
    "calendar months touched": "চুই যোৱা কেলেণ্ডাৰ মাহ",
    "months from the start date": "আৰম্ভণিৰ তাৰিখৰ পৰা গণনা কৰা মাহ",
    "calendar months": "কেলেণ্ডাৰ মাহ",
    "months counted from the start date": "আৰম্ভণিৰ তাৰিখৰ পৰা গণনা কৰা মাহ",
}

E = {
    # tax-demand-interest-calculator: the form (tools/demand_interest.py)
    "Count part of a month as":
        "মাহৰ অংশ কেনেকৈ গণিব",
    "Each calendar month touched":
        "চুই যোৱা প্ৰতিটো কেলেণ্ডাৰ মাহ",
    "Months from the start date":
        "আৰম্ভণিৰ তাৰিখৰ পৰা মাহ",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "আইনে “every month or part of a month” বুলি কয়, কিন্তু কোনবিধ মাহ সেয়া নকয়। কেলেণ্ডাৰ মাহত একে বা বেছি হয়।",
    "The notice of demand":
        "দাবীৰ জাননী",
    "Amount in the notice":
        "জাননীৰ পৰিমাণ",
    "The tax, interest or penalty the notice of demand asks you to pay":
        "দাবীৰ জাননীত বিচৰা কৰ, সুত বা জৰিমনা",
    "Date the notice was served on you":
        "জাননী আপুনি পোৱাৰ তাৰিখ",
    "The day you received it, not the date printed on it":
        "যিদিনা পালে, তাত ছপা তাৰিখ নহয়",
    "Days allowed to pay":
        "পৰিশোধৰ বাবে দিয়া দিন",
    "Blank: 30. Enter a shorter period only if the notice gives one":
        f"খালী ৰাখিলে {_N}। জাননীত কম সময় দিয়া থাকিলেহে দিয়ক",
    "What you have paid":
        "আপুনি কি দিছে",
    "Paid on":
        "দিয়াৰ তাৰিখ",
    "Blank if nothing is paid yet":
        "এতিয়ালৈ একো দিয়া নাই যদি খালী ৰাখক",
    "Blank if nothing more was paid":
        "আৰু একো দিয়া নাই যদি খালী ৰাখক",
    "Work out interest up to":
        "এই তাৰিখলৈকে সুত উলিয়াওক",
    "For any amount still unpaid: the day you plan to pay. Blank: today":
        "বাকী পৰিমাণৰ বাবে: যিদিনা দিয়াৰ কথা ভাবিছে। খালী ৰাখিলে আজি",
    "Appeal, and counting months":
        "আপীল, আৰু মাহ গণনা",
    "Have you filed an appeal against this demand?":
        "এই দাবীৰ বিৰুদ্ধে আপুনি আপীল কৰিছে নেকি?",
    "Interest on this demand":
        "এই দাবীৰ ওপৰত সুত",
    "Enter the amount in the notice and the date it was served to see the interest.":
        "সুত চাবলৈ জাননীৰ পৰিমাণ আৰু সেয়া পোৱাৰ তাৰিখ দিয়ক।",
    "Understand the notice":
        "জাননীখন বুজক",
    "Check a 143(1) intimation":
        "143(1)ৰ সূচনা পৰীক্ষা কৰক",
    # tax-demand-interest-calculator: results (static/t/demand-interest.js)
    "The rates did not load. Reload the page.": "হাৰবোৰ ল’ড নহ’ল। পৃষ্ঠাটো পুনৰ খোলক।",
    "Enter the amount in the notice and the date it was served on you.":
        "জাননীৰ পৰিমাণ আৰু সেয়া আপুনি পোৱাৰ তাৰিখ দিয়ক।",
    "The amount can’t be below zero.":
        "পৰিমাণ শূন্যতকৈ কম হ’ব নোৱাৰে।",
    "A payment can’t be below zero.":
        "পৰিশোধ শূন্যতকৈ কম হ’ব নোৱাৰে।",
    "Each payment needs both an amount and the date it was paid.":
        "প্ৰতিটো পৰিশোধৰ পৰিমাণ আৰু দিয়াৰ তাৰিখ, দুয়োটা লাগিব।",
    "A payment can’t be dated before the notice was served.":
        "পৰিশোধৰ তাৰিখ জাননী পোৱাৰ আগৰ হ’ব নোৱাৰে।",
    "The payments add up to more than the amount in the notice.":
        "পৰিশোধবোৰৰ যোগফল জাননীৰ পৰিমাণতকৈ বেছি।",
    "The date to work out interest up to can’t be before the notice was served.":
        "যি তাৰিখলৈকে সুত উলিয়াব, সেয়া জাননী পোৱাৰ আগৰ হ’ব নোৱাৰে।",
    "As you entered":
        "আপুনি দিয়া মতে",
    "Last date to pay, section 411(1)":
        "পৰিশোধৰ শেষ তাৰিখ, ধাৰা 411(1)",
    "Paid by the last date: no interest":
        "শেষ তাৰিখৰ ভিতৰত দিয়া হৈছে: সুত নাই",
    "Interest in all, section 411(3)":
        "মুঠ সুত, ধাৰা 411(3)",
    "<b>Appeal filed.</b> The Assessing Officer may treat you as not in default on the amount in dispute while the appeal is pending (section 411(12)). That holds off recovery but does not stop the interest. If the appeal reduces the demand, the interest is reduced and any excess refunded (section 411(6)).":
        "<b>আপীল কৰা হৈছে।</b> আপীল বাকী থাকোঁতে বিতৰ্কিত পৰিমাণৰ বাবে মূল্যায়ন বিষয়াই আপোনাক খেলাপী বুলি নধৰিব পাৰে (ধাৰা 411(12))। ইয়াত আদায় ৰয়, কিন্তু সুত নৰয়। আপীলত দাবী কমিলে সুতো কমিব আৰু বেছিকৈ দিয়া ঘূৰাই দিয়া হ’ব (ধাৰা 411(6))।",
    "If this demand is for a penalty under section 439, no interest is charged up to the date of the appeal order (section 411(3)(b)).":
        "এই দাবী ধাৰা 439ৰ জৰিমনাৰ হ’লে, আপীলৰ আদেশৰ তাৰিখলৈকে কোনো সুত নালাগে (ধাৰা 411(3)(b))।",
    "<b>Waiver.</b> You can apply to have this interest reduced or waived if paying it causes genuine hardship, the delay was beyond your control, and you co-operated with the assessment and the recovery (section 411(7)).":
        "<b>ৰেহাই।</b> এই সুত দিওঁতে প্ৰকৃত কষ্ট হ’লে, পলম আপোনাৰ হাতৰ বাহিৰত হ’লে, আৰু আপুনি কৰ নিৰ্ধাৰণ আৰু আদায়ত সহযোগ কৰিলে, ইয়াক কমাবলৈ বা ৰেহাই দিবলৈ আবেদন কৰিব পাৰে (ধাৰা 411(7))।",
    "No interest on these dates.":
        "এই তাৰিখবোৰত কোনো সুত নাই।",
    "No interest <em>on these dates</em>":
        "<em>এই তাৰিখবোৰত</em> কোনো সুত নাই",
    "No interest on these dates": "এই তাৰিখবোৰত কোনো সুত নাই",
    "Last date to pay":
        "পৰিশোধৰ শেষ তাৰিখ",
    "Interest starts":
        "সুত আৰম্ভ",
    "Paid":
        "দিয়া হৈছে",
    "Still unpaid":
        "এতিয়াও বাকী",
    "Interest":
        "সুত",
    "Total with the unpaid amount":
        "বাকী পৰিমাণৰ সৈতে মুঠ",
    "Step":
        "খোজ",
    "How":
        "কেনেকৈ",
    "Amount":
        "পৰিমাণ",
}

P = [
    # tax-demand-interest-calculator (static/t/demand-interest.js)
    (r"^Payment (\d)$",
     "পৰিশোধ $1"),
    (r"^Interest: " + EM + A + EM2 + r"$",
     "সুত: $1$2$3"),
    (r"^Last date to pay: " + D + r"\. Months counted as " + _HOW + r"\.$",
     "পৰিশোধৰ শেষ তাৰিখ: $1। মাহ গণনাৰ পদ্ধতি: $2।"),
    (r"^This works under the Income-tax Act, 2025, for a notice served from " + D + r"\. For an earlier notice, the 1961 Act \(section 220\) "
     r"governs the time before that date\.$",
     "এইটো আয়কৰ আইন, 2025 অনুসৰি $1ৰ পৰা পোৱা জাননীৰ বাবে। আগৰ জাননীত সেই তাৰিখৰ আগৰ সময়ৰ বাবে 1961ৰ আইন (ধাৰা 220) প্ৰযোজ্য।"),
    (r"^The days allowed to pay can’t be more than (\d+) \(section 411\(1\)\)\.$",
     "পৰিশোধৰ বাবে দিয়া দিন $1তকৈ বেছি হ’ব নোৱাৰে (ধাৰা 411(1))।"),
    (r"^(\d+) days from " + D + r", the day the notice was served$",
     "$2ৰ পৰা $1 দিন, যিদিনা জাননী পালে"),
    (r"^Paid " + A + r" on " + D + r"$",
     "$2ত $1 দিয়া হৈছে"),
    (r"^Still unpaid: " + A + r"$",
     "এতিয়াও বাকী: $1"),
    (r"^Not past the last date on " + D + r": no interest$",
     "$1ত শেষ তাৰিখ পাৰ হোৱা নাই: সুত নাই"),
    (r"^" + D + r" to " + D + r": (\d+ months?) \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$",
     "$1ৰ পৰা $2লৈকে: $3 ($4)। $5 × $6 × $7"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of "
     + A + r"\. The Act does not say which month it means\.$",
     "<b>গণনাৰ আনটো পদ্ধতি।</b> $1 অনুসৰি সুত $3ৰ সলনি $2 হয়। আইনে কোনটো মাহ বুজায় সেয়া নকয়।"),
    (r"^Each amount was rounded down to a multiple of " + A + r" before the interest was worked out \(rule 269\(c\)\)\.$",
     "সুত উলিওৱাৰ আগতে প্ৰতিটো পৰিমাণ $1ৰ গুণিতকলৈ নমোৱা হৈছে (নিয়ম 269(c))।"),
    (r"^<b>Need more time or instalments\?</b> Apply to the Assessing Officer before " + D + r" \(section 411\(5\)\)\.$",
     "<b>বেছি সময় বা কিস্তি লাগে নেকি?</b> $1ৰ আগতে মূল্যায়ন বিষয়া (Assessing Officer)ৰ ওচৰত আবেদন কৰক (ধাৰা 411(5))।"),
    (r"^<b>Past the last date\.</b> Interest runs at " + RATE + r" a month on what is unpaid, and you are treated as in default "
     r"\(section 411\(10\)\)\.$",
     "<b>শেষ তাৰিখ পাৰ হৈ গ’ল।</b> বাকী পৰিমাণত মাহে $1 সুত চলে, আৰু আপোনাক খেলাপী (in default) বুলি ধৰা হয় (ধাৰা 411(10))।"),
    (r"^Tax demand interest: " + A + r" on a notice of " + A + r", last date to pay " + D + r"\. Worked out on TaxBachat; not advice\.$",
     "কৰ দাবীৰ ওপৰত সুত: $2ৰ জাননীত $1, পৰিশোধৰ শেষ তাৰিখ $3। TaxBachat ত উলিওৱা; পৰামৰ্শ নহয়।"),
]
