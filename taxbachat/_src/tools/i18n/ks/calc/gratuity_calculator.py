"""Kashmiri page ks/gratuity-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/leaving.py (the form, with its taxbox() fields), static/t/leave-gratuity.js with t/leave-lib.js."""
import config as C

from tools.i18n.ks.ui import SHORT
from tools.i18n.rx import A, U as _U, EM as _EM, EM2 as _EM2

Y = C.TAX_YEAR
_CO = "تُہُنٛد آجِر ہیٚکہِ TDS بیٚیہِ طریقہٕ کٹِتھ۔"

PAGE = dict(
    name="گریچویٹی کیلکولیٹر",
    title=f"گریچویٹی کیلکولیٹر کٲشرِس منٛز، {Y} | {C.SITE_NAME}",
    desc="نوکری شروٗع کرنٕچ تٲریخ، کٲمُک آخری دُہ تہٕ تنخواہ درج کٔرِو: تُہٕنٛز گریچویٹی کوٗتاہ بنان چھےٚ، امہِ منٛزٕ کوٗتاہ چھےٚ ٹیکس فری تہٕ باقی پؠٹھ کوٗتاہ ٹیکس لگہِ۔",
    blurb="نوکری ترٛاونہٕ وِزِ مِلنہٕ وٲلۍ گریچویٹی، امیُک ٹیکس فری حصہٕ تہٕ باقی پؠٹھ ٹیکس۔",
    h1="گریچویٹی کیلکولیٹر",
    lede="نوکری شروٗع کرنٕچ تٲریخ، کٲمُک آخری دُہ تہٕ تنخواہ درج کٔرِو، تہٕ ؤچھِو تُہٕنٛز گریچویٹی کوٗتاہ گژھہِ آسٕنۍ، توٚہۍ چھِوا امیُک حقدار بنیمٕتۍ، امہِ منٛزٕ کوٗتاہ چھےٚ ٹیکس فری تہٕ باقی پؠٹھ کوٗتاہ ٹیکس لگہِ۔",
    small=f"ٹیکس چھُ {Y} ہُنٛد، تہٕ گریچویٹی ہُنٛد ٹیکس لایق حصہٕ چھُ تُہٕنٛزِ درج کٔرمٕژِ تنخواہِ پؠٹھ تنخواہ مانِتھ جمع کرنہٕ آمُت۔ ٹیکس فری حد چھےٚ بُنیٲدی تنخواہ تہٕ مہنگٲیی بَتہٕ (DA) پؠٹھٕ نیران۔ قانونی رقم چھےٚ لیبر کوڈن (labour codes) ہٕنٛزِ اُجرتہِ پؠٹھٕ نیران، یۄس زیادٕ ہیٚکہِ آسِتھ۔ " + SHORT,
    secs=[("گریچویٹی کِتھٕ پٲٹھۍ نیران چھےٚ", [
        "نوکری شروٗع کرنٕچ تٲریخ پؠٹھٕ کٲمہِ کِس آخری دۄہس تام سروس گٔنٛزرِو۔ شیٚن رٮ۪تن کھوتہٕ زیادٕ اَدٕ ؤری چھُ پوٗرٕ ؤری گٔنٛزرنہٕ یِوان؛ شیٚن رٮ۪تن یا کم چھُ ترٛاونہٕ یِوان۔",
        "آخری رٮ۪تٕچ اُجرت: بُنیٲدی تنخواہ تہٕ مہنگٲیی بَتہٕ (DA)۔ لیبر کوڈن منٛز، اگر باقی بَتہٕ (HRA، سپیشل الاؤنس وغٲرٕ) کُل تنخواہِ ہٕنٛدِ اَڈٕ کھوتہٕ زیادٕ آسن، تیٚلہِ چھُ زیادٕ حصہٕ اُجرتس منٛز واپس جمع کرنہٕ یِوان، تاکہ اُجرت کُل تنخواہِ ہٕنٛدِ 50% کھوتہٕ کم آسہِ نہٕ۔",
        "فارمولا: پرٛتھ ؤرِیس خٲطرٕ 15 دۄہٕچ اُجرت، یعنی رٮ۪تھٕچ اُجرت × 15 ÷ 26 × سروسٕک ؤری۔ 26 چھِ رٮ۪تھٕک کٲمہِ دُہ۔",
        "قانونی زیادٕ کھوتہٕ زیادٕ حد چھےٚ ₹20 لَچھ۔ آجِر ہیٚکہِ پنٕنہِ مرضی سٟتۍ زیادٕ دِتھ، مگر پوٚرٕ کیریرس منٛز ₹20 لَچھ کھوتہٕ زیادٕ پؠٹھ چھُنہٕ کانٛہہ ٹیکس چھوٗٹ۔"]),
          ("کُس چھُ حقدار", [
        "زیادٕ تر لوکن خٲطرٕ لگاتار پانٛژھ ؤری سروس، ییٚلہِ توٚہۍ استعفیٰ دِیِو، ریٹائر گٔژِو یا نوکری پؠٹھٕ کڈنہٕ یِیِو۔",
        "مقرر مُدتٕچ (fixed-term) ملازم چھِ اَکہِ ؤرِیہِ پتہٕ حقدار: کوڈ آن سوشل سیکیورٹی، 2020 (21 نومبر 2025 پؠٹھٕ لاگوٗ) چھُ تِمن کٔرمٕژِ سروسہِ ہِسابہٕ گریچویٹی دِوان۔",
        "موت یا معذوری پؠٹھ چھےٚ نہٕ کانٛہہ کم از کم سروس: گریچویٹی چھےٚ توٚہۍ یا تُہٕنٛدِس نامزد انسانس (nominee) مِلان۔",
        "سخت بدسلوکی کِنۍ برخاستگی پؠٹھ ہیٚکہِ گریچویٹی کم یا رُکنہٕ یِتھ۔ یہِ چھُ قانونی سوال؛ کُنہِ وکیلس نِش پرٛژھِو۔"]),
          ("ٹیکس کِتھٕ پٲٹھۍ لگان چھُ", [
        "سرکٲری ملازم: پوٗرٕ گریچویٹی ٹیکس فری۔",
        "گریچویٹی قانونس تحت یِنہٕ وول پرائیویٹ آجِر: یِمن ترٛٮ۪ن منٛزٕ سارِوٕے کھوتہٕ کم چھُ ٹیکس فری: ₹20 لَچھ (پوٚرٕ کیریرس منٛز)، 15 ÷ 26 × آخری رٮ۪تٕچ بُنیٲدی تنخواہ تہٕ DA × ؤری، تہٕ یُس توٚہۍ مِلیوٚو۔",
        "قانونس نیبر پرائیویٹ آجِر: ₹20 لَچھ، پتمٮ۪ن 10 رٮ۪تن ہٕنٛز اوسط بُنیٲدی تنخواہ تہٕ DA ہُنٛد اَڈ × پوٗرٕ ؤری، تہٕ یُس مِلیوٚو، یِمن منٛزٕ سارِوٕے کھوتہٕ کم۔",
        "ٹیکس فری حصہٕ چھُ انکم ٹیکس ایکٹ، 2025 کِس سیکشن 19 (پرون سیکشن 10(10)) تحت دۄشوٕنی نظامن منٛز تنخواہِ منٛزٕ کم گژھان۔ باقی چھُ تُہٕنٛدٮ۪ن سلیب شرحن پؠٹھ تنخواہ ہِشہِ پٲٹھۍ ٹیکس لایق۔ نوکری دوران مِلمٕژ گریچویٹی چھےٚ پوٗرٕ ٹیکس لایق۔"])])

