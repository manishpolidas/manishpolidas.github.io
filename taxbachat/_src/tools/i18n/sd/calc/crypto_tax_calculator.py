"""Sindhi page hi/crypto-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/global_equity.py (the form), static/t/gle-crypto.js with t/gle-core.js."""
import config as C

from tools.i18n.sd.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="ڪرپٽو ٽيڪس ڪيلڪيوليٽر",
    title=f"ڪرپٽو ٽيڪس ڪيلڪيوليٽر: 30% ٽيڪس، 1% TDS، سنڌي ۾، {Y} | {C.SITE_NAME}",
    desc="ڪرپٽو جو وڪرو وجهو: هر نفعي تي 30% ٽيڪس، رڳو لاڳت گهٽجي ٿي، نقصان جي ڪا ڪاٽ ناهي، 1% TDS جو ڪريڊٽ، ۽ اسٽيڪنگ، مائننگ، ايئر ڊراپ ۽ تحفا.",
    blurb="هر ڪرپٽو نفعي تي 30%، نقصان جي ڪا ڪاٽ ناهي، 1% TDS جو ڪريڊٽ، اسٽيڪنگ ۽ تحفا.",
    h1="ڪرپٽو ٽيڪس ڪيلڪيوليٽر",
    lede="ڪرپٽو ۽ ٻين ورچوئل ڊجيٽل اثاثن (VDA) جي نفعي تي سڌو 30% ٽيڪس لڳي ٿو، ۽ رڳو خريد جي لاڳت گهٽجي ٿي. هڪ ڪوائن جو نقصان "
         "ٻئي ڪوائن جي نفعي مان، يا ڪنهن ٻي آمدني مان نٿو گهٽجي. پنهنجو وڪرو وجهو ۽ ڏسو ته ڪيترو ٽيڪس لڳي ٿو، ڪهڙو نقصان بيڪار وڃي ٿو ۽ ڪيتري TDS جو ڪريڊٽ ملي ٿو.",
    small="هڪ رهاڪو فرد لاءِ جيڪو ڪرپٽو کي سيڙپ سمجهي ٿو (نفعي تي 30%). اسٽيڪنگ، مائننگ ۽ ايئر ڊراپ کي ملڻ واري ڏينهن جي قيمت تي "
          "سليب جي شرح واري آمدني مڃيو ويو آهي؛ قانون ۾ ان جو الڳ ضابطو ناهي ۽ ڪو CA مائننگ کي ڪاروبار جي آمدني سمجهي سگهي ٿو. 1% TDS ڪل وڪري تي "
          "اندازي سان آهي؛ ايڪسچينج هر سودي تي الڳ ڪٽين ٿيون. " + SHORT,
    secs=[("ڪرپٽو تي ٽيڪس ڪيئن لڳي ٿو", [
        "نفعي تي 30%: ورچوئل ڊجيٽل اثاثا وڪڻڻ جي آمدني تي 30% ٽيڪس (سيڪشن 115BBH، نئين ايڪٽ ۾ به)، گڏ 4% سيس (cess) ۽ سرچارج (surcharge) جيڪڏهن لڳي. "
        "هي سليب ۾ شامل نٿو ٿئي، تنهنڪري ₹12 لک تائين جي ڇوٽ (rebate) ان کي نٿي ڍڪي.",
        "رڳو لاڳت گهٽجي ٿي: نفعو = جيڪو مليو گهٽ جيڪو ڏنو، خريد جي في لاڳت ۾ شامل. وڪري جي ايڪسچينج في، گيس في، انٽرنيٽ ۽ بجلي نٿا گهٽجن.",
        "نقصان بيڪار وڃي ٿو: ڪنهن سودي جو نقصان ڪنهن ٻي آمدني مان، ايتري قدر جو ٻئي ڪرپٽو جي نفعي مان به نٿو گهٽجي، ۽ اڳتي به نٿو وڃي. هر وڪرو الڳ آهي.",
        "وڪري تي 1% TDS: ايڪسچينج، يا سڌي سودي ۾ خريد ڪندڙ، وڪري جي رقم جو 1% ڪٽي ٿو (سيڪشن 194S، هاڻي 393(1)). هي ڪريڊٽ آهي، الڳ ٽيڪس نه: "
        "اهو توهان جي ٽيڪس مان گهٽجي ٿو يا ريفنڊ ٿئي ٿو.",
        "Schedule VDA ۾ ڏيکاريو: ITR-2 يا ITR-3 ڀريو. هر وڪري جون تاريخون، لاڳت، وڪري جي رقم ۽ آمدني ٻڌائڻي پوي ٿي. ITR-1 ۽ ITR-4 نٿا هلن."]),
          ("اسٽيڪنگ، مائننگ، ايئر ڊراپ ۽ تحفا", [
        "اسٽيڪنگ، مائننگ ۽ ايئر ڊراپ: انهن جو الڳ ضابطو ناهي. عام راءِ اها آهي ته ملڻ واري ڏينهن جي قيمت سليب جي شرح تي آمدني آهي، ۽ اها ئي پوءِ وڪڻڻ تي توهان جي لاڳت بڻجي ٿي. "
        "رقم وڏي هجي ته CA کان پڇو.",
        "ڪرپٽو جا تحفا: مائٽن کان مليل تحفن تي ٽيڪس ناهي. ڪنهن ٻئي کان مليل ڪرپٽو ٻي ملڪيت (جهڙوڪ زيور يا شيئر) ڳڻي وڃي ٿي: سال ۾ "
        "انهن جو جوڙ ₹50,000 کان مٿي وڃي ته سڄو سليب جي شرح تي ٽيڪس لائق آهي. پئسن جي تحفن جي پنهنجي ₹50,000 جي حد آهي.",
        "هڪ ڪوائن کي ٻئي سان مٽائڻ ان ڏينهن جي قيمت تي پهرين ڪوائن جو وڪرو آهي.",
        "₹50,000 جي TDS حد ڇوٽ ناهي: ان کان مٿي ئي ايڪسچينج 1% ڪٽڻ شروع ڪري ٿي. 30% ٽيڪس نفعي جي پهرين رپئي کان لڳي ٿو، ڀلي توهان هڪ ڏينهن رکيو هجي يا ڏهه سال."])])

