"""Urdu page hi/presumptive-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_tax.py (the form), static/t/biz-presumptive.js with t/biz-common.js. E opens with words shared by the presumptive, senior citizen and home loan pages, first added with this page."""
import config as C

from tools.i18n.ur.ui import SHORT
from tools.i18n.rx import A, MON as _MON, LNK as _LNK, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="تخمینی ٹیکس (presumptive tax) کیلکولیٹر",
    title=f"تخمینی ٹیکس کیلکولیٹر: 44AD، 44ADA، 44AE، اردو میں، {Y} | {C.SITE_NAME}",
    desc="چھوٹے کاروبار، پیشے یا مال بردار گاڑیوں کی وصولیاں درج کریں: 44AD، 44ADA یا 44AE میں مانا گیا منافع، دونوں نظاموں میں ٹیکس اور اصل منافع سے موازنہ۔",
    blurb="44AD، 44ADA یا 44AE میں مانا گیا منافع اور دونوں نظاموں میں ٹیکس۔",
    h1="تخمینی ٹیکس (presumptive tax) کیلکولیٹر",
    lede="چھوٹے کاروباری، فہرست شدہ پیشہ ور اور 10 تک مال بردار گاڑیوں کے مالک حساب کتاب کے کھاتے رکھنے کے بجائے اپنی وصولیوں کے ایک مقررہ حصے پر ٹیکس "
         "ادا کر سکتے ہیں۔ اپنی وصولیاں درج کریں اور دیکھیں کہ قانون کتنا منافع مانتا ہے، دونوں نظاموں میں آپ کا ٹیکس کتنا ہے، اور "
         "کیا اصل منافع ظاہر کرنے میں کم ٹیکس لگے گا۔",
    small=f"ایک فرد (individual) کے لیے، ٹیکس سال {Y} کی وصولیوں کے ساتھ۔ کاروبار کا نقصان تنخواہ سے نہیں گھٹایا گیا ہے۔ " + SHORT,
    secs=[("تخمینی ٹیکس کیسے کام کرتا ہے", [
        "کھاتوں سے منافع نکالنے کے بجائے آپ وصولیوں کا ایک مقررہ حصہ منافع ظاہر کرتے ہیں: کاروبار میں 6% یا 8%، پیشے میں 50%، "
        "یا ہر مال بردار گاڑی کے لیے ہر مہینے ایک مقررہ رقم۔ اخراجات اور فرسودگی (depreciation) پہلے ہی مانے ہوئے ہیں۔",
        "کاروبار: بینک، UPI یا کارڈ سے آئی رقم کا 6% اور باقی (نقد) کا 8%۔ حد ₹2 کروڑ، یا ₹3 کروڑ اگر نقد 5% یا کم ہو۔",
        "پیشہ (ڈاکٹر، وکیل، انجینئر، آرکیٹیکٹ، اکاؤنٹنٹ وغیرہ): وصولیوں کا 50%۔ حد ₹50 لاکھ، یا ₹75 لاکھ اگر نقد 5% یا کم ہو۔",
        "مال بردار گاڑیاں: 12,000 کلو سے بھاری گاڑی کے لیے ہر ٹن ہر مہینے ₹1,000، باقی ہر گاڑی کے لیے ہر مہینے ₹7,500۔ سال میں کبھی بھی 10 سے زیادہ نہ ہوں۔",
        "یہ منافع آپ کی تنخواہ اور دیگر آمدنی میں جڑ کر سلیب شرحوں پر قابلِ ٹیکس ہے۔ انکم ٹیکس ایکٹ، 2025 میں تینوں اسکیمیں اب دفعہ 58 میں ہیں۔"]),
          ("دھیان رکھیں", [
        "کاروبار یا پیشے پر تخمینی ٹیکس والے پورا پیشگی ٹیکس 15 مارچ 2027 تک ایک بار میں ادا کر سکتے ہیں؛ مال بردار گاڑیوں والے چار قسطوں میں ادا کرتے ہیں۔",
        "مانے گئے منافع سے کم ظاہر کریں اور کل آمدنی بنیادی چھوٹ سے اوپر ہو، تو کھاتے رکھنا اور ٹیکس آڈٹ (tax audit) ضروری ہے (دفعہ 58(3))۔",
        "کاروبار کی آمدنی کے ساتھ آپ نئے نظام میں رہتے ہیں، جب تک وقت پر بھرے ریٹرن میں پرانا نظام نہ چنیں؛ نئے نظام میں لوٹنا صرف ایک بار ہو سکتا ہے۔",
        "غیر مقیم (non-resident) افراد کاروبار اور پیشے کی اسکیم نہیں لے سکتے؛ LLP اور کمپنیاں بھی نہیں۔"])])

