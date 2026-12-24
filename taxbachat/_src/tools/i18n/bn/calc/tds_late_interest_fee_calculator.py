"""Bengali page bn/tds-late-interest-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_late.py (the form; the rates in RATES, read here too), static/t/tds-late.js."""
import config as C

from tools.i18n.bn.ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, MON, RATE
from tools.tds_late import RATES

Y = C.TAX_YEAR
_R1, _R15 = f"{RATES['late_deduct'] * 100:g}%", f"{RATES['late_pay'] * 100:g}%"   # 1%, 1.5%
_FEE = f"₹{RATES['fee_day']:,}"                                                      # ₹200

PAGE = dict(
    name="TDS দেরির সুদ আর লেট ফি",
    title=f"TDS দেরির সুদ আর লেট ফি ক্যালকুলেটর, বাংলায় | {C.SITE_NAME}",
    desc=f"TDS দেরিতে কেটেছেন, কাটেননি বা দেরিতে জমা দিয়েছেন? {_R1} আর {_R15} মাসিক সুদ আর দেরিতে জমা দেওয়া স্টেটমেন্টের "
         f"{_FEE} দৈনিক ফি, প্রতিটি ধাপসহ দেখুন।",
    blurb=f"TDS দেরিতে কাটা বা জমা দেওয়ার জন্য {_R1} আর {_R15} মাসিক সুদ, আর দেরিতে জমা দেওয়া স্টেটমেন্টের {_FEE} দৈনিক ফি।",
    h1="TDS দেরির সুদ আর লেট ফি ক্যালকুলেটর",
    lede="নিয়োগকর্তা, ব্যবসা, ভাড়ায় TDS কাটা ভাড়াটে বা সম্পত্তির ক্রেতার জন্য। TDS-এর অঙ্ক, কাটার তারিখ, "
         "আপনি কবে কেটেছেন আর কবে জমা দিয়েছেন, আর স্টেটমেন্ট কবে জমা দিয়েছেন, এগুলি লিখুন। দেরির প্রতিটি মাসের সুদ আর লেট ফি দেখুন, হিসাবের "
         "প্রতিটি ধাপসহ।",
    small="1 এপ্রিল 2026 থেকে দেয় TDS-এর জন্য, আয়কর আইন, 2025 অনুযায়ী, এমন প্রদানকারীর জন্য যিনি সরকারি দপ্তর নন। TDS-এর একটি "
          "অঙ্ক, একবারে জমা। সুদ লেখা TDS অঙ্কের ওপর, নিকটতম টাকা পর্যন্ত। এটা একটা ওয়ার্কশিট (worksheet): দাবি করা "
          "অঙ্ক TRACES-এ TDS-এর প্রসেসিং ঠিক করে। " + SHORT,
    secs=[("কী লাগে, আর কবে থেকে", [
        f"TDS কাটেননি, বা দেরিতে কেটেছেন: যে তারিখে কাটার কথা ছিল সেখান থেকে কাটার তারিখ পর্যন্ত, প্রতি মাস বা মাসের অংশের {_R1} সুদ "
        "(ধারা 398(3)(a)(i), পুরনো 201(1A)(i))।",
        f"কেটেছেন, কিন্তু দেরিতে জমা দিয়েছেন: কাটার তারিখ থেকে (জমার শেষ তারিখ থেকে নয়) জমা দেওয়ার তারিখ পর্যন্ত, প্রতি মাস বা মাসের "
        f"অংশের {_R15} সুদ (ধারা 398(3)(a)(ii), পুরনো 201(1A)(ii))।",
        f"স্টেটমেন্ট দেরিতে জমা: শেষ তারিখের পরের দিন থেকে জমার দিন পর্যন্ত {_FEE} দৈনিক, স্টেটমেন্টের TDS পর্যন্ত সীমিত (ধারা 427, পুরনো 234E)।",
        "সুদ সরল সুদ। একই TDS-এ দুটো অংশই লাগতে পারে। সুদ স্টেটমেন্ট জমার আগে দিতে হয় (ধারা 398(3)(b)), "
        "আর ফি-ও (ধারা 427(2)(b))।"]),
          ("ব্যবহৃত শেষ তারিখ", [
        "জমা, Form 138, 140, 144: পরের মাসের 7 তারিখের মধ্যে; মার্চে কাটা TDS 30 এপ্রিলের মধ্যে (আয়কর নিয়ম, 2026-এর নিয়ম 218(2))।",
        "জমা আর স্টেটমেন্ট, Form 141: কাটার মাস শেষ হওয়ার 30 দিনের মধ্যে (নিয়ম 218(3) আর 219(5))।",
        "ত্রৈমাসিক স্টেটমেন্ট, Form 138, 140, 144: 31 জুলাই (এপ্রিল থেকে জুন), 31 অক্টোবর (জুলাই থেকে সেপ্টেম্বর), 31 জানুয়ারি (অক্টোবর থেকে "
        "ডিসেম্বর), 31 মে (জানুয়ারি থেকে মার্চ) (নিয়ম 219(4))।",
        "দেরিতে কাটলে জমা আর স্টেটমেন্টের তারিখ সেই মাস থেকে চলে যে মাসে আপনি আসলে কেটেছেন; কখনও না কাটলে সেই মাস থেকে "
        "যে মাসে TDS দেয় ছিল। আপনার স্টেটমেন্টের শেষ তারিখ আলাদা হলে, যেমন বাড়ানো হলে, সেটা লিখুন।"]),
          ("মাস কীভাবে গোনা হয়", [
        "মাসের অংশ পুরো মাস: ধারা 398(3)(a)-তে “every month or part of a month” লেখা আছে, আর নিয়ম 269(b)-তে “any "
        "fraction of a month shall be deemed to be a full month”।",
        "কোন মাস, তা লেখাটি ঠিক করে না। এক ব্যাখ্যায় সময়টা যে ক্যালেন্ডার মাসগুলি ছোঁয় সব গোনা হয়: 31 মে দেয়, "
        "1 জুন কাটলে 2 মাস। অন্য ব্যাখ্যায় শুরুর তারিখ থেকে মাস গোনা হয়: 31 মে থেকে 1 জুন 1 মাস। এই পাতা ক্যালেন্ডার মাস "
        "নেয়, যদি না আপনি অন্যটা বাছেন, আর অন্য ব্যাখ্যার ফলও দেখায়। আপনার অ্যাকাউন্ট্যান্ট বা TRACES-এর ডিফল্ট সারাংশ থেকে "
        "মিলিয়ে নিন।",
        "রাউন্ডিং: নিয়ম 269(c) “payable by the assessee” সুদের জন্য অঙ্ককে ₹100-এর গুণিতকে নামিয়ে আনে। TDS-এর প্রসেসিং "
        "প্রদানকারীর ওপর এটা খাটায় কি না নিশ্চিত নয়, তাই পাতাটি পুরো অঙ্কে হিসাব করে আর আলাদা হলে রাউন্ড করা "
        "অঙ্কটা নোটে দেখায়।",
        "স্টেটমেন্ট দেরিতে জমা দিলে কর নির্ধারণ আধিকারিক (Assessing Officer) ₹10,000 থেকে ₹1,00,000 পর্যন্ত জরিমানাও করতে পারেন "
        "(ধারা 461, পুরনো 271H); TDS, ফি আর সুদ দিয়ে শেষ তারিখের এক মাসের মধ্যে স্টেটমেন্ট জমা দিলে দেরির জরিমানা "
        "নেই।",
        "1 এপ্রিল 2026-এর আগে দেয় TDS (পেমেন্ট বা ক্রেডিট, যেটা আগে, 31 মার্চ 2026 বা তার আগে)-এ 1961-র আইন প্রযোজ্য "
        "(ধারা 201(1A) আর 234E)।"])])

