"""Urdu page ur/lock-in-break-tax-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/lock_in_break.py (the form and the page; the periods of Schedule XV and sections 82
and 86 in RULES, read here too), static/t/lock-in-break.js (the results). Generated for round 64 from one table of
translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, Q, RATE
from tools.lock_in_break import RULES

# The periods, from the English page's data: house 5 years, life policy 2, ULIP 5, shares 3, deposits 5, new house 3.
_F = dict(H=RULES["house"], L=RULES["life"], U=RULES["ulip"], S=RULES["shares"], D=RULES["scss"], G=RULES["cg82"])

PAGE = dict(
    name='لاک اِن توڑنے پر ٹیکس',
    title='جلدی بیچا یا بند کیا؟ لاک اِن توڑنے پر ٹیکس (Schedule XV)، اردو میں' + " | " + C.SITE_NAME,
    desc='گھر {H} سال کے اندر بیچا، پالیسی بند کی، SCSS یا ڈاک خانے کی جمع جلدی توڑی؟ آمدنی میں دوبارہ جڑنے والی کٹوتی، اضافی ٹیکس اور محفوظ تاریخ دیکھیں۔'.format(**_F),
    blurb='گھر، پالیسی یا جمع جلدی توڑی؟ کتنا دوبارہ ٹیکس میں آتا ہے، اضافی ٹیکس اور محفوظ تاریخ دیکھیں۔',
    h1='جلدی بیچا یا بند کیا؟ کیا دوبارہ ٹیکس میں آتا ہے',
    lede='پرانے نظام کی کچھ ٹیکس بچتیں شرطوں کے ساتھ آتی ہیں: گھر بہت جلدی بیچیں، پالیسی بند کریں یا جمع توڑیں تو لی گئی کٹوتی آمدنی بن کر لوٹ آتی ہے۔ آپ نے کیا کیا وہ چنیں، تاریخیں اور رقمیں درج کریں، اور دیکھیں کتنا دوبارہ جڑتا ہے، ہر نظام میں اضافی ٹیکس، اور کس تاریخ سے یہ محفوظ ہوتا۔',
    small='کٹوتی یا چھوٹ اس ٹیکس سال کی آمدنی بن کر لوٹتی ہے جس میں آپ نے بیچا، بند کیا یا پیسہ نکالا (Schedule XV، پیراگراف 4 اور 5؛ دفعہ 82 اور 86)۔ اضافی ٹیکس اس سال اس رقم کے ساتھ اور اس کے بغیر آپ کے ٹیکس کا فرق ہے، ریبیٹ، سرچارج اور سیس سمیت۔' + " " + SHORT,
    secs=[
        ('حساب کیسے ہوتا ہے', [
            'جو لوٹتا ہے وہ اس ٹیکس سال کی آمدنی ہے جس میں آپ نے بیچا، بند کیا یا پیسہ نکالا (انکم ٹیکس ایکٹ، 2025 کی Schedule XV، پیراگراف 4 اور 5)۔ قبضہ ملنے والے ٹیکس سال کے اختتام سے {H} سال پورے ہونے سے پہلے گھر بیچیں تو اس پر لی گئی دفعہ 123 (پرانی 80C) کی ہر کٹوتی لوٹتی ہے۔'.format(**_F),
            'لائف انشورنس پالیسی: شروع سے {L} سال کے اندر بند (ایک بار کا پریمیم) یا {L} سال کے پریمیم بھرنے سے پہلے۔ UTI یا LIC Mutual Fund کا ULIP: {U} سال کے حصے سے پہلے۔ منظور شدہ eligible issue کے شیئر: {S} سال کے اندر بیچے۔ SCSS یا پانچ سالہ ڈاک خانہ جمع: {D} سال سے پہلے نکالے پیسے پر ٹیکس، پہلے ٹیکس لگا سود گھٹا کر۔ بیمہ کمپنی کی پنشن اسکیم (پرانی 80CCC): جو بھی ملے سب پر ٹیکس۔'.format(**_F),
            'دفعہ 82 یا 86 کی چھوٹ سے خریدا نیا گھر {G} سال کے اندر بیچا: چھوٹ سرمایہ جاتی منافع بن کر لوٹتی ہے۔ اضافی ٹیکس ہر نظام میں اس رقم کے ساتھ اور اس کے بغیر آپ کے ٹیکس کا فرق ہے۔'.format(**_F),
        ]),
        ('یہ دیکھ لیں', [
            'یہ کٹوتیاں صرف پرانے نظام میں ملتی ہیں (دفعہ 202(2))۔ اگر آپ نے کبھی کٹوتی نہیں لی تو کچھ نہیں لوٹتا۔ ایکٹ یہ نہیں کہتا کہ نئے نظام میں یہ رقم چھوٹ جاتی ہے، اس لیے دونوں نظام دکھائے گئے ہیں۔',
            'بیمہ کمپنی کا ULIP، Schedule XV میں لائف انشورنس پالیسی ہے، اس لیے متن {L} سال والے قاعدے کی طرف اشارہ کرتا ہے؛ اپنی بیمہ کمپنی یا ٹیکس ماہر سے پوچھ لیں۔'.format(**_F),
            'گھر بیچنے پر ہوم لون کا سود واپس نہیں لیا جاتا۔ 2026-27 سے پہلے کے ٹیکس سال کے لیے یہی قواعد انکم ٹیکس ایکٹ، 1961 میں تھے۔',
        ]),
    ])

W = {}

E = {
    'What you sold, stopped or withdrew':
        'آپ نے کیا بیچا، بند کیا یا نکالا',
    'What was it?':
        'وہ کیا تھا؟',
    'House bought with a home loan (principal or stamp duty claimed)':
        'ہوم لون سے لیا گھر (اصل رقم یا اسٹامپ ڈیوٹی کی کٹوتی لی)',
    'Life insurance policy, regular premiums':
        'لائف انشورنس پالیسی، باقاعدہ پریمیم',
    'Life insurance policy, single premium':
        'لائف انشورنس پالیسی، ایک بار کا پریمیم',
    'ULIP of UTI (1971 plan) or LIC Mutual Fund':
        'UTI (1971 اسکیم) یا LIC Mutual Fund کا ULIP',
    'Shares or debentures of an approved eligible issue':
        'منظور شدہ eligible issue کے شیئر یا ڈیبنچر',
    'Senior Citizens’ Savings Scheme deposit':
        'سینئر سٹیزن سیونگز اسکیم (SCSS) کی جمع',
    'Five-year post office time deposit':
        'پانچ سالہ ڈاک خانہ میعادی جمع',
    'Pension plan of LIC or another insurer (old 80CCC)':
        'LIC یا کسی اور بیمہ کمپنی کی پنشن اسکیم (پرانی 80CCC)',
    'New house bought to save tax on a house sale (section 82)':
        'گھر کی فروخت پر ٹیکس بچانے کو خریدا نیا گھر (دفعہ 82)',
    'New house bought to save tax on another sale (section 86)':
        'کسی اور فروخت پر ٹیکس بچانے کو خریدا نیا گھر (دفعہ 86)',
    'Start date':
        'شروع کی تاریخ',
    'House: the day you got possession. Policy, plan or deposit: the day it started. Shares: the day your name was entered in the register. New house: the day you bought or finished building it.':
        'گھر: جس دن قبضہ ملا۔ پالیسی، اسکیم یا جمع: جس دن شروع ہوئی۔ شیئر: جس دن رجسٹر میں آپ کا نام چڑھا۔ نیا گھر: جس دن خریدا یا بن کر مکمل ہوا۔',
    'Date you sold, stopped or withdrew':
        'بیچنے، بند کرنے یا نکالنے کی تاریخ',
    'Leave it blank to see what happens if you do it today.':
        'خالی چھوڑیں تو دکھے گا کہ آج کریں تو کیا ہوگا۔',
    'Years of premiums paid':
        'کتنے سال کے پریمیم بھرے',
    'Life policy with regular premiums, or ULIP: how many years of premiums you have paid':
        'باقاعدہ پریمیم والی لائف انشورنس پالیسی یا ULIP: آپ نے کتنے سال کے پریمیم بھرے ہیں',
    'The money':
        'رقمیں',
    'Deduction or exemption you claimed on it':
        'اس پر لی گئی کٹوتی یا چھوٹ',
    'House, policy, ULIP or shares: the total deduction claimed under section 123 (old 80C) over the years. New house: the capital gain you did not pay tax on.':
        'گھر، پالیسی، ULIP یا شیئر: برسوں میں دفعہ 123 (پرانی 80C) کے تحت لی گئی کل کٹوتی۔ نیا گھر: وہ سرمایہ جاتی منافع جس پر ٹیکس نہیں بھرا۔',
    'Amount you received or withdrew':
        'ملی یا نکالی گئی رقم',
    'Deposit or pension plan: what you got, interest included':
        'جمع یا پنشن اسکیم: جو ملا، سود سمیت',
    'Interest already taxed in earlier years':
        'پچھلے برسوں میں ٹیکس لگا سود',
    'Deposit: interest you showed in earlier returns':
        'جمع: پچھلے ریٹرن میں دکھایا گیا سود',
    'Did you claim the deduction on what you put in?':
        'کیا آپ نے جمع کی گئی رقم پر کٹوتی لی تھی؟',
    'Deposit or pension plan: the old-regime deduction under section 123 (old 80C or 80CCC)':
        'جمع یا پنشن اسکیم: پرانے نظام میں دفعہ 123 (پرانی 80C یا 80CCC) کی کٹوتی',
    'Your other income that year':
        'اس سال آپ کی دوسری آمدنی',
    'What is taxed back':
        'کیا دوبارہ ٹیکس میں آتا ہے',
    'Pick what you sold, stopped or withdrew, and enter its start date.':
        'آپ نے کیا بیچا، بند کیا یا نکالا وہ چنیں، اور اس کی شروع کی تاریخ درج کریں۔',
    'When each tax saver unlocks':
        'ہر ٹیکس بچت کب کھلتی ہے',
    'SCSS interest and tax':
        'SCSS کا سود اور ٹیکس',
    'The rules did not load. Reload the page.':
        'قواعد لوڈ نہیں ہوئے۔ صفحہ دوبارہ کھولیں۔',
    'Enter the start date.':
        'شروع کی تاریخ درج کریں۔',
    'The date you sold, stopped or withdrew is before the start date.':
        'بیچنے، بند کرنے یا نکالنے کی تاریخ شروع کی تاریخ سے پہلے کی ہے۔',
    'Enter the deduction or exemption you claimed on it.':
        'اس پر لی گئی کٹوتی یا چھوٹ درج کریں۔',
    'Enter the amount you received or withdrew.':
        'ملی یا نکالی گئی رقم درج کریں۔',
    'No date entered for the sale or withdrawal, so today’s date is used.':
        'فروخت یا نکاسی کی تاریخ درج نہیں کی، اس لیے آج کی تاریخ لی گئی ہے۔',
    'Amount you received':
        'ملی رقم',
    'Less interest already taxed':
        'گھٹائیں: پہلے ٹیکس لگا سود',
    'Deduction or exemption you claimed':
        'لی گئی کٹوتی یا چھوٹ',
    'Safe date':
        'محفوظ تاریخ',
    'Safe after':
        'محفوظ، اس کے بعد',
    'There is no safe date for this plan: what you get from it, on surrender or as pension, is taxed in the year you get it.':
        'اس اسکیم کی کوئی محفوظ تاریخ نہیں: اس سے جو بھی ملے، سرینڈر پر یا پنشن کے طور پر، اسی سال ٹیکس لگتا ہے جس میں ملا۔',
    'Nothing is taxed back: you claimed no deduction on what you put in.':
        'کچھ دوبارہ ٹیکس میں نہیں آتا: آپ نے جمع کی گئی رقم پر کوئی کٹوتی نہیں لی۔',
    'Nothing is taxed back: the interest already taxed covers the amount.':
        'کچھ دوبارہ ٹیکس میں نہیں آتا: پہلے ٹیکس لگا سود اس رقم کے برابر یا زیادہ ہے۔',
    'Nothing is taxed back: you are past the safe date.':
        'کچھ دوبارہ ٹیکس میں نہیں آتا: آپ محفوظ تاریخ پار کر چکے ہیں۔',
    'The interest is taxed each year as usual; only an early withdrawal is taxed this way.':
        'سود پر ہر سال کی طرح ٹیکس لگتا ہے؛ صرف میعاد سے پہلے نکاسی پر اس طرح ٹیکس لگتا ہے۔',
    'Only the principal and the stamp duty and registration you claimed under section 123 (old 80C) come back. Home-loan interest does not.':
        'صرف اصل رقم اور اسٹامپ ڈیوٹی و رجسٹریشن، جن پر آپ نے دفعہ 123 (پرانی 80C) کے تحت کٹوتی لی، لوٹتے ہیں۔ ہوم لون کا سود نہیں لوٹتا۔',
    'This rule is written for the UTI and LIC Mutual Fund plans. A ULIP from an insurance company is a life insurance policy in the Act: check which rule your plan falls under.':
        'یہ قاعدہ UTI اور LIC Mutual Fund کی اسکیموں کے لیے لکھا ہے۔ بیمہ کمپنی کا ULIP ایکٹ میں لائف انشورنس پالیسی ہے: دیکھ لیں آپ کی اسکیم پر کون سا قاعدہ لگتا ہے۔',
    'The three years run from the day your name is entered in the register of members or debenture-holders.':
        'تین سال اس دن سے گنے جاتے ہیں جس دن ممبران یا ڈیبنچر ہولڈرز کے رجسٹر میں آپ کا نام چڑھا۔',
    'Money paid to a nominee or legal heir on the depositor’s death is not taxed this way, except interest not taxed before.':
        'جمع کرنے والے کی موت پر نامزد یا قانونی وارث کو ملی رقم پر اس طرح ٹیکس نہیں لگتا، سوائے اس سود کے جس پر پہلے ٹیکس نہیں لگا۔',
    'Section 82 takes the exemption off the new house’s cost, so your gain on it goes up by that much. If you sell at a loss, the loss shrinks instead.':
        'دفعہ 82 چھوٹ کی رقم نئے گھر کی لاگت سے گھٹا دیتی ہے، اس لیے اس پر آپ کا منافع اتنا بڑھ جاتا ہے۔ گھاٹے میں بیچیں تو گھاٹا اتنا گھٹ جاتا ہے۔',
    'The Act makes this income of the year you sold, stopped or withdrew. It does not say the new regime leaves it out, so both regimes are shown.':
        'ایکٹ اسے اس سال کی آمدنی مانتا ہے جس میں آپ نے بیچا، بند کیا یا نکالا۔ وہ یہ نہیں کہتا کہ نئے نظام میں یہ چھوٹ جاتی ہے، اس لیے دونوں نظام دکھائے گئے ہیں۔',
    'Added to your capital gains':
        'آپ کے سرمایہ جاتی منافع میں جڑا',
    'Added back to your income':
        'آپ کی آمدنی میں دوبارہ جڑا',
    'Without it':
        'اس کے بغیر',
    'With it':
        'اس کے ساتھ',
}

P = [
    (r"^(\d+) years of premiums$",
     '$1 سال کے پریمیم'),
    (r"^Safe from " + D + r"\.$",
     '$1 سے محفوظ۔'),
    (r"^Safe once premiums for (\d+) years are paid\. Years paid so far: " + Q + r"\.$",
     '$1 سال کے پریمیم بھرنے کے بعد محفوظ۔ اب تک بھرے سال: $2۔'),
    (r"^Added to your capital gains: " + EM + A + EM2 + r"$",
     'آپ کے سرمایہ جاتی منافع میں جڑا: $1$2$3'),
    (r"^Added back to your income: " + EM + A + EM2 + r"$",
     'آپ کی آمدنی میں دوبارہ جڑا: $1$2$3'),
    (r"^Tax year (\d{4}-\d{2})\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     'ٹیکس سال $1۔ اضافی ٹیکس: نئے نظام میں $2، پرانے نظام میں $3۔'),
    (r"^You held the new house for (\d+) months or less, so the gain is short-term and taxed at slab rates\.$",
     'آپ نے نیا گھر $1 مہینے یا اس سے کم رکھا، اس لیے منافع قلیل مدتی ہے اور اس پر سلیب شرحوں سے ٹیکس لگتا ہے۔'),
    (r"^You held the new house for more than (\d+) months, so the gain is long-term, taxed at " + RATE + r"\.$",
     'آپ نے نیا گھر $1 مہینے سے زیادہ رکھا، اس لیے منافع طویل مدتی ہے، $2 پر ٹیکس۔'),
    (r"^Section 86\(7\) taxes the exemption as long-term capital gains of the year you sell the new house, at " + RATE + r"\.$",
     'دفعہ 86(7) چھوٹ کی رقم پر نیا گھر بیچنے والے سال کے طویل مدتی سرمایہ جاتی منافع کے طور پر $1 پر ٹیکس لگاتی ہے۔'),
    (r"^Tax worked out with (\d{4}-\d{2}) rates; the rates for tax year (\d{4}-\d{2}) are not on this site\.$",
     'ٹیکس کا حساب $1 کی شرحوں سے؛ ٹیکس سال $2 کی شرحیں اس سائٹ پر نہیں ہیں۔'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1 سے پہلے کے ٹیکس سال کے لیے یہی قواعد انکم ٹیکس ایکٹ، $2 میں تھے۔'),
    (r"^Safe date: " + D + r"$",
     'محفوظ تاریخ: $1'),
    (r"^Safe after: (\d+) years of premiums$",
     'محفوظ، اس کے بعد: $1 سال کے پریمیم'),
]
