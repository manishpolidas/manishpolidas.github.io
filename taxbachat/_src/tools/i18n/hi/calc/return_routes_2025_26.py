"""Hindi page hi/return-routes-2025-26/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/return_routes.py (the form and the page data: the late fee, the revised-return fee note and
the updated-return percentages, which come from data/basics.py), static/t/ret-routes.js with t/ret-core.js."""
from tools.i18n.hi.calc.vehicle_loan_emi_calculator import untag
from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import D, LNK as _LNK

_UPD_EXTRA = ("कर और ब्याज का 25%, अगर निर्धारण वर्ष ख़त्म होने के 12 महीने के अंदर; 24 महीने के अंदर 50%, 36 के अंदर 60% और 48 के अंदर 70%।")

PAGE = dict(
    name="2025-26 का रिटर्न: आज आपके विकल्प",
    title="2025-26 का रिटर्न छूटा या ग़लत? आज के विकल्प | TaxBachat",
    desc="2025-26 का रिटर्न भरने की तारीख़ निकल गई या उसमें ग़लती मिली? देखें कौन से रास्ते अभी खुले हैं: विलंबित, संशोधित या अद्यतन रिटर्न, या देरी माफ़ी।",
    blurb="2025-26 का रिटर्न छूट गया या ग़लती मिली? देखें आज कौन से रास्ते खुले हैं: विलंबित, संशोधित या अद्यतन रिटर्न, या देरी माफ़ी के बाद रिटर्न।",
    h1="2025-26 का रिटर्न छूट गया या सुधारना है? आज आपके विकल्प",
    lede="बताएँ कि आपने 2025-26 का रिटर्न भरा है या नहीं, और उसमें बदलाव चाहिए या नहीं। आपको आज की तारीख़ पर खुले रास्ते, हर एक की आख़िरी तारीख़ "
         "और उसका ख़र्च दिखेगा। विलंबित (belated) रिटर्न 31 दिसंबर 2026 तक और संशोधित (revised) रिटर्न 31 मार्च 2027 तक भरा जा सकता है।",
    small="यह सिर्फ़ कर वर्ष 2025-26 (निर्धारण वर्ष 2026-27) और आम मामलों के लिए है: ऐसा साल नहीं जिसका निर्धारण (assessment), तलाशी (search) या सर्वे चल रहा हो। " + SHORT,
    secs=[("रास्ते और उनकी तारीख़ें", [
        "विलंबित रिटर्न (belated): 2025-26 का रिटर्न जो तय तारीख़ तक नहीं भरा गया; 31 दिसंबर 2026 तक।",
        "संशोधित रिटर्न (revised): भरे हुए 2025-26 के रिटर्न में सुधार; 31 मार्च 2027 तक।",
        "अद्यतन रिटर्न (ITR-U): विलंबित रिटर्न का समय ख़त्म होने के बाद आय या कर जोड़ना; 31 मार्च 2031 तक।",
        "देरी माफ़ी (condonation) के बाद रिटर्न: असली मजबूरी पर विभाग की अनुमति से देर से भरा रिटर्न; सिर्फ़ अनुरोध मंज़ूर होने के बाद।",
        "31 दिसंबर के बाद भरे संशोधित रिटर्न पर लेट फ़ीस बताई गई है: ₹5 लाख तक की आय पर ₹1,000 और उससे ऊपर ₹5,000; भरने से पहले पोर्टल पर जाँच लें।"]),
          ("कैसे इस्तेमाल करें", [
        "दो सवालों के जवाब दें: रिटर्न भरा है या नहीं, और उसमें बदलाव चाहिए या नहीं।",
        "तारीख़ खाली छोड़ें: तब भारत की आज की तारीख़ ली जाती है। आगे की कोई तारीख़ चुनकर देखें कि तब क्या खुला रहेगा।",
        "अपने रास्ते का लिंक खोलें: लेट फ़ाइलिंग फ़ीस कैलकुलेटर, संशोधित रिटर्न जाँच या अद्यतन रिटर्न कैलकुलेटर ख़र्च निकालता है।"]),
          ("यह पन्ना क्या नहीं करता", [
        "यह कुछ भी फ़ाइल नहीं करता और ई-फ़ाइलिंग पोर्टल से नहीं जुड़ता: यह आपके ब्राउज़र में चलता है।",
        "यह तय नहीं करता कि देरी माफ़ी मिलेगी या नहीं; रिटर्न फ़ाइलिंग गाइड में देरी माफ़ी के बाद फ़ाइलिंग देखें।",
        "यह दूसरे कर वर्षों के लिए नहीं है: उनके लिए संशोधित रिटर्न जाँच इस्तेमाल करें।"]),
          ("सवाल", [
        "तारीख़ क्यों मायने रखती है? विलंबित रिटर्न 31 दिसंबर 2026 तक भरा जा सकता है। उसके बाद, कभी न भरा गया रिटर्न सिर्फ़ अद्यतन रिटर्न के रूप में या देरी माफ़ी के "
        "बाद जा सकता है। भरा हुआ रिटर्न 31 मार्च 2027 तक संशोधित हो सकता है; उसके बाद सिर्फ़ अद्यतन रिटर्न उसे बदल सकता है।",
        "क्या ई-वेरिफ़ाई करना ज़रूरी है? हाँ। कोई भी रिटर्न, संशोधित हो या नहीं, तभी गिना जाता है जब 30 दिन के अंदर वेरिफ़ाई हो।"])])

