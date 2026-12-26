"""sd page sd/nri-share-fund-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/nri_share_fund.py (the form and the page) and static/t/nri-share-fund.js (the result).
The rates and the yearly exemption in PAGE come from static/tax.js through taxjs, as on the English page."""
import config as C
from taxjs import F, rupees

from ..ui import SHORT

def _r(x):
    return f"{round(x * 100, 2):g}%"


_ST, _LT, _TOP = _r(F.special["stcg111a"]), _r(F.special["ltcg112a"]), _r(F.slabs[-1][2])
_EX = rupees(F.L["ltcgExempt"]).replace(" lakh", ' لک')

PAGE = dict(
    name='شيئرن ۽ ميوچوئل فنڊن تي NRI جو ٽيڪس',
    title='ڀارتي شيئرن ۽ ميوچوئل فنڊن تي NRI جو ٽيڪس: ٽيڪس، TDS ۽ ريفنڊ' + " | " + C.SITE_NAME,
    desc='NRI طور ڀارتي شيئر يا ميوچوئل فنڊ وڪڻيا؟ غير رهائشي طور ٽيڪس، بنيادي ڇوٽ يا ريبيٽ ڇو نه ٿي ملي، ۽ TDS جو ريفنڊ يا باقي ٽيڪس ڏسو.',
    blurb='ڀارتي شيئرن ۽ ميوچوئل فنڊن جي نفعي تي غير رهائشي جو ٽيڪس، نفعي تي بنيادي ڇوٽ جي حد ۽ ريبيٽ کان سواءِ، TDS سان ملائي: توهان جو ريفنڊ يا باقي ٽيڪس.',
    h1='ڀارتي شيئرن ۽ ميوچوئل فنڊن تي NRI جو ٽيڪس: ٽيڪس، TDS ۽ ريفنڊ',
    lede='جيڪڏهن سڄو سال توهان غير رهائشي (non-resident) رهيا ۽ ڀارتي شيئر يا ميوچوئل فنڊ جا يونٽ وڪڻيا، ته قسم موجب پنهنجا نفعا، ٻي ڀارتي آمدني ۽ TDS ڀريو. توهان کي غير رهائشي طور ٽيڪس، ايتري ئي آمدني واري رهائشي جو ٽيڪس، ۽ اهو ڏسڻ ۾ ايندو ته ريفنڊ ملندو يا ٽيڪس باقي آهي.',
    small=('ٽيڪس سال {ty}، اهو فرد جيڪو سڄو سال غير رهائشي رهيو، نفعا اڳ ۾ ئي رپين ۾ ڳڻيل، ۽ ٽيڪس معاهدي (treaty) جي ڪا رعايت ناهي. سرچارج (surcharge) ۽ 4% سيس (cess) شامل آهن. رهائشي وارو انگ 60 سالن کان گهٽ عمر واري رهائشي جو آهي.').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR) + " " + SHORT,
    secs=[
        ('غير رهائشي جو ٽيڪس ڪيئن نڪري ٿو', [
            ('شرحون رهائشي جهڙيون: لسٽ ٿيل شيئرن ۽ ايڪوٽي فنڊن جو ٿوري مدي جو نفعو {st} (سيڪشن 196)؛ ڊگهي مدي جي نفعي ۾ سال جي {ex} کان مٿي واري حصي تي {lt} (سيڪشن 198)؛ ڊگهي مدي جا ٻيا نفعا {lt} (سيڪشن 197)؛ باقي ٿوري مدي جا نفعا سليب جي شرح سان.').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'نفعي تي بنيادي ڇوٽ ناهي: سيڪشن 196(2)، 197(2) ۽ 198(3) بچيل بنيادي ڇوٽ جي حد سان اهي نفعا گهٽائڻ جي سهولت رڳو “رهائشي فرد يا هندو غير ورهايل خاندان” کي ڏين ٿا.',
            'ريبيٽ ناهي: سيڪشن 156 “ڀارت ۾ رهائشي فرد” لاءِ آهي، تنهنڪري غير رهائشي کي ڪنهن به نظام ۾ اها نه ٿي ملي.',
            'وڏي آمدني تي سرچارج (surcharge)، انهن نفعن تي ڪڏهن به 15% کان وڌيڪ نه، پوءِ 4% صحت ۽ تعليم سيس (cess).',
            'TDS ٽيڪس مان ڪٽجي ٿو. جيڪڏهن توهان جي ٽيڪس کان وڌيڪ TDS ڪٽيو ويو، ته وڌيڪ رقم رڳو ريٽرن (ITR-2) ڀرڻ تي واپس ملي ٿي.',
        ]),
        ('غير رهائشي تي TDS', [
            ('فنانس ايڪٽ، 2026، پهريون شيڊول، حصو II: سيڪشن 196 جي ٿوري مدي جي نفعي تي {st}، ڊگهي مدي جي نفعي تي {lt} (سيڪشن 198 واري تي رڳو {ex} کان مٿي)، NRO وياج جهڙي ٻي آمدني تي {top}، گڏ سرچارج ۽ سيس.').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'هر ادائيگي ڪندڙ رڳو پنهنجي ادائيگين تي TDS ڳڻي ٿو، تنهنڪري Form 168 (پراڻو Form 26AS) جو جوڙ توهان جي سڄي سال جي ٽيڪس کان مختلف ٿي سگهي ٿو.',
        ]),
        ('هي صفحو ڇا نٿو ڪري', [
            'هي هر نفعو الڳ نٿو ڳڻي: شيئر يا ميوچوئل فنڊ ڪيلڪيوليٽر، يا پنهنجي بروڪر جو اسٽيٽمينٽ استعمال ڪريو، ۽ هتي ڪل رقمون ڀريو.',
            'هي نفعي کي پرڏيهي ڪرنسي ۾ نٿو بدلائي. غير رهائشي لاءِ ڀارتي ڪمپني جي شيئرن تي نفعو، لسٽ ٿيل ايڪوٽي شيئرن کان سواءِ، ان ئي پرڏيهي ڪرنسي ۾ ڳڻيو وڃي ٿو جنهن سان شيئر خريد ڪيا ويا (سيڪشن 72(6)). ان لاءِ هڪ ڪيلڪيوليٽر اچڻ وارو آهي.',
            'هي ڪو ٽيڪس معاهدو (treaty) لاڳو نٿو ڪري؛ توهان جي ملڪ سان معاهدو ڪجهه نفعن تي ٽيڪس گهٽائي سگهي ٿو.',
        ]),
    ],
)

