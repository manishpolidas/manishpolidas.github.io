"""ur page ur/amt-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/amt.py (the form) and static/t/amt.js (the result). Figures come from
TB.tax.AMT in static/tax.js through tools.amt."""
import config as C

from tools.amt import amt as _amt, pc as _pc
from tools.i18n.engine import inr as _inr
from ..ui import SHORT

_A = _amt()["A"]
R = dict(rate=_pc(_A["rate"]), coop=_pc(_A["coop"]), ifsc=_pc(_A["ifsc"]), free=_inr(_A["freeUpto"]), yrs=_A["carryYears"])

PAGE = dict(
    name='متبادل کم از کم ٹیکس (AMT) کیلکولیٹر',
    title='متبادل کم از کم ٹیکس (AMT) کیلکولیٹر: فرم، LLP اور دوسروں کے لیے' + " | " + C.SITE_NAME,
    desc='دفعہ 206(2) کے تحت 2026-27 کا متبادل کم از کم ٹیکس: ایڈجسٹ شدہ کل آمدنی، معمول کے ٹیکس سے موازنہ، اور آگے لے جایا جانے والا کریڈٹ۔',
    blurb='منافع پر کٹوتی لینے والی فرم، LLP، کوآپریٹو سوسائٹی یا فرد کے لیے: متبادل کم از کم ٹیکس، کیا یہ معمول کے ٹیکس سے زیادہ ہے، اور آگے جانے والا کریڈٹ۔',
    h1='متبادل کم از کم ٹیکس (AMT) کیلکولیٹر',
    lede='منافع پر کٹوتی لینے والی فرم، LLP، کوآپریٹو سوسائٹی یا فرد کو ایڈجسٹ شدہ کل آمدنی کا کم از کم {rate} ٹیکس دینا ہوتا ہے۔ سال کے اعداد درج کریں اور دیکھیں کہ AMT آپ کے معمول کے ٹیکس سے زیادہ ہے یا نہیں، اور کتنا کریڈٹ بچتا ہے۔'.format(**R),
    small='ٹیکس سال 2026-27، مقیم، ساری آمدنی عام شرحوں پر (خاص شرح والا سرمایہ جاتی منافع نہیں)، اور کوئی غیر ملکی ٹیکس کریڈٹ نہیں۔ معمول کے ٹیکس اور AMT دونوں میں سرچارج (مارجنل ریلیف کے ساتھ) اور سیس شامل ہے، جیسا ریٹرن فارموں میں ہوتا آیا ہے؛ چارٹرڈ اکاؤنٹنٹ سے تصدیق کریں۔' + ' ' + SHORT,
    secs=[
        ('یہ کیسے کام کرتا ہے', [
            'ایڈجسٹ شدہ کل آمدنی: کل آمدنی، اس میں دفعات 138 سے 152 (149 نہیں) کی کٹوتیاں جوڑ کر، اور دفعہ 46 کی کٹوتی میں سے وہ فرسودگی گھٹا کر جو ان اثاثوں کو ملتی (دفعہ 206(2)(b)(i))۔',
            'AMT: ایڈجسٹ شدہ کل آمدنی کا {rate}؛ کوآپریٹو سوسائٹی کے لیے {coop}، اور صرف قابلِ تبدیل غیر ملکی کرنسی میں کمانے والی IFSC اکائی کے لیے {ifsc}۔ معمول کے ٹیکس کی طرح سرچارج اور سیس جڑتے ہیں۔'.format(**R),
            'کون سا دیتے ہیں: اگر معمول کا ٹیکس AMT سے کم ہے تو آپ AMT دیتے ہیں (دفعہ 206(2)(a))۔',
            'کریڈٹ: معمول کے ٹیکس سے زیادہ دیا گیا AMT کریڈٹ بنتا ہے۔ بعد کے کسی سال میں، جب معمول کا ٹیکس AMT سے زیادہ ہو، اس فرق تک اس کی ایڈجسٹمنٹ ہوتی ہے، زیادہ سے زیادہ {yrs} ٹیکس سال۔ اس پر سود نہیں ملتا۔'.format(**R),
        ]),
        ('یہ کس پر لاگو نہیں ہوتا', [
            'جو دفعات 138 سے 152 (149 کے سوا) یا دفعہ 46 کے تحت کوئی کٹوتی نہیں لیتا۔',
            'نیا ٹیکس نظام (دفعہ 202)، اور دفعہ 203 یا 204 کی شرح چننے والی کوآپریٹو سوسائٹی (یہ کیلکولیٹر سوسائٹی کو عام شرحوں پر لیتا ہے)۔',
            'وہ فرد یا HUF جس کی ایڈجسٹ شدہ کل آمدنی {free} تک ہے۔'.format(**R),
            'کمپنیاں: ان پر اس کی جگہ بک پرافٹ پر کم از کم متبادل ٹیکس (MAT) لگتا ہے (دفعہ 206(1))۔',
        ]),
        ('سوالات', [
            'LLP کیوں AMT دے گی؟ اسٹارٹ اپ کٹوتی (دفعہ 140) لینے والی LLP کا معمول کا ٹیکس AMT سے کافی نیچے جا سکتا ہے۔ تب وہ AMT دیتی ہے، اور زائد رقم بعد میں کریڈٹ کے طور پر واپس کام آتی ہے۔',
            'کیا رپورٹ چاہیے؟ ہاں: مقررہ تاریخ سے پہلے Form No. 67 (رول 138) میں اکاؤنٹنٹ کی رپورٹ (دفعہ 206(2)(j))۔',
            'جس سال AMT لاگو نہ ہو، کیا اس میں پرانا کریڈٹ استعمال ہو سکتا ہے؟ ہاں، معمول کے ٹیکس میں سے AMT گھٹا کر جو بچے اس تک (دفعہ 206(2)(i))۔',
        ]),
    ],
)

