"""Nepali page hi/advance-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.ne.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="अग्रिम कर क्याल्कुलेटर",
    title=f"अग्रिम कर क्याल्कुलेटर नेपालीमा, {Y} | {C.SITE_NAME}",
    desc="वर्षको कर हाल्नुहोस् र हेर्नुहोस् कि अग्रिम कर (advance tax) को हरेक किस्ता कहिले र कति तिर्नुपर्छ, र ढिलो भए 234C को ब्याज कति लाग्छ।",
    blurb="अग्रिम करको हरेक किस्ता, त्यसको मिति र ढिलो भए ब्याज।",
    h1="अग्रिम कर क्याल्कुलेटर",
    lede="वर्षको आफ्नो कर हाल्नुहोस्, वा आयबाट निकाल्नुहोस्, र हेर्नुहोस् कि अग्रिम करको हरेक किस्ता कहिले र कति तिर्नुपर्छ, अहिलेसम्म कति तिरियो, र ढिलो भए ब्याज कति लाग्छ।",
    small="वर्षको करको तपाईंको अनुमान सही छ भन्ने मानिएको छ; आय बदलियो भने फेरि निकाल्नुहोस् र अर्को किस्ता मिलाउनुहोस्। " + SHORT,
    secs=[("किस्ता र मितिहरू", [
        "TDS र TCS पछि वर्षको कर ₹10,000 वा बढी हुनेले अग्रिम कर तिर्नुपर्छ।",
        "किस्ताहरू 15 जुन (15%), 15 सेप्टेम्बर (45%), 15 डिसेम्बर (75%) र 15 मार्च (100%) सम्म हुन्छन्।",
        "व्यवसायको आय नभएका 60 वर्ष वा माथिका बासिन्दाले अग्रिम कर तिर्नु पर्दैन।",
        "अनुमानित (presumptive) आय भएकाले पूरै अग्रिम कर 15 मार्चसम्म एकै पटक तिर्न सक्छन्।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Open e-Pay Tax on the income tax e-filing portal.":
        "आयकरको ई-फाइलिङ पोर्टलमा ई-पे ट्याक्स (e-Pay Tax) खोल्नुहोस्।",
    "Pay, then keep the challan: you enter it in your return.":
        "तिर्नुहोस्, अनि चलान राख्नुहोस्: त्यो रिटर्नमा हाल्नुपर्छ।",
    "300, self-assessment tax":
        "300, स्व-निर्धारण कर (self-assessment tax)",
    "100, advance tax":
        "100, अग्रिम कर (advance tax)",
})
P += [
    (r"^How to pay (−?₹[\d,.]+)$",
     "$1 कसरी तिर्ने"),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\.$",
     "चलान ITNS 280N, कर वर्ष $1 र माइनर हेड (minor head) $2 छान्नुहोस्।"),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\. Add the interest, (−?₹[\d,.]+): (−?₹[\d,.]+) in all\.$",
     "चलान ITNS 280N, कर वर्ष $1 र माइनर हेड (minor head) $2 छान्नुहोस्। ब्याज $3 जोड्नुहोस्: जम्मा $4।"),
]
