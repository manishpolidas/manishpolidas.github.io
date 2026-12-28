"""Konkani page kok/march-tax-saver/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.kok.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="31 मार्चा आदीं कर बचत",
    title=f"31 मार्चा आदीं 80C आनी कर बचत, कोंकणींत | {C.SITE_NAME}",
    desc="80C, 80D आनी NPS त अजून कितली सुवात उरल्या, भरूंक नाशिल्ल्यान कितलो कर वता, आनी भरप पोरणे पद्दतींत फायद्याचें काय ना तें पळयात.",
    blurb="80C, 80D आनी NPS त उरिल्ली सुवात, आनी भरूंक नाशिल्ल्यान कराचें लुकसाण.",
    h1="31 मार्चा आदल्यो कर बचती (80C धरून)",
    lede=f"कर वर्स {Y} खातीर तुमी आदींच गुंतयल्लें तें घालात. हें पान दर एका मर्यादेंत उरिल्ली सुवात, दर एका रित्या सुवातेक लागून कराचें लुकसाण, आनी हीं भरल्यार पोरणी पद्दत खरेंच फायद्याची जाता काय ना तें दाखयता.",
    small=f"पगाराचें उत्पन्न आशिल्ल्या निवासी व्यक्ती खातीर, कर वर्स {Y}. मेजणी तुमच्या डिव्हायसाच्या तारखे वयल्यान जाता. " + SHORT,
    secs=[("लक्षांत दवरात", [
        "80C ची मर्यादा ₹1.5 लाख आनी तातूंत EPF, PPF, ELSS, जिविताचो विमो, भुरग्यांची शिकवणी फी आनी घर रिणाचें मुद्दल मेजतात. 80D आनी NPS ची सुवात वेगळी.",
        "ह्यो सगळ्यो वजावटी फकत पोरणे पद्दतींत मेळटात. नवी पद्दत स्वस्त आसल्यार फकत कर वाचोवंक गुंतवणूक करपाचो कांयच फायदो ना.",
        "जाचें लॉक-इन तुमकां सोंसूंक जायना अशी गुंतवणूक फकत करा खातीर करूं नाकात."])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, home loan, health premium, NPS, age. Any of these can change the answer":
        "HRA, घर रीण, भलायकी प्रिमियम, NPS, पिराय. हातूंतलें खंयचेंय जाप बदलूंक शकता",
})