W = {}

E = {
    # the form (tools/return_routes.py)
    "Your 2025-26 return": "आपका 2025-26 का रिटर्न", "Filed your 2025-26 return?": "2025-26 का रिटर्न भरा है?", "Not yet": "अभी नहीं",
    "If filed: need to change something?": "भरा है तो: कुछ बदलना है?", "Correct a mistake or add income": "ग़लती सुधारनी है या आय जोड़नी है",
    "Check another date": "कोई और तारीख़ जाँचें", "Blank is today; pick a date to test or plan ahead": "खाली छोड़ें तो आज की तारीख़; जाँचने या आगे की योजना के लिए तारीख़ चुनें",
    "Your options": "आपके विकल्प",
    # the page data (data/basics.py through tools/return_routes.py)
    "₹1,000 if income is up to ₹5 lakh and ₹5,000 above that (none if you weren’t required to file)":
        "₹5 लाख तक की आय पर ₹1,000 और उससे ऊपर ₹5,000 (अगर रिटर्न भरना ज़रूरी नहीं था तो कोई फ़ीस नहीं)",
    "A revised return filed after 31 December carries a late fee, reported as ₹1,000 up to ₹5 lakh of income and ₹5,000 above; check the portal before you file.":
        "31 दिसंबर के बाद भरे संशोधित रिटर्न पर लेट फ़ीस बताई गई है: ₹5 लाख तक की आय पर ₹1,000 और उससे ऊपर ₹5,000; भरने से पहले पोर्टल पर जाँच लें।",
    "25% of the tax and interest within 12 months of the end of the assessment year, 50% within 24 months, 60% within 36 and 70% within 48.": _UPD_EXTRA,
    # what static/t/ret-routes.js writes
    "today is the last day": "आज आख़िरी दिन है", "1 day left": "1 दिन बचा",
    "Route": "रास्ता", "On this date": "इस तारीख़ पर", "Belated return (not filed)": "विलंबित रिटर्न (नहीं भरा)",
    "Revised return (filed)": "संशोधित रिटर्न (भरा हुआ)", "Updated return": "अद्यतन रिटर्न (ITR-U)",
    "An updated return can only add income or tax. A mistake that would lower your tax can’t be fixed this way.":
        "अद्यतन रिटर्न सिर्फ़ आय या कर जोड़ सकता है। जिस ग़लती से आपका कर घटता, वह इस तरह नहीं सुधर सकती।",
}

