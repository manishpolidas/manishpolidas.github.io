"""Sindhi page sd/bond-debenture-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/bond_debenture.py (the form and the page; the holding period, the section 76 date,
the carry-forward years and the TDS row in RULES, read here too), static/t/bond-tax.js (the results). Generated
for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, RATE
from tools.bond_debenture import LTR, NPR, RULES, THR, TDSR

# The figures, from the English page's data: 12 months, the 12.5% rate, the TDS rate, limit and no-PAN rate,
# the 23 July 2024 date of section 76 (day and year; the month is a word) and the carry-forward years.
_F = dict(M=RULES["listed"], R=LTR, T=TDSR, X=THR, N=NPR, CD=int(RULES["cut"][8:]), CY=RULES["cut"][:4],
          Y=RULES["carry"], TY=C.TAX_YEAR)

PAGE = dict(
    name='بانڊ ۽ ڊبينچر ٽيڪس ڪيلڪيوليٽر',
    title='بانڊ ۽ ڊبينچر ٽيڪس ڪيلڪيوليٽر: لسٽ ٿيل، غير لسٽ ٿيل، مارڪيٽ لنڪڊ، سنڌي ۾' + " | " + C.SITE_NAME,
    desc='بانڊ، ڊبينچر، مارڪيٽ لنڪڊ ڊبينچر يا زيرو ڪوپن بانڊ وڪڻيو يا ريڊيم ڪيو؟ ڏسو نفعو ٿوري مدي جو آهي يا ڊگهي مدي جو، ان تي ۽ وياج تي ڪيترو ٽيڪس لڳي ٿو.',
    blurb='لسٽ ٿيل، غير لسٽ ٿيل، مارڪيٽ لنڪڊ يا زيرو ڪوپن: ٿوري يا ڊگهي مدي جو، نفعي ۽ وياج تي ٽيڪس، ۽ TDS.',
    h1='بانڊ ۽ ڊبينچر ٽيڪس ڪيلڪيوليٽر',
    lede='توهان وٽ ڇا هو اهو چونڊيو، ڪيترو ڏنو، ڪيترو مليو، تاريخون ۽ سال جو وياج ڀريو. ڏسو نفعو ٿوري مدي جو آهي يا ڊگهي مدي جو، هر نظام ۾ ان تي ۽ وياج تي ٽيڪس، ۽ وياج تي TDS.',
    small='سيڙپ طور بانڊ رکندڙ رهاڪو فرد لاءِ، {CD} جولاءِ {CY} کان ٽيڪس سال {TY} جي پڄاڻيءَ تائين وڪري تي. ٽيڪس نفعي سان ۽ ان کان سواءِ، پوءِ وياج ملائي، سال ۾ توهان جي ٽيڪس جو فرق آهي، ريبيٽ، سرچارج ۽ سيس سميت.'.format(**_F) + " " + SHORT,
    secs=[
        ('حساب ڪيئن ٿئي ٿو', [
            'نفعو = جيڪو مليو، ان مان ڏنل قيمت ۽ وڪري جو خرچ ڪٽي، انڊيڪسيشن کان سواءِ (سيڪشن 72). لسٽ ٿيل بانڊ يا ڊبينچر، يا زيرو ڪوپن بانڊ، {M} مهينن کان وڌيڪ رکيو ته ڊگهي مدي جو (سيڪشن 2(101)) ۽ ان تي {R} ٽيڪس (سيڪشن 197).'.format(**_F),
            'مارڪيٽ لنڪڊ ڊبينچر، ۽ {CD} جولاءِ {CY} کان وڪڻيل، ريڊيم ٿيل يا مدو پورو ٿيل غير لسٽ ٿيل بانڊ يا ڊبينچر، هميشه ٿوري مدي جو آهي (سيڪشن 76). ٿوري مدي جو نفعو توهان جي آمدني ۾ ملي ٿو ۽ سليب شرحن سان ٽيڪس لڳي ٿو.'.format(**_F),
            'وياج تي ان ئي سال سليب شرحن سان ٽيڪس لڳي ٿو جنهن ۾ مليو. سال ۾ {X} کان وڌيڪ ٿيڻ تي ڏيندڙ {T} TDS ڪٽي ٿو (سيڪشن 393(1))، PAN نه هجي ته {N}؛ اهو توهان جي ٽيڪس ۾ ئي ڳڻيو وڃي ٿو.'.format(**_F),
        ]),
        ('هي جانچيو', [
            'هتي زيرو ڪوپن بانڊ اهو آهي جيڪو مرڪزي حڪومت نوٽيفاءِ ڪيو آهي (سيڪشن 2(112)). هي صفحو سيڪشن 76 کي غير لسٽ ٿيل زيرو ڪوپن بانڊ تي به لاڳو سمجهي ٿو؛ ٽيڪس ماهر کان پڇو.',
            'ٽيڪس فري بانڊ جو وياج ڇوٽ ۾ آهي: وياج خالي ڇڏيو. ٻن ڪوپن تاريخن جي وچ ۾ وڪڻيل لسٽ ٿيل بانڊ جي قيمت ڪانٽريڪٽ نوٽ موجب ڀريو؛ قيمت ۾ شامل وياج تي ٽيڪس جو حساب هتي ناهي.',
            'نقصان سرمائي نفعي مان ڪٽي سگهجي ٿو (ڊگهي مدي جو نقصان رڳو ڊگهي مدي جي نفعي مان) ۽ {Y} ٽيڪس سالن تائين اڳتي کڻي سگهجي ٿو. ٽيڪس سال {TY} کان اڳ جي وڪري لاءِ اهي ئي قاعدا انڪم ٽيڪس ايڪٽ، 1961 ۾ هئا.'.format(**_F),
        ]),
    ])

W = {}

E = {
    'The bond or debenture':
        'بانڊ يا ڊبينچر',
    'What you held':
        'توهان وٽ ڇا هو',
    'Listed bond or debenture':
        'لسٽ ٿيل بانڊ يا ڊبينچر',
    'Unlisted bond or debenture':
        'غير لسٽ ٿيل بانڊ يا ڊبينچر',
    'Market-linked debenture':
        'مارڪيٽ لنڪڊ ڊبينچر',
    'Zero-coupon bond, listed':
        'زيرو ڪوپن بانڊ، لسٽ ٿيل',
    'Zero-coupon bond, not listed':
        'زيرو ڪوپن بانڊ، لسٽ نه ٿيل',
    'Date you bought it':
        'خريد جي تاريخ',
    'The day it was allotted to you, or the day you bought it':
        'جنهن ڏينهن توهان کي الاٽ ٿيو، يا جنهن ڏينهن توهان خريد ڪيو',
    'What you paid':
        'توهان ڪيترو ڏنو',
    'The price, plus brokerage when you bought':
        'قيمت، ۽ خريد وقت جي بروڪريج',
    'Date you sold it, or it was redeemed or matured':
        'وڪري، ريڊيم يا مدو پورو ٿيڻ جي تاريخ',
    'What you got':
        'توهان کي ڪيترو مليو',
    'The sale price or the redemption amount, without the interest':
        'وڪري جي قيمت يا ريڊيم جي رقم، وياج کان سواءِ',
    'Costs of selling':
        'وڪري جو خرچ',
    'Brokerage and charges':
        'بروڪريج ۽ خرچ',
    'Interest you got in that tax year':
        'ان ٽيڪس سال ۾ مليل وياج',
    'Coupons paid on this bond or debenture in the year; blank if none':
        'سال ۾ هن بانڊ يا ڊبينچر تي مليل ڪوپن؛ نه مليا هجن ته خالي ڇڏيو',
    'Tax on your bond':
        'توهان جي بانڊ تي ٽيڪس',
    'Pick what you held and enter the dates and the amounts.':
        'توهان وٽ ڇا هو اهو چونڊيو ۽ تاريخون ۽ رقمون ڀريو.',
    'TDS rates on interest and more':
        'وياج ۽ ٻين ادائگين تي TDS جون شرحون',
    'Short or long-term, any asset':
        'ٿوري يا ڊگهي مدي جو، ڪنهن به اثاثي تي',
    'Enter both dates, what you paid and what you got.':
        'ٻئي تاريخون، توهان ڪيترو ڏنو ۽ ڪيترو مليو، ڀريو.',
    'The sale date is before the purchase date. Check both dates.':
        'وڪري جي تاريخ خريد جي تاريخ کان اڳ آهي. ٻئي تاريخون جانچيو.',
    'A market-linked debenture’s gain is always short-term (section 76).':
        'مارڪيٽ لنڪڊ ڊبينچر جو نفعو هميشه ٿوري مدي جو هوندو آهي (سيڪشن 76).',
    'A short-term gain is added to your income and taxed at your slab rates.':
        'ٿوري مدي جو نفعو توهان جي آمدني ۾ ملي ٿو ۽ ان تي توهان جي سليب شرحن سان ٽيڪس لڳي ٿو.',
    'A zero-coupon bond pays no interest: the whole difference at maturity is a capital gain. Only a bond the Central Government has notified counts (section 2(112)).':
        'زيرو ڪوپن بانڊ تي وياج نٿو ملي: مدو پورو ٿيڻ تي مليل سڄو فرق سرمائي نفعو آهي. رڳو مرڪزي حڪومت جو نوٽيفاءِ ڪيل بانڊ ئي ڳڻيو وڃي ٿو (سيڪشن 2(112)).',
    'This page reads section 76 as covering an unlisted zero-coupon bond too. Check with a tax professional.':
        'هي صفحو سيڪشن 76 کي غير لسٽ ٿيل زيرو ڪوپن بانڊ تي به لاڳو سمجهي ٿو. ٽيڪس ماهر کان پڇو.',
    'No gain and no loss':
        'نه نفعو، نه نقصان',
    'Long-term loss':
        'ڊگهي مدي جو نقصان',
    'Short-term loss':
        'ٿوري مدي جو نقصان',
    'Gain':
        'نفعو',
    'Loss':
        'نقصان',
    'Tax on the gain, new regime':
        'نفعي تي ٽيڪس، نئون نظام',
    'Tax on the gain, old regime':
        'نفعي تي ٽيڪس، پراڻو نظام',
    'Tax on the interest, new regime':
        'وياج تي ٽيڪس، نئون نظام',
    'Tax on the interest, old regime':
        'وياج تي ٽيڪس، پراڻو نظام',
    'TDS on the interest':
        'وياج تي TDS',
    'On the gain':
        'نفعي تي',
    'On the interest':
        'وياج تي',
}

P = [
    (r"^This calculator is for sales from " + D + r", when the current rules began\.$",
     'هي ڪيلڪيوليٽر $1 کان ٿيل وڪري لاءِ آهي، جڏهن موجوده قاعدا شروع ٿيا.'),
    (r"^This calculator covers sales up to the end of tax year (\d{4}-\d{2})\.$",
     'هي ڪيلڪيوليٽر ٽيڪس سال $1 جي پڄاڻيءَ تائين وڪري لاءِ آهي.'),
    (r"^An unlisted bond or debenture sold or redeemed from " + D + r" is always short-term \(section 76\)\.$",
     '$1 کان وڪڻيل يا ريڊيم ٿيل غير لسٽ ٿيل بانڊ يا ڊبينچر هميشه ٿوري مدي جو هوندو آهي (سيڪشن 76).'),
    (r"^Held more than (\d+) months, so long-term \(section 2\(101\)\)\.$",
     '$1 مهينن کان وڌيڪ رکيو، تنهنڪري ڊگهي مدي جو (سيڪشن 2(101)).'),
    (r"^Held (\d+) months or less, so short-term \(section 2\(101\)\)\.$",
     '$1 مهينا يا گهٽ رکيو، تنهنڪري ٿوري مدي جو (سيڪشن 2(101)).'),
    (r"^A long-term gain on a bond or debenture gets no indexation; it is taxed at " + RATE + r" \(section 197\)\.$",
     'بانڊ يا ڊبينچر جي ڊگهي مدي جي نفعي تي انڊيڪسيشن نٿي ملي؛ ان تي $1 ٽيڪس لڳي ٿو (سيڪشن 197).'),
    (r"^A short-term loss can be set off against any capital gain, a long-term loss only against long-term gains\. What is left is carried forward for up to (\d+) tax years \(sections 108 and 111\)\.$",
     'ٿوري مدي جو نقصان ڪنهن به سرمائي نفعي مان ڪٽي سگهجي ٿو، ڊگهي مدي جو نقصان رڳو ڊگهي مدي جي نفعي مان. باقي $1 ٽيڪس سالن تائين اڳتي کڻي سگهجي ٿو (سيڪشن 108 ۽ 111).'),
    (r"^TDS on interest from one payer is " + RATE + r" once it is above " + A + r" in the year \(section 393\(1\)\), " + RATE + r" without a PAN\. It is part of your tax, not extra: claim it in your return\.$",
     'هڪ ڏيندڙ کان سال ۾ وياج $2 کان وڌيڪ هجي ته $1 TDS ڪٽجي ٿو (سيڪشن 393(1))، PAN کان سواءِ $3. اهو توهان جي ٽيڪس جو حصو آهي، اضافي ناهي: ريٽرن ۾ ڪليم ڪريو.'),
    (r"^Long-term gain: " + EM + A + EM2 + r"$",
     'ڊگهي مدي جو نفعو: $1$2$3'),
    (r"^Long-term loss: " + EM + A + EM2 + r"$",
     'ڊگهي مدي جو نقصان: $1$2$3'),
    (r"^Short-term gain: " + EM + A + EM2 + r"$",
     'ٿوري مدي جو نفعو: $1$2$3'),
    (r"^Short-term loss: " + EM + A + EM2 + r"$",
     'ٿوري مدي جو نقصان: $1$2$3'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1 کان اڳ جي ٽيڪس سالن لاءِ اهي ئي قاعدا انڪم ٽيڪس ايڪٽ، $2 ۾ هئا.'),
]
