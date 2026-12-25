"""Dogri page doi/crypto-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/global_equity.py (the form), static/t/gle-crypto.js with t/gle-core.js."""
import config as C

from tools.i18n.doi.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="क्रिप्टो टैक्स कैलकुलेटर",
    title=f"क्रिप्टो टैक्स कैलकुलेटर: 30% टैक्स, 1% TDS, डोगरी च, {Y} | {C.SITE_NAME}",
    desc="क्रिप्टो दी बिक्री पाओ: हर लाभ पर 30% टैक्स, सिर्फ लागत घटदी ऐ, घाटे दा कोई समायोजन नेईं, 1% TDS दा क्रेडिट, ते स्टेकिंग, माइनिंग, एयरड्रॉप ते तोहफे।",
    blurb="हर क्रिप्टो लाभ पर 30%, घाटे दा कोई समायोजन नेईं, 1% TDS दा क्रेडिट, स्टेकिंग ते तोहफे।",
    h1="क्रिप्टो टैक्स कैलकुलेटर",
    lede="क्रिप्टो ते दूई वर्चुअल डिजिटल एसेट (VDA) दे लाभ पर सिद्धा 30% टैक्स लगदा ऐ, ते सिर्फ खरीदने दी लागत घटदी ऐ। इक कॉइन दा घाटा "
         "दूए कॉइन दे लाभ थमां, जां कुसै ते आमदनी थमां नेईं घटदा। अपनी बिक्री पाओ ते दिक्खो किन्ना टैक्स लगदा ऐ, केह्ड़ा घाटा बेकार जंदा ऐ ते किन्ने TDS दा क्रेडिट मिलदा ऐ।",
    small="इक निवासी व्यक्ति आस्तै जेह्ड़ा क्रिप्टो गी निवेश मनदा ऐ (लाभ पर 30%)। स्टेकिंग, माइनिंग ते एयरड्रॉप गी मिलने आह्ले दिन दी कीमत पर "
          "स्लैब दर आह्ली आमदनी मन्नेआ गेआ ऐ; कानून च इसदा बक्खरा नियम नेईं ऐ ते कोई CA माइनिंग गी कारोबार दी आमदनी मन्नी सकदा ऐ। 1% TDS कुल बिक्री पर "
          "अनुमानित ऐ; एक्सचेंज हर सौदे पर बक्खरा कट्टदे न। " + SHORT,
    secs=[("क्रिप्टो पर टैक्स कियां लगदा ऐ", [
        "लाभ पर 30%: वर्चुअल डिजिटल एसेट बेचने दी आमदनी पर 30% टैक्स (धारा 115BBH, नमें अधिनियम च बी), कन्नै 4% उपकर (cess) ते अधिभार (surcharge) जेकर लग्गे। "
        "एह् स्लैब च नेईं जुड़दा, इस करी ₹12 लाख तगर दी छूट (rebate) इसगी नेईं ढकदी।",
        "सिर्फ लागत घटदी ऐ: लाभ = जेह्ड़ा मिलेआ घटा जेह्ड़ा दित्ता, खरीदने दी फीस लागत च शामिल। बेचने दी एक्सचेंज फीस, गैस फीस, इंटरनेट ते बिजली नेईं घटदे।",
        "घाटा बेकार जंदा ऐ: कुसै सौदे दा घाटा कुसै दूई आमदनी थमां, इत्थें तगर जे दूए क्रिप्टो दे लाभ थमां बी नेईं घटदा, ते अग्गें बी नेईं जंदा। हर बिक्री बक्खरा ऐ।",
        "बिक्री पर 1% TDS: एक्सचेंज, जां सिद्धे सौदे च खरीदार, बिक्री दी रकम दा 1% कट्टदा ऐ (धारा 194S, हून 393(1))। एह् क्रेडिट ऐ, बक्खरा टैक्स नेईं: "
        "एह् तुंदे टैक्स थमां घटदा ऐ जां रिफंड होंदा ऐ।",
        "Schedule VDA च दस्सो: ITR-2 जां ITR-3 भरो। हर बिक्री दी तरीकां, लागत, बिक्री दी रकम ते आमदनी बतानी होंदी ऐ। ITR-1 ते ITR-4 नेईं चलदे।"]),
          ("स्टेकिंग, माइनिंग, एयरड्रॉप ते तोहफे", [
        "स्टेकिंग, माइनिंग ते एयरड्रॉप: इंदा बक्खरा नियम नेईं ऐ। आम राय ऐ जे मिलने आह्ले दिन दी कीमत स्लैब दर पर आमदनी ऐ, ते उऐ बाद च बेचने पर तुंदी लागत बनदी ऐ। "
        "रकम बड्डी होऐ तां CA थमां पुच्छो।",
        "क्रिप्टो दे तोहफे: रिश्तेदारें थमां मिले तोहफें पर टैक्स नेईं। कुसै ते थमां मिलेआ क्रिप्टो दूई संपत्ति (जियां गहने जां शेयर) गिनेआ जंदा ऐ: साल च "
        "इंदा कुल ₹50,000 शा उप्पर जा तां पूरा स्लैब दर पर टैक्स जोग ऐ। पैसे दे तोहफें दी अपनी ₹50,000 दी सीमा ऐ।",
        "इक कॉइन गी दूए थमां बदलना उस दिन दी कीमत पर पैह्लें कॉइन दी बिक्री ऐ।",
        "₹50,000 दी TDS सीमा छूट नेईं ऐ: इसदे उप्पर गै एक्सचेंज 1% कट्टना शुरू करदा ऐ। 30% टैक्स लाभ दे पैह्लें रुपये थमां लगदा ऐ, चाहे तुसें इक दिन रक्खेआ होऐ जां दस साल।"])])

