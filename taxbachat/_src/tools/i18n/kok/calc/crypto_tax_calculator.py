"""Konkani page kok/crypto-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/global_equity.py (the form), static/t/gle-crypto.js with t/gle-core.js."""
import config as C

from tools.i18n.kok.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="क्रिप्टो कर कॅल्क्युलेटर",
    title=f"क्रिप्टो कर कॅल्क्युलेटर: 30% कर, 1% TDS, कोंकणींत, {Y} | {C.SITE_NAME}",
    desc="क्रिप्टोची विक्री घालात: दर एका फायद्याचेर 30% कर, फकत खर्च वजा जाता, लुकसाणीचें समायोजन ना, 1% TDS चें क्रेडिट, आनी स्टेकिंग, मायनिंग, एयरड्रॉप आनी भेटयो.",
    blurb="दर एका क्रिप्टो फायद्याचेर 30%, लुकसाणीचें समायोजन ना, 1% TDS चें क्रेडिट, स्टेकिंग आनी भेटयो.",
    h1="क्रिप्टो कर कॅल्क्युलेटर",
    lede="क्रिप्टो आनी हेर वर्चुअल डिजिटल एसेट (VDA) हांच्या फायद्याचेर सरळ 30% कर लागता, आनी फकत विकतें घेवपाचो खर्च वजा जाता. एका कॉयनाचें लुकसाण दुसऱ्या कॉयनाच्या फायद्यांतल्यान, वा हेर खंयच्याय उत्पन्नांतल्यान वजा जायना. तुमची विक्री घालात आनी कितलो कर लागता, खंयचें लुकसाण वाया वता आनी कितल्या TDS चें क्रेडिट मेळटा तें पळयात.",
    small="क्रिप्टो गुंतवणूक म्हूण मानपी निवासी व्यक्ती खातीर (फायद्याचेर 30%). स्टेकिंग, मायनिंग आनी एयरड्रॉप मेळिल्ल्या दिसाच्या मोलाचेर स्लॅब दराचें उत्पन्न अशें मानलां; कायद्यांत हाचो वेगळो नेम ना आनी एखादो CA मायनिंग धंद्याचें उत्पन्न म्हूण मानूं शकता. 1% TDS एकूण विक्रीचेर अदमासान; एक्सचेंज दर एका वेव्हाराचेर वेगळो काडटात." + SHORT,
    secs=[("क्रिप्टोचेर कर कसो लागता", [
        "फायद्याचेर 30%: वर्चुअल डिजिटल एसेट विकून मेळिल्ल्या उत्पन्नाचेर 30% कर (कलम 115BBH, नव्या कायद्यांतूय), वांगडा 4% उपकर (cess) आनी लागू जाल्यार अधिभार (surcharge). हो स्लॅबांत जोडना, देखून ₹12 लाख मेरेनची सूट (rebate) हाका लागू जायना.",
        "फकत खर्च वजा जाता: फायदो = मेळिल्लें वजा दिल्लें, विकतें घेवपाची फी खर्चांत धरली. विकपाची एक्सचेंज फी, गॅस फी, इंटरनेट आनी वीज वजा जायनात.",
        "लुकसाण वाया वता: खंयच्याय वेव्हाराचें लुकसाण हेर खंयच्याय उत्पन्नांतल्यान, दुसऱ्या क्रिप्टोच्या फायद्यांतल्यानूय वजा जायना, आनी फुडेंय वचना. दर एक विक्री वेगळी.",
        "विक्रीचेर 1% TDS: एक्सचेंज, वा सरळ वेव्हारांत विकतें घेवपी, विक्रीच्या रकमेचे 1% काडटा (कलम 194S, आतां 393(1)). हें क्रेडिट, वेगळो कर न्हय: हें तुमच्या करांतल्यान वजा जाता वा परत (refund) मेळटा.",
        "Schedule VDA त दाखयात: ITR-2 वा ITR-3 भरात. दर एका विक्रीच्यो तारखो, खर्च, विक्रीची रकम आनी उत्पन्न सांगपाक जाय. ITR-1 आनी ITR-4 चलनात."]),
          ("स्टेकिंग, मायनिंग, एयरड्रॉप आनी भेटयो", [
        "स्टेकिंग, मायनिंग आनी एयरड्रॉप: हांचो वेगळो नेम ना. सादारणपणान मेळिल्ल्या दिसाचें मोल स्लॅब दराचें उत्पन्न मानतात, आनी उपरांत विकतना तेंच तुमचो खर्च जाता. रकम व्हड आसल्यार CA क विचारात.",
        "क्रिप्टोच्यो भेटयो: नात्यातल्यां कडल्यान मेळिल्ल्या भेटयांचेर कर ना. हेरां कडल्यान मेळिल्लें क्रिप्टो हेर मालमत्ता (जशें भांगर वा शेअर) मानतात: वर्साक हांचें एकूण ₹50,000 परस चड गेल्यार सगळ्याचेर स्लॅब दरान कर लागता. पयशांच्या भेटयांची आपली ₹50,000 ची मर्यादा आसा.",
        "एक कॉयन दुसऱ्या कॉयना कडेन बदलप म्हळ्यार त्या दिसाच्या मोलाचेर पयल्या कॉयनाची विक्री.",
        "₹50,000 ची TDS मर्यादा सूट न्हय: ताचे वयरूच एक्सचेंज 1% काडूंक सुरू करता. 30% कर फायद्याच्या पयल्या रुपया सावन लागता, तुमी एक दीस दवरलें वा धा वर्सां."])])