W = {}

E = {
    'Your regime for the year':
        'هن سال لاءِ توهان جو ٽيڪس نظام',
    'Non-residents can choose either. The new regime is the default':
        'غير رهائشي ڪو به چونڊي سگهن ٿا. نئون نظام پاڻمرادو لاڳو ٿئي ٿو',
    'Your gains in the year, after costs':
        'سال ۾ توهان جا نفعا، خرچ ڪٽي',
    'Short-term gains: listed shares and equity funds':
        'ٿوري مدي جا نفعا: لسٽ ٿيل شيئر ۽ ايڪوٽي فنڊ',
    'Long-term gains: listed shares and equity funds':
        'ڊگهي مدي جا نفعا: لسٽ ٿيل شيئر ۽ ايڪوٽي فنڊ',
    'Short-term gains taxed at slab rates':
        'سليب جي شرح سان ٽيڪس وارا ٿوري مدي جا نفعا',
    'A loss goes in with a minus sign. Take the gains from your broker’s or fund house’s capital gains statement.':
        'نقصان مائنس جي نشان سان ڀريو. نفعا پنهنجي بروڪر يا فنڊ هائوس جي سرمائي نفعي جي اسٽيٽمينٽ مان وٺو.',
    'Your other Indian income and TDS':
        'توهان جي ٻي ڀارتي آمدني ۽ TDS',
    'Other Indian income':
        'ٻي ڀارتي آمدني',
    'TDS deducted in the year':
        'سال ۾ ڪٽيل TDS',
    'All of it, from Form 168 (old Form 26AS) or your AIS':
        'سڄو، Form 168 (پراڻو Form 26AS) يا توهان جي AIS مان',
    'Advance or self-assessment tax paid':
        'ڀريل ايڊوانس ٽيڪس يا سيلف اسيسمينٽ ٽيڪس',
    'Losses from earlier years':
        'اڳين سالن جا نقصان',
    'Short-term loss brought forward':
        'اڳيان کنيل ٿوري مدي جو نقصان',
    'Long-term loss brought forward':
        'اڳيان کنيل ڊگهي مدي جو نقصان',
    'Enter your gains to see the tax and the refund.':
        'ٽيڪس ۽ ريفنڊ ڏسڻ لاءِ پنهنجا نفعا ڀريو.',
    'Your tax and TDS':
        'توهان جو ٽيڪس ۽ TDS',
    'Work out the gain on each share sale':
        'هر شيئر وڪري جو نفعو ڳڻيو',
    'Work out the gain on each fund redemption':
        'هر فنڊ ريڊيمپشن جو نفعو ڳڻيو',
    'Enter the TDS from Form 168 (old Form 26AS) or your AIS to see the refund or the balance.':
        'ريفنڊ يا باقي ٽيڪس ڏسڻ لاءِ Form 168 (پراڻو Form 26AS) يا AIS مان TDS ڀريو.',
    '<em>Your TDS covers your tax exactly</em>':
        '<em>توهان جو TDS توهان جي ٽيڪس جي بلڪل برابر آهي</em>',
    'Your TDS covers your tax exactly':
        'توهان جو TDS توهان جي ٽيڪس جي بلڪل برابر آهي',
    'Short-term gains, listed shares and equity funds':
        'ٿوري مدي جا نفعا، لسٽ ٿيل شيئر ۽ ايڪوٽي فنڊ',
    'Short-term gains at slab rates':
        'سليب شرح وارا ٿوري مدي جا نفعا',
    'Long-term gains, listed shares and equity funds':
        'ڊگهي مدي جا نفعا، لسٽ ٿيل شيئر ۽ ايڪوٽي فنڊ',
    'Of which tax-free':
        'ان مان ٽيڪس کان آزاد',
    'Tax as a non-resident':
        'غير رهائشي طور ٽيڪس',
    'TDS and tax paid':
        'TDS ۽ ڀريل ٽيڪس',
    'Balance to pay':
        'ڀرڻ باقي',
    'A resident with the same income would pay':
        'ايتري ئي آمدني وارو رهائشي ايترو ٽيڪس ڀري ها',
    'TDS on these gains at the Part II rates (estimate)':
        'حصي II جي شرحن تي انهن نفعن تي TDS (اندازو)',
    'The refund comes only through your return: file ITR-2 for the year and check that all the TDS shows in Form 168 (old Form 26AS).':
        'ريفنڊ رڳو ريٽرن ذريعي ملي ٿو: سال جو ITR-2 ڀريو ۽ جانچيو ته سڄو TDS Form 168 (پراڻو Form 26AS) ۾ نظر اچي ٿو.',
    'Pay the balance as self-assessment tax before you file, or as advance tax during the year: interest can run on tax paid late.':
        'باقي ٽيڪس ريٽرن ڀرڻ کان اڳ سيلف اسيسمينٽ ٽيڪس طور، يا سال دوران ايڊوانس ٽيڪس طور ڀريو: دير سان ڀريل ٽيڪس تي وياج لڳي سگهي ٿو.',
    'Losses set off':
        'نقصان جي ترتيب',
    'A short-term loss meets any gain, a long-term loss only long-term gains':
        'ٿوري مدي جو نقصان ڪنهن به نفعي مان ڪٽجي ٿو، ڊگهي مدي جو نقصان رڳو ڊگهي مدي جي نفعي مان',
    'Other Indian income and short-term gains at slab rates':
        'ٻي ڀارتي آمدني ۽ سليب شرح وارا ٿوري مدي جا نفعا',
    'No rebate for a non-resident':
        'غير رهائشي کي ريبيٽ ناهي',
    'Tax-free long-term gains':
        'ٽيڪس کان آزاد ڊگهي مدي جا نفعا',
    'Tax at special rates':
        'خاص شرحن تي ٽيڪس',
    'On a larger income, capped on these gains':
        'وڏي آمدني تي، انهن نفعن تي حد سان',
    'Health and education cess':
        'صحت ۽ تعليم سيس (cess)',
    'On the tax and surcharge':
        'ٽيڪس ۽ سرچارج تي',
    'Less TDS and tax paid':
        'ڪٽيو: TDS ۽ ڀريل ٽيڪس',
    'Gains are taken in rupees, as you enter them. A non-resident’s gain on shares in an Indian company, other than listed equity shares, is first worked out in the foreign currency used to buy them (section 72(6)); a calculator for that is coming.':
        'نفعا رپين ۾ ائين ئي ورتا وڃن ٿا جيئن توهان ڀريو ٿا. ڀارتي ڪمپني جي شيئرن تي غير رهائشي جو نفعو، لسٽ ٿيل ايڪوٽي شيئرن کان سواءِ، پهرين ان پرڏيهي ڪرنسي ۾ ڳڻيو وڃي ٿو جنهن سان اهي خريد ڪيا ويا (سيڪشن 72(6))؛ ان لاءِ هڪ ڪيلڪيوليٽر اچڻ وارو آهي.',
}

