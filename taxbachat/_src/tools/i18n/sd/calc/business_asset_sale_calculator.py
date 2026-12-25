"""sd page sd/business-asset-sale-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/business_asset_sale.py (the form) and static/t/biz-asset-sale.js (the result)."""
import config as C

from tools.business_capex import RULE as _R
from ..ui import SHORT

PAGE = dict(
    name='ڪاروباري اثاثي جو وڪرو ۽ گھٽتائي',
    title='ڪاروباري اثاثي جو وڪرو: گھٽتائي، آخري قدر ۽ مختصر مدي جو نفعو' + " | " + C.SITE_NAME,
    desc='ڪاروباري اثاثن جي بلاڪ تي 2026-27 جي گھٽتائي، سال جي آخر جي لکيل قدر ۽ وڪري تي مختصر مدي جو سرمائيدارانه نفعو، دفعي 74 مطابق.',
    blurb='ڪاروبار ۾ استعمال ٿيل مشين، ڪار يا ڪمپيوٽر وڪڻڻ تي سال جي گھٽتائي، بلاڪ جي آخري قدر ۽ مختصر مدي جو نفعو.',
    h1='ڪاروباري اثاثي جو وڪرو ۽ گھٽتائي',
    lede='سال جي شروعات ۾ بلاڪ جي قدر، توهان ڇا خريد ڪيو ۽ ڪڏهن کان استعمال ڪري رهيا آهيو، ۽ ڇا وڪرو ڪيو، داخل ڪريو. سال جي گھٽتائي، ايندڙ سال ويندڙ قدر، ۽ وڪري تي ڪو مختصر مدي جو سرمائيدارانه نفعو يا نقصان نظر ايندو.',
    small='هڪ بلاڪ، ٽيڪس سال 2026-27، صرف عام گھٽتائي (اضافي گھٽتائي نه)، اثاثو صرف ڪاروبار ۾ استعمال، ۽ ڪاروبار حسابن جي ڪتابن تي هلي ٿو، اندازي واري ٽيڪس (presumptive tax) تي نه. گھٽتائي سال جي نفعي تائين ئي ورتي وڃي ٿي (دفعو 33(11)).' + ' ' + SHORT,
    secs=[
        ('هي ڪيئن ڪم ڪري ٿو', [
            'هڪ ئي قسم جا اثاثا گڏجي هڪ بلاڪ ٺاهين ٿا، جنهن جي لکيل قدر تي ان جي شرح سان گھٽتائي ملي ٿي (دفعو 33(3)، قاعدو 25 ۽ Appendix I). سال ۾ خريد ڪيل ۽ {d} ڏينهن کان گھٽ استعمال ٿيل اثاثي کي ان سال اڌ شرح ملي ٿي (دفعو 33(4)).'.format(d=_R['halfDays']),
            'وڪري جي قيمت، ڀنگار جي قدر سميت، بلاڪ جي قدر مان ڪٽجي ٿي، پر صفر کان هيٺ نه (دفعو 41(1)(c)). اسين ان کي پهرين پوري شرح واري قدر مان، پوءِ اڌ شرح وارن اثاثن مان ڪٽيون ٿا، جيئن ريٽرن جي گھٽتائي جي شيڊول ۾ ٿيندو آيو آهي؛ پنهنجي ٽيڪس صلاحڪار سان جانچ ڪريو.',
            'جيڪڏهن وڪري جي قيمت شروعاتي قدر، سال ۾ خريد ڪيل اثاثن ۽ وڪري جي خرچن جي جوڙ کان وڌيڪ آهي، ته جيتري وڌيڪ آهي اهو مختصر مدي جو سرمائيدارانه نفعو آهي، اثاثا ڀلي ڪيترو به عرصو رکيا هجن (دفعو 74(2)).',
            'جيڪڏهن بلاڪ جو هر اثاثو وڪامجي وڃي ته ان سال گھٽتائي ناهي: وڪري جي قيمت مان وڪري جا خرچ، شروعاتي قدر ۽ سال جي خريداري ڪٽي جيڪو بچي اهو مختصر مدي جو سرمائيدارانه نفعو يا نقصان آهي (دفعو 74(3)).',
        ]),
        ('سوال', [
            'ڏهه سال پراڻي مشين مختصر مدي جو اثاثو ڇو؟ دفعو 74 گھٽتائي وارن اثاثن جي بلاڪ تي هر نفعي کي مختصر مدي جو سمجهي ٿو، تنهنڪري ان تي ڊگهي مدي جي شرح ناهي.',
            'ڇا وڪري جا خرچ بلاڪ جي قدر گھٽائين ٿا؟ نه. بلاڪ مان صرف وڪري جي قيمت ڪٽجي ٿي (دفعو 41(1)(c))؛ خرچ صرف نفعو ڪڍڻ وقت ڳڻيا وڃن ٿا (دفعو 74(2)(a)).',
            'ٺاهيندڙن کي نئين مشينري تي ملندڙ اضافي گھٽتائي (دفعو 33(8)) هتي شامل ناهي.',
        ]),
    ],
)