P = [
    (r"^(\d+) days left$", "$1 दिन बचे"),
    (r"^A belated return is still open: <em>([^<]+)</em>$", "विलंबित रिटर्न अभी खुला है: <em>$1</em>"),
    (r"^File your 2025-26 return by " + D + r", with a late fee of ([^<]+), plus 1% a month interest on unpaid tax\. See the " + _LNK
     + r"late filing fee calculator(</a>) and the " + _LNK + r"belated return page(</a>)\.$",
     "अपना 2025-26 का रिटर्न $1 तक भरें, $2 की लेट फ़ीस के साथ, और बिना चुकाए कर पर 1% महीने का ब्याज। $3लेट फ़ाइलिंग फ़ीस कैलकुलेटर$4 और $5विलंबित रिटर्न का पन्ना$6 देखें।"),
    (r"^After " + D + r" the belated window closes, and only an updated return or filing after condonation is left\.$",
     "$1 के बाद विलंबित रिटर्न का समय ख़त्म हो जाता है, और सिर्फ़ अद्यतन रिटर्न या देरी माफ़ी के बाद रिटर्न बचता है।"),
    (r"^The belated window closed on " + D + r": <em>updated return or condonation</em>$", "विलंबित रिटर्न का समय $1 को ख़त्म हुआ: <em>अद्यतन रिटर्न या देरी माफ़ी</em>"),
    (r"^An updated return \(ITR-U\) for 2025-26 is open until " + D + r"\. It must add tax: it can’t lower your tax, raise a refund or add a loss, and there is one per year\. On top of the tax and interest it costs additional tax: ([^<]+?) The percentages are taken from the Act’s text; check them on the portal before you pay\. See the "
     + _LNK + r"updated return calculator(</a>)\.$",
     "2025-26 का अद्यतन रिटर्न (ITR-U) $1 तक खुला है। इसमें कर जुड़ना चाहिए: यह आपका कर नहीं घटा सकता, रिफ़ंड नहीं बढ़ा सकता, घाटा नहीं जोड़ सकता, और साल में एक ही "
     "होता है। कर और ब्याज के ऊपर इसमें अतिरिक्त कर लगता है: $2 प्रतिशत अधिनियम के पाठ से लिए गए हैं; भुगतान से पहले पोर्टल पर जाँच लें। $3अद्यतन रिटर्न कैलकुलेटर$4 देखें।"),
    (r"^Filing after condonation: with a refund to claim or a loss to carry forward, and genuine hardship, you can ask for condonation of the delay and file only once it is approved\. See "
     + _LNK + r"filing after condonation(</a>) in the return filing guide\.$",
     "देरी माफ़ी के बाद रिटर्न: रिफ़ंड लेना हो या घाटा आगे ले जाना हो, और असली मजबूरी हो, तो आप देरी माफ़ी (condonation) माँग सकते हैं और मंज़ूरी मिलने के बाद ही रिटर्न भर सकते हैं। "
     "रिटर्न फ़ाइलिंग गाइड में $1देरी माफ़ी के बाद फ़ाइलिंग$2 देखें।"),
    (r"^Revise your return: <em>open until " + D + r"</em>$", "अपना रिटर्न संशोधित करें: <em>$1 तक खुला</em>"),
    (r"^A revised return replaces the one you filed: income, deductions, TDS credits or details\. See the " + _LNK + r"revised return checker(</a>)\.$",
     "संशोधित रिटर्न आपके भरे रिटर्न की जगह लेता है: आय, कटौतियाँ, TDS क्रेडिट या विवरण। $1संशोधित रिटर्न जाँच$2 देखें।"),
    (r"^Revision closed on " + D + r": <em>updated return</em>$", "संशोधन $1 को बंद हुआ: <em>अद्यतन रिटर्न</em>"),
    (r"^Nothing to file: <em>your return stands</em>$", "कुछ भरना नहीं है: <em>आपका रिटर्न सही रहेगा</em>"),
    (r"^If you find a mistake, a revised return is open until " + D + r"\. See the " + _LNK + r"revised return checker(</a>)\.$",
     "कोई ग़लती मिले तो संशोधित रिटर्न $1 तक खुला है। $2संशोधित रिटर्न जाँच$3 देखें।"),
    (r"^Revision closed on " + D + r"\. If you find income you left out, an updated return is open until " + D + r"\.$",
     "संशोधन $1 को बंद हुआ। कोई छूटी आय मिले तो अद्यतन रिटर्न $2 तक खुला है।"),
    (r"^Open until " + D + r"$", "$1 तक खुला"),
    (r"^Closed since " + D + r"$", "$1 से बंद"),
    (r"^From the day after " + D + r"$", "$1 के अगले दिन से"),
    (r"^Open until " + D + r" \(after a filed return, possibly only from the day after " + D + r": check the portal\)$",
     "$1 तक खुला (भरे हुए रिटर्न के बाद शायद $2 के अगले दिन से ही: पोर्टल पर जाँचें)"),
    (r"^Checked as on " + D + r"\. E-verify any return within 30 days, or it counts as not filed\. Information, not advice: for a year under assessment, ask a chartered accountant\.$",
     "$1 की तारीख़ पर जाँचा गया। कोई भी रिटर्न 30 दिन के अंदर ई-वेरिफ़ाई करें, वरना वह न भरा माना जाता है। यह जानकारी है, सलाह नहीं: जिस साल का निर्धारण चल रहा हो, उसके लिए चार्टर्ड अकाउंटेंट से पूछें।"),
    (r"^My 2025-26 return options: ([^<]+)$", "2025-26 के मेरे रिटर्न के विकल्प: $1"),
]
P = untag(P)

# ---- BEGIN round-64 return-routes-2026-27 (the "What next" link to the 2026-27 routes page)
E["Your 2026-27 routes and fees"] = "2026-27 के आपके रास्ते और फ़ीस"
# ---- END round-64 return-routes-2026-27
