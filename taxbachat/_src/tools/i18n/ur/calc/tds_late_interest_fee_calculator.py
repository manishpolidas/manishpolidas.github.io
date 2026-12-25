"""Urdu page hi/tds-late-interest-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_late.py (the form; the rates in RATES, read here too), static/t/tds-late.js."""
import config as C

from tools.i18n.ur.ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, MON, RATE
from tools.tds_late import RATES

Y = C.TAX_YEAR
_R1, _R15 = f"{RATES['late_deduct'] * 100:g}%", f"{RATES['late_pay'] * 100:g}%"   # 1%, 1.5%
_FEE = f"₹{RATES['fee_day']:,}"                                                      # ₹200

PAGE = dict(
    name="TDS تاخیر کا سود اور لیٹ فیس",
    title=f"TDS تاخیر کا سود اور لیٹ فیس کیلکولیٹر، اردو میں | {C.SITE_NAME}",
    desc=f"TDS دیر سے کاٹا، کاٹا ہی نہیں یا دیر سے جمع کیا؟ {_R1} اور {_R15} ماہانہ سود اور دیر سے بھرے اسٹیٹمنٹ کی "
         f"{_FEE} روزانہ فیس، ہر قدم کے ساتھ دیکھیں۔",
    blurb=f"TDS دیر سے کاٹنے یا جمع کرنے پر {_R1} اور {_R15} ماہانہ سود، اور دیر سے بھرے اسٹیٹمنٹ کی {_FEE} روزانہ فیس۔",
    h1="TDS تاخیر کا سود اور لیٹ فیس کیلکولیٹر",
    lede="آجر، کاروبار، کرائے پر TDS کاٹنے والے کرایہ دار یا جائیداد خریدنے والے کے لیے۔ TDS کی رقم، اسے کاٹنے کی تاریخ، "
         "آپ نے کب کاٹا اور کب جمع کیا، اور اسٹیٹمنٹ کب بھرا، یہ درج کریں۔ تاخیر کے ہر مہینے کا سود اور لیٹ فیس دیکھیں، حساب کے "
         "ہر قدم کے ساتھ۔",
    small="1 اپریل 2026 سے واجب TDS کے لیے، انکم ٹیکس ایکٹ، 2025 کے تحت، ایسے ادا کنندہ کے لیے جو سرکاری دفتر نہیں ہے۔ TDS کی ایک "
          "رقم، ایک ہی بار میں جمع۔ سود درج کی گئی TDS رقم پر، قریب ترین روپے تک۔ یہ ایک ورک شیٹ (worksheet) ہے: مانگی جانے والی "
          "رقم TRACES پر TDS کی پروسیسنگ طے کرتی ہے۔ " + SHORT,
    secs=[("کیا لگتا ہے، اور کب سے", [
        f"TDS کاٹا نہیں، یا دیر سے کاٹا: جس تاریخ کو کاٹنا تھا اس سے کاٹنے کی تاریخ تک، ہر مہینے یا مہینے کے حصے کا {_R1} سود "
        "(دفعہ 398(3)(a)(i)، پرانی 201(1A)(i))۔",
        f"کاٹا، لیکن دیر سے جمع کیا: کاٹنے کی تاریخ سے (جمع کی آخری تاریخ سے نہیں) جمع کرنے کی تاریخ تک، ہر مہینے یا مہینے کے "
        f"حصے کا {_R15} سود (دفعہ 398(3)(a)(ii)، پرانی 201(1A)(ii))۔",
        f"اسٹیٹمنٹ دیر سے بھرا: آخری تاریخ کے اگلے دن سے بھرنے کے دن تک {_FEE} روزانہ، اسٹیٹمنٹ کے TDS تک محدود (دفعہ 427، پرانی 234E)۔",
        "سود سادہ سود ہے۔ ایک ہی TDS پر دونوں حصے لگ سکتے ہیں۔ سود اسٹیٹمنٹ بھرنے سے پہلے ادا کرنا ہوتا ہے (دفعہ 398(3)(b))، "
        "اور فیس بھی (دفعہ 427(2)(b))۔"]),
          ("استعمال کی گئی آخری تاریخیں", [
        "جمع، Form 138، 140، 144: اگلے مہینے کی 7 تاریخ تک؛ مارچ میں کٹا TDS 30 اپریل تک (انکم ٹیکس رولز، 2026 کا قاعدہ 218(2))۔",
        "جمع اور اسٹیٹمنٹ، Form 141: کٹوتی کے مہینے کے ختم ہونے سے 30 دن کے اندر (قاعدہ 218(3) اور 219(5))۔",
        "سہ ماہی اسٹیٹمنٹ، Form 138، 140، 144: 31 جولائی (اپریل سے جون)، 31 اکتوبر (جولائی سے ستمبر)، 31 جنوری (اکتوبر سے "
        "دسمبر)، 31 مئی (جنوری سے مارچ) (قاعدہ 219(4))۔",
        "دیر سے کاٹا ہو تو جمع اور اسٹیٹمنٹ کی تاریخیں اس مہینے سے چلتی ہیں جس میں آپ نے اصل میں کاٹا؛ کبھی نہ کاٹا ہو تو اس مہینے سے "
        "جس میں TDS واجب تھا۔ آپ کے اسٹیٹمنٹ کی آخری تاریخ مختلف رہی ہو، جیسے بڑھائی گئی ہو، تو اسے درج کریں۔"]),
          ("مہینے کیسے گنے جاتے ہیں", [
        "مہینے کا حصہ پورا مہینہ ہے: دفعہ 398(3)(a) میں “every month or part of a month” لکھا ہے، اور قاعدہ 269(b) میں “any "
        "fraction of a month shall be deemed to be a full month”۔",
        "کون سا مہینہ، یہ متن طے نہیں کرتا۔ ایک تشریح میں مدت جن کیلنڈر مہینوں کو چھوتی ہے وہ سب گنے جاتے ہیں: 31 مئی کو واجب، "
        "1 جون کو کاٹا تو 2 مہینے۔ دوسری میں شروع کی تاریخ سے مہینے گنے جاتے ہیں: 31 مئی سے 1 جون 1 مہینہ۔ یہ صفحہ کیلنڈر مہینے "
        "لیتا ہے، جب تک آپ دوسرا نہ چنیں، اور دوسری تشریح کا نتیجہ بھی دکھاتا ہے۔ اپنے اکاؤنٹنٹ یا TRACES کے ڈیفالٹ خلاصے سے "
        "جانچ لیں۔",
        "راؤنڈنگ: قاعدہ 269(c) “payable by the assessee” سود کے لیے رقم کو ₹100 کے گُنک تک نیچے کرتا ہے۔ TDS کی پروسیسنگ "
        "ادا کنندہ پر اسے لگاتی ہے یا نہیں، یہ یقینی نہیں، اس لیے صفحہ پوری رقم پر حساب لگاتا ہے اور فرق ہو تو راؤنڈ کیا ہوا "
        "عدد نوٹ میں دکھاتا ہے۔",
        "اسٹیٹمنٹ دیر سے بھرنے پر اسیسنگ آفیسر (Assessing Officer) ₹10,000 سے ₹1,00,000 تک جرمانہ بھی لگا سکتا ہے "
        "(دفعہ 461، پرانی 271H)؛ TDS، فیس اور سود ادا کر کے آخری تاریخ کے ایک مہینے کے اندر اسٹیٹمنٹ بھر دیں تو تاخیر کا جرمانہ "
        "نہیں۔",
        "1 اپریل 2026 سے پہلے واجب TDS (ادائیگی یا کریڈٹ، جو پہلے ہو، 31 مارچ 2026 یا اس سے پہلے) پر 1961 کا ایکٹ لاگو ہے "
        "(دفعات 201(1A) اور 234E)۔"])])

