"""Konkani page kok/rent-arrears-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rent_arrears.py (the form and the page; the 30% of section 23(3) in RATES, read here too),
static/t/rent-arrears.js (the results). Generated for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE
from tools.rent_arrears import RATES

_P = f"{RATES['ded'] * 100:g}%"            # 30%: section 23(3)
_K = f"{100 - RATES['ded'] * 100:g}%"      # 70%: the part taxed

PAGE = dict(
    name="थकपाक भाड्याचेर कर".format(P=_P, K=_K),
    title="थकपाक भाड्याचेर कर कॅल्क्युलेटर (कलम 23, पोरणें 25A), कोंकणींत".format(P=_P, K=_K) + " | " + C.SITE_NAME,
    desc="भाडेकारांकडल्यान पोरणें थकपाक भाडें वा बुडीत भाडें परत मेळ्ळें? थेट {P} वजावटी उपरांत करपात्र {K} वांटो आनी दोनूय पद्दतींनी चड कर पळयात.".format(P=_P, K=_K),
    blurb="पोरणें थकपाक वा बुडीत भाडें परत मेळ्ळें? {P} वजा करून करपात्र वांटो आनी दर पद्दतींत चड कर पळयात.".format(P=_P, K=_K),
    h1="थकपाक भाड्याचेर कर कॅल्क्युलेटर".format(P=_P, K=_K),
    lede="जांकां पोरणें भाडें उशिरां मेळटा त्या घरमालकां खातीर: भाडें वाडटकच वा वादा उपरांतचें थकपाक, वा बुडीत मानून सोडिल्लें आनी मागीर वसूल जाल्लें भाडें. रक्कम आनी तुमचें हेर उत्पन्न भरात, आनी कितल्याचेर कर लागतलो आनी दर पद्दतींत कितलो चड कर येतलो तें पळयात.".format(P=_P, K=_K),
    small="जे कर वर्सांत पयशे मेळ्ळे त्याच वर्सा ह्या रकमेचेर कर लागता, घर मालमत्तेचें उत्पन्न म्हूण, थेट {P} वजावटी उपरांत (कलम 23). चड कर म्हणल्यार ही रक्कम धरून आनी नासतना तुमच्या कराचो फरक, सवलत (rebate), अधिभार आनी सेस धरून.".format(P=_P, K=_K) + " " + SHORT,
    secs=[
        ("हिशोब कसो जाता", [
            "थकपाक भाडें, वा मागीर वसूल जाल्लें बुडीत भाडें, जे कर वर्सांत पयशे मेळ्ळे त्या वर्साचें उत्पन्न, भाडें जें वर्साचें आशिल्लें ताचें न्हय (आयकर कायदो, 2025 चें कलम 23(1), पोरणें 25A).".format(P=_P, K=_K),
            "खंयच्याय बिला बगर {P} वजा जाता (कलम 23(3)); हाचे भायर कांयच वजा जायना, ना रिणाचें व्याज, ना नगरपालिका कर. उरिल्ल्या {K} चेर तुमच्या स्लॅब दरान कर लागता.".format(P=_P, K=_K),
            "मालमत्ता आतां तुमची नासली तरी कर तुमचेरूच (कलम 23(2)). {P} वजावट नव्या पद्दतींतय मेळटा: कलम 202(2) ती काडून घेना.".format(P=_P, K=_K),
        ]),
        ("हें तपासात", [
            "मेळूंक नाशिल्लें भाडें त्या वर्साच्या उत्पन्नांतल्यान तेन्नाच वगळटात जेन्ना आयकर नेम, 2026 च्या नेम 21 च्यो अटी पुराय जातात: खरो भाडेकरार, भाडेकारान सुवात सोडल्या वा ताका काडपाक पावलां उखलल्यांत, आनी वसुले खातीर कायदेशीर पावलां उखलल्यांत वा तीं निरुपयोगी. तेन्ना ज्या भाड्याचेर कर लागला, तें परत मेजूं नाकात.".format(P=_P, K=_K),
            "ही रक्कम रिटर्नाच्या Schedule HP त दाखयात, आनी भाडेकाराच्या भरणाच्यो नोंदी आनी न्यायालय वा तडजोडीचे कागद दवरात.".format(P=_P, K=_K),
        ]),
    ])

W = {}

E = {
    "The rent you got late":
        "उशिरां मेळिल्लें भाडें",
    "Arrears of rent received":
        "मेळिल्लें थकपाक भाडें",
    "Rent for an earlier period that the tenant paid you late, such as back rent after a rent rise":
        "आदल्या काळाचें भाडें जें भाडेकारान उशिरां दिलें, जशें भाडें वाडटकच उपरांतचें थकपाक",
    "Unpaid rent recovered":
        "वसूल जाल्लें बुडीत भाडें",
    "Rent you left out of an earlier year’s income as lost, and have now got back":
        "जें भाडें आदल्या खंयच्याय वर्साच्या उत्पन्नांतल्यान बुडीत मानून सोडिल्लें आनी आतां परत मेळ्ळां",
    "Do you still own the property?":
        "मालमत्ता अजून तुमची आसा?",
    "Sold or gifted it? The amount is still taxed in your hands.":
        "विकली वा भेट दिली? तरी ह्या रकमेचेर कर तुमचेरूच लागतलो.",
    "Tax on rent received late":
        "उशिरां मेळिल्ल्या भाड्याचेर कर",
    "Enter the arrears or the unpaid rent you got to see the tax.":
        "कर पळोवपाक मेळिल्लें थकपाक वा बुडीत भाडें भरात.",
    "Tax on this year’s rent":
        "ह्या वर्साच्या भाड्याचेर कर",
    "With this rent, your tax for the year is the same in both regimes.":
        "हें भाडें धरून, वर्साचो तुमचो कर दोनूय पद्दतींनी सारकोच.",
    "You no longer own the property, but the amount is still your income (section 23(2)).":
        "मालमत्ता आतां तुमची न्हय, तरी ही रक्कम तुमचेंच उत्पन्न (कलम 23(2)).",
    "Nothing else comes off this amount: not loan interest, not municipal tax.":
        "ह्या रकमेंतल्यान आनीक कांयच वजा जायना: ना रिणाचें व्याज, ना नगरपालिका कर.",
    "Count unpaid rent here only if it was left out of an earlier year’s income under rule 21. If it was taxed then, do not count it again.":
        "बुडीत भाडें हांगा तेन्नाच धरात जेन्ना तें नेम 21 प्रमाण आदल्या खंयच्याय वर्साच्या उत्पन्नांतल्यान वगळिल्लें. तेन्ना ताचेर कर लागिल्लो जाल्यार, परत धरूं नाकात.",
    "Received":
        "मेळ्ळें",
    "Arrears and unpaid rent recovered":
        "थकपाक आनी वसूल जाल्लें बुडीत भाडें",
    "Section 23(3), no bills needed":
        "कलम 23(3), बिलाची गरज ना",
    "Taxed as income from house property":
        "घर मालमत्तेचें उत्पन्न म्हूण करपात्र",
    "Extra tax, new regime":
        "चड कर, नवी पद्दत",
    "Extra tax, old regime":
        "चड कर, पोरणी पद्दत",
    "Without this rent":
        "हें भाडें नासतना",
    "With this rent":
        "हें भाडें धरून",
}

P = [
    (r"^Less " + RATE + r"$",
     "$1 वजा"),
    (r"^Taxed as income from house property: " + EM + A + EM2 + r"$",
     "घर मालमत्तेचें उत्पन्न म्हूण करपात्र: $1$2$3"),
    (r"^" + A + r" received in tax year (\d{4}-\d{2}), less " + RATE + r" \(section 23\(3\)\)\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     "कर वर्स $2 त $1 मेळ्ळे, $3 वजा करून (कलम 23(3)). चड कर: नव्या पद्दतींत $4, पोरण्या पद्दतींत $5."),
    (r"^With this rent, your tax for the year is lower in the new regime, by " + A + r"\.$",
     "हें भाडें धरून, वर्साचो तुमचो कर नव्या पद्दतींत $1 न उणो."),
    (r"^With this rent, your tax for the year is lower in the old regime, by " + A + r"\.$",
     "हें भाडें धरून, वर्साचो तुमचो कर पोरण्या पद्दतींत $1 न उणो."),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\.$",
     "आयकर कायदो, 2025 चें कलम 23 ह्या रकमेचेर ती मेळ्ळी त्या कर वर्सांत कर लायता, घर मालमत्तेचें उत्पन्न म्हूण, थेट $1 वजावटी उपरांत."),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\. For a tax year before 2026-27 the same rule is in section 25A of the Income-tax Act, 1961\.$",
     "आयकर कायदो, 2025 चें कलम 23 ह्या रकमेचेर ती मेळ्ळी त्या कर वर्सांत कर लायता, घर मालमत्तेचें उत्पन्न म्हूण, थेट $1 वजावटी उपरांत. 2026-27 आदल्या कर वर्सा खातीर होच नेम आयकर कायदो, 1961 च्या कलम 25A त आसा."),
    (r"^Added to your income for tax year (\d{4}-\d{2})$",
     "कर वर्स $1 च्या तुमच्या उत्पन्नांत जोडलें"),
    (r"^Tax with it " + A + r", without it " + A + r"$",
     "हें धरून कर $1, नासतना $2"),
    (r"^Rent received late " + A + r" in tax year (\d{4}-\d{2}): " + A + r" taxed after " + RATE + r"\. Extra tax " + A + r" \(new regime\), " + A + r" \(old regime\)\.$",
     "उशिरां मेळिल्लें भाडें $1, कर वर्स $2: $4 वजा करून $3 चेर कर. चड कर $5 (नवी पद्दत), $6 (पोरणी पद्दत)."),
]
