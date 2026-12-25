"""Maithili page mai/crypto-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/global_equity.py (the form), static/t/gle-crypto.js with t/gle-core.js."""
import config as C

from tools.i18n.mai.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="क्रिप्टो कर कैलकुलेटर",
    title=f"क्रिप्टो कर कैलकुलेटर: 30% कर, 1% TDS, मैथिलीमे, {Y} | {C.SITE_NAME}",
    desc="क्रिप्टोक बिक्री भरू: प्रत्येक लाभ पर 30% कर, मात्र लागत घटैत अछि, घाटाक कोनो समायोजन नहि, 1% TDS क क्रेडिट, आ स्टेकिंग, माइनिंग, एयरड्रॉप आ उपहार।",
    blurb="प्रत्येक क्रिप्टो लाभ पर 30%, घाटाक कोनो समायोजन नहि, 1% TDS क क्रेडिट, स्टेकिंग आ उपहार।",
    h1="क्रिप्टो कर कैलकुलेटर",
    lede="क्रिप्टो आ आन वर्चुअल डिजिटल एसेट (VDA) क लाभ पर सोझ 30% कर लगैत अछि, आ मात्र कीनबाक लागत घटैत अछि। एक कॉइनक घाटा दोसर कॉइनक लाभसँ, वा कोनो आन आयसँ नहि घटैत अछि। अपन बिक्री भरू आ देखू जे कतेक कर लगैत अछि, कोन घाटा बेकार जाइत अछि आ कतेक TDS क क्रेडिट भेटैत अछि।",
    small="एक निवासी व्यक्ति लेल जे क्रिप्टो केँ निवेश मानैत छथि (लाभ पर 30%)। स्टेकिंग, माइनिंग आ एयरड्रॉप केँ भेटबाक दिनक कीमत पर स्लैब दर बला आय मानल गेल अछि; कानूनमे एकर अलग नियम नहि अछि आ कोनो CA माइनिंग केँ कारोबारक आय मानि सकैत छथि। 1% TDS कुल बिक्री पर अनुमानित अछि; एक्सचेंज प्रत्येक सौदा पर अलग कटैत अछि। " + SHORT,
    secs=[("क्रिप्टो पर कर कोना लगैत अछि", [
        "लाभ पर 30%: वर्चुअल डिजिटल एसेट बेचबाक आय पर 30% कर (धारा 115BBH, नव अधिनियममे सेहो), संगमे 4% उपकर (cess) आ अधिभार (surcharge) जँ लागय। ई स्लैबमे नहि जुड़ैत अछि, तेँ ₹12 लाख धरिक छूट (rebate) एकरा नहि झाँपैत अछि।",
        "मात्र लागत घटैत अछि: लाभ = जे भेटल घटाउ जे देलहुँ, कीनबाक फीस लागतमे शामिल। बेचबाक एक्सचेंज फीस, गैस फीस, इंटरनेट आ बिजली नहि घटैत अछि।",
        "घाटा बेकार जाइत अछि: कोनो सौदाक घाटा कोनो आन आयसँ, एतय धरि जे आन क्रिप्टोक लाभसँ सेहो नहि घटैत अछि, आ आगाँ सेहो नहि जाइत अछि। प्रत्येक बिक्री अलग अछि।",
        "बिक्री पर 1% TDS: एक्सचेंज, वा सोझ सौदामे खरीदार, बिक्रीक रकमक 1% कटैत अछि (धारा 194S, आब 393(1))। ई क्रेडिट अछि, अलग कर नहि: ई अहाँक करसँ घटैत अछि वा रिफंड होइत अछि।",
        "Schedule VDA मे देखाउ: ITR-2 वा ITR-3 भरू। प्रत्येक बिक्रीक तारीख, लागत, बिक्रीक रकम आ आय बताबय पड़ैत अछि। ITR-1 आ ITR-4 नहि चलैत अछि।"]),
          ("स्टेकिंग, माइनिंग, एयरड्रॉप आ उपहार", [
        "स्टेकिंग, माइनिंग आ एयरड्रॉप: एकर अलग नियम नहि अछि। सामान्य राय अछि जे भेटबाक दिनक कीमत स्लैब दर पर आय अछि, आ वैह बादमे बेचला पर अहाँक लागत बनैत अछि। रकम पैघ हो तँ CA सँ पूछू।",
        "क्रिप्टोक उपहार: सम्बन्धीसँ भेटल उपहार पर कर नहि। कोनो आनसँ भेटल क्रिप्टो आन संपत्ति (जेना गहना वा शेयर) गनल जाइत अछि: सालमे एकर कुल ₹50,000 सँ ऊपर जाय तँ पूरा स्लैब दर पर करयोग्य अछि। पाइक उपहारक अपन ₹50,000 क सीमा अछि।",
        "एक कॉइन केँ दोसरसँ बदलब ओहि दिनक कीमत पर पहिल कॉइनक बिक्री अछि।",
        "₹50,000 क TDS सीमा छूट नहि अछि: एकर ऊपरे एक्सचेंज 1% काटब शुरू करैत अछि। 30% कर लाभक पहिल टाकासँ लगैत अछि, चाहे अहाँ एक दिन रखने होइ वा दस साल।"])])

