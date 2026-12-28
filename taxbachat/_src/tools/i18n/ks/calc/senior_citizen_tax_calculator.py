"""Kashmiri page ks/senior-citizen-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/family_care.py (the form), static/t/care-senior.js with t/care-common.js."""
import config as C

from tools.i18n.ks.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="بُزٕرگ شہری ٹیکس کیلکولیٹر",
    title=f"بُزٕرگ شہری ٹیکس کیلکولیٹر کٲشرِس منٛز، {Y} | {C.SITE_NAME}",
    desc="60 ؤری یا امہِ کھوتہٕ بٔڈٮ۪ن لوکن خٲطرٕ: پنشن، سوٗد، SCSS تہٕ کرایس پؠٹھ دۄشوٕنی نظامن منٛز ٹیکس، 80TTB، TDS، اؠڈوانس ٹیکس تہٕ 75 ؤری پؠٹھ رِٹَرن نہٕ بَرنُک قاعدٕ۔",
    blurb="60 ؤری تہٕ امہِ کھوتہٕ زیادٕ: پنشن، سوٗد تہٕ کرایس پؠٹھ دۄشوٕنی نظامن منٛز ٹیکس، 80TTB سٟتۍ۔",
    h1="بُزٕرگ شہری ٹیکس کیلکولیٹر",
    lede="پنٕنۍ پنشن، سوٗد، SCSS تہٕ کرایہٕ درج کٔرِو۔ دۄشوٕنی نظامن منٛز پنُن ٹیکس ؤچھِو، پرٲنِس منٛز 80TTB سٟتۍ کیاہ بچان چھُ، TDS کر کٹان چھُ، تہٕ 75 ؤری پؠٹھ چھا تُہٕنٛدِ رِٹَرن بَرُن ضروری نہٕ۔",
    small=f"مانِتھ چھُ زِ {Y} منٛز کُنہِ تہِ وِزِ چھےٚ تُہٕنٛز عمر 60 ؤری یا زیادٕ۔ کرایہٕ چھُ 30% کٹوتی پتہٕ ہاونہٕ آمُت، میونسپل ٹیکسہٕ بغٲر۔ SCSS ہُنٛد سوٗد چھُ ٹیکس لایق تہٕ 80TTB منٛز تُہٕنٛدٮ۪ن باقی جمعن ہٕنٛدِس سوٗدس سٟتۍ، تَتھی ₹50,000 کِس اَکِس حدس منٛز گٔنٛزرنہٕ یِوان۔ " + SHORT,
    secs=[("یہِ کِتھٕ پٲٹھۍ کٲم کران چھُ", [
        "پرٲنِس آجِرس پؠٹھٕ مِلنہٕ وٲلۍ پنشن چھےٚ تنخواہ ہِشہِ پٲٹھۍ ٹیکس لایق، امہِ کِنۍ چھُ امہِ پؠٹھ سٹینڈرڈ کٹوتی مِلان: نٔوِس نظامس منٛز ₹75,000، پرٲنِس منٛز ₹50,000، پنشنہِ کھوتہٕ زیادٕ نہٕ۔ اینیوٹی (annuity) تہٕ فیملی پنشن چھےٚ نہٕ تنخواہ۔",
        "جمعُک سوٗد، SCSS ہُنٛد سوٗد تہٕ کرایہٕ (30% کم کٔرِتھ) چھِ سلیب شرحن پؠٹھ جمع گژھان۔",
        "نۆو نظام: کُنہِ تہِ عمرِ منٛز ₹4 لَچھ تام صِفر، تہٕ رِبیٹ (rebate) چھُ ₹12 لَچھ تام آمدنی ٹیکس فری کران۔ پرون نظام: رہائشیَن خٲطرٕ 60 پؠٹھٕ ₹3 لَچھ تہٕ 80 پؠٹھٕ ₹5 لَچھ تام صِفر، جمعکِس سوٗدس ₹50,000 تام 80TTB، تہٕ تُہٕنٛز باقی کٹوتیہٕ۔",
        "کاروبٲری آمدنی نہٕ آسہِ تیٚلہِ چھِو توٚہۍ پرٛتھ ؤری رِٹَرن بَرنہٕ وِزِ نظام ژاران۔"]),
          ("TDS، اؠڈوانس ٹیکس تہٕ رِٹَرن", [
        "بینک، کوآپریٹو بینک یا ڈاک خانہٕ چھُ بُزٕرگ شہری سٕنٛدِس سوٗدس پؠٹھ TDS تیٚلہِ کٹان ییٚلہِ تَتھ بینکس منٛز سوٗد ؤرِیس ₹1 لَچھ کھوتہٕ ہیٚچھ گژھہِ۔ ؤرِیُک ٹیکس صِفر آسہِ تیٚلہِ دِیِو پرٛتھ بینکس Form 121 (یہِ آو Form 15G تہٕ 15H ہٕنٛزِ جاے)۔",
        "60 ؤری یا امہِ کھوتہٕ بٔڈۍ رہائشی یٕمن کاروبار یا پیشہٕ چہِ آمدنی نہٕ آسہِ، چھِ نہٕ اؠڈوانس ٹیکس بَران۔ باقی ٹیکس بَرِو رِٹَرن بَرنہٕ برونٛہہ سیلف اسیسمنٹ ٹیکس (self-assessment tax) بٔنِتھ۔",
        "75 ؤری یا امہِ کھوتہٕ بٔڈۍ رہائشی یٕمن صرف پنشن تہٕ تَتھی بینکُک سوٗد آسہِ یُس پنشن دِوان چھُ، چھِ تَتھ بینکس Form 125 (پرون Form 12BBA) دِوان تہٕ بینک چھُ ٹیکس کٹان۔ تیٚلہِ چھُنہٕ رِٹَرن بَرُن ضروری؛ ریفنڈ خٲطرٕ یا باقی آمدنی آسہِ تیٚلہِ بَرِو۔"])])

