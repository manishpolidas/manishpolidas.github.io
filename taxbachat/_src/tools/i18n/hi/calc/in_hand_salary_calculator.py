"""Hindi page hi/in-hand-salary-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.hi.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="हाथ में आने वाला वेतन",
    title=f"इन-हैंड सैलरी कैलकुलेटर हिन्दी में, वित्त वर्ष {Y} | {C.SITE_NAME}",
    desc="सालाना CTC डालें और देखें कि PF, पेशेवर कर और आयकर कटने के बाद हर महीने बैंक खाते में कितना आएगा, दोनों कर व्यवस्थाओं में।",
    blurb="सालाना CTC से हर महीने हाथ में आने वाला वेतन, दोनों कर व्यवस्थाओं में।",
    h1="इन-हैंड सैलरी कैलकुलेटर",
    lede="अपना सालाना CTC डालें, और देखें कि PF, पेशेवर कर और आयकर कटने के बाद हर महीने आपके बैंक खाते में कितना आएगा, नई और पुरानी, दोनों व्यवस्थाओं में।",
    small="आपका कर साल के कर को 12 महीनों में बराबर बाँटकर निकाला गया है, सिर्फ़ तय वेतन पर। मान लिया गया है कि आप निवासी हैं, 60 से कम उम्र के हैं, और इस नौकरी के अलावा कोई आय नहीं है। " + SHORT,
    secs=[("यह कैसे काम करता है", [
        "CTC वह कुल रकम है जो कंपनी आप पर साल भर में ख़र्च करती है। इसमें नियोक्ता का PF और ग्रेच्युटी भी हो सकती है, जो आपके हाथ में नहीं आती।",
        "तय वेतन में से आपका अपना PF, पेशेवर कर और आयकर (TDS) घटता है, और जो बचे वह महीने का इन-हैंड वेतन है।",
        "परिवर्तनशील वेतन (बोनस, इंसेंटिव) महीने के आँकड़े में नहीं गिना जाता; वह मिलने पर ऊपर से आता है।",
        "आख़िरी बात आपकी वेतन पर्ची (payslip) की है: नियोक्ता कुछ महीनों में ज़्यादा TDS काट सकते हैं।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Variable pay, basic pay, PF, rent or the old regime. Open it if any of these apply":
        "परिवर्तनशील वेतन, मूल वेतन, PF, किराया या पुरानी व्यवस्था। इनमें से कुछ भी लागू हो तो खोलें",
})

# ---- Round 116: the month's figures, taken to the payslip checker
E.update({
    "Compare with my payslip": "मेरी वेतन पर्ची (payslip) से मिलाएँ",
})
