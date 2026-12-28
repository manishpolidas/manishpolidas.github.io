"""Konkani page kok/income-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.kok.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="आयकर कॅल्क्युलेटर",
    title=f"आयकर कॅल्क्युलेटर कोंकणींत, {Y} | {C.SITE_NAME}",
    desc="पगार आनी हेर उत्पन्न घालात: पोरणी आनी नवी, दोनूय पद्दतींनी तुमचो कर, खंयची स्वस्त आनी TDS उपरांत कितलो भरपाचो उरला.",
    blurb="सगळ्या तरेच्या उत्पन्ना वयल्यान दोनूय पद्दतींनी तुमचो कर, आनी अजून कितलो भरपाचो उरला.",
    h1="आयकर कॅल्क्युलेटर",
    lede="तुमचो पगार आनी हेर उत्पन्न घालात, आनी वर्साचो कर नवी आनी पोरणी पद्दतींत कुशीकुशीन पळयात: खंयची स्वस्त, कित्याक, आनी TDS उपरांत अजून कितलो भरपाचो उरला. 2023-24 ते 2026-27 मेरेन.",
    small="एका व्यक्ती खातीर, पुराय वर्साच्या आंकड्यां सयत. भांडवली फायदो ह्या वर्साच्या लुकसाणी उपरांतचो. उशिरा भरल्यार व्याज, फुडें व्हेल्लें लुकसाण आनी शेतीचें उत्पन्न धरूंक ना." + SHORT,
    secs=[("हें कशें काम करता", [
        "तुमी घाल्ल्या आंकड्यां वयल्यान कर दोनूय पद्दतींनी वेगवेगळो काडटात, आनी जातूंत उणो आसा ती सगळ्यांत वयर दिसता.",
        "नव्या पद्दतींत ₹75,000 ची प्रमाणीत वजावट आनी ₹12 लाखां मेरेनच्या कर लागपी उत्पन्नाचेर सूट (rebate) मेळटा; HRA आनी 80C सारक्यो चडश्यो वजावटी मेळनात.",
        "पोरणे पद्दतींत HRA, 80C, 80D आनी घर रिणाचें व्याज सारक्यो वजावटी मेळटात.",
        "सकयल्या हिशोबांत दर एक पावल दिसता, तुमच्या Form 16 कडेन जुळोवन पळोवंक."])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "About this much TDS a month, if your employer spreads it over 12 months":
        "मालकान 12 म्हयन्यांनी वांटलो जाल्यार, दर म्हयन्याक अदमासान इतलो TDS",
    "About this much TDS a month, if your employer spreads it over 12 months and you have told them you want the old regime":
        "मालकान 12 म्हयन्यांनी वांटलो जाल्यार, दर म्हयन्याक अदमासान इतलो TDS (आनी तुमकां पोरणी पद्दत जाय अशें तुमी ताका कळयलां)",
    "Open if you are 60 or older, a non-resident, or want another year":
        "तुमची पिराय 60 वा चड आसल्यार, तुमी अनिवासी आसल्यार, वा दुसरें वर्स जाय आसल्यार उगडात",
})
