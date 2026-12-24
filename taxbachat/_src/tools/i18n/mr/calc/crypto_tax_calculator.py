"""Marathi page mr/crypto-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/global_equity.py (the form), static/t/gle-crypto.js with t/gle-core.js."""
import config as C

from tools.i18n.mr.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="क्रिप्टो कर कॅल्क्युलेटर",
    title=f"क्रिप्टो कर कॅल्क्युलेटर: 30% कर, 1% TDS, मराठीत, {Y} | {C.SITE_NAME}",
    desc="क्रिप्टोची विक्री भरा: प्रत्येक नफ्यावर 30% कर, फक्त खरेदी किंमत वजा होते, तोट्याचे कोणतेही समायोजन नाही, 1% TDS चे क्रेडिट, आणि स्टेकिंग, मायनिंग, एअरड्रॉप आणि भेटी.",
    blurb="प्रत्येक क्रिप्टो नफ्यावर 30%, तोट्याचे कोणतेही समायोजन नाही, 1% TDS चे क्रेडिट, स्टेकिंग आणि भेटी.",
    h1="क्रिप्टो कर कॅल्क्युलेटर",
    lede="क्रिप्टो आणि इतर व्हर्च्युअल डिजिटल मालमत्तेच्या (VDA) नफ्यावर सरळ 30% कर लागतो, आणि फक्त खरेदीची किंमत वजा होते. एका कॉइनचा तोटा "
         "दुसऱ्या कॉइनच्या नफ्यातून, किंवा इतर कोणत्याही उत्पन्नातून वजा होत नाही. तुमची विक्री भरा आणि पाहा किती कर लागतो, कोणता तोटा वाया जातो आणि किती TDS चे क्रेडिट मिळते.",
    small="क्रिप्टोला गुंतवणूक मानणाऱ्या एका रहिवासी व्यक्तीसाठी (नफ्यावर 30%). स्टेकिंग, मायनिंग आणि एअरड्रॉप मिळालेल्या दिवसाच्या किमतीवर "
          "स्लॅब दराचे उत्पन्न मानले आहे; कायद्यात याचा वेगळा नियम नाही आणि एखादा CA मायनिंगला व्यवसायाचे उत्पन्न मानू शकतो. 1% TDS एकूण विक्रीवर "
          "अंदाजे आहे; एक्सचेंज प्रत्येक व्यवहारावर वेगळा कापतात. " + SHORT,
    secs=[("क्रिप्टोवर कर कसा लागतो", [
        "नफ्यावर 30%: व्हर्च्युअल डिजिटल मालमत्ता विकण्याच्या उत्पन्नावर 30% कर (कलम 115BBH, नवीन कायद्यातही), त्यासोबत 4% उपकर (cess) आणि लागू असल्यास अधिभार (surcharge). "
        "हा स्लॅबमध्ये जोडला जात नाही, म्हणून ₹12 लाखांपर्यंतची सूट (rebate) याला लागू होत नाही.",
        "फक्त खरेदी किंमत वजा होते: नफा = मिळालेले वजा दिलेले, खरेदीचे शुल्क किमतीत धरलेले. विक्रीचे एक्सचेंज शुल्क, गॅस शुल्क, इंटरनेट आणि वीज वजा होत नाहीत.",
        "तोटा वाया जातो: कोणत्याही व्यवहारातील तोटा इतर कोणत्याही उत्पन्नातून, अगदी दुसऱ्या क्रिप्टोच्या नफ्यातूनही वजा होत नाही, आणि पुढेही जात नाही. प्रत्येक विक्री वेगळी आहे.",
        "विक्रीवर 1% TDS: एक्सचेंज, किंवा थेट व्यवहारात खरेदीदार, विक्रीच्या रकमेचा 1% कापतो (कलम 194S, आता 393(1)). हे क्रेडिट आहे, वेगळा कर नाही: "
        "हे तुमच्या करातून वजा होते किंवा परत मिळते.",
        "Schedule VDA मध्ये दाखवा: ITR-2 किंवा ITR-3 भरा. प्रत्येक विक्रीच्या तारखा, खरेदी किंमत, विक्रीची रक्कम आणि उत्पन्न द्यावे लागते. ITR-1 आणि ITR-4 चालत नाहीत."]),
          ("स्टेकिंग, मायनिंग, एअरड्रॉप आणि भेटी", [
        "स्टेकिंग, मायनिंग आणि एअरड्रॉप: यांचा वेगळा नियम नाही. सर्वसाधारण मत असे आहे की मिळालेल्या दिवसाची किंमत स्लॅब दराचे उत्पन्न आहे, आणि तीच नंतर विकताना तुमची खरेदी किंमत ठरते. "
        "रक्कम मोठी असेल तर CA ला विचारा.",
        "क्रिप्टोच्या भेटी: नातेवाइकांकडून मिळालेल्या भेटींवर कर नाही. इतर कोणाकडून मिळालेले क्रिप्टो इतर मालमत्ता (जसे दागिने किंवा शेअर्स) म्हणून धरले जाते: वर्षात "
        "यांची एकूण रक्कम ₹50,000 पेक्षा जास्त गेली तर संपूर्ण रक्कम स्लॅब दराने करपात्र आहे. पैशांच्या भेटींची स्वतःची ₹50,000 ची मर्यादा आहे.",
        "एक कॉइन दुसऱ्याशी बदलणे म्हणजे त्या दिवसाच्या किमतीवर पहिल्या कॉइनची विक्री आहे.",
        "₹50,000 ची TDS मर्यादा सूट नाही: त्यापेक्षा जास्त झाल्यावरच एक्सचेंज 1% कापायला सुरुवात करतो. 30% कर नफ्याच्या पहिल्या रुपयापासून लागतो, तुम्ही एक दिवस ठेवले असो की दहा वर्षे."])])

