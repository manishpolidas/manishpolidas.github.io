"""Kashmiri page ks/tax-year-converter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/year-labels.js."""
import config as C

from tools.i18n.ks.ui import SHORT
from tools.i18n.rx import D, LNK as _LNK

Y = C.TAX_YEAR

PAGE = dict(
    name="کُس ؤری؟ ٹیکس ؤری تہٕ اسیسمنٹ ؤری",
    title=f"کُس ؤری؟ ٹیکس ؤری، مٲلی ؤری تہٕ اسیسمنٹ ؤری (AY)، کٲشرِس منٛز | {C.SITE_NAME}",
    desc="کانٛہہ تٲریخ یا مٲلی ؤری درج کٔرِو: سۄ آمدنی چھےٚ کٔمِس ؤرِیس ہٕنٛز، امیُک پرون اسیسمنٹ ؤری (AY) کیاہ چھُ، تہٕ کُس انکم ٹیکس ایکٹ چھُ لاگوٗ۔",
    blurb="تٲریخہِ پؠٹھٕ مٲلی ؤری، پرون اسیسمنٹ ؤری (AY) تہٕ لاگوٗ ایکٹ۔",
    h1="کُس ؤری؟ ٹیکس ؤری تہٕ اسیسمنٹ ؤری",
    lede="یَتھ تٲریخہِ آمدنی آیہٕ سۄ درج کٔرِو، یا کانٛہہ مٲلی ؤری۔ توٚہۍ ؤچھِو آمدنی چھےٚ کٔمِس ؤرِیس ہٕنٛز، امیُک پرون اسیسمنٹ ؤری (assessment year) کیاہ چھُ اگر آسہِ، تہٕ کُس ایکٹ چھُ لاگوٗ۔ 1 اپریل 2026 پؠٹھٕ چھُ انکم ٹیکس ایکٹ، 2025 صرف ٹیکس ؤرِیس (tax year) ہٕنٛز کتھ کران: امہِ منٛز چھُنہٕ اسیسمنٹ ؤری۔",
    small=f"مٲلی ؤری چھُ 1 اپریل پؠٹھٕ 31 مارٕچ تام چلان۔ یہِ صفحہٕ چھُ 2000-01 پؠٹھٕ {Y} تام ؤری ہاوان۔ ؤرِیہِ منٛز شروٗع گوٚمتِس کاروبارُک گۄڈنیُک ٹیکس ؤری چھُ لۄکُٹ آسان، مگر ناو روزان سُے۔ " + SHORT,
    secs=[("قاعدٕ", [
        "1 اپریل 2025 پؠٹھٕ 31 مارٕچ 2026 تام آمدنی: مٲلی ؤری 2025-26 (پتمُت ؤری، previous year)، اسیسمنٹ ؤری 2026-27، انکم ٹیکس ایکٹ، 1961۔",
        "1 اپریل 2026 پؠٹھٕ 31 مارٕچ 2027 تام آمدنی: ٹیکس ؤری 2026-27، کانٛہہ اسیسمنٹ ؤری نہٕ، انکم ٹیکس ایکٹ، 2025۔",
        "1961 کِس ایکٹس منٛز اوس اَکِس مٲلی ؤرِیہِ (پتمُت ؤری) ہٕنٛزِ آمدنی پؠٹھ یِنہٕ وٲلِس ؤرِیس، یعنی اسیسمنٹ ؤرِیس منٛز ٹیکس لگان: 2025-26 ہٕنٛزِ آمدنی ہُنٛد اسیسمنٹ ؤری چھُ 2026-27۔",
        "2025 ہُنٛد ایکٹ چھُ یِمن دۄشوٕنی لفظن ہٕنٛزِ جاے ٹیکس ؤری تھاوان: سُے مٲلی ؤری یَتھ منٛز آمدنی آیہٕ۔ انکم ٹیکس محکمکِس FAQ مطٲبق روزن 1 اپریل 2026 برونٛہہ شروٗع گوٚمتٮ۪ن سارِنی ٹیکس ؤرِیَن پؠٹھ 1961 کِس ایکٹٕچ دفعات لاگوٗ۔"]),
          ("یاد تھٲوِو", [
        "2026 منٛز 2025-26 ہٕنٛزِ آمدنی ہُنٛد رِٹَرن بَران چھِو تیٚلہِ چھُ 1961 ہُنٛد ایکٹ لاگوٗ: مٲلی ؤری 2025-26، اسیسمنٹ ؤری 2026-27۔",
        "“ٹیکس ؤری 2026-27” تہٕ “AY 2026-27” چھِ نہٕ اَکُے۔ AY 2026-27 چھُ مٲلی ؤری 2025-26 ہٕنٛزِ آمدنی ہُنٛد پرون ناو؛ ٹیکس ؤری 2026-27 چھےٚ 1 اپریل 2026 پؠٹھٕ 31 مارٕچ 2027 تام آمدنی۔",
        "پرٛتھ ؤرِیہِ کِس رِٹَرنس چھےٚ وقتٕچ حد: گۄڈٕ دیرِ سان (belated) تہٕ نظر ثانی (revised) رِٹَرن، پتہٕ اَپڈیٹڈ رِٹَرن (ITR-U)۔ یِم گُزرن تیٚلہِ چھُ سُہ ؤری صرف نوٹسہٕ یا دیر معٲفی (condonation) سٟتۍ کھلان۔"])])

