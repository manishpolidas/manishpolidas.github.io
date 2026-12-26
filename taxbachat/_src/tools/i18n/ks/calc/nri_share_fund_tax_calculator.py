"""ks page ks/nri-share-fund-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/nri_share_fund.py (the form and the page) and static/t/nri-share-fund.js (the result).
The rates and the yearly exemption in PAGE come from static/tax.js through taxjs, as on the English page."""
import config as C
from taxjs import F, rupees

from ..ui import SHORT

def _r(x):
    return f"{round(x * 100, 2):g}%"


_ST, _LT, _TOP = _r(F.special["stcg111a"]), _r(F.special["ltcg112a"]), _r(F.slabs[-1][2])
_EX = rupees(F.L["ltcgExempt"]).replace(" lakh", ' لَچھ')

PAGE = dict(
    name='شیئرن تہٕ میوچُل فنڈن پؠٹھ NRI سُنٛد ٹیکس',
    title='بارتی شیئرن تہٕ میوچُل فنڈن پؠٹھ NRI سُنٛد ٹیکس: ٹیکس، TDS تہٕ ریفنڈ' + " | " + C.SITE_NAME,
    desc='NRI ہیٚس منٛز بارتی شیئر یا میوچُل فنڈ کِنۍ؟ غٲر مُقیم سُنٛد ٹیکس، بُنیٲدی چھوٗٹ یا ریبیٹ کیازِ چھُ نہٕ، تہٕ TDS ہُنٛد ریفنڈ یا باقی ٹیکس وُچھِو۔',
    blurb='بارتی شیئرن تہٕ میوچُل فنڈن ہٕندِس گینس پؠٹھ غٲر مُقیم سُنٛد ٹیکس، گینس پؠٹھ بُنیٲدی چھوٗٹ حد تہٕ ریبیٹ ورٲے، TDS سٟتۍ مِلٲوِتھ: توٚہنٛد ریفنڈ یا باقی ٹیکس۔',
    h1='بارتی شیئرن تہٕ میوچُل فنڈن پؠٹھ NRI سُنٛد ٹیکس: ٹیکس، TDS تہٕ ریفنڈ',
    lede='اگر توٚہۍ پورٕ ؤری غٲر مُقیم (non-resident) ٲسِو تہٕ بارتی شیئر یا میوچُل فنڈٕکۍ یونِٹ کِنِو، تیٚلہِ قٕسمہٕ مُطٲبِق پنٕنۍ گین، باقی بارتی آمدنی تہٕ TDS درج کٔرِو۔ توٚہہِ یِیہِ غٲر مُقیم سُنٛد ٹیکس، تیٚژے آمدنی وٲلِس مُقیمس ہُنٛد ٹیکس، تہٕ یہِ نَظرِ زِ ریفنڈ مِلہِ کِنہٕ ٹیکس چھُ باقی۔',
    small=('ٹیکس ؤری {ty}، سُہ شخص یُس پورٕ ؤری غٲر مُقیم اوس، گین گۄڈے روپیَن منٛز کٔڑِتھ، تہٕ ٹیکس مُعاہدٕچ (treaty) کانٛہہ رعایت نہٕ۔ سرچارج (surcharge) تہٕ 4% سیس (cess) چھِ شٲمِل۔ مُقیمس وول عدد چھُ 60 ؤری کھوتہٕ کم عُمرِ وٲلِس مُقیمس ہُنٛد۔').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR) + " " + SHORT,
    secs=[
        ('غٲر مُقیمس پؠٹھ ٹیکس کِتھہٕ پٲٹھۍ نیرِ', [
            ('شرح چھےٚ مُقیمس ہِوٕے: لِسٹڈ شیئرن تہٕ ایکویٹی فنڈن ہُنٛد شارٹ ٹرم گین {st} (دفعہ 196)؛ لانٛگ ٹرم گینس منٛز ؤرِیُک {ex} کھوتہٕ ہیٛرِ حِصس پؠٹھ {lt} (دفعہ 198)؛ باقی لانٛگ ٹرم گین {lt} (دفعہ 197)؛ باقی شارٹ ٹرم گین سلیب شرحن پؠٹھ۔').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'گینس پؠٹھ بُنیٲدی چھوٗٹ نہٕ: دفعہ 196(2)، 197(2) تہٕ 198(3) چھِ بچمٕژِ بُنیٲدی چھوٗٹ حدٕ سٟتۍ یِم گین کم کرنُک سہولت صِرف “مُقیم شخص یا ہِندوٗ غٲر تقسیم خاندانس” دِوان۔',
            'ریبیٹ نہٕ: دفعہ 156 چھےٚ “بارتس منٛز مُقیم شخصس” خٲطرٕ، تَمہِ موجوب چھُ نہٕ غٲر مُقیمس کُنہِ تہِ نظامس منٛز یہِ مِلان۔',
            'بٔڑِس آمدنی پؠٹھ سرچارج (surcharge)، یِمن گینن پؠٹھ کٕنہِ تہِ 15% کھوتہٕ زیادٕ نہٕ، پَتہٕ 4% صحت تہٕ تٲلیم سیس (cess)۔',
            'TDS چھُ ٹیکسہٕ منٛزٕ کم گژھان۔ اگر توٚہنٛدِس ٹیکسس کھوتہٕ زیادٕ TDS کٔٹِتھ گوٚو، تیٚلہِ زیادٕ رقم چھےٚ صِرف رِٹَرن (ITR-2) بَرنہٕ پَتہٕ واپس مِلان۔',
        ]),
        ('غٲر مُقیمس پؠٹھ TDS', [
            ('فنانس ایکٹ، 2026، گۄڈنیُک شیڈول، حِصہٕ II: دفعہ 196 کِس شارٹ ٹرم گینس پؠٹھ {st}، لانٛگ ٹرم گینس پؠٹھ {lt} (دفعہ 198 والِس پؠٹھ صِرف {ex} کھوتہٕ ہیٛرِ)، NRO سوٗد ہِشہِ باقی آمدنی پؠٹھ {top}، سٟتۍ سرچارج تہٕ سیس۔').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'پرٛتھ اَدا کرن وول چھُ صِرف پنٕنیٚن اَدایگیَن پؠٹھ TDS کڑان، تَمہِ موجوب ہیٚکہِ Form 168 (پرون Form 26AS) ہُنٛد کُل توٚہنٛدِس ؤرِیہٕ کِس ٹیکسہٕ نِشہِ الگ آسِتھ۔',
        ]),
        ('یہِ صفہٕ کیا چھُ نہٕ کران', [
            'یہِ چھُ نہٕ پرٛتھ گین الگ کڑان: شیئر یا میوچُل فنڈ کیلکولیٹر، یا پنٕنِس بروکرٕچ سٹیٹمنٹ ورتٲوِو، تہٕ یتہِ کُل رقم درج کٔرِو۔',
            'یہِ چھُ نہٕ گین غٲر مُلکی کرنسی منٛز بدلان۔ غٲر مُقیمس خٲطرٕ چھُ بارتی کمپنی ہٕندِ شیئرن پؠٹھ گین، لِسٹڈ ایکویٹی شیئر ترٲوِتھ، تَتھے غٲر مُلکی کرنسی منٛز کڑنہٕ یِوان یَمہِ سٟتۍ شیئر ہیٚتۍ ٲسۍ (دفعہ 72(6))۔ اَمہِ خٲطرٕ چھُ اَکھ کیلکولیٹر یِنہٕ وول۔',
            'یہِ چھُ نہٕ کانٛہہ ٹیکس مُعاہدٕ (treaty) لاگوٗ کران؛ توٚہنٛدِس مُلکس سٟتۍ مُعاہدٕ ہیٚکہِ کیٚنٛہہ گینن پؠٹھ ٹیکس کم کٔرِتھ۔',
        ]),
    ],
)

