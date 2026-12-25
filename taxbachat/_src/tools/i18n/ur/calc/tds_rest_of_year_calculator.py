"""Urdu page hi/tds-rest-of-year-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/tds-rest.js. E opens with the share-link banner (tools.js, shared by every page), first added with this page."""
import config as C

from tools.i18n.ur.ui import SHORT
from tools.i18n.rx import A, MON as _MON, N_MONTHS as _N, SPAN as _SPAN, LNK as _LNK

Y = C.TAX_YEAR
_TYP = "عام طور پر ایسا ہوتا ہے؛ آپ کے آجر کا پے رول مختلف ہو سکتا ہے۔"

PAGE = dict(
    name="باقی سال کا TDS",
    title=f"باقی سال کا TDS: جنوری سے مارچ کی تنخواہ کی پرچی، اردو میں | {C.SITE_NAME}",
    desc="سال کا ٹیکس اور اب تک کٹا TDS درج کریں: مارچ تک باقی مہینوں میں ہر مہینے تنخواہ سے کتنا TDS کٹے گا، اور کیا آپ پہلے ہی زیادہ ادا کر چکے ہیں۔",
    blurb="مارچ تک باقی مہینوں میں آپ کی تنخواہ کی پرچی سے ہر مہینے کتنا TDS کٹے گا۔",
    h1="باقی سال کا TDS",
    lede="سال کا اپنا ٹیکس اور آجر کا اب تک کاٹا ہوا TDS درج کریں۔ دیکھیں کہ تنخواہ سے ابھی کتنا ٹیکس اور کٹنا ہے، مارچ تک ہر مہینے "
         "یہ کتنا بنتا ہے، اور کیا آپ پہلے ہی ضرورت سے زیادہ ادا کر چکے ہیں۔",
    small=f"ایک آجر سے تنخواہ پانے والے مقیم فرد کے لیے، ٹیکس سال {Y}۔ باقی ٹیکس باقی مہینوں میں برابر بانٹا گیا ہے، قریب ترین روپے تک، "
          "اور بچے ہوئے ایک دو روپے آخری مہینے میں جاتے ہیں۔ عام طور پر ایسا ہی ہوتا ہے؛ آپ کے آجر کا پے رول مختلف ہو سکتا ہے، "
          "جیسے بونس، دیر سے دیا گیا اقرار نامہ یا نہ مانے گئے ثبوتوں کے بعد۔ " + SHORT,
    secs=[("یہ کیسے کام کرتا ہے", [
        "آجر تنخواہ دیتے وقت TDS کاٹتا ہے (انکم ٹیکس ایکٹ، 2025 کی دفعہ 392(1))، سال کی متوقع آمدنی، کٹوتیوں اور نظام کی بنیاد پر۔",
        "ہر مہینے پے رول پورے سال کا ٹیکس نکالتا ہے، اب تک کٹا TDS گھٹاتا ہے اور باقی کو بچے ہوئے مہینوں پر تقسیم کرتا ہے۔ یہ صفحہ آپ کے اعداد و شمار سے یہی کرتا ہے۔",
        "یہ مہینہ بھی گنا جاتا ہے: جنوری میں 3 مہینے باقی ہوتے ہیں (جنوری، فروری، مارچ)، فروری میں 2 اور مارچ میں 1۔ اپریل سے دسمبر تک، "
        "مارچ تک کے مہینے، یہ مہینہ ملا کر: اپریل میں 12، دسمبر میں 4۔ تاریخ بھارت کی مانی جاتی ہے۔",
        "اب تک کا TDS سال کے ٹیکس سے زیادہ ہو تو پے رول عام طور پر اور کچھ نہیں کاٹتا۔ زیادہ کٹا پیسہ ریٹرن بھرنے پر ریفنڈ کے طور پر لوٹتا ہے۔",
        "کوئی مہینہ باقی نہ ہو تو باقی ٹیکس اس سال کی تنخواہ سے نہیں کٹ سکتا: ریٹرن بھرنے سے پہلے اسے خود ادا کریں۔"])])

W = {}

