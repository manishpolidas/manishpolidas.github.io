"""ur page ur/tax-time-limits-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/tax_time_limits.py (the form) and static/t/tax-time-limits.js (the result).
Drafted from the Hindi module (tools/i18n/hi/calc/tax_time_limits_checker.py); the words of the appeal page are reused."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2

PAGE = dict(
    name='ٹیکس نوٹس کی مدت کی جانچ',
    title='کیا انکم ٹیکس نوٹس وقت پر آیا؟ 2025 کے ایکٹ کی مدتیں' + " | " + C.SITE_NAME,
    desc='دیکھیں کہ اطلاع، جانچ (scrutiny) کا نوٹس، دوبارہ تعین کا نوٹس یا درستگی وقت پر آئی یا نہیں: انکم ٹیکس ایکٹ، 2025 کی دفعہ 270، 282 اور 287۔',
    blurb='کیا نوٹس وقت پر ہے؟ اطلاع، جانچ کے نوٹس، دوبارہ تعین کے نوٹس اور درستگی کی آخری تاریخ۔',
    h1='ٹیکس نوٹس کی مدت کی جانچ',
    lede='اطلاع (intimation)، جانچ (scrutiny) کا نوٹس، چھوٹی ہوئی آمدنی (escaped income) کا نوٹس یا درستگی کا حکم ملا ہے؟ ٹیکس سال، ریٹرن بھرنے کی تاریخ اور نوٹس کی تاریخ ڈالیں۔ ہر قدم کے لیے ایکٹ کی دی ہوئی آخری تاریخ نظر آئے گی، اور یہ کہ آپ کا نوٹس اس کے اندر آیا یا نہیں۔',
    small='ٹیکس سال 2026-27 سے آگے کے لیے انکم ٹیکس ایکٹ، 2025 کی مدتیں نکالتا ہے۔ کسی سال کے آخر سے چار سال 31 مارچ کو، اور چار سال تین مہینے 30 جون کو ختم مانے گئے ہیں۔ یہ ایکٹ کی ہماری سمجھ ہے، آپ کے معاملے کا فیصلہ نہیں۔ ' + SHORT,
    secs=[
        ('مدتیں', [
            'پروسیسنگ کے بعد اطلاع: جس مالی سال میں ریٹرن بھرا، اس کے آخر سے نو مہینے (دفعہ 270(4)؛ پرانی 143(1))۔ جانچ (scrutiny) کا نوٹس: اسی مالی سال کے آخر سے تین مہینے (دفعہ 270(9)؛ پرانی 143(2))۔',
            'وجہ بتاؤ نوٹس: ٹیکس سال کے آخر سے چار سال؛ چھوٹی ہوئی آمدنی ₹50 لاکھ یا زیادہ ہو تو چھ سال (دفعہ 282(2)؛ پرانی 148A)۔ چھوٹی ہوئی آمدنی کا نوٹس: چار سال تین مہینے، یا ₹50 لاکھ یا زیادہ پر چھ سال تین مہینے (دفعہ 282(1)؛ پرانی 148)۔ ٹیکس سال کے آخر سے ایک سال کے اندر ان میں سے کوئی نوٹس نہیں (دفعہ 282(3))۔',
            'درستگی (rectification): جس مالی سال میں حکم یا اطلاع جاری ہوئی، اس کے آخر سے چار سال (دفعہ 287(8)؛ پرانی 154)۔',
        ]),
        ('بھروسا کرنے سے پہلے', [
            'یہ صفحہ ٹیکس سال 2026-27 سے آگے کے لیے ہے۔ پہلے کے سالوں کے لیے انکم ٹیکس ایکٹ، 1961 اور 2025 کے ایکٹ کے تبدیلی کے قواعد (دفعہ 536) طے کرتے ہیں: چارٹرڈ اکاؤنٹنٹ سے جانچ کرائیں۔',
            'اپیل یا عدالت کے حکم، یا منظوری پینل (Approving Panel) کی ہدایات پر عمل کے لیے نوٹس کبھی بھی آ سکتا ہے (دفعہ 283، فنانس ایکٹ، 2026 نے بدلی)۔',
            'آخری دن کیسے گنا جائے، نوٹس کی کون سی تاریخ مانی جائے، اور دیر سے آیا نوٹس باطل ہے یا نہیں، یہ عدالتیں طے کرتی ہیں۔ تاریخ قریب ہو تو چارٹرڈ اکاؤنٹنٹ سے ملیں، اور جواب پھر بھی وقت پر دیں۔',
        ]),
    ],
)

W = {}

E = {
    'The tax year and your return':
        'ٹیکس سال اور آپ کا ریٹرن',
    'Before 2026-27':
        '2026-27 سے پہلے',
    'The year the income was earned':
        'وہ سال جس میں آمدنی ہوئی',
    'Date you filed the return':
        'ریٹرن بھرنے کی تاریخ',
    'Blank if you have not filed':
        'نہیں بھرا تو خالی چھوڑیں',
    'The notice or order':
        'نوٹس یا حکم',
    'What did you get?':
        'آپ کو کیا ملا؟',
    'Nothing yet: show the dates':
        'ابھی کچھ نہیں: تاریخیں دکھائیں',
    'Intimation after processing (section 270(1))':
        'پروسیسنگ کے بعد اطلاع (دفعہ 270(1))',
    'Scrutiny notice (section 270(8))':
        'جانچ (scrutiny) کا نوٹس (دفعہ 270(8))',
    'Notice to show cause (section 281)':
        'وجہ بتاؤ نوٹس (دفعہ 281)',
    'Notice about escaped income (section 280)':
        'چھوٹی ہوئی آمدنی کا نوٹس (دفعہ 280)',
    'Rectification order (section 287)':
        'درستگی (rectification) کا حکم (دفعہ 287)',
    'Date on the notice or order':
        'نوٹس یا حکم کی تاریخ',
    'For a scrutiny notice, the date it was served on you':
        'جانچ کے نوٹس کے لیے، وہ تاریخ جب یہ آپ کو ملا',
    'Escaped income named in the notice':
        'نوٹس میں بتائی گئی چھوٹی ہوئی آمدنی',
    'Blank if the notice does not say':
        'نوٹس میں نہ لکھی ہو تو خالی چھوڑیں',
    'Rectification':
        'درستگی (rectification)',
    'Date of the order or intimation being corrected':
        'جس حکم یا اطلاع کی درستگی ہو رہی ہے، اس کی تاریخ',
    'Only for a rectification order':
        'صرف درستگی کے حکم کے لیے',
    'Time limits':
        'مدتیں',
    'Pick the tax year to see the time limits.':
        'مدتیں دیکھنے کے لیے ٹیکس سال چنیں۔',
    'This page works out the limits of the Income-tax Act, 2025 for tax year 2026-27 onward. For an earlier year, the old Act’s limits and the 2025 Act’s transition rules (section 536) decide: verify them with a chartered accountant.':
        'یہ صفحہ ٹیکس سال 2026-27 سے آگے کے لیے انکم ٹیکس ایکٹ، 2025 کی مدتیں نکالتا ہے۔ پہلے کے سال کے لیے پرانے ایکٹ کی مدتیں اور 2025 کے ایکٹ کے تبدیلی کے قواعد (دفعہ 536) طے کرتے ہیں: چارٹرڈ اکاؤنٹنٹ سے جانچ کرائیں۔',
    'Pick the tax year.':
        'ٹیکس سال چنیں۔',
    'Check the dates.':
        'تاریخیں جانچیں۔',
    'Amounts can’t be below zero.':
        'رقمیں صفر سے کم نہیں ہو سکتیں۔',
    'Check the filing date: a return is filed after its tax year ends.':
        'ریٹرن بھرنے کی تاریخ جانچیں: ریٹرن ٹیکس سال ختم ہونے کے بعد بھرا جاتا ہے۔',
    'Enter the date on the notice or order.':
        'نوٹس یا حکم کی تاریخ ڈالیں۔',
    'Enter the date you filed the return: the limits for an intimation and a scrutiny notice run from it.':
        'ریٹرن بھرنے کی تاریخ ڈالیں: اطلاع اور جانچ کے نوٹس کی مدت وہیں سے گنی جاتی ہے۔',
    'Enter the date of the order or intimation being corrected.':
        'جس حکم یا اطلاع کی درستگی ہو رہی ہے، اس کی تاریخ ڈالیں۔',
    'Check the dates: a notice comes after the return, and a rectification after the order it corrects.':
        'تاریخیں جانچیں: نوٹس ریٹرن کے بعد آتا ہے، اور درستگی اس حکم کے بعد جسے وہ درست کرتی ہے۔',
    'Section 270(4): no intimation after nine months from the end of the financial year in which the return was filed.':
        'دفعہ 270(4): جس مالی سال میں ریٹرن بھرا گیا، اس کے آخر سے نو مہینے کے بعد کوئی اطلاع نہیں۔',
    'Section 270(9): no scrutiny notice after three months from the end of the financial year in which the return was filed.':
        'دفعہ 270(9): جس مالی سال میں ریٹرن بھرا گیا، اس کے آخر سے تین مہینے کے بعد جانچ کا کوئی نوٹس نہیں۔',
    'Section 287(8): no rectification after four years from the end of the financial year in which the order or intimation being corrected was passed.':
        'دفعہ 287(8): درست کیے جا رہے حکم یا اطلاع کے مالی سال کے آخر سے چار سال کے بعد کوئی درستگی نہیں۔',
    'The last date for each step, as the Income-tax Act, 2025 sets it.':
        'ہر قدم کی آخری تاریخ، جیسی انکم ٹیکس ایکٹ، 2025 طے کرتا ہے۔',
    'Days to spare':
        'باقی دن',
    'Days after the last date':
        'آخری تاریخ کے بعد کے دن',
    'Earliest due date the notice may set for your return (section 280(1)(c))':
        'نوٹس آپ کے ریٹرن کے لیے سب سے پہلی جو تاریخ دے سکتا ہے (دفعہ 280(1)(c))',
    'Latest due date the notice may set for your return (section 280(1)(c))':
        'نوٹس آپ کے ریٹرن کے لیے سب سے آخری جو تاریخ دے سکتا ہے (دفعہ 280(1)(c))',
    'Needs the filing date':
        'ریٹرن بھرنے کی تاریخ چاہیے',
    'Intimation after processing, last date (section 270(4))':
        'پروسیسنگ کے بعد اطلاع، آخری تاریخ (دفعہ 270(4))',
    'Scrutiny notice, last date (section 270(9))':
        'جانچ کا نوٹس، آخری تاریخ (دفعہ 270(9))',
    'Notice to show cause or for escaped income, not before (section 282(3))':
        'وجہ بتاؤ یا چھوٹی ہوئی آمدنی کا نوٹس، اس سے پہلے نہیں (دفعہ 282(3))',
    'Notice to show cause, last date (section 282(2)(a))':
        'وجہ بتاؤ نوٹس، آخری تاریخ (دفعہ 282(2)(a))',
    'Notice to show cause, large escaped income (section 282(2)(b))':
        'وجہ بتاؤ نوٹس، بڑی چھوٹی ہوئی آمدنی (دفعہ 282(2)(b))',
    'Notice for escaped income, last date (section 282(1)(a))':
        'چھوٹی ہوئی آمدنی کا نوٹس، آخری تاریخ (دفعہ 282(1)(a))',
    'Notice for escaped income, large escaped income (section 282(1)(b))':
        'چھوٹی ہوئی آمدنی کا نوٹس، بڑی چھوٹی ہوئی آمدنی (دفعہ 282(1)(b))',
    'Rectification, last date (section 287(8))':
        'درستگی، آخری تاریخ (دفعہ 287(8))',
    'Without the filing date, the limits for an intimation and a scrutiny notice can’t be worked out.':
        'ریٹرن بھرنے کی تاریخ کے بغیر اطلاع اور جانچ کے نوٹس کی مدت نہیں نکالی جا سکتی۔',
    'A notice to give effect to an order in an appeal or of a court, or to directions of the Approving Panel, can come later (section 283, as replaced by the Finance Act, 2026).':
        'اپیل یا عدالت کے حکم، یا منظوری پینل (Approving Panel) کی ہدایات پر عمل کے لیے نوٹس بعد میں بھی آ سکتا ہے (دفعہ 283، فنانس ایکٹ، 2026 نے بدلی)۔',
    'If a notice or order came outside the time limit, say so in your reply, and take it to a chartered accountant: this page is a reading of the Act, not a ruling on your case.':
        'اگر نوٹس یا حکم مدت سے باہر آیا ہے تو جواب میں یہ لکھیں، اور چارٹرڈ اکاؤنٹنٹ کو دکھائیں: یہ صفحہ ایکٹ کی سمجھ ہے، آپ کے معاملے کا فیصلہ نہیں۔',
    'Counted as we read the Act: four years from the end of the tax year end on 31 March, four years and three months on 30 June. For a scrutiny notice the Act counts the day it was served on you; for the others, the day it was issued or passed.':
        'ایکٹ کی ہماری سمجھ سے گنا گیا: ٹیکس سال کے آخر سے چار سال 31 مارچ کو، اور چار سال تین مہینے 30 جون کو ختم ہوتے ہیں۔ جانچ کے نوٹس میں ایکٹ وہ دن گنتا ہے جب نوٹس آپ کو ملا؛ باقی میں وہ دن جب وہ جاری ہوا۔',
    'Value':
        'قدر',
    'Notice explainer':
        'نوٹس سمجھیں',
    'Appeal deadline and fee calculator':
        'اپیل کی آخری تاریخ اور فیس',
    'Intimation checker':
        'اطلاع (intimation) جانچ',
}

P = [
    ('^Time limits for tax year ' + EM + '(\\d{4}-\\d{2})' + EM2 + '$',
     'ٹیکس سال $1$2$3 کی مدتیں'),
    ('^Within the time limit, which runs to ' + EM + D + EM2 + '$',
     'مدت کے اندر، جو $1$2$3 تک ہے'),
    ('^After the time limit, which ended on ' + EM + D + EM2 + '$',
     'مدت کے بعد، جو $1$2$3 کو ختم ہوئی'),
    ('^In time only if the escaped income is ' + EM + A + EM2 + ' or more$',
     'وقت پر، صرف اگر چھوٹی ہوئی آمدنی $1$2$3 یا زیادہ ہو'),
    ('^Earlier than the Act allows: not before ' + EM + D + EM2 + '$',
     'ایکٹ کی اجازت سے پہلے: $1$2$3 سے پہلے نہیں'),
    ('^Section 282\\(2\\): four years from the end of the tax year, or six years where the escaped income is ' + A + ' or more\\.$',
     'دفعہ 282(2): ٹیکس سال کے آخر سے چار سال، یا چھ سال جہاں چھوٹی ہوئی آمدنی $1 یا زیادہ ہو۔'),
    ('^Section 282\\(1\\): four years and three months from the end of the tax year, or six years and three months where the escaped income is ' + A + ' or more\\.$',
     'دفعہ 282(1): ٹیکس سال کے آخر سے چار سال تین مہینے، یا چھ سال تین مہینے جہاں چھوٹی ہوئی آمدنی $1 یا زیادہ ہو۔'),
    ('^A large escaped income means ' + A + ' or more \\(section 282\\(1\\)\\(b\\) and \\(2\\)\\(b\\)\\)\\. For a notice under section 280 the officer must also hold books, documents or evidence that show it\\.$',
     'بڑی چھوٹی ہوئی آمدنی یعنی $1 یا زیادہ (دفعہ 282(1)(b) اور (2)(b))۔ دفعہ 280 کے نوٹس کے لیے افسر کے پاس اسے دکھانے والے کھاتے، دستاویزات یا ثبوت بھی ہونے چاہییں۔'),
    ('^(\\d+) days?$',
     '$1 دن'),
    ('^(Tax year|Date on the notice or order|Days to spare|Days after the last date|Earliest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Latest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Intimation after processing, last date \\(section 270\\(4\\)\\)|Scrutiny notice, last date \\(section 270\\(9\\)\\)|Notice to show cause or for escaped income, not before \\(section 282\\(3\\)\\)|Notice to show cause, last date \\(section 282\\(2\\)\\(a\\)\\)|Notice to show cause, large escaped income \\(section 282\\(2\\)\\(b\\)\\)|Notice for escaped income, last date \\(section 282\\(1\\)\\(a\\)\\)|Notice for escaped income, large escaped income \\(section 282\\(1\\)\\(b\\)\\)|Rectification, last date \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
