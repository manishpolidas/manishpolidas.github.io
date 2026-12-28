"""Kashmiri page ks/presumptive-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_tax.py (the form), static/t/biz-presumptive.js with t/biz-common.js. E opens with words shared by the presumptive, senior citizen and home loan pages, first added with this page."""
import config as C

from tools.i18n.ks.ui import SHORT
from tools.i18n.rx import A, MON as _MON, LNK as _LNK, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="اندازٕ ٹیکس (presumptive tax) کیلکولیٹر",
    title=f"اندازٕ ٹیکس کیلکولیٹر: 44AD، 44ADA، 44AE، کٲشرِس منٛز، {Y} | {C.SITE_NAME}",
    desc="لۄکٕٹ کاروبار، پیشہٕ یا مال گاڑین ہٕنٛز آمدنی درج کٔرِو: 44AD، 44ADA یا 44AE منٛز مانِنہٕ آمُت مُنافع، دۄشوٕنی نظامن منٛز ٹیکس تہٕ اصل مُنافعس سٟتۍ مقابلہٕ۔",
    blurb="44AD، 44ADA یا 44AE منٛز مانِنہٕ آمُت مُنافع تہٕ دۄشوٕنی نظامن منٛز ٹیکس۔",
    h1="اندازٕ ٹیکس (presumptive tax) کیلکولیٹر",
    lede="لۄکٕٹ کاروبٲری، لِسٹس منٛز درج پیشہٕ ور تہٕ 10 تام مال گاڑین ہٕنٛدۍ مالِک ہیٚکن کھاتہٕ کتابہٕ تھاونہٕ بجاے پنٕنہِ آمدنی ہٕنٛدِس اَکِس مقرر حصس پؠٹھ ٹیکس بٔرِتھ۔ پنٕنۍ آمدنی درج کٔرِو تہٕ ؤچھِو قانون کوٗتاہ مُنافع مانان چھُ، دۄشوٕنی نظامن منٛز تُہُنٛد ٹیکس کوٗتاہ چھُ، تہٕ اصل مُنافع ظٲہِر کرنہٕ سٟتۍ لگہِ کیاہ کم ٹیکس۔",
    small=f"اَکِس فردس (individual) خٲطرٕ، ٹیکس ؤری {Y} ہٕنٛزِ آمدنی سٟتۍ۔ کاروبارُک نُقصان چھُنہٕ تنخواہِ منٛزٕ کم کرنہٕ آمُت۔ " + SHORT,
    secs=[("اندازٕ ٹیکس کِتھٕ پٲٹھۍ کٲم کران چھُ", [
        "کھاتہٕ کتابن پؠٹھٕ مُنافع کڈنہٕ بجاے چھِو توٚہۍ آمدنی ہُنٛد اَکھ مقرر حصہٕ مُنافع ظٲہِر کران: کاروبارس منٛز 6% یا 8%، پیشس منٛز 50%، یا پرٛتھ مال گاڑِ خٲطرٕ پرٛتھ رٮ۪تھ اَکھ مقرر رقم۔ خرچ تہٕ ڈیپریسی ایشن (depreciation) چھِ پہلے مانِتھ۔",
        "کاروبار: بینک، UPI یا کارڈ ذٔریعہٕ آمٕژِ رقمہِ ہُنٛد 6% تہٕ باقی (نقد) ہُنٛد 8%۔ حد ₹2 کروڑ، یا ₹3 کروڑ اگر نقد 5% یا کم آسہِ۔",
        "پیشہٕ (ڈاکٹر، وکیل، انجینئر، آرکیٹیکٹ، اکاؤنٹنٹ وغٲرٕ): آمدنی ہُنٛد 50%۔ حد ₹50 لَچھ، یا ₹75 لَچھ اگر نقد 5% یا کم آسہِ۔",
        "مال گاڑِ: 12,000 کِلو کھوتہٕ گۄب گاڑِ خٲطرٕ پرٛتھ ٹن پرٛتھ رٮ۪تھ ₹1,000، باقی پرٛتھ گاڑِ خٲطرٕ پرٛتھ رٮ۪تھ ₹7,500۔ ؤرِیس منٛز کُنہِ تہِ وِزِ گژھن نہٕ 10 کھوتہٕ زیادٕ آسٕنۍ۔",
        "یہِ مُنافع چھُ تُہٕنٛزِ تنخواہ تہٕ باقی آمدنی منٛز جمع گٔژِتھ سلیب شرحن پؠٹھ ٹیکس لایق۔ انکم ٹیکس ایکٹ، 2025 منٛز چھےٚ ترٛیٚشوٕے سکیمہٕ وۄنۍ سیکشن 58 منٛز۔"]),
          ("یاد تھٲوِو", [
        "کاروبار یا پیشس پؠٹھ اندازٕ ٹیکس وٲلۍ ہیٚکن پوٗرٕ اؠڈوانس ٹیکس 15 مارٕچ 2027 تام اَکہِ لٹہِ بٔرِتھ؛ مال گاڑین وٲلۍ چھِ ژٮ۪ن قسطن منٛز بَران۔",
        "مانِنہٕ آمتِس مُنافعس کھوتہٕ کم ظٲہِر کٔرِو تہٕ کُل آمدنی آسہِ بُنیٲدی چھوٗٹ کھوتہٕ زیادٕ، تیٚلہِ چھِ کھاتہٕ کتابہٕ تہٕ ٹیکس آڈٹ (tax audit) ضروری (سیکشن 58(3))۔",
        "کاروبٲری آمدنی سٟتۍ روزِو توٚہۍ نٔوِس نظامس منٛز، یَتھ تام نہٕ توٚہۍ وقتس پؠٹھ بوٚرمتِس رِٹَرنس منٛز پرون ژٲرِو؛ نٔوِس منٛز واپس یُن ہیٚکہِ صرف اَکہِ لٹہِ گٔژِتھ۔",
        "غٲر رہائشی (non-resident) ہیٚکن نہٕ کاروبار تہٕ پیشہٕ چہِ سکیم ہیٚتھ؛ LLP تہٕ کمپنیہٕ تہِ نہٕ۔"])])

