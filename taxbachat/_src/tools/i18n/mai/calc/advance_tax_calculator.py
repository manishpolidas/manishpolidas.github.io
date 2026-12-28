"""Maithili page mai/advance-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.mai.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="अग्रिम कर कैलकुलेटर",
    title=f"अग्रिम कर कैलकुलेटर मैथिलीमे, {Y} | {C.SITE_NAME}",
    desc="सालक कर भरू आ देखू जे अग्रिम कर (advance tax) क प्रत्येक किस्त कहिया आ कतेक भरबाक अछि, आ देरी भेला पर 234C क सूद कतेक बनत।",
    blurb="अग्रिम करक प्रत्येक किस्त, ओकर तारीख आ देरी भेला पर सूद।",
    h1="अग्रिम कर कैलकुलेटर",
    lede="सालक अपन कर भरू, वा आयसँ निकालू, आ देखू जे अग्रिम करक प्रत्येक किस्त कहिया आ कतेक भरबाक अछि, एखन धरिक भुगतान कतेक अछि, आ देरी भेला पर सूद कतेक बनत।",
    small="मानि क' चलल गेल अछि जे सालक करक अहाँक अनुमान सही अछि; आय बदलय तँ फेरसँ निकालू आ अगिला किस्त बदलि लिअ। " + SHORT,
    secs=[("किस्त आ तारीख", [
        "जिनकर TDS आ TCS क बाद सालक कर ₹10,000 वा बेसी बनैत छनि, हुनका अग्रिम कर भरय पड़ैत छनि।",
        "किस्त 15 जून (15%), 15 सितम्बर (45%), 15 दिसम्बर (75%) आ 15 मार्च (100%) धरि अछि।",
        "60 साल वा ऊपरक निवासी जिनकर कोनो कारोबारी आय नहि छनि, हुनका अग्रिम कर नहि भरय पड़ैत छनि।",
        "अनुमानित (presumptive) आय बला पूरा अग्रिम कर 15 मार्च धरि एके बेरमे भरि सकैत छथि।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Open e-Pay Tax on the income tax e-filing portal.":
        "आयकरक ई-फाइलिंग पोर्टल पर ई-पे टैक्स (e-Pay Tax) खोलू।",
    "Pay, then keep the challan: you enter it in your return.":
        "भरू, फेर चालान सम्हारि क' राखू: ओ अहाँकेँ रिटर्नमे भरबाक अछि।",
    "300, self-assessment tax":
        "300, स्व-आकलन कर (self-assessment tax)",
    "100, advance tax":
        "100, अग्रिम कर (advance tax)",
})
P += [
    (r"^How to pay (−?₹[\d,.]+)$",
     "$1 कोना भरी"),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\.$",
     "चालान ITNS 280N, कर वर्ष $1 आ माइनर हेड (minor head) $2 चुनू।"),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\. Add the interest, (−?₹[\d,.]+): (−?₹[\d,.]+) in all\.$",
     "चालान ITNS 280N, कर वर्ष $1 आ माइनर हेड (minor head) $2 चुनू। सूदक $3 जोड़ू: कुल $4।"),
]
