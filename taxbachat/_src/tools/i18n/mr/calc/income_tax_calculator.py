"""Marathi page mr/income-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.mr.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="आयकर कॅल्क्युलेटर",
    title=f"आयकर कॅल्क्युलेटर मराठीत, {Y} | {C.SITE_NAME}",
    desc="पगार आणि इतर उत्पन्न भरा: जुन्या आणि नवीन, दोन्ही करप्रणालींमध्ये तुमचा कर, कोणती स्वस्त आहे आणि TDS नंतर किती भरायचे बाकी आहे.",
    blurb="प्रत्येक प्रकारच्या उत्पन्नावरून दोन्ही करप्रणालींमध्ये तुमचा कर, आणि अजून किती भरायचे बाकी आहे.",
    h1="आयकर कॅल्क्युलेटर",
    lede="तुमचा पगार आणि इतर उत्पन्न भरा, आणि वर्षाचा कर नवीन आणि जुन्या करप्रणालीत शेजारी शेजारी पाहा: कोणती स्वस्त आहे, का, आणि TDS नंतर अजून किती भरायचे बाकी आहे. 2023-24 ते 2026-27 पर्यंतसाठी.",
    small="एका व्यक्तीसाठी, पूर्ण वर्षाच्या आकड्यांसह. भांडवली नफा या वर्षीच्या तोट्यांनंतरचा आहे. उशिरा भरण्याचे व्याज, पुढे नेलेले तोटे आणि शेतीचे उत्पन्न धरलेले नाही. " + SHORT,
    secs=[("हे कसे चालते", [
        "तुम्ही भरलेल्या आकड्यांवरून कर दोन्ही करप्रणालींमध्ये वेगवेगळा काढला जातो, आणि ज्यात कमी असेल ती सर्वात वर दिसते.",
        "नवीन करप्रणालीत ₹75,000 ची प्रमाणित वजावट आणि ₹12 लाखांपर्यंतच्या करपात्र उत्पन्नावर सूट (rebate) मिळते; HRA आणि 80C सारख्या बहुतेक वजावटी मिळत नाहीत.",
        "जुन्या करप्रणालीत HRA, 80C, 80D आणि गृहकर्जाचे व्याज अशा वजावटी मिळतात.",
        "खालच्या हिशोबात प्रत्येक टप्पा दिसतो, म्हणजे तुम्ही तुमच्या Form 16 शी ताळमेळ घालू शकता."])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "About this much TDS a month, if your employer spreads it over 12 months":
        "नियोक्त्याने 12 महिन्यांत विभागले तर दर महिन्याला साधारण इतका TDS",
    "About this much TDS a month, if your employer spreads it over 12 months and you have told them you want the old regime":
        "नियोक्त्याने 12 महिन्यांत विभागले तर दर महिन्याला साधारण इतका TDS (आणि तुम्हाला जुनी करप्रणाली हवी असे तुम्ही त्यांना कळवले आहे)",
    "Open if you are 60 or older, a non-resident, or want another year":
        "तुमचे वय 60 किंवा जास्त असेल, तुम्ही अनिवासी असाल, किंवा दुसरे वर्ष हवे असेल तर उघडा",
})

# ---- Round 116: boxes worked out on another calculator (static/t/give-back.js), and the one next action (static/t/itax-income.js)
E.update({
    "Work it out from your share sales":
        "तुमच्या शेअर विक्रीवरून काढा",
    "Use this in the income tax calculator":
        "हे आयकर कॅल्क्युलेटरमध्ये वापरा",
    "Filled in from the other calculator.":
        "दुसऱ्या कॅल्क्युलेटरमधून भरले आहे.",
    "This box already had a figure, so we left it. Add this gain yourself:":
        "या कप्प्यात आधीच एक आकडा होता, म्हणून आम्ही तो तसाच ठेवला. हा नफा स्वतः मिळवा:",
})
from tools.i18n.rx import A, D  # noqa: E402

P += [
    (r"^File your return by " + D + r" to get " + A + r" back\.$", "$2 परत मिळवण्यासाठी $1 पर्यंत रिटर्न भरा."),
    (r"^Nothing more to pay\. File your return by " + D + r"\.$", "आणखी काही भरायचे नाही. $1 पर्यंत रिटर्न भरा."),
]
