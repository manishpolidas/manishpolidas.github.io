"""Bengali page bn/tds-rest-of-year-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/tds-rest.js. E opens with the share-link banner (tools.js, shared by every page), first added with this page."""
import config as C

from tools.i18n.bn.ui import SHORT
from tools.i18n.rx import A, MON as _MON, N_MONTHS as _N, SPAN as _SPAN, LNK as _LNK

Y = C.TAX_YEAR
_TYP = "সাধারণত এমনই হয়; আপনার নিয়োগকর্তার পেরোল আলাদা হতে পারে।"

PAGE = dict(
    name="বছরের বাকি অংশের TDS",
    title=f"বছরের বাকি অংশের TDS: জানুয়ারি থেকে মার্চের বেতনের স্লিপ, বাংলায় | {C.SITE_NAME}",
    desc="বছরের কর আর এখন পর্যন্ত কাটা TDS লিখুন: মার্চ পর্যন্ত বাকি মাসগুলিতে প্রতি মাসে বেতন থেকে কত TDS কাটা হবে, আর আপনি কি আগেই বেশি দিয়ে ফেলেছেন।",
    blurb="মার্চ পর্যন্ত বাকি মাসগুলিতে আপনার বেতনের স্লিপ থেকে প্রতি মাসে কত TDS কাটা হবে।",
    h1="বছরের বাকি অংশের TDS",
    lede="বছরের আপনার কর আর নিয়োগকর্তার এখন পর্যন্ত কাটা TDS লিখুন। দেখুন বেতন থেকে আর কত কর কাটা বাকি, মার্চ পর্যন্ত প্রতি মাসে "
         "তা কত হয়, আর আপনি কি আগেই দরকারের চেয়ে বেশি দিয়ে ফেলেছেন।",
    small=f"একজন নিয়োগকর্তার থেকে বেতন পাওয়া বাসিন্দার জন্য, কর বছর {Y}। বাকি কর বাকি মাসগুলিতে সমান ভাগ করা হয়েছে, নিকটতম টাকা পর্যন্ত, "
          "আর বেঁচে যাওয়া এক-দু টাকা শেষ মাসে যায়। সাধারণত এমনই হয়; আপনার নিয়োগকর্তার পেরোল আলাদা হতে পারে, "
          "যেমন বোনাস, দেরিতে দেওয়া ঘোষণা বা না মানা প্রমাণের পরে। " + SHORT,
    secs=[("এটি কীভাবে কাজ করে", [
        "নিয়োগকর্তা বেতন দেওয়ার সময় TDS কাটেন (আয়কর আইন, 2025-এর ধারা 392(1)), বছরের আন্দাজি আয়, ছাড় আর ব্যবস্থার ভিত্তিতে।",
        "প্রতি মাসে পেরোল পুরো বছরের কর বের করে, এখন পর্যন্ত কাটা TDS বাদ দেয় আর বাকিটা বাকি মাস দিয়ে ভাগ করে। এই পাতা আপনার অঙ্ক দিয়ে ঠিক এটাই করে।",
        "এই মাসও গোনা হয়: জানুয়ারিতে 3 মাস বাকি থাকে (জানুয়ারি, ফেব্রুয়ারি, মার্চ), ফেব্রুয়ারিতে 2 আর মার্চে 1। এপ্রিল থেকে ডিসেম্বর পর্যন্ত, "
        "মার্চ পর্যন্ত মাস, এই মাস মিলিয়ে: এপ্রিলে 12, ডিসেম্বরে 4। তারিখ ভারতের ধরা হয়।",
        "এখন পর্যন্ত TDS বছরের করের চেয়ে বেশি হলে পেরোল সাধারণত আর কিছু কাটে না। বেশি কাটা টাকা রিটার্ন জমার পরে রিফান্ড হিসেবে ফেরত আসে।",
        "কোনো মাস বাকি না থাকলে বাকি কর এ বছরের বেতন থেকে কাটা যায় না: রিটার্ন জমার আগে সেটা নিজে দিন।"])])

W = {}

