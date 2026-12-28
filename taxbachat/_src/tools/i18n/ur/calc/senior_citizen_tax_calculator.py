"""Urdu page hi/senior-citizen-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/family_care.py (the form), static/t/care-senior.js with t/care-common.js."""
import config as C

from tools.i18n.ur.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="بزرگ شہری ٹیکس کیلکولیٹر",
    title=f"بزرگ شہری ٹیکس کیلکولیٹر اردو میں، {Y} | {C.SITE_NAME}",
    desc="60 سال یا اوپر کے لوگوں کے لیے: پنشن، سود، SCSS اور کرائے پر دونوں نظاموں میں ٹیکس، 80TTB، TDS، پیشگی ٹیکس اور 75 سال پر ریٹرن نہ بھرنے کا قاعدہ۔",
    blurb="60 سال اور اوپر: پنشن، سود اور کرائے پر دونوں نظاموں میں ٹیکس، 80TTB کے ساتھ۔",
    h1="بزرگ شہری ٹیکس کیلکولیٹر",
    lede="اپنی پنشن، سود، SCSS اور کرایہ درج کریں۔ دونوں نظاموں میں اپنا ٹیکس دیکھیں، پرانے نظام میں 80TTB سے کیا بچتا ہے، TDS کب کٹتا ہے، "
         "اور کیا 75 سال پر آپ کو ریٹرن بھرنے کی ضرورت نہیں۔",
    small=f"مان کر چلا گیا ہے کہ {Y} میں کسی بھی وقت آپ کی عمر 60 سال یا زیادہ ہے۔ کرایہ 30% کی کٹوتی کے بعد دکھایا گیا ہے، میونسپل ٹیکس کے بغیر۔ "
          "SCSS کا سود قابلِ ٹیکس ہے اور 80TTB میں آپ کے دوسرے ڈپازٹ کے سود کے ساتھ، اسی ₹50,000 کی ایک حد میں گنا جاتا ہے۔ " + SHORT,
    secs=[("یہ کیسے کام کرتا ہے", [
        "پرانے آجر سے ملی پنشن تنخواہ کی طرح قابلِ ٹیکس ہے، اس لیے اس پر معیاری کٹوتی ملتی ہے: نئے نظام میں ₹75,000، پرانے میں ₹50,000، "
        "پنشن سے زیادہ نہیں۔ اینیوٹی (annuity) اور فیملی پنشن تنخواہ نہیں ہیں۔",
        "ڈپازٹ کا سود، SCSS کا سود اور کرایہ (30% گھٹا کر) سلیب شرحوں پر جڑتے ہیں۔",
        "نیا نظام: کسی بھی عمر میں ₹4 لاکھ تک صفر، اور چھوٹ (rebate) ₹12 لاکھ تک کی آمدنی کو ٹیکس سے مستثنیٰ کر دیتی ہے۔ پرانا نظام: مقیم افراد کے لیے "
        "60 سے ₹3 لاکھ اور 80 سے ₹5 لاکھ تک صفر، ڈپازٹ کے سود کے ₹50,000 تک 80TTB، اور آپ کی دیگر کٹوتیاں۔",
        "کاروبار کی آمدنی نہ ہو تو آپ ہر سال ریٹرن بھرتے وقت نظام چنتے ہیں۔"]),
          ("TDS، پیشگی ٹیکس اور ریٹرن", [
        "بینک، کوآپریٹو بینک یا ڈاک خانہ بزرگ شہری کے سود پر TDS تبھی کاٹتا ہے جب اس بینک میں سود سال میں ₹1 لاکھ سے اوپر جائے۔ سال کا ٹیکس صفر ہو تو "
        "ہر بینک کو Form 121 دیں (اس نے Form 15G اور 15H کی جگہ لی ہے)۔",
        "60 سال یا اوپر کے مقیم افراد جن کی کوئی کاروبار یا پیشے کی آمدنی نہیں، پیشگی ٹیکس نہیں بھرتے۔ باقی ٹیکس ریٹرن بھرنے سے پہلے خود تشخیصی ٹیکس (self-assessment tax) کے طور پر ادا کریں۔",
        "75 سال یا اوپر کے مقیم افراد جن کی آمدنی صرف پنشن اور اسی بینک کا سود ہے جو پنشن دیتا ہے، اس بینک کو Form 125 (پرانا Form 12BBA) دیتے ہیں اور "
        "بینک ٹیکس کاٹ لیتا ہے۔ تب ریٹرن بھرنا ضروری نہیں؛ ریفنڈ کے لیے یا دیگر آمدنی ہو تو بھریں۔"])])

W = {
    # senior citizens
    ", SCSS interest included": "، SCSS کے سود سمیت", "60 to 79": "60 سے 79", "80 or older": "80 یا زیادہ",
}

