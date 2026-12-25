"""Urdu page hi/tax-year-converter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/year-labels.js."""
import config as C

from tools.i18n.ur.ui import SHORT
from tools.i18n.rx import D, LNK as _LNK

Y = C.TAX_YEAR

PAGE = dict(
    name="کون سا سال؟ ٹیکس سال اور تشخیصی سال",
    title=f"کون سا سال؟ ٹیکس سال، مالی سال اور تشخیصی سال (AY)، اردو میں | {C.SITE_NAME}",
    desc="کوئی تاریخ یا مالی سال درج کریں: وہ آمدنی کس سال کی ہے، اس کا پرانا تشخیصی سال (AY) کیا ہے، اور کون سا انکم ٹیکس ایکٹ لاگو ہوتا ہے۔",
    blurb="تاریخ سے مالی سال، پرانا تشخیصی سال (AY) اور لاگو ہونے والا ایکٹ۔",
    h1="کون سا سال؟ ٹیکس سال اور تشخیصی سال",
    lede="جس تاریخ کو آمدنی ہوئی وہ درج کریں، یا کوئی مالی سال۔ آپ کو دکھے گا کہ آمدنی کس سال کی ہے، اس کا پرانا تشخیصی سال (assessment year) "
         "کیا ہے اگر ہو، اور کون سا ایکٹ لاگو ہوتا ہے۔ 1 اپریل 2026 سے انکم ٹیکس ایکٹ، 2025 صرف ٹیکس سال (tax year) کی بات کرتا ہے: "
         "اس میں تشخیصی سال نہیں ہے۔",
    small=f"مالی سال 1 اپریل سے 31 مارچ تک چلتا ہے۔ یہ صفحہ 2000-01 سے {Y} تک کے سال بتاتا ہے۔ سال کے بیچ شروع ہوئے کاروبار کا پہلا "
          "ٹیکس سال چھوٹا ہوتا ہے، لیکن نام وہی رہتا ہے۔ " + SHORT,
    secs=[("قاعدے", [
        "1 اپریل 2025 سے 31 مارچ 2026 تک کی آمدنی: مالی سال 2025-26 (گزشتہ سال، previous year)، تشخیصی سال 2026-27، انکم ٹیکس ایکٹ، 1961۔",
        "1 اپریل 2026 سے 31 مارچ 2027 تک کی آمدنی: ٹیکس سال 2026-27، کوئی تشخیصی سال نہیں، انکم ٹیکس ایکٹ، 2025۔",
        "1961 کے ایکٹ میں ایک مالی سال (گزشتہ سال) کی آمدنی پر اگلے سال، یعنی تشخیصی سال میں ٹیکس لگتا تھا: 2025-26 کی آمدنی کا تشخیصی سال 2026-27 ہے۔",
        "2025 کا ایکٹ ان دونوں اصطلاحوں کی جگہ ٹیکس سال رکھتا ہے: وہی مالی سال جس میں آمدنی ہوئی۔ انکم ٹیکس محکمے کے FAQ کے مطابق "
        "1 اپریل 2026 سے پہلے شروع ہوئے تمام ٹیکس سالوں پر 1961 کے ایکٹ کی دفعات لاگو رہیں گی۔"]),
          ("دھیان رکھیں", [
        "2026 میں 2025-26 کی آمدنی کا ریٹرن بھر رہے ہیں تو 1961 کا ایکٹ لاگو ہے: مالی سال 2025-26، تشخیصی سال 2026-27۔",
        "“ٹیکس سال 2026-27” اور “AY 2026-27” ایک نہیں ہیں۔ AY 2026-27 مالی سال 2025-26 کی آمدنی کا پرانا نام ہے؛ ٹیکس سال 2026-27 "
        "1 اپریل 2026 سے 31 مارچ 2027 تک کی آمدنی ہے۔",
        "ہر سال کے ریٹرن کی مدت ہوتی ہے: پہلے تاخیری (belated) اور نظرِ ثانی شدہ (revised) ریٹرن، پھر اپ ڈیٹڈ ریٹرن (ITR-U)۔ "
        "یہ گزر جائیں تو وہ سال صرف نوٹس یا تاخیر کی معافی (condonation) سے کھلتا ہے۔"])])

W = {}

