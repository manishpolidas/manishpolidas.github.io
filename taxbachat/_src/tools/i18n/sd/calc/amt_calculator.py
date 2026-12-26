"""sd page sd/amt-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/amt.py (the form) and static/t/amt.js (the result). Figures come from
TB.tax.AMT in static/tax.js through tools.amt."""
import config as C

from tools.amt import amt as _amt, pc as _pc
from tools.i18n.engine import inr as _inr
from ..ui import SHORT

_A = _amt()["A"]
R = dict(rate=_pc(_A["rate"]), coop=_pc(_A["coop"]), ifsc=_pc(_A["ifsc"]), free=_inr(_A["freeUpto"]), yrs=_A["carryYears"])

PAGE = dict(
    name='متبادل گهٽ ۾ گهٽ ٽيڪس (AMT) ڪيلڪيوليٽر',
    title='متبادل گهٽ ۾ گهٽ ٽيڪس (AMT) ڪيلڪيوليٽر: فرم، LLP ۽ ٻين لاءِ' + " | " + C.SITE_NAME,
    desc='دفعا 206(2) تحت 2026-27 جو متبادل گهٽ ۾ گهٽ ٽيڪس: ترتيب ڏنل ڪل آمدني، عام ٽيڪس سان ڀيٽ، ۽ اڳتي کنيو ويندڙ ڪريڊٽ.',
    blurb='نفعي تي ڪٽوتي وٺندڙ فرم، LLP، ڪوآپريٽو سوسائٽي يا فرد لاءِ: متبادل گهٽ ۾ گهٽ ٽيڪس، ڇا اهو عام ٽيڪس کان وڌيڪ آهي، ۽ اڳتي ويندڙ ڪريڊٽ.',
    h1='متبادل گهٽ ۾ گهٽ ٽيڪس (AMT) ڪيلڪيوليٽر',
    lede='نفعي تي ڪٽوتي وٺندڙ فرم، LLP، ڪوآپريٽو سوسائٽي يا فرد کي ترتيب ڏنل ڪل آمدني جو گهٽ ۾ گهٽ {rate} ٽيڪس ڏيڻو پوي ٿو. سال جا انگ ڀريو ۽ ڏسو ته AMT توهان جي عام ٽيڪس کان وڌيڪ آهي يا نه، ۽ ڪيترو ڪريڊٽ بچي ٿو.'.format(**R),
    small='ٽيڪس سال 2026-27، رهاڪو، سموري آمدني عام شرحن تي (خاص شرح وارو سرمائي نفعو نه)، ۽ ڪو ٻاهريون ٽيڪس ڪريڊٽ نه. عام ٽيڪس ۽ AMT ٻنهي ۾ سرچارج (مارجنل رليف سان) ۽ سيس شامل آهي، جيئن ريٽرن فارمن ۾ ٿيندو آيو آهي؛ چارٽرڊ اڪائونٽنٽ کان پڪ ڪريو.' + ' ' + SHORT,
    secs=[
        ('هي ڪيئن ڪم ڪري ٿو', [
            'ترتيب ڏنل ڪل آمدني: ڪل آمدني، ان ۾ دفعا 138 کان 152 (149 نه) جون ڪٽوتيون جوڙي، ۽ دفعا 46 جي ڪٽوتي مان اها گھٽتائي (ڊيپريسيئيشن) ڪٽي جيڪا انهن اثاثن کي ملي ها (دفعا 206(2)(b)(i)).',
            'AMT: ترتيب ڏنل ڪل آمدني جو {rate}؛ ڪوآپريٽو سوسائٽي لاءِ {coop}، ۽ رڳو مٽائي سگهجندڙ ٻاهرين ڪرنسي ۾ ڪمائيندڙ IFSC يونٽ لاءِ {ifsc}. عام ٽيڪس وانگر سرچارج ۽ سيس جڙن ٿا.'.format(**R),
            'ڪهڙو ڏيو ٿا: جيڪڏهن عام ٽيڪس AMT کان گهٽ آهي ته توهان AMT ڏيو ٿا (دفعا 206(2)(a)).',
            'ڪريڊٽ: عام ٽيڪس کان وڌيڪ ڏنل AMT ڪريڊٽ بڻجي ٿو. بعد جي ڪنهن سال ۾، جڏهن عام ٽيڪس AMT کان وڌيڪ هجي، ان فرق تائين ان جي ترتيب ٿئي ٿي، وڌ ۾ وڌ {yrs} ٽيڪس سال. ان تي وياج نٿو ملي.'.format(**R),
        ]),
        ('هي ڪنهن تي لاڳو ناهي', [
            'جيڪو دفعا 138 کان 152 (149 کان سواءِ) يا دفعا 46 تحت ڪا ڪٽوتي نٿو وٺي.',
            'نئون ٽيڪس نظام (دفعا 202)، ۽ دفعا 203 يا 204 جي شرح چونڊيندڙ ڪوآپريٽو سوسائٽي (هي ڪيلڪيوليٽر سوسائٽي کي عام شرحن تي وٺي ٿو).',
            'اهو فرد يا HUF جنهن جي ترتيب ڏنل ڪل آمدني {free} تائين آهي.'.format(**R),
            'ڪمپنيون: انهن تي ان بدران بڪ پرافٽ تي گهٽ ۾ گهٽ متبادل ٽيڪس (MAT) لڳي ٿو (دفعا 206(1)).',
        ]),
        ('سوال', [
            'LLP ڇو AMT ڏيندي؟ اسٽارٽ اپ ڪٽوتي (دفعا 140) وٺندڙ LLP جو عام ٽيڪس AMT کان گهڻو هيٺ وڃي سگهي ٿو. تڏهن اها AMT ڏئي ٿي، ۽ وڌيڪ ڏنل رقم پوءِ ڪريڊٽ طور واپس ڪم اچي ٿي.',
            'ڇا رپورٽ گهرجي؟ ها: مقرر تاريخ کان اڳ Form No. 67 (رول 138) ۾ اڪائونٽنٽ جي رپورٽ (دفعا 206(2)(j)).',
            'جنهن سال AMT لاڳو نه هجي، ڇا ان ۾ پراڻو ڪريڊٽ استعمال ٿي سگهي ٿو؟ ها، عام ٽيڪس مان AMT ڪٽڻ کانپوءِ جيڪو بچي ان تائين (دفعا 206(2)(i)).',
        ]),
    ],
)

