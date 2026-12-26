"""Urdu page ur/bonus-dividend-stripping-checker/: PAGE, and the words (E, W) and patterns (P) only this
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
    name='بونس اور ڈیویڈنڈ اسٹرپنگ جانچ',
    title='بونس اور ڈیویڈنڈ اسٹرپنگ: کیا آپ کا نقصان نظرانداز ہوگا؟ (دفعہ 175)، اردو میں' + " | " + C.SITE_NAME,
    desc='ریکارڈ تاریخ سے عین پہلے شیئر یا یونٹ خرید کر نقصان میں بیچے؟ دیکھیں کیا دفعہ 175 نقصان نظرانداز کرتی ہے اور بونس یونٹ کو کتنی لاگت ملتی ہے۔',
    blurb='ریکارڈ تاریخ سے پہلے خریدا، نقصان میں بیچا؟ دیکھیں نقصان گنا جائے گا یا نہیں، اور بونس یونٹ کی لاگت۔',
    h1='بونس اور ڈیویڈنڈ اسٹرپنگ جانچ',
    lede='سال ختم ہونے سے پہلے نقصان بُک کر رہے ہیں؟ ریکارڈ تاریخ سے عین پہلے خریدے اور اس کے جلد بعد بیچے گئے شیئر یا یونٹ کا نقصان نظرانداز ہو سکتا ہے۔ تاریخیں اور رقمیں درج کریں اور دیکھیں کہ دفعہ 175 لاگو ہوتی ہے یا نہیں، نقصان کا کتنا حصہ نظرانداز ہوتا ہے، کتنا گنا جاتا ہے، اور بونس شیئر یا یونٹ کو کتنی لاگت ملتی ہے۔',
    small='انکم ٹیکس ایکٹ، 2025 کی دفعہ 175(8) سے (10) کے مطابق، ٹیکس سال 2026-27 یا اس کے بعد کی فروخت کے لیے۔ ڈیویڈنڈ یا آمدنی آپ کے لیے ٹیکس سے مستثنیٰ تھی یا نہیں، یہ آپ کا جواب ہے؛ یہ صفحہ اس کی جانچ نہیں کرتا۔' + " " + SHORT,
    secs=[
        ('حساب کیسے ہوتا ہے', [
            'خریداری کی مدت: ریکارڈ تاریخ سے {P} مہینے پہلے سے ریکارڈ تاریخ تک۔ فروخت کی مدت: ریکارڈ تاریخ سے، ڈیویڈنڈ یا آمدنی میں شیئر اور دوسری سیکیورٹیز کے لیے {S} مہینے، یونٹ کے لیے {U} مہینے، اور بونس میں {B} مہینے تک۔ کسی بھی مدت سے باہر قاعدہ لاگو نہیں ہوتا اور آپ کا نقصان گنا جاتا ہے۔'.format(**_F),
            'ڈیویڈنڈ یا آمدنی: انکم ٹیکس ایکٹ، 2025 کی دفعہ 175(8) نقصان کو تبھی نظرانداز کرتی ہے جب وہ ڈیویڈنڈ یا آمدنی آپ کے لیے ٹیکس سے مستثنیٰ تھی، اور صرف اسی رقم تک۔ باقی نقصان گنا جاتا ہے۔',
            'بونس: اگر فروخت کے دن آپ کے پاس کچھ بونس شیئر یا یونٹ باقی ہیں تو دفعہ 175(9) پورا نقصان نظرانداز کرتی ہے۔ دفعہ 175(10) اس نقصان کو ان بونس شیئر یا یونٹ کی لاگت بنا دیتی ہے، اس لیے انہیں بیچتے وقت یہ واپس ملتا ہے۔',
        ]),
        ('یہ دیکھ لیں', [
            'ریکارڈ تاریخ پر یا کسی مدت کے آخری دن کی خریداری یا فروخت یہاں مدت کے اندر گنی گئی ہے؛ ایکٹ یہ نہیں بتاتا کہ دن کیسے گنے جائیں، اس لیے ایک دن کا فاصلہ شک دور کرتا ہے۔ لاگت سب بونس شیئر یا یونٹ پر برابر بانٹی گئی ہے۔',
            'ڈیویڈنڈ اور میوچوئل فنڈ کی آمدنی پر عام طور پر آپ کے ہاتھ میں ٹیکس لگتا ہے؛ تب دفعہ 175(8) لاگو نہیں ہوتی۔ 1 اپریل 2026 سے پہلے کی فروخت کے لیے انکم ٹیکس ایکٹ، 1961 کی دفعہ 94(7) اور (8) میں ملتے جلتے قواعد تھے۔',
        ]),
    ])

W = {}

E = {
    'What you bought and sold':
        'آپ نے کیا خریدا اور بیچا',
    'What came on the record date?':
        'ریکارڈ تاریخ پر کیا ملا؟',
    'A dividend or income':
        'ڈیویڈنڈ یا آمدنی',
    'Bonus shares or units':
        'بونس شیئر یا یونٹ',
    'What did you buy?':
        'آپ نے کیا خریدا؟',
    'Shares or other securities':
        'شیئر یا دوسری سیکیورٹیز',
    'Units':
        'یونٹ',
    'Units: of a mutual fund, a REIT or InvIT, or an AIF':
        'یونٹ: میوچوئل فنڈ، REIT یا InvIT، یا AIF کے',
    'Date you bought':
        'خریدنے کی تاریخ',
    'Record date':
        'ریکارڈ تاریخ',
    'The date the company or fund fixed for the dividend, income or bonus':
        'وہ تاریخ جو کمپنی یا فنڈ نے ڈیویڈنڈ، آمدنی یا بونس کے لیے طے کی',
    'Date you sold':
        'بیچنے کی تاریخ',
    'Leave it blank to see what happens if you sell today.':
        'خالی چھوڑیں تو دکھے گا کہ آج بیچیں تو کیا ہوگا۔',
    'The amounts':
        'رقمیں',
    'Loss on the sale':
        'فروخت پر نقصان',
    'What you paid for the shares or units you sold, minus what you got for them':
        'بیچے گئے شیئر یا یونٹ کے لیے آپ نے جو دیا، اس میں سے فروخت پر ملی رقم گھٹا کر',
    'Dividend or income received on them':
        'ان پر ملا ڈیویڈنڈ یا آمدنی',
    'Dividend: what was paid on the shares or units you sold':
        'ڈیویڈنڈ: بیچے گئے شیئر یا یونٹ پر جو ادا ہوا',
    'Was that dividend or income exempt from tax for you?':
        'کیا وہ ڈیویڈنڈ یا آمدنی آپ کے لیے ٹیکس سے مستثنیٰ تھی؟',
    'No, it is taxed':
        'نہیں، اس پر ٹیکس لگتا ہے',
    'Yes, it is exempt':
        'ہاں، مستثنیٰ ہے',
    'Dividends and mutual fund income are usually added to your income and taxed':
        'ڈیویڈنڈ اور میوچوئل فنڈ کی آمدنی عام طور پر آپ کی آمدنی میں جڑتی ہے اور اس پر ٹیکس لگتا ہے',
    'Bonus shares or units you still hold on the sale day':
        'فروخت کے دن آپ کے پاس باقی بونس شیئر یا یونٹ',
    'Bonus: how many of the free ones you kept':
        'بونس: مفت ملے ہوؤں میں سے کتنے آپ نے رکھے',
    'Enter the date you bought, the record date and the date you sold.':
        'خریدنے کی تاریخ، ریکارڈ تاریخ اور بیچنے کی تاریخ درج کریں۔',
    'Is the loss ignored?':
        'کیا نقصان نظرانداز ہوتا ہے؟',
    'Plan your tax-loss harvesting':
        'ٹیکس لاس ہارویسٹنگ کا منصوبہ بنائیں',
    'Tax on your dividends':
        'آپ کے ڈیویڈنڈ پر ٹیکس',
    'The rules did not load. Reload the page.':
        'قواعد لوڈ نہیں ہوئے۔ صفحہ دوبارہ کھولیں۔',
    'The sale date is before the date you bought.':
        'بیچنے کی تاریخ خریدنے کی تاریخ سے پہلے کی ہے۔',
    'The amount can’t be below zero.':
        'رقم صفر سے کم نہیں ہو سکتی۔',
    'Enter your loss on the sale.':
        'فروخت پر اپنا نقصان درج کریں۔',
    'No sale date entered, so today’s date is used.':
        'بیچنے کی تاریخ درج نہیں کی، اس لیے آج کی تاریخ لی گئی ہے۔',
    'You bought after the record date, so this record date does not touch the sale.':
        'آپ نے ریکارڈ تاریخ کے بعد خریدا، اس لیے یہ ریکارڈ تاریخ اس فروخت پر اثر نہیں ڈالتی۔',
    'You sold before the record date.':
        'آپ نے ریکارڈ تاریخ سے پہلے بیچا۔',
    'The dividend or income is taxed in your hands, so section 175(8) does not apply.':
        'ڈیویڈنڈ یا آمدنی پر آپ کے ہاتھ میں ٹیکس لگتا ہے، اس لیے دفعہ 175(8) لاگو نہیں ہوتی۔',
    'No dividend or income was received on these, so nothing is ignored.':
        'ان پر کوئی ڈیویڈنڈ یا آمدنی نہیں ملی، اس لیے کچھ بھی نظرانداز نہیں ہوتا۔',
    'You no longer hold any of the bonus shares or units, so section 175(9) does not apply.':
        'آپ کے پاس اب کوئی بونس شیئر یا یونٹ نہیں بچا، اس لیے دفعہ 175(9) لاگو نہیں ہوتی۔',
    'Exempt dividend or income':
        'مستثنیٰ ڈیویڈنڈ یا آمدنی',
    'Dividend or income (taxed)':
        'ڈیویڈنڈ یا آمدنی (قابلِ ٹیکس)',
    'Loss ignored':
        'نظرانداز نقصان',
    'Loss you can still set off':
        'نقصان جسے آپ اب بھی سیٹ آف (set off) کر سکتے ہیں',
    'Cost of the bonus shares or units you hold':
        'آپ کے پاس موجود بونس شیئر یا یونٹ کی لاگت',
    'Cost per bonus share or unit':
        'ہر بونس شیئر یا یونٹ کی لاگت',
    'Buying window':
        'خریداری کی مدت',
    'Selling window':
        'فروخت کی مدت',
    'Safe to sell from':
        'اس تاریخ سے بیچنا محفوظ',
    'Section 175(9) applies: the whole loss is ignored and becomes the cost of your bonus shares or units.':
        'دفعہ 175(9) لاگو ہوتی ہے: پورا نقصان نظرانداز ہوتا ہے اور آپ کے بونس شیئر یا یونٹ کی لاگت بن جاتا ہے۔',
    'Section 175(8) applies: the loss is ignored up to the exempt dividend or income.':
        'دفعہ 175(8) لاگو ہوتی ہے: مستثنیٰ ڈیویڈنڈ یا آمدنی کی رقم تک نقصان نظرانداز ہوتا ہے۔',
    'Only the part of the loss up to the exempt dividend or income is ignored; the rest counts as a capital loss.':
        'نقصان کا صرف وہ حصہ نظرانداز ہوتا ہے جو مستثنیٰ ڈیویڈنڈ یا آمدنی تک ہے؛ باقی سرمایہ جاتی نقصان کے طور پر گنا جاتا ہے۔',
    'When you sell the bonus shares or units, this cost is set against the sale price, so the ignored loss comes back then.':
        'جب آپ بونس شیئر یا یونٹ بیچیں گے، یہ لاگت فروخت کی قیمت سے گھٹے گی، اس لیے نظرانداز نقصان تب واپس ملتا ہے۔',
    'The Act does not say how the cost is split over the bonus shares or units; it is spread evenly here.':
        'ایکٹ یہ نہیں بتاتا کہ لاگت بونس شیئر یا یونٹ پر کیسے بانٹی جائے؛ یہاں اسے برابر بانٹا گیا ہے۔',
    'A purchase or sale on the record date, or on the last day of a window, is counted as inside the window here; the Act does not say how the days are counted.':
        'ریکارڈ تاریخ پر، یا کسی مدت کے آخری دن کی خریداری یا فروخت یہاں مدت کے اندر گنی گئی ہے؛ ایکٹ یہ نہیں بتاتا کہ دن کیسے گنے جائیں۔',
}

P = [
    (r"^Bought on " + D + r", before the buying window that starts on " + D + r"\.$",
     '$1 کو خریدا، خریداری کی مدت سے پہلے، جو $2 کو شروع ہوتی ہے۔'),
    (r"^Sold on " + D + r", after the selling window that ends on " + D + r"\.$",
     '$1 کو بیچا، فروخت کی مدت کے بعد، جو $2 کو ختم ہوتی ہے۔'),
    (r"^Your loss counts: " + EM + A + EM2 + r"$",
     'آپ کا نقصان گنا جاتا ہے: $1$2$3'),
    (r"^Loss ignored: " + EM + A + EM2 + r"$",
     'نظرانداز نقصان: $1$2$3'),
    (r"^Booking this loss in tax year (\d{4}-\d{2}) does not work: it is ignored\. A sale from " + D + r" is outside the rule, in tax year (\d{4}-\d{2})\.$",
     'ٹیکس سال $1 میں یہ نقصان بُک کرنے سے کام نہیں بنتا: یہ نظرانداز ہوتا ہے۔ $2 سے فروخت قاعدے سے باہر ہے، ٹیکس سال $3 میں۔'),
    (r"^A sale from " + D + r" is outside the rule and still falls in tax year (\d{4}-\d{2})\.$",
     '$1 سے فروخت قاعدے سے باہر ہے اور پھر بھی ٹیکس سال $2 میں ہی آتی ہے۔'),
    (r"^For a sale before " + D + r", section 94\(7\) and \(8\) of the Income-tax Act, (\d{4}) had similar rules\.$",
     '$1 سے پہلے کی فروخت کے لیے انکم ٹیکس ایکٹ، $2 کی دفعہ 94(7) اور (8) میں ملتے جلتے قواعد تھے۔'),
    (r"^" + D + r" to " + D + r"$",
     '$1 سے $2 تک'),
    (r"^Buying window: " + D + r" to " + D + r"$",
     'خریداری کی مدت: $1 سے $2 تک'),
    (r"^Selling window: " + D + r" to " + D + r"$",
     'فروخت کی مدت: $1 سے $2 تک'),
    (r"^Safe to sell from: " + D + r"$",
     'اس تاریخ سے بیچنا محفوظ: $1'),
]
