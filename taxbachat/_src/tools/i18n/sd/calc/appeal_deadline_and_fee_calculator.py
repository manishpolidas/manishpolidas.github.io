"""sd page sd/appeal-deadline-and-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/appeal_deadline.py (the form) and static/t/appeal-deadline.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='اپيل جي آخري تاريخ ۽ فيس',
    title='انڪم ٽيڪس اپيل جي آخري تاريخ ۽ فيس: ڪمشنر (اپيل) ۽ ٽربيونل' + " | " + C.SITE_NAME,
    desc='انڪم ٽيڪس جي حڪم خلاف اپيل جي آخري تاريخ، فيس، فارم (Form 35 / 99 يا Form 36 / 115) ۽ اڳ ۾ ڀرڻ وارو ٽيڪس، دفعي 358 ۽ 362 مطابق.',
    blurb='انڪم ٽيڪس جي حڪم خلاف اپيل جي آخري تاريخ، فيس، فارم، ۽ اپيل کان اڳ ڀرڻ وارو ٽيڪس.',
    h1='اپيل جي آخري تاريخ ۽ فيس',
    lede='ٽيڪس جو تعين، ڏنڊ يا ٻيو ڪو حڪم غلط لڳي ٿو؟ اهو توهان کي جنهن تاريخ تي مليو، وجهو. توهان کي اپيل جي آخري تاريخ، فيس، فارم، پهرين اپيل کان اڳ ڀرڻ وارو ٽيڪس، ۽ اهو نظر ايندو ته ڇا درستگي (rectification) سولي رهندي.',
    small='ٽيهه ڏينهن حڪم ملڻ جي ٻئي ڏينهن کان ڳڻيا ويندا آهن، جيئن عام طور ٿئي ٿو؛ موڪل تي پوندڙ آخري ڏينهن اڳتي نه ڪيو ويندو آهي. هي مدتن جي رهنمائي آهي، توهان جي معاملي جو فيصلو ناهي. ' + SHORT,
    secs=[
        ('مدت، فيس ۽ فارم', [
            'پهرين اپيل: ڪمشنر (اپيل) يا جوائنٽ ڪمشنر (اپيل) وٽ Form 35 / 99 تي (قاعدو 167)، اي فائلنگ پورٽل تي، مطالبي جو نوٽيس يا حڪم ملڻ کان 30 ڏينهن اندر (انڪم ٽيڪس ايڪٽ، 2025 جو دفعو 358(3)؛ پراڻو 249). فيس (دفعو 358(2)): ڪل آمدني ₹1,00,000 تائين ₹250، ₹2,00,000 تائين ₹500، ان کان مٿي ₹1,000؛ ڪل آمدني بابت نه هجي ته ₹250.',
            'اپيليٽ ٽربيونل: Form 36 / 115 (قاعدو 193)، حڪم ملڻ واري مهيني جي پڇاڙي کان ٻن مهينن اندر (دفعو 362(3)؛ پراڻو 253). فيس (دفعو 362(6)): ₹500، ₹1,500، يا مقرر آمدني جو 1%، وڌ ۾ وڌ ₹10,000؛ ٻين معاملن ۾ ₹500. دير سان اپيل رڳو معقول سبب تي مڃي ويندي آهي (دفعو 358(5)، 362(5)).',
        ]),
        ('پهريان ٽيڪس ڀريو، ۽ معافي جي درخواست', [
            'پهرين اپيل تڏهن ئي مڃي ويندي آهي جڏهن پنهنجي ريٽرن جي آمدني تي ٽيڪس ڀريو ويو هجي (دفعو 358(6)(a))؛ ريٽرن نه هجي ته واجب اڳواٽ ٽيڪس جيتري رقم، جنهن کان ڪمشنر (اپيل) ڇوٽ ڏئي سگهي ٿو (دفعو 358(7)).',
            'دفعي 440 هيٺ اپيل بدران ڏنڊ جي معافي گهري سگهجي ٿي (فنانس ايڪٽ، 2026 دفعو 440 بدليو آهي). نامنظور ٿيڻ تي درخواست کان نامنظوري تائين جا ڏينهن ٽيهن ڏينهن ۾ نه ڳڻيا ويندا (دفعو 358(4))؛ منظور ٿيڻ تي اپيل نٿي ٿي سگهي. هي فيصلو چارٽرڊ اڪائونٽنٽ سان ڪريو.',
        ]),
        ('درستگي يا اپيل؟', [
            'درستگي (rectification) (دفعو 287، پراڻو 154) رڪارڊ تي صاف غلطي ٺيڪ ڪري ٿي، جيئن ڇٽل TDS ڪريڊٽ. ڪا فيس ناهي؛ حڪم جي مالي سال جي پڇاڙي کان چار سال تائين گهري سگهجي ٿي (دفعو 287(8)).',
            'اپيل اختلاف لاءِ آهي. اسان جي سمجهه ۾ درستگي گهرڻ سان اپيل جو وقت نٿو رڪجي، تنهنڪري ضرورت هجي ته وقت تي اپيل به ڪريو.',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'حڪم',
    'Where does the appeal go?':
        'اپيل ڪٿي ويندي؟',
    'Commissioner (Appeals)':
        'ڪمشنر (اپيل)',
    'Appellate Tribunal':
        'اپيليٽ ٽربيونل',
    'A first appeal against an Assessing Officer’s order goes to the Commissioner (Appeals) or the Joint Commissioner (Appeals). An appeal against their order goes to the Appellate Tribunal.':
        'اسيسنگ آفيسر جي حڪم خلاف پهرين اپيل ڪمشنر (اپيل) يا جوائنٽ ڪمشنر (اپيل) وٽ ويندي آهي. انهن جي حڪم خلاف اپيل اپيليٽ ٽربيونل وٽ ويندي آهي.',
    'What is the order?':
        'حڪم ڪهڙي قسم جو آهي؟',
    'Assessment or reassessment':
        'ٽيڪس جو تعين يا ٻيهر تعين',
    'Penalty order':
        'ڏنڊ جو حڪم',
    'Intimation that changed your return':
        'اطلاع جنهن توهان جو ريٽرن بدليو',
    'Rectification order':
        'درستگي (rectification) جو حڪم',
    'TDS or TCS order':
        'TDS يا TCS جو حڪم',
    'Other order':
        'ٻيو ڪو حڪم',
    'Used for an appeal to the Commissioner (Appeals)':
        'ڪمشنر (اپيل) وٽ اپيل لاءِ',
    'Date you received it':
        'توهان کي ملڻ جي تاريخ',
    'For an assessment or penalty, the date the notice of demand reached you; for any other order, the date the order reached you':
        'تعين يا ڏنڊ لاءِ، مطالبي جو نوٽيس (notice of demand) ملڻ جي تاريخ؛ ٻئي حڪم لاءِ، حڪم ملڻ جي تاريخ',
    'Check as on':
        'هن تاريخ تي جانچيو',
    'Blank is today':
        'خالي ڇڏيو ته اڄ جي تاريخ',
    'Fee':
        'فيس',
    'Total income in the order':
        'حڪم ۾ ڪل آمدني',
    'As the Assessing Officer worked it out. Leave blank if the appeal is not about total income':
        'جيئن اسيسنگ آفيسر ڪڍي. اپيل ڪل آمدني بابت نه هجي ته خالي ڇڏيو',
    'Tax to pay before a first appeal':
        'پهرين اپيل کان اڳ ڀرڻ وارو ٽيڪس',
    'Did you file a return for that year?':
        'ڇا توهان ان سال جو ريٽرن ڀريو هو؟',
    'Tax due on the income in your return':
        'توهان جي ريٽرن جي آمدني تي ٺهندڙ ٽيڪس',
    'Tax on the income you returned, before TDS and other payments':
        'توهان جي ٻڌايل آمدني تي ٽيڪس، TDS ۽ ٻين ادائگين کان اڳ',
    'Tax already paid for that year':
        'ان سال جو اڳ ۾ ڀريل ٽيڪس',
    'TDS, TCS, advance tax and self-assessment tax':
        'TDS، TCS، اڳواٽ ٽيڪس ۽ سيلف اسيسمينٽ ٽيڪس',
    'Waiver application (section 440)':
        'معافي جي درخواست (دفعو 440)',
    'Date you applied for the waiver':
        'معافي لاءِ درخواست جي تاريخ',
    'Date the rejection reached you':
        'نامنظوري ملڻ جي تاريخ',
    'Blank if there is no decision yet':
        'اڃا فيصلو نه ٿيو هجي ته خالي ڇڏيو',
    'Only if you applied to the Assessing Officer for a waiver of penalty':
        'رڳو تڏهن، جڏهن توهان اسيسنگ آفيسر کان ڏنڊ جي معافي گهري هجي',
    'Your appeal':
        'توهان جي اپيل',
    'Enter the date you received the order.':
        'حڪم ملڻ جي تاريخ وجهو.',
    'Check the dates.':
        'تاريخون جانچيو.',
    'Enter the date you applied for the waiver as well.':
        'معافي جي درخواست جي تاريخ به وجهو.',
    'Check the dates: the waiver application comes after the order, and the rejection after the application.':
        'تاريخون جانچيو: معافي جي درخواست حڪم کان پوءِ اچي ٿي، ۽ نامنظوري درخواست کان پوءِ.',
    'Amounts can’t be below zero.':
        'رقمون صفر کان گهٽ نٿيون ٿي سگهن.',
    'Appeal not about total income':
        'اپيل ڪل آمدني بابت ناهي',
    'Your waiver application was made after the thirty days had ended, so it leaves no time out.':
        'توهان جي معافي جي درخواست ٽيهه ڏينهن پورا ٿيڻ کان پوءِ ڏني وئي، تنهنڪري ڪو وقت نٿو ڇٽي.',
    'A waiver application under section 440 pauses the time only for an assessment or penalty order, so the dates you gave for it are not used.':
        'دفعي 440 جي معافي جي درخواست رڳو تعين يا ڏنڊ جي حڪم تي وقت روڪي ٿي، تنهنڪري ان جون تاريخون هتي نه ورتيون ويون.',
    'Time paused while your waiver application is pending':
        'معافي جي درخواست زير غور آهي، تيستائين وقت رڪيل آهي',
    'If it is rejected, the days left start again the day after the rejection reaches you (section 358(4)).':
        'جيڪڏهن درخواست نامنظور ٿي ته باقي ڏينهن نامنظوري ملڻ جي ٻئي ڏينهن کان وري ڳڻيا ويندا (دفعو 358(4)).',
    'File Form 35 / 99 with the Commissioner (Appeals) on the e-filing portal.':
        'اي فائلنگ پورٽل تي ڪمشنر (اپيل) وٽ Form 35 / 99 ڀريو.',
    'File Form 36 / 115 with the Appellate Tribunal.':
        'اپيليٽ ٽربيونل وٽ Form 36 / 115 ڀريو.',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 358(5)).':
        'دير معاف ڪرڻ جي درخواست سان توهان اڃا به اپيل ڪري سگهو ٿا. اها رڳو معقول سبب هجڻ تي مڃي ويندي آهي (دفعو 358(5)).',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 362(5)).':
        'دير معاف ڪرڻ جي درخواست سان توهان اڃا به اپيل ڪري سگهو ٿا. اها رڳو معقول سبب هجڻ تي مڃي ويندي آهي (دفعو 362(5)).',
    'Appeal to':
        'اپيل ڪنهن وٽ',
    'Form':
        'فارم',
    'Time limit':
        'مدت',
    '30 days, section 358(3)':
        '30 ڏينهن، دفعو 358(3)',
    'Two months, section 362(3)':
        'ٻه مهينا، دفعو 362(3)',
    'Days left once the rejection reaches you':
        'نامنظوري ملڻ کان پوءِ باقي ڏينهن',
    'Last date':
        'آخري تاريخ',
    'Days left':
        'باقي ڏينهن',
    'Days late':
        'دير جا ڏينهن',
    'Waiver application days left out (section 358(4))':
        'معافي جي درخواست جا نه ڳڻيل ڏينهن (دفعو 358(4))',
    'Last date to apply for a waiver (section 440(2))':
        'معافي جي درخواست جي آخري تاريخ (دفعو 440(2))',
    'Appeal fee':
        'اپيل جي فيس',
    'Pay before filing (section 358(6))':
        'اپيل کان اڳ ڀريو (دفعو 358(6))',
    'Advance tax due':
        'واجب اڳواٽ ٽيڪس',
    'Rectification open until (section 287(8))':
        'درستگي هن تاريخ تائين کليل (دفعو 287(8))',
    'Form 35 / 99':
        'فارم 35 / 99',
    'Form 36 / 115':
        'فارم 36 / 115',
    'As you entered':
        'جيئن توهان وڌو',
    'Less tax already paid':
        'گهٽايو: اڳ ۾ ڀريل ٽيڪس',
    'TDS, TCS, advance and self-assessment tax':
        'TDS، TCS، اڳواٽ ۽ سيلف اسيسمينٽ ٽيڪس',
    'Pay before filing':
        'اپيل کان اڳ ڀريو',
    'Not less than zero':
        'صفر کان گهٽ نه',
    'You filed no return, so pay an amount equal to the advance tax you owed for that year before you appeal, or ask the Commissioner (Appeals) to excuse it (section 358(7)).':
        'توهان ريٽرن نه ڀريو، تنهنڪري اپيل کان اڳ ان سال جي واجب اڳواٽ ٽيڪس جيتري رقم ڀريو، يا ڪمشنر (اپيل) کان ان جي ڇوٽ گهرو (دفعو 358(7)).',
    'Rectification is for a mistake apparent from the record, and the four years run from the end of the financial year in which the order was passed: the date above takes it as the year you received it.':
        'درستگي رڪارڊ تي صاف نظر ايندڙ غلطي لاءِ آهي، ۽ چار سال ان مالي سال جي پڇاڙي کان ڳڻيا ويندا آهن جنهن ۾ حڪم جاري ٿيو: مٿين تاريخ ان کي اهو سال مڃي ٿي جنهن ۾ حڪم توهان کي مليو.',
    'The thirty days or two months are counted from the day after the order reached you. If the last day is a Sunday or holiday, file before it.':
        'ٽيهه ڏينهن يا ٻه مهينا حڪم ملڻ جي ٻئي ڏينهن کان ڳڻيا ويا آهن. آخري ڏينهن آچر يا موڪل هجي ته ان کان اڳ اپيل ڪريو.',
    'Before you file':
        'اپيل کان اڳ',
    'Keep the order, the notice of demand and the date each reached you.':
        'حڪم، مطالبي جو نوٽيس ۽ هر هڪ جي ملڻ جي تاريخ سنڀالي رکو.',
    'Pay the tax on your own return first, and keep the challan.':
        'پهريان پنهنجي ريٽرن جو ٽيڪس ڀريو، ۽ چالان رکو.',
    'Keep the order of the Commissioner (Appeals) and your Form 35 / 99 appeal.':
        'ڪمشنر (اپيل) جو حڪم ۽ پنهنجي Form 35 / 99 واري اپيل رکو.',
    'Write the grounds of appeal: each point you disagree with, one per line.':
        'اپيل جا بنياد (grounds of appeal) لکو: جنهن ڳالهه سان اختلاف آهي، هر هڪ الڳ سٽ ۾.',
    'Value':
        'قدر',
    'Notice explainer':
        'نوٽيس سمجهو',
    'Revised return checker':
        'ترميم ٿيل ريٽرن جانچ',
    'Intimation checker':
        'اطلاع (intimation) جانچ',
}

P = [
    ('^Last date to appeal: (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'اپيل جي آخري تاريخ: $1$2$3'),
    ('^The time to appeal ended on (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'اپيل جو وقت $1$2$3 تي ختم ٿي ويو'),
    ('^(\\d+) days?$',
     '$1 ڏينهن'),
    ('^Total income up to (−?₹[\\d,.]+)$',
     'ڪل آمدني $1 تائين'),
    ('^Total income over (−?₹[\\d,.]+)$',
     'ڪل آمدني $1 کان وڌيڪ'),
    ('^(1%) of the total income, capped at (−?₹[\\d,.]+)$',
     'ڪل آمدني جو $1، وڌ ۾ وڌ $2'),
    ('^(1%) of the total income, rounded up to the rupee$',
     'ڪل آمدني جو $1، ايندڙ پوري روپئي تائين'),
    ('^A stay of demand asked of the Tribunal costs (−?₹[\\d,.]+) more \\(section 362\\(8\\)\\)\\. Section 358\\(6\\) asks for the tax on your own return to be paid before an appeal: you met it at the first appeal\\.$',
     'ٽربيونل کان مطالبي تي روڪ (stay of demand) گهرڻ جي فيس $1 وڌيڪ آهي (دفعو 362(8)). دفعي 358(6) هيٺ اپيل کان اڳ پنهنجي ريٽرن جو ٽيڪس ڀرڻو پوي ٿو: اهو پهرين اپيل ۾ ٿي چڪو هو.'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 35 / 99 on the e-filing portal\\.$',
     '$1 فيس ڀريو ۽ اي فائلنگ پورٽل تي Form 35 / 99 ڀريو.'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 36 / 115 with the Tribunal\\.$',
     '$1 فيس ڀريو ۽ ٽربيونل وٽ Form 36 / 115 ڀريو.'),
    ('^(Appeal to|Form|Time limit|Days left once the rejection reaches you|Last date|Days left|Days late|Waiver application days left out \\(section 358\\(4\\)\\)|Last date to apply for a waiver \\(section 440\\(2\\)\\)|Appeal fee|Pay before filing \\(section 358\\(6\\)\\)|Rectification open until \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
# ---- BEGIN round-64 tax-time-limits-checker (the "What next" label to the tax time limits checker)
E.update({"Is the notice in time?": 'ڇا نوٽيس وقت تي آيو؟'})
# ---- END round-64 tax-time-limits-checker
