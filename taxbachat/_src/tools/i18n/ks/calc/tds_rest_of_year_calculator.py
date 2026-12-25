"""Kashmiri page ks/tds-rest-of-year-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/tds-rest.js. E opens with the share-link banner (tools.js, shared by every page), first added with this page."""
import config as C

from tools.i18n.ks.ui import SHORT
from tools.i18n.rx import A, MON as _MON, N_MONTHS as _N, SPAN as _SPAN, LNK as _LNK

Y = C.TAX_YEAR
_TYP = "عام طور چھُ یِتھے گژھان؛ تُہٕنٛدِ آجِر سُنٛد پے رول ہیٚکہِ الگ آسِتھ۔"

PAGE = dict(
    name="ؤرِیہِ ہُنٛد باقی TDS",
    title=f"ؤرِیہِ ہُنٛد باقی TDS: جنوری پؠٹھٕ مارٕچ تام تنخواہ پرچی، کٲشرِس منٛز | {C.SITE_NAME}",
    desc="ؤرِیُک ٹیکس تہٕ وۄنۍ تام کٹمُت TDS درج کٔرِو: مارٕچ تام باقی رٮ۪تن منٛز پرٛتھ رٮ۪تھ تنخواہِ منٛزٕ کوٗتاہ TDS کٹہِ، تہٕ چھِوا توٚہۍ پہلے زیادٕ بوٚرمُت۔",
    blurb="مارٕچ تام باقی رٮ۪تن منٛز تُہٕنٛزِ تنخواہ پرچی منٛزٕ پرٛتھ رٮ۪تھ کوٗتاہ TDS کٹہِ۔",
    h1="ؤرِیہِ ہُنٛد باقی TDS",
    lede="ؤرِیُک پنُن ٹیکس تہٕ آجِرن وۄنۍ تام کٹمُت TDS درج کٔرِو۔ ؤچھِو تنخواہِ منٛزٕ وُنہِ کوٗتاہ ٹیکس کٹُن چھُ، مارٕچ تام پرٛتھ رٮ۪تھ یہِ کوٗتاہ بنان چھُ، تہٕ چھِوا توٚہۍ پہلے ضرورتہِ کھوتہٕ زیادٕ بوٚرمُت۔",
    small=f"اَکِس آجِرس پؠٹھٕ تنخواہ مِلن وٲلِس رہائشی سٕنٛدِ خٲطرٕ، ٹیکس ؤری {Y}۔ بچمُت ٹیکس چھُ بچمتٮ۪ن رٮ۪تن منٛز برابر بٲگرنہٕ آمُت، نزدیکی روپیس تام، تہٕ بچمٕتۍ اَکھ زٕ روپیہ چھِ آخری رٮ۪تس منٛز گژھان۔ عام طور چھُ یِتھے گژھان؛ تُہٕنٛدِ آجِر سُنٛد پے رول ہیٚکہِ الگ آسِتھ، مثلاً بونس، دیرِ سان دِتمٕژِ اعلانہِ یا نہٕ مانِنہٕ آمتٮ۪ن ثبوتن پتہٕ۔ " + SHORT,
    secs=[("یہِ کِتھٕ پٲٹھۍ کٲم کران چھُ", [
        "آجِر چھُ تنخواہ دِنہٕ وِزِ TDS کٹان (انکم ٹیکس ایکٹ، 2025 ہُنٛد سیکشن 392(1))، ؤرِیہِ ہٕنٛزِ اندازٕ آمدنی، کٹوتین تہٕ نظامہٕ کِس بُنیادس پؠٹھ۔",
        "پرٛتھ رٮ۪تھ چھُ پے رول پوٚرٕ ؤرِیُک ٹیکس کڈان، وۄنۍ تام کٹمُت TDS کم کران تہٕ باقی بچمتٮ۪ن رٮ۪تن سٟتۍ تقسیم کران۔ یہِ صفحہٕ چھُ تُہٕنٛدٮ۪ن عددن سٟتۍ یہے کران۔",
        "یہِ رٮ۪تھ تہِ چھُ گٔنٛزرنہٕ یِوان: جنوری منٛز چھِ 3 رٮ۪تھ بچان (جنوری، فروری، مارٕچ)، فروری منٛز 2 تہٕ مارٕچس منٛز 1۔ اپریل پؠٹھٕ دسمبر تام، مارٕچ تام رٮ۪تھ، یہِ رٮ۪تھ مِلٲوِتھ: اپریل منٛز 12، دسمبر منٛز 4۔ تٲریخ چھےٚ ہِندوستانٕچ مانِنہٕ یِوان۔",
        "وۄنۍ تام TDS ؤرِیہِ کِس ٹیکسہٕ کھوتہٕ زیادٕ آسہِ تیٚلہِ چھُنہٕ پے رول عام طور بیٚیہ کیہہ کٹان۔ زیادٕ کٹمُت پونٛسہٕ چھُ رِٹَرن بَرنہٕ وِزِ ریفنڈ بٔنِتھ واپس یِوان۔",
        "کانٛہہ رٮ۪تھ نہٕ بچہِ تیٚلہِ ہیٚکہِ نہٕ باقی ٹیکس یِمہِ ؤرِیہِ کِس تنخواہِ منٛزٕ کٹِتھ: رِٹَرن بَرنہٕ برونٛہہ بَرِو سُہ پانہٕ۔"])])

