"""Marathi page mr/advance-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.mr.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="आगाऊ कर कॅल्क्युलेटर",
    title=f"आगाऊ कर कॅल्क्युलेटर मराठीत,{Y} | {C.SITE_NAME}",
    desc="वर्षाचा कर भरा आणि पाहा की आगाऊ कराचा (advance tax) प्रत्येक हप्ता केव्हा आणि किती भरायचा आहे, आणि उशीर झाल्यास 234C चे व्याज किती होईल.",
    blurb="आगाऊ कराचा प्रत्येक हप्ता, त्याची तारीख आणि उशीर झाल्यास व्याज.",
    h1="आगाऊ कर कॅल्क्युलेटर",
    lede="वर्षाचा तुमचा कर भरा, किंवा उत्पन्नावरून काढा, आणि पाहा की आगाऊ कराचा प्रत्येक हप्ता केव्हा आणि किती भरायचा आहे, आतापर्यंत किती भरले आहे, आणि उशीर झाल्यास व्याज किती होईल.",
    small="वर्षाच्या कराचा तुमचा अंदाज बरोबर आहे असे गृहीत धरले आहे; उत्पन्न बदलले तर पुन्हा काढा आणि पुढचा हप्ता बदला. " + SHORT,
    secs=[("हप्ते आणि तारखा", [
        "ज्यांचा TDS आणि TCS नंतर वर्षाचा कर ₹10,000 किंवा जास्त होतो, त्यांना आगाऊ कर भरावा लागतो.",
        "हप्ते 15 जून (15%), 15 सप्टेंबर (45%), 15 डिसेंबर (75%) आणि 15 मार्च (100%) पर्यंत आहेत.",
        "60 वर्षे किंवा जास्त वयाचे रहिवासी ज्यांचे व्यवसायाचे उत्पन्न नाही, त्यांना आगाऊ कर भरावा लागत नाही.",
        "अनुमानित (presumptive) उत्पन्न असलेले संपूर्ण आगाऊ कर 15 मार्चपर्यंत एकरकमी भरू शकतात."])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Open e-Pay Tax on the income tax e-filing portal.":
        "आयकराच्या ई-फायलिंग पोर्टलवर ई-पे टॅक्स (e-Pay Tax) उघडा.",
    "Pay, then keep the challan: you enter it in your return.":
        "भरा, मग चलन जपून ठेवा: ते तुम्हाला रिटर्नमध्ये टाकायचे आहे.",
    "300, self-assessment tax":
        "300, स्व-निर्धारण कर (self-assessment tax)",
    "100, advance tax":
        "100, आगाऊ कर (advance tax)",
})
P += [
    (r"^How to pay (−?₹[\d,.]+)$",
     "$1 कसे भरायचे"),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\.$",
     "चलन ITNS 280N, कर वर्ष $1 आणि मायनर हेड (minor head) $2 निवडा."),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\. Add the interest, (−?₹[\d,.]+): (−?₹[\d,.]+) in all\.$",
     "चलन ITNS 280N, कर वर्ष $1 आणि मायनर हेड (minor head) $2 निवडा. व्याज $3 जोडा: एकूण $4."),
]
