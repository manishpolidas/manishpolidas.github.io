"""Assamese page as/tds-late-interest-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_late.py (the form; the rates in RATES, read here too), static/t/tds-late.js."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, MON, RATE
from tools.tds_late import RATES

Y = C.TAX_YEAR
_R1, _R15 = f"{RATES['late_deduct'] * 100:g}%", f"{RATES['late_pay'] * 100:g}%"   # 1%, 1.5%
_FEE = f"₹{RATES['fee_day']:,}"                                                      # ₹200

PAGE = dict(
    name="TDS পলমৰ সুত আৰু লেট মাচুল",
    title=f"TDS পলমৰ সুত আৰু লেট মাচুল কেলকুলেটৰ, অসমীয়াত | {C.SITE_NAME}",
    desc=f"TDS পলমকৈ কাটিছে, কটাই নাই বা পলমকৈ জমা দিছে? {_R1} আৰু {_R15} মাহেকীয়া সুত আৰু পলমকৈ দাখিল কৰা ষ্টেটমেণ্টৰ দৈনিক {_FEE} মাচুল, প্ৰতিটো খোজৰ সৈতে চাওক।",
    blurb=f"TDS পলমকৈ কটা বা জমা দিয়াৰ বাবে {_R1} আৰু {_R15} মাহেকীয়া সুত, আৰু পলমকৈ দাখিল কৰা ষ্টেটমেণ্টৰ দৈনিক {_FEE} মাচুল।",
    h1="TDS পলমৰ সুত আৰু লেট মাচুল কেলকুলেটৰ",
    lede="নিয়োগকৰ্তা, ব্যৱসায়, ভাড়াত TDS কটা ভাড়াতীয়া বা সম্পত্তি ক্ৰেতাৰ বাবে। TDS ৰ পৰিমাণ, কাটিব লগা তাৰিখ, আপুনি কেতিয়া কাটিলে আৰু কেতিয়া জমা দিলে, আৰু ষ্টেটমেণ্ট কেতিয়া দাখিল কৰিলে দিয়ক। পলমৰ প্ৰতি মাহৰ সুত আৰু লেট মাচুল চাওক, হিচাপৰ প্ৰতিটো খোজৰ সৈতে।",
    small="1 এপ্ৰিল 2026 ৰ পৰা প্ৰাপ্য TDS ৰ বাবে, আয়কৰ আইন, 2025 অনুসৰি, চৰকাৰী কাৰ্যালয় নোহোৱা পৰিশোধকাৰীৰ বাবে। TDS ৰ এটা পৰিমাণ, এবাৰতে জমা। সুত দিয়া TDS পৰিমাণৰ ওপৰত, ওচৰৰ টকালৈ। এয়া এখন কাৰ্যপত্ৰ (worksheet): দাবী কৰা পৰিমাণ TRACES ত TDS ৰ প্ৰক্ৰিয়াকৰণে নিৰ্ধাৰণ কৰে। " + SHORT,
    secs=[("কি লাগে, আৰু কেতিয়াৰ পৰা", [
        f"TDS কটা নাই, বা পলমকৈ কটা: যিদিনা কাটিব লাগিছিল তাৰ পৰা কটা তাৰিখলৈকে, প্ৰতি মাহ বা মাহৰ অংশৰ {_R1} সুত (ধাৰা 398(3)(a)(i), পুৰণি 201(1A)(i))।",
        f"কাটিলে, কিন্তু পলমকৈ জমা দিলে: কটা তাৰিখৰ পৰা (জমাৰ শেষ তাৰিখৰ পৰা নহয়) জমা দিয়া তাৰিখলৈকে, প্ৰতি মাহ বা মাহৰ অংশৰ {_R15} সুত (ধাৰা 398(3)(a)(ii), পুৰণি 201(1A)(ii))।",
        f"ষ্টেটমেণ্ট পলমকৈ দাখিল: শেষ তাৰিখৰ পিছদিনাৰ পৰা দাখিলৰ দিনলৈকে দৈনিক {_FEE}, ষ্টেটমেণ্টৰ TDS লৈকে সীমিত (ধাৰা 427, পুৰণি 234E)।",
        "সুত সৰল সুত। একেটা TDS ত দুয়োটা অংশই লাগিব পাৰে। সুত ষ্টেটমেণ্ট দাখিলৰ আগতে দিব লাগে (ধাৰা 398(3)(b)), আৰু মাচুলো (ধাৰা 427(2)(b))।"]),
          ("ব্যৱহাৰ কৰা শেষ তাৰিখবোৰ", [
        "জমা, Form 138, 140, 144: পিছৰ মাহৰ 7 তাৰিখৰ ভিতৰত; মাৰ্চত কটা TDS 30 এপ্ৰিলৰ ভিতৰত (আয়কৰ নিয়ম, 2026 ৰ নিয়ম 218(2))।",
        "জমা আৰু ষ্টেটমেণ্ট, Form 141: কৰ্তনৰ মাহ শেষ হোৱাৰ 30 দিনৰ ভিতৰত (নিয়ম 218(3) আৰু 219(5))।",
        "ত্ৰৈমাসিক ষ্টেটমেণ্ট, Form 138, 140, 144: 31 জুলাই (এপ্ৰিলৰ পৰা জুন), 31 অক্টোবৰ (জুলাইৰ পৰা ছেপ্তেম্বৰ), 31 জানুৱাৰী (অক্টোবৰৰ পৰা ডিচেম্বৰ), 31 মে (জানুৱাৰীৰ পৰা মাৰ্চ) (নিয়ম 219(4))।",
        "পলমকৈ কাটিলে জমা আৰু ষ্টেটমেণ্টৰ তাৰিখ আপুনি প্ৰকৃততে কটা মাহৰ পৰা চলে; কেতিয়াও নাকাটিলে TDS প্ৰাপ্য হোৱা মাহৰ পৰা। আপোনাৰ ষ্টেটমেণ্টৰ শেষ তাৰিখ বেলেগ আছিল, যেনে বঢ়োৱা হৈছিল, তেন্তে সেইটো দিয়ক।"]),
          ("মাহ কেনেকৈ গণনা কৰা হয়", [
        "মাহৰ অংশ সম্পূৰ্ণ মাহ: ধাৰা 398(3)(a) ত “every month or part of a month” লিখা আছে, আৰু নিয়ম 269(b) ত “any fraction of a month shall be deemed to be a full month”।",
        "কোনটো মাহ, সেয়া পাঠে নিৰ্ধাৰণ নকৰে। এটা ব্যাখ্যাত সময়সীমাই চুই যোৱা সকলো কেলেণ্ডাৰ মাহ গণনা হয়: 31 মে ত প্ৰাপ্য, 1 জুনত কটা হ’লে 2 মাহ। আনটোত আৰম্ভণিৰ তাৰিখৰ পৰা মাহ গণনা হয়: 31 মে ৰ পৰা 1 জুন 1 মাহ। আপুনি আনটো নাবাছিলে এই পৃষ্ঠাই কেলেণ্ডাৰ মাহ লয়, আৰু আনটো ব্যাখ্যাৰ ফলাফলো দেখুৱায়। আপোনাৰ একাউণ্টেণ্ট বা TRACES ৰ ডিফল্ট সাৰাংশৰ সৈতে মিলাই চাওক।",
        "ঘূৰণীয়াকৰণ: নিয়ম 269(c) এ “payable by the assessee” সুতৰ বাবে পৰিমাণ ₹100 ৰ গুণিতকলৈ তললৈ নমায়। TDS ৰ প্ৰক্ৰিয়াকৰণে পৰিশোধকাৰীৰ ক্ষেত্ৰত ইয়াক প্ৰয়োগ কৰে নে নাই নিশ্চিত নহয়, সেয়েহে পৃষ্ঠাই সম্পূৰ্ণ পৰিমাণত হিচাপ কৰে আৰু বেলেগ হ’লে ঘূৰণীয়া কৰা সংখ্যা টোকাত দেখুৱায়।",
        "ষ্টেটমেণ্ট পলমকৈ দাখিল কৰিলে মূল্যায়ন বিষয়া (Assessing Officer) এ ₹10,000 ৰ পৰা ₹1,00,000 লৈকে জৰিমনাও লগাব পাৰে (ধাৰা 461, পুৰণি 271H); TDS, মাচুল আৰু সুত দি শেষ তাৰিখৰ এমাহৰ ভিতৰত ষ্টেটমেণ্ট দাখিল কৰিলে পলমৰ জৰিমনা নালাগে।",
        "1 এপ্ৰিল 2026 ৰ আগতে প্ৰাপ্য TDS (পৰিশোধ বা ক্ৰেডিট, যিটো আগতে, 31 মাৰ্চ 2026 বা তাৰ আগত) ত 1961 ৰ আইন প্ৰযোজ্য (ধাৰা 201(1A) আৰু 234E)।"])])

_HOW = r"(calendar months touched|months from the start date)"
_NM = r"(\d+ months?)"

W = {
    "calendar months touched": "চুই যোৱা কেলেণ্ডাৰ মাহ", "months from the start date": "আৰম্ভণিৰ তাৰিখৰ পৰা গণনা কৰা মাহ",
    "calendar months": "কেলেণ্ডাৰ মাহ", "months counted from the start date": "আৰম্ভণিৰ তাৰিখৰ পৰা গণনা কৰা মাহ",
    "for deducting late": "পলমকৈ কটাৰ", "for not deducting": "নকটাৰ", "for depositing late": "পলমকৈ জমা দিয়াৰ",
    "late fee": "লেট মাচুল",
    ", the date you deducted it": " (যিদিনা আপুনি কাটিলে)", ", the date you deposited it": " (যিদিনা আপুনি জমা দিলে)",
    ", the date of the payee’s return (398(3)(c))": " (প্ৰাপকৰ ৰিটাৰ্ণৰ তাৰিখ, 398(3)(c))",
}

E = {
    # tds-late-interest-fee-calculator: the form (tools/tds_late.py)
    "The TDS": "TDS", "TDS amount": "TDS ৰ পৰিমাণ",
    "The tax that should have been deducted on this payment": "এই পৰিশোধত যিমান কৰ কাটিব লাগিছিল",
    "Date it should have been deducted": "যিদিনা কাটিব লাগিছিল",
    "The date you paid or credited the amount, whichever came first": "যিদিনা আপুনি ধন দিলে বা একাউণ্টত জমা কৰিলে, যিটো আগতে হ’ল",
    "Did you deduct it?": "আপুনি কাটিছিলনে?", "Yes, late": "হয়, পলমকৈ", "Yes, on time": "হয়, সময়মতে", "No, not deducted": "নাই, কটা নাই",
    "Date you actually deducted it": "যিদিনা আপুনি প্ৰকৃততে কাটিলে", "Only if you deducted it late": "কেৱল যদি আপুনি পলমকৈ কাটিছিল",
    "Date you deposited it": "যিদিনা আপুনি জমা দিলে", "Or the day you plan to deposit it": "বা যিদিনা জমা দিয়াৰ পৰিকল্পনা আছে",
    "The statement": "ষ্টেটমেণ্ট", "Statement or return": "ষ্টেটমেণ্ট বা ৰিটাৰ্ণ",
    "This also sets the deposit due date": "ইয়াৰ দ্বাৰাই জমাৰ শেষ তাৰিখো নিৰ্ধাৰিত হয়",
    "Form 140: quarterly statement, payments to residents (old 26Q)": "Form 140: ত্ৰৈমাসিক ষ্টেটমেণ্ট, নিবাসীক পৰিশোধ (পুৰণি 26Q)",
    "Form 138: quarterly statement, salary (old 24Q)": "Form 138: ত্ৰৈমাসিক ষ্টেটমেণ্ট, দৰমহা (পুৰণি 24Q)",
    "Form 144: quarterly statement, payments to non-residents (old 27Q)": "Form 144: ত্ৰৈমাসিক ষ্টেটমেণ্ট, অনিবাসীক পৰিশোধ (পুৰণি 27Q)",
    "Form 141: challan-cum-statement, rent or property bought by an individual, 194M payments, crypto":
        "Form 141: চালান-তথা-বিবৃতি, ব্যক্তিয়ে দিয়া ভাড়া বা সম্পত্তি ক্ৰয়, 194M পৰিশোধ, ক্ৰিপ্ট’",
    "Due date of the statement": "ষ্টেটমেণ্টৰ শেষ তাৰিখ",
    "Blank: worked out from the Rules for the quarter or month of deduction": "খালী থাকিলে কৰ্তনৰ ত্ৰৈমাসিক বা মাহৰ পৰা নিয়ম অনুসৰি উলিওৱা হয়",
    "Date you filed it": "যিদিনা আপুনি দাখিল কৰিলে",
    "Or the day you plan to file it. Blank: no late fee is worked out": "বা যিদিনা দাখিল কৰাৰ পৰিকল্পনা আছে। খালী থাকিলে লেট মাচুল উলিওৱা নহয়",
    "TDS in the whole statement": "সম্পূৰ্ণ ষ্টেটমেণ্টৰ TDS",
    "The fee can’t be more than this. Blank: the TDS amount above": "মাচুল ইয়াতকৈ বেছি হ’ব নোৱাৰে। খালী থাকিলে ওপৰৰ TDS পৰিমাণ",
    "Counting months, and the payee’s own return": "মাহ কেনেকৈ গণিব, আৰু প্ৰাপকৰ নিজৰ ৰিটাৰ্ণ",
    "Count part of a month as": "মাহৰ অংশ কেনেকৈ গণিব",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "আইনে “every month or part of a month” বুলি কয়, কিন্তু কোনবিধ মাহ সেয়া নকয়। কেলেণ্ডাৰ মাহত একে বা বেছি হয়।",
    "Each calendar month touched": "চুই যোৱা প্ৰতিটো কেলেণ্ডাৰ মাহ", "Months from the start date": "আৰম্ভণিৰ তাৰিখৰ পৰা মাহ",
    "Payee filed their return on": "প্ৰাপকে ৰিটাৰ্ণ এইদিনা দাখিল কৰিছিল",
    "Only if you did not deduct, the payee has filed, counted this income and paid the tax, and an accountant certifies it in Form 149":
        "কেৱল যদি আপুনি কটা নাছিল, আৰু প্ৰাপকে ৰিটাৰ্ণ দাখিল কৰি এই আয় গণনা কৰিছে আৰু কৰ দিছে, আৰু একাউণ্টেণ্টে Form 149 ত ইয়াৰ প্ৰমাণপত্ৰ দিয়ে",
    "Interest and fee on this TDS": "এই TDS ত সুত আৰু মাচুল",
    "Keep a TDS ledger for the year": "বছৰটোৰ TDS খাতা ৰাখক", "Check the TDS rate and limit": "TDS ৰ হাৰ আৰু সীমা চাওক",
    # tds-late-interest-fee-calculator: results (static/t/tds-late.js)
    "The rates did not load. Reload the page.": "হাৰবোৰ ল’ড নহ’ল। পৃষ্ঠাটো পুনৰ খোলক।",
    "Enter the TDS amount and the date it should have been deducted.": "TDS ৰ পৰিমাণ আৰু কাটিব লগা তাৰিখ দিয়ক।",
    "The TDS amount can’t be below zero.": "TDS ৰ পৰিমাণ শূন্যতকৈ কম হ’ব নোৱাৰে।",
    "Enter the date the TDS should have been deducted: the date you paid or credited the amount, whichever came first.":
        "TDS কাটিব লগা তাৰিখ দিয়ক: যিদিনা আপুনি ধন দিলে বা একাউণ্টত জমা কৰিলে, যিটো আগতে হ’ল।",
    "Enter the date you actually deducted the TDS, or choose “Yes, on time” or “No, not deducted”.":
        "যিদিনা আপুনি প্ৰকৃততে TDS কাটিলে সেই তাৰিখ দিয়ক, বা “হয়, সময়মতে” বা “নাই, কটা নাই” বাছক।",
    "The date you deducted can’t be before the date it should have been deducted. If you deducted early, choose “Yes, on time”.":
        "কটা তাৰিখ কাটিব লগা তাৰিখৰ আগত হ’ব নোৱাৰে। আগতে কাটিলে “হয়, সময়মতে” বাছক।",
    "Enter the date you deposited the TDS, or the day you plan to.": "যিদিনা আপুনি TDS জমা দিলে, বা যিদিনা জমা দিয়াৰ পৰিকল্পনা আছে, সেই তাৰিখ দিয়ক।",
    "The deposit date can’t be before the date you deducted the TDS.": "জমাৰ তাৰিখ TDS কটা তাৰিখৰ আগত হ’ব নোৱাৰে।",
    "The deposit date can’t be before the date the TDS should have been deducted.": "জমাৰ তাৰিখ TDS কাটিব লগা তাৰিখৰ আগত হ’ব নোৱাৰে।",
    "No interest or fee <em>on these dates</em>": "<em>এই তাৰিখবোৰত</em> কোনো সুত বা মাচুল নাই",
    "No interest or fee on these dates": "এই তাৰিখবোৰত কোনো সুত বা মাচুল নাই",
    "No interest or fee on these dates.": "এই তাৰিখবোৰত কোনো সুত বা মাচুল নাই।",
    "TDS deducted and deposited on time and the statement filed by its due date.": "TDS সময়মতে কটা আৰু জমা দিয়া হৈছে, আৰু ষ্টেটমেণ্ট শেষ তাৰিখৰ ভিতৰত দাখিল কৰা হৈছে।",
    "TDS deducted and deposited on time.": "TDS সময়মতে কটা আৰু জমা দিয়া হৈছে।",
    "Late statement fee": "পলমকৈ দাখিল কৰা ষ্টেটমেণ্টৰ মাচুল", "Days late": "কিমান দিন পলম", "Not entered": "দিয়া হোৱা নাই",
    "Deposit was due by": "জমাৰ শেষ তাৰিখ", "Statement was due by": "ষ্টেটমেণ্টৰ শেষ তাৰিখ",
    "Pay the interest before you file the statement (section 398(3)(b)). Add the filing date to see any late fee.":
        "ষ্টেটমেণ্ট দাখিলৰ আগতে সুত দিয়ক (ধাৰা 398(3)(b))। কোনো লেট মাচুল চাবলৈ দাখিলৰ তাৰিখ দিয়ক।",
    "Should have been deducted on": "এইদিনা কাটিব লাগিছিল", "The date of payment or credit, whichever came first": "পৰিশোধ বা ক্ৰেডিটৰ তাৰিখ, যিটো আগতে",
    "Interest for deducting late, 398(3)(a)(i), old 201(1A)": "পলমকৈ কটাৰ সুত, 398(3)(a)(i), পুৰণি 201(1A)",
    "Interest for not deducting, 398(3)(a)(i), old 201(1A)": "নকটাৰ সুত, 398(3)(a)(i), পুৰণি 201(1A)",
    "Deducted on time, so nothing is charged": "সময়মতে কটা, সেয়েহে একো নালাগে",
    "Deposit due date": "জমাৰ শেষ তাৰিখ",
    "The 7th of the next month after you deducted it (rule 218)": "আপুনি কটা মাহৰ পিছৰ মাহৰ 7 তাৰিখ (নিয়ম 218)",
    "The 7th of the next month after the TDS fell due (rule 218)": "TDS প্ৰাপ্য হোৱা মাহৰ পিছৰ মাহৰ 7 তাৰিখ (নিয়ম 218)",
    "30 April, for March after you deducted it (rule 218)": "মাৰ্চত কটা TDS ৰ বাবে 30 এপ্ৰিল (নিয়ম 218)",
    "30 April, for March after the TDS fell due (rule 218)": "মাৰ্চত প্ৰাপ্য TDS ৰ বাবে 30 এপ্ৰিল (নিয়ম 218)",
    "30 days from the end of the month after you deducted it (rule 218)": "আপুনি কটা মাহ শেষ হোৱাৰ পৰা 30 দিন (নিয়ম 218)",
    "30 days from the end of the month after the TDS fell due (rule 218)": "TDS প্ৰাপ্য হোৱা মাহ শেষ হোৱাৰ পৰা 30 দিন (নিয়ম 218)",
    "Interest for depositing late, 398(3)(a)(ii)": "পলমকৈ জমা দিয়াৰ সুত, 398(3)(a)(ii)",
    "Interest for depositing late, 398(3)(a)(ii), old 201(1A)": "পলমকৈ জমা দিয়াৰ সুত, 398(3)(a)(ii), পুৰণি 201(1A)",
    "Nothing was deducted, so this part does not apply": "একো কটা হোৱা নাই, সেয়েহে এই অংশ প্ৰযোজ্য নহয়",
    "Statement due date": "ষ্টেটমেণ্টৰ শেষ তাৰিখ",
    "Form 141: 30 days from the end of the month (rule 219(5))": "Form 141: মাহ শেষ হোৱাৰ পৰা 30 দিন (নিয়ম 219(5))",
    "Late fee, section 427, old 234E": "লেট মাচুল, ধাৰা 427, পুৰণি 234E",
    "Enter the date you filed or plan to file to work it out": "ইয়াক উলিয়াবলৈ দাখিলৰ তাৰিখ, বা যিদিনা দাখিল কৰাৰ পৰিকল্পনা আছে, দিয়ক",
    "Interest and fee in all": "মুঠ সুত আৰু মাচুল",
    "The 1% runs to the payee’s return only if you are not treated as in default: the payee included the income, paid the tax, and an accountant certifies it in Form 149 (section 398(2)).":
        "1% প্ৰাপকৰ ৰিটাৰ্ণলৈকে তেতিয়াহে চলে যেতিয়া আপোনাক খেলাপী (in default) বুলি ধৰা নহয়: প্ৰাপকে আয় গণনা কৰিছে, কৰ দিছে, আৰু একাউণ্টেণ্টে Form 149 ত ইয়াৰ প্ৰমাণপত্ৰ দিয়ে (ধাৰা 398(2))।",
    "The Act runs the 1% to the date the tax “is deducted”. Where it never was, we count to the date you deposit it. That reading is not confirmed; if the payee has filed and paid, see the optional box for the payee’s return.":
        "আইনে 1% সেই তাৰিখলৈকে চলায় যেতিয়া কৰ “is deducted”। য’ত কেতিয়াও কটা হোৱা নাই, তাত আমি জমা দিয়া তাৰিখলৈকে গণনা কৰোঁ। এই ব্যাখ্যা নিশ্চিত নহয়; প্ৰাপকে ৰিটাৰ্ণ দাখিল কৰি কৰ দিছে যদি, প্ৰাপকৰ ৰিটাৰ্ণৰ ইচ্ছাধীন বাকচটো চাওক।",
    "The statement date follows the month the TDS fell due. If your statement for it was due on another date, enter it.":
        "ষ্টেটমেণ্টৰ তাৰিখ TDS প্ৰাপ্য হোৱা মাহৰ পৰা চলে। আপোনাৰ ষ্টেটমেণ্ট আন তাৰিখত প্ৰাপ্য আছিল যদি সেইটো দিয়ক।",
}

P = [
    # tds-late-interest-fee-calculator (static/t/tds-late.js)
    (r"^Interest and fee: " + EM + A + EM2 + r"$", "সুত আৰু মাচুল: $1$2$3"),
    (r"^(.+)\. Months counted as " + _HOW + r"\.$", "$1। মাহ গণনাৰ পদ্ধতি: $2।"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee), (.+)$", "$2 $1, $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee) and (.+)$", "$2 $1 আৰু $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee)$", "$2 $1"),
    (r"^Deducting late, " + RATE + r" a month$", "পলমকৈ কটা, মাহত $1"),
    (r"^Depositing late, " + RATE + r" a month$", "পলমকৈ জমা, মাহত $1"),
    (r"^<b>Penalty risk\.</b> Filed more than a month after " + D + r", so the Assessing Officer may also impose a penalty of " + A + r" to " + A
     + r" \(section 461, old 271H\)\.$",
     "<b>জৰিমনাৰ আশংকা।</b> $1 ৰ এমাহতকৈ বেছি পিছত দাখিল কৰা হৈছে, সেয়েহে মূল্যায়ন বিষয়া (Assessing Officer) এ $2 ৰ পৰা $3 লৈকে জৰিমনাও লগাব পাৰে (ধাৰা 461, পুৰণি 271H)।"),
    (r"^<b>No penalty for the delay</b> if the TDS, the fee and the interest are paid before you file, and you file by " + D + r" \(section 461\(2\)\)\.$",
     "<b>পলমৰ বাবে কোনো জৰিমনা নাই</b>, যদি TDS, মাচুল আৰু সুত দাখিলৰ আগতে দিয়া হয় আৰু আপুনি $1 ৰ ভিতৰত দাখিল কৰে (ধাৰা 461(2))।"),
    (r"^" + D + r" to " + D + r"(, the date you deducted it|, the date you deposited it|, the date of the payee’s return \(398\(3\)\(c\)\)): " + _NM
     + r" \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$", "$1 ৰ পৰা $2$3 লৈকে: $4 ($5)। $6 × $7 × $8"),
    (r"^Deposited on " + D + r", by the due date, so nothing is charged$", "$1 ত জমা দিয়া হৈছে, শেষ তাৰিখৰ ভিতৰত, সেয়েহে একো নালাগে"),
    (r"^Deposited on " + D + r", after the due date, so interest runs from the date of deduction, " + D + r": " + _NM + r" \(" + _HOW + r"\)\. "
     + A + r" × " + RATE + r" × (\d+)$",
     "$1 ত জমা দিয়া হৈছে, শেষ তাৰিখৰ পিছত, সেয়েহে সুত কটা তাৰিখ $2 ৰ পৰা চলে: $3 ($4)। $5 × $6 × $7"),
    (r"^Form (\d{3}): the quarter’s due date \(rule 219\(4\)\)$", "Form $1: ত্ৰৈমাসিকৰ শেষ তাৰিখ (নিয়ম 219(4))"),
    (r"^Filed on " + D + r", by the due date, so no fee$", "$1 ত দাখিল কৰা হৈছে, শেষ তাৰিখৰ ভিতৰত, সেয়েহে কোনো মাচুল নাই"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", capped at the tax deductible, " + A + r"$",
     "$1 ৰ পৰা $2 লৈকে: $3 × $4 = $5, কাটিব লগা কৰ $6 লৈকে সীমিত"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", under the cap of " + A + r"$",
     "$1 ৰ পৰা $2 লৈকে: $3 × $4 = $5, $6 ৰ সীমাৰ ভিতৰত"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of " + A
     + r" \((.+)\), " + A + r" in all\. The Act does not say which month it means\.$",
     "<b>গণনাৰ আনটো পদ্ধতি।</b> $1 ৰে সুত $3 ৰ সলনি $2 হয় ($4), মুঠ $5। আইনে কোনবিধ মাহ বুজাইছে সেয়া নকয়।"),
    (r"^" + _NM + r" at " + RATE + r", " + _NM + r" at " + RATE + r"$", "$2 হাৰত $1, $4 হাৰত $3"),
    (r"^" + _NM + r" at " + RATE + r"$", "$2 হাৰত $1"),
    (r"^If the TDS is rounded down to " + A + r" first \(rule 269\(c\), not confirmed for TDS interest\), the interest is " + A + r"\.$",
     "যদি TDS প্ৰথমে $1 লৈ তললৈ ঘূৰোৱা হয় (নিয়ম 269(c); TDS ৰ সুতৰ বাবে নিশ্চিত নহয়), তেন্তে সুত $2 হয়।"),
    (r"^The deposit and statement dates follow (" + MON + r"), the month you deducted\. If your statement for that payment was due on another date, enter it\.$",
     "জমা আৰু ষ্টেটমেণ্টৰ তাৰিখ $1 ৰ পৰা চলে, যিটো মাহত আপুনি কাটিছিল। সেই পৰিশোধৰ ষ্টেটমেণ্ট আন তাৰিখত প্ৰাপ্য আছিল যদি সেইটো দিয়ক।"),
    (r"^The TDS in the whole statement can’t be less than this TDS, so the cap is " + A + r"\.$",
     "সম্পূৰ্ণ ষ্টেটমেণ্টৰ TDS এই TDS তকৈ কম হ’ব নোৱাৰে, সেয়েহে সীমা $1।"),
    (r"^This works under the Income-tax Act, 2025, for TDS due from " + D + r"\. Where the payment or credit was on or before 31 March 2026, the 1961 Act applies \(sections 201\(1A\) and 234E\)\.$",
     "এইটো আয়কৰ আইন, 2025 অনুসৰি $1 ৰ পৰা প্ৰাপ্য TDS ৰ বাবে। য’ত পৰিশোধ বা ক্ৰেডিট 31 মাৰ্চ 2026 বা তাৰ আগতে হৈছিল, তাত 1961 ৰ আইন প্ৰযোজ্য (ধাৰা 201(1A) আৰু 234E)।"),
    (r"^TDS late interest and fee: " + A + r" \(" + A + r" for deducting late, " + A + r" for depositing late, " + A + r" late fee\)\. Worked out on TaxBachat; not advice\.$",
     "TDS পলমৰ সুত আৰু মাচুল: $1 (পলমকৈ কটাৰ $2, পলমকৈ জমা দিয়াৰ $3, লেট মাচুল $4)। TaxBachat ত উলিওৱা; পৰামৰ্শ নহয়।"),
]
