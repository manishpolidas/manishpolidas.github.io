"""sd page sd/tax-time-limits-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/tax_time_limits.py (the form) and static/t/tax-time-limits.js (the result).
Drafted from the Hindi module (tools/i18n/hi/calc/tax_time_limits_checker.py); the words of the appeal page are reused."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2

PAGE = dict(
    name='ٽيڪس نوٽيس جي مدت جي جانچ',
    title='ڇا انڪم ٽيڪس نوٽيس وقت تي آيو؟ 2025 جي ايڪٽ جون مدتون' + " | " + C.SITE_NAME,
    desc='ڏسو ته اطلاع، جانچ (scrutiny) جو نوٽيس، ٻيهر تعين جو نوٽيس يا درستگي وقت تي آئي يا نه: انڪم ٽيڪس ايڪٽ، 2025 جي دفعا 270، 282 ۽ 287.',
    blurb='ڇا نوٽيس وقت تي آهي؟ اطلاع، جانچ جي نوٽيس، ٻيهر تعين جي نوٽيس ۽ درستگي جي آخري تاريخ.',
    h1='ٽيڪس نوٽيس جي مدت جي جانچ',
    lede='اطلاع (intimation)، جانچ (scrutiny) جو نوٽيس، ڇٽل آمدني (escaped income) جو نوٽيس يا درستگي جو حڪم مليو آهي؟ ٽيڪس سال، ريٽرن ڀرڻ جي تاريخ ۽ نوٽيس جي تاريخ وجهو. هر قدم لاءِ ايڪٽ جي ڏنل آخري تاريخ نظر ايندي، ۽ اهو ته توهان جو نوٽيس ان اندر آيو يا نه.',
    small='ٽيڪس سال 2026-27 کان اڳتي لاءِ انڪم ٽيڪس ايڪٽ، 2025 جون مدتون ڪڍي ٿو. ڪنهن سال جي آخر کان چار سال 31 مارچ تي، ۽ چار سال ٽي مهينا 30 جون تي ختم سمجهيا ويا آهن. هي ايڪٽ جي اسان جي سمجهه آهي، توهان جي ڪيس جو فيصلو ناهي. ' + SHORT,
    secs=[
        ('مدتون', [
            'پروسيسنگ کان پوءِ اطلاع: جنهن مالي سال ۾ ريٽرن ڀريو، ان جي آخر کان نو مهينا (دفعو 270(4)؛ پراڻو 143(1)). جانچ (scrutiny) جو نوٽيس: ساڳئي مالي سال جي آخر کان ٽي مهينا (دفعو 270(9)؛ پراڻو 143(2)).',
            'سبب ٻڌايو نوٽيس: ٽيڪس سال جي آخر کان چار سال؛ ڇٽل آمدني ₹50 لک يا وڌيڪ هجي ته ڇهه سال (دفعو 282(2)؛ پراڻو 148A). ڇٽل آمدني جو نوٽيس: چار سال ٽي مهينا، يا ₹50 لک يا وڌيڪ تي ڇهه سال ٽي مهينا (دفعو 282(1)؛ پراڻو 148). ٽيڪس سال جي آخر کان هڪ سال اندر انهن مان ڪو به نوٽيس نه (دفعو 282(3)).',
            'درستگي (rectification): جنهن مالي سال ۾ حڪم يا اطلاع جاري ٿيو، ان جي آخر کان چار سال (دفعو 287(8)؛ پراڻو 154).',
        ]),
        ('ڀروسو ڪرڻ کان اڳ', [
            'هي صفحو ٽيڪس سال 2026-27 کان اڳتي لاءِ آهي. اڳين سالن لاءِ انڪم ٽيڪس ايڪٽ، 1961 ۽ 2025 جي ايڪٽ جا تبديلي جا قاعدا (دفعو 536) طئي ڪن ٿا: چارٽرڊ اڪائونٽنٽ کان جانچ ڪرايو.',
            'اپيل يا عدالت جي حڪم، يا منظوري پينل (Approving Panel) جي هدايتن تي عمل لاءِ نوٽيس ڪڏهن به اچي سگهي ٿو (دفعو 283، فنانس ايڪٽ، 2026 بدليو).',
            'آخري ڏينهن ڪيئن ڳڻجي، نوٽيس جي ڪهڙي تاريخ مڃجي، ۽ دير سان آيل نوٽيس باطل آهي يا نه، اهو عدالتون طئي ڪن ٿيون. تاريخ ويجهي هجي ته چارٽرڊ اڪائونٽنٽ سان ملو، ۽ جواب تڏهن به وقت تي ڏيو.',
        ]),
    ],
)

W = {}

E = {
    'The tax year and your return':
        'ٽيڪس سال ۽ توهان جو ريٽرن',
    'Before 2026-27':
        '2026-27 کان اڳ',
    'The year the income was earned':
        'اهو سال جنهن ۾ آمدني ٿي',
    'Date you filed the return':
        'ريٽرن ڀرڻ جي تاريخ',
    'Blank if you have not filed':
        'نه ڀريو هجي ته خالي ڇڏيو',
    'The notice or order':
        'نوٽيس يا حڪم',
    'What did you get?':
        'توهان کي ڇا مليو؟',
    'Nothing yet: show the dates':
        'اڃا ڪجهه نه: تاريخون ڏيکاريو',
    'Intimation after processing (section 270(1))':
        'پروسيسنگ کان پوءِ اطلاع (دفعو 270(1))',
    'Scrutiny notice (section 270(8))':
        'جانچ (scrutiny) جو نوٽيس (دفعو 270(8))',
    'Notice to show cause (section 281)':
        'سبب ٻڌايو نوٽيس (دفعو 281)',
    'Notice about escaped income (section 280)':
        'ڇٽل آمدني جو نوٽيس (دفعو 280)',
    'Rectification order (section 287)':
        'درستگي (rectification) جو حڪم (دفعو 287)',
    'Date on the notice or order':
        'نوٽيس يا حڪم جي تاريخ',
    'For a scrutiny notice, the date it was served on you':
        'جانچ جي نوٽيس لاءِ، اها تاريخ جڏهن اهو توهان کي مليو',
    'Escaped income named in the notice':
        'نوٽيس ۾ ٻڌايل ڇٽل آمدني',
    'Blank if the notice does not say':
        'نوٽيس ۾ نه لکيل هجي ته خالي ڇڏيو',
    'Rectification':
        'درستگي (rectification)',
    'Date of the order or intimation being corrected':
        'جنهن حڪم يا اطلاع جي درستگي ٿي رهي آهي، ان جي تاريخ',
    'Only for a rectification order':
        'صرف درستگي جي حڪم لاءِ',
    'Time limits':
        'مدتون',
    'Pick the tax year to see the time limits.':
        'مدتون ڏسڻ لاءِ ٽيڪس سال چونڊيو.',
    'This page works out the limits of the Income-tax Act, 2025 for tax year 2026-27 onward. For an earlier year, the old Act’s limits and the 2025 Act’s transition rules (section 536) decide: verify them with a chartered accountant.':
        'هي صفحو ٽيڪس سال 2026-27 کان اڳتي لاءِ انڪم ٽيڪس ايڪٽ، 2025 جون مدتون ڪڍي ٿو. اڳئين سال لاءِ پراڻي ايڪٽ جون مدتون ۽ 2025 جي ايڪٽ جا تبديلي جا قاعدا (دفعو 536) طئي ڪن ٿا: چارٽرڊ اڪائونٽنٽ کان جانچ ڪرايو.',
    'Pick the tax year.':
        'ٽيڪس سال چونڊيو.',
    'Check the dates.':
        'تاريخون جانچيو.',
    'Amounts can’t be below zero.':
        'رقمون صفر کان گهٽ نٿيون ٿي سگهن.',
    'Check the filing date: a return is filed after its tax year ends.':
        'ريٽرن ڀرڻ جي تاريخ جانچيو: ريٽرن ٽيڪس سال ختم ٿيڻ کان پوءِ ڀريو ويندو آهي.',
    'Enter the date on the notice or order.':
        'نوٽيس يا حڪم جي تاريخ وجهو.',
    'Enter the date you filed the return: the limits for an intimation and a scrutiny notice run from it.':
        'ريٽرن ڀرڻ جي تاريخ وجهو: اطلاع ۽ جانچ جي نوٽيس جي مدت اتان ئي ڳڻبي آهي.',
    'Enter the date of the order or intimation being corrected.':
        'جنهن حڪم يا اطلاع جي درستگي ٿي رهي آهي، ان جي تاريخ وجهو.',
    'Check the dates: a notice comes after the return, and a rectification after the order it corrects.':
        'تاريخون جانچيو: نوٽيس ريٽرن کان پوءِ ايندو آهي، ۽ درستگي ان حڪم کان پوءِ جنهن کي اها درست ڪري ٿي.',
    'Section 270(4): no intimation after nine months from the end of the financial year in which the return was filed.':
        'دفعو 270(4): جنهن مالي سال ۾ ريٽرن ڀريو ويو، ان جي آخر کان نو مهينن کان پوءِ ڪو به اطلاع نه.',
    'Section 270(9): no scrutiny notice after three months from the end of the financial year in which the return was filed.':
        'دفعو 270(9): جنهن مالي سال ۾ ريٽرن ڀريو ويو، ان جي آخر کان ٽن مهينن کان پوءِ جانچ جو ڪو به نوٽيس نه.',
    'Section 287(8): no rectification after four years from the end of the financial year in which the order or intimation being corrected was passed.':
        'دفعو 287(8): درست ٿيندڙ حڪم يا اطلاع جي مالي سال جي آخر کان چئن سالن کان پوءِ ڪا به درستگي نه.',
    'The last date for each step, as the Income-tax Act, 2025 sets it.':
        'هر قدم جي آخري تاريخ، جيئن انڪم ٽيڪس ايڪٽ، 2025 طئي ڪري ٿو.',
    'Days to spare':
        'باقي ڏينهن',
    'Days after the last date':
        'آخري تاريخ کان پوءِ جا ڏينهن',
    'Earliest due date the notice may set for your return (section 280(1)(c))':
        'نوٽيس توهان جي ريٽرن لاءِ سڀ کان پهرين جيڪا تاريخ ڏئي سگهي ٿو (دفعو 280(1)(c))',
    'Latest due date the notice may set for your return (section 280(1)(c))':
        'نوٽيس توهان جي ريٽرن لاءِ سڀ کان آخري جيڪا تاريخ ڏئي سگهي ٿو (دفعو 280(1)(c))',
    'Needs the filing date':
        'ريٽرن ڀرڻ جي تاريخ گهرجي',
    'Intimation after processing, last date (section 270(4))':
        'پروسيسنگ کان پوءِ اطلاع، آخري تاريخ (دفعو 270(4))',
    'Scrutiny notice, last date (section 270(9))':
        'جانچ جو نوٽيس، آخري تاريخ (دفعو 270(9))',
    'Notice to show cause or for escaped income, not before (section 282(3))':
        'سبب ٻڌايو يا ڇٽل آمدني جو نوٽيس، ان کان اڳ نه (دفعو 282(3))',
    'Notice to show cause, last date (section 282(2)(a))':
        'سبب ٻڌايو نوٽيس، آخري تاريخ (دفعو 282(2)(a))',
    'Notice to show cause, large escaped income (section 282(2)(b))':
        'سبب ٻڌايو نوٽيس، وڏي ڇٽل آمدني (دفعو 282(2)(b))',
    'Notice for escaped income, last date (section 282(1)(a))':
        'ڇٽل آمدني جو نوٽيس، آخري تاريخ (دفعو 282(1)(a))',
    'Notice for escaped income, large escaped income (section 282(1)(b))':
        'ڇٽل آمدني جو نوٽيس، وڏي ڇٽل آمدني (دفعو 282(1)(b))',
    'Rectification, last date (section 287(8))':
        'درستگي، آخري تاريخ (دفعو 287(8))',
    'Without the filing date, the limits for an intimation and a scrutiny notice can’t be worked out.':
        'ريٽرن ڀرڻ جي تاريخ کان سواءِ اطلاع ۽ جانچ جي نوٽيس جي مدت نٿي ڪڍي سگهجي.',
    'A notice to give effect to an order in an appeal or of a court, or to directions of the Approving Panel, can come later (section 283, as replaced by the Finance Act, 2026).':
        'اپيل يا عدالت جي حڪم، يا منظوري پينل (Approving Panel) جي هدايتن تي عمل لاءِ نوٽيس بعد ۾ به اچي سگهي ٿو (دفعو 283، فنانس ايڪٽ، 2026 بدليو).',
    'If a notice or order came outside the time limit, say so in your reply, and take it to a chartered accountant: this page is a reading of the Act, not a ruling on your case.':
        'جيڪڏهن نوٽيس يا حڪم مدت کان ٻاهر آيو آهي ته جواب ۾ اهو لکو، ۽ چارٽرڊ اڪائونٽنٽ کي ڏيکاريو: هي صفحو ايڪٽ جي سمجهه آهي، توهان جي ڪيس جو فيصلو ناهي.',
    'Counted as we read the Act: four years from the end of the tax year end on 31 March, four years and three months on 30 June. For a scrutiny notice the Act counts the day it was served on you; for the others, the day it was issued or passed.':
        'ايڪٽ جي اسان جي سمجهه سان ڳڻيو ويو: ٽيڪس سال جي آخر کان چار سال 31 مارچ تي، ۽ چار سال ٽي مهينا 30 جون تي ختم ٿين ٿا. جانچ جي نوٽيس ۾ ايڪٽ اهو ڏينهن ڳڻي ٿو جڏهن نوٽيس توهان کي مليو؛ باقي ۾ اهو ڏينهن جڏهن اهو جاري ٿيو.',
    'Value':
        'قدر',
    'Notice explainer':
        'نوٽيس سمجهو',
    'Appeal deadline and fee calculator':
        'اپيل جي آخري تاريخ ۽ فيس',
    'Intimation checker':
        'اطلاع (intimation) جانچ',
}

P = [
    ('^Time limits for tax year ' + EM + '(\\d{4}-\\d{2})' + EM2 + '$',
     'ٽيڪس سال $1$2$3 جون مدتون'),
    ('^Within the time limit, which runs to ' + EM + D + EM2 + '$',
     'مدت اندر، جيڪا $1$2$3 تائين آهي'),
    ('^After the time limit, which ended on ' + EM + D + EM2 + '$',
     'مدت کان پوءِ، جيڪا $1$2$3 تي ختم ٿي'),
    ('^In time only if the escaped income is ' + EM + A + EM2 + ' or more$',
     'وقت تي، صرف جيڪڏهن ڇٽل آمدني $1$2$3 يا وڌيڪ هجي'),
    ('^Earlier than the Act allows: not before ' + EM + D + EM2 + '$',
     'ايڪٽ جي اجازت کان اڳ: $1$2$3 کان اڳ نه'),
    ('^Section 282\\(2\\): four years from the end of the tax year, or six years where the escaped income is ' + A + ' or more\\.$',
     'دفعو 282(2): ٽيڪس سال جي آخر کان چار سال، يا ڇهه سال جتي ڇٽل آمدني $1 يا وڌيڪ هجي.'),
    ('^Section 282\\(1\\): four years and three months from the end of the tax year, or six years and three months where the escaped income is ' + A + ' or more\\.$',
     'دفعو 282(1): ٽيڪس سال جي آخر کان چار سال ٽي مهينا، يا ڇهه سال ٽي مهينا جتي ڇٽل آمدني $1 يا وڌيڪ هجي.'),
    ('^A large escaped income means ' + A + ' or more \\(section 282\\(1\\)\\(b\\) and \\(2\\)\\(b\\)\\)\\. For a notice under section 280 the officer must also hold books, documents or evidence that show it\\.$',
     'وڏي ڇٽل آمدني يعني $1 يا وڌيڪ (دفعو 282(1)(b) ۽ (2)(b)). دفعي 280 جي نوٽيس لاءِ آفيسر وٽ اهو ڏيکاريندڙ کاتا، دستاويز يا ثبوت به هجڻ گهرجن.'),
    ('^(\\d+) days?$',
     '$1 ڏينهن'),
    ('^(Tax year|Date on the notice or order|Days to spare|Days after the last date|Earliest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Latest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Intimation after processing, last date \\(section 270\\(4\\)\\)|Scrutiny notice, last date \\(section 270\\(9\\)\\)|Notice to show cause or for escaped income, not before \\(section 282\\(3\\)\\)|Notice to show cause, last date \\(section 282\\(2\\)\\(a\\)\\)|Notice to show cause, large escaped income \\(section 282\\(2\\)\\(b\\)\\)|Notice for escaped income, last date \\(section 282\\(1\\)\\(a\\)\\)|Notice for escaped income, large escaped income \\(section 282\\(1\\)\\(b\\)\\)|Rectification, last date \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
