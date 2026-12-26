"""Marathi page mr/rent-arrears-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rent_arrears.py (the form and the page; the 30% of section 23(3) in RATES, read here too),
static/t/rent-arrears.js (the results). Generated for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE
from tools.rent_arrears import RATES

_P = f"{RATES['ded'] * 100:g}%"            # 30%: section 23(3)
_K = f"{100 - RATES['ded'] * 100:g}%"      # 70%: the part taxed

PAGE = dict(
    name="थकीत भाड्यावरील कर".format(P=_P, K=_K),
    title="थकीत भाड्यावरील कर कॅल्क्युलेटर (कलम 23, जुने 25A), मराठीत".format(P=_P, K=_K) + " | " + C.SITE_NAME,
    desc="भाडेकरूकडून जुने थकीत भाडे किंवा बुडीत भाडे परत मिळाले? {P} थेट वजावटीनंतर करपात्र {K} भाग आणि दोन्ही करप्रणालींमधील जादा कर पाहा.".format(P=_P, K=_K),
    blurb="जुने थकीत किंवा बुडीत भाडे परत मिळाले? {P} वजा करून करपात्र भाग आणि प्रत्येक करप्रणालीतील जादा कर पाहा.".format(P=_P, K=_K),
    h1="थकीत भाड्यावरील कर कॅल्क्युलेटर".format(P=_P, K=_K),
    lede="ज्या घरमालकांना जुने भाडे उशिरा मिळते त्यांच्यासाठी: भाडेवाढ किंवा वादानंतरची थकबाकी, किंवा बुडीत समजून सोडलेले आणि नंतर वसूल झालेले भाडे. रक्कम आणि तुमचे इतर उत्पन्न भरा, आणि किती रकमेवर कर लागेल व प्रत्येक करप्रणालीत किती जादा कर येईल ते पाहा.".format(P=_P, K=_K),
    small="ज्या कर वर्षात पैसे मिळाले त्याच वर्षी या रकमेवर कर लागतो, घरमालमत्तेपासूनचे उत्पन्न म्हणून, {P} थेट वजावटीनंतर (कलम 23). जादा कर म्हणजे ही रक्कम धरून आणि न धरता तुमच्या करातील फरक, सवलत (rebate), अधिभार आणि सेस धरून.".format(P=_P, K=_K) + " " + SHORT,
    secs=[
        ("हिशोब कसा होतो", [
            "थकीत भाडे, किंवा नंतर वसूल झालेले बुडीत भाडे, ज्या कर वर्षात पैसे मिळाले त्या वर्षाचे उत्पन्न आहे, भाडे ज्या वर्षाचे होते त्याचे नाही (आयकर कायदा, 2025 चे कलम 23(1), जुने 25A).".format(P=_P, K=_K),
            "कोणत्याही बिलाशिवाय {P} वजा होतात (कलम 23(3)); याशिवाय काहीही वजा होत नाही, ना कर्जाचे व्याज, ना महापालिका कर. उरलेल्या {K} वर तुमच्या स्लॅब दराने कर लागतो.".format(P=_P, K=_K),
            "मालमत्ता आता तुमची नसली तरी कर तुमच्यावरच लागतो (कलम 23(2)). {P} वजावट नवीन करप्रणालीतही मिळते: कलम 202(2) ती काढून घेत नाही.".format(P=_P, K=_K),
        ]),
        ("हे तपासा", [
            "न मिळालेले भाडे त्या वर्षाच्या उत्पन्नातून तेव्हाच वगळले जाते जेव्हा आयकर नियम, 2026 च्या नियम 21 च्या अटी पूर्ण होतात: भाडेकरार खरा, भाडेकरूने जागा सोडली किंवा त्याला काढण्यासाठी पावले उचलली, आणि वसुलीसाठी कायदेशीर पावले उचलली किंवा ती निरुपयोगी ठरतील. तेव्हा ज्या भाड्यावर कर लागला, ते पुन्हा मोजू नका.".format(P=_P, K=_K),
            "ही रक्कम रिटर्नच्या Schedule HP मध्ये दाखवा, आणि भाडेकरूच्या भरण्याच्या नोंदी व न्यायालय किंवा तडजोडीची कागदपत्रे ठेवा.".format(P=_P, K=_K),
        ]),
    ])

W = {}

E = {
    "The rent you got late":
        "उशिरा मिळालेले भाडे",
    "Arrears of rent received":
        "मिळालेले थकीत भाडे",
    "Rent for an earlier period that the tenant paid you late, such as back rent after a rent rise":
        "आधीच्या काळाचे भाडे जे भाडेकरूने उशिरा दिले, जसे भाडेवाढीनंतरची थकबाकी",
    "Unpaid rent recovered":
        "वसूल झालेले बुडीत भाडे",
    "Rent you left out of an earlier year’s income as lost, and have now got back":
        "जे भाडे आधीच्या एखाद्या वर्षाच्या उत्पन्नातून बुडीत म्हणून वगळले होते आणि आता परत मिळाले",
    "Do you still own the property?":
        "मालमत्ता अजून तुमची आहे का?",
    "Sold or gifted it? The amount is still taxed in your hands.":
        "विकली किंवा भेट दिली? तरीही या रकमेवर कर तुमच्यावरच लागेल.",
    "Tax on rent received late":
        "उशिरा मिळालेल्या भाड्यावरील कर",
    "Enter the arrears or the unpaid rent you got to see the tax.":
        "कर पाहण्यासाठी मिळालेले थकीत किंवा बुडीत भाडे भरा.",
    "Tax on this year’s rent":
        "या वर्षाच्या भाड्यावरील कर",
    "With this rent, your tax for the year is the same in both regimes.":
        "हे भाडे धरून, वर्षाचा तुमचा कर दोन्ही करप्रणालींमध्ये सारखाच आहे.",
    "You no longer own the property, but the amount is still your income (section 23(2)).":
        "मालमत्ता आता तुमची नाही, तरीही ही रक्कम तुमचेच उत्पन्न आहे (कलम 23(2)).",
    "Nothing else comes off this amount: not loan interest, not municipal tax.":
        "या रकमेतून आणखी काहीही वजा होत नाही: ना कर्जाचे व्याज, ना महापालिका कर.",
    "Count unpaid rent here only if it was left out of an earlier year’s income under rule 21. If it was taxed then, do not count it again.":
        "बुडीत भाडे इथे तेव्हाच धरा जेव्हा ते नियम 21 नुसार आधीच्या एखाद्या वर्षाच्या उत्पन्नातून वगळले होते. तेव्हा त्यावर कर लागला असेल, तर पुन्हा धरू नका.",
    "Received":
        "मिळाले",
    "Arrears and unpaid rent recovered":
        "थकीत आणि वसूल झालेले बुडीत भाडे",
    "Section 23(3), no bills needed":
        "कलम 23(3), बिलाची गरज नाही",
    "Taxed as income from house property":
        "घरमालमत्तेपासूनचे उत्पन्न म्हणून करपात्र",
    "Extra tax, new regime":
        "जादा कर, नवीन करप्रणाली",
    "Extra tax, old regime":
        "जादा कर, जुनी करप्रणाली",
    "Without this rent":
        "हे भाडे न धरता",
    "With this rent":
        "हे भाडे धरून",
}

P = [
    (r"^Less " + RATE + r"$",
     "$1 वजा"),
    (r"^Taxed as income from house property: " + EM + A + EM2 + r"$",
     "घरमालमत्तेपासूनचे उत्पन्न म्हणून करपात्र: $1$2$3"),
    (r"^" + A + r" received in tax year (\d{4}-\d{2}), less " + RATE + r" \(section 23\(3\)\)\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     "कर वर्ष $2 मध्ये $1 मिळाले, $3 वजा (कलम 23(3)). जादा कर: नवीन करप्रणालीत $4, जुन्या करप्रणालीत $5."),
    (r"^With this rent, your tax for the year is lower in the new regime, by " + A + r"\.$",
     "हे भाडे धरून, वर्षाचा तुमचा कर नवीन करप्रणालीत $1 ने कमी आहे."),
    (r"^With this rent, your tax for the year is lower in the old regime, by " + A + r"\.$",
     "हे भाडे धरून, वर्षाचा तुमचा कर जुन्या करप्रणालीत $1 ने कमी आहे."),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\.$",
     "आयकर कायदा, 2025 चे कलम 23 ही रक्कम ज्या कर वर्षात मिळाली त्या वर्षी करपात्र ठरवते, घरमालमत्तेपासूनचे उत्पन्न म्हणून, $1 थेट वजावटीनंतर."),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\. For a tax year before 2026-27 the same rule is in section 25A of the Income-tax Act, 1961\.$",
     "आयकर कायदा, 2025 चे कलम 23 ही रक्कम ज्या कर वर्षात मिळाली त्या वर्षी करपात्र ठरवते, घरमालमत्तेपासूनचे उत्पन्न म्हणून, $1 थेट वजावटीनंतर. 2026-27 च्या आधीच्या कर वर्षासाठी हाच नियम आयकर कायदा, 1961 च्या कलम 25A मध्ये आहे."),
    (r"^Added to your income for tax year (\d{4}-\d{2})$",
     "कर वर्ष $1 च्या तुमच्या उत्पन्नात जोडले"),
    (r"^Tax with it " + A + r", without it " + A + r"$",
     "हे धरून कर $1, न धरता $2"),
    (r"^Rent received late " + A + r" in tax year (\d{4}-\d{2}): " + A + r" taxed after " + RATE + r"\. Extra tax " + A + r" \(new regime\), " + A + r" \(old regime\)\.$",
     "उशिरा मिळालेले भाडे $1, कर वर्ष $2: $4 वजा करून $3 वर कर. जादा कर $5 (नवीन करप्रणाली), $6 (जुनी करप्रणाली)."),
]
