"""Sindhi page hi/senior-citizen-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/family_care.py (the form), static/t/care-senior.js with t/care-common.js."""
import config as C

from tools.i18n.sd.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="بزرگ شهرين جو ٽيڪس ڪيلڪيوليٽر",
    title=f"بزرگ شهرين جو ٽيڪس ڪيلڪيوليٽر سنڌي ۾، {Y} | {C.SITE_NAME}",
    desc="60 سال يا وڌيڪ عمر وارن لاءِ: پينشن، وياج، SCSS ۽ ڪرائي تي ٻنهي نظامن ۾ ٽيڪس، 80TTB، TDS، اڳواٽ ٽيڪس ۽ 75 سالن تي ريٽرن نه ڀرڻ جو ضابطو.",
    blurb="60 سال ۽ مٿي: پينشن، وياج ۽ ڪرائي تي ٻنهي نظامن ۾ ٽيڪس، 80TTB سان.",
    h1="بزرگ شهرين جو ٽيڪس ڪيلڪيوليٽر",
    lede="پنهنجي پينشن، وياج، SCSS ۽ ڪرايو وجهو. ٻنهي نظامن ۾ پنهنجو ٽيڪس ڏسو، پراڻي ۾ 80TTB سان ڇا بچي ٿو، TDS ڪڏهن ڪٽجي ٿو، "
         "۽ ڇا 75 سالن تي توهان کي ريٽرن ڀرڻ جي ضرورت ناهي.",
    small=f"فرض ڪيو ويو آهي ته {Y} ۾ ڪنهن به وقت توهان جي عمر 60 سال يا وڌيڪ آهي. ڪرايو 30% ڪٽوتي کان پوءِ ڏيکاريو ويو آهي، ميونسپل ٽيڪس کان سواءِ. "
          "SCSS جو وياج ٽيڪس لائق آهي ۽ 80TTB ۾ توهان جي ٻين جمعن جي وياج سان گڏ، ساڳي ₹50,000 جي هڪ حد ۾ ڳڻجي ٿو. " + SHORT,
    secs=[("هي ڪيئن ڪم ڪري ٿو", [
        "پراڻي آجر کان مليل پينشن پگهار وانگر ٽيڪس لائق آهي، تنهنڪري ان تي معياري ڪٽوتي ملي ٿي: نئين نظام ۾ ₹75,000، پراڻي ۾ ₹50,000، "
        "پينشن کان وڌيڪ نه. ساليانو (annuity) ۽ خانداني پينشن پگهار ناهن.",
        "جمع جو وياج، SCSS جو وياج ۽ ڪرايو (30% گهٽائي) سليب جي شرحن تي شامل ٿين ٿا.",
        "نئون نظام: ڪنهن به عمر ۾ ₹4 لک تائين صفر، ۽ ڇوٽ (rebate) ₹12 لک تائين جي آمدني کي ٽيڪس کان آزاد ڪري ٿي. پراڻو نظام: رهاڪن لاءِ "
        "60 کان ₹3 لک ۽ 80 کان ₹5 لک تائين صفر، جمع جي وياج جي ₹50,000 تائين 80TTB، ۽ توهان جون ٻيون ڪٽوتيون.",
        "ڪاروبار جي آمدني نه هجي ته توهان هر سال ريٽرن ڀريندي نظام چونڊيو ٿا."]),
          ("TDS، اڳواٽ ٽيڪس ۽ ريٽرن", [
        "بئنڪ، ڪوآپريٽو بئنڪ يا پوسٽ آفيس بزرگ شهري جي وياج تي TDS تڏهن ئي ڪٽي ٿي جڏهن ان بئنڪ ۾ وياج سال ۾ ₹1 لک کان مٿي وڃي. سال جو ٽيڪس صفر هجي ته "
        "هر بئنڪ کي Form 121 ڏيو (هن Form 15G ۽ 15H جي جاءِ ورتي آهي).",
        "60 سال يا وڌيڪ عمر جا رهاڪو جن جي ڪا ڪاروبار يا پيشي جي آمدني ناهي، اڳواٽ ٽيڪس نٿا ڀرين. باقي ٽيڪس ريٽرن ڀرڻ کان اڳ سيلف اسيسمينٽ ٽيڪس (self-assessment tax) طور ڀريو.",
        "75 سال يا وڌيڪ عمر جا رهاڪو جن جي آمدني رڳو پينشن ۽ ان ئي بئنڪ جو وياج آهي جيڪا پينشن ڏئي ٿي، اهي ان بئنڪ کي Form 125 (پراڻو Form 12BBA) ڏين ٿا ۽ "
        "بئنڪ ٽيڪس ڪٽي ٿي. پوءِ ريٽرن ڀرڻ ضروري ناهي؛ ريفنڊ لاءِ يا ٻي آمدني هجي ته ڀريو."])])

