"""Bengali page bn/tax-demand-interest-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name="ট্যাক্স ডিমান্ডের সুদ",
    title="ট্যাক্স ডিমান্ডের সুদ ক্যালকুলেটর (ধারা 411), বাংলায়" + " | " + C.SITE_NAME,
    desc=f"ডিমান্ড নোটিস পেয়েছেন? টাকা দেওয়ার {_N} দিনের শেষ তারিখ, তার পরে মাসে {_R} সুদ, আর কিস্তি বা সুদ মকুব কখন চাইবেন, দেখুন।",
    blurb=f"ডিমান্ড নোটিসের শেষ তারিখ, তার পরে মাসে {_R} সুদ, আর কিস্তি ও মকুবের পথ।",
    h1="ট্যাক্স ডিমান্ডের সুদ ক্যালকুলেটর",
    lede="আয়কর বিভাগ থেকে ডিমান্ড নোটিস (notice of demand) পেলে। অঙ্ক, নোটিস হাতে পাওয়ার তারিখ আর যা দিয়েছেন তা লিখুন। টাকা দেওয়ার শেষ তারিখ, তার পরে প্রতি মাসের সুদ, আর কখন কিস্তি, বেশি সময় বা সুদ মকুব চাইতে পারেন, দেখুন।",
    small="1 এপ্রিল 2026 থেকে পাওয়া ডিমান্ড নোটিসের জন্য, আয়কর আইন, 2025 অনুযায়ী। প্রতিটি পেমেন্ট নোটিসের অঙ্ক থেকে বাদ যায়, আগেরটা আগে। এটা একটা ওয়ার্কশিট (worksheet): দিতে হবে ই-ফাইলিং পোর্টালে দেখানো ডিমান্ডের অঙ্ক।" + " " + SHORT,
    secs=[("আইন কী বলে", [
        f"নোটিস পাওয়ার দিন থেকে {_N} দিনের মধ্যে দিন, বা নোটিসে লেখা কম সময়ের মধ্যে (ধারা 411(1), পুরনো 220(1))।",
        f"তার পরে শেষ তারিখের পরের দিন থেকে টাকা দেওয়ার দিন পর্যন্ত, প্রতি মাস বা মাসের অংশের জন্য {_R} সরল সুদ (ধারা 411(3), পুরনো 220(2))। মাসের অংশ পুরো মাস ধরা হয় (নিয়ম 269(b)), আর অঙ্ক {_RS}-এর গুণিতকে নামিয়ে আনা হয় (নিয়ম 269(c))।",
        "কোন মাস, তা আইনের লেখা ঠিক করে না: এই পাতা সময়ের শুরু থেকে মাস গোনে, যদি না আপনি ক্যালেন্ডার মাস বেছে নেন, আর অন্য নিয়মের ফলও দেখায়। প্রতিটি পেমেন্ট নোটিসের অঙ্ক থেকে বাদ যায়, আগেরটা আগে; বিভাগ পেমেন্ট কর আর সুদে কীভাবে ভাগ করে, তা এখানে নিশ্চিত নয়।",
    ]), ("কিস্তি, মকুব আর আপিল", [
        "বেশি সময় বা কিস্তি: শেষ তারিখের আগে কর নির্ধারণ আধিকারিকের (Assessing Officer) কাছে আবেদন করুন (ধারা 411(5))। পরে কোনো কিস্তি বাদ পড়লে বাকি পুরো অঙ্ক সেদিন থেকেই খেলাপি (ধারা 411(11))।",
        "সুদ মকুব: তিনটি শর্ত মিললে আবেদনে সুদ কমানো বা মকুব করা যায়: দিতে গেলে সত্যিকারের কষ্ট, দেরি আপনার হাতের বাইরে, আর আপনি কর নির্ধারণ ও আদায়ে সহযোগিতা করেছেন (ধারা 411(7))। আবেদন পাওয়ার মাসের শেষ থেকে 12 মাসের মধ্যে আদেশ (ধারা 411(8))।",
        "আপিল করলে: আপিল চলাকালীন বিতর্কিত অঙ্কে কর নির্ধারণ আধিকারিক আপনাকে খেলাপি না ধরতে পারেন (ধারা 411(12)); তাতে আদায় থামে, সুদ নয়। আপিলে ডিমান্ড কমলে সুদও কমে, বেশি দেওয়া ফেরত আসে (ধারা 411(6))। ধারা 439-এর জরিমানার ডিমান্ডে আপিলের আদেশের তারিখ পর্যন্ত সুদ নেই (ধারা 411(3)(b), অর্থ আইন, 2026)।",
        "1 এপ্রিল 2026-এর আগে পাওয়া নোটিস 1961-র আইনের (ধারা 220) আওতায়; তার হিসাব এখানে নেই।",
    ])])

_HOW = r"(calendar months touched|months from the start date)"

W = {
    "calendar months touched": "ছোঁয়া ক্যালেন্ডার মাস",
    "months from the start date": "শুরুর তারিখ থেকে গোনা মাস",
    "calendar months": "ক্যালেন্ডার মাস",
    "months counted from the start date": "শুরুর তারিখ থেকে গোনা মাস",
}

E = {
    # tax-demand-interest-calculator: the form (tools/demand_interest.py)
    "Count part of a month as":
        "মাসের অংশ কীভাবে গুনবেন",
    "Each calendar month touched":
        "ছোঁয়া প্রতিটি ক্যালেন্ডার মাস",
    "Months from the start date":
        "শুরুর তারিখ থেকে মাস",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "আইন বলে “every month or part of a month”, কিন্তু কোন মাস তা বলে না। ক্যালেন্ডার মাসে সমান বা বেশি হয়।",
    "The notice of demand":
        "ডিমান্ড নোটিস",
    "Amount in the notice":
        "নোটিসের অঙ্ক",
    "The tax, interest or penalty the notice of demand asks you to pay":
        "ডিমান্ড নোটিসে যে কর, সুদ বা জরিমানা চাওয়া হয়েছে",
    "Date the notice was served on you":
        "নোটিস হাতে পাওয়ার তারিখ",
    "The day you received it, not the date printed on it":
        "যেদিন হাতে পেয়েছেন, নোটিসে ছাপা তারিখ নয়",
    "Days allowed to pay":
        "টাকা দেওয়ার জন্য দেওয়া দিন",
    "Blank: 30. Enter a shorter period only if the notice gives one":
        f"ফাঁকা রাখলে {_N}। কম সময় তখনই লিখুন যখন নোটিসে তা দেওয়া আছে",
    "What you have paid":
        "আপনি যা দিয়েছেন",
    "Paid on":
        "দেওয়ার তারিখ",
    "Blank if nothing is paid yet":
        "এখনও কিছু না দিলে ফাঁকা রাখুন",
    "Blank if nothing more was paid":
        "আর কিছু না দিলে ফাঁকা রাখুন",
    "Work out interest up to":
        "এই তারিখ পর্যন্ত সুদ হিসাব করুন",
    "For any amount still unpaid: the day you plan to pay. Blank: today":
        "বাকি অঙ্কের জন্য: যেদিন দেওয়ার ইচ্ছা। ফাঁকা রাখলে আজ",
    "Appeal, and counting months":
        "আপিল, আর মাস গোনা",
    "Have you filed an appeal against this demand?":
        "এই ডিমান্ডের বিরুদ্ধে কি আপিল করেছেন?",
    "Interest on this demand":
        "এই ডিমান্ডের সুদ",
    "Enter the amount in the notice and the date it was served to see the interest.":
        "সুদ দেখতে নোটিসের অঙ্ক আর তা পাওয়ার তারিখ লিখুন।",
    "Understand the notice":
        "নোটিসটা বুঝুন",
    "Check a 143(1) intimation":
        "143(1)-এর ইন্টিমেশন যাচাই করুন",
    # tax-demand-interest-calculator: results (static/t/demand-interest.js)
    "The rates did not load. Reload the page.": "হার লোড হয়নি। পাতাটি আবার খুলুন।",
    "Enter the amount in the notice and the date it was served on you.":
        "নোটিসের অঙ্ক আর তা আপনার হাতে পাওয়ার তারিখ লিখুন।",
    "The amount can’t be below zero.":
        "অঙ্ক শূন্যের কম হতে পারে না।",
    "A payment can’t be below zero.":
        "পেমেন্ট শূন্যের কম হতে পারে না।",
    "Each payment needs both an amount and the date it was paid.":
        "প্রতিটি পেমেন্টের অঙ্ক আর দেওয়ার তারিখ, দুটোই লাগবে।",
    "A payment can’t be dated before the notice was served.":
        "পেমেন্টের তারিখ নোটিস পাওয়ার আগের হতে পারে না।",
    "The payments add up to more than the amount in the notice.":
        "পেমেন্টের যোগফল নোটিসের অঙ্কের চেয়ে বেশি।",
    "The date to work out interest up to can’t be before the notice was served.":
        "যে তারিখ পর্যন্ত সুদ হিসাব হবে, তা নোটিস পাওয়ার আগের হতে পারে না।",
    "As you entered":
        "যেমন লিখেছেন",
    "Last date to pay, section 411(1)":
        "টাকা দেওয়ার শেষ তারিখ, ধারা 411(1)",
    "Paid by the last date: no interest":
        "শেষ তারিখের মধ্যে দেওয়া: কোনো সুদ নেই",
    "Interest in all, section 411(3)":
        "মোট সুদ, ধারা 411(3)",
    "<b>Appeal filed.</b> The Assessing Officer may treat you as not in default on the amount in dispute while the appeal is pending (section 411(12)). That holds off recovery but does not stop the interest. If the appeal reduces the demand, the interest is reduced and any excess refunded (section 411(6)).":
        "<b>আপিল করেছেন।</b> আপিল চলাকালীন বিতর্কিত অঙ্কে কর নির্ধারণ আধিকারিক আপনাকে খেলাপি না ধরতে পারেন (ধারা 411(12))। তাতে আদায় থামে, কিন্তু সুদ থামে না। আপিলে ডিমান্ড কমলে সুদও কমবে আর বেশি দেওয়া টাকা ফেরত আসবে (ধারা 411(6))।",
    "If this demand is for a penalty under section 439, no interest is charged up to the date of the appeal order (section 411(3)(b)).":
        "এই ডিমান্ড ধারা 439-এর জরিমানার হলে আপিলের আদেশের তারিখ পর্যন্ত কোনো সুদ লাগে না (ধারা 411(3)(b))।",
    "<b>Waiver.</b> You can apply to have this interest reduced or waived if paying it causes genuine hardship, the delay was beyond your control, and you co-operated with the assessment and the recovery (section 411(7)).":
        "<b>মকুব।</b> এই সুদ দিতে সত্যিকারের কষ্ট হলে, দেরি আপনার হাতের বাইরে হলে, আর আপনি কর নির্ধারণ ও আদায়ে সহযোগিতা করে থাকলে, সুদ কমানো বা মকুবের আবেদন করতে পারেন (ধারা 411(7))।",
    "No interest on these dates.":
        "এই তারিখগুলিতে কোনো সুদ নেই।",
    "No interest <em>on these dates</em>":
        "<em>এই তারিখগুলিতে</em> কোনো সুদ নেই",
    "No interest on these dates": "এই তারিখগুলিতে কোনো সুদ নেই",
    "Last date to pay":
        "টাকা দেওয়ার শেষ তারিখ",
    "Interest starts":
        "সুদ শুরু",
    "Paid":
        "দেওয়া হয়েছে",
    "Still unpaid":
        "এখনও বাকি",
    "Interest":
        "সুদ",
    "Total with the unpaid amount":
        "বাকি অঙ্ক সহ মোট",
    "Step":
        "ধাপ",
    "How":
        "কীভাবে",
    "Amount":
        "অঙ্ক",
}

P = [
    # tax-demand-interest-calculator (static/t/demand-interest.js)
    (r"^Payment (\d)$",
     "পেমেন্ট $1"),
    (r"^Interest: " + EM + A + EM2 + r"$",
     "সুদ: $1$2$3"),
    (r"^Last date to pay: " + D + r"\. Months counted as " + _HOW + r"\.$",
     "টাকা দেওয়ার শেষ তারিখ: $1। মাস গোনার নিয়ম: $2।"),
    (r"^This works under the Income-tax Act, 2025, for a notice served from " + D + r"\. For an earlier notice, the 1961 Act \(section 220\) "
     r"governs the time before that date\.$",
     "এটা আয়কর আইন, 2025 অনুযায়ী $1 থেকে পাওয়া নোটিসের জন্য। আগের নোটিসে ওই তারিখের আগের সময়ের জন্য 1961-র আইন (ধারা 220) প্রযোজ্য।"),
    (r"^The days allowed to pay can’t be more than (\d+) \(section 411\(1\)\)\.$",
     "টাকা দেওয়ার জন্য দেওয়া দিন $1-এর বেশি হতে পারে না (ধারা 411(1))।"),
    (r"^(\d+) days from " + D + r", the day the notice was served$",
     "$2 থেকে $1 দিন, যেদিন নোটিস পেয়েছেন"),
    (r"^Paid " + A + r" on " + D + r"$",
     "$2-এ $1 দেওয়া হয়েছে"),
    (r"^Still unpaid: " + A + r"$",
     "এখনও বাকি: $1"),
    (r"^Not past the last date on " + D + r": no interest$",
     "$1-এ শেষ তারিখ পেরোয়নি: কোনো সুদ নেই"),
    (r"^" + D + r" to " + D + r": (\d+ months?) \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$",
     "$1 থেকে $2 পর্যন্ত: $3 ($4)। $5 × $6 × $7"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of "
     + A + r"\. The Act does not say which month it means\.$",
     "<b>গোনার অন্য নিয়ম।</b> $1 দিয়ে সুদ $3-এর বদলে $2 হয়। আইন বলে না কোন মাস বোঝানো হয়েছে।"),
    (r"^Each amount was rounded down to a multiple of " + A + r" before the interest was worked out \(rule 269\(c\)\)\.$",
     "সুদ হিসাবের আগে প্রতিটি অঙ্ক $1-এর গুণিতকে নামিয়ে আনা হয়েছে (নিয়ম 269(c))।"),
    (r"^<b>Need more time or instalments\?</b> Apply to the Assessing Officer before " + D + r" \(section 411\(5\)\)\.$",
     "<b>বেশি সময় বা কিস্তি চাই?</b> $1-এর আগে কর নির্ধারণ আধিকারিকের (Assessing Officer) কাছে আবেদন করুন (ধারা 411(5))।"),
    (r"^<b>Past the last date\.</b> Interest runs at " + RATE + r" a month on what is unpaid, and you are treated as in default "
     r"\(section 411\(10\)\)\.$",
     "<b>শেষ তারিখ পেরিয়ে গেছে।</b> বাকি অঙ্কে মাসে $1 সুদ চলে, আর আপনাকে খেলাপি (in default) ধরা হয় (ধারা 411(10))।"),
    (r"^Tax demand interest: " + A + r" on a notice of " + A + r", last date to pay " + D + r"\. Worked out on TaxBachat; not advice\.$",
     "ট্যাক্স ডিমান্ডের সুদ: $2-এর নোটিসে $1, টাকা দেওয়ার শেষ তারিখ $3। TaxBachat-এ হিসাব করা; পরামর্শ নয়।"),
]
