"""Bengali page bn/presumptive-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_tax.py (the form), static/t/biz-presumptive.js with t/biz-common.js. E opens with words shared by the presumptive, senior citizen and home loan pages, first added with this page."""
import config as C

from tools.i18n.bn.ui import SHORT
from tools.i18n.rx import A, MON as _MON, LNK as _LNK, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="আনুমানিক কর (presumptive tax) ক্যালকুলেটর",
    title=f"আনুমানিক কর ক্যালকুলেটর: 44AD, 44ADA, 44AE, বাংলায়, {Y} | {C.SITE_NAME}",
    desc="ছোট ব্যবসা, পেশা বা মালবাহী গাড়ির প্রাপ্তি লিখুন: 44AD, 44ADA বা 44AE-তে ধরে নেওয়া মুনাফা, দুই ব্যবস্থায় কর আর আসল মুনাফার সঙ্গে তুলনা।",
    blurb="44AD, 44ADA বা 44AE-তে ধরে নেওয়া মুনাফা আর দুই ব্যবস্থায় কর।",
    h1="আনুমানিক কর (presumptive tax) ক্যালকুলেটর",
    lede="ছোট ব্যবসায়ী, তালিকাভুক্ত পেশাজীবী আর 10টি পর্যন্ত মালবাহী গাড়ির মালিকরা হিসাবের খাতা রাখার বদলে নিজেদের প্রাপ্তির একটা নির্দিষ্ট অংশের ওপর কর "
         "দিতে পারেন। আপনার প্রাপ্তি লিখুন আর দেখুন আইন কত মুনাফা ধরে, দুই ব্যবস্থায় আপনার কর কত, আর "
         "আসল মুনাফা ঘোষণা করলে কর কম লাগবে কি না।",
    small=f"একজন ব্যক্তির (individual) জন্য, কর বছর {Y} -এর প্রাপ্তিসহ। ব্যবসার লোকসান বেতন থেকে বাদ দেওয়া হয়নি। " + SHORT,
    secs=[("আনুমানিক কর কীভাবে কাজ করে", [
        "হিসাবের খাতা থেকে মুনাফা বের করার বদলে আপনি প্রাপ্তির একটা নির্দিষ্ট অংশকে মুনাফা হিসেবে ঘোষণা করেন: ব্যবসায় 6% বা 8%, পেশায় 50%, "
        "বা প্রতিটি মালবাহী গাড়ির জন্য প্রতি মাসে একটা নির্দিষ্ট অঙ্ক। খরচ আর অবচয় (depreciation) আগেই ধরে নেওয়া।",
        "ব্যবসা: ব্যাংক, UPI বা কার্ডে আসা টাকার 6% আর বাকিটার (নগদ) 8%। সীমা ₹2 কোটি, বা নগদ 5% বা কম হলে ₹3 কোটি।",
        "পেশা (ডাক্তার, উকিল, ইঞ্জিনিয়ার, আর্কিটেক্ট, অ্যাকাউন্ট্যান্ট ইত্যাদি): প্রাপ্তির 50%। সীমা ₹50 লাখ, বা নগদ 5% বা কম হলে ₹75 লাখ।",
        "মালবাহী গাড়ি: 12,000 কেজির বেশি ভারী গাড়ির জন্য প্রতি টন প্রতি মাসে ₹1,000, বাকি প্রতিটি গাড়ির জন্য প্রতি মাসে ₹7,500। বছরে কখনও 10টির বেশি নয়।",
        "এই মুনাফা আপনার বেতন আর অন্য আয়ের সঙ্গে যোগ হয়ে স্ল্যাব হারে করযোগ্য। আয়কর আইন, 2025-এ তিনটি প্রকল্পই এখন ধারা 58-এ।"]),
          ("মনে রাখুন", [
        "ব্যবসা বা পেশায় আনুমানিক কর যাঁদের, তাঁরা পুরো অগ্রিম কর 15 মার্চ 2027-এর মধ্যে একবারে দিতে পারেন; মালবাহী গাড়ি যাঁদের, তাঁরা চার কিস্তিতে দেন।",
        "ধরে নেওয়া মুনাফার চেয়ে কম ঘোষণা করলে আর মোট আয় মূল ছাড়ের সীমার বেশি হলে হিসাবের খাতা আর কর অডিট (tax audit) জরুরি (ধারা 58(3))।",
        "ব্যবসার আয় থাকলে আপনি নতুন ব্যবস্থায় থাকেন, যদি না সময়মতো জমা দেওয়া রিটার্নে পুরনোটা বেছে নেন; নতুনে ফেরা মাত্র একবার যায়।",
        "অনাবাসী (non-resident) ব্যবসা আর পেশার প্রকল্প নিতে পারেন না; LLP আর কোম্পানিও নয়।"])])

