"""Urdu page ur/business-limits-meter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_limits.py (the form) and static/t/biz-limits.js (round-64).
Every figure in the result comes from the English text through P; section numbers stay as in English."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, RATE, EM, EM2

Y = C.TAX_YEAR

PAGE = dict(
    name='کاروبار کی حدوں کا میٹر',
    title=f'کاروبار کی حدوں کا میٹر: آڈٹ، کھاتے، GST، تخمینی ٹیکس، اردو میں، {Y}' + f" | {C.SITE_NAME}",
    desc='اب تک کی اور متوقع وصولیاں درج کریں: تخمینی ٹیکس اسکیم، ٹیکس آڈٹ، کھاتوں اور GST رجسٹریشن کی حدوں سے پہلے کتنی گنجائش باقی ہے۔',
    blurb='اس سال آپ کے کاروبار نے کون سی حدیں پار کیں، اور کتنی گنجائش باقی ہے۔',
    h1='کاروبار کی حدوں کا میٹر',
    lede='اس سال اب تک کی وصولیاں اور باقی سال میں متوقع وصولیاں درج کریں۔ دیکھیں کہ تخمینی ٹیکس اسکیم، ٹیکس آڈٹ، کھاتوں اور GST رجسٹریشن کی حدوں سے پہلے کتنی گنجائش باقی ہے، اور کون سی حدیں آپ پار کر چکے ہیں۔',
    small=f'مقیم فرد یا HUF کے لیے، ٹیکس سال {Y}، نئے نظام کی بنیادی چھوٹ کے ساتھ۔ اعداد صرف کاروبار یا پیشے کے۔' + " " + SHORT,
    secs=[('حدیں', [
        'تخمینی ٹیکس اسکیم (دفعہ 58): ٹرن اوور ₹2 کروڑ تک، یا ₹3 کروڑ اگر نقد وصولیوں کا 5% یا کم ہو؛ دفعہ 62(4) کی فہرست والے پیشے کے لیے ₹50 لاکھ یا ₹75 لاکھ۔',
        'ٹیکس آڈٹ (دفعہ 63): ٹرن اوور ₹1 کروڑ سے زیادہ، یا ₹10 کروڑ اگر نقد وصولیاں اور نقد ادائیگیاں دونوں 5% یا کم ہوں؛ پیشے میں ₹50 لاکھ سے زیادہ۔ اسکیم کی حد کے اندر مانا گیا منافع ظاہر کریں تو آڈٹ نہیں۔',
        'کھاتے (دفعہ 62): پچھلے تین میں سے کسی سال آمدنی ₹2,50,000 سے یا ٹرن اوور ₹25 لاکھ سے زیادہ ہو؛ دفعہ 62(4) کی فہرست والے پیشے کے لیے ہمیشہ۔',
        'GST رجسٹریشن: سامان کے لیے ₹40 لاکھ سے، خدمات کے لیے ₹20 لاکھ سے زیادہ ٹرن اوور، کچھ ریاستوں میں کم۔ پار ہونے کے 30 دن میں رجسٹریشن کرائیں۔',
    ]), ('میٹر کیسے کام کرتا ہے', [
        'سال کا آپ کا عدد = اب تک ملی رقم اور 31 مارچ 2027 تک متوقع رقم؛ باقی گنجائش ہر حد تک کا فاصلہ ہے۔',
        'بنیادی چھوٹ سے زیادہ آمدنی کے ساتھ مانے گئے منافع سے کم ظاہر کرنے پر اسی سال کھاتے اور آڈٹ ضروری ہیں (دفعہ 58(3) اور 62(2)(c))۔',
        'یہ معلومات ہے، مشورہ نہیں۔ قواعد وہی ہیں جو ٹیکس آڈٹ، کھاتوں اور GST رجسٹریشن چیکر میں ہیں۔',
    ])])

W = {}

E = {
    'Your business':
        'آپ کا کاروبار',
    'Your work':
        'آپ کا کام',
    'The section 62(4) list: legal, medical, engineering, architecture, accountancy, technical consultancy, interior decoration, information technology, company secretary':
        'دفعہ 62(4) کی فہرست: قانونی، طبی، انجینئرنگ، آرکیٹیکچر، اکاؤنٹنسی، تکنیکی مشاورت، انٹیریئر ڈیکوریشن، انفارمیشن ٹیکنالوجی (IT)، کمپنی سیکریٹری',
    'A business selling goods':
        'سامان بیچنے والا کاروبار',
    'A business selling services':
        'خدمات دینے والا کاروبار',
    'A business selling goods and services':
        'سامان اور خدمات، دونوں والا کاروبار',
    'A profession on the section 62(4) list':
        'دفعہ 62(4) کی فہرست والا پیشہ',
    'Another profession or freelancing':
        'کوئی اور پیشہ یا فری لانسنگ',
    'Pick your state':
        'اپنی ریاست چنیں',
    'Your state or union territory':
        'آپ کی ریاست یا مرکزی علاقہ',
    'For the GST limit, which is lower in some states':
        'GST کی حد کے لیے، جو کچھ ریاستوں میں کم ہے',
    'Receipts for 2026-27':
        '2026-27 کی وصولیاں',
    'Receipts so far':
        'اب تک کی وصولیاں',
    'Sales or fees since 1 April 2026':
        '1 اپریل 2026 سے فروخت یا فیس',
    'Expected for the rest of the year':
        'باقی سال میں متوقع',
    'Up to 31 March 2027':
        '31 مارچ 2027 تک',
    'Share received in cash (%)':
        'نقد میں ملا حصہ (%)',
    'Cash, and cheques or drafts that are not account payee':
        'نقد، اور ایسے چیک یا ڈرافٹ جو اکاؤنٹ پیئی نہیں ہیں',
    'More than 5% of my payments are in cash':
        'میری 5% سے زیادہ ادائیگیاں نقد میں ہوتی ہیں',
    'Then the audit limit is ₹1 crore, not ₹10 crore':
        'تب آڈٹ کی حد ₹10 کروڑ نہیں، ₹1 کروڑ ہے',
    'Profit and other income':
        'منافع اور دیگر آمدنی',
    'Profit you will declare for the year':
        'سال کا منافع جو آپ ظاہر کریں گے',
    'Blank: the presumptive profit (6% or 8%, or 50%)':
        'خالی: مانا گیا منافع (6% یا 8%، یا 50%)',
    'Other income':
        'دیگر آمدنی',
    'Salary after the standard deduction, interest, rent and the rest':
        'معیاری کٹوتی کے بعد تنخواہ، سود، کرایہ وغیرہ',
    'I used the presumptive scheme in any of the last five years':
        'پچھلے پانچ برسوں میں سے کسی سال میں نے تخمینی ٹیکس اسکیم لی تھی',
    'Declaring less now brings books and an audit (section 58(7) and (8))':
        'اب کم ظاہر کرنے پر کھاتے اور آڈٹ ضروری (دفعہ 58(7) اور (8))',
    'Do you need a tax audit?':
        'کیا آپ کو ٹیکس آڈٹ (tax audit) چاہیے؟',
    'Do you need books of account?':
        'کیا آپ کو کھاتے رکھنے ہوں گے؟',
    'Do you need GST registration?':
        'کیا آپ کو GST رجسٹریشن چاہیے؟',
    'Presumptive tax':
        'تخمینی ٹیکس',
    'Assumes you are a resident individual or HUF, the figures are for the business or profession alone, and the basic exemption is the new regime’s.':
        'مانا گیا ہے کہ آپ مقیم فرد یا HUF ہیں، اعداد صرف کاروبار یا پیشے کے ہیں، اور بنیادی چھوٹ نئے نظام کی ہے۔',
    'Enter your receipts so far this year and what you expect for the rest of it.':
        'اس سال اب تک کی وصولیاں اور باقی سال میں متوقع وصولیاں درج کریں۔',
    'Within':
        'حد کے اندر',
    'Close: within 10%':
        'قریب: 10% کے اندر',
    'Crossed already: out of the scheme':
        'پار ہو چکی: اسکیم سے باہر',
    'Expected to cross: out of the scheme':
        'پار ہونے کی توقع: اسکیم سے باہر',
    'Audit needed':
        'آڈٹ ضروری',
    'Audit probably needed':
        'آڈٹ شاید ضروری',
    'Over, but excused while you declare the presumptive profit':
        'پار، مگر مانا گیا منافع ظاہر کرتے رہنے تک چھوٹ',
    'Always needed for a profession on the section 62(4) list':
        'دفعہ 62(4) کی فہرست والے پیشے کے لیے ہمیشہ ضروری',
    'Probably needed: the Act doesn’t clearly excuse the presumptive scheme':
        'شاید ضروری: ایکٹ تخمینی ٹیکس اسکیم کو صاف چھوٹ نہیں دیتا',
    'Crossed: books from 2027-28':
        'پار: 2027-28 سے کھاتے',
    'Crossed: books probably needed from 2027-28':
        'پار: 2027-28 سے کھاتے شاید ضروری',
    'Enter your profit to check':
        'جانچنے کے لیے اپنا منافع درج کریں',
    'Needed: you declare less than the presumptive profit':
        'ضروری: آپ مانے گئے منافع سے کم ظاہر کرتے ہیں',
    'Crossed already: register within 30 days':
        'پار ہو چکی: 30 دن میں رجسٹریشن کرائیں',
    'Expected to cross: register within 30 days of crossing':
        'پار ہونے کی توقع: پار ہونے کے 30 دن میں رجسٹریشن کرائیں',
    'Not open to this work':
        'اس کام کے لیے دستیاب نہیں',
    'Presumptive scheme (section 58)':
        'تخمینی ٹیکس اسکیم (دفعہ 58)',
    'Tax audit (section 63)':
        'ٹیکس آڈٹ (دفعہ 63)',
    'Books of account (section 62)':
        'کھاتے (دفعہ 62)',
    'Books: turnover (section 62)':
        'کھاتے: ٹرن اوور (دفعہ 62)',
    'Books: income (section 62)':
        'کھاتے: آمدنی (دفعہ 62)',
    'Books this year (section 62(2)(c))':
        'اس سال کھاتے (دفعہ 62(2)(c))',
    'GST registration (CGST Act section 22)':
        'GST رجسٹریشن (CGST ایکٹ کی دفعہ 22)',
    '<em>No</em> limit crossed':
        '<em>کوئی</em> حد پار نہیں',
    'Receipts for the year':
        'سال کی وصولیاں',
    'Next limit':
        'اگلی حد',
    'Room left before it':
        'اس سے پہلے باقی گنجائش',
    'Limit':
        'حد',
    'Limit amount':
        'حد کی رقم',
    'Room left':
        'باقی گنجائش',
    'Your figure':
        'آپ کا عدد',
    'Status':
        'صورتحال',
    '<b>Read two ways.</b> Declaring less than the presumptive profit, with income above the basic exemption, brings books and an audit under section 58(3) on a plain reading; some read it as only for those who used the scheme in the last five years. Check with a CA.':
        '<b>دو طرح سے پڑھا جاتا ہے۔</b> بنیادی چھوٹ سے زیادہ آمدنی کے ساتھ مانے گئے منافع سے کم ظاہر کرنے پر، سیدھا پڑھنے سے دفعہ 58(3) میں کھاتے اور آڈٹ ضروری ہیں؛ کچھ لوگ اسے صرف ان پر لاگو مانتے ہیں جنہوں نے پچھلے پانچ برسوں میں اسکیم لی تھی۔ کسی CA سے پوچھیں۔',
    '<b>Your state has a lower GST limit.</b> The lower figure is used here; confirm it with your state’s GST office.':
        '<b>آپ کی ریاست میں GST کی حد کم ہے۔</b> یہاں کم رقم لی گئی ہے؛ اپنی ریاست کے GST دفتر سے تصدیق کریں۔',
    '<b>Choose your state.</b> Some states have lower GST limits; until you do, the general limit is used.':
        '<b>اپنی ریاست چنیں۔</b> کچھ ریاستوں میں GST کی حد کم ہے؛ تب تک عام حد لی گئی ہے۔',
    'Room left is the limit minus this year’s figure (receipts so far plus what you expect); a minus figure means you are over it.':
        'باقی گنجائش = حد منہا اس سال کا عدد (اب تک کی اور متوقع وصولیاں)؛ منفی عدد کا مطلب ہے آپ حد پار کر چکے ہیں۔',
    'Crossing a books limit this year brings books for the next three years (section 62(2)(a)); declaring less than the presumptive profit brings them this year (section 62(2)(c)).':
        'اس سال کھاتوں کی کوئی حد پار ہو تو اگلے تین سال کھاتے رکھنے ہوں گے (دفعہ 62(2)(a))؛ مانے گئے منافع سے کم ظاہر کرنے پر اسی سال (دفعہ 62(2)(c))۔',
    'GST turnover counts every supply under your PAN across India, exempt ones and exports included, and some cases need registration from the first rupee, such as selling goods to another state.':
        'GST کے ٹرن اوور میں آپ کے PAN کے تحت پورے بھارت کی ہر سپلائی گنی جاتی ہے، چھوٹ والی اور برآمد بھی؛ کچھ معاملوں میں پہلے روپے سے رجسٹریشن ضروری ہے، جیسے دوسری ریاست میں سامان بیچنا۔',
    'A cheque or draft that is not account payee counts as cash (sections 58(9) and 63(5)(b)).':
        'جو چیک یا ڈرافٹ اکاؤنٹ پیئی نہیں، وہ نقد گنا جاتا ہے (دفعہ 58(9) اور 63(5)(b))۔',
    'So far plus expected':
        'اب تک کی اور متوقع',
    'Received in cash':
        'نقد ملا',
    'Presumptive profit':
        'مانا گیا منافع',
    '6% of receipts by bank or UPI, 8% of cash':
        'بینک یا UPI سے ملی وصولیوں کا 6%، نقد کا 8%',
    'Profit for the year':
        'سال کا منافع',
    'As you entered':
        'جیسا آپ نے درج کیا',
    'Taken as the presumptive profit':
        'مانا گیا منافع لیا گیا',
    'Total income':
        'کل آمدنی',
    'Profit plus other income':
        'منافع اور دیگر آمدنی',
    'Basic exemption':
        'بنیادی چھوٹ',
    'New regime':
        'نیا نظام',
    'Result':
        'نتیجہ',
    'No limit crossed':
        'کوئی حد پار نہیں',
}

P = [
    (r"^" + EM + r"(\d+) of (\d+)" + EM2 + r" limits crossed$",
     '$3 میں سے $1$2$4 حدیں پار'),
    (r"^Receipts for 2026-27: " + A + r" \(" + A + r" so far and " + A + r" expected\), " + RATE + r" in cash\.$",
     '2026-27 کی وصولیاں: $1 (اب تک $2 اور متوقع $3)، $4 نقد میں۔'),
    (r"^" + RATE + r" of receipts$",
     'وصولیوں کا $1'),
    (r"^Business limits for 2026-27: (\d+) of (\d+) crossed\.$",
     '2026-27 میں کاروبار کی حدیں: $2 میں سے $1 پار۔'),
]