W = {}

E = {
    'Your regime for the year':
        'یِمہِ ؤرِیہٕ خٲطرٕ توٚہنٛد ٹیکس نظام',
    'Non-residents can choose either. The new regime is the default':
        'غٲر مُقیم ہیٚکن کانٛہہ تہِ ژٲرِتھ۔ نۆو نظام چھُ پانہٕ لاگوٗ گژھان',
    'Your gains in the year, after costs':
        'ؤرِیس منٛز توٚہنٛدۍ گین، خرچ کم کٔرِتھ',
    'Short-term gains: listed shares and equity funds':
        'شارٹ ٹرم گین: لِسٹڈ شیئر تہٕ ایکویٹی فنڈ',
    'Long-term gains: listed shares and equity funds':
        'لانٛگ ٹرم گین: لِسٹڈ شیئر تہٕ ایکویٹی فنڈ',
    'Short-term gains taxed at slab rates':
        'سلیب شرحن پؠٹھ ٹیکس وٲلۍ شارٹ ٹرم گین',
    'A loss goes in with a minus sign. Take the gains from your broker’s or fund house’s capital gains statement.':
        'نُقصان درج کٔرِو مائنس نِشانہٕ سٟتۍ۔ گین نِیو پنٕنِس بروکر یا فنڈ ہاوسٕچ کیپٹل گین سٹیٹمنٹہٕ منٛزٕ۔',
    'Your other Indian income and TDS':
        'توٚہنٛز باقی بارتی آمدنی تہٕ TDS',
    'Other Indian income':
        'باقی بارتی آمدنی',
    'TDS deducted in the year':
        'ؤرِیس منٛز کٔٹمُت TDS',
    'All of it, from Form 168 (old Form 26AS) or your AIS':
        'سورُے، Form 168 (پرون Form 26AS) یا توٚہنٛدِس AIS منٛزٕ',
    'Advance or self-assessment tax paid':
        'اَدا کوٚرمُت ایڈوانس ٹیکس یا سیلف اسیسمنٹ ٹیکس',
    'Losses from earlier years':
        'پٔتِمیٚن ؤرِیَن ہٕندۍ نُقصان',
    'Short-term loss brought forward':
        'برونٛہہ اَنمُت شارٹ ٹرم نُقصان',
    'Long-term loss brought forward':
        'برونٛہہ اَنمُت لانٛگ ٹرم نُقصان',
    'Enter your gains to see the tax and the refund.':
        'ٹیکس تہٕ ریفنڈ وُچھنہٕ خٲطرٕ درج کٔرِو پنٕنۍ گین۔',
    'Your tax and TDS':
        'توٚہنٛد ٹیکس تہٕ TDS',
    'Work out the gain on each share sale':
        'پرٛتھ شیئر کِنہٕ ہُنٛد گین کڑِو',
    'Work out the gain on each fund redemption':
        'پرٛتھ فنڈ ریڈیمپشنُک گین کڑِو',
    'Enter the TDS from Form 168 (old Form 26AS) or your AIS to see the refund or the balance.':
        'ریفنڈ یا باقی ٹیکس وُچھنہٕ خٲطرٕ Form 168 (پرون Form 26AS) یا AIS منٛزٕ TDS درج کٔرِو۔',
    '<em>Your TDS covers your tax exactly</em>':
        '<em>توٚہنٛد TDS چھُ توٚہنٛدِس ٹیکسس بِلکُل برابر</em>',
    'Your TDS covers your tax exactly':
        'توٚہنٛد TDS چھُ توٚہنٛدِس ٹیکسس بِلکُل برابر',
    'Short-term gains, listed shares and equity funds':
        'شارٹ ٹرم گین، لِسٹڈ شیئر تہٕ ایکویٹی فنڈ',
    'Short-term gains at slab rates':
        'سلیب شرحٕچ شارٹ ٹرم گین',
    'Long-term gains, listed shares and equity funds':
        'لانٛگ ٹرم گین، لِسٹڈ شیئر تہٕ ایکویٹی فنڈ',
    'Of which tax-free':
        'اَتھ منٛزٕ ٹیکس فری',
    'Tax as a non-resident':
        'غٲر مُقیم سُنٛد ٹیکس',
    'TDS and tax paid':
        'TDS تہٕ اَدا کوٚرمُت ٹیکس',
    'Balance to pay':
        'اَدا کرُن باقی',
    'A resident with the same income would pay':
        'تیٚژے آمدنی وول مُقیم دِیہِ یوٚت ٹیکس',
    'TDS on these gains at the Part II rates (estimate)':
        'حِصہٕ II کِس شرحن پؠٹھ یِمن گینن پؠٹھ TDS (اَنٛدازٕ)',
    'The refund comes only through your return: file ITR-2 for the year and check that all the TDS shows in Form 168 (old Form 26AS).':
        'ریفنڈ چھُ صِرف رِٹَرنہٕ سٟتۍ مِلان: ؤرِیُک ITR-2 بٔرِو تہٕ وُچھِو زِ سورُے TDS چھا Form 168 (پرون Form 26AS) منٛز نَظرِ یِوان۔',
    'Pay the balance as self-assessment tax before you file, or as advance tax during the year: interest can run on tax paid late.':
        'باقی ٹیکس دِیِو رِٹَرن بَرنہٕ برونٛہہ سیلف اسیسمنٹ ٹیکس کِس صورتس منٛز، یا ؤرِیس دوران ایڈوانس ٹیکس کِس صورتس منٛز: دیرِ سان دِتمتِس ٹیکسس پؠٹھ ہیٚکہِ سوٗد لٲگِتھ۔',
    'Losses set off':
        'نُقصانُک سیٹ آف',
    'A short-term loss meets any gain, a long-term loss only long-term gains':
        'شارٹ ٹرم نُقصان چھُ کُنہِ تہِ گینہٕ منٛزٕ کم گژھان، لانٛگ ٹرم نُقصان صِرف لانٛگ ٹرم گینہٕ منٛزٕ',
    'Other Indian income and short-term gains at slab rates':
        'باقی بارتی آمدنی تہٕ سلیب شرحٕچ شارٹ ٹرم گین',
    'No rebate for a non-resident':
        'غٲر مُقیمس چھُ نہٕ ریبیٹ',
    'Tax-free long-term gains':
        'ٹیکس فری لانٛگ ٹرم گین',
    'Tax at special rates':
        'خاص شرحن پؠٹھ ٹیکس',
    'On a larger income, capped on these gains':
        'بٔڑِس آمدنی پؠٹھ، یِمن گینن پؠٹھ حدٕ سٟتۍ',
    'Health and education cess':
        'صحت تہٕ تٲلیم سیس (cess)',
    'On the tax and surcharge':
        'ٹیکس تہٕ سرچارجس پؠٹھ',
    'Less TDS and tax paid':
        'کم کٔرِو: TDS تہٕ اَدا کوٚرمُت ٹیکس',
    'Gains are taken in rupees, as you enter them. A non-resident’s gain on shares in an Indian company, other than listed equity shares, is first worked out in the foreign currency used to buy them (section 72(6)); a calculator for that is coming.':
        'گین چھِ روپیَن منٛز تِتھے پٲٹھۍ نِنہٕ یِوان یِتھہٕ پٲٹھۍ توٚہۍ درج کران چھِو۔ بارتی کمپنی ہٕندِ شیئرن پؠٹھ غٲر مُقیم سُنٛد گین، لِسٹڈ ایکویٹی شیئر ترٲوِتھ، چھُ گۄڈٕ تَتھ غٲر مُلکی کرنسی منٛز کڑنہٕ یِوان یَمہِ سٟتۍ تِم ہیٚتۍ ٲسۍ (دفعہ 72(6))؛ اَمہِ خٲطرٕ چھُ اَکھ کیلکولیٹر یِنہٕ وول۔',
}