W = {
    # senior citizens
    ", SCSS interest included": "، SCSS جي وياج سميت", "60 to 79": "60 کان 79", "80 or older": "80 يا وڌيڪ",
}

E = {
    # senior-citizen-tax-calculator: the form (tools/family_care.py)
    "About you": "توهان بابت", "60 to 79, or 80 and over": "60 کان 79، يا 80 ۽ مٿي",
    "Only residents get the higher old-regime limit and 80TTB": "رڳو رهاڪن کي پراڻي نظام جي وڌيڪ حد ۽ 80TTB ملي ٿي",
    "Your income for the year": "سال جي توهان جي آمدني",
    "Pension from a former employer": "پراڻي آجر کان پينشن",
    "Taxed as salary; the standard deduction comes off": "پگهار وانگر ٽيڪس؛ معياري ڪٽوتي گهٽجي ٿي",
    "Interest on bank, co-operative bank and post office deposits": "بئنڪ، ڪوآپريٽو بئنڪ ۽ پوسٽ آفيس جي جمعن تي وياج",
    "Savings, fixed and recurring deposits": "بچت، فڪسڊ ۽ ريڪرنگ جمعون",
    "Senior Citizens Savings Scheme interest": "سينيئر سٽيزن سيونگس اسڪيم جو وياج",
    "Taxable; counts for 80TTB with your deposit interest": "ٽيڪس لائق؛ توهان جي جمع جي وياج سان 80TTB ۾ ڳڻجي ٿو",
    "Annuity and other income": "ساليانو (annuity) ۽ ٻي آمدني",
    "Annuity from an insurer, dividends and the like": "بيمي ڪمپني کان ساليانو، ڊيويڊنڊ وغيره",
    "Rent received a year": "سال ۾ مليل ڪرايو", "30% comes off automatically": "30% پاڻمرادو گهٽجي ٿو",
    "Deductions and other facts": "ڪٽوتيون ۽ ٻيون ڳالهيون", "80C, 80D, 80DDB and the like": "80C، 80D، 80DDB وغيره",
    "I have business or professional income": "مون وٽ ڪاروباري يا پيشه ورانه آمدني آهي",
    "No advance tax exemption then": "پوءِ اڳواٽ ٽيڪس جي ڇوٽ ناهي",
    "My pension and interest are all with the one bank that pays my pension": "منهنجي پينشن ۽ وياج سڀ ان هڪ بئنڪ ۾ آهن جيڪا منهنجي پينشن ڏئي ٿي",
    "For the 75-and-over no-return rule": "75 ۽ مٿي وارن لاءِ ريٽرن نه ڀرڻ جي ضابطي لاءِ",
    "Can you file Form 15H?": "ڇا توهان Form 15H ڀري سگهو ٿا؟",
    "Senior Citizens Savings Scheme": "سينيئر سٽيزن سيونگس اسڪيم",
    "Health insurance deduction (80D)": "صحت جي بيمي جي ڪٽوتي (80D)",
    # senior-citizen-tax-calculator: results (static/t/care-senior.js)
    "Enter your pension, interest or rent for the year.": "سال جي پنهنجي پينشن، وياج يا ڪرايو وجهو.",
    "Enter your age on 31 March 2027. The old regime’s higher tax-free limit starts at 60 and again at 80.":
        "31 مارچ 2027 تي پنهنجي عمر وجهو. پراڻي نظام جي وڌيڪ ٽيڪس کان آزاد حد 60 تي ۽ وري 80 تي شروع ٿئي ٿي.",
    "This calculator is for people who are 60 or older at any time in the year. Use the income tax calculator for younger taxpayers.":
        "هي ڪيلڪيوليٽر انهن لاءِ آهي جيڪي سال ۾ ڪنهن به وقت 60 يا وڌيڪ جا آهن. ننڍي عمر وارن لاءِ انڪم ٽيڪس ڪيلڪيوليٽر استعمال ڪريو.",
    "Check the age: it should be your age in years.": "عمر جانچيو: اها سالن ۾ توهان جي عمر هئڻ گهرجي.",
    "Both regimes give the same tax.": "ٻنهي نظامن ۾ ٽيڪس برابر آهي.",
    "Non-resident.": "غير رهاڪو.",
    "There is no higher tax-free limit, no 80TTB and no rebate for a non-resident, so the old regime starts at ₹2.5 lakh.":
        "غير رهاڪو لاءِ نه وڌيڪ ٽيڪس کان آزاد حد، نه 80TTB ۽ نه ڇوٽ (rebate)، تنهنڪري پراڻو نظام ₹2.5 لک کان شروع ٿئي ٿو.",
    "80TTB.": "80TTB.", "TDS.": "TDS.", "Form 121.": "Form 121.",
    "Your tax for the year is nil, so you can give each bank a Form 121 declaration (the old Form 15H) to stop TDS on your interest.":
        "سال جو توهان جو ٽيڪس صفر آهي، تنهنڪري توهان هر بئنڪ کي Form 121 جو اعلان (پراڻو Form 15H) ڏئي سگهو ٿا ته جيئن توهان جي وياج تي TDS نه ڪٽجي.",
    "No advance tax.": "اڳواٽ ٽيڪس نه.",
    "You are a resident aged 60 or more with no business income, so you can pay what you owe in one go before filing.":
        "توهان 60 سال يا وڌيڪ عمر جا رهاڪو آهيو ۽ ڪا ڪاروباري آمدني ناهي، تنهنڪري جيڪو ڏيڻو آهي اهو ريٽرن کان اڳ هڪ ئي ڀيري ڀري سگهو ٿا.",
    "Advance tax applies.": "اڳواٽ ٽيڪس لاڳو آهي.",
    "With business or professional income the senior exemption is lost, so pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "ڪاروباري يا پيشه ورانه آمدني سان بزرگ شهري واري ڇوٽ ختم ٿي وڃي ٿي، تنهنڪري جيڪڏهن TDS کان پوءِ باقي ٽيڪس ₹10,000 يا وڌيڪ آهي ته قسطن ۾ ڀريو.",
    "As a non-resident, pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "غير رهاڪو طور، جيڪڏهن TDS کان پوءِ باقي ٽيڪس ₹10,000 يا وڌيڪ آهي ته قسطن ۾ ڀريو.",
    "You may not need to file a return.": "شايد توهان کي ريٽرن ڀرڻ جي ضرورت نه هجي.",
    "At 75 or more, with only pension and interest and all of it with the one bank that pays your pension, you can give that bank Form 125 (it replaced Form 12BBA) and it deducts your tax. You still have to file if you want a refund of excess tax or have other income.":
        "75 يا وڌيڪ عمر ۾، جيڪڏهن رڳو پينشن ۽ وياج آهي ۽ سڀ ان هڪ بئنڪ ۾ آهي جيڪا توهان جي پينشن ڏئي ٿي، ته توهان ان بئنڪ کي Form 125 (هن Form 12BBA جي جاءِ ورتي آهي) "
        "ڏئي سگهو ٿا ۽ بئنڪ توهان جو ٽيڪس ڪٽي ٿي. وڌيڪ ڪٽيل ٽيڪس جو ريفنڊ گهرجي يا ٻي آمدني آهي، ته پوءِ به ريٽرن ڀرڻو پوندو.",
    "The no-return rule for age 75 and over does not apply yet.": "75 ۽ مٿي عمر لاءِ ريٽرن نه ڀرڻ جو ضابطو اڃا لاڳو ناهي.",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity.":
        "ان لاءِ رڳو پينشن ۽ وياج هئڻ گهرجي، وياج ان ئي بئنڪ مان جيڪا توهان جي پينشن ڏئي ٿي، ۽ ڪرايو، SCSS يا ساليانو جهڙي ڪا ٻي آمدني نه.",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity. Tick the box if your pension and interest are with one bank.":
        "ان لاءِ رڳو پينشن ۽ وياج هئڻ گهرجي، وياج ان ئي بئنڪ مان جيڪا توهان جي پينشن ڏئي ٿي، ۽ ڪرايو، SCSS يا ساليانو جهڙي ڪا ٻي آمدني نه. "
        "جيڪڏهن توهان جي پينشن ۽ وياج هڪ ئي بئنڪ ۾ آهن ته خاني تي نشان لڳايو.",
    "Taxed as salary": "پگهار وانگر ٽيڪس", "Standard deduction on it": "ان تي معياري ڪٽوتي",
    "Bank, co-operative and post office deposit interest": "بئنڪ، ڪوآپريٽو ۽ پوسٽ آفيس جمع جو وياج",
    "SCSS interest": "SCSS جو وياج", "No standard deduction": "معياري ڪٽوتي ناهي",
    "Rent after the 30% deduction": "30% ڪٽوتي کان پوءِ ڪرايو",
    "New regime: income taxed at slab rates": "نئون نظام: سليب جي شرحن تي ٽيڪس واري آمدني",
    "New regime: tax with cess": "نئون نظام: سيس سان ٽيڪس",
    "Old regime: income before deductions": "پراڻو نظام: ڪٽوتين کان اڳ آمدني",
    "Less 80TTB": "گهٽايو: 80TTB", "Less other old-regime deductions": "گهٽايو: پراڻي نظام جون ٻيون ڪٽوتيون",
    "80C, 80D and the like": "80C، 80D وغيره",
    "Old regime: income taxed at slab rates": "پراڻو نظام: سليب جي شرحن تي ٽيڪس واري آمدني",
    "Old regime: tax with cess": "پراڻو نظام: سيس سان ٽيڪس", "The cheaper regime": "سستو نظام",
    "Interest is taxable whether or not TDS was deducted; check your Form 26AS and AIS. Rent is shown after the 30% deduction with no municipal tax; add a deduction for interest on a house loan under old-regime deductions.":
        "وياج تي ٽيڪس لڳي ٿو، ڀلي TDS ڪٽيو هجي يا نه؛ پنهنجو Form 26AS ۽ AIS جانچيو. ڪرايو 30% ڪٽوتي کان پوءِ ڏيکاريو ويو آهي، ميونسپل ٽيڪس کان سواءِ؛ "
        "گهر جي قرض جي وياج جي ڪٽوتي پراڻي نظام جي ڪٽوتين ۾ شامل ڪريو.",
}

