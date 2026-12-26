"""ur page ur/business-asset-sale-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/business_asset_sale.py (the form) and static/t/biz-asset-sale.js (the result)."""
import config as C

from tools.business_capex import RULE as _R
from ..ui import SHORT

PAGE = dict(
    name='کاروباری اثاثے کی فروخت اور فرسودگی',
    title='کاروباری اثاثے کی فروخت: فرسودگی، آخری قدر اور قلیل مدتی منافع' + " | " + C.SITE_NAME,
    desc='کاروباری اثاثوں کے بلاک پر 2026-27 کی فرسودگی، سال کے آخر کی تحریری قدر اور فروخت پر قلیل مدتی سرمایہ جاتی منافع، دفعہ 74 کے مطابق۔',
    blurb='کاروبار میں استعمال مشین، کار یا کمپیوٹر بیچنے پر سال کی فرسودگی، بلاک کی آخری قدر اور قلیل مدتی منافع۔',
    h1='کاروباری اثاثے کی فروخت اور فرسودگی',
    lede='سال کے شروع میں بلاک کی قدر، آپ نے کیا خریدا اور کب سے استعمال شروع کیا، اور کیا بیچا، درج کریں۔ سال کی فرسودگی، اگلے سال جانے والی قدر، اور فروخت پر کوئی قلیل مدتی سرمایہ جاتی منافع یا نقصان نظر آئے گا۔',
    small='ایک بلاک، ٹیکس سال 2026-27، صرف عام فرسودگی (اضافی فرسودگی نہیں)، اثاثہ صرف کاروبار میں استعمال، اور کاروبار کھاتوں پر چلتا ہے، تخمینی ٹیکس (presumptive tax) پر نہیں۔ فرسودگی سال کے منافع تک ہی لی جاتی ہے (دفعہ 33(11))۔' + ' ' + SHORT,
    secs=[
        ('یہ کیسے کام کرتا ہے', [
            'ایک ہی قسم کے اثاثے مل کر ایک بلاک بناتے ہیں، جس کی تحریری قدر پر اس کی شرح سے فرسودگی ملتی ہے (دفعہ 33(3)، رول 25 اور Appendix I)۔ سال میں خریدا اور {d} دن سے کم استعمال ہوا اثاثہ اس سال آدھی شرح پاتا ہے (دفعہ 33(4))۔'.format(d=_R['halfDays']),
            'فروخت کی قیمت، کباڑ کی قدر سمیت، بلاک کی قدر سے گھٹتی ہے، مگر صفر سے نیچے نہیں (دفعہ 41(1)(c))۔ ہم اسے پہلے پوری شرح والی قدر سے، پھر آدھی شرح والے اثاثوں سے گھٹاتے ہیں، جیسا ریٹرن کے فرسودگی کے شیڈول میں ہوتا آیا ہے؛ اسے اپنے ٹیکس مشیر سے جانچ لیں۔',
            'اگر فروخت کی قیمت ابتدائی قدر، سال میں خریدے اثاثوں اور فروخت کے اخراجات کے جوڑ سے زیادہ ہے، تو جتنی زیادہ ہے وہ قلیل مدتی سرمایہ جاتی منافع ہے، اثاثے چاہے جتنے عرصے رکھے ہوں (دفعہ 74(2))۔',
            'اگر بلاک کا ہر اثاثہ بک جائے تو اس سال فرسودگی نہیں ملتی: فروخت کی قیمت میں سے فروخت کے اخراجات، ابتدائی قدر اور سال کی خریداری گھٹا کر جو بچے وہ قلیل مدتی سرمایہ جاتی منافع یا نقصان ہے (دفعہ 74(3))۔',
        ]),
        ('سوالات', [
            'دس سال پرانی مشین قلیل مدتی اثاثہ کیوں؟ دفعہ 74 فرسودگی والے اثاثوں کے بلاک پر ہر منافع کو قلیل مدتی مانتی ہے، اس لیے اس پر طویل مدتی شرح نہیں۔',
            'کیا فروخت کے اخراجات بلاک کی قدر گھٹاتے ہیں؟ نہیں۔ بلاک سے صرف فروخت کی قیمت گھٹتی ہے (دفعہ 41(1)(c))؛ اخراجات صرف منافع نکالتے وقت گنے جاتے ہیں (دفعہ 74(2)(a))۔',
            'صنعت کاروں کو نئی مشینری پر ملنے والی اضافی فرسودگی (دفعہ 33(8)) یہاں شامل نہیں۔',
        ]),
    ],
)