W = {}

E = {
    # crypto-tax-calculator: the form (tools/global_equity.py)
    "One row for each asset you sold or swapped for another coin.": "विकलेल्या, किंवा दुसऱ्या कॉइनशी बदललेल्या, प्रत्येक मालमत्तेसाठी एक ओळ.",
    "Add a sale": "विक्री जोडा", "Asset": "मालमत्ता", "Bitcoin, an NFT or a token. Only for your own reference": "बिटकॉइन, एखादे NFT किंवा टोकन. फक्त तुमच्या ओळखीसाठी",
    "Bought for": "खरेदीची रक्कम", "What you paid for what you sold": "जे विकले त्यासाठी तुम्ही किती दिले",
    "Sold for": "विक्रीची रक्कम", "What you got, before the fee": "तुम्हाला किती मिळाले, शुल्कापूर्वी",
    "Fee when buying": "खरेदी करतानाचे शुल्क", "Counts as part of the cost": "खरेदी किमतीचा भाग धरले जाते",
    "Fee when selling": "विकतानाचे शुल्क", "Not deductible: shown so you can see it is left out": "वजा होत नाही: फक्त हे सोडले आहे हे दाखवण्यासाठी",
    "Staking, mining, airdrops and gifts": "स्टेकिंग, मायनिंग, एअरड्रॉप आणि भेटी",
    "Staking, mining and airdrop income": "स्टेकिंग, मायनिंग आणि एअरड्रॉपचे उत्पन्न",
    "The value in rupees on the day you got each reward, added up": "प्रत्येक बक्षीस मिळालेल्या दिवसाची रुपयांतील किंमत, बेरीज करून",
    "Gifts of crypto from people who are not relatives": "बिगर-नातेवाइकांकडून मिळालेल्या क्रिप्टोच्या भेटी",
    "The value on the day, added up. Gifts from relatives are not taxed": "त्या दिवसाची किंमत, बेरीज करून. नातेवाइकांच्या भेटींवर कर नाही",
    "Only if you have them": "फक्त असल्यास", "TDS already deducted": "आधीच कापलेला TDS",
    "TDS limit that applies to you": "तुम्हाला लागू TDS मर्यादा", "₹50,000 a year (most people)": "वर्षाला ₹50,000 (बहुतेक लोक)", "₹10,000 a year": "वर्षाला ₹10,000",
    "₹50,000 for individuals and HUFs without business income, or with business turnover up to ₹1 crore (profession ₹50 lakh); ₹10,000 for others":
        "व्यवसायाचे उत्पन्न नसलेल्या व्यक्ती आणि HUF, किंवा ₹1 कोटीपर्यंत उलाढाल (पेशात ₹50 लाख) असणाऱ्यांसाठी ₹50,000; इतर सर्वांसाठी ₹10,000",
    "TDS shown in Form 26AS or your AIS": "Form 26AS किंवा तुमच्या AIS मध्ये दिसणारा TDS", "Blank: 1% of your sales is estimated": "रिकामे: तुमच्या विक्रीच्या 1% अंदाज धरला जातो",
    "Your other income": "तुमचे इतर उत्पन्न", "For the year, before the standard deduction. Blank if none": "वर्षाचे, प्रमाणित वजावटीपूर्वी. नसल्यास रिकामे",
    "Interest, rent after its 30% deduction, business profit": "व्याज, 30% वजावटीनंतरचे भाडे, व्यवसायाचा नफा",
    "Your regime": "तुमची करप्रणाली", "60 and 80 change the old regime only": "60 आणि 80 वय फक्त जुनी करप्रणाली बदलते",
    "Deductions in the old regime": "जुन्या करप्रणालीतील वजावटी", "80C, 80D and the rest. Ignored in the new regime": "80C, 80D आणि इतर. नवीन करप्रणालीत धरल्या जात नाहीत", "80C, 80D and the rest (now sections 123 to 154). Ignored in the new regime": "80C, 80D आणि इतर (आता कलम 123 ते 154). नवीन करप्रणालीत धरल्या जात नाहीत",
    "Used to find the tax rate your gains meet. You are taken to be resident in India.": "तुमचा नफा कोणत्या कर दरात येतो हे शोधण्यासाठी. तुम्ही भारताचे रहिवासी आहात असे धरले आहे.",
    # crypto-tax-calculator: results (static/t/gle-crypto.js)
    "Add your crypto sales to see the tax.": "कर पाहण्यासाठी तुमची क्रिप्टो विक्री जोडा.",
    "Crypto received as a gift counts as other property, like jewellery or shares: ₹50,000 or less of it in a year from people who aren’t relatives is not taxed. Money gifts have their own ₹50,000 limit. Add your trades, or staking, mining or airdrop income, to see tax.":
        "भेट म्हणून मिळालेले क्रिप्टो इतर मालमत्ता म्हणून धरले जाते, जसे दागिने किंवा शेअर्स: बिगर-नातेवाइकांकडून वर्षाला ₹50,000 किंवा कमी असल्यास कर नाही. पैशांच्या भेटींची स्वतःची "
        "₹50,000 ची मर्यादा आहे. कर पाहण्यासाठी तुमचे व्यवहार, किंवा स्टेकिंग, मायनिंग किंवा एअरड्रॉपचे उत्पन्न भरा.",
    "Add each sale: what you paid and what you got. A trade with neither adds nothing. You can also enter staking, mining or airdrop income.":
        "प्रत्येक विक्री जोडा: तुम्ही किती दिले आणि किती मिळाले. ज्या व्यवहारात दोन्ही नाहीत, तो काहीही जोडत नाही. तुम्ही स्टेकिंग, मायनिंग किंवा एअरड्रॉपचे उत्पन्नही भरू शकता.",
    "Cost is what you paid. Nothing else is deducted": "खरेदी किंमत म्हणजे तुम्ही दिलेले पैसे. दुसरे काहीही वजा होत नाही",
    "Gains that are taxed": "करपात्र नफा", "Every trade that made money, added up. A trade that lost counts as nil": "नफ्याचा प्रत्येक व्यवहार, बेरीज करून. तोट्याचा व्यवहार शून्य धरला जातो",
    "Losses ignored": "सोडलेले तोटे", "They can’t be set off against any gain or carried forward": "हे कोणत्याही नफ्यातून वजा होत नाहीत आणि पुढेही जात नाहीत",
    "Tax on the gains at 30%": "नफ्यावर 30% कर", "Flat rate, no slab, no exemption, no rebate": "सरळ दर, कोणताही स्लॅब नाही, कोणतीही सूट किंवा rebate नाही",
    "Tax on staking, mining, airdrops and gifts": "स्टेकिंग, मायनिंग, एअरड्रॉप आणि भेटींवरील कर",
    "Added to your other income and taxed at your slab rate": "तुमच्या इतर उत्पन्नात जोडून तुमच्या स्लॅब दराने कर",
    "Total extra tax": "एकूण जादा कर",
    "The tax with your crypto, less the tax without it (includes surcharge and 4% cess)": "क्रिप्टोसह कर, वजा क्रिप्टोशिवायचा कर (अधिभार आणि 4% उपकरासह)",
    "Less TDS deducted (from your statement)": "वजा: कापलेला TDS (तुमच्या स्टेटमेंटमधून)", "Less 1% TDS (estimated)": "वजा: 1% TDS (अंदाजे)",
    "As shown in Form 26AS or your AIS": "Form 26AS किंवा तुमच्या AIS मध्ये दिसल्याप्रमाणे", "Refund due": "मिळणारा परतावा",
    "Losses don’t offset gains.": "तोटे नफ्यातून वजा होत नाहीत.", "No tax, and no relief.": "ना कर, ना दिलासा.",
    "<b>No tax, and no relief.</b> A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "<b>ना कर, ना दिलासा.</b> क्रिप्टोचा तोटा पगार, शेअर्स किंवा दुसऱ्या क्रिप्टोतून वजा होत नाही, आणि पुढेही जात नाही.",
    "A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "क्रिप्टोचा तोटा पगार, शेअर्स किंवा दुसऱ्या क्रिप्टोतून वजा होत नाही, आणि पुढेही जात नाही.",
    "Fees you paid on selling, are not deducted: only the cost of buying counts. The TDS and the 30% are on the sale value and the gain.":
        "विकताना दिलेले शुल्क वजा होत नाही: फक्त खरेदीची किंमत धरली जाते. TDS विक्रीच्या रकमेवर आहे आणि 30% नफ्यावर.",
    "An exchange that handles the trade deducts the 1% TDS and shows it in Form 26AS and your AIS. Use the figure there; each trade can be deducted separately, so the estimate above is rough.":
        "व्यवहार करणारा एक्सचेंज 1% TDS कापतो आणि तो Form 26AS आणि तुमच्या AIS मध्ये दिसतो. तिथला आकडा घ्या; प्रत्येक व्यवहारावर वेगळा कापला जाऊ शकतो, म्हणून वरचा अंदाज ढोबळ आहे.",
    "No tax on your crypto this year": "या वर्षी तुमच्या क्रिप्टोवर कोणताही कर नाही", "Taxed at your slab rate, not 30%.": "30% ने नाही, तुमच्या स्लॅब दराने कर.",
    "Advance tax on the gain": "नफ्यावरील आगाऊ कर", "Which ITR form to file": "कोणता ITR फॉर्म भरावा",
    "Tax on more than one house": "एकापेक्षा जास्त घरांवरील कर", "Home loan tax benefit": "गृहकर्जातून कर लाभ",
    "A rate above 100% is not allowed here, so we used 100%.": "इथे 100% पेक्षा जास्त दर चालत नाही, म्हणून आम्ही 100% घेतले.",
    "Trade": "व्यवहार", "Tax at 30%": "30% दराने कर", "Taxed gains": "करपात्र नफा",
    "Tax on gains": "नफ्यावरील कर", "Tax on staking, mining, airdrops, gifts": "स्टेकिंग, मायनिंग, एअरड्रॉप, भेटींवरील कर", "TDS credit": "TDS क्रेडिट",
}

