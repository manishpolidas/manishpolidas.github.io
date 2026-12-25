"""Assamese page as/tds-rest-of-year-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/tds-rest.js. E opens with the share-link banner (tools.js, shared by every page), first added with this page."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, MON as _MON, N_MONTHS as _N, SPAN as _SPAN, LNK as _LNK

Y = C.TAX_YEAR
_TYP = "সাধাৰণতে এনেকুৱাই হয়; আপোনাৰ নিয়োগকৰ্তাৰ পেৰ’ল বেলেগ হ’ব পাৰে।"

PAGE = dict(
    name="বছৰৰ বাকী সময়ৰ TDS",
    title=f"বছৰৰ বাকী সময়ৰ TDS: জানুৱাৰীৰ পৰা মাৰ্চৰ দৰমহাৰ স্লিপ, অসমীয়াত | {C.SITE_NAME}",
    desc="বছৰটোৰ কৰ আৰু এতিয়ালৈকে কটা TDS দিয়ক: মাৰ্চলৈ বাকী থকা মাহবোৰত প্ৰতি মাহে দৰমহাৰ পৰা কিমান TDS কটা হ’ব, আৰু আপুনি ইতিমধ্যে বেছি দিছে নেকি।",
    blurb="মাৰ্চলৈ বাকী থকা মাহবোৰত আপোনাৰ দৰমহাৰ স্লিপৰ পৰা প্ৰতি মাহে কিমান TDS কটা হ’ব।",
    h1="বছৰৰ বাকী সময়ৰ TDS",
    lede="বছৰটোৰ আপোনাৰ কৰ আৰু নিয়োগকৰ্তাই এতিয়ালৈকে কটা TDS দিয়ক। চাওক দৰমহাৰ পৰা আৰু কিমান কৰ কটা বাকী, মাৰ্চলৈ প্ৰতি মাহে সেয়া কিমান হয়, আৰু আপুনি ইতিমধ্যে প্ৰয়োজনতকৈ বেছি দিছে নেকি।",
    small=f"এজন নিয়োগকৰ্তাৰ পৰা দৰমহা পোৱা নিবাসীৰ বাবে, কৰ বৰ্ষ {Y}। বাকী কৰ বাকী মাহবোৰত সমানকৈ ভাগ কৰা হৈছে, ওচৰৰ টকালৈকে, আৰু বাকী থকা এক-দুটকা শেষ মাহত যায়। সাধাৰণতে এনেকুৱাই হয়; আপোনাৰ নিয়োগকৰ্তাৰ পেৰ’ল বেলেগ হ’ব পাৰে, যেনে বোনাচ, পলমকৈ দিয়া ঘোষণা বা গ্ৰহণ নকৰা প্ৰমাণৰ পিছত। " + SHORT,
    secs=[("ই কেনেকৈ কাম কৰে", [
        "নিয়োগকৰ্তাই দৰমহা দিওঁতে TDS কাটে (আয়কৰ আইন, 2025 ৰ ধাৰা 392(1)), বছৰটোৰ আনুমানিক আয়, কৰ্তন আৰু ব্যৱস্থাৰ ভিত্তিত।",
        "প্ৰতি মাহে পেৰ’লে গোটেই বছৰৰ কৰ উলিয়ায়, এতিয়ালৈকে কটা TDS বাদ দিয়ে আৰু বাকীখিনি বাকী থকা মাহেৰে ভাগ কৰে। এই পৃষ্ঠাই আপোনাৰ সংখ্যাৰে এইটোৱেই কৰে।",
        "এই মাহটোও গণনা হয়: জানুৱাৰীত 3 মাহ বাকী থাকে (জানুৱাৰী, ফেব্ৰুৱাৰী, মাৰ্চ), ফেব্ৰুৱাৰীত 2 আৰু মাৰ্চত 1। এপ্ৰিলৰ পৰা ডিচেম্বৰলৈ, মাৰ্চলৈকে মাহবোৰ, এই মাহটোসহ: এপ্ৰিলত 12, ডিচেম্বৰত 4। তাৰিখ ভাৰতৰ বুলি ধৰা হয়।",
        "এতিয়ালৈকে TDS বছৰটোৰ কৰতকৈ বেছি হ’লে পেৰ’লে সাধাৰণতে আৰু একো নাকাটে। বেছিকৈ কটা ধন ৰিটাৰ্ণ দাখিল কৰিলে ৰিফাণ্ড হিচাপে ঘূৰি আহে।",
        "কোনো মাহ বাকী নাথাকিলে বাকী কৰ এই বছৰৰ দৰমহাৰ পৰা কাটিব নোৱাৰি: ৰিটাৰ্ণ দাখিলৰ আগতে নিজে দিয়ক।"])])

W = {}

E = {
    # shared: the banner when a page opens from a share link (tools.js)
    "These figures came from a link, so they are not saved and your own saved figures are untouched.":
        "এই সংখ্যাবোৰ এটা লিংকৰ পৰা আহিছে, সেয়েহে ছেভ কৰা হোৱা নাই আৰু আপোনাৰ নিজৰ ছেভ কৰা সংখ্যা যেনে আছিল তেনেকৈয়ে আছে।",
    "Keep these": "এইবোৰ ৰাখক",
    "March": "মাৰ্চ", "Information, not advice.": "এয়া তথ্য, পৰামৰ্শ নহয়।",
    # tds-rest-of-year-calculator (static/t/tds-rest.js)
    "Your tax and TDS": "আপোনাৰ কৰ আৰু TDS",
    "Tax for the year, estimated": "বছৰটোৰ কৰ, আনুমানিক",
    "TDS deducted so far": "এতিয়ালৈকে কটা TDS",
    "Add up the TDS on your payslips from April, or read it from your last payslip":
        "এপ্ৰিলৰ পৰা আপোনাৰ দৰমহাৰ স্লিপ (payslips) ৰ TDS যোগ কৰক, বা আপোনাৰ শেষৰ দৰমহাৰ স্লিপৰ পৰা পঢ়ক",
    "Months left, this month included": "বাকী থকা মাহ, এই মাহটোসহ",
    "Blank counts from today’s date in India: January 3, February 2, March 1; April to December, the months to March with this one included":
        "খালী থাকিলে ভাৰতৰ আজিৰ তাৰিখৰ পৰা গণনা হয়: জানুৱাৰীত 3, ফেব্ৰুৱাৰীত 2, মাৰ্চত 1; এপ্ৰিলৰ পৰা ডিচেম্বৰলৈ, মাৰ্চলৈকে মাহবোৰ, এই মাহটোসহ",
    "Your TDS to March": "মাৰ্চলৈকে আপোনাৰ TDS",
    "Enter your tax for the year to see the months left.": "বাকী মাহবোৰৰ হিচাপ চাবলৈ বছৰটোৰ আপোনাৰ কৰ দিয়ক।",
    "Check your figures": "আপোনাৰ সংখ্যাবোৰ পৰীক্ষা কৰক",
    "The tax for the year and the TDS so far can’t be below zero.": "বছৰটোৰ কৰ আৰু এতিয়ালৈকে TDS শূন্যতকৈ কম হ’ব নোৱাৰে।",
    "Check the months left": "বাকী থকা মাহ পৰীক্ষা কৰক",
    "Months left is a whole number from 0 to 12. Leave it blank to count from today’s date in India.":
        "বাকী থকা মাহ 0 ৰ পৰা 12 লৈকে এটা গোটা সংখ্যা হ’ব লাগে। ভাৰতৰ আজিৰ তাৰিখৰ পৰা গণনা কৰিবলৈ ইয়াক খালী ৰাখক।",
    "No months are left in this tax year": "এই কৰ বৰ্ষত কোনো মাহ বাকী নাই",
    "The TDS so far matches the tax for the year.": "এতিয়ালৈকে TDS বছৰটোৰ কৰৰ ঠিক সমান।",
    "No more TDS is needed": "আৰু TDS ৰ প্ৰয়োজন নাই", "Nothing to deduct": "কাটিবলৈ একো নাই",
    "Your employer may still deduct if its own figure for the year is higher. If you think it is too high, ask payroll for its working.":
        "নিয়োগকৰ্তাৰ নিজৰ হিচাপত বছৰটোৰ কৰ বেছি হ’লে তেওঁ তথাপি TDS কাটিব পাৰে। আপোনাৰ বেছি যেন লাগিলে পেৰ’লৰ পৰা তেওঁলোকৰ হিচাপ বিচাৰক।",
    "Tax for the year": "বছৰটোৰ কৰ", "Paid over the tax for the year": "বছৰটোৰ কৰতকৈ বেছি দিয়া",
    "Tax left": "বাকী কৰ", "Months left": "বাকী থকা মাহ", "TDS each month from now": "এতিয়াৰ পৰা প্ৰতি মাহে TDS",
    "In March, with the rupees left over": "মাৰ্চত, বাকী থকা টকাসহ", "Average a month so far": "এতিয়ালৈকে মাহৰ গড়",
    "Refund when you file, on these figures": "ৰিটাৰ্ণ দাখিল কৰিলে ৰিফাণ্ড, এই সংখ্যাবোৰত",
    "As you entered": "আপুনি দিয়াৰ দৰে", "Less TDS so far": "বাদ: এতিয়ালৈকে TDS", "Paid over": "বেছি দিয়া",
    "TDS so far minus the tax for the year": "এতিয়ালৈকে TDS ৰ পৰা বছৰটোৰ কৰ বাদ",
    "Tax for the year minus TDS so far": "বছৰটোৰ কৰৰ পৰা এতিয়ালৈকে TDS বাদ",
    "Each month": "প্ৰতি মাহে", "Average so far": "এতিয়ালৈকে গড়", "Each month from now": "এতিয়াৰ পৰা প্ৰতি মাহে",
    "Information, not advice. The even spread is the usual payroll method; your employer works the final TDS from its own records, the proofs it accepted and any bonus.":
        "এয়া তথ্য, পৰামৰ্শ নহয়। সমানকৈ ভাগ কৰাটো পেৰ’লৰ সাধাৰণ পদ্ধতি; আপোনাৰ নিয়োগকৰ্তাই শেষ TDS নিজৰ ৰেকৰ্ড, গ্ৰহণ কৰা প্ৰমাণ আৰু যিকোনো বোনাচৰ ভিত্তিত উলিয়ায়।",
    "Months left, this month included: January 3, February 2, March 1; April to December, the months to March. Rounded to the nearest rupee; the last month takes what is left over.":
        "বাকী থকা মাহ, এই মাহটোসহ: জানুৱাৰীত 3, ফেব্ৰুৱাৰীত 2, মাৰ্চত 1; এপ্ৰিলৰ পৰা ডিচেম্বৰলৈ, মাৰ্চলৈকে মাহবোৰ। ওচৰৰ টকালৈ ঘূৰোৱা; যি বাকী থাকে সেয়া শেষ মাহত যায়।",
    "I worked out my TDS for the rest of the year.": "মই বছৰৰ বাকী সময়ৰ মোৰ TDS উলিয়ালোঁ।",
    "Cut the tax before 31 March": "31 মাৰ্চৰ আগতে কৰ কমাওক",
    "Check your declaration and proofs": "আপোনাৰ ঘোষণা আৰু প্ৰমাণ পৰীক্ষা কৰক",
}

P = [
    # tds-rest-of-year-calculator
    (r"^(\d+) (months?)$", "$1 $2"),
    (r"^(" + _MON + r") to March$", "$1 ৰ পৰা মাৰ্চ"),
    (r"^Your whole tax for tax year (\d{4}-\d{2}), cess included$", "কৰ বৰ্ষ $1 ৰ আপোনাৰ সম্পূৰ্ণ কৰ, উপকৰ (cess) সহ"),
    (r"^Don’t know your tax for the year\? Work it out on the " + _LNK + r"income tax calculator(</a>) and come back\.$",
     "বছৰটোৰ আপোনাৰ কৰ নাজানে? $1আয়কৰ কেলকুলেটৰ$2 ত উলিয়াওক আৰু ইয়ালৈ উভতি আহক।"),
    (r"^" + A + r" of tax is still due\. It can no longer come out of this year’s salary: pay it yourself before you file your return\.$",
     "$1 কৰ এতিয়াও বাকী। ই এতিয়া এই বছৰৰ দৰমহাৰ পৰা কাটিব নোৱাৰি: ৰিটাৰ্ণ দাখিলৰ আগতে নিজে দিয়ক।"),
    (r"^You have paid " + A + r" more than the tax for the year\. It comes back as a refund when you file your return\.$",
     "আপুনি বছৰটোৰ কৰতকৈ $1 বেছি দিছে। ৰিটাৰ্ণ দাখিল কৰিলে ই ৰিফাণ্ড হিচাপে ঘূৰি আহে।"),
    (r"^No more TDS: you are <em>" + A + r"</em> over$", "আৰু TDS নাই: আপুনি <em>$1</em> বেছি দিছে"),
    (r"^TDS so far is more than the tax for the year, so payroll typically deducts nothing more from " + _SPAN + r"\. The " + A
     + r" extra comes back as a refund when you file your return\. Typical; your employer’s payroll may differ\.$",
     "এতিয়ালৈকে TDS বছৰটোৰ কৰতকৈ বেছি, সেয়েহে পেৰ’লে সাধাৰণতে $1 লৈকে আৰু একো নাকাটে। বেছিকৈ কটা $2 ৰিটাৰ্ণ দাখিল কৰিলে ৰিফাণ্ড হিচাপে ঘূৰি আহে। " + _TYP),
    (r"^The TDS so far already covers the tax for the year, so payroll typically deducts nothing from " + _SPAN + r"\. Typical; your employer’s payroll may differ\.$",
     "এতিয়ালৈকে TDS এ বছৰটোৰ কৰ ইতিমধ্যে সম্পূৰ্ণ কৰে, সেয়েহে পেৰ’লে সাধাৰণতে $1 লৈকে একো নাকাটে। " + _TYP),
    (r"^With no tax for the year, there is no TDS to deduct from " + _SPAN + r"\.$", "বছৰটোৰ কোনো কৰ নাই, সেয়েহে $1 লৈকে কাটিবলৈ কোনো TDS নাই।"),
    (r"^About <em>" + A + r"</em> a month in TDS, " + _SPAN + r"$", "$2 লৈকে প্ৰতি মাহে প্ৰায় <em>$1</em> TDS"),
    (r"^About <em>" + A + r"</em> a month in TDS in March$", "মাৰ্চত প্ৰায় <em>$1</em> TDS"),
    (r"^Tax left " + A + r" spread evenly over " + _N + r", with " + A + r" in March\. Typical; your employer’s payroll may differ\.$",
     "বাকী কৰ $1, $2 ত সমানকৈ ভাগ কৰা, মাৰ্চত $3। " + _TYP),
    (r"^Tax left " + A + r" spread evenly over " + _N + r"\. Typical; your employer’s payroll may differ\.$", "বাকী কৰ $1, $2 ত সমানকৈ ভাগ কৰা। " + _TYP),
    (r"^<b>More than before:</b> " + A + r" a month above your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>আগতকৈ বেছি:</b> এতিয়ালৈকে আপোনাৰ মাহৰ গড় $2 তকৈ প্ৰতি মাহে $1 বেছি ($4 ত $3)।"),
    (r"^<b>Less than before:</b> " + A + r" a month below your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>আগতকৈ কম:</b> এতিয়ালৈকে আপোনাৰ মাহৰ গড় $2 তকৈ প্ৰতি মাহে $1 কম ($4 ত $3)।"),
    (r"^The same as your average so far of " + A + r" a month\.$", "এতিয়ালৈকে আপোনাৰ মাহৰ গড় $1 ৰ সমান।"),
    (r"^" + _N + r" as you entered$", "$1, আপুনি দিয়াৰ দৰে"),
    (r"^" + _N + r" from today’s date in India \((\d{4}-\d{2}-\d{2})\)$", "ভাৰতৰ আজিৰ তাৰিখ ($2) ৰ পৰা $1"),
    (r"^" + A + r" ÷ (\d+), rounded to the nearest rupee$", "$1 ÷ $2, ওচৰৰ টকালৈ ঘূৰোৱা"),
    (r"^" + A + r" ÷ " + _N + r"$", "$1 ÷ $2"),
    (r"^My TDS for " + _SPAN + r": about " + A + r" a month\.$", "$1 লৈকে মোৰ TDS: প্ৰতি মাহে প্ৰায় $2।"),
]
