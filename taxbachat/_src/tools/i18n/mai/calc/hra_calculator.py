"""Maithili page mai/hra-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.mai.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="HRA कैलकुलेटर",
    title=f"HRA कैलकुलेटर मैथिलीमे, {Y} | {C.SITE_NAME}",
    desc="मकान भाड़ा भत्ता (HRA) क कर-मुक्त भाग निकालू: तीन सीमामे जे सबसँ कम हो, आ पुरान आ नव व्यवस्थामे ओकर असर।",
    blurb="मकान भाड़ा भत्ता (HRA) क कर-मुक्त भाग, आ ओहिसँ कतेक कर बचैत अछि।",
    h1="HRA कैलकुलेटर",
    lede="मूल दरमाहा, HRA आ भाड़ा भरू, आ देखू जे अहाँक मकान भाड़ा भत्ताक कतेक भाग कर-मुक्त अछि, आ पुरान व्यवस्थामे एहिसँ कतेक कर बचैत अछि।",
    small="मानि क' चलल गेल अछि जे दरमाहा, HRA आ भाड़ा अहाँक देल मास सभमे बराबर बँटल अछि, आ अहाँ निवासी छी। " + SHORT,
    secs=[("तीन सीमा", [
        "कर-मुक्त HRA एहि तीनूमे सबसँ कम होइत अछि: अहाँकेँ भेटल HRA; भाड़ा घटाउ मूल दरमाहा आ DA क 10%; आ मूल दरमाहा आ DA क 50% (मुंबई, दिल्ली, कोलकाता, चेन्नई, बेंगलुरु, हैदराबाद, पुणे, अहमदाबादमे) वा 40% (बाँकी ठाम)।",
        "HRA क ई छूट मात्र पुरान व्यवस्थामे भेटैत अछि।",
        "सालमे ₹1 लाखसँ ऊपरक भाड़ा हो तँ नियोक्ता केँ मकान मालिकक PAN देबय पड़ैत अछि।",
        "भाड़ा समझौता (rent agreement) आ भाड़ाक रसीद वा बैंक रिकॉर्ड सम्हारि क' राखू।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Compare the old and new regime":
        "पुरान आ नव व्यवस्थाक तुलना करू",
    "Needs your gross salary":
        "अहाँक कुल दरमाहा चाही",
    "DA, rent that changed or part of the year, and who your landlord is, for a proof list":
        "DA, बदलल वा सालक किछु हिस्साक भाड़ा, आ मकान मालिक के छथि, प्रमाणक सूचीक लेल",
})
