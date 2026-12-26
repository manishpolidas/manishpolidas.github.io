"""sd page sd/corporate-action-cost-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/corporate_action.py (the form) and static/t/corporate-action.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='بونس، رائيٽس ۽ ڊي مرجر لاڳت ڪيلڪيوليٽر',
    title='بونس شيئر، رائيٽس اشو ۽ ڊي مرجر: لاڳت ۽ رکڻ جي تاريخ' + " | " + C.SITE_NAME,
    desc='بونس اشو، رائيٽس اشو يا ڊي مرجر کان پوءِ هر لاٽ جي لاڳت ۽ رکڻ جي تاريخ، 2025 جي ايڪٽ جي دفعي 90(6)، 73 ۽ 2(101) مطابق.',
    blurb='بونس شيئر، رائيٽس شيئر يا ڊي مرجر مان شيئر مليا؟ هر لاٽ جي لاڳت ۽ رکڻ جي تاريخ ڏسو.',
    h1='بونس، رائيٽس ۽ ڊي مرجر لاڳت ڪيلڪيوليٽر',
    lede='بونس اشو، رائيٽس اشو يا ڊي مرجر توهان جا شيئر الڳ الڳ لاٽن ۾ ورهائي ٿو، هر هڪ جي پنهنجي لاڳت ۽ تاريخ. توهان وٽ جيڪي شيئر هئا ۽ ڪمپني جون شرطون لکو. هر لاٽ جي لاڳت، في شيئر لاڳت، ڪهڙي تاريخ کان ڳڻيو ويندو ۽ ڪڏهن ڊگهي مدي وارو ٿيندو، نظر ايندو.',
    small='شيئر جا ٽڪرا ڇڏيا وڃن ٿا. ڏيکاريل تاريخ کان 12 مهينا (لسٽ ٿيل) يا 24 مهينا پورا ٿيڻ جي ٻئي ڏينهن کان لاٽ ڊگهي مدي وارو ٿئي ٿو، تنهنڪري بلڪل سالگرهه واري ڏينهن وڪڻڻ اڃا ٿوري مدي وارو آهي. اصل انگ توهان جي ڪانٽريڪٽ نوٽ ۽ ڪمپني جي نوٽيس مان طئي ٿين ٿا. ' + SHORT,
    secs=[
        ('هر ڪارپوريٽ ايڪشن جا اصول', [
            'بونس شيئرن جي لاڳت صفر آهي ۽ اهي الاٽمينٽ (allotment) جي تاريخ کان ڳڻيا وڃن ٿا (دفعو 90(6)(d)، پراڻو 55(2)(aa)؛ دفعو 2(101)). اصل شيئر پنهنجي لاڳت ۽ تاريخ رکن ٿا. ورتل رائيٽس شيئرن جي لاڳت اها آهي جيڪا توهان ادا ڪئي (دفعو 90(6)(c))، ۽ اهي الاٽمينٽ جي تاريخ کان ڳڻيا وڃن ٿا. وڪرو ڪيل يا ڇڏيل رائيٽس جو حق صفر لاڳت جو آهي ۽ آڇ جي تاريخ کان ڳڻيو وڃي ٿو (دفعو 90(6)(b)).',
            'ڊي مرجر ۾ نئين ڪمپني جي شيئرن جي لاڳت توهان جي اصل لاڳت جو A × B ÷ C آهي، باقي اصل شيئرن وٽ رهي ٿي (دفعو 73، جدول: سلسلو 14 ۽ 15، پراڻو 49(2C) ۽ (2D)). B ڊي مرجر ۾ منتقل اثاثن جي خالص بڪ ويليو آهي ۽ C ڊي مرجر کان ٿورو اڳ ڪمپني جي نيٽ ورٿ: ادا ٿيل شيئر سرمايو ۽ عام رزرو (دفعو 73(2)(c)). نئين ڪمپني هندستاني هجي ته ان جا شيئر اصل شيئر خريد ڪرڻ جي تاريخ کان ڳڻيا وڃن ٿا (دفعو 2(101)).',
        ]),
        ('ٿوري مدي يا ڊگهي مدي', [
            'هندستان جي اسٽاڪ ايڪسچينج تي لسٽ ٿيل شيئر 12 مهينن کان وڌيڪ رکڻ تي ڊگهي مدي وارا؛ غير لسٽ ٿيل يا پرڏيهي شيئر 24 مهينن کان وڌيڪ تي (دفعو 2(101)، پراڻو 2(42A)). بونس ۽ رائيٽس شيئرن جي ڳڻپ الاٽمينٽ جي تاريخ کان الڳ شروع ٿئي ٿي، تنهنڪري اصل شيئر ڊگهي مدي وارا هجن تڏهن به اهي ٿوري مدي وارا ٿي سگهن ٿا.',
            'شيئر ملڻ وڪرو ناهي. اسان جي سمجهه ۾ ٽيڪس صرف وڪڻڻ تي لڳي ٿو، ۽ تڏهن اها ئي لاڳت ۽ تاريخ ڪم اچي ٿي.',
        ]),
    ],
)

W = {}

E = {
    'The corporate action':
        'ڪارپوريٽ ايڪشن',
    'What did the company do?':
        'ڪمپني ڇا ڪيو؟',
    'Bonus issue':
        'بونس اشو',
    'Rights issue':
        'رائيٽس اشو',
    'Demerger':
        'ڊي مرجر',
    'Are the shares listed on a stock exchange in India?':
        'ڇا شيئر هندستان جي ڪنهن اسٽاڪ ايڪسچينج تي لسٽ ٿيل آهن؟',
    'Listed: long-term after 12 months. Otherwise after 24 months (section 2(101))':
        'لسٽ ٿيل: 12 مهينن کان پوءِ ڊگهي مدي. نه ته 24 مهينن کان پوءِ (دفعو 2(101))',
    'Your shares before it':
        'ان کان اڳ توهان جا شيئر',
    'Number of shares you held':
        'توهان وٽ ڪيترا شيئر هئا',
    'Before the bonus, rights or demerger':
        'بونس، رائيٽس يا ڊي مرجر کان اڳ',
    'What you paid for them, in all':
        'انهن لاءِ ڪل ڪيترو ادا ڪيو',
    '₹, with the charges of buying':
        '₹، خريد جي خرچن سميت',
    'Date you bought them':
        'توهان اهي ڪڏهن خريد ڪيا',
    'Shares bought on different days: one purchase at a time':
        'مختلف ڏينهن خريد ڪيل شيئر: هڪ وقت ۾ هڪ خريد',
    'The company’s terms':
        'ڪمپني جون شرطون',
    'New shares in the ratio':
        'تناسب ۾ نوان شيئر',
    'The first number: 1 in a 1:2 ratio':
        'پهريون انگ: 1:2 تناسب ۾ 1',
    'For every this many shares held':
        'هر ايترن شيئرن تي',
    'The second number: 2 in a 1:2 ratio':
        'ٻيو انگ: 1:2 تناسب ۾ 2',
    'Date of allotment':
        'الاٽمينٽ (allotment) جي تاريخ',
    'For rights you sold, the date of the offer':
        'وڪرو ڪيل رائيٽس لاءِ آڇ جي تاريخ',
    'Did you take the rights shares?':
        'ڇا توهان رائيٽس شيئر ورتا؟',
    'Yes, I paid for them':
        'ها، مون انهن جي رقم ادا ڪئي',
    'No, I sold or gave up the right':
        'نه، مون حق وڪرو ڪيو يا ڇڏي ڏنو',
    'Price paid per rights share':
        'هر رائيٽس شيئر تي ادا ڪيل قيمت',
    '₹, as in the offer':
        '₹، جيئن آڇ ۾ هئي',
    'What did the company publish?':
        'ڪمپني ڇا شايع ڪيو؟',
    'Net book value and net worth':
        'خالص بڪ ويليو ۽ نيٽ ورٿ',
    'A cost split percentage':
        'لاڳت جي ورهاست جو سيڪڙو',
    'Net book value of the assets transferred':
        'ڊي مرجر ۾ منتقل اثاثن جي خالص بڪ ويليو (net book value)',
    'As the company published it, in any unit, such as ₹ crore':
        'جيئن ڪمپني شايع ڪئي، ڪنهن به يونٽ ۾، جيئن ₹ ڪروڙ',
    'Net worth of the company before the demerger':
        'ڊي مرجر کان اڳ ڪمپني جي نيٽ ورٿ',
    'Paid-up capital plus general reserves, in the same unit':
        'ادا ٿيل سرمايو ۽ عام رزرو، ساڳئي يونٽ ۾',
    'Share of the cost for the new company, in %':
        'نئين ڪمپني جي حصي جي لاڳت، % ۾',
    'From the company’s note to shareholders':
        'شيئر هولڊرن لاءِ ڪمپني جي نوٽ مان',
    'Enter your shares and the company’s terms to see each lot.':
        'هر لاٽ ڏسڻ لاءِ پنهنجا شيئر ۽ ڪمپني جون شرطون لکو.',
    'Your lots':
        'توهان جا لاٽ',
    'Short-term or long-term on the sale date':
        'وڪري جي تاريخ تي ننڍي يا ڊگهي مدي',
    'Tax on the shares you sell':
        'وڪرو ڪيل شيئرن تي ٽيڪس',
    'Check the dates.':
        'تاريخون جانچيو.',
    'Enter the number of shares you held and the date you bought them.':
        'توهان وٽ ڪيترا شيئر هئا ۽ اهي ڪڏهن خريد ڪيا، لکو.',
    'Enter what you paid for the shares.':
        'شيئرن لاءِ توهان جيڪو ادا ڪيو، لکو.',
    'Enter the ratio: new shares for every so many shares held.':
        'تناسب لکو: هر ايترن شيئرن تي ڪيترا نوان شيئر.',
    'At this ratio your shares get no new share. Check the ratio and the number of shares.':
        'هن تناسب تي توهان کي هڪ به نئون شيئر نٿو ملي. تناسب ۽ شيئرن جو تعداد جانچيو.',
    'Enter the date of the offer.':
        'آڇ جي تاريخ لکو.',
    'Enter the date of allotment.':
        'الاٽمينٽ جي تاريخ لکو.',
    'The date of allotment is before the date you bought the shares. Check both dates.':
        'الاٽمينٽ جي تاريخ شيئر خريد ڪرڻ جي تاريخ کان اڳ آهي. ٻئي تاريخون جانچيو.',
    'Enter the price you paid per rights share.':
        'هر رائيٽس شيئر تي ادا ڪيل قيمت لکو.',
    'Enter the net book value and the net worth the company published.':
        'ڪمپني جي شايع ڪيل خالص بڪ ويليو ۽ نيٽ ورٿ لکو.',
    'The net book value is more than the net worth: that would put more than your whole cost on the new shares. Check the company’s figures.':
        'خالص بڪ ويليو نيٽ ورٿ کان وڌيڪ آهي: ان سان نون شيئرن تي توهان جي پوري لاڳت کان به وڌيڪ هلي ويندي. ڪمپني جا انگ جانچيو.',
    'Lot':
        'لاٽ',
    'Shares':
        'شيئر',
    'Cost per share':
        'في شيئر لاڳت',
    'Held from':
        'ڪهڙي تاريخ کان',
    'Long-term if sold from':
        'هن تاريخ کان وڪڻو ته ڊگهي مدي',
    'Original shares':
        'اصل شيئر',
    'Original shares, after the demerger':
        'اصل شيئر، ڊي مرجر کان پوءِ',
    'Bonus shares':
        'بونس شيئر',
    'Rights shares':
        'رائيٽس شيئر',
    'Rights entitlement sold':
        'وڪرو ڪيل رائيٽس جو حق',
    'New company’s shares':
        'نئين ڪمپني جا شيئر',
    'New shares':
        'نوان شيئر',
    'Cost of the bonus shares':
        'بونس شيئرن جي لاڳت',
    'Nil (section 90(6)(d))':
        'صفر (دفعو 90(6)(d))',
    'Cost of the rights shares':
        'رائيٽس شيئرن جي لاڳت',
    'Cost of the rights entitlement':
        'رائيٽس جي حق جي لاڳت',
    'Nil (section 90(6)(b))':
        'صفر (دفعو 90(6)(b))',
    'New company’s share of the cost':
        'نئين ڪمپني جي حصي جي لاڳت',
    'Left with the original shares':
        'اصل شيئرن وٽ بچيل لاڳت',
    'Whether a rights entitlement counts as listed for the 12-month rule is not settled here. Most are sold within weeks of the offer, which is short-term either way.':
        'رائيٽس جو حق 12 مهينن جي اصول لاءِ لسٽ ٿيل مڃيو وڃي ٿو يا نه، اهو هتي طئي ناهي. گهڻا حق آڇ کان ڪجهه هفتن ۾ وڪامجي وڃن ٿا، جيڪو ٻنهي صورتن ۾ ٿوري مدي وارو آهي.',
    'As we read the Act, the new company’s shares keep your purchase date only if it is an Indian company (section 2(101)). Net worth is the paid-up share capital plus general reserves in the company’s books just before the demerger (section 73(2)(c)). Use the figures the company published.':
        'اسان جي سمجهه ۾ نئين ڪمپني جا شيئر توهان جي خريد جي تاريخ تڏهن ئي رکن ٿا جڏهن اها هندستاني ڪمپني هجي (دفعو 2(101)). نيٽ ورٿ جو مطلب آهي ڊي مرجر کان ٿورو اڳ ڪمپني جي ڪتابن ۾ ادا ٿيل شيئر سرمايو ۽ عام رزرو (دفعو 73(2)(c)). ڪمپني جا شايع ڪيل انگ ئي استعمال ڪريو.',
    'Fractions of a share are left out; companies usually pay cash for them. Check the number of shares in your demat account.':
        'شيئر جا ٽڪرا ڇڏيا ويا آهن؛ ڪمپنيون عام طور انهن بدران نقد ڏين ٿيون. پنهنجي ڊيميٽ کاتي ۾ شيئرن جو تعداد جانچيو.',
    'Listed shares bought, or bonus shares allotted, before 1 February 2018 may take a higher cost: the price on 31 January 2018 (section 90(7)). The share capital gains calculator works that out.':
        '1 فيبروري 2018 کان اڳ خريد ڪيل لسٽ ٿيل شيئر، يا ان کان اڳ الاٽ ٿيل بونس شيئر، وڌيڪ لاڳت وٺي سگهن ٿا: 31 جنوري 2018 جي قيمت (دفعو 90(7)). شيئرن تي سرمائي جي نفعي جو ڪيلڪيوليٽر اهو ڳڻي ٿو.',
    'For shares held from before 1 April 2001 you may take their value on 1 April 2001 as the cost instead (section 90(9)(a)).':
        '1 اپريل 2001 کان اڳ کان رکيل شيئرن لاءِ توهان لاڳت بدران 1 اپريل 2001 جي قيمت وٺي سگهو ٿا (دفعو 90(9)(a)).',
    'Information, not advice. The company’s notice and your contract notes decide the real cost and dates. Getting the shares is not a sale: the cost and date are used when you sell.':
        'معلومات، صلاح نه. اصل لاڳت ۽ تاريخون ڪمپني جي نوٽيس ۽ توهان جي ڪانٽريڪٽ نوٽ مان طئي ٿين ٿيون. شيئر ملڻ وڪرو ناهي: لاڳت ۽ تاريخ وڪڻڻ وقت ڪم اچن ٿيون.',
}

P = [
    ('^(<em>|)([\\d,]+)(</em>|) bonus shares at (<em>|)nil(</em>|) cost$',
     '$1$2$3 بونس شيئر، $4صفر$5 لاڳت تي'),
    ('^(<em>|)([\\d,]+)(</em>|) rights shares at a cost of (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1$2$3 رائيٽس شيئر، لاڳت $4$5$6'),
    ('^Rights entitlement sold: cost (<em>|)nil(</em>|)$',
     'وڪرو ڪيل رائيٽس جو حق: لاڳت $1صفر$2'),
    ('^(<em>|)(−?₹[\\d,.]+)(</em>|) of your cost moves to the new company’s shares$',
     'توهان جي لاڳت مان $1$2$3 نئين ڪمپني جي شيئرن تي وڃي ٿي'),
    ('^Your bonus shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'توهان جا بونس شيئر $1 کان ڳڻيا وڃن ٿا، جيڪا الاٽمينٽ جي تاريخ آهي (دفعو 2(101)). اصل شيئر پنهنجي لاڳت ۽ تاريخ رکن ٿا.'),
    ('^Your rights shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'توهان جا رائيٽس شيئر $1 کان ڳڻيا وڃن ٿا، جيڪا الاٽمينٽ جي تاريخ آهي (دفعو 2(101)). اصل شيئر پنهنجي لاڳت ۽ تاريخ رکن ٿا.'),
    ('^The whole price you got for the right, less the costs of selling, is the gain\\. It is held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of the offer \\(section 2\\(101\\)\\)\\.$',
     'حق بدران مليل پوري قيمت، وڪري جو خرچ گهٽائي، نفعو آهي. اهو $1 کان ڳڻيو وڃي ٿو، جيڪا آڇ جي تاريخ آهي (دفعو 2(101)).'),
    ('^Both lots count as held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date you bought the original shares \\(section 2\\(101\\)\\)\\. Their costs add up to the (−?₹[\\d,.]+) you paid\\.$',
     'ٻئي لاٽ $1 کان ڳڻيا وڃن ٿا، جڏهن توهان اصل شيئر خريد ڪيا (دفعو 2(101)). ٻنهي جي لاڳت ملي توهان جا ادا ڪيل $2 ٿئي ٿي.'),
    ('^([\\d,]+) × (\\d+) ÷ (\\d+), whole shares only$',
     '$1 × $2 ÷ $3، صرف پورا شيئر'),
    ('^([\\d,]+) × (−?₹[\\d,.]+) \\(section 90\\(6\\)\\(c\\)\\)$',
     '$1 × $2 (دفعو 90(6)(c))'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+)% \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2% (دفعو 73، جدول: سلسلو 14)'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+) ÷ ([\\d,.]+) \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2 ÷ $3 (دفعو 73، جدول: سلسلو 14)'),
    ('^(−?₹[\\d,.]+) − (−?₹[\\d,.]+) \\(Sl\\. No\\. 15\\)$',
     '$1 − $2 (سلسلو 15)'),
    ('^Enter the percentage the company gives, more than (\\d+) and up to (\\d+)\\.$',
     'ڪمپني جو ڏنل سيڪڙو لکو، $1 کان وڌيڪ ۽ $2 تائين.'),
    ('^([\\d,]+) shares, cost (Nil|−?₹[\\d,.]+), held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 شيئر، لاڳت $2، $3 کان'),
    ('^(Original shares|Original shares, after the demerger|Bonus shares|Rights shares|Rights entitlement sold|New company’s shares): (.+)$',
     '$1: $2'),
]
