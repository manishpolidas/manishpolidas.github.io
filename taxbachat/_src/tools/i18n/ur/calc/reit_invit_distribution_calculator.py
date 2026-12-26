"""Urdu page ur/reit-invit-distribution-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/reit_invit.py (the form and the page; the TDS rate of section 393(1), Table Sl. 4(ii),
in RULES, read here too), static/t/reit-invit.js (the results). Generated for round 64 from one table of
translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE
from tools.reit_invit import RULES

# The TDS rate, from the English page's data (section 393(1), Table Sl. 4(ii) of the Income-tax Act, 2025).
_F = dict(T=RULES["tds"])

PAGE = dict(
    name='REIT اور InvIT کی ادائیگی پر ٹیکس',
    title='REIT اور InvIT ادائیگی ٹیکس کیلکولیٹر: قابلِ ٹیکس، چھوٹ والا حصہ اور نئی لاگت، اردو میں' + " | " + C.SITE_NAME,
    desc='REIT یا InvIT کی ادائیگی کو سود، ڈیویڈنڈ، کرائے اور واپسی میں بانٹیں: کس پر ٹیکس ہے، کیا چھوٹ والا ہے، TDS اور ہر یونٹ کی نئی لاگت دیکھیں۔',
    blurb='REIT یا InvIT کی ادائیگی بانٹیں: قابلِ ٹیکس حصہ، چھوٹ والا حصہ، TDS اور ہر یونٹ کی نئی لاگت۔',
    h1='REIT اور InvIT کی ادائیگی: کس پر ٹیکس ہے اور کس پر نہیں',
    lede='REIT یا InvIT آپ کو حصوں میں پیسہ دیتا ہے: سود، ڈیویڈنڈ، کرایہ اور قرض کی واپسی۔ ہر حصہ وہی نوعیت رکھتا ہے جو ٹرسٹ میں تھی، اس لیے کچھ پر ٹیکس لگتا ہے اور کچھ پر نہیں۔ ٹرسٹ کے اسٹیٹمنٹ سے حصے درج کریں اور قابلِ ٹیکس اور چھوٹ والی رقم، TDS، اضافی ٹیکس اور ہر یونٹ کی نئی لاگت دیکھیں۔',
    small='ہر حصہ وہی نوعیت رکھتا ہے جو ٹرسٹ میں تھی (انکم ٹیکس ایکٹ، 2025 کی دفعہ 223(1))۔ قابلِ ٹیکس حصے دیگر ذرائع سے آمدنی ہیں، آپ کی سلیب شرح پر؛ اضافی ٹیکس ان کے ساتھ اور ان کے بغیر سال کے ٹیکس کا فرق ہے، سیس سمیت۔ مقیم کے لیے، 2026-27 کی شرحوں پر۔' + " " + SHORT,
    secs=[
        ('حساب کیسے ہوتا ہے', [
            'ادائیگی کا ہر حصہ وہی نوعیت رکھتا ہے جو ٹرسٹ میں تھی (انکم ٹیکس ایکٹ، 2025 کی دفعہ 223(1))۔ ٹرسٹ کو اپنی پروجیکٹ کمپنیوں سے ملا سود، REIT کو براہِ راست اپنی جائیداد سے ملا کرایہ، اور دفعہ 200 کی کم شرح چننے والی کمپنی کا ڈیویڈنڈ آپ کی سلیب شرح پر قابلِ ٹیکس ہیں۔ باقی چھوٹ والا ہے (Schedule V, Sl. 5)۔',
            'قرض یا سرمائے کی واپسی شروع میں آمدنی نہیں: وہ ہر یونٹ کی آپ کی لاگت سے گھٹتی ہے (دفعہ 72(4))۔ جب یونٹ جاری ہونے سے اب تک کی واپسی اس کی اجرا قیمت سے آگے نکل جائے تو اوپر کا حصہ قابلِ ٹیکس ہے: دفعہ 92(2)(k) کی مخصوص رقم A − B − C۔',
            'ٹرسٹ مقیم کے سود، کرائے اور قابلِ ٹیکس ڈیویڈنڈ پر {T}% TDS کاٹتا ہے (دفعہ 393(1)، Table Sl. 4(ii))۔ اضافی ٹیکس قابلِ ٹیکس حصوں کے ساتھ اور ان کے بغیر سال کے آپ کے ٹیکس کا فرق ہے۔'.format(**_F),
        ]),
        ('یہ دیکھ لیں', [
            'ٹرسٹ کے اسٹیٹمنٹ (Form 77) یا اپنے AIS کی تقسیم استعمال کریں؛ یہ صفحہ صرف اس پر قواعد لگاتا ہے۔ اگر جاری ہونے سے اب تک ہر یونٹ پر واپسی معلوم نہیں تو ٹرسٹ سے پوچھیں۔',
            'اگر جس واپسی پر ٹیکس نہیں لگا وہ آپ کی لاگت سے زیادہ ہے تو یہ صفحہ صفر دکھاتا ہے؛ باقی کا کیا ہوتا ہے یہاں طے نہیں۔ یہ صفحہ مقیم افراد کے لیے ہے؛ غیر مقیم پر دوسری شرحیں لگتی ہیں۔',
        ]),
    ])

W = {}

E = {
    'This year’s payouts, for all your units':
        'اس سال کی ادائیگیاں، آپ کے سب یونٹوں پر',
    'Interest':
        'سود',
    'From the trust’s statement (Form 77) or your AIS':
        'ٹرسٹ کے اسٹیٹمنٹ (Form 77) یا آپ کے AIS سے',
    'Dividend':
        'ڈیویڈنڈ (dividend)',
    'Did the company paying the dividend choose the lower tax rate of section 200?':
        'کیا ڈیویڈنڈ دینے والی کمپنی نے دفعہ 200 کی کم ٹیکس شرح چنی ہے؟',
    'The trust’s statement says whether the dividend is taxable or exempt':
        'ڈیویڈنڈ قابلِ ٹیکس ہے یا چھوٹ والا، یہ ٹرسٹ کے اسٹیٹمنٹ میں لکھا ہوتا ہے',
    'Rent':
        'کرایہ',
    'REIT only: rent from property the trust owns directly':
        'صرف REIT: ٹرسٹ کی براہِ راست اپنی جائیداد کا کرایہ',
    'Other income, exempt':
        'دوسری آمدنی، چھوٹ والی',
    'Income the trust has already paid tax on':
        'وہ آمدنی جس پر ٹرسٹ پہلے ہی ٹیکس بھر چکا ہے',
    'Repayment of debt or capital':
        'قرض یا سرمائے کی واپسی',
    'Also called return of capital or capital reduction':
        'اسے سرمائے کی واپسی (return of capital) یا سرمائے میں کمی بھی کہتے ہیں',
    'Your units':
        'آپ کے یونٹ',
    'Number of units':
        'یونٹوں کی تعداد',
    'Issue price per unit':
        'ہر یونٹ کی اجرا قیمت',
    'The price at which the trust first issued the unit (in the offer document)':
        'وہ قیمت جس پر ٹرسٹ نے یونٹ پہلی بار جاری کیا (پیشکش کی دستاویز میں)',
    'Repaid per unit in earlier years':
        'پچھلے برسوں میں ہر یونٹ پر واپسی',
    'Repayments of debt or capital on each unit since it was issued, to you or earlier holders':
        'یونٹ جاری ہونے سے اب تک ہر یونٹ پر قرض یا سرمائے کی واپسی، آپ کو یا پہلے کے مالکوں کو',
    'Taxed per unit in earlier years':
        'پچھلے برسوں میں ہر یونٹ پر ٹیکس لگی رقم',
    'Specified sum on each unit already taxed in an earlier year':
        'ہر یونٹ کی مخصوص رقم (specified sum) جس پر کسی پچھلے سال ٹیکس لگ چکا',
    'Your cost per unit now':
        'اب ہر یونٹ کی آپ کی لاگت',
    'What you paid, less repayments already taken off it':
        'جو آپ نے دیا، اس میں سے پہلے گھٹ چکی واپسی گھٹا کر',
    'Your other income':
        'آپ کی دوسری آمدنی',
    'Other income for the year, after deductions':
        'سال کی دوسری آمدنی، کٹوتیوں کے بعد',
    'Salary after the standard deduction, interest and the rest':
        'اسٹینڈرڈ ڈیڈکشن کے بعد کی تنخواہ، سود اور باقی',
    'Your payout, part by part':
        'آپ کی ادائیگی، حصہ بہ حصہ',
    'Enter the parts of your payout from the trust’s statement.':
        'ٹرسٹ کے اسٹیٹمنٹ سے اپنی ادائیگی کے حصے درج کریں۔',
    'Tax on dividends from companies':
        'کمپنیوں کے ڈیویڈنڈ پر ٹیکس',
    'Short-term or long-term gain when you sell':
        'بیچنے پر منافع قلیل مدتی ہے یا طویل مدتی',
    'The rules did not load. Reload the page.':
        'قواعد لوڈ نہیں ہوئے۔ صفحہ دوبارہ کھولیں۔',
    'The amount can’t be below zero.':
        'رقم صفر سے کم نہیں ہو سکتی۔',
    'Enter the number of units you hold.':
        'آپ کے پاس کتنے یونٹ ہیں، درج کریں۔',
    'Enter the issue price per unit.':
        'ہر یونٹ کی اجرا قیمت درج کریں۔',
    'Dividend, taxable':
        'ڈیویڈنڈ، قابلِ ٹیکس',
    'Dividend, exempt':
        'ڈیویڈنڈ، چھوٹ والا',
    'Repayment taxed as specified sum':
        'مخصوص رقم (specified sum) کے طور پر قابلِ ٹیکس واپسی',
    'Repayment that cuts your cost':
        'واپسی جو آپ کی لاگت گھٹاتی ہے',
    'Taxable in your hands':
        'آپ کے ہاتھ میں قابلِ ٹیکس',
    'Exempt':
        'چھوٹ والا',
    'TDS by the trust':
        'ٹرسٹ کا کاٹا TDS',
    'Extra tax, new regime':
        'اضافی ٹیکس، نیا نظام',
    'Extra tax, old regime':
        'اضافی ٹیکس، پرانا نظام',
    'Repaid per unit, earlier years and this year (A)':
        'ہر یونٹ پر واپسی، پچھلے برس اور یہ سال (A)',
    'Issue price per unit (B)':
        'ہر یونٹ کی اجرا قیمت (B)',
    'Taxed per unit in earlier years (C)':
        'پچھلے برسوں میں ہر یونٹ پر ٹیکس لگی رقم (C)',
    'Specified sum per unit (A − B − C)':
        'ہر یونٹ کی مخصوص رقم (A − B − C)',
    'Cost per unit, before':
        'ہر یونٹ کی لاگت، پہلے',
    'Cost per unit, after':
        'ہر یونٹ کی لاگت، بعد میں',
    'Tax for the year':
        'سال کا ٹیکس',
    'Without the payout':
        'ادائیگی کے بغیر',
    'With the payout':
        'ادائیگی کے ساتھ',
    'Extra tax':
        'اضافی ٹیکس',
    'The repayment not taxed is more than your cost, so the new cost is shown as nil. How the rest is treated is not settled on this site.':
        'جس واپسی پر ٹیکس نہیں لگا وہ آپ کی لاگت سے زیادہ ہے، اس لیے نئی لاگت صفر دکھائی گئی ہے۔ باقی رقم کا کیا ہوتا ہے، یہ اس سائٹ پر طے نہیں ہے۔',
    'Enter your cost per unit to see the new cost.':
        'نئی لاگت دیکھنے کے لیے ہر یونٹ کی اپنی لاگت درج کریں۔',
    'The dividend is exempt because the company did not choose section 200. No TDS is deducted on it.':
        'ڈیویڈنڈ چھوٹ والا ہے کیونکہ کمپنی نے دفعہ 200 نہیں چنی۔ اس پر TDS نہیں کٹتا۔',
    'The dividend is taxed because the company chose section 200.':
        'ڈیویڈنڈ پر ٹیکس لگتا ہے کیونکہ کمپنی نے دفعہ 200 چنی ہے۔',
    'Repayments on each unit are still within its issue price, so none of this year’s repayment is taxed. It comes off your cost instead.':
        'ہر یونٹ پر واپسی ابھی اس کی اجرا قیمت کے اندر ہے، اس لیے اس سال کی واپسی پر ٹیکس نہیں لگتا۔ وہ آپ کی لاگت سے گھٹتی ہے۔',
    'Repayments on each unit have passed its issue price. The part above it is taxed as income from other sources (section 92(2)(k)); the Act’s TDS table has no row for it.':
        'ہر یونٹ پر واپسی اس کی اجرا قیمت سے آگے نکل گئی ہے۔ اس سے اوپر کا حصہ دیگر ذرائع سے آمدنی کے طور پر قابلِ ٹیکس ہے (دفعہ 92(2)(k))؛ ایکٹ کی TDS جدول میں اس کی کوئی سطر نہیں۔',
}

P = [
    (r"^Taxable in your hands: " + EM + A + EM2 + r"$",
     'آپ کے ہاتھ میں قابلِ ٹیکس: $1$2$3'),
    (r"^Exempt: " + A + r"\. Cuts your cost: " + A + r"\.$",
     'چھوٹ والا: $1۔ آپ کی لاگت گھٹتی ہے: $2۔'),
    (r"^Exempt: " + A + r"\.$",
     'چھوٹ والا: $1۔'),
    (r"^TDS at " + RATE + r" on interest, rent and taxable dividend \(section 393\(1\), Table Sl\. 4\(ii\)\), for a resident\. Claim it in your return\.$",
     'سود، کرائے اور قابلِ ٹیکس ڈیویڈنڈ پر $1 TDS (دفعہ 393(1)، Table Sl. 4(ii))، مقیم کے لیے۔ اسے اپنے ریٹرن میں کلیم کریں۔'),
]
