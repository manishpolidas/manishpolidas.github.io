"""ur page ur/return-routes-2026-27/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/return_routes_2026.py (the form and the page data) and static/t/ret-routes-2026.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='2026-27 کا ریٹرن: راستے، فیس اور سود',
    title='2026-27 کا ریٹرن رہ گیا یا غلط؟ راستے، فیس اور سود' + " | " + C.SITE_NAME,
    desc='2026-27 کا ریٹرن رہ گیا یا غلط ہے؟ کسی تاریخ پر دیکھیں: آخری تاریخ، تاخیری، نظرِ ثانی شدہ اور اپ ڈیٹڈ ریٹرن کا وقت، لیٹ فیس اور سود۔',
    blurb='2026-27 کا ریٹرن بھرنا رہ گیا یا غلطی ملی؟ اپریل 2027 سے کسی تاریخ پر کھلے راستے: تاخیری، نظرِ ثانی شدہ یا اپ ڈیٹڈ ریٹرن، فیس اور سود۔',
    h1='2026-27 کا ریٹرن رہ گیا یا غلط؟ آپ کے راستے، فیس اور سود',
    lede='ٹیکس سال 2026-27 انکم ٹیکس ایکٹ، 2025 کے تحت پہلا سال ہے، اور اس کا ریٹرن اپریل 2027 سے بھرا جا سکے گا۔ بتائیں کہ آپ کی آمدنی کس قسم کی ہے، ریٹرن بھرا ہے یا نہیں، اور اس میں تبدیلی چاہیے یا نہیں۔ آپ کو اس تاریخ پر کھلا راستہ، اس کی آخری تاریخ، فیس اور نہ چکائے ٹیکس پر سود دکھے گا۔',
    small='صرف ٹیکس سال 2026-27 اور عام معاملات کے لیے: ایسا سال نہیں جس کا تشخیص (assessment)، تلاشی یا سروے چل رہا ہو، اور ٹرانسفر پرائسنگ رپورٹ والا معاملہ نہیں۔ ' + SHORT,
    secs=[
        ('2026-27 کے راستے اور تاریخیں', [
            'اصل ریٹرن (دفعہ 263(1)): 31 جولائی 2027 تک؛ بغیر آڈٹ والی کاروباری آمدنی ہو تو 31 اگست 2027، آڈٹ ہو تو 31 اکتوبر 2027۔ کوئی فیس نہیں۔',
            'تاخیری ریٹرن (دفعہ 263(4)): 31 دسمبر 2027 تک، یعنی ٹیکس سال ختم ہونے کے نو مہینے کے اندر۔ لیٹ فیس: کل آمدنی ₹5 لاکھ تک ہو تو ₹1,000، اس سے زیادہ ₹5,000 (دفعہ 428(a))، ساتھ میں نہ چکائے ٹیکس پر 1% ماہانہ سود (دفعہ 423)۔',
            'نظرِ ثانی شدہ ریٹرن (دفعہ 263(5)، فنانس ایکٹ، 2026 سے بدلی گئی): 31 مارچ 2028 تک، یعنی ٹیکس سال ختم ہونے کے بارہ مہینے کے اندر۔ 31 دسمبر 2027 کے بعد وہی فیس لگتی ہے (دفعہ 428(b))۔',
            'اپ ڈیٹڈ ریٹرن (دفعہ 263(6)): 31 مارچ 2032 تک، اگلے مالی سال کے اختتام سے 48 مہینے، ٹیکس اور سود کے 25% سے 70% تک اضافی ٹیکس کے ساتھ۔',
        ]),
        ('کیسے استعمال کریں', [
            'اپنی آمدنی کی قسم چنیں، بتائیں کہ ریٹرن بھرا ہے یا نہیں اور اس میں تبدیلی چاہیے یا نہیں۔',
            'چاہیں تو کل آمدنی اور نہ چکایا ٹیکس ڈالیں: آمدنی سے فیس طے ہوتی ہے، بقایا ٹیکس سے سود۔',
            'تاریخ خالی چھوڑیں تو بھارت کی آج کی تاریخ لی جاتی ہے؛ 31 مارچ 2027 کے بعد کی کوئی تاریخ چن کر دیکھیں کہ تب کیا کھلا رہے گا۔',
        ]),
        ('دھیان رکھیں', [
            '2026-27 کا ریٹرن ٹیکس سال ختم ہونے (31 مارچ 2027) کے بعد ہی بھرا جا سکتا ہے۔ 25 دسمبر 2026 تک پورٹل پر 2026-27 کے فارم نہیں آئے تھے: بھرنے سے پہلے تاریخیں اور فیس وہاں جانچ لیں۔',
            'یہ تاریخیں اور رقمیں ایکٹ کو ہماری سمجھ سے پڑھ کر دی گئی ہیں۔ کوئی بھی ریٹرن 30 دن کے اندر ای ویریفائی ہونے پر ہی گنا جاتا ہے۔',
            'یہ صفحہ کچھ فائل نہیں کرتا، تاخیر کی معافی کا فیصلہ نہیں کرتا، اور 30 نومبر والے ٹرانسفر پرائسنگ معاملات نہیں دیکھتا۔',
        ]),
    ],
)

W = {}

E = {
    'Your 2026-27 return':
        'آپ کا 2026-27 کا ریٹرن',
    'Your income':
        'آپ کی آمدنی',
    'Salary, pension or other income':
        'تنخواہ، پنشن یا دوسری آمدنی',
    'Business, no audit':
        'کاروبار، بغیر آڈٹ',
    'Accounts audited':
        'حسابات کا آڈٹ ہوتا ہے',
    'Filed your 2026-27 return?':
        '2026-27 کا ریٹرن بھرا ہے؟',
    'Not yet':
        'ابھی نہیں',
    'If filed: need to change something?':
        'بھرا ہے تو: کچھ بدلنا ہے؟',
    'Correct a mistake or add income':
        'غلطی ٹھیک کرنی ہے یا آمدنی جوڑنی ہے',
    'Fee and interest':
        'فیس اور سود',
    'Total income for 2026-27':
        '2026-27 کی کل آمدنی',
    'Tax unpaid at the due date':
        'آخری تاریخ پر نہ چکایا ٹیکس',
    'Your tax less TDS and advance tax':
        'آپ کا ٹیکس، TDS اور پیشگی ٹیکس گھٹا کر',
    'Check another date':
        'کوئی اور تاریخ جانچیں',
    'Blank is today; pick a date to plan ahead':
        'خالی چھوڑیں تو آج کی تاریخ؛ آگے کی منصوبہ بندی کے لیے تاریخ چنیں',
    'Your routes':
        'آپ کے راستے',
    'Choose whether you filed your 2026-27 return.':
        'چنیں کہ آپ نے 2026-27 کا ریٹرن بھرا ہے یا نہیں۔',
    'Work out the late fee and interest':
        'لیٹ فیس اور سود نکالیں',
    'Work out the tax on an updated return':
        'اپ ڈیٹڈ ریٹرن پر ٹیکس نکالیں',
    '1 day left':
        '1 دن باقی',
    'today is the last day':
        'آج آخری دن ہے',
    'Every window for 2026-27 has closed.':
        '2026-27 کے سارے راستے بند ہو چکے ہیں۔',
    'Enter the tax unpaid at the due date to see the interest.':
        'سود دیکھنے کے لیے آخری تاریخ پر نہ چکایا ٹیکس ڈالیں۔',
    'An updated return can only add income or tax. A mistake that would lower your tax can’t be fixed this way.':
        'اپ ڈیٹڈ ریٹرن صرف آمدنی یا ٹیکس جوڑ سکتا ہے۔ جس غلطی سے آپ کا ٹیکس گھٹتا، وہ اس طرح ٹھیک نہیں ہو سکتی۔',
    'Route':
        'راستہ',
    'On this date':
        'اس تاریخ پر',
    'Cost':
        'خرچ',
    'Original return':
        'اصل ریٹرن',
    'Belated return (not filed)':
        'تاخیری ریٹرن (نہیں بھرا)',
    'Revised return (filed)':
        'نظرِ ثانی شدہ ریٹرن (بھرا ہوا)',
    'Updated return':
        'اپ ڈیٹڈ ریٹرن',
    'No fee':
        'کوئی فیس نہیں',
    'Fee by income':
        'آمدنی کے حساب سے فیس',
    'Fee by income, plus interest':
        'آمدنی کے حساب سے فیس، ساتھ میں سود',
}

P = [
    ('^Decides whether a fee is (−?₹[\\d,.]+) or (−?₹[\\d,.]+)$',
     'اس سے طے ہوتا ہے کہ فیس $1 ہوگی یا $2'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that \\(none if you weren’t required to file\\)$',
     '$2 تک کی آمدنی پر $1 اور اس سے زیادہ پر $3 (اگر ریٹرن بھرنا لازمی نہیں تھا تو کوئی فیس نہیں)'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that$',
     '$2 تک کی آمدنی پر $1 اور اس سے زیادہ پر $3'),
    ('^(\\d+) days left$',
     '$1 دن باقی'),
    ('^Nothing to file: (<em>|)your return stands(</em>|)$',
     'کچھ بھرنا نہیں ہے: $1آپ کا ریٹرن جیسا ہے ویسا رہے گا$2'),
    ('^Every window for 2026-27 has closed: (<em>|)speak to a chartered accountant(</em>|)$',
     '2026-27 کے سارے راستے بند ہو چکے ہیں: $1چارٹرڈ اکاؤنٹنٹ سے بات کریں$2'),
    ('^Tax year 2026-27 ends on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'ٹیکس سال 2026-27 $1 کو ختم ہوتا ہے: $2آپ کا ریٹرن $3 تک بھرنا ہے$4'),
    ('^Your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'آپ کا ریٹرن $1 تک بھرنا ہے: $2$3$4'),
    ('^A belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'تاخیری ریٹرن $1 تک کھلا ہے: $2$3$4'),
    ('^The belated window closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return or condonation(</em>|)$',
     'تاخیری ریٹرن کا وقت $1 کو ختم ہوا: $2اپ ڈیٹڈ ریٹرن یا تاخیر کی معافی$3'),
    ('^Revise your return: (<em>|)open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'اپنے ریٹرن پر نظرِ ثانی کریں: $1$2 تک کھلا$3'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return(</em>|)$',
     'نظرِ ثانی کا وقت $1 کو ختم ہوا: $2اپ ڈیٹڈ ریٹرن$3'),
    ('^A return for 2026-27 can go in only after the tax year ends, once the e-filing portal has the forms\\. File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '2026-27 کا ریٹرن ٹیکس سال ختم ہونے کے بعد ہی، ای فائلنگ پورٹل پر اس کے فارم آنے پر بھرا جا سکتا ہے۔ $1 تک بھریں تو نہ لیٹ فیس لگے گی، نہ دیر کا سود۔'),
    ('^File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '$1 تک بھریں تو نہ لیٹ فیس لگے گی، نہ دیر کا سود۔'),
    ('^The due date was (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. A return filed now carries a late fee of (.+?) \\(section 428\\(a\\)\\), plus interest of (1%) a month or part of a month on the tax unpaid at the due date \\(section 423\\)\\. See the (<a [^>]+>|)late filing fee calculator(</a>|)\\.$',
     'آخری تاریخ $1 تھی۔ اب بھرے گئے ریٹرن پر $2 لیٹ فیس (دفعہ 428(a)) لگتی ہے، اور آخری تاریخ پر نہ چکائے ٹیکس پر ہر مہینے یا اس کے حصے کے لیے $3 سود (دفعہ 423)۔ $4لیٹ فائلنگ فیس کیلکولیٹر$5 دیکھیں۔'),
    ('^An updated return \\(section 263\\(6\\)\\) for 2026-27 is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. It must add tax: it can’t lower your tax or raise a refund, and there is one per year\\. Filed by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), it costs additional tax of (\\d+%) of the tax and interest \\(section 267\\(5\\)\\)\\. See the (<a [^>]+>|)updated return calculator(</a>|)\\.$',
     '2026-27 کا اپ ڈیٹڈ ریٹرن (دفعہ 263(6)) $1 تک کھلا ہے۔ اس میں ٹیکس بڑھنا چاہیے: یہ آپ کا ٹیکس نہیں گھٹا سکتا، ریفنڈ نہیں بڑھا سکتا، اور سال میں ایک ہی ہوتا ہے۔ $2 تک بھریں تو ٹیکس اور سود کا $3 اضافی ٹیکس لگتا ہے (دفعہ 267(5))۔ $4اپ ڈیٹڈ ریٹرن کیلکولیٹر$5 دیکھیں۔'),
    ('^Filing after condonation: with a refund to claim or a loss to carry forward, and genuine hardship, you can ask for condonation of the delay and file only once it is approved\\. See (<a [^>]+>|)filing after condonation(</a>|) in the return filing guide\\.$',
     'تاخیر کی معافی کے بعد ریٹرن: ریفنڈ لینا ہو یا نقصان آگے لے جانا ہو، اور حقیقی مجبوری ہو، تو آپ تاخیر کی معافی (condonation) مانگ سکتے ہیں اور منظوری کے بعد ہی ریٹرن بھر سکتے ہیں۔ ریٹرن فائلنگ گائیڈ میں $1تاخیر کی معافی کے بعد فائلنگ$2 دیکھیں۔'),
    ('^No fee if you revise by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year\\. After that, the fee is (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1 تک نظرِ ثانی کریں تو کوئی فیس نہیں؛ یہ ٹیکس سال ختم ہونے کے نو مہینے بعد کی تاریخ ہے۔ اس کے بعد فیس $2 ہے (دفعہ 428(b))۔'),
    ('^Revised after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year, it carries a fee of (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1 کے بعد، یعنی ٹیکس سال ختم ہونے کے نو مہینے بعد، نظرِ ثانی شدہ ریٹرن پر $2 فیس لگتی ہے (دفعہ 428(b))۔'),
    ('^A revised return replaces the one you filed: income, deductions, TDS credits or details\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'نظرِ ثانی شدہ ریٹرن آپ کے بھرے ریٹرن کی جگہ لیتا ہے: آمدنی، کٹوتیاں، TDS کریڈٹ یا تفصیلات۔ $1نظرِ ثانی شدہ ریٹرن جانچ$2 دیکھیں۔'),
    ('^If you find a mistake, a revised return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'کوئی غلطی ملے تو نظرِ ثانی شدہ ریٹرن $1 تک کھلا ہے۔ $2نظرِ ثانی شدہ ریٹرن جانچ$3 دیکھیں۔'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. If you find income you left out, an updated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'نظرِ ثانی کا وقت $1 کو ختم ہوا۔ کوئی چھوٹی آمدنی ملے تو اپ ڈیٹڈ ریٹرن $2 تک کھلا ہے۔'),
    ('^The updated return window ran until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. After that, the department can still reassess\\.$',
     'اپ ڈیٹڈ ریٹرن کا وقت $1 تک تھا۔ اس کے بعد بھی محکمہ دوبارہ تشخیص کر سکتا ہے۔'),
    ('^Miss it and a belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), with a late fee of (.+?) \\(section 428\\(a\\)\\), plus (1%) a month on unpaid tax \\(section 423\\)\\.$',
     'تاریخ نکل گئی تو تاخیری ریٹرن $1 تک کھلا ہے، $2 لیٹ فیس (دفعہ 428(a)) اور نہ چکائے ٹیکس پر $3 ماہانہ سود (دفعہ 423) کے ساتھ۔'),
    ('^Interest on (−?₹[\\d,.]+) unpaid: (−?₹[\\d,.]+) for (\\d+) months? to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), and (−?₹[\\d,.]+) if you file on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 بقایا ٹیکس پر سود: $4 تک $3 مہینوں کا $2، اور $6 کو بھریں تو $5۔'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) \\(after a filed return, possibly only from the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): check the portal\\)$',
     '$1 تک کھلا (بھرے ہوئے ریٹرن کے بعد شاید $2 کے اگلے دن سے ہی: پورٹل پر جانچیں)'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 تک کھلا'),
    ('^Closed since (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 سے بند'),
    ('^From the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 کے اگلے دن سے'),
    ('^(₹[\\d,]+) fee, plus interest$',
     '$1 فیس، ساتھ میں سود'),
    ('^(₹[\\d,]+) fee$',
     '$1 فیس'),
    ('^No fee to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 تک کوئی فیس نہیں'),
    ('^(\\d+%) to (\\d+%) more tax$',
     '$1 سے $2 تک اضافی ٹیکس'),
    ('^(\\d+%) more tax$',
     '$1 اضافی ٹیکس'),
    ('^Checked as on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. E-verify any return within (\\d+) days, or it counts as not filed\\. Information, not advice: for a year under assessment, ask a chartered accountant\\.$',
     '$1 کی تاریخ پر جانچا گیا۔ کوئی بھی ریٹرن $2 دن کے اندر ای ویریفائی کریں، ورنہ وہ نہ بھرا مانا جاتا ہے۔ یہ معلومات ہے، مشورہ نہیں: جس سال کا تشخیص چل رہا ہو، اس کے لیے چارٹرڈ اکاؤنٹنٹ سے پوچھیں۔'),
    ('^My 2026-27 return routes: (.+)$',
     '2026-27 کے ریٹرن کے لیے میرے راستے: $1'),
]