W = {}

E = {
    # crypto-tax-calculator: the form (tools/global_equity.py)
    "One row for each asset you sold or swapped for another coin.": "هر ان اثاثي لاءِ هڪ قطار جيڪو توهان وڪرو ڪيو يا ٻئي ڪوائن سان مٽايو.",
    "Add a sale": "وڪرو شامل ڪريو", "Asset": "اثاثو", "Bitcoin, an NFT or a token. Only for your own reference": "Bitcoin، NFT يا ٽوڪن. رڳو توهان جي پنهنجي حوالي لاءِ",
    "Bought for": "خريد قيمت", "What you paid for what you sold": "جيڪو وڪرو ڪيو ان لاءِ توهان ڇا ڏنو",
    "Sold for": "وڪري جي قيمت", "What you got, before the fee": "توهان کي ڇا مليو، في کان اڳ",
    "Fee when buying": "خريد وقت في", "Counts as part of the cost": "لاڳت جو حصو ڳڻي وڃي ٿي",
    "Fee when selling": "وڪري وقت في", "Not deductible: shown so you can see it is left out": "ڪٽوتي لائق ناهي: ڏيکاري وئي آهي ته جيئن ڏسو ته اها ڇڏي وئي آهي",
    "Staking, mining, airdrops and gifts": "اسٽيڪنگ، مائننگ، ايئر ڊراپ ۽ تحفا",
    "Staking, mining and airdrop income": "اسٽيڪنگ، مائننگ ۽ ايئر ڊراپ جي آمدني",
    "The value in rupees on the day you got each reward, added up": "هر انعام ملڻ واري ڏينهن رپين ۾ قيمت، گڏ ڪري",
    "Gifts of crypto from people who are not relatives": "انهن ماڻهن کان ڪرپٽو جا تحفا جيڪي مائٽ ناهن",
    "The value on the day, added up. Gifts from relatives are not taxed": "ان ڏينهن جي قيمت، گڏ ڪري. مائٽن کان تحفن تي ٽيڪس ناهي",
    "Only if you have them": "رڳو جيڪڏهن توهان وٽ هجن", "TDS already deducted": "اڳ ۾ ڪٽيل TDS",
    "TDS limit that applies to you": "توهان تي لاڳو TDS حد", "₹50,000 a year (most people)": "سال ۾ ₹50,000 (گهڻا ماڻهو)", "₹10,000 a year": "سال ۾ ₹10,000",
    "₹50,000 for individuals and HUFs without business income, or with business turnover up to ₹1 crore (profession ₹50 lakh); ₹10,000 for others":
        "ڪاروباري آمدني کان سواءِ فردن ۽ HUF لاءِ، يا ₹1 ڪروڙ تائين ڪاروباري ٽرن اوور (پيشو ₹50 لک) وارن لاءِ ₹50,000؛ ٻين لاءِ ₹10,000",
    "TDS shown in Form 26AS or your AIS": "Form 26AS يا توهان جي AIS ۾ ڏيکاريل TDS", "Blank: 1% of your sales is estimated": "خالي: توهان جي وڪري جو 1% اندازي سان ورتو ويندو",
    "Your other income": "توهان جي ٻي آمدني", "For the year, before the standard deduction. Blank if none": "سال جي، معياري ڪٽوتي کان اڳ. نه هجي ته خالي",
    "Interest, rent after its 30% deduction, business profit": "وياج، 30% ڪٽوتي کان پوءِ ڪرايو، ڪاروباري نفعو",
    "Your regime": "توهان جو نظام", "60 and 80 change the old regime only": "60 ۽ 80 سالن تي رڳو پراڻو نظام بدلجي ٿو",
    "Deductions in the old regime": "پراڻي نظام ۾ ڪٽوتيون", "80C, 80D and the rest. Ignored in the new regime": "80C، 80D ۽ باقي. نئين نظام ۾ نه ڳڻيون وينديون", "80C, 80D and the rest (now sections 123 to 154). Ignored in the new regime": "80C، 80D ۽ باقي (هاڻي سيڪشن 123 کان 154). نئين نظام ۾ نه ڳڻيون وينديون",
    "Used to find the tax rate your gains meet. You are taken to be resident in India.": "اهو ڳولڻ لاءِ ته توهان جي نفعي تي ڪهڙي شرح لڳي ٿي. توهان کي ڀارت جو رهاڪو مڃيو ويو آهي.",
    # crypto-tax-calculator: results (static/t/gle-crypto.js)
    "Add your crypto sales to see the tax.": "ٽيڪس ڏسڻ لاءِ پنهنجو ڪرپٽو وڪرو وجهو.",
    "Crypto received as a gift counts as other property, like jewellery or shares: ₹50,000 or less of it in a year from people who aren’t relatives is not taxed. Money gifts have their own ₹50,000 limit. Add your trades, or staking, mining or airdrop income, to see tax.":
        "تحفي ۾ مليل ڪرپٽو ٻي ملڪيت ڳڻي وڃي ٿي، جهڙوڪ زيور يا شيئر: غير مائٽن کان سال ۾ ₹50,000 يا گهٽ تي ٽيڪس ناهي. پئسن جي تحفن جي پنهنجي "
        "₹50,000 جي حد آهي. ٽيڪس ڏسڻ لاءِ پنهنجا سودا، يا اسٽيڪنگ، مائننگ يا ايئر ڊراپ جي آمدني وجهو.",
    "Add each sale: what you paid and what you got. A trade with neither adds nothing. You can also enter staking, mining or airdrop income.":
        "هر وڪرو وجهو: توهان ڇا ڏنو ۽ ڇا مليو. جنهن سودي ۾ ٻئي نه هجن اهو ڪجهه نٿو وڌائي. توهان اسٽيڪنگ، مائننگ يا ايئر ڊراپ جي آمدني به وجهي سگهو ٿا.",
    "Cost is what you paid. Nothing else is deducted": "لاڳت اها آهي جيڪا توهان ڏني. ٻيو ڪجهه نٿو گهٽجي",
    "Gains that are taxed": "نفعا جن تي ٽيڪس لڳي ٿو", "Every trade that made money, added up. A trade that lost counts as nil": "هر سودو جنهن ۾ ڪمائي ٿي، گڏ ڪري. نقصان وارو سودو صفر ڳڻجي ٿو",
    "Losses ignored": "نقصان نظرانداز", "They can’t be set off against any gain or carried forward": "اهي ڪنهن نفعي مان ڪٽي نٿا سگهجن ۽ اڳتي نٿا کڻي سگهجن",
    "Tax on the gains at 30%": "نفعي تي 30% ٽيڪس", "Flat rate, no slab, no exemption, no rebate": "هڪ جهڙي شرح، نه سليب، نه ڇوٽ، نه rebate",
    "Tax on staking, mining, airdrops and gifts": "اسٽيڪنگ، مائننگ، ايئر ڊراپ ۽ تحفن تي ٽيڪس",
    "Added to your other income and taxed at your slab rate": "توهان جي ٻي آمدني ۾ شامل ڪري توهان جي سليب جي شرح تي ٽيڪس",
    "Total extra tax": "ڪل اضافي ٽيڪس",
    "The tax with your crypto, less the tax without it (includes surcharge and 4% cess)": "توهان جي ڪرپٽو سان ٽيڪس، گهٽ ان کان سواءِ ٽيڪس (سرچارج ۽ 4% سيس سميت)",
    "Less TDS deducted (from your statement)": "گهٽايو: ڪٽيل TDS (توهان جي اسٽيٽمينٽ مان)", "Less 1% TDS (estimated)": "گهٽايو: 1% TDS (اندازو)",
    "As shown in Form 26AS or your AIS": "جيئن Form 26AS يا توهان جي AIS ۾ ڏيکاريل آهي", "Refund due": "ملڻ وارو ريفنڊ",
    "Losses don’t offset gains.": "نقصان نفعي مان نٿا گهٽجن.", "No tax, and no relief.": "نه ٽيڪس، نه رليف.",
    "<b>No tax, and no relief.</b> A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "<b>نه ٽيڪس، نه رليف.</b> ڪرپٽو جو نقصان پگهار، شيئرن يا ٻي ڪرپٽو مان ڪٽي نٿو سگهجي، ۽ اڳتي نٿو کڻي سگهجي.",
    "A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "ڪرپٽو جو نقصان پگهار، شيئرن يا ٻي ڪرپٽو مان ڪٽي نٿو سگهجي، ۽ اڳتي نٿو کڻي سگهجي.",
    "Fees you paid on selling, are not deducted: only the cost of buying counts. The TDS and the 30% are on the sale value and the gain.":
        "وڪري وقت ڏنل في نٿي گهٽجي: رڳو خريد جي لاڳت ڳڻجي ٿي. TDS وڪري جي رقم تي ۽ 30% نفعي تي آهي.",
    "An exchange that handles the trade deducts the 1% TDS and shows it in Form 26AS and your AIS. Use the figure there; each trade can be deducted separately, so the estimate above is rough.":
        "جيڪا ايڪسچينج سودو سنڀالي ٿي اها 1% TDS ڪٽي ٿي ۽ Form 26AS ۽ توهان جي AIS ۾ ڏيکاري ٿي. اتي وارو انگ استعمال ڪريو؛ هر سودو الڳ ڪٽجي سگهي ٿو، تنهنڪري مٿيون اندازو موٽو آهي.",
    "No tax on your crypto this year": "هن سال توهان جي ڪرپٽو تي ڪو ٽيڪس ناهي", "Taxed at your slab rate, not 30%.": "توهان جي سليب جي شرح تي ٽيڪس، 30% نه.",
    "Advance tax on the gain": "نفعي تي اڳواٽ ٽيڪس", "Which ITR form to file": "ڪهڙو ITR فارم ڀرجي",
    "Tax on more than one house": "هڪ کان وڌيڪ گهرن تي ٽيڪس", "Home loan tax benefit": "گهر جي قرض جو ٽيڪس فائدو",
    "A rate above 100% is not allowed here, so we used 100%.": "هتي 100% کان مٿي شرح جي اجازت ناهي، تنهنڪري اسان 100% ورتو.",
    "Trade": "سودو", "Tax at 30%": "30% تي ٽيڪس", "Taxed gains": "نفعا جن تي ٽيڪس لڳي ٿو",
    "Tax on gains": "نفعي تي ٽيڪس", "Tax on staking, mining, airdrops, gifts": "اسٽيڪنگ، مائننگ، ايئر ڊراپ، تحفن تي ٽيڪس", "TDS credit": "TDS ڪريڊٽ",
}

