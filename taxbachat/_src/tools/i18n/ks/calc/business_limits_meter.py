"""Kashmiri page ks/business-limits-meter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_limits.py (the form) and static/t/biz-limits.js (round-64).
Every figure in the result comes from the English text through P; section numbers stay as in English."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, RATE, EM, EM2

Y = C.TAX_YEAR

PAGE = dict(
    name='کاروبارٕچن حدن ہُنٛد میٹر',
    title=f'کاروبارٕچن حدن ہُنٛد میٹر: آڈٹ، کھاتہٕ کتابہٕ، GST، اندازٕ ٹیکس، کٲشرِس منٛز، {Y}' + f" | {C.SITE_NAME}",
    desc='وُنِس تام تہٕ اُمید کٔرمٕژ آمدنی دِیِو: اندازٕ ٹیکس اسکیم، ٹیکس آڈٹ، کھاتہٕ کتابن تہٕ GST رجسٹریشن ہٕنٛزن حدن برونٛہہ کوٚتاہ گنجٲیش چھےٚ باقی۔',
    blurb='امہِ ؤری کٔر تُہٕنٛدۍ کاروبارن کَمہٕ حدٕ پار، تہٕ کوٚتاہ گنجٲیش چھےٚ باقی۔',
    h1='کاروبارٕچن حدن ہُنٛد میٹر',
    lede='امہِ ؤری وُنِس تام آمدنی تہٕ باقی ؤری منٛز اُمید کٔرمٕژ آمدنی دِیِو۔ وُچھِو زِ اندازٕ ٹیکس اسکیم، ٹیکس آڈٹ، کھاتہٕ کتابن تہٕ GST رجسٹریشن ہٕنٛزن حدن برونٛہہ کوٚتاہ گنجٲیش چھےٚ باقی، تہٕ کَمہٕ حدٕ چھِو توٚہۍ پار کٔرمٕژ۔',
    small=f'مقیم فرد یا HUF خٲطرٕ، ٹیکس ؤری {Y}، نوٚو نظامٕچ بنیٲدی چھوٗٹ سٟتۍ۔ عدد صرف کاروبار یا پیشہٕ کۍ۔' + " " + SHORT,
    secs=[('حدٕ', [
        'اندازٕ ٹیکس اسکیم (سیکشن 58): ٹرن اوور ₹2 کروڑ تام، یا ₹3 کروڑ اگر نقد آمدنی ہُنٛد 5% یا کم آسہِ؛ سیکشن 62(4) ہٕنٛزِ فہرستِ ہٕنٛدِس پیشس خٲطرٕ ₹50 لَچھ یا ₹75 لَچھ۔',
        'ٹیکس آڈٹ (سیکشن 63): ٹرن اوور ₹1 کروڑ کھوتہٕ زیادٕ، یا ₹10 کروڑ اگر نقد آمدنی تہٕ نقد ادائیگی دۄشوَے 5% یا کم آسن؛ پیشس منٛز ₹50 لَچھ کھوتہٕ زیادٕ۔ اسکیمہِ ہٕنٛزِ حدِ اندر ہیوٚتمُت مُنافع ظٲہِر کرِو تیٚلہِ نہٕ آڈٹ۔',
        'کھاتہٕ کتابہٕ (سیکشن 62): پٔتِمیٚن ترٛےٚن ؤرین منٛز کُنہِ ؤری آمدنی ₹2,50,000 یا ٹرن اوور ₹25 لَچھ کھوتہٕ زیادٕ آسہِ؛ سیکشن 62(4) ہٕنٛزِ فہرستِ ہٕنٛدِس پیشس خٲطرٕ ہمیشہٕ۔',
        'GST رجسٹریشن: سامانس خٲطرٕ ₹40 لَچھ، خدماتن خٲطرٕ ₹20 لَچھ کھوتہٕ زیادٕ ٹرن اوور، کینٛہہ رِیاستن منٛز کم۔ پار گژھنہٕ پَتہٕ 30 دۄہن اندر رجسٹریشن کرِو۔',
    ]), ('میٹر کِتھہٕ پٲٹھۍ چھُ کام کران', [
        'ؤری ہُنٛد تُہُنٛد عدد = وُنِس تام مِلمٕژ رقم تہٕ 31 مارچ 2027 تام اُمید کٔرمٕژ رقم؛ باقی گنجٲیش چھےٚ پرٛتھ حدِ تام فاصلہٕ۔',
        'بنیٲدی چھوٗٹ کھوتہٕ زیادٕ آمدنی سٟتۍ ہیوٚتمتہِ مُنافع کھوتہٕ کم ظٲہِر کرنہٕ سٟتۍ چھِ امیٚے ؤری کھاتہٕ کتابہٕ تہٕ آڈٹ ضروری (سیکشن 58(3) تہٕ 62(2)(c))۔',
        'یہِ چھےٚ معلوٗمات، مشورٕ نہٕ۔ قٲنوٗن چھِ تِمے یِم ٹیکس آڈٹ، کھاتہٕ کتابن تہٕ GST رجسٹریشن چیکرس منٛز چھِ۔',
    ])])

W = {}

E = {
    'Your business':
        'تُہُنٛد کاروبار',
    'Your work':
        'تُہُنٛد کام',
    'The section 62(4) list: legal, medical, engineering, architecture, accountancy, technical consultancy, interior decoration, information technology, company secretary':
        'سیکشن 62(4) ہٕنٛز فہرست: قانوٗنی، طِبی، انجینئرنگ، آرکیٹیکچر، اکاؤنٹنسی، تکنیکی مشورٕ، انٹیریئر ڈیکوریشن، انفارمیشن ٹیکنالوجی (IT)، کمپنی سیکریٹری',
    'A business selling goods':
        'سامان کِنٕنٕچ کاروبار',
    'A business selling services':
        'خدمات دِنٕچ کاروبار',
    'A business selling goods and services':
        'سامان تہٕ خدمات، دۄشونٕے ہُنٛد کاروبار',
    'A profession on the section 62(4) list':
        'سیکشن 62(4) ہٕنٛز فہرستِ ہُنٛد پیشہٕ',
    'Another profession or freelancing':
        'بیٚیہِ پیشہٕ یا فری لانسنگ',
    'Pick your state':
        'پنٕنۍ رِیاست ژارِو',
    'Your state or union territory':
        'تُہٕنٛز رِیاست یا مرکزی علاقہٕ',
    'For the GST limit, which is lower in some states':
        'GST ہٕنٛزِ حدِ خٲطرٕ، یۄسہٕ کینٛہہ رِیاستن منٛز کم چھےٚ',
    'Receipts for 2026-27':
        '2026-27 ہٕنٛز آمدنی',
    'Receipts so far':
        'وُنِس تام آمدنی',
    'Sales or fees since 1 April 2026':
        '1 اپریل 2026 پؠٹھٕ کِنُن یا فیس',
    'Expected for the rest of the year':
        'باقی ؤری منٛز اُمید',
    'Up to 31 March 2027':
        '31 مارچ 2027 تام',
    'Share received in cash (%)':
        'نقدٕ مِلمُت حصہٕ (%)',
    'Cash, and cheques or drafts that are not account payee':
        'نقد، تہٕ چیک یا ڈرافٹ یِم اکاؤنٹ پیئی چھِ نہٕ',
    'More than 5% of my payments are in cash':
        'میٲنۍ 5% کھوتہٕ زیادٕ ادائیگی چھےٚ نقدٕ گژھان',
    'Then the audit limit is ₹1 crore, not ₹10 crore':
        'تیٚلہِ چھےٚ آڈٹ ہٕنٛز حد ₹10 کروڑ نہٕ، ₹1 کروڑ',
    'Profit and other income':
        'مُنافع تہٕ بیٚیہِ آمدنی',
    'Profit you will declare for the year':
        'ؤری ہُنٛد مُنافع یُس توٚہۍ ظٲہِر کرِو',
    'Blank: the presumptive profit (6% or 8%, or 50%)':
        'خٲلی: ہیوٚتمُت مُنافع (6% یا 8%، یا 50%)',
    'Other income':
        'بیٚیہِ آمدنی',
    'Salary after the standard deduction, interest, rent and the rest':
        'معیاری کٹوتی پَتہٕ تنخواہ، سوٗد، کِرایہٕ وغیرہ',
    'I used the presumptive scheme in any of the last five years':
        'پٔتِمیٚن پانٛژن ؤرین منٛز کُنہِ ؤری ہیوٚت مے اندازٕ ٹیکس اسکیم',
    'Declaring less now brings books and an audit (section 58(7) and (8))':
        'وۄنۍ کم ظٲہِر کرنہٕ سٟتۍ کھاتہٕ کتابہٕ تہٕ آڈٹ ضروری (سیکشن 58(7) تہٕ (8))',
    'Do you need a tax audit?':
        'چھا تُہٕنٛدِ ٹیکس آڈٹ ضروری؟',
    'Do you need books of account?':
        'چھا تۄہیہِ کھاتہٕ کتابہٕ تھاوُن ضروری؟',
    'Do you need GST registration?':
        'چھا تُہٕنٛدِ GST رجسٹریشن ضروری؟',
    'Presumptive tax':
        'اندازٕ ٹیکس',
    'Assumes you are a resident individual or HUF, the figures are for the business or profession alone, and the basic exemption is the new regime’s.':
        'مانِتھ چھُ زِ توٚہۍ چھِو مقیم فرد یا HUF، عدد چھِ صرف کاروبار یا پیشہٕ کۍ، تہٕ بنیٲدی چھوٗٹ چھےٚ نوٚو نظامٕچ۔',
    'Enter your receipts so far this year and what you expect for the rest of it.':
        'امہِ ؤری وُنِس تام آمدنی تہٕ باقی ؤری منٛز اُمید کٔرمٕژ آمدنی دِیِو۔',
    'Within':
        'حدس اندر',
    'Close: within 10%':
        'نزدیٖک: 10% اندر',
    'Crossed already: out of the scheme':
        'پار گٔیہ: اسکیمہِ نیٚبر',
    'Expected to cross: out of the scheme':
        'پار گژھنُک امکان: اسکیمہِ نیٚبر',
    'Audit needed':
        'آڈٹ ضروری',
    'Audit probably needed':
        'آڈٹ شاید ضروری',
    'Over, but excused while you declare the presumptive profit':
        'پار، مگر ہیوٚتمُت مُنافع ظٲہِر کرنس تام چھوٗٹ',
    'Always needed for a profession on the section 62(4) list':
        'سیکشن 62(4) ہٕنٛزِ فہرستِ ہٕنٛدِس پیشس خٲطرٕ ہمیشہٕ ضروری',
    'Probably needed: the Act doesn’t clearly excuse the presumptive scheme':
        'شاید ضروری: ایکٹ چھُنہٕ اندازٕ ٹیکس اسکیمہِ صاف چھوٗٹ دِوان',
    'Crossed: books from 2027-28':
        'پار: 2027-28 پؠٹھٕ کھاتہٕ کتابہٕ',
    'Crossed: books probably needed from 2027-28':
        'پار: 2027-28 پؠٹھٕ کھاتہٕ کتابہٕ شاید ضروری',
    'Enter your profit to check':
        'جانچنہٕ خٲطرٕ پنُن مُنافع دِیِو',
    'Needed: you declare less than the presumptive profit':
        'ضروری: توٚہۍ چھِو ہیوٚتمتہِ مُنافع کھوتہٕ کم ظٲہِر کران',
    'Crossed already: register within 30 days':
        'پار گٔیہ: 30 دۄہن اندر رجسٹریشن کرِو',
    'Expected to cross: register within 30 days of crossing':
        'پار گژھنُک امکان: پار گژھنہٕ پَتہٕ 30 دۄہن اندر رجسٹریشن کرِو',
    'Not open to this work':
        'امہِ کامہِ خٲطرٕ دستیاب نہٕ',
    'Presumptive scheme (section 58)':
        'اندازٕ ٹیکس اسکیم (سیکشن 58)',
    'Tax audit (section 63)':
        'ٹیکس آڈٹ (سیکشن 63)',
    'Books of account (section 62)':
        'کھاتہٕ کتابہٕ (سیکشن 62)',
    'Books: turnover (section 62)':
        'کھاتہٕ کتابہٕ: ٹرن اوور (سیکشن 62)',
    'Books: income (section 62)':
        'کھاتہٕ کتابہٕ: آمدنی (سیکشن 62)',
    'Books this year (section 62(2)(c))':
        'امہِ ؤری کھاتہٕ کتابہٕ (سیکشن 62(2)(c))',
    'GST registration (CGST Act section 22)':
        'GST رجسٹریشن (CGST ایکٹ ہُنٛد سیکشن 22)',
    '<em>No</em> limit crossed':
        '<em>کانٛہہ</em> حد پار نہٕ',
    'Receipts for the year':
        'ؤری ہٕنٛز آمدنی',
    'Next limit':
        'ییٛنہٕ وٲجِنۍ حد',
    'Room left before it':
        'تمہِ برونٛہہ باقی گنجٲیش',
    'Limit':
        'حد',
    'Limit amount':
        'حدِ ہٕنٛز رقم',
    'Room left':
        'باقی گنجٲیش',
    'Your figure':
        'تُہُنٛد عدد',
    'Status':
        'حالت',
    '<b>Read two ways.</b> Declaring less than the presumptive profit, with income above the basic exemption, brings books and an audit under section 58(3) on a plain reading; some read it as only for those who used the scheme in the last five years. Check with a CA.':
        '<b>زٕ طریقو پرنہٕ یِوان۔</b> بنیٲدی چھوٗٹ کھوتہٕ زیادٕ آمدنی سٟتۍ ہیوٚتمتہِ مُنافع کھوتہٕ کم ظٲہِر کرنہٕ سٟتۍ، سیود پرنہٕ سٟتۍ چھِ سیکشن 58(3) منٛز کھاتہٕ کتابہٕ تہٕ آڈٹ ضروری؛ کینٛہہ چھِ امہِ صرف تِمن خٲطرٕ مانان یِمو پٔتِمیٚن پانٛژن ؤرین منٛز اسکیم ہیوٚت۔ کُنہِ CA پرٛژھِو۔',
    '<b>Your state has a lower GST limit.</b> The lower figure is used here; confirm it with your state’s GST office.':
        '<b>تُہٕنٛزِ رِیاستِ منٛز چھےٚ GST ہٕنٛز حد کم۔</b> یتہِ چھےٚ کم رقم ہیوٚنمٕژ؛ پنٕنہِ رِیاستِ ہٕنٛدِس GST دفترس نِشہِ تصدیق کرِو۔',
    '<b>Choose your state.</b> Some states have lower GST limits; until you do, the general limit is used.':
        '<b>پنٕنۍ رِیاست ژارِو۔</b> کینٛہہ رِیاستن منٛز چھےٚ GST ہٕنٛز حد کم؛ تیٚلہِ تام چھےٚ عام حد ہیوٚنمٕژ۔',
    'Room left is the limit minus this year’s figure (receipts so far plus what you expect); a minus figure means you are over it.':
        'باقی گنجٲیش = حد منفی امہِ ؤری ہُنٛد عدد (وُنِس تام تہٕ اُمید کٔرمٕژ آمدنی)؛ منفی عدد چھُ مطلب زِ توٚہۍ چھِو حد پار کٔرمٕژ۔',
    'Crossing a books limit this year brings books for the next three years (section 62(2)(a)); declaring less than the presumptive profit brings them this year (section 62(2)(c)).':
        'امہِ ؤری کھاتہٕ کتابن ہٕنٛز کانٛہہ حد پار گژھِ تیٚلہِ پَزِ ییٛنہٕ وٲجِنۍ ترٛےٚن ؤرین کھاتہٕ کتابہٕ تھاوٕنۍ (سیکشن 62(2)(a))؛ ہیوٚتمتہِ مُنافع کھوتہٕ کم ظٲہِر کرنہٕ سٟتۍ امیٚے ؤری (سیکشن 62(2)(c))۔',
    'GST turnover counts every supply under your PAN across India, exempt ones and exports included, and some cases need registration from the first rupee, such as selling goods to another state.':
        'GST ٹرن اوورس منٛز چھےٚ تُہٕنٛدِس PAN تَل پوٗرٕ بارتٕچ پرٛتھ سپلائی گنٕنہٕ یِوان، چھوٗٹ وٲلۍ تہٕ برآمد تہِ؛ کینٛہہ معاملن منٛز چھےٚ گۄڈنِکہِ روپیہ پؠٹھٕ رجسٹریشن ضروری، یِتھہٕ پٲٹھۍ بیٚیہِ رِیاستِ منٛز سامان کِنُن۔',
    'A cheque or draft that is not account payee counts as cash (sections 58(9) and 63(5)(b)).':
        'یُس چیک یا ڈرافٹ اکاؤنٹ پیئی چھُ نہٕ، سُہ چھُ نقد گنٕنہٕ یِوان (سیکشن 58(9) تہٕ 63(5)(b))۔',
    'So far plus expected':
        'وُنِس تام تہٕ اُمید',
    'Received in cash':
        'نقدٕ مِلمُت',
    'Presumptive profit':
        'ہیوٚتمُت مُنافع',
    '6% of receipts by bank or UPI, 8% of cash':
        'بینک یا UPI ذٔریعہٕ مِلمٕژ آمدنی ہُنٛد 6%، نقدٕچ 8%',
    'Profit for the year':
        'ؤری ہُنٛد مُنافع',
    'As you entered':
        'یِتھہٕ پٲٹھۍ توٚہۍ دِیُت',
    'Taken as the presumptive profit':
        'ہیوٚتمُت مُنافع ہیوٚنمُت',
    'Total income':
        'کُل آمدنی',
    'Profit plus other income':
        'مُنافع تہٕ بیٚیہِ آمدنی',
    'Basic exemption':
        'بنیٲدی چھوٗٹ',
    'New regime':
        'نوٚو نظام',
    'Result':
        'نتیجہٕ',
    'No limit crossed':
        'کانٛہہ حد پار نہٕ',
}

P = [
    (r"^" + EM + r"(\d+) of (\d+)" + EM2 + r" limits crossed$",
     '$3 منٛزٕ $1$2$4 حدٕ پار'),
    (r"^Receipts for 2026-27: " + A + r" \(" + A + r" so far and " + A + r" expected\), " + RATE + r" in cash\.$",
     '2026-27 ہٕنٛز آمدنی: $1 (وُنِس تام $2 تہٕ اُمید $3)، $4 نقدٕ۔'),
    (r"^" + RATE + r" of receipts$",
     'آمدنی ہُنٛد $1'),
    (r"^Business limits for 2026-27: (\d+) of (\d+) crossed\.$",
     '2026-27 منٛز کاروبارٕچ حدٕ: $2 منٛزٕ $1 پار۔'),
]
