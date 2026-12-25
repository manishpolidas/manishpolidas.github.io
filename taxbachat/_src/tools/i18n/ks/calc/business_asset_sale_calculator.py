"""ks page ks/business-asset-sale-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/business_asset_sale.py (the form) and static/t/biz-asset-sale.js (the result)."""
import config as C

from tools.business_capex import RULE as _R
from ..ui import SHORT

PAGE = dict(
    name='کاروباری اثاثُک کِنُن تہٕ فرسودگی',
    title='کاروباری اثاثُک کِنُن: فرسودگی، آخری قٲمت تہٕ قلیل مدتی منافع' + " | " + C.SITE_NAME,
    desc='کاروباری اثاثن ہٕنٛدِس بلاکس پؠٹھ 2026-27 ہٕنٛز فرسودگی، ؤرِیہٕ کِس آخرس تحریری قٲمت تہٕ کِنہٕ پؠٹھ قلیل مدتی سرمایہ منافع، دفعہ 74 مُطٲبِق۔',
    blurb='کاروبارس منٛز استعمال گٔمٕژ مشین، کار یا کمپیوٹر کِنِتھ دِنہٕ پؠٹھ ؤرِیُک فرسودگی، بلاکٕچ آخری قٲمت تہٕ قلیل مدتی منافع۔',
    h1='کاروباری اثاثُک کِنُن تہٕ فرسودگی',
    lede='ؤرِیہٕ کِس شروعس پؠٹھ بلاکٕچ قٲمت، توٚہۍ کیا کوٚر کِنِتھ تہٕ کر پؠٹھٕ کوٚر استعمال، تہٕ کیا دیُت کِنِتھ، درج کٔرِو۔ ؤرِیُک فرسودگی، بییہِ ؤرِیہٕ گژھن وٲجِنۍ قٲمت، تہٕ کِنہٕ پؠٹھ کانٛہہ قلیل مدتی سرمایہ منافع یا نقصان ییٚیہِ نظرِ۔',
    small='اکھ بلاک، ٹیکس ؤری 2026-27، صِرف عام فرسودگی (اضافی فرسودگی نہٕ)، اثاثہٕ صِرف کاروبارس منٛز استعمال، تہٕ کاروبار چھُ حسابٕکۍ کِتابن پؠٹھ چلان، اندازٕ ٹیکس (presumptive tax) پؠٹھ نہٕ۔ فرسودگی چھےٚ ؤرِیہٕ کِس منافعس تام ے (دفعہ 33(11))۔' + ' ' + SHORT,
    secs=[
        ('یہِ کِتھہٕ پٲٹھۍ چھُ کٲم کران', [
            'اَکی قسمٕکۍ اثاثہٕ رٕلِتھ چھِ اکھ بلاک بناوان، یَمِچ تحریری قٲمتہِ پؠٹھ اَمِچ شرحِ سٟتۍ فرسودگی مِلان چھےٚ (دفعہ 33(3)، رول 25 تہٕ Appendix I)۔ ؤرِیس منٛز کِنِتھ تہٕ {d} دۄہن کھۄتہٕ کم استعمال گوٚمُت اثاثہٕ چھُ تَمہِ ؤرِیہٕ اَڈٕ شرح مِلان (دفعہ 33(4))۔'.format(d=_R['halfDays']),
            'کِنٕچ قٲمت، کباڑ ہٕنٛز قٲمت تہِ، چھےٚ بلاکٕچ قٲمتہِ منٛزٕ کم گژھان، مگر صِفرٕ کھۄتہٕ بۄن نہٕ (دفعہ 41(1)(c))۔ اَسۍ چھِ یہِ گۄڈٕ پوٗرِ شرحِ وٲجِنہِ قٲمتہِ منٛزٕ، پَتہٕ اَڈٕ شرحِ وٲلؠن اثاثن منٛزٕ کم کران، یِتھہٕ ریٹرنٕکِس فرسودگی شیڈولس منٛز گژھان آو؛ پننِس ٹیکس صلاحکارس سٟتۍ جانٛچِو۔',
            'اگر کِنٕچ قٲمت شروعٲتی قٲمت، ؤرِیس منٛز کِنِتھ اثاثہٕ تہٕ کِنٕکۍ خرچ رٕلِتھ زیادٕ آسہِ، تیلہِ یوٗت زیادٕ سُہ چھُ قلیل مدتی سرمایہ منافع، اثاثہٕ آسن یوٗت کالہٕ تہِ تھٲوِمٕتۍ (دفعہ 74(2))۔',
            'اگر بلاکُک پرٛتھ اثاثہٕ کِنِتھ گژھہِ، تیلہِ چھےٚ نہٕ تَمہِ ؤرِیہٕ فرسودگی: کِنٕچ قٲمتہِ منٛزٕ کِنٕکۍ خرچ، شروعٲتی قٲمت تہٕ ؤرِیُک کِنُن کڈِتھ یُس بچہِ سُہ چھُ قلیل مدتی سرمایہ منافع یا نقصان (دفعہ 74(3))۔',
        ]),
        ('سوال', [
            'دَہَن ؤرِین پرٛان مشین کیازِ قلیل مدتی اثاثہٕ؟ دفعہ 74 چھےٚ فرسودگی وٲلؠن اثاثن ہٕنٛدِس بلاکس پؠٹھ پرٛتھ منافع قلیل مدتی مانان، تَوے چھےٚ نہٕ طویل مدتی شرح۔',
            'کیا کِنٕکۍ خرچ چھِ بلاکٕچ قٲمت کم کران؟ نہ۔ بلاکہٕ منٛزٕ چھےٚ صِرف کِنٕچ قٲمت کم گژھان (دفعہ 41(1)(c))؛ خرچ چھِ صِرف منافع کڈنہٕ وِزِ گنٛزرنہٕ یِوان (دفعہ 74(2)(a))۔',
            'بناون وٲلؠن نوِ مشینری پؠٹھ مِلن وٲجِنۍ اضافی فرسودگی (دفعہ 33(8)) چھےٚ نہٕ یَتہِ شٲمِل۔',
        ]),
    ],
)

