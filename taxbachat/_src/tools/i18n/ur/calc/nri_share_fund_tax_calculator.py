"""ur page ur/nri-share-fund-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/nri_share_fund.py (the form and the page) and static/t/nri-share-fund.js (the result).
The rates and the yearly exemption in PAGE come from static/tax.js through taxjs, as on the English page."""
import config as C
from taxjs import F, rupees

from ..ui import SHORT

def _r(x):
    return f"{round(x * 100, 2):g}%"


_ST, _LT, _TOP = _r(F.special["stcg111a"]), _r(F.special["ltcg112a"]), _r(F.slabs[-1][2])
_EX = rupees(F.L["ltcgExempt"]).replace(" lakh", ' لاکھ')

PAGE = dict(
    name='شیئرز اور میوچول فنڈز پر NRI کا ٹیکس',
    title='بھارتی شیئرز اور میوچول فنڈز پر NRI کا ٹیکس: ٹیکس، TDS اور ریفنڈ' + " | " + C.SITE_NAME,
    desc='NRI کے طور پر بھارتی شیئرز یا میوچول فنڈز بیچے؟ غیر مقیم کے طور پر ٹیکس، بنیادی چھوٹ یا ریبیٹ کیوں نہیں، اور TDS کا ریفنڈ یا باقی ٹیکس دیکھیں۔',
    blurb='بھارتی شیئرز اور میوچول فنڈز کے منافع پر غیر مقیم کا ٹیکس، منافع پر بنیادی چھوٹ کی حد اور ریبیٹ کے بغیر، TDS سے ملا کر: آپ کا ریفنڈ یا باقی ٹیکس۔',
    h1='بھارتی شیئرز اور میوچول فنڈز پر NRI کا ٹیکس: ٹیکس، TDS اور ریفنڈ',
    lede='اگر پورا سال آپ غیر مقیم (non-resident) رہے اور بھارتی شیئرز یا میوچول فنڈ کے یونٹ بیچے، تو قسم کے حساب سے اپنا منافع، دوسری بھارتی آمدنی اور TDS درج کریں۔ آپ کو غیر مقیم کے طور پر ٹیکس، اتنی ہی آمدنی والے مقیم کا ٹیکس، اور یہ نظر آئے گا کہ ریفنڈ ملنا ہے یا ٹیکس باقی ہے۔',
    small=('ٹیکس سال {ty}، ایسا فرد جو پورا سال غیر مقیم رہا، منافع پہلے سے روپے میں نکالا ہوا، اور ٹیکس معاہدے (treaty) کی کوئی رعایت نہیں۔ سرچارج (surcharge) اور 4% سیس (cess) شامل ہیں۔ مقیم والا عدد 60 سال سے کم عمر کے مقیم کا ہے۔').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR) + " " + SHORT,
    secs=[
        ('غیر مقیم کا ٹیکس کیسے نکلتا ہے', [
            ('شرحیں مقیم جیسی ہی: لسٹڈ شیئرز اور ایکویٹی فنڈز کا قلیل مدتی منافع {st} (دفعہ 196)؛ طویل مدتی منافع میں سال کے {ex} سے اوپر کے حصے پر {lt} (دفعہ 198)؛ دیگر طویل مدتی منافع {lt} (دفعہ 197)؛ باقی قلیل مدتی منافع سلیب کی شرح سے۔').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'منافع پر بنیادی چھوٹ نہیں: دفعہ 196(2)، 197(2) اور 198(3) بچی ہوئی بنیادی چھوٹ کی حد سے یہ منافع گھٹانے کی سہولت صرف “مقیم فرد یا ہندو غیر منقسم خاندان” کو دیتی ہیں۔',
            'ریبیٹ نہیں: دفعہ 156 “بھارت میں مقیم فرد” کے لیے ہے، اس لیے غیر مقیم کو کسی بھی نظام میں یہ نہیں ملتی۔',
            'بڑی آمدنی پر سرچارج (surcharge)، ان منافع پر کبھی 15% سے زیادہ نہیں، پھر 4% صحت اور تعلیم سیس (cess)۔',
            'TDS ٹیکس میں سے گھٹتا ہے۔ اگر آپ کے ٹیکس سے زیادہ TDS کٹا، تو زائد رقم صرف ریٹرن (ITR-2) بھرنے پر واپس ملتی ہے۔',
        ]),
        ('غیر مقیم پر TDS', [
            ('فنانس ایکٹ، 2026، پہلا شیڈول، حصہ II: دفعہ 196 کے قلیل مدتی منافع پر {st}، طویل مدتی منافع پر {lt} (دفعہ 198 والے پر صرف {ex} سے اوپر)، NRO سود جیسی دوسری آمدنی پر {top}، ساتھ میں سرچارج اور سیس۔').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'ہر ادائیگی کرنے والا صرف اپنی ادائیگیوں پر TDS نکالتا ہے، اس لیے Form 168 (پرانا Form 26AS) کا میزان آپ کے سال بھر کے ٹیکس سے مختلف ہو سکتا ہے۔',
        ]),
        ('یہ صفحہ کیا نہیں کرتا', [
            'یہ ہر منافع الگ سے نہیں نکالتا: شیئر یا میوچول فنڈ کیلکولیٹر، یا اپنے بروکر کا اسٹیٹمنٹ استعمال کریں، اور یہاں کل رقمیں درج کریں۔',
            'یہ منافع کو غیر ملکی کرنسی میں نہیں بدلتا۔ غیر مقیم کے لیے بھارتی کمپنی کے شیئرز پر منافع، لسٹڈ ایکویٹی شیئرز کے سوا، اسی غیر ملکی کرنسی میں نکلتا ہے جس سے شیئر خریدے گئے تھے (دفعہ 72(6))۔ اس کے لیے ایک کیلکولیٹر آنے والا ہے۔',
            'یہ کوئی ٹیکس معاہدہ (treaty) لاگو نہیں کرتا؛ آپ کے ملک کے ساتھ معاہدہ کچھ منافع پر ٹیکس گھٹا سکتا ہے۔',
        ]),
    ],
)

