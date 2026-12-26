"""Sindhi page sd/bonus-dividend-stripping-checker/: PAGE, and the words (E, W) and patterns (P) only this
calculator writes. Sources of the English: tools/bonus_dividend_stripping.py (the form and the page; the months of
section 175(8) and (9) in RULES, read here too), static/t/bonus-strip.js (the results). Generated for round 64 from
one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2
from tools.bonus_dividend_stripping import RULES

# The months, from the English page's data: bought 3 months before; sold 3 (securities) or 9 (units) after; bonus 9.
_F = dict(P=RULES["pre"], S=RULES["sec"], U=RULES["unit"], B=RULES["bonus"])

PAGE = dict(
    name='بونس ۽ ڊيويڊنڊ اسٽرپنگ جاچ',
    title='بونس ۽ ڊيويڊنڊ اسٽرپنگ: ڇا توهان جو نقصان نظرانداز ٿيندو؟ (سيڪشن 175)، سنڌي ۾' + " | " + C.SITE_NAME,
    desc='رڪارڊ تاريخ کان عين اڳ شيئر يا يونٽ خريد ڪري نقصان ۾ وڪڻيا؟ ڏسو ڇا سيڪشن 175 نقصان نظرانداز ڪري ٿو ۽ بونس يونٽ کي ڪيتري لاڳت ملي ٿي.',
    blurb='رڪارڊ تاريخ کان اڳ خريديو، نقصان ۾ وڪڻيو؟ ڏسو نقصان ڳڻبو يا نه، ۽ بونس يونٽ جي لاڳت.',
    h1='بونس ۽ ڊيويڊنڊ اسٽرپنگ جاچ',
    lede='سال پورو ٿيڻ کان اڳ نقصان بڪ ڪري رهيا آهيو؟ رڪارڊ تاريخ کان عين اڳ خريد ڪيل ۽ ان کان جلد پوءِ وڪڻيل شيئر يا يونٽ جو نقصان نظرانداز ٿي سگهي ٿو. تاريخون ۽ رقمون وجهو ۽ ڏسو ته سيڪشن 175 لاڳو ٿئي ٿو يا نه، نقصان جو ڪيترو حصو نظرانداز ٿئي ٿو، ڪيترو ڳڻجي ٿو، ۽ بونس شيئر يا يونٽ کي ڪيتري لاڳت ملي ٿي.',
    small='انڪم ٽيڪس ايڪٽ، 2025 جي سيڪشن 175(8) کان (10) مطابق، ٽيڪس سال 2026-27 يا ان کان پوءِ جي وڪري لاءِ. ڊيويڊنڊ يا آمدني توهان لاءِ ٽيڪس کان آزاد هئي يا نه، اهو توهان جو جواب آهي؛ هي صفحو ان جي جاچ نٿو ڪري.' + " " + SHORT,
    secs=[
        ('حساب ڪيئن ٿئي ٿو', [
            'خريد جو عرصو: رڪارڊ تاريخ کان {P} مهينا اڳ کان رڪارڊ تاريخ تائين. وڪري جو عرصو: رڪارڊ تاريخ کان، ڊيويڊنڊ يا آمدني ۾ شيئر ۽ ٻين سيڪيورٽيز لاءِ {S} مهينا، يونٽ لاءِ {U} مهينا، ۽ بونس ۾ {B} مهينا تائين. ڪنهن به عرصي کان ٻاهر قاعدو لاڳو نٿو ٿئي ۽ توهان جو نقصان ڳڻجي ٿو.'.format(**_F),
            'ڊيويڊنڊ يا آمدني: انڪم ٽيڪس ايڪٽ، 2025 جو سيڪشن 175(8) نقصان کي تڏهن ئي نظرانداز ڪري ٿو جڏهن اهو ڊيويڊنڊ يا آمدني توهان لاءِ ٽيڪس کان آزاد هئي، ۽ رڳو ان رقم تائين. باقي نقصان ڳڻجي ٿو.',
            'بونس: جيڪڏهن وڪري واري ڏينهن توهان وٽ ڪجهه بونس شيئر يا يونٽ بچيل آهن ته سيڪشن 175(9) سڄو نقصان نظرانداز ڪري ٿو. سيڪشن 175(10) ان نقصان کي انهن بونس شيئرن يا يونٽن جي لاڳت بڻائي ٿو، تنهنڪري انهن کي وڪڻڻ وقت اهو واپس ملي ٿو.',
        ]),
        ('هي ڏسي وٺو', [
            'رڪارڊ تاريخ تي يا ڪنهن عرصي جي آخري ڏينهن جي خريد يا وڪرو هتي عرصي اندر ڳڻيو ويو آهي؛ ايڪٽ اهو نٿو ٻڌائي ته ڏينهن ڪيئن ڳڻجن، تنهنڪري هڪ ڏينهن جو فرق شڪ ختم ڪري ٿو. لاڳت سڀني بونس شيئرن يا يونٽن تي برابر ورهائي وئي آهي.',
            'ڊيويڊنڊ ۽ ميوچوئل فنڊ جي آمدني تي عام طور توهان جي هٿ ۾ ٽيڪس لڳي ٿو؛ تڏهن سيڪشن 175(8) لاڳو نٿو ٿئي. 1 اپريل 2026 کان اڳ جي وڪري لاءِ انڪم ٽيڪس ايڪٽ، 1961 جي سيڪشن 94(7) ۽ (8) ۾ اهڙا ئي قاعدا هئا.',
        ]),
    ])

W = {}

E = {
    'What you bought and sold':
        'توهان ڇا خريديو ۽ وڪڻيو',
    'What came on the record date?':
        'رڪارڊ تاريخ تي ڇا مليو؟',
    'A dividend or income':
        'ڊيويڊنڊ يا آمدني',
    'Bonus shares or units':
        'بونس شيئر يا يونٽ',
    'What did you buy?':
        'توهان ڇا خريديو؟',
    'Shares or other securities':
        'شيئر يا ٻيون سيڪيورٽيز',
    'Units':
        'يونٽ',
    'Units: of a mutual fund, a REIT or InvIT, or an AIF':
        'يونٽ: ميوچوئل فنڊ، REIT يا InvIT، يا AIF جا',
    'Date you bought':
        'خريد جي تاريخ',
    'Record date':
        'رڪارڊ تاريخ',
    'The date the company or fund fixed for the dividend, income or bonus':
        'اها تاريخ جيڪا ڪمپني يا فنڊ ڊيويڊنڊ، آمدني يا بونس لاءِ مقرر ڪئي',
    'Date you sold':
        'وڪري جي تاريخ',
    'Leave it blank to see what happens if you sell today.':
        'خالي ڇڏيو ته ڏسبو ته اڄ وڪڻيو ته ڇا ٿيندو.',
    'The amounts':
        'رقمون',
    'Loss on the sale':
        'وڪري تي نقصان',
    'What you paid for the shares or units you sold, minus what you got for them':
        'وڪڻيل شيئرن يا يونٽن لاءِ توهان جيڪو ڏنو، ان مان وڪري ۾ مليل رقم گهٽائي',
    'Dividend or income received on them':
        'انهن تي مليل ڊيويڊنڊ يا آمدني',
    'Dividend: what was paid on the shares or units you sold':
        'ڊيويڊنڊ: وڪڻيل شيئرن يا يونٽن تي جيڪو ڏنو ويو',
    'Was that dividend or income exempt from tax for you?':
        'ڇا اهو ڊيويڊنڊ يا آمدني توهان لاءِ ٽيڪس کان آزاد هئي؟',
    'No, it is taxed':
        'نه، ان تي ٽيڪس لڳي ٿو',
    'Yes, it is exempt':
        'ها، ٽيڪس کان آزاد آهي',
    'Dividends and mutual fund income are usually added to your income and taxed':
        'ڊيويڊنڊ ۽ ميوچوئل فنڊ جي آمدني عام طور توهان جي آمدني ۾ جڙي ٿي ۽ ان تي ٽيڪس لڳي ٿو',
    'Bonus shares or units you still hold on the sale day':
        'وڪري واري ڏينهن توهان وٽ بچيل بونس شيئر يا يونٽ',
    'Bonus: how many of the free ones you kept':
        'بونس: مفت مليلن مان ڪيترا توهان رکيا',
    'Enter the date you bought, the record date and the date you sold.':
        'خريد جي تاريخ، رڪارڊ تاريخ ۽ وڪري جي تاريخ وجهو.',
    'Is the loss ignored?':
        'ڇا نقصان نظرانداز ٿئي ٿو؟',
    'Plan your tax-loss harvesting':
        'ٽيڪس لاس هارويسٽنگ جو رٿابندي ڪريو',
    'Tax on your dividends':
        'توهان جي ڊيويڊنڊ تي ٽيڪس',
    'The rules did not load. Reload the page.':
        'قاعدا لوڊ نه ٿيا. صفحو ٻيهر کوليو.',
    'The sale date is before the date you bought.':
        'وڪري جي تاريخ خريد جي تاريخ کان اڳ جي آهي.',
    'The amount can’t be below zero.':
        'رقم صفر کان گهٽ نٿي ٿي سگهي.',
    'Enter your loss on the sale.':
        'وڪري تي پنهنجو نقصان وجهو.',
    'No sale date entered, so today’s date is used.':
        'وڪري جي تاريخ نه وڌي، تنهنڪري اڄ جي تاريخ ورتي وئي آهي.',
    'You bought after the record date, so this record date does not touch the sale.':
        'توهان رڪارڊ تاريخ کان پوءِ خريديو، تنهنڪري هيءَ رڪارڊ تاريخ هن وڪري تي اثر نٿي ڪري.',
    'You sold before the record date.':
        'توهان رڪارڊ تاريخ کان اڳ وڪڻيو.',
    'The dividend or income is taxed in your hands, so section 175(8) does not apply.':
        'ڊيويڊنڊ يا آمدني تي توهان جي هٿ ۾ ٽيڪس لڳي ٿو، تنهنڪري سيڪشن 175(8) لاڳو نٿو ٿئي.',
    'No dividend or income was received on these, so nothing is ignored.':
        'انهن تي ڪو ڊيويڊنڊ يا آمدني نه ملي، تنهنڪري ڪجهه به نظرانداز نٿو ٿئي.',
    'You no longer hold any of the bonus shares or units, so section 175(9) does not apply.':
        'توهان وٽ هاڻي ڪو بونس شيئر يا يونٽ ناهي بچيو، تنهنڪري سيڪشن 175(9) لاڳو نٿو ٿئي.',
    'Exempt dividend or income':
        'ٽيڪس کان آزاد ڊيويڊنڊ يا آمدني',
    'Dividend or income (taxed)':
        'ڊيويڊنڊ يا آمدني (ٽيڪس لائق)',
    'Loss ignored':
        'نظرانداز ٿيل نقصان',
    'Loss you can still set off':
        'نقصان جيڪو توهان اڃا سيٽ آف (set off) ڪري سگهو ٿا',
    'Cost of the bonus shares or units you hold':
        'توهان وٽ موجود بونس شيئرن يا يونٽن جي لاڳت',
    'Cost per bonus share or unit':
        'هر بونس شيئر يا يونٽ جي لاڳت',
    'Buying window':
        'خريد جو عرصو',
    'Selling window':
        'وڪري جو عرصو',
    'Safe to sell from':
        'هن تاريخ کان وڪڻڻ محفوظ',
    'Section 175(9) applies: the whole loss is ignored and becomes the cost of your bonus shares or units.':
        'سيڪشن 175(9) لاڳو ٿئي ٿو: سڄو نقصان نظرانداز ٿئي ٿو ۽ توهان جي بونس شيئرن يا يونٽن جي لاڳت بڻجي ٿو.',
    'Section 175(8) applies: the loss is ignored up to the exempt dividend or income.':
        'سيڪشن 175(8) لاڳو ٿئي ٿو: ٽيڪس کان آزاد ڊيويڊنڊ يا آمدني جي رقم تائين نقصان نظرانداز ٿئي ٿو.',
    'Only the part of the loss up to the exempt dividend or income is ignored; the rest counts as a capital loss.':
        'نقصان جو رڳو اهو حصو نظرانداز ٿئي ٿو جيڪو ٽيڪس کان آزاد ڊيويڊنڊ يا آمدني تائين آهي؛ باقي سرمائي جي نقصان طور ڳڻجي ٿو.',
    'When you sell the bonus shares or units, this cost is set against the sale price, so the ignored loss comes back then.':
        'جڏهن توهان بونس شيئر يا يونٽ وڪڻندا، اها لاڳت وڪري جي قيمت مان گهٽبي، تنهنڪري نظرانداز ٿيل نقصان تڏهن واپس ملي ٿو.',
    'The Act does not say how the cost is split over the bonus shares or units; it is spread evenly here.':
        'ايڪٽ اهو نٿو ٻڌائي ته لاڳت بونس شيئرن يا يونٽن تي ڪيئن ورهائجي؛ هتي برابر ورهائي وئي آهي.',
    'A purchase or sale on the record date, or on the last day of a window, is counted as inside the window here; the Act does not say how the days are counted.':
        'رڪارڊ تاريخ تي، يا ڪنهن عرصي جي آخري ڏينهن جي خريد يا وڪرو هتي عرصي اندر ڳڻيو ويو آهي؛ ايڪٽ اهو نٿو ٻڌائي ته ڏينهن ڪيئن ڳڻجن.',
}

P = [
    (r"^Bought on " + D + r", before the buying window that starts on " + D + r"\.$",
     '$1 تي خريديو، خريد جي عرصي کان اڳ، جيڪو $2 تي شروع ٿئي ٿو.'),
    (r"^Sold on " + D + r", after the selling window that ends on " + D + r"\.$",
     '$1 تي وڪڻيو، وڪري جي عرصي کان پوءِ، جيڪو $2 تي ختم ٿئي ٿو.'),
    (r"^Your loss counts: " + EM + A + EM2 + r"$",
     'توهان جو نقصان ڳڻجي ٿو: $1$2$3'),
    (r"^Loss ignored: " + EM + A + EM2 + r"$",
     'نظرانداز ٿيل نقصان: $1$2$3'),
    (r"^Booking this loss in tax year (\d{4}-\d{2}) does not work: it is ignored\. A sale from " + D + r" is outside the rule, in tax year (\d{4}-\d{2})\.$",
     'ٽيڪس سال $1 ۾ هي نقصان بڪ ڪرڻ سان ڪم نٿو ٿئي: اهو نظرانداز ٿئي ٿو. $2 کان وڪرو قاعدي کان ٻاهر آهي، ٽيڪس سال $3 ۾.'),
    (r"^A sale from " + D + r" is outside the rule and still falls in tax year (\d{4}-\d{2})\.$",
     '$1 کان وڪرو قاعدي کان ٻاهر آهي ۽ پوءِ به ٽيڪس سال $2 ۾ ئي اچي ٿو.'),
    (r"^For a sale before " + D + r", section 94\(7\) and \(8\) of the Income-tax Act, (\d{4}) had similar rules\.$",
     '$1 کان اڳ جي وڪري لاءِ انڪم ٽيڪس ايڪٽ، $2 جي سيڪشن 94(7) ۽ (8) ۾ اهڙا ئي قاعدا هئا.'),
    (r"^" + D + r" to " + D + r"$",
     '$1 کان $2 تائين'),
    (r"^Buying window: " + D + r" to " + D + r"$",
     'خريد جو عرصو: $1 کان $2 تائين'),
    (r"^Selling window: " + D + r" to " + D + r"$",
     'وڪري جو عرصو: $1 کان $2 تائين'),
    (r"^Safe to sell from: " + D + r"$",
     'هن تاريخ کان وڪڻڻ محفوظ: $1'),
]