W = {}

E = {
    # gratuity-calculator: the form (tools/leaving.py, with its taxbox() fields)
    "Your job": "تُہٕنٛز نوکری",
    "Who is your employer": "تُہُنٛد آجِر کُس چھُ",
    "Shops, factories, mines, plantations, ports, railways and most establishments with 10 or more staff are covered. If unsure, choose the first.":
        "دُکان، کارخانہٕ، کان، باغات، بندرگاہ، ریلوے تہٕ 10 یا زیادٕ ملازمن وٲلۍ زیادٕ تر اِدارٕ چھِ شٲمِل۔ اگر یقین نہٕ آسہِ، ژٲرِو گۄڈنیُک۔",
    "A private employer covered by the gratuity law": "گریچویٹی قانونس تحت یِنہٕ وول پرائیویٹ آجِر",
    "A private employer not covered by it": "امہِ تحت نہٕ یِنہٕ وول پرائیویٹ آجِر",
    "Government (central, state or local body)": "سرکار (مرکزی، رِیاستی یا مقامی اِدارٕ)",
    "How your service ends": "تُہٕنٛز سروس کِتھٕ پٲٹھۍ ختم گژھان چھےٚ",
    "If you are still working, only the gratuity paid is needed, under What you actually received.":
        "اگر توٚہۍ وُنہِ کٲم کران چھِو، صرف دِتمٕژ گریچویٹی چھےٚ ضروری، ‘یُس توٚہۍ واقعی مِلیوٚو’ تَل۔",
    "Resignation, retirement or termination": "استعفیٰ، ریٹائرمنٹ یا برخاستگی",
    "A fixed-term contract ends": "مقرر مُدتُک کنٹریکٹ گژھان ختم",
    "Death or disablement": "موت یا معذوری",
    "Still working (paid during the job)": "وُنہِ کٲم کران (نوکری دوران مِلمٕژ)",
    "Date you joined": "نوکری شروٗع کرنٕچ تٲریخ",
    "Your last working day": "تُہُنٛد کٲمہِ ہُنٛد آخری دُہ",
    "The gratuity runs to the end of this day": "گریچویٹی چھےٚ یَتھ دۄہس ہٕنٛدِ آخرس تام گٔنٛزرنہٕ یِوان",
    "Your pay each month": "پرٛتھ رٮ۪تھ تُہٕنٛز تنخواہ",
    "Per month, in the last month you were paid": "رٮ۪تھس، آخری رٮ۪تس منٛز ییٚلہِ تنخواہ مِلیہٕ",
    "Dearness allowance": "مہنگٲیی بَتہٕ (DA)",
    "Per month, if your pay has it": "رٮ۪تھس، اگر تُہٕنٛزِ تنخواہِ منٛز آسہِ",
    "Total monthly pay, all allowances included": "رٮ۪تھٕچ کُل تنخواہ، سٲری بَتہٕ شٲمِل",
    "Basic, DA, HRA, special allowance, employer PF and the rest, before any deductions. Used for the 50% rule below.":
        "بُنیٲدی، DA، HRA، سپیشل الاؤنس، آجِر سُنٛد PF تہٕ باقی، کُنہِ تہِ کٹوتی برونٛہہ۔ بۄنِمِس 50% قاعدس خٲطرٕ ورتاونہٕ یِوان۔",
    "Apply the 50% rule of the labour codes": "لیبر کوڈن ہُنٛد 50% قاعدٕ لاگوٗ کٔرِو",
    "Under the codes, basic and DA must make up at least half of your total pay when working out gratuity. Untick to use basic and DA alone.":
        "کوڈن منٛز گژھہِ گریچویٹی حساب کرنہٕ وِزِ بُنیٲدی تہٕ DA کُل تنخواہِ ہُنٛد کم از کم اَڈ آسُن۔ صرف بُنیٲدی تہٕ DA ورتاونہٕ خٲطرٕ ہٹٲوِو نشان۔",
    "Average monthly basic and DA of the last 10 months": "پتمٮ۪ن 10 رٮ۪تن ہٕنٛز اوسط رٮ۪تھٕچ بُنیٲدی تنخواہ تہٕ DA",
    "Only for employers not covered by the law. Leave blank to use this month’s basic and DA.":
        "صرف تِمن آجِرن خٲطرٕ یِم قانونس تحت چھِ نہٕ۔ یَتھ رٮ۪تٕچ بُنیٲدی تہٕ DA ورتاونہٕ خٲطرٕ ترٛٲوِو خٲلی۔",
    "What you actually received, and earlier gratuity": "یُس توٚہۍ واقعی مِلیوٚو، تہٕ برونٛہِم گریچویٹی",
    "Gratuity your employer paid or offered": "گریچویٹی یۄس تُہٕنٛدِ آجِرن دِژ یا پیش کٔر",
    "Leave blank to use the amount worked out here. Government staff must enter it.":
        "یتیٚن حساب کٔرمٕژ رقم ورتاونہٕ خٲطرٕ ترٛٲوِو خٲلی۔ سرکٲری ملازمن چھےٚ یہِ درج کرٕنۍ۔",
    "Gratuity already treated as tax-free earlier in your career": "کیریرس منٛز برونٛہہ ٹیکس فری مانِنہٕ آمٕژ گریچویٹی",
    "From earlier employers. The ₹20 lakh limit is for your whole career.": "برونٛہِمٮ۪ن آجِرن پؠٹھٕ۔ ₹20 لَچھ ہٕنٛز حد چھےٚ تُہٕنٛدِس پوٚرٕ کیریرس خٲطرٕ۔",
    "Your tax this year": "یِمہِ ؤرِیہِ تُہُنٛد ٹیکس",
    "Your other salary this year": "یِمہِ ؤرِیہِ تُہٕنٛز باقی تنخواہ",
    "Gross salary from all employers this tax year, before the standard deduction, not counting the gratuity. Include pay for the months you already worked.":
        "یِمہِ ٹیکس ؤرِیہِ سارِنی آجِرن پؠٹھٕ کُل تنخواہ، سٹینڈرڈ کٹوتی برونٛہہ، گریچویٹی گٔنٛزرِتھ نہٕ۔ یِمن رٮ۪تن توٚہۍ پہلے کٲم کوٚر تِہٕنٛز تنخواہ تہِ کٔرِو شٲمِل۔",
    "Over 60 or 80 changes the old regime only": "60 یا 80 کھوتہٕ زیادٕ چھُ صرف پرون نظام بدلان",
    "Other income and deductions": "باقی آمدنی تہٕ کٹوتیہٕ",
    "Interest, rent after 30%, and so on": "سوٗد، 30% پتہٕ کرایہٕ، وغٲرٕ",
    "Deductions in the old regime": "پرٲنِس نظامس منٛز کٹوتیہٕ",
    "80C, 80D and the rest; ignored in the new regime": "80C، 80D تہٕ باقی؛ نٔوِس نظامس منٛز نظر انداز",
    "80C, 80D and the rest (now sections 123 to 154); ignored in the new regime": "80C، 80D تہٕ باقی (وۄنۍ سیکشن 123 پؠٹھٕ 154)؛ نٔوِس نظامس منٛز نظر انداز",  # R62 section numbers: add-only
    "Work out your full and final settlement": "پنُن فُل اینڈ فائنل سیٹلمنٹ حساب کٔرِو",
    "Leave encashment calculator": "لیو اِن کیشمنٹ کیلکولیٹر",
    # gratuity-calculator: what static/t/leave-gratuity.js writes
    "Enter your joining date and last day to see your gratuity.": "پنٕنۍ گریچویٹی وُچھنہٕ خٲطرٕ درج کٔرِو نوکری شروٗع کرنٕچ تٲریخ تہٕ آخری دُہ۔",
    "Enter the date you joined and your last working day.": "نوکری شروٗع کرنٕچ تٲریخ تہٕ کٲمُک آخری دُہ درج کٔرِو۔",
    "Now enter your last working day to see your gratuity.": "وۄنۍ گریچویٹی وُچھنہٕ خٲطرٕ درج کٔرِو کٲمُک آخری دُہ۔",
    "Your last working day must be on or after the day you joined.": "کٲمُک آخری دُہ گژھہِ نوکری شروٗع کرنہٕ دۄہہ یا امہِ پتہٕ آسُن۔",
    "Enter your monthly basic pay.": "پنٕنۍ رٮ۪تھٕچ بُنیٲدی تنخواہ درج کٔرِو۔",
    "Enter the gratuity you were paid while still in the job, under What you actually received.":
        "نوکری دوران یۄس گریچویٹی توٚہۍ مِلیہٕ سۄ کٔرِو ‘یُس توٚہۍ واقعی مِلیوٚو’ تَل درج۔",
    "Enter the gratuity you were paid. Government gratuity follows your service rules, so this page can’t work it out.":
        "یۄس گریچویٹی توٚہۍ مِلیہٕ سۄ کٔرِو درج۔ سرکٲری گریچویٹی چھےٚ تُہٕنٛدٮ۪ن سروس قاعدن مطٲبق، امہِ کِنۍ ہیٚکہِ نہٕ یہِ صفحہٕ امیُک حساب کٔرِتھ۔",
    "Gratuity paid": "دِتمٕژ گریچویٹی", "Gratuity received": "دِتمٕژ گریچویٹی",
    "Tax-free": "ٹیکس فری", "Taxable": "ٹیکس لایق", "Extra tax this year": "یِمہِ ؤرِیہِ اِضٲفی ٹیکس", "You keep": "تُہٕنٛدِ اَتھس روزِ",
    "Your service": "تُہٕنٛز سروس", "Years counted": "گٔنٛزرنہٕ آمٕتۍ ؤری",
    "A part year over six months counts as a full year": "شیٚن رٮ۪تن کھوتہٕ زیادٕ اَدٕ ؤری چھُ پوٗرٕ ؤری گٔنٛزرنہٕ یِوان",
    "Completed years only": "صرف پوٗرٕ ؤری",
    "Monthly wages": "رٮ۪تھٕچ اُجرت", "Average monthly salary": "اوسط رٮ۪تھٕچ تنخواہ",
    "Last 10 months’ basic and DA": "پتمٮ۪ن 10 رٮ۪تن ہٕنٛز بُنیٲدی تنخواہ تہٕ DA",
    "Gratuity by the formula": "فارمولا مطٲبق گریچویٹی",
    "Ceiling": "حد", "The legal ceiling is ₹20 lakh": "قانونی حد چھےٚ ₹20 لَچھ",
    "You have not qualified yet": "توٚہۍ چھِو نہٕ وُنہِ حقدار بنیمٕتۍ",
    "As above": "پؠٹھ کِنۍ ہِیُو", "The amount you entered": "یۄس رقم توٚہۍ درج کٔر", "As you entered it": "یِتھہٕ پٲٹھۍ توٚہۍ درج کوٚر",
    "Limit for tax-free": "ٹیکس فری حد", "₹20 lakh over your career": "تُہٕنٛدِس کیریرس منٛز ₹20 لَچھ",
    "Tax-free formula amount": "ٹیکس فری فارمولا رقم",
    "15 ÷ 26 × basic and DA × years": "15 ÷ 26 × بُنیٲدی تہٕ DA × ؤری",
    "15 ÷ 30 × average salary × completed years": "15 ÷ 30 × اوسط تنخواہ × پوٗرٕ ؤری",
    "Tax-free part": "ٹیکس فری حصہٕ",
    "The least of the limit, the formula amount and the amount paid": "حد، فارمولا رقم تہٕ دِتمٕژ رقم منٛزٕ سارِوٕے کھوتہٕ کم",
    "Taxable part": "ٹیکس لایق حصہٕ", "Added to your salary": "تُہٕنٛزِ تنخواہِ منٛز جمع",
    "Extra tax": "اِضٲفی ٹیکس",
    "Tax with the gratuity less tax without it, cess included": "گریچویٹی سٟتۍ ٹیکس منٛزٕ امہِ بغٲر ٹیکس کم کٔرِتھ، سیس شٲمِل",
    "Your gratuity": "تُہٕنٛز گریچویٹی", "Tax-free part plus taxable part": "ٹیکس فری حصہٕ تہٕ ٹیکس لایق حصہٕ",
    "No gratuity is due yet": "وُنہِ چھےٚ نہٕ کانٛہہ گریچویٹی واجِب",
    "Government employees pay no tax on gratuity, under both regimes.": "سرکٲری ملازم چھِ گریچویٹی پؠٹھ کانٛہہ ٹیکس نہٕ بَران، دۄشوٕنی نظامن منٛز۔",
    "Tax on it": "امہِ پؠٹھ ٹیکس", "All of it for government staff": "سرکٲری ملازمن خٲطرٕ سورُے",
    "None while you are still in the job": "نوکری دوران کیہہ نہٕ", "All of it, added to your salary": "سورُے، تُہٕنٛزِ تنخواہِ منٛز جمع",
    "“Gratuity paid while you are still in the job is taxed.” So the whole amount is taxed as salary.":
        "“نوکری دوران مِلمٕژ گریچویٹی پؠٹھ چھُ ٹیکس۔” امہِ کِنۍ چھےٚ سورُے رقم تنخواہ ہِشہِ پٲٹھۍ ٹیکس لایق۔",
    "<b>Still in the job.</b> The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "<b>وُنہِ نوکری منٛز۔</b> پانٛژن ؤرِیَن ہٕنٛز سروس، 15 دۄہُک فارمولا تہٕ ₹20 لَچھ حد چھےٚ نوکری ترٛاونہٕ وِزِ گریچویٹی پؠٹھ لاگوٗ، امہِ کِنۍ چھےٚ نہٕ یِمہٕ یتیٚن ورتاونہٕ یِوان۔",
    "Still in the job.": "وُنہِ نوکری منٛز۔",
    "The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "پانٛژن ؤرِیَن ہٕنٛز سروس، 15 دۄہُک فارمولا تہٕ ₹20 لَچھ حد چھےٚ نوکری ترٛاونہٕ وِزِ گریچویٹی پؠٹھ لاگوٗ، امہِ کِنۍ چھےٚ نہٕ یِمہٕ یتیٚن ورتاونہٕ یِوان۔",
    "<b>Fixed-term contract.</b> Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "<b>مقرر مُدتُک کنٹریکٹ۔</b> کوڈ آن سوشل سیکیورٹی تحت چھےٚ گریچویٹی اَکہِ ؤرِیہِ پتہٕ واجِب، تُہٕنٛزِ سروسہِ ہِسابہٕ۔",
    "Fixed-term contract.": "مقرر مُدتُک کنٹریکٹ۔",
    "Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "کوڈ آن سوشل سیکیورٹی تحت چھےٚ گریچویٹی اَکہِ ؤرِیہِ پتہٕ واجِب، تُہٕنٛزِ سروسہِ ہِسابہٕ۔",
    "The 50% rule.": "50% قاعدٕ۔", "Ceiling.": "حد۔",
    "less than a day": "اَکہِ دۄہہ کھوتہٕ کم",
}

