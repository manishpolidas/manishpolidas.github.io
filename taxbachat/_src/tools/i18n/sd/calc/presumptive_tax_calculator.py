"""Sindhi page hi/presumptive-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_tax.py (the form), static/t/biz-presumptive.js with t/biz-common.js. E opens with words shared by the presumptive, senior citizen and home loan pages, first added with this page."""
import config as C

from tools.i18n.sd.ui import SHORT
from tools.i18n.rx import A, MON as _MON, LNK as _LNK, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="اندازي وارو ٽيڪس (presumptive tax) ڪيلڪيوليٽر",
    title=f"اندازي وارو ٽيڪس ڪيلڪيوليٽر: 44AD، 44ADA، 44AE، سنڌي ۾، {Y} | {C.SITE_NAME}",
    desc="ننڍي ڪاروبار، پيشي يا مال گاڏين جي وصولي وجهو: 44AD، 44ADA يا 44AE ۾ مڃيل نفعو، ٻنهي نظامن ۾ ٽيڪس ۽ اصل نفعي سان ڀيٽ.",
    blurb="44AD، 44ADA يا 44AE ۾ مڃيل نفعو ۽ ٻنهي نظامن ۾ ٽيڪس.",
    h1="اندازي وارو ٽيڪس (presumptive tax) ڪيلڪيوليٽر",
    lede="ننڍا ڪاروباري، لسٽ ٿيل پيشه ور ۽ 10 تائين مال گاڏين جا مالڪ حساب ڪتاب رکڻ بدران پنهنجي وصولي جي هڪ مقرر حصي تي ٽيڪس "
         "ڀري سگهن ٿا. پنهنجي وصولي وجهو ۽ ڏسو ته قانون ڪيترو نفعو مڃي ٿو، ٻنهي نظامن ۾ توهان جو ٽيڪس ڪيترو آهي، ۽ "
         "ڇا اصل نفعو ظاهر ڪرڻ سان گهٽ ٽيڪس لڳندو.",
    small=f"هڪ فرد (individual) لاءِ، ٽيڪس سال {Y} جي وصولي سان. ڪاروبار جو نقصان پگهار مان نه گهٽايو ويو آهي. " + SHORT,
    secs=[("اندازي وارو ٽيڪس ڪيئن ڪم ڪري ٿو", [
        "حساب ڪتاب مان نفعو ڪڍڻ بدران توهان وصولي جو هڪ مقرر حصو نفعو ظاهر ڪريو ٿا: ڪاروبار ۾ 6% يا 8%، پيشي ۾ 50%، "
        "يا هر مال گاڏي لاءِ هر مهيني هڪ مقرر رقم. خرچ ۽ گهٽتائي (depreciation) اڳ ۾ ئي مڃيل آهن.",
        "ڪاروبار: بئنڪ، UPI يا ڪارڊ ذريعي آيل رقم جو 6% ۽ باقي (نقد) جو 8%. حد ₹2 ڪروڙ، يا ₹3 ڪروڙ جيڪڏهن نقد 5% يا گهٽ هجي.",
        "پيشو (ڊاڪٽر، وڪيل، انجنيئر، آرڪيٽيڪٽ، اڪائونٽنٽ وغيره): وصولي جو 50%. حد ₹50 لک، يا ₹75 لک جيڪڏهن نقد 5% يا گهٽ هجي.",
        "مال گاڏيون: 12,000 ڪلو کان ڳري گاڏي لاءِ هر ٽن هر مهيني ₹1,000، باقي هر گاڏي لاءِ هر مهيني ₹7,500. سال ۾ ڪڏهن به 10 کان وڌيڪ نه هجن.",
        "هي نفعو توهان جي پگهار ۽ ٻي آمدني ۾ شامل ٿي سليب جي شرحن تي ٽيڪس لائق آهي. انڪم ٽيڪس ايڪٽ 2025 ۾ ٽيئي اسڪيمون هاڻي سيڪشن 58 ۾ آهن."]),
          ("ڌيان ۾ رکو", [
        "ڪاروبار يا پيشي تي اندازي وارو ٽيڪس ڀريندڙ سڄو اڳواٽ ٽيڪس 15 مارچ 2027 تائين هڪ ئي ڀيري ڀري سگهن ٿا؛ مال گاڏين وارا چئن قسطن ۾ ڀرين ٿا.",
        "مڃيل نفعي کان گهٽ ظاهر ڪريو ۽ ڪل آمدني بنيادي ڇوٽ کان مٿي هجي، ته حساب ڪتاب ۽ ٽيڪس آڊٽ (tax audit) ضروري آهي (سيڪشن 58(3)).",
        "ڪاروبار جي آمدني سان توهان نئين نظام ۾ رهو ٿا، جيستائين وقت تي ڀريل ريٽرن ۾ پراڻو نه چونڊيو؛ نئين ۾ واپسي رڳو هڪ ڀيرو ٿي سگهي ٿي.",
        "غير رهاڪو (non-resident) ڪاروبار ۽ پيشي جي اسڪيم نٿا وٺي سگهن؛ LLP ۽ ڪمپنيون به نه."])])

