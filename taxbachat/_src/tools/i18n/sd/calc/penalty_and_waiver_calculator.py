"""Sindhi page sd/penalty-and-waiver-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/penalty_waiver.py (the form; the rates in RULE, read here too) and static/t/penalty-waiver.js.
Written in round 64 with the English page; every figure comes from RULE or through $n."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, RATE
from tools.penalty_waiver import RULE

_pc = lambda x: f"{round(x * 100)}%"
p50, p200, p100, p120 = _pc(RULE["under"]), _pc(RULE["mis"]), _pc(RULE["lieu"]), _pc(RULE["lieu_g"])
ty = C.TAX_YEAR

PAGE = dict(
    name=f'ڏنڊ ۽ ان جي معافي',
    title=f'گهٽ يا غلط آمدني ڏيکارڻ تي ڏنڊ ۽ ان جي معافي، ٻنهي ايڪٽن ۾' + ' | ' + C.SITE_NAME,
    desc=f'اسيسمينٽ آرڊر ۾ آمدني وڌي؟ گهٽ يا غلط آمدني ڏيکارڻ تي ڏنڊ ڪيترو آهي، معافي جو رستو کليل آهي يا نه، ان جو خرچ ۽ درخواست جي آخري تاريخ ڏسو.',
    blurb=f'گهٽ يا غلط آمدني ڏيکارڻ تي ڏنڊ، ۽ اپيل بدران ٽيڪس ڀري ان جي معافي، ٻنهي ايڪٽن ۾.',
    h1=f'ڏنڊ ۽ ان جي معافي',
    lede=f'اسيسمينٽ آرڊر توهان جي آمدني وڌائي آهي ۽ ڏنڊ جو نوٽيس اچي سگهي ٿو. پنهنجي ريٽرن ۽ آرڊر جا انگ لکو: گهٽ يا غلط آمدني جو ڏنڊ، معافي جو رستو کليل آهي يا نه، ان ۾ ڪيترو لڳندو ۽ درخواست جي آخري تاريخ.',
    small=f'اهڙي رهائشي فرد لاءِ جيڪو سينيئر شهري نه آهي، سليب شرحن واري آمدني تي (سيڪشن 195 جي آمدني پنهنجي شرح تي). ڏنڊ سڄي فرق تي ڳڻيو ويو آهي؛ ڪيتري آمدني گهٽ ڏيکاري وئي، اهو آرڊر طئي ڪري ٿو. سود شامل نه ڪيو ويو.' + ' ' + SHORT,
    secs=[
        (f'هي ڪيئن ڳڻيو وڃي ٿو', [
            f'اسيسمينٽ ۾ ريٽرن کان وڌيڪ آمدني ملي ته فرق ئي گهٽ ڏيکاريل آمدني آهي. ڏنڊ ان تي ٽيڪس جو {p50} آهي، ۽ غلط معلومات (misreporting) هجي ته {p200}: حقيقتون لڪائڻ، سيڙپ يا وصولي درج نه ڪرڻ، ڪوڙيون داخلائون، ثبوت کان سواءِ خرچ، ۽ ٽيڪس سال 2026-27 کان ريٽرن ۾ نه هجڻ واري سيڪشن 195 جي آمدني (انڪم ٽيڪس ايڪٽ، 2025 جو سيڪشن 439؛ اڳ ۾ 1961 جي ايڪٽ جو سيڪشن 270A).',
            f'ڏنڊ بدران توهان اسيسنگ آفيسر کي درخواست ڏئي سگهو ٿا، جيڪڏهن آرڊر جو ٽيڪس ۽ سود ڊيمانڊ نوٽيس جي تاريخ تائين ڀريو ۽ اپيل نه ڪريو. غلط معلومات جي معاملي ۾ ڏنڊ بدران گهٽ ڏيکاريل آمدني جي ٽيڪس جو {p100} اضافي انڪم ٽيڪس به ڀرڻو پوي ٿو (سيڪشن 195 جي آمدني تي {p120}). فنانس ايڪٽ، 2026 اهو رستو غلط معلومات جي معاملن لاءِ به کوليو: 2025 جي ايڪٽ جو سيڪشن 440، ۽ 1961 جي ايڪٽ جو سيڪشن 270AA.',
            f'جنهن مهيني ۾ آرڊر مليو اهو مهينو ختم ٿيڻ کان پوءِ هڪ مهيني اندر درخواست ڏيڻي پوي ٿي. درخواست ملڻ وارو مهينو ختم ٿيڻ کان پوءِ ٽن مهينن ۾ آفيسر فيصلو ڪري ٿو.',
        ]),
        (f'فيصلو ڪرڻ کان اڳ', [
            f'معافي جو رستو وٺڻ جو مطلب آهي اپيل ڇڏڻ. جيڪڏهن آمدني حقيقتن يا قانون موجب غلط جوڙي وئي آهي ته بچيل ڏنڊ کان وڌيڪ اپيل ڪم جي ٿي سگهي ٿي. ڪنهن چارٽرڊ اڪائونٽنٽ يا ٽيڪس وڪيل سان گڏ آرڊر پڙهو.',
            f'باب XXII تحت فوجداري ڪارروائي (prosecution) شروع ٿي چڪي هجي ته معافي نه ملندي (سيڪشن 440(4)؛ 1961 جي ايڪٽ ۾ سيڪشن 270AA(3A)).',
            f'درخواست رد ٿي وڃي ته ان ۾ لڳل وقت اپيل جي مدت ۾ نه ڳڻيو ويندو (سيڪشن 358(4)).',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'آرڊر',
    'Tax year of the order':
        'آرڊر جو ٽيڪس سال',
    'What the order says':
        'آرڊر ۾ ڇا لکيل آهي',
    'Misreporting is one of the cases in section 439(11), such as suppressed facts or false entries in the books.':
        'غلط معلومات (misreporting) سيڪشن 439(11) جي معاملن مان هڪ آهي، جهڙوڪ حقيقتون لڪائڻ يا کاتن ۾ ڪوڙيون داخلائون.',
    'Under-reporting':
        'گهٽ آمدني ڏيکارڻ',
    'Misreporting':
        'غلط معلومات ڏيڻ',
    'Unexplained income (section 195)':
        'ذريعي کان سواءِ آمدني (سيڪشن 195)',
    'Date you received the order':
        'آرڊر ملڻ جي تاريخ',
    'The assessment or reassessment order with its demand notice':
        'اسيسمينٽ يا ري اسيسمينٽ آرڊر، ڊيمانڊ نوٽيس سان گڏ',
    'Tax and interest in the order':
        'آرڊر جو ٽيڪس ۽ سود',
    'Paid in time, or still in time':
        'وقت تي ڀريو، يا اڃا وقت آهي',
    'Not paid in time':
        'وقت تي نه ڀريو',
    'Appeal against the order':
        'آرڊر خلاف اپيل',
    'No appeal':
        'اپيل نه ڪئي',
    'Appeal filed':
        'اپيل ڪئي وئي آهي',
    'Income':
        'آمدني',
    'Did you file a return?':
        'ڇا توهان ريٽرن ڀريو هو؟',
    'Answer No also if you filed only after a reassessment notice.':
        'جيڪڏهن ريٽرن رڳو ري اسيسمينٽ نوٽيس کان پوءِ ڀريو ته به نه چونڊيو.',
    'Income in your return':
        'توهان جي ريٽرن ۾ آمدني',
    'Total income as processed, in the intimation':
        'اطلاع (intimation) ۾ پروسيس ٿيل ڪل آمدني',
    'Income in the order':
        'آرڊر ۾ آمدني',
    'Total income assessed or reassessed':
        'اسيس يا ري اسيس ڪيل ڪل آمدني',
    'Tax regime':
        'ٽيڪس نظام',
    'Penalty and waiver':
        'ڏنڊ ۽ معافي',
    'Enter the income in the order to see the penalty.':
        'ڏنڊ ڏسڻ لاءِ آرڊر ۾ آمدني لکو.',
    'No under-reported income on these figures':
        'انهن انگن تي ڪا گهٽ ڏيکاريل آمدني ناهي',
    'The income in the order is not more than the income in your return (or the basic exemption, with no return).':
        'آرڊر ۾ آمدني توهان جي ريٽرن جي آمدني کان وڌيڪ ناهي (ريٽرن نه هجي ته بنيادي ڇوٽ جي حد کان).',
    'Information, not advice. Paying and applying, or appealing, depends on the merits of the order: a chartered accountant or tax lawyer can read it with you.':
        'هي معلومات آهي، صلاح نه. ٽيڪس ڀري درخواست ڏيو يا اپيل ڪريو، اهو آرڊر جي خوبين ۽ خامين تي ٻڌل آهي: ڪو چارٽرڊ اڪائونٽنٽ يا ٽيڪس وڪيل اهو توهان سان گڏ پڙهي سگهي ٿو.',
    'An appeal has been filed; the waiver needs no appeal.':
        'اپيل ٿي چڪي آهي؛ معافي لاءِ اپيل نه هجڻ ضروري آهي.',
    'The tax and interest were not paid in time.':
        'ٽيڪس ۽ سود وقت تي نه ڀريا ويا.',
    'Enter the date you received the order to see the last day to apply.':
        'درخواست جي آخري تاريخ ڏسڻ لاءِ آرڊر ملڻ جي تاريخ لکو.',
    'Under-reported income':
        'گهٽ ڏيکاريل آمدني',
    'Tax on under-reported income':
        'گهٽ ڏيکاريل آمدني تي ٽيڪس',
    'Additional income-tax in lieu':
        'ڏنڊ بدران اضافي انڪم ٽيڪس',
    'Saved by the waiver route':
        'معافي جي رستي سان بچت',
    'Last day to apply':
        'درخواست جي آخري تاريخ',
    'The figures are an estimate; the penalty order and the demand notice decide the amounts.':
        'اهي انگ اندازو آهن؛ اصل رقم ڏنڊ جو آرڊر ۽ ڊيمانڊ نوٽيس طئي ڪن ٿا.',
    'Section 440, as substituted by the Finance Act, 2026: pay the tax and interest by the date in the demand notice, pay any additional income-tax in lieu of the penalty in the same period, file no appeal, and apply within one month from the end of the month you received the order.':
        'سيڪشن 440، فنانس ايڪٽ، 2026 سان بدليل: ٽيڪس ۽ سود ڊيمانڊ نوٽيس جي تاريخ تائين ڀريو، ڏنڊ بدران لڳندڙ اضافي انڪم ٽيڪس به ساڳئي مدت ۾ ڀريو، اپيل نه ڪريو، ۽ آرڊر ملڻ وارو مهينو ختم ٿيڻ کان پوءِ هڪ مهيني اندر درخواست ڏيو.',
    'It covers an assessment under section 270(10) or a reassessment under section 279. A best judgment assessment under section 271 is not named.':
        'هي سيڪشن 270(10) جي اسيسمينٽ يا سيڪشن 279 جي ري اسيسمينٽ تي لاڳو آهي. سيڪشن 271 جي بهترين فيصلي (best judgment) واري اسيسمينٽ جو نالو ان ۾ ناهي.',
    'It covers an assessment under section 143(3) or a reassessment under section 147. A best judgment assessment under section 144 is not named.':
        'هي سيڪشن 143(3) جي اسيسمينٽ يا سيڪشن 147 جي ري اسيسمينٽ تي لاڳو آهي. سيڪشن 144 جي بهترين فيصلي (best judgment) واري اسيسمينٽ جو نالو ان ۾ ناهي.',
    'Clause (g) is only in the 2025 Act, so for a 1961 Act year this is worked out as misreporting.':
        'شق (g) رڳو 2025 جي ايڪٽ ۾ آهي، تنهن ڪري 1961 جي ايڪٽ واري سال لاءِ ان کي غلط معلومات جو معاملو سمجهي ڳڻيو ويو آهي.',
    'No waiver is granted once prosecution proceedings under Chapter XXII have started (section 440(4); section 270AA(3A) in the 1961 Act).':
        'باب XXII تحت فوجداري ڪارروائي شروع ٿي چڪي هجي ته معافي نه ملندي (سيڪشن 440(4)؛ 1961 جي ايڪٽ ۾ سيڪشن 270AA(3A)).',
    'Tax on under-reported income follows section 439(12): tax on the returned income plus the under-reported income, less tax on the returned income; with no return, the basic exemption takes the place of the returned income. Worked out at the year’s slab rates with cess, for a resident individual who is not a senior citizen.':
        'گهٽ ڏيکاريل آمدني تي ٽيڪس سيڪشن 439(12) موجب: ريٽرن جي آمدني ۽ گهٽ ڏيکاريل آمدني گڏ ڪري ٽيڪس، گهٽ ريٽرن جي آمدني تي ٽيڪس؛ ريٽرن نه هجي ته ريٽرن جي آمدني جي جاءِ تي بنيادي ڇوٽ جي حد. سال جي سليب شرحن ۽ سيس سان، اهڙي رهائشي فرد لاءِ جيڪو سينيئر شهري نه آهي.',
    'Amounts the officer accepts as explained in good faith, some estimates and some transfer pricing additions are left out (section 439(8)). This page takes the whole difference; the order decides the amount.':
        'جن رقمن کي آفيسر نيڪ نيتي سان سمجهايل مڃي ٿو، ڪجهه اندازا ۽ ٽرانسفر پرائسنگ جا ڪجهه واڌارا ان ۾ نه ڳڻيا وڃن (سيڪشن 439(8)). هي صفحو سڄو فرق وٺي ٿو؛ اصل رقم آرڊر طئي ڪري ٿو.',
}

P = [
    (r"^(\d{4}-\d{2}) \(Income-tax Act, (\d{4})\)$",
     '$1 (انڪم ٽيڪس ايڪٽ، $2)'),
    (r"^Tax year (\d{4}-\d{2}) onwards is under the Income-tax Act, 2025; earlier years stay under the Income-tax Act, 1961\.$",
     'ٽيڪس سال $1 کان انڪم ٽيڪس ايڪٽ، 2025 لاڳو آهي؛ ان کان اڳ جا سال انڪم ٽيڪس ايڪٽ، 1961 تحت ئي رهن ٿا.'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: " + EM + A + EM2 + r" instead$",
     'ڏنڊ: $1$2$3. معافي جو رستو: ان بدران $4$5$6'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: no extra tax$",
     'ڏنڊ: $1$2$3. معافي جو رستو: ڪو اضافي ٽيڪس ناهي'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route closed$",
     'ڏنڊ: $1$2$3. معافي جو رستو بند'),
    (r"^Apply to the Assessing Officer by " + D + r" \(section (440|270AA) of the Income-tax Act, (2025|1961)\)\.$",
     '$1 تائين اسيسنگ آفيسر کي درخواست ڏيو (انڪم ٽيڪس ايڪٽ، $3 جو سيڪشن $2).'),
    (r"^The last day to apply was " + D + r"\.$",
     'درخواست جي آخري تاريخ $1 هئي.'),
    (r"^Penalty, " + RATE + r" of that tax$",
     'ڏنڊ، ان ٽيڪس جو $1'),
    (r"^Additional income-tax in lieu, " + RATE + r" of that tax$",
     'ڏنڊ بدران اضافي انڪم ٽيڪس، ان ٽيڪس جو $1'),
    (r"^Last day to apply: " + D + r"$",
     'درخواست جي آخري تاريخ: $1'),
    (r"^Section 439 of the Income-tax Act, 2025: the penalty is " + RATE + r" of the tax payable on under-reported income \(sub-section \(9\)\), or " + RATE + r" where it is misreported \(sub-sections \(10\) and \(11\)\)\.$",
     'انڪم ٽيڪس ايڪٽ، 2025 جو سيڪشن 439: ڏنڊ گهٽ ڏيکاريل آمدني تي ڏيڻ جوڳي ٽيڪس جو $1 آهي (ذيلي سيڪشن (9))، ۽ غلط معلومات هجي ته $2 (ذيلي سيڪشن (10) ۽ (11)).'),
    (r"^Income under section 195\(1\)\(b\) is misreporting under section 439\(11\)\(g\), added by the Finance Act, 2026: the additional income-tax is " + RATE + r"\. Its tax here is at the section 195 rate with its surcharge and cess\.$",
     'سيڪشن 195(1)(b) جي آمدني سيڪشن 439(11)(g) تحت غلط معلومات آهي، جنهن کي فنانس ايڪٽ، 2026 جوڙيو: اضافي انڪم ٽيڪس $1 آهي. هتي ان جو ٽيڪس سيڪشن 195 جي شرح تي، ان جي سرچارج ۽ سيس سان آهي.'),
    (r"^Section 270A of the Income-tax Act, 1961 has the same " + RATE + r" and " + RATE + r" rates\. This page could not check that text; confirm the rate in your penalty notice\.$",
     'انڪم ٽيڪس ايڪٽ، 1961 جي سيڪشن 270A ۾ به ساڳيون $1 ۽ $2 شرحون آهن. هي صفحو اهو متن جانچي نه سگهيو؛ شرح پنهنجي ڏنڊ جي نوٽيس سان ملائي ڏسو.'),
    (r"^Section 270AA, as substituted from " + D + r" by the Finance Act, 2026: the same conditions, with additional income-tax of " + RATE + r" for misreporting under section 270A\(9\)\.$",
     'سيڪشن 270AA، فنانس ايڪٽ، 2026 سان $1 کان بدليل: ساڳيون شرطون، ۽ سيڪشن 270A(9) جي غلط معلومات تي $2 اضافي انڪم ٽيڪس.'),
    (r"^The new section 270AA applies from " + D + r"\. For an order received before that, ask a tax professional which text applies\.$",
     'نئون سيڪشن 270AA $1 کان لاڳو آهي. ان کان اڳ مليل آرڊر تي ڪهڙو متن لاڳو ٿيندو، اهو ڪنهن ٽيڪس ماهر کان پڇو.'),
]