W = {}

E = {
    # crypto-tax-calculator: the form (tools/global_equity.py)
    "One row for each asset you sold or swapped for another coin.": "विकिल्ल्या, वा दुसऱ्या कॉयना कडेन बदलिल्ल्या दर एका एसेटाची एक वळ.",
    "Add a sale": "विक्री जोडात", "Asset": "एसेट", "Bitcoin, an NFT or a token. Only for your own reference": "बिटकॉयन, एखादें NFT वा टोकन. फकत तुमच्या वळखी खातीर",
    "Bought for": "विकतें घेतिल्ली रकम", "What you paid for what you sold": "जें विकलें ताचे खातीर तुमी कितें दिल्लें",
    "Sold for": "विकिल्ली रकम", "What you got, before the fee": "तुमकां कितें मेळ्ळें, फी आदीं",
    "Fee when buying": "विकतें घेतना फी", "Counts as part of the cost": "खर्चाचो भाग म्हूण मेजतात",
    "Fee when selling": "विकतना फी", "Not deductible: shown so you can see it is left out": "वजा जायना: ती सोडल्या तें दाखोवंक फकत",
    "Staking, mining, airdrops and gifts": "स्टेकिंग, मायनिंग, एयरड्रॉप आनी भेटयो",
    "Staking, mining and airdrop income": "स्टेकिंग, मायनिंग आनी एयरड्रॉपाचें उत्पन्न",
    "The value in rupees on the day you got each reward, added up": "दर एक इनाम मेळिल्ल्या दिसाचें रुपयांतलें मोल, जोडून",
    "Gifts of crypto from people who are not relatives": "नात्यांत नाशिल्ल्यां कडल्यान मेळिल्ल्यो क्रिप्टोच्यो भेटयो",
    "The value on the day, added up. Gifts from relatives are not taxed": "त्या दिसाचें मोल, जोडून. नात्यातल्यां कडल्यान मेळिल्ल्या भेटयांचेर कर ना",
    "Only if you have them": "फकत आसल्यार", "TDS already deducted": "आदींच काडिल्लो TDS",
    "TDS limit that applies to you": "तुमकां लागू जावपी TDS मर्यादा", "₹50,000 a year (most people)": "वर्साक ₹50,000 (चडशे लोक)", "₹10,000 a year": "वर्साक ₹10,000",
    "₹50,000 for individuals and HUFs without business income, or with business turnover up to ₹1 crore (profession ₹50 lakh); ₹10,000 for others":
        "धंद्याचें उत्पन्न नाशिल्ले व्यक्ती आनी HUF, वा ₹1 कोटी मेरेन टर्नओव्हर (वेवसायांत ₹50 लाख) आशिल्ल्यां खातीर ₹50,000; हेरां खातीर ₹10,000",
    "TDS shown in Form 26AS or your AIS": "Form 26AS वा तुमच्या AIS त दिसपी TDS", "Blank: 1% of your sales is estimated": "रितें: तुमच्या विक्रीचे 1% अदमासान घेतात",
    "Your other income": "तुमचें हेर उत्पन्न", "For the year, before the standard deduction. Blank if none": "वर्साचें, प्रमाणीत वजावटी आदीं. ना जाल्यार रितें",
    "Interest, rent after its 30% deduction, business profit": "व्याज, 30% वजावटी उपरांतचें भाडें, धंद्याचो नफो",
    "Your regime": "तुमची पद्दत", "60 and 80 change the old regime only": "60 आनी 80 पिराय फकत पोरणी पद्दत बदलता",
    "Deductions in the old regime": "पोरणे पद्दतींतल्यो वजावटी", "80C, 80D and the rest. Ignored in the new regime": "80C, 80D आनी हेर. नव्या पद्दतींत मेजनात", "80C, 80D and the rest (now sections 123 to 154). Ignored in the new regime": "80C, 80D आनी हेर (आतां कलम 123 ते 154). नव्या पद्दतींत मेजनात",
    "Used to find the tax rate your gains meet. You are taken to be resident in India.": "तुमच्या फायद्यांक खंयचो कर दर लागता तें सोदून काडपाक. तुमकां भारताचे निवासी अशें मानलां.",
    # crypto-tax-calculator: results (static/t/gle-crypto.js)
    "Add your crypto sales to see the tax.": "कर पळोवंक तुमची क्रिप्टो विक्री जोडात.",
    "Crypto received as a gift counts as other property, like jewellery or shares: ₹50,000 or less of it in a year from people who aren’t relatives is not taxed. Money gifts have their own ₹50,000 limit. Add your trades, or staking, mining or airdrop income, to see tax.":
        "भेट म्हूण मेळिल्लें क्रिप्टो हेर मालमत्ता मानतात, जशें भांगर वा शेअर: नात्यांत नाशिल्ल्यां कडल्यान वर्साक ₹50,000 वा उण्याचेर कर ना. पयशांच्या भेटयांची आपली ₹50,000 ची मर्यादा आसा. कर पळोवंक तुमचे वेव्हार, वा स्टेकिंग, मायनिंग वा एयरड्रॉपाचें उत्पन्न घालात.",
    "Add each sale: what you paid and what you got. A trade with neither adds nothing. You can also enter staking, mining or airdrop income.":
        "दर एक विक्री जोडात: तुमी कितें दिल्लें आनी कितें मेळ्ळें. जाका दोनूय नात असो वेव्हार कांयच जोडना. तुमी स्टेकिंग, मायनिंग वा एयरड्रॉपाचें उत्पन्नूय घालूं येता.",
    "Cost is what you paid. Nothing else is deducted": "खर्च म्हळ्यार तुमी दिल्लें तें. हेर कांयच वजा जायना",
    "Gains that are taxed": "कर लागपी फायदो", "Every trade that made money, added up. A trade that lost counts as nil": "फायदो जाल्लो दर एक वेव्हार, जोडून. लुकसाण जाल्लो वेव्हार शून्य मेजतात",
    "Losses ignored": "सोडिल्लें लुकसाण", "They can’t be set off against any gain or carried forward": "तें खंयच्याय फायद्यांतल्यान वजा जायना आनी फुडेंय वचना",
    "Tax on the gains at 30%": "फायद्याचेर 30% कर", "Flat rate, no slab, no exemption, no rebate": "सरळ दर, स्लॅब ना, सूट ना, rebate ना",
    "Tax on staking, mining, airdrops and gifts": "स्टेकिंग, मायनिंग, एयरड्रॉप आनी भेटयांचेर कर",
    "Added to your other income and taxed at your slab rate": "तुमच्या हेर उत्पन्नांत जोडून तुमच्या स्लॅब दरान कर",
    "Total extra tax": "एकूण चड कर",
    "The tax with your crypto, less the tax without it (includes surcharge and 4% cess)": "क्रिप्टो धरून कर, वजा क्रिप्टो बगर कर (अधिभार आनी 4% उपकर धरून)",
    "Less TDS deducted (from your statement)": "वजा: काडिल्लो TDS (तुमच्या स्टेटमेंटांतल्यान)", "Less 1% TDS (estimated)": "वजा: 1% TDS (अदमासान)",
    "As shown in Form 26AS or your AIS": "Form 26AS वा तुमच्या AIS त दिसता तशें", "Refund due": "मेळपाचो परतावो (refund)",
    "Losses don’t offset gains.": "लुकसाण फायद्यांतल्यान वजा जायना.", "No tax, and no relief.": "कर ना, आनी सवलत ना.",
    "<b>No tax, and no relief.</b> A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "<b>कर ना, आनी सवलत ना.</b> क्रिप्टोचें लुकसाण पगार, शेअर वा हेर क्रिप्टोंतल्यान वजा जायना, आनी फुडेंय वचना.",
    "A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "क्रिप्टोचें लुकसाण पगार, शेअर वा हेर क्रिप्टोंतल्यान वजा जायना, आनी फुडेंय वचना.",
    "Fees you paid on selling, are not deducted: only the cost of buying counts. The TDS and the 30% are on the sale value and the gain.":
        "विकतना दिल्ली फी वजा जायना: फकत विकतें घेवपाचो खर्च मेजतात. TDS विक्रीच्या रकमेचेर आनी 30% फायद्याचेर.",
    "An exchange that handles the trade deducts the 1% TDS and shows it in Form 26AS and your AIS. Use the figure there; each trade can be deducted separately, so the estimate above is rough.":
        "वेव्हार करपी एक्सचेंज 1% TDS काडटा आनी तो Form 26AS आनी तुमच्या AIS त दिसता. थंयचो आंकडो घेयात; दर एका वेव्हाराचेर वेगळो काडूं येता, देखून वयलो अदमास ढोबळ.",
    "No tax on your crypto this year": "ह्या वर्सा तुमच्या क्रिप्टोचेर कर ना", "Taxed at your slab rate, not 30%.": "30% न्हय, तुमच्या स्लॅब दरान कर.",
    "Advance tax on the gain": "फायद्याचेर आगाव कर", "Which ITR form to file": "खंयचो ITR फॉर्म भरचो",
    "Tax on more than one house": "एका परस चड घरांचेर कर", "Home loan tax benefit": "घर रिणाचो कर फायदो",
    "A rate above 100% is not allowed here, so we used 100%.": "हांगा 100% परस चड दर चलना, देखून आमी 100% घेतले.",
    "Trade": "वेव्हार", "Tax at 30%": "30% चेर कर", "Taxed gains": "कर लागपी फायदो",
    "Tax on gains": "फायद्याचेर कर", "Tax on staking, mining, airdrops, gifts": "स्टेकिंग, मायनिंग, एयरड्रॉप, भेटयांचेर कर", "TDS credit": "TDS क्रेडिट",
}