W = {
    # presumptive: pieces of the result sentences
    "a presumptive profit": "اندازي واري نفعي", "your actual profit": "توهان جي اصل نفعي",
    "not change your tax": "توهان جو ٽيڪس نه بدلبو", "5% or less": "5% يا گهٽ", "more than 5%": "5% کان وڌيڪ",
    "business": "ڪاروبار", "profession": "پيشي", "goods vehicles": "مال گاڏين", ", salary": "، پگهار", ", other income": "، ٻي آمدني",
}

E = {
    # shared by the three pages
    "Tax with cess": "سيس (cess) سميت ٽيڪس", "new regime": "نئون نظام", "old regime": "پراڻو نظام",
    "Step": "قدم", "How": "ڪيئن", "Share": "حصو", "All of it": "سڄو", "Advance tax": "اڳواٽ ٽيڪس",
    # presumptive-tax-calculator: the form (tools/business_tax.py)
    "Your work": "توهان جو ڪم", "What you do": "توهان ڇا ڪريو ٿا",
    "Profession: doctors, lawyers, engineers, architects, accountants, technical consultants, interior decorators, IT professionals, film artists, company secretaries":
        "پيشو: ڊاڪٽر، وڪيل، انجنيئر، آرڪيٽيڪٽ، اڪائونٽنٽ، ٽيڪنيڪل صلاحڪار، انٽيريئر ڊيڪوريٽر، IT پيشه ور، فلمي فنڪار، ڪمپني سيڪريٽري",
    "Business": "ڪاروبار", "Profession": "پيشو", "Vehicles": "گاڏيون",
    "Receipts for tax year 2026-27": "ٽيڪس سال 2026-27 جي وصولي",
    "Received by bank, UPI or card": "بئنڪ، UPI يا ڪارڊ ذريعي مليل",
    "Bank transfers, UPI, cards and account-payee cheques, received in the year or by the return’s due date":
        "بئنڪ ٽرانسفر، UPI، ڪارڊ ۽ اڪائونٽ پيئي چيڪ، سال ۾ يا ريٽرن جي آخري تاريخ تائين مليل",
    "Received in cash": "نقد ۾ مليل",
    "Cash, and cheques or drafts that aren’t account payee": "نقد، ۽ چيڪ يا ڊرافٽ جيڪي اڪائونٽ پيئي ناهن",
    "Your goods vehicles": "توهان جون مال گاڏيون",
    "Trucks, tempos and other goods carriages you own, hire out or lease. Not taxis or buses.":
        "ٽرڪ، ٽيمپو ۽ ٻيون مال گاڏيون جيڪي توهان جي ملڪيت آهن، ڪرائي يا ليز تي ڏيو ٿا. ٽيڪسي يا بسون نه.",
    "Vehicle": "گاڏي", "Type": "قسم", "Weight": "وزن", "Profit taken": "ورتل نفعو",
    "Gross vehicle weight on the registration certificate": "رجسٽريشن سرٽيفڪيٽ تي ڪل گاڏي جو وزن",
    "Over 12,000 kg": "12,000 ڪلو کان مٿي", "12,000 kg or less": "12,000 ڪلو يا گهٽ",
    "Gross vehicle weight in tonnes": "ٽنن ۾ ڪل گاڏي جو وزن",
    "Heavy vehicles only, for example 16.2": "رڳو ڳريون گاڏيون، مثال طور 16.2",
    "Months you owned it in 2026-27": "2026-27 ۾ جيترا مهينا اها توهان جي هئي",
    "A part of a month counts as a whole month": "مهيني جو حصو پورو مهينو ڳڻجي ٿو",
    "Add a vehicle": "گاڏي شامل ڪريو",
    "Your actual profit": "توهان جو اصل نفعو",
    "Profit from your books, if you keep them": "توهان جي کاتن مان نفعو، جيڪڏهن رکو ٿا",
    "Receipts less real business expenses. A loss is a negative number. Leave blank if you don’t know":
        "وصولي گهٽ اصل ڪاروباري خرچ. نقصان منفي انگ آهي. خبر نه هجي ته خالي ڇڏيو",
    "Your other income, deductions and tax paid": "توهان جي ٻي آمدني، ڪٽوتيون ۽ ڀريل ٽيڪس",
    "Salary for the year": "سال جي پگهار",
    "Gross salary, before the standard deduction": "ڪل پگهار، معياري ڪٽوتي کان اڳ",
    "Interest, rent after its 30% deduction, and the rest": "وياج، 30% ڪٽوتي کان پوءِ ڪرايو، ۽ باقي",
    "Deductions, old regime only": "ڪٽوتيون، رڳو پراڻو نظام",
    "80C, 80D and the rest": "80C، 80D ۽ باقي",
    "80C, 80D and the rest (now sections 123 to 154)": "80C، 80D ۽ باقي (هاڻي سيڪشن 123 کان 154)",  # R62 section numbers: add-only
    "TDS and advance tax already paid": "اڳ ۾ ڀريل TDS ۽ اڳواٽ ٽيڪس",
    "From your AIS or Form 26AS": "توهان جي AIS يا Form 26AS مان",
    "Do you need a tax audit?": "ڇا توهان کي ٽيڪس آڊٽ گهرجي؟",
    # presumptive-tax-calculator: results (static/t/biz-presumptive.js, t/biz-common.js)
    "Add each goods vehicle: its type, its weight and the months you owned it in 2026-27.":
        "هر مال گاڏي وجهو: ان جو قسم، وزن ۽ 2026-27 ۾ جيترا مهينا اها توهان جي هئي.",
    "Enter your turnover for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27 لاءِ پنهنجو ٽرن اوور وجهو: بئنڪ، UPI يا ڪارڊ ذريعي ڇا آيو، ۽ نقد ۾.",
    "Enter your fees for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27 لاءِ پنهنجي في وجهو: بئنڪ، UPI يا ڪارڊ ذريعي ڇا آيو، ۽ نقد ۾.",
    "Limit for presumptive tax": "اندازي وارو ٽيڪس: حد", "Presumptive profit": "ورتل نفعو", "No turnover limit for goods vehicles": "مال گاڏين لاءِ ٽرن اوور جي ڪا حد ناهي",
    "Up to 12 tonnes": "12 ٽن تائين", "Up to 10 vehicles at any time.": "ڪنهن به وقت 10 گاڏين تائين.",
    "Not a heavy vehicle.": "ڳري گاڏي ناهي.",
    "A vehicle of 12 tonnes or less gross weight is taken at ₹7,500 a month, so that is what is used.":
        "12 ٽن يا گهٽ ڪل وزن واري گاڏي مهيني ۾ ₹7,500 تي ورتي وڃي ٿي، تنهنڪري اهو ئي استعمال ٿيو آهي.",
    "A year has 12 months, so months above 12 are left out.": "سال ۾ 12 مهينا آهن، تنهنڪري 12 کان مٿي مهينا ڇڏيا ويا آهن.",
    "Turnover": "ٽرن اوور", "Gross receipts": "ڪل وصولي",
    "6% of what came in by bank, UPI or card": "بئنڪ، UPI يا ڪارڊ ذريعي آيل رقم جو 6%",
    "8% of what came in cash": "نقد ۾ آيل رقم جو 8%", "The two added together": "ٻئي گڏ ڪري",
    "Presumptive tax isn’t open to you": "اندازي وارو ٽيڪس توهان لاءِ موجود ناهي",
    "The schemes for a business or profession are for residents only; non-residents pay tax on actual profit from books.":
        "ڪاروبار يا پيشي جون اسڪيمون رڳو رهاڪن لاءِ آهن؛ غير رهاڪو کاتن مان اصل نفعي تي ٽيڪس ڏين ٿا.",
    "Keep books instead.": "ان بدران حساب ڪتاب رکو.",
    "Your profit is what your accounts show. Check with a CA whether you also need a tax audit.":
        "توهان جو نفعو اهو آهي جيڪو توهان جا کاتا ڏيکارين. CA کان پڇو ته ڇا توهان کي ٽيڪس آڊٽ به گهرجي.",
    "Your profit is what your accounts show. A tax audit is needed if your turnover is over ₹1 crore, or ₹10 crore when cash receipts and payments are each 5% or less: check with the tax audit checker.":
        "توهان جو نفعو اهو آهي جيڪو توهان جا کاتا ڏيکارين. ٽرن اوور ₹1 ڪروڙ کان وڌيڪ هجي ته ٽيڪس آڊٽ (tax audit) ضروري آهي، يا ₹10 ڪروڙ کان وڌيڪ، "
        "جيڪڏهن نقد وصولي ۽ نقد ادائگي ٻئي 5% يا گهٽ هجن: ٽيڪس آڊٽ چيڪر سان ڏسو.",
    "Your profit is what your accounts show, and with receipts over ₹50 lakh you need a tax audit.":
        "توهان جو نفعو اهو آهي جيڪو توهان جا کاتا ڏيکارين، ۽ ₹50 لک کان مٿي وصولي سان توهان کي ٽيڪس آڊٽ گهرجي.",
    "Enter your actual profit to see the tax on it.": "ان تي ٽيڪس ڏسڻ لاءِ پنهنجو اصل نفعو وجهو.",
    "TDS and advance tax paid": "ڀريل TDS ۽ اڳواٽ ٽيڪس", "Advance tax still to pay": "اڃا ڀرڻو اڳواٽ ٽيڪس",
    "Tax still to pay, no advance tax needed": "اڃا ڀرڻو ٽيڪس، اڳواٽ ٽيڪس جي ضرورت ناهي",
    "Less TDS and advance tax paid": "گهٽايو: ڀريل TDS ۽ اڳواٽ ٽيڪس",
    "Advance tax to pay": "ڀرڻو اڳواٽ ٽيڪس", "Left to pay with your return": "ريٽرن سان ڀرڻو باقي",
    "Was due by 15 March 2027 on presumptive tax; a shortfall can cost interest": "اندازي واري ٽيڪس تي 15 مارچ 2027 تائين ڏيڻو هو؛ گهٽتائي تي وياج لڳي سگهي ٿو",
    "All by 15 March 2027 on presumptive tax": "اندازي واري ٽيڪس تي سڄو 15 مارچ 2027 تائين",
    "15%, 45%, 75% and 100% by 15 June, September, December and March": "15 جون، سيپٽمبر، ڊسمبر ۽ مارچ تائين 15%، 45%، 75% ۽ 100%",
    "Under ₹10,000, so no advance tax": "₹10,000 کان گهٽ، تنهنڪري اڳواٽ ٽيڪس نه",
    "TDS is more than the tax": "TDS ٽيڪس کان وڌيڪ آهي",
    "The old regime costs less.": "پراڻي نظام ۾ ٽيڪس گهٽ آهي.",
    "With business income you are in the new regime unless you choose the old regime in a return filed by its due date (Form 10-IEA under the old rules; the choice is now made in the return itself), and you can come back to the new regime only once.":
        "ڪاروبار جي آمدني سان توهان نئين نظام ۾ رهو ٿا، جيستائين آخري تاريخ تائين ڀريل ريٽرن ۾ پراڻو نظام نه چونڊيو (پراڻن ضابطن ۾ Form 10-IEA؛ "
        "هاڻي اها چونڊ ريٽرن ۾ ئي ٿئي ٿي)، ۽ نئين نظام ۾ توهان رڳو هڪ ڀيرو موٽي سگهو ٿا.",
    "Advance tax paid late costs 1% interest; after 31 March it runs at 1% a month until you pay.":
        "دير سان ڀريل اڳواٽ ٽيڪس تي 1% وياج لڳي ٿو؛ 31 مارچ کان پوءِ ڀرڻ تائين هر مهيني 1% هلي ٿو.",
}

