"""Konkani page kok/advance-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.kok.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="आगाव कर कॅल्क्युलेटर",
    title=f"आगाव कर कॅल्क्युलेटर कोंकणींत, {Y} | {C.SITE_NAME}",
    desc="वर्साचो कर घालात आनी आगाव कराचो (advance tax) दर एक हप्तो केन्ना आनी कितलो भरचो, आनी उशीर जाल्यार 234C चें व्याज कितलें जातलें तें पळयात.",
    blurb="आगाव कराचो दर एक हप्तो, ताची तारीक आनी उशीर जाल्यार व्याज.",
    h1="आगाव कर कॅल्क्युलेटर",
    lede="वर्साचो तुमचो कर घालात, वा उत्पन्नांतल्यान काडात, आनी आगाव कराचो दर एक हप्तो केन्ना आनी कितलो भरचो, आतां मेरेन कितलें भरलां, आनी उशीर जाल्यार व्याज कितलें जातलें तें पळयात.",
    small="वर्साच्या कराचो तुमचो अदमास बरोबर आसा अशें मानलां; उत्पन्न बदललें जाल्यार परत मेजात आनी फुडलो हप्तो बदलात." + SHORT,
    secs=[("हप्ते आनी तारखो", [
        "TDS आनी TCS उपरांत जांचो वर्साचो कर ₹10,000 वा चड जाता, तांणी आगाव कर भरपाक जाय.",
        "हप्ते 15 जून (15%), 15 सप्टेंबर (45%), 15 डिसेंबर (75%) आनी 15 मार्च (100%) मेरेन आसात.",
        "60 वर्सां वा चड पिरायेचे निवासी, जांकां धंद्याचें उत्पन्न ना, तांणी आगाव कर भरपाची गरज ना.",
        "अनुमानीत (presumptive) उत्पन्न आशिल्ले सगळो आगाव कर 15 मार्च मेरेन एकाच फावटीं भरूं शकतात."])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Open e-Pay Tax on the income tax e-filing portal.":
        "आयकराच्या ई-फायलिंग पोर्टलाचेर ई-पे टॅक्स (e-Pay Tax) उगडात.",
    "Pay, then keep the challan: you enter it in your return.":
        "भरात, उपरांत चलन सांबाळून दवरात: तें तुमकां रिटर्नांत घालपाचें आसा.",
    "300, self-assessment tax":
        "300, स्व-मूल्यांकन कर (self-assessment tax)",
    "100, advance tax":
        "100, आगाव कर (advance tax)",
})
P += [
    (r"^How to pay (−?₹[\d,.]+)$",
     "$1 कशे भरप"),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\.$",
     "चलन ITNS 280N, कर वर्स $1 आनी मायनर हेड (minor head) $2 वेंचात."),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\. Add the interest, (−?₹[\d,.]+): (−?₹[\d,.]+) in all\.$",
     "चलन ITNS 280N, कर वर्स $1 आनी मायनर हेड (minor head) $2 वेंचात. व्याज $3 जोडात: एकूण $4."),
]
