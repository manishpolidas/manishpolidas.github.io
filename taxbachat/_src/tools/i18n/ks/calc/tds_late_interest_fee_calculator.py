"""Kashmiri page ks/tds-late-interest-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_late.py (the form; the rates in RATES, read here too), static/t/tds-late.js."""
import config as C

from tools.i18n.ks.ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, MON, RATE
from tools.tds_late import RATES

Y = C.TAX_YEAR
_R1, _R15 = f"{RATES['late_deduct'] * 100:g}%", f"{RATES['late_pay'] * 100:g}%"   # 1%, 1.5%
_FEE = f"₹{RATES['fee_day']:,}"                                                      # ₹200

PAGE = dict(
    name="TDS دیرُک سوٗد تہٕ لیٹ فیس",
    title=f"TDS دیرُک سوٗد تہٕ لیٹ فیس کیلکولیٹر، کٲشرِس منٛز | {C.SITE_NAME}",
    desc=f"TDS دیرِ سان کوٹ، کوٹُے نہٕ یا دیرِ سان جمع کوٚر؟ {_R1} تہٕ {_R15} رٮ۪تھٕک سوٗد تہٕ دیرِ سان بوٚرمتِس سٹیٹمنٹُک {_FEE} دۄہٕچ فیس، پرٛتھ قدمس سٟتۍ ؤچھِو۔",
    blurb=f"TDS دیرِ سان کٹنہٕ یا جمع کرنہٕ پؠٹھ {_R1} تہٕ {_R15} رٮ۪تھٕک سوٗد، تہٕ دیرِ سان بوٚرمتِس سٹیٹمنٹُک {_FEE} دۄہٕچ فیس۔",
    h1="TDS دیرُک سوٗد تہٕ لیٹ فیس کیلکولیٹر",
    lede="آجِر، کاروبار، کرایس پؠٹھ TDS کٹن وول کرایہٕ دار یا جایداد ہیٚنہٕ وول خٲطرٕ۔ TDS رقم، کٹنٕچ تٲریخ، توٚہۍ کر کوٹ تہٕ کر جمع کوٚر، تہٕ سٹیٹمنٹ کر بوٚر، یہِ درج کٔرِو۔ دیرِ ہٕنٛدِس پرٛتھ رٮ۪تس ہُنٛد سوٗد تہٕ لیٹ فیس ؤچھِو، حسابُک پرٛتھ قدم سان۔",
    small="1 اپریل 2026 پؠٹھٕ واجِب TDS خٲطرٕ، انکم ٹیکس ایکٹ، 2025 تحت، تِتھہٕ دِنہٕ وٲلِس خٲطرٕ یُس سرکٲری دفتر چھُنہٕ۔ TDS ہٕنٛز اَکھ رقم، اَکہِ لٹہِ جمع۔ سوٗد درج کٔرمٕژِ TDS رقمہِ پؠٹھ، نزدیکی روپیس تام۔ یہِ چھُ اَکھ ورک شیٹ (worksheet): مَنٛگنہٕ یِنہٕ وٲلۍ رقم چھےٚ TRACES پؠٹھ TDS ہٕنٛز پروسیسنگ مقرر کران۔ " + SHORT,
    secs=[("کیاہ لگان چھُ، تہٕ کر پؠٹھٕ", [
        f"TDS کوٹ نہٕ، یا دیرِ سان کوٹ: یَتھ تٲریخہِ کٹُن اوس تمہِ پؠٹھٕ کٹنٕچ تٲریخ تام، پرٛتھ رٮ۪تھ یا رٮ۪تُک حصہٕ {_R1} سوٗد (سیکشن 398(3)(a)(i)، پرون 201(1A)(i))۔",
        f"کوٹ، مگر دیرِ سان جمع کوٚر: کٹنٕچ تٲریخ پؠٹھٕ (جمعکِس آخری تٲریخہِ پؠٹھٕ نہٕ) جمع کرنٕچ تٲریخ تام، پرٛتھ رٮ۪تھ یا رٮ۪تُک حصہٕ {_R15} سوٗد (سیکشن 398(3)(a)(ii)، پرون 201(1A)(ii))۔",
        f"سٹیٹمنٹ دیرِ سان بوٚر: آخری تٲریخہِ پتہٕ دۄہہ پؠٹھٕ بَرنہٕ دۄہس تام دۄہس {_FEE}، سٹیٹمنٹٕکِس TDS تام محدود (سیکشن 427، پرون 234E)۔",
        "سوٗد چھُ سادٕ سوٗد۔ اَکِس TDS پؠٹھ ہیٚکن دۄشوٕنی حصہٕ لگِتھ۔ سوٗد چھُ سٹیٹمنٹ بَرنہٕ برونٛہہ بَرُن (سیکشن 398(3)(b))، تہٕ فیس تہِ (سیکشن 427(2)(b))۔"]),
          ("ورتاومٕژ آخری تٲریخہٕ", [
        "جمع، Form 138، 140، 144: یِنہٕ وٲلِس رٮ۪تس 7 تٲریخ تام؛ مارٕچس منٛز کٹمُت TDS 30 اپریل تام (انکم ٹیکس رولز، 2026 ہُنٛد رول 218(2))۔",
        "جمع تہٕ سٹیٹمنٹ، Form 141: کٹوتی ہٕنٛدِس رٮ۪تس ختم گژھنہٕ پؠٹھٕ 30 دۄہن اَندر (رول 218(3) تہٕ 219(5))۔",
        "ترٛیٚیہ رٮ۪تھٕک سٹیٹمنٹ، Form 138، 140، 144: 31 جوٗلایی (اپریل پؠٹھٕ جوٗن)، 31 اکتوبر (جوٗلایی پؠٹھٕ ستمبر)، 31 جنوری (اکتوبر پؠٹھٕ دسمبر)، 31 مئی (جنوری پؠٹھٕ مارٕچ) (رول 219(4))۔",
        "دیرِ سان کوٹمُت آسہِ تیٚلہِ چھےٚ جمع تہٕ سٹیٹمنٹٕچ تٲریخہٕ تَمہِ رٮ۪تہٕ پؠٹھٕ چلان یَتھ منٛز توٚہۍ واقعی کوٹ؛ کُنہِ تہِ نہٕ کوٹمُت آسہِ تیٚلہِ تَمہِ رٮ۪تہٕ پؠٹھٕ یَتھ منٛز TDS واجِب اوس۔ اگر تُہٕنٛدِس سٹیٹمنٹٕچ آخری تٲریخ بیٚیہ ٲس، مثلاً ہُرٲومٕژ، تیٚلہِ سۄ کٔرِو درج۔"]),
          ("رٮ۪تھ کِتھٕ پٲٹھۍ گٔنٛزرنہٕ یِوان", [
        "رٮ۪تُک حصہٕ چھُ پوٗرٕ رٮ۪تھ: سیکشن 398(3)(a) منٛز چھُ “every month or part of a month” لیکھِتھ، تہٕ رول 269(b) منٛز “any fraction of a month shall be deemed to be a full month”۔",
        "کُس رٮ۪تھ، یہِ چھُنہٕ متن مقرر کران۔ اَکِس پٔرنس منٛز چھِ سٲری کیلنڈر رٮ۪تھ گٔنٛزرنہٕ یِوان یِمن مُدت ژھۄپان چھےٚ: 31 مئی واجِب، 1 جوٗن کوٹ تیٚلہِ 2 رٮ۪تھ۔ دوٚیِمِس منٛز چھِ شروٗعٲتی تٲریخہِ پؠٹھٕ رٮ۪تھ گٔنٛزرنہٕ یِوان: 31 مئی پؠٹھٕ 1 جوٗن 1 رٮ۪تھ۔ یہِ صفحہٕ چھُ کیلنڈر رٮ۪تھ ہیوان، یَتھ تام نہٕ توٚہۍ بیٚیہ ژارِو، تہٕ دوٚیِمِس پٔرنُک نتیجہٕ تہِ ہاوان۔ پنٕنِس اکاؤنٹنٹس یا TRACES ہٕنٛدِس ڈیفالٹ خلاصس سٟتۍ جانٛچِو۔",
        "گول کرُن: رول 269(c) چھُ “payable by the assessee” سوٗدس خٲطرٕ رقم ₹100 کِس ضربس تام بۄن کران۔ TDS ہٕنٛز پروسیسنگ چھا یہِ دِنہٕ وٲلِس پؠٹھ لاگوٗ کران کِنہٕ نہٕ، یہِ چھُنہٕ پکٕ، امہِ کِنۍ چھُ صفحہٕ پوٚرٕ رقمہِ پؠٹھ حساب کران تہٕ الگ آسہِ تیٚلہِ گول کوٚرمُت عدد نوٹس منٛز ہاوان۔",
        "سٹیٹمنٹ دیرِ سان بَرنہٕ پؠٹھ ہیٚکہِ اسیسنگ آفیسر (Assessing Officer) ₹10,000 پؠٹھٕ ₹1,00,000 تام جُرمانہٕ تہِ لٲگِتھ (سیکشن 461، پرون 271H)؛ TDS، فیس تہٕ سوٗد بٔرِتھ آخری تٲریخہِ پتہٕ اَکِس رٮ۪تس اَندر سٹیٹمنٹ بَرِو تیٚلہِ دیرُک جُرمانہٕ نہٕ۔",
        "1 اپریل 2026 برونٛہہ واجِب TDS (اداییگی یا کریڈٹ، یُس گۄڈٕ آسہِ، 31 مارٕچ 2026 یا امہِ برونٛہہ) پؠٹھ چھُ 1961 ہُنٛد ایکٹ لاگوٗ (سیکشن 201(1A) تہٕ 234E)۔"])])