E = {
    # senior-citizen-tax-calculator: the form (tools/family_care.py)
    "About you": "آپ کے بارے میں", "60 to 79, or 80 and over": "60 سے 79، یا 80 اور اوپر",
    "Only residents get the higher old-regime limit and 80TTB": "پرانے نظام کی اونچی حد اور 80TTB صرف مقیم افراد کو ملتے ہیں",
    "Your income for the year": "سال کی آپ کی آمدنی",
    "Pension from a former employer": "پرانے آجر سے پنشن",
    "Taxed as salary; the standard deduction comes off": "تنخواہ کی طرح قابلِ ٹیکس؛ معیاری کٹوتی گھٹتی ہے",
    "Interest on bank, co-operative bank and post office deposits": "بینک، کوآپریٹو بینک اور ڈاک خانے کے ڈپازٹ پر سود",
    "Savings, fixed and recurring deposits": "سیونگز، فکسڈ (FD) اور ریکرنگ (RD) ڈپازٹ",
    "Senior Citizens Savings Scheme interest": "بزرگ شہری بچت اسکیم (SCSS) کا سود",
    "Taxable; counts for 80TTB with your deposit interest": "قابلِ ٹیکس؛ آپ کے ڈپازٹ کے سود کے ساتھ 80TTB میں گنا جاتا ہے",
    "Annuity and other income": "اینیوٹی (annuity) اور دیگر آمدنی",
    "Annuity from an insurer, dividends and the like": "انشورنس کمپنی سے اینیوٹی، ڈیویڈنڈ (dividend) وغیرہ",
    "Rent received a year": "سال میں ملا کرایہ", "30% comes off automatically": "30% خود بخود گھٹ جاتا ہے",
    "Deductions and other facts": "کٹوتیاں اور دیگر باتیں", "80C, 80D, 80DDB and the like": "80C، 80D، 80DDB وغیرہ",
    "I have business or professional income": "میری کاروبار یا پیشے کی آمدنی ہے",
    "No advance tax exemption then": "تب پیشگی ٹیکس سے چھوٹ نہیں ملتی",
    "My pension and interest are all with the one bank that pays my pension": "میری پنشن اور سارا سود اسی ایک بینک میں ہے جو میری پنشن دیتا ہے",
    "For the 75-and-over no-return rule": "75 اور اوپر کی عمر میں ریٹرن نہ بھرنے کے قاعدے کے لیے",
    "Can you file Form 15H?": "کیا آپ Form 15H دے سکتے ہیں؟",
    "Senior Citizens Savings Scheme": "بزرگ شہری بچت اسکیم (SCSS)",
    "Health insurance deduction (80D)": "ہیلتھ انشورنس کٹوتی (80D)",
    # senior-citizen-tax-calculator: results (static/t/care-senior.js)
    "Enter your pension, interest or rent for the year.": "سال کی اپنی پنشن، سود یا کرایہ درج کریں۔",
    "Enter your age on 31 March 2027. The old regime’s higher tax-free limit starts at 60 and again at 80.":
        "31 مارچ 2027 کو اپنی عمر درج کریں۔ پرانے نظام کی اونچی ٹیکس سے مستثنیٰ حد 60 پر شروع ہوتی ہے اور 80 پر پھر بڑھتی ہے۔",
    "This calculator is for people who are 60 or older at any time in the year. Use the income tax calculator for younger taxpayers.":
        "یہ کیلکولیٹر ان کے لیے ہے جو سال میں کسی بھی وقت 60 یا زیادہ عمر کے ہیں۔ کم عمر ٹیکس دہندگان انکم ٹیکس کیلکولیٹر استعمال کریں۔",
    "Check the age: it should be your age in years.": "عمر جانچیں: یہ سالوں میں آپ کی عمر ہونی چاہیے۔",
    "Both regimes give the same tax.": "دونوں نظاموں میں ٹیکس برابر ہے۔",
    "Non-resident.": "غیر مقیم۔",
    "There is no higher tax-free limit, no 80TTB and no rebate for a non-resident, so the old regime starts at ₹2.5 lakh.":
        "غیر مقیم کے لیے نہ اونچی ٹیکس سے مستثنیٰ حد ہے، نہ 80TTB، نہ چھوٹ (rebate)، اس لیے پرانے نظام میں ٹیکس ₹2.5 لاکھ سے اوپر کی آمدنی پر شروع ہوتا ہے۔",
    "80TTB.": "80TTB۔", "TDS.": "TDS۔", "Form 121.": "Form 121۔",
    "Your tax for the year is nil, so you can give each bank a Form 121 declaration (the old Form 15H) to stop TDS on your interest.":
        "سال کا آپ کا ٹیکس صفر ہے، اس لیے سود پر TDS روکنے کے لیے آپ ہر بینک کو Form 121 اقرار نامہ (پرانا Form 15H) دے سکتے ہیں۔",
    "No advance tax.": "پیشگی ٹیکس نہیں۔",
    "You are a resident aged 60 or more with no business income, so you can pay what you owe in one go before filing.":
        "آپ 60 یا زیادہ عمر کے مقیم ہیں اور آپ کی کوئی کاروباری آمدنی نہیں، اس لیے واجب ٹیکس ریٹرن بھرنے سے پہلے ایک بار میں ادا کر سکتے ہیں۔",
    "Advance tax applies.": "پیشگی ٹیکس لاگو ہے۔",
    "With business or professional income the senior exemption is lost, so pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "کاروبار یا پیشے کی آمدنی ہونے پر بزرگ شہریوں والی چھوٹ نہیں ملتی، اس لیے TDS کے بعد باقی ٹیکس ₹10,000 یا زیادہ ہو تو قسطوں میں ٹیکس ادا کریں۔",
    "As a non-resident, pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "غیر مقیم ہونے کی وجہ سے، TDS کے بعد باقی ٹیکس ₹10,000 یا زیادہ ہو تو قسطوں میں ٹیکس ادا کریں۔",
    "You may not need to file a return.": "شاید آپ کو ریٹرن بھرنے کی ضرورت نہیں۔",
    "At 75 or more, with only pension and interest and all of it with the one bank that pays your pension, you can give that bank Form 125 (it replaced Form 12BBA) and it deducts your tax. You still have to file if you want a refund of excess tax or have other income.":
        "75 یا زیادہ عمر میں، اگر صرف پنشن اور سود ہے اور سب اسی ایک بینک میں ہے جو آپ کی پنشن دیتا ہے، تو آپ اس بینک کو Form 125 (اس نے Form 12BBA کی جگہ لی ہے) "
        "دے سکتے ہیں اور بینک آپ کا ٹیکس کاٹ لیتا ہے۔ زیادہ کٹے ٹیکس کا ریفنڈ چاہیے یا دیگر آمدنی ہے، تو پھر بھی ریٹرن بھرنا ہوگا۔",
    "The no-return rule for age 75 and over does not apply yet.": "75 اور اوپر کی عمر میں ریٹرن نہ بھرنے کا قاعدہ ابھی لاگو نہیں ہوتا۔",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity.":
        "اس کے لیے صرف پنشن اور سود ہونا چاہیے، سود اسی بینک سے جو آپ کی پنشن دیتا ہے، اور کرایہ، SCSS یا اینیوٹی جیسی کوئی دیگر آمدنی نہیں۔",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity. Tick the box if your pension and interest are with one bank.":
        "اس کے لیے صرف پنشن اور سود ہونا چاہیے، سود اسی بینک سے جو آپ کی پنشن دیتا ہے، اور کرایہ، SCSS یا اینیوٹی جیسی کوئی دیگر آمدنی نہیں۔ "
        "اگر آپ کی پنشن اور سود ایک ہی بینک میں ہیں تو خانے پر نشان لگائیں۔",
    "Taxed as salary": "تنخواہ کی طرح قابلِ ٹیکس", "Standard deduction on it": "اس پر معیاری کٹوتی",
    "Bank, co-operative and post office deposit interest": "بینک، کوآپریٹو بینک اور ڈاک خانے کے ڈپازٹ کا سود",
    "SCSS interest": "SCSS کا سود", "No standard deduction": "کوئی معیاری کٹوتی نہیں",
    "Rent after the 30% deduction": "30% کٹوتی کے بعد کرایہ",
    "New regime: income taxed at slab rates": "نیا نظام: سلیب شرحوں پر ٹیکس والی آمدنی",
    "New regime: tax with cess": "نیا نظام: سیس (cess) سمیت ٹیکس",
    "Old regime: income before deductions": "پرانا نظام: کٹوتیوں سے پہلے آمدنی",
    "Less 80TTB": "منہا: 80TTB", "Less other old-regime deductions": "منہا: پرانے نظام کی دیگر کٹوتیاں",
    "80C, 80D and the like": "80C، 80D وغیرہ",
    "Old regime: income taxed at slab rates": "پرانا نظام: سلیب شرحوں پر ٹیکس والی آمدنی",
    "Old regime: tax with cess": "پرانا نظام: سیس (cess) سمیت ٹیکس", "The cheaper regime": "سستا نظام",
    "Interest is taxable whether or not TDS was deducted; check your Form 26AS and AIS. Rent is shown after the 30% deduction with no municipal tax; add a deduction for interest on a house loan under old-regime deductions.":
        "سود پر ٹیکس لگتا ہے، چاہے TDS کٹا ہو یا نہیں؛ اپنا Form 26AS اور AIS جانچیں۔ کرایہ 30% کٹوتی کے بعد دکھایا گیا ہے، میونسپل ٹیکس کے بغیر؛ "
        "ہوم لون کے سود کی کٹوتی پرانے نظام کی کٹوتیوں میں جوڑیں۔",
}