W = {}

E = {
    # tax-year-converter (static/t/year-labels.js)
    "When was the income earned?": "آمدنی کر آیہٕ؟",
    "Look up by": "امہِ ذٔریعہٕ ژھانڈِو", "A date": "اَکھ تٲریخ", "A financial year": "اَکھ مٲلی ؤری",
    "Date the income was earned": "آمدنی آنہٕ چہِ تٲریخ",
    "A salary month, a sale date, the day interest was credited": "تنخواہٕچ رٮ۪تھ، کِنِتھ تٲریخ، سوٗد جمع گژھنُک دُہ",
    "Or a financial year": "یا مٲلی ؤری",
    "Like 2021-22; used when you pick “A financial year”": "مثلاً 2021-22؛ ییٚلہِ توٚہۍ “اَکھ مٲلی ؤری” ژارِو تیٚلہِ ورتاونہٕ یِوان",
    "Your year": "تُہُنٛد ؤری",
    "Enter a date or a financial year.": "تٲریخ یا مٲلی ؤری درج کٔرِو۔",
    "Enter a financial year, like 2021-22.": "مٲلی ؤری درج کٔرِو، مثلاً 2021-22۔",
    "That isn’t a financial year. Type it like 2021-22: two years in a row.": "یہِ چھُنہٕ مٲلی ؤری۔ یِتھہٕ پٲٹھۍ لیٚکھِو 2021-22: زٕ ؤری لگاتار۔",
    "Enter the date the income was earned.": "آمدنی آنہٕ چہِ تٲریخ درج کٔرِو۔",
    "That isn’t a real date. Pick it from the calendar.": "یہِ چھےٚ نہٕ اصل تٲریخ۔ کیلنڈرس منٛزٕ ژٲرِو۔",
    "Date or year": "تٲریخ یا ؤری", "Year": "ؤری", "Law": "قانون", "Assessment year": "اسیسمنٹ ؤری",
    "Financial year (previous year)": "مٲلی ؤری (پتمُت ؤری)",
    "Income-tax Act, 2025": "انکم ٹیکس ایکٹ، 2025", "Income-tax Act, 1961": "انکم ٹیکس ایکٹ، 1961",
    "None: the 2025 Act dropped the term": "کانٛہہ نہٕ: 2025 کِس ایکٹن ترٛوو یہِ لفظ",
    "The belated and revised windows have closed; an updated return may still be open.":
        "دیرِ سان تہٕ نظر ثانی رِٹَرنٕچ مُدت گیہٕ بنٛد؛ اَپڈیٹڈ رِٹَرن ہیٚکہِ وُنہِ کھلہٕ آسِتھ۔",
}

