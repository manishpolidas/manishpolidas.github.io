"""Urdu page ur/penalty-and-waiver-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name=f'جرمانہ اور اس کی معافی',
    title=f'کم یا غلط آمدنی دکھانے پر جرمانہ اور اس کی معافی، دونوں ایکٹ میں' + ' | ' + C.SITE_NAME,
    desc=f'اسیسمنٹ آرڈر میں آمدنی بڑھ گئی؟ کم یا غلط آمدنی دکھانے پر جرمانہ کتنا ہے، معافی کا راستہ کھلا ہے یا نہیں، اس کا خرچ اور درخواست کی آخری تاریخ دیکھیں۔',
    blurb=f'کم یا غلط آمدنی دکھانے پر جرمانہ، اور اپیل کے بجائے ٹیکس بھر کر اس کی معافی، دونوں ایکٹ میں۔',
    h1=f'جرمانہ اور اس کی معافی',
    lede=f'اسیسمنٹ آرڈر نے آپ کی آمدنی بڑھا دی ہے اور جرمانے کا نوٹس آ سکتا ہے۔ اپنے ریٹرن اور آرڈر کے اعداد درج کریں: کم یا غلط آمدنی کا جرمانہ، معافی کا راستہ کھلا ہے یا نہیں، اس میں کتنا لگے گا اور درخواست کی آخری تاریخ۔',
    small=f'ایسے مقیم فرد کے لیے جو سینئر شہری نہیں، سلیب شرحوں والی آمدنی پر (دفعہ 195 کی آمدنی اپنی شرح پر)۔ جرمانہ پورے فرق پر نکالا گیا ہے؛ کتنی آمدنی کم دکھائی گئی، یہ آرڈر طے کرتا ہے۔ سود شامل نہیں کیا گیا۔' + ' ' + SHORT,
    secs=[
        (f'یہ کیسے نکالا جاتا ہے', [
            f'اسیسمنٹ میں ریٹرن سے زیادہ آمدنی ملے تو فرق ہی کم دکھائی گئی آمدنی ہے۔ جرمانہ اس پر بنے ٹیکس کا {p50} ہے، اور غلط معلومات (misreporting) ہو تو {p200}: حقائق چھپانا، سرمایہ کاری یا وصولی درج نہ کرنا، جھوٹے اندراج، بغیر ثبوت کا خرچ، اور ٹیکس سال 2026-27 سے ریٹرن میں نہ ہونے والی دفعہ 195 کی آمدنی (انکم ٹیکس ایکٹ، 2025 کی دفعہ 439؛ پہلے 1961 کے ایکٹ کی دفعہ 270A)۔',
            f'جرمانے کے بجائے آپ اسیسنگ افسر کو درخواست دے سکتے ہیں، اگر آرڈر کا ٹیکس اور سود ڈیمانڈ نوٹس کی تاریخ تک بھر دیں اور اپیل نہ کریں۔ غلط معلومات کے معاملے میں جرمانے کے بدلے کم دکھائی گئی آمدنی کے ٹیکس کا {p100} اضافی انکم ٹیکس بھی بھرنا ہوتا ہے (دفعہ 195 کی آمدنی پر {p120})۔ فنانس ایکٹ، 2026 نے یہ راستہ غلط معلومات کے معاملوں کے لیے بھی کھولا: 2025 کے ایکٹ کی دفعہ 440، اور 1961 کے ایکٹ کی دفعہ 270AA۔',
            f'جس مہینے آرڈر ملا وہ مہینہ ختم ہونے کے بعد ایک مہینے کے اندر درخواست دینی ہوتی ہے۔ درخواست ملنے والا مہینہ ختم ہونے کے بعد تین مہینے میں افسر فیصلہ کرتا ہے۔',
        ]),
        (f'فیصلہ کرنے سے پہلے', [
            f'معافی کا راستہ لینے کا مطلب ہے اپیل چھوڑنا۔ اگر آمدنی حقائق یا قانون کے لحاظ سے غلط جوڑی گئی ہے تو بچائے گئے جرمانے سے زیادہ اپیل کام کی ہو سکتی ہے۔ کسی چارٹرڈ اکاؤنٹنٹ یا ٹیکس وکیل کے ساتھ آرڈر پڑھیں۔',
            f'باب XXII کے تحت فوجداری کارروائی (prosecution) شروع ہو چکی ہو تو معافی نہیں ملتی (دفعہ 440(4)؛ 1961 کے ایکٹ میں دفعہ 270AA(3A))۔',
            f'درخواست مسترد ہو جائے تو اس میں لگا وقت اپیل کی مدت میں نہیں گنا جاتا (دفعہ 358(4))۔',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'آرڈر',
    'Tax year of the order':
        'آرڈر کا ٹیکس سال',
    'What the order says':
        'آرڈر میں کیا لکھا ہے',
    'Misreporting is one of the cases in section 439(11), such as suppressed facts or false entries in the books.':
        'غلط معلومات (misreporting) دفعہ 439(11) کے معاملوں میں سے ایک ہے، جیسے حقائق چھپانا یا کھاتوں میں جھوٹے اندراج۔',
    'Under-reporting':
        'کم آمدنی دکھانا',
    'Misreporting':
        'غلط معلومات دینا',
    'Unexplained income (section 195)':
        'بغیر ذریعہ کی آمدنی (دفعہ 195)',
    'Date you received the order':
        'آرڈر ملنے کی تاریخ',
    'The assessment or reassessment order with its demand notice':
        'اسیسمنٹ یا ری اسیسمنٹ آرڈر، ڈیمانڈ نوٹس کے ساتھ',
    'Tax and interest in the order':
        'آرڈر کا ٹیکس اور سود',
    'Paid in time, or still in time':
        'وقت پر بھرا، یا ابھی وقت ہے',
    'Not paid in time':
        'وقت پر نہیں بھرا',
    'Appeal against the order':
        'آرڈر کے خلاف اپیل',
    'No appeal':
        'اپیل نہیں کی',
    'Appeal filed':
        'اپیل کر دی ہے',
    'Income':
        'آمدنی',
    'Did you file a return?':
        'کیا آپ نے ریٹرن بھرا تھا؟',
    'Answer No also if you filed only after a reassessment notice.':
        'اگر ریٹرن صرف ری اسیسمنٹ نوٹس کے بعد بھرا تو بھی نہیں چنیں۔',
    'Income in your return':
        'آپ کے ریٹرن میں آمدنی',
    'Total income as processed, in the intimation':
        'اطلاع (intimation) میں پروسیس شدہ کل آمدنی',
    'Income in the order':
        'آرڈر میں آمدنی',
    'Total income assessed or reassessed':
        'اسیس یا ری اسیس کی گئی کل آمدنی',
    'Tax regime':
        'ٹیکس نظام',
    'Penalty and waiver':
        'جرمانہ اور معافی',
    'Enter the income in the order to see the penalty.':
        'جرمانہ دیکھنے کے لیے آرڈر میں آمدنی درج کریں۔',
    'No under-reported income on these figures':
        'ان اعداد پر کوئی کم دکھائی گئی آمدنی نہیں',
    'The income in the order is not more than the income in your return (or the basic exemption, with no return).':
        'آرڈر میں آمدنی آپ کے ریٹرن کی آمدنی سے زیادہ نہیں (ریٹرن نہ ہو تو بنیادی چھوٹ کی حد سے)۔',
    'Information, not advice. Paying and applying, or appealing, depends on the merits of the order: a chartered accountant or tax lawyer can read it with you.':
        'یہ معلومات ہے، مشورہ نہیں۔ ٹیکس بھر کر درخواست دیں یا اپیل کریں، یہ آرڈر کی خوبیوں اور خامیوں پر منحصر ہے: کوئی چارٹرڈ اکاؤنٹنٹ یا ٹیکس وکیل اسے آپ کے ساتھ پڑھ سکتا ہے۔',
    'An appeal has been filed; the waiver needs no appeal.':
        'اپیل ہو چکی ہے؛ معافی کے لیے اپیل نہ ہونا ضروری ہے۔',
    'The tax and interest were not paid in time.':
        'ٹیکس اور سود وقت پر نہیں بھرے گئے۔',
    'Enter the date you received the order to see the last day to apply.':
        'درخواست کی آخری تاریخ دیکھنے کے لیے آرڈر ملنے کی تاریخ درج کریں۔',
    'Under-reported income':
        'کم دکھائی گئی آمدنی',
    'Tax on under-reported income':
        'کم دکھائی گئی آمدنی پر ٹیکس',
    'Additional income-tax in lieu':
        'جرمانے کے بدلے اضافی انکم ٹیکس',
    'Saved by the waiver route':
        'معافی کے راستے سے بچت',
    'Last day to apply':
        'درخواست کی آخری تاریخ',
    'The figures are an estimate; the penalty order and the demand notice decide the amounts.':
        'یہ اعداد اندازہ ہیں؛ اصل رقم جرمانے کا آرڈر اور ڈیمانڈ نوٹس طے کرتے ہیں۔',
    'Section 440, as substituted by the Finance Act, 2026: pay the tax and interest by the date in the demand notice, pay any additional income-tax in lieu of the penalty in the same period, file no appeal, and apply within one month from the end of the month you received the order.':
        'دفعہ 440، فنانس ایکٹ، 2026 سے بدلی ہوئی: ٹیکس اور سود ڈیمانڈ نوٹس کی تاریخ تک بھریں، جرمانے کے بدلے لگنے والا اضافی انکم ٹیکس بھی اسی مدت میں بھریں، اپیل نہ کریں، اور آرڈر ملنے والا مہینہ ختم ہونے کے بعد ایک مہینے کے اندر درخواست دیں۔',
    'It covers an assessment under section 270(10) or a reassessment under section 279. A best judgment assessment under section 271 is not named.':
        'یہ دفعہ 270(10) کے اسیسمنٹ یا دفعہ 279 کے ری اسیسمنٹ پر لاگو ہے۔ دفعہ 271 کا بہترین فیصلہ (best judgment) اسیسمنٹ اس میں نہیں گنایا گیا۔',
    'It covers an assessment under section 143(3) or a reassessment under section 147. A best judgment assessment under section 144 is not named.':
        'یہ دفعہ 143(3) کے اسیسمنٹ یا دفعہ 147 کے ری اسیسمنٹ پر لاگو ہے۔ دفعہ 144 کا بہترین فیصلہ (best judgment) اسیسمنٹ اس میں نہیں گنایا گیا۔',
    'Clause (g) is only in the 2025 Act, so for a 1961 Act year this is worked out as misreporting.':
        'شق (g) صرف 2025 کے ایکٹ میں ہے، اس لیے 1961 کے ایکٹ والے سال کے لیے اسے غلط معلومات کا معاملہ مان کر نکالا گیا ہے۔',
    'No waiver is granted once prosecution proceedings under Chapter XXII have started (section 440(4); section 270AA(3A) in the 1961 Act).':
        'باب XXII کے تحت فوجداری کارروائی شروع ہو چکی ہو تو معافی نہیں ملتی (دفعہ 440(4)؛ 1961 کے ایکٹ میں دفعہ 270AA(3A))۔',
    'Tax on under-reported income follows section 439(12): tax on the returned income plus the under-reported income, less tax on the returned income; with no return, the basic exemption takes the place of the returned income. Worked out at the year’s slab rates with cess, for a resident individual who is not a senior citizen.':
        'کم دکھائی گئی آمدنی پر ٹیکس دفعہ 439(12) کے مطابق: ریٹرن کی آمدنی اور کم دکھائی گئی آمدنی ملا کر ٹیکس، منفی ریٹرن کی آمدنی پر ٹیکس؛ ریٹرن نہ ہو تو ریٹرن کی آمدنی کی جگہ بنیادی چھوٹ کی حد۔ سال کی سلیب شرحوں اور سیس کے ساتھ، ایسے مقیم فرد کے لیے جو سینئر شہری نہیں۔',
    'Amounts the officer accepts as explained in good faith, some estimates and some transfer pricing additions are left out (section 439(8)). This page takes the whole difference; the order decides the amount.':
        'جن رقموں کو افسر نیک نیتی سے سمجھائی گئی مانتا ہے، کچھ اندازے اور ٹرانسفر پرائسنگ کے کچھ اضافے اس میں نہیں گنے جاتے (دفعہ 439(8))۔ یہ صفحہ پورا فرق لیتا ہے؛ اصل رقم آرڈر طے کرتا ہے۔',
}

P = [
    (r"^(\d{4}-\d{2}) \(Income-tax Act, (\d{4})\)$",
     '$1 (انکم ٹیکس ایکٹ، $2)'),
    (r"^Tax year (\d{4}-\d{2}) onwards is under the Income-tax Act, 2025; earlier years stay under the Income-tax Act, 1961\.$",
     'ٹیکس سال $1 سے انکم ٹیکس ایکٹ، 2025 لاگو ہے؛ اس سے پہلے کے سال انکم ٹیکس ایکٹ، 1961 کے تحت ہی رہتے ہیں۔'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: " + EM + A + EM2 + r" instead$",
     'جرمانہ: $1$2$3۔ معافی کا راستہ: اس کے بجائے $4$5$6'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: no extra tax$",
     'جرمانہ: $1$2$3۔ معافی کا راستہ: کوئی اضافی ٹیکس نہیں'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route closed$",
     'جرمانہ: $1$2$3۔ معافی کا راستہ بند'),
    (r"^Apply to the Assessing Officer by " + D + r" \(section (440|270AA) of the Income-tax Act, (2025|1961)\)\.$",
     '$1 تک اسیسنگ افسر کو درخواست دیں (انکم ٹیکس ایکٹ، $3 کی دفعہ $2)۔'),
    (r"^The last day to apply was " + D + r"\.$",
     'درخواست کی آخری تاریخ $1 تھی۔'),
    (r"^Penalty, " + RATE + r" of that tax$",
     'جرمانہ، اس ٹیکس کا $1'),
    (r"^Additional income-tax in lieu, " + RATE + r" of that tax$",
     'جرمانے کے بدلے اضافی انکم ٹیکس، اس ٹیکس کا $1'),
    (r"^Last day to apply: " + D + r"$",
     'درخواست کی آخری تاریخ: $1'),
    (r"^Section 439 of the Income-tax Act, 2025: the penalty is " + RATE + r" of the tax payable on under-reported income \(sub-section \(9\)\), or " + RATE + r" where it is misreported \(sub-sections \(10\) and \(11\)\)\.$",
     'انکم ٹیکس ایکٹ، 2025 کی دفعہ 439: جرمانہ کم دکھائی گئی آمدنی پر واجب ٹیکس کا $1 ہے (ذیلی دفعہ (9))، اور غلط معلومات ہو تو $2 (ذیلی دفعہ (10) اور (11))۔'),
    (r"^Income under section 195\(1\)\(b\) is misreporting under section 439\(11\)\(g\), added by the Finance Act, 2026: the additional income-tax is " + RATE + r"\. Its tax here is at the section 195 rate with its surcharge and cess\.$",
     'دفعہ 195(1)(b) کی آمدنی دفعہ 439(11)(g) کے تحت غلط معلومات ہے، جسے فنانس ایکٹ، 2026 نے جوڑا: اضافی انکم ٹیکس $1 ہے۔ یہاں اس کا ٹیکس دفعہ 195 کی شرح پر، اس کے سرچارج اور سیس کے ساتھ ہے۔'),
    (r"^Section 270A of the Income-tax Act, 1961 has the same " + RATE + r" and " + RATE + r" rates\. This page could not check that text; confirm the rate in your penalty notice\.$",
     'انکم ٹیکس ایکٹ، 1961 کی دفعہ 270A میں بھی یہی $1 اور $2 کی شرحیں ہیں۔ یہ صفحہ وہ متن جانچ نہیں سکا؛ شرح اپنے جرمانے کے نوٹس سے ملا لیں۔'),
    (r"^Section 270AA, as substituted from " + D + r" by the Finance Act, 2026: the same conditions, with additional income-tax of " + RATE + r" for misreporting under section 270A\(9\)\.$",
     'دفعہ 270AA، فنانس ایکٹ، 2026 سے $1 سے بدلی ہوئی: وہی شرطیں، اور دفعہ 270A(9) کی غلط معلومات پر $2 اضافی انکم ٹیکس۔'),
    (r"^The new section 270AA applies from " + D + r"\. For an order received before that, ask a tax professional which text applies\.$",
     'نئی دفعہ 270AA $1 سے لاگو ہے۔ اس سے پہلے ملے آرڈر پر کون سا متن لاگو ہوگا، یہ کسی ٹیکس ماہر سے پوچھیں۔'),
]