P = [
    # presumptive-tax-calculator: goods vehicles
    (r"^Vehicle (\d+)$", "گاڏي $1"),
    (r"^Vehicle (\d+), heavy$", "گاڏي $1، ڳري"),
    (r"^Vehicle (\d+), heavy, ([\d.]+) tonnes$", "گاڏي $1، ڳري، $2 ٽن"),
    (r"^Vehicle (\d+), not heavy$", "گاڏي $1، ڳري ناهي"),
    (r"^([\d.]+) tonnes$", "$1 ٽن"),
    (r"^₹1,000 × ([\d.]+) tonnes × (\d+) (months?)$", "₹1,000 × $1 ٽن × $2 $3"),
    (r"^₹7,500 × (\d+) (months?)$", "₹7,500 × $1 $2"),
    (r"^Enter the months you owned vehicle (\d+) in (\d{4}-\d{2})\.$", "گاڏي $1 $2 ۾ ڪيترا مهينا توهان جي رهي، اهو وجهو."),
    (r"^Enter the gross vehicle weight of vehicle (\d+) in tonnes\.$", "گاڏي $1 جو ڪل وزن ٽنن ۾ وجهو."),
    (r"^The scheme is only for those who own 10 or fewer at every point in the year\. These (\d+) vehicles are fine if you never had more than 10 together\.$",
     "هي اسڪيم رڳو انهن لاءِ آهي جن وٽ سال ۾ هر وقت 10 يا گهٽ گاڏيون هجن. هي $1 گاڏيون ٺيڪ آهن، جيڪڏهن هڪ وقت ڪڏهن به 10 کان وڌيڪ نه رهيون."),
    (r"^(.+\.) (A year has 12 months, so months above 12 are left out\.)$", "$1 $2"),
    (r"^You listed (\d+) goods vehicles\. The scheme is only for those who own 10 or fewer at any time in the year, so it isn’t open if you had more than 10 together\.$",
     "توهان $1 مال گاڏيون لکيون. هي اسڪيم رڳو انهن لاءِ آهي جن وٽ سال ۾ ڪنهن به وقت 10 يا گهٽ گاڏيون هجن، تنهنڪري جيڪڏهن هڪ وقت 10 کان وڌيڪ رهيون ته هي موجود ناهي."),
    # presumptive-tax-calculator: business and profession
    (r"^Cash is ([\d.]+%) of it, (5% or less|more than 5%), so the limit is " + _RS + r"$", "ان ۾ نقد $1 آهي، $2، تنهنڪري حد $3 آهي"),
    (r"^(\d+%) × " + A + r"$", "$1 × $2"),
    (r"^50% of " + A + r"$", "$1 جو 50%"),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit\.$", "توهان جو ٽرن اوور $1 آهي، جيڪو $2 جي حد کان وڌيڪ آهي."),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "توهان جو ٽرن اوور $1 آهي، جيڪو $2 جي حد کان وڌيڪ آهي؛ هي حد ان ڪري لاڳو آهي جو 5% کان وڌيڪ رقم نقد ۾ آئي."),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit\.$", "توهان جي وصولي $1 آهي، جيڪا $2 جي حد کان وڌيڪ آهي."),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "توهان جي وصولي $1 آهي، جيڪا $2 جي حد کان وڌيڪ آهي؛ هي حد ان ڪري لاڳو آهي جو 5% کان وڌيڪ رقم نقد ۾ آئي."),
    (r"^Presumptive tax isn’t open to me for (\d{4}-\d{2})\.$", "$1 لاءِ اندازي وارو ٽيڪس (presumptive tax) مون لاءِ موجود ناهي."),
    (r"^Your tax: <em>" + A + r"</em>$", "توهان جو ٽيڪس: <em>$1</em>"),
    (r"^Your tax: " + A + r"$", "توهان جو ٽيڪس: $1"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", in the (new|old) regime, which costs " + A + r" less than the (new|old) regime\.$",
     "$1 $2 تي، $3 نظام ۾، جيڪو $5 نظام کان $4 گهٽ آهي."),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", the same in both regimes\.$", "$1 $2 تي، ٻنهي نظامن ۾ برابر."),
    (r"^On (a presumptive profit|your actual profit) of " + A + r"\. No tax in either regime\.$", "$1 $2 تي. ڪنهن به نظام ۾ ٽيڪس ناهي."),
    (r"^Tax, (new|old) regime$", "ٽيڪس، $1 نظام ۾"),
    (r"^Tax in the (new|old) regime$", "$1 نظام ۾ ٽيڪس"),
    (r"^Your (business|profession|goods vehicles) profit(, salary|)(, other income|) at slab rates$", "توهان جي $1 جو نفعو$2$3، سليب جي شرحن تي"),
    (r"^Your books show less: " + A + r"\.$", "توهان جا کاتا گهٽ ڏيکارين ٿا: $1."),
    (r"^cut your tax by " + A + r"$", "توهان جو ٽيڪس $1 گهٽجي ويندو"),
    (r"^you would have to keep books and get a tax audit, since your total income of " + A + r" is above the " + A
     + r" basic exemption \(section 58\(3\)\)$",
     "توهان کي حساب ڪتاب رکڻو پوندو ۽ ٽيڪس آڊٽ (tax audit) ڪرائڻو پوندو، ڇو ته توهان جي ڪل آمدني $1 آهي، جيڪا $2 جي بنيادي ڇوٽ کان وڌيڪ آهي (سيڪشن 58(3))"),
    (r"^you would have to keep books; no audit, since your total income stays within the " + A + r" basic exemption$",
     "توهان کي حساب ڪتاب رکڻو پوندو؛ آڊٽ نه، ڇو ته توهان جي ڪل آمدني $1 جي بنيادي ڇوٽ اندر آهي"),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\. If you used the scheme in any of the last five years, you also couldn’t use it for the next five\.$",
     "$1 بدران اهو ظاهر ڪرڻ سان $2، پر $3. جيڪڏهن توهان پوين پنجن سالن ۾ ڪنهن سال هي اسڪيم ورتي هئي، ته ايندڙ پنج سال به ان کي نه وٺي سگهندا."),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\.$", "$1 بدران اهو ظاهر ڪرڻ سان $2، پر $3."),
    (r"^Your books show more: " + A + r"\.$", "توهان جا کاتا وڌيڪ ڏيکارين ٿا: $1."),
    (r"^The scheme takes " + A + r" as your profit whatever you actually earn; you may declare more if you choose\.$",
     "توهان جي اصل ڪمائي ڪيتري به هجي، اسڪيم $1 کي توهان جو نفعو مڃي ٿي؛ توهان چاهيو ته وڌيڪ ظاهر ڪري سگهو ٿا."),
    (r"^By (\d{1,2} " + _MON + r" \d{4}): (.+?), " + A + r"$", "$1 تائين: $2، $3"),
    (r"^By (\d{1,2} " + _MON + r" \d{4})$", "$1 تائين"),
    (r"^(\d+%) in all$", "ڪل $1"),
    (r"^by (\d{1,2} " + _MON + r" \d{4})$", "$1 تائين"),
    (r"^late: the due date has passed, and a late return is possible until (\d{1,2} " + _MON + r" \d{4}), with a fee of ₹1,000, or ₹5,000 if your income is over ₹5 lakh$",
     "دير سان: آخري تاريخ گذري چڪي آهي، ۽ دير سان ريٽرن $1 تائين ڀري سگهجي ٿو، ₹1,000 جي في سان، يا آمدني ₹5 لک کان وڌيڪ هجي ته ₹5,000 سان"),
    (r"^No books or audit needed, as long as you declare at least " + A + r"\. (File ITR-4 \(Sugam\) .+)$",
     "حساب ڪتاب يا آڊٽ جي ضرورت ناهي، بشرطيڪ توهان گهٽ ۾ گهٽ $1 ظاهر ڪريو. $2"),
    (r"^No books or audit needed\. (File ITR-4 \(Sugam\) .+)$", "حساب ڪتاب يا آڊٽ جي ضرورت ناهي. $1"),
    # the ITR-4 sentence (biz-presumptive.js, biz-freelancer.js)
    (r"^File ITR-4 \(Sugam\) if your total income is up to " + _RS + r" and you have no short-term capital gains, no more than two house properties "
     + r"and no farming income over " + A + r" \(the " + _LNK + r"ITR form finder(</a>) checks the other bars\); otherwise ITR-3, (.+)\.$",
     "جيڪڏهن توهان جي ڪل آمدني $1 تائين آهي، ڪو ٿوري مدي وارو سرمائي جو نفعو ناهي، ٻن کان وڌيڪ گهر ناهن ۽ زراعت جي آمدني $2 کان وڌيڪ ناهي، "
     "ته ITR-4 (سگم) ڀريو (باقي شرطون $3ITR فارم ڳوليندڙ$4 جانچي ٿو)؛ نه ته ITR-3، $5."),
    (r"^Turnover over ₹20 lakh: check whether you need GST registration with the " + _LNK + r"GST registration checker(</a>)\.$",
     "₹20 لک کان وڌيڪ ٽرن اوور: $1GST رجسٽريشن چيڪر$2 سان ڏسو ته ڇا توهان کي GST رجسٽريشن گهرجي."),
    (r"^Turnover over ₹10 lakh: in Manipur, Mizoram, Nagaland and Tripura a business supplying services needs GST registration from ₹10 lakh; check with the "
     + _LNK + r"GST registration checker(</a>)\.$",
     "₹10 لک کان وڌيڪ ٽرن اوور: منيپور، ميزورم، ناگالينڊ ۽ تريپورا ۾ خدمتون ڏيندڙ ڪاروبار کي ₹10 لک کان GST رجسٽريشن گهرجي؛ $1GST رجسٽريشن چيڪر$2 سان ڏسو."),
    (r"^My presumptive profit for (\d{4}-\d{2}) is " + A + r"\. My income tax: " + A + r" in the (new|old) regime\.$",
     "$1 لاءِ منهنجو مڃيل نفعو $2 آهي. منهنجو انڪم ٽيڪس: $4 نظام ۾ $3."),
    (r"^My income tax: " + A + r" in the (new|old) regime\.$", "منهنجو انڪم ٽيڪس: $2 نظام ۾ $1."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "A shop, trading, a workshop, a food stall or contract work: choose Business. Your own trucks or tempos: choose Vehicles.":
        "دڪان، واپار، ورڪشاپ، کاڌي جو ٺيلو يا ٺيڪي جو ڪم: ڪاروبار چونڊيو. توهان جا پنهنجا ٽرڪ يا ٽيمپو: گاڏيون چونڊيو.",
})