E = {
    # shared: the banner when a page opens from a share link (tools.js)
    "These figures came from a link, so they are not saved and your own saved figures are untouched.":
        "এই অঙ্কগুলি একটা লিংক থেকে এসেছে, তাই সেভ করা হয়নি আর আপনার নিজের সেভ করা অঙ্ক যেমন ছিল তেমনই আছে।",
    "Keep these": "এগুলি রাখুন",
    "March": "মার্চ", "Information, not advice.": "এটি তথ্য, পরামর্শ নয়।",
    # tds-rest-of-year-calculator (static/t/tds-rest.js)
    "Your tax and TDS": "আপনার কর আর TDS",
    "Tax for the year, estimated": "বছরের কর, আন্দাজ",
    "TDS deducted so far": "এখন পর্যন্ত কাটা TDS",
    "Add up the TDS on your payslips from April, or read it from your last payslip":
        "এপ্রিল থেকে আপনার বেতনের স্লিপের (payslips) TDS যোগ করুন, বা আপনার শেষ বেতনের স্লিপ থেকে দেখুন",
    "Months left, this month included": "বাকি মাস, এই মাস মিলিয়ে",
    "Blank counts from today’s date in India: January 3, February 2, March 1; April to December, the months to March with this one included":
        "খালি রাখলে ভারতের আজকের তারিখ থেকে গোনা হয়: জানুয়ারিতে 3, ফেব্রুয়ারিতে 2, মার্চে 1; এপ্রিল থেকে ডিসেম্বর পর্যন্ত, মার্চ পর্যন্ত মাস, এই মাস মিলিয়ে",
    "Your TDS to March": "মার্চ পর্যন্ত আপনার TDS",
    "Enter your tax for the year to see the months left.": "বাকি মাসের হিসাব দেখতে বছরের আপনার কর লিখুন।",
    "Check your figures": "আপনার অঙ্ক যাচাই করুন",
    "The tax for the year and the TDS so far can’t be below zero.": "বছরের কর আর এখন পর্যন্ত TDS শূন্যের কম হতে পারে না।",
    "Check the months left": "বাকি মাস যাচাই করুন",
    "Months left is a whole number from 0 to 12. Leave it blank to count from today’s date in India.":
        "বাকি মাস 0 থেকে 12-র মধ্যে পূর্ণ সংখ্যা হতে হবে। ভারতের আজকের তারিখ থেকে গুনতে এটা খালি রাখুন।",
    "No months are left in this tax year": "এই কর বছরে কোনো মাস বাকি নেই",
    "The TDS so far matches the tax for the year.": "এখন পর্যন্ত TDS বছরের করের ঠিক সমান।",
    "No more TDS is needed": "আর TDS-এর দরকার নেই", "Nothing to deduct": "কাটার কিছু নেই",
    "Your employer may still deduct if its own figure for the year is higher. If you think it is too high, ask payroll for its working.":
        "নিয়োগকর্তার হিসাবে বছরের কর বেশি হলে তিনি তবুও TDS কাটতে পারেন। আপনার এটা বেশি মনে হলে পেরোলের কাছে হিসাব চান।",
    "Tax for the year": "বছরের কর", "Paid over the tax for the year": "বছরের করের চেয়ে বেশি দেওয়া",
    "Tax left": "বাকি কর", "Months left": "বাকি মাস", "TDS each month from now": "এখন থেকে প্রতি মাসে TDS",
    "In March, with the rupees left over": "মার্চে, বেঁচে যাওয়া টাকাসহ", "Average a month so far": "এখন পর্যন্ত মাসিক গড়",
    "Refund when you file, on these figures": "রিটার্ন জমার পরে রিফান্ড, এই অঙ্ক অনুযায়ী",
    "As you entered": "যেমন আপনি লিখেছেন", "Less TDS so far": "বাদ: এখন পর্যন্ত TDS", "Paid over": "বেশি দেওয়া",
    "TDS so far minus the tax for the year": "এখন পর্যন্ত TDS বাদ বছরের কর",
    "Tax for the year minus TDS so far": "বছরের কর বাদ এখন পর্যন্ত TDS",
    "Each month": "প্রতি মাসে", "Average so far": "এখন পর্যন্ত গড়", "Each month from now": "এখন থেকে প্রতি মাসে",
    "Information, not advice. The even spread is the usual payroll method; your employer works the final TDS from its own records, the proofs it accepted and any bonus.":
        "এটি তথ্য, পরামর্শ নয়। সমান ভাগ করা পেরোলের সাধারণ নিয়ম; আপনার নিয়োগকর্তা শেষ TDS নিজের রেকর্ড, মেনে নেওয়া প্রমাণ আর কোনো বোনাসের ভিত্তিতে বের করেন।",
    "Months left, this month included: January 3, February 2, March 1; April to December, the months to March. Rounded to the nearest rupee; the last month takes what is left over.":
        "বাকি মাস, এই মাস মিলিয়ে: জানুয়ারিতে 3, ফেব্রুয়ারিতে 2, মার্চে 1; এপ্রিল থেকে ডিসেম্বর পর্যন্ত, মার্চ পর্যন্ত মাস। নিকটতম টাকায় রাউন্ড করা; যা বাঁচে তা শেষ মাসে যায়।",
    "I worked out my TDS for the rest of the year.": "আমি বছরের বাকি অংশের আমার TDS বের করেছি।",
    "Cut the tax before 31 March": "31 মার্চের আগে কর কমান",
    "Check your declaration and proofs": "আপনার ঘোষণা আর প্রমাণ যাচাই করুন",
}