W = {}

E = {
    # crypto-tax-calculator: the form (tools/global_equity.py)
    "One row for each asset you sold or swapped for another coin.": "बेची गेई, जां दूए कॉइन थमां बदली गेई, हर एसेट दी इक पंक्ति।",
    "Add a sale": "बिक्री जोड़ो", "Asset": "एसेट", "Bitcoin, an NFT or a token. Only for your own reference": "बिटकॉइन, कोई NFT जां टोकन। सिर्फ तुंदी पहचान आस्तै",
    "Bought for": "खरीद दी रकम", "What you paid for what you sold": "जेह्ड़ा बेचेआ उसदे आस्तै तुसें किन्ना दित्ता",
    "Sold for": "बिक्री दी रकम", "What you got, before the fee": "तुसें गी किन्ना मिलेआ, फीस शा पैह्लें",
    "Fee when buying": "खरीददे समां दी फीस", "Counts as part of the cost": "लागत दा हिस्सा गिनी जंदी ऐ",
    "Fee when selling": "बेचदे समां दी फीस", "Not deductible: shown so you can see it is left out": "घटदी नेईं: सिर्फ एह् दस्सने आस्तै जे एह् छोड़ी गेई ऐ",
    "Staking, mining, airdrops and gifts": "स्टेकिंग, माइनिंग, एयरड्रॉप ते तोहफे",
    "Staking, mining and airdrop income": "स्टेकिंग, माइनिंग ते एयरड्रॉप दी आमदनी",
    "The value in rupees on the day you got each reward, added up": "हर इनाम मिलने आह्ले दिन दी रुपये च कीमत, जोड़ियै",
    "Gifts of crypto from people who are not relatives": "गैर-रिश्तेदारें थमां मिले क्रिप्टो दे तोहफे",
    "The value on the day, added up. Gifts from relatives are not taxed": "उस दिन दी कीमत, जोड़ियै। रिश्तेदारें दे तोहफें पर टैक्स नेईं",
    "Only if you have them": "सिर्फ जेकर होन", "TDS already deducted": "पैह्लें गै कटेआ TDS",
    "TDS limit that applies to you": "तुस पर लागू TDS सीमा", "₹50,000 a year (most people)": "साल च ₹50,000 (मते सारे लोक)", "₹10,000 a year": "साल च ₹10,000",
    "₹50,000 for individuals and HUFs without business income, or with business turnover up to ₹1 crore (profession ₹50 lakh); ₹10,000 for others":
        "बिना कारोबारी आमदनी आह्ले व्यक्ति ते HUF, जां ₹1 करोड़ तगर टर्नओवर (पेशे च ₹50 लाख) आह्लें आस्तै ₹50,000; बाकी सब आस्तै ₹10,000",
    "TDS shown in Form 26AS or your AIS": "Form 26AS जां तुंदे AIS च दस्सी TDS", "Blank: 1% of your sales is estimated": "खाल्ली: तुंदी बिक्री दा 1% अनुमान लाया जंदा ऐ",
    "Your other income": "तुंदी दूई आमदनी", "For the year, before the standard deduction. Blank if none": "साल दा, मानक कटौती शा पैह्लें। नेईं होऐ तां खाल्ली",
    "Interest, rent after its 30% deduction, business profit": "ब्याज, 30% कटौती दे बाद कराया, कारोबार दा मुनाफा",
    "Your regime": "तुंदी व्यवस्था", "60 and 80 change the old regime only": "60 ते 80 दी उमर सिर्फ परानी व्यवस्था बदलदी ऐ",
    "Deductions in the old regime": "परानी व्यवस्था च कटौतियां", "80C, 80D and the rest. Ignored in the new regime": "80C, 80D ते बाकी। नमीं व्यवस्था च नेईं गिनी जंदियां", "80C, 80D and the rest (now sections 123 to 154). Ignored in the new regime": "80C, 80D ते बाकी (हून धारा 123 थमां 154)। नमीं व्यवस्था च नेईं गिनी जंदियां",
    "Used to find the tax rate your gains meet. You are taken to be resident in India.": "एह् पता करने आस्तै जे तुंदे लाभ केह्ड़े टैक्स दर पर औंदे न। तुसें गी भारत दा निवासी मन्नेआ गेआ ऐ।",
    # crypto-tax-calculator: results (static/t/gle-crypto.js)
    "Add your crypto sales to see the tax.": "टैक्स दिक्खने आस्तै अपनी क्रिप्टो बिक्री जोड़ो।",
    "Crypto received as a gift counts as other property, like jewellery or shares: ₹50,000 or less of it in a year from people who aren’t relatives is not taxed. Money gifts have their own ₹50,000 limit. Add your trades, or staking, mining or airdrop income, to see tax.":
        "तोहफे च मिलेआ क्रिप्टो दूई संपत्ति गिनेआ जंदा ऐ, जियां गहने जां शेयर: गैर-रिश्तेदारें थमां साल च ₹50,000 जां घट्ट पर टैक्स नेईं। पैसे दे तोहफें दी अपनी "
        "₹50,000 दी सीमा ऐ। टैक्स दिक्खने आस्तै अपने सौदे, जां स्टेकिंग, माइनिंग जां एयरड्रॉप दी आमदनी पाओ।",
    "Add each sale: what you paid and what you got. A trade with neither adds nothing. You can also enter staking, mining or airdrop income.":
        "हर बिक्री जोड़ो: तुसें किन्ना दित्ता ते किन्ना मिलेआ। जिस सौदे च दौनें नेईं होन, ओह् किश नेईं जोड़दा। तुस स्टेकिंग, माइनिंग जां एयरड्रॉप दी आमदनी बी पाई सकदे ओ।",
    "Cost is what you paid. Nothing else is deducted": "लागत उऐ ऐ जेह्ड़ा तुसें दित्ता। ते किश नेईं घटदा",
    "Gains that are taxed": "टैक्स जोग लाभ", "Every trade that made money, added up. A trade that lost counts as nil": "मुनाफे आह्ला हर सौदा, जोड़ियै। घाटे आह्ला सौदा शून्य गिनेआ जंदा ऐ",
    "Losses ignored": "छोड़े गे घाटे", "They can’t be set off against any gain or carried forward": "एह् कुसै लाभ थमां नेईं घटदे ते अग्गें बी नेईं जंदे",
    "Tax on the gains at 30%": "लाभ पर 30% टैक्स", "Flat rate, no slab, no exemption, no rebate": "सिद्धी दर, कोई स्लैब नेईं, कोई छूट जां rebate नेईं",
    "Tax on staking, mining, airdrops and gifts": "स्टेकिंग, माइनिंग, एयरड्रॉप ते तोहफें पर टैक्स",
    "Added to your other income and taxed at your slab rate": "तुंदी दूई आमदनी च जुड़ियै तुंदी स्लैब दर पर टैक्स",
    "Total extra tax": "कुल अतिरिक्त टैक्स",
    "The tax with your crypto, less the tax without it (includes surcharge and 4% cess)": "क्रिप्टो कन्नै टैक्स, घटा उसदे बिना टैक्स (अधिभार ते 4% उपकर समेत)",
    "Less TDS deducted (from your statement)": "घटा: कटेआ TDS (तुंदे स्टेटमेंट थमां)", "Less 1% TDS (estimated)": "घटा: 1% TDS (अनुमानित)",
    "As shown in Form 26AS or your AIS": "जनेहा Form 26AS जां तुंदे AIS च दस्सी ऐ", "Refund due": "मिलने आह्ला रिफंड",
    "Losses don’t offset gains.": "घाटे लाभ थमां नेईं घटदे।", "No tax, and no relief.": "नेईं टैक्स, नेईं राहत।",
    "<b>No tax, and no relief.</b> A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "<b>नेईं टैक्स, नेईं राहत।</b> क्रिप्टो दा घाटा तनखाह, शेयर जां दूए क्रिप्टो थमां नेईं घटदा, ते अग्गें बी नेईं जंदा।",
    "A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "क्रिप्टो दा घाटा तनखाह, शेयर जां दूए क्रिप्टो थमां नेईं घटदा, ते अग्गें बी नेईं जंदा।",
    "Fees you paid on selling, are not deducted: only the cost of buying counts. The TDS and the 30% are on the sale value and the gain.":
        "बेचदे समां दित्ती फीस नेईं घटदी: सिर्फ खरीद दी लागत गिनी जंदी ऐ। TDS बिक्री दी रकम पर ते 30% लाभ पर ऐ।",
    "An exchange that handles the trade deducts the 1% TDS and shows it in Form 26AS and your AIS. Use the figure there; each trade can be deducted separately, so the estimate above is rough.":
        "सौदा कराने आह्ला एक्सचेंज 1% TDS कट्टदा ऐ ते ओह् Form 26AS ते तुंदे AIS च लभदा ऐ। उत्थें गै दा आंकड़ा लैओ; हर सौदे पर बक्खरा थमां कटी सकदा ऐ, इस करी उप्पर दा अनुमान मोटा ऐ।",
    "No tax on your crypto this year": "इस साल तुंदे क्रिप्टो पर कोई टैक्स नेईं", "Taxed at your slab rate, not 30%.": "30% पर नेईं, तुंदी स्लैब दर पर टैक्स।",
    "Advance tax on the gain": "लाभ पर अग्रिम टैक्स", "Which ITR form to file": "केह्ड़ा ITR फॉर्म भरो",
    "Tax on more than one house": "इक शा मता मकानें पर टैक्स", "Home loan tax benefit": "होम लोन थमां टैक्स लाभ",
    "A rate above 100% is not allowed here, so we used 100%.": "इत्थें 100% शा मता दी दर नेईं चलदी, इस करी असें 100% लैता।",
    "Trade": "सौदा", "Tax at 30%": "30% पर टैक्स", "Taxed gains": "टैक्स जोग लाभ",
    "Tax on gains": "लाभ पर टैक्स", "Tax on staking, mining, airdrops, gifts": "स्टेकिंग, माइनिंग, एयरड्रॉप, तोहफें पर टैक्स", "TDS credit": "TDS क्रेडिट",
}