W = {}

E = {
    # shared: the banner when a page opens from a share link (tools.js)
    "These figures came from a link, so they are not saved and your own saved figures are untouched.":
        "یِم عدد آیہٕ اَکِس لِنکہٕ پؠٹھٕ، امہِ کِنۍ چھِ نہٕ یِم محفوظ تہٕ تُہٕنٛدۍ پنٕنۍ محفوظ عدد چھِ تِتھۍ۔",
    "Keep these": "یِم تھٲوِو",
    "March": "مارٕچ", "Information, not advice.": "یہِ چھےٚ معلومات، مشورٕ نہٕ۔",
    # tds-rest-of-year-calculator (static/t/tds-rest.js)
    "Your tax and TDS": "تُہُنٛد ٹیکس تہٕ TDS",
    "Tax for the year, estimated": "ؤرِیُک ٹیکس، اندازٕ",
    "TDS deducted so far": "وۄنۍ تام کٹمُت TDS",
    "Add up the TDS on your payslips from April, or read it from your last payslip":
        "اپریل پؠٹھٕ تنخواہ پرچین پؠٹھ TDS جمع کٔرِو، یا پتمہِ تنخواہ پرچی پؠٹھٕ پٔرِو",
    "Months left, this month included": "باقی رٮ۪تھ، یہِ رٮ۪تھ شٲمِل",
    "Blank counts from today’s date in India: January 3, February 2, March 1; April to December, the months to March with this one included":
        "خٲلی چھُ ہِندوستانٕچِ اَزٕچِ تٲریخہِ پؠٹھٕ گٔنٛزران: جنوری 3، فروری 2، مارٕچ 1؛ اپریل پؠٹھٕ دسمبر تام، مارٕچ تام رٮ۪تھ یہِ رٮ۪تھ مِلٲوِتھ",
    "Your TDS to March": "مارٕچ تام تُہُنٛد TDS",
    "Enter your tax for the year to see the months left.": "باقی رٮ۪تھ وُچھنہٕ خٲطرٕ درج کٔرِو ؤرِیُک ٹیکس۔",
    "Check your figures": "پنٕنۍ عدد جانٛچِو",
    "The tax for the year and the TDS so far can’t be below zero.": "ؤرِیُک ٹیکس تہٕ وۄنۍ تام TDS ہیٚکن نہٕ صِفرٕ کھوتہٕ کم آسِتھ۔",
    "Check the months left": "باقی رٮ۪تھ جانٛچِو",
    "Months left is a whole number from 0 to 12. Leave it blank to count from today’s date in India.":
        "باقی رٮ۪تھ چھِ 0 پؠٹھٕ 12 تام پوٗرٕ عدد۔ ہِندوستانٕچِ اَزٕچِ تٲریخہِ پؠٹھٕ گٔنٛزرنہٕ خٲطرٕ ترٛٲوِو خٲلی۔",
    "No months are left in this tax year": "یِمہِ ٹیکس ؤرِیہِ چھُنہٕ کانٛہہ رٮ۪تھ باقی",
    "The TDS so far matches the tax for the year.": "وۄنۍ تام TDS چھُ ؤرِیہِ کِس ٹیکسس برابر۔",
    "No more TDS is needed": "بیٚیہ TDS ضروری نہٕ", "Nothing to deduct": "کٹنہٕ خٲطرٕ کیہہ نہٕ",
    "Your employer may still deduct if its own figure for the year is higher. If you think it is too high, ask payroll for its working.":
        "تُہُنٛد آجِر ہیٚکہِ وُنہِ تہِ کٹِتھ اگر امیُک پنُن ؤرِیُک عدد زیادٕ آسہِ۔ اگر توٚہۍ باسہِ زِ یہِ چھُ زیادٕ، پے رولس پرٛژھِو امیُک حساب۔",
    "Tax for the year": "ؤرِیس ٹیکس", "Paid over the tax for the year": "ؤرِیہِ کِس ٹیکسہٕ کھوتہٕ زیادٕ بوٚرمُت",
    "Tax left": "باقی ٹیکس", "Months left": "باقی رٮ۪تھ", "TDS each month from now": "وۄنۍ پؠٹھٕ پرٛتھ رٮ۪تھ TDS",
    "In March, with the rupees left over": "مارٕچس منٛز، بچمتٮ۪ن روپین سٟتۍ", "Average a month so far": "وۄنۍ تام رٮ۪تھس اوسط",
    "Refund when you file, on these figures": "یِمن عددن پؠٹھ فائل کرنہٕ وِزِ ریفنڈ",
    "As you entered": "یِتھہٕ پٲٹھۍ توٚہۍ درج کوٚر", "Less TDS so far": "وۄنۍ تام TDS کم کٔرِتھ", "Paid over": "زیادٕ بوٚرمُت",
    "TDS so far minus the tax for the year": "وۄنۍ تام TDS منٛزٕ ؤرِیُک ٹیکس کم کٔرِتھ",
    "Tax for the year minus TDS so far": "ؤرِیُک ٹیکس منٛزٕ وۄنۍ تام TDS کم کٔرِتھ",
    "Each month": "پرٛتھ رٮ۪تھ", "Average so far": "وۄنۍ تام اوسط", "Each month from now": "وۄنۍ پؠٹھٕ پرٛتھ رٮ۪تھ",
    "Information, not advice. The even spread is the usual payroll method; your employer works the final TDS from its own records, the proofs it accepted and any bonus.":
        "یہِ چھےٚ معلومات، مشورٕ نہٕ۔ برابر بٲگرُن چھُ پے رولُک عام طریقہٕ؛ تُہُنٛد آجِر چھُ آخری TDS پنٕنٮ۪ن ریکارڈن، مانِنہٕ آمتٮ۪ن ثبوتن تہٕ کُنہِ بونسہٕ پؠٹھٕ حساب کران۔",
    "Months left, this month included: January 3, February 2, March 1; April to December, the months to March. Rounded to the nearest rupee; the last month takes what is left over.":
        "باقی رٮ۪تھ، یہِ رٮ۪تھ شٲمِل: جنوری 3، فروری 2، مارٕچ 1؛ اپریل پؠٹھٕ دسمبر تام، مارٕچ تام رٮ۪تھ۔ نزدیکی روپیس تام گول؛ آخری رٮ۪تھ چھُ بچمُت ہیوان۔",
    "I worked out my TDS for the rest of the year.": "مےٚ کوٚر ؤرِیہِ کِس باقی حصس خٲطرٕ پنُن TDS حساب۔",
    "Cut the tax before 31 March": "31 مارٕچ برونٛہہ ٹیکس کم کٔرِو",
    "Check your declaration and proofs": "پنٕنۍ اعلان تہٕ ثبوت جانٛچِو",
}

