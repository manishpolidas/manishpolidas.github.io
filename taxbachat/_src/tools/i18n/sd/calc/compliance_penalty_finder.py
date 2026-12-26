"""sd page sd/compliance-penalty-finder/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/compliance_penalty.py (the form) and static/t/compliance-penalty.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='تعميل ڏنڊ ڳوليندڙ',
    title='ڇُٽل فائلنگ تي انڪم ٽيڪس فيس ۽ ڏنڊ: رقم ۽ وڌ ۾ وڌ حد' + " | " + C.SITE_NAME,
    desc='ريٽرن، TDS اسٽيٽمينٽ، ٽيڪس آڊٽ، SFT يا نوٽيس ڇُٽي ويو؟ انڪم ٽيڪس ايڪٽ، 2025 تحت فيس يا ڏنڊ، ان جي وڌ ۾ وڌ حد ۽ دفعو.',
    blurb='ريٽرن، TDS اسٽيٽمينٽ، ٽيڪس آڊٽ يا نوٽيس ڇُٽي ويو؟ فيس يا ڏنڊ، ۽ اهو وڌ ۾ وڌ ڪيترو ٿي سگهي ٿو.',
    h1='تعميل ڏنڊ ڳوليندڙ',
    lede='چونڊيو ته ڇا ڇُٽو ۽ ڪيتري دير ٿي. توهان ڏسندا ته اها فيس آهي يا ڏنڊ، رقم، وڌ ۾ وڌ حد ۽ دفعو. جتي ٻيو ڪيلڪيوليٽر پورو حساب ڪري ٿو، اتي ان جي لنڪ ملندي.',
    small='ٽيڪس آڊٽ ۽ دفعي 172 رپورٽ جي فيس ۾ 30 ڏينهن تائين جي دير کي “هڪ مهيني تائين” سمجهيو ويو آهي. هي قانون جون رقمون ڏيکاري ٿو؛ ڪجهه ڏنڊن ۾ آفيسر گهٽ لڳائي سگهي ٿو، يا معقول سبب هجي ته ڪجهه به نه. ' + SHORT,
    secs=[
        ('فيس ۽ ڏنڊ هڪ نظر ۾', [
            'دير سان ريٽرن: ڪل آمدني ₹5,00,000 تائين هجي ته فيس ₹1,000، نه ته ₹5,000 (دفعو 428(a)، پراڻو 234F)؛ نَوَ مهينن کان پوءِ ترميم ٿيل ريٽرن تي به اها ئي فيس (دفعو 428(b)). دير سان TDS يا TCS اسٽيٽمينٽ: روزانو ₹200، اسٽيٽمينٽ جي TDS تائين (دفعو 427(1)، پراڻو 234E)؛ هڪ مهيني کان وڌيڪ دير تي ₹10,000 کان ₹1,00,000 تائين ڏنڊ به (دفعو 461).',
            'ٽيڪس آڊٽ رپورٽ: هڪ مهيني تائين دير تي ₹75,000، پوءِ ₹1,50,000 (دفعو 428(c)، پراڻو 271B). دفعي 172 رپورٽ: ₹50,000 ۽ ₹1,00,000 (دفعو 428(d)). SFT: روزانو ₹200، وڌ ۾ وڌ ₹1,00,000 (دفعو 427(3))؛ نوٽيس کان پوءِ به نه ڀريو ته روزانو ₹1,000، وڌ ۾ وڌ ₹1,00,000 (دفعو 454).',
            'آڌار-PAN دير سان ڳنڍڻ: ₹1,000 (دفعو 430، قاعدو 158(10)). حساب جا ڪتاب نه رکڻ: ₹25,000 (دفعو 441). دفعي 268(1) جي نوٽيس جو جواب نه ڏيڻ: هر ڪوتاهي تي ₹10,000 (دفعو 465(1)(d)). TDS نه ڪٽڻ: ان ٽيڪس برابر (دفعو 448). حد کان وڌيڪ نقد ليڻ ڏيڻ: ان رقم برابر (دفعو 450، 451، 453). گهٽ آمدني ڏيکارڻ: ان تي ٽيڪس جو 50%، غلط معلومات تي 200% (دفعو 439).',
        ]),
        ('فيس يا ڏنڊ؟', [
            'فيس (دفعا 427 کان 430) دير ٿيندي ئي قانون سان لاڳو ٿئي ٿي ۽ فائل ڪرڻ کان اڳ ڀرڻي پوي ٿي. دفعي 470 جي معقول سبب واري رعايت ڏنڊن لاءِ آهي، فيس لاءِ نه، ائين اسين ايڪٽ پڙهي سمجهون ٿا. ڏنڊ ٻڌڻي کان پوءِ حڪم سان لڳي ٿو (دفعو 471). فنانس ايڪٽ، 2026 ٽيڪس آڊٽ، دفعي 172 رپورٽ ۽ دير سان SFT جا پراڻا ڏنڊ ٽيڪس سال 2026-27 کان مقرر فيس بڻائي ڇڏيا.',
        ]),
    ],
)

W = {}

E = {
    'What happened':
        'ڇا ٿيو',
    'What did you miss?':
        'ڇا ڇُٽي ويو؟',
    'Income tax return filed after the due date':
        'مقرر تاريخ کان پوءِ انڪم ٽيڪس ريٽرن ڀريو',
    'Revised return filed more than nine months after the tax year':
        'ٽيڪس سال کان نَوَ مهينن کان وڌيڪ پوءِ ترميم ٿيل ريٽرن',
    'TDS or TCS statement filed late':
        'TDS يا TCS اسٽيٽمينٽ دير سان ڀريو',
    'TDS not deducted or not paid':
        'TDS نه ڪٽيو يا جمع نه ڪيو',
    'Tax audit report late or not filed':
        'ٽيڪس آڊٽ رپورٽ دير سان يا نه ڀري',
    'Section 172 accountant’s report late (transfer pricing)':
        'دفعي 172 جي اڪائونٽنٽ رپورٽ دير سان (ٽرانسفر پرائسنگ)',
    'Statement of financial transactions (SFT) filed late':
        'مالي ليڻ ڏيڻ جو اسٽيٽمينٽ (SFT) دير سان ڀريو',
    'SFT still not filed after a notice':
        'نوٽيس کان پوءِ به SFT نه ڀريو',
    'Aadhaar not linked to PAN in time':
        'آڌار وقت تي PAN سان نه ڳنڍيو',
    'Books of account not kept':
        'حساب جا ڪتاب نه رکيا',
    'Notice under section 268(1) not answered':
        'دفعي 268(1) جي نوٽيس جو جواب نه ڏنو',
    'Cash loan, receipt or repayment over the limit':
        'حد کان وڌيڪ نقد قرض، وصولي يا واپسي',
    'Income under-reported in the return':
        'ريٽرن ۾ آمدني گهٽ ڏيکاري',
    'Days late':
        'دير جا ڏينهن',
    'For the tax audit report, the section 172 report and the SFT: days from the due date (or from the end of the time in the notice) to the day you file':
        'ٽيڪس آڊٽ رپورٽ، دفعي 172 رپورٽ ۽ SFT لاءِ: مقرر تاريخ کان (يا نوٽيس جي مدت ختم ٿيڻ کان) فائل ڪرڻ واري ڏينهن تائين ڏينهن',
    'Amount involved':
        'لاڳاپيل رقم',
    'Total income for a late revised return; the tax not deducted or not paid for TDS; the cash amount for a cash loan, receipt or repayment':
        'دير سان ترميم ٿيل ريٽرن لاءِ ڪل آمدني؛ TDS لاءِ نه ڪٽيل يا نه جمع ٿيل ٽيڪس؛ نقد قرض، وصولي يا واپسي لاءِ نقد رقم',
    'Fee or penalty':
        'فيس يا ڏنڊ',
    'Pick what you missed.':
        'چونڊيو ته ڇا ڇُٽو.',
    'Days and amounts can’t be below zero.':
        'ڏينهن ۽ رقمون صفر کان گهٽ نٿيون ٿي سگهن.',
    'Enter the number of days late.':
        'دير جا ڏينهن وجهو.',
    'Enter your total income for the year.':
        'سال جي ڪل آمدني وجهو.',
    'Enter the tax not deducted or not paid.':
        'نه ڪٽيل يا نه جمع ٿيل ٽيڪس وجهو.',
    'Enter the cash amount.':
        'نقد رقم وجهو.',
    'Close to one month: this page takes up to 30 days as one month. A delay of 28 to 31 days can fall either side, depending on the month.':
        'لڳ ڀڳ هڪ مهينو: هي صفحو 30 ڏينهن تائين کي هڪ مهينو سمجهي ٿو. 28 کان 31 ڏينهن جي دير مهيني موجب ڪنهن به پاسي پئجي سگهي ٿي.',
    'Fixed amount':
        'مقرر رقم',
    'The TDS or TCS in the statement':
        'اسٽيٽمينٽ جو TDS يا TCS',
    'The tax not deducted or not paid':
        'نه ڪٽيل يا نه جمع ٿيل ٽيڪس',
    'Fixed amount for each default':
        'هر ڪوتاهي تي مقرر رقم',
    'The amount in cash':
        'نقد رقم',
    'Set by the tax on the under-reported income':
        'گهٽ ڏيکاريل آمدني تي ٽيڪس مطابق',
    'Equal to the tax not deducted or not paid':
        'نه ڪٽيل يا نه جمع ٿيل ٽيڪس برابر',
    'Equal to the amount taken, received or repaid in cash':
        'نقد ۾ ورتل، مليل يا موٽايل رقم برابر',
    'No fee if you were not required to file a return at all. Interest of 1% a month on unpaid tax is extra (section 423).':
        'جيڪڏهن توهان لاءِ ريٽرن ڀرڻ لازمي ئي نه هو ته ڪا فيس ناهي. بقايا ٽيڪس تي مهيني جو 1% سود الڳ (دفعو 423).',
    'Applies to a revised return filed more than nine months after the end of the tax year. Section 263(5) allows a revised return up to twelve months after it.':
        'هيءَ ٽيڪس سال ختم ٿيڻ کان نَوَ مهينن کان وڌيڪ پوءِ ڀريل ترميم ٿيل ريٽرن تي لڳي ٿي. دفعو 263(5) ترميم ٿيل ريٽرن ٻارهن مهينن تائين ڀرڻ ڏئي ٿو.',
    'Interest also runs on TDS not deducted or paid late (section 398(3)).':
        'نه ڪٽيل يا دير سان جمع ٿيل TDS تي سود به لڳي ٿو (دفعو 398(3)).',
    'The Finance Act, 2026 turned this penalty into a fixed fee, from tax year 2026-27.':
        'فنانس ايڪٽ، 2026 هن ڏنڊ کي ٽيڪس سال 2026-27 کان مقرر فيس بڻائي ڇڏيو.',
    'If it is still not filed after a notice under section 508(7), a penalty under section 454 can follow as well: pick that option to see it.':
        'دفعي 508(7) جي نوٽيس کان پوءِ به نه ڀريو ته دفعي 454 جو ڏنڊ به لڳي سگهي ٿو: اهو ڏسڻ لاءِ اهو اختيار چونڊيو.',
    'Rule 158(10) of the Income-tax Rules, 2026 sets the fee. Until you pay it and link Aadhaar, your PAN stays inoperative (rule 162).':
        'انڪم ٽيڪس قاعدا، 2026 جو قاعدو 158(10) هيءَ فيس مقرر ڪري ٿو. فيس ڀري آڌار ڳنڍڻ تائين توهان جو PAN غير فعال رهي ٿو (قاعدو 162).',
    'Answer the notice even if you are late, and keep proof of your reply.':
        'دير ٿي وئي هجي تڏهن به نوٽيس جو جواب ڏيو، ۽ جواب جو ثبوت رکو.',
    'Whether the cash limit applies depends on the amount, the person and the kind of money: check it before you go further.':
        'نقد حد لاڳو ٿئي ٿي يا نه، اهو رقم، شخص ۽ پئسي جي قسم تي ٻڌل آهي: اڳتي وڌڻ کان اڳ جانچيو.',
    'A waiver route is open if you pay the tax, interest and additional income-tax and do not appeal (section 440).':
        'جيڪڏهن توهان ٽيڪس، سود ۽ اضافي انڪم ٽيڪس ڀري ڇڏيو ۽ اپيل نه ڪريو ته معافي جو رستو کليل آهي (دفعو 440).',
    'Fee':
        'فيس',
    'Penalty':
        'ڏنڊ',
    'Penalty that can be imposed':
        'لڳي سگهندڙ ڏنڊ',
    'The calculator linked below works out the full sum, with interest where it applies.':
        'هيٺ لنڪ ڪيل ڪيلڪيوليٽر پورو حساب ڪري ٿو، جتي لاڳو هجي اتي سود سميت.',
    'A fee is due by law once you are late, and is paid before you file.':
        'دير ٿيندي ئي فيس قانون سان لاڳو ٿئي ٿي، ۽ فائل ڪرڻ کان اڳ ڀرڻي پوي ٿي.',
    'A penalty is imposed by an order after you are heard (section 471). None is imposed if you show reasonable cause (section 470).':
        'ڏنڊ ٻڌڻي کان پوءِ حڪم سان لڳي ٿو (دفعو 471). معقول سبب ڏيکارڻ تي نٿو لڳي (دفعو 470).',
    'A penalty is imposed by an order after you are heard (section 471). The reasonable-cause relief of section 470 does not cover it.':
        'ڏنڊ ٻڌڻي کان پوءِ حڪم سان لڳي ٿو (دفعو 471). دفعي 470 جي معقول سبب واري رعايت هن تي لاڳو ناهي.',
    'Section (Income-tax Act, 2025)':
        'دفعو (انڪم ٽيڪس ايڪٽ، 2025)',
    'Old section (1961 Act)':
        'پراڻو دفعو (1961 ايڪٽ)',
    'Rule':
        'اصول',
    'Most it can be':
        'وڌ ۾ وڌ',
    'Total income':
        'ڪل آمدني',
    'Amount':
        'رقم',
    'Worked out on another calculator':
        'حساب ٻئي ڪيلڪيوليٽر تي',
    'Work out the full sum:':
        'پورو حساب ڪريو:',
    'Late filing fee and interest calculator':
        'دير سان ريٽرن جي فيس ۽ سود ڪيلڪيوليٽر',
    'Revised return checker':
        'ترميم ٿيل ريٽرن جانچ',
    'TDS late interest and fee calculator':
        'TDS دير سود ۽ فيس ڪيلڪيوليٽر',
    'Tax audit checker':
        'ٽيڪس آڊٽ جانچ',
    'Books of account checker':
        'حساب جي ڪتابن جي جانچ',
    'Cash rules checker':
        'نقد قاعدن جي جانچ',
    'Penalty and waiver calculator':
        'ڏنڊ ۽ معافي ڪيلڪيوليٽر',
    'Item':
        'مد',
    'Value':
        'قدر',
}

P = [
    ('^(Fee|Penalty that can be imposed): (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1: $2$3$4'),
    ('^(−?₹[\\d,.]+) if total income is up to (−?₹[\\d,.]+), else (−?₹[\\d,.]+)$',
     'ڪل آمدني $2 تائين هجي ته $1، نه ته $3'),
    ('^(−?₹[\\d,.]+) a day while the statement is late$',
     'اسٽيٽمينٽ جي دير جي هر ڏينهن $1'),
    ('^Filed more than a month late, or not at all, a penalty of (−?₹[\\d,.]+) to (−?₹[\\d,.]+) can also apply \\(section 461\\)\\.$',
     'هڪ مهيني کان وڌيڪ دير ٿئي يا ڀريو ئي نه هجي، ته $1 کان $2 تائين ڏنڊ به لڳي سگهي ٿو (دفعو 461).'),
    ('^(−?₹[\\d,.]+) up to one month late, (−?₹[\\d,.]+) after that$',
     'هڪ مهيني تائين دير تي $1، پوءِ $2'),
    ('^(−?₹[\\d,.]+) a day after the time in the notice$',
     'نوٽيس جي مدت ختم ٿيڻ کان پوءِ روزانو $1'),
    ('^A fixed (−?₹[\\d,.]+)$',
     'مقرر $1'),
    ('^(−?₹[\\d,.]+) for each default$',
     'هر ڪوتاهي تي $1'),
    ('^(\\d+%) of the tax on the under-reported income, (\\d+%) if it was misreported$',
     'گهٽ ڏيکاريل آمدني تي ٽيڪس جو $1، غلط معلومات هجي ته $2'),
    ('^(\\d+) days?$',
     '$1 ڏينهن'),
    ('^(Section \\(Income-tax Act, 2025\\)|Old section \\(1961 Act\\)|Fee or penalty|Rule|Most it can be|Days late|Total income|Amount): (.+)$',
     '$1: $2'),
]
