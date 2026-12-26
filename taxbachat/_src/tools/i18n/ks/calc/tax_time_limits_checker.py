"""ks page ks/tax-time-limits-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/tax_time_limits.py (the form) and static/t/tax-time-limits.js (the result).
Drafted from the Hindi module (tools/i18n/hi/calc/tax_time_limits_checker.py); the words of the appeal page are reused."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2

PAGE = dict(
    name='ٹیکس نوٹِسٕچ مُدَت جانٛچ',
    title='کیا اِنکم ٹیکس نوٹِس آو وَقتس پیٚٹھ؟ 2025 کِس ایکٹس منٛز مُدَتہٕ' + " | " + C.SITE_NAME,
    desc='وُچھِو کیا اِطلاع، جانٛچ (scrutiny) ہُک نوٹِس، دوبارٕ تعیُنُک نوٹِس یا دُرستی آیہِ وَقتس پیٚٹھ: اِنکم ٹیکس ایکٹ، 2025 کِس دفعہ 270، 282 تہٕ 287 مُطابِق۔',
    blurb='کیا نوٹِس چھُ وَقتس پیٚٹھ؟ اِطلاع، جانٛچ ہُک نوٹِس، دوبارٕ تعیُنُک نوٹِس تہٕ دُرستی ہٕنز آخری تٲریخ۔',
    h1='ٹیکس نوٹِسٕچ مُدَت جانٛچ',
    lede='اِطلاع (intimation)، جانٛچ (scrutiny) ہُک نوٹِس، ژٕھٹمٕژ آمدنی (escaped income) ہُک نوٹِس یا دُرستی ہُک حُکم میوٗلُو؟ ٹیکس ؤری، ریٹرن بَرنٕچ تٲریخ تہٕ نوٹِسٕچ تٲریخ دِیِو۔ پرٛتھ قدمس خٲطرٕ ایکٹٕچ دِتمٕژ آخری تٲریخ تہٕ یہِ زِ توٚہنٛد نوٹِس آو تَمہِ اَندر کیا، یِیہِ نَظر۔',
    small='ٹیکس ؤری 2026-27 پیٹھٕ اِنکم ٹیکس ایکٹ، 2025 کِس مُدَتن ہُند حِساب۔ کُنہِ ؤرِیُک اَنٛد پیٹھٕ ژور ؤری 31 مارچ تہٕ ژور ؤری ترٛے رٮ۪تھ 30 جوٗن گژھن ختم مانٕنہٕ آمٕتۍ۔ یہِ چھےٚ ایکٹٕچ سٲنۍ سمجھ، توٚہنٛدِ ماملُک فیصلہ نہٕ۔ ' + SHORT,
    secs=[
        ('مُدَتہٕ', [
            'پروسیسنگ پَتہٕ اِطلاع: یَتھ مٲلی ؤرِیس منٛز ریٹرن بوٚر، تَمِیُک اَنٛد پیٹھٕ نَو رٮ۪تھ (دفعہ 270(4)؛ پرٛون 143(1))۔ جانٛچ (scrutiny) ہُک نوٹِس: تَتھۍ مٲلی ؤرِیُک اَنٛد پیٹھٕ ترٛے رٮ۪تھ (دفعہ 270(9)؛ پرٛون 143(2))۔',
            'وجہ ہاوُن نوٹِس: ٹیکس ؤرِیُک اَنٛد پیٹھٕ ژور ؤری؛ ژٕھٹمٕژ آمدنی ₹50 لَچھ یا زیادٕ آسِہ تہٕ شےٚ ؤری (دفعہ 282(2)؛ پرٛون 148A)۔ ژٕھٹمٕژ آمدنی ہُک نوٹِس: ژور ؤری ترٛے رٮ۪تھ، یا ₹50 لَچھ یا زیادٕ پیٹھ شےٚ ؤری ترٛے رٮ۪تھ (دفعہ 282(1)؛ پرٛون 148)۔ ٹیکس ؤرِیُک اَنٛد پیٹھٕ اَکِس ؤرِیس اَندر یِمو منٛزٕ کانٛہہ نوٹِس نہٕ (دفعہ 282(3))۔',
            'دُرستی (rectification): یَتھ مٲلی ؤرِیس منٛز حُکم یا اِطلاع جٲری گوٚو، تَمِیُک اَنٛد پیٹھٕ ژور ؤری (دفعہ 287(8)؛ پرٛون 154)۔',
        ]),
        ('بروٚسہٕ کرنہٕ برٛونٛہہ', [
            'یہِ صَفہٕ چھُ ٹیکس ؤری 2026-27 پیٹھٕ برٛونٛہہ کُن۔ گۄڈنِکِن ؤرِین خٲطرٕ چھِ اِنکم ٹیکس ایکٹ، 1961 تہٕ 2025 کِس ایکٹٕک تبدیلی ہٕنٛد قٲعدٕ (دفعہ 536) فیصلہ کران: چارٹرڈ اکاؤنٹنٹ سٕتۍ جانٛچ کرٲوِو۔',
            'اپیل یا عدالتٕک حُکم، یا منظوری پینل (Approving Panel) ہٕنٛز ہدایت لاگوٗ کرنہٕ خٲطرٕ ہیٚکہِ نوٹِس کُنہِ ساتہٕ یِتھ (دفعہ 283، فنانس ایکٹ، 2026 بَدلوو)۔',
            'آخری دۄہ کِتھٕ پٲٹھۍ گنٛزرُن، نوٹِسٕچ کٲمٕژ تٲریخ مانٕنۍ، تہٕ چیر آمُت نوٹِس باطِل چھا، یہِ چھےٚ عدالت فیصلہ کران۔ تٲریخ نزدیک آسِہ تہٕ چارٹرڈ اکاؤنٹنٹ سٕتۍ مِلِو، تہٕ جواب دِیِو تٲہم وَقتس پیٚٹھ۔',
        ]),
    ],
)

W = {}

E = {
    'The tax year and your return':
        'ٹیکس ؤری تہٕ توٚہنٛد ریٹرن',
    'Before 2026-27':
        '2026-27 برٛونٛہہ',
    'The year the income was earned':
        'سُہ ؤری یَتھ منٛز آمدنی سپٕز',
    'Date you filed the return':
        'ریٹرن بَرنٕچ تٲریخ',
    'Blank if you have not filed':
        'یۄدوے نہٕ بوٚر، خٲلی تھٲوِو',
    'The notice or order':
        'نوٹِس یا حُکم',
    'What did you get?':
        'توٚہہِ کیا میوٗل؟',
    'Nothing yet: show the dates':
        'وُنہِ کینٛہہ نہٕ: تٲریخ ہٲوِو',
    'Intimation after processing (section 270(1))':
        'پروسیسنگ پَتہٕ اِطلاع (دفعہ 270(1))',
    'Scrutiny notice (section 270(8))':
        'جانٛچ (scrutiny) ہُک نوٹِس (دفعہ 270(8))',
    'Notice to show cause (section 281)':
        'وجہ ہاوُن نوٹِس (دفعہ 281)',
    'Notice about escaped income (section 280)':
        'ژٕھٹمٕژ آمدنی ہُک نوٹِس (دفعہ 280)',
    'Rectification order (section 287)':
        'دُرستی (rectification) ہُک حُکم (دفعہ 287)',
    'Date on the notice or order':
        'نوٹِس یا حُکمٕچ تٲریخ',
    'For a scrutiny notice, the date it was served on you':
        'جانٛچ ہٕنٛدِس نوٹِسس خٲطرٕ، یُس تٲریخ یہِ توٚہہِ میوٗل',
    'Escaped income named in the notice':
        'نوٹِسس منٛز وَنمٕژ ژٕھٹمٕژ آمدنی',
    'Blank if the notice does not say':
        'نوٹِسس منٛز نہٕ آسِہ لیوٚکھمُت، خٲلی تھٲوِو',
    'Rectification':
        'دُرستی (rectification)',
    'Date of the order or intimation being corrected':
        'یَتھ حُکمس یا اِطلاعس دُرستی گژھان چھےٚ، تَمِچ تٲریخ',
    'Only for a rectification order':
        'صِرف دُرستی ہٕنٛدِس حُکمس خٲطرٕ',
    'Time limits':
        'مُدَتہٕ',
    'Pick the tax year to see the time limits.':
        'مُدَتہٕ وُچھنہٕ خٲطرٕ ٹیکس ؤری ژٲرِو۔',
    'This page works out the limits of the Income-tax Act, 2025 for tax year 2026-27 onward. For an earlier year, the old Act’s limits and the 2025 Act’s transition rules (section 536) decide: verify them with a chartered accountant.':
        'یہِ صَفہٕ چھُ ٹیکس ؤری 2026-27 پیٹھٕ اِنکم ٹیکس ایکٹ، 2025 کِس مُدَتن ہُند حِساب کران۔ گۄڈنِکِس ؤرِیس خٲطرٕ چھِ پرٛانِس ایکٹس منٛز مُدَتہٕ تہٕ 2025 کِس ایکٹٕک تبدیلی ہٕنٛد قٲعدٕ (دفعہ 536) فیصلہ کران: چارٹرڈ اکاؤنٹنٹ سٕتۍ جانٛچ کرٲوِو۔',
    'Pick the tax year.':
        'ٹیکس ؤری ژٲرِو۔',
    'Check the dates.':
        'تٲریخ جانٛچِو۔',
    'Amounts can’t be below zero.':
        'رَقم ہیٚکہِ نہٕ صِفرٕ کھۄتہٕ کم آسِتھ۔',
    'Check the filing date: a return is filed after its tax year ends.':
        'ریٹرن بَرنٕچ تٲریخ جانٛچِو: ریٹرن چھُ ٹیکس ؤری ختم گژھنہٕ پَتہٕ بَرنہٕ یِوان۔',
    'Enter the date on the notice or order.':
        'نوٹِس یا حُکمٕچ تٲریخ دِیِو۔',
    'Enter the date you filed the return: the limits for an intimation and a scrutiny notice run from it.':
        'ریٹرن بَرنٕچ تٲریخ دِیِو: اِطلاع تہٕ جانٛچ ہٕنٛدِس نوٹِسٕچ مُدَت چھےٚ تَتِ پیٹھٕ گنٛزرنہٕ یِوان۔',
    'Enter the date of the order or intimation being corrected.':
        'یَتھ حُکمس یا اِطلاعس دُرستی گژھان چھےٚ، تَمِچ تٲریخ دِیِو۔',
    'Check the dates: a notice comes after the return, and a rectification after the order it corrects.':
        'تٲریخ جانٛچِو: نوٹِس چھُ ریٹرن پَتہٕ یِوان، تہٕ دُرستی تَتھ حُکمس پَتہٕ یَتھ سُہ دُرست کران چھُ۔',
    'Section 270(4): no intimation after nine months from the end of the financial year in which the return was filed.':
        'دفعہ 270(4): یَتھ مٲلی ؤرِیس منٛز ریٹرن بوٚرنہٕ آو، تَمِیُک اَنٛد پیٹھٕ نَو رٮ۪تھ پَتہٕ کانٛہہ اِطلاع نہٕ۔',
    'Section 270(9): no scrutiny notice after three months from the end of the financial year in which the return was filed.':
        'دفعہ 270(9): یَتھ مٲلی ؤرِیس منٛز ریٹرن بوٚرنہٕ آو، تَمِیُک اَنٛد پیٹھٕ ترٛے رٮ۪تھ پَتہٕ جانٛچ ہُک کانٛہہ نوٹِس نہٕ۔',
    'Section 287(8): no rectification after four years from the end of the financial year in which the order or intimation being corrected was passed.':
        'دفعہ 287(8): دُرست گژھن وٲلِس حُکمس یا اِطلاعہٕ ہٕنٛدِس مٲلی ؤرِیُک اَنٛد پیٹھٕ ژور ؤری پَتہٕ کانٛہہ دُرستی نہٕ۔',
    'The last date for each step, as the Income-tax Act, 2025 sets it.':
        'پرٛتھ قدمٕچ آخری تٲریخ، یِتھہٕ پٲٹھۍ اِنکم ٹیکس ایکٹ، 2025 مُقرَر کران چھُ۔',
    'Days to spare':
        'باقی دۄہ',
    'Days after the last date':
        'آخری تٲریخ پَتہٕ دۄہ',
    'Earliest due date the notice may set for your return (section 280(1)(c))':
        'نوٹِس ہیٚکہِ توٚہنٛدِس ریٹرنس خٲطرٕ سارِوٕے کھوٚتہٕ گۄڈنِچ یُس تٲریخ دِتھ (دفعہ 280(1)(c))',
    'Latest due date the notice may set for your return (section 280(1)(c))':
        'نوٹِس ہیٚکہِ توٚہنٛدِس ریٹرنس خٲطرٕ سارِوٕے کھوٚتہٕ پَتمِچ یُس تٲریخ دِتھ (دفعہ 280(1)(c))',
    'Needs the filing date':
        'ریٹرن بَرنٕچ تٲریخ گژھہِ',
    'Intimation after processing, last date (section 270(4))':
        'پروسیسنگ پَتہٕ اِطلاع، آخری تٲریخ (دفعہ 270(4))',
    'Scrutiny notice, last date (section 270(9))':
        'جانٛچ ہُک نوٹِس، آخری تٲریخ (دفعہ 270(9))',
    'Notice to show cause or for escaped income, not before (section 282(3))':
        'وجہ ہاوُن یا ژٕھٹمٕژ آمدنی ہُک نوٹِس، اَتھ برٛونٛہہ نہٕ (دفعہ 282(3))',
    'Notice to show cause, last date (section 282(2)(a))':
        'وجہ ہاوُن نوٹِس، آخری تٲریخ (دفعہ 282(2)(a))',
    'Notice to show cause, large escaped income (section 282(2)(b))':
        'وجہ ہاوُن نوٹِس، بٔڑ ژٕھٹمٕژ آمدنی (دفعہ 282(2)(b))',
    'Notice for escaped income, last date (section 282(1)(a))':
        'ژٕھٹمٕژ آمدنی ہُک نوٹِس، آخری تٲریخ (دفعہ 282(1)(a))',
    'Notice for escaped income, large escaped income (section 282(1)(b))':
        'ژٕھٹمٕژ آمدنی ہُک نوٹِس، بٔڑ ژٕھٹمٕژ آمدنی (دفعہ 282(1)(b))',
    'Rectification, last date (section 287(8))':
        'دُرستی، آخری تٲریخ (دفعہ 287(8))',
    'Without the filing date, the limits for an intimation and a scrutiny notice can’t be worked out.':
        'ریٹرن بَرنٕچ تٲریخ وَرٲے ہیٚکہِ نہٕ اِطلاع تہٕ جانٛچ ہٕنٛدِس نوٹِسٕچ مُدَت کڈنہٕ یِتھ۔',
    'A notice to give effect to an order in an appeal or of a court, or to directions of the Approving Panel, can come later (section 283, as replaced by the Finance Act, 2026).':
        'اپیل یا عدالتٕک حُکم، یا منظوری پینل (Approving Panel) ہٕنٛز ہدایت لاگوٗ کرنہٕ خٲطرٕ ہیٚکہِ نوٹِس پَتہٕ تہِ یِتھ (دفعہ 283، فنانس ایکٹ، 2026 بَدلوو)۔',
    'If a notice or order came outside the time limit, say so in your reply, and take it to a chartered accountant: this page is a reading of the Act, not a ruling on your case.':
        'اگر نوٹِس یا حُکم مُدَتہٕ نیٚبر آو، تہٕ جوابس منٛز لیٚکھِو یہِ، تہٕ چارٹرڈ اکاؤنٹنٹس ہٲوِو: یہِ صَفہٕ چھُ ایکٹٕچ سمجھ، توٚہنٛدِ ماملُک فیصلہ نہٕ۔',
    'Counted as we read the Act: four years from the end of the tax year end on 31 March, four years and three months on 30 June. For a scrutiny notice the Act counts the day it was served on you; for the others, the day it was issued or passed.':
        'ایکٹٕچ سٲنۍ سمجھ مُطابِق گنٛزرنہٕ آمُت: ٹیکس ؤرِیُک اَنٛد پیٹھٕ ژور ؤری 31 مارچ، تہٕ ژور ؤری ترٛے رٮ۪تھ 30 جوٗن گژھن ختم۔ جانٛچ ہٕنٛدِس نوٹِسس منٛز چھُ ایکٹ سُہ دۄہ گنٛزران یُس دۄہ نوٹِس توٚہہِ میوٗل؛ باقین منٛز سُہ دۄہ یُس دۄہ یہِ جٲری گوٚو۔',
    'Value':
        'قٲمت',
    'Notice explainer':
        'نوٹِس سمجھِو',
    'Appeal deadline and fee calculator':
        'اپیلٕچ آخری تٲریخ تہٕ فیس',
    'Intimation checker':
        'اِطلاع (intimation) جانٛچ',
}

P = [
    ('^Time limits for tax year ' + EM + '(\\d{4}-\\d{2})' + EM2 + '$',
     'ٹیکس ؤری $1$2$3 کہِ مُدَتہٕ'),
    ('^Within the time limit, which runs to ' + EM + D + EM2 + '$',
     'مُدَتہٕ اَندر، یۄس $1$2$3 تام چھےٚ'),
    ('^After the time limit, which ended on ' + EM + D + EM2 + '$',
     'مُدَتہٕ پَتہٕ، یۄس $1$2$3 ختم گیہِ'),
    ('^In time only if the escaped income is ' + EM + A + EM2 + ' or more$',
     'وَقتس پیٚٹھ، صِرف اگر ژٕھٹمٕژ آمدنی $1$2$3 یا زیادٕ آسِہ'),
    ('^Earlier than the Act allows: not before ' + EM + D + EM2 + '$',
     'ایکٹٕچ اِجازت برٛونٛہہ: $1$2$3 برٛونٛہہ نہٕ'),
    ('^Section 282\\(2\\): four years from the end of the tax year, or six years where the escaped income is ' + A + ' or more\\.$',
     'دفعہ 282(2): ٹیکس ؤرِیُک اَنٛد پیٹھٕ ژور ؤری، یا شےٚ ؤری یۄتہٕ ژٕھٹمٕژ آمدنی $1 یا زیادٕ آسِہ۔'),
    ('^Section 282\\(1\\): four years and three months from the end of the tax year, or six years and three months where the escaped income is ' + A + ' or more\\.$',
     'دفعہ 282(1): ٹیکس ؤرِیُک اَنٛد پیٹھٕ ژور ؤری ترٛے رٮ۪تھ، یا شےٚ ؤری ترٛے رٮ۪تھ یۄتہٕ ژٕھٹمٕژ آمدنی $1 یا زیادٕ آسِہ۔'),
    ('^A large escaped income means ' + A + ' or more \\(section 282\\(1\\)\\(b\\) and \\(2\\)\\(b\\)\\)\\. For a notice under section 280 the officer must also hold books, documents or evidence that show it\\.$',
     'بٔڑ ژٕھٹمٕژ آمدنی گٔیہِ $1 یا زیادٕ (دفعہ 282(1)(b) تہٕ (2)(b))۔ دفعہ 280 کِس نوٹِسس خٲطرٕ گژھن افسرس نِش یہِ ہاوَن وٲلۍ کھاتہٕ، دستاویز یا ثبوت تہِ آسٕنۍ۔'),
    ('^(\\d+) days?$',
     '$1 دۄہ'),
    ('^(Tax year|Date on the notice or order|Days to spare|Days after the last date|Earliest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Latest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Intimation after processing, last date \\(section 270\\(4\\)\\)|Scrutiny notice, last date \\(section 270\\(9\\)\\)|Notice to show cause or for escaped income, not before \\(section 282\\(3\\)\\)|Notice to show cause, last date \\(section 282\\(2\\)\\(a\\)\\)|Notice to show cause, large escaped income \\(section 282\\(2\\)\\(b\\)\\)|Notice for escaped income, last date \\(section 282\\(1\\)\\(a\\)\\)|Notice for escaped income, large escaped income \\(section 282\\(1\\)\\(b\\)\\)|Rectification, last date \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
