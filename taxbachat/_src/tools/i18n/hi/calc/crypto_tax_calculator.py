"""Hindi page hi/crypto-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/global_equity.py (the form), static/t/gle-crypto.js with t/gle-core.js."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="क्रिप्टो कर कैलकुलेटर",
    title=f"क्रिप्टो कर कैलकुलेटर: 30% कर, 1% TDS, हिन्दी में, {Y} | {C.SITE_NAME}",
    desc="क्रिप्टो की बिक्री डालें: हर लाभ पर 30% कर, सिर्फ़ लागत घटती है, घाटे का कोई समायोजन नहीं, 1% TDS का क्रेडिट, और स्टेकिंग, माइनिंग, एयरड्रॉप और तोहफ़े।",
    blurb="हर क्रिप्टो लाभ पर 30%, घाटे का कोई समायोजन नहीं, 1% TDS का क्रेडिट, स्टेकिंग और तोहफ़े।",
    h1="क्रिप्टो कर कैलकुलेटर",
    lede="क्रिप्टो और दूसरी वर्चुअल डिजिटल एसेट (VDA) के लाभ पर सीधा 30% कर लगता है, और सिर्फ़ ख़रीदने की लागत घटती है। एक कॉइन का घाटा "
         "दूसरे कॉइन के लाभ से, या किसी और आय से नहीं घटता। अपनी बिक्री डालें और देखें कितना कर लगता है, कौन सा घाटा बेकार जाता है और कितने TDS का क्रेडिट मिलता है।",
    small="एक निवासी व्यक्ति के लिए जो क्रिप्टो को निवेश मानता है (लाभ पर 30%)। स्टेकिंग, माइनिंग और एयरड्रॉप को मिलने वाले दिन की क़ीमत पर "
          "स्लैब दर वाली आय माना गया है; क़ानून में इसका अलग नियम नहीं है और कोई CA माइनिंग को कारोबार की आय मान सकता है। 1% TDS कुल बिक्री पर "
          "अनुमानित है; एक्सचेंज हर सौदे पर अलग काटते हैं। " + SHORT,
    secs=[("क्रिप्टो पर कर कैसे लगता है", [
        "लाभ पर 30%: वर्चुअल डिजिटल एसेट बेचने की आय पर 30% कर (धारा 115BBH, नए अधिनियम में भी), साथ में 4% उपकर (cess) और अधिभार (surcharge) अगर लगे। "
        "यह स्लैब में नहीं जुड़ता, इसलिए ₹12 लाख तक की छूट (rebate) इसे नहीं ढकती।",
        "सिर्फ़ लागत घटती है: लाभ = जो मिला घटा जो दिया, ख़रीदने की फ़ीस लागत में शामिल। बेचने की एक्सचेंज फ़ीस, गैस फ़ीस, इंटरनेट और बिजली नहीं घटते।",
        "घाटा बेकार जाता है: किसी सौदे का घाटा किसी दूसरी आय से, यहाँ तक कि दूसरे क्रिप्टो के लाभ से भी नहीं घटता, और आगे भी नहीं जाता। हर बिक्री अलग है।",
        "बिक्री पर 1% TDS: एक्सचेंज, या सीधे सौदे में ख़रीदार, बिक्री की रकम का 1% काटता है (धारा 194S, अब 393(1))। यह क्रेडिट है, अलग कर नहीं: "
        "यह आपके कर से घटता है या रिफ़ंड होता है।",
        "Schedule VDA में दिखाएँ: ITR-2 या ITR-3 भरें। हर बिक्री की तारीख़ें, लागत, बिक्री की रकम और आय बतानी होती है। ITR-1 और ITR-4 नहीं चलते।"]),
          ("स्टेकिंग, माइनिंग, एयरड्रॉप और तोहफ़े", [
        "स्टेकिंग, माइनिंग और एयरड्रॉप: इनका अलग नियम नहीं है। आम राय है कि मिलने वाले दिन की क़ीमत स्लैब दर पर आय है, और वही बाद में बेचने पर आपकी लागत बनती है। "
        "रकम बड़ी हो तो CA से पूछें।",
        "क्रिप्टो के तोहफ़े: रिश्तेदारों से मिले तोहफ़ों पर कर नहीं। किसी और से मिला क्रिप्टो दूसरी संपत्ति (जैसे गहने या शेयर) गिना जाता है: साल में "
        "इनका कुल ₹50,000 से ऊपर जाए तो पूरा स्लैब दर पर कर योग्य है। पैसे के तोहफ़ों की अपनी ₹50,000 की सीमा है।",
        "एक कॉइन को दूसरे से बदलना उस दिन की क़ीमत पर पहले कॉइन की बिक्री है।",
        "₹50,000 की TDS सीमा छूट नहीं है: इसके ऊपर ही एक्सचेंज 1% काटना शुरू करता है। 30% कर लाभ के पहले रुपये से लगता है, चाहे आपने एक दिन रखा हो या दस साल।"])])

W = {}

E = {
    # crypto-tax-calculator: the form (tools/global_equity.py)
    "One row for each asset you sold or swapped for another coin.": "बेची गई, या दूसरे कॉइन से बदली गई, हर एसेट की एक पंक्ति।",
    "Add a sale": "बिक्री जोड़ें", "Asset": "एसेट", "Bitcoin, an NFT or a token. Only for your own reference": "बिटकॉइन, कोई NFT या टोकन। सिर्फ़ आपकी पहचान के लिए",
    "Bought for": "ख़रीद की रकम", "What you paid for what you sold": "जो बेचा उसके लिए आपने कितना दिया",
    "Sold for": "बिक्री की रकम", "What you got, before the fee": "आपको कितना मिला, फ़ीस से पहले",
    "Fee when buying": "ख़रीदते समय की फ़ीस", "Counts as part of the cost": "लागत का हिस्सा गिनी जाती है",
    "Fee when selling": "बेचते समय की फ़ीस", "Not deductible: shown so you can see it is left out": "घटती नहीं: सिर्फ़ यह दिखाने के लिए कि यह छोड़ी गई है",
    "Staking, mining, airdrops and gifts": "स्टेकिंग, माइनिंग, एयरड्रॉप और तोहफ़े",
    "Staking, mining and airdrop income": "स्टेकिंग, माइनिंग और एयरड्रॉप की आय",
    "The value in rupees on the day you got each reward, added up": "हर इनाम मिलने वाले दिन की रुपये में क़ीमत, जोड़कर",
    "Gifts of crypto from people who are not relatives": "ग़ैर-रिश्तेदारों से मिले क्रिप्टो के तोहफ़े",
    "The value on the day, added up. Gifts from relatives are not taxed": "उस दिन की क़ीमत, जोड़कर। रिश्तेदारों के तोहफ़ों पर कर नहीं",
    "Only if you have them": "सिर्फ़ अगर हों", "TDS already deducted": "पहले ही कटा TDS",
    "TDS limit that applies to you": "आप पर लागू TDS सीमा", "₹50,000 a year (most people)": "साल में ₹50,000 (ज़्यादातर लोग)", "₹10,000 a year": "साल में ₹10,000",
    "₹50,000 for individuals and HUFs without business income, or with business turnover up to ₹1 crore (profession ₹50 lakh); ₹10,000 for others":
        "बिना कारोबारी आय वाले व्यक्ति और HUF, या ₹1 करोड़ तक टर्नओवर (पेशे में ₹50 लाख) वालों के लिए ₹50,000; बाक़ी सब के लिए ₹10,000",
    "TDS shown in Form 26AS or your AIS": "Form 26AS या आपके AIS में दिखा TDS", "Blank: 1% of your sales is estimated": "खाली: आपकी बिक्री का 1% अनुमान लगाया जाता है",
    "Your other income": "आपकी दूसरी आय", "For the year, before the standard deduction. Blank if none": "साल का, मानक कटौती से पहले। न हो तो खाली",
    "Interest, rent after its 30% deduction, business profit": "ब्याज, 30% कटौती के बाद किराया, कारोबार का मुनाफ़ा",
    "Your regime": "आपकी व्यवस्था", "60 and 80 change the old regime only": "60 और 80 की उम्र सिर्फ़ पुरानी व्यवस्था बदलती है",
    "Deductions in the old regime": "पुरानी व्यवस्था में कटौतियाँ", "80C, 80D and the rest. Ignored in the new regime": "80C, 80D और बाक़ी। नई व्यवस्था में नहीं गिनी जातीं", "80C, 80D and the rest (now sections 123 to 154). Ignored in the new regime": "80C, 80D और बाक़ी (अब धारा 123 से 154)। नई व्यवस्था में नहीं गिनी जातीं",
    "Used to find the tax rate your gains meet. You are taken to be resident in India.": "यह पता करने के लिए कि आपके लाभ किस कर दर पर आते हैं। आपको भारत का निवासी माना गया है।",
    # crypto-tax-calculator: results (static/t/gle-crypto.js)
    "Add your crypto sales to see the tax.": "कर देखने के लिए अपनी क्रिप्टो बिक्री जोड़ें।",
    "Crypto received as a gift counts as other property, like jewellery or shares: ₹50,000 or less of it in a year from people who aren’t relatives is not taxed. Money gifts have their own ₹50,000 limit. Add your trades, or staking, mining or airdrop income, to see tax.":
        "तोहफ़े में मिला क्रिप्टो दूसरी संपत्ति गिना जाता है, जैसे गहने या शेयर: ग़ैर-रिश्तेदारों से साल में ₹50,000 या कम पर कर नहीं। पैसे के तोहफ़ों की अपनी "
        "₹50,000 की सीमा है। कर देखने के लिए अपने सौदे, या स्टेकिंग, माइनिंग या एयरड्रॉप की आय डालें।",
    "Add each sale: what you paid and what you got. A trade with neither adds nothing. You can also enter staking, mining or airdrop income.":
        "हर बिक्री जोड़ें: आपने कितना दिया और कितना मिला। जिस सौदे में दोनों न हों, वह कुछ नहीं जोड़ता। आप स्टेकिंग, माइनिंग या एयरड्रॉप की आय भी डाल सकते हैं।",
    "Cost is what you paid. Nothing else is deducted": "लागत वही है जो आपने दिया। और कुछ नहीं घटता",
    "Gains that are taxed": "कर योग्य लाभ", "Every trade that made money, added up. A trade that lost counts as nil": "मुनाफ़े वाला हर सौदा, जोड़कर। घाटे वाला सौदा शून्य गिना जाता है",
    "Losses ignored": "छोड़े गए घाटे", "They can’t be set off against any gain or carried forward": "ये किसी लाभ से नहीं घटते और आगे भी नहीं जाते",
    "Tax on the gains at 30%": "लाभ पर 30% कर", "Flat rate, no slab, no exemption, no rebate": "सीधी दर, कोई स्लैब नहीं, कोई छूट या rebate नहीं",
    "Tax on staking, mining, airdrops and gifts": "स्टेकिंग, माइनिंग, एयरड्रॉप और तोहफ़ों पर कर",
    "Added to your other income and taxed at your slab rate": "आपकी दूसरी आय में जुड़कर आपकी स्लैब दर पर कर",
    "Total extra tax": "कुल अतिरिक्त कर",
    "The tax with your crypto, less the tax without it (includes surcharge and 4% cess)": "क्रिप्टो के साथ कर, घटा उसके बिना कर (अधिभार और 4% उपकर समेत)",
    "Less TDS deducted (from your statement)": "घटा: कटा TDS (आपके स्टेटमेंट से)", "Less 1% TDS (estimated)": "घटा: 1% TDS (अनुमानित)",
    "As shown in Form 26AS or your AIS": "जैसा Form 26AS या आपके AIS में दिखा है", "Refund due": "मिलने वाला रिफंड",
    "Losses don’t offset gains.": "घाटे लाभ से नहीं घटते।", "No tax, and no relief.": "न कर, न राहत।",
    "<b>No tax, and no relief.</b> A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "<b>न कर, न राहत।</b> क्रिप्टो का घाटा वेतन, शेयर या दूसरे क्रिप्टो से नहीं घटता, और आगे भी नहीं जाता।",
    "A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "क्रिप्टो का घाटा वेतन, शेयर या दूसरे क्रिप्टो से नहीं घटता, और आगे भी नहीं जाता।",
    "Fees you paid on selling, are not deducted: only the cost of buying counts. The TDS and the 30% are on the sale value and the gain.":
        "बेचते समय दी फ़ीस नहीं घटती: सिर्फ़ ख़रीद की लागत गिनी जाती है। TDS बिक्री की रकम पर और 30% लाभ पर है।",
    "An exchange that handles the trade deducts the 1% TDS and shows it in Form 26AS and your AIS. Use the figure there; each trade can be deducted separately, so the estimate above is rough.":
        "सौदा कराने वाला एक्सचेंज 1% TDS काटता है और वह Form 26AS और आपके AIS में दिखता है। वहीं का आँकड़ा लें; हर सौदे पर अलग से कट सकता है, इसलिए ऊपर का अनुमान मोटा है।",
    "No tax on your crypto this year": "इस साल आपके क्रिप्टो पर कोई कर नहीं", "Taxed at your slab rate, not 30%.": "30% पर नहीं, आपकी स्लैब दर पर कर।",
    "Advance tax on the gain": "लाभ पर अग्रिम कर", "Which ITR form to file": "कौन सा ITR फ़ॉर्म भरें",
    "Tax on more than one house": "एक से ज़्यादा मकानों पर कर", "Home loan tax benefit": "गृह ऋण से कर लाभ",
    "A rate above 100% is not allowed here, so we used 100%.": "यहाँ 100% से ज़्यादा की दर नहीं चलती, इसलिए हमने 100% लिया।",
    "Trade": "सौदा", "Tax at 30%": "30% पर कर", "Taxed gains": "कर योग्य लाभ",
    "Tax on gains": "लाभ पर कर", "Tax on staking, mining, airdrops, gifts": "स्टेकिंग, माइनिंग, एयरड्रॉप, तोहफ़ों पर कर", "TDS credit": "TDS क्रेडिट",
}

P = [
    # crypto-tax-calculator
    (r"^(.+): sold for " + A + r" less cost " + A + r"$", "$1: $2 में बेचा, घटा लागत $3"),
    (r"^Cost is what you paid " + A + r" plus " + A + r" fee on buying$", "लागत: आपका दिया $1 और ख़रीद की फ़ीस $2"),
    (r"^1% of what you sold for, once sales cross " + A + r" a year$", "बिक्री की रकम का 1%, जब साल में बिक्री $1 से ऊपर जाए"),
    (r"^<b>Losses don’t offset gains\.</b> You pay 30% on " + A + r" of gains although you lost " + A
     + r" on other trades\. If losses could be set off you would pay " + A + r"; the rule costs you " + A + r"\.$",
     "<b>घाटे लाभ से नहीं घटते।</b> दूसरे सौदों में $2 गँवाने के बावजूद आप $1 के लाभ पर 30% भरते हैं। घाटा घट सकता तो आप $3 भरते; यह नियम आपको $4 का पड़ता है।"),
    (r"^You pay 30% on " + A + r" of gains although you lost " + A + r" on other trades\. If losses could be set off you would pay " + A
     + r"; the rule costs you " + A + r"\.$",
     "दूसरे सौदों में $2 गँवाने के बावजूद आप $1 के लाभ पर 30% भरते हैं। घाटा घट सकता तो आप $3 भरते; यह नियम आपको $4 का पड़ता है।"),
    (r"^Fees you paid on selling, " + A + r" here, are not deducted: only the cost of buying counts\. The TDS and the 30% are on the sale value and the gain\.$",
     "बेचते समय दी फ़ीस, यहाँ $1, नहीं घटती: सिर्फ़ ख़रीद की लागत गिनी जाती है। TDS बिक्री की रकम पर और 30% लाभ पर है।"),
    (r"^Gifts of " + A + r" in crypto from people who aren’t relatives are ₹50,000 or less in the year, so no tax\. Crypto counts as other property: "
     r"add any jewellery, shares or similar gifts from them in the year to this total; money gifts have their own ₹50,000 limit\. Gifts from relatives are never taxed\.$",
     "ग़ैर-रिश्तेदारों से क्रिप्टो में मिले $1 के तोहफ़े साल में ₹50,000 या कम हैं, इसलिए कोई कर नहीं। क्रिप्टो दूसरी संपत्ति गिना जाता है: साल में उनसे मिले गहने, "
     "शेयर या ऐसे तोहफ़े इस जोड़ में मिलाएँ; पैसे के तोहफ़ों की अपनी ₹50,000 की सीमा है। रिश्तेदारों के तोहफ़ों पर कभी कर नहीं।"),
    (r"^Tax on your crypto income: <em>" + A + r"</em>$", "आपकी क्रिप्टो आय पर कर: <em>$1</em>"),
    (r"^Tax on your crypto: <em>" + A + r"</em>$", "आपके क्रिप्टो पर कर: <em>$1</em>"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\. (.+)$", "$1 के लाभ पर 30% कर$2। $4"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\.$", "$1 के लाभ पर 30% कर$2।"),
    (r"^, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate$", ", और आपकी स्लैब दर पर $1 की स्टेकिंग, माइनिंग, एयरड्रॉप या तोहफ़ों की आय पर कर"),
    (r"^After TDS of " + A + r" you pay " + A + r"\.$", "$1 के TDS के बाद आप $2 भरते हैं।"),
    (r"^TDS of " + A + r" is more than the tax: expect a refund of " + A + r"\.$", "$1 का TDS कर से ज़्यादा है: $2 का रिफंड मिलना चाहिए।"),
    (r"^My crypto tax for (\d{4}-\d{2}): " + A + r" \(30% on " + A + r" of gains\)\.$", "$1 के लिए मेरा क्रिप्टो कर: $2 ($3 के लाभ पर 30%)।"),
]