P = [
    # tax-year-converter
    (r"^Financial year (\d{4}-\d{2})$", "مٲلی ؤری $1"),
    (r"^Earned on " + D + r"$", "$1 کمٲومُت"),
    (r"^Tax year (\d{4}-\d{2}): <em>not added yet</em>$", "ٹیکس ؤری $1: <em>وُنہِ ژٕھنہٕ آمُت نہٕ</em>"),
    (r"^This site covers income up to tax year (\d{4}-\d{2}) \(to " + D + r"\)\. Rates and dates for (\d{4}-\d{2}) will be added once they are announced\.$",
     "یہِ سایٹ چھےٚ ٹیکس ؤری $1 ($2 تام) تام آمدنی ہاوان۔ $3 ہٕنٛدۍ شرحہٕ تہٕ تٲریخہٕ ژٕھنہٕ یِن اعلان گژھنہٕ پتہٕ۔"),
    (r"^Financial year (\d{4}-\d{2}): <em>older than this page covers</em>$", "مٲلی ؤری $1: <em>یَتھ صفحس کھوتہٕ پرون</em>"),
    (r"^This page goes back to (\d{4}-\d{2})\. Under the 1961 Act the assessment year is the next year: (\d{4}-\d{2})\.$",
     "یہِ صفحہٕ چھُ $1 تام پتہٕ گژھان۔ 1961 کِس ایکٹس منٛز چھُ اسیسمنٹ ؤری یِنہٕ وول ؤری: $2۔"),
    (r"^Tax year <em>(\d{4}-\d{2})</em>, under the Income-tax Act, 2025$", "ٹیکس ؤری <em>$1</em>، انکم ٹیکس ایکٹ، 2025 تحت"),
    (r"^The 2025 Act has no assessment year: income earned from " + D + r" to " + D + r" is tax year (\d{4}-\d{2}), and that is the label on its return\.$",
     "2025 کِس ایکٹس منٛز چھُنہٕ اسیسمنٹ ؤری: $1 پؠٹھٕ $2 تام کمٲومٕژ آمدنی چھےٚ ٹیکس ؤری $3، تہٕ امہِ کِس رِٹَرنس پؠٹھ چھُ سُے ناو۔"),
    (r"^Tax year (\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "ٹیکس ؤری $1 ($2 پؠٹھٕ $3 تام)"),
    (r"^(\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "$1 ($2 پؠٹھٕ $3 تام)"),
    (r"^The return for (\d{4}-\d{2}) is due by " + D + r" for most people\.$", "$1 ہُنٛد رِٹَرن چھُ زیادٕ تر لوکن خٲطرٕ $2 تام واجِب۔"),
    (r"^Work out the tax: the " + _LNK + r"income tax calculator(</a>), " + _LNK + r"old or new regime(</a>) and the " + _LNK + r"advance tax calculator(</a>)\.$",
     "ٹیکس حساب کٔرِو: $1انکم ٹیکس کیلکولیٹر$2، $3پرون یا نۆو نظام$4 تہٕ $5اؠڈوانس ٹیکس کیلکولیٹر$6۔"),
    (r"^Financial year (\d{4}-\d{2}): <em>assessment year (\d{4}-\d{2})</em>, under the Income-tax Act, 1961$",
     "مٲلی ؤری $1: <em>اسیسمنٹ ؤری $2</em>، انکم ٹیکس ایکٹ، 1961 تحت"),
    (r"^Income of a financial year before 2026-27 is taxed under the 1961 Act, in the next year, the assessment year\. Returns and notices for it say AY (\d{4}-\d{2}), even when they are filed or sent after 1 April 2026\.$",
     "2026-27 برونٛہہ کِس مٲلی ؤرِیہِ ہٕنٛزِ آمدنی پؠٹھ چھُ 1961 کِس ایکٹ تحت یِنہٕ وٲلِس ؤرِیس، یعنی اسیسمنٹ ؤرِیس منٛز ٹیکس لگان۔ امہِ ہٕنٛدٮ۪ن رِٹَرنن تہٕ نوٹسن پؠٹھ چھُ AY $1 لیکھِتھ، چاہے تِم 1 اپریل 2026 پتہٕ فائل یا سوزنہٕ یِن۔"),
    (r"^A belated 2025-26 return is open until " + D + r"; a filed one can be revised until " + D + r"\.$",
     "2025-26 ہُنٛد دیرِ سان رِٹَرن چھُ $1 تام کھلہٕ؛ فائل کوٚرمُت رِٹَرن ہیٚکہِ $2 تام نظر ثانی گٔژِتھ۔"),
    (r"^The belated window closed on " + D + r"; a filed return can be revised until " + D + r"\.$",
     "دیرِ سان رِٹَرنٕچ مُدت گیہٕ $1 بنٛد؛ فائل کوٚرمُت رِٹَرن ہیٚکہِ $2 تام نظر ثانی گٔژِتھ۔"),
    (r"^See " + _LNK + r"your 2025-26 options today(</a>)\.$", "ؤچھِو $1اَز تُہٕنٛدۍ 2025-26 ہٕنٛدۍ اختیار$2۔"),
    (r"^Belated and revised returns for (\d{4}-\d{2}) have closed\. An updated return \(ITR-U\) is open until " + D + r", at extra tax\.$",
     "$1 ہٕنٛدۍ دیرِ سان تہٕ نظر ثانی رِٹَرن گیہٕ بنٛد۔ اَپڈیٹڈ رِٹَرن (ITR-U) چھُ $2 تام کھلہٕ، اِضٲفی ٹیکسس سٟتۍ۔"),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated \(ITR-U, which ran until " + D + r"\)\.$",
     "$1 ہُنٛد رِٹَرن فائل یا بدلاونٕچ مُدت گیہٕ بنٛد: دیرِ سان، نظر ثانی تہٕ اَپڈیٹڈ (ITR-U، یُس $2 تام اوس)۔"),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated return\.$",
     "$1 ہُنٛد رِٹَرن فائل یا بدلاونٕچ مُدت گیہٕ بنٛد: دیرِ سان، نظر ثانی تہٕ اَپڈیٹڈ رِٹَرن۔"),
    (r"^See the " + _LNK + r"revised return checker(</a>) and the " + _LNK + r"updated return calculator(</a>)\.$",
     "ؤچھِو $1نظر ثانی رِٹَرن چیکر$2 تہٕ $3اَپڈیٹڈ رِٹَرن کیلکولیٹر$4۔"),
    (r"^For a notice about this year, see the " + _LNK + r"notice explainer(</a>)\.$", "یَتھ ؤرِیہِ متعلق نوٹسہٕ خٲطرٕ ؤچھِو $1نوٹس سمجھاونہٕ وول$2۔"),
    (r"^Checked as on " + D + r"\. Information, not advice\.$", "$1 پؠٹھ جانٛچمُت۔ یہِ چھےٚ معلومات، مشورٕ نہٕ۔"),
    (r"^Financial year (\d{4}-\d{2}) is assessment year (\d{4}-\d{2}) \(Income-tax Act, 1961\)\.$", "مٲلی ؤری $1 چھُ اسیسمنٹ ؤری $2 (انکم ٹیکس ایکٹ، 1961)۔"),
    (r"^Income from " + D + r" is tax year (\d{4}-\d{2}) \(Income-tax Act, 2025, no assessment year\)\.$",
     "$1 ہٕنٛز آمدنی چھےٚ ٹیکس ؤری $2 (انکم ٹیکس ایکٹ، 2025، کانٛہہ اسیسمنٹ ؤری نہٕ)۔"),
]