_HOW = r"(calendar months touched|months from the start date)"
_NM = r"(\d+ months?)"

W = {
    "calendar months touched": "چھوئے گئے کیلنڈر مہینے", "months from the start date": "شروع کی تاریخ سے گنے مہینے",
    "calendar months": "کیلنڈر مہینوں", "months counted from the start date": "شروع کی تاریخ سے گنے مہینوں",
    "for deducting late": "دیر سے کاٹنے کا", "for not deducting": "نہ کاٹنے کا", "for depositing late": "دیر سے جمع کرنے کا",
    "late fee": "لیٹ فیس",
    ", the date you deducted it": " (جس دن آپ نے کاٹا)", ", the date you deposited it": " (جس دن آپ نے جمع کیا)",
    ", the date of the payee’s return (398(3)(c))": " (وصول کنندہ کے ریٹرن کی تاریخ، 398(3)(c))",
}

E = {
    # tds-late-interest-fee-calculator: the form (tools/tds_late.py)
    "The TDS": "TDS", "TDS amount": "TDS کی رقم",
    "The tax that should have been deducted on this payment": "اس ادائیگی پر جتنا ٹیکس کاٹا جانا چاہیے تھا",
    "Date it should have been deducted": "جس تاریخ کو کاٹنا تھا",
    "The date you paid or credited the amount, whichever came first": "جس دن آپ نے رقم دی یا کھاتے میں ڈالی، جو پہلے ہوا",
    "Did you deduct it?": "کیا آپ نے کاٹا؟", "Yes, late": "ہاں، دیر سے", "Yes, on time": "ہاں، وقت پر", "No, not deducted": "نہیں، نہیں کاٹا",
    "Date you actually deducted it": "جس دن آپ نے اصل میں کاٹا", "Only if you deducted it late": "صرف تب، جب آپ نے دیر سے کاٹا",
    "Date you deposited it": "جس دن آپ نے جمع کیا", "Or the day you plan to deposit it": "یا جس دن جمع کرنے کا ارادہ ہے",
    "The statement": "اسٹیٹمنٹ", "Statement or return": "اسٹیٹمنٹ یا ریٹرن",
    "This also sets the deposit due date": "اسی سے جمع کی آخری تاریخ بھی طے ہوتی ہے",
    "Form 140: quarterly statement, payments to residents (old 26Q)": "Form 140: سہ ماہی اسٹیٹمنٹ، مقیم افراد کو ادائیگیاں (پرانا 26Q)",
    "Form 138: quarterly statement, salary (old 24Q)": "Form 138: سہ ماہی اسٹیٹمنٹ، تنخواہ (پرانا 24Q)",
    "Form 144: quarterly statement, payments to non-residents (old 27Q)": "Form 144: سہ ماہی اسٹیٹمنٹ، غیر مقیم افراد کو ادائیگیاں (پرانا 27Q)",
    "Form 141: challan-cum-statement, rent or property bought by an individual, 194M payments, crypto":
        "Form 141: چالان کم اسٹیٹمنٹ، کسی فرد کا کرایہ یا جائیداد کی خریداری، 194M ادائیگیاں، کرپٹو",
    "Due date of the statement": "اسٹیٹمنٹ کی آخری تاریخ",
    "Blank: worked out from the Rules for the quarter or month of deduction": "خالی چھوڑیں تو کٹوتی کی سہ ماہی یا مہینے سے، قواعد کے حساب سے نکالی جاتی ہے",
    "Date you filed it": "جس دن آپ نے بھرا",
    "Or the day you plan to file it. Blank: no late fee is worked out": "یا جس دن بھرنے کا ارادہ ہے۔ خالی چھوڑیں تو لیٹ فیس نہیں نکالی جاتی",
    "TDS in the whole statement": "پورے اسٹیٹمنٹ کا TDS",
    "The fee can’t be more than this. Blank: the TDS amount above": "فیس اس سے زیادہ نہیں ہو سکتی۔ خالی چھوڑیں تو اوپر کی TDS رقم",
    "Counting months, and the payee’s own return": "مہینے کیسے گنیں، اور وصول کنندہ کا اپنا ریٹرن",
    "Count part of a month as": "مہینے کے حصے کو کیسے گنیں",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "ایکٹ “every month or part of a month” کہتا ہے، لیکن یہ نہیں کہ کون سا مہینہ۔ کیلنڈر مہینوں سے اتنا ہی یا زیادہ بنتا ہے۔",
    "Each calendar month touched": "چھوا گیا ہر کیلنڈر مہینہ", "Months from the start date": "شروع کی تاریخ سے مہینے",
    "Payee filed their return on": "وصول کنندہ نے ریٹرن اس دن بھرا",
    "Only if you did not deduct, the payee has filed, counted this income and paid the tax, and an accountant certifies it in Form 149":
        "صرف تب، جب آپ نے نہیں کاٹا، اور وصول کنندہ نے ریٹرن بھر کر یہ آمدنی گنی اور ٹیکس ادا کیا، اور اکاؤنٹنٹ Form 149 میں اس کا سرٹیفکیٹ دیتا ہے",
    "Interest and fee on this TDS": "اس TDS پر سود اور فیس",
    "Keep a TDS ledger for the year": "سال بھر کا TDS کھاتہ رکھیں", "Check the TDS rate and limit": "TDS کی شرح اور حد دیکھیں",
    # tds-late-interest-fee-calculator: results (static/t/tds-late.js)
    "The rates did not load. Reload the page.": "شرحیں لوڈ نہیں ہوئیں۔ صفحہ دوبارہ کھولیں۔",
    "Enter the TDS amount and the date it should have been deducted.": "TDS کی رقم اور اسے کاٹنے کی تاریخ درج کریں۔",
    "The TDS amount can’t be below zero.": "TDS کی رقم صفر سے کم نہیں ہو سکتی۔",
    "Enter the date the TDS should have been deducted: the date you paid or credited the amount, whichever came first.":
        "TDS کاٹنے کی تاریخ درج کریں: جس دن آپ نے رقم دی یا کھاتے میں ڈالی، جو پہلے ہوا۔",
    "Enter the date you actually deducted the TDS, or choose “Yes, on time” or “No, not deducted”.":
        "جس دن آپ نے اصل میں TDS کاٹا وہ تاریخ درج کریں، یا “ہاں، وقت پر” یا “نہیں، نہیں کاٹا” چنیں۔",
    "The date you deducted can’t be before the date it should have been deducted. If you deducted early, choose “Yes, on time”.":
        "کاٹنے کی تاریخ اس تاریخ سے پہلے نہیں ہو سکتی جس دن کاٹنا تھا۔ پہلے کاٹ لیا ہو تو “ہاں، وقت پر” چنیں۔",
    "Enter the date you deposited the TDS, or the day you plan to.": "جس دن آپ نے TDS جمع کیا، یا جس دن جمع کرنے کا ارادہ ہے، وہ درج کریں۔",
    "The deposit date can’t be before the date you deducted the TDS.": "جمع کی تاریخ TDS کاٹنے کی تاریخ سے پہلے نہیں ہو سکتی۔",
    "The deposit date can’t be before the date the TDS should have been deducted.": "جمع کی تاریخ اس تاریخ سے پہلے نہیں ہو سکتی جس دن TDS کاٹنا تھا۔",
    "No interest or fee <em>on these dates</em>": "<em>ان تاریخوں پر</em> کوئی سود یا فیس نہیں",
    "No interest or fee on these dates": "ان تاریخوں پر کوئی سود یا فیس نہیں",
    "No interest or fee on these dates.": "ان تاریخوں پر کوئی سود یا فیس نہیں۔",
    "TDS deducted and deposited on time and the statement filed by its due date.": "TDS وقت پر کاٹا اور جمع کیا گیا، اور اسٹیٹمنٹ آخری تاریخ تک بھرا گیا۔",
    "TDS deducted and deposited on time.": "TDS وقت پر کاٹا اور جمع کیا گیا۔",
    "Late statement fee": "دیر سے بھرے اسٹیٹمنٹ کی فیس", "Days late": "کتنے دن دیر", "Not entered": "درج نہیں کیا",
    "Deposit was due by": "جمع کی آخری تاریخ", "Statement was due by": "اسٹیٹمنٹ کی آخری تاریخ",
    "Pay the interest before you file the statement (section 398(3)(b)). Add the filing date to see any late fee.":
        "اسٹیٹمنٹ بھرنے سے پہلے سود ادا کریں (دفعہ 398(3)(b))۔ کوئی لیٹ فیس دیکھنے کے لیے بھرنے کی تاریخ درج کریں۔",
    "Should have been deducted on": "کاٹنا تھا اس دن", "The date of payment or credit, whichever came first": "ادائیگی یا کریڈٹ کی تاریخ، جو پہلے ہو",
    "Interest for deducting late, 398(3)(a)(i), old 201(1A)": "دیر سے کاٹنے کا سود، 398(3)(a)(i)، پرانی 201(1A)",
    "Interest for not deducting, 398(3)(a)(i), old 201(1A)": "نہ کاٹنے کا سود، 398(3)(a)(i)، پرانی 201(1A)",
    "Deducted on time, so nothing is charged": "وقت پر کاٹا، اس لیے کچھ نہیں لگتا",
    "Deposit due date": "جمع کی آخری تاریخ",
    "The 7th of the next month after you deducted it (rule 218)": "جس مہینے آپ نے کاٹا، اس کے اگلے مہینے کی 7 تاریخ (قاعدہ 218)",
    "The 7th of the next month after the TDS fell due (rule 218)": "جس مہینے TDS واجب تھا، اس کے اگلے مہینے کی 7 تاریخ (قاعدہ 218)",
    "30 April, for March after you deducted it (rule 218)": "مارچ میں کاٹے TDS کے لیے 30 اپریل (قاعدہ 218)",
    "30 April, for March after the TDS fell due (rule 218)": "مارچ میں واجب TDS کے لیے 30 اپریل (قاعدہ 218)",
    "30 days from the end of the month after you deducted it (rule 218)": "جس مہینے آپ نے کاٹا، اس کے ختم ہونے سے 30 دن (قاعدہ 218)",
    "30 days from the end of the month after the TDS fell due (rule 218)": "جس مہینے TDS واجب تھا، اس کے ختم ہونے سے 30 دن (قاعدہ 218)",
    "Interest for depositing late, 398(3)(a)(ii)": "دیر سے جمع کرنے کا سود، 398(3)(a)(ii)",
    "Interest for depositing late, 398(3)(a)(ii), old 201(1A)": "دیر سے جمع کرنے کا سود، 398(3)(a)(ii)، پرانی 201(1A)",
    "Nothing was deducted, so this part does not apply": "کچھ کاٹا ہی نہیں گیا، اس لیے یہ حصہ لاگو نہیں",
    "Statement due date": "اسٹیٹمنٹ کی آخری تاریخ",
    "Form 141: 30 days from the end of the month (rule 219(5))": "Form 141: مہینہ ختم ہونے سے 30 دن (قاعدہ 219(5))",
    "Late fee, section 427, old 234E": "لیٹ فیس، دفعہ 427، پرانی 234E",
    "Enter the date you filed or plan to file to work it out": "اسے نکالنے کے لیے بھرنے کی تاریخ، یا جس دن بھرنے کا ارادہ ہے، درج کریں",
    "Interest and fee in all": "کل سود اور فیس",
    "The 1% runs to the payee’s return only if you are not treated as in default: the payee included the income, paid the tax, and an accountant certifies it in Form 149 (section 398(2)).":
        "1% وصول کنندہ کے ریٹرن تک تبھی چلتا ہے جب آپ کو ڈیفالٹر (in default) نہ مانا جائے: وصول کنندہ نے آمدنی گنی، ٹیکس ادا کیا، اور اکاؤنٹنٹ "
        "Form 149 میں اس کا سرٹیفکیٹ دیتا ہے (دفعہ 398(2))۔",
    "The Act runs the 1% to the date the tax “is deducted”. Where it never was, we count to the date you deposit it. That reading is not confirmed; if the payee has filed and paid, see the optional box for the payee’s return.":
        "ایکٹ 1% کو اس تاریخ تک چلاتا ہے جب ٹیکس “is deducted”۔ جہاں کبھی کاٹا ہی نہیں گیا، ہم جمع کرنے کی تاریخ تک گنتے ہیں۔ یہ تشریح "
        "یقینی نہیں؛ وصول کنندہ نے ریٹرن بھر کر ٹیکس ادا کر دیا ہو، تو وصول کنندہ کے ریٹرن والا اختیاری خانہ دیکھیں۔",
    "The statement date follows the month the TDS fell due. If your statement for it was due on another date, enter it.":
        "اسٹیٹمنٹ کی تاریخ اس مہینے سے چلتی ہے جس میں TDS واجب تھا۔ آپ کا اسٹیٹمنٹ کسی اور تاریخ تک واجب تھا، تو وہ درج کریں۔",
}

