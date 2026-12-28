"""Sanskrit page sa/income-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.sa.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="आयकरगणकम्",
    title=f"आयकरगणकं संस्कृते, {Y} | {C.SITE_NAME}",
    desc="वेतनम् अन्यम् आयं च लिखतु: पुरातन-नूतनयोः उभयोः व्यवस्थयोः भवतः करः, कतमा न्यूनव्यया, TDS अनन्तरं कियत् देयम् अवशिष्टं च।",
    blurb="सर्वविधात् आयात् उभयोः व्यवस्थयोः भवतः करः, अधुना कियत् देयम् अवशिष्टं च।",
    h1="आयकरगणकम्",
    lede="स्ववेतनम् अन्यम् आयं च लिखतु, वार्षिकं करं नूतन-पुरातनव्यवस्थयोः पार्श्वे पार्श्वे पश्यतु: कतमा न्यूनव्यया, किमर्थम्, TDS अनन्तरं अधुना कियत् देयम् अवशिष्टं च। 2023-24 तः 2026-27 पर्यन्तम्।",
    small="एकस्मै व्यक्तये, सम्पूर्णवर्षस्य अङ्कैः सह। मूलधनलाभाः अस्य वर्षस्य हानीनाम् अनन्तरम्। विलम्बपूरणव्याजः, अग्रे नीताः हानयः, कृष्यायः च न अन्तर्भूताः। " + SHORT,
    secs=[("एतत् कथं कार्यं करोति", [
        "भवता लिखितैः अङ्कैः करः उभयोः व्यवस्थयोः पृथक् गण्यते, यस्यां न्यूनः सा सर्वोपरि दृश्यते।",
        "नूतनव्यवस्थायां ₹75,000 मानककर्तनं ₹12 लक्षपर्यन्तं करयोग्ये आये करलाघवं (rebate) च प्राप्यते; HRA 80C इव अधिकानि कर्तनानि न प्राप्यन्ते।",
        "पुरातनव्यवस्थायां HRA, 80C, 80D, गृहऋणव्याजः इव कर्तनानि प्राप्यन्ते।",
        "अधः गणनायां प्रत्येकं पदं दृश्यते, येन भवान् स्वेन Form 16 सह मेलयितुं शक्नोति।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "About this much TDS a month, if your employer spreads it over 12 months":
        "यदि नियोक्ता एतत् 12 मासेषु विभजति, तर्हि प्रतिमासं प्रायः एतावान् TDS",
    "About this much TDS a month, if your employer spreads it over 12 months and you have told them you want the old regime":
        "यदि नियोक्ता एतत् 12 मासेषु विभजति, तर्हि प्रतिमासं प्रायः एतावान् TDS (भवता च सः सूचितः यत् भवान् पुरातनव्यवस्थाम् इच्छति)",
    "Open if you are 60 or older, a non-resident, or want another year":
        "यदि भवतः वयः 60 अधिकं वा, भवान् अनिवासी, अन्यत् वर्षं वा अपेक्षितम्, तर्हि उद्घाटयतु",
})

# ---- Round 116: boxes worked out on another calculator (static/t/give-back.js), and the one next action (static/t/itax-income.js)
E.update({
    "Work it out from your share sales":
        "स्वस्य शेयर-विक्रयेभ्यः गणयतु",
    "Use this in the income tax calculator":
        "एतत् आयकरगणके उपयुञ्जताम्",
    "Filled in from the other calculator.":
        "अन्यस्मात् गणकात् पूरितम्।",
    "This box already had a figure, so we left it. Add this gain yourself:":
        "अस्मिन् कोष्ठे पूर्वमेव अङ्कः आसीत्, अतः सः तथैव रक्षितः। एतं लाभं स्वयं योजयतु:",
})
from tools.i18n.rx import A, D  # noqa: E402

P += [
    (r"^File your return by " + D + r" to get " + A + r" back\.$", "$2 प्रतिप्राप्तुं $1 पर्यन्तं विवरणपत्रं पूरयतु।"),
    (r"^Nothing more to pay\. File your return by " + D + r"\.$", "इतः परं किमपि देयं नास्ति। $1 पर्यन्तं विवरणपत्रं पूरयतु।"),
]
