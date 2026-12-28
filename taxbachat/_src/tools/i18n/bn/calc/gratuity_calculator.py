"""Bengali page bn/gratuity-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/leaving.py (the form, with its taxbox() fields), static/t/leave-gratuity.js with t/leave-lib.js."""
import config as C

from tools.i18n.bn.ui import SHORT
from tools.i18n.rx import A, U as _U, EM as _EM, EM2 as _EM2

Y = C.TAX_YEAR
_CO = "আপনার নিয়োগকর্তা TDS অন্যভাবে কাটতে পারেন।"

PAGE = dict(
    name="গ্র্যাচুইটি ক্যালকুলেটর",
    title=f"গ্র্যাচুইটি ক্যালকুলেটর বাংলায়, {Y} | {C.SITE_NAME}",
    desc="চাকরিতে যোগ দেওয়ার তারিখ, শেষ কাজের দিন আর বেতন লিখুন: আপনার গ্র্যাচুইটি কত হয়, তার কতটা করমুক্ত আর বাকিটায় কত কর লাগবে।",
    blurb="চাকরি ছাড়ার সময় পাওয়া গ্র্যাচুইটি, তার করমুক্ত অংশ আর বাকিটায় কর।",
    h1="গ্র্যাচুইটি ক্যালকুলেটর",
    lede="চাকরিতে যোগ দেওয়ার তারিখ, শেষ কাজের দিন আর বেতন লিখুন, আর দেখুন আপনার গ্র্যাচুইটি কত হওয়া উচিত, আপনি এর যোগ্য হয়েছেন "
         "কি না, এর কতটা করমুক্ত আর বাকিটায় কত কর লাগবে।",
    small=f"কর {Y} সালের, আর গ্র্যাচুইটির করযোগ্য অংশ আপনার লেখা বেতনের ওপরে বেতন হিসেবে যোগ করা হয়েছে। করমুক্ত সীমা মূল বেতন আর "
          "মহার্ঘ ভাতা (DA) থেকে বের হয়। আইনি অঙ্ক শ্রম বিধির (labour codes) মজুরি থেকে বের হয়, যা বেশি হতে পারে। " + SHORT,
    secs=[("গ্র্যাচুইটি কীভাবে হিসাব হয়", [
        "চাকরিতে যোগ দেওয়ার তারিখ থেকে শেষ কাজের দিন পর্যন্ত চাকরির সময় গুনুন। ছয় মাসের বেশি অসম্পূর্ণ বছর পুরো বছর ধরা হয়; ছয় মাস বা কম বাদ যায়।",
        "শেষ মাসের মজুরি: মূল বেতন আর মহার্ঘ ভাতা (DA)। শ্রম বিধিতে, যদি বাকি ভাতা (HRA, বিশেষ ভাতা ইত্যাদি) মোট বেতনের অর্ধেকের "
        "বেশি হয়, তবে বাড়তি অংশ মজুরিতে আবার যোগ করা হয়, যাতে মজুরি মোট বেতনের 50%-এর কম না হয়।",
        "সূত্র: প্রতি বছরের জন্য 15 দিনের মজুরি, মানে মাসিক মজুরি × 15 ÷ 26 × চাকরির বছর। 26 হল মাসের কাজের দিন।",
        "আইনি সর্বোচ্চ সীমা ₹20 লাখ। নিয়োগকর্তা নিজের ইচ্ছায় বেশি দিতে পারেন, কিন্তু পুরো কর্মজীবনে ₹20 লাখের বেশি কোনো করছাড় নেই।"]),
          ("কে যোগ্য", [
        "বেশিরভাগ মানুষের জন্য টানা পাঁচ বছরের চাকরি, যখন আপনি ইস্তফা দেন, অবসর নেন বা চাকরি থেকে ছাঁটাই হন।",
        "নির্দিষ্ট মেয়াদের (fixed-term) কর্মীরা এক বছর পরেই যোগ্য: সামাজিক সুরক্ষা বিধি, 2020 (21 নভেম্বর 2025 থেকে চালু) তাঁদের করা চাকরির অনুপাতে গ্র্যাচুইটি দেয়।",
        "মৃত্যু বা অক্ষমতায় কোনো ন্যূনতম চাকরিকাল নেই: গ্র্যাচুইটি আপনি বা আপনার মনোনীত ব্যক্তি (nominee) পান।",
        "গুরুতর অসদাচরণের জন্য বরখাস্ত হলে গ্র্যাচুইটি কমানো বা আটকানো যেতে পারে। এটা আইনি প্রশ্ন; কোনো উকিলকে জিজ্ঞেস করুন।"]),
          ("কর কীভাবে লাগে", [
        "সরকারি কর্মচারী: পুরো গ্র্যাচুইটি করমুক্ত।",
        "গ্র্যাচুইটি আইনের আওতায় থাকা বেসরকারি নিয়োগকর্তা: এই তিনটির মধ্যে সবচেয়ে কমটা করমুক্ত: ₹20 লাখ (পুরো কর্মজীবনে), 15 ÷ 26 × শেষ মাসের মূল বেতন আর DA × বছর, আর আপনি যা পেয়েছেন।",
        "আওতার বাইরের বেসরকারি নিয়োগকর্তা: ₹20 লাখ, শেষ 10 মাসের গড় মূল বেতন আর DA-র অর্ধেক × পূর্ণ বছর, আর যা পেয়েছেন, এগুলির মধ্যে সবচেয়ে কম।",
        "করমুক্ত অংশ আয়কর আইন, 2025-এর ধারা 19 (পুরনো ধারা 10(10)) অনুযায়ী দুই ব্যবস্থাতেই বেতন থেকে বাদ যায়। বাকিটা আপনার স্ল্যাব হারে বেতনের মতো করযোগ্য। "
        "চাকরিতে থাকাকালীন পাওয়া গ্র্যাচুইটি পুরোটাই করযোগ্য।"])])