W = {}

E = {
    'The block of assets':
        'اثاثن جو بلاڪ (block of assets)',
    'Kind of asset (its depreciation rate)':
        'اثاثي جو قسم (ان جي گھٽتائي جي شرح)',
    'Machinery and plant, general (15%)':
        'مشينري ۽ پلانٽ، عام (15%)',
    'Moulds used in rubber and plastic goods factories (30%)':
        'ربڙ ۽ پلاسٽڪ جو سامان ٺاهيندڙ ڪارخانن جا سانچا (30%)',
    'Pollution-control, energy-saving or renewable-energy plant (40%)':
        'آلودگي ڪنٽرول، توانائي بچت يا قابلِ تجديد توانائي جو پلانٽ (40%)',
    'Computers and computer software (40%)':
        'ڪمپيوٽر ۽ ڪمپيوٽر سافٽ ويئر (40%)',
    'Motor cars not run on hire (15%)':
        'ڪرائي تي نه هلندڙ موٽر ڪارون (15%)',
    'Buses, lorries and taxis run on hire (30%)':
        'ڪرائي تي هلندڙ بسون، لاريون ۽ ٽيڪسيون (30%)',
    'Buildings not mainly residential, such as a factory, hotel or warehouse (10%)':
        'خاص طور غير رهائشي عمارتون، جهڙوڪ ڪارخانو، هوٽل يا گودام (10%)',
    'Buildings mainly residential, not hotels or boarding houses (5%)':
        'خاص طور رهائشي عمارتون، هوٽل يا بورڊنگ هائوس نه (5%)',
    'Purely temporary structures, such as wooden ones (40%)':
        'مڪمل طور عارضي ڍانچا، جهڙوڪ ڪاٺ جا (40%)',
    'Furniture and fittings, including electrical fittings (10%)':
        'فرنيچر ۽ فٽنگ، بجلي جي فٽنگ سميت (10%)',
    'Know-how, patents, copyrights, trademarks, licences, franchises (25%)':
        'نو هائو، پيٽنٽ، ڪاپي رائيٽ، ٽريڊ مارڪ، لائسنس، فرنچائز (25%)',
    'Rates from Appendix I of the Income-tax Rules, 2026':
        'شرحون انڪم ٽيڪس قاعدن، 2026 جي ضميمي I (Appendix I) مان',
    'Written-down value on 1 April 2026':
        '1 اپريل 2026 تي لکيل قدر (WDV)',
    'The block’s value at the start of the year: last year’s closing value, after its depreciation':
        'سال جي شروعات ۾ بلاڪ جي قدر: پوئين سال جي آخري قدر، ان جي گھٽتائي کان پوءِ',
    'Bought during the year':
        'سال ۾ خريد ڪيل',
    'First asset bought: cost':
        'پهريون خريد ڪيل اثاثو: قيمت',
    'What it cost, with freight and installation':
        'ان جي قيمت، ڍوئڻ ۽ لڳائڻ جي خرچ سميت',
    'Date it was first put to use':
        'جنهن تاريخ کان پهريون ڀيرو استعمال ٿيو',
    'Between 1 April 2026 and 31 March 2027':
        '1 اپريل 2026 ۽ 31 مارچ 2027 جي وچ ۾',
    'Second asset bought: cost':
        'ٻيو خريد ڪيل اثاثو: قيمت',
    'Leave blank if none':
        'نه هجي ته خالي ڇڏيو',
    'Date the second asset was first put to use':
        'جنهن تاريخ کان ٻيو اثاثو پهريون ڀيرو استعمال ٿيو',
    'Sold during the year':
        'سال ۾ وڪرو ڪيل',
    'Sale price':
        'وڪري جي قيمت',
    'What you got for the assets of this block you sold, with any scrap value':
        'هن بلاڪ جي وڪرو ڪيل اثاثن جي ملي رقم، ڀنگار جي قدر سميت',
    'Selling expenses':
        'وڪري جا خرچ',
    'Brokerage, transport and other costs of the sale only':
        'دلالي، ڍوئڻ ۽ صرف وڪري جا ٻيا خرچ',
    'Is anything left in the block after the sale?':
        'ڇا وڪري کان پوءِ بلاڪ ۾ ڪجهه بچيو آهي؟',
    'Yes, some assets remain':
        'ها، ڪجهه اثاثا بچيا آهن',
    'No, all were sold':
        'نه، سڀ وڪامجي ويا',
    'Your block of assets':
        'توهان جو اثاثن جو بلاڪ',
    'Enter the block’s value, an asset you bought or a sale.':
        'بلاڪ جي قدر، ڪو خريد ڪيل اثاثو يا ڪو وڪرو داخل ڪريو.',
    'Tax saved on new machinery':
        'نئين مشينري تي ٽيڪس جي بچت',
    'Business expense calculator':
        'ڪاروباري خرچن جو ڪيلڪيوليٽر',
    'Work out your advance tax':
        'پنهنجو ايڊوانس ٽيڪس ڪڍو',
    'Enter the date each asset you bought was first put to use.':
        'هر خريد ڪيل اثاثي جي پهرين استعمال جي تاريخ داخل ڪريو.',
    'This works out tax year 2026-27: enter dates from 1 April 2026 to 31 March 2027.':
        'هي ٽيڪس سال 2026-27 جو حساب آهي: 1 اپريل 2026 کان 31 مارچ 2027 جي وچ جون تاريخون داخل ڪريو.',
    'Every asset of the block was sold: the sale price less the expenses and the block’s value is a short-term gain, with no depreciation this year (section 74(3)).':
        'بلاڪ جو هر اثاثو وڪامجي ويو: وڪري جي قيمت مان خرچ ۽ بلاڪ جي قدر ڪٽي جيڪو بچي اهو مختصر مدي جو نفعو آهي، ۽ هن سال ڪا گھٽتائي ناهي (دفعو 74(3)).',
    'The sale price is more than the block’s value and the selling expenses together: the excess is a short-term gain however long you held the assets (section 74(2)).':
        'وڪري جي قيمت بلاڪ جي قدر ۽ وڪري جي خرچن جي جوڙ کان وڌيڪ آهي: جيتري وڌيڪ آهي اهو مختصر مدي جو نفعو آهي، اثاثا ڀلي ڪيترو به عرصو رکيا هجن (دفعو 74(2)).',
    'Every asset of the block was sold for less than its value and the expenses: the difference is a short-term loss, with no depreciation this year (section 74(3)).':
        'بلاڪ جو هر اثاثو ان جي قدر ۽ خرچن کان گھٽ ۾ وڪاميو: فرق مختصر مدي جو نقصان آهي، ۽ هن سال ڪا گھٽتائي ناهي (دفعو 74(3)).',
    'No gain or loss: the block ends':
        'نه نفعو، نه نقصان: بلاڪ ختم',
    'Every asset of the block was sold for exactly its value and the expenses, so there is no depreciation this year (section 74(3)).':
        'بلاڪ جو هر اثاثو بلڪل ان جي قدر ۽ خرچن جي برابر وڪاميو، تنهنڪري هن سال ڪا گھٽتائي ناهي (دفعو 74(3)).',
    'No depreciation and no gain for 2026-27':
        '2026-27 ۾ نه گھٽتائي، نه نفعو',
    'The sale price used up the block’s value, but not its value and the selling expenses together.':
        'وڪري جي قيمت بلاڪ جي قدر پوري ختم ڪري ڇڏي، پر بلاڪ جي قدر ۽ وڪري جي خرچن جي جوڙ کان اڳتي نه وئي.',
    'Rate for this block':
        'هن بلاڪ جي شرح',
    'Depreciation for 2026-27':
        '2026-27 جي گھٽتائي',
    'Written-down value on 31 March 2027':
        '31 مارچ 2027 تي لکيل قدر (WDV)',
    'Short-term capital gain':
        'مختصر مدي جو سرمائيدارانه نفعو',
    'Short-term capital loss':
        'مختصر مدي جو سرمائيدارانه نقصان',
    'As you entered':
        'جيئن توهان داخل ڪيو',
    'First asset bought':
        'پهريون خريد ڪيل اثاثو',
    'Second asset bought':
        'ٻيو خريد ڪيل اثاثو',
    'Less: sale price':
        'ڪٽوتي: وڪري جي قيمت',
    'Section 41(1)(c)':
        'دفعو 41(1)(c)',
    'Depreciation at the full rate':
        'پوري شرح تي گھٽتائي',
    'Depreciation at half the rate':
        'اڌ شرح تي گھٽتائي',
    'Less: selling expenses':
        'ڪٽوتي: وڪري جا خرچ',
    'Section 74(2)(a)':
        'دفعو 74(2)(a)',
    'Less: the block’s value with the assets bought':
        'ڪٽوتي: خريد ڪيل اثاثن سميت بلاڪ جي قدر',
    'Section 74(3)(a)':
        'دفعو 74(3)(a)',
    'Section 74(2)(b) and (c)':
        'دفعو 74(2)(b) ۽ (c)',
    'Depreciation is claimed only up to the year’s business profit; the rest carries forward (section 33(11)).':
        'گھٽتائي صرف سال جي ڪاروباري نفعي تائين ورتي ويندي آهي؛ باقي اڳتي ويندي آهي (دفعو 33(11)).',
    'The block stays, at nil: it gets depreciation again only once you buy assets of this kind.':
        'بلاڪ صفر قدر تي قائم رهي ٿو: هن قسم جا اثاثا وري خريد ڪرڻ تي ئي ان تي وري گھٽتائي ملندي.',
    'A gain on a block of depreciated assets is short-term however long you held them, so there is no long-term rate on it (section 74(2) and (3)).':
        'گھٽتائي وارن اثاثن جي بلاڪ تي نفعو هميشه مختصر مدي جو هوندو آهي، اثاثا ڀلي ڪيترو به عرصو رکيا هجن، تنهنڪري ان تي ڊگهي مدي جي شرح نه لڳندي (دفعو 74(2) ۽ (3)).',
    'Selling expenses don’t lower the block’s value; they count only when there is a gain (section 74(2)(a)).':
        'وڪري جا خرچ بلاڪ جي قدر نٿا گھٽائين؛ اهي صرف نفعو هجڻ تي ڳڻيا وڃن ٿا (دفعو 74(2)(a)).',
}