_HOW = r"(calendar months touched|months from the start date)"
_NM = r"(\d+ months?)"

W = {
    "calendar months touched": "ছোঁয়া ক্যালেন্ডার মাস", "months from the start date": "শুরুর তারিখ থেকে গোনা মাস",
    "calendar months": "ক্যালেন্ডার মাস", "months counted from the start date": "শুরুর তারিখ থেকে গোনা মাস",
    "for deducting late": "দেরিতে কাটার জন্য", "for not deducting": "না কাটার জন্য", "for depositing late": "দেরিতে জমার জন্য",
    "late fee": "লেট ফি",
    ", the date you deducted it": " (যেদিন আপনি কেটেছেন)", ", the date you deposited it": " (যেদিন আপনি জমা দিয়েছেন)",
    ", the date of the payee’s return (398(3)(c))": " (প্রাপকের রিটার্নের তারিখ, 398(3)(c))",
}

E = {
    # tds-late-interest-fee-calculator: the form (tools/tds_late.py)
    "The TDS": "TDS", "TDS amount": "TDS-এর অঙ্ক",
    "The tax that should have been deducted on this payment": "এই পেমেন্টে যত কর কাটা উচিত ছিল",
    "Date it should have been deducted": "যে তারিখে কাটার কথা ছিল",
    "The date you paid or credited the amount, whichever came first": "যেদিন আপনি টাকা দিয়েছেন বা অ্যাকাউন্টে জমা করেছেন, যেটা আগে",
    "Did you deduct it?": "আপনি কি কেটেছেন?", "Yes, late": "হ্যাঁ, দেরিতে", "Yes, on time": "হ্যাঁ, সময়মতো", "No, not deducted": "না, কাটা হয়নি",
    "Date you actually deducted it": "যেদিন আপনি আসলে কেটেছেন", "Only if you deducted it late": "শুধু তখন, যখন আপনি দেরিতে কেটেছেন",
    "Date you deposited it": "যেদিন আপনি জমা দিয়েছেন", "Or the day you plan to deposit it": "বা যেদিন জমা দেওয়ার ইচ্ছা",
    "The statement": "স্টেটমেন্ট", "Statement or return": "স্টেটমেন্ট বা রিটার্ন",
    "This also sets the deposit due date": "এতেই জমার শেষ তারিখও ঠিক হয়",
    "Form 140: quarterly statement, payments to residents (old 26Q)": "Form 140: ত্রৈমাসিক স্টেটমেন্ট, বাসিন্দাদের পেমেন্ট (পুরনো 26Q)",
    "Form 138: quarterly statement, salary (old 24Q)": "Form 138: ত্রৈমাসিক স্টেটমেন্ট, বেতন (পুরনো 24Q)",
    "Form 144: quarterly statement, payments to non-residents (old 27Q)": "Form 144: ত্রৈমাসিক স্টেটমেন্ট, অনাবাসীদের পেমেন্ট (পুরনো 27Q)",
    "Form 141: challan-cum-statement, rent or property bought by an individual, 194M payments, crypto":
        "Form 141: চালান-কাম-স্টেটমেন্ট, ব্যক্তির ভাড়া বা সম্পত্তি কেনা, 194M পেমেন্ট, ক্রিপ্টো",
    "Due date of the statement": "স্টেটমেন্টের শেষ তারিখ",
    "Blank: worked out from the Rules for the quarter or month of deduction": "খালি রাখলে কাটার ত্রৈমাসিক বা মাস থেকে, নিয়ম অনুযায়ী বের করা হয়",
    "Date you filed it": "যেদিন আপনি জমা দিয়েছেন",
    "Or the day you plan to file it. Blank: no late fee is worked out": "বা যেদিন জমা দেওয়ার ইচ্ছা। খালি রাখলে লেট ফি হিসাব হয় না",
    "TDS in the whole statement": "পুরো স্টেটমেন্টের TDS",
    "The fee can’t be more than this. Blank: the TDS amount above": "ফি এর বেশি হতে পারে না। খালি রাখলে ওপরের TDS অঙ্ক",
    "Counting months, and the payee’s own return": "মাস কীভাবে গুনবেন, আর প্রাপকের নিজের রিটার্ন",
    "Count part of a month as": "মাসের অংশ কীভাবে গুনবেন",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "আইন বলে “every month or part of a month”, কিন্তু কোন মাস তা বলে না। ক্যালেন্ডার মাসে সমান বা বেশি হয়।",
    "Each calendar month touched": "ছোঁয়া প্রতিটি ক্যালেন্ডার মাস", "Months from the start date": "শুরুর তারিখ থেকে মাস",
    "Payee filed their return on": "প্রাপক রিটার্ন এই দিনে জমা দিয়েছেন",
    "Only if you did not deduct, the payee has filed, counted this income and paid the tax, and an accountant certifies it in Form 149":
        "শুধু তখন, যখন আপনি কাটেননি, আর প্রাপক রিটার্ন জমা দিয়ে এই আয় ধরেছেন ও কর দিয়েছেন, আর অ্যাকাউন্ট্যান্ট Form 149-এ এর সার্টিফিকেট দেন",
    "Interest and fee on this TDS": "এই TDS-এ সুদ আর ফি",
    "Keep a TDS ledger for the year": "সারা বছরের TDS খাতা রাখুন", "Check the TDS rate and limit": "TDS-এর হার আর সীমা দেখুন",
    # tds-late-interest-fee-calculator: results (static/t/tds-late.js)
    "The rates did not load. Reload the page.": "হার লোড হয়নি। পাতাটি আবার খুলুন।",
    "Enter the TDS amount and the date it should have been deducted.": "TDS-এর অঙ্ক আর কাটার তারিখ লিখুন।",
    "The TDS amount can’t be below zero.": "TDS-এর অঙ্ক শূন্যের কম হতে পারে না।",
    "Enter the date the TDS should have been deducted: the date you paid or credited the amount, whichever came first.":
        "TDS কাটার তারিখ লিখুন: যেদিন আপনি টাকা দিয়েছেন বা অ্যাকাউন্টে জমা করেছেন, যেটা আগে।",
    "Enter the date you actually deducted the TDS, or choose “Yes, on time” or “No, not deducted”.":
        "যেদিন আপনি আসলে TDS কেটেছেন সেই তারিখ লিখুন, বা “হ্যাঁ, সময়মতো” বা “না, কাটা হয়নি” বেছে নিন।",
    "The date you deducted can’t be before the date it should have been deducted. If you deducted early, choose “Yes, on time”.":
        "কাটার তারিখ যে তারিখে কাটার কথা ছিল তার আগে হতে পারে না। আগে কেটে থাকলে “হ্যাঁ, সময়মতো” বেছে নিন।",
    "Enter the date you deposited the TDS, or the day you plan to.": "যেদিন আপনি TDS জমা দিয়েছেন, বা যেদিন জমা দেওয়ার ইচ্ছা, তা লিখুন।",
    "The deposit date can’t be before the date you deducted the TDS.": "জমার তারিখ TDS কাটার তারিখের আগে হতে পারে না।",
    "The deposit date can’t be before the date the TDS should have been deducted.": "জমার তারিখ যে তারিখে TDS কাটার কথা ছিল তার আগে হতে পারে না।",
    "No interest or fee <em>on these dates</em>": "<em>এই তারিখগুলিতে</em> কোনো সুদ বা ফি নেই",
    "No interest or fee on these dates": "এই তারিখগুলিতে কোনো সুদ বা ফি নেই",
    "No interest or fee on these dates.": "এই তারিখগুলিতে কোনো সুদ বা ফি নেই।",
    "TDS deducted and deposited on time and the statement filed by its due date.": "TDS সময়মতো কাটা আর জমা হয়েছে, আর স্টেটমেন্ট শেষ তারিখের মধ্যে জমা হয়েছে।",
    "TDS deducted and deposited on time.": "TDS সময়মতো কাটা আর জমা হয়েছে।",
    "Late statement fee": "দেরিতে জমা দেওয়া স্টেটমেন্টের ফি", "Days late": "কত দিন দেরি", "Not entered": "লেখা হয়নি",
    "Deposit was due by": "জমার শেষ তারিখ", "Statement was due by": "স্টেটমেন্টের শেষ তারিখ",
    "Pay the interest before you file the statement (section 398(3)(b)). Add the filing date to see any late fee.":
        "স্টেটমেন্ট জমার আগে সুদ দিন (ধারা 398(3)(b))। লেট ফি দেখতে জমার তারিখ লিখুন।",
    "Should have been deducted on": "কাটার কথা ছিল এই দিনে", "The date of payment or credit, whichever came first": "পেমেন্ট বা ক্রেডিটের তারিখ, যেটা আগে",
    "Interest for deducting late, 398(3)(a)(i), old 201(1A)": "দেরিতে কাটার সুদ, 398(3)(a)(i), পুরনো 201(1A)",
    "Interest for not deducting, 398(3)(a)(i), old 201(1A)": "না কাটার সুদ, 398(3)(a)(i), পুরনো 201(1A)",
    "Deducted on time, so nothing is charged": "সময়মতো কাটা হয়েছে, তাই কিছু লাগে না",
    "Deposit due date": "জমার শেষ তারিখ",
    "The 7th of the next month after you deducted it (rule 218)": "যে মাসে আপনি কেটেছেন, তার পরের মাসের 7 তারিখ (নিয়ম 218)",
    "The 7th of the next month after the TDS fell due (rule 218)": "যে মাসে TDS দেয় ছিল, তার পরের মাসের 7 তারিখ (নিয়ম 218)",
    "30 April, for March after you deducted it (rule 218)": "মার্চে কাটা TDS-এর জন্য 30 এপ্রিল (নিয়ম 218)",
    "30 April, for March after the TDS fell due (rule 218)": "মার্চে দেয় TDS-এর জন্য 30 এপ্রিল (নিয়ম 218)",
    "30 days from the end of the month after you deducted it (rule 218)": "যে মাসে আপনি কেটেছেন, তা শেষ হওয়ার 30 দিন (নিয়ম 218)",
    "30 days from the end of the month after the TDS fell due (rule 218)": "যে মাসে TDS দেয় ছিল, তা শেষ হওয়ার 30 দিন (নিয়ম 218)",
    "Interest for depositing late, 398(3)(a)(ii)": "দেরিতে জমার সুদ, 398(3)(a)(ii)",
    "Interest for depositing late, 398(3)(a)(ii), old 201(1A)": "দেরিতে জমার সুদ, 398(3)(a)(ii), পুরনো 201(1A)",
    "Nothing was deducted, so this part does not apply": "কিছুই কাটা হয়নি, তাই এই অংশ প্রযোজ্য নয়",
    "Statement due date": "স্টেটমেন্টের শেষ তারিখ",
    "Form 141: 30 days from the end of the month (rule 219(5))": "Form 141: মাস শেষ হওয়ার 30 দিন (নিয়ম 219(5))",
    "Late fee, section 427, old 234E": "লেট ফি, ধারা 427, পুরনো 234E",
    "Enter the date you filed or plan to file to work it out": "এটা হিসাব করতে জমার তারিখ, বা যেদিন জমা দেওয়ার ইচ্ছা, লিখুন",
    "Interest and fee in all": "মোট সুদ আর ফি",
    "The 1% runs to the payee’s return only if you are not treated as in default: the payee included the income, paid the tax, and an accountant certifies it in Form 149 (section 398(2)).":
        "1% প্রাপকের রিটার্ন পর্যন্ত তখনই চলে যখন আপনাকে খেলাপি (in default) ধরা হয় না: প্রাপক আয় ধরেছেন, কর দিয়েছেন, আর অ্যাকাউন্ট্যান্ট "
        "Form 149-এ এর সার্টিফিকেট দেন (ধারা 398(2))।",
    "The Act runs the 1% to the date the tax “is deducted”. Where it never was, we count to the date you deposit it. That reading is not confirmed; if the payee has filed and paid, see the optional box for the payee’s return.":
        "আইন 1% চালায় সেই তারিখ পর্যন্ত যখন কর “is deducted”। যেখানে কখনও কাটাই হয়নি, আমরা জমার তারিখ পর্যন্ত গুনি। এই ব্যাখ্যা "
        "নিশ্চিত নয়; প্রাপক রিটার্ন জমা দিয়ে কর মিটিয়ে দিলে, প্রাপকের রিটার্নের ঐচ্ছিক ঘরটি দেখুন।",
    "The statement date follows the month the TDS fell due. If your statement for it was due on another date, enter it.":
        "স্টেটমেন্টের তারিখ সেই মাস থেকে চলে যে মাসে TDS দেয় ছিল। আপনার স্টেটমেন্ট অন্য কোনো তারিখের মধ্যে দেয় হলে, সেটা লিখুন।",
}

