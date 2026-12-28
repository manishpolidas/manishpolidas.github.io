"""Bodo page brx/advance-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.brx.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="एडभान्स खाजना कैलकुलेटर",
    title=f"एडभान्स खाजना कैलकुलेटर बड़ो रावआव, {Y} | {C.SITE_NAME}",
    desc="बोसोरनि खाजना लिर आरो नाय एडभान्स खाजनानि (advance tax) किस्ति फ्रोमबो माब्ला आरो बेसेबां होनांगौ, आरो देरि जायोब्ला 234C नि सुद बेसेबां जागोन।",
    blurb="एडभान्स खाजनानि किस्ति फ्रोमबो, बेनि तारिख आरो देरि जायोब्ला सुद।",
    h1="एडभान्स खाजना कैलकुलेटर",
    lede="बोसोरनि नोंथांनि खाजना लिर, एबा आयनिफ्राय दिहुन, आरो नाय एडभान्स खाजनानि किस्ति फ्रोमबो माब्ला आरो बेसेबां होनांगौ, दासिम बेसेबां होखांदों, आरो देरि जायोब्ला सुद बेसेबां जागोन।",
    small="गनायनाय जादों बोसोरनि खाजनानि नोंथांनि अनुमानआ थार; आय सोलायोब्ला फिन दिहुन आरो उननि किस्तिखौ सोलाय। " + SHORT,
    secs=[("किस्ति आरो तारिखफोर", [
        "TDS आरो TCS नि उनाव जाय मानसिनि बोसोरनि खाजना ₹10,000 एबा बांसिन जायो, बिसोरहा एडभान्स खाजना होनांगौ।",
        "किस्तिफोरा 15 जुन (15%), 15 सेप्टेम्बर (45%), 15 डिसेम्बर (75%) आरो 15 मार्स (100%) सिम।",
        "60 बोसोर एबा बेनिख्रुइ बांसिन बैसोनि थाग्रा जाय मानसिनि बेपारनि आय गैया, बिसोरहा एडभान्स खाजना होनांगौ नङा।",
        "प्रेजाम्पटिभ (presumptive) आय दंनाय मानसिफोरा गासै एडभान्स खाजनाखौ 15 मार्स सिम खेबसेयाव होनो हायो।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Open e-Pay Tax on the income tax e-filing portal.":
        "आयखाजना इ-फाइलिं पर्टेलआव इ-पे टेक्स (e-Pay Tax) खुलि।",
    "Pay, then keep the challan: you enter it in your return.":
        "हो, बेनि उनाव चालानखौ लाखि: बेखौ रिटार्नआव सोनांगोन।",
    "300, self-assessment tax":
        "300, सेल्फ-एसेसमेन्ट खाजना (self-assessment tax)",
    "100, advance tax":
        "100, एडभान्स खाजना (advance tax)",
})
P += [
    (r"^How to pay (−?₹[\d,.]+)$",
     "$1 खौ माबोरै होनो"),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\.$",
     "चालान ITNS 280N, खाजना बोसोर $1 आरो माइनर हेड (minor head) $2 सायख।"),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\. Add the interest, (−?₹[\d,.]+): (−?₹[\d,.]+) in all\.$",
     "चालान ITNS 280N, खाजना बोसोर $1 आरो माइनर हेड (minor head) $2 सायख। सुद $3 दाजाब: गासै $4।"),
]