W = {}

E = {
    'The block of assets':
        'اثاثوں کا بلاک (block of assets)',
    'Kind of asset (its depreciation rate)':
        'اثاثے کی قسم (اس کی فرسودگی کی شرح)',
    'Machinery and plant, general (15%)':
        'مشینری اور پلانٹ، عام (15%)',
    'Moulds used in rubber and plastic goods factories (30%)':
        'ربڑ اور پلاسٹک کا سامان بنانے والے کارخانوں کے سانچے (30%)',
    'Pollution-control, energy-saving or renewable-energy plant (40%)':
        'آلودگی پر قابو، توانائی کی بچت یا قابلِ تجدید توانائی کا پلانٹ (40%)',
    'Computers and computer software (40%)':
        'کمپیوٹر اور کمپیوٹر سافٹ ویئر (40%)',
    'Motor cars not run on hire (15%)':
        'کرائے پر نہ چلنے والی موٹر کاریں (15%)',
    'Buses, lorries and taxis run on hire (30%)':
        'کرائے پر چلنے والی بسیں، لاریاں اور ٹیکسیاں (30%)',
    'Buildings not mainly residential, such as a factory, hotel or warehouse (10%)':
        'بنیادی طور پر غیر رہائشی عمارتیں، جیسے کارخانہ، ہوٹل یا گودام (10%)',
    'Buildings mainly residential, not hotels or boarding houses (5%)':
        'بنیادی طور پر رہائشی عمارتیں، ہوٹل یا بورڈنگ ہاؤس نہیں (5%)',
    'Purely temporary structures, such as wooden ones (40%)':
        'مکمل طور پر عارضی ڈھانچے، جیسے لکڑی کے (40%)',
    'Furniture and fittings, including electrical fittings (10%)':
        'فرنیچر اور فٹنگ، بجلی کی فٹنگ سمیت (10%)',
    'Know-how, patents, copyrights, trademarks, licences, franchises (25%)':
        'نو ہاؤ، پیٹنٹ، کاپی رائٹ، ٹریڈ مارک، لائسنس، فرنچائز (25%)',
    'Rates from Appendix I of the Income-tax Rules, 2026':
        'شرحیں انکم ٹیکس رولز، 2026 کے ضمیمہ I (Appendix I) سے',
    'Written-down value on 1 April 2026':
        '1 اپریل 2026 کو تحریری قدر (WDV)',
    'The block’s value at the start of the year: last year’s closing value, after its depreciation':
        'سال کے شروع میں بلاک کی قدر: پچھلے سال کی آخری قدر، اس کی فرسودگی کے بعد',
    'Bought during the year':
        'سال میں خریدا',
    'First asset bought: cost':
        'پہلا خریدا اثاثہ: لاگت',
    'What it cost, with freight and installation':
        'اس کی لاگت، ڈھلائی اور تنصیب سمیت',
    'Date it was first put to use':
        'جس تاریخ سے پہلی بار استعمال ہوا',
    'Between 1 April 2026 and 31 March 2027':
        '1 اپریل 2026 اور 31 مارچ 2027 کے درمیان',
    'Second asset bought: cost':
        'دوسرا خریدا اثاثہ: لاگت',
    'Leave blank if none':
        'نہ ہو تو خالی چھوڑیں',
    'Date the second asset was first put to use':
        'جس تاریخ سے دوسرا اثاثہ پہلی بار استعمال ہوا',
    'Sold during the year':
        'سال میں بیچا',
    'Sale price':
        'فروخت کی قیمت',
    'What you got for the assets of this block you sold, with any scrap value':
        'اس بلاک کے بیچے گئے اثاثوں کی ملی رقم، کباڑ کی قدر سمیت',
    'Selling expenses':
        'فروخت کے اخراجات',
    'Brokerage, transport and other costs of the sale only':
        'دلالی، ڈھلائی اور صرف فروخت کے دوسرے اخراجات',
    'Is anything left in the block after the sale?':
        'کیا فروخت کے بعد بلاک میں کچھ بچا ہے؟',
    'Yes, some assets remain':
        'ہاں، کچھ اثاثے بچے ہیں',
    'No, all were sold':
        'نہیں، سب بک گئے',
    'Your block of assets':
        'آپ کا اثاثوں کا بلاک',
    'Enter the block’s value, an asset you bought or a sale.':
        'بلاک کی قدر، کوئی خریدا اثاثہ یا کوئی فروخت درج کریں۔',
    'Tax saved on new machinery':
        'نئی مشینری پر ٹیکس کی بچت',
    'Business expense calculator':
        'کاروباری اخراجات کیلکولیٹر',
    'Work out your advance tax':
        'اپنا ایڈوانس ٹیکس نکالیں',
    'Enter the date each asset you bought was first put to use.':
        'ہر خریدے اثاثے کے پہلی بار استعمال کی تاریخ درج کریں۔',
    'This works out tax year 2026-27: enter dates from 1 April 2026 to 31 March 2027.':
        'یہ ٹیکس سال 2026-27 کا حساب ہے: 1 اپریل 2026 سے 31 مارچ 2027 کے درمیان کی تاریخیں درج کریں۔',
    'Every asset of the block was sold: the sale price less the expenses and the block’s value is a short-term gain, with no depreciation this year (section 74(3)).':
        'بلاک کا ہر اثاثہ بک گیا: فروخت کی قیمت میں سے اخراجات اور بلاک کی قدر گھٹا کر جو بچے وہ قلیل مدتی منافع ہے، اور اس سال کوئی فرسودگی نہیں (دفعہ 74(3))۔',
    'The sale price is more than the block’s value and the selling expenses together: the excess is a short-term gain however long you held the assets (section 74(2)).':
        'فروخت کی قیمت بلاک کی قدر اور فروخت کے اخراجات کے جوڑ سے زیادہ ہے: جتنی زیادہ ہے وہ قلیل مدتی منافع ہے، اثاثے چاہے جتنے عرصے رکھے ہوں (دفعہ 74(2))۔',
    'Every asset of the block was sold for less than its value and the expenses: the difference is a short-term loss, with no depreciation this year (section 74(3)).':
        'بلاک کا ہر اثاثہ اس کی قدر اور اخراجات سے کم میں بکا: فرق قلیل مدتی نقصان ہے، اور اس سال کوئی فرسودگی نہیں (دفعہ 74(3))۔',
    'No gain or loss: the block ends':
        'نہ منافع، نہ نقصان: بلاک ختم',
    'Every asset of the block was sold for exactly its value and the expenses, so there is no depreciation this year (section 74(3)).':
        'بلاک کا ہر اثاثہ ٹھیک اس کی قدر اور اخراجات کے برابر بکا، اس لیے اس سال کوئی فرسودگی نہیں (دفعہ 74(3))۔',
    'No depreciation and no gain for 2026-27':
        '2026-27 میں نہ فرسودگی، نہ منافع',
    'The sale price used up the block’s value, but not its value and the selling expenses together.':
        'فروخت کی قیمت نے بلاک کی قدر پوری ختم کر دی، مگر بلاک کی قدر اور فروخت کے اخراجات کے جوڑ سے آگے نہیں گئی۔',
    'Rate for this block':
        'اس بلاک کی شرح',
    'Depreciation for 2026-27':
        '2026-27 کی فرسودگی',
    'Written-down value on 31 March 2027':
        '31 مارچ 2027 کو تحریری قدر (WDV)',
    'Short-term capital gain':
        'قلیل مدتی سرمایہ جاتی منافع',
    'Short-term capital loss':
        'قلیل مدتی سرمایہ جاتی نقصان',
    'As you entered':
        'جیسا آپ نے درج کیا',
    'First asset bought':
        'پہلا خریدا اثاثہ',
    'Second asset bought':
        'دوسرا خریدا اثاثہ',
    'Less: sale price':
        'منہا: فروخت کی قیمت',
    'Section 41(1)(c)':
        'دفعہ 41(1)(c)',
    'Depreciation at the full rate':
        'پوری شرح پر فرسودگی',
    'Depreciation at half the rate':
        'آدھی شرح پر فرسودگی',
    'Less: selling expenses':
        'منہا: فروخت کے اخراجات',
    'Section 74(2)(a)':
        'دفعہ 74(2)(a)',
    'Less: the block’s value with the assets bought':
        'منہا: خریدے اثاثوں سمیت بلاک کی قدر',
    'Section 74(3)(a)':
        'دفعہ 74(3)(a)',
    'Section 74(2)(b) and (c)':
        'دفعہ 74(2)(b) اور (c)',
    'Depreciation is claimed only up to the year’s business profit; the rest carries forward (section 33(11)).':
        'فرسودگی صرف سال کے کاروباری منافع تک لی جاتی ہے؛ باقی آگے جاتی ہے (دفعہ 33(11))۔',
    'The block stays, at nil: it gets depreciation again only once you buy assets of this kind.':
        'بلاک صفر قدر پر قائم رہتا ہے: اس قسم کے اثاثے پھر خریدنے پر ہی اس پر دوبارہ فرسودگی ملے گی۔',
    'A gain on a block of depreciated assets is short-term however long you held them, so there is no long-term rate on it (section 74(2) and (3)).':
        'فرسودگی والے اثاثوں کے بلاک پر منافع ہمیشہ قلیل مدتی ہوتا ہے، اثاثے چاہے جتنے عرصے رکھے ہوں، اس لیے اس پر طویل مدتی شرح نہیں لگتی (دفعہ 74(2) اور (3))۔',
    'Selling expenses don’t lower the block’s value; they count only when there is a gain (section 74(2)(a)).':
        'فروخت کے اخراجات بلاک کی قدر نہیں گھٹاتے؛ یہ صرف منافع ہونے پر گنے جاتے ہیں (دفعہ 74(2)(a))۔',
}

