"""Hindi page hi/income-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.hi.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="आयकर कैलकुलेटर",
    title=f"आयकर (इनकम टैक्स) कैलकुलेटर हिन्दी में, वित्त वर्ष {Y} | {C.SITE_NAME}",
    desc="वेतन और दूसरी आय डालें: पुरानी और नई, दोनों व्यवस्थाओं में आपका कर, कौन सी सस्ती है और TDS के बाद कितना भरना बाकी है।",
    blurb="हर तरह की आय से दोनों व्यवस्थाओं में आपका कर, और अभी कितना भरना बाकी है।",
    h1="आयकर कैलकुलेटर",
    lede="अपना वेतन और बाक़ी आय डालें, और साल का कर नई और पुरानी व्यवस्था में साथ-साथ देखें: कौन सी सस्ती है, क्यों, और TDS के बाद अभी कितना भरना बाक़ी है। 2023-24 से 2026-27 तक के लिए।",
    small="एक व्यक्ति के लिए, पूरे साल के आँकड़ों के साथ। पूँजीगत लाभ इस साल के घाटों के बाद के हैं। देर से भरने का ब्याज, आगे ले जाए गए घाटे और खेती की आय शामिल नहीं हैं। " + SHORT,
    secs=[("यह कैसे काम करता है", [
        "आपके डाले आँकड़ों से कर दोनों व्यवस्थाओं में अलग-अलग निकलता है, और जिसमें कम हो वह सबसे ऊपर दिखता है।",
        "नई व्यवस्था में ₹75,000 की मानक कटौती और ₹12 लाख तक की कर योग्य आय पर छूट (rebate) मिलती है; HRA और 80C जैसी ज़्यादातर कटौतियाँ नहीं मिलतीं।",
        "पुरानी व्यवस्था में HRA, 80C, 80D और गृह ऋण का ब्याज जैसी कटौतियाँ मिलती हैं।",
        "नीचे के हिसाब में हर क़दम दिखता है, ताकि आप अपने Form 16 से मिलान कर सकें।"])])

E, W, P = {'About this much TDS a month, if your employer spreads it over 12 months': 'अगर नियोक्ता इसे 12 महीनों में बाँटे, तो हर महीने लगभग इतना TDS',
           'About this much TDS a month, if your employer spreads it over 12 months and you have told them you want the old regime': 'अगर नियोक्ता इसे 12 महीनों में बाँटे, तो हर महीने लगभग इतना TDS (और आपने उन्हें बताया है कि आप पुरानी व्यवस्था चाहते हैं)'}, {}, []

# ---- Round 116: boxes worked out on another calculator (static/t/give-back.js), and the one next action (static/t/itax-income.js)
E.update({
    "Work it out from your share sales":
        "अपनी शेयर बिक्री से निकालें",
    "Use this in the income tax calculator":
        "इसे आयकर कैलकुलेटर में इस्तेमाल करें",
    "Filled in from the other calculator.":
        "दूसरे कैलकुलेटर से भरा गया।",
    "This box already had a figure, so we left it. Add this gain yourself:":
        "इस खाने में पहले से एक आँकड़ा था, इसलिए हमने उसे रहने दिया। यह लाभ ख़ुद जोड़ें:",
})
from tools.i18n.rx import A, D  # noqa: E402

P += [
    (r"^File your return by " + D + r" to get " + A + r" back\.$", "$2 वापस पाने के लिए $1 तक रिटर्न भरें।"),
    (r"^Nothing more to pay\. File your return by " + D + r"\.$", "अब और कुछ नहीं भरना है। $1 तक रिटर्न भरें।"),
]