P = [
    # crypto-tax-calculator
    (r"^(.+): sold for " + A + r" less cost " + A + r"$", "$1: $2 ۾ وڪرو، گهٽ لاڳت $3"),
    (r"^Cost is what you paid " + A + r" plus " + A + r" fee on buying$", "لاڳت: توهان جو ڏنل $1 ۽ خريد جي في $2"),
    (r"^1% of what you sold for, once sales cross " + A + r" a year$", "وڪري جي رقم جو 1%، جڏهن سال ۾ وڪرو $1 کان مٿي وڃي"),
    (r"^<b>Losses don’t offset gains\.</b> You pay 30% on " + A + r" of gains although you lost " + A
     + r" on other trades\. If losses could be set off you would pay " + A + r"; the rule costs you " + A + r"\.$",
     "<b>نقصان نفعي مان نٿا گهٽجن.</b> ٻين سودن ۾ $2 وڃائڻ باوجود توهان $1 جي نفعي تي 30% ڀريو ٿا. جيڪڏهن نقصان گهٽجي سگهي ها ته توهان $3 ڀريو ها؛ هي ضابطو توهان کي $4 جو پوي ٿو."),
    (r"^You pay 30% on " + A + r" of gains although you lost " + A + r" on other trades\. If losses could be set off you would pay " + A
     + r"; the rule costs you " + A + r"\.$",
     "ٻين سودن ۾ $2 وڃائڻ باوجود توهان $1 جي نفعي تي 30% ڀريو ٿا. جيڪڏهن نقصان گهٽجي سگهي ها ته توهان $3 ڀريو ها؛ هي ضابطو توهان کي $4 جو پوي ٿو."),
    (r"^Fees you paid on selling, " + A + r" here, are not deducted: only the cost of buying counts\. The TDS and the 30% are on the sale value and the gain\.$",
     "وڪري وقت ڏنل في، هتي $1، نٿي گهٽجي: رڳو خريد جي لاڳت ڳڻجي ٿي. TDS وڪري جي رقم تي ۽ 30% نفعي تي آهي."),
    (r"^Gifts of " + A + r" in crypto from people who aren’t relatives are ₹50,000 or less in the year, so no tax\. Crypto counts as other property: "
     r"add any jewellery, shares or similar gifts from them in the year to this total; money gifts have their own ₹50,000 limit\. Gifts from relatives are never taxed\.$",
     "غير مائٽن کان ڪرپٽو ۾ مليل $1 جا تحفا سال ۾ ₹50,000 يا گهٽ آهن، تنهنڪري ڪو ٽيڪس ناهي. ڪرپٽو ٻي ملڪيت ڳڻجي ٿي: سال ۾ انهن کان مليل زيور، "
     "شيئر يا اهڙا تحفا هن جوڙ ۾ ملايو؛ پئسن جي تحفن جي پنهنجي ₹50,000 جي حد آهي. مائٽن جي تحفن تي ڪڏهن به ٽيڪس ناهي."),
    (r"^Tax on your crypto income: <em>" + A + r"</em>$", "توهان جي ڪرپٽو آمدني تي ٽيڪس: <em>$1</em>"),
    (r"^Tax on your crypto: <em>" + A + r"</em>$", "توهان جي ڪرپٽو تي ٽيڪس: <em>$1</em>"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\. (.+)$", "$1 جي نفعي تي 30% ٽيڪس$2. $4"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\.$", "$1 جي نفعي تي 30% ٽيڪس$2."),
    (r"^, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate$", "، ۽ توهان جي سليب جي شرح تي $1 جي اسٽيڪنگ، مائننگ، ايئر ڊراپ يا تحفن جي آمدني تي ٽيڪس"),
    (r"^After TDS of " + A + r" you pay " + A + r"\.$", "$1 جي TDS کان پوءِ توهان $2 ڀريو ٿا."),
    (r"^TDS of " + A + r" is more than the tax: expect a refund of " + A + r"\.$", "$1 جو TDS ٽيڪس کان وڌيڪ آهي: $2 جو ريفنڊ ملڻ گهرجي."),
    (r"^My crypto tax for (\d{4}-\d{2}): " + A + r" \(30% on " + A + r" of gains\)\.$", "$1 لاءِ منهنجو ڪرپٽو ٽيڪس: $2 ($3 جي نفعي تي 30%)."),
]
