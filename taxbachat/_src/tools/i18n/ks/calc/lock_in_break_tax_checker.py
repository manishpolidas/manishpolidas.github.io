"""Kashmiri page ks/lock-in-break-tax-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name='لاک اِن پھٕٹراونس پؠٹھ ٹیکس',
    title='جلدی کۄنُے یا بند کوٚر؟ لاک اِن پھٕٹراونس پؠٹھ ٹیکس (Schedule XV)، کٲشرِس منٛز' + " | " + C.SITE_NAME,
    desc='گرٕ {H} ؤرین اندر کۄنُے، پالیسی بند کٔر، SCSS یا ڈاکخانٕچ جمع جلدی پھٕٹرٲو؟ آمدنی منٛز دوبارٕ جُڑَن وٲلۍ کٹوتی، اِضٲفی ٹیکس تہٕ محفوظ تٲریخ وُچھِو۔'.format(**_F),
    blurb='گرٕ، پالیسی یا جمع جلدی پھٕٹرٲو؟ کوتاہ دوبارٕ ٹیکسس منٛز چھُ یِوان، اِضٲفی ٹیکس تہٕ محفوظ تٲریخ وُچھِو۔',
    h1='جلدی کۄنُے یا بند کوٚر؟ کیاہ چھُ دوبارٕ ٹیکسس منٛز یِوان',
    lede='پرانِس نظامس منٛز چھےٚ کینٛہہ ٹیکس بچتھ شرطن سٟتۍ یِوان: گرٕ سیٹھاہ جلدی کٔنِو، پالیسی بند کٔرِو یا جمع پھٕٹرٲوِو، تیٚلہِ چھےٚ ہیٚنہٕ آمٕژ کٹوتی آمدنی بٔنِتھ واپس یِوان۔ تۄہیہِ کیاہ کوٚر تہِ ژٲرِو، تٲریخ تہٕ رقم دِیِو، تہٕ وُچھِو کوتاہ دوبارٕ چھُ جُڑان، پرٛتھ نظامس منٛز اِضٲفی ٹیکس، تہٕ کَمہِ تٲریخہٕ پؠٹھہٕ اوس یہِ محفوظ گژھان۔',
    small='کٹوتی یا چھوٗٹ چھےٚ تَمہِ ٹیکس ؤریُک آمدنی بٔنِتھ واپس یِوان یَتھ منٛز تۄہیہِ کۄنُے، بند کوٚر یا پونٛسہٕ کڈۍ (Schedule XV، پیراگراف 4 تہٕ 5؛ سیکشن 82 تہٕ 86)۔ اِضٲفی ٹیکس چھُ تَتھ ؤریس منٛز یَتھ رقمِ سٟتۍ تہٕ بغٲر تُہٕنٛدِس ٹیکسس منٛز فرق، ریبیٹ، سرچارج تہٕ سیس سمیت۔' + " " + SHORT,
    secs=[
        ('حساب کِتھہٕ کٔنۍ چھُ گژھان', [
            'یُس واپس چھُ یِوان سُہ چھُ تَمہِ ٹیکس ؤریُک آمدنی یَتھ منٛز تۄہیہِ کۄنُے، بند کوٚر یا پونٛسہٕ کڈۍ (اِنکم ٹیکس ایکٹ، 2025 ہُنٛد Schedule XV، پیراگراف 4 تہٕ 5)۔ قبضہٕ میلنہٕ وٲلِس ٹیکس ؤریس اَنٛدٕ پؠٹھہٕ {H} ؤری پوٗرٕ گژھنہٕ برونٛہہ یوٚدوے گرٕ کٔنِو، تیٚلہِ چھےٚ تَتھ پؠٹھ ہیٚنہٕ آمٕژ سیکشن 123 (پرون 80C) ہٕنز پرٛتھ کٹوتی واپس یِوان۔'.format(**_F),
            'لائف اِنشورنس پالیسی: شروعاتہٕ پؠٹھہٕ {L} ؤرین اندر بند (اکھ پریمیم) یا {L} ؤرین ہٕنٛد پریمیم بَرنہٕ برونٛہہ۔ UTI یا LIC Mutual Fund ہُنٛد ULIP: {U} ؤرین ہِنٛدِ حصہٕ برونٛہہ۔ منظور eligible issue کۍ شیئر: {S} ؤرین اندر کۄنۍ۔ SCSS یا پانٛژن ؤرین ہٕنز ڈاکخانہٕ جمع: {D} ؤرین برونٛہہ کڈمٕتین پونٛسن پؠٹھ ٹیکس، گۄڈٕ ٹیکس لوٚگمُت سوٗد کم کٔرِتھ۔ بیمہٕ کمپنی ہٕنز پینشن اسکیم (پرون 80CCC): یِہ تہِ میلہِ، سارِس پؠٹھ ٹیکس۔'.format(**_F),
            'سیکشن 82 یا 86 ہِنٛزِ چھوٗٹہٕ سٟتۍ ہیوٚتمُت نوٚو گرٕ {G} ؤرین اندر کۄنُے: چھوٗٹ چھےٚ سرمایہٕ منافع بٔنِتھ واپس یِوان۔ اِضٲفی ٹیکس چھُ پرٛتھ نظامس منٛز یَتھ رقمِ سٟتۍ تہٕ بغٲر تُہٕنٛدِس ٹیکسس منٛز فرق۔'.format(**_F),
        ]),
        ('یہِ وُچھِو', [
            'یِم کٹوتیہٕ چھےٚ صرف پرانِس نظامس منٛز میلان (سیکشن 202(2))۔ یوٚدوے تۄہیہِ زانٛہہ کٹوتی چھےٚ نہٕ ہیٚچمٕژ، تیٚلہِ چھُنہٕ کینٛہہ واپس یِوان۔ ایکٹ چھُنہٕ وَنان زِ نوِس نظامس منٛز چھےٚ یہِ رقم ترٲوِنہٕ یِوان، تَوے چھِ دۄشوٕے نظام ہاونہٕ آمٕتۍ۔',
            'بیمہٕ کمپنی ہُنٛد ULIP چھُ Schedule XV منٛز لائف اِنشورنس پالیسی، تَوے چھُ متن {L} ؤرین وٲلِس قانونس کُن اِشارٕ کران؛ پننِس بیمہٕ کمپنی یا ٹیکس ماہرس پرٛژھِو۔'.format(**_F),
            'گرٕ کٔنِتھ چھُنہٕ ہوم لونُک سوٗد واپس نِنہٕ یِوان۔ 2026-27 برونٛہِم ٹیکس ؤرین خٲطرٕ ٲسۍ یِمٕے قانون اِنکم ٹیکس ایکٹ، 1961 منٛز۔',
        ]),
    ])

W = {}

E = {
    'What you sold, stopped or withdrew':
        'تۄہیہِ کیاہ کۄنُے، بند کوٚر یا کوڈ',
    'What was it?':
        'سُہ کیاہ اوس؟',
    'House bought with a home loan (principal or stamp duty claimed)':
        'ہوم لونہٕ سٟتۍ ہیوٚتمُت گرٕ (اصل رقم یا سٹامپ ڈیوٹی ہٕنز کٹوتی ہیٚژ)',
    'Life insurance policy, regular premiums':
        'لائف اِنشورنس پالیسی، باقاعدٕ پریمیم',
    'Life insurance policy, single premium':
        'لائف اِنشورنس پالیسی، اکھ پریمیم',
    'ULIP of UTI (1971 plan) or LIC Mutual Fund':
        'UTI (1971 اسکیم) یا LIC Mutual Fund ہُنٛد ULIP',
    'Shares or debentures of an approved eligible issue':
        'منظور eligible issue کۍ شیئر یا ڈیبینچر',
    'Senior Citizens’ Savings Scheme deposit':
        'سینیئر سِٹیزن سیوِنگز اسکیم (SCSS) ہٕنز جمع',
    'Five-year post office time deposit':
        'پانٛژن ؤرین ہٕنز ڈاکخانہٕ مِعیٲدی جمع',
    'Pension plan of LIC or another insurer (old 80CCC)':
        'LIC یا بیٚیہِ بیمہٕ کمپنی ہٕنز پینشن اسکیم (پرون 80CCC)',
    'New house bought to save tax on a house sale (section 82)':
        'گرٕ کٔنِنس پؠٹھ ٹیکس بچاونہٕ خٲطرٕ ہیوٚتمُت نوٚو گرٕ (سیکشن 82)',
    'New house bought to save tax on another sale (section 86)':
        'بیٚیہِ کٔنِنس پؠٹھ ٹیکس بچاونہٕ خٲطرٕ ہیوٚتمُت نوٚو گرٕ (سیکشن 86)',
    'Start date':
        'شروعاتُک تٲریخ',
    'House: the day you got possession. Policy, plan or deposit: the day it started. Shares: the day your name was entered in the register. New house: the day you bought or finished building it.':
        'گرٕ: یَتھ دۄہہ قبضہٕ میوٗل۔ پالیسی، اسکیم یا جمع: یَتھ دۄہہ شروع گیہٕ۔ شیئر: یَتھ دۄہہ رجسٹرس منٛز تُہٕنٛد ناو چوٚڑ۔ نوٚو گرٕ: یَتھ دۄہہ ہیوٚت یا بَنِتھ پوٗرٕ گوٚو۔',
    'Date you sold, stopped or withdrew':
        'کٔنِنُک، بند کرنُک یا کڈنُک تٲریخ',
    'Leave it blank to see what happens if you do it today.':
        'خٲلی ترٲوِو تیٚلہِ ہاوِ زِ اَز کٔرِو تیٚلہِ کیاہ گژھہِ۔',
    'Years of premiums paid':
        'کوتاہ ؤرین ہٕنٛد پریمیم بٔرۍ',
    'Life policy with regular premiums, or ULIP: how many years of premiums you have paid':
        'باقاعدٕ پریمیم وٲجِنۍ لائف اِنشورنس پالیسی یا ULIP: تۄہیہِ کوتاہ ؤرین ہٕنٛد پریمیم چھِ بٔرِمٕتۍ',
    'The money':
        'رقم',
    'Deduction or exemption you claimed on it':
        'اَتھ پؠٹھ ہیٚنہٕ آمٕژ کٹوتی یا چھوٗٹ',
    'House, policy, ULIP or shares: the total deduction claimed under section 123 (old 80C) over the years. New house: the capital gain you did not pay tax on.':
        'گرٕ، پالیسی، ULIP یا شیئر: ؤرین منٛز سیکشن 123 (پرون 80C) تحت ہیٚنہٕ آمٕژ کُل کٹوتی۔ نوٚو گرٕ: سُہ سرمایہٕ منافع یَتھ پؠٹھ ٹیکس بوٚر نہٕ۔',
    'Amount you received or withdrew':
        'میلمٕژ یا کڈمٕژ رقم',
    'Deposit or pension plan: what you got, interest included':
        'جمع یا پینشن اسکیم: یِہ میوٗل، سوٗدس سمیت',
    'Interest already taxed in earlier years':
        'گُزرمٕتین ؤرین منٛز ٹیکس لوٚگمُت سوٗد',
    'Deposit: interest you showed in earlier returns':
        'جمع: گُزرمٕتین ریٹرنن منٛز ہاوُن آمُت سوٗد',
    'Did you claim the deduction on what you put in?':
        'کیاہ تۄہیہِ ہیٚژ جمع کٔرمٕژ رقمِ پؠٹھ کٹوتی؟',
    'Deposit or pension plan: the old-regime deduction under section 123 (old 80C or 80CCC)':
        'جمع یا پینشن اسکیم: پرانِس نظامس منٛز سیکشن 123 (پرون 80C یا 80CCC) ہٕنز کٹوتی',
    'Your other income that year':
        'تَتھ ؤریس منٛز تُہٕنٛز بیٚیہِ آمدنی',
    'What is taxed back':
        'کیاہ چھُ دوبارٕ ٹیکسس منٛز یِوان',
    'Pick what you sold, stopped or withdrew, and enter its start date.':
        'تۄہیہِ کیاہ کۄنُے، بند کوٚر یا کوڈ تہِ ژٲرِو، تہٕ تَمیُک شروعاتُک تٲریخ دِیِو۔',
    'When each tax saver unlocks':
        'پرٛتھ ٹیکس بچتھ کر چھےٚ کھُلان',
    'SCSS interest and tax':
        'SCSS ہُنٛد سوٗد تہٕ ٹیکس',
    'The rules did not load. Reload the page.':
        'قانون گٲیہِ نہٕ لوڈ۔ صفحہٕ کھولِو دوبارٕ۔',
    'Enter the start date.':
        'شروعاتُک تٲریخ دِیِو۔',
    'The date you sold, stopped or withdrew is before the start date.':
        'کٔنِنُک، بند کرنُک یا کڈنُک تٲریخ چھُ شروعاتہٕ کہِ تٲریخہٕ برونٛہہ۔',
    'Enter the deduction or exemption you claimed on it.':
        'اَتھ پؠٹھ ہیٚنہٕ آمٕژ کٹوتی یا چھوٗٹ دِیِو۔',
    'Enter the amount you received or withdrew.':
        'میلمٕژ یا کڈمٕژ رقم دِیِو۔',
    'No date entered for the sale or withdrawal, so today’s date is used.':
        'کٔنِنُک یا کڈنُک تٲریخ چھُنہٕ دِیُت، تَوے چھُ اَزُک تٲریخ ہیٚنہٕ آمُت۔',
    'Amount you received':
        'میلمٕژ رقم',
    'Less interest already taxed':
        'کم کٔرِو: گۄڈٕ ٹیکس لوٚگمُت سوٗد',
    'Deduction or exemption you claimed':
        'ہیٚنہٕ آمٕژ کٹوتی یا چھوٗٹ',
    'Safe date':
        'محفوظ تٲریخ',
    'Safe after':
        'محفوظ، اَمہِ پتہٕ',
    'There is no safe date for this plan: what you get from it, on surrender or as pension, is taxed in the year you get it.':
        'یَتھ اسکیمہِ ہُنٛد چھُنہٕ کانٛہہ محفوظ تٲریخ: اَمہِ منٛزٕ یِہ تہِ میلہِ، سرینڈرس پؠٹھ یا پینشنہٕ روٗپہٕ، تَتھ پؠٹھ چھُ تَتھے ؤریس منٛز ٹیکس لگان یَتھ منٛز میوٗل۔',
    'Nothing is taxed back: you claimed no deduction on what you put in.':
        'کینٛہہ چھُنہٕ دوبارٕ ٹیکسس منٛز یِوان: تۄہیہِ چھےٚ نہٕ جمع کٔرمٕژ رقمِ پؠٹھ کانٛہہ کٹوتی ہیٚژمٕژ۔',
    'Nothing is taxed back: the interest already taxed covers the amount.':
        'کینٛہہ چھُنہٕ دوبارٕ ٹیکسس منٛز یِوان: گۄڈٕ ٹیکس لوٚگمُت سوٗد چھُ یَتھ رقمِ برابر یا زیادٕ۔',
    'Nothing is taxed back: you are past the safe date.':
        'کینٛہہ چھُنہٕ دوبارٕ ٹیکسس منٛز یِوان: تۄہیہِ چھُ محفوظ تٲریخ پار کوٚرمُت۔',
    'The interest is taxed each year as usual; only an early withdrawal is taxed this way.':
        'سوٗدس پؠٹھ چھُ پرٛتھ ؤری ہیوٗے ٹیکس لگان؛ صرف مِعیادٕ برونٛہہ کڈنس پؠٹھ چھُ یِتھہٕ ٹیکس لگان۔',
    'Only the principal and the stamp duty and registration you claimed under section 123 (old 80C) come back. Home-loan interest does not.':
        'صرف اصل رقم تہٕ سٹامپ ڈیوٹی تہٕ رجسٹریشن، یِمن پؠٹھ تۄہیہِ سیکشن 123 (پرون 80C) تحت کٹوتی ہیٚژ، چھِ واپس یِوان۔ ہوم لونُک سوٗد چھُنہٕ واپس یِوان۔',
    'This rule is written for the UTI and LIC Mutual Fund plans. A ULIP from an insurance company is a life insurance policy in the Act: check which rule your plan falls under.':
        'یہِ قانون چھُ UTI تہٕ LIC Mutual Fund ہِنٛزن اسکیمن خٲطرٕ لیوٚکھمُت۔ بیمہٕ کمپنی ہُنٛد ULIP چھُ ایکٹس منٛز لائف اِنشورنس پالیسی: وُچھِو تُہٕنٛزِ اسکیمہِ پؠٹھ کۆنسہٕ قانون چھُ لگان۔',
    'The three years run from the day your name is entered in the register of members or debenture-holders.':
        'ترٛےٚ ؤری چھِ تَمہِ دۄہہ پؠٹھہٕ گنٛزرنہٕ یِوان یَتھ دۄہہ ممبرن یا ڈیبینچر ہولڈرن ہٕنٛدِس رجسٹرس منٛز تُہٕنٛد ناو چوٚڑ۔',
    'Money paid to a nominee or legal heir on the depositor’s death is not taxed this way, except interest not taxed before.':
        'جمع کرَن وٲلۍ سٕنٛزِ موتہٕ پؠٹھ نامزد یا قانوٗنی وارثس میلَن وٲجِنِس رقمِ پؠٹھ چھُنہٕ یِتھہٕ ٹیکس لگان، سِواے تَمہِ سوٗدٕ یَتھ پؠٹھ گۄڈٕ ٹیکس لوٚگ نہٕ۔',
    'Section 82 takes the exemption off the new house’s cost, so your gain on it goes up by that much. If you sell at a loss, the loss shrinks instead.':
        'سیکشن 82 چھُ چھوٗٹٕچ رقم نوِس گرس ہٕنٛزِ لاگتہٕ منٛزٕ کم کران، تَوے چھُ تَتھ پؠٹھ تُہٕنٛد منافع تیوٗتُے ہُران۔ نقصانس منٛز کٔنِو تیٚلہِ چھُ نقصان تیوٗتُے کم گژھان۔',
    'The Act makes this income of the year you sold, stopped or withdrew. It does not say the new regime leaves it out, so both regimes are shown.':
        'ایکٹ چھُ اَتھ تَمہِ ؤریُک آمدنی مانان یَتھ منٛز تۄہیہِ کۄنُے، بند کوٚر یا کوڈ۔ سُہ چھُنہٕ وَنان زِ نوِس نظامس منٛز چھُ یہِ ترٲوِنہٕ یِوان، تَوے چھِ دۄشوٕے نظام ہاونہٕ آمٕتۍ۔',
    'Added to your capital gains':
        'تُہٕنٛدِس سرمایہٕ منافعس منٛز جُڑیوٚو',
    'Added back to your income':
        'تُہٕنٛزِ آمدنی منٛز دوبارٕ جُڑیوٚو',
    'Without it':
        'اَمہِ بغٲر',
    'With it':
        'اَمہِ سٟتۍ',
}

P = [
    (r"^(\d+) years of premiums$",
     '$1 ؤرین ہٕنٛد پریمیم'),
    (r"^Safe from " + D + r"\.$",
     '$1 پؠٹھہٕ محفوظ۔'),
    (r"^Safe once premiums for (\d+) years are paid\. Years paid so far: " + Q + r"\.$",
     '$1 ؤرین ہٕنٛد پریمیم بَرنہٕ پتہٕ محفوظ۔ وۅنۍ تام بٔرِمٕتۍ ؤری: $2۔'),
    (r"^Added to your capital gains: " + EM + A + EM2 + r"$",
     'تُہٕنٛدِس سرمایہٕ منافعس منٛز جُڑیوٚو: $1$2$3'),
    (r"^Added back to your income: " + EM + A + EM2 + r"$",
     'تُہٕنٛزِ آمدنی منٛز دوبارٕ جُڑیوٚو: $1$2$3'),
    (r"^Tax year (\d{4}-\d{2})\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     'ٹیکس ؤری $1۔ اِضٲفی ٹیکس: نوِس نظامس منٛز $2، پرانِس نظامس منٛز $3۔'),
    (r"^You held the new house for (\d+) months or less, so the gain is short-term and taxed at slab rates\.$",
     'تۄہیہِ تھوٚو نوٚو گرٕ $1 رٮ۪تھ یا کم، تَوے چھُ منافع کم مُدتُک تہٕ تَتھ پؠٹھ چھُ سلیب شرحن سٟتۍ ٹیکس لگان۔'),
    (r"^You held the new house for more than (\d+) months, so the gain is long-term, taxed at " + RATE + r"\.$",
     'تۄہیہِ تھوٚو نوٚو گرٕ $1 رٮ۪تھو کھۄتہٕ زیادٕ، تَوے چھُ منافع زیادٕ مُدتُک، $2 پؠٹھ ٹیکس۔'),
    (r"^Section 86\(7\) taxes the exemption as long-term capital gains of the year you sell the new house, at " + RATE + r"\.$",
     'سیکشن 86(7) چھُ چھوٗٹٕچ رقمِ پؠٹھ نوٚو گرٕ کٔنِنہٕ وٲلِس ؤریس ہٕنٛدِ زیادٕ مُدتُک سرمایہٕ منافع روٗپہٕ $1 پؠٹھ ٹیکس لاگان۔'),
    (r"^Tax worked out with (\d{4}-\d{2}) rates; the rates for tax year (\d{4}-\d{2}) are not on this site\.$",
     'ٹیکسُک حساب $1 ہِنٛزن شرحن سٟتۍ؛ ٹیکس ؤری $2 ہٕنٛز شرحہٕ چھےٚ نہٕ یَتھ سائٹس پؠٹھ۔'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1 برونٛہِم ٹیکس ؤرین خٲطرٕ ٲسۍ یِمٕے قانون اِنکم ٹیکس ایکٹ، $2 منٛز۔'),
    (r"^Safe date: " + D + r"$",
     'محفوظ تٲریخ: $1'),
    (r"^Safe after: (\d+) years of premiums$",
     'محفوظ، اَمہِ پتہٕ: $1 ؤرین ہٕنٛد پریمیم'),
]