E = {
    # tax-year-converter (static/t/year-labels.js)
    "When was the income earned?": "آمدنی کب ہوئی؟",
    "Look up by": "کس سے تلاش کریں", "A date": "ایک تاریخ", "A financial year": "ایک مالی سال",
    "Date the income was earned": "جس تاریخ کو آمدنی ہوئی",
    "A salary month, a sale date, the day interest was credited": "تنخواہ کا مہینہ، فروخت کی تاریخ، یا جس دن سود اکاؤنٹ میں آیا",
    "Or a financial year": "یا کوئی مالی سال",
    "Like 2021-22; used when you pick “A financial year”": "جیسے 2021-22؛ تب کام آتا ہے جب آپ “ایک مالی سال” چنیں",
    "Your year": "آپ کا سال",
    "Enter a date or a financial year.": "کوئی تاریخ یا مالی سال درج کریں۔",
    "Enter a financial year, like 2021-22.": "کوئی مالی سال درج کریں، جیسے 2021-22۔",
    "That isn’t a financial year. Type it like 2021-22: two years in a row.": "یہ مالی سال نہیں ہے۔ اسے 2021-22 کی طرح لکھیں: لگاتار دو سال۔",
    "Enter the date the income was earned.": "جس تاریخ کو آمدنی ہوئی وہ درج کریں۔",
    "That isn’t a real date. Pick it from the calendar.": "یہ اصل تاریخ نہیں ہے۔ کیلنڈر سے چنیں۔",
    "Date or year": "تاریخ یا سال", "Year": "سال", "Law": "قانون", "Assessment year": "تشخیصی سال (assessment year)",
    "Financial year (previous year)": "مالی سال (گزشتہ سال، previous year)",
    "Income-tax Act, 2025": "انکم ٹیکس ایکٹ، 2025", "Income-tax Act, 1961": "انکم ٹیکس ایکٹ، 1961",
    "None: the 2025 Act dropped the term": "کوئی نہیں: 2025 کے ایکٹ نے یہ اصطلاح ہٹا دی",
    "The belated and revised windows have closed; an updated return may still be open.":
        "تاخیری (belated) اور نظرِ ثانی شدہ (revised) ریٹرن کی مدت گزر چکی ہے؛ اپ ڈیٹڈ ریٹرن (updated return) ابھی کھلا ہو سکتا ہے۔",
}

