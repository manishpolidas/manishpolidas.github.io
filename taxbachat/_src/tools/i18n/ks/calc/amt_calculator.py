"""ks page ks/amt-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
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
    title='متبادل کم از کم ٹیکس (AMT) کیلکولیٹر: فرم، LLP تہٕ بیٚین خٲطرٕ' + " | " + C.SITE_NAME,
    desc='دفعہ 206(2) تحت 2026-27 ہُک متبادل کم از کم ٹیکس: ایڈجسٹ کرنہٕ آمٕژ کُل آمدنی، عام ٹیکسس سٟتۍ موازنہ، تہٕ بروٚنٛہہ نِنہٕ یِنہٕ وول کریڈٹ۔',
    blurb='منافعس پؠٹھ کٹوتی ہیوَن وٲلۍ فرم، LLP، کوآپریٹو سوسائٹی یا فردٕ خٲطرٕ: متبادل کم از کم ٹیکس، کیا یہ چھُ عام ٹیکسہٕ کھوتہٕ زیادٕ، تہٕ بروٚنٛہہ گژھن وول کریڈٹ۔',
    h1='متبادل کم از کم ٹیکس (AMT) کیلکولیٹر',
    lede='منافعس پؠٹھ کٹوتی ہیوَن وٲلۍ فرم، LLP، کوآپریٹو سوسائٹی یا فردس پَزِ ایڈجسٹ کرنہٕ آمٕژ کُل آمدنی ہُک کم از کم {rate} ٹیکس دِیُن۔ ؤرِیُک حساب درج کٔرِو تہٕ وُچھِو زِ کیا AMT چھُ تُہٕنٛدِس عام ٹیکسہٕ کھوتہٕ زیادٕ، تہٕ کوٚتاہ کریڈٹ چھُ بچان۔'.format(**R),
    small='ٹیکس ؤری 2026-27، رہٲیشی، ساری آمدنی عام شرحن پؠٹھ (خاص شرحٕچ سرمایہ منافع نہٕ)، تہٕ کانٛہہ غٲر مُلکی ٹیکس کریڈٹ نہٕ۔ عام ٹیکسس تہٕ AMT دۄشوَنٕے منٛز چھُ سرچارج (مارجنل ریلیفس سٟتۍ) تہٕ سیس شٲمِل، یِتھہٕ پٲٹھۍ ریٹرن فارمن منٛز چھُ آمُت؛ چارٹرڈ اکاؤنٹنٹس نِشہِ کٔرِو تصدیق۔' + ' ' + SHORT,
    secs=[
        ('یہ کِتھہٕ پٲٹھۍ چھُ کٲم کران', [
            'ایڈجسٹ کرنہٕ آمٕژ کُل آمدنی: کُل آمدنی، اَتھ منٛز دفعہ 138 پؠٹھہٕ 152 (149 نہٕ) ہٕنٛز کٹوتی جوڑِتھ، تہٕ دفعہ 46 ہٕنٛزِ کٹوتی منٛزٕ سُہ فرسودگی کٔڈِتھ یُس تِمن اثاثن ملہِ ہے (دفعہ 206(2)(b)(i))۔',
            'AMT: ایڈجسٹ کرنہٕ آمٕژ کُل آمدنی ہُک {rate}؛ کوآپریٹو سوسائٹی خٲطرٕ {coop}، تہٕ صرف بدلاونہٕ لایق غٲر مُلکی کرنسی منٛز کماونہٕ وٲلۍ IFSC یونٹ خٲطرٕ {ifsc}۔ عام ٹیکسہٕ ہیٚوے چھِ سرچارج تہٕ سیس جُڑان۔'.format(**R),
            'کُس دِیو: اگر عام ٹیکس چھُ AMT کھوتہٕ کم، توٚہۍ دِیو AMT (دفعہ 206(2)(a))۔',
            'کریڈٹ: عام ٹیکسہٕ کھوتہٕ زیادٕ دِتھ AMT بنان کریڈٹ۔ پَتہٕ کُنہِ ؤرِیہٕ، ییلہِ عام ٹیکس AMT کھوتہٕ زیادٕ آسہِ، تَتھ فرقس تام چھُ یہ ایڈجسٹ گژھان، زیادٕ کھوتہٕ زیادٕ {yrs} ٹیکس ؤری۔ اَتھ پؠٹھ چھُنہٕ سود میلان۔'.format(**R),
        ]),
        ('یہ کٔمِس پؠٹھ چھُنہٕ لاگو', [
            'یُس دفعہ 138 پؠٹھہٕ 152 (149 ترٲوِتھ) یا دفعہ 46 تحت کانٛہہ کٹوتی چھُنہٕ ہیوان۔',
            'نوٚو ٹیکس نظام (دفعہ 202)، تہٕ دفعہ 203 یا 204 ہٕنٛز شرح ژارَن وٲجِنۍ کوآپریٹو سوسائٹی (یہ کیلکولیٹر چھُ سوسائٹی عام شرحن پؠٹھ ہیوان)۔',
            'سُہ فرد یا HUF یُس سٕنٛز ایڈجسٹ کرنہٕ آمٕژ کُل آمدنی {free} تام چھےٚ۔'.format(**R),
            'کمپنیہٕ: تِمن پؠٹھ چھُ اَمہِ بدلہٕ بُک پرافٹس پؠٹھ کم از کم متبادل ٹیکس (MAT) لگان (دفعہ 206(1))۔',
        ]),
        ('سوال', [
            'LLP کیازِ دِیہِ AMT؟ اسٹارٹ اپ کٹوتی (دفعہ 140) ہیوَن وٲجِنۍ LLP ہُک عام ٹیکس ہیٚکہِ AMT کھوتہٕ واریاہ بوٚن گٔژھِتھ۔ تیلہِ دِیہِ یہ AMT، تہٕ زیادٕ دِتھ رقم یِیہِ پَتہٕ کریڈٹ بٔنِتھ واپس کامہِ۔',
            'کیا رپورٹ چھےٚ ضروری؟ آ: مقررہ تٲریخہِ برونٛہہ Form No. 67 (رول 138) منٛز اکاؤنٹنٹ سٕنٛز رپورٹ (دفعہ 206(2)(j))۔',
            'یَتھ ؤرِیس منٛز AMT لاگو نہٕ آسہِ، کیا تَتھ منٛز ہیٚکو پرون کریڈٹ استعمال کٔرِتھ؟ آ، عام ٹیکسہٕ منٛزٕ AMT کٔڈِتھ یُس بچہِ تَتھ تام (دفعہ 206(2)(i))۔',
        ]),
    ],
)

W = {}

E = {
    'Who pays':
        'کُس چھُ دِوان',
    'You are':
        'توٚہۍ چھِو',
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
        'پرون نظام',
    'New regime':
        'نوٚو نظام',
    'Individuals and HUFs only':
        'صرف فرد تہٕ HUF',
    'Age on 31 March 2027':
        '31 مارچ 2027 عمر',
    'Individuals only':
        'صرف فرد',
    'A unit in an IFSC, earning only in convertible foreign exchange?':
        'کیا توٚہۍ چھِو IFSC منٛز یُتھ یونٹ یُس صرف بدلاونہٕ لایق غٲر مُلکی کرنسی منٛز کماوان چھُ؟',
    'Tax year 2026-27':
        'ٹیکس ؤری 2026-27',
    'Total income':
        'کُل آمدنی',
    'After all deductions':
        'سارِنٕے کٹوتین پَتہٕ',
    'Deductions under sections 138 to 152':
        'دفعہ 138 پؠٹھہٕ 152 تحت کٹوتی',
    'Startup, infrastructure and other profit deductions (old 80-IA to 80RRB), not section 149':
        'اسٹارٹ اپ، بنیٲدی ڈھانٛچہٕ تہٕ منافعس پؠٹھ بیٚیہِ کٹوتی (پرٲنۍ 80-IA پؠٹھہٕ 80RRB)، دفعہ 149 نہٕ',
    'Section 46 deduction':
        'دفعہ 46 ہٕنٛز کٹوتی',
    'Capital spending of a specified business (old 35AD)':
        'مخصوص کاروبارُک سرمایہ خرچ (پرون 35AD)',
    'Depreciation those assets would have got':
        'یُس فرسودگی تِمن اثاثن ملہِ ہے',
    'Under section 33':
        'دفعہ 33 تحت',
    'AMT credit from earlier years':
        'گۄڈنِکیٚن ؤرین ہُک AMT کریڈٹ',
    'AMT credit brought forward':
        'بروٚنٛہہ اَنہٕ آمُت AMT کریڈٹ',
    'Your alternate minimum tax':
        'تُہُنٛد متبادل کم از کم ٹیکس',
    'Enter your total income and the deductions you claimed.':
        'پنٕنۍ کُل آمدنی تہٕ ہیٚژمٕژ کٹوتی درج کٔرِو۔',
    'Firm, company or sole proprietor: tax compared':
        'فرم، کمپنی یا اکیلہٕ مالِک: ٹیکسُک موازنہ',
    'Tax saved by the section 46 write-off':
        'دفعہ 46 ہٕنٛزِ پوٗرِ کٹوتی سٟتۍ ٹیکس بچت',
    'Work out your advance tax':
        'پنُن ایڈوانس ٹیکس کٔڈِو',
    'AMT applies only if you claim a deduction under sections 138 to 152 (other than 149) or section 46 (section 206(2)(c)).':
        'AMT چھُ تیلہِ لاگو ییلہِ توٚہۍ دفعہ 138 پؠٹھہٕ 152 (149 ترٲوِتھ) یا دفعہ 46 تحت کٹوتی ہیٚیو (دفعہ 206(2)(c))۔',
    'AMT doesn’t apply in the new regime (section 206(2)(d)(ii)).':
        'نٔوِس ٹیکس نظامس منٛز چھُنہٕ AMT لاگو (دفعہ 206(2)(d)(ii))۔',
    'Adjusted total income':
        'ایڈجسٹ کرنہٕ آمٕژ کُل آمدنی',
    'Regular tax':
        'عام ٹیکس',
    'Tax payable':
        'دِنہٕ لایق ٹیکس',
    'AMT credit made this year':
        'یَتھ ؤرِیس بنیوو AMT کریڈٹ',
    'AMT credit set off this year':
        'یَتھ ؤرِیس ایڈجسٹ کرنہٕ آمُت AMT کریڈٹ',
    'AMT credit carried forward':
        'بروٚنٛہہ نِنہٕ آمُت AMT کریڈٹ',
    'As you entered':
        'یِتھہٕ پٲٹھۍ توٚہۍ درج کوٚر',
    'Add: deductions under sections 138 to 152':
        'جوڑِو: دفعہ 138 پؠٹھہٕ 152 ہٕنٛز کٹوتی',
    'Section 206(2)(b)(i)(I)':
        'دفعہ 206(2)(b)(i)(I)',
    'Add: section 46 deduction less depreciation':
        'جوڑِو: دفعہ 46 ہٕنٛز کٹوتی، فرسودگی کٔڈِتھ',
    'Section 206(2)(b)(i)':
        'دفعہ 206(2)(b)(i)',
    'Regular tax, with surcharge and cess':
        'عام ٹیکس، سرچارج تہٕ سیس سٟتۍ',
    'On total income':
        'کُل آمدنی پؠٹھ',
    'AMT, with surcharge and cess':
        'AMT، سرچارج تہٕ سیس سٟتۍ',
    'Less: AMT credit set off':
        'کٔڈِو: ایڈجسٹ کرنہٕ آمُت AMT کریڈٹ',
    'Up to regular tax less AMT, section 206(2)(g)':
        'عام ٹیکسہٕ منٛزٕ AMT کٔڈِتھ یُس بچہِ تَتھ تام، دفعہ 206(2)(g)',
    'AMT, section 206(2)(a)':
        'AMT، دفعہ 206(2)(a)',
    'You need an accountant’s report in Form No. 67 (rule 138) before the due date (section 206(2)(j)).':
        'مقررہ تٲریخہِ برونٛہہ Form No. 67 (رول 138) منٛز اکاؤنٹنٹ سٕنٛز رپورٹ چھےٚ ضروری (دفعہ 206(2)(j))۔',
    'No credit can be set off this year: regular tax is not more than AMT.':
        'یَتھ ؤرِیس ہیٚکہِ نہٕ کانٛہہ کریڈٹ ایڈجسٹ گٔژھِتھ: عام ٹیکس چھُنہٕ AMT کھوتہٕ زیادٕ۔',
    'Regular tax is worked out in the old regime, at slab rates.':
        'عام ٹیکس چھُ پرٲنِس نظامس منٛز، سلیب شرحن پؠٹھ کڈنہٕ آمُت۔',
    'No interest is paid on AMT credit (section 206(2)(f)).':
        'AMT کریڈٹس پؠٹھ چھُنہٕ کانٛہہ سود میلان (دفعہ 206(2)(f))۔',
}

P = [
    ('^You pay alternate minimum tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'توٚہۍ دِیو متبادل کم از کم ٹیکس: $1$2$3'),
    ('^You pay regular tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'توٚہۍ دِیو عام ٹیکس: $1$2$3'),
    ('^That is (−?₹[\\d,.]+) more than your regular tax of (−?₹[\\d,.]+)\\. The (−?₹[\\d,.]+) is a credit for later years, when regular tax is more than AMT, for up to (\\d+) tax years\\.$',
     'یہ چھُ تُہٕنٛدِس $2 ہٕنٛدِس عام ٹیکسہٕ کھوتہٕ $1 زیادٕ۔ یہ $3 چھُ پَتہٕ کیٚن ؤرین خٲطرٕ کریڈٹ، ییلہِ عام ٹیکس AMT کھوتہٕ زیادٕ آسہِ، زیادٕ کھوتہٕ زیادٕ $4 ٹیکس ؤری۔'),
    ('^AMT doesn’t apply: your adjusted total income is not more than (−?₹[\\d,.]+) \\(section 206\\(2\\)\\(d\\)\\(iii\\)\\)\\.$',
     'AMT چھُنہٕ لاگو: تُہٕنٛز ایڈجسٹ کرنہٕ آمٕژ کُل آمدنی چھےٚ نہٕ $1 کھوتہٕ زیادٕ (دفعہ 206(2)(d)(iii))۔'),
    ('^Regular tax of (−?₹[\\d,.]+) is not less than AMT of (−?₹[\\d,.]+), so AMT is not due\\.$',
     '$1 ہُک عام ٹیکس چھُنہٕ $2 ہٕنٛدِس AMT کھوتہٕ کم، تَوَے چھُنہٕ AMT دِنہٕ لایق۔'),
    ('^AMT at ([\\d.]+%)$',
     '$1 شرحس پؠٹھ AMT'),
    ('^([\\d.]+%) of adjusted total income$',
     'ایڈجسٹ کرنہٕ آمٕژ کُل آمدنی ہُک $1'),
    ('^(Adjusted total income|Regular tax|AMT at [\\d.]+%|Tax payable|AMT credit made this year|AMT credit set off this year|AMT credit carried forward): (.+)$',
     '$1: $2'),
]
