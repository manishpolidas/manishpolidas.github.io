"""Konkani page kok/in-hand-salary-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.kok.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="हातांत येवपी पगार",
    title=f"इन-हँड पगार कॅल्क्युलेटर कोंकणींत, {Y} | {C.SITE_NAME}",
    desc="वर्सुकी CTC घालात आनी PF, वेवसाय कर आनी आयकर कापल्या उपरांत दर म्हयन्याक बँक खात्यांत कितले येतले तें पळयात, दोनूय कर पद्दतींनी.",
    blurb="वर्सुकी CTC वयल्यान दर म्हयन्याक हातांत येवपी पगार, दोनूय कर पद्दतींनी.",
    h1="इन-हँड पगार कॅल्क्युलेटर",
    lede="तुमची वर्सुकी CTC घालात, आनी PF, वेवसाय कर आनी आयकर कापल्या उपरांत दर म्हयन्याक तुमच्या बँक खात्यांत कितले येतले तें पळयात, नवी आनी पोरणी, दोनूय पद्दतींनी.",
    small="तुमचो कर वर्साचो कर 12 म्हयन्यांनी सारको वांटून काडला, फकत थारायिल्ल्या पगाराचेर. तुमी निवासी आसात, 60 परस उण्या पिरायेचे आसात, आनी ह्या नोकरे भायर हेर उत्पन्न ना अशें मानलां." + SHORT,
    secs=[("हें कशें काम करता", [
        "CTC म्हळ्यार कंपनी वर्साक तुमचेर खर्च करता ती एकूण रकम. हातूंत मालकाचो PF आनी ग्रॅच्युइटीय आसूं येता, जी तुमच्या हातांत येना.",
        "थारायिल्ल्या पगारांतल्यान तुमचो स्वताचो PF, वेवसाय कर आनी आयकर (TDS) वजा जाता, आनी उरता तो म्हयन्याचो इन-हँड पगार.",
        "बदलतो पगार (बोनस, इन्सेंटिव) म्हयन्याच्या आंकड्यांत मेजना; तो मेळटना वयल्यान येता.",
        "निमणें उतर तुमच्या पगार पावतीचें (payslip): मालक कांय म्हयन्यांनी चड TDS कापूं शकता."])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Variable pay, basic pay, PF, rent or the old regime. Open it if any of these apply":
        "बदलपी पगार, मूळ पगार, PF, भाडें वा पोरणी पद्दत. हातूंतलें कांय लागू जाता जाल्यार उगडात",
})

# ---- Round 116: the month's figures, taken to the payslip checker
E.update({
    "Compare with my payslip": "म्हज्या पगार पावते (payslip) कडेन जुळोवन पळयात",
})