E = {
    # shared: the banner when a page opens from a share link (tools.js)
    "These figures came from a link, so they are not saved and your own saved figures are untouched.":
        "یہ اعداد و شمار ایک لنک سے آئے ہیں، اس لیے محفوظ نہیں کیے گئے اور آپ کے اپنے محفوظ اعداد و شمار جوں کے توں ہیں۔",
    "Keep these": "انہیں رکھیں",
    "March": "مارچ", "Information, not advice.": "یہ معلومات ہے، مشورہ نہیں۔",
    # tds-rest-of-year-calculator (static/t/tds-rest.js)
    "Your tax and TDS": "آپ کا ٹیکس اور TDS",
    "Tax for the year, estimated": "سال کا ٹیکس، اندازاً",
    "TDS deducted so far": "اب تک کٹا TDS",
    "Add up the TDS on your payslips from April, or read it from your last payslip":
        "اپریل سے اپنی تنخواہ کی پرچیوں (payslips) کا TDS جوڑیں، یا اپنی پچھلی تنخواہ کی پرچی سے پڑھیں",
    "Months left, this month included": "باقی مہینے، یہ مہینہ ملا کر",
    "Blank counts from today’s date in India: January 3, February 2, March 1; April to December, the months to March with this one included":
        "خالی چھوڑیں تو گنتی بھارت کی آج کی تاریخ سے ہوتی ہے: جنوری میں 3، فروری میں 2، مارچ میں 1؛ اپریل سے دسمبر تک، مارچ تک کے مہینے، یہ مہینہ ملا کر",
    "Your TDS to March": "مارچ تک آپ کا TDS",
    "Enter your tax for the year to see the months left.": "باقی مہینوں کا حساب دیکھنے کے لیے سال کا اپنا ٹیکس درج کریں۔",
    "Check your figures": "اپنے اعداد و شمار جانچیں",
    "The tax for the year and the TDS so far can’t be below zero.": "سال کا ٹیکس اور اب تک کا TDS صفر سے کم نہیں ہو سکتے۔",
    "Check the months left": "باقی مہینے جانچیں",
    "Months left is a whole number from 0 to 12. Leave it blank to count from today’s date in India.":
        "باقی مہینے 0 سے 12 تک کا پورا عدد ہونا چاہیے۔ بھارت کی آج کی تاریخ سے گننے کے لیے اسے خالی چھوڑیں۔",
    "No months are left in this tax year": "اس ٹیکس سال میں کوئی مہینہ باقی نہیں",
    "The TDS so far matches the tax for the year.": "اب تک کا TDS سال کے ٹیکس کے بالکل برابر ہے۔",
    "No more TDS is needed": "مزید TDS کی ضرورت نہیں", "Nothing to deduct": "کاٹنے کو کچھ نہیں",
    "Your employer may still deduct if its own figure for the year is higher. If you think it is too high, ask payroll for its working.":
        "اگر آجر کے حساب سے سال کا ٹیکس زیادہ ہے تو وہ پھر بھی TDS کاٹ سکتا ہے۔ آپ کو یہ زیادہ لگے تو پے رول سے اس کا حساب مانگیں۔",
    "Tax for the year": "سال کا ٹیکس", "Paid over the tax for the year": "سال کے ٹیکس سے زیادہ ادا کیا",
    "Tax left": "باقی ٹیکس", "Months left": "باقی مہینے", "TDS each month from now": "اب سے ہر مہینے TDS",
    "In March, with the rupees left over": "مارچ میں، بچے ہوئے روپوں سمیت", "Average a month so far": "اب تک کا ماہانہ اوسط",
    "Refund when you file, on these figures": "ریٹرن بھرنے پر ریفنڈ، ان اعداد و شمار پر",
    "As you entered": "جیسا آپ نے درج کیا", "Less TDS so far": "منہا: اب تک کا TDS", "Paid over": "زیادہ ادا کیا",
    "TDS so far minus the tax for the year": "اب تک کا TDS منہا سال کا ٹیکس",
    "Tax for the year minus TDS so far": "سال کا ٹیکس منہا اب تک کا TDS",
    "Each month": "ہر مہینے", "Average so far": "اب تک کا اوسط", "Each month from now": "اب سے ہر مہینے",
    "Information, not advice. The even spread is the usual payroll method; your employer works the final TDS from its own records, the proofs it accepted and any bonus.":
        "یہ معلومات ہے، مشورہ نہیں۔ برابر بانٹنا پے رول کا عام طریقہ ہے؛ آپ کا آجر آخری TDS اپنے ریکارڈ، مانے گئے ثبوتوں اور کسی بونس کی بنیاد پر نکالتا ہے۔",
    "Months left, this month included: January 3, February 2, March 1; April to December, the months to March. Rounded to the nearest rupee; the last month takes what is left over.":
        "باقی مہینے، یہ مہینہ ملا کر: جنوری میں 3، فروری میں 2، مارچ میں 1؛ اپریل سے دسمبر تک، مارچ تک کے مہینے۔ قریب ترین روپے تک؛ جو بچے وہ آخری مہینے میں جاتا ہے۔",
    "I worked out my TDS for the rest of the year.": "میں نے باقی سال کا اپنا TDS نکالا۔",
    "Cut the tax before 31 March": "31 مارچ سے پہلے ٹیکس گھٹائیں",
    "Check your declaration and proofs": "اپنا اقرار نامہ اور ثبوت جانچیں",
}