W = {}

E = {
    # crypto-tax-calculator: the form (tools/global_equity.py)
    "One row for each asset you sold or swapped for another coin.": "बेचल गेल, वा दोसर कॉइनसँ बदलल गेल, प्रत्येक एसेटक एक पंक्ति।",
    "Add a sale": "बिक्री जोड़ू", "Asset": "एसेट", "Bitcoin, an NFT or a token. Only for your own reference": "बिटकॉइन, कोनो NFT वा टोकन। मात्र अहाँक पहिचानक लेल",
    "Bought for": "खरीदक रकम", "What you paid for what you sold": "जे बेचलहुँ ओकरा लेल अहाँ कतेक देलहुँ",
    "Sold for": "बिक्रीक रकम", "What you got, before the fee": "अहाँकेँ कतेक भेटल, फीससँ पहिने",
    "Fee when buying": "कीनैत कालक फीस", "Counts as part of the cost": "लागतक भाग गनल जाइत अछि",
    "Fee when selling": "बेचैत कालक फीस", "Not deductible: shown so you can see it is left out": "घटैत नहि अछि: मात्र ई देखेबाक लेल जे ई छोड़ल गेल अछि",
    "Staking, mining, airdrops and gifts": "स्टेकिंग, माइनिंग, एयरड्रॉप आ उपहार",
    "Staking, mining and airdrop income": "स्टेकिंग, माइनिंग आ एयरड्रॉपक आय",
    "The value in rupees on the day you got each reward, added up": "प्रत्येक इनाम भेटबाक दिनक टाकामे कीमत, जोड़ि क'",
    "Gifts of crypto from people who are not relatives": "गैर-सम्बन्धीसँ भेटल क्रिप्टोक उपहार",
    "The value on the day, added up. Gifts from relatives are not taxed": "ओहि दिनक कीमत, जोड़ि क'। सम्बन्धीक उपहार पर कर नहि",
    "Only if you have them": "मात्र जँ हो", "TDS already deducted": "पहिनहि कटल TDS",
    "TDS limit that applies to you": "अहाँ पर लागू TDS सीमा", "₹50,000 a year (most people)": "सालमे ₹50,000 (बेसीतर लोक)", "₹10,000 a year": "सालमे ₹10,000",
    "₹50,000 for individuals and HUFs without business income, or with business turnover up to ₹1 crore (profession ₹50 lakh); ₹10,000 for others":
        "बिना कारोबारी आय बला व्यक्ति आ HUF, वा ₹1 करोड़ धरि टर्नओवर (पेशामे ₹50 लाख) बला लेल ₹50,000; बाँकी सभ लेल ₹10,000",
    "TDS shown in Form 26AS or your AIS": "Form 26AS वा अहाँक AIS मे देखायल TDS", "Blank: 1% of your sales is estimated": "खाली: अहाँक बिक्रीक 1% अनुमान लगाओल जाइत अछि",
    "Your other income": "अहाँक आन आय", "For the year, before the standard deduction. Blank if none": "सालक, मानक कटौतीसँ पहिने। नहि हो तँ खाली",
    "Interest, rent after its 30% deduction, business profit": "सूद, 30% कटौतीक बाद भाड़ा, कारोबारक मुनाफा",
    "Your regime": "अहाँक व्यवस्था", "60 and 80 change the old regime only": "60 आ 80 क उमेर मात्र पुरान व्यवस्था बदलैत अछि",
    "Deductions in the old regime": "पुरान व्यवस्थामे कटौती", "80C, 80D and the rest. Ignored in the new regime": "80C, 80D आ बाँकी। नव व्यवस्थामे नहि गनल जाइत अछि", "80C, 80D and the rest (now sections 123 to 154). Ignored in the new regime": "80C, 80D आ बाँकी (आब धारा 123 सँ 154)। नव व्यवस्थामे नहि गनल जाइत अछि",
    "Used to find the tax rate your gains meet. You are taken to be resident in India.": "ई पता करबाक लेल जे अहाँक लाभ कोन कर दर पर अबैत अछि। अहाँकेँ भारतक निवासी मानल गेल अछि।",
    # crypto-tax-calculator: results (static/t/gle-crypto.js)
    "Add your crypto sales to see the tax.": "कर देखबाक लेल अपन क्रिप्टो बिक्री जोड़ू।",
    "Crypto received as a gift counts as other property, like jewellery or shares: ₹50,000 or less of it in a year from people who aren’t relatives is not taxed. Money gifts have their own ₹50,000 limit. Add your trades, or staking, mining or airdrop income, to see tax.":
        "उपहारमे भेटल क्रिप्टो आन संपत्ति गनल जाइत अछि, जेना गहना वा शेयर: गैर-सम्बन्धीसँ सालमे ₹50,000 वा कम पर कर नहि। पाइक उपहारक अपन ₹50,000 क सीमा अछि। कर देखबाक लेल अपन सौदा, वा स्टेकिंग, माइनिंग वा एयरड्रॉपक आय भरू।",
    "Add each sale: what you paid and what you got. A trade with neither adds nothing. You can also enter staking, mining or airdrop income.":
        "प्रत्येक बिक्री जोड़ू: अहाँ कतेक देलहुँ आ कतेक भेटल। जाहि सौदामे दुनू नहि हो, ओ किछु नहि जोड़ैत अछि। अहाँ स्टेकिंग, माइनिंग वा एयरड्रॉपक आय सेहो भरि सकैत छी।",
    "Cost is what you paid. Nothing else is deducted": "लागत वैह अछि जे अहाँ देलहुँ। आर किछु नहि घटैत अछि",
    "Gains that are taxed": "करयोग्य लाभ", "Every trade that made money, added up. A trade that lost counts as nil": "मुनाफा बला प्रत्येक सौदा, जोड़ि क'। घाटा बला सौदा शून्य गनल जाइत अछि",
    "Losses ignored": "छोड़ल गेल घाटा", "They can’t be set off against any gain or carried forward": "ई कोनो लाभसँ नहि घटैत अछि आ आगाँ सेहो नहि जाइत अछि",
    "Tax on the gains at 30%": "लाभ पर 30% कर", "Flat rate, no slab, no exemption, no rebate": "सोझ दर, कोनो स्लैब नहि, कोनो छूट वा rebate नहि",
    "Tax on staking, mining, airdrops and gifts": "स्टेकिंग, माइनिंग, एयरड्रॉप आ उपहार पर कर",
    "Added to your other income and taxed at your slab rate": "अहाँक आन आयमे जुड़ि क' अहाँक स्लैब दर पर कर",
    "Total extra tax": "कुल अतिरिक्त कर",
    "The tax with your crypto, less the tax without it (includes surcharge and 4% cess)": "क्रिप्टोक संग कर, घटाउ ओकर बिना कर (अधिभार आ 4% उपकर सहित)",
    "Less TDS deducted (from your statement)": "घटाउ: कटल TDS (अहाँक स्टेटमेंटसँ)", "Less 1% TDS (estimated)": "घटाउ: 1% TDS (अनुमानित)",
    "As shown in Form 26AS or your AIS": "जेना Form 26AS वा अहाँक AIS मे देखायल अछि", "Refund due": "भेटय बला रिफंड",
    "Losses don’t offset gains.": "घाटा लाभसँ नहि घटैत अछि।", "No tax, and no relief.": "ने कर, ने राहत।",
    "<b>No tax, and no relief.</b> A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "<b>ने कर, ने राहत।</b> क्रिप्टोक घाटा दरमाहा, शेयर वा आन क्रिप्टोसँ नहि घटैत अछि, आ आगाँ सेहो नहि जाइत अछि।",
    "A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "क्रिप्टोक घाटा दरमाहा, शेयर वा आन क्रिप्टोसँ नहि घटैत अछि, आ आगाँ सेहो नहि जाइत अछि।",
    "Fees you paid on selling, are not deducted: only the cost of buying counts. The TDS and the 30% are on the sale value and the gain.":
        "बेचैत काल देल फीस नहि घटैत अछि: मात्र खरीदक लागत गनल जाइत अछि। TDS बिक्रीक रकम पर आ 30% लाभ पर अछि।",
    "An exchange that handles the trade deducts the 1% TDS and shows it in Form 26AS and your AIS. Use the figure there; each trade can be deducted separately, so the estimate above is rough.":
        "सौदा करबय बला एक्सचेंज 1% TDS कटैत अछि आ ओ Form 26AS आ अहाँक AIS मे देखाइत अछि। ओतहिक आँकड़ा लिअ; प्रत्येक सौदा पर अलगसँ कटि सकैत अछि, तेँ ऊपरक अनुमान मोट अछि।",
    "No tax on your crypto this year": "एहि साल अहाँक क्रिप्टो पर कोनो कर नहि", "Taxed at your slab rate, not 30%.": "30% पर नहि, अहाँक स्लैब दर पर कर।",
    "Advance tax on the gain": "लाभ पर अग्रिम कर", "Which ITR form to file": "कोन ITR फॉर्म भरू",
    "Tax on more than one house": "एकसँ बेसी मकान पर कर", "Home loan tax benefit": "गृह ऋणसँ कर लाभ",
    "A rate above 100% is not allowed here, so we used 100%.": "एतय 100% सँ बेसीक दर नहि चलैत अछि, तेँ हम 100% लेलहुँ।",
    "Trade": "सौदा", "Tax at 30%": "30% पर कर", "Taxed gains": "करयोग्य लाभ",
    "Tax on gains": "लाभ पर कर", "Tax on staking, mining, airdrops, gifts": "स्टेकिंग, माइनिंग, एयरड्रॉप, उपहार पर कर", "TDS credit": "TDS क्रेडिट",
}

