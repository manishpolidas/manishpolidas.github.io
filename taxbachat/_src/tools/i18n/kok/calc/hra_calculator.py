"""Konkani page kok/hra-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.kok.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="HRA कॅल्क्युलेटर",
    title=f"HRA कॅल्क्युलेटर कोंकणींत, {Y} | {C.SITE_NAME}",
    desc="घर भाडें भत्त्याचो (HRA) करमुक्त भाग काडात: तीन मर्यादांतली सगळ्यांत उणी, आनी पोरणे आनी नव्या पद्दतींत ताचो परिणाम.",
    blurb="घर भाडें भत्त्याचो (HRA) करमुक्त भाग, आनी तातूंतल्यान कितलो कर वाचता.",
    h1="HRA कॅल्क्युलेटर",
    lede="मूळ पगार, HRA आनी भाडें घालात, आनी तुमच्या घर भाडें भत्त्याचो कितलो भाग करमुक्त आसा, आनी पोरणे पद्दतींत हाका लागून कितलो कर वाचता तें पळयात.",
    small="पगार, HRA आनी भाडें तुमी दिल्ल्या म्हयन्यांनी सारके वांटल्यात, आनी तुमी निवासी आसात अशें मानलां." + SHORT,
    secs=[("तीन मर्यादा", [
        "करमुक्त HRA ह्या तिगांतलें सगळ्यांत उणें आसता: तुमकां मेळिल्लें HRA; भाडें वजा मूळ पगार आनी DA चे 10%; आनी मूळ पगार आनी DA चे 50% (मुंबय, दिल्ली, कोलकाता, चेन्नय, बेंगळुरू, हैदराबाद, पुणें, अहमदाबाद हांगा) वा 40% (हेर कडेन).",
        "HRA ची ही सूट फकत पोरणे पद्दतींत मेळटा.",
        "वर्साक ₹1 लाखां परस चड भाडें आसल्यार मालकाक घर मालकाचो PAN दिवचो पडटा.",
        "भाडें करार (rent agreement) आनी भाड्याच्यो पावत्यो वा बँक रेकॉर्ड सांबाळून दवरात."])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Compare the old and new regime":
        "पोरणी आनी नवी पद्दत तुळा करात",
    "Needs your gross salary":
        "तुमचो एकूण पगार जाय",
    "DA, rent that changed or part of the year, and who your landlord is, for a proof list":
        "DA, बदलिल्लें वा वर्साच्या कांय भागाचें भाडें, आनी घराचो मालक कोण, पुराव्यांचे वळेरे खातीर",
})