P = [
    # tds-late-interest-fee-calculator (static/t/tds-late.js)
    (r"^Interest and fee: " + EM + A + EM2 + r"$", "سود اور فیس: $1$2$3"),
    (r"^(.+)\. Months counted as " + _HOW + r"\.$", "$1۔ مہینے گننے کا طریقہ: $2۔"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee), (.+)$", "$2 $1, $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee) and (.+)$", "$2 $1 اور $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee)$", "$2 $1"),
    (r"^Deducting late, " + RATE + r" a month$", "دیر سے کاٹنا، $1 ماہانہ"),
    (r"^Depositing late, " + RATE + r" a month$", "دیر سے جمع کرنا، $1 ماہانہ"),
    (r"^<b>Penalty risk\.</b> Filed more than a month after " + D + r", so the Assessing Officer may also impose a penalty of " + A + r" to " + A
     + r" \(section 461, old 271H\)\.$",
     "<b>جرمانے کا خطرہ۔</b> $1 کے ایک مہینے سے زیادہ بعد بھرا، اس لیے اسیسنگ آفیسر (Assessing Officer) $2 سے $3 تک کا جرمانہ بھی "
     "لگا سکتا ہے (دفعہ 461، پرانی 271H)۔"),
    (r"^<b>No penalty for the delay</b> if the TDS, the fee and the interest are paid before you file, and you file by " + D + r" \(section 461\(2\)\)\.$",
     "<b>تاخیر کا کوئی جرمانہ نہیں</b>، اگر TDS، فیس اور سود بھرنے سے پہلے ادا کر دیے جائیں اور آپ $1 تک بھر دیں (دفعہ 461(2))۔"),
    (r"^" + D + r" to " + D + r"(, the date you deducted it|, the date you deposited it|, the date of the payee’s return \(398\(3\)\(c\)\)): " + _NM
     + r" \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$", "$1 سے $2$3 تک: $4 ($5)۔ $6 × $7 × $8"),
    (r"^Deposited on " + D + r", by the due date, so nothing is charged$", "$1 کو جمع کیا، آخری تاریخ تک، اس لیے کچھ نہیں لگتا"),
    (r"^Deposited on " + D + r", after the due date, so interest runs from the date of deduction, " + D + r": " + _NM + r" \(" + _HOW + r"\)\. "
     + A + r" × " + RATE + r" × (\d+)$",
     "$1 کو جمع کیا، آخری تاریخ کے بعد، اس لیے سود کاٹنے کی تاریخ $2 سے چلتا ہے: $3 ($4)۔ $5 × $6 × $7"),
    (r"^Form (\d{3}): the quarter’s due date \(rule 219\(4\)\)$", "Form $1: سہ ماہی کی آخری تاریخ (قاعدہ 219(4))"),
    (r"^Filed on " + D + r", by the due date, so no fee$", "$1 کو بھرا، آخری تاریخ تک، اس لیے کوئی فیس نہیں"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", capped at the tax deductible, " + A + r"$",
     "$1 سے $2 تک: $3 × $4 = $5، کاٹے جانے لائق ٹیکس $6 تک محدود"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", under the cap of " + A + r"$",
     "$1 سے $2 تک: $3 × $4 = $5، $6 کی حد کے اندر"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of " + A
     + r" \((.+)\), " + A + r" in all\. The Act does not say which month it means\.$",
     "<b>گننے کا دوسرا طریقہ۔</b> $1 سے سود $3 کی جگہ $2 بنتا ہے ($4)، کل $5۔ ایکٹ یہ نہیں بتاتا کہ کون سا مہینہ مراد ہے۔"),
    (r"^" + _NM + r" at " + RATE + r", " + _NM + r" at " + RATE + r"$", "$2 پر $1، $4 پر $3"),
    (r"^" + _NM + r" at " + RATE + r"$", "$2 پر $1"),
    (r"^If the TDS is rounded down to " + A + r" first \(rule 269\(c\), not confirmed for TDS interest\), the interest is " + A + r"\.$",
     "اگر TDS کو پہلے $1 تک نیچے راؤنڈ کیا جائے (قاعدہ 269(c)؛ TDS کے سود کے لیے یقینی نہیں)، تو سود $2 بنتا ہے۔"),
    (r"^The deposit and statement dates follow (" + MON + r"), the month you deducted\. If your statement for that payment was due on another date, enter it\.$",
     "جمع اور اسٹیٹمنٹ کی تاریخیں $1 سے چلتی ہیں، جس مہینے آپ نے کاٹا۔ اس ادائیگی کا اسٹیٹمنٹ کسی اور تاریخ تک واجب تھا، تو وہ درج کریں۔"),
    (r"^The TDS in the whole statement can’t be less than this TDS, so the cap is " + A + r"\.$",
     "پورے اسٹیٹمنٹ کا TDS اس TDS سے کم نہیں ہو سکتا، اس لیے حد $1 ہے۔"),
    (r"^This works under the Income-tax Act, 2025, for TDS due from " + D + r"\. Where the payment or credit was on or before 31 March 2026, the 1961 Act applies \(sections 201\(1A\) and 234E\)\.$",
     "یہ انکم ٹیکس ایکٹ، 2025 کے تحت $1 سے واجب TDS کے لیے ہے۔ جہاں ادائیگی یا کریڈٹ 31 مارچ 2026 یا اس سے پہلے ہوا، وہاں 1961 کا ایکٹ لاگو ہے (دفعات 201(1A) اور 234E)۔"),
    (r"^TDS late interest and fee: " + A + r" \(" + A + r" for deducting late, " + A + r" for depositing late, " + A + r" late fee\)\. Worked out on TaxBachat; not advice\.$",
     "TDS تاخیر کا سود اور فیس: $1 (دیر سے کاٹنے کا $2، دیر سے جمع کرنے کا $3، لیٹ فیس $4)۔ TaxBachat پر نکالا گیا؛ مشورہ نہیں۔"),
]
