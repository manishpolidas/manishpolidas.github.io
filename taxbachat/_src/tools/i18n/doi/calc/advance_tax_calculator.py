"""Dogri page doi/advance-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.doi.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="अग्रिम टैक्स कैलकुलेटर",
    title=f"अग्रिम टैक्स कैलकुलेटर डोगरी च, {Y} | {C.SITE_NAME}",
    desc="साल दा टैक्स पाओ ते दिक्खो जे अग्रिम टैक्स (advance tax) दी हर किस्त कदूं ते किन्नी भरनी ऐ, ते चिर होने पर 234C दा ब्याज किन्ना बनग।",
    blurb="अग्रिम टैक्स दी हर किस्त, उसदी तरीक ते चिर होने पर ब्याज।",
    h1="अग्रिम टैक्स कैलकुलेटर",
    lede="साल दा अपना टैक्स पाओ, जां आमदनी थमां कड्ढो, ते दिक्खो जे अग्रिम टैक्स दी हर किस्त कदूं ते किन्नी भरनी ऐ, हून तगर दा भुगतान किन्ना ऐ, ते चिर होने पर ब्याज किन्ना बनग।",
    small="मन्नियै चलेआ गेआ ऐ जे साल दे टैक्स दा तुंदा अनुमान ठीक ऐ; आमदनी बदले तां परतियै कड्ढो ते अगली किस्त बदली लैओ। " + SHORT,
    secs=[("किस्तां ते तरीकां", [
        "जिंदा TDS ते TCS दे बाद साल दा टैक्स ₹10,000 जां मता बनदा ऐ, उनेंगी अग्रिम टैक्स भरना होंदा ऐ।",
        "किस्तां 15 जून (15%), 15 सितंबर (45%), 15 दिसंबर (75%) ते 15 मार्च (100%) तगर न।",
        "60 साल जां उप्पर दे निवासी जिंदी कोई व्यावसायिक आमदनी नेईं ऐ, उनेंगी अग्रिम टैक्स नेईं भरना पौंदा।",
        "अनुमानित (presumptive) आमदनी आह्ले पूरा अग्रिम टैक्स 15 मार्च तगर इक बारी च भरी सकदे न।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Open e-Pay Tax on the income tax e-filing portal.":
        "आयकर दे ई-फाइलिंग पोर्टल पर ई-पे टैक्स (e-Pay Tax) खोह्‌लो।",
    "Pay, then keep the challan: you enter it in your return.":
        "भरो, फ्ही चालान संभालियै रक्खो: ओह् तुसें रिटर्न च भरना ऐ।",
    "300, self-assessment tax":
        "300, स्व-आकलन टैक्स (self-assessment tax)",
    "100, advance tax":
        "100, अग्रिम टैक्स (advance tax)",
})
P += [
    (r"^How to pay (−?₹[\d,.]+)$",
     "$1 कि’यां भरचै"),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\.$",
     "चालान ITNS 280N, टैक्स साल $1 ते माइनर हेड (minor head) $2 चुनो।"),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\. Add the interest, (−?₹[\d,.]+): (−?₹[\d,.]+) in all\.$",
     "चालान ITNS 280N, टैक्स साल $1 ते माइनर हेड (minor head) $2 चुनो। ब्याज दे $3 जोड़ो: कुल $4।"),
]
