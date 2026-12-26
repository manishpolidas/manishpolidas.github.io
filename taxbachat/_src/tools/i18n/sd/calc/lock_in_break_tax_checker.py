"""Sindhi page sd/lock-in-break-tax-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/lock_in_break.py (the form and the page; the periods of Schedule XV and sections 82
and 86 in RULES, read here too), static/t/lock-in-break.js (the results). Generated for round 64 from one table of
translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, Q, RATE
from tools.lock_in_break import RULES

# The periods, from the English page's data: house 5 years, life policy 2, ULIP 5, shares 3, deposits 5, new house 3.
_F = dict(H=RULES["house"], L=RULES["life"], U=RULES["ulip"], S=RULES["shares"], D=RULES["scss"], G=RULES["cg82"])

PAGE = dict(
    name='لاڪ اِن ٽوڙڻ تي ٽيڪس',
    title='جلدي وڪڻيو يا بند ڪيو؟ لاڪ اِن ٽوڙڻ تي ٽيڪس (Schedule XV)، سنڌي ۾' + " | " + C.SITE_NAME,
    desc='گهر {H} سالن اندر وڪڻيو، پاليسي بند ڪئي، SCSS يا ڊاڪخاني جي جمع جلدي ٽوڙي؟ آمدنيءَ ۾ ٻيهر جڙندڙ ڪٽوتي، اضافي ٽيڪس ۽ محفوظ تاريخ ڏسو.'.format(**_F),
    blurb='گهر، پاليسي يا جمع جلدي ٽوڙي؟ ڪيترو ٻيهر ٽيڪس ۾ اچي ٿو، اضافي ٽيڪس ۽ محفوظ تاريخ ڏسو.',
    h1='جلدي وڪڻيو يا بند ڪيو؟ ڇا ٻيهر ٽيڪس ۾ اچي ٿو',
    lede='پراڻي نظام جون ڪجهه ٽيڪس بچتون شرطن سان اچن ٿيون: گهر تمام جلدي وڪڻو، پاليسي بند ڪريو يا جمع ٽوڙيو ته ورتل ڪٽوتي آمدني بڻجي موٽي اچي ٿي. توهان ڇا ڪيو اهو چونڊيو، تاريخون ۽ رقمون لکو، ۽ ڏسو ڪيترو ٻيهر جڙي ٿو، هر نظام ۾ اضافي ٽيڪس، ۽ ڪهڙي تاريخ کان اهو محفوظ هجي ها.',
    small='ڪٽوتي يا ڇوٽ ان ٽيڪس سال جي آمدني بڻجي موٽي ٿي جنهن ۾ توهان وڪڻيو، بند ڪيو يا پئسا ڪڍيا (Schedule XV، پيراگراف 4 ۽ 5؛ سيڪشن 82 ۽ 86). اضافي ٽيڪس ان سال هن رقم سان ۽ ان کان سواءِ توهان جي ٽيڪس جو فرق آهي، ريبيٽ، سرچارج ۽ سيس سميت.' + " " + SHORT,
    secs=[
        ('حساب ڪيئن ٿئي ٿو', [
            'جيڪو موٽي ٿو اهو ان ٽيڪس سال جي آمدني آهي جنهن ۾ توهان وڪڻيو، بند ڪيو يا پئسا ڪڍيا (انڪم ٽيڪس ايڪٽ، 2025 جي Schedule XV، پيراگراف 4 ۽ 5). قبضو ملڻ واري ٽيڪس سال جي پڄاڻيءَ کان {H} سال پورا ٿيڻ کان اڳ گهر وڪڻو ته ان تي ورتل سيڪشن 123 (پراڻو 80C) جي هر ڪٽوتي موٽي ٿي.'.format(**_F),
            'لائف انشورنس پاليسي: شروع کان {L} سالن اندر بند (هڪ ڀيرو پريميم) يا {L} سالن جا پريميم ڀرڻ کان اڳ. UTI يا LIC Mutual Fund جو ULIP: {U} سالن جي حصي کان اڳ. منظور ٿيل eligible issue جا شيئر: {S} سالن اندر وڪڻيا. SCSS يا پنجن سالن جي ڊاڪخاني جمع: {D} سالن کان اڳ ڪڍيل پئسن تي ٽيڪس، اڳ ۾ ٽيڪس لڳل وياج گهٽائي. بيمي ڪمپنيءَ جي پينشن اسڪيم (پراڻو 80CCC): جيڪو به ملي سڀ تي ٽيڪس.'.format(**_F),
            'سيڪشن 82 يا 86 جي ڇوٽ سان خريد ڪيل نئون گهر {G} سالن اندر وڪڻيو: ڇوٽ سرمائي جو نفعو بڻجي موٽي ٿي. اضافي ٽيڪس هر نظام ۾ هن رقم سان ۽ ان کان سواءِ توهان جي ٽيڪس جو فرق آهي.'.format(**_F),
        ]),
        ('هي جانچيو', [
            'اهي ڪٽوتيون فقط پراڻي نظام ۾ ملن ٿيون (سيڪشن 202(2)). جيڪڏهن توهان ڪڏهن ڪٽوتي نه ورتي ته ڪجهه نه موٽي. ايڪٽ اهو نٿو چوي ته نئين نظام ۾ هيءَ رقم ڇڏي وڃي ٿي، تنهنڪري ٻئي نظام ڏيکاريا ويا آهن.',
            'بيمي ڪمپنيءَ جو ULIP، Schedule XV ۾ لائف انشورنس پاليسي آهي، تنهنڪري متن {L} سالن واري قاعدي ڏانهن اشارو ڪري ٿو؛ پنهنجي بيمي ڪمپني يا ٽيڪس ماهر کان پڇو.'.format(**_F),
            'گهر وڪڻڻ تي هوم لون جو وياج واپس نٿو ورتو وڃي. 2026-27 کان اڳ جي ٽيڪس سالن لاءِ اهي ئي قاعدا انڪم ٽيڪس ايڪٽ، 1961 ۾ هئا.',
        ]),
    ])

W = {}

E = {
    'What you sold, stopped or withdrew':
        'توهان ڇا وڪڻيو، بند ڪيو يا ڪڍيو',
    'What was it?':
        'اهو ڇا هو؟',
    'House bought with a home loan (principal or stamp duty claimed)':
        'هوم لون سان ورتل گهر (اصل رقم يا اسٽامپ ڊيوٽيءَ جي ڪٽوتي ورتي)',
    'Life insurance policy, regular premiums':
        'لائف انشورنس پاليسي، باقاعدي پريميم',
    'Life insurance policy, single premium':
        'لائف انشورنس پاليسي، هڪ ڀيرو پريميم',
    'ULIP of UTI (1971 plan) or LIC Mutual Fund':
        'UTI (1971 اسڪيم) يا LIC Mutual Fund جو ULIP',
    'Shares or debentures of an approved eligible issue':
        'منظور ٿيل eligible issue جا شيئر يا ڊيبينچر',
    'Senior Citizens’ Savings Scheme deposit':
        'سينيئر سٽيزن سيونگز اسڪيم (SCSS) جي جمع',
    'Five-year post office time deposit':
        'پنجن سالن جي ڊاڪخاني مدي واري جمع',
    'Pension plan of LIC or another insurer (old 80CCC)':
        'LIC يا ڪنهن ٻي بيمي ڪمپنيءَ جي پينشن اسڪيم (پراڻو 80CCC)',
    'New house bought to save tax on a house sale (section 82)':
        'گهر جي وڪري تي ٽيڪس بچائڻ لاءِ ورتل نئون گهر (سيڪشن 82)',
    'New house bought to save tax on another sale (section 86)':
        'ٻي وڪري تي ٽيڪس بچائڻ لاءِ ورتل نئون گهر (سيڪشن 86)',
    'Start date':
        'شروعات جي تاريخ',
    'House: the day you got possession. Policy, plan or deposit: the day it started. Shares: the day your name was entered in the register. New house: the day you bought or finished building it.':
        'گهر: جنهن ڏينهن قبضو مليو. پاليسي، اسڪيم يا جمع: جنهن ڏينهن شروع ٿي. شيئر: جنهن ڏينهن رجسٽر ۾ توهان جو نالو چڙهيو. نئون گهر: جنهن ڏينهن خريد ڪيو يا ٺهي پورو ٿيو.',
    'Date you sold, stopped or withdrew':
        'وڪڻڻ، بند ڪرڻ يا ڪڍڻ جي تاريخ',
    'Leave it blank to see what happens if you do it today.':
        'خالي ڇڏيو ته ڏسبو ته اڄ ڪريو ته ڇا ٿيندو.',
    'Years of premiums paid':
        'ڪيترن سالن جا پريميم ڀريا',
    'Life policy with regular premiums, or ULIP: how many years of premiums you have paid':
        'باقاعدي پريميم واري لائف انشورنس پاليسي يا ULIP: توهان ڪيترن سالن جا پريميم ڀريا آهن',
    'The money':
        'رقمون',
    'Deduction or exemption you claimed on it':
        'هن تي ورتل ڪٽوتي يا ڇوٽ',
    'House, policy, ULIP or shares: the total deduction claimed under section 123 (old 80C) over the years. New house: the capital gain you did not pay tax on.':
        'گهر، پاليسي، ULIP يا شيئر: سالن ۾ سيڪشن 123 (پراڻو 80C) تحت ورتل ڪل ڪٽوتي. نئون گهر: اهو سرمائي جو نفعو جنهن تي ٽيڪس نه ڀريو.',
    'Amount you received or withdrew':
        'مليل يا ڪڍيل رقم',
    'Deposit or pension plan: what you got, interest included':
        'جمع يا پينشن اسڪيم: جيڪو مليو، وياج سميت',
    'Interest already taxed in earlier years':
        'پوئين سالن ۾ ٽيڪس لڳل وياج',
    'Deposit: interest you showed in earlier returns':
        'جمع: پوئين رٽرن ۾ ڏيکاريل وياج',
    'Did you claim the deduction on what you put in?':
        'ڇا توهان جمع ڪيل رقم تي ڪٽوتي ورتي هئي؟',
    'Deposit or pension plan: the old-regime deduction under section 123 (old 80C or 80CCC)':
        'جمع يا پينشن اسڪيم: پراڻي نظام ۾ سيڪشن 123 (پراڻو 80C يا 80CCC) جي ڪٽوتي',
    'Your other income that year':
        'ان سال توهان جي ٻي آمدني',
    'What is taxed back':
        'ڇا ٻيهر ٽيڪس ۾ اچي ٿو',
    'Pick what you sold, stopped or withdrew, and enter its start date.':
        'توهان ڇا وڪڻيو، بند ڪيو يا ڪڍيو اهو چونڊيو، ۽ ان جي شروعات جي تاريخ لکو.',
    'When each tax saver unlocks':
        'هر ٽيڪس بچت ڪڏهن کلي ٿي',
    'SCSS interest and tax':
        'SCSS جو وياج ۽ ٽيڪس',
    'The rules did not load. Reload the page.':
        'قاعدا لوڊ نه ٿيا. صفحو ٻيهر کوليو.',
    'Enter the start date.':
        'شروعات جي تاريخ لکو.',
    'The date you sold, stopped or withdrew is before the start date.':
        'وڪڻڻ، بند ڪرڻ يا ڪڍڻ جي تاريخ شروعات جي تاريخ کان اڳ جي آهي.',
    'Enter the deduction or exemption you claimed on it.':
        'هن تي ورتل ڪٽوتي يا ڇوٽ لکو.',
    'Enter the amount you received or withdrew.':
        'مليل يا ڪڍيل رقم لکو.',
    'No date entered for the sale or withdrawal, so today’s date is used.':
        'وڪري يا ڪڍڻ جي تاريخ نه لکي وئي، تنهنڪري اڄ جي تاريخ ورتي وئي آهي.',
    'Amount you received':
        'مليل رقم',
    'Less interest already taxed':
        'گهٽايو: اڳ ۾ ٽيڪس لڳل وياج',
    'Deduction or exemption you claimed':
        'ورتل ڪٽوتي يا ڇوٽ',
    'Safe date':
        'محفوظ تاريخ',
    'Safe after':
        'محفوظ، ان کان پوءِ',
    'There is no safe date for this plan: what you get from it, on surrender or as pension, is taxed in the year you get it.':
        'هن اسڪيم جي ڪا محفوظ تاريخ ناهي: ان مان جيڪو به ملي، سرينڊر تي يا پينشن طور، ان تي ان ئي سال ٽيڪس لڳي ٿو جنهن ۾ مليو.',
    'Nothing is taxed back: you claimed no deduction on what you put in.':
        'ڪجهه به ٻيهر ٽيڪس ۾ نٿو اچي: توهان جمع ڪيل رقم تي ڪا ڪٽوتي نه ورتي.',
    'Nothing is taxed back: the interest already taxed covers the amount.':
        'ڪجهه به ٻيهر ٽيڪس ۾ نٿو اچي: اڳ ۾ ٽيڪس لڳل وياج هن رقم جيترو يا وڌيڪ آهي.',
    'Nothing is taxed back: you are past the safe date.':
        'ڪجهه به ٻيهر ٽيڪس ۾ نٿو اچي: توهان محفوظ تاريخ پار ڪري چڪا آهيو.',
    'The interest is taxed each year as usual; only an early withdrawal is taxed this way.':
        'وياج تي هر سال وانگر ٽيڪس لڳي ٿو؛ فقط مدي کان اڳ ڪڍڻ تي هن طرح ٽيڪس لڳي ٿو.',
    'Only the principal and the stamp duty and registration you claimed under section 123 (old 80C) come back. Home-loan interest does not.':
        'فقط اصل رقم ۽ اسٽامپ ڊيوٽي ۽ رجسٽريشن، جن تي توهان سيڪشن 123 (پراڻو 80C) تحت ڪٽوتي ورتي، موٽن ٿا. هوم لون جو وياج نٿو موٽي.',
    'This rule is written for the UTI and LIC Mutual Fund plans. A ULIP from an insurance company is a life insurance policy in the Act: check which rule your plan falls under.':
        'هي قاعدو UTI ۽ LIC Mutual Fund جي اسڪيمن لاءِ لکيل آهي. بيمي ڪمپنيءَ جو ULIP ايڪٽ ۾ لائف انشورنس پاليسي آهي: ڏسو توهان جي اسڪيم تي ڪهڙو قاعدو لاڳو ٿئي ٿو.',
    'The three years run from the day your name is entered in the register of members or debenture-holders.':
        'ٽي سال ان ڏينهن کان ڳڻيا وڃن ٿا جنهن ڏينهن ميمبرن يا ڊيبينچر رکندڙن جي رجسٽر ۾ توهان جو نالو چڙهيو.',
    'Money paid to a nominee or legal heir on the depositor’s death is not taxed this way, except interest not taxed before.':
        'جمع ڪندڙ جي موت تي نامزد يا قانوني وارث کي مليل رقم تي هن طرح ٽيڪس نٿو لڳي، سواءِ ان وياج جي جنهن تي اڳ ۾ ٽيڪس نه لڳو.',
    'Section 82 takes the exemption off the new house’s cost, so your gain on it goes up by that much. If you sell at a loss, the loss shrinks instead.':
        'سيڪشن 82 ڇوٽ جي رقم نئين گهر جي لاڳت مان گهٽائي ٿو، تنهنڪري ان تي توهان جو نفعو اوترو وڌي ٿو. نقصان ۾ وڪڻو ته نقصان اوترو گهٽجي ٿو.',
    'The Act makes this income of the year you sold, stopped or withdrew. It does not say the new regime leaves it out, so both regimes are shown.':
        'ايڪٽ ان کي ان سال جي آمدني مڃي ٿو جنهن ۾ توهان وڪڻيو، بند ڪيو يا ڪڍيو. اهو نٿو چوي ته نئين نظام ۾ اهو ڇڏي وڃي ٿو، تنهنڪري ٻئي نظام ڏيکاريا ويا آهن.',
    'Added to your capital gains':
        'توهان جي سرمائي جي نفعي ۾ جڙيو',
    'Added back to your income':
        'توهان جي آمدنيءَ ۾ ٻيهر جڙيو',
    'Without it':
        'ان کان سواءِ',
    'With it':
        'ان سان گڏ',
}

P = [
    (r"^(\d+) years of premiums$",
     '$1 سالن جا پريميم'),
    (r"^Safe from " + D + r"\.$",
     '$1 کان محفوظ.'),
    (r"^Safe once premiums for (\d+) years are paid\. Years paid so far: " + Q + r"\.$",
     '$1 سالن جا پريميم ڀرڻ کان پوءِ محفوظ. هيستائين ڀريل سال: $2.'),
    (r"^Added to your capital gains: " + EM + A + EM2 + r"$",
     'توهان جي سرمائي جي نفعي ۾ جڙيو: $1$2$3'),
    (r"^Added back to your income: " + EM + A + EM2 + r"$",
     'توهان جي آمدنيءَ ۾ ٻيهر جڙيو: $1$2$3'),
    (r"^Tax year (\d{4}-\d{2})\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     'ٽيڪس سال $1. اضافي ٽيڪس: نئين نظام ۾ $2، پراڻي نظام ۾ $3.'),
    (r"^You held the new house for (\d+) months or less, so the gain is short-term and taxed at slab rates\.$",
     'توهان نئون گهر $1 مهينا يا گهٽ رکيو، تنهنڪري نفعو مختصر مدي جو آهي ۽ ان تي سليب شرحن سان ٽيڪس لڳي ٿو.'),
    (r"^You held the new house for more than (\d+) months, so the gain is long-term, taxed at " + RATE + r"\.$",
     'توهان نئون گهر $1 مهينن کان وڌيڪ رکيو، تنهنڪري نفعو ڊگهي مدي جو آهي، $2 تي ٽيڪس.'),
    (r"^Section 86\(7\) taxes the exemption as long-term capital gains of the year you sell the new house, at " + RATE + r"\.$",
     'سيڪشن 86(7) ڇوٽ جي رقم تي نئون گهر وڪڻڻ واري سال جي ڊگهي مدي جي سرمائي جي نفعي طور $1 تي ٽيڪس لڳائي ٿو.'),
    (r"^Tax worked out with (\d{4}-\d{2}) rates; the rates for tax year (\d{4}-\d{2}) are not on this site\.$",
     'ٽيڪس جو حساب $1 جي شرحن سان؛ ٽيڪس سال $2 جون شرحون هن سائيٽ تي ناهن.'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1 کان اڳ جي ٽيڪس سالن لاءِ اهي ئي قاعدا انڪم ٽيڪس ايڪٽ، $2 ۾ هئا.'),
    (r"^Safe date: " + D + r"$",
     'محفوظ تاريخ: $1'),
    (r"^Safe after: (\d+) years of premiums$",
     'محفوظ، ان کان پوءِ: $1 سالن جا پريميم'),
]