P = [
    # crypto-tax-calculator
    (r"^(.+): sold for " + A + r" less cost " + A + r"$", "$1: $2 क विकलें, वजा खर्च $3"),
    (r"^Cost is what you paid " + A + r" plus " + A + r" fee on buying$", "खर्च: तुमी दिल्ले $1 आनी विकतें घेवपाची फी $2"),
    (r"^1% of what you sold for, once sales cross " + A + r" a year$", "विक्रीच्या रकमेचे 1%, वर्साची विक्री $1 परस चड गेल्यार"),
    (r"^<b>Losses don’t offset gains\.</b> You pay 30% on " + A + r" of gains although you lost " + A
     + r" on other trades\. If losses could be set off you would pay " + A + r"; the rule costs you " + A + r"\.$",
     "<b>लुकसाण फायद्यांतल्यान वजा जायना.</b> हेर वेव्हारांनी $2 लुकसाण जाल्यार लेगीत तुमी $1 च्या फायद्याचेर 30% भरतात. लुकसाण वजा जाता जाल्यार तुमी $3 भरले आसते; हो नेम तुमकां $4 क पडटा."),
    (r"^You pay 30% on " + A + r" of gains although you lost " + A + r" on other trades\. If losses could be set off you would pay " + A
     + r"; the rule costs you " + A + r"\.$",
     "हेर वेव्हारांनी $2 लुकसाण जाल्यार लेगीत तुमी $1 च्या फायद्याचेर 30% भरतात. लुकसाण वजा जाता जाल्यार तुमी $3 भरले आसते; हो नेम तुमकां $4 क पडटा."),
    (r"^Fees you paid on selling, " + A + r" here, are not deducted: only the cost of buying counts\. The TDS and the 30% are on the sale value and the gain\.$",
     "विकतना दिल्ली फी, हांगा $1, वजा जायना: फकत विकतें घेवपाचो खर्च मेजतात. TDS विक्रीच्या रकमेचेर आनी 30% फायद्याचेर."),
    (r"^Gifts of " + A + r" in crypto from people who aren’t relatives are ₹50,000 or less in the year, so no tax\. Crypto counts as other property: "
     r"add any jewellery, shares or similar gifts from them in the year to this total; money gifts have their own ₹50,000 limit\. Gifts from relatives are never taxed\.$",
     "नात्यांत नाशिल्ल्यां कडल्यान क्रिप्टो रुपान मेळिल्ल्यो $1 च्यो भेटयो वर्साक ₹50,000 वा उण्यो आसात, देखून कर ना. क्रिप्टो हेर मालमत्ता मानतात: वर्सांत तांचे कडल्यान मेळिल्लें भांगर, शेअर वा तशेच भेटयो ह्या बेरजेंत जोडात; पयशांच्या भेटयांची आपली ₹50,000 ची मर्यादा आसा. नात्यातल्यांच्या भेटयांचेर केन्नाच कर ना."),
    (r"^Tax on your crypto income: <em>" + A + r"</em>$", "तुमच्या क्रिप्टो उत्पन्नाचेर कर: <em>$1</em>"),
    (r"^Tax on your crypto: <em>" + A + r"</em>$", "तुमच्या क्रिप्टोचेर कर: <em>$1</em>"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\. (.+)$", "$1 च्या फायद्याचेर 30% कर$2. $4"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\.$", "$1 च्या फायद्याचेर 30% कर$2."),
    (r"^, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate$", ", आनी तुमच्या स्लॅब दरान $1 च्या स्टेकिंग, मायनिंग, एयरड्रॉप वा भेटयांच्या उत्पन्नाचेर कर"),
    (r"^After TDS of " + A + r" you pay " + A + r"\.$", "$1 च्या TDS उपरांत तुमी $2 भरतात."),
    (r"^TDS of " + A + r" is more than the tax: expect a refund of " + A + r"\.$", "$1 चो TDS करा परस चड आसा: $2 परतावो (refund) मेळूंक जाय."),
    (r"^My crypto tax for (\d{4}-\d{2}): " + A + r" \(30% on " + A + r" of gains\)\.$", "$1 खातीर म्हजो क्रिप्टो कर: $2 ($3 च्या फायद्याचेर 30%)."),
]