P = [
    # crypto-tax-calculator
    (r"^(.+): sold for " + A + r" less cost " + A + r"$", "$1: $2 ला विकले, वजा खरेदी किंमत $3"),
    (r"^Cost is what you paid " + A + r" plus " + A + r" fee on buying$", "खरेदी किंमत: तुम्ही दिलेले $1 आणि खरेदीचे शुल्क $2"),
    (r"^1% of what you sold for, once sales cross " + A + r" a year$", "विक्रीच्या रकमेचा 1%, जेव्हा वर्षातील विक्री $1 पेक्षा जास्त होते"),
    (r"^<b>Losses don’t offset gains\.</b> You pay 30% on " + A + r" of gains although you lost " + A
     + r" on other trades\. If losses could be set off you would pay " + A + r"; the rule costs you " + A + r"\.$",
     "<b>तोटे नफ्यातून वजा होत नाहीत.</b> इतर व्यवहारांत $2 गमावले असूनही तुम्ही $1 च्या नफ्यावर 30% भरता. तोटा वजा झाला असता तर तुम्ही $3 भरले असते; हा नियम तुम्हाला $4 ला पडतो."),
    (r"^You pay 30% on " + A + r" of gains although you lost " + A + r" on other trades\. If losses could be set off you would pay " + A
     + r"; the rule costs you " + A + r"\.$",
     "इतर व्यवहारांत $2 गमावले असूनही तुम्ही $1 च्या नफ्यावर 30% भरता. तोटा वजा झाला असता तर तुम्ही $3 भरले असते; हा नियम तुम्हाला $4 ला पडतो."),
    (r"^Fees you paid on selling, " + A + r" here, are not deducted: only the cost of buying counts\. The TDS and the 30% are on the sale value and the gain\.$",
     "विकताना दिलेले शुल्क, इथे $1, वजा होत नाही: फक्त खरेदीची किंमत धरली जाते. TDS विक्रीच्या रकमेवर आहे आणि 30% नफ्यावर."),
    (r"^Gifts of " + A + r" in crypto from people who aren’t relatives are ₹50,000 or less in the year, so no tax\. Crypto counts as other property: "
     r"add any jewellery, shares or similar gifts from them in the year to this total; money gifts have their own ₹50,000 limit\. Gifts from relatives are never taxed\.$",
     "बिगर-नातेवाइकांकडून क्रिप्टोमध्ये मिळालेल्या $1 च्या भेटी वर्षाला ₹50,000 किंवा कमी आहेत, म्हणून कोणताही कर नाही. क्रिप्टो इतर मालमत्ता म्हणून धरले जाते: वर्षात त्यांच्याकडून मिळालेले दागिने, "
     "शेअर्स किंवा अशा भेटी या बेरजेत मिळवा; पैशांच्या भेटींची स्वतःची ₹50,000 ची मर्यादा आहे. नातेवाइकांच्या भेटींवर कधीच कर नाही."),
    (r"^Tax on your crypto income: <em>" + A + r"</em>$", "तुमच्या क्रिप्टो उत्पन्नावर कर: <em>$1</em>"),
    (r"^Tax on your crypto: <em>" + A + r"</em>$", "तुमच्या क्रिप्टोवर कर: <em>$1</em>"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\. (.+)$", "$1 च्या नफ्यावर 30% कर$2. $4"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\.$", "$1 च्या नफ्यावर 30% कर$2."),
    (r"^, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate$", ", आणि तुमच्या स्लॅब दराने $1 च्या स्टेकिंग, मायनिंग, एअरड्रॉप किंवा भेटींच्या उत्पन्नावर कर"),
    (r"^After TDS of " + A + r" you pay " + A + r"\.$", "$1 च्या TDS नंतर तुम्ही $2 भरता."),
    (r"^TDS of " + A + r" is more than the tax: expect a refund of " + A + r"\.$", "$1 चा TDS करापेक्षा जास्त आहे: $2 चा परतावा मिळायला हवा."),
    (r"^My crypto tax for (\d{4}-\d{2}): " + A + r" \(30% on " + A + r" of gains\)\.$", "$1 साठी माझा क्रिप्टो कर: $2 ($3 च्या नफ्यावर 30%)."),
]
