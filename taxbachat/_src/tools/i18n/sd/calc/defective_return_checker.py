"""sd page sd/defective-return-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/defective_return.py (the form) and static/t/defective-return.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='نقص واري ريٽرن (defective return) جانچ',
    title='نقص واري ريٽرن جانچ: دفعو 263(7) ۽ قاعدو 166، ان کي ڪيئن درست ڪجي' + " | " + C.SITE_NAME,
    desc='قاعدي 166 جي چئن نقصن مان ڪهڙو توهان جي ريٽرن تي لاڳو آهي، ان کي ڪيئن درست ڪجي، نوٽيس جي جواب لاءِ 15 ڏينهن ۽ ناقابل قبول ريٽرن جو مطلب.',
    blurb='نقص واري ريٽرن جو نوٽيس مليو؟ ڏسو ته چئن شرطن مان ڪهڙي لاڳو آهي، ان کي ڪيئن درست ڪجي ۽ ڪهڙي تاريخ تائين.',
    h1='نقص واري ريٽرن (defective return) جانچ',
    lede='نوٽيس آيو آهي ته توهان جي انڪم ٽيڪس ريٽرن ۾ نقص آهي، يا ان کان بچڻ چاهيو ٿا؟ ڪجهه سوالن جا جواب ڏيو. توهان کي نظر ايندو ته قاعدي 166 جي ڪهڙي شرط لاڳو آهي، ان کي ڪيئن درست ڪجي، نوٽيس جي جواب جي آخري تاريخ، ۽ درست نه ڪرڻ تي ڇا ٿيندو آهي.',
    small='پندرهن ڏينهن نوٽيس جي تاريخ جي ٻئي ڏينهن کان ڳڻيا ويندا آهن، ۽ موڪل تي ايندڙ آخري ڏينهن اڳتي نه ڪيو ويندو آهي. توهان جي تاريخ نوٽيس ئي طئي ڪري ٿو. هي رهنمائي آهي، توهان جي ريٽرن تي فيصلو نه. ' + SHORT,
    secs=[
        ('قاعدي 166 جون چار شرطون', [
            'انڪم ٽيڪس قاعدن، 2026 جي قاعدي 166(1) مطابق ريٽرن ۾ نقص تڏهن آهي جڏهن: (a) توهان تي لاڳو ڪو حصو، شيڊول يا ڪالم خالي هجي، جنهن ۾ هر مد جي آمدني، ڪل مجموعي آمدني ۽ ڪل آمدني شامل آهي؛ (b) کاتن جو ٽيڪس آڊٽ ضروري هجي (دفعو 63، پراڻو 44AB) پر آڊٽ رپورٽ ريٽرن کان اڳ داخل نه ٿي هجي؛ (c) اپڊيٽڊ ريٽرن (دفعو 263(6)) ۾ دفعي 267 تحت ڀريل ٽيڪس جو تفصيل نه هجي؛ (d) اڳتي آندل MAT يا AMT ڪريڊٽ توهان جي پوئين ريٽرن ۾ اڳتي کنيل ۽ منظور ڪريڊٽ سان نه ملي.',
            'مرڪزي سڌو ٽيڪس بورڊ ڪجهه ماڻهن لاءِ ڪا شرط هٽائي يا بدلائي سگهي ٿو (قاعدو 166(2)). هي صفحو اهڙيون اطلاعون نٿو جانچي.',
        ]),
        ('دفعو 263(7) ڇا ٿو چوي', [
            'اسيسنگ آفيسر نقص ٻڌائي ان کي درست ڪرڻ لاءِ نوٽيس جي تاريخ کان پندرهن ڏينهن ڏئي سگهي ٿو، ۽ درخواست تي وڌيڪ وقت (دفعو 263(7)(a)، پراڻو 139(9)). وقت تي درست نه ٿئي ته ريٽرن ناقابل قبول مڃي ويندي آهي، ڄڻ ڀري ئي ناهي (دفعو 263(7)(b)). اسان جي سمجهه ۾ تڏهن دير سان يا نه ڀريل ريٽرن جو وياج (دفعو 423، پراڻو 234A) لڳي سگهي ٿو ۽ ان ريٽرن جو نقصان اڳتي نٿو کڻي سگهجي (دفعو 121، پراڻو 80).',
            'دير سان پر اسيسمينٽ کان اڳ درست ڪريو ته آفيسر دير معاف ڪري ريٽرن کي صحيح مڃي سگهي ٿو (دفعو 263(7)(c)). پورٽل جي e-Proceedings FAQ ۾ نوٽيس ملڻ کان 15 ڏينهن لکيل آهي؛ نوٽيس واري تاريخ مڃيو ۽ جلد جواب ڏيو.',
        ]),
    ],
)

W = {}

E = {
    'Your return':
        'توهان جي ريٽرن',
    'Which return is it?':
        'هي ڪهڙي ريٽرن آهي؟',
    'Original, late or revised':
        'اصل، دير سان ڀريل يا ترميم ٿيل',
    'Updated return':
        'اپڊيٽڊ ريٽرن',
    'An updated return is the one filed with extra tax under section 263(6) (old 139(8A))':
        'اپڊيٽڊ ريٽرن اها آهي جيڪا اضافي ٽيڪس سان دفعي 263(6) (پراڻو 139(8A)) تحت ڀري ويندي آهي',
    'Is any part of the return that applies to you left blank?':
        'ڇا ريٽرن جو ڪو حصو، جيڪو توهان تي لاڳو آهي، خالي رهجي ويو آهي؟',
    'Not sure':
        'پڪ ناهي',
    'A schedule, part, statement or column, including income under each head, gross total income and total income':
        'ڪو شيڊول، حصو، گوشوارو يا ڪالم، جنهن ۾ هر مد جي آمدني، ڪل مجموعي آمدني ۽ ڪل آمدني شامل آهن',
    'Audit, tax paid and MAT credit':
        'آڊٽ، ڀريل ٽيڪس ۽ MAT ڪريڊٽ',
    'Do your accounts need a tax audit under section 63?':
        'ڇا توهان جي کاتن جو دفعي 63 تحت ٽيڪس آڊٽ ضروري آهي؟',
    'Old section 44AB':
        'پراڻو دفعو 44AB',
    'Was the audit report filed before the return?':
        'ڇا آڊٽ رپورٽ ريٽرن کان اڳ داخل ٿي هئي؟',
    'Only if your accounts are audited':
        'صرف جيڪڏهن توهان جي کاتن جو آڊٽ ٿئي ٿو',
    'Are the details of the tax you paid filled in?':
        'ڇا توهان جي ڀريل ٽيڪس جو تفصيل ريٽرن ۾ ڀريل آهي؟',
    'Only for an updated return: the tax, interest, fee and extra tax paid under section 267 (old 140B)':
        'صرف اپڊيٽڊ ريٽرن لاءِ: دفعي 267 (پراڻو 140B) تحت ڀريل ٽيڪس، وياج، فيس ۽ اضافي ٽيڪس',
    'Do you claim MAT or AMT credit brought forward?':
        'ڇا توهان پوين سالن جو MAT يا AMT ڪريڊٽ وٺي رهيا آهيو؟',
    'Minimum alternate tax or alternate minimum tax paid in earlier years':
        'پوين سالن ۾ ڀريل گهٽ ۾ گهٽ متبادل ٽيڪس (MAT) يا متبادل گهٽ ۾ گهٽ ٽيڪس (AMT)',
    'Does it match the credit carried forward in your latest return, as allowed?':
        'ڇا اهو توهان جي پوئين ريٽرن ۾ اڳتي کنيل ۽ منظور ڪريڊٽ سان ملي ٿو؟',
    'Only if you claim MAT or AMT credit':
        'صرف جيڪڏهن توهان MAT يا AMT ڪريڊٽ وٺي رهيا آهيو',
    'The defect notice':
        'نقص جو نوٽيس',
    'Date of the defect notice':
        'نقص جي نوٽيس جي تاريخ',
    'Blank if you have not had one':
        'نوٽيس نه آيو هجي ته خالي ڇڏيو',
    'Check as on':
        'هن تاريخ تي جانچيو',
    'Blank is today':
        'خالي ڇڏيو ته اڄ جي تاريخ',
    'Answer the questions to see the result.':
        'نتيجو ڏسڻ لاءِ سوالن جا جواب ڏيو.',
    'Check the dates.':
        'تاريخون جانچيو.',
    'Parts left blank (rule 166(1)(a))':
        'خالي حصا (قاعدو 166(1)(a))',
    'Audit report after the return (rule 166(1)(b))':
        'ريٽرن کان پوءِ آڊٽ رپورٽ (قاعدو 166(1)(b))',
    'Updated return without tax paid details (rule 166(1)(c))':
        'ڀريل ٽيڪس جي تفصيل کان سواءِ اپڊيٽڊ ريٽرن (قاعدو 166(1)(c))',
    'MAT or AMT credit not matching (rule 166(1)(d))':
        'MAT يا AMT ڪريڊٽ نٿو ملي (قاعدو 166(1)(d))',
    'Parts of the return left blank':
        'ريٽرن جا خالي رهيل حصا',
    'Audit report not filed before the return':
        'آڊٽ رپورٽ ريٽرن کان اڳ داخل نه ٿي',
    'Tax paid details missing in the updated return':
        'اپڊيٽڊ ريٽرن ۾ ڀريل ٽيڪس جو تفصيل ناهي',
    'MAT or AMT credit does not match':
        'MAT يا AMT ڪريڊٽ نٿو ملي',
    'Fill in every schedule, part and column the form shows for your income, including income under each head, gross total income and total income. Then upload the corrected return.':
        'فارم ۾ توهان جي آمدني لاءِ ڏيکاريل هر شيڊول، حصو ۽ ڪالم ڀريو، هر مد جي آمدني، ڪل مجموعي آمدني ۽ ڪل آمدني سميت. پوءِ درست ڪيل ريٽرن اپلوڊ ڪريو.',
    'Have your chartered accountant file the tax audit report on the portal first. Then upload the corrected return, so that it comes after the report.':
        'پهرين پنهنجي چارٽرڊ اڪائونٽنٽ کان پورٽل تي ٽيڪس آڊٽ رپورٽ داخل ڪرايو. پوءِ درست ڪيل ريٽرن اپلوڊ ڪريو، ته جيئن اها رپورٽ کان پوءِ اچي.',
    'Enter each challan for the tax, interest, fee and extra tax on the updated return. They must be paid before the updated return is filed (section 267(1)).':
        'اپڊيٽڊ ريٽرن ۾ ٽيڪس، وياج، فيس ۽ اضافي ٽيڪس جو هر چالان درج ڪريو. اهي اپڊيٽڊ ريٽرن ڀرڻ کان اڳ ئي ادا ڪرڻا پوندا آهن (دفعو 267(1)).',
    'Claim only the credit carried forward in your latest return, as allowed to you after any change the department made, and correct the figure.':
        'صرف اهو ڪريڊٽ وٺو جيڪو توهان جي پوئين ريٽرن ۾ اڳتي کنيو ويو ۽ کاتي جي ڪنهن تبديلي کان پوءِ منظور آهي، ۽ رقم درست ڪريو.',
    'Not sure: go through each schedule the form shows for your income, and check that gross total income and total income are filled in.':
        'پڪ ناهي: فارم ۾ توهان جي آمدني لاءِ ڏيکاريل هر شيڊول ڏسو، ۽ جانچيو ته ڪل مجموعي آمدني ۽ ڪل آمدني ڀريل آهن.',
    'Not sure: compare the credit you claim with the credit carried forward in your latest return, after any change the department made to it.':
        'پڪ ناهي: جيڪو ڪريڊٽ توهان وٺي رهيا آهيو، ان کي پوئين ريٽرن ۾ اڳتي کنيل ڪريڊٽ سان ملايو، کاتي جي ڪنهن تبديلي کان پوءِ.',
    'Applies':
        'لاڳو آهي',
    'Does not apply':
        'لاڳو ناهي',
    'Not relevant':
        'لاڳاپيل ناهي',
    'Last date to fix (15 days, section 263(7)(a))':
        'درست ڪرڻ جي آخري تاريخ (15 ڏينهن، دفعو 263(7)(a))',
    'Days left':
        'باقي ڏينهن',
    'Days late':
        'دير جا ڏينهن',
    'If not fixed in time':
        'وقت تي درست نه ٿئي ته',
    'Invalid return':
        'ناقابل قبول ريٽرن',
    'Fix it now with a revised return if that is still open, or within fifteen days of a defect notice (section 263(7)(a)).':
        'جيڪڏهن ترميم ٿيل ريٽرن جو وقت اڃا کليل آهي ته هاڻي ئي ان سان درست ڪريو، يا نقص جو نوٽيس اچڻ تي پندرهن ڏينهن اندر (دفعو 263(7)(a)).',
    'Only the four conditions of rule 166(1) make a return defective. Check the ones marked below.':
        'ريٽرن ۾ نقص صرف قاعدي 166(1) جي چئن شرطن سان ٿيندو آهي. هيٺ نشان وارا جانچيو.',
    'If a notice still came, read the defect it lists and check that part of the return: rule 166(1) has only these four conditions.':
        'تڏهن به نوٽيس آيو هجي ته ان ۾ لکيل نقص پڙهو ۽ ريٽرن جو اهو حصو جانچيو: قاعدي 166(1) ۾ صرف اهي چار شرطون آهن.',
    'If the defect is not fixed in time, the return is treated as invalid, as if you had not filed it (section 263(7)(b)). As we read the Act, interest for a late or missing return can then run (section 423), and a loss in that return cannot be carried forward (section 121).':
        'وقت تي نقص درست نه ٿئي ته ريٽرن ناقابل قبول مڃي ويندي آهي، ڄڻ توهان ڀري ئي ناهي (دفعو 263(7)(b)). اسان جي سمجهه ۾ تڏهن دير سان يا نه ڀريل ريٽرن جو وياج لڳي سگهي ٿو (دفعو 423)، ۽ ان ريٽرن جو نقصان اڳتي نٿو کڻي سگهجي (دفعو 121).',
    'Fixed after the fifteen days but before the assessment is made, the Assessing Officer may excuse the delay (section 263(7)(c)).':
        'پندرهن ڏينهن کان پوءِ پر اسيسمينٽ کان اڳ درست ڪيو ته اسيسنگ آفيسر دير معاف ڪري سگهي ٿو (دفعو 263(7)(c)).',
    'The fifteen days are counted from the day after the date of the notice. The portal’s FAQ counts them from the day you receive it: go by the date in your notice, and ask for more time before it ends if you need it.':
        'پندرهن ڏينهن نوٽيس جي تاريخ جي ٻئي ڏينهن کان ڳڻيا ويا آهن. پورٽل جو FAQ انهن کي نوٽيس ملڻ واري ڏينهن کان ڳڻي ٿو: پنهنجي نوٽيس جي تاريخ مڃيو، ۽ ضرورت هجي ته وقت ختم ٿيڻ کان اڳ وڌيڪ وقت گهرو.',
    'The Board can notify people for whom a condition does not apply or applies with changes (rule 166(2)). This page does not check such notifications.':
        'بورڊ ڪجهه ماڻهن لاءِ ڪا شرط هٽائي يا بدلائي سگهي ٿو (قاعدو 166(2)). هي صفحو اهڙيون اطلاعون نٿو جانچي.',
    'How to answer the notice':
        'نوٽيس جو جواب ڪيئن ڏجي',
    'On the e-filing portal: Pending Actions, then e-Proceedings, then View Notice.':
        'اي فائلنگ پورٽل تي: Pending Actions، پوءِ e-Proceedings، پوءِ View Notice.',
    'Choose Agree and upload the corrected return, or Disagree and write why the return is not defective.':
        'Agree چونڊي درست ڪيل ريٽرن اپلوڊ ڪريو، يا Disagree چونڊي لکو ته ريٽرن ۾ نقص ڇو ناهي.',
    'Keep the Transaction ID, and e-verify the corrected return.':
        'Transaction ID سنڀالي رکو، ۽ درست ڪيل ريٽرن جي اي ويريفڪيشن ڪريو.',
    'Value':
        'قدر',
    'Notice explainer':
        'نوٽيس سمجهو',
    'Revised return checker':
        'ترميم ٿيل ريٽرن جانچ',
    'Tax audit checker':
        'ٽيڪس آڊٽ جانچ',
}

P = [
    ('^Your return looks (<em>|)defective(</em>|)$',
     'توهان جي ريٽرن ۾ $1نقص$2 لڳي ٿو'),
    ('^Your return looks (<em>|)defective(</em>|) on (\\d+) counts$',
     'توهان جي ريٽرن ۾ $3 هنڌن تي $1نقص$2 لڳي ٿو'),
    ('^Check the parts you are (<em>|)not sure(</em>|) of$',
     'جن حصن بابت $1پڪ ناهي$2، انهن کي جانچيو'),
    ('^None of the four conditions (<em>|)applies(</em>|)$',
     'چئن مان ڪا به شرط $1لاڳو ناهي$2'),
    ('^Fix it by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): answer the notice on the e-filing portal with a corrected return\\.$',
     '$1 تائين درست ڪريو: اي فائلنگ پورٽل تي درست ڪيل ريٽرن سان نوٽيس جو جواب ڏيو.'),
    ('^The fifteen days ended on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. Fix it anyway: before the assessment, the Assessing Officer may still treat the return as valid \\(section 263\\(7\\)\\(c\\)\\)\\.$',
     'پندرهن ڏينهن $1 تي ختم ٿي ويا. تڏهن به درست ڪريو: اسيسمينٽ کان اڳ اسيسنگ آفيسر ريٽرن کي صحيح مڃي سگهي ٿو (دفعو 263(7)(c)).'),
    ('^(\\d+) days?$',
     '$1 ڏينهن'),
    ('^(Parts left blank \\(rule 166\\(1\\)\\(a\\)\\)|Audit report after the return \\(rule 166\\(1\\)\\(b\\)\\)|Updated return without tax paid details \\(rule 166\\(1\\)\\(c\\)\\)|MAT or AMT credit not matching \\(rule 166\\(1\\)\\(d\\)\\)|Date of the defect notice|Last date to fix \\(15 days, section 263\\(7\\)\\(a\\)\\)|Days left|Days late|If not fixed in time): (.+)$',
     '$1: $2'),
]