P = [
    ('^Depreciation for 2026-27: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '2026-27 جي گھٽتائي: $1$2$3'),
    ('^The block’s value on 31 March 2027 is (−?₹[\\d,.]+), the start for next year\\.$',
     '31 مارچ 2027 تي بلاڪ جي قدر $1 آهي، ايندڙ سال جي شروعات هتان کان.'),
    ('^Short-term capital gain: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'مختصر مدي جو سرمائيدارانه نفعو: $1$2$3'),
    ('^Short-term capital loss: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'مختصر مدي جو سرمائيدارانه نقصان: $1$2$3'),
    ('^(\\d+) days in use: half rate$',
     '$1 ڏينهن استعمال: اڌ شرح'),
    ('^(\\d+) days in use: full rate$',
     '$1 ڏينهن استعمال: پوري شرح'),
    ('^The sale price is taken first from the value at the full rate, then from the assets used under (\\d+) days, as the return’s depreciation schedule has done\\.$',
     'وڪري جي قيمت پهرين پوري شرح واري قدر مان، پوءِ $1 ڏينهن کان گھٽ استعمال ٿيل اثاثن مان ڪٽي وئي آهي، جيئن ريٽرن جي گھٽتائي جي شيڊول ۾ ٿيندو آيو آهي.'),
    ('^(Rate for this block|Depreciation for 2026-27|Written-down value on 31 March 2027|Short-term capital gain|Short-term capital loss): (.+)$',
     '$1: $2'),
]