_HOW = r"(calendar months touched|months from the start date)"
_NM = r"(\d+ months?)"

W = {
    "calendar months touched": "ژھۄپمٕتۍ کیلنڈر رٮ۪تھ", "months from the start date": "شروٗعٲتی تٲریخہِ پؠٹھٕ رٮ۪تھ",
    "calendar months": "کیلنڈر رٮ۪تھ", "months counted from the start date": "شروٗعٲتی تٲریخہِ پؠٹھٕ گٔنٛزرمٕتۍ رٮ۪تھ",
    "for deducting late": "دیرِ سان کٹنہٕ خٲطرٕ", "for not deducting": "نہٕ کٹنہٕ خٲطرٕ", "for depositing late": "دیرِ سان جمع کرنہٕ خٲطرٕ",
    "late fee": "لیٹ فیس",
    ", the date you deducted it": "، توٚہۍ یَتھ تٲریخہِ کوٹ", ", the date you deposited it": "، توٚہۍ یَتھ تٲریخہِ جمع کوٚر",
    ", the date of the payee’s return (398(3)(c))": "، وصول کرن وٲلِس ہٕنٛدِس رِٹَرنٕچ تٲریخ (398(3)(c))",
}

E = {
    # tds-late-interest-fee-calculator: the form (tools/tds_late.py)
    "The TDS": "TDS", "TDS amount": "TDS رقم",
    "The tax that should have been deducted on this payment": "یَتھ اداییگی پؠٹھ یُس ٹیکس کٹُن اوس",
    "Date it should have been deducted": "یَتھ تٲریخہِ کٹُن اوس",
    "The date you paid or credited the amount, whichever came first": "یَتھ تٲریخہِ توٚہۍ رقم دِژ یا کریڈٹ کٔر، یۄس گۄڈٕ آسہِ",
    "Did you deduct it?": "چھا توٚہۍ کوٹ؟", "Yes, late": "آ، دیرِ سان", "Yes, on time": "آ، وقتس پؠٹھ", "No, not deducted": "نہٕ، کوٹ نہٕ",
    "Date you actually deducted it": "یَتھ تٲریخہِ توٚہۍ واقعی کوٹ", "Only if you deducted it late": "صرف اگر توٚہۍ دیرِ سان کوٹ",
    "Date you deposited it": "یَتھ تٲریخہِ توٚہۍ جمع کوٚر", "Or the day you plan to deposit it": "یا یَتھ دۄہہ توٚہۍ جمع کرنُک ارادٕ چھُ",
    "The statement": "سٹیٹمنٹ", "Statement or return": "سٹیٹمنٹ یا رِٹَرن",
    "This also sets the deposit due date": "یہِ چھُ جمعٕچ آخری تٲریخ تہِ مقرر کران",
    "Form 140: quarterly statement, payments to residents (old 26Q)": "Form 140: ترٛیٚیہ رٮ۪تھٕک سٹیٹمنٹ، رہائشیَن اداییگی (پرون 26Q)",
    "Form 138: quarterly statement, salary (old 24Q)": "Form 138: ترٛیٚیہ رٮ۪تھٕک سٹیٹمنٹ، تنخواہ (پرون 24Q)",
    "Form 144: quarterly statement, payments to non-residents (old 27Q)": "Form 144: ترٛیٚیہ رٮ۪تھٕک سٹیٹمنٹ، غٲر رہائشیَن اداییگی (پرون 27Q)",
    "Form 141: challan-cum-statement, rent or property bought by an individual, 194M payments, crypto":
        "Form 141: چالان کم سٹیٹمنٹ، کُنہِ فردن ہیوٚتمُت کرایہٕ یا جایداد، 194M اداییگی، کرِپٹو",
    "Due date of the statement": "سٹیٹمنٹٕچ آخری تٲریخ",
    "Blank: worked out from the Rules for the quarter or month of deduction": "خٲلی: کٹوتی ہٕنٛزِ ترٛیٚیہ رٮ۪تہِ یا رٮ۪تہِ خٲطرٕ رولن پؠٹھٕ حساب",
    "Date you filed it": "یَتھ تٲریخہِ توٚہۍ فائل کوٚر",
    "Or the day you plan to file it. Blank: no late fee is worked out": "یا یَتھ دۄہہ توٚہۍ فائل کرنُک ارادٕ چھُ۔ خٲلی: کانٛہہ لیٹ فیس حساب نہٕ",
    "TDS in the whole statement": "پوٚرٕ سٹیٹمنٹس منٛز TDS",
    "The fee can’t be more than this. Blank: the TDS amount above": "فیس ہیٚکہِ نہٕ امہِ کھوتہٕ زیادٕ آسِتھ۔ خٲلی: پؠٹھِم TDS رقم",
    "Counting months, and the payee’s own return": "رٮ۪تھ گٔنٛزرُن، تہٕ وصول کرن وٲلِس ہُنٛد پنُن رِٹَرن",
    "Count part of a month as": "رٮ۪تُک حصہٕ گٔنٛزرِو",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "ایکٹ چھُ وَنان “every month or part of a month” مگر یہِ نہٕ زِ کُس قسمُک رٮ۪تھ۔ کیلنڈر رٮ۪تھ چھِ برابر یا زیادٕ دِوان۔",
    "Each calendar month touched": "پرٛتھ ژھۄپمُت کیلنڈر رٮ۪تھ", "Months from the start date": "شروٗعٲتی تٲریخہِ پؠٹھٕ رٮ۪تھ",
    "Payee filed their return on": "وصول کرن وٲلۍ بوٚر پنُن رِٹَرن",
    "Only if you did not deduct, the payee has filed, counted this income and paid the tax, and an accountant certifies it in Form 149":
        "صرف اگر توٚہۍ کوٹ نہٕ، وصول کرن وٲلۍ چھُ فائل کوٚرمُت، یہِ آمدنی گٔنٛزرٲومٕژ تہٕ ٹیکس بوٚرمُت، تہٕ اکاؤنٹنٹ چھُ یہِ Form 149 منٛز تصدیق کران",
    "Interest and fee on this TDS": "یَتھ TDS پؠٹھ سوٗد تہٕ فیس",
    "Keep a TDS ledger for the year": "ؤرِیہِ خٲطرٕ TDS لیجر تھٲوِو", "Check the TDS rate and limit": "TDS شرح تہٕ حد جانٛچِو",
    # tds-late-interest-fee-calculator: results (static/t/tds-late.js)
    "The rates did not load. Reload the page.": "شرحہٕ آیہٕ نہٕ لوڈ۔ صفحہٕ دوبارٕ لوڈ کٔرِو۔",
    "Enter the TDS amount and the date it should have been deducted.": "TDS رقم تہٕ یَتھ تٲریخہِ کٹُن اوس سۄ درج کٔرِو۔",
    "The TDS amount can’t be below zero.": "TDS رقم ہیٚکہِ نہٕ صِفرٕ کھوتہٕ کم آسِتھ۔",
    "Enter the date the TDS should have been deducted: the date you paid or credited the amount, whichever came first.":
        "یَتھ تٲریخہِ TDS کٹُن اوس سۄ درج کٔرِو: یَتھ تٲریخہِ توٚہۍ رقم دِژ یا کریڈٹ کٔر، یۄس گۄڈٕ آسہِ۔",
    "Enter the date you actually deducted the TDS, or choose “Yes, on time” or “No, not deducted”.":
        "یَتھ تٲریخہِ توٚہۍ واقعی TDS کوٹ سۄ درج کٔرِو، یا ژٲرِو “آ، وقتس پؠٹھ” یا “نہٕ، کوٹ نہٕ”۔",
    "The date you deducted can’t be before the date it should have been deducted. If you deducted early, choose “Yes, on time”.":
        "کٹنٕچ تٲریخ ہیٚکہِ نہٕ کٹنہٕ لایق تٲریخہِ برونٛہہ آسِتھ۔ اگر توٚہۍ جلدی کوٹ، ژٲرِو “آ، وقتس پؠٹھ”۔",
    "Enter the date you deposited the TDS, or the day you plan to.": "یَتھ تٲریخہِ توٚہۍ TDS جمع کوٚر، یا جمع کرنُک ارادٕ چھُ، سۄ درج کٔرِو۔",
    "The deposit date can’t be before the date you deducted the TDS.": "جمعٕچ تٲریخ ہیٚکہِ نہٕ TDS کٹنٕچِ تٲریخہِ برونٛہہ آسِتھ۔",
    "The deposit date can’t be before the date the TDS should have been deducted.": "جمعٕچ تٲریخ ہیٚکہِ نہٕ TDS کٹنہٕ لایق تٲریخہِ برونٛہہ آسِتھ۔",
    "No interest or fee <em>on these dates</em>": "<em>یِمن تٲریخن پؠٹھ</em> سوٗد یا فیس نہٕ",
    "No interest or fee on these dates": "یِمن تٲریخن پؠٹھ سوٗد یا فیس نہٕ",
    "No interest or fee on these dates.": "یِمن تٲریخن پؠٹھ سوٗد یا فیس نہٕ۔",
    "TDS deducted and deposited on time and the statement filed by its due date.": "TDS وقتس پؠٹھ کوٹ تہٕ جمع کوٚر تہٕ سٹیٹمنٹ آخری تٲریخ تام فائل کوٚر۔",
    "TDS deducted and deposited on time.": "TDS وقتس پؠٹھ کوٹ تہٕ جمع کوٚر۔",
    "Late statement fee": "دیرِ سان سٹیٹمنٹٕچ فیس", "Days late": "دیرِ ہٕنٛدۍ دُہ", "Not entered": "درج کوٚرمُت نہٕ",
    "Deposit was due by": "جمعٕچ آخری تٲریخ", "Statement was due by": "سٹیٹمنٹٕچ آخری تٲریخ",
    "Pay the interest before you file the statement (section 398(3)(b)). Add the filing date to see any late fee.":
        "سٹیٹمنٹ فائل کرنہٕ برونٛہہ بَرِو سوٗد (سیکشن 398(3)(b))۔ کانٛہہ لیٹ فیس وُچھنہٕ خٲطرٕ ژٕھنِو فائلنگ تٲریخ۔",
    "Should have been deducted on": "کٹُن اوس", "The date of payment or credit, whichever came first": "اداییگی یا کریڈٹٕچ تٲریخ، یۄس گۄڈٕ آسہِ",
    "Interest for deducting late, 398(3)(a)(i), old 201(1A)": "دیرِ سان کٹنُک سوٗد، 398(3)(a)(i)، پرون 201(1A)",
    "Interest for not deducting, 398(3)(a)(i), old 201(1A)": "نہٕ کٹنُک سوٗد، 398(3)(a)(i)، پرون 201(1A)",
    "Deducted on time, so nothing is charged": "وقتس پؠٹھ کوٹ، امہِ کِنۍ کیہہ نہٕ",
    "Deposit due date": "جمعٕچ آخری تٲریخ",
    "The 7th of the next month after you deducted it (rule 218)": "کٹنہٕ پتہٕ یِنہٕ وٲلِس رٮ۪تس 7 تٲریخ (رول 218)",
    "The 7th of the next month after the TDS fell due (rule 218)": "TDS واجِب گژھنہٕ پتہٕ یِنہٕ وٲلِس رٮ۪تس 7 تٲریخ (رول 218)",
    "30 April, for March after you deducted it (rule 218)": "30 اپریل، مارٕچس خٲطرٕ، کٹنہٕ پتہٕ (رول 218)",
    "30 April, for March after the TDS fell due (rule 218)": "30 اپریل، مارٕچس خٲطرٕ، TDS واجِب گژھنہٕ پتہٕ (رول 218)",
    "30 days from the end of the month after you deducted it (rule 218)": "کٹنہٕ پتہٕ رٮ۪تہِ کِس آخرٕ پؠٹھٕ 30 دُہ (رول 218)",
    "30 days from the end of the month after the TDS fell due (rule 218)": "TDS واجِب گژھنہٕ پتہٕ رٮ۪تہِ کِس آخرٕ پؠٹھٕ 30 دُہ (رول 218)",
    "Interest for depositing late, 398(3)(a)(ii)": "دیرِ سان جمع کرنُک سوٗد، 398(3)(a)(ii)",
    "Interest for depositing late, 398(3)(a)(ii), old 201(1A)": "دیرِ سان جمع کرنُک سوٗد، 398(3)(a)(ii)، پرون 201(1A)",
    "Nothing was deducted, so this part does not apply": "کیہہ کوٹ نہٕ، امہِ کِنۍ چھُنہٕ یہِ حصہٕ لاگوٗ",
    "Statement due date": "سٹیٹمنٹٕچ آخری تٲریخ",
    "Form 141: 30 days from the end of the month (rule 219(5))": "Form 141: رٮ۪تہِ کِس آخرٕ پؠٹھٕ 30 دُہ (رول 219(5))",
    "Late fee, section 427, old 234E": "لیٹ فیس، سیکشن 427، پرون 234E",
    "Enter the date you filed or plan to file to work it out": "حساب کرنہٕ خٲطرٕ فائل کرنٕچ یا ارادٕچ تٲریخ درج کٔرِو",
    "Interest and fee in all": "کُل سوٗد تہٕ فیس",
    "The 1% runs to the payee’s return only if you are not treated as in default: the payee included the income, paid the tax, and an accountant certifies it in Form 149 (section 398(2)).":
        "1% چھُ وصول کرن وٲلِس ہٕنٛدِس رِٹَرنس تام صرف تیٚلہِ چلان ییٚلہِ توٚہۍ ڈیفالٹس منٛز مانِنہٕ یِیِو نہٕ: وصول کرن وٲلۍ کٔر آمدنی شٲمِل، ٹیکس بوٚر، تہٕ اکاؤنٹنٹ چھُ یہِ Form 149 منٛز تصدیق کران (سیکشن 398(2))۔",
    "The Act runs the 1% to the date the tax “is deducted”. Where it never was, we count to the date you deposit it. That reading is not confirmed; if the payee has filed and paid, see the optional box for the payee’s return.":
        "ایکٹ چھُ 1% تَتھ تٲریخس تام چلاوان ییٚلہِ ٹیکس “is deducted”۔ یتیٚن یہِ کُنہِ تہِ نہٕ کوٹ، تتہِ چھِ أسۍ جمع کرنٕچ تٲریخ تام گٔنٛزران۔ یہِ پٔرُن چھُنہٕ پکٕ؛ اگر وصول کرن وٲلۍ فائل تہٕ ٹیکس بوٚر، تیٚلہِ ؤچھِو وصول کرن وٲلِس ہٕنٛدِس رِٹَرنُک اختیٲری ڈبہٕ۔",
    "The statement date follows the month the TDS fell due. If your statement for it was due on another date, enter it.":
        "سٹیٹمنٹٕچ تٲریخ چھےٚ TDS واجِب گژھنہٕ وٲلِس رٮ۪تس پؠٹھ چلان۔ اگر امیُک تُہُنٛد سٹیٹمنٹ بیٚیہِ تٲریخہِ واجِب اوس، سۄ کٔرِو درج۔",
}