W = {
    # presumptive: pieces of the result sentences
    "a presumptive profit": "تخمینی منافع", "your actual profit": "اصل منافع",
    "not change your tax": "آپ کا ٹیکس نہیں بدلے گا", "5% or less": "5% یا کم", "more than 5%": "5% سے زیادہ",
    "business": "کاروبار", "profession": "پیشے", "goods vehicles": "مال بردار گاڑیوں", ", salary": "، تنخواہ", ", other income": "، دیگر آمدنی",
}

E = {
    # shared by the three pages
    "Tax with cess": "سیس (cess) سمیت ٹیکس", "new regime": "نیا نظام", "old regime": "پرانا نظام",
    "Step": "قدم", "How": "کیسے", "Share": "حصہ", "All of it": "پورا", "Advance tax": "پیشگی ٹیکس",
    # presumptive-tax-calculator: the form (tools/business_tax.py)
    "Your work": "آپ کا کام", "What you do": "آپ کیا کرتے ہیں",
    "Profession: doctors, lawyers, engineers, architects, accountants, technical consultants, interior decorators, IT professionals, film artists, company secretaries":
        "پیشہ: ڈاکٹر، وکیل، انجینئر، آرکیٹیکٹ، اکاؤنٹنٹ، تکنیکی مشیر، انٹیریئر ڈیکوریٹر، IT پیشہ ور، فلمی فنکار، کمپنی سیکریٹری",
    "Business": "کاروبار", "Profession": "پیشہ", "Vehicles": "مال بردار گاڑیاں",
    "Receipts for tax year 2026-27": "ٹیکس سال 2026-27 کی وصولیاں",
    "Received by bank, UPI or card": "بینک، UPI یا کارڈ سے ملا",
    "Bank transfers, UPI, cards and account-payee cheques, received in the year or by the return’s due date":
        "بینک ٹرانسفر، UPI، کارڈ اور اکاؤنٹ پیئی چیک، جو سال میں یا ریٹرن کی آخری تاریخ تک ملے",
    "Received in cash": "نقد ملا",
    "Cash, and cheques or drafts that aren’t account payee": "نقد، اور ایسے چیک یا ڈرافٹ جو اکاؤنٹ پیئی نہیں ہیں",
    "Your goods vehicles": "آپ کی مال بردار گاڑیاں",
    "Trucks, tempos and other goods carriages you own, hire out or lease. Not taxis or buses.":
        "ٹرک، ٹیمپو اور دیگر مال بردار گاڑیاں جو آپ کی ہیں، یا جنہیں آپ کرائے یا لیز پر دیتے ہیں۔ ٹیکسی یا بسیں نہیں۔",
    "Vehicle": "گاڑی", "Type": "قسم", "Weight": "وزن", "Profit taken": "مانا گیا منافع",
    "Gross vehicle weight on the registration certificate": "رجسٹریشن سرٹیفکیٹ (RC) پر لکھا کل گاڑی کا وزن",
    "Over 12,000 kg": "12,000 کلو سے زیادہ", "12,000 kg or less": "12,000 کلو یا کم",
    "Gross vehicle weight in tonnes": "کل گاڑی کا وزن، ٹن میں",
    "Heavy vehicles only, for example 16.2": "صرف بھاری گاڑیوں کے لیے، جیسے 16.2",
    "Months you owned it in 2026-27": "2026-27 میں کتنے مہینے یہ آپ کی رہی",
    "A part of a month counts as a whole month": "مہینے کا کچھ حصہ بھی پورا مہینہ گنا جاتا ہے",
    "Add a vehicle": "گاڑی شامل کریں",
    "Your actual profit": "آپ کا اصل منافع",
    "Profit from your books, if you keep them": "آپ کے کھاتوں سے منافع، اگر آپ رکھتے ہیں",
    "Receipts less real business expenses. A loss is a negative number. Leave blank if you don’t know":
        "وصولیاں منہا اصل کاروباری اخراجات۔ نقصان منفی میں درج کریں۔ معلوم نہ ہو تو خالی چھوڑیں",
    "Your other income, deductions and tax paid": "آپ کی دیگر آمدنی، کٹوتیاں اور ادا کیا ہوا ٹیکس",
    "Salary for the year": "سال کی تنخواہ",
    "Gross salary, before the standard deduction": "کل تنخواہ، معیاری کٹوتی سے پہلے",
    "Interest, rent after its 30% deduction, and the rest": "سود، 30% کٹوتی کے بعد کرایہ، اور باقی",
    "Deductions, old regime only": "کٹوتیاں، صرف پرانا نظام",
    "80C, 80D and the rest": "80C، 80D اور باقی",
    "80C, 80D and the rest (now sections 123 to 154)": "80C، 80D اور باقی (اب دفعہ 123 سے 154)",  # R62 section numbers: add-only
    "TDS and advance tax already paid": "پہلے ہی ادا کیا TDS اور پیشگی ٹیکس",
    "From your AIS or Form 26AS": "اپنے AIS یا Form 26AS سے",
    "Do you need a tax audit?": "کیا آپ کو ٹیکس آڈٹ (tax audit) چاہیے؟",
    # presumptive-tax-calculator: results (static/t/biz-presumptive.js, t/biz-common.js)
    "Add each goods vehicle: its type, its weight and the months you owned it in 2026-27.":
        "ہر مال بردار گاڑی شامل کریں: اس کی قسم، اس کا وزن اور 2026-27 میں کتنے مہینے وہ آپ کی رہی۔",
    "Enter your turnover for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27 کا اپنا ٹرن اوور درج کریں: بینک، UPI یا کارڈ سے کتنا آیا، اور نقد کتنا۔",
    "Enter your fees for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27 کی اپنی فیس درج کریں: بینک، UPI یا کارڈ سے کتنی آئی، اور نقد کتنی۔",
    "Limit for presumptive tax": "تخمینی ٹیکس: حد", "Presumptive profit": "مانا گیا منافع", "No turnover limit for goods vehicles": "مال بردار گاڑیوں کے لیے ٹرن اوور کی کوئی حد نہیں",
    "Up to 12 tonnes": "12 ٹن تک", "Up to 10 vehicles at any time.": "کسی بھی وقت 10 گاڑیوں تک۔",
    "Not a heavy vehicle.": "بھاری گاڑی نہیں۔",
    "A vehicle of 12 tonnes or less gross weight is taken at ₹7,500 a month, so that is what is used.":
        "12 ٹن یا کم کل وزن والی گاڑی ہر مہینے ₹7,500 پر مانی جاتی ہے، اس لیے وہی لیا گیا ہے۔",
    "A year has 12 months, so months above 12 are left out.": "سال میں 12 مہینے ہوتے ہیں، اس لیے 12 سے اوپر کے مہینے چھوڑ دیے گئے ہیں۔",
    "Turnover": "ٹرن اوور", "Gross receipts": "کل وصولیاں",
    "6% of what came in by bank, UPI or card": "بینک، UPI یا کارڈ سے آئی رقم کا 6%",
    "8% of what came in cash": "نقد آئی رقم کا 8%", "The two added together": "دونوں کا جوڑ",
    "Presumptive tax isn’t open to you": "تخمینی ٹیکس (presumptive tax) آپ کے لیے دستیاب نہیں",
    "The schemes for a business or profession are for residents only; non-residents pay tax on actual profit from books.":
        "کاروبار یا پیشے کی اسکیمیں صرف مقیم افراد کے لیے ہیں؛ غیر مقیم کھاتوں کے اصل منافع پر ٹیکس دیتے ہیں۔",
    "Keep books instead.": "اس کے بجائے کھاتے رکھیں۔",
    "Your profit is what your accounts show. Check with a CA whether you also need a tax audit.":
        "آپ کا منافع وہی ہے جو آپ کے کھاتے دکھاتے ہیں۔ کسی CA سے پوچھیں کہ کیا آپ کو ٹیکس آڈٹ (tax audit) بھی چاہیے۔",
    "Your profit is what your accounts show. A tax audit is needed if your turnover is over ₹1 crore, or ₹10 crore when cash receipts and payments are each 5% or less: check with the tax audit checker.":
        "آپ کا منافع وہی ہے جو آپ کے کھاتے دکھاتے ہیں۔ ٹرن اوور ₹1 کروڑ سے زیادہ ہو تو ٹیکس آڈٹ (tax audit) ضروری ہے، یا ₹10 کروڑ سے زیادہ، "
        "اگر نقد وصولیاں اور نقد ادائیگیاں دونوں 5% یا کم ہوں: ٹیکس آڈٹ کی جانچ سے دیکھیں۔",
    "Your profit is what your accounts show, and with receipts over ₹50 lakh you need a tax audit.":
        "آپ کا منافع وہی ہے جو آپ کے کھاتے دکھاتے ہیں، اور ₹50 لاکھ سے زیادہ وصولیوں پر ٹیکس آڈٹ (tax audit) ضروری ہے۔",
    "Enter your actual profit to see the tax on it.": "اس پر ٹیکس دیکھنے کے لیے اپنا اصل منافع درج کریں۔",
    "TDS and advance tax paid": "ادا کیا ہوا TDS اور پیشگی ٹیکس", "Advance tax still to pay": "ابھی ادا کرنا باقی پیشگی ٹیکس",
    "Tax still to pay, no advance tax needed": "ادا کرنا باقی ٹیکس، پیشگی ٹیکس کی ضرورت نہیں",
    "Less TDS and advance tax paid": "منہا: ادا کیا ہوا TDS اور پیشگی ٹیکس",
    "Advance tax to pay": "ادا کرنے والا پیشگی ٹیکس", "Left to pay with your return": "ریٹرن کے ساتھ ادا کرنا باقی",
    "Was due by 15 March 2027 on presumptive tax; a shortfall can cost interest": "تخمینی ٹیکس پر یہ 15 مارچ 2027 تک واجب تھا؛ کمی پر سود لگ سکتا ہے",
    "All by 15 March 2027 on presumptive tax": "تخمینی ٹیکس پر پورا 15 مارچ 2027 تک",
    "15%, 45%, 75% and 100% by 15 June, September, December and March": "15 جون، ستمبر، دسمبر اور مارچ تک 15%، 45%، 75% اور 100%",
    "Under ₹10,000, so no advance tax": "₹10,000 سے کم، اس لیے پیشگی ٹیکس نہیں",
    "TDS is more than the tax": "TDS ٹیکس سے زیادہ ہے",
    "The old regime costs less.": "پرانا نظام سستا ہے۔",
    "With business income you are in the new regime unless you choose the old regime in a return filed by its due date (Form 10-IEA under the old rules; the choice is now made in the return itself), and you can come back to the new regime only once.":
        "کاروبار کی آمدنی کے ساتھ آپ نئے نظام میں رہتے ہیں، جب تک آخری تاریخ تک بھرے ریٹرن میں پرانا نظام نہ چنیں (پرانے قواعد میں Form 10-IEA؛ "
        "اب یہ انتخاب ریٹرن میں ہی ہوتا ہے)، اور نئے نظام میں آپ صرف ایک بار لوٹ سکتے ہیں۔",
    "Advance tax paid late costs 1% interest; after 31 March it runs at 1% a month until you pay.":
        "تاخیر سے ادا کیے پیشگی ٹیکس پر 1% سود لگتا ہے؛ 31 مارچ کے بعد ادائیگی تک ہر مہینے 1% لگتا ہے۔",
}

