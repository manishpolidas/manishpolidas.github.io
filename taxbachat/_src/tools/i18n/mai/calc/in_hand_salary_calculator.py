"""Maithili page mai/in-hand-salary-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.mai.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="हाथमे आबय बला दरमाहा",
    title=f"इन-हैंड सैलरी कैलकुलेटर मैथिलीमे, {Y} | {C.SITE_NAME}",
    desc="सालाना CTC भरू आ देखू जे PF, पेशा कर आ आयकर कटलाक बाद सभ मास बैंक खातामे कतेक आओत, दुनू कर व्यवस्थामे।",
    blurb="सालाना CTC सँ सभ मास हाथमे आबय बला दरमाहा, दुनू कर व्यवस्थामे।",
    h1="इन-हैंड सैलरी कैलकुलेटर",
    lede="अपन सालाना CTC भरू, आ देखू जे PF, पेशा कर आ आयकर कटलाक बाद सभ मास अहाँक बैंक खातामे कतेक आओत, नव आ पुरान, दुनू व्यवस्थामे।",
    small="अहाँक कर सालक कर केँ 12 मासमे बराबर बाँटि क' निकालल गेल अछि, मात्र तय दरमाहा पर। मानि लेल गेल अछि जे अहाँ निवासी छी, 60 सँ कम उमेरक छी, आ एहि नोकरीक अतिरिक्त कोनो आय नहि अछि। " + SHORT,
    secs=[("ई कोना काज करैत अछि", [
        "CTC ओ कुल रकम अछि जे कंपनी अहाँ पर साल भरिमे खर्च करैत अछि। एहिमे नियोक्ताक PF आ ग्रेच्युटी सेहो भ' सकैत अछि, जे अहाँक हाथमे नहि अबैत अछि।",
        "तय दरमाहामेसँ अहाँक अपन PF, पेशा कर आ आयकर (TDS) घटैत अछि, आ जे बाँचय से मासक इन-हैंड दरमाहा अछि।",
        "परिवर्तनशील दरमाहा (बोनस, इंसेंटिव) मासक आँकड़ामे नहि गनल जाइत अछि; ओ भेटला पर ऊपरसँ अबैत अछि।",
        "अंतिम बात अहाँक दरमाहा पर्ची (payslip) क अछि: नियोक्ता किछु मासमे बेसी TDS काटि सकैत छथि।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Variable pay, basic pay, PF, rent or the old regime. Open it if any of these apply":
        "परिवर्तनशील दरमाहा, मूल दरमाहा, PF, भाड़ा वा पुरान व्यवस्था। एहिमे सँ किछुओ लागू हो तँ खोलू",
})

# ---- Round 116: the month's figures, taken to the payslip checker
E.update({
    "Compare with my payslip": "हमर दरमाहा पर्ची (payslip) सँ मिलाउ",
})