W = {}

E = {
    'Your regime for the year':
        'اس سال کے لیے آپ کا ٹیکس نظام',
    'Non-residents can choose either. The new regime is the default':
        'غیر مقیم کوئی بھی چن سکتے ہیں۔ نیا نظام خود بخود لاگو ہوتا ہے',
    'Your gains in the year, after costs':
        'سال میں آپ کا منافع، خرچ گھٹا کر',
    'Short-term gains: listed shares and equity funds':
        'قلیل مدتی منافع: لسٹڈ شیئرز اور ایکویٹی فنڈز',
    'Long-term gains: listed shares and equity funds':
        'طویل مدتی منافع: لسٹڈ شیئرز اور ایکویٹی فنڈز',
    'Short-term gains taxed at slab rates':
        'سلیب کی شرح سے ٹیکس والا قلیل مدتی منافع',
    'A loss goes in with a minus sign. Take the gains from your broker’s or fund house’s capital gains statement.':
        'نقصان مائنس کے نشان کے ساتھ درج کریں۔ منافع اپنے بروکر یا فنڈ ہاؤس کے کیپیٹل گین اسٹیٹمنٹ سے لیں۔',
    'Your other Indian income and TDS':
        'آپ کی دوسری بھارتی آمدنی اور TDS',
    'Other Indian income':
        'دوسری بھارتی آمدنی',
    'TDS deducted in the year':
        'سال میں کٹا TDS',
    'All of it, from Form 168 (old Form 26AS) or your AIS':
        'سارا، Form 168 (پرانا Form 26AS) یا آپ کے AIS سے',
    'Advance or self-assessment tax paid':
        'ادا کیا گیا ایڈوانس ٹیکس یا سیلف اسیسمنٹ ٹیکس',
    'Losses from earlier years':
        'پچھلے سالوں کے نقصان',
    'Short-term loss brought forward':
        'آگے لایا گیا قلیل مدتی نقصان',
    'Long-term loss brought forward':
        'آگے لایا گیا طویل مدتی نقصان',
    'Enter your gains to see the tax and the refund.':
        'ٹیکس اور ریفنڈ دیکھنے کے لیے اپنا منافع درج کریں۔',
    'Your tax and TDS':
        'آپ کا ٹیکس اور TDS',
    'Work out the gain on each share sale':
        'ہر شیئر کی فروخت کا منافع نکالیں',
    'Work out the gain on each fund redemption':
        'ہر فنڈ ریڈیمپشن کا منافع نکالیں',
    'Enter the TDS from Form 168 (old Form 26AS) or your AIS to see the refund or the balance.':
        'ریفنڈ یا باقی ٹیکس دیکھنے کے لیے Form 168 (پرانا Form 26AS) یا AIS سے TDS درج کریں۔',
    '<em>Your TDS covers your tax exactly</em>':
        '<em>آپ کا TDS آپ کے ٹیکس کے بالکل برابر ہے</em>',
    'Your TDS covers your tax exactly':
        'آپ کا TDS آپ کے ٹیکس کے بالکل برابر ہے',
    'Short-term gains, listed shares and equity funds':
        'قلیل مدتی منافع، لسٹڈ شیئرز اور ایکویٹی فنڈز',
    'Short-term gains at slab rates':
        'سلیب کی شرح والا قلیل مدتی منافع',
    'Long-term gains, listed shares and equity funds':
        'طویل مدتی منافع، لسٹڈ شیئرز اور ایکویٹی فنڈز',
    'Of which tax-free':
        'اس میں سے ٹیکس سے مستثنیٰ',
    'Tax as a non-resident':
        'غیر مقیم کے طور پر ٹیکس',
    'TDS and tax paid':
        'TDS اور ادا کیا گیا ٹیکس',
    'Balance to pay':
        'ادا کرنا باقی',
    'A resident with the same income would pay':
        'اتنی ہی آمدنی والا مقیم اتنا ٹیکس دیتا',
    'TDS on these gains at the Part II rates (estimate)':
        'حصہ II کی شرحوں پر ان منافع پر TDS (اندازہ)',
    'The refund comes only through your return: file ITR-2 for the year and check that all the TDS shows in Form 168 (old Form 26AS).':
        'ریفنڈ صرف ریٹرن سے ملتا ہے: سال کا ITR-2 بھریں اور دیکھ لیں کہ سارا TDS Form 168 (پرانا Form 26AS) میں نظر آ رہا ہے۔',
    'Pay the balance as self-assessment tax before you file, or as advance tax during the year: interest can run on tax paid late.':
        'باقی ٹیکس ریٹرن بھرنے سے پہلے سیلف اسیسمنٹ ٹیکس کے طور پر، یا سال کے دوران ایڈوانس ٹیکس کے طور پر ادا کریں: دیر سے ادا کیے گئے ٹیکس پر سود لگ سکتا ہے۔',
    'Losses set off':
        'نقصان کی ایڈجسٹمنٹ',
    'A short-term loss meets any gain, a long-term loss only long-term gains':
        'قلیل مدتی نقصان کسی بھی منافع سے گھٹتا ہے، طویل مدتی نقصان صرف طویل مدتی منافع سے',
    'Other Indian income and short-term gains at slab rates':
        'دوسری بھارتی آمدنی اور سلیب کی شرح والا قلیل مدتی منافع',
    'No rebate for a non-resident':
        'غیر مقیم کو ریبیٹ نہیں',
    'Tax-free long-term gains':
        'ٹیکس سے مستثنیٰ طویل مدتی منافع',
    'Tax at special rates':
        'خاص شرحوں پر ٹیکس',
    'On a larger income, capped on these gains':
        'بڑی آمدنی پر، ان منافع پر حد کے ساتھ',
    'Health and education cess':
        'صحت اور تعلیم سیس (cess)',
    'On the tax and surcharge':
        'ٹیکس اور سرچارج پر',
    'Less TDS and tax paid':
        'منہا: TDS اور ادا کیا گیا ٹیکس',
    'Gains are taken in rupees, as you enter them. A non-resident’s gain on shares in an Indian company, other than listed equity shares, is first worked out in the foreign currency used to buy them (section 72(6)); a calculator for that is coming.':
        'منافع روپے میں ویسے ہی لیا جاتا ہے جیسے آپ درج کرتے ہیں۔ بھارتی کمپنی کے شیئرز پر غیر مقیم کا منافع، لسٹڈ ایکویٹی شیئرز کے سوا، پہلے اس غیر ملکی کرنسی میں نکالا جاتا ہے جس سے وہ خریدے گئے تھے (دفعہ 72(6))؛ اس کے لیے ایک کیلکولیٹر آنے والا ہے۔',
}

