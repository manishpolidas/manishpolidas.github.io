"""Kashmiri page ks/bonus-dividend-stripping-checker/: PAGE, and the words (E, W) and patterns (P) only this
calculator writes. Sources of the English: tools/bonus_dividend_stripping.py (the form and the page; the months of
section 175(8) and (9) in RULES, read here too), static/t/bonus-strip.js (the results). Generated for round 64 from
one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2
from tools.bonus_dividend_stripping import RULES

# The months, from the English page's data: bought 3 months before; sold 3 (securities) or 9 (units) after; bonus 9.
_F = dict(P=RULES["pre"], S=RULES["sec"], U=RULES["unit"], B=RULES["bonus"])

PAGE = dict(
    name='بونس تہٕ ڈِوِڈینڈ سٹرِپِنگ جانچ',
    title='بونس تہٕ ڈِوِڈینڈ سٹرِپِنگ: کیا تُہُنٛد نُقصان گٔژھہِ نظرانداز؟ (سیکشن 175)، کٲشرِس منٛز' + " | " + C.SITE_NAME,
    desc='ریکارڈ تٲریخ برونٛہہ شیئر یا یونٹ ہیوٚتھ نُقصانس منٛز کۄنِو؟ وُچھِو کیا سیکشن 175 چھُ نُقصان نظرانداز کران تہٕ بونس یونٹن کیتٕژ لاگت میلان۔',
    blurb='ریکارڈ تٲریخ برونٛہہ ہیوٚت، نُقصانس منٛز کۄنُے؟ وُچھِو نُقصان گٔنٛزرنہٕ یِیہِ کہِ نہٕ، تہٕ بونس یونٹن ہٕنٛز لاگت۔',
    h1='بونس تہٕ ڈِوِڈینڈ سٹرِپِنگ جانچ',
    lede='ؤری مُکنہٕ برونٛہہ چِھو نُقصان بُک کران؟ ریکارڈ تٲریخ ہُنٛد بِلکُل برونٛہہ ہیوٚتمٕتۍ تہٕ پتہٕ جلدی کۄنِمٕتۍ شیئر یا یونٹن ہُنٛد نُقصان ہیٚکہِ نظرانداز گٔژھتھ۔ تٲریخ تہٕ رقم درج کٔرِو تہٕ وُچھِو سیکشن 175 چھا لاگوٗ، نُقصانُک کوٚتاہ حصہٕ چھُ نظرانداز گژھان، کوٚتاہ چھُ گٔنٛزرنہٕ یِوان، تہٕ بونس شیئر یا یونٹن کیتٕژ لاگت چھےٚ میلان۔',
    small='اِنکم ٹیکس ایکٹ، 2025 کِس سیکشن 175(8) پؠٹھہٕ (10) تام مُطٲبق، ٹیکس ؤری 2026-27 یا تمہِ پتہٕ کِس کٔنِنس خٲطرٕ۔ ڈِوِڈینڈ یا آمدنی ٲس تُہٕنٛدِ خٲطرٕ ٹیکس نِشہِ آزاد کہِ نہٕ، یہِ چھُ تُہُنٛد جواب؛ یہِ صفحہٕ چھُنہٕ یہِ جانچان۔' + " " + SHORT,
    secs=[
        ('حساب کِتھہٕ پٲٹھۍ چھُ سپدان', [
            'ہیوٚنُک وقت: ریکارڈ تٲریخ نِشہِ {P} رٕتھ برونٛہہ پؠٹھہٕ ریکارڈ تٲریخ تام۔ کٔنِنُک وقت: ریکارڈ تٲریخ پؠٹھہٕ، ڈِوِڈینڈ یا آمدنی منٛز شیئر تہٕ باقی سیکیورٹیز خٲطرٕ {S} رٕتھ، یونٹن خٲطرٕ {U} رٕتھ، تہٕ بونسس منٛز {B} رٕتھ تام۔ کُنہِ تہِ وقتہٕ نێبر چھُنہٕ قاعدٕ لاگوٗ تہٕ تُہُنٛد نُقصان چھُ گٔنٛزرنہٕ یِوان۔'.format(**_F),
            'ڈِوِڈینڈ یا آمدنی: اِنکم ٹیکس ایکٹ، 2025 کُک سیکشن 175(8) چھُ نُقصان تیٚلی نظرانداز کران ییٚلہِ سُہ ڈِوِڈینڈ یا آمدنی تُہٕنٛدِ خٲطرٕ ٹیکس نِشہِ آزاد ٲس، تہٕ صرف تمہِ رقمہِ تام۔ باقی نُقصان چھُ گٔنٛزرنہٕ یِوان۔',
            'بونس: اگر کٔنِنہٕ کِس دۄہس تۄہہِ نِش کینٛہہ بونس شیئر یا یونٹ بٲقی چھِ، سیکشن 175(9) چھُ پوٗرٕ نُقصان نظرانداز کران۔ سیکشن 175(10) چھُ یہِ نُقصان تِمن بونس شیئرن یا یونٹن ہٕنٛز لاگت بناوان، تَوے چھُ یہِ تِمن کٔنِتھ واپس میلان۔',
        ]),
        ('یہِ وُچھِو', [
            'ریکارڈ تٲریخ پؠٹھ یا کُنہِ وقتُک آخری دۄہ کٔرمٕژ ہیوٚن یا کٔنِن چھےٚ یتھ وقتس اندر گٔنٛزرنہٕ آمٕژ؛ ایکٹ چھُنہٕ وَنان زِ دۄہ کِتھہٕ پٲٹھۍ گٔنٛزرُن، تَوے چھُ اَکہِ دۄہُک فرق شک دوٗر کران۔ لاگت چھےٚ سٲرِنی بونس شیئرن یا یونٹن پؠٹھ برابر بٲگرنہٕ آمٕژ۔',
            'ڈِوِڈینڈ تہٕ میوچُل فنڈ چہِ آمدنی پؠٹھ چھُ عام طور تُہٕنٛدِس اَتھس منٛز ٹیکس لگان؛ تیٚلہِ چھُنہٕ سیکشن 175(8) لاگوٗ۔ 1 اپریل 2026 برونٛہہ کِس کٔنِنس خٲطرٕ ٲسۍ اِنکم ٹیکس ایکٹ، 1961 کِس سیکشن 94(7) تہٕ (8) منٛز یِتھۍ قاعدٕ۔',
        ]),
    ])

W = {}

E = {
    'What you bought and sold':
        'توٚہۍ کیاہ ہیوٚت تہٕ کۄنُے',
    'What came on the record date?':
        'ریکارڈ تٲریخ پؠٹھ کیاہ میول؟',
    'A dividend or income':
        'ڈِوِڈینڈ یا آمدنی',
    'Bonus shares or units':
        'بونس شیئر یا یونٹ',
    'What did you buy?':
        'توٚہۍ کیاہ ہیوٚت؟',
    'Shares or other securities':
        'شیئر یا باقی سیکیورٹیز',
    'Units':
        'یونٹ',
    'Units: of a mutual fund, a REIT or InvIT, or an AIF':
        'یونٹ: میوچُل فنڈ، REIT یا InvIT، یا AIF کۍ',
    'Date you bought':
        'ہیوٚنٕچ تٲریخ',
    'Record date':
        'ریکارڈ تٲریخ',
    'The date the company or fund fixed for the dividend, income or bonus':
        'سۄ تٲریخ یۄسہٕ کمپنی یا فنڈن ڈِوِڈینڈ، آمدنی یا بونس خٲطرٕ مُقرر کٔر',
    'Date you sold':
        'کٔنِنٕچ تٲریخ',
    'Leave it blank to see what happens if you sell today.':
        'خٲلی ترٲوِو تیٚلہِ ہاوِ زِ اَز کٔنِو تیٚلہِ کیاہ گژھہِ۔',
    'The amounts':
        'رقم',
    'Loss on the sale':
        'کٔنِنس پؠٹھ نُقصان',
    'What you paid for the shares or units you sold, minus what you got for them':
        'کۄنمٕتین شیئرن یا یونٹن خٲطرٕ توٚہۍ یُس دیُت، تَمہِ منٛزٕ کٔنِنس منٛز مِلمٕژ رقم کٔڈِتھ',
    'Dividend or income received on them':
        'تِمن پؠٹھ مِلمُت ڈِوِڈینڈ یا آمدنی',
    'Dividend: what was paid on the shares or units you sold':
        'ڈِوِڈینڈ: کۄنمٕتین شیئرن یا یونٹن پؠٹھ یُس دِنہٕ آو',
    'Was that dividend or income exempt from tax for you?':
        'کیا سُہ ڈِوِڈینڈ یا آمدنی ٲس تُہٕنٛدِ خٲطرٕ ٹیکس نِشہِ آزاد؟',
    'No, it is taxed':
        'نہ، تَتھ پؠٹھ چھُ ٹیکس',
    'Yes, it is exempt':
        'آ، ٹیکس نِشہِ آزاد',
    'Dividends and mutual fund income are usually added to your income and taxed':
        'ڈِوِڈینڈ تہٕ میوچُل فنڈ چ آمدنی چھےٚ عام طور تُہٕنٛدِس آمدنی منٛز جُڑان تہٕ تَتھ پؠٹھ چھُ ٹیکس لگان',
    'Bonus shares or units you still hold on the sale day':
        'کٔنِنہٕ کِس دۄہس تۄہہِ نِش بٲقی بونس شیئر یا یونٹ',
    'Bonus: how many of the free ones you kept':
        'بونس: مُفتہٕ مِلمٕتین منٛزٕ کوٚتاہ تھٲوِو توٚہۍ',
    'Enter the date you bought, the record date and the date you sold.':
        'ہیوٚنٕچ تٲریخ، ریکارڈ تٲریخ تہٕ کٔنِنٕچ تٲریخ درج کٔرِو۔',
    'Is the loss ignored?':
        'کیا نُقصان چھُ نظرانداز گژھان؟',
    'Plan your tax-loss harvesting':
        'ٹیکس لاس ہارویسٹنگ ہُنٛد منصوبہٕ بنٲوِو',
    'Tax on your dividends':
        'تُہٕنٛدِس ڈِوِڈینڈس پؠٹھ ٹیکس',
    'The rules did not load. Reload the page.':
        'قانون گٲیہِ نہٕ لوڈ۔ صفحہٕ کھولِو دوبارٕ۔',
    'The sale date is before the date you bought.':
        'کٔنِنٕچ تٲریخ چھےٚ ہیوٚنٕچ تٲریخ برونٛہہ۔',
    'The amount can’t be below zero.':
        'رقم ہیٚکہِ نہٕ صفرس نِشہِ کم آسِتھ۔',
    'Enter your loss on the sale.':
        'کٔنِنس پؠٹھ پنُن نُقصان درج کٔرِو۔',
    'No sale date entered, so today’s date is used.':
        'کٔنِنٕچ تٲریخ آیہِ نہٕ درج کرنہٕ، تَوے آیہِ اَزٕچ تٲریخ ہینٛنہٕ۔',
    'You bought after the record date, so this record date does not touch the sale.':
        'توٚہۍ ہیوٚت ریکارڈ تٲریخ پتہٕ، تَوے چھےٚ نہٕ یہِ ریکارڈ تٲریخ یتھ کٔنِنس پؠٹھ اثر ترٲوان۔',
    'You sold before the record date.':
        'توٚہۍ کۄنُے ریکارڈ تٲریخ برونٛہہ۔',
    'The dividend or income is taxed in your hands, so section 175(8) does not apply.':
        'ڈِوِڈینڈ یا آمدنی پؠٹھ چھُ تُہٕنٛدِس اَتھس منٛز ٹیکس، تَوے چھُنہٕ سیکشن 175(8) لاگوٗ۔',
    'No dividend or income was received on these, so nothing is ignored.':
        'یِمن پؠٹھ میول نہٕ کانٛہہ ڈِوِڈینڈ یا آمدنی، تَوے چھُنہٕ کینٛہہ نظرانداز گژھان۔',
    'You no longer hold any of the bonus shares or units, so section 175(9) does not apply.':
        'تۄہہِ نِش چھُنہٕ وۄنۍ کانٛہہ بونس شیئر یا یونٹ، تَوے چھُنہٕ سیکشن 175(9) لاگوٗ۔',
    'Exempt dividend or income':
        'ٹیکس نِشہِ آزاد ڈِوِڈینڈ یا آمدنی',
    'Dividend or income (taxed)':
        'ڈِوِڈینڈ یا آمدنی (ٹیکس لایق)',
    'Loss ignored':
        'نظرانداز نُقصان',
    'Loss you can still set off':
        'نُقصان یُس توٚہۍ وۄنۍ تہِ سیٹ آف (set off) کٔرِتھ ہیٚکِو',
    'Cost of the bonus shares or units you hold':
        'تۄہہِ نِش بٲقی بونس شیئرن یا یونٹن ہٕنٛز لاگت',
    'Cost per bonus share or unit':
        'پرتھ بونس شیئر یا یونٹٕچ لاگت',
    'Buying window':
        'ہیوٚنُک وقت',
    'Selling window':
        'کٔنِنُک وقت',
    'Safe to sell from':
        'یتھ تٲریخہِ پؠٹھہٕ کٔنُن محفوظ',
    'Section 175(9) applies: the whole loss is ignored and becomes the cost of your bonus shares or units.':
        'سیکشن 175(9) چھُ لاگوٗ: پوٗرٕ نُقصان چھُ نظرانداز گژھان تہٕ تُہٕنٛدِ بونس شیئرن یا یونٹن ہٕنٛز لاگت بنان۔',
    'Section 175(8) applies: the loss is ignored up to the exempt dividend or income.':
        'سیکشن 175(8) چھُ لاگوٗ: ٹیکس نِشہِ آزاد ڈِوِڈینڈ یا آمدنی ہٕنٛزِ رقمہِ تام چھُ نُقصان نظرانداز گژھان۔',
    'Only the part of the loss up to the exempt dividend or income is ignored; the rest counts as a capital loss.':
        'نُقصانُک صرف سُہ حصہٕ چھُ نظرانداز گژھان یُس ٹیکس نِشہِ آزاد ڈِوِڈینڈ یا آمدنی تام چھُ؛ باقی چھُ سرمایہٕ نُقصان روٗپہٕ گٔنٛزرنہٕ یِوان۔',
    'When you sell the bonus shares or units, this cost is set against the sale price, so the ignored loss comes back then.':
        'ییٚلہِ توٚہۍ بونس شیئر یا یونٹ کٔنِو، یہِ لاگت گٔژھہِ کٔنِنہٕ کِس قیمتہِ منٛزٕ کڈنہٕ، تَوے چھُ نظرانداز نُقصان تیٚلہِ واپس میلان۔',
    'The Act does not say how the cost is split over the bonus shares or units; it is spread evenly here.':
        'ایکٹ چھُنہٕ وَنان زِ لاگت کِتھہٕ پٲٹھۍ بونس شیئرن یا یونٹن پؠٹھ بٲگرٕنۍ؛ یتہِ چھےٚ یہِ برابر بٲگرنہٕ آمٕژ۔',
    'A purchase or sale on the record date, or on the last day of a window, is counted as inside the window here; the Act does not say how the days are counted.':
        'ریکارڈ تٲریخ پؠٹھ، یا کُنہِ وقتُک آخری دۄہ کٔرمٕژ ہیوٚن یا کٔنِن چھےٚ یتھ وقتس اندر گٔنٛزرنہٕ آمٕژ؛ ایکٹ چھُنہٕ وَنان زِ دۄہ کِتھہٕ پٲٹھۍ گٔنٛزرُن۔',
}

P = [
    (r"^Bought on " + D + r", before the buying window that starts on " + D + r"\.$",
     '$1 ہیوٚت، ہیوٚنہٕ کِس وقتس برونٛہہ، یُس $2 شروٗع چھُ گژھان۔'),
    (r"^Sold on " + D + r", after the selling window that ends on " + D + r"\.$",
     '$1 کۄنُے، کٔنِنہٕ کِس وقتس پتہٕ، یُس $2 مُکان چھُ۔'),
    (r"^Your loss counts: " + EM + A + EM2 + r"$",
     'تُہُنٛد نُقصان چھُ گٔنٛزرنہٕ یِوان: $1$2$3'),
    (r"^Loss ignored: " + EM + A + EM2 + r"$",
     'نظرانداز نُقصان: $1$2$3'),
    (r"^Booking this loss in tax year (\d{4}-\d{2}) does not work: it is ignored\. A sale from " + D + r" is outside the rule, in tax year (\d{4}-\d{2})\.$",
     'ٹیکس ؤری $1 منٛز یہِ نُقصان بُک کرنہٕ سٟتۍ چھُنہٕ فایدٕ: یہِ چھُ نظرانداز گژھان۔ $2 پؠٹھہٕ کٔنُن چھُ قاعدٕ نێبر، ٹیکس ؤری $3 منٛز۔'),
    (r"^A sale from " + D + r" is outside the rule and still falls in tax year (\d{4}-\d{2})\.$",
     '$1 پؠٹھہٕ کٔنُن چھُ قاعدٕ نێبر تہٕ تَوتہِ چھُ ٹیکس ؤری $2 منٛزٕے یِوان۔'),
    (r"^For a sale before " + D + r", section 94\(7\) and \(8\) of the Income-tax Act, (\d{4}) had similar rules\.$",
     '$1 برونٛہہ کِس کٔنِنس خٲطرٕ ٲسۍ اِنکم ٹیکس ایکٹ، $2 کِس سیکشن 94(7) تہٕ (8) منٛز یِتھۍ قاعدٕ۔'),
    (r"^" + D + r" to " + D + r"$",
     '$1 پؠٹھہٕ $2 تام'),
    (r"^Buying window: " + D + r" to " + D + r"$",
     'ہیوٚنُک وقت: $1 پؠٹھہٕ $2 تام'),
    (r"^Selling window: " + D + r" to " + D + r"$",
     'کٔنِنُک وقت: $1 پؠٹھہٕ $2 تام'),
    (r"^Safe to sell from: " + D + r"$",
     'یتھ تٲریخہِ پؠٹھہٕ کٔنُن محفوظ: $1'),
]
