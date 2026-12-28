"""Dogri page doi/hra-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.doi.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="HRA कैलकुलेटर",
    title=f"HRA कैलकुलेटर डोगरी च, {Y} | {C.SITE_NAME}",
    desc="मकान कराया भत्ते (HRA) दा टैक्स-मुक्त हिस्सा कड्ढो: त्रै सीमाएं च जेह्ड़ा सारें शा घट्ट होऐ, ते परानी ते नमीं व्यवस्था च उसदा असर।",
    blurb="मकान कराया भत्ते (HRA) दा टैक्स-मुक्त हिस्सा, ते उस थमां किन्ना टैक्स बचदा ऐ।",
    h1="HRA कैलकुलेटर",
    lede="मूल तनखाह, HRA ते कराया पाओ, ते दिक्खो जे तुंदे मकान कराया भत्ते दा किन्ना हिस्सा टैक्स-मुक्त ऐ, ते परानी व्यवस्था च इस कन्नै किन्ना टैक्स बचदा ऐ।",
    small="मन्नियै चलेआ गेआ ऐ जे तनखाह, HRA ते कराया तुंदे दित्ते म्हीनें च बराबर बंटे न, ते तुस निवासी ओ। " + SHORT,
    secs=[("त्रै सीमां", [
        "टैक्स-मुक्त HRA इनें त्रौनें च सारें शा घट्ट होंदा ऐ: तुसें गी मिलेआ होआ HRA; कराया घटा मूल तनखाह ते DA दा 10%; ते मूल तनखाह ते DA दा 50% (मुंबई, दिल्ली, कोलकाता, चेन्नई, बेंगलुरु, हैदराबाद, पुणे, अहमदाबाद च) जां 40% (बाकी थाह्र)।",
        "HRA दी एह् छूट सिर्फ परानी व्यवस्था च मिलदी ऐ।",
        "साल च ₹1 लाख शा उप्पर दा कराया होऐ तां नियोक्ता गी मकान मालिक दा PAN देना होंदा ऐ।",
        "कराया समझौता (rent agreement) ते कराए दी रसीदां जां बैंक रिकॉर्ड सांभियै रक्खो।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Compare the old and new regime":
        "परानी ते नमीं व्यवस्था दी तुलना करो",
    "Needs your gross salary":
        "तुंदी कुल तनखाह चाहिदी ऐ",
    "DA, rent that changed or part of the year, and who your landlord is, for a proof list":
        "DA, बदलेआ जां साल दे किश हिस्से दा कराया, ते मकान मालक कु’न ऐ, सबूतें दी सूची आस्तै",
})
