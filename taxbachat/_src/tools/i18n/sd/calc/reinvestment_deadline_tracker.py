"""Sindhi page sd/reinvestment-deadline-tracker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/reinvest_deadline.py (the form and the page), static/t/reinvest-deadline.js (the results).
Generated for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import D, EM, EM2

PAGE = dict(
    name='ٻيهر سيڙپ جون آخري تاريخون',
    title='ٻيهر سيڙپ جون آخري تاريخون: دفعه 82، 85، 86، سنڌي ۾' + " | " + C.SITE_NAME,
    desc='گهر، زمين يا شيئر وڪڻڻ کان پوءِ نئون گهر خريد ڪرڻ يا ٺهرائڻ، دفعه 85 جا بانڊ وٺڻ ۽ ڪيپيٽل گينز اڪائونٽ ۾ جمع ڪرڻ جون آخري تاريخون، ڪئلينڊر فائل سان.',
    blurb='وڪري کان پوءِ گهر خريد ڪرڻ يا ٺهرائڻ، بانڊ ۽ ڪيپيٽل گينز اڪائونٽ جون آخري تاريخون.',
    h1='ڊگهي مدي جي نفعي جي ٻيهر سيڙپ جون آخري تاريخون',
    lede='وڪري جي تاريخ ۽ هيستائين ڇا ڪيو، اهو وجهو. توهان کي هر آخري تاريخ، ڪهڙيون پوريون ٿيون، نئون گهر يا بانڊ ڪڏهن تائين رکڻا آهن، جمع استعمال نه ٿي ته ڪيترو ٽيڪس، ۽ هڪ ڪئلينڊر فائل نظر ايندي.',
    small='ڊگهي مدي جي نفعي واري فرد يا HUF لاءِ. تاريخون توهان جي وڌل وڪري جي تاريخ کان ڳڻيون وڃن ٿيون. هي صرف تاريخون ڏسي ٿو: ڇوٽ جي رقم ڪيپيٽل گينز ڇوٽ ڪئلڪيوليٽر (انگريزي صفحو) تي نڪري ٿي. ' + SHORT,
    empty='پنهنجون آخري تاريخون ڏسڻ لاءِ وڪري جي تاريخ وجهو.',
    secs=[
        ('آخري تاريخون', [
            '<b>گهر خريد ڪريو:</b> وڪري کان هڪ سال اڳ کان ٻه سال پوءِ تائين. <b>گهر ٺهرايو:</b> وڪري کان پوءِ ٽن سالن اندر (دفعه 82، پراڻو 54؛ دفعه 86، پراڻو 54F).',
            '<b>دفعه 85 (پراڻو 54EC) جا بانڊ:</b> زمين يا عمارت جي وڪري جي ڇهن مهينن اندر. ڪيپيٽل گينز اڪائونٽ ۾ جمع سان هي مدت نٿي وڌي.',
            '<b>ڪيپيٽل گينز اڪائونٽ اسڪيم:</b> ريٽرن جمع ڪرائڻ تائين جيڪا رقم گهر تي خرچ نه ٿي، اها ريٽرن کان اڳ ۽ ان جي آخري تاريخ تائين هن ۾ جمع ڪريو، ۽ جمع جو ثبوت ريٽرن سان ڏيو (دفعه 82(2)، 86(2)).',
            '<b>رکو:</b> نئون گهر ٽي سال، بانڊ پنج سال. بانڊ تي قرض وٺڻ به وڪرو سمجهيو وڃي ٿو (دفعه 85(4)).',
        ]),
        ('ڀروسو ڪرڻ کان اڳ', [
            'وڪري کان هڪ سال پوءِ جو مطلب ايندڙ سال جي اها ئي تاريخ؛ جتي اها تاريخ نه هجي اتي مهيني جو آخري ڏينهن ڏيکاريو وڃي ٿو. آخري تاريخ کان گهڻو اڳ ڪم ڪري وٺو.',
            'استعمال نه ٿيل جمع تي ان ٽيڪس سال ۾ ٽيڪس لڳي ٿو جنهن ۾ وڪري جا ٽي سال پورا ٿين: گهر وڪيو هجي ته بچيل رقم تي، ٻين ملڪيتن ۾ نفعي جي ان حصي تي جيترو اها رقم ظاهر ڪري (دفعه 82(4)، 86(4)). اندازو هن سال جي نئين نظام جي شرحن تي آهي.',
            'دفعه 86: وڪري جي ڏينهن نئين گهر کان سواءِ هڪ کان وڌيڪ گهر نه هجڻ گهرجي؛ ٻن سالن اندر ٻيو گهر خريد ڪرڻ يا ٽن سالن اندر ٺهرائڻ تي نفعي تي وري ٽيڪس لڳي ٿو.',
            'توهان جون تاريخون هن ئي برائوزر ۾ رهن ٿيون؛ ڪئلينڊر فائل هن ئي ڊوائيس تي ٺهي ٿي.',
        ]),
    ])

W = {}

E = {
    'The sale':
        'وڪرو',
    'What you sold':
        'توهان ڇا وڪيو',
    'A residential house':
        'رهائشي گهر',
    'Land or a building, not a house':
        'زمين يا عمارت، جيڪا گهر ناهي',
    'Shares, gold or another long-term asset':
        'شيئر، سون يا ٻي ڊگهي مدي واري ملڪيت',
    'Date of the sale':
        'وڪري جي تاريخ',
    'The day the sale was registered':
        'جنهن ڏينهن وڪري جي رجسٽري ٿي',
    'Long-term capital gain':
        'ڊگهي مدي جو سرمائي جو نفعو',
    'Optional. For the tax on an unused deposit':
        'اختياري. استعمال نه ٿيل جمع تي ٽيڪس لاءِ',
    'Net sale price':
        'خالص وڪري قيمت',
    'The price less selling costs. Not needed for a house':
        'قيمت مان وڪري جا خرچ گهٽائي. گهر لاءِ ضروري ناهي',
    'What you have done':
        'توهان هيستائين ڇا ڪيو',
    'New house bought on':
        'نئون گهر خريد ڪيو',
    'Leave dates blank if not done yet':
        'جيڪو اڃا نه ڪيو آهي، ان جي تاريخ خالي ڇڏيو',
    'New house built by':
        'نئون گهر ٺهي تيار',
    'The day construction finished':
        'جنهن ڏينهن تعمير پوري ٿي',
    'Section 85 bonds bought on':
        'دفعه 85 جا بانڊ خريد ڪيا',
    'Land or building sales only':
        'صرف زمين يا عمارت جي وڪري تي',
    'Capital Gains Account Scheme':
        'ڪيپيٽل گينز اڪائونٽ اسڪيم',
    'Your return’s due date':
        'توهان جي ريٽرن جي آخري تاريخ',
    'Return filed on':
        'ريٽرن جمع ڪرايو',
    'Amount deposited':
        'جمع ڪيل رقم',
    'Deposited on':
        'جمع ڪرڻ جي تاريخ',
    'Spent from it so far':
        'ان مان هيستائين خرچ',
    'If you sold the new house or the bonds':
        'جيڪڏهن توهان نئون گهر يا بانڊ وڪيا',
    'New house sold on':
        'نئون گهر وڪيو',
    'Bonds sold, redeemed or pledged on':
        'بانڊ وڪيا، ڀڃايا يا گروي رکيا',
    'Other income in the year the deposit runs out':
        'جنهن سال جمع جي مدت پوري ٿئي، ان سال جي ٻي آمدني',
    'For the tax estimate':
        'ٽيڪس جي اندازي لاءِ',
    'Work out how much is exempt':
        'ڏسو ڪيتري رقم تي ڇوٽ ملي ٿي',
    'What you keep from the sale':
        'وڪري مان توهان جي هٿ ۾ ڪيترو اچي ٿو',
    'Your last dates':
        'توهان جون آخري تاريخون',
    'Buy a new house (from a year before the sale)':
        'نئون گهر خريد ڪريو (وڪري کان هڪ سال اڳ کان)',
    'Build a new house':
        'نئون گهر ٺهرايو',
    'Buy section 85 bonds (old 54EC)':
        'دفعه 85 جا بانڊ خريد ڪريو (پراڻو 54EC)',
    'Deposit in the Capital Gains Account Scheme':
        'ڪيپيٽل گينز اڪائونٽ اسڪيم ۾ جمع ڪريو',
    'Use the deposit to buy a house':
        'جمع رقم سان گهر خريد ڪريو',
    'Use the deposit to build a house':
        'جمع رقم سان گهر ٺهرايو',
    'Keep the new house until':
        'نئون گهر هن تاريخ تائين رکو',
    'Keep the bonds until':
        'بانڊ هن تاريخ تائين رکو',
    'Don’t buy another house before':
        'هن تاريخ کان اڳ ٻيو گهر نه خريد ڪريو',
    'Don’t build another house before':
        'هن تاريخ کان اڳ ٻيو گهر نه ٺهرايو',
    'Done in time':
        'وقت تي ٿيو',
    'Too early: doesn’t count':
        'تمام اڳ: ڳڻيو نه ويندو',
    'Too late: doesn’t count':
        'تمام دير سان: ڳڻيو نه ويندو',
    'Missed':
        'وقت گذري ويو',
    'Last day today':
        'اڄ آخري ڏينهن آهي',
    'Not used':
        'استعمال نه ٿيو',
    'Used in full':
        'پورو استعمال ٿيو',
    'Lock-in over':
        'لاڪ اِن پورو',
    'Sold too soon: the exempt gain is taxed':
        'تمام جلدي وڪيو: ڇوٽ واري نفعي تي ٽيڪس لڳندو',
    'Period over':
        'مدت پوري',
    'Enter the date of the sale to start.':
        'شروع ڪرڻ لاءِ وڪري جي تاريخ وجهو.',
    'No reinvestment dates still open':
        'ٻيهر سيڙپ جي ڪا به تاريخ هاڻي کليل ناهي',
    'The table shows what was done in time and what was missed.':
        'جدول ۾ ڏسو ته ڇا وقت تي ٿيو ۽ ڇا رهجي ويو.',
    'What to do':
        'ڇا ڪرڻو آهي',
    'Last date':
        'آخري تاريخ',
    'Your date':
        'توهان جي تاريخ',
    'Status':
        'حالت',
    'You sold the new house within three years. The exempt gain comes off its cost (to nil if the gain was more), so it is taxed in the gain on this sale (section 82(1)).':
        'توهان نئون گهر ٽن سالن اندر وڪيو. ڇوٽ وارو نفعو ان جي لاڳت مان گهٽجي ٿو (نفعو وڌيڪ هو ته لاڳت ٻڙي)، ان ڪري هن وڪري جي نفعي ۾ ان تي ٽيڪس لڳي ٿو (دفعه 82(1)).',
    'You sold the new house within three years. The gain left untaxed on the old sale is taxed as long-term capital gain in the year of this sale (section 86(7)).':
        'توهان نئون گهر ٽن سالن اندر وڪيو. پراڻي وڪري جو جيڪو نفعو ٽيڪس کان بچيل هو، ان تي هن وڪري جي سال ڊگهي مدي جي سرمائي جي نفعي طور ٽيڪس لڳي ٿو (دفعه 86(7)).',
    'You sold, redeemed or borrowed against the bonds within five years. The gain left untaxed is taxed as long-term capital gain in that year (section 85(3) and (4)).':
        'توهان پنجن سالن اندر بانڊ وڪيا، ڀڃايا يا انهن تي قرض ورتو. جيڪو نفعو ٽيڪس کان بچيل هو، ان تي ان ئي سال ڊگهي مدي جي سرمائي جي نفعي طور ٽيڪس لڳي ٿو (دفعه 85(3) ۽ (4)).',
    'The deposit was made after its last date, so it doesn’t count towards the cost of the new house (section 82(2) or 86(2)).':
        'جمع آخري تاريخ کان پوءِ ٿي، ان ڪري اها نئين گهر جي لاڳت ۾ ڳڻي نٿي وڃي (دفعه 82(2) يا 86(2)).',
    'Enter the date of the deposit to check it was made in time.':
        'جمع وقت تي ٿي يا نه، اهو ڏسڻ لاءِ جمع جي تاريخ وجهو.',
    'Enter the gain and the net sale price to see the tax on an unused deposit.':
        'استعمال نه ٿيل جمع تي ٽيڪس ڏسڻ لاءِ نفعو ۽ خالص وڪري قيمت وجهو.',
    'Deposit not yet used':
        'جمع جيڪا اڃا استعمال نه ٿي',
    'Taxed as long-term capital gain if left unused':
        'استعمال نه ٿي ته ڊگهي مدي جي سرمائي جي نفعي طور ٽيڪس لائق',
    'Extra tax at this year’s rates (new regime)':
        'هن سال جي شرحن تي اضافي ٽيڪس (نئون نظام)',
    'Dates are counted from the sale date you entered. Act well before a last date.':
        'تاريخون توهان جي وڌل وڪري جي تاريخ کان ڳڻيون ويون آهن. آخري تاريخ کان گهڻو اڳ ڪم ڪري وٺو.',
    'Section 82 (old 54): buy a house one year before to two years after the sale, or build one within three years.':
        'دفعه 82 (پراڻو 54): وڪري کان هڪ سال اڳ کان ٻه سال پوءِ تائين گهر خريد ڪريو، يا ٽن سالن اندر ٺهرايو.',
    'Section 86 (old 54F): the same dates as for a house sold. On the day of the sale you must not own more than one other house.':
        'دفعه 86 (پراڻو 54F): گهر جي وڪري واريون ئي تاريخون. وڪري جي ڏينهن نئين گهر کان سواءِ توهان وٽ هڪ کان وڌيڪ گهر نه هجڻ گهرجي.',
    'Section 85 (old 54EC) bonds: within six months of the sale. A Capital Gains Account deposit doesn’t extend this.':
        'دفعه 85 (پراڻو 54EC) جا بانڊ: وڪري جي ڇهن مهينن اندر. ڪيپيٽل گينز اڪائونٽ ۾ جمع سان هي مدت نٿي وڌي.',
    'This page tracks dates only. How much is exempt is worked out on the capital gains exemption calculator.':
        'هي صفحو صرف تاريخون ڏسي ٿو. ڪيتري رقم تي ڇوٽ ملي ٿي، اهو ڪيپيٽل گينز ڇوٽ ڪئلڪيوليٽر تي نڪري ٿو.',
    'Download calendar file (.ics)':
        'ڪئلينڊر فائل ڊائون لوڊ ڪريو (.ics)',
    'No dates are left to put in a calendar.':
        'ڪئلينڊر ۾ وجهڻ لاءِ ڪا به تاريخ باقي ناهي.',
}

# the row labels a result line starts with (the next last date, the days left)
_L = "(" + "|".join(['Buy a new house \\(from a year before the sale\\)', 'Build a new house', 'Buy section 85 bonds \\(old 54EC\\)', 'Deposit in the Capital Gains Account Scheme', 'Use the deposit to buy a house', 'Use the deposit to build a house']) + ")"

P = [
    (r"^Open: (\d+) days? left$",
     'کليل: $1 ڏينهن باقي'),
    (r"^Locked: (\d+) days? to go$",
     'رکيو رکو: $1 ڏينهن باقي'),
    (r"^Avoid: (\d+) days? to go$",
     'بچو: $1 ڏينهن باقي'),
    (r"^Next last date: " + EM + D + EM2 + r"$",
     'ايندڙ آخري تاريخ: $1$2$3'),
    (r"^" + _L + r": (\d+) days? left\.$",
     '$1: $2 ڏينهن باقي.'),
    (r"^" + _L + r": today is the last day\.$",
     '$1: اڄ آخري ڏينهن آهي.'),
    (r"^Any part of the deposit still unused on " + D + r" is taxed as long-term capital gain in tax year (\d{4}-\d{2})\.$",
     'جمع جو جيڪو حصو $1 تائين استعمال نه ٿيندو، ان تي ٽيڪس سال $2 ۾ ڊگهي مدي جي سرمائي جي نفعي طور ٽيڪس لڳندو.'),
    (r"^(\d{1,2}) (July): most people$",
     '$1 $2: گهڻا ماڻهو'),
    (r"^(\d{1,2}) (August): business income, no audit$",
     '$1 $2: ڪاروبار جي آمدني، آڊٽ ناهي'),
    (r"^(\d{1,2}) (October): accounts audited$",
     '$1 $2: کاتن جو آڊٽ ٿئي ٿو'),
    (r"^(\d{1,2}) (November): transfer pricing report$",
     '$1 $2: ٽرانسفر پرائسنگ رپورٽ'),
]