W = {
    # presumptive: pieces of the result sentences
    "a presumptive profit": "ধরে নেওয়া মুনাফা", "your actual profit": "আপনার আসল মুনাফা",
    "not change your tax": "আপনার কর বদলাবে না", "5% or less": "5% বা কম", "more than 5%": "5%-এর বেশি",
    "business": "ব্যবসার", "profession": "পেশার", "goods vehicles": "মালবাহী গাড়ির", ", salary": ", বেতন", ", other income": ", অন্য আয়",
}

E = {
    # shared by the three pages
    "Tax with cess": "সেস (cess) সহ কর", "new regime": "নতুন ব্যবস্থা", "old regime": "পুরনো ব্যবস্থা",
    "Step": "ধাপ", "How": "কীভাবে", "Share": "ভাগ", "All of it": "পুরোটা", "Advance tax": "অগ্রিম কর",
    # presumptive-tax-calculator: the form (tools/business_tax.py)
    "Your work": "আপনার কাজ", "What you do": "আপনি কী করেন",
    "Profession: doctors, lawyers, engineers, architects, accountants, technical consultants, interior decorators, IT professionals, film artists, company secretaries":
        "পেশা: ডাক্তার, উকিল, ইঞ্জিনিয়ার, আর্কিটেক্ট, অ্যাকাউন্ট্যান্ট, কারিগরি পরামর্শদাতা, ইন্টিরিয়র ডেকরেটর, IT পেশাজীবী, ফিল্ম শিল্পী, কোম্পানি সেক্রেটারি",
    "Business": "ব্যবসা", "Profession": "পেশা", "Vehicles": "মালবাহী গাড়ি",
    "Receipts for tax year 2026-27": "কর বছর 2026-27-এর প্রাপ্তি",
    "Received by bank, UPI or card": "ব্যাংক, UPI বা কার্ডে পাওয়া",
    "Bank transfers, UPI, cards and account-payee cheques, received in the year or by the return’s due date":
        "ব্যাংক ট্রান্সফার, UPI, কার্ড আর অ্যাকাউন্ট-পেয়ি চেক, যা বছরের মধ্যে বা রিটার্নের শেষ তারিখের মধ্যে পাওয়া",
    "Received in cash": "নগদে পাওয়া",
    "Cash, and cheques or drafts that aren’t account payee": "নগদ, আর এমন চেক বা ড্রাফট যা অ্যাকাউন্ট-পেয়ি নয়",
    "Your goods vehicles": "আপনার মালবাহী গাড়ি",
    "Trucks, tempos and other goods carriages you own, hire out or lease. Not taxis or buses.":
        "ট্রাক, টেম্পো আর অন্য মালবাহী গাড়ি যা আপনার, বা যা আপনি ভাড়া বা লিজে দেন। ট্যাক্সি বা বাস নয়।",
    "Vehicle": "গাড়ি", "Type": "ধরন", "Weight": "ওজন", "Profit taken": "ধরে নেওয়া মুনাফা",
    "Gross vehicle weight on the registration certificate": "রেজিস্ট্রেশন সার্টিফিকেটে (RC) লেখা মোট গাড়ির ওজন",
    "Over 12,000 kg": "12,000 কেজির বেশি", "12,000 kg or less": "12,000 কেজি বা কম",
    "Gross vehicle weight in tonnes": "মোট গাড়ির ওজন, টনে",
    "Heavy vehicles only, for example 16.2": "শুধু ভারী গাড়ির জন্য, যেমন 16.2",
    "Months you owned it in 2026-27": "2026-27-এ কত মাস এটা আপনার ছিল",
    "A part of a month counts as a whole month": "মাসের কিছু অংশও পুরো মাস ধরা হয়",
    "Add a vehicle": "গাড়ি যোগ করুন",
    "Your actual profit": "আপনার আসল মুনাফা",
    "Profit from your books, if you keep them": "আপনার হিসাবের খাতা থেকে মুনাফা, যদি রাখেন",
    "Receipts less real business expenses. A loss is a negative number. Leave blank if you don’t know":
        "প্রাপ্তি বাদ আসল ব্যবসার খরচ। লোকসান মাইনাসে লিখুন। জানা না থাকলে খালি রাখুন",
    "Your other income, deductions and tax paid": "আপনার অন্য আয়, ছাড় আর দেওয়া কর",
    "Salary for the year": "বছরের বেতন",
    "Gross salary, before the standard deduction": "মোট বেতন, স্ট্যান্ডার্ড ডিডাকশনের আগে",
    "Interest, rent after its 30% deduction, and the rest": "সুদ, 30% ছাড়ের পরে ভাড়া, আর বাকি",
    "Deductions, old regime only": "ছাড়, শুধু পুরনো ব্যবস্থা",
    "80C, 80D and the rest": "80C, 80D আর বাকিগুলি",
    "80C, 80D and the rest (now sections 123 to 154)": "80C, 80D আর বাকিগুলি (এখন ধারা 123 থেকে 154)",  # R62 section numbers: add-only
    "TDS and advance tax already paid": "আগেই দেওয়া TDS আর অগ্রিম কর",
    "From your AIS or Form 26AS": "আপনার AIS বা Form 26AS থেকে",
    "Do you need a tax audit?": "আপনার কি কর অডিট (tax audit) লাগবে?",
    # presumptive-tax-calculator: results (static/t/biz-presumptive.js, t/biz-common.js)
    "Add each goods vehicle: its type, its weight and the months you owned it in 2026-27.":
        "প্রতিটি মালবাহী গাড়ি যোগ করুন: তার ধরন, তার ওজন আর 2026-27-এ কত মাস সেটা আপনার ছিল।",
    "Enter your turnover for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27-এর আপনার টার্নওভার লিখুন: ব্যাংক, UPI বা কার্ডে কত এসেছে, আর নগদে কত।",
    "Enter your fees for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27-এর আপনার ফি লিখুন: ব্যাংক, UPI বা কার্ডে কত এসেছে, আর নগদে কত।",
    "Limit for presumptive tax": "আনুমানিক কর: সীমা", "Presumptive profit": "ধরে নেওয়া মুনাফা", "No turnover limit for goods vehicles": "মালবাহী গাড়ির জন্য টার্নওভারের কোনো সীমা নেই",
    "Up to 12 tonnes": "12 টন পর্যন্ত", "Up to 10 vehicles at any time.": "যেকোনো সময়ে 10টি গাড়ি পর্যন্ত।",
    "Not a heavy vehicle.": "ভারী গাড়ি নয়।",
    "A vehicle of 12 tonnes or less gross weight is taken at ₹7,500 a month, so that is what is used.":
        "12 টন বা কম মোট ওজনের গাড়ি প্রতি মাসে ₹7,500 ধরা হয়, তাই সেটাই নেওয়া হয়েছে।",
    "A year has 12 months, so months above 12 are left out.": "বছরে 12 মাস, তাই 12-র বেশি মাস বাদ দেওয়া হয়েছে।",
    "Turnover": "টার্নওভার", "Gross receipts": "মোট প্রাপ্তি",
    "6% of what came in by bank, UPI or card": "ব্যাংক, UPI বা কার্ডে আসা টাকার 6%",
    "8% of what came in cash": "নগদে আসা টাকার 8%", "The two added together": "দুটো যোগ করে",
    "Presumptive tax isn’t open to you": "আনুমানিক কর (presumptive tax) আপনার জন্য প্রযোজ্য নয়",
    "The schemes for a business or profession are for residents only; non-residents pay tax on actual profit from books.":
        "ব্যবসা বা পেশার প্রকল্প শুধু বাসিন্দাদের জন্য; অনাবাসীরা হিসাবের খাতার আসল মুনাফায় কর দেন।",
    "Keep books instead.": "তার বদলে হিসাবের খাতা রাখুন।",
    "Your profit is what your accounts show. Check with a CA whether you also need a tax audit.":
        "আপনার মুনাফা সেটাই যা আপনার হিসাব দেখায়। কোনো CA-কে জিজ্ঞেস করুন আপনার কর অডিটও (tax audit) লাগবে কি না।",
    "Your profit is what your accounts show. A tax audit is needed if your turnover is over ₹1 crore, or ₹10 crore when cash receipts and payments are each 5% or less: check with the tax audit checker.":
        "আপনার মুনাফা সেটাই যা আপনার হিসাব দেখায়। টার্নওভার ₹1 কোটির বেশি হলে কর অডিট (tax audit) জরুরি, বা ₹10 কোটির বেশি হলে, "
        "যদি নগদ প্রাপ্তি আর নগদ পেমেন্ট দুটোই 5% বা কম হয়: কর অডিট যাচাই দিয়ে দেখুন।",
    "Your profit is what your accounts show, and with receipts over ₹50 lakh you need a tax audit.":
        "আপনার মুনাফা সেটাই যা আপনার হিসাব দেখায়, আর ₹50 লাখের বেশি প্রাপ্তিতে কর অডিট (tax audit) জরুরি।",
    "Enter your actual profit to see the tax on it.": "তার ওপর কর দেখতে আপনার আসল মুনাফা লিখুন।",
    "TDS and advance tax paid": "দেওয়া TDS আর অগ্রিম কর", "Advance tax still to pay": "এখনও দেওয়া বাকি অগ্রিম কর",
    "Tax still to pay, no advance tax needed": "দেওয়া বাকি কর, অগ্রিম করের দরকার নেই",
    "Less TDS and advance tax paid": "বাদ: দেওয়া TDS আর অগ্রিম কর",
    "Advance tax to pay": "দিতে হবে এমন অগ্রিম কর", "Left to pay with your return": "রিটার্নের সঙ্গে দেওয়া বাকি",
    "Was due by 15 March 2027 on presumptive tax; a shortfall can cost interest": "আনুমানিক করে এটা 15 মার্চ 2027-এর মধ্যে দেয় ছিল; ঘাটতিতে সুদ লাগতে পারে",
    "All by 15 March 2027 on presumptive tax": "আনুমানিক করে পুরোটা 15 মার্চ 2027-এর মধ্যে",
    "15%, 45%, 75% and 100% by 15 June, September, December and March": "15 জুন, সেপ্টেম্বর, ডিসেম্বর আর মার্চের মধ্যে 15%, 45%, 75% আর 100%",
    "Under ₹10,000, so no advance tax": "₹10,000-এর কম, তাই অগ্রিম কর নয়",
    "TDS is more than the tax": "TDS করের চেয়ে বেশি",
    "The old regime costs less.": "পুরনো ব্যবস্থা সস্তা।",
    "With business income you are in the new regime unless you choose the old regime in a return filed by its due date (Form 10-IEA under the old rules; the choice is now made in the return itself), and you can come back to the new regime only once.":
        "ব্যবসার আয় থাকলে আপনি নতুন ব্যবস্থায় থাকেন, যদি না শেষ তারিখের মধ্যে জমা দেওয়া রিটার্নে পুরনো ব্যবস্থা বেছে নেন (পুরনো নিয়মে Form 10-IEA; "
        "এখন এই বাছাই রিটার্নেই হয়), আর নতুন ব্যবস্থায় আপনি মাত্র একবার ফিরতে পারেন।",
    "Advance tax paid late costs 1% interest; after 31 March it runs at 1% a month until you pay.":
        "দেরিতে দেওয়া অগ্রিম করে 1% সুদ লাগে; 31 মার্চের পরে টাকা না দেওয়া পর্যন্ত প্রতি মাসে 1% লাগে।",
}