W = {
    # presumptive: pieces of the result sentences
    "a presumptive profit": "اندازٕ مُنافع", "your actual profit": "تُہُنٛد اصل مُنافع",
    "not change your tax": "تُہُنٛد ٹیکس نہٕ بدلاوُن", "5% or less": "5% یا کم", "more than 5%": "5% کھوتہٕ زیادٕ",
    "business": "کاروبار", "profession": "پیشہٕ", "goods vehicles": "مال گاڑِ", ", salary": "، تنخواہ", ", other income": "، باقی آمدنی",
}

E = {
    # shared by the three pages
    "Tax with cess": "سیس سٟتۍ ٹیکس", "new regime": "نۆو نظام", "old regime": "پرون نظام",
    "Step": "قدم", "How": "کِتھٕ پٲٹھۍ", "Share": "حصہٕ", "All of it": "سورُے", "Advance tax": "اؠڈوانس ٹیکس",
    # presumptive-tax-calculator: the form (tools/business_tax.py)
    "Your work": "تُہُنٛد کٲم", "What you do": "توٚہۍ کیاہ کران چھِو",
    "Profession: doctors, lawyers, engineers, architects, accountants, technical consultants, interior decorators, IT professionals, film artists, company secretaries":
        "پیشہٕ: ڈاکٹر، وکیل، انجینئر، آرکیٹیکٹ، اکاؤنٹنٹ، تکنیکی کنسلٹنٹ، انٹیریئر ڈیکوریٹر، IT پروفیشنل، فِلم آرٹسٹ، کمپنی سیکریٹری",
    "Business": "کاروبار", "Profession": "پیشہٕ", "Vehicles": "گاڑِ",
    "Receipts for tax year 2026-27": "ٹیکس ؤری 2026-27 ہٕنٛز آمدنی",
    "Received by bank, UPI or card": "بینک، UPI یا کارڈ ذٔریعہٕ مِلمُت",
    "Bank transfers, UPI, cards and account-payee cheques, received in the year or by the return’s due date":
        "بینک ٹرانسفر، UPI، کارڈ تہٕ اکاؤنٹ پیئی چیک، ؤرِیس منٛز یا رِٹَرنہٕ کِس آخری تٲریخس تام مِلمُت",
    "Received in cash": "نقدٕ مِلمُت",
    "Cash, and cheques or drafts that aren’t account payee": "نقد، تہٕ چیک یا ڈرافٹ یِم اکاؤنٹ پیئی چھِ نہٕ",
    "Your goods vehicles": "تُہٕنٛز مال گاڑِ",
    "Trucks, tempos and other goods carriages you own, hire out or lease. Not taxis or buses.":
        "ٹرک، ٹیمپو تہٕ باقی مال گاڑِ یِم توٚہۍ مالِک چھِو، کرایہٕ پؠٹھ دِوان یا لیز کران۔ ٹیکسی یا بس نہٕ۔",
    "Vehicle": "گاڑِ", "Type": "قسم", "Weight": "وزن", "Profit taken": "ہیوٚتمُت مُنافع",
    "Gross vehicle weight on the registration certificate": "رجسٹریشن سرٹیفکیٹس پؠٹھ گاڑِ ہُنٛد کُل وزن",
    "Over 12,000 kg": "12,000 کِلو کھوتہٕ زیادٕ", "12,000 kg or less": "12,000 کِلو یا کم",
    "Gross vehicle weight in tonnes": "ٹنن منٛز گاڑِ ہُنٛد کُل وزن",
    "Heavy vehicles only, for example 16.2": "صرف گۄب گاڑِ، مثلاً 16.2",
    "Months you owned it in 2026-27": "2026-27 منٛز یِمن رٮ۪تن یہِ تُہٕنٛز ٲس",
    "A part of a month counts as a whole month": "رٮ۪تُک کیہہ حصہٕ تہِ چھُ پوٗرٕ رٮ۪تھ گٔنٛزرنہٕ یِوان",
    "Add a vehicle": "گاڑِ ژٕھنِو",
    "Your actual profit": "تُہُنٛد اصل مُنافع",
    "Profit from your books, if you keep them": "تُہٕنٛدٮ۪ن کھاتہٕ کتابن پؠٹھٕ مُنافع، اگر توٚہۍ تھاوان چھِو",
    "Receipts less real business expenses. A loss is a negative number. Leave blank if you don’t know":
        "آمدنی منٛزٕ اصل کاروبٲری خرچ کم کٔرِتھ۔ نُقصان چھُ منفی عدد۔ پتہٕ نہٕ آسہِ تیٚلہِ ترٛٲوِو خٲلی",
    "Your other income, deductions and tax paid": "تُہٕنٛز باقی آمدنی، کٹوتیہٕ تہٕ بوٚرمُت ٹیکس",
    "Salary for the year": "ؤرِیہِ ہٕنٛز تنخواہ",
    "Gross salary, before the standard deduction": "کُل تنخواہ، سٹینڈرڈ کٹوتی برونٛہہ",
    "Interest, rent after its 30% deduction, and the rest": "سوٗد، 30% کٹوتی پتہٕ کرایہٕ، تہٕ باقی",
    "Deductions, old regime only": "کٹوتیہٕ، صرف پرون نظام",
    "80C, 80D and the rest": "80C، 80D تہٕ باقی",
    "80C, 80D and the rest (now sections 123 to 154)": "80C، 80D تہٕ باقی (وۄنۍ سیکشن 123 پؠٹھٕ 154)",  # R62 section numbers: add-only
    "TDS and advance tax already paid": "پہلے بوٚرمُت TDS تہٕ اؠڈوانس ٹیکس",
    "From your AIS or Form 26AS": "تُہٕنٛدِ AIS یا Form 26AS پؠٹھٕ",
    "Do you need a tax audit?": "چھا تُہٕنٛدِ ٹیکس آڈٹ ضروری؟",
    # presumptive-tax-calculator: results (static/t/biz-presumptive.js, t/biz-common.js)
    "Add each goods vehicle: its type, its weight and the months you owned it in 2026-27.":
        "پرٛتھ مال گاڑِ ژٕھنِو: امیُک قسم، وزن تہٕ 2026-27 منٛز یِمن رٮ۪تن یہِ تُہٕنٛز ٲس۔",
    "Enter your turnover for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27 خٲطرٕ پنُن ٹرن اوور درج کٔرِو: یُس بینک، UPI یا کارڈ ذٔریعہٕ تہٕ نقدٕ آو۔",
    "Enter your fees for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27 خٲطرٕ پنٕنۍ فیس درج کٔرِو: یُس بینک، UPI یا کارڈ ذٔریعہٕ تہٕ نقدٕ آو۔",
    "Limit for presumptive tax": "اندازٕ ٹیکس: حد", "Presumptive profit": "ہیوٚتمُت مُنافع", "No turnover limit for goods vehicles": "مال گاڑین خٲطرٕ چھےٚ نہٕ کانٛہہ ٹرن اوور حد",
    "Up to 12 tonnes": "12 ٹن تام", "Up to 10 vehicles at any time.": "کُنہِ تہِ وِزِ 10 گاڑِ تام۔",
    "Not a heavy vehicle.": "گۄب گاڑِ نہٕ۔",
    "A vehicle of 12 tonnes or less gross weight is taken at ₹7,500 a month, so that is what is used.":
        "12 ٹن یا کم کُل وزنٕچ گاڑِ چھےٚ رٮ۪تھس ₹7,500 مانِنہٕ یِوان، امہِ کِنۍ چھُ سُے ورتاونہٕ آمُت۔",
    "A year has 12 months, so months above 12 are left out.": "ؤرِیس منٛز چھِ 12 رٮ۪تھ، امہِ کِنۍ چھِ 12 کھوتہٕ زیادٕ رٮ۪تھ ترٛاونہٕ آمٕتۍ۔",
    "Turnover": "ٹرن اوور", "Gross receipts": "کُل آمدنی",
    "6% of what came in by bank, UPI or card": "بینک، UPI یا کارڈ ذٔریعہٕ آمٕژِ رقمہِ ہُنٛد 6%",
    "8% of what came in cash": "نقدٕ آمٕژِ رقمہِ ہُنٛد 8%", "The two added together": "دۄشوٕنی جمع کٔرِتھ",
    "Presumptive tax isn’t open to you": "اندازٕ ٹیکس چھُنہٕ تُہٕنٛدِ خٲطرٕ کھلہٕ",
    "The schemes for a business or profession are for residents only; non-residents pay tax on actual profit from books.":
        "کاروبار یا پیشہٕ چہِ سکیمہٕ چھےٚ صرف رہائشیَن خٲطرٕ؛ غٲر رہائشی چھِ کھاتہٕ کتابن ہٕنٛدِس اصل مُنافعس پؠٹھ ٹیکس بَران۔",
    "Keep books instead.": "امہِ بجاے تھٲوِو کھاتہٕ کتابہٕ۔",
    "Your profit is what your accounts show. Check with a CA whether you also need a tax audit.":
        "تُہُنٛد مُنافع چھُ سُہ یُس تُہٕنٛدۍ کھاتہٕ ہاوان چھِ۔ CA یَس پرٛژھِو زِ تُہٕنٛدِ چھا ٹیکس آڈٹ تہِ ضروری۔",
    "Your profit is what your accounts show. A tax audit is needed if your turnover is over ₹1 crore, or ₹10 crore when cash receipts and payments are each 5% or less: check with the tax audit checker.":
        "تُہُنٛد مُنافع چھُ سُہ یُس تُہٕنٛدۍ کھاتہٕ ہاوان چھِ۔ ٹیکس آڈٹ چھُ ضروری اگر ٹرن اوور ₹1 کروڑ کھوتہٕ زیادٕ آسہِ، یا ₹10 کروڑ ییٚلہِ نقد آمدنی تہٕ اداییگی دۄشوٕنی 5% یا کم آسن: ٹیکس آڈٹ چیکرس سٟتۍ جانٛچِو۔",
    "Your profit is what your accounts show, and with receipts over ₹50 lakh you need a tax audit.":
        "تُہُنٛد مُنافع چھُ سُہ یُس تُہٕنٛدۍ کھاتہٕ ہاوان چھِ، تہٕ ₹50 لَچھ کھوتہٕ زیادٕ آمدنی سٟتۍ چھُ تُہٕنٛدِ ٹیکس آڈٹ ضروری۔",
    "Enter your actual profit to see the tax on it.": "اصل مُنافعس پؠٹھ ٹیکس وُچھنہٕ خٲطرٕ درج کٔرِو پنُن اصل مُنافع۔",
    "TDS and advance tax paid": "بوٚرمُت TDS تہٕ اؠڈوانس ٹیکس", "Advance tax still to pay": "وُنہِ بَرُن اؠڈوانس ٹیکس",
    "Tax still to pay, no advance tax needed": "وُنہِ بَرُن ٹیکس، اؠڈوانس ٹیکس ضروری نہٕ",
    "Less TDS and advance tax paid": "بوٚرمُت TDS تہٕ اؠڈوانس ٹیکس کم کٔرِتھ",
    "Advance tax to pay": "بَرُن اؠڈوانس ٹیکس", "Left to pay with your return": "رِٹَرنس سٟتۍ بَرُن باقی",
    "Was due by 15 March 2027 on presumptive tax; a shortfall can cost interest": "اندازٕ ٹیکسس پؠٹھ اوس 15 مارٕچ 2027 تام واجِب؛ کمی پؠٹھ ہیٚکہِ سوٗد لگِتھ",
    "All by 15 March 2027 on presumptive tax": "اندازٕ ٹیکسس پؠٹھ سورُے 15 مارٕچ 2027 تام",
    "15%, 45%, 75% and 100% by 15 June, September, December and March": "15 جوٗن، ستمبر، دسمبر تہٕ مارٕچ تام 15%، 45%، 75% تہٕ 100%",
    "Under ₹10,000, so no advance tax": "₹10,000 کھوتہٕ کم، امہِ کِنۍ اؠڈوانس ٹیکس نہٕ",
    "TDS is more than the tax": "TDS چھُ ٹیکسہٕ کھوتہٕ زیادٕ",
    "The old regime costs less.": "پرٲنِس نظامس منٛز چھُ کم ٹیکس۔",
    "With business income you are in the new regime unless you choose the old regime in a return filed by its due date (Form 10-IEA under the old rules; the choice is now made in the return itself), and you can come back to the new regime only once.":
        "کاروبٲری آمدنی سٟتۍ چھِو توٚہۍ نٔوِس نظامس منٛز، یَتھ تام نہٕ توٚہۍ آخری تٲریخ تام فائل کٔرمتِس رِٹَرنس منٛز پرون نظام ژٲرِو (پرٲنٮ۪ن قاعدن منٛز Form 10-IEA؛ وۄنۍ چھُ انتخاب رِٹَرنس منٛزٕے کرنہٕ یِوان)، تہٕ نٔوِس نظامس منٛز ہیٚکِو صرف اَکہِ لٹہِ واپس یِتھ۔",
    "Advance tax paid late costs 1% interest; after 31 March it runs at 1% a month until you pay.":
        "دیرِ سان بوٚرمتِس اؠڈوانس ٹیکسس پؠٹھ چھُ 1% سوٗد؛ 31 مارٕچ پتہٕ چھُ رٮ۪تھس 1% لگان یَتھ تام توٚہۍ بَرِو۔",
}