W = {}

E = {
    # gratuity-calculator: the form (tools/leaving.py, with its taxbox() fields)
    "Your job": "আপনার চাকরি",
    "Who is your employer": "আপনার নিয়োগকর্তা কে",
    "Shops, factories, mines, plantations, ports, railways and most establishments with 10 or more staff are covered. If unsure, choose the first.":
        "দোকান, কারখানা, খনি, বাগান, বন্দর, রেল আর 10 বা তার বেশি কর্মী থাকা বেশিরভাগ প্রতিষ্ঠান এর আওতায়। নিশ্চিত না হলে প্রথম বিকল্পটি বেছে নিন।",
    "A private employer covered by the gratuity law": "গ্র্যাচুইটি আইনের আওতায় থাকা বেসরকারি নিয়োগকর্তা",
    "A private employer not covered by it": "এই আইনের আওতার বাইরের বেসরকারি নিয়োগকর্তা",
    "Government (central, state or local body)": "সরকারি (কেন্দ্র, রাজ্য বা স্থানীয় সংস্থা)",
    "How your service ends": "আপনার চাকরি কীভাবে শেষ হচ্ছে",
    "If you are still working, only the gratuity paid is needed, under What you actually received.":
        "আপনি যদি এখনও চাকরিতে থাকেন, তবে শুধু পাওয়া গ্র্যাচুইটি লিখতে হবে, “আপনি আসলে কত পেয়েছেন”-এর নীচে।",
    "Resignation, retirement or termination": "ইস্তফা, অবসর বা চাকরি থেকে ছাঁটাই",
    "A fixed-term contract ends": "নির্দিষ্ট মেয়াদের (fixed-term) চুক্তি শেষ হওয়া",
    "Death or disablement": "মৃত্যু বা অক্ষমতা",
    "Still working (paid during the job)": "এখনও চাকরিতে (চাকরিতে থাকাকালীন পাওয়া)",
    "Date you joined": "চাকরিতে যোগ দেওয়ার তারিখ",
    "Your last working day": "আপনার শেষ কাজের দিন",
    "The gratuity runs to the end of this day": "গ্র্যাচুইটি এই দিনের শেষ পর্যন্ত গোনা হয়",
    "Your pay each month": "আপনার মাসিক বেতন",
    "Per month, in the last month you were paid": "মাসিক, যে শেষ মাসের বেতন পেয়েছেন",
    "Dearness allowance": "মহার্ঘ ভাতা (DA)",
    "Per month, if your pay has it": "মাসিক, যদি আপনার বেতনে থাকে",
    "Total monthly pay, all allowances included": "মাসের মোট বেতন, সব ভাতা মিলিয়ে",
    "Basic, DA, HRA, special allowance, employer PF and the rest, before any deductions. Used for the 50% rule below.":
        "মূল বেতন, DA, HRA, বিশেষ ভাতা, নিয়োগকর্তার PF আর বাকি সব, কোনো কাটার আগে। নীচের 50% নিয়মের জন্য।",
    "Apply the 50% rule of the labour codes": "শ্রম বিধির (labour codes) 50% নিয়ম প্রয়োগ করুন",
    "Under the codes, basic and DA must make up at least half of your total pay when working out gratuity. Untick to use basic and DA alone.":
        "বিধি অনুযায়ী গ্র্যাচুইটি হিসাবের সময় মূল বেতন আর DA আপনার মোট বেতনের অন্তত অর্ধেক হতে হবে। শুধু মূল বেতন আর DA নিতে টিক তুলে দিন।",
    "Average monthly basic and DA of the last 10 months": "শেষ 10 মাসের গড় মাসিক মূল বেতন আর DA",
    "Only for employers not covered by the law. Leave blank to use this month’s basic and DA.":
        "শুধু আইনের আওতার বাইরের নিয়োগকর্তাদের জন্য। এই মাসের মূল বেতন আর DA নিতে খালি রাখুন।",
    "What you actually received, and earlier gratuity": "আপনি আসলে কত পেয়েছেন, আর আগের গ্র্যাচুইটি",
    "Gratuity your employer paid or offered": "নিয়োগকর্তার দেওয়া বা প্রস্তাবিত গ্র্যাচুইটি",
    "Leave blank to use the amount worked out here. Government staff must enter it.":
        "এখানে হিসাব করা অঙ্ক নিতে খালি রাখুন। সরকারি কর্মচারীরা এটা অবশ্যই লিখবেন।",
    "Gratuity already treated as tax-free earlier in your career": "কর্মজীবনে আগে করমুক্ত ধরা হয়েছে এমন গ্র্যাচুইটি",
    "From earlier employers. The ₹20 lakh limit is for your whole career.": "আগের নিয়োগকর্তাদের থেকে। ₹20 লাখের সীমা পুরো কর্মজীবনের জন্য।",
    "Your tax this year": "এ বছর আপনার কর",
    "Your other salary this year": "এ বছর আপনার বাকি বেতন",
    "Gross salary from all employers this tax year, before the standard deduction, not counting the gratuity. Include pay for the months you already worked.":
        "এই কর বছরে সব নিয়োগকর্তার থেকে মোট বেতন, স্ট্যান্ডার্ড ডিডাকশনের আগে, গ্র্যাচুইটি বাদে। যে মাসগুলোতে কাজ করে ফেলেছেন তার বেতনও যোগ করুন।",
    "Over 60 or 80 changes the old regime only": "60 বা 80-র বেশি বয়স শুধু পুরনো ব্যবস্থার কর বদলায়",
    "Other income and deductions": "অন্য আয় আর ছাড়",
    "Interest, rent after 30%, and so on": "সুদ, 30% বাদ দেওয়ার পরে ভাড়া, ইত্যাদি",
    "Deductions in the old regime": "পুরনো ব্যবস্থায় ছাড়",
    "80C, 80D and the rest; ignored in the new regime": "80C, 80D আর বাকিগুলি; নতুন ব্যবস্থায় এগুলি ধরা হয় না",
    "80C, 80D and the rest (now sections 123 to 154); ignored in the new regime": "80C, 80D আর বাকিগুলি (এখন ধারা 123 থেকে 154); নতুন ব্যবস্থায় এগুলি ধরা হয় না",  # R62 section numbers: add-only
    "Work out your full and final settlement": "আপনার ফুল অ্যান্ড ফাইনাল সেটলমেন্ট (চাকরি ছাড়ার সময় শেষ হিসাব) বের করুন",
    "Leave encashment calculator": "ছুটি নগদায়ন (leave encashment) ক্যালকুলেটর",
    # gratuity-calculator: what static/t/leave-gratuity.js writes
    "Enter your joining date and last day to see your gratuity.": "গ্র্যাচুইটি দেখতে চাকরিতে যোগ দেওয়ার তারিখ আর শেষ দিন লিখুন।",
    "Enter the date you joined and your last working day.": "চাকরিতে যোগ দেওয়ার তারিখ আর শেষ কাজের দিন লিখুন।",
    "Now enter your last working day to see your gratuity.": "এবার গ্র্যাচুইটি দেখতে আপনার শেষ কাজের দিন লিখুন।",
    "Your last working day must be on or after the day you joined.": "শেষ কাজের দিন যোগ দেওয়ার দিন বা তার পরে হতে হবে।",
    "Enter your monthly basic pay.": "আপনার মাসিক মূল বেতন লিখুন।",
    "Enter the gratuity you were paid while still in the job, under What you actually received.":
        "চাকরিতে থাকাকালীন পাওয়া গ্র্যাচুইটি “আপনি আসলে কত পেয়েছেন”-এর নীচে লিখুন।",
    "Enter the gratuity you were paid. Government gratuity follows your service rules, so this page can’t work it out.":
        "আপনার পাওয়া গ্র্যাচুইটি লিখুন। সরকারি গ্র্যাচুইটি আপনার চাকরির নিয়মে ঠিক হয়, তাই এই পাতা সেটা হিসাব করতে পারে না।",
    "Gratuity paid": "প্রদত্ত গ্র্যাচুইটি", "Gratuity received": "পাওয়া গ্র্যাচুইটি",
    "Tax-free": "করমুক্ত", "Taxable": "করযোগ্য", "Extra tax this year": "এ বছরের বাড়তি কর", "You keep": "আপনার হাতে থাকে",
    "Your service": "আপনার চাকরিকাল", "Years counted": "গোনা বছর",
    "A part year over six months counts as a full year": "ছয় মাসের বেশি অসম্পূর্ণ বছর পুরো বছর ধরা হয়",
    "Completed years only": "শুধু পূর্ণ বছর",
    "Monthly wages": "মাসিক মজুরি (wages)", "Average monthly salary": "গড় মাসিক বেতন",
    "Last 10 months’ basic and DA": "শেষ 10 মাসের মূল বেতন আর DA",
    "Gratuity by the formula": "সূত্র অনুযায়ী গ্র্যাচুইটি",
    "Ceiling": "সর্বোচ্চ সীমা", "The legal ceiling is ₹20 lakh": "আইনি সর্বোচ্চ সীমা ₹20 লাখ",
    "You have not qualified yet": "আপনি এখনও যোগ্য হননি",
    "As above": "ওপরের মতো", "The amount you entered": "আপনার লেখা অঙ্ক", "As you entered it": "যেমন আপনি লিখেছেন",
    "Limit for tax-free": "করমুক্তের সীমা", "₹20 lakh over your career": "পুরো কর্মজীবনে ₹20 লাখ",
    "Tax-free formula amount": "করমুক্ত সূত্রের অঙ্ক",
    "15 ÷ 26 × basic and DA × years": "15 ÷ 26 × মূল বেতন আর DA × বছর",
    "15 ÷ 30 × average salary × completed years": "15 ÷ 30 × গড় বেতন × পূর্ণ বছর",
    "Tax-free part": "করমুক্ত অংশ",
    "The least of the limit, the formula amount and the amount paid": "সীমা, সূত্রের অঙ্ক আর পাওয়া অঙ্কের মধ্যে সবচেয়ে কম",
    "Taxable part": "করযোগ্য অংশ", "Added to your salary": "আপনার বেতনে যোগ হয়",
    "Extra tax": "বাড়তি কর",
    "Tax with the gratuity less tax without it, cess included": "গ্র্যাচুইটিসহ কর বাদ গ্র্যাচুইটি ছাড়া কর, সেস (cess) সহ",
    "Your gratuity": "আপনার গ্র্যাচুইটি", "Tax-free part plus taxable part": "করমুক্ত অংশ যোগ করযোগ্য অংশ",
    "No gratuity is due yet": "এখনও কোনো গ্র্যাচুইটি প্রাপ্য নয়",
    "Government employees pay no tax on gratuity, under both regimes.": "সরকারি কর্মচারীরা গ্র্যাচুইটিতে কোনো ব্যবস্থাতেই কর দেন না।",
    "Tax on it": "এর ওপর কর", "All of it for government staff": "সরকারি কর্মচারীদের জন্য পুরোটা",
    "None while you are still in the job": "চাকরিতে থাকাকালীন কিছুই নয়", "All of it, added to your salary": "পুরোটা, আপনার বেতনে যোগ হয়",
    "“Gratuity paid while you are still in the job is taxed.” So the whole amount is taxed as salary.":
        "“চাকরিতে থাকাকালীন পাওয়া গ্র্যাচুইটিতে কর লাগে।” তাই পুরো অঙ্কে বেতনের মতো কর লাগে।",
    "<b>Still in the job.</b> The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "<b>এখনও চাকরিতে।</b> পাঁচ বছরের চাকরির শর্ত, 15 দিনের সূত্র আর ₹20 লাখের সীমা চাকরি ছাড়ার সময় পাওয়া গ্র্যাচুইটিতে খাটে, তাই এখানে এগুলি ব্যবহার হয়নি।",
    "Still in the job.": "এখনও চাকরিতে।",
    "The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "পাঁচ বছরের চাকরির শর্ত, 15 দিনের সূত্র আর ₹20 লাখের সীমা চাকরি ছাড়ার সময় পাওয়া গ্র্যাচুইটিতে খাটে, তাই এখানে এগুলি ব্যবহার হয়নি।",
    "<b>Fixed-term contract.</b> Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "<b>নির্দিষ্ট মেয়াদের চুক্তি।</b> সামাজিক সুরক্ষা বিধিতে গ্র্যাচুইটি এক বছর পরে প্রাপ্য, আপনার চাকরিকালের অনুপাতে।",
    "Fixed-term contract.": "নির্দিষ্ট মেয়াদের চুক্তি।",
    "Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "সামাজিক সুরক্ষা বিধিতে গ্র্যাচুইটি এক বছর পরে প্রাপ্য, আপনার চাকরিকালের অনুপাতে।",
    "The 50% rule.": "50% নিয়ম।", "Ceiling.": "সর্বোচ্চ সীমা।",
    "less than a day": "এক দিনের কম",
}