P = [
    ('^Depreciation for 2026-27: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '2026-27 کی فرسودگی: $1$2$3'),
    ('^The block’s value on 31 March 2027 is (−?₹[\\d,.]+), the start for next year\\.$',
     '31 مارچ 2027 کو بلاک کی قدر $1 ہے، اگلے سال کی شروعات یہیں سے۔'),
    ('^Short-term capital gain: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'قلیل مدتی سرمایہ جاتی منافع: $1$2$3'),
    ('^Short-term capital loss: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'قلیل مدتی سرمایہ جاتی نقصان: $1$2$3'),
    ('^(\\d+) days in use: half rate$',
     '$1 دن استعمال: آدھی شرح'),
    ('^(\\d+) days in use: full rate$',
     '$1 دن استعمال: پوری شرح'),
    ('^The sale price is taken first from the value at the full rate, then from the assets used under (\\d+) days, as the return’s depreciation schedule has done\\.$',
     'فروخت کی قیمت پہلے پوری شرح والی قدر سے، پھر $1 دن سے کم استعمال ہوئے اثاثوں سے گھٹائی گئی ہے، جیسا ریٹرن کے فرسودگی کے شیڈول میں ہوتا آیا ہے۔'),
    ('^(Rate for this block|Depreciation for 2026-27|Written-down value on 31 March 2027|Short-term capital gain|Short-term capital loss): (.+)$',
     '$1: $2'),
]
