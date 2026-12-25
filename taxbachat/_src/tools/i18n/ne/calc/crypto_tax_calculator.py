"""Nepali page hi/crypto-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/global_equity.py (the form), static/t/gle-crypto.js with t/gle-core.js."""
import config as C

from tools.i18n.ne.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="क्रिप्टो कर क्याल्कुलेटर",
    title=f"क्रिप्टो कर क्याल्कुलेटर: 30% कर, 1% TDS, नेपालीमा, {Y} | {C.SITE_NAME}",
    desc="क्रिप्टोको बिक्री हाल्नुहोस्: हरेक लाभमा 30% कर, लागत मात्र घट्छ, घाटाको कुनै मिलान हुँदैन, 1% TDS को क्रेडिट, र स्टेकिङ, माइनिङ, एयरड्रप र उपहार।",
    blurb="हरेक क्रिप्टो लाभमा 30%, घाटाको कुनै मिलान हुँदैन, 1% TDS को क्रेडिट, स्टेकिङ र उपहार।",
    h1="क्रिप्टो कर क्याल्कुलेटर",
    lede="क्रिप्टो र अन्य भर्चुअल डिजिटल एसेट (VDA) को लाभमा सिधै 30% कर लाग्छ, र किन्दाको लागत मात्र घट्छ। एउटा कोइनको घाटा "
         "अर्को कोइनको लाभबाट, वा अरू कुनै आयबाट घट्दैन। आफ्नो बिक्री हाल्नुहोस् र हेर्नुहोस् कति कर लाग्छ, कुन घाटा खेर जान्छ र कति TDS को क्रेडिट पाइन्छ।",
    small="क्रिप्टोलाई लगानी मान्ने बासिन्दा व्यक्तिका लागि (लाभमा 30%)। स्टेकिङ, माइनिङ र एयरड्रपलाई पाएको दिनको मूल्यमा "
          "स्ल्याब दरको आय मानिएको छ; कानुनमा यसको छुट्टै नियम छैन र कुनै CA ले माइनिङलाई व्यवसायको आय मान्न सक्छन्। 1% TDS कुल बिक्रीमा "
          "अनुमानित हो; एक्सचेन्जले हरेक सौदामा छुट्टै काट्छन्। " + SHORT,
    secs=[("क्रिप्टोमा कर कसरी लाग्छ", [
        "लाभमा 30%: भर्चुअल डिजिटल एसेट बेच्दाको आयमा 30% कर (धारा 115BBH, नयाँ ऐनमा पनि), साथमा 4% उपकर (cess) र लागेमा अधिभार (surcharge)। "
        "यो स्ल्याबमा जोडिँदैन, त्यसैले ₹12 लाखसम्मको छुट (rebate) ले यसलाई ढाक्दैन।",
        "लागत मात्र घट्छ: लाभ = पाएको घटाउ तिरेको, किन्दाको शुल्क लागतमा समावेश। बेच्दाको एक्सचेन्ज शुल्क, ग्यास शुल्क, इन्टरनेट र बिजुली घट्दैनन्।",
        "घाटा खेर जान्छ: कुनै सौदाको घाटा अरू कुनै आयबाट, अर्को क्रिप्टोको लाभबाट समेत घट्दैन, र अगाडि पनि सर्दैन। हरेक बिक्री छुट्टै हो।",
        "बिक्रीमा 1% TDS: एक्सचेन्ज, वा सिधा सौदामा किन्ने व्यक्तिले, बिक्री रकमको 1% काट्छ (धारा 194S, अब 393(1))। यो क्रेडिट हो, छुट्टै कर होइन: "
        "यो तपाईंको करबाट घट्छ वा रिफन्ड हुन्छ।",
        "Schedule VDA मा देखाउनुहोस्: ITR-2 वा ITR-3 भर्नुहोस्। हरेक बिक्रीका मिति, लागत, बिक्री रकम र आय बताउनुपर्छ। ITR-1 र ITR-4 चल्दैनन्।"]),
          ("स्टेकिङ, माइनिङ, एयरड्रप र उपहार", [
        "स्टेकिङ, माइनिङ र एयरड्रप: यिनको छुट्टै नियम छैन। सामान्य धारणा के हो भने पाएको दिनको मूल्य स्ल्याब दरमा आय हो, र त्यही पछि बेच्दा तपाईंको लागत बन्छ। "
        "रकम ठूलो भए CA लाई सोध्नुहोस्।",
        "क्रिप्टोका उपहार: नातेदारबाट पाएका उपहारमा कर लाग्दैन। अरू कसैबाट पाएको क्रिप्टो अन्य सम्पत्ति (जस्तै गहना वा सेयर) मा गनिन्छ: वर्षमा "
        "यिनको जम्मा ₹50,000 भन्दा माथि पुगे पूरै स्ल्याब दरमा करयोग्य हुन्छ। पैसाका उपहारको आफ्नै ₹50,000 को सीमा छ।",
        "एउटा कोइनलाई अर्कोसँग साट्नु त्यो दिनको मूल्यमा पहिलो कोइनको बिक्री हो।",
        "₹50,000 को TDS सीमा छुट होइन: यसभन्दा माथि मात्र एक्सचेन्जले 1% काट्न थाल्छ। 30% कर लाभको पहिलो रुपैयाँदेखि लाग्छ, तपाईंले एक दिन राख्नुभयो कि दस वर्ष।"])])