W = {}

E = {
    'Who pays':
        'ڪير ڏئي ٿو',
    'You are':
        'توهان آهيو',
    'An individual':
        'فرد',
    'An HUF':
        'HUF',
    'A firm or LLP':
        'فرم يا LLP',
    'A co-operative society':
        'ڪوآپريٽو سوسائٽي',
    'Tax regime':
        'ٽيڪس نظام',
    'Old regime':
        'پراڻو نظام',
    'New regime':
        'نئون نظام',
    'Individuals and HUFs only':
        'رڳو فرد ۽ HUF',
    'Age on 31 March 2027':
        '31 مارچ 2027 تي عمر',
    'Individuals only':
        'رڳو فرد',
    'A unit in an IFSC, earning only in convertible foreign exchange?':
        'ڇا توهان IFSC ۾ اهڙو يونٽ آهيو جيڪو رڳو مٽائي سگهجندڙ ٻاهرين ڪرنسي ۾ ڪمائي ٿو؟',
    'Tax year 2026-27':
        'ٽيڪس سال 2026-27',
    'Total income':
        'ڪل آمدني',
    'After all deductions':
        'سڀني ڪٽوتين کانپوءِ',
    'Deductions under sections 138 to 152':
        'دفعا 138 کان 152 تحت ڪٽوتيون',
    'Startup, infrastructure and other profit deductions (old 80-IA to 80RRB), not section 149':
        'اسٽارٽ اپ، بنيادي ڍانچي ۽ نفعي تي ٻيون ڪٽوتيون (پراڻا 80-IA کان 80RRB)، دفعا 149 نه',
    'Section 46 deduction':
        'دفعا 46 جي ڪٽوتي',
    'Capital spending of a specified business (old 35AD)':
        'مقرر ڪاروبار جو سرمائي خرچ (پراڻو 35AD)',
    'Depreciation those assets would have got':
        'انهن اثاثن کي ملندڙ گھٽتائي',
    'Under section 33':
        'دفعا 33 تحت',
    'AMT credit from earlier years':
        'پوئين سالن جو AMT ڪريڊٽ',
    'AMT credit brought forward':
        'اڳتي آندل AMT ڪريڊٽ',
    'Your alternate minimum tax':
        'توهان جو متبادل گهٽ ۾ گهٽ ٽيڪس',
    'Enter your total income and the deductions you claimed.':
        'پنهنجي ڪل آمدني ۽ ورتل ڪٽوتيون ڀريو.',
    'Firm, company or sole proprietor: tax compared':
        'فرم، ڪمپني يا اڪيلو مالڪ: ٽيڪس جي ڀيٽ',
    'Tax saved by the section 46 write-off':
        'دفعا 46 جي پوري ڪٽوتي سان ٽيڪس بچت',
    'Work out your advance tax':
        'پنهنجو ايڊوانس ٽيڪس ڳڻيو',
    'AMT applies only if you claim a deduction under sections 138 to 152 (other than 149) or section 46 (section 206(2)(c)).':
        'AMT تڏهن ئي لاڳو ٿئي ٿو جڏهن توهان دفعا 138 کان 152 (149 کان سواءِ) يا دفعا 46 تحت ڪٽوتي وٺو (دفعا 206(2)(c)).',
    'AMT doesn’t apply in the new regime (section 206(2)(d)(ii)).':
        'نئين ٽيڪس نظام ۾ AMT لاڳو ناهي (دفعا 206(2)(d)(ii)).',
    'Adjusted total income':
        'ترتيب ڏنل ڪل آمدني',
    'Regular tax':
        'عام ٽيڪس',
    'Tax payable':
        'ڏيڻ جوڳو ٽيڪس',
    'AMT credit made this year':
        'هن سال ٺهيل AMT ڪريڊٽ',
    'AMT credit set off this year':
        'هن سال ترتيب ڏنل AMT ڪريڊٽ',
    'AMT credit carried forward':
        'اڳتي کنيل AMT ڪريڊٽ',
    'As you entered':
        'جيئن توهان ڀريو',
    'Add: deductions under sections 138 to 152':
        'جوڙيو: دفعا 138 کان 152 جون ڪٽوتيون',
    'Section 206(2)(b)(i)(I)':
        'دفعا 206(2)(b)(i)(I)',
    'Add: section 46 deduction less depreciation':
        'جوڙيو: دفعا 46 جي ڪٽوتي، گھٽتائي ڪٽي',
    'Section 206(2)(b)(i)':
        'دفعا 206(2)(b)(i)',
    'Regular tax, with surcharge and cess':
        'عام ٽيڪس، سرچارج ۽ سيس سميت',
    'On total income':
        'ڪل آمدني تي',
    'AMT, with surcharge and cess':
        'AMT، سرچارج ۽ سيس سميت',
    'Less: AMT credit set off':
        'ڪٽيو: ترتيب ڏنل AMT ڪريڊٽ',
    'Up to regular tax less AMT, section 206(2)(g)':
        'عام ٽيڪس مان AMT ڪٽڻ کانپوءِ جيڪو بچي ان تائين، دفعا 206(2)(g)',
    'AMT, section 206(2)(a)':
        'AMT، دفعا 206(2)(a)',
    'You need an accountant’s report in Form No. 67 (rule 138) before the due date (section 206(2)(j)).':
        'مقرر تاريخ کان اڳ Form No. 67 (رول 138) ۾ اڪائونٽنٽ جي رپورٽ گهرجي (دفعا 206(2)(j)).',
    'No credit can be set off this year: regular tax is not more than AMT.':
        'هن سال ڪو ڪريڊٽ ترتيب نٿو ڏئي سگهجي: عام ٽيڪس AMT کان وڌيڪ ناهي.',
    'Regular tax is worked out in the old regime, at slab rates.':
        'عام ٽيڪس پراڻي نظام ۾، سليب شرحن تي ڳڻيو ويو آهي.',
    'No interest is paid on AMT credit (section 206(2)(f)).':
        'AMT ڪريڊٽ تي ڪو وياج نٿو ملي (دفعا 206(2)(f)).',
}