P = [
    # tds-late-interest-fee-calculator (static/t/tds-late.js)
    (r"^Interest and fee: " + EM + A + EM2 + r"$", "সুদ আর ফি: $1$2$3"),
    (r"^(.+)\. Months counted as " + _HOW + r"\.$", "$1। মাস গোনার নিয়ম: $2।"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee), (.+)$", "$2 $1, $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee) and (.+)$", "$2 $1 আর $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee)$", "$2 $1"),
    (r"^Deducting late, " + RATE + r" a month$", "দেরিতে কাটা, মাসে $1"),
    (r"^Depositing late, " + RATE + r" a month$", "দেরিতে জমা, মাসে $1"),
    (r"^<b>Penalty risk\.</b> Filed more than a month after " + D + r", so the Assessing Officer may also impose a penalty of " + A + r" to " + A
     + r" \(section 461, old 271H\)\.$",
     "<b>জরিমানার ঝুঁকি।</b> $1-এর এক মাসের বেশি পরে জমা দিয়েছেন, তাই কর নির্ধারণ আধিকারিক (Assessing Officer) $2 থেকে $3 পর্যন্ত জরিমানাও "
     "করতে পারেন (ধারা 461, পুরনো 271H)।"),
    (r"^<b>No penalty for the delay</b> if the TDS, the fee and the interest are paid before you file, and you file by " + D + r" \(section 461\(2\)\)\.$",
     "<b>দেরির কোনো জরিমানা নেই</b>, যদি জমার আগে TDS, ফি আর সুদ মিটিয়ে দেন আর $1-এর মধ্যে জমা দেন (ধারা 461(2))।"),
    (r"^" + D + r" to " + D + r"(, the date you deducted it|, the date you deposited it|, the date of the payee’s return \(398\(3\)\(c\)\)): " + _NM
     + r" \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$", "$1 থেকে $2$3 পর্যন্ত: $4 ($5)। $6 × $7 × $8"),
    (r"^Deposited on " + D + r", by the due date, so nothing is charged$", "$1-এ জমা দিয়েছেন, শেষ তারিখের মধ্যে, তাই কিছু লাগে না"),
    (r"^Deposited on " + D + r", after the due date, so interest runs from the date of deduction, " + D + r": " + _NM + r" \(" + _HOW + r"\)\. "
     + A + r" × " + RATE + r" × (\d+)$",
     "$1-এ জমা দিয়েছেন, শেষ তারিখের পরে, তাই সুদ কাটার তারিখ $2 থেকে চলে: $3 ($4)। $5 × $6 × $7"),
    (r"^Form (\d{3}): the quarter’s due date \(rule 219\(4\)\)$", "Form $1: ত্রৈমাসিকের শেষ তারিখ (নিয়ম 219(4))"),
    (r"^Filed on " + D + r", by the due date, so no fee$", "$1-এ জমা দিয়েছেন, শেষ তারিখের মধ্যে, তাই কোনো ফি নেই"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", capped at the tax deductible, " + A + r"$",
     "$1 থেকে $2 পর্যন্ত: $3 × $4 = $5, কাটার যোগ্য কর $6-এ সীমিত"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", under the cap of " + A + r"$",
     "$1 থেকে $2 পর্যন্ত: $3 × $4 = $5, $6 সীমার মধ্যে"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of " + A
     + r" \((.+)\), " + A + r" in all\. The Act does not say which month it means\.$",
     "<b>গোনার অন্য নিয়ম।</b> $1 দিয়ে সুদ $3-এর বদলে $2 হয় ($4), মোট $5। আইন বলে না কোন মাস বোঝানো হয়েছে।"),
    (r"^" + _NM + r" at " + RATE + r", " + _NM + r" at " + RATE + r"$", "$2-এ $1, $4-এ $3"),
    (r"^" + _NM + r" at " + RATE + r"$", "$2-এ $1"),
    (r"^If the TDS is rounded down to " + A + r" first \(rule 269\(c\), not confirmed for TDS interest\), the interest is " + A + r"\.$",
     "TDS আগে $1 পর্যন্ত নামিয়ে রাউন্ড করলে (নিয়ম 269(c); TDS-এর সুদের জন্য নিশ্চিত নয়), সুদ হয় $2।"),
    (r"^The deposit and statement dates follow (" + MON + r"), the month you deducted\. If your statement for that payment was due on another date, enter it\.$",
     "জমা আর স্টেটমেন্টের তারিখ $1 থেকে চলে, যে মাসে আপনি কেটেছেন। সেই পেমেন্টের স্টেটমেন্ট অন্য কোনো তারিখের মধ্যে দেয় হলে, সেটা লিখুন।"),
    (r"^The TDS in the whole statement can’t be less than this TDS, so the cap is " + A + r"\.$",
     "পুরো স্টেটমেন্টের TDS এই TDS-এর কম হতে পারে না, তাই সীমা $1।"),
    (r"^This works under the Income-tax Act, 2025, for TDS due from " + D + r"\. Where the payment or credit was on or before 31 March 2026, the 1961 Act applies \(sections 201\(1A\) and 234E\)\.$",
     "এটা আয়কর আইন, 2025 অনুযায়ী $1 থেকে দেয় TDS-এর জন্য। যেখানে পেমেন্ট বা ক্রেডিট 31 মার্চ 2026 বা তার আগে হয়েছে, সেখানে 1961-র আইন প্রযোজ্য (ধারা 201(1A) আর 234E)।"),
    (r"^TDS late interest and fee: " + A + r" \(" + A + r" for deducting late, " + A + r" for depositing late, " + A + r" late fee\)\. Worked out on TaxBachat; not advice\.$",
     "TDS দেরির সুদ আর ফি: $1 (দেরিতে কাটার $2, দেরিতে জমার $3, লেট ফি $4)। TaxBachat-এ হিসাব করা; পরামর্শ নয়।"),
]
