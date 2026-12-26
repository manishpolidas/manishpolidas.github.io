"""sd page sd/property-buyer-checklist/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/property_buyer.py (the form) and static/t/property-buyer.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='ملڪيت خريدار جي ٽيڪس چيڪ لسٽ',
    title='گهر خريد ڪرڻ وقت ٽيڪس جي چيڪ لسٽ: TDS، اسٽامپ ڊيوٽي قيمت ۽ نقد' + " | " + C.SITE_NAME,
    desc='گهر، فليٽ يا پلاٽ خريد ڪري رهيا آهيو؟ ڪٽڻ وارو TDS ۽ جمع ڪرڻ جي تاريخ، اسٽامپ ڊيوٽي قيمت جو فرق، نقد جي حد ۽ NRI وڪڻندڙ جو اصول ڏسو.',
    blurb='گهر يا پلاٽ خريد ڪري رهيا آهيو: ڪٽڻ وارو TDS ۽ جمع ڪرڻ جي تاريخ، اسٽامپ ڊيوٽي قيمت جو فرق، نقد جي حد ۽ NRI وڪڻندڙ جو اصول.',
    h1='ملڪيت خريدار جي ٽيڪس چيڪ لسٽ',
    lede='گهر، فليٽ يا پلاٽ خريد ڪري رهيا آهيو؟ قيمت، اسٽامپ ڊيوٽي قيمت ۽ ادائگي جي تاريخ وجهو. ڪيترو TDS ڪٽڻو آهي ۽ ڪڏهن تائين جمع ڪرڻو آهي، اسٽامپ ڊيوٽي قيمت جو فرق توهان جي آمدني آهي يا نه، نقد هلي سگهي ٿو يا نه، ۽ وڪڻندڙ غير رهاڪو هجي ته ڇا بدلجي ٿو، اهو نظر ايندو.',
    small='ان فرد لاءِ جيڪو 1 اپريل 2026 کان ڪنهن ٻئي فرد کان زمين يا عمارت (زرعي زمين نه) خريد ڪري ٿو. TDS، فرق ۽ نقد جو اصول هن سائيٽ جي ملڪيت TDS، NRI ملڪيت TDS، اسٽامپ ڊيوٽي قيمت فرق ۽ نقد اصول ڪيلڪيوليٽرن سان ڪڍيا وڃن ٿا.' + ' ' + SHORT,
    secs=[
        ('چيڪ لسٽ ڪيئن ٺهي ٿي', [
            'پهريان وڪڻندڙ جو PAN وٺو. PAN نه هجي ته TDS گهٽ ۾ گهٽ 20% (دفعو 397(2)). رهاڪو وڪڻندڙ: قيمت يا اسٽامپ ڊيوٽي قيمت مان جيڪا وڌيڪ هجي ان جو 1%، جڏهن انهن مان ڪا ₹50 لک يا وڌيڪ هجي (دفعو 393(1)، جدول نمبر 3(i)، پراڻو 194-IA؛ Note 3، فنانس ايڪٽ، 2026 مطابق بدليل).',
            'ڪٽوتي وارو مهينو پورو ٿيڻ کان ٽيهن ڏينهن اندر اي فائلنگ پورٽل تي Form 141 سان TDS جمع ڪريو (قاعدو 218(3))، ۽ ان کان پوءِ پندرهن ڏينهن اندر وڪڻندڙ کي Form 132 ڏيو. TAN جي ضرورت ناهي. غير رهاڪو وڪڻندڙ: سڄي قيمت تي سرمائي جي فائدي جي شرح، سرچارج ۽ سيس سميت، ₹50 لک جي ڪا حد ناهي (دفعو 393(2)، پراڻو 195).',
        ]),
        ('اسٽامپ ڊيوٽي قيمت جو فرق ۽ نقد', [
            'اسٽامپ ڊيوٽي قيمت قيمت کان، ₹50,000 ۽ قيمت جي 10% مان جيڪو وڌيڪ هجي ان کان به وڌيڪ هجي، ته سڄو فرق توهان جي ٻين ذريعن مان آمدني آهي (دفعو 92(2)(m)، پراڻو 56(2)(x)). مائٽ کان خريد تي هي اصول لاڳو ناهي.',
            'وڪڻندڙ ملڪيت لاءِ ₹20,000 يا وڌيڪ نقد نٿو وٺي سگهي، پيشگي به (دفعو 185؛ دفعو 189(c) ۾ “specified sum”)، نه ته ان تي اوترو ئي ڏنڊ لڳي سگهي ٿو (دفعو 450). اڪائونٽ پيئي چيڪ، ڊرافٽ يا بئنڪ ٽرانسفر سان ڏيو.',
        ]),
        ('مثال', [
            'آشا هڪ رهاڪو کان ₹80,00,000 ۾ فليٽ خريد ڪري ٿي ۽ 20 آگسٽ 2026 تي رجسٽري ڪرائي ٿي. اسٽامپ ڊيوٽي قيمت ₹92,00,000 آهي. TDS وڌيڪ رقم جو 1%: ₹92,000؛ وڪڻندڙ کي ₹79,08,000. Form 141 سان 30 سيپٽمبر 2026 تائين جمع، Form 132 15 آڪٽوبر 2026 تائين. فرق ₹12,00,000، ₹8,00,000 کان وڌيڪ: هي 2026-27 ۾ هن جي آمدني آهي.',
        ]),
    ],
)

W = {}

E = {
    'The deal':
        'سودو',
    'The seller is':
        'وڪڻندڙ آهي',
    'Resident in India':
        'ڀارت جو رهاڪو',
    'Non-resident (NRI)':
        'غير رهاڪو (NRI)',
    'For tax, not citizenship. A non-resident seller means a different TDS':
        'ٽيڪس جي لحاظ کان، شهريت نه. وڪڻندڙ غير رهاڪو هجي ته TDS الڳ',
    'Price you pay':
        'توهان جيڪا قيمت ڏيو ٿا',
    'All of it: the token, the advances and the rest':
        'سڄي: ٽوڪن، پيشگيون ۽ باقي',
    'Stamp duty value':
        'اسٽامپ ڊيوٽي قيمت',
    'The circle rate or ready reckoner value the registrar adopts. Blank if the same as the price':
        'رجسٽرار جيڪا سرڪاري قيمت وٺي ٿو. قيمت جي برابر هجي ته خالي ڇڏيو',
    'Date you pay':
        'ادائگي جي تاريخ',
    'The registration date, or the day you pay most of the price':
        'رجسٽري جي تاريخ، يا جنهن ڏينهن قيمت جو گهڻو حصو ڏيو ٿا',
    'The seller has not given me a PAN':
        'وڪڻندڙ مون کي PAN ناهي ڏنو',
    'Paid in cash':
        'نقد ڏنو',
    'Any part of the price, the token or an advance, in cash':
        'قيمت، ٽوڪن يا پيشگي جو ڪو به حصو، نقد ۾',
    'Agreement signed before registration':
        'رجسٽري کان اڳ ٿيل معاهدو',
    'The agreement fixing the price was signed on an earlier date than the registration':
        'قيمت طئي ڪندڙ معاهدو رجسٽري کان اڳ واري تاريخ تي ٿيو هو',
    'Part of the price was paid on or before the agreement date by account payee cheque, draft or bank transfer':
        'قيمت جو ڪجهه حصو معاهدي جي تاريخ تي يا ان کان اڳ اڪائونٽ پيئي چيڪ، ڊرافٽ يا بئنڪ ٽرانسفر سان ڏنو ويو هو',
    'Stamp duty value on the agreement date':
        'معاهدي جي تاريخ تي اسٽامپ ڊيوٽي قيمت',
    'Used instead of the value above when both boxes are ticked':
        'ٻنهي خانن تي نشان هجي ته مٿين قيمت جي بدران هي ورتي وڃي ٿي',
    'You and the seller':
        'توهان ۽ وڪڻندڙ',
    'I am buying from a relative':
        'آئون ڪنهن مائٽ کان خريد ڪري رهيو/رهي آهيان',
    'Your other taxable income this year':
        'هن سال توهان جي ٻي ٽيڪس لائق آمدني',
    'After deductions. Only to estimate the tax on a stamp duty value gap':
        'ڪٽوتين کان پوءِ. صرف اسٽامپ ڊيوٽي قيمت جي فرق تي ٽيڪس جي اندازي لاءِ',
    'A non-resident seller has owned it':
        'غير رهاڪو وڪڻندڙ وٽ هي ڪيتري عرصي کان آهي',
    'More than 24 months':
        '24 مهينن کان وڌيڪ',
    '24 months or less':
        '24 مهينا يا گهٽ',
    'Your purchase':
        'توهان جي خريد',
    'Enter the price you pay to see your checklist.':
        'پنهنجي چيڪ لسٽ ڏسڻ لاءِ توهان جيڪا قيمت ڏيو ٿا، اها وجهو.',
    'TDS on each payment, with joint buyers or sellers':
        'هر ادائگي تي TDS، گڏيل خريدارن يا وڪڻندڙن سميت',
    'Check the date you pay.':
        'ادائگي جي تاريخ جانچيو.',
    'Seller':
        'وڪڻندڙ',
    'The seller has not given a PAN: a higher rate can apply unless they give you the details in rule 217. Ask for them in writing.':
        'وڪڻندڙ PAN ناهي ڏنو: قاعدو 217 واري تفصيل نه ڏئي ته وڌيڪ شرح لڳي سگهي ٿي. اها لکت ۾ گهرو.',
    'Check the seller’s PAN before the first payment.':
        'پهرين ادائگي کان اڳ وڪڻندڙ جو PAN جانچيو.',
    'TDS is on the stamp duty value, as it is higher than the price.':
        'TDS اسٽامپ ڊيوٽي قيمت تي آهي، ڇو ته اها قيمت کان وڌيڪ آهي.',
    'TDS rate':
        'TDS جي شرح',
    'TDS to deduct':
        'ڪٽڻ وارو TDS',
    'You pay the seller':
        'توهان وڪڻندڙ کي ڏيو ٿا',
    'Deposit the TDS by':
        'TDS جمع ڪرڻ جي آخري تاريخ',
    'Give the seller Form 132 by':
        'وڪڻندڙ کي Form 132 ڏيڻ جي آخري تاريخ',
    'File Form 144 by':
        'Form 144 ڀرڻ جي آخري تاريخ',
    'Give the seller Form 131 by':
        'وڪڻندڙ کي Form 131 ڏيڻ جي آخري تاريخ',
    'Enter the date you pay to see the deposit dates.':
        'جمع ڪرڻ جون تاريخون ڏسڻ لاءِ ادائگي جي تاريخ وجهو.',
    'Bought from a relative: a stamp duty value gap is not your income (section 92(3)).':
        'مائٽ کان خريد: اسٽامپ ڊيوٽي قيمت جو فرق توهان جي آمدني ناهي (دفعو 92(3)).',
    'Ask the registrar for the stamp duty value: if it is more than the price by more than the limit, the gap is your income.':
        'رجسٽرار کان اسٽامپ ڊيوٽي قيمت پڇو: جيڪڏهن اها قيمت کان حد کان وڌيڪ مٿي آهي، ته فرق توهان جي آمدني آهي.',
    'The stamp duty value on the agreement date is used: the agreement was signed earlier and part paid through a bank.':
        'معاهدي جي تاريخ واري اسٽامپ ڊيوٽي قيمت ورتي وئي آهي: معاهدو اڳ ٿيو ۽ ڪجهه ادائگي بئنڪ ذريعي ٿي.',
    'The stamp duty value is not above the price: no income to declare.':
        'اسٽامپ ڊيوٽي قيمت قيمت کان وڌيڪ ناهي: ٻڌائڻ لاءِ ڪا آمدني ناهي.',
    'Stamp duty value above the price':
        'قيمت کان وڌيڪ اسٽامپ ڊيوٽي قيمت',
    'Limit for the gap':
        'فرق جي حد',
    'Income to declare':
        'ٻڌائڻ واري آمدني',
    'Estimated extra tax, with cess':
        'اندازي مطابق اضافي ٽيڪس، سيس سميت',
    'The extra tax is an estimate at slab rates, from the other income you entered.':
        'اضافي ٽيڪس توهان جي وڌل ٻي آمدني مان سليب شرحن تي هڪ اندازو آهي.',
    'Cash limit (section 185)':
        'نقد جي حد (دفعو 185)',
    'The cash is more than the price: check the figures.':
        'نقد قيمت کان وڌيڪ آهي: انگ جانچيو.',
    'TDS is deducted from each payment. The dates above are for a payment on the date you entered; a token or instalment paid in another month has its own dates.':
        'TDS هر ادائگي مان ڪٽجي ٿو. مٿيون تاريخون توهان جي وڌل تاريخ واري ادائگي لاءِ آهن؛ ڪنهن ٻئي مهيني ۾ ڏنل ٽوڪن يا قسط جون پنهنجون تاريخون هونديون آهن.',
    'A lower deduction certificate (Form 128) that the seller gets before the sale can cut this TDS.':
        'وڪڻندڙ وڪري کان اڳ گهٽ ڪٽوتي جو سرٽيفڪيٽ (Form 128) وٺي ته هي TDS گهٽجي سگهي ٿو.',
    'Figures are worked out by the site’s TDS, stamp duty value and cash rules calculators. Information, not advice.':
        'انگ هن سائيٽ جي TDS، اسٽامپ ڊيوٽي قيمت ۽ نقد اصول ڪيلڪيوليٽرن سان ڪڍيا ويا آهن. هي معلومات آهي، صلاح نه.',
    'Your checklist':
        'توهان جي چيڪ لسٽ',
    'Download calendar file (.ics)':
        'ڪئلينڊر فائل (.ics) ڊائونلوڊ ڪريو',
    'No TDS to deduct':
        'ڪو TDS نه ڪٽڻو',
}

P = [
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|), deposit by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     'ڪٽڻ وارو TDS: $1$2$3، $4 تائين جمع ڪريو'),
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ڪٽڻ وارو TDS: $1$2$3'),
    ('^You pay the seller (−?₹[\\d,.]+)\\.$',
     'توهان وڪڻندڙ کي $1 ڏيو ٿا.'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. One more point needs action: see the checklist\\.$',
     'توهان وڪڻندڙ کي $1 ڏيو ٿا. هڪ ٻي ڳالهه تي قدم کڻڻو آهي: چيڪ لسٽ ڏسو.'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. Two more points need action: see the checklist\\.$',
     'توهان وڪڻندڙ کي $1 ڏيو ٿا. ٻن ٻين ڳالهين تي قدم کڻڻو آهي: چيڪ لسٽ ڏسو.'),
    ('^This checklist follows the Income-tax Act, 2025, for payments from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'هي چيڪ لسٽ انڪم ٽيڪس ايڪٽ، 2025 مطابق $1 کان ٿيندڙ ادائگين لاءِ آهي.'),
    ('^The seller has not given a PAN, so TDS is (\\d+%) \\(section 397\\(2\\)\\)\\. Ask for it before you pay\\.$',
     'وڪڻندڙ PAN ناهي ڏنو، ان ڪري TDS $1 آهي (دفعو 397(2)). ادائگي کان اڳ PAN گهرو.'),
    ('^Deduct (−?₹[\\d,.]+) as TDS from what you pay, the token and advances included\\.$',
     'جيڪو توهان ڏيو ٿا ان مان $1 TDS ڪٽيو، ٽوڪن ۽ پيشگين سميت.'),
    ('^No TDS: the price and the stamp duty value are both under (₹[\\d,.]+ lakh)\\.$',
     'ڪو TDS ناهي: قيمت ۽ اسٽامپ ڊيوٽي قيمت ٻئي $1 کان گهٽ آهن.'),
    ('^Deduct (−?₹[\\d,.]+) as TDS \\(([\\d.]+%) of the whole price\\): the seller is a non-resident, so the capital gains rate applies, not (\\d+%)\\.$',
     '$1 TDS ڪٽيو (سڄي قيمت جو $2): وڪڻندڙ غير رهاڪو آهي، ان ڪري $3 نه، سرمائي جي فائدي جي شرح لڳي ٿي.'),
    ('^Pay the TDS with Form 141 \\(Schedule E\\) on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'اي فائلنگ پورٽل تي Form 141 (Schedule E) سان $1 تائين TDS جمع ڪريو.'),
    ('^Pay the TDS with Form 141 on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. No TAN is needed\\.$',
     'اي فائلنگ پورٽل تي Form 141 سان $1 تائين TDS جمع ڪريو. TAN جي ضرورت ناهي.'),
    ('^Give the seller Form 132 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 تائين وڪڻندڙ کي Form 132 ڏيو.'),
    ('^Get a TAN, deposit the TDS by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and file Form 144 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'TAN وٺو، $1 تائين TDS جمع ڪريو ۽ $2 تائين Form 144 ڀريو.'),
    ('^Give the seller Form 131 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 تائين وڪڻندڙ کي Form 131 ڏيو.'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, more than the limit of (−?₹[\\d,.]+): declare (−?₹[\\d,.]+) as income from other sources in your return for (\\d{4}-\\d{2}) \\(section 92\\(2\\)\\(m\\)\\)\\.$',
     'اسٽامپ ڊيوٽي قيمت قيمت کان $1 وڌيڪ آهي، $2 جي حد کان وڌيڪ: $4 جي ريٽرن ۾ $3 ٻين ذريعن مان آمدني طور ٻڌايو (دفعو 92(2)(m)).'),
    ('^When you sell, your cost is the stamp duty value, (−?₹[\\d,.]+)\\.$',
     'وڪڻڻ وقت توهان جي لاڳت اسٽامپ ڊيوٽي قيمت هوندي، $1.'),
    ('^Return due (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): report the gap as income from other sources\\.$',
     'ريٽرن جي آخري تاريخ $1: فرق کي ٻين ذريعن مان آمدني طور ٻڌايو.'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, within the limit of (−?₹[\\d,.]+): no income to declare\\.$',
     'اسٽامپ ڊيوٽي قيمت قيمت کان $1 وڌيڪ آهي، $2 جي حد اندر: ٻڌائڻ لاءِ ڪا آمدني ناهي.'),
    ('^(−?₹[\\d,.]+) in cash is under (−?₹[\\d,.]+) \\(section 185\\)\\. Pay the rest by account payee cheque, draft or bank transfer\\.$',
     '$1 نقد، $2 کان گهٽ آهي (دفعو 185). باقي اڪائونٽ پيئي چيڪ، ڊرافٽ يا بئنڪ ٽرانسفر سان ڏيو.'),
    ('^(−?₹[\\d,.]+) in cash is not allowed: the seller may not take (−?₹[\\d,.]+) or more in cash for a property, the advance included \\(section 185\\)\\. Pay by account payee cheque, draft or bank transfer\\.$',
     '$1 نقد جي اجازت ناهي: وڪڻندڙ ملڪيت لاءِ $2 يا وڌيڪ نقد نٿو وٺي سگهي، پيشگي به (دفعو 185). اڪائونٽ پيئي چيڪ، ڊرافٽ يا بئنڪ ٽرانسفر سان ڏيو.'),
    ('^Pay by account payee cheque, draft or bank transfer: the seller may not take (−?₹[\\d,.]+) or more in cash for a property \\(section 185\\)\\.$',
     'اڪائونٽ پيئي چيڪ، ڊرافٽ يا بئنڪ ٽرانسفر سان ڏيو: وڪڻندڙ ملڪيت لاءِ $1 يا وڌيڪ نقد نٿو وٺي سگهي (دفعو 185).'),
    ('^(Seller|TDS rate|TDS to deduct|You pay the seller|Deposit the TDS by|Give the seller Form 132 by|File Form 144 by|Give the seller Form 131 by|Stamp duty value above the price|Limit for the gap|Income to declare|Estimated extra tax, with cess|Paid in cash|Cash limit \\(section 185\\)): (.+)$',
     '$1: $2'),
]