W = {
    # senior citizens
    ", SCSS interest included": "، SCSS ہُنٛد سوٗد شٲمِل", "60 to 79": "60 پؠٹھٕ 79", "80 or older": "80 یا زیادٕ",
}

E = {
    # senior-citizen-tax-calculator: the form (tools/family_care.py)
    "About you": "تُہٕنٛدِ متعلق", "60 to 79, or 80 and over": "60 پؠٹھٕ 79، یا 80 تہٕ زیادٕ",
    "Only residents get the higher old-regime limit and 80TTB": "صرف رہائشیَن چھےٚ پرٲنِس نظامٕچ زیادٕ حد تہٕ 80TTB مِلان",
    "Your income for the year": "ؤرِیہِ ہٕنٛز تُہٕنٛز آمدنی",
    "Pension from a former employer": "پرٲنِس آجِرس پؠٹھٕ پنشن",
    "Taxed as salary; the standard deduction comes off": "تنخواہ ہِشہِ پٲٹھۍ ٹیکس؛ سٹینڈرڈ کٹوتی چھےٚ کم گژھان",
    "Interest on bank, co-operative bank and post office deposits": "بینک، کوآپریٹو بینک تہٕ ڈاک خانہٕ جمعن پؠٹھ سوٗد",
    "Savings, fixed and recurring deposits": "سیوِنگ، فکسڈ تہٕ ریکرنگ جمع",
    "Senior Citizens Savings Scheme interest": "سینیئر سِٹیزنز سیوِنگز سکیم ہُنٛد سوٗد",
    "Taxable; counts for 80TTB with your deposit interest": "ٹیکس لایق؛ 80TTB منٛز تُہٕنٛدِس جمع سوٗدس سٟتۍ گٔنٛزرنہٕ یِوان",
    "Annuity and other income": "اینیوٹی تہٕ باقی آمدنی",
    "Annuity from an insurer, dividends and the like": "بیمہٕ کمپنی ہٕنٛز اینیوٹی، ڈِوِڈینڈ تہٕ تِتھۍ",
    "Rent received a year": "ؤرِیس مِلمُت کرایہٕ", "30% comes off automatically": "30% چھُ پانہٕ کم گژھان",
    "Deductions and other facts": "کٹوتیہٕ تہٕ باقی کتھہٕ", "80C, 80D, 80DDB and the like": "80C، 80D، 80DDB تہٕ تِتھۍ",
    "I have business or professional income": "میٲنۍ چھےٚ کاروبار یا پیشہٕ چہِ آمدنی",
    "No advance tax exemption then": "تیٚلہِ چھُنہٕ اؠڈوانس ٹیکسس منٛز چھوٗٹ",
    "My pension and interest are all with the one bank that pays my pension": "میٲنۍ پنشن تہٕ سوٗد چھِ سٲری تَتھی اَکِس بینکس منٛز یُس میٲنۍ پنشن دِوان چھُ",
    "For the 75-and-over no-return rule": "75 ؤری تہٕ زیادٕ ہٕنٛدِس رِٹَرن نہٕ بَرنہٕ کِس قاعدس خٲطرٕ",
    "Can you file Form 15H?": "چھا توٚہۍ Form 15H بٔرِتھ ہیٚکِو؟",
    "Senior Citizens Savings Scheme": "سینیئر سِٹیزنز سیوِنگز سکیم",
    "Health insurance deduction (80D)": "ہیلتھ اِنشورنس کٹوتی (80D)",
    # senior-citizen-tax-calculator: results (static/t/care-senior.js)
    "Enter your pension, interest or rent for the year.": "ؤرِیہِ ہٕنٛز پنٕنۍ پنشن، سوٗد یا کرایہٕ درج کٔرِو۔",
    "Enter your age on 31 March 2027. The old regime’s higher tax-free limit starts at 60 and again at 80.":
        "31 مارٕچ 2027 پؠٹھ پنٕنۍ عمر درج کٔرِو۔ پرٲنِس نظامٕچ زیادٕ ٹیکس فری حد چھےٚ 60 پؠٹھ تہٕ پتہٕ 80 پؠٹھ شروٗع گژھان۔",
    "This calculator is for people who are 60 or older at any time in the year. Use the income tax calculator for younger taxpayers.":
        "یہِ کیلکولیٹر چھُ تِمن لوکن خٲطرٕ یِم ؤرِیس منٛز کُنہِ تہِ وِزِ 60 یا امہِ کھوتہٕ بٔڈۍ چھِ۔ لۄکٕٹٮ۪ن ٹیکس دِنہٕ وٲلٮ۪ن خٲطرٕ ورتٲوِو انکم ٹیکس کیلکولیٹر۔",
    "Check the age: it should be your age in years.": "عمر جانٛچِو: یہِ گژھہِ ؤرِیَن منٛز تُہٕنٛز عمر آسٕنۍ۔",
    "Both regimes give the same tax.": "دۄشوٕنی نظامن منٛز چھُ ٹیکس برابر۔",
    "Non-resident.": "غٲر رہائشی۔",
    "There is no higher tax-free limit, no 80TTB and no rebate for a non-resident, so the old regime starts at ₹2.5 lakh.":
        "غٲر رہائشی خٲطرٕ چھےٚ نہٕ زیادٕ ٹیکس فری حد، 80TTB یا رِبیٹ، امہِ کِنۍ چھُ پرون نظام ₹2.5 لَچھ پؠٹھٕ شروٗع گژھان۔",
    "80TTB.": "80TTB۔", "TDS.": "TDS۔", "Form 121.": "Form 121۔",
    "Your tax for the year is nil, so you can give each bank a Form 121 declaration (the old Form 15H) to stop TDS on your interest.":
        "ؤرِیُک تُہُنٛد ٹیکس چھُ صِفر، امہِ کِنۍ ہیٚکِو توٚہۍ پرٛتھ بینکس Form 121 اعلان (پرون Form 15H) دِتھ تاکہ تُہٕنٛدِس سوٗدس پؠٹھ TDS رُکہِ۔",
    "No advance tax.": "اؠڈوانس ٹیکس نہٕ۔",
    "You are a resident aged 60 or more with no business income, so you can pay what you owe in one go before filing.":
        "توٚہۍ چھِو 60 ؤری یا امہِ کھوتہٕ بٔڈۍ رہائشی، کاروبٲری آمدنی بغٲر، امہِ کِنۍ ہیٚکِو یُس واجِب چھُ سُہ فائل کرنہٕ برونٛہہ اَکہِ لٹہِ بٔرِتھ۔",
    "Advance tax applies.": "اؠڈوانس ٹیکس چھُ لاگوٗ۔",
    "With business or professional income the senior exemption is lost, so pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "کاروبار یا پیشہٕ چہِ آمدنی سٟتۍ چھےٚ بُزٕرگن ہٕنٛز چھوٗٹ ختم گژھان، امہِ کِنۍ اگر TDS پتہٕ باقی ٹیکس ₹10,000 یا زیادٕ آسہِ تیٚلہِ بَرِو قسطن منٛز۔",
    "As a non-resident, pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "غٲر رہائشی بٔنِتھ، اگر TDS پتہٕ باقی ٹیکس ₹10,000 یا زیادٕ آسہِ تیٚلہِ بَرِو قسطن منٛز۔",
    "You may not need to file a return.": "شاید چھُنہٕ تُہٕنٛدِ رِٹَرن بَرُن ضروری۔",
    "At 75 or more, with only pension and interest and all of it with the one bank that pays your pension, you can give that bank Form 125 (it replaced Form 12BBA) and it deducts your tax. You still have to file if you want a refund of excess tax or have other income.":
        "75 ؤری یا زیادٕ پؠٹھ، صرف پنشن تہٕ سوٗد سٟتۍ تہٕ سورُے تَتھی اَکِس بینکس منٛز یُس تُہٕنٛز پنشن دِوان چھُ، ہیٚکِو توٚہۍ تَتھ بینکس Form 125 (یہِ آو Form 12BBA ہٕنٛزِ جاے) دِتھ تہٕ سُہ چھُ تُہُنٛد ٹیکس کٹان۔ اگر توٚہۍ زیادٕ ٹیکسُک ریفنڈ یژھان چھِو یا باقی آمدنی چھےٚ، تیٚلہِ چھُ وُنہِ تہِ فائل کرُن۔",
    "The no-return rule for age 75 and over does not apply yet.": "75 ؤری تہٕ زیادٕ ہُنٛد رِٹَرن نہٕ بَرنُک قاعدٕ چھُنہٕ وُنہِ لاگوٗ۔",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity.":
        "امہِ خٲطرٕ چھُ صرف پنشن تہٕ سوٗد ضروری، سوٗد تَتھی بینکہٕ پؠٹھٕ یُس پنشن دِوان چھُ، تہٕ کرایہٕ، SCSS یا اینیوٹی ہِش کانٛہہ باقی آمدنی نہٕ۔",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity. Tick the box if your pension and interest are with one bank.":
        "امہِ خٲطرٕ چھُ صرف پنشن تہٕ سوٗد ضروری، سوٗد تَتھی بینکہٕ پؠٹھٕ یُس پنشن دِوان چھُ، تہٕ کرایہٕ، SCSS یا اینیوٹی ہِش کانٛہہ باقی آمدنی نہٕ۔ اگر تُہٕنٛز پنشن تہٕ سوٗد اَکِس بینکس منٛز چھِ تیٚلہِ لگٲوِو نشان۔",
    "Taxed as salary": "تنخواہ ہِشہِ پٲٹھۍ ٹیکس", "Standard deduction on it": "امہِ پؠٹھ سٹینڈرڈ کٹوتی",
    "Bank, co-operative and post office deposit interest": "بینک، کوآپریٹو تہٕ ڈاک خانہٕ جمعُک سوٗد",
    "SCSS interest": "SCSS ہُنٛد سوٗد", "No standard deduction": "سٹینڈرڈ کٹوتی نہٕ",
    "Rent after the 30% deduction": "30% کٹوتی پتہٕ کرایہٕ",
    "New regime: income taxed at slab rates": "نۆو نظام: سلیب شرحن پؠٹھ ٹیکس وٲلۍ آمدنی",
    "New regime: tax with cess": "نۆو نظام: سیس سٟتۍ ٹیکس",
    "Old regime: income before deductions": "پرون نظام: کٹوتین برونٛہہ آمدنی",
    "Less 80TTB": "80TTB کم کٔرِتھ", "Less other old-regime deductions": "پرٲنِس نظامٕچ باقی کٹوتیہٕ کم کٔرِتھ",
    "80C, 80D and the like": "80C، 80D تہٕ تِتھۍ",
    "Old regime: income taxed at slab rates": "پرون نظام: سلیب شرحن پؠٹھ ٹیکس وٲلۍ آمدنی",
    "Old regime: tax with cess": "پرون نظام: سیس سٟتۍ ٹیکس", "The cheaper regime": "سستہٕ نظام",
    "Interest is taxable whether or not TDS was deducted; check your Form 26AS and AIS. Rent is shown after the 30% deduction with no municipal tax; add a deduction for interest on a house loan under old-regime deductions.":
        "سوٗدس پؠٹھ چھُ ٹیکس، TDS کٹیوٚو یا نہٕ؛ پنُن Form 26AS تہٕ AIS جانٛچِو۔ کرایہٕ چھُ 30% کٹوتی پتہٕ میونسپل ٹیکسہٕ بغٲر ہاونہٕ آمُت؛ گرٕ قرضُک سوٗد پرٲنِس نظامٕچ کٹوتین تَل ژٕھنِو۔",
}

