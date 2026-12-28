"""Marathi page mr/in-hand-salary-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.mr.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="हातात येणारा पगार",
    title=f"इन-हँड पगार कॅल्क्युलेटर मराठीत, {Y} | {C.SITE_NAME}",
    desc="वार्षिक CTC भरा आणि पाहा की PF, व्यवसाय कर आणि आयकर कापल्यानंतर दर महिन्याला बँक खात्यात किती येईल, दोन्ही करप्रणालींमध्ये.",
    blurb="वार्षिक CTC मधून दर महिन्याला हातात येणारा पगार, दोन्ही करप्रणालींमध्ये.",
    h1="इन-हँड पगार कॅल्क्युलेटर",
    lede="तुमचा वार्षिक CTC भरा, आणि पाहा की PF, व्यवसाय कर आणि आयकर कापल्यानंतर दर महिन्याला तुमच्या बँक खात्यात किती येईल, नवीन आणि जुनी, दोन्ही करप्रणालींमध्ये.",
    small="तुमचा कर वर्षाचा कर 12 महिन्यांत समान वाटून काढला आहे, फक्त ठरलेल्या पगारावर. तुम्ही रहिवासी आहात, 60 पेक्षा कमी वयाचे आहात, आणि या नोकरीशिवाय दुसरे उत्पन्न नाही, असे गृहीत धरले आहे. " + SHORT,
    secs=[("हे कसे चालते", [
        "CTC म्हणजे कंपनी वर्षभरात तुमच्यावर खर्च करते ती एकूण रक्कम. यात नियोक्त्याचा PF आणि ग्रॅच्युइटीही असू शकते, जी तुमच्या हातात येत नाही.",
        "ठरलेल्या पगारातून तुमचा स्वतःचा PF, व्यवसाय कर आणि आयकर (TDS) वजा होतो, आणि जे उरते तो महिन्याचा इन-हँड पगार.",
        "परिवर्तनीय पगार (बोनस, इन्सेंटिव्ह) महिन्याच्या आकड्यात धरला जात नाही; तो मिळाल्यावर वरून येतो.",
        "शेवटी तुमची पगार स्लिप (payslip) ग्राह्य: नियोक्ते काही महिन्यांत जास्त TDS कापू शकतात."])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Variable pay, basic pay, PF, rent or the old regime. Open it if any of these apply":
        "बदलता पगार, मूळ पगार, PF, भाडे किंवा जुनी करप्रणाली. यातील काही लागू असेल तर उघडा",
})

# ---- Round 116: the month's figures, taken to the payslip checker
E.update({
    "Compare with my payslip": "माझ्या पगार स्लिपशी (payslip) तुलना करा",
})