W = {}

E = {
    'The block of assets':
        'اثاثن ہُند بلاک (block of assets)',
    'Kind of asset (its depreciation rate)':
        'اثاثُک قسم (اَمِچ فرسودگی ہٕنٛز شرح)',
    'Machinery and plant, general (15%)':
        'مشینری تہٕ پلانٹ، عام (15%)',
    'Moulds used in rubber and plastic goods factories (30%)':
        'ربڑ تہٕ پلاسٹکُک سامان بناون وٲلؠن کارخانن ہٕنٛدۍ سانٛچہٕ (30%)',
    'Pollution-control, energy-saving or renewable-energy plant (40%)':
        'آلودگی روکنُک، توانائی بچاونُک یا قابلِ تجدید توانائی ہُند پلانٹ (40%)',
    'Computers and computer software (40%)':
        'کمپیوٹر تہٕ کمپیوٹر سافٹ ویئر (40%)',
    'Motor cars not run on hire (15%)':
        'کرایہِ پؠٹھ نہٕ چلن وٲجِنہٕ موٹر کارہٕ (15%)',
    'Buses, lorries and taxis run on hire (30%)':
        'کرایہِ پؠٹھ چلن وٲجِنہٕ بسہٕ، لاریہٕ تہٕ ٹیکسیہٕ (30%)',
    'Buildings not mainly residential, such as a factory, hotel or warehouse (10%)':
        'خاص کٔرِتھ غیر رہائشی عمارژ، یِتھہٕ کارخانہٕ، ہوٹل یا گودام (10%)',
    'Buildings mainly residential, not hotels or boarding houses (5%)':
        'خاص کٔرِتھ رہائشی عمارژ، ہوٹل یا بورڈنگ ہاؤس نہٕ (5%)',
    'Purely temporary structures, such as wooden ones (40%)':
        'پوٗرۍ پٲٹھۍ عارضی ڈھانٛچہٕ، یِتھہٕ لٔکرِ ہٕنٛدۍ (40%)',
    'Furniture and fittings, including electrical fittings (10%)':
        'فرنیچر تہٕ فٹنگ، بِجلی ہٕنٛز فٹنگ تہِ (10%)',
    'Know-how, patents, copyrights, trademarks, licences, franchises (25%)':
        'نو ہاؤ، پیٹنٹ، کاپی رائٹ، ٹریڈ مارک، لائسنس، فرنچائز (25%)',
    'Rates from Appendix I of the Income-tax Rules, 2026':
        'شرحہٕ انکم ٹیکس رولز، 2026 کِس ضمیمہ I (Appendix I) پؠٹھٕ',
    'Written-down value on 1 April 2026':
        '1 اپریل 2026 تحریری قٲمت (WDV)',
    'The block’s value at the start of the year: last year’s closing value, after its depreciation':
        'ؤرِیہٕ کِس شروعس پؠٹھ بلاکٕچ قٲمت: پٔتِمہِ ؤرِیُک آخری قٲمت، اَمِچ فرسودگی پَتہٕ',
    'Bought during the year':
        'ؤرِیس منٛز کِنِتھ',
    'First asset bought: cost':
        'گۄڈنیُک کِنِتھ اثاثہٕ: لاگت',
    'What it cost, with freight and installation':
        'اَمِچ لاگت، ڈھلائی تہٕ لاگنُک خرچ تہِ',
    'Date it was first put to use':
        'یَمہِ تٲریخِ پؠٹھٕ گۄڈنِچ لٹہِ استعمال گوٚو',
    'Between 1 April 2026 and 31 March 2027':
        '1 اپریل 2026 تہٕ 31 مارچ 2027 درمیان',
    'Second asset bought: cost':
        'دۆیِم کِنِتھ اثاثہٕ: لاگت',
    'Leave blank if none':
        'نہٕ آسہِ تہٕ خٲلی ترٲوِو',
    'Date the second asset was first put to use':
        'یَمہِ تٲریخِ پؠٹھٕ دۆیِم اثاثہٕ گۄڈنِچ لٹہِ استعمال گوٚو',
    'Sold during the year':
        'ؤرِیس منٛز کِنِتھ دِتھ',
    'Sale price':
        'کِنٕچ قٲمت',
    'What you got for the assets of this block you sold, with any scrap value':
        'یِمہِ بلاکٕکۍ کِنِتھ دِتمٕتۍ اثاثن ہٕنٛز مِلمٕژ رَقم، کباڑ ہٕنٛز قٲمت تہِ',
    'Selling expenses':
        'کِنٕک خرچ',
    'Brokerage, transport and other costs of the sale only':
        'دلالی، ڈھلائی تہٕ صِرف کِنٕک بیٛاکھ خرچ',
    'Is anything left in the block after the sale?':
        'کیا کِنہٕ پَتہٕ بلاکس منٛز کینٛہہ بچیومُت چھُ؟',
    'Yes, some assets remain':
        'آ، کینٛہہ اثاثہٕ چھِ بچیمٕتۍ',
    'No, all were sold':
        'نہ، سٲری کِنِتھ گٲمۍ',
    'Your block of assets':
        'توٚہنٛد اثاثن ہُند بلاک',
    'Enter the block’s value, an asset you bought or a sale.':
        'بلاکٕچ قٲمت، کانٛہہ کِنِتھ اثاثہٕ یا کانٛہہ کِنُن درج کٔرِو۔',
    'Tax saved on new machinery':
        'نوِ مشینری پؠٹھ ٹیکسُک بچت',
    'Business expense calculator':
        'کاروباری خرچن ہُند کیلکولیٹر',
    'Work out your advance tax':
        'پنُن اؠڈوانس ٹیکس کڈِو',
    'Enter the date each asset you bought was first put to use.':
        'پرٛتھ کِنِتھ اثاثُک گۄڈنِکہِ استعمالٕچ تٲریخ درج کٔرِو۔',
    'This works out tax year 2026-27: enter dates from 1 April 2026 to 31 March 2027.':
        'یہِ چھُ ٹیکس ؤری 2026-27 ہُند حساب: 1 اپریل 2026 پؠٹھٕ 31 مارچ 2027 تام تٲریخ درج کٔرِو۔',
    'Every asset of the block was sold: the sale price less the expenses and the block’s value is a short-term gain, with no depreciation this year (section 74(3)).':
        'بلاکُک پرٛتھ اثاثہٕ گوٚو کِنِتھ: کِنٕچ قٲمتہِ منٛزٕ خرچ تہٕ بلاکٕچ قٲمت کڈِتھ یُس بچہِ سُہ چھُ قلیل مدتی منافع، تہٕ یِمہِ ؤرِیہٕ چھےٚ نہٕ کانٛہہ فرسودگی (دفعہ 74(3))۔',
    'The sale price is more than the block’s value and the selling expenses together: the excess is a short-term gain however long you held the assets (section 74(2)).':
        'کِنٕچ قٲمت چھےٚ بلاکٕچ قٲمت تہٕ کِنٕکۍ خرچ رٕلِتھ زیادٕ: یوٗت زیادٕ، سُہ چھُ قلیل مدتی منافع، اثاثہٕ آسن یوٗت کالہٕ تہِ تھٲوِمٕتۍ (دفعہ 74(2))۔',
    'Every asset of the block was sold for less than its value and the expenses: the difference is a short-term loss, with no depreciation this year (section 74(3)).':
        'بلاکُک پرٛتھ اثاثہٕ گوٚو اَمِچ قٲمت تہٕ خرچہٕ کھۄتہٕ کم پؠٹھ کِنِتھ: فرق چھُ قلیل مدتی نقصان، تہٕ یِمہِ ؤرِیہٕ چھےٚ نہٕ کانٛہہ فرسودگی (دفعہ 74(3))۔',
    'No gain or loss: the block ends':
        'نہٕ منافع، نہٕ نقصان: بلاک ختم',
    'Every asset of the block was sold for exactly its value and the expenses, so there is no depreciation this year (section 74(3)).':
        'بلاکُک پرٛتھ اثاثہٕ گوٚو ٹھیک اَمِچ قٲمت تہٕ خرچن برابر کِنِتھ، تَوے چھےٚ یِمہِ ؤرِیہٕ نہٕ کانٛہہ فرسودگی (دفعہ 74(3))۔',
    'No depreciation and no gain for 2026-27':
        '2026-27 منٛز نہٕ فرسودگی، نہٕ منافع',
    'The sale price used up the block’s value, but not its value and the selling expenses together.':
        'کِنٕچ قٲمتہِ کٔر بلاکٕچ قٲمت پوٗرۍ ختم، مگر بلاکٕچ قٲمت تہٕ کِنٕکۍ خرچ رٕلِتھ گیہِ نہٕ برونٛہہ۔',
    'Rate for this block':
        'یِمہِ بلاکٕچ شرح',
    'Depreciation for 2026-27':
        '2026-27 ہٕنٛز فرسودگی',
    'Written-down value on 31 March 2027':
        '31 مارچ 2027 تحریری قٲمت (WDV)',
    'Short-term capital gain':
        'قلیل مدتی سرمایہ منافع',
    'Short-term capital loss':
        'قلیل مدتی سرمایہ نقصان',
    'As you entered':
        'یِتھہٕ توٚہۍ درج کوٚر',
    'First asset bought':
        'گۄڈنیُک کِنِتھ اثاثہٕ',
    'Second asset bought':
        'دۆیِم کِنِتھ اثاثہٕ',
    'Less: sale price':
        'کم: کِنٕچ قٲمت',
    'Section 41(1)(c)':
        'دفعہ 41(1)(c)',
    'Depreciation at the full rate':
        'پوٗرِ شرحِ پؠٹھ فرسودگی',
    'Depreciation at half the rate':
        'اَڈٕ شرحِ پؠٹھ فرسودگی',
    'Less: selling expenses':
        'کم: کِنٕکۍ خرچ',
    'Section 74(2)(a)':
        'دفعہ 74(2)(a)',
    'Less: the block’s value with the assets bought':
        'کم: کِنِتھ اثاثن سٟتۍ بلاکٕچ قٲمت',
    'Section 74(3)(a)':
        'دفعہ 74(3)(a)',
    'Section 74(2)(b) and (c)':
        'دفعہ 74(2)(b) تہٕ (c)',
    'Depreciation is claimed only up to the year’s business profit; the rest carries forward (section 33(11)).':
        'فرسودگی چھےٚ صِرف ؤرِیہٕ کِس کاروباری منافعس تام نِنہٕ یِوان؛ باقی چھےٚ برونٛہہ گژھان (دفعہ 33(11))۔',
    'The block stays, at nil: it gets depreciation again only once you buy assets of this kind.':
        'بلاک چھُ صِفر قٲمتس پؠٹھ روزان: یِتھۍ اثاثہٕ دوبارٕ کِنِتھ ہیٚنہٕ پَتہٕ ے مِلہِ اَتھ پؠٹھ دوبارٕ فرسودگی۔',
    'A gain on a block of depreciated assets is short-term however long you held them, so there is no long-term rate on it (section 74(2) and (3)).':
        'فرسودگی وٲلؠن اثاثن ہٕنٛدِس بلاکس پؠٹھ منافع چھُ ہمیشہ قلیل مدتی، اثاثہٕ آسن یوٗت کالہٕ تہِ تھٲوِمٕتۍ، تَوے چھےٚ نہٕ اَتھ پؠٹھ طویل مدتی شرح لگان (دفعہ 74(2) تہٕ (3))۔',
    'Selling expenses don’t lower the block’s value; they count only when there is a gain (section 74(2)(a)).':
        'کِنٕکۍ خرچ چھِ نہٕ بلاکٕچ قٲمت کم کران؛ یِم چھِ صِرف منافع آسنہٕ پؠٹھ گنٛزرنہٕ یِوان (دفعہ 74(2)(a))۔',
}