P = [
    # tds-rest-of-year-calculator
    (r"^(\d+) (months?)$", "$1 $2"),
    (r"^(" + _MON + r") to March$", "$1 سے مارچ"),
    (r"^Your whole tax for tax year (\d{4}-\d{2}), cess included$", "ٹیکس سال $1 کا آپ کا پورا ٹیکس، سیس (cess) سمیت"),
    (r"^Don’t know your tax for the year\? Work it out on the " + _LNK + r"income tax calculator(</a>) and come back\.$",
     "سال کا اپنا ٹیکس معلوم نہیں؟ اسے $1انکم ٹیکس کیلکولیٹر$2 پر نکالیں اور پھر یہاں لوٹیں۔"),
    (r"^" + A + r" of tax is still due\. It can no longer come out of this year’s salary: pay it yourself before you file your return\.$",
     "$1 کا ٹیکس ابھی باقی ہے۔ یہ اب اس سال کی تنخواہ سے نہیں کٹ سکتا: ریٹرن بھرنے سے پہلے اسے خود ادا کریں۔"),
    (r"^You have paid " + A + r" more than the tax for the year\. It comes back as a refund when you file your return\.$",
     "آپ نے سال کے ٹیکس سے $1 زیادہ ادا کیا ہے۔ یہ ریٹرن بھرنے پر ریفنڈ کے طور پر لوٹتا ہے۔"),
    (r"^No more TDS: you are <em>" + A + r"</em> over$", "مزید TDS نہیں: آپ <em>$1</em> زیادہ ادا کر چکے ہیں"),
    (r"^TDS so far is more than the tax for the year, so payroll typically deducts nothing more from " + _SPAN + r"\. The " + A
     + r" extra comes back as a refund when you file your return\. Typical; your employer’s payroll may differ\.$",
     "اب تک کا TDS سال کے ٹیکس سے زیادہ ہے، اس لیے پے رول عام طور پر $1 تک اور کچھ نہیں کاٹتا۔ زیادہ کٹے $2 ریٹرن بھرنے پر ریفنڈ کے طور پر لوٹتے ہیں۔ " + _TYP),
    (r"^The TDS so far already covers the tax for the year, so payroll typically deducts nothing from " + _SPAN + r"\. Typical; your employer’s payroll may differ\.$",
     "اب تک کا TDS سال کے ٹیکس کو پہلے ہی پورا کر دیتا ہے، اس لیے پے رول عام طور پر $1 تک کچھ نہیں کاٹتا۔ " + _TYP),
    (r"^With no tax for the year, there is no TDS to deduct from " + _SPAN + r"\.$", "سال کا کوئی ٹیکس نہیں ہے، اس لیے $1 تک کاٹنے کو کوئی TDS نہیں۔"),
    (r"^About <em>" + A + r"</em> a month in TDS, " + _SPAN + r"$", "$2، ہر مہینے تقریباً <em>$1</em> TDS"),
    (r"^About <em>" + A + r"</em> a month in TDS in March$", "مارچ میں تقریباً <em>$1</em> TDS"),
    (r"^Tax left " + A + r" spread evenly over " + _N + r", with " + A + r" in March\. Typical; your employer’s payroll may differ\.$",
     "باقی ٹیکس $1، $2 میں برابر بٹا، مارچ میں $3۔ " + _TYP),
    (r"^Tax left " + A + r" spread evenly over " + _N + r"\. Typical; your employer’s payroll may differ\.$", "باقی ٹیکس $1، $2 میں برابر بٹا۔ " + _TYP),
    (r"^<b>More than before:</b> " + A + r" a month above your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>پہلے سے زیادہ:</b> اب تک کے آپ کے ماہانہ اوسط $2 سے ہر مہینے $1 زیادہ ($4 میں $3)۔"),
    (r"^<b>Less than before:</b> " + A + r" a month below your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>پہلے سے کم:</b> اب تک کے آپ کے ماہانہ اوسط $2 سے ہر مہینے $1 کم ($4 میں $3)۔"),
    (r"^The same as your average so far of " + A + r" a month\.$", "اب تک کے آپ کے ماہانہ اوسط $1 کے برابر۔"),
    (r"^" + _N + r" as you entered$", "$1، جیسا آپ نے درج کیا"),
    (r"^" + _N + r" from today’s date in India \((\d{4}-\d{2}-\d{2})\)$", "بھارت کی آج کی تاریخ ($2) سے $1"),
    (r"^" + A + r" ÷ (\d+), rounded to the nearest rupee$", "$1 ÷ $2، قریب ترین روپے تک"),
    (r"^" + A + r" ÷ " + _N + r"$", "$1 ÷ $2"),
    (r"^My TDS for " + _SPAN + r": about " + A + r" a month\.$", "$1 تک میرا TDS: ہر مہینے تقریباً $2۔"),
]
