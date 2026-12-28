"""Assamese page as/presumptive-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_tax.py (the form), static/t/biz-presumptive.js with t/biz-common.js. E opens with words shared by the presumptive, senior citizen and home loan pages, first added with this page."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, MON as _MON, LNK as _LNK, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="আনুমানিক কৰ (presumptive tax) কেলকুলেটৰ",
    title=f"আনুমানিক কৰ কেলকুলেটৰ: 44AD, 44ADA, 44AE, অসমীয়াত, {Y} | {C.SITE_NAME}",
    desc="সৰু ব্যৱসায়, বৃত্তি বা মালবাহী গাড়ীৰ প্ৰাপ্তি দিয়ক: 44AD, 44ADA বা 44AE অনুসৰি ধৰি লোৱা লাভ, দুয়োটা ব্যৱস্থাত কৰ আৰু প্ৰকৃত লাভৰ সৈতে তুলনা।",
    blurb="44AD, 44ADA বা 44AE অনুসৰি ধৰি লোৱা লাভ আৰু দুয়োটা ব্যৱস্থাত কৰ।",
    h1="আনুমানিক কৰ (presumptive tax) কেলকুলেটৰ",
    lede="সৰু ব্যৱসায়ী, তালিকাভুক্ত বৃত্তিধাৰী আৰু 10 খনলৈকে মালবাহী গাড়ীৰ গৰাকীয়ে হিচাপ-বহী ৰখাৰ সলনি প্ৰাপ্তিৰ এটা নিৰ্দিষ্ট অংশৰ ওপৰত কৰ দিব পাৰে। আপোনাৰ প্ৰাপ্তি দিয়ক আৰু চাওক আইনে কিমান লাভ ধৰি লয়, দুয়োটা ব্যৱস্থাত আপোনাৰ কৰ কিমান, আৰু প্ৰকৃত লাভ ঘোষণা কৰিলে কম কৰ লাগিব নেকি।",
    small=f"এজন ব্যক্তি (individual) ৰ বাবে, কৰ বৰ্ষ {Y} ৰ প্ৰাপ্তিৰে। ব্যৱসায়ৰ লোকচান দৰমহাৰ পৰা কটা হোৱা নাই। " + SHORT,
    secs=[("আনুমানিক কৰ কেনেকৈ কাম কৰে", [
        "হিচাপ-বহীৰ পৰা লাভ উলিওৱাৰ সলনি আপুনি প্ৰাপ্তিৰ এটা নিৰ্দিষ্ট অংশ লাভ হিচাপে ঘোষণা কৰে: ব্যৱসায়ত 6% বা 8%, বৃত্তিত 50%, বা প্ৰতিখন মালবাহী গাড়ীৰ বাবে প্ৰতি মাহে এটা নিৰ্দিষ্ট পৰিমাণ। খৰচ আৰু অৱক্ষয় (depreciation) আগতেই ধৰা হৈছে।",
        "ব্যৱসায়: বেংক, UPI বা কাৰ্ডেৰে অহা ধনৰ 6% আৰু বাকী (নগদ) ৰ 8%। সীমা ₹2 কোটি, বা নগদ 5% বা তাতকৈ কম হ’লে ₹3 কোটি।",
        "বৃত্তি (চিকিৎসক, উকীল, অভিযন্তা, স্থপতি, একাউণ্টেণ্ট আদি): প্ৰাপ্তিৰ 50%। সীমা ₹50 লাখ, বা নগদ 5% বা তাতকৈ কম হ’লে ₹75 লাখ।",
        "মালবাহী গাড়ী: 12,000 কিলোতকৈ গধুৰ গাড়ীৰ বাবে প্ৰতি টনত প্ৰতি মাহে ₹1,000, বাকী প্ৰতিখন গাড়ীৰ বাবে প্ৰতি মাহে ₹7,500। বছৰৰ কোনো সময়তে 10 খনতকৈ বেছি হ’ব নালাগে।",
        "এই লাভ আপোনাৰ দৰমহা আৰু অন্য আয়ৰ সৈতে যোগ হৈ স্লেবৰ হাৰত কৰযোগ্য। আয়কৰ আইন, 2025 ত তিনিওটা আঁচনি এতিয়া ধাৰা 58 ত আছে।"]),
          ("মনত ৰাখক", [
        "ব্যৱসায় বা বৃত্তিত আনুমানিক কৰ লোৱাসকলে সম্পূৰ্ণ অগ্ৰিম কৰ 15 মাৰ্চ 2027 ৰ ভিতৰত এবাৰতে দিব পাৰে; মালবাহী গাড়ীৰ গৰাকীয়ে চাৰিটা কিস্তিত দিয়ে।",
        "ধৰি লোৱা লাভতকৈ কম ঘোষণা কৰিলে আৰু মুঠ আয় মূল ৰেহাই সীমাৰ ওপৰত হ’লে হিচাপ-বহী আৰু কৰ অডিট (tax audit) বাধ্যতামূলক (ধাৰা 58(3))।",
        "ব্যৱসায়ৰ আয় থাকিলে আপুনি নতুন ব্যৱস্থাত থাকে, যেতিয়ালৈকে সময়মতে দাখিল কৰা ৰিটাৰ্ণত পুৰণিটো নাবাছে; নতুনলৈ কেৱল এবাৰহে ঘূৰি আহিব পাৰি।",
        "অনিবাসী (non-resident) য়ে ব্যৱসায় আৰু বৃত্তিৰ আঁচনি ল’ব নোৱাৰে; LLP আৰু কোম্পানীয়েও নোৱাৰে।"])])

W = {
    # presumptive: pieces of the result sentences
    "a presumptive profit": "আনুমানিক লাভ", "your actual profit": "আপোনাৰ প্ৰকৃত লাভ",
    "not change your tax": "আপোনাৰ কৰ সলনি নহ’ব", "5% or less": "5% বা তাতকৈ কম", "more than 5%": "5% তকৈ বেছি",
    "business": "ব্যৱসায়", "profession": "বৃত্তি", "goods vehicles": "মালবাহী গাড়ী", ", salary": ", দৰমহা", ", other income": ", অন্য আয়",
}

E = {
    # shared by the three pages
    "Tax with cess": "উপকৰ (cess) সহ কৰ", "new regime": "নতুন ব্যৱস্থা", "old regime": "পুৰণি ব্যৱস্থা",
    "Step": "খোজ", "How": "কেনেকৈ", "Share": "অংশ", "All of it": "সম্পূৰ্ণ", "Advance tax": "অগ্ৰিম কৰ",
    # presumptive-tax-calculator: the form (tools/business_tax.py)
    "Your work": "আপোনাৰ কাম", "What you do": "আপুনি কি কৰে",
    "Profession: doctors, lawyers, engineers, architects, accountants, technical consultants, interior decorators, IT professionals, film artists, company secretaries":
        "বৃত্তি: চিকিৎসক, উকীল, অভিযন্তা, স্থপতি, একাউণ্টেণ্ট, কাৰিকৰী পৰামৰ্শদাতা, ইণ্টেৰিয়ৰ ডেকোৰেটৰ, IT বৃত্তিধাৰী, চিনেমা শিল্পী, কোম্পানী ছেক্ৰেটাৰী",
    "Business": "ব্যৱসায়", "Profession": "বৃত্তি", "Vehicles": "মালবাহী গাড়ী",
    "Receipts for tax year 2026-27": "কৰ বৰ্ষ 2026-27 ৰ প্ৰাপ্তি",
    "Received by bank, UPI or card": "বেংক, UPI বা কাৰ্ডেৰে পোৱা",
    "Bank transfers, UPI, cards and account-payee cheques, received in the year or by the return’s due date":
        "বেংক ট্ৰান্সফাৰ, UPI, কাৰ্ড আৰু একাউণ্ট-পেয়ী চেক, যি বছৰটোত বা ৰিটাৰ্ণৰ শেষ তাৰিখৰ ভিতৰত পোৱা গৈছে",
    "Received in cash": "নগদ ধনত পোৱা",
    "Cash, and cheques or drafts that aren’t account payee": "নগদ ধন, আৰু একাউণ্ট-পেয়ী নোহোৱা চেক বা ড্ৰাফ্ট",
    "Your goods vehicles": "আপোনাৰ মালবাহী গাড়ী",
    "Trucks, tempos and other goods carriages you own, hire out or lease. Not taxis or buses.":
        "আপোনাৰ নিজৰ, বা ভাড়া বা লীজত দিয়া ট্ৰাক, টেম্প’ আৰু অন্য মালবাহী গাড়ী। টেক্সি বা বাছ নহয়।",
    "Vehicle": "গাড়ী", "Type": "প্ৰকাৰ", "Weight": "ওজন", "Profit taken": "ধৰি লোৱা লাভ",
    "Gross vehicle weight on the registration certificate": "পঞ্জীয়ন প্ৰমাণপত্ৰ (RC) ত লিখা মুঠ গাড়ীৰ ওজন",
    "Over 12,000 kg": "12,000 কিলোতকৈ বেছি", "12,000 kg or less": "12,000 কিলো বা তাতকৈ কম",
    "Gross vehicle weight in tonnes": "মুঠ গাড়ীৰ ওজন, টনত",
    "Heavy vehicles only, for example 16.2": "কেৱল গধুৰ গাড়ীৰ বাবে, যেনে 16.2",
    "Months you owned it in 2026-27": "2026-27 ত কিমান মাহ ই আপোনাৰ আছিল",
    "A part of a month counts as a whole month": "মাহৰ কিছু অংশকো সম্পূৰ্ণ মাহ বুলি ধৰা হয়",
    "Add a vehicle": "গাড়ী যোগ কৰক",
    "Your actual profit": "আপোনাৰ প্ৰকৃত লাভ",
    "Profit from your books, if you keep them": "আপোনাৰ হিচাপ-বহীৰ পৰা লাভ, যদি ৰাখে",
    "Receipts less real business expenses. A loss is a negative number. Leave blank if you don’t know":
        "প্ৰাপ্তিৰ পৰা প্ৰকৃত ব্যৱসায়িক খৰচ বাদ। লোকচান হ’লে বিয়োগ চিহ্নৰে দিয়ক। নাজানিলে খালী ৰাখক",
    "Your other income, deductions and tax paid": "আপোনাৰ অন্য আয়, কৰ্তন আৰু দিয়া কৰ",
    "Salary for the year": "বছৰটোৰ দৰমহা",
    "Gross salary, before the standard deduction": "মুঠ দৰমহা, মানক কৰ্তনৰ আগত",
    "Interest, rent after its 30% deduction, and the rest": "সুত, 30% কৰ্তনৰ পিছৰ ভাড়া, আৰু বাকীবোৰ",
    "Deductions, old regime only": "কৰ্তন, কেৱল পুৰণি ব্যৱস্থা",
    "80C, 80D and the rest": "80C, 80D আৰু বাকীবোৰ",
    "80C, 80D and the rest (now sections 123 to 154)": "80C, 80D আৰু বাকীবোৰ (এতিয়া ধাৰা 123 ৰ পৰা 154)",  # R62 section numbers: add-only
    "TDS and advance tax already paid": "ইতিমধ্যে দিয়া TDS আৰু অগ্ৰিম কৰ",
    "From your AIS or Form 26AS": "আপোনাৰ AIS বা Form 26AS ৰ পৰা",
    "Do you need a tax audit?": "আপোনাক কৰ অডিট (tax audit) লাগিবনে?",
    # presumptive-tax-calculator: results (static/t/biz-presumptive.js, t/biz-common.js)
    "Add each goods vehicle: its type, its weight and the months you owned it in 2026-27.":
        "প্ৰতিখন মালবাহী গাড়ী যোগ কৰক: ইয়াৰ প্ৰকাৰ, ওজন আৰু 2026-27 ত কিমান মাহ ই আপোনাৰ আছিল।",
    "Enter your turnover for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27 ৰ আপোনাৰ টাৰ্নঅভাৰ দিয়ক: বেংক, UPI বা কাৰ্ডেৰে কিমান আহিল, আৰু নগদ কিমান।",
    "Enter your fees for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27 ৰ আপোনাৰ মাচুল (fees) দিয়ক: বেংক, UPI বা কাৰ্ডেৰে কিমান আহিল, আৰু নগদ কিমান।",
    "Limit for presumptive tax": "আনুমানিক কৰ: সীমা", "Presumptive profit": "ধৰি লোৱা লাভ", "No turnover limit for goods vehicles": "মালবাহী গাড়ীৰ বাবে টাৰ্নঅভাৰৰ কোনো সীমা নাই",
    "Up to 12 tonnes": "12 টনলৈকে", "Up to 10 vehicles at any time.": "যিকোনো সময়ত 10 খন গাড়ীলৈকে।",
    "Not a heavy vehicle.": "গধুৰ গাড়ী নহয়।",
    "A vehicle of 12 tonnes or less gross weight is taken at ₹7,500 a month, so that is what is used.":
        "12 টন বা তাতকৈ কম মুঠ ওজনৰ গাড়ী প্ৰতি মাহে ₹7,500 বুলি ধৰা হয়, সেয়েহে সেইটোৱেই লোৱা হৈছে।",
    "A year has 12 months, so months above 12 are left out.": "বছৰত 12 মাহ, সেয়েহে 12 ৰ ওপৰৰ মাহ বাদ দিয়া হৈছে।",
    "Turnover": "টাৰ্নঅভাৰ", "Gross receipts": "মুঠ প্ৰাপ্তি",
    "6% of what came in by bank, UPI or card": "বেংক, UPI বা কাৰ্ডেৰে অহা ধনৰ 6%",
    "8% of what came in cash": "নগদ ধনত অহাৰ 8%", "The two added together": "দুয়োটাৰ যোগফল",
    "Presumptive tax isn’t open to you": "আনুমানিক কৰ (presumptive tax) আপোনাৰ বাবে উপলব্ধ নহয়",
    "The schemes for a business or profession are for residents only; non-residents pay tax on actual profit from books.":
        "ব্যৱসায় বা বৃত্তিৰ আঁচনি কেৱল নিবাসীৰ বাবে; অনিবাসীয়ে হিচাপ-বহীৰ প্ৰকৃত লাভৰ ওপৰত কৰ দিয়ে।",
    "Keep books instead.": "তাৰ সলনি হিচাপ-বহী ৰাখক।",
    "Your profit is what your accounts show. Check with a CA whether you also need a tax audit.":
        "আপোনাৰ লাভ সেইটোৱেই যিটো আপোনাৰ হিচাপে দেখুৱায়। আপোনাক কৰ অডিট (tax audit) ও লাগিব নেকি এজন CA ক সোধক।",
    "Your profit is what your accounts show. A tax audit is needed if your turnover is over ₹1 crore, or ₹10 crore when cash receipts and payments are each 5% or less: check with the tax audit checker.":
        "আপোনাৰ লাভ সেইটোৱেই যিটো আপোনাৰ হিচাপে দেখুৱায়। টাৰ্নঅভাৰ ₹1 কোটিতকৈ বেছি হ’লে কৰ অডিট (tax audit) লাগে, বা নগদ প্ৰাপ্তি আৰু নগদ পৰিশোধ দুয়োটা 5% বা তাতকৈ কম হ’লে ₹10 কোটিতকৈ বেছি হ’লে: কৰ অডিট পৰীক্ষকেৰে চাওক।",
    "Your profit is what your accounts show, and with receipts over ₹50 lakh you need a tax audit.":
        "আপোনাৰ লাভ সেইটোৱেই যিটো আপোনাৰ হিচাপে দেখুৱায়, আৰু ₹50 লাখতকৈ বেছি প্ৰাপ্তিত কৰ অডিট (tax audit) লাগে।",
    "Enter your actual profit to see the tax on it.": "তাৰ ওপৰত কৰ চাবলৈ আপোনাৰ প্ৰকৃত লাভ দিয়ক।",
    "TDS and advance tax paid": "দিয়া TDS আৰু অগ্ৰিম কৰ", "Advance tax still to pay": "এতিয়াও দিবলগীয়া অগ্ৰিম কৰ",
    "Tax still to pay, no advance tax needed": "দিবলগীয়া কৰ, অগ্ৰিম কৰৰ প্ৰয়োজন নাই",
    "Less TDS and advance tax paid": "বাদ: দিয়া TDS আৰু অগ্ৰিম কৰ",
    "Advance tax to pay": "দিবলগীয়া অগ্ৰিম কৰ", "Left to pay with your return": "ৰিটাৰ্ণৰ সৈতে দিবলৈ বাকী",
    "Was due by 15 March 2027 on presumptive tax; a shortfall can cost interest": "আনুমানিক কৰত ই 15 মাৰ্চ 2027 ৰ ভিতৰত দিবলগীয়া আছিল; কম হ’লে সুত লাগিব পাৰে",
    "All by 15 March 2027 on presumptive tax": "আনুমানিক কৰত সম্পূৰ্ণ 15 মাৰ্চ 2027 ৰ ভিতৰত",
    "15%, 45%, 75% and 100% by 15 June, September, December and March": "15 জুন, ছেপ্তেম্বৰ, ডিচেম্বৰ আৰু মাৰ্চৰ ভিতৰত 15%, 45%, 75% আৰু 100%",
    "Under ₹10,000, so no advance tax": "₹10,000 তকৈ কম, সেয়েহে অগ্ৰিম কৰ নালাগে",
    "TDS is more than the tax": "TDS কৰতকৈ বেছি",
    "The old regime costs less.": "পুৰণি ব্যৱস্থা সস্তা।",
    "With business income you are in the new regime unless you choose the old regime in a return filed by its due date (Form 10-IEA under the old rules; the choice is now made in the return itself), and you can come back to the new regime only once.":
        "ব্যৱসায়ৰ আয় থাকিলে আপুনি নতুন ব্যৱস্থাত থাকে, যেতিয়ালৈকে শেষ তাৰিখৰ ভিতৰত দাখিল কৰা ৰিটাৰ্ণত পুৰণি ব্যৱস্থা নাবাছে (পুৰণি নিয়মত Form 10-IEA; এতিয়া এই বাছনি ৰিটাৰ্ণতে হয়), আৰু নতুন ব্যৱস্থালৈ আপুনি কেৱল এবাৰহে ঘূৰি আহিব পাৰে।",
    "Advance tax paid late costs 1% interest; after 31 March it runs at 1% a month until you pay.":
        "পলমকৈ দিয়া অগ্ৰিম কৰত 1% সুত লাগে; 31 মাৰ্চৰ পিছত দিয়ালৈকে প্ৰতি মাহে 1% লাগে।",
}

P = [
    # presumptive-tax-calculator: goods vehicles
    (r"^Vehicle (\d+)$", "গাড়ী $1"),
    (r"^Vehicle (\d+), heavy$", "গাড়ী $1, গধুৰ"),
    (r"^Vehicle (\d+), heavy, ([\d.]+) tonnes$", "গাড়ী $1, গধুৰ, $2 টন"),
    (r"^Vehicle (\d+), not heavy$", "গাড়ী $1, গধুৰ নহয়"),
    (r"^([\d.]+) tonnes$", "$1 টন"),
    (r"^₹1,000 × ([\d.]+) tonnes × (\d+) (months?)$", "₹1,000 × $1 টন × $2 $3"),
    (r"^₹7,500 × (\d+) (months?)$", "₹7,500 × $1 $2"),
    (r"^Enter the months you owned vehicle (\d+) in (\d{4}-\d{2})\.$", "গাড়ী $1 $2 ত কিমান মাহ আপোনাৰ আছিল দিয়ক।"),
    (r"^Enter the gross vehicle weight of vehicle (\d+) in tonnes\.$", "গাড়ী $1 ৰ মুঠ ওজন টনত দিয়ক।"),
    (r"^The scheme is only for those who own 10 or fewer at every point in the year\. These (\d+) vehicles are fine if you never had more than 10 together\.$",
     "এই আঁচনি কেৱল তেওঁলোকৰ বাবে যাৰ বছৰটোৰ প্ৰতিটো সময়তে 10 খন বা তাতকৈ কম গাড়ী থাকে। এই $1 খন গাড়ী ঠিক আছে, যদি একেলগে কেতিয়াও 10 খনতকৈ বেছি নাছিল।"),
    (r"^(.+\.) (A year has 12 months, so months above 12 are left out\.)$", "$1 $2"),
    (r"^You listed (\d+) goods vehicles\. The scheme is only for those who own 10 or fewer at any time in the year, so it isn’t open if you had more than 10 together\.$",
     "আপুনি $1 খন মালবাহী গাড়ী লিখিছে। এই আঁচনি কেৱল তেওঁলোকৰ বাবে যাৰ বছৰটোৰ যিকোনো সময়ত 10 খন বা তাতকৈ কম গাড়ী থাকে, সেয়েহে একেলগে 10 খনতকৈ বেছি থাকিলে ই উপলব্ধ নহয়।"),
    # presumptive-tax-calculator: business and profession
    (r"^Cash is ([\d.]+%) of it, (5% or less|more than 5%), so the limit is " + _RS + r"$", "ইয়াৰ নগদ $1, $2, সেয়েহে সীমা $3"),
    (r"^(\d+%) × " + A + r"$", "$1 × $2"),
    (r"^50% of " + A + r"$", "$1 ৰ 50%"),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit\.$", "আপোনাৰ টাৰ্নঅভাৰ $1, যিটো $2 ৰ সীমাতকৈ বেছি।"),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "আপোনাৰ টাৰ্নঅভাৰ $1, যিটো $2 ৰ সীমাতকৈ বেছি; এই সীমা প্ৰযোজ্য কাৰণ 5% তকৈ বেছি ধন নগদত আহিছে।"),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit\.$", "আপোনাৰ প্ৰাপ্তি $1, যিটো $2 ৰ সীমাতকৈ বেছি।"),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "আপোনাৰ প্ৰাপ্তি $1, যিটো $2 ৰ সীমাতকৈ বেছি; এই সীমা প্ৰযোজ্য কাৰণ 5% তকৈ বেছি ধন নগদত আহিছে।"),
    (r"^Presumptive tax isn’t open to me for (\d{4}-\d{2})\.$", "$1 ৰ বাবে আনুমানিক কৰ (presumptive tax) মোৰ বাবে উপলব্ধ নহয়।"),
    (r"^Your tax: <em>" + A + r"</em>$", "আপোনাৰ কৰ: <em>$1</em>"),
    (r"^Your tax: " + A + r"$", "আপোনাৰ কৰ: $1"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", in the (new|old) regime, which costs " + A + r" less than the (new|old) regime\.$",
     "$1 $2 ৰ ওপৰত, $3 ব্যৱস্থাত, যিটো $5 ব্যৱস্থাতকৈ $4 কম।"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", the same in both regimes\.$", "$1 $2 ৰ ওপৰত, দুয়োটা ব্যৱস্থাতে সমান।"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r"\. No tax in either regime\.$", "$1 $2 ৰ ওপৰত। কোনো ব্যৱস্থাতে কৰ নালাগে।"),
    (r"^Tax, (new|old) regime$", "কৰ, $1 ব্যৱস্থা"),
    (r"^Tax in the (new|old) regime$", "$1 ব্যৱস্থাত কৰ"),
    (r"^Your (business|profession|goods vehicles) profit(, salary|)(, other income|) at slab rates$", "আপোনাৰ $1 ৰ লাভ$2$3, স্লেবৰ হাৰত"),
    (r"^Your books show less: " + A + r"\.$", "আপোনাৰ হিচাপে কম দেখুৱায়: $1।"),
    (r"^cut your tax by " + A + r"$", "আপোনাৰ কৰ $1 কমিব"),
    (r"^you would have to keep books and get a tax audit, since your total income of " + A + r" is above the " + A
     + r" basic exemption \(section 58\(3\)\)$",
     "আপুনি হিচাপ-বহী ৰাখিব লাগিব আৰু কৰ অডিট (tax audit) কৰাব লাগিব, কাৰণ আপোনাৰ মুঠ আয় $1, যিটো $2 ৰ মূল ৰেহাই সীমাতকৈ বেছি (ধাৰা 58(3))"),
    (r"^you would have to keep books; no audit, since your total income stays within the " + A + r" basic exemption$",
     "আপুনি হিচাপ-বহী ৰাখিব লাগিব; অডিট নালাগে, কাৰণ আপোনাৰ মুঠ আয় $1 ৰ মূল ৰেহাই সীমাৰ ভিতৰত"),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\. If you used the scheme in any of the last five years, you also couldn’t use it for the next five\.$",
     "$1 ৰ সলনি এইটো ঘোষণা কৰিলে $2, কিন্তু $3। যদি আপুনি যোৱা পাঁচ বছৰৰ কোনো বছৰত এই আঁচনি লৈছিল, তেন্তে পিছৰ পাঁচ বছৰো ইয়াক ল’ব নোৱাৰিব।"),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\.$", "$1 ৰ সলনি এইটো ঘোষণা কৰিলে $2, কিন্তু $3।"),
    (r"^Your books show more: " + A + r"\.$", "আপোনাৰ হিচাপে বেছি দেখুৱায়: $1।"),
    (r"^The scheme takes " + A + r" as your profit whatever you actually earn; you may declare more if you choose\.$",
     "আপোনাৰ প্ৰকৃত উপাৰ্জন যিয়েই নহওক, আঁচনিয়ে $1 ক আপোনাৰ লাভ বুলি ধৰে; আপুনি বিচাৰিলে বেছি ঘোষণা কৰিব পাৰে।"),
    (r"^By (\d{1,2} " + _MON + r" \d{4}): (.+?), " + A + r"$", "$1 ৰ ভিতৰত: $2, $3"),
    (r"^By (\d{1,2} " + _MON + r" \d{4})$", "$1 ৰ ভিতৰত"),
    (r"^(\d+%) in all$", "মুঠ $1"),
    (r"^by (\d{1,2} " + _MON + r" \d{4})$", "$1 ৰ ভিতৰত"),
    (r"^late: the due date has passed, and a late return is possible until (\d{1,2} " + _MON + r" \d{4}), with a fee of ₹1,000, or ₹5,000 if your income is over ₹5 lakh$",
     "পলম: শেষ তাৰিখ পাৰ হৈছে, আৰু পলমকৈ ৰিটাৰ্ণ $1 লৈকে দাখিল কৰিব পাৰি, ₹1,000 মাচুলসহ, বা আয় ₹5 লাখতকৈ বেছি হ’লে ₹5,000"),
    (r"^No books or audit needed, as long as you declare at least " + A + r"\. (File ITR-4 \(Sugam\) .+)$",
     "হিচাপ-বহী বা অডিটৰ প্ৰয়োজন নাই, যদিহে আপুনি অন্ততঃ $1 ঘোষণা কৰে। $2"),
    (r"^No books or audit needed\. (File ITR-4 \(Sugam\) .+)$", "হিচাপ-বহী বা অডিটৰ প্ৰয়োজন নাই। $1"),
    # the ITR-4 sentence (biz-presumptive.js, biz-freelancer.js)
    (r"^File ITR-4 \(Sugam\) if your total income is up to " + _RS + r" and you have no short-term capital gains, no more than two house properties "
     + r"and no farming income over " + A + r" \(the " + _LNK + r"ITR form finder(</a>) checks the other bars\); otherwise ITR-3, (.+)\.$",
     "যদি আপোনাৰ মুঠ আয় $1 লৈকে, কোনো চুটিম্যাদী মূলধনী লাভ নাই, দুটাতকৈ বেছি ঘৰ-সম্পত্তি নাই আৰু কৃষিৰ আয় $2 তকৈ বেছি নহয়, তেন্তে ITR-4 (সুগম) দাখিল কৰক (বাকী চৰ্তবোৰ $3ITR ফৰ্ম বিচাৰক$4 এ পৰীক্ষা কৰে); নহ’লে ITR-3, $5।"),
    (r"^Turnover over ₹20 lakh: check whether you need GST registration with the " + _LNK + r"GST registration checker(</a>)\.$",
     "₹20 লাখতকৈ বেছি টাৰ্নঅভাৰ: $1GST পঞ্জীয়ন পৰীক্ষক$2 ৰে চাওক আপোনাক GST পঞ্জীয়ন লাগিব নেকি।"),
    (r"^Turnover over ₹10 lakh: in Manipur, Mizoram, Nagaland and Tripura a business supplying services needs GST registration from ₹10 lakh; check with the "
     + _LNK + r"GST registration checker(</a>)\.$",
     "₹10 লাখতকৈ বেছি টাৰ্নঅভাৰ: মণিপুৰ, মিজোৰাম, নাগালেণ্ড আৰু ত্ৰিপুৰাত সেৱা যোগান ধৰা ব্যৱসায়ক ₹10 লাখৰ পৰাই GST পঞ্জীয়ন লাগে; $1GST পঞ্জীয়ন পৰীক্ষক$2 ৰে চাওক।"),
    (r"^My presumptive profit for (\d{4}-\d{2}) is " + A + r"\. My income tax: " + A + r" in the (new|old) regime\.$",
     "$1 ৰ বাবে মোৰ আনুমানিক লাভ $2। মোৰ আয়কৰ: $4 ব্যৱস্থাত $3।"),
    (r"^My income tax: " + A + r" in the (new|old) regime\.$", "মোৰ আয়কৰ: $2 ব্যৱস্থাত $1।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "A shop, trading, a workshop, a food stall or contract work: choose Business. Your own trucks or tempos: choose Vehicles.":
        "দোকান, বেপাৰ, কৰ্মশালা, খাদ্যৰ দোকান বা ঠিকাৰ কাম: ব্যৱসায় বাছক। আপোনাৰ নিজৰ ট্ৰাক বা টেম্প’: মালবাহী গাড়ী বাছক।",
})