W = {}

E = {
    # crypto-tax-calculator: the form (tools/global_equity.py)
    "One row for each asset you sold or swapped for another coin.": "बेचिएको, वा अर्को कोइनसँग साटिएको, हरेक एसेटको एउटा पङ्क्ति।",
    "Add a sale": "बिक्री थप्नुहोस्", "Asset": "एसेट", "Bitcoin, an NFT or a token. Only for your own reference": "बिटकोइन, कुनै NFT वा टोकन। तपाईंको चिनारीका लागि मात्र",
    "Bought for": "खरिद रकम", "What you paid for what you sold": "बेचेको कुराका लागि तपाईंले कति तिर्नुभयो",
    "Sold for": "बिक्री रकम", "What you got, before the fee": "तपाईंले कति पाउनुभयो, शुल्कअघि",
    "Fee when buying": "किन्दाको शुल्क", "Counts as part of the cost": "लागतको भाग गनिन्छ",
    "Fee when selling": "बेच्दाको शुल्क", "Not deductible: shown so you can see it is left out": "घट्दैन: यो छोडिएको छ भनेर देखाउन मात्र",
    "Staking, mining, airdrops and gifts": "स्टेकिङ, माइनिङ, एयरड्रप र उपहार",
    "Staking, mining and airdrop income": "स्टेकिङ, माइनिङ र एयरड्रपको आय",
    "The value in rupees on the day you got each reward, added up": "हरेक इनाम पाएको दिनको रुपैयाँमा मूल्य, जोडेर",
    "Gifts of crypto from people who are not relatives": "गैर-नातेदारबाट पाएका क्रिप्टो उपहार",
    "The value on the day, added up. Gifts from relatives are not taxed": "त्यो दिनको मूल्य, जोडेर। नातेदारका उपहारमा कर लाग्दैन",
    "Only if you have them": "भए मात्र", "TDS already deducted": "पहिल्यै काटिएको TDS",
    "TDS limit that applies to you": "तपाईंमा लागू हुने TDS सीमा", "₹50,000 a year (most people)": "वर्षमा ₹50,000 (धेरैजसो मानिस)", "₹10,000 a year": "वर्षमा ₹10,000",
    "₹50,000 for individuals and HUFs without business income, or with business turnover up to ₹1 crore (profession ₹50 lakh); ₹10,000 for others":
        "व्यवसायको आय नभएका व्यक्ति र HUF, वा ₹1 करोडसम्म कारोबार (पेसामा ₹50 लाख) भएकाका लागि ₹50,000; बाँकी सबैका लागि ₹10,000",
    "TDS shown in Form 26AS or your AIS": "Form 26AS वा तपाईंको AIS मा देखिएको TDS", "Blank: 1% of your sales is estimated": "खाली: तपाईंको बिक्रीको 1% अनुमान गरिन्छ",
    "Your other income": "तपाईंको अन्य आय", "For the year, before the standard deduction. Blank if none": "वर्षको, मानक कटौतीअघि। छैन भने खाली",
    "Interest, rent after its 30% deduction, business profit": "ब्याज, 30% कटौतीपछिको भाडा, व्यवसायको नाफा",
    "Your regime": "तपाईंको व्यवस्था", "60 and 80 change the old regime only": "60 र 80 को उमेरले पुरानो व्यवस्था मात्र बदल्छ",
    "Deductions in the old regime": "पुरानो व्यवस्थामा कटौतीहरू", "80C, 80D and the rest. Ignored in the new regime": "80C, 80D र बाँकी। नयाँ व्यवस्थामा गनिँदैनन्", "80C, 80D and the rest (now sections 123 to 154). Ignored in the new regime": "80C, 80D र बाँकी (अब धारा 123 देखि 154)। नयाँ व्यवस्थामा गनिँदैनन्",
    "Used to find the tax rate your gains meet. You are taken to be resident in India.": "तपाईंका लाभ कुन कर दरमा पर्छन् भनेर पत्ता लगाउन। तपाईंलाई भारतको बासिन्दा मानिएको छ।",
    # crypto-tax-calculator: results (static/t/gle-crypto.js)
    "Add your crypto sales to see the tax.": "कर हेर्न आफ्नो क्रिप्टो बिक्री थप्नुहोस्।",
    "Crypto received as a gift counts as other property, like jewellery or shares: ₹50,000 or less of it in a year from people who aren’t relatives is not taxed. Money gifts have their own ₹50,000 limit. Add your trades, or staking, mining or airdrop income, to see tax.":
        "उपहारमा पाएको क्रिप्टो अन्य सम्पत्तिमा गनिन्छ, जस्तै गहना वा सेयर: गैर-नातेदारबाट वर्षमा ₹50,000 वा कममा कर लाग्दैन। पैसाका उपहारको आफ्नै "
        "₹50,000 को सीमा छ। कर हेर्न आफ्ना सौदा, वा स्टेकिङ, माइनिङ वा एयरड्रपको आय हाल्नुहोस्।",
    "Add each sale: what you paid and what you got. A trade with neither adds nothing. You can also enter staking, mining or airdrop income.":
        "हरेक बिक्री थप्नुहोस्: तपाईंले कति तिर्नुभयो र कति पाउनुभयो। जुन सौदामा दुवै छैनन्, त्यसले केही जोड्दैन। तपाईं स्टेकिङ, माइनिङ वा एयरड्रपको आय पनि हाल्न सक्नुहुन्छ।",
    "Cost is what you paid. Nothing else is deducted": "लागत भनेको तपाईंले तिरेको रकम हो। अरू केही घट्दैन",
    "Gains that are taxed": "करयोग्य लाभ", "Every trade that made money, added up. A trade that lost counts as nil": "नाफा भएका हरेक सौदा, जोडेर। घाटा भएको सौदा शून्य गनिन्छ",
    "Losses ignored": "छोडिएका घाटा", "They can’t be set off against any gain or carried forward": "यी कुनै लाभबाट घट्दैनन् र अगाडि पनि सर्दैनन्",
    "Tax on the gains at 30%": "लाभमा 30% कर", "Flat rate, no slab, no exemption, no rebate": "सिधा दर, कुनै स्ल्याब छैन, कुनै छुट वा rebate छैन",
    "Tax on staking, mining, airdrops and gifts": "स्टेकिङ, माइनिङ, एयरड्रप र उपहारमा कर",
    "Added to your other income and taxed at your slab rate": "तपाईंको अन्य आयमा जोडिएर तपाईंको स्ल्याब दरमा कर",
    "Total extra tax": "कुल थप कर",
    "The tax with your crypto, less the tax without it (includes surcharge and 4% cess)": "क्रिप्टोसहितको कर, घटाउ क्रिप्टोबिनाको कर (अधिभार र 4% उपकरसहित)",
    "Less TDS deducted (from your statement)": "घटाउ: काटिएको TDS (तपाईंको विवरणबाट)", "Less 1% TDS (estimated)": "घटाउ: 1% TDS (अनुमानित)",
    "As shown in Form 26AS or your AIS": "Form 26AS वा तपाईंको AIS मा देखिएअनुसार", "Refund due": "पाउने रिफन्ड",
    "Losses don’t offset gains.": "घाटा लाभबाट घट्दैन।", "No tax, and no relief.": "न कर, न राहत।",
    "<b>No tax, and no relief.</b> A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "<b>न कर, न राहत।</b> क्रिप्टोको घाटा तलब, सेयर वा अर्को क्रिप्टोबाट घट्दैन, र अगाडि पनि सर्दैन।",
    "A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "क्रिप्टोको घाटा तलब, सेयर वा अर्को क्रिप्टोबाट घट्दैन, र अगाडि पनि सर्दैन।",
    "Fees you paid on selling, are not deducted: only the cost of buying counts. The TDS and the 30% are on the sale value and the gain.":
        "बेच्दा तिरेको शुल्क घट्दैन: खरिदको लागत मात्र गनिन्छ। TDS बिक्री रकममा र 30% लाभमा हो।",
    "An exchange that handles the trade deducts the 1% TDS and shows it in Form 26AS and your AIS. Use the figure there; each trade can be deducted separately, so the estimate above is rough.":
        "सौदा गराउने एक्सचेन्जले 1% TDS काट्छ र त्यो Form 26AS र तपाईंको AIS मा देखिन्छ। त्यहीँको अङ्क लिनुहोस्; हरेक सौदामा छुट्टै काटिन सक्छ, त्यसैले माथिको अनुमान मोटामोटी हो।",
    "No tax on your crypto this year": "यस वर्ष तपाईंको क्रिप्टोमा कुनै कर छैन", "Taxed at your slab rate, not 30%.": "30% मा होइन, तपाईंको स्ल्याब दरमा कर।",
    "Advance tax on the gain": "लाभमा अग्रिम कर", "Which ITR form to file": "कुन ITR फारम भर्ने",
    "Tax on more than one house": "एकभन्दा बढी घरमा कर", "Home loan tax benefit": "घर ऋणबाट कर लाभ",
    "A rate above 100% is not allowed here, so we used 100%.": "यहाँ 100% भन्दा बढीको दर चल्दैन, त्यसैले हामीले 100% लियौँ।",
    "Trade": "सौदा", "Tax at 30%": "30% मा कर", "Taxed gains": "करयोग्य लाभ",
    "Tax on gains": "लाभमा कर", "Tax on staking, mining, airdrops, gifts": "स्टेकिङ, माइनिङ, एयरड्रप, उपहारमा कर", "TDS credit": "TDS क्रेडिट",
}

