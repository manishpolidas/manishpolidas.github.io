"""Hindi page hi/march-tax-saver/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.hi.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="31 मार्च से पहले कर बचत",
    title=f"31 मार्च से पहले 80C और कर बचत, हिन्दी में | {C.SITE_NAME}",
    desc="देखें कि 80C, 80D और NPS में अभी कितनी गुंजाइश बची है, न भरने से कितना कर जाता है, और भरना पुरानी व्यवस्था में फ़ायदेमंद है या नहीं।",
    blurb="80C, 80D और NPS में बची गुंजाइश, और न भरने से कर का नुक़सान।",
    h1="31 मार्च से पहले की कर बचत (80C समेत)",
    lede=f"कर वर्ष {Y} के लिए जो पहले ही लगा चुके हैं वह डालें। यह पन्ना हर सीमा में बची गुंजाइश, हर खाली जगह से कर का नुक़सान, और यह दिखाता है कि इन्हें भरने से पुरानी व्यवस्था वाक़ई फ़ायदे में आती है या नहीं।",
    small=f"वेतन की आय वाले निवासी व्यक्ति के लिए, कर वर्ष {Y}। गिनती आपके डिवाइस की तारीख़ से होती है। " + SHORT,
    secs=[("ध्यान रखें", [
        "80C की सीमा ₹1.5 लाख है और उसमें EPF, PPF, ELSS, जीवन बीमा, बच्चों की ट्यूशन फ़ीस और गृह ऋण की मूल राशि गिनी जाती हैं। 80D और NPS की गुंजाइश अलग है।",
        "ये सारी कटौतियाँ केवल पुरानी व्यवस्था में मिलती हैं। नई व्यवस्था सस्ती हो तो सिर्फ़ कर बचाने के लिए निवेश करने का कोई फ़ायदा नहीं।",
        "सिर्फ़ कर के लिए ऐसा निवेश न करें जिसकी लॉक-इन आप झेल न सकें।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, home loan, health premium, NPS, age. Any of these can change the answer":
        "HRA, होम लोन, हेल्थ प्रीमियम, NPS, उम्र। इनमें से कोई भी नतीजा बदल सकता है",
})