P = [
    # senior-citizen-tax-calculator
    (r"^Your tax: <em>" + A + r"</em> in the (new|old) regime$", "توهان جو ٽيڪس: $2 نظام ۾ <em>$1</em>"),
    (r"^Your tax: " + A + r" in the (new|old) regime$", "توهان جو ٽيڪس: $2 نظام ۾ $1"),
    (r"^No tax: <em>₹0</em> in the (new|old) regime$", "ڪو ٽيڪس ناهي: $1 نظام ۾ <em>₹0</em>"),
    (r"^No tax: ₹0 in the (new|old) regime$", "ڪو ٽيڪس ناهي: $1 نظام ۾ ₹0"),
    (r"^The (new|old) regime is cheaper by " + A + r"\.$", "$1 نظام ۾ ٽيڪس $2 گهٽ آهي."),
    (r"^" + A + r" of your bank, co-operative bank and post office deposit interest is deductible in the old regime(, SCSS interest included|)\. Annuities and other income are not counted\.$",
     "بئنڪ، ڪوآپريٽو بئنڪ ۽ پوسٽ آفيس جمع جي توهان جي وياج مان $1 پراڻي نظام ۾ گهٽائي سگهجي ٿو$2. ساليانو ۽ ٻي آمدني نه ڳڻي وڃي ٿي."),
    (r"^If all your deposit interest of " + A + r" is with one bank, that bank deducts TDS at 10% on it \(" + A
     + r"\) because it is over ₹1 lakh, unless you give Form 121\. Interest with several banks is counted bank by bank\.$",
     "جيڪڏهن جمع جو توهان جو سڄو وياج $1 هڪ ئي بئنڪ ۾ آهي، ته اها بئنڪ ان تي 10% TDS ($2) ڪٽي ٿي ڇو ته اهو ₹1 لک کان وڌيڪ آهي، جيستائين توهان Form 121 نه ڏيو. "
     "ڪيترين بئنڪن جو وياج هر بئنڪ ۾ الڳ ڳڻجي ٿو."),
    (r"^No TDS on your deposit interest of " + A + r" while it stays at or under ₹1 lakh a year with each bank, post office or co-operative bank\.$",
     "جيستائين هر بئنڪ، پوسٽ آفيس يا ڪوآپريٽو بئنڪ ۾ وياج سال ۾ ₹1 لک يا گهٽ رهي، جمع جي توهان جي $1 جي وياج تي TDS نٿو ڪٽجي."),
    (r"^" + A + r" in the new regime, " + A + r" in the old, at most the pension$", "نئين نظام ۾ $1، پراڻي ۾ $2، پينشن کان وڌيڪ نه"),
    (r"^" + A + r" × 70%$", "$1 × 70%"),
    (r"^Nil up to " + _RS + r"; rebate makes income up to " + _RS + r" tax-free$", "$1 تائين صفر؛ ڇوٽ (rebate) $2 تائين جي آمدني کي ٽيڪس کان آزاد ڪري ٿي"),
    (r"^Up to " + A + r" of deposit and SCSS interest$", "جمع ۽ SCSS جي وياج جي $1 تائين"),
    (r"^Nil up to " + A + r" for your age$", "توهان جي عمر لاءِ $1 تائين صفر"),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A + r" of income is tax-free\.$",
     "$1 سالن جي عمر ۾ توهان $2 واري گروپ ۾ آهيو: پراڻي نظام ۾ آمدني جا پهريان $3 ٽيڪس کان آزاد آهن."),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A
     + r" of income is tax-free only for residents, so non-residents start at ₹2\.5 lakh\.$",
     "$1 سالن جي عمر ۾ توهان $2 واري گروپ ۾ آهيو: پراڻي نظام ۾ آمدني جا پهريان $3 رڳو رهاڪن لاءِ ٽيڪس کان آزاد آهن، تنهنڪري غير رهاڪن تي ٽيڪس ₹2.5 لک کان مٿي شروع ٿئي ٿو."),
    (r"^My tax as a senior citizen for (\d{4}-\d{2}): " + A + r" in the (new|old) regime\.$", "بزرگ شهري طور $1 لاءِ منهنجو ٽيڪس: $3 نظام ۾ $2."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "SCSS, annuity or rent":
        "SCSS، اينوئٽي يا ڪرايو",
    "Open if you have any other income":
        "ٻي ڪا آمدني هجي ته کوليو",
})