P = [
    # tds-rest-of-year-calculator
    (r"^(\d+) (months?)$", "$1 $2"),
    (r"^(" + _MON + r") to March$", "$1 থেকে মার্চ"),
    (r"^Your whole tax for tax year (\d{4}-\d{2}), cess included$", "কর বছর $1-এর আপনার পুরো কর, সেস (cess) সহ"),
    (r"^Don’t know your tax for the year\? Work it out on the " + _LNK + r"income tax calculator(</a>) and come back\.$",
     "বছরের নিজের কর জানা নেই? সেটা $1আয়কর ক্যালকুলেটরে$2 বের করুন আর তারপর এখানে ফিরে আসুন।"),
    (r"^" + A + r" of tax is still due\. It can no longer come out of this year’s salary: pay it yourself before you file your return\.$",
     "$1 কর এখনও বাকি। এটা আর এ বছরের বেতন থেকে কাটা যাবে না: রিটার্ন জমার আগে এটা নিজে দিন।"),
    (r"^You have paid " + A + r" more than the tax for the year\. It comes back as a refund when you file your return\.$",
     "আপনি বছরের করের চেয়ে $1 বেশি দিয়েছেন। এটা রিটার্ন জমার পরে রিফান্ড হিসেবে ফেরত আসে।"),
    (r"^No more TDS: you are <em>" + A + r"</em> over$", "আর TDS নয়: আপনি <em>$1</em> বেশি দিয়ে ফেলেছেন"),
    (r"^TDS so far is more than the tax for the year, so payroll typically deducts nothing more from " + _SPAN + r"\. The " + A
     + r" extra comes back as a refund when you file your return\. Typical; your employer’s payroll may differ\.$",
     "এখন পর্যন্ত TDS বছরের করের চেয়ে বেশি, তাই পেরোল সাধারণত $1 পর্যন্ত আর কিছু কাটে না। বেশি কাটা $2 রিটার্ন জমার পরে রিফান্ড হিসেবে ফেরত আসে। " + _TYP),
    (r"^The TDS so far already covers the tax for the year, so payroll typically deducts nothing from " + _SPAN + r"\. Typical; your employer’s payroll may differ\.$",
     "এখন পর্যন্ত TDS বছরের করকে আগেই পুরো করে দেয়, তাই পেরোল সাধারণত $1 পর্যন্ত কিছু কাটে না।" + _TYP),
    (r"^With no tax for the year, there is no TDS to deduct from " + _SPAN + r"\.$", "বছরের কোনো কর নেই, তাই $1 পর্যন্ত কাটার মতো কোনো TDS নেই।"),
    (r"^About <em>" + A + r"</em> a month in TDS, " + _SPAN + r"$", "$2 পর্যন্ত প্রতি মাসে প্রায় <em>$1</em> TDS"),
    (r"^About <em>" + A + r"</em> a month in TDS in March$", "মার্চে প্রায় <em>$1</em> TDS"),
    (r"^Tax left " + A + r" spread evenly over " + _N + r", with " + A + r" in March\. Typical; your employer’s payroll may differ\.$",
     "বাকি কর $1, $2-এ সমান ভাগ, মার্চে $3। " + _TYP),
    (r"^Tax left " + A + r" spread evenly over " + _N + r"\. Typical; your employer’s payroll may differ\.$", "বাকি কর $1, $2-এ সমান ভাগ। " + _TYP),
    (r"^<b>More than before:</b> " + A + r" a month above your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>আগের চেয়ে বেশি:</b> এখন পর্যন্ত আপনার মাসিক গড় $2-এর চেয়ে প্রতি মাসে $1 বেশি ($4-এ $3)।"),
    (r"^<b>Less than before:</b> " + A + r" a month below your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>আগের চেয়ে কম:</b> এখন পর্যন্ত আপনার মাসিক গড় $2-এর চেয়ে প্রতি মাসে $1 কম ($4-এ $3)।"),
    (r"^The same as your average so far of " + A + r" a month\.$", "এখন পর্যন্ত আপনার মাসিক গড় $1-এর সমান।"),
    (r"^" + _N + r" as you entered$", "$1, যেমন আপনি লিখেছেন"),
    (r"^" + _N + r" from today’s date in India \((\d{4}-\d{2}-\d{2})\)$", "ভারতের আজকের তারিখ ($2) থেকে $1"),
    (r"^" + A + r" ÷ (\d+), rounded to the nearest rupee$", "$1 ÷ $2, নিকটতম টাকায় রাউন্ড করা"),
    (r"^" + A + r" ÷ " + _N + r"$", "$1 ÷ $2"),
    (r"^My TDS for " + _SPAN + r": about " + A + r" a month\.$", "$1 পর্যন্ত আমার TDS: প্রতি মাসে প্রায় $2।"),
]
