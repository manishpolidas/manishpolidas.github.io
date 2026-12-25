"""Urdu page ur/reinvestment-deadline-tracker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/reinvest_deadline.py (the form and the page), static/t/reinvest-deadline.js (the results).
Generated for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import D, EM, EM2

PAGE = dict(
    name='دوبارہ سرمایہ کاری کی آخری تاریخیں',
    title='دوبارہ سرمایہ کاری کی آخری تاریخیں: دفعہ 82، 85، 86، اردو میں' + " | " + C.SITE_NAME,
    desc='مکان، زمین یا شیئر بیچنے کے بعد نیا مکان خریدنے یا بنوانے، دفعہ 85 کے بانڈ لینے اور کیپٹل گینز اکاؤنٹ میں جمع کرنے کی آخری تاریخیں، کیلنڈر فائل کے ساتھ۔',
    blurb='فروخت کے بعد مکان خریدنے یا بنوانے، بانڈ لینے اور کیپٹل گینز اکاؤنٹ کی آخری تاریخیں۔',
    h1='طویل مدتی منافع کی دوبارہ سرمایہ کاری کی آخری تاریخیں',
    lede='فروخت کی تاریخ اور اب تک کیا کیا، یہ درج کریں۔ آپ کو ہر آخری تاریخ، کون سی پوری ہوئی، نیا مکان یا بانڈ کب تک رکھنے ہیں، جمع استعمال نہ ہوئی تو کتنا ٹیکس، اور ایک کیلنڈر فائل دکھے گی۔',
    small='طویل مدتی منافع والے فرد یا HUF کے لیے۔ تاریخیں آپ کی درج کی ہوئی فروخت کی تاریخ سے گنی جاتی ہیں۔ یہ صرف تاریخیں دیکھتا ہے: چھوٹ کی رقم کیپٹل گینز چھوٹ کیلکولیٹر (انگریزی صفحہ) پر نکلتی ہے۔ ' + SHORT,
    empty='اپنی آخری تاریخیں دیکھنے کے لیے فروخت کی تاریخ درج کریں۔',
    secs=[
        ('آخری تاریخیں', [
            '<b>مکان خریدیں:</b> فروخت سے ایک سال پہلے سے دو سال بعد تک۔ <b>مکان بنوائیں:</b> فروخت کے تین سال کے اندر (دفعہ 82، پرانی 54؛ دفعہ 86، پرانی 54F)۔',
            '<b>دفعہ 85 (پرانی 54EC) کے بانڈ:</b> زمین یا عمارت کی فروخت کے چھ مہینے کے اندر۔ کیپٹل گینز اکاؤنٹ میں جمع سے یہ مدت نہیں بڑھتی۔',
            '<b>کیپٹل گینز اکاؤنٹ اسکیم:</b> ریٹرن داخل کرنے تک جو رقم مکان پر خرچ نہ ہوئی ہو، وہ ریٹرن داخل کرنے سے پہلے اور اس کی آخری تاریخ تک اس میں جمع کریں، اور جمع کا ثبوت ریٹرن کے ساتھ دیں (دفعہ 82(2)، 86(2))۔',
            '<b>رکھیں:</b> نیا مکان تین سال، بانڈ پانچ سال۔ بانڈ پر قرض لینا بھی فروخت مانا جاتا ہے (دفعہ 85(4))۔',
        ]),
        ('بھروسہ کرنے سے پہلے', [
            'فروخت کے ایک سال بعد کا مطلب اگلے سال کی وہی تاریخ؛ جہاں وہ تاریخ نہیں ہوتی وہاں مہینے کا آخری دن دکھایا جاتا ہے۔ آخری تاریخ سے کافی پہلے کام کر لیں۔',
            'استعمال نہ ہوئی جمع رقم پر اس ٹیکس سال میں ٹیکس لگتا ہے جس میں فروخت کے تین سال پورے ہوتے ہیں: مکان بیچا ہو تو بچی رقم پر، دوسرے اثاثوں میں منافع کے اتنے حصے پر جتنا وہ رقم ظاہر کرتی ہے (دفعہ 82(4)، 86(4))۔ اندازہ اس سال کے نئے نظام کی شرحوں پر ہے۔',
            'دفعہ 86: فروخت کے دن نئے مکان کے علاوہ ایک سے زیادہ مکان نہیں ہونا چاہیے؛ دو سال کے اندر دوسرا مکان خریدنے یا تین سال کے اندر بنوانے پر منافع پر پھر ٹیکس لگتا ہے۔',
            'آپ کی تاریخیں اسی براؤزر میں رہتی ہیں؛ کیلنڈر فائل اسی ڈیوائس پر بنتی ہے۔',
        ]),
    ])

W = {}

E = {
    'The sale':
        'فروخت',
    'What you sold':
        'آپ نے کیا بیچا',
    'A residential house':
        'رہائشی مکان',
    'Land or a building, not a house':
        'زمین یا عمارت، جو مکان نہیں',
    'Shares, gold or another long-term asset':
        'شیئر، سونا یا کوئی اور طویل مدتی اثاثہ',
    'Date of the sale':
        'فروخت کی تاریخ',
    'The day the sale was registered':
        'جس دن فروخت کی رجسٹری ہوئی',
    'Long-term capital gain':
        'طویل مدتی سرمایہ جاتی منافع',
    'Optional. For the tax on an unused deposit':
        'اختیاری۔ استعمال نہ ہوئی جمع رقم پر ٹیکس کے لیے',
    'Net sale price':
        'خالص قیمت فروخت',
    'The price less selling costs. Not needed for a house':
        'قیمت میں سے فروخت کے اخراجات گھٹا کر۔ مکان کے لیے ضروری نہیں',
    'What you have done':
        'آپ نے اب تک کیا کیا',
    'New house bought on':
        'نیا مکان خریدا',
    'Leave dates blank if not done yet':
        'جو ابھی نہیں کیا، اس کی تاریخ خالی چھوڑیں',
    'New house built by':
        'نیا مکان بن کر تیار',
    'The day construction finished':
        'جس دن تعمیر مکمل ہوئی',
    'Section 85 bonds bought on':
        'دفعہ 85 کے بانڈ خریدے',
    'Land or building sales only':
        'صرف زمین یا عمارت کی فروخت پر',
    'Capital Gains Account Scheme':
        'کیپٹل گینز اکاؤنٹ اسکیم',
    'Your return’s due date':
        'آپ کے ریٹرن کی آخری تاریخ',
    'Return filed on':
        'ریٹرن داخل کیا',
    'Amount deposited':
        'جمع کی گئی رقم',
    'Deposited on':
        'جمع کرنے کی تاریخ',
    'Spent from it so far':
        'اس میں سے اب تک خرچ',
    'If you sold the new house or the bonds':
        'اگر آپ نے نیا مکان یا بانڈ بیچ دیے',
    'New house sold on':
        'نیا مکان بیچا',
    'Bonds sold, redeemed or pledged on':
        'بانڈ بیچے، بھنائے یا گروی رکھے',
    'Other income in the year the deposit runs out':
        'جس سال جمع کی مدت ختم ہوتی ہے، اس سال کی دوسری آمدنی',
    'For the tax estimate':
        'ٹیکس کے اندازے کے لیے',
    'Work out how much is exempt':
        'دیکھیں کتنی رقم پر چھوٹ ملتی ہے',
    'What you keep from the sale':
        'فروخت سے آپ کے ہاتھ کتنا آتا ہے',
    'Your last dates':
        'آپ کی آخری تاریخیں',
    'Buy a new house (from a year before the sale)':
        'نیا مکان خریدیں (فروخت سے ایک سال پہلے سے)',
    'Build a new house':
        'نیا مکان بنوائیں',
    'Buy section 85 bonds (old 54EC)':
        'دفعہ 85 کے بانڈ خریدیں (پرانی 54EC)',
    'Deposit in the Capital Gains Account Scheme':
        'کیپٹل گینز اکاؤنٹ اسکیم میں جمع کریں',
    'Use the deposit to buy a house':
        'جمع رقم سے مکان خریدیں',
    'Use the deposit to build a house':
        'جمع رقم سے مکان بنوائیں',
    'Keep the new house until':
        'نیا مکان اس تاریخ تک رکھیں',
    'Keep the bonds until':
        'بانڈ اس تاریخ تک رکھیں',
    'Don’t buy another house before':
        'اس تاریخ سے پہلے دوسرا مکان نہ خریدیں',
    'Don’t build another house before':
        'اس تاریخ سے پہلے دوسرا مکان نہ بنوائیں',
    'Done in time':
        'وقت پر ہوا',
    'Too early: doesn’t count':
        'بہت پہلے: شمار نہیں ہوگا',
    'Too late: doesn’t count':
        'بہت دیر سے: شمار نہیں ہوگا',
    'Missed':
        'وقت نکل گیا',
    'Last day today':
        'آج آخری دن ہے',
    'Not used':
        'استعمال نہیں ہوا',
    'Used in full':
        'پورا استعمال ہوا',
    'Lock-in over':
        'لاک اِن ختم',
    'Sold too soon: the exempt gain is taxed':
        'بہت جلد بیچا: چھوٹ والے منافع پر ٹیکس لگے گا',
    'Period over':
        'مدت ختم',
    'Enter the date of the sale to start.':
        'شروع کرنے کے لیے فروخت کی تاریخ درج کریں۔',
    'No reinvestment dates still open':
        'دوبارہ سرمایہ کاری کی کوئی تاریخ اب کھلی نہیں',
    'The table shows what was done in time and what was missed.':
        'جدول میں دیکھیں کہ کیا وقت پر ہوا اور کیا چھوٹ گیا۔',
    'What to do':
        'کیا کرنا ہے',
    'Last date':
        'آخری تاریخ',
    'Your date':
        'آپ کی تاریخ',
    'Status':
        'حالت',
    'You sold the new house within three years. The exempt gain comes off its cost (to nil if the gain was more), so it is taxed in the gain on this sale (section 82(1)).':
        'آپ نے نیا مکان تین سال کے اندر بیچ دیا۔ چھوٹ والا منافع اس کی لاگت سے گھٹ جاتا ہے (منافع زیادہ تھا تو لاگت صفر)، اس لیے اس فروخت کے منافع میں اس پر ٹیکس لگتا ہے (دفعہ 82(1))۔',
    'You sold the new house within three years. The gain left untaxed on the old sale is taxed as long-term capital gain in the year of this sale (section 86(7)).':
        'آپ نے نیا مکان تین سال کے اندر بیچ دیا۔ پرانی فروخت کا جو منافع ٹیکس سے بچا تھا، اس پر اس فروخت کے سال طویل مدتی سرمایہ جاتی منافع کے طور پر ٹیکس لگتا ہے (دفعہ 86(7))۔',
    'You sold, redeemed or borrowed against the bonds within five years. The gain left untaxed is taxed as long-term capital gain in that year (section 85(3) and (4)).':
        'آپ نے پانچ سال کے اندر بانڈ بیچے، بھنائے یا ان پر قرض لیا۔ جو منافع ٹیکس سے بچا تھا، اس پر اسی سال طویل مدتی سرمایہ جاتی منافع کے طور پر ٹیکس لگتا ہے (دفعہ 85(3) اور (4))۔',
    'The deposit was made after its last date, so it doesn’t count towards the cost of the new house (section 82(2) or 86(2)).':
        'جمع آخری تاریخ کے بعد ہوئی، اس لیے یہ نئے مکان کی لاگت میں شمار نہیں ہوتی (دفعہ 82(2) یا 86(2))۔',
    'Enter the date of the deposit to check it was made in time.':
        'جمع وقت پر ہوئی یا نہیں، یہ دیکھنے کے لیے جمع کی تاریخ درج کریں۔',
    'Enter the gain and the net sale price to see the tax on an unused deposit.':
        'استعمال نہ ہوئی جمع رقم پر ٹیکس دیکھنے کے لیے منافع اور خالص قیمت فروخت درج کریں۔',
    'Deposit not yet used':
        'جمع جو ابھی استعمال نہیں ہوئی',
    'Taxed as long-term capital gain if left unused':
        'استعمال نہ ہوئی تو طویل مدتی سرمایہ جاتی منافع کے طور پر قابل ٹیکس',
    'Extra tax at this year’s rates (new regime)':
        'اس سال کی شرحوں پر اضافی ٹیکس (نیا نظام)',
    'Dates are counted from the sale date you entered. Act well before a last date.':
        'تاریخیں آپ کی درج کی ہوئی فروخت کی تاریخ سے گنی گئی ہیں۔ آخری تاریخ سے کافی پہلے کام کر لیں۔',
    'Section 82 (old 54): buy a house one year before to two years after the sale, or build one within three years.':
        'دفعہ 82 (پرانی 54): فروخت سے ایک سال پہلے سے دو سال بعد تک مکان خریدیں، یا تین سال کے اندر بنوائیں۔',
    'Section 86 (old 54F): the same dates as for a house sold. On the day of the sale you must not own more than one other house.':
        'دفعہ 86 (پرانی 54F): مکان کی فروخت والی ہی تاریخیں۔ فروخت کے دن نئے مکان کے علاوہ آپ کے پاس ایک سے زیادہ مکان نہیں ہونا چاہیے۔',
    'Section 85 (old 54EC) bonds: within six months of the sale. A Capital Gains Account deposit doesn’t extend this.':
        'دفعہ 85 (پرانی 54EC) کے بانڈ: فروخت کے چھ مہینے کے اندر۔ کیپٹل گینز اکاؤنٹ میں جمع سے یہ مدت نہیں بڑھتی۔',
    'This page tracks dates only. How much is exempt is worked out on the capital gains exemption calculator.':
        'یہ صفحہ صرف تاریخیں دیکھتا ہے۔ کتنی رقم پر چھوٹ ملتی ہے، یہ کیپٹل گینز چھوٹ کیلکولیٹر پر نکلتا ہے۔',
    'Download calendar file (.ics)':
        'کیلنڈر فائل ڈاؤن لوڈ کریں (.ics)',
    'No dates are left to put in a calendar.':
        'کیلنڈر میں ڈالنے کو کوئی تاریخ باقی نہیں۔',
}

# the row labels a result line starts with (the next last date, the days left)
_L = "(" + "|".join(['Buy a new house \\(from a year before the sale\\)', 'Build a new house', 'Buy section 85 bonds \\(old 54EC\\)', 'Deposit in the Capital Gains Account Scheme', 'Use the deposit to buy a house', 'Use the deposit to build a house']) + ")"

P = [
    (r"^Open: (\d+) days? left$",
     'کھلا: $1 دن باقی'),
    (r"^Locked: (\d+) days? to go$",
     'رکھے رہیں: $1 دن باقی'),
    (r"^Avoid: (\d+) days? to go$",
     'بچیں: $1 دن باقی'),
    (r"^Next last date: " + EM + D + EM2 + r"$",
     'اگلی آخری تاریخ: $1$2$3'),
    (r"^" + _L + r": (\d+) days? left\.$",
     '$1: $2 دن باقی۔'),
    (r"^" + _L + r": today is the last day\.$",
     '$1: آج آخری دن ہے۔'),
    (r"^Any part of the deposit still unused on " + D + r" is taxed as long-term capital gain in tax year (\d{4}-\d{2})\.$",
     'جمع کا جو حصہ $1 تک استعمال نہیں ہوگا، اس پر ٹیکس سال $2 میں طویل مدتی سرمایہ جاتی منافع کے طور پر ٹیکس لگے گا۔'),
    (r"^(\d{1,2}) (July): most people$",
     '$1 $2: زیادہ تر لوگ'),
    (r"^(\d{1,2}) (August): business income, no audit$",
     '$1 $2: کاروبار کی آمدنی، آڈٹ نہیں'),
    (r"^(\d{1,2}) (October): accounts audited$",
     '$1 $2: کھاتوں کا آڈٹ ہوتا ہے'),
    (r"^(\d{1,2}) (November): transfer pricing report$",
     '$1 $2: ٹرانسفر پرائسنگ رپورٹ'),
]