P = [
    # presumptive-tax-calculator: goods vehicles
    (r"^Vehicle (\d+)$", "গাড়ি $1"),
    (r"^Vehicle (\d+), heavy$", "গাড়ি $1, ভারী"),
    (r"^Vehicle (\d+), heavy, ([\d.]+) tonnes$", "গাড়ি $1, ভারী, $2 টন"),
    (r"^Vehicle (\d+), not heavy$", "গাড়ি $1, ভারী নয়"),
    (r"^([\d.]+) tonnes$", "$1 টন"),
    (r"^₹1,000 × ([\d.]+) tonnes × (\d+) (months?)$", "₹1,000 × $1 টন × $2 $3"),
    (r"^₹7,500 × (\d+) (months?)$", "₹7,500 × $1 $2"),
    (r"^Enter the months you owned vehicle (\d+) in (\d{4}-\d{2})\.$", "গাড়ি $1 $2-এ কত মাস আপনার ছিল, তা লিখুন।"),
    (r"^Enter the gross vehicle weight of vehicle (\d+) in tonnes\.$", "গাড়ি $1-এর মোট ওজন টনে লিখুন।"),
    (r"^The scheme is only for those who own 10 or fewer at every point in the year\. These (\d+) vehicles are fine if you never had more than 10 together\.$",
     "এই প্রকল্প শুধু তাঁদের জন্য যাঁদের বছরের সব সময়ে 10টি বা কম গাড়ি থাকে। এই $1টি গাড়ি ঠিক আছে, যদি একসঙ্গে কখনও 10টির বেশি না থাকে।"),
    (r"^(.+\.) (A year has 12 months, so months above 12 are left out\.)$", "$1 $2"),
    (r"^You listed (\d+) goods vehicles\. The scheme is only for those who own 10 or fewer at any time in the year, so it isn’t open if you had more than 10 together\.$",
     "আপনি $1টি মালবাহী গাড়ি লিখেছেন। এই প্রকল্প শুধু তাঁদের জন্য যাঁদের বছরের যেকোনো সময়ে 10টি বা কম গাড়ি থাকে, তাই একসঙ্গে 10টির বেশি থাকলে এটা পাওয়া যাবে না।"),
    # presumptive-tax-calculator: business and profession
    (r"^Cash is ([\d.]+%) of it, (5% or less|more than 5%), so the limit is " + _RS + r"$", "এর মধ্যে নগদ $1, $2, তাই সীমা $3"),
    (r"^(\d+%) × " + A + r"$", "$1 × $2"),
    (r"^50% of " + A + r"$", "$1-এর 50%"),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit\.$", "আপনার টার্নওভার $1, যা $2 সীমার বেশি।"),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "আপনার টার্নওভার $1, যা $2 সীমার বেশি; এই সীমা খাটছে কারণ 5%-এর বেশি টাকা নগদে এসেছে।"),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit\.$", "আপনার প্রাপ্তি $1, যা $2 সীমার বেশি।"),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "আপনার প্রাপ্তি $1, যা $2 সীমার বেশি; এই সীমা খাটছে কারণ 5%-এর বেশি টাকা নগদে এসেছে।"),
    (r"^Presumptive tax isn’t open to me for (\d{4}-\d{2})\.$", "$1-এর জন্য আনুমানিক কর (presumptive tax) আমার জন্য প্রযোজ্য নয়।"),
    (r"^Your tax: <em>" + A + r"</em>$", "আপনার কর: <em>$1</em>"),
    (r"^Your tax: " + A + r"$", "আপনার কর: $1"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", in the (new|old) regime, which costs " + A + r" less than the (new|old) regime\.$",
     "$1 $2-এ, $3 ব্যবস্থায়, যা $5 ব্যবস্থার চেয়ে $4 কম।"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", the same in both regimes\.$", "$1 $2-এ, দুই ব্যবস্থাতেই সমান।"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r"\. No tax in either regime\.$", "$1 $2-এ। কোনো ব্যবস্থাতেই কর নেই।"),
    (r"^Tax, (new|old) regime$", "কর, $1 ব্যবস্থা"),
    (r"^Tax in the (new|old) regime$", "$1 ব্যবস্থায় কর"),
    (r"^Your (business|profession|goods vehicles) profit(, salary|)(, other income|) at slab rates$", "আপনার $1 মুনাফা$2$3, স্ল্যাব হারে"),
    (r"^Your books show less: " + A + r"\.$", "আপনার হিসাব কম দেখায়: $1।"),
    (r"^cut your tax by " + A + r"$", "আপনার কর $1 কমবে"),
    (r"^you would have to keep books and get a tax audit, since your total income of " + A + r" is above the " + A
     + r" basic exemption \(section 58\(3\)\)$",
     "আপনাকে হিসাবের খাতা রাখতে হবে আর কর অডিট (tax audit) করাতে হবে, কারণ আপনার মোট আয় $1, যা $2 মূল ছাড়ের সীমার বেশি (ধারা 58(3))"),
    (r"^you would have to keep books; no audit, since your total income stays within the " + A + r" basic exemption$",
     "আপনাকে হিসাবের খাতা রাখতে হবে; অডিট নয়, কারণ আপনার মোট আয় $1 মূল ছাড়ের সীমার মধ্যে"),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\. If you used the scheme in any of the last five years, you also couldn’t use it for the next five\.$",
     "$1 না দেখিয়ে এটা ঘোষণা করলে $2, কিন্তু $3। আপনি গত পাঁচ বছরের কোনো বছরে এই প্রকল্প নিয়ে থাকলে, পরের পাঁচ বছরও এটা নিতে পারবেন না।"),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\.$", "$1 না দেখিয়ে এটা ঘোষণা করলে $2, কিন্তু $3।"),
    (r"^Your books show more: " + A + r"\.$", "আপনার হিসাব বেশি দেখায়: $1।"),
    (r"^The scheme takes " + A + r" as your profit whatever you actually earn; you may declare more if you choose\.$",
     "আপনার আসল আয় যা-ই হোক, প্রকল্প $1-কে আপনার মুনাফা ধরে; আপনি চাইলে বেশি ঘোষণা করতে পারেন।"),
    (r"^By (\d{1,2} " + _MON + r" \d{4}): (.+?), " + A + r"$", "$1-এর মধ্যে: $2, $3"),
    (r"^By (\d{1,2} " + _MON + r" \d{4})$", "$1-এর মধ্যে"),
    (r"^(\d+%) in all$", "মোট $1"),
    (r"^by (\d{1,2} " + _MON + r" \d{4})$", "$1-এর মধ্যে"),
    (r"^late: the due date has passed, and a late return is possible until (\d{1,2} " + _MON + r" \d{4}), with a fee of ₹1,000, or ₹5,000 if your income is over ₹5 lakh$",
     "দেরি: শেষ তারিখ পেরিয়ে গেছে, আর দেরিতে রিটার্ন $1 পর্যন্ত জমা দেওয়া যায়, ₹1,000 ফি দিয়ে, বা আয় ₹5 লাখের বেশি হলে ₹5,000 দিয়ে"),
    (r"^No books or audit needed, as long as you declare at least " + A + r"\. (File ITR-4 \(Sugam\) .+)$",
     "হিসাবের খাতা বা অডিট লাগবে না, যদি আপনি অন্তত $1 ঘোষণা করেন। $2"),
    (r"^No books or audit needed\. (File ITR-4 \(Sugam\) .+)$", "হিসাবের খাতা বা অডিট লাগবে না। $1"),
    # the ITR-4 sentence (biz-presumptive.js, biz-freelancer.js)
    (r"^File ITR-4 \(Sugam\) if your total income is up to " + _RS + r" and you have no short-term capital gains, no more than two house properties "
     + r"and no farming income over " + A + r" \(the " + _LNK + r"ITR form finder(</a>) checks the other bars\); otherwise ITR-3, (.+)\.$",
     "আপনার মোট আয় $1 পর্যন্ত হলে, কোনো স্বল্পমেয়াদি মূলধনী লাভ না থাকলে, দুটির বেশি বাড়ি না থাকলে আর কৃষি আয় $2-এর বেশি না হলে, "
     "ITR-4 (সুগম) জমা দিন (বাকি শর্ত $3ITR ফর্ম খোঁজার টুল$4 যাচাই করে); নইলে ITR-3, $5।"),
    (r"^Turnover over ₹20 lakh: check whether you need GST registration with the " + _LNK + r"GST registration checker(</a>)\.$",
     "₹20 লাখের বেশি টার্নওভার: $1GST রেজিস্ট্রেশন যাচাই$2 দিয়ে দেখুন আপনার GST রেজিস্ট্রেশন লাগবে কি না।"),
    (r"^Turnover over ₹10 lakh: in Manipur, Mizoram, Nagaland and Tripura a business supplying services needs GST registration from ₹10 lakh; check with the "
     + _LNK + r"GST registration checker(</a>)\.$",
     "₹10 লাখের বেশি টার্নওভার: মণিপুর, মিজোরাম, নাগাল্যান্ড আর ত্রিপুরায় পরিষেবা দেওয়া ব্যবসার ₹10 লাখ থেকেই GST রেজিস্ট্রেশন লাগে; $1GST রেজিস্ট্রেশন যাচাই$2 দিয়ে দেখুন।"),
    (r"^My presumptive profit for (\d{4}-\d{2}) is " + A + r"\. My income tax: " + A + r" in the (new|old) regime\.$",
     "$1-এর জন্য আমার ধরে নেওয়া মুনাফা $2। আমার আয়কর: $4 ব্যবস্থায় $3।"),
    (r"^My income tax: " + A + r" in the (new|old) regime\.$", "আমার আয়কর: $2 ব্যবস্থায় $1।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "A shop, trading, a workshop, a food stall or contract work: choose Business. Your own trucks or tempos: choose Vehicles.":
        "দোকান, কেনাবেচা, কারখানা, খাবারের দোকান বা ঠিকাদারি কাজ: ব্যবসা বাছুন। আপনার নিজের ট্রাক বা টেম্পো: মালবাহী গাড়ি বাছুন।",
})