P = [
    # gratuity-calculator: service as words (TB.leave.words) and the working
    (r"^" + _U + r", " + _U + r", " + _U + r"$", "$1, $2, $3"),
    (r"^" + _U + r", " + _U + r"$", "$1, $2"),
    (r"^(\d+) years?$", "$1 ؤری"),
    (r"^(\d+) days?$", "$1 دُہ"),
    (r"^From (\d{4}-\d{2}-\d{2}) to (\d{4}-\d{2}-\d{2}), counting the last day$", "$1 پؠٹھٕ $2 تام، آخری دُہ گٔنٛزرِتھ"),
    (r"^monthly wages × 15 ÷ 26 × (\d+) years$", "رٮ۪تھٕچ اُجرت × 15 ÷ 26 × $1 ؤری"),
    (r"^average monthly salary × 15 ÷ 30 × (\d+) completed years$", "اوسط رٮ۪تھٕچ تنخواہ × 15 ÷ 30 × $1 پوٗرٕ ؤری"),
    (r"^Basic and DA " + A + r" is under half of your total pay, so wages are 50% of " + A + r"$",
     "بُنیٲدی تہٕ DA $1 چھُ تُہٕنٛزِ کُل تنخواہِ ہٕنٛدِ اَڈٕ کھوتہٕ کم، امہِ کِنۍ چھےٚ اُجرت $2 ہُنٛد 50%"),
    (r"^You need (\d+) years of service for this kind of exit$", "یَتھ قسمٕچ نیٚرنہٕ خٲطرٕ چھِ $1 ؤری سروس ضروری"),
    (r"^₹20 lakh over your career, less " + A + r" used earlier$", "تُہٕنٛدِس کیریرس منٛز ₹20 لَچھ، برونٛہہ ورتاومُت $1 کم کٔرِتھ"),
    (r"^Your gratuity: " + _EM + A + _EM2 + r"$", "تُہٕنٛز گریچویٹی: $1$2$3"),
    (r"^All " + _EM + A + _EM2 + r" of this gratuity is taxable$", "یَتھ گریچویٹی ہُنٛد سورُے $1$2$3 چھُ ٹیکس لایق"),
    (r"^Your gratuity of " + _EM + A + _EM2 + r" is fully tax-free$", "تُہٕنٛز $1$2$3 گریچویٹی چھےٚ پوٗرٕ ٹیکس فری"),
    (r"^Gratuity paid while you are still in the job gets no tax-free part\. It is added to your salary, costing about " + A + r" in tax\.$",
     "نوکری دوران مِلمٕژِ گریچویٹی ہُنٛد چھُنہٕ کانٛہہ ٹیکس فری حصہٕ۔ یہِ چھےٚ تُہٕنٛزِ تنخواہِ منٛز جمع گژھان، تہٕ امہِ پؠٹھ لگہِ تقریباً $1 ٹیکس۔"),
    (r"^" + A + r" is tax-free and " + A + r" is taxed, costing about " + A + r" in tax\. Service counted: (.+)\.$",
     "$1 چھُ ٹیکس فری تہٕ $2 پؠٹھ ٹیکس، یُس تقریباً $3 ٹیکس بنان چھُ۔ گٔنٛزرنہٕ آمٕژ سروس: $4۔"),
    (r"^All of it is tax-free\. Service counted: (.+)\.$", "سورُے چھُ ٹیکس فری۔ گٔنٛزرنہٕ آمٕژ سروس: $1۔"),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A
     + r"\. You are close; ask HR whether they count your service as five years\.$",
     "تُہٕنٛز سروس چھےٚ $1، تہٕ یَتھ قسمٕچ نیٚرنہٕ خٲطرٕ چھِ $2 ؤری ضروری۔ آخری دۄہس تام دِیِہ فارمولا $3۔ توٚہۍ چھِو نزدیک؛ HR یَس پرٛژھِو زِ تِم چھا تُہٕنٛز سروس پانٛژھ ؤری گٔنٛزران۔"),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A + r"\.$",
     "تُہٕنٛز سروس چھےٚ $1، تہٕ یَتھ قسمٕچ نیٚرنہٕ خٲطرٕ چھِ $2 ؤری ضروری۔ آخری دۄہس تام دِیِہ فارمولا $3۔"),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without the taxable part, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "ٹیکس چھُ ٹیکس لایق حصس سٟتۍ تہٕ امہِ بغٲر تُہٕنٛدِ $1 ٹیکسُک فرق، $2 نظامٕچ شرحن پؠٹھ۔ " + _CO),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without it, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "ٹیکس چھُ امہِ سٟتۍ تہٕ امہِ بغٲر تُہٕنٛدِ $1 ٹیکسُک فرق، $2 نظامٕچ شرحن پؠٹھ۔ " + _CO),
    (r"^<b>The 50% rule\.</b> Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "<b>50% قاعدٕ۔</b> تُہٕنٛز بُنیٲدی تہٕ DA چھےٚ کُل تنخواہِ ہٕنٛدِ اَڈٕ کھوتہٕ کم، امہِ کِنۍ چھِ لیبر کوڈ تُہٕنٛز اُجرت $1 تام ہُرران۔ ٹیکس فری حصہٕ چھُ وُنہِ تہِ صرف بُنیٲدی تہٕ DA ($2) گٔنٛزران، امہِ کِنۍ چھُ گریچویٹی ہُنٛد $3 ٹیکس لایق۔"),
    (r"^Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "تُہٕنٛز بُنیٲدی تہٕ DA چھےٚ کُل تنخواہِ ہٕنٛدِ اَڈٕ کھوتہٕ کم، امہِ کِنۍ چھِ لیبر کوڈ تُہٕنٛز اُجرت $1 تام ہُرران۔ ٹیکس فری حصہٕ چھُ وُنہِ تہِ صرف بُنیٲدی تہٕ DA ($2) گٔنٛزران، امہِ کِنۍ چھُ گریچویٹی ہُنٛد $3 ٹیکس لایق۔"),
    (r"^<b>Ceiling\.</b> The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "<b>حد۔</b> فارمولا چھُ $1 دِوان، مگر قانونس تحت چھےٚ گریچویٹی ₹20 لَچھ تام محدود۔ آجِر یُس امہِ کھوتہٕ زیادٕ دِیہِ سُہ چھُ مرضی سٟتۍ، تہٕ امہِ پؠٹھ چھُ ٹیکس۔"),
    (r"^The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "فارمولا چھُ $1 دِوان، مگر قانونس تحت چھےٚ گریچویٹی ₹20 لَچھ تام محدود۔ آجِر یُس امہِ کھوتہٕ زیادٕ دِیہِ سُہ چھُ مرضی سٟتۍ، تہٕ امہِ پؠٹھ چھُ ٹیکس۔"),
    (r"^My gratuity works out at " + A + r", of which " + A + r" is tax-free\.$", "میٲنۍ گریچویٹی چھےٚ $1 بنان، یَتھ منٛزٕ $2 ٹیکس فری چھُ۔"),
    (r"^My gratuity paid while still in the job is " + A + r", all of it taxable\.$", "نوکری دوران مِلمٕژ میٲنۍ گریچویٹی چھےٚ $1، سٲری ٹیکس لایق۔"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "<b>Less than one year is not settled.</b> Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "<b>اَکہِ ؤرِیہِ کھوتہٕ کمچ کَتھ چھےٚنہٕ طَے۔</b> مقرر مُدت ختم گژھنس پؠٹھ چھُ سیکشن 53 پانٛژن ؤرِیَن ہُنٛد شرط ہٹاوان تہٕ اَکہِ ؤرِیُک کانٛہہ کم از کم حد چھُنہٕ ونان۔ مگر سرکٲرۍ پریس نوٹ چھِ ونان زِ گریچویٹی چھےٚ “اَکہِ ؤرِیہِ لگاتار سروسہِ پتہٕ” شروٗع گژھان۔ آجِر ہیٚکہِ اِنکار کٔرِتھ؛ تَس منٛگِو وَجہ لیٚکھِتھ۔",
    "This is for a written contract that ran to its end date. If you resigned early, the five-year wait may still apply.":
        "یہِ چھُ تَتھ لیٚکھِتھ کنٹریکٹس خٲطرٕ یُس پننہِ آخری تٲریخ تام چوٚل۔ اگر توٚہۍ برونٛہہ استعفیٰ دیُت، پانٛژن ؤرِیَن ہُنٛد شرط ہیٚکہِ تۆتہِ لٔگِتھ۔",
    "The Code does not spell out how to count part of a year, so treat this as an estimate. The tax shown on this page is on the main result, not on this figure.":
        "کوڈ چھُنہٕ صاف ونان زِ نامُکمَل ؤری کِتھہٕ پٲٹھۍ گنٛزراون، امہِ کِنۍ مٲنِو یہِ اَنٛدازٕ۔ یتھ صَفس پؠٹھ ہاونہٕ آمُت ٹیکس چھُ اصل نتیجس پؠٹھ، یتھ رقمس پؠٹھ نہٕ۔",
    "Contract ended, death, still working, government job":
        "کنٹریکٹ ختم، موت، وُنہِ کٲم کران، سرکٲرۍ نوکری",
    "DA and total pay. Can raise your gratuity":
        "DA تہٕ کُل تنخواہ۔ امہِ سٟتۍ ہیٚکہِ گریچویٹی ہُرِتھ",
    "Salary, regime and age":
        "تنخواہ، نظام تہٕ وٲنٛس",
    "Less than one year is not settled. Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "اَکہِ ؤرِیہِ کھوتہٕ کمچ کَتھ چھےٚنہٕ طَے۔ مقرر مُدت ختم گژھنس پؠٹھ چھُ سیکشن 53 پانٛژن ؤرِیَن ہُنٛد شرط ہٹاوان تہٕ اَکہِ ؤرِیُک کانٛہہ کم از کم حد چھُنہٕ ونان۔ مگر سرکٲرۍ پریس نوٹ چھِ ونان زِ گریچویٹی چھےٚ “اَکہِ ؤرِیہِ لگاتار سروسہِ پتہٕ” شروٗع گژھان۔ آجِر ہیٚکہِ اِنکار کٔرِتھ؛ تَس منٛگِو وَجہ لیٚکھِتھ۔",
})
P += [
    (r"^By exact time served: about (−?₹[\d,.]+)$",
     "سروسہِ ہٕنٛدِ ٹھیک وقتہٕ مُطٲبِق: تقریبن $1"),
    (r"^The Code on Social Security, 2020 says gratuity for a fixed-term contract is paid “on pro rata basis”: in step with the time you worked\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "کوڈ آن سوشل سیکیورٹی، 2020 چھُ ونان زِ مقرر مُدتٕکِس کنٹریکٹس چھےٚ گریچویٹی “تناسُبٕ کِس بُنیادس پؠٹھ” دِنہٕ یِوان: یوٗت وقت توٚہۍ کٲم کٔر، تمی ہِسابہٕ۔ ٹھیک $1 گنٛزرِتھ: $2 × 15 ÷ 26 × $3 ؤری = $4$5۔"),
    (r"^If the employee died, the Code on Social Security, 2020 says gratuity is paid “on pro rata basis”: in step with the time worked\. For disablement it does not say this\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "اگر مُلٲزِم گُزرٮ۪و، کوڈ آن سوشل سیکیورٹی، 2020 چھُ ونان زِ گریچویٹی چھےٚ “تناسُبٕ کِس بُنیادس پؠٹھ” دِنہٕ یِوان: یوٗت وقت کٲم کٔر، تمی ہِسابہٕ۔ معذوری خٲطرٕ چھُنہٕ یہِ تِتھ ونان۔ ٹھیک $1 گنٛزرِتھ: $2 × 15 ÷ 26 × $3 ؤری = $4$5۔"),
    (r"^, held to the (−?₹[\d,.]+) ceiling$",
     "، یُس $1 کِس زیادٕ کھوتہٕ زیادٕ حدس تام محدوٗد چھُ"),
    (r"^The main result on this page shows (−?₹[\d,.]+), because it counts whole years only\.$",
     "یتھ صَفس پؠٹھ چھُ اصل نتیجہٕ $1 ہاوان، تِکیازِ سُہ چھُ صرف پوٗرٕ ؤری گنٛزران۔"),
]