P = [
    # crypto-tax-calculator
    (r"^(.+): sold for " + A + r" less cost " + A + r"$", "$1: $2 मा बेचेको, घटाउ लागत $3"),
    (r"^Cost is what you paid " + A + r" plus " + A + r" fee on buying$", "लागत: तपाईंले तिरेको $1 र खरिद शुल्क $2"),
    (r"^1% of what you sold for, once sales cross " + A + r" a year$", "बिक्री रकमको 1%, वर्षमा बिक्री $1 भन्दा माथि पुगेपछि"),
    (r"^<b>Losses don’t offset gains\.</b> You pay 30% on " + A + r" of gains although you lost " + A
     + r" on other trades\. If losses could be set off you would pay " + A + r"; the rule costs you " + A + r"\.$",
     "<b>घाटा लाभबाट घट्दैन।</b> अन्य सौदामा $2 गुमाए पनि तपाईं $1 को लाभमा 30% तिर्नुहुन्छ। घाटा घटाउन मिल्थ्यो भने तपाईं $3 तिर्नुहुन्थ्यो; यो नियमले तपाईंलाई $4 पर्छ।"),
    (r"^You pay 30% on " + A + r" of gains although you lost " + A + r" on other trades\. If losses could be set off you would pay " + A
     + r"; the rule costs you " + A + r"\.$",
     "अन्य सौदामा $2 गुमाए पनि तपाईं $1 को लाभमा 30% तिर्नुहुन्छ। घाटा घटाउन मिल्थ्यो भने तपाईं $3 तिर्नुहुन्थ्यो; यो नियमले तपाईंलाई $4 पर्छ।"),
    (r"^Fees you paid on selling, " + A + r" here, are not deducted: only the cost of buying counts\. The TDS and the 30% are on the sale value and the gain\.$",
     "बेच्दा तिरेको शुल्क, यहाँ $1, घट्दैन: खरिदको लागत मात्र गनिन्छ। TDS बिक्री रकममा र 30% लाभमा हो।"),
    (r"^Gifts of " + A + r" in crypto from people who aren’t relatives are ₹50,000 or less in the year, so no tax\. Crypto counts as other property: "
     r"add any jewellery, shares or similar gifts from them in the year to this total; money gifts have their own ₹50,000 limit\. Gifts from relatives are never taxed\.$",
     "गैर-नातेदारबाट क्रिप्टोमा पाएका $1 का उपहार वर्षमा ₹50,000 वा कम छन्, त्यसैले कुनै कर लाग्दैन। क्रिप्टो अन्य सम्पत्तिमा गनिन्छ: वर्षमा उनीहरूबाट पाएका गहना, "
     "सेयर वा यस्ता उपहार यो जोडमा मिलाउनुहोस्; पैसाका उपहारको आफ्नै ₹50,000 को सीमा छ। नातेदारका उपहारमा कहिल्यै कर लाग्दैन।"),
    (r"^Tax on your crypto income: <em>" + A + r"</em>$", "तपाईंको क्रिप्टो आयमा कर: <em>$1</em>"),
    (r"^Tax on your crypto: <em>" + A + r"</em>$", "तपाईंको क्रिप्टोमा कर: <em>$1</em>"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\. (.+)$", "$1 को लाभमा 30% कर$2। $4"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\.$", "$1 को लाभमा 30% कर$2।"),
    (r"^, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate$", ", र तपाईंको स्ल्याब दरमा $1 को स्टेकिङ, माइनिङ, एयरड्रप वा उपहारको आयमा कर"),
    (r"^After TDS of " + A + r" you pay " + A + r"\.$", "$1 को TDS पछि तपाईं $2 तिर्नुहुन्छ।"),
    (r"^TDS of " + A + r" is more than the tax: expect a refund of " + A + r"\.$", "$1 को TDS करभन्दा बढी छ: $2 को रिफन्ड पाउनुपर्छ।"),
    (r"^My crypto tax for (\d{4}-\d{2}): " + A + r" \(30% on " + A + r" of gains\)\.$", "$1 का लागि मेरो क्रिप्टो कर: $2 ($3 को लाभमा 30%)।"),
]
