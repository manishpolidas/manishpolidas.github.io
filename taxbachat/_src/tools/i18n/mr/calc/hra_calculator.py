"""Marathi page mr/hra-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.mr.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="HRA कॅल्क्युलेटर",
    title=f"HRA कॅल्क्युलेटर मराठीत, {Y} | {C.SITE_NAME}",
    desc="घरभाडे भत्त्याचा (HRA) करमुक्त भाग काढा: तीन मर्यादांपैकी जी सर्वात कमी असेल ती, आणि जुन्या व नवीन करप्रणालीत तिचा परिणाम.",
    blurb="घरभाडे भत्त्याचा (HRA) करमुक्त भाग, आणि त्यामुळे किती कर वाचतो.",
    h1="HRA कॅल्क्युलेटर",
    lede="मूळ पगार, HRA आणि भाडे भरा, आणि पाहा की तुमच्या घरभाडे भत्त्याचा किती भाग करमुक्त आहे, आणि जुन्या करप्रणालीत यामुळे किती कर वाचतो.",
    small="पगार, HRA आणि भाडे तुम्ही दिलेल्या महिन्यांत समान विभागलेले आहेत, आणि तुम्ही रहिवासी आहात, असे गृहीत धरले आहे. " + SHORT,
    secs=[("तीन मर्यादा", [
        "करमुक्त HRA या तिन्हींपैकी सर्वात कमी असतो: तुम्हाला मिळालेला HRA; भाडे वजा मूळ पगार आणि DA चे 10%; आणि मूळ पगार आणि DA चे 50% (मुंबई, दिल्ली, कोलकाता, चेन्नई, बेंगळुरू, हैदराबाद, पुणे, अहमदाबादमध्ये) किंवा 40% (इतर ठिकाणी).",
        "HRA ची ही सवलत फक्त जुन्या करप्रणालीत मिळते.",
        "वर्षाला ₹1 लाखापेक्षा जास्त भाडे असेल तर नियोक्त्याला घरमालकाचा PAN द्यावा लागतो.",
        "भाडे करार (rent agreement) आणि भाड्याच्या पावत्या किंवा बँक नोंदी जपून ठेवा."])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Compare the old and new regime":
        "जुन्या आणि नवीन करप्रणालीची तुलना करा",
    "Needs your gross salary":
        "तुमचा एकूण पगार लागेल",
    "DA, rent that changed or part of the year, and who your landlord is, for a proof list":
        "DA, बदललेले किंवा वर्षाच्या काही भागाचे भाडे, आणि घरमालक कोण आहे, पुराव्यांच्या यादीसाठी",
})
