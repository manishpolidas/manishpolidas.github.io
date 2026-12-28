"""Sanskrit page sa/march-tax-saver/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.sa.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="31 मार्च तः पूर्वं करसञ्चयः",
    title=f"31 मार्च तः पूर्वं 80C करसञ्चयः च, संस्कृते | {C.SITE_NAME}",
    desc="पश्यतु 80C, 80D, NPS च मध्ये अधुना कियान् अवकाशः अवशिष्टः, अपूरणेन कियान् करः गच्छति, पूरणं पुरातनव्यवस्थायां लाभप्रदं न वा।",
    blurb="80C, 80D, NPS च मध्ये अवशिष्टः अवकाशः, अपूरणेन करहानिः च।",
    h1="31 मार्च तः पूर्वं करसञ्चयः (80C सहितः)",
    lede=f"करवर्षम् {Y} कृते यत् पूर्वम् एव निवेशितं तत् लिखतु। इदं पृष्ठं प्रत्येकसीमायाम् अवशिष्टम् अवकाशं, प्रत्येकरिक्तस्थानात् करहानिं, एतेषां पूरणेन पुरातनव्यवस्था वस्तुतः लाभप्रदा भवति न वा इति च दर्शयति।",
    small=f"वेतनायवते निवासिव्यक्तये, करवर्षम् {Y}। गणना भवतः यन्त्रस्य तिथ्या भवति। " + SHORT,
    secs=[("अवधेयम्", [
        "80C सीमा ₹1.5 लक्षम्, तस्यां EPF, PPF, ELSS, जीवनविमा, बालानां शिक्षणशुल्कं, गृहऋणस्य मूलधनं च गण्यन्ते। 80D NPS च अवकाशः पृथक्।",
        "एतानि सर्वाणि कर्तनानि केवलं पुरातनव्यवस्थायां प्राप्यन्ते। नूतनव्यवस्था न्यूनव्यया चेत् केवलं करं रक्षितुं निवेशे लाभः नास्ति।",
        "केवलं कराय तादृशं निवेशं न करोतु यस्य लॉक-इन भवान् सोढुं न शक्नोति।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, home loan, health premium, NPS, age. Any of these can change the answer":
        "HRA, गृहऋणम्, स्वास्थ्यप्रीमियम, NPS, वयः। एतेषु किमपि उत्तरं परिवर्तयितुं शक्नोति",
})