P = [
    # tds-late-interest-fee-calculator (static/t/tds-late.js)
    (r"^Interest and fee: " + EM + A + EM2 + r"$", "سوٗد تہٕ فیس: $1$2$3"),
    (r"^(.+)\. Months counted as " + _HOW + r"\.$", "$1۔ رٮ۪تھ گٔنٛزرنہٕ آمٕتۍ: $2۔"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee), (.+)$", "$2 $1, $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee) and (.+)$", "$2 $1 تہٕ $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee)$", "$2 $1"),
    (r"^Deducting late, " + RATE + r" a month$", "دیرِ سان کٹُن، رٮ۪تھس $1"),
    (r"^Depositing late, " + RATE + r" a month$", "دیرِ سان جمع کرُن، رٮ۪تھس $1"),
    (r"^<b>Penalty risk\.</b> Filed more than a month after " + D + r", so the Assessing Officer may also impose a penalty of " + A + r" to " + A
     + r" \(section 461, old 271H\)\.$",
     "<b>جُرمانہٕ ہُنٛد خطرٕ۔</b> $1 پتہٕ اَکِس رٮ۪تس کھوتہٕ زیادٕ پتہٕ فائل کوٚر، امہِ کِنۍ ہیٚکہِ اسیسنگ آفیسر $2 پؠٹھٕ $3 تام جُرمانہٕ تہِ لٲگِتھ (سیکشن 461، پرون 271H)۔"),
    (r"^<b>No penalty for the delay</b> if the TDS, the fee and the interest are paid before you file, and you file by " + D + r" \(section 461\(2\)\)\.$",
     "<b>دیرُک جُرمانہٕ نہٕ</b> اگر TDS، فیس تہٕ سوٗد فائل کرنہٕ برونٛہہ بٔرِتھ آسن، تہٕ توٚہۍ $1 تام فائل کٔرِو (سیکشن 461(2))۔"),
    (r"^" + D + r" to " + D + r"(, the date you deducted it|, the date you deposited it|, the date of the payee’s return \(398\(3\)\(c\)\)): " + _NM
     + r" \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$", "$1 پؠٹھٕ $2 تام$3: $4 ($5)۔ $6 × $7 × $8"),
    (r"^Deposited on " + D + r", by the due date, so nothing is charged$", "$1 جمع کوٚر، آخری تٲریخ تام، امہِ کِنۍ کیہہ نہٕ"),
    (r"^Deposited on " + D + r", after the due date, so interest runs from the date of deduction, " + D + r": " + _NM + r" \(" + _HOW + r"\)\. "
     + A + r" × " + RATE + r" × (\d+)$",
     "$1 جمع کوٚر، آخری تٲریخہِ پتہٕ، امہِ کِنۍ چھُ سوٗد کٹنٕچ تٲریخ، $2، پؠٹھٕ چلان: $3 ($4)۔ $5 × $6 × $7"),
    (r"^Form (\d{3}): the quarter’s due date \(rule 219\(4\)\)$", "Form $1: ترٛیٚیہ رٮ۪تہِ ہٕنٛز آخری تٲریخ (رول 219(4))"),
    (r"^Filed on " + D + r", by the due date, so no fee$", "$1 فائل کوٚر، آخری تٲریخ تام، امہِ کِنۍ فیس نہٕ"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", capped at the tax deductible, " + A + r"$",
     "$1 پؠٹھٕ $2 تام: $3 × $4 = $5، کٹنہٕ لایق ٹیکسس تام محدود، $6"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", under the cap of " + A + r"$",
     "$1 پؠٹھٕ $2 تام: $3 × $4 = $5، $6 کِس حدس اَندر"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of " + A
     + r" \((.+)\), " + A + r" in all\. The Act does not say which month it means\.$",
     "<b>گٔنٛزرنُک بیٚیہ طریقہٕ۔</b> $1 سٟتۍ چھُ سوٗد $3 بجاے $2 ($4)، کُل $5۔ ایکٹ چھُنہٕ وَنان زِ کُس رٮ۪تھ چھُ مطلب۔"),
    (r"^" + _NM + r" at " + RATE + r", " + _NM + r" at " + RATE + r"$", "$2 پؠٹھ $1، $4 پؠٹھ $3"),
    (r"^" + _NM + r" at " + RATE + r"$", "$2 پؠٹھ $1"),
    (r"^If the TDS is rounded down to " + A + r" first \(rule 269\(c\), not confirmed for TDS interest\), the interest is " + A + r"\.$",
     "اگر TDS گۄڈٕ $1 تام بۄن گول کرنہٕ یِیہ (رول 269(c)، TDS سوٗدس خٲطرٕ پکٕ نہٕ)، تیٚلہِ چھُ سوٗد $2۔"),
    (r"^The deposit and statement dates follow (" + MON + r"), the month you deducted\. If your statement for that payment was due on another date, enter it\.$",
     "جمع تہٕ سٹیٹمنٹٕچ تٲریخہٕ چھےٚ $1 پؠٹھ چلان، یَتھ رٮ۪تس منٛز توٚہۍ کوٹ۔ اگر امہِ اداییگی ہُنٛد تُہُنٛد سٹیٹمنٹ بیٚیہِ تٲریخہِ واجِب اوس، سۄ کٔرِو درج۔"),
    (r"^The TDS in the whole statement can’t be less than this TDS, so the cap is " + A + r"\.$",
     "پوٚرٕ سٹیٹمنٹس منٛز TDS ہیٚکہِ نہٕ یَتھ TDS کھوتہٕ کم آسِتھ، امہِ کِنۍ چھےٚ حد $1۔"),
    (r"^This works under the Income-tax Act, 2025, for TDS due from " + D + r"\. Where the payment or credit was on or before 31 March 2026, the 1961 Act applies \(sections 201\(1A\) and 234E\)\.$",
     "یہِ چھُ انکم ٹیکس ایکٹ، 2025 تحت کٲم کران، $1 پؠٹھٕ واجِب TDS خٲطرٕ۔ یتیٚن اداییگی یا کریڈٹ 31 مارٕچ 2026 یا امہِ برونٛہہ اوس، تتہِ چھُ 1961 ہُنٛد ایکٹ لاگوٗ (سیکشن 201(1A) تہٕ 234E)۔"),
    (r"^TDS late interest and fee: " + A + r" \(" + A + r" for deducting late, " + A + r" for depositing late, " + A + r" late fee\)\. Worked out on TaxBachat; not advice\.$",
     "TDS دیرُک سوٗد تہٕ فیس: $1 (دیرِ سان کٹنہٕ خٲطرٕ $2، دیرِ سان جمع کرنہٕ خٲطرٕ $3، لیٹ فیس $4)۔ TaxBachat پؠٹھ حساب کوٚرمُت؛ مشورٕ نہٕ۔"),
]
