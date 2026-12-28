"""Urdu page hi/gratuity-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/leaving.py (the form, with its taxbox() fields), static/t/leave-gratuity.js with t/leave-lib.js."""
import config as C

from tools.i18n.ur.ui import SHORT
from tools.i18n.rx import A, U as _U, EM as _EM, EM2 as _EM2

Y = C.TAX_YEAR
_CO = "آپ کا آجر TDS مختلف طریقے سے کاٹ سکتا ہے۔"

PAGE = dict(
    name="گریجویٹی کیلکولیٹر",
    title=f"گریجویٹی کیلکولیٹر اردو میں، {Y} | {C.SITE_NAME}",
    desc="نوکری شروع کرنے کی تاریخ، آخری کام کا دن اور تنخواہ درج کریں: آپ کی گریجویٹی کتنی بنتی ہے، اس میں سے کتنی ٹیکس سے مستثنیٰ ہے اور باقی پر کتنا ٹیکس لگے گا۔",
    blurb="نوکری چھوڑنے پر ملنے والی گریجویٹی، اس کا ٹیکس سے مستثنیٰ حصہ اور باقی پر ٹیکس۔",
    h1="گریجویٹی کیلکولیٹر",
    lede="نوکری شروع کرنے کی تاریخ، آخری کام کا دن اور تنخواہ درج کریں، اور دیکھیں کہ آپ کی گریجویٹی کتنی ہونی چاہیے، آپ اس کے حق دار ہوئے "
         "یا نہیں، اس میں سے کتنی ٹیکس سے مستثنیٰ ہے اور باقی پر کتنا ٹیکس لگے گا۔",
    small=f"ٹیکس {Y} کا ہے، اور گریجویٹی کا قابلِ ٹیکس حصہ آپ کی درج کی ہوئی تنخواہ کے اوپر تنخواہ مان کر جوڑا گیا ہے۔ ٹیکس سے مستثنیٰ حد بنیادی تنخواہ اور "
          "مہنگائی الاؤنس (DA) سے نکلتی ہے۔ قانونی رقم لیبر کوڈز (labour codes) کی اجرت سے نکلتی ہے، جو زیادہ ہو سکتی ہے۔ " + SHORT,
    secs=[("گریجویٹی کیسے نکلتی ہے", [
        "نوکری شروع کرنے کی تاریخ سے آخری کام کے دن تک کی سروس گنیں۔ چھ مہینے سے زیادہ کا ادھورا سال پورا سال گنا جاتا ہے؛ چھ مہینے یا کم چھوڑ دیا جاتا ہے۔",
        "آخری مہینے کی اجرت: بنیادی تنخواہ اور مہنگائی الاؤنس (DA)۔ لیبر کوڈز میں، اگر باقی الاؤنسز (HRA، اسپیشل الاؤنس وغیرہ) کل تنخواہ کے آدھے سے "
        "زیادہ ہوں، تو زائد حصہ اجرت میں واپس جوڑا جاتا ہے، تاکہ اجرت کل تنخواہ کے 50% سے کم نہ ہو۔",
        "فارمولا: ہر سال کے لیے 15 دن کی اجرت، یعنی مہینے کی اجرت × 15 ÷ 26 × سروس کے سال۔ 26 مہینے کے کام کے دن ہیں۔",
        "قانونی زیادہ سے زیادہ حد ₹20 لاکھ ہے۔ آجر اپنی مرضی سے زیادہ دے سکتا ہے، لیکن پورے کیریئر میں ₹20 لاکھ سے اوپر کوئی ٹیکس چھوٹ نہیں۔"]),
          ("کون حق دار ہے", [
        "زیادہ تر لوگوں کے لیے لگاتار پانچ سال کی سروس، جب آپ استعفیٰ دیں، ریٹائر ہوں یا نوکری سے نکالے جائیں۔",
        "مقررہ مدت (fixed-term) کے ملازمین ایک سال بعد حق دار ہیں: سوشل سکیورٹی کوڈ، 2020 (21 نومبر 2025 سے نافذ) انہیں کی گئی سروس کے تناسب سے گریجویٹی دیتا ہے۔",
        "وفات یا معذوری پر کوئی کم از کم سروس نہیں: گریجویٹی آپ کو یا آپ کے نامزد شخص (nominee) کو ملتی ہے۔",
        "سنگین بدعنوانی پر برطرفی کی صورت میں گریجویٹی گھٹائی یا روکی جا سکتی ہے۔ یہ قانونی سوال ہے؛ کسی وکیل سے پوچھیں۔"]),
          ("ٹیکس کیسے لگتا ہے", [
        "سرکاری ملازمین: پوری گریجویٹی ٹیکس سے مستثنیٰ۔",
        "گریجویٹی قانون کے دائرے میں آنے والا نجی آجر: ان تینوں میں سب سے کم ٹیکس سے مستثنیٰ ہے: ₹20 لاکھ (پورے کیریئر میں)، 15 ÷ 26 × آخری مہینے کی بنیادی تنخواہ اور DA × سال، اور جو آپ کو ملا۔",
        "دائرے سے باہر کا نجی آجر: ₹20 لاکھ، پچھلے 10 مہینوں کی اوسط بنیادی تنخواہ اور DA کا آدھا × پورے کیے سال، اور جو ملا، ان میں سب سے کم۔",
        "ٹیکس سے مستثنیٰ حصہ انکم ٹیکس ایکٹ، 2025 کی دفعہ 19 (پرانی دفعہ 10(10)) میں دونوں نظاموں میں تنخواہ سے گھٹتا ہے۔ باقی آپ کی سلیب شرحوں پر تنخواہ کی طرح قابلِ ٹیکس ہے۔ "
        "نوکری کے دوران ملی گریجویٹی پوری قابلِ ٹیکس ہے۔"])])