P = [
    # senior-citizen-tax-calculator
    (r"^Your tax: <em>" + A + r"</em> in the (new|old) regime$", "آپ کا ٹیکس: <em>$1</em> ($2 نظام)"),
    (r"^Your tax: " + A + r" in the (new|old) regime$", "آپ کا ٹیکس: $1 ($2 نظام)"),
    (r"^No tax: <em>₹0</em> in the (new|old) regime$", "کوئی ٹیکس نہیں: <em>₹0</em> ($1 نظام)"),
    (r"^No tax: ₹0 in the (new|old) regime$", "کوئی ٹیکس نہیں: ₹0 ($1 نظام)"),
    (r"^The (new|old) regime is cheaper by " + A + r"\.$", "$1 نظام $2 سستا ہے۔"),
    (r"^" + A + r" of your bank, co-operative bank and post office deposit interest is deductible in the old regime(, SCSS interest included|)\. Annuities and other income are not counted\.$",
     "بینک، کوآپریٹو بینک اور ڈاک خانے کے ڈپازٹ کے آپ کے سود میں سے $1 پرانے نظام میں گھٹایا جا سکتا ہے$2۔ اینیوٹی اور دیگر آمدنی نہیں گنی جاتی۔"),
    (r"^If all your deposit interest of " + A + r" is with one bank, that bank deducts TDS at 10% on it \(" + A
     + r"\) because it is over ₹1 lakh, unless you give Form 121\. Interest with several banks is counted bank by bank\.$",
     "اگر ڈپازٹ کا آپ کا پورا سود $1 ایک ہی بینک میں ہے، تو وہ بینک اس پر 10% TDS ($2) کاٹتا ہے کیونکہ یہ ₹1 لاکھ سے زیادہ ہے، جب تک آپ Form 121 نہ دیں۔ "
     "کئی بینکوں کا سود ہر بینک میں الگ گنا جاتا ہے۔"),
    (r"^No TDS on your deposit interest of " + A + r" while it stays at or under ₹1 lakh a year with each bank, post office or co-operative bank\.$",
     "جب تک ہر بینک، ڈاک خانے یا کوآپریٹو بینک میں سود سال میں ₹1 لاکھ یا کم رہے، ڈپازٹ کے آپ کے $1 کے سود پر TDS نہیں کٹتا۔"),
    (r"^" + A + r" in the new regime, " + A + r" in the old, at most the pension$", "نئے نظام میں $1، پرانے میں $2، پنشن سے زیادہ نہیں"),
    (r"^" + A + r" × 70%$", "$1 × 70%"),
    (r"^Nil up to " + _RS + r"; rebate makes income up to " + _RS + r" tax-free$", "$1 تک صفر؛ چھوٹ (rebate) $2 تک کی آمدنی کو ٹیکس سے مستثنیٰ کرتی ہے"),
    (r"^Up to " + A + r" of deposit and SCSS interest$", "ڈپازٹ اور SCSS کے سود کے $1 تک"),
    (r"^Nil up to " + A + r" for your age$", "آپ کی عمر کے لیے $1 تک صفر"),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A + r" of income is tax-free\.$",
     "$1 سال کی عمر میں آپ $2 والے گروپ میں ہیں: پرانے نظام میں آمدنی کے پہلے $3 ٹیکس سے مستثنیٰ ہیں۔"),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A
     + r" of income is tax-free only for residents, so non-residents start at ₹2\.5 lakh\.$",
     "$1 سال کی عمر میں آپ $2 والے گروپ میں ہیں: پرانے نظام میں آمدنی کے پہلے $3 صرف مقیم افراد کے لیے ٹیکس سے مستثنیٰ ہیں، اس لیے غیر مقیم افراد پر ٹیکس ₹2.5 لاکھ سے اوپر شروع ہوتا ہے۔"),
    (r"^My tax as a senior citizen for (\d{4}-\d{2}): " + A + r" in the (new|old) regime\.$", "بزرگ شہری کے طور پر $1 کے لیے میرا ٹیکس: $2 ($3 نظام)۔"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "SCSS, annuity or rent":
        "SCSS، اینوئٹی یا کرایہ",
    "Open if you have any other income":
        "کوئی اور آمدنی ہو تو کھولیں",
})