P = [
    # gratuity-calculator: service as words (TB.leave.words) and the working
    (r"^" + _U + r", " + _U + r", " + _U + r"$", "$1, $2, $3"),
    (r"^" + _U + r", " + _U + r"$", "$1, $2"),
    (r"^(\d+) years?$", "$1 বছর"),
    (r"^(\d+) days?$", "$1 দিন"),
    (r"^From (\d{4}-\d{2}-\d{2}) to (\d{4}-\d{2}-\d{2}), counting the last day$", "$1 থেকে $2 পর্যন্ত, শেষ দিনসহ"),
    (r"^monthly wages × 15 ÷ 26 × (\d+) years$", "মাসিক মজুরি × 15 ÷ 26 × $1 বছর"),
    (r"^average monthly salary × 15 ÷ 30 × (\d+) completed years$", "গড় মাসিক বেতন × 15 ÷ 30 × $1 পূর্ণ বছর"),
    (r"^Basic and DA " + A + r" is under half of your total pay, so wages are 50% of " + A + r"$",
     "মূল বেতন আর DA $1 আপনার মোট বেতনের অর্ধেকের কম, তাই মজুরি $2-এর 50%"),
    (r"^You need (\d+) years of service for this kind of exit$", "এভাবে চাকরি শেষ হলে $1 বছরের চাকরি লাগে"),
    (r"^₹20 lakh over your career, less " + A + r" used earlier$", "পুরো কর্মজীবনে ₹20 লাখ, বাদ আগে ব্যবহৃত $1"),
    (r"^Your gratuity: " + _EM + A + _EM2 + r"$", "আপনার গ্র্যাচুইটি: $1$2$3"),
    (r"^All " + _EM + A + _EM2 + r" of this gratuity is taxable$", "এই গ্র্যাচুইটির পুরো $1$2$3-এ কর লাগবে"),
    (r"^Your gratuity of " + _EM + A + _EM2 + r" is fully tax-free$", "আপনার $1$2$3 গ্র্যাচুইটি পুরোটাই করমুক্ত"),
    (r"^Gratuity paid while you are still in the job gets no tax-free part\. It is added to your salary, costing about " + A + r" in tax\.$",
     "চাকরিতে থাকাকালীন পাওয়া গ্র্যাচুইটির কোনো অংশ করমুক্ত নয়। এটা আপনার বেতনে যোগ হয়, আর এর ওপর প্রায় $1 কর লাগে।"),
    (r"^" + A + r" is tax-free and " + A + r" is taxed, costing about " + A + r" in tax\. Service counted: (.+)\.$",
     "$1 করমুক্ত আর $2-এ কর লাগবে, প্রায় $3। গোনা চাকরিকাল: $4।"),
    (r"^All of it is tax-free\. Service counted: (.+)\.$", "পুরোটাই করমুক্ত। গোনা চাকরিকাল: $1।"),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A
     + r"\. You are close; ask HR whether they count your service as five years\.$",
     "আপনার চাকরিকাল $1, আর এভাবে চাকরি শেষ হলে $2 বছর লাগে। শেষ দিন পর্যন্ত সূত্রে $3 হত। আপনি কাছাকাছি; HR-কে জিজ্ঞেস করুন তাঁরা আপনার চাকরিকাল পাঁচ বছর ধরেন কি না।"),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A + r"\.$",
     "আপনার চাকরিকাল $1, আর এভাবে চাকরি শেষ হলে $2 বছর লাগে। শেষ দিন পর্যন্ত সূত্রে $3 হত।"),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without the taxable part, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "কর হল করযোগ্য অংশসহ আর ছাড়া আপনার $1-এর করের পার্থক্য, $2 ব্যবস্থার হারে। " + _CO),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without it, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "কর হল এটাসহ আর এটা ছাড়া আপনার $1-এর করের পার্থক্য, $2 ব্যবস্থার হারে। " + _CO),
    (r"^<b>The 50% rule\.</b> Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "<b>50% নিয়ম।</b> আপনার মূল বেতন আর DA মোট বেতনের অর্ধেকের কম, তাই শ্রম বিধি আপনার মজুরি বাড়িয়ে $1 করে দেয়। "
     "করমুক্ত অংশ তবুও শুধু মূল বেতন আর DA ($2) থেকে গোনা হয়, তাই গ্র্যাচুইটির $3 করযোগ্য।"),
    (r"^Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "আপনার মূল বেতন আর DA মোট বেতনের অর্ধেকের কম, তাই শ্রম বিধি আপনার মজুরি বাড়িয়ে $1 করে দেয়। "
     "করমুক্ত অংশ তবুও শুধু মূল বেতন আর DA ($2) থেকে গোনা হয়, তাই গ্র্যাচুইটির $3 করযোগ্য।"),
    (r"^<b>Ceiling\.</b> The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "<b>সর্বোচ্চ সীমা।</b> সূত্রে $1 হয়, কিন্তু আইনে গ্র্যাচুইটি ₹20 লাখে সীমিত। নিয়োগকর্তা এর বেশি যা দেন তা তাঁর ইচ্ছা, আর তার ওপর কর লাগে।"),
    (r"^The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "সূত্রে $1 হয়, কিন্তু আইনে গ্র্যাচুইটি ₹20 লাখে সীমিত। নিয়োগকর্তা এর বেশি যা দেন তা তাঁর ইচ্ছা, আর তার ওপর কর লাগে।"),
    (r"^My gratuity works out at " + A + r", of which " + A + r" is tax-free\.$", "আমার গ্র্যাচুইটি $1, যার মধ্যে $2 করমুক্ত।"),
    (r"^My gratuity paid while still in the job is " + A + r", all of it taxable\.$", "চাকরিতে থাকাকালীন পাওয়া আমার গ্র্যাচুইটি $1, পুরোটাই করযোগ্য।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "<b>Less than one year is not settled.</b> Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "<b>এক বছরের কম হলে বিষয়টা স্থির নয়।</b> নির্দিষ্ট মেয়াদ শেষ হলে ধারা 53 পাঁচ বছরের শর্ত তুলে দেয় আর এক বছরের কোনো ন্যূনতম সীমা বলে না। কিন্তু সরকারি প্রেস নোট বলে গ্র্যাচুইটি “এক বছরের একটানা চাকরির পরে” শুরু হয়। নিয়োগকর্তা না দিতে পারেন; কারণটা লিখিতভাবে চান।",
    "This is for a written contract that ran to its end date. If you resigned early, the five-year wait may still apply.":
        "এটা সেই লিখিত চুক্তির জন্য যা শেষ তারিখ পর্যন্ত চলেছে। আপনি আগে ইস্তফা দিয়ে থাকলে পাঁচ বছরের শর্ত তবু লাগতে পারে।",
    "The Code does not spell out how to count part of a year, so treat this as an estimate. The tax shown on this page is on the main result, not on this figure.":
        "অসম্পূর্ণ বছর কীভাবে গুনতে হবে বিধি তা স্পষ্ট বলে না, তাই এটাকে আন্দাজ ধরুন। এই পাতায় দেখানো কর মূল ফলাফলের ওপর, এই অঙ্কের ওপর নয়।",
    "Contract ended, death, still working, government job":
        "চুক্তি শেষ, মৃত্যু, এখনও চাকরিতে, সরকারি চাকরি",
    "DA and total pay. Can raise your gratuity":
        "DA আর মোট বেতন। এতে গ্র্যাচুইটি বাড়তে পারে",
    "Salary, regime and age":
        "বেতন, ব্যবস্থা আর বয়স",
    "Less than one year is not settled. Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "এক বছরের কম হলে বিষয়টা স্থির নয়। নির্দিষ্ট মেয়াদ শেষ হলে ধারা 53 পাঁচ বছরের শর্ত তুলে দেয় আর এক বছরের কোনো ন্যূনতম সীমা বলে না। কিন্তু সরকারি প্রেস নোট বলে গ্র্যাচুইটি “এক বছরের একটানা চাকরির পরে” শুরু হয়। নিয়োগকর্তা না দিতে পারেন; কারণটা লিখিতভাবে চান।",
})
P += [
    (r"^By exact time served: about (−?₹[\d,.]+)$",
     "চাকরির ঠিক সময় ধরে: প্রায় $1"),
    (r"^The Code on Social Security, 2020 says gratuity for a fixed-term contract is paid “on pro rata basis”: in step with the time you worked\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "সামাজিক সুরক্ষা বিধি, 2020 বলে নির্দিষ্ট মেয়াদের চুক্তির গ্র্যাচুইটি “আনুপাতিক ভিত্তিতে” দেওয়া হয়: আপনি যত সময় কাজ করেছেন সেই অনুপাতে। ঠিক $1 ধরলে: $2 × 15 ÷ 26 × $3 বছর = $4$5।"),
    (r"^If the employee died, the Code on Social Security, 2020 says gratuity is paid “on pro rata basis”: in step with the time worked\. For disablement it does not say this\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "কর্মীর মৃত্যু হলে, সামাজিক সুরক্ষা বিধি, 2020 বলে গ্র্যাচুইটি “আনুপাতিক ভিত্তিতে” দেওয়া হয়: যত সময় কাজ করেছেন সেই অনুপাতে। অক্ষমতার ক্ষেত্রে এ কথা বলা নেই। ঠিক $1 ধরলে: $2 × 15 ÷ 26 × $3 বছর = $4$5।"),
    (r"^, held to the (−?₹[\d,.]+) ceiling$",
     ", যা $1-এর সর্বোচ্চ সীমায় আটকানো"),
    (r"^The main result on this page shows (−?₹[\d,.]+), because it counts whole years only\.$",
     "এই পাতার মূল ফলাফল $1 দেখায়, কারণ সেটা শুধু পুরো বছর গোনে।"),
]