W = {}

E = {
    # gratuity-calculator: the form (tools/leaving.py, with its taxbox() fields)
    "Your job": "آپ کی نوکری",
    "Who is your employer": "آپ کا آجر کون ہے",
    "Shops, factories, mines, plantations, ports, railways and most establishments with 10 or more staff are covered. If unsure, choose the first.":
        "دکانیں، کارخانے، کانیں، باغات، بندرگاہیں، ریلوے اور 10 یا زیادہ ملازمین والے زیادہ تر ادارے اس کے دائرے میں ہیں۔ یقین نہ ہو تو پہلا انتخاب چنیں۔",
    "A private employer covered by the gratuity law": "گریجویٹی قانون کے دائرے میں آنے والا نجی آجر",
    "A private employer not covered by it": "اس قانون کے دائرے سے باہر کا نجی آجر",
    "Government (central, state or local body)": "سرکاری (مرکز، ریاست یا مقامی ادارہ)",
    "How your service ends": "آپ کی سروس کیسے ختم ہوتی ہے",
    "If you are still working, only the gratuity paid is needed, under What you actually received.":
        "اگر آپ ابھی نوکری میں ہیں، تو صرف ملی ہوئی گریجویٹی درج کرنی ہے، “آپ کو اصل میں کتنا ملا” کے نیچے۔",
    "Resignation, retirement or termination": "استعفیٰ، ریٹائرمنٹ یا نوکری سے برطرفی",
    "A fixed-term contract ends": "مقررہ مدت (fixed-term) کا معاہدہ ختم ہونا",
    "Death or disablement": "وفات یا معذوری",
    "Still working (paid during the job)": "ابھی نوکری میں (نوکری کے دوران ملی)",
    "Date you joined": "نوکری شروع کرنے کی تاریخ",
    "Your last working day": "آپ کا آخری کام کا دن",
    "The gratuity runs to the end of this day": "گریجویٹی اس دن کے آخر تک گنی جاتی ہے",
    "Your pay each month": "آپ کی مہینے کی تنخواہ",
    "Per month, in the last month you were paid": "مہینے کی، جس آخری مہینے کی تنخواہ ملی",
    "Dearness allowance": "مہنگائی الاؤنس (DA)",
    "Per month, if your pay has it": "مہینے کا، اگر آپ کی تنخواہ میں ہے",
    "Total monthly pay, all allowances included": "مہینے کی کل تنخواہ، تمام الاؤنسز ملا کر",
    "Basic, DA, HRA, special allowance, employer PF and the rest, before any deductions. Used for the 50% rule below.":
        "بنیادی تنخواہ، DA، HRA، اسپیشل الاؤنس، آجر کا PF اور باقی سب، کسی کٹوتی سے پہلے۔ نیچے کے 50% قاعدے کے لیے۔",
    "Apply the 50% rule of the labour codes": "لیبر کوڈز (labour codes) کا 50% قاعدہ لاگو کریں",
    "Under the codes, basic and DA must make up at least half of your total pay when working out gratuity. Untick to use basic and DA alone.":
        "کوڈز میں گریجویٹی نکالتے وقت بنیادی تنخواہ اور DA آپ کی کل تنخواہ کا کم از کم آدھا ہونے چاہئیں۔ صرف بنیادی تنخواہ اور DA لینے کے لیے نشان ہٹائیں۔",
    "Average monthly basic and DA of the last 10 months": "پچھلے 10 مہینوں کی اوسط ماہانہ بنیادی تنخواہ اور DA",
    "Only for employers not covered by the law. Leave blank to use this month’s basic and DA.":
        "صرف قانون کے دائرے سے باہر کے آجروں کے لیے۔ اس مہینے کی بنیادی تنخواہ اور DA لینے کے لیے خالی چھوڑیں۔",
    "What you actually received, and earlier gratuity": "آپ کو اصل میں کتنا ملا، اور پہلے کی گریجویٹی",
    "Gratuity your employer paid or offered": "آجر کی دی گئی یا پیش کی گئی گریجویٹی",
    "Leave blank to use the amount worked out here. Government staff must enter it.":
        "یہاں نکلی رقم لینے کے لیے خالی چھوڑیں۔ سرکاری ملازمین اسے ضرور درج کریں۔",
    "Gratuity already treated as tax-free earlier in your career": "کیریئر میں پہلے ٹیکس سے مستثنیٰ مانی جا چکی گریجویٹی",
    "From earlier employers. The ₹20 lakh limit is for your whole career.": "پہلے کے آجروں سے۔ ₹20 لاکھ کی حد پورے کیریئر کے لیے ہے۔",
    "Your tax this year": "اس سال آپ کا ٹیکس",
    "Your other salary this year": "اس سال آپ کی باقی تنخواہ",
    "Gross salary from all employers this tax year, before the standard deduction, not counting the gratuity. Include pay for the months you already worked.":
        "اس ٹیکس سال میں تمام آجروں سے کل تنخواہ، معیاری کٹوتی سے پہلے، گریجویٹی چھوڑ کر۔ جن مہینوں میں آپ کام کر چکے ہیں ان کی تنخواہ بھی جوڑیں۔",
    "Over 60 or 80 changes the old regime only": "60 یا 80 سے اوپر کی عمر صرف پرانے نظام کا ٹیکس بدلتی ہے",
    "Other income and deductions": "دیگر آمدنی اور کٹوتیاں",
    "Interest, rent after 30%, and so on": "سود، 30% گھٹانے کے بعد کرایہ، وغیرہ",
    "Deductions in the old regime": "پرانے نظام میں کٹوتیاں",
    "80C, 80D and the rest; ignored in the new regime": "80C، 80D اور باقی؛ نئے نظام میں یہ نہیں گنی جاتیں",
    "80C, 80D and the rest (now sections 123 to 154); ignored in the new regime": "80C، 80D اور باقی (اب دفعہ 123 سے 154)؛ نئے نظام میں یہ نہیں گنی جاتیں",  # R62 section numbers: add-only
    "Work out your full and final settlement": "اپنا فل اینڈ فائنل سیٹلمنٹ (نوکری چھوڑنے پر آخری حساب) نکالیں",
    "Leave encashment calculator": "چھٹیوں کی نقد ادائیگی (leave encashment) کیلکولیٹر",
    # gratuity-calculator: what static/t/leave-gratuity.js writes
    "Enter your joining date and last day to see your gratuity.": "گریجویٹی دیکھنے کے لیے نوکری شروع کرنے کی تاریخ اور آخری دن درج کریں۔",
    "Enter the date you joined and your last working day.": "نوکری شروع کرنے کی تاریخ اور آخری کام کا دن درج کریں۔",
    "Now enter your last working day to see your gratuity.": "اب گریجویٹی دیکھنے کے لیے اپنا آخری کام کا دن درج کریں۔",
    "Your last working day must be on or after the day you joined.": "آخری کام کا دن نوکری شروع کرنے کے دن یا اس کے بعد کا ہونا چاہیے۔",
    "Enter your monthly basic pay.": "اپنی ماہانہ بنیادی تنخواہ درج کریں۔",
    "Enter the gratuity you were paid while still in the job, under What you actually received.":
        "نوکری کے دوران ملی گریجویٹی “آپ کو اصل میں کتنا ملا” کے نیچے درج کریں۔",
    "Enter the gratuity you were paid. Government gratuity follows your service rules, so this page can’t work it out.":
        "آپ کو ملی گریجویٹی درج کریں۔ سرکاری گریجویٹی آپ کے سروس قواعد سے طے ہوتی ہے، اس لیے یہ صفحہ اسے نہیں نکال سکتا۔",
    "Gratuity paid": "ملی ہوئی گریجویٹی", "Gratuity received": "ملی ہوئی گریجویٹی",
    "Tax-free": "ٹیکس سے مستثنیٰ", "Taxable": "قابلِ ٹیکس", "Extra tax this year": "اس سال کا اضافی ٹیکس", "You keep": "آپ کے ہاتھ میں",
    "Your service": "آپ کی سروس", "Years counted": "گنے گئے سال",
    "A part year over six months counts as a full year": "چھ مہینے سے زیادہ کا ادھورا سال پورا سال گنا جاتا ہے",
    "Completed years only": "صرف پورے کیے ہوئے سال",
    "Monthly wages": "مہینے کی اجرت (wages)", "Average monthly salary": "اوسط ماہانہ تنخواہ",
    "Last 10 months’ basic and DA": "پچھلے 10 مہینوں کی بنیادی تنخواہ اور DA",
    "Gratuity by the formula": "فارمولے سے گریجویٹی",
    "Ceiling": "زیادہ سے زیادہ حد", "The legal ceiling is ₹20 lakh": "قانونی زیادہ سے زیادہ حد ₹20 لاکھ ہے",
    "You have not qualified yet": "آپ ابھی حق دار نہیں ہوئے",
    "As above": "اوپر جیسا", "The amount you entered": "آپ کی درج کی ہوئی رقم", "As you entered it": "جیسا آپ نے درج کیا",
    "Limit for tax-free": "ٹیکس سے مستثنیٰ کی حد", "₹20 lakh over your career": "پورے کیریئر میں ₹20 لاکھ",
    "Tax-free formula amount": "ٹیکس سے مستثنیٰ فارمولے کی رقم",
    "15 ÷ 26 × basic and DA × years": "15 ÷ 26 × بنیادی تنخواہ اور DA × سال",
    "15 ÷ 30 × average salary × completed years": "15 ÷ 30 × اوسط تنخواہ × پورے کیے سال",
    "Tax-free part": "ٹیکس سے مستثنیٰ حصہ",
    "The least of the limit, the formula amount and the amount paid": "حد، فارمولے کی رقم اور ملی ہوئی رقم میں سب سے کم",
    "Taxable part": "قابلِ ٹیکس حصہ", "Added to your salary": "آپ کی تنخواہ میں جڑتا ہے",
    "Extra tax": "اضافی ٹیکس",
    "Tax with the gratuity less tax without it, cess included": "گریجویٹی کے ساتھ ٹیکس منہا اس کے بغیر ٹیکس، سیس (cess) سمیت",
    "Your gratuity": "آپ کی گریجویٹی", "Tax-free part plus taxable part": "ٹیکس سے مستثنیٰ حصہ جمع قابلِ ٹیکس حصہ",
    "No gratuity is due yet": "ابھی کوئی گریجویٹی واجب نہیں",
    "Government employees pay no tax on gratuity, under both regimes.": "سرکاری ملازمین گریجویٹی پر کسی بھی نظام میں کوئی ٹیکس نہیں دیتے۔",
    "Tax on it": "اس پر ٹیکس", "All of it for government staff": "سرکاری ملازمین کے لیے پوری",
    "None while you are still in the job": "نوکری کے دوران کچھ نہیں", "All of it, added to your salary": "پوری، آپ کی تنخواہ میں جڑتی ہے",
    "“Gratuity paid while you are still in the job is taxed.” So the whole amount is taxed as salary.":
        "“نوکری کے دوران ملی گریجویٹی پر ٹیکس لگتا ہے۔” اس لیے پوری رقم پر تنخواہ کی طرح ٹیکس لگتا ہے۔",
    "<b>Still in the job.</b> The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "<b>ابھی نوکری میں۔</b> پانچ سال کی سروس کی شرط، 15 دن کا فارمولا اور ₹20 لاکھ کی حد نوکری چھوڑنے پر ملی گریجویٹی پر لاگو ہوتے ہیں، اس لیے یہاں ان کا استعمال نہیں ہوا۔",
    "Still in the job.": "ابھی نوکری میں۔",
    "The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "پانچ سال کی سروس کی شرط، 15 دن کا فارمولا اور ₹20 لاکھ کی حد نوکری چھوڑنے پر ملی گریجویٹی پر لاگو ہوتے ہیں، اس لیے یہاں ان کا استعمال نہیں ہوا۔",
    "<b>Fixed-term contract.</b> Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "<b>مقررہ مدت کا معاہدہ۔</b> سوشل سکیورٹی کوڈ میں گریجویٹی ایک سال بعد واجب ہے، آپ کی سروس کے تناسب سے۔",
    "Fixed-term contract.": "مقررہ مدت کا معاہدہ۔",
    "Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "سوشل سکیورٹی کوڈ میں گریجویٹی ایک سال بعد واجب ہے، آپ کی سروس کے تناسب سے۔",
    "The 50% rule.": "50% قاعدہ۔", "Ceiling.": "زیادہ سے زیادہ حد۔",
    "less than a day": "ایک دن سے کم",
}

