"""Hindi page hi/rent-arrears-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rent_arrears.py (the form and the page; the 30% of section 23(3) in RATES, read here too),
static/t/rent-arrears.js (the results). Generated for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE
from tools.rent_arrears import RATES

_P = f"{RATES['ded'] * 100:g}%"            # 30%: section 23(3)
_K = f"{100 - RATES['ded'] * 100:g}%"      # 70%: the part taxed

PAGE = dict(
    name="किराये के बकाया पर कर".format(P=_P, K=_K),
    title="किराये के बकाये पर कर कैलकुलेटर (धारा 23, पुरानी 25A), हिन्दी में".format(P=_P, K=_K) + " | " + C.SITE_NAME,
    desc="किरायेदार से पुराना बकाया किराया या डूबा किराया वापस मिला? {P} की सीधी कटौती के बाद कर लगने वाला {K} हिस्सा और दोनों व्यवस्थाओं में अतिरिक्त कर देखें।".format(P=_P, K=_K),
    blurb="पुराना बकाया या डूबा किराया वापस मिला? {P} घटाकर कर लगने वाला हिस्सा और हर व्यवस्था में अतिरिक्त कर देखें।".format(P=_P, K=_K),
    h1="किराये के बकाये पर कर कैलकुलेटर".format(P=_P, K=_K),
    lede="उन मकान मालिकों के लिए जिन्हें पुराना किराया देर से मिला: किराया बढ़ने या विवाद के बाद का बकाया, या वह किराया जिसे डूबा मानकर छोड़ दिया था और जो बाद में वसूल हुआ। रकम और अपनी दूसरी आय डालें, और देखें कि कितने पर कर लगेगा और हर व्यवस्था में कितना अतिरिक्त कर बनेगा।".format(P=_P, K=_K),
    small="रकम पर उस कर वर्ष में कर लगता है जिसमें वह आपको मिली, मकान की संपत्ति से आय के रूप में, {P} की सीधी कटौती के बाद (धारा 23)। अतिरिक्त कर, इस रकम के साथ और बिना आपके कर का अंतर है, छूट (rebate), अधिभार और सेस समेत।".format(P=_P, K=_K) + " " + SHORT,
    secs=[
        ("हिसाब कैसे होता है", [
            "किराये का बकाया, या बाद में वसूला गया डूबा किराया, उस कर वर्ष की आय है जिसमें पैसा मिला, न कि उस साल की जिसका किराया था (आयकर अधिनियम, 2025 की धारा 23(1), पुरानी 25A)।".format(P=_P, K=_K),
            "{P} बिना किसी बिल के घटता है (धारा 23(3)); इसके अलावा कुछ नहीं घटता, न लोन का ब्याज, न नगरपालिका कर। बाक़ी {K} पर आपकी स्लैब दरों से कर लगता है।".format(P=_P, K=_K),
            "संपत्ति अब आपकी न हो, तब भी कर आप पर ही लगता है (धारा 23(2))। {P} की कटौती नई व्यवस्था में भी मिलती है: धारा 202(2) इसे नहीं हटाती।".format(P=_P, K=_K),
        ]),
        ("ध्यान रखें", [
            "न मिला किराया उसके साल की आय से तभी बाहर रहता है जब आयकर नियम, 2026 के नियम 21 की शर्तें पूरी हों: किरायेदारी असली हो, किरायेदार घर छोड़ चुका हो या उसे निकालने के क़दम उठाए गए हों, और वसूली के लिए क़ानूनी क़दम उठाए गए हों या बेकार हों। जिस किराये पर तब कर लग चुका, उसे दोबारा न गिनें।".format(P=_P, K=_K),
            "रकम अपने रिटर्न के Schedule HP में दिखाएँ, और किरायेदार के भुगतान के रिकॉर्ड और कोर्ट या समझौते के काग़ज़ रखें।".format(P=_P, K=_K),
        ]),
    ])

W = {}

E = {
    "The rent you got late":
        "देर से मिला किराया",
    "Arrears of rent received":
        "मिला हुआ किराये का बकाया",
    "Rent for an earlier period that the tenant paid you late, such as back rent after a rent rise":
        "पिछली अवधि का किराया जो किरायेदार ने देर से दिया, जैसे किराया बढ़ने के बाद का बकाया",
    "Unpaid rent recovered":
        "वसूला गया डूबा किराया",
    "Rent you left out of an earlier year’s income as lost, and have now got back":
        "वह किराया जिसे किसी पिछले साल की आय से डूबा मानकर छोड़ा था और जो अब वापस मिला",
    "Do you still own the property?":
        "क्या संपत्ति अब भी आपकी है?",
    "Sold or gifted it? The amount is still taxed in your hands.":
        "बेच दी या उपहार में दे दी? तब भी इस रकम पर कर आप पर ही लगेगा।",
    "Tax on rent received late":
        "देर से मिले किराये पर कर",
    "Enter the arrears or the unpaid rent you got to see the tax.":
        "कर देखने के लिए मिला हुआ बकाया या डूबा किराया डालें।",
    "Tax on this year’s rent":
        "इस साल के किराये पर कर",
    "With this rent, your tax for the year is the same in both regimes.":
        "इस किराये के साथ, साल का आपका कर दोनों व्यवस्थाओं में बराबर है।",
    "You no longer own the property, but the amount is still your income (section 23(2)).":
        "संपत्ति अब आपकी नहीं है, फिर भी यह रकम आपकी ही आय है (धारा 23(2))।",
    "Nothing else comes off this amount: not loan interest, not municipal tax.":
        "इस रकम से और कुछ नहीं घटता: न लोन का ब्याज, न नगरपालिका कर।",
    "Count unpaid rent here only if it was left out of an earlier year’s income under rule 21. If it was taxed then, do not count it again.":
        "डूबा किराया यहाँ तभी गिनें जब वह नियम 21 के तहत किसी पिछले साल की आय से बाहर रखा गया हो। अगर उस पर तब कर लग चुका था, तो उसे दोबारा न गिनें।",
    "Received":
        "मिला",
    "Arrears and unpaid rent recovered":
        "बकाया और वसूला गया डूबा किराया",
    "Section 23(3), no bills needed":
        "धारा 23(3), बिल की ज़रूरत नहीं",
    "Taxed as income from house property":
        "मकान की संपत्ति से आय के रूप में कर योग्य",
    "Extra tax, new regime":
        "अतिरिक्त कर, नई व्यवस्था",
    "Extra tax, old regime":
        "अतिरिक्त कर, पुरानी व्यवस्था",
    "Without this rent":
        "इस किराये के बिना",
    "With this rent":
        "इस किराये के साथ",
}

P = [
    (r"^Less " + RATE + r"$",
     "$1 घटाएँ"),
    (r"^Taxed as income from house property: " + EM + A + EM2 + r"$",
     "मकान की संपत्ति से आय के रूप में कर योग्य: $1$2$3"),
    (r"^" + A + r" received in tax year (\d{4}-\d{2}), less " + RATE + r" \(section 23\(3\)\)\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     "कर वर्ष $2 में $1 मिले, $3 घटाकर (धारा 23(3))। अतिरिक्त कर: नई व्यवस्था में $4, पुरानी व्यवस्था में $5।"),
    (r"^With this rent, your tax for the year is lower in the new regime, by " + A + r"\.$",
     "इस किराये के साथ, साल का आपका कर नई व्यवस्था में $1 कम है।"),
    (r"^With this rent, your tax for the year is lower in the old regime, by " + A + r"\.$",
     "इस किराये के साथ, साल का आपका कर पुरानी व्यवस्था में $1 कम है।"),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\.$",
     "आयकर अधिनियम, 2025 की धारा 23 इस रकम पर उस कर वर्ष में कर लगाती है जिसमें यह आपको मिली, मकान की संपत्ति से आय के रूप में, $1 की सीधी कटौती के बाद।"),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\. For a tax year before 2026-27 the same rule is in section 25A of the Income-tax Act, 1961\.$",
     "आयकर अधिनियम, 2025 की धारा 23 इस रकम पर उस कर वर्ष में कर लगाती है जिसमें यह आपको मिली, मकान की संपत्ति से आय के रूप में, $1 की सीधी कटौती के बाद। 2026-27 से पहले के कर वर्ष के लिए यही नियम आयकर अधिनियम, 1961 की धारा 25A में है।"),
    (r"^Added to your income for tax year (\d{4}-\d{2})$",
     "कर वर्ष $1 की आपकी आय में जुड़ा"),
    (r"^Tax with it " + A + r", without it " + A + r"$",
     "इसके साथ कर $1, इसके बिना $2"),
    (r"^Rent received late " + A + r" in tax year (\d{4}-\d{2}): " + A + r" taxed after " + RATE + r"\. Extra tax " + A + r" \(new regime\), " + A + r" \(old regime\)\.$",
     "देर से मिला किराया $1, कर वर्ष $2: $4 घटाकर $3 पर कर। अतिरिक्त कर $5 (नई व्यवस्था), $6 (पुरानी व्यवस्था)।"),
]
