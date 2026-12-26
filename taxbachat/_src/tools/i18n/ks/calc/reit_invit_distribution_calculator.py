"""Kashmiri page ks/reit-invit-distribution-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name='REIT تہٕ InvIT ادائیگی پؠٹھ ٹیکس',
    title='REIT تہٕ InvIT ادائیگی ٹیکس کیلکولیٹر: ٹیکس لایق، چھوٗٹ وول حصہٕ تہٕ نوٚو لاگت، کٲشرِس منٛز' + " | " + C.SITE_NAME,
    desc='REIT یا InvIT ہٕنٛز ادائیگی بٲگرِو سوٗد، ڈِوِڈینڈ، کرایہٕ تہٕ واپسی منٛز: کَتھ پؠٹھ ٹیکس، کیاہ چھوٗٹ وول، TDS تہٕ پرٛتھ یونِٹُک نوٚو لاگت وُچھِو۔',
    blurb='REIT یا InvIT ہٕنٛز ادائیگی بٲگرِو: ٹیکس لایق حصہٕ، چھوٗٹ وول حصہٕ، TDS تہٕ پرٛتھ یونِٹُک نوٚو لاگت۔',
    h1='REIT تہٕ InvIT ادائیگی: کَتھ پؠٹھ چھُ ٹیکس تہٕ کَتھ پؠٹھ نہٕ',
    lede='REIT یا InvIT چھُ تۄہہِ حصن منٛز پونسہٕ دِوان: سوٗد، ڈِوِڈینڈ، کرایہٕ تہٕ قرضُک واپسی۔ پرٛتھ حصہٕ چھُ تٕسٕے نوعیت تھاوان یۄس ٹرسٹس منٛز ٲس، امہِ موجوب چھُ کینٛہن پؠٹھ ٹیکس تہٕ کینٛہن پؠٹھ نہٕ۔ ٹرسٹکِس سٹیٹمنٹس منٛزٕ حصہٕ دِیِو تہٕ وُچھِو ٹیکس لایق تہٕ چھوٗٹ واجنۍ رقم، TDS، اِضٲفی ٹیکس تہٕ پرٛتھ یونِٹُک نوٚو لاگت۔',
    small='پرٛتھ حصہٕ چھُ تٕسٕے نوعیت تھاوان یۄس ٹرسٹس منٛز ٲس (انکم ٹیکس ایکٹ، 2025 ہُنٛد سیکشن 223(1))۔ ٹیکس لایق حصہٕ چھِ بیٚین ذٔریعو پؠٹھٕ آمدنی، تُہٕنٛدِ سلیب شرحِ پؠٹھ؛ اِضٲفی ٹیکس چھُ یِمن سٟتۍ تہٕ یِمن بغٲر ؤریٕکِس ٹیکسس منٛز فرق، سیس سٟتۍ۔ رہائشی خٲطرٕ، 2026-27 ہٕنٛدین شرحن پؠٹھ۔' + " " + SHORT,
    secs=[
        ('حساب کِتھہٕ کٔنۍ چھُ گژھان', [
            'ادائیگی ہُنٛد پرٛتھ حصہٕ چھُ تٕسٕے نوعیت تھاوان یۄس ٹرسٹس منٛز ٲس (انکم ٹیکس ایکٹ، 2025 ہُنٛد سیکشن 223(1))۔ ٹرسٹس پننین پروجیکٹ کمپنین نِشہِ میلمُت سوٗد، REIT س سیٚدِس پننِس جایدادِ پؠٹھٕ میلمُت کرایہٕ، تہٕ سیکشن 200 ہٕنٛز کم شرح ژارن وٲلۍ کمپنی ہُنٛد ڈِوِڈینڈ چھِ تُہٕنٛدِ سلیب شرحِ پؠٹھ ٹیکس لایق۔ باقی چھُ چھوٗٹ وول (Schedule V, Sl. 5)۔',
            'قرضُک یا سرمایُک واپسی چھُنہٕ گۄڈٕ آمدنی: سُہ چھُ پرٛتھ یونِٹٕکِس تُہٕنٛدِس لاگتس منٛزٕ کم گژھان (سیکشن 72(4))۔ ییلہِ یونِٹ جٲری گژھنہٕ پؠٹھہٕ واپسی امہِ کِس اجرا قیمتہٕ کھوتہٕ برونٛہہ گژھہِ، تیٚلہِ چھُ ہیٚوٚر حصہٕ ٹیکس لایق: سیکشن 92(2)(k) ہٕنٛز مخصوص رقم A − B − C۔',
            'ٹرسٹ چھُ رہائشی سٕنٛدِس سوٗدس، کرایس تہٕ ٹیکس لایق ڈِوِڈینڈس پؠٹھ {T}% TDS ژٹان (سیکشن 393(1)، Table Sl. 4(ii))۔ اِضٲفی ٹیکس چھُ ٹیکس لایق حصن سٟتۍ تہٕ بغٲر ؤریٕکِس تُہٕنٛدِس ٹیکسس منٛز فرق۔'.format(**_F),
        ]),
        ('یہِ وُچھِو', [
            'ٹرسٹکِس سٹیٹمنٹس (Form 77) یا پننِس AIS ہٕنٛز بٲگرٕ وَرتٲوِو؛ یہِ صفحہٕ چھُ صرف تتھ پؠٹھ قاعدٕ لاگو کران۔ اگر جٲری گژھنہٕ پؠٹھہٕ پرٛتھ یونِٹس پؠٹھ واپسی معلوم چھُنہٕ، تیٚلہِ پرٛژھِو ٹرسٹس۔',
            'اگر یتھ واپسی پؠٹھ ٹیکس لوٚگ نہٕ سُہ تُہٕنٛدِس لاگتس کھوتہٕ زیادٕ آسہِ، تیٚلہِ چھُ یہِ صفحہٕ صِفر ہاوان؛ باقی ہُنٛد کیاہ چھُ گژھان، یہِ چھُنہٕ یتہِ طے۔ یہِ صفحہٕ چھُ رہائشین خٲطرٕ؛ غٲر رہائشی پؠٹھ چھےٚ بیٚیہِ شرحہٕ لگان۔',
        ]),
    ])

W = {}

E = {
    'This year’s payouts, for all your units':
        'یَمہِ ؤریُک ادائیگی، تُہٕنٛدِس سارِنٕے یونِٹن پؠٹھ',
    'Interest':
        'سوٗد',
    'From the trust’s statement (Form 77) or your AIS':
        'ٹرسٹُک سٹیٹمنٹ (Form 77) یا تُہٕنٛدِ AIS پؠٹھٕ',
    'Dividend':
        'ڈِوِڈینڈ (dividend)',
    'Did the company paying the dividend choose the lower tax rate of section 200?':
        'کیا ڈِوِڈینڈ دِنہٕ وٲلۍ کمپنی چھا سیکشن 200 ہٕنٛز کم ٹیکس شرح ژٲرمٕژ؟',
    'The trust’s statement says whether the dividend is taxable or exempt':
        'ڈِوِڈینڈ چھا ٹیکس لایق کِنہٕ چھوٗٹ وول، یہِ چھُ ٹرسٹکِس سٹیٹمنٹس منٛز لیوکھمُت آسان',
    'Rent':
        'کرایہٕ',
    'REIT only: rent from property the trust owns directly':
        'صرف REIT: ٹرسٹکِس سیٚدِس پننِس جایدادِ ہُنٛد کرایہٕ',
    'Other income, exempt':
        'بیٚیہِ آمدنی، چھوٗٹ واجنۍ',
    'Income the trust has already paid tax on':
        'سُہ آمدنی یتھ پؠٹھ ٹرسٹن گۄڈٕے ٹیکس بوٚرمُت چھُ',
    'Repayment of debt or capital':
        'قرضُک یا سرمایُک واپسی',
    'Also called return of capital or capital reduction':
        'امہِ چھِ سرمایُک واپسی (return of capital) یا سرمایس منٛز کمی تہِ وَنان',
    'Your units':
        'تُہٕنٛدۍ یونِٹ',
    'Number of units':
        'یونِٹن ہُنٛد تعداد',
    'Issue price per unit':
        'پرٛتھ یونِٹُک اجرا قیمت',
    'The price at which the trust first issued the unit (in the offer document)':
        'سُہ قیمت یتھ پؠٹھ ٹرسٹن یونِٹ گۄڈنِچ لٹہِ جٲری کوٚر (پیشکش دستاویزس منٛز)',
    'Repaid per unit in earlier years':
        'گُزرمٕتین ؤرین منٛز پرٛتھ یونِٹس پؠٹھ واپسی',
    'Repayments of debt or capital on each unit since it was issued, to you or earlier holders':
        'یونِٹ جٲری گژھنہٕ پؠٹھہٕ وۄنہِ تام پرٛتھ یونِٹس پؠٹھ قرضُک یا سرمایُک واپسی، تۄہہِ یا گۄڈنِکین مالکن',
    'Taxed per unit in earlier years':
        'گُزرمٕتین ؤرین منٛز پرٛتھ یونِٹس پؠٹھ ٹیکس لَگمٕژ رقم',
    'Specified sum on each unit already taxed in an earlier year':
        'پرٛتھ یونِٹٕچ مخصوص رقم (specified sum) یتھ پؠٹھ کُنہِ گُزرمٕتِس ؤریس ٹیکس لوٚگمُت چھُ',
    'Your cost per unit now':
        'وۄنہِ پرٛتھ یونِٹُک تُہٕنٛد لاگت',
    'What you paid, less repayments already taken off it':
        'یُس تۄہیہِ دیُت، تمہِ منٛزٕ گۄڈٕے کم گٔمٕژ واپسی کٔڑِتھ',
    'Your other income':
        'تُہٕنٛز بیٚیہِ آمدنی',
    'Other income for the year, after deductions':
        'ؤریُک بیٚیہِ آمدنی، کٹوتیو پتہٕ',
    'Salary after the standard deduction, interest and the rest':
        'سٹینڈرڈ ڈیڈکشنہٕ پتہٕ تنخواہ، سوٗد تہٕ باقی',
    'Your payout, part by part':
        'تُہٕنٛز ادائیگی، حصہٕ حصہٕ',
    'Enter the parts of your payout from the trust’s statement.':
        'ٹرسٹکِس سٹیٹمنٹس منٛزٕ پننِس ادائیگی ہٕنٛد حصہٕ دِیِو۔',
    'Tax on dividends from companies':
        'کمپنین ہٕندِس ڈِوِڈینڈس پؠٹھ ٹیکس',
    'Short-term or long-term gain when you sell':
        'کٔنِتھ منافع چھا کم مُدتُک کِنہٕ زیٛٹھ مُدتُک',
    'The rules did not load. Reload the page.':
        'قاعدٕ آے نہٕ لوڈ۔ صفحہٕ کھولِو دوبارٕ۔',
    'The amount can’t be below zero.':
        'رقم ہیٚکہِ نہٕ صِفرٕ کھوتہٕ کم آسِتھ۔',
    'Enter the number of units you hold.':
        'تۄہہِ نِش کوتاہ یونِٹ چھِ، تہِ دِیِو۔',
    'Enter the issue price per unit.':
        'پرٛتھ یونِٹُک اجرا قیمت دِیِو۔',
    'Dividend, taxable':
        'ڈِوِڈینڈ، ٹیکس لایق',
    'Dividend, exempt':
        'ڈِوِڈینڈ، چھوٗٹ وول',
    'Repayment taxed as specified sum':
        'مخصوص رقم (specified sum) بٔنِتھ ٹیکس لایق واپسی',
    'Repayment that cuts your cost':
        'واپسی یُس تُہٕنٛد لاگت کم چھُ کران',
    'Taxable in your hands':
        'تُہٕنٛدِس اَتھس منٛز ٹیکس لایق',
    'Exempt':
        'چھوٗٹ وول',
    'TDS by the trust':
        'ٹرسٹن ژٔٹمُت TDS',
    'Extra tax, new regime':
        'اِضٲفی ٹیکس، نوٚو نظام',
    'Extra tax, old regime':
        'اِضٲفی ٹیکس، پرون نظام',
    'Repaid per unit, earlier years and this year (A)':
        'پرٛتھ یونِٹس پؠٹھ واپسی، گُزرمٕتۍ ؤری تہٕ یہِ ؤری (A)',
    'Issue price per unit (B)':
        'پرٛتھ یونِٹُک اجرا قیمت (B)',
    'Taxed per unit in earlier years (C)':
        'گُزرمٕتین ؤرین منٛز پرٛتھ یونِٹس پؠٹھ ٹیکس لَگمٕژ رقم (C)',
    'Specified sum per unit (A − B − C)':
        'پرٛتھ یونِٹٕچ مخصوص رقم (A − B − C)',
    'Cost per unit, before':
        'پرٛتھ یونِٹُک لاگت، گۄڈٕ',
    'Cost per unit, after':
        'پرٛتھ یونِٹُک لاگت، پتہٕ',
    'Tax for the year':
        'ؤرِیس ٹیکس',
    'Without the payout':
        'ادائیگی بغٲر',
    'With the payout':
        'ادائیگی سٟتۍ',
    'Extra tax':
        'اِضٲفی ٹیکس',
    'The repayment not taxed is more than your cost, so the new cost is shown as nil. How the rest is treated is not settled on this site.':
        'یتھ واپسی پؠٹھ ٹیکس لوٚگ نہٕ، سُہ چھُ تُہٕنٛدِس لاگتس کھوتہٕ زیادٕ، امہِ موجوب چھُ نوٚو لاگت صِفر ہاونہٕ آمُت۔ باقی رقمہِ ہُنٛد کیاہ چھُ گژھان، یہِ چھُنہٕ یَتھ سائٹس پؠٹھ طے۔',
    'Enter your cost per unit to see the new cost.':
        'نوٚو لاگت وُچھنہٕ خٲطرٕ پرٛتھ یونِٹُک پنُن لاگت دِیِو۔',
    'The dividend is exempt because the company did not choose section 200. No TDS is deducted on it.':
        'ڈِوِڈینڈ چھُ چھوٗٹ وول کیازِ کمپنی ہن ژٲر نہٕ سیکشن 200۔ امہِ پؠٹھ چھُنہٕ TDS ژٔٹِتھ گژھان۔',
    'The dividend is taxed because the company chose section 200.':
        'ڈِوِڈینڈس پؠٹھ چھُ ٹیکس لگان کیازِ کمپنی ہن ژٲر سیکشن 200۔',
    'Repayments on each unit are still within its issue price, so none of this year’s repayment is taxed. It comes off your cost instead.':
        'پرٛتھ یونِٹس پؠٹھ واپسی چھےٚ وۄنہِ تہِ امہِ کِس اجرا قیمتس اَندر، امہِ موجوب چھُنہٕ یَمہِ ؤریٕچ واپسی پؠٹھ ٹیکس۔ سُہ چھُ تُہٕنٛدِس لاگتس منٛزٕ کم گژھان۔',
    'Repayments on each unit have passed its issue price. The part above it is taxed as income from other sources (section 92(2)(k)); the Act’s TDS table has no row for it.':
        'پرٛتھ یونِٹس پؠٹھ واپسی گٔیہِ امہِ کِس اجرا قیمتہٕ کھوتہٕ برونٛہہ۔ تمہِ کھوتہٕ ہیٚوٚر حصہٕ چھُ بیٚین ذٔریعو پؠٹھٕ آمدنی بٔنِتھ ٹیکس لایق (سیکشن 92(2)(k))؛ ایکٹٕچ TDS جدولس منٛز چھُنہٕ امہِ خٲطرٕ کانٛہہ قطار۔',
}

P = [
    (r"^Taxable in your hands: " + EM + A + EM2 + r"$",
     'تُہٕنٛدِس اَتھس منٛز ٹیکس لایق: $1$2$3'),
    (r"^Exempt: " + A + r"\. Cuts your cost: " + A + r"\.$",
     'چھوٗٹ وول: $1۔ تُہٕنٛد لاگت چھُ کم گژھان: $2۔'),
    (r"^Exempt: " + A + r"\.$",
     'چھوٗٹ وول: $1۔'),
    (r"^TDS at " + RATE + r" on interest, rent and taxable dividend \(section 393\(1\), Table Sl\. 4\(ii\)\), for a resident\. Claim it in your return\.$",
     'سوٗد، کرایہٕ تہٕ ٹیکس لایق ڈِوِڈینڈس پؠٹھ $1 TDS (سیکشن 393(1)، Table Sl. 4(ii))، رہائشی خٲطرٕ۔ یہِ کٔرِو پننِس ریٹرنس منٛز کلیم۔'),
]