W = {}

E = {
    'Who pays':
        'کون دیتا ہے',
    'You are':
        'آپ ہیں',
    'An individual':
        'فرد',
    'An HUF':
        'HUF',
    'A firm or LLP':
        'فرم یا LLP',
    'A co-operative society':
        'کوآپریٹو سوسائٹی',
    'Tax regime':
        'ٹیکس نظام',
    'Old regime':
        'پرانا نظام',
    'New regime':
        'نیا نظام',
    'Individuals and HUFs only':
        'صرف افراد اور HUF',
    'Age on 31 March 2027':
        '31 مارچ 2027 کو عمر',
    'Individuals only':
        'صرف افراد',
    'A unit in an IFSC, earning only in convertible foreign exchange?':
        'کیا آپ IFSC میں ایسی اکائی ہیں جو صرف قابلِ تبدیل غیر ملکی کرنسی میں کماتی ہے؟',
    'Tax year 2026-27':
        'ٹیکس سال 2026-27',
    'Total income':
        'کل آمدنی',
    'After all deductions':
        'تمام کٹوتیوں کے بعد',
    'Deductions under sections 138 to 152':
        'دفعات 138 سے 152 کے تحت کٹوتیاں',
    'Startup, infrastructure and other profit deductions (old 80-IA to 80RRB), not section 149':
        'اسٹارٹ اپ، بنیادی ڈھانچے اور منافع پر دوسری کٹوتیاں (پرانی 80-IA سے 80RRB)، دفعہ 149 نہیں',
    'Section 46 deduction':
        'دفعہ 46 کی کٹوتی',
    'Capital spending of a specified business (old 35AD)':
        'مخصوص کاروبار کا سرمایہ جاتی خرچ (پرانی 35AD)',
    'Depreciation those assets would have got':
        'ان اثاثوں کو ملنے والی فرسودگی',
    'Under section 33':
        'دفعہ 33 کے تحت',
    'AMT credit from earlier years':
        'پچھلے برسوں کا AMT کریڈٹ',
    'AMT credit brought forward':
        'آگے لایا گیا AMT کریڈٹ',
    'Your alternate minimum tax':
        'آپ کا متبادل کم از کم ٹیکس',
    'Enter your total income and the deductions you claimed.':
        'اپنی کل آمدنی اور لی گئی کٹوتیاں درج کریں۔',
    'Firm, company or sole proprietor: tax compared':
        'فرم، کمپنی یا واحد مالک: ٹیکس کا موازنہ',
    'Tax saved by the section 46 write-off':
        'دفعہ 46 کی پوری کٹوتی سے ٹیکس کی بچت',
    'Work out your advance tax':
        'اپنا ایڈوانس ٹیکس نکالیں',
    'AMT applies only if you claim a deduction under sections 138 to 152 (other than 149) or section 46 (section 206(2)(c)).':
        'AMT تبھی لاگو ہوتا ہے جب آپ دفعات 138 سے 152 (149 کے سوا) یا دفعہ 46 کے تحت کٹوتی لیں (دفعہ 206(2)(c))۔',
    'AMT doesn’t apply in the new regime (section 206(2)(d)(ii)).':
        'نئے ٹیکس نظام میں AMT لاگو نہیں ہوتا (دفعہ 206(2)(d)(ii))۔',
    'Adjusted total income':
        'ایڈجسٹ شدہ کل آمدنی',
    'Regular tax':
        'معمول کا ٹیکس',
    'Tax payable':
        'قابلِ ادا ٹیکس',
    'AMT credit made this year':
        'اس سال بنا AMT کریڈٹ',
    'AMT credit set off this year':
        'اس سال ایڈجسٹ کیا گیا AMT کریڈٹ',
    'AMT credit carried forward':
        'آگے لے جایا گیا AMT کریڈٹ',
    'As you entered':
        'جیسا آپ نے درج کیا',
    'Add: deductions under sections 138 to 152':
        'جوڑیں: دفعات 138 سے 152 کی کٹوتیاں',
    'Section 206(2)(b)(i)(I)':
        'دفعہ 206(2)(b)(i)(I)',
    'Add: section 46 deduction less depreciation':
        'جوڑیں: دفعہ 46 کی کٹوتی، فرسودگی گھٹا کر',
    'Section 206(2)(b)(i)':
        'دفعہ 206(2)(b)(i)',
    'Regular tax, with surcharge and cess':
        'معمول کا ٹیکس، سرچارج اور سیس سمیت',
    'On total income':
        'کل آمدنی پر',
    'AMT, with surcharge and cess':
        'AMT، سرچارج اور سیس سمیت',
    'Less: AMT credit set off':
        'گھٹائیں: ایڈجسٹ کیا گیا AMT کریڈٹ',
    'Up to regular tax less AMT, section 206(2)(g)':
        'معمول کے ٹیکس میں سے AMT گھٹا کر جو بچے اس تک، دفعہ 206(2)(g)',
    'AMT, section 206(2)(a)':
        'AMT، دفعہ 206(2)(a)',
    'You need an accountant’s report in Form No. 67 (rule 138) before the due date (section 206(2)(j)).':
        'مقررہ تاریخ سے پہلے Form No. 67 (رول 138) میں اکاؤنٹنٹ کی رپورٹ چاہیے (دفعہ 206(2)(j))۔',
    'No credit can be set off this year: regular tax is not more than AMT.':
        'اس سال کوئی کریڈٹ ایڈجسٹ نہیں ہو سکتا: معمول کا ٹیکس AMT سے زیادہ نہیں ہے۔',
    'Regular tax is worked out in the old regime, at slab rates.':
        'معمول کا ٹیکس پرانے نظام میں، سلیب کی شرحوں پر نکالا گیا ہے۔',
    'No interest is paid on AMT credit (section 206(2)(f)).':
        'AMT کریڈٹ پر کوئی سود نہیں ملتا (دفعہ 206(2)(f))۔',
}