P = [
    ('^Held (\\d+) months or less, STT paid on the sale\\. Taxed at ([\\d.]+%)$',
     '$1 مہینے یا کم رکھے، فروخت پر STT ادا کیا۔ ٹیکس $2'),
    ('^Held more than (\\d+) months, STT paid\\. ([\\d.]+%) on the part over (₹[\\d.]+ (?:lakh|crore))$',
     '$1 مہینے سے زیادہ رکھے، STT ادا کیا۔ $3 سے اوپر کے حصے پر $2'),
    ('^Unlisted shares, and funds other than equity funds, held more than (\\d+) months\\. Taxed at ([\\d.]+%)$',
     'ان لسٹڈ شیئرز، اور ایکویٹی فنڈز کے علاوہ دوسرے فنڈز، $1 مہینے سے زیادہ رکھے۔ ٹیکس $2'),
    ('^Unlisted shares held (\\d+) months or less, and debt funds bought from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 مہینے یا کم رکھے ان لسٹڈ شیئرز، اور $2 سے خریدے گئے ڈیٹ فنڈز'),
    ('^NRO interest, rent after the ([\\d.]+%) deduction, dividends$',
     'NRO سود، $1 کٹوتی کے بعد کرایہ، ڈیویڈنڈ'),
    ('^Your tax as a non-resident: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'غیر مقیم کے طور پر آپ کا ٹیکس: $1\u200e$2$3'),
    ('^TDS refund due: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'TDS کا ملنے والا ریفنڈ: $1\u200e$2$3'),
    ('^Tax still to pay: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ابھی ادا کرنا باقی ٹیکس: $1\u200e$2$3'),
    ('^Tax as a non-resident: (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     'غیر مقیم کے طور پر ٹیکس: $1۔ TDS اور ادا کیا گیا ٹیکس: $2۔'),
    ('^No basic exemption against your gains: a resident with the same income would have (−?₹[\\d,.]+) of the unused basic exemption taken off these gains \\(sections 196\\(2\\), 197\\(2\\) and 198\\(3\\) are for “an individual or a Hindu undivided family, being a resident”\\)\\.$',
     'منافع پر بنیادی چھوٹ نہیں: اتنی ہی آمدنی والے مقیم کے ان منافع میں سے $1 کی بچی ہوئی بنیادی چھوٹ گھٹ جاتی (دفعہ 196(2)، 197(2) اور 198(3) صرف “مقیم فرد یا ہندو غیر منقسم خاندان” کے لیے ہیں)۔'),
    ('^No rebate: a resident would get (−?₹[\\d,.]+) off under section 156, which is for “an individual resident in India”\\.$',
     'ریبیٹ نہیں: مقیم کو دفعہ 156 کے تحت $1 کی چھوٹ ملتی، جو صرف “بھارت میں مقیم فرد” کے لیے ہے۔'),
    ('^At the Part II rates a broker or fund house would usually deduct about (−?₹[\\d,.]+) on these gains\\. Form 168 \\(old Form 26AS\\) shows what was actually deducted\\.$',
     'حصہ II کی شرحوں پر بروکر یا فنڈ ہاؤس ان منافع پر عام طور پر تقریباً $1 TDS کاٹے گا۔ اصل میں کتنا کٹا، یہ Form 168 (پرانا Form 26AS) میں نظر آتا ہے۔'),
    ('^Losses left over: (−?₹[\\d,.]+), to carry forward if you file your return by the due date\\.$',
     'بچا ہوا نقصان: $1، اگر آپ ریٹرن مقررہ تاریخ تک بھریں تو آگے لے جایا جا سکتا ہے۔'),
    ('^The first (−?₹[\\d,.]+) of long-term gains on listed shares and equity funds \\(section 198\\)$',
     'لسٹڈ شیئرز اور ایکویٹی فنڈز کے طویل مدتی منافع کے پہلے $1 (دفعہ 198)'),
    ('^Short-term gains at ([\\d.]+%), long-term at ([\\d.]+%), with no basic exemption against them$',
     'قلیل مدتی منافع $1، طویل مدتی $2، ان پر بنیادی چھوٹ گھٹائے بغیر'),
    ('^My tax as a non-resident on Indian shares and funds for (\\d{4}-\\d{2}): (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     '$1 کے لیے بھارتی شیئرز اور فنڈز پر غیر مقیم کے طور پر میرا ٹیکس: $2۔ TDS اور ادا کیا گیا ٹیکس: $3۔'),
]