P = [
    # crypto-tax-calculator
    (r"^(.+): sold for " + A + r" less cost " + A + r"$", "$1: $2 मे बेचल, घटाउ लागत $3"),
    (r"^Cost is what you paid " + A + r" plus " + A + r" fee on buying$", "लागत: अहाँक देल $1 आ खरीदक फीस $2"),
    (r"^1% of what you sold for, once sales cross " + A + r" a year$", "बिक्रीक रकमक 1%, जखन सालमे बिक्री $1 सँ ऊपर जाय"),
    (r"^<b>Losses don’t offset gains\.</b> You pay 30% on " + A + r" of gains although you lost " + A
     + r" on other trades\. If losses could be set off you would pay " + A + r"; the rule costs you " + A + r"\.$",
     "<b>घाटा लाभसँ नहि घटैत अछि।</b> आन सौदामे $2 गमेलाक बादो अहाँ $1 क लाभ पर 30% भरैत छी। घाटा घटि सकैत तँ अहाँ $3 भरितहुँ; ई नियम अहाँकेँ $4 क पड़ैत अछि।"),
    (r"^You pay 30% on " + A + r" of gains although you lost " + A + r" on other trades\. If losses could be set off you would pay " + A
     + r"; the rule costs you " + A + r"\.$",
     "आन सौदामे $2 गमेलाक बादो अहाँ $1 क लाभ पर 30% भरैत छी। घाटा घटि सकैत तँ अहाँ $3 भरितहुँ; ई नियम अहाँकेँ $4 क पड़ैत अछि।"),
    (r"^Fees you paid on selling, " + A + r" here, are not deducted: only the cost of buying counts\. The TDS and the 30% are on the sale value and the gain\.$",
     "बेचैत काल देल फीस, एतय $1, नहि घटैत अछि: मात्र खरीदक लागत गनल जाइत अछि। TDS बिक्रीक रकम पर आ 30% लाभ पर अछि।"),
    (r"^Gifts of " + A + r" in crypto from people who aren’t relatives are ₹50,000 or less in the year, so no tax\. Crypto counts as other property: "
     r"add any jewellery, shares or similar gifts from them in the year to this total; money gifts have their own ₹50,000 limit\. Gifts from relatives are never taxed\.$",
     "गैर-सम्बन्धीसँ क्रिप्टोमे भेटल $1 क उपहार सालमे ₹50,000 वा कम अछि, तेँ कोनो कर नहि। क्रिप्टो आन संपत्ति गनल जाइत अछि: सालमे हुनकासँ भेटल गहना, शेयर वा एहन उपहार एहि जोड़मे मिलाउ; पाइक उपहारक अपन ₹50,000 क सीमा अछि। सम्बन्धीक उपहार पर कहियो कर नहि।"),
    (r"^Tax on your crypto income: <em>" + A + r"</em>$", "अहाँक क्रिप्टो आय पर कर: <em>$1</em>"),
    (r"^Tax on your crypto: <em>" + A + r"</em>$", "अहाँक क्रिप्टो पर कर: <em>$1</em>"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\. (.+)$", "$1 क लाभ पर 30% कर$2। $4"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\.$", "$1 क लाभ पर 30% कर$2।"),
    (r"^, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate$", ", आ अहाँक स्लैब दर पर $1 क स्टेकिंग, माइनिंग, एयरड्रॉप वा उपहारक आय पर कर"),
    (r"^After TDS of " + A + r" you pay " + A + r"\.$", "$1 क TDS क बाद अहाँ $2 भरैत छी।"),
    (r"^TDS of " + A + r" is more than the tax: expect a refund of " + A + r"\.$", "$1 क TDS करसँ बेसी अछि: $2 क रिफंड भेटबाक चाही।"),
    (r"^My crypto tax for (\d{4}-\d{2}): " + A + r" \(30% on " + A + r" of gains\)\.$", "$1 लेल हमर क्रिप्टो कर: $2 ($3 क लाभ पर 30%)।"),
]