P = [
    ('^You pay alternate minimum tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'آپ متبادل کم از کم ٹیکس دیں گے: $1$2$3'),
    ('^You pay regular tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'آپ معمول کا ٹیکس دیں گے: $1$2$3'),
    ('^That is (−?₹[\\d,.]+) more than your regular tax of (−?₹[\\d,.]+)\\. The (−?₹[\\d,.]+) is a credit for later years, when regular tax is more than AMT, for up to (\\d+) tax years\\.$',
     'یہ آپ کے $2 کے معمول کے ٹیکس سے $1 زیادہ ہے۔ یہ $3 بعد کے برسوں کے لیے کریڈٹ ہے، جب معمول کا ٹیکس AMT سے زیادہ ہو، زیادہ سے زیادہ $4 ٹیکس سال۔'),
    ('^AMT doesn’t apply: your adjusted total income is not more than (−?₹[\\d,.]+) \\(section 206\\(2\\)\\(d\\)\\(iii\\)\\)\\.$',
     'AMT لاگو نہیں ہوتا: آپ کی ایڈجسٹ شدہ کل آمدنی $1 سے زیادہ نہیں ہے (دفعہ 206(2)(d)(iii))۔'),
    ('^Regular tax of (−?₹[\\d,.]+) is not less than AMT of (−?₹[\\d,.]+), so AMT is not due\\.$',
     '$1 کا معمول کا ٹیکس $2 کے AMT سے کم نہیں ہے، اس لیے AMT واجب نہیں۔'),
    ('^AMT at ([\\d.]+%)$',
     '$1 کی شرح پر AMT'),
    ('^([\\d.]+%) of adjusted total income$',
     'ایڈجسٹ شدہ کل آمدنی کا $1'),
    ('^(Adjusted total income|Regular tax|AMT at [\\d.]+%|Tax payable|AMT credit made this year|AMT credit set off this year|AMT credit carried forward): (.+)$',
     '$1: $2'),
]