P = [
    ('^Depreciation for 2026-27: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '2026-27 ہٕنٛز فرسودگی: $1$2$3'),
    ('^The block’s value on 31 March 2027 is (−?₹[\\d,.]+), the start for next year\\.$',
     '31 مارچ 2027 بلاکٕچ قٲمت چھےٚ $1، بییہِ ؤرِیُک شروعات یَتہِ پؠٹھٕ۔'),
    ('^Short-term capital gain: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'قلیل مدتی سرمایہ منافع: $1$2$3'),
    ('^Short-term capital loss: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'قلیل مدتی سرمایہ نقصان: $1$2$3'),
    ('^(\\d+) days in use: half rate$',
     '$1 دۄہ استعمال: اَڈٕ شرح'),
    ('^(\\d+) days in use: full rate$',
     '$1 دۄہ استعمال: پوٗرٕ شرح'),
    ('^The sale price is taken first from the value at the full rate, then from the assets used under (\\d+) days, as the return’s depreciation schedule has done\\.$',
     'کِنٕچ قٲمت چھےٚ گۄڈٕ پوٗرِ شرحِ وٲجِنہِ قٲمتہِ منٛزٕ، پَتہٕ $1 دۄہن کھۄتہٕ کم استعمال گٔمٕتۍ اثاثن منٛزٕ کم کرنہٕ آمٕژ، یِتھہٕ ریٹرنٕکِس فرسودگی شیڈولس منٛز گژھان آو۔'),
    ('^(Rate for this block|Depreciation for 2026-27|Written-down value on 31 March 2027|Short-term capital gain|Short-term capital loss): (.+)$',
     '$1: $2'),
]
