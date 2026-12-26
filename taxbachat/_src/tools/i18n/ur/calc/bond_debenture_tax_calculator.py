"""Urdu page ur/bond-debenture-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name='بانڈ اور ڈبینچر ٹیکس کیلکولیٹر',
    title='بانڈ اور ڈبینچر ٹیکس کیلکولیٹر: لسٹڈ، اَن لسٹڈ، مارکیٹ لنکڈ، اردو میں' + " | " + C.SITE_NAME,
    desc='بانڈ، ڈبینچر، مارکیٹ لنکڈ ڈبینچر یا زیرو کوپن بانڈ بیچا یا ریڈیم کیا؟ دیکھیں منافع قلیل مدتی ہے یا طویل مدتی، اس پر اور سود پر کتنا ٹیکس بنتا ہے۔',
    blurb='لسٹڈ، اَن لسٹڈ، مارکیٹ لنکڈ یا زیرو کوپن: قلیل مدتی یا طویل مدتی، منافع اور سود پر ٹیکس، اور TDS۔',
    h1='بانڈ اور ڈبینچر ٹیکس کیلکولیٹر',
    lede='آپ کے پاس کیا تھا وہ چنیں، کتنا دیا، کتنا ملا، تاریخیں اور سال کا سود درج کریں۔ دیکھیں منافع قلیل مدتی ہے یا طویل مدتی، ہر نظام میں اس پر اور سود پر ٹیکس، اور سود پر TDS۔',
    small='سرمایہ کاری کے طور پر بانڈ رکھنے والے مقیم فرد کے لیے، {CD} جولائی {CY} سے ٹیکس سال {TY} کے اختتام تک کی فروخت پر۔ ٹیکس منافع کے ساتھ اور اس کے بغیر، پھر سود جوڑ کر، سال کے آپ کے ٹیکس کا فرق ہے، ریبیٹ، سرچارج اور سیس سمیت۔'.format(**_F) + " " + SHORT,
    secs=[
        ('حساب کیسے ہوتا ہے', [
            'منافع = جو ملا، اس میں سے دی گئی قیمت اور بیچنے کا خرچ گھٹا کر، انڈیکسیشن کے بغیر (دفعہ 72)۔ لسٹڈ بانڈ یا ڈبینچر، یا زیرو کوپن بانڈ، {M} مہینے سے زیادہ رکھا تو طویل مدتی ہے (دفعہ 2(101)) اور اس پر {R} ٹیکس لگتا ہے (دفعہ 197)۔'.format(**_F),
            'مارکیٹ لنکڈ ڈبینچر، اور {CD} جولائی {CY} سے بیچا، ریڈیم ہوا یا میعاد پوری ہوا اَن لسٹڈ بانڈ یا ڈبینچر، ہمیشہ قلیل مدتی ہے (دفعہ 76)۔ قلیل مدتی منافع آپ کی آمدنی میں جڑتا ہے اور سلیب شرحوں سے ٹیکس لگتا ہے۔'.format(**_F),
            'سود پر اسی سال سلیب شرحوں سے ٹیکس لگتا ہے جس میں ملا۔ سال میں {X} سے زیادہ ہونے پر دینے والا {T} TDS کاٹتا ہے (دفعہ 393(1))، PAN نہ ہو تو {N}؛ یہ آپ کے ٹیکس میں ہی گنا جاتا ہے۔'.format(**_F),
        ]),
        ('یہ دیکھ لیں', [
            'یہاں زیرو کوپن بانڈ وہ ہے جسے مرکزی حکومت نے نوٹیفائی کیا ہے (دفعہ 2(112))۔ یہ صفحہ دفعہ 76 کو اَن لسٹڈ زیرو کوپن بانڈ پر بھی لاگو مانتا ہے؛ ٹیکس ماہر سے پوچھ لیں۔',
            'ٹیکس فری بانڈ کا سود چھوٹ میں ہے: سود خالی چھوڑیں۔ دو کوپن تاریخوں کے بیچ بیچے گئے لسٹڈ بانڈ کی قیمت کنٹریکٹ نوٹ کے مطابق درج کریں؛ قیمت میں شامل سود پر ٹیکس کا حساب یہاں نہیں ہے۔',
            'نقصان سرمایہ جاتی منافع سے گھٹایا جا سکتا ہے (طویل مدتی نقصان صرف طویل مدتی منافع سے) اور {Y} ٹیکس سالوں تک آگے لے جایا جا سکتا ہے۔ ٹیکس سال {TY} سے پہلے کی فروخت کے لیے یہی قواعد انکم ٹیکس ایکٹ، 1961 میں تھے۔'.format(**_F),
        ]),
    ])

W = {}

E = {
    'The bond or debenture':
        'بانڈ یا ڈبینچر',
    'What you held':
        'آپ کے پاس کیا تھا',
    'Listed bond or debenture':
        'لسٹڈ بانڈ یا ڈبینچر',
    'Unlisted bond or debenture':
        'اَن لسٹڈ بانڈ یا ڈبینچر',
    'Market-linked debenture':
        'مارکیٹ لنکڈ ڈبینچر',
    'Zero-coupon bond, listed':
        'زیرو کوپن بانڈ، لسٹڈ',
    'Zero-coupon bond, not listed':
        'زیرو کوپن بانڈ، لسٹڈ نہیں',
    'Date you bought it':
        'خریدنے کی تاریخ',
    'The day it was allotted to you, or the day you bought it':
        'جس دن آپ کو الاٹ ہوا، یا جس دن آپ نے خریدا',
    'What you paid':
        'آپ نے کتنا دیا',
    'The price, plus brokerage when you bought':
        'قیمت، اور خریدتے وقت کی بروکریج',
    'Date you sold it, or it was redeemed or matured':
        'بیچنے، ریڈیم ہونے یا میعاد پوری ہونے کی تاریخ',
    'What you got':
        'آپ کو کتنا ملا',
    'The sale price or the redemption amount, without the interest':
        'فروخت کی قیمت یا ریڈیم کی رقم، سود کے بغیر',
    'Costs of selling':
        'بیچنے کا خرچ',
    'Brokerage and charges':
        'بروکریج اور چارجز',
    'Interest you got in that tax year':
        'اس ٹیکس سال میں ملا سود',
    'Coupons paid on this bond or debenture in the year; blank if none':
        'سال میں اس بانڈ یا ڈبینچر پر ملے کوپن؛ نہ ملے ہوں تو خالی چھوڑیں',
    'Tax on your bond':
        'آپ کے بانڈ پر ٹیکس',
    'Pick what you held and enter the dates and the amounts.':
        'آپ کے پاس کیا تھا وہ چنیں اور تاریخیں اور رقمیں درج کریں۔',
    'TDS rates on interest and more':
        'سود اور دوسری ادائیگیوں پر TDS کی شرحیں',
    'Short or long-term, any asset':
        'قلیل مدتی یا طویل مدتی، کسی بھی اثاثے پر',
    'Enter both dates, what you paid and what you got.':
        'دونوں تاریخیں، آپ نے کتنا دیا اور کتنا ملا، درج کریں۔',
    'The sale date is before the purchase date. Check both dates.':
        'بیچنے کی تاریخ خریدنے کی تاریخ سے پہلے ہے۔ دونوں تاریخیں جانچ لیں۔',
    'A market-linked debenture’s gain is always short-term (section 76).':
        'مارکیٹ لنکڈ ڈبینچر کا منافع ہمیشہ قلیل مدتی ہوتا ہے (دفعہ 76)۔',
    'A short-term gain is added to your income and taxed at your slab rates.':
        'قلیل مدتی منافع آپ کی آمدنی میں جڑتا ہے اور اس پر آپ کی سلیب شرحوں سے ٹیکس لگتا ہے۔',
    'A zero-coupon bond pays no interest: the whole difference at maturity is a capital gain. Only a bond the Central Government has notified counts (section 2(112)).':
        'زیرو کوپن بانڈ پر سود نہیں ملتا: میعاد پوری ہونے پر ملا پورا فرق سرمایہ جاتی منافع ہے۔ صرف مرکزی حکومت کا نوٹیفائی کیا ہوا بانڈ ہی گنا جاتا ہے (دفعہ 2(112))۔',
    'This page reads section 76 as covering an unlisted zero-coupon bond too. Check with a tax professional.':
        'یہ صفحہ دفعہ 76 کو اَن لسٹڈ زیرو کوپن بانڈ پر بھی لاگو مانتا ہے۔ ٹیکس ماہر سے پوچھ لیں۔',
    'No gain and no loss':
        'نہ منافع، نہ نقصان',
    'Long-term loss':
        'طویل مدتی نقصان',
    'Short-term loss':
        'قلیل مدتی نقصان',
    'Gain':
        'منافع',
    'Loss':
        'نقصان',
    'Tax on the gain, new regime':
        'منافع پر ٹیکس، نیا نظام',
    'Tax on the gain, old regime':
        'منافع پر ٹیکس، پرانا نظام',
    'Tax on the interest, new regime':
        'سود پر ٹیکس، نیا نظام',
    'Tax on the interest, old regime':
        'سود پر ٹیکس، پرانا نظام',
    'TDS on the interest':
        'سود پر TDS',
    'On the gain':
        'منافع پر',
    'On the interest':
        'سود پر',
}

P = [
    (r"^This calculator is for sales from " + D + r", when the current rules began\.$",
     'یہ کیلکولیٹر $1 سے ہونے والی فروخت کے لیے ہے، جب موجودہ قواعد شروع ہوئے۔'),
    (r"^This calculator covers sales up to the end of tax year (\d{4}-\d{2})\.$",
     'یہ کیلکولیٹر ٹیکس سال $1 کے اختتام تک کی فروخت کے لیے ہے۔'),
    (r"^An unlisted bond or debenture sold or redeemed from " + D + r" is always short-term \(section 76\)\.$",
     '$1 سے بیچا یا ریڈیم کیا گیا اَن لسٹڈ بانڈ یا ڈبینچر ہمیشہ قلیل مدتی ہوتا ہے (دفعہ 76)۔'),
    (r"^Held more than (\d+) months, so long-term \(section 2\(101\)\)\.$",
     '$1 مہینے سے زیادہ رکھا، اس لیے طویل مدتی (دفعہ 2(101))۔'),
    (r"^Held (\d+) months or less, so short-term \(section 2\(101\)\)\.$",
     '$1 مہینے یا اس سے کم رکھا، اس لیے قلیل مدتی (دفعہ 2(101))۔'),
    (r"^A long-term gain on a bond or debenture gets no indexation; it is taxed at " + RATE + r" \(section 197\)\.$",
     'بانڈ یا ڈبینچر کے طویل مدتی منافع پر انڈیکسیشن نہیں ملتی؛ اس پر $1 ٹیکس لگتا ہے (دفعہ 197)۔'),
    (r"^A short-term loss can be set off against any capital gain, a long-term loss only against long-term gains\. What is left is carried forward for up to (\d+) tax years \(sections 108 and 111\)\.$",
     'قلیل مدتی نقصان کسی بھی سرمایہ جاتی منافع سے گھٹایا جا سکتا ہے، طویل مدتی نقصان صرف طویل مدتی منافع سے۔ جو بچے وہ $1 ٹیکس سالوں تک آگے لے جایا جا سکتا ہے (دفعہ 108 اور 111)۔'),
    (r"^TDS on interest from one payer is " + RATE + r" once it is above " + A + r" in the year \(section 393\(1\)\), " + RATE + r" without a PAN\. It is part of your tax, not extra: claim it in your return\.$",
     'ایک دینے والے سے سال میں سود $2 سے زیادہ ہو تو $1 TDS کٹتا ہے (دفعہ 393(1))، PAN کے بغیر $3۔ یہ آپ کے ٹیکس کا حصہ ہے، اضافی نہیں: اسے اپنے ریٹرن میں کلیم کریں۔'),
    (r"^Long-term gain: " + EM + A + EM2 + r"$",
     'طویل مدتی منافع: $1$2$3'),
    (r"^Long-term loss: " + EM + A + EM2 + r"$",
     'طویل مدتی نقصان: $1$2$3'),
    (r"^Short-term gain: " + EM + A + EM2 + r"$",
     'قلیل مدتی منافع: $1$2$3'),
    (r"^Short-term loss: " + EM + A + EM2 + r"$",
     'قلیل مدتی نقصان: $1$2$3'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1 سے پہلے کے ٹیکس سال کے لیے یہی قواعد انکم ٹیکس ایکٹ، $2 میں تھے۔'),
]
