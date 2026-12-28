"""Hindi page hi/hra-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.hi.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="HRA कैलकुलेटर",
    title=f"HRA कैलकुलेटर हिन्दी में, वित्त वर्ष {Y} | {C.SITE_NAME}",
    desc="मकान किराया भत्ते (HRA) का कर-मुक्त हिस्सा निकालें: तीन सीमाओं में जो सबसे कम हो, और पुरानी और नई व्यवस्था में उसका असर।",
    blurb="मकान किराया भत्ते (HRA) का कर-मुक्त हिस्सा, और उससे कितना कर बचता है।",
    h1="HRA कैलकुलेटर",
    lede="मूल वेतन, HRA और किराया डालें, और देखें कि आपके मकान किराया भत्ते का कितना हिस्सा कर-मुक्त है, और पुरानी व्यवस्था में इससे कितना कर बचता है।",
    small="मानकर चला गया है कि वेतन, HRA और किराया आपके दिए महीनों में बराबर बँटे हैं, और आप निवासी हैं। " + SHORT,
    secs=[("तीन सीमाएँ", [
        "कर-मुक्त HRA इन तीनों में सबसे कम होता है: आपको मिला हुआ HRA; किराया घटा मूल वेतन और DA का 10%; और मूल वेतन और DA का 50% (मुंबई, दिल्ली, कोलकाता, चेन्नई, बेंगलुरु, हैदराबाद, पुणे, अहमदाबाद में) या 40% (बाक़ी जगह)।",
        "HRA की यह छूट केवल पुरानी व्यवस्था में मिलती है।",
        "साल में ₹1 लाख से ऊपर का किराया हो तो नियोक्ता को मकान मालिक का PAN देना होता है।",
        "किराया समझौता (rent agreement) और किराए की रसीदें या बैंक रिकॉर्ड संभालकर रखें।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Compare the old and new regime":
        "पुरानी और नई व्यवस्था की तुलना करें",
    "Needs your gross salary":
        "आपका सकल वेतन चाहिए",
    "DA, rent that changed or part of the year, and who your landlord is, for a proof list":
        "DA, बदला हुआ या साल के कुछ हिस्से का किराया, और मकान मालिक कौन है, सबूतों की सूची के लिए",
})