P = [
    ('^Held (\\d+) months or less, STT paid on the sale\\. Taxed at ([\\d.]+%)$',
     '$1 رٮ۪تھ یا کم تھٲوِتھ، کِنہٕ وِزِ STT دِتھ۔ ٹیکس $2'),
    ('^Held more than (\\d+) months, STT paid\\. ([\\d.]+%) on the part over (₹[\\d.]+ (?:lakh|crore))$',
     '$1 رٮ۪تَن کھوتہٕ زیادٕ تھٲوِتھ، STT دِتھ۔ $3 کھوتہٕ ہیٛرِ حِصس پؠٹھ $2'),
    ('^Unlisted shares, and funds other than equity funds, held more than (\\d+) months\\. Taxed at ([\\d.]+%)$',
     'اَن لِسٹڈ شیئر، تہٕ ایکویٹی فنڈن ورٲے باقی فنڈ، $1 رٮ۪تَن کھوتہٕ زیادٕ تھٲوِتھ۔ ٹیکس $2'),
    ('^Unlisted shares held (\\d+) months or less, and debt funds bought from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 رٮ۪تھ یا کم تھٲوِتھ اَن لِسٹڈ شیئر، تہٕ $2 پؠٹھہٕ ہیٚتۍ ڈیٹ فنڈ'),
    ('^NRO interest, rent after the ([\\d.]+%) deduction, dividends$',
     'NRO سوٗد، $1 کٹوتی پَتہٕ کِرایہٕ، ڈیویڈنڈ'),
    ('^Your tax as a non-resident: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'غٲر مُقیم سُنٛد توٚہنٛد ٹیکس: $1\u200e$2$3'),
    ('^TDS refund due: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'TDS ہُنٛد مِلنہٕ وول ریفنڈ: $1\u200e$2$3'),
    ('^Tax still to pay: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'وُنہِ اَدا کرنہٕ وول ٹیکس: $1\u200e$2$3'),
    ('^Tax as a non-resident: (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     'غٲر مُقیم سُنٛد ٹیکس: $1۔ TDS تہٕ اَدا کوٚرمُت ٹیکس: $2۔'),
    ('^No basic exemption against your gains: a resident with the same income would have (−?₹[\\d,.]+) of the unused basic exemption taken off these gains \\(sections 196\\(2\\), 197\\(2\\) and 198\\(3\\) are for “an individual or a Hindu undivided family, being a resident”\\)\\.$',
     'گینس پؠٹھ بُنیٲدی چھوٗٹ نہٕ: تیٚژے آمدنی وٲلِس مُقیمس گژھِہے یِمن گینن منٛزٕ $1 بچمٕژ بُنیٲدی چھوٗٹ کم (دفعہ 196(2)، 197(2) تہٕ 198(3) چھِ صِرف “مُقیم شخص یا ہِندوٗ غٲر تقسیم خاندانس” خٲطرٕ)۔'),
    ('^No rebate: a resident would get (−?₹[\\d,.]+) off under section 156, which is for “an individual resident in India”\\.$',
     'ریبیٹ نہٕ: مُقیمس مِلِہے دفعہ 156 تحت $1 چھوٗٹ، یۄسہٕ صِرف “بارتس منٛز مُقیم شخصس” خٲطرٕ چھےٚ۔'),
    ('^At the Part II rates a broker or fund house would usually deduct about (−?₹[\\d,.]+) on these gains\\. Form 168 \\(old Form 26AS\\) shows what was actually deducted\\.$',
     'حِصہٕ II کِس شرحن پؠٹھ کٔٹِہے بروکر یا فنڈ ہاوس یِمن گینن پؠٹھ عام طور تقریباً $1 TDS۔ حقیقتس منٛز کوٚتاہ کٔٹِتھ گوٚو، تہِ چھُ Form 168 (پرون Form 26AS) منٛز نَظرِ یِوان۔'),
    ('^Losses left over: (−?₹[\\d,.]+), to carry forward if you file your return by the due date\\.$',
     'بچمُت نُقصان: $1، اگر توٚہۍ رِٹَرن مُقرر تٲریخ تام بٔرِو تیٚلہِ ہیٚکِو برونٛہہ نِتھ۔'),
    ('^The first (−?₹[\\d,.]+) of long-term gains on listed shares and equity funds \\(section 198\\)$',
     'لِسٹڈ شیئرن تہٕ ایکویٹی فنڈن ہٕندِس لانٛگ ٹرم گینس منٛز گۄڈنۍ $1 (دفعہ 198)'),
    ('^Short-term gains at ([\\d.]+%), long-term at ([\\d.]+%), with no basic exemption against them$',
     'شارٹ ٹرم گین $1، لانٛگ ٹرم $2، یِمن پؠٹھ بُنیٲدی چھوٗٹ کم کرنہٕ ورٲے'),
    ('^My tax as a non-resident on Indian shares and funds for (\\d{4}-\\d{2}): (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     '$1 خٲطرٕ بارتی شیئرن تہٕ فنڈن پؠٹھ غٲر مُقیم سُنٛد میون ٹیکس: $2۔ TDS تہٕ اَدا کوٚرمُت ٹیکس: $3۔'),
]
