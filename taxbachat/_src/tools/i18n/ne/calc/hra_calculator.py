"""Nepali page hi/hra-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.ne.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="HRA क्याल्कुलेटर",
    title=f"HRA क्याल्कुलेटर नेपालीमा, {Y} | {C.SITE_NAME}",
    desc="घरभाडा भत्ता (HRA) को करमुक्त भाग निकाल्नुहोस्: तीन सीमामध्ये जुन सबैभन्दा कम हुन्छ, र पुरानो र नयाँ व्यवस्थामा त्यसको असर।",
    blurb="घरभाडा भत्ता (HRA) को करमुक्त भाग, र त्यसले कति कर बचाउँछ।",
    h1="HRA क्याल्कुलेटर",
    lede="मूल तलब, HRA र भाडा हाल्नुहोस्, र हेर्नुहोस् कि तपाईंको घरभाडा भत्ताको कति भाग करमुक्त छ, र पुरानो व्यवस्थामा यसले कति कर बचाउँछ।",
    small="तलब, HRA र भाडा तपाईंले दिएका महिनामा बराबर बाँडिएका छन् र तपाईं बासिन्दा हुनुहुन्छ भन्ने मानिएको छ। " + SHORT,
    secs=[("तीन सीमा", [
        "करमुक्त HRA यी तीनमध्ये सबैभन्दा कम हुन्छ: तपाईंले पाएको HRA; भाडा घटाउ मूल तलब र DA को 10%; र मूल तलब र DA को 50% (मुम्बई, दिल्ली, कोलकाता, चेन्नई, बेङ्गलुरु, हैदराबाद, पुणे, अहमदाबादमा) वा 40% (अन्य ठाउँमा)।",
        "HRA को यो छुट पुरानो व्यवस्थामा मात्र पाइन्छ।",
        "वर्षमा ₹1 लाखभन्दा माथिको भाडा भए रोजगारदातालाई घरबेटीको PAN दिनुपर्छ।",
        "भाडा सम्झौता (rent agreement) र भाडाको रसिद वा बैंक रेकर्ड सुरक्षित राख्नुहोस्।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Compare the old and new regime":
        "पुरानो र नयाँ व्यवस्था तुलना गर्नुहोस्",
    "Needs your gross salary":
        "तपाईंको कुल तलब चाहिन्छ",
    "DA, rent that changed or part of the year, and who your landlord is, for a proof list":
        "DA, बदलिएको वा वर्षको केही भागको भाडा, र घरधनी को हो, प्रमाणको सूचीका लागि",
})