P = [
    # tds-rest-of-year-calculator
    (r"^(\d+) (months?)$", "$1 $2"),
    (r"^(" + _MON + r") to March$", "$1 پؠٹھٕ مارٕچ تام"),
    (r"^Your whole tax for tax year (\d{4}-\d{2}), cess included$", "ٹیکس ؤری $1 خٲطرٕ تُہُنٛد سورُے ٹیکس، سیس شٲمِل"),
    (r"^Don’t know your tax for the year\? Work it out on the " + _LNK + r"income tax calculator(</a>) and come back\.$",
     "ؤرِیُک ٹیکس پتہٕ چھُنہٕ؟ $1انکم ٹیکس کیلکولیٹرس$2 پؠٹھ کٔرِو حساب تہٕ واپس یِیِو۔"),
    (r"^" + A + r" of tax is still due\. It can no longer come out of this year’s salary: pay it yourself before you file your return\.$",
     "$1 ٹیکس چھُ وُنہِ واجِب۔ یہِ ہیٚکہِ نہٕ وۄنۍ یِمہِ ؤرِیہِ کِس تنخواہِ منٛزٕ کٹِتھ: رِٹَرن فائل کرنہٕ برونٛہہ بَرِو یہِ پانہٕ۔"),
    (r"^You have paid " + A + r" more than the tax for the year\. It comes back as a refund when you file your return\.$",
     "توٚہۍ چھُو ؤرِیہِ کِس ٹیکسہٕ کھوتہٕ $1 زیادٕ بوٚرمُت۔ یہِ یِیہ رِٹَرن فائل کرنہٕ وِزِ ریفنڈ بٔنِتھ واپس۔"),
    (r"^No more TDS: you are <em>" + A + r"</em> over$", "بیٚیہ TDS نہٕ: توٚہۍ چھِو <em>$1</em> زیادٕ"),
    (r"^TDS so far is more than the tax for the year, so payroll typically deducts nothing more from " + _SPAN + r"\. The " + A
     + r" extra comes back as a refund when you file your return\. Typical; your employer’s payroll may differ\.$",
     "وۄنۍ تام TDS چھُ ؤرِیہِ کِس ٹیکسہٕ کھوتہٕ زیادٕ، امہِ کِنۍ چھُنہٕ پے رول عام طور $1 تام بیٚیہ کیہہ کٹان۔ زیادٕ کٹمُت $2 یِیہ رِٹَرن بَرنہٕ وِزِ ریفنڈ بٔنِتھ واپس۔ " + _TYP),
    (r"^The TDS so far already covers the tax for the year, so payroll typically deducts nothing from " + _SPAN + r"\. Typical; your employer’s payroll may differ\.$",
     "وۄنۍ تام TDS چھُ ؤرِیہِ کِس ٹیکسس پہلے پوٗرٕ کران، امہِ کِنۍ چھُنہٕ پے رول عام طور $1 تام کیہہ کٹان۔ " + _TYP),
    (r"^With no tax for the year, there is no TDS to deduct from " + _SPAN + r"\.$", "ؤرِیُک ٹیکس نہٕ آسنہٕ کِنۍ چھُنہٕ $1 تام کانٛہہ TDS کٹُن۔"),
    (r"^About <em>" + A + r"</em> a month in TDS, " + _SPAN + r"$", "$2 تقریباً رٮ۪تھس <em>$1</em> TDS"),
    (r"^About <em>" + A + r"</em> a month in TDS in March$", "مارٕچس منٛز تقریباً <em>$1</em> TDS"),
    (r"^Tax left " + A + r" spread evenly over " + _N + r", with " + A + r" in March\. Typical; your employer’s payroll may differ\.$",
     "باقی ٹیکس $1، $2 منٛز برابر بٲگرِتھ، مارٕچس منٛز $3۔ " + _TYP),
    (r"^Tax left " + A + r" spread evenly over " + _N + r"\. Typical; your employer’s payroll may differ\.$", "باقی ٹیکس $1، $2 منٛز برابر بٲگرِتھ۔ " + _TYP),
    (r"^<b>More than before:</b> " + A + r" a month above your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>برونٛہہ کھوتہٕ زیادٕ:</b> وۄنۍ تام کِس اوسط $2 کھوتہٕ رٮ۪تھس $1 زیادٕ ($4 منٛز $3)۔"),
    (r"^<b>Less than before:</b> " + A + r" a month below your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>برونٛہہ کھوتہٕ کم:</b> وۄنۍ تام کِس اوسط $2 کھوتہٕ رٮ۪تھس $1 کم ($4 منٛز $3)۔"),
    (r"^The same as your average so far of " + A + r" a month\.$", "وۄنۍ تام کِس اوسط رٮ۪تھس $1 برابر۔"),
    (r"^" + _N + r" as you entered$", "$1، یِتھہٕ پٲٹھۍ توٚہۍ درج کٔرۍ"),
    (r"^" + _N + r" from today’s date in India \((\d{4}-\d{2}-\d{2})\)$", "ہِندوستانٕچِ اَزٕچِ تٲریخہِ ($2) پؠٹھٕ $1"),
    (r"^" + A + r" ÷ (\d+), rounded to the nearest rupee$", "$1 ÷ $2، نزدیکی روپیس تام گول"),
    (r"^" + A + r" ÷ " + _N + r"$", "$1 ÷ $2"),
    (r"^My TDS for " + _SPAN + r": about " + A + r" a month\.$", "$1 خٲطرٕ میٲنۍ TDS: رٮ۪تھس تقریباً $2۔"),
]