P = [
    # gratuity-calculator: service as words (TB.leave.words) and the working
    (r"^" + _U + r", " + _U + r", " + _U + r"$", "$1, $2, $3"),
    (r"^" + _U + r", " + _U + r"$", "$1, $2"),
    (r"^(\d+) years?$", "$1 سال"),
    (r"^(\d+) days?$", "$1 دن"),
    (r"^From (\d{4}-\d{2}-\d{2}) to (\d{4}-\d{2}-\d{2}), counting the last day$", "$1 سے $2 تک، آخری دن ملا کر"),
    (r"^monthly wages × 15 ÷ 26 × (\d+) years$", "مہینے کی اجرت × 15 ÷ 26 × $1 سال"),
    (r"^average monthly salary × 15 ÷ 30 × (\d+) completed years$", "اوسط ماہانہ تنخواہ × 15 ÷ 30 × $1 پورے کیے سال"),
    (r"^Basic and DA " + A + r" is under half of your total pay, so wages are 50% of " + A + r"$",
     "بنیادی تنخواہ اور DA $1 آپ کی کل تنخواہ کے آدھے سے کم ہے، اس لیے اجرت $2 کا 50% ہے"),
    (r"^You need (\d+) years of service for this kind of exit$", "اس طرح سروس ختم ہونے پر $1 سال کی سروس چاہیے"),
    (r"^₹20 lakh over your career, less " + A + r" used earlier$", "پورے کیریئر میں ₹20 لاکھ، منہا پہلے استعمال ہوئے $1"),
    (r"^Your gratuity: " + _EM + A + _EM2 + r"$", "آپ کی گریجویٹی: $1$2$3"),
    (r"^All " + _EM + A + _EM2 + r" of this gratuity is taxable$", "اس گریجویٹی کے پورے $1$2$3 پر ٹیکس لگے گا"),
    (r"^Your gratuity of " + _EM + A + _EM2 + r" is fully tax-free$", "آپ کی $1$2$3 کی گریجویٹی پوری ٹیکس سے مستثنیٰ ہے"),
    (r"^Gratuity paid while you are still in the job gets no tax-free part\. It is added to your salary, costing about " + A + r" in tax\.$",
     "نوکری کے دوران ملی گریجویٹی کا کوئی حصہ ٹیکس سے مستثنیٰ نہیں۔ یہ آپ کی تنخواہ میں جڑتی ہے، اور اس پر تقریباً $1 ٹیکس لگتا ہے۔"),
    (r"^" + A + r" is tax-free and " + A + r" is taxed, costing about " + A + r" in tax\. Service counted: (.+)\.$",
     "$1 ٹیکس سے مستثنیٰ ہے اور $2 پر ٹیکس لگے گا، تقریباً $3۔ گنی گئی سروس: $4۔"),
    (r"^All of it is tax-free\. Service counted: (.+)\.$", "پوری ٹیکس سے مستثنیٰ ہے۔ گنی گئی سروس: $1۔"),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A
     + r"\. You are close; ask HR whether they count your service as five years\.$",
     "آپ کی سروس $1 کی ہے، اور اس طرح سروس ختم ہونے پر $2 سال چاہیے۔ آخری دن تک فارمولے سے $3 بنتے۔ آپ قریب ہیں؛ HR سے پوچھیں کہ کیا وہ آپ کی سروس پانچ سال گنتے ہیں۔"),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A + r"\.$",
     "آپ کی سروس $1 کی ہے، اور اس طرح سروس ختم ہونے پر $2 سال چاہیے۔ آخری دن تک فارمولے سے $3 بنتے۔"),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without the taxable part, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "ٹیکس، قابلِ ٹیکس حصے کے ساتھ اور اس کے بغیر آپ کے $1 کے ٹیکس کا فرق ہے (شرحیں: $2 نظام)۔ " + _CO),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without it, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "ٹیکس، اس کے ساتھ اور اس کے بغیر آپ کے $1 کے ٹیکس کا فرق ہے (شرحیں: $2 نظام)۔ " + _CO),
    (r"^<b>The 50% rule\.</b> Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "<b>50% قاعدہ۔</b> آپ کی بنیادی تنخواہ اور DA کل تنخواہ کے آدھے سے کم ہے، اس لیے لیبر کوڈز آپ کی اجرت بڑھا کر $1 کر دیتے ہیں۔ "
     "ٹیکس سے مستثنیٰ حصہ پھر بھی صرف بنیادی تنخواہ اور DA ($2) سے گنا جاتا ہے، اس لیے گریجویٹی کا $3 قابلِ ٹیکس ہے۔"),
    (r"^Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "آپ کی بنیادی تنخواہ اور DA کل تنخواہ کے آدھے سے کم ہے، اس لیے لیبر کوڈز آپ کی اجرت بڑھا کر $1 کر دیتے ہیں۔ "
     "ٹیکس سے مستثنیٰ حصہ پھر بھی صرف بنیادی تنخواہ اور DA ($2) سے گنا جاتا ہے، اس لیے گریجویٹی کا $3 قابلِ ٹیکس ہے۔"),
    (r"^<b>Ceiling\.</b> The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "<b>زیادہ سے زیادہ حد۔</b> فارمولے سے $1 بنتے ہیں، لیکن قانون میں گریجویٹی ₹20 لاکھ تک محدود ہے۔ آجر اس سے اوپر جو دے وہ اس کی مرضی ہے، اور اس پر ٹیکس لگتا ہے۔"),
    (r"^The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "فارمولے سے $1 بنتے ہیں، لیکن قانون میں گریجویٹی ₹20 لاکھ تک محدود ہے۔ آجر اس سے اوپر جو دے وہ اس کی مرضی ہے، اور اس پر ٹیکس لگتا ہے۔"),
    (r"^My gratuity works out at " + A + r", of which " + A + r" is tax-free\.$", "میری گریجویٹی $1 بنتی ہے، جس میں سے $2 ٹیکس سے مستثنیٰ ہے۔"),
    (r"^My gratuity paid while still in the job is " + A + r", all of it taxable\.$", "نوکری کے دوران ملی میری گریجویٹی $1 ہے، پوری قابلِ ٹیکس۔"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "<b>Less than one year is not settled.</b> Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "<b>ایک سال سے کم کی بات طے نہیں ہے۔</b> مقررہ مدت پوری ہونے پر دفعہ 53 پانچ سال کی شرط ہٹاتی ہے اور ایک سال کی کوئی کم از کم مدت نہیں بتاتی۔ مگر سرکاری پریس نوٹ کہتے ہیں کہ گریجویٹی “ایک سال کی مسلسل سروس کے بعد” شروع ہوتی ہے۔ آجر انکار کر سکتا ہے؛ اس سے وجہ تحریری طور پر مانگیں۔",
    "This is for a written contract that ran to its end date. If you resigned early, the five-year wait may still apply.":
        "یہ اس تحریری معاہدے کے لیے ہے جو اپنی آخری تاریخ تک چلا۔ آپ نے پہلے استعفیٰ دیا ہو، تو پانچ سال کی شرط پھر بھی لگ سکتی ہے۔",
    "The Code does not spell out how to count part of a year, so treat this as an estimate. The tax shown on this page is on the main result, not on this figure.":
        "کوڈ صاف نہیں بتاتا کہ ادھورا سال کیسے گنیں، اس لیے اسے اندازہ مانیں۔ اس صفحے پر دکھایا ٹیکس اصل نتیجے پر ہے، اس رقم پر نہیں۔",
    "Contract ended, death, still working, government job":
        "معاہدہ ختم، موت، ابھی نوکری میں، سرکاری نوکری",
    "DA and total pay. Can raise your gratuity":
        "DA اور کل تنخواہ۔ اس سے آپ کی گریجویٹی بڑھ سکتی ہے",
    "Salary, regime and age":
        "تنخواہ، نظام اور عمر",
    "Less than one year is not settled. Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "ایک سال سے کم کی بات طے نہیں ہے۔ مقررہ مدت پوری ہونے پر دفعہ 53 پانچ سال کی شرط ہٹاتی ہے اور ایک سال کی کوئی کم از کم مدت نہیں بتاتی۔ مگر سرکاری پریس نوٹ کہتے ہیں کہ گریجویٹی “ایک سال کی مسلسل سروس کے بعد” شروع ہوتی ہے۔ آجر انکار کر سکتا ہے؛ اس سے وجہ تحریری طور پر مانگیں۔",
})
P += [
    (r"^By exact time served: about (−?₹[\d,.]+)$",
     "سروس کے ٹھیک ٹھیک وقت سے: تقریباً $1"),
    (r"^The Code on Social Security, 2020 says gratuity for a fixed-term contract is paid “on pro rata basis”: in step with the time you worked\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "سوشل سکیورٹی کوڈ، 2020 کہتا ہے کہ مقررہ مدت کے معاہدے کی گریجویٹی “تناسب کی بنیاد پر” دی جاتی ہے: جتنے وقت آپ نے کام کیا، اسی حساب سے۔ ٹھیک $1 گننے پر: $2 × 15 ÷ 26 × $3 سال = $4$5۔"),
    (r"^If the employee died, the Code on Social Security, 2020 says gratuity is paid “on pro rata basis”: in step with the time worked\. For disablement it does not say this\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "ملازم کی موت ہوئی ہو، تو سوشل سکیورٹی کوڈ، 2020 کہتا ہے کہ گریجویٹی “تناسب کی بنیاد پر” دی جاتی ہے: جتنے وقت کام کیا، اسی حساب سے۔ معذوری کے لیے وہ ایسا نہیں کہتا۔ ٹھیک $1 گننے پر: $2 × 15 ÷ 26 × $3 سال = $4$5۔"),
    (r"^, held to the (−?₹[\d,.]+) ceiling$",
     "، جو $1 کی زیادہ سے زیادہ حد تک محدود ہے"),
    (r"^The main result on this page shows (−?₹[\d,.]+), because it counts whole years only\.$",
     "اس صفحے کا اصل نتیجہ $1 دکھاتا ہے، کیونکہ وہ صرف پورے سال گنتا ہے۔"),
]