P = [
    # presumptive-tax-calculator: goods vehicles
    (r"^Vehicle (\d+)$", "گاڑی $1"),
    (r"^Vehicle (\d+), heavy$", "گاڑی $1، بھاری"),
    (r"^Vehicle (\d+), heavy, ([\d.]+) tonnes$", "گاڑی $1، بھاری، $2 ٹن"),
    (r"^Vehicle (\d+), not heavy$", "گاڑی $1، بھاری نہیں"),
    (r"^([\d.]+) tonnes$", "$1 ٹن"),
    (r"^₹1,000 × ([\d.]+) tonnes × (\d+) (months?)$", "₹1,000 × $1 ٹن × $2 $3"),
    (r"^₹7,500 × (\d+) (months?)$", "₹7,500 × $1 $2"),
    (r"^Enter the months you owned vehicle (\d+) in (\d{4}-\d{2})\.$", "گاڑی $1 $2 میں کتنے مہینے آپ کی رہی، وہ درج کریں۔"),
    (r"^Enter the gross vehicle weight of vehicle (\d+) in tonnes\.$", "گاڑی $1 کا کل وزن ٹن میں درج کریں۔"),
    (r"^The scheme is only for those who own 10 or fewer at every point in the year\. These (\d+) vehicles are fine if you never had more than 10 together\.$",
     "یہ اسکیم صرف ان کے لیے ہے جن کے پاس سال میں ہر وقت 10 یا کم گاڑیاں ہوں۔ یہ $1 گاڑیاں ٹھیک ہیں، اگر ایک ساتھ کبھی 10 سے زیادہ نہیں رہیں۔"),
    (r"^(.+\.) (A year has 12 months, so months above 12 are left out\.)$", "$1 $2"),
    (r"^You listed (\d+) goods vehicles\. The scheme is only for those who own 10 or fewer at any time in the year, so it isn’t open if you had more than 10 together\.$",
     "آپ نے $1 مال بردار گاڑیاں لکھیں۔ یہ اسکیم صرف ان کے لیے ہے جن کے پاس سال میں کسی بھی وقت 10 یا کم گاڑیاں ہوں، اس لیے ایک ساتھ 10 سے زیادہ رہیں تو یہ دستیاب نہیں۔"),
    # presumptive-tax-calculator: business and profession
    (r"^Cash is ([\d.]+%) of it, (5% or less|more than 5%), so the limit is " + _RS + r"$", "اس میں نقد $1 ہے، $2، اس لیے حد $3 ہے"),
    (r"^(\d+%) × " + A + r"$", "$1 × $2"),
    (r"^50% of " + A + r"$", "$1 کا 50%"),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit\.$", "آپ کا ٹرن اوور $1 ہے، جو $2 کی حد سے زیادہ ہے۔"),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "آپ کا ٹرن اوور $1 ہے، جو $2 کی حد سے زیادہ ہے؛ یہ حد اس لیے لاگو ہے کیونکہ 5% سے زیادہ رقم نقد آئی۔"),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit\.$", "آپ کی وصولیاں $1 ہیں، جو $2 کی حد سے زیادہ ہیں۔"),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "آپ کی وصولیاں $1 ہیں، جو $2 کی حد سے زیادہ ہیں؛ یہ حد اس لیے لاگو ہے کیونکہ 5% سے زیادہ رقم نقد آئی۔"),
    (r"^Presumptive tax isn’t open to me for (\d{4}-\d{2})\.$", "$1 کے لیے تخمینی ٹیکس (presumptive tax) میرے لیے دستیاب نہیں۔"),
    (r"^Your tax: <em>" + A + r"</em>$", "آپ کا ٹیکس: <em>$1</em>"),
    (r"^Your tax: " + A + r"$", "آپ کا ٹیکس: $1"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", in the (new|old) regime, which costs " + A + r" less than the (new|old) regime\.$",
     "$1 $2 پر؛ $3 نظام، جو $4 سستا ہے (بمقابلہ $5 نظام)۔"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", the same in both regimes\.$", "$1 $2 پر، دونوں نظاموں میں برابر۔"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r"\. No tax in either regime\.$", "$1 $2 پر۔ کسی بھی نظام میں ٹیکس نہیں۔"),
    (r"^Tax, (new|old) regime$", "ٹیکس، $1 نظام"),
    (r"^Tax in the (new|old) regime$", "ٹیکس ($1 نظام)"),
    (r"^Your (business|profession|goods vehicles) profit(, salary|)(, other income|) at slab rates$", "آپ کے $1 کا منافع$2$3، سلیب شرحوں پر"),
    (r"^Your books show less: " + A + r"\.$", "آپ کے کھاتے کم دکھاتے ہیں: $1۔"),
    (r"^cut your tax by " + A + r"$", "آپ کا ٹیکس $1 گھٹ جائے گا"),
    (r"^you would have to keep books and get a tax audit, since your total income of " + A + r" is above the " + A
     + r" basic exemption \(section 58\(3\)\)$",
     "آپ کو کھاتے رکھنے ہوں گے اور ٹیکس آڈٹ (tax audit) کرانا ہوگا، کیونکہ آپ کی کل آمدنی $1 ہے، جو $2 کی بنیادی چھوٹ سے زیادہ ہے (دفعہ 58(3))"),
    (r"^you would have to keep books; no audit, since your total income stays within the " + A + r" basic exemption$",
     "آپ کو کھاتے رکھنے ہوں گے؛ آڈٹ نہیں، کیونکہ آپ کی کل آمدنی $1 کی بنیادی چھوٹ کے اندر ہے"),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\. If you used the scheme in any of the last five years, you also couldn’t use it for the next five\.$",
     "$1 کی جگہ یہ ظاہر کرنے سے $2، لیکن $3۔ اگر آپ نے پچھلے پانچ سالوں میں کسی سال یہ اسکیم لی تھی، تو اگلے پانچ سال بھی اسے نہیں لے سکیں گے۔"),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\.$", "$1 کی جگہ یہ ظاہر کرنے سے $2، لیکن $3۔"),
    (r"^Your books show more: " + A + r"\.$", "آپ کے کھاتے زیادہ دکھاتے ہیں: $1۔"),
    (r"^The scheme takes " + A + r" as your profit whatever you actually earn; you may declare more if you choose\.$",
     "آپ کی اصل کمائی جو بھی ہو، اسکیم $1 کو آپ کا منافع مانتی ہے؛ آپ چاہیں تو زیادہ ظاہر کر سکتے ہیں۔"),
    (r"^By (\d{1,2} " + _MON + r" \d{4}): (.+?), " + A + r"$", "$1 تک: $2، $3"),
    (r"^By (\d{1,2} " + _MON + r" \d{4})$", "$1 تک"),
    (r"^(\d+%) in all$", "کل $1"),
    (r"^by (\d{1,2} " + _MON + r" \d{4})$", "$1 تک"),
    (r"^late: the due date has passed, and a late return is possible until (\d{1,2} " + _MON + r" \d{4}), with a fee of ₹1,000, or ₹5,000 if your income is over ₹5 lakh$",
     "تاخیر سے: آخری تاریخ گزر چکی ہے، اور تاخیر سے ریٹرن $1 تک بھرا جا سکتا ہے، ₹1,000 کی فیس کے ساتھ، یا آمدنی ₹5 لاکھ سے زیادہ ہو تو ₹5,000 کے ساتھ"),
    (r"^No books or audit needed, as long as you declare at least " + A + r"\. (File ITR-4 \(Sugam\) .+)$",
     "کھاتوں یا آڈٹ کی ضرورت نہیں، بشرطیکہ آپ کم از کم $1 ظاہر کریں۔ $2"),
    (r"^No books or audit needed\. (File ITR-4 \(Sugam\) .+)$", "کھاتوں یا آڈٹ کی ضرورت نہیں۔ $1"),
    # the ITR-4 sentence (biz-presumptive.js, biz-freelancer.js)
    (r"^File ITR-4 \(Sugam\) if your total income is up to " + _RS + r" and you have no short-term capital gains, no more than two house properties "
     + r"and no farming income over " + A + r" \(the " + _LNK + r"ITR form finder(</a>) checks the other bars\); otherwise ITR-3, (.+)\.$",
     "اگر آپ کی کل آمدنی $1 تک ہے، کوئی قلیل مدتی کیپیٹل گین نہیں ہے، دو سے زیادہ مکان نہیں ہیں اور زرعی آمدنی $2 سے زیادہ نہیں ہے، "
     "تو ITR-4 (سگم) بھریں (باقی شرطیں $3ITR فارم تلاش$4 جانچتا ہے)؛ ورنہ ITR-3، $5۔"),
    (r"^Turnover over ₹20 lakh: check whether you need GST registration with the " + _LNK + r"GST registration checker(</a>)\.$",
     "₹20 لاکھ سے زیادہ ٹرن اوور: $1GST رجسٹریشن کی جانچ$2 سے دیکھیں کہ کیا آپ کو GST رجسٹریشن چاہیے۔"),
    (r"^Turnover over ₹10 lakh: in Manipur, Mizoram, Nagaland and Tripura a business supplying services needs GST registration from ₹10 lakh; check with the "
     + _LNK + r"GST registration checker(</a>)\.$",
     "₹10 لاکھ سے زیادہ ٹرن اوور: منی پور، میزورم، ناگالینڈ اور تریپورہ میں خدمات دینے والے کاروبار کو ₹10 لاکھ سے GST رجسٹریشن چاہیے؛ $1GST رجسٹریشن کی جانچ$2 سے دیکھیں۔"),
    (r"^My presumptive profit for (\d{4}-\d{2}) is " + A + r"\. My income tax: " + A + r" in the (new|old) regime\.$",
     "$1 کے لیے میرا مانا گیا منافع $2 ہے۔ میرا انکم ٹیکس: $3 ($4 نظام)۔"),
    (r"^My income tax: " + A + r" in the (new|old) regime\.$", "میرا انکم ٹیکس: $1 ($2 نظام)۔"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "A shop, trading, a workshop, a food stall or contract work: choose Business. Your own trucks or tempos: choose Vehicles.":
        "دکان، تجارت، ورکشاپ، کھانے کا ٹھیلا یا ٹھیکے کا کام: کاروبار چنیں۔ آپ کے اپنے ٹرک یا ٹیمپو: مال بردار گاڑیاں چنیں۔",
})