P = [
    ('^Held (\\d+) months or less, STT paid on the sale\\. Taxed at ([\\d.]+%)$',
     '$1 مهينا يا گهٽ رکيل، وڪري تي STT ڀريل. ٽيڪس $2'),
    ('^Held more than (\\d+) months, STT paid\\. ([\\d.]+%) on the part over (₹[\\d.]+ (?:lakh|crore))$',
     '$1 مهينن کان وڌيڪ رکيل، STT ڀريل. $3 کان مٿي واري حصي تي $2'),
    ('^Unlisted shares, and funds other than equity funds, held more than (\\d+) months\\. Taxed at ([\\d.]+%)$',
     'غير لسٽ ٿيل شيئر، ۽ ايڪوٽي فنڊن کان سواءِ ٻيا فنڊ، $1 مهينن کان وڌيڪ رکيل. ٽيڪس $2'),
    ('^Unlisted shares held (\\d+) months or less, and debt funds bought from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 مهينا يا گهٽ رکيل غير لسٽ ٿيل شيئر، ۽ $2 کان خريد ڪيل ڊيٽ فنڊ'),
    ('^NRO interest, rent after the ([\\d.]+%) deduction, dividends$',
     'NRO وياج، $1 ڪٽوتي کان پوءِ ڪرايو، ڊيويڊنڊ'),
    ('^Your tax as a non-resident: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'غير رهائشي طور توهان جو ٽيڪس: $1\u200e$2$3'),
    ('^TDS refund due: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'TDS جو ملڻ وارو ريفنڊ: $1\u200e$2$3'),
    ('^Tax still to pay: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'اڃا ڀرڻ وارو ٽيڪس: $1\u200e$2$3'),
    ('^Tax as a non-resident: (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     'غير رهائشي طور ٽيڪس: $1. TDS ۽ ڀريل ٽيڪس: $2.'),
    ('^No basic exemption against your gains: a resident with the same income would have (−?₹[\\d,.]+) of the unused basic exemption taken off these gains \\(sections 196\\(2\\), 197\\(2\\) and 198\\(3\\) are for “an individual or a Hindu undivided family, being a resident”\\)\\.$',
     'نفعي تي بنيادي ڇوٽ ناهي: ايتري ئي آمدني واري رهائشي جي انهن نفعن مان $1 جي بچيل بنيادي ڇوٽ ڪٽجي ها (سيڪشن 196(2)، 197(2) ۽ 198(3) رڳو “رهائشي فرد يا هندو غير ورهايل خاندان” لاءِ آهن).'),
    ('^No rebate: a resident would get (−?₹[\\d,.]+) off under section 156, which is for “an individual resident in India”\\.$',
     'ريبيٽ ناهي: رهائشي کي سيڪشن 156 تحت $1 جي ڇوٽ ملي ها، جيڪا رڳو “ڀارت ۾ رهائشي فرد” لاءِ آهي.'),
    ('^At the Part II rates a broker or fund house would usually deduct about (−?₹[\\d,.]+) on these gains\\. Form 168 \\(old Form 26AS\\) shows what was actually deducted\\.$',
     'حصي II جي شرحن تي بروڪر يا فنڊ هائوس انهن نفعن تي عام طور تقريبن $1 TDS ڪٽيندو. اصل ۾ ڪيترو ڪٽيو ويو، اهو Form 168 (پراڻو Form 26AS) ۾ نظر اچي ٿو.'),
    ('^Losses left over: (−?₹[\\d,.]+), to carry forward if you file your return by the due date\\.$',
     'بچيل نقصان: $1، جيڪڏهن توهان ريٽرن مقرر تاريخ تائين ڀريو ته اڳيان کڻي سگهجي ٿو.'),
    ('^The first (−?₹[\\d,.]+) of long-term gains on listed shares and equity funds \\(section 198\\)$',
     'لسٽ ٿيل شيئرن ۽ ايڪوٽي فنڊن جي ڊگهي مدي جي نفعي جا پهريان $1 (سيڪشن 198)'),
    ('^Short-term gains at ([\\d.]+%), long-term at ([\\d.]+%), with no basic exemption against them$',
     'ٿوري مدي جا نفعا $1، ڊگهي مدي جا $2، انهن تي بنيادي ڇوٽ ڪٽڻ کان سواءِ'),
    ('^My tax as a non-resident on Indian shares and funds for (\\d{4}-\\d{2}): (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     '$1 لاءِ ڀارتي شيئرن ۽ فنڊن تي غير رهائشي طور منهنجو ٽيڪس: $2. TDS ۽ ڀريل ٽيڪس: $3.'),
]
