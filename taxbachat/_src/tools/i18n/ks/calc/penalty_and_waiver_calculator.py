"""Kashmiri page ks/penalty-and-waiver-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/penalty_waiver.py (the form; the rates in RULE, read here too) and static/t/penalty-waiver.js.
Written in round 64 with the English page; every figure comes from RULE or through $n."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, RATE
from tools.penalty_waiver import RULE

_pc = lambda x: f"{round(x * 100)}%"
p50, p200, p100, p120 = _pc(RULE["under"]), _pc(RULE["mis"]), _pc(RULE["lieu"]), _pc(RULE["lieu_g"])
ty = C.TAX_YEAR

PAGE = dict(
    name=f'جُرمانہٕ تہٕ اَمہِ ہٕنٛز مٲفی',
    title=f'کم یا غلط آمدنی ہاوٕنۍ پؠٹھ جُرمانہٕ تہٕ اَمہِ ہٕنٛز مٲفی، دۄشوٕنی ایکٹن منٛز' + ' | ' + C.SITE_NAME,
    desc=f'اسیسمنٹ آرڈرس منٛز آمدنی ہُرٕژ؟ کم یا غلط آمدنی ہاوٕنۍ پؠٹھ جُرمانہٕ کوتاہ، مٲفی ہُنٛد وَتھ کھوٗلمُت چھا، اَمِچ لاگت تہٕ درخواستٕچ آخری تٲریخ ؤچھِو۔',
    blurb=f'کم یا غلط آمدنی ہاوٕنۍ پؠٹھ جُرمانہٕ، تہٕ اپیلہِ بجاے ٹیکس بٔرِتھ اَمہِ ہٕنٛز مٲفی، دۄشوٕنی ایکٹن منٛز۔',
    h1=f'جُرمانہٕ تہٕ اَمہِ ہٕنٛز مٲفی',
    lede=f'اسیسمنٹ آرڈرن چھےٚ توٚہنٛز آمدنی ہُرٲومٕژ تہٕ جُرمانہٕچ نوٹس ہیٚکہِ یِتھ۔ پَنٕنۍ ریٹرن تہٕ آرڈرٕکۍ انٛدٕ درج کٔرِو: کم یا غلط آمدنی ہُنٛد جُرمانہٕ، مٲفی ہُنٛد وَتھ کھوٗلمُت چھا، اَتھ منٛز کوتاہ لگہِ تہٕ درخواستٕچ آخری تٲریخ۔',
    small=f'تِتھِس رٲہایشی فردس خٲطرٕ یُس سینیر شہری چھُنہٕ، سلیب شرحن وٲلِس آمدنی پؠٹھ (سیکشن 195 چ آمدنی پَنٕنِس شرحس پؠٹھ)۔ جُرمانہٕ چھُ پورٕ فرقس پؠٹھ کوڈمُت؛ کوتاہ آمدنی کم ہاونہٕ آیہِ، یہِ چھُ آرڈر طے کران۔ سوٗد چھُنہٕ شٲمِل۔' + ' ' + SHORT,
    secs=[
        (f'یہِ کِتھہٕ پٲٹھۍ چھُ کڑنہٕ یِوان', [
            f'اسیسمنٹس منٛز ریٹرنہٕ کھوتہٕ زیادٕ آمدنی لَبنہٕ یِیہِ تیٚلہِ چھُ سُے فرق کم ہاونہٕ آمٕژ آمدنی۔ جُرمانہٕ چھُ اَتھ پؠٹھ ٹیکسُک {p50}، تہٕ غلط معلومات (misreporting) آسہِ تیٚلہِ {p200}: حقیقت ژوٗرِ تھاوٕنۍ، سرمایہ کٲری یا وصولی درج نہٕ کرٕنۍ، اَپٕز اندراج، ثبوتہٕ ورٲے خرچ، تہٕ ٹیکس ؤری 2026-27 پؠٹھٕ ریٹرنس منٛز نہٕ آسن وٲج سیکشن 195 چ آمدنی (انکم ٹیکس ایکٹ، 2025 ہُنٛد سیکشن 439؛ گۄڈٕ 1961 کِس ایکٹس ہُنٛد سیکشن 270A)۔',
            f'جُرمانہٕ بجاے ہیٚکِو توٚہۍ اسیسنگ افسرس درخواست دِتھ، اگر آرڈرٕک ٹیکس تہٕ سوٗد ڈیمانڈ نوٹسٕچ تٲریخ تام بٔرِو تہٕ اپیل نہٕ کٔرِو۔ غلط معلوماتٕکِس معاملس منٛز چھُ جُرمانہٕ بدلہٕ کم ہاونہٕ آمٕژ آمدنی ہٕندِس ٹیکسُک {p100} اضٲفی انکم ٹیکس تہِ بَرُن (سیکشن 195 چ آمدنی پؠٹھ {p120})۔ فنانس ایکٹ، 2026 کوٚر یہِ وَتھ غلط معلوماتٕکین معاملن خٲطرٕ تہِ کھوٗلِتھ: 2025 کِس ایکٹس ہُنٛد سیکشن 440، تہٕ 1961 کِس ایکٹس ہُنٛد سیکشن 270AA۔',
            f'یَتھ رٮ۪تس منٛز آرڈر میوٗل، سُہ رٮ۪تھ ختم گژھنہٕ پتہٕ اَکِس رٮ۪تس اَندر چھےٚ درخواست دِنۍ۔ درخواست میلنہٕ وول رٮ۪تھ ختم گژھنہٕ پتہٕ ترٛیٚن رٮ۪تن منٛز چھُ افسر فیصلہٕ کران۔',
        ]),
        (f'فیصلہٕ کرنہٕ برونٛہہ', [
            f'مٲفی ہُنٛد وَتھ رَٹُن چھُ اپیل ترٲوٕنۍ۔ اگر آمدنی حقیقت یا قانونٕکہِ لحاظہٕ غلط جوڑنہٕ آمٕژ چھےٚ، تیٚلہِ ہیٚکہِ اپیل بچاونہٕ آمتِس جُرمانس کھوتہٕ زیادٕ کامِک آسِتھ۔ کُنہِ چارٹرڈ اکاؤنٹنٹ یا ٹیکس وکیلس سٟتۍ پٔرِو آرڈر۔',
            f'باب XXII تحت فوجداری کارروٲیی (prosecution) شروٗع گٔمژ آسہِ تیٚلہِ چھےٚ نہٕ مٲفی میلان (سیکشن 440(4)؛ 1961 کِس ایکٹس منٛز سیکشن 270AA(3A))۔',
            f'درخواست نامنظوٗر گژھِ تیٚلہِ چھُ تَتھ منٛز لوٚگمُت وقت اپیلہِ ہٕنٛزِ مدتہِ منٛز نہٕ گنٛزرنہٕ یِوان (سیکشن 358(4))۔',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'آرڈر',
    'Tax year of the order':
        'آرڈرٕک ٹیکس ؤری',
    'What the order says':
        'آرڈرس منٛز کیاہ لیکھمُت چھُ',
    'Misreporting is one of the cases in section 439(11), such as suppressed facts or false entries in the books.':
        'غلط معلومات (misreporting) چھےٚ سیکشن 439(11) کین معاملن منٛزٕ اَکھ، یِتھہٕ کٕنۍ حقیقت ژوٗرِ تھاوٕنۍ یا کھاتن منٛز اَپٕز اندراج۔',
    'Under-reporting':
        'کم آمدنی ہاوٕنۍ',
    'Misreporting':
        'غلط معلومات دِنۍ',
    'Unexplained income (section 195)':
        'ذریعہٕ ورٲے آمدنی (سیکشن 195)',
    'Date you received the order':
        'آرڈر میلنٕچ تٲریخ',
    'The assessment or reassessment order with its demand notice':
        'اسیسمنٹ یا ری اسیسمنٹ آرڈر، ڈیمانڈ نوٹسہِ سٟتۍ',
    'Tax and interest in the order':
        'آرڈرٕک ٹیکس تہٕ سوٗد',
    'Paid in time, or still in time':
        'وقتس پؠٹھ بوٚر، یا وُنہِ چھُ وقت',
    'Not paid in time':
        'وقتس پؠٹھ بوٚرُن نہٕ',
    'Appeal against the order':
        'آرڈرٕکہِ خلاف اپیل',
    'No appeal':
        'اپیل چھےٚ نہٕ کٔرمٕژ',
    'Appeal filed':
        'اپیل چھےٚ کٔرمٕژ',
    'Income':
        'آمدنی',
    'Did you file a return?':
        'کیا توٚہۍ ٲسِو ریٹرن بوٚرمُت؟',
    'Answer No also if you filed only after a reassessment notice.':
        'اگر ریٹرن صرف ری اسیسمنٹ نوٹسہِ پتہٕ بوٚرُو، تیٚلہِ تہِ ژٲرِو نہٕ۔',
    'Income in your return':
        'توٚہنٛدِس ریٹرنس منٛز آمدنی',
    'Total income as processed, in the intimation':
        'اطلاعس (intimation) منٛز پروسیس کٔرمٕژ کُل آمدنی',
    'Income in the order':
        'آرڈرس منٛز آمدنی',
    'Total income assessed or reassessed':
        'اسیس یا ری اسیس کٔرمٕژ کُل آمدنی',
    'Tax regime':
        'ٹیکس نظام',
    'Penalty and waiver':
        'جُرمانہٕ تہٕ مٲفی',
    'Enter the income in the order to see the penalty.':
        'جُرمانہٕ وُچھنہٕ خٲطرٕ کٔرِو آرڈرس منٛز آمدنی درج۔',
    'No under-reported income on these figures':
        'یِمن انٛدن پؠٹھ چھےٚ نہٕ کانٛہہ کم ہاونہٕ آمٕژ آمدنی',
    'The income in the order is not more than the income in your return (or the basic exemption, with no return).':
        'آرڈرس منٛز آمدنی چھےٚ نہٕ توٚہنٛدِس ریٹرنس ہٕنٛزِ آمدنی کھوتہٕ زیادٕ (ریٹرن نہٕ آسہِ تیٚلہِ بنیٲدی چھوٗٹ حدٕ کھوتہٕ)۔',
    'Information, not advice. Paying and applying, or appealing, depends on the merits of the order: a chartered accountant or tax lawyer can read it with you.':
        'یہِ چھےٚ معلومات، مشورٕ نہٕ۔ ٹیکس بٔرِتھ درخواست دِیِو یا اپیل کٔرِو، یہِ چھُ آرڈرٕکین خوٗبیین تہٕ کمیین پؠٹھ منحصر: کانٛہہ چارٹرڈ اکاؤنٹنٹ یا ٹیکس وکیل ہیٚکہِ یہِ توٚہۍ سٟتۍ پٔرِتھ۔',
    'An appeal has been filed; the waiver needs no appeal.':
        'اپیل چھےٚ گٔمژ؛ مٲفی خٲطرٕ چھُ اپیل نہٕ آسُن ضروٗری۔',
    'The tax and interest were not paid in time.':
        'ٹیکس تہٕ سوٗد آو نہٕ وقتس پؠٹھ بَرنہٕ۔',
    'Enter the date you received the order to see the last day to apply.':
        'درخواستٕچ آخری تٲریخ وُچھنہٕ خٲطرٕ کٔرِو آرڈر میلنٕچ تٲریخ درج۔',
    'Under-reported income':
        'کم ہاونہٕ آمٕژ آمدنی',
    'Tax on under-reported income':
        'کم ہاونہٕ آمٕژ آمدنی پؠٹھ ٹیکس',
    'Additional income-tax in lieu':
        'جُرمانہٕ بدلہٕ اضٲفی انکم ٹیکس',
    'Saved by the waiver route':
        'مٲفی ہٕندِس وَتہِ سٟتۍ بچت',
    'Last day to apply':
        'درخواستٕچ آخری تٲریخ',
    'The figures are an estimate; the penalty order and the demand notice decide the amounts.':
        'یِم انٛدٕ چھِ اندازٕ؛ اصل رقم چھِ جُرمانہٕچ آرڈر تہٕ ڈیمانڈ نوٹس طے کران۔',
    'Section 440, as substituted by the Finance Act, 2026: pay the tax and interest by the date in the demand notice, pay any additional income-tax in lieu of the penalty in the same period, file no appeal, and apply within one month from the end of the month you received the order.':
        'سیکشن 440، فنانس ایکٹ، 2026 سٟتۍ بدلنہٕ آمُت: ٹیکس تہٕ سوٗد ڈیمانڈ نوٹسٕچ تٲریخ تام بٔرِو، جُرمانہٕ بدلہٕ لگن وول اضٲفی انکم ٹیکس تہِ تَتھ مدتس منٛز بٔرِو، اپیل مہ کٔرِو، تہٕ آرڈر میلنہٕ وول رٮ۪تھ ختم گژھنہٕ پتہٕ اَکِس رٮ۪تس اَندر دِیِو درخواست۔',
    'It covers an assessment under section 270(10) or a reassessment under section 279. A best judgment assessment under section 271 is not named.':
        'یہِ چھُ سیکشن 270(10) کِس اسیسمنٹس یا سیکشن 279 کِس ری اسیسمنٹس پؠٹھ لاگوٗ۔ سیکشن 271 ہُنٛد بہترین فیصلہٕ (best judgment) اسیسمنٹ چھُنہٕ اَتھ منٛز گنٛزرنہٕ آمُت۔',
    'It covers an assessment under section 143(3) or a reassessment under section 147. A best judgment assessment under section 144 is not named.':
        'یہِ چھُ سیکشن 143(3) کِس اسیسمنٹس یا سیکشن 147 کِس ری اسیسمنٹس پؠٹھ لاگوٗ۔ سیکشن 144 ہُنٛد بہترین فیصلہٕ (best judgment) اسیسمنٹ چھُنہٕ اَتھ منٛز گنٛزرنہٕ آمُت۔',
    'Clause (g) is only in the 2025 Act, so for a 1961 Act year this is worked out as misreporting.':
        'شِق (g) چھےٚ صرف 2025 کِس ایکٹس منٛز، اَمیُک 1961 کِس ایکٹٕکِس ؤرِس خٲطرٕ چھُ یہِ غلط معلوماتٕک معاملہٕ مٲنِتھ کوڈمُت۔',
    'No waiver is granted once prosecution proceedings under Chapter XXII have started (section 440(4); section 270AA(3A) in the 1961 Act).':
        'باب XXII تحت فوجداری کارروٲیی شروٗع گٔمژ آسہِ تیٚلہِ چھےٚ نہٕ مٲفی میلان (سیکشن 440(4)؛ 1961 کِس ایکٹس منٛز سیکشن 270AA(3A))۔',
    'Tax on under-reported income follows section 439(12): tax on the returned income plus the under-reported income, less tax on the returned income; with no return, the basic exemption takes the place of the returned income. Worked out at the year’s slab rates with cess, for a resident individual who is not a senior citizen.':
        'کم ہاونہٕ آمٕژ آمدنی پؠٹھ ٹیکس سیکشن 439(12) مطٲبق: ریٹرنٕچ آمدنی تہٕ کم ہاونہٕ آمٕژ آمدنی رٔلِتھ ٹیکس، منفی ریٹرنٕچ آمدنی پؠٹھ ٹیکس؛ ریٹرن نہٕ آسہِ تیٚلہِ ریٹرنٕچ آمدنی ہٕنٛزِ جایہِ بنیٲدی چھوٗٹ حد۔ ؤرِ کیٛن سلیب شرحن تہٕ سیسہِ سٟتۍ، تِتھِس رٲہایشی فردس خٲطرٕ یُس سینیر شہری چھُنہٕ۔',
    'Amounts the officer accepts as explained in good faith, some estimates and some transfer pricing additions are left out (section 439(8)). This page takes the whole difference; the order decides the amount.':
        'یِمن رقمن افسر نیک نیتی سٟتۍ سمجھاونہٕ آمٕژ مانان چھُ، کیٚنہہ اندازٕ تہٕ ٹرانسفر پرائسنگ کیٛن کیٚنٛہہ اضافن چھُنہٕ اَتھ منٛز گنٛزرنہٕ یِوان (سیکشن 439(8))۔ یہِ صفحہٕ چھُ پورٕ فرق ہیوان؛ اصل رقم چھُ آرڈر طے کران۔',
}

P = [
    (r"^(\d{4}-\d{2}) \(Income-tax Act, (\d{4})\)$",
     '$1 (انکم ٹیکس ایکٹ، $2)'),
    (r"^Tax year (\d{4}-\d{2}) onwards is under the Income-tax Act, 2025; earlier years stay under the Income-tax Act, 1961\.$",
     'ٹیکس ؤری $1 پؠٹھٕ چھُ انکم ٹیکس ایکٹ، 2025 لاگوٗ؛ اَمہِ برونٛہہ کیٛن ؤرین پؠٹھ چھُ انکم ٹیکس ایکٹ، 1961 ے لاگوٗ۔'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: " + EM + A + EM2 + r" instead$",
     'جُرمانہٕ: $1$2$3۔ مٲفی ہُنٛد وَتھ: اَمہِ بجاے $4$5$6'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: no extra tax$",
     'جُرمانہٕ: $1$2$3۔ مٲفی ہُنٛد وَتھ: کانٛہہ اضٲفی ٹیکس نہٕ'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route closed$",
     'جُرمانہٕ: $1$2$3۔ مٲفی ہُنٛد وَتھ بنٛد'),
    (r"^Apply to the Assessing Officer by " + D + r" \(section (440|270AA) of the Income-tax Act, (2025|1961)\)\.$",
     '$1 تام دِیِو اسیسنگ افسرس درخواست (انکم ٹیکس ایکٹ، $3 ہُنٛد سیکشن $2)۔'),
    (r"^The last day to apply was " + D + r"\.$",
     'درخواستٕچ آخری تٲریخ ٲس $1۔'),
    (r"^Penalty, " + RATE + r" of that tax$",
     'جُرمانہٕ، تَمہِ ٹیکسُک $1'),
    (r"^Additional income-tax in lieu, " + RATE + r" of that tax$",
     'جُرمانہٕ بدلہٕ اضٲفی انکم ٹیکس، تَمہِ ٹیکسُک $1'),
    (r"^Last day to apply: " + D + r"$",
     'درخواستٕچ آخری تٲریخ: $1'),
    (r"^Section 439 of the Income-tax Act, 2025: the penalty is " + RATE + r" of the tax payable on under-reported income \(sub-section \(9\)\), or " + RATE + r" where it is misreported \(sub-sections \(10\) and \(11\)\)\.$",
     'انکم ٹیکس ایکٹ، 2025 ہُنٛد سیکشن 439: جُرمانہٕ چھُ کم ہاونہٕ آمٕژ آمدنی پؠٹھ واجِب ٹیکسُک $1 (ذیلی سیکشن (9))، تہٕ غلط معلومات آسہِ تیٚلہِ $2 (ذیلی سیکشن (10) تہٕ (11))۔'),
    (r"^Income under section 195\(1\)\(b\) is misreporting under section 439\(11\)\(g\), added by the Finance Act, 2026: the additional income-tax is " + RATE + r"\. Its tax here is at the section 195 rate with its surcharge and cess\.$",
     'سیکشن 195(1)(b) چ آمدنی چھےٚ سیکشن 439(11)(g) تحت غلط معلومات، یُس فنانس ایکٹ، 2026 جوڑ: اضٲفی انکم ٹیکس چھُ $1۔ یَتہِ چھُ اَمیُک ٹیکس سیکشن 195 کِس شرحس پؠٹھ، اَمہِ کِس سرچارج تہٕ سیسہِ سٟتۍ۔'),
    (r"^Section 270A of the Income-tax Act, 1961 has the same " + RATE + r" and " + RATE + r" rates\. This page could not check that text; confirm the rate in your penalty notice\.$",
     'انکم ٹیکس ایکٹ، 1961 کِس سیکشن 270A منٛز تہِ چھےٚ یِیے $1 تہٕ $2 شرحہٕ۔ یہِ صفحہٕ ہیٚکہِ نہٕ سُہ متن جانٛچِتھ؛ شرح مِلٲوِو پَنٕنِس جُرمانہٕ نوٹسہِ سٟتۍ۔'),
    (r"^Section 270AA, as substituted from " + D + r" by the Finance Act, 2026: the same conditions, with additional income-tax of " + RATE + r" for misreporting under section 270A\(9\)\.$",
     'سیکشن 270AA، فنانس ایکٹ، 2026 سٟتۍ $1 پؠٹھٕ بدلنہٕ آمُت: تِمے شرط، تہٕ سیکشن 270A(9) کِس غلط معلوماتس پؠٹھ $2 اضٲفی انکم ٹیکس۔'),
    (r"^The new section 270AA applies from " + D + r"\. For an order received before that, ask a tax professional which text applies\.$",
     'نوٚو سیکشن 270AA چھُ $1 پؠٹھٕ لاگوٗ۔ اَمہِ برونٛہہ میلمِتِس آرڈرس پؠٹھ کُس متن لاگوٗ گژھِ، یہِ پرٛژھِو کُنہِ ٹیکس ماہرس۔'),
]