P = [
    # tax-year-converter
    (r"^Financial year (\d{4}-\d{2})$", "مالی سال $1"),
    (r"^Earned on " + D + r"$", "آمدنی کی تاریخ: $1"),
    (r"^Tax year (\d{4}-\d{2}): <em>not added yet</em>$", "ٹیکس سال $1: <em>ابھی شامل نہیں کیا گیا</em>"),
    (r"^This site covers income up to tax year (\d{4}-\d{2}) \(to " + D + r"\)\. Rates and dates for (\d{4}-\d{2}) will be added once they are announced\.$",
     "یہ سائٹ ٹیکس سال $1 ($2 تک) تک کی آمدنی بتاتی ہے۔ $3 کی شرحیں اور تاریخیں اعلان ہونے پر شامل کی جائیں گی۔"),
    (r"^Financial year (\d{4}-\d{2}): <em>older than this page covers</em>$", "مالی سال $1: <em>اس صفحے کی حد سے پرانا</em>"),
    (r"^This page goes back to (\d{4}-\d{2})\. Under the 1961 Act the assessment year is the next year: (\d{4}-\d{2})\.$",
     "یہ صفحہ $1 تک پیچھے جاتا ہے۔ 1961 کے ایکٹ میں تشخیصی سال اگلا سال ہوتا ہے: $2۔"),
    (r"^Tax year <em>(\d{4}-\d{2})</em>, under the Income-tax Act, 2025$", "ٹیکس سال <em>$1</em>، انکم ٹیکس ایکٹ، 2025 کے تحت"),
    (r"^The 2025 Act has no assessment year: income earned from " + D + r" to " + D + r" is tax year (\d{4}-\d{2}), and that is the label on its return\.$",
     "2025 کے ایکٹ میں تشخیصی سال نہیں ہے: $1 سے $2 تک کی آمدنی ٹیکس سال $3 کی ہے، اور اس کے ریٹرن پر یہی نام ہوتا ہے۔"),
    (r"^Tax year (\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "ٹیکس سال $1 ($2 سے $3)"),
    (r"^(\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "$1 ($2 سے $3)"),
    (r"^The return for (\d{4}-\d{2}) is due by " + D + r" for most people\.$", "زیادہ تر لوگوں کے لیے $1 کا ریٹرن $2 تک بھرنا ہے۔"),
    (r"^Work out the tax: the " + _LNK + r"income tax calculator(</a>), " + _LNK + r"old or new regime(</a>) and the " + _LNK + r"advance tax calculator(</a>)\.$",
     "ٹیکس نکالیں: $1انکم ٹیکس کیلکولیٹر$2، $3پرانا یا نیا نظام$4 اور $5پیشگی ٹیکس کیلکولیٹر$6۔"),
    (r"^Financial year (\d{4}-\d{2}): <em>assessment year (\d{4}-\d{2})</em>, under the Income-tax Act, 1961$",
     "مالی سال $1: <em>تشخیصی سال $2</em>، انکم ٹیکس ایکٹ، 1961 کے تحت"),
    (r"^Income of a financial year before 2026-27 is taxed under the 1961 Act, in the next year, the assessment year\. Returns and notices for it say AY (\d{4}-\d{2}), even when they are filed or sent after 1 April 2026\.$",
     "2026-27 سے پہلے کے مالی سال کی آمدنی پر 1961 کے ایکٹ کے تحت اگلے سال، یعنی تشخیصی سال میں ٹیکس لگتا ہے۔ اس کے ریٹرن اور نوٹس میں AY $1 لکھا ہوتا ہے، چاہے وہ 1 اپریل 2026 کے بعد بھرے یا بھیجے جائیں۔"),
    (r"^A belated 2025-26 return is open until " + D + r"; a filed one can be revised until " + D + r"\.$",
     "2025-26 کا تاخیری (belated) ریٹرن $1 تک بھرا جا سکتا ہے؛ بھرے ہوئے ریٹرن پر $2 تک نظرِ ثانی (revise) کی جا سکتی ہے۔"),
    (r"^The belated window closed on " + D + r"; a filed return can be revised until " + D + r"\.$",
     "تاخیری (belated) ریٹرن کی مدت $1 کو گزر گئی؛ بھرے ہوئے ریٹرن پر $2 تک نظرِ ثانی (revise) کی جا سکتی ہے۔"),
    (r"^See " + _LNK + r"your 2025-26 options today(</a>)\.$", "دیکھیں: $1آج 2025-26 کے لیے آپ کے اختیارات$2۔"),
    (r"^Belated and revised returns for (\d{4}-\d{2}) have closed\. An updated return \(ITR-U\) is open until " + D + r", at extra tax\.$",
     "$1 کے تاخیری (belated) اور نظرِ ثانی شدہ (revised) ریٹرن کی مدت گزر چکی ہے۔ اپ ڈیٹڈ ریٹرن (ITR-U) $2 تک کھلا ہے، اضافی ٹیکس کے ساتھ۔"),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated \(ITR-U, which ran until " + D + r"\)\.$",
     "$1 کا ریٹرن بھرنے یا بدلنے کی ساری مدتیں گزر چکی ہیں: تاخیری، نظرِ ثانی شدہ اور اپ ڈیٹڈ (ITR-U، جو $2 تک کھلا تھا)۔"),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated return\.$",
     "$1 کا ریٹرن بھرنے یا بدلنے کی ساری مدتیں گزر چکی ہیں: تاخیری، نظرِ ثانی شدہ اور اپ ڈیٹڈ ریٹرن۔"),
    (r"^See the " + _LNK + r"revised return checker(</a>) and the " + _LNK + r"updated return calculator(</a>)\.$",
     "دیکھیں: $1نظرِ ثانی شدہ ریٹرن کی جانچ$2 اور $3اپ ڈیٹڈ ریٹرن کیلکولیٹر$4۔"),
    (r"^For a notice about this year, see the " + _LNK + r"notice explainer(</a>)\.$", "اس سال کے کسی نوٹس کے لیے $1نوٹس کی وضاحت$2 دیکھیں۔"),
    (r"^Checked as on " + D + r"\. Information, not advice\.$", "$1 کی صورتِ حال کے مطابق۔ یہ معلومات ہے، مشورہ نہیں۔"),
    (r"^Financial year (\d{4}-\d{2}) is assessment year (\d{4}-\d{2}) \(Income-tax Act, 1961\)\.$", "مالی سال $1 کا تشخیصی سال $2 ہے (انکم ٹیکس ایکٹ، 1961)۔"),
    (r"^Income from " + D + r" is tax year (\d{4}-\d{2}) \(Income-tax Act, 2025, no assessment year\)\.$",
     "$1 سے ہونے والی آمدنی ٹیکس سال $2 کی ہے (انکم ٹیکس ایکٹ، 2025، کوئی تشخیصی سال نہیں)۔"),
]