P = [
    # senior-citizen-tax-calculator
    (r"^Your tax: <em>" + A + r"</em> in the (new|old) regime$", "تُہُنٛد ٹیکس: <em>$1</em>، $2 نظامس منٛز"),
    (r"^Your tax: " + A + r" in the (new|old) regime$", "تُہُنٛد ٹیکس: $1، $2 نظامس منٛز"),
    (r"^No tax: <em>₹0</em> in the (new|old) regime$", "ٹیکس نہٕ: <em>₹0</em>، $1 نظامس منٛز"),
    (r"^No tax: ₹0 in the (new|old) regime$", "ٹیکس نہٕ: ₹0، $1 نظامس منٛز"),
    (r"^The (new|old) regime is cheaper by " + A + r"\.$", "$1 نظام چھُ $2 سستہٕ۔"),
    (r"^" + A + r" of your bank, co-operative bank and post office deposit interest is deductible in the old regime(, SCSS interest included|)\. Annuities and other income are not counted\.$",
     "تُہٕنٛدِ بینک، کوآپریٹو بینک تہٕ ڈاک خانہٕ جمعکِس سوٗدس منٛزٕ چھُ $1 پرٲنِس نظامس منٛز کٹوتی لایق$2۔ اینیوٹی تہٕ باقی آمدنی چھےٚ نہٕ گٔنٛزرنہٕ یِوان۔"),
    (r"^If all your deposit interest of " + A + r" is with one bank, that bank deducts TDS at 10% on it \(" + A
     + r"\) because it is over ₹1 lakh, unless you give Form 121\. Interest with several banks is counted bank by bank\.$",
     "اگر تُہُنٛد سورُے $1 جمع سوٗد اَکِس بینکس منٛز آسہِ، تیٚلہِ چھُ سُہ بینک امہِ پؠٹھ 10% TDS ($2) کٹان کیازِ یہِ چھُ ₹1 لَچھ کھوتہٕ زیادٕ، اگر توٚہۍ Form 121 دِیِو نہٕ۔ واریاہ بینکن ہُنٛد سوٗد چھُ بینکہٕ وار گٔنٛزرنہٕ یِوان۔"),
    (r"^No TDS on your deposit interest of " + A + r" while it stays at or under ₹1 lakh a year with each bank, post office or co-operative bank\.$",
     "تُہٕنٛدِس $1 جمع سوٗدس پؠٹھ TDS نہٕ یَتھ تام یہِ پرٛتھ بینک، ڈاک خانہٕ یا کوآپریٹو بینکس منٛز ؤرِیس ₹1 لَچھ یا کم روزِ۔"),
    (r"^" + A + r" in the new regime, " + A + r" in the old, at most the pension$", "نٔوِس نظامس منٛز $1، پرٲنِس منٛز $2، زیادٕ کھوتہٕ زیادٕ پنشن"),
    (r"^" + A + r" × 70%$", "$1 × 70%"),
    (r"^Nil up to " + _RS + r"; rebate makes income up to " + _RS + r" tax-free$", "$1 تام صِفر؛ رِبیٹ چھُ $2 تام آمدنی ٹیکس فری کران"),
    (r"^Up to " + A + r" of deposit and SCSS interest$", "جمع تہٕ SCSS سوٗدُک $1 تام"),
    (r"^Nil up to " + A + r" for your age$", "تُہٕنٛزِ عمرِ خٲطرٕ $1 تام صِفر"),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A + r" of income is tax-free\.$",
     "عمر $1 چھےٚ توٚہۍ $2 گروپس منٛز تھاوان: پرٲنِس نظامس منٛز چھُ آمدنی ہُنٛد گۄڈنیُک $3 ٹیکس فری۔"),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A
     + r" of income is tax-free only for residents, so non-residents start at ₹2\.5 lakh\.$",
     "عمر $1 چھےٚ توٚہۍ $2 گروپس منٛز تھاوان: پرٲنِس نظامس منٛز چھُ آمدنی ہُنٛد گۄڈنیُک $3 صرف رہائشیَن خٲطرٕ ٹیکس فری، امہِ کِنۍ چھِ غٲر رہائشی ₹2.5 لَچھ پؠٹھٕ شروٗع کران۔"),
    (r"^My tax as a senior citizen for (\d{4}-\d{2}): " + A + r" in the (new|old) regime\.$", "$1 خٲطرٕ بُزٕرگ شہری بٔنِتھ میٲنۍ ٹیکس: $3 نظامس منٛز $2۔"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "SCSS, annuity or rent":
        "SCSS، اینوئٹی یا کرایہٕ",
    "Open if you have any other income":
        "اگر بیٚیہِ کانٛہہ آمدنی چھےٚ تیٚلہِ کھولِو",
})
