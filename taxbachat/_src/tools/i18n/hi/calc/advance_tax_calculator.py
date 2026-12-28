"""Hindi page hi/advance-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.hi.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="अग्रिम कर कैलकुलेटर",
    title=f"अग्रिम कर (एडवांस टैक्स) कैलकुलेटर, वित्त वर्ष {Y} | {C.SITE_NAME}",
    desc="साल का कर डालें और देखें कि अग्रिम कर (advance tax) की हर किस्त कब और कितनी भरनी है, और देर होने पर 234C का ब्याज कितना बनेगा।",
    blurb="अग्रिम कर की हर किस्त, उसकी तारीख़ और देर होने पर ब्याज।",
    h1="अग्रिम कर कैलकुलेटर",
    lede="साल का अपना कर डालें, या आय से निकालें, और देखें कि अग्रिम कर की हर किस्त कब और कितनी भरनी है, अब तक का भुगतान कितना है, और देर होने पर ब्याज कितना बनेगा।",
    small="मानकर चला गया है कि साल के कर का आपका अनुमान सही है; आय बदले तो फिर से निकालें और अगली किस्त बदल लें। " + SHORT,
    secs=[("किस्तें और तारीख़ें", [
        "जिनका TDS और TCS के बाद साल का कर ₹10,000 या ज़्यादा बनता है, उन्हें अग्रिम कर भरना होता है।",
        "किस्तें 15 जून (15%), 15 सितंबर (45%), 15 दिसंबर (75%) और 15 मार्च (100%) तक हैं।",
        "60 साल या ऊपर के निवासी जिनकी कोई व्यावसायिक आय नहीं है, उन्हें अग्रिम कर नहीं भरना पड़ता।",
        "अनुमानित (presumptive) आय वाले पूरा अग्रिम कर 15 मार्च तक एक बार में भर सकते हैं।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Open e-Pay Tax on the income tax e-filing portal.":
        "आयकर के ई-फ़ाइलिंग पोर्टल पर ई-पे टैक्स (e-Pay Tax) खोलें।",
    "Pay, then keep the challan: you enter it in your return.":
        "भरें, फिर चालान सँभालकर रखें: उसे आप रिटर्न में डालेंगे।",
    "300, self-assessment tax":
        "300, स्व-आकलन कर (self-assessment tax)",
    "100, advance tax":
        "100, अग्रिम कर (advance tax)",
})
P += [
    (r"^How to pay (−?₹[\d,.]+)$",
     "$1 कैसे भरें"),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\.$",
     "चालान ITNS 280N, कर वर्ष $1 और माइनर हेड (minor head) $2 चुनें।"),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\. Add the interest, (−?₹[\d,.]+): (−?₹[\d,.]+) in all\.$",
     "चालान ITNS 280N, कर वर्ष $1 और माइनर हेड (minor head) $2 चुनें। ब्याज के $3 जोड़ें: कुल $4।"),
]