P = [
    # crypto-tax-calculator
    (r"^(.+): sold for " + A + r" less cost " + A + r"$", "$1: $2 च बेचेआ, घटा लागत $3"),
    (r"^Cost is what you paid " + A + r" plus " + A + r" fee on buying$", "लागत: तुंदा दित्ता $1 ते खरीद दी फीस $2"),
    (r"^1% of what you sold for, once sales cross " + A + r" a year$", "बिक्री दी रकम दा 1%, जदूं साल च बिक्री $1 शा उप्पर जा"),
    (r"^<b>Losses don’t offset gains\.</b> You pay 30% on " + A + r" of gains although you lost " + A
     + r" on other trades\. If losses could be set off you would pay " + A + r"; the rule costs you " + A + r"\.$",
     "<b>घाटे लाभ थमां नेईं घटदे।</b> दूए सौदें च $2 गंवाने दे बावजूद तुस $1 दे लाभ पर 30% भरदे ओ। घाटा घटी सकदा तां तुस $3 भरदे; एह् नियम तुसें गी $4 दा पौंदा ऐ।"),
    (r"^You pay 30% on " + A + r" of gains although you lost " + A + r" on other trades\. If losses could be set off you would pay " + A
     + r"; the rule costs you " + A + r"\.$",
     "दूए सौदें च $2 गंवाने दे बावजूद तुस $1 दे लाभ पर 30% भरदे ओ। घाटा घटी सकदा तां तुस $3 भरदे; एह् नियम तुसें गी $4 दा पौंदा ऐ।"),
    (r"^Fees you paid on selling, " + A + r" here, are not deducted: only the cost of buying counts\. The TDS and the 30% are on the sale value and the gain\.$",
     "बेचदे समां दित्ती फीस, इत्थें $1, नेईं घटदी: सिर्फ खरीद दी लागत गिनी जंदी ऐ। TDS बिक्री दी रकम पर ते 30% लाभ पर ऐ।"),
    (r"^Gifts of " + A + r" in crypto from people who aren’t relatives are ₹50,000 or less in the year, so no tax\. Crypto counts as other property: "
     r"add any jewellery, shares or similar gifts from them in the year to this total; money gifts have their own ₹50,000 limit\. Gifts from relatives are never taxed\.$",
     "गैर-रिश्तेदारें थमां क्रिप्टो च मिले $1 दे तोहफे साल च ₹50,000 जां घट्ट न, इस करी कोई टैक्स नेईं। क्रिप्टो दूई संपत्ति गिनेआ जंदा ऐ: साल च उंदे थमां मिले गहने, "
     "शेयर जां ऐसे तोहफे इस जोड़ी च मलाओ; पैसे दे तोहफें दी अपनी ₹50,000 दी सीमा ऐ। रिश्तेदारें दे तोहफें पर कदें टैक्स नेईं।"),
    (r"^Tax on your crypto income: <em>" + A + r"</em>$", "तुंदी क्रिप्टो आमदनी पर टैक्स: <em>$1</em>"),
    (r"^Tax on your crypto: <em>" + A + r"</em>$", "तुंदे क्रिप्टो पर टैक्स: <em>$1</em>"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\. (.+)$", "$1 दे लाभ पर 30% टैक्स$2। $4"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\.$", "$1 दे लाभ पर 30% टैक्स$2।"),
    (r"^, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate$", ", ते तुंदी स्लैब दर पर $1 दी स्टेकिंग, माइनिंग, एयरड्रॉप जां तोहफें दी आमदनी पर टैक्स"),
    (r"^After TDS of " + A + r" you pay " + A + r"\.$", "$1 दे TDS दे बाद तुस $2 भरदे ओ।"),
    (r"^TDS of " + A + r" is more than the tax: expect a refund of " + A + r"\.$", "$1 दा TDS टैक्स शा मता ऐ: $2 दा रिफंड मिलना चाहिदा।"),
    (r"^My crypto tax for (\d{4}-\d{2}): " + A + r" \(30% on " + A + r" of gains\)\.$", "$1 आस्तै मेरा क्रिप्टो टैक्स: $2 ($3 दे लाभ पर 30%)।"),
]
