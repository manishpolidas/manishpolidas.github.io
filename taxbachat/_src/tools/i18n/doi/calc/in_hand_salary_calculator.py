"""Dogri page doi/in-hand-salary-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.doi.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="हत्थ च औने आह्ली तनखाह",
    title=f"इनें-हैंड सैलरी कैलकुलेटर डोगरी च, {Y} | {C.SITE_NAME}",
    desc="सालाना CTC पाओ ते दिक्खो जे PF, पेशेवर टैक्स ते इन्कम टैक्स कटोने दे बाद हर म्हीने बैंक खाते च किन्ना औग, दौनें टैक्स व्यवस्थाएं च।",
    blurb="सालाना CTC थमां हर म्हीने हत्थ च औने आह्ली तनखाह, दौनें टैक्स व्यवस्थाएं च।",
    h1="इनें-हैंड सैलरी कैलकुलेटर",
    lede="अपना सालाना CTC पाओ, ते दिक्खो जे PF, पेशेवर टैक्स ते इन्कम टैक्स कटोने दे बाद हर म्हीने तुंदे बैंक खाते च किन्ना औग, नमीं ते परानी, दौनें व्यवस्थाएं च।",
    small="तुंदा टैक्स साल दे टैक्स गी 12 म्हीनें च बराबर बंडियै कड्ढेआ गेआ ऐ, सिर्फ तय तनखाह पर। मन्नी लैता गेआ ऐ जे तुस निवासी ओ, 60 शा घट्ट उमर दे न, ते इस नौकरी दे अलावा कोई आमदनी नेईं ऐ। " + SHORT,
    secs=[("एह् कियां कम्म करदा ऐ", [
        "CTC ओह् कुल रकम ऐ जेह्ड़ा कंपनी तुस पर साल भर च खर्च करदी ऐ। इस च नियोक्ता दा PF ते ग्रेच्युटी बी होई सकदी ऐ, जेह्ड़ा तुंदे हत्थ च नेईं औंदी।",
        "तय तनखाह च थमां तुंदा अपना PF, पेशेवर टैक्स ते इन्कम टैक्स (TDS) घटदा ऐ, ते जेह्ड़ा बचे ओह् म्हीने दा इनें-हैंड तनखाह ऐ।",
        "परिवर्तनशील तनखाह (बोनस, इंसेंटिव) म्हीने दे आंकड़े च नेईं गिनेआ जंदा; ओह् मिलने पर उप्पर थमां औंदा ऐ।",
        "आखरी गल्ल तुंदी तनखाह पर्ची (payslip) कीती ऐ: नियोक्ता किश म्हीनें च मता TDS कट्टी सकदे न।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Variable pay, basic pay, PF, rent or the old regime. Open it if any of these apply":
        "बदलदी तनखाह, मूल तनखाह, PF, कराया जां परानी व्यवस्था। इंदे चा किश बी लागू होऐ तां खोह्‌लो",
})

# ---- Round 116: the month's figures, taken to the payslip checker
E.update({
    "Compare with my payslip": "मेरी तनखाह पर्ची (payslip) थमां मलाओ",
})
