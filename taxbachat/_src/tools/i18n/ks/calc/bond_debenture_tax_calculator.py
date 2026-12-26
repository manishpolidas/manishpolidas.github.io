"""Kashmiri page ks/bond-debenture-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/bond_debenture.py (the form and the page; the holding period, the section 76 date,
the carry-forward years and the TDS row in RULES, read here too), static/t/bond-tax.js (the results). Generated
for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, RATE
from tools.bond_debenture import LTR, NPR, RULES, THR, TDSR

# The figures, from the English page's data: 12 months, the 12.5% rate, the TDS rate, limit and no-PAN rate,
# the 23 July 2024 date of section 76 (day and year; the month is a word) and the carry-forward years.
_F = dict(M=RULES["listed"], R=LTR, T=TDSR, X=THR, N=NPR, CD=int(RULES["cut"][8:]), CY=RULES["cut"][:4],
          Y=RULES["carry"], TY=C.TAX_YEAR)

PAGE = dict(
    name='بانڈ تہٕ ڈِبینچر ٹیکس کیلکولیٹر',
    title='بانڈ تہٕ ڈِبینچر ٹیکس کیلکولیٹر: لِسٹڈ، اَن لِسٹڈ، مارکیٹ لِنکڈ، کٲشرِس منٛز' + " | " + C.SITE_NAME,
    desc='بانڈ، ڈِبینچر، مارکیٹ لِنکڈ ڈِبینچر یا زیرو کوپن بانڈ کوٚنُو یا ریڈیم کوٚرُو؟ وُچھِو گین چھُ شارٹ ٹرم کِنہٕ لانٛگ ٹرم، تَتھ پؠٹھ تہٕ سوٗدس پؠٹھ کوتاہ ٹیکس۔',
    blurb='لِسٹڈ، اَن لِسٹڈ، مارکیٹ لِنکڈ یا زیرو کوپن: شارٹ ٹرم کِنہٕ لانٛگ ٹرم، گین تہٕ سوٗدس پؠٹھ ٹیکس، تہٕ TDS۔',
    h1='بانڈ تہٕ ڈِبینچر ٹیکس کیلکولیٹر',
    lede='تُہٕندِس نِش کیا اوس سُہ ژٲرِو، کوتاہ دیُت، کوتاہ مِلیوٚ، تاریخ تہٕ ؤری ہُنٛد سوٗد درج کٔرِو۔ وُچھِو گین چھُ شارٹ ٹرم کِنہٕ لانٛگ ٹرم، پرٛتھ نظامس منٛز تَتھ پؠٹھ تہٕ سوٗدس پؠٹھ ٹیکس، تہٕ سوٗدس پؠٹھ TDS۔',
    small='سرمایہٕ کٲری روٗپہٕ بانڈ تھاوَن وٲلِس مُقیم شخصس خٲطرٕ، {CD} جولایی {CY} پؠٹھٕ ٹیکس ؤری {TY} کِس اَنٛدس تام کُنِنس پؠٹھ۔ ٹیکس چھُ گینس سٟتۍ تہٕ وَرٲے، پَتہٕ سوٗد جوڑِتھ، ؤری منٛز تُہُنٛد ٹیکسُک فرق، ریبیٹ، سرچارج تہٕ سیس شٲمِل۔'.format(**_F) + " " + SHORT,
    secs=[
        ('حساب کِتھہٕ پٲٹھۍ', [
            'گین = یُس مِلیوٚ، تَمہِ منٛزٕ دِنہٕ آمٕژ قیمت تہٕ کُنِنُک خرچ کٔڈِتھ، اِنڈیکسیشن وَرٲے (سیکشن 72)۔ لِسٹڈ بانڈ یا ڈِبینچر، یا زیرو کوپن بانڈ، {M} رٮ۪تھو کھوتہٕ زیادٕ تھوٚو تہٕ لانٛگ ٹرم (سیکشن 2(101)) تہٕ تَتھ پؠٹھ {R} ٹیکس (سیکشن 197)۔'.format(**_F),
            'مارکیٹ لِنکڈ ڈِبینچر، تہٕ {CD} جولایی {CY} پؠٹھٕ کوٚنمُت، ریڈیم گوٚمُت یا میعاد پوٗرٕ گوٚمُت اَن لِسٹڈ بانڈ یا ڈِبینچر، ہمیشہ شارٹ ٹرم (سیکشن 76)۔ شارٹ ٹرم گین چھُ تُہٕنٛزِ آمدنی منٛز جُڑان تہٕ سلیب شرحن سٟتۍ ٹیکس لگان۔'.format(**_F),
            'سوٗدس پؠٹھ چھُ تَتھۍ ؤریس منٛز سلیب شرحن سٟتۍ ٹیکس لگان یَتھ منٛز مِلیوٚ۔ ؤری منٛز {X} کھوتہٕ زیادٕ گژھنہٕ پؠٹھ چھُ دِنہٕ وول {T} TDS ژَٹان (سیکشن 393(1))، PAN نہٕ آسنہٕ پؠٹھ {N}؛ یہِ چھُ تُہٕنٛدِس ٹیکسس منٛزٕ گَنزرنہٕ یِوان۔'.format(**_F),
        ]),
        ('یہِ وُچھِو', [
            'یتھ زیرو کوپن بانڈ چھُ سُہ یُس مرکزی سرکارن نوٹیفائی چھُ کوٚرمُت (سیکشن 2(112))۔ یہِ صفحہٕ چھُ سیکشن 76 اَن لِسٹڈ زیرو کوپن بانڈس پؠٹھ تہِ لاگوٗ مانان؛ ٹیکس ماہرس پرٛژھِو۔',
            'ٹیکس فری بانڈُک سوٗد چھُ چھوٗٹس منٛز: سوٗد تھٲوِو خٲلی۔ زٕ کوپن تاریخن درمیان کوٚنمُت لِسٹڈ بانڈٕچ قیمت کانٹریکٹ نوٹٕ مُطٲبِق درج کٔرِو؛ قیمتس منٛز شٲمِل سوٗدس پؠٹھ ٹیکسُک حساب چھُ نہٕ یتھ۔',
            'نُقصان ہیٚکہِ کیپٹل گینہٕ منٛزٕ کڈنہٕ یِتھ (لانٛگ ٹرم نُقصان صِرف لانٛگ ٹرم گینہٕ منٛزٕ) تہٕ {Y} ٹیکس ؤری تام برونٛہہ نِنہٕ یِتھ۔ ٹیکس ؤری {TY} برونٛہہ کُنِنس خٲطرٕ ٲسۍ یِمی قٲعدٕ اِنکم ٹیکس ایکٹ، 1961 منٛز۔'.format(**_F),
        ]),
    ])

W = {}

E = {
    'The bond or debenture':
        'بانڈ یا ڈِبینچر',
    'What you held':
        'تُہٕندِس نِش کیا اوس',
    'Listed bond or debenture':
        'لِسٹڈ بانڈ یا ڈِبینچر',
    'Unlisted bond or debenture':
        'اَن لِسٹڈ بانڈ یا ڈِبینچر',
    'Market-linked debenture':
        'مارکیٹ لِنکڈ ڈِبینچر',
    'Zero-coupon bond, listed':
        'زیرو کوپن بانڈ، لِسٹڈ',
    'Zero-coupon bond, not listed':
        'زیرو کوپن بانڈ، لِسٹڈ نہٕ',
    'Date you bought it':
        'ہیٚنہٕ چِ تاریخ',
    'The day it was allotted to you, or the day you bought it':
        'یَتھ دۄہ تۄہیہِ الاٹ گوٚو، یا یَتھ دۄہ تۄہیہِ ہیوٚت',
    'What you paid':
        'تۄہیہِ کوتاہ دیُت',
    'The price, plus brokerage when you bought':
        'قیمت، تہٕ ہیٚنہٕ وِزِ بروکریج',
    'Date you sold it, or it was redeemed or matured':
        'کُنِنہٕ، ریڈیم گژھنہٕ یا میعاد پوٗرٕ گژھنہٕ چِ تاریخ',
    'What you got':
        'تۄہیہِ کوتاہ مِلیوٚ',
    'The sale price or the redemption amount, without the interest':
        'کُنِنٕچ قیمت یا ریڈیم رقم، سوٗدٕ وَرٲے',
    'Costs of selling':
        'کُنِنُک خرچ',
    'Brokerage and charges':
        'بروکریج تہٕ چارج',
    'Interest you got in that tax year':
        'تَتھ ٹیکس ؤریس منٛز مِلیومُت سوٗد',
    'Coupons paid on this bond or debenture in the year; blank if none':
        'ؤری منٛز یَتھ بانڈس یا ڈِبینچرس پؠٹھ مِلیمٕتۍ کوپن؛ نہٕ آسنہٕ پؠٹھ تھٲوِو خٲلی',
    'Tax on your bond':
        'تُہٕندِس بانڈس پؠٹھ ٹیکس',
    'Pick what you held and enter the dates and the amounts.':
        'تُہٕندِس نِش کیا اوس سُہ ژٲرِو تہٕ تاریخ تہٕ رقم درج کٔرِو۔',
    'TDS rates on interest and more':
        'سوٗدس تہٕ بیٚین ادائیگین پؠٹھ TDS شرح',
    'Short or long-term, any asset':
        'شارٹ ٹرم کِنہٕ لانٛگ ٹرم، کُنہِ تہِ جایدادِ پؠٹھ',
    'Enter both dates, what you paid and what you got.':
        'دۄشوَے تاریخ، تۄہیہِ کوتاہ دیُت تہٕ کوتاہ مِلیوٚ، درج کٔرِو۔',
    'The sale date is before the purchase date. Check both dates.':
        'کُنِنٕچ تاریخ چھےٚ ہیٚنہٕ چِ تاریخہِ برونٛہہ۔ دۄشوَے تاریخ وُچھِو۔',
    'A market-linked debenture’s gain is always short-term (section 76).':
        'مارکیٹ لِنکڈ ڈِبینچرُک گین چھُ ہمیشہ شارٹ ٹرم (سیکشن 76)۔',
    'A short-term gain is added to your income and taxed at your slab rates.':
        'شارٹ ٹرم گین چھُ تُہٕنٛزِ آمدنی منٛز جُڑان تہٕ تَتھ پؠٹھ چھُ تُہٕنٛدِ سلیب شرحن سٟتۍ ٹیکس لگان۔',
    'A zero-coupon bond pays no interest: the whole difference at maturity is a capital gain. Only a bond the Central Government has notified counts (section 2(112)).':
        'زیرو کوپن بانڈس پؠٹھ چھُ نہٕ سوٗد مِلان: میعاد پوٗرٕ گژھنہٕ پؠٹھ مِلَن وول پوٗرٕ فرق چھُ کیپٹل گین۔ صِرف مرکزی سرکارن نوٹیفائی کوٚرمُت بانڈ چھُ گَنزرنہٕ یِوان (سیکشن 2(112))۔',
    'This page reads section 76 as covering an unlisted zero-coupon bond too. Check with a tax professional.':
        'یہِ صفحہٕ چھُ سیکشن 76 اَن لِسٹڈ زیرو کوپن بانڈس پؠٹھ تہِ لاگوٗ مانان۔ ٹیکس ماہرس پرٛژھِو۔',
    'No gain and no loss':
        'نہٕ گین، نہٕ نُقصان',
    'Long-term loss':
        'لانٛگ ٹرم نُقصان',
    'Short-term loss':
        'شارٹ ٹرم نُقصان',
    'Gain':
        'گین',
    'Loss':
        'نُقصان',
    'Tax on the gain, new regime':
        'گینس پؠٹھ ٹیکس، نوٚو نظام',
    'Tax on the gain, old regime':
        'گینس پؠٹھ ٹیکس، پرون نظام',
    'Tax on the interest, new regime':
        'سوٗدس پؠٹھ ٹیکس، نوٚو نظام',
    'Tax on the interest, old regime':
        'سوٗدس پؠٹھ ٹیکس، پرون نظام',
    'TDS on the interest':
        'سوٗدس پؠٹھ TDS',
    'On the gain':
        'گینس پؠٹھ',
    'On the interest':
        'سوٗدس پؠٹھ',
}

P = [
    (r"^This calculator is for sales from " + D + r", when the current rules began\.$",
     'یہِ کیلکولیٹر چھُ $1 پؠٹھٕ سپدیمٕتِس کُنِنس خٲطرٕ، ییلہِ موجوٗدٕ قٲعدٕ شروٗع گٲمۍ۔'),
    (r"^This calculator covers sales up to the end of tax year (\d{4}-\d{2})\.$",
     'یہِ کیلکولیٹر چھُ ٹیکس ؤری $1 کِس اَنٛدس تام کُنِنس خٲطرٕ۔'),
    (r"^An unlisted bond or debenture sold or redeemed from " + D + r" is always short-term \(section 76\)\.$",
     '$1 پؠٹھٕ کوٚنمُت یا ریڈیم کوٚرمُت اَن لِسٹڈ بانڈ یا ڈِبینچر چھُ ہمیشہ شارٹ ٹرم (سیکشن 76)۔'),
    (r"^Held more than (\d+) months, so long-term \(section 2\(101\)\)\.$",
     '$1 رٮ۪تھو کھوتہٕ زیادٕ تھوٚو، تَوے لانٛگ ٹرم (سیکشن 2(101))۔'),
    (r"^Held (\d+) months or less, so short-term \(section 2\(101\)\)\.$",
     '$1 رٮ۪تھ یا کم تھوٚو، تَوے شارٹ ٹرم (سیکشن 2(101))۔'),
    (r"^A long-term gain on a bond or debenture gets no indexation; it is taxed at " + RATE + r" \(section 197\)\.$",
     'بانڈ یا ڈِبینچرٕکِس لانٛگ ٹرم گینس چھُ نہٕ اِنڈیکسیشن مِلان؛ تَتھ پؠٹھ چھُ $1 ٹیکس (سیکشن 197)۔'),
    (r"^A short-term loss can be set off against any capital gain, a long-term loss only against long-term gains\. What is left is carried forward for up to (\d+) tax years \(sections 108 and 111\)\.$",
     'شارٹ ٹرم نُقصان ہیٚکہِ کُنہِ تہِ کیپٹل گینہٕ منٛزٕ کڈنہٕ یِتھ، لانٛگ ٹرم نُقصان صِرف لانٛگ ٹرم گینہٕ منٛزٕ۔ بچمُت ہیٚکہِ $1 ٹیکس ؤری تام برونٛہہ نِنہٕ یِتھ (سیکشن 108 تہٕ 111)۔'),
    (r"^TDS on interest from one payer is " + RATE + r" once it is above " + A + r" in the year \(section 393\(1\)\), " + RATE + r" without a PAN\. It is part of your tax, not extra: claim it in your return\.$",
     'اَکِس دِنہٕ وٲلِس نِشہٕ ؤری منٛز سوٗد $2 کھوتہٕ زیادٕ گژھنہٕ پؠٹھ چھُ $1 TDS ژَٹنہٕ یِوان (سیکشن 393(1))، PAN وَرٲے $3۔ یہِ چھُ تُہٕنٛدِس ٹیکسُک حصہٕ، اِضٲفی نہٕ: ریٹرنس منٛز کٔرِو کلیم۔'),
    (r"^Long-term gain: " + EM + A + EM2 + r"$",
     'لانٛگ ٹرم گین: $1$2$3'),
    (r"^Long-term loss: " + EM + A + EM2 + r"$",
     'لانٛگ ٹرم نُقصان: $1$2$3'),
    (r"^Short-term gain: " + EM + A + EM2 + r"$",
     'شارٹ ٹرم گین: $1$2$3'),
    (r"^Short-term loss: " + EM + A + EM2 + r"$",
     'شارٹ ٹرم نُقصان: $1$2$3'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1 برونٛہِم ٹیکس ؤرین خٲطرٕ ٲسۍ یِمٕے قانون اِنکم ٹیکس ایکٹ، $2 منٛز۔'),
]