P = [
    ('^You pay alternate minimum tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'توهان متبادل گهٽ ۾ گهٽ ٽيڪس ڏيندا: $1$2$3'),
    ('^You pay regular tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'توهان عام ٽيڪس ڏيندا: $1$2$3'),
    ('^That is (−?₹[\\d,.]+) more than your regular tax of (−?₹[\\d,.]+)\\. The (−?₹[\\d,.]+) is a credit for later years, when regular tax is more than AMT, for up to (\\d+) tax years\\.$',
     'هي توهان جي $2 جي عام ٽيڪس کان $1 وڌيڪ آهي. هي $3 بعد جي سالن لاءِ ڪريڊٽ آهي، جڏهن عام ٽيڪس AMT کان وڌيڪ هجي، وڌ ۾ وڌ $4 ٽيڪس سال.'),
    ('^AMT doesn’t apply: your adjusted total income is not more than (−?₹[\\d,.]+) \\(section 206\\(2\\)\\(d\\)\\(iii\\)\\)\\.$',
     'AMT لاڳو ناهي: توهان جي ترتيب ڏنل ڪل آمدني $1 کان وڌيڪ ناهي (دفعا 206(2)(d)(iii)).'),
    ('^Regular tax of (−?₹[\\d,.]+) is not less than AMT of (−?₹[\\d,.]+), so AMT is not due\\.$',
     '$1 جو عام ٽيڪس $2 جي AMT کان گهٽ ناهي، ان ڪري AMT ڏيڻ جوڳو ناهي.'),
    ('^AMT at ([\\d.]+%)$',
     '$1 جي شرح تي AMT'),
    ('^([\\d.]+%) of adjusted total income$',
     'ترتيب ڏنل ڪل آمدني جو $1'),
    ('^(Adjusted total income|Regular tax|AMT at [\\d.]+%|Tax payable|AMT credit made this year|AMT credit set off this year|AMT credit carried forward): (.+)$',
     '$1: $2'),
]