P = [
    # presumptive-tax-calculator: goods vehicles
    (r"^Vehicle (\d+)$", "گاڑِ $1"),
    (r"^Vehicle (\d+), heavy$", "گاڑِ $1، گۄب"),
    (r"^Vehicle (\d+), heavy, ([\d.]+) tonnes$", "گاڑِ $1، گۄب، $2 ٹن"),
    (r"^Vehicle (\d+), not heavy$", "گاڑِ $1، گۄب نہٕ"),
    (r"^([\d.]+) tonnes$", "$1 ٹن"),
    (r"^₹1,000 × ([\d.]+) tonnes × (\d+) (months?)$", "₹1,000 × $1 ٹن × $2 $3"),
    (r"^₹7,500 × (\d+) (months?)$", "₹7,500 × $1 $2"),
    (r"^Enter the months you owned vehicle (\d+) in (\d{4}-\d{2})\.$", "$2 منٛز یِمن رٮ۪تن گاڑِ $1 تُہٕنٛز ٲس، سۄ کٔرِو درج۔"),
    (r"^Enter the gross vehicle weight of vehicle (\d+) in tonnes\.$", "گاڑِ $1 ہُنٛد کُل وزن ٹنن منٛز درج کٔرِو۔"),
    (r"^The scheme is only for those who own 10 or fewer at every point in the year\. These (\d+) vehicles are fine if you never had more than 10 together\.$",
     "سکیم چھےٚ صرف تِمن خٲطرٕ یِہُنٛد ؤرِیس منٛز پرٛتھ وِزِ 10 یا کم گاڑِ آسن۔ یِم $1 گاڑِ چھےٚ ٹھیک اگر توٚہۍ کُنہِ تہِ وِزِ 10 کھوتہٕ زیادٕ اَکہِ وَٹہٕ آسہِ نہٕ۔"),
    (r"^(.+\.) (A year has 12 months, so months above 12 are left out\.)$", "$1 $2"),
    (r"^You listed (\d+) goods vehicles\. The scheme is only for those who own 10 or fewer at any time in the year, so it isn’t open if you had more than 10 together\.$",
     "توٚہۍ کٔر $1 مال گاڑِ درج۔ سکیم چھےٚ صرف تِمن خٲطرٕ یِہُنٛد ؤرِیس منٛز کُنہِ تہِ وِزِ 10 یا کم گاڑِ آسن، امہِ کِنۍ چھےٚ نہٕ یہِ کھلہٕ اگر تُہٕنٛدۍ 10 کھوتہٕ زیادٕ اَکہِ وَٹہٕ ٲسۍ۔"),
    # presumptive-tax-calculator: business and profession
    (r"^Cash is ([\d.]+%) of it, (5% or less|more than 5%), so the limit is " + _RS + r"$", "نقد چھُ امیُک $1، $2، امہِ کِنۍ چھےٚ حد $3"),
    (r"^(\d+%) × " + A + r"$", "$1 × $2"),
    (r"^50% of " + A + r"$", "$1 ہُنٛد 50%"),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit\.$", "تُہُنٛد $1 ٹرن اوور چھُ $2 حدِ کھوتہٕ زیادٕ۔"),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "تُہُنٛد $1 ٹرن اوور چھُ $2 حدِ کھوتہٕ زیادٕ، یۄس امہِ کِنۍ لاگوٗ چھےٚ کیازِ 5% کھوتہٕ زیادٕ آو نقدٕ۔"),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit\.$", "تُہٕنٛز $1 آمدنی چھےٚ $2 حدِ کھوتہٕ زیادٕ۔"),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "تُہٕنٛز $1 آمدنی چھےٚ $2 حدِ کھوتہٕ زیادٕ، یۄس امہِ کِنۍ لاگوٗ چھےٚ کیازِ 5% کھوتہٕ زیادٕ آو نقدٕ۔"),
    (r"^Presumptive tax isn’t open to me for (\d{4}-\d{2})\.$", "$1 خٲطرٕ چھُنہٕ اندازٕ ٹیکس میٲنِس خٲطرٕ کھلہٕ۔"),
    (r"^Your tax: <em>" + A + r"</em>$", "تُہُنٛد ٹیکس: <em>$1</em>"),
    (r"^Your tax: " + A + r"$", "تُہُنٛد ٹیکس: $1"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", in the (new|old) regime, which costs " + A + r" less than the (new|old) regime\.$",
     "$2 ہٕنٛدِس $1س پؠٹھ، $3 نظامس منٛز، یُس $5 نظامس کھوتہٕ $4 کم چھُ۔"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", the same in both regimes\.$", "$2 ہٕنٛدِس $1س پؠٹھ، دۄشوٕنی نظامن منٛز برابر۔"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r"\. No tax in either regime\.$", "$2 ہٕنٛدِس $1س پؠٹھ۔ کُنہِ تہِ نظامس منٛز ٹیکس نہٕ۔"),
    (r"^Tax, (new|old) regime$", "ٹیکس، $1 نظام"),
    (r"^Tax in the (new|old) regime$", "$1 نظامس منٛز ٹیکس"),
    (r"^Your (business|profession|goods vehicles) profit(, salary|)(, other income|) at slab rates$", "تُہُنٛد $1 مُنافع$2$3 سلیب شرحن پؠٹھ"),
    (r"^Your books show less: " + A + r"\.$", "تُہٕنٛدۍ کھاتہٕ چھِ کم ہاوان: $1۔"),
    (r"^cut your tax by " + A + r"$", "تُہُنٛد ٹیکس $1 کم کران"),
    (r"^you would have to keep books and get a tax audit, since your total income of " + A + r" is above the " + A
     + r" basic exemption \(section 58\(3\)\)$",
     "توٚہۍ پیٚیہِ کھاتہٕ کتابہٕ تھاوٕنۍ تہٕ ٹیکس آڈٹ کرُن، کیازِ تُہٕنٛز کُل آمدنی $1 چھےٚ $2 بُنیٲدی چھوٗٹ کھوتہٕ زیادٕ (سیکشن 58(3))"),
    (r"^you would have to keep books; no audit, since your total income stays within the " + A + r" basic exemption$",
     "توٚہۍ پیٚیہِ کھاتہٕ کتابہٕ تھاوٕنۍ؛ آڈٹ نہٕ، کیازِ تُہٕنٛز کُل آمدنی چھےٚ $1 بُنیٲدی چھوٗٹ اَندر"),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\. If you used the scheme in any of the last five years, you also couldn’t use it for the next five\.$",
     "$1 بجاے یہِ ظٲہِر کرنہٕ سٟتۍ گژھہِ $2، مگر $3۔ اگر توٚہۍ پتمٮ۪ن پانٛژن ؤرِیَن منٛزٕ کُنہِ ؤرِیہِ سکیم ورتٲو، تیٚلہِ ہیٚکِو نہٕ یِنہٕ وٲلٮ۪ن پانٛژن ؤرِیَن تہِ ورتٲوِتھ۔"),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\.$", "$1 بجاے یہِ ظٲہِر کرنہٕ سٟتۍ گژھہِ $2، مگر $3۔"),
    (r"^Your books show more: " + A + r"\.$", "تُہٕنٛدۍ کھاتہٕ چھِ زیادٕ ہاوان: $1۔"),
    (r"^The scheme takes " + A + r" as your profit whatever you actually earn; you may declare more if you choose\.$",
     "سکیم چھےٚ $1 تُہُنٛد مُنافع مانان، توٚہۍ کمٲوِو یوٗت تہِ؛ توٚہۍ ہیٚکِو چاہِو تیٚلہِ زیادٕ ظٲہِر کٔرِتھ۔"),
    (r"^By (\d{1,2} " + _MON + r" \d{4}): (.+?), " + A + r"$", "$1 تام: $2، $3"),
    (r"^By (\d{1,2} " + _MON + r" \d{4})$", "$1 تام"),
    (r"^(\d+%) in all$", "کُل $1"),
    (r"^by (\d{1,2} " + _MON + r" \d{4})$", "$1 تام"),
    (r"^late: the due date has passed, and a late return is possible until (\d{1,2} " + _MON + r" \d{4}), with a fee of ₹1,000, or ₹5,000 if your income is over ₹5 lakh$",
     "دیر: آخری تٲریخ گیہٕ گُزرِتھ، تہٕ دیرِ سان رِٹَرن ہیٚکہِ $1 تام بَرنہٕ یِتھ، ₹1,000 فیس سٟتۍ، یا ₹5,000 اگر تُہٕنٛز آمدنی ₹5 لَچھ کھوتہٕ زیادٕ آسہِ"),
    (r"^No books or audit needed, as long as you declare at least " + A + r"\. (File ITR-4 \(Sugam\) .+)$",
     "کھاتہٕ کتابہٕ یا آڈٹ ضروری نہٕ، یَتھ تام توٚہۍ کم از کم $1 ظٲہِر کٔرِو۔ $2"),
    (r"^No books or audit needed\. (File ITR-4 \(Sugam\) .+)$", "کھاتہٕ کتابہٕ یا آڈٹ ضروری نہٕ۔ $1"),
    # the ITR-4 sentence (biz-presumptive.js, biz-freelancer.js)
    (r"^File ITR-4 \(Sugam\) if your total income is up to " + _RS + r" and you have no short-term capital gains, no more than two house properties "
     + r"and no farming income over " + A + r" \(the " + _LNK + r"ITR form finder(</a>) checks the other bars\); otherwise ITR-3, (.+)\.$",
     "ITR-4 (Sugam) بَرِو اگر تُہٕنٛز کُل آمدنی $1 تام آسہِ تہٕ تُہٕنٛدۍ کانٛہہ شارٹ ٹرم کیپٹل گین نہٕ آسن، زٕ کھوتہٕ زیادٕ گرٕ جایداد نہٕ، تہٕ $2 کھوتہٕ زیادٕ زرٲعتی آمدنی نہٕ ($3ITR فارم فائنڈر$4 چھُ باقی شرطہٕ جانٛچان)؛ نتہٕ ITR-3، $5۔"),
    (r"^Turnover over ₹20 lakh: check whether you need GST registration with the " + _LNK + r"GST registration checker(</a>)\.$",
     "₹20 لَچھ کھوتہٕ زیادٕ ٹرن اوور: $1GST رجسٹریشن چیکرس$2 سٟتۍ جانٛچِو زِ تُہٕنٛدِ چھا GST رجسٹریشن ضروری۔"),
    (r"^Turnover over ₹10 lakh: in Manipur, Mizoram, Nagaland and Tripura a business supplying services needs GST registration from ₹10 lakh; check with the "
     + _LNK + r"GST registration checker(</a>)\.$",
     "₹10 لَچھ کھوتہٕ زیادٕ ٹرن اوور: منی پور، میزورم، ناگالینڈ تہٕ تریپورہ منٛز چھےٚ خدمات دِنہٕ وٲلِس کاروبارس ₹10 لَچھ پؠٹھٕ GST رجسٹریشن ضروری؛ $1GST رجسٹریشن چیکرس$2 سٟتۍ جانٛچِو۔"),
    (r"^My presumptive profit for (\d{4}-\d{2}) is " + A + r"\. My income tax: " + A + r" in the (new|old) regime\.$",
     "$1 خٲطرٕ میٲنۍ اندازٕ مُنافع چھُ $2۔ میٲنۍ انکم ٹیکس: $4 نظامس منٛز $3۔"),
    (r"^My income tax: " + A + r" in the (new|old) regime\.$", "میٲنۍ انکم ٹیکس: $2 نظامس منٛز $1۔"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "A shop, trading, a workshop, a food stall or contract work: choose Business. Your own trucks or tempos: choose Vehicles.":
        "دُکان، تِجارت، ورکشاپ، کھٮ۪نُک ٹھیلہٕ یا ٹھیکہٕ کٲم: کاروبار ژٲرِو۔ تُہٕنٛدۍ پننۍ ٹرک یا ٹیمپو: گاڑِ ژٲرِو۔",
})
