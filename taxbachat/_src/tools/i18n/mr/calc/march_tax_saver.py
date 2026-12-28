"""Marathi page mr/march-tax-saver/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.mr.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="31 मार्चपूर्वी कर बचत",
    title=f"31 मार्चपूर्वी 80C आणि कर बचत, मराठीत | {C.SITE_NAME}",
    desc="पाहा की 80C, 80D आणि NPS मध्ये अजून किती जागा उरली आहे, न भरल्याने किती कर जातो, आणि भरणे जुन्या करप्रणालीत फायद्याचे आहे की नाही.",
    blurb="80C, 80D आणि NPS मध्ये उरलेली जागा, आणि न भरल्याने होणारे करातील नुकसान.",
    h1="31 मार्चपूर्वीची कर बचत (80C सह)",
    lede=f"कर वर्ष {Y} साठी जे आधीच गुंतवले आहे ते भरा. हे पान प्रत्येक मर्यादेत उरलेली जागा, प्रत्येक रिकाम्या जागेमुळे होणारे करातील नुकसान, आणि ती भरल्याने जुनी करप्रणाली खरोखर फायद्याची ठरते की नाही हे दाखवते.",
    small=f"पगाराचे उत्पन्न असलेल्या रहिवासी व्यक्तीसाठी, कर वर्ष {Y}. दिवसांची मोजणी तुमच्या डिव्हाइसच्या तारखेनुसार होते. " + SHORT,
    secs=[("लक्षात ठेवा", [
        "80C ची मर्यादा ₹1.5 लाख आहे आणि त्यात EPF, PPF, ELSS, आयुर्विमा, मुलांचे शिकवणी शुल्क आणि गृहकर्जाची मुद्दल धरली जाते. 80D आणि NPS ची जागा वेगळी आहे.",
        "या सर्व वजावटी फक्त जुन्या करप्रणालीत मिळतात. नवीन करप्रणाली स्वस्त असेल तर फक्त कर वाचवण्यासाठी गुंतवणूक करण्यात काही फायदा नाही.",
        "फक्त करासाठी अशी गुंतवणूक करू नका जिचा लॉक-इन तुम्हाला झेपणार नाही."])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, home loan, health premium, NPS, age. Any of these can change the answer":
        "HRA, गृहकर्ज, आरोग्य प्रीमियम, NPS, वय. यातील काहीही उत्तर बदलू शकते",
})
